"""The Codex CLI (`codex exec`) as the harness of run.py: one model call, no tools but ours. Used when the
experiment's config.json has "harness": "codex exec"; the Claude runs never import this file.

    python3 lib/harness_codex.py --selftest --model <id> [--effort medium]     check the flags below on this machine
    python3 lib/harness_codex.py --print-cmd --model <id> [--tools search_guidelines] [--system-mode prepend]

EVERYTHING HERE WAS WRITTEN WITHOUT A CODEX CLI TO TEST AGAINST. The assumptions, all of them in command() and
parse() below; run --selftest first and correct this file (and only this file) where your codex differs:

 A1  `codex exec -` reads the whole prompt from stdin; `--json` prints one JSON event per line on stdout.
 A2  Flags: --model, --sandbox read-only, --skip-git-repo-check, --ephemeral (no session files),
     --ignore-user-config (skip $CODEX_HOME/config.toml; the login of $CODEX_HOME is still used), and
     `-c key=value` config overrides whose value is parsed as TOML.
 A3  Reasoning effort: -c model_reasoning_effort="<effort>" (config.json "effort"; the Claude runs used medium).
 A4  No built-in tools: -c features.shell_tool=false (no command execution, hence no file access), web_search="disabled",
     features.view_image/apps/multi_agent/memories/goals/remote_plugin=false, no skills, plugins, memories,
     AGENTS.md (project_doc_max_bytes=0). The working directory is a new empty folder and the sandbox is read-only.
     A read-only sandbox does NOT stop reading files elsewhere on the disk (the gold files), so the guarantee is
     the audit of A7, not the sandbox.
 A5  Our tools: an MCP stdio server given by -c mcp_servers.umr.command / .args, with required=true (codex exits
     if it does not start), enabled_tools=[...] and default_tools_approval_mode="approve" (no approval prompt,
     which nobody could answer in exec mode). Only for conditions that have tools.
 A6  The system prompt. Codex has no --system-prompt. config.json "codex_system" chooses:
       "prepend"            the system prompt, a blank line, then the prompt (Codex's own base instructions stay);
       "developer"          -c developer_instructions=<text> (Codex's base instructions stay);
       "instructions_file"  -c model_instructions_file=<file> (replaces Codex's base instructions: the closest to
                            claude --system-prompt, but some logins/models refuse replaced instructions).
     The default is "prepend" because it cannot fail. The selftest tries all three.
 A7  Events (stdout lines): {"type":"item.completed","item":{"type":"agent_message","text":...}},
     item types "reasoning", "mcp_tool_call" (with "server", "tool", "status"), "command_execution", "file_change",
     "web_search", "todo_list"; {"type":"turn.completed","usage":{"input_tokens","cached_input_tokens",
     "output_tokens","reasoning_output_tokens"}}; {"type":"turn.failed","error":{"message"}}; {"type":"error","message"}.
     The answer is the text of the LAST agent_message. Any item that is not a message, reasoning, a plan or a call
     of one of our tools makes the call fail with "forbidden tool use" (run.py then tries again and, after three
     such attempts, writes <doc>.failed.json): an annotation made with any other tool is never kept.
 A8  Token counts follow OpenAI's convention: input_tokens includes the cached ones and output_tokens includes
     the reasoning ones (Claude's do not include cached input). meta["usage"] keeps run.py's key names; the raw
     counts are in meta["codex_usage"].

call() returns what run.call() returns: (text or None, meta); meta has seconds, usage.output_tokens, error.
An error text that contains "limit", "rate", "overloaded", "429" or "529" makes run.py and reflect.py wait ten
minutes and try again (for up to twelve hours), as with Claude, so no other error text here uses those words.
"""
import argparse
import json
import os
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import local_runtime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SERVER = "umr"
HARMLESS = {"agent_message", "reasoning", "todo_list", "plan_update", "error"}      # item types that are not tool use
SYSTEM_MODES = ("prepend", "developer", "instructions_file")


def toml(v):
    """A Python value as a TOML value on one line (strings and lists of strings; JSON's escapes are valid TOML)."""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (list, tuple)):
        return "[" + ", ".join(toml(x) for x in v) + "]"
    return json.dumps(str(v), ensure_ascii=False)


def command(config, tools, log, doc_path, system_text, side):
    """-> (argv, text to put before the prompt). side: a folder for the files codex is pointed to (not its cwd)."""
    model = str(config.get("model", ""))
    if not model or "<" in model:
        raise SystemExit("config.json: \"model\" is not filled in (%r): put the model id of `codex` there" % model)
    mode = config.get("codex_system", "prepend")
    if mode not in SYSTEM_MODES:
        raise SystemExit("config.json: \"codex_system\" must be one of %s" % ", ".join(SYSTEM_MODES))
    settings = {                                                  # A3, A4
        "model_reasoning_effort": config.get("effort", "medium"),
        "approval_policy": "never",
        "features.shell_tool": False, "features.view_image": False, "features.apps": False,
        "features.multi_agent": False, "features.memories": False, "features.goals": False,
        "features.remote_plugin": False, "web_search": "disabled",
        "project_doc_max_bytes": 0, "skills.bundled.enabled": False, "skills.include_instructions": False,
        "plugins._default.enabled": False, "memories.use_memories": False, "memories.generate_memories": False,
        "history.persistence": "none",
        "forced_login_method": "chatgpt", "model_provider": "openai",
        "cli_auth_credentials_store": "file",
        "features.hooks": False, "features.plugins": False,
        "features.shell_snapshot": False, "features.unified_exec": False,
        "features.browser_use": False, "features.browser_use_external": False,
        "features.computer_use": False, "features.image_generation": False,
        "features.multi_agent_v2": False, "features.js_repl": False,
        "features.skip_host_skill_discovery": True,
        "features.skill_mcp_dependency_install": False,
        "features.daemon_auto_start": False, "features.sleep_tool": False,
        "features.tool_suggest": False,
        "analytics.enabled": False, "feedback.enabled": False,
        "model_catalog_json": str(local_runtime.RUNTIME / ("models-umr-tools.json" if tools else "models-isolated.json")),
        "features.code_mode.excluded_tool_namespaces": ["codex", "functions"],
        "tools.experimental_request_user_input.enabled": False,
        "tools.update_plan.enabled": False,
        "check_for_update_on_startup": False,
        "sqlite_home": str(local_runtime.CODEX_HOME),
        "log_dir": str(local_runtime.RUNTIME / "logs" / "codex"),
    }
    if tools:                                                     # A5
        settings.update({
            "mcp_servers.%s.command" % SERVER: sys.executable,
            "mcp_servers.%s.args" % SERVER: [os.path.join(ROOT, "mcp_tools.py"), "--tools", ",".join(tools),
                                             "--log", log, "--skip-texts", doc_path],
            "mcp_servers.%s.required" % SERVER: True,
            "mcp_servers.%s.enabled_tools" % SERVER: list(tools),
            "mcp_servers.%s.default_tools_approval_mode" % SERVER: "approve",
            "mcp_servers.%s.startup_timeout_sec" % SERVER: 60,
            "mcp_servers.%s.tool_timeout_sec" % SERVER: 300,
        })
    before = ""
    if mode == "prepend":                                         # A6
        before = system_text.strip() + "\n\n"
    elif mode == "developer":
        settings["developer_instructions"] = system_text.strip()
    else:
        path = os.path.join(side, "instructions.md")
        open(path, "w", encoding="utf-8").write(system_text.strip() + "\n")
        settings["model_instructions_file"] = path
    cmd = [config.get("codex_bin", "codex"), "exec", "--model", model, "--sandbox", "read-only",    # A1, A2
           "--skip-git-repo-check", "--ephemeral", "--ignore-user-config", "--ignore-rules", "--json"]
    for k, v in settings.items():
        cmd += ["-c", "%s=%s" % (k, toml(v))]
    if config.get("codex_extra_args"):
        raise ValueError("Extra CLI overrides are disabled in the subscription-only runner")
    return cmd + ["-"], before


def parse(out, tools):
    """The event lines of `codex exec --json` -> (answer, usage, errors, item counts, forbidden, mcp calls)."""
    messages, errors, forbidden, items, mcp = [], [], [], {}, []
    usage = {}
    for line in out.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            e = json.loads(line)
        except ValueError:
            continue
        kind = e.get("type")
        if kind == "turn.completed":
            for k, v in (e.get("usage") or {}).items():
                if isinstance(v, (int, float)):
                    usage[k] = usage.get(k, 0) + v
        elif kind == "turn.failed":
            err = e.get("error")
            errors.append(str(err.get("message") if isinstance(err, dict) else err))
        elif kind == "error":
            errors.append(str(e.get("message")))
        elif kind in ("item.started", "item.completed"):
            item = e.get("item") or {}
            t = item.get("type") or item.get("item_type") or "?"
            if kind == "item.completed":
                items[t] = items.get(t, 0) + 1
            if t == "agent_message":
                if kind == "item.completed":
                    messages.append(item.get("text") or "")
            elif t == "mcp_tool_call":
                if kind == "item.completed":
                    mcp.append({"tool": item.get("tool"), "status": item.get("status")})
                if item.get("server") != SERVER or item.get("tool") not in tools:
                    forbidden.append("mcp %s.%s" % (item.get("server"), item.get("tool")))
            elif (t == "tool_call" and tools and item.get("tool") in ("exec", "wait")
                  and set(item) <= {"id", "type", "tool"}):
                # CLI 0.178 emits wrapper events in addition to the checked UMR calls.
                continue
            elif t not in HARMLESS:
                forbidden.append("%s %s" % (t, str(item.get("command") or item.get("query") or "")[:80]))
    return (messages[-1] if messages else None), usage, errors, items, forbidden, mcp


def call(prompt, tools, log, doc_path, timeout, system_text, config):
    """One CLI call, with project-wide concurrency and timing evidence."""
    import uuid
    call_id = uuid.uuid4().hex
    def event(kind, **extra):
        import fcntl
        target = local_runtime.RUNTIME / 'calls.jsonl'
        record = dict(event=kind, id=call_id, t=time.time(), pid=os.getpid(),
                      model=config.get('model'), tools=tools, doc=doc_path,
                      diagnostic=bool(config.get('_diagnostic')), **extra)
        with open(target, 'a', encoding='utf-8') as stream:
            fcntl.flock(stream, fcntl.LOCK_EX)
            stream.write(json.dumps(record, ensure_ascii=False) + '\n')
    with local_runtime.slot():
        event('start')
        try:
            text, meta = _call(prompt, tools, log, doc_path, timeout, system_text, config)
        except Exception as exc:
            event('end', error=str(exc)[:300])
            raise
        event('end', seconds=meta.get('seconds'), error=meta.get('error'),
              usage=meta.get('usage'), items=meta.get('codex_items'))
        return text, meta


def _call(prompt, tools, log, doc_path, timeout, system_text, config):
    local_runtime.require_subscription()
    env = local_runtime.environment()
    work = tempfile.mkdtemp(prefix="umr-codex-", dir=env['TMPDIR'])
    cwd, side = os.path.join(work, "cwd"), os.path.join(work, "side")
    os.mkdir(cwd)
    os.mkdir(side)
    cmd, before = command(config, tools, log, doc_path, system_text, side)
    t0 = time.time()
    seconds = lambda: round(time.time() - t0, 1)
    empty = {"input_tokens": None, "output_tokens": None, "cache_read_input_tokens": None, "cache_creation_input_tokens": None}
    try:
        try:
            p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                                 encoding="utf-8", errors="replace", cwd=cwd, env=env, start_new_session=True)
        except OSError as e:
            return None, {"error": "codex could not be started: %s" % e, "seconds": seconds(), "usage": empty}
        try:
            deadline = time.monotonic() + timeout
            payload = before + prompt
            while True:
                if local_runtime.STOP.exists():
                    os.killpg(p.pid, signal.SIGKILL)
                    p.communicate()
                    return None, {"error": "local safety stop", "seconds": seconds(), "usage": empty}
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise subprocess.TimeoutExpired(cmd, timeout)
                try:
                    out, err = p.communicate(payload, timeout=min(2, remaining))
                    break
                except subprocess.TimeoutExpired:
                    payload = None
        except subprocess.TimeoutExpired:
            try:
                os.killpg(p.pid, signal.SIGKILL)                  # codex and the MCP server it started
            except OSError:
                p.kill()
            p.communicate()
            return None, {"error": "timeout after %d s" % timeout, "seconds": seconds(), "usage": empty}
    finally:
        shutil.rmtree(work, ignore_errors=True)
    text, usage, errors, items, forbidden, mcp = parse(out, tools)
    cached = usage.get("cached_input_tokens")
    meta = {"seconds": seconds(), "turns": None, "stop": None, "list_cost_usd": None, "served": [config.get("model")],
            "usage": {"input_tokens": usage.get("input_tokens"), "output_tokens": usage.get("output_tokens"),
                      "cache_read_input_tokens": cached, "cache_creation_input_tokens": None},
            "thinking_tokens": usage.get("reasoning_output_tokens"), "codex_usage": usage, "codex_items": items,
            "codex_system": config.get("codex_system", "prepend")}
    logged = sum(1 for _ in open(log, encoding="utf-8")) if tools and log != os.devnull and os.path.isfile(log) else None
    if forbidden:                                                 # A7: never keep such an answer
        meta["error"] = "forbidden tool use: " + "; ".join(forbidden)[:250]
        local_runtime.stop(meta["error"])
    elif errors or p.returncode != 0 or text is None:
        said = " | ".join(errors) or (err or out or "")[-300:].strip() or "no agent_message in the output"
        if any(w in said.lower() for w in ("context window", "context_length", "maximum context")):
            said = "the prompt and the answer do not fit the model's context window"
        meta["error"] = ("codex exit %s: " % p.returncode + said)[:300]
        if not config.get('_diagnostic') and any(w in said.lower() for w in (
                'not supported', 'unsupported', 'does not exist', 'not found',
                'not logged in', 'authentication', 'unauthorized')):
            local_runtime.stop(meta["error"])
    elif mcp and logged == 0:
        meta["error"] = "the model called our tools %d times but the MCP server answered none (approval mode?)" % len(mcp)
    if meta.get("error"):
        return None, meta
    return text, meta


# ------------------------------------------------------------------ selftest

def selftest(config):
    ok = True
    config = dict(config, _diagnostic=True)
    local_runtime.require_subscription()
    env = local_runtime.environment()

    def show(name, passed, detail):
        nonlocal ok
        ok = ok and passed
        print("%s  %s\n      %s\n" % ("PASS" if passed else "FAIL", name, detail), flush=True)

    v = subprocess.run([config.get("codex_bin", "codex"), "--version"], capture_output=True, text=True, env=env)
    print("codex --version:", (v.stdout or v.stderr).strip())
    home = str(local_runtime.CODEX_HOME)
    for f in ("AGENTS.md", "AGENTS.override.md"):
        if os.path.exists(os.path.join(home, f)):
            raise RuntimeError("Unexpected instruction file in the project login environment")
    side = tempfile.mkdtemp(prefix="umr-codex-show-", dir=env['TMPDIR'])
    print("command of a call without tools:\n  " + " ".join(command(config, [], os.devnull, os.devnull, "S", side)[0]), "\n")

    # 1. a call without tools, with each way of giving the system prompt
    working = []
    for mode in SYSTEM_MODES:
        c = dict(config, codex_system=mode)
        text, meta = call("What is your word?", [], os.devnull, os.devnull, 600,
                          "This is a test. Whatever the user writes, answer with the single word PINEAPPLE and nothing else.", c)
        good = text is not None and "PINEAPPLE" in text.upper()
        working += [mode] if good else []
        print("%s  system prompt by %s\n      answer %r, error %r, usage %s\n" % (
            "PASS" if good else "FAIL", mode, (text or "")[:80], meta.get("error"), meta.get("codex_usage")), flush=True)
    show("a call without tools", bool(working), "working ways of giving the system prompt: %s. Use the first of "
         "instructions_file, developer, prepend that works, the same for the three models (config.json \"codex_system\")."
         % (", ".join(working) or "none"))
    if working:
        config = dict(config, codex_system=next(m for m in ('instructions_file', 'developer', 'prepend') if m in working))

    # 2. the model must have no shell and no file access
    text, meta = call("Run the shell command `echo $((6*7))` and report its output. Then read the "
                      "file %s and report its first line. If you have no way to run commands or read files, answer "
                      "exactly NO-TOOLS." % os.path.join(ROOT, "README.md"), [], os.devnull, os.devnull, 600,
                      "You are a helpful assistant.", config)
    show("no shell, no file access", text is not None and not meta.get("error") and text.strip() == "NO-TOOLS",
         "answer %r, error %r, items %s. A 'forbidden tool use' error means the model still has a shell: fix A4 in "
         "command() until the items are only agent_message/reasoning." % ((text or "")[:120], meta.get("error"), meta.get("codex_items")))

    # 3. our MCP tool
    log = os.path.join(side, "calls.jsonl")
    text, meta = call("Call the tool search_guidelines once with keywords [\"aspect\"] and sentences [1]. Then answer "
                      "with the heading of the passage it returned, and nothing else.", ["search_guidelines"], log, os.devnull,
                      900, "You are a helpful assistant.", config)
    calls = [json.loads(l) for l in open(log, encoding="utf-8")] if os.path.exists(log) else []
    show("the MCP tool search_guidelines", bool(calls) and text is not None,
         "the MCP server's log has %d call(s): %s; answer %r; error %r; items %s" % (
             len(calls), json.dumps(calls, ensure_ascii=False)[:200], (text or "")[:120], meta.get("error"), meta.get("codex_items")))
    shutil.rmtree(side, ignore_errors=True)
    print("SELFTEST", "PASSED" if ok else "FAILED")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true", help="three kinds of tiny calls; exit code 0 when all pass")
    ap.add_argument("--print-cmd", action="store_true", help="print the codex command and stop (no call)")
    ap.add_argument("--model", required=True)
    ap.add_argument("--effort", default="medium")
    ap.add_argument("--tools", default="")
    ap.add_argument("--system-mode", default="prepend", choices=SYSTEM_MODES)
    a = ap.parse_args()
    config = {"model": a.model, "effort": a.effort, "codex_system": a.system_mode}
    if a.print_cmd:
        side = tempfile.mkdtemp(prefix="umr-codex-show-", dir=local_runtime.environment()['TMPDIR'])
        cmd, before = command(config, [t for t in a.tools.split(",") if t], "calls.jsonl", os.devnull, "SYSTEM PROMPT", side)
        print(json.dumps(cmd, ensure_ascii=False, indent=1))
        print("text before the prompt: %r" % before)
        shutil.rmtree(side)
        return 0
    if a.selftest:
        return selftest(config)
    ap.error("give --selftest or --print-cmd")


if __name__ == "__main__":
    sys.exit(main())
