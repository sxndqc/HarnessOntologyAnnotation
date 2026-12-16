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

- READ FIRST. Most lost points come from graphs the scorer cannot read, not from wrong labels. ONE malformed node makes the WHOLE sentence unreadable, so the sentence scores zero. If you are unsure of a part, leave it out and close the brackets.
  - Malformed nodes seen, each of which zeroed a sentence:
    - `(s2hp / 和平 村` (two words in one node);
    - `:op2? `;
    - `(s13m / 有 ...)`;
    - `(identity-91 :ARG2 …`, `(have-degree-91 :ARG2 …`, `(have-org-role-91 :ARG3 …` and `(have-rel-role-91 …` with no variable;
    - `(or :op1 …`, `(and :op1 …` and `(ordinal-entity :value 1)` with no variable;
    - a graph opened with no variable;
    - `...` inside a graph;
    - a role with `?`;
    - a whole graph on one line.
  - EVERY `(` must be followed by `sNx / concept`. This includes `and`, `or`, `have-…-91`, `identity-91`, `ordinal-entity`, entity types and name nodes.
  - A bare word as a role value is also lost. Run 1 of the last document lost many triples this way.
    - Seen: `:instrument 无人机`, `:ARG1 车队`, `:ARG1 遗体`, `:ARG2 儿童`, `:temporal 当时`, `:manner 精确`, `:mod 全员`, `:quant 数十`, `:unit 米`, `:dayperiod 晚`, `:mod 该`, `:weekday 星期五`.
    - Write `:instrument (s1w / 无人机)` and `:dayperiod (s1v / 晚)`.
    - Only numbers, `-`, `+` and attribute values (`performance`, `3rd`, `intensifier`, …) may stand without parentheses.
  - Never invent concepts.
    - Seen and wrong: `alliance`, `evening`.
    - Named-entity types (`port`, `building`, `road`, `organization`) are used only with `:name`. An unnamed 港口 or 医院 is the Chinese word itself.
  - Write one node per line, indented. Check every `(` before going on to the next sentence.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Never leave a graph empty or unfinished. Never write a sentence twice.
  - Variables are sN + letters (+ a digit). Write the variable, a space, `/`, a space, then the concept.
  - Never write a role that has no child. Never write a string as a node. Never write `:modal-strength` inside a graph.
  - A variable must be defined in its own sentence. Never reuse a variable from another sentence.
  - Document-level triples use only variables defined in the graphs.
  - Your answer starts directly with `# ::snt 1`. Write no comments or caveats.
  - Never write English concepts for Chinese words. English is allowed only for the abstract concepts and named-entity types of the specification, used with `:name`.
- Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:domain`, `:destination`, `:only`, `:nationality`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:time-after`, `:quote-of`, `:condition-of`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place, :goal and :possessor. `:end-state`, `:material` and `:era` are used in the gold.
  - Never use extra numbered roles to hang coordinated clauses on a verb. Put the clauses under `and`.
- Possession and part-whole, as the latest gold writes them:
  - "X 的 Y" (owner X) is mostly written as (Y :possessor-of X).
    - 世界中央厨房 的 车队 → (车队 :possessor-of (international-organization …)).
    - 女子 的 自由 → (自由 :possessor-of 女子). 人士 的 事迹 → (事迹 :possessor-of 人士). 各国 领袖 → (领袖 :possessor-of (国 :mod 各)).
    - The simple (Y :possessor X) has also been seen (他 的 弟兄; 餐馆 老板).
  - Member of a group and a region inside a place: (smaller :part larger).
    - 车队 的 7 名 工作者 → (工作者 :part 车队).
    - 中国 各地 → (各地 :part (country 中国)).
    - 加沙 南部 的 医院 → (医院 :part (南部 :part (local-region 加沙))). 北部 港口 and 中部 城市 are written the same way.
  - Administrative nesting has also been seen as :part-of (村 :part-of 镇, 区 :part-of 市).
- Join the clauses under one root.
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-condition-91`, `have-cause-91`, or a role such as :cause, :purpose or :temporal.
  - When one line holds two sentences (two `。`), the gold writes `(sNm / and :snt1 (first sentence) :snt2 (second sentence))`.
  - A sequence of steps → `consecutive`. Narrative steps such as moved, then fled, then was hit → consecutive. Simultaneous facts → and.
- 开始 / 继续 + V: root on V, with (V :ARG1-of (开始-01)) or (V :ARG1-of (继续-01)).
- Cause and reason:
  - 由于 / 因为 X ，所以 Y and X 致使 Y → (have-cause-91 :ARG1 Y-result :ARG2 X-cause). The latest gold writes this every time; have-reason-91 is also seen.
  - Y 因 X 而 V → (have-cause-91 :ARG1 Y-event :ARG2 X).
  - "X 是 因为 Z 而 衍生 的 产物" → (identity-91 :ARG1 X :ARG2 产物 :cause Z).
  - 受 X 影响 (而) Y → (Y :cause (影响-01 :ARG0 X)).
  - 是 因为 X 而 导致 的 Y → (Y :ARG1-of (导致-01 :ARG0 X)). 导致-01: ARG0 cause, ARG1 result.
  - 由于 X 等 缘故 → (V :cause (缘故 :ARG2-of (include-91 :ARG1 X))).
- Concession and contrast:
  - 即使 X ，(Y) 还是 Z → but-91 :ARG1 X :ARG2 Z. The gold did not use have-concession-91 here.
  - 虽然 X ，但 Y → but-91 or contrast-91 with X first and Y second. Both are seen in the gold.
  - X ，但 Y → but-91 :ARG1 X :ARG2 Y.
  - 而 / 则 between two parallel statements → contrast-91 (or and-contrast).
  - 不 是 A ，而是 B / 而非 → and-but.
- Background clauses:
  - X 时 / 当 X 时 / 在 X 时 → (V :temporal (sNt / 时 :op1 X)).
  - 随着 X ，Y → (Y :temporal (sNs / 随着 :op1 X)).
  - X 后 → (后 :op1 X). X 前 → (前 :op1 X). 之前 → (之前 :op1 X). 期间 → (期间 :op1 X).
  - 事发 前 3 天 / 空袭 发生 前 一 小时 → (V :temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))).
  - 截至 / 至 / 到 / 直至 + date → :temporal (至 :op1 date). Use the word itself as written.
  - 面对 X ，Y → (Y :condition (面对-01 :ARG1 X)).
  - Historical periods → :era. Examples: 古代, 清代, 封建 时代, 民国. Write 清代 当局 as (当局 :era 清代).
  - A non-Gregorian date is kept as written: 民国 十三 年 十一 月 → (民国 :year (十三) :month (十一)). Never convert it to 1924.
- 发生: the gold keeps 发生-01 for 发生 地震 / 发生 反攻 / 事件 发生 → (发生-01 :ARG0/ARG1 X …).
  - Later mentions of 地震 used as a noun are a plain node 地震, with no sense and no aspect.
- Event nouns used as arguments or modifiers (地震, 祝福, 返校, 考究, 通知, 反攻, 攻势, 准许 as an object) are plain nouns, with no sense and no :aspect.
- "X 空袭 事件" / "遇袭 案" → (事件 :mod 空袭-01), or (事件 :ARG1-of (identity-91 :ARG2 空袭-01)). The noun 事件 or 案 stays.
- Definitional sentences:
  - "X 是 由 A 创办 的 Y 组织" → (identity-91 :ARG1 X :ARG2 (组织 :ARG1-of 创办-01)).
  - X 为 Y 的 一种 → (identity-91 :ARG1 X :ARG2 (Y :quant 一 :unit (种))). Never write (种 :part-of Y).
- Reported speech:
  - The content of 表示 / 称 / 指出 / 认为 / 写道 / 说 is a full event graph under :ARG1. Several content clauses → (and …) under :ARG1.
  - :quote is optional. If you use it, its child must be a defined variable.
  - 表示 震惊 并 谴责 → (and (表示-01 :ARG0 领袖) (谴责-01 :ARG0 领袖 :ARG1 …)).
- Sources:
  - 据 / 根据 X 报告 / 报道 / 说法 is not the root. Use :source, or (root :ARG1-of (have-source-91 :ARG2 X)).
  - 根据 OCHA ，… → (and … :ARG1-of (have-source-91 :ARG2 (international-organization …))).
  - 根据 2013 年 厦门 晚报 的 报道 → root :source (报道 :source (newspaper …)).
- 如 + clause (an example) → (have-example-91 :ARG1 (implicit-predicate) :ARG2 clause).
- Tokens:
  - Use the Chinese words exactly as written, one node per token. Never merge, translate or replace them.
  - Never split a token.
    - Kept whole: 此前, 婚后, 次年, 当时, 后来, 首款, 本季, 今日, 当日, 十强, 时装周, 节目组, 墙上, 天文学家, 第一夫人, 众人, 剧组, 全军覆没, 幸免于难, 国家级, 多家, 每人, 每小时, 该国, 重灾区, 下半年, 数千, 数万, 各区, 各地, 大雨, 副司长, 原居国, 大饥荒, 贞孝节烈, 贞节牌坊, 节孝坊, 一种.
    - Agent nouns written as one token stay whole: 工作者, 幸存者, 遇难者, 援助者, 受害者 (or 者 :ARG1-of 受害-01). Never write (者 :ARG0-of 工作-01) for 工作者.
    - One-token verbs keep their own sense: 刻有-01, 头戴-01, 配有-01, 搭载-01, 迁至-01, 来自-01, 设有-01, 称为-01, 写道-01, 不再-01, 改为-01, 得知-01, 设在-01, 献给-01, 捐出-01, 赶往-01, 破案-01, 贴出-01, 运回-01, 驶离-01, 卸下-01, 用于-01, 用以-01, 长达-01, 简称-01, 位于-01, 列为-01, 事发-01, 送院-00.
  - Split in the gold:
    - 此后 → :temporal (后 :op1 此);
    - 这时 → (时 :mod 这);
    - 子公司 → (公司 :mod 子);
    - 反恐 → (反-01 :ARG1 恐);
    - 最富 → have-degree-91 :ARG2 富 :ARG3 最;
    - 水浸 → (浸-01 :ARG2 (水) :aspect process).
  - Senses:
    - Look up EVERY predicate. Prefer -01 over -00 for ordinary verbs.
    - -00 in the gold: 走散, 掀翻, 穿透, 走失, 认领, 失忆, 染疫, 遇袭, 葬, 诉, 奏请, 考查, 穿着.
    - Never write 是-01, 但-00 or 有-01.
  - Senses seen in the gold:
    - 要求 person V → 要求-02 :ARG0 :ARG1 person :ARG2 V. 要求 V with no person → 要求-01 :ARG1 V. NEVER 要求-03 (both runs used it again and lost points).
    - 予以 反击 → (予以-01 :ARG1 (反击-01)). 区分 为 → 区分-01 :ARG0 X :ARG1 kinds.
    - 长达 N → 长达-01 :ARG0 thing :ARG1 N, never have-mod-91.
    - A 离 B 相隔 / 离 N → 离-02 or 相隔-00: :ARG0 A :ARG1 B :ARG2 distance.
    - 用于 X → (Y :ARG1-of (用于-01 :ARG2 X)). 用以 V → (Y :ARG0-of (用以-01 :ARG1 V)).
    - 位于 X 的 Y → (Y :ARG0-of (位于-01 :ARG1 X)).
    - 在 X 护送 下 → :manner (护送-01 :ARG0 X). 由 X 移送 → 移送-01 :ARG0 X. 犯下-01. 参与-01. 现存-01.
    - 视-01 :ARG1 X :ARG2 Y. 允许-01 :ARG1 event. 下跌-01 :ARG1 :ARG2. 形容-01 :ARG1 :ARG2.
    - 认为-01 (+ clause), 认为-02 (认为 X 是 Y). 确认-02, 提供-01, 协助-02, 继续-01, 开始-01, 试图-01, 必须-01, 同意-01, 希望-01.
  - Adjectives used as predicates take their own -01 sense. NEVER use have-mod-91 for them.
    - Seen: 坚定-01, 离谱-01, 异常-01, 强大-01, 严重-01, 大-01, 低-01, 有限-01 (数目 有限 → 有限-01 :ARG0 数目), 少-01, 安全-01.
    - The holder is :ARG0 in this gold.
  - 不同 / 有 不同 → (同-01 or 同-00 :polarity -) in the latest gold. 和 X 相同 → 相同-01. 和 X 一样 → 一样-02.
  - Modifier verbs: 武装 成员 → (成员 :mod (武装-01)). 可 考证 → (考证-01 :mod (可)).
  - Kinship, occupation and role nouns stay plain nouns: 记者, 主席, 部长, 法官, 观察员, 检察长, 官员, 寡妇.
  - A heading or title line is a plain noun, with no sense and no aspect.
- Names:
  - One `:opN` per token, as written.
  - Consecutive place-name tokens form ONE name: 台湾 花莲 县 → (county "台湾" "花莲" "县").
  - An organization name with its country, province and county prefixed is ONE name. 中华 人民 共和国 湖南省 衡阳县 文物局 → (government-organization :name "中华" "人民" "共和国" "湖南省" "衡阳县" "文物局").
  - Name + generic noun → one name: 黄大仙 站, 1027 行动, 连花清瘟 胶囊, 舒哈达 阿克萨 医院 (facility), 邱良功 母 节孝坊.
  - An abbreviation in brackets: 联合国 （ UN ） → extra ops, or (… :ARG1-of (identity-91 :ARG2 (ocha))).
  - Types:
    - 世界中央厨房 and UN bodies (联合国 …处, 国际法院, OCHA) → international-organization.
    - 以色列 国防军 → (armed-organization :name "国防军" :possessor-of (country "以色列")).
    - 以军 → (军队 :possessor-of (country "以色列")). Never a name "以军".
    - Other armies → military or armed-organization. 哈马斯 → armed-organization.
    - Hospitals → facility. Nationalities before a noun (美国 籍, 澳大利亚 籍) → (nationality :name …) as :mod.
    - People → person or individual-person.
    - 圣诞 → festival. 欧洲 → continent. 联合国 → international-organization.
  - Apposition: 组织 X / 风暴 X → (X :ARG1-of (identity-91 :ARG2 组织)).
  - Titles: write have-org-role-91 / have-rel-role-91, or have-org-role-92 (both are seen in the gold).
    - 联合国 国际法院 法官 → (法官 :ARG3-of (have-org-role-92 :ARG2 (international-organization …))).
    - 著名 厨师 和 餐馆 老板 X → (X :ARG1-of (have-role-91 :ARG3 (and 厨师 老板 :mod 著名))).
- Groups:
  - X 等 人 → (人 :ARG2-of (include-91 :ARG1 …)).
  - 遇难者 中 1 人 … / 其中 27 人 为 儿童 → include-91. The subset is ARG1, the superset ARG2.
  - X 、 Y 等 N → (N :mod (and X Y)) or :example.
- "Some" with 有: 有 学校 … / 有 现代 学者 … → no exist-91. Use the noun alone, or (学校 :quant (有)).
- Pronouns and demonstratives:
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). 人们 → a plain node.
  - 该 / 此 / 这 / 这场 / 这次 → :mod on the noun, keeping the token as written (这场, 这次).
  - 各 / 每 / 许多 / 一些 → :quant or :mod (word).
- Units and numbers:
  - Classifiers are never dropped: 7 名 工作者 → :quant 7 :unit (名). 一 辆 货车 → :quant 1 :unit (辆).
  - Ordinals of vehicles and events: 第一 辆 汽车 → (汽车 :ord (ordinal-entity :value 1 :unit (辆))). 第三次 袭击 → :ord (ordinal-entity :value 3 :unit (次)).
  - Vague numbers are a word node: 数十 → (数十). 数千 → (数千). Never (数 :op1 10).
  - 约 100 → (约 :op1 100). 至少 N → (N … :mod (至少)) or at-least.
  - 3 次 空袭 → :frequency 3 :unit (次).
- Dates and times:
  - (date-entity :year 2024 :month 4 :day 1 :dayperiod (sNx / 晚)).
  - 当晚 / 今日 / 当时 / 现在 → :temporal (sNx / word).
- Modal words:
  - 必须 X 才能 Y → (Y :condition (X :mod (必须)) :mod (才能)). Never root on 必须-01 here.
  - 可 / 能 / 可以 + verb → usually no node; put neutral-affirmative on the event. 可能 → neutral-affirmative.
  - 不 / 未 / 并未 → :polarity - (并未 may also be kept as :mod).
- Frequent constructions:
  - Passive 被 / 遭 / 受 / 获 and 把 are never nodes.
  - Victims: 身亡-01 → :ARG0. 罹难-01, 死亡-01 → :ARG1.
  - X 是 Y 的 工具 → (工具 :instrument-of (炫耀-01 …)).
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 并, 都, 均, 却, 已, 已经, 仍, 曾, 甚至, 其中, 原本, 几乎, 更, 则, 全员, 其实, 真正.
  - :manner: 亲, 亲自, 一同, 纷纷, 公开, 陆续, 大肆, 精确, 直接, 清楚.
  - :temporal: 目前, 同时, 最终, 后来, 当时, 立刻, 随即, 事先, 不久.
  - :frequency: 经常, 常.
  - 很 / 非常 / 十分 / 太 → `:degree intensifier`, or :degree (非常).
- Copulas: 是 / 为 between two nouns → identity-91 (state). 不是 → identity-91 :polarity -.
- 有:
  - Possession → have-91 :ARG1 possessor :ARG2 possessum.
  - "Place 有 N 个 Y" → exist-91 :ARG1 place :ARG2 Y.
- Negation: 不 / 没 / 未 / 非 / 无 → `:polarity -` on the event, plus (author :full-negative e).
- Aspect:
  - Single past events → performance. Ongoing (正在, 持续, 进行) → activity. 实行 (a policy) → activity.
  - Customs and rules → habitual. Unrealized goals and purposes → process. 计划 → performance.
  - Always state: identity-91, have-91, exist-91, include-91, role rolesets, adjectives used as predicates, 认为, 位于, 长达, 离.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for every event node. Write (author :full-negative e) for every event with :polarity -.
  - e must be a defined EVENT variable.
- Temporal triples:
  - Past narration → (document-creation-time :before main event) for every sentence.
  - With a date → (date-entity :contained event).
  - General statements and current states → (document-creation-time :overlap e).
  - Inside a sentence, link the sub-events: (main :after e), (main :overlap e).
  - Do NOT chain main events across sentences.
- Coreference: the gold is very sparse, with about 5–8 triples per document. Long chains for every repeated organization, country or place cost points.
  - Link only the main repeated event (the attack), and the main repeated entity of a descriptive document (牌坊). The gold links each later mention to the first mention.
  - Never link names, generic nouns or the same node.

The practice material is given to you in 11 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

## Practice document 12 (zh-t0003)

The document, one sentence per line: the sentence number, a tab, its words.

1	城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。
2	该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 地区 的 列治文山 设有 分部 。
3	该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以 有线 电视 、 宽带 电视 和 卫星 电视 接收 ， 后者 于 启播 初期 则 在 贝尔 公司 的 宽带 电视 系统 播放 。
4	与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。
5	城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。
6	该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。
7	世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 。
8	该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。
9	世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙 之父 ） 于 多伦多 创办 的 加拿大 中文 电视 有限 公司 （ 简称 「 中文 电视 」 ） 。
10	而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 中文 电视 的 牌照 上 加入 条款 ， 限制 该台 于 启播 两年 内 不能 于卑诗省 落地 ， 令 世界 电视 得以 维持 其 省内 唯一 中文 电视台 的 地位 。
11	温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 资产 ， 并 同时 以 380 万元 收购 国泰 电视 。
12	两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌照 改组 为 城市 电视 ， 而 原属 中文 电视 的 全国性 电视 牌照 则 改组 为 新 时代 电视 。
13	改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 制作 一些 本地 节目 。
14	新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。
15	罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。
16	然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。
17	有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 普通话 频道 ， 对象 由 讲 粤语 的 香港 移民 转移 为 讲 普通话 的 中国 移民 和 台湾 移民 ， 并 改为 播放 中国 大陆 和 台湾 电视台 制作 的 节目 。
18	粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。
19	城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。
20	申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。
21	该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时代坊 商场 ， 全面 采用 了 数码制式 的 摄影 用具 。
22	城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放 普通话 节目 。
23	申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。
24	新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 5 月 23 日以 「 城市 2 高清 台 」 的 名义 启播 。
25	城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。
26	为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。
27	除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。
28	城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并 于 当晚 11 : 30 （ 星期六 11 : 40 、 星期日 11 : 50 ） 回放 。
29	节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。
30	此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 种类 的 节目 ， 包括 《 在 加 学 英语 》 、 《 城市 大 视界 》 、 《 专家 来 开讲 》 、 《 枫华 博览 》 、 《 都市 有约 》 、 《 新 枫采 》 、 《 家国 纵横 》 和 《 两岸 三地 加国 情 》 。
31	城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :place (s1k / country
                :name (s1n2 / name :op1 "加拿大"))
            :ARG1-of (s1sf / 收费-01 :aspect state))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :temporal (s1sl / 时段
            :quant (s1q / 大部分))
        :aspect habitual)
    :op3 (s1st / 设-01
        :ARG0 s1c
        :ARG1 (s1sh / 时段
            :mod (s1sn / 节目
                :mod (s1y / and
                    :op1 (s1h / language :name (s1hn / name :op1 "韩语"))
                    :op2 (s1v / language :name (s1vn / name :op1 "越南语")))))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东
            :possessor (s2t / 电视台
                :mod (s2x / 该))
            :ARG1-of (s2d / have-degree-91 :ARG2 大 :ARG3 最))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :part-of (s2g / company
                :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2h / 设-01
        :ARG1 (s2hq / 总部
            :possessor s2t)
        :place (s2l / city
            :name (s2ln / name :op1 "列治文")
            :mod (s2rg / local-region
                :name (s2rn / name :op1 "大" :op2 "温哥华" :op3 "地区")))
        :aspect state)
    :op3 (s2sy / 设有-01
        :ARG0 s2t
        :ARG1 (s2br / 分部)
        :place (s2lm / city
            :name (s2lmn / name :op1 "列治文山")
            :mod (s2rg2 / local-region
                :name (s2rn2 / name :op1 "大" :op2 "多伦多" :op3 "地区")))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3sy / 设有-01
        :ARG0 (s3t / 电视台
            :mod (s3x / 该))
        :ARG1 (s3c / 频道
            :quant 2
            :unit (s3u / 条))
        :temporal (s3now / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 (s3f / 频道
            :mod (s3mn / 主))
        :ARG2 (s3p1 / 播放-01
            :manner (s3sd / 标清)
            :ARG1 s3f)
        :aspect state)
    :op3 (s3p2 / 播放-01
        :ARG1 (s3cc / 频道
            :name (s3cn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :manner (s3hd / 高清)
        :aspect performance)
    :op4 (s3rc / 接收-01
        :ARG1 s3cc
        :place (s3qu / 全国)
        :instrument (s3ins / and
            :op1 (s3ca / 电视 :mod 有线)
            :op2 (s3cb / 电视 :mod 宽带)
            :op3 (s3cd / 电视 :mod 卫星)))
    :op5 (s3p3 / 播放-01
        :ARG1 s3cc
        :temporal (s3qi / 初期 :mod 启播)
        :place (s3bl / company
            :name (s3bn / name :op1 "贝尔" :op2 "公司"))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4mc / 频道
            :mod (s4mm / 主)
            :part-of (s4nt / company
                :name (s4nn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG2 (s4cc / 频道
            :quant 2
            :part-of s4c)
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4c
        :ARG1 (s4cc2 / 频道
            :quant 2)
        :manner (s4sg / 各自)
        :place (s4qu / 全国)
        :instrument (s4sig / 讯号
            :mod (s4same / 同一))
        :aspect performance)
    :op3 (s4s / 设-01
        :polarity -
        :ARG1 (s4ed / 版
            :mod (s4jd / 加东)
            :mod (s4jx / 加西))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / 可-02
    :ARG1 (s5b / 追溯-03
        :ARG1 (s5h / 历史
            :possessor (s5c / company
                :name (s5n / name :op1 "城市" :op2 "电视")))
        :ARG2 (s5w / company
            :name (s5wn / name :op1 "世界" :op2 "电视")
            :place (s5vc / city
                :name (s5vn / name :op1 "温哥华")))
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6cr / 创办-01
        :ARG0 (s6p / person
            :name (s6pn / name :op1 "刘天均"))
        :ARG1 s5w
        :aspect performance)
    :op2 (s6get / 获-00
        :ARG0 (s6crtc / government-organization
            :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会"))
        :ARG1 (s6l / 牌照
            :mod (s6rg / 地区性)
            :mod (s6tv / 收费-01 :aspect state))
        :ARG2 s5w
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6ql / 启播-00
        :ARG1 s5w
        :temporal (s6same / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 限于-00
    :ARG1 (s7b / 广播-01
        :ARG0 s7w
        :place (s7bp / province
            :name (s7bn / name :op1 "卑诗" :op2 "省")))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8f / 允许-01
        :polarity -
        :ARG1 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8ad / 广告))
        :aspect state)
    :op2 (s8g / 收入-01
        :ARG1 (s8ic / 收入)
        :source (s8dh / 户 :ARG1-of (s8dd / 定义-01)) 
        :aspect performance)
    :op3 (s8cx / 取消-01
        :ARG1 (s8li / 限制
            :mod (s8ci / 此))
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9ap / 申请-01
        :ARG0 s9w
        :ARG1 (s9lc / 牌照
            :mod (s9nt / 全国性)
            :mod (s9zh / 中文)
            :mod (s9tv / 电视))
        :ARG2 (s9crtc / government-organization
            :name (s9cn / name :op1 "CRTC"))
        :temporal (s9d1 / date-entity :year 1983)
        :aspect performance)
    :op2 (s9gr / 批予-00
        :ARG0 (s9ag / 当局)
        :ARG1 s9lc
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance)
    :op3 (s9cf / 创办-01
        :ARG0 (s9zj / person :name (s9zn / name :op1 "章建国"))
        :ARG1 (s9ct / company
            :name (s9cn2 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司"))
        :place (s9dt / city :name (s9dn / name :op1 "多伦多"))
        :aspect performance)
    :op4 (s9w / 世界电视-00 :aspect state))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 认为-02
        :ARG0 (s10gv / government-organization :name (s10gn / name :op1 "当局"))
        :ARG1 (s10l / 支持-01
            :ARG0 (s10bg / 地区 :mod 温哥华)
            :ARG1 (s10tv / 电视台
                :quant 2
                :ARG1-of (s10cp / 竞争-01 :aspect state))
            :aspect habitual)
        :aspect state)
    :op2 (s10ad / 加入-02
        :ARG0 s10gv
        :ARG1 (s10tc / 条款)
        :ARG2 (s10cl / 牌照
            :mod (s10zh / 中文)
            :mod (s10tv2 / 电视))
        :aspect performance)
    :op3 (s10rs / 限制-01
        :ARG0 s10gv
        :ARG1 (s10tr / 电视台
            :mod (s10rx / 该))
        :ARG2 (s10lx / 落地-00
            :ARG1 s10tr
            :polarity -
            :place (s10bc / province :name (s10bn / name :op1 "卑诗省"))
            :temporal (s10qy / 两年
                :quant 2
                :unit (s10qn / 年)))
        :aspect state)
    :op4 (s10gd / 维持-01
        :ARG0 s10w
        :ARG1 (s10ux / 地位
            :poss s10w
            :mod (s10oy / 唯一)
            :mod (s10cn / 中文电视台))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11c / company
        :name (s11cn / name :op1 "新" :op2 "时代" :op3 "集团")
        :part-of (s11gp / person :name (s11gn / name :op1 "冯永发")))
    :ARG1 (s11b / 收购-01
        :ARG0 s11c
        :ARG1 (s11a2 / 资产
            :poss (s11zh / 中文电视台))
        :temporal (s11d / date-entity :year 1992)
        :aspect performance)
    :cost (s11cc / monetary-quantity :quant 9250000 :unit (s11cu / 加元))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12ap / 批准-01
        :ARG0 (s12crtc / government-organization :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12tx / 交易
            :quant 2)
        :temporal (s12d / date-entity :year 1993 :month 10)
        :aspect performance)
    :op2 (s12cg / 改组-01
        :ARG1 (s12lc / 牌照
            :mod (s12rg / 地区性))
        :ARG2 (s12cc / 城市电视-00)
        :temporal (s12f / 随后)
        :aspect performance)
    :op3 (s12ct / 改组-01
        :ARG1 (s12nl / 牌照
            :mod (s12nq / 全国性))
        :ARG2 (s12ns / 新 时代 电视)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x / 限于-00
        :ARG1 s13c
        :place (s13bp / province :name (s13bn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s13b / 广播-01
        :ARG0 s13c
        :medium (s13lg / language :name (s13ln / name :op1 "粤语"))
        :aspect state)
    :op3 (s13s / 开始-01
        :ARG1 (s13bs / 播放-01
            :ARG0 s13c
            :ARG1 (s13tv / 节目
                :mod (s13az / 亚洲 :ARG1-of (s13ty / 电视 :aspect state))))
        :aspect performance)
    :op4 (s13bu / 制作-01
        :ARG0 s13c
        :ARG1 (s13ln2 / 节目 :mod (s13bz / 本地) :quant (s13sx / 一些))
        :concession-of? (s13bb / 但))
    :op5 (s13zd / but-91
        :ARG1 s13bu
        :ARG2 s13x))

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14c2 / company :name (s14n / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14s / 售予-00
        :ARG0 s14c2
        :ARG1 s14c
        :ARG2 (s14lx / company
            :name (s14ln / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :temporal (s14d / date-entity :year 1995)
    :purpose (s14fz / 发展-01
        :ARG0 s14c2
        :ARG1 (s14nt / 电视
            :mod (s14nx / 新 时代))
        :aspect process)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15lx / company :name (s15ln / name :op1 "罗渣士"))
        :ARG1 (s15tr / 转型-01
            :ARG1 s15c
            :ARG2 (s15gb / 地面 :mod (s15bj / 广播))
            :ARG3 (s15ct / 有线 :mod (s15tv / 电视台)))
        :temporal (s15tp / 当时)
        :aspect process)
    :op2 (s15jr / 加入-02
        :ARG0 s15lx
        :ARG1 (s15yy / 电视节目
            :quant 11
            :unit (s15z / 种)
            :mod (s15lg / 语言))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 改变-01
        :ARG0 s16c2
        :ARG1 (s16cc / 初衷)
        :temporal (s16hl / 后来)
        :aspect performance)
    :op2 (s16bt / 表示-01
        :ARG0 s16c2
        :ARG1 (s16ac / 放弃-01
            :ARG0 s16c2
            :polarity -
            :ARG1 (s16lc / 牌照
                :poss s16cy))
        :ARG2 (s16hc / 听证会)
        :aspect performance)
    :op3 (s16cz / 告吹-01
        :ARG0 (s16pl / 计划)
        :temporal (s16cs / 因此)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17c / 增加-01
        :ARG0 (s17mi / 移民
            :ARG0-of (s17cs / 操-01 :ARG1 (s17pt / 普通话)))
        :ARG1 (s17pm / 移民)
        :aspect performance)
    :op2 (s17r / 改革-01
        :ARG1 s17cx
        :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
        :aspect performance)
    :op3 (s17t / 转型-01
        :ARG1 s17cx
        :ARG2 (s17ch / 频道
            :mod (s17q / 全)
            :mod (s17pt2 / 普通话))
        :aspect performance)
    :op4 (s17ob / 转移-01
        :ARG1 (s17aud / 对象
            :ARG1-of (s17bt2 / 讲-01 :ARG1 (s17ht / 粤语) :ARG0 (s17hk / 移民)))
        :ARG2 (s17mz / 移民
            :ARG1-of (s17bt3 / 讲-01 :ARG1 (s17pt3 / 普通话)))
        :aspect performance)
    :op5 (s17gb / 播放-01
        :ARG0 s17cx
        :ARG1 (s17tv / 节目
            :ARG1-of (s17zk / 制作-01 :ARG0 (s17tvs / 电视台 :mod (s17cn / 中国 大陆 和 台湾)))) 
        :aspect habitual))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18t / 顶替-01
        :ARG0 (s18ntv / company :name (s18nn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18mk / 电视市场
            :mod (s18hk / 移民
                :mod (s18gn / 粤语)))
        :aspect performance)
    :op2 (s18d / 掉往-00
        :ARG1 (s18sb / 节目
            :mod (s18xa / 小部分)
            :poss (s18ay / company :name (s18an / name :op1 "亚洲" :op2 "电视")))
        :ARG2 (s18ntv2 / company :name (s18nn2 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 s19c
    :ARG1 (s19l / 牌照
        :poss s19c
        :ARG1-of (s19x / 改为-01
            :ARG1 s19l2
            :ARG2 (s19n / 全国性 收费 电视)))
    :ARG2 (s19k / government-organization :name (s19k2 / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 获批-00
        :ARG1 (s20l / 申请-01
            :ARG1 s20c
            :ARG2 (s20k / government-organization :name (s20k2 / name :op1 "CRTC")))
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20c2 / 开始-01
        :ARG0 s20c
        :ARG1 (s20bc / 播放-01
            :ARG0 s20c
            :scope (s20nat / 全国))
        :temporal (s20sa / 同年 :mod (s20qu / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG0 s21t
        :ARG1 (s21hq / 总部
            :mod (s21ww / 加西)
            :mod (s21wv / 温哥华))
        :ARG2 (s21cs / 商场
            :name (s21cn / name :op1 "列治文" :op2 "时代坊"))
        :source (s21ob / 旧址
            :place (s21bw / street :name (s21bwn / name :op1 "百老汇" :op2 "西街")))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21j / 采用-01
        :ARG0 s21t
        :ARG1 (s21sc / 摄影 :mod (s21dy / 数码制式 ))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 申请-01
    :ARG0 s22c
    :ARG1 (s22ch / 创办-01
        :ARG0 s22c
        :ARG1 (s22ct / 频道
            :quant 1
            :unit (s22u / 条)
            :mod (s22nat / 全国性)
            :ARG1-of (s22cf / 收费-01 :aspect state)))
    :ARG2 (s22k / government-organization :name (s22kn / name :op1 "CRTC"))
    :manner (s22nm / 名义-00 :ARG1 (s22tv / 频道 :name (s22tn / name :op1 "Talentvision" :op2 "II")))
    :temporal (s22d / date-entity :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23ap / 获批-00
        :ARG1 (s23ch / 申请-01)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :op2 (s23x / 启播-00
        :ARG1 s23t
        :polarity -
        :aspect performance)
    :op3 (s23t2 / but-91
        :ARG1 s23x
        :ARG2 s23ap))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 申请-01
        :ARG0 (s24n / company :name (s24n2 / name :op1 "新" :op2 "时代"))
        :ARG1 (s24tv / 频道 :name (s24tn / name :op1 "Talentvision" :op2 "II"))
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24c / 获批-00
        :ARG1 s24b
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24k / 启播-00
        :ARG1 (s24ch / 频道 :name (s24cn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 播放-01
    :ARG0 s25c
    :ARG1 (s25tv / 电视剧
        :quant 3
        :unit (s25u / 套))
    :mod (s25h / 重点)
    :frequency (s25f / 每天)
    :temporal (s25n / 现时)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26a / 播放-01
    :ARG0 (s26cu / 电视剧
        :mod (s26d / 该)
        :quant 3)
    :ARG1 (s26sc / 覆盖-01
        :ARG0 s26cu
        :ARG2 s25c
        :ARG1 (s26w / 两岸 :mod (s26ne / 东西)))
    :frequency (s26ct / 两次)
    :purpose (s26yy / 迎合-01
        :ARG1 (s26ob / 观众
            :mod (s26tz / 不同 时区))
        :aspect process)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27ab / 购入-01
        :ARG0 s27c
        :ARG1 (s27tv / 节目
            :mod (s27ft / 电视)
            :source (s27hw / place :name (s27hn / name :op1 "海外")))
        :aspect performance)
    :op2 (s27yo / 有-01
        :ARG0 s27c
        :ARG1 (s27zi / 节目
            :mod (s27zk / 自制)
            :mod (s27tv2 / 电视))
        :aspect state)
    :op3 (s27ml / 满足-01
        :ARG1 s27zi
        :ARG2 (s27tl / 条款
            :mod (s27bd / 本地)
            :ARG1-of (s27ds / 定下-01 :ARG0 (s27crtc / government-organization :name (s27cn / name :op1 "CRTC")))
            :ARG2-of (s27mc / 制作-01))
        :aspect process))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG0 s28c
        :ARG1 (s28ns / 节目
            :mod (s28zx / 自制)
            :mod (s28xw / 新闻)
            :name (s28ms / name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》"))
        :temporal (s28ev / 每晚 :mod (s28tm / 7 : 30))
        :aspect habitual)
    :op2 (s28dl / 长度
        :ARG1-of (s28rs / 节目)
        :quant 1
        :unit (s28hr / 小时)
        :temporal (s28wd / 工作日))
    :op3 (s28wk / 回放-01
        :ARG0 s28c
        :ARG1 s28ns
        :temporal (s28ww / 当晚 :mod (s28nt / 11 : 30))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29z / 制作-01
        :ARG0 (s29pz / 节目)
        :ARG1 (s29tv / 节目 :name (s29tn / name :op1 "晚间" :op2 "新闻"))
        :location (s29sx / 直播室
            :place (s29sn / place :name (s29sn2 / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29zh / 担任-01
        :ARG0 (s29zj / person :name (s29zjn / name :op1 "邱荣"))
        :ARG1 (s29zk / 主播)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30g / 引入-01
        :ARG0 s30c
        :ARG1 (s30xw / 新闻节目
            :poss (s30zh / company :name (s30zn / name :op1 "中国" :op2 "中央" :op3 "电视台")))
        :instrument (s30sat / 卫星 :mod 技术)
        :aspect performance)
    :op2 (s30bc / 播出-01
        :ARG1 s30xw
        :temporal (s30sh / 下列时间)
        :aspect habitual)
    :op3 (s30zx / 自制-00
        :ARG0 s30c
        :ARG1 (s30qt / 节目
            :mod (s30qh / 其它)
            :mod (s30zq / 种类))
        :aspect habitual)
    :op4 (s30bc2 / 包括-01
        :ARG0 s30qt
        :ARG1 (s30ld / and
            :op1 (s30p1 / 节目 :name (s30p1n / name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》"))
            :op2 (s30p2 / 节目 :name (s30p2n / name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》"))
            :op3 (s30p3 / 节目 :name (s30p3n / name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》")))
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31k / 介乎-01
        :ARG0 (s31sl / 时段 :poss s31c)
        :ARG1 (s31ls / and
            :op1 (s31t1 / 时间 :name (s31tn1 / name :op1 "10 : 00"))
            :op2 (s31t2 / 时间 :name (s31tn2 / name :op1 "12 : 00")))
        :mod (s31kr / 韩语 节目)
        :aspect state)
    :op2 (s31vn / 介乎-01
        :ARG0 (s31vs / 节目 :mod (s31vt / 越南语))
        :ARG1 (s31vl / and
            :op1 (s31v1 / 时间 :name (s31vn1 / name :op1 "01 : 30"))
            :op2 (s31v2 / 时间 :name (s31vn2 / name :op1 "04 : 00")))
        :aspect state)
    :op3 (s31b / 播放-01
        :ARG0 s31vs
        :temporal (s31vt2 / 时间)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1a)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3sy)
               (document-creation-time :overlap s4a)
               (document-creation-time :overlap s5a)
               (document-creation-time :before s6cr)
               (s6d :overlap s6get)
               (document-creation-time :before s8cx)
               (s8d :overlap s8cx)
               (document-creation-time :before s9ap)
               (s9d1 :overlap s9ap)
               (s9ap :after s9gr)
               (s9d2 :overlap s9gr)
               (s11a :before s12ap)
               (s12ap :after s11a)
               (s14a :after s15p)
               (s19a :after s20b)
               (s20b :after s22a)
               (s22a :after s23ap)
               (s23ap :after s24b)
               (s24b :after s24c))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1i)
            (author :full-affirmative s2i)
            (author :full-affirmative s2h)
            (author :full-affirmative s2sy)
            (author :full-affirmative s3sy)
            (author :full-affirmative s3p1)
            (author :full-affirmative s3p2)
            (author :full-affirmative s4d)
            (author :full-negative s4s)
            (author :neutral-affirmative s5b)
            (author :full-affirmative s6cr)
            (author :full-affirmative s6get)
            (author :neutral-negative s8f)
            (author :full-negative s8f)
            (author :full-affirmative s8cx)
            (author :full-affirmative s9ap)
            (author :full-affirmative s9gr)
            (author :full-affirmative s10b)
            (author :full-affirmative s10ad)
            (author :full-negative s10lx)
            (author :full-affirmative s11a)
            (author :full-affirmative s12ap)
            (author :full-affirmative s14a)
            (author :full-affirmative s15p)
            (author :full-affirmative s16x)
            (author :full-negative s16ac)
            (author :full-affirmative s19a)
            (author :full-affirmative s20b)
            (author :full-affirmative s22a)
            (author :full-negative s23x)
            (author :full-affirmative s24b)
            (author :full-affirmative s25a)
            (author :full-affirmative s26a)
            (author :full-affirmative s27ab)
            (author :full-affirmative s28p)
            (author :full-affirmative s29z)
            (author :full-affirmative s30g)
            (author :full-affirmative s31k))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5w :same-entity s6w)
            (s6w :same-entity s7w)
            (s5c :same-entity s8t)
            (s8t :same-entity s12c)
            (s12c :same-entity s13c)
            (s13c :same-entity s14c)
            (s14c :same-entity s15c)
            (s15c :same-entity s16c)
            (s16c :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22c :same-entity s23t)
            (s23t :same-entity s25c)
            (s25c :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s19apply :same-event s20apply)
            (s22apply :same-event s23ap)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :place (s1k / country :name (s1kn / name :op1 "加拿大"))
            :quant 1
            :unit (s1u / 间)
            :mod (s1f / 收费-01 :aspect state))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1pt / 普通话)
        :temporal (s1sh / 时段 :quant (s1d / 大部分))
        :aspect habitual)
    :op3 (s1se / 设-01
        :ARG0 s1c
        :ARG1 (s1sh2 / 时段
            :mod (s1j / 节目
                :mod (s1ha / and
                    :op1 (s1kor / 韩语)
                    :op2 (s1vie / 越南语))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东
            :possessor (s2t / company
                :name (s2tn / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s2dg / have-degree-91
                :ARG2 (s2da / 大)
                :ARG3 (s2mz / 最)))
        :ARG2 (s2g / company
            :name (s2gn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :part-of (s2gp / company
                :name (s2gpn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2s / 设-01
        :ARG1 (s2hq / 总部 :possessor s2t)
        :ARG3 (s2lz / city
            :name (s2lzn / name :op1 "列治文")
            :part-of (s2gw / local-region
                :name (s2gwn / name :op1 "大" :op2 "温哥华")
                :part-of (s2bc / province :name (s2bcn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2sy / 设有-01
        :ARG0 s2t
        :ARG1 (s2fb / 分部)
        :ARG2 (s2lzs / city
            :name (s2lzsn / name :op1 "列治文山"))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3sy / 设有-01
        :ARG0 (s3t / company
            :name (s3tn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s3ch / 频道 :quant 2 :unit (s3u / 条))
        :aspect state)
    :op2 (s3id / identity-91
        :ARG1 s3ch
        :ARG2 (s3and / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :ARG1-of (s3p1 / 播放-01
                    :manner (s3sd / 标清)
                    :aspect habitual))
            :op2 (s3cc / company
                :name (s3ccn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3p2 / 播放-01
                    :manner (s3hd / 高清)
                    :aspect habitual))))
    :op3 (s3ke / 可-02
        :ARG1 (s3rc / 接收-01
            :ARG0 (s3qz / thing :refer-person 3rd)
            :ARG1 s3m
            :place (s3qg / 全国)
            :instrument (s3and2 / and
                :op1 (s3yx / 有线 电视)
                :op2 (s3kd / 宽带 电视)
                :op3 (s3wx / 卫星 电视))
            :aspect habitual)
        :aspect state)
    :op4 (s3p3 / 播放-01
        :ARG0 (s3xt / 系统
            :poss (s3bel / company :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3cq / 初期 :mod (s3qb / 启播-00 :aspect performance))
        :aspect performance))

Note: the last two blocks of sentence 3 are kept as written. The `:poss` role and the `启播-00` node are in the spec, but this sentence may need further review.

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4c / 频道
            :quant 2
            :unit (s4u / 条)
            :part-of (s4t / company
                :name (s4tn / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4mc / 频道
            :mod (s4zh / 主)
            :part-of (s4x / company
                :name (s4xn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4c
        :instrument (s4sig / 讯号 :mod (s4one / 同一))
        :place (s4qg / 全国)
        :manner (s4gz / 各自)
        :aspect habitual)
    :op3 (s4s / 设-01
        :polarity -
        :ARG0 s4t
        :ARG1 (s4and / and
            :op1 (s4ed / 版 :mod (s4jd / 加东))
            :op2 (s4wd / 版 :mod (s4jx / 加西)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 追溯-03
    :ARG1 (s5h / 历史
        :possessor (s5t / company
            :name (s5tn / name :op1 "城市" :op2 "电视")))
    :ARG2 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5v / city :name (s5vn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6pn / name :op1 "刘天均"))
        :ARG1 s6t
        :aspect performance)
    :op2 (s6c / 发放-01
        :ARG0 (s6cr / 视讯 委员会
            :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "（" :op5 "CRTC" :op6 "）"))
        :ARG1 (s6li / 牌照
            :mod (s6dq / 地区性
                :ARG1-of (s6sh / 收费-01)))
        :temporal (s6y / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启播-00
        :temporal (s6ts / 同年)
        :aspect performance))

Note: "该台" in sentence 6 is written here as the node `s6t`, which is not yet defined in this graph. Define it at its first use before submitting.

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 限于
        :ARG1 (s7w / company
            :name (s7wn / name :op1 "世界" :op2 "电视"))
        :ARG2 (s7bc / province :name (s7bcn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7sv / 服务-01
        :ARG0 s7w
        :ARG1 (s7mi / 少数 族裔 社群
            :mod (s7sh / 省内))
        :instrument (s7lang / and
            :op1 (s7y / 粤语)
            :op2 (s7g / 国语)
            :op3 (s7p / 旁遮普语))
        :aspect habitual)
    :op3 (s7sd / 设-01
        :ARG0 s7w
        :ARG1 (s7hq / 总部)
        :ARG3 (s7st / 街 :name (s7stn / name :op1 "甘比" :op2 "街"))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8f / 允许-01
        :ARG0 (s8o / thing :refer-person 3rd)
        :ARG1 (s8w / company :name (s8wn / name :op1 "世界" :op2 "电视"))
        :ARG2 (s8b / 播放-01
            :ARG1 (s8ad / 广告)
            :polarity -
            :aspect habitual)
        :polarity -
        :temporal (s8y / date-entity :year 1992)
        :aspect state)
    :op2 (s8in / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8hu / 定义 户 收费)
        :aspect state)
    :op3 (s8l / 取消-01
        :ARG0 (s8x / 限制-01 :ARG1 s8f)
        :temporal (s8yr / date-entity :year 1992)
        :aspect performance))

Note: sentence 8 has the `:ARG1` of `允许-01` wrongly set. Correct it to the actual argument structure when reviewing.

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 申请-01
        :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9ntnl / 全国性
                :mod (s9zh / 中文 电视)))
        :ARG2 (s9crtc / 视讯 委员会 :name (s9cn / name :op1 "CRTC"))
        :temporal (s9y / date-entity :year 1983)
        :aspect performance)
    :op2 (s9c / 批予-00
        :ARG0 (s9dg / 当局)
        :ARG1 (s9lc / 牌照)
        :ARG2 (s9zj / individual-person :name (s9zjn / name :op1 "章建国"))
        :temporal (s9y2 / date-entity :year 1984)
        :aspect performance)
    :op3 (s9cr / 创办-01
        :ARG0 s9zj
        :ARG1 (s9cz / company
            :name (s9czn / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司"))
        :location? (s9dl / 多伦多)
        :aspect performance))

Note: `:location?` in sentence 9 is an invalid role. Replace it with `:place (s9dl / city :name (s9dln / name :op1 "多伦多"))` before submitting.

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 认为-02
        :ARG0 (s10dg / 当局)
        :ARG1 (s10wv / 温哥华 地区)
        :ARG2 (s10kn / 难以 支持)
        :aspect state)
    :op2 (s10c / 加入-02
        :ARG0 (s10dg2 / 当局)
        :ARG1 (s10tl / 条款)
        :ARG2 (s10zz / company :name (s10zzn / name :op1 "中文" :op2 "电视"))
        :aspect performance)
    :op3 (s10l / 限制-01
        :ARG0 s10tl
        :ARG1 (s10sw / company :name (s10swn / name :op1 "世界" :op2 "电视"))
        :ARG2 (s10ld / 落地-00
            :polarity -
            :aspect state)
        :aspect state)
    :op4 (s10m / 维持-01
        :ARG0 s10sw
        :ARG1 (s10tt / 地位
            :mod (s10tw / 唯一)
            :part-of (s10tz / 中文 电视台))
        :aspect state))

Note: 落地-00 needs a PropBank check, and 难以 支持 is not yet a valid node. Review sentence 10 before submitting.

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 宣布-01
        :ARG0 (s11p / 新 时代 集团
            :name (s11pn / name :op1 "新" :op2 "时代" :op3 "集团"))
        :ARG1 (s11c / 斥资-01
            :ARG0 s11p
            :ARG1 (s11acq / 收购-01
                :ARG0 s11p
                :ARG1 (s11zz / company :name (s11zzn / name :op1 "中文" :op2 "电视"))
                :aspect performance)
            :ARG2 (s11mon / monetary-quantity :quant 9250000 :unit (s11mu / 加元))
            :aspect performance)
        :temporal (s11y / date-entity :year 1992)
        :aspect performance)
    :op2 (s11d / 收购-01
        :ARG0 s11p
        :ARG1 (s11gd / company :name (s11gdn / name :op1 "国泰" :op2 "电视"))
        :ARG2 (s11mon2 / monetary-quantity :quant 3800000 :unit (s11mu2 / 元))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 批准-01
        :ARG0 (s12c / 方 :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12d / 交易
            :quant 2
            :unit (s12u / 项))
        :temporal (s12y / date-entity :year 1993 :month 10)
        :aspect performance)
    :op2 (s12e / 进行-04
        :ARG1 (s12f / 改组-01
            :ARG1 (s12g / company :name (s12gn / name :op1 "两台"))
            :aspect performance)
        :aspect performance)
    :op3 (s12h / 改组-01
        :ARG1 (s12i / 牌照
            :mod (s12j / 地区性)
            :part-of (s12k / company :name (s12kn / name :op1 "国泰" :op2 "电视")))
        :ARG2 (s12l / company :name (s12ln / name :op1 "城市" :op2 "电视"))
        :aspect performance)
    :op4 (s12m / 改组-01
        :ARG1 (s12n / 牌照
            :mod (s12o / 全国性)
            :part-of (s12p / company :name (s12pn / name :op1 "中文" :op2 "电视")))
        :ARG2 (s12q / company :name (s12qn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect performance))

Note: `改组-01` has no ARG0 here. Check the structure of sentence 12 before submitting.

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 限于
        :ARG1 (s13c / company :name (s13cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s13d / province :name (s13dn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s13e / 服务-01
        :ARG0 s13c
        :ARG1 (s13f / 语言)
        :instrument (s13g / and
            :op1 (s13h / 粤语)
            :op2 (s13i / 普通话))
        :aspect habitual)
    :op3 (s13j / 开始-01
        :ARG0 s13c
        :ARG1 (s13k / 播放-01
            :ARG0 s13c
            :ARG1 (s13l / 节目
                :mod (s13m / 亚洲 电视))
            :aspect habitual)
        :aspect performance)
    :op4 (s13n / 制作-01
        :ARG0 s13c
        :ARG1 (s13o / 节目 :mod (s13p / 本地))
        :aspect habitual)
    :polarity- (s13q / 节目 :ARG1-of? )
)

Note: the `:polarity-` on `s13a` and the trailing `(s13q …)` line are invalid. Remove them, and attach 但 (contrast) to `s13n` with `but-91` before submitting sentence 13.

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14c / company :name (s14cn / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14b / 售予-00
        :ARG0 s14c
        :ARG1 (s14d / company :name (s14dn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14e / company :name (s14en / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect performance)
    :temporal (s14f / date-entity :year 1995)
    :purpose (s14g / 发展-01
        :ARG1 (s14h / company :name (s14hn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect process)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 计划-01
        :ARG0 (s15c / company :name (s15cn / name :op1 "罗渣士"))
        :ARG1 (s15d / 转型-01
            :ARG1 (s15e / 之 :refer-person 3rd)
            :ARG2 (s15f / 频道 :mod (s15g / 地面 广播))
            :ARG3 (s15h / 有线 电视 台)
            :temporal (s15i / 当时)
            :aspect process)
        :aspect state)
    :op2 (s15j / 加入-02
        :ARG0 s15c
        :ARG1 (s15k / 电视节目
            :quant 11
            :unit (s15l / 种)
            :mod (s15m / 语言))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 改变-01
        :ARG0 (s16c / company :name (s16cn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16d / 初衷)
        :temporal (s16e / 后来)
        :aspect performance)
    :op2 (s16f / 表示-01
        :ARG0 s16c
        :ARG1 (s16g / 放弃-01
            :ARG0 s16c
            :ARG1 (s16h / 牌照
                :part-of (s16i / company :name (s16in / name :op1 "城市" :op2 "电视")))
            :polarity -
            :aspect state)
        :ARG2 (s16j / 听证会
            :name (s16jn / name :op1 "CRTC" :op2 "听证会"))
        :aspect performance)
    :op3 (s16k / 告吹-01
        :ARG0 (s16l / 计划)
        :cause (s16m / 放弃-01 :ARG0 s16c)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 增加-01
        :ARG0 (s17c / 移民)
        :ARG1 (s17d / 移民
            :mod (s17e / and
                :op1 (s17f / 中国)
                :op2 (s17g / 台湾)))
        :aspect process)
    :op2 (s17h / 改革-01
        :ARG0 (s17i / company :name (s17in / name :op1 "城市" :op2 "电视"))
        :ARG1 (s17j / 转型-01
            :ARG1 s17i
            :ARG2 (s17k / 频道 :mod (s17l / 全 普通话))
            :temporal (s17m / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :aspect performance)
    :op3 (s17n / 转移-01
        :ARG1 (s17o / 对象 :mod (s17p / 讲 粤语 的 香港 移民))
        :ARG2 (s17q / 讲 普通话 的 中国 移民 和 台湾 移民)
        :aspect performance)
    :op4 (s17r / 改为-01
        :ARG0 s17i
        :ARG1 (s17s / 播放-01
            :ARG0 s17i
            :ARG1 (s17t / 节目 :mod (s17u / 中国 大陆 和 台湾 电视台 制作))
            :aspect habitual)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 顶替-01
        :ARG0 (s18c / company :name (s18cn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18d / 电视 市场 :mod (s18e / 粤语 香港 移民))
        :aspect performance)
    :op2 (s18f / 掉-01
        :ARG0 (s18g / 节目 :mod (s18h / 小 部分))
        :ARG1 (s18i / 节目 :mod (s18j / 香港 亚洲 电视))
        :ARG3 (s18k / company :name (s18kn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19b / company :name (s19bn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19c / 改为-01
        :ARG1 (s19d / 牌照 :mod (s19e / 地区性 收费 电视))
        :ARG2 (s19f / 牌照 :mod (s19g / 全国性 收费 电视))
        :aspect performance)
    :ARG2 (s19h / 视讯 委员会 :name (s19hn / name :op1 "CRTC"))
    :temporal (s19i / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 获批-00
        :ARG1 (s20c / 申请 :ARG1-of s20a)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20e / 开始-01
        :ARG0 (s20f / company :name (s20fn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20g / 播放-01
            :ARG0 s20f
            :place (s20h / 全国)
            :aspect performance)
        :temporal (s20i / date-entity :year 2001 :season 秋季)
        :mod (s20j / 亦)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 迁至-01
        :ARG0 (s21c / company :name (s21cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s21d / 总部
            :mod (s21e / 加西 温哥华)
            :possessor s21c)
        :ARG2 (s21f / 商场 :name (s21fn / name :op1 "列治文" :op2 "时代坊"))
        :ARG3 (s21g / 旧址 :location (s21h / 百老汇 西街))
        :temporal (s21i / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21j / 采用-01
        :ARG0 s21c
        :ARG1 (s21k / 摄影 用具 :mod (s21l / 数码制式))
        :aspect performance))

Note: `:location` in sentence 21 is not a valid role (use `:place`), and `:location` also appears in the sentence-21 `s21g` node. Fix before submitting.

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 申请-01
        :ARG0 (s22c / company :name (s22cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22d / 创办-01
            :ARG0 s22c
            :ARG1 (s22e / 频道
                :quant 1
                :unit (s22f / 条)
                :mod (s22g / 全国性 收费 电视))
            :aspect performance)
        :ARG2 (s22h / 视讯 委员会 :name (s22hn / name :op1 "CRTC"))
        :manner (s22i / 名义
            :ARG1-of (s22j / identity-91
                :ARG2 (s22k / company :name (s22kn / name :op1 "Talentvision" :op2 "II")))
            :aspect state)
        :temporal (s22l / date-entity :year 2008)
        :aspect performance)
    :op2 (s22m / 播放-01
        :ARG0 s22c
        :ARG1 (s22n / 节目 :mod (s22o / 普通话))
        :mod (s22p / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 申请-01
        :ARG1 (s23c / 申请
            :ARG1-of (s23d / 获批-00))
        :temporal (s23e / date-entity :year 2009)
        :aspect performance)
    :op2 (s23f / 启播-00
        :ARG0 (s23g / company :name (s23gn / name :op1 "城市" :op2 "电视"))
        :polarity -
        :mod (s23h / 一直)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 申请-01
        :ARG0 (s24c / company :name (s24cn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24d / 创办-01
            :ARG1 (s24e / 频道 :name (s24en / name :op1 "Talentvision" :op2 "II"))
            :aspect performance)
        :temporal (s24f / date-entity :year 2012 :month 6)
        :mod (s24g / 重新)
        :aspect performance)
    :op2 (s24h / 获批-00
        :ARG1 (s24i / 申请)
        :temporal (s24j / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24k / 启播-00
        :ARG0 s24c
        :ARG1 (s24l / 频道 :name (s24ln / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :temporal (s24m / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 播放-01
        :ARG0 (s25c / company :name (s25cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s25d / 电视剧
            :quant 3
            :unit (s25e / 套))
        :frequency (s25f / 每天)
        :mod (s25g / 重点)
        :temporal (s25h / 现时)
        :aspect habitual)
    :op2 (s25i / 购自-01
        :ARG0 s25d
        :ARG1 (s25j / and
            :op1 (s25k / 中国 大陆)
            :op2 (s25l / 台湾))
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 配合-01
        :ARG0 (s26c / thing :refer-number singular)
        :ARG1 (s26d / 覆盖-01
            :ARG0 (s26e / 单一 讯号)
            :ARG1 (s26f / and
                :op1 (s26g / 东岸)
                :op2 (s26h / 西岸))
            :aspect state)
        :aspect performance)
    :op2 (s26i / 播放-01
        :ARG0 (s26j / 电视剧 :quant (s26k / 三))
        :frequency (s26l / 每天)
        :quant 2
        :aspect habitual)
    :op3 (s26m / 迎合-01
        :ARG0 s26j
        :ARG1 (s26n / 观众 :mod (s26o / 不同 时区))
        :aspect process))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / 购入-01
        :ARG0 (s27c / company :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27d / 节目 :mod (s27e / 电视))
        :place (s27f / 海外)
        :aspect performance)
    :op2 (s27g / 有-01
        :ARG0 s27c
        :ARG1 (s27h / 节目 :mod (s27i / 自制 电视))
        :aspect state)
    :op3 (s27j / 满足-01
        :ARG0 s27h
        :ARG2 (s27k / 条款
            :mod (s27l / 本地 制作)
            :ARG1-of (s27m / 定下-01 :ARG0 (s27n / 条款 :name (s27nn / name :op1 "CRTC"))))
        :aspect process))

Note: `有-01` is not valid under the spec (use `have-91` or `exist-91`). Replace it, and fix the `s27g` node, before submitting.

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG0 (s28c / company :name (s28cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s28d / 新闻 节目
            :name (s28dn / name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》"))
        :temporal (s28e / date-entity :dayperiod 晚)
        :time (s28f / 7:30)
        :aspect habitual)
    :op2 (s28g / 播放-01
        :ARG1 s28d
        :temporal (s28h / 当晚)
        :time (s28i / 11:30)
        :aspect habitual))

Note: the `:time` role in sentence 28 is not allowed (use a `date-entity` with `:time`). Fix this before submitting.

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 制作-01
        :ARG0 (s29c / 节目)
        :place (s29d / 直播室 :name (s29dn / name :op1 "列治文" :op2 "时代坊"))
        :aspect performance)
    :op2 (s29e / 担任-01
        :ARG0 (s29f / and
            :op1 (s29g / 邱荣)
            :op2 (s29h / 叶一滔)
            :op3 (s29i / 成松子))
        :ARG1 (s29j / 主播)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 引入-01
        :ARG0 (s30c / company :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30d / and
            :op1 (s30e / 新闻节目 :name (s30en / name :op1 "中国" :op2 "中央" :op3 "电视台"))
            :op2 (s30f / 新闻节目 :name (s30fn / name :op1 "台湾" :op2 "TVBS")))
        :instrument (s30g / 卫星 技术)
        :aspect performance)
    :op2 (s30h / 播出-01
        :ARG0 s30c
        :ARG1 s30d
        :aspect habitual)
    :op3 (s30i / 包括-01
        :ARG0 (s30j / 节目)
        :ARG1 (s30k / and
            :op1 (s30l / 节目 :name (s30ln / name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》"))
            :op2 (s30m / 节目 :name (s30mn / name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》"))
            :op3 (s30n / 节目 :name (s30nn / name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》")))
        :aspect state))

Note: sentence 30 is incomplete. The clause on 自制 其它 种类 的 节目 and the list 《枫华博览》 《都市有约》 《新枫采》 《家国纵横》 《两岸三地加国情》 are not yet written. Add them before submitting.

# ::snt 31
# sentence level graph:
(s31a / 介乎-01
    :ARG0 (s31b / 时段 :mod (s31c / 韩语 节目))
    :ARG1 (s31d / and
        :op1 (s31e / time-entity 10:00)
        :op2 (s31f / time-entity 12:00))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3id)
               (s5a :before s6b)
               (s6b :before s9a)
               (s9b :before s10b)
               (s11b :before s12b)
               (s12b :before s14a)
               (s14a :before s15b)
               (s15b :before s16b)
               (s16b :before s17b)
               (s17h :before s19a)
               (s19a :before s20a)
               (s20a :before s22b)
               (s22b :before s24b)
               (s24b :before s25a)
               (s25a :before s28a)
               (s28a :before s29a)
               (s29a :before s30a)
               (s30a :before s31a))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1f)
            (author :full-affirmative s1b)
            (author :full-affirmative s1se)
            (author :full-affirmative s2i)
            (author :full-affirmative s2s)
            (author :full-affirmative s2sy)
            (author :full-affirmative s3sy)
            (author :full-affirmative s3id)
            (author :full-affirmative s3p1)
            (author :full-affirmative s3p2)
            (author :full-affirmative s3rc)
            (author :full-affirmative s3p3)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4s)
            (author :full-affirmative s5a)
            (author :full-affirmative s6a)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6q)
            (author :full-affirmative s7sv)
            (author :full-affirmative s7sd)
            (author :full-affirmative s8f)
            (author :full-negative s8b)
            (author :full-affirmative s8in)
            (author :full-affirmative s8l)
            (author :full-affirmative s9b)
            (author :full-affirmative s9c)
            (author :full-affirmative s9cr)
            (author :full-affirmative s10b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10l)
            (author :full-affirmative s10m)
            (author :full-affirmative s11b)
            (author :full-affirmative s11c)
            (author :full-affirmative s11acq)
            (author :full-affirmative s11d)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12h)
            (author :full-affirmative s12m)
            (author :full-affirmative s14a)
            (author :full-affirmative s15b)
            (author :full-affirmative s15d)
            (author :full-affirmative s15j)
            (author :full-affirmative s16b)
            (author :full-affirmative s16f)
            (author :full-negative s16g)
            (author :full-affirmative s17b)
            (author :full-affirmative s17h)
            (author :full-affirmative s17n)
            (author :full-affirmative s17r)
            (author :full-affirmative s18b)
            (author :full-affirmative s18f)
            (author :full-affirmative s19a)
            (author :full-affirmative s19c)
            (author :full-affirmative s20b)
            (author :full-affirmative s20e)
            (author :full-affirmative s21b)
            (author :full-affirmative s21j)
            (author :full-affirmative s22b)
            (author :full-affirmative s22d)
            (author :full-affirmative s22m)
            (author :full-affirmative s23b)
            (author :full-affirmative s23f)
            (author :full-affirmative s24b)
            (author :full-affirmative s24k)
            (author :full-affirmative s25b)
            (author :full-affirmative s25i)
            (author :full-affirmative s26b)
            (author :full-affirmative s26i)
            (author :full-affirmative s26m)
            (author :full-affirmative s27b)
            (author :full-affirmative s27j)
            (author :full-affirmative s28b)
            (author :full-affirmative s28g)
            (author :full-affirmative s29b)
            (author :full-affirmative s29e)
            (author :full-affirmative s30b)
            (author :full-affirmative s30h)
            (author :full-affirmative s30i)
            (author :full-affirmative s31a))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4t)
            (s4t :same-entity s5t)
            (s5w :same-entity s7w)
            (s7w :same-entity s8w)
            (s8w :same-entity s9w)
            (s9w :same-entity s10sw)
            (s9cz :same-entity s10zz)
            (s10zz :same-entity s11zz)
            (s11p :same-entity s12q)
            (s12l :same-entity s13c)
            (s13c :same-entity s14d)
            (s14d :same-entity s17i)
            (s17i :same-entity s19b)
            (s19b :same-entity s20f)
            (s20f :same-entity s21c)
            (s21c :same-entity s22c)
            (s22c :same-entity s23g)
            (s23g :same-entity s24l)
            (s24l :same-entity s25c)
            (s25c :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s29a)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i2 / identity-91
        :ARG1 (s1c / company
            :name (s1n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s1x / 电视台
            :mod (s1x2 / 收费-01
                :aspect state)
            :quant 1
            :unit (s1x3 / 间)
            :place (s1c2 / country
                :name (s1n2 / name
                    :op1 "加拿大")))
        :aspect state)
    :op2 (s1x4 / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name
                :op1 "普通话"))
        :temporal (s1x10 / 时段
            :mod (s1x11 / 大部分))
        :aspect habitual)
    :op3 (s1x5 / 设-01
        :ARG1 (s1a2 / and
            :op1 (s1x6 / 时段
                :mod (s1x7 / 节目)
                :medium (s1l2 / language
                    :name (s1n4 / name
                        :op1 "韩语")))
            :op2 (s1x8 / 时段
                :mod (s1x9 / 节目)
                :medium (s1l3 / language
                    :name (s1n5 / name
                        :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i2 / identity-91
        :ARG1 (s2x / 股东
            :ARG2-of (s2h2 / have-org-role-91
                :ARG1 (s2x3 / 台
                    :mod (s2x4 / 该)))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2x2 / 大)
                :ARG3 (s2x9 / 最)))
        :ARG2 (s2c / company
            :name (s2n / name
                :op1 "新"
                :op2 "时代"
                :op3 "传媒"
                :op4 "集团")
            :ARG1-of (s2i3 / identity-91
                :ARG2 (s2x10 / 公司
                    :mod (s2x11 / 子)
                    :part (s2c5 / company
                        :name (s2n9 / name
                            :op1 "新"
                            :op2 "时代"
                            :op3 "集团")))))
        :aspect state)
    :op2 (s2x5 / 设-01
        :ARG1 (s2x6 / 总部)
        :ARG3 (s2c3 / city
            :name (s2n3 / name
                :op1 "列治文")
            :part-of (s2l / local-region
                :name (s2n4 / name
                    :op1 "大"
                    :op2 "温哥华"
                    :op3 "地区")
                :part-of (s2p / province
                    :name (s2n7 / name
                        :op1 "卑诗省"))))
        :aspect performance)
    :op3 (s2x7 / 设-01
        :ARG1 (s2x8 / 分部)
        :ARG3 (s2c4 / city
            :name (s2n5 / name
                :op1 "列治文山")
            :part-of (s2l2 / local-region
                :name (s2n6 / name
                    :op1 "大"
                    :op2 "多伦多"
                    :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2n8 / name
                        :op1 "安大略省"))))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 设有-01
        :ARG0 (s3x3 / 台
            :mod (s3x4 / 该))
        :ARG1 (s3x5 / 频道
            :quant 2
            :unit (s3x6 / 条)
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3a2 / and
                    :op1 (s3x12 / 频道
                        :mod (s3x13 / 主)
                        :ARG1-of (s3i5 / identity-91
                            :ARG2 (s3x11 / 台
                                :ord (s3o2 / ordinal-entity
                                    :value 1)))
                        :ARG0-of (s3x9 / 播放-01
                            :manner (s3x10 / 标清)
                            :aspect habitual))
                    :op2 (s3b2 / broadcast-program
                        :name (s3n / name
                            :op1 "城市"
                            :op2 "2"
                            :op3 "高清"
                            :op4 "台")
                        :ARG0-of (s3x7 / 播放-01
                            :aspect habitual
                            :manner (s3x8 / 高清))))
                :aspect state))
        :temporal (s3x2 / 现时)
        :aspect state)
    :op2 (s3x14 / 接收-01
        :ARG1 s3x12
        :place (s3x15 / 全国)
        :medium (s3o / or
            :op1 (s3x16 / 电视
                :mod (s3x17 / 有线))
            :op2 (s3x18 / 电视
                :mod (s3x19 / 宽带))
            :op3 (s3x20 / 电视
                :mod (s3x21 / 卫星)))
        :aspect habitual)
    :op3 (s3x22 / 播放-01
        :ARG1 s3b2
        :temporal (s3x23 / 初期
            :op1 (s3x24 / 启-01
                :ARG1 (s3x29 / 播-01
                    :aspect habitual)
                :aspect performance))
        :medium (s3x25 / 系统
            :mod (s3x26 / 电视
                :mod (s3x27 / 宽带))
            :possessor (s3x28 / 公司
                :name (s3n2 / name
                    :op1 "贝尔")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 不同-01
        :ARG0 (s4a2 / and
            :op1 (s4x5 / 频道
                :part (s4c / company
                    :name (s4n / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "电视"))
                :mod (s4x6 / 主)
                :ARG1-of (s4i3 / identity-91
                    :ARG2 (s4x4 / 姊妹台
                        :possessor s4c2)))
            :op2 (s4x7 / 频道
                :quant 2
                :unit (s4x8 / 条)
                :part-of (s4c2 / company
                    :name (s4n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :aspect state)
    :op2 (s4x2 / 播放-01
        :ARG0 s4x7
        :place (s4x9 / 全国)
        :medium (s4x10 / 讯号
            :mod (s4x11 / 同一))
        :aspect habitual)
    :op3 (s4x3 / 设-01
        :ARG0 s4x7
        :ARG1 (s4a3 / and
            :op1 (s4x12 / 版
                :mod (s4c3 / country-region
                    :name (s4n3 / name
                        :op1 "加东")))
            :op2 (s4x13 / 版
                :mod (s4c4 / country-region
                    :name (s4n4 / name
                        :op1 "加西"))))
        :aspect state
        :polarity -))

# ::snt 5
# sentence level graph:
(s5x / 追溯-02
    :ARG0 (s5x2 / 历史
        :mod (s5c / company
            :name (s5n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s5c2 / company
        :name (s5n3 / name
            :op1 "世界"
            :op2 "电视")
        :mod (s5c3 / city
            :name (s5n2 / name
                :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 创办-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "刘天均"))
        :ARG1 (s6x2 / 台
            :mod (s6x3 / 该))
        :aspect performance)
    :op2 (s6x4 / 获-01
        :ARG0 s6x2
        :ARG1 (s6x5 / 牌照
            :mod (s6x6 / 电视
                :mod (s6x7 / 收费))
            :mod (s6x8 / 地区性)
            :ARG1-of (s6x9 / 发放-01
                :ARG0 (s6g / government-organization
                    :name (s6n2 / name
                        :op1 "加拿大"
                        :op2 "视讯"
                        :op3 "委员会")
                    :ARG1-of (s6i3 / identity-91
                        :ARG2 (s6o2 / organization
                            :name (s6n3 / name
                                :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6d / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6x10 / 启-02
        :ARG0 s6x2
        :ARG1 (s6x11 / 播-01
            :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7x4 / 广播-01
            :ARG0 (s7c / company
                :name (s7n / name
                    :op1 "世界"
                    :op2 "电视"))
            :aspect habitual)
        :ARG1 (s7p / province
            :name (s7n2 / name
                :op1 "卑诗省"))
        :aspect state)
    :op2 (s7x2 / 服务-01
        :ARG0 s7c
        :ARG1 (s7x5 / 社群
            :part (s7x6 / 族裔
                :mod (s7x7 / 少数))
            :place (s7x8 / 省内))
        :medium (s7x9 / 语言
            :ARG2-of (s7i2 / include-91
                :ARG1 (s7a2 / and
                    :op1 (s7l / language
                        :name (s7n3 / name
                            :op1 "粤语"))
                    :op2 (s7l2 / language
                        :name (s7n4 / name
                            :op1 "国语"))
                    :op3 (s7l3 / language
                        :name (s7n5 / name
                            :op1 "旁遮普语"))
                    :op4 (s7x10 / 等))))
        :aspect habitual)
    :op3 (s7x3 / 设-01
        :ARG1 (s7x11 / 总部)
        :ARG3 (s7r / road
            :name (s7n6 / name
                :op1 "甘比街")
            :place (s7c2 / city
                :name (s7n7 / name
                    :op1 "温哥华"
                    :op2 "市")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 允许-01
        :ARG1 (s8x2 / 台
            :mod (s8x3 / 该))
        :ARG2 (s8x4 / 播放-01
            :ARG0 s8x2
            :ARG1 (s8x5 / 广告)
            :aspect process)
        :polarity -
        :temporal (s8x6 / 当年)
        :aspect state)
    :op2 (s8x7 / 来自-01
        :ARG0 (s8x8 / 收入)
        :ARG1 (s8x9 / 收费-01
            :ARG3 (s8x10 / 定义户))
        :aspect state)
    :op3 (s8x11 / 取消-01
        :ARG1 (s8x12 / 限制
            :mod (s8x13 / 此))
        :temporal (s8d / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 申请-01
        :ARG0 (s9c / company
            :name (s9n / name
                :op1 "世界"
                :op2 "电视"))
        :ARG1 (s9x2 / 牌照
            :mod (s9x3 / 电视
                :medium (s9l2 / language
                    :name (s9n2 / name
                        :op1 "中文"))
                :ARG0-of (s9x16 / 收费-01))
            :mod (s9x8 / 全国性))
        :ARG2 (s9g / government-organization
            :name (s9n3 / name
                :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9x6 / 批-01
        :ARG0 (s9x7 / 当局)
        :ARG1 (s9x4 / 予-01
            :ARG0 s9x7
            :ARG1 (s9x5 / 牌照
                :mod (s9x9 / 此))
            :ARG2 (s9c2 / company
                :name (s9n4 / name
                    :op1 "加拿大"
                    :op2 "中文"
                    :op3 "电视"
                    :op4 "有限"
                    :op5 "公司")
                :ARG1-of (s9x10 / 创办-01
                    :ARG0 (s9i2 / individual-person
                        :name (s9n6 / name
                            :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-91
                            :ARG2 (s9i3 / individual-person
                                :name (s9n7 / name
                                    :op1 "章小蕙"))
                            :ARG3 (s9x11 / 父)))
                    :place (s9p / province
                        :name (s9n5 / name
                            :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9x13 / 简称-01
                    :ARG2 (s9n8 / name
                        :op1 (s9x14 / 中文)
                        :op2 (s9x15 / 电视))
                    :aspect state))
            :temporal (s9d2 / date-entity
                :year (s9x12 / 1984))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10a2 / and
        :op1 (s10x13 / 加入-02
            :ARG0 s10x12
            :ARG1 (s10x14 / 条款)
            :ARG2 (s10x15 / 牌照
                :mod (s10x16 / 电视
                    :medium (s10l4 / language
                        :name (s10n5 / name
                            :op1 "中文"))))
            :aspect performance)
        :op2 (s10x18 / 限制-02
            :ARG0 s10x12
            :ARG1 s10c
            :ARG2 (s10x20 / 落地-01
                :ARG0 s10c
                :place (s10p / province
                    :name (s10n6 / name
                        :op1 "卑诗省"))
                :aspect performance
                :range (s10x24 / 内
                    :op1 (s10t / temporal-quantity
                        :quant 2
                        :unit (s10x25 / 年))))
            :aspect state)
        :ARG2-of (s10h2 / have-reason-91
            :ARG1 (s10x7 / 维持-01
                :ARG1 (s10c2 / company
                    :name (s10n7 / name
                        :op1 "世界"
                        :op2 "电视"))
                :ARG2 (s10x10 / 地位
                    :mod (s10x11 / 电视台
                        :medium (s10l3 / language
                            :name (s10n4 / name
                                :op1 "中文"))
                        :mod (s10x17 / 唯一)
                        :place (s10x21 / 省内))
                    :possessor s10c)
                :aspect activity)))
    :ARG2 (s10a / and
        :op1 (s10x8 / 见-01
            :ARG0 (s10x12 / 当局)
            :ARG1 (s10x9 / 处于-01
                :ARG0 (s10c / company
                    :name (s10n3 / name
                        :op1 "加拿大"
                        :op2 "中文"
                        :op3 "电视"
                        :op4 "广播"))
                :ARG1 (s10x22 / 阶段
                    :temporal-of (s10x23 / 起步-01
                        :ARG0 s10c
                        :aspect state))
                :aspect state)
            :aspect state)
        :op2 (s10x / 认为-01
            :ARG0 s10x12
            :ARG1 (s10x2 / 支持-01
                :ARG0 (s10l / local-region
                    :name (s10n2 / name
                        :op1 "温哥华"
                        :op2 "地区"))
                :ARG1 (s10x3 / 电视台
                    :ARG0-of (s10x4 / 竞争-01
                        :mod (s10x5 / 相互)
                        :aspect endeavor)
                    :unit (s10x6 / 间)
                    :quant 2
                    :medium (s10l2 / language
                        :name (s10n / name
                            :op1 "中文")))
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11a2 / and
        :op1 (s11c / company
            :name (s11n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "集团")
            :mod (s11x2 / 旗下)
            :possessor (s11i2 / individual-person
                :name (s11n2 / name
                    :op1 "冯永发")
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11x3 / 商人
                        :mod (s11x4 / 华裔)
                        :place (s11c2 / city
                            :name (s11n / name
                                :op1 "温哥华"))))))
        :op2 (s11c5 / company
            :name (s11n6 / name
                :op1 "电视"
                :op2 "广播"
                :op3 "国际"
                :op4 "有限"
                :op5 "公司")))
    :ARG1 (s11a / and
        :op1 (s11x5 / 斥资-01
            :ARG1 (s11x7 / 收购-01
                :ARG1 (s11x8 / 资产
                    :possessor (s11c3 / company
                        :name (s11n4 / name
                            :op1 "中文"
                            :op2 "电视")))
                :aspect process)
            :ARG2 (s11m / monetary-quantity
                :unit (s11x6 / 加元)
                :quant 9250000)
            :aspect performance)
        :op2 (s11x9 / 收购-01
            :ARG1 (s11c4 / company
                :name (s11n5 / name
                    :op1 "国泰"
                    :op2 "电视"))
            :aspect performance
            :temporal (s11x10 / 同时)
            :instrument (s11m2 / monetary-quantity
                :quant 3800000)))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x5 / 批准-01
        :ARG0 (s12g / government-organization
            :name (s12n / name
                :op1 "CRTC"))
        :ARG1 (s12x2 / 交易
            :unit (s12x3 / 项)
            :quant 2)
        :mod (s12x4 / 分别)
        :temporal (s12a2 / and
            :op1 (s12d2 / date-entity
                :month 10
                :year 1993)
            :op2 (s12d / date-entity
                :month 12
                :year 1993))
        :aspect performance)
    :op2 (s12x6 / 改组-01
        :ARG0 (s12x9 / 台
            :quant 2)
        :temporal (s12x7 / 随后)
        :mod (s12x8 / 亦)
        :aspect performance)
    :op3 (s12x10 / 改组-01
        :ARG1 (s12x11 / 牌照
            :mod (s12x12 / 电视)
            :mod (s12x13 / 地区性)
            :ARG0-of (s12x14 / 属-02
                :ARG1 (s12c / company
                    :name (s12n2 / name
                        :op1 "国泰"
                        :op2 "电视"))
                :mod (s12x15 / 原)
                :aspect state))
        :aspect performance
        :end-state (s12c3 / company
            :name (s12n4 / name
                :op1 "城市"
                :op2 "电视")))
    :op4 (s12x16 / 改组-01
        :ARG1 (s12x17 / 牌照
            :mod (s12x18 / 电视)
            :mod (s12x19 / 全国性)
            :ARG0-of (s12x20 / 属-02
                :ARG1 (s12c2 / company
                    :name (s12n3 / name
                        :op1 "中文"
                        :op2 "电视"))
                :mod (s12x21 / 原)
                :aspect state))
        :end-state (s12c4 / company
            :name (s12n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x19 / 继续-01
        :ARG1 (s13x20 / 限于-02
            :ARG0 (s13c3 / company
                :name (s13n5 / name
                    :op1 "城市"
                    :op2 "电视"))
            :ARG1 (s13x5 / 以内
                :op1 (s13p / province
                    :name (s13n2 / name
                        :op1 "卑诗省")))
            :ARG2 (s13x21 / 广播-01
                :ARG0 s13c3
                :aspect habitual)
            :aspect state)
        :aspect state
        :temporal (s13x17 / 后
            :op1 (s13x18 / 改组-01
                :aspect performance)))
    :op2 (s13i2 / identity-91
        :ARG1 (s13x2 / 语言
            :medium-of (s13x6 / 服务-01
                :aspect habitual)
            :mod (s13x7 / 主要))
        :ARG2 (s13a2 / and
            :op1 (s13l / language
                :name (s13n3 / name
                    :op1 "粤语"))
            :op2 (s13l2 / language
                :name (s13n / name
                    :op1 "普通话")))
        :aspect state)
    :op3 (s13x9 / 开始-01
        :ARG0 (s13c / company)
        :ARG1 (s13x10 / 播放-01
            :ARG0 s13c
            :ARG1 (s13x11 / 节目
                :possessor (s13c2 / company
                    :name (s13n4 / name
                        :op1 "亚洲"
                        :op2 "电视")))
            :aspect habitual)
        :aspect state)
    :op4 (s13b / but-91
        :ARG1 (s13x12 / 制作-01
            :ARG0 s13c
            :ARG1 (s13x14 / 节目
                :place (s13x15 / 本地)
                :quant (s13x16 / 一些))
            :mod (s13x13 / 也)
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 计划-01
    :ARG0 (s14c3 / company
        :name (s14n3 / name
            :op1 "新"
            :op2 "时代集团"))
    :ARG1 (s14x2 / 售-01
        :ARG0 s14c3
        :ARG1 (s14c / company
            :name (s14n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s14c2 / company
            :name (s14n2 / name
                :op1 "罗渣士"
                :op2 "通讯"
                :op3 "集团"))
        :aspect process)
    :temporal (s14d / date-entity
        :year 1995)
    :aspect endeavor
    :purpose (s14x5 / 发展-05
        :ARG0 s14c3
        :ARG1 (s14c4 / company
            :name (s14n4 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect process
        :manner (s14x4 / 集中)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 计划-01
        :ARG0 (s15c / company
            :name (s15n / name
                :op1 "罗渣士"))
        :ARG1 (s15a2 / and
            :op1 (s15x7 / 转型-01
                :ARG0 (s15t / thing
                    :refer-person 3rd
                    :refer-number singular)
                :source (s15x11 / 电视台
                    :mod (s15x12 / 有线))
                :end-state (s15x8 / 频道
                    :mod (s15x9 / 广播
                        :mod (s15x10 / 地面)))
                :aspect process)
            :op2 (s15x2 / 加入-02
                :ARG0 s15c
                :ARG2 (s15x3 / 节目
                    :medium (s15x4 / 语言
                        :unit (s15x5 / 种)
                        :quant 11)
                    :mod (s15x6 / 电视))
                :aspect process))
        :aspect endeavor
        :temporal (s15x13 / 当时)))

# ::snt 16
# sentence level graph:
(s16h / have-reason-91
    :ARG1 (s16x9 / 告吹-00
        :ARG0 (s16x10 / 计划)
        :aspect state)
    :ARG2 (s16a / and
        :op1 (s16x / 改变-01
            :ARG0 (s16c / company
                :name (s16n / name
                    :op1 "新"
                    :op2 "时代"))
            :ARG1 (s16x2 / 初衷)
            :temporal (s16x3 / 后来)
            :aspect performance)
        :op2 (s16x4 / 表示-01
            :ARG0 s16c
            :ARG1 (s16x5 / 无意-01
                :ARG0 s16c
                :ARG1 (s16x6 / 放弃-01
                    :ARG0 s16c
                    :ARG1 (s16x7 / 牌照
                        :possessor (s16c2 / company
                            :name (s16n2 / name
                                :op1 "城市"
                                :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16x8 / 听证会
                :place (s16g / government-organization
                    :name (s16n3 / name
                        :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17x6 / 改革-01
            :ARG1 (s17c3 / company
                :name (s17n4 / name
                    :op1 "城市"
                    :op2 "电视"))
            :mod (s17x10 / 再度)
            :aspect performance)
        :op2 (s17x7 / 转型-01
            :ARG0 s17c3
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :end-state (s17x11 / 频道
                :quant 1
                :unit (s17x12 / 个)
                :mod (s17x13 / 全)
                :medium (s17l2 / language
                    :name (s17n5 / name
                        :op1 "普通话")))
            :aspect performance)
        :op3 (s17x8 / 转移-01
            :ARG1 (s17x14 / 对象)
            :ARG2 (s17x15 / 移民
                :mod (s17c4 / country-region
                    :name (s17n6 / name
                        :op1 "香港"))
                :ARG0-of (s17x16 / 讲-01
                    :ARG1 (s17l3 / language
                        :name (s17n7 / name
                            :op1 "粤语"))
                    :aspect state))
            :ARG3 (s17a4 / and
                :op1 (s17x17 / 移民
                    :mod (s17c5 / country
                        :name (s17n8 / name
                            :op1 "中国")))
                :op2 (s17x18 / 移民
                    :mod (s17c6 / country-region
                        :name (s17n9 / name
                            :op1 "台湾")))
                :ARG0-of (s17x19 / 讲-01
                    :ARG1 (s17l4 / language
                        :name (s17n10 / name
                            :op1 "普通话"))
                    :aspect state))
            :aspect performance)
        :op4 (s17x9 / 改为-01
            :ARG2 (s17x20 / 播放-01
                :ARG1 (s17x21 / 节目
                    :ARG1-of (s17x22 / 制作-01
                        :ARG0 (s17a5 / and
                            :op1 (s17x23 / 电视台
                                :place (s17c7 / country-region
                                    :name (s17n11 / name
                                        :op1 "中国"
                                        :op2 "大陆")))
                            :op2 (s17x24 / 电视台
                                :place (s17c8 / country-region
                                    :name (s17n12 / name
                                        :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17x / 增加-01
        :ARG1 (s17x3 / 移民
            :ARG0-of (s17a2 / and)
            :ARG0-of (s17x5 / 操-01
                :ARG1 (s17l / language
                    :name (s17n / name
                        :op1 "普通话"))
                :reason (s17x4 / 来自-01
                    :ARG0 s17x3
                    :ARG1 (s17a3 / and
                        :op1 (s17c / country
                            :name (s17n2 / name
                                :op1 "中国"))
                        :op2 (s17c2 / country-region
                            :name (s17n3 / name
                                :op1 "台湾")))
                    :aspect state)
                :aspect state))
        :manner (s17x2 / 逐渐)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 顶替-01
        :ARG1 (s18c / company
            :name (s18n / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :ARG2 (s18x3 / 市场
            :mod (s18x4 / 电视)
            :mod (s18x5 / 移民
                :mod (s18c2 / city
                    :name (s18n2 / name
                        :op1 "香港"))
                :medium (s18l / language
                    :name (s18n3 / name
                        :op1 "粤语"))))
        :aspect performance)
    :op2 (s18x2 / 调往-01
        :ARG1 (s18x6 / 节目
            :quant (s18x7 / 部分
                :mod (s18x8 / 小))
            :possessor (s18c3 / company
                :name (s18n4 / name
                    :op1 "香港"
                    :op2 "亚洲"
                    :op3 "电视")))
        :ARG2 (s18c4 / company
            :name (s18n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG0-of (s18x10 / 播放-01
                :ARG1 s18x6
                :aspect habitual))
        :mod (s18x9 / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19x / 申请-01
    :ARG0 (s19c / company
        :name (s19n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s19x2 / 改为-01
        :ARG1 (s19x9 / 牌照
            :possessor s19c)
        :ARG2 (s19x4 / 牌照
            :mod (s19x5 / 电视
                :place (s19x6 / 全国性)
                :mod (s19x7 / 收费)))
        :aspect process
        :source (s19x8 / 电视
            :place (s19x10 / 地区性)
            :mod (s19x11 / 收费)))
    :ARG2 (s19g / government-organization
        :name (s19n2 / name
            :op1 "CRTC")
        :ARG2 (s19x3 / 牌照))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x2 / 批-01
        :ARG1 (s20x3 / 申请)
        :aspect performance
        :temporal (s20d / date-entity
            :month 5
            :year 2001))
    :op2 (s20x4 / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s20x5 / 播放-01
            :ARG0 s20c
            :place (s20x6 / 全国)
            :aspect habitual)
        :mod (s20x7 / 亦)
        :temporal (s20d2 / date-entity
            :year 2001
            :season (s20x8 / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 迁至-01
        :ARG1 (s21x2 / 总部
            :place (s21c / city
                :name (s21n / name
                    :op1 "温哥华")
                :place (s21c2 / country-region
                    :name (s21n2 / name
                        :op1 "加西")))
            :possessor (s21x3 / 该台))
        :ARG2 (s21b / building
            :name (s21n4 / name
                :op1 "列治文"
                :op2 "时代坊"
                :op3 "商场"))
        :companion (s21c3 / company
            :name (s21n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG1-of (s21x4 / 属-02
                :ARG0 (s21c4 / company
                    :name (s21n5 / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "集团"))
                :aspect state
                :mod (s21x5 / 同)))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :source (s21x6 / 旧址
            :place (s21r / road
                :name (s21n6 / name
                    :op1 "百老汇"
                    :op2 "西街")
                :place (s21c5 / city
                    :name (s21n7 / name
                        :op1 "温哥华"
                        :op2 "市"))))
        :aspect performance)
    :op2 (s21x7 / 采用-01
        :ARG1 (s21x8 / 用具
            :instrument-of (s21x9 / 摄影)
            :mod (s21x10 / 数码制式))
        :mod (s21x11 / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 申请-01
    :ARG0 (s22c / company
        :name (s22n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s22x4 / 创办-01
        :ARG1 (s22x5 / 频道
            :mod (s22x6 / 电视
                :mod (s22x7 / 收费))
            :mod (s22x8 / 全国性)
            :mod (s22x9 / 另一条)
            :ARG0-of (s22x2 / 播放-01
                :ARG1 (s22x11 / 节目
                    :medium (s22l / language
                        :name (s22n4 / name
                            :op1 "普通话")))
                :aspect habitual
                :mod (s22x10 / 主要)))
        :aspect process)
    :ARG2 (s22g / government-organization
        :name (s22n2 / name
            :op1 "CRTC"))
    :aspect performance
    :mod (s22x3 / 名义
        :name (s22n / name
            :op1 (s22t / talentvision-ii)))
    :temporal (s22d / date-entity
        :year 2008))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23x2 / 批-01
        :ARG1 (s23x3 / 申请)
        :aspect performance
        :temporal (s23d / date-entity
            :year 2009)
        :mod (s23x / 曾))
    :ARG2 (s23x4 / 启-01
        :ARG0 (s23x6 / 该台)
        :ARG1 (s23x5 / 播-01
            :aspect process)
        :mod (s23x7 / 一直)
        :aspect performance
        :polarity -))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 申请-01
        :ARG0 (s24c / company
            :name (s24n2 / name
                :op1 "新"
                :op2 "时代"))
        :ARG1 (s24x2 / 创办-01
            :ARG0 s24c
            :ARG1 (s24b / broadcast-program
                :name (s24n / name
                    :op1 "Talentvision"
                    :op2 "II"))
            :aspect process)
        :temporal (s24d / date-entity
            :year 2012
            :month 6)
        :mod (s24x3 / 重新)
        :aspect performance
        :mod (s24x12 / 遂))
    :op2 (s24x13 / 批-01
        :aspect performance
        :mod (s24x6 / 再次)
        :temporal (s24d2 / date-entity
            :month 2
            :year 2013))
    :op3 (s24x7 / 启-01
        :ARG1 (s24x8 / 播-01
            :aspect habitual)
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :mod (s24x9 / 名义
            :name (s24n3 / name
                :op1 (s24x10 / 城市2)
                :op2 (s24x11 / 高清台)))
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 播放-01
    :ARG0 (s25x2 / 频道
        :mod (s25x3 / 主)
        :possessor (s25c / company
            :name (s25n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s25x6 / 电视剧
        :quant 3
        :unit (s25x7 / 套)
        :ARG1-of (s25x9 / 购自-01
            :ARG2 (s25a / and
                :op1 (s25c3 / country-region
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "大陆"))
                :op2 (s25c2 / country-region
                    :name (s25n2 / name
                        :op1 "台湾")))
            :aspect performance
            :mod (s25x10 / 主要)))
    :temporal (s25x4 / 现时)
    :frequency (s25x5 / 每天)
    :mod (s25x8 / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26x / 播放-01
    :ARG2 (s26x11 / 电视剧
        :quant 3
        :unit (s26x12 / 件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26x2 / 天)))
    :purpose (s26x3 / 配合-01
        :ARG1 (s26x4 / 该台
            :ARG0-of (s26x5 / 覆盖-01
                :ARG1 (s26x6 / 岸
                    :quant 2
                    :example (s26a / and
                        :op1 (s26x7 / 东)
                        :op2 (s26x8 / 西)))
                :medium (s26x9 / 讯号
                    :mod (s26x10 / 单一))
                :aspect state))
        :aspect performance)
    :mod (s26x13 / 亦)
    :purpose (s26x14 / 迎合-01
        :ARG1 (s26x15 / 观众
            :place (s26x16 / 时区
                :mod (s26x17 / 不同)))
        :aspect performance)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27x / 自制-01
        :ARG0 (s27c / company
            :name (s27n2 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s27x8 / 节目
            :mod (s27x9 / 电视))
        :purpose (s27x2 / 满足-01
            :ARG2 (s27x3 / 条款
                :ARG1-of (s27x4 / 定下-01
                    :ARG0 (s27g / government-organization
                        :name (s27n / name
                            :op1 "CRTC"))
                    :aspect performance)
                :mod (s27x5 / 制作-01
                    :place (s27x6 / 本地)
                    :aspect performance))
            :aspect performance)
        :mod (s27x7 / 亦)
        :aspect performance)
    :ARG2 (s27x10 / 购入-01
        :ARG1 (s27x12 / 节目
            :mod (s27x13 / 电视))
        :place (s27x11 / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 播放-01
        :ARG1 (s28s / show
            :name (s28n / name
                :op1 "晚间"
                :op2 "新闻")
            :ARG1-of (s28i4 / identity-91
                :ARG2 (s28x3 / 节目
                    :mod (s28x4 / 新闻)
                    :ARG1-of (s28x5 / 自制-01
                        :ARG0 (s28c / company
                            :name (s28n2 / name
                                :op1 "城市"
                                :op2 "电视"))
                        :aspect performance))))
        :temporal (s28x6 / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28d / date-entity
                :time (s28h / h19m30)))
        :aspect habitual)
    :op2 (s28i2 / identity-91
        :ARG1 (s28x7 / 长度
            :duration-of (s28x8 / 节目))
        :ARG2 (s28t / temporal-quantity
            :quant 1
            :unit (s28x10 / 小时))
        :temporal (s28x9 / 工作日)
        :aspect state)
    :op3 (s28i3 / identity-91
        :ARG1 s28x7
        :ARG2 (s28t2 / temporal-quantity
            :quant 0.5
            :unit (s28x11 / 小时))
        :temporal (s28x12 / 周末)
        :aspect state)
    :op4 (s28x2 / 回放-00
        :ARG1 s28s
        :temporal (s28a2 / and
            :op1 (s28d2 / date-entity
                :time (s28h2 / h23m30))
            :op2 (s28d3 / date-entity
                :weekday (s28x13 / 星期六)
                :time (s28h3 / h23m40))
            :op3 (s28d4 / date-entity
                :weekday (s28x14 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29x / 制作-01
        :ARG0 (s29x2 / 直播室
            :place (s29b / building
                :name (s29n / name
                    :op1 "时代坊")
                :place (s29c / city
                    :name (s29n2 / name
                        :op1 "列治文"))))
        :ARG1 (s29x3 / 节目)
        :aspect performance)
    :op2 (s29x4 / 担任-01
        :ARG0 (s29a2 / and
            :op1 (s29i2 / individual-person
                :name (s29n3 / name
                    :op1 "邱荣"))
            :op2 (s29i3 / individual-person
                :name (s29n4 / name
                    :op1 "叶一滔"))
            :op3 (s29i4 / individual-person
                :name (s29n5 / name
                    :op1 "成松子")))
        :ARG1 (s29x6 / 主播)
        :manner (s29x5 / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30x / 引入-01
        :ARG0 (s30c5 / company
            :name (s30n5 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s30a2 / and
            :op1 (s30x2 / 节目
                :mod (s30x3 / 新闻)
                :possessor (s30c / company
                    :name (s30n / name
                        :op1 "中央"
                        :op2 "电视台")
                    :place (s30c2 / country
                        :name (s30n2 / name
                            :op1 "中国"))))
            :op2 (s30x4 / 节目
                :mod (s30x5 / 新闻)
                :possessor (s30c3 / company
                    :name (s30n3 / name
                        :op1 "TVBS")
                    :place (s30c4 / country-region
                        :name (s30n4 / name
                            :op1 "台湾")))))
        :instrument (s30x6 / 技术
            :mod (s30x7 / 卫星))
        :mod (s30x8 / 亦)
        :aspect performance)
    :op2 (s30x9 / 自制-01
        :ARG0 s30c5
        :ARG1 (s30x10 / 节目
            :mod (s30x11 / 种类
                :mod (s30x12 / 其它))
            :ARG0-of (s30x14 / 包括-01
                :ARG1 (s30a3 / and
                    :op1 (s30b8 / broadcast-program
                        :name (s30n13 / name
                            :op1 "《"
                            :op2 "在"
                            :op3 "加"
                            :op4 "学"
                            :op5 "英语"
                            :op6 "》"))
                    :op2 (s30b7 / broadcast-program
                        :name (s30n12 / name
                            :op1 "《"
                            :op2 "城市"
                            :op3 "大"
                            :op4 "视界"
                            :op5 "》"))
                    :op3 (s30b6 / broadcast-program
                        :name (s30n11 / name
                            :op1 "《"
                            :op2 "专家"
                            :op3 "来"
                            :op4 "开讲"
                            :op5 "》"))
                    :op4 (s30b5 / broadcast-program
                        :name (s30n10 / name
                            :op1 "《"
                            :op2 "枫华"
                            :op3 "博览"
                            :op4 "》"))
                    :op5 (s30b4 / broadcast-program
                        :name (s30n9 / name
                            :op1 "《"
                            :op2 "都市"
                            :op3 "有约"
                            :op4 "》"))
                    :op6 (s30b3 / broadcast-program
                        :name (s30n8 / name
                            :op1 "《"
                            :op2 "新"
                            :op3 "枫采"
                            :op4 "》"))
                    :op7 (s30b2 / broadcast-program
                        :name (s30n7 / name
                            :op1 "《"
                            :op2 "家国"
                            :op3 "纵横"
                            :op4 "》"))
                    :op8 (s30b / broadcast-program
                        :name (s30n6 / name
                            :op1 "《"
                            :op2 "两岸"
                            :op3 "三地"
                            :op4 "加国"
                            :op5 "情"
                            :op6 "》")))
                :aspect state))
        :mod (s30x13 / 亦)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 介乎-01
        :ARG0 (s31x2 / 时段
            :temporal-of (s31x3 / 节目
                :medium (s31l / language
                    :name (s31n / name
                        :op1 "韩语"))
                :possessor (s31c / company
                    :name (s31n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :ARG1 (s31r / range
            :op1 (s31d / date-entity
                :time (s31h / h10m00))
            :op2 (s31d2 / date-entity
                :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31x4 / 介乎-01
        :ARG0 (s31x5 / 节目
            :ARG1-of (s31x6 / 播放-01
                :aspect habitual)
            :medium (s31l2 / language
                :name (s31n3 / name
                    :op1 "越南语")))
        :ARG1 (s31r2 / range
            :op1 (s31d4 / date-entity
                :time (s31h3 / h01m30))
            :op2 (s31d3 / date-entity
                :time (s31h4 / h04m00))))
    :aspect state)

# document level relations:
(d / document
    :temporal ((s1i2 :overlap s1x2)
        (s1x2 :overlap s1x4)
        (s1x4 :overlap s1x5)
        (document-creation-time :overlap s1i2)
        (s1i2 :overlap s2i2)
        (s2i2 :overlap s2x5)
        (s2x5 :overlap s2x7)
        (document-creation-time :overlap s2i2)
        (document-creation-time :before s3x)
        (s3x :overlap s3x9)
        (s3x :overlap s3x7)
        (s3x :overlap s3x14)
        (s3x14 :before s3x22)
        (s3x22 :overlap s3x24)
        (s3x24 :overlap s3x29)
        (document-creation-time :overlap s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x3)
        (document-creation-time :overlap s5x)
        (document-creation-time :before s6x)
        (s6x :after s6x4)
        (s6d :overlap s6x4)
        (s6x4 :overlap s6x10)
        (s6d :overlap s6x10)
        (s6x10 :overlap s6x11)
        (document-creation-time :overlap s6d)
        (document-creation-time :before s7x)
        (s7x :overlap s7x4)
        (s7x :overlap s7x2)
        (s7x2 :overlap s7x3)
        (s8x6 :after s8d)
        (s6d :overlap s8x6)
        (document-creation-time :before s8x6)
        (s8x6 :overlap s8x)
        (s8x :overlap s8x4)
        (s8x :overlap s8x7)
        (s8d :overlap s8x11)
        (document-creation-time :before s8d)
        (s9d :overlap s9x)
        (s9d2 :overlap s9x6)
        (s9x6 :overlap s9x4)
        (s9x4 :before s9x10)
        (s9x4 :overlap s9x13)
        (document-creation-time :before s9d)
        (document-creation-time :before s10x13)
        (s10x13 :overlap s10x18)
        (s10x18 :overlap s10x20)
        (s10x20 :overlap s10x7)
        (s10x13 :before s10x8)
        (s10x8 :overlap s10x9)
        (s10x9 :overlap s10x23)
        (s10x8 :overlap s10x)
        (s10x :overlap s10x2)
        (s10x2 :overlap s10x4)
        (s11x :overlap s11x5)
        (s11x5 :overlap s11x7)
        (s11x :overlap s11x9)
        (s12a2 :overlap s12x5)
        (s12x5 :after s12x6)
        (s12x6 :overlap s12x10)
        (s12x6 :overlap s12x16)
        (document-creation-time :before s12d)
        (document-creation-time :before s12d2)
        (s13x19 :overlap s13x20)
        (s13x19 :before s13x18)
        (s13x19 :overlap s13i2)
        (s13i2 :overlap s13x6)
        (s13i2 :overlap s13x9)
        (s13x9 :overlap s13x10)
        (s13x9 :overlap s13x12)
        (s14d :overlap s14x)
        (s14x :overlap s14x2)
        (s14x2 :overlap s14x5)
        (document-creation-time :before s14d)
        (s14x :overlap s15x)
        (s15x :overlap s15x7)
        (s15x :overlap s15x2)
        (s14d :overlap s15x13)
        (s15x :after s16x9)
        (s16x9 :before s16x)
        (s16x :overlap s16x4)
        (s16x4 :overlap s16x5)
        (s16x5 :overlap s16x6)
        (document-creation-time :before s17d)
        (s17x6 :overlap s17x7)
        (s17x7 :overlap s17d)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x16)
        (s17x8 :overlap s17x19)
        (s17x8 :overlap s17x9)
        (s17x9 :overlap s17x20)
        (s17x20 :before s17x22)
        (s17x9 :before s17x)
        (s17x :overlap s17x5)
        (s17x :overlap s17x4)
        (s18x :overlap s18x2)
        (s18x2 :overlap s18x10)
        (s19d :overlap s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s19d)
        (s20d :overlap s20x2)
        (s20d2 :overlap s20x4)
        (s20x4 :overlap s20x5)
        (document-creation-time :before s20d)
        (s21d :overlap s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (document-creation-time :before s21d)
        (s22d :overlap s22x)
        (s22x :overlap s22x2)
        (document-creation-time :overlap s22d)
        (s23d :overlap s23x2)
        (s23x2 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (document-creation-time :overlap s23d)
        (s24d :overlap s24x)
        (s24x :overlap s24x2)
        (s24d2 :overlap s24x13)
        (s24d3 :overlap s24x7)
        (s24x7 :overlap s24x8)
        (document-creation-time :overlap s24d)
        (document-creation-time :depends-on s25x4)
        (s25x5 :overlap s25x)
        (s25x :before s25x9)
        (s25x :overlap s26x)
        (s26x :overlap s26x3)
        (s26x3 :overlap s26x5)
        (s26x :overlap s26x14)
        (document-creation-time :before s27x)
        (s27x :overlap s27x2)
        (s27x :overlap s27x5)
        (s27x :overlap s27x10)
        (document-creation-time :before s28x)
        (s28x :before s28x5)
        (s28x :overlap s28i2)
        (s28x :overlap s28i3)
        (s28x :overlap s28x2)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x9)
        (s30x9 :overlap s30x14)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2h)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2i2)
        (root :modal author)
        (author :full-affirmative s3x10)
        (author :full-affirmative s3x12)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x14)
        (author :full-affirmative s3x29)
        (author :full-affirmative s3x24)
        (author :full-affirmative s3x22)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x7)
        (author :full-affirmative s3i4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x2)
        (author :full-negative s4x3)
        (root :modal author)
        (author :neutral-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x10)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x11)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x2)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-negative s8x)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x11)
        (s8x2 :full-affirmative s8x)
        (s8x :unspecified s8x4)
        (author :full-negative s8x2)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x8)
        (author :full-affirmative s10x4)
        (author :partial-negative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x13)
        (author :full-negative s10x20)
        (author :partial-negative s10x7)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x9)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x5)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x16)
        (root :modal author)
        (author :full-affirmative s13x21)
        (author :full-affirmative s13x20)
        (author :full-affirmative s13x19)
        (author :full-affirmative s13x18)
        (author :full-affirmative s13x6)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x10)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x12)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (root :modal author)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x5)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (s16x10 :full-affirmative s16x5)
        (s16x5 :unspecified s16x6)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (root :modal author)
        (author :full-affirmative s17c3)
        (s17c3 :full-affirmative s17x9)
        (s17x9 :unspecified s17x20)
        (author :full-affirmative s17c3)
        (root :modal author)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x10)
        (author :full-affirmative s18x2)
        (root :modal author)
        (author :full-affirmative s19x2)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x4)
        (root :modal author)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x7)
        (root :modal author)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x6)
        (s23x6 :full-affirmative s23x4)
        (s23x4 :unspecified s23x5)
        (author :full-negative s23x6)
        (root :modal author)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (s24c :full-affirmative s24x7)
        (s24x7 :unspecified s24x8)
        (author :full-affirmative s24c)
        (root :modal author)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x10)
        (root :modal author)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x)
        (author :full-affirmative s28i2)
        (author :full-affirmative s28i3)
        (author :full-affirmative s28x2)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x14)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x6)
        (author :full-affirmative s31a))
    :coref ((s1c :same-entity s2x3)
        (s2x3 :same-entity s3x3)
        (s3x3 :same-entity s4c2)
        (s4c2 :same-entity s5c)
        (s5c :same-entity s6x2)
        (s6x2 :same-entity s7c)
        (s2p :same-entity s7p)
        (s5c3 :same-entity s7c2)
        (s8x :same-event s8x12)
        (s7c :same-entity s8x2)
        (s5c2 :same-entity s9c)
        (s9x2 :same-entity s9x5)
        (s6o2 :same-entity s9g)
        (s9g :same-entity s9x7)
        (s9c2 :same-entity s10c)
        (s9c :same-entity s10c2)
        (s9g :same-entity s10x12)
        (s5c3 :same-entity s11c2)
        (s10c :same-entity s11c3)
        (s11x4 :subset-of s12x2)
        (s11x9 :subset-of s12x2)
        (s11c2 :subset-of s12x9)
        (s11c4 :subset-of s12x9)
        (s6o2 :same-entity s12g)
        (s12x10 :same-event s13x18)
        (s12c3 :same-entity s13c3)
        (s10p :same-entity s13p)
        (s12c4 :same-entity s14c4)
        (s11c :same-entity s14c3)
        (s12c3 :same-entity s14c)
        (s14c2 :same-entity s15c)
        (s14c :same-entity s15t)
        (s14c3 :same-entity s16c)
        (s15t :same-entity s16c2)
        (s9g :same-entity s16g)
        (s16c2 :same-entity s17c3)
        (s12c4 :same-entity s18c)
        (s18c :same-entity s18c4)
        (s13c2 :same-entity s18c3)
        (s16g :same-entity s19g)
        (s16c2 :same-entity s19c)
        (s19x :same-event s20x3)
        (s19c :same-entity s20c)
        (s20c :same-entity s21x3)
        (s16c :same-entity s21c4)
        (s18c4 :same-entity s21c3)
        (s21x3 :same-entity s22c)
        (s19g :same-entity s22g)
        (s22x :same-event s23x3)
        (s22c :same-entity s23x6)
        (s21c4 :same-entity s24c)
        (s23x6 :same-entity s25c)
        (s25c :same-entity s26x4)
        (s26x4 :same-entity s27c)
        (s19g :same-entity s27g)
        (s27c :same-entity s28c)
        (s27c :same-entity s30c5)
        (s30c5 :same-entity s31c)))

### Differences between run 1 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language; 设-01 :aspect state
  you have, the gold does not: 收费-01 :ARG1 电视台; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :mod and; and :op1 language; and :op2 language; 设-01 :aspect performance
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 大; 最; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company ... (19 more)
  you have, the gold does not: 股东 :possessor 电视台; 电视台; 电视台 :mod 该; company :part company; 总部 :possessor 电视台; 设-01 :place city; city :mod local-region; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 电视台; 设有-01 :ARG1 分部; 设有-01 :place city; city :mod local-region ... (1 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 设有-01 :ARG0 台; 台; 台 :mod 该; identity-91 :ARG2 and; and :op1 频道; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :aspect habitual ... (32 more)
  you have, the gold does not: 设有-01 :ARG0 电视台; 电视台; 电视台 :mod 该; and :op2 identity-91; identity-91 :ARG2 播放-01; 播放-01 :ARG1 频道; 播放-01 :ARG1 频道; 频道; 频道 :name name; 播放-01 :aspect performance; and :op4 接收-01; 接收-01 :instrument and; and :op1 电视; and :op2 电视 ... (9 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; 频道 :unit 条; 条; company; company :name name ... (23 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 不同-01 :ARG2 频道; 频道 :part-of s4c; 播放-01 :ARG0 s4c; 播放-01 :ARG1 频道; 频道; 频道 :quant 2; 播放-01 :manner 各自; 各自; 播放-01 :instrument 讯号; 播放-01 :aspect performance; 设-01 :ARG1 版; 版 :mod 加东; 加东 ... (3 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 追溯-02; 追溯-02 :ARG0 历史; 历史 :mod company; 追溯-02 :ARG1 company; company :mod city; 追溯-02 :aspect state
  you have, the gold does not: 可-02; 可-02 :ARG1 追溯-03; 追溯-03; 追溯-03 :ARG1 历史; 历史 :possessor company; 追溯-03 :ARG2 company; company :place city; 追溯-03 :aspect state; 可-02 :aspect state
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; 创办-01 :ARG1 台; 台; 台 :mod 该; 该; and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 牌照 :mod 电视; 电视; 电视 :mod 收费 ... (22 more)
  you have, the gold does not: 创办-01 :ARG0 person; person; person :name name; 创办-01 :ARG1 s5w; and :op2 获-00; 获-00; 获-00 :ARG0 government-organization; 获-00 :ARG1 牌照; 牌照 :mod 收费-01; 收费-01; 收费-01 :aspect state; 获-00 :ARG2 s5w; 获-00 :temporal date-entity; 获-00 :aspect performance ... (6 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 广播-01 :ARG0 company; company; company :name name; name :op1 "世界"; name :op2 "电视"; 广播-01 :aspect habitual; 限于-01 :ARG1 province; name; name :op1 "卑诗省"; 限于-01 :aspect state ... (51 more)
  you have, the gold does not: 限于-00; 限于-00 :ARG1 广播-01; 广播-01 :ARG0 s7w; 广播-01 :place province; name :op1 "卑诗"; name :op2 "省"; 限于-00 :aspect state
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 允许-01 :ARG2 播放-01; 播放-01 :ARG0 台; 播放-01 :aspect process; 允许-01 :temporal 当年; 当年; and :op2 来自-01; 来自-01; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01 ... (3 more)
  you have, the gold does not: 允许-01 :ARG1 播放-01; 播放-01 :ARG0 s8t; and :op2 收入-01; 收入-01; 收入-01 :ARG1 收入; 收入-01 :source 户; 户; 定义-01 :ARG1 户; 定义-01; 收入-01 :aspect performance
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: but-91; but-91 :ARG1 申请-01; 申请-01 :ARG0 company; name :op1 "世界"; name :op2 "电视"; 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; but-91 :ARG2 批-01; 批-01; 批-01 :ARG0 当局 ... (39 more)
  you have, the gold does not: and; and :op1 申请-01; 申请-01 :ARG0 世界电视-00; 世界电视-00; 世界电视-00 :aspect state; 牌照 :mod 中文; and :op2 批予-00; 批予-00; 批予-00 :ARG0 当局; 批予-00 :ARG1 牌照; 批予-00 :temporal date-entity; 批予-00 :aspect performance; and :op3 创办-01; 创办-01 :ARG0 person ... (6 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG0 当局; 电视 :medium language; language; language :name name; name :op1 "中文"; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 ... (78 more)
  you have, the gold does not: and :op1 认为-02; 认为-02; 认为-02 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "当局"; 认为-02 :ARG1 支持-01; 支持-01 :ARG0 地区; 地区; 地区 :mod 温哥华; 竞争-01 :ARG1 电视台; 竞争-01 :aspect state; 支持-01 :aspect habitual; 认为-02 :aspect state ... (28 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and; and :op1 company; company :mod 旗下; 旗下; company :possessor individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔 ... (41 more)
  you have, the gold does not: 宣布-01 :ARG0 company; person :part company; person; person :name name; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 company; 资产 :poss 中文电视台; 中文电视台; 收购-01 :temporal date-entity; date-entity; date-entity :year 1992; 宣布-01 :cost monetary-quantity
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and; and :op1 批准-01; 批准-01; 批准-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "CRTC"; 批准-01 :ARG1 交易; 交易; 交易 :unit 项; 项; 交易 :quant 2; 批准-01 :mod 分别 ... (75 more)
  you have, the gold does not: empty
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; company; company :name name; name :op1 "城市"; name :op2 "电视"; 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 限于-02 :ARG2 广播-01; 广播-01 :ARG0 company ... (44 more)
  you have, the gold does not: and :op1 限于-00; 限于-00; 限于-00 :ARG1 s13c; 限于-00 :place province; 限于-00 :aspect state; and :op2 广播-01; 广播-01 :ARG0 s13c; 广播-01 :medium language; 广播-01 :aspect state; 播放-01 :ARG0 s13c; 节目 :mod 亚洲; 亚洲; 电视 :ARG1 亚洲; 电视 ... (9 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01; 计划-01 :ARG0 company; company; company :name name; name; name :op1 "新"; name :op2 "时代集团"; 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; company; company :name name; name ... (27 more)
  you have, the gold does not: empty
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 转型-01 :source 电视台; 电视台 :mod 有线; 转型-01 :end-state 频道; 频道; 频道 :mod 广播; 广播 :mod 地面; 转型-01 :aspect process ... (8 more)
  you have, the gold does not: 计划-01 :ARG1 转型-01; 转型-01 :ARG1 s15c; 转型-01 :ARG2 地面; 地面 :mod 广播; 转型-01 :ARG3 有线; 有线 :mod 电视台; 计划-01 :aspect process; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :quant 11; 电视节目 :unit 种; 电视节目 :mod 语言
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 改变-01 :ARG0 company; company; company :name name; name; name :op1 "新"; name :op2 "时代"; 表示-01 :ARG0 company; 表示-01 :ARG1 无意-01 ... (18 more)
  you have, the gold does not: 改变-01 :ARG0 s16c2; 表示-01 :ARG0 s16c2; 表示-01 :ARG1 放弃-01; 放弃-01 :ARG0 s16c2; 放弃-01 :polarity -; 牌照 :poss s16cy; 表示-01 :ARG2 听证会; and :op3 告吹-01; 告吹-01; 告吹-01 :ARG0 计划; 告吹-01 :temporal 因此; 因此; 告吹-01 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 改革-01; 改革-01; 改革-01 :ARG1 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 改革-01 :mod 再度; 再度; 改革-01 :aspect performance ... (126 more)
  you have, the gold does not: empty
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场; 市场 :mod 电视; 电视; 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; language; language :name name; name :op1 "粤语" ... (21 more)
  you have, the gold does not: 顶替-01 :ARG0 company; 顶替-01 :ARG1 电视市场; 电视市场; 电视市场 :mod 移民; 移民 :mod 粤语; 粤语; and :op2 掉往-00; 掉往-00; 掉往-00 :ARG1 节目; 节目 :mod 小部分; 小部分; 节目 :poss company; name :op1 "亚洲"; name :op2 "电视" ... (2 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01; 申请-01 :ARG0 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 牌照; 牌照 :possessor company; 改为-01 :ARG2 牌照; 牌照 ... (24 more)
  you have, the gold does not: empty
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: and :op1 批-01; 批-01; 批-01 :ARG1 申请; 申请; 批-01 :aspect performance; 批-01 :temporal date-entity; 开始-01 :ARG0 company; company; company :name name; name :op1 "城市"; name :op2 "电视"; 播放-01 :ARG0 company; 播放-01 :place 全国; 播放-01 :aspect habitual ... (6 more)
  you have, the gold does not: and :op1 获批-00; 获批-00; 获批-00 :ARG1 申请-01; 申请-01; 申请-01 :ARG1 s20c; 申请-01 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "CRTC"; 获批-00 :temporal date-entity; 获批-00 :aspect performance; 开始-01 :ARG0 s20c; 播放-01 :ARG0 s20c; 播放-01 :scope 全国 ... (3 more)
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city; city :name name; name :op1 "温哥华"; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; name ... (36 more)
  you have, the gold does not: 迁至-01 :ARG0 s21t; 总部 :mod 加西; 加西; 总部 :mod 温哥华; 温哥华; 迁至-01 :ARG2 商场; 商场; 商场 :name name; 旧址 :place street; street; street :name name; 采用-01 :ARG0 s21t; 采用-01 :ARG1 摄影; 摄影 :mod 数码制式
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 申请-01 :ARG0 company; company; company :name name; name :op1 "城市"; name :op2 "电视"; 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 另一条; 另一条; 播放-01 :ARG0 频道; 播放-01; 播放-01 :ARG1 节目 ... (16 more)
  you have, the gold does not: 申请-01 :ARG0 s22c; 创办-01 :ARG0 s22c; 频道 :quant 1; 频道 :unit 条; 条; 收费-01 :ARG1 频道; 收费-01; 收费-01 :aspect state; 申请-01 :manner 名义-00; 名义-00; 名义-00 :ARG1 频道; 频道; 频道 :name name; name :op1 "Talentvision" ... (1 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: but-91 :ARG1 批-01; 批-01; 批-01 :ARG1 申请; 申请; 批-01 :aspect performance; 批-01 :temporal date-entity; 批-01 :mod 曾; 曾; but-91 :ARG2 启-01; 启-01; 启-01 :ARG0 该台; 该台; 启-01 :ARG1 播-01; 播-01 ... (5 more)
  you have, the gold does not: and; and :op1 获批-00; 获批-00; 获批-00 :ARG1 申请-01; 申请-01; 获批-00 :temporal date-entity; 获批-00 :aspect performance; and :op2 启播-00; 启播-00; 启播-00 :ARG1 s23t; 启播-00 :polarity -; 启播-00 :aspect performance; and :op3 but-91; but-91 :ARG1 启播-00 ... (1 more)
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 申请-01 :ARG1 创办-01; 创办-01; 创办-01 :ARG0 company; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; 申请-01 :mod 重新; 重新; 申请-01 :mod 遂; 遂; and :op2 批-01; 批-01; 批-01 :aspect performance ... (17 more)
  you have, the gold does not: 申请-01 :ARG1 频道; 频道; 频道 :name name; and :op2 获批-00; 获批-00; 获批-00 :ARG1 申请-01; 获批-00 :temporal date-entity; 获批-00 :aspect performance; and :op3 启播-00; 启播-00; 启播-00 :ARG1 频道; 频道; 频道 :name name; name :op1 "城市" ... (5 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 播放-01 :ARG0 频道; 频道; 频道 :mod 主; 主; 频道 :possessor company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; and ... (14 more)
  you have, the gold does not: 播放-01 :ARG0 s25c
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01; 播放-01 :ARG2 电视剧; 电视剧; 电视剧 :quant 3; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天 ... (33 more)
  you have, the gold does not: empty
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; company; company :name name; name :op1 "城市"; name :op2 "电视"; 自制-01 :ARG1 节目; 自制-01 :purpose 满足-01; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance ... (7 more)
  you have, the gold does not: and; and :op1 购入-01; 购入-01 :ARG0 s27c; 节目 :source place; place; place :name name; name :op1 "海外"; and :op2 有-01; 有-01; 有-01 :ARG0 s27c; 有-01 :ARG1 节目; 节目 :mod 自制; 自制; 有-01 :aspect state ... (5 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; company; company :name name; name ... (54 more)
  you have, the gold does not: 播放-01 :ARG0 s28c; 播放-01 :ARG1 节目; 节目 :mod 自制; 自制; 节目 :name name; name :op1 "《"; name :op2 "晚间"; name :op3 "新闻"; name :op4 "》"; 播放-01 :temporal 每晚; 每晚; 每晚 :mod 7; 7; 7 : 30 ... (15 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; 担任-01 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name ... (12 more)
  you have, the gold does not: 制作-01 :ARG0 节目; 节目; 节目 :name name; name :op1 "晚间"; name :op2 "新闻"; 制作-01 :location 直播室; 直播室 :place place; place; place :name name; name :op2 "时代坊"; 制作-01 :aspect habitual; 担任-01 :ARG0 person; person; person :name name
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG0 company; name :op1 "城市"; name :op2 "电视"; 引入-01 :ARG1 and; 节目 :mod 新闻; 新闻; 节目 :possessor company; company; company :name name; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name ... (79 more)
  you have, the gold does not: 引入-01 :ARG0 s30c; 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :poss company; name :op2 "中央"; name :op3 "电视台"; 引入-01 :instrument 卫星; 卫星 :mod 技术; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 下列时间; 下列时间; 播出-01 :aspect habitual ... (12 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and; and :op1 介乎-01; 介乎-01; 介乎-01 :ARG0 时段; 时段; 节目 :temporal 时段; 节目; 节目 :medium language; language; language :name name; name; name :op1 "韩语"; 节目 :possessor company; company ... (38 more)
  you have, the gold does not: empty
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 广播-01(s1)); (author :full-affirmative 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :neutral-affirmative 接收-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (台(s2) :same-entity 台(s3)) ... (303 more)
  you have, the gold does not: (document-creation-time :overlap and(s1)); (author :full-affirmative and(s1)); (author :full-affirmative 设有-01(s2)); (company(s1) :same-entity 电视台(s2)); (document-creation-time :overlap 设有-01(s3)); (电视台(s2) :same-entity 电视台(s3)); (document-creation-time :overlap and(s4)); (document-creation-time :overlap 可-02(s5)); (author :neutral-affirmative 追溯-03(s5)); (date-entity(s6) :overlap 获-00(s6)); (author :full-affirmative 获-00(s6)); (document-creation-time :before 取消-01(s8)); (author :neutral-negative 允许-01(s8)); (document-creation-time :before 申请-01(s9)); (申请-01(s9) :after 批予-00(s9)); (date-entity(s9) :overlap 批予-00(s9)); (author :full-affirmative 批予-00(s9)); (author :full-affirmative 认为-02(s10)); (author :full-negative 落地-00(s10)); (author :full-negative 放弃-01(s16)); (author :full-affirmative 获批-00(s20)); (获批-00(s20) :after 申请-01(s22)); (申请-01(s22) :after 获批-00(s23)); (author :full-negative 启播-00(s23)); (获批-00(s23) :after 申请-01(s24)); (申请-01(s24) :after 获批-00(s24)); (author :full-affirmative 申请-01(s24))

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 广播-01 :medium language; language; language :name name; name; name :op1 "普通话"; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; language; language :name name; name; name :op1 "韩语"; and :op2 时段 ... (8 more)
  you have, the gold does not: 广播-01 :medium 普通话; 普通话; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :mod and; and :op1 韩语; 韩语; and :op2 越南语; 越南语
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; name :op3 "地区" ... (17 more)
  you have, the gold does not: 股东 :possessor company; name :op1 "城市"; name :op2 "电视"; company :part company; company; company :name name; 总部 :possessor company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and; and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 台; 台 :mod 该; 该; 设有-01 :ARG1 频道; 频道; 频道 :quant 2; 频道 :unit 条; 条; identity-91 :ARG1 频道; identity-91 ... (78 more)
  you have, the gold does not: empty
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道; and; 版 :mod country-region; country-region ... (8 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 不同-01 :ARG2 频道; company :part 频道; 播放-01 :instrument 讯号; 播放-01 :manner 各自; 各自; 设-01 :ARG0 company; 版 :mod 加东; 加东; 版 :mod 加西; 加西
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 追溯-02; 追溯-02 :ARG0 历史; 历史 :mod company; 追溯-02 :ARG1 company; company :mod city; 追溯-02 :aspect state
  you have, the gold does not: 追溯-03; 追溯-03 :ARG1 历史; 历史 :possessor company; 追溯-03 :ARG2 company; company :place city; 追溯-03 :aspect state
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and; and :op1 创办-01; 创办-01; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "刘天均"; 创办-01 :ARG1 台; 台; 台 :mod 该; 该; 创办-01 :aspect performance; and :op2 获-01 ... (39 more)
  you have, the gold does not: empty
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; company; company :name name; name; name :op1 "世界"; name :op2 "电视"; 广播-01 :aspect habitual; 限于-01 :ARG1 province; province ... (55 more)
  you have, the gold does not: empty
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: and; and :op1 允许-01; 允许-01; 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 允许-01 :ARG2 播放-01; 播放-01; 播放-01 :ARG0 台; 播放-01 :ARG1 广告; 广告; 播放-01 :aspect process; 允许-01 :polarity - ... (22 more)
  you have, the gold does not: empty
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: but-91; but-91 :ARG1 申请-01; 申请-01; 申请-01 :ARG0 company; company; company :name name; name; name :op1 "世界"; name :op2 "电视"; 申请-01 :ARG1 牌照; 牌照; 牌照 :mod 电视; 电视; 电视 :medium language ... (74 more)
  you have, the gold does not: empty
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 加入-02; 加入-02; 加入-02 :ARG0 当局; 加入-02 :ARG1 条款; 条款; 加入-02 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视; 电视 :medium language; language ... (102 more)
  you have, the gold does not: empty
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01; 宣布-01 :ARG0 and; and; and :op1 company; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "集团"; company :mod 旗下; 旗下; company :possessor individual-person; individual-person ... (59 more)
  you have, the gold does not: empty
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 批准-01 :ARG0 government-organization; government-organization; government-organization :name name; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and; and :op1 date-entity; and :op2 date-entity; date-entity; date-entity :month 12; date-entity :year 1993; and :op2 改组-01; 改组-01 :ARG0 台 ... (24 more)
  you have, the gold does not: 批准-01 :ARG0 方; 方; 方 :name name; 批准-01 :temporal date-entity; and :op2 进行-04; 进行-04; 进行-04 :ARG1 改组-01; 改组-01 :ARG1 company; name :op1 "两台"; 进行-04 :aspect performance; company :part 牌照; 改组-01 :ARG2 company; company :part 牌照; 改组-01 :ARG2 company ... (3 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and; and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 限于-02 :ARG1 以内; 以内; 以内 :op1 province ... (68 more)
  you have, the gold does not: empty
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 计划-01 :ARG1 售-01; 售-01; 售-01 :ARG0 company; 售-01 :ARG1 company; 售-01 :ARG2 company; 售-01 :aspect process; 计划-01 :aspect endeavor; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中 ... (1 more)
  you have, the gold does not: 计划-01 :ARG1 售予-00; 售予-00; 售予-00 :ARG0 company; 售予-00 :ARG1 company; 售予-00 :ARG2 company; name :op3 "集团"; 售予-00 :aspect performance; 计划-01 :purpose 发展-01; 发展-01; 发展-01 :ARG1 company; name :op2 "时代"; 发展-01 :aspect process; 计划-01 :aspect state
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and; and :op1 计划-01; 计划-01; 计划-01 :ARG0 company; company; company :name name; name; name :op1 "罗渣士"; 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; thing ... (29 more)
  you have, the gold does not: empty
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 牌照 :possessor company; 放弃-01 :aspect process; 无意-01 :aspect state; 表示-01 :place 听证会 ... (3 more)
  you have, the gold does not: 表示-01 :ARG1 放弃-01; company :part 牌照; 放弃-01 :polarity -; 放弃-01 :aspect state; 表示-01 :ARG2 听证会; 听证会 :name name; name :op2 "听证会"; and :op3 告吹-01; 告吹-01; 告吹-01 :ARG0 计划; 告吹-01 :cause 放弃-01; 放弃-01; 放弃-01 :ARG0 company; 告吹-01 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and; and :op1 改革-01; 改革-01; 改革-01 :ARG1 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 改革-01 :mod 再度; 再度; 改革-01 :aspect performance ... (126 more)
  you have, the gold does not: empty
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: and; and :op1 顶替-01; 顶替-01; 顶替-01 :ARG1 company; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "电视"; 顶替-01 :ARG2 市场; 市场; 市场 :mod 电视; 电视 ... (42 more)
  you have, the gold does not: empty
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01; 申请-01 :ARG0 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 牌照; 牌照 :possessor company; 改为-01 :ARG2 牌照; 牌照 ... (24 more)
  you have, the gold does not: empty
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: and :op1 批-01; 批-01; 批-01 :ARG1 申请; 批-01 :aspect performance; 批-01 :temporal date-entity; 播放-01 :aspect habitual; 秋季
  you have, the gold does not: and :op1 获批-00; 获批-00; 获批-00 :ARG1 申请; and :ARG1 申请; 获批-00 :temporal date-entity; 获批-00 :aspect performance; 播放-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: and; and :op1 迁至-01; 迁至-01; 迁至-01 :ARG1 总部; 总部; 总部 :place city; city; city :name name; name; name :op1 "温哥华"; city :place country-region; country-region; country-region :name name; name ... (59 more)
  you have, the gold does not: empty
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 申请-01; 申请-01 :ARG0 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 申请-01 :ARG1 创办-01; 创办-01; 创办-01 :ARG1 频道; 频道; 频道 :mod 电视; 电视; 电视 :mod 收费 ... (33 more)
  you have, the gold does not: empty
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: but-91; but-91 :ARG1 批-01; 批-01; 批-01 :ARG1 申请; 批-01 :aspect performance; 批-01 :temporal date-entity; 批-01 :mod 曾; 曾; but-91 :ARG2 启-01; 启-01; 启-01 :ARG0 该台; 该台; 启-01 :ARG1 播-01; 播-01 ... (4 more)
  you have, the gold does not: and; and :op1 申请-01; 申请-01; 申请-01 :ARG1 申请; 获批-00 :ARG1 申请; 获批-00; 申请-01 :temporal date-entity; 申请-01 :aspect performance; and :op2 启播-00; 启播-00; 启播-00 :ARG0 company; company; company :name name; name ... (5 more)
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG0 company; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; 申请-01 :mod 遂; 遂; and :op2 批-01; 批-01; 批-01 :aspect performance; 批-01 :mod 再次; 再次; 批-01 :temporal date-entity; and :op3 启-01 ... (13 more)
  you have, the gold does not: 创办-01 :ARG1 频道; 频道; 频道 :name name; 创办-01 :aspect performance; and :op2 获批-00; 获批-00; 获批-00 :ARG1 申请; 申请; 获批-00 :temporal date-entity; 获批-00 :aspect performance; and :op3 启播-00; 启播-00; 启播-00 :ARG0 company; 启播-00 :ARG1 频道 ... (8 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 播放-01; 播放-01 :ARG0 频道; 频道; 频道 :mod 主; 主; 频道 :possessor company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 播放-01 :ARG1 电视剧; 电视剧; 电视剧 :quant 3 ... (27 more)
  you have, the gold does not: empty
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01; 播放-01 :ARG2 电视剧; 电视剧; 电视剧 :quant 3; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天 ... (33 more)
  you have, the gold does not: empty
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 自制-01 :purpose 满足-01 ... (29 more)
  you have, the gold does not: empty
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: and; and :op1 播放-01; 播放-01; 播放-01 :ARG1 show; show; show :name name; name; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 节目; 节目; 节目 :mod 新闻 ... (66 more)
  you have, the gold does not: empty
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; name; 制作-01 :ARG1 节目; and :op1 individual-person; individual-person; individual-person :name name; name ... (14 more)
  you have, the gold does not: 制作-01 :ARG0 节目; 制作-01 :place 直播室; 直播室 :name name; name :op2 "时代坊"; and :op1 邱荣; 邱荣; and :op2 叶一滔; 叶一滔; and :op3 成松子; 成松子; 担任-01 :aspect state
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: and; and :op1 引入-01; 引入-01; 引入-01 :ARG0 company; company; company :name name; name; name :op1 "城市"; name :op2 "电视"; 引入-01 :ARG1 and; and; and :op1 节目; 节目; 节目 :mod 新闻 ... (120 more)
  you have, the gold does not: empty
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and; and :op1 介乎-01; 介乎-01; 介乎-01 :ARG0 时段; 时段; 节目 :temporal 时段; 节目; 节目 :medium language; language; language :name name; name; name :op1 "韩语"; 节目 :possessor company; company ... (38 more)
  you have, the gold does not: empty
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (author :neutral-affirmative 接收-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (台(s2) :same-entity 台(s3)); (document-creation-time :overlap 不同-01(s4)) ... (318 more)
  you have, the gold does not: (author :full-affirmative 设有-01(s2)); (company(s1) :same-entity company(s2)); (author :full-affirmative 追溯-03(s5)); (author :full-affirmative 进行-04(s12)); (批准-01(s12) :before 计划-01(s14)); (author :full-negative 放弃-01(s16)); (author :full-affirmative 获批-00(s20)); (author :full-affirmative 申请-01(s23)); (author :full-affirmative 启播-00(s23)); (author :full-affirmative 申请-01(s24)); (author :full-affirmative 启播-00(s24)); (company(s23) :same-entity 频道(s24))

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
