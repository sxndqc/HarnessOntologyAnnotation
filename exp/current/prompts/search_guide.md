### How to search the guidelines

The tool matches your keywords literally against the text of the guidelines and returns one passage, the one
that contains most of them; if it is not the one you need, search again (the same keywords give the next one).
So search with the words the guidelines use for a topic, not with words of the document and not with a bare label (a label such as `:before` occurs in examples everywhere and brings back whatever
passage happens to contain it). Two or three keywords per call; one call per question.

Go through the document once and note which of the decisions below it calls for. Then search each one, read the
passage, and annotate by what it says, also where it differs from what you would have written.

| when the document has | what to settle | keywords that find the passage |
|---|---|---|
| any event (always) | the aspect value | `aspect` + one of `state`, `habitual`, `activity`, `endeavor`, `performance`, `event nominals` |
| a nominal or modifier that may be an event | whether it is an event at all | `eventive concepts`; `processes in modification and reference`; `states and entities` |
| a copula, a predicate adjective or noun, possession, location, existence | which abstract predicate and which roles | `non-verbal clauses` |
| a title, office, kinship or other role noun | `have-org-role-92` / `have-rel-role-92` and their roles | `have-org-role-92`; `have-rel-role-92` |
| a name | entity type and the form of `:name` | `named entities` |
| a relative clause or an agent/patient noun | inverse roles | `inverse participant roles` |
| a light verb, a compound or an idiom | one concept or two | `light verb constructions`; `multi-word concepts` |
| a date, a time, a duration, a number, a measure | `date-entity`, quantities, `:quant`, `:unit` | `date-entity`; `quantification`; `circumstantial temporals` |
| a modifier of a noun | `:mod`, `:possessor`, `:part-of` | `modifiers` + the relation name |
| but, although, because, if, in order to, and/or between clauses | the discourse relation | `discourse-relations` + one of `contrast`, `concessive`, `causal`, `conditional`, `purpose` |
| negation, a question, a command | `:polarity`, `:mode` | `polarity`; `mode` + `interrogative` |
| a pronoun, a plural, an omitted argument | `:refer-person`, `:refer-number` | `refer-person`; `refer-number` |
| any event (always) | its temporal parent and the relation, and what `(A :before B)` says | `temporal dependency`; `choosing the right temporal relation`; `time expressions` |
| any event (always) | its modal parent and strength | `modal dependency structure`; `modstr values` |
| said, thought, reported | the conceiver chain | `quot relation` |
| want, plan, try, hope, can, must, should | events under a modal event | `events under the scope of a modal event`; `future events and deontic modality` |
| a purpose or a condition clause | their modal treatment | `purpose relation`; `condition relation` |
| the same entity or event mentioned again | coreference and its direction | `entity coreference`; `event coreference` |

Worked examples (the sentences are invented).

1. "The committee plans to visit the plant in May." Two questions: the strength of *visit* under *plans*, and
   where *visit* goes in time. Search `events under the scope of a modal event`: the passage says the event
   under a modal event takes that event as its modal parent, not `author`. Search `choosing the right
   temporal relation`: the passage gives the order of preference for a reference time (a time expression of
   the clause first). So: `(author :full-affirmative s1p)`, `(s1p :neutral-affirmative s1v)`, and `(s1d :contained s1v)` with
   `s1d` the `date-entity` for May.
2. "她 是 这 家 公司 的 经理 。" The question is how a title is written. Search `have-org-role-92`: the passage
   on non-verbal clauses gives ARG1 the person, ARG2 the organization, ARG3 the title. So the root is
   `have-org-role-92` with `:ARG1` the person, `:ARG2` 公司, `:ARG3` 经理, `:aspect state`, and no node for 是.
3. "He said the bridge had collapsed." Search `quot relation`: the passage says the author is certain of the
   speaker's saying, and the speaker is the conceiver of the content. So `(author :full-affirmative s1s)`,
   `(author :full-affirmative s1p)`, `(s1p :full-affirmative s1c)`, and `s1c` carries `:quote s1s`.
