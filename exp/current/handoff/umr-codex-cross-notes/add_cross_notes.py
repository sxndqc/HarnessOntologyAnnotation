"""Prepare the umr-codex folder for the cross-notes runs (GPT-6.2 sol's notes read by terra and luna).

    python3 add_cross_notes.py /path/to/umr-codex --check     report what would change, change nothing
    python3 add_cross_notes.py /path/to/umr-codex

It (1) checks that the eight sets of notes of experiments/full-gpt-sol/reflection2 are the files the user's side
holds (SHA-256), (2) adds to run.py the three lines that let a condition read the notes of another experiment,
(3) adds the eight conditions x-sol-* to materials/full/design.json (the old file is kept as
design.json.before-cross-notes), and (4) copies run_cross.sh into experiments/full-gpt-terra and full-gpt-luna.
It refuses, changing nothing, if a set of notes is missing or differs, or if run.py does not hold the expected line.
"""
import hashlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = {
    "read-g050a/r1": "ff2a73b3aac372ba987c1a7593cebd010684e6b9239d9c464bee3c8342963599",
    "read-n527/r1": "38944d2305578e2bff2446b091412fc2ba7aed2f3c49acad6c75fe5594ea0696",
    "diff-g050a/r1": "f3c016ba99a40c1e7c049ba4ef900320cfd7901b53a8489a12980b10ddbeffff",
    "diff-g050a/r3-rw": "2730dfa819e1a456de53458c9e2bd397ba637373e1a85c730540cacb60c49597",
    "diff-n527/r1": "eda74b93ef86740b9bf2d24aaecc46e109809d80b7c68af6e0b18fa4759d3b19",
    "diff-n527/r3-git": "d6cbb4096e49adbd4f68711bb8c83cb54dcd5c59474832c7a2833c76303ee3f7",
    "diff-n527/r3-rw": "9014d47b33a9dc29a99cfa9f0832fcb4b7b851d650b59919140d3d054dbcd129",
    "gepa-n527/final": "07478884f310308d8e94c756ac1dfba8b7bd819c81829f837c34ccadf0d5449f"
}
OLD = '''            notes = read(EXP, cond.get("notes_root", "reflection"), *cond["notes"].split("/"), "notes.md")'''
NEW = '''            if cond.get("notes_from"):                # the notes written for another annotator model (its experiment)
                notes = read(os.path.dirname(EXP), cond["notes_from"], "reflection2", *cond["notes"].split("/"), "notes.md")
            else:
                notes = read(EXP, cond.get("notes_root", "reflection"), *cond["notes"].split("/"), "notes.md")'''


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--check" in sys.argv
    if len(args) != 1:
        raise SystemExit(__doc__)
    root = os.path.abspath(args[0])
    problems = []
    for s, want in NOTES.items():
        p = os.path.join(root, "experiments", "full-gpt-sol", "reflection2", *s.split("/"), "notes.md")
        if not os.path.exists(p):
            problems.append("missing: " + p)
        elif hashlib.sha256(open(p, "rb").read()).hexdigest() != want:
            problems.append("differs from the file the user's side holds: " + p)
    run_py = os.path.join(root, "run.py")
    src = open(run_py, encoding="utf-8").read()
    patched = NEW in src
    if not patched and src.count(OLD) != 1:
        problems.append("run.py: the line that reads the notes was not found exactly once")
    design = os.path.join(root, "materials", "full", "design.json")
    d = json.load(open(design, encoding="utf-8"))
    have = {c["name"] for c in d["conditions"]}
    add = [{"name": "x-sol-" + s.replace("/", "-"), "guideline": "spec", "tools": ["propbank_lookup", "search_guidelines"],
            "extra": "notes", "notes_root": "cross", "notes_from": "full-gpt-sol", "notes": s, "langs": ["zh"]}
           for s in NOTES if "x-sol-" + s.replace("/", "-") not in have]
    for e in ("full-gpt-terra", "full-gpt-luna"):
        if not os.path.exists(os.path.join(root, "experiments", e, "common.sh")):
            problems.append("missing: experiments/%s/common.sh" % e)
    if problems:
        raise SystemExit("nothing changed:\n  " + "\n  ".join(problems))
    print("notes: 8 of 8 sets present and identical to the user's copies")
    print("run.py: %s" % ("already patched" if patched else "3 lines to add"))
    print("design.json: %d conditions to add (%d already there)" % (len(add), len(NOTES) - len(add)))
    if check:
        return print("--check: nothing changed")
    if not patched:
        shutil.copy(run_py, run_py + ".before-cross-notes")
        open(run_py, "w", encoding="utf-8").write(src.replace(OLD, NEW))
    if add:
        shutil.copy(design, design + ".before-cross-notes")
        d["conditions"] += add
        json.dump(d, open(design, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for e in ("full-gpt-terra", "full-gpt-luna"):
        dst = os.path.join(root, "experiments", e, "run_cross.sh")
        shutil.copy(os.path.join(HERE, "files", "run_cross.sh"), dst)
        os.chmod(dst, 0o755)
    print("done")


main()
