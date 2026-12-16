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
  - Write exactly ONE rooted graph per sentence line. If a line has several clauses or sentences, put them under one root (`and`, `but-91`, `have-cause-91` and so on).
  - A line made of two full sentences split by 。 gets an `and` root. Its children can be `:snt1`/`:snt2` (the usual form in the gold) or `:op1`/`:op2`. Never use `multi-sentence`.
  - A second top-level graph, a comment line inside a graph, or an unbalanced parenthesis makes the sentence fail, and can break the rest of the document.
- Every concept node needs its own variable, leaves included. Recent runs still broke this rule many times, and each bare word was lost or parsed as `None`. Only numbers, `-`, `+` and quoted strings may stand bare.
  - Right: `:mod (s1x2 / 中学)`, `:unit (s1u / 位)`, `:op1 (s5y / 黄色)`, `:ARG2 (s3j / 精良)`, `:frequency (s25r / rate-entity-91 :ARG1 1 :ARG3 (s25t / temporal-quantity :quant 500 :unit (s25u / 年)))`, `:op1 (s7d / date-entity :year 1980)`, `:ARG1-of (s9h / have-org-role-91 ...)`.
  - Wrong: `:mod 中学`, `:unit 位`, `:op1 黄色`, `:quant 一些` used as a concept, or `(rate-entity-91 ...)`, `(date-entity ...)`, `(temporal-quantity ...)`, `(more-than ...)`, `(have-org-role-92 ...)` written with no variable.
  - Before you output, check every `:mod`, `:unit`, `:opN`, `:ARGn`, `:weekday` and `:dayperiod` child: if it is a word, it must be written as `(var / word)`.
- Concepts never contain spaces. `1760 万`, `村庄 和 城镇` and `高 得 多` all broke the parse.
  - Write a coordination as `(a / and :op1 (...) :op2 (...))`.
  - Write a multi-word name as a named entity, one `:opN` per token.
  - Write a number with 万 as one token (`1760万`).
- Use only roles that exist in the spec, plus `:end-state`, which the gold uses for the result of 转型为/改组为 X: `转型-01 :ARG0 company :end-state (频道 ...)`.
  - Never use `:location` (write `:place`), `:poss` (write `:possessor`) or `:time` outside a date-entity.
  - Invented roles such as `:op-list`, `:quant-of` and `:quant-approx` break the scoring.
- Never put `:modal-strength` inside the sentence graphs. Modality goes only in the document-level `:modal` list.
- Annotate only what the words say. Do not add dropped (unexpressed) subjects or objects as re-entrant ARG0/ARG1.
  - The gold leaves them out: 重考 DSE → `重考-01 :ARG1 DSE`, with no ARG0. Likewise 读…专业 and 喜欢 have no ARG0, and 渡过圣诞 and 康复 have no subject.
  - Every added re-entrancy is an error.
- Every overt pronoun gets its own node, even when its referent is in the same sentence: 他, 其, 我, 它, 他们, 自己 → `(s1x / 他 :refer-person 3rd :refer-number singular)`. Link it to the named person by `:coref`.
  - 之/它 referring to a thing is `(t / thing :refer-person 3rd :refer-number singular)`.
  - 该X / 此X / 这座X: the noun with the demonstrative as `:mod`: 该台 → `(t / 台 :mod (g / 该))`, 此事 → `事 :mod (c / 此)`. Do not replace 该台 with 电视台.
  - A single token stays one concept: 该国, 该邦, 军政府, 缅军. Do not split 军政府 into 政府 + 军.
- Clock times and dates:
  - Never write a colon (`:time 23:44` breaks the parse).
  - Convert to the 24-hour clock from context: 每晚 7:30 is 19h30m, 当晚 11:30 is 23h30m.
  - Write `(d / date-entity :time (t / 19h30m))`, always with a variable on the time. 零时 is `00h00m`, 五时半 is `05h30m`.
  - Weekdays and day periods are Chinese concepts with variables: 星期五下午 → `(d / date-entity :weekday (w / 星期五) :dayperiod (p / 下午))`. 午夜, 晚, 清晨 and 早上 are `:dayperiod`. Never write `:weekday 5`.
  - "介乎 X 和 Y" is `介乎-01 :ARG0 thing :ARG1 (r / range :op1 (date-entity ...) :op2 (date-entity ...))`.
- Negation needs both `:polarity -` on the event in the graph AND `(author :full-negative event)` in the document level.
  - Examples: 不被允许, 未能启播, 不设, 无需上班 (write `上班-01 :polarity -`, without a 需要 node).
  - Put the polarity on the main negated event only, not on its sub-events too: 未能启播 → only `启-01 :polarity -`.
- Tokens: follow the given segmentation. Each separately written token is its own concept; never glue tokens into one concept.
  - `贞孝 节烈 牌坊` is `牌坊 :mod 贞孝 :mod 节烈`. The single token `贞孝节烈` stays one concept.
  - More cases from the gold: `极端 情况` → `情况 :mod 极端`; `扶手 电梯` → `电梯 :mod 扶手`; `暴雨 警告 信号` → `信号 :mod 警告 :mod 暴雨`; `气象 机构` → `:mod (x / 气象)`.
  - A pattern like `五百 年 一 遇` is an event: `遇-01 :frequency (r / rate-entity-91 :ARG1 1 :ARG3 (t / temporal-quantity :quant 500 :unit (y / 年))) :aspect habitual`.
  - 水浸 → `(x / 浸-01 :ARG2 (w / 水) :aspect process)`.
- Keep a verb token whole as the predicate. Do not swap in a shorter verb or a synonym:
  - 称为 → `称为-01` (ARG1 the thing named, ARG2 the name), not 称-01
  - 写道 → `写道-01`, not 写-01
  - 逃往 → `逃往-01` (ARG1 destination)
  - 改为 → `改为-01` (ARG1 thing changed, ARG2 changed to), not 改变-01
  - 购自 → `购自-01` (ARG2 the source)
  - 自制 → `自制-01`; 定下 → `定下-01`; 放上 → `放上-01`; 来自 → `来自-01`
  - 批准 → `批准-01`; 批 alone or 获批 → `批-01` (the thing approved is ARG1)
  - 处于 → `处于-01` (ARG0 theme, ARG1 state)
  - 无意 → `无意-01` (ARG0, ARG1 the event not intended; do not reduce it to polarity)
  - 告吹, 回放 → `-00`
  - Use the PropBank sense when one exists: 政变-01, 直言-01, 落下-01, 普遍-01, 痛苦-01. Write `-00` only after the lookup finds nothing.
- Verbs missing from PropBank (开考, 重考, 不战而降 and others): the gold writes `-01`.
  - Look the compound up first. Split it into PropBank parts only where natural: 启播 → `启-01 :ARG0 station :ARG1 (b / 播-01 :aspect habitual)`, 批予 → `批-01 :ARG1 (予-01 …)`. 迁至 → `迁至-01`, 售予 → `售-01 :ARG2 buyer`.
- Predicate adjectives: when the Chinese adjective has a PropBank frame, the gold uses the adjective itself as the event, not `have-mod-91`.
  - The frames seen: 痛苦-01 (ARG0 the one suffering, `:cause` the source), 强大-01, 精良-01, 普遍-01, 严重-01, 大-01, 低-01, 高-02 (each with ARG0 the entity described).
  - Examples: 情况极为普遍 → `普遍-01 :ARG0 情况 :degree (j / 极为)`; X 更让他痛苦 → `痛苦-01 :ARG0 他 :cause X :degree (g / 更)`.
- Degree words are concept nodes under `:degree`: 十分, 极为, 更, 一点 (一点没落下), 得多 → `:degree (x / 十分)`. Do not turn them into `:degree intensifier`.
  - 非常 → `:ARG1-of (h / have-degree-92 :ARG2 (f / 非常))`.
  - 很 is `:mod`.
- Superlatives and records: 最高 / 新高 → `X :ARG1-of (h / have-degree-91 :ARG2 (g / 高) :ARG3 (z / 最))`, with 新 in place of 最 for 新高. Never write the concepts `最高`, `新高`, `最大` or `最早`.
  - 录得 X 毫米雨量，创下 1884 年有纪录以来的最高 → one `录得-01` whose 雨量 node carries `:ARG1-of (have-degree-91 … :range (y / 以来 :op1 (j / 纪录 …)))`, with no separate 创下 event.
- Quantity words stay as Chinese concepts, not math abstractions:
  - 超过 55,000 → `:quant (x / 55000 :mod (c / 超过))`. 超过 16 小时 → `:duration (c / 超过-01 :ARG1 (temporal-quantity …))`.
  - 不到 40% → `(b / 不到-01 :ARG0 (percentage-entity :value 40))`.
  - Fractions stay as words: 三分之一, 三分之二, 千分之二 → `(x / 三分之一)`. Do not convert them to percentage-entity or decimals.
- Names get one `:opN` per token as segmented: `加拿大 中文 电视 有限 公司` gives five ops. A single token such as 敏昂莱 stays one op.
  - A name includes its trailing generic tokens when they are part of it: 温哥华 市 → `"温哥华" "市"`; 黄大仙 站 → `"黄大仙" "站"`; 深圳 火车站 → station `"深圳" "火车站"`; 黄大仙 中心 → building `"黄大仙" "中心"`; 香港 中学 文凭 考试 → four ops.
  - A country or region written before an organization is `:place`, not part of the name: 中国 中央 电视台 → `company :name "中央" "电视台" :place country 中国`; 台湾 TVBS → `company "TVBS" :place country-region 台湾`.
- Units and classifiers stay in Chinese, as a `:unit` node with the number as `:quant`.
  - 一间收费电视台 → `电视台 :quant 1 :unit (u / 间)`.
  - The same for 条, 套, 项, 座, 位, 个, 名, 场 and 件: 数千名士兵 → `:quant 数千 :unit (u / 名)`.
  - Measure units are the Chinese word too: `temporal-quantity :quant 16 :unit (u / 小时)`, likewise 毫米, 年, 港元, 加元.
- Approximate numbers go in `:quant` as Chinese words: 数千, 数万, 几, 许多, 大量, 一些.
  - 大部分 and 小部分 modifying a noun are `:mod`: 大部分时段 → `时段 :mod (x / 大部分)`.
- Named-entity types used in the gold:
  - `company`: TV broadcasters and business groups.
  - `government-organization`: CRTC, 礼部, 港府, 医管局, 政务司.
  - Plain 政府 and 当局 are not named entities: `(g / 政府)`, `(d / 当局)`. Keep the word used: 当局 stays 当局, not 政府. 北洋 政府 → `government :mod 北洋`; the single token 国民政府 is a plain concept.
  - `organization`: 天文台.
  - `international-organization`: 联合国 (`"联合国" "UN"` when UN is given in brackets).
  - `military`: armed groups (钦兰国防军, 人民防卫军, 若开军部队).
  - `war`: named operations (1027 行动) and named wars.
  - `newspaper`: 维基新闻, 厦门晚报.
  - `university`: universities.
  - `festival`: 圣诞, 元旦.
  - `natural-disaster`: named storms and 黑雨.
  - `city`: 香港, 深圳, 温哥华.
  - `country`: 中国, 美国, 缅甸.
  - `country-region`: 台湾, 中国大陆, 加东, 加西.
  - `local-region`: 大温哥华地区.
  - `building`: malls and buildings.
  - `broadcast-program`: channels and programs.
  - `person` or `individual-person`: named individuals.
  - `product`: named products.
- Languages (普通话, 粤语, 中文, 韩语…) are named entities `(l / language :name (n / name :op1 "普通话"))`. Attach them with `:medium`:
  - 以普通话广播 → `广播-01 :medium language`
  - 中文电视台 → `电视台 :medium language`
  - 韩语节目时段 → `时段 :medium language`
- Means of transmission take `:medium`: 以同一讯号播放 → `播放-01 :medium 讯号`; 以有线/卫星电视接收; 在…系统播放. A tool or technology (以卫星技术引入) is `:instrument`.
- Office holders: `person :ARG1-of (h / have-org-role-91 :ARG2 organization :ARG3 (t / 司长))`. 副司长 is one token, so it is `:ARG3 (t / 副司长)`.
  - Kinship and personal relations: `person :ARG1-of (h / have-rel-role-91 :ARG2 other-person :ARG3 role-word)`. Example: 章建国（即章小蕙之父）→ `:ARG3 (f / 父)`.
  - Always write -91 for these, never -92. That was written wrong in a run. Never use `:mod` for these and never give them an ARG0.
- Relations:
  - Location of an entity is `:place`: 加拿大的电视台 → `电视台 :place country`. Administrative nesting is `:part-of`. A part of a facility is `:part-of` the facility: 大堂 → `:part-of station`.
  - 在暴雨中 / 在…下 (a circumstance) → `:temporal (x / 暴雨)`, not `:place`.
  - 原属X的牌照 → `牌照 :ARG0-of (b / 属-02 :ARG1 X :mod (y / 原))`.
  - "X 等 Y" listing examples → `Y :example X`. "粤语、国语和旁遮普语等语言" or "桌椅等杂物" → `Y :ARG2-of (i / include-91 :ARG1 (a / and :op1 … :opN (d / 等)))`.
  - A shared possessor or modifier over a list is distributed: 中央电视台和TVBS的新闻节目 → `(and :op1 (节目 :possessor A) :op2 (节目 :possessor B))`. 韩语及越南语节目时段 → two 时段 nodes under `and`.
  - Copula "X 是/为 Y" (equating): `identity-91` (ARG1 X, ARG2 Y). This includes "长度为一小时", "最大股东为 X" and "这是一个痛苦的决定". Never write `是-01` or `为-01`.
  - A thetic 有 (there are N … in place) is `exist-91` (ARG1 location, ARG2 theme). Possession (拥有, 只有X) is `have-91`. 设有 stays `设有-01`.
  - 总部设于X → `设-01 :ARG1 总部 :ARG3 X`, with no ARG0.
  - 成功完成 → `:manner (c / 成功)`. 相继 and 普遍 as adverbs → `:manner`.
- Temporal and prepositional words stay as concepts with the time or event as `:op1`; do not drop them into a bare date-entity.
  - `截至 2024年2月` → `:temporal (x / 截至 :op1 (d / date-entity :year 2024 :month 2))`. The same holds for 自…以来, 直至, 起, 到, X 后 / X 前 (`(h / 后 :op1 event)`), 内 and 初期 (`(c / 初期 :op1 event)`).
  - 2023年下半年 → `(下半年 :year 2023)`. 同年秋季 → `(d / date-entity :year 2001 :season (q / 秋季))`.
  - 今日（4月21日）→ `(j / 今日 :time (d / date-entity :month 4 :day 21))`.
  - 每天 alone → `:frequency (m / 每天)`. 每小时雨量 → `:frequency (m / 每小时)`. 每天播放两次 → rate-entity-91 as above.
- Chinese discourse connectives:
  - 但/但是/虽然…但: `but-91` (ARG1 first clause, ARG2 the 但 clause). If 但 opens the sentence with no first clause, write `but-91` with only `:ARG2`. Never use `and-contrast` or `contrast-91`.
  - When one speech verb (直言, 表示, 说) governs both clauses, the speech verb is the outer node and `but-91` is its ARG1. Example: 他直言 A，但 B → `直言-01 :ARG1 (but-91 :ARG1 A :ARG2 B)`.
  - 尽管 X, Y: `have-concession-91` (ARG1 Y, ARG2 X).
  - 因为/由于 X (所以) Y: `have-cause-91` (ARG1 Y the result, ARG2 X the cause), also when 所以 is present.
  - 因此/有见于 alone: `have-reason-91` (ARG1 result, ARG2 reason).
  - 于是/然后 (and then): `consecutive`.
  - 除了 X 外，亦 Y: `subtract-91` (ARG1 Y, ARG2 X).
  - 只有…才 / 必须…才能: `have-condition-91` or `:condition`.
  - Plain lists of clauses: `and`.
  - Reported speech after 表示 or 说 with quotation marks may be attached with `:quote`.
- Senses seen in the gold:
  - 追溯-02: ARG0 history, ARG1 origin.
  - 限于-02: ARG0 thing limited, ARG1 range, ARG2 predicate (继续限于卑诗省以内广播).
  - 限于-01: "X的广播范围限于Y" → `限于-01 :ARG0 (广播-01 :ARG0 X) :ARG1 Y`, with the noun 范围 dropped.
  - 形容-03: ARG0 describer, ARG1 entity described, ARG2 what it is described as.
  - Also: 降-01, 落下-01, 升级-02, 控制-01, 承认-01, 获-01, 不同-01, 发展-05 (ARG0 developer, ARG1 thing developed), 转型-01, 加入-02, 区分-01, 浸-01 (ARG2 the liquid), 送院-00, 停驶-00, 开小差-00, 至今-01.
- Aspect:
  - Recurring activities are `habitual`. This includes a station broadcasting, 播放 under 开始, the 播-01 inside 启播, programs aired, and 担任主播 by turns.
  - 计划-01 is `endeavor`, and the planned events under it are `process`. 申请创办 X: 创办 is `process`.
  - One-time acts with a date are `performance`.
  - Ongoing actions over a period (持续, 进行) are `activity`.
  - States (needing, having, being located, adjectival predicates, 设 of a permanent feature) are `state`.
- Keep adverbs as concepts: 亦, 也, 又, 仍, 仍然, 已, 已经, 再度, 重新, 再次, 曾, 遂, 分别, 一直, 主要, 只, 只有, 仅, 都, 不得不 → `:mod`. Manner adverbs 轮流, 大肆, 集中 → `:manner`.
  - Time words 现时, 当时, 随后, 后来, 最后, 同时, 有时 go under `:temporal`.
  - 二度参加 → `:frequency 2`.
- Document-level temporal: every event needs a temporal parent. Do not use `past-reference`, `present-reference` or `:depends-on`.
  - Anchor each sentence's main event on DCT: `(document-creation-time :before e)` for a past event, `(document-creation-time :overlap e)` for a current or general state. Use `:overlap` for descriptive or generic statements too ("X is a kind of Y", "construction needs approval").
  - Chain the other events of the sentence to the main event with `:overlap`, `:before` or `:after`. Keep to one parent per event; extra triples count as errors.
  - A dated event gets `(date :contained e)`, plus `(document-creation-time :before date)`.
- Document-level modal:
  - Give every event `(author :full-affirmative e)`. This includes events in quotes and in 表示, 说, 计划, 申请 or 认为 clauses.
  - Negated events get `:full-negative`.
  - Events hedged with 可/可能/似乎 get `neutral-affirmative`.
  - 难以 Y gives Y `partial-negative`, and so does the result it was meant to secure (令…得以维持).
  - Name every event node, including those inside nominal modifiers.
- Coref:
  - Chain each repeated entity, earlier mention first: 该台 → the earlier 城市电视; 他/其 → the named person (also when both are in one sentence).
  - Mark a repeated event noun with `:same-event`: 申请 → the earlier 申请-01.
  - Use `:subset-of` (member first) for one item of an earlier group.
  - Never put a `name` node in a coref triple.

The practice material is given to you in 2 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0003)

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
            :mod (s1f / 收费))
        :aspect state)
    :op2 (s1b / 广播-01
        :temporal (s1d / 时段
            :mod (s1m / 大部分))
        :medium (s1l / language
            :name (s1n2 / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1sh / 设-01
        :mod (s1bi / 并)
        :ARG1 (s1ya / and
            :op1 (s1k / 时段
                :medium (s1l2 / language :name (s1n3 / name :op1 "韩语")))
            :op2 (s1k2 / 时段
                :medium (s1l3 / language :name (s1n4 / name :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东
            :possessor (s2t / 台 :mod (s2g / 该))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2da / 大)
                :ARG3 (s2z / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :part-of (s2c2 / company
                :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2s / 设-01
        :ARG1 (s2hq / 总部 :possessor s2t)
        :ARG3 (s2li / city
            :name (s2ln / name :op1 "列治文")
            :part-of (s2rg / local-region
                :name (s2rgn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2pr / province :name (s2prn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2y / 设有-01
        :ARG1 (s2fb / 分部)
        :place (s2lz / city
            :name (s2lzn / name :op1 "列治文山")
            :part-of (s2rd / local-region
                :name (s2rdn / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2on / province :name (s2onn / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3ca / 设有-01
        :ARG0 (s3t / 台 :mod (s3g / 该))
        :ARG1 (s3ch / 频道 :quant 2 :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3id / identity-91
        :ARG1 (s3and / and
            :op1 (s3c1 / 频道
                :mod (s3zh / 主)
                :ARG1-of (s3b1 / 播放-01
                    :medium (s3q1 / 标清)
                    :aspect habitual))
            :op2 (s3c2 / broadcast-program
                :name (s3cn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3b2 / 播放-01
                    :medium (s3q2 / 高清)
                    :aspect habitual)))
        :ARG2 s3ch
        :aspect state)
    :op3 (s3rc / 接收-01
        :ARG1 s3c1
        :place (s3qg / 全国)
        :medium (s3and2 / and
            :op1 (s3tv1 / 电视 :mod (s3yx / 有线))
            :op2 (s3tv2 / 电视 :mod (s3kd / 宽带))
            :op3 (s3tv3 / 电视 :mod (s3wx / 卫星)))
        :mod (s3ke / 可)
        :aspect performance)
    :op4 (s3bo / 播放-01
        :ARG0 s3c2
        :place (s3sy / 系统
            :mod (s3kd2 / 宽带)
            :mod (s3dsh / 电视)
            :possessor (s3bell / company
                :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3cc / 初期
            :op1 (s3qb / 启-01
                :ARG1 s3c2
                :aspect performance))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4ch / 频道
            :quant 2
            :unit (s4u / 条)
            :possessor (s4c / company
                :name (s4cn / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4mc / 频道
            :mod (s4zh / 主)
            :possessor (s4xs / company
                :name (s4xsn / name :op1 "新" :op2 "时代" :op3 "电视")
                :mod (s4sm / 姊妹台
                    :possessor (s4q / 其 :refer-person 3rd :refer-number singular))))
        :aspect state)
    :op2 (s4bo / 播放-01
        :ARG0 s4ch
        :medium (s4sg / 讯号 :mod (s4tyi / 同一))
        :place (s4qg / 全国)
        :mod (s4gz / 各自)
        :aspect habitual)
    :op3 (s4sh / 设-01
        :polarity -
        :ARG1 (s4and / and
            :op1 (s4jd / 版 :mod (s4jd2 / 加东))
            :op2 (s4jx / 版 :mod (s4jx2 / 加西)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5wc / city
            :name (s5wcn / name :op1 "温哥华")))
    :mod (s5k / 可)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6l / person :name (s6ln / name :op1 "刘天均"))
        :ARG1 (s6t / 台 :mod (s6g / 该))
        :aspect performance)
    :op2 (s6gt / 获-01
        :ARG0 s6t
        :ARG1 (s6f / 发放-01
            :ARG0 (s6v / government-organization
                :name (s6vn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "CRTC"))
            :ARG1 (s6lic / 牌照 :mod (s6dy / 地区性) :mod (s6sf / 收费) :mod (s6dd / 电视))
            :ARG2 s6t
            :aspect performance)
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6b / 播-01 :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7g / 广播-01
            :ARG0 (s7w / company :name (s7wn / name :op1 "世界" :op2 "电视"))
            :aspect habitual)
        :ARG1 (s7p / province :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7f / 服务-01
        :ARG1 (s7c / 社群
            :mod (s7m / 少数族裔)
            :place (s7in / 省内))
        :medium (s7lg / 语言
            :ARG2-of (s7i / include-91
                :ARG1 (s7an / and
                    :op1 (s7l1 / language :name (s7n1 / name :op1 "粤语"))
                    :op2 (s7l2 / language :name (s7n2 / name :op1 "国语"))
                    :op3 (s7l3 / language :name (s7n3 / name :op1 "旁遮普语"))
                    :op4 (s7d / 等))
                :aspect state))
        :aspect habitual)
    :op3 (s7h / 设-01
        :ARG1 (s7hq / 总部 :possessor s7w)
        :ARG3 (s7r / road
            :name (s7rn / name :op1 "市甘比街")
            :part-of (s7ci / city :name (s7cn / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8a2 / 允许-01
        :polarity -
        :ARG1 (s8t / 台 :mod (s8g / 该))
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8ad / 广告))
        :temporal (s8dn / 当年)
        :mod (s8bing / 并)
        :aspect state)
    :op2 (s8c / 来自-01
        :ARG1 (s8sr / 收入)
        :ARG2 (s8sf / 收费 :mod (s8dh / 定义户))
        :aspect state)
    :op3 (s8d / 取消-01
        :ARG1 (s8xz / 限制 :mod (s8ci / 此))
        :temporal (s8y / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lic / 牌照 :mod (s9q / 全国性) :mod (s9zw / 中文) :mod (s9sf / 收费) :mod (s9dsh / 电视))
        :ARG2 (s9c / government-organization :name (s9cn / name :op1 "CRTC"))
        :temporal (s9d / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9pi / 批-01
        :ARG0 (s9dj / 当局)
        :ARG1 s9lic
        :ARG2 (s9co / company
            :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
            :ARG1-of (s9cb / 创办-01
                :ARG0 (s9zj / person
                    :name (s9zjn / name :op1 "章建国")
                    :ARG1-of (s9hr / have-rel-role-91
                        :ARG2 (s9zx / person :name (s9zxn / name :op1 "章小蕙"))
                        :ARG3 (s9f / 父)
                        :aspect state))
                :place (s9to / city :name (s9ton / name :op1 "多伦多"))
                :aspect performance))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10s / 见-01
        :ARG1 (s10c / 处于-01
            :ARG0 (s10y / 广播业
                :mod (s10jx / 加拿大)
                :mod (s10zw / 中文)
                :mod (s10dsh / 电视))
            :ARG1 (s10jd / 阶段 :mod (s10qb / 起步))
            :mod (s10zh / 正)
            :temporal (s10dn / 当年)
            :aspect state)
        :mod (s10er / 又)
        :aspect state)
    :op2 (s10r / 认为-01
        :ARG0 (s10dj / 当局)
        :ARG1 (s10z / 支持-01
            :ARG0 (s10rg / local-region
                :name (s10rgn / name :op1 "温哥华" :op2 "地区"))
            :ARG1 (s10tv / 电视台
                :mod (s10zw2 / 中文)
                :quant 2
                :unit (s10u / 间)
                :ARG0-of (s10jz / 竞争-01
                    :mod (s10xh / 相互)
                    :aspect activity))
            :mod (s10nan / 难以)
            :aspect state)
        :aspect state)
    :op3 (s10jr / have-reason-91
        :ARG1 (s10jr1 / 加入-02
            :ARG1 (s10tk / 条款)
            :ARG2 (s10lc / 牌照
                :possessor (s10co / company
                    :name (s10con2 / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :ARG2 s10r
        :aspect state)
    :op4 (s10xz / 限制-01
        :ARG0 s10tk
        :ARG1 (s10t / 台 :mod (s10g / 该))
        :ARG2 (s10lu / 落地-01
            :ARG0 s10t
            :polarity -
            :place (s10bcp / province :name (s10bcpn / name :op1 "卑诗省"))
            :temporal (s10nei / 内
                :op1 (s10qb2 / 启-01
                    :ARG1 s10t
                    :aspect performance)
                :quant (s10tq / temporal-quantity :quant 2 :unit (s10uu / 年)))
            :aspect performance)
        :aspect state)
    :op5 (s10lc2 / have-cause-91
        :ARG1 (s10wz / 维持-01
            :ARG1 (s10dw / 地位
                :possessor (s10ws / company
                    :name (s10wsn / name :op1 "世界" :op2 "电视"))
                :mod (s10tv2 / 电视台
                    :mod (s10zw3 / 中文)
                    :mod (s10wy / 唯一)
                    :place (s10sn / 省内)))
            :mod (s10dez / 得以)
            :mod (s10nan2 / 难以)
            :aspect state)
        :ARG2 s10xz
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11g / and
        :op1 (s11c / company
            :name (s11cn / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11p / person :name (s11pn / name :op1 "冯永发")))
        :op2 (s11d / company
            :name (s11dn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
    :ARG1 (s11and / and
        :op1 (s11b / 收购-01
            :ARG0 s11g
            :ARG1 (s11r / 资产
                :possessor (s11zw / company
                    :name (s11zwn / name :op1 "中文" :op2 "电视")))
            :instrument (s11m1 / monetary-quantity :quant 925万 :unit (s11u1 / 加元))
            :aspect performance)
        :op2 (s11e / 收购-01
            :ARG0 s11g
            :ARG1 (s11tv / company
                :name (s11tvn / name :op1 "国泰" :op2 "电视"))
            :instrument (s11m2 / monetary-quantity :quant 380万 :unit (s11u2 / 元))
            :mod (s11t / 同时)
            :aspect performance))
    :temporal (s11y / date-entity :year 1992)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 批准-01
        :ARG0 (s12cr / government-organization :name (s12crn / name :op1 "CRTC"))
        :ARG1 (s12jy / 交易 :quant 2 :unit (s12u / 项))
        :temporal (s12tt / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12fb / 分别)
        :aspect performance)
    :op2 (s12c / 进行-01
        :ARG0 (s12tw / 台 :quant 2)
        :ARG1 (s12gg / and
            :op1 (s12g1 / 改组-01
                :ARG1 (s12l1 / 牌照
                    :mod (s12dy / 地区性)
                    :mod (s12dsh / 电视)
                    :ARG0-of (s12b1 / 属-02
                        :ARG1 (s12gt / company
                            :name (s12gtn / name :op1 "国泰" :op2 "电视"))
                        :mod (s12y1 / 原)
                        :aspect state))
                :end-state (s12cs / company
                    :name (s12csn / name :op1 "城市" :op2 "电视"))
                :aspect performance)
            :op2 (s12g2 / 改组-01
                :ARG1 (s12l2 / 牌照
                    :mod (s12qg / 全国性)
                    :mod (s12dsh2 / 电视)
                    :ARG0-of (s12b2 / 属-02
                        :ARG1 (s12zw / company
                            :name (s12zwn / name :op1 "中文" :op2 "电视"))
                        :mod (s12y2 / 原)
                        :aspect state))
                :end-state (s12ns / company
                    :name (s12nsn / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect performance))
        :mod (s12y3 / 随后)
        :mod (s12y4 / 亦)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13c / and
        :op1 (s13l / 限于-01
            :ARG0 (s13gg / 广播-01
                :ARG0 (s13cs / company :name (s13csn / name :op1 "城市" :op2 "电视"))
                :aspect habitual)
            :ARG1 (s13in / 以内
                :op1 (s13pz / province :name (s13pzn / name :op1 "卑诗省")))
            :temporal (s13h / 后
                :op1 (s13gz / 改组-01 :aspect performance))
            :aspect state)
        :op2 (s13id / identity-91
            :ARG1 (s13yy / 语言 :mod (s13fw / 服务))
            :ARG2 (s13and / and
                :op1 (s13l1 / language :name (s13n1 / name :op1 "粤语"))
                :op2 (s13l2 / language :name (s13n2 / name :op1 "普通话")))
            :mod (s13zy / 主要)
            :aspect state)
        :op3 (s13kz / 开始-01
            :ARG1 (s13bf / 播放-01
                :ARG0 s13cs
                :ARG1 (s13jm / 节目
                    :possessor (s13ya / company
                        :name (s13yan / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s13zz / 制作-01
        :ARG0 s13cs
        :ARG1 (s13jm2 / 节目 :quant 一些 :mod (s13bd / 本地))
        :mod (s13ye / 也)
        :mod (s13hui / 会)
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14a / 计划-01
    :ARG0 (s14g / company
        :name (s14gn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG1 (s14c / company
            :name (s14cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14b / company
            :name (s14bn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :purpose (s14f / 发展-05
        :ARG1 (s14x / company
            :name (s14xn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :manner (s14j / 集中)
        :aspect process)
    :temporal (s14d / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15lc / company :name (s15n / name :op1 "罗渣士"))
        :ARG1 (s15z / 转型-01
            :ARG0 (s15t / thing :refer-person 3rd :refer-number singular)
            :source (s15y / 台 :mod (s15yx / 有线) :mod (s15dd / 电视))
            :end-state (s15f / 频道 :mod (s15dm / 地面) :mod (s15gb / 广播))
            :aspect process)
        :temporal (s15dt / 当时)
        :aspect process)
    :op2 (s15j / 加入-02
        :ARG1 (s15jm / 节目
            :mod (s15dsj / 电视)
            :medium (s15yy / 语言 :quant 11 :unit (s15u / 种)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 改变-01
        :ARG0 (s16x / company :name (s16xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16cz / 初衷)
        :temporal (s16hl / 后来)
        :aspect performance)
    :op2 (s16bd / 表示-01
        :ARG0 s16x
        :ARG1 (s16wy / 无意-01
            :ARG0 s16x
            :ARG1 (s16fq / 放弃-01
                :ARG0 s16x
                :ARG1 (s16lic / 牌照
                    :possessor (s16cs / company
                        :name (s16csn / name :op1 "城市" :op2 "电视")))
                :aspect performance)
            :aspect state)
        :place (s16hz / 听证会
            :part-of (s16cr / government-organization
                :name (s16crn / name :op1 "CRTC")))
        :aspect performance)
    :op3 (s16rs / have-reason-91
        :ARG1 (s16jx / 告吹-00
            :ARG0 (s16jh / 计划)
            :aspect performance)
        :ARG2 s16bd
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17r / have-reason-91
        :ARG1 (s17jk / 进行-01
            :ARG0 (s17cs / company :name (s17csn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s17gg / 改革-01)
            :mod (s17zd / 再度)
            :aspect performance)
        :ARG2 (s17zz / 增加-01
            :ARG1 (s17ym / 移民
                :source (s17and / and
                    :op1 (s17cn1 / country :name (s17cnn / name :op1 "中国"))
                    :op2 (s17tw1 / country-region :name (s17twn / name :op1 "台湾")))
                :ARG0-of (s17cao / 操-01
                    :ARG1 (s17pth / language :name (s17pthn / name :op1 "普通话"))))
            :mod (s17zj / 逐渐)
            :aspect process)
        :aspect state)
    :op2 (s17zh / 转型-01
        :ARG0 s17cs
        :temporal (s17d1 / date-entity :year 1998 :month 6 :day 1)
        :end-state (s17pf / 频道
            :mod (s17qpt / 全)
            :mod (s17pth2 / language :name (s17pthn2 / name :op1 "普通话")))
        :aspect performance)
    :op3 (s17zy / 转移-01
        :ARG1 (s17dx / 对象)
        :ARG3 (s17ym2 / 移民
            :mod (s17hk / 香港)
            :ARG0-of (s17jg / 讲-01
                :ARG1 (s17yue / language :name (s17yuen / name :op1 "粤语"))))
        :ARG2 (s17and2 / and
            :op1 (s17yc / 移民
                :mod (s17zg / 中国)
                :ARG0-of (s17jg2 / 讲-01
                    :ARG1 (s17pth3 / language :name (s17pthn3 / name :op1 "普通话"))))
            :op2 (s17ty / 移民
                :mod (s17twn2 / 台湾)
                :ARG0-of (s17jg3 / 讲-01
                    :ARG1 (s17pth4 / language :name (s17pthn4 / name :op1 "普通话")))))
        :aspect performance)
    :op4 (s17gz / 改为-01
        :ARG0 s17cs
        :ARG2 (s17bf / 播放-01
            :ARG0 s17cs
            :ARG1 (s17jm / 节目
                :ARG1-of (s17zz2 / 制作-01
                    :ARG0 (s17and3 / and
                        :op1 (s17cc / country-region :name (s17ccn / name :op1 "中国大陆"))
                        :op2 (s17tvt / company
                            :name (s17tvtn / name :op1 "电视台")
                            :place (s17twc / country-region :name (s17twcn / name :op1 "台湾"))))))
            :aspect habitual)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18x / company :name (s18xn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (s18dsh / 电视)
            :possessor (s18ym / 移民
                :mod (s18hk / 香港)
                :ARG0-of (s18jg / 讲-01
                    :ARG1 (s18yue / language :name (s18yn / name :op1 "粤语")))))
        :aspect state)
    :op2 (s18dw / 掉往-00
        :ARG1 (s18jm / 节目
            :mod (s18xb / 小部分)
            :possessor (s18ya / company
                :name (s18yan / name :op1 "亚洲" :op2 "电视")
                :place (s18hkc / city :name (s18hkn / name :op1 "香港"))))
        :ARG2 s18x
        :mod (s18yi / 亦)
        :aspect performance)
    :op3 (s18bf / 播放-01
        :ARG1 s18jm
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19cs / company :name (s19csn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19gg / 改为-01
        :ARG1 (s19lic / 牌照
            :possessor (s19qi / 其 :refer-person 3rd :refer-number singular))
        :ARG2 (s19nz / 电视 :mod (s19qg / 全国性) :mod (s19sf / 收费))
        :source (s19dq / 电视 :mod (s19dy / 地区性) :mod (s19sf2 / 收费))
        :aspect performance)
    :ARG2 (s19crtc / government-organization :name (s19crtcn / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20sq / 申请-01 :aspect performance)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20cs / company :name (s20csn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20bf / 播放-01
            :ARG0 s20cs
            :place (s20qg / 全国)
            :aspect habitual)
        :mod (s20yi / 亦)
        :temporal (s20d2 / date-entity :year 2001 :season (s20qiu / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG0 (s21xs / company :name (s21xsn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :mod (s21lh / 联同)
        :ARG1 (s21zb / 总部
            :possessor (s21t / 台 :mod (s21g / 该))
            :mod (s21xi / 加西)
            :place (s21vc / city :name (s21vcn / name :op1 "温哥华")))
        :source (s21jz / 旧址
            :place (s21bl / road
                :name (s21bln / name :op1 "百老汇" :op2 "西街")
                :part-of (s21vc2 / city :name (s21vc2n / name :op1 "温哥华" :op2 "市"))))
        :ARG2 (s21sc / market
            :name (s21scn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :possessor (s21sg / company
                :name (s21sgn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21cy / 采用-01
        :ARG1 (s21yj / 用具
            :mod (s21sx / 摄影)
            :mod (s21zs / 数码制式))
        :mod (s21qm / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22sq / 申请-01
    :ARG0 (s22cs / company :name (s22csn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22cb / 创办-01
        :ARG0 s22cs
        :ARG1 (s22ch / 频道
            :quant 1
            :unit (s22u / 条)
            :mod (s22ling / 另)
            :mod (s22qg / 全国性)
            :mod (s22sf / 收费)
            :mod (s22dsh / 电视)
            :ARG0-of (s22bf / 播放-01
                :ARG1 (s22jm / 节目
                    :medium (s22pth / language :name (s22pthn / name :op1 "普通话")))
                :mod (s22zy / 主要)
                :aspect habitual)))
    :ARG2 (s22crtc / government-organization :name (s22crtcn / name :op1 "CRTC"))
    :manner (s22mz / 名义
        :mod (s22tv / broadcast-program
            :name (s22tvn / name :op1 "Talentvision" :op2 "II")))
    :temporal (s22d / date-entity :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23pi / 批-01
        :ARG1 (s23sq / 申请-01 :aspect performance)
        :mod (s23zc / 曾)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23qb / 启-01
        :ARG0 (s23ds / 台 :mod (s23g / 该))
        :polarity -
        :mod (s23yz / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24sq / 申请-01
        :ARG0 (s24xs / company :name (s24xsn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cb / 创办-01
            :ARG0 s24xs
            :ARG1 (s24tv / broadcast-program
                :name (s24tvn / name :op1 "Talentvision" :op2 "II")))
        :mod (s24sui / 遂)
        :mod (s24cx / 重新)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24pi / 批-01
        :ARG1 (s24sq2 / 申请-01 :aspect performance)
        :mod (s24cz / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24qi / 启-01
        :ARG1 (s24bo / 播-01 :aspect habitual)
        :manner (s24mz / 名义
            :mod (s24tv2 / broadcast-program
                :name (s24tvn2 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :mod (s24zz / 再)
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25ch / 频道
            :mod (s25zh / 主)
            :possessor (s25c / company
                :name (s25cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25dsj / 电视剧 :quant 3 :unit (s25u / 套))
        :frequency (s25m / 每天)
        :mod (s25zd / 重点)
        :temporal (s25x / 现时)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25dsj
        :ARG2 (s25and / and
            :op1 (s25cn2 / country-region :name (s25cnn2 / name :op1 "中国大陆"))
            :op2 (s25tw / country-region :name (s25twn / name :op1 "台湾")))
        :mod (s25zy / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26p / 播放-01
        :ARG1 (s26dsj / 电视剧
            :mod (s26g / 该)
            :quant 3
            :unit (s26u / 文件))
        :mod (s26y / 亦)
        :frequency (s26r / rate-entity-91
            :ARG1 2
            :ARG2 (s26tq / temporal-quantity :quant 1 :unit (s26t / 天)))
        :purpose (s26and / and
            :op1 (s26pei / 配合-01
                :ARG1 (s26cv / 覆盖-01
                    :ARG0 (s26t2 / 台 :mod (s26g2 / 该))
                    :ARG1 (s26dl / 两岸 :mod (s26dx / 东西))
                    :medium (s26xh / 讯号 :mod (s26dy / 单一))
                    :aspect state)
                :aspect performance)
            :op2 (s26yh / 迎合-01
                :ARG1 (s26gz / 观众
                    :mod (s26sq / 时区 :mod (s26bt / 不同)))
                :aspect state))
        :aspect habitual))

# ::snt 27
# sentence level graph:
(s27a / subtract-91
    :ARG1 (s27h / have-91
        :ARG1 (s27cs / company :name (s27csn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s27jm / 节目
            :mod (s27dsj / 电视)
            :ARG1-of (s27zz / 自制-01 :ARG0 s27cs))
        :mod (s27y / 亦)
        :purpose (s27mz / 满足-01
            :ARG1 (s27tk / 条款
                :ARG1-of (s27dx / 定下-01
                    :ARG0 (s27cr / government-organization :name (s27crn / name :op1 "CRTC"))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :ARG2 (s27gm / 购入-01
        :ARG1 (s27jmm / 节目 :mod (s27dsj2 / 电视))
        :source (s27hw / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28bf / 播放-01
        :ARG1 (s28jm / broadcast-program
            :name (s28jmn / name :op1 "晚间" :op2 "新闻")
            :mod (s28zz / 自制)
            :possessor (s28cs / company
                :name (s28csn / name :op1 "城市" :op2 "电视")))
        :temporal (s28d0 / date-entity
            :time (s28t0 / 19h30m)
            :dayperiod (s28pp / 晚))
        :frequency (s28mw / 每晚)
        :mod (s28xs / 现时)
        :aspect habitual)
    :op2 (s28id / identity-91
        :ARG1 (s28cd / 长度
            :possessor s28jm
            :mod (s28gz / 工作日))
        :ARG2 (s28tq / temporal-quantity :quant 1 :unit (s28u / 小时))
        :aspect state)
    :op3 (s28id2 / identity-91
        :ARG1 (s28cd2 / 长度
            :possessor s28jm
            :mod (s28zm / 周末))
        :ARG2 (s28tq2 / temporal-quantity :quant 0.5 :unit (s28u2 / 小时))
        :aspect state)
    :op4 (s28hf / 回放-00
        :ARG1 s28jm
        :temporal (s28dd / and
            :op1 (s28d1 / date-entity :dayperiod (s28p2 / 晚) :time (s28t2 / 23h30m))
            :op2 (s28d2 / date-entity :weekday (s28w1 / 星期六) :time (s28t3 / 23h40m))
            :op3 (s28d3 / date-entity :weekday (s28w2 / 星期日) :time (s28t4 / 23h50m)))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29zz / 制作-01
        :ARG1 (s29jm / 节目)
        :place (s29zb / 直播室
            :part-of (s29sc / market
                :name (s29scn / name :op1 "列治文" :op2 "时代坊")))
        :aspect performance)
    :op2 (s29dz / 担任-01
        :ARG0 (s29and / and
            :op1 (s29p1 / person :name (s29pn1 / name :op1 "邱荣"))
            :op2 (s29p2 / person :name (s29pn2 / name :op1 "叶一滔"))
            :op3 (s29p3 / person :name (s29pn3 / name :op1 "成松子")))
        :ARG1 (s29zb2 / 主播)
        :manner (s29lz / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30yj / 引入-01
        :ARG0 (s30cs / company :name (s30csn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30and / and
            :op1 (s30n1 / 节目
                :mod (s30xw1 / 新闻)
                :possessor (s30cc / company
                    :name (s30ccn / name :op1 "中央" :op2 "电视台")
                    :place (s30ccc / country :name (s30ccn2 / name :op1 "中国"))))
            :op2 (s30n2 / 节目
                :mod (s30xw2 / 新闻)
                :possessor (s30tb / company
                    :name (s30tbn / name :op1 "TVBS")
                    :place (s30tbc / country-region :name (s30tbn2 / name :op1 "台湾")))))
        :instrument (s30jsf / 技术 :mod (s30wx / 卫星))
        :aspect performance)
    :op2 (s30bc / 播出-01
        :ARG1 s30and
        :temporal (s30sj / 时间 :mod (s30xl / 下列))
        :aspect performance)
    :op3 (s30zy / 自制-01
        :ARG0 s30cs
        :ARG1 (s30jmz / 节目 :mod (s30zl / 种类 :mod (s30qt / 其它)))
        :aspect performance)
    :op4 (s30in / include-91
        :ARG1 (s30lst / and
            :op1 (s30p1 / broadcast-program
                :name (s30pn1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
            :op2 (s30p2 / broadcast-program
                :name (s30pn2 / name :op1 "城市" :op2 "大" :op3 "视界"))
            :op3 (s30p3 / broadcast-program
                :name (s30pn3 / name :op1 "专家" :op2 "来" :op3 "开讲"))
            :op4 (s30p4 / broadcast-program
                :name (s30pn4 / name :op1 "枫华" :op2 "博览"))
            :op5 (s30p5 / broadcast-program
                :name (s30pn5 / name :op1 "都市" :op2 "有约"))
            :op6 (s30p6 / broadcast-program
                :name (s30pn6 / name :op1 "新" :op2 "枫采"))
            :op7 (s30p7 / broadcast-program
                :name (s30pn7 / name :op1 "家国" :op2 "纵横"))
            :op8 (s30p8 / broadcast-program
                :name (s30pn8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))
        :ARG2 s30jmz
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31jx / 介乎-01
        :ARG0 (s31sy / 时段
            :medium (s31hy / language :name (s31hyn / name :op1 "韩语"))
            :possessor (s31cs / company :name (s31csn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31r1 / range
            :op1 (s31d1 / date-entity :time 10h00m)
            :op2 (s31d2 / date-entity :time 12h00m))
        :aspect state)
    :op2 (s31jx2 / 介乎-01
        :ARG0 (s31vn / 节目
            :medium (s31vnl / language :name (s31vnn / name :op1 "越南语")))
        :ARG1 (s31r2 / range
            :op1 (s31d3 / date-entity :time 01h30m)
            :op2 (s31d4 / date-entity :time 04h00m))
        :aspect state)
    :op3 (s31bf / 播放-01
        :ARG1 s31vn
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1sh)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2s)
               (s2i :overlap s2y)
               (document-creation-time :overlap s3ca)
               (s3ca :overlap s3id)
               (s3id :overlap s3b1)
               (s3ca :overlap s3rc)
               (s3ca :overlap s3bo)
               (s3bo :overlap s3qb)
               (document-creation-time :overlap s3x)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4bo)
               (s4d :overlap s4sh)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6c)
               (document-creation-time :before s6d)
               (s6d :contained s6gt)
               (s6gt :overlap s6f)
               (s6d :contained s6q)
               (s6q :overlap s6b)
               (document-creation-time :overlap s7x)
               (s7x :overlap s7g)
               (s7x :overlap s7f)
               (s7x :overlap s7h)
               (document-creation-time :before s8y)
               (s8y :contained s8d)
               (document-creation-time :before s8dn)
               (s8dn :contained s8a2)
               (s8a2 :overlap s8b)
               (s8a2 :overlap s8c)
               (document-creation-time :before s9d)
               (s9d :contained s9s)
               (document-creation-time :before s9d2)
               (s9d2 :contained s9pi)
               (s9pi :before s9cb)
               (document-creation-time :before s10dn)
               (s10dn :contained s10c)
               (s10c :overlap s10s)
               (s10c :overlap s10r)
               (s10r :overlap s10z)
               (s10r :overlap s10jz)
               (s10r :overlap s10jr1)
               (s10c :overlap s10xz)
               (s10xz :overlap s10lu)
               (s10xz :overlap s10nei)
               (s10xz :overlap s10qb2)
               (s10xz :after s10wz)
               (document-creation-time :before s11y)
               (s11y :contained s11a)
               (s11a :overlap s11b)
               (s11a :overlap s11e)
               (document-creation-time :before s12tt)
               (s12tt :contained s12b)
               (s12b :after s12c)
               (s12c :overlap s12g1)
               (s12c :overlap s12g2)
               (document-creation-time :before s13l)
               (s13l :overlap s13id)
               (s13l :overlap s13kz)
               (s13kz :overlap s13bf)
               (s13l :overlap s13zz)
               (s13gz :after s13l)
               (document-creation-time :before s14d)
               (s14d :contained s14a)
               (s14a :overlap s14s)
               (s14a :overlap s14f)
               (document-creation-time :before s15dt)
               (s15dt :contained s15p)
               (s15p :overlap s15z)
               (s15p :overlap s15j)
               (document-creation-time :before s16hl)
               (s16hl :contained s16c)
               (s16c :overlap s16bd)
               (s16bd :overlap s16wy)
               (s16wy :overlap s16fq)
               (s16bd :after s16jx)
               (document-creation-time :before s17d1)
               (s17d1 :contained s17zh)
               (s17jk :after s17zh)
               (s17jk :overlap s17zz)
               (s17zh :overlap s17zy)
               (s17zh :overlap s17gz)
               (document-creation-time :before s18d)
               (s18d :overlap s18dw)
               (s18d :overlap s18bf)
               (document-creation-time :before s19d)
               (s19d :contained s19a)
               (s19a :overlap s19gg)
               (document-creation-time :before s20d)
               (s20d :contained s20p)
               (document-creation-time :before s20d2)
               (s20d2 :contained s20k)
               (s20p :overlap s20sq)
               (s20k :overlap s20bf)
               (document-creation-time :before s21d)
               (s21d :contained s21m)
               (s21m :overlap s21cy)
               (document-creation-time :before s22d)
               (s22d :contained s22sq)
               (s22sq :overlap s22cb)
               (s22cb :overlap s22bf)
               (document-creation-time :before s23d)
               (s23d :contained s23pi)
               (s23pi :overlap s23sq)
               (s23pi :overlap s23qb)
               (document-creation-time :before s24d)
               (s24d :contained s24sq)
               (s24sq :overlap s24cb)
               (document-creation-time :before s24d2)
               (s24d2 :contained s24pi)
               (s24pi :overlap s24sq2)
               (document-creation-time :before s24d3)
               (s24d3 :contained s24qi)
               (s24qi :overlap s24bo)
               (document-creation-time :overlap s25p)
               (s25p :overlap s25g)
               (document-creation-time :overlap s25x)
               (document-creation-time :overlap s26p)
               (s26p :overlap s26cv)
               (s26p :overlap s26yh)
               (s26p :overlap s26pei)
               (document-creation-time :overlap s27h)
               (s27h :overlap s27gm)
               (s27h :overlap s27mz)
               (s27mz :overlap s27dx)
               (document-creation-time :overlap s28bf)
               (s28bf :overlap s28id)
               (s28bf :overlap s28id2)
               (s28bf :overlap s28hf)
               (document-creation-time :overlap s28d0)
               (document-creation-time :overlap s29zz)
               (s29zz :overlap s29dz)
               (document-creation-time :overlap s30yj)
               (s30yj :overlap s30bc)
               (s30yj :overlap s30zy)
               (s30yj :overlap s30in)
               (document-creation-time :overlap s30sj)
               (document-creation-time :overlap s31jx)
               (s31jx :overlap s31jx2)
               (s31jx2 :overlap s31bf))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1sh)
            (author :full-affirmative s2i)
            (author :full-affirmative s2s)
            (author :full-affirmative s2y)
            (author :full-affirmative s3ca)
            (author :full-affirmative s3id)
            (author :neutral-affirmative s3rc)
            (author :full-affirmative s3bo)
            (author :full-affirmative s3qb)
            (author :full-affirmative s4d)
            (author :full-affirmative s4bo)
            (author :full-negative s4sh)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6gt)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7g)
            (author :full-affirmative s7f)
            (author :full-affirmative s7h)
            (author :full-negative s8a2)
            (author :full-affirmative s8b)
            (author :full-affirmative s8c)
            (author :full-affirmative s8d)
            (author :full-affirmative s9s)
            (author :full-affirmative s9pi)
            (author :full-affirmative s9cb)
            (author :full-affirmative s10s)
            (author :full-affirmative s10c)
            (author :full-affirmative s10r)
            (author :partial-negative s10z)
            (author :full-affirmative s10jz)
            (author :full-affirmative s10jr1)
            (author :full-affirmative s10xz)
            (author :full-negative s10lu)
            (author :partial-negative s10wz)
            (author :full-affirmative s10qb2)
            (author :full-affirmative s11a)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :full-affirmative s12g1)
            (author :full-affirmative s12g2)
            (author :full-affirmative s13l)
            (author :full-affirmative s13gz)
            (author :full-affirmative s13id)
            (author :full-affirmative s13kz)
            (author :full-affirmative s13bf)
            (author :neutral-affirmative s13zz)
            (author :full-affirmative s14a)
            (author :full-affirmative s14s)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15z)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16bd)
            (author :full-negative s16wy)
            (author :full-negative s16fq)
            (author :full-affirmative s16jx)
            (author :full-affirmative s17jk)
            (author :full-affirmative s17zh)
            (author :full-affirmative s17zz)
            (author :full-affirmative s17zy)
            (author :full-affirmative s17gz)
            (author :full-affirmative s18d)
            (author :full-affirmative s18dw)
            (author :full-affirmative s18bf)
            (author :full-affirmative s19a)
            (author :full-affirmative s19gg)
            (author :full-affirmative s20p)
            (author :full-affirmative s20sq)
            (author :full-affirmative s20k)
            (author :full-affirmative s20bf)
            (author :full-affirmative s21m)
            (author :full-affirmative s21cy)
            (author :full-affirmative s22sq)
            (author :full-affirmative s22cb)
            (author :full-affirmative s22bf)
            (author :full-affirmative s23pi)
            (author :full-affirmative s23sq)
            (author :full-negative s23qb)
            (author :full-affirmative s24sq)
            (author :full-affirmative s24cb)
            (author :full-affirmative s24pi)
            (author :full-affirmative s24sq2)
            (author :full-affirmative s24qi)
            (author :full-affirmative s24bo)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :neutral-affirmative s26p)
            (author :full-affirmative s26pei)
            (author :full-affirmative s26yh)
            (author :full-affirmative s27h)
            (author :full-affirmative s27gm)
            (author :full-affirmative s27mz)
            (author :full-affirmative s27dx)
            (author :full-affirmative s28bf)
            (author :full-affirmative s28id)
            (author :full-affirmative s28id2)
            (author :full-affirmative s28hf)
            (author :full-affirmative s29zz)
            (author :full-affirmative s29dz)
            (author :full-affirmative s30yj)
            (author :full-affirmative s30bc)
            (author :full-affirmative s30zy)
            (author :full-affirmative s30in)
            (author :full-affirmative s31jx)
            (author :full-affirmative s31jx2)
            (author :full-affirmative s31bf))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s10t)
            (s10t :same-entity s13cs)
            (s13cs :same-entity s14c)
            (s14c :same-entity s15t)
            (s15t :same-entity s17cs)
            (s17cs :same-entity s19cs)
            (s19cs :same-entity s19qi)
            (s19cs :same-entity s20cs)
            (s20cs :same-entity s21t)
            (s21t :same-entity s22cs)
            (s22cs :same-entity s23ds)
            (s23ds :same-entity s25c)
            (s25c :same-entity s26t2)
            (s26t2 :same-entity s27cs)
            (s27cs :same-entity s28cs)
            (s28cs :same-entity s30cs)
            (s30cs :same-entity s31cs)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10ws)
            (s9dj :same-entity s10dj)
            (s9co :same-entity s10co)
            (s10co :same-entity s11zw)
            (s11zw :same-entity s12zw)
            (s11tv :same-entity s12gt)
            (s4xs :same-entity s12ns)
            (s12ns :same-entity s14x)
            (s14x :same-entity s18x)
            (s18x :same-entity s21xs)
            (s11c :same-entity s14g)
            (s14g :same-entity s16x)
            (s16x :same-entity s24xs)
            (s14b :same-entity s15lc)
            (s6v :same-entity s9c)
            (s9c :same-entity s12cr)
            (s12cr :same-entity s16cr)
            (s16cr :same-entity s19crtc)
            (s19crtc :same-entity s22crtc)
            (s22crtc :same-entity s27cr)
            (s22ch :same-entity s24tv)
            (s3c2 :same-entity s24tv2)
            (s28jm :same-entity s29jm)
            (s19a :same-event s20sq)
            (s22sq :same-event s23sq))
    )

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台 :quant 1 :unit (s1u / 间) :mod (s1f / 收费) :place (s1ca / country :name (s1cn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01 :temporal (s1sh / 时段 :mod (s1x / 大部分)) :medium (s1l / language :name (s1ln / name :op1 "普通话")) :aspect habitual)
    :op3 (s1se / 设-01 :mod (s1bi / 并) :ARG1 (s1and / and :op1 (s1h1 / 时段 :medium (s1k / language :name (s1kn / name :op1 "韩语"))) :op2 (s1h2 / 时段 :medium (s1v / language :name (s1vn / name :op1 "越南语")))) :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东 :possessor (s2t / 台 :mod (s2ge / 该)) :ARG1-of (s2h / have-degree-91 :ARG2 (s2d / 大) :ARG3 (s2z / 最)))
        :ARG2 (s2c / company :name (s2cn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团") :part-of (s2p / company :name (s2pn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2sh / 设-01 :ARG1 (s2hq / 总部) :ARG3 (s2l / city :name (s2ln / name :op1 "列治文") :part-of (s2r / local-region :name (s2rn / name :op1 "大" :op2 "温哥华" :op3 "地区"))) :aspect state)
    :op3 (s2sy / 设有-01 :ARG1 (s2fb / 分部) :mod (s2b / 并) :place (s2lz / city :name (s2lzn / name :op1 "列治文山") :part-of (s2dt / local-region :name (s2dtn / name :op1 "大" :op2 "多伦多" :op3 "地区"))) :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h / 设有-01 :ARG0 (s3t / 台 :mod (s3g / 该)) :ARG1 (s3f / 频道 :quant 2 :unit (s3u / 条)) :temporal (s3x / 现时) :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3f
        :ARG2 (s3an / and
            :op1 (s3m / 频道 :mod (s3zz / 主) :ARG1-of (s3pa / 播放-01 :manner (s3b / 标清) :aspect habitual))
            :op2 (s3hd / broadcast-program :name (s3hdn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台") :ARG1-of (s3pb / 播放-01 :manner (s3hg / 高清) :aspect habitual)))
        :aspect state)
    :op3 (s3r / 接收-01 :ARG1 s3m :place (s3q / 全国) :medium (s3ma / and :op1 (s3w1 / 电视 :mod (s3y1 / 有线)) :op2 (s3w2 / 电视 :mod (s3y2 / 宽带)) :op3 (s3w3 / 电视 :mod (s3y3 / 卫星))) :aspect performance)
    :op4 (s3pl / 播放-01 :ARG1 s3hd :temporal (s3c / 初期 :op1 (s3qq / 启-01 :ARG1 (s3bb / 播-01 :aspect habitual))) :place (s3sys / 系统 :mod (s3wd / 电视 :mod (s3wb / 宽带)) :possessor (s3bell / company :name (s3bn / name :op1 "贝尔" :op2 "公司"))) :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01 :ARG1 (s4f / 频道 :quant 2 :unit (s4u / 条) :possessor (s4cc / company :name (s4cn / name :op1 "城市" :op2 "电视"))) :ARG2 (s4m / 频道 :mod (s4zz / 主) :possessor (s4xt / company :name (s4xn / name :op1 "新" :op2 "时代" :op3 "电视") :mod (s4sm / 姊妹))) :aspect state)
    :op2 (s4b / 播放-01 :ARG1 s4f :manner (s4ge / 各自) :medium (s4sig / 讯号 :mod (s4tong / 同一)) :place (s4qg / 全国) :aspect habitual)
    :op3 (s4bu / 设-01 :polarity - :ARG1 (s4and / and :op1 (s4jd / 版 :mod (s4ja / 加东)) :op2 (s4jx / 版 :mod (s4jx2 / 加西))) :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02 :ARG0 (s5h / 历史 :possessor (s5c / company :name (s5cn / name :op1 "城市" :op2 "电视"))) :ARG1 (s5w / company :name (s5wn / name :op1 "世界" :op2 "电视") :place (s5v / city :name (s5vn / name :op1 "温哥华"))) :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01 :ARG0 (s6p / person :name (s6pn / name :op1 "刘天均")) :ARG1 (s6t / 台 :mod (s6g / 该)) :aspect performance)
    :op2 (s6g2 / 获-01 :ARG0 s6t :ARG1 (s6f / 发放-01 :ARG0 (s6o / government-organization :name (s6on / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "CRTC")) :ARG1 (s6lic / 牌照 :mod (s6d / 地区性) :mod (s6sh / 收费) :mod (s6tv / 电视)) :aspect performance) :temporal (s6y / date-entity :year 1982) :aspect performance)
    :op3 (s6q / 启-01 :ARG1 (s6b / 播-01 :ARG0 s6t :aspect performance) :temporal (s6tn / 同年) :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 限于-01 :ARG0 (s7r / 广播-01 :ARG0 (s7c / company :name (s7cn / name :op1 "世界" :op2 "电视"))) :ARG1 (s7p / province :name (s7pn / name :op1 "卑诗省")) :aspect state)
    :op2 (s7s / 服务-01 :ARG0 s7c :ARG1 (s7soc / 社群 :mod (s7mi / 少数族裔) :place (s7in / 省 :mod (s7nei / 内))) :medium (s7lang / 语言 :example (s7ex / and :op1 (s7l1 / language :name (s7n1 / name :op1 "粤语")) :op2 (s7l2 / language :name (s7n2 / name :op1 "国语")) :op3 (s7l3 / language :name (s7n3 / name :op1 "旁遮普语")) :op4 (s7d / 等))) :aspect state)
    :op3 (s7set / 设-01 :ARG1 (s7hq / 总部) :ARG3 (s7rd / road :name (s7rdn / name :op1 "甘比街") :part-of (s7city / city :name (s7cityn / name :op1 "温哥华" :op2 "市"))) :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01 :polarity - :ARG1 (s8bf / 播放-01 :ARG0 (s8t / 台 :mod (s8g / 该)) :ARG1 (s8ad / 广告) :aspect state) :temporal (s8dy / 当年) :mod (s8b / 并))
    :op2 (s8l / 来自-01 :ARG1 (s8ic / 收入) :ARG2 (s8f / 收费 :mod (s8h / 户 :mod (s8dd / 定义))) :aspect state)
    :op3 (s8cq / 取消-01 :ARG1 (s8xz / 限制 :mod (s8cc / 此)) :temporal (s8y / date-entity :year 1992) :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 申请-01 :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视")) :ARG1 (s9l / 牌照 :mod (s9q / 全国性) :mod (s9z / 中文) :mod (s9e / 收费) :mod (s9t / 电视)) :ARG2 (s9crtc / government-organization :name (s9crn / name :op1 "CRTC")) :temporal (s9d1 / date-entity :year 1983) :aspect performance)
    :ARG2 (s9c / 批-01 :ARG0 (s9dg / 当局) :ARG1 (s9lic2 / 牌照 :mod (s9ci / 此)) :ARG2 (s9co / company :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司") :ARG1-of (s9cr / 创办-01 :ARG0 (s9cp / person :name (s9cpn / name :op1 "章建国") :ARG1-of (s9rel / have-rel-role-91 :ARG2 (s9cx / person :name (s9cxn / name :op1 "章小蕙")) :ARG3 (s9f / 父))) :place (s9to / city :name (s9ton / name :op1 "多伦多")) :aspect performance)) :temporal (s9d2 / date-entity :year 1984) :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10j / 见-01 :mod (s10yo / 又) :ARG1 (s10c / 处于-01 :ARG0 (s10b / 业 :mod (s10cn / country :name (s10cnn / name :op1 "加拿大")) :mod (s10tv / 电视) :mod (s10gb / 广播)) :ARG1 (s10st / 阶段 :mod (s10qb / 起步)) :temporal (s10dy / 当年) :aspect state) :aspect state)
    :op2 (s10r / have-reason-91
        :ARG1 (s10jr / 加入-02 :ARG1 (s10tk / 条款) :ARG2 (s10lic / 牌照 :possessor (s10ct / company :name (s10ctn / name :op1 "中文" :op2 "电视"))) :aspect performance)
        :ARG2 (s10sy / 认为-01 :ARG0 (s10dg / 当局) :ARG1 (s10zk / 支持-01 :ARG0 (s10rg / local-region :name (s10rgn / name :op1 "温哥华" :op2 "地区")) :ARG1 (s10tv2 / 电视台 :quant 2 :unit (s10u / 间) :mod (s10zw / 中文) :ARG1-of (s10jz / 竞争-01 :mod (s10xh / 相互)))) :aspect state))
    :op3 (s10rc / have-cause-91
        :ARG1 (s10wd / 维持-01 :ARG0 (s10wc / company :name (s10wcn / name :op1 "世界" :op2 "电视")) :ARG1 (s10dw / 地位 :mod (s10ysw / 唯一) :possessor (s10ptv / 台 :mod (s10zw2 / 中文) :place (s10sb / 省 :mod (s10sn / 内)))) :aspect state)
        :ARG2 (s10xz / 限制-01 :ARG1 (s10tb / 台 :mod (s10gg / 该)) :ARG2 (s10ld / 落地-01 :polarity - :place (s10bc / province :name (s10bcn / name :op1 "卑诗省")) :temporal (s10nei / 内 :op1 (s10tq / temporal-quantity :quant 2 :unit (s10ny / 年))) :aspect performance) :aspect performance)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 宣布-01 :ARG0 (s11g / company :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团") :possessor (s11p / person :name (s11pn / name :op1 "冯永发") :mod (s11m / 商人 :mod (s11hu / 华裔) :mod (s11wh / 温哥华)))) :ARG1 (s11k / 收购-01 :ARG0 s11g :ARG1 (s11z / 资产 :possessor (s11zz / company :name (s11zn / name :op1 "中文" :op2 "电视"))) :ARG2 (s11mq / monetary-quantity :quant 9250000 :unit (s11u / 加元)) :aspect performance) :temporal (s11dy / date-entity :year 1992) :aspect performance)
    :op2 (s11b / 收购-01 :ARG0 s11g :ARG1 (s11tg / company :name (s11tgn / name :op1 "国泰" :op2 "电视")) :ARG2 (s11mq2 / monetary-quantity :quant 3800000 :unit (s11u2 / 元)) :temporal (s11t / 同时) :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 批-01 :ARG0 (s12c / government-organization :name (s12cn / name :op1 "CRTC")) :ARG1 (s12tr / 交易 :quant 2 :unit (s12u / 项)) :temporal (s12d / and :op1 (s12d1 / date-entity :year 1993 :month 10) :op2 (s12d2 / date-entity :month 12)) :mod (s12f / 分别) :aspect performance)
    :op2 (s12g / 进行-01 :ARG1 (s12h / 改组-01 :ARG1 (s12two / 台 :quant 2 :unit (s12u2 / 台))) :mod (s12sui / 随后) :mod (s12yi / 亦) :aspect performance)
    :op3 (s12j / 改组-01 :ARG1 (s12l / 牌照 :mod (s12rg / 地区性) :mod (s12dt / 电视) :ARG0-of (s12sb / 属-02 :ARG1 (s12kt / company :name (s12kn / name :op1 "国泰" :op2 "电视")) :mod (s12y / 原))) :end-state (s12cy / company :name (s12cyn / name :op1 "城市" :op2 "电视")) :aspect performance)
    :op4 (s12k / 改组-01 :ARG1 (s12m / 牌照 :mod (s12nn / 全国性) :mod (s12dz / 电视) :ARG0-of (s12sp / 属-02 :ARG1 (s12zw / company :name (s12zwn / name :op1 "中文" :op2 "电视")) :mod (s12yy / 原))) :end-state (s12xs / company :name (s12xsn / name :op1 "新" :op2 "时代" :op3 "电视")) :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13c / 限于-01 :ARG0 (s13d / 广播-01 :ARG0 (s13e / company :name (s13en / name :op1 "城市" :op2 "电视"))) :ARG1 (s13f / 内 :op1 (s13g / province :name (s13gn / name :op1 "卑诗省"))) :aspect state)
        :op2 (s13h / 服务-01 :ARG0 s13e :mod (s13j / 主要) :medium (s13jk / and :op1 (s13jl / language :name (s13jn / name :op1 "粤语")) :op2 (s13jm / language :name (s13jo / name :op1 "普通话"))) :aspect state)
        :op3 (s13k / 开始-01 :ARG0 s13e :ARG1 (s13l / 播放-01 :ARG0 s13e :ARG1 (s13m / 节目 :possessor (s13n / company :name (s13nn / name :op1 "亚洲" :op2 "电视"))) :aspect habitual) :aspect performance))
    :ARG2 (s13q / 制作-01 :ARG0 s13e :ARG1 (s13r / 节目 :mod (s13s / 本地) :quant (s13t / 一些)) :mod (s13u / 也) :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01 :ARG0 (s14g / company :name (s14gn / name :op1 "新" :op2 "时代" :op3 "集团")) :ARG1 (s14s / 售-01 :ARG0 s14g :ARG1 (s14c / company :name (s14cn / name :op1 "城市" :op2 "电视")) :ARG2 (s14r / company :name (s14rn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团")) :purpose (s14d / 发展-05 :ARG0 s14g :ARG1 (s14t / company :name (s14tn / name :op1 "新" :op2 "时代" :op3 "电视")) :manner (s14j / 集中)) :aspect process) :temporal (s14y / date-entity :year 1995) :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01 :ARG0 (s15r / company :name (s15rn / name :op1 "罗渣士")) :ARG1 (s15t / 转型-01 :ARG1 (s15z / thing :refer-person 3rd :refer-number singular) :source (s15s / 电视台 :mod (s15y / 有线)) :end-state (s15f / 频道 :mod (s15g / 地面) :mod (s15h / 广播)) :aspect process) :temporal (s15dt / 当时) :aspect endeavor)
    :op2 (s15j / 加入-02 :ARG1 (s15jk / 节目 :mod (s15tv / 电视) :medium (s15l / 语言 :quant 11 :unit (s15u / 种))) :aspect process))

# ::snt 16
# sentence level graph:
(s16a / but-91
    :ARG1 (s16c / 改变-01 :ARG0 (s16d / company :name (s16dn / name :op1 "新" :op2 "时代")) :ARG1 (s16cc / 初衷) :temporal (s16h / 后来) :aspect performance)
    :ARG2 (s16r / have-reason-91
        :ARG1 (s16e / 告吹-00 :ARG1 (s16f / 计划-01 :ARG0 s16d :aspect endeavor) :aspect performance)
        :ARG2 (s16g / 表示-01 :ARG0 s16d :ARG1 (s16k / 无意-01 :ARG0 s16d :ARG1 (s16x / 放弃-01 :ARG0 s16d :ARG1 (s16l / 牌照 :possessor (s16cy / company :name (s16cyn / name :op1 "城市" :op2 "电视"))) :aspect performance) :aspect state) :place (s16hr / 听证会 :mod (s16org / government-organization :name (s16orn / name :op1 "CRTC"))) :aspect performance)))

# ::snt 17
# sentence level graph:
(s17r / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17g / 进行-01 :ARG1 (s17gg / 改革-01 :ARG1 (s17cc / company :name (s17cn / name :op1 "城市" :op2 "电视"))) :mod (s17z / 再度) :aspect performance)
        :op2 (s17t / 转型-01 :ARG1 s17cc :end-state (s17ch / 频道 :mod (s17all / 全) :medium (s17lpt / language :name (s17ptn / name :op1 "普通话"))) :temporal (s17dt / date-entity :year 1998 :month 6 :day 1) :aspect performance)
        :op3 (s17tr / 转移-01 :ARG1 (s17dx / 对象) :ARG2 (s17goal / 移民 :mod (s17cnn / 中国) :ARG0-of (s17jk / 讲-01 :ARG1 (s17pt / language :name (s17ptn2 / name :op1 "普通话")))) :ARG3 (s17hk / 移民 :mod (s17hkc / 香港) :ARG0-of (s17jk2 / 讲-01 :ARG1 (s17yy / language :name (s17yyn / name :op1 "粤语")))) :aspect performance)
        :op4 (s17gb / 改为-01 :ARG1 s17cc :ARG2 (s17bf / 播放-01 :ARG0 s17cc :ARG1 (s17nn / 节目 :ARG1-of (s17zz / 制作-01 :ARG0 (s17tvt / and :op1 (s17tvt1 / 电视台 :place (s17cr / country :name (s17crn / name :op1 "中国大陆"))) :op2 (s17tvt2 / 电视台 :place (s17tw / country-region :name (s17twn / name :op1 "台湾")))))) :aspect performance))
    :ARG2 (s17b / 增加-01 :ARG1 (s17m / 移民 :source (s17mm / and :op1 (s17cn2 / country :name (s17cn3 / name :op1 "中国")) :op2 (s17tw2 / country-region :name (s17tw3 / name :op1 "台湾"))) :ARG1-of (s17op / 操-01 :ARG1 (s17pt2 / language :name (s17pt3 / name :op1 "普通话")))) :manner (s17lz / 逐渐) :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 顶替-01 :ARG1 (s18n / company :name (s18nn / name :op1 "新" :op2 "时代" :op3 "电视")) :ARG2 (s18m / 市场 :mod (s18k / 电视) :possessor (s18j / 移民 :mod (s18h / 香港) :ARG0-of (s18g / 讲-01 :ARG1 (s18f / language :name (s18fn / name :op1 "粤语"))))) :aspect state)
    :op2 (s18c / 掉往-00 :ARG1 (s18d / 节目 :mod (s18e / 小部分) :possessor (s18x / company :name (s18xn / name :op1 "亚洲" :op2 "电视")) :mod (s18y / 香港)) :goal s18n :mod (s18z / 亦) :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01 :ARG0 (s19c / company :name (s19cn / name :op1 "城市" :op2 "电视")) :ARG1 (s19b / 改为-01 :ARG1 (s19l / 牌照 :possessor s19c) :ARG2 (s19n / 电视 :mod (s19q / 全国性) :mod (s19w / 收费)) :source (s19o / 电视 :mod (s19p / 地区性) :mod (s19r / 收费)) :aspect process) :ARG2 (s19k / government-organization :name (s19kn / name :op1 "CRTC")) :temporal (s19d / date-entity :year 2000) :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 批-01 :ARG1 (s20p / 申请-01 :aspect performance) :temporal (s20d / date-entity :year 2001 :month 5) :aspect performance)
    :op2 (s20c / 开始-01 :ARG0 (s20cc / company :name (s20cn / name :op1 "城市" :op2 "电视")) :ARG1 (s20e / 播放-01 :ARG0 s20cc :place (s20f / 全国) :aspect performance) :mod (s20g / 亦) :temporal (s20h / date-entity :year 2001 :season (s20q / 秋季)) :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 迁至-01 :ARG0 (s21t / 台 :mod (s21g / 该)) :ARG1 (s21h / 总部 :possessor (s21t2 / company :name (s21t2n / name :op1 "新" :op2 "时代" :op3 "集团")) :mod (s21j / 加西) :mod (s21w / 温哥华)) :ARG2 (s21mall / building :name (s21mn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")) :source (s21old / 旧址 :part-of (s21rd / road :name (s21rdn / name :op1 "百老汇" :op2 "西街") :part-of (s21cy / city :name (s21cyn / name :op1 "温哥华" :op2 "市")))) :companion (s21cc / company :name (s21ccn / name :op1 "新" :op2 "时代" :op3 "电视")) :temporal (s21d / date-entity :year 2006 :month 2) :aspect performance)
    :op2 (s21e / 采用-01 :ARG0 s21t :ARG1 (s21f / 用具 :mod (s21k / 摄影) :mod (s21l / 制式 :mod (s21m / 数码))) :mod (s21n / 全面) :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22p / 申请-01 :ARG0 (s22c / company :name (s22cn / name :op1 "城市" :op2 "电视")) :ARG1 (s22b / 创办-01 :ARG0 s22c :ARG1 (s22ch / 频道 :quant 1 :unit (s22u / 条) :mod (s22m / 另) :mod (s22nat / 全国性) :mod (s22cy / 收费) :mod (s22tv / 电视))) :ARG2 (s22crtc / government-organization :name (s22crn / name :op1 "CRTC")) :manner (s22ming / 名义 :op1 (s22tv2 / broadcast-program :name (s22tvn / name :op1 "Talentvision" :op2 "II"))) :temporal (s22d / date-entity :year 2008) :aspect performance)
    :op2 (s22q / 播放-01 :ARG0 s22c :ARG1 (s22nj / 节目 :medium (s22lg / language :name (s22lgn / name :op1 "普通话"))) :mod (s22zy / 主要) :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23a / 批-01 :ARG1 (s23ap / 申请-01 :aspect performance) :mod (s23zeng / 曾) :temporal (s23d / date-entity :year 2009) :aspect performance)
    :ARG2 (s23c / 启-01 :ARG0 (s23t / 台 :mod (s23g / 该)) :ARG1 (s23p / 播-01 :aspect habitual) :polarity - :mod (s23y / 一直) :aspect process))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 申请-01 :ARG0 (s24c / company :name (s24cn / name :op1 "新" :op2 "时代")) :ARG1 (s24d / 创办-01 :ARG1 (s24e / broadcast-program :name (s24en / name :op1 "Talentvision" :op2 "II"))) :mod (s24g / 遂) :mod (s24f / 重新) :temporal (s24h / date-entity :year 2012 :month 6) :aspect performance)
    :op2 (s24i / 批-01 :ARG1 s24b :mod (s24j / 再次) :temporal (s24k / date-entity :year 2013 :month 2) :aspect performance)
    :op3 (s24l / 启-01 :ARG0 s24c :ARG1 (s24m / 播-01 :aspect habitual) :mod (s24n / 再) :temporal (s24o / date-entity :year 2013 :month 5 :day 23) :manner (s24p / 名义 :op1 (s24q / broadcast-program :name (s24qn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))) :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 播放-01 :ARG0 (s25c / 频道 :mod (s25m / 主) :possessor (s25cc / company :name (s25ccn / name :op1 "城市" :op2 "电视"))) :ARG1 (s25tv / 电视剧 :quant 3 :unit (s25u / 套)) :manner (s25hz / 重点) :frequency (s25mm / 每天) :temporal (s25x / 现时) :aspect habitual)
    :op2 (s25g / 购自-01 :ARG1 s25tv :ARG2 (s25and / and :op1 (s25cn2 / country-region :name (s25cnn / name :op1 "中国大陆")) :op2 (s25tw / country-region :name (s25twn / name :op1 "台湾"))) :mod (s25zy / 主要) :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26f / 播放-01 :ARG1 (s26tv / 电视剧 :quant 3 :unit (s26u / 文件) :mod (s26g / 该)) :mod (s26yi / 亦) :frequency (s26r / rate-entity-91 :ARG1 2 :ARG2 (s26dd / temporal-quantity :quant 1 :unit (s26uu / 天))) :purpose (s26b / 配合-01 :ARG1 (s26c / 覆盖-01 :ARG2 (s26t / 台 :mod (s26g2 / 该)) :ARG1 (s26w / 两岸 :mod (s26d / 东西)) :medium (s26s / 讯号 :mod (s26e / 单一)) :aspect state)) :purpose (s26h / 迎合-01 :ARG0 s26f :ARG1 (s26aud / 观众 :mod (s26tz / 时区 :mod (s26dif / 不同)))) :aspect habitual))

# ::snt 27
# sentence level graph:
(s27a / subtract-91
    :ARG1 (s27b / 自制-01 :ARG0 (s27c / company :name (s27cn / name :op1 "城市" :op2 "电视")) :ARG1 (s27t / 节目 :mod (s27tv / 电视)) :mod (s27y / 亦) :purpose (s27d / 满足-01 :ARG0 s27c :ARG1 (s27e / 条款 :mod (s27h / 本地) :mod (s27i / 制作) :ARG1-of (s27f / 定下-01 :ARG0 (s27g / government-organization :name (s27gn / name :op1 "CRTC")))) :aspect state) :aspect habitual)
    :ARG2 (s27j / 购-01 :ARG0 s27c :ARG1 (s27k / 节目 :mod (s27kk / 电视)) :source (s27l / 海外) :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01 :ARG1 (s28p / broadcast-program :mod (s28z / 自制) :mod (s28n / 新闻) :name (s28nn / name :op1 "晚间" :op2 "新闻") :possessor (s28c / company :name (s28cn / name :op1 "城市" :op2 "电视"))) :frequency (s28m / 每晚) :temporal (s28d / date-entity :time (s28t / 19h30m)) :aspect habitual)
    :op2 (s28e / identity-91 :ARG1 (s28f / 长度 :mod (s28g / 节目) :mod (s28h / 工作日)) :ARG2 (s28i / temporal-quantity :quant 1 :unit (s28j / 小时)) :aspect state)
    :op3 (s28k / identity-91 :ARG1 (s28l / 长度 :mod (s28o / 周末)) :ARG2 (s28q / temporal-quantity :quant 0.5 :unit (s28r / 小时)) :aspect state)
    :op4 (s28s / 回放-00 :ARG1 s28p :temporal (s28u / date-entity :time (s28v / 23h30m)) :aspect performance)
    :op5 (s28w / 回放-00 :ARG1 s28p :temporal (s28aa / and :op1 (s28bb / date-entity :weekday (s28cc / 星期六) :time (s28dd / 23h40m)) :op2 (s28ee / date-entity :weekday (s28ff / 星期日) :time (s28gg / 23h50m))) :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 制作-01 :ARG1 (s29p / 节目) :place (s29r / 直播室 :part-of (s29bd / building :name (s29bn / name :op1 "列治文" :op2 "时代坊" :op3 "商场"))) :aspect habitual)
    :op2 (s29d / 担任-01 :ARG0 (s29e / and :op1 (s29f / person :name (s29fn / name :op1 "邱荣")) :op2 (s29g / person :name (s29gn / name :op1 "叶一滔")) :op3 (s29h / person :name (s29hn / name :op1 "成松子"))) :ARG1 (s29i / 主播) :manner (s29j / 轮流) :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 引入-01 :ARG0 (s30c / company :name (s30cn / name :op1 "城市" :op2 "电视")) :ARG1 (s30d / and :op1 (s30e / 节目 :mod (s30n / 新闻) :possessor (s30f / company :name (s30fn / name :op1 "中央" :op2 "电视台") :place (s30g / country :name (s30gn / name :op1 "中国")))) :op2 (s30h / 节目 :mod (s30m / 新闻) :possessor (s30i / company :name (s30in / name :op1 "TVBS") :place (s30j / country-region :name (s30jn / name :op1 "台湾"))))) :instrument (s30k / 技术 :mod (s30l / 卫星)) :aspect performance)
    :op2 (s30o / 播出-01 :ARG1 s30d :temporal (s30p / 时间 :mod (s30q / 下列)) :aspect habitual)
    :op3 (s30r / 自制-01 :ARG0 (s30s / company :name (s30sn / name :op1 "城市" :op2 "电视")) :ARG1 (s30t / 节目 :mod (s30u / 种类 :mod (s30v / 其它)) :example (s30w / and :op1 (s30x / broadcast-program :name (s30xn / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语")) :op2 (s30y / broadcast-program :name (s30yn / name :op1 "城市" :op2 "大" :op3 "视界")) :op3 (s30z / broadcast-program :name (s30zn / name :op1 "专家" :op2 "来" :op3 "开讲")) :op4 (s30aa / broadcast-program :name (s30aan / name :op1 "枫华" :op2 "博览")) :op5 (s30ab / broadcast-program :name (s30abn / name :op1 "都市" :op2 "有约")) :op6 (s30ac / broadcast-program :name (s30acn / name :op1 "新" :op2 "枫采")) :op7 (s30ad / broadcast-program :name (s30adn / name :op1 "家国" :op2 "纵横")) :op8 (s30ae / broadcast-program :name (s30aen / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))) :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 介乎-01 :ARG0 (s31c / 时段 :medium (s31d / language :name (s31dn / name :op1 "韩语")) :possessor (s31e / company :name (s31en / name :op1 "城市" :op2 "电视"))) :ARG1 (s31f / range :op1 (s31g / date-entity :time (s31h / 10h00m)) :op2 (s31i / date-entity :time (s31j / 12h00m))) :aspect state)
    :op2 (s31r / 播放-01 :ARG1 (s31p / 节目 :medium (s31m / language :name (s31mn / name :op1 "越南语"))) :temporal (s31k / 介乎-01 :ARG0 s31p :ARG1 (s31q / range :op1 (s31g2 / date-entity :time (s31h2 / 01h30m)) :op2 (s31i2 / date-entity :time (s31j2 / 04h00m)))) :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1se)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2sh)
               (s2i :overlap s2sy)
               (document-creation-time :overlap s3h)
               (s3h :overlap s3i)
               (s3i :overlap s3r)
               (s3h :overlap s3pl)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4b)
               (s4d :overlap s4bu)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6y)
               (s6y :contained s6g2)
               (s6g2 :before s6c)
               (s6g2 :overlap s6q)
               (document-creation-time :overlap s7b)
               (s7b :overlap s7s)
               (s7b :overlap s7set)
               (document-creation-time :before s8y)
               (s8y :contained s8cq)
               (s8p :overlap s8l)
               (document-creation-time :before s9d1)
               (s9d1 :contained s9a)
               (s9c :after s9a)
               (document-creation-time :before s9d2)
               (s9d2 :contained s9c)
               (document-creation-time :overlap s10j)
               (s10j :overlap s10r)
               (s10r :overlap s10rc)
               (document-creation-time :before s11dy)
               (s11dy :contained s11d)
               (s11d :overlap s11b)
               (document-creation-time :before s12d1)
               (s12d1 :contained s12b)
               (s12b :before s12g)
               (document-creation-time :overlap s13c)
               (s13c :overlap s13h)
               (s13c :overlap s13k)
               (document-creation-time :overlap s14p)
               (s14p :overlap s14s)
               (document-creation-time :overlap s15p)
               (s15p :overlap s15j)
               (document-creation-time :before s16c)
               (s16c :overlap s16r)
               (document-creation-time :before s17r)
               (s17r :overlap s17a)
               (document-creation-time :overlap s18a)
               (s18a :overlap s18c)
               (document-creation-time :before s19d)
               (s19d :contained s19a)
               (s19a :before s20b)
               (s20d :contained s20b)
               (document-creation-time :before s21d)
               (s21d :contained s21b)
               (s21b :overlap s21e)
               (document-creation-time :before s22d)
               (s22d :contained s22p)
               (s22p :overlap s22q)
               (document-creation-time :before s23d)
               (s23d :contained s23a)
               (s23a :overlap s23c)
               (document-creation-time :before s24h)
               (s24h :contained s24b)
               (s24b :before s24i)
               (s24i :before s24l)
               (document-creation-time :overlap s25b)
               (s25b :overlap s25g)
               (document-creation-time :overlap s26f)
               (s26f :overlap s26b)
               (document-creation-time :overlap s27b)
               (s27b :overlap s27j)
               (document-creation-time :overlap s28b)
               (s28b :overlap s28e)
               (s28b :overlap s28k)
               (document-creation-time :overlap s29b)
               (s29b :overlap s29d)
               (document-creation-time :overlap s30b)
               (s30b :overlap s30o)
               (s30b :overlap s30r)
               (document-creation-time :overlap s31b)
               (s31b :overlap s31r))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1se)
            (author :full-affirmative s2i)
            (author :full-affirmative s2sh)
            (author :full-affirmative s2sy)
            (author :full-affirmative s3h)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3pl)
            (author :full-affirmative s4d)
            (author :full-affirmative s4b)
            (author :full-negative s4bu)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g2)
            (author :full-affirmative s6q)
            (author :full-affirmative s7b)
            (author :full-affirmative s7s)
            (author :full-affirmative s7set)
            (author :full-negative s8p)
            (author :full-affirmative s8l)
            (author :full-affirmative s8cq)
            (author :full-affirmative s9a)
            (author :full-affirmative s9c)
            (author :full-affirmative s10j)
            (author :full-affirmative s10sy)
            (author :partial-negative s10zk)
            (author :full-negative s10ld)
            (author :partial-negative s10wd)
            (author :full-affirmative s10xz)
            (author :full-affirmative s11d)
            (author :full-affirmative s11k)
            (author :full-affirmative s11b)
            (author :full-affirmative s12b)
            (author :full-affirmative s12g)
            (author :full-affirmative s12j)
            (author :full-affirmative s12k)
            (author :full-affirmative s13c)
            (author :full-affirmative s13h)
            (author :full-affirmative s13k)
            (author :full-affirmative s13q)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14d)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16e)
            (author :full-affirmative s16g)
            (author :full-negative s16x)
            (author :full-affirmative s17g)
            (author :full-affirmative s17t)
            (author :full-affirmative s17tr)
            (author :full-affirmative s17gb)
            (author :full-affirmative s17b)
            (author :full-affirmative s18b)
            (author :full-affirmative s18c)
            (author :full-affirmative s19a)
            (author :full-affirmative s19b)
            (author :full-affirmative s20b)
            (author :full-affirmative s20p)
            (author :full-affirmative s20c)
            (author :full-affirmative s20e)
            (author :full-affirmative s21b)
            (author :full-affirmative s21e)
            (author :full-affirmative s22p)
            (author :full-affirmative s22b)
            (author :full-affirmative s22q)
            (author :full-affirmative s23a)
            (author :full-negative s23c)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s24l)
            (author :full-affirmative s25b)
            (author :full-affirmative s25g)
            (author :full-affirmative s26f)
            (author :full-affirmative s26b)
            (author :full-affirmative s26h)
            (author :full-affirmative s27b)
            (author :full-affirmative s27j)
            (author :full-affirmative s28b)
            (author :full-affirmative s28e)
            (author :full-affirmative s28k)
            (author :full-affirmative s29b)
            (author :full-affirmative s29d)
            (author :full-affirmative s30b)
            (author :full-affirmative s30o)
            (author :full-affirmative s30r)
            (author :full-affirmative s31b)
            (author :full-affirmative s31r))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4cc)
            (s4cc :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s5w :same-entity s7c)
            (s7c :same-entity s9w)
            (s9w :same-entity s10wc)
            (s9dg :same-entity s10dg)
            (s9co :same-entity s10ct)
            (s9co :same-entity s11zz)
            (s11zz :same-entity s12zw)
            (s11tg :same-entity s12kt)
            (s11g :same-entity s14g)
            (s14g :same-entity s16d)
            (s14r :same-entity s15r)
            (s12cy :same-entity s13e)
            (s13e :same-entity s15z)
            (s16cy :same-entity s17cc)
            (s17cc :same-entity s19c)
            (s19c :same-entity s20cc)
            (s20cc :same-entity s21t)
            (s18n :same-entity s21cc)
            (s16d :same-entity s24c)
            (s21t :same-entity s22c)
            (s22c :same-entity s23t)
            (s22c :same-entity s25cc)
            (s25cc :same-entity s26t)
            (s26t :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31e)
            (s28p :same-entity s29p)
            (s25tv :same-entity s26tv)
            (s3hd :same-entity s24q)
            (s19a :same-event s20p)
            (s20p :same-event s22p)
            (s22p :same-event s23ap)
            (s22p :same-event s24b))
)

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
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视台 :place country; country; country :name name; name :op1 "加拿大"; 广播-01 :ARG0 company; 时段 :mod 节目; 节目; 时段 :mod 节目; 节目; name
  you have, the gold does not: 电视台 :mod 收费; 收费; 设-01 :mod 并; 并
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部 ... (2 more)
  you have, the gold does not: 股东 :possessor 台; company :part company; 总部 :possessor 台; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG1 分部; 设有-01 :place city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: identity-91 :ARG1 频道; identity-91 :ARG2 and; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :manner 标清; 播放-01 :manner 高清; and :op2 接收-01; 接收-01 :medium or ... (14 more)
  you have, the gold does not: and :op2 identity-91; identity-91 :ARG1 and; 播放-01 :ARG1 频道; 播放-01 :medium 标清; 播放-01 :medium 高清; identity-91 :ARG2 频道; and :op3 接收-01; 接收-01 :medium and; and; and :op1 电视; and :op2 电视; and :op3 电视; 接收-01 :mod 可; 可 ... (9 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; 设-01 :ARG0 频道; and; 版 :mod country-region; country-region; country-region :name name ... (7 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :possessor company; company :mod 姊妹台; 姊妹台 :possessor 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 播放-01 :mod 各自; 各自; 版 :mod 加东; 加东; 版 :mod 加西 ... (1 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可; 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; 获-01 :ARG1 牌照; 电视 :mod 收费; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; and :op3 启-02; 启-02 ... (4 more)
  you have, the gold does not: 创办-01 :ARG0 person; person; person :name name; 获-01 :ARG1 发放-01; name :op4 "CRTC"; 牌照 :mod 收费; 发放-01 :ARG2 台; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 启-01 :temporal date-entity; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 服务-01 :ARG0 company; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; name :op1 "甘比街"; road :place city; name :op2 "市"
  you have, the gold does not: 社群 :mod 少数族裔; 少数族裔; include-91 :aspect state; 总部 :possessor company; name :op1 "市甘比街"; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户
  you have, the gold does not: 允许-01 :mod 并; 并; 来自-01 :ARG1 收入; 来自-01 :ARG2 收费; 收费; 收费 :mod 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 批-01 :ARG1 予-01; 予-01; 予-01 :ARG0 当局; 予-01 :ARG1 牌照; 牌照; 牌照 :mod 此; 此; 予-01 :ARG2 company ... (22 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费; 收费; 批-01 :ARG1 牌照; 批-01 :ARG2 company; 创办-01 :ARG0 person; person; person :name name; have-rel-role-91 :ARG1 person; have-rel-role-91 :ARG2 person; person; person :name name; have-rel-role-91 :aspect state; 创办-01 :place city ... (3 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG0 当局; 牌照 :mod 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 :ARG0 company; 落地-01 :range 内 ... (32 more)
  you have, the gold does not: 处于-01 :ARG0 广播业; 广播业; 广播业 :mod 加拿大; 加拿大; 广播业 :mod 中文; 中文; 广播业 :mod 电视; 阶段 :mod 起步; 起步; 处于-01 :mod 正; 正; 处于-01 :temporal 当年; 当年; 见-01 :mod 又 ... (42 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :mod 旗下; 旗下; company :possessor individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔; 商人 :place city; city; city :name name ... (11 more)
  you have, the gold does not: company :possessor person; person; person :name name; and :op1 收购-01; 收购-01 :ARG0 and; monetary-quantity :quant 925万; 收购-01 :ARG0 and; 收购-01 :instrument monetary-quantity; monetary-quantity :quant 380万; monetary-quantity :unit 元; 元; 收购-01 :mod 同时; 收购-01 :aspect performance; 宣布-01 :temporal date-entity ... (2 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 改组-01 :ARG0 台; 改组-01 :temporal 随后; 改组-01 :mod 亦; and :op3 改组-01; and :op4 改组-01; 改组-01; 改组-01 :aspect performance
  you have, the gold does not: and :op2 进行-01; 进行-01; 进行-01 :ARG0 台; 进行-01 :ARG1 and; and; and :op1 改组-01; 进行-01 :mod 随后; 进行-01 :mod 亦; 进行-01 :aspect performance
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 服务-01 :medium 语言; 服务-01; 服务-01 :aspect habitual; 语言 :mod 主要 ... (8 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 以内; 限于-01 :temporal 后; 限于-01 :aspect state; 语言 :mod 服务; 服务; identity-91 :mod 主要; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :mod 会 ... (2 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 售-01 :ARG0 company; 发展-05 :ARG0 company
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 广播 :mod 地面; 加入-02 :ARG0 company; 加入-02 :ARG2 节目; 加入-02 :aspect process; 计划-01 :aspect endeavor
  you have, the gold does not: 计划-01 :ARG1 转型-01; 转型-01 :source 台; 台; 台 :mod 有线; 台 :mod 电视; 频道 :mod 地面; 计划-01 :aspect process; 加入-02 :ARG1 节目; 电视; 加入-02 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :aspect state; have-reason-91 :ARG2 and; 放弃-01 :aspect process; 听证会 :place government-organization
  you have, the gold does not: 放弃-01 :aspect performance; government-organization :part 听证会; and :op3 have-reason-91; 告吹-00 :aspect performance; have-reason-91 :ARG2 表示-01; have-reason-91 :aspect state
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 改革-01; 改革-01 :ARG1 company; 改革-01 :mod 再度; 改革-01 :aspect performance; 频道 :quant 1; 频道 :unit 个; 个; 频道 :medium language; 转移-01 :ARG2 移民; 移民 :mod country-region; name :op1 "香港"; 讲-01 :aspect state; 转移-01 :ARG3 and ... (32 more)
  you have, the gold does not: and :op1 have-reason-91; have-reason-91 :ARG1 进行-01; 进行-01; 进行-01 :ARG0 company; 进行-01 :ARG1 改革-01; 进行-01 :mod 再度; 进行-01 :aspect performance; 移民 :source and; 增加-01 :mod 逐渐; 增加-01 :aspect process; have-reason-91 :aspect state; 频道 :mod language; 转移-01 :ARG3 移民; 移民 :mod 香港 ... (22 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; 移民 :medium language; 顶替-01 :aspect performance; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小; name :op1 "香港"; name :op2 "亚洲"; name :op3 "电视" ... (10 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 香港; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 顶替-01 :aspect state; and :op2 掉往-00; 掉往-00; 掉往-00 :ARG1 节目; 节目 :mod 小部分; 小部分; name :op1 "亚洲"; name :op2 "电视" ... (5 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 牌照 :possessor company; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 改为-01 :aspect process; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 牌照 :possessor 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 地区性; 改为-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; 迁至-01 :companion company; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state ... (5 more)
  you have, the gold does not: 迁至-01 :ARG0 company; 迁至-01 :mod 联同; 联同; 总部 :possessor 台; 台; 台 :mod 该; 该; 总部 :mod 加西; 加西; city :part road; 迁至-01 :ARG2 market; market; market :name name; market :possessor company ... (1 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 频道 :mod 另一条; 另一条; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 频道 :mod 收费; 申请-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect process
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :ARG0 台; 台; 台 :mod 该; 该
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :aspect process; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 启-01 :mod 再; 再
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: name :op1 "中国"; name :op2 "大陆"
  you have, the gold does not: and :op1 播放-01; and :op2 购自-01; and; name :op1 "中国大陆"
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西 ... (4 more)
  you have, the gold does not: and :op1 播放-01; 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该 ... (7 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 本地; 制作-01 :aspect performance; 自制-01 :mod 亦; 自制-01 :aspect performance; 购入-01 :place 海外
  you have, the gold does not: subtract-91 :ARG1 have-91; have-91; have-91 :ARG1 company; have-91 :ARG2 节目; have-91 :mod 亦; have-91 :purpose 满足-01; 满足-01 :ARG1 条款; have-91 :aspect state; 购入-01 :source 海外
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :temporal 现时; 播放-01 :frequency rate-entity-91 ... (17 more)
  you have, the gold does not: 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 自制; 自制; broadcast-program :possessor company; 播放-01 :temporal date-entity; date-entity :time 19h30m; 19h30m; date-entity :dayperiod 晚; 晚; 播放-01 :frequency 每晚; 每晚; 播放-01 :mod 现时 ... (15 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building; building :name name; name :op1 "时代坊"; building :place city; city; city :name name; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name ... (4 more)
  you have, the gold does not: 制作-01 :place 直播室; market :part 直播室; market; market :name name; name :op2 "时代坊"; and :op1 person; person; person :name name; and :op2 person; person; person :name name; and :op3 person; person; person :name name
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :mod 亦; 亦; and :op2 自制-01; 包括-01 :ARG0 节目; 包括-01; 包括-01 :ARG1 and; name :op1 "《"; name :op2 "在"; name :op3 "加"; name :op4 "学"; name :op5 "英语"; name :op6 "》"; name :op1 "《"; name :op2 "城市" ... (33 more)
  you have, the gold does not: and :op2 播出-01; 播出-01; 播出-01 :ARG1 and; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列; 播出-01 :aspect performance; and :op3 自制-01; and :op4 include-91; include-91; include-91 :ARG1 and; name :op1 "在"; name :op2 "加" ... (22 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; date-entity :time h10m00; h10m00; date-entity :time h12m00; h12m00; 节目; 节目 :medium language; date-entity :time h01m30; h01m30; date-entity :time h04m00; h04m00; and :aspect state
  you have, the gold does not: 时段 :medium language; 时段 :possessor company; date-entity :time 10h00m; date-entity :time 12h00m; date-entity :time 01h30m; date-entity :time 04h00m; 介乎-01 :aspect state; and :op3 播放-01
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (接收-01(s3) :before 播放-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (播放-01(s4) :overlap 设-01(s4)); (创办-01(s6) :after 获-01(s6)); (date-entity(s6) :overlap 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)); (document-creation-time :before 限于-01(s7)); (服务-01(s7) :overlap 设-01(s7)); (author :full-affirmative 总部(s7)) ... (169 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (identity-91(s2) :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (设有-01(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 播放-01(s3)); (document-creation-time :overlap 现时(s3)); (不同-01(s4) :overlap 设-01(s4)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :contained 获-01(s6)); (获-01(s6) :overlap 发放-01(s6)); (date-entity(s6) :contained 启-01(s6)); (启-01(s6) :overlap 播-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (date-entity(s8) :contained 取消-01(s8)); (当年(s8) :contained 允许-01(s8)); (台(s6) :same-entity 台(s8)); (date-entity(s9) :contained 申请-01(s9)); (document-creation-time :before date-entity(s9)); (date-entity(s9) :contained 批-01(s9)); (批-01(s9) :before 创办-01(s9)); (company(s7) :same-entity company(s9)); (government-organization(s6) :same-entity government-organization(s9)); (document-creation-time :before 当年(s10)) ... (130 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 广播-01 :ARG0 company; 时段 :mod 节目; 节目; 时段 :mod 节目; 节目
  you have, the gold does not: 电视台 :mod 收费; 收费; 设-01 :mod 并; 并
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; province :part local-region; province; province :name name; name :op1 "卑诗省" ... (12 more)
  you have, the gold does not: 股东 :possessor 台; company :part company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG1 分部; 设有-01 :mod 并; 并; 设有-01 :place city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 播放-01 :ARG0 broadcast-program; and :op2 接收-01; 接收-01 :medium or; or; or :op1 电视; or :op2 电视 ... (8 more)
  you have, the gold does not: and :op2 identity-91; 播放-01 :ARG1 频道; and :op3 接收-01; 接收-01 :medium and; and; and :op1 电视; and :op2 电视; and :op3 电视; 接收-01 :aspect performance; and :op4 播放-01; 播放-01 :ARG1 broadcast-program; 播放-01 :place 系统; 系统 :possessor company; company ... (2 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; 播放-01 :ARG0 频道; 设-01 :ARG0 频道; and; 版 :mod country-region ... (9 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :possessor company; company :mod 姊妹; 姊妹; 播放-01 :ARG1 频道; 播放-01 :manner 各自; 各自; 版 :mod 加东; 加东; 版 :mod 加西; 加西
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; 获-01 :ARG1 牌照; 电视 :mod 收费; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; and :op3 启-02; 启-02 ... (5 more)
  you have, the gold does not: 创办-01 :ARG0 person; person; person :name name; 获-01 :ARG1 发放-01; name :op4 "CRTC"; 牌照 :mod 收费; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 播-01 :aspect performance; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 广播-01 :aspect habitual; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 社群 :place 省内; 省内; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; 服务-01 :aspect habitual; road :place city
  you have, the gold does not: 社群 :mod 少数族裔; 少数族裔; 社群 :place 省; 省; 省 :mod 内; 内; 语言 :example and; 服务-01 :aspect state; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 允许-01 :ARG2 播放-01; 播放-01 :aspect process; 允许-01 :aspect state; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户
  you have, the gold does not: 允许-01 :ARG1 播放-01; 播放-01 :aspect state; 允许-01 :mod 并; 并; 来自-01 :ARG1 收入; 来自-01 :ARG2 收费; 收费; 收费 :mod 户; 户; 户 :mod 定义; 定义
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 批-01 :ARG1 予-01; 予-01; 予-01 :ARG0 当局; 予-01 :ARG1 牌照; 予-01 :ARG2 company; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name ... (19 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费; 收费; 批-01 :ARG1 牌照; 批-01 :ARG2 company; 创办-01 :ARG0 person; person; person :name name; have-rel-role-91 :ARG1 person; have-rel-role-91 :ARG2 person; person; person :name name; 创办-01 :place city; city ... (2 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG0 当局; 牌照 :mod 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 :ARG0 company; 落地-01 :range 内 ... (38 more)
  you have, the gold does not: 见-01 :mod 又; 又; 处于-01 :ARG0 业; 业; 业 :mod country; country; country :name name; 业 :mod 电视; 业 :mod 广播; 广播; 阶段 :mod 起步; 起步; 处于-01 :temporal 当年; 当年 ... (33 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; company :possessor individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人 :place city; city; city :name name; name :op1 "温哥华" ... (19 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; company :possessor person; person; person :name name; person :mod 商人; 商人 :mod 温哥华; 温哥华; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 company; 收购-01 :ARG2 monetary-quantity; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992 ... (5 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 government-organization; 批准-01 :ARG1 交易; 批准-01 :mod 分别; 批准-01 :temporal and; date-entity :year 1993; 批准-01 :aspect performance; and :op2 改组-01; 改组-01 :ARG0 台; 改组-01 :temporal 随后; 改组-01 :mod 亦; 属-02 :aspect state; 属-02 :aspect state ... (1 more)
  you have, the gold does not: and :op1 批-01; 批-01; 批-01 :ARG0 government-organization; 批-01 :ARG1 交易; 批-01 :temporal and; 批-01 :mod 分别; 批-01 :aspect performance; and :op2 进行-01; 进行-01; 进行-01 :ARG1 改组-01; 改组-01 :ARG1 台; 台 :unit 台; 台; 进行-01 :mod 随后 ... (2 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 限于-02 :ARG2 广播-01; 广播-01 :aspect habitual; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 后 ... (18 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 内; 内; 内 :op1 province; 限于-01 :aspect state; and :op2 服务-01; 服务-01 :ARG0 company; 服务-01 :mod 主要; 服务-01 :medium and; 服务-01 :aspect state; 开始-01 :aspect performance ... (3 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 计划-01 :purpose 发展-05; 发展-05 :aspect process
  you have, the gold does not: name :op3 "集团"; 售-01 :purpose 发展-05; name :op2 "时代"
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01 :ARG0 thing; 广播 :mod 地面; 加入-02 :ARG0 company; 加入-02 :ARG2 节目
  you have, the gold does not: 计划-01 :ARG1 转型-01; 转型-01 :ARG1 thing; 频道 :mod 地面; 加入-02 :ARG1 节目
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; and :op2 表示-01; 放弃-01 :aspect process; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG1 改变-01; but-91 :ARG2 have-reason-91; 告吹-00 :ARG1 计划-01; 计划-01; 计划-01 :ARG0 company; 计划-01 :aspect endeavor; 告吹-00 :aspect performance; have-reason-91 :ARG2 表示-01; 放弃-01 :aspect performance; 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op1 改革-01; 改革-01 :mod 再度; 改革-01 :aspect performance; 转型-01 :ARG0 company; 频道 :quant 1; 频道 :unit 个; 个; 移民 :mod country-region; name :op1 "香港"; 讲-01 :aspect state; 转移-01 :ARG3 and; and :op1 移民; 移民 :mod country; and :op2 移民 ... (33 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG1 改革-01; 进行-01 :mod 再度; 进行-01 :aspect performance; 转型-01 :ARG1 company; 移民 :mod 中国; 中国; 转移-01 :ARG3 移民; 移民 :mod 香港; 香港; 讲-01 :ARG0 移民; 改为-01 :ARG1 company; 播放-01 :ARG0 company ... (7 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; 顶替-01 :aspect performance; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小 ... (17 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 香港; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 顶替-01 :aspect state; and :op2 掉往-00; 掉往-00; 掉往-00 :ARG1 节目; 节目 :mod 小部分; 小部分; name :op1 "亚洲"; name :op2 "电视" ... (5 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 地区性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 播放-01 :aspect habitual
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播放-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同; 同; 旧址 :place road ... (9 more)
  you have, the gold does not: 迁至-01 :ARG0 台; 台; 台 :mod 该; 该; 总部 :possessor company; 总部 :mod 加西; 加西; 总部 :mod 温哥华; 温哥华; road :part 旧址; city :part road; 采用-01 :ARG0 台; 用具 :mod 摄影; 用具 :mod 制式 ... (3 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 频道 :mod 另一条; 另一条; 播放-01 :ARG0 频道; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 频道 :mod 收费; 申请-01 :manner 名义; 名义 :op1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision" ... (3 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :ARG0 台; 台; 台 :mod 该; 该; 播-01 :aspect habitual; 启-01 :aspect process
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG0 company; 创办-01 :aspect process; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 批-01 :ARG1 申请-01; 启-01 :ARG0 company; 启-01 :mod 再; 再; 启-01 :manner 名义; 名义 :op1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: name :op1 "中国"; name :op2 "大陆"; 播放-01 :mod 重点
  you have, the gold does not: and :op1 播放-01; 播放-01 :manner 重点; and :op2 购自-01; and; name :op1 "中国大陆"
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西; 西 ... (3 more)
  you have, the gold does not: and :op1 播放-01; 播放-01 :ARG1 电视剧; 电视剧 :unit 文件; 文件; 电视剧 :mod 该; 该; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG2 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西 ... (3 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 满足-01 :ARG2 条款; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; subtract-91 :ARG2 购入-01; 购入-01; 购入-01 :ARG1 节目; 购入-01 :place 海外; 购入-01 :aspect performance
  you have, the gold does not: 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 条款 :mod 本地; 条款 :mod 制作; 制作; 满足-01 :aspect state; 自制-01 :aspect habitual; subtract-91 :ARG2 购-01; 购-01; 购-01 :ARG0 company; 购-01 :ARG1 节目; 购-01 :source 海外; 购-01 :aspect performance
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :temporal 现时; 现时; 播放-01 :frequency rate-entity-91; rate-entity-91 ... (17 more)
  you have, the gold does not: 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :mod 自制; 自制; broadcast-program :mod 新闻; broadcast-program :name name; broadcast-program :possessor company; 播放-01 :frequency 每晚; 每晚; 播放-01 :temporal date-entity; date-entity :time 19h30m; 19h30m; 长度 :mod 节目; 长度 :mod 工作日 ... (15 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name; and :op3 individual-person ... (3 more)
  you have, the gold does not: 制作-01 :place 直播室; building :part 直播室; name :op2 "时代坊"; name :op3 "商场"; 制作-01 :aspect habitual; and :op1 person; person; person :name name; and :op2 person; person; person :name name; and :op3 person; person; person :name name
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :mod 亦; 亦; and :op2 自制-01; 包括-01 :ARG0 节目; 包括-01; 包括-01 :ARG1 and; name :op1 "《"; name :op2 "在"; name :op3 "加"; name :op4 "学"; name :op5 "英语"; name :op6 "》"; name :op1 "《"; name :op2 "城市" ... (34 more)
  you have, the gold does not: and :op2 播出-01; 播出-01; 播出-01 :ARG1 and; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列; 播出-01 :aspect habitual; and :op3 自制-01; company; company :name name; name :op1 "城市"; name :op2 "电视"; 节目 :example and ... (24 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; date-entity :time h10m00; h10m00; date-entity :time h12m00; h12m00; and :op2 介乎-01; 节目; 节目 :medium language; date-entity :time h01m30; h01m30; date-entity :time h04m00; h04m00; and :aspect state
  you have, the gold does not: 时段 :medium language; 时段 :possessor company; date-entity :time 10h00m; 10h00m; date-entity :time 12h00m; 12h00m; and :op2 播放-01; 播放-01 :temporal 介乎-01; date-entity :time 01h30m; 01h30m; date-entity :time 04h00m; 04h00m
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (播放-01(s4) :overlap 设-01(s4)); (document-creation-time :before 创办-01(s6)); (创办-01(s6) :after 获-01(s6)); (date-entity(s6) :overlap 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)) ... (207 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (identity-91(s2) :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (设有-01(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 接收-01(s3)); (不同-01(s4) :overlap 设-01(s4)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :contained 获-01(s6)); (获-01(s6) :before 创办-01(s6)); (获-01(s6) :overlap 启-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-01(s7)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (date-entity(s8) :contained 取消-01(s8)); (台(s6) :same-entity 台(s8)); (date-entity(s9) :contained 申请-01(s9)); (批-01(s9) :after 申请-01(s9)); (document-creation-time :before date-entity(s9)); (date-entity(s9) :contained 批-01(s9)); (company(s7) :same-entity company(s9)); (document-creation-time :overlap 见-01(s10)); (见-01(s10) :overlap have-reason-91(s10)); (have-reason-91(s10) :overlap have-cause-91(s10)); (author :full-affirmative 限制-01(s10)); (当局(s9) :same-entity 当局(s10)) ... (76 more)

## Practice document 2 (zh-t0011)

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
        :aspect state
        :ARG1 (s1p / 牌坊
            :mod (s1j / 贞孝)
            :mod (s1k / 节烈))
        :ARG2 (s1y / 一种
            :part-of (s1q / 牌坊)))
    :op2 (s1i2 / identity-91
        :aspect state
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :mod (s1g / 古代)
            :place (s1z / country
                :name (s1n / name :op1 "中国")))))

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :aspect state
    :ARG1 (s2i / identity-91
        :aspect state
        :ARG1 (s2p / 牌坊
            :mod (s2j / 贞孝)
            :mod (s2k / 节烈))
        :ARG2 (s2c / 产物
            :ARG1-of (s2d / 衍生-01
                :aspect process
                :ARG0 (s2z / 制度
                    :mod (s2t / 贞节)
                    :mod (s2r / 旌表)
                    :place (s2sc / 社会
                        :mod (s2f / 封建)
                        :place (s2cn / country
                            :name (s2n / name :op1 "中国")))))))
    :ARG2 s2z)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :aspect state
    :ARG1 (s3i / identity-91
        :aspect state
        :mod (s3zz / 则)
        :ARG1 (s3p / 牌坊
            :mod (s3j / 贞孝)
            :mod (s3k / 节烈))
        :ARG2 (s3r / 奖励
            :ARG1-of (s3b / 表扬-01
                :aspect state
                :ARG1 (s3x / 行为
                    :mod (s3f / 守节)
                    :mod (s3g / 守孝)
                    :mod (s3w / 女性)))))
    :ARG2 (s3k2 / 看重-01
        :aspect state
        :ARG0 (s3s / 社会
            :place (s3c / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3and / and
            :op1 (s3ch / 贞操
                :possessor (s3wm / 妇女))
            :op2 (s3xy / 孝义))
        :temporal (s3e / 时代
            :mod (s3ef / 封建))
        :ARG1-of (s3d / have-degree-92
            :ARG2 (s3nf / 非常))))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :aspect state
    :ARG1 (s4q / 区分-02
        :aspect process
        :mod (s4yy / 亦)
        :ARG1 (s4p / 牌坊
            :mod (s4j / 贞孝节烈))
        :ARG2 (s4and / and
            :op1 (s4a / 牌坊 :mod (s4a2 / 贞节))
            :op2 (s4b / 牌坊 :mod (s4b2 / 贞寿))
            :op3 (s4c / 牌坊 :mod (s4c2 / 贞烈))
            :op4 (s4d / 牌坊 :mod (s4d2 / 节孝))
            :op5 (s4e / 牌坊 :mod (s4e2 / 节烈)))))
    :ARG2 (s4n / 不同-01
        :aspect state
        :mod (s4jj / 均)
        :ARG1 (s4sj / 事迹
            :mod (s4sp / 生平)
            :possessor (s4r / 人士
                :ARG1-of (s4bb / 表扬-01
                    :aspect performance)))))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5c / 存在-01
        :aspect state
        :mod (s5yj / 已经)
        :ARG1 (s5z / 制度
            :mod (s5zb / 旌表)
            :mod (s5zc / 贞节))
        :temporal (s5y / 早于
            :op1 (s5qd / 秦代)))
    :ARG2 (s5and / and
        :op1 (s5g / 追溯-02
            :aspect performance
            :mod (s5zz / 则)
            :ARG0 (s5r / 记载-01
                :aspect state
                :mod (s5zj / 最)
                :mod (s5zao / 早)
                :ARG1 (s5p / 牌坊
                    :mod (s5j / 贞孝)
                    :mod (s5k / 节烈)))
            :ARG1 (s5m / 明代))
        :op2 (s5d / 得到-01
            :aspect performance
            :mod (s5yb / 亦)
            :ARG1 (s5bp / 保证-01
                :aspect state
                :mod (s5fz / 法制)
                :ARG1 s5p)
            :temporal (s5nn / 年间
                :mod (s5mm / 明代)))))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :aspect performance
    :ARG1 (s6p / 牌坊
        :mod (s6j / 贞孝)
        :mod (s6k / 节烈))
    :manner (s6m / 大肆)
    :place (s6d / 地
        :mod (s6g / 各)
        :part-of (s6c / country
            :name (s6n / name :op1 "中国")))
    :temporal (s6t / 二代
        :mod (s6q / 明清)))

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :aspect state
    :ARG1 (s7b / 拨发-01
        :aspect performance
        :ARG0 (s7d / 当局
            :mod (s7gz / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :aspect performance
            :ARG1 (s7p / 牌坊
                :mod (s7j / 贞孝)
                :mod (s7k / 节烈)))
        :temporal (s7c / 清代))
    :ARG2 (s7e / 一种
        :part-of (s7f / 方法
            :quant 3
            :unit (s7u / 种)
            :purpose (s7bb / 表扬-01
                :aspect performance
                :ARG0 (s7cc / 朝廷)
                :ARG1 (s7jj / 旌表-00
                    :mod (s7zc / 贞节))))))

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :aspect state
    :ARG1 (s8s / 设立-01
        :aspect performance
        :ARG0 (s8d0 / 当局
            :temporal (s8q / 清代))
        :ARG1 (s8jx / 祠
            :mod (s8jx2 / 节孝))
        :place (s8zg / 地
            :mod (s8ge / 各)
            :part-of (s8cn / country
                :name (s8cnn / name :op1 "中国")))
        :mod (s8zh / 最后))
    :ARG2 (s8d / 达到-01
        :aspect state
        :polarity -
        :ARG1 (s8xg / 效果
            :purpose (s8zf / 彰显-01
                :aspect performance
                :ARG1 (s8sx / 守节
                    :mod (s8sy / 守孝))))
        :cause (s8ys / 数目
            :mod (s8yx / 有限)
            :mod (s8yl / 银两))))

# ::snt 9
# sentence level graph:
(s9ji / 建立-01
    :aspect performance
    :ARG1 (s9zh / country
        :name (s9n / name :op1 "中华民国"))
    :temporal (s9hou / 后
        :op1 (s9ji2 / 建立-01
            :aspect performance)))

Note for reviewer: the sentence is one graph, so the actual main event is below; see corrected form.

# ::snt 9
# sentence level graph:
(s9sy / 实行-01
    :aspect performance
    :mod (s9rg / 仍)
    :ARG0 (s9g / government
        :mod (s9bc / 北洋))
    :ARG1 (s9lz / 旌表-00
        :mod (s9zc / 贞节))
    :temporal (s9hou / 后
        :op1 (s9ji / 建立-01
            :aspect performance
            :ARG1 (s9zh / country
                :name (s9n / name :op1 "中华民国")))))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10z / 遭到-01
        :aspect performance
        :ARG0 (s10x / 习惯
            :mod (s10fs / 风俗)
            :ARG1-of (s10y / 恪守-01
                :aspect state
                :ARG0 (s10nv / 女性)
                :ARG1 (s10q / 贞节)))
        :ARG1 (s10cj / 冲击-01
            :aspect performance)
        :cause (s10hc / 引发-01
            :aspect performance
            :ARG0 (s10wh / 运动
                :mod (s10xw / 新文化))
            :ARG1 (s10and / and
                :op1 (s10jf / 解放-01
                    :aspect performance
                    :ARG1 (s10nv2 / 女性))
                :op2 (s10cy / 倡议-01
                    :aspect performance
                    :ARG1 (s10pd / 平等
                        :mod (s10nan / 男女)))))
        :mod (s10ji / 即))))

# ::snt 11
# sentence level graph:
(s11h / 后
    :op1 (s11z / 执政-01
        :aspect state
        :ARG0 (s11gm / 国民政府)))
(s11f / 废除-01
    :aspect performance
    :temporal s11h
    :ARG1 (s11jb / 旌表-00
        :mod (s11zc / 贞节)))

# ::snt 12
# sentence level graph:
(s12a / 考查-01
    :aspect performance
    :ARG0 (s12w / 文物局
        :place (s12x / county
            :name (s12n / name :op1 "衡阳县")
            :part-of (s12h / province
                :name (s12n2 / name :op1 "湖南省")
                :part-of (s12c / country
                    :name (s12n3 / name :op1 "中华人民共和国")))))
    :ARG1 (s12f / 发现-01
        :aspect performance
        :ARG0 s12w
        :ARG1 (s12p / 牌坊
            :mod (s12j / 贞孝)
            :mod (s12k / 节烈)
            :mod (s12l / 最后)
            :mod (s12xz / 现存)
            :quant 1
            :unit (s12u / 座)
            :place (s12zc / country
                :name (s12zn / name :op1 "中国")))))

# ::snt 13
# sentence level graph:
(s13and / and
    :op1 (s13l / 位于-01
        :aspect state
        :ARG0 (s13p / 牌坊
            :mod (s13z / 这)
            :quant 1
            :unit (s13u / 座))
        :ARG1 (s13c / 村
            :mod (s13cu / 柳树)
            :part-of (s13t / 镇
                :mod (s13tt / 台源)
                :part-of (s13x / 县
                    :mod (s13g / 该)))))
    :op2 (s13b / 建-01
        :aspect performance
        :ARG0 (s13v / 村民
            :mod (s13dd / 当地))
        :ARG1 s13p
        :affectee (s13w / person
            :name (s13wn / name :op1 "廖黄氏")
            :mod (s13sj / 守节)
            :mod (s13gf / 寡妇))
        :temporal (s13d / date-entity
            :year 1921)))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14p / 放上-01
        :aspect performance
        :ARG1 (s14sb / 石匾)
        :place (s14pp / 牌坊))
    :op2 (s14c / 刻-01
        :aspect state
        :mod (s14e / 而)
        :ARG1 (s14s / string-entity :value "节励松筠")
        :ARG2 (s14sb2 / 石匾)
        :ARG1-of (s14t / 题写-01
            :aspect performance
            :ARG0 (s14xs / person
                :name (s14xsn / name :op1 "徐世昌")
                :ARG1-of (s14h / have-org-role-92
                    :ARG2 (s14gc / country
                        :name (s14gcn / name :op1 "中华民国"))
                    :ARG3 (s14zt / 大总统
                        :ord (s14o / ordinal-entity :value 2)))))))

# ::snt 15
# sentence level graph:
(s15n / 不同-01
    :aspect state
    :ARG1 (s15f / 形式
        :mod (s15j / 建筑))
    :degree (s15lue / 略)
    :ARG2 (s15dq / 地区
        :mod (s15g / 各))
    :ARG1-of (s15cx / 因应-00))
(s15b / but-91
    :ARG1 s15n
    :ARG2 (s15and / and
        :op1 (s15i1 / identity-91
            :aspect state
            :ARG1 (s15f2 / 形式
                :mod (s15j2 / 建筑))
            :ARG2 (s15p / 形式
                :mod (s15pl / 牌楼)))
        :op2 (s15i2 / identity-91
            :aspect state
            :ARG1 (s15f3 / 形式
                :mod (s15sl / 少数))
            :ARG2 (s15mb / 形式
                :mod (s15mbb / 墓碑)))))

# ::snt 16
# sentence level graph:
(s16and / and
    :op1 (s16i / identity-91
        :aspect state
        :mod (s16cs / 常用)
        :ARG1 (s16zi / 字
            :quant 4
            :mod (s16da / 大)
            :place (s16sp / 牌坊上面))
        :ARG2 (s16st / string-entity :value "钦旌节孝"))
    :op2 (s16or / or
        :op1 (s16j / 记载-01
            :aspect state
            :mod (s16ky / 可能)
            :place (s16xia / 下
                :mod (s16qi / thing
                    :refer-person 3rd
                    :refer-number singular))
            :ARG1 (s16sj / 事迹
                :mod (s16jf / 节妇)
                :mod (s16xg / 资料)))
        :op2 (s16f / 附-01
            :aspect state
            :ARG1 (s16and2 / and
                :op1 (s16dl / 对联)
                :op2 (s16sh / 诗句))
            :place (s16lc / 侧
                :quant 2))))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :aspect state
    :mod (s17bx / 必须)
    :ARG1 (s17x / 兴建-01
        :aspect performance
        :ARG1 (s17p / 牌坊
            :mod (s17j / 贞孝节烈)))
    :ARG2 (s17y / 准许-01
        :aspect performance
        :ARG0 (s17gf / 官方)
        :ARG1 s17x))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18m / 掌控-01
        :aspect state
        :ARG0 (s18gg / 官
            :mod (s18dfg / 地方))
        :ARG1 (s18cz / 程序
            :mod (s18jz / 建造)))
    :op2 (s18c / consecutive
        :op1 (s18q / 查访-01
            :aspect performance
            :temporal (s18hou / 后))
        :op2 (s18r / 报告-01
            :aspect performance
            :ARG2 (s18du / 督抚
                :mod (s18zj / 直省)))
        :op3 (s18s / 奏请-00
            :aspect performance
            :ARG1 (s18jb / 旌表-00)
            :ARG2 (s18li / 礼部
                :name (s18ln / name :op1 "礼部"))
            :mod (s18sb / 上报-00))))

# ::snt 19
# sentence level graph:
(s19a / 允许-01
    :aspect performance
    :ARG0 (s19gov / government
        :mod (s19bc / 北洋))
    :ARG1 (s19and / and
        :op1 (s19rr / 人
            :ARG1-of (s19sb / 褒扬-01
                :aspect performance))
        :op2 (s19jt / 家属)
        :op3 (s19tx / 同乡
            :ARG0-of (s19jf / 建-01
                :aspect performance
                :ARG1 (s19fg / 坊)
                :affectee (s19qz / thing
                    :refer-person 3rd
                    :refer-number singular))))
    :temporal (s19t / 时期
        :mod (s19bc2 / 北洋)))
(s19w / 撰写-01
    :aspect state
    :mod (s19yi / 亦)
    :mod (s19hui / 会)
    :manner (s19qin / 亲)
    :ARG0 (s19gy / 官员
        :mod (s19di / 地方))
    :ARG1 (s19bw / 碑文))

# ::snt 20
# sentence level graph:
(s20w / 撰写-01
    :aspect performance
    :ARG0 (s20hs / person
        :name (s20hsn / name :op1 "黄绶")
        :ARG1-of (s20hz / have-org-role-92
            :ARG2 (s20go / government-organization
                :name (s20gon / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20jc / 检察长)))
    :ARG1 (s20bw / 碑文)
    :affectee (s20xm / person
        :name (s20xmn / name :op1 "牛萧福贞")
        :mod (s20gf / 寡妇)
        :ARG1-of (s20ca / 惨死-00
            :place (s20cd / city
                :name (s20cdn / name :op1 "成都"))))
    :temporal (s20d / date-entity
        :year 1924
        :month 11))

# ::snt 21
# sentence level graph:
(s21e / exist-91
    :aspect state
    :ARG1 (s21dq / 地区
        :mod (s21tj / 台金))
    :ARG2 (s21p / 牌坊
        :mod (s21j / 贞孝)
        :mod (s21k / 节烈)
        :quant (s21q / 10
            :mod (s21zs / 至少))
        :unit (s21u / 座)
        :ARG1-of (s21lp / 位于-01
            :aspect state
            :ARG1 (s21jm / county
                :name (s21jmn / name :op1 "金门" :op2 "县")))))
(s21l / 列为-01
    :aspect performance
    :ARG1 (s21jf / 坊
        :mod (s21jf2 / 节孝)
        :possessor (s21qm / person
            :name (s21qmn / name :op1 "邱良功")))
    :ARG2 (s21gj / 古迹
        :mod (s21gd / 国定))
    :mod (s21gg / 更))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :aspect state
    :ARG0 (s22p / 牌坊
        :mod (s22qt / 其他)
        :ARG1-of (s22yx / 有名-00))
    :ARG1 (s22and / and
        :op1 (s22lb / 坊
            :mod (s22lb2 / 贞孝)
            :possessor (s22ls / person
                :name (s22lsn / name :op1 "林氏"))
            :place (s22dj / 区
                :mod (s22da / 大甲)
                :part-of (s22tc / city
                    :name (s22tcn / name :op1 "台中市"))))
        :op2 (s22hb / 坊
            :mod (s22hb2 / 节孝)
            :possessor (s22hs / person
                :name (s22hsn / name :op1 "黄氏"))
            :ARG1-of (s22w / 位于-01
                :aspect state
                :ARG1 (s22gp / park
                    :name (s22gpn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22tp / city
                        :name (s22tpn / name :op1 "台北市")))))))

# ::snt 23
# sentence level graph:
(s23and / and
    :op1 (s23e1 / exist-91
        :aspect state
        :source (s23bd / 报道-01
            :aspect performance
            :ARG0 (s23np / newspaper
                :name (s23npn / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23dd / date-entity :year 2013))
        :mod (s23xz / 现在)
        :mod (s23h / 还)
        :ARG1 (s23xm / city
            :name (s23xmn / name :op1 "厦门" :op2 "市")
            :part-of (s23fj / province
                :name (s23fjn / name :op1 "福建省")))
        :ARG2 (s23p / 牌坊
            :mod (s23j / 贞孝)
            :mod (s23k / 节烈)
            :quant 11
            :unit (s23u / 座)
            :mod (s23zg / 总共)))
    :op2 (s23e2 / exist-91
        :aspect state
        :ARG1 (s23hn / province
            :name (s23hnn / name :op1 "湖南省"))
        :ARG2 (s23p2 / 牌坊
            :quant (s23x1 / 1
                :mod (s23zs / 至少))
            :unit (s23u2 / 座))))

# ::snt 24
# sentence level graph:
(s24b / 认为-01
    :aspect state
    :ARG0 (s24sh / 社会
        :mod (s24xd / 现代))
    :manner (s24pu / 普遍)
    :ARG1 (s24id / identity-91
        :aspect state
        :ARG1 (s24t / 束缚-01
            :aspect state
            :ARG0 (s24p / 牌坊
                :mod (s24zj / 贞节))
            :ARG1 (s24zy / 自由
                :possessor (s24nz / 女子)))
        :ARG2 (s24zp / 糟粕
            :possessor (s24sh2 / 社会
                :mod (s24fj / 封建)))))

# ::snt 25
# sentence level graph:
(s25and / and
    :op1 (s25b / 认为-01
        :aspect state
        :mod (s25yo / 有)
        :mod (s25yi / 亦)
        :ARG0 (s25xz / 学者
            :mod (s25xd / 现代))
        :ARG1 (s25i / identity-91
            :aspect state
            :mod (s25qs / 其实)
            :ARG1 (s25p / 牌坊
                :mod (s25zj / 贞节))
            :ARG2 (s25gj / 工具
                :purpose (s25xy / 炫耀-01
                    :aspect performance
                    :ARG0 (s25rh / 人家
                        :mod (s25dh / 大户)
                        :mod (s25fy / 富有))
                    :ARG1 (s25dz / 地位
                        :mod (s25xh / 显赫)
                        :possessor s25rh)))))
    :op2 (s25j / 进行-01
        :aspect performance
        :polarity -
        :mod (s25bing / 并)
        :mod (s25zh / 真正)
        :ARG1 (s25k / 关怀-01
            :aspect state
            :ARG1 (s25fn / 妇女
                :mod (s25sj / 守节)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1i2)
               (document-creation-time :overlap s2h)
               (s2h :overlap s2i)
               (s2i :overlap s2d)
               (document-creation-time :before s3k2)
               (s3k2 :overlap s3h)
               (s3h :overlap s3i)
               (s3i :overlap s3b)
               (document-creation-time :overlap s4h)
               (s4h :overlap s4q)
               (s4h :overlap s4n)
               (s4n :overlap s4bb)
               (document-creation-time :before s5c)
               (document-creation-time :before s5g)
               (s5g :overlap s5d)
               (s5g :overlap s5r)
               (document-creation-time :before s6x)
               (document-creation-time :before s7i)
               (s7i :overlap s7b)
               (s7b :overlap s7x)
               (document-creation-time :before s8h)
               (s8h :overlap s8d)
               (s8h :overlap s8s)
               (document-creation-time :before s9sy)
               (s9sy :overlap s9ji)
               (document-creation-time :before s10b)
               (s10b :overlap s10z)
               (document-creation-time :before s11f)
               (s11f :overlap s11z)
               (document-creation-time :before s12d)
               (s12d :contained s12a)
               (s12a :overlap s12f)
               (document-creation-time :before s13d)
               (s13d :contained s13b)
               (document-creation-time :overlap s13l)
               (document-creation-time :before s14p)
               (s14p :overlap s14c)
               (s14c :overlap s14t)
               (document-creation-time :overlap s15n)
               (s15n :overlap s15i1)
               (s15n :overlap s15i2)
               (document-creation-time :overlap s16i)
               (s16i :overlap s16j)
               (s16i :overlap s16f)
               (document-creation-time :overlap s17h)
               (s17h :overlap s17x)
               (s17h :overlap s17y)
               (document-creation-time :before s18m)
               (s18m :overlap s18q)
               (s18q :overlap s18r)
               (s18r :overlap s18s)
               (document-creation-time :before s19t)
               (s19t :contained s19a)
               (s19a :overlap s19w)
               (s19a :overlap s19jf)
               (document-creation-time :before s20d)
               (s20d :contained s20w)
               (document-creation-time :overlap s21e)
               (s21e :overlap s21l)
               (document-creation-time :overlap s22b)
               (s22b :overlap s22w)
               (document-creation-time :before s23bd)
               (s23bd :overlap s23e1)
               (s23e1 :overlap s23e2)
               (document-creation-time :overlap s24b)
               (s24b :overlap s24t)
               (document-creation-time :overlap s25b)
               (s25b :overlap s25i)
               (s25b :overlap s25j)
               (s25j :overlap s25k))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2h)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3k2)
            (author :full-affirmative s3h)
            (author :full-affirmative s3i)
            (author :full-affirmative s3b)
            (author :full-affirmative s4h)
            (author :full-affirmative s4q)
            (author :full-affirmative s4n)
            (author :full-affirmative s4bb)
            (author :full-affirmative s5c)
            (author :full-affirmative s5g)
            (author :full-affirmative s5d)
            (author :full-affirmative s5r)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s8h)
            (author :full-negative s8d)
            (author :full-affirmative s8s)
            (author :full-affirmative s9sy)
            (author :full-affirmative s9ji)
            (author :full-affirmative s10b)
            (author :full-affirmative s10z)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12a)
            (author :full-affirmative s12f)
            (author :full-affirmative s13l)
            (author :full-affirmative s13b)
            (author :full-affirmative s14p)
            (author :full-affirmative s14c)
            (author :full-affirmative s14t)
            (author :full-affirmative s15n)
            (author :full-affirmative s15i1)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16f)
            (author :full-affirmative s17h)
            (author :full-affirmative s17x)
            (author :full-affirmative s17y)
            (author :full-affirmative s18m)
            (author :full-affirmative s18q)
            (author :full-affirmative s18r)
            (author :full-affirmative s18s)
            (author :full-affirmative s19a)
            (author :full-affirmative s19w)
            (author :full-affirmative s19jf)
            (author :full-affirmative s20w)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s22b)
            (author :full-affirmative s22w)
            (author :full-affirmative s23e1)
            (author :full-affirmative s23e2)
            (author :full-affirmative s24b)
            (author :full-affirmative s24t)
            (author :full-affirmative s25b)
            (author :full-affirmative s25i)
            (author :full-negative s25j)
            (author :full-affirmative s25k))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14pp)
            (s14pp :same-entity s17p)
            (s21p :subset-of s22p)
            (s21jf :subset-of s21p))
    )

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / and
    :op1 (s1a / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1b / 贞孝)
            :mod (s1c / 节烈))
        :ARG2 (s1o / 种
            :quant 1
            :part-of (s1o2 / 牌坊))
        :aspect state)
    :op2 (s1d / identity-91
        :ARG1 s1p
        :ARG2 (s1pr / 产物
            :mod (s1w / 文化)
            :mod (s1gd / 古代)
            :place (s1cn / country
                :name (s1nn / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2b / 贞孝)
        :mod (s2n / 节烈))
    :ARG2 (s2pr / 产物
        :ARG1-of (s2e / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2zj / 贞节)
                :mod (s2zb / 旌表)
                :place (s2sh / 社会
                    :mod (s2fk / 封建)
                    :place (s2cn / country
                        :name (s2nn / name :op1 "中国"))))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3b / 贞孝)
            :mod (s3n / 节烈))
        :ARG2 (s3y / 奖励
            :purpose (s3bb / 表扬-01
                :ARG1 (s3xw / 行为
                    :mod (s3sj / 守节-01
                        :ARG0 (s3nv / 女性))
                    :mod (s3sx / 守孝-00
                        :ARG0 s3nv))))
        :mod (s3zz / 则)
        :aspect state)
    :ARG2 (s3kz / 看重-01
        :ARG0 (s3sh / 社会
            :place (s3cn / country
                :name (s3nn / name :op1 "中国")))
        :ARG1 (s3and / and
            :op1 (s3zc / 贞操
                :possessor (s3nv2 / 妇女))
            :op2 (s3xy / 孝义
                :possessor s3nv2))
        :degree (s3fe / 非常)
        :temporal (s3sd / 时代
            :mod (s3fk / 封建))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4c / have-cause-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4t / 牌坊
            :mod (s4b / 贞孝节烈))
        :ARG2 (s4x / 牌坊
            :example (s4and / and
                :op1 (s4x1 / 贞节)
                :op2 (s4x2 / 贞寿)
                :op3 (s4x3 / 贞烈)
                :op4 (s4x4 / 节孝)
                :op5 (s4x5 / 节烈)))
        :mod (s4y / 亦)
        :aspect performance)
    :ARG2 (s4u / 不同-01
        :ARG1 (s4sj / 事迹
            :mod (s4sh / 生平)
            :mod (s4mg / 每个)
            :possessor (s4r / 人士
                :ARG1-of (s4bb / 表扬-01)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5v / 存在-01
        :ARG1 (s5zd / 制度
            :mod (s5zj / 旌表)
            :mod (s5bj / 贞节))
        :temporal (s5zt / 早于
            :op1 (s5qd / 秦代))
        :mod (s5jj / 就)
        :mod (s5yj / 已经)
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5z / 追溯-02
            :ARG0 (s5jz / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5b2 / 贞孝节烈))
                :mod (s5zu / 最)
                :mod (s5zw / 早)
                :aspect state)
            :ARG1 (s5md / 明代)
            :aspect performance)
        :op2 (s5d / 得到-01
            :ARG0 s5p
            :ARG1 (s5bz / 保证-01
                :ARG0 (s5fz / 法制))
            :mod (s5yy / 亦)
            :temporal (s5nj / 年间
                :mod s5md)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6v / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6b / 贞孝)
        :mod (s6n / 节烈))
    :temporal (s6er / 二代
        :mod (s6mq / 明清))
    :place (s6d / 地
        :mod (s6g / 各)
        :part-of (s6c / country
            :name (s6nn / name :op1 "中国")))
    :manner (s6ds / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7bf / 拨发-01
        :ARG0 (s7dj / 当局
            :mod (s7zf / 政府))
        :ARG1 (s7yl / 银两)
        :purpose (s7jz / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7b / 贞孝)
                :mod (s7n / 节烈)))
        :aspect performance)
    :ARG2 (s7yz / 种
        :quant 1
        :part-of (s7ff / 方法
            :quant 3
            :purpose (s7bs / 表扬-01
                :ARG0 (s7cc / 朝廷)
                :ARG1 (s7zj / 贞节)))
        :mod (s7jb / 旌表))
    :temporal (s7qd / 清代)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / have-cause-91
    :ARG1 (s8sl / 设立-01
        :ARG1 (s8jx / 节孝祠)
        :place (s8gd / 地
            :mod (s8ge / 各)
            :part-of (s8cn / country
                :name (s8nn / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8dd / 达到-01
        :polarity -
        :ARG1 (s8xg / 效果
            :purpose (s8zx / 彰显-01
                :ARG1 (s8and / and
                    :op1 (s8sj / 守节-01)
                    :op2 (s8sx / 守孝-00))))
        :cause (s8yx / 有限-00
            :ARG1 (s8sm / 数目
                :possessor (s8yl / 银两
                    :ARG1-of (s8bf / 拨发-01
                        :purpose (s8jz / 建-01
                            :ARG1 (s8pz / 牌坊))))))
        :temporal (s8qd / 清代)
        :mod (s8zh / 最后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9j / 实行-01
    :ARG0 (s9gov / government
        :mod (s9bz / 北洋))
    :ARG1 (s9jb / 旌表
        :mod (s9zj / 贞节))
    :temporal (s9h / 后
        :op1 (s9jl / 建立-01
            :ARG1 (s9mg / country
                :name (s9mn / name :op1 "中华民国"))))
    :mod (s9rr / 仍)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10zh / 遭到-01
        :ARG0 (s10fx / 习惯
            :mod (s10fs / 风俗)
            :ARG0-of (s10yq / 要求-04
                :ARG1 (s10kz / 恪守-01
                    :ARG0 (s10nx / 女性)
                    :ARG1 (s10zj / 贞节))))
        :ARG1 (s10cj / 冲击-01
            :ARG0 (s10ct / and
                :op1 (s10jf / 解放-01
                    :ARG1 (s10nv / 女性))
                :op2 (s10cy / 倡议
                    :topic (s10pd / 平等
                        :mod (s10nn / 男女)))
                :ARG1-of (s10yf / 引发-01
                    :ARG0 (s10wh / 运动
                        :mod (s10xw / 新文化))))
            :ARG1 s10fx)
        :temporal (s10bj / 不久)
        :mod (s10jj / 即)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11p / 废除-01
    :ARG1 (s11jb / 旌表
        :mod (s11zj / 贞节))
    :temporal (s11h / 后
        :op1 (s11zc / 执政-01
            :ARG0 (s11gm / 国民政府)))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12wj / government-organization
        :name (s12wn / name :op1 "文物局")
        :part-of (s12x / county
            :name (s12xn / name :op1 "衡阳县")
            :part-of (s12h / province
                :name (s12hn / name :op1 "湖南省")
                :part-of (s12g / country
                    :name (s12gn / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12p / 牌坊
        :mod (s12b / 贞孝)
        :mod (s12n / 节烈)
        :quant 1
        :unit (s12z / 座)
        :mod (s12zh / 最后)
        :ARG1-of (s12cz / 存在-01
            :ARG0 (s12cn / country
                :name (s12cnn / name :op1 "中国"))
            :mod (s12xc / 现)
            :aspect state)
        :ARG1-of (s12kz / 考证-01
            :ARG1 (s12sj / 时间)
            :mod (s12kk / 可)
            :aspect state))
    :manner (s12kc / 考查-01
        :ARG0 s12wj)
    :temporal (s12d / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13l / 位于-01
        :ARG0 (s13p / 牌坊
            :mod (s13zh / 这)
            :quant 1
            :unit (s13zz / 座))
        :ARG1 (s13cu / 村
            :mod (s13lsh / 柳树)
            :part-of (s13z / 镇
                :mod (s13ty / 台源)
                :part-of (s13x / 县
                    :mod (s13g / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13cm / 村民
            :mod (s13dd / 当地))
        :ARG1 s13p
        :purpose (s13sj / 守节-01
            :ARG0 (s13lh / person
                :mod (s13gs / 寡妇)
                :name (s13n / name :op1 "廖黄氏")))
        :temporal (s13d / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放上-01
        :ARG1 (s14sb / 石匾)
        :place (s14p / 牌坊))
    :op2 (s14k / 刻-01
        :ARG2 s14sb
        :ARG1 (s14zs / string-entity
            :value "节励松筠"
            :quant 4
            :unit (s14z / 字)
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14xs / person
                    :name (s14xn / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-91
                        :ARG2 (s14gg / country
                            :name (s14gn / name :op1 "中华民国"))
                        :ARG3 (s14zt / 总统
                            :mod (s14d / 大)
                            :ord (s14o / ordinal-entity
                                :value 2))))
                :aspect performance))
        :mod (s14ze / 则)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / but-91
    :ARG1 (s15bt / 不同-01
        :ARG1 (s15xs / 形式
            :mod (s15jz / 建筑)
            :ARG0-of (s15yy / 因应-01
                :ARG1 (s15dq / 地区
                    :mod (s15ge / 各))))
        :mod (s15lu / 略)
        :aspect state)
    :ARG2 (s15and / and
        :op1 (s15id1 / identity-91
            :ARG1 (s15x2 / 形式
                :mod (s15yb / 一般))
            :ARG2 (s15x3 / 形式
                :mod (s15pl / 牌楼))
            :aspect state)
        :op2 (s15id2 / identity-91
            :ARG1 (s15x4 / 形式
                :mod (s15ss / 少数))
            :ARG2 (s15x5 / 形式
                :mod (s15mb / 墓碑))
            :mod (s15z / 则)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16id / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :ARG1-of (s16cy / 常用-01
                :place (s16sm / 上面)))
        :ARG2 (s16zf / string-entity
            :value "钦旌节孝"
            :mod (s16dd / 等))
        :aspect state)
    :op2 (s16or / or
        :op1 (s16jz / 记载-01
            :place (s16xi / 下
                :part-of (s16qi / thing
                    :refer-person 3rd
                    :refer-number singular))
            :ARG1 (s16sj / 事迹
                :mod (s16xa / 相)
                :mod (s16zl / 资料)
                :topic (s16jf / 节妇))
            :aspect state)
        :op2 (s16fu / 附-01
            :place (s16lc / 两侧)
            :ARG1 (s16dl / 诗句
                :mod (s16dl2 / 对联)
                :mod (s16xg / 相关))
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17j / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17b / 贞孝节烈))
        :aspect performance)
    :ARG2 (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17zk / 准许-01
            :ARG0 (s17gf / 官方))
        :mod (s17bx / 必须)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18z / 掌控-01
        :ARG0 (s18df / 官
            :mod (s18dq / 地方))
        :ARG1 (s18cx / 程序
            :mod (s18jz / 建造))
        :aspect state)
    :op2 (s18b / consecutive
        :op1 (s18bg / 报告-01
            :ARG2 (s18dfn / 督抚
                :mod (s18zs / 直省))
            :temporal (s18h / 后
                :op1 (s18cf / 查访-01))
            :aspect performance)
        :op2 (s18sb / 上报-01
            :ARG1 (s18qs / 奏请-01
                :ARG1 (s18jb / 旌表))
            :ARG2 (s18lb / government-organization
                :name (s18lbn / name :op1 "礼部"))
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19gf / 政府)
        :ARG1 (s19ss / and
            :op1 (s19r / 人
                :ARG1-of (s19bb / 褒扬-01))
            :op2 (s19jsk / 家属)
            :op3 (s19tx / 同乡))
        :ARG2 (s19and / and
            :op1 (s19jb / 建-01
                :ARG0 s19tx
                :ARG1 (s19fg / 坊)
                :affectee (s19qi / person
                    :refer-person 3rd
                    :refer-number singular))
            :op2 (s19lb / 立-01
                :ARG0 s19tx
                :ARG1 (s19bei / 碑)))
        :temporal (s19q / 时期
            :mod (s19bzf / government
                :mod (s19bzb / 北洋)))
        :aspect performance)
    :op2 (s19cz / 撰写-01
        :ARG0 (s19gg / 官员
            :mod (s19dq / 地方))
        :ARG1 (s19bw / 碑文)
        :mod (s19yi / 亦)
        :mod (s19qin / 亲)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20c / 撰写-01
    :ARG0 (s20hz / person
        :name (s20hn / name :op1 "黄绶")
        :ARG1-of (s20h / have-org-role-91
            :ARG2 (s20jc / government-organization
                :name (s20jn / name :op1 "高等" :op2 "检察厅")
                :place (s20sc / province
                    :name (s20scn / name :op1 "四川")))
            :ARG3 (s20jcz / 检察长)))
    :ARG1 (s20bw / 碑文)
    :affectee (s20nx / person
        :mod (s20gs / 寡妇)
        :name (s20nn / name :op1 "牛萧福贞")
        :ARG0-of (s20cs / 惨死-01
            :place (s20cd / city
                :name (s20cdn / name :op1 "成都"))
            :aspect performance))
    :mod (s20ru / 如)
    :temporal (s20d / date-entity
        :year 1924
        :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21ex / exist-91
        :ARG1 (s21dq / 地区
            :mod (s21tj / 台金))
        :ARG2 (s21p / 牌坊
            :mod (s21b / 贞孝)
            :mod (s21n / 节烈)
            :quant (s21x / 10
                :mod (s21zs / 至少))
            :unit (s21z / 座))
        :aspect state)
    :op2 (s21wz / 位于-01
        :ARG0 (s21jx / 节孝坊
            :possessor (s21mu / 母
                :possessor (s21ql / person
                    :name (s21qln / name :op1 "邱良功"))))
        :ARG1 (s21js / county
            :name (s21jsn / name :op1 "金门县"))
        :aspect state)
    :op3 (s21lw / 列为-01
        :ARG1 s21jx
        :ARG2 (s21gj / 古迹
            :mod (s21gd / 国定))
        :mod (s21geng / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22q / 其他)
        :mod (s22y / 有名)
        :mod (s22bz / 贞孝)
        :mod (s22jj / 节烈))
    :ARG1 (s22a / and
        :op1 (s22l / 贞孝坊
            :mod (s22ls / 林氏)
            :place (s22dj / city-district
                :name (s22djn / name :op1 "大甲区")
                :part-of (s22tz / city
                    :name (s22tzn / name :op1 "台中市"))))
        :op2 (s22h / 节孝坊
            :mod (s22hs / 黄氏)
            :place (s22gy / park
                :name (s22gyn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                :part-of (s22tb / city
                    :name (s22tbn / name :op1 "台北市")))))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23r / 报道-01
    :ARG0 (s23nw / newspaper
        :name (s23nwn / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23a / and
        :op1 (s23ex / exist-91
            :ARG1 (s23xm / city
                :name (s23xmn / name :op1 "厦门市")
                :part-of (s23fj / province
                    :name (s23fjn / name :op1 "福建省")))
            :ARG2 (s23p / 牌坊
                :quant 11
                :unit (s23z / 座)
                :mod (s23b / 贞孝)
                :mod (s23nn / 节烈))
            :mod (s23ss / 总共)
            :temporal (s23xz / 现在)
            :mod (s23h / 还)
            :aspect state)
        :op2 (s23ex2 / exist-91
            :ARG1 (s23hn / province
                :name (s23hnn / name :op1 "湖南省"))
            :ARG2 (s23q / 牌坊
                :quant (s23one / 1
                    :mod (s23zs / 至少))
                :unit (s23z2 / 座))
            :mod (s23zz / 则)
            :aspect state))
    :temporal (s23d / date-entity
        :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24s / 认为-01
    :ARG0 (s24sh / 社会
        :mod (s24xd / 现代))
    :ARG1 (s24a / and
        :op1 (s24sf / 束缚-01
            :ARG0 (s24pz / 牌坊
                :mod (s24tj / 贞节))
            :ARG1 (s24zy / 自由
                :possessor (s24nz / 女子))
            :aspect state)
        :op2 (s24id / identity-91
            :ARG1 s24sf
            :ARG2 (s24zao / 糟粕
                :possessor (s24sh2 / 社会
                    :mod (s24fk2 / 封建)))
            :aspect state))
    :manner (s24pt / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25rw / 认为-01
        :ARG0 (s25xz / 学者
            :mod (s25xd / 现代))
        :ARG1 (s25id / identity-91
            :ARG1 (s25p / 牌坊
                :mod (s25tj / 贞节))
            :ARG2 (s25gj / 工具
                :purpose (s25xy / 炫耀-01
                    :ARG0 (s25rj / 人家
                        :mod (s25dh / 大户)
                        :ARG0-of (s25fy / 富有-01))
                    :ARG1 (s25dz / 地位
                        :mod (s25xh / 显赫)
                        :possessor s25rj)
                    :aspect activity))
            :aspect state)
        :mod (s25qs / 其实)
        :mod (s25yi / 亦)
        :aspect state)
    :op2 (s25jz / 进行-01
        :polarity -
        :mod (s25bl / 并)
        :ARG1 (s25gh / 关怀-01
            :ARG1 (s25fn / 妇女
                :mod (s25sj / 守节))
            :mod (s25zz / 真正)
            :aspect state)
        :aspect activity))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1a)
               (s1a :overlap s1d)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3kz)
               (s3kz :overlap s3i)
               (s3i :overlap s3bb)
               (s3bb :overlap s3sj)
               (s3bb :overlap s3sx)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4u)
               (s4u :overlap s4bb)
               (document-creation-time :before s5z)
               (s5z :before s5v)
               (s5z :overlap s5jz)
               (s5z :overlap s5d)
               (s5d :overlap s5bz)
               (document-creation-time :before s6er)
               (s6er :contained s6v)
               (document-creation-time :before s7qd)
               (s7qd :contained s7i)
               (s7i :overlap s7bf)
               (s7i :overlap s7bs)
               (s7bf :overlap s7jz)
               (document-creation-time :before s8qd)
               (s8qd :contained s8dd)
               (s8dd :after s8sl)
               (s8dd :overlap s8yx)
               (s8dd :overlap s8zx)
               (s8zx :overlap s8sj)
               (s8zx :overlap s8sx)
               (s8yx :overlap s8bf)
               (s8bf :overlap s8jz)
               (document-creation-time :before s9j)
               (s9j :before s9jl)
               (document-creation-time :before s10zh)
               (s10zh :overlap s10cj)
               (s10cj :overlap s10yq)
               (s10yq :overlap s10kz)
               (s10cj :overlap s10jf)
               (s10jf :overlap s10yf)
               (s10cj :overlap s10cy)
               (document-creation-time :before s11p)
               (s11p :before s11zc)
               (document-creation-time :before s12d)
               (s12d :contained s12f)
               (s12f :overlap s12cz)
               (s12f :overlap s12kz)
               (s12f :overlap s12kc)
               (document-creation-time :overlap s13l)
               (document-creation-time :before s13d)
               (s13d :contained s13j)
               (s13j :overlap s13sj)
               (document-creation-time :overlap s14k)
               (s14k :overlap s14f)
               (document-creation-time :before s14t)
               (document-creation-time :overlap s15bt)
               (s15bt :overlap s15yy)
               (s15bt :overlap s15id1)
               (s15id1 :overlap s15id2)
               (document-creation-time :overlap s16id)
               (s16id :overlap s16cy)
               (s16id :overlap s16jz)
               (s16jz :overlap s16fu)
               (document-creation-time :overlap s17j)
               (s17j :overlap s17d)
               (s17d :overlap s17zk)
               (document-creation-time :overlap s18z)
               (document-creation-time :before s18bg)
               (s18bg :before s18cf)
               (s18bg :after s18sb)
               (s18sb :overlap s18qs)
               (document-creation-time :before s19q)
               (s19q :contained s19y)
               (s19y :overlap s19jb)
               (s19y :overlap s19lb)
               (s19y :overlap s19bb)
               (s19q :contained s19cz)
               (document-creation-time :before s20d)
               (s20d :contained s20c)
               (s20c :after s20cs)
               (s20c :overlap s20h)
               (document-creation-time :overlap s21ex)
               (s21ex :overlap s21wz)
               (s21ex :overlap s21lw)
               (document-creation-time :overlap s22b)
               (document-creation-time :before s23d)
               (s23d :contained s23r)
               (s23r :overlap s23ex)
               (s23ex :overlap s23ex2)
               (document-creation-time :overlap s24s)
               (s24s :overlap s24sf)
               (s24s :overlap s24id)
               (document-creation-time :overlap s25rw)
               (s25rw :overlap s25id)
               (s25id :overlap s25xy)
               (s25rw :overlap s25jz)
               (s25jz :overlap s25gh))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1d)
            (author :full-affirmative s2i)
            (author :full-affirmative s3kz)
            (author :full-affirmative s3i)
            (author :full-affirmative s3bb)
            (author :full-affirmative s3sj)
            (author :full-affirmative s3sx)
            (author :full-affirmative s4d)
            (author :full-affirmative s4u)
            (author :full-affirmative s4bb)
            (author :full-affirmative s5z)
            (author :full-affirmative s5v)
            (author :full-affirmative s5jz)
            (author :full-affirmative s5d)
            (author :full-affirmative s5bz)
            (author :full-affirmative s6v)
            (author :full-affirmative s7i)
            (author :full-affirmative s7bf)
            (author :full-affirmative s7bs)
            (author :full-affirmative s7jz)
            (author :full-negative s8dd)
            (author :full-affirmative s8sl)
            (author :full-affirmative s8yx)
            (author :full-affirmative s8zx)
            (author :full-affirmative s8sj)
            (author :full-affirmative s8sx)
            (author :full-affirmative s8bf)
            (author :full-affirmative s8jz)
            (author :full-affirmative s9j)
            (author :full-affirmative s9jl)
            (author :full-affirmative s10zh)
            (author :full-affirmative s10cj)
            (author :full-affirmative s10yq)
            (author :full-affirmative s10kz)
            (author :full-affirmative s10jf)
            (author :full-affirmative s10yf)
            (author :full-affirmative s10cy)
            (author :full-affirmative s11p)
            (author :full-affirmative s11zc)
            (author :full-affirmative s12f)
            (author :full-affirmative s12cz)
            (author :neutral-affirmative s12kz)
            (author :full-affirmative s12kc)
            (author :full-affirmative s13l)
            (author :full-affirmative s13j)
            (author :full-affirmative s13sj)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s15bt)
            (author :full-affirmative s15yy)
            (author :full-affirmative s15id1)
            (author :full-affirmative s15id2)
            (author :full-affirmative s16id)
            (author :full-affirmative s16cy)
            (author :neutral-affirmative s16jz)
            (author :full-affirmative s16fu)
            (author :full-affirmative s17j)
            (author :full-affirmative s17d)
            (author :full-affirmative s17zk)
            (author :full-affirmative s18z)
            (author :full-affirmative s18bg)
            (author :full-affirmative s18cf)
            (author :full-affirmative s18sb)
            (author :full-affirmative s18qs)
            (author :full-affirmative s19y)
            (author :full-affirmative s19jb)
            (author :full-affirmative s19lb)
            (author :full-affirmative s19bb)
            (author :full-affirmative s19cz)
            (author :full-affirmative s20c)
            (author :full-affirmative s20cs)
            (author :full-affirmative s20h)
            (author :full-affirmative s21ex)
            (author :full-affirmative s21wz)
            (author :full-affirmative s21lw)
            (author :full-affirmative s22b)
            (author :full-affirmative s23r)
            (author :full-affirmative s23ex)
            (author :full-affirmative s23ex2)
            (author :full-affirmative s24s)
            (author :full-affirmative s24sf)
            (author :full-affirmative s24id)
            (author :full-affirmative s25rw)
            (author :full-affirmative s25id)
            (author :full-affirmative s25xy)
            (author :full-negative s25jz)
            (author :full-affirmative s25gh))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4t)
            (s4t :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s17p :same-entity s24pz)
            (s24pz :same-entity s25p)
            (s9gov :same-entity s19bzf)
            (s21jx :subset-of s21p))
)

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
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; identity-91 :ARG2 一种; 一种; 牌坊 :part 一种; and :op2 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 产物 :mod 古代; 产物 :place country
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节
  you have, the gold does not: have-cause-91; have-cause-91 :aspect state; have-cause-91 :ARG1 identity-91; identity-91 :aspect state; 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect process; 衍生-01 :ARG0 制度; 制度 :mod 贞节; have-cause-91 :ARG2 制度
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :aspect state; have-cause-91 :ARG1 identity-91; identity-91 :aspect state; identity-91 :mod 则; 则; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 表扬-01 :ARG1 奖励; 表扬-01 :aspect state; 行为 :mod 守节; 行为 :mod 守孝; 行为 :mod 女性 ... (6 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00 ... (17 more)
  you have, the gold does not: have-cause-91 :aspect state; have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :aspect process; 区分-02 :mod 亦; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊 ... (7 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (11 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :mod 则; 则; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :aspect state ... (19 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 兴建-01 :place 各地; 各地; 各地 :part country
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :place 地; 地; 地 :mod 各; 各; country :part 地; 兴建-01 :temporal 二代; 二代; 二代 :mod 明清
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三"; 表扬-01 :ARG1 旌表 ... (3 more)
  you have, the gold does not: identity-91 :aspect state; 拨发-01 :aspect performance; 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 方法 :part 一种; 方法 :quant 3; 方法 :unit 种; 种 ... (3 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; 设立-01 :ARG1 节孝祠; 节孝祠; 设立-01 :place country; country :quant 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 拨发-01 :ARG1 银两; 拨发-01; 拨发-01 :purpose 建-01 ... (14 more)
  you have, the gold does not: have-cause-91 :aspect state; 当局 :temporal 清代; 设立-01 :ARG1 祠; 祠; 祠 :mod 节孝; 节孝; 设立-01 :place 地; 地 :mod 各; country :part 地; 设立-01 :mod 最后; have-cause-91 :ARG2 达到-01; 达到-01 :aspect state; 效果 :purpose 彰显-01; 彰显-01 :ARG1 守节 ... (4 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :aspect performance; 实行-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :mod 贞节; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 冲击-01 :ARG1 习惯; 遭到-01 :cause and; 引发-01 :ARG1 解放-01; 倡议-01 :ARG1 and; and; and :op1 平等-01; 平等-01; 平等-01 :ARG1 男女; 平等-01 :aspect state ... (2 more)
  you have, the gold does not: 恪守-01 :ARG1 习惯; 恪守-01 :ARG0 女性; 遭到-01 :cause 引发-01; 引发-01 :ARG1 and; 倡议-01 :ARG1 平等; 平等; 平等 :mod 男女; 遭到-01 :mod 即; 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01; 废除-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 贞节; 废除-01 :temporal 执政-01; 执政-01 :aspect performance; 执政-01 :mod 后; 废除-01 :aspect performance
  you have, the gold does not: 后 :op1 执政-01; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "中华"; name :op2 "人民"; name :op3 "共和国"; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization ... (19 more)
  you have, the gold does not: 考查-01; 考查-01 :aspect performance; 考查-01 :ARG0 文物局; 文物局; 文物局 :place county; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province ... (19 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; 建-01 :affectee individual-person; individual-person; individual-person :name name ... (4 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 牌坊 :quant 1; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊; 建-01 :affectee person; person; person :name name; person :mod 守节 ... (4 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二; 第二 ... (8 more)
  you have, the gold does not: 刻-01 :aspect state; 刻-01 :mod 而; 而; 刻-01 :ARG1 string-entity; string-entity; string-entity :value "节励松筠"; 刻-01 :ARG2 石匾; 题写-01 :ARG1 刻-01; 题写-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 country ... (5 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (22 more)
  you have, the gold does not: 不同-01; 不同-01 :aspect state; 不同-01 :ARG1 形式; 不同-01 :degree 略; 略; 不同-01 :ARG2 地区; 地区 :mod 各; 因应-00 :ARG1 不同-01; 因应-00
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (23 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :mod 常用; 常用; 字 :quant 4; 字 :place 牌坊上面; 牌坊上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :aspect state; 记载-01 :mod 可能; 可能 ... (17 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 得到-01; 得到-01 :aspect performance; 得到-01 :mod 必须; 兴建-01 :mod 才能; 才能
  you have, the gold does not: have-condition-91; have-condition-91 :aspect state; have-condition-91 :mod 必须; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 准许-01; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 兴建-01
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; 报告-01 :ARG0 官; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name ... (6 more)
  you have, the gold does not: and; and :op1 掌控-01; and :op2 consecutive; consecutive :op1 查访-01; 查访-01 :temporal 后; consecutive :op2 报告-01; consecutive :op3 奏请-00; 奏请-00 :ARG1 旌表-00; 旌表-00; 奏请-00 :ARG2 礼部; 礼部; 礼部 :name name; 奏请-00 :mod 上报-00; 上报-00
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG0 政府; 政府; and :ARG1 and; and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91 ... (33 more)
  you have, the gold does not: 允许-01 :aspect performance; 允许-01 :ARG0 government; government; government :mod 北洋; 北洋; 建-01 :ARG0 同乡; 建-01; 建-01 :aspect performance; 建-01 :ARG1 坊; 坊; 建-01 :affectee thing; thing; thing :refer-person 3rd; thing :refer-number singular ... (4 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; 撰写-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state ... (14 more)
  you have, the gold does not: 撰写-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee person; person; person :name name; person :mod 寡妇; 惨死-00 :ARG1 person ... (6 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and; and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; and :ARG2 列为-01; 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op1 "邱良功"; name :op2 "母" ... (8 more)
  you have, the gold does not: exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 10; 10 :mod 至少; 位于-01 :ARG1 牌坊; name :op2 "县"
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 有名; 有名; 牌坊 :mod 节烈; 节烈; 牌坊 :mod 贞孝; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name ... (15 more)
  you have, the gold does not: 有名-00 :ARG1 牌坊; 有名-00; and :op1 坊; 坊; 坊 :mod 贞孝; 坊 :possessor person; person; person :name name; 坊 :place 区; 区; 区 :mod 大甲; 大甲; city :part 区; and :op2 坊 ... (14 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; name :op1 "厦门市"; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03 ... (10 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :aspect state; exist-91 :source 报道-01; 报道-01; 报道-01 :aspect performance; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013; exist-91 :mod 现在; exist-91 :mod 还; exist-91 :ARG1 city ... (11 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍
  you have, the gold does not: 认为-01 :manner 普遍; 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 束缚-01 :aspect state; 自由 :possessor 女子; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 关怀-01 :mod 真正; 关怀-01 :aspect process; 关怀-01 :polarity -; and-contrast :topic 贞节牌坊; 贞节牌坊
  you have, the gold does not: and; and :op1 认为-01; 认为-01 :mod 有; 有; 认为-01 :ARG1 identity-91; identity-91 :aspect state; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; and :op2 进行-01; 进行-01 :aspect performance ... (5 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)) ... (127 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :overlap have-cause-91(s2)); (have-cause-91(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 衍生-01(s2)); (author :full-affirmative have-cause-91(s2)); (author :full-affirmative 衍生-01(s2)); (看重-01(s3) :overlap have-cause-91(s3)); (have-cause-91(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (author :full-affirmative have-cause-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap have-cause-91(s4)); (have-cause-91(s4) :overlap 区分-02(s4)); (author :full-affirmative have-cause-91(s4)); (author :full-affirmative 区分-02(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (追溯-02(s5) :overlap 记载-01(s5)); (author :full-affirmative 记载-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (identity-91(s7) :overlap 拨发-01(s7)); (拨发-01(s7) :overlap 兴建-01(s7)) ... (56 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :mod 古代; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 行为 :mod 守孝-00; 守孝-00; 守孝-00 :ARG0 女性; identity-91 :mod 则; 则; identity-91 :aspect state ... (4 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 表扬-01 :aspect performance; 人士 :quant 每; 每 ... (5 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :example and; 区分-02 :mod 亦; 区分-02 :aspect performance; have-cause-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG1 事迹; 事迹 :mod 每个; 每个; 事迹 :possessor 人士; 不同-01 :mod 均 ... (1 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 记载 :mod 早; 早; 最 :degree 早 ... (9 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊 ... (13 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 兴建-01 :place 各地; 各地; 各地 :part country
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :temporal 二代; 二代; 二代 :mod 明清; 兴建-01 :place 地; 地; 地 :mod 各; 各; country :part 地
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (6 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种; 方法 :quant 3; 表扬-01 :ARG1 贞节 ... (3 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 设立-01 :ARG0 当局; 当局; 当局 :era 清代; 设立-01 :place country; country :quant 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 数目 :mod 银两; 建-01 :aspect process; 拨发-01 :aspect performance ... (10 more)
  you have, the gold does not: 设立-01 :place 地; 地 :mod 各; country :part 地; have-cause-91 :ARG2 达到-01; 效果 :purpose 彰显-01; and :op1 守节-01; 守节-01; and :op2 守孝-00; 守孝-00; 达到-01 :cause 有限-00; 有限-00; 有限-00 :ARG1 数目; 数目 :possessor 银两; 达到-01 :temporal 清代 ... (2 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :aspect performance; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01 :aspect state; 要求-02 :aspect performance; 冲击-01 :aspect performance; 遭到-01 :cause and; 引发-01 :ARG1 解放-01; 引发-01 :aspect performance; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and ... (7 more)
  you have, the gold does not: 要求-04 :ARG0 习惯; 要求-04; 要求-04 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 冲击-01 :ARG0 and; and :op2 倡议; 倡议; 倡议 :topic 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 and; 遭到-01 :temporal 不久; 遭到-01 :mod 即; 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :temporal 后; 后 :op1 执政-01
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :mod and; and ... (8 more)
  you have, the gold does not: name :op1 "文物局"; county :part government-organization; county; county :name name; name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country; country :name name ... (25 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; 建-01 :affectee individual-person; individual-person; individual-person :name name ... (5 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 牌坊 :quant 1; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊; 建-01 :purpose 守节-01; 守节-01; 守节-01 :ARG0 person; person ... (5 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 放上-01 :aspect performance; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二; 第二 ... (9 more)
  you have, the gold does not: 刻-01 :ARG2 石匾; 刻-01 :ARG1 string-entity; string-entity; string-entity :value "节励松筠"; string-entity :quant 4; string-entity :unit 字; 字; 题写-01 :ARG1 string-entity; 题写-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 country ... (9 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91 ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG1 形式; 因应-01 :ARG0 形式; 地区 :mod 各; 不同-01 :mod 略; 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; and :op2 identity-91 ... (5 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (18 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 常用-01 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :place 下; 下; thing :part 下; thing ... (13 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; 报告-01 :ARG0 官; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 奏请-00; 奏请-00 :ARG1 旌表 ... (3 more)
  you have, the gold does not: and; and :op1 掌控-01; and :op2 consecutive; consecutive :op1 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op2 上报-01; 上报-01 :ARG1 奏请-01; 奏请-01; 奏请-01 :ARG1 旌表
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡 ... (23 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊; 建-01 :affectee person; person; person :refer-person 3rd; person :refer-number singular; and :op2 立-01; 立-01 :ARG0 同乡; 立-01 :ARG1 碑 ... (15 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; 撰写-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op2 "高等"; name :op3 "检察厅" ... (15 more)
  you have, the gold does not: 撰写-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op1 "高等"; name :op2 "检察厅"; government-organization :place province; province; province :name name; have-org-role-91 :ARG3 检察长 ... (14 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :ARG0 牌坊; name :op1 "金门"
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 10; 10 :mod 至少; and :op2 位于-01; 位于-01 :ARG0 节孝坊; 节孝坊; 节孝坊 :possessor 母; 母; 母 :possessor person; person; person :name name; name :op1 "金门县" ... (4 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏"; 贞孝坊 :place district; district; district :name name; city :part district; 节孝坊 :mod individual-person; individual-person ... (7 more)
  you have, the gold does not: 贞孝坊 :mod 林氏; 林氏; 贞孝坊 :place city-district; city-district; city-district :name name; city :part city-district; 节孝坊 :mod 黄氏; 黄氏; name :op1 "二二八"; name :op2 "和平"; name :op3 "纪念"; name :op4 "公园"
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :mod 总共; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03 ... (10 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 and; and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :mod 总共; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; and :op2 exist-91 ... (12 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; identity-91 :ARG1 束缚-01; 糟粕 :possessor 社会; 社会 :mod 封建; 认为-01 :manner 普遍
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 人家 :mod 富有; 富有; 炫耀-01 :aspect performance; identity-91 :mod 其实; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 关怀-01 :aspect process; 关怀-01 :polarity - ... (2 more)
  you have, the gold does not: and; and :op1 认为-01; 认为-01 :ARG1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 富有-01 :ARG0 人家; 富有-01; 地位 :possessor 人家; 炫耀-01 :aspect activity; identity-91 :aspect state; 认为-01 :mod 其实 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (document-creation-time :before 兴建-01(s6)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)) ... (111 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :overlap 看重-01(s3)); (看重-01(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (表扬-01(s3) :overlap 守节-01(s3)); (表扬-01(s3) :overlap 守孝-00(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (区分-02(s4) :overlap 不同-01(s4)); (不同-01(s4) :overlap 表扬-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 追溯-02(s5)); (追溯-02(s5) :before 存在-01(s5)); (追溯-02(s5) :overlap 记载-01(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (得到-01(s5) :overlap 保证-01(s5)); (author :full-affirmative 记载-01(s5)); (author :full-affirmative 保证-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (document-creation-time :before 二代(s6)); (二代(s6) :contained 兴建-01(s6)) ... (107 more)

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
