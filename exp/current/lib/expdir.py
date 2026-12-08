"""The folder of the experiment a script works on: experiments/<name> under exp/current.

Chosen by --exp <name> on the command line, else by the environment variable UMR_EXP, else the only folder there is.
Everything outside experiments/ (resources, prompts, lib, tools, the scripts) is shared by all experiments.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def pick():
    base = os.path.join(ROOT, "experiments")
    name = os.environ.get("UMR_EXP")
    if "--materials" in sys.argv[:-1]:               # prepare.py works on a material set, not on an experiment
        return os.path.join(ROOT, "materials", sys.argv[sys.argv.index("--materials") + 1])
    if "--exp" in sys.argv[:-1]:
        name = sys.argv[sys.argv.index("--exp") + 1]
    names = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
    if name is None and len(names) == 1:
        name = names[0]
    if name not in names:
        raise SystemExit("give --exp <name>, one of: " + ", ".join(names))
    return os.path.join(base, name)


def config(exp):
    """The experiment's config.json; with "materials": "<name>" the design of materials/<name>/design.json (documents,
    conditions, system prompts) is read first and the experiment's own keys (model, effort) are laid over it."""
    import json
    own = json.load(open(os.path.join(exp, "config.json"), encoding="utf-8"))
    if own.get("materials"):
        base = json.load(open(os.path.join(ROOT, "materials", own["materials"], "design.json"), encoding="utf-8"))
        base.update(own)
        return base
    return own


def materials(exp):
    """Where the experiment's documents (data/) and prepared examples (prepared/) are: materials/<name> if its config
    names one, else the experiment folder itself."""
    import json
    own = json.load(open(os.path.join(exp, "config.json"), encoding="utf-8"))
    return os.path.join(ROOT, "materials", own["materials"]) if own.get("materials") else exp
