"""Pack what the cross-notes runs produced into umr-gpt-cross-notes.zip (next to the umr-codex folder).

    python3 pack_cross.py /path/to/umr-codex

Takes, for full-gpt-terra and full-gpt-luna, everything under runs/x-sol-*/, the logs of the runs and config.json,
and the report; prints how many outputs each experiment has (720 are expected: 8 sets x 6 runs x 15 documents).
"""
import glob
import os
import sys
import zipfile

root = os.path.abspath(sys.argv[1])
out = os.path.join(os.path.dirname(root), "umr-gpt-cross-notes.zip")
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for exp in ("full-gpt-terra", "full-gpt-luna"):
        base = os.path.join(root, "experiments", exp)
        files = [f for f in glob.glob(os.path.join(base, "runs", "x-sol-*", "*", "*")) if os.path.isfile(f)]
        files += [f for f in (os.path.join(base, "config.json"), os.path.join(base, "logs", "cross-sol.log"), os.path.join(base, "logs", "driver.log")) if os.path.exists(f)]
        for f in files:
            z.write(f, os.path.relpath(f, root))
        done = [f for f in files if f.endswith(".umr")]
        failed = [f for f in files if f.endswith(".failed.json")]
        print("%s: %d of 720 annotations, %d failed markers, %d conditions" % (exp, len(done), len(failed), len({f.split(os.sep)[-3] for f in done})))
    for name in ("CHANGES.md", "CROSS_NOTES_REPORT.md", os.path.join("materials", "full", "design.json"), "run.py"):
        if os.path.exists(os.path.join(root, name)):
            z.write(os.path.join(root, name), name)
print("written:", out)
