"""Pack what the added English runs produced into umr-gpt-en-added.zip (next to the umr-codex folder).

    python3 pack_en_added.py /path/to/umr-codex

Takes, for the three GPT experiments, every file of runs/<condition>/<run>/ whose name starts with en-0006 or
en-0008, the main log, and config.json; prints how many outputs each experiment has (108 documents are expected:
9 conditions x 6 runs x 2 documents).
"""
import glob
import os
import sys
import zipfile

root = os.path.abspath(sys.argv[1])
out = os.path.join(os.path.dirname(root), "umr-gpt-en-added.zip")
RUNS = ["p1r1", "p2r1", "p3r1", "p1r2", "p2r2", "p3r2"]
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for exp in ("full-gpt-sol", "full-gpt-terra", "full-gpt-luna"):
        base = os.path.join(root, "experiments", exp)
        files = [f for d in ("en-0006", "en-0008") for f in glob.glob(os.path.join(base, "runs", "*", "*", d + ".*"))]
        files += [f for f in (os.path.join(base, "config.json"), os.path.join(base, "logs", "main.log"), os.path.join(base, "logs", "driver.log")) if os.path.exists(f)]
        for f in files:
            z.write(f, os.path.relpath(f, root))
        done = [f for f in files if f.endswith(".umr") and os.path.basename(os.path.dirname(f)) in RUNS]
        failed = [f for f in files if f.endswith(".failed.json")]
        conds = sorted({f.split(os.sep)[-3] for f in done})
        print("%s: %d of 108 annotations, %d failed markers, %d conditions" % (exp, len(done), len(failed), len(conds)))
    for name in ("CHANGES.md", "EN_ADDED_REPORT.md"):
        if os.path.exists(os.path.join(root, name)):
            z.write(os.path.join(root, name), name)
print("written:", out)
