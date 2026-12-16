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

- READ FIRST. Most lost points come from graphs the scorer cannot read, not from wrong labels. ONE malformed node makes the WHOLE sentence unreadable, so it scores zero. If you are unsure of a part, leave it out and close the brackets.
  - Malformed nodes seen, all of which zeroed a sentence:
    - `(s2hp / 和平 村` (two words in one node);
    - `:op2? `;
    - `(s13m / 有 ...)`;
    - `(identity-91 :ARG2 …`, `(have-org-role-91 :ARG3 …` and `(have-rel-role-91 …` with no variable;
    - `(or :op1 …`, `(and :op1 …` and `(ordinal-entity :value 1)` with no variable;
    - a graph opened with no variable;
    - `...` inside a graph;
    - a role with `?`;
    - a whole graph on one line.
  - EVERY `(` must be followed by `sNx / concept`. This includes `and`, `or`, `have-…-91`, `identity-91`, `ordinal-entity`, entity types and name nodes.
  - A bare word as a role value is also lost. Seen: `:mod 该`, `:mod 人道`, `:mod 民用`, `:quant 数`, `:unit 度`, `:weekday 星期五`, `:dayperiod 下午`. Write `:mod (s4g / 该)` and `:weekday (s6x / 星期五)`. Only numbers, `-`, `+` and attribute values (`performance`, `3rd`, …) may stand without parentheses.
  - Never invent concepts. Seen and wrong: `alliance`. Use only the named-entity types of the specification.
  - Write one node per line, indented. Check every `(` before going on to the next sentence.
- Form:
  - Write exactly ONE rooted graph per sentence, with one `# ::snt N` header. Never leave a graph empty or unfinished. Never write a sentence twice.
  - Variables are sN + letters (+ digit). Write the variable, a space, `/`, a space, then the concept.
  - Never write a role that has no child. Never write a string as a node. Never write `:modal-strength` inside a graph.
  - A variable must be defined in its own sentence. Never reuse a variable from another sentence (seen and wrong: `:ARG0 s9fu` in sentence 10).
  - Document-level triples use only variables defined in the graphs.
  - Your answer starts directly with `# ::snt 1`. Write no comments or caveats.
  - Never write English concepts for Chinese words. Seen and wrong: `earthquake` for 地震, `school` for 学校, `system` for 系统. English is allowed only for the abstract concepts and named-entity types of the specification, used with `:name`.
- Within a sentence, a participant mentioned again is ONE node, re-used by its variable.
- Never invent relations.
  - Seen and wrong: `:location`, `:poss`, `:domain`, `:destination`, `:only`, `:nationality`, `:coord`, `:ability`, `:ref`, `:coref` inside a graph, `:time-after`, `:quote-of`, `:condition-of`, `:beneficiary`, `:and`, `:result`, `:possessum`.
  - Use :place, :goal and :possessor. `:end-state` and `:material` are used in the gold.
  - Never use extra numbered roles to hang coordinated clauses on a verb. Seen and wrong: 估计-01 :ARG2 / :ARG3, 开始-01 :ARG2 / :ARG3 / :ARG4, 占领-01 :ARG2 exist-91. Put the clauses under `and`, or under `and` inside the reported content.
- Join the clauses under one root.
  - Use `and`, `consecutive`, `but-91`, `contrast-91`, `have-condition-91`, `have-concession-91`, or a role such as :cause, :purpose or :temporal.
  - When one line holds two sentences (two `。`), the gold writes `(sNm / and :snt1 (first sentence) :snt2 (second sentence))`.
  - A sequence of steps (they united, then attacked; the operation continued, then towns fell) → `consecutive`.
- 开始 / 继续 + V: root on V, with (V :ARG1-of (开始-01)) or (V :ARG1-of (继续-01)).
  - Seen: 反对派 开始 … 联合 → (联合-01 :ARG0 反对派 :ARG1-of 开始-01).
  - Seen: 缅军 开始 面临 问题 → (面临-01 :ARG1-of 开始-01).
- Cause and reason:
  - 受 X 影响 (而) Y → (Y :cause (影响-01 :ARG0 X)). Do not make 影响 a separate `and` member (both runs did).
  - Y 因 X 而 V → (have-cause-91 :ARG1 Y-event :ARG2 X).
  - X ，所以 Y and 即 X ，难 以 Y → (have-reason-91 :ARG1 Y :ARG2 X). This may be nested inside reported content.
  - 因为 X ，Y → (Y :cause X). X 致使 Y → (X :cause-of Y). X 导致 Y → 导致-01 (PropBank: ARG0 cause, ARG1 result).
- Concession: 尽管 X → have-concession-91 :ARG1 main :ARG2 X, or :concession X on the main event.
- Background clauses:
  - X 时 / 当 X 时 / 在 X 时 → (V :temporal (sNt / 时 :op1 X)).
  - 随着 X ，Y → (Y :temporal (sNs / 随着 :op1 X)).
  - X 后 → (后 :op1 X). X 前 → (前 :op1 X). 之前 → (之前 :op1 X). 期间 → (期间 :op1 X).
  - 截至 / 到 / 直至 / 恰逢 + X → :temporal (截至 :op1 X). Use the word itself as written; do not change 直至 into 直到.
  - X 起 → :temporal (起 :op1 date).
  - 面对 X ，Y → (Y :condition (面对-01 :ARG1 X)).
  - 在 某些 情况 下 V → (V :condition (情况 :mod 某些)).
- 发生: the gold keeps 发生-01 for 发生 地震 / 发生 反攻 → (发生-01 :ARG1 X :place … :temporal date).
  - Root the sentence on 发生-01, not on the earthquake.
  - The first mention may be 地震-01. Later mentions of 地震 used as a noun are a plain node 地震, with no sense and no aspect.
- Event nouns used as arguments or modifiers (地震, 祝福 in 祝福 仪式, 返校 in 返校 日期, 考究, 分析, 通知, 反攻, 攻势) are plain nouns with no sense and no :aspect.
- Definitional sentences: "X 是 由 A 设计 … 的 一种 Y" → root on the main verb. Use identity-91 only for a plain "X 是 Y".
- Reported speech:
  - The content of 表示 / 称 / 指出 / 认为 / 写道 / 说 is a full event graph under :ARG1. Several content clauses → (and …) under :ARG1.
  - :quote is optional. If you use it, its child must be a defined variable.
- Tokens:
  - Use the Chinese words exactly as written, one node per token. Never merge, translate or replace them.
  - Never split a token.
    - Kept whole: 此前, 婚后, 次年, 当时, 后来, 首款, 本季, 今日, 当日, 十强, 时装周, 节目组, 墙上, 天文学家, 第一夫人, 众人, 剧组, 全军覆没, 幸免于难, 骇人听闻, 大起大落, 本末倒置, 重男轻女, 大操大办, 别具一格, 国家级, 多家, 每人, 民脂民膏, 每小时, 该国, 该邦, 重灾区, 站内, 下半年, 数千, 数万, 各区, 大雨, 副司长 (a separate 副 + 司长 → one node 副司长 in the gold).
    - One-token verbs keep their own sense: 刻有-01, 头戴-01, 配有-01, 搭载-01, 迁至-01, 购自-01, 来自-01, 设有-01, 称为-01, 写道-01, 不再-01, 改为-01, 看成-01, 得知-01, 走到-01, 设在-01, 当上-01, 献给-01, 捐出-01, 赶往-01, 附设-01, 破案-01, 贴出-01, 不战而降-01, 行之有效-01, 流离失所-01, 送院-00, 开小差-00.
  - Split in the gold:
    - 此后 → :temporal (后 :op1 此);
    - 这时 → (时 :mod 这);
    - 基因工程 → (工程 :mod 基因);
    - 初稿 → (稿 :ord 1);
    - 子公司 → (公司 :mod 子);
    - 反恐 → (反-01 :ARG1 恐);
    - 失踪人口 → (人口 :ARG0-of 失踪-01);
    - 最富 → have-degree-91 :ARG2 富 :ARG3 最;
    - 发行量 → (量 :quant-of 发行-01);
    - 水浸 → (浸-01 :ARG2 (水) :aspect process).
  - Agent nouns:
    - (者 :ARG0-of 读-01 / 袭击-01 / 死-01 / 生还-01 / 伤-01);
    - 受害者 → (者 :ARG1-of 受害-01);
    - 同性恋 者 → (者 :mod 同性恋).
  - Senses:
    - Look up EVERY predicate. The gold wrote -01 even where PropBank has no entry: 失联-01, 半倒-01, 停驶-01, 移除-01, 外宿-01, 接驳-01. Prefer -01 over -00 for ordinary verbs.
    - -00 in the gold: 走散, 掀翻, 穿透, 礼拜, 走失, 认领, 神隐, 失忆, 扣减, 染疫, 一心, 停驶, 送院, 开小差.
    - Never write 是-01, 但-00 or 有-01.
  - Senses seen in the gold:
    - 视 X 为 Y → 视-01 :ARG0 :ARG1 X :ARG2 Y.
    - 允许 V → (允许-01 :ARG1 V-event). The permitted event is the ARG1; the person is not added as ARG1.
    - 伴侣 结合 → (结合-01 :ARG1 伴侣). 吸引 X (进入 Y) → 吸引-01 :ARG1 X. 呼吁-01. 批准-01 (批准-02 also seen).
    - 要求 V with no person → 要求-01 :ARG1 V. 要求 person V → 要求-02 :ARG1 person :ARG2 V. Never 要求-03.
    - 强制 要求 / 强制 → (要求-01 :manner (强制)). 强制 X 穿 Y → 强制-01 :ARG1 X :ARG2 穿-01.
    - 下跌-01 :ARG1 the thing falling (气温) :ARG2 the amount (幅度). Never ARG0.
    - 易 / 容易 V → (容易-01 :ARG0 person :ARG1 V) or (V :ARG0-of 易-01).
    - 降 暴雨 → 降-01 :ARG1 暴雨. 下 暴雨 → 下-05 :ARG0 暴雨.
    - 形容 X (是) Y → 形容-03 / 形容-01 :ARG0 :ARG1 X :ARG2 Y. Do not put identity-91 inside it.
    - 联合 (起来) → 联合-01 :ARG0. 发起 进攻 → (发起-01 :ARG1 (进攻-01 :ARG1 target)). 提早 N → (提早-01 :ARG2 N). 准备-02. 发-01 (发 指引).
    - 想 办法 → 想-01. 落下-01. 治理-02 / 治理-01. 带-01 :ARG0 :ARG1 event :ARG2 person.
    - 刻有-01 :ARG1 surface :ARG2 thing. 搭载-01 / 配有-01 :ARG1 device :ARG2 part. 头戴-01 :ARG0 :ARG1.
    - 吸引-02 only for "attract X to do V". 为主-01, 指-02, 称-02 (claims), 称-01 (称 X 是 Y).
    - 认为-02 (认为 X 是 Y) and 认为-01 (认为 + clause).
    - 确认-02, 提供-01 / 提供-02, 协助-02, 继续-01, 开始-01, 试图-01, 看-05, 看-10, 必须-01, 同意-01, 希望-01, 了解-02, 认定-02.
  - Adjectives used as predicates take their own -01 sense. NEVER use have-mod-91 for them (both runs lost many points on this).
    - Seen: X 坚定 → 坚定-01 :ARG1 X; X 太 离谱 → (离谱-01 :ARG0 X :degree intensifier); X 异常 → 异常-01 :ARG1 X.
    - Also seen: 强大-01, 精良-01, 普遍-01, 严重-01, 大-01, 突然-01, 低-01, 稀少-01, 高-02 (高 得 多 → :degree 得多), 必要-01, 困难-01, 痛苦-01, 有限-01, 少-01.
    - The holder is :ARG0 in this gold (雨势 大 → 大-01 :ARG0 雨势).
  - "Without need": 无需 V → (V :polarity -), with no 需要 node. 没有 必要 V → (必要-01 :ARG0 V :polarity -).
  - "Same / different" words: 和 X 相同 → 相同-01. 和 X 一样 → 一样-02. 不 一样 → 一样-01 + full-negative. 不同 → 不同-01.
  - Kinship, occupation and role nouns stay plain nouns: 记者, 编辑, 主席, 司长, 教宗, 神父, 部长, 委员, 议员, 首相, 教练, 玩家, 官员.
  - 上帝, 天主 are plain nouns, never named persons.
  - A heading or title line is a plain noun, with no sense and no aspect.
- Names:
  - One `:opN` per token, as written.
  - Consecutive place-name tokens form ONE name:
    - 台湾 花莲 县 → (county "台湾" "花莲" "县");
    - 花莲 县 秀林 乡 和平 村 → one name with six ops;
    - 全 台 → (region "全" "台").
  - Name + generic noun → one name:
    - Products, facilities and medicines: M2 处理器, Mac 电脑, 连花清瘟 胶囊.
    - Stations and buildings: 黄大仙 站 → (station "黄大仙" "站"); 黄大仙 中心 → (building "黄大仙" "中心"); 深圳 火车站 → (station "深圳" "火车站").
    - Named military operations: 1027 行动 → (war "1027" "行动").
  - An organization abbreviation in brackets is added to the name as more ops: 联合国 （ UN ） → "联合国" "UN"; … 厅 （ UNOCHA ） → … "厅" "（" "UNOCHA" "）".
  - Product names in “ ” have no quote ops.
  - Newspapers in 《 》 keep "《" "》". Quoted event titles and 「 」 headlines keep their brackets. TV series, films, books and magazines have no bracket ops.
  - A title right after a personal name is part of the name: 阿笠 博士.
  - A token with · is one op. A pronoun is never a name.
  - People:
    - Real named people → `person` in most gold, individual-person in some. Fictional people → individual-person.
  - Other types:
    - TV series and named concerts → show. Films → work-of-art. Books → book. Video games → game. Devices → product.
    - Armies and armed groups (缅军, 国防军, 防卫军, 联盟, 若开军部队) → military.
    - Football clubs → sports-organization. Stadiums → sports-facility. Bands → social-group.
    - Brands and tech firms → company. Newspapers → newspaper. Universities → university. Parties → political-party. 天主教 → religious-organization. 梵蒂冈 → country.
    - 国会, 港府, 医管局, 政务司 etc. → government-organization. 联合国 → international-organization.
    - Named storms and typhoons (海葵, 苏拉) → natural-disaster.
    - 圣诞, 元旦 → festival. 欧洲 → continent. 中东 → world-region. 夏威夷 → state.
  - City + office: 广州 市 教育局 / 泉州 教育局 → (教育局 :place (city :name "广州" "市")). The office is a plain noun.
  - A nationality or origin before a noun → :place on the noun.
  - Apposition:
    - 美国 歌手 亚莉安娜 → (person :name … :ARG1-of (identity-91 :ARG2 歌手)).
    - 公立 医疗 机构 医管局 → (government-organization :name … :ARG1-of (identity-91 :ARG2 (机构 :mod 公立 :mod 医疗))).
    - 风暴 海葵 → (natural-disaster :name … :ARG1-of (identity-91 :ARG2 风暴)).
    - A person's name in brackets (a translation) → :ARG1-of (identity-91 :ARG2 (person :name …)).
  - Titles: write have-org-role-91 and have-rel-role-91 (NOT -92), as the gold does. Seen wrong in a run: have-org-role-92.
    - 天主教 教宗 方济各 → (person :ARG1-of (have-org-role-91 :ARG2 (religious-organization …) :ARG3 教宗)).
    - Two titles → :ARG3 (and :op1 部长 :op2 总主教).
  - Kinship:
    - X 的 妻子 Y → (Y :ARG1-of (have-rel-role-91 :ARG2 X :ARG4 妻子)).
    - Simple 他 的 弟兄 → (弟兄 :possessor 他).
- Groups:
  - X 等 人 → (人 :ARG2-of (include-91 :ARG1 (and … (等)))).
  - 桌椅 等 杂物 → (杂物 :ARG2-of (include-91 :ARG1 (and 桌椅 等))).
  - X 、 Y 等 N → (N :example (and X Y)).
  - 包括 A 和 B (examples of a group) → (group :ARG1-of (have-example-91 :ARG2 (and A B))).
  - 无论 是 A 还是 B → (and :op1 A :op2 B).
- "Some" with 有: 有 学校 强制…, 有 学生 发 视频, 有 家长 投诉 → (学校 :quant (sNx / 有)) on the noun. Never write exist-91 for this.
- Pronouns and demonstratives:
  - 他 / 她 → (person :refer-person 3rd :refer-number singular). 您 / 你 → 2nd. 我们 → (person :refer-person 1st :refer-number plural). 咱 … 大家 → incl.
  - 人们 → a plain node (sNx / 人们). Never (person :refer-number plural).
  - 这 / 此 as a pronoun → a plain node (sNx / 这). If it clearly means the event just stated in the same sentence, re-use that event's variable (神父 将 被 允许 …，这 … 具有 意义 → 允许-01 :ARG0-of 具有-01).
  - 该 / 此 / 这 / 这些 → :mod on the noun.
  - 许多 / 部分 / 大部分 / 一些 / 大量 / 各 / 某些 / 所有 / 一系列 → :quant or :mod (sNx / word).
- Units and numbers:
  - A denomination before a noun goes on the noun: 3 美元 金币 → (金币 :quant 3 :unit (美元)). A price standing alone → monetary-quantity.
  - 定价 N → have-value-91 on the product.
  - Classifiers are never dropped: 一份 文件 → :quant 1 :unit (份). 2 则 警报 → :quant 2 :unit (则). 80 个 基地 → :quant 80 :unit (个).
  - Counted people:
    - 17 人 罹难 → (罹难-01 :ARG1 (人 :quant 17)). Use 人, not person.
    - 万 numbers and approximate counts of people seen as (have-quant-91 :ARG2 (sNx / 1760万) :unit (sNy / 人)). Also seen: 4万多 人, 数万 人.
  - Vague numbers are a word node, never arithmetic:
    - 数千 名 士兵 → (士兵 :quant (数千) :unit (名)).
    - 数 小时 → (temporal-quantity :quant "数" :unit (小时)).
    - 几 个 城镇 → :quant (几) :unit (个).
    - Never (数 :op1 1000).
  - 多地 部门 → (部门 :unit (地 :quant 多)). 多所 学校 → (学校 :unit 所 :quant 多).
  - Ordinal words:
    - 首次 V → (V :unit (次 :ord (首))), or (V :ord (ordinal-entity :value 1 :unit (次))).
    - 首批 / 第一 批 X → (X :unit (批 :ord (首 / 第一))).
    - 第 5 集 → :ord (ordinal-entity :value 5).
    - 二度 → :frequency 2.
  - "N 年 一 遇" → (遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual).
  - 3 天 → temporal-quantity. 25 年前 → (前 :op1 temporal-quantity).
  - 3.3 度 (temperature) → (度 :quant 3.3) or temperature-quantity.
  - 100% → percentage-entity. 16 岁 以下 → :age (以下 :op1 16).
  - Ranks: 销量 第六 高 → have-degree-91 :ARG2 高 :ARG3 (ordinal-entity :value 6).
  - Records: 创下 … 以来 的 最高 / 新高 → on the measured noun, (雨量 :ARG1-of (have-degree-91 :ARG2 高 :ARG3 最/新 :range (以来 :op1 纪录))). Do not make 创下 the root.
  - Bounds:
    - 超过 N → 超过-01, or (N :mod (超过)).
    - 不到 N → 不到-01.
    - 约 100 → (约 :op1 100).
    - 至少 N → at-least.
- Material: 银质 X → (X :material (银质)).
- Dates and times:
  - 当晚 / 今日 / 当日 / 今年 / 近期 / 过往 → :temporal (sNx / word).
  - weekday and dayperiod values are nodes: (date-entity :weekday (sNa / 星期五) :dayperiod (sNb / 下午)).
  - Clock time → (date-entity :time (sNx / 23h44m)). The latest gold writes 05h30m and 00h15m.
  - 十一 时 至 午夜 → range-91 :ARG1 date :ARG2 date. 1854 至 1889 年 → date-interval. 1930 年代 → :era 1930.
  - 近年 来 → (来 :op1 近年). 自 X 以来 → (以来 :op1 X).
- Modal words:
  - 须 / 必须 → 必须-01 (state).
  - 只能, 无法, 不得不, 要, 将, 宜 → :mod (word) on the event. 宜 has also been seen as 宜-01.
  - 可 / 能 / 可以 + verb → usually no node. Put neutral-affirmative on the event. 可能 → :mod (可能) plus neutral-affirmative.
  - 不 应 / 不可 / 不能 + V → V :polarity -, with no modal node.
  - 会 ("will") is never a node.
  - 是否 X 还是 Y → umr-choice. 谁 / 什么 / 为何 → umr-unknown.
- Frequent constructions:
  - 自杀 攻击 → (攻击-01 :manner 自杀-01). 炸弹 袭击 → :instrument 炸弹.
  - Media: 在 Facebook 上 贴 → :place or :medium.
  - 在 暴雨 中 V → (V :temporal (暴雨)).
  - Passive 被 / 遭 / 受 / 获 and 把 are never nodes. 请 + imperative → :mode imperative.
  - Victims: 罹难-01, 受伤-01, 死亡-01, 失联-01, 留置-01 → :ARG1. 身亡-01 → :ARG0.
  - 造成 casualties and damage → (造成-01 :ARG0 cause :ARG1 (and casualties) :ARG2 (and damage)).
  - 例如 + clause → (have-example-91 :ARG2 clause).
  - X 是 一 男 一 女 之间 → (exist-91 :ARG1 (之间 :op1 (and 男 女)) :ARG2 X).
  - 在 Y 有 少数 X → (exist-91 :ARG1 X :place Y).
- Adverbs become nodes with variables:
  - :mod: 也, 亦, 还, 又, 并, 都, 均, 却, 已, 已经, 仍, 仍然, 只, 只有, 只能, 仅, 就, 便, 才, 曾, 甚至, 其中, 原本, 几乎, 更, 则, 同样, 一度, 全面, 临时, 后续, 另, 随后.
  - :manner: 亲自, 一同, 纷纷, 秘密, 公开, 陆续, 逐步, 扎实, 自主, 适度, 普遍, 相继, 正面, 成功, 一并.
  - :temporal: 目前, 同时, 最终, 后来, 刚, 正在, 之后, 其后, 当时, 最近, 最后, 今后, 先, 一直, 事先, 过去.
  - :frequency: 经常, 常, 有时, 每天, 每小时.
  - 很 / 非常 / 十分 / 太 / 深 → `:degree intensifier`. 极为 / 非常 have also been seen as nodes (:degree (极为)).
  - 最 + adjective → have-degree-91 :ARG3 (最). 更 + adjective → have-degree-91 :ARG3 (更).
- Copulas: 是 / 为 between two nouns → identity-91 (state). 不是 → identity-91 :polarity -.
- 有:
  - Possession and 拥有 → have-91 :ARG1 possessor :ARG2 possessum.
  - "X 有 N 个 Y" → exist-91.
  - X 与 Y 有 关系 → 有-03. 有 能力 → 有-06.
  - X 和 Y 没有 关系 has also been seen as (exist-91 :ARG1 (and X Y) :ARG2 关系 :polarity -).
- Discourse connectives:
  - Contrast:
    - X ，但 Y → but-91 :ARG1 X :ARG2 Y.
    - 虽然 X ，但 Y → but-91 :ARG1 Y :ARG2 X.
    - 但 … 却 inside a reported content, and contrasting statements (A 不 是 罪，但 B 是) → contrast-91 :ARG1 :ARG2.
    - 而非 / 而是 → and-but.
  - Sequence: 于是, news steps and plot steps → consecutive. Simultaneous facts → and.
  - Condition: 若 X ，Y → have-condition-91 :ARG1 Y :ARG2 X.
  - Purpose: 为 / 为了 / 以 / 以便 + verb → :purpose. 发 视频 表示 … → (发-01 :purpose 表示-01).
  - 除了 X 外 / X 外 的 Y → :subtraction X.
- Negation: 不 / 没 / 未 / 非 / 无 → `:polarity -` on the event, plus (author :full-negative e).
- Aspect:
  - Single past events → performance. Ongoing (正在, 持续, 进行) → activity.
  - Customs, rules, policies and general statements of what is allowed, forbidden or usually done → habitual. Examples: 允许 / 强制 / 要求 / 执行 / 发行 / 每年 / N 年 一 遇.
  - Unrealized goals, purposes and planned events → process. 浸-01 (水浸) and 倾泻 → process.
  - Always state: identity-91, have-91, have-mod-91, exist-91, include-91, have-rel-role-91, have-org-role-91, have-degree-91, have-value-91, modal verbs, adjectives as predicates, 认为, 知道, 喜欢, 刻有, 搭载, 配有, 位于, 邻近, 坚称.
- Modal triples:
  - Write (root :modal author) once.
  - Write (author :full-affirmative e) for every event node, and (author :full-negative e) for every event with :polarity -. e must be a defined EVENT variable. Never a noun, a name, `and` or but-91.
  - 可 / 能 / 可能 / 疑似 / 似乎 → neutral-affirmative. 认为 content → partial-affirmative.
- Temporal triples:
  - Past narration: (document-creation-time :before main event) for each sentence's main event.
  - Within a sentence: (main :overlap e), (main :after e) or (main :before e).
  - Do NOT chain main events across sentences (s1 :after s2 …). The gold does not.
  - With a date: (date-entity :contained event).
  - Present descriptions and current states → (present-reference :overlap e) or (document-creation-time :overlap e).
  - Never link an event to itself or to a non-event.
- Coreference: the gold is very sparse (often 0–5 triples per document).
  - Link only named people and organizations, the product or coin and the main repeated event, as a chain.
  - Do not link common nouns (学生, 学校, 神父, 部门, 专家, 雨势, 情况) or repeated generic events (启动, 停课): those triples cost points.
  - Both ends must be defined entity or event nodes, never names, never the same node.

The practice material is given to you in 11 parts; this is part 4. The current notes already hold what you wrote from the earlier parts.

## Practice document 10 (zh-t0018)

The document, one sentence per line: the sentence number, a tab, its words.

1	世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的 3 次 无人机 空袭 事件 ， 当时 该 车队 正在 加沙 地带 中部 城市 代尔拜莱赫 提供 人道 粮食 援助 。
2	这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。
3	事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 人道 援助者 进行 袭击 ” 的 行为 是 不可 饶恕 的 ， 世界 各国 领袖 表示 震惊 并 谴责 空袭 事件 。
4	虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意外 ” 。
5	2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆发 。
6	此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。
7	至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 有 173 名 工作 人员 在 行动 中 身亡 。
8	事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援 物资 能够 不受 任何 阻碍 地 进入 加沙 ， 保证 加沙 地带 的 基本 生活 所需 水电 供应 ， 并 展开 人道主义 救援 。
9	临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”
10	据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。
11	世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲突 影响 的 灾民 和 难民 提供 食品 援助 。
12	事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工作 人员 的 安全 。
13	空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。
14	尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 救援 粮食 的 仓库 。
15	在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆 车 上 逃跑 并 用 无线电 向 上级 呼救 。
16	第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。
17	幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7 名 人道 工作者 全员 身亡 。
18	整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。
19	根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在 仓库 中 ， 而 世界 中央 厨房 的 车队 则 按照 事先 获得 以军 批准 的 路线 离开 仓库 ， 但 负责 确保 世界 中央 厨房 车队 行驶 路线 安全 的 部门 “为了确保交通路线安全”， 还是 向 无人机 操作员 下达 了 攻击 命令 。
20	世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （ deconflicted zone ） ” 对 车队 发动 了 袭击 。
21	调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北纬 31.4118 ° 东经 34.3231 ° [ 坐标 1 ] ， 第二次 是 北纬 31.4168 ° 东经 34.3290 ° [ 坐标 2 ] ， 而 第三次 是 北纬 31.4005 ° 东经 34.3115 ° [ 坐标 3 ] 。
22	第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。
23	根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ accessible road for humanitarian aid ） ” ， 第 三次 遇袭 地点 则 在 这条 公路 的 旁边 。
24	世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 ， 但 最终 全员 不治 身亡 。
25	遗体 被 运 至 加沙 南部 的 医院 。
26	4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。
27	遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大 双重 国籍 ， 另外 3 人 来自 英国 ， 其中 两名 遇难 的 英国 人 道工作者 曾 在 英国 皇家 海军 陆战队 服役 。
28	澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们 要求 展开 独立 调查 并 要求 美国 停止 为 以色列 提供 武器 。
29	世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 加沙 运送 救援 粮食 的 货船 船队 于 4 月 3 日 折返回 塞浦路斯 ， 该 船队 运载 的 约 240 公吨 粮食 即是 援助 粮 中 的 第二 批 ， 而 第一 批次 的 100 公吨 即是 本次 空袭 事件 前 经 加沙 北部 港口 卸下 的 那 一 批 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / 案
        :mod (s1w / 遇袭-00
            :ARG1 (s1c / 车队
                :possessor (s1o / organization
                    :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
                :place (s1g / local-region
                    :name (s1gn / name :op1 "加沙")))))
    :ARG2 (s1e / 袭击-01
        :ARG0 (s1m / armed-organization
            :name (s1mn / name :op1 "以色列" :op2 "国防军"))
        :ARG1 s1c
        :instrument 无人机
        :quant 3
        :temporal (s1dt / date-entity :year 2024 :month 4 :day 1 :dayperiod 晚)
        :temporal (s1p / 提供-01
            :ARG0 s1c
            :ARG1 (s1h / 粮食 :mod 人道)
            :aspect activity)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 袭击-01
    :mod 这场
    :cause-of (s2d / 身亡-01
        :ARG0 (s2w / 者
            :ARG0-of (s2g / 工作-01 :mod 人道 :aspect activity)
            :quant 7
            :unit (s2u / 名)
            :part-of (s2c / 车队))
        :mod 全员
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3and / and
    :op1 (s3p / 宣布-01
        :ARG0 (s3o / organization
            :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3s / 暂停-01
            :ARG0 s3o
            :ARG1 (s3a / 援助-01
                :mod 人道
                :place (s3g / local-region
                    :name (s3gn / name :op1 "加沙" :op2 "地带"))
                :aspect activity)
            :aspect performance)
        :temporal (s3hou / 后
            :op1 (s3e / 袭击-01
                :instrument 无人机
                :aspect performance))
        :aspect performance)
    :op2 (s3q / 指出-01
        :ARG0 s3o
        :ARG1 (s3hm / have-mod-91
            :ARG1 (s3b / 行为
                :mod (s3zz / 作为-01 :ARG1 粮食 :ARG2 (s3wp / 武器 :mod 战争) :aspect state))
            :ARG2 (s3r / 饶恕-01 :polarity - :aspect state)
            :aspect state)
        :aspect performance)
    :op3 (s3t / 震惊-01
        :ARG0 s3e
        :ARG1 (s3l / 领袖 :mod 世界)
        :aspect performance)
    :op4 (s3c / 谴责-01
        :ARG0 s3l
        :ARG1 s3e
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4c / 坚持-01
        :ARG0 (s4y / 方
            :mod (s4i / country :name (s4in / name :op1 "以色列")))
        :ARG1 (s4id / identity-91
            :ARG1 (s4e / 袭击-01
                :ARG0 s4i
                :mod 这次
                :aspect performance)
            :ARG2 (s4ac / 意外 :mod 不幸 :aspect state)
            :aspect state)
        :reason (s4m / 认为-01
            :ARG0 s4i
            :ARG1 (s4mx / 混入-01
                :ARG0 (s4mm / 成员
                    :mod 武装
                    :mod (s4hm / organization :name (s4hmn / name :op1 "哈马斯")))
                :ARG1 车队
                :aspect performance)
            :aspect state)
        :aspect state)
    :ARG2 (s4ag / and
        :op1 (s4a1 / 承认-01 :ARG0 s4i :ARG1 责任 :mod 立刻 :aspect performance)
        :op2 (s4a2 / 道歉-01 :ARG0 s4i :aspect performance)))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5a / 发动-01
        :ARG0 (s5h / organization :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5o / event :name (s5on / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5dt / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5b / 反击-01
        :ARG0 (s5ii / country :name (s5iin / name :op1 "以色列"))
        :ARG1 s5a
        :mod 随即
        :aspect performance)
    :op3 (s5w / 宣战-01 :ARG0 s5ii :ARG1 s5h :aspect performance)
    :op4 (s5x / 爆发-01
        :ARG1 (s5war / war
            :name (s5wn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 面临-01
    :ARG0 (s6g / local-region :name (s6gn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6h / 饥荒 :mod 人为 :mod 大)
    :reason (s6c / 封锁-01
        :ARG0 (s6i / country :name (s6in / name :op1 "以色列"))
        :ARG1 s6g
        :aspect performance)
    :temporal (s6ci / 后 :op1 (s6th / 此))
    :mod 正
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7w / 人员
        :ARG0-of (s7g / 工作-01 :aspect activity)
        :quant 173
        :unit (s7u / 名)
        :part-of (s7o / organization
            :name (s7on / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")))
    :place (s7act / 行动)
    :mod 已
    :temporal (s7dt / date-entity :year 2024 :month 4 :day 2)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8r / and
    :op1 (s8t / 通过-01
        :ARG0 (s8j / 法官
            :mod (s8ic / international-organization
                :name (s8icn / name :op1 "联合国" :op2 "国际法院"))
            :ARG0-of (s8s / 审理-01
                :ARG1 (s8su / 诉
                    :ARG0 (s8sa / country :name (s8sn / name :op1 "南非"))
                    :ARG1 (s8ii / country :name (s8iin / name :op1 "以色列")))))
        :ARG1 (s8ti / 裁决 :mod 临时)
        :manner 一致
        :temporal (s8f / 前 :op1 (s8tq / temporal-quantity :quant 3 :unit (s8ud / 天)))
        :aspect performance)
    :op2 (s8yq / 要求-01
        :ARG0 s8j
        :ARG1 s8ii
        :ARG2 (s8and / and
            :op1 (s8bz / 保证-01
                :ARG0 s8ii
                :ARG1 (s8ac / 进入-01
                    :ARG0 (s8res / 物资 :mod 救援)
                    :ARG1 (s8g / local-region :name (s8gn / name :op1 "加沙"))
                    :aspect process))
            :op2 (s8by / 保证-01
                :ARG0 s8ii
                :ARG1 (s8wt / 供应-01
                    :ARG1 (s8sd / 水电)
                    :ARG2 (s8g2 / local-region :name (s8gn2 / name :op1 "加沙" :op2 "地带"))
                    :mod 基本
                    :aspect process))
            :op3 (s8zk / 展开-01
                :ARG0 s8ii
                :ARG1 (s8hr / 救援 :mod 人道主义)
                :aspect process))
        :aspect state))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9j / 裁决 :mod 临时)
    :ARG1 (s9ab / and-but
        :op1 (s9m / 面临-01
            :polarity -
            :ARG0 (s9g / local-region :name (s9gn / name :op1 "加沙"))
            :ARG1 (s9d / 危机 :mod 大饥荒)
            :aspect activity)
        :op2 (s9f / 发生-01
            :ARG1 (s9fg / 饥荒 :mod 大)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10and / and
    :op1 (s10r / 报告-01
        :ARG0 (s10o / 观察员
            :mod (s10n / organization :name (s10nn / name :op1 "联合国")))
        :ARG1 (s10d / 死亡-01
            :ARG1 (s10p / 人
                :quant 31
                :place (s10g / local-region :name (s10gn / name :op1 "加沙")))
            :cause (s10or / or
                :op1 (s10x / 营养-00 :mod 不良)
                :op2 (s10y / 脱水-00))
            :mod 已经
            :aspect performance)
        :aspect performance)
    :op2 (s10id / identity-91
        :ARG1 (s10k / 人 :quant 27 :mod 其中)
        :ARG2 儿童
        :aspect state))

# ::snt 11
# sentence level graph:
(s11and / and
    :op1 (s11id / identity-91
        :ARG1 (s11o / organization
            :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11g / organization
            :mod 人道主义
            :ARG1-of (s11cr / 创办-01
                :ARG0 (s11p / person
                    :mod 著名
                    :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯"))))
        :aspect state)
    :op2 (s11zh / 致力-01
        :ARG0 s11o
        :ARG1 (s11tg / 提供-01
            :ARG0 s11o
            :ARG1 (s11f / 食品 :mod 援助)
            :ARG2 (s11v / and :op1 灾民 :op2 难民)
            :aspect process)
        :aspect activity))

# ::snt 12
# sentence level graph:
(s12and / and
    :op1 (s12k / 开火-01
        :ARG0 (s12m / armed-organization
            :name (s12mn / name :op1 "以色列" :op2 "国防军"))
        :ARG1 (s12car / 汽车
            :possessor (s12o / organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12d / 前
            :op1 (s12tq / temporal-quantity :quant 2 :unit (s12dd / 天)))
        :mod 曾
        :aspect performance)
    :op2 (s12tt / 投诉-01
        :ARG0 s12o
        :ARG2 (s12c / country :name (s12cn / name :op1 "以色列"))
        :mod 立刻
        :aspect performance)
    :op3 (s12yq / 要求-03
        :ARG0 s12o
        :ARG1 (s12bz / 保障-01
            :ARG1 (s12an / 安全
                :possessor (s12w / 者
                    :ARG0-of (s12g / 工作-01 :mod 人道 :aspect activity)))
            :aspect process)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13v / 卸下-01
    :ARG0 (s13o / organization
        :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13ap / 约 :op1 100)
        :unit (s13gt / 公吨)
        :purpose (s13rl / 救援-01 :mod 人道主义 :aspect process))
    :source (s13pt / port
        :mod 北部
        :place (s13g / local-region
            :name (s13gn / name :op1 "加沙" :op2 "地带")))
    :temporal (s13p / 前
        :op1 (s13tq / temporal-quantity :quant 1 :unit (s13hr / 小时)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14g / 前往-01
    :ARG0 (s14t / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14o / organization :mod 该)
        :ARG0-of (s14yy / 运送-01
            :ARG1 (s14wz / 物资 :mod 救援)
            :aspect activity))
    :manner (s14e / 护送-01
        :ARG0 (s14cd / 车队
            :ARG1-of (s14zu / 组成-01
                :ARG1 (s14cx / 汽车 :quant 3 :unit (s14ua / 辆))))
        :ARG1 s14t
        :aspect performance)
    :goal (s14wr / 仓库
        :place (s14l / city :name (s14ln / name :op1 "代尔拜莱赫"))
        :purpose (s14st / 存放-01
            :ARG1 (s14lf / 粮食 :mod 救援)
            :aspect process))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15and / and
    :op1 (s15h / 命中-01
        :ARG0 (s15ud / 无人机
            :possessor (s15mil / armed-organization
                :name (s15mn / name :op1 "以军")))
        :ARG1 (s15c / 汽车
            :ord (s15o1 / ordinal-entity :value 1)
            :quant 1
            :unit (s15u / 辆))
        :instrument (s15dr / 导弹 :mod 小型 :mod 精确制导)
        :temporal (s15h2 / 后
            :op1 (s15lv / 离开-01
                :ARG0 (s15ct / 车队)
                :ARG1 (s15wh / 仓库)
                :aspect performance))
        :mod 首先
        :aspect performance)
    :op2 (s15mv / 移动-01
        :ARG0 (s15rp / 人员
            :ARG0-of (s15cz / 存活-01 :aspect state))
        :goal (s15c2 / 汽车 :ord (s15o2 / ordinal-entity :value 2))
        :aspect performance)
    :op3 (s15ec / 逃跑-01 :ARG0 s15rp :aspect performance)
    :op4 (s15hu / 呼救-01
        :ARG0 s15rp
        :ARG1 (s15sup / 人 :mod 上级)
        :instrument 无线电
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16and / and
    :op1 (s16h / 命中-01
        :ARG1 (s16c2 / 汽车 :ord (s16o2 / ordinal-entity :value 2))
        :instrument 导弹
        :mod 也
        :temporal (s16af / 后
            :op1 (s16rn / 行驶-01
                :ARG0 s16c2
                :duration (s16dq / temporal-quantity :quant 数十 :unit (s16sc / 秒钟))
                :aspect activity))
        :aspect performance)
    :op2 (s16x / 相隔-01
        :ARG0 (s16pos / 位置
            :ARG1-of (s16bd / 击毁-01
                :ARG1 (s16c1 / 汽车 :ord (s16o1 / ordinal-entity :value 1))
                :aspect performance))
        :ARG1 (s16dist / distance-quantity
            :quant (s16ap / 约 :op1 900)
            :unit (s16mi / 米)
            :mod 仅有)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17a / 袭击-01
        :instrument 无人机
        :ord (s17o3 / ordinal-entity :value 3)
        :cause-of (s17d / 身亡-01
            :ARG0 (s17w / 者
                :ARG0-of (s17g / 工作-01 :mod 人道 :aspect activity)
                :quant 7
                :unit (s17u / 名)
                :part-of (s17c / 车队)
                :mod 全员)
            :aspect performance)
        :aspect performance)
    :ARG2 (s17and / and
        :op1 (s17m / 移动-01
            :ARG0 (s17s / 人员
                :ARG0-of (s17sv / 幸存-01 :aspect state))
            :goal (s17c3 / 汽车 :ord (s17o4 / ordinal-entity :value 3))
            :aspect performance)
        :op2 (s17j / 继续-01
            :ARG1 (s17k / 逃命-01 :ARG0 s17s :aspect activity)
            :aspect activity)))

# ::snt 18
# sentence level graph:
(s18and / and
    :op1 (s18hm / have-mod-91
        :ARG1 (s18d / 距离
            :mod (s18e / 逃离-01
                :ARG0 (s18ts / 人员)
                :aspect performance))
        :ARG2 (s18di / distance-quantity :quant 2.43 :unit (s18km / 公里) :mod 长达)
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18c / 车 :mod 每)
        :manner 精确
        :mod 几乎
        :aspect performance)
    :op3 (s18n / 命中-01
        :ARG1 (s18c2 / 车 :ord (s18o2 / ordinal-entity :value 2))
        :mod 更
        :mod 直接
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19but / but-91
    :ARG1 (s19xia / 下达-01
        :ARG0 (s19dep / 部门
            :ARG0-of (s19qr / 确保-01
                :ARG1 (s19sf / 路线
                    :mod 安全
                    :possessor (s19wcc / 车队))))
        :ARG1 (s19cmd / 命令
            :mod (s19atk / 攻击-01 :aspect performance))
        :ARG2 (s19op / 操作员 :mod 无人机)
        :mod (s19c / 称-02
            :ARG0 (s19mil / armed-organization
                :name (s19mn / name :op1 "以军"))
            :ARG1 (s19f / 发现-01
                :ARG0 s19mil
                :ARG1 (s19ar / 人员
                    :quant 1
                    :unit (s19u / 名)
                    :mod 武装
                    :ARG0-of (s19h / 持有-01 :ARG1 枪械))
                :temporal 当时
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :ARG2 (s19lv / 离开-01
        :ARG0 (s19ct / 车队)
        :ARG1 (s19wh / 仓库)
        :manner (s19rt / 路线
            :ARG1-of (s19pz / 批准-01 :ARG0 s19mil))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20i / 指出-01
    :ARG0 (s20o / organization
        :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20c / have-concession-91
        :ARG1 (s20f / 发动-01
            :ARG0 (s20m / armed-organization
                :name (s20mn / name :op1 "以军"))
            :ARG1 (s20xi / 袭击-01
                :ARG1 车队
                :place (s20z / 地带 :mod 去 :mod 冲突)
                :aspect performance)
            :aspect performance)
        :ARG2 (s20b / 印有-01
            :ARG0 (s20lg / 标志 :possessor s20o)
            :ARG1 车顶
            :manner 清楚
            :aspect state)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21and / and
    :op1 (s21b / 报导-01
        :ARG0 (s21o / organization
            :mod 调查
            :name (s21on / name :op1 "啤令猫"))
        :ARG1 (s21hm / have-mod-91
            :ARG1 (s21ds / 袭击-01 :mod 这次 :aspect performance)
            :ARG2 (s21f / 特征 :mod 精准 :mod 以色列)
            :aspect state)
        :aspect performance)
    :op2 (s21an / 分析-01
        :ARG0 s21o
        :ARG1 (s21im / 影像)
        :aspect performance)
    :op3 (s21i1 / identity-91
        :ARG1 (s21q1 / 坐标 :mod 全球 :mod 定位 :ord (s21o1 / ordinal-entity :value 1))
        :ARG2 (s21c1 / 坐标 :quant 31.4118 :mod 北纬)
        :aspect state)
    :op4 (s21i2 / identity-91
        :ARG1 (s21q2 / 坐标 :ord (s21o2 / ordinal-entity :value 2))
        :ARG2 (s21c2 / 坐标 :quant 31.4168 :mod 北纬)
        :aspect state)
    :op5 (s21i3 / identity-91
        :ARG1 (s21q3 / 坐标 :ord (s21o3 / ordinal-entity :value 3))
        :ARG2 (s21c3 / 坐标 :quant 31.4005 :mod 北纬)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22and / and
    :op1 (s22a / 相隔-01
        :ARG0 (s22p / 位置
            :ARG1-of (s22h / 袭击-01
                :ord (s22o2 / ordinal-entity :value 2)
                :aspect performance))
        :ARG1 (s22d / distance-quantity :quant 800 :unit 米)
        :aspect state)
    :op2 (s22b / 相隔-01
        :ARG0 (s22q / 位置
            :ARG1-of (s22h2 / 袭击-01
                :ord (s22o3 / ordinal-entity :value 3)
                :aspect performance))
        :ARG1 (s22e / distance-quantity :quant 1.6 :unit (s22km / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23and / and
    :op1 (s23b / 指定-01
        :ARG0 (s23i / country :name (s23in / name :op1 "以色列"))
        :ARG1 (s23r / 道路
            :quant 2
            :ARG1-of (s23a / 遇袭-00 :aspect performance))
        :ARG2 (s23ad / road
            :name (s23n / name :op1 "人道主义" :op2 "援助" :op3 "可用" :op4 "道路"))
        :source (s23oc / organization
            :name (s23ocn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "OCHA"))
        :aspect state)
    :op2 (s23c / have-place-91
        :ARG1 (s23p / 地点
            :ord (s23o3 / ordinal-entity :value 3)
            :ARG1-of (s23a2 / 遇袭-00 :aspect performance))
        :ARG2 (s23pl / 旁边 :op1 (s23rd / 公路 :mod 这条))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24d / 身亡-01
        :ARG0 (s24w / 者
            :ARG0-of (s24g / 工作-01 :mod 人道 :aspect activity)
            :quant 7
            :unit (s24u / 名)
            :part-of (s24c / organization
                :name (s24cn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal 最终
        :mod 全员
        :aspect performance)
    :ARG2 (s24t / 移送-01
        :ARG0 (s24rc / organization
            :name (s24rcn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 s24w
        :ARG2 (s24h / building
            :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院"))
        :purpose (s24jz / 抢救-01 :ARG1 s24w :aspect process)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25t / 运-02
    :ARG1 遗体
    :ARG2 (s25h / building
        :place (s25s / 南部
            :part-of (s25g / local-region
                :name (s25gn / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26yy / 运回-01
        :ARG1 (s26b / 遗体
            :quant 6
            :unit (s26u / 名)
            :possessor (s26p / 人员
                :mod 外籍
                :ARG0-of (s26wk / 工作-01 :aspect activity)))
        :ARG2 (s26cn / country :mod 原居)
        :path (s26eg / country :name (s26egn / name :op1 "埃及"))
        :temporal (s26dt / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26zm / 葬-00
        :ARG1 (s26q / person :mod 巴勒斯坦 :mod 雇员)
        :place (s26g / local-region
            :name (s26gn2 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27and / and
    :op1 (s27id / identity-91
        :ARG1 (s27d / person :quant 1)
        :ARG2 (s27p / person
            :mod 巴勒斯坦
            :place (s27l / city :name (s27ln / name :op1 "拉法" :op2 "市")))
        :aspect state)
    :op2 (s27f1 / 来自-01
        :ARG0 (s27p2 / person :quant 1)
        :ARG1 (s27pl / country :name (s27pln / name :op1 "波兰"))
        :aspect state)
    :op3 (s27f2 / 来自-01
        :ARG0 (s27p3 / person :quant 1)
        :ARG1 (s27au / country :name (s27aun / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27h / have-91
        :ARG1 (s27p4 / person :quant 1)
        :ARG2 (s27nat / 国籍
            :mod 双重
            :mod (s27dn / and
                :op1 (s27us / country :name (s27usn / name :op1 "美国"))
                :op2 (s27ca / country :name (s27can / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27f3 / 来自-01
        :ARG0 (s27p5 / person :quant 3 :mod 另外)
        :ARG1 (s27uk / country :name (s27ukn / name :op1 "英国"))
        :aspect state)
    :op6 (s27sv / 服役-01
        :ARG0 (s27p6 / person
            :quant 2
            :mod 曾
            :ARG0-of (s27wk2 / 工作-01 :mod 人道 :aspect activity))
        :place (s27mar / armed-organization
            :name (s27mn2 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28and / and
    :op1 (s28rq / 要求-03
        :ARG0 (s28f1 / 家属 :mod (s28au / country :name (s28aun / name :op1 "澳大利亚")))
        :ARG1 (s28q / 调查-01 :ARG1 (s28ev / 事件) :aspect process)
        :aspect state)
    :op2 (s28jj / 拒绝-01
        :ARG0 (s28f2 / 家属 :mod 美加)
        :ARG1 (s28ac / 接受-01
            :ARG0 s28f2
            :ARG1 (s28ap / 道歉-01
                :ARG0 (s28is / country :name (s28isn / name :op1 "以色列")))
            :aspect performance)
        :aspect performance)
    :op3 (s28op3 / 要求-03
        :ARG0 s28f2
        :ARG1 (s28zk / 展开-01
            :ARG1 (s28ind / 调查-01 :mod 独立)
            :aspect process)
        :aspect performance)
    :op4 (s28op4 / 要求-01
        :ARG0 s28f2
        :ARG1 (s28us / country :name (s28usn / name :op1 "美国"))
        :ARG2 (s28tz / 停止-01
            :ARG0 s28us
            :ARG1 (s28tg / 提供-01
                :ARG0 s28us
                :ARG1 武器
                :ARG2 (s28is2 / country :name (s28isn2 / name :op1 "以色列"))
                :aspect process)
            :aspect process)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29j / 计划-01
        :ARG0 (s29o / organization
            :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29xp / 协调-01
            :ARG0 s29o
            :ARG1 (s29sup / 供应-01
                :ARG0 s29o
                :ARG1 (s29fd / 粮食 :quant 340 :unit (s29gt / 公吨))
                :ARG2 (s29pl / 平民
                    :place (s29gz / local-region
                        :name (s29gzn / name :op1 "加沙")))
                :aspect process)
            :aspect process)
        :aspect process)
    :ARG2 (s29and / and
        :op1 (s29fz / 折返-01
            :ARG0 (s29sh / 船队
                :ARG0-of (s29yy / 运送-01 :ARG1 (s29wz / 粮食 :mod 救援)))
            :ARG1 (s29cy / country :name (s29cyn / name :op1 "塞浦路斯"))
            :temporal (s29dt / date-entity :month 4 :day 3)
            :aspect performance)
        :op2 (s29i2 / identity-91
            :ARG1 (s29lf / 粮食
                :quant (s29ap / 约 :op1 240)
                :unit (s29gt2 / 公吨)
                :ARG1-of (s29ca / 运载-01 :ARG0 s29sh))
            :ARG2 (s29bt / 批
                :ord (s29or / ordinal-entity :value 2)
                :part-of (s29aid / 粮食 :mod 援助))
            :aspect state)
        :op3 (s29i3 / identity-91
            :ARG1 (s29fb / 批次 :quant 100 :unit (s29gt3 / 公吨))
            :ARG2 (s29xi / 批
                :ord (s29or1 / ordinal-entity :value 1)
                :ARG1-of (s29uu / 卸下-01 :ARG0 s29o :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :overlap s1e)
               (s1e :after s2d)
               (s2d :after s3p)
               (s3p :after s4c)
               (s1dt :before s5dt)
               (s5dt :overlap s5a)
               (s1e :before s5a)
               (document-creation-time :before s7dt)
               (s7dt :overlap s7d)
               (document-creation-time :before s26dt)
               (s26dt :overlap s26yy))
    :modal ((root :modal author)
            (author :full-affirmative s1e)
            (author :full-affirmative s1p)
            (author :full-affirmative s1i)
            (author :full-affirmative s2a)
            (author :full-affirmative s2d)
            (author :full-affirmative s3p)
            (author :full-affirmative s3s)
            (author :full-affirmative s3a)
            (author :full-affirmative s3q)
            (author :full-affirmative s3hm)
            (author :full-affirmative s3t)
            (author :full-affirmative s3c)
            (author :full-affirmative s3e)
            (author :full-negative s3r)
            (author :full-affirmative s4c)
            (author :full-affirmative s4id)
            (author :full-affirmative s4e)
            (author :full-affirmative s4a1)
            (author :full-affirmative s4a2)
            (author :full-affirmative s4m)
            (author :full-affirmative s4mx)
            (author :full-affirmative s5a)
            (author :full-affirmative s5b)
            (author :full-affirmative s5w)
            (author :full-affirmative s5x)
            (author :full-affirmative s6f)
            (author :full-affirmative s6c)
            (author :full-affirmative s7d)
            (author :full-affirmative s8t)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8bz)
            (author :full-affirmative s8by)
            (author :full-affirmative s8zk)
            (author :full-affirmative s9w)
            (author :full-affirmative s9f)
            (author :full-negative s9m)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s10id)
            (author :full-affirmative s11id)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11tg)
            (author :full-affirmative s12k)
            (author :full-affirmative s12tt)
            (author :full-affirmative s12yq)
            (author :full-affirmative s13v)
            (author :full-affirmative s14g)
            (author :full-affirmative s14e)
            (author :full-affirmative s15h)
            (author :full-affirmative s15mv)
            (author :full-affirmative s15ec)
            (author :full-affirmative s15hu)
            (author :full-affirmative s16h)
            (author :full-affirmative s16x)
            (author :full-affirmative s17a)
            (author :full-affirmative s17m)
            (author :full-affirmative s17j)
            (author :full-affirmative s18hm)
            (author :full-affirmative s18h)
            (author :full-affirmative s18n)
            (author :full-affirmative s19xia)
            (author :full-affirmative s19c)
            (author :full-affirmative s19f)
            (author :full-affirmative s19lv)
            (author :full-affirmative s20i)
            (author :full-affirmative s20f)
            (author :full-affirmative s20xi)
            (author :full-affirmative s20b)
            (author :full-affirmative s21b)
            (author :full-affirmative s21hm)
            (author :full-affirmative s21an)
            (author :full-affirmative s21i1)
            (author :full-affirmative s21i2)
            (author :full-affirmative s21i3)
            (author :full-affirmative s22a)
            (author :full-affirmative s22b)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s24d)
            (author :full-affirmative s24t)
            (author :full-affirmative s25t)
            (author :full-affirmative s26yy)
            (author :full-affirmative s26zm)
            (author :full-affirmative s27id)
            (author :full-affirmative s27h)
            (author :full-affirmative s27sv)
            (author :full-affirmative s28rq)
            (author :full-affirmative s28jj)
            (author :full-affirmative s28ac)
            (author :full-affirmative s28op3)
            (author :full-affirmative s28op4)
            (author :full-affirmative s29xp)
            (author :full-affirmative s29sup)
            (author :full-affirmative s29fz)
            (author :full-affirmative s29i2)
            (author :full-affirmative s29i3)
            (s19mil :partial-affirmative s19f))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s20o)
            (s20o :same-entity s24c)
            (s24c :same-entity s29o)
            (s1c :same-entity s2c)
            (s2c :same-entity s17c)
            (s1e :same-event s2a)
            (s2a :same-event s3e)
            (s3e :same-event s4e)
            (s4e :same-event s21ds)
            (s1g :same-entity s3g)
            (s3g :same-entity s6g)
            (s6g :same-entity s9g)
            (s9g :same-entity s10g)
            (s4i :same-entity s5ii)
            (s5ii :same-entity s6i)
            (s6i :same-entity s8ii)
            (s4hm :same-entity s5h)
            (s12m :same-entity s15mil)
            (s15mil :same-entity s19mil)
            (s19mil :same-entity s20m)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / 案
        :topic (s1x / 遇袭-00
            :theme (s1q / 车队
                :possessor (s1o / organization
                    :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :place (s1g / local-region
                :name (s1n2 / name :op1 "加沙" :op2 "地带")))
        :aspect state)
    :ARG2 (s1e / 空袭-01
        :ARG0 (s1m / military
            :name (s1n3 / name :op1 "以色列" :op2 "国防军"))
        :ARG1 s1q
        :quant 3
        :instrument (s1d2 / 无人机)
        :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1v / evening))
        :temporal (s1p / 提供-01
            :ARG0 s1q
            :ARG1 (s1h / 援助-01
                :ARG1 (s1f / 粮食
                    :mod (s1j / 人道)))
            :aspect activity)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / 袭击-01
    :mod (s2t / 这)
    :cause-of (s2d / 身亡-01
        :ARG0 (s2p / 人
            :mod (s2h / 人道)
            :quant 7
            :part-of (s2q / 车队))
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3d / 宣布-01
        :ARG0 (s3o / organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3r / 援助-01
                :mod (s3h / 人道)
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :temporal (s3f / 后
            :op1 (s3ev / 空袭-01 :aspect performance))
        :aspect performance)
    :op2 (s3i / 指出-01
        :ARG0 s3o
        :ARG1 (s3j / 饶恕-01
            :ARG1 (s3k / 行为
                :topic (s3w / 作为-01
                    :ARG1 (s3q / 粮食)
                    :ARG2 (s3u / 武器
                        :mod (s3v / 战争))
                    :aspect state))
            :polarity -
            :quote s3i
            :aspect state)
        :aspect performance)
    :op3 (s3z / 表示-01
        :ARG0 (s3l / 领袖
            :mod (s3m / 国家))
        :ARG1 (s3and / and
            :op1 (s3sh / 震惊-01
                :quote s3z
                :aspect state)
            :op2 (s3cd / 谴责-01
                :ARG0 s3l
                :ARG1 s3ev
                :quote s3z
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4k / 坚持-01
        :ARG0 (s4y / country
            :name (s4n / name :op1 "以色列"))
        :ARG1 (s4i / identity-91
            :ARG1 (s4e / 空袭-01
                :mod (s4t / 这)
                :reason (s4f / 以为-01
                    :ARG0 s4y
                    :ARG1 (s4g / 混入-01
                        :ARG0 (s4h / 成员
                            :mod (s4m / 武装)
                            :mod (s4hm / 哈马斯))
                        :ARG1 (s4q / 车队)
                        :aspect performance)
                    :aspect state)
                :aspect performance)
            :ARG2 (s4z / 意外
                :mod (s4bu / 不幸))
            :aspect state)
        :aspect state)
    :ARG2 (s4a / and
        :op1 (s4ad / 承认-01
            :ARG0 s4y
            :ARG1 (s4r2 / 责任)
            :temporal (s4li / 立刻)
            :aspect performance)
        :op2 (s4ad2 / 道歉-01
            :ARG0 s4y
            :aspect performance)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发动-01
        :ARG0 (s5h / organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5f / event
            :name (s5fn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5r / 反击-01
        :ARG0 (s5i / country
            :name (s5in / name :op1 "以色列"))
        :ARG1 s5h
        :temporal (s5ss / 随即)
        :aspect performance)
    :op3 (s5w / 宣战-01
        :ARG0 s5i
        :ARG1 s5h
        :aspect performance)
    :op4 (s5x / 爆发-01
        :ARG1 (s5ww / war
            :ARG0 s5i
            :ARG1 s5h)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 面临-00
    :ARG0 (s6g / local-region
        :name (s6n / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6fm / 饥荒
        :mod (s6rn / 人为)
        :mod (s6big / 大))
    :temporal (s6h / 后
        :op1 (s6t / 此))
    :reason (s6b / 封锁-01
        :ARG0 (s6ct / country
            :name (s6cn / name :op1 "以色列"))
        :ARG1 s6g
        :aspect performance)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7p / 人
        :quant 173
        :unit (s7u / 名)
        :part-of (s7o / organization
            :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")))
    :mod (s7y / 已)
    :temporal (s7d2 / date-entity :year 2024 :month 4 :day 2)
    :place (s7act / 行动)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 通过-01
        :ARG0 (s8j / 人
            :mod (s8k / international-organization
                :name (s8kn / name :op1 "联合国" :op2 "国际法院")))
        :ARG1 (s8l / 裁决
            :mod (s8lm / 临时))
        :temporal (s8t / 前
            :op1 (s8d / temporal-quantity :quant 3 :unit (s8u / 天)))
        :aspect performance)
    :op2 (s8c / 要求-01
        :ARG0 s8j
        :ARG1 (s8isr / country
            :name (s8isn / name :op1 "以色列"))
        :ARG2 (s8m / 必须-01
            :ARG1 (s8g / 保证-01
                :ARG0 s8isr
                :ARG1 (s8r / 进入-01
                    :ARG0 (s8sup / 物资
                        :mod (s8yuan / 救援))
                    :ARG1 (s8gz / local-region
                        :name (s8gn / name :op1 "加沙"))
                    :aspect process)
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op3 (s8o / 展开-01
        :ARG0 s8isr
        :ARG1 (s8rs / 救援-01
            :mod (s8hm / 人道主义)
            :aspect process)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9j / 裁决
        :mod (s9lm / 临时))
    :ARG1 (s9c / and-but
        :op1 (s9i / identity-91
            :ARG1 (s9g / local-region
                :name (s9gn / name :op1 "加沙"))
            :ARG2 (s9cr / 危机
                :mod (s9fm / 饥荒))
            :polarity -
            :quote s9w
            :aspect state)
        :op2 (s9f / 饥荒
            :mod (s9big / 大)
            :quote s9w
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :ARG0 (s10ob / 人
        :mod (s10un / organization
            :name (s10n / name :op1 "联合国")))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10p / 人
            :quant 31)
        :reason (s10y / or
            :op1 (s10yy / 营养
                :polarity -)
            :op2 (s10z / 脱水))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11root / and
    :op1 (s11i / identity-91
        :ARG1 (s11o / organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房")
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯"))
                :aspect performance))
        :ARG2 (s11g / 组织
            :mod (s11hm / 人道主义))
        :aspect state)
    :op2 (s11z / 致力-01
        :ARG0 s11o
        :ARG1 (s11t / 提供-01
            :ARG0 s11o
            :ARG1 (s11f / 援助-01
                :ARG1 (s11fd / 食品))
            :ARG2 (s11d / 灾民)
            :aspect process)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 开火-01
        :ARG0 (s12sn / 狙击手
            :part-of (s12m / military
                :name (s12mn / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12c / 汽车
            :possessor (s12o / organization
                :name (s12n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12t / 前
            :op1 (s12d / temporal-quantity :quant 2 :unit (s12u / 天)))
        :mod (s12y / 曾)
        :aspect performance)
    :op2 (s12p / 投诉-01
        :ARG0 s12o
        :ARG2 (s12i / country
            :name (s12in / name :op1 "以色列"))
        :temporal (s12z / 立刻)
        :aspect performance)
    :op3 (s12q / 要求-03
        :ARG0 s12o
        :ARG1 (s12r / 保障-01
            :ARG0 s12i
            :ARG1 (s12s / 安全
                :possessor (s12w / 人员
                    :mod (s12h / 人道)
                    :mod (s12g / 工作))))
        :aspect performance)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 卸下-01
    :ARG0 (s13o / organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13q / 约 :op1 100)
        :unit (s13u / 公吨)
        :purpose (s13g / 救援-01
            :mod (s13h / 人道主义)
            :aspect performance))
    :source (s13sh / 货船
        :place (s13port / 港口
            :mod (s13nb / 北部)
            :place (s13gz / local-region
                :name (s13gzn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13t / 前
        :op1 (s13e / 空袭-01
            :aspect performance)
        :duration (s13d / temporal-quantity :quant 1 :unit (s13u2 / 小时)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 前往-01
    :ARG0 (s14t / 货车
        :ARG0-of (s14tr / 运送-01
            :ARG1 (s14sup / 物资
                :mod (s14yy / 救援))
            :aspect performance)
        :possessor (s14org / organization
            :name (s14on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
    :ARG1 (s14wh / 仓库
        :place (s14dd / city
            :name (s14dn / name :op1 "代尔拜莱赫"))
        :purpose (s14pu / 存放-01
            :ARG1 (s14fd / 粮食
                :mod (s14yy2 / 救援))
            :aspect process))
    :companion (s14cv / 车队
        :quant 3
        :unit (s14cl / 辆))
    :temporal (s14tp / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15root / and
    :op1 (s15h / 命中-01
        :ARG0 (s15w / 导弹
            :mod (s15xx / 小型)
            :mod (s15jm / 精确))
        :ARG1 (s15car / 汽车
            :ord (s15o / ordinal-entity :value 1))
        :temporal (s15tp / 后
            :op1 (s15and / and
                :op1 (s15a / 卸下-01
                    :ARG0 (s15cv / 车队)
                    :ARG1 (s15gr / 粮食)
                    :aspect performance)
                :op2 (s15l / 离开-01
                    :ARG0 s15cv
                    :ARG1 (s15wh / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15mv / 移动-01
        :ARG1 (s15p / 人员
            :ARG0-of (s15sv / 存活-01
                :aspect state))
        :goal (s15c2 / 车
            :ord (s15o2 / ordinal-entity :value 2))
        :aspect performance)
    :op3 (s15esc / 逃跑-01
        :ARG0 s15p
        :aspect performance)
    :op4 (s15hl / 呼救-01
        :ARG0 s15p
        :ARG1 (s15sup / 上级)
        :instrument (s15rd / 无线电)
        :aspect performance)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16and / and
    :op1 (s16h / 命中-01
        :ARG0 (s16m / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity :value 2))
        :temporal (s16b / 后
            :op1 (s16dr / 行驶-01
                :ARG0 s16c
                :duration (s16q / temporal-quantity
                    :quant (s16x / 数 :op1 10)
                    :unit (s16u / 秒钟))
                :aspect performance))
        :mod (s16also / 也)
        :aspect performance)
    :op2 (s16d / 离-02
        :ARG0 s16c
        :ARG1 (s16t / 车
            :ord (s16o2 / ordinal-entity :value 1))
        :ARG2 (s16dq / distance-quantity
            :quant (s16j / 约 :op1 900)
            :unit (s16mi / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17e / 袭击-01
        :ARG0 (s17dr / 无人机
            :ord (s17or / ordinal-entity :value 3))
        :ARG1 (s17s / 人
            :ARG0-of (s17sv / 存活-01
                :aspect state))
        :temporal (s17p / 后
            :op1 (s17dv / 驶离-01
                :ARG0 s17s
                :ARG1 (s17c2 / 车
                    :ord (s17o2 / ordinal-entity :value 2))
                :aspect performance))
        :cause-of (s17d / 身亡-01
            :ARG0 (s17w / 人
                :mod (s17h / 人道)
                :quant 7
                :part-of (s17cv / 车队))
            :aspect performance)
        :aspect performance)
    :ARG2 (s17mv / 移动-01
        :ARG1 s17s
        :goal (s17c3 / 车
            :ord (s17o3 / ordinal-entity :value 3))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18and / and
    :op1 (s18r / 命中-01
        :ARG1 (s18car / 车
            :mod (s18ev / 每)
            :quant 1
            :unit (s18uu / 辆))
        :mod (s18jh / 几乎)
        :manner (s18jq / 精确)
        :temporal (s18gc / 过程)
        :aspect performance)
    :op2 (s18b / 命中-01
        :ARG1 (s18c / 车
            :ord (s18o / ordinal-entity :value 2))
        :mod (s18g / 更)
        :manner (s18dd / 直接)
        :aspect performance)
    :op3 (s18ex / 逃离-01
        :ARG0 (s18people / 人)
        :extent (s18dq / distance-quantity
            :quant 2.43
            :unit (s18km / 公里))
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19root / 称-02
    :ARG0 (s19isr / military
        :name (s19isn / name :op1 "以军"))
    :ARG1 (s19b / but-91
        :ARG1 (s19x / 下达-01
            :ARG0 (s19dep / 部门)
            :ARG1 (s19atk / 攻击-01
                :ARG1 (s19cv / 车队
                    :possessor (s19org / organization
                        :name (s19on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :aspect performance)
            :ARG2 (s19op / 人
                :mod (s19dr / 无人机))
            :quote s19root
            :aspect performance)
        :ARG2 (s19ll / 离开-01
            :ARG0 s19cv
            :ARG1 (s19wh / 仓库)
            :manner (s19rt / 路线)
            :quote s19root
            :aspect performance))
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20root / 指出-01
    :ARG0 (s20o / organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20hc / have-concession-91
        :ARG1 (s20ak / 发动-01
            :ARG0 (s20isr / military
                :name (s20isn / name :op1 "以军"))
            :ARG1 (s20x / 袭击-01
                :ARG1 (s20cv / 车队)
                :place (s20z / 地带
                    :mod (s20q / 去)
                    :mod (s20cf / 冲突))
                :aspect performance)
            :aspect performance)
        :concession (s20c / 印有-01
            :ARG0 (s20sign / 标志
                :possessor s20o)
            :ARG1 (s20ro / 车顶)
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21root / and
    :op1 (s21r / 报导-01
        :ARG0 (s21o / organization
            :name (s21on / name :op1 "啤令猫"))
        :ARG1 (s21c / have-mod-91
            :ARG1 (s21e / 空袭-01
                :mod (s21t / 这次)
                :aspect performance)
            :ARG2 (s21f / 特征
                :mod (s21ism / 精准))
            :aspect state)
        :aspect performance)
    :op2 (s21g / identity-91
        :ARG1 (s21pos / 坐标
            :mod (s21gp / 全球定位)
            :possessor (s21e2 / 空袭-01
                :ord (s21od / ordinal-entity :value 1)
                :aspect performance))
        :ARG2 (s21lat / 坐标
            :quant 31.4118)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22root / and
    :op1 (s22a / 相隔-01
        :ARG0 (s22p / 位置
            :possessor (s22e / 空袭-01
                :ord (s22o / ordinal-entity :value 2)
                :aspect performance))
        :ARG1 (s22d / distance-quantity
            :quant 800
            :unit (s22mi / 米))
        :aspect state)
    :op2 (s22b / 相隔-01
        :ARG0 (s22p2 / 位置
            :possessor (s22e2 / 空袭-01
                :ord (s22o2 / ordinal-entity :value 3)
                :aspect performance))
        :ARG1 (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22km / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23root / and
    :op1 (s23a / 指定-01
        :ARG0 (s23isr / country
            :name (s23n / name :op1 "以色列"))
        :ARG1 (s23rd / 道路
            :topic (s23ev / 遇袭-00
                :quant 2
                :aspect performance))
        :ARG2 (s23road / 道路
            :mod (s23ha / 人道主义)
            :ARG1-of (s23acc / 可-02
                :ARG1 s23rd
                :aspect state))
        :aspect performance)
    :op2 (s23b / have-place-91
        :ARG1 (s23ev2 / 遇袭-00
            :ord (s23od3 / ordinal-entity :value 3)
            :aspect performance)
        :ARG2 (s23side / 旁边
            :op1 (s23road2 / 公路
                :mod (s23zh / 这)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24root / but-91
    :ARG1 (s24tr / 移送-01
        :ARG1 (s24p / 人
            :quant 7
            :mod (s24hu / 人道)
            :part-of (s24o / organization
                :name (s24on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :ARG2 (s24h / building
            :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24c / city
                :name (s24cn / name :op1 "代尔拜莱赫" :op2 "市")))
        :source (s24rcs / organization
            :name (s24rn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :purpose (s24jz / 抢救-01
            :ARG1 s24p
            :aspect process)
        :aspect performance)
    :ARG2 (s24d / 不治-01
        :ARG0 s24p
        :temporal (s24z / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25t / 运-02
    :ARG1 (s25b / 遗体)
    :ARG2 (s25h / 医院
        :place (s25r / local-region
            :name (s25n / name :op1 "加沙" :op2 "南部")))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26root / but-91
    :ARG1 (s26t / 运回-01
        :ARG1 (s26b / 遗体
            :quant 6
            :mod (s26ex / 外籍))
        :ARG2 (s26o / 国家
            :mod (s26yj / 原居))
        :path (s26eg / country
            :name (s26egn / name :op1 "埃及"))
        :temporal (s26dt / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26bu / 葬-00
        :ARG1 (s26em / 雇员
            :place (s26ps / country
                :name (s26pn / name :op1 "巴勒斯坦")))
        :place (s26ga / local-region
            :name (s26gn / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27p1 / 人
        :quant 1
        :place (s27c1 / country
            :name (s27n1 / name :op1 "巴勒斯坦")))
    :op2 (s27p2 / 人
        :quant 1
        :source (s27c2 / country
            :name (s27n2 / name :op1 "波兰")))
    :op3 (s27p3 / 人
        :quant 1
        :source (s27c3 / country
            :name (s27n3 / name :op1 "澳大利亚")))
    :op4 (s27p4 / 人
        :quant 1
        :mod (s27c4 / country
            :name (s27n4 / name :op1 "美国"))
        :mod (s27c5 / country
            :name (s27n5 / name :op1 "加拿大")))
    :op5 (s27p5 / 人
        :quant 3
        :source (s27c6 / country
            :name (s27n6 / name :op1 "英国")))
    :op6 (s27sv / 服役-01
        :ARG0 (s27p6 / 人
            :quant 2
            :part-of s27p5)
        :place (s27mar / armed-organization
            :name (s27mn / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28root / and
    :op1 (s28a / 要求-03
        :ARG0 (s28f1 / 家属
            :place (s28au / country
                :name (s28aun / name :op1 "澳大利亚")))
        :ARG1 (s28ci / 调查-01
            :ARG1 (s28ev / 事件)
            :topic (s28ct / 涉及-01
                :ARG0 s28ev
                :ARG1 (s28war / 罪行
                    :mod (s28wz / 战争))
                :aspect state)
            :aspect process)
        :aspect performance)
    :op2 (s28b / 拒绝-01
        :ARG0 (s28f2 / 家属
            :place (s28us / country
                :name (s28usn / name :op1 "美加")))
        :ARG1 (s28jsh / 接受-01
            :ARG0 s28f2
            :ARG1 (s28apo / 道歉-01
                :ARG0 (s28isr / country
                    :name (s28isn / name :op1 "以色列"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s28c / 要求-03
        :ARG0 s28f2
        :ARG1 (s28dh / 展开-01
            :ARG0 s28f2
            :ARG1 (s28ind / 调查-01
                :mod (s28dl / 独立)
                :aspect process)
            :aspect performance)
        :aspect performance)
    :op4 (s28d / 要求-02
        :ARG0 s28f2
        :ARG1 (s28us2 / country
            :name (s28usn2 / name :op1 "美国"))
        :ARG2 (s28stop / 停止-01
            :ARG0 s28us2
            :ARG1 (s28wp / 提供-01
                :ARG0 s28us2
                :ARG1 (s28wpn / 武器)
                :ARG2 s28isr
                :aspect process)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29root / and
    :op1 (s29but / but-91
        :ARG1 (s29p / 计划-01
            :ARG0 (s29o / organization
                :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1 (s29c / 协调-01
                :ARG0 s29o
                :ARG1 (s29su / 供应-01
                    :ARG1 (s29food / 粮食
                        :quant 340
                        :unit (s29ton / 公吨))
                    :ARG2 (s29pl / 人
                        :mod (s29pz / 平民)
                        :place (s29gz / local-region
                            :name (s29gn / name :op1 "加沙")))
                    :aspect process)
                :aspect process)
            :aspect state)
        :ARG2 (s29s / 折返-01
            :ARG0 (s29fl / 船队
                :ord (s29o2 / ordinal-entity :value 2))
            :ARG1 (s29cy / country
                :name (s29cyn / name :op1 "塞浦路斯"))
            :temporal (s29h / 后
                :op1 (s29pz2 / 暂停-01
                    :ARG0 s29o
                    :ARG1 (s29hu / 行动
                        :mod (s29hm / 人道主义)
                        :place s29gz)
                    :aspect performance))
            :temporal (s29dt / date-entity :month 4 :day 3)
            :aspect performance))
    :op2 (s29id / identity-91
        :ARG1 (s29ld / 粮食
            :quant (s29ap / 约 :op1 240)
            :unit (s29ton2 / 公吨))
        :ARG2 (s29bat / 批
            :ord (s29o3 / ordinal-entity :value 2)
            :part-of (s29aid / 粮食
                :mod (s29yj / 援助)))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1e)
               (document-creation-time :before s5d)
               (s5d :overlap s5b)
               (document-creation-time :before s7d2)
               (s7d2 :overlap s7d)
               (document-creation-time :before s26dt)
               (s26dt :overlap s26t)
               (document-creation-time :before s29dt)
               (s29dt :overlap s29s)
               (s1e :after s3d)
               (s3d :after s4k)
               (s1e :overlap s15h)
               (s12b :after s13a)
               (s13a :after s14a)
               (s14a :after s15h)
               (s15h :after s16h)
               (s16h :after s17e)
               (s24tr :after s25t)
               (s25t :after s26t))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1x)
            (author :full-affirmative s1e)
            (author :full-affirmative s1p)
            (author :full-affirmative s1h)
            (author :full-affirmative s2a)
            (author :full-affirmative s2d)
            (author :full-affirmative s3d)
            (author :full-affirmative s3p)
            (author :full-affirmative s3r)
            (author :full-affirmative s3ev)
            (author :full-affirmative s3i)
            (author :full-negative s3j)
            (author :full-affirmative s3w)
            (author :full-affirmative s3z)
            (author :full-affirmative s3sh)
            (author :full-affirmative s3cd)
            (author :full-affirmative s4k)
            (author :full-affirmative s4i)
            (author :full-affirmative s4e)
            (author :full-affirmative s4f)
            (author :full-affirmative s4g)
            (author :full-affirmative s4ad)
            (author :full-affirmative s4ad2)
            (author :full-affirmative s5b)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5x)
            (author :full-affirmative s6a)
            (author :full-affirmative s6b)
            (author :full-affirmative s7d)
            (author :full-affirmative s8b)
            (author :full-affirmative s8c)
            (author :full-affirmative s8m)
            (author :full-affirmative s8g)
            (author :neutral-affirmative s8r)
            (author :full-affirmative s8o)
            (author :full-affirmative s8rs)
            (author :full-affirmative s9w)
            (author :full-negative s9i)
            (author :full-affirmative s9f)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11z)
            (author :full-affirmative s11t)
            (author :full-affirmative s11f)
            (author :full-affirmative s12b)
            (author :full-affirmative s12p)
            (author :full-affirmative s12q)
            (author :full-affirmative s12r)
            (author :full-affirmative s13a)
            (author :full-affirmative s13g)
            (author :full-affirmative s13e)
            (author :full-affirmative s14a)
            (author :full-affirmative s14tr)
            (author :full-affirmative s14pu)
            (author :full-affirmative s15h)
            (author :full-affirmative s15a)
            (author :full-affirmative s15l)
            (author :full-affirmative s15mv)
            (author :full-affirmative s15sv)
            (author :full-affirmative s15esc)
            (author :full-affirmative s15hl)
            (author :full-affirmative s16h)
            (author :full-affirmative s16dr)
            (author :full-affirmative s16d)
            (author :full-affirmative s17e)
            (author :full-affirmative s17dv)
            (author :full-affirmative s17d)
            (author :full-affirmative s17mv)
            (author :full-affirmative s17sv)
            (author :full-affirmative s18r)
            (author :full-affirmative s18b)
            (author :full-affirmative s18ex)
            (author :full-affirmative s19root)
            (author :full-affirmative s19x)
            (author :full-affirmative s19atk)
            (author :full-affirmative s19ll)
            (author :full-affirmative s20root)
            (author :full-affirmative s20ak)
            (author :full-affirmative s20x)
            (author :full-affirmative s20c)
            (author :full-affirmative s21r)
            (author :full-affirmative s21c)
            (author :full-affirmative s21e)
            (author :full-affirmative s21g)
            (author :full-affirmative s21e2)
            (author :full-affirmative s22a)
            (author :full-affirmative s22b)
            (author :full-affirmative s22e)
            (author :full-affirmative s22e2)
            (author :full-affirmative s23a)
            (author :full-affirmative s23b)
            (author :full-affirmative s23acc)
            (author :full-affirmative s23ev)
            (author :full-affirmative s23ev2)
            (author :full-affirmative s24tr)
            (author :full-affirmative s24jz)
            (author :full-affirmative s24d)
            (author :full-affirmative s25t)
            (author :full-affirmative s26t)
            (author :full-affirmative s26bu)
            (author :full-affirmative s27sv)
            (author :full-affirmative s28a)
            (author :full-affirmative s28ci)
            (author :full-affirmative s28ct)
            (author :full-affirmative s28b)
            (author :full-affirmative s28jsh)
            (author :full-affirmative s28apo)
            (author :full-affirmative s28c)
            (author :full-affirmative s28dh)
            (author :full-affirmative s28ind)
            (author :full-affirmative s28d)
            (author :full-affirmative s28stop)
            (author :full-affirmative s28wp)
            (author :full-affirmative s29p)
            (author :full-affirmative s29c)
            (author :full-affirmative s29su)
            (author :full-affirmative s29pz2)
            (author :full-affirmative s29s)
            (author :full-affirmative s29id))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14org)
            (s14org :same-entity s19org)
            (s19org :same-entity s20o)
            (s20o :same-entity s24o)
            (s24o :same-entity s29o)
            (s1q :same-entity s2q)
            (s2q :same-entity s14cv)
            (s14cv :same-entity s15cv)
            (s15cv :same-entity s17cv)
            (s17cv :same-entity s19cv)
            (s19cv :same-entity s20cv)
            (s1m :same-entity s19isr)
            (s19isr :same-entity s20isr)
            (s4y :same-entity s5i)
            (s5i :same-entity s8isr)
            (s8isr :same-entity s12i)
            (s12i :same-entity s23isr)
            (s23isr :same-entity s28isr)
            (s2p :same-entity s17w)
            (s17w :same-entity s24p)
            (s1g :same-entity s3g)
            (s3g :same-entity s6g)
            (s6g :same-entity s8gz)
            (s8gz :same-entity s9g)
            (s9g :same-entity s29gz)
            (s1e :same-event s2a)
            (s2a :same-event s3ev)
            (s3ev :same-event s4e)
            (s4e :same-event s13e)
            (s13e :same-event s21e)
            (s17e :subset-of s1e))
    )

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1x14 / 案
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x15 / 遇袭-00
                :ARG0 (s1x16 / 车队
                    :possessor-of (s1i6 / international-organization
                        :name (s1n7 / name
                            :op1 "世界"
                            :op2 "中央"
                            :op3 "厨房")))
                :place (s1l / local-region
                    :name (s1n / name
                        :op1 "加沙"))
                :aspect performance)))
    :ARG2 (s1x4 / 事件
        :mod (s1x / 空袭-01
            :ARG0 (s1a / armed-organization
                :name (s1n3 / name
                    :op1 "国防军")
                :possessor-of (s1c / country
                    :name (s1n2 / name
                        :op1 "以色列")))
            :ARG1 (s1x2 / 车队
                :possessor-of (s1i4 / international-organization
                    :name (s1n4 / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")
                    :ARG1-of (s1i5 / identity-91
                        :ARG2 (s1x6 / 组织
                            :mod (s1x7 / 人道主义)))))
            :instrument (s1x5 / 无人机)
            :frequency 3
            :manner (s1x3 / 连续)
            :temporal (s1t / temporal-quantity
                :year 2024
                :month 4
                :day 1
                :dayperiod (s1x8 / 晚))
            :temporal (s1x9 / 提供-01
                :ARG0 s1i4
                :ARG1 (s1x10 / 援助-01
                    :ARG1 (s1x11 / 粮食)
                    :mod (s1x12 / 人道)
                    :aspect process)
                :place (s1c2 / city
                    :name (s1n5 / name
                        :op1 "代尔拜莱赫")
                    :part (s1x13 / 中部
                        :part (s1l2 / local-region
                            :name (s1n6 / name
                                :op1 "加沙"
                                :op2 "地带"))))
                :aspect activity)
            :aspect performance
            :unit (s1x17 / 次)))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2x4 / 身亡-01
        :ARG0 (s2x6 / 工作者
            :mod (s2x7 / 人道)
            :quant 7
            :unit "名"
            :part (s2x8 / 车队))
        :aspect performance)
    :ARG2 (s2x2 / 袭击-01
        :mod (s2x / 这场)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3i2 / international-organization
            :name (s3n / name
                :op1 "世界"
                :op2 "中央"
                :op3 "厨房")
            :polarity -)
        :ARG1 (s3x2 / 暂停-01
            :ARG1 (s3x3 / 行动-01
                :mod (s3x4 / 人道)
                :mod (s3x18 / 援助-01)
                :place (s3l / local-region
                    :name (s3n2 / name
                        :op1 "加沙"
                        :op2 "地带"))
                :possessor s3i2)
            :aspect performance)
        :aspect performance)
    :op2 (s3x5 / 指出-01
        :ARG0 s3i2
        :ARG1 (s3x6 / 饶恕-01
            :ARG1 (s3x7 / 行为
                :ARG1-of (s3i3 / identity-91
                    :ARG2 (s3a2 / and
                        :op1 (s3x8 / 作为-02
                            :ARG0 (s3x9 / 粮食)
                            :ARG1 (s3x10 / 武器
                                :mod (s3x20 / 战争))
                            :aspect state)
                        :op2 (s3x21 / 袭击-01
                            :ARG1 (s3x22 / 援助者
                                :mod (s3x23 / 人道))
                            :aspect performance))))
            :aspect state
            :polarity -)
        :aspect performance)
    :op3 (s3a3 / and
        :op1 (s3x11 / 表示-01
            :ARG0 (s3x12 / 领袖
                :possessor-of (s3x13 / 国
                    :mod (s3x14 / 各)
                    :part (s3x26 / 世界)))
            :aspect performance)
        :op2 (s3x15 / 谴责-01
            :ARG0 s3x12
            :ARG1 (s3x24 / 事件
                :ARG1-of (s3i4 / identity-91
                    :ARG2 (s3x25 / 空袭-01
                        :aspect performance)))
            :aspect performance))
    :temporal (s3x16 / 后
        :op1 (s3x17 / 发生-01
            :ARG0 s3x24
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4c / contrast-01
    :op1 (s4a / and
        :op1 (s4x / 承认-01
            :ARG0 (s4c2 / country
                :name (s4n / name
                    :op1 "以色列"))
            :ARG1 (s4x2 / 责任)
            :temporal (s4x3 / 立刻)
            :aspect performance)
        :op2 (s4x4 / 道歉-01
            :ARG0 s4c2
            :aspect performance))
    :op2 (s4x5 / 坚持-01
        :ARG0 s4c2
        :ARG1 (s4i2 / identity-91
            :ARG1 (s4x10 / 空袭-01
                :mod (s4x11 / 这次)
                :aspect performance)
            :ARG2 (s4x6 / 意外
                :mod (s4x12 / 不幸)
                :ARG1-of (s4x13 / 导致-01
                    :ARG0 (s4x14 / 以为-01
                        :ARG0 s4c2
                        :ARG1 (s4x15 / 混入-01
                            :ARG0 (s4x17 / 成员
                                :mod (s4x18 / 武装-01
                                    :aspect performance)
                                :ARG1-of (s4h / have-org-role-92
                                    :ARG2 (s4x19 / 哈马斯)))
                            :ARG1 (s4x20 / 车队)
                            :aspect performance)
                        :manner (s4x16 / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c2 / consecutive
    :op1 (s5x / 发动-01
        :ARG0 (s5a2 / armed-organization
            :name (s5n4 / name
                :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5n3 / name
                :op1 "阿克萨"
                :op2 "洪水"
                :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5a / and
        :op1 (s5x5 / 予以-01
            :ARG0 (s5c / country
                :name (s5n2 / name
                    :op1 "以色列"))
            :ARG1 (s5x6 / 反击-01
                :aspect performance)
            :aspect performance)
        :op2 (s5x4 / 宣战-01
            :ARG0 s5c
            :ARG1 s5a
            :aspect performance))
    :op3 (s5x2 / 爆发-01
        :ARG1 (s5w / war
            :name (s5n / name
                :op1 "以色列"
                :op2 "—"
                :op3 "哈马斯"
                :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 面临-01
    :ARG0 (s6l / local-region
        :name (s6n2 / name
            :op1 "加沙"
            :op2 "地带"))
    :ARG1 (s6x4 / 饥荒
        :mod (s6x5 / 大)
        :mod (s6x6 / 人为))
    :aspect state
    :cause (s6x2 / 缘故
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6x3 / 封锁-01
                :ARG0 (s6c2 / country
                    :name (s6n / name
                        :op1 "以色列"))
                :ARG1 s6l
                :aspect performance)))
    :temporal (s6x7 / 后
        :op1 (s6x8 / 此)))

# ::snt 7
# sentence level graph:
(s7x / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7x4 / 名)
        :ARG0-of (s7x5 / 工作-01
            :aspect habitual
            :place (s7i2 / international-organization
                :name (s7n2 / name
                    :op1 "联合国"
                    :op2 "近东"
                    :op3 "巴勒斯坦"
                    :op4 "难民"
                    :op5 "救济"
                    :op6 "和"
                    :op7 "工程"
                    :op8 "处")
                :ARG1-of (s7x6 / 简称-01
                    :ARG2 (s7u / unrwa)
                    :aspect state)
                :ARG0-of (s7x7 / 提供-01
                    :ARG1 (s7x9 / 援助-01
                        :mod (s7x11 / 人道主义))
                    :ARG2 (s7x8 / 平民
                        :place (s7l / local-region
                            :name (s7n / name
                                :op1 "加沙")))
                    :aspect activity))))
    :mod (s7a / 已)
    :aspect performance
    :temporal (s7x2 / 至
        :op1 (s7d / date-entity
            :year 2024
            :month 4
            :day 2))
    :temporal (s7x3 / 行动-01
        :aspect activity))

# ::snt 8
# sentence level graph:
(s8a2 / and
    :op1 (s8x / 通过-01
        :ARG0 (s8x22 / 法官
            :ARG3-of (s8h / have-org-role-92
                :ARG2 (s8i2 / international-organization
                    :name (s8n5 / name
                        :op1 "联合国"
                        :op2 "国际法院")))
            :ARG0-of (s8x23 / 参与-01
                :ARG1 (s8x24 / 审理-01
                    :ARG1 (s8x25 / 诉-00
                        :ARG0 (s8c / country
                            :name (s8n3 / name
                                :op1 "南非"))
                        :ARG1 (s8c2 / country
                            :name (s8n4 / name
                                :op1 "以色列"))
                        :ARG2 (s8x7 / 犯下-01
                            :ARG0 s8c2
                            :ARG1 (s8x26 / 罪
                                :mod (s8x27 / 灭绝-01
                                    :ARG1 (s8x28 / 种族)
                                    :aspect performance))
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s8x21 / 裁决-01
            :aspect performance)
        :mod (s8x31 / 一致)
        :aspect performance)
    :op2 (s8x30 / 要求-02
        :ARG0 s8x22
        :ARG1 s8c2
        :ARG2 (s8a / and
            :op1 (s8x11 / 保证-01
                :ARG1 (s8x12 / 进入-01
                    :ARG0 (s8x16 / 物资
                        :mod (s8x17 / 救援-01
                            :aspect performance))
                    :ARG1 (s8l / local-region
                        :name (s8n2 / name
                            :op1 "加沙"))
                    :ARG1-of (s8x14 / 阻碍-01
                        :mod (s8x15 / 任何)
                        :polarity -
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :op2 (s8x5 / 保证-01
                :ARG1 (s8x6 / 供应-01
                    :ARG1 (s8x8 / 水电
                        :ARG1-of (s8x9 / 需-01
                            :ARG0 (s8x10 / 生活
                                :mod (s8x13 / 基本))
                            :aspect state))
                    :ARG2 s8l
                    :aspect activity)
                :aspect state)
            :op3 (s8x2 / 展开-01
                :ARG1 (s8x3 / 救援-01
                    :mod (s8x4 / 人道主义))
                :aspect activity))
        :aspect performance)
    :temporal (s8t / temporal-quantity
        :quant 3
        :unit (s8x19 / 天)
        :mod (s8x18 / 前
            :op1 (s8x20 / 事发-01)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9x / 写道-01
    :ARG1 (s9a / and-but
        :op1 (s9x7 / 面临-01
            :ARG0 (s9l / local-region
                :name (s9n / name
                    :op1 "加沙"))
            :ARG1 (s9x5 / 危机
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9x6 / 大饥荒)))
            :aspect activity)
        :op2 (s9x4 / 发生-01
            :ARG0 (s9x8 / 大饥荒)
            :ARG1 s9l
            :aspect activity)
        :quote s9x)
    :ARG2 (s9x2 / 裁决-01
        :mod (s9x3 / 临时)
        :aspect performance)
    :aspect state)

# ::snt 10
# sentence level graph:
(s10x11 / 报告-01
    :ARG0 (s10x12 / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10i2 / international-organization
                :name (s10n / name
                    :op1 "联合国"))))
    :ARG1 (s10x / 死亡-01
        :ARG0 (s10o / or
            :op1 (s10x3 / 营养不良-01)
            :op2 (s10x2 / 脱水-01))
        :ARG1 (s10x6 / 人
            :quant 31
            :ARG2-of (s10i3 / include-91
                :ARG1 (s10x4 / 人
                    :quant 27
                    :ARG1-of (s10i4 / identity-91
                        :ARG2 (s10x5 / 儿童)
                        :aspect state))))
        :place (s10l / local-region
            :name (s10n2 / name
                :op1 "加沙"))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a2 / and
    :op1 (s11i2 / identity-91
        :ARG1 (s11i3 / international-organization
            :name (s11n2 / name
                :op1 "世界"
                :op2 "中央"
                :op3 "厨房"))
        :ARG2 (s11x / 组织
            :ARG1-of (s11x16 / 创办-01
                :ARG0 (s11p / person
                    :name (s11n / name
                        :op1 "何塞"
                        :op2 "·"
                        :op3 "安德烈斯")
                    :ARG1-of (s11h / have-role-91
                        :ARG3 (s11a / and
                            :op1 (s11x17 / 厨师)
                            :op2 (s11x18 / 老板
                                :possessor (s11x21 / 餐馆))
                            :mod (s11x22 / 著名))))
                :aspect performance)
            :mod (s11x20 / 人道主义))
        :aspect state)
    :op2 (s11x2 / 致力于-01
        :ARG0 s11i3
        :ARG1 (s11x3 / 提供-01
            :ARG1 (s11x14 / 援助-01
                :ARG1 (s11x15 / 食品)
                :aspect performance)
            :ARG2 (s11a3 / and
                :op1 (s11x4 / 难民)
                :op2 (s11x6 / 灾民)
                :ARG1-of (s11x5 / 影响-01
                    :ARG0 (s11a4 / and
                        :op1 (s11x9 / 灾害
                            :mod (s11x10 / 自然))
                        :op2 (s11x7 / 冲突
                            :mod (s11x8 / 武装)))
                    :place (s11x11 / 各地
                        :part (s11x12 / 世界))
                    :aspect state))
            :aspect performance)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 开火-01
        :ARG0 (s12x2 / 狙击手
            :part (s12m / armed-organization
                :name (s12n / name
                    :op1 "国防军")
                :possessor-of (s12c2 / country
                    :name (s12n4 / name
                        :op1 "以色列"))))
        :ARG1 (s12x3 / 汽车
            :possessor-of (s12i2 / international-organization
                :name (s12n2 / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房")))
        :aspect performance
        :temporal (s12t / temporal-quantity
            :mod (s12x8 / 前
                :op1 (s12x9 / 事发-01
                    :aspect performance))
            :unit (s12x10 / 天)
            :quant (s12x11 / 两)))
    :op2 (s12a2 / and
        :op1 (s12x4 / 投诉-01
            :ARG0 s12i2
            :ARG2 (s12c / country
                :name (s12n3 / name
                    :op1 "以色列"))
            :aspect performance)
        :op2 (s12x5 / 要求-01
            :ARG0 s12i2
            :ARG1 s12c
            :ARG2 (s12x6 / 保障-01
                :ARG1 (s12x7 / 安全
                    :possessor-of (s12x12 / 人员
                        :ARG0-of (s12x13 / 工作-01
                            :mod (s12x14 / 人道)
                            :aspect state)))
                :aspect state)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13i2 / international-organization
        :name (s13n / name
            :op1 "世界"
            :op2 "中央"
            :op3 "厨房"))
    :ARG1 (s13x5 / 粮食
        :quant (s13x2 / 约
            :op1 100)
        :unit (s13x6 / 公吨)
        :ARG1-of (s13x3 / 用于-01
            :ARG2 (s13x4 / 救援-01
                :aspect performance
                :mod (s13x7 / 主义
                    :topic (s13x8 / 人道)))
            :aspect state))
    :source (s13x10 / 货船
        :place (s13x11 / 港口
            :part (s13x9 / 北部
                :part (s13c / country-region
                    :name (s13n2 / name
                        :op1 "加沙"
                        :op2 "地带")))))
    :aspect performance
    :temporal (s13t / temporal-quantity
        :mod (s13x16 / 前
            :op1 (s13x15 / 发生-01
                :ARG0 (s13x12 / 空袭-01
                    :aspect performance)
                :aspect performance))
        :quant (s13x17 / 一)
        :unit (s13x18 / 小时)))

# ::snt 14
# sentence level graph:
(s14c2 / consecutive
    :op1 (s14x / 前往-01
        :ARG0 (s14x15 / 货车
            :unit (s14x16 / 辆)
            :quant 1
            :possessor-of (s14x17 / 组织
                :mod (s14x18 / 该))
            :ARG0-of (s14x19 / 运送-01
                :ARG1 (s14x20 / 物资
                    :mod (s14x21 / 救援-01
                        :aspect process))
                :aspect activity))
        :ARG1 (s14x8 / 仓库
            :ARG0-of (s14x9 / 位于-01
                :ARG1 (s14c / city
                    :name (s14n / name
                        :op1 "代尔拜莱赫"))
                :aspect state)
            :ARG0-of (s14x10 / 用以-01
                :ARG1 (s14x11 / 存放-01
                    :ARG1 (s14x12 / 粮食
                        :mod (s14x13 / 救援-01
                            :aspect process))
                    :aspect activity)
                :aspect state))
        :aspect activity
        :manner (s14x2 / 护送-01
            :ARG0 (s14x3 / 车队
                :quant 1
                :unit (s14x4 / 个)
                :ARG0-of (s14x5 / 组成-01
                    :ARG1 (s14x6 / 汽车
                        :unit (s14x7 / 辆)
                        :quant 3)
                    :aspect state))
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / and
        :op1 (s15x3 / 卸下-01
            :ARG0 (s15x5 / 车队)
            :ARG1 (s15x4 / 粮食)
            :aspect performance)
        :op2 (s15x / 离开-01
            :ARG0 s15x5
            :ARG1 (s15x2 / 仓库)
            :aspect performance))
    :op2 (s15x6 / 命中-01
        :ARG0 (s15x7 / 导弹
            :mod (s15x8 / 无人机)
            :mod (s15x9 / 小型)
            :mod (s15x11 / 制导
                :mod (s15x10 / 精确))
            :possessor-of (s15x20 / 军队
                :possessor-of (s15c2 / country
                    :name (s15n2 / name
                        :op1 "以色列"))))
        :ARG1 (s15x12 / 汽车
            :ord (s15o / ordinal-entity
                :value 1
                :unit (s15x13 / 辆))
            :part s15x5)
        :aspect performance)
    :op3 (s15a2 / and
        :op1 (s15x15 / 移动-01
            :ARG0 (s15x16 / 人员
                :ARG0-of (s15x14 / 存活-01
                    :aspect state))
            :goal (s15x17 / 车
                :ord (s15o2 / ordinal-entity
                    :value 2
                    :unit (s15x18 / 辆))
                :part s15x5)
            :aspect performance
            :purpose (s15x19 / 逃跑-01
                :aspect activity))
        :op2 (s15x21 / 呼救-01
            :ARG0 s15x16
            :ARG1 (s15x23 / 上级)
            :instrument (s15x22 / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 命中-01
        :ARG0 (s16x16 / 导弹)
        :ARG1 (s16x14 / 车
            :ord (s16o / ordinal-entity
                :unit (s16x15 / 辆)
                :value 2))
        :aspect performance
        :temporal (s16x6 / 后
            :op1 (s16x7 / 行驶-01
                :aspect endeavor
                :duration (s16t / temporal-quantity
                    :quant (s16x8 / 数十)
                    :unit (s16x9 / 秒钟)))))
    :op2 (s16x2 / 离-02
        :ARG0 s16x14
        :ARG1 (s16x3 / 位置
            :place-of (s16x10 / 击毁-01
                :ARG1 (s16x17 / 汽车
                    :ord (s16o2 / ordinal-entity
                        :unit (s16x18 / 辆)
                        :value 1))
                :aspect performance))
        :ARG2 (s16d / distance-quantity
            :quant (s16x5 / 约
                :op1 900)
            :unit (s16x4 / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17c / contrast-91
    :op1 (s17m / 移动-01
        :ARG0 (s17x21 / 幸存者)
        :ARG2 (s17c2 / 汽车
            :ord (s17o / ordinal-entity
                :value 3
                :unit (s17x13 / 辆)))
        :purpose (s17x14 / 继续-01
            :ARG1 (s17x15 / 逃命-01
                :aspect endeavor)
            :aspect activity)
        :aspect performance)
    :op2 (s17c4 / consecutive
        :op1 (s17x16 / 遭到-01
            :ARG0 s17c2
            :ARG1 (s17x / 袭击-01
                :ARG0 (s17x12 / 无人机)
                :ord (s17o2 / ordinal-entity
                    :unit (s17x6 / 次)
                    :value 3)
                :aspect performance)
            :temporal (s17x7 / 后
                :op1 (s17x8 / 驶离-01
                    :ARG2 (s17x9 / 地点
                        :place-of (s17x10 / 袭击-01
                            :ARG1 (s17x11 / 车
                                :ord (s17o3 / ordinal-entity
                                    :value 2
                                    :unit (s17x17 / 辆)))
                            :aspect performance))
                    :extent (s17d / distance-quantity
                        :unit (s17x18 / 公里)
                        :quant (s17x19 / 约
                            :op1 1.6))
                    :aspect performance))
            :aspect performance)
        :op2 (s17x2 / 身亡-01
            :ARG0 (s17x3 / 工作者
                :quant 7
                :unit (s17x4 / 名)
                :part (s17x5 / 车队)
                :mod (s17x20 / 人道))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 长达-01
        :ARG0 (s18x2 / 距离
            :mod (s18x4 / 整个)
            :extent-of (s18x3 / 逃离-01
                :ARG1 (s18x15 / 追杀-01
                    :aspect activity)
                :aspect performance))
        :ARG1 (s18d / distance-quantity
            :quant 2.43
            :unit (s18x5 / 公里))
        :aspect state)
    :op2 (s18x6 / 命中-01
        :ARG1 (s18x7 / 车
            :mod (s18x8 / 每一辆
                :mod (s18x16 / 几乎)))
        :manner (s18x10 / 精确)
        :aspect performance
        :temporal (s18x13 / 中
            :op1 (s18x17 / 过程)))
    :op3 (s18x11 / 命中-01
        :ARG1 (s18x12 / 车
            :ord (s18o / ordinal-entity
                :value 2
                :unit (s18x9 / 辆)))
        :manner (s18x14 / 直接)
        :aspect performance
        :mode expressive))

# ::snt 19
# sentence level graph:
(s19c / contrast-91
    :op1 (s19x5 / 得到-01
        :ARG0 (s19x2 / 军队
            :possessor-of (s19c3 / country
                :name (s19n3 / name
                    :op1 "以色列")))
        :ARG1 (s19x6 / 情报
            :ARG1-of (s19i2 / identity-91
                :ARG2 (s19x7 / 发现-01
                    :ARG1 (s19a / and
                        :op1 (s19x9 / 混-03
                            :ARG0 (s19x12 / 人员
                                :unit (s19x13 / 名)
                                :quant 1
                                :ARG0-of (s19x14 / 持有-01
                                    :ARG1 (s19x15 / 枪械)
                                    :aspect state)
                                :mod (s19x16 / 武装-01
                                    :aspect performance))
                            :place (s19x10 / 货车
                                :mod (s19x11 / 该))
                            :aspect state)
                        :op2 (s19x17 / 停留-01
                            :ARG0 (s19a2 / and
                                :op1 s19x12
                                :op2 s19x10)
                            :ARG1 (s19x18 / 仓库)
                            :aspect state))
                    :temporal (s19x8 / 当时)
                    :aspect performance)
                :aspect state))
        :ARG1-of (s19i3 / identity-91
            :ARG2 (s19x / 说法
                :ARG1-of (s19h / have-source-91
                    :ARG2 s19x2)))
        :aspect performance)
    :op2 (s19b / but-91
        :op1 (s19x3 / 离开-01
            :ARG0 (s19x19 / 车队
                :possessor-of (s19i4 / international-organization
                    :name (s19n / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")))
            :ARG1 s19x18
            :manner (s19x25 / 按照-01
                :ARG1 (s19x20 / 路线
                    :ARG0-of (s19x21 / 获得-01
                        :ARG1 (s19x24 / 批准-01
                            :aspect performance)
                        :ARG2 s19x2
                        :temporal (s19x22 / 事先)
                        :aspect performance))
                :aspect performance)
            :aspect performance)
        :op2 (s19x4 / 下达-01
            :ARG0 (s19x26 / 部门
                :ARG0-of (s19x29 / 负责-01
                    :ARG1 (s19x30 / 确保-01
                        :ARG1 (s19x23 / 安全-01
                            :ARG0 (s19x31 / 路线
                                :path-of (s19x32 / 行驶-01
                                    :ARG1 s19x19
                                    :aspect activity))
                            :aspect state)
                        :aspect performance)
                    :aspect state))
            :ARG1 (s19x27 / 命令
                :mod (s19x28 / 攻击-01
                    :aspect performance))
            :ARG2 (s19x38 / 操作员
                :mod (s19x39 / 无人机))
            :aspect performance
            :purpose (s19x34 / 确保-01
                :ARG1 (s19x35 / 安全-01
                    :ARG0 (s19x36 / 路线
                        :mod (s19x37 / 交通))
                    :aspect state)
                :aspect performance))))

# ::snt 20
# sentence level graph:
(s20x / 指出-01
    :ARG0 (s20i2 / international-organization
        :name (s20n / name
            :op1 "世界"
            :op2 "中央"
            :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20x2 / 印有-01
            :ARG0 (s20x12 / 标志
                :possessor-of (s20x13 / 团体
                    :mod (s20x22 / 该)))
            :ARG1 (s20a / and
                :op1 (s20x11 / 车顶)
                :op2 (s20x10 / 侧面)
                :possessor-of (s20x20 / 汽车
                    :part-of (s20x21 / 车队)))
            :manner (s20x23 / 清楚)
            :aspect state)
        :ARG2 (s20x3 / 发动-01
            :ARG0 (s20x19 / 军队
                :possessor-of (s20c / country
                    :name (s20n2 / name
                        :op1 "以色列")))
            :ARG1 (s20x17 / 袭击-01
                :ARG1 (s20x18 / 车队)
                :aspect performance)
            :aspect performance
            :place (s20x14 / 去冲突地带
                :ARG1-of (s20x4 / 控制-01
                    :ARG0 s20x19
                    :aspect state)
                :ARG1-of (s20i3 / identity-91
                    :ARG2 (s20d / deconflicted-zone)))))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x2 / 分析-01
        :ARG0 (s21o2 / organization
            :name (s21n2 / name
                :op1 "啤令猫")
            :ARG1-of (s21i2 / identity-91
                :ARG2 (s21x7 / 组织
                    :mod (s21a2 / and
                        :op1 (s21x8 / 调查-01
                            :aspect process)
                        :op2 (s21x9 / 报导-01
                            :aspect process)))))
        :ARG1 (s21x3 / 影像)
        :aspect performance)
    :op2 (s21x4 / 报导-01
        :ARG0 s21o2
        :ARG1 (s21e / exist-91
            :ARG1 (s21x / 空袭-01
                :mod (s21x5 / 这次)
                :ARG2-of (s21i3 / include-91
                    :ARG1 (s21a3 / and
                        :op1 (s21x12 / 空袭-01
                            :ord (s21o / ordinal-entity
                                :value 1)
                            :place (s21g / geographical-coordinate-entity
                                :lat 31.4118
                                :long 34.3231)
                            :aspect performance)
                        :op2 (s21i5 / implicit-predicate
                            :ord (s21o3 / ordinal-entity
                                :value 2)
                            :place (s21g2 / geographical-coordinate-entity
                                :lat 31.4168
                                :long 34.3290)
                            :aspect performance)
                        :op3 (s21i6 / implicit-predicate
                            :ord (s21o4 / ordinal-entity
                                :value 3)
                            :place (s21g3 / geographical-coordinate-entity
                                :lat 31.4005
                                :long 34.3115)
                            :aspect performance)))
                :aspect performance)
            :ARG2 (s21x6 / 特征
                :possessor-of (s21c2 / country
                    :name (s21n / name
                        :op1 "以色列"))
                :ARG1-of (s21i4 / identity-91
                    :ARG2 (s21x10 / 空袭-01
                        :manner (s21x11 / 精准)
                        :aspect process))))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG0 (s22x6 / 位置
            :place-of (s22x7 / 空袭-01
                :aspect performance
                :ord (s22o / ordinal-entity
                    :value 2)))
        :ARG1 (s22i2 / implicit-argument
            :ord (s22o2 / ordinal-entity
                :value 1))
        :ARG2 (s22d / distance-quantity
            :quant 800
            :unit "米")
        :aspect state)
    :op2 (s22x5 / 隔-00
        :ARG0 (s22i3 / implicit-argument
            :place-of (s22x4 / 空袭-01
                :aspect performance
                :ord (s22o3 / ordinal-entity
                    :value 3)))
        :ARG1 s22x6
        :ARG2 (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22x2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a3 / and
    :op1 (s23x4 / 获-01
        :ARG0 (s23x10 / 道路
            :place-of (s23x12 / 地点
                :place-of (s23x13 / 遇袭-00
                    :ARG1-of (s23h / have-frequency-91
                        :ARG2 2
                        :ord (s23o2 / ordinal-entity
                            :value 1))
                    :aspect performance)))
        :ARG1 (s23x5 / 指定-01
            :ARG0 (s23c / country
                :name (s23n / name
                    :op1 "以色列"))
            :ARG1 (s23x11 / 道路)
            :ARG2 (s23x6 / 道路
                :ARG1-of (s23i5 / identity-91
                    :ARG2 (s23a2 / accessible-road-for-humanitarian-aid))
                :ARG0-of (s23x7 / 可用-01
                    :purpose (s23x8 / 援助-01
                        :aspect performance
                        :mod (s23x9 / 人道主义))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s23h2 / have-place-91
        :ARG1 (s23x3 / 地点
            :place-of (s23x14 / 遇袭-00
                :aspect performance
                :ord (s23o3 / ordinal-entity
                    :value 3)))
        :ARG2 (s23x / 旁边
            :possessor-of (s23x2 / 道路))
        :aspect state)
    :ARG1-of (s23h3 / have-source-91
        :ARG2 (s23i3 / international-organization
            :name (s23n2 / name
                :op1 "联合国"
                :op2 "人道"
                :op3 "事务"
                :op4 "协调"
                :op5 "厅")
            :ARG1-of (s23i4 / identity-91
                :ARG2 (s23o / ocha)))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :op1 (s24x / 移送-01
        :ARG0 (s24o / organization
            :name (s24n3 / name
                :op1 "巴勒斯坦"
                :op2 "红"
                :op3 "新月"
                :op4 "会"))
        :ARG1 (s24x6 / 工作者
            :ARG0-of (s24x9 / 穿着-00
                :ARG1 (s24x10 / 装备
                    :purpose (s24x11 / 保护-01)
                    :aspect process)
                :aspect perfective)
            :quant 7
            :part (s24i2 / international-organization
                :name (s24n4 / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房"))
            :unit (s24x12 / 名)
            :mod (s24x7 / 人道))
        :ARG2 (s24f / facility
            :name (s24n2 / name
                :op1 "舒哈达"
                :op2 "阿克萨"
                :op3 "医院")
            :part (s24c / city
                :name (s24n / name
                    :op1 "代尔拜莱赫")))
        :aspect performance
        :purpose (s24x5 / 抢救-01
            :aspect performance))
    :op2 (s24x2 / 不治身亡-01
        :ARG0 s24x6
        :mod (s24x3 / 全员)
        :aspect performance
        :mod (s24x4 / 最终)))

# ::snt 25
# sentence level graph:
(s25x / 运-02
    :ARG1 (s25x2 / 遗体)
    :ARG2 (s25x3 / 医院
        :part (s25x4 / 南部
            :part (s25l / local-region
                :name (s25n / name
                    :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c4 / contrast-91
    :op1 (s26x / 运回-01
        :ARG1 (s26x2 / 遗体
            :possessor-of (s26x4 / 人员
                :ARG0-of (s26x5 / 工作-01
                    :aspect performance)
                :mod (s26x6 / 外籍)
                :quant 6
                :unit (s26x7 / 名)))
        :ARG2 (s26x8 / 原居国)
        :path (s26c / country
            :name (s26n / name
                :op1 "埃及"))
        :time (s26d / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :op2 (s26x3 / 葬-00
        :ARG0 (s26x9 / 雇员
            :mod (s26c3 / country
                :name (s26n3 / name
                    :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26n4 / name
                :op1 "加沙"
                :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27i2 / include-91
    :ARG1 (s27a2 / and
        :op1 (s27p / person
            :mod (s27c / country
                :name (s27n / name
                    :op1 "巴勒斯坦"))
            :quant 1
            :ARG0-of (s27x2 / 居-02
                :ARG1 (s27c8 / city
                    :name (s27n9 / name
                        :op1 "拉法")
                    :part (s27x3 / 南部
                        :part (s27l / local-region
                            :name (s27n10 / name
                                :op1 "加沙"))))
                :mod (s27x4 / 原)
                :aspect state))
        :op2 (s27p2 / person
            :quant 1
            :ARG0-of (s27x5 / 来自-01
                :ARG1 (s27c3 / country
                    :name (s27n3 / name
                        :op1 "波兰"))
                :aspect state))
        :op3 (s27p3 / person
            :quant 1
            :ARG0-of (s27x6 / 来自-01
                :ARG1 (s27c4 / country
                    :name (s27n4 / name
                        :op1 "澳大利亚"))
                :aspect state))
        :op4 (s27p4 / person
            :quant 1
            :ARG1-of (s27h / have-91
                :ARG2 (s27x7 / 国籍
                    :mod (s27x8 / 双重)
                    :ARG2-of (s27i3 / include-91
                        :ARG1 (s27a3 / and
                            :op1 (s27n8 / nationality
                                :name (s27n6 / name
                                    :op1 "美国"))
                            :op2 (s27n12 / nationality
                                :name (s27n5 / name
                                    :op1 "加拿大")))))
                :aspect state))
        :op5 (s27p5 / person
            :quant 3
            :ARG0-of (s27x9 / 来自-01
                :ARG1 (s27c7 / country
                    :name (s27n7 / name
                        :op1 "英国"))
                :aspect state)
            :mod (s27x10 / 另外)
            :ARG2-of (s27i4 / include-91
                :ARG1 (s27x11 / 工作者
                    :mod (s27x12 / 人道)
                    :quant 2
                    :ARG0-of (s27x13 / 服役-01
                        :place (s27m / armed-organization
                            :name (s27n11 / name
                                :op1 "英国"
                                :op2 "皇家"
                                :op3 "海军"
                                :op4 "陆战队"))
                        :aspect performance)))))
    :ARG2 (s27x / 遇难者))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 要求-01
        :ARG0 (s28f / 家属
            :possessor-of (s28w / 工作者
                :mod (s28h / 人道)
                :mod (s28n6 / nationality
                    :name (s28n / name
                        :op1 "澳大利亚"))))
        :ARG1 (s28i / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28x3 / 涉及-01
                    :ARG0 (s28x4 / 事件)
                    :ARG1 (s28x6 / 罪行
                        :mod (s28x7 / 战争))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s28a5 / and
        :op1 (s28x5 / 拒绝-01
            :ARG0 (s28x10 / 家属
                :possessor-of (s28x11 / 工作者
                    :mod (s28x12 / 人道)
                    :mod (s28a3 / and
                        :op1 (s28n3 / nationality
                            :name (s28n7 / name
                                :op1 "美国"))
                        :op2 (s28n8 / nationality
                            :name (s28n9 / name
                                :op1 "加拿大")))))
            :ARG1 (s28x8 / 接受-01
                :ARG0 (s28x9 / 道歉-01
                    :ARG0 (s28c / country
                        :name (s28n2 / name
                            :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28a2 / and
            :op1 (s28x19 / 要求-02
                :ARG0 s28x10
                :ARG2 (s28x16 / 展开-01
                    :ARG1 (s28x17 / 调查-01
                        :mod (s28x18 / 独立))
                    :aspect activity)
                :aspect performance)
            :op2 (s28x2 / 要求-02
                :ARG0 s28x10
                :ARG1 (s28c2 / country
                    :name (s28n5 / name
                        :op1 "美国"))
                :ARG2 (s28x13 / 停止-01
                    :ARG0 s28c2
                    :ARG1 (s28x14 / 提供-01
                        :ARG1 (s28x15 / 武器)
                        :ARG2 (s28c3 / country
                            :name (s28n4 / name
                                :op1 "以色列"))
                        :aspect habitual)
                    :aspect performance)
                :aspect performance))))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29x / 计划-01
            :ARG0 (s29i2 / international-organization
                :name (s29n / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房"))
            :ARG1 (s29c3 / consecutive
                :op1 (s29x2 / 协调-01
                    :aspect endeavor)
                :op2 (s29x3 / 供应-01
                    :ARG1 (s29x5 / 粮食
                        :quant 340
                        :unit "公吨")
                    :ARG2 (s29x4 / 平民
                        :ARG2-of (s29e / exist-91
                            :ARG1 (s29l / local-region
                                :name (s29n2 / name
                                    :op1 "加沙"))))
                    :aspect endeavor))
            :mod (s29x15 / 原本)
            :aspect performance)
        :ARG2 (s29x8 / 折返-01
            :ARG0 (s29x10 / 船队
                :mod (s29x12 / 货船)
                :ARG0-of (s29x17 / 运送-01
                    :ARG1 (s29x11 / 粮食
                        :mod (s29x6 / 救援-01
                            :aspect process))
                    :goal (s29l2 / local-region
                        :name (s29n3 / name
                            :op1 "加沙"))
                    :aspect endeavor))
            :ARG1 (s29c2 / country
                :name (s29n4 / name
                    :op1 "塞浦路斯"))
            :temporal (s29d / date-entity
                :month 4
                :day 3)
            :temporal (s29x9 / 后
                :op1 (s29x13 / 宣布-01
                    :ARG0 s29i2
                    :ARG1 (s29x14 / 暂停-01
                        :ARG1 (s29x21 / 行动-01
                            :mod (s29x22 / 人道主义)
                            :place s29l2)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op2 (s29c / contrast-91
        :ARG1 (s29i3 / identity-91
            :ARG1 (s29x23 / 粮食
                :quant (s29x24 / 约
                    :op1 240)
                :ARG1-of (s29x25 / 运载-01
                    :ARG0 s29x10
                    :aspect performance))
            :ARG2 (s29x26 / 粮
                :ARG1-of (s29x27 / 援助-01
                    :aspect process)
                :ARG2-of (s29i5 / include-91
                    :ARG1 (s29i6 / implicit-argument
                        :ord (s29o / ordinal-entity
                            :value 2
                            :unit (s29x28 / 批)))))
            :aspect state)
        :ARG2 (s29i4 / identity-91
            :ARG1 (s29i7 / implicit-argument
                :ord (s29o2 / ordinal-entity
                    :value 1
                    :unit (s29x29 / 批次))
                :quant 100
                :unit (s29x30 / 公吨)
                :ARG1-of (s29i8 / include-91
                    :ARG2 s29x26))
            :ARG2 (s29i9 / implicit-argument
                :quant 1
                :unit (s29x31 / 批)
                :ARG1-of (s29x32 / 卸下-01
                    :place (s29x33 / 港口
                        :part (s29x34 / 北部
                            :part s29l2))
                    :temporal (s29x35 / 前
                        :op1 (s29x36 / 事件
                            :ARG1-of (s29i10 / identity-91
                                :ARG2 (s29x37 / 空袭-01
                                    :mod (s29x38 / 本次)
                                    :aspect performance))))
                    :aspect performance)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
        (s1t :contained s1x15)
        (s1x15 :overlap s1x)
        (s1x :overlap s1x9)
        (s1x9 :overlap s1x10)
        (s2x2 :after s2x4)
        (document-creation-time :before s2x2)
        (s3x17 :after s3x)
        (s3x17 :after s3x11)
        (document-creation-time :before s3x17)
        (s3x2 :overlap s3x3)
        (s3x :after s3x2)
        (s3x17 :overlap s3x21)
        (s3x17 :overlap s3x8)
        (s3x :overlap s3x5)
        (s3x5 :overlap s3x6)
        (s3x11 :overlap s3x15)
        (document-creation-time :before s4x)
        (s4x15 :overlap s4x18)
        (s4x :overlap s4x4)
        (s4x4 :overlap s4x5)
        (s4x5 :before s4x14)
        (s4x14 :after s4x15)
        (s4x14 :after s4x13)
        (s4x13 :overlap s4x10)
        (s5x :after s5x5)
        (s5x5 :overlap s5x6)
        (s5x6 :overlap s5x4)
        (s5x4 :overlap s5x2)
        (document-creation-time :before s5d)
        (s5d :contained s5x)
        (document-creation-time :before s6x8)
        (s6x8 :overlap s6x3)
        (s6x8 :after s6x)
        (document-creation-time :before s7d)
        (s7d :before s7x7)
        (s7x7 :overlap s7x9)
        (s7x9 :overlap s7x5)
        (s7x5 :overlap s7x3)
        (s7x5 :after s7x)
        (s8x23 :overlap s8x24)
        (s8x30 :after s8x11)
        (s8x11 :overlap s8x17)
        (s8x11 :after s8x12)
        (s8x11 :overlap s8x5)
        (s8x5 :overlap s8x9)
        (s8x5 :after s8x6)
        (s8x5 :overlap s8x2)
        (s8x2 :overlap s8x3)
        (s8t :before s8x23)
        (s8x24 :before s8x25)
        (s8x25 :before s8x7)
        (s8x7 :overlap s8x27)
        (s8x :overlap s8x21)
        (s8x21 :overlap s8x30)
        (document-creation-time :before s8x20)
        (s8t :contained s8x)
        (document-creation-time :before s9x)
        (s9x :overlap s9x4)
        (s9x :overlap s9x7)
        (document-creation-time :before s10x11)
        (s10x11 :before s10x3)
        (s10x3 :overlap s10x2)
        (s10x2 :after s10x)
        (document-creation-time :before s11x16)
        (s11x16 :after s11x2)
        (s11x2 :overlap s11x3)
        (s11x16 :overlap s11x5)
        (s11x3 :overlap s11x14)
        (s12x :after s12x4)
        (s12x4 :overlap s12x5)
        (s12x5 :after s12x6)
        (document-creation-time :before s12x9)
        (s12x9 :before s12t)
        (s12t :contained s12x)
        (s12x6 :overlap s12x13)
        (s13t :contained s13x)
        (document-creation-time :before s13t)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x4)
        (s13x :after s14x2)
        (s14x2 :overlap s14x)
        (s14x :overlap s14x19)
        (document-creation-time :before s14x19)
        (s14x19 :overlap s14x21)
        (s14x19 :overlap s14x10)
        (s14x10 :overlap s14x11)
        (s14x21 :overlap s14x13)
        (s15x3 :after s15x)
        (s15x :after s15x6)
        (s15x15 :after s15x19)
        (s14x :after s15x3)
        (s15x6 :after s15x14)
        (s15x14 :overlap s15x15)
        (s15x19 :overlap s15x21)
        (s15x19 :overlap s16x7)
        (s16x7 :contained s16x)
        (s16x7 :before s16x10)
        (s17m :after s17x8)
        (s16x :overlap s17x10)
        (s17x8 :after s17x16)
        (s17x16 :after s17x)
        (s17x :after s17x2)
        (s17x15 :after s17x2)
        (s16x :after s17m)
        (s16x :overlap s17x15)
        (s17m :overlap s17x15)
        (document-creation-time :before s18x3)
        (s18x3 :overlap s18x15)
        (s18x15 :overlap s18x6)
        (s18x6 :overlap s18x11)
        (document-creation-time :before s19x5)
        (s19x3 :overlap s19x29)
        (s19x29 :overlap s19x30)
        (s19x30 :overlap s19x32)
        (s19x32 :overlap s19x23)
        (s19x30 :overlap s19x34)
        (s19x34 :overlap s19x35)
        (s19x3 :overlap s19x4)
        (s19x3 :after s19x28)
        (s19x5 :before s19x7)
        (s19x7 :before s19x14)
        (s19x14 :overlap s19x9)
        (s19x14 :overlap s19x16)
        (s19x9 :overlap s19x17)
        (s19x17 :after s19x25)
        (s19x25 :before s19x21)
        (s19x21 :before s19x24)
        (document-creation-time :before s20x)
        (s20x :overlap s20x2)
        (s20x2 :overlap s20x4)
        (s20x4 :overlap s20x3)
        (s20x3 :overlap s20x17)
        (s21x2 :after s21x4)
        (s21x2 :before s21x)
        (s21x :overlap s21e)
        (document-creation-time :overlap s21x8)
        (s21x8 :overlap s21x9)
        (s21x9 :overlap s21x2)
        (s21x :overlap s21x12)
        (s21x :overlap s21i5)
        (s21x :overlap s21i6)
        (s21x :overlap s21x10)
        (document-creation-time :before s22x7)
        (s22x7 :after s22x4)
        (s23x13 :before s23x10)
        (s23x10 :overlap s23x5)
        (s23x13 :after s23x3)
        (document-creation-time :before s23x13)
        (s23x5 :overlap s23x8)
        (s23x5 :after s23x7)
        (document-creation-time :before s24x9)
        (s24x9 :overlap s24x)
        (s24x :after s24x5)
        (s24x5 :after s24x2)
        (document-creation-time :before s25x)
        (document-creation-time :before s26d)
        (s26d :contained s26x)
        (s26x :after s26x3)
        (s26d :before s26x5)
        (document-creation-time :before s27x2)
        (document-creation-time :before s27x13)
        (present-reference :overlap s27x5)
        (present-reference :overlap s27x6)
        (present-reference :overlap s27h)
        (present-reference :overlap s27x9)
        (document-creation-time :before s28x)
        (s28x :before s28x3)
        (document-creation-time :before s28x5)
        (s28x5 :overlap s28x8)
        (s28x8 :before s28x9)
        (s28x :after s28i)
        (s28x19 :after s28x16)
        (s28x16 :overlap s28x17)
        (s28x19 :overlap s28x2)
        (s28x5 :overlap s28x19)
        (s28x2 :after s28x13)
        (s28x13 :overlap s28x14)
        (document-creation-time :before s29x)
        (s29x :after s29x2)
        (s29x2 :after s29x3)
        (s29x :after s29x13)
        (s29x13 :after s29x14)
        (s29x13 :before s29x17)
        (s29x3 :overlap s29x6)
        (s29x13 :after s29d)
        (s29d :contained s29x8)
        (s29x17 :overlap s29x25)
        (s29x6 :overlap s29x27)
        (s29x13 :before s29x37)
        (s29x37 :before s29x32))
    :modal ((root :modal author)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1i2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x2)
        (root :modal author)
        (author :full-negative s3i2)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x21)
        (author :full-negative s3x6)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x25)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x17)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x10)
        (author :full-affirmative s4x18)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x13)
        (author :full-affirmative s4i2)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x10)
        (root :modal author)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x2)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x27)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x25)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x23)
        (author :full-affirmative s8x21)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x17)
        (author :full-negative s8x14)
        (author :full-affirmative s8x12)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x30)
        (author :full-affirmative s8x18)
        (root :modal author)
        (root :modal author)
        (author :full-negative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10i4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x16)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12x13)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x5)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x12)
        (author :full-affirmative s13x15)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x21)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x9)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x11)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s15x3)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x6)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x15)
        (author :full-affirmative s15x19)
        (author :full-affirmative s15x21)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s17x15)
        (author :full-affirmative s17x14)
        (author :full-affirmative s17m)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x10)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s18x15)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s19x14)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x9)
        (author :full-affirmative s19x17)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19i2)
        (author :full-affirmative s19x5)
        (author :full-affirmative s19x24)
        (author :full-affirmative s19x21)
        (author :full-affirmative s19x25)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x32)
        (author :full-affirmative s19x23)
        (author :full-affirmative s19x30)
        (author :full-affirmative s19x29)
        (author :full-affirmative s19x28)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x35)
        (author :full-affirmative s19x34)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x17)
        (author :full-affirmative s20x3)
        (author :full-affirmative s20x4)
        (author :full-affirmative s20x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s21x8)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x2)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21i5)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s22x7)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x5)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s23x13)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x4)
        (author :full-affirmative s23x14)
        (author :full-affirmative s23h2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x9)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s25x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27h)
        (author :full-affirmative s27x9)
        (author :full-affirmative s27x13)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28i)
        (author :full-affirmative s28x)
        (author :full-affirmative s28x9)
        (author :full-affirmative s28x8)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x19)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s29x2)
        (author :full-affirmative s29x3)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x6)
        (author :full-affirmative s29x17)
        (author :full-affirmative s29x14)
        (author :full-affirmative s29x13)
        (author :full-affirmative s29x8)
        (author :full-affirmative s29x25)
        (author :full-affirmative s29x27)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29x37)
        (author :full-affirmative s29x32)
        (root :modal author))
    :coref ((s1x :same-event s2x2)
        (s5x2 :same-event s6x8)
        (s4x10 :same-event s8x20)
        (s8x20 :same-event s12x9)
        (s13i2 :same-entity s14x17)
        (s21x :subset-of s22x7)
        (s21x :subset-of s22x4)
        (s21x :same-event s29x37)))

### Differences between run 1 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; international-organization; international-organization :name name; 遇袭-00 :place local-region; 遇袭-00 :aspect performance; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 空袭-01; 空袭-01 :ARG0 armed-organization ... (57 more)
  you have, the gold does not: 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor organization; organization; organization :name name; 车队 :place local-region; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :ARG0 armed-organization; name :op2 "国防军"; 袭击-01 :ARG1 车队; 袭击-01 :instrument 无人机; 袭击-01 :quant 3; 袭击-01 :temporal date-entity ... (10 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 身亡-01 :ARG0 工作者; 工作者; 工作者 :mod 人道; 人道; 工作者 :quant 7; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01; 这场
  you have, the gold does not: 身亡-01 :cause 袭击-01; 身亡-01 :ARG0 者; 者; 工作-01 :ARG0 者; 工作-01; 工作-01 :mod 人道; 工作-01 :aspect activity; 者 :quant 7; 者 :unit 名; 名; 车队 :part 者; 身亡-01 :mod 全员
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; 指出-01 :ARG0 international-organization; 指出-01 :ARG1 饶恕-01; 饶恕-01 :ARG1 行为 ... (41 more)
  you have, the gold does not: 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 暂停-01 :ARG1 援助-01; 援助-01 :mod 人道; 援助-01 :place local-region; 援助-01 :aspect activity; 宣布-01 :temporal 后; 后 :op1 袭击-01; 袭击-01 :instrument 无人机; 指出-01 :ARG0 organization; 指出-01 :ARG1 have-mod-91; have-mod-91 ... (16 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 责任; 承认-01 :temporal 立刻; 立刻; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; identity-91 :ARG1 空袭-01; 空袭-01; 空袭-01 :mod 这次; 这次; 空袭-01 :aspect performance; 不幸; 导致-01 :ARG1 意外 ... (17 more)
  you have, the gold does not: but-91; but-91 :ARG1 坚持-01; 坚持-01 :ARG0 方; 方; 方 :mod country; identity-91 :ARG1 袭击-01; 袭击-01; 袭击-01 :ARG0 country; 袭击-01 :mod 这次; 袭击-01 :aspect performance; 意外 :aspect state; 坚持-01 :reason 认为-01; 认为-01; 认为-01 :ARG0 country ... (10 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 and; and; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01
  you have, the gold does not: 发动-01 :ARG0 organization; organization; organization :name name; consecutive :op2 反击-01; 反击-01 :ARG0 country; 反击-01 :ARG1 发动-01; 反击-01 :mod 随即; consecutive :op3 宣战-01; 宣战-01 :ARG1 organization; consecutive :op4 爆发-01
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 大; 人为; 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01
  you have, the gold does not: 面临-01 :reason 封锁-01; 面临-01 :mod 正; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; international-organization; international-organization :name name; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG0 international-organization; 提供-01; 提供-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道主义 ... (16 more)
  you have, the gold does not: 工作-01 :aspect activity; organization :part 人员; organization; organization :name name; 身亡-01 :place 行动; 行动; 身亡-01 :temporal date-entity
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 犯下-01; 犯下-01 :ARG0 country; 犯下-01 :ARG1 罪 ... (51 more)
  you have, the gold does not: 法官 :mod international-organization; 审理-01 :ARG0 法官; 审理-01 :ARG1 诉; 诉; 诉 :ARG0 country; 诉 :ARG1 country; 通过-01 :ARG1 裁决; 裁决; 裁决 :mod 临时; 通过-01 :manner 一致; 通过-01 :temporal 前; 前 :op1 temporal-quantity; and :op2 要求-01; 要求-01 ... (20 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 大饥荒; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时; 临时; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 面临-01 :polarity -; 危机 :mod 大饥荒; 发生-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; include-91 :ARG2 人; include-91; include-91 :ARG1 人; 儿童 ... (1 more)
  you have, the gold does not: and; and :op1 报告-01; 观察员 :mod organization; organization; organization :name name; 人 :place local-region; 死亡-01 :cause or; or :op1 营养-00; 营养-00; 营养-00 :mod 不良; or :op2 脱水-00; 脱水-00; 死亡-01 :mod 已经; and :op2 identity-91 ... (1 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: identity-91 :ARG1 international-organization; international-organization; international-organization :name name; identity-91 :ARG2 组织; 组织; 创办-01 :ARG1 组织; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and :op1 厨师; 厨师; and :op2 老板; 老板; 老板 :possessor 餐馆 ... (38 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; identity-91 :ARG2 organization; organization; organization :mod 人道主义; 创办-01 :ARG1 organization; person :mod 著名; and :op2 致力-01; 致力-01; 致力-01 :ARG0 organization; 致力-01 :ARG1 提供-01; 提供-01 :ARG0 organization; 提供-01 :ARG1 食品 ... (5 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 开火-01 :ARG0 狙击手; 狙击手; 狙击手 :part armed-organization; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; 开火-01 :temporal temporal-quantity; temporal-quantity :mod 前; 前 :op1 事发-01; 事发-01; 事发-01 :aspect performance; temporal-quantity :quant 两 ... (20 more)
  you have, the gold does not: 开火-01 :ARG0 armed-organization; name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; 开火-01 :temporal 前; 前 :op1 temporal-quantity; temporal-quantity :quant 2; 开火-01 :mod 曾; and :op2 投诉-01; 投诉-01 :ARG0 organization; 投诉-01 :mod 立刻; and :op3 要求-03; 要求-03 ... (8 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 卸下-01 :source 货船; 货船 ... (17 more)
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 救援-01 :aspect process; 卸下-01 :source port; port; port :mod 北部; port :place local-region; local-region; local-region :name name; 卸下-01 :temporal 前; 前 :op1 temporal-quantity ... (1 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 前往-01 :ARG1 仓库; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state ... (14 more)
  you have, the gold does not: 货车 :possessor organization; organization; organization :mod 该; 物资 :mod 救援; 组成-01 :ARG1 车队; 护送-01 :ARG1 货车; 前往-01 :goal 仓库; 仓库 :place city; 仓库 :purpose 存放-01; 粮食 :mod 救援; 存放-01 :aspect process; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and :op1 卸下-01; 卸下-01; 卸下-01 :ARG0 车队; 卸下-01 :ARG1 粮食; 粮食; 卸下-01 :aspect performance; and :op2 离开-01; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 无人机; 小型; 导弹 :mod 制导 ... (26 more)
  you have, the gold does not: and :op1 命中-01; 命中-01 :ARG0 无人机; 无人机 :possessor armed-organization; armed-organization; armed-organization :name name; name :op1 "以军"; 汽车 :quant 1; 汽车 :unit 辆; 命中-01 :instrument 导弹; 导弹 :mod 精确制导; 命中-01 :temporal 后; 后; 后 :op1 离开-01; 命中-01 :mod 首先 ... (11 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 命中-01 :ARG0 导弹; 导弹; 命中-01 :ARG1 车; 车; 车 :ord ordinal-entity; ordinal-entity :unit 辆; 辆; 行驶-01 :aspect endeavor; 数十; and :op2 离-02; 离-02; 离-02 :ARG0 车; 离-02 :ARG1 位置; 击毁-01 :place 位置 ... (4 more)
  you have, the gold does not: 命中-01 :ARG1 汽车; 命中-01 :instrument 导弹; 命中-01 :mod 也; 行驶-01 :ARG0 汽车; 行驶-01 :aspect activity; and :op2 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 击毁-01 :ARG1 位置; 汽车; 汽车 :ord ordinal-entity; 相隔-01 :ARG1 distance-quantity; distance-quantity :mod 仅有; 相隔-01 :aspect state
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 幸存者; 移动-01 :ARG2 汽车; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 逃命-01 :aspect endeavor; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车 ... (38 more)
  you have, the gold does not: but-91; but-91 :ARG1 袭击-01; 袭击-01 :instrument 无人机; 身亡-01 :cause 袭击-01; 身亡-01 :ARG0 者; 者; 工作-01 :ARG0 者; 工作-01; 工作-01 :mod 人道; 工作-01 :aspect activity; 者 :quant 7; 者 :unit 名; 车队 :part 者; 者 :mod 全员 ... (12 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 长达-01 :ARG1 distance-quantity; 长达-01 :aspect state; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎 ... (11 more)
  you have, the gold does not: and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 距离; 距离 :mod 逃离-01; 逃离-01 :ARG0 人员; 人员; have-mod-91 :ARG2 distance-quantity; distance-quantity :mod 长达; have-mod-91 :aspect state; 车 :mod 每; 命中-01 :mod 几乎; 命中-01 :mod 更; 命中-01 :mod 直接
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01 ... (79 more)
  you have, the gold does not: but-91 :ARG1 下达-01; 确保-01 :ARG0 部门; 确保-01 :ARG1 路线; 路线 :mod 安全; 路线 :possessor 车队; 下达-01 :mod 称-02; 称-02; 称-02 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "以军"; 称-02 :ARG1 发现-01; 发现-01 :ARG0 armed-organization; 发现-01 :ARG1 人员 ... (7 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 团体; 团体 :mod 该; 该; 印有-01 :ARG1 and; and; and :op1 车顶; 车顶 ... (26 more)
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; 指出-01 :ARG1 have-concession-91; have-concession-91; have-concession-91 :ARG1 发动-01; 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "以军"; 袭击-01 :place 地带; 地带; 地带 :mod 去; 地带 :mod 冲突 ... (4 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; and :op2 报导-01; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91 ... (46 more)
  you have, the gold does not: and :op1 报导-01; organization :mod 调查; 报导-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 袭击-01; 袭击-01; 袭击-01 :mod 这次; 袭击-01 :aspect performance; have-mod-91 :ARG2 特征; 特征 :mod 精准; 特征 :mod 以色列; have-mod-91 :aspect state; and :op2 分析-01; and :op3 identity-91 ... (29 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state ... (12 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 袭击-01 :ARG1 位置; 袭击-01; 袭击-01 :ord ordinal-entity; 袭击-01 :aspect performance; 相隔-01 :ARG1 distance-quantity; distance-quantity :unit 米; 相隔-01 :aspect state; and :op2 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 位置 ... (6 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; 指定-01 :ARG2 道路; 道路 ... (29 more)
  you have, the gold does not: and :op1 指定-01; 道路 :quant 2; 遇袭-00 :ARG1 道路; 指定-01 :ARG2 road; road; road :name name; name :op1 "人道主义"; name :op2 "援助"; name :op3 "可用"; name :op4 "道路"; 指定-01 :source organization; organization; organization :name name; name ... (7 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01 :ARG1 工作者; 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :quant 7; 工作者 :part international-organization; international-organization ... (21 more)
  you have, the gold does not: but-91 :ARG1 身亡-01; 身亡-01; 身亡-01 :ARG0 者; 者; 工作-01 :ARG0 者; 工作-01; 工作-01 :mod 人道; 工作-01 :aspect activity; 者 :quant 7; 者 :unit 名; organization :part 者; 身亡-01 :temporal 最终; 身亡-01 :mod 全员; 身亡-01 :aspect performance ... (9 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 遗体; 运-02 :ARG2 医院; 医院; 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 运-02 :ARG2 building; building; building :place 南部; local-region :part 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 外籍; 人员 :quant 6; 人员 :unit 名; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员; 雇员; 雇员 :mod country; country :name name ... (2 more)
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :quant 6; 遗体 :unit 名; 遗体 :possessor 人员; 工作-01 :aspect activity; 运回-01 :ARG2 country; country :mod 原居; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 person; person; person :mod 巴勒斯坦; person :mod 雇员
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and :op1 person; person :mod country; name :op1 "巴勒斯坦"; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部; 南部 :part local-region; local-region; local-region :name name; name :op1 "加沙" ... (30 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 person; identity-91 :ARG2 person; person :mod 巴勒斯坦; person :place city; name :op2 "市"; identity-91 :aspect state; and :op2 来自-01; and :op3 来自-01; and :op4 have-91; 国籍 :mod and; and :op1 country; and :op2 country ... (13 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 人道; 工作者 :mod nationality; nationality; nationality :name name; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01; 涉及-01 :ARG0 事件 ... (46 more)
  you have, the gold does not: and :op1 要求-03; 要求-03; 要求-03 :ARG0 家属; 家属 :mod country; 要求-03 :ARG1 调查-01; 调查-01 :ARG1 事件; 调查-01 :aspect process; 要求-03 :aspect state; and :op2 拒绝-01; 家属 :mod 美加; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op3 要求-03; 要求-03 ... (13 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor ... (75 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 organization; 粮食 :unit 公吨; 平民 :place local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect process; but-91 :ARG2 and; and :op1 折返-01 ... (19 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 空袭-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 表示-01(s3)); (author :full-affirmative 空袭-01(s3)); (author :full-affirmative 发生-01(s3)) ... (322 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 袭击-01(s1)); (author :full-affirmative 袭击-01(s1)); (袭击-01(s1) :after 身亡-01(s2)); (车队(s1) :same-entity 车队(s2)); (袭击-01(s1) :same-event 袭击-01(s2)); (身亡-01(s2) :after 宣布-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative have-mod-91(s3)); (author :full-affirmative 震惊-01(s3)); (organization(s1) :same-entity organization(s3)); (袭击-01(s2) :same-event 袭击-01(s3)); (local-region(s1) :same-entity local-region(s3)); (宣布-01(s3) :after 坚持-01(s4)); (author :full-affirmative 袭击-01(s4)); (author :full-affirmative 认为-01(s4)); (袭击-01(s3) :same-event 袭击-01(s4)); (date-entity(s1) :before date-entity(s5)); (date-entity(s5) :overlap 发动-01(s5)); (袭击-01(s1) :before 发动-01(s5)); (country(s4) :same-entity country(s5)); (organization(s4) :same-entity organization(s5)); (local-region(s3) :same-entity local-region(s6)); (country(s5) :same-entity country(s6)); (date-entity(s7) :overlap 身亡-01(s7)); (author :full-affirmative 要求-01(s8)); (country(s6) :same-entity country(s8)); (local-region(s6) :same-entity local-region(s9)) ... (31 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; international-organization; international-organization :name name; 遇袭-00 :aspect performance; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 空袭-01 :ARG0 armed-organization; armed-organization; armed-organization :name name ... (46 more)
  you have, the gold does not: 案 :topic 遇袭-00; 遇袭-00 :theme 车队; 车队 :possessor organization; organization; organization :name name; 案 :aspect state; identity-91 :ARG2 空袭-01; 空袭-01 :ARG0 military; military; military :name name; name :op2 "国防军"; 空袭-01 :quant 3; 空袭-01 :temporal date-entity; date-entity ... (7 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 身亡-01 :ARG0 工作者; 工作者; 工作者 :mod 人道; 工作者 :quant 7; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 袭击-01 :mod 这; 这; 身亡-01 :cause 袭击-01; 身亡-01 :ARG0 人; 人; 人 :mod 人道; 人 :quant 7; 车队 :part 人
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; 指出-01 :ARG0 international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and ... (31 more)
  you have, the gold does not: 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 暂停-01 :ARG1 援助-01; 援助-01 :mod 人道; 援助-01 :place local-region; 宣布-01 :temporal 后; 后 :op1 空袭-01; 指出-01 :ARG0 organization; 行为 :topic 作为-01; 作为-01; 作为-01 :ARG1 粮食; 作为-01 :ARG2 武器 ... (12 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 空袭-01 :mod 这次; 这次; 导致-01 :ARG1 意外; 导致-01; 导致-01 :ARG0 以为-01; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 坚持-01; 空袭-01 :mod 这; 这; 空袭-01 :reason 以为-01; 成员 :mod 武装; 武装; 成员 :mod 哈马斯; but-91 :ARG2 and; and :aspect performance
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; consecutive :op2 and; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01 ... (6 more)
  you have, the gold does not: and :op1 发动-01; 发动-01 :ARG0 organization; organization; organization :name name; and :op2 反击-01; 反击-01 :ARG0 country; 反击-01 :ARG1 organization; 反击-01 :temporal 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG1 organization; and :op4 爆发-01; war :ARG0 country; war :ARG1 organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01; 面临-01 :ARG0 local-region; 面临-01 :ARG1 饥荒; 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 面临-01 :temporal 后
  you have, the gold does not: 面临-00; 面临-00 :ARG0 local-region; 面临-00 :ARG1 饥荒; 面临-00 :temporal 后; 面临-00 :reason 封锁-01; 面临-00 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 身亡-01 :ARG0 人员; 人员; 人员 :quant 173; 人员 :unit 名; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; international-organization; international-organization :name name; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa ... (21 more)
  you have, the gold does not: 身亡-01 :ARG0 人; 人; 人 :quant 173; 人 :unit 名; organization :part 人; organization; organization :name name; 身亡-01 :temporal date-entity; 身亡-01 :place 行动; 行动
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 通过-01 :ARG0 法官; 法官; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; name :op1 "南非"; 诉-00 :ARG1 country ... (63 more)
  you have, the gold does not: 通过-01 :ARG0 人; 人; 人 :mod international-organization; 通过-01 :ARG1 裁决; 裁决; 裁决 :mod 临时; 临时; 通过-01 :temporal 前; 前 :op1 temporal-quantity; and :op2 要求-01; 要求-01; 要求-01 :ARG0 人; 要求-01 :ARG1 country; 要求-01 :ARG2 必须-01 ... (13 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: and-but :op1 面临-01; 面临-01; 面临-01 :ARG0 local-region; 面临-01 :ARG1 危机; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; 发生-01; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; 发生-01 :aspect activity ... (6 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; and-but :op1 identity-91; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 危机 :mod 饥荒; 饥荒; identity-91 :polarity -; identity-91 :quote 写道-01; identity-91 :aspect state; and-but :op2 饥荒; 饥荒; 饥荒 :mod 大 ... (4 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 报告-01 :ARG0 观察员; 观察员; have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; include-91 :ARG2 人; include-91 ... (12 more)
  you have, the gold does not: 报告-01 :ARG0 人; 人 :mod organization; organization; organization :name name; 死亡-01 :reason or; or :op1 营养; 营养; 营养 :polarity -; or :op2 脱水; 脱水
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: identity-91 :ARG1 international-organization; international-organization; international-organization :name name; 创办-01 :ARG1 组织; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and; and :op1 厨师; 厨师; and :op2 老板 ... (34 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; 创办-01 :ARG1 organization; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; and :op2 致力-01; 致力-01; 致力-01 :ARG0 organization; 致力-01 :ARG1 提供-01; 提供-01 :ARG0 organization; 提供-01 :ARG2 灾民; 提供-01 :aspect process ... (1 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; 开火-01 :temporal temporal-quantity; temporal-quantity :mod 前; 前 :op1 事发-01; 事发-01; 事发-01 :aspect performance; temporal-quantity :quant 两 ... (20 more)
  you have, the gold does not: military :part 狙击手; military; military :name name; name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; 开火-01 :temporal 前; 前 :op1 temporal-quantity; temporal-quantity :quant 2; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :ARG0 organization ... (13 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region ... (9 more)
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 港口 :mod 北部; 港口 :place local-region; local-region; local-region :name name; 卸下-01 :temporal 前; 前 :op1 空袭-01; 前 :duration temporal-quantity; temporal-quantity :quant 1
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 货车 :unit 辆; 货车 :quant 1; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01 ... (26 more)
  you have, the gold does not: 物资 :mod 救援; 救援; 运送-01 :aspect performance; 货车 :possessor organization; organization; organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 仓库 :place city; name; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援 ... (7 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 无人机; 导弹 :mod 制导; 制导; 制导 :mod 精确; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name ... (13 more)
  you have, the gold does not: and :op1 命中-01; 导弹 :mod 精确; 命中-01 :temporal 后; 后; 后 :op1 and; and :op2 移动-01; 移动-01 :ARG1 人员; and :op3 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect performance; and :op4 呼救-01; and :aspect performance
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: ordinal-entity :unit 辆; 辆; 行驶-01 :aspect endeavor; temporal-quantity :quant 数十; 数十; 离-02 :ARG1 位置; 位置; 击毁-01 :place 位置; 击毁-01; 击毁-01 :ARG1 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity :unit 辆; 辆 ... (1 more)
  you have, the gold does not: 行驶-01 :ARG0 车; temporal-quantity :quant 数; 数; 数 :op1 10; 行驶-01 :aspect performance; 命中-01 :mod 也; 也; 离-02 :ARG1 车; 车; 车 :ord ordinal-entity
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 幸存者; 移动-01 :ARG2 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01; 逃命-01 :aspect endeavor ... (35 more)
  you have, the gold does not: but-91; but-91 :ARG1 袭击-01; 无人机 :ord ordinal-entity; 袭击-01 :ARG1 人; 人; 存活-01 :ARG0 人; 存活-01; 存活-01 :aspect state; 袭击-01 :temporal 后; 驶离-01 :ARG0 人; 驶离-01 :ARG1 车; 身亡-01 :cause 袭击-01; 身亡-01 :ARG0 人; 人 ... (8 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 长达-01 :ARG1 distance-quantity; 长达-01 :aspect state; 车 :mod 每一辆; 每一辆 ... (7 more)
  you have, the gold does not: and :op1 命中-01; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 命中-01 :mod 几乎; 命中-01 :temporal 过程; 命中-01 :mod 更; 更; and :op3 逃离-01; 逃离-01 :ARG0 人; 人; 逃离-01 :extent distance-quantity
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01 ... (93 more)
  you have, the gold does not: 称-02; 称-02 :ARG0 military; military; military :name name; name :op1 "以军"; 称-02 :ARG1 but-91; but-91 :ARG1 下达-01; 下达-01 :ARG1 攻击-01; 攻击-01 :ARG1 车队; 车队 :possessor organization; organization; organization :name name; 下达-01 :ARG2 人; 人 ... (6 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 团体; 团体 :mod 该; 该; 印有-01 :ARG1 and; and; and :op1 车顶; and :op2 侧面 ... (24 more)
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; 指出-01 :ARG1 have-concession-91; have-concession-91; have-concession-91 :ARG1 发动-01; 发动-01 :ARG0 military; military; military :name name; name :op1 "以军"; 袭击-01 :place 地带; 地带; 地带 :mod 去; 去 ... (6 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; and :op2 报导-01; 报导-01 :aspect process; 分析-01 :ARG1 影像 ... (48 more)
  you have, the gold does not: and :op1 报导-01; 报导-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 空袭-01; have-mod-91 :ARG2 特征; 特征 :mod 精准; have-mod-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 坐标; 坐标; 坐标 :mod 全球定位; 全球定位; 坐标 :possessor 空袭-01; identity-91 :ARG2 坐标 ... (3 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument ... (6 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 位置 :possessor 空袭-01; 相隔-01 :ARG1 distance-quantity; distance-quantity :unit 米; 米; 相隔-01 :aspect state; and :op2 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 位置; 位置 :possessor 空袭-01; 相隔-01 :ARG1 distance-quantity ... (1 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 地点; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; identity-91 :ARG1 道路 ... (32 more)
  you have, the gold does not: and :op1 指定-01; 道路 :topic 遇袭-00; 遇袭-00 :quant 2; 道路 :mod 人道主义; 可-02 :ARG1 道路; 可-02; 可-02 :ARG1 道路; 可-02 :aspect state; have-place-91 :ARG1 遇袭-00; 旁边 :op1 公路; 公路; 公路 :mod 这; 这
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01 :ARG0 organization; 移送-01 :ARG1 工作者; 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :quant 7; 工作者 :part international-organization ... (17 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 移送-01 :ARG1 人; 人; 人 :quant 7; 人 :mod 人道; organization :part 人; 移送-01 :ARG2 building; building; building :name name; building :place city; name :op2 "市"; 移送-01 :source organization; organization; organization :name name ... (7 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部; 南部 :part local-region
  you have, the gold does not: 医院 :place local-region; name :op2 "南部"
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 人员 :quant 6; 人员 :unit 名; 名; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 运回-01; 遗体 :quant 6; 遗体 :mod 外籍; 运回-01 :ARG2 国家; 国家; 国家 :mod 原居; 原居; 运回-01 :temporal date-entity; but-91 :ARG2 葬-00; 葬-00 :ARG1 雇员; 雇员 :place country
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city; city :name name; name :op1 "拉法"; city :part 南部; 南部 ... (62 more)
  you have, the gold does not: and :op1 人; 人; 人 :quant 1; 人 :place country; and :op2 人; 人; 人 :quant 1; 人 :source country; and :op3 人; 人; 人 :quant 1; 人 :source country; and :op4 人; 人 ... (16 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 人道; 工作者 :mod nationality; nationality; nationality :name name; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value ... (33 more)
  you have, the gold does not: and :op1 要求-03; 要求-03; 要求-03 :ARG0 家属; 家属 :place country; 要求-03 :ARG1 调查-01; 调查-01 :ARG1 事件; 调查-01 :topic 涉及-01; 调查-01 :aspect process; 要求-03 :aspect performance; and :op2 拒绝-01; 家属 :place country; name :op1 "美加"; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01 ... (13 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; 供应-01 :ARG2 平民; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor ... (81 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 供应-01 :ARG2 人; 人; 人 :mod 平民; 人 :place local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect state ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-affirmative 发生-01(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)) ... (292 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (车队(s1) :same-entity 车队(s2)); (空袭-01(s1) :after 宣布-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative 作为-01(s3)); (author :full-affirmative 震惊-01(s3)); (organization(s1) :same-entity organization(s3)); (local-region(s1) :same-entity local-region(s3)); (袭击-01(s2) :same-event 空袭-01(s3)); (宣布-01(s3) :after 坚持-01(s4)); (空袭-01(s3) :same-event 空袭-01(s4)); (date-entity(s5) :overlap 发动-01(s5)); (country(s4) :same-entity country(s5)); (author :full-affirmative 面临-00(s6)); (local-region(s3) :same-entity local-region(s6)); (date-entity(s7) :overlap 身亡-01(s7)); (author :full-affirmative 要求-01(s8)); (author :full-affirmative 必须-01(s8)); (author :neutral-affirmative 进入-01(s8)); (country(s5) :same-entity country(s8)); (local-region(s6) :same-entity local-region(s8)); (author :full-negative identity-91(s9)); (author :full-affirmative 饥荒(s9)); (local-region(s8) :same-entity local-region(s9)); (author :full-affirmative 致力-01(s11)); (organization(s3) :same-entity organization(s11)); (author :full-affirmative 要求-03(s12)) ... (45 more)

## Practice document 11 (zh-t0011)

The document, one sentence per line: the sentence number, a tab, its words.

1	贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。
2	贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。
3	由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。
4	因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊 。
5	虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代 年间 得到 法制 保证 。
6	贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。
7	在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。
8	清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。
9	中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。
10	但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。
11	国民政府 执政 后 ， 废除 贞节 旌表 。
12	2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。
13	这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。
14	牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。
15	建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。
16	上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。
17	贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。
18	建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。
19	北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。
20	如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。
21	台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。
22	其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。
23	根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。
24	现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。
25	有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1b / 牌坊
            :mod (s1m / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1z / 种
            :quant 1
            :part-of (s1q / 牌坊))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1b
        :ARG2 (s1p / 产物
            :mod (s1w / 文化)
            :mod (s1t / 古代)
            :place (s1c / country
                :name (s1cn / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2b / 牌坊
        :mod (s2m / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2p / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2j / 旌表
                    :mod (s2k / 贞节))
                :place (s2c / 社会
                    :mod (s2g / 中国)
                    :mod (s2f / 封建)))
            :ARG1 s2b
            :aspect performance))
    :reason s2z
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3k / 牌坊
            :mod (s3m / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :ARG1-of (s3y / 用于-01
                :ARG2 (s3t / 表扬-01
                    :ARG1 (s3x / 行为
                        :mod (s3w / 女性)
                        :mod (s3g / 守节-00)
                        :mod (s3h2 / 守孝-00))
                    :aspect performance)
                :aspect process))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3kz / 看重-01
        :ARG0 (s3c / 社会
            :mod (s3n / 中国))
        :ARG1 (s3and / and
            :op1 (s3q / 贞操
                :possessor (s3f / 妇女))
            :op2 (s3o / 孝义))
        :temporal (s3e / 时代
            :mod (s3d / 封建))
        :degree intensifier
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4r / 区分-02
        :ARG1 (s4b / 牌坊
            :mod (s4m / 贞孝)
            :mod (s4m2 / 节烈))
        :ARG2 (s4k / 牌坊
            :example (s4l / and
                :op1 (s4c1 / 贞节)
                :op2 (s4c2 / 贞寿)
                :op3 (s4c3 / 贞烈)
                :op4 (s4c4 / 节孝)
                :op5 (s4c5 / 节烈)))
        :mod (s4y / 亦)
        :aspect process)
    :ARG2 (s4hm / have-mod-91
        :ARG1 (s4e / 事迹
            :mod (s4t / 生平)
            :possessor (s4q / 人士
                :mod (s4j / 每个)
                :ARG1-of (s4p / 表扬-01)))
        :ARG2 (s4d / 不同-01)
        :mod (s4g / 均)
        :aspect state)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5and / and
        :op1 (s5t / 追溯-02
            :ARG0 (s5q / 记载-01
                :topic (s5b / 牌坊
                    :mod (s5bm / 贞孝)
                    :mod (s5bm2 / 节烈))
                :ARG1-of (have-degree-91
                    :ARG2 (s5v / 早)
                    :ARG3 (s5u / 最)))
            :ARG1 (s5m / 明代)
            :aspect performance)
        :op2 (s5got / 得到-01
            :ARG0 s5b
            :ARG1 (s5g / 保证
                :mod (s5f / 法制))
            :temporal (s5yn / 年间
                :mod (s5mm / 明代))
            :mod (s5yi / 亦)
            :aspect performance))
    :ARG2 (s5e / 存在-01
        :ARG1 (s5c / 制度
            :mod (s5d / 旌表
                :mod (s5pz / 贞节)))
        :temporal (s5x / 早
            :op1 (s5y / 秦代))
        :mod (s5j / 就)
        :mod (s5k / 已经)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6r / 兴建-01
    :ARG1 (s6b / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6t / 代
        :mod (s6u / 明清)
        :quant 2)
    :place (s6p / 地
        :mod (s6c / 中国)
        :mod (s6q / 各))
    :manner (s6x / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 政府
            :mod (s7k / 当局))
        :ARG1 (s7n / 银两)
        :purpose (s7z / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect process)
        :temporal (s7t / 清代)
        :aspect performance)
    :ARG2 (s7y / 种
        :quant 1
        :part-of (s7f / 方法
            :quant 3
            :unit (s7w / 种)
            :purpose (s7x / 表扬-01
                :ARG0 (s7o / 朝廷)
                :ARG1 (s7q / 旌表
                    :mod (s7r / 贞节))
                :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8s / have-reason-91
    :ARG1 (s8l / 设立-01
        :ARG1 (s8j / 节孝祠)
        :place (s8k / 地
            :mod (s8ch / 中国)
            :mod (s8g / 各))
        :aspect performance)
    :ARG2 (s8d / 达-01
        :polarity -
        :ARG0 (s8c / 当局
            :mod (s8cq / 清代))
        :ARG1 (s8e / 效果
            :mod (s8q / 守节-00)
            :mod (s8r / 守孝-00))
        :reason (s8h / have-mod-91
            :ARG1 (s8n / 数目
                :mod (s8y / 银两))
            :ARG2 (s8x / 有限)
            :aspect state)
        :mod (s8m / 最后)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9r / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9p / 北洋))
    :ARG1 (s9t / 旌表
        :mod (s9q / 贞节))
    :temporal (s9h / 后
        :op1 (s9a / 建立-01
            :ARG1 (s9c / country
                :name (s9n / name :op1 "中华民国"))))
    :mod (s9m / 仍)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 遭到-01
    :ARG0 (s10f / 习惯
        :mod (s10g / 风俗)
        :ARG1-of (s10y / 要求-01
            :ARG1 (s10w / 女性)
            :ARG2 (s10k / 恪守-01
                :ARG0 s10w
                :ARG1 (s10q / 贞节))))
    :ARG1 (s10i / 冲击-01
        :ARG1 s10f
        :cause (s10x / 引发-01
            :ARG0 (s10n / 运动
                :mod (s10o / 新文化))
            :ARG1 (s10j / and
                :op1 (s10a / 解放
                    :mod (s10z / 女性))
                :op2 (s10b / 倡议
                    :mod (s10c / 男女)
                    :mod (s10d / 平等))))
        :aspect performance)
    :temporal (s10t / 不久)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11r / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11t / 旌表
        :mod (s11q / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-01
            :ARG0 s11g
            :aspect state))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12w / 文物局
        :mod (s12x / 衡阳县)
        :mod (s12y / 湖南省)
        :mod (s12cc / country
            :name (s12cn0 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
    :ARG1 (s12b / 牌坊
        :mod (s12m / 贞孝)
        :mod (s12m2 / 节烈)
        :quant 1
        :unit (s12u / 座)
        :mod (s12v / 最后)
        :mod (s12xc / 现存)
        :place (s12c / country
            :name (s12cn / name :op1 "中国"))
        :ARG1-of (s12k / 可-02
            :ARG1 (s12c2 / 考证-01
                :ARG1 (s12t / 时间))))
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13i / and
    :op1 (s13l / 位于-01
        :ARG0 (s13b / 牌坊
            :mod (s13t / 这))
        :ARG1 (s13v / 村
            :mod (s13mm / 柳树)
            :part-of (s13w / 镇
                :mod (s13x / 台源)
                :part-of (s13y / 县
                    :mod (s13z / 该))))
        :aspect state)
    :op2 (s13id / identity-91
        :ARG1 s13b
        :ARG2 (s13j / 建-01
            :ARG0 (s13p / 村民
                :mod (s13q / 当地))
            :ARG1 s13b
            :affectee (s13pp / person
                :name (s13n / name :op1 "廖黄氏")
                :mod (s13r / 寡妇)
                :mod (s13s / 守节-00))
            :temporal (s13d / date-entity :year 1921)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14i / and
    :op1 (s14a / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14w1 / 上
            :op1 (s14w / 牌坊))
        :aspect performance)
    :op2 (s14b / 刻-01
        :ARG1 (s14q / 字
            :quant 4
            :mod (s14r / 节励)
            :mod (s14r2 / 松筠)
            :ARG1-of (s14d / 题写-01
                :ARG0 (s14p / person
                    :name (s14pn / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-91
                        :ARG2 (s14o / country
                            :name (s14on / name :op1 "中华民国"))
                        :ARG3 (s14t / 总统
                            :mod (s14u / 大)
                            :ord (s14x / ordinal-entity :value 2))))
                :aspect performance))
        :ARG2 (s14v / 上
            :op1 s14s)
        :mod (s14g / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15n / 不同-01
        :ARG1 (s15f / 形式
            :mod (s15j / 建筑))
        :reason (s15k / 因应-00
            :ARG1 (s15l / 地区
                :mod (s15m / 各)))
        :mod (s15o / 略)
        :aspect state)
    :op2 (s15i2 / identity-91
        :ARG1 s15f
        :ARG2 (s15q / 形式
            :mod (s15r / 牌楼))
        :mod (s15y / 一般)
        :aspect state)
    :op3 (s15i3 / identity-91
        :ARG1 (s15u / 少数)
        :ARG2 (s15w / 形式
            :mod (s15v / 墓碑))
        :mod (s15x / 则)
        :aspect state))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16p / 字
            :quant 4
            :mod (s16g / 大)
            :place (s16o / 上面)
            :ARG1-of (s16u / 用-01
                :frequency (s16f / 常)
                :aspect habitual))
        :ARG2 (s16e / 字
            :example (s16and / and
                :op1 (s16a1 / 钦)
                :op2 (s16a2 / 旌)
                :op3 (s16a3 / 节)
                :op4 (s16a4 / 孝)))
        :aspect state)
    :op2 (s16or / or
        :op1 (s16m / 可能-01
            :ARG1 (s16j / 记载-01
                :place (s16z3 / 下面)
                :ARG1 (s16y / 事迹
                    :mod (s16z / 节妇)
                    :mod (s16z2 / 资料))
                :aspect process)
            :aspect state)
        :op2 (s16f2 / 附-01
            :ARG1 (s16d / 对联
                :mod (s16d2 / 诗句)
                :mod (s16d3 / 相关))
            :place (s16d4 / 两侧)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17m / 必须-01
    :ARG1 (s17c / have-condition-91
        :ARG1 (s17g / 兴建-01
            :ARG1 (s17b / 牌坊
                :mod (s17p / 贞孝)
                :mod (s17p2 / 节烈))
            :aspect process)
        :ARG2 (s17d / 得到-01
            :ARG0 s17b
            :ARG1 (s17k / 准许-01
                :ARG0 (s17o / 官方)
                :ARG1 s17g
                :aspect performance)
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18m / 掌控-01
        :ARG0 (s18d / 官
            :mod (s18e / 地方))
        :ARG1 (s18p / 程序
            :mod (s18j / 建造))
        :aspect performance)
    :op2 (s18b / 报告-01
        :ARG0 s18d
        :ARG2 (s18c / 督抚
            :mod (s18q / 直省))
        :temporal (s18h / 后
            :op1 (s18v / 查访-01
                :ARG0 s18d
                :aspect performance))
        :aspect performance)
    :op3 (s18r / 上报-01
        :ARG2 (s18l / 部
            :mod (s18l2 / 礼))
        :ARG1 (s18c2 / 奏请-00
            :ARG1 (s18t / 旌表))
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19aa / 允许-01
        :ARG0 (s19g / 政府
            :mod (s19n / 北洋))
        :ARG1 (s19t / 旌表
            :mod (s19q / 贞节))
        :ARG2 (s19b / 建-01
            :ARG0 (s19c / 同乡)
            :ARG1 (s19k / and
                :op1 (s19z / 坊)
                :op2 (s19y / 碑))
            :affectee (s19r / and
                :op1 (s19p / 人
                    :ARG1-of (s19q2 / 褒扬-01))
                :op2 (s19f / 家属)))
        :temporal (s19h / 时期
            :mod s19g)
        :aspect performance)
    :op2 (s19w / 撰写-01
        :ARG0 (s19o / 官员
            :mod (s19ol / 地方))
        :ARG1 (s19xx / 碑文)
        :mod (s19xy / 亦)
        :manner (s19xz / 亲)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20w / 撰写-01
    :ARG0 (s20p / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20h / have-org-role-91
            :ARG2 (s20o / 检察厅
                :mod (s20q / 四川)
                :mod (s20r / 高等))
            :ARG3 (s20l / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20x / person
        :name (s20xn / name :op1 "牛萧福贞")
        :mod (s20y / 寡妇)
        :ARG1-of (s20z / 死-01
            :place (s20c / city
                :name (s20cn / name :op1 "成都"))
            :manner (s20zz / 惨)
            :aspect performance))
    :temporal (s20d / date-entity :year 1924 :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21t / 地区
            :mod (s21tt / 台金))
        :ARG2 (s21b / 牌坊
            :mod (s21m / 贞孝)
            :mod (s21m2 / 节烈)
            :quant (s21q / at-least
                :op1 10)
            :unit (s21u / 座))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21c / 坊
            :mod (s21c2 / 节孝)
            :possessor (s21pp / person
                :name (s21n / name :op1 "邱良功")
                :mod (s21mo / 母))
            :ARG0-of (s21p / 位于-01
                :ARG1 (s21k / county
                    :name (s21kn / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21h / 国定))
        :mod (s21j / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22i / 包括-01
    :ARG0 (s22z / 牌坊
        :mod (s22zt / 其他)
        :mod (s22zq / 有名)
        :mod (s22zm / 贞孝)
        :mod (s22zm2 / 节烈))
    :ARG1 (s22and / and
        :op1 (s22a / 坊
            :mod (s22b / 贞孝)
            :mod (s22c / 林氏)
            :place (s22d / city-district
                :name (s22dn / name :op1 "大甲区")
                :part-of (s22e / city
                    :name (s22en / name :op1 "台中市"))))
        :op2 (s22f / 坊
            :mod (s22g / 节孝)
            :mod (s22h / 黄氏)
            :place (s22j / park
                :name (s22jn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                :part-of (s22k / city
                    :name (s22kn / name :op1 "台北市")))))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23e / exist-91
        :ARG1 (s23c / city
            :name (s23cn / name :op1 "厦门市")
            :part-of (s23pr / province
                :name (s23prn / name :op1 "福建省")))
        :ARG2 (s23t / 牌坊
            :mod (s23w / 贞孝)
            :mod (s23w2 / 节烈)
            :quant 11
            :unit (s23u / 座)
            :mod (s23v / 总共))
        :temporal (s23y / 现在)
        :mod (s23z / 还)
        :reason (s23r / 报道-01
            :ARG0 (s23nw / newspaper
                :name (s23nn / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity :year 2013)
            :aspect performance)
        :aspect state)
    :op2 (s23f / exist-91
        :ARG1 (s23hn / province
            :name (s23hnn / name :op1 "湖南省"))
        :ARG2 (s23g / 牌坊
            :quant (s23q / at-least
                :op1 1)
            :unit (s23ug / 座))
        :mod (s23h / 则)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24c / 认为-01
    :ARG0 (s24p / 社会
        :mod (s24q / 现代)
        :mod (s24r / 普遍))
    :ARG1 (s24and / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24t / 牌坊
                :mod (s24x / 贞节))
            :ARG1 (s24y / 自由
                :possessor (s24z / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24b
            :ARG2 (s24w / 糟粕
                :possessor (s24v / 社会
                    :mod (s24vv / 封建)))
            :aspect state))
    :aspect state)

# ::snt 25
# sentence level graph:
(s25c / 认为-01
    :ARG0 (s25p / 学者
        :mod (s25q / 现代))
    :mod (s25x / 亦)
    :ARG1 (s25and / and
        :op1 (s25i / identity-91
            :ARG1 (s25b / 牌坊
                :mod (s25bm / 贞节))
            :ARG2 (s25t / 工具
                :purpose (s25j / 炫耀-01
                    :ARG0 (s25r / 人家
                        :mod (s25ds / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25h / 地位
                        :mod (s25hd / 显赫)
                        :possessor s25r)
                    :aspect performance))
            :mod (s25ti / 其实)
            :aspect state)
        :op2 (s25k / 进行-04
            :polarity -
            :ARG0 s25r
            :ARG1 (s25g / 关怀-01
                :ARG0 s25r
                :ARG1 (s25w / 妇女
                    :mod (s25v / 守节))
                :mod (s25u / 真正)
                :aspect performance)
            :aspect performance))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :before s2d)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3kz)
               (document-creation-time :overlap s4h)
               (document-creation-time :overlap s4r)
               (document-creation-time :overlap s4hm)
               (document-creation-time :before s5e)
               (document-creation-time :before s5t)
               (document-creation-time :before s5got)
               (document-creation-time :before s5a)
               (document-creation-time :before s6r)
               (document-creation-time :before s7i)
               (document-creation-time :before s7b)
               (document-creation-time :before s8s)
               (document-creation-time :before s8d)
               (document-creation-time :before s8l)
               (document-creation-time :before s9r)
               (document-creation-time :before s10r)
               (document-creation-time :before s11r)
               (document-creation-time :before s12d)
               (s12d :overlap s12f)
               (document-creation-time :overlap s12c2)
               (document-creation-time :overlap s12k)
               (document-creation-time :before s13d)
               (s13d :overlap s13j)
               (document-creation-time :overlap s13l)
               (document-creation-time :overlap s13id)
               (document-creation-time :overlap s14i)
               (document-creation-time :overlap s15a)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16m)
               (document-creation-time :overlap s17m)
               (document-creation-time :overlap s17c)
               (document-creation-time :before s18m)
               (document-creation-time :before s18b)
               (document-creation-time :before s18r)
               (document-creation-time :before s19a)
               (document-creation-time :before s19w)
               (document-creation-time :before s20d)
               (s20d :overlap s20w)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21l)
               (document-creation-time :overlap s22i)
               (document-creation-time :before s23d)
               (s23d :overlap s23r)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23f)
               (document-creation-time :overlap s24c)
               (document-creation-time :overlap s25c)
               (s24c :overlap s25c))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3r)
            (author :full-affirmative s3i)
            (author :full-affirmative s3kz)
            (author :full-affirmative s4h)
            (author :full-affirmative s4r)
            (author :full-affirmative s4hm)
            (author :full-affirmative s5a)
            (author :full-affirmative s5t)
            (author :full-affirmative s5got)
            (author :full-affirmative s5e)
            (author :full-affirmative s6r)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8l)
            (author :full-affirmative s9r)
            (author :full-affirmative s10r)
            (author :full-affirmative s11r)
            (author :full-affirmative s12f)
            (author :neutral-affirmative s12c2)
            (author :full-affirmative s12k)
            (author :full-affirmative s13l)
            (author :full-affirmative s13id)
            (author :full-affirmative s13j)
            (author :full-affirmative s14a)
            (author :full-affirmative s14b)
            (author :full-affirmative s15n)
            (author :full-affirmative s15i2)
            (author :full-affirmative s15i3)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16m)
            (author :full-affirmative s16f2)
            (author :full-affirmative s17m)
            (author :full-affirmative s17c)
            (author :full-affirmative s17g)
            (author :full-affirmative s17d)
            (author :full-affirmative s18m)
            (author :full-affirmative s18b)
            (author :full-affirmative s18r)
            (author :full-affirmative s19a)
            (author :full-affirmative s19w)
            (author :full-affirmative s20w)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s22i)
            (author :full-affirmative s23e)
            (author :full-affirmative s23f)
            (author :full-affirmative s23r)
            (author :full-affirmative s24c)
            (author :full-affirmative s24i)
            (author :full-affirmative s25c)
            (author :full-affirmative s25i)
            (author :full-affirmative s25k)
            (s24p :full-affirmative s24b)
            (s24p :full-affirmative s24i)
            (s25p :full-affirmative s25i)
            (s25p :full-affirmative s25k))
    :coref ((s1b :same-entity s2b)
            (s2b :same-entity s3k)
            (s3k :same-entity s4b)
            (s4b :same-entity s5b)
            (s5b :same-entity s6b)
            (s6b :same-entity s7p)
            (s7p :same-entity s12b)
            (s12b :same-entity s13b)
            (s13b :same-entity s14w)
            (s14w :same-entity s17b)
            (s17b :same-entity s21b)
            (s21b :same-entity s22z)
            (s22z :same-entity s23t)
            (s23t :same-entity s24t)
            (s24t :same-entity s25b)
            (s9g :same-entity s19g)
            (s5a :same-event s5got))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :aspect state
        :ARG1 (s1p / 牌坊
            :mod (s1j / 节烈)
            :mod (s1k / 贞孝))
        :ARG2 (s1c / 种
            :quant 1
            :part-of (s1b / 牌坊)))
    :op2 (s1i2 / identity-91
        :aspect state
        :ARG1 s1p
        :ARG2 (s1d / 产物
            :mod (s1e / 文化)
            :mod (s1f / 古代)
            :mod (s1g / country
                :name (s1n / name
                    :op1 "中国")))))
# ::snt 2
# sentence level graph:
(s2a / identity-91
    :aspect state
    :ARG1 (s2p / 牌坊
        :mod (s2j / 节烈)
        :mod (s2k / 贞孝))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :aspect performance
            :cause (s2sy / 制度
                :mod (s2q / 贞节)
                :mod (s2r / 旌表)
                :mod (s2u / country
                    :name (s2n / name
                        :op1 "中国"))))))
# ::snt 3
# sentence level graph:
(s3a / have-reason-91
    :ARG1 (s3b / identity-91
        :aspect state
        :ARG1 (s3p / 牌坊
            :mod (s3j / 节烈)
            :mod (s3k / 贞孝))
        :ARG2 (s3r / 奖励
            :purpose (s3d / 表扬-01
                :aspect performance
                :ARG1 (s3w / 行为
                    :mod (s3x / 守节)
                    :mod (s3y / 守孝)
                    :mod (s3f / 女性)))))
    :ARG2 (s3g / 看重-01
        :aspect state
        :degree intensifier
        :ARG0 (s3h / 社会
            :mod (s3i / country
                :name (s3n / name
                    :op1 "中国")))
        :ARG1 (s3m / and
            :op1 (s3q / 贞操)
            :op2 (s3z / 孝义))
        :temporal (s3e / 时代
            :mod (s3t / 封建))))
# ::snt 4
# sentence level graph:
(s4a / have-reason-91
    :ARG1 (s4b / 区分-02
        :aspect process
        :mod (s4m / 亦)
        :ARG1 (s4p / 牌坊
            :mod (s4q / 贞孝节烈))
        :ARG2 (s4c / and
            :op1 (s4d / 牌坊
                :mod (s4e / 贞节))
            :op2 (s4f / 牌坊
                :mod (s4g / 贞寿))
            :op3 (s4h / 牌坊
                :mod (s4i / 贞烈))
            :op4 (s4r / 牌坊
                :mod (s4t / 节孝))
            :op5 (s4u / 牌坊
                :mod (s4v / 节烈))))
    :ARG2 (s4w / 不同-01
        :aspect state
        :ARG1 (s4x / 事迹
            :mod (s4y / 生平))))
# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 追溯-02
            :aspect performance
            :ARG0 (s5h / 记载
                :topic (s5p / 牌坊
                    :mod (s5q / 贞孝)
                    :mod (s5r / 节烈))
                :ARG1-of (s5s / have-degree-91
                    :ARG2 (s5m / 早)
                    :ARG3 (s5n / 最)))
            :ARG1 (s5o / 明代))
        :op2 (s5t / 得到-01
            :aspect performance
            :ARG0 s5p
            :ARG1 (s5u / 保证
                :mod (s5v / 法制))
            :mod (s5w / 亦)
            :temporal (s5x / 年间
                :mod (s5y / 明代))))
    :ARG2 (s5z / 存在-01
        :aspect state
        :ARG1 (s5aa / 制度
            :mod (s5ab / 旌表)
            :mod (s5ac / 贞节))
        :temporal (s5ad / 早
            :op1 (s5ae / 秦代))
        :mod (s5af / 已经)))
# ::snt 6
# sentence level graph:
(s6a / 兴建-01
    :aspect performance
    :ARG1 (s6b / 牌坊
        :mod (s6c / 贞孝节烈))
    :temporal (s6d / 代
        :mod (s6e / 明清)
        :quant 2)
    :place (s6f / 地方
        :mod (s6g / 各)
        :part-of (s6h / country
            :name (s6n / name
                :op1 "中国")))
    :manner (s6i / 大肆))
# ::snt 7
# sentence level graph:
(s7a / identity-91
    :aspect state
    :ARG1 (s7b / 拨发-01
        :aspect performance
        :ARG0 (s7c / 当局
            :mod (s7d / 政府))
        :ARG1 (s7e / 银两)
        :purpose (s7f / 兴建-01
            :aspect process
            :ARG1 (s7g / 牌坊
                :mod (s7h / 贞孝)
                :mod (s7i / 节烈)))
        :temporal (s7j / 清代))
    :ARG2 (s7k / 种
        :quant 1
        :part-of (s7l / 方法
            :quant 3
            :unit (s7m / 种))))
# ::snt 8
# sentence level graph:
(s8a / have-reason-91
    :ARG1 (s8b / 设立-01
        :aspect performance
        :temporal (s8p / 最后)
        :ARG0 (s8c / 当局
            :mod (s8d / 清代))
        :ARG1 (s8e / 节孝祠)
        :place (s8f / 地方
            :mod (s8g / 各)
            :part-of (s8h / country
                :name (s8i / name
                    :op1 "中国"))))
    :ARG2 (s8j / 达-01
        :aspect performance
        :polarity -
        :ARG0 (s8k / 数目
            :mod (s8l / 有限))
        :ARG1 (s8m / 效果)))
# ::snt 9
# sentence level graph:
(s9a / 实行-01
    :aspect performance
    :ARG0 (s9b / 政府
        :mod (s9c / 北洋))
    :ARG1 (s9d / 旌表
        :mod (s9e / 贞节))
    :mod (s9f / 仍)
    :temporal (s9g / 后
        :op1 (s9h / 建立-01
            :aspect performance
            :ARG1 (s9i / country
                :name (s9j / name
                    :op1 "中华民国")))))
# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10b / 冲击-01
        :aspect performance
        :ARG1 (s10c / 风俗
            :mod (s10d / 习惯)
            :ARG1-of (s10e / 要求-01
                :aspect state
                :ARG1 (s10f / 女性)
                :ARG2 (s10g / 恪守-01
                    :aspect state
                    :ARG0 s10f
                    :ARG1 (s10h / 贞节))))
        :temporal (s10q / 不久)
        :cause (s10i / 引发-01
            :aspect performance
            :ARG0 (s10j / 运动
                :mod (s10k / 新文化))
            :ARG1 (s10l / and
                :op1 (s10m / 解放
                    :mod (s10n / 女性))
                :op2 (s10o / 平等
                    :mod (s10p / 男女))))))
# ::snt 11
# sentence level graph:
(s11a / 废除-01
    :aspect performance
    :ARG0 (s11b / government-organization
        :name (s11c / name
            :op1 "国民政府"))
    :ARG1 (s11d / 旌表
        :mod (s11e / 贞节))
    :temporal (s11f / 后
        :op1 (s11g / 执政-01
            :aspect performance
            :ARG0 s11b)))
# ::snt 12
# sentence level graph:
(s12a / 发现-01
    :aspect performance
    :ARG0 (s12b / 文物局
        :mod (s12c / 衡阳县))
    :ARG1 (s12d / 牌坊
        :mod (s12e / 贞孝)
        :mod (s12f / 节烈)
        :quant 1
        :unit (s12g / 座)
        :mod (s12h / 最后))
    :temporal (s12j / date-entity
        :year 2015))
# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 位于-01
        :aspect state
        :ARG0 (s13c / 牌坊
            :mod (s13d / 这)
            :quant 1
            :unit (s13e / 座))
        :ARG1 (s13f / human-settlement
            :name (s13g / name
                :op1 "台源"
                :op2 "镇"
                :op3 "柳树"
                :op4 "村")))
    :op2 (s13h / identity-91
        :aspect state
        :ARG1 s13c
        :ARG2 (s13i / 建-01
            :aspect performance
            :ARG0 (s13j / 村民
                :mod (s13k / 当地))
            :ARG1 s13c
            :affectee (s13l / person
                :mod (s13m / 寡妇)
                :name (s13n / name
                    :op1 "廖黄氏"))
            :temporal (s13o / date-entity
                :year 1921))))
# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 放-01
        :aspect performance
        :ARG1 (s14c / 石匾)
        :place (s14d / 牌坊))
    :op2 (s14e / 刻-01
        :aspect state
        :place s14c
        :ARG1 (s14f / 字
            :quant 4
            :ARG1-of (s14g / 题写-01
                :aspect performance
                :ARG0 (s14h / individual-person
                    :name (s14i / name
                        :op1 "徐世昌")
                    :ARG1-of (s14p / have-org-role-91
                        :ARG2 (s14j / country
                            :name (s14k / name
                                :op1 "中华民国"))
                        :ARG3 (s14q / 总统
                            :ord (s14r / ordinal-entity
                                :value 2))))
                :ARG1 (s14m / thing
                    :name (s14n / name
                        :op1 "“"
                        :op2 "节励"
                        :op3 "松筠"
                        :op4 "”"))))))
# ::snt 15
# sentence level graph:
(s15a / but-91
    :ARG1 (s15b / and
        :op1 (s15c / identity-91
            :aspect state
            :ARG1 (s15d / 形式
                :mod (s15e / 建筑))
            :ARG2 (s15f / 形式
                :mod (s15g / 牌楼)))
        :op2 (s15h / identity-91
            :aspect state
            :ARG1 (s15n / 少数)
            :ARG2 (s15i / 形式
                :mod (s15j / 墓碑))))
    :ARG2 (s15k / 不同-01
        :aspect state
        :ARG1 s15d
        :cause (s15l / 地区
            :mod (s15m / 各))))
# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / identity-91
        :aspect state
        :ARG1 (s16c / 字
            :quant 4
            :frequency (s16e / 常))
        :ARG2 (s16f / thing
            :name (s16g / name
                :op1 "钦"
                :op2 "旌"
                :op3 "节"
                :op4 "孝")))
    :op2 (s16h / or
        :op1 (s16i / 记载-01
            :aspect process
            :ARG1 (s16j / 事迹
                :mod (s16k / 节妇)))
        :op2 (s16l / 附-01
            :aspect performance
            :ARG1 (s16m / and
                :op1 (s16q / 对联
                    :mod (s16n / 相关))
                :op2 (s16p / 诗句))
            :place (s16o / 两侧))))
# ::snt 17
# sentence level graph:
(s17a / 必须-01
    :aspect state
    :ARG1 (s17b / 得到-01
        :aspect process
        :ARG0 (s17p / 牌坊
            :mod (s17q / 贞孝节烈))
        :ARG1 (s17c / 准许
            :mod (s17d / 官方))
        :purpose (s17e / 兴建-01
            :aspect process
            :ARG1 s17p)))
# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 掌控-01
        :aspect state
        :ARG0 (s18c / 官
            :mod (s18d / 地方))
        :ARG1 (s18e / 程序
            :mod (s18f / 建造-01
                :aspect performance)))
    :op2 (s18g / 报告-01
        :aspect performance
        :ARG0 s18c
        :ARG2 (s18h / 督抚
            :mod (s18i / 直省))
        :temporal (s18k / 后
            :op1 (s18l / 查访-01
                :aspect performance
                :ARG0 s18c)))
    :op3 (s18m / 上报-01
        :aspect performance
        :ARG0 s18c
        :ARG2 (s18n / 礼部))
    :op4 (s18o / 奏请-00
        :aspect performance
        :ARG1 (s18p / 旌表)))
# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 允许-01
        :aspect performance
        :ARG0 (s19c / 政府
            :mod (s19d / 北洋))
        :ARG1 (s19e / and
            :op1 (s19f / 人
                :ARG1-of (s19g / 褒扬-01
                    :aspect performance))
            :op2 (s19h / 家属)
            :op3 (s19i / 同乡))
        :ARG2 (s19j / 建-01
            :aspect performance
            :ARG0 s19i
            :ARG1 (s19k / and
                :op1 (s19l / 坊)
                :op2 (s19m / 碑))))
    :op2 (s19n / 撰写-01
        :aspect performance
        :ARG0 (s19o / 官员
            :mod (s19p / 地方))
        :ARG1 (s19q / 碑文)
        :mod (s19r / 亦)
        :manner (s19s / 亲))
    :temporal (s19t / 时期
        :mod (s19u / 北洋)))
# ::snt 20
# sentence level graph:
(s20a / 撰写-01
    :aspect performance
    :ARG0 (s20b / individual-person
        :name (s20c / name
            :op1 "黄绶")
        :ARG1-of (s20d / have-org-role-91
            :ARG2 (s20e / government-organization
                :name (s20f / name
                    :op1 "四川"
                    :op2 "高等"
                    :op3 "检察厅"))
            :ARG3 (s20g / 检察长)))
    :ARG1 (s20h / 碑文)
    :affectee (s20i / person
        :mod (s20j / 寡妇)
        :name (s20l / name
            :op1 "牛萧福贞"))
    :temporal (s20m / date-entity
        :year 1924
        :month 11))
# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / exist-91
        :aspect state
        :ARG1 (s21c / 地区
            :mod (s21d / 台金))
        :ARG2 (s21e / 牌坊
            :quant (s21f / 至少
                :op1 10)
            :mod (s21g / 贞孝)
            :mod (s21h / 节烈)))
    :op2 (s21i / 列为-01
        :aspect performance
        :ARG1 (s21j / 牌坊
            :name (s21k / name
                :op1 "邱良功"
                :op2 "母"
                :op3 "节孝坊")
            :place (s21m / county
                :name (s21n / name
                    :op1 "金门"
                    :op2 "县")))
        :ARG2 (s21o / 古迹
            :mod (s21p / 国定))
        :mod (s21q / 更)))
# ::snt 22
# sentence level graph:
(s22a / 包括-01
    :aspect state
    :ARG0 (s22b / 牌坊
        :mod (s22c / 其他)
        :mod (s22d / 有名)
        :mod (s22p / 贞孝)
        :mod (s22q / 节烈))
    :ARG1 (s22f / and
        :op1 (s22g / 牌坊
            :name (s22h / name
                :op1 "林氏"
                :op2 "贞孝坊")
            :place (s22i / city
                :name (s22j / name
                    :op1 "台中市")))
        :op2 (s22k / 牌坊
            :name (s22l / name
                :op1 "黄氏"
                :op2 "节孝坊")
            :place (s22m / park
                :name (s22n / name
                    :op1 "二二八"
                    :op2 "和平"
                    :op3 "纪念"
                    :op4 "公园")))))
# ::snt 23
# sentence level graph:
(s23a / 报道-01
    :aspect performance
    :ARG0 (s23b / newspaper
        :name (s23c / name
            :op1 "厦门"
            :op2 "晚报"))
    :ARG1 (s23d / and
        :op1 (s23e / exist-91
            :aspect state
            :ARG1 (s23f / city
                :name (s23g / name
                    :op1 "厦门市")
                :part-of (s23h / province
                    :name (s23i / name
                        :op1 "福建省")))
            :ARG2 (s23j / 牌坊
                :quant 11
                :unit (s23k / 座)
                :mod (s23l / 贞孝)
                :mod (s23m / 节烈))
            :temporal (s23n / 现在)
            :mod (s23o / 还))
        :op2 (s23p / exist-91
            :aspect state
            :ARG1 (s23q / province
                :name (s23r / name
                    :op1 "湖南省"))
            :ARG2 (s23s / 牌坊
                :quant (s23t / 至少
                    :op1 1)
                :unit (s23v / 座))))
    :temporal (s23u / date-entity
        :year 2013))
# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :aspect state
    :ARG0 (s24b / 社会
        :mod (s24c / 现代))
    :mod (s24d / 普遍)
    :ARG1 (s24e / and
        :op1 (s24f / 束缚-01
            :aspect state
            :ARG0 (s24g / 牌坊
                :mod (s24h / 贞节))
            :ARG1 (s24i / 自由
                :possessor (s24j / 女子)))
        :op2 (s24k / identity-91
            :aspect state
            :ARG1 s24g
            :ARG2 (s24l / 糟粕
                :mod (s24m / 社会
                    :mod (s24n / 封建))))))
# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / exist-91
        :aspect state
        :ARG2 (s25c / 学者
            :mod (s25d / 现代)))
    :op2 (s25e / 认为-01
        :aspect state
        :mod (s25f / 亦)
        :ARG0 s25c
        :ARG1 (s25g / and
            :op1 (s25h / identity-91
                :aspect state
                :ARG1 (s25i / 牌坊
                    :mod (s25j / 贞节))
                :ARG2 (s25k / 工具
                    :ARG1-of (s25l / 炫耀-01
                        :aspect performance
                        :ARG0 (s25m / 人家
                            :mod (s25n / 大户)
                            :ARG1-of (s25o / 富有))
                        :ARG1 (s25p / 地位
                            :mod (s25q / 显赫)
                            :possessor s25m))))
            :op2 (s25r / 进行-04
                :aspect performance
                :polarity -
                :mod (s25t / 真正)
                :ARG0 s25m
                :ARG1 (s25u / 关怀
                    :ARG1 (s25v / 妇女
                        :mod (s25w / 守节)))))))
# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
            (document-creation-time :overlap s2a)
            (document-creation-time :overlap s3b)
            (document-creation-time :before s6a)
            (document-creation-time :before s11a)
            (document-creation-time :before s12j)
            (s12j :overlap s12a)
            (document-creation-time :overlap s21b)
            (document-creation-time :overlap s22a)
            (document-creation-time :before s20m)
            (s20m :overlap s20a)
            (document-creation-time :before s23u)
            (s23u :overlap s23a)
            (document-creation-time :overlap s24a)
            (document-creation-time :overlap s25e))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2a)
            (author :full-affirmative s3b)
            (author :full-affirmative s3d)
            (author :full-affirmative s3g)
            (author :full-affirmative s4b)
            (author :full-affirmative s4w)
            (author :full-affirmative s5c)
            (author :full-affirmative s5t)
            (author :full-affirmative s5z)
            (author :full-affirmative s6a)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s7f)
            (author :full-affirmative s8b)
            (author :full-negative s8j)
            (author :full-affirmative s9a)
            (author :full-affirmative s9h)
            (author :full-affirmative s10b)
            (author :full-affirmative s10e)
            (author :full-affirmative s10g)
            (author :full-affirmative s10i)
            (author :full-affirmative s11a)
            (author :full-affirmative s11g)
            (author :full-affirmative s12a)
            (author :full-affirmative s13b)
            (author :full-affirmative s13h)
            (author :full-affirmative s13i)
            (author :full-affirmative s14b)
            (author :full-affirmative s14e)
            (author :full-affirmative s14g)
            (author :full-affirmative s15c)
            (author :full-affirmative s15h)
            (author :full-affirmative s15k)
            (author :full-affirmative s16b)
            (author :neutral-affirmative s16i)
            (author :full-affirmative s16l)
            (author :full-affirmative s17a)
            (author :full-affirmative s17b)
            (author :full-affirmative s17e)
            (author :full-affirmative s18b)
            (author :full-affirmative s18g)
            (author :full-affirmative s18l)
            (author :full-affirmative s18m)
            (author :full-affirmative s18o)
            (author :full-affirmative s19b)
            (author :full-affirmative s19j)
            (author :full-affirmative s19n)
            (author :full-affirmative s20a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21i)
            (author :full-affirmative s22a)
            (author :full-affirmative s23a)
            (author :full-affirmative s23e)
            (author :full-affirmative s23p)
            (author :full-affirmative s24a)
            (author :full-affirmative s24k)
            (author :full-affirmative s25b)
            (author :full-affirmative s25e)
            (author :full-affirmative s25h)
            (author :full-affirmative s25l)
            (author :full-negative s25r)
            (s24b :full-affirmative s24f)
            (s25c :full-affirmative s25h))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6b)
            (s6b :same-entity s7g)
            (s7g :same-entity s12d)
            (s12d :same-entity s13c)
            (s13c :same-entity s14d)
            (s14d :same-entity s17p)
            (s1g :same-entity s2u)
            (s2u :same-entity s3i)
            (s3i :same-entity s6h)
            (s6h :same-entity s8h)
            (s9b :same-entity s19c)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1x / 牌坊
            :mod (s1x4 / 贞孝)
            :mod (s1x8 / 节烈))
        :ARG2 (s1x5 / 牌坊
            :quant (s1x6 / 一)
            :unit (s1x7 / 种)))
    :ARG2 (s1x2 / 产物
        :mod (s1x3 / 文化)
        :era (s1x9 / 古代
            :place (s1c / country
                :name (s1n / name
                    :op1 "中国")))))

# ::snt 2
# sentence level graph:
(s2i2 / identity-91
    :ARG1 (s2x / 牌坊
        :mod (s2x11 / 贞孝)
        :mod (s2x12 / 节烈))
    :ARG2 (s2x5 / 产物)
    :cause (s2x6 / 制度
        :mod (s2x2 / 旌表
            :mod (s2x8 / 贞节))
        :place (s2x9 / 社会
            :mod (s2x10 / 封建)
            :place (s2c / country
                :name (s2n2 / name
                    :op1 "中国")))))

# ::snt 3
# sentence level graph:
(s3h3 / have-cause-91
    :ARG1 (s3x / 看重-01
        :ARG0 (s3x2 / 社会
            :place (s3c2 / country
                :name (s3n / name
                    :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3x3 / 贞操)
            :op2 (s3x5 / 孝义)
            :possessor-of (s3x6 / 妇女))
        :degree (s3x7 / 非常)
        :aspect state
        :era (s3x17 / 时代
            :mod (s3x16 / 封建)))
    :ARG2 (s3i / identity-91
        :ARG1 (s3x8 / 牌坊
            :mod (s3x9 / 贞孝节烈))
        :ARG2 (s3x10 / 奖励
            :purpose (s3x11 / 表扬-01
                :ARG1 (s3x12 / 行为
                    :mod (s3a2 / and
                        :op1 (s3x13 / 守节)
                        :op2 (s3x14 / 守孝)))
                :ARG2 (s3x15 / 女性)
                :aspect performance))))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-01
        :ARG0 (s4a / 牌坊
            :mod (s4x9 / 贞孝节烈))
        :ARG1 (s4x7 / 牌坊
            :mod (s4a2 / and
                :op1 (s4x10 / 贞节)
                :op2 (s4x / 贞寿)
                :op3 (s4x11 / 贞烈)
                :op4 (s4x12 / 节孝)
                :op5 (s4x13 / 节烈)))
        :mod (s4i / 亦)
        :aspect performance)
    :ARG2 (s4x2 / 同-00
        :ARG0 (s4j / 事迹
            :possessor-of (s4p / 人士
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)
                :quant (s4x4 / 每)
                :unit (s4x3 / 个))
            :mod (s4x6 / 生平))
        :polarity -
        :mod (s4x5 / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :op1 (s5x / 存在-01
        :ARG0 (s5x2 / 制度
            :mod (s5x10 / 贞节
                :mod (s5x18 / 旌表)))
        :temporal (s5x4 / 秦代)
        :aspect state
        :mod (s5x5 / 已经)
        :mod (s5x13 / 早))
    :op2 (s5c / consecutive
        :ARG1 (s5x6 / 追溯-02
            :ARG1 (s5x7 / 记载
                :topic (s5x8 / 牌坊
                    :mod (s5x9 / 贞孝节烈))
                :mod (s5x14 / 早
                    :degree-of (s5x15 / 最)))
            :ARG2 (s5x3 / 明代)
            :aspect performance)
        :ARG2 (s5x11 / 得到-01
            :ARG0 s5x8
            :ARG1 (s5x12 / 保证
                :mod (s5x17 / 法制))
            :aspect performance
            :temporal (s5x20 / 年間
                :op1 (s5x16 / 明代)))))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6x2 / 牌坊
        :mod (s6x3 / 贞孝节烈))
    :temporal (s6x4 / 明清
        :quant (s6x7 / 二)
        :unit (s6x8 / 代))
    :place (s6x5 / 各地
        :part (s6c / country
            :name (s6n / name
                :op1 "中国")))
    :manner (s6x6 / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 拨发-01
        :ARG0 (s7g / government-organization
            :name (s7n / name
                :op1 "政府")
            :mod (s7x4 / 当局))
        :ARG1 (s7x5 / 银两)
        :purpose (s7x6 / 兴建-01
            :ARG1 (s7x7 / 牌坊
                :mod (s7x8 / 贞孝节烈))
            :aspect performance))
    :ARG2 (s7x9 / 一种
        :mod (s7x10 / 其中
            :refer-number non-singular)
        :domain (s7x11 / 方法
            :quant "三"
            :purpose (s7x12 / 表扬-01
                :ARG0 (s7x13 / 朝廷)
                :ARG1 (s7x3 / 旌表
                    :mod (s7x14 / 贞节))
                :aspect performance)))
    :era (s7x / 清代))

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8x / 设立-01
        :ARG0 (s8x11 / 当局
            :era (s8x12 / 清代))
        :ARG1 (s8x9 / 节孝祠)
        :place (s8c2 / country
            :name (s8n / name
                :op1 "中国")
            :quant (s8x19 / 各)
            :unit (s8x20 / 地))
        :aspect performance)
    :ARG2 (s8c / consecutive
        :ARG1 (s8x13 / 有限-01
            :ARG0 (s8x18 / 数目
                :mod (s8x5 / 银两
                    :ARG1-of (s8x2 / 拨发-01
                        :purpose (s8x3 / 建-01
                            :ARG1 (s8x4 / 牌坊)
                            :aspect process)
                        :aspect performance)))
            :temporal (s8x6 / 最后)
            :aspect state)
        :ARG2 (s8x14 / 达到-01
            :ARG1 (s8x17 / 效果)
            :polarity -
            :mod (s8x8 / 彰显-01
                :ARG1 (s8a / and
                    :op1 (s8x15 / 守节)
                    :op2 (s8x16 / 守孝))
                :aspect performance)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9x / 实行-01
    :ARG0 (s9x2 / government
        :mod (s9x3 / 北洋))
    :ARG1 (s9x4 / 旌表
        :mod (s9x5 / 贞节))
    :mod (s9x6 / 仍)
    :temporal (s9x7 / 建立-01
        :ARG0 (s9c / country
            :name (s9n / name
                :op1 "中华民国"))
        :aspect performance
        :mod (s9x8 / 后))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10x17 / 遭到-01
        :ARG0 (s10x32 / 习惯
            :mod (s10x / 风俗)
            :mod (s10x2 / 要求-02
                :ARG1 (s10x4 / 女性)
                :ARG2 (s10x5 / 恪守-01
                    :ARG1 (s10x3 / 贞节)
                    :aspect state)
                :aspect performance))
        :ARG1 (s10x27 / 冲击-01
            :ARG1 s10x32
            :aspect performance)
        :cause (s10a3 / and
            :op1 (s10x22 / 解放-01
                :ARG1 (s10x26 / 女性)
                :ARG1-of (s10x23 / 引发-01
                    :ARG0 (s10x6 / 运动
                        :mod (s10x25 / 新文化))
                    :aspect performance)
                :aspect performance)
            :op2 (s10x19 / 倡议-01
                :ARG1 (s10a4 / and
                    :op1 (s10x20 / 平等-01
                        :ARG1 (s10x21 / 男女)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :temporal (s10x18 / 不久))

# ::snt 11
# sentence level graph:
(s11x / 废除-01
    :ARG1 (s11x4 / 旌表
        :mod (s11x5 / 贞节))
    :temporal (s11x2 / 执政-01
        :ARG0 (s11x3 / 国民政府)
        :aspect performance
        :mod (s11x6 / 后))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 考查-00
        :ARG0 (s12g / government-organization
            :name (s12n / name
                :op1 "中华"
                :op2 "人民"
                :op3 "共和国"
                :op4 "湖南省"
                :op5 "衡阳县"
                :op6 "文物局")))
    :op2 (s12x2 / 发现-01
        :ARG0 s12g
        :ARG1 (s12x3 / 牌坊
            :mod (s12x4 / 贞孝节烈)
            :quant (s12x5 / 一)
            :unit (s12x6 / 座)
            :mod (s12x7 / 最后)
            :mod (s12a2 / and
                :op1 (s12x8 / 现存-01
                    :place (s12x10 / 中国)
                    :aspect state)
                :op2 (s12x9 / 考证-01
                    :ARG1 (s12x11 / 时间)
                    :mod (s12x12 / 可)
                    :aspect process))))
    :year 2015)

# ::snt 13
# sentence level graph:
(s13a / and
    :ARG1 (s13x / 位于-01
        :ARG0 (s13x13 / 牌坊
            :quant (s13x14 / 这)
            :unit (s13x15 / 座))
        :ARG1 (s13x7 / 村
            :name (s13x16 / 柳树)
            :part-of (s13x17 / 镇
                :name (s13x18 / 台源)
                :part-of (s13c / county
                    :name (s13n2 / name
                        :op1 "县")
                    :quant (s13x19 / 该))))
        :aspect state)
    :ARG2 (s13x2 / 建-01
        :ARG0 (s13x3 / 村民
            :mod (s13x4 / 当地))
        :aspect performance
        :degree intensifier
        :affectee (s13i2 / individual-person
            :name (s13n3 / name
                :op1 "廖黄氏")
            :mod (s13x8 / 寡妇
                :mod (s13x9 / 守节)))
        :year 1921))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14x / 放上-01
        :ARG1 (s14x3 / 石匾)
        :aspect performance
        :place (s14x2 / 牌坊
            :direction (s14x6 / 上)))
    :op2 (s14x4 / 刻-01
        :ARG0 (s14i / individual-person
            :name (s14n / name
                :op1 "徐世昌")
            :ARG1-of (s14h / have-rel-role-91
                :ARG2 (s14x10 / 总统)
                :ARG3 (s14c / country
                    :name (s14n3 / name
                        :op1 "中华民国"))
                :unit (s14u / 任)
                :quant (s14x8 / 第二)
                :aspect state))
        :ARG1 (s14x5 / 四字
            :mod "节励松筠"
            :ARG1-of (s14x9 / 题写-01
                :ARG0 s14i
                :aspect performance))
        :aspect performance
        :place (s14x7 / 石匾)))

# ::snt 15
# sentence level graph:
(s15c / contrast-01
    :ARG1 (s15x / 同-01
        :ARG0 (s15x2 / 形式
            :mod (s15x3 / 建筑))
        :reason (s15x4 / 因应-01
            :ARG1 (s15x5 / 地区
                :quant (s15x6 / 各))
            :aspect state)
        :aspect state
        :polarity -
        :mod (s15x15 / 略有))
    :ARG2 (s15a / and-contrast
        :ARG1 (s15i2 / identity-91
            :ARG1 (s15x16 / 一般
                :mod-of s15x2)
            :ARG2 (s15x8 / 形式
                :mod (s15x9 / 牌楼))
            :aspect state)
        :ARG2 (s15i3 / identity-91
            :ARG1 (s15x17 / 少数
                :mod-of s15x2)
            :ARG2 (s15x12 / 形式
                :mod (s15x13 / 墓碑))
            :aspect state))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / and
    :ARG1 (s16i2 / identity-91
        :ARG1 (s16x11 / 字
            :mod (s16x12 / 大)
            :quant (s16x13 / 四)
            :ARG1-of (s16x8 / 常用-01
                :aspect habitual))
        :ARG2 (s16h / have-example-91
            :ARG1 s16x11
            :ARG2 (s16x16 / 钦旌节孝))
        :place (s16i4 / implicit-argument
            :part (s16x15 / 上面))
        :aspect state)
    :ARG2 (s16o / or
        :ARG1 (s16x6 / 记载-01
            :ARG1 (s16a2 / and
                :op1 (s16x18 / 事迹)
                :op2 (s16x19 / 资料
                    :topic (s16x9 / 节妇)))
            :aspect performance
            :place (s16i3 / implicit-argument
                :part (s16x7 / 其下)))
        :ARG2 (s16x / 附-01
            :ARG1 (s16x3 / 诗句
                :mod (s16x4 / 对联))
            :aspect performance
            :ARG0-of (s16x5 / 相关-01
                :aspect state)
            :place (s16i5 / implicit-argument
                :part (s16x2 / 两侧)))))

# ::snt 17
# sentence level graph:
(s17x / 兴建-01
    :ARG1 (s17x2 / 牌坊
        :mod (s17x3 / 贞孝节烈))
    :condition (s17x4 / 准许-01
        :ARG0 (s17g / government-organization
            :name (s17n / name
                :op1 "官方"))
        :ARG1-of (s17x6 / 得到-01
            :aspect performance
            :mod (s17x7 / 必须))
        :aspect performance)
    :mod (s17x8 / 才能)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 掌控-01
    :ARG0 (s18x2 / 官
        :mod (s18x3 / 地方))
    :ARG1 (s18x4 / 程序
        :mod (s18x5 / 建造))
    :aspect state
    :consecutive (s18c / consecutive
        :ARG1 (s18x6 / 报告-01
            :ARG0 s18x2
            :ARG2 (s18x7 / 督抚
                :mod (s18x8 / 直省)
                :ARG1-of (s18h / have-rel-role-91))
            :temporal (s18x9 / 查访-01
                :ARG0 s18x2
                :ARG1 s18x4
                :mod (s18x13 / 后)
                :aspect performance)
            :aspect performance)
        :ARG2 (s18x14 / 上报-01
            :ARG2 (s18g / government-organization
                :name (s18n / name
                    :op1 "礼部"))
            :purpose (s18x10 / 奏请-00
                :ARG1 (s18x15 / 旌表)
                :aspect performance)
            :aspect performance
            :mod (s18x11 / 在))))

# ::snt 19
# sentence level graph:
(s19x / 允许-01
    :ARG0 (s19x2 / 政府)
    :ARG1 (s19a / and
        :ARG1 (s19a2 / and
            :ARG1 (s19x3 / 建坊-00
                :ARG0 (s19a3 / and
                    :op1 (s19x13 / 人
                        :ARG1-of (s19x16 / 褒扬-01
                            :source (s19x17 / 旌表
                                :mod (s19x18 / 贞节))
                            :aspect performance))
                    :op2 (s19x14 / 家属
                        :ARG4-of (s19h2 / have-rel-role-91
                            :ARG1 s19x13
                            :aspect state))
                    :op3 (s19x15 / 同乡
                        :ARG4-of (s19h3 / have-rel-role-91
                            :ARG1 s19x13)))
                :ARG2 (s19x4 / 立-01)
                :affectee s19x13
                :aspect performance))
        :ARG2 (s19x7 / 撰-00
            :ARG0 (s19x9 / 官员
                :mod (s19x10 / 地方)
                :ARG1-of (s19h / have-rel-role-91
                    :aspect state))
            :ARG2 (s19x19 / 碑文)
            :manner (s19x8 / 亲)
            :mod (s19x20 / 亦)
            :aspect performance))
    :temporal (s19g / government-organization
        :name (s19n / name
            :op1 "北洋"
            :op2 "政府"
            :op3 "时期"))
    :aspect state)

# ::snt 20
# sentence level graph:
(s20h / have-example-91
    :ARG1 (s20i2 / implicit-predicate)
    :ARG2 (s20x / 撰写-01
        :ARG0 (s20i4 / individual-person
            :name (s20n4 / name
                :op1 "黄绶")
            :ARG1-of (s20h2 / have-rel-role-91
                :ARG2 (s20o / organization
                    :name (s20n3 / name
                        :op1 "四川"
                        :op2 "高等"
                        :op3 "检察厅"))
                :ARG3 (s20x6 / 检察长)
                :aspect state))
        :ARG1 (s20x5 / 碑文)
        :affectee (s20i3 / individual-person
            :name (s20n2 / name
                :op1 "牛萧福贞"
                :ARG0-of (s20x3 / 惨死-01))
            :mod (s20x4 / 寡妇)
            :place (s20c / city
                :name (s20n5 / name
                    :op1 "成都")))
        :aspect performance)
    :aspect state
    :era (s20x7 / 民国
        :year (s20x8 / 十三)
        :month (s20x9 / 十一)))

# ::snt 21
# sentence level graph:
(s21a / and
    :ARG1 (s21e / exist-91
        :ARG0 (s21x24 / 地区
            :direction (s21x25 / 内)
            :mod (s21x26 / 台金))
        :ARG1 (s21x19 / 牌坊
            :mod (s21x20 / 至少)
            :mod (s21x21 / 节烈)
            :mod (s21x22 / 贞孝)
            :unit (s21x23 / 座)
            :quant 10)
        :aspect state)
    :ARG2 (s21x / 列为-01
        :ARG1 (s21x2 / 牌坊
            :name (s21n / name
                :op1 "邱良功"
                :op2 "母"
                :op3 "节孝坊")
            :ARG0-of (s21x5 / 位于-01
                :ARG1 (s21c / county
                    :name (s21n2 / name
                        :op1 "金门"))
                :aspect state))
        :ARG2 (s21x3 / 古迹
            :mod (s21x4 / 国定))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22h / have-example-91
    :ARG1 (s22i2 / implicit-predicate)
    :ARG2 (s22x / 包括-01
        :ARG0 (s22x5 / 牌坊
            :mod (s22x6 / 其他)
            :mod (s22x7 / 有名)
            :mod (s22x8 / 节烈)
            :mod (s22x9 / 贞孝))
        :ARG1 (s22a / and
            :op1 (s22x4 / 贞孝坊
                :mod (s22i3 / individual-person
                    :name (s22n5 / name
                        :op1 "林氏"))
                :place (s22d / district
                    :name (s22n4 / name
                        :op1 "大甲区")
                    :part-of (s22c2 / city
                        :name (s22n3 / name
                            :op1 "台中市"))))
            :op2 (s22x2 / 节孝坊
                :mod (s22i4 / individual-person
                    :name (s22n6 / name
                        :op1 "黄氏"))
                :place (s22p / park
                    :name (s22n2 / name
                        :op1 "二二八和平纪念公园")
                    :direction (s22x3 / 内)
                    :part-of (s22c / city
                        :name (s22n / name
                            :op1 "台北市")))))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and-contrast
    :op1 (s23x / 有-03
        :ARG1 (s23p2 / place
            :name (s23n / name
                :op1 (s23p / province
                    :name (s23n4 / name
                        :op1 "福建省"))
                :op2 (s23c / city
                    :name (s23n5 / name
                        :op1 "厦门市"))))
        :ARG2 (s23x2 / 牌坊
            :mod (s23x3 / 贞孝)
            :mod (s23x4 / 节烈)
            :quant 11
            :unit (s23x5 / 座)
            :mod (s23x6 / 总共))
        :temporal (s23x7 / 现在)
        :mod (s23x8 / 还)
        :aspect state)
    :op2 (s23x9 / 有-03
        :ARG1 (s23p3 / province
            :name (s23n6 / name
                :op1 "湖南省"))
        :ARG2 (s23x10 / 牌坊
            :quant 1
            :unit (s23x11 / 座)
            :mod (s23x12 / 至少))
        :aspect state)
    :source (s23x13 / 报道
        :source (s23n2 / newspaper
            :name (s23n7 / name
                :op1 "厦门"
                :op2 "晚报")))
    :year 2013)

# ::snt 24
# sentence level graph:
(s24x / 认为-01
    :ARG0 (s24x2 / 社会
        :mod (s24x3 / 现代))
    :ARG1 (s24a / and
        :ARG1 (s24a2 / and
            :ARG1 (s24x5 / 束缚-01
                :ARG0 (s24x15 / 牌坊
                    :mod (s24x16 / 贞节))
                :ARG1 (s24x13 / 自由
                    :possessor-of (s24x14 / 女子))
                :aspect performance))
        :ARG2 (s24i2 / identity-91
            :ARG1 s24x15
            :ARG2 (s24x10 / 糟粕
                :mod (s24x11 / 社会
                    :era (s24x12 / 封建)))
            :aspect state))
    :mod (s24x17 / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25x / 认为-01
    :ARG0 (s25x2 / 学者
        :mod (s25x3 / 现代))
    :ARG1 (s25a / and-contrast
        :ARG1 (s25i2 / identity-91
            :ARG1 s25x20
            :ARG2 (s25x10 / 工具
                :instrument-of (s25x17 / 炫耀-01
                    :ARG0 (s25x21 / 人家
                        :mod (s25x22 / 大户)
                        :mod (s25x23 / 富有))
                    :ARG1 (s25x24 / 地位
                        :mod (s25x16 / 显赫))
                    :aspect performance))
            :mod (s25x19 / 其实))
        :ARG2 (s25x9 / 关怀-01
            :ARG1 (s25x6 / 妇女
                :mod (s25x7 / 守节))
            :mod (s25x18 / 并未)
            :mod (s25x8 / 真正)
            :ARG1-of (s25x11 / 进行-01)
            :aspect process
            :polarity -)
        :topic (s25x20 / 贞节牌坊))
    :mod (s25x4 / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1i2)
        (document-creation-time :overlap s2i2)
        (document-creation-time :before s3x)
        (document-creation-time :before s3i)
        (past-reference :depends-on s3x11)
        (document-creation-time :overlap s4q)
        (document-creation-time :overlap s4x2)
        (document-creation-time :before s4b)
        (document-creation-time :overlap s5x)
        (document-creation-time :overlap s5x6)
        (document-creation-time :before s5x11)
        (document-creation-time :before s6x)
        (document-creation-time :overlap s7i2)
        (document-creation-time :before s7x2)
        (s7x2 :after s7x6)
        (document-creation-time :before s7x6)
        (document-creation-time :before s7x3)
        (document-creation-time :before s7x12)
        (document-creation-time :before s8x2)
        (s8x2 :after s8x13)
        (s8x2 :after s8x3)
        (s8x2 :after s8x14)
        (s8x14 :depends-on s8x8)
        (s8x13 :after s8x)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x4)
        (s9x7 :after s9x)
        (document-creation-time :before s10x27)
        (document-creation-time :before s10x22)
        (document-creation-time :before s10x23)
        (document-creation-time :before s10x19)
        (document-creation-time :before s10x20)
        (s10x22 :after s10x23)
        (s10x19 :after s10x20)
        (s10x22 :overlap s10x19)
        (s10x2 :depends-on s10x5)
        (s11x :after s10b)
        (document-creation-time :before s11x)
        (document-creation-time :before s11x2)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x2)
        (document-creation-time :overlap s13x)
        (document-creation-time :before s13x2)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x4)
        (document-creation-time :before s14x9)
        (s14x9 :before s14x4)
        (s14x4 :before s14x)
        (document-creation-time :overlap s15x)
        (document-creation-time :overlap s15i2)
        (document-creation-time :overlap s15i3)
        (past-reference :depends-on s15x4)
        (document-creation-time :before s16x8)
        (document-creation-time :overlap s16x6)
        (document-creation-time :overlap s16x)
        (document-creation-time :overlap s16x5)
        (document-creation-time :before s17x)
        (s17x :before s17x6)
        (document-creation-time :before s17x6)
        (document-creation-time :depends-on s17x4)
        (past-reference :depends-on s19h3)
        (s19x :after s19x4)
        (s19x3 :overlap s19x16)
        (s19a2 :overlap s19x7)
        (document-creation-time :before s19x)
        (document-creation-time :before s19x3)
        (document-creation-time :before s19x16)
        (document-creation-time :before s19x7)
        (document-creation-time :before s20x)
        (document-creation-time :before s20x3)
        (s20x :before s20x3)
        (past-reference :depends-on s20h)
        (document-creation-time :overlap s21x)
        (document-creation-time :overlap s21x5)
        (document-creation-time :overlap s22x)
        (document-creation-time :overlap s23x)
        (document-creation-time :overlap s23x9)
        (document-creation-time :overlap s24x)
        (document-creation-time :overlap s24x5)
        (document-creation-time :overlap s24i2)
        (document-creation-time :overlap s25x)
        (document-creation-time :overlap s25i2)
        (document-creation-time :before s25i2)
        (document-creation-time :before s25x9))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1i)
        (root :modal author)
        (author :full-affirmative s2i2)
        (author :full-affirmative s2x2)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x11)
        (root :modal author)
        (author :full-affirmative s4q)
        (author :full-affirmative s4x2)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (root :modal author)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x13)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x14)
        (root :modal author)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s10x27)
        (author :full-affirmative s10x23)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x20)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x7)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x2)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x2)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14h)
        (author :full-affirmative s14x9)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x4)
        (root :modal author)
        (author :partial-affirmative s15x)
        (author :full-affirmative s15i2)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15i3)
        (author :full-affirmative s15c)
        (author :full-affirmative s15i3)
        (root :modal author)
        (author :full-affirmative s16x8)
        (author :full-affirmative s16i2)
        (author :neutral-affirmative s16x6)
        (author :neutral-affirmative s16x)
        (author :full-affirmative s16x5)
        (root :modal author)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x9)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x10)
        (author :full-affirmative s18x14)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19h2)
        (author :full-affirmative s19h3)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20h2)
        (author :full-affirmative s20x)
        (author :full-affirmative s20h)
        (author :full-affirmative s20h)
        (root :modal author)
        (author :full-affirmative s21x)
        (root :modal author)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x17)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x))
    :coref ((s1x2 :subset-of s1i2)
        (s1x :same-entity s2x)
        (s1x :same-entity s3x8)
        (s1x :same-entity s4a)
        (s2x6 :same-entity s5x2)
        (s1x :same-entity s5x8)
        (s1x :same-entity s6x2)
        (s1x :same-entity s7x7)
        (s2x6 :same-entity s9x4)
        (s1x :subset-of s12x4)
        (s12x4 :same-entity s13x13)
        (s13x7 :same-entity s13x4)
        (s13x13 :same-entity s14x2)
        (s15x2 :subset-of s15x8)
        (s14x2 :same-entity s16i4)
        (s14x2 :same-entity s16i3)
        (s14x2 :same-entity s16i5)
        (s1x :same-entity s17x2)
        (s19x7 :same-event s20i2)
        (s1x :same-entity s21x19)
        (s21x19 :same-entity s22i2)
        (s22x5 :subset-of s22x4)
        (s22x5 :subset-of s22x2)
        (s1x :subset-of s23x2)
        (s1x :subset-of s23x10)
        (s1x :same-entity s24x15)))

### Differences between run 1 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :mod 古代; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 社会 :place country; country; country :name name; name; name :op1 "中国"
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 社会 :mod 中国; 中国; 衍生-01 :ARG1 牌坊; 衍生-01 :aspect performance; identity-91 :reason 制度; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; country; country :name name; name; name :op1 "中国"; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (8 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 女性; 行为 :mod 守节-00; 守节-00; 行为 :mod 守孝-00; 守孝-00 ... (11 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹 ... (8 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 区分-02 :ARG2 牌坊; 牌坊 :example and; 节烈; 区分-02 :mod 亦; 区分-02 :aspect process; have-reason-91 :ARG2 have-mod-91; have-mod-91 ... (9 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (7 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :topic 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; None :ARG1 记载-01; None; None :ARG2 早; None :ARG3 最 ... (15 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; country; country :name name; name; name :op1 "中国"
  you have, the gold does not: 兴建-01 :temporal 代; 代 :mod 明清; 代 :quant 2; 兴建-01 :place 地; 地; 地 :mod 中国; 中国; 地 :mod 各; 各
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 政府; 政府; 政府 :mod 当局; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种 ... (4 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 设立-01 :ARG0 当局; 当局 :era 清代; 设立-01 :place country; country; country :name name; name; name :op1 "中国"; country :quant 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01 ... (26 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 设立-01 :place 地; 地 :mod 中国; 中国; 地 :mod 各; have-reason-91 :ARG2 达-01; 达-01; 达-01 :polarity -; 达-01 :ARG0 当局; 当局 :mod 清代; 达-01 :ARG1 效果; 效果 :mod 守节-00; 守节-00 ... (11 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :aspect performance; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 引发-01 :aspect performance ... (11 more)
  you have, the gold does not: 要求-01 :ARG1 习惯; 要求-01; 要求-01 :ARG1 女性; 要求-01 :ARG2 恪守-01; 恪守-01 :ARG0 女性; 冲击-01 :cause 引发-01; 引发-01 :ARG1 and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 倡议; 倡议; 倡议 :mod 男女; 倡议 :mod 平等 ... (2 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (13 more)
  you have, the gold does not: 发现-01 :ARG0 文物局; 文物局; 文物局 :mod 衡阳县; 衡阳县; 文物局 :mod 湖南省; 湖南省; 文物局 :mod country; country; country :name name; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :quant 1 ... (14 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 牌坊 :unit 座; 座; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; 建-01 :affectee individual-person ... (7 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 identity-91; identity-91; identity-91 :ARG1 牌坊; identity-91 :ARG2 建-01; 建-01 :ARG1 牌坊; 建-01 :affectee person; person ... (8 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任 ... (11 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 上; 上 :op1 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :mod 节励; 节励; 字 :mod 松筠; 松筠; 题写-01 :ARG1 字 ... (17 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (7 more)
  you have, the gold does not: and; and :op1 不同-01; 不同-01; 不同-01 :ARG1 形式; 不同-01 :reason 因应-00; 因应-00; 因应-00 :ARG1 地区; 地区 :mod 各; 不同-01 :mod 略; 略; 不同-01 :aspect state; and :op2 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般 ... (3 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (20 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :place 上面; 用-01 :ARG1 字; 用-01; 用-01 :frequency 常; 常; 用-01 :aspect habitual; identity-91 :ARG2 字; 字; 字 :example and; and :op1 钦; 钦; and :op2 旌 ... (22 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: 必须-01; 必须-01 :ARG1 have-condition-91; have-condition-91; have-condition-91 :ARG1 兴建-01; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 兴建-01 ... (2 more)
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; name ... (5 more)
  you have, the gold does not: and; and :op1 掌控-01; 掌控-01 :aspect performance; and :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; and :op3 上报-01; 上报-01 :ARG2 部; 部; 部 :mod 礼; 礼; 上报-01 :ARG1 奏请-00
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; and :op3 同乡; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (23 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 北洋; 允许-01 :ARG1 旌表; 允许-01 :ARG2 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 and; and :op1 坊; 坊; and :op2 碑; 碑; 建-01 :affectee and; 允许-01 :temporal 时期 ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op1 "四川"; name :op2 "高等"; name :op3 "检察厅"; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state ... (15 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 检察厅; 检察厅; 检察厅 :mod 四川; 四川; 检察厅 :mod 高等; 高等; have-org-role-91 :ARG3 检察长; 撰写-01 :affectee person; person; person :name name; person :mod 寡妇; 死-01 :ARG1 person ... (9 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊" ... (1 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant at-least; at-least; at-least :op1 10; and :op2 列为-01; 列为-01 :ARG1 坊; 坊; 坊 :mod 节孝; 节孝; 坊 :possessor person; person; person :name name ... (6 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏"; 贞孝坊 :place district; district; district :name name; city :part district ... (12 more)
  you have, the gold does not: and :op1 坊; 坊; 坊 :mod 贞孝; 贞孝; 坊 :mod 林氏; 林氏; 坊 :place city-district; city-district; city-district :name name; city :part city-district; and :op2 坊; 坊; 坊 :mod 节孝; 节孝 ... (7 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (11 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :reason 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013 ... (12 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍
  you have, the gold does not: 社会 :mod 普遍; and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; identity-91 :ARG1 束缚-01; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; 关怀-01 :polarity -; and-contrast :topic 贞节牌坊; 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; identity-91 :aspect state; and :op2 进行-04; 进行-04; 进行-04 :polarity -; 进行-04 :ARG0 人家 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative 表扬-01(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)) ... (126 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap have-reason-91(s3)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative have-reason-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap have-reason-91(s4)); (document-creation-time :overlap 区分-02(s4)); (document-creation-time :overlap have-mod-91(s4)); (author :full-affirmative have-reason-91(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative have-mod-91(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (document-creation-time :before but-91(s5)); (author :full-affirmative but-91(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (but-91(s5) :same-event 得到-01(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before have-reason-91(s8)); (document-creation-time :before 达-01(s8)); (document-creation-time :before 设立-01(s8)); (author :full-affirmative have-reason-91(s8)) ... (58 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; and :op2 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 产物 :mod 古代; 产物 :mod country
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会; 社会 :mod 封建; 封建; 社会 :place country
  you have, the gold does not: identity-91 :aspect state; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect performance; 衍生-01 :cause 制度; 制度 :mod 贞节; 制度 :mod country
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 妇女; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节 ... (2 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :aspect state; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; 贞孝; 行为 :mod 守节; 行为 :mod 守孝; 行为 :mod 女性; have-reason-91 :ARG2 看重-01; 看重-01 :degree intensifier; 社会 :mod country; 看重-01 :temporal 时代
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00 ... (15 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :aspect process; 区分-02 :mod 亦; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊 ... (11 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 最 :degree 早; 追溯-02 :ARG2 明代 ... (4 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; have-degree-91 :ARG1 记载; have-degree-91; have-degree-91 :ARG2 早; have-degree-91 :ARG3 最; 追溯-02 :ARG1 明代; and :op2 得到-01 ... (10 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal 代; 代 :mod 明清; 代 :quant 2; 兴建-01 :place 地方; 地方; 地方 :mod 各; 各; country :part 地方
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (12 more)
  you have, the gold does not: identity-91 :aspect state; 拨发-01 :aspect performance; 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 兴建-01 :aspect process; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; identity-91 :ARG2 种; 种; 种 :quant 1 ... (4 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :place country; country :quant 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 银两 ... (24 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 设立-01 :temporal 最后; 当局 :mod 清代; 设立-01 :place 地方; 地方; 地方 :mod 各; country :part 地方; have-reason-91 :ARG2 达-01; 达-01; 达-01 :aspect performance; 达-01 :polarity -; 达-01 :ARG0 数目; 数目 :mod 有限 ... (2 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :aspect performance; 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 冲击-01 :ARG1 习惯; 遭到-01 :cause and; and :op1 解放-01; 解放-01 ... (14 more)
  you have, the gold does not: but-91 :ARG1 冲击-01; 冲击-01 :ARG1 风俗; 风俗 :mod 习惯; 要求-01 :ARG1 风俗; 要求-01; 要求-01 :aspect state; 要求-01 :ARG1 女性; 要求-01 :ARG2 恪守-01; 恪守-01 :ARG0 女性; 冲击-01 :temporal 不久; 冲击-01 :cause 引发-01; 引发-01 :ARG1 and; and :op1 解放; 解放 ... (4 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "中华"; name :op2 "人民"; name :op3 "共和国"; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01 ... (20 more)
  you have, the gold does not: 发现-01 :aspect performance; 发现-01 :ARG0 文物局; 文物局; 文物局 :mod 衡阳县; 衡阳县; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :quant 1; 发现-01 :temporal date-entity; date-entity; date-entity :year 2015
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县" ... (11 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 牌坊 :quant 1; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; name :op3 "柳树"; name :op4 "村"; and :op2 identity-91; identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊 ... (9 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任 ... (9 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :aspect performance; 放-01 :ARG1 石匾; 放-01 :place 牌坊; 刻-01 :aspect state; 刻-01 :ARG1 字; 字; 字 :quant 4; 题写-01 :ARG1 字; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统 ... (11 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 形式; and :op2 identity-91; but-91 :ARG2 不同-01; 不同-01; 不同-01 :aspect state; 不同-01 :ARG1 形式; 不同-01 :cause 地区; 地区 :mod 各
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :mod 大; 大; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument ... (24 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :frequency 常; 常; identity-91 :ARG2 thing; thing; thing :name name; name; name :op1 "钦"; name :op2 "旌"; name :op3 "节"; name :op4 "孝"; and :op2 or; or :op1 记载-01 ... (10 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 得到-01 :aspect performance; 得到-01 :mod 必须; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能 ... (1 more)
  you have, the gold does not: 必须-01; 必须-01 :aspect state; 必须-01 :ARG1 得到-01; 得到-01 :aspect process; 得到-01 :ARG0 牌坊; 得到-01 :ARG1 准许; 准许; 准许 :mod 官方; 官方; 得到-01 :purpose 兴建-01; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; name ... (4 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect performance; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG2 礼部; 礼部; consecutive :op4 奏请-00
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (23 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :aspect performance; 政府 :mod 北洋; 北洋; 允许-01 :ARG2 建-01; 建-01; 建-01 :aspect performance; 建-01 :ARG0 同乡; 建-01 :ARG1 and; and :op1 坊; 坊; and :op2 碑; 碑; and :op2 撰写-01 ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 撰写-01 :affectee individual-person; individual-person; individual-person :name name ... (15 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; 撰写-01 :affectee person; person; person :mod 寡妇; person :name name; 撰写-01 :temporal date-entity; date-entity; date-entity :year 1924; date-entity :month 11
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 牌坊 :unit 座; 座; 牌坊 :quant 10; and :ARG2 列为-01; 位于-01 :ARG0 牌坊; 位于-01; 位于-01 :ARG1 county; 位于-01 :aspect state
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant 至少; 至少 :op1 10; and :op2 列为-01; 牌坊 :place county; name :op2 "县"; 列为-01 :mod 更; 更
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; name :op1 "大甲区"; city :part district ... (15 more)
  you have, the gold does not: and :op1 牌坊; 牌坊; 牌坊 :name name; name :op2 "贞孝坊"; 牌坊 :place city; and :op2 牌坊; 牌坊; 牌坊 :name name; name :op2 "节孝坊"; 牌坊 :place park; name :op1 "二二八"; name :op2 "和平"; name :op3 "纪念"; name :op4 "公园"
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :mod 总共; 总共; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state ... (12 more)
  you have, the gold does not: 报道-01; 报道-01 :aspect performance; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :aspect state; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; and :op2 exist-91 ... (9 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 束缚-01 :aspect state; 自由 :possessor 女子; and :op2 identity-91; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 人家 :mod 富有; identity-91 :mod 其实; 其实; and-contrast :ARG2 关怀-01; 关怀-01; 关怀-01 :ARG1 妇女; 关怀-01 :mod 并未; 并未; 关怀-01 :mod 真正 ... (6 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :aspect state; exist-91 :ARG2 学者; and :op2 认为-01; 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)) ... (123 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (country(s3) :same-entity country(s6)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (author :full-negative 达-01(s8)); (country(s6) :same-entity country(s8)); (author :full-affirmative 要求-01(s10)); (document-creation-time :before date-entity(s12)); (date-entity(s12) :overlap 发现-01(s12)); (牌坊(s7) :same-entity 牌坊(s12)); (author :full-affirmative identity-91(s13)); (牌坊(s12) :same-entity 牌坊(s13)); (author :full-affirmative 放-01(s14)); (author :full-affirmative 不同-01(s15)); (author :full-affirmative 附-01(s16)); (author :full-affirmative 必须-01(s17)); (牌坊(s14) :same-entity 牌坊(s17)); (author :full-affirmative 建-01(s19)) ... (16 more)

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
