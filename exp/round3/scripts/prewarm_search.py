"""Build the caches of the search tools before any Codex session runs.

    python3 scripts/prewarm_search.py

search_annotations keeps the gold sentences of a language in resources/training/.records-<lang>.jsonl and
search_guidelines its passages in memory; a Codex session runs in a sandbox that may write only its own run
directory, so the first session of a language would fail to write the records file (and read the training
files again on every call). Run this once after checking out (the files are not committed).
"""
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("SP_RESOURCES", os.path.join(PKG, "resources"))
os.environ.setdefault("UMR22", os.path.join(PKG, "resources", "training"))
sys.path.insert(0, PKG)
from tools import search  # noqa: E402

for lang in ("zh", "en", "cs", "arp", "nv"):
    n = sum(1 for _ in search._gold(lang))
    print(lang, n, "gold sentences")
print(len(search._guideline_sections()), "guideline passages")
for lang in ("zh", "en", "cs", "arp", "nv"):
    p = os.path.join(os.environ["UMR22"], ".records-%s.jsonl" % lang)
    print(p, "ok" if os.path.exists(p) else "MISSING")
