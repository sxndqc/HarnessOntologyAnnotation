"""Project-local runtime, subscription-only authentication and a configurable shared call cap."""
import contextlib
import fcntl
import json
import os
from pathlib import Path
import time

ROOT = Path(__file__).resolve().parent.parent
RUNTIME = ROOT / '.runtime'
CODEX_HOME = RUNTIME / 'codex'
STOP = RUNTIME / 'STOPPED'
MAX_CALLS = 10
CAP_FILE = RUNTIME / 'concurrency.json'

def max_calls():
    value = json.loads(CAP_FILE.read_text())['max_calls'] if CAP_FILE.exists() else MAX_CALLS
    if not isinstance(value, int) or not 1 <= value <= 120:
        raise RuntimeError('Invalid project concurrency setting')
    return value



def environment():
    # Do not inherit API credentials, provider overrides, remote servers, or resource roots.
    env = {k: v for k, v in os.environ.items()
           if not any(s in k.upper() for s in ('API_KEY', 'ACCESS_TOKEN', 'AUTH_TOKEN'))
           and not k.startswith(('OPENAI_', 'ANTHROPIC_', 'AZURE_', 'CODEX_', 'BROWSER_', 'GIT_CONFIG_'))}
    paths = {
        'CODEX_HOME': CODEX_HOME,
        'TMPDIR': RUNTIME / 'tmp', 'TMP': RUNTIME / 'tmp', 'TEMP': RUNTIME / 'tmp',
        'XDG_CACHE_HOME': RUNTIME / 'cache', 'XDG_CONFIG_HOME': RUNTIME / 'config',
        'XDG_DATA_HOME': RUNTIME / 'data', 'XDG_STATE_HOME': RUNTIME / 'state',
        'DSPY_CACHEDIR': RUNTIME / 'cache' / 'dspy',
        'PIP_CACHE_DIR': RUNTIME / 'cache' / 'pip',
        'MPLCONFIGDIR': RUNTIME / 'cache' / 'matplotlib',
        'SP_RESOURCES': ROOT / 'resources', 'UMR22': ROOT / 'resources' / 'training',
    }
    for name, path in paths.items():
        path.mkdir(parents=True, exist_ok=True)
        env[name] = str(path)
    env.pop('GOLD_SOURCE', None)
    env.pop('SSH_AUTH_SOCK', None)
    env.pop('RUST_LOG', None)
    env.pop('PYTHONPATH', None)
    env.pop('PYTHONHOME', None)
    env.update(PYTHONDONTWRITEBYTECODE='1', PYTHONNOUSERSITE='1',
               PATH=str(ROOT / '.venv' / 'bin') + os.pathsep + os.environ.get('PATH', ''),
               PYTHON=str(ROOT / '.venv' / 'bin' / 'python'),
               JOBS=os.environ.get('JOBS', '10'), PAR=os.environ.get('PAR', '3'), TZ='America/New_York')
    return env


def require_subscription():
    path = CODEX_HOME / 'auth.json'
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError):
        raise RuntimeError('Project subscription login is missing or unreadable') from None
    if data.get('auth_mode') != 'chatgpt' or data.get('OPENAI_API_KEY'):
        raise RuntimeError('Only ChatGPT subscription authentication is permitted')
    if not (data.get('tokens') or {}).get('access_token'):
        raise RuntimeError('Project ChatGPT access token is missing')
    if path.is_symlink() or path.stat().st_mode & 0o077:
        raise RuntimeError('Project authentication must be a private regular file (0600)')


def stop(reason):
    RUNTIME.mkdir(exist_ok=True)
    STOP.write_text(reason + '\n')


@contextlib.contextmanager
def slot():
    """flock is released by the OS on exit; independent processes share the same project-wide slots."""
    folder = RUNTIME / 'locks'
    folder.mkdir(parents=True, exist_ok=True)
    handle = None
    try:
        while handle is None:
            if STOP.exists():
                raise RuntimeError('Local experiment stopped: ' + STOP.read_text().strip())
            for i in range(max_calls()):
                candidate = open(folder / ('call-%02d.lock' % i), 'a+')
                try:
                    fcntl.flock(candidate, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    candidate.close()
                    continue
                handle = candidate
                break
            if handle is None:
                time.sleep(0.2)
        require_subscription()
        yield
    finally:
        if handle is not None:
            fcntl.flock(handle, fcntl.LOCK_UN)
            handle.close()
