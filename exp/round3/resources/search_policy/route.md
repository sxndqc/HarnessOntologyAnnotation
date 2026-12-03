Search the full guidelines in two steps: first say which kind of decision you are making, then search
the part of the guidelines that is about that kind of decision, with that part's own terms.

1. Name the task. For each decision you are unsure of, write down (in `notes/`, one line) which of these
   NLP tasks it is; one construction can need two (a light verb is both 1 and 2).

   | the decision is ... | NLP task | the guidelines' part | terms to search with |
   |---|---|---|---|
   | which concept a word or phrase gets, one concept or several, a word with no concept | concept identification, multi-word expressions | Part 3-1-1 Eventive concepts, Part 3-1-3 Concept-word mismatches, Part 2-2-2 | "multi-word", "light verb", "implicit event", "concept-word mismatch", "non-verbal clause" |
   | which sense (-01, -02 ...) of a predicate | word sense disambiguation, frame choice | Part 3-1-4 Word senses (and the PropBank frames) | "word senses", "sense", the lemma |
   | which numbered role an argument has, inverse roles | semantic role labelling | Part 3-2-1 Participant roles, Part 3-2-1-4 Table of verb meanings, Part 2-2-1 | "participant roles", "ARG0", ":ARG1-of", "valency", "inverse" |
   | a non-core role (time, place, manner, purpose, quantity, possessor ...) | semantic role labelling (adjuncts) | Part 3-2-2 Non-participant roles | ":temporal", ":place", ":manner", ":purpose", ":quant", ":mod", "modifiers" |
   | a named entity, its type, a date, a number | named entity recognition and typing, normalisation | Part 3-1-2 Named entities, Part 3-2-2-4, Part 3-2-2-5, Part 4-2-1-2 | "named entity", ":name", "date-entity", "quantity", "Time expressions" |
   | a relation between clauses (and, but, because, if, although) | discourse relation classification | Part 3-1-6 Discourse-relations | "discourse relations", "and", "contrast-91", "have-cause-91", "condition" |
   | an abstract predicate (have-rel-role, identity, possession, location) | relation extraction, copula analysis | Part 2-2-3 Abstract concepts, Part 3-1-3-6, Part 3-2-1-1-1 | "abstract concepts", "have-rel-role-92", "identity-91", "have-org-role-92", "non-verbal clauses" |
   | :aspect | aspect / event-type classification | Part 3-3-1 Aspect and its subsections | "aspect", "habitual", "state", "activity", "performance", "endeavor" |
   | :polarity, scope of negation or of a quantifier | negation detection, scope resolution | Part 3-3-3 Polarity, Part 3-1-5 Scope | "polarity", "scope", "negation" |
   | :refer-number, :refer-person, pronouns, :mode, :degree, :quant | morphological feature tagging | Part 3-3-2 to Part 3-3-6 | "refer-number", "refer-person", "Ref", "mode", "degree", "quant" |
   | which entities or events are the same, a subset | coreference resolution | Part 4-1 Coreference | "coreference", "same-entity", "same-event", "subset-of" |
   | the temporal relation of an event | temporal relation extraction | Part 4-2 Temporal Dependency, Part 4-2-2-1 Choosing the right temporal relation | "temporal dependency", "document-creation-time", "before", "contained", "overlap", "depends-on" |
   | how certain the author or a source is of an event, reported speech, conditions, purposes | factuality / modality detection | Part 4-3 Modal Dependency, Part 4-3-1-1 modstr values | "modal dependency", "modstr", "full-affirmative", "quot", "purpose", "condition", "modpred" |

2. Search that part. Put the part's name or its own terms first ("Participant roles ARG2", "Choosing the
   right temporal relation contained"), not the words of the sentence: the guidelines are written in
   English and use their own terms, so the words of a Chinese or English sentence rarely find the right
   passage. Read the heading of each passage that comes back: if it is not the part you named, the search
   missed; search again with that part's terms (or `--max 5`) instead of taking the first passage.

3. Decide from what you read, and write the decision; when the guidelines do not say, follow the
   examples in the abridged guidelines.
