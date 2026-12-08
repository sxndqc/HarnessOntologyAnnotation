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
    if "--exp" in sys.argv[:-1]:
        name = sys.argv[sys.argv.index("--exp") + 1]
    names = sorted(d for d in os.listdir(base) if os.path.isdir(os.path.join(base, d)))
    if name is None and len(names) == 1:
        name = names[0]
    if name not in names:
        raise SystemExit("give --exp <name>, one of: " + ", ".join(names))
    return os.path.join(base, name)
