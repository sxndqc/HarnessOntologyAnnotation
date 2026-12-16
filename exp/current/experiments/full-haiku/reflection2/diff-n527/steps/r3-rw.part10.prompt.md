An annotator, a language model, annotates documents in Uniform Meaning Representation (UMR). It works by the specification below, with a PropBank lookup and a search of the full UMR guidelines, and before every annotation it reads a list of notes. You write these notes. Below are the specification, the current notes and practice material: documents the annotator annotated twice (two independent runs with the current notes, the same tools), each with the gold annotation and, for each run, a list of every difference between the run and the gold. Change the notes so that the annotator's next annotations of other documents come closer to the gold.

## Specification

# UMR specification sheet

The labels and formal rules of Uniform Meaning Representation (UMR), Stage 1, with the names of the UMR 2.2
release data. Its lists of abstract concepts, abstract rolesets and roles follow the UMR tool's lists
("AC Lists for UMR tool"). It lists what may be written and in which form. It does not define the categories, say when
each applies, or give examples: that is in the full guidelines.

## 1. Form

- Sentence level: one rooted directed graph per sentence in PENMAN notation, `(variable / concept :relation child ...)`.
- Document level: lists of triples `(parent :relation child)` in three groups, `:temporal`, `:modal`, `:coref`.
- Variables: `s` + sentence number + a letter (+ a digit if needed): `s3p`, `s3p2`. Each defined once in the
  document. A node used a second time in its sentence is written as its variable alone.
- Inverse relation: any relation can be written `:<relation>-of` with parent and child exchanged (`:ARG0-of`).

## 2. Concepts

**Event concepts**: `<lemma>-NN`, NN the two-digit PropBank sense (English lemma; Chinese word as written).
A predicate with no PropBank entry: `<word>-00`.

**Other lexical concepts** (entities, properties, modifiers): the word itself (English lemma; Chinese word as written).

### 2.1 Abstract concepts

- basic: `person`, `thing`, `place`, `manner`, `event`, `name`, `umr-unknown` (a questioned element),
  `umr-choice` (`:opN`), `truth-value` (`:polarity-of`), `umr-unintelligible`, `umr-empty`
- discourse relations, children `:op1`, `:op2`, ...: `and`, `or`, `inclusive-disj`, `exclusive-disj`, `and-but`,
  `consecutive`, `additive`, `and-unexpected`, `and-contrast`; `multi-sentence` with children `:snt1`, `:snt2`, ...
- entities: `date-entity` (`:calendar`, `:century`, `:day`, `:dayperiod`, `:decade`, `:era`, `:month`, `:quarter`,
  `:season`, `:time`, `:timezone`, `:weekday`, `:year`, `:year2`), `ordinal-entity` (`:value`, `:range`,
  `:range-start`), `string-entity`, `url-entity`, `percentage-entity`, `phone-number-entity`,
  `email-address-entity` (each `:value`), `score-entity` (`:opN`)
- intervals and others: `date-interval`, `value-interval`, `slash` (each `:op1`, `:op2`), `between` (`:op1`-`:op3`),
  `emoticon` (`:value`), `relative-position` (`:op1`, `:quant`, `:direction`)
- math: `less-than`, `more-than`, `at-least`, `at-most` (each `:op1`); `sum-of`, `product-of`, `ratio-of`,
  `difference-of`, `quotient-of` (`:opN`); `power-of`, `root-of`, `logarithm-of` (`:op1`, `:op2`)
- quantities, each with `:quant` and `:unit` (a few with `:scale`): `monetary-quantity`, `distance-quantity`,
  `area-quantity`, `volume-quantity`, `temporal-quantity`, `frequency-quantity`, `speed-quantity`,
  `acceleration-quantity`, `mass-quantity`, `force-quantity`, `pressure-quantity`, `energy-quantity`,
  `power-quantity`, `charge-quantity`, `potential-quantity`, `resistance-quantity`, `inductance-quantity`,
  `magnetic-field-quantity`, `magnetic-flux-quantity`, `radiation-quantity`, `fuel-consumption-quantity`,
  `numerical-quantity`, `information-quantity`, `concentration-quantity`, `catalytic-activity-quantity`,
  `angle-quantity`; with `:quant` and `:scale`: `acidity-quantity`, `seismic-quantity`; `temperature-quantity`
  (`:quant`, `:unit`, `:scale`)

### 2.2 Abstract rolesets

Non-verbal clause predicates:

| roleset | ARG1 | ARG2 | ARG3 | ARG4 | ARG5 |
|---|---|---|---|---|---|
| `have-91` (thetic possession) | possessor | possessum | | | |
| `belong-91` (predicative possession) | possessum | possessor | | | |
| `exist-91` (thetic location) | location | theme | | | |
| `have-place-91` (predicative location; the tool's list also has `have-location-91` for it) | entity | location | | | |
| `have-mod-91` (property predication) | event or entity | modifier | | | |
| `have-role-91` (object predication) | first entity | second entity | category of ARG1 | category of ARG2 | |
| `have-rel-role-92` (interpersonal relation) | entity A | entity B | role of A | role of B | case or contract |
| `have-org-role-92` (person and organization) | office holder | organization | role or title | description of responsibility | |
| `identity-91` (equation) | theme | equated referent | | | |

Discourse-relation rolesets, ARG1 the main clause:

| roleset | ARG2 |
|---|---|
| `but-91` | contrastive clause |
| `contrast-91` | the clause contrasted |
| `unexpected-co-occurrence-91` | the unexpected clause |
| `have-condition-91` (`:condition`) | condition |
| `have-concession-91` (`:concession`) | concession |
| `have-concessive-condition-91` (`:concessive-condition`) | concessive condition |
| `have-apprehensive-91` (`:apprehensive`) | apprehensive |
| `have-pure-addition-91` (`:pure-addition`) | additive |
| `instead-of-91` (`:substitute`) | ARG1 this, ARG2 instead of that |
| `subtract-91` (`:subtraction`) | exception |

Reifications of roles, `have-<role>-91` with ARG1 the node the role starts from and ARG2 the node it points to:
`have-actor-91`, `have-undergoer-91`, `have-theme-91`, `have-experiencer-91`, `have-force-91`, `have-causer-91`,
`have-stimulus-91`, `have-companion-91`, `have-affectee-91`, `have-recipient-91`, `have-temporal-91`,
`have-instrument-91`, `have-manner-91`, `have-place-91`, `have-direction-91`, `have-path-91`, `have-goal-91`,
`have-start-91`, `have-source-91`, `have-extent-91`, `have-frequency-91`, `have-duration-91`, `have-purpose-91`,
`have-cause-91`, `have-reason-91`, `have-part-91`, `have-group-91`, `have-material-91`, `have-topic-91`,
`have-vocative-91`, `have-medium-91`, `have-age-91`, `have-example-91`, `have-mod-91`, `have-other-role-91`,
`have-ord-91`, `have-name-91`, `have-value-91`, `have-unit-91`, `have-polarity-91`, `have-list-item-91`,
`have-mode-91`. Named differently: `have-91` for the possessor relation, `be-polite-91` for `:polite`,
`have-degree-92` for `:degree` (ARG1 event, ARG2 intensifier, downtoner or equal), and
`have-quant-91`: ARG1 event or entity, ARG2 quantity, ARG3 degree mention, ARG4 compared to, ARG5 superlative
(reference to superset), ARG6 consequence.

Implicit rolesets:

| roleset | roles |
|---|---|
| `have-degree-91` (comparative, superlative, sufficiency) | ARG1 entity characterized, ARG2 attribute, ARG3 degree itself, ARG4 compared to, ARG5 superlative (reference to superset), ARG6 threshold of sufficiency |
| `include-91` | ARG1 subset, ARG2 superset, ARG3 relative size of the subset |
| `rate-entity-91` | ARG1 quantity (default 1), ARG2 per quantity, ARG3 regular interval between events, ARG4 entity on which the recurring event happens |
| `correlate-91` (the X-er, the Y-er) | ARG1 first item, ARG2 second item |
| `resemble-91` | ARG1 the copy, ARG2 the original |
| `infer-91` | ARG0 inference-maker, ARG1 belief, ARG2 source of belief |
| `mean-91` | ARG0 agent, ARG1 element containing meaning, ARG2 meaning, ARG3 perceiver |
| `have-experience-91` | ARG1 experiencer, ARG2 experience, ARG3 stimulus |
| `weather-91` | ARG1 location, ARG2 environmental condition |
| `score-on-scale-91` | ARG1 score, ARG2 worst score, ARG3 best score |
| `byline-91` | ARG1 news organization, ARG2 author, ARG3 photographer or illustrator, ARG4 translator, ARG5 means |
| `publication-91` | ARG0 author, ARG1 title, ARG2 abstract, ARG3 full text, ARG4 venue, ARG5 volume, ARG6 issue, ARG7 pages, ARG8 id, ARG9 editor |
| `cite-91` | ARG1 publication, ARG2 citation string |
| `hyperlink-91` | ARG1 text hyperlinked, ARG3 `url-entity` |
| `street-address-91` | ARG1 street number, ARG2 street, ARG3 unit, ARG4 city, ARG5 state or province, ARG6 zip code, ARG7 country |
| `course-91` | ARG1 topic, ARG2 number, ARG3 section, ARG4 institution, ARG5 instructor |
| `distribution-range-91` | ARG1 center, ARG2 lower bound, ARG3 upper bound, ARG4 radius, ARG5 confidence, ARG6 deviation, ARG7 type of distribution |
| `statistical-test-91` | ARG1 finding, ARG2 p-value, ARG3 r-squared, ARG4 significance test, ARG5 alternative hypothesis |

**Names of AMR and of earlier UMR versions that are not used**, with what is written instead:

| not used | written instead |
|---|---|
| `have-org-role-91` (ARG0-ARG3) | `have-org-role-92`, each argument one number higher (ARG1-ARG4) |
| `have-rel-role-91` (ARG0-ARG4) | `have-rel-role-92`, each argument one number higher (ARG1-ARG5) |
| `be-located-at-91` | `have-place-91` (`have-location-91`), same arguments |
| `be-temporally-at-91` | `have-temporal-91`, same arguments |
| `be-from-91` | `have-start-91` or `have-source-91` |
| `be-destined-for-91` | `have-goal-91` or `have-recipient-91` |
| `have-li-91` | `have-list-item-91` |
| `regardless-91` | `have-concessive-condition-91` |
| `have-degree-of-resemblance-91` | `resemble-91` or `have-degree-91` |
| `have-subevent-91`, `request-confirmation-91`, `request-response-91`, `have-range-91` | nothing: no UMR form |

A predicate that AMR used both for a word and as the reification of a role is, as a reification, replaced
by the `-91` roleset. The PropBank sense stays in use where the word itself is the predicate of the sentence.

| AMR reification | UMR roleset | arguments |
|---|---|---|
| `cause-01` | `have-cause-91` or `have-reason-91` | old ARG1 (the event) is ARG1, old ARG0 (cause, reason) is ARG2 |
| `accompany-01` | `have-companion-91` | old ARG0 (companion) is ARG2 |
| `benefit-01` | `have-affectee-91` | old ARG1 (benefactive) is ARG2, the event is ARG1 |
| `last-01` | `have-duration-91` | same numbers |
| `concern-02` | `have-topic-91` | old ARG0 is ARG1, old ARG1 (topic) is ARG2 |
| `age-01` | `have-age-91` | same numbers (ARG1 entity, ARG2 age) |
| `exemplify-01` | `have-example-91` | old ARG0 (example) is ARG2, old ARG1 is ARG1 |
| `have-03` | `have-91` | old ARG0 (possessor) is ARG1, old ARG1 (possessum) is ARG2 |
| `except-01` | `subtract-91` | old ARG2 (main clause) is ARG1, old ARG1 (exception) is ARG2 |
| `exist-01` | `exist-91` | ARG1 location, ARG2 theme |

**Modal predicates of AMR** are not concepts when no word of the sentence expresses them: the event that was
their argument carries the modal strength instead.

| AMR predicate | its argument now has |
|---|---|
| `possible-01` (ARG1), `permit-01` (ARG1), `recommend-01` (ARG1) | `neutral-affirmative` |
| `probable-01` (ARG1), `likely-01` (ARG1), `obligate-01` (ARG2), `infer-01` (ARG1) | `partial-affirmative` |
| `wish-01` (ARG1) | not fixed in the tool's list |

The tool's list marks `but-91` as probably not to be used in English.

### 2.3 Named entities

**Named-entity types** (the concept of a node that has `:name`):

- `person`, `individual-person`, `animal`, `plant`, `language`, `nationality`
- `social-group`: `family`, `ethnic-group`, `regional-group`, `religious-group`, `clan`, `organization`,
  `international-organization`, `business`, `company`, `government-organization`, `political-organization`,
  `political-party`, `criminal-organization`, `armed-organization`, `military`, `academic-organization`,
  `school`, `university`, `research-institute`, `association`, `sports-organization`, `team`, `league`,
  `religious-organization`
- `geographic-entity`: `ocean`, `sea`, `lake`, `river`, `gulf`, `bay`, `strait`, `peninsula`, `mountain`,
  `volcano`, `valley`, `canyon`, `island`, `desert`, `forest`, `location`
- `celestial-body`: `moon`, `planet`, `star`, `constellation`
- `region`: `local-region`, `country-region`, `world-region`, `continent`
- `geo-political-entity`: `city`, `city-district`, `county`, `state`, `province`, `territory`, `country`,
  `human-settlement`, `country-partition`
- `facility`: `airport`, `station`, `port`, `tunnel`, `bridge`, `road`, `railway-line`, `canal`, `building`,
  `theater`, `museum`, `palace`, `hotel`, `worship-place`, `market`, `sports-facility`, `park`, `zoo`,
  `amusement-park`
- vehicle and product: `vehicle`, `ship`, `aircraft`, `aircraft-type`, `spaceship`, `car-make`, `product`
- `cultural-artifact`: `work-of-art`, `picture`, `music`, `literature`, `dance`, `show`, `broadcast-program`,
  `publication`, `book`, `newspaper`, `magazine`, `journal`, `cultural-activity`
- event: `event`, `incident`, `natural-disaster`, `earthquake`, `war`, `conference`, `game`, `festival`,
  `ceremony`
- other: `law`, `court-decision`, `treaty`, `award`, `food-dish`, `notational-system`, `writing-script`, `music-key`,
  `musical-note`, `variable`, `computer-program`
- `biomedical-entity`: `molecular-physical-entity`, `small-molecule`, `protein`, `protein-family`,
  `protein-segment`, `amino-acid`, `macro-molecular-complex`, `enzyme`, `nucleic-acid`, `pathway`, `gene`,
  `dna-sequence`, `cell`, `cell-line`, `species`, `taxon`, `disease`, `medical-condition`

The name before a colon is the general type, usable when no narrower one fits.

A named entity is `(x / <type> :name (n / name :op1 "word" :op2 "word" ...))`, one `:opN` per word of the name.

**Special values**: `umr-unknown`, `-` (negative polarity), `+`.

## 3. Relations

Any relation can be inverted (section 1): `:actor-of`, `:ARG1-of`, `:part-of`.

**Numbered roles**: `:ARG0` to `:ARG6`, as numbered in the PropBank roleset of the predicate or in section 2.2;
`:op1` to `:op10`; `:snt1`, `:snt2`, ... under `multi-sentence`.

**Participant roles** (for a predicate that has no roleset, and for what its roleset does not number):
`:actor`, `:undergoer`, `:theme`, `:recipient`, `:force`, `:causer`, `:experiencer`, `:stimulus`, `:instrument`,
`:companion`, `:material`, `:source`, `:place`, `:start`, `:goal`, `:affectee`, `:cause`, `:manner`, `:reason`,
`:purpose`, `:temporal`, `:extent`, `:other-role`.

**Non-participant roles**: `:direction`, `:path`, `:quant`, `:duration`, `:frequency`, `:mod`, `:topic`,
`:vocative`, `:medium`, `:possessor` (the tool's list calls it `:poss`), `:part` (the whole is the parent;
inverse `:part-of`, the part is the parent), `:group`, `:age`, `:example`, `:name`, `:ord`, `:list-item`,
`:unit`, `:polite`.

**Discourse-relation roles**: `:apprehensive`, `:condition`, `:pure-addition`, `:substitute`, `:concession`,
`:concessive-condition`, `:subtraction`.

**Inside entity and quantity concepts**: the `date-entity` relations of section 2.1, `:value`, `:range`,
`:range-start`, `:scale`.

**Not in the tool's list but in the release data**: `:quote` (from the content of reported speech to the
reporting event).

Not used: `:location`, `:poss`, `:time` outside `date-entity`, `:modpred`, `:wiki`, `:domain`, `:li`, `:beneficiary`.

## 4. Attributes and their values

| attribute | on | values |
|---|---|---|
| `:aspect` | every event | `state`, `habitual`, `activity`, `endeavor`, `performance`, `process`, `imperfective`, `perfective`, `atelic-process`; finer: `reversible-state`, `irreversible-state`, `inherent-state`, `point-state`, `undirected-activity`, `directed-activity`, `semelfactive`, `undirected-endeavor`, `directed-endeavor`, `incremental-accomplishment`, `nonincremental-accomplishment`, `directed-achievement`, `reversible-directed-achievement`, `irreversible-directed-achievement` |
| `:modal-strength` | event | `full-affirmative`, `partial-affirmative`, `neutral-affirmative`, `neutral-negative`, `partial-negative`, `full-negative`, `unspecified` |
| `:polarity` | any concept | `-`, `+`, `umr-unknown` |
| `:mode` | event | `imperative`, `interrogative`, `expressive` |
| `:refer-person` | `person`, `thing`, entity | `1st`, `2nd`, `3rd`, `non-1st`, `non-3rd`, `incl`, `excl` |
| `:refer-number` | entity | `singular`, `non-singular`, `dual`, `trial`, `paucal`, `plural`, `greater-plural`, `non-dual-paucal`, `non-trial-paucal` |
| `:degree` | property | `intensifier`, `downtoner`, `equal` |
| `:quant` | entity, quantity | a number written in digits, or a concept |

## 5. Document level

**Constants** (usable as an end of a triple): `root`, `author`, `document-creation-time`, `past-reference`,
`present-reference`, `future-reference`, `null-conceiver`, `purpose`, `have-condition`.

| group | relations | reading of `(A :relation B)` |
|---|---|---|
| `:temporal` | `:before`, `:after`, `:overlap`, `:contained`, `:depends-on` | A is the reference time, B the event or time placed against it. `:before`: B is before A. `:after`: B is after A. `:overlap`: B overlaps A. `:contained`: B lies inside A. `:depends-on`: the time B is fixed relative to A. `:contains` and `:includes` are not used. |
| `:modal` | `:modal` (only `(root :modal author)`), `:full-affirmative`, `:partial-affirmative`, `:neutral-affirmative`, `:neutral-negative`, `:partial-negative`, `:full-negative`, `:unspecified` | A is the conceiver (or the event that B is under), B the event or conceiver judged. |
| `:coref` | `:same-entity`, `:same-event`, `:subset-of` | `:same-entity`, `:same-event`: A is the earlier mention, B the later. `:subset-of`: A is a member or part of B. |

- Every event has `:aspect`, a temporal parent and a modal parent. Every time expression has a temporal parent.
- Coreference inside one sentence is a re-entrancy (one variable), not a `:coref` triple.
- Both ends of a `:coref` triple are entity or event nodes, never `name` nodes.

## Current notes

- READ FIRST. Most lost points come from graphs the scorer cannot read, and from documents left unfinished, not from wrong labels.
  - ANNOTATE EVERY SENTENCE OF THE DOCUMENT, then the document-level block. In the latest practice run 1 stopped after sentence 13 of 59 with "I have not finished…" and scored zero on 46 sentences. A long document (50+ sentences) is normal. If time or space is short, write SHORTER graphs: root event, its main arguments, names. Never stop, and never apologise.
  - Your answer starts directly with `# ::snt 1`. Write NO text before it, between the graphs or after them: no "Wait:", no "Here is the corrected…", no notes. You cannot revise later. Each sentence gets ONE graph, written once.
  - ONE malformed node makes the WHOLE sentence unreadable, so it scores zero. If you are unsure of a part, leave it out and close the brackets.
  - NEVER put `?` in a role. The latest run wrote `:poss-of?`, `:mod?`, `:ARG0?`, `:purpose-of?`, `:location-of?`, `:manner?` and `:op1?`, and each one zeroed its sentence. If you don't know the role, use :mod, or drop the part. The same holds in the document block: `(author :negative? e)` is invalid.
  - NEVER write `...` anywhere.
  - A concept is ONE token with NO SPACE. The latest run wrote `(过 凡)`, `(大 萧条)`, `(化学 反应)`, `(自由 神像)` and `(美国 空军)`. Before you close each node, look at its concept. If it has a space, split it: modifier word → :mod, head word → the concept. A name goes in name ops: (work-of-art :name (name :op1 "自由" :op2 "神像")).
  - EVERY `(` must be followed by `sNx / concept`. The latest runs wrote `(后 :op1 …)` and `(and :op1 …` with no variable.
  - Every variable you USE must be DEFINED in the same sentence. The latest run used undefined s27dl, s33dl, s10dl2, s14dl2 and s22ff. To re-use a node, write the exact variable you defined earlier in that sentence.
  - Other malformed nodes seen, each of which zeroed a sentence: `:polarity- (…)`; `(s31e / time-entity 10:00)`; a number used as a concept (`(s36yr / 1930)`, write (date-entity :year 1930)); a whole graph on one line.
  - A bare word as a role value is lost (`:unit 美元`, `:mod 这`, `:mod 智慧`). Write `:mod (s3z / 这)`. Only numbers, `-`, `+` and attribute values may stand without parentheses.
  - Never invent concepts. Seen and wrong: `alliance`, `evening`, `time-entity`, `media`, `terrorist`, `television`, `government`, `party`, `statue`, `bar`, `village`, `DNA` (gold: `dna`), and `actor` as a named-entity type. Named-entity types only with `:name`, and only types from the specification list.
  - Write one node per line, indented. Check every `(` and `)` before you go on to the next sentence.
- Form:
  - Every sentence writes its own node for each entity, even one just mentioned. The link to earlier mentions goes in :coref.
  - Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
  - Never write `:modal-strength` inside a graph. Never write English concepts for Chinese words: English only for abstract concepts and for named-entity types with `:name`.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:time` outside date-entity, `:cost`, `:scope`, `:domain`, `:destination`, `:only`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:quote-of`, `:beneficiary`, `:and`, `:possessum`.
  - Use :place, :goal and :possessor. The latest run still wrote `:location` many times.
  - Used in the gold: `:end-state`, `:source`, `:material`, `:era`, `:medium`, `:range`, `:affectee`, `:example`, `:companion`, `:causer`, `:substitute`, `:quant-of`, `:purpose-of`, `:manner-of`, `:cause-of`, `:place-of`, `:temporal-of`, `:reason-of`.
  - `:result` was used in the latest gold for 合成 为 Y / 击 致 昏倒: (合成-01 :ARG0 x :ARG1 (人) :result (人 :mod (ethnic-group …))).
  - Never hang coordinated clauses on a verb with extra numbered roles. Put the clauses under `and` / `consecutive`.
- People:
  - A named person is ALWAYS `individual-person`, never `person`: (individual-person :name (name :op1 "于海")). The latest run 2 again wrote `person` for EVERY named character (格拉斯, 琼斯, 雷娜 …) and lost all of them.
    - A name written as one token with `·` (海蒂·克隆) is one op. A name with `·` as separate tokens (马克 · 米勒) keeps it as its own op: :op1 "马克" :op2 "·" :op3 "米勒".
    - A title written inside the name (葛培理 牧师, 布什总统) was kept as an op of the name.
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). The latest gold used `person`, not individual-person, for pronouns. 他们 → (person :refer-person 3rd :refer-number plural). 它 / 此 (as an argument) → (thing :refer-person 3rd :refer-number singular). Plain 人 / 别人 / 人们 / 众人 stay Chinese words.
  - X们 (评审们, 配角们) → (X :refer-number plural).
  - A dropped subject → (sNi / implicit-argument), and put it in the coref chain.
  - Age: 13 岁 的 X → (X :age (temporal-quantity :quant 13 :unit (岁))).
  - Agent nouns ending in 者 / 人: 读者 → (者 :ARG0-of (读-01)). 看守人 → (人 :ARG0-of (看守-01)). 影评人 was kept whole as (影评人). It is not a name.
  - A fictional race or species (戴 立克 / Daleks) → (ethnic-group :name (name :op1 "戴" :op2 "立克")). 戴 立克 人 → (人 :mod (ethnic-group …)).
  - Nationality or ethnicity: 犹太人 → (人 :mod (ethnic-group :name (name :op1 "犹太"))). 法国 科学家 → (科学家 :place (country 法国)). 美国 演员 → (演员 :mod (country 美国)).
- Positions and memberships:
  - "role of org" → (person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 role)). ALWAYS give the org when it is in the text. 美国 前 总统 柯林顿 → (individual-person 柯林顿 :ARG1-of (have-org-role-92 :ARG2 (country 美国) :ARG3 (总统 :mod (前)))). 《IGN》 的 X / 《DVD Talk》 的 X (a critic of a medium) → X :ARG1-of (have-org-role-92 :ARG2 org).
  - Two posts in two orgs → two have-org-role nodes on the person. Several roles in ONE org re-use the same have-org-role node.
  - An apposition that is not a post → identity-91: 神秘 女子 克拉拉 → (克拉拉 :ARG1-of (identity-91 :ARG2 (女子 :mod (神秘)))). 导演 占士 · 史唐 → (individual-person :ARG1-of (identity-91 :ARG2 (导演))). 首名 人类 — 富商 格拉斯 → (人类 :ord (ordinal-entity :value 1 :unit (名)) :ARG1-of (identity-91 :ARG2 (格拉斯 :ARG1-of (identity-91 :ARG2 (富商))))).
  - Kinship and similar titles (第一夫人) → have-rel-role-92.
  - X 是 A ，B ，C → (identity-91 :ARG1 X :ARG2 (and A B C)).
  - 任 / 担任 + post → state, except a one-off act in a story → performance.
  - Ordinals: 第十一届 → :ord (ordinal-entity :value 11 :unit (届)). 第 5 集 / 系列 3 → :ord (ordinal-entity :value 5) and :ord (ordinal-entity :value 3), never :quant. A season or edition number is :ord, not part of the name.
  - 首次 / 首部 / 初次 → :ord (ordinal-entity :value 1 :unit (次 / 部)).
- Means, language and medium:
  - 以 X (语言, 讯号, 系统) / 通过 X → :medium X. Only a real tool (技术, 乐器, a named 望远镜) is :instrument.
  - 电视 节目 → (节目 :medium (电视)). 网络 媒体 → (媒体 :medium (网络)).
  - 科幻 电视剧 → (电视剧 :topic (科幻)).
  - 以 X 为 灵感 / 背景 → (为-02 :ARG0 agent :ARG1 (灵感 / 背景) :ARG2 X).
  - 以 X 为主 → (为主-01 :ARG0 thing :ARG1 X).
  - 凭借 X → :reason (凭借-01 :ARG0 agent :ARG1 X).
  - 在 X 的 合作 / 帮助 下 → :reason (合作-01 …). 在 X 的 指令 下 → :cause (指令 :possessor X).
  - Languages are named entities: (language :name (name :op1 "普通话")).
- Places and names, as the gold writes them:
  - 中国 / 美国 / 英国 / 伊拉克 / 日本 → country. 加东 / 台湾 / 中国 大陆 → country-region. 香港 was country-region in one gold and city in another. 欧洲 → continent. 纽约 / 纽约市 / 伦敦 / 卡迪夫 → city. 胡佛 村 → city-district. 夏威夷 → state. 卑诗省 / 山东 → province.
  - 地球 / 火星 / 月球 → planet, never a plain word. 地球 人 → (人 :mod (planet 地球)).
  - Named facilities:
    - streets → road;
    - malls, buildings, 白宫, 帝国大厦 → building;
    - a named 美术馆 → museum;
    - 中央公园 / 布特 公园 → park (中央公园 is one token, so one op);
    - 百老汇 剧院 → theater;
    - 自由 神像 → work-of-art.
  - Media and works:
    - magazines and 《DVD Talk》 → magazine;
    - newspapers and news websites → newspaper, never company;
    - companies, broadcasters (BBC One) and IGN → company;
    - TV series and episodes → show;
    - a film → work-of-art;
    - a book → book.
  - Vehicles and products: a ship-like vehicle (TARDIS) → ship. A car model or 哈伯 望远镜 → vehicle / product.
  - Other types:
    - 美军 / 解放军 → armed-organization. 纳粹 / 民主党 → political-party.
    - 全国 政协 → political-organization. 国务院 / NASA → government-organization.
    - X 协会 → organization. X 学会 / 科学院 → academic-organization.
    - 艾滋 → disease. X 节 → festival. A named prize → award. 国歌法 → law.
  - Brackets: one gold kept 《 》 as ops ((newspaper :name (name :op1 "《" :op2 "世界" … :op5 "》"))). The TV-show gold did NOT keep them ((show :name (name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))). Keep 《 》 only for newspaper and magazine names.
  - Nest places with :part-of or :place. Not 'X 位于 Y' alone: 位于 卡迪夫 的 布特 公园 → (park :ARG0-of (位于-01 :ARG1 (city 卡迪夫))).
  - An ordinal or place before an organization name is not part of the name.
- Possession and part-whole:
  - "X 的 Y" → (Y :possessor X). Parts of a publication, episode or thing are :part-of: 这集 的 剧本 / 初稿 / 镜头 → (剧本 :part-of (集 :mod (这))). 帝国大厦 的 正面 → (正面 :part-of building). 时间 领主 的 基因 → (基因 :part-of 领主). Body parts too.
  - Member of a group, or a region inside a place → :part / :part-of. 其余 的 镜头 → (其余 :part (镜头)).
  - 1968 年 底 → (底 :part-of (date-entity :year 1968)).
  - 属 自己 的 X → (X :ARG0-of (属-02 :ARG1 owner)). Never belong-91 for 属.
  - 具 智慧 的 人 → (人 :ARG0-of (具-01 :ARG1 (智慧))). 身为 黑人 的 X → (X :ARG0-of (身为-01 :ARG1 (黑人))).
- Demonstratives:
  - 这集 / 该 X / 本季 / 此 X: keep the noun with :mod for the demonstrative: 这集 → (集 :mod (这)). 该 周报 → (周报 :mod (该)). 上集 → (集 :mod (上)). Never replace it with the name or a named-entity type. Never write (这集) as one concept.
  - 这时 / 此时 → :temporal (时 :mod (这)) or (此时).
  - 本季 in "本季 有 16 位 设计师 争取 …" → 争取-01 :temporal (本季), with no have-91.
  - 其 before a noun → :possessor or :part-of.
- Join the clauses under one root:
  - A plot summary or story told in order (掳走 …，并 合成; 回到 X ，告诉 Y; 醒来 ，意识 到; 不敌 ，全军覆没 ，决定 逃) → `consecutive`. The latest run 2 wrote `and` almost everywhere. Simultaneous facts → and.
  - When one line holds two sentences (two `。`), write (sNm / and :op1 … :op2 …).
  - Sentence-initial connectives:
    - 此外 / 另外 adding a further point → (and :op1 (implicit-predicate) :op2 main event).
    - 比如 / 例如 illustrating the previous sentence → (implicit-argument :example main event).
    - 原来 (explaining what happened) → (have-reason-91 :ARG1 (implicit-predicate) :ARG2 explanation).
  - 首先 是 X 的 问题 ，STORY / 然后 是 X 问题 ，STORY → (exist-91 :ARG1 (问题 :topic (X) :ARG1-of (identity-91 :ARG2 story))).
  - "X 是 一份 … 的 小报 ，以 … 而 闻名" → identity-91 root, with the 闻名 clause as :ARG1-of (闻名-01) on the predicate noun.
- Clause relations:
  - X ，但 / 不过 / 可是 / 然而 Y → but-91 :ARG1 X :ARG2 Y. 虽然 / 尽管 X ，但 Y → but-91 :ARG1 Y? No: the gold wrote :ARG1 for the main clause and :ARG2 (or :ARG0) for the 尽管 clause. Main clause → :ARG1.
  - 然而 at the start of a sentence: the latest gold wrote (but-91 :ARG2 event) with no :ARG1. An earlier gold wrote no node.
  - 另一边 厢 → (contrast-91 :ARG2 event).
  - 不但 没有 A ，反 B → (B :substitute (A :polarity -)).
  - 非但 未能 成功 ，反而 被 击 致 昏倒 → and of (成功-01 :polarity -) and (击-01 :ARG0 闪电 :result (昏倒-01)).
  - 而 / 则 between parallel statements → and (or contrast-91). 不 是 A ，而是 B → and-but.
  - Cause: 由于 / 因为 X ，Y and X ，故 / 于是 / 因而 Y → (have-reason-91 :ARG1 Y :ARG2 X). X 令 / 使 Y Z → (X :cause-of Z) or Z :cause X. No 令 / 使 / 使得 node, except a real order (令-01 :ARG0 boss :ARG1 subordinate :ARG2 act).
  - 为了 X ，Y / 为 V → :purpose V. 为此 → :purpose (thing :refer-person 3rd :refer-number singular).
  - 在 X 的 同时 ，Y → (have-temporal-91 :ARG1 Y :ARG2 X).
  - 如 / A、B 等 Y → (Y :example (and A B (等))). Keep 等 as the last op. 琼斯 等 人 → (人 :example (and (琼斯) (等))), not include-91.
  - 除了 X 外 ，亦 Y → (subtract-91 :ARG1 Y :ARG2 X), or :subtraction on the entity.
  - 联同 X / 与 X 讨论 → :companion X.
  - 受 X 影响 → (Y :cause (影响-01 :ARG0 X)).
- Questions inside a clause: 问 她 如何 认识 博士 → (问-01 :ARG1 (认识-01 :manner (umr-unknown))). 为何 V → (umr-unknown :reason-of V).
- Background clauses:
  - X 时 → :temporal (时 :op1 X). X 后 → :temporal (后 :op1 X). X 期间 / 以前 likewise. 直到 X → :temporal (直到 :op1 X).
  - 从 + time → (开始 :op1 date). 由 X 起 → :range (起 :op1 X). 四个月内 → :range (内 :op1 (temporal-quantity …)).
  - 在 X 上 / 中 / 内 / 下 → :place (上 / 中 / 内 / 下 :op1 X). 剧中 → (剧中) or (中 :op1 (剧)).
  - Historical periods → :era. 大 萧条 → (date-entity :era (大萧条)). 二战 时期 → (date-entity :era (二战)).
- Times and frequency:
  - Clock times: (date-entity :time (sNh / h19m30)).
  - 每天 两次 → :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))).
  - A duration (只用 了 3 天) → :duration (temporal-quantity :quant 3 :unit (天) :mod (只)). Never (date-entity :day 1), and never (天 :quant 3).
  - Dates: (date-entity :year 2024 :month 4 :day 1). 1930 年代 → (date-entity :era 1930). 20 世纪 30 年代 → (date-entity :decade 30 :century 20). 16 年前 → :temporal (前 :op1 (temporal-quantity …)).
  - :temporal (word): 当晚, 当时, 随后, 事先, 早前, 最后, 最终, 终于, 后来, 曾, 曾经, 刚, 正在.
- Distances, scores and quantities:
  - 距离 为 2 公里 左右 → (距离-01 :ARG0 (and A B) :ARG1 (左右 :op1 (distance-quantity :quant 2 :unit (公里)))).
  - 给 这集 6.7 分 (满分 10) → (给-01 :ARG0 critic :ARG1 (集 :mod (这)) :ARG2 (score-on-scale-91 :ARG1 6.7 :ARG3 10)). Letter grade B → (score-on-scale-91 :ARG1 (b)).
  - 发行量 达到 N 份 → (量 :quant-of (发行-01 …) :ARG1-of (have-quant-91 :ARG2 N :unit (份))).
  - 120 万 → 1200000. 697 万人 → (人 :quant 6970000).
- Resources and prizes (contest descriptions):
  - X 有 N 美元 的 预算 … → have-91 with (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity …))).
  - 价值 五万美元 的 X → (X :ARG0-of (价值-01 :ARG1 money)).
  - 优缺点 → (and :op1 (优点) :op2 (缺点)).
- Senses seen in the gold (look up EVERY predicate):
  - 须 + verb → 须-01, state. 必须 → 必须-01.
  - 告诉 / 告知 → :ARG0 speaker :ARG1 content :ARG2 hearer.
  - 有关 X 的 Y → (Y :ARG0-of (有关-01 :ARG2 X)).
  - Superlative: 其中 最 著名 的 是 X → (著名-01 :ARG0 X :ARG2-of (have-degree-91 :ARG3 (最))).
  - Plot and review verbs from the latest gold:
    - 阻止-02, 回到-01 (never 回到-00), 道别-01, 相识-01, 闲聊-01, 赞扬-02, 表示-02, 认为-02, 加入-02 (:ARG2 thing added into), 深信-01, 制伏-00, 诱使-00, 出演-00, 来临-01, 设在-01 (:ARG1 背景 :ARG2 place/date), 改为-01, 充当-01, 修改-01, 错-01, 有限-01, 众多-01, 不足-01, 被迫-01, 专用-01 (:ARG2 use), 重-02, 异常-01, 格格不入-01, 动手脚-00, 改掉-00, 编剧-00, 得分-00.
  - Four-character idioms written as ONE token are one concept with a sense: 幸免于难-01, 全军覆没-01, 硕果仅存-01, 退而求其次-01, 大打折扣-01, 舍身取命-00. Never split them (not 覆没-00 + 全 军).
  - Other senses: 成-01, 成为-01, 跌-01, 摄-00, 当-02, 领养-00, 注销-00, 植入-00, 历经-01, 评为-01, 出土-01, 置-01, 要求-03, 分-01, 穿-01, 来到-01 (:ARG1 place), 专访-01, 作为-02, 展示-01, 批-01, 售-01, 追溯-02, 限于-01, 通过-03 (exam) or 通过-01 (law), 满-02, 位于-01, 允许-01, 继续-01, 开始-01, 拥有-01, 引用-01, 报导-01, 宣称-01, 声称-01, 显示-01, 看-05, 有-04, 有-06, 具-01, 让-02, 来自-01, 设-01.
  - NEVER write 是-00, 是-01, 有-00, 有-01, 但-00, 获-00, 尽管-00 or 事实上-00. 是 → identity-91. 有 → have-91 or exist-91. 尽管 → but-91. 事实上 → :mod (事实上).
  - Adverbs are never -00 predicates (悄悄地, 特意, 原本 → :manner / :mod).
  - 可: usually no node, with (author :neutral-affirmative e). The latest gold once used (可-02 :ARG0 e) under 认为.
- Tokens:
  - Use the Chinese words as written, one node per token. 奇闻 轶事 → (and (奇闻) (轶事)); 笔记本 计算机 → (计算机 :mod (笔记本)).
  - Exception: one word split into meaningless pieces by the tokenizer was merged in the gold: 大 萧条 → 大萧条; 总括 而言 → 总括而言; 失败 品 → 失败品. Single tokens that are compounds were split: 基因工程 → (工程 :mod (基因)); 此后 → (后 :op1 此); 子公司 → (公司 :mod 子); 反恐 → (反-01 :ARG1 恐); 拍摄过程 → (拍摄-01).
  - Kept whole: 此前, 当时, 今日, 众人, 各地, 工作者, 会上, 国外, 别人, 本季, 时尚之都, 网络版, 纸本, 名人, 影评人, 不过不失, 前所未有.
  - Adjectives used as predicates take their own -01 sense (严重-01, 有趣-01, 完好-01), never have-mod-91 when a sense exists.
  - Event nouns used as arguments (地震, 袭击, 申请) are plain nouns. Role nouns (记者, 主席, 编剧) stay plain nouns.
- Definitions and apposition:
  - X 是 / 为 Y → identity-91 :ARG1 X :ARG2 Y (state). This includes 这集 并非 首次 … → (identity-91 :polarity - …).
  - "X 是 Y 所 摄得 的" (a cleft that reports who did it) → no identity-91; the verb is the root.
- Reported speech and opinions:
  - The content of 表示 / 称 / 指 / 认为 / 报导 is a full event under :ARG1, with the clauses of the content inside it. Every event inside reported content carries `:quote <reporting event>`.
  - Sources: 据 X → :source X. 据传 → :mod (据传).
  - Modal: the reporting verb → (author :full-affirmative e). Events inside a cited report or rumour → partial-affirmative. Opinions (认为) in reviews were full-affirmative.
- Existence: "Place 有 N 个 Y" → exist-91 :ARG1 place :ARG2 theme. 没有 统一 标准 → exist-91 :polarity -.
- Units and numbers:
  - Classifiers are never dropped, and are always a node: 一个 实验室 → :quant 1 :unit (个). 一场 袭击 → :quant 1 :unit (场). 两个 系列 → :quant 2 :unit (个).
  - Vague numbers are word nodes (所有, 一些, 大量, 不少, 更多 → :quant (sNx / word)). 十多 分钟 → (temporal-quantity :quant (十多) :unit (分钟)). 约 100 → (约 :op1 100).
  - Money: (monetary-quantity :quant 100000 :unit (美元)).
- Modal words:
  - 能 / 能够 / 可以 / 可能 → (author :neutral-affirmative e). 不太可能 → neutral-negative. 不 太 满意 → (满意-01) with partial-negative, no :polarity.
  - 会 (future or schedule) → no node. 须 → a 须-01 node with (须-node :unspecified e).
  - 不 / 未 / 没有 / 并非 → :polarity - on the event, and (author :full-negative e).
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 都, 已, 已经, 仍, 并, 却, 分别, 更, 只, 只能, 主要, 原, 原本, 原先, 其中, 才, 就, 早, 甚至, 竟, 至少, 相当, 大致, 几乎, 极力, 好好, 亲眼, 成功 (成功 + verb → :mod (成功)), 总括而言.
  - :manner: 亲自, 一同, 纷纷, 逐渐, 顺利, 秘密, 特意, 悄悄地, 忽然, 清楚, 不料.
  - :temporal: 目前, 同时, 后来, 当时, 随后, 不久, 最终, 终于, 曾, 暂时.
  - :frequency: 经常, 有时.
  - 很 / 非常 / 太 / 十分 / 最 (in comparison) → `:degree intensifier`, or have-degree-91 for superlatives.
- Aspect:
  - Single events in a story (each plot step, a win, a prize, 给 分) → performance.
  - Filming and production as a practice (取景, 拍摄 of the episode's scenes) → habitual. Regular broadcasting or publishing → habitual.
  - Ongoing activities → activity. 计划 / 打算 / 试图 / 令 / 诱使 → endeavor. process only for nested goals and purposes (改造 under 试图, 合成 under 打算).
  - Always state: identity-91, have-91, exist-91, include-91, have-reason-91, role rolesets, 须-01, adjectives, 认为, 深信, 欣赏, 喜欢, 满意, 拥有, 位于, 包括, 属.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for EVERY event node, including identity-91, have-91, have-reason-91 and events under 后 or :purpose, except where a rule above gives another value. Write each one once.
  - For :polarity - write (author :full-negative e). Never write both values for the same event.
  - e must be a defined event variable.
- Temporal triples:
  - A news fact or a review: (document-creation-time :before main event), or a date-entity: (date-entity :overlap event) plus (document-creation-time :before date-entity).
  - A plot summary or story told in order: the gold links each sentence's first event to the event of the PREVIOUS sentence (s5 event :after s6 event, s7 :after s8 …), which follows the guidelines' rule "parent = the immediately preceding event". Switch back to document-creation-time when the text leaves the story (production notes, reviews).
  - Inside a sentence, link each sub-event to the main event (:overlap, :before, :after).
- Coreference:
  - Short news stories: sparse.
  - A document about one show, organization, person or publication: link EVERY mention of each recurring entity, each to its previous mention. This includes 这集, the episode name, each character (博士, 琼斯, 格拉斯), the race (戴 立克), places (帝国大厦, 中央公园, 胡佛 村) and pronouns (他们, 他, 其). Repeated events → :same-event.
  - Both ends must be defined variables of entity or event nodes, never name nodes.

The practice material is given to you in 11 parts; this is part 10. The current notes already hold what you wrote from the earlier parts.

## Practice document 17 (zh-t0002)

The document, one sentence per line: the sentence number, a tab, its words.

1	2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；
2	演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。
3	当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。
4	现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。
5	大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。
6	这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 的 首起 恐怖 袭击 。
7	警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。
8	死者 包括 袭击者 。
9	西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 岁 以下 的 儿童 。
10	歌手 格兰德 并未 在 事件 中 受伤 。
11	警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。
12	1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪玆伯里 清真寺 礼拜 ， 有 消息 指 他们 的 保安 父亲 是 该 清真寺 的 常客 。
13	但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”
14	阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。
15	2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ 仇恨 面目 ” 。
16	2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。
17	父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。
18	阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。
19	阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。
20	警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 ” 的 人士 。
21	一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。
22	声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。
23	法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。
24	袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。
25	弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。
26	《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。
27	事发 时 大多数 受害者 就 在 袭击者 周围 。
28	袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 。
29	疑似 手动 引爆器 的 小型 装置 也 被 发现 。
30	内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 泄露 表示 愤怒 ， 这 妨碍 了 调查 工作 ， 调查 人员 需要 避免 引起 袭击者 共犯 的 警觉 。
31	她 要求 美方 不 继续 泄露 信息 。
32	情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正 不断 扩大 。
33	BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 无形中 摧毁 了 他们 的 调查 行动 及 受害者 目击者 的 自信 。 白厅 消息 人士 补充 道 ： ‘ 我们 深感 愤怒 ， 这种 行为 绝对 不能 接受 。 ’
34	第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。
35	后来 据 确认 物品 是 遗留 在 现场 的 衣物 。
36	曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。
37	事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。
38	附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。
39	部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。
40	首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。
41	安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。
42	后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。
43	各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。
44	女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。
45	政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林 群体 发动 种族 清洗 的 嫌疑 ， 惹来 非议 。
46	当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 ， 并 在 球场 周边 加强 安全 防护 措施 ， 且 比赛 中 ， 两队 球员 不约而同 地 系上 黑丝带 ， 表达 对此 事件 罹难者 的 哀悼 ；
47	在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 出席 开幕 演出 ， 并 透过 声明 表示 ： 「 对 我们 而言 ， 这 不是 演出 的 时机 。 」
48	而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万 英镑 作为 救助 基金 ， 其 关键字 「 ACITYUNITED 」 （ 团结 之 城 ） 与 相关 图文 衍伸 作品 ， 在 社交 网络 成为 大 话题 。
49	曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 演唱会 ， 虽然 事后 得知 妻儿 安然无恙 ， 不过 因为 该 事件 造成 的 伤亡 ， 球团 对于 有关 家庭 的 相关 问题 并未 表态 后续 的 意见 ， 但 在 事发 当晚 ， 主球场 阿提哈德 球场 就 被 当地 政府 指定 为 紧急 救难 中心 ， 协助 安顿 事件 中 的 伤员 者 。
50	英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 原本 预定 要 进行 的 夺冠 游街 庆祝 活动 取消 ， 并 将 原本 预定 作为 庆祝 的 资源 ， 投入 救助 与 赈灾 行列 ；
51	另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。
52	2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球比赛 。
53	亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」
54	唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。
55	翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。
56	事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。
57	唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。
58	亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。
59	5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 酷玩 乐团 、 小 贾斯汀 、 亚瑟小子 、 奈尔 · 霍兰 、 菲瑞 · 威廉斯 、 黑眼 豆豆 以及 接招 合唱团 ， 所 募得 资金 已 超过 250 万美元 。
60	多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙利 、 印度 、 伊朗 、 以色列 、 日本 、 肯亚 、 马来西亚 、 荷兰 、 挪威 、 巴勒斯坦 、 菲律宾 、 俄罗斯 、 新加坡 、 西班牙 、 瑞典 和 美国 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1h / 举行-01
    :ARG0 (s1s / individual-person
        :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1i / identity-91
            :ARG2 (s1g / 歌手 :place (s1c / country :name (s1cn / name :op1 "美国")))
            :aspect state))
    :ARG1 (s1c2 / 演唱会)
    :place (s1a / sports-facility
        :name (s1an / name :op1 "曼彻斯特" :op2 "竞技场")
        :mod (s1uk / country :name (s1ukn / name :op1 "英国")))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2b / 爆炸-01
    :temporal (s2t / 临近-01
        :ARG0 (s2c / 演唱会)
        :ARG1 (s2e / 尾声)
        :aspect state)
    :temporal (s2d / date-entity :time (s2h / h22m33))
    :cause-of (s2a / and
        :op1 (s2x / 死亡-01
            :ARG1 (s2p / 人 :quant 23)
            :aspect performance)
        :op2 (s2y / 伤-01
            :ARG1 (s2p2 / 人 :quant 119)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3b / 爆炸-01
    :temporal (s3n / 当晚)
    :temporal (s3d / date-entity :time (s3h / h22m33))
    :temporal (s3t / 临近-01
        :ARG0 (s3c / event
            :name (s3cn / name :op1 "“" :op2 "危险" :op3 "女人" :op4 "”" :op5 "巡回" :op6 "演唱会")
            :possessor (s3g / individual-person :name (s3gn / name :op1 "格兰德")))
        :ARG1 (s3e / 尾声)
        :aspect state)
    :place (s3a / 区域 :mod (s3st / 体育场))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 达-01
        :ARG0 (s4v / 观众 :mod (s4s / 现场))
        :ARG1 (s4p / 人 :quant 21000)
        :degree intensifier
        :aspect state)
    :op2 (s4l / 离开-01
        :ARG0 (s4r / 人士 :quant (s4q / 大批))
        :ARG1 (s4g / 体育场)
        :temporal (s4e / 事发-01 :aspect performance)
        :aspect activity)
    :op3 (s4j / 聚集-01
        :ARG0 s4r
        :ARG1 (s4h / 大堂)
        :purpose (s4k / 购买-01
            :ARG0 s4r
            :ARG1 (s4y / 纪念品)
            :aspect process)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 宣布-01
        :ARG0 (s5p / 警察 :place (s5lr / local-region :name (s5ln / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5i / identity-91
            :ARG1 (s5e / 事件)
            :ARG2 (s5x / 袭击-01
                :mod (s5k / 恐怖)
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op2 (s5c / 认定-02
        :ARG0 s5p
        :ARG1 s5e
        :ARG2 (s5y / 袭击-01
            :manner (s5z / 自杀-01 :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6i / identity-91
        :ARG1 (s6t / thing :refer-number singular)
        :ARG2 (s6k / 袭击-01
            :mod (s6z / 恐怖)
            :place (s6uk / country :name (s6ukn / name :op1 "英国"))
            :ARG1-of (s6hd / have-degree-91
                :ARG2 (s6w / 惨重)
                :ARG3 (s6m / 最))
            :range (s6x / 以来
                :op1 (s6lb / event :name (s6lbn / name :op1 "伦敦" :op2 "七七" :op3 "爆炸案")))
            :aspect performance)
        :aspect state)
    :op2 (s6j / identity-91
        :ARG1 (s6t2 / thing :refer-number singular)
        :ARG2 (s6k2 / 袭击-01
            :mod (s6z2 / 恐怖)
            :ord (s6o / ordinal-entity :value 1)
            :place (s6mc / city :name (s6mcn / name :op1 "曼彻斯特"))
            :range (s6x2 / 以来
                :op1 (s6ce / 策动-01
                    :ARG0 (s6ir / armed-organization :name (s6irn / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                    :ARG1 (s6bb / 爆炸案)
                    :temporal (s6y / date-entity :year 1996)
                    :aspect performance))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 声称-01
        :ARG0 (s7p1 / 警方)
        :ARG1 (s7e / 身亡-01
            :ARG0 (s7q / 人 :quant 23)
            :place (s7b / 爆炸-01 :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s7h / 伤-01
        :ARG1 (s7p2 / 人
            :quant 59
            :ARG1-of (s7i / 包括-01 :ARG1 (s7c / 儿童)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 包括-01
    :ARG0 (s8z / 者 :ARG0-of (s8d / 死-01 :aspect performance))
    :ARG1 (s8a / 者 :ARG0-of (s8k / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9d / 派遣-01
        :ARG0 (s9o / organization :name (s9on / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9am / 救护车 :quant 60 :unit (s9u / 辆))
        :purpose (s9g / 赶往-01
            :ARG0 s9am
            :ARG1 (s9x / 现场)
            :aspect performance)
        :aspect performance)
    :op2 (s9h / 护送-01
        :ARG0 s9o
        :ARG1 (s9p / 人 :quant 59)
        :goal (s9hs / 医院 :mod (s9dq / 当地))
        :aspect performance)
    :op3 (s9j / 救治-01
        :ARG0 s9o
        :ARG1 (s9z / 者 :ARG0-of (s9ql / 轻伤-01 :aspect performance))
        :place s9x
        :aspect performance)
    :op4 (s9e / exist-91
        :ARG1 (s9b / 者 :ARG0-of (s9bb / 伤-01 :aspect performance))
        :ARG2 (s9q / 人
            :quant 12
            :ARG1-of (s9i / identity-91
                :ARG2 (s9kid / 儿童 :age (s9xia / 以下 :op1 16))
                :aspect state))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10x / 受伤-01
    :ARG1 (s10g / individual-person
        :name (s10n / name :op1 "格兰德")
        :ARG1-of (s10i / identity-91 :ARG2 (s10s / 歌手) :aspect state))
    :place (s10e / 事件)
    :polarity -
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11c / 认定-02
        :ARG0 (s11p / 警方)
        :ARG1 (s11m / individual-person
            :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
            :ARG0-of (s11k / 袭击-01 :aspect performance))
        :ARG2 (s11mi / 移民
            :age 22
            :place (s11uk / country :name (s11ukn / name :op1 "英国"))
            :mod (s11zd / 中东)
            :aspect state)
        :aspect performance)
    :op2 (s11y / 引起-01
        :ARG0 s11m
        :ARG1 (s11z / 注意-01
            :ARG0 (s11o / 部门 :mod 情报)
            :aspect performance)
        :mod (s11q / 已)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 出生-01
        :ARG0 s12h
        :temporal (s12d / date-entity :year 1994)
        :place (s12pl / 南部 :mod (s12c / city :name (s12cn / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s12e / 长大-01
        :ARG0 s12h
        :place (s12w / city-district :name (s12wn / name :op1 "华里区"))
        :aspect performance)
    :op3 (s12f / 住-01
        :ARG0 s12h
        :place (s12fd / city-district :name (s12fdn / name :op1 "法尔洛菲德"))
        :aspect state)
    :op4 (s12j / 去-01
        :ARG0 (s12g / and
            :op1 (s12sa / individual-person :name (s12san / name :op1 "萨尔曼"))
            :op2 (s12br / 弟兄 :possessor s12h))
        :ARG1 (s12mo / religious-organization :name (s12mon / name :op1 "迪玆伯里" :op2 "清真寺"))
        :purpose (s12li / 礼拜-00 :ARG0 s12g :aspect habitual)
        :frequency (s12cc / 常)
        :aspect habitual)
    :op5 (s12p / 指-02
        :ARG0 (s12x / 消息)
        :ARG1 (s12id / identity-91
            :ARG1 (s12fa / 父亲
                :mod (s12bg / 保安)
                :possessor (s12g2 / person :refer-person 3rd :refer-number plural))
            :ARG2 (s12ck / 常客 :place s12mo)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13d / 否认-01
        :ARG0 (s13p / 者
            :ARG0-of (s13l / 礼拜-00 :aspect habitual)
            :place (s13mo / religious-organization))
        :ARG1 (s13sh / 说法 :mod (s13zh / 这))
        :aspect performance)
    :ARG2 (s13t / 表示-01
        :ARG0 s13p
        :ARG1 (s13a / and
            :op1 (s13k / 知道-02
                :ARG0 (s13we / person :refer-person 1st :refer-number plural)
                :ARG1 (s13ie / identity-91
                    :ARG1 (s13h / person :refer-person 3rd :refer-number singular)
                    :ARG2 (s13u / umr-unknown)
                    :aspect state)
                :polarity -
                :quote s13t
                :aspect state)
            :op2 (s13j / 见-01
                :ARG0 s13we
                :ARG1 s13h
                :mod (s13dd / 都)
                :polarity -
                :quote s13t
                :aspect performance))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14j1 / 加入-01
        :ARG0 (s14a / individual-person :name (s14an / name :op1 "阿比迪"))
        :ARG1 (s14g / 黑帮)
        :aspect performance)
    :op2 (s14v / 变成-01
        :ARG1 s14a
        :ARG2 (s14f / 分子 :mod (s14jq / 激进))
        :temporal (s14t / 来 :op1 (s14nj / 近年))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 布告-00
        :ARG0 (s15m / religious-organization)
        :ARG1 (s15n / and
            :op1 (s15o / 支持-01 :ARG1 (s15q / 反-01 :ARG1 (s15r / 恐)) :aspect state)
            :op2 (s15s / 尊严 :mod 生命))
        :temporal (s15d / date-entity :year 2015)
        :aspect performance)
    :op2 (s15c / 震惊-01
        :ARG0 (s15ab / 抱怨-01
            :ARG0 (s15p / individual-person :name (s15pn / name :op1 "阿比迪"))
            :temporal (s15dang / 当时)
            :aspect performance)
        :ARG1 (s15rr / 人 :ARG0-of (s15ff / 负责-01 :aspect performance))
        :aspect performance)
    :op3 (s15e / 继续-01
        :ARG1 (s15f / 展现-01
            :ARG0 s15p
            :ARG1 (s15g / 面目 :mod 仇恨)
            :aspect performance)
        :temporal (s15h / 后 :op1 s15b)
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 就读-01
        :ARG0 (s16p / individual-person :name (s16pn / name :op1 "阿比迪"))
        :ARG1 (s16u / university :name (s16un / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16d / date-entity :year 2014)
        :aspect performance)
    :op2 (s16l / 学习-01
        :ARG0 s16p
        :ARG1 (s16m / 管理 :mod 工商)
        :aspect performance)
    :op3 (s16k / 开除-01
        :ARG1 s16p
        :temporal (s16h / 后 :op1 s16l)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / 回到-01
    :ARG0 (s17p / 父母 :refer-number plural)
    :ARG1 (s17c / country :name (s17cn / name :op1 "利比亚"))
    :temporal (s17h / 后 :op1 (s17x / 下台-01
        :ARG1 (s17g / individual-person :name (s17gn / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))
        :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 成为-01
        :ARG1 (s18k / 住处
            :possessor (s18p / individual-person :name (s18pn / name :op1 "阿贝迪"))
            :place (s18c / city-district :name (s18cn / name :op1 "法尔洛菲德")))
        :ARG2 (s18z / 重点
            :topic (s18t / 调查-01
                :ARG0 (s18j / 警察)
                :aspect performance))
        :aspect performance)
    :op2 (s18u / 利用-01
        :ARG0 (s18w / 警察 :mod 武装)
        :ARG1 (s18y / 炸药 :mod (s18r / 遥控-01 :aspect state))
        :purpose (s18q / 进入-01
            :ARG0 s18w
            :ARG1 (s18f / 房屋)
            :manner (s18g / 破-01 :ARG1 (s18d / 门) :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 逮捕-01
        :ARG1 (s19p / individual-person
            :name (s19pn / name :op1 "伊斯梅尔")
            :ARG1-of (s19h / have-rel-role-92
                :ARG2 (s19ab / individual-person :name (s19abn / name :op1 "阿贝迪"))
                :ARG3 (s19r / 哥哥)))
        :place (s19c / 南部 :mod (s19cc / city :name (s19ccn / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19k / 关联-01
        :ARG1 s19p
        :ARG2 (s19ca / 案 :mod (s19ak / 袭击-01 :aspect performance))
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 展开-01
        :ARG0 (s20p / 警方)
        :ARG1 (s20x / 行动)
        :place (s20d / 地点 :quant 2 :unit (s20u / 个) :mod (s20ot / 另外))
        :mod (s20hh / 还)
        :aspect performance)
    :op2 (s20e / 突袭-01
        :ARG0 s20p
        :ARG1 (s20f / 住址 :quant 1 :unit (s20g / 个) :place (s20h2 / city-district :name (s20hn / name :op1 "华里区")))
        :aspect performance)
    :op3 (s20i / 逮捕-01
        :ARG0 s20p
        :ARG1 (s20j / 人士
            :quant 3
            :unit (s20k / 名)
            :ARG0-of (s20l / 支援-01
                :ARG1 (s20nw / 网络
                    :possessor (s20sa / 者 :ARG0-of (s20ad / 袭击-01 :aspect performance)))
                :aspect process))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 报-01
        :ARG0 (s21w / 人员
            :quant 1
            :unit (s21u / 位)
            :mod (s21x / 社区 :mod (s21mu / 穆斯林)))
        :ARG1 (s21g / 警告-01
            :ARG0 (s21gp / person :refer-person 3rd :refer-number plural)
            :ARG1 (s21uk / person :place (s21ukn / country :name (s21un / name :op1 "英国")))
            :temporal (s21q / 前 :op1 (s21tq / temporal-quantity :quant 5 :unit (s21y / 年)))
            :mod (s21ze / 曾)
            :quote s21b
            :aspect performance)
        :aspect performance)
    :op2 (s21d / 发表-01
        :ARG0 (s21sa / individual-person :name (s21sn / name :op1 "萨尔曼"))
        :ARG1 (s21yl / 言论
            :topic (s21sh / 声援-01
                :ARG1 (s21fz / 分子 :mod 恐怖)
                :aspect performance))
        :mod (s21ze2 / 曾)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 试图-01
    :ARG0 (s22o / 机关 :mod 情报)
    :ARG1 (s22c / 确定-01
        :ARG0 s22o
        :ARG1 (s22d / umr-choice
            :op1 (s22e / 行事-01
                :ARG0 (s22p / 者 :ARG0-of (s22f / 袭击-01 :aspect performance))
                :mod (s22g / 单独)
                :aspect performance)
            :op2 (s22h / 成员
                :part-of (s22i / 网络 :mod (s22j / 恐怖主义))))
        :aspect process)
    :temporal (s22t / 后 :op1 (s22k / 浮现-01
        :ARG1 (s22l / 声称-01
            :ARG0 (s22m / 情报)
            :ARG1 (s22n / 回到-01
                :ARG0 (s22q / person :refer-person 3rd :refer-number singular)
                :ARG1 (s22r / country :name (s22rn / name :op1 "叙利亚"))
                :temporal (s22u / 最近)
                :aspect performance)
            :aspect performance)
        :aspect performance))
    :aspect process)

# ::snt 23
# sentence level graph:
(s23a / 告诉-01
    :ARG0 (s23p / individual-person
        :name (s23pn / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23h / have-org-role-92
            :ARG2 (s23g / government-organization :name (s23gn / name :op1 "法国" :op2 "内政" :op3 "部"))
            :ARG3 (s23bz / 部长)))
    :ARG2 (s23tv / 电视台 :place (s23fr / country :name (s23frn / name :op1 "法国")))
    :ARG1 (s23e / and
        :op1 (s23r / 回来-01
            :ARG0 (s23sl / individual-person :name (s23sln / name :op1 "萨尔曼"))
            :source (s23sy / country :name (s23syn / name :op1 "叙利亚"))
            :quote s23a
            :aspect performance)
        :op2 (s23v / 有-03
            :ARG1 s23sl
            :ARG2 (s23lk / 联系
                :ARG1-of (s23zh / 证实-01 :mod (s23yi / 已) :aspect performance)
                :ARG2 (s23isl / country :name (s23islnm / name :op1 "伊斯兰国")))
            :quote s23a
            :aspect state))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 逮捕-01
        :ARG0 (s24g / 当局 :place (s24sy / country :name (s24syn / name :op1 "叙利亚")))
        :ARG1 (s24f / person
            :ARG1-of (s24r / have-rel-role-92
                :ARG2 (s24x / person :ARG0-of (s24ad / 袭击-01 :aspect performance))
                :ARG3 (s24fa / 父亲)))
        :temporal (s24d / date-entity :month 5 :day 23)
        :aspect performance)
    :op2 (s24c / 逮捕-01
        :ARG0 s24g
        :ARG1 (s24y / person
            :ARG1-of (s24q / have-rel-role-92
                :ARG2 s24x
                :ARG3 (s24di / 弟弟)))
        :temporal (s24e / date-entity :month 5 :day 24)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b2 / 怀疑-01
        :ARG0 (s25b / 弟弟)
        :ARG1 (s25c / 策划-01
            :ARG0 s25b
            :ARG1 (s25d / 袭击-01 :aspect process)
            :place (s25e / country :name (s25en / name :op1 "叙利亚"))
            :aspect process)
        :aspect performance)
    :op2 (s25f / 接触-01
        :ARG0 s25b
        :ARG1 (s25g / individual-person :name (s25gn / name :op1 "萨尔曼"))
        :frequency (s25h / 频繁)
        :aspect habitual)
    :op3 (s25i / 熟知-01
        :ARG0 s25b
        :ARG1 (s25j / 计划
            :topic (s25k / 爆炸-01
                :place (s25l / sports-facility :name (s25ln / name :op1 "曼彻斯特" :op2 "竞技场"))
                :aspect performance))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / 显示-01
    :ARG0 (s26p / 图片
        :ARG1-of (s26q / 发表-01
            :ARG0 (s26n / newspaper :name (s26nn / name :op1 "《" :op2 "纽约时报" :op3 "》"))
            :aspect performance)
        :topic (s26r / 残片 :mod (s26s / 装置 :mod 爆炸 :mod 简易)))
    :ARG1 (s26t / and
        :op1 (s26u / 藏-01
            :ARG1 (s26v / 炸药 :part-of (s26w / 炸弹))
            :place (s26x / 容器 :mod 金属 :mod 轻量级)
            :aspect state)
        :op2 (s26y / 藏-01
            :ARG1 s26w
            :place (s26z / or
                :op1 (s26aa / 夹克衫 :mod 黑色)
                :op2 (s26bb / 背包 :mod 蓝色))
            :aspect state))
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27a / have-place-91
    :ARG1 (s27v / 者
        :ARG1-of (s27h / 受害-01 :aspect performance)
        :quant (s27q / 大多数))
    :ARG2 (s27w / 周围 :op1 (s27x / 者 :ARG0-of (s27y / 袭击-01 :aspect performance)))
    :temporal (s27e / 事发-01 :aspect performance)
    :mod (s27j / 就)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28c / 掀翻-00
        :ARG1 (s28x / 者 :ARG0-of (s28xx / 袭击-01 :aspect performance))
        :cause (s28f / 冲击力 :mod (s28b / 爆炸-01 :aspect performance))
        :aspect performance)
    :op2 (s28d / 穿透-00
        :ARG0 s28x
        :ARG1 (s28g / 大门
            :ARG1-of (s28h / 进入-01
                :ARG1 (s28i / sports-facility :name (s28in / name :op1 "竞技场"))
                :aspect performance))
        :aspect performance)
    :op3 (s28j / 暗示-01
        :ARG1 (s28k / 藏-01
            :ARG1 (s28l / 装置 :mod 爆炸)
            :place (s28n / 背包)
            :aspect state)
        :aspect performance)
    :op4 (s28o / 推向-01
        :ARG1 s28x
        :goal (s28p / 前)
        :temporal s28b
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / 发现-01
    :ARG1 (s29d / 装置
        :mod 小型
        :ARG1-of (s29i / identity-91
            :ARG2 (s29y / 引爆器 :mod 手动)
            :aspect state))
    :mod (s29z / 也)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 表示-01
        :ARG0 (s30p / individual-person
            :name (s30pn / name :op1 "安珀" :op2 "·" :op3 "路德")
            :ARG1-of (s30h / have-org-role-92 :ARG3 (s30m / 大臣)))
        :ARG1 (s30e / 愤怒-01
            :ARG0 s30p
            :aspect state)
        :aspect performance)
    :op2 (s30f / 泄露-01
        :ARG1 (s30xi / 信息
            :mod 绝密
            :topic (s30ns / 名字 :possessor (s30ad / person :refer-person 3rd :refer-number singular)))
        :place (s30md / 媒体 :mod 新闻)
        :temporal (s30in / 内 :op1 (s30t / temporal-quantity :quant 数 :unit (s30u / 小时)))
        :aspect performance)
    :op3 (s30g / 妨碍-01
        :ARG0 s30f
        :ARG1 (s30ci / 调查-01 :aspect performance)
        :aspect performance)
    :op4 (s30k / 需要-01
        :ARG1 (s30j / 避免-01
            :ARG0 (s30iv / 人员 :mod 调查)
            :ARG1 (s30l / 引起-01
                :ARG1 (s30lj / 警觉
                    :possessor (s30cc / 共犯)))
            :aspect process)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / 要求-02
    :ARG0 (s31p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31u / 美方)
    :ARG2 (s31c / 继续-01
        :ARG1 (s31d / 泄露-01
            :ARG1 (s31i / 信息)
            :aspect performance)
        :polarity -
        :aspect state)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32c / 认为-01
        :ARG1 (s32d / have-mod-91
            :ARG1 (s32b / 背叛-01
                :ARG0 (s32o / 官员
                    :mod (s32j / 机构 :mod 情报)
                    :mod (s32w / 我行我素))
                :mod (s32z / 这种)
                :aspect performance)
            :ARG2 (s32e / 不利 :degree intensifier)
            :aspect state)
        :aspect state)
    :op2 (s32g / 表明-01
        :ARG1 (s32h / 扩大-01
            :ARG1 (s32i / 漏洞
                :possessor (s32t / and
                    :op1 (s32u / country :name (s32un / name :op1 "美国"))
                    :op2 (s32v / country :name (s32vn / name :op1 "法国"))))
            :mod (s32q / 正)
            :mod (s32r / 不断)
            :aspect activity)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33a / 报道-01
    :ARG0 (s33bbc / company :name (s33bbn / name :op1 "BBC"))
    :ARG1 (s33c / 称-02
        :ARG1 (s33d / and
            :op1 (s33e / 表示-01
                :ARG0 (s33f / and
                    :op1 (s33g / 政府 :place (s33gc / country :name (s33gn / name :op1 "英国")))
                    :op2 (s33h / 警察))
                :ARG1 (s33i / 愤怒-01
                    :ARG0 s33f
                    :temporal (s33j / 后 :op1 (s33k / 展示-01
                        :ARG0 s33f
                        :ARG1 (s33l / 照片 :topic (s33m / 现场 :mod (s33mm / 爆炸-01 :aspect performance)))
                        :place (s33o / 报纸 :mod (s33p / country :name (s33q / name :op1 "美国")))
                        :manner (s33r / 明显)
                        :aspect performance))
                    :aspect state)
                :aspect performance)
            :op2 (s33s / 表示-01
                :ARG0 (s33t / 主任 :mod (s33u / 警察 :mod 反恐))
                :ARG1 (s33v / 摧毁-01
                    :ARG0 (s33w / 泄露-01 :aspect performance)
                    :ARG1 (s33x / and
                        :op1 (s33y / 行动 :mod 调查 :possessor (s33z / person :refer-person 3rd :refer-number plural))
                        :op2 (s33aa / 自信 :possessor (s33ab / 受害者 :quant 2)))
                    :mod (s33ae / 无形中)
                    :aspect performance)
                :aspect performance)
            :op3 (s33af / 补充-01
                :ARG0 (s33ag / 人士 :mod (s33ah / 消息 :mod (s33ai / government-organization :name (s33aj / name :op1 "白厅"))))
                :ARG1 (s33ak / 接受-01
                    :ARG0 (s33al / person :refer-person 1st :refer-number plural)
                    :ARG1 (s33am / 行为 :mod 这种)
                    :polarity -
                    :mod (s33an / 绝对)
                    :aspect state)
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 发现-01
        :ARG0 (s34p / 警方)
        :ARG1 (s34o / 物品 :mod 可疑)
        :place (s34pk / park :name (s34pkn / name :op1 "座" :op2 "堂" :op3 "花园"))
        :temporal (s34d / date-entity :time (s34h / h13m32))
        :temporal (s34t / 第二天)
        :aspect performance)
    :op2 (s34c / 出动-01
        :ARG0 s34p
        :ARG1 (s34g / 小组 :mod (s34k / 控制 :mod 爆炸))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 确认-02
    :ARG1 (s35w / 物品)
    :ARG2 (s35c / 衣物
        :ARG1-of (s35d / 遗留-01
            :ARG1 s35c
            :place (s35p / 现场)
            :aspect performance))
    :temporal (s35t / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / 提供-01
    :ARG0 (s36o / and
        :op1 (s36p / 居民 :mod (s36q / city :name (s36qn / name :op1 "曼彻斯特")))
        :op2 (s36r / 公司 :mod 出租车))
    :ARG1 (s36s / and
        :op1 (s36t / 交通 :mod 免费)
        :op2 (s36u / 住宿 :mod 免费))
    :ARG2 (s36v / 民众
        :ARG1-of (s36w / 滞留-01
            :place (s36x / 演唱会)
            :aspect performance))
    :medium (s36y / cultural-artifact :name (s36yn / name :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 走散-00
    :ARG0 (s37b / and
        :op1 (s37c / 父母 :quant (s37d / 许多))
        :op2 (s37e / 孩子))
    :place (s37f / 演唱会)
    :temporal (s37g / 后 :op1 (s37h / 事发-01 :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 提供-02
        :ARG0 (s38c / 酒店 :quant 1 :unit (s38d / 家) :mod (s38e / 附近))
        :ARG2 (s38f / 儿童 :ARG1-of (s38g / 走失-01 :aspect performance))
        :ARG3 (s38h / 庇护-01 :aspect performance)
        :aspect performance)
    :op2 (s38i / 带到-01
        :ARG0 (s38j / 警方)
        :ARG1 (s38k / 父母 :refer-number plural)
        :goal (s38l / 酒店)
        :purpose (s38m / 认领-01
            :ARG0 s38k
            :ARG1 (s38n / 小孩)
            :aspect performance)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39b / 暂停-01
        :ARG1 (s39c / 服务)
        :ARG2 (s39d / station :name (s39dn / name :op1 "曼彻斯特" :op2 "维多利亚站"))
        :mod (s39e / 部分)
        :aspect performance)
    :op2 (s39f / 疏散-01
        :ARG1 (s39g / 乘客)
        :aspect performance)
    :op3 (s39h / 继续-01
        :ARG1 (s39i / 关闭-01
            :ARG1 s39d
            :temporal (s39j / 第二天)
            :aspect performance)
        :aspect state))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 称-02
        :ARG0 (s40c / individual-person
            :name (s40cn / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40d / have-org-role-92 :ARG3 (s40e / 首相)))
        :ARG1 (s40f / identity-91
            :ARG1 (s40g / 事件)
            :ARG2 (s40h / 袭击-01
                :mod (s40i / 恐怖)
                :mod (s40j / 骇人听闻)
                :aspect performance)
            :quote s40b
            :aspect state)
        :aspect performance)
    :op2 (s40k / 主持-01
        :ARG0 s40c
        :ARG1 (s40l / 委员会 :mod (s40m / 民事) :mod (s40n / 紧急))
        :temporal (s40o / 第二天)
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41b / 称-02
        :ARG0 (s41c / individual-person :name (s41cn / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41d / identity-91
            :ARG1 (s41e / 事件)
            :ARG2 (s41f / 行为 :mod 邪恶)
            :quote s41b
            :aspect state)
        :aspect performance)
    :op2 (s41g / 致敬-01
        :ARG0 s41c
        :ARG1 (s41h / and
            :op1 (s41i / 居民 :mod 当地 :ARG1-of (s41j / 帮助-01 :ARG1 (s41k / 者 :ARG1-of (s41l / 受害-01 :aspect performance))))
            :op2 (s41m / 企业))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42a / 宣布-01
    :ARG0 (s42b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42c / 举行-01
        :ARG0 s42b
        :ARG1 (s42d / 仪式 :mod 守夜)
        :place (s42e / park :name (s42en / name :op1 "阿尔伯特" :op2 "广场"))
        :temporal (s42f / 第二天)
        :aspect process)
    :temporal (s42g / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / 宣布-01
    :ARG0 (s43b / 党派 :mod 各大)
    :ARG1 (s43c / 暂停-01
        :ARG1 (s43d / 活动
            :mod (s43e / 竞选)
            :mod (s43f / 大选
                :mod (s43g / country :name (s43gn / name :op1 "英国"))
                :temporal (s43h / date-entity :year 2017)))
        :aspect performance)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 表达-01
    :ARG0 (s44q / individual-person
        :name (s44qn / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44r / have-org-role-92 :ARG3 (s44t / 女王)))
    :ARG1 (s44c / 同情-01
        :ARG0 s44q
        :ARG1-of (s44d / have-degree-91 :ARG2 (s44e / 深切) :ARG3 (s44f / 最))
        :aspect state)
    :ARG2 (s44p / person
        :refer-number plural
        :ARG1-of (s44i / 影响-01
            :ARG2 (s44j / 事件 :mod 可怕)
            :aspect performance))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01
        :ARG0 (s45c / 作家 :mod (s45d / 专栏) :mod (s45e / 政治))
        :ARG1 (s45f / cultural-artifact :name (s45fn / name :op1 "推特"))
        :temporal (s45g / 后 :op1 (s45h / 事发-01 :aspect performance))
        :aspect performance)
    :op2 (s45i / 称-02
        :ARG0 s45c
        :ARG1 (s45j / 需要-01
            :ARG1 (s45k / 寻找-01
                :ARG0 s45c
                :ARG1 (s45l / 方案 :mod 解决 :mod 最终)
                :aspect process)
            :aspect state)
        :aspect performance)
    :op3 (s45m / 认为-01
        :ARG0 (s45n / person :quant (s45o / 部分) :refer-number plural)
        :ARG1 (s45p / exist-91
            :ARG1 (s45q / cultural-artifact :name (s45qn / name :op1 "推特"))
            :ARG2 (s45r / 嫌疑
                :topic (s45s / 煽动-01
                    :ARG0 s45f
                    :ARG1 (s45t / 发动-01
                        :ARG0 s45f
                        :ARG1 (s45u / 清洗-01
                            :ARG1 (s45v / 群体 :mod 穆斯林 :place (s45w / country :name (s45wn / name :op1 "英国")))
                            :mod (s45x / 种族)
                            :aspect process)
                        :aspect process)
                    :aspect performance))
            :aspect state)
        :aspect state)
    :op4 (s45y / 惹-01
        :ARG1 (s45z / 非议)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 开始-01
        :ARG1 (s46c / 决赛
            :temporal (s46y / date-entity :year 2017)
            :mod (s46e / 欧霸杯)
            :place (s46ct / country :name (s46ctn / name :op1 "瑞典")))
        :aspect process)
    :op2 (s46g / 举办-01
        :ARG0 (s46o / sports-organization :name (s46on / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46h / 仪式 :manner (s46i / 默哀-01 :aspect performance))
        :purpose (s46j / 此)
        :temporal (s46f / 前 :op1 s46b)
        :aspect performance)
    :op3 (s46k / 加强-01
        :ARG0 s46o
        :ARG1 (s46l / 措施 :mod 安全 :mod 防护)
        :place (s46m / 周边 :op1 (s46n / 球场))
        :aspect performance)
    :op4 (s46p / 系上-01
        :ARG0 (s46q / 球员 :mod (s46qq / 两队))
        :ARG1 (s46r / 黑丝带)
        :manner (s46s / 不约而同)
        :aspect performance)
    :op5 (s46t / 表达-01
        :ARG0 s46q
        :ARG1 (s46u / 哀悼-01
            :ARG0 s46q
            :ARG1 (s46v / 者 :ARG1-of (s46w / 罹难-01 :aspect performance))
            :topic (s46x / 事件 :mod 此)
            :aspect performance)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01
        :ARG0 (s47c / organization :name (s47cn / name :op1 "曼联"))
        :ARG1 (s47d / have-condition-91
            :ARG1 (s47e / 举办-01
                :ARG0 s47c
                :ARG1 (s47f / 仪式 :mod 游行 :mod 庆祝)
                :polarity -
                :aspect process)
            :ARG2 (s47g / 夺冠-01
                :ARG0 s47c
                :manner (s47h / 顺利)
                :aspect process))
        :aspect performance)
    :op2 (s47i / 决定-01
        :ARG0 (s47j / 乐团 :mod 当地 :mod 瑞典)
        :ARG1 (s47k / 取消-01
            :ARG0 s47j
            :ARG1 (s47l / 出席-01
                :ARG0 s47j
                :ARG1 (s47m / 演出 :mod 开幕)
                :aspect performance)
            :aspect performance)
        :temporal (s47n / 后 :op1 (s47o / 得知-01
            :ARG0 s47j
            :ARG1 (s47p / 爆炸-01 :aspect performance)
            :aspect performance))
        :aspect performance)
    :op3 (s47q / 表示-01
        :ARG0 s47j
        :ARG1 (s47r / identity-91
            :ARG1 (s47s / thing :refer-number singular)
            :ARG2 (s47t / 时机 :purpose (s47u / 演出-01 :aspect state))
            :polarity -
            :aspect state)
        :quote s47b
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献给-01
        :ARG0 (s48c / sports-organization :name (s48cn / name :op1 "曼联"))
        :ARG1 (s48d / 奖杯)
        :ARG2 (s48e / city :name (s48en / name :op1 "曼彻斯特市"))
        :temporal (s48f / 后 :op1 (s48g / 夺冠-01 :ARG0 s48c :place (s48h / 欧霸杯) :aspect performance))
        :aspect performance)
    :op2 (s48i / 捐出-01
        :ARG0 (s48j / sports-organization :name (s48jn / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部"))
        :ARG1 (s48k / monetary-quantity :quant 1000000 :unit (s48ku / 英镑))
        :purpose (s48l / 基金 :mod 救助)
        :manner (s48m / 连手)
        :mod (s48o / 亦)
        :aspect performance)
    :op3 (s48p / 成为-01
        :ARG1 (s48q / 关键字 :ARG1-of (s48r / 衍伸-01 :aspect performance))
        :ARG2 (s48s / 话题 :mod 大)
        :place (s48t / 网络 :mod 社交)
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / have-reason-91
        :ARG1 (s49c / 震惊-01
            :ARG1 (s49p / individual-person
                :name (s49pn / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")
                :ARG1-of (s49h / have-org-role-92 :ARG2 (s49sc / sports-organization :name (s49scn / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部队")) :ARG3 (s49hc / 总教练)))
            :mod (s49m / 相当)
            :aspect performance)
        :ARG2 (s49d / 参与-01
            :ARG0 (s49e / 人 :refer-number plural :possessor s49p)
            :ARG1 (s49f / 演唱会 :possessor (s49g / individual-person :name (s49gn / name :op1 "亚莉安娜")) :temporal (s49t / 当晚))
            :mod (s49q / 正好)
            :aspect performance))
    :op2 (s49r / 表态-01
        :ARG0 (s49s2 / 球团)
        :ARG1 (s49u / 意见 :mod 后续)
        :polarity -
        :aspect performance)
    :op3 (s49v / 指定-01
        :ARG0 (s49w / 政府 :place (s49x / country :name (s49xn / name :op1 "英国")))
        :ARG1 (s49y / sports-facility :name (s49yn / name :op1 "阿提哈德" :op2 "球场"))
        :ARG2 (s49z / 中心 :mod 紧急 :mod 救难)
        :temporal (s49aa / 事发-01 :aspect performance)
        :aspect performance)
    :op4 (s49ab / 协助-02
        :ARG1 s49w
        :ARG2 (s49ac / 安顿-01
            :ARG1 (s49ad / 员 :ARG0-of (s49ae / 伤-01 :aspect performance))
            :aspect performance)
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 夺冠-01
        :ARG0 (s50c / sports-organization :name (s50cn / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部"))
        :mod (s50d / 甫)
        :temporal (s50e / 前夕 :op1 (s50f / 开赛-01 :ARG1 (s50g / 总决赛) :aspect process))
        :aspect performance)
    :op2 (s50h / 取消-01
        :ARG0 s50c
        :ARG1 (s50i / 游街 :mod 夺冠 :mod 庆祝 :ARG1-of (s50j / 预定-01 :aspect state))
        :reason (s50k / 事件 :mod 突发)
        :aspect performance)
    :op3 (s50l / 投入-01
        :ARG0 s50c
        :ARG1 (s50m / 资源 :ARG1-of (s50n / 预定-01 :ARG1 s50o :aspect state))
        :ARG2 (s50p / 行列 :mod (s50q / 救助) :mod (s50r / 赈灾))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 取消-01
    :ARG0 (s51b / sports-organization :name (s51bn / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部"))
    :ARG1 (s51c / 活动 :mod 直播 :ARG1-of (s51d / 举办-01 :ARG0 s51b :place (s51e / sports-facility :name (s51en / name :op1 "酋长" :op2 "球场")) :ARG1-of (s51f / 预定-01 :aspect state)))
    :reason (s51g / 因素 :mod 安全)
    :mod (s51h / 也)
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / 成为-01
    :ARG1 (s52b / sports-facility :name (s52bn / name :op1 "千禧" :op2 "球场"))
    :ARG2 (s52c / 足球比赛
        :ord (s52d / ordinal-entity :value 1)
        :ARG1-of (s52e / 封闭-01
            :ARG1 (s52f / 顶棚)
            :reason (s52g / and
                :op1 (s52h / 音乐会)
                :op2 (s52i / 橄榄 :mod 球赛))
            :polarity -
            :aspect performance))
    :reason (s52j / 事件 :mod 此)
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53a / 写道-01
    :ARG0 (s53p / individual-person :name (s53pn / name :op1 "亚莉安娜"))
    :ARG1 (s53b / and
        :op1 (s53c / 碎-01 :ARG1 (s53d / 心) :mod 都 :quote s53a :aspect state)
        :op2 (s53e / 觉得-01 :ARG0 s53p :ARG1 (s53f / 抱歉) :quote s53a :aspect state))
    :medium (s53g / cultural-artifact :name (s53gn / name :op1 "推特上"))
    :temporal (s53h / 后 :op1 (s53i / 事发-01 :aspect performance))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54b / 确定-01
        :ARG0 (s54c / 公司 :mod 唱片)
        :ARG1 (s54d / 取消-01
            :ARG0 s54c
            :ARG1 (s54e / 演出 :mod (s54f / 场次) :mod 欧洲 :part-of (s54g / event :name (s54gn / name :op1 "危险" :op2 "尤物" :op3 "世界" :op4 "巡回")))
            :aspect performance)
        :temporal (s54h / 其后)
        :aspect performance)
    :op2 (s54i / 让-02
        :ARG0 s54c
        :ARG1 (s54j / individual-person :name (s54jn / name :op1 "亚莉安娜"))
        :ARG2 (s54k / and
            :op1 (s54l / 返回-01
                :ARG0 s54j
                :ARG1 (s54m / 家 :place (s54n / state :name (s54nn / name :op1 "佛罗里达" :op2 "州")) :place (s54o / country :name (s54on / name :op1 "美国")))
                :mod (s54p / 先)
                :aspect performance)
            :op2 (s54q / 休息-01 :ARG0 s54j :aspect performance))
        :aspect performance))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55b / 抵达-01
        :ARG1 (s55p / individual-person :name (s55pn / name :op1 "亚莉安娜"))
        :goal (s55c / state :name (s55cn / name :op1 "佛州"))
        :temporal (s55d / 翌日 :mod 下午)
        :instrument (s55e / 飞机 :mod 私人 :ARG1-of (s55f / 搭乘-01 :ARG0 s55p :aspect performance))
        :aspect performance)
    :op2 (s55g / 拍到-01
        :ARG0 (s55h / 媒体)
        :ARG1 (s55i / and
            :op1 (s55j / have-mod-91 :ARG1 (s55k / 神情) :ARG2 (s55l / 憔悴) :aspect state)
            :op2 (s55m / have-mod-91 :ARG1 (s55n / 眼睛) :ARG2 (s55o / 浮肿) :aspect state))
        :aspect performance))

# ::snt 56
# sentence level graph:
(s56a / 发表-01
    :ARG0 (s56p / individual-person :name (s56pn / name :op1 "亚莉安娜"))
    :ARG1 (s56b / 声明 :ARG1-of (s56c / 愿意-01
        :ARG0 s56p
        :ARG1 (s56d / and
            :op1 (s56e / 支付-01
                :ARG0 s56p
                :ARG1 (s56f / 费用 :mod 丧葬)
                :ARG2 (s56g / 粉丝 :quant (s56h / 所有) :ARG1-of (s56i / 遇难-01 :aspect performance))
                :aspect performance)
            :op2 (s56j / 举办-01
                :ARG0 s56p
                :ARG1 (s56k / 追思-01 :aspect process)
                :aspect performance))
        :aspect state))
    :temporal (s56l / 后 :op1 (temporal-quantity-node-placeholder))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57a / 宣布-01
    :ARG0 (s57b / 公司 :mod 唱片)
    :ARG1 (s57c / and
        :op1 (s57d / 举行-01
            :ARG1 (s57e / 演唱会 :place (s57f / 国家 :mod 欧洲 :quant (s57g / 部分)))
            :manner (s57h / 照常)
            :aspect performance)
        :op2 (s57i / 举行-01
            :ARG1 (s57j / 巡回)
            :place (s57k / continent :name (s57kn / name :op1 "亚洲"))
            :aspect performance))
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58a / 宣布-01
    :ARG0 (s58p / individual-person :name (s58pn / name :op1 "亚莉安娜"))
    :ARG1 (s58b / 重返-01
        :ARG0 s58p
        :ARG1 (s58c / 地 :ARG1-of (s58d / 发生-01 :ARG1 (s58e / 事故)))
        :purpose (s58f / 举行-01
            :ARG0 s58p
            :ARG1 (s58g / show :name (s58gn / name :op1 "One" :op2 "Love" :op3 "Manchester"))
            :aspect process)
        :aspect performance)
    :temporal (s58h / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59b / 宣布-01
        :ARG0 (s59c / person :refer-number plural)
        :ARG1 (s59d / 举行-01
            :ARG1 (s59e / 演唱会 :mod 公益)
            :place (s59f / sports-facility :name (s59fn / name :op1 "老" :op2 "特拉福德板" :op3 "球场"))
            :temporal (s59g / date-entity :month 6 :day 4)
            :aspect process)
        :temporal (s59h / date-entity :month 5 :day 30)
        :aspect performance)
    :op2 (s59i / 包括-01
        :ARG0 (s59j / 演唱会)
        :ARG1 (s59k / and
            :op1 (s59l / individual-person :name (s59ln / name :op1 "凯蒂" :op2 "·" :op3 "佩芮"))
            :op2 (s59m / individual-person :name (s59mn / name :op1 "麦莉" :op2 "·" :op3 "希拉"))
            :op3 (s59o / social-group :name (s59on / name :op1 "酷玩" :op2 "乐团"))
            :op4 (s59p / individual-person :name (s59pn2 / name :op1 "小" :op2 "贾斯汀"))
            :op5 (s59q / individual-person :name (s59qn / name :op1 "亚瑟小子"))
            :op6 (s59r / individual-person :name (s59rn / name :op1 "奈尔" :op2 "·" :op3 "霍兰"))
            :op7 (s59s / individual-person :name (s59sn / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯"))
            :op8 (s59t / social-group :name (s59tn / name :op1 "黑眼" :op2 "豆豆"))
            :op9 (s59u / social-group :name (s59un / name :op1 "接招" :op2 "合唱团")))
        :aspect performance)
    :op3 (s59v / 超过-01
        :ARG0 (s59w / 资金 :ARG1-of (s59x / 募得-01 :ARG0 s59c :aspect performance))
        :ARG1 (s59y / monetary-quantity :quant 2500000 :unit (s59yu / 美元))
        :mod (s59z / 已)
        :aspect performance))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60b / 表达-01
        :ARG0 (s60c / and
            :op1 (s60d / 领导人 :mod 多国)
            :op2 (s60e / 政府))
        :ARG1 (s60f / 慰问-01 :aspect performance)
        :aspect performance)
    :op2 (s60g / 包括-01
        :ARG1 (s60h / and
            :op1 (s60i / country :name (s60in / name :op1 "亚美尼亚"))
            :op2 (s60j / country :name (s60jn / name :op1 "澳大利亚"))
            :op3 (s60k / country :name (s60kn / name :op1 "亚塞拜然"))
            :op4 (s60l / country :name (s60ln / name :op1 "比利时"))
            :op5 (s60m / country :name (s60mn / name :op1 "加拿大"))
            :op6 (s60o / country :name (s60on / name :op1 "中国"))
            :op7 (s60p / country :name (s60pn / name :op1 "法国"))
            :op8 (s60q / country :name (s60qn / name :op1 "德国"))
            :op9 (s60r / country :name (s60rn / name :op1 "希腊"))
            :op10 (s60s / and
                :op1 (s60t / country :name (s60tn / name :op1 "匈牙利"))
                :op2 (s60u / country :name (s60un / name :op1 "印度"))
                :op3 (s60v / country :name (s60vn / name :op1 "伊朗"))
                :op4 (s60w / country :name (s60wn / name :op1 "以色列"))
                :op5 (s60x / country :name (s60xn / name :op1 "日本"))
                :op6 (s60y / country :name (s60yn / name :op1 "肯亚"))
                :op7 (s60z / country :name (s60zn / name :op1 "马来西亚"))
                :op8 (s60aa / country :name (s60aan / name :op1 "荷兰"))
                :op9 (s60ab / country :name (s60abn / name :op1 "挪威"))
                :op10 (s60ac / and
                    :op1 (s60ad / country :name (s60adn / name :op1 "巴勒斯坦"))
                    :op2 (s60ae / country :name (s60aen / name :op1 "菲律宾"))
                    :op3 (s60af / country :name (s60afn / name :op1 "俄罗斯"))
                    :op4 (s60ag / country :name (s60agn / name :op1 "新加坡"))
                    :op5 (s60ah / country :name (s60ahn / name :op1 "西班牙"))
                    :op6 (s60ai / country :name (s60ain / name :op1 "瑞典"))
                    :op7 (s60aj / country :name (s60ajn / name :op1 "美国")))))
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1h)
               (s1d :overlap s1h)
               (s1h :overlap s2b)
               (s2b :after s5b)
               (s5b :after s7d)
               (s7d :after s11c)
               (s11c :after s22b)
               (s22b :after s23a)
               (s23a :after s24b)
               (s24b :after s25b2)
               (s25b2 :after s30b)
               (s30b :after s31a)
               (s31a :after s32c)
               (s35a :after s34b)
               (s34b :after s36a)
               (s36a :after s37g)
               (s40b :after s41b)
               (s41b :after s42c)
               (s43a :after s44a)
               (s45a :after s46g)
               (s47a :after s48a)
               (s54a :after s55a)
               (s56a :after s57a)
               (s58a :after s59a)
               (s2b :overlap s3b)
               (s3b :overlap s4e)
               (s4e :overlap s5e)
               (s27e :overlap s28b)
               (s28b :overlap s33mm)
               (s12d :before s12b)
               (s21q :before s21g)
               (s15d :before s15b)
               (s16d :before s16b)
               (s24d :overlap s24b)
               (s24e :overlap s24c)
               (s58h :before s58a)
               (s59g :after s59d))
    :modal ((root :modal author)
            (author :full-affirmative s1h)
            (author :full-affirmative s1i)
            (author :full-affirmative s2b)
            (author :full-affirmative s2x)
            (author :full-affirmative s2y)
            (author :full-affirmative s2t)
            (author :full-affirmative s3b)
            (author :full-affirmative s3t)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4j)
            (author :full-affirmative s4e)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-affirmative s5i)
            (author :full-affirmative s5x)
            (author :full-affirmative s6i)
            (author :full-affirmative s6j)
            (author :full-affirmative s6k)
            (author :full-affirmative s6k2)
            (author :full-affirmative s7d)
            (author :full-affirmative s7e)
            (author :full-affirmative s7b)
            (author :full-affirmative s7h)
            (author :full-affirmative s8b)
            (author :full-affirmative s9d)
            (author :full-affirmative s9h)
            (author :full-affirmative s9j)
            (author :full-affirmative s9e)
            (author :full-affirmative s10x)
            (author :full-affirmative s11c)
            (author :full-affirmative s11y)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12f)
            (author :full-affirmative s12j)
            (author :full-affirmative s12p)
            (author :full-affirmative s13b)
            (author :full-affirmative s13d)
            (author :full-affirmative s13t)
            (author :full-affirmative s14v)
            (author :full-affirmative s15b)
            (author :full-affirmative s15c)
            (author :full-affirmative s15e)
            (author :full-affirmative s16b)
            (author :full-affirmative s16k)
            (author :full-affirmative s17a)
            (author :full-affirmative s22b)
            (author :full-affirmative s23a)
            (author :full-affirmative s24b)
            (author :full-affirmative s25b2)
            (author :full-affirmative s30b)
            (author :full-affirmative s31a)
            (author :full-affirmative s32c)
            (author :full-affirmative s33a)
            (author :full-affirmative s34b)
            (author :full-affirmative s35a)
            (author :full-affirmative s36a)
            (author :full-affirmative s37a)
            (author :full-affirmative s38i)
            (author :full-affirmative s40b)
            (author :full-affirmative s41b)
            (author :full-affirmative s42c)
            (author :full-affirmative s43a)
            (author :full-affirmative s44a)
            (author :full-affirmative s45a)
            (author :full-affirmative s46g)
            (author :full-affirmative s47a)
            (author :full-affirmative s48a)
            (author :full-affirmative s49c)
            (author :full-affirmative s50b)
            (author :full-affirmative s51a)
            (author :full-affirmative s52a)
            (author :full-affirmative s53a)
            (author :full-affirmative s54a)
            (author :full-affirmative s55a)
            (author :full-affirmative s56a)
            (author :full-affirmative s57a)
            (author :full-affirmative s58a)
            (author :full-affirmative s59a)
            (author :full-affirmative s60b)
            (author :neutral-affirmative s22b)
            (author :neutral-affirmative s17a)
            (author :neutral-affirmative s29a)
            (author :full-negative s10x)
            (author :full-negative s13k)
            (author :full-negative s31c))
    :coref ((s1s :same-entity s3g)
            (s3g :same-entity s10g)
            (s10g :same-entity s53p)
            (s53p :same-entity s56p)
            (s56p :same-entity s58p)
            (s2b :same-event s3b)
            (s3b :same-event s4e)
            (s4e :same-event s5e)
            (s5e :same-event s7b)
            (s7b :same-event s27e)
            (s27e :same-event s28b)
            (s11m :same-entity s12h)
            (s12h :same-entity s14a)
            (s14a :same-entity s15p)
            (s15p :same-entity s16p)
            (s11m :same-entity s19p)
            (s5p :same-entity s18j)
            (s22q :same-entity s30ad)
            (s23sl :same-entity s24x)
            (s23a :same-event s24b)
            (s32o :same-entity s33t)
            (s25b :same-entity s24y)
            (s36r :same-entity s45c)
            (s47c :same-entity s48c)
            (s48c :same-entity s50c)
            (s46q :same-entity s46v)
            (s45f :same-entity s45c)
            (s33bbc :same-entity s33bbc)
            (s43a :same-event s42c)
            (s58a :same-event s59a)
            (s54c :same-entity s58p))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1h / 举行-01
    :ARG0 (s1p / individual-person
        :name (s1pn / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1i / identity-91
            :ARG2 (s1g / 歌手
                :place (s1c / country :name (s1cn / name :op1 "美国")))
            :aspect state))
    :ARG1 (s1k / 演唱会)
    :place (s1a / sports-facility
        :name (s1an / name :op1 "曼彻斯特" :op2 "竞技场")
        :place (s1c2 / country :name (s1cn2 / name :op1 "英国")))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2e / 爆炸-01
    :aspect performance
    :temporal (s2l / 临近-01
        :ARG0 (s2k / 演唱会)
        :ARG1 (s2w / 尾声)
        :aspect state)
    :temporal (s2d / date-entity :time (s2h / h22m33))
    :cause-of (s2and / and
        :op1 (s2d1 / 死亡-01 :ARG1 (s2p / person :quant 23) :aspect performance)
        :op2 (s2d2 / 伤-01 :ARG1 (s2p2 / person :quant 119) :aspect performance)))

# ::snt 3
# sentence level graph:
(s3e / 爆炸-01
    :aspect performance
    :place (s3a / 区域 :mod (s3st / 体育场))
    :temporal (s3n / 当晚)
    :temporal (s3d / date-entity :time (s3h / h22m33))
    :temporal (s3l / 临近-01
        :ARG0 (s3c / show
            :name (s3cn / name :op1 "“" :op2 "危险" :op3 "女人" :op4 "”" :op5 "巡回" :op6 "演唱会")
            :possessor (s3p / person :name (s3pn / name :op1 "格兰德")))
        :ARG1 (s3w / 尾声)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4d / 达-01
        :ARG0 (s4a / 观众 :mod (s4x / 现场))
        :ARG1 (s4p / 人 :quant 21000)
        :degree intensifier
        :aspect state)
    :op2 (s4l / 离开-01
        :ARG0 (s4q / 人士 :quant (s4m / 大批))
        :ARG1 (s4st / 体育场)
        :temporal (s4f / 事发-01 :aspect performance)
        :aspect activity)
    :op3 (s4j / 聚集-01
        :ARG0 s4q
        :ARG1 (s4h / 大堂)
        :purpose (s4b / 购买-01
            :ARG0 s4q
            :ARG1 (s4g / 纪念品)
            :aspect performance)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5a / 宣布-01
        :ARG0 (s5p / 警察
            :place (s5lr / local-region :name (s5ln / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5i / identity-91
            :ARG1 (s5e / 事件)
            :ARG2 (s5t / 袭击-01 :mod (s5tr / 恐怖) :aspect performance)
            :aspect state)
        :aspect performance)
    :op2 (s5j / 认定-02
        :ARG0 s5p
        :ARG1 s5e
        :ARG2 (s5at / 攻击-01
            :manner (s5su / 自杀-01 :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6i / identity-91
        :ARG1 (s6th / thing :refer-number singular)
        :ARG2 (s6a / 袭击-01
            :mod (s6t / 恐怖)
            :aspect performance)
        :aspect state)
    :op2 (s6j / identity-91
        :ARG1 s6th
        :ARG2 (s6a2 / 袭击-01
            :mod (s6t2 / 恐怖)
            :ord (s6o / ordinal-entity :value 1)
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7c / 称-02
        :ARG0 (s7p / 警方)
        :ARG1 (s7d / 身亡-01
            :ARG0 (s7q / person :quant 23)
            :cause (s7b / 爆炸-01 :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s7h / 受伤-01
        :ARG1 (s7q2 / person :quant 59)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8p / 包括-01
    :ARG0 (s8d / 者 :ARG0-of (s8x / 死-01 :aspect performance))
    :ARG1 (s8a / 者 :ARG0-of (s8y / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9r / and
    :op1 (s9d / 派遣-01
        :ARG0 (s9o / organization :name (s9on / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9a / 救护车 :quant 60 :unit (s9u / 辆))
        :ARG2 (s9go / 赶往-01
            :ARG0 s9a
            :ARG1 (s9sc / 现场)
            :aspect performance)
        :aspect performance)
    :op2 (s9e / 护送-01
        :ARG0 s9o
        :ARG1 (s9p / person :quant 59)
        :goal (s9h / 医院 :mod (s9dy / 当地))
        :aspect performance)
    :op3 (s9r2 / 救治-01
        :ARG0 s9o
        :ARG1 (s9j / 者 :ARG0-of (s9k / 轻伤-01))
        :place s9sc
        :aspect performance)
    :op4 (s9m / identity-91
        :ARG1 (s9q / person :quant 12)
        :ARG2 (s9ch / 儿童 :age (s9yx / 以下 :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10r / 受伤-01
    :ARG1 (s10p / person :name (s10pn / name :op1 "格兰德"))
    :place (s10e / 事件)
    :polarity -
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11r / and
    :op1 (s11a / 认定-02
        :ARG0 (s11p / 警方)
        :ARG1 (s11x / 者 :ARG0-of (s11x2 / 袭击-01 :aspect performance))
        :ARG2 (s11i / individual-person
            :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
            :age 22
            :ARG1-of (s11id / identity-91
                :ARG2 (s11im / 移民 :place (s11c / country :name (s11cn / name :op1 "英国")))
                :aspect state))
        :aspect performance)
    :op2 (s11b / 引起-01
        :ARG0 s11i
        :mod (s11yi / 已)
        :ARG1 (s11at / 注意-01
            :ARG0 (s11intel / 部门 :mod (s11ic / 情报))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12b / 出生-01
        :ARG0 (s12p / person :refer-person 3rd :refer-number singular)
        :place (s12h / 家庭 :mod (s12lb / 利比亚))
        :temporal (s12d / date-entity :year 1994)
        :aspect performance)
    :op2 (s12g / 长大-01
        :ARG0 s12p
        :place (s12hw / city-district :name (s12hwn / name :op1 "华里区"))
        :aspect performance)
    :op3 (s12z / 住-01
        :ARG0 s12p
        :ARG1 (s12fl / city-district :name (s12fln / name :op1 "法尔洛菲德"))
        :aspect state)
    :op4 (s12w / 礼拜-00
        :ARG0 (s12g2 / and
            :op1 (s12sa / person :name (s12san / name :op1 "萨尔曼"))
            :op2 (s12bro / 弟兄 :possessor s12p))
        :place (s12mo / religious-organization :name (s12mn / name :op1 "迪玆伯里" :op2 "清真寺"))
        :aspect habitual)
    :op5 (s12ms / 指-02
        :ARG0 (s12msg / 消息)
        :ARG1 (s12id / identity-91
            :ARG1 (s12fa / 父亲
                :possessor (s12x / and :op1 s12sa :op2 s12bro)
                :mod (s12bg / 保安))
            :ARG2 (s12cu / 常客 :place s12mo)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13and / and
        :op1 (s13d / 否认-01
            :ARG0 (s13p / 者 :ARG0-of (s13l / 礼拜-00 :place (s13t / 寺)))
            :ARG1 (s13sf / 说法 :mod (s13th / 这))
            :aspect performance)
        :op2 (s13h / 表示-01
            :ARG0 s13p
            :ARG1 (s13c2 / and
                :op1 (s13k / 知道-01
                    :ARG0 (s13we / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13who / umr-unknown)
                    :polarity -
                    :aspect state
                    :quote s13h)
                :op2 (s13seen / 见-01
                    :ARG0 s13we
                    :ARG1 (s13hh / person :refer-person 3rd :refer-number singular)
                    :polarity -
                    :aspect performance
                    :quote s13h))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14r / and
    :op1 (s14a / 加入-01
        :ARG0 (s14p / person :name (s14n / name :op1 "阿比迪"))
        :ARG1 (s14g / criminal-organization)
        :aspect performance)
    :op2 (s14b / 变成-01
        :ARG1 s14p
        :ARG2 (s14e / 分子 :mod (s14j / 激进))
        :temporal (s14tt / 来 :op1 (s14y / 近年))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15b / 布告-00
        :ARG0 (s15m / religious-organization :name (s15mn / name :op1 "清真寺"))
        :ARG1 (s15sp / 支持-01
            :ARG1 (s15and / and
                :op1 (s15rt / 反-01 :ARG1 (s15k / 恐))
                :op2 (s15sd / 尊严 :mod (s15sh / 生命)))
            :aspect performance)
        :temporal (s15d / date-entity :year 2015)
        :aspect performance)
    :op2 (s15z / 震惊-01
        :ARG0 (s15c / 抱怨-01
            :ARG0 (s15p / person :name (s15pn / name :op1 "阿比迪"))
            :aspect performance)
        :ARG1 (s15r2 / 负责人)
        :aspect performance)
    :op3 (s15cont / 继续-01
        :ARG1 (s15d2 / 展现-01
            :ARG0 s15p
            :ARG1 (s15f / 面目 :mod (s15hate / 仇恨))
            :aspect performance)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16a / 就读-01
        :ARG0 (s16p / person :name (s16n / name :op1 "阿比迪"))
        :ARG1 (s16u / university :name (s16un / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16d / date-entity :year 2014)
        :aspect performance)
    :op2 (s16b / 学习-01
        :ARG0 s16p
        :ARG1 (s16m / 管理 :mod (s16e / 工商))
        :aspect activity)
    :op3 (s16c / 开除-01
        :ARG1 s16p
        :temporal (s16h / 后 :op1 s16a)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17r / 回到-01
    :ARG0 (s17p / 父母 :refer-number plural)
    :ARG1 (s17c / country :name (s17cn / name :op1 "利比亚"))
    :temporal (s17h / 后 :op1 (s17d / 下台-01
        :ARG0 (s17k / person :name (s17kn / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))
        :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18a / 成为-01
        :ARG1 (s18d / 住处
            :possessor (s18p / person :name (s18pn / name :op1 "阿贝迪"))
            :place (s18fl / city-district :name (s18fln / name :op1 "法尔洛菲德")))
        :ARG2 (s18z / 调查-01
            :ARG0 (s18pl / 警察)
            :aspect performance)
        :aspect performance)
    :op2 (s18b / 利用-01
        :ARG0 (s18w / 警察 :mod (s18wz / 武装))
        :ARG1 (s18y / 炸药 :mod (s18yk / 遥控-01))
        :purpose (s18pm / 破门-01
            :ARG0 s18w
            :ARG1 (s18fz / 房屋)
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / and
    :op1 (s19a / 被捕-01
        :ARG0 (s19q / person :name (s19qn / name :op1 "伊斯梅尔") :ARG1-of (s19b / 哥哥 :age 23))
        :place (s19c / city :name (s19cn / name :op1 "曼彻斯特"))
        :aspect performance)
    :op2 (s19e / exist-91
        :ARG2 (s19ar / 关联-01
            :ARG0 s19q
            :ARG1 (s19xa / 案 :mod (s19xs / 袭击-01 :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 20
# sentence level graph:
(s20r / and
    :op1 (s20a / 展开-01
        :ARG0 (s20p / 警方)
        :ARG1 (s20xing / 行动)
        :place (s20d / 地点 :quant 2 :unit (s20u / 个) :mod (s20o / 另外))
        :mod (s20h / 还)
        :aspect performance)
    :op2 (s20t / 突袭-01
        :ARG0 s20p
        :ARG1 (s20z / 住址 :quant 1 :unit (s20zu / 个)
            :place (s20hw / city-district :name (s20hn / name :op1 "华里区")))
        :aspect performance)
    :op3 (s20l / 逮捕-01
        :ARG0 s20p
        :ARG1 (s20r / 人士 :quant 3 :unit (s20ru / 名)
            :ARG1-of (s20sup / 支援-01
                :ARG1 (s20ne / 网络)
                :aspect process))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21r / and
    :op1 (s21b / 报-01
        :ARG0 (s21p / 人员 :quant 1 :unit (s21u / 位) :mod (s21c / 社区))
        :ARG1 (s21cl / 称-02
            :ARG0 s21p
            :ARG1 (s21w / 警告-01
                :ARG0 (s21q / person :refer-number plural)
                :ARG1 (s21e / person :place (s21ec / country :name (s21ecn / name :op1 "英国")))
                :temporal (s21t / 前 :op1 (s21tq / temporal-quantity :quant 5 :unit (s21tu / 年)))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s21f / 发表-01
        :ARG0 (s21sal / person :name (s21sn / name :op1 "萨尔曼"))
        :ARG1 (s21sp / 声援-01
            :ARG0 s21sal
            :ARG1 (s21td / 分子 :mod (s21kz / 恐怖))
            :quote s21f
            :aspect performance)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22r / and
    :op1 (s22a / 称-02
        :ARG0 (s22ic / 情报)
        :ARG1 (s22k / 回-01
            :ARG0 (s22q / person :refer-person 3rd :refer-number singular)
            :ARG1 (s22sy / country :name (s22syn / name :op1 "叙利亚"))
            :temporal (s22rc / 最近)
            :aspect performance)
        :aspect performance)
    :op2 (s22tr / 试图-01
        :ARG0 (s22o / government-organization :mod (s22ii / 情报))
        :ARG1 (s22dq / 确定-01
            :ARG0 s22o
            :ARG1 (s22ch / umr-choice
                :op1 (s22x / 行事-01
                    :ARG0 (s22att / 者 :ARG0-of (s22ka / 袭击-01 :aspect performance))
                    :manner (s22d / 单独)
                    :aspect performance)
                :op2 (s22y / 成员
                    :part-of (s22net / 网络 :mod (s22ter / 恐怖主义))))
            :aspect performance)
        :temporal (s22hn / 后 :op1 (s22b / 浮现-01
            :ARG0 (s22ic2 / 情报)
            :aspect performance))
        :aspect process))

# ::snt 23
# sentence level graph:
(s23r / 告诉-01
    :ARG0 (s23p / individual-person
        :name (s23pn / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23h / have-org-role-91
            :ARG2 (s23g / government-organization :name (s23gn / name :op1 "法国" :op2 "内政" :op3 "部"))
            :ARG3 (s23t / 部长)
            :aspect state))
    :ARG2 (s23tv / organization :name (s23tvn / name :op1 "法国" :op2 "电视台"))
    :ARG1 (s23and / and
        :op1 (s23rw / 回来-01
            :ARG0 (s23sa / person :name (s23sn / name :op1 "萨尔曼"))
            :source (s23sy / country :name (s23syn2 / name :op1 "叙利亚"))
            :aspect performance
            :quote s23r)
        :op2 (s23c / 联系-01
            :ARG0 s23sa
            :ARG1 (s23isis / organization :name (s23isn / name :op1 "伊斯兰国"))
            :ARG1-of (s23cf / 证实-01 :aspect state)
            :aspect state
            :quote s23r))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24r / and
    :op1 (s24a / 逮捕-01
        :ARG0 (s24cu / government-organization :place (s24sy / country :name (s24syn / name :op1 "叙利亚")))
        :ARG1 (s24f / person
            :ARG3-of (s24hr / have-rel-role-91
                :ARG2 (s24att / 者 :ARG0-of (s24ka / 袭击-01 :aspect performance))))
        :temporal (s24d / date-entity :month 5 :day 23)
        :aspect performance)
    :op2 (s24b / 逮捕-01
        :ARG0 s24cu
        :ARG1 (s24g / 弟弟 :possessor s24att)
        :temporal (s24d2 / date-entity :month 5 :day 24)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25r / and
    :op1 (s25a / 怀疑-01
        :ARG0 (s25p / 弟弟 :possessor (s25x / person :name (s25xn / name :op1 "萨尔曼")))
        :ARG1 (s25pl / 策划-01
            :place (s25sy / country :name (s25syn / name :op1 "叙利亚"))
            :ARG1 (s25k / 袭击-01 :aspect performance)
            :aspect process)
        :aspect state)
    :op2 (s25b / 接触-01
        :ARG0 s25p
        :ARG1 s25x
        :frequency (s25fr / 频繁)
        :aspect habitual)
    :op3 (s25c / 熟知-01
        :ARG0 s25p
        :ARG1 (s25pp / 计划
            :topic (s25ex / 爆炸-01
                :place (s25ar / sports-facility :name (s25arn / name :op1 "曼彻斯特" :op2 "竞技场")))
            )
        :aspect state))

# ::snt 26
# sentence level graph:
(s26r / and
    :op1 (s26s / 显示-01
        :ARG0 (s26pic / 图片
            :mod (s26rp / 残片 :mod (s26ex / 简易爆炸装置))
            :ARG1-of (s26p / 发表-01
                :ARG0 (s26np / newspaper :name (s26nn / name :op1 "《" :op2 "纽约时报" :op3 "》"))
                :aspect performance))
        :ARG1 (s26h / 藏-01
            :ARG1 (s26yao / 炸药)
            :place (s26c / 容器 :mod (s26mt / 金属) :mod (s26lw / 轻量级))
            :aspect state)
        :aspect performance)
    :op2 (s26h2 / 藏-01
        :ARG1 (s26b / 炸弹)
        :place (s26or / or
            :op1 (s26jk / 夹克衫 :mod (s26hk / 黑色))
            :op2 (s26bp / 背包 :mod (s26lb / 蓝色)))
        :aspect state))

# ::snt 27
# sentence level graph:
(s27r / have-place-91
    :ARG1 (s27v / 者 :quant (s27m / 大多数) :ARG1-of (s27hx / 受害-01 :aspect performance))
    :ARG2 (s27zh / 周围 :op1 (s27a / 者 :ARG0-of (s27k / 袭击-01 :aspect performance)))
    :temporal (s27f / 事发-01)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28r / and
    :op1 (s28a / 掀翻-00
        :ARG1 (s28bd / 身躯 :possessor (s28x / 者 :ARG0-of (s28k / 袭击-01 :aspect performance)))
        :cause (s28g / 爆炸-01 :aspect performance)
        :aspect performance)
    :op2 (s28c / 穿透-01
        :ARG1 (s28gate / 大门 :mod (s28j / 进入-01 :ARG1 (s28ar / sports-facility :name (s28arn / name :op1 "竞技场"))))
        :aspect performance)
    :op3 (s28d / 暗示-01
        :ARG1 (s28e / 藏-01
            :ARG1 (s28ex / 装置 :mod (s28ex2 / 爆炸-01 :aspect performance))
            :place (s28bp / 背包)
            :aspect state)
        :aspect state)
    :op4 (s28h / 推-01
        :cause s28g
        :ARG1 s28x
        :direction (s28fr / 前)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29r / 发现-01
    :ARG1 (s29e / 装置
        :mod (s29q / 引爆-01 :manner (s29m / 手动))
        :mod (s29s / 小型))
    :mod (s29a / 也)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30r / and
    :op1 (s30a / 表示-01
        :ARG0 (s30p / individual-person
            :name (s30n / name :op1 "安珀" :op2 "·" :op3 "路德")
            :ARG1-of (s30h / have-org-role-91
                :ARG2 (s30g / government-organization :name (s30gn / name :op1 "内政"))
                :ARG3 (s30t / 大臣)
                :aspect state))
        :ARG1 (s30e / 愤怒 :ARG1 s30p :aspect state)
        :aspect performance)
    :op2 (s30b / 泄露-01
        :ARG1 (s30in / 信息 :mod (s30jue / 绝密))
        :place (s30mm / 媒体 :mod (s30nw / 新闻))
        :temporal (s30hr / temporal-quantity :quant (s30nn / 数) :unit (s30hu / 小时))
        :aspect performance)
    :op3 (s30c / 妨碍-01
        :ARG0 s30b
        :ARG1 (s30wk / 工作 :mod (s30dcx / 调查-01 :aspect activity))
        :aspect performance)
    :op4 (s30d / 需要-01
        :ARG1 (s30e2 / 避免-01
            :ARG0 (s30iv / 人员 :mod (s30dc2 / 调查-01 :aspect activity))
            :ARG1 (s30aa / 引起-01
                :ARG1 (s30al / 警觉 :possessor (s30cy / 者 :mod (s30gd / 共犯)))
                :aspect performance)
            :aspect process)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31r / 要求-01
    :ARG0 (s31p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31m / government-organization :place (s31c / country :name (s31cn / name :op1 "美国")))
    :ARG2 (s31x / 继续-01
        :polarity -
        :ARG1 (s31y / 泄露-01
            :ARG0 s31m
            :ARG1 (s31i / 信息)
            :aspect process)
        :aspect state)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32r / and
    :op1 (s32a / 认为-02
        :ARG1 (s32b / 背叛-01
            :ARG0 (s32o / 官员 :mod (s32ii / 情报))
            :aspect performance)
        :ARG2 (s32hv / have-mod-91
            :ARG1 s32b
            :ARG2 (s32m / 不利)
            :degree intensifier
            :aspect state)
        :aspect performance)
    :op2 (s32e / 表明-01
        :ARG1 (s32f / 扩大-01
            :ARG1 (s32g / 漏洞 :mod (s32ac / 安全))
            :mod (s32k / 不断)
            :aspect process)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33r / 报道-01
    :ARG0 (s33bbc / company :name (s33bn / name :op1 "BBC"))
    :ARG1 (s33a / 表示-01
        :ARG0 (s33gv / government-organization :name (s33gn / name :op1 "英国" :op2 "政府"))
        :ARG1 (s33an / 愤怒 :experiencer s33gv :aspect state :quote s33a)
        :temporal (s33sh / 展示-01
            :ARG0 (s33pl / 警察)
            :ARG1 (s33ph / 照片 :topic (s33sc / 现场 :mod (s33ex / 爆炸-01 :aspect performance)))
            :medium (s33ny / newspaper :place (s33uc / country :name (s33usn / name :op1 "美国")))
            :aspect performance
            :quote s33a)
        :aspect performance)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34r / and
    :op1 (s34a / 发现-01
        :ARG0 (s34p / 警方)
        :ARG1 (s34o / 物品 :mod (s34q / 可疑))
        :place (s34g / 花园 :mod (s34h / 座堂))
        :temporal (s34day / 第二天)
        :temporal (s34d / date-entity :time (s34t / h13m32))
        :aspect performance)
    :op2 (s34b / 出动-01
        :ARG0 s34p
        :ARG1 (s34k / 小组 :mod (s34cc / 控制-01 :ARG1 (s34ex / 爆炸-01 :aspect performance)))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35r / 确认-02
    :ARG1 (s35o / 物品)
    :ARG2 (s35c / 衣物
        :ARG1-of (s35l / 遗留-01
            :place (s35sc / 现场)
            :aspect performance))
    :temporal (s35t / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36r / 提供-01
    :ARG0 (s36a / and
        :op1 (s36p / 居民 :place (s36c / city :name (s36cn / name :op1 "曼彻斯特")))
        :op2 (s36t / 公司 :mod (s36tx / 出租车)))
    :ARG1 (s36f / and
        :op1 (s36tr / 交通 :mod (s36fr / 免费))
        :op2 (s36sh / 住宿 :mod s36fr))
    :ARG2 (s36m / 民众
        :ARG1-of (s36z / 滞留-01
            :place (s36cz / 演唱会)
            :aspect performance))
    :medium (s36tw / cultural-artifact :name (s36twn / name :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37r / 走散-00
    :ARG0 (s37p / and
        :op1 (s37f / 父母 :quant (s37m / 许多))
        :op2 (s37c / 孩子))
    :place (s37k / 演唱会)
    :temporal (s37f2 / 事发-01)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38r / and
    :op1 (s38a / 提供-02
        :ARG0 (s38h / 酒店 :mod (s38nb / 附近) :quant 1 :unit (s38u / 家))
        :ARG2 (s38c / 儿童 :ARG1-of (s38w / 走失-00 :aspect performance))
        :ARG3 (s38ps / 庇护-01 :aspect performance)
        :aspect performance)
    :op2 (s38b / 带到-01
        :ARG0 (s38pl / 警方)
        :ARG1 (s38pa / 父母 :refer-number plural)
        :ARG2 s38h
        :purpose (s38rc / 认领-01
            :ARG0 s38pa
            :ARG1 (s38ch / 小孩))
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39r / and
    :op1 (s39a / 暂停-01
        :ARG1 (s39s / station :name (s39sn / name :op1 "曼彻斯特" :op2 "维多利亚站"))
        :mod (s39p / 部分)
        :aspect performance)
    :op2 (s39b / 疏散-01
        :ARG1 (s39q / 乘客)
        :aspect performance)
    :op3 (s39c / 继续-01
        :ARG1 (s39cl / 关闭-01
            :ARG1 s39s
            :aspect performance)
        :temporal (s39d / 第二天)
        :aspect performance))

# ::snt 40
# sentence level graph:
(s40r / and
    :op1 (s40a / 称-02
        :ARG0 (s40p / individual-person
            :name (s40n / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40i / have-org-role-91 :ARG3 (s40pm / 首相) :aspect state))
        :ARG1 (s40id / identity-91
            :ARG1 (s40e / 事件)
            :ARG2 (s40t / 袭击-01 :mod (s40h / 恐怖) :mod (s40hr / 骇人听闻) :aspect performance)
            :aspect state)
        :aspect performance)
    :op2 (s40b / 主持-01
        :ARG0 s40p
        :ARG1 (s40c / 委员会 :mod (s40em / 紧急情况 :mod (s40mg / 民事)))
        :temporal (s40day / 第二天)
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41r / and
    :op1 (s41a / 称-02
        :ARG0 (s41p / individual-person :name (s41n / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41id / identity-91
            :ARG1 (s41e / 事件)
            :ARG2 (s41b / 行为 :mod (s41ev / 邪恶))
            :aspect state)
        :aspect performance)
    :op2 (s41c / 致敬-01
        :ARG0 s41p
        :ARG1 (s41and / and
            :op1 (s41g / 居民 :mod (s41lo / 当地))
            :op2 (s41ent / 企业))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42r / 宣布-01
    :ARG0 (s42p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42h / 举行-01
        :ARG0 s42p
        :ARG1 (s42j / 仪式 :mod (s42w / 守夜))
        :place (s42sq / park :name (s42sn / name :op1 "阿尔伯特" :op2 "广场"))
        :temporal (s42day / 第二天)
        :aspect performance)
    :temporal (s42later / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43r / 宣布-01
    :ARG0 (s43p / 党派 :quant (s43q / 各) :mod (s43qd / 大))
    :ARG1 (s43h / 暂停-01
        :ARG1 (s43c / 活动
            :mod (s43e / 竞选)
            :topic (s43g / 大选
                :place (s43cc / country :name (s43cn / name :op1 "英国"))
                :temporal (s43d / date-entity :year 2017)))
        :aspect performance)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44r / 表达-01
    :ARG0 (s44q / person
        :name (s44n / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44t / have-org-role-91 :ARG3 (s44k / 女王) :aspect state))
    :ARG1 (s44s / 同情
        :ARG1-of (s44dg / have-degree-91 :ARG2 (s44sd / 深切) :ARG3 (s44max / 最))
        :aspect state)
    :ARG2 (s44pp / person :refer-number plural
        :ARG1-of (s44inf / 影响-01
            :ARG0 (s44ev / 事件 :mod (s44ds / 可怕))
            :aspect performance))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45r / and
    :op1 (s45a / 发表-01
        :ARG0 (s45p / 作家 :mod (s45c / 专栏) :mod (s45po / 政治))
        :ARG1 (s45tw / cultural-artifact :name (s45tn / name :op1 "推特"))
        :temporal (s45fa / 事发-01)
        :aspect performance)
    :op2 (s45b / 称-02
        :ARG0 s45p
        :ARG1 (s45nd / 寻找-01
            :ARG0 s45p
            :ARG1 (s45sol / 方案 :mod (s45fi / 最终))
            :aspect process)
        :aspect performance)
    :op3 (s45c2 / 认为-02
        :ARG0 (s45pp / 人 :quant (s45pt / 部分))
        :ARG1 (s45sus / 煽动-01
            :ARG0 s45tw
            :ARG1 (s45gr / 群体 :mod (s45mu / 穆斯林) :place (s45ucty / country :name (s45ucn / name :op1 "英国")))
            :aspect performance)
        :aspect performance)
    :op4 (s45ry / 引起-01
        :ARG0 s45tw
        :ARG1 (s45nq / 非议)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46r / and
    :op1 (s46a / 举办-01
        :ARG0 (s46e / sports-organization :name (s46en / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46t / 仪式 :mod (s46mz / 默哀))
        :purpose (s46tt / 此)
        :temporal (s46b / 开赛-01
            :ARG0 (s46tm / sports-organization :name (s46tn / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部"))
            :aspect performance)
        :aspect performance)
    :op2 (s46c / 加强-01
        :ARG0 s46e
        :ARG1 (s46sec / 防护措施 :mod (s46se / 安全))
        :place (s46ar / sports-facility :mod (s46pr / 周边))
        :aspect performance)
    :op3 (s46d / 系上-01
        :ARG0 (s46p / 球员 :quant 2)
        :ARG1 (s46rb / 丝带 :mod (s46bk / 黑))
        :manner (s46bu / 不约而同)
        :temporal (s46mt / 比赛)
        :aspect performance)
    :op4 (s46h / 表达-01
        :ARG0 s46p
        :ARG1 (s46hh / 哀悼-01
            :ARG0 s46p
            :ARG1 (s46vic / 者 :ARG0-of (s46ll / 罹难-01 :aspect performance))
            :aspect performance)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47r / and
    :op1 (s47a / 声明-01
        :ARG0 (s47mu / sports-organization :name (s47mn / name :op1 "曼联"))
        :ARG1 (s47cn / have-condition-91
            :ARG1 (s47w / 举办-01
                :polarity -
                :ARG1 (s47c / 仪式 :mod (s47g / 游行))
                :aspect process)
            :ARG2 (s47ww / 夺冠-01
                :ARG0 s47mu
                :manner (s47ps / 顺利)
                :aspect process)
            :aspect state)
        :aspect performance)
    :op2 (s47e / 决议-01
        :ARG0 (s47band / 乐团 :mod (s47lc / 当地) :place (s47sw / country :name (s47sn / name :op1 "瑞典")))
        :ARG1 (s47f / 取消-01
            :ARG0 s47band
            :ARG1 (s47o / 出席-01
                :ARG0 s47band
                :ARG1 (s47op / 演出 :mod (s47kk / 开幕)))
            :aspect performance)
        :temporal (s47hq / 后 :op1 (s47gt / 获知-01
            :ARG0 s47band
            :ARG1 (s47ex / 爆炸-01 :aspect performance)
            :aspect performance))
        :aspect performance)
    :op3 (s47ff / 表示-01
        :ARG0 s47band
        :ARG1 (s47idn / identity-91
            :ARG1 (s47thi / thing :refer-number singular)
            :ARG2 (s47tm / 时机 :topic (s47pf / 演出))
            :polarity -
            :aspect state
            :quote s47ff)
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48r / and
    :op1 (s48a / 献给-01
        :ARG0 (s48c / sports-organization :name (s48cn / name :op1 "曼联"))
        :ARG1 (s48t / 奖杯)
        :ARG2 (s48city / city :name (s48cy / name :op1 "曼彻斯特市"))
        :temporal (s48w / 夺冠-01
            :ARG0 s48c
            :aspect performance)
        :aspect performance)
    :op2 (s48d / 捐出-01
        :ARG0 (s48cc / sports-organization :name (s48cc2 / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部"))
        :ARG1 (s48m / monetary-quantity :quant 1000000 :unit (s48gbp / 英镑))
        :purpose (s48fund / 基金 :mod (s48rs / 救助-01))
        :temporal (s48tt / 同时)
        :aspect performance)
    :op3 (s48h / 成为-01
        :ARG1 (s48topic / 话题 :mod (s48bg / 大))
        :place (s48nt / 网络 :mod (s48sc / 社交))
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49r / and
    :op1 (s49a / 震惊-01
        :ARG0 (s49p / person :name (s49n / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉"))
        :degree intensifier
        :temporal (s49h / 后 :op1 (s49l / 听闻-01
            :ARG0 s49p
            :ARG1 (s49x / 爆炸-01 :aspect performance)
            :aspect performance))
        :cause (s49cc / 参与-01
            :ARG0 (s49w / person :refer-number plural)
            :ARG1 (s49cv / 演唱会)
            :aspect performance)
        :aspect performance)
    :op2 (s49bb / 表态-01
        :ARG0 (s49ql / 球团)
        :polarity -
        :ARG1 (s49ff / 意见 :mod (s49gg / 后续))
        :topic (s49hh / 问题 :topic (s49ff2 / 家庭))
        :aspect performance)
    :op3 (s49ll / 指定-01
        :ARG0 (s49lp / government-organization :mod (s49ld / 当地))
        :ARG1 (s49ar / sports-facility :name (s49arn / name :op1 "阿提哈德" :op2 "球场"))
        :ARG2 (s49st / 中心 :mod (s49em / 救难))
        :temporal (s49nt / 当晚)
        :aspect performance)
    :op4 (s49as / 协助-02
        :ARG1 s49ar
        :ARG2 (s49an / 安顿-01
            :ARG1 (s49ww / 者 :ARG1-of (s49dd2 / 伤-01 :aspect performance))
            :aspect process)
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50r / and
    :op1 (s50a / 拿下-01
        :ARG0 (s50cl / sports-organization :name (s50cln / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部"))
        :ARG1 (s50ch / 冠军 :mod (s50lg / 联赛) :mod (s50sc / 超级))
        :temporal (s50bg / 前夕)
        :aspect performance)
    :op2 (s50b / 取消-01
        :ARG0 s50cl
        :ARG1 (s50pa / 活动 :mod (s50pr / 庆祝) :mod (s50pm / 游街))
        :cause (s50ee / 事件 :mod (s50ev / 突发))
        :aspect performance)
    :op3 (s50c / 投入-01
        :ARG0 s50cl
        :ARG1 (s50rs / 资源)
        :goal (s50rr / 行列 :mod (s50rj / 救助))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51r / 取消-01
    :ARG0 (s51c / sports-organization :name (s51cn / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部"))
    :ARG1 (s51a / 活动 :mod (s51bb / 直播)
        :ARG1-of (s51o / 举办-01
            :ARG0 s51c
            :place (s51sf / sports-facility :name (s51sfn / name :op1 "酋长" :op2 "球场"))
            :aspect performance))
    :cause (s51fa / 因素 :mod (s51sec / 安全))
    :mod (s51also / 也)
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52r / 成为-01
    :ARG1 (s52g / 比赛
        :mod (s52f / 足球)
        :ord (s52o / ordinal-entity :value 1 :unit (s52u / 个))
        :ARG1-of (s52ok / 封闭-01
            :ARG1 (s52sf / sports-facility :name (s52sfn / name :op1 "千禧" :op2 "球场"))
            :cause (s52ca / 事件 :mod (s52th / 此一))
            :aspect performance))
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53r / 写道-01
    :ARG0 (s53p / person :name (s53n / name :op1 "亚莉安娜"))
    :ARG1 (s53and / and
        :op1 (s53a / 碎-01 :ARG1 (s53h / 心) :aspect performance)
        :op2 (s53b / 觉得-01
            :ARG0 s53p
            :ARG1 (s53c / 抱歉-01 :ARG0 s53p :aspect state)
            :aspect state)
        :op3 (s53d / 知道-01
            :polarity -
            :ARG0 s53p
            :ARG1 (s53e / 说-01 :ARG0 s53p :aspect performance)
            :aspect state))
    :medium (s53tw / cultural-artifact :name (s53twn / name :op1 "推特"))
    :temporal (s53g / 后 :op1 (s53ev / 事发-01))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54r / and
    :op1 (s54a / 确定-02
        :ARG0 (s54c / company :mod (s54m / 唱片))
        :ARG1 (s54b / 取消-01
            :ARG0 s54c
            :ARG1 (s54e / event
                :name (s54en / name :op1 "危险" :op2 "尤物" :op3 "世界" :op4 "巡回")
                :mod (s54eu / 欧洲)
                :mod (s54w / 场次))
            :aspect performance)
        :temporal (s54fz / 其后)
        :aspect performance)
    :op2 (s54d / 让-02
        :ARG0 s54c
        :ARG1 (s54p / person :name (s54pn / name :op1 "亚莉安娜"))
        :ARG2 (s54r2 / 返回-01
            :ARG0 s54p
            :ARG1 (s54h / 家
                :place (s54st / state :name (s54stn / name :op1 "佛罗里达" :op2 "州")))
            :mod (s54xx / 先)
            :purpose (s54x / 休息-01
                :ARG0 s54p
                :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 55
# sentence level graph:
(s55r / 拍-01
    :ARG1 (s55p / person :name (s55pn / name :op1 "亚莉安娜"))
    :ARG2 (s55and / and
        :op1 (s55a / 憔悴 :ARG1 (s55x / 神情 :possessor s55p) :aspect state)
        :op2 (s55b / 浮肿 :ARG1 (s55e / 眼睛 :possessor s55p) :aspect state))
    :temporal (s55d / 翌日)
    :temporal (s55dy / 下午)
    :aspect performance)

# ::snt 56
# sentence level graph:
(s56r / 发表-01
    :ARG0 (s56p / person :name (s56pn / name :op1 "亚莉安娜"))
    :ARG1 (s56sm / 声明
        :ARG1-of (s56yy / 愿意-01
            :ARG0 s56p
            :ARG1 (s56and / and
                :op1 (s56pay / 支付-01
                    :ARG0 s56p
                    :ARG1 (s56fun / 费用 :mod (s56b / 丧葬))
                    :ARG2 (s56fans / 粉丝 :quant (s56all / 所有) :ARG1-of (s56d / 罹难-01 :aspect performance))
                    :aspect performance)
                :op2 (s56hd / 举办-01
                    :ARG0 s56p
                    :ARG1 (s56zh / 追思)
                    :aspect performance))
            :aspect state))
    :temporal (s56tq / 后 :op1 (s56tq2 / temporal-quantity :quant 3 :unit (s56tu / 天)))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57r / 宣布-01
    :ARG0 (s57c / company :mod (s57m / 唱片))
    :ARG1 (s57h / 举行-01
        :ARG1 (s57and / and
            :op1 (s57k / 演唱会
                :place (s57eu / 国家 :mod (s57ur / 欧洲) :quant (s57p / 部分)))
            :op2 (s57t / 巡回
                :place (s57as / continent :name (s57asn / name :op1 "亚洲"))))
        :mod (s57zh / 照常)
        :aspect performance)
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58r / 宣布-01
    :ARG0 (s58p / person :name (s58pn / name :op1 "亚莉安娜"))
    :ARG1 (s58e / 举行-01
        :ARG0 s58p
        :ARG1 (s58sh / show
            :mod (s58gy / 公益)
            :name (s58shn / name :op1 "One" :op2 "Love" :op3 "Manchester"))
        :place (s58cy / city :name (s58cyn / name :op1 "曼彻斯特"))
        :aspect performance)
    :temporal (s58d / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59r / and
    :op1 (s59a / 宣布-01
        :ARG1 (s59b / 举行-01
            :ARG1 (s59sh / show :mod (s59gy / 公益))
            :place (s59st / sports-facility
                :name (s59stn / name :op1 "老" :op2 "特拉福德板" :op3 "球场"))
            :temporal (s59d / date-entity :month 6 :day 4)
            :aspect performance)
        :temporal (s59m / date-entity :month 5 :day 30)
        :aspect performance)
    :op2 (s59c / 包括-01
        :ARG0 (s59ar / 艺人 :mod (s59jo / 共同))
        :ARG1 (s59and / and
            :op1 (s59k / person :name (s59kn / name :op1 "凯蒂" :op2 "·" :op3 "佩芮"))
            :op2 (s59l / person :name (s59ln / name :op1 "麦莉" :op2 "·" :op3 "希拉"))
            :op3 (s59ga / social-group :name (s59gan / name :op1 "酷玩" :op2 "乐团"))
            :op4 (s59j2 / person :name (s59j2n / name :op1 "小" :op2 "贾斯汀"))
            :op5 (s59ya / person :name (s59yan / name :op1 "亚瑟小子"))
            :op6 (s59na / person :name (s59nan / name :op1 "奈尔" :op2 "·" :op3 "霍兰"))
            :op7 (s59fz / person :name (s59fzn / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯"))
            :op8 (s59hx / social-group :name (s59hxn / name :op1 "黑眼" :op2 "豆豆"))
            :op9 (s59jz / social-group :name (s59jzn / name :op1 "接招" :op2 "合唱团")))
        :aspect performance)
    :op3 (s59ex / 超过-01
        :ARG0 (s59fund / 资金 :ARG1-of (s59fd / 募得-01 :aspect performance))
        :ARG1 (s59mm / monetary-quantity :quant 2500000 :unit (s59us / 美元))
        :mod (s59yi / 已)
        :aspect performance))

# ::snt 60
# sentence level graph:
(s60r / 包括-01
    :ARG0 (s60m / 表达-01
        :ARG0 (s60p / 领导人 :mod (s60q / 多国))
        :ARG1 (s60w / 慰问-01 :aspect performance)
        :aspect performance)
    :ARG1 (s60and / and
        :op1 (s60g1 / and
            :op1 (s60c1 / country :name (s60c1n / name :op1 "亚美尼亚"))
            :op2 (s60c2 / country :name (s60c2n / name :op1 "澳大利亚"))
            :op3 (s60c3 / country :name (s60c3n / name :op1 "亚塞拜然"))
            :op4 (s60c4 / country :name (s60c4n / name :op1 "比利时"))
            :op5 (s60c5 / country :name (s60c5n / name :op1 "加拿大")))
        :op2 (s60g2 / and
            :op1 (s60c6 / country :name (s60c6n / name :op1 "中国"))
            :op2 (s60c7 / country :name (s60c7n / name :op1 "法国"))
            :op3 (s60c8 / country :name (s60c8n / name :op1 "德国"))
            :op4 (s60c9 / country :name (s60c9n / name :op1 "希腊"))
            :op5 (s60c10 / country :name (s60c10n / name :op1 "匈牙利")))
        :op3 (s60g3 / and
            :op1 (s60c11 / country :name (s60c11n / name :op1 "印度"))
            :op2 (s60c12 / country :name (s60c12n / name :op1 "伊朗"))
            :op3 (s60c13 / country :name (s60c13n / name :op1 "以色列"))
            :op4 (s60c14 / country :name (s60c14n / name :op1 "日本"))
            :op5 (s60c15 / country :name (s60c15n / name :op1 "肯亚")))
        :op4 (s60g4 / and
            :op1 (s60c16 / country :name (s60c16n / name :op1 "马来西亚"))
            :op2 (s60c17 / country :name (s60c17n / name :op1 "荷兰"))
            :op3 (s60c18 / country :name (s60c18n / name :op1 "挪威"))
            :op4 (s60c19 / region :name (s60c19n / name :op1 "巴勒斯坦"))
            :op5 (s60c20 / country :name (s60c20n / name :op1 "菲律宾")))
        :op5 (s60g5 / and
            :op1 (s60c21 / country :name (s60c21n / name :op1 "俄罗斯"))
            :op2 (s60c22 / country :name (s60c22n / name :op1 "新加坡"))
            :op3 (s60c23 / country :name (s60c23n / name :op1 "西班牙"))
            :op4 (s60c24 / country :name (s60c24n / name :op1 "瑞典"))
            :op5 (s60c25 / country :name (s60c25n / name :op1 "美国"))))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1h)
               (s1h :after s2e)
               (s2e :after s5a)
               (s5a :after s7c)
               (s2e :overlap s3e)
               (s3e :overlap s4l)
               (s4l :overlap s27f)
               (s27f :after s34a)
               (s34a :after s56r)
               (s56r :after s58e)
               (s58e :after s59b))
    :modal ((root :modal author)
            (author :full-affirmative s1h)
            (author :full-affirmative s2e)
            (author :full-affirmative s2d1)
            (author :full-affirmative s2d2)
            (author :full-affirmative s3e)
            (author :full-affirmative s4d)
            (author :full-affirmative s4l)
            (author :full-affirmative s4j)
            (author :full-affirmative s5a)
            (author :full-affirmative s5j)
            (author :full-affirmative s5at)
            (author :full-affirmative s6a)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s7h)
            (author :full-affirmative s8p)
            (author :full-affirmative s9d)
            (author :full-affirmative s9r2)
            (author :full-affirmative s10r)
            (author :full-negative s10r)
            (author :full-affirmative s11a)
            (author :full-affirmative s11b)
            (author :full-affirmative s12b)
            (author :full-affirmative s12z)
            (author :full-affirmative s12w)
            (author :full-affirmative s13b)
            (author :full-affirmative s13h)
            (author :full-affirmative s13seen)
            (author :full-negative s13seen)
            (author :full-affirmative s14a)
            (author :full-affirmative s14b)
            (author :full-affirmative s15b)
            (author :full-affirmative s16a)
            (author :full-affirmative s17r)
            (author :full-affirmative s18a)
            (author :full-affirmative s22a)
            (author :full-affirmative s22tr)
            (author :full-affirmative s23r)
            (author :full-affirmative s24a)
            (author :full-affirmative s25a)
            (author :full-affirmative s26s)
            (author :full-affirmative s27f)
            (author :full-affirmative s28a)
            (author :full-affirmative s29r)
            (author :full-affirmative s30a)
            (author :full-affirmative s31x)
            (author :full-negative s31x)
            (author :full-affirmative s32a)
            (author :full-affirmative s33r)
            (author :full-affirmative s34a)
            (author :full-affirmative s35r)
            (author :full-affirmative s36r)
            (author :full-affirmative s37r)
            (author :full-affirmative s38a)
            (author :full-affirmative s39a)
            (author :full-affirmative s40a)
            (author :full-affirmative s41a)
            (author :full-affirmative s42r)
            (author :full-affirmative s43r)
            (author :full-affirmative s44r)
            (author :full-affirmative s45a)
            (author :full-affirmative s46a)
            (author :full-affirmative s47a)
            (author :full-negative s47w)
            (author :full-affirmative s48a)
            (author :full-affirmative s49a)
            (author :full-affirmative s50a)
            (author :full-affirmative s51r)
            (author :full-affirmative s52r)
            (author :full-affirmative s53r)
            (author :full-affirmative s54a)
            (author :full-affirmative s55r)
            (author :full-affirmative s56r)
            (author :full-affirmative s57r)
            (author :full-affirmative s58e)
            (author :full-affirmative s59b)
            (author :full-affirmative s60r))
    :coref ((s1p :same-entity s3p)
            (s3p :same-entity s10p)
            (s2e :same-event s27f)
            (s11i :same-entity s12p)
            (s12p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s11i :same-entity s23sa)
            (s12sa :same-entity s23sa)
            (s28x :same-entity s11x)
            (s12bro :subset-of s12g2)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 举行-01
    :ARG0 (s1i2 / individual-person
        :name (s1n / name
            :op1 "亚莉安娜"
            :op2 "·"
            :op3 "格兰德")
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x3 / 歌手
                :place (s1c / country
                    :name (s1n3 / name
                        :op1 "美国")))
            :aspect state))
    :ARG1 (s1x2 / 演唱会)
    :temporal (s1d / date-entity
        :year 2017
        :month 5
        :day 22)
    :place (s1s / sports-facility
        :name (s1n2 / name
            :op1 "英国"
            :op2 "曼彻斯特"
            :op3 "竞技场"))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 爆炸-01
    :temporal (s2x2 / 临近-01
        :ARG0 (s2x3 / 演唱会)
        :ARG1 (s2x4 / 尾声)
        :aspect state)
    :temporal (s2d / date-entity
        :time (s2h / h22m33)
        :timezone (s2x11 / 时间
            :mod (s2x12 / 当地)))
    :cause-of (s2a / and
        :op1 (s2x5 / 死亡-01
            :ARG1 (s2x9 / 人
                :quant 23)
            :aspect performance)
        :op2 (s2x8 / 伤-01
            :ARG1 (s2x10 / 人
                :quant 119)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3x / 爆炸-01
    :place (s3x2 / 区域
        :mod (s3x3 / 体育场))
    :temporal (s3x4 / 临近-01
        :ARG0 (s3s / show
            :name (s3n / name
                :op1 "“"
                :op2 "危险"
                :op3 "女人"
                :op4 "”"
                :op5 "巡回"
                :op6 "演唱会")
            :ARG1-of (s3i2 / implicit-predicate
                :ARG0 (s3i3 / individual-person
                    :name (s3n2 / name
                        :op1 "格兰德"))))
        :ARG1 (s3x5 / 尾声)
        :aspect state)
    :temporal (s3d / date-entity
        :day (s3x6 / 当晚)
        :time (s3h / h22m33))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 达-01
        :ARG0 (s4x5 / 观众
            :place (s4x6 / 现场))
        :ARG1 (s4x7 / 人
            :quant 21000)
        :degree intensifier
        :aspect state)
    :op2 (s4x2 / 离开-01
        :ARG0 (s4x8 / 人士
            :quant (s4x9 / 大批))
        :ARG1 (s4x11 / 体育场)
        :temporal (s4x10 / 事发-01
            :ARG0 (s4i2 / implicit-argument)
            :aspect performance)
        :aspect activity)
    :op3 (s4x3 / 聚集-01
        :ARG0 s4x8
        :ARG1 (s4x12 / 大堂)
        :aspect state
        :purpose (s4x14 / 购买-01
            :ARG1 (s4x15 / 纪念品)
            :aspect activity)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 宣布-01
        :ARG0 (s5x3 / 警察
            :place (s5l / local-region
                :name (s5n / name
                    :op1 "大"
                    :op2 "曼彻斯特")))
        :ARG1 (s5x4 / 事件)
        :ARG2 (s5x5 / 袭击
            :mod (s5x6 / 恐怖))
        :aspect performance)
    :op2 (s5x2 / 认定-02
        :ARG0 s5x3
        :ARG1 s5x4
        :ARG2 (s5x7 / 攻击-01
            :manner (s5x8 / 自杀-01
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6i2 / identity-91
        :ARG1 (s6t / thing
            :refer-number singular)
        :ARG2 (s6x / 袭击-01
            :mod (s6x2 / 恐怖)
            :place-of (s6a2 / and
                :op1 (s6x3 / 死-01
                    :aspect state)
                :op2 (s6x4 / 伤-01
                    :aspect state)
                :ARG1-of (s6h / have-degree-91
                    :ARG2 (s6x5 / 惨重-01)
                    :ARG3 (s6x6 / 最)
                    :aspect state
                    :range (s6x12 / 以来
                        :op1 (s6e / event
                            :name (s6n4 / name
                                :op1 "伦敦"
                                :op2 "七七"
                                :op3 "爆炸案")))))
            :place (s6c / country
                :name (s6n / name
                    :op1 "英国"))
            :aspect performance)
        :aspect state)
    :op2 (s6i3 / identity-91
        :ARG1 s6t
        :ARG2 (s6x7 / 袭击-01
            :mod (s6x8 / 恐怖)
            :ord (s6o / ordinal-entity
                :value 1
                :range (s6x9 / 以来
                    :op1 (s6x10 / 爆炸案
                        :ARG1-of (s6x11 / 策动-01
                            :ARG0 (s6a3 / armed-organization
                                :name (s6n2 / name
                                    :op1 "临时派"
                                    :op2 "爱尔兰"
                                    :op3 "共和军"))
                            :temporal (s6d / date-entity
                                :year 1996)
                            :aspect performance))))
            :place (s6c2 / city
                :name (s6n3 / name
                    :op1 "曼彻斯特"))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7x / 声称-01
    :ARG0 (s7x2 / 警方)
    :ARG1 (s7a / and
        :op1 (s7x3 / 身亡-01
            :ARG0 (s7x4 / 人
                :quant 23)
            :reason (s7x5 / 爆炸-01)
            :aspect performance)
        :op2 (s7x6 / 受伤-01
            :ARG0 (s7x7 / 人
                :quant 59
                :ARG0-of (s7x8 / 包括-01
                    :ARG1 (s7x9 / 儿童)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x / 包括-01
    :ARG0 (s8x2 / 者
        :ARG0-of (s8x5 / 死-01
            :aspect state))
    :ARG1 (s8x3 / 者
        :ARG0-of (s8x4 / 袭击-01
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 派遣-01
        :ARG0 (s9o / organization
            :name (s9n / name
                :op1 "西北"
                :op2 "救护车"
                :op3 "服务"))
        :ARG1 (s9x4 / 救护车
            :unit (s9x5 / 辆)
            :quant 60)
        :ARG2 (s9x6 / 赶往-01
            :ARG0 (s9s / s9x4)
            :ARG1 (s9x7 / 现场)
            :aspect performance)
        :aspect performance)
    :op2 (s9x8 / 护送-01
        :ARG0 s9x4
        :ARG1 (s9x9 / 人
            :quant 59)
        :ARG2 (s9x10 / 到-01
            :ARG0 s9x9
            :ARG1 (s9x11 / 医院
                :place (s9x12 / 当地))
            :aspect performance)
        :aspect performance)
    :op3 (s9x13 / 救治-01
        :ARG0 s9x4
        :ARG1 (s9x14 / 者
            :ARG0-of (s9x15 / 轻伤-01
                :aspect state))
        :place (s9x16 / 现场)
        :aspect endeavor)
    :op4 (s9i2 / identity-91
        :ARG1 (s9x17 / 人
            :quant 12
            :ARG1-of (s9i3 / include-91
                :ARG2 (s9x2 / 者
                    :ARG0-of (s9x3 / 伤-01
                        :aspect performance)
                    :refer-number plural)))
        :ARG2 (s9x19 / 儿童
            :age (s9x20 / 以下
                :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10x / 受伤-01
    :ARG0 (s10i2 / individual-person
        :name (s10n / name
            :op1 "格兰德")
        :ARG1-of (s10i3 / identity-91
            :ARG2 (s10x2 / 歌手)))
    :place (s10x3 / 事件)
    :aspect performance
    :polarity -)

# ::snt 11
# sentence level graph:
(s11x / 认定-02
    :ARG0 (s11x2 / 警方)
    :ARG1 (s11x3 / 者
        :ARG0-of (s11x4 / 袭击-01
            :aspect performance))
    :ARG2 (s11i2 / individual-person
        :name (s11n / name
            :op1 "萨尔曼"
            :op2 "·"
            :op3 "拉马丹"
            :op4 "·"
            :op5 "阿比迪")
        :ARG1-of (s11i3 / identity-91
            :ARG2 (s11x5 / 移民
                :age 22
                :mod (s11x6 / 裔
                    :mod (s11w / world-region
                        :name (s11n2 / name
                            :op1 "中东"))))
            :mod (s11x7 / 籍
                :mod (s11c / country
                    :name (s11n3 / name
                        :op1 "英国")))
            :aspect state)
        :ARG0-of (s11x8 / 引起-01
            :ARG1 (s11x10 / 注意-01
                :ARG0 (s11x11 / 部门
                    :mod (s11x12 / 情报))
                :aspect state)
            :mod (s11x9 / 已)
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 出生-01
        :ARG0 (s12p / person
            :refer-person 3rd
            :refer-number singular)
        :temporal (s12d / date-entity
            :year 1994)
        :place (s12x5 / 家庭
            :mod (s12x6 / 穆斯林)
            :mod (s12c / country
                :name (s12n / name
                    :op1 "利比亚"))
            :quant 1
            :unit (s12x7 / 个)
            :place (s12x8 / 南部
                :part-of (s12c2 / city
                    :name (s12n2 / name
                        :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12x2 / 长大-01
        :ARG0 s12p
        :place (s12c3 / city-district
            :name (s12n3 / name
                :op1 "华里区"))
        :aspect performance)
    :op3 (s12x3 / 住-01
        :ARG0 s12p
        :ARG1 (s12c4 / city-district
            :name (s12n4 / name
                :op1 "法尔洛菲德"))
        :aspect activity)
    :op4 (s12a2 / and
        :op1 (s12x9 / 去-01
            :ARG0 (s12a3 / and
                :op1 (s12i2 / individual-person
                    :name (s12n5 / name
                        :op1 "萨尔曼"))
                :op2 (s12x11 / 弟兄
                    :possessor s12i2))
            :ARG1 (s12r / religious-organization
                :name (s12n6 / name
                    :op1 "迪玆伯里"
                    :op2 "清真寺"))
            :aspect habitual)
        :op2 (s12x10 / 礼拜-00
            :ARG0 s12a3
            :aspect habitual))
    :op5 (s12x4 / 指-02
        :ARG0 (s12x12 / 消息)
        :ARG1 (s12i3 / identity-91
            :ARG1 (s12x13 / 父亲
                :possessor s12a3
                :ARG1-of (s12i4 / identity-91
                    :ARG2 (s12x14 / 保安)
                    :aspect state))
            :ARG2 (s12x15 / 常客
                :ARG0-of (s12i5 / implicit-predicate
                    :ARG1 s12r))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG2 (s13a / and
        :op1 (s13x / 否认-01
            :ARG0 (s13x3 / 者
                :ARG0-of (s13x4 / 礼拜-00
                    :place (s13x5 / 寺)
                    :aspect habitual))
            :ARG1 (s13x6 / 说法
                :mod (s13x7 / 这)
                :quant 1)
            :aspect performance)
        :op2 (s13x2 / 表示-01
            :ARG0 s13x3
            :ARG1 (s13a2 / and
                :op1 (s13x8 / 知道-01
                    :ARG0 (s13p / person
                        :refer-person 1st
                        :refer-number plural)
                    :ARG1 (s13u / umr-unknown
                        :ARG1-of (s13i2 / identity-91
                            :ARG2 (s13p2 / person
                                :refer-number singular
                                :refer-person 3rd)
                            :aspect state))
                    :quote s13x2
                    :aspect state
                    :polarity -)
                :op2 (s13x9 / 见-01
                    :ARG0 s13p
                    :ARG1 s13p2
                    :mod (s13x11 / 都)
                    :quote s13x2
                    :aspect performance
                    :polarity -))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 加入-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "阿比迪"))
        :ARG1 (s14x5 / 黑帮)
        :aspect performance)
    :op2 (s14x2 / 变成-01
        :ARG0 s14i2
        :ARG2 (s14x3 / 分子
            :mod (s14x4 / 激进
                :aspect state))
        :temporal (s14x6 / 来
            :op1 (s14x7 / 近年))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15x / 布告-00
        :ARG0 (s15x2 / 清真寺)
        :temporal (s15d / date-entity
            :year 2015)
        :mod (s15x3 / 曾)
        :aspect performance
        :topic (s15a / and
            :op1 (s15x15 / 支持-01
                :ARG1 (s15x17 / 反-01
                    :ARG1 (s15x18 / 恐)))
            :op2 (s15x16 / 尊严
                :mod (s15x19 / 生命))))
    :op2 (s15x4 / 震惊-01
        :ARG0 (s15x5 / 抱怨-01
            :ARG0 (s15i2 / individual-person
                :name (s15n / name
                    :op1 "阿比迪"))
            :temporal (s15x6 / 当时)
            :aspect performance)
        :ARG1 (s15x7 / 人
            :ARG0-of (s15x8 / 负责-01))
        :aspect performance)
    :op3 (s15x9 / 继续-01
        :ARG0 s15i2
        :ARG1 (s15x10 / 展现-01
            :ARG0 s15i2
            :ARG1 (s15x11 / 面目
                :mod (s15x12 / 仇恨))
            :aspect performance)
        :temporal (s15x13 / 后
            :op1 (s15x14 / 布告-00
                :aspect performance))
        :aspect activity))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 就读-01
        :ARG0 (s16i2 / individual-person
            :name (s16n / name
                :op1 "阿比迪"))
        :ARG1 (s16s / school
            :name (s16n2 / name
                :op1 "索尔福德"
                :op2 "大学"))
        :temporal (s16d / date-entity
            :year 2014))
    :op2 (s16x2 / 学习-01
        :ARG0 s16i2
        :ARG1 (s16x4 / 管理
            :mod (s16x5 / 工商))
        :temporal s16d)
    :op3 (s16x3 / 开除-01
        :ARG0 s16s
        :ARG1 s16i2
        :temporal (s16x6 / 后)))

# ::snt 17
# sentence level graph:
(s17x / 回到-01
    :ARG0 (s17x2 / 父母)
    :ARG1 (s17c / country
        :name (s17n / name
            :op1 "利比亚"))
    :temporal (s17x3 / 后
        :op1 (s17x4 / 下台-01
            :ARG0 (s17i2 / individual-person
                :name (s17n2 / name
                    :op1 "穆阿迈尔"
                    :op2 "·"
                    :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 成为-01
        :ARG0 (s18x4 / 住处
            :place (s18c / city-district
                :name (s18n2 / name
                    :op1 "法尔洛菲德"))
            :possessor (s18i2 / individual-person
                :name (s18n / name
                    :op1 "阿贝迪")))
        :ARG1 (s18x5 / 重点
            :topic-of (s18x6 / 调查-01
                :ARG0 (s18x7 / 警察)
                :aspect activity))
        :aspect performance)
    :op2 (s18c2 / consecutive
        :op1 (s18x2 / 破-02
            :ARG0 (s18x8 / 警察
                :mod (s18x12 / 武装))
            :ARG1 (s18x9 / 门)
            :instrument (s18x10 / 炸药
                :mod (s18x11 / 遥控-01))
            :aspect performance)
        :op2 (s18x3 / 进入-01
            :ARG0 s18x8
            :ARG1 (s18x13 / 房屋)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19x4 / 被捕-01
        :ARG0 (s19i5 / individual-person
            :name (s19n6 / name
                :op1 "伊斯梅尔")
            :ARG1-of (s19i6 / identity-91
                :ARG2 (s19x6 / 哥哥
                    :age 23
                    :ARG4-of (s19h2 / have-rel-role-91
                        :ARG1 (s19i7 / individual-person
                            :name (s19n5 / name
                                :op1 "阿贝迪"))))
                :aspect state))
        :place (s19x5 / 南部
            :part-of (s19c2 / city
                :name (s19n4 / name
                    :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19x / 关联-01
        :ARG1 (s19x7 / 袭击案)
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 展开-01
        :ARG0 (s20x4 / 警方)
        :ARG1 (s20x5 / 行动-01
            :ARG0 s20x4
            :aspect activity)
        :place (s20x6 / 地点
            :mod (s20x7 / 另外)
            :quant 2
            :unit (s20x8 / 个)
            :place (s20x9 / 南部
                :part-of (s20c / city
                    :name (s20n / name
                        :op1 "曼彻斯特"))))
        :aspect performance
        :mod (s20x19 / 还))
    :op2 (s20x2 / 突袭-01
        :ARG0 s20x4
        :ARG1 (s20x10 / 住址
            :quant 1
            :unit (s20x11 / 个)
            :place (s20c2 / city-district
                :name (s20n2 / name
                    :op1 "华里区")))
        :aspect performance)
    :op3 (s20x3 / 逮捕-01
        :ARG0 s20x4
        :ARG1 (s20x12 / 人士
            :quant 3
            :unit (s20x13 / 名)
            :ARG0-of (s20x14 / 支援-01
                :ARG1 (s20x15 / 网络
                    :part-of (s20x16 / 者
                        :ARG0-of (s20x17 / 袭击-01
                            :aspect performance)))
                :aspect habitual))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21x / 报-01
    :ARG0 (s21x2 / 人员
        :unit (s21x3 / 位)
        :quant 1
        :ARG0-of (s21x4 / 工作-01
            :aspect habitual
            :place (s21x5 / 社区
                :mod (s21x6 / 穆斯林))))
    :ARG1 (s21x7 / 称-02
        :ARG0 s21x2
        :ARG1 (s21x8 / 警告-01
            :ARG0 s21x2
            :ARG1 (s21x9 / 人
                :refer-number plural
                :place (s21c / country
                    :name (s21n / name
                        :op1 "英国")))
            :aspect performance
            :mod (s21x17 / 曾)
            :temporal (s21x18 / 前
                :op1 (s21t / temporal-quantity
                    :quant 5
                    :unit (s21x19 / 年))))
        :ARG2 (s21x10 / 发表-01
            :ARG0 (s21i2 / individual-person
                :name (s21n2 / name
                    :op1 "萨尔曼"))
            :ARG1 (s21x12 / 言论)
            :ARG3 (s21x13 / 声援-01
                :ARG1 (s21x14 / 分子
                    :mod (s21x15 / 恐怖)))
            :mod (s21x16 / 曾)
            :aspect performance))
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22x / 试图-01
    :ARG0 (s22x2 / 机关
        :mod (s22x3 / 情报))
    :ARG1 (s22x11 / 确定-01
        :ARG0 s22x2
        :ARG1 (s22u / umr-choice
            :op1 (s22x12 / 行事-01
                :ARG0 (s22x13 / 者
                    :ARG0-of (s22x14 / 袭击-01
                        :aspect performance))
                :mod (s22x15 / 单独)
                :aspect performance)
            :op2 (s22h / have-role-91
                :ARG1 s22x13
                :ARG2 (s22x16 / 成员
                    :part-of (s22x17 / 网络
                        :mod (s22x18 / 主义
                            :mod (s22x19 / 恐怖))))))
        :aspect process)
    :temporal (s22x4 / 后
        :op1 (s22x5 / 浮现-01
            :ARG0 (s22x6 / 情报
                :ARG1-of (s22i2 / identity-91
                    :ARG2 (s22x7 / 声称-01
                        :ARG2 (s22x8 / 回-01
                            :ARG0 (s22p / person
                                :refer-number singular
                                :refer-person 3rd)
                            :ARG1 (s22c / country
                                :name (s22n / name
                                    :op1 "叙利亚"))
                            :temporal (s22x9 / 最近)
                            :aspect performance
                            :quote s22x7)
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23x / 告诉-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "热拉德"
            :op2 "·"
            :op3 "科隆博")
        :ARG1-of (s23h / have-org-role-91
            :ARG2 (s23g / government-organization
                :name (s23n2 / name
                    :op1 "法国"
                    :op2 "内政"
                    :op3 "部"))
            :ARG3 (s23x2 / 部长)))
    :ARG1 (s23a2 / and
        :op1 (s23x9 / 回来-01
            :ARG1 (s23c5 / country
                :name (s23n9 / name
                    :op1 "叙利亚"))
            :aspect performance
            :quote s23x)
        :op2 (s23x4 / 联系-02
            :ARG1 (s23c2 / country
                :name (s23n4 / name
                    :op1 "伊斯兰国"))
            :aspect state
            :ARG1-of (s23x5 / 证实-01
                :aspect performance
                :quote s23x)
            :ARG1 (s23i3 / individual-person
                :name (s23n5 / name
                    :op1 "萨尔曼"))
            :quote s23x))
    :ARG2 (s23x3 / 电视台
        :place (s23c / country
            :name (s23n3 / name
                :op1 "法国")))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 逮捕-01
        :ARG0 (s24x6 / 当局
            :place (s24c / country
                :name (s24n / name
                    :op1 "叙利亚")))
        :ARG1 (s24x3 / 父亲
            :ARG3-of (s24h / have-rel-role-91
                :ARG2 (s24x4 / 者
                    :ARG0-of (s24x5 / 袭击-01
                        :aspect performance))))
        :temporal (s24d / date-entity
            :day 23
            :month 5)
        :aspect performance)
    :op2 (s24x2 / 逮捕-01
        :ARG0 s24x6
        :ARG1 (s24x7 / 弟弟
            :ARG3-of (s24h2 / have-rel-role-91
                :ARG2 s24x4))
        :temporal (s24d2 / date-entity
            :day 24
            :month 5)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 怀疑-01
    :ARG1 (s25a / and
        :op1 (s25x2 / 策划-01
            :ARG0 (s25x5 / 弟弟)
            :ARG1 (s25x6 / 袭击-01
                :aspect performance)
            :place (s25c / country
                :name (s25n / name
                    :op1 "叙利亚"))
            :aspect performance)
        :op2 (s25x3 / 接触-01
            :ARG0 s25x5
            :ARG1 (s25i2 / individual-person
                :name (s25n2 / name
                    :op1 "萨尔曼"))
            :frequency (s25x7 / 频繁)
            :aspect performance)
        :op3 (s25x4 / 熟知-01
            :ARG0 s25x5
            :ARG1 (s25x8 / 计划-01
                :ARG2 (s25x9 / 案
                    :mod (s25x10 / 爆炸-01
                        :aspect performance)
                    :place (s25s / sports-facility
                        :name (s25n3 / name
                            :op1 "曼彻斯特"
                            :op2 "竞技场")))
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26x / 显示-01
    :ARG0 (s26x2 / 图片
        :ARG1-of (s26x4 / 发表-01
            :ARG0 (s26n / newspaper
                :name (s26n2 / name
                    :op1 "《"
                    :op2 "纽约时报"
                    :op3 "》"))
            :aspect performance)
        :mod (s26x5 / 残片
            :part (s26x6 / 装置
                :ARG0-of (s26x7 / 爆炸-01
                    :aspect process)
                :mod (s26x8 / 简易))))
    :ARG1 (s26x3 / 藏-01
        :ARG1 (s26x9 / 炸药
            :part-of (s26x10 / 炸弹))
        :aspect state
        :place (s26x21 / 中
            :op1 (s26x11 / 容器
                :ARG1-of (s26x12 / 藏-01
                    :aspect performance
                    :place (s26o / or
                        :op1 (s26x16 / 中
                            :op1 (s26x17 / 夹克衫
                                :mod (s26x18 / 黑色)))
                        :op2 (s26x13 / 中
                            :op1 (s26x14 / 背包
                                :mod (s26x15 / 蓝色)))))
                :mod (s26x19 / 轻量级)
                :material (s26x20 / 金属))))
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27h / have-location-91
    :ARG0 (s27x / 者
        :ARG1-of (s27x2 / 受害-01
            :aspect performance)
        :quant (s27x3 / 大多数))
    :ARG1 (s27x4 / 周围
        :op1 (s27x5 / 者
            :ARG0-of (s27x6 / 袭击-01
                :aspect performance)))
    :temporal (s27x7 / 事发-01
        :ARG0 (s27i2 / implicit-argument)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 掀翻-00
        :ARG0 (s28x4 / 冲击力
            :mod (s28x5 / 爆炸))
        :ARG1 (s28x6 / 身躯
            :part (s28x7 / 者
                :ARG0-of (s28x8 / 袭击-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s28x2 / 穿透-00
        :ARG0 s28x6
        :ARG1 (s28x10 / 大门
            :medium-of (s28x9 / 进入-01
                :ARG1 (s28x11 / 竞技场)
                :aspect process))
        :aspect performance)
    :ARG0-of (s28x3 / 暗示-01
        :ARG1 (s28a2 / and
            :op1 (s28x16 / 藏-01
                :ARG1 (s28x19 / 装置
                    :ARG0-of (s28x20 / 爆炸-01
                        :aspect process))
                :place (s28x17 / 中
                    :op1 (s28x18 / 背包))
                :aspect performance)
            :op2 (s28x12 / 推向-01
                :ARG0 s28x19
                :ARG1 s28x7
                :ARG2 (s28x14 / 前)
                :aspect performance
                :temporal (s28x13 / 爆炸-01
                    :aspect performance)))
        :aspect state))

# ::snt 29
# sentence level graph:
(s29x / 发现-01
    :ARG1 (s29x2 / 装置
        :mod (s29x3 / 小型)
        :ARG0-of (s29x4 / 疑似-01
            :ARG1 (s29x5 / 引爆器
                :mod (s29x6 / 手动))
            :aspect state))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30x / 表示-01
    :ARG0 (s30i2 / individual-person
        :name (s30n / name
            :op1 "安珀"
            :op2 "·"
            :op3 "路德")
        :ARG1-of (s30h / have-org-role-91
            :ARG3 (s30x2 / 大臣
                :mod (s30x3 / 内政))))
    :ARG1 (s30a / and
        :op1 (s30x4 / 表示-01
            :ARG0 s30i2
            :ARG1 (s30x5 / 愤怒-01
                :ARG0 s30i2
                :aspect state
                :quote s30x)
            :ARG3 (s30x6 / 泄露-01
                :ARG0 (s30x7 / 媒体
                    :mod (s30x8 / 新闻))
                :ARG1 (s30a2 / and
                    :op1 (s30x9 / 名字
                        :possessor (s30i3 / individual-person
                            :name (s30n2 / name
                                :op1 "阿贝迪")))
                    :op2 (s30x10 / 信息
                        :mod (s30x11 / 绝密)
                        :subtraction s30x9)
                    :ARG1-of (s30x12 / 交给-01
                        :ARG2 (s30a3 / and
                            :op1 (s30x13 / 部门
                                :mod (s30x14 / 情报)
                                :place (s30c / country
                                    :name (s30n3 / name
                                        :op1 "美国")))
                            :op2 (s30x15 / 部门
                                :mod (s30x16 / 情报)
                                :place (s30c2 / country
                                    :name (s30n4 / name
                                        :op1 "法国"))))
                        :aspect performance
                        :quote s30x))
                :ARG0-of (s30x17 / 妨碍-01
                    :ARG1 (s30x18 / 工作
                        :mod (s30x19 / 调查-01
                            :aspect activity))
                    :aspect performance
                    :quote s30x)
                :aspect performance
                :quote s30x
                :temporal (s30x29 / 内
                    :op1 (s30t / temporal-quantity
                        :quant (s30x30 / 数)
                        :unit (s30x31 / 小时)
                        :temporal (s30i4 / implicit-argument
                            :op1 (s30x32 / 案发-01
                                :aspect performance)))))
            :quote s30x
            :aspect performance)
        :op2 (s30x20 / 需要-02
            :ARG1 (s30x21 / 人员
                :ARG0-of (s30x22 / 调查-01
                    :aspect activity
                    :quote s30x))
            :ARG2 (s30x23 / 避免-01
                :ARG0 s30x21
                :ARG1 (s30x24 / 引起-01
                    :ARG1 (s30x25 / 警觉-01
                        :ARG0 (s30x26 / 共犯
                            :ARG3-of (s30h2 / have-rel-role-91
                                :ARG2 (s30x27 / 者
                                    :ARG0-of (s30x28 / 袭击-01
                                        :aspect performance))))
                        :aspect state
                        :quote s30x)
                    :aspect performance
                    :quote s30x)
                :quote s30x
                :aspect performance)
            :aspect state
            :quote s30x))
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 要求-02
    :ARG0 (s31p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s31x2 / 方
        :mod (s31c / country
            :name (s31n / name
                :op1 "美")))
    :ARG2 (s31x3 / 继续-01
        :ARG0 s31x2
        :ARG1 (s31x4 / 泄露-01
            :ARG0 s31x2
            :ARG1 (s31x5 / 信息)
            :aspect process)
        :polarity -
        :aspect activity)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 认为-02
        :ARG1 (s32x3 / 行为
            :mod (s32x4 / 背叛-01
                :ARG0 (s32x6 / 官员
                    :mod (s32x7 / 我行我素)
                    :ARG1-of (s32h / have-org-role-91
                        :ARG2 (s32x8 / 机构
                            :mod (s32x9 / 情报))))
                :aspect performance
                :quote (s32s / s32i2))
            :mod (s32x5 / 这种))
        :ARG2 (s32x10 / 不利-01
            :ARG1 (s32x11 / 成功-01
                :ARG0 (s32x12 / 行动-01
                    :mod (s32x13 / 调查-01
                        :mod (s32x14 / 国际)
                        :aspect activity
                        :quote s32i2)
                    :aspect activity
                    :quote s32i2)
                :aspect process)
            :degree intensifier
            :aspect state
            :quote s32i2)
        :aspect state
        :quote (s32i2 / implicit-predicate))
    :op2 (s32x2 / 表明-01
        :ARG0 s32x3
        :ARG1 (s32x15 / 不断-01
            :ARG0 (s32x16 / 扩大-01
                :ARG1 (s32x17 / 漏洞
                    :mod (s32x18 / 安全))
                :aspect state
                :quote s32i2)
            :aspect state
            :quote s32i2
            :temporal (s32x19 / 正))
        :aspect performance
        :quote s32i2))

# ::snt 33
# sentence level graph:
(s33x / 称-02
    :ARG0 (s33x2 / 报道-01
        :ARG0 (s33c / company
            :name (s33n / name
                :op1 "BBC"))
        :aspect performance)
    :ARG1 (s33a / and
        :op1 (s33x3 / 表示-01
            :ARG0 (s33a2 / and
                :op1 (s33x4 / 政府
                    :place (s33c2 / country
                        :name (s33n2 / name
                            :op1 "英国")))
                :op2 (s33x5 / 警察
                    :place s33c2))
            :ARG1 (s33x6 / 愤怒-01
                :ARG0 s33a2
                :aspect state
                :quote s33x2)
            :temporal (s33x7 / 后
                :op1 (s33x8 / 展示-01
                    :ARG0 (s33x10 / 报纸
                        :place (s33c3 / country
                            :name (s33n3 / name
                                :op1 "美国")))
                    :ARG1 (s33x9 / 照片
                        :topic (s33x11 / 爆炸案
                            :place (s33c4 / city
                                :name (s33n4 / name
                                    :op1 "曼彻斯特")))
                        :mod (s33x12 / 现场))
                    :manner (s33x13 / 明显)
                    :aspect performance
                    :quote s33x2))
            :aspect performance
            :quote s33x2)
        :op2 (s33x14 / 表示-01
            :ARG0 (s33x16 / 主任
                :mod (s33x17 / 警察
                    :ARG0-of (s33x18 / 反-01
                        :ARG1 (s33x19 / 恐))))
            :ARG1 (s33x20 / 摧毁-01
                :ARG0 (s33x21 / 泄露-02
                    :aspect performance)
                :ARG1 (s33a3 / and
                    :op1 (s33x23 / 行动-01
                        :ARG1 (s33x24 / 调查-01
                            :ARG0 s33x17
                            :aspect activity)
                        :aspect activity)
                    :op2 (s33x25 / 自信-01
                        :ARG0 (s33x27 / 者
                            :ARG0-of (s33x28 / 受害-01
                                :aspect performance)))
                    :op3 (s33x26 / 自信-01
                        :ARG0 (s33x29 / 者
                            :ARG0-of (s33x30 / 目击-01
                                :aspect performance))))
                :mod (s33x22 / 无形中)
                :quote s33x2)
            :aspect performance
            :quote s33x2)
        :op3 (s33x15 / 道-01
            :ARG0 (s33x31 / 人士
                :mod (s33x32 / 消息)
                :place (s33g / government-organization
                    :name (s33n5 / name
                        :op1 "白厅")))
            :ARG1 (s33a4 / and
                :op1 (s33x34 / 愤怒-01
                    :ARG0 (s33p / person
                        :refer-person 1st
                        :refer-number plural)
                    :degree intensifier
                    :aspect state
                    :quote s33x15)
                :ARG0 (s33x36 / 接受-01
                    :ARG1 (s33x37 / 行为
                        :mod (s33x38 / 这种))
                    :mod (s33x39 / 绝对)
                    :aspect performance))
            :mod (s33x33 / 补充-01)
            :aspect performance
            :quote s33x2))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 发现-01
        :ARG0 (s34x6 / 警方)
        :ARG1 (s34x7 / 物品
            :ARG0-of (s34x8 / 可疑-01
                :aspect state)
            :place (s34p / park
                :name (s34n / name
                    :op1 "座堂"
                    :op2 "花园")))
        :temporal (s34d / date-entity
            :day (s34x9 / 第二天)
            :time (s34h / h13m32))
        :aspect performance)
    :op2 (s34x2 / 出动-01
        :ARG0 s34x6
        :ARG1 (s34x3 / 小组
            :ARG0-of (s34x4 / 控制-01
                :ARG1 (s34x5 / 爆炸-01
                    :aspect process)
                :aspect activity))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35x / 确认-02
    :ARG1 (s35x2 / 物品)
    :ARG2 (s35x3 / 衣物
        :ARG1-of (s35x4 / 遗留-01
            :ARG2 (s35x5 / 现场)
            :aspect performance))
    :temporal (s35x6 / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 提供-01
    :ARG0 (s36a / and
        :op1 (s36x2 / 居民
            :place (s36c / city
                :name (s36n / name
                    :op1 "曼彻斯特")))
        :op2 (s36x3 / 公司
            :mod (s36x4 / 出租车)))
    :ARG1 (s36a2 / and
        :op1 (s36x5 / 交通
            :mod (s36x7 / 免费))
        :op2 (s36x6 / 住宿
            :mod s36x7))
    :ARG2 (s36x8 / 民众
        :ARG0-of (s36x9 / 滞留-01
            :ARG1 (s36x10 / 演唱会)
            :aspect state))
    :medium (s36c2 / cultural-artifact
        :name (s36n2 / name
            :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 走散-00
    :ARG0 (s37a / and
        :op1 (s37x2 / 父母
            :quant (s37x4 / 许多))
        :op2 (s37x3 / 孩子
            :quant s37x4))
    :place (s37x5 / 演唱会)
    :temporal (s37x6 / 后
        :op1 (s37x7 / 事发-01
            :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x / 提供-02
        :ARG0 (s38x2 / 酒店
            :place (s38x3 / 附近)
            :quant 1
            :unit (s38x4 / 家))
        :ARG2 (s38x5 / 儿童
            :ARG0-of (s38x6 / 走失-00
                :aspect state))
        :ARG3 (s38x12 / 庇护-01
            :ARG0 s38x2
            :ARG1 s38x5
            :aspect performance)
        :aspect performance)
    :op2 (s38x7 / 带到-01
        :ARG0 (s38x13 / 警方)
        :ARG1 (s38x9 / 父母
            :refer-number plural)
        :ARG2 s38x2
        :aspect performance
        :purpose (s38x8 / 认领-00
            :ARG0 s38x9
            :ARG1 (s38x10 / 小孩)
            :aspect performance)))

# ::snt 39
# sentence level graph:
(s39c / consecutive
    :op1 (s39x / 暂停-01
        :ARG1 (s39x6 / 服务-01
            :ARG0 (s39s / station
                :name (s39n / name
                    :op1 "维多利亚站")
                :place (s39c2 / city
                    :name (s39n2 / name
                        :op1 "曼彻斯特"))
                :ARG0-of (s39x7 / 地处-01
                    :ARG1 (s39x11 / 下方
                        :op1 (s39x8 / 竞技场))
                    :mod (s39x9 / 部分)
                    :aspect state))
            :aspect process)
        :aspect state)
    :op2 (s39x2 / 疏散-01
        :ARG1 (s39x10 / 乘客)
        :aspect performance)
    :op3 (s39x3 / 继续-01
        :ARG1 (s39x4 / 关闭-01
            :ARG1 (s39x5 / 车站)
            :aspect state)
        :aspect state))

# ::snt 40
# sentence level graph:
(s40c / consecutive
    :op1 (s40x / 称-01
        :ARG0 (s40i3 / individual-person
            :name (s40n / name
                :op1 "特雷莎"
                :op2 "·"
                :op3 "梅")
            :ARG1-of (s40h / have-org-role-91
                :ARG3 (s40x3 / 首相)))
        :ARG1 (s40x4 / 事件)
        :ARG2 (s40x5 / 袭击-01
            :mod (s40x6 / 恐怖)
            :mod (s40x7 / 骇人听闻)
            :quote s40x
            :aspect performance)
        :aspect state)
    :op2 (s40x2 / 主持-01
        :ARG0 s40i3
        :ARG1 (s40x8 / 委员会
            :topic (s40x9 / 情况
                :manner (s40x10 / 紧急)
                :mod (s40x11 / 民事)))
        :temporal (s40x13 / 第二天
            :temporal (s40x14 / 早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41c / consecutive
    :op1 (s41x / 称-01
        :ARG0 (s41i3 / individual-person
            :name (s41n / name
                :op1 "安迪"
                :op2 "·"
                :op3 "伯纳姆"))
        :ARG1 (s41x3 / 事件)
        :ARG2 (s41x4 / 行为
            :mod (s41x5 / 邪恶)
            :quote s41x)
        :aspect state)
    :op2 (s41x2 / 致敬-01
        :ARG0 s41i3
        :ARG1 (s41a / and
            :op1 (s41x6 / 居民
                :mod (s41x8 / 当地))
            :op2 (s41x7 / 企业
                :mod s41x8)
            :ARG0-of (s41x9 / 帮助-01
                :ARG1 (s41x10 / 者
                    :ARG1-of (s41x11 / 受害-01
                        :aspect performance))
                :aspect performance))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42x / 宣布-01
    :ARG0 (s42p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s42x2 / 举行-01
        :ARG1 (s42x3 / 仪式
            :mod (s42x4 / 守夜))
        :place (s42p2 / park
            :name (s42n / name
                :op1 "阿尔伯特"
                :op2 "广场"))
        :aspect performance
        :temporal (s42x7 / 第二天
            :temporal (s42x8 / 晚上))
        :quote s42x)
    :aspect performance
    :temporal (s42x6 / 后来))

# ::snt 43
# sentence level graph:
(s43x / 宣布-01
    :ARG0 (s43x6 / 党派
        :mod (s43x7 / 各大))
    :ARG1 (s43x2 / 暂停-01
        :ARG0 (s43x3 / 活动
            :ARG1-of (s43i2 / identity-91
                :ARG2 (s43x4 / 竞选
                    :temporal (s43d / date-entity
                        :year 2017)
                    :place (s43c / country
                        :name (s43n / name
                            :op1 "英国"))
                    :mod (s43x5 / 大选))
                :aspect state))
        :aspect state
        :quote s43x)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44x / 表达-01
    :ARG0 (s44i2 / individual-person
        :name (s44n / name
            :op1 "伊丽莎白"
            :op2 "二世")
        :ARG1 (s44h / have-org-role-91
            :ARG3 (s44x9 / 女王)))
    :ARG1 (s44x2 / 同情-01
        :ARG0 s44i2
        :manner (s44x3 / 深切
            :degree intensifier)
        :aspect state
        :quote s44x)
    :affectee (s44x4 / 人
        :refer-number plural
        :ARG1-of (s44x5 / 影响-01
            :ARG0 (s44x6 / 事件
                :mod (s44x7 / 可怕)
                :mod (s44x8 / 这起))
            :aspect performance
            :quote s44x))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 发表-01
        :ARG0 (s45x5 / 作家
            :mod (s45x6 / 专栏
                :topic (s45x7 / 政治)))
        :ARG1 (s45x8 / 推特)
        :temporal (s45x14 / 后
            :op1 (s45x15 / 事发-01
                :ARG0 (s45i2 / implicit-argument)
                :aspect performance))
        :aspect performance)
    :op2 (s45x2 / 称-02
        :ARG0 s45x5
        :ARG1 (s45x9 / 需要-01
            :ARG1 (s45x10 / 寻找-01
                :ARG1 (s45x11 / 方案
                    :ARG0-of (s45x12 / 解决-01
                        :aspect process
                        :quote s45x)
                    :mod (s45x13 / 最终))
                :aspect activity
                :quote s45x)
            :aspect state
            :quote s45x)
        :aspect performance
        :quote s45x)
    :op3 (s45x3 / 认为-02
        :ARG0 (s45x16 / 人
            :mod (s45x17 / 部分))
        :ARG1 (s45x18 / 推特
            :mod (s45x19 / 这)
            :unit (s45x20 / 条)
            :ARG1-of (s45i3 / implicit-argument
                :ARG0 s45x5))
        :ARG2 (s45e / exist-91
            :ARG0 s45x18
            :ARG1 (s45x21 / 嫌疑
                :mod (s45x22 / 煽动-01
                    :ARG0 s45x18
                    :ARG2 (s45x23 / 发动-02
                        :ARG1 (s45x24 / 群体
                            :mod (s45x25 / 穆斯林)
                            :place (s45c / country
                                :name (s45n / name
                                    :op1 "英国")))
                        :ARG2 (s45x26 / 清洗-01
                            :mod (s45x27 / 种族)
                            :aspect process)
                        :aspect process)
                    :aspect activity))
            :aspect state)
        :aspect state)
    :op4 (s45x4 / 惹来-01
        :ARG0 s45x18
        :ARG1 (s45x28 / 非议-01
            :aspect performance)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46x / 举办-01
        :ARG0 (s46s / sports-organization
            :name (s46n / name
                :op1 "欧洲"
                :op2 "足球"
                :op3 "协会"))
        :ARG1 (s46x5 / 仪式
            :manner (s46x6 / 默哀-01
                :aspect performance))
        :purpose (s46x7 / 此)
        :temporal (s46x8 / 前
            :op1 (s46x9 / 开赛-01
                :ARG0 (s46g / game
                    :name (s46n2 / name
                        :op1 "欧霸杯"
                        :op2 "决赛")
                    :temporal (s46d / date-entity
                        :year 2017)
                    :place (s46c / country
                        :name (s46n3 / name
                            :op1 "瑞典"))
                    :ARG1-of (s46i5 / implicit-predicate
                        :ARG0 (s46a3 / and
                            :op1 (s46s5 / sports-organization
                                :name (s46n7 / name
                                    :op1 "曼彻斯特联"
                                    :op2 "足球"
                                    :op3 "俱乐部")
                                :ARG1-of (s46i6 / identity-91
                                    :ARG2 (s46x28 / 球会
                                        :place (s46x29 / 当地))
                                    :aspect state))
                            :op2 (s46s4 / sports-organization
                                :name (s46n6 / name
                                    :op1 "荷兰"
                                    :op2 "阿贾克斯")))))
                :aspect performance))
        :aspect performance)
    :op2 (s46x2 / 加强-01
        :ARG0 s46s
        :ARG1 (s46x10 / 措施
            :place (s46x13 / 周边
                :part-of (s46x14 / 球场))
            :ARG1-of (s46i4 / identity-91
                :ARG2 (s46x11 / 防护-01
                    :aspect performance
                    :mod (s46x12 / 安全))))
        :aspect performance)
    :op3 (s46x3 / 系上-01
        :ARG0 (s46x19 / 球员
            :part-of (s46x20 / 队
                :quant 2
                :ARG1-of (s46i2 / identity-91
                    :ARG2 (s46a2 / and
                        :op1 (s46s2 / sports-organization
                            :name (s46n4 / name
                                :op1 "曼彻斯特联"
                                :op2 "足球"
                                :op3 "俱乐部")
                            :ARG1-of (s46i3 / identity-91
                                :ARG2 (s46x26 / 球会
                                    :place (s46x27 / 当地))
                                :aspect state))
                        :op2 (s46s3 / sports-organization
                            :name (s46n5 / name
                                :op1 "荷兰"
                                :op2 "阿贾克斯")))
                    :aspect state)))
        :ARG1 (s46x17 / 丝带
            :mod (s46x18 / 黑))
        :temporal (s46x15 / 比赛-01
            :aspect performance)
        :manner (s46x16 / 不约而同)
        :aspect performance
        :purpose (s46x4 / 表达-01
            :ARG0 s46x19
            :ARG1 (s46x21 / 哀悼-01
                :ARG1 (s46x22 / 者
                    :ARG0-of (s46x23 / 罹难-01
                        :quote s46x4
                        :aspect performance
                        :cause (s46x24 / 事件
                            :mod (s46x25 / 此))))
                :quote s46x4
                :aspect performance)
            :aspect performance)))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47x / 声明-01
        :ARG0 (s47s / sports-organization
            :name (s47n / name
                :op1 "曼联"))
        :ARG1 (s47h / have-condition-91
            :ARG1 (s47x6 / 举办-01
                :ARG0 s47s
                :ARG1 (s47x7 / 仪式
                    :mod (s47x8 / 游行-01
                        :purpose (s47x9 / 庆祝-01
                            :aspect process)
                        :aspect process))
                :aspect performance
                :polarity -)
            :ARG2 (s47x4 / 顺利-01
                :ARG0 (s47x5 / 夺冠-01
                    :ARG0 s47s
                    :aspect performance)
                :ARG0 s47s
                :aspect state))
        :aspect performance
        :temporal (s47x19 / 之前
            :op1 (s47t / thing
                :refer-number singular
                :refer-person 3rd))
        :mod (s47x23 / 也))
    :op2 (s47x2 / 决议-01
        :ARG0 (s47x12 / 乐团
            :place (s47x13 / 当地
                :op1 (s47c / country
                    :name (s47n2 / name
                        :op1 "瑞典"))))
        :ARG1 (s47x14 / 取消-01
            :ARG0 s47x12
            :ARG1 (s47x300 / 出席-01
                :ARG0 s47x12
                :ARG1 (s47x302 / 演出-01
                    :ARG0 s47x12
                    :mod (s47x303 / 开幕-01
                        :aspect process)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :temporal (s47x10 / 后
            :op1 (s47x11 / 获知-01
                :ARG0 s47x12
                :ARG1 (s47x21 / 事件
                    :ARG1-of (s47i3 / identity-91
                        :ARG2 (s47x22 / 爆炸-01
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op3 (s47x3 / 表示-01
        :ARG1 (s47x20 / 言-01
            :ARG0 (s47i2 / identity-91
                :ARG1 (s47x18 / 这)
                :ARG2 (s47x16 / 时机
                    :temporal-of (s47x17 / 演出-01
                        :aspect process))
                :polarity -
                :aspect state
                :quote s47x3)
            :ARG1 (s47p / person
                :refer-number plural
                :refer-person 1st)
            :aspect state)
        :medium (s47x15 / 声明-01
            :ARG0 s47x12
            :aspect performance)
        :quote s47x12
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48x / 献给-01
        :ARG0 (s48x4 / 球会)
        :ARG1 (s48x5 / 奖杯)
        :ARG2 (s48c / city
            :name (s48n / name
                :op1 "曼彻斯特市"))
        :temporal (s48x6 / 后
            :op1 (s48x7 / 夺冠-01
                :ARG0 (s48s / sports-organization
                    :name (s48n2 / name
                        :op1 "曼联"))
                :place (s48g / game
                    :name (s48n3 / name
                        :op1 "欧霸杯"))
                :aspect performance))
        :aspect performance)
    :op2 (s48x2 / 捐出-01
        :ARG0 (s48a2 / and
            :op1 (s48s2 / sports-organization
                :name (s48n4 / name
                    :op1 "同城"
                    :op2 "劲旅"
                    :op3 "曼彻斯特城"
                    :op4 "足球"
                    :op5 "俱乐部"))
            :op2 s48s)
        :ARG1 (s48m / monetary-quantity
            :quant 1000000
            :unit (s48x10 / 英镑)
            :ARG1-of (s48x11 / 作为-01
                :ARG2 (s48x12 / 基金
                    :mod (s48x13 / 救助-01))
                :aspect state))
        :mod (s48x8 / 亦)
        :manner (s48x9 / 联手-01)
        :aspect performance)
    :op3 (s48x3 / 成为-01
        :ARG0 (s48a3 / and
            :op1 (s48x14 / 关键字
                :ARG1-of (s48i2 / identity-91
                    :ARG2 "ACITYUNITED"
                    :ARG1-of (s48i3 / identity-91
                        :ARG2 (s48x20 / 团结之城)))
                :possessor s48x12)
            :op2 (s48x15 / 作品
                :mod (s48x16 / 相关-01)
                :mod (s48x17 / 图文)
                :ARG1-of (s48x18 / 衍伸-01)))
        :ARG1 (s48x19 / 话题
            :mod (s48x21 / 大))
        :place (s48x22 / 网络
            :mod (s48x23 / 社交))
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / but-91
        :ARG1 (s49h / have-reason-91
            :ARG1 (s49x / 震惊-01
                :ARG0 (s49i2 / individual-person
                    :name (s49n / name
                        :op1 "佩普"
                        :op2 "·"
                        :op3 "瓜迪奥拉")
                    :ARG1-of (s49h2 / have-org-role-91
                        :ARG2 (s49s / sports-organization
                            :name (s49n2 / name
                                :op1 "曼彻斯特城"
                                :op2 "足球"
                                :op3 "俱乐部队"))
                        :ARG3 (s49x4 / 教练
                            :mod (s49x5 / 总))))
                :temporal (s49x6 / 后
                    :op1 (s49x7 / 听闻-01
                        :ARG0 s49i2
                        :ARG1 (s49x8 / 事件
                            :ARG1-of (s49i3 / identity-91
                                :ARG2 (s49x9 / 爆炸案)
                                :aspect state))
                        :aspect performance))
                :degree intensifier
                :aspect state
                :mod (s49x38 / 相当))
            :ARG2 (s49x2 / 参与-01
                :ARG0 (s49p / person
                    :refer-number plural
                    :ARG1-of (s49h3 / have-rel-role-91
                        :ARG2 s49i2
                        :ARG3 (s49x10 / 妻儿)))
                :ARG1 (s49x13 / 演唱会
                    :temporal (s49x14 / 当晚)
                    :ARG1-of (s49i6 / implicit-argument
                        :ARG0 (s49i4 / individual-person
                            :name (s49n3 / name
                                :op1 "亚莉安娜"))
                        :aspect performance))
                :mod (s49x11 / 正好)
                :mod (s49x12 / 也)
                :aspect performance))
        :ARG2 (s49x3 / 得知-01
            :ARG0 s49i2
            :ARG2 (s49x15 / 安然无恙
                :ARG2-of (s49h4 / have-mod-91
                    :ARG1 s49p
                    :aspect state))
            :aspect state))
    :op2 (s49b3 / but-91
        :ARG1 (s49x16 / 表态-01
            :ARG0 s49s
            :ARG1 (s49x17 / 意见
                :mod (s49x18 / 后续)
                :topic (s49x19 / 问题
                    :ARG1-of (s49x20 / 相关-01
                        :ARG2 (s49x21 / 家庭))))
            :aspect performance
            :reason (s49x22 / 伤亡-01
                :ARG1-of (s49x23 / 造成-01
                    :ARG0 s49x9))))
    :op3 (s49b2 / but-91
        :ARG1 (s49x24 / 指定-02
            :ARG0 (s49x25 / 政府
                :place (s49x27 / 当地))
            :ARG1 (s49s2 / sports-facility
                :name (s49n4 / name
                    :op1 "阿提哈德"
                    :op2 "球场")
                :ARG1-of (s49i5 / identity-91
                    :ARG2 (s49x28 / 球场
                        :mod (s49x29 / 主))))
            :ARG2 (s49x26 / 中心
                :mod (s49x30 / 救难
                    :mod (s49x31 / 紧急)))
            :aspect state
            :purpose (s49x32 / 协助-02
                :ARG2 (s49x33 / 安顿-01
                    :ARG1 (s49x34 / 员
                        :ARG0-of (s49x35 / 伤-01
                            :reason s49x9))
                    :aspect performance)
                :aspect process)
            :temporal (s49x36 / 当晚
                :op1 (s49x37 / 事发-01
                    :aspect performance)))))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50x / 取消-01
        :ARG0 (s50s / sports-organization
            :name (s50n / name
                :op1 "切尔西"
                :op2 "足球"
                :op3 "俱乐部")
            :ARG0-of (s50x6 / 拿下-01
                :ARG1 (s50x7 / 冠军
                    :mod (s50x8 / 总))
                :place (s50g / game
                    :name (s50n2 / name
                        :op1 "英格兰"
                        :op2 "超级"
                        :op3 "联赛"))
                :aspect performance
                :temporal (s50x26 / 甫))
            :ARG1-of (s50i2 / include-91
                :ARG2 (s50x9 / 球队
                    :part-of (s50x10 / 决赛)
                    :refer-number plural)))
        :ARG1 (s50x13 / 活动
            :mod (s50x14 / 庆祝-01
                :ARG1 (s50x16 / 夺冠-01))
            :manner (s50x15 / 游街-01)
            :ARG1-of (s50x17 / 预定-01
                :mod (s50x18 / 原本)
                :aspect performance))
        :reason (s50x3 / 事件
            :mod (s50x4 / 突发)
            :unit 1
            :mod (s50x5 / 此))
        :temporal (s50x11 / 前夕
            :op1 (s50x12 / 开赛-01
                :ARG0 (s50g2 / game
                    :name (s50n3 / name
                        :op1 "英格兰"
                        :op2 "足总杯"
                        :op3 "总决赛"))
                :aspect process))
        :aspect performance)
    :op2 (s50x2 / 投入-02
        :ARG0 s50s
        :ARG1 (s50x19 / 资源
            :ARG1-of (s50x24 / 预定-01
                :purpose (s50x23 / 庆祝-01
                    :aspect process)
                :mod (s50x25 / 原本)
                :aspect state))
        :ARG2 (s50x20 / 行列
            :part (s50x21 / 救助-01
                :aspect process)
            :part (s50x22 / 赈灾-01
                :aspect process))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 取消-01
    :ARG0 (s51s / sports-organization
        :name (s51n / name
            :op1 "阿森纳"
            :op2 "足球"
            :op3 "俱乐部")
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x4 / 队伍
                :mod (s51x5 / 决赛)
                :mod (s51x6 / 另)
                :quant 1)))
    :ARG1 (s51x2 / 活动
        :manner (s51x3 / 直播-01
            :aspect process)
        :ARG1-of (s51x7 / 举办-01
            :place (s51s2 / sports-facility
                :name (s51n2 / name
                    :op1 "酋长"
                    :op2 "球场")
                :ARG1-of (s51i3 / identity-91
                    :ARG2 (s51x8 / 主场
                        :possessor s51s)))
            :ARG1-of (s51x9 / 原订-01
                :aspect state)
            :aspect process))
    :reason (s51x10 / 因素
        :topic (s51x11 / 安全))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52x / 成为-01
    :ARG1 (s52s / sports-facility
        :name (s52n / name
            :op1 "千禧"
            :op2 "球场")
        :ARG1-of (s52i2 / identity-91
            :ARG2 (s52x2 / 场地
                :mod (s52x3 / 决赛)
                :place-of (s52e / event
                    :name (s52n2 / name
                        :op1 "2017"
                        :op2 "年"
                        :op3 "欧洲"
                        :op4 "冠军"
                        :op5 "联赛"
                        :op6 "决赛")))))
    :ARG2 (s52x4 / 比赛
        :mod (s52x5 / 足球)
        :ord (s52o / ordinal-entity
            :value 1
            :unit (s52x6 / 个))
        :ARG0-of (s52x7 / 封闭-01
            :ARG1 (s52x8 / 顶棚)
            :ARG1-of (s52h / have-reason-91
                :ARG2 (s52a / and
                    :op1 (s52x9 / 音乐会)
                    :op2 (s52x10 / 球赛
                        :mod (s52x11 / 橄榄)))
                :polarity -)
            :aspect performance))
    :aspect performance
    :reason (s52x12 / 事件
        :mod (s52x13 / 此)
        :quant 1))

# ::snt 53
# sentence level graph:
(s53x / 写道-01
    :ARG0 (s53i2 / individual-person
        :name (s53n / name
            :op1 "亚莉安娜"))
    :ARG1 (s53a / and
        :op1 (s53x2 / 碎-01
            :ARG0 (s53x3 / 心)
            :aspect state
            :quote s53x)
        :op2 (s53x4 / 觉得-01
            :ARG1 (s53x5 / 抱歉-01
                :quote s53x
                :aspect state)
            :manner (s53x6 / 打从心底)
            :aspect state)
        :op3 (s53x7 / 不知-01
            :ARG1 (s53x8 / 说-01
                :ARG1 (s53u / umr-unknown)
                :quote s53x
                :aspect process)
            :aspect state))
    :ARG2 (s53c / cultural-artifact
        :name (s53n2 / name
            :op1 "推特"))
    :temporal (s53i / implicit-argument
        :op1 (s53t / temporal-quantity
            :quant (s53x9 / 几)
            :unit (s53x10 / 小时)
            :temporal (s53x11 / 后
                :op1 (s53x12 / 事发-01
                    :ARG0 (s53i3 / implicit-argument)
                    :aspect performance
                    :modal-strength full-affirmative))))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54x / 确定-01
        :ARG1 (s54x2 / 公司
            :mod (s54x3 / 唱片))
        :ARG2 (s54x4 / 取消-01
            :ARG1 (s54x5 / 演出-01
                :ARG1 (s54x6 / 场次
                    :part (s54e / event
                        :name (s54n / name
                            :op1 "危险"
                            :op2 "尤物"
                            :op3 "世界"
                            :op4 "巡回"))
                    :place (s54c / continent
                        :name (s54n2 / name
                            :op1 "欧洲")))
                :aspect process)
            :aspect performance)
        :aspect state
        :temporal (s54x11 / 其后))
    :op2 (s54x7 / 让-02
        :ARG0 s54x2
        :ARG1 (s54i2 / individual-person
            :name (s54n3 / name
                :op1 "亚莉安娜"))
        :ARG2 (s54a2 / and
            :op1 (s54x8 / 返回-01
                :ARG0 s54i2
                :ARG1 (s54x10 / 家
                    :place (s54s / state
                        :name (s54n4 / name
                            :op1 "佛罗里达"
                            :op2 "州")
                        :place (s54c2 / country
                            :name (s54n5 / name
                                :op1 "美国"))))
                :aspect performance)
            :op2 (s54x9 / 休息-01
                :ARG0 s54i2
                :aspect performance))
        :aspect performance
        :mod (s54x12 / 先)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55x / 搭乘-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "亚莉安娜")
            :ARG2-of (s55x3 / 拍到-01
                :ARG0 (s55x4 / 媒体)
                :aspect performance))
        :ARG1 (s55x5 / 飞机
            :mod (s55x6 / 私人))
        :temporal (s55d / date-entity
            :timezone (s55x7 / 下午)
            :day (s55x8 / 翌日))
        :aspect performance)
    :op2 (s55x2 / 抵-02
        :ARG0 s55i2
        :ARG1 (s55s / state
            :name (s55n2 / name
                :op1 "佛州"))
        :aspect performance)
    :op3 (s55h / have-mod-91
        :ARG1 (s55x9 / 神情
            :possessor s55i2)
        :ARG2 (s55x10 / 憔悴)
        :aspect state)
    :op4 (s55h2 / have-mod-91
        :ARG1 (s55x11 / 眼睛
            :part-of s55i2)
        :ARG2 (s55x12 / 浮肿)
        :aspect state))

# ::snt 56
# sentence level graph:
(s56x / 发表-01
    :ARG0 (s56i2 / individual-person
        :name (s56n / name
            :op1 "亚莉安娜"))
    :ARG1 (s56x2 / 声明-01
        :ARG0 s56i2
        :ARG1 (s56a / and
            :op1 (s56x3 / 愿意-01
                :ARG0 s56i2
                :ARG1 (s56x5 / 支付-01
                    :ARG1 (s56x6 / 费用
                        :mod (s56x7 / 丧葬
                            :mod (s56x8 / 粉丝
                                :ARG0-of (s56x9 / 遇难-01
                                    :aspect state
                                    :quote s56x2)
                                :mod (s56x10 / 所有))))
                    :aspect process
                    :quote s56x2)
                :aspect state
                :quote s56x2)
            :op2 (s56x4 / 举办-01
                :ARG1 (s56x11 / 追思-01
                    :ARG1 s56x8
                    :aspect performance
                    :quote s56x2)
                :aspect performance
                :quote s56x2))
        :aspect performance)
    :aspect performance
    :temporal (s56i3 / implicit-predicate
        :op1 (s56t / temporal-quantity
            :quant 3
            :unit (s56x12 / 天)
            :temporal-of (s56x13 / 后
                :op1 (s56x14 / 事发-01
                    :aspect performance)))))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 宣布-01
        :ARG0 (s57x2 / 公司
            :mod (s57x3 / 唱片))
        :ARG1 (s57x4 / 照常-01
            :ARG0 (s57x5 / 举行-01
                :ARG1 (s57a2 / and
                    :op1 (s57x6 / 演唱会
                        :place (s57x7 / 国家
                            :mod (s57c / continent
                                :name (s57n / name
                                    :op1 "欧洲")))
                        :mod (s57x8 / 部分))
                    :op2 (s57x9 / 巡回-01
                        :ARG1 (s57c2 / continent
                            :name (s57n2 / name
                                :op1 "亚洲"))
                        :aspect process
                        :quote s57x))
                :aspect process
                :quote s57x)
            :aspect state
            :quote s57x)
        :aspect performance))

# ::snt 58
# sentence level graph:
(s58x / 宣布-01
    :ARG0 (s58i2 / individual-person
        :name (s58n / name
            :op1 "亚莉安娜"))
    :ARG1 (s58a / and
        :op1 (s58x2 / 重返-01
            :ARG0 s58i2
            :ARG1 (s58x4 / 地
                :place-of (s58x5 / 发生-01
                    :ARG0 (s58x6 / 事故)
                    :aspect performance
                    :quote s58x)
                :ARG1-of (s58i3 / identity-91
                    :ARG2 (s58c / city
                        :name (s58n2 / name
                            :op1 "曼彻斯特")
                        :mod (s58c2 / country
                            :name (s58n3 / name
                                :op1 "英国")))))
            :aspect performance
            :quote s58x)
        :op2 (s58x3 / 举行-01
            :ARG0 s58i2
            :ARG1 (s58e / event
                :name (s58n4 / name
                    :op1 "公益"
                    :op2 "演唱会"
                    :op3 "One"
                    :op4 "Love"
                    :op5 "Manchester"))
            :aspect performance
            :quote s58x))
    :temporal (s58d / date-entity
        :month 5
        :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59x / 宣布-01
        :ARG1 (s59x2 / 举行-01
            :ARG1 (s59x5 / 演唱会
                :mod (s59x6 / 公益))
            :temporal (s59d2 / date-entity
                :month 6
                :day 4)
            :place (s59s / sports-facility
                :name (s59n / name
                    :op1 "老"
                    :op2 "特拉福德"
                    :op3 "板球场"))
            :aspect performance
            :quote s59x)
        :temporal (s59d / date-entity
            :month 5
            :day 30)
        :aspect performance)
    :op2 (s59x3 / 包括-01
        :ARG0 (s59x7 / 艺人
            :ARG0-of (s59x8 / 演出-01
                :ARG0-of (s59x9 / 共同-01
                    :aspect state
                    :quote s59x)
                :aspect performance
                :quote s59x))
        :ARG1 (s59a2 / and
            :op1 (s59i2 / individual-person
                :name (s59n2 / name
                    :op1 "凯蒂"
                    :op2 "·"
                    :op3 "佩芮"))
            :op2 (s59i4 / individual-person
                :name (s59n4 / name
                    :op1 "麦莉"
                    :op2 "·"
                    :op3 "希拉"))
            :op3 (s59s2 / social-group
                :name (s59n5 / name
                    :op1 "酷玩"
                    :op2 "乐团"))
            :op4 (s59i3 / individual-person
                :name (s59n3 / name
                    :op1 "小"
                    :op2 "贾斯汀"))
            :op5 (s59i5 / individual-person
                :name (s59n6 / name
                    :op1 "亚瑟小子"))
            :op6 (s59i6 / individual-person
                :name (s59n8 / name
                    :op1 "奈尔"
                    :op2 "·"
                    :op3 "霍兰"))
            :op7 (s59i7 / individual-person
                :name (s59n9 / name
                    :op1 "菲瑞"
                    :op2 "·"
                    :op3 "威廉斯"))
            :op8 (s59s3 / social-group
                :name (s59n7 / name
                    :op1 "黑眼"
                    :op2 "豆豆"))
            :op9 (s59s4 / social-group
                :name (s59n10 / name
                    :op1 "接招"
                    :op2 "合唱团")))
        :aspect state
        :quote s59x)
    :op3 (s59x4 / 超过-01
        :ARG0 (s59x10 / 资金
            :ARG1-of (s59x11 / 募得-01
                :aspect performance
                :quote s59x))
        :ARG1 (s59m / monetary-quantity
            :value 2500000
            :unit (s59x12 / 美元))
        :aspect state
        :quote s59x))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60x / 表达-01
        :ARG0 (s60a2 / and
            :op1 (s60x9 / 领导人
                :mod (s60x7 / 国
                    :quant (s60x10 / 多)))
            :op2 (s60x8 / 政府
                :mod s60x7))
        :ARG1 (s60x3 / 慰问-01
            :aspect performance)
        :aspect performance)
    :op2 (s60x2 / 包括-01
        :ARG1 (s60a3 / and
            :op1 (s60c / country
                :name (s60n / name
                    :op1 "亚美尼亚"))
            :op2 (s60c2 / country
                :name (s60n2 / name
                    :op1 "澳大利亚"))
            :op3 (s60c3 / country
                :name (s60n3 / name
                    :op1 "亚塞拜然"))
            :op4 (s60c4 / country
                :name (s60n4 / name
                    :op1 "比利时"))
            :op5 (s60c5 / country
                :name (s60n5 / name
                    :op1 "加拿大"))
            :op6 (s60c6 / country
                :name (s60n6 / name
                    :op1 "中国"))
            :op7 (s60c7 / country
                :name (s60n7 / name
                    :op1 "法国"))
            :op8 (s60c8 / country
                :name (s60n8 / name
                    :op1 "德国"))
            :op9 (s60c9 / country
                :name (s60n9 / name
                    :op1 "希腊"))
            :op10 (s60c10 / country
                :name (s60n10 / name
                    :op1 "匈牙利"))
            :op11 (s60c11 / country
                :name (s60n11 / name
                    :op1 "印度"))
            :op12 (s60c12 / country
                :name (s60n12 / name
                    :op1 "伊朗"))
            :op13 (s60c13 / country
                :name (s60n13 / name
                    :op1 "以色列"))
            :op14 (s60c14 / country
                :name (s60n14 / name
                    :op1 "日本"))
            :op15 (s60c15 / country
                :name (s60n15 / name
                    :op1 "肯亚"))
            :op16 (s60c16 / country
                :name (s60n16 / name
                    :op1 "马来西亚"))
            :op17 (s60c17 / country
                :name (s60n17 / name
                    :op1 "荷兰"))
            :op18 (s60c18 / country
                :name (s60n18 / name
                    :op1 "挪威"))
            :op19 (s60c19 / country
                :name (s60n19 / name
                    :op1 "巴勒斯坦"))
            :op20 (s60c20 / country
                :name (s60n20 / name
                    :op1 "菲律宾"))
            :op21 (s60c21 / country
                :name (s60n21 / name
                    :op1 "俄罗斯"))
            :op22 (s60c22 / country
                :name (s60n22 / name
                    :op1 "新加坡"))
            :op23 (s60c23 / country
                :name (s60n23 / name
                    :op1 "西班牙"))
            :op24 (s60c24 / country
                :name (s60n24 / name
                    :op1 "瑞典"))
            :op25 (s60c25 / country
                :name (s60n25 / name
                    :op1 "美国")))
        :aspect state))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :before s1d)
        (s2x :overlap s2x2)
        (s2x :after s2x5)
        (s2x :after s2x8)
        (s1x :after s2x)
        (s2d :overlap s2x)
        (document-creation-time :before s2d)
        (s3d :overlap s3x)
        (s3d :overlap s3x4)
        (s3d :overlap s3x)
        (document-creation-time :before s3d)
        (document-creation-time :before s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x10)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x14)
        (s4x10 :after s5x)
        (s5x :overlap s5x2)
        (s5x2 :before s5x7)
        (s5x7 :overlap s5x8)
        (document-creation-time :after s6i2)
        (s6i2 :overlap s6x)
        (s6x :after s6x3)
        (s6x :after s6x4)
        (s6x :after s6h)
        (s6i2 :overlap s6i3)
        (s6i3 :overlap s6x7)
        (s6x7 :before s6x11)
        (document-creation-time :before s6d)
        (s7x :before s7x3)
        (s7x3 :before s7x5)
        (s7x :before s7x6)
        (s7x6 :overlap s7x8)
        (s6x7 :after s7x)
        (s8x5 :before s8x4)
        (document-creation-time :overlap s8x)
        (s6x7 :after s9x)
        (s9x :overlap s9x6)
        (s9x6 :after s9x8)
        (s9x8 :overlap s9x10)
        (s9x8 :overlap s9x13)
        (s9x13 :before s9x15)
        (s9x13 :overlap s9i2)
        (s9i2 :overlap s9i3)
        (s9i3 :before s9x3)
        (document-creation-time :before s10x)
        (document-creation-time :before s11x)
        (s11x :before s11x4)
        (s11x :overlap s11i3)
        (s11x :before s11x8)
        (s11x8 :overlap s11x10)
        (document-creation-time :before s12x)
        (s12x :after s12x2)
        (s12x2 :overlap s12x9)
        (s12x9 :overlap s12x10)
        (document-creation-time :before s12x4)
        (s12x4 :overlap s12i3)
        (s12i3 :overlap s12i4)
        (document-creation-time :before s12d)
        (s12x4 :after s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x2)
        (s13x2 :overlap s13x8)
        (s13x8 :overlap s13x9)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s15d :overlap s15x)
        (document-creation-time :before s15d)
        (s15x :after s15x4)
        (s15x4 :before s15x5)
        (s15x5 :overlap s15x8)
        (s15x4 :after s15x9)
        (s15x9 :overlap s15x10)
        (s15x10 :before s15x14)
        (s16d :overlap s16x)
        (document-creation-time :before s16d)
        (s16x :overlap s16x2)
        (s16x2 :after s16x3)
        (document-creation-time :before s17x)
        (s17x :before s17x4)
        (document-creation-time :before s18x)
        (s18x :overlap s18x6)
        (s18x6 :overlap s18x2)
        (s18x2 :overlap s18x3)
        (document-creation-time :before s19x4)
        (s19x4 :overlap s19x)
        (document-creation-time :before s20x)
        (s20x :overlap s20x5)
        (s20x5 :overlap s20x2)
        (s20x2 :overlap s20x3)
        (s20x3 :before s20x14)
        (s20x14 :overlap s20x17)
        (document-creation-time :before s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (s21x7 :before s21x8)
        (s21x8 :before s21x10)
        (s21x10 :overlap s21x13)
        (document-creation-time :before s22x)
        (s22x :overlap s22x11)
        (s22x11 :before s22x12)
        (s22x12 :overlap s22x14)
        (s22x12 :overlap s22h)
        (s22x11 :before s22x5)
        (s22x5 :overlap s22x7)
        (s22x7 :before s22x8)
        (document-creation-time :before s23x)
        (s23x :after s23x9)
        (s23x9 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (s24d :overlap s24x)
        (s24d2 :overlap s24x2)
        (document-creation-time :before s24d)
        (document-creation-time :before s24d2)
        (s24x :after s24x2)
        (document-creation-time :before s25x)
        (s25x :before s25x2)
        (s25x2 :after s25x6)
        (s25x2 :overlap s25x3)
        (s25x3 :overlap s25x4)
        (s25x4 :overlap s25x8)
        (s25x8 :after s25x10)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (s26x4 :before s26x7)
        (s26x :before s26x3)
        (s26x3 :overlap s26x12)
        (document-creation-time :before s27h)
        (s27h :overlap s27x2)
        (s27x2 :before s27x6)
        (s27x6 :overlap s27x7)
        (s28x :before s28x8)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x3)
        (s28x3 :before s28x16)
        (s28x3 :before s28x12)
        (s28x12 :overlap s28x13)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x4)
        (s30x4 :overlap s30x5)
        (s30x5 :before s30x6)
        (s30x6 :before s30x12)
        (s30x6 :after s30x17)
        (s30x6 :before s30x32)
        (s30x :overlap s30x20)
        (s30x20 :overlap s30x22)
        (s30x20 :overlap s30x23)
        (s30x23 :overlap s30x24)
        (s30x24 :overlap s30x25)
        (s30x25 :before s30x28)
        (s30x :overlap s31x)
        (s31x :overlap s31x3)
        (s31x :before s31x4)
        (s32x :before s32x4)
        (s32x :overlap s32x10)
        (s32x10 :overlap s32x11)
        (s32x11 :overlap s32x12)
        (s32x12 :overlap s32x13)
        (s32x :overlap s32x2)
        (s32x2 :overlap s32x15)
        (s32x15 :overlap s32x16)
        (document-creation-time :before s33x)
        (s33x :overlap s33x2)
        (s33x :overlap s33x3)
        (s33x3 :overlap s33x6)
        (s33x6 :before s33x8)
        (s33x :before s33x14)
        (s33x14 :before s33x20)
        (s33x20 :before s33x21)
        (s33x20 :overlap s33x23)
        (s33x23 :overlap s33x24)
        (s33x20 :before s33x28)
        (s33x20 :before s33x30)
        (s34d :overlap s34x)
        (document-creation-time :before s34d)
        (s34x :overlap s34x8)
        (s34x :after s34x2)
        (s34x2 :overlap s34x4)
        (s34x :after s35x)
        (s35x :before s35x4)
        (document-creation-time :before s36x)
        (s36x :overlap s36x9)
        (document-creation-time :before s37x)
        (s37x :before s37x7)
        (s37x :after s38x)
        (s38x :before s38x6)
        (s38x :overlap s38x12)
        (s38x :after s38x7)
        (s38x7 :after s38x8)
        (s37x7 :before s39x)
        (s39x :overlap s39x6)
        (s39x :before s39x2)
        (s39x2 :before s39x3)
        (s39x3 :overlap s39x4)
        (document-creation-time :before s40x)
        (s40x :after s40x2)
        (document-creation-time :before s41x)
        (s41x :overlap s41x2)
        (s41x2 :before s41x9)
        (s41x9 :before s41x11)
        (s41x2 :after s42x)
        (s42x :after s42x2)
        (s42x7 :overlap s42x)
        (document-creation-time :before s43x)
        (document-creation-time :before s43d)
        (s43x :overlap s43x2)
        (document-creation-time :before s44x)
        (s44x :overlap s44x2)
        (s44x2 :before s44x5)
        (document-creation-time :before s45x)
        (s45x :before s45x15)
        (s45x :overlap s45x2)
        (s45x2 :overlap s45x9)
        (s45x9 :overlap s45x10)
        (s45x10 :overlap s45x12)
        (s45x2 :after s45x3)
        (s45x3 :overlap s45e)
        (s45e :overlap s45x22)
        (s45x22 :overlap s45x23)
        (s45x23 :overlap s45x26)
        (s45x3 :overlap s45x4)
        (s45x4 :overlap s45x28)
        (document-creation-time :before s46x)
        (s46x :overlap s46x6)
        (s46x :before s46x9)
        (s46x :overlap s46x2)
        (s46x2 :overlap s46x11)
        (s46x2 :overlap s46x3)
        (s46x3 :overlap s46x15)
        (s46x15 :overlap s46x4)
        (s46x4 :overlap s46x21)
        (s46x21 :before s46x23)
        (document-creation-time :before s46d)
        (s46x9 :before s47x)
        (s47x :after s47x6)
        (s47x6 :overlap s47x9)
        (s47x :after s47x4)
        (s47x4 :overlap s47x5)
        (document-creation-time :before s47x2)
        (s47x2 :overlap s47x14)
        (s47x14 :overlap s3x2)
        (s3x2 :overlap s47x303)
        (s47x2 :before s47x11)
        (s47x11 :before s47x22)
        (s47x2 :overlap s47x3)
        (s47x3 :overlap s47x18)
        (s47x3 :overlap s47x15)
        (s48x :after s48x7)
        (s48x :overlap s48x2)
        (s48x2 :overlap s48x11)
        (s48x11 :overlap s48x13)
        (document-creation-time :before s48x3)
        (s48x3 :overlap s48x16)
        (s48x16 :overlap s48x18)
        (document-creation-time :before s49x)
        (s49x :before s49x7)
        (s49x :before s49x2)
        (s49x2 :after s49x3)
        (s49x2 :after s49x3)
        (s49x3 :overlap s49h4)
        (s49x3 :after s49x16)
        (s49x16 :overlap s49x20)
        (s49x16 :before s49x22)
        (s49x22 :overlap s49x23)
        (document-creation-time :before s49x24)
        (s49x24 :after s49x32)
        (s49x32 :overlap s49x33)
        (s49x33 :before s49x35)
        (s49x24 :before s49x37)
        (document-creation-time :before s50x)
        (s50x :before s50x6)
        (s50x :overlap s50x14)
        (s50x14 :before s50x16)
        (s50x14 :overlap s50x15)
        (s50x15 :before s50x17)
        (s50x :after s50x12)
        (s50x :overlap s50x2)
        (s50x2 :before s50x24)
        (s50x24 :after s50x23)
        (s50x2 :overlap s50x21)
        (s50x21 :overlap s50x22)
        (document-creation-time :before s51x)
        (s51x :overlap s51x3)
        (s51x3 :overlap s51x7)
        (s51x7 :before s51x9)
        (document-creation-time :before s52x)
        (s52x :overlap s52x7)
        (document-creation-time :before s53x)
        (s53x :overlap s53x2)
        (s53x2 :overlap s53x4)
        (s53x4 :overlap s53x7)
        (s53x :before s53x12)
        (document-creation-time :before s54x)
        (s54x :overlap s54x4)
        (s54x4 :after s54x5)
        (s54x :overlap s54x7)
        (s54x7 :overlap s54x8)
        (s54x8 :overlap s54x9)
        (document-creation-time :before s55x)
        (s55x :overlap s55x3)
        (s55x :after s55x2)
        (s55x2 :overlap s55h)
        (s55h :overlap s55h2)
        (document-creation-time :before s55d)
        (document-creation-time :before s57x)
        (s57x :after s57x4)
        (s57x4 :overlap s57x5)
        (s57x5 :overlap s57x9)
        (document-creation-time :before s58d)
        (s58d :overlap s58x)
        (s58x :after s58x2)
        (s58x2 :before s58x5)
        (s58x :overlap s58x3)
        (s59d :overlap s59x)
        (s59d2 :overlap s59x2)
        (s59d2 :before s59d)
        (s59x2 :overlap s59x3)
        (s59x3 :overlap s59x8)
        (s59x8 :overlap s59x9)
        (document-creation-time :before s59x4)
        (document-creation-time :before s59d)
        (s59x4 :overlap s59x11)
        (document-creation-time :before s60x)
        (s60x :overlap s60x2))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x10)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x2)
        (root :modal author)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6h)
        (author :full-affirmative s6x)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6i3)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x8)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x15)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9x3)
        (root :modal author)
        (author :full-negative s10x)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11i3)
        (author :full-affirmative s11x10)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x2)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12i4)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x4)
        (root :modal author)
        (s13x3 :full-affirmative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x3)
        (s13x3 :full-negative s13x8)
        (s13x3 :full-negative s13x9)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x3)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x5)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x10)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x9)
        (root :modal author)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x3)
        (root :modal author)
        (author :full-affirmative s19i6)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x17)
        (author :full-affirmative s20x14)
        (author :full-affirmative s20x3)
        (author :neutral-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x7)
        (author :full-affirmative s21x15)
        (author :full-affirmative s21x6)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x8)
        (author :full-affirmative s21x9)
        (s21x9 :full-affirmative s21x4)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x19)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x2)
        (s21x2 :full-affirmative s21x7)
        (s21x7 :unspecified s21x8)
        (s21x2 :full-affirmative s21x7)
        (s21x7 :unspecified s21x10)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x14)
        (author :full-affirmative s22x12)
        (author :neutral-affirmative s22x11)
        (author :neutral-affirmative s22x8)
        (author :full-affirmative s22x7)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (s22x2 :full-affirmative s22x)
        (s22x :unspecified s22x11)
        (author :neutral-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (author :full-affirmative s23x4)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (root :modal author)
        (author :full-affirmative s25x6)
        (author :neutral-affirmative s25x2)
        (author :neutral-affirmative s25x3)
        (author :full-affirmative s25x10)
        (author :neutral-affirmative s25x4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x8)
        (root :modal author)
        (author :full-affirmative s26x4)
        (author :full-affirmative s26x7)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x12)
        (root :modal author)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27x7)
        (root :modal author)
        (author :full-affirmative s28x8)
        (author :full-affirmative s28x)
        (author :full-affirmative s28x17)
        (author :neutral-affirmative s28x12)
        (author :full-affirmative s28x20)
        (author :full-affirmative s28x18)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x9)
        (author :full-affirmative s28x2)
        (author :neutral-affirmative s28x16)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (root :modal author)
        (author :neutral-affirmative s29x4)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (s30i2 :full-affirmative s30x5)
        (author :full-affirmative s30x12)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x19)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x17)
        (author :full-affirmative s30i2)
        (s30i2 :full-affirmative s30x6)
        (author :full-affirmative s30x32)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x4)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x22)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x28)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x25)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x24)
        (author :full-affirmative s30i2)
        (s30i2 :full-affirmative s30x23)
        (author :full-affirmative s30x20)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x)
        (author :full-affirmative s30i2)
        (root :modal author)
        (s31p :full-affirmative s31x4)
        (author :full-negative s31x3)
        (author :full-negative s31p)
        (author :full-affirmative s31x)
        (author :full-affirmative s31p)
        (root :modal author)
        (s32x6 :full-affirmative s32x4)
        (author :full-affirmative s32x13)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x12)
        (author :full-affirmative s32x6)
        (s32x6 :full-affirmative s32x11)
        (author :full-affirmative s32x10)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x6)
        (s32x6 :full-affirmative s32x16)
        (author :full-affirmative s32x15)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x6)
        (root :modal author)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x2)
        (s33x2 :full-affirmative s33x6)
        (author :full-affirmative s33x8)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x3)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x21)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x23)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x28)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x30)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x14)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x34)
        (author :full-affirmative s33x2)
        (author :neutral-negative s33x36)
        (author :neutral-negative s33x2)
        (author :full-affirmative s33x15)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x)
        (author :full-affirmative s33x2)
        (root :modal author)
        (author :neutral-affirmative s34x8)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x5)
        (author :full-affirmative s34x4)
        (author :full-affirmative s34x2)
        (author :full-affirmative s34x8)
        (root :modal author)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x7)
        (author :full-affirmative s36x9)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x6)
        (author :full-affirmative s38x12)
        (author :full-affirmative s38x)
        (author :full-affirmative s38x7)
        (author :full-affirmative s38x8)
        (root :modal author)
        (author :full-affirmative s39x7)
        (author :full-affirmative s39x6)
        (author :full-affirmative s39x)
        (author :full-affirmative s39x2)
        (author :full-affirmative s39x4)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39s)
        (s39s :full-affirmative s39x)
        (s39x :unspecified s39x6)
        (author :full-affirmative s39s)
        (author :full-affirmative s39s)
        (s39s :full-affirmative s39x3)
        (s39x3 :unspecified s39x4)
        (author :full-affirmative s39s)
        (root :modal author)
        (author :full-affirmative s40h)
        (author :full-affirmative s40i3)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x)
        (root :modal author)
        (s41i3 :full-affirmative s41x5)
        (author :full-affirmative s41x11)
        (author :full-affirmative s41x9)
        (author :full-affirmative s41x2)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x2)
        (author :full-affirmative s42x)
        (s42p :full-affirmative s42x2)
        (author :full-affirmative s42p)
        (root :modal author)
        (author :neutral-affirmative s43x4)
        (author :neutral-affirmative s43x6)
        (s43x6 :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (author :full-affirmative s43x6)
        (author :full-affirmative s43i2)
        (root :modal author)
        (s44i2 :full-affirmative s44x2)
        (author :full-affirmative s44x5)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2)
        (root :modal author)
        (author :full-affirmative s45x15)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x)
        (author :full-affirmative s45x5)
        (s45x5 :full-affirmative s45x12)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x9)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x5)
        (author :neutral-affirmative s45x26)
        (author :neutral-affirmative s45x5)
        (s45x5 :neutral-affirmative s45x23)
        (author :neutral-affirmative s45x22)
        (author :neutral-affirmative s45x5)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x3)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x28)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x4)
        (author :full-affirmative s45x5)
        (root :modal author)
        (author :full-affirmative s46x6)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x9)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x11)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x2)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x15)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x3)
        (author :full-affirmative s46s)
        (s46s :full-affirmative s46x23)
        (author :full-affirmative s46x21)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x4)
        (author :full-affirmative s46s)
        (author :full-affirmative s46i6)
        (author :full-affirmative s46i3)
        (author :full-affirmative s46i2)
        (root :modal author)
        (author :full-affirmative s47x9)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x8)
        (author :full-affirmative s47s)
        (author :full-negative s47x6)
        (author :full-negative s47s)
        (author :neutral-affirmative s47x5)
        (author :neutral-affirmative s47s)
        (author :neutral-affirmative s47x4)
        (author :neutral-affirmative s47s)
        (author :full-affirmative s47x)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x303)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x302)
        (author :full-affirmative s47s)
        (author :full-negative s47x300)
        (author :full-negative s47s)
        (s47s :full-affirmative s47x14)
        (author :full-affirmative s47x11)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47s)
        (author :full-negative s47x18)
        (author :full-negative s47s)
        (s47s :full-negative s47i2)
        (s47s :full-affirmative s47x15)
        (author :full-affirmative s47x3)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x22)
        (author :full-affirmative s47i3)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x)
        (author :full-affirmative s48x11)
        (author :full-affirmative s48x2)
        (author :full-affirmative s48x3)
        (root :modal author)
        (author :full-affirmative s49i3)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x)
        (author :full-affirmative s49i6)
        (author :full-affirmative s49x2)
        (author :full-affirmative s49h4)
        (author :full-affirmative s49x3)
        (author :full-negative s49x16)
        (author :full-affirmative s49x24)
        (author :full-affirmative s49x33)
        (author :full-affirmative s49x32)
        (author :full-affirmative s49x37)
        (root :modal author)
        (author :full-affirmative s50x6)
        (author :full-affirmative s50x17)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50x12)
        (author :full-affirmative s50x)
        (author :full-affirmative s50x23)
        (author :full-affirmative s50x24)
        (author :full-affirmative s50x21)
        (author :full-affirmative s50x22)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51x9)
        (author :full-affirmative s51x7)
        (author :full-affirmative s51x)
        (root :modal author)
        (author :full-affirmative s52x7)
        (author :full-affirmative s52x)
        (root :modal author)
        (s53i2 :full-affirmative s53x2)
        (author :full-affirmative s53x5)
        (author :full-affirmative s53i2)
        (s53i2 :full-affirmative s53x4)
        (author :full-affirmative s53x8)
        (author :full-affirmative s53i2)
        (s53i2 :full-affirmative s53x7)
        (author :full-affirmative s53x)
        (author :full-affirmative s53i2)
        (root :modal author)
        (author :full-affirmative s54x5)
        (author :full-affirmative s54x4)
        (author :full-affirmative s54x)
        (author :full-affirmative s54x8)
        (author :full-affirmative s54x9)
        (author :full-affirmative s54x7)
        (root :modal author)
        (author :full-affirmative s55x3)
        (author :full-affirmative s55x)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55h)
        (author :full-affirmative s55h2)
        (root :modal author)
        (s56i2 :full-affirmative s56x9)
        (author :full-affirmative s56x5)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x3)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x11)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x4)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x14)
        (root :modal author)
        (s57x2 :full-affirmative s57x9)
        (author :full-affirmative s57x5)
        (author :full-affirmative s57x2)
        (author :full-affirmative s57x4)
        (author :full-affirmative s57x2)
        (author :full-affirmative s57x)
        (author :full-affirmative s57x2)
        (root :modal author)
        (s58i2 :full-affirmative s58x5)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58i2)
        (author :full-affirmative s58x3)
        (author :full-affirmative s58i2)
        (author :full-affirmative s58x)
        (author :full-affirmative s58i2)
        (root :modal author)
        (s59x7 :full-affirmative s59x2)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x9)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x8)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x3)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x11)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x4)
        (author :full-affirmative s59x7)
        (root :modal author)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60x)
        (author :full-affirmative s60x2))
    :coref ((s1x2 :same-entity s2x3)
        (s2x :same-event s3x)
        (s1i2 :same-entity s3i3)
        (s2x3 :same-entity s3s)
        (s3x3 :same-entity s4x11)
        (s3x :same-event s4x10)
        (s4x10 :same-event s5x4)
        (s4x10 :same-event s5x7)
        (s5x4 :same-event s6x)
        (s5x4 :same-event s6x7)
        (s6x7 :same-event s7x5)
        (s6x3 :same-event s7x3)
        (s7x3 :same-event s8x5)
        (s6x7 :same-event s8x4)
        (s3i3 :same-entity s10i2)
        (s3x :same-event s10x3)
        (s8x3 :same-entity s11x3)
        (s11i2 :same-entity s12p)
        (s11i2 :same-entity s13p)
        (s13p2 :same-entity s14i2)
        (s14i2 :same-entity s15i2)
        (s15i2 :same-entity s16i2)
        (s12c4 :same-entity s18c)
        (s12x11 :subset-of s19x6)
        (s19i7 :same-entity s20x16)
        (s20x16 :same-entity s21i2)
        (s21i2 :same-entity s22p)
        (s5x7 :same-event s22x14)
        (s21i2 :same-entity s22x13)
        (s22c :same-entity s23c5)
        (s17x2 :subset-of s24x3)
        (s12x11 :subset-of s24x7)
        (s22x14 :same-event s24x5)
        (s24x7 :same-entity s25x5)
        (s24x4 :same-entity s25i2)
        (s4x11 :same-entity s25s)
        (s3x :same-event s25x10)
        (s25x6 :same-event s25x10)
        (s24c :same-entity s25c)
        (s3x :same-event s26x7)
        (s26x7 :same-event s27x7)
        (s25i2 :same-entity s27x5)
        (s27x6 :same-event s28x8)
        (s27x5 :same-entity s28x7)
        (s27x7 :same-event s28x13)
        (s25s :same-entity s28x11)
        (s28x7 :same-entity s30x27)
        (s28x7 :same-entity s30i3)
        (s30x :same-event s32i2)
        (s26x4 :same-event s33x8)
        (s25x9 :same-event s33x11)
        (s26x2 :same-entity s33x9)
        (s20c :same-entity s33c4)
        (s3s :same-event s36x10)
        (s33c4 :same-entity s36c)
        (s30x32 :same-event s37x7)
        (s36x10 :same-event s37x5)
        (s37x3 :same-entity s38x5)
        (s37x2 :same-entity s38x9)
        (s28x11 :same-entity s39x8)
        (s39s :same-entity s39x5)
        (s33x11 :same-event s40x4)
        (s3x :same-event s41x3)
        (s33x27 :same-entity s41x10)
        (s33x28 :same-event s41x11)
        (s3x :same-event s44x6)
        (s44x6 :same-event s45x15)
        (s45x2 :same-event s45x18)
        (s44x6 :same-event s45i2)
        (s7x3 :same-event s46x23)
        (s46s2 :same-entity s47s)
        (s46x9 :same-event s47x20)
        (s46x24 :same-event s47x21)
        (s36c :same-entity s48c)
        (s47s :same-entity s48s)
        (s46g :same-event s48g)
        (s48s :same-entity s49s)
        (s47x21 :same-event s49x8)
        (s37x5 :same-event s49x13)
        (s10i2 :same-entity s49i4)
        (s47x22 :same-event s49x37)
        (s49x9 :same-event s50x3)
        (s49x8 :same-event s50x3)
        (s50x3 :same-event s52x12)
        (s1i2 :same-entity s53i2)
        (s52x12 :same-event s53i3)
        (s53i2 :same-entity s54i2)
        (s54i2 :same-entity s55i2)
        (s55i2 :same-entity s56i2)
        (s49x37 :same-event s56x14)
        (s54x2 :same-entity s57x2)
        (s56i2 :same-entity s58i2)
        (s20c :same-entity s58c)))

### Differences between run 1 and the gold

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: name :op2 "曼彻斯特"; name :op3 "竞技场"
  you have, the gold does not: name :op1 "曼彻斯特"; name :op2 "竞技场"; sports-facility :mod country; country; country :name name; name
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: date-entity :timezone 时间; 时间; 时间 :mod 当地; 当地
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 临近-01 :ARG0 show; show; show :name name; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person; date-entity :day 当晚
  you have, the gold does not: 爆炸-01 :temporal 当晚; 临近-01 :ARG0 event; event; event :name name; event :possessor individual-person
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 观众 :place 现场; 事发-01 :ARG0 implicit-argument; implicit-argument; 聚集-01 :aspect state; 购买-01 :aspect activity
  you have, the gold does not: 观众 :mod 现场; 购买-01 :ARG0 人士; 购买-01 :aspect process; 聚集-01 :aspect performance
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 宣布-01 :ARG1 事件; 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 认定-02 :ARG2 攻击-01; 攻击-01; 攻击-01 :manner 自杀-01; 攻击-01 :aspect performance
  you have, the gold does not: 宣布-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 恐怖; 袭击-01 :aspect performance; identity-91 :aspect state; 认定-02 :ARG2 袭击-01; 袭击-01; 袭击-01 :manner 自杀-01; 袭击-01 :aspect performance
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91 :ARG2 惨重-01; 惨重-01; have-degree-91 :aspect state; have-degree-91 :range 以来; ordinal-entity :range 以来 ... (1 more)
  you have, the gold does not: have-degree-91 :ARG1 袭击-01; have-degree-91 :ARG2 惨重; 惨重; 袭击-01 :range 以来; thing; thing :refer-number singular; 袭击-01 :range 以来; 以来 :op1 策动-01
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 声称-01 :ARG1 and; and :op1 身亡-01; 身亡-01 :reason 爆炸-01; and :op2 受伤-01; 受伤-01; 受伤-01 :ARG0 人; 包括-01 :ARG0 人; 包括-01 :aspect state; 受伤-01 :aspect performance
  you have, the gold does not: and :op1 声称-01; 声称-01 :ARG1 身亡-01; 身亡-01 :place 爆炸-01; 爆炸-01 :aspect performance; and :op2 伤-01; 伤-01; 伤-01 :ARG1 人; 包括-01 :ARG1 人; 伤-01 :aspect performance
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: 派遣-01 :ARG2 赶往-01; 赶往-01 :ARG0 s9x4; s9x4; 护送-01 :ARG0 救护车; 护送-01 :ARG2 到-01; 到-01; 到-01 :ARG0 人; 到-01 :ARG1 医院; 医院 :place 当地; 到-01 :aspect performance; 救治-01 :ARG0 救护车; 轻伤-01 :aspect state; 现场; 救治-01 :aspect endeavor ... (5 more)
  you have, the gold does not: 派遣-01 :purpose 赶往-01; 赶往-01 :ARG0 救护车; 护送-01 :ARG0 organization; 护送-01 :goal 医院; 医院 :mod 当地; 救治-01 :ARG0 organization; 轻伤-01 :aspect performance; 救治-01 :aspect performance; and :op4 exist-91; exist-91; exist-91 :ARG1 者; exist-91 :ARG2 人; exist-91 :aspect state
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: 受伤-01 :ARG0 individual-person
  you have, the gold does not: 受伤-01 :ARG1 individual-person; identity-91 :aspect state
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 认定-02 :ARG1 者; 者; 袭击-01 :ARG0 者; 认定-02 :ARG2 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 移民; 移民 :mod 裔; 裔; 裔 :mod world-region; world-region; world-region :name name; name :op1 "中东"; identity-91 :mod 籍 ... (6 more)
  you have, the gold does not: and; and :op1 认定-02; 认定-02 :ARG1 individual-person; 袭击-01 :ARG0 individual-person; 认定-02 :ARG2 移民; 移民 :place country; 移民 :mod 中东; 中东; 移民 :aspect state; and :op2 引起-01; 注意-01 :aspect performance
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: 出生-01 :ARG0 person; person :refer-number singular; 出生-01 :place 家庭; 家庭; 家庭 :mod 穆斯林; 穆斯林; 家庭 :mod country; country; country :name name; name :op1 "利比亚"; 家庭 :quant 1; 家庭 :unit 个; 个; 家庭 :place 南部 ... (19 more)
  you have, the gold does not: 出生-01 :ARG0 s12h; 出生-01 :place 南部; 南部 :mod city; 长大-01 :ARG0 s12h; 住-01 :ARG0 s12h; 住-01 :place city-district; 住-01 :aspect state; and :op4 去-01; 弟兄 :possessor s12h; 去-01 :purpose 礼拜-00; 去-01 :frequency 常; 常; 父亲 :mod 保安; 父亲 :possessor person ... (2 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91 :ARG2 and; and :op1 否认-01; 礼拜-00 :place 寺; 寺; 说法 :quant 1; and :op2 表示-01; and; and :op1 知道-01; 知道-01; 知道-01 :ARG0 person; 知道-01 :ARG1 umr-unknown; identity-91 :ARG1 umr-unknown; identity-91 :ARG2 person; 知道-01 :quote 表示-01 ... (2 more)
  you have, the gold does not: but-91 :ARG1 否认-01; 者 :place religious-organization; religious-organization; but-91 :ARG2 表示-01; and :op1 知道-02; 知道-02; 知道-02 :ARG0 person; 知道-02 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 umr-unknown; 知道-02 :polarity -; 知道-02 :quote 表示-01; 知道-02 :aspect state
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: 变成-01 :ARG0 individual-person; 激进 :aspect state
  you have, the gold does not: 变成-01 :ARG1 individual-person
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00 :ARG0 清真寺; 清真寺; 布告-00 :mod 曾; 曾; 布告-00 :topic and; 生命; consecutive :op2 震惊-01; consecutive :op3 继续-01; 继续-01 :ARG0 individual-person; 仇恨; 布告-00; 布告-00 :aspect performance ... (1 more)
  you have, the gold does not: and :op1 布告-00; 布告-00 :ARG0 religious-organization; religious-organization; 布告-00 :ARG1 and; and; 支持-01 :aspect state; and :op2 震惊-01; 负责-01 :aspect performance; and :op3 继续-01; 继续-01 :aspect process
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: and; and :op1 就读-01; 就读-01 :ARG1 school; school; school :name name; and :op2 学习-01; 工商; 学习-01 :temporal date-entity; and :op3 开除-01; 开除-01 :ARG0 school
  you have, the gold does not: consecutive; consecutive :op1 就读-01; 就读-01 :ARG1 university; university; university :name name; 就读-01 :aspect performance; consecutive :op2 学习-01; 学习-01 :aspect performance; consecutive :op3 开除-01; 后 :op1 学习-01; 开除-01 :aspect performance
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  the gold has, you do not: 下台-01 :ARG0 individual-person
  you have, the gold does not: 父母 :refer-number plural; 下台-01 :ARG1 individual-person
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 成为-01 :ARG0 住处; 成为-01 :ARG1 重点; 调查-01 :topic 重点; 调查-01 :aspect activity; and :op2 consecutive; consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察; 武装; 破-02 :ARG1 门; 破-02 :instrument 炸药; 破-02 :aspect performance; consecutive :op2 进入-01
  you have, the gold does not: 成为-01 :ARG1 住处; 成为-01 :ARG2 重点; 重点 :topic 调查-01; 调查-01 :aspect performance; and :op2 利用-01; 利用-01; 利用-01 :ARG0 警察; 利用-01 :ARG1 炸药; 遥控-01 :aspect state; 利用-01 :purpose 进入-01; 进入-01 :manner 破-01; 破-01; 破-01 :ARG1 门; 破-01 :aspect performance ... (1 more)
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: and :op1 被捕-01; 被捕-01; 被捕-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; identity-91 :aspect state; 被捕-01 :place 南部; city :part 南部; 被捕-01 :aspect performance ... (2 more)
  you have, the gold does not: and :op1 逮捕-01; 逮捕-01; 逮捕-01 :ARG1 individual-person; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 哥哥; 逮捕-01 :place 南部; 南部 :mod city; 逮捕-01 :aspect performance; 关联-01 :ARG1 individual-person; 关联-01 :ARG2 案; 案; 案 :mod 袭击-01 ... (2 more)
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: 展开-01 :ARG1 行动-01; 行动-01; 行动-01 :ARG0 警方; 行动-01 :aspect activity; 地点 :place 南部; 南部; city :part 南部; city; city :name name; name :op1 "曼彻斯特"; name; 者 :part 网络; 支援-01 :aspect habitual
  you have, the gold does not: 展开-01 :ARG1 行动; 行动; 网络 :possessor 者; 支援-01 :aspect process
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place 社区; 报-01 :ARG1 称-02; 称-02; 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG0 人员; 警告-01 :ARG1 人; 人; 人 :refer-number plural; 人 :place country; 称-02 :ARG2 发表-01 ... (2 more)
  you have, the gold does not: and; and :op1 报-01; 人员 :mod 社区; 报-01 :ARG1 警告-01; 警告-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 警告-01 :ARG1 person; person; person :place country; 警告-01 :quote 报-01; and :op2 发表-01; 言论 :topic 声援-01 ... (1 more)
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :mod 主义; 主义; 主义 :mod 恐怖; 恐怖; 浮现-01 :ARG0 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 声称-01; 声称-01 :ARG2 回-01 ... (8 more)
  you have, the gold does not: umr-choice :op2 成员; 网络 :mod 恐怖主义; 恐怖主义; 浮现-01 :ARG1 声称-01; 声称-01 :ARG0 情报; 声称-01 :ARG1 回到-01; 回到-01; 回到-01 :ARG0 person; 回到-01 :ARG1 country; 回到-01 :temporal 最近; 回到-01 :aspect performance; 试图-01 :aspect process
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 部长; 回来-01 :ARG1 country; and :op2 联系-02; 联系-02; 联系-02 :ARG1 country; 联系-02 :aspect state; 证实-01 :ARG1 联系-02; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; 联系-02 :quote 告诉-01
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 部长; 回来-01 :ARG0 individual-person; 回来-01 :source country; and :op2 有-03; 有-03; 有-03 :ARG1 individual-person; 有-03 :ARG2 联系; 联系; 证实-01 :ARG1 联系; 证实-01 :mod 已; 已 ... (3 more)
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: 逮捕-01 :ARG1 父亲; have-rel-role-91 :ARG3 父亲; have-rel-role-91; have-rel-role-91 :ARG2 者; 者; 袭击-01 :ARG0 者; 逮捕-01 :ARG1 弟弟; have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 者
  you have, the gold does not: 逮捕-01 :ARG1 person; person; have-rel-role-92 :ARG1 person; have-rel-role-92; have-rel-role-92 :ARG2 person; person; 袭击-01 :ARG0 person; have-rel-role-92 :ARG3 父亲; 逮捕-01 :ARG1 person; person; have-rel-role-92 :ARG1 person; have-rel-role-92; have-rel-role-92 :ARG2 person; have-rel-role-92 :ARG3 弟弟
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 怀疑-01 :ARG1 and; and :op1 策划-01; 袭击-01 :aspect performance; 策划-01 :aspect performance; 接触-01 :aspect performance; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 案 :place sports-facility; 计划-01 :aspect performance; 怀疑-01 :aspect state
  you have, the gold does not: and :op1 怀疑-01; 怀疑-01 :ARG0 弟弟; 怀疑-01 :ARG1 策划-01; 袭击-01 :aspect process; 策划-01 :aspect process; 怀疑-01 :aspect performance; 接触-01 :aspect habitual; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸-01; 爆炸-01 :place sports-facility
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 图片 :mod 残片; 残片 :part 装置; 爆炸-01 :ARG0 装置; 爆炸-01; 爆炸-01 :aspect process; 简易; 显示-01 :ARG1 藏-01; 藏-01 :place 中; 中; 中 :op1 容器; 藏-01 :ARG1 容器; 藏-01 :aspect performance; or :op1 中; 中 ... (9 more)
  you have, the gold does not: 图片 :topic 残片; 残片 :mod 装置; 装置 :mod 爆炸; 显示-01 :ARG1 and; and; and :op1 藏-01; 藏-01 :place 容器; 容器 :mod 金属; and :op2 藏-01; 藏-01 :ARG1 炸弹; or :op1 夹克衫; or :op2 背包; 藏-01 :aspect state
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; have-location-91 :ARG1 周围; have-location-91 :temporal 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument
  you have, the gold does not: have-place-91; have-place-91 :ARG1 者; have-place-91 :ARG2 周围; have-place-91 :temporal 事发-01; have-place-91 :mod 就; 就; have-place-91 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: 掀翻-00 :ARG0 冲击力; 冲击力 :mod 爆炸; 爆炸; 掀翻-00 :ARG1 身躯; 身躯; 身躯 :part 者; 穿透-00 :ARG0 身躯; 进入-01 :medium 大门; 进入-01 :ARG1 竞技场; 竞技场; 进入-01 :aspect process; 暗示-01 :ARG0 and; 暗示-01 :ARG1 and; and ... (12 more)
  you have, the gold does not: 掀翻-00 :ARG1 者; 掀翻-00 :cause 冲击力; 冲击力 :mod 爆炸-01; 穿透-00 :ARG0 者; 进入-01 :ARG1 大门; 进入-01 :ARG1 sports-facility; sports-facility; sports-facility :name name; name; name :op1 "竞技场"; 进入-01 :aspect performance; and :op3 暗示-01; 暗示-01 :ARG1 藏-01; 装置 :mod 爆炸 ... (5 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 小型; 疑似-01 :ARG0 装置; 疑似-01; 疑似-01 :ARG1 引爆器; 手动; 疑似-01 :aspect state
  you have, the gold does not: identity-91 :ARG1 装置; identity-91; identity-91 :ARG2 引爆器; identity-91 :aspect state; 发现-01 :mod 也; 也
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 大臣; 大臣 :mod 内政; 内政; 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 愤怒-01 :quote 表示-01; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 新闻; 泄露-01 :ARG1 and; and ... (73 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 大臣; and :op2 泄露-01; 泄露-01 :ARG1 信息; 信息 :topic 名字; 名字 :possessor person; person; person :refer-person 3rd; person :refer-number singular; 泄露-01 :place 媒体; and :op3 妨碍-01; 妨碍-01 :ARG1 调查-01; 调查-01 :aspect performance ... (9 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 要求-02 :ARG1 方; 方; 方 :mod country; country; country :name name; name; name :op1 "美"; 继续-01 :ARG0 方; 泄露-01 :ARG0 方; 泄露-01 :aspect process; 继续-01 :aspect activity
  you have, the gold does not: 要求-02 :ARG1 美方; 美方; 泄露-01 :aspect performance; 继续-01 :aspect state
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: and :op1 认为-02; 认为-02; 认为-02 :ARG1 行为; 行为; 行为 :mod 背叛-01; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构; 情报; 背叛-01 :quote s32i2; s32i2; 行为 :mod 这种; 认为-02 :ARG2 不利-01; 不利-01 ... (31 more)
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 背叛-01; 官员 :mod 机构; 背叛-01 :mod 这种; have-mod-91 :ARG2 不利; 不利; 不利 :degree intensifier; have-mod-91 :aspect state; 认为-01 :aspect state; 表明-01 :ARG1 扩大-01; 漏洞 :possessor and ... (15 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02 :ARG0 报道-01; 警察 :place country; 愤怒-01 :quote 报道-01; 表示-01 :temporal 后; 展示-01 :ARG0 报纸; 报纸 :place country; 照片 :topic 爆炸案; 爆炸案; 爆炸案 :place city; city; city :name name; name :op1 "曼彻斯特"; 照片 :mod 现场; 展示-01 :quote 报道-01 ... (50 more)
  you have, the gold does not: 报道-01 :ARG1 称-02; 愤怒-01 :temporal 后; 展示-01 :ARG0 and; 照片 :topic 现场; 现场 :mod 爆炸-01; 爆炸-01; 爆炸-01 :aspect performance; 展示-01 :place 报纸; 报纸 :mod country; 警察 :mod 反恐; 摧毁-01 :ARG0 泄露-01; 泄露-01; 泄露-01 :aspect performance; and :op1 行动 ... (20 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 可疑-01 :ARG0 物品; 可疑-01; 可疑-01 :aspect state; 物品 :place park; name :op1 "座堂"; name :op2 "花园"; date-entity :day 第二天; consecutive :op2 出动-01; 控制-01 :ARG0 小组; 控制-01; 控制-01 :ARG1 爆炸-01; 爆炸-01 ... (2 more)
  you have, the gold does not: and; and :op1 发现-01; 物品 :mod 可疑; 发现-01 :place park; name :op1 "座"; name :op2 "堂"; name :op3 "花园"; 发现-01 :temporal 第二天; and :op2 出动-01; 小组 :mod 控制; 控制; 控制 :mod 爆炸
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 遗留-01 :ARG2 现场
  you have, the gold does not: 遗留-01 :ARG1 衣物; 遗留-01 :place 现场
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 居民 :place city; 出租车; 免费; 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会; 滞留-01 :aspect state
  you have, the gold does not: 居民 :mod city; 滞留-01 :ARG1 民众; 滞留-01 :place 演唱会; 滞留-01 :aspect performance
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 孩子 :quant 许多
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: 酒店 :place 附近; 走失-00 :ARG0 儿童; 走失-00; 走失-00 :aspect state; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 带到-01 :ARG2 酒店; 带到-01 :purpose 认领-00; 认领-00; 认领-00 :ARG0 父母; 认领-00 :ARG1 小孩; 认领-00 :aspect performance
  you have, the gold does not: 酒店 :mod 附近; 走失-01 :ARG1 儿童; 走失-01; 走失-01 :aspect performance; 带到-01 :goal 酒店; 酒店; 带到-01 :purpose 认领-01; 认领-01; 认领-01 :ARG0 父母; 认领-01 :ARG1 小孩; 认领-01 :aspect performance
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name; 地处-01 :ARG0 station; 地处-01; 地处-01 :ARG1 下方; 下方 ... (11 more)
  you have, the gold does not: and; and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 暂停-01 :ARG2 station; name :op2 "维多利亚站"; 暂停-01 :mod 部分; 暂停-01 :aspect performance; and :op2 疏散-01; and :op3 继续-01; 关闭-01 :ARG1 station; 关闭-01 :temporal 第二天; 第二天; 关闭-01 :aspect performance
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01; 称-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 首相; 称-01 :ARG1 事件; 称-01 :ARG2 袭击-01; 袭击-01 :quote 称-01; 称-01 :aspect state; consecutive :op2 主持-01; 委员会 :topic 情况; 情况 ... (4 more)
  you have, the gold does not: and; and :op1 称-02; 称-02; 称-02 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 首相; 称-02 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; identity-91 :quote 称-02; identity-91 :aspect state; 称-02 :aspect performance ... (3 more)
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01; 称-01 :ARG0 individual-person; 称-01 :ARG1 事件; 称-01 :ARG2 行为; 邪恶; 行为 :quote 称-01; 称-01 :aspect state; consecutive :op2 致敬-01; 当地; 企业 :mod 当地; 帮助-01 :ARG0 and; 帮助-01 :aspect performance
  you have, the gold does not: and :op1 称-02; 称-02; 称-02 :ARG0 individual-person; 称-02 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 行为; identity-91 :quote 称-02; identity-91 :aspect state; 称-02 :aspect performance; and :op2 致敬-01; and; 帮助-01 :ARG1 居民
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 守夜; 举行-01 :aspect performance; 第二天 :temporal 晚上; 晚上; 举行-01 :quote 宣布-01
  you have, the gold does not: 举行-01 :ARG0 person; 举行-01 :aspect process
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 各大; 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state; 暂停-01 :quote 宣布-01
  you have, the gold does not: 暂停-01 :ARG1 活动; 活动 :mod 竞选; 活动 :mod 大选; 大选 :mod country; 大选 :temporal date-entity; 暂停-01 :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG3 女王; 同情-01 :manner 深切; 深切 :degree intensifier; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 人; 人 :refer-number plural; 影响-01 :ARG1 人; 影响-01 :ARG0 事件; 可怕; 事件 :mod 这起; 这起 ... (1 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 女王; have-degree-91 :ARG1 同情-01; have-degree-91; have-degree-91 :ARG2 深切; have-degree-91 :ARG3 最; 最; 表达-01 :ARG2 person; person; person :refer-number plural; 影响-01 :ARG1 person; 影响-01 :ARG2 事件
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 专栏 :topic 政治; 发表-01 :ARG1 推特; 推特; 事发-01 :ARG0 implicit-argument; implicit-argument; 解决-01 :ARG0 方案; 解决-01; 解决-01 :aspect process; 解决-01 :quote 发表-01; 最终; 寻找-01 :aspect activity; 寻找-01 :quote 发表-01; 需要-01 :quote 发表-01; 称-02 :quote 发表-01 ... (34 more)
  you have, the gold does not: 作家 :mod 政治; 发表-01 :ARG1 cultural-artifact; cultural-artifact; cultural-artifact :name name; name :op1 "推特"; 寻找-01 :ARG0 作家; 方案 :mod 解决; 寻找-01 :aspect process; and :op3 认为-01; 认为-01; 认为-01 :ARG0 person; person; person :quant 部分; person :refer-number plural ... (23 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: and :op1 举办-01; 前 :op1 开赛-01; 开赛-01; 开赛-01 :ARG0 game; game; game :name name; name :op1 "欧霸杯"; name :op2 "决赛"; game :temporal date-entity; game :place country; name; implicit-predicate :ARG1 game; implicit-predicate; implicit-predicate :ARG0 and ... (74 more)
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG1 决赛; 决赛; 决赛 :temporal date-entity; 决赛 :mod 欧霸杯; 欧霸杯; 决赛 :place country; 开始-01 :aspect process; and :op2 举办-01; 前 :op1 开始-01; and :op3 加强-01; 措施 :mod 安全; 措施 :mod 防护 ... (11 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 声明-01 :ARG0 sports-organization; sports-organization; sports-organization :name name; 举办-01 :ARG0 sports-organization; 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 庆祝-01; 庆祝-01 :aspect process; 游行-01 :aspect process; 举办-01 :aspect performance; have-condition-91 :ARG2 顺利-01; 顺利-01; 顺利-01 :ARG0 夺冠-01 ... (58 more)
  you have, the gold does not: 声明-01 :ARG0 organization; organization; organization :name name; 举办-01 :ARG0 organization; 仪式 :mod 游行; 仪式 :mod 庆祝; 举办-01 :aspect process; have-condition-91 :ARG2 夺冠-01; 夺冠-01 :ARG0 organization; 夺冠-01 :manner 顺利; 顺利; 夺冠-01 :aspect process; and :op2 决定-01; 决定-01 ... (20 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: 献给-01 :ARG0 球会; 球会; 夺冠-01 :place game; game; game :name name; name :op1 "欧霸杯"; 捐出-01 :ARG0 and; and; and :op1 sports-organization; name; name :op1 "同城"; name :op2 "劲旅"; name :op3 "曼彻斯特城"; name :op4 "足球" ... (31 more)
  you have, the gold does not: 献给-01 :ARG0 sports-organization; 夺冠-01 :place 欧霸杯; 欧霸杯; 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; 捐出-01 :purpose 基金; 基金 :mod 救助; 捐出-01 :manner 连手; 连手; 成为-01 :ARG1 关键字; 衍伸-01 :ARG1 关键字; 衍伸-01 :aspect performance ... (1 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; but-91; but-91 :ARG1 have-reason-91; 震惊-01 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 sports-organization; have-org-role-91 :ARG3 教练; 教练; 教练 :mod 总; 总; 震惊-01 :temporal 后; 后; 后 :op1 听闻-01 ... (77 more)
  you have, the gold does not: and :op1 have-reason-91; 震惊-01 :ARG1 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 sports-organization; have-org-role-92 :ARG3 总教练; 总教练; 震惊-01 :aspect performance; 参与-01 :ARG0 人; 人; 人 :refer-number plural; 人 :possessor individual-person; 演唱会 :possessor individual-person; and :op2 表态-01 ... (20 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and :op1 取消-01; 拿下-01 :ARG0 sports-organization; 拿下-01; 拿下-01 :ARG1 冠军; 冠军; 冠军 :mod 总; 总; 拿下-01 :place game; game; game :name name; name; name :op1 "英格兰"; name :op2 "超级"; name :op3 "联赛" ... (49 more)
  you have, the gold does not: and :op1 夺冠-01; 夺冠-01 :ARG0 sports-organization; 夺冠-01 :mod 甫; 夺冠-01 :temporal 前夕; 开赛-01 :ARG1 总决赛; 总决赛; 夺冠-01 :aspect performance; and :op2 取消-01; 取消-01 :ARG1 游街; 游街; 游街 :mod 夺冠; 游街 :mod 庆祝; 预定-01 :ARG1 游街; and :op3 投入-01 ... (11 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 队伍; 队伍; 队伍 :mod 决赛; 决赛; 队伍 :mod 另; 另; 队伍 :quant 1; 活动 :manner 直播-01; 直播-01; 直播-01 :aspect process; identity-91 :ARG1 sports-facility; identity-91 ... (9 more)
  you have, the gold does not: 活动 :mod 直播; 举办-01 :ARG0 sports-organization; 预定-01 :ARG1 举办-01; 预定-01; 预定-01 :aspect state; 因素 :mod 安全; 取消-01 :mod 也; 也
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 场地; 场地; 场地 :mod 决赛; 决赛; event :place 场地; event; event :name name; name; name :op1 "2017"; name :op2 "年"; name :op3 "欧洲"; name :op4 "冠军" ... (19 more)
  you have, the gold does not: 成为-01 :ARG2 足球比赛; 足球比赛; 足球比赛 :ord ordinal-entity; 封闭-01 :ARG1 足球比赛; 封闭-01 :reason and; and :op2 橄榄; 橄榄 :mod 球赛; 封闭-01 :polarity -
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 碎-01 :ARG0 心; 觉得-01 :ARG1 抱歉-01; 抱歉-01; 抱歉-01 :quote 写道-01; 抱歉-01 :aspect state; 觉得-01 :manner 打从心底; 打从心底; and :op3 不知-01; 不知-01; 不知-01 :ARG1 说-01; 说-01; 说-01 :ARG1 umr-unknown; umr-unknown; 说-01 :quote 写道-01 ... (16 more)
  you have, the gold does not: 碎-01 :ARG1 心; 碎-01 :mod 都; 觉得-01 :ARG0 individual-person; 觉得-01 :ARG1 抱歉; 抱歉; 觉得-01 :quote 写道-01; 写道-01 :medium cultural-artifact; name :op1 "推特上"; 写道-01 :temporal 后
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: 确定-01 :ARG1 公司; 唱片; 确定-01 :ARG2 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次 :part event; 场次 :place continent; continent; continent :name name; name :op1 "欧洲"; 演出-01 :aspect process; 确定-01 :aspect state; state :place country ... (2 more)
  you have, the gold does not: 确定-01 :ARG0 公司; 确定-01 :ARG1 取消-01; 取消-01 :ARG0 公司; 取消-01 :ARG1 演出; 演出; 演出 :mod 场次; 演出 :mod 欧洲; event :part 演出; 确定-01 :aspect performance; 家 :place country; 返回-01 :mod 先
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 拍到-01 :ARG2 individual-person; 私人; 搭乘-01 :temporal date-entity; date-entity; date-entity :timezone 下午; 下午; date-entity :day 翌日; and :op2 抵-02; 抵-02; 抵-02 :ARG0 individual-person; 抵-02 :ARG1 state; 抵-02 :aspect performance; and :op3 have-mod-91 ... (3 more)
  you have, the gold does not: and :op1 抵达-01; 抵达-01; 抵达-01 :ARG1 individual-person; 抵达-01 :goal state; 抵达-01 :temporal 翌日; 翌日 :mod 下午; 抵达-01 :instrument 飞机; 抵达-01 :aspect performance; and :op2 拍到-01; 拍到-01 :ARG1 and; and; and :op1 have-mod-91; and :op2 have-mod-91
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01 :ARG1 声明-01; 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and :op1 愿意-01; 愿意-01 :ARG1 支付-01; 丧葬; 丧葬 :mod 粉丝; 遇难-01 :ARG0 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01; 粉丝 :mod 所有; 支付-01 :aspect process; 支付-01 :quote 声明-01 ... (17 more)
  you have, the gold does not: 发表-01 :ARG1 声明; 声明; 愿意-01 :ARG1 声明; 愿意-01 :ARG1 and; and :op1 支付-01; 支付-01 :ARG0 individual-person; 支付-01 :ARG2 粉丝; 粉丝 :quant 所有; 遇难-01 :ARG1 粉丝; 遇难-01 :aspect performance; 支付-01 :aspect performance; 举办-01 :ARG0 individual-person; 追思-01 :aspect process; 发表-01 :temporal 后 ... (2 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 唱片; 宣布-01 :ARG1 照常-01; 照常-01; 照常-01 :ARG0 举行-01; 举行-01 :ARG1 and; and; and :op1 演唱会; 国家 :mod continent; name :op1 "欧洲"; 演唱会 :mod 部分; and :op2 巡回-01; 巡回-01; 巡回-01 :ARG1 continent ... (9 more)
  you have, the gold does not: 宣布-01 :ARG1 and; and :op1 举行-01; 举行-01 :ARG1 演唱会; 国家 :mod 欧洲; 国家 :quant 部分; 举行-01 :manner 照常; 照常; 举行-01 :aspect performance; and :op2 举行-01; 举行-01; 举行-01 :ARG1 巡回; 巡回; 举行-01 :place continent; 举行-01 :aspect performance
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 发生-01 :place 地; 发生-01 :ARG0 事故; 发生-01 :aspect performance; 发生-01 :quote 宣布-01; identity-91 :ARG1 地; identity-91; identity-91 :ARG2 city; city; city :name name; name :op1 "曼彻斯特"; city :mod country ... (17 more)
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 发生-01 :ARG1 地; 发生-01 :ARG1 事故; 重返-01 :purpose 举行-01; 举行-01 :ARG1 show; show; show :name name; name :op1 "One"; name :op2 "Love"; name :op3 "Manchester"; 举行-01 :aspect process
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: 公益; name :op2 "特拉福德"; name :op3 "板球场"; 举行-01 :aspect performance; 举行-01 :quote 宣布-01; 包括-01 :ARG0 艺人; 艺人; 演出-01 :ARG0 艺人; 演出-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :aspect performance ... (7 more)
  you have, the gold does not: 宣布-01 :ARG0 person; person; person :refer-number plural; name :op2 "特拉福德板"; name :op3 "球场"; 举行-01 :aspect process; 包括-01 :ARG0 演唱会; 演唱会; 包括-01 :aspect performance; 募得-01 :ARG0 person; monetary-quantity :quant 2500000; 超过-01 :mod 已; 已; 超过-01 :aspect performance
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: 领导人 :mod 国; 国; 国 :quant 多; 多; 政府 :mod 国; and :op10 country; and :op11 country; and :op12 country; and :op13 country; and :op14 country; and :op15 country; and :op16 country; and :op17 country; and :op18 country ... (8 more)
  you have, the gold does not: 领导人 :mod 多国; and :op10 and; and; and :op1 country; and :op2 country; and :op3 country; and :op4 country; and :op5 country; and :op6 country; and :op7 country; and :op8 country; and :op9 country; and :op10 and; and ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before date-entity(s1)); (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (演唱会(s1) :same-entity 演唱会(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (author :full-affirmative 购买-01(s4)); (体育场(s3) :same-entity 体育场(s4)); (事发-01(s4) :after 宣布-01(s5)); (宣布-01(s5) :overlap 认定-02(s5)); (认定-02(s5) :before 攻击-01(s5)); (攻击-01(s5) :overlap 自杀-01(s5)); (author :full-affirmative 自杀-01(s5)); (author :full-affirmative 攻击-01(s5)); (事发-01(s4) :same-event 攻击-01(s5)); (document-creation-time :after identity-91(s6)) ... (790 more)
  you have, the gold does not: (document-creation-time :before 举行-01(s1)); (举行-01(s1) :overlap 爆炸-01(s2)); (爆炸-01(s2) :overlap 爆炸-01(s3)); (author :full-affirmative 爆炸-01(s3)); (爆炸-01(s3) :overlap 事发-01(s4)); (爆炸-01(s2) :after 宣布-01(s5)); (事发-01(s4) :overlap 事件(s5)); (author :full-affirmative identity-91(s5)); (author :full-affirmative 袭击-01(s5)); (宣布-01(s5) :after 声称-01(s7)); (author :full-affirmative 爆炸-01(s7)); (author :full-affirmative 伤-01(s7)); (事件(s5) :same-event 爆炸-01(s7)); (author :full-affirmative exist-91(s9)); (author :full-affirmative 受伤-01(s10)); (声称-01(s7) :after 认定-02(s11)); (date-entity(s12) :before 出生-01(s12)); (author :full-affirmative but-91(s13)); (author :full-negative 知道-02(s13)); (date-entity(s15) :before 布告-00(s15)); (date-entity(s16) :before 就读-01(s16)); (author :full-affirmative 就读-01(s16)); (author :full-affirmative 开除-01(s16)); (author :neutral-affirmative 回到-01(s17)); (警察(s5) :same-entity 警察(s18)); (individual-person(s11) :same-entity individual-person(s19)); (前(s21) :before 警告-01(s21)); (认定-02(s11) :after 试图-01(s22)) ... (50 more)

### Differences between run 2 and the gold

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: name :op2 "曼彻斯特"; name :op3 "竞技场"
  you have, the gold does not: name :op1 "曼彻斯特"; name :op2 "竞技场"; sports-facility :place country; country; country :name name; name
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: date-entity :timezone 时间; 时间; 时间 :mod 当地; 当地; 死亡-01 :ARG1 人; 人; 人 :quant 23; 伤-01 :ARG1 人; 人; 人 :quant 119
  you have, the gold does not: 死亡-01 :ARG1 person; person; person :quant 23; 伤-01 :ARG1 person; person; person :quant 119
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person; individual-person; individual-person :name name; date-entity :day 当晚
  you have, the gold does not: 爆炸-01 :temporal 当晚; show :possessor person; person; person :name name
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 观众 :place 现场; 事发-01 :ARG0 implicit-argument; implicit-argument; 聚集-01 :aspect state; 购买-01 :aspect activity
  you have, the gold does not: 观众 :mod 现场; 购买-01 :ARG0 人士; 购买-01 :aspect performance; 聚集-01 :aspect performance
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 宣布-01 :ARG1 事件; 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖
  you have, the gold does not: 宣布-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 恐怖; 袭击-01 :aspect performance; identity-91 :aspect state
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91; have-degree-91 :ARG2 惨重-01; 惨重-01; have-degree-91 :ARG3 最; 最 ... (37 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 声称-01; 声称-01 :ARG0 警方; 声称-01 :ARG1 and; and :op1 身亡-01; 身亡-01 :ARG0 人; 人; 人 :quant 23; 身亡-01 :reason 爆炸-01; 受伤-01 :ARG0 人; 人; 人 :quant 59; 包括-01 :ARG0 人; 包括-01; 包括-01 :ARG1 儿童 ... (3 more)
  you have, the gold does not: and :op1 称-02; 称-02; 称-02 :ARG0 警方; 称-02 :ARG1 身亡-01; 身亡-01 :ARG0 person; person; person :quant 23; 身亡-01 :cause 爆炸-01; 爆炸-01 :aspect performance; 称-02 :aspect performance; 受伤-01 :ARG1 person; person; person :quant 59
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: 赶往-01 :ARG0 s9x4; s9x4; 护送-01 :ARG0 救护车; 护送-01 :ARG1 人; 人; 人 :quant 59; 护送-01 :ARG2 到-01; 到-01; 到-01 :ARG0 人; 到-01 :ARG1 医院; 医院 :place 当地; 到-01 :aspect performance; 救治-01 :ARG0 救护车; 轻伤-01 :aspect state ... (13 more)
  you have, the gold does not: 赶往-01 :ARG0 救护车; 护送-01 :ARG0 organization; 护送-01 :ARG1 person; person; person :quant 59; 护送-01 :goal 医院; 医院 :mod 当地; 救治-01 :ARG0 organization; 救治-01 :aspect performance; identity-91 :ARG1 person; person; person :quant 12
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: 受伤-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 歌手; 歌手
  you have, the gold does not: 受伤-01 :ARG1 person; person; person :name name
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 移民 :age 22; 移民 :mod 裔; 裔; 裔 :mod world-region; world-region; world-region :name name; name :op1 "中东"; identity-91 :mod 籍; 籍; 籍 :mod country; name; 注意-01 :aspect state
  you have, the gold does not: and; and :op1 认定-02; individual-person :age 22; 移民 :place country; and :op2 引起-01; 注意-01 :aspect performance
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: 家庭 :mod 穆斯林; 穆斯林; 家庭 :mod country; country; country :name name; name :op1 "利比亚"; 家庭 :quant 1; 家庭 :unit 个; 个; 家庭 :place 南部; 南部; city :part 南部; city; city :name name ... (22 more)
  you have, the gold does not: 家庭 :mod 利比亚; 利比亚; 住-01 :aspect state; and :op4 礼拜-00; and :op1 person; person; person :name name; 弟兄 :possessor person; 礼拜-00 :place religious-organization; and :op1 person; and :op2 弟兄; 父亲 :mod 保安; 常客 :place religious-organization
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91 :ARG2 and; 礼拜-00 :aspect habitual; 说法 :quant 1; identity-91 :ARG1 umr-unknown; identity-91; identity-91 :ARG2 person; identity-91 :aspect state; 见-01 :mod 都; 都
  you have, the gold does not: but-91 :ARG1 and
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: consecutive; consecutive :op1 加入-01; 加入-01 :ARG0 individual-person; individual-person; individual-person :name name; 加入-01 :ARG1 黑帮; 黑帮; consecutive :op2 变成-01; 变成-01 :ARG0 individual-person; 激进 :aspect state
  you have, the gold does not: and; and :op1 加入-01; 加入-01 :ARG0 person; person; person :name name; 加入-01 :ARG1 criminal-organization; criminal-organization; and :op2 变成-01; 变成-01 :ARG1 person
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00 :ARG0 清真寺; 清真寺; 布告-00 :mod 曾; 曾; 布告-00 :topic and; and :op1 支持-01; 支持-01 :ARG1 反-01; consecutive :op2 震惊-01; 抱怨-01 :ARG0 individual-person; individual-person; individual-person :name name; 抱怨-01 :temporal 当时 ... (14 more)
  you have, the gold does not: and :op1 布告-00; 布告-00 :ARG0 religious-organization; religious-organization; religious-organization :name name; name :op1 "清真寺"; 布告-00 :ARG1 支持-01; 支持-01 :ARG1 and; and; and :op1 反-01; 支持-01 :aspect performance; and :op2 震惊-01; 抱怨-01 :ARG0 person; person; person :name name ... (6 more)
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: 就读-01 :ARG0 individual-person; individual-person; individual-person :name name; 就读-01 :ARG1 school; school; school :name name; 学习-01 :ARG0 individual-person; 学习-01 :temporal date-entity; 开除-01 :ARG0 school; 开除-01 :ARG1 individual-person
  you have, the gold does not: 就读-01 :ARG0 person; person; person :name name; 就读-01 :ARG1 university; university; university :name name; 就读-01 :aspect performance; 学习-01 :ARG0 person; 学习-01 :aspect activity; 开除-01 :ARG1 person; 后 :op1 就读-01; 开除-01 :aspect performance
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  the gold has, you do not: 下台-01 :ARG0 individual-person; individual-person; individual-person :name name
  you have, the gold does not: 父母 :refer-number plural; 下台-01 :ARG0 person; person; person :name name
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 成为-01 :ARG0 住处; 住处 :possessor individual-person; individual-person; individual-person :name name; 成为-01 :ARG1 重点; 重点; 调查-01 :topic 重点; 调查-01 :aspect activity; and :op2 consecutive; consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察; 破-02 :ARG1 门 ... (8 more)
  you have, the gold does not: 成为-01 :ARG1 住处; 住处 :possessor person; person; person :name name; 成为-01 :ARG2 调查-01; 调查-01 :aspect performance; and :op2 利用-01; 利用-01; 利用-01 :ARG0 警察; 利用-01 :ARG1 炸药; 利用-01 :purpose 破门-01; 破门-01; 破门-01 :ARG0 警察; 破门-01 :ARG1 房屋 ... (2 more)
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: 被捕-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; have-rel-role-91 :ARG4 哥哥; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "阿贝迪"; identity-91 :aspect state; 被捕-01 :place 南部 ... (6 more)
  you have, the gold does not: 被捕-01 :ARG0 person; person; person :name name; 哥哥 :ARG1 person; 被捕-01 :place city; and :op2 exist-91; exist-91; exist-91 :ARG2 关联-01; 关联-01 :ARG0 person; 关联-01 :ARG1 案; 案; 案 :mod 袭击-01; 袭击-01; 袭击-01 :aspect performance ... (1 more)
Sentence 20: your graph is missing or cannot be read.
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place 社区; 社区 :mod 穆斯林; 穆斯林; 警告-01 :ARG0 人员; 警告-01 :ARG1 人; 人; 人 :refer-number plural; 人 :place country; 警告-01 :mod 曾; 曾; 称-02 :ARG2 发表-01 ... (8 more)
  you have, the gold does not: and; and :op1 报-01; 人员 :mod 社区; 警告-01 :ARG0 person; person; person :refer-number plural; 警告-01 :ARG1 person; person; person :place country; 称-02 :aspect performance; and :op2 发表-01; 发表-01 :ARG0 person; person; person :name name ... (4 more)
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 试图-01 :ARG0 机关; 机关; 机关 :mod 情报; 确定-01 :ARG0 机关; 行事-01 :mod 单独; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :mod 主义; 主义; 主义 :mod 恐怖; 恐怖; 确定-01 :aspect process ... (9 more)
  you have, the gold does not: and; and :op1 称-02; 称-02; 称-02 :ARG0 情报; 称-02 :ARG1 回-01; 称-02 :aspect performance; and :op2 试图-01; 试图-01 :ARG0 government-organization; government-organization; government-organization :mod 情报; 确定-01 :ARG0 government-organization; 行事-01 :manner 单独; umr-choice :op2 成员; 网络 :mod 恐怖主义 ... (4 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: 回来-01 :ARG1 country; and :op2 联系-02; 联系-02; 联系-02 :ARG1 country; country; country :name name; 联系-02 :aspect state; 证实-01 :ARG1 联系-02; 证实-01 :aspect performance; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; individual-person; individual-person :name name; 联系-02 :quote 告诉-01 ... (5 more)
  you have, the gold does not: have-org-role-91 :aspect state; 告诉-01 :ARG2 organization; organization; organization :name name; name :op2 "电视台"; 回来-01 :ARG0 person; person; person :name name; 回来-01 :source country; and :op2 联系-01; 联系-01; 联系-01 :ARG0 person; 联系-01 :ARG1 organization; organization ... (5 more)
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: 逮捕-01 :ARG0 当局; 当局; 当局 :place country; 逮捕-01 :ARG1 父亲; 父亲; have-rel-role-91 :ARG3 父亲; 逮捕-01 :ARG0 当局; have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 者
  you have, the gold does not: 逮捕-01 :ARG0 government-organization; government-organization; government-organization :place country; 逮捕-01 :ARG1 person; person; have-rel-role-91 :ARG3 person; 逮捕-01 :ARG0 government-organization; 弟弟 :possessor 者
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 怀疑-01 :ARG1 and; and :op1 策划-01; 策划-01 :ARG0 弟弟; 策划-01 :aspect performance; 接触-01 :ARG1 individual-person; individual-person; individual-person :name name; 接触-01 :aspect performance; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 爆炸-01 :aspect performance ... (2 more)
  you have, the gold does not: and :op1 怀疑-01; 怀疑-01 :ARG0 弟弟; 弟弟 :possessor person; person; person :name name; 怀疑-01 :ARG1 策划-01; 策划-01 :aspect process; 接触-01 :ARG1 person; 接触-01 :aspect habitual; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸-01; 爆炸-01 :place sports-facility
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 残片 :part 装置; 装置; 爆炸-01 :ARG0 装置; 爆炸-01; 爆炸-01 :aspect process; 装置 :mod 简易; 简易; 炸弹 :part 炸药; 藏-01 :place 中; 中; 中 :op1 容器; 藏-01 :ARG1 容器; 藏-01 :aspect performance; or :op1 中 ... (6 more)
  you have, the gold does not: and; and :op1 显示-01; 残片 :mod 简易爆炸装置; 简易爆炸装置; 藏-01 :place 容器; 容器 :mod 金属; and :op2 藏-01; 藏-01 :ARG1 炸弹; or :op1 夹克衫; or :op2 背包; 藏-01 :aspect state
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; have-location-91 :ARG1 周围; have-location-91 :temporal 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance
  you have, the gold does not: have-place-91; have-place-91 :ARG1 者; have-place-91 :ARG2 周围; have-place-91 :temporal 事发-01; have-place-91 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: 掀翻-00 :ARG0 冲击力; 冲击力; 冲击力 :mod 爆炸; 爆炸; 身躯 :part 者; and :op2 穿透-00; 穿透-00; 穿透-00 :ARG0 身躯; 穿透-00 :ARG1 大门; 进入-01 :medium 大门; 进入-01 :ARG1 竞技场; 竞技场; 进入-01 :aspect process; 穿透-00 :aspect performance ... (17 more)
  you have, the gold does not: 身躯 :possessor 者; 掀翻-00 :cause 爆炸-01; and :op2 穿透-01; 穿透-01; 穿透-01 :ARG1 大门; 大门 :mod 进入-01; 进入-01 :ARG1 sports-facility; sports-facility; sports-facility :name name; name; name :op1 "竞技场"; 穿透-01 :aspect performance; and :op3 暗示-01; 暗示-01 :ARG1 藏-01 ... (10 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 疑似-01 :ARG0 装置; 疑似-01; 疑似-01 :ARG1 引爆器; 引爆器; 引爆器 :mod 手动; 疑似-01 :aspect state
  you have, the gold does not: 装置 :mod 引爆-01; 引爆-01; 引爆-01 :manner 手动; 发现-01 :mod 也; 也
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: 大臣 :mod 内政; 内政; 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 愤怒-01; 愤怒-01; 愤怒-01 :ARG0 individual-person; 愤怒-01 :aspect state; 愤怒-01 :quote 表示-01; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 泄露-01 :ARG1 and; and ... (66 more)
  you have, the gold does not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "内政"; have-org-role-91 :aspect state; 表示-01 :ARG1 愤怒; 愤怒; 愤怒 :ARG1 individual-person; 愤怒 :aspect state; and :op2 泄露-01; 泄露-01 :ARG1 信息; 泄露-01 :place 媒体; 泄露-01 :temporal temporal-quantity; and :op3 妨碍-01 ... (10 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 要求-02; 要求-02 :ARG0 person; 要求-02 :ARG1 方; 方; 方 :mod country; name :op1 "美"; 要求-02 :ARG2 继续-01; 继续-01 :ARG0 方; 泄露-01 :ARG0 方; 继续-01 :aspect activity; 要求-02 :aspect performance
  you have, the gold does not: 要求-01; 要求-01 :ARG0 person; 要求-01 :ARG1 government-organization; government-organization; government-organization :place country; name :op1 "美国"; 要求-01 :ARG2 继续-01; 泄露-01 :ARG0 government-organization; 继续-01 :aspect state; 要求-01 :aspect performance
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 认为-02 :ARG1 行为; 行为; 行为 :mod 背叛-01; 官员 :mod 我行我素; 我行我素; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构; 机构; 机构 :mod 情报; 背叛-01 :quote s32i2; s32i2; 行为 :mod 这种; 这种 ... (32 more)
  you have, the gold does not: 认为-02 :ARG1 背叛-01; 官员 :mod 情报; 认为-02 :ARG2 have-mod-91; have-mod-91; have-mod-91 :ARG1 背叛-01; have-mod-91 :ARG2 不利; 不利; have-mod-91 :degree intensifier; have-mod-91 :aspect state; 认为-02 :aspect performance; 表明-01 :ARG1 扩大-01; 扩大-01 :mod 不断; 不断; 扩大-01 :aspect process
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 称-02 :ARG1 and; and; and :op1 表示-01; 表示-01 :ARG0 and; and; and :op1 政府; 政府; 政府 :place country; and :op2 警察; 警察 :place country; 表示-01 :ARG1 愤怒-01; 愤怒-01 ... (100 more)
  you have, the gold does not: 报道-01 :ARG1 表示-01; 表示-01 :ARG0 government-organization; name :op2 "政府"; 表示-01 :ARG1 愤怒; 愤怒; 愤怒 :experiencer government-organization; 愤怒 :aspect state; 愤怒 :quote 表示-01; 表示-01 :temporal 展示-01; 展示-01 :ARG0 警察; 照片 :topic 现场; 现场 :mod 爆炸-01; 爆炸-01; 爆炸-01 :aspect performance ... (4 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 可疑-01 :ARG0 物品; 可疑-01; 可疑-01 :aspect state; 物品 :place park; park; park :name name; name; name :op1 "座堂"; name :op2 "花园"; date-entity :day 第二天; consecutive :op2 出动-01; 控制-01 :ARG0 小组 ... (2 more)
  you have, the gold does not: and; and :op1 发现-01; 物品 :mod 可疑; 可疑; 发现-01 :place 花园; 花园; 花园 :mod 座堂; 座堂; 发现-01 :temporal 第二天; and :op2 出动-01; 小组 :mod 控制-01; 爆炸-01 :aspect performance
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 遗留-01 :ARG2 现场
  you have, the gold does not: 遗留-01 :place 现场
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会; 滞留-01 :aspect state
  you have, the gold does not: 滞留-01 :ARG1 民众; 滞留-01 :place 演唱会; 滞留-01 :aspect performance
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 孩子 :quant 许多; 走散-00 :temporal 后; 后; 后 :op1 事发-01; 事发-01 :aspect performance
  you have, the gold does not: 走散-00 :temporal 事发-01
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: 酒店 :place 附近; 走失-00 :ARG0 儿童; 走失-00 :aspect state; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 带到-01 :purpose 认领-00; 认领-00; 认领-00 :ARG0 父母; 认领-00 :ARG1 小孩; 认领-00 :aspect performance
  you have, the gold does not: 酒店 :mod 附近; 走失-00 :ARG1 儿童; 走失-00 :aspect performance; 带到-01 :purpose 认领-01; 认领-01; 认领-01 :ARG0 父母; 认领-01 :ARG1 小孩
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name; 地处-01 :ARG0 station; 地处-01; 地处-01 :ARG1 下方; 下方 ... (12 more)
  you have, the gold does not: and; and :op1 暂停-01; 暂停-01 :ARG1 station; name :op2 "维多利亚站"; 暂停-01 :mod 部分; 暂停-01 :aspect performance; and :op2 疏散-01; and :op3 继续-01; 关闭-01 :ARG1 station; 关闭-01 :aspect performance; 继续-01 :temporal 第二天; 第二天; 继续-01 :aspect performance
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01; 称-01 :ARG0 individual-person; 称-01 :ARG1 事件; 称-01 :ARG2 袭击-01; 袭击-01 :quote 称-01; 称-01 :aspect state; consecutive :op2 主持-01; 委员会 :topic 情况; 情况; 情况 :manner 紧急; 紧急; 情况 :mod 民事 ... (2 more)
  you have, the gold does not: and; and :op1 称-02; 称-02; 称-02 :ARG0 individual-person; have-org-role-91 :aspect state; 称-02 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; identity-91 :aspect state; 称-02 :aspect performance; and :op2 主持-01; 委员会 :mod 紧急情况; 紧急情况 ... (1 more)
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 称-01; 称-01 :ARG0 individual-person; 称-01 :ARG1 事件; 称-01 :ARG2 行为; 行为 :quote 称-01; 称-01 :aspect state; consecutive :op2 致敬-01; 企业 :mod 当地; 帮助-01 :ARG0 and; 帮助-01; 帮助-01 :ARG1 者; 者 ... (4 more)
  you have, the gold does not: and :op1 称-02; 称-02; 称-02 :ARG0 individual-person; 称-02 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 行为; identity-91 :aspect state; 称-02 :aspect performance; and :op2 致敬-01; and
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 第二天 :temporal 晚上; 晚上; 举行-01 :quote 宣布-01
  you have, the gold does not: 举行-01 :ARG0 person
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 党派 :mod 各大; 各大; 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state; 暂停-01 :quote 宣布-01
  you have, the gold does not: 党派 :quant 各; 各; 党派 :mod 大; 大; 暂停-01 :ARG1 活动; 活动 :mod 竞选; 活动 :topic 大选; 大选 :place country; 大选 :temporal date-entity; 暂停-01 :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: 表达-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :ARG1 have-org-role-91; 表达-01 :ARG1 同情-01; 同情-01; 同情-01 :ARG0 individual-person; 同情-01 :manner 深切; 深切 :degree intensifier; 同情-01 :aspect state; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 人; 人 :refer-number plural ... (4 more)
  you have, the gold does not: 表达-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :aspect state; 表达-01 :ARG1 同情; 同情; have-degree-91 :ARG1 同情; have-degree-91; have-degree-91 :ARG2 深切; have-degree-91 :ARG3 最; 最; 同情 :aspect state; 表达-01 :ARG2 person ... (3 more)
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 专栏 :topic 政治; 发表-01 :ARG1 推特; 推特; 发表-01 :temporal 后; 后; 后 :op1 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案; 解决-01 ... (43 more)
  you have, the gold does not: 作家 :mod 政治; 发表-01 :ARG1 cultural-artifact; cultural-artifact; cultural-artifact :name name; name :op1 "推特"; 发表-01 :temporal 事发-01; 称-02 :ARG1 寻找-01; 寻找-01 :ARG0 作家; 寻找-01 :aspect process; 人 :quant 部分; 认为-02 :ARG1 煽动-01; 煽动-01 :ARG0 cultural-artifact; 煽动-01 :ARG1 群体; name ... (8 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: 仪式 :manner 默哀-01; 默哀-01; 默哀-01 :aspect performance; 举办-01 :temporal 前; 前; 前 :op1 开赛-01; 开赛-01 :ARG0 game; game; game :name name; name :op1 "欧霸杯"; name :op2 "决赛"; game :temporal date-entity; date-entity; date-entity :year 2017 ... (73 more)
  you have, the gold does not: 仪式 :mod 默哀; 默哀; 举办-01 :temporal 开赛-01; 开赛-01 :ARG0 sports-organization; 加强-01 :ARG1 防护措施; 防护措施; 防护措施 :mod 安全; 加强-01 :place sports-facility; sports-facility; sports-facility :mod 周边; 球员 :quant 2; 系上-01 :temporal 比赛; 比赛; and :op4 表达-01 ... (1 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 举办-01 :ARG0 sports-organization; 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 庆祝-01; 庆祝-01 :aspect process; 游行-01 :aspect process; 举办-01 :aspect performance; have-condition-91 :ARG2 顺利-01; 顺利-01; 顺利-01 :ARG0 夺冠-01; 夺冠-01 :aspect performance; 顺利-01 :ARG0 sports-organization; 顺利-01 :aspect state ... (40 more)
  you have, the gold does not: 仪式 :mod 游行; 游行; 举办-01 :aspect process; have-condition-91 :ARG2 夺冠-01; 夺冠-01 :manner 顺利; 顺利; 夺冠-01 :aspect process; have-condition-91 :aspect state; 乐团 :mod 当地; 乐团 :place country; 出席-01 :ARG1 演出; 演出; 演出 :mod 开幕; 开幕 ... (6 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: 献给-01 :ARG0 球会; 球会; 献给-01 :temporal 后; 后; 后 :op1 夺冠-01; 夺冠-01 :place game; game; game :name name; name :op1 "欧霸杯"; 捐出-01 :ARG0 and; and; and :op1 sports-organization; name; name :op1 "同城" ... (33 more)
  you have, the gold does not: 献给-01 :ARG0 sports-organization; 献给-01 :temporal 夺冠-01; 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; 捐出-01 :purpose 基金; 捐出-01 :temporal 同时; 同时
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; 震惊-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 sports-organization; sports-organization; sports-organization :name name; name :op1 "曼彻斯特城" ... (90 more)
  you have, the gold does not: and :op1 震惊-01; 震惊-01 :ARG0 person; person :name name; 听闻-01 :ARG0 person; 听闻-01 :ARG1 爆炸-01; 爆炸-01; 爆炸-01 :aspect performance; 震惊-01 :cause 参与-01; person; 震惊-01 :aspect performance; and :op2 表态-01; 表态-01 :ARG0 球团; 球团; 表态-01 :polarity - ... (19 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and :op1 取消-01; 冠军 :mod 总; 总; 拿下-01 :place game; game; game :name name; name; name :op1 "英格兰"; name :op2 "超级"; name :op3 "联赛"; 拿下-01 :temporal 甫; 甫; include-91 :ARG1 sports-organization; include-91 ... (51 more)
  you have, the gold does not: and :op1 拿下-01; 冠军 :mod 联赛; 联赛; 冠军 :mod 超级; 超级; 拿下-01 :temporal 前夕; and :op2 取消-01; 活动 :mod 庆祝; 庆祝; 活动 :mod 游街; 游街; 取消-01 :cause 事件; and :op3 投入-01; 投入-01 ... (6 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 队伍; 队伍; 队伍 :mod 决赛; 决赛; 队伍 :mod 另; 另; 队伍 :quant 1; 活动 :manner 直播-01; 直播-01; 直播-01 :aspect process; identity-91 :ARG1 sports-facility; identity-91 ... (9 more)
  you have, the gold does not: 活动 :mod 直播; 直播; 举办-01 :ARG0 sports-organization; 举办-01 :aspect performance; 取消-01 :cause 因素; 因素 :mod 安全; 取消-01 :mod 也; 也
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01 :ARG1 sports-facility; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 场地; 场地; 场地 :mod 决赛; 决赛; event :place 场地; event; event :name name; name; name :op1 "2017"; name :op2 "年"; name :op3 "欧洲" ... (22 more)
  you have, the gold does not: 成为-01 :ARG1 比赛; 封闭-01 :ARG1 比赛; 封闭-01 :ARG1 sports-facility; 封闭-01 :cause 事件; 事件 :mod 此一; 此一
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 写道-01 :ARG0 individual-person; individual-person; individual-person :name name; 碎-01 :ARG0 心; 碎-01 :aspect state; 碎-01 :quote 写道-01; 抱歉-01 :quote 写道-01; 觉得-01 :manner 打从心底; 打从心底; and :op3 不知-01; 不知-01; 不知-01 :ARG1 说-01; 说-01 :ARG1 umr-unknown; umr-unknown ... (17 more)
  you have, the gold does not: 写道-01 :ARG0 person; person; person :name name; 碎-01 :ARG1 心; 碎-01 :aspect performance; 觉得-01 :ARG0 person; 抱歉-01 :ARG0 person; and :op3 知道-01; 知道-01; 知道-01 :polarity -; 知道-01 :ARG0 person; 知道-01 :ARG1 说-01; 说-01 :ARG0 person; 说-01 :aspect performance ... (3 more)
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: and :op1 确定-01; 确定-01; 确定-01 :ARG1 公司; 公司; 公司 :mod 唱片; 确定-01 :ARG2 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次 :part event; 场次 :place continent; continent; continent :name name; name :op1 "欧洲" ... (21 more)
  you have, the gold does not: and :op1 确定-02; 确定-02; 确定-02 :ARG0 company; company; company :mod 唱片; 确定-02 :ARG1 取消-01; 取消-01 :ARG0 company; 取消-01 :ARG1 event; event :mod 欧洲; 欧洲; event :mod 场次; 确定-02 :temporal 其后; 确定-02 :aspect performance; 让-02 :ARG0 company ... (9 more)
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 搭乘-01; 搭乘-01 :ARG0 individual-person; individual-person; individual-person :name name; 拍到-01 :ARG2 individual-person; 拍到-01; 拍到-01 :ARG0 媒体; 媒体; 拍到-01 :aspect performance; 搭乘-01 :ARG1 飞机; 飞机; 飞机 :mod 私人; 私人 ... (26 more)
  you have, the gold does not: 拍-01; 拍-01 :ARG1 person; person; person :name name; 拍-01 :ARG2 and; and :op1 憔悴; 憔悴 :ARG1 神情; 神情 :possessor person; 憔悴 :aspect state; and :op2 浮肿; 浮肿 :ARG1 眼睛; 眼睛 :possessor person; 浮肿 :aspect state; 拍-01 :temporal 翌日 ... (2 more)
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01 :ARG0 individual-person; individual-person; individual-person :name name; 发表-01 :ARG1 声明-01; 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and :op1 愿意-01; 愿意-01 :ARG0 individual-person; 愿意-01 :ARG1 支付-01; 丧葬 :mod 粉丝; 遇难-01 :ARG0 粉丝; 遇难-01; 遇难-01 :aspect state ... (19 more)
  you have, the gold does not: 发表-01 :ARG0 person; person; person :name name; 发表-01 :ARG1 声明; 声明; 愿意-01 :ARG1 声明; 愿意-01 :ARG0 person; 愿意-01 :ARG1 and; and :op1 支付-01; 支付-01 :ARG0 person; 支付-01 :ARG2 粉丝; 粉丝 :quant 所有; 罹难-01 :ARG1 粉丝; 罹难-01 ... (7 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 宣布-01 :ARG0 公司; 公司; 公司 :mod 唱片; 宣布-01 :ARG1 照常-01; 照常-01; 照常-01 :ARG0 举行-01; and; 国家 :mod continent; name :op1 "欧洲"; 演唱会 :mod 部分; and :op2 巡回-01; 巡回-01; 巡回-01 :ARG1 continent ... (9 more)
  you have, the gold does not: 宣布-01 :ARG0 company; company; company :mod 唱片; 宣布-01 :ARG1 举行-01; 国家 :mod 欧洲; 欧洲; 国家 :quant 部分; and :op2 巡回; 巡回; 巡回 :place continent; 举行-01 :mod 照常; 照常; 举行-01 :aspect performance
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01; 重返-01 :ARG0 individual-person; 重返-01 :ARG1 地; 地; 发生-01 :place 地; 发生-01; 发生-01 :ARG0 事故; 事故 ... (23 more)
  you have, the gold does not: 宣布-01 :ARG0 person; person; person :name name; 宣布-01 :ARG1 举行-01; 举行-01 :ARG0 person; 举行-01 :ARG1 show; show; show :mod 公益; 公益; show :name name; name :op1 "One"; name :op2 "Love"; name :op3 "Manchester"; 举行-01 :place city
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: 举行-01 :ARG1 演唱会; 演唱会; 演唱会 :mod 公益; name :op2 "特拉福德"; name :op3 "板球场"; 举行-01 :quote 宣布-01; 演出-01 :ARG0 艺人; 演出-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :aspect performance; 演出-01 :quote 宣布-01 ... (24 more)
  you have, the gold does not: 举行-01 :ARG1 show; show; show :mod 公益; name :op2 "特拉福德板"; name :op3 "球场"; 艺人 :mod 共同; 共同; and :op1 person; person; person :name name; and :op2 person; person; person :name name; and :op4 person ... (16 more)
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: and :op1 表达-01; 表达-01 :ARG0 and; and :op1 领导人; 领导人 :mod 国; 国; 国 :quant 多; 多; and :op2 政府; 政府; 政府 :mod 国; and :op2 包括-01; and :op6 country; and :op7 country; and :op8 country ... (19 more)
  you have, the gold does not: 包括-01 :ARG0 表达-01; 表达-01 :ARG0 领导人; 领导人 :mod 多国; 多国; and :op1 and; and :op2 and; and :op1 country; and :op2 country; and :op3 country; and :op4 country; and :op5 country; and :op3 and; and; and :op1 country ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 举行-01(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (author :full-affirmative 临近-01(s2)); (演唱会(s1) :same-entity 演唱会(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (author :full-affirmative 临近-01(s3)); (爆炸-01(s2) :same-event 爆炸-01(s3)); (individual-person(s1) :same-entity individual-person(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (author :full-affirmative 事发-01(s4)); (author :full-affirmative 购买-01(s4)); (体育场(s3) :same-entity 体育场(s4)); (爆炸-01(s3) :same-event 事发-01(s4)); (事发-01(s4) :after 宣布-01(s5)) ... (795 more)
  you have, the gold does not: (document-creation-time :before 举行-01(s1)); (爆炸-01(s2) :overlap 爆炸-01(s3)); (author :full-affirmative 爆炸-01(s3)); (individual-person(s1) :same-entity person(s3)); (爆炸-01(s3) :overlap 离开-01(s4)); (爆炸-01(s2) :after 宣布-01(s5)); (宣布-01(s5) :after 称-02(s7)); (author :full-affirmative 称-02(s7)); (author :full-affirmative 受伤-01(s10)); (person(s3) :same-entity person(s10)); (弟兄(s12) :subset-of and(s12)); (author :full-affirmative but-91(s13)); (author :full-affirmative 见-01(s13)); (author :full-negative 见-01(s13)); (person(s12) :same-entity person(s14)); (person(s14) :same-entity person(s15)); (author :full-affirmative 就读-01(s16)); (person(s15) :same-entity person(s16)); (author :full-affirmative 称-02(s22)); (individual-person(s11) :same-entity person(s23)); (person(s12) :same-entity person(s23)); (离开-01(s4) :overlap 事发-01(s27)); (爆炸-01(s2) :same-event 事发-01(s27)); (者(s28) :same-entity 者(s11)); (author :full-affirmative 继续-01(s31)); (事发-01(s27) :after 发现-01(s34)); (author :full-affirmative 称-02(s40)); (author :full-affirmative 称-02(s41)) ... (6 more)

In the lists of differences, relations are written with concepts in place of variables: `parent :role child`; a concept alone is a node.

## Tools

You have two tools. `search_guidelines` searches the full UMR guidelines: the gold was annotated by them, and the specification above is only a short extract. `propbank_lookup` gives the PropBank rolesets (senses and numbered roles) of a lemma; language is "zh".

## How to work

1. Go through the differences and summarize the annotator's errors: which mistakes it makes in both runs and in several documents, which are one-off, and, if there are notes, which come from a point of the notes that is wrong or misleading.
2. Call `search_guidelines` for the points you found, one search per point, and `propbank_lookup` where a point is about a sense or its roles. Do this before you write: do not skip this step.
3. Write the notes.

- The notes are a list of bullet points: every line starts with `- ` and makes one point.
- Decide for yourself, point by point, whether a point is best written as a general rule or as a recorded case (particular words or a construction with the correct annotation): whichever will help most on other documents.
- You rewrite the whole list: keep what still holds, correct or drop what the gold contradicts, add what is new, merge points that say the same.
- The notes come after the specification; do not repeat what the specification already says.
- The annotator reads the notes in full before every annotation. Notes that grow too long may become hard to follow.

## Your answer

Your final message is the new notes and nothing else: the complete list, starting with its first bullet.
