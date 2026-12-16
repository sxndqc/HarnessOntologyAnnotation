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

- Output form, the most costly errors:
  - Write exactly ONE rooted graph per sentence. If a sentence has several clauses or sentences, put them under one root (`and`, `but-91`, `have-reason-91` and so on).
  - Recent runs broke this rule. They wrote two top-level graphs for one sentence. One run also wrote the same sentence twice with a line "Note for reviewer…" in between. Each time the sentence was lost. Never write prose, comments or a second `# ::snt` block for the same sentence.
  - A sentence made of two full sentences split by 。 gets an `and` root, with `:snt1`/`:snt2` or `:op1`/`:op2`. Never use `multi-sentence`.
  - An unbalanced parenthesis makes the sentence fail and can break the rest of the document.
- Every concept node needs its own variable, leaves included. Only numbers, `-`, `+` and quoted strings may stand bare.
  - Right: `:mod (s1x2 / 中学)`, `:unit (s1u / 位)`, `:op1 (s7d / date-entity :year 1980)`, `:time (s3t / h19m30)`.
  - Wrong: `:mod 中学`, `:quant 一些`, `:time 10h00m`, or `(rate-entity-91 ...)` written with no variable.
- Concepts never contain spaces.
  - Write a coordination as `(a / and :op1 … :op2 …)`.
  - Write a multi-word name as a named entity with one `:opN` per token.
  - Write numbers in digits: 925 万 → `:quant 9250000`, 380 万元 → `3800000`.
- Use only roles that exist in the spec, plus `:end-state`, which the gold uses for the result of 转型为/改组为 X.
  - Never use `:location` (write `:place`), `:poss` (write `:possessor`) or `:time` outside a date-entity.
  - Never invent roles.
- Never put `:modal-strength` inside the sentence graphs. Modality goes only in the document-level `:modal` list.
- Participants:
  - Do not invent unexpressed participants: 重考 DSE → `重考-01 :ARG1 DSE`, with no ARG0.
  - But when clauses joined by ，/并/以 share one overt subject, the gold re-enters that subject as ARG0 of each clause verb. Examples: 城市电视是…，以普通话广播 → `广播-01 :ARG0 company`. The same holds for 新时代计划将X售予Y，以集中发展Z (`售-01 :ARG0`, `发展-05 :ARG0`), for 罗渣士计划…并加入… (`加入-02 :ARG0`), and for 世界电视…服务… (`服务-01 :ARG0`).
- Every overt pronoun gets its own node: 他, 其, 它 → `(x / 他 :refer-person 3rd :refer-number singular)`. Link it to the named entity by `:coref`.
  - 之/它 referring to a thing is `(t / thing :refer-person 3rd :refer-number singular)`.
  - 该台 / 此事 → `(t / 台 :mod (g / 该))`, `事 :mod (c / 此)`.
  - A single token stays one concept: 该国, 军政府, 定义户, 各地, 节孝祠, 贞孝坊.
- Clock times:
  - Never write a colon.
  - Write the gold's format, `h` + hour + `m` + minutes, on the 24-hour clock from context: 每晚 7:30 → `(t / h19m30)`, 当晚 11:30 → `h23m30`, 10:00 → `h10m00`, 01:30 → `h01m30`.
  - "每晚 7:30 播放" → `:frequency (r / rate-entity-91 :ARG2 (d / date-entity :time (t / h19m30)))`.
  - Weekdays and day periods are Chinese concepts with variables: `:weekday (w / 星期六)`, `:dayperiod (p / 下午)`.
  - "介乎 X 和 Y" → `介乎-01 :ARG0 thing :ARG1 (r / range :op1 (date-entity …) :op2 (date-entity …))`.
- Negation needs both `:polarity -` on the negated event AND `(author :full-negative e)` at document level.
  - Examples: 不设, 无需上班 (no 需要 node).
  - 未能启播 → only `启-01 :polarity -`.
- Tokens: follow the segmentation exactly. Every token must appear as a concept, and separate tokens are never glued.
  - Separate tokens become modifiers: `极端 情况` → `情况 :mod 极端`; `暴雨 警告 信号` → `信号 :mod 警告 :mod 暴雨`.
  - `韩语 节目 时段` → `时段 :mod (x / 节目) :medium language`. Do not drop 节目.
  - `少数 族裔 社群` → `社群 :part (z / 族裔 :mod (s / 少数))`, not one concept 少数族裔.
  - `小 部分 X 的节目` → `节目 :quant (b / 部分 :mod (x / 小))`.
  - `各地` is one token: `(g / 各地 :part country)`. Do not split it into 地 + 各.
  - `明清 二代` → `(m / 明清 :quant 2 :unit (d / 代))`. `牌坊的一种` → `牌坊 :quant 1 :unit (z / 种)`.
  - The gold usually writes 贞孝 节烈 牌坊 with the single concept `牌坊 :mod (x / 贞孝节烈)`. Split it into two `:mod`s only in the first mention of a document.
  - `五百 年 一 遇` → `遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual`.
- Keep a verb token whole as the predicate. Do not swap in a shorter verb or a synonym:
  - 称为-01; 写道-01; 逃往-01; 购自-01 (ARG2 source); 自制-01; 定下-01; 放上-01; 迁至-01; 批准-01; 处于-01 (ARG0 theme, ARG1 state).
  - 改为-01: ARG1 thing changed, ARG2 changed to, `:source` the old state.
  - 无意-01: ARG0, and ARG1 the event not intended.
  - 告吹, 回放 → `-00`.
  - 来自-01: ARG0 the entity, ARG1 the source. 收入来自定义户收费 → `来自-01 :ARG0 收入 :ARG1 (收费-01 :ARG3 定义户)`.
  - 斥资 X 收购 Y → `斥资-01 :ARG1 (收购-01 :ARG1 Y) :ARG2 (monetary-quantity …)`.
  - 包括 → `包括-01` (ARG0 the whole, ARG1 the members). Do not use include-91 or `:example` for the word 包括.
  - 要求 (a custom requires women to …) → `要求-02` (ARG1 the person asked, ARG2 the predicate).
  - 区分为 → `区分-01` (ARG0 the thing divided, ARG1 the categories).
  - 继续 V → `继续-01 :ARG1 (V …)`, never dropped. 继续限于卑诗省以内广播 → `继续-01 :ARG1 (限于-02 :ARG0 company :ARG1 (以内 :op1 province) :ARG2 (广播-01 :aspect habitual))`.
  - Use the PropBank sense when one exists. Write `-00` only after the lookup finds nothing.
- Light verbs: 进行 + event noun → drop 进行 and use the noun's predicate. 进行改组 → `改组-01`; 再度进行改革 → `改革-01 :ARG1 company :mod (再度)`.
- Compounds missing from PropBank: look them up first. Split them only where it is natural:
  - 启播 → `启-01 :ARG1 (播-01 :aspect habitual)`
  - 批予 → `批-01 :ARG0 当局 :ARG1 (予-01 :ARG0 当局 :ARG1 牌照 :ARG2 recipient)`, done wrong in both runs
  - 售予 → `售-01 :ARG2 buyer`
- 于X设有分部 (a location given) → `设-01 :ARG1 分部 :ARG3 X`. 该台设有两条频道 (possession) → `设有-01`. 总部设于X → `设-01 :ARG1 总部 :ARG3 X`.
- Predicate adjectives with a PropBank frame are the event itself: 普遍-01, 痛苦-01, 强大-01, 严重-01. 收费 modifying a station → `电视台 :mod (x / 收费-01 :aspect state)`.
- Degree words are concept nodes under `:degree`: 十分, 极为, 更, 非常 → `:degree (x / 非常)`. 很 is `:mod`.
- Superlatives: 最大股东 → `股东 :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最))`. Never write the concepts 最高 or 最大.
- Quantity words stay Chinese: 超过 55,000 → `:quant (x / 55000 :mod (超过))`. Fractions stay as words (三分之一).
- Names get one `:opN` per token: `加拿大 中文 电视 有限 公司` gives five ops; `中国 大陆` gives two ops, "中国" "大陆".
  - A name includes its trailing generic tokens when they are part of it: 温哥华 市, 黄大仙 站.
  - A country written before an organization is `:place`: 中国 中央 电视台 → `company "中央" "电视台" :place country 中国`.
  - Titles in 《》 in a list of programs: the gold puts the brackets in as ops, e.g. `name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》"`.
  - An abbreviation in brackets is a separate entity: 加拿大视讯委员会（CRTC）→ `government-organization :name "加拿大" "视讯" "委员会" :ARG1-of (i / identity-91 :ARG2 (o / organization :name (n / name :op1 "CRTC")))`. Never add the abbreviation as an extra op.
  - (简称「中文电视」) → `:ARG1-of (j / 简称-01 :ARG2 (n / name …))`.
- Place and language names stay named entities even as modifiers:
  - 香港移民 → `移民 :mod (city :name "香港")`
  - 加东版 → `版 :mod (country-region :name "加东")`
  - 中文电视 / 中文收费电视牌照 → `电视 :medium (language :name "中文")`. Never write `:mod 中文`.
  - Languages always take `:medium`: 以普通话广播, 韩语节目.
- Named people are `individual-person` (the gold's type in both documents), not `person`.
- Other named-entity types:
  - `company`: broadcasters and business groups
  - `government-organization`: CRTC, 礼部, 文物局
  - plain 政府 and 当局 are not named entities, and 北洋 政府 → `government :mod 北洋`
  - `organization`: 天文台, and the abbreviation node above
  - `military`; `war`; `newspaper` (厦门 晚报); `university`; `festival`; `natural-disaster`
  - `city`; `country`; `country-region`: 台湾, 加东, 加西, 中国 大陆
  - `local-region`; `building`: malls, 时代坊 商场; `park`; `broadcast-program` or `show`: programs
- Means and media:
  - 以同一讯号播放 → `:medium 讯号`; 在…系统播放 → `:medium 系统`.
  - 以有线、宽带和卫星电视接收 → `:medium (o / or …)`.
  - 以卫星技术引入 → `:instrument`.
  - 以标清播放 → `:manner (标清)`.
- Office holders and relations:
  - Office holders → `person :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (title))`.
  - Kinship → `have-rel-role-91 :ARG2 other :ARG3 (父)`.
  - Always write -91, never -92. A run wrote -92 again.
- Relations:
  - Location is `:place`; administrative nesting is `:part-of`.
  - 在暴雨中 → `:temporal`. 工作日 / 周末 → `:temporal`.
  - 原属X的牌照 → `牌照 :ARG0-of (属-02 :ARG1 X :mod (原))`.
  - "X 等 Y" → `Y :ARG2-of (include-91 :ARG1 (and :op1 … :opN (等)))`.
  - A shared possessor over a list is distributed into two nodes under `and`.
  - Copula "X 是/为 Y" → `identity-91` (ARG1 X, ARG2 Y). Never write `是-01` or `为-01`.
  - "两条频道，分别是 A 和 B" → `频道 :ARG1-of (identity-91 :ARG2 (and A B))`. A parenthetical alias （1 台）→ `:ARG1-of (identity-91 :ARG2 …)`.
  - A thetic 有 → `exist-91` (ARG1 location, ARG2 theme). 拥有 → `have-91`.
  - 成功完成 → `:manner (成功)`. 相继 / 普遍 / 轮流 / 大肆 / 集中 → `:manner`.
- Temporal words stay as concepts with `:op1`:
  - 截至 2024年2月 → `:temporal (截至 :op1 (date-entity …))`.
  - 改组后 → `(后 :op1 (改组-01))`. 启播初期 → `(初期 :op1 (启-01 …))`.
  - 同年秋季 → `(date-entity :year 2001 :season (秋季))`.
  - 每天 → `:frequency (每天)`. 每天播放两次 → `rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天))`.
- Chinese discourse connectives:
  - 但 / 虽然…但 → `but-91` (ARG1 the first clause, ARG2 the 但 clause). 但 alone at the start → `but-91 :ARG2` only.
  - 而/则 contrasting two parallel facts: the gold has used `and-contrast`. Otherwise use `and`.
  - When a speech verb governs both clauses, it is the outer node.
  - 尽管 → `have-concession-91`.
  - 因为/由于 X 所以 Y → `have-cause-91` (ARG1 Y, ARG2 X).
  - 因此 / 有见于 / 见 X → `have-reason-91` as the ROOT of the sentence: ARG1 all the result clauses (under `and` if several), ARG2 all the reason clauses. Do not make it an `:opN` of an `and` with a re-entrant ARG2.
    - Example: X改变初衷，并表示…，计划因此告吹 → `have-reason-91 :ARG1 告吹-00 :ARG2 (and 改变-01 表示-01)`. 然而 at the start adds nothing.
  - 于是/然后 → `consecutive`. 除了 X 外，亦 Y → `subtract-91` (ARG1 Y, ARG2 X).
  - 必须…才能 / 只有…才 → the main event with `:condition`. 必须得到官方准许才能兴建 → `兴建-01 :condition (准许-01 :ARG0 … :ARG1-of (得到-01 :mod (必须)))`.
- A noun 申请 as the subject (申请于2001年获批) is a plain `(s / 申请)` with no -01 and no aspect. Link it by `:same-event` to the earlier 申请-01.
- Senses seen in the gold:
  - 追溯-02 (ARG0 history, ARG1 origin)
  - 限于-01 ("X的广播范围限于Y" → `限于-01 :ARG0 (广播-01 :ARG0 X) :ARG1 Y`) and 限于-02 (with 继续, above)
  - 形容-03; 发展-05 (ARG0, ARG1); 位于-01 (ARG0 thing, ARG1 place); 启-02 (ARG0 station, ARG1 播-01) for 启播 with a station subject
  - 限制-02, 起步-01, 转型-01, 加入-02 (ARG2 the thing added), 浸-01
- Aspect:
  - Recurring activities are `habitual`: broadcasting, programs aired, 担任主播 by turns, 回放 nightly.
  - 计划-01 is `endeavor`; the planned events and 申请创办 are `process`.
  - One-time dated acts are `performance`.
  - States are `state`.
- Adverbs are `:mod`: 亦, 也, 又, 仍, 已经, 再度, 重新, 再次, 曾, 遂, 分别, 一直, 主要, 只, 都, 重点.
  - Time words 现时, 当时, 随后, 后来, 最后, 同时 go under `:temporal`.
  - 并 as a mere conjunction (并设, 并于) gets no node.
- Document-level temporal: every event needs exactly one temporal parent. Do not use `past-reference` or `:depends-on`.
  - Anchor the main event on DCT: `:before` for past events, `:overlap` for current or generic states.
  - Chain the other events of the sentence to the main event.
  - A dated event: `(date :overlap e)`, plus `(document-creation-time :before date)`. The gold writes `:overlap`, not `:contained`, for a date and its event.
- Document-level modal:
  - Every event gets `(author :full-affirmative e)`, including events in quotes and in 表示, 计划, 申请 or 认为 clauses.
  - Negated events get `:full-negative`; 可/可能 give `neutral-affirmative`; 难以 Y gives Y `partial-negative`.
  - Name every event node, including those inside nominal modifiers.
- Coref:
  - Chain each repeated entity, earlier mention first: 该台 → 城市电视; 其 → its referent.
  - Mark a repeated event noun with `:same-event`.
  - Use `:subset-of` (member first) for one item of an earlier group (两项交易, 两台).
  - Never put a `name` node in a coref triple.

The practice material is given to you in 2 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 3 (zh-t0012)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 直言 重考 DSE 对 其 压力 很 大 ， 但 其 考入 香港 中文 大学 的 目标 随着 时间 的 推移 只会 愈发 坚定 。
2	阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一个 他 并 不 感兴趣 的 专业 ， 他 对此 感到 十分 痛苦 ， 最后 在 入学 一个 月 后 下定 决心 退学 重考 DSE 。
3	阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ， 他 重新 加入 了 DSE 考生 的 队伍 。
4	提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ， 但 一些 中学 时代 的 老师 听闻 此事 时 感到 错愕 和 不解 ， 对此 阿耀 表示 ： “ 人生 这场 游戏 要 有 大起大落 才 好玩 。”
5	在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊 的 情况 下 仍然 坚持 温书 ， 并 于 元旦 前 康复 。
6	同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。
7	到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE 分卷 、 2012 至 2022 年 的 所有 英文 DSE 分卷 ， 还 做 了 大量 的 模拟 试题 。
8	阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 的 小宇宙 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1and / and
    :op1 (s1k / 开考-01
        :ARG1 (s1e / event :name (s1en / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试"))
        :temporal (s1j / 今日 :time (s1d / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1f / 访问-01
        :ARG0 (s1w / newspaper :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / 考生
            :ARG0-of (s1c / 参加-01 :ARG1 s1e :frequency 2 :aspect performance)
            :mod (s1wk / 维基人))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 (s1h / 他 :refer-person 3rd :refer-number singular)
        :ARG1 (s1b / but-91
            :ARG1 (s1dd / 大-01
                :ARG0 (s1y / 压力 :possessor (s1q / 其 :refer-person 3rd :refer-number singular))
                :cause (s1cz / 重考-01 :ARG1 s1e :aspect process)
                :mod (s1vv / 很)
                :aspect state)
            :ARG2 (s1k3 / 坚定-01
                :ARG1 (s1g / 目标 :topic (s1k4 / 考入-01 :ARG0 s1q :ARG1 (s1u / university :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学")) :aspect performance))
                :temporal (s1x / 随着 :op1 (s1t / 推移-01 :ARG0 (s1tm / 时间)))
                :mod (s1zz / 只会)
                :degree (s1ff / 愈发)
                :aspect state))))

# ::snt 2
# sentence level graph:
(s2f / 表示-01
    :ARG0 (s2a / person :name (s2an / name :op1 "阿耀"))
    :ARG2 (s2w / newspaper :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2fc / 失常-00
            :ARG1 (s2k / 科 :quant 1 :part-of (s2x / event :name (s2xn / name :op1 "DSE")))
            :temporal (s2ly / 去年)
            :aspect state)
        :op2 (s2r / 入读-01
            :polarity -
            :ARG1 (s2u / university :name (s2un / name :op1 "中大") :ARG1-of (s2hp / 希望-01 :ARG0 (s2h / 他 :refer-person 3rd :refer-number singular)))
            :aspect performance)
        :op3 (s2c / 入读-01
            :ARG1 (s2z / 专业 :quant 1 :unit (s2uu / 个) :part-of (s2cd / university :name (s2cn / name :op1 "城大")) :ARG1-of (s2gx / 感兴趣-01 :ARG0 s2h :polarity - :mod (s2bg / 并)))
            :mod (s2zn / 只能)
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2h
            :ARG1 (s2t / 痛苦-01 :ARG0 s2h :degree (s2sj / 十分) :aspect state)
            :aspect state)
        :op5 (s2xx / 下定决心-01
            :temporal (s2h2 / 后 :op1 (s2rx / 入学-01 :aspect performance) :quant 1 :unit (s2m / 月))
            :ARG1 (s2and2 / and
                :op1 (s2tx / 退学-01 :aspect performance)
                :op2 (s2cc / 重考-01 :ARG1 (s2dse2 / event :name (s2dn / name :op1 "DSE")) :aspect process))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3a / person :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3id / identity-91 :ARG1 (s3tt / 这) :ARG2 (s3dc / 决定-01 :ARG1-of (s3pu / 痛苦-01 :ARG0 s3dc)))
            :ARG2 (s3p / 痛苦-01
                :ARG0 (s3h / 他 :refer-person 3rd :refer-number singular)
                :cause (s3r / 读-01
                    :ARG1 (s3zy / 专业 :ARG1-of (s3lx / 喜欢-01 :polarity - :ARG0 s3h))
                    :place (s3xx / 学校 :ARG1-of (s3lx2 / 喜欢-01 :polarity - :ARG0 s3h)))
                :degree (s3g / 更)
                :aspect state)))
    :op2 (s3j / 加入-01
        :ARG0 s3h
        :ARG1 (s3dw / 队伍 :possessor (s3ks / 考生 :mod (s3dse / event :name (s3dn / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3sh / date-entity :month 10)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4and / and
    :op1 (s4tp / 提到-01
        :ARG1 (s4yy / 原因 :ARG1-of (s4jc / 坚持-01 :aspect activity))
        :aspect performance)
    :op2 (s4bb / 表示-01
        :ARG0 (s4a / person :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4bu / but-91
            :ARG1 (s4gx / 给-01
                :ARG0 (s4ren / 人 :quant 许多)
                :ARG1 (s4and2 / and :op1 (s4gl / 鼓励 :mod (s4mo / 莫大)) :op2 (s4zc / 支持))
                :ARG2 (s4h / 他 :refer-person 3rd :refer-number singular)
                :aspect performance)
            :ARG2 (s4gs / 感到-01
                :ARG0 (s4ls / 老师 :quant 一些 :temporal (s4sd / 时代 :mod (s4zx / 中学)))
                :ARG1 (s4and3 / and
                    :op1 (s4ce / 错愕-01 :ARG0 s4ls)
                    :op2 (s4bj / 不解-01 :ARG0 s4ls))
                :temporal (s4sh / 时 :op1 (s4tw / 听闻-01 :ARG0 s4ls :ARG1 (s4cs / 事 :mod (s4c / 此))))
                :aspect state))
        :aspect performance)
    :op3 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4cond / have-condition-91
            :ARG1 (s4hw / 好玩-01 :ARG0 (s4yx / 游戏 :mod (s4rs / 人生) :mod (s4zz / 这)) :aspect state)
            :ARG2 (s4dq / 大起大落-01 :ARG0 s4yx :aspect state))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5r / 染疫-00
        :ARG1 (s5a / person :name (s5an / name :op1 "阿耀"))
        :temporal (s5nd / 年底 :year 2022)
        :aspect performance)
    :op2 (s5y / 渡过-01
        :ARG1 (s5sd / festival :name (s5sn / name :op1 "圣诞"))
        :place (s5jy / building :name (s5jn / name :op1 "竹篙湾" :op2 "检疫中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5a
        :ARG1 (s5ws / 温书-01 :aspect activity)
        :temporal (s5x / 下 :op1 (s5zd / 震荡-00 :ARG1 (s5yq / 疫情 :mod (s5cv / disease :name (s5cn / name :op1 "COVID-19")) :mod (s5fz / 反复))))
        :condition (s5qk / 情况 :ARG1 (s5hv / have-91 :ARG2 (s5lh / product :name (s5lhn / name :op1 "连花清瘟" :op2 "胶囊")) :mod (s5zy / 只有)))
        :mod (s5rr / 仍然)
        :aspect activity)
    :op4 (s5k / 康复-01
        :temporal (s5q2 / 前 :op1 (s5yd / festival :name (s5ydn / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6lh / 落下-03
        :ARG0 (s6h / 他 :refer-person 3rd :refer-number singular
            :ARG1-of (s6hr / have-role-91 :ARG2 (s6bj / 编者 :mod (s6wk / publication :name (s6wn / name :op1 "维基百科")))))
        :ARG1 (s6g / 工作 :place (s6wk2 / publication :name (s6wn2 / name :op1 "维基百科")))
        :polarity -
        :mod (s6ye / 也)
        :temporal (s6tt / 同时)
        :purpose (s6hy / 缓解-01 :ARG1 (s6y / 压力))
        :aspect performance)
    :op2 (s6cw / 完成-01
        :ARG0 s6h
        :ARG1 (s6jh / 计划-01 :ARG1 (s6mb / 目标 :topic (s6zt / 专题 :mod (s6my / country :name (s6mn / name :op1 "美国")))))
        :manner (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7wc / 完成-01
        :ARG0 (s7a / person :name (s7an / name :op1 "阿耀"))
        :ARG1 (s7and2 / and
            :op1 (s7fj1 / 分卷 :mod (s7suo1 / 所有) :mod (s7sx1 / 数学) :mod (s7d1 / event :name (s7dn1 / name :op1 "DSE")) :temporal (s7di1 / date-interval :op1 (s7y1 / date-entity :year 1980) :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7fj2 / 分卷 :mod (s7suo2 / 所有) :mod (s7sx2 / 化学) :mod (s7d2 / event :name (s7dn2 / name :op1 "DSE")) :temporal (s7di2 / date-interval :op1 (s7y3 / date-entity :year 1984) :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7fj3 / 分卷 :mod (s7suo3 / 所有) :mod (s7sx3 / 英文) :mod (s7d3 / event :name (s7dn3 / name :op1 "DSE")) :temporal (s7di3 / date-interval :op1 (s7y5 / date-entity :year 2012) :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7cc / 初 :month 4)
        :mod (s7yi / 已经)
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7a
        :ARG1 (s7tq / 试题 :mod (s7m / 模拟) :quant 大量)
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8f / 表示-01
    :ARG0 (s8a / person :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8hc / have-cause-91
        :ARG1 (s8id / identity-91 :polarity - :ARG1 (s8y / 压力 :temporal (s8yx / 有时)) :ARG2 (s8ev / 事 :quant 1 :unit (s8u / 件) :mod (s8hu / 坏)))
        :ARG2 (s8tj / 推动-01
            :ARG0 s8y
            :ARG1 (s8r / 人 :quant 1 :unit (s8g / 个))
            :ARG2 (s8fh / 发挥-01
                :ARG0 s8r
                :ARG1 (s8and / and
                    :op1 (s8li / 力 :mod (s8suo / 所有) :possessor (s8ta / 他 :refer-person 3rd :refer-number singular))
                    :op2 (s8bf / 爆发-01 :ARG0 s8r :ARG1 (s8xy / 小宇宙 :possessor s8ta)))
                :aspect performance)
            :mod (s8zy / 只有)
            :mod (s8cai / 才)
            :mod (s8hui / 会)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1j)
               (s1j :contained s1k)
               (document-creation-time :before s1f)
               (s1f :overlap s1c)
               (document-creation-time :before s1z)
               (s1z :overlap s1dd)
               (s1z :overlap s1cz)
               (s1z :overlap s1k3)
               (s1z :overlap s1k4)
               (s1z :overlap s1t)
               (s1z :overlap s1x)
               (document-creation-time :before s2f)
               (s2f :overlap s2g)
               (s2g :overlap s2t)
               (s2f :overlap s2xx)
               (document-creation-time :before s2ly)
               (s2ly :contained s2fc)
               (s2ly :after s2r)
               (s2r :overlap s2c)
               (s2r :overlap s2hp)
               (s2c :overlap s2gx)
               (s2xx :before s2rx)
               (s2rx :after s2h2)
               (s2xx :overlap s2tx)
               (s2xx :overlap s2cc)
               (document-creation-time :before s3z)
               (s3z :overlap s3id)
               (s3z :overlap s3p)
               (s3z :overlap s3pu)
               (s3z :overlap s3dc)
               (s3z :overlap s3r)
               (s3r :overlap s3lx)
               (s3r :overlap s3lx2)
               (document-creation-time :before s3sh)
               (s3sh :contained s3j)
               (document-creation-time :before s4tp)
               (s4tp :overlap s4jc)
               (document-creation-time :before s4bb)
               (s4bb :overlap s4gx)
               (s4bb :overlap s4gs)
               (s4gs :overlap s4ce)
               (s4gs :overlap s4bj)
               (s4gs :overlap s4tw)
               (past-reference :overlap s4sh)
               (past-reference :overlap s4sd)
               (s4bb :after s4b2)
               (s4b2 :overlap s4hw)
               (s4b2 :overlap s4dq)
               (document-creation-time :before s5nd)
               (s5nd :contained s5r)
               (s5r :overlap s5y)
               (s5r :overlap s5j)
               (s5j :overlap s5zd)
               (s5j :overlap s5hv)
               (s5j :overlap s5ws)
               (s5r :after s5k)
               (document-creation-time :before s5q2)
               (document-creation-time :before s5yd)
               (past-reference :overlap s5x)
               (document-creation-time :before s6lh)
               (s6lh :overlap s6hy)
               (s6lh :overlap s6hr)
               (document-creation-time :before s6cw)
               (s6cw :overlap s6jh)
               (past-reference :overlap s6tt)
               (document-creation-time :before s7cc)
               (s7cc :contained s7wc)
               (s7wc :overlap s7zz)
               (document-creation-time :before s7di1)
               (document-creation-time :before s7di2)
               (document-creation-time :before s7di3)
               (document-creation-time :before s8f)
               (document-creation-time :overlap s8id)
               (document-creation-time :overlap s8tj)
               (s8tj :overlap s8fh)
               (s8tj :overlap s8bf)
               (present-reference :overlap s8yx))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1f)
            (author :full-affirmative s1c)
            (author :full-affirmative s1z)
            (author :full-affirmative s1dd)
            (author :full-affirmative s1cz)
            (author :full-affirmative s1k3)
            (author :full-affirmative s1k4)
            (author :full-affirmative s1t)
            (author :full-affirmative s2f)
            (author :full-affirmative s2fc)
            (author :full-affirmative s2c)
            (author :full-affirmative s2g)
            (author :full-affirmative s2t)
            (author :full-affirmative s2xx)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cc)
            (author :full-affirmative s2rx)
            (author :full-affirmative s2hp)
            (author :full-negative s2r)
            (author :full-negative s2gx)
            (author :full-affirmative s3z)
            (author :full-affirmative s3id)
            (author :full-affirmative s3p)
            (author :full-affirmative s3pu)
            (author :full-affirmative s3dc)
            (author :full-affirmative s3r)
            (author :full-affirmative s3j)
            (author :full-negative s3lx)
            (author :full-negative s3lx2)
            (author :full-affirmative s4tp)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4bb)
            (author :full-affirmative s4gx)
            (author :full-affirmative s4gs)
            (author :full-affirmative s4ce)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4tw)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4hw)
            (author :full-affirmative s4dq)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s5j)
            (author :full-affirmative s5zd)
            (author :full-affirmative s5hv)
            (author :full-affirmative s5ws)
            (author :full-affirmative s5k)
            (author :full-affirmative s6hy)
            (author :full-affirmative s6cw)
            (author :full-affirmative s6jh)
            (author :full-affirmative s6hr)
            (author :full-negative s6lh)
            (author :full-affirmative s7wc)
            (author :full-affirmative s7zz)
            (author :full-affirmative s8f)
            (author :full-affirmative s8tj)
            (author :full-affirmative s8fh)
            (author :full-affirmative s8bf)
            (author :full-negative s8id))
    :coref ((s1p :same-entity s1h)
            (s1p :same-entity s1q)
            (s1p :same-entity s2a)
            (s2a :same-entity s2h)
            (s2a :same-entity s3a)
            (s3a :same-entity s3h)
            (s3a :same-entity s4a)
            (s4a :same-entity s4h)
            (s4a :same-entity s5a)
            (s5a :same-entity s6h)
            (s6h :same-entity s7a)
            (s7a :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1u :same-entity s2u)
            (s1cz :same-event s2cc)
            (s2t :same-event s3p)
            (s1y :same-entity s6y)
            (s8r :same-entity s8ta))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-01
        :ARG1 (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "DSE"))
        :temporal (s1j / 今日
            :time (s1dt / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / person
            :ARG0-of (s1c / 参加-01
                :ARG1 s1e
                :frequency 2
                :aspect performance)
            :mod (s1wk / 维基人))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 (s1q / 他 :refer-person 3rd :refer-number singular)
        :ARG1 (s1b / but-91
            :ARG1 (s1g / 大-01
                :ARG0 (s1ya / 压力
                    :experiencer (s1qi / 其 :refer-person 3rd :refer-number singular))
                :cause (s1r / 重考-01
                    :ARG1 s1e
                    :aspect performance)
                :mod (s1h / 很)
                :aspect state)
            :ARG2 (s1ac / 坚定-01
                :ARG1 (s1mu / 目标
                    :ARG1-of (s1kr / 考入-01
                        :ARG0 (s1qii / 其 :refer-person 3rd :refer-number singular)
                        :ARG1 (s1u / university
                            :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))))
                :temporal (s1sj / 随着
                    :op1 (s1tm / 推移-01
                        :ARG0 (s1ti / 时间)))
                :mod (s1zh / 只)
                :degree (s1yf / 愈发)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2t / 表示-01
    :ARG0 (s2a / person
        :name (s2an / name :op1 "阿耀")
        :mod (s2hm / 化名))
    :ARG2 (s2w / newspaper
        :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2you / have-91
            :ARG1 (s2ta / 他 :refer-person 3rd :refer-number singular)
            :ARG2 (s2k / 科
                :quant 1
                :unit (s2ku / 科)
                :ARG1-of (s2fh / 失常-00
                    :place (s2dse / event
                        :name (s2dn / name :op1 "DSE"))
                    :temporal (s2ny / 去年)
                    :aspect performance))
            :aspect state)
        :op2 (s2wf / 无法-01
            :ARG0 (s2tb / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s2ru / 入读-01
                :polarity -
                :ARG1 (s2zd / university
                    :name (s2zdn / name :op1 "中大")
                    :ARG1-of (s2hp / 希望-01
                        :ARG0 (s2tc / 他 :refer-person 3rd :refer-number singular))))
            :aspect state)
        :op3 (s2nb / 入读-01
            :ARG1 (s2cd / university
                :name (s2cdn / name :op1 "城大"))
            :theme (s2zz / 专业
                :quant 1
                :unit (s2yg / 个)
                :ARG1-of (s2gx / 感兴趣-01
                    :ARG0 (s2td / 他 :refer-person 3rd :refer-number singular)
                    :polarity -
                    :mod (s2bn / 并)))
            :mod (s2zn / 只能)
            :aspect performance)
        :op4 (s2gd / 感到-01
            :ARG0 (s2te / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s2pk / 痛苦-01
                :ARG0 s2te
                :cause (s2dz / 此)
                :degree (s2sg / 十分)
                :aspect state)
            :aspect state)
        :op5 (s2xd / 下定-01
            :ARG1 (s2jx / 决心-01
                :ARG1 (s2tu / and
                    :op1 (s2tx / 退学-01)
                    :op2 (s2cx / 重考-01
                        :ARG1 (s2dse2 / event
                            :name (s2dn2 / name :op1 "DSE"))
                        :aspect performance)))
            :temporal (s2zh / 最后)
            :temporal (s2hou / 后
                :op1 (s2rx / 入学-01
                    :aspect performance)
                :duration (s2yy / temporal-quantity :quant 1 :unit (s2ymu / 月)))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3a / person :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3zh / 这)
                :ARG2 (s3dj / 决定
                    :quant 1
                    :unit (s3gu / 个)
                    :ARG0-of (s3tk0 / 痛苦-01)))
            :ARG2 (s3tk / 痛苦-01
                :ARG0 (s3ta / 他 :refer-person 3rd :refer-number singular)
                :cause (s3rd / 读-01
                    :ARG1 (s3zy / 专业
                        :ARG1-of (s3bx / 喜欢-01
                            :polarity -))
                    :place (s3sc / 学校
                        :ARG1-of (s3b1 / 喜欢-01
                            :polarity -))
                    :aspect performance)
                :degree (s3g / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3jr / 加入-01
        :ARG0 (s3tz / 他 :refer-person 3rd :refer-number singular)
        :ARG1 (s3tr / 队伍
            :possessor (s3kz / 考生
                :ARG0-of (s3cj / 参加-01
                    :ARG1 (s3dse3 / event
                        :name (s3dn3 / name :op1 "DSE")))))
        :mod (s3cx / 重新)
        :temporal (s3yu / date-entity :month 10)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4and / and
    :op1 (s4tt0 / 提到-01
        :ARG1 (s4yy / 原因
            :topic (s4jc / 坚持-01
                :aspect activity))
        :aspect performance)
    :op2 (s4bb / 表示-01
        :ARG0 (s4a / person :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4b2 / but-91
            :ARG1 (s4gei / 给-01
                :ARG0 (s4pp / person
                    :quant 许多
                    :mod (s4ls / and
                        :op1 (s4tx / 同学
                            :temporal (s4sh / 时
                                :op1 (s4cd / university
                                    :name (s4cdn / name :op1 "城大"))))
                        :op2 (s4fy / 朋友
                            :place (s4zd / university
                                :name (s4zdn / name :op1 "中大")))))
                :ARG1 (s4eg / and
                    :op1 (s4eg1 / 鼓励
                        :mod (s4mo / 莫大))
                    :op2 (s4zc / 支持))
                :ARG2 (s4tp / 他 :refer-person 3rd :refer-number singular)
                :aspect performance)
            :ARG2 (s4gd / 感到-01
                :ARG0 (s4lt / 老师
                    :quant 一些
                    :temporal (s4sj / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4and2 / and
                    :op1 (s4ce / 错愕-01 :ARG0 s4lt)
                    :op2 (s4bj / 不解-01 :ARG0 s4lt))
                :temporal (s4shi / 时
                    :op1 (s4tw / 听闻-01
                        :ARG0 s4lt
                        :ARG1 (s4cs / 此事)))
                :aspect performance))
        :aspect performance)
    :op3 (s4bq / 表示-01
        :ARG0 s4a
        :ARG1 (s4qy / 好玩-00
            :ARG0 (s4yx / 游戏
                :mod (s4rs / 人生)
                :mod (s4zh / 这场))
            :condition (s4hv / 有-01
                :ARG0 s4yx
                :ARG1 (s4dd / 大起大落))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5r / 染疫-01
        :ARG1 (s5ak / person :name (s5akn / name :op1 "阿耀"))
        :temporal (s5nd / 年底 :year 2022)
        :temporal (s5yq / 疫情
            :mod (s5cv / disease :name (s5cvn / name :op1 "COVID-19"))
            :mod (s5fz / 反复)
            :mod (s5zd / 震荡))
        :aspect performance)
    :op2 (s5ds / 渡过-01
        :ARG1 (s5sd / festival :name (s5sdn / name :op1 "圣诞"))
        :place (s5zg / building
            :name (s5zgn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5cj / 坚持-01
        :ARG1 (s5ws / 温书-01 :aspect activity)
        :temporal (s5qk / 情况
            :ARG1-of (s5yy / have-91
                :ARG2 (s5lh / product
                    :name (s5lhn / name :op1 "连花清瘟" :op2 "胶囊"))
                :mod (s5zy / 只有)
                :aspect state))
        :mod (s5rn / 仍然)
        :aspect activity)
    :op4 (s5kf / 康复-01
        :temporal (s5qian / 前
            :op1 (s5yd / festival :name (s5ydn / name :op1 "元旦")))
        :mod (s5b / 并)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6and / and
    :temporal (s6t / 同时)
    :op1 (s6lz / 落下-03
        :ARG0 (s6ta / 他 :refer-person 3rd :refer-number singular
            :mod (s6ed / 编者
                :mod (s6wk2 / publication
                    :name (s6wkn / name :op1 "维基百科"))))
        :ARG1 (s6gz / 工作
            :place s6wk2)
        :degree (s6yd / 一点)
        :mod (s6ye / 也)
        :polarity -
        :purpose (s6hu / 缓解-01
            :ARG1 (s6yl / 压力))
        :aspect performance)
    :op2 (s6wc / 完成-01
        :ARG1 (s6jh / 计划
            :mod (s6mb / 目标)
            :possessor s6ta
            :topic (s6zt / 专题
                :mod (s6my / country
                    :name (s6myn / name :op1 "美国"))))
        :manner (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / and
    :temporal (s7c / 初
        :op1 (s7d / date-entity :month 4))
    :op1 (s7wc / 完成-01
        :ARG0 (s7a / person :name (s7an / name :op1 "阿耀"))
        :ARG1 (s7and / and
            :op1 (s7fz / 分卷
                :mod (s7m / 数学)
                :mod (s7dse / event :name (s7dn / name :op1 "DSE"))
                :mod (s7all / 所有)
                :temporal (s7i1 / date-interval
                    :op1 (s7d1 / date-entity :year 1980)
                    :op2 (s7d2 / date-entity :year 2022)))
            :op2 (s7fz2 / 分卷
                :mod (s7hx / 化学)
                :mod (s7dse2 / event :name (s7dn2 / name :op1 "DSE"))
                :mod (s7all2 / 所有)
                :temporal (s7i2 / date-interval
                    :op1 (s7d3 / date-entity :year 1984)
                    :op2 (s7d4 / date-entity :year 2022)))
            :op3 (s7fz3 / 分卷
                :mod (s7yw / 英文)
                :mod (s7dse3 / event :name (s7dn3 / name :op1 "DSE"))
                :mod (s7all3 / 所有)
                :temporal (s7i3 / date-interval
                    :op1 (s7d5 / date-entity :year 2012)
                    :op2 (s7d6 / date-entity :year 2022))))
        :mod (s7yj / 已经)
        :aspect performance)
    :op2 (s7zu / 做-01
        :ARG1 (s7sx / 试题
            :quant 大量
            :mod (s7mn / 模拟))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8t / 表示-01
    :ARG0 (s8a / person :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8h / have-cause-91
        :ARG1 (s8is / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8sh / 事
                :quant 1
                :unit (s8ge / 件)
                :mod (s8bd / 坏))
            :temporal (s8yt / 有时)
            :mod (s8bg / 并)
            :polarity -
            :aspect state)
        :ARG2 (s8c / 推动-01
            :ARG0 (s8y2 / 压力)
            :ARG1 (s8ge2 / 人
                :quant 1
                :unit (s8gu / 个))
            :ARG2 (s8fa / and
                :op1 (s8fh / 发挥-01
                    :ARG1 (s8l / 力
                        :possessor (s8t2 / 他 :refer-person 3rd :refer-number singular)
                        :mod (s8ss / 所有)))
                :op2 (s8bf / 爆发-01
                    :ARG1 (s8xy / 小宇宙
                        :possessor (s8t3 / 他 :refer-person 3rd :refer-number singular))))
            :mod (s8zy / 只有)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1j)
        (s1j :contained s1k)
        (s1k :overlap s1v)
        (document-creation-time :before s1c)
        (s1k :overlap s1z)
        (s1z :overlap s1r)
        (document-creation-time :overlap s1ac)
        (s1ac :overlap s1kr)
        (s1ac :overlap s1tm)
        (document-creation-time :overlap s1g)
        (document-creation-time :before s2t)
        (s2t :before s2you)
        (document-creation-time :before s2ny)
        (document-creation-time :before s2hou)
        (s2you :overlap s2fh)
        (s2you :overlap s2wf)
        (s2wf :overlap s2ru)
        (s2wf :overlap s2nb)
        (s2nb :overlap s2gx)
        (s2wf :overlap s2gd)
        (s2gd :overlap s2pk)
        (s2gd :after s2xd)
        (s2xd :overlap s2jx)
        (s2jx :overlap s2tx)
        (s2jx :overlap s2cx)
        (s2xd :before s2rx)
        (s2t :overlap s2hp)
        (document-creation-time :overlap s3z)
        (s3z :overlap s3id)
        (s3z :overlap s3tk0)
        (s3z :overlap s3tk)
        (s3tk :overlap s3rd)
        (s3rd :overlap s3bx)
        (s3rd :overlap s3b1)
        (document-creation-time :before s3yu)
        (s3yu :contained s3jr)
        (document-creation-time :before s4tt0)
        (s4tt0 :overlap s4jc)
        (document-creation-time :before s4bb)
        (s4bb :overlap s4gei)
        (s4bb :overlap s4gd)
        (s4gd :overlap s4ce)
        (s4gd :overlap s4bj)
        (s4gd :overlap s4tw)
        (document-creation-time :before s4bq)
        (s4bq :overlap s4qy)
        (s4qy :overlap s4hv)
        (document-creation-time :before s5nd)
        (s5nd :contained s5r)
        (s5r :overlap s5ds)
        (s5r :overlap s5cj)
        (s5cj :overlap s5yy)
        (s5cj :overlap s5ws)
        (document-creation-time :before s5yd)
        (s5yd :before s5kf)
        (document-creation-time :before s6t)
        (document-creation-time :before s6wc)
        (s6wc :overlap s6lz)
        (s6wc :overlap s6hu)
        (document-creation-time :before s7c)
        (s7c :before s7wc)
        (s7wc :overlap s7zu)
        (document-creation-time :before s7i1)
        (document-creation-time :before s7i2)
        (document-creation-time :before s7i3)
        (document-creation-time :before s8t)
        (document-creation-time :overlap s8yt)
        (s8t :overlap s8h)
        (s8h :overlap s8is)
        (s8h :overlap s8c)
        (s8c :overlap s8fh)
        (s8c :overlap s8bf))
    :modal ((root :modal author)
        (author :full-affirmative s1k)
        (author :full-affirmative s1c)
        (author :full-affirmative s1v)
        (author :full-affirmative s1z)
        (author :full-affirmative s1r)
        (author :full-affirmative s1g)
        (author :full-affirmative s1ac)
        (author :full-affirmative s1kr)
        (author :full-affirmative s1tm)
        (author :full-affirmative s2t)
        (author :full-affirmative s2you)
        (author :full-affirmative s2fh)
        (author :full-affirmative s2wf)
        (author :full-negative s2ru)
        (author :full-affirmative s2nb)
        (author :full-negative s2gx)
        (author :full-affirmative s2gd)
        (author :full-affirmative s2pk)
        (author :full-affirmative s2xd)
        (author :full-affirmative s2jx)
        (author :full-affirmative s2tx)
        (author :full-affirmative s2cx)
        (author :full-affirmative s2rx)
        (author :full-affirmative s2hp)
        (author :full-affirmative s3z)
        (author :full-affirmative s3id)
        (author :full-affirmative s3tk0)
        (author :full-affirmative s3tk)
        (author :full-affirmative s3rd)
        (author :full-negative s3bx)
        (author :full-negative s3b1)
        (author :full-affirmative s3jr)
        (author :full-affirmative s4tt0)
        (author :full-affirmative s4jc)
        (author :full-affirmative s4bb)
        (author :full-affirmative s4gei)
        (author :full-affirmative s4gd)
        (author :full-affirmative s4ce)
        (author :full-affirmative s4bj)
        (author :full-affirmative s4tw)
        (author :full-affirmative s4bq)
        (author :full-affirmative s4qy)
        (author :full-affirmative s4hv)
        (author :full-affirmative s5r)
        (author :full-affirmative s5ds)
        (author :full-affirmative s5cj)
        (author :full-affirmative s5ws)
        (author :full-affirmative s5kf)
        (author :full-affirmative s5yy)
        (author :full-affirmative s6hu)
        (author :full-negative s6lz)
        (author :full-affirmative s6wc)
        (author :full-affirmative s7wc)
        (author :full-affirmative s7zu)
        (author :full-affirmative s8t)
        (author :full-affirmative s8h)
        (author :full-negative s8is)
        (author :full-affirmative s8c)
        (author :full-affirmative s8fh)
        (author :full-affirmative s8bf))
    :coref ((s1p :same-entity s1q)
        (s1p :same-entity s1qi)
        (s1p :same-entity s1qii)
        (s1p :same-entity s2a)
        (s2a :same-entity s2ta)
        (s2a :same-entity s2tb)
        (s2a :same-entity s2tc)
        (s2a :same-entity s2td)
        (s2a :same-entity s2te)
        (s2a :same-entity s3a)
        (s3a :same-entity s3ta)
        (s3a :same-entity s3tz)
        (s3a :same-entity s4a)
        (s4a :same-entity s4tp)
        (s4a :same-entity s5ak)
        (s5ak :same-entity s6ta)
        (s6ta :same-entity s7a)
        (s7a :same-entity s8a)
        (s8a :same-entity s8t2)
        (s8a :same-entity s8t3)
        (s1w :same-entity s2w)
        (s2w :same-entity s8w)
        (s1e :same-event s2dse)
        (s2dse :same-event s2dse2)
        (s2dse2 :same-event s3dse3)
        (s1u :same-entity s2zd)
        (s2zd :same-entity s4zd)
        (s2cd :same-entity s4cd)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and-91
    :op1 (s1x / 开考-01
        :ARG1 (s1x2 / 考试
            :name (s1n / name
                :op1 "香港"
                :op2 "中学"
                :op3 "文凭"
                :op4 "考试"
                :op5 "（DSE）"))
        :temporal (s1x22 / 今日
            :time (s1d / date-entity
                :month 4
                :day 21))
        :aspect performance)
    :op2 (s1x3 / 访问-01
        :ARG0 (s1n3 / newspaper
            :name (s1n4 / name
                :op1 "维基"
                :op2 "新闻"))
        :ARG1 (s1x6 / 人
            :ARG0-of (s1x7 / 参加-01
                :ARG1 s1x2
                :frequency 2
                :aspect performance)
            :mod (s1x12 / 维基人)
            :quant (s1x4 / 一)
            :unit (s1x5 / 位))
        :aspect performance)
    :op3 (s1x24 / 直言-01
        :ARG0 (s1x25 / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1b / but-91
            :op1 (s1x8 / 重考-01
                :ARG1 (s1t / test
                    :name (s1n2 / name
                        :op1 "DSE"))
                :cause-of (s1x9 / 压力
                    :degree (s1x10 / 大)
                    :affectee (s1x21 / 其
                        :refer-person 3rd
                        :refer-number singular))
                :aspect habitual)
            :op2 (s1x11 / 坚定-01
                :ARG1 (s1x13 / 目标
                    :temporal (s1x14 / 推移-01
                        :ARG1 (s1x15 / 时间)
                        :aspect process)
                    :mod (s1x17 / 考入-01
                        :ARG1 (s1u / university
                            :name (s1n5 / name
                                :op1 "香港"
                                :op2 "中文"
                                :op3 "大学"))
                        :aspect state)
                    :possessor s1x21)
                :aspect state
                :mod (s1x16 / 只)))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2x / 表示-01
    :ARG0 (s2p / person
        :name (s2n / name
            :op1 "阿耀")
        :mod (s2a / 化名))
    :ARG1 (s2a2 / and
        :op1 (s2x2 / 发挥-01
            :ARG0 s2p
            :manner (s2x5 / 失常)
            :aspect performance
            :place (s2t2 / test
                :name (s2n4 / name
                    :op1 "DSE")
                :temporal (s2x20 / 去年)
                :part-of (s2x3 / 科
                    :quant 1)))
        :op2 (s2x6 / 入读-01
            :op1 (s2h / have-cause-91)
            :ARG0 s2p
            :ARG2 (s2u / university
                :name (s2n5 / name
                    :op1 "中大"))
            :aspect performance
            :mod (s2x11 / 无法))
        :op3 (s2x21 / 入读-01
            :ARG1 (s2x7 / 专业
                :ARG1-of (s2x8 / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :degree (s2f / full-affirmative)
                    :aspect state)
                :part (s2u2 / university
                    :name (s2n6 / name
                        :op1 "城大"))
                :unit (s2x22 / 个)
                :quant (s2x23 / 一))
            :mod (s2x18 / 只能)
            :aspect performance)
        :op4 (s2x12 / 痛苦-01
            :ARG0 s2p
            :ARG1 (s2x9 / 此)
            :degree (s2x13 / 十分)
            :aspect state)
        :op5 (s2x14 / 退学-01
            :ARG0 s2p
            :temporal (s2x15 / 后
                :op1 (s2x16 / 入学-01
                    :ARG0 s2p
                    :temporal (s2x10 / 月
                        :quant 1
                        :unit (s2x17 / 个))
                    :aspect performance))
            :purpose (s2x19 / 重考-01
                :ARG1 (s2x4 / DSE)
                :aspect process)
            :aspect performance
            :temporal (s2x24 / 最后)
            :mod (s2x25 / 下定决心)))
    :ARG2 (s2n2 / newspaper
        :name (s2n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3b2 / but-91
        :ARG1 (s3x16 / 直言-01
            :ARG0 (s3p / person
                :name (s3n / name
                    :op1 "阿耀"))
            :ARG1 (s3i2 / identity-91
                :ARG1 (s3x20 / 这
                    :refer-number singular)
                :ARG2 (s3x21 / 决定
                    :quant (s3x23 / 一)
                    :unit (s3x24 / 个)
                    :cause-of (s3x17 / 痛苦-01)))
            :aspect performance)
        :ARG2 (s3x18 / 痛苦-01
            :ARG0 (s3x19 / 他
                :refer-person 3rd
                :refer-number singular)
            :cause (s3x22 / 读-01
                :ARG1 (s3x25 / 专业
                    :ARG1-of (s3x26 / 喜欢-01
                        :polarity -
                        :aspect state))
                :place (s3x27 / 学校
                    :ARG1-of (s3x28 / 喜欢-01
                        :polarity -
                        :aspect state))
                :aspect state)
            :aspect state
            :degree (s3x9 / 更)))
    :op2 (s3x / 加入-01
        :ARG0 s3x19
        :ARG1 (s3x3 / 队伍
            :mod (s3x4 / 考生
                :mod (s3d / DSE)))
        :ARG0-of (s3x2 / 重新-01)
        :aspect performance
        :temporal (s3m / month
            :time (s3x6 / 十月)
            :mod (s3x5 / 暑气
                :ARG1-of (s3x8 / 退-01
                    :aspect performance)))))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 表示-01
        :ARG0 (s4p / person
            :name (s4n3 / name
                :op1 "阿耀"))
        :ARG1 (s4x22 / 给-01
            :ARG0 (s4a3 / and
                :op1 (s4x28 / 同学
                    :place (s4u2 / university
                        :name (s4n2 / name
                            :op1 "城大")))
                :op2 (s4x27 / 朋友
                    :place (s4u / university
                        :name (s4n / name
                            :op1 "中大"))))
            :ARG1 (s4a2 / and
                :op1 (s4x25 / 鼓励
                    :mod (s4x26 / 莫大))
                :op2 (s4x24 / 支持))
            :ARG2 (s4x23 / 他
                :refer-number singular
                :refer-person 3rd))
        :topic (s4x2 / 原因
            :mod (s4x3 / 坚持)
            :ARG1-of (s4x4 / 提到-01
                :aspect performance))
        :aspect performance)
    :ARG2 (s4x5 / 感到-01
        :ARG0 (s4x6 / 中学老师
            :quant "一些")
        :ARG1 (s4a / and
            :op1 (s4x7 / 错愕)
            :op2 (s4x8 / 不解))
        :temporal (s4x9 / 听闻-01
            :ARG1 (s4x10 / 事
                :quant (s4x11 / 此
                    :refer-number singular))
            :aspect performance)
        :aspect performance
        :topic-of (s4x12 / 表示-01
            :ARG0 (s4x13 / 阿耀)
            :ARG1 (s4q / quote
                :content (s4x14 / 好玩-01
                    :ARG0 (s4x15 / 人生
                        :ARG1-of (s4i2 / identity-91
                            :ARG2 (s4x16 / 游戏
                                :quant (s4x17 / 这)
                                :unit (s4x18 / 场))))
                    :aspect performance
                    :condition (s4x19 / 大起大落)))
            :aspect performance)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5c / consecutive
        :op1 (s5x / 染疫-00
            :ARG0 (s5i2 / individual-person
                :name (s5n / name
                    :op1 "阿耀"))
            :year (s5x2 / 2022
                :part-of (s5x3 / 年底))
            :aspect performance)
        :op2 (s5x7 / 渡过-01
            :ARG1 (s5f / festival
                :name (s5n2 / name
                    :op1 "圣诞"))
            :place (s5g / government-organization
                :name (s5n3 / name
                    :op1 "竹篙湾"
                    :op2 "检疫"
                    :op3 "中心"))
            :aspect performance)
        :temporal (s5x4 / 震荡-01
            :ARG0 (s5x6 / 疫情
                :mod (s5c2 / covid-19))
            :mod (s5x5 / 反复)
            :aspect performance)
        :mod (s5x8 / 不得不))
    :op2 (s5a2 / and
        :op1 (s5h / have-condition-91
            :op1 (s5x9 / 温书-00
                :ARG1-of (s5x12 / 坚持-01
                    :mod (s5x13 / 仍然)
                    :aspect state)
                :aspect performance)
            :op2 (s5h2 / have-91
                :ARG2 (s5p / product
                    :name (s5n5 / name
                        :op1 "连花清瘟"
                        :op2 "胶囊"))
                :mod (s5x14 / 只)))
        :op2 (s5x10 / 康复-01
            :temporal (s5x11 / 前
                :op1 (s5f2 / festival
                    :name (s5n4 / name
                        :op1 "元旦")))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 落下-01
        :ARG0 (s6x6 / 他
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6x7 / 编者
                :mod (s6x8 / 维基百科)))
        :ARG1 (s6w2 / 工作
            :mod (s6w3 / 维基百科))
        :degree (s6x2 / 一点)
        :aspect performance)
    :op2 (s6x3 / 完成-01
        :ARG0 s6x6
        :ARG1 (s6g / 计划
            :mod (s6g2 / 目标)
            :topic (s6t / 专题
                :mod (s6c / country
                    :name (s6n / name
                        :op1 "美国"))))
        :manner (s6x4 / 成功)
        :aspect performance)
    :temporal (s6t2 / 同时)
    :purpose (s6x5 / 缓解-01
        :ARG1 (s6y / 压力)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :ARG1 (s7x / 完成-01
        :ARG0 (s7p / person
            :name (s7n / name
                :op1 "阿耀"))
        :ARG1 (s7a2 / and
            :op1 (s7x2 / 分卷
                :ARG1 (s7d3 / date-interval)
                :mod (s7x3 / 数学)
                :mod (s7x4 / DSE)
                :mod (s7x9 / 至-01
                    :ARG1 (s7x10 / 2022年)
                    :ARG2 (s7x16 / 1980年)
                    :quant (s7x17 / 所有)))
            :op2 (s7x5 / 分卷
                :mod (s7d / DSE)
                :mod (s7x6 / 化学)
                :mod (s7x18 / 至-01
                    :ARG1 (s7x19 / 2022年)
                    :ARG2 1984
                    :quant (s7x20 / 所有)))
            :op3 (s7x7 / 分卷
                :mod (s7d2 / DSE)
                :mod (s7x8 / 英文)
                :mod (s7x21 / 至-01
                    :ARG1 (s7x22 / 2022年)
                    :ARG2 (s7x23 / 2012))))
        :aspect performance)
    :ARG2 (s7x12 / 做-01
        :ARG0 s7p
        :ARG1 (s7x13 / 试题
            :mod (s7x14 / 模拟)
            :quant (s7x15 / 大量)))
    :temporal (s7m / month
        :part (s7x11 / 初)
        :quant 4))

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "阿耀"))
    :ARG2 (s8n2 / newspaper
        :name (s8n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :quote (s8i3 / identity-91
        :ARG1 (s8x18 / 压力)
        :ARG2 (s8x15 / 坏事
            :unit (s8x16 / 件)
            :quant (s8x17 / 一))
        :cause (s8h / have-condition-91
            :ARG1 (s8x2 / 推动-01
                :ARG0 (s8x3 / 压力)
                :ARG1 (s8x4 / 人
                    :quant (s8x5 / 一)
                    :unit (s8x6 / 个))
                :ARG2 (s8a / and
                    :op1 (s8x7 / 发挥-01
                        :ARG1 (s8x8 / 力
                            :mod (s8x9 / 所有)
                            :possessor-of (s8x10 / 他
                                :refer-person 3rd
                                :refer-number singular))
                        :aspect performance)
                    :op2 (s8x11 / 爆发-01
                        :ARG0 (s8x12 / 小宇宙
                            :possessor-of (s8s / s8x16))
                        :aspect performance))
                :aspect process)
            :ARG2 (s8x13 / 压力))
        :temporal (s8x14 / 有时)
        :aspect state
        :degree downtoner)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1x11)
        (document-creation-time :before s1x)
        (present-reference :depends-on s1x17)
        (s2x14 :before s2x16)
        (s2x14 :after s2x19)
        (s2x6 :after s2x12)
        (s2x12 :after s2x14)
        (document-creation-time :before s2x)
        (s2x :before s2x2)
        (document-creation-time :overlap s3x18)
        (document-creation-time :depends-on s3x16)
        (document-creation-time :overlap s3x28)
        (document-creation-time :before s3x)
        (document-creation-time :depends-on s3x8)
        (document-creation-time :depends-on s4x14)
        (s3x16 :depends-on s4x4)
        (s4x4 :depends-on s4x)
        (s4x :before s4x22)
        (s4x22 :overlap s4x5)
        (s4x5 :after s4x12)
        (document-creation-time :overlap s5x2)
        (document-creation-time :overlap s5x)
        (s5x :after s5x3)
        (s5x3 :depends-on s5x6)
        (s5x3 :after s5x8)
        (s5x3 :depends-on s6t2)
        (s6t2 :depends-on s6x)
        (s6t2 :depends-on s6x3)
        (s5x8 :after s7x)
        (s7x :overlap s7x12)
        (s2x :depends-on s8x))
    :modal ((root :modal author)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x14)
        (author :full-affirmative s1x17)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x11)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :partial-negative s2x2)
        (author :full-negative s2x6)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x12)
        (author :full-affirmative s2x16)
        (author :full-affirmative s2x19)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x12)
        (root :modal author)
        (author :full-affirmative s3x16)
        (author :full-affirmative s3x18)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x26)
        (author :full-affirmative s3x28)
        (author :full-affirmative s3x22)
        (author :full-negative s3x8)
        (author :full-negative s3x8)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x9)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x8)
        (root :modal author)
        (author :full-negative s6x)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x5)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x12)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8p)
        (author :full-negative s8i3)
        (author :full-negative s8p)
        (s8p :full-affirmative s8x))
    :coref ((s1x6 :same-entity s1x25)
        (s1x6 :same-entity s2p)
        (s1x6 :same-entity s6x6)
        (s8x4 :same-entity s8x10)))

### Differences between run 1 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人; 参加-01 :ARG1 考试; 人 :mod 维基人; 人 :quant 一; 一 ... (24 more)
  you have, the gold does not: and; and :op1 开考-01; 开考-01 :ARG1 event; event; event :name name; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 参加-01 :ARG0 考生; 参加-01 :ARG1 event; 考生 :mod 维基人; and :op3 直言-01; but-91 :ARG1 大-01; 大-01 ... (20 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: person :mod 化名; 化名; and :op1 发挥-01; 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91 ... (32 more)
  you have, the gold does not: and :op1 失常-00; 失常-00; 失常-00 :ARG1 科; event :part 科; event; event :name name; 失常-00 :temporal 去年; 失常-00 :aspect state; 入读-01 :polarity -; 入读-01 :ARG1 university; 希望-01 :ARG1 university; 希望-01; 希望-01 :ARG0 他; 他 ... (28 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 个; 痛苦-01 :cause 决定; 直言-01 :aspect performance; 喜欢-01 :aspect state; 喜欢-01 :aspect state ... (15 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG2 决定-01; 决定-01; 痛苦-01 :ARG1 决定-01; 痛苦-01 :ARG0 决定-01; 喜欢-01 :ARG0 他; 喜欢-01 :ARG0 他; 队伍 :possessor 考生; 考生 :mod event; event; event :name name; name ... (6 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学; 同学 :place university; university; university :name name; name; name :op1 "城大"; and :op2 朋友; 朋友; 朋友 :place university; university ... (34 more)
  you have, the gold does not: and :op1 提到-01; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :aspect activity; and :op2 表示-01; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 给-01 :aspect performance; 感到-01 :ARG0 老师; 老师; 老师 :quant 一些 ... (29 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; name :op2 "检疫" ... (22 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 person; person; person :name name; 染疫-00 :temporal 年底; 年底 :year 2022; and :op2 渡过-01; 渡过-01 :place building; building; building :name name; name :op2 "检疫中心"; 渡过-01 :mod 不得不; and :op3 坚持-01; 坚持-01 :ARG0 person ... (21 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点; 落下-01 :aspect performance; 完成-01 :ARG1 计划; 计划 ... (5 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 他; have-role-91 :ARG1 他; have-role-91; have-role-91 :ARG2 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基百科"; 落下-03 :ARG1 工作; 工作 :place publication; publication; publication :name name ... (13 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod DSE; DSE; 分卷 :mod 至-01 ... (19 more)
  you have, the gold does not: and :op1 完成-01; 分卷 :mod 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity; date-entity; date-entity :year 2022 ... (37 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一; 一; 推动-01 :ARG2 and; and :op1 发挥-01 ... (13 more)
  you have, the gold does not: 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :polarity -; 压力 :temporal 有时; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; 坏; have-cause-91 :ARG2 推动-01; 人 :quant 1; 推动-01 :ARG2 发挥-01 ... (14 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)); (提到-01(s4) :depends-on 表示-01(s4)); (表示-01(s4) :before 给-01(s4)) ... (21 more)
  you have, the gold does not: (document-creation-time :before 今日(s1)); (今日(s1) :contained 开考-01(s1)); (document-creation-time :before 访问-01(s1)); (访问-01(s1) :overlap 参加-01(s1)); (document-creation-time :before 直言-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 重考-01(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (直言-01(s1) :overlap 考入-01(s1)); (直言-01(s1) :overlap 推移-01(s1)); (直言-01(s1) :overlap 随着(s1)); (author :full-affirmative 大-01(s1)); (考生(s1) :same-entity 他(s1)); (考生(s1) :same-entity 其(s1)); (表示-01(s2) :overlap 感到-01(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (表示-01(s2) :overlap 下定决心-01(s2)); (document-creation-time :before 去年(s2)); (去年(s2) :contained 失常-00(s2)); (去年(s2) :after 入读-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 希望-01(s2)); (入读-01(s2) :overlap 感兴趣-01(s2)); (下定决心-01(s2) :before 入学-01(s2)); (入学-01(s2) :after 后(s2)); (下定决心-01(s2) :overlap 退学-01(s2)); (下定决心-01(s2) :overlap 重考-01(s2)); (author :full-affirmative 失常-00(s2)) ... (93 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人; 参加-01 :ARG1 考试; 人 :mod 维基人; 人 :quant 一; 一 ... (21 more)
  you have, the gold does not: and; and :op1 开考-01; 开考-01 :ARG1 event; event; event :name name; name :op5 "DSE"; and :op2 访问-01; 访问-01 :ARG1 person; person; 参加-01 :ARG0 person; 参加-01 :ARG1 event; person :mod 维基人; and :op3 直言-01; but-91 :ARG1 大-01 ... (21 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: and :op1 发挥-01; 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; and :op2 入读-01; 入读-01 :op1 have-cause-91; have-cause-91 ... (33 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; have-91 :ARG2 科; 科 :unit 科; 科; 失常-00 :ARG1 科; 失常-00; 失常-00 :place event; event; event :name name ... (59 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG1 identity-91; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; 喜欢-01 :aspect state; 喜欢-01 :aspect state; 读-01 :aspect state; 队伍 :mod 考生; 考生 :mod DSE; DSE; 重新-01 :ARG0 加入-01 ... (10 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; 决定 :quant 1; 痛苦-01 :ARG0 决定; 读-01 :aspect performance; 他; 他 :refer-person 3rd; 他 :refer-number singular; 队伍 :possessor 考生; 参加-01 :ARG0 考生; 参加-01; 参加-01 :ARG1 event; event ... (8 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; 同学 :place university; 表示-01 :topic 原因; 原因 :mod 坚持; 坚持; 感到-01 :ARG0 中学老师; 中学老师; 中学老师 :quant "一些"; and :op1 错愕; 错愕; and :op2 不解; 不解 ... (24 more)
  you have, the gold does not: and :op1 提到-01; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :aspect activity; and :op2 表示-01; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 person; person; person :quant 许多; person :mod and; 同学 :temporal 时; 时; 时 :op1 university ... (34 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; 染疫-00 :aspect performance; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization ... (22 more)
  you have, the gold does not: and :op1 染疫-01; 染疫-01; 染疫-01 :ARG1 person; person; person :name name; 染疫-01 :temporal 年底; 年底 :year 2022; 染疫-01 :temporal 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 疫情 :mod 反复; 疫情 :mod 震荡 ... (22 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance; 完成-01 :ARG0 他; and :purpose 缓解-01; 缓解-01 :aspect performance
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 他; 他 :mod 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基百科"; 落下-03 :ARG1 工作; 工作 :place publication; 落下-03 :degree 一点; 落下-03 :mod 也; 也; 落下-03 :polarity - ... (4 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod DSE; DSE; 分卷 :mod 至-01 ... (20 more)
  you have, the gold does not: and :temporal 初; 初 :op1 date-entity; date-entity; date-entity :month 4; and :op1 完成-01; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :mod 所有; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity ... (39 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 人 :quant 一; 一; 他 :possessor 力; 发挥-01 :aspect performance; 爆发-01 :ARG0 小宇宙 ... (8 more)
  you have, the gold does not: 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :mod 并; 并; identity-91 :polarity -; have-cause-91 :ARG2 推动-01; 人 :quant 1 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)); (提到-01(s4) :depends-on 表示-01(s4)); (表示-01(s4) :before 给-01(s4)); (给-01(s4) :overlap 感到-01(s4)) ... (23 more)
  you have, the gold does not: (document-creation-time :before 今日(s1)); (今日(s1) :contained 开考-01(s1)); (开考-01(s1) :overlap 访问-01(s1)); (document-creation-time :before 参加-01(s1)); (开考-01(s1) :overlap 直言-01(s1)); (直言-01(s1) :overlap 重考-01(s1)); (坚定-01(s1) :overlap 考入-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (document-creation-time :overlap 大-01(s1)); (author :full-affirmative 大-01(s1)); (person(s1) :same-entity 他(s1)); (person(s1) :same-entity 其(s1)); (person(s1) :same-entity 其(s1)); (表示-01(s2) :before have-91(s2)); (document-creation-time :before 去年(s2)); (document-creation-time :before 后(s2)); (have-91(s2) :overlap 失常-00(s2)); (have-91(s2) :overlap 无法-01(s2)); (无法-01(s2) :overlap 入读-01(s2)); (无法-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 感兴趣-01(s2)); (无法-01(s2) :overlap 感到-01(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (感到-01(s2) :after 下定-01(s2)); (下定-01(s2) :overlap 决心-01(s2)); (决心-01(s2) :overlap 退学-01(s2)); (决心-01(s2) :overlap 重考-01(s2)); (下定-01(s2) :before 入学-01(s2)) ... (99 more)

## Practice document 4 (zh-t0016)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年 一 遇 ” 。
2	受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。
3	邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 。
4	香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。
5	气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。
6	政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在 暴雨 中 受伤 送院 ， 四人 情况 严重 。
7	天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。
8	一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深圳 开往 多 地 的 列车 要 停驶 。
9	8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。
10	深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。
11	港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多区 水浸 似乎 和 排洪 没有 直接 关系 。
12	港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大幅 提早 应对 。
13	政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， 可 预测 程度 很 低 ， 所以 我们 无法 如 应对 之前 的 台风 苏拉 般 大幅 提早 预告 。”
14	政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排 ， 直至 早上 七时 许 才 另发 指引 指 不 应 要求 必要 人员 外 的 雇员 返回 工作 地点 。 当局 解释 指引 是 “ 补充 资料 ” ， 又 指 机制 行之有效 ， 没有 正面 回应 为何 不 在 启动 极端 情况 时 一并 作出 要求 。
15	使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 都 知道 下 暴雨 ， 所以 没有 必要 用 紧急 短讯 系统 发信 告知 市民 如此 明显 的 情况 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1a2 / and
        :op1 (s1c1 / 重创-01
            :ARG0 (s1r1 / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1h1 / 香港)
                :op2 (s1sz / 深圳))
            :aspect performance)
        :op2 (s1c2 / 出现-01
            :ARG1 (s1a4 / and
                :op1 (s1sh / 浸-01
                    :ARG2 (s1w / 水)
                    :aspect process)
                :op2 (s1pz / 倾泻-01
                    :ARG1 (s1sn / 山泥)
                    :aspect process))
            :place (s1d1 / 地
                :mod (s1m1 / 多))
            :aspect performance))
    :snt2 (s1a5 / and
        :op1 (s1q1 / 启动-01
            :ARG0 s1h1
            :ARG1 (s1q2 / 情况
                :mod (s1j1 / 极端))
            :duration (s1t1 / temporal-quantity
                :quant 16
                :unit (s1h2 / 小时))
            :aspect performance)
        :op2 (s1f1 / 形容-03
            :ARG0 (s1dz / 当局)
            :ARG1 (s1yx / 雨势)
            :ARG2 (s1yu / 遇-01
                :frequency (s1r2 / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1t2 / temporal-quantity
                        :quant 500
                        :unit (s1y / 年)))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 影响-01
        :ARG0 (s2a2 / and
            :op1 (s2f / natural-disaster
                :mod (s2fb / 风暴)
                :name (s2n / name :op1 "海葵"))
            :op2 (s2yd / 云带
                :mod (s2cl / 残留)))
        :ARG1 (s2j / 降-03
            :ARG1 (s2b / 暴雨)
            :place (s2qu / 区
                :mod (s2ge / 各)
                :part-of (s2hk / 香港))
            :temporal (s2qi / 起
                :op1 (s2d / date-entity :day 7))
            :manner (s2pu / 普遍)
            :aspect activity)
        :aspect performance)
    :op2 (s2c / 涌入-01
        :ARG0 (s2h / 洪水)
        :ARG1 (s2a3 / and
            :op1 (s2dt / 大堂
                :part-of (s2st / station
                    :name (s2n2 / name :op1 "黄大仙" :op2 "站")
                    :possessor (s2co / company
                        :name (s2n3 / name :op1 "港铁"))))
            :op2 (s2yt / 月台
                :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3z / building
            :name (s3n / name :op1 "黄大仙" :op2 "中心")
            :mod (s3j0 / 邻近
                :op1 (s3dtz / 地铁站)))
        :ARG2 (s3zh / 重灾区
            :mod (s3l / 另))
        :aspect state)
    :op2 (s3y / 淹没-01
        :ARG1 (s3cy / 餐厅
            :place (s3dc / 底层
                :mod (s3dx / 地下)))
        :temporal (s3d / date-entity :day 8)
        :aspect performance)
    :op3 (s3j / 浸泡-01
        :ARG0 (s3h / 洪水)
        :ARG1 (s3dt / 电梯
            :mod (s3fs / 扶手))
        :aspect process)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3zw / 杂物
            :ARG2-of (s3i2 / include-91
                :ARG1 (s3a4 / and
                    :op1 (s3zy / 桌椅)
                    :op2 (s3dd / 等))))
        :aspect process))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4fw / 服务
            :mod (s4bu / 巴士)
            :mod (s4dc / 电车)
            :mod (s4sy / 所有)
            :mod (s4jh / 几乎))
        :mod (s4du / 都)
        :duration (s4t / temporal-quantity
            :quant (s4sh / 数)
            :unit (s4h / 小时))
        :aspect performance)
    :op2 (s4h2 / 恢复-01
        :temporal (s4z / 直至
            :op1 (s4d / date-entity
                :dayperiod (s4xw / 下午)))
        :aspect performance)
    :op3 (s4x / 需要-02
        :ARG1 (s4g / 关闭-01
            :ARG1 (s4zd / 站点
                :quant (s4duo / 多)
                :possessor (s4co / company
                    :name (s4n / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name :op1 "天文台")
            :mod (s5jg / 机构
                :mod (s5qx / 气象)))
        :ARG1 (s5a2 / and
            :op1 (s5x1 / 信号
                :mod (s5hs1 / 黄色)
                :mod (s5jz1 / 警告)
                :mod (s5by1 / 暴雨))
            :op2 (s5x2 / 信号
                :mod (s5hs2 / 红色)
                :mod (s5jz2 / 警告)
                :mod (s5by2 / 暴雨))
            :op3 (s5x3 / 信号
                :mod (s5hs3 / 黑色)
                :mod (s5jz3 / 警告)
                :mod (s5by3 / 暴雨)
                :mod (s5jb3 / 级别
                    :ARG1-of (s5h3 / have-degree-91
                        :ARG2 (s5g3 / 高)
                        :ARG3 (s5z3 / 最)))))
        :manner (s5xj / 相继)
        :temporal (s5nei / 内
            :op1 (s5t / temporal-quantity
                :quant 2
                :unit (s5hh / 小时)))
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5hy / natural-disaster
            :name (s5n2 / name :op1 "黑雨"))
        :mod (s5yg / 一共)
        :duration (s5c / 超过-01
            :ARG1 (s5t2 / temporal-quantity
                :quant 16
                :unit (s5h6 / 小时)))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6a1 / and
        :op1 (s6q / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6q2 / 情况
                :mod (s6j / 极端))
            :mod (s6you / 又)
            :mod (s6sc / 首次)
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6xx / 学校
                :mod (s6qq / 全)
                :mod (s6g2 / 港))
            :aspect performance)
        :op3 (s6s / 上班-01
            :polarity -
            :ARG0 (s6bz / 上班族
                :mod (s6dbf / 大部分))
            :aspect performance))
    :snt2 (s6a2 / and
        :op1 (s6zh / 指-02
            :ARG0 (s6ym / government-organization
                :name (s6n / name :op1 "医管局")
                :mod (s6gl / 公立)
                :mod (s6yl / 医疗))
            :ARG1 (s6a3 / and
                :op1 (s6sj / 受伤-01
                    :ARG0 (s6p / 人
                        :quant 110)
                    :temporal (s6d / date-entity
                        :weekday (s6w / 星期五)
                        :dayperiod (s6xw / 下午))
                    :temporal (s6b / 暴雨)
                    :aspect performance)
                :op2 (s6sy / 送院-00
                    :ARG1 s6p
                    :aspect performance))
            :aspect performance)
        :op2 (s6y / 严重-01
            :ARG0 (s6qk / 情况
                :possessor (s6si / 人
                    :quant 4))
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7l / 录得-01
    :ARG0 (s7t / organization
        :name (s7n / name :op1 "天文台"))
    :ARG1 (s7y / 雨量
        :quant 158.1
        :unit (s7mm / 毫米)
        :frequency (s7mh / 每小时)
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7g / 高)
            :ARG3 (s7z / 最)
            :range (s7yl / 以来
                :op1 (s7j / 纪录-01
                    :temporal (s7d2 / date-entity :year 1884)))))
    :temporal (s7zi / 至
        :op1 (s7d1 / date-entity
            :weekday (s7w / 星期四)
            :dayperiod (s7wan / 晚)
            :time (s7t1 / 23h00m))
        :op2 (s7d3 / date-entity
            :dayperiod (s7wy / 午夜)))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 影响-01
        :ARG0 (s8by / 暴雨)
        :ARG1 (s8sz / city
            :name (s8n / name :op1 "深圳")
            :mod (s8ye / 一河之隔))
        :mod (s8tx / 同样)
        :aspect performance)
    :op2 (s8z / 遭遇-01
        :ARG0 (s8cy / 出入口
            :part-of (s8zh / station
                :name (s8n2 / name :op1 "深圳" :op2 "火车站")
                :place (s8lh / city-district
                    :name (s8n3 / name :op1 "罗湖"))))
        :ARG1 (s8sj / 浸-01
            :ARG2 (s8w / 水)
            :aspect process)
        :mod (s8tx2 / 同样)
        :aspect performance)
    :op3 (s8b / 被困-01
        :ARG0 (s8p / 人
            :quant 100
            :mod (s8yue / 约))
        :place (s8ni / 内
            :op1 s8zh)
        :aspect performance)
    :op4 (s8t / 停驶-00
        :ARG1 (s8lc / 列车
            :ARG1-of (s8k / 开往-00
                :source s8sz
                :goal (s8dd / 地
                    :mod (s8duo / 多))))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9l / 录得-01
    :ARG1 (s9y / 降雨量
        :quant 465.5
        :unit (s9mm / 毫米)
        :duration (s9t / temporal-quantity
            :quant 12
            :unit (s9h / 小时))
        :ARG1-of (s9hd / have-degree-91
            :ARG2 (s9g / 高)
            :ARG3 (s9xin / 新)
            :range (s9yl / 以来
                :op1 (s9j / 纪录-01))))
    :temporal (s9d / date-entity :day 8)
    :place (s9dl / 当地)
    :mod (s9tx / 同样)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 表示-01
        :ARG0 (s10sz / city
            :name (s10n / name :op1 "深圳"))
        :ARG1 (s10k / 开始-01
            :ARG1 (s10p / 排洪-01
                :aspect process)
            :temporal (s10dt / date-entity
                :time (s10tm / 00h15m))
            :aspect performance)
        :temporal (s10d / date-entity
            :weekday (s10w / 星期五)
            :dayperiod (s10wj / 午夜))
        :aspect performance)
    :op2 (s10j / 加大-01
        :ARG1 (s10lx / 流量
            :mod (s10pp / 排洪-01
                :aspect process))
        :temporal (s10hh / 后
            :op1 (s10t / temporal-quantity
                :quant 3
                :unit (s10h / 小时)))
        :mod (s10bing / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 预告-01
        :ARG0 (s11gov / government-organization
            :name (s11n / name :op1 "港府"))
        :ARG1 (s11p / 排洪-01
            :temporal (s11lt / date-entity
                :time (s11lt2 / 00h00m))
            :aspect performance)
        :temporal (s11d / date-entity
            :day 7
            :time (s11t / 23h44m))
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11gg / 官员)
        :ARG1 (s11tq / 提早-01
            :ARG1 (s11j / 接获-01
                :ARG1 (s11tz / 通知-01
                    :ARG0 (s11sz / city
                        :name (s11n2 / name :op1 "深圳"))))
            :ARG2 (s11m / temporal-quantity
                :quant 45
                :unit (s11mn / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11l / 联络-01
        :ARG1 (s11bm / 部门
            :mod (s11ge / 各))
        :aspect performance)
    :op4 (s11zb / 准备-01
        :aspect performance)
    :op5 (s11b / 表示-01
        :mod (s11you / 又)
        :ARG1 (s11sh / 似乎-01
            :ARG0 (s11gx / 关系-01
                :polarity -
                :ARG1 (s11a2 / and
                    :op1 (s11sj / 浸-01
                        :ARG2 (s11shui / 水)
                        :place (s11qu / 区
                            :quant (s11duo / 多))
                        :aspect process)
                    :op2 (s11pz / 排洪-01
                        :aspect process))
                :mod (s11zj / 直接)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 形容-03
        :ARG0 (s12gov / government-organization
            :name (s12n / name :op1 "港府"))
        :ARG1 (s12yx / 雨势
            :possessor (s12hk / city
                :name (s12n2 / name :op1 "香港")))
        :ARG2 (s12y / 遇-01
            :frequency (s12r / rate-entity-91
                :ARG1 1
                :ARG3 (s12t / temporal-quantity
                    :quant 500
                    :unit (s12yr / 年)))
            :aspect habitual)
        :aspect performance)
    :op2 (s12gl / 概率
        :topic (s12d / 达到-01
            :ARG1 (s12rs / 雨势
                :mod (s12ru / 如此))
            :frequency (s12m / 每年)
            :aspect habitual)
        :quant (s12qq / 千分之二))
    :op3 (s12an / 按照-00
        :mod (s12ji / 即)
        :ARG1 (s12jz / 记载
            :mod (s12gw / 过往))
        :aspect performance)
    :op4 (s12tq / 提早-01
        :mod (s12nan / 难以)
        :ARG1 (s12yd / 应对-01
            :aspect performance)
        :manner (s12dafu / 大幅)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13zc / person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13zws / government-organization
                :name (s13n2 / name :op1 "政务司"))
            :ARG3 (s13sz / 司长)))
    :ARG1 (s13a / and
        :op1 (s13dy / 大-01
            :ARG0 (s13yx / 雨势)
            :ARG1-of (s13hd / have-degree-92
                :ARG2 (s13f / 非常))
            :aspect state)
        :op2 (s13ti / 提及-00
            :ARG0 (s13tg / 同事)
            :mod (s13zr / 正如)
            :aspect performance)
        :op3 (s13ii / identity-91
            :ARG1 (s13ta / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG2 (s13y / 遇-01
                :frequency (s13r / rate-entity-91
                    :ARG1 1
                    :ARG3 (s13t / temporal-quantity
                        :quant 500
                        :unit (s13yy / 年)))
                :aspect habitual)
            :aspect state)
        :op4 (s13da / 大-01
            :ARG0 (s13yu / 雨)
            :mod (s13you / 又)
            :aspect state)
        :op5 (s13ts / 突然-00
            :ARG0 s13yu
            :mod (s13you2 / 又)
            :aspect state)
        :op6 (s13lo / 低-01
            :ARG0 (s13cd / 程度
                :mod (s13yc / 预测-01
                    :aspect state))
            :mod (s13hen / 很)
            :aspect state)
        :op7 (s13hr / have-reason-91
            :ARG1 (s13tz / 提早-01
                :polarity -
                :ARG0 (s13wm / 我们
                    :refer-person 1st
                    :refer-number plural)
                :ARG1 (s13yg / 预告-01
                    :aspect performance)
                :manner (s13dfu / 大幅)
                :manner (s13ru / 如
                    :op1 (s13yd / 应对-01
                        :ARG1 (s13tf / 台风
                            :name (s13n3 / name :op1 "苏拉")
                            :mod (s13zq / 之前))
                        :aspect performance))
                :aspect performance)
            :ARG2 s13lo)))

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14a1 / and
        :op1 (s14bt / but-91
            :ARG1 (s14a2 / and
                :op1 (s14xc / 宣布-01
                    :ARG0 (s14g / 政府)
                    :ARG1 (s14q / 启动-01
                        :ARG0 s14g
                        :ARG1 (s14zt / 状况
                            :mod (s14j / 极端))
                        :aspect performance)
                    :temporal (s14d / date-entity
                        :dayperiod (s14qc / 清晨)
                        :time (s14t / 05h30m))
                    :aspect performance)
                :op2 (s14yq / 要求-02
                    :ARG1 (s14xx / 学校
                        :mod (s14suo / 所有))
                    :ARG2 (s14tk / 停课-01
                        :ARG0 s14xx
                        :aspect performance)
                    :aspect performance))
            :ARG2 (s14h / 呼吁-01
                :ARG1 (s14gz / 雇主)
                :mod (s14zh / 只)
                :ARG2 (s14c / 参考-01
                    :ARG1 (s14qk / 情况
                        :mod (s14tf / 台风))
                    :ARG2 (s14an / 安排
                        :mod (s14tx / 弹性)
                        :mod (s14gw / 工作))
                    :aspect performance)
                :aspect performance))
        :op2 (s14fa / 发出-01
            :ARG1 (s14yj / 指引
                :mod (s14ling / 另))
            :temporal (s14zh2 / 直至
                :op1 (s14d2 / date-entity
                    :dayperiod (s14zc / 早上)
                    :time (s14t2 / 07h00m)))
            :mod (s14cai / 才)
            :aspect performance)
        :op3 (s14zy / 指-02
            :ARG0 s14yj
            :ARG1 (s14yq2 / 要求-02
                :polarity -
                :ARG1 (s14gy / 雇员
                    :subtraction (s14rq / 人员
                        :mod (s14by / 必要)))
                :ARG2 (s14fh / 返回-01
                    :ARG0 s14gy
                    :ARG1 (s14dd / 地点
                        :mod (s14gz2 / 工作)))
                :aspect performance)
            :aspect performance))
    :snt2 (s14a3 / and
        :op1 (s14jie / 解释-01
            :ARG0 (s14dj / 当局)
            :ARG1 (s14zz / identity-91
                :ARG1 s14yj
                :ARG2 (s14zl / 资料
                    :mod (s14bc / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14zy2 / 指-02
            :ARG0 s14dj
            :ARG1 (s14yx / 有效-01
                :ARG1 (s14jz / 机制)
                :aspect state)
            :mod (s14you / 又)
            :aspect performance)
        :op3 (s14hz / 回应-01
            :ARG0 s14dj
            :polarity -
            :mod (s14zm / 正面)
            :ARG1 (s14wh / 为何
                :op1 (s14zc2 / 作出-01
                    :polarity -
                    :ARG1 (s14yq3 / 要求-01)
                    :manner (s14yb / 一并)
                    :temporal (s14sh / 时
                        :op1 (s14qd / 启动-01
                            :ARG1 (s14qs / 情况
                                :mod (s14j2 / 极端))
                            :aspect performance))
                    :aspect performance))
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15s / 使用-01
        :polarity -
        :ARG1 (s15xt / 系统
            :mod (s15jj / 紧急)
            :mod (s15dx / 短讯)
            :ARG1-of (s15jb / 搭建-01
                :ARG2 (s15mq / monetary-quantity
                    :quant 150000000
                    :unit (s15gd / 港元))
                :aspect performance))
        :temporal (s15by / 暴雨)
        :aspect performance)
    :op2 (s15shuo / 说-01
        :ARG0 (s15zyx / person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15zws / government-organization
                    :name (s15n2 / name :op1 "政务司"))
                :ARG3 (s15fs / 副司长)))
        :ARG1 (s15rz / 认为-01
            :ARG0 (s15wo / 我
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15hr / have-reason-91
                :ARG1 (s15bx / 必要-01
                    :polarity -
                    :ARG1 (s15gg / 告知-01
                        :ARG1 (s15qk / 情况
                            :mod (s15ru / 如此)
                            :mod (s15ming / 明显))
                        :ARG2 (s15sm / 市民)
                        :instrument s15xt
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15zd / 知道-01
                    :ARG0 (s15gz / 公众
                        :mod (s15qs / 所有)
                        :mod (s15qx / 清醒))
                    :ARG1 (s15xa / 下-00
                        :ARG1 s15by
                        :aspect activity)
                    :aspect performance))
            :aspect performance)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c1)
               (document-creation-time :before s1q1)
               (s1c1 :overlap s1c2)
               (s1c2 :overlap s1sh)
               (s1c2 :overlap s1pz)
               (s1q1 :overlap s1f1)
               (s1f1 :overlap s1yu)
               (document-creation-time :before s2y)
               (document-creation-time :before s2d)
               (s2d :contained s2j)
               (s2y :overlap s2c)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3d)
               (s3d :contained s3y)
               (s3i :overlap s3j)
               (s3j :overlap s3p)
               (document-creation-time :before s4b)
               (s4b :after s4h2)
               (s4b :overlap s4x)
               (s4x :overlap s4g)
               (document-creation-time :before s5f)
               (s5f :overlap s5w)
               (s5w :overlap s5c)
               (document-creation-time :before s6q)
               (document-creation-time :before s6d)
               (s6d :contained s6sj)
               (s6q :overlap s6t)
               (s6q :overlap s6s)
               (s6q :overlap s6zh)
               (s6sj :overlap s6sy)
               (s6sj :overlap s6y)
               (document-creation-time :before s7d1)
               (s7d1 :contained s7l)
               (document-creation-time :before s7d2)
               (s7d2 :contained s7j)
               (document-creation-time :before s8y)
               (s8y :overlap s8z)
               (s8z :overlap s8sj)
               (s8y :overlap s8b)
               (s8y :overlap s8k)
               (s8k :overlap s8t)
               (document-creation-time :before s9d)
               (s9d :contained s9l)
               (s9l :overlap s9j)
               (document-creation-time :before s10d)
               (s10d :contained s10b)
               (document-creation-time :before s10dt)
               (s10dt :contained s10k)
               (s10k :overlap s10p)
               (s10k :after s10j)
               (s10j :overlap s10pp)
               (document-creation-time :before s11d)
               (s11d :contained s11y)
               (document-creation-time :before s11lt)
               (s11lt :contained s11p)
               (s11y :overlap s11zh)
               (s11zh :overlap s11tq)
               (s11tq :overlap s11j)
               (s11j :before s11tz)
               (s11y :overlap s11l)
               (s11l :overlap s11zb)
               (s11y :overlap s11b)
               (s11b :overlap s11sh)
               (s11sh :overlap s11gx)
               (s11gx :overlap s11sj)
               (s11gx :overlap s11pz)
               (document-creation-time :before s12x)
               (s12x :overlap s12y)
               (s12x :overlap s12d)
               (s12x :overlap s12an)
               (s12x :overlap s12tq)
               (s12tq :overlap s12yd)
               (document-creation-time :before s13s)
               (s13s :overlap s13dy)
               (s13s :overlap s13ti)
               (s13s :overlap s13ii)
               (s13ii :overlap s13y)
               (s13s :overlap s13da)
               (s13da :overlap s13ts)
               (s13s :overlap s13lo)
               (s13lo :overlap s13yc)
               (s13lo :overlap s13tz)
               (s13tz :overlap s13yg)
               (s13tz :overlap s13yd)
               (document-creation-time :before s14d)
               (s14d :contained s14xc)
               (s14xc :overlap s14q)
               (s14xc :overlap s14yq)
               (s14yq :overlap s14tk)
               (s14yq :overlap s14h)
               (s14h :overlap s14c)
               (document-creation-time :before s14d2)
               (s14d2 :after s14fa)
               (s14fa :overlap s14zy)
               (s14zy :overlap s14yq2)
               (s14yq2 :overlap s14fh)
               (document-creation-time :before s14jie)
               (s14jie :overlap s14zz)
               (s14jie :overlap s14zy2)
               (s14zy2 :overlap s14yx)
               (s14jie :overlap s14hz)
               (s14hz :overlap s14zc2)
               (s14zc2 :overlap s14yq3)
               (s14zc2 :overlap s14qd)
               (document-creation-time :before s15s)
               (s15s :before s15jb)
               (document-creation-time :before s15shuo)
               (s15shuo :overlap s15rz)
               (s15rz :overlap s15bx)
               (s15rz :overlap s15zd)
               (s15bx :overlap s15gg)
               (s15zd :overlap s15xa))
    :modal ((root :modal author)
            (author :full-affirmative s1c1)
            (author :full-affirmative s1c2)
            (author :full-affirmative s1sh)
            (author :full-affirmative s1pz)
            (author :full-affirmative s1q1)
            (author :full-affirmative s1f1)
            (author :full-affirmative s1yu)
            (author :full-affirmative s2y)
            (author :full-affirmative s2j)
            (author :full-affirmative s2c)
            (author :full-affirmative s3i)
            (author :full-affirmative s3y)
            (author :full-affirmative s3j)
            (author :full-affirmative s3p)
            (author :full-affirmative s4b)
            (author :full-affirmative s4h2)
            (author :full-affirmative s4x)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5w)
            (author :full-affirmative s5c)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-negative s6s)
            (author :full-affirmative s6zh)
            (author :full-affirmative s6sj)
            (author :full-affirmative s6sy)
            (author :full-affirmative s6y)
            (author :full-affirmative s7l)
            (author :full-affirmative s7j)
            (author :full-affirmative s8y)
            (author :full-affirmative s8z)
            (author :full-affirmative s8sj)
            (author :full-affirmative s8b)
            (author :full-affirmative s8k)
            (author :full-affirmative s8t)
            (author :full-affirmative s9l)
            (author :full-affirmative s9j)
            (author :full-affirmative s10b)
            (author :full-affirmative s10k)
            (author :full-affirmative s10p)
            (author :full-affirmative s10j)
            (author :full-affirmative s10pp)
            (author :full-affirmative s11y)
            (author :full-affirmative s11p)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11tq)
            (author :full-affirmative s11j)
            (author :full-affirmative s11tz)
            (author :full-affirmative s11l)
            (author :full-affirmative s11zb)
            (author :full-affirmative s11b)
            (author :neutral-affirmative s11sh)
            (author :full-negative s11gx)
            (author :full-affirmative s11sj)
            (author :full-affirmative s11pz)
            (author :full-affirmative s12x)
            (author :full-affirmative s12y)
            (author :full-affirmative s12d)
            (author :full-affirmative s12an)
            (author :partial-negative s12tq)
            (author :partial-negative s12yd)
            (author :full-affirmative s13s)
            (author :full-affirmative s13dy)
            (author :full-affirmative s13ti)
            (author :full-affirmative s13ii)
            (author :full-affirmative s13y)
            (author :full-affirmative s13da)
            (author :full-affirmative s13ts)
            (author :full-affirmative s13lo)
            (author :neutral-affirmative s13yc)
            (author :full-negative s13tz)
            (author :full-affirmative s13yg)
            (author :full-affirmative s13yd)
            (author :full-affirmative s14xc)
            (author :full-affirmative s14q)
            (author :full-affirmative s14yq)
            (author :full-affirmative s14tk)
            (author :full-affirmative s14h)
            (author :full-affirmative s14c)
            (author :full-affirmative s14fa)
            (author :full-affirmative s14zy)
            (author :full-negative s14yq2)
            (author :full-affirmative s14fh)
            (author :full-affirmative s14jie)
            (author :full-affirmative s14zz)
            (author :full-affirmative s14zy2)
            (author :full-affirmative s14yx)
            (author :full-negative s14hz)
            (author :full-negative s14zc2)
            (author :full-negative s14yq3)
            (author :full-affirmative s14qd)
            (author :full-negative s15s)
            (author :full-affirmative s15shuo)
            (author :full-affirmative s15rz)
            (author :full-negative s15bx)
            (author :full-affirmative s15gg)
            (author :full-affirmative s15zd)
            (author :full-affirmative s15xa)
            (author :full-affirmative s15jb))
    :coref ((s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s1h1 :same-entity s2hk)
            (s2hk :same-entity s12hk)
            (s5o :same-entity s7t)
            (s11gov :same-entity s12gov)
            (s6g :same-entity s14g)
            (s1dz :same-entity s14dj)
            (s13zws :same-entity s15zws)
            (s1yx :same-entity s12yx)
            (s12yx :same-entity s13yx)
            (s1r1 :same-entity s2b)
            (s2b :same-entity s8by)
            (s2co :same-entity s4co)
            (s1f1 :same-event s12x)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1root / and
    :snt1 (s1a / and
        :op1 (s1c1 / 重创-01
            :ARG0 (s1r / 暴雨)
            :ARG1 (s1an / and
                :op1 (s1x / city :name (s1nx / name :op1 "香港"))
                :op2 (s1sz / city :name (s1nz / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1c2 / 出现-01
            :ARG0 (s1m / 多地)
            :ARG1 (s1a4 / and
                :op1 (s1w / 浸-01 :ARG2 (s1sh / 水) :aspect process)
                :op2 (s1q / 倾泻-01 :ARG1 (s1sn / 山泥) :aspect process))
            :aspect performance))
    :snt2 (s1a5 / and
        :op1 (s1c3 / 启动-01
            :ARG0 s1x
            :ARG1 (s1q2 / 情况 :mod (s1j / 极端))
            :duration (s1t / temporal-quantity :quant 16 :unit (s1u / 小时))
            :aspect performance)
        :op2 (s1c4 / 形容-03
            :ARG0 (s1d / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1yu / 遇-01
                :frequency (s1r2 / rate-entity-91 :ARG1 1 :ARG3 (s1t2 / temporal-quantity :quant 500 :unit (s1yr / 年)))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2r / and
    :op1 (s2j / 降-03
        :ARG1 (s2rain / 暴雨)
        :place (s2q / 区 :mod (s2g / 各) :part-of (s2x / city :name (s2n / name :op1 "香港")))
        :temporal (s2qi / 起 :op1 (s2d / date-entity :day 7))
        :manner (s2p / 普遍)
        :cause (s2y / 影响-01
            :ARG0 (s2yc / 云带 :mod (s2cy / 残留) :source (s2z / 风暴 :name (s2zn / name :op1 "海葵")))
            :aspect performance)
        :aspect performance)
    :op2 (s2k / 涌入-01
        :ARG0 (s2h / 洪水)
        :ARG1 (s2a / and
            :op1 (s2dt / 大堂 :part-of (s2st / station :name (s2sn / name :op1 "黄大仙" :op2 "站") :possessor (s2g3 / company :name (s2gn / name :op1 "港铁"))))
            :op2 (s2yt / 月台 :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3id / identity-91
        :ARG1 (s3zx / building :name (s3zn / name :op1 "黄大仙" :op2 "中心") :mod (s3j / 邻近 :op1 (s3sta / 地铁站)))
        :ARG2 (s3z / 重灾区 :quant 1 :unit (s3ge / 个) :mod (s3ling / 另))
        :aspect state)
    :op2 (s3y / 淹没-01
        :ARG1 (s3cy / 餐厅 :place (s3dl / 底层 :mod (s3dx / 地下) :part-of s3zx))
        :temporal (s3d / date-entity :day 8)
        :aspect performance)
    :op3 (s3jp / 浸泡-01
        :ARG0 (s3h / 洪水)
        :ARG1 (s3dt / 电梯 :mod (s3fs / 扶手))
        :aspect activity)
    :op4 (s3pf / 漂浮-01
        :ARG0 (s3za / 杂物 :ARG2-of (s3i / include-91 :ARG1 (s3a / and :op1 (s3zy / 桌椅) :op2 (s3d4 / 等))))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4p / 暂停-01
        :ARG1 (s4fw / 服务
            :mod (s4a2 / and :op1 (s4bs / 巴士) :op2 (s4dc / 电车))
            :mod (s4sy / 所有)
            :mod (s4jh / 几乎)
            :place (s4hk / city :name (s4hn / name :op1 "香港")))
        :mod (s4du / 都)
        :duration (s4sh / temporal-quantity :quant 数 :unit (s4xs / 小时))
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4fw
        :temporal (s4dd / date-entity :dayperiod (s4xw / 下午))
        :aspect performance)
    :op3 (s4n / 需要-02
        :ARG1 (s4z / 站点 :quant 多 :unit (s4ge / 个) :possessor (s4ht / company :name (s4hn2 / name :op1 "港铁")))
        :ARG2 (s4g / 关闭-01 :ARG1 s4z :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / organization :name (s5tn / name :op1 "天文台") :mod (s5q / 气象))
        :ARG1 (s5xs / 信号
            :mod (s5a2 / and
                :op1 (s5y / 黄色)
                :op2 (s5h / 红色)
                :op3 (s5hei / 黑色 :ARG1-of (s5dg / have-degree-91 :ARG2 (s5g / 高) :ARG3 (s5z / 最))))
            :mod (s5w / 警告)
            :mod (s5bl / 暴雨))
        :temporal (s5nei / 内 :op1 (s5tq / temporal-quantity :quant 2 :unit (s5u / 小时)))
        :manner (s5xj / 相继)
        :aspect performance)
    :op2 (s5w2 / 维持-01
        :ARG1 (s5hy / natural-disaster :name (s5hn3 / name :op1 "黑雨"))
        :duration (s5c / 超过-01 :ARG1 (s5tq2 / temporal-quantity :quant 16 :unit (s5u2 / 小时)))
        :mod (s5yg / 一共)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6r / and
    :snt1 (s6a / and
        :op1 (s6q / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6qs / 情况 :mod (s6j / 极端))
            :mod (s6yv / 又)
            :mod (s6sc / 首次)
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6xx / 学校 :mod (s6qu / 全) :mod (s6gg / 港))
            :aspect performance)
        :op3 (s6s / 上班-01
            :ARG0 (s6sb / 上班族 :mod (s6dbf / 大部分))
            :polarity -
            :aspect habitual))
    :snt2 (s6zh / 指-02
        :ARG0 (s6yg / government-organization :name (s6yn / name :op1 "医管局") :mod (s6gl / 公立) :mod (s6yl / 医疗))
        :ARG1 (s6a2 / and
            :op1 (s6sx / 受伤-01
                :ARG0 (s6p1 / 人 :quant 110)
                :temporal (s6d / date-entity :weekday (s6w / 星期五) :dayperiod (s6dp / 下午))
                :cause (s6bx / 暴雨)
                :aspect performance)
            :op2 (s6sy / 送院-00 :ARG1 s6p1 :aspect performance)
            :op3 (s6yz / 严重-01
                :ARG0 (s6qk / 情况 :possessor (s6p4 / 人 :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7l / 录得-01
    :ARG0 (s7t / organization :name (s7tn / name :op1 "天文台"))
    :ARG1 (s7yl / 雨量
        :quant 158.1
        :unit (s7mm / 毫米)
        :frequency (s7mh / 每小时)
        :ARG1-of (s7dg / have-degree-91
            :ARG2 (s7g / 高)
            :ARG3 (s7z / 最)
            :range (s7yi / 以来 :op1 (s7jl / 纪录 :temporal (s7ny / date-entity :year 1884)))))
    :temporal (s7zz / 至
        :op1 (s7d1 / date-entity :weekday (s7w / 星期四) :dayperiod (s7p / 晚) :time (s7t1 / 23h00m))
        :op2 (s7d2 / date-entity :dayperiod (s7p2 / 午夜) :time (s7t2 / 00h00m)))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 影响-01
        :ARG0 (s8r / 暴雨)
        :ARG1 (s8sz / city :name (s8sn / name :op1 "深圳") :mod (s8y1 / 一) :mod (s8h / 河) :mod (s8zh / 之) :mod (s8g / 隔))
        :mod (s8tq / 同样)
        :aspect performance)
    :op2 (s8hp / have-place-91
        :ARG1 (s8st / station :name (s8sn2 / name :op1 "深圳" :op2 "火车站"))
        :ARG2 (s8lh / city-district :name (s8ln / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8z / 遭遇-01
        :ARG0 (s8cr / 出入口 :part-of s8st)
        :ARG1 (s8ws / 浸-01 :ARG2 (s8sh / 水) :aspect process)
        :mod (s8tq2 / 同样)
        :aspect performance)
    :op4 (s8k / 困-01
        :ARG1 (s8rn / 人 :quant 100 :mod (s8yue / 约))
        :ARG2 (s8nei / 内 :op1 s8st)
        :aspect performance)
    :op5 (s8t / 停驶-00
        :ARG1 (s8lc / 列车 :ARG0-of (s8kw / 开往-01 :ARG1 s8sz :ARG2 (s8dd / 多地) :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9l / 录得-01
    :ARG1 (s9yl / 降雨量
        :quant 465.5
        :unit (s9mm / 毫米)
        :ARG1-of (s9dg / have-degree-91
            :ARG2 (s9g / 高)
            :ARG3 (s9xin / 新)
            :range (s9yi / 以来 :op1 (s9jl / 纪录))))
    :duration (s9tq / temporal-quantity :quant 12 :unit (s9u / 小时))
    :temporal (s9d / date-entity :day 8)
    :place (s9dd / 当地)
    :mod (s9tq2 / 同样)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10sz / city :name (s10sn / name :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10kk / 开始-01
            :ARG1 (s10pa / 排洪-01 :aspect process)
            :temporal (s10d / date-entity :time (s10t / 00h15m))
            :aspect performance)
        :op2 (s10jd / 加大-01
            :ARG1 (s10lu / 流量 :mod (s10pa2 / 排洪-01 :aspect process))
            :temporal (s10hh / 后 :op1 (s10tq / temporal-quantity :quant 3 :unit (s10u / 小时)))
            :aspect performance))
    :temporal (s10dd / date-entity :weekday (s10w / 星期五) :dayperiod (s10p / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11yg / 预告-01
        :ARG0 (s11gf / government-organization :name (s11gn / name :op1 "港府"))
        :ARG1 (s11pa / 排洪-01
            :temporal (s11t / date-entity :time (s11t0 / 00h00m))
            :aspect process)
        :temporal (s11d / date-entity :day 7 :time (s11t2 / 23h44m))
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11o / 官员)
        :ARG1 (s11ti / 提早-01
            :ARG1 (s11jh / 接获-01
                :ARG1 (s11tz / 通知-01 :ARG0 (s11sz / city :name (s11sn / name :op1 "深圳")) :aspect performance)
                :aspect performance)
            :ARG2 (s11tq / temporal-quantity :quant 45 :unit (s11fz / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG1 (s11bm / 部门 :mod (s11ge / 各))
        :purpose (s11zb / 准备-01 :aspect process)
        :aspect performance)
    :op4 (s11b / 表示-01
        :ARG1 (s11sx / 似乎-01
            :ARG0 (s11g / 关系-01
                :ARG0 (s11an / and
                    :op1 (s11w / 浸-01 :ARG2 (s11sh / 水) :place (s11dq / 多区) :aspect process)
                    :op2 (s11p / 排洪-01 :aspect process))
                :mod (s11zj / 直接)
                :polarity -
                :aspect state)
            :aspect state)
        :mod (s11you / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12xs / 形容-03
        :ARG0 (s12gf / government-organization :name (s12gn / name :op1 "港府"))
        :ARG1 (s12yy / 雨势 :possessor (s12hk / city :name (s12hn / name :op1 "香港")))
        :ARG2 (s12yu / 遇-01
            :frequency (s12r / rate-entity-91 :ARG1 1 :ARG3 (s12t / temporal-quantity :quant 500 :unit (s12yr / 年)))
            :aspect habitual)
        :aspect performance)
    :op2 (s12gl / 概率
        :topic (s12d / 达到-01
            :ARG1 (s12ru / 雨势 :mod (s12ruu / 如此))
            :frequency (s12m / 每年)
            :aspect habitual)
        :quant (s12x / 千分之二))
    :op3 (s12ti / 提早-01
        :mod (s12nan / 难)
        :mod (s12df / 大幅)
        :ARG1 (s12ying / 应对-01 :aspect performance)
        :aspect performance)
    :op4 (s12an / 按照-01
        :ARG1 (s12jz / 记载-01 :mod (s12gw / 过往) :ARG1 (s12yl / 雨量) :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13sh / 说-01
    :ARG0 (s13p / person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13zw / government-organization :name (s13zn / name :op1 "政务司"))
            :ARG3 (s13sz / 司长)))
    :ARG1 (s13so / have-reason-91
        :ARG1 (s13wf / 提早-01
            :polarity -
            :ARG1 (s13yg / 预告-01 :aspect performance)
            :manner (s13sy / 应对-01 :ARG1 (s13tf / 台风 :name (s13tn / name :op1 "苏拉")) :aspect performance)
            :mod (s13dh / 大幅)
            :aspect performance)
        :ARG2 (s13and / and
            :op1 (s13dd / 大-01
                :ARG0 (s13yy / 雨势)
                :degree (s13f / 非常 :mod (s13f2 / 非常))
                :aspect state)
            :op2 (s13tj / 提及-01 :ARG0 (s13tg / 同事) :aspect performance)
            :op3 (s13id / identity-91
                :ARG1 (s13ta / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s13yu / 遇-01
                    :frequency (s13r / rate-entity-91 :ARG1 1 :ARG3 (s13t / temporal-quantity :quant 500 :unit (s13yr / 年)))
                    :aspect habitual)
                :aspect state)
            :op4 (s13ad / and
                :op1 (s13y2 / 大-01 :ARG0 (s13rain / 雨) :mod (s13you / 又) :aspect state)
                :op2 (s13tu / 突然-01 :ARG0 s13rain :mod (s13you2 / 又) :aspect state))
            :op5 (s13lo / 低-01
                :ARG0 (s13cd / 程度 :mod (s13yc / 预测-01 :mod (s13ke / 可) :aspect state))
                :mod (s13hen / 很)
                :aspect state))
        :aspect state)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14r / and
    :snt1 (s14but / but-91
        :ARG1 (s14a / and
            :op1 (s14xy / 宣布-01
                :ARG0 (s14g / 政府)
                :ARG1 (s14q / 启动-01
                    :ARG0 s14g
                    :ARG1 (s14qz / 状况 :mod (s14j / 极端))
                    :aspect performance)
                :temporal (s14d / date-entity :dayperiod (s14qc / 清晨) :time (s14t / 05h30m))
                :aspect performance)
            :op2 (s14yq / 要求-02
                :ARG0 s14g
                :ARG1 (s14xx / 学校 :mod (s14so / 所有))
                :ARG2 (s14tk / 停课-01 :ARG0 s14xx :aspect performance)
                :aspect performance))
        :ARG2 (s14b2 / and
            :op1 (s14hu / 呼吁-01
                :ARG1 (s14yz / 雇主)
                :ARG2 (s14cy / 参考-01
                    :ARG0 s14yz
                    :ARG1 (s14qk / 情况 :mod (s14tf / 台风))
                    :ARG2 (s14an / 安排-01 :ARG1 (s14ag / 工作 :mod (s14tx / 弹性)) :aspect performance)
                    :aspect performance)
                :mod (s14zhi / 只)
                :aspect performance)
            :op2 (s14fa / 发出-01
                :ARG0 s14g
                :ARG1 (s14zy / 指引 :mod (s14ling / 另))
                :temporal (s14zs / 直至 :op1 (s14d2 / date-entity :dayperiod (s14zc / 早上) :time (s14t2 / 07h00m)))
                :mod (s14cai / 才)
                :aspect performance)
            :op3 (s14zh / 指-02
                :ARG0 s14zy
                :ARG1 (s14yao / 要求-02
                    :polarity -
                    :ARG1 (s14rn / 雇员 :mod (s14wai / 外 :op1 (s14by / 人员 :mod (s14bi / 必要))))
                    :ARG2 (s14fh / 返回-01 :ARG0 s14rn :ARG1 (s14dd / 地点 :mod (s14gz / 工作)) :aspect performance)
                    :aspect performance)
                :aspect performance)))
    :snt2 (s14c / and
        :op1 (s14jq / 解释-01
            :ARG0 (s14dj / 当局)
            :ARG1 s14zy
            :ARG3 (s14id / identity-91
                :ARG1 s14zy
                :ARG2 (s14zl / 资料 :mod (s14bc / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14zh2 / 指-02
            :ARG1 (s14xy2 / 行之有效-01 :ARG0 (s14jz / 机制) :aspect state)
            :mod (s14you / 又)
            :aspect performance)
        :op3 (s14hz / 回应-01
            :polarity -
            :mod (s14zm / 正面)
            :ARG2 (s14zj / 作出-01
                :polarity -
                :ARG1 (s14yq2 / 要求-01 :aspect performance)
                :temporal (s14qd / 启动-01 :ARG1 (s14qz2 / 状况 :mod (s14j2 / 极端)) :aspect performance)
                :manner (s14yb / 一并)
                :reason (s14wh / umr-unknown)
                :aspect performance)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15u / 使用-01
        :polarity -
        :ARG1 (s15qs / 系统
            :mod (s15jj / 紧急)
            :mod (s15dx / 短讯)
            :ARG1-of (s15d / 搭建-01
                :extent (s15mq / monetary-quantity :quant 150000000 :unit (s15gw / 港元))
                :aspect performance))
        :temporal (s15bx / 暴雨)
        :aspect performance)
    :op2 (s15s / 说-01
        :ARG0 (s15p / person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15zw / government-organization :name (s15zn / name :op1 "政务司"))
                :ARG3 (s15fs / 副司长)))
        :ARG1 (s15so / have-reason-91
            :ARG1 (s15n2 / 需要-02
                :polarity -
                :ARG2 (s15y / 用-01
                    :ARG1 s15qs
                    :purpose (s15g / 告知-01
                        :ARG2 (s15sm / 市民)
                        :ARG1 (s15mx / 明显-01 :ARG0 (s15qk / 情况 :mod (s15ru / 如此)) :aspect state)
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :ARG2 (s15rn / 认为-01
                :ARG0 (s15wo / 我)
                :ARG1 (s15zd / 知道-01
                    :ARG0 (s15gz / 公众 :mod (s15all / 所有) :ARG0-of (s15qx / 清醒-01 :aspect state))
                    :ARG1 (s15x / 下-00 :ARG1 (s15r / 暴雨) :aspect performance)
                    :mod (s15dou / 都)
                    :aspect state)
                :aspect state)
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c1)
               (s1c1 :overlap s1c2)
               (s1c1 :overlap s1w)
               (s1c1 :overlap s1q)
               (s1c1 :overlap s1c3)
               (s1c1 :overlap s1c4)
               (s1c4 :overlap s1yu)
               (document-creation-time :before s2d)
               (s2d :contained s2j)
               (s2j :overlap s2y)
               (s2j :overlap s2k)
               (document-creation-time :before s3d)
               (s3d :contained s3y)
               (s3y :overlap s3jp)
               (s3y :overlap s3pf)
               (document-creation-time :overlap s3id)
               (document-creation-time :before s4p)
               (s4p :overlap s4n)
               (s4n :overlap s4g)
               (document-creation-time :before s4dd)
               (s4dd :contained s4r)
               (document-creation-time :before s5f)
               (s5f :overlap s5w2)
               (s5f :overlap s5dg)
               (s5w2 :overlap s5c)
               (document-creation-time :before s6q)
               (s6q :overlap s6t)
               (s6q :overlap s6s)
               (document-creation-time :before s6d)
               (s6d :contained s6sx)
               (s6sx :overlap s6sy)
               (document-creation-time :before s6zh)
               (s6zh :overlap s6yz)
               (document-creation-time :before s7zz)
               (s7zz :contained s7l)
               (s7l :overlap s7dg)
               (document-creation-time :before s7ny)
               (document-creation-time :before s8y)
               (s8y :overlap s8hp)
               (s8y :overlap s8z)
               (s8y :overlap s8k)
               (s8y :overlap s8kw)
               (s8y :overlap s8t)
               (document-creation-time :before s9d)
               (s9d :contained s9l)
               (s9l :overlap s9dg)
               (document-creation-time :before s10dd)
               (s10dd :contained s10b)
               (document-creation-time :before s10d)
               (s10d :contained s10kk)
               (s10kk :after s10jd)
               (s10kk :overlap s10pa)
               (s10jd :overlap s10pa2)
               (document-creation-time :before s11d)
               (s11d :contained s11yg)
               (document-creation-time :before s11t)
               (s11t :contained s11pa)
               (s11yg :overlap s11zh)
               (s11yg :overlap s11b)
               (s11zh :overlap s11ti)
               (s11zh :overlap s11lk)
               (s11ti :overlap s11jh)
               (s11jh :overlap s11tz)
               (s11lk :overlap s11zb)
               (s11b :overlap s11sx)
               (s11sx :overlap s11g)
               (s11g :overlap s11w)
               (s11g :overlap s11p)
               (document-creation-time :before s12xs)
               (s12xs :overlap s12yu)
               (s12xs :overlap s12d)
               (s12xs :overlap s12an)
               (s12an :overlap s12jz)
               (s12xs :overlap s12ti)
               (s12ti :overlap s12ying)
               (document-creation-time :before s13sh)
               (s13sh :overlap s13so)
               (s13so :overlap s13wf)
               (s13so :overlap s13dd)
               (s13so :overlap s13tj)
               (s13so :overlap s13id)
               (s13id :overlap s13yu)
               (s13so :overlap s13y2)
               (s13so :overlap s13tu)
               (s13so :overlap s13lo)
               (s13lo :overlap s13yc)
               (s13wf :overlap s13yg)
               (s13wf :overlap s13sy)
               (document-creation-time :before s14d)
               (s14d :contained s14xy)
               (s14xy :overlap s14q)
               (s14xy :overlap s14yq)
               (s14yq :overlap s14tk)
               (s14xy :overlap s14hu)
               (s14hu :overlap s14cy)
               (s14cy :overlap s14an)
               (document-creation-time :before s14d2)
               (s14d2 :contained s14fa)
               (s14fa :overlap s14zh)
               (s14zh :overlap s14yao)
               (s14yao :overlap s14fh)
               (document-creation-time :before s14jq)
               (s14jq :overlap s14zh2)
               (s14jq :overlap s14xy2)
               (s14jq :overlap s14id)
               (s14jq :overlap s14hz)
               (s14hz :overlap s14zj)
               (s14zj :overlap s14qd)
               (s14zj :overlap s14yq2)
               (document-creation-time :before s15u)
               (s15u :overlap s15s)
               (s15u :overlap s15d)
               (s15s :overlap s15so)
               (s15so :overlap s15rn)
               (s15rn :overlap s15zd)
               (s15zd :overlap s15x)
               (s15zd :overlap s15qx)
               (s15so :overlap s15n2)
               (s15n2 :overlap s15y)
               (s15y :overlap s15g)
               (s15g :overlap s15mx))
    :modal ((root :modal author)
            (author :full-affirmative s1c1)
            (author :full-affirmative s1c2)
            (author :full-affirmative s1w)
            (author :full-affirmative s1q)
            (author :full-affirmative s1c3)
            (author :full-affirmative s1c4)
            (author :full-affirmative s1yu)
            (author :full-affirmative s2j)
            (author :full-affirmative s2y)
            (author :full-affirmative s2k)
            (author :full-affirmative s3id)
            (author :full-affirmative s3y)
            (author :full-affirmative s3jp)
            (author :full-affirmative s3pf)
            (author :full-affirmative s4p)
            (author :full-affirmative s4r)
            (author :full-affirmative s4n)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5w2)
            (author :full-affirmative s5c)
            (author :full-affirmative s5dg)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-negative s6s)
            (author :full-affirmative s6zh)
            (author :full-affirmative s6sx)
            (author :full-affirmative s6sy)
            (author :full-affirmative s6yz)
            (author :full-affirmative s7l)
            (author :full-affirmative s7dg)
            (author :full-affirmative s8y)
            (author :full-affirmative s8hp)
            (author :full-affirmative s8z)
            (author :full-affirmative s8ws)
            (author :full-affirmative s8k)
            (author :full-affirmative s8kw)
            (author :full-affirmative s8t)
            (author :full-affirmative s9l)
            (author :full-affirmative s9dg)
            (author :full-affirmative s10b)
            (author :full-affirmative s10kk)
            (author :full-affirmative s10pa)
            (author :full-affirmative s10jd)
            (author :full-affirmative s10pa2)
            (author :full-affirmative s11yg)
            (author :full-affirmative s11pa)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11ti)
            (author :full-affirmative s11jh)
            (author :full-affirmative s11tz)
            (author :full-affirmative s11lk)
            (author :full-affirmative s11zb)
            (author :full-affirmative s11b)
            (author :full-affirmative s11sx)
            (author :neutral-negative s11g)
            (author :full-affirmative s11w)
            (author :full-affirmative s11p)
            (author :full-affirmative s12xs)
            (author :full-affirmative s12yu)
            (author :full-affirmative s12d)
            (author :full-affirmative s12an)
            (author :full-affirmative s12jz)
            (author :partial-negative s12ti)
            (author :partial-negative s12ying)
            (author :full-affirmative s13sh)
            (author :full-affirmative s13so)
            (author :full-negative s13wf)
            (author :full-negative s13yg)
            (author :full-negative s13sy)
            (author :full-affirmative s13dd)
            (author :full-affirmative s13tj)
            (author :full-affirmative s13id)
            (author :full-affirmative s13yu)
            (author :full-affirmative s13y2)
            (author :full-affirmative s13tu)
            (author :full-affirmative s13lo)
            (author :neutral-affirmative s13yc)
            (author :full-affirmative s14xy)
            (author :full-affirmative s14q)
            (author :full-affirmative s14yq)
            (author :full-affirmative s14tk)
            (author :full-affirmative s14hu)
            (author :full-affirmative s14cy)
            (author :full-affirmative s14an)
            (author :full-affirmative s14fa)
            (author :full-affirmative s14zh)
            (author :full-negative s14yao)
            (author :full-negative s14fh)
            (author :full-affirmative s14jq)
            (author :full-affirmative s14xy2)
            (author :full-affirmative s14zh2)
            (author :full-affirmative s14id)
            (author :full-negative s14hz)
            (author :full-negative s14zj)
            (author :full-negative s14yq2)
            (author :full-affirmative s14qd)
            (author :full-negative s15u)
            (author :full-affirmative s15s)
            (author :full-affirmative s15so)
            (author :full-affirmative s15rn)
            (author :full-affirmative s15zd)
            (author :full-affirmative s15x)
            (author :full-affirmative s15qx)
            (author :full-affirmative s15mx)
            (author :full-affirmative s15g)
            (author :full-negative s15n2)
            (author :full-affirmative s15y)
            (author :full-affirmative s15d))
    :coref ((s1x :same-entity s2x)
            (s2x :same-entity s4hk)
            (s4hk :same-entity s12hk)
            (s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s2g3 :same-entity s4ht)
            (s2h :same-entity s3h)
            (s5t :same-entity s7t)
            (s6g :same-entity s14g)
            (s11gf :same-entity s12gf)
            (s13zw :same-entity s15zw)
            (s1d :same-entity s14dj)
            (s1y :same-entity s12yy)
            (s12yy :same-entity s13yy)
            (s13ta :same-entity s13rain)
            (s1w :same-event s8ws)
            (s8ws :same-event s11w)
            (s10pa :same-event s11pa)
            (s11pa :same-event s11p))
    )

### Gold annotation

# ::snt 1
# sentence level graph:
(s1m2 / and
    :snt1 (s1a / and
        :op1 (s1x15 / 重创-01
            :ARG0 (s1x16 / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1c2 / city
                    :name (s1n2 / name
                        :op1 "香港"))
                :op2 (s1c / city
                    :name (s1n / name
                        :op1 "深圳")))
            :aspect performance)
        :op2 (s1x10 / 出现-01
            :ARG0 (s1x13 / 地
                :part s1a2
                :mod (s1x14 / 多))
            :ARG1 (s1a2 / and
                :op1 (s1x12 / 浸-01
                    :ARG2 (s1x18 / 水)
                    :aspect process)
                :op2 (s1x11 / 倾泻-01
                    :ARG1 (s1x17 / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1a4 / and
        :op1 (s1x6 / 启动-01
            :ARG0 (s1s / s1c)
            :ARG1 (s1x7 / 情况
                :duration (s1t2 / temporal-quantity
                    :unit (s1x8 / 小时)
                    :quant 16)
                :mod (s1x9 / 极端))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1x5 / 当局)
            :ARG1 (s1x4 / 雨势)
            :ARG2 (s1x2 / 遇-01
                :aspect habitual
                :frequency (s1t / temporal-quantity
                    :unit (s1x3 / 年)
                    :quant 500))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and-91
    :op1 (s2x / 降-01
        :ARG1 (s2x2 / 暴雨)
        :place (s2x3 / 各区
            :part (s2c / city
                :name (s2n4 / name
                    :op1 "香港")))
        :manner (s2x5 / 普遍)
        :cause (s2x6 / 影响-01
            :ARG0 (s2x7 / 云带
                :ARG0-of (s2x4 / 残留-01
                    :cause (s2n2 / natural-disaster
                        :name (s2n3 / name
                            :op1 (s2x9 / 海葵))
                        :ARG1-of (s2i2 / identity-91
                            :ARG2 (s2x8 / 风暴)))))
            :aspect performance)
        :aspect state
        :temporal (s2x10 / 起
            :op1 (s2d / date-entity
                :day 7)))
    :op2 (s2x11 / 涌入-01
        :ARG0 (s2x12 / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2x13 / 大堂)
            :op2 (s2x15 / 月台)
            :part (s2s / station
                :name (s2n / name
                    :op1 "黄大仙"
                    :op2 "站")
                :part (s2x14 / 港铁)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and-91
    :op1 (s3i2 / identity-91
        :ARG1 (s3b / building
            :name (s3n / name
                :op1 "黄大仙"
                :op2 "中心")
            :ARG0-of (s3x / 邻近-01
                :ARG1 (s3x2 / 地铁站)
                :aspect state))
        :ARG2 (s3x6 / 重灾区
            :mod (s3x7 / 另)
            :quant 1
            :unit (s3x8 / 个))
        :aspect state)
    :op2 (s3x9 / 淹没-01
        :ARG1 (s3x10 / 餐厅
            :place (s3x11 / 底层
                :mod (s3x12 / 地下)))
        :aspect performance
        :temporal (s3d / date-entity
            :day 8))
    :op3 (s3x13 / 浸泡-01
        :ARG1 (s3x14 / 电梯
            :mod (s3x15 / 扶手))
        :ARG2 (s3x16 / 洪水)
        :aspect state)
    :op4 (s3x17 / 漂浮-01
        :ARG0 (s3x18 / 杂物
            :ARG2-of (s3i3 / include-91
                :ARG1 (s3a2 / and
                    :op1 (s3x3 / 桌椅)
                    :op2 (s3x4 / 等))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and-91
    :op1 (s4x / 暂停-01
        :ARG1 (s4x2 / 服务-01
            :mod (s4a2 / and
                :op1 (s4x11 / 巴士)
                :op2 (s4x10 / 电车)
                :quant (s4x3 / 所有
                    :mod (s4x4 / 几乎))
                :place (s4c / city
                    :name (s4n / name
                        :op1 "香港"))))
        :duration (s4t / temporal-quantity
            :quant "数"
            :unit (s4u / 小时))
        :mod (s4m / 都)
        :aspect performance)
    :op2 (s4x5 / 恢复-01
        :ARG1 s4x2
        :temporal (s4x6 / 直至
            :op1 (s4t2 / 下午))
        :aspect performance)
    :op3 (s4x7 / 需要-01
        :ARG1 (s4x8 / 关闭-01
            :ARG1 (s4x9 / 站点
                :quant "多"
                :unit (s4x12 / 个)
                :part (s4x13 / 港铁))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name
                :op1 "天文台")
            :mod (s5x3 / 气象))
        :ARG1 (s5x5 / 信号
            :mod (s5x6 / 警告)
            :mod (s5x7 / 暴雨)
            :mod (s5a2 / and
                :op1 (s5x8 / 黄色)
                :op2 (s5x9 / 红色)
                :op3 (s5x10 / 黑色
                    :ARG1-of (s5i2 / identity-91
                        :ARG2 (s5x11 / 级别
                            :ARG1-of (s5h / have-degree-91
                                :ARG2 (s5x15 / 高)
                                :ARG3 (s5x17 / 最)))))))
        :temporal (s5x12 / 内
            :quant 2
            :unit (s5x13 / 小时))
        :aspect performance
        :manner (s5x16 / 相继))
    :op2 (s5x14 / 维持-01
        :ARG1 (s5n4 / natural-disaster
            :name (s5n5 / name
                :op1 "黑雨"))
        :duration (s5x2 / 超过-01
            :ARG1 (s5t / temporal-quantity
                :unit (s5x4 / 小时)
                :quant 16)
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 启动-01
        :ARG0 (s6g / 政府)
        :ARG1 (s6s / 情况
            :mod (s6e / 极端))
        :mod (s6a2 / 又)
        :aspect performance
        :cause-of (s6a3 / and
            :op1 (s6x2 / 停课-01
                :ARG0 (s6s2 / 学校
                    :possessor-of (s6x7 / 港
                        :mod (s6x8 / 全)))
                :aspect performance)
            :op2 (s6x3 / 上班-01
                :ARG0 (s6w / 上班族
                    :mod (s6m / 大部分))
                :polarity -
                :aspect state))
        :ord (s6o / ordinal-entity
            :unit (s6x19 / 次)
            :value 1))
    :op2 (s6x4 / 指-02
        :ARG0 (s6g3 / government-organization
            :name (s6n2 / name
                :op1 "医管局")
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x9 / 机构
                    :mod (s6x10 / 公立)
                    :mod (s6x11 / 医疗))))
        :ARG1 (s6a4 / and
            :op1 (s6c / consecutive
                :op1 (s6x5 / 受伤-01
                    :ARG0 (s6x21 / 人
                        :quant 110)
                    :aspect performance
                    :temporal (s6x13 / 暴雨))
                :op2 (s6x6 / 送院-00
                    :ARG0 (s6x14 / 人)
                    :aspect performance))
            :op2 (s6x15 / 严重-01
                :ARG0 (s6x16 / 情况
                    :possessor-of (s6x17 / 人
                        :quant 4))
                :aspect state)
            :temporal (s6d / date-entity
                :weekday (s6x12 / 星期五)
                :dayperiod (s6x20 / 下午)))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 录得-01
    :ARG0 (s7o / organization
        :name (s7n / name
            :op1 "天文台"))
    :ARG1 (s7x4 / 雨量
        :quant 158.1
        :unit (s7x5 / 毫米)
        :frequency (s7x3 / 每小时)
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7x11 / 高)
            :ARG3 (s7x12 / 最)
            :range (s7x13 / 以来
                :op1 (s7x14 / 纪录
                    :ARG1-of (s7h2 / have-start-91
                        :ARG2 (s7d2 / date-entity
                            :year 1884))))))
    :aspect performance
    :duration (s7r / range-91
        :ARG1 (s7d3 / date-entity
            :time (s7x7 / 23h00m))
        :ARG2 (s7d4 / date-entity
            :dayperiod (s7x2 / 午夜))
        :temporal (s7d / date-entity
            :weekday (s7x6 / 星期四)
            :dayperiod (s7x16 / 晚))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 影响-01
        :ARG0 (s8x5 / 暴雨)
        :ARG1 (s8c / city
            :name (s8n / name
                :op1 "深圳")
            :ARG0-of (s8x3 / 隔-01
                :ARG1 (s8x16 / 河
                    :quant 1)
                :aspect state))
        :mod (s8x6 / 同样)
        :aspect performance)
    :op2 (s8x7 / 遭遇-01
        :ARG0 (s8x8 / 出入口
            :part (s8s / station
                :name (s8n2 / name
                    :op1 "深圳"
                    :op2 "火车站")
                :ARG0-of (s8x2 / 位于-01
                    :ARG1 (s8c2 / city-district
                        :name (s8n3 / name
                            :op1 "罗湖")))))
        :ARG1 (s8x11 / 浸-01
            :ARG2 (s8x19 / 水)
            :aspect process)
        :mod (s8x12 / 同样)
        :aspect performance
        :cause-of (s8a2 / and
            :op1 (s8x17 / 困-01
                :ARG1 (s8x20 / 人
                    :quant (s8x21 / 约
                        :quant 100))
                :ARG2 (s8x18 / 站内
                    :part s8s)
                :aspect state)
            :op2 (s8x4 / 停驶-00
                :ARG1 (s8x9 / 列车
                    :ARG0-of (s8x10 / 开往-01
                        :ARG1 (s8x15 / 深圳)
                        :ARG2 (s8x13 / 地
                            :mod (s8x14 / 多))))
                :aspect state))))

# ::snt 9
# sentence level graph:
(s9x / 录得-01
    :ARG1 (s9x2 / 降雨量
        :quant 465.5
        :unit (s9x3 / 毫米)
        :duration (s9x4 / 小时
            :quant 12)
        :ARG1-of (s9h / have-degree-91
            :ARG2 (s9x5 / 高)
            :ARG3 (s9x6 / 新)
            :range (s9x7 / 以来
                :op1 (s9x8 / 纪录
                    :ARG2-of (s9e / exist-91
                        :ARG1 (s9x9 / 当地))))))
    :temporal (s9d / date-entity
        :day 8)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c2 / city
        :name (s10n / name
            :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10x2 / 排洪-01
            :aspect activity
            :temporal (s10d2 / date-entity
                :time (s10x8 / 00h15m)))
        :op2 (s10x3 / 加大-01
            :ARG1 (s10x4 / 流量
                :mod (s10x5 / 排洪-01)
                :aspect performance)
            :aspect performance
            :temporal (s10x7 / 后
                :op1 (s10t / temporal-quantity
                    :unit (s10x9 / 小时)
                    :quant 3))))
    :temporal (s10d3 / date-entity
        :weekday (s10w / 星期五)
        :dayperiod (s10x6 / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11n / name
                :op1 "港府"))
        :ARG1 (s11x2 / 排洪-01
            :temporal (s11d / date-entity
                :time (s11x19 / 00h00m))
            :aspect activity)
        :aspect performance
        :temporal (s11d3 / date-entity
            :day 7
            :time (s11x21 / 23h44m)))
    :op2 (s11x3 / 指-02
        :ARG0 (s11x12 / 官员)
        :ARG1 (s11a3 / and
            :op1 (s11x4 / 接获-01
                :ARG0 s11g
                :ARG1 (s11x13 / 通知
                    :source (s11c / city
                        :name (s11n2 / name
                            :op1 "深圳")))
                :temporal (s11x5 / 提早-01
                    :ARG2 (s11t / temporal-quantity
                        :unit (s11x9 / 分钟)
                        :quant 45))
                :aspect performance)
            :op2 (s11x6 / 联络-01
                :ARG0 s11g
                :ARG1 (s11x14 / 部门
                    :mod (s11x15 / 各))
                :ARG2 (s11x7 / 准备-02
                    :ARG0 (s11s / s11x15)
                    :aspect process)
                :aspect performance))
        :aspect state)
    :op3 (s11x8 / 表示-01
        :ARG0 s11g
        :ARG1 (s11e / exist-91
            :ARG1 (s11a2 / and
                :op1 (s11x10 / 浸-01
                    :ARG2 (s11x16 / 水)
                    :aspect process
                    :place (s11x17 / 区
                        :mod (s11x18 / 多)))
                :op2 s11x2)
            :ARG2 (s11x20 / 关系
                :mod (s11x11 / 直接))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / 形容-01
    :ARG0 (s12g / government-organization
        :name (s12n / name
            :op1 "港府"))
    :ARG1 (s12r / 雨势
        :possessor-of (s12l2 / city
            :name (s12n2 / name
                :op1 "香港")))
    :ARG2 (s12e / 遇-01
        :frequency (s12r3 / rate-entity-91
            :ARG1 1
            :ARG3 (s12t / temporal-quantity
                :quant 500
                :unit (s12x3 / 年)))
        :aspect habitual)
    :aspect state
    :ARG1-of (s12h2 / have-reason-91
        :ARG2 (s12h3 / have-value-91
            :ARG1 (s12x4 / 概率
                :mod (s12x6 / 达到-01
                    :ARG1 (s12x8 / 雨势
                        :mod (s12x9 / 如此))
                    :frequency (s12r5 / rate-entity-91
                        :ARG3 (s12t2 / temporal-quantity
                            :quant 1
                            :unit (s12x7 / 年)))))
            :ARG2 (s12r2 / rate-entity-91
                :ARG1 (s12x5 / 千分之二))
            :source (s12x10 / 雨量
                :ARG1-of (s12x11 / 记载-01
                    :aspect performance
                    :temporal (s12x12 / 过往)))
            :ARG2-of (s12h4 / have-reason-91
                :ARG1 (s12x2 / 应对-01
                    :aspect state
                    :ARG1-of (s12x13 / 提早-01
                        :ARG2 (s12x14 / 大幅))
                    :polarity -)))))

# ::snt 13
# sentence level graph:
(s13x / 说-01
    :ARG0 (s13i2 / individual-person
        :name (s13n / name
            :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13n2 / name
                    :op1 "政务司"))
            :ARG3 (s13r / 司长)))
    :ARG1 (s13a2 / and
        :op1 (s13x2 / 大-01
            :ARG0 (s13x17 / 雨势
                :possessor-of (s13x20 / 大雨
                    :mod (s13x15 / 这场))
                :ARG1-of (s13h3 / have-degree-92
                    :ARG2 (s13x14 / 非常)))
            :aspect state)
        :op2 (s13x13 / 提及-01
            :ARG0 (s13x22 / 同事
                :ARG2-of (s13h2 / have-rel-role-91
                    :ARG1 s13i2))
            :ARG1 (s13x23 / 遇-01
                :ARG1 s13x20
                :aspect habitual
                :frequency (s13r2 / rate-entity
                    :ARG1 1
                    :ARG3 (s13t / temporal-quantity
                        :quant 500
                        :unit (s13x12 / 年))))
            :aspect performance
            :mod (s13x5 / 正如))
        :op3 (s13a3 / and
            :op1 (s13x26 / 大-01
                :ARG0 s13x20
                :aspect state)
            :op2 (s13x28 / 突然-01
                :ARG0 s13x20
                :aspect state)
            :ARG2-of (s13h4 / have-reason-91
                :ARG1 (s13x3 / 低-01
                    :ARG0 (s13x16 / 程度
                        :possessor s13x20
                        :mod (s13x18 / 可预测))
                    :aspect state
                    :mod (s13x4 / 很)
                    :ARG2-of (s13h5 / have-reason-91
                        :ARG1 (s13x6 / 预告-01
                            :ARG0 (s13p / person
                                :refer-person 2nd
                                :refer-number plural)
                            :ARG1 s13x20
                            :ARG1-of (s13x7 / 提早-01
                                :ARG2 (s13x8 / 大幅))
                            :example (s13x9 / 应对-01
                                :ARG0 (s13s / s13p)
                                :ARG1 (s13n3 / natural-disaster
                                    :name (s13n4 / name
                                        :op1 "台风"
                                        :op2 "苏拉"))
                                :aspect performance)
                            :polarity -
                            :aspect performance)))))
        :quote s13x)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14m / and
    :snt1 (s14a3 / and
        :op1 (s14x / 宣布-01
            :ARG0 (s14x9 / 政府)
            :ARG1 (s14x4 / 启动-01
                :ARG1 (s14x7 / 状况
                    :mod (s14x8 / 极端))
                :aspect performance)
            :temporal (s14d / date-entity
                :dayperiod (s14x2 / 清晨)
                :time (s14x3 / 05h30m))
            :aspect performance)
        :op2 (s14b / but-91
            :ARG1 (s14x5 / 要求-01
                :ARG0 s14x9
                :ARG1 (s14x6 / 停课-01
                    :ARG0 (s14x10 / 学校
                        :mod (s14x11 / 所有))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14x12 / 呼吁-01
                :ARG0 s14x9
                :ARG1 (s14x47 / 雇主)
                :ARG2 (s14x17 / 参考-01
                    :ARG0 (s14x16 / 雇主)
                    :ARG1 (s14x22 / 情况
                        :possessor-of (s14x23 / 台风))
                    :ARG2 (s14x18 / 作-01
                        :ARG0 s14x16
                        :ARG1 (s14x19 / 安排-01
                            :ARG1 (s14x20 / 工作-01
                                :aspect process)
                            :mod (s14x21 / 弹性)
                            :aspect process)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :op3 (s14x24 / 发-01
            :ARG0 s14x9
            :ARG1 (s14x25 / 指引
                :ARG1-of (s14i3 / identity-91
                    :ARG1 (s14x27 / 要求-02
                        :ARG1 (s14x31 / 雇员
                            :subtraction (s14x32 / 人员
                                :mod (s14x33 / 必要)))
                        :ARG2 (s14x28 / 返回-01
                            :ARG1 (s14x29 / 地点
                                :place-of (s14x26 / 工作-01
                                    :aspect habitual))
                            :aspect performance)
                        :polarity -
                        :aspect state)))
            :aspect performance
            :mod (s14x30 / 另)
            :temporal (s14x48 / 直至
                :op1 (s14d2 / date-entity
                    :time (s14x49 / 许
                        :op1 (s14x50 / 07h00m))
                    :dayperiod (s14x51 / 早上)))))
    :snt2 (s14a4 / and
        :op1 (s14x13 / 解释-01
            :ARG0 (s14x34 / 当局)
            :ARG3 (s14i2 / identity-91
                :ARG1 s14x25
                :ARG2 (s14x36 / 资料
                    :mod (s14x37 / 补充))
                :aspect state)
            :aspect state)
        :op2 (s14x14 / 指-02
            :ARG0 s14x34
            :ARG1 (s14x38 / 行之有效-01
                :ARG0 (s14x39 / 机制)
                :aspect state)
            :aspect state)
        :op3 (s14x15 / 回应-01
            :ARG0 s14x34
            :ARG2 (s14u / umr-unknown
                :ARG2-of (s14h / have-reason-91
                    :ARG1 (s14x35 / 作出-01
                        :ARG1 (s14x45 / 要求-02)
                        :aspect performance
                        :polarity -
                        :temporal (s14x41 / 启动-01
                            :ARG0 s14x34
                            :ARG1 (s14x42 / 情况
                                :mod (s14x43 / 极端))
                            :aspect performance)
                        :manner (s14x44 / 一并))))
            :manner (s14x40 / 正面)
            :polarity -
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a2 / and
    :op1 (s15x / 使用-01
        :ARG1 (s15x6 / 系统
            :mod (s15x8 / 短讯
                :mod (s15x7 / 紧急))
            :ARG1-of (s15x2 / 搭建-01
                :aspect performance
                :manner (s15x12 / 使用-01
                    :ARG1 (s15m / monetary-quantity
                        :unit (s15x3 / 港元)
                        :quant "一亿五千万"))))
        :temporal (s15x4 / 暴雨)
        :polarity -
        :aspect performance)
    :op2 (s15x5 / 说-01
        :ARG0 (s15i3 / individual-person
            :name (s15n2 / name
                :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15g / government-organization
                    :name (s15n / name
                        :op1 "政务司"))
                :ARG3 (s15x9 / 副司长)))
        :ARG1 (s15x10 / 认为-01
            :ARG0 (s15p / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15x28 / 必要-01
                :ARG0 (s15x29 / 告知-01
                    :ARG1 (s15x18 / 情况
                        :mod (s15x19 / 明显
                            :mod (s15x20 / 如此)))
                    :ARG2 (s15x21 / 市民)
                    :instrument s15x6
                    :aspect performance)
                :polarity -
                :aspect state
                :ARG1-of (s15h2 / have-reason-91
                    :ARG2 (s15x11 / 知道-01
                        :ARG0 (s15x25 / 公众
                            :mod (s15x26 / 所有)
                            :mod (s15x27 / 清醒))
                        :ARG1 (s15x23 / 下-05
                            :ARG0 (s15x24 / 暴雨)
                            :aspect performance)
                        :aspect state))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x15)
        (s1x15 :overlap s1x10)
        (s1x15 :after s1x6)
        (s1x15 :after s1x)
        (s1x10 :overlap s1x12)
        (s1x10 :overlap s1x11)
        (present-reference :overlap s1x2)
        (document-creation-time :before s2x4)
        (s2x4 :overlap s2x)
        (s2x :overlap s2x11)
        (s2x :overlap s2x10)
        (s2x4 :overlap s2x6)
        (s3d :contained s3x9)
        (s3x9 :overlap s3x13)
        (s3x13 :overlap s3x17)
        (s2x11 :after s3d)
        (s4x :after s4x5)
        (document-creation-time :overlap s4x2)
        (s4x2 :overlap s4x)
        (s4x :overlap s4x7)
        (s4x7 :overlap s4x8)
        (document-creation-time :before s5x12)
        (s5x12 :contained s5x)
        (s5x12 :overlap s5x14)
        (s5x14 :overlap s5x2)
        (document-creation-time :before s6x)
        (s6x :after s6x2)
        (s6x :after s6x3)
        (document-creation-time :before s6x4)
        (s6x4 :before s6d)
        (s6d :contained s6x5)
        (s6x5 :after s6x6)
        (s6d :contained s6x6)
        (s6d :overlap s6x15)
        (document-creation-time :before s7r)
        (s7r :contained s7x)
        (s7x :before s7h2)
        (document-creation-time :before s8x)
        (s8x :overlap s8x7)
        (s8x7 :overlap s8x17)
        (s8x7 :overlap s8x10)
        (s8x7 :overlap s8x11)
        (s8x10 :overlap s8x4)
        (present-reference :overlap s8x3)
        (present-reference :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :contained s9x)
        (s9x :before s9e)
        (document-creation-time :before s10d3)
        (s10d3 :contained s10x)
        (s10d3 :after s10d2)
        (s10d2 :overlap s10x2)
        (s10d2 :after s10x7)
        (s10x7 :contained s10x3)
        (s10x2 :overlap s10x7)
        (document-creation-time :before s11d3)
        (s11d3 :after s11d)
        (s11d :overlap s11x2)
        (s11d3 :contained s11x)
        (s11x :overlap s11x3)
        (s11d3 :before s11x5)
        (s11x5 :contained s11x4)
        (s11x4 :after s11x6)
        (s11x6 :after s11x7)
        (s11x3 :after s11x8)
        (s11x8 :after s11x10)
        (s11x8 :after s11e)
        (document-creation-time :before s12x)
        (present-reference :overlap s12e)
        (present-reference :overlap s12x6)
        (s12x :overlap s12x11)
        (s12x :before s12x13)
        (s12x13 :before s12x2)
        (document-creation-time :before s13x)
        (s13x :overlap s13x2)
        (s13x :before s13x13)
        (present-reference :overlap s13x23)
        (s13x :overlap s13x26)
        (s13x :overlap s13x28)
        (s13x :overlap s13x3)
        (s13x13 :before s13x9)
        (s13x13 :before s13x7)
        (s13x7 :overlap s13x6)
        (document-creation-time :before s14d)
        (s14d :contained s14x)
        (s14x :after s14x4)
        (s14x :overlap s14x5)
        (s14x5 :after s14x6)
        (s14x5 :overlap s14x12)
        (s14x12 :after s14x17)
        (s14x17 :after s14x18)
        (s14x18 :after s14x20)
        (s14x18 :overlap s14x19)
        (s14d :after s14d2)
        (s14d2 :contained s14x24)
        (s14x24 :overlap s14x27)
        (s14x27 :overlap s14x26)
        (s14x24 :after s14x28)
        (s14x24 :after s14x13)
        (s14x13 :overlap s14x14)
        (s14x14 :overlap s14x38)
        (s14x14 :overlap s14x15)
        (s14x15 :before s14x41)
        (s14x41 :overlap s14x35)
        (s14x35 :overlap s14x45)
        (document-creation-time :before s15x12)
        (s15x12 :overlap s15x2)
        (s15x2 :after s15x4)
        (s15x4 :contained s15x)
        (s15x :after s15x5)
        (s15x5 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (s15x10 :overlap s15x28)
        (s15x28 :overlap s15x29))
    :modal ((root :modal author)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x17)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4x7)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x14)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-negative s6x3)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x15)
        (author :full-affirmative s6x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x17)
        (author :full-affirmative s8x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x3)
        (author :full-affirmative s10x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x6)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x10)
        (author :neutral-affirmative s11e)
        (author :full-affirmative s11x8)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12e)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x11)
        (author :full-negative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x23)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x26)
        (author :full-affirmative s13x28)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x9)
        (author :full-negative s13x6)
        (author :full-affirmative s13x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x20)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x18)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x12)
        (author :full-affirmative s14x26)
        (author :full-affirmative s14x28)
        (author :full-negative s14x27)
        (author :full-affirmative s14x24)
        (author :full-affirmative s14i2)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x38)
        (author :full-affirmative s14x14)
        (author :full-affirmative s14x35)
        (author :full-negative s14x35)
        (author :full-affirmative s14x41)
        (author :full-negative s14x15)
        (root :modal author)
        (s15i3 :full-affirmative s15x11)
        (root :modal author)
        (author :full-affirmative s15x2)
        (author :full-negative s15x)
        (author :full-affirmative s15x29)
        (author :full-negative s15x28)
        (author :full-affirmative s15x23)
        (author :full-affirmative s15x11)
        (s15i3 :full-negative s15x28))
    :coref ((s8c :same-entity s9x9)
        (s8x5 :same-event s13x20)))

### Differences between run 1 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :op1 city; city; city :name name; name; name :op1 "香港"; and :op2 city; city; city :name name; name; name :op1 "深圳"; 出现-01 :ARG0 地; 地 :part and; 启动-01 :ARG0 s1c; s1c ... (2 more)
  you have, the gold does not: and :op1 香港; 香港; and :op2 深圳; 深圳; 出现-01 :place 地; 启动-01 :ARG0 香港; 启动-01 :duration temporal-quantity; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; city; city :name name; name :op1 "香港"; 降-01 :manner 普遍; 降-01 :cause 影响-01; 影响-01 :ARG0 云带; 残留-01 :ARG0 云带 ... (13 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 and; and; and :op1 natural-disaster; natural-disaster :mod 风暴; name :op1 "海葵"; and :op2 云带; 云带 :mod 残留; 残留; 影响-01 :ARG1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区 ... (15 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; 重灾区 :quant 1; 重灾区 :unit 个; 个; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01 ... (1 more)
  you have, the gold does not: and :op1 identity-91; building :mod 邻近; 邻近; 邻近 :op1 地铁站; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect process; and :op4 漂浮-01; and; 漂浮-01 :aspect process
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :op1 巴士; and :op2 电车; and :quant 所有; 所有 :mod 几乎; and :place city; city; city :name name; name :op1 "香港"; temporal-quantity :quant "数" ... (12 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod 巴士; 服务 :mod 电车; 服务 :mod 所有; 服务 :mod 几乎; temporal-quantity :quant 数; 数; and :op2 恢复-01; 直至 :op1 date-entity; date-entity; date-entity :dayperiod 下午; and :op3 需要-02 ... (9 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 发出-01 :ARG1 信号; 信号 :mod and; and :op1 黄色; and :op2 红色; and :op3 黑色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 超过-01 :aspect state
  you have, the gold does not: organization :mod 机构; 机构; 机构 :mod 气象; 发出-01 :ARG1 and; and :op1 信号; 信号 :mod 黄色; and :op2 信号; 信号; 信号 :mod 红色; 信号 :mod 警告; 警告; 信号 :mod 暴雨; 暴雨; and :op3 信号 ... (13 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; identity-91 :ARG1 government-organization; identity-91 ... (12 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :mod 全; 学校 :mod 港; and :op3 上班-01; 上班-01 :aspect performance; and :snt2 and; and :op1 指-02; government-organization :mod 公立; government-organization :mod 医疗; and; and :op1 受伤-01 ... (4 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; range-91 :ARG2 date-entity; range-91 :temporal date-entity; date-entity
  you have, the gold does not: 以来 :op1 纪录-01; 纪录-01; 纪录-01 :temporal date-entity; 录得-01 :temporal 至; 至; 至 :op1 date-entity; 至 :op2 date-entity
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; and :cause 遭遇-01; and; and :op1 困-01; 困-01 ... (14 more)
  you have, the gold does not: city :mod 一河之隔; 一河之隔; station :part 出入口; station :place city-district; and :op3 被困-01; 被困-01; 被困-01 :ARG0 人; 人 :quant 100; 人 :mod 约; 被困-01 :place 内; 内; 内 :op1 station; 被困-01 :aspect performance; and :op4 停驶-00 ... (5 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; 以来 :op1 纪录; 纪录; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; 以来 :op1 纪录-01; 纪录-01; 录得-01 :place 当地; 录得-01 :mod 同样; 同样
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 流量 :aspect performance
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :aspect process; 开始-01 :temporal date-entity; 开始-01 :aspect performance; 排洪-01 :aspect process; 加大-01 :mod 并; 并
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 排洪-01 :aspect activity; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 接获-01 :aspect performance; and :op2 联络-01; 联络-01 :ARG0 government-organization; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15 ... (15 more)
  you have, the gold does not: 排洪-01 :aspect performance; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; and :op4 准备-01; 准备-01; 准备-01 :aspect performance; and :op5 表示-01; 表示-01 :mod 又 ... (13 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 达到-01 :frequency rate-entity-91; rate-entity-91 ... (20 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 概率; 概率 :topic 达到-01; 达到-01 :frequency 每年; 每年; 达到-01 :aspect habitual; 概率 :quant 千分之二 ... (14 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; and :op2 提及-01; 提及-01; 提及-01 :ARG0 同事; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (40 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-degree-92 :ARG1 大-01; and :op2 提及-00; 提及-00; 提及-00 :ARG0 同事; 提及-00 :mod 正如; 提及-00 :aspect performance; and :op3 identity-91; identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd ... (40 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :op2 but-91; but-91 :ARG1 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 要求-01 :aspect performance; 呼吁-01 :ARG0 政府; 参考-01 :ARG0 雇主; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01; 作-01 :ARG0 雇主; 作-01 :ARG1 安排-01; 安排-01 ... (40 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG1 学校; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; 呼吁-01 :mod 只; 只; 情况 :mod 台风; 参考-01 :ARG2 安排; 安排; 安排 :mod 弹性; 安排 :mod 工作 ... (37 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 认为-01 :ARG0 person; person :refer-person 1st; person :refer-number singular; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01 ... (7 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :ARG2 monetary-quantity; monetary-quantity :quant 150000000; 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; 认为-01 :ARG0 我; 我; 我 :refer-person 1st; 我 :refer-number singular; 认为-01 :ARG1 have-reason-91; 必要-01 :ARG1 告知-01; 情况 :mod 如此; 知道-01 :ARG1 下-00 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (present-reference :overlap 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (淹没-01(s3) :overlap 浸泡-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (document-creation-time :before 指-02(s6)); (指-02(s6) :before date-entity(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (document-creation-time :before range-91(s7)) ... (94 more)
  you have, the gold does not: (document-creation-time :before 启动-01(s1)); (启动-01(s1) :overlap 形容-03(s1)); (形容-03(s1) :overlap 遇-01(s1)); (document-creation-time :before 影响-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 降-03(s2)); (影响-01(s2) :overlap 涌入-01(s2)); (author :full-affirmative 降-03(s2)); (香港(s1) :same-entity 香港(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before date-entity(s3)); (identity-91(s3) :overlap 浸泡-01(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 需要-02(s4)); (需要-02(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-02(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (document-creation-time :before date-entity(s6)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 上班-01(s6)); (启动-01(s6) :overlap 指-02(s6)); (受伤-01(s6) :overlap 送院-00(s6)); (受伤-01(s6) :overlap 严重-01(s6)); (document-creation-time :before date-entity(s7)); (date-entity(s7) :contained 录得-01(s7)) ... (100 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity; 遇-01 :frequency temporal-quantity
  you have, the gold does not: 出现-01 :ARG0 多地; 多地; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; natural-disaster; natural-disaster :name name ... (11 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :mod 各; 各; city :part 区; 降-03 :temporal 起; 降-03 :manner 普遍; 降-03 :cause 影响-01; 云带 :mod 残留; 残留; 云带 :source 风暴 ... (12 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; 漂浮-01 :aspect state
  you have, the gold does not: and :op1 identity-91; building :mod 邻近; 邻近; 邻近 :op1 地铁站; building :part 底层; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; and; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至; 直至 :op1 下午 ... (7 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :mod 所有; 服务 :mod 几乎; 服务 :place city; temporal-quantity :quant 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal date-entity; date-entity; date-entity :dayperiod 下午 ... (11 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; 内 :quant 2; 内 :unit 小时; 超过-01 :aspect state
  you have, the gold does not: have-degree-91 :ARG1 黑色; 内 :op1 temporal-quantity; temporal-quantity :quant 2; temporal-quantity; temporal-quantity :unit 小时; 维持-01 :mod 一共; 一共
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港 :mod 全; and :op2 上班-01; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; identity-91 :ARG1 government-organization; identity-91 ... (14 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :mod 全; 学校 :mod 港; and :op3 上班-01; 上班-01 :aspect habitual; and :snt2 指-02; government-organization :mod 公立; government-organization :mod 医疗; and :op1 受伤-01; 受伤-01 :temporal date-entity; 受伤-01 :cause 暴雨 ... (4 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; range-91 :ARG2 date-entity; range-91 :temporal date-entity; date-entity
  you have, the gold does not: 纪录 :temporal date-entity; 录得-01 :temporal 至; 至; 至 :op1 date-entity; 至 :op2 date-entity; date-entity :time 00h00m; 00h00m
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河 :quant 1; 隔-01 :aspect state; and :op2 遭遇-01; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; and :cause 遭遇-01; and; and :op1 困-01; 人 :quant 约 ... (13 more)
  you have, the gold does not: city :mod 一; 一; city :mod 河; city :mod 之; 之; city :mod 隔; 隔; and :op2 have-place-91; have-place-91; have-place-91 :ARG1 station; have-place-91 :ARG2 city-district; have-place-91 :aspect state; and :op3 遭遇-01; station :part 出入口 ... (13 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: 录得-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; 录得-01 :place 当地; 录得-01 :mod 同样; 同样
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 流量 :aspect performance
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :aspect process; 开始-01 :temporal date-entity; 开始-01 :aspect performance; 排洪-01 :aspect process
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 排洪-01 :aspect activity; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; and :op2 联络-01; 联络-01 :ARG0 government-organization; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15; s11x15 ... (17 more)
  you have, the gold does not: 排洪-01 :aspect process; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 通知-01 :aspect performance; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :purpose 准备-01; 准备-01; 准备-01 :aspect process; and :op4 表示-01 ... (15 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 达到-01 :frequency rate-entity-91; rate-entity-91 ... (17 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 概率; 概率 :topic 达到-01; 达到-01 :frequency 每年; 每年; 达到-01 :aspect habitual; 概率 :quant 千分之二 ... (12 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 说-01 :ARG1 and; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (34 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; 说-01 :ARG1 have-reason-91; have-reason-91 :ARG1 提早-01; 提早-01 :polarity -; 提早-01 :manner 应对-01; 应对-01 :ARG1 台风; 台风; 台风 :name name; name :op1 "苏拉"; 提早-01 :mod 大幅; 提早-01 :aspect performance; 大-01 :degree 非常 ... (29 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; but-91 :ARG2 呼吁-01; 呼吁-01 :ARG0 政府; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01; 作-01 :ARG0 雇主; 作-01 :ARG1 安排-01; 安排-01 :ARG1 工作-01 ... (37 more)
  you have, the gold does not: and :snt1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; but-91 :ARG2 and; and :op1 呼吁-01; 情况 :mod 台风; 参考-01 :ARG2 安排-01; 安排-01 :ARG1 工作; 工作 ... (39 more)
Sentence 15: your graph is missing or cannot be read.
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)) ... (105 more)
  you have, the gold does not: (重创-01(s1) :overlap 浸-01(s1)); (重创-01(s1) :overlap 倾泻-01(s1)); (重创-01(s1) :overlap 启动-01(s1)); (重创-01(s1) :overlap 形容-03(s1)); (形容-03(s1) :overlap 遇-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 降-03(s2)); (降-03(s2) :overlap 影响-01(s2)); (降-03(s2) :overlap 涌入-01(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before date-entity(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :overlap identity-91(s3)); (洪水(s2) :same-entity 洪水(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 需要-02(s4)); (需要-02(s4) :overlap 关闭-01(s4)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 恢复-01(s4)); (author :full-affirmative 需要-02(s4)); (city(s2) :same-entity city(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (发出-01(s5) :overlap have-degree-91(s5)); (author :full-affirmative have-degree-91(s5)); (启动-01(s6) :overlap 停课-01(s6)) ... (133 more)

## Practice document 5 (zh-t0017)

The document, one sentence per line: the sentence number, a tab, its words.

1	2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 因 2021 年 军事 政变 和 随后 对 反 政变 抗议 活动 的 暴力 镇压 而 大幅 升级 。
2	截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。
3	一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。
4	截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 160 万 人 在 境内 流离失所 ， 超过 55,000 座 民用 建筑 被 摧毁 。
5	联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。
6	政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。
7	到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。
8	在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。
9	2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。
10	独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 主要 人口 中心 。
11	截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分之二 。
12	2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。
13	2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 联盟 在 该 国 西部 发动 大规模 叛军 攻势 ， 即 1027 行动 ； 在 2023 年 11 月 28 日 之前 ， 该 行动 成功 占领 了 80 个 基地 、 220 个 军政府 阵地 和 几个 城镇 。
14	2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 钦 邦 北部 重新 爆发 冲突 。
15	起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 收复 ）， 并 于 2024 年 1 月 上旬 占领 了 果敢 自治区 首府 老街 。
16	1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :mod (s1y / 也)
        :aspect state
        :ARG1 (s1w / 内战
            :mod (s1cy / country :name (s1cyn / name :op1 "缅甸"))
            :temporal (s1t / 至今 :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1nm / and
            :op1 (s1r / war :name (s1rn / name :op1 "缅甸" :op2 "春季" :op3 "革命"))
            :op2 (s1r2 / war :name (s1rn2 / name :op1 "人民" :op2 "保卫战"))))
    :op2 (s1id / identity-91
        :ARG1 s1w
        :ARG2 (s1x / 内战
            :mod (s1cx / 持续)
            :ARG1-of (s1ac / 伴随-01
                :companion (s1nl / 内乱
                    :mod (s1cm / country :name (s1cmn / name :op1 "缅甸"))
                    :mod (s1cl / 长期))
                :aspect process))
        :aspect state)
    :op3 (s1h / have-cause-91
        :ARG1 (s1up / 升级-02
            :ARG1 s1nl
            :degree (s1dd / 大幅)
            :aspect performance)
        :ARG2 (s1cz / and
            :op1 (s1pz / 政变-01
                :mod (s1jm / 军事)
                :temporal (s1d2 / date-entity :year 2021)
                :aspect performance)
            :op2 (s1rp / 镇压-01
                :ARG1 (s1hy / 活动
                    :mod (s1fa / 反)
                    :mod (s1zb / 政变)
                    :mod (s1kz / 抗议))
                :mod (s1bl / 暴力)
                :temporal (s1sh / 随后)
                :aspect performance))))

# ::snt 2
# sentence level graph:
(s2f / 不战而降-01
    :ARG1 (s2s / 士兵
        :quant (s2q / 数千)
        :unit (s2u / 名)
        :ARG2-of (s2i / include-91
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2u2 / 名)
                :possessor (s2m / military
                    :name (s2mn / name :op1 "缅甸" :op2 "国防军")
                    :mod (s2zq / 政权 :mod (s2gai / 该))))
            :aspect state))
    :temporal (s2jz / 截至 :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3g / 观察家
        :quant 1
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3mj / military :name (s3mjn / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3z / 装备-01
            :ARG1 s3j
            :ARG2 (s3jj / 精良)
            :aspect state)
        :op3 (s3y / 拥有-01
            :ARG1 (s3al / and
                :op1 (s3ally / 盟友 :mod (s3wb / 外部))
                :op2 (s3res / 资源 :mod (s3jjj / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e1 / 估计-01
    :ARG0 (s4un / international-organization :name (s4unn / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4e / exist-91
            :ARG1 (s4cm / country :name (s4cmn / name :op1 "缅甸"))
            :ARG2 (s4p / 人
                :quant 1760万
                :ARG0-of (s4n / 需要-01
                    :ARG1 (s4aid / 援助 :mod (s4rd / 人道))
                    :aspect state))
            :temporal (s4lai / 以来
                :op1 (s4pz / 政变-01
                    :temporal (s4dd2 / date-entity :year 2021 :month 2)
                    :aspect performance))
            :aspect state)
        :op2 (s4l2 / 流离失所-01
            :ARG0 (s4p2 / 人 :quant 160万)
            :place (s4in / 境内)
            :aspect state)
        :op3 (s4d2 / 摧毁-01
            :ARG1 (s4b / 建筑
                :quant (s4q / 55000 :mod (s4c / 超过))
                :unit (s4u / 座)
                :mod (s4mm / 民用))
            :aspect performance))
    :temporal (s4z / 截至 :op1 (s4dd / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5un / international-organization
        :name (s5unn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "UNOCHA"))
    :ARG1 (s5e / 逃往-01
        :ARG0 (s5p / 人 :quant (s5q / 40000 :mod (s5d / 多)))
        :ARG1 (s5nb / 邻国
            :example (s5and / and
                :op1 (s5k / country :name (s5kn / name :op1 "孟加拉"))
                :op2 (s5in / country :name (s5inn / name :op1 "印度"))
                :op3 (s5th / country :name (s5thn / name :op1 "泰国"))))
        :mod (s5y / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6p / and
    :op1 (s6k / 开始-01
        :ARG0 (s6o / 反对派)
        :ARG1 (s6l / 联合-01
            :place (s6z / 周围
                :op1 (s6g / government-organization
                    :name (s6gn / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect performance)
        :temporal (s6lw / 里
            :op1 (s6m / 月
                :quant (s6qq / 几)
                :mod (s6h / 后
                    :op1 (s6pz / 政变-01 :aspect performance))))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG1 (s6jj / 进攻-01
            :ARG1 (s6j / 军政府)
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7d / 大片)
        :mod (s7b / 但)
        :ARG1-of (s7x / 稀少-01
            :ARG0 (s7p / 人口)
            :aspect state))
    :temporal (s7dd / 到
        :op1 (s7y / date-entity :year 2022))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8m / 军政府)
        :place (s8and / and
            :op1 (s8v / 村庄 :mod (s8x / 许多))
            :op2 (s8t / 城镇))
        :aspect performance)
    :ARG1 (s8d / 驱逐-01
        :ARG1 (s8p / 人 :quant (s8q / 数万))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9p / person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9o / government-organization
                :name (s9on / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9t / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG1 (s9c / 控制-01
            :ARG1 (s9d / 镇区
                :quant (s9f / 三分之一 :mod (s9ch / 超过)))
            :mod (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9dt / date-entity :year 2023 :month 2)
    :temporal (s9j / 之际
        :op1 (s9zn / 周年
            :quant 2
            :mod (s9zb / 政变-01 :aspect performance)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :ARG0 (s10ob / 观察员 :mod (s10dl / 独立))
    :ARG1 (s10and / and
        :op1 (s10h / 高-02
            :ARG0 (s10n / 数字 :mod (s10r / 实际))
            :degree (s10d / 得多)
            :aspect state)
        :op2 (s10con / have-concession-91
            :ARG1 (s10c / 控制-01
                :ARG0 (s10mj / military :name (s10mjn / name :op1 "缅军"))
                :ARG1 (s10p / 镇区
                    :quant 72
                    :unit (s10u2 / 个)
                    :part-of (s10w / 镇区
                        :quant 330
                        :unit (s10u / 个)))
                :mod (s10o / 只有)
                :mod (s10re / 仍)
                :aspect state)
            :ARG2 (s10inc / include-91
                :ARG1 (s10cen / 中心
                    :mod (s10all / 所有)
                    :mod (s10main / 主要)
                    :mod (s10pop / 人口))
                :ARG2 (s10t / 镇区 :mod (s10zx / 这些))
                :aspect state)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11k / have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11mj / military :name (s11mjn / name :op1 "缅军"))
        :ARG1 (s11t / 领土
            :quant (s11b / 不到-01 :ARG0 (percentage-entity :value 40))
            :possessor (s11g / 国 :mod (s11gg / 该)))
        :temporal (s11z / 截至 :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect state)
    :ARG2 (s11jz / 坚称-01
        :ARG0 (ta / 他们 :refer-person 3rd :refer-number plural)
        :ARG1 (s11c2 / 控制-01
            :ARG0 (zj / 自己 :refer-person 3rd :refer-number plural)
            :ARG1 (s11f / 乡镇
                :quant (s11q / 三分之二 :mod (s11yue / 约))
                :part-of (s11w / 乡镇
                    :quant 330
                    :unit (s11u / 个)
                    :possessor s11g))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / military
            :name (s12mn / name :op1 "钦兰" :op2 "国防军")
            :place (s12qb / state :name (s12qbn / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :mod (s12dp / 大部分)
            :part-of (s12b / 邦 :mod (s12g / 该)))
        :temporal (s12h / 下半年 :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12l / and
            :op1 (s12c / 地区 :mod (s12cs / 城市))
            :op2 (s12sh / 沿线
                :mod (s12bd / 边境 :mod (s12ind / 印缅))))
        :ARG2 (s12f / 分子
            :quant (s12qs / 少数)
            :mod (s12w / 顽固))
        :mod (s12jj / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13and / and
    :op1 (s13k / 开始-01
        :ARG0 (s13mj / military :name (s13mjn / name :op1 "缅军"))
        :ARG1 (s13m / 面临-01
            :ARG1 (s13q / 问题 :mod (s13rl / 人力))
            :aspect state)
        :temporal (s13d1 / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13p / 普遍-01
        :ARG0 (s13cq / 情况
            :mod (s13and2 / and
                :op1 (s13kx / 开小差-01 :aspect performance)
                :op2 (s13ld / 低落-01
                    :ARG1 (s13sq / 士气)
                    :aspect state)))
        :degree (s13ji / 极为)
        :aspect state)
    :op3 (s13f / 发动-01
        :ARG0 (s13and3 / and
            :op1 (s13pdf / military
                :name (s13pdfn / name :op1 "人民" :op2 "防卫军" :op3 "PDF"))
            :op2 (s13lm / armed-organization
                :name (s13lmn / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13a / 攻势
            :mod (s13lj / 叛军)
            :mod (s13dd / 大规模))
        :place (s13w2 / 西部 :part-of (s13g / 国 :mod (s13gg / 该)))
        :temporal (s13qa / 恰逢)
        :aspect performance)
    :op4 (s13id / identity-91
        :ARG1 s13a
        :ARG2 (s13w / war :name (s13wn / name :op1 "1027" :op2 "行动"))
        :aspect state)
    :op5 (s13o / 占领-01
        :ARG0 (s13xg / 行动 :mod (s13gx / 该))
        :ARG1 (s13b / and
            :op1 (s13bs / 基地 :quant 80 :unit (s13u1 / 个))
            :op2 (s13ji2 / 阵地 :quant 220 :unit (s13u2 / 个) :mod (s13jz / 军政府))
            :op3 (s13cj / 城镇 :quant (s13jj / 几) :unit (s13u3 / 个)))
        :temporal (s13z / 之前
            :op1 (s13dd2 / date-entity :year 2023 :month 11 :day 28))
        :manner (s13cc / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG0 (s14rg / 反攻
        :quant (s14q / 一系列)
        :ARG2-of (s14i / include-91
            :ARG1 (s14and / and
                :op1 (s14w / war
                    :name (s14wn / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14wj / 围困-01
                        :ARG1 (s14c / city
                            :name (s14cn / name :op1 "垒固")
                            :mod (s14sh / 首府 :mod (s14st0 / 州)))
                        :aspect performance))
                :op2 (s14b / 爆发-01
                    :ARG0 (s14bu / 部队
                        :mod (s14f1 / 反)
                        :mod (s14j / 军政府))
                    :ARG1 (s14cf / 冲突)
                    :place (s14and2 / and
                        :op1 (s14sta / state :name (s14stn / name :op1 "若开" :op2 "邦"))
                        :op2 (s14bei / 北部
                            :part-of (s14st2 / state :name (s14st2n / name :op1 "钦" :op2 "邦"))))
                    :mod (s14cz / 重新)
                    :aspect performance))
            :aspect state))
    :temporal (s14dt / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :temporal (s15gw / 攻势
        :source (s15w2 / war :name (s15w2n / name :op1 "1027" :op2 "行动")))
    :op1 (s15s / 夺取-01
        :ARG0 (s15wz / 武装 :mod (s15f / 反) :mod (s15j / 军政府))
        :ARG1 (s15g / city
            :name (s15gn / name :op1 "高林")
            :mod (s15xj / 县级)
            :place (s15r / local-region :name (s15rn / name :op1 "实皆" :op2 "地区")))
        :temporal (s15sx / 上旬 :op1 (s15dd / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s15rc / 收复-01
        :ARG0 (s15ar / 部队 :mod (s15jm / 军政府))
        :ARG1 s15g
        :aspect performance)
    :op3 (s15o / 占领-01
        :ARG1 (s15l / city
            :name (s15ln / name :op1 "老街")
            :mod (s15cap / 首府
                :part-of (s15gu / state :name (s15gun / name :op1 "果敢" :op2 "自治区"))))
        :temporal (s15sx2 / 上旬 :op1 (s15dd2 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 继续-01
        :ARG1 (s16w / war :name (s16wn / name :op1 "1027" :op2 "行动"))
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :place (s16st / 北部
                    :part-of (s16sd / state :name (s16sdn / name :op1 "掸邦")))
                :aspect performance))
        :aspect activity)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :example (s16mh / city :name (s16mhn / name :op1 "谬杭")))
        :ARG1 (s16sh / 手
            :possessor (s16ar / military :name (s16arn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16dd / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1up)
               (s1up :before s1rp)
               (s1d2 :contained s1pz)
               (document-creation-time :before s1d2)
               (document-creation-time :overlap s1c)
               (document-creation-time :overlap s1id)
               (document-creation-time :overlap s1ac)
               (document-creation-time :overlap s1t)
               (s1t :before s1d)
               (document-creation-time :before s2jz)
               (s2jz :contained s2f)
               (s2f :overlap s2i)
               (document-creation-time :before s3w)
               (s3w :overlap s3q)
               (s3w :overlap s3z)
               (s3w :overlap s3y)
               (document-creation-time :before s4e1)
               (document-creation-time :before s4z)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s4lai)
               (s4dd2 :contained s4pz)
               (document-creation-time :before s4dd2)
               (document-creation-time :overlap s4n)
               (document-creation-time :overlap s4l2)
               (s4e1 :before s4d2)
               (document-creation-time :before s5b)
               (s5b :before s5e)
               (document-creation-time :before s6k)
               (s6k :overlap s6l)
               (s6k :overlap s6f)
               (s6k :overlap s6jj)
               (document-creation-time :before s6lw)
               (document-creation-time :before s6pz)
               (document-creation-time :before s7dd)
               (s7dd :contained s7c)
               (s7c :overlap s7x)
               (document-creation-time :before s8c)
               (s8c :before s8a)
               (s8c :after s8d)
               (document-creation-time :before s9dt)
               (s9dt :contained s9a)
               (document-creation-time :before s9j)
               (document-creation-time :before s9zb)
               (s9a :overlap s9l)
               (s9a :overlap s9c)
               (document-creation-time :before s10z)
               (s10z :overlap s10h)
               (s10z :overlap s10c)
               (s10z :overlap s10inc)
               (document-creation-time :before s11z)
               (s11z :contained s11c)
               (s11c :overlap s11jz)
               (s11jz :overlap s11c2)
               (s11c :overlap s11b)
               (document-creation-time :before s12h)
               (s12h :contained s12o)
               (s12o :overlap s12e)
               (document-creation-time :before s13d1)
               (s13d1 :contained s13k)
               (s13k :after s13m)
               (s13k :overlap s13p)
               (s13p :overlap s13kx)
               (s13p :overlap s13ld)
               (s13k :overlap s13f)
               (s13f :overlap s13id)
               (document-creation-time :before s13z)
               (document-creation-time :before s13dd2)
               (s13dd2 :before s13o)
               (document-creation-time :before s14dt)
               (s14dt :contained s14f)
               (s14f :overlap s14i)
               (s14f :overlap s14wj)
               (s14f :overlap s14b)
               (document-creation-time :before s15sx)
               (s15sx :contained s15s)
               (s15s :after s15rc)
               (document-creation-time :before s15sx2)
               (s15sx2 :contained s15o)
               (document-creation-time :before s15gw)
               (document-creation-time :overlap s16c)
               (s16c :before s16t)
               (document-creation-time :overlap s16h)
               (document-creation-time :before s16dd)
               (s16dd :contained s16l))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1id)
            (author :full-affirmative s1up)
            (author :full-affirmative s1pz)
            (author :full-affirmative s1rp)
            (author :full-affirmative s1ac)
            (author :full-affirmative s2f)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3z)
            (author :full-affirmative s3y)
            (author :full-affirmative s4e1)
            (author :full-affirmative s4e)
            (author :full-affirmative s4pz)
            (author :full-affirmative s4n)
            (author :full-affirmative s4l2)
            (author :full-affirmative s4d2)
            (author :full-affirmative s5b)
            (author :full-affirmative s5e)
            (author :full-affirmative s6k)
            (author :full-affirmative s6l)
            (author :full-affirmative s6f)
            (author :full-affirmative s6jj)
            (author :full-affirmative s6pz)
            (author :full-affirmative s7c)
            (author :full-affirmative s7x)
            (author :full-affirmative s8c)
            (author :full-affirmative s8a)
            (author :full-affirmative s8d)
            (author :full-affirmative s9a)
            (author :full-affirmative s9l)
            (author :full-affirmative s9c)
            (author :full-affirmative s9zb)
            (author :full-affirmative s10z)
            (author :full-affirmative s10c)
            (author :full-affirmative s10inc)
            (neutral-affirmative s10h)
            (author :full-affirmative s11c)
            (author :full-affirmative s11jz)
            (author :full-affirmative s11c2)
            (author :full-affirmative s11b)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e)
            (author :full-affirmative s13k)
            (author :full-affirmative s13m)
            (author :full-affirmative s13p)
            (author :full-affirmative s13kx)
            (author :full-affirmative s13ld)
            (author :full-affirmative s13f)
            (author :full-affirmative s13id)
            (author :full-affirmative s13o)
            (author :full-affirmative s14f)
            (author :full-affirmative s14i)
            (author :full-affirmative s14wj)
            (author :full-affirmative s14b)
            (author :full-affirmative s15s)
            (author :full-affirmative s15rc)
            (author :full-affirmative s15o)
            (author :full-affirmative s16c)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s1cy :same-entity s1cm)
            (s1cm :same-entity s4cm)
            (s4cm :same-entity s11g)
            (s11g :same-entity s13g)
            (s1pz :same-event s4pz)
            (s4pz :same-event s6pz)
            (s6pz :same-event s9zb)
            (s2m :same-entity s3mj)
            (s3mj :same-entity s10mj)
            (s10mj :same-entity s11mj)
            (s11mj :same-entity s13mj)
            (s11mj :same-entity ta)
            (ta :same-entity zj)
            (s5un :subset-of s4un)
            (s6o :same-entity s7o)
            (s6j :same-entity s8m)
            (s9d :subset-of s10w)
            (s10w :same-entity s11w)
            (s10w :same-entity s10t)
            (s12qb :same-entity s12b)
            (s12qb :same-entity s14st2)
            (s13w :same-event s13xg)
            (s13w :same-event s15w2)
            (s15w2 :same-event s16w))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :mod (s1m / 缅甸)
            :temporal (s1z / 至今
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1n / and
            :op1 (s1g / 革命
                :mod (s1gm / 缅甸)
                :mod (s1gc / 春季))
            :op2 (s1b / 保卫战
                :mod (s1br / 人民)))
        :mod (s1y / 也)
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1x / 内战
            :quant 1
            :unit (s1u / 场)
            :mod (s1q / 持续)
            :ARG0-of (s1p / 伴随-01
                :ARG1 (s1l / 内乱
                    :mod (s1lm / 缅甸)
                    :mod (s1ll / 长期))
                :aspect state)))
    :op3 (s1h / have-cause-91
        :ARG1 (s1up / 升级-02
            :ARG1 s1l
            :degree (s1dg / 大幅)
            :aspect performance)
        :ARG2 (s1ca / and
            :op1 (s1co / 政变-01
                :mod (s1mi / 军事)
                :temporal (s1dy / date-entity :year 2021)
                :aspect performance)
            :op2 (s1cs / 镇压-01
                :ARG1 (s1ha / 活动
                    :mod (s1hp / 抗议
                        :mod (s1hc / 政变
                            :mod (s1hr / 反))))
                :manner (s1bl / 暴力)
                :temporal (s1sb / 随后)
                :aspect performance))))

# ::snt 2
# sentence level graph:
(s2e / 不战而降-01
    :ARG1 (s2s / 士兵
        :quant 数千
        :unit (s2u / 名)
        :ARG2-of (s2i / include-91
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2u2 / 名)
                :part-of (s2j / military
                    :name (s2n / name :op1 "缅甸" :op2 "国防军")
                    :mod (s2z / 政权
                        :mod (s2gai / 该))))))
    :temporal (s2x / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家
        :quant 1
        :unit (s3g / 群))
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3m / 军队
                :mod (s3mm / 缅军))
            :mod (s3rr / 仍然)
            :aspect state)
        :op2 (s3jz / 精良-01
            :ARG0 s3m
            :aspect state)
        :op3 (s3y / 拥有-01
            :ARG0 s3m
            :ARG1 (s3r / and
                :op1 (s3al / 盟友
                    :mod (s3wa / 外部))
                :op2 (s3ec / 资源
                    :mod (s3ei / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4h / have-91
            :ARG1 (s4m / country
                :name (s4mn / name :op1 "缅甸"))
            :ARG2 (s4p / 人
                :quant 1760万
                :ARG0-of (s4xq / 需要-01
                    :ARG1 (s4y / 援助
                        :mod (s4r / 人道))
                    :aspect state))
            :temporal (s4yi / 以来
                :op1 (s4zh / 政变-01
                    :temporal (s4dt / date-entity :year 2021 :month 2)
                    :aspect performance)))
        :op2 (s4l / 流离失所-01
            :ARG0 (s4q / 人
                :quant 160万
                :place (s4j / 境内))
            :aspect state)
        :op3 (s4b / 摧毁-01
            :ARG1 (s4z / 建筑
                :quant (s4x / 55000
                    :mod (s4c / 超过))
                :unit (s4ux / 座)
                :mod (s4mi / 民用))
            :aspect performance))
    :temporal (s4jj / 截至
        :op1 (s4dd / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5o / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5p / 人
            :quant 4万
            :mod (s5d / 多))
        :ARG1 (s5y / 邻国
            :mod (s5e / 等)
            :example (s5a / and
                :op1 (s5c1 / country
                    :name (s5n1 / name :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n2 / name :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n3 / name :op1 "泰国"))))
        :mod (s5yi / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6k / 开始-01
        :ARG1 (s6l / 联合-03
            :ARG1 (s6o / 反对派)
            :place (s6w / 周围
                :op1 (s6g / government-organization
                    :name (s6gn / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect performance)
        :temporal (s6y / 里
            :op1 (s6q / temporal-quantity
                :quant 几
                :unit (s6m / 月)
                :mod (s6h / 后
                    :op1 (s6c / 政变-01
                        :aspect performance))))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6j / 进攻)
        :goal (s6m2 / 军政府)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7d / 大片)
        :ARG1-of (s7x / 稀少-00
            :ARG1 (s7p / 人口)))
    :temporal (s7dd0 / 到
        :op1 (s7dd / date-entity :year 2022))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8jj / 军政府)
        :aspect performance)
    :ARG1 (s8j / 驱逐-01
        :ARG1 (s8r / 人
            :quant 数万)
        :aspect performance)
    :place (s8v / and
        :op1 (s8vc / 村庄
            :quant 许多)
        :op2 (s8ct / 城镇))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9p / 承认-01
    :ARG0 (s9m / person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9g / government-organization
                :name (s9gn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9s / 失去-01
        :ARG0 s9m
        :ARG1 (s9c / 控制-01
            :mod (s9w / 稳定)
            :ARG1 (s9t / 镇区
                :quant (s9x / 三分之一
                    :mod (s9cz / 超过)))
            :aspect state)
        :aspect performance)
    :temporal (s9j / 之际
        :op1 (s9d / date-entity :year 2023 :month 2)
        :op2 (s9y / 周年
            :quant 2
            :mod (s9py / 政变)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10g / 高-02
            :ARG0 (s10n / 数字
                :mod (s10r / 实际))
            :mod (s10k / 可能)
            :degree (s10m / 得多)
            :aspect state)
        :op2 (s10h / have-concession-91
            :ARG1 (s10c / 控制-01
                :ARG0 (s10j / 缅军)
                :ARG1 (s10z / 镇区
                    :quant 72
                    :unit (s10u / 个)
                    :part-of (s10x / 镇区
                        :quant 330
                        :unit (s10u2 / 个)))
                :mod (s10y / 仍)
                :aspect state)
            :ARG2 (s10i / include-91
                :ARG1 (s10wa / 中心
                    :mod (s10wb / 主要)
                    :mod (s10wc / 人口)
                    :quant (s10wd / 所有))
                :ARG2 (s10e / 镇区
                    :mod (s10f / 这些))))))

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11gm / 缅军)
        :ARG1 (s11t / 领土
            :quant (s11b / 不到-01
                :ARG0 (s11pe / percentage-entity :value 40))
            :part-of (s11g / 国
                :mod (s11ga / 该)))
        :temporal (s11j2 / 截至
            :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect performance)
    :ARG2 (s11j / 坚称-01
        :ARG0 (s11ta / 他们
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s11k / 控制-01
            :ARG0 (s11zj / 自己
                :refer-person 3rd
                :refer-number plural)
            :ARG1 (s11f / 三分之二
                :mod (s11y / 约)
                :part-of (s11z / 乡镇
                    :quant 330
                    :unit (s11u / 个)
                    :part-of s11g))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12z / 占领-01
        :ARG0 (s12m / military
            :name (s12mn / name :op1 "钦兰" :op2 "国防军")
            :place (s12s / state
                :name (s12sn / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :mod (s12dm / 大部分)
            :part-of (s12g / 邦
                :mod (s12ga / 该)))
        :temporal (s12x / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12an / and
            :op1 (s12cz / 地区
                :mod (s12cy / 城市))
            :op2 (s12bd / 沿线
                :mod (s12bi / 边境
                    :mod (s12ii / 印缅))))
        :ARG2 (s12f / 分子
            :quant 少数
            :mod (s12fi / 顽固))
        :mod (s12jin / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 开始-01
        :ARG0 (s13mm / 缅军)
        :ARG1 (s13m / 面临-01
            :ARG0 s13mm
            :ARG1 (s13q / 问题
                :mod (s13r / 人力))
            :aspect state)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13p / 普遍-01
        :ARG0 (s13qing / 情况
            :topic (s13and / and
                :op1 (s13kx / 开小差-00)
                :op2 (s13sq / 士气
                    :ARG1-of (s13dl / 低落-00))))
        :degree (s13j / 极为)
        :aspect state)
    :op3 (s13fa / 发动-01
        :ARG0 (s13b / and
            :op1 (s13pd / military
                :name (s13pn / name :op1 "人民" :op2 "防卫军"))
            :op2 (s13lm / armed-organization
                :name (s13ln / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13x / identity-91
            :ARG1 (s13g / 攻势
                :mod (s13bl / 叛军)
                :mod (s13dm / 大规模))
            :ARG2 (s13war / war
                :name (s13wn / name :op1 "1027" :op2 "行动")))
        :place (s13w / 西部
            :part-of (s13gu / 国
                :mod (s13gg / 该)))
        :aspect performance)
    :op4 (s13zh / 占领-01
        :ARG0 s13war
        :ARG1 (s13and3 / and
            :op1 (s13jd / 基地
                :quant 80
                :unit (s13u1 / 个))
            :op2 (s13jz / 阵地
                :quant 220
                :unit (s13u2 / 个)
                :mod (s13jf / 军政府))
            :op3 (s13cz / 城镇
                :quant 几
                :unit (s13u3 / 个)))
        :manner (s13cg / 成功)
        :temporal (s13bf / 之前
            :op1 (s13dd / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14e / 发生-01
    :ARG1 (s14fg / 反攻-01
        :quant 一系列
        :ARG2-of (s14i / include-91
            :ARG1 (s14a / and
                :op1 (s14w / war
                    :name (s14wn / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14g / 围困-01
                        :ARG1 (s14lg / city
                            :name (s14ln / name :op1 "垒固")
                            :mod (s14zh / 州)
                            :mod (s14sf / 首府))
                        :aspect performance))
                :op2 (s14c / 爆发-01
                    :ARG0 (s14bd / 部队
                        :mod (s14jz / 军政府)
                        :mod (s14fq / 反))
                    :ARG1 (s14ch / 冲突)
                    :mod (s14cx / 重新)
                    :place (s14ph / and
                        :op1 (s14ry / state
                            :name (s14rn / name :op1 "若开" :op2 "邦"))
                        :op2 (s14qb / 北部
                            :part-of (s14qi / state
                                :name (s14qn / name :op1 "钦" :op2 "邦"))))
                    :aspect performance)))
        :aspect performance)
    :temporal (s14ph2 / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15n / 夺取-01
        :ARG0 (s15wz / 武装
            :mod (s15fj / 军政府)
            :mod (s15fan / 反))
        :ARG1 (s15g / city
            :name (s15gn / name :op1 "高林")
            :mod (s15xj / 县级)
            :part-of (s15sr / local-region
                :name (s15srn / name :op1 "实皆" :op2 "地区")))
        :temporal (s15xq / 之下
            :op1 (s15gq / 攻势
                :source (s15w / war
                    :name (s15wn / name :op1 "1027" :op2 "行动")))
            :op2 (s15d1 / date-entity :year 2023 :month 11 :mod (s15sx / 上旬)))
        :aspect performance)
    :op2 (s15f / 收复-01
        :ARG0 (s15jb / 部队
            :mod (s15jz / 军政府))
        :ARG1 s15g
        :temporal (s15hh / 后
            :op1 s15n)
        :aspect performance)
    :op3 (s15p / 占领-01
        :ARG0 s15wz
        :ARG1 (s15lz / city
            :name (s15ln / name :op1 "老街")
            :mod (s15sj / 首府
                :part-of (s15zz / local-region
                    :name (s15zzn / name :op1 "果敢" :op2 "自治区"))))
        :temporal (s15d2 / date-entity :year 2024 :month 1 :mod (s15sx2 / 上旬))
        :mod (s15bing / 并)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 继续-01
        :ARG1 (s16j / 进行-02
            :ARG1 (s16w / war
                :name (s16wn / name :op1 "1027" :op2 "行动"))
            :aspect activity)
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :place (s16b / 北部
                    :part-of (s16sb / state
                        :name (s16sn / name :op1 "掸邦")))
                :aspect performance))
        :aspect activity)
    :op2 (s16l / 落入-01
        :ARG0 (s16yy / 地区
            :example (s16mh / human-settlement
                :name (s16mn / name :op1 "谬杭"))
            :mod (s16dd / 等))
        :ARG1 (s16y / 手
            :possessor (s16ar / military
                :name (s16arn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16d / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
               (s1c :overlap s1p)
               (document-creation-time :before s1dy)
               (s1dy :contained s1co)
               (s1up :before s1co)
               (s1co :overlap s1cs)
               (document-creation-time :overlap s1z)
               (document-creation-time :before s2x)
               (s2d :contained s2e)
               (document-creation-time :before s2d)
               (document-creation-time :before s3w)
               (s3w :overlap s3q)
               (s3w :overlap s3jz)
               (s3w :overlap s3y)
               (document-creation-time :before s4jj)
               (s4dd :contained s4e)
               (document-creation-time :before s4dd)
               (s4dt :contained s4zh)
               (document-creation-time :before s4dt)
               (s4e :overlap s4xq)
               (s4e :overlap s4l)
               (s4e :before s4b)
               (document-creation-time :before s4yi)
               (document-creation-time :before s5b)
               (s5b :overlap s5f)
               (document-creation-time :before s6k)
               (s6k :before s6c)
               (s6k :overlap s6f)
               (s6k :overlap s6l)
               (document-creation-time :before s7c)
               (s7dd :contained s7c)
               (document-creation-time :before s7dd)
               (document-creation-time :before s8c)
               (s8c :before s8a)
               (s8c :after s8j)
               (s9d :contained s9p)
               (document-creation-time :before s9d)
               (s9p :before s9s)
               (s9s :overlap s9c)
               (document-creation-time :before s10p)
               (s10p :overlap s10g)
               (s10p :overlap s10c)
               (s11d :contained s11c)
               (document-creation-time :before s11d)
               (s11c :overlap s11j)
               (s11j :overlap s11k)
               (s12x :contained s12z)
               (document-creation-time :before s12x)
               (s13d :contained s13k)
               (document-creation-time :before s13d)
               (s13k :overlap s13m)
               (s13k :overlap s13p)
               (s13k :overlap s13fa)
               (s13fa :after s13zh)
               (document-creation-time :before s13dd)
               (s14ph2 :contained s14e)
               (document-creation-time :before s14ph2)
               (s14e :overlap s14fg)
               (s14e :overlap s14c)
               (s14e :overlap s14g)
               (document-creation-time :before s15n)
               (s15n :after s15p)
               (s15n :after s15f)
               (document-creation-time :overlap s16c)
               (s16c :before s16t)
               (s16c :overlap s16j)
               (s16d :contained s16l)
               (document-creation-time :before s16d))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1p)
            (author :full-affirmative s1up)
            (author :full-affirmative s1co)
            (author :full-affirmative s1cs)
            (author :full-affirmative s2e)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3jz)
            (author :full-affirmative s3y)
            (author :full-affirmative s4e)
            (author :full-affirmative s4zh)
            (author :full-affirmative s4xq)
            (author :full-affirmative s4l)
            (author :full-affirmative s4b)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s6k)
            (author :full-affirmative s6c)
            (author :full-affirmative s6f)
            (author :full-affirmative s6l)
            (author :full-affirmative s7c)
            (author :full-affirmative s8c)
            (author :full-affirmative s8a)
            (author :full-affirmative s8j)
            (author :full-affirmative s9p)
            (author :full-affirmative s9s)
            (author :full-affirmative s9c)
            (author :full-affirmative s10p)
            (author :neutral-affirmative s10g)
            (author :full-affirmative s10c)
            (author :full-affirmative s11c)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k)
            (author :full-affirmative s12z)
            (author :full-affirmative s13k)
            (author :full-affirmative s13m)
            (author :full-affirmative s13p)
            (author :full-affirmative s13fa)
            (author :full-affirmative s13zh)
            (author :full-affirmative s14e)
            (author :full-affirmative s14fg)
            (author :full-affirmative s14c)
            (author :full-affirmative s14g)
            (author :full-affirmative s15n)
            (author :full-affirmative s15f)
            (author :full-affirmative s15p)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s1co :same-event s4zh)
            (s1co :same-event s6c)
            (s1m :same-entity s4m)
            (s4u :same-entity s5o)
            (s3m :same-entity s10j)
            (s10j :same-entity s11gm)
            (s11gm :same-entity s13mm)
            (s6o :same-entity s7o)
            (s6m2 :same-entity s8jj)
            (s8jj :same-entity s13jf)
            (s13war :same-entity s15w)
            (s15w :same-entity s16w))
)

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1w / war
            :name (s1n4 / name
                :op1 "缅甸"
                :op2 "内战")
            :ARG1-of (s1x10 / 称为-01
                :ARG2 (s1a2 / and
                    :op1 (s1x19 / 缅甸春季革命)
                    :op2 (s1x4 / 人民保卫战))
                :aspect state
                :mod (s1x / 也))
            :temporal (s1x7 / 至今-01
                :op1 (s1d / date-entity
                    :year 2021)))
        :ARG2 (s1x2 / 内战
            :ARG0-of (s1x3 / 持续-01
                :aspect activity)
            :unit (s1x8 / 场)
            :quant 1
            :ARG1-of (s1x5 / 伴随-01
                :ARG0 (s1x14 / 内乱
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "缅甸"))
                    :mod (s1x17 / 长期))
                :aspect activity)))
    :ARG2 (s1h / have-cause-91
        :ARG1 (s1x24 / 升级-02
            :ARG0 (s1x18 / 内乱
                :place (s1c2 / country
                    :name (s1n2 / name
                        :op1 "缅甸")))
            :extent (s1x25 / 大幅)
            :aspect performance)
        :ARG2 (s1a5 / and
            :op1 (s1x15 / 政变-01
                :mod (s1x16 / 军事)
                :year 2021
                :aspect performance)
            :op2 (s1x11 / 镇压-01
                :ARG1 (s1x13 / 活动
                    :mod (s1x21 / 抗议)
                    :topic (s1x26 / 反政变))
                :manner (s1x12 / 暴力)
                :aspect performance
                :mod (s1x9 / 随后)))))

# ::snt 2
# sentence level graph:
(s2x / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2x2 / 士兵
            :unit (s2x3 / 名)
            :quant (s2x4 / 数千))
        :op2 (s2h / have-org-role-91
            :ARG1 (s2o / organization
                :name (s2n / name
                    :op1 "缅甸"
                    :op2 "国防军")
                :possessor-of (s2x9 / 政权
                    :mod (s2x6 / 该
                        :refer-person 3rd
                        :refer-number singular)))
            :ARG2 (s2x8 / 将军
                :quant 6
                :unit (s2x7 / 名)))
        :mod (s2x5 / 包括))
    :aspect performance
    :temporal (s2x11 / 截至
        :op1 (s2d2 / date-entity
            :year 2024
            :month 2)))

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3x2 / 观察家
        :unit (s3x3 / 群)
        :quant 1)
    :ARG1 (s3a / and
        :op1 (s3a3 / and
            :op1 (s3x13 / 强大-01
                :ARG0 (s3x5 / 军队
                    :part (s3m2 / military
                        :name (s3n2 / name
                            :op1 "缅军")))
                :aspect state)
            :op2 (s3x14 / 精良-01
                :ARG0-of (s3x15 / 装备)
                :aspect state)
            :mod (s3x4 / 仍然))
        :op2 (s3h2 / have-91
            :ARG0 s3x5
            :ARG1 (s3a2 / and
                :op1 (s3x8 / 盟友
                    :mod (s3x9 / 外部))
                :op2 (s3x10 / 资源
                    :mod (s3x11 / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 估计-01
    :ARG0 (s4i2 / international-organization
        :name (s4n / name
            :op1 "联合国"
            :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x2 / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4x20 / 1760万)
                :unit (s4x21 / 人))
            :ARG1 (s4x11 / 援助
                :mod (s4x12 / 人道))
            :aspect state)
        :op2 (s4x3 / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4x9 / 160万)
                :unit (s4x10 / 人))
            :place (s4x15 / 境内)
            :aspect state)
        :op3 (s4x4 / 摧毁-01
            :ARG1 (s4x16 / 建筑
                :mod (s4x17 / 民用)
                :unit (s4x18 / 座)
                :quant (s4x5 / 55000
                    :mod (s4x6 / 超过)))
            :aspect performance))
    :temporal (s4x7 / 自
        :time (s4d / date-entity
            :year 2021
            :month 2)
        :temporal-of (s4x8 / 政变-01))
    :temporal (s4x19 / 截至
        :time (s4d2 / date-entity
            :year 2023
            :month 3))
    :aspect performance
    :place (s4c2 / country
        :name (s4n2 / name
            :op1 "缅甸")))

# ::snt 5
# sentence level graph:
(s5x / 表示-01
    :ARG0 (s5i2 / international-organization
        :name (s5n / name
            :op1 "联合国"
            :op2 "人道"
            :op3 "事务"
            :op4 "协调"
            :op5 "厅"
            :op6 "（"
            :op7 "UNOCHA"
            :op8 "）"))
    :ARG1 (s5x2 / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5x4 / 4万多)
            :unit (s5x3 / 人)
            :mod (s5x6 / 已)
            :aspect performance)
        :ARG1 (s5x5 / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5n2 / name
                        :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name
                        :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name
                        :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6x11 / 联合-01
        :ARG0 (s6x2 / 反对派)
        :place (s6g / government-organization
            :name (s6n / name
                :op1 "民族"
                :op2 "团结"
                :op3 "政府")
            :mod (s6x6 / 周围))
        :ARG1-of (s6x13 / 开始-01
            :aspect performance)
        :aspect activity)
    :op2 (s6x14 / 发起-01
        :ARG0 s6x2
        :ARG1 (s6x15 / 进攻-01
            :ARG1 (s6x16 / 军政府)
            :aspect performance)
        :aspect performance)
    :duration (s6t / temporal-quantity
        :temporal (s6x7 / 后
            :op1 (s6x8 / 政变-01))
        :mod (s6x9 / 里)
        :quant (s6x10 / 几)
        :unit (s6x12 / 个月)))

# ::snt 7
# sentence level graph:
(s7x / 控制-01
    :ARG0 (s7x2 / 反对派)
    :ARG1 (s7x3 / 领土
        :mod (s7b / but-91
            :op1 (s7x7 / 大片)
            :op2 (s7x8 / 稀少-01
                :ARG0-of (s7x9 / 人口))))
    :aspect performance
    :temporal (s7x4 / 到
        :op1 (s7d / date-entity
            :year 2022)))

# ::snt 8
# sentence level graph:
(s8x / 导致-01
    :ARG1 (s8x2 / 袭击-01
        :ARG0 (s8x9 / 军政府)
        :place (s8a / and
            :op1 (s8x4 / 村庄)
            :op2 (s8x5 / 城镇)
            :quant (s8x3 / 许多))
        :aspect performance)
    :ARG2 (s8x6 / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8x10 / 数万)
            :unit (s8x11 / 人))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 承认-01
    :ARG0 (s9i / individual-person
        :name (s9n / name
            :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9o / organization
                :name (s9n2 / name
                    :op1 "国家"
                    :op2 "行政"
                    :op3 "委员会"))
            :ARG3 (s9x2 / 主席)))
    :ARG1 (s9x6 / 失去-01
        :ARG1 (s9x3 / 控制-01
            :ARG1 (s9x7 / 镇区
                :quant (s9x11 / 三分之一
                    :mod (s9x12 / 超过)))
            :aspect performance
            :manner (s9x5 / 稳定))
        :aspect performance)
    :temporal (s9d / date-entity
        :year 2023
        :month 2
        :temporal-of (s9x8 / 政变-01
            :quant 2
            :unit (s9x13 / 周年)
            :mod (s9x4 / 际)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 观察员
        :mod (s10x3 / 独立))
    :ARG1 (s10a / and
        :op1 (s10x4 / 高-02
            :ARG1 (s10x5 / 数字
                :mod (s10x6 / 实际))
            :degree (s10x9 / 得多)
            :aspect state
            :mod (s10x8 / 要)
            :mod (s10x7 / 可能))
        :op2 (s10x10 / 控制-01
            :ARG0 (s10x11 / 缅军)
            :ARG1 (s10x12 / 镇区
                :quant 72
                :unit (s10x13 / 个)
                :mod (s10x16 / 只有)
                :part (s10i2 / implicit-argument
                    :quant 330
                    :unit (s10x14 / 个)))
            :concession (s10x17 / 包括-01
                :ARG1 (s10x18 / 镇区
                    :quant (s10x19 / 这些))
                :ARG2 (s10x20 / 中心
                    :quant (s10x21 / 所有)
                    :mod (s10x22 / 主要)
                    :mod (s10x23 / 人口))
                :aspect state)
            :aspect activity
            :mod (s10x15 / 仍))))

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11x / 控制-01
        :ARG0 (s11x4 / 缅军)
        :ARG1 (s11x10 / 领土
            :quant (s11x11 / 不到-01
                :ARG0 (s11p / percentage-entity
                    :value 40))
            :possessor-of (s11x12 / 该国
                :refer-number singular))
        :aspect performance
        :temporal (s11x9 / 截至
            :op1 (s11d2 / date-entity
                :year 2023
                :month 10)))
    :ARG2 (s11x2 / 坚称-01
        :ARG0 (s11p2 / person
            :refer-person 3rd
            :refer-number plural
            :mod (s11x7 / 自己))
        :ARG1 (s11x3 / 控制-02
            :ARG1 (s11x5 / 乡镇
                :unit (s11x13 / 个)
                :possessor s11x12
                :quant (s11x6 / 三分之二
                    :ratio-of 330))
            :aspect activity)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name
                :op1 "钦兰"
                :op2 "国防军")
            :possessor-of (s12x4 / 钦邦))
        :ARG1 (s12x5 / 地区
            :quant (s12x6 / 大部分)
            :possessor-of (s12x7 / 该邦
                :refer-number singular))
        :temporal (s12x17 / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12x14 / 分子
            :mod (s12x15 / 顽固)
            :quant (s12x16 / 少数))
        :place (s12a2 / and
            :op1 (s12x3 / 城市
                :mod (s12x8 / 地区))
            :op2 (s12x11 / 边境
                :mod (s12x13 / 沿线)
                :possessor-of (s12c2 / country-region
                    :name (s12n3 / name
                        :op1 "印缅"))))
        :aspect state
        :mod (s12x2 / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13a2 / and
        :op1 (s13x / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name
                    :op1 "缅军"))
            :ARG1 (s13x2 / 问题
                :mod (s13x3 / 人力))
            :ARG1-of (s13x4 / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity
                :year 2023
                :month 10)
            :aspect state)
        :op2 (s13x5 / 普遍-01
            :degree (s13x6 / 极为)
            :ARG0-of (s13x7 / 情况
                :mod (s13a3 / and
                    :op1 (s13x8 / 开小差-00)
                    :op2 (s13x9 / 低落-01
                        :ARG0 (s13x10 / 士气))))
            :aspect state)
        :temporal (s13x29 / 恰逢
            :op1 (s13x11 / 发动-01
                :ARG0 (s13a4 / and
                    :op1 (s13m3 / military
                        :name (s13n4 / name
                            :op1 "人民"
                            :op2 "防卫军"
                            :op3 "PDF"))
                    :op2 (s13m2 / military
                        :name (s13n3 / name
                            :op1 "三兄弟"
                            :op2 "联盟")))
                :ARG1 (s13x15 / 攻势
                    :mod (s13x16 / 大规模)
                    :mod (s13x30 / 叛军)
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13w / war
                            :name (s13n2 / name
                                :op1 "1027"
                                :op2 "行动"))))
                :aspect activity
                :place (s13x13 / 该国
                    :part-of (s13x14 / 西部)
                    :refer-number singular))))
    :op2 (s13x17 / 占领-01
        :ARG1 (s13a5 / and
            :op1 (s13x23 / 基地
                :quant 80
                :unit (s13x24 / 个))
            :op2 (s13x21 / 阵地
                :quant 220
                :unit (s13x22 / 个)
                :possessor-of (s13x28 / 军政府))
            :op3 (s13x25 / 城镇
                :unit (s13x26 / 个)
                :quant (s13x27 / 几)))
        :duration (s13x18 / 行动
            :mod (s13x19 / 该
                :refer-number singular))
        :manner (s13x20 / 成功)
        :temporal (s13x12 / 之前
            :op1 (s13d3 / date-entity
                :year 2023
                :month 11
                :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 发生-01
    :ARG1 (s14a / 反攻
        :quant (s14x4 / 一系列)
        :place (s14a3 / and
            :op1 (s14m2 / military
                :name (s14n5 / name
                    :op1 "若开"
                    :op2 "邦"))
            :op2 (s14s2 / state
                :name (s14n6 / name
                    :op1 "钦"
                    :op2 "邦")))
        :ARG1-of (s14h / have-example-91
            :ARG2 (s14a2 / and
                :op1 (s14w / war
                    :name (s14n4 / name
                        :op1 "1111"
                        :op2 "行动")
                    :place (s14c / city
                        :name (s14n2 / name
                            :op1 "垒固")
                        :mod (s14x8 / 首府)
                        :part (s14s3 / state
                            :name (s14n7 / name
                                :op1 "围困"
                                :op2 "州"))))
                :op2 (s14x2 / 爆发-01
                    :ARG0 (s14x6 / 部队
                        :mod (s14x7 / 反军政府))
                    :ARG1 (s14x5 / 冲突)
                    :aspect performance
                    :ARG0-of (s14x3 / 重新-01)))))
    :aspect performance
    :temporal (s14d / date-entity
        :year 2023
        :month (s14a4 / and
            :op1 10
            :op2 11)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 夺取-01
        :ARG0 (s15m / military
            :name (s15n4 / name
                :op1 "反"
                :op2 "军政府"
                :op3 "武装"))
        :ARG1 (s15l / 城镇
            :name (s15n / name
                :op1 "高林")
            :place (s15d / 地区
                :name (s15x4 / 实皆))
            :level (s15x3 / 县级)
            :ARG1-of (s15x5 / 收复-01
                :ARG0 (s15x7 / 部队
                    :possessor-of (s15m2 / military
                        :name (s15n2 / name
                            :op1 "军政府")))
                :temporal (s15x6 / 后)))
        :temporal (s15t / date-entity
            :year 2023
            :month 11
            :part-of (s15x8 / 上旬))
        :aspect performance
        :start (s15o / 攻势
            :mod (s15w / war
                :name (s15n5 / name
                    :op1 "1027"
                    :op2 "行动"))
            :mod (s15x9 / 起自)))
    :op2 (s15x2 / 占领-01
        :ARG1 (s15c / 首府
            :name (s15n3 / name
                :op1 "老街")
            :place (s15z / 自治区
                :name (s15x10 / 果敢)))
        :time (s15t2 / date-entity
            :year 2024
            :month 1
            :part-of (s15x11 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name
                :op1 "1027"
                :op2 "行动"))
        :aspect activity
        :ARG1-of (s16x3 / 继续-01)
        :temporal (s16x8 / 后
            :op1 (s16x9 / 停火-01
                :aspect performance)
            :place (s16x5 / 掸邦
                :part (s16x6 / 北部))))
    :op2 (s16x7 / 落入-01
        :ARG0 (s16x13 / 地区
            :example (s16c3 / county
                :name (s16n2 / name
                    :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name
                :op1 "若开"
                :op2 "军部队"))
        :time (s16d / date-entity
            :year 2024
            :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i2)
        (document-creation-time :before s1x15)
        (s1x15 :after s1x11)
        (document-creation-time :overlap s2x)
        (document-creation-time :before s3x)
        (document-creation-time :overlap s3x13)
        (document-creation-time :overlap s3x14)
        (document-creation-time :before s4x)
        (document-creation-time :before s4x2)
        (document-creation-time :before s4x3)
        (document-creation-time :before s4x4)
        (document-creation-time :before s5x)
        (document-creation-time :before s5x2)
        (document-creation-time :before s7x)
        (document-creation-time :before s8x)
        (document-creation-time :before s8x2)
        (document-creation-time :before s8x6)
        (s8x2 :after s8x6)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x6)
        (s6x13 :before s9x8)
        (document-creation-time :before s10x)
        (document-creation-time :overlap s10x4)
        (document-creation-time :overlap s10x17)
        (document-creation-time :before s11x2)
        (document-creation-time :before s11x)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x8)
        (document-creation-time :before s13x)
        (document-creation-time :before s13x5)
        (document-creation-time :before s13x11)
        (document-creation-time :before s13x17)
        (s13d :after s13x17)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x2)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x2)
        (s15x :after s15x2)
        (document-creation-time :before s16x2)
        (document-creation-time :before s16x7)
        (s15x2 :after s16x7))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x21)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x5)
        (root :modal author)
        (author :full-negative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :neutral-affirmative s10x4)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x10)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x3)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x8)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x5)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x17)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x2)
        (root :modal author)
        (author :full-affirmative s16x2)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x9))
    :coref ((s6x2 :same-entity s7x2)
        (s8x9 :same-entity s6x16)
        (s4c2 :same-entity s11x9)
        (s4c2 :same-entity s11x12)
        (s11p2 :subset-of s11x7)))

### Differences between run 1 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战; 持续-01; 持续-01 :aspect activity ... (16 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :mod country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 war; name :op2 "春季"; name :op3 "革命"; and :op2 war; war; war :name name; name :op1 "人民"; name :op2 "保卫战" ... (22 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括; 包括
  you have, the gold does not: 不战而降-01 :ARG1 士兵; include-91 :ARG2 士兵; include-91; include-91 :ARG1 将军; 将军 :possessor military; military; military :name name; military :mod 政权; include-91 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; and :op2 装备-01; 装备-01; 装备-01 :ARG1 军队; 装备-01 :ARG2 精良; 精良; 装备-01 :aspect state; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人; 估计-01 :temporal 自; 自; 自 :time date-entity ... (3 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 country; exist-91 :ARG2 人; 人 :quant 1760万; 需要-01 :ARG0 人; exist-91 :temporal 以来; 以来; 以来 :op1 政变-01; 政变-01 :temporal date-entity; 政变-01 :aspect performance; exist-91 :aspect state; 流离失所-01 :ARG0 人; 人 :quant 160万 ... (1 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: name :op6 "UNOCHA"; 逃往-01 :ARG0 人; 人 :quant 40000; 40000; 40000 :mod 多; 多; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 联合-01 :aspect activity; consecutive :op2 发起-01; 发起-01 :ARG0 反对派; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; temporal-quantity :mod 里; temporal-quantity :quant 几; temporal-quantity :unit 个月 ... (1 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG0 反对派; 联合-01 :place 周围; 周围 :op1 government-organization; 联合-01 :aspect performance; 开始-01 :temporal 里; 里 :op1 月; 月; 月 :quant 几; 月 :mod 后; 政变-01 :aspect performance; and :op2 发起-01
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :aspect performance
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 但; 但; 稀少-01 :ARG1 领土; 稀少-01 :ARG0 人口; 稀少-01 :aspect state; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 村庄 :mod 许多; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: 承认-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 organization; organization; organization :name name; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: 承认-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际; 之际 :op1 周年; 周年 :quant 2; 周年 :mod 政变-01 ... (1 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 高-02 :ARG1 数字; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330; implicit-argument :unit 个; 控制-01 :concession 包括-01 ... (7 more)
  you have, the gold does not: 高-02 :ARG0 数字; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :part 镇区; 镇区 :quant 330; 镇区 :unit 个; 控制-01 :mod 只有; 控制-01 :aspect state ... (9 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 不到-01 :ARG0 percentage-entity; percentage-entity; percentage-entity :value 40; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己 ... (7 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 不到-01 :ARG0 None; None; None :value 40; 领土 :possessor 国; 国; 国 :mod 该; 该; 控制-01 :aspect state; 坚称-01 :ARG0 他们 ... (17 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 地区 :quant 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境; country-region ... (2 more)
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; 地区 :mod 大部分; 邦 :part 地区; 邦; 邦 :mod 该; 该; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :mod 边境 ... (3 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :ARG0 military; 面临-01 :temporal date-entity; 情况 :ARG0 普遍-01; and :op1 开小差-00; 开小差-00; 低落-01 :ARG0 士气; and :temporal 恰逢; 恰逢 :op1 发动-01; and :op2 military; military; military :name name; 发动-01 :aspect activity ... (9 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 military; 开始-01 :temporal date-entity; 普遍-01 :ARG0 情况; and :op1 开小差-01; 开小差-01; 开小差-01 :aspect performance; 低落-01 :ARG1 士气; 低落-01 :aspect state; and :op3 发动-01; and :op2 armed-organization; armed-organization; armed-organization :name name; 发动-01 :place 西部 ... (11 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :part state; name; name :op1 "围困"; name :op2 "州" ... (8 more)
  you have, the gold does not: 发生-01 :ARG0 反攻; include-91 :ARG2 反攻; include-91; include-91 :ARG1 and; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; 首府 :mod 州; 州; 围困-01 :aspect performance; 部队 :mod 反; 反; 部队 :mod 军政府; 军政府 ... (15 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (22 more)
  you have, the gold does not: and :temporal 攻势; 攻势 :source war; 夺取-01 :ARG0 武装; 武装; 武装 :mod 反; 反; 武装 :mod 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; city :place local-region; local-region ... (22 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name ... (2 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 war; 继续-01 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 继续-01 :aspect activity; and :op2 落入-01; 地区 :example city; city; city :name name ... (5 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :neutral-affirmative 高-02(s10)); (author :full-affirmative 包括-01(s10)); (document-creation-time :before 坚称-01(s11)); (document-creation-time :before 控制-01(s11)) ... (21 more)
  you have, the gold does not: (document-creation-time :before 升级-02(s1)); (升级-02(s1) :before 镇压-01(s1)); (date-entity(s1) :contained 政变-01(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :overlap 称为-01(s1)); (document-creation-time :overlap 伴随-01(s1)); (document-creation-time :overlap 至今(s1)); (至今(s1) :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (country(s1) :same-entity country(s1)); (ta :same-entity zj); (document-creation-time :before 截至(s2)); (截至(s2) :contained 不战而降-01(s2)); (不战而降-01(s2) :overlap include-91(s2)); (author :full-affirmative include-91(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 装备-01(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 装备-01(s3)); (author :full-affirmative 拥有-01(s3)); (military(s2) :same-entity military(s3)); (document-creation-time :before 截至(s4)); (document-creation-time :overlap exist-91(s4)); (document-creation-time :overlap 以来(s4)); (date-entity(s4) :contained 政变-01(s4)); (document-creation-time :before date-entity(s4)); (document-creation-time :overlap 需要-01(s4)); (document-creation-time :overlap 流离失所-01(s4)) ... (98 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name; name :op1 "缅甸"; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01 ... (25 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :mod 缅甸; 缅甸; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod 缅甸; 缅甸; 革命 :mod 春季; 春季; and :op2 保卫战 ... (24 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括 ... (1 more)
  you have, the gold does not: 不战而降-01 :ARG1 士兵; include-91 :ARG2 士兵; include-91; include-91 :ARG1 将军; military :part 将军; military; military :name name; military :mod 政权
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; military; military :name name; name; name :op1 "缅军"; 装备 :ARG0 精良-01; 装备; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and ... (1 more)
  you have, the gold does not: 军队 :mod 缅军; 缅军; 强大-01 :mod 仍然; 精良-01 :ARG0 军队; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人; 流离失所-01 :place 境内; 估计-01 :temporal 自; 自 ... (4 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 country; have-91 :ARG2 人; 人 :quant 1760万; 需要-01 :ARG0 人; have-91 :temporal 以来; 以来; 以来 :op1 政变-01; 政变-01 :temporal date-entity; 政变-01 :aspect performance; 流离失所-01 :ARG0 人; 人 :quant 160万; 人 :place 境内 ... (1 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance
  you have, the gold does not: 逃往-01 :ARG0 人; 人 :quant 4万; 人 :mod 多; 多; 邻国 :mod 等; 等; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; 发起-01 :ARG1 进攻-01; 进攻-01; 进攻-01 :ARG1 军政府; 进攻-01 :aspect performance; consecutive :duration temporal-quantity ... (5 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :aspect performance; 开始-01 :temporal 里; 里 :op1 temporal-quantity; temporal-quantity :unit 月; 月; temporal-quantity :mod 后; 政变-01 :aspect performance ... (4 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 稀少-01; 人口 :ARG0 稀少-01
  you have, the gold does not: 领土 :mod 大片; 稀少-00 :ARG1 领土; 稀少-00; 稀少-00 :ARG1 人口
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :place and; and :quant 许多; 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万; 导致-01 :place and; 村庄 :quant 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: 承认-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 organization; organization; organization :name name; 控制-01 :aspect performance; 控制-01 :manner 稳定; 承认-01 :temporal date-entity; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年 ... (2 more)
  you have, the gold does not: 承认-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 person; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 之际; 之际; 之际 :op1 date-entity; 之际 :op2 周年 ... (3 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 高-02 :ARG1 数字; 高-02 :mod 要; 要; and :op2 控制-01; 镇区 :mod 只有; 只有; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330; implicit-argument :unit 个; 控制-01 :concession 包括-01; 包括-01; 包括-01 :ARG1 镇区; 镇区 :quant 这些 ... (3 more)
  you have, the gold does not: 高-02 :ARG0 数字; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 镇区 :part 镇区; 镇区 :quant 330; 镇区 :unit 个; 控制-01 :aspect state; have-concession-91 :ARG2 include-91; include-91; include-91 :ARG1 中心; include-91 :ARG2 镇区; 镇区; 镇区 :mod 这些
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 该国 :possessor 领土; 该国; 该国 :refer-number singular; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 坚称-01 :ARG1 控制-02; 控制-02; 控制-02 :ARG1 乡镇; 乡镇 :possessor 该国; 乡镇 :quant 三分之二; 三分之二 :ratio-of 330 ... (2 more)
  you have, the gold does not: 国 :part 领土; 国; 国 :mod 该; 该; 国 :part 乡镇; 坚称-01 :ARG0 他们; 他们; 他们 :refer-person 3rd; 他们 :refer-number plural; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :ARG0 自己; 自己 :refer-person 3rd; 自己 :refer-number plural ... (7 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 地区 :quant 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; exist-91 :ARG1 分子; 少数; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境 ... (4 more)
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; 地区 :mod 大部分; 邦 :part 地区; 邦; 邦 :mod 该; 该; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :mod 边境 ... (3 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :ARG0 military; name :op1 "缅军"; 面临-01 :temporal date-entity; 情况 :ARG0 普遍-01; 情况 :mod and; and :op2 低落-01; 低落-01; 低落-01 :ARG0 士气; and :temporal 恰逢; 恰逢; 恰逢 :op1 发动-01; military ... (20 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 缅军; 缅军; 面临-01 :ARG0 缅军; 开始-01 :temporal date-entity; 普遍-01 :ARG0 情况; 情况 :topic and; and :op2 士气; 低落-00 :ARG1 士气; 低落-00; and :op3 发动-01; and :op2 armed-organization; armed-organization; armed-organization :name name ... (9 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :part state ... (11 more)
  you have, the gold does not: 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :quant 一系列; include-91 :ARG2 反攻-01; include-91; include-91 :ARG1 and; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; city :mod 州; 州; 围困-01 :aspect performance; 部队 :mod 军政府; 军政府 ... (17 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (20 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 军政府; 军政府; 武装 :mod 反; 反; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; local-region :part city; local-region; local-region :name name; name :op1 "实皆" ... (28 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name ... (2 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 war; 进行-02 :aspect activity; 继续-01 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 继续-01 :aspect activity; and :op2 落入-01 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :full-affirmative 包括-01(s10)); (document-creation-time :before 坚称-01(s11)); (document-creation-time :before 控制-01(s11)); (author :full-affirmative 控制-02(s11)) ... (18 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (称为-01(s1) :overlap 伴随-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 政变-01(s1)); (升级-02(s1) :before 政变-01(s1)); (政变-01(s1) :overlap 镇压-01(s1)); (document-creation-time :overlap 至今(s1)); (document-creation-time :before 截至(s2)); (date-entity(s2) :contained 不战而降-01(s2)); (document-creation-time :before date-entity(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 精良-01(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :before 截至(s4)); (date-entity(s4) :contained 估计-01(s4)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 政变-01(s4)); (document-creation-time :before date-entity(s4)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-01(s4)); (估计-01(s4) :before 摧毁-01(s4)); (document-creation-time :before 以来(s4)); (author :full-affirmative 政变-01(s4)); (政变-01(s1) :same-event 政变-01(s4)); (缅甸(s1) :same-entity country(s4)); (表示-01(s5) :overlap 逃往-01(s5)); (international-organization(s4) :same-entity international-organization(s5)) ... (57 more)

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
