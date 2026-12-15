"""Add the English test documents en-0006 and en-0008 to an existing umr-codex folder.

    python3 add_en_docs.py /path/to/umr-codex            (add --check to change nothing)

Copies six files into materials/full and inserts the two document names into materials/full/design.json
after "en-0005". Nothing else is touched. Safe to run twice.
"""
import hashlib
import json
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NEW = ["en-0006", "en-0008"]


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    check = "--check" in sys.argv
    if len(args) != 1 or not os.path.exists(os.path.join(args[0], "materials", "full", "design.json")):
        sys.exit("give the path of the umr-codex folder (the one that holds run.py and materials/)")
    root = args[0]
    problems = []
    # the two texts must not be in the training data the tools search or the examples come from
    train = os.path.join(root, "resources", "training", "training-clean", "english")
    for bad in ("english_umr-0001.umr", "english_umr-0003.umr"):
        if os.path.exists(os.path.join(train, bad)):
            problems.append("%s is in %s: it has the text of a test document and must not be there" % (bad, train))
    if sorted(os.listdir(train)) != ["english_umr-0002.umr", "english_umr-0004.umr"]:
        problems.append("unexpected English training files: %s" % sorted(os.listdir(train)))
    design_path = os.path.join(root, "materials", "full", "design.json")
    design = json.load(open(design_path, encoding="utf-8"))
    docs = design["docs"]
    if "en-0005" not in docs:
        problems.append("en-0005 is not in design.json: this is not the expected folder")
    fixed = os.path.join(root, "materials", "full", "prepared", "fewshot", "fixed-en.md")
    if not os.path.exists(fixed):
        problems.append("materials/full/prepared/fewshot/fixed-en.md is missing")
    elif sha(fixed) != FIXED_EN:
        problems.append("fixed-en.md differs from the one the Claude runs used (%s, expected %s)" % (sha(fixed), FIXED_EN))
    if problems:
        sys.exit("NOT changed:\n- " + "\n- ".join(problems))
    todo = []
    for base, _, names in os.walk(os.path.join(HERE, "files")):
        for n in names:
            src = os.path.join(base, n)
            dst = os.path.join(root, os.path.relpath(src, os.path.join(HERE, "files")))
            if not os.path.exists(dst) or sha(dst) != sha(src):
                todo.append((src, dst))
    add = [d for d in NEW if d not in docs]
    print("files to copy: %d; documents to add to design.json: %s" % (len(todo), add or "none"))
    if check:
        return
    for src, dst in todo:
        shutil.copy(src, dst)
    if add:
        # edit the text so that the rest of the file keeps its layout
        text = open(design_path, encoding="utf-8").read()
        key = '"en-0005",'
        if text.count(key) != 1:
            sys.exit('cannot find the one line "en-0005", in design.json; add "en-0006" and "en-0008" after it by hand')
        text = text.replace(key, key + "".join('\n  "%s",' % d for d in add))
        json.loads(text)
        shutil.copy(design_path, design_path + ".before-en-added")
        open(design_path, "w", encoding="utf-8").write(text)
    docs = json.load(open(design_path, encoding="utf-8"))["docs"]
    print("done: %d documents, English: %s" % (len(docs), [d for d in docs if d.startswith("en-")]))


FIXED_EN = "4746f6c0d6b1f664"

if __name__ == "__main__":
    main()
