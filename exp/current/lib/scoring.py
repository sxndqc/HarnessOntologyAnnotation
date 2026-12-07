"""The two scorers, on one predicted file against its gold.

    ancast(pred, gold)   AnCast++ of vendor/umrancast (document scope, seed 0), cached by the contents of the files:
                         {"doc": {"sent", "modal", "temporal", "coref", "comp"}, "sent": {number: {"ancast", "concept", "smatch"}}}
    jumach(pred, gold)   juːmæʧ of vendor/umrtools compare_umr.pl: (correct, gold, predicted)
"""
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(PKG, "analysis", ".cache", "ancast")
PATTERNS = [("sent", r"Sent Micro:.*?Fscore: ([\d.]+)%"), ("modal", r"Modality:.*?Fscore: ([\d.]+)%"),
            ("temporal", r"Temporal:.*?Fscore: ([\d.]+)%"), ("coref", r"Coref:.*?Fscore: ([\d.]+)%"),
            ("comp", r"Comprehensive Score:\s*([\d.]+)%")]
csv.field_size_limit(10 ** 9)
_lock = threading.Lock()


def _num(x):
    if x in ("", None):
        return None
    s = str(x).strip()
    try:
        v = float(s.strip("%"))
    except ValueError:
        return None
    return round(v * (100 if v <= 1 and "%" not in s else 1), 1)


def _sha(path):
    return hashlib.sha1(open(path, "rb").read()).hexdigest()


def ancast(pred, gold):
    key = hashlib.sha1((_sha(pred) + _sha(gold)).encode()).hexdigest()
    cached = os.path.join(CACHE, key + ".json")
    if os.path.exists(cached):
        try:
            return json.load(open(cached, encoding="utf-8"))
        except ValueError:
            pass
    out_dir = tempfile.mkdtemp(prefix="ancast-")
    try:
        a, b = os.path.join(out_dir, "p", "doc.umr"), os.path.join(out_dir, "g", "doc.umr")     # AnCast pairs files by name
        for src, dst in ((pred, a), (gold, b)):
            os.makedirs(os.path.dirname(dst))
            text = open(src, encoding="utf-8").read()
            text = re.sub(r"(?m)^(s\d+\w*:\s*-?\d+--?\d+)\s*,.*$", r"\1", text)                 # one span per alignment line
            with open(dst, "w", encoding="utf-8") as f:
                f.write(text)
        env = dict(os.environ, PYTHONPATH=os.path.join(PKG, "vendor", "umrancast"))
        r = subprocess.run([sys.executable, "-m", "ancast", "-p", a, "-g", b, "-s", "doc", "-o", os.path.join(out_dir, "o"), "--seed", "0"],
                           capture_output=True, text=True, env=env)
        log = r.stdout + r.stderr
        if r.returncode != 0:
            return {"error": log[-800:], "doc": {}, "sent": {}}
        res = {"doc": {}, "sent": {}}
        for name, pat in PATTERNS:
            m = re.search(pat, log)
            res["doc"][name] = round(float(m.group(1)), 1) if m else None
        files = [x for x in os.listdir(os.path.join(out_dir, "o")) if x.endswith(".csv")]
        for row in csv.DictReader(open(os.path.join(out_dir, "o", files[0]), encoding="utf-8")) if files else []:
            m = re.search(r"# ::\s*id (\d+)|# ::\s*snt\s*(\d+)", row.get("umr_gold") or "")
            if m:
                res["sent"][m.group(1) or m.group(2)] = {"ancast": _num(row.get("LRM F-Score")), "concept": _num(row.get("Concept Match F Score")),
                                                         "smatch": _num(row.get("Smatch Score"))}
    finally:
        shutil.rmtree(out_dir, ignore_errors=True)
    with _lock:
        os.makedirs(CACHE, exist_ok=True)
        tmp = "%s.%d.%d.tmp" % (cached, os.getpid(), threading.get_ident())
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(res, f)
        os.replace(tmp, cached)
    return res


def jumach(pred, gold):
    script = os.path.join(PKG, "vendor", "umrtools", "compare_umr.pl")
    try:
        p = subprocess.run(["perl", script, "GOLD", gold, "SYS", pred, "--tsv"], capture_output=True, text=True, timeout=1800)
    except subprocess.TimeoutExpired:
        return None
    for line in p.stdout.splitlines():
        cells = line.split("\t")
        if len(cells) >= 6 and cells[0].strip().startswith("ju"):
            return int(cells[3]), int(cells[4]), int(cells[5])
    return None
