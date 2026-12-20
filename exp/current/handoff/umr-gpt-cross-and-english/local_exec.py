"""Execute a project command with local caches and no API credentials."""
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'lib'))
from local_runtime import environment

if __name__ == '__main__':
    if len(sys.argv) < 2:
        raise SystemExit('Usage: .venv/bin/python local_exec.py COMMAND [ARGS...]')
    os.chdir(ROOT)
    env = environment()
    # Terminal may not inherit the desktop app's bundled CLI directory.
    bundled = Path('/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex')
    if bundled.is_file() and os.access(bundled, os.X_OK):
        env['PATH'] = str(bundled.parent) + os.pathsep + env['PATH']
    os.execvpe(sys.argv[1], sys.argv[1:], env)
