"""Write the task descriptions of round 3: prompts/<template>.TASK.md (wording r1) and prompts-r2/ (wording r2).

    python3 scripts/make_prompts.py

Every condition is built from the same parts, so that two conditions differ only in the resource they give.
r1 keeps the wording of review-round2/prompts (the first round), r2 that of review-round2/prompts-r2 (the same
content in other words); the parts new in round 3 are written in both wordings here.

What a condition gives, and how:
  guideline   "abridged" (the abridged guidelines, *in the prompt*), "full" (the full guidelines, in the
              prompt), "oneline" (one sentence, in the prompt); the file is also in guidelines/. "file":
              the full guidelines only as a file in guidelines/, nothing of them in the prompt (as
              review-round2's s1-full; the round-3 g2-full-file).
  tools       search_guidelines, propbank_lookup, search_annotations (commands in tools/), and the optional
              umr_inventory, validate_umr (see EXPERIMENTS.md, E2b)
  blocks      fewshot_fixed / fewshot_retrieved (gold examples, in the prompt), notes (notes learned by
              reflection, in the prompt), search_policy (how to search the guidelines, in the prompt),
              oracle (the guideline sections the document needs, in the prompt)

The whole task description is sent as the prompt (pipeline/run_codex.py, "inline_task"), and also written
to TASK.md. Placeholders left for the runner: {lang} {lang_label} {doc_id} {n} {sentences} and, where a
condition has them, {guideline_text} {fewshot} {notes} {search_policy} {oracle_sections}.
"""
import os
import textwrap

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------------ the conditions

CONDITIONS = {
    # E1 guidelines as context and as something to search
    "g0-oneline":        dict(guideline="oneline", tools=[], blocks=[]),
    "g1-abridged":       dict(guideline="abridged", tools=[], blocks=[]),
    "g2-full-file":      dict(guideline="file", tools=[], blocks=[]),
    "g2-full-ctx":       dict(guideline="full", tools=[], blocks=[]),
    "g3-search":         dict(guideline="abridged", tools=["search_guidelines"], blocks=[]),
    "g3-search-policy":  dict(guideline="abridged", tools=["search_guidelines"], blocks=["search_policy"]),
    "g3-oracle":         dict(guideline="abridged", tools=[], blocks=["oracle"]),
    # E2 lexicons and other tools
    "l1-propbank":       dict(guideline="abridged", tools=["propbank_lookup"], blocks=[]),
    "l2-inventory":      dict(guideline="abridged", tools=["umr_inventory"], blocks=[]),
    "l3-validate":       dict(guideline="abridged", tools=["validate_umr"], blocks=[]),
    # E3 gold data
    "d1-fewshot-fixed":  dict(guideline="abridged", tools=[], blocks=["fewshot_fixed"]),
    "d2-fewshot-retr":   dict(guideline="abridged", tools=[], blocks=["fewshot_retrieved"]),
    "d3-gold-search":    dict(guideline="abridged", tools=["search_annotations"], blocks=[]),
    "d4-notes":          dict(guideline="abridged", tools=[], blocks=["notes"]),
    # everything together
    "s3-all-clean":      dict(guideline="abridged", tools=["search_guidelines", "propbank_lookup",
                                                            "search_annotations"], blocks=[]),
    "s3-all-notes":      dict(guideline="abridged", tools=["search_guidelines", "propbank_lookup",
                                                            "search_annotations"], blocks=["notes"]),
}

# ------------------------------------------------------------------ the parts, in two wordings

INTRO = {
    "r1": """# Task: the UMR of a whole document

You annotate a whole document in Uniform Meaning Representation (UMR): every sentence's sentence-level
graph, then all the document-level relations (temporal, modal, coreference) of the document. The document
is under **Input** at the end, one sentence per line. Work in this directory only. Write the answer to
`answer.txt` (see Output format). You may keep notes in `notes/`. This whole task description is also in
`TASK.md`.

**Make the annotation as correct as you can.** It is compared, node by node and relation by relation,
with an expert gold annotation made by these guidelines, so every concept, sense, role, attribute value
and document-level relation counts. Take the time this needs:

""",
    "r2": """# Task: the UMR of a whole document

Your job is the Uniform Meaning Representation (UMR) annotation of a whole document: a sentence-level
graph for each sentence, followed by the document-level relations of the whole document (temporal, modal,
coreference). You find the document at the end, under **Input**, with one sentence on each line. Stay in
this directory. The answer goes into `answer.txt` (see Output format), and `notes/` is yours for notes.
`TASK.md` holds this same task description.

**Accuracy is what matters here.** Experts annotated the same document by these guidelines, and your
annotation is checked against theirs node by node and relation by relation: each concept, sense, role,
attribute value and document-level relation is counted. Work as carefully and for as long as that takes:

""",
}

AIM_READ = {
    "r1": """- Read the guidelines below carefully before you start, and go back to them for every decision you are
  not sure of: the concept and its sense, the numbered and non-core roles, abstract concepts and named
  entities, aspect, modal strength, polarity, and the temporal, modal and coreference relations.
- Follow the examples: when a sentence has a construction an example shows, annotate it the way the
  example does.
""",
    "r2": """- The examples are the model to follow: a construction that an example shows is annotated the way that
  example annotates it.
- Start by reading the guidelines below closely. Whenever a decision is uncertain, return to them: which
  concept and which sense, a numbered or a non-core role, abstract concepts and named entities, aspect,
  modal strength, polarity, and the temporal, modal and coreference relations.
""",
}

AIM_READ_FILE = {       # g2-full-file: the guidelines are a file, as in review-round2's s1-full
    "r1": """- Read the guidelines carefully before you start, and go back to them for every decision you are not
  sure of: the concept and its sense, the numbered and non-core roles, abstract concepts and named
  entities, aspect, modal strength, polarity, and the temporal, modal and coreference relations.
- Follow the examples: when a sentence has a construction an example shows, annotate it the way the
  example does.
- Do not guess when you can check: the answer to almost every question is in the guidelines file and its
  examples; look it up there rather than answer from memory.
""",
    "r2": """- The examples are the model to follow: a construction that an example shows is annotated the way that
  example annotates it.
- Start by reading the guidelines closely. Whenever a decision is uncertain, return to them: which concept
  and which sense, a numbered or a non-core role, abstract concepts and named entities, aspect, modal
  strength, polarity, and the temporal, modal and coreference relations.
- Check instead of guessing: the answer to almost every question is in the guidelines file and its
  examples; look it up there rather than answer from memory.
""",
}

AIM_ONELINE = {
    "r1": "",
    "r2": "",
}

AIM_CHECK = {
    "r1": """- Before you go on to the next sentence, check the graph against the guidelines once more: every word
  that carries meaning has its concept, every event its aspect, every role the right direction; and at
  the end check that the document-level relations cover every event and entity the guidelines ask for.
""",
    "r2": """- Finish each sentence with one more check of its graph against the guidelines before moving on: a concept
  for every word that carries meaning, an aspect for every event, the right direction for every role. When
  the document is done, make sure the document-level relations cover every event and entity the guidelines
  ask for.
""",
}

AIM_TOOL = {
    "search_guidelines": {
        "r1": "search the full guidelines with `tools/search_guidelines.py` whenever the abridged guidelines do "
              "not settle a case",
        "r2": "search the full guidelines with `tools/search_guidelines.py` whenever the abridged guidelines do "
              "not settle a case",
    },
    "propbank_lookup": {
        "r1": "look up every predicate in PropBank with `tools/propbank_lookup.py` before you choose its sense "
              "and numbered roles",
        "r2": "look up every predicate in PropBank with `tools/propbank_lookup.py` before you choose its sense "
              "and numbered roles",
    },
    "search_annotations": {
        "r1": "look up how the gold data annotates a construction, a word or a relation with "
              "`tools/search_annotations.py`",
        "r2": "look up how the gold data annotates a construction, a word or a relation with "
              "`tools/search_annotations.py`",
    },
    "umr_inventory": {
        "r1": "look up every role, abstract concept, entity type and attribute value you use with "
              "`tools/umr_inventory.py`",
        "r2": "look up every role, abstract concept, entity type and attribute value you use with "
              "`tools/umr_inventory.py`",
    },
    "validate_umr": {
        "r1": "check each sentence's graph, and at the end the whole answer, with `tools/validate_umr.py`, and "
              "fix what it reports",
        "r2": "check each sentence's graph, and at the end the whole answer, with `tools/validate_umr.py`, and "
              "fix what it reports",
    },
}


def aim_tools(tools, w):
    n = {1: "the tool", 2: "the two tools", 3: "the three tools"}.get(len(tools), "the tools")
    parts = [AIM_TOOL[t][w] for t in tools]
    joined = parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + ", and " + parts[-1]
    if w == "r1":
        text = ("- Do not guess when you can check: use %s (see Tools): %s. Look things up as often as you need: "
                "many lookups are expected." % (n, joined))
    else:
        text = ("- Check instead of guessing: use %s (see Tools): %s. Look things up as often as you need: many "
                "lookups are expected." % (n, joined))
    return textwrap.fill(text, 106, subsequent_indent="  ", break_on_hyphens=False, break_long_words=False) + "\n"


AIM_NOTES = {
    "r1": """- Follow the notes under **Notes from earlier annotations**: they were learned by comparing earlier
  annotations made by this task with the expert gold annotations of other documents.
""",
    "r2": """- The section **Notes from earlier annotations** was learned by comparing earlier annotations made by
  this task with the experts' gold annotations of other documents: follow it.
""",
}

AIM_FEWSHOT = {
    "r1": """- Follow the gold examples under **Gold examples**: they are annotated by the same experts as the gold
  you are compared with. When a sentence has a word or construction an example has, annotate it the way
  the example does.
""",
    "r2": """- The section **Gold examples** holds annotations by the same experts as the gold you are compared with:
  a word or construction that an example has is annotated the way the example annotates it.
""",
}

GUIDE = {
    "abridged": {
        "r1": """## Guidelines

The UMR guidelines, abridged (about 14,000 characters; also in `guidelines/umr_guidelines_abridged.md`).
Read all of them before you start.

<guidelines>
{guideline_text}
</guidelines>
""",
        "r2": """## Guidelines

Below are the UMR guidelines in an abridged form (about 14,000 characters; the same text is in
`guidelines/umr_guidelines_abridged.md`). Read them through before starting.

<guidelines>
{guideline_text}
</guidelines>
""",
    },
    "full": {
        "r1": """## Guidelines

The full UMR guidelines (umr4nlp/umr-guidelines, about 366,000 characters, with many examples; also in
`guidelines/umr_guidelines.md`). They often write the older short names (AUTH, DCT, FullAff, :modstr);
your answer uses the release names listed under Output format.

<guidelines>
{guideline_text}
</guidelines>
""",
        "r2": """## Guidelines

Below are the complete UMR guidelines (umr4nlp/umr-guidelines, about 366,000 characters, with many
examples; the same text is in `guidelines/umr_guidelines.md`). Where they use the older short names
(AUTH, DCT, FullAff, :modstr), write the release names listed under Output format instead.

<guidelines>
{guideline_text}
</guidelines>
""",
    },
}

GUIDE["file"] = {
    "r1": """## Guidelines

`guidelines/umr_guidelines.md`: the full UMR guidelines (umr4nlp/umr-guidelines, about 366,000
characters, with many examples). It is long: read it in parts and search it (for example with `rg` or
`grep -n`) for the terms of a case. Read the parts this document needs before you start, and go back to
it for every decision you are not sure of. It often writes the older short names (AUTH, DCT, FullAff,
:modstr); your answer uses the release names listed under Output format.
""",
    "r2": """## Guidelines

`guidelines/umr_guidelines.md` holds the complete UMR guidelines (umr4nlp/umr-guidelines, about 366,000
characters, with many examples). It is too long to take in at once: read it part by part and search it
(`rg` or `grep -n`, for example) for the terms of a case. Before you start, read the parts this document
needs; come back to it whenever a decision is uncertain. Where it uses the older short names (AUTH, DCT,
FullAff, :modstr), write the release names listed under Output format instead.
""",
}

TOOL_DOC = {
    "search_guidelines": """`python3 tools/search_guidelines.py KEYWORD [KEYWORD ...] [--max N]` searches the full UMR guidelines and
prints the matching passages with their headings (at most N, 1-10, default 3). Search with the terms the
guidelines would use (`aspect`, `have-rel-role-92`, `:quant`, "modal strength", `reentrancy`), and look up
each kind of construction the document has before you annotate it.
""",
    "propbank_lookup": """`python3 tools/propbank_lookup.py --language {lang} LEMMA [LEMMA ...]` prints the PropBank rolesets of up
to 20 lemmas: each roleset's id, its numbered roles and its examples. Look up every predicate (verbs, and
nouns and adjectives that take arguments); compare the rolesets' meanings and examples with the sentence
and take the one that fits. Give all lemmas of a sentence in one call.
""",
    "search_annotations": """`python3 tools/search_annotations.py --language {lang} KEYWORD [KEYWORD ...] [--max N]` prints gold UMR
annotations of whole training sentences (other documents) that contain the keywords (at most N, 1-10,
default 3): words of the text, concepts (`have-org-role-92`), roles (`:ARG1-of`), attribute values
(`:aspect state`), document-level relations (`:same-entity`). They are annotated by the same experts as
the gold you are compared with: for each sentence, look up the words and constructions you are not sure
of before you annotate it, and follow what the gold does.
""",
    "umr_inventory": """`python3 tools/umr_inventory.py TERM [TERM ...]` prints the entry of each UMR role (`:ARG1-of`,
`:possessor`, `:temporal`), abstract concept (`have-org-role-92`, `identity-91`), named-entity type
(`city`, `government-organization`), attribute and value (`:aspect state`, `:refer-number`), and
document-level relation (`:contained`, `:same-entity`, `neutral-affirmative`): what it means, which roles
it takes, one short example, and the names it replaces (AUTH, DCT, :modstr). `--list roles|concepts|types|
attributes|relations` prints the whole list of one kind. An unknown term is answered with the closest names.
""",
    "validate_umr": """`python3 tools/validate_umr.py FILE [--sentence N]` reads an answer in the format of Output format (a
whole answer, or one sentence's part with `--sentence N`) and prints every problem it finds: a graph that
does not parse, a variable that does not start with `s` + N or is used twice, a role or attribute value
that is not a UMR name, an event without `:aspect`, a document-level relation whose end is not a variable
of the document or a constant, an old name (AUTH, DCT, FullAff, :modstr). It does not judge meaning.
""",
}

TOOLS_HEAD = "## Tools\n\nCommands in `tools/` (run them in the shell, from this directory):\n\n"
NO_TOOLS = {
    "r1": "There are no lookup tools in this condition: use only what is given here and what you know.",
    "r2": "This condition has no lookup tools: work from what is given here and from what you know.",
}
ONLY_DIR = {
    "r1": "Use only this directory: the files and the commands described here. Do not search the web and do not "
          "read anything outside this directory (the tools read their own data).",
    "r2": "Do not use anything outside this directory: no web search, no files elsewhere (the tools read their "
          "own data). Only the files and commands described here are yours to use.",
}

BLOCK = {
    "search_policy": {
        "r1": "## How to search the guidelines\n\n{search_policy}\n",
        "r2": "## How to search the guidelines\n\n{search_policy}\n",
    },
    "oracle": {
        "r1": """## Guideline sections for this document

The sections of the full guidelines that bear on the constructions of this document, in the order of
the guidelines. Read them before you start; they take precedence over your memory of UMR.

{oracle_sections}
""",
        "r2": """## Guideline sections for this document

These are the parts of the full guidelines that concern the constructions in this document, in the order
they appear in the guidelines. Read them first; where they and your memory of UMR differ, they win.

{oracle_sections}
""",
    },
    "fewshot_fixed": {
        "r1": """## Gold examples

Gold annotations of sentences of the training data (other documents), chosen once for all documents to
show the main kinds of construction; the last one is a whole short document with its document-level
relations.

{fewshot}
""",
        "r2": """## Gold examples

These are expert gold annotations of training sentences from other documents, picked once (the same for
every document) to cover the main kinds of construction; the last one is a whole short document together
with its document-level relations.

{fewshot}
""",
    },
    "fewshot_retrieved": {
        "r1": """## Gold examples

Gold annotations of training sentences (other documents) that share the most words with the sentences of
this document, up to three per sentence, with their document-level relations.

{fewshot}
""",
        "r2": """## Gold examples

For each sentence of this document, up to three expert gold annotations of training sentences (from other
documents) that share the most words with it, together with their document-level relations.

{fewshot}
""",
    },
    "notes": {
        "r1": "## Notes from earlier annotations\n\n{notes}\n",
        "r2": "## Notes from earlier annotations\n\n{notes}\n",
    },
}

ONELINE_GUIDE = {
    "r1": "## Guidelines\n\n{guideline_text}\n",
    "r2": "## Guidelines\n\n{guideline_text}\n",
}


def output_format(w):
    """The Output format and Input sections: as in review-round2, with the example sentence of the test file
    en-0008 replaced by a sentence of the clean training data (english_umr-0002)."""
    src = open(os.path.join(os.path.dirname(PKG), "review-round2", "prompts" if w == "r1" else "prompts-r2",
                            "s3-all.TASK.md"), encoding="utf-8").read()
    text = src[src.index("## Output format"):]
    old_graph = text[text.index("    (s1t / taste-01\n"):text.index("        :aspect performance)\n") +
                     len("        :aspect performance)\n")]
    new_graph = ('    (s1l / leave-02\n        :ARG0 (s1p / person\n            :name (s1n / name :op1 "Lindsay"))\n'
                 '        :purpose (s1e / eat-01\n            :ARG0 s1p\n            :ARG1 (s1l2 / lunch)\n'
                 '            :aspect performance)\n        :aspect performance)\n')
    text = text.replace(old_graph, new_graph)
    i = text.index("    (d / document\n")
    j = text.index(":coref ((s1p :same-entity s2p)))\n", i) + len(":coref ((s1p :same-entity s2p)))\n")
    new_doc = ("    (d / document\n        :temporal ((document-creation-time :before s1l)\n"
               "                   (s1l :after s1e)\n                   (s1l :before s2c))\n"
               "        :modal ((root :modal author)\n                (author :full-affirmative s1l)\n"
               "                (author :full-affirmative s2c))\n        :coref ((s1p :same-entity s2p)))\n")
    text = text[:i] + new_doc + text[j:]
    text = text.replace('(in English its lemma: `taste-01` for "tasted")', '(in English its lemma: `leave-02` for "left")')
    assert "taste" not in text and "Edmund" not in text, "the en-0008 example is still there"
    return text


def wrap(text):
    return textwrap.fill(text, 106, break_on_hyphens=False, break_long_words=False)


def task(name, spec, w):
    out = [INTRO[w]]
    if spec["guideline"] == "file":
        out.append(AIM_READ_FILE[w])
    elif spec["guideline"] != "oneline":
        out.append(AIM_READ[w])
    if "fewshot_fixed" in spec["blocks"] or "fewshot_retrieved" in spec["blocks"]:
        out.append(AIM_FEWSHOT[w])
    if spec["tools"]:
        out.append(aim_tools(spec["tools"], w))
    if "notes" in spec["blocks"]:
        out.append(AIM_NOTES[w])
    out.append(AIM_CHECK[w])
    out.append("\n")
    out.append(GUIDE[spec["guideline"]][w] if spec["guideline"] != "oneline" else ONELINE_GUIDE[w])
    out.append("\n")
    for b in ("search_policy", "oracle", "fewshot_fixed", "fewshot_retrieved", "notes"):
        if b in spec["blocks"]:
            out.append(BLOCK[b][w] + "\n")
    if spec["tools"]:
        out.append(TOOLS_HEAD + "\n".join(TOOL_DOC[t] for t in spec["tools"]) + "\n" + wrap(ONLY_DIR[w]) + "\n\n")
    else:
        out.append("## Tools\n\n" + wrap(NO_TOOLS[w] + " " + ONLY_DIR[w]) + "\n\n")
    out.append(output_format(w))
    return "".join(out)


def main():
    for w, folder in (("r1", "prompts"), ("r2", "prompts-r2")):
        os.makedirs(os.path.join(PKG, folder), exist_ok=True)
        for name, spec in CONDITIONS.items():
            with open(os.path.join(PKG, folder, name + ".TASK.md"), "w", encoding="utf-8") as f:
                f.write(task(name, spec, w))
    print("wrote %d templates x 2 wordings" % len(CONDITIONS))


if __name__ == "__main__":
    main()
