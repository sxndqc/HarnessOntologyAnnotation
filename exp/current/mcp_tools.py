"""The lookup tools of the trial as a small MCP server (stdio, JSON-RPC, one message per line).

    python3 mcp_tools.py --tools search_guidelines --log calls.jsonl [--lang zh] [--skip-texts doc.txt]

search_guidelines (tools/search.py: a line such as "```habitual```: ..." no longer counts as a code fence, which had hidden a third
of the headings in the earlier rounds); search_annotations (the clean training data, without english_umr-0001 and -0003 and without
the sentences of the document being annotated) is offered; every tool takes `sentences`, the numbers of the
sentences the lookup is for, which is only logged. The log also keeps the headings or sentences returned.
"""
import argparse
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("SP_RESOURCES", os.path.join(HERE, "resources"))
os.environ.setdefault("UMR22", os.path.join(HERE, "resources", "training"))
sys.path.insert(0, HERE)
from tools import propbank, search  # noqa: E402

SNT = {"type": "array", "items": {"type": "integer"}, "description": "the numbers of the sentences this lookup is for"}
RETURNED = {}
SEEN = set()        # headings of the guideline passages already returned in this run: not returned again


def guidelines(a):
    r = search.search_guidelines(a.get("keywords"), exclude=SEEN)
    RETURNED["v"] = [r["heading"]] if r.get("heading") else []
    SEEN.update(RETURNED["v"])
    return json.dumps(r, ensure_ascii=False)


def annotations(a):
    r = search.search_annotations(a.get("language", ""), a.get("keywords"), a.get("max_results", 3))
    RETURNED["v"] = ["%s#%s" % (g["doc"], g.get("sentence_number")) for g in r.get("gold", [])]
    return json.dumps(r, ensure_ascii=False)


def pb(a):
    RETURNED["v"] = a.get("lemmas") or []
    return propbank.propbank_lookup(a.get("lemmas") or [], a.get("language", ""))


TOOLS = {
    "search_guidelines": {
        "description": "Search the full UMR guidelines. Returns one passage, the best match for the keywords, with its "
                       "heading (a section of the guidelines, or a part of a long section). If it does not answer "
                       "your question, search again: a passage is never returned twice, so the same keywords give "
                       "the next match. Use the terms the guidelines would use, e.g. \"aspect\", \"modal strength\", "
                       "\"have-rel-role-92\", \":quant\".",
        "inputSchema": {"type": "object", "properties": {
            "keywords": {"type": "array", "items": {"type": "string"}, "description": "terms to look for"},
            "sentences": SNT}, "required": ["keywords"]},
        "run": guidelines},
    "propbank_lookup": {
        "description": "Look up lemmas in PropBank (at most 20 per call). Returns every roleset of each lemma with its "
                       "id, its numbered roles and its examples. language is \"zh\" or \"en\".",
        "inputSchema": {"type": "object", "properties": {
            "lemmas": {"type": "array", "items": {"type": "string"}, "description": "the lemmas to look up"},
            "language": {"type": "string", "enum": ["zh", "en"]}, "sentences": SNT}, "required": ["lemmas", "language"]},
        "run": pb},
    "search_annotations": {
        "description": "Search a corpus of gold UMR annotations. Returns whole sentences with their annotation (words, "
                       "sentence-level graph, alignment, document-level relations) that contain the keywords; sentences "
                       "with more of the keywords come first. Keywords can be words of the text, concepts "
                       "(\"identity-91\"), roles (\":ARG1-of\", \":manner\") or attribute values (\":aspect state\"). "
                       "language is the language of the document: \"zh\", \"en\", \"cs\", \"arp\" or \"nv\".",
        "inputSchema": {"type": "object", "properties": {
            "language": {"type": "string", "enum": ["zh", "en", "cs", "arp", "nv"]},
            "keywords": {"type": "array", "items": {"type": "string"}, "description": "what to look for"},
            "max_results": {"type": "integer", "description": "how many sentences to return, 1-10 (default 3)"},
            "sentences": SNT}, "required": ["language", "keywords"]},
        "run": annotations},
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tools", required=True)
    ap.add_argument("--log", default="")
    ap.add_argument("--skip-texts", default="", help="a blind input file whose sentences search_annotations never returns")
    a = ap.parse_args()
    texts = [l.strip() for l in open(a.skip_texts, encoding="utf-8-sig")] if a.skip_texts else []
    search.set_skip(docs={"english_umr-0001", "english_umr-0003"}, texts=[t for t in texts if t])
    names = [t for t in a.tools.split(",") if t in TOOLS]
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except ValueError:
            continue
        method, mid = msg.get("method"), msg.get("id")
        if mid is None:
            continue
        if method == "initialize":
            result = {"protocolVersion": msg.get("params", {}).get("protocolVersion", "2024-11-05"),
                      "capabilities": {"tools": {}}, "serverInfo": {"name": "umr", "version": "2"}}
        elif method == "tools/list":
            result = {"tools": [{"name": n, "description": TOOLS[n]["description"], "inputSchema": TOOLS[n]["inputSchema"]}
                                for n in names]}
        elif method == "tools/call":
            p = msg.get("params", {})
            name, args = p.get("name"), p.get("arguments") or {}
            err = False
            RETURNED["v"] = []
            try:
                if name not in names:
                    raise ValueError("no tool named %s" % name)
                text = TOOLS[name]["run"](args)
            except Exception as e:
                text, err = "%s failed: %s" % (name, str(e)[:300]), True
            if a.log:
                with open(a.log, "a", encoding="utf-8") as f:
                    f.write(json.dumps({"t": round(time.time(), 1), "tool": name, "args": args, "chars": len(text),
                                        "returned": RETURNED["v"], "error": err}, ensure_ascii=False) + "\n")
            result = {"content": [{"type": "text", "text": text}], "isError": err}
        elif method == "ping":
            result = {}
        else:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": "no such method"}}) + "\n")
            sys.stdout.flush()
            continue
        sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": result}, ensure_ascii=False) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
