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
  - When a line holds two full sentences split by 。, the gold writes `(x / and :op1 (...) :op2 (...))`, not `multi-sentence`.
  - A second top-level graph, a comment line inside a graph, or an unbalanced parenthesis makes the sentence fail, and can break the rest of the document.
- Every concept node needs its own variable, leaves included. This covers modifiers, units, adverbs, time words and abstract concepts. Only numbers, `-`, `+` and quoted strings may stand bare.
  - Right: `:mod (s1x2 / 收费)`, `:unit (s1u / 间)`, `:frequency (s25r / rate-entity-91 :ARG1 2 :ARG2 (s25t / temporal-quantity :quant 1 :unit (s25u / 天)))`, `:op1 (s12d / date-entity :year 1993 :month 10)`.
  - Wrong: `:mod 收费`, `:unit 间`, `(rate-entity-91 ...)` or `(date-entity ...)` with no variable. These either parse as None or lose the node.
- Concepts never contain spaces. `1760 万`, `村庄 和 城镇` and `高 得 多` all broke the parse.
  - Write a coordination as `(a / and :op1 (...) :op2 (...))`.
  - Write a multi-word name as a named entity, one `:opN` per token.
  - Write a number with 万 as one token (`1760万`) or in digits (17600000).
- Use only roles that exist in the spec, plus `:end-state`, which the gold uses for the result of 转型为/改组为 X: `转型-01 :ARG0 company :end-state (频道 ...)`.
  - Never use `:location` (write `:place`), `:poss` (write `:possessor`; `:poss` was written again in a run), or `:time` outside a date-entity.
  - Invented roles such as `:op-list`, `:quant-of` and `:quant-approx` break the scoring.
- Never put `:modal-strength` inside the sentence graphs. Modality goes only in the document-level `:modal` list.
- Clock times:
  - Never write a colon (`:time 23:44` breaks the parse).
  - Convert to the 24-hour clock from context: 每晚 7:30 is 19h30m, 当晚 11:30 is 23h30m.
  - Write `(d / date-entity :time (t / 19h30m))`. Some gold has the form `h19m30`; either is a single token.
  - 零时 is `00h00m`, 五时半 is `05h30m`.
  - "介乎 X 和 Y" is `介乎-01 :ARG0 thing :ARG1 (r / range :op1 (date-entity ...) :op2 (date-entity ...))`.
- Negation needs both `:polarity -` on the event in the graph AND `(author :full-negative event)` in the document level.
  - Examples: 不被允许, 未能启播, 不设, 无需上班 (write `上班-01 :polarity -`, without a 需要 node).
  - Put the polarity on the main negated event only, not on its sub-events too: 未能启播 → only `启-01 :polarity -`.
- Tokens: follow the given segmentation. Each separately written token is its own concept; never glue tokens into one concept.
  - `贞孝 节烈 牌坊` is `牌坊 :mod 贞孝 :mod 节烈`. The single token `贞孝节烈` stays one concept.
  - More cases from the gold: `极端 情况` → `情况 :mod 极端`; `扶手 电梯` → `电梯 :mod 扶手`; `暴雨 警告 信号` → `信号 :mod 警告 :mod 暴雨`; `风俗 习惯` → `习惯 :mod 风俗`.
  - A pattern like `五百 年 一 遇` is an event: `遇-01 :frequency (r / rate-entity-91 :ARG1 1 :ARG3 (t / temporal-quantity :quant 500 :unit (y / 年))) :aspect habitual`.
- Keep a verb token whole as the predicate. Do not swap in a shorter verb or a synonym:
  - 改为 → `改为-01` (ARG1 thing changed, ARG2 changed to), not 改变-01
  - 购自 → `购自-01` (ARG2 the source), not 购-01
  - 自制 → `自制-01`
  - 定下 → `定下-01`
  - 批准 → `批准-01`; 批 alone or 获批 → `批-01` (the thing approved is ARG1)
  - 放上 → `放上-01`
  - 处于 → `处于-01` (ARG0 theme, ARG1 state)
  - 无意 → `无意-01` (ARG0, ARG1 the event not intended; do not reduce it to polarity)
  - 来自 → `来自-01`
  - 告吹, 回放 → `-00`
- Verbs missing from PropBank (开考, 重考, 不战而降 and others): the gold writes `-01`.
  - Look the compound up first. Split it into PropBank parts only where natural: 启播 → `启-01 :ARG0 station :ARG1 (b / 播-01 :aspect habitual)`, 批予 → `批-01 :ARG1 (予-01 …)`. 迁至 → `迁至-01`, 售予 → `售-01 :ARG2 buyer`.
- Names get one `:opN` per token as segmented: `加拿大 中文 电视 有限 公司` gives five ops. A single token such as 敏昂莱 stays one op.
  - A name includes its trailing generic tokens when they are part of it: 温哥华 市 → `"温哥华" "市"`; 列治文 时代坊 商场 → building with three ops; 香港 亚洲 电视 → company with three ops.
  - A country or region written before an organization is `:place`, not part of the name: 中国 中央 电视台 → `company :name "中央" "电视台" :place country 中国`; 台湾 TVBS → `company "TVBS" :place country-region 台湾`.
- Units and classifiers stay in Chinese, as a `:unit` node with the number as `:quant`.
  - 一间收费电视台 → `电视台 :quant 1 :unit (u / 间)`.
  - The same for 两条频道 (条), 三套 (套), 两项 (项), 一座 (座), 一位考生 (位), 一个专业 (个), 数千名士兵 (`:quant 数千 :unit 名`).
  - Measure units are the Chinese word too: `temporal-quantity :quant 16 :unit (u / 小时)`, likewise 毫米, 年, 港元, 加元.
- Approximate numbers go in `:quant` as Chinese words: 数千, 数万, 几, 许多, 大量, 一些.
  - 大部分 and 小部分 modifying a noun are `:mod`: 大部分时段 → `时段 :mod (x / 大部分)`.
- Pronouns and demonstratives:
  - Personal pronouns are concepts of the word itself with person and number: `(t / 他 :refer-person 3rd :refer-number singular)`, and the same for 其, 我, 我们.
  - 之/它 referring to a thing is `(t / thing :refer-person 3rd :refer-number singular)`.
  - Link pronouns by coreference, not by re-entrancy.
  - 该X / 此X / 这座X: the noun with the demonstrative as `:mod`: 该台 → `(t / 台 :mod (g / 该))`; 此牌照 → `牌照 :mod (c / 此)`. Do not use refer-number for these, and do not replace 该台 with 电视台.
- Named-entity types used in the gold:
  - `company`: TV broadcasters and business groups.
  - `government-organization`: CRTC, 礼部, 港府, 医管局.
  - Plain 政府 and 当局 are not named entities: `(g / 政府)`, `(d / 当局)`. Keep the word used: 当局 stays 当局, not 政府. 北洋 政府 → `government :mod 北洋`; the single token 国民政府 is a plain concept.
  - `organization`: 天文台.
  - `international-organization`: 联合国.
  - `military`: armed groups.
  - `war`: named operations and named wars.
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
  - `individual-person`: named individuals.
  - `product`: named products.
- Languages (普通话, 粤语, 中文, 韩语…) are named entities `(l / language :name (n / name :op1 "普通话"))`. Attach them with `:medium`:
  - 以普通话广播 → `广播-01 :medium language`
  - 中文电视台 → `电视台 :medium language`
  - 韩语节目时段 → `时段 :medium language`
- Means of transmission take `:medium`: 以同一讯号播放 → `播放-01 :medium 讯号`; 以有线/卫星电视接收; 在…系统播放. A tool or technology (以卫星技术引入) is `:instrument`.
- Office holders: `person :ARG1-of (h / have-org-role-91 :ARG2 organization :ARG3 title)`.
  - Kinship and personal relations: `person :ARG1-of (h / have-rel-role-91 :ARG2 other-person :ARG3 role-word)`. Example: 章建国（即章小蕙之父）→ `:ARG3 (f / 父)`.
  - The gold uses the -91 labels even though the guidelines write -92. Never use `:mod` for these and never give them an ARG0.
- Relations:
  - Location of an entity is `:place`: 加拿大的电视台 → `电视台 :place country`. Administrative nesting is `:part-of`.
  - 原属X的牌照 → `牌照 :ARG0-of (b / 属-02 :ARG1 X :mod (y / 原))`.
  - "X 等 Y" listing examples → `Y :example X`. "粤语、国语和旁遮普语等语言" → `语言 :ARG2-of (i / include-91 :ARG1 (a / and :op1 … :op4 (d / 等)))`.
  - A shared possessor or modifier over a list is distributed: 中央电视台和TVBS的新闻节目 → `(and :op1 (节目 :possessor A) :op2 (节目 :possessor B))`. 韩语及越南语节目时段 → two 时段 nodes under `and`.
  - Copula "X 是/为 Y" (equating): `identity-91` (ARG1 X, ARG2 Y). This includes "长度为一小时" and "最大股东为 X". Never write `是-01` or `为-01`.
  - A thetic 有 (there are N … in place) is `exist-91` (ARG1 location, ARG2 theme). Possession (拥有, 只有X) is `have-91`. 设有 stays `设有-01`.
  - 总部设于X → `设-01 :ARG1 总部 :ARG3 X`, with no ARG0.
  - Superlative 最+adjective → `:ARG1-of (h / have-degree-91 :ARG2 (d / 大) :ARG3 (z / 最))`. Never write the concepts `最大` or `最早`.
- Temporal and prepositional words stay as concepts with the time or event as `:op1`; do not drop them into a bare date-entity.
  - `截至 2024年2月` → `:temporal (x / 截至 :op1 (d / date-entity :year 2024 :month 2))`. The same holds for 自…以来, 直至, X 后 / X 前 (`(h / 后 :op1 event)`), 内 (`(n / 内 :op1 (temporal-quantity …))`) and 初期 (`(c / 初期 :op1 event)`).
  - 2023年下半年 → `(下半年 :year 2023)`. 同年秋季 → `(d / date-entity :year 2001 :season (q / 秋季))`.
  - 每天 alone → `:frequency (m / 每天)`. 每天播放两次 → rate-entity-91 as above.
- Chinese discourse connectives:
  - 但/但是/虽然…但: `but-91` (ARG1 first clause, ARG2 the 但 clause). If 但 opens the sentence with no first clause, write `but-91` with only `:ARG2`. Never use `and-contrast` or `contrast-91`.
  - 尽管 X, Y: `have-concession-91` (ARG1 Y, ARG2 X).
  - 因为/由于 X (所以) Y: `have-cause-91` (ARG1 Y the result, ARG2 X the cause), also when 所以 is present.
  - 因此/有见于 alone: `have-reason-91` (ARG1 result, ARG2 reason).
  - 于是/然后 (and then): `consecutive`.
  - 除了 X 外，亦 Y: `subtract-91` (ARG1 Y, ARG2 X).
  - 只有…才 / 必须…才能: `have-condition-91` or `:condition`.
  - Plain lists of clauses: `and`.
- Senses seen in the gold:
  - 追溯-02: ARG0 history, ARG1 origin.
  - 限于-02: ARG0 thing limited, ARG1 range, ARG2 predicate (继续限于卑诗省以内广播).
  - 限于-01: "X的广播范围限于Y" → `限于-01 :ARG0 (广播-01 :ARG0 X) :ARG1 Y`, with the noun 范围 dropped.
  - 形容-03: ARG0 describer, ARG1 entity described, ARG2 what it is described as.
  - Also: 降-01, 落下-01, 升级-02, 控制-01, 承认-01, 获-01, 不同-01, 发展-05 (ARG0 developer, ARG1 thing developed), 转型-01, 加入-02, 区分-01.
- Aspect:
  - Recurring activities are `habitual`. This includes a station broadcasting, 播放 under 开始, the 播-01 inside 启播, programs aired, and 担任主播 by turns.
  - 计划-01 is `endeavor`, and the planned events under it are `process`. 申请创办 X: 创办 is `process`.
  - One-time acts with a date are `performance`.
  - Ongoing actions over a period (持续, 进行) are `activity`.
  - States (needing, having, being located, 设 of a permanent feature) are `state`.
- Keep adverbs as concepts: 亦, 也, 又, 仍, 再度, 重新, 再次, 曾, 遂, 分别, 一直, 主要, 只, 都, 已 → `:mod`. Manner adverbs 轮流, 大肆, 集中 → `:manner`.
  - Time words 现时, 当时, 随后, 后来, 最后, 同时 go under `:temporal`.
  - 二度参加 → `:frequency 2`.
- Document-level temporal: every event needs a temporal parent. Do not use `past-reference`, `present-reference` or `:depends-on`.
  - Anchor each sentence's main event on DCT: `(document-creation-time :before e)` for a past event, `(document-creation-time :overlap e)` for a current or general state. Use `:overlap` for descriptive or generic statements too ("X is a kind of Y", "construction needs approval").
  - Chain the other events of the sentence to the main event with `:overlap`, `:before` or `:after`.
  - A dated event gets `(date :overlap e)`, plus `(document-creation-time :before date)`.
- Document-level modal:
  - Give every event `(author :full-affirmative e)`. This includes events in quotes and in 表示, 说, 计划, 申请 or 认为 clauses.
  - Negated events get `:full-negative`.
  - Events hedged with 可/可能/似乎 get `neutral-affirmative`.
  - 难以 Y gives Y `partial-negative`, and so does the result it was meant to secure (令…得以维持).
  - Name every event node, including those inside nominal modifiers.
- Coref:
  - Chain each repeated entity, earlier mention first: 该台 → the earlier 城市电视; 他/其 → the named person.
  - Mark a repeated event noun with `:same-event`: 申请 → the earlier 申请-01.
  - Use `:subset-of` (member first) for one item of an earlier group.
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
(s1a / and
    :op1 (s1k / 开考-01
        :ARG1 (s1e / 考试
            :name (s1n / name :op1 "DSE")
            :mod (s1h / city :name (s1n2 / name :op1 "香港"))
            :mod 中学
            :mod 文凭)
        :temporal (s1j / 今日
            :time (s1d / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper :name (s1n3 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / 考生
            :quant 1
            :unit 位
            :mod 维基人
            :ARG0-of (s1c / 参加-01
                :ARG1 s1e
                :frequency 2
                :aspect performance))
        :aspect performance)
    :op3 (s1b / but-91
        :ARG1 (s1z / 直言-01
            :ARG0 s1p
            :ARG1 (s1and / and
                :op1 (s1cx / 重考-01
                    :ARG0 s1p
                    :ARG1 s1e
                    :aspect performance)
                :op2 (s1hm / have-mod-91
                    :ARG1 (s1yl / 压力 :experiencer s1p)
                    :ARG2 (s1da / 大 :degree intensifier)
                    :aspect state))
            :aspect performance)
        :ARG2 (s1x / 坚定-01
            :ARG1 (s1g / 目标
                :mod (s1kr / 考入-01
                    :ARG0 s1p
                    :ARG1 (s1u / university :name (s1n4 / name :op1 "香港" :op2 "中文" :op3 "大学"))))
            :temporal (s1sz / 随着 :op1 (s1tm / 推移-01 :ARG0 (s1sj / 时间)))
            :mod 只
            :mod 愈发
            :aspect state)))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2p / individual-person :name (s2n / name :op1 "阿耀") :mod 化名)
    :ARG2 (s2w / newspaper :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2fh / 发挥-01
            :ARG0 (s2k / 科 :quant 1 :unit 科 :place (s2e / 考试 :name (s2en / name :op1 "DSE")))
            :mod 失常
            :temporal (s2q / 去年)
            :aspect performance)
        :op2 (s2ru / 入读-01
            :ARG0 s2p
            :ARG1 (s2zd / university
                :name (s2zn / name :op1 "中大")
                :ARG1-of (s2xw / 希望-01 :ARG0 s2p))
            :polarity -
            :aspect performance)
        :op3 (s2ry / 入读-01
            :ARG0 s2p
            :ARG1 (s2zy / 专业
                :quant 1
                :unit 个
                :place (s2cd / university :name (s2cn / name :op1 "城大"))
                :ARG1-of (s2gx / 感兴趣-01 :ARG0 s2p :polarity - :mod 并 :aspect state))
            :mod 只
            :aspect performance)
        :op4 (s2gd / 感到-01
            :ARG0 s2p
            :ARG1 (s2tk / 痛苦 :degree intensifier)
            :topic (s2ci / 此 :refer-number singular)
            :aspect state)
        :op5 (s2dj / 决定-01
            :ARG0 s2p
            :ARG1 (s2and2 / and
                :op1 (s2tui / 退学-01
                    :ARG0 s2p
                    :temporal (s2h / 后
                        :op1 (s2rx / 入学-01 :ARG0 s2p :aspect performance)
                        :duration (s2m / temporal-quantity :quant 1 :unit 月))
                    :aspect performance)
                :op2 (s2cx / 重考-01 :ARG0 s2p :ARG1 s2e :aspect performance))
            :temporal (s2zh / 最后)
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3a / consecutive
    :op1 (s3b / but-91
        :ARG1 (s3z / 直言-01
            :ARG0 (s3p / individual-person :name (s3n / name :op1 "阿耀"))
            :ARG1 (s3i / identity-91
                :ARG1 (s3zh / 这 :refer-number singular)
                :ARG2 (s3d / 决定 :mod 痛苦))
            :aspect performance)
        :ARG2 (s3r / 让-01
            :ARG0 (s3rd / 读-01
                :ARG0 s3p
                :ARG1 (s3zy / 专业 :ARG1-of (s3lk / 喜欢-01 :ARG0 s3p :polarity - :aspect state))
                :place (s3xx / 学校 :ARG1-of (s3lk2 / 喜欢-01 :ARG0 s3p :polarity - :aspect state))
                :aspect activity)
            :ARG1 s3p
            :ARG2 (s3t / 痛苦)
            :mod 更
            :aspect state))
    :op2 (s3j / 加入-01
        :ARG0 s3p
        :ARG1 (s3dw / 队伍
            :mod 考生
            :mod (s3dse / 考试 :name (s3dn / name :op1 "DSE")))
        :temporal (s3dt / date-entity :month 10)
        :mod 重新
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4t / 提到-01
        :ARG1 (s4r / 原因
            :ARG1-of (s4j / 坚持-01
                :ARG0 (s4p / individual-person :name (s4n / name :op1 "阿耀"))
                :aspect activity))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4p
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4pp / 人
                    :quant 许多
                    :mod (s4and / and
                        :op1 (s4tx / 同学 :place (s4cd / university :name (s4cn / name :op1 "城大")))
                        :op2 (s4fr / 朋友 :place (s4zd / university :name (s4zn / name :op1 "中大")))))
                :ARG1 (s4en / and :op1 (s4gl / 鼓励-01) :op2 (s4zc / 支持-01))
                :ARG2 s4p
                :mod 莫大
                :aspect performance)
            :ARG2 (s4gd / 感到-01
                :ARG0 (s4lx / 老师 :quant 一些 :mod (s4sd / 时代 :mod 中学))
                :ARG1 (s4cg / and :op1 错愕 :op2 不解)
                :temporal (s4tg / 听闻-01 :ARG0 s4lx :ARG1 (s4cs / 此事))
                :aspect state)))
    :op3 (s4b2 / 表示-01
        :ARG0 s4p
        :ARG1 (s4hc / have-condition-91
            :ARG1 (s4fn / 好玩-00 :ARG1 (s4gm / 游戏 :mod 人生))
            :ARG2 (s4yy / 有-01 :ARG0 s4gm :ARG1 (s4dq / 大起大落) :aspect state))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5r / 染疫-00
        :ARG1 (s5p / individual-person :name (s5n / name :op1 "阿耀"))
        :temporal (s5d / 年底 :year 2022)
        :aspect performance)
    :op2 (s5cd / 渡过-01
        :ARG0 s5p
        :ARG1 (s5x / festival :name (s5xn / name :op1 "圣诞"))
        :place (s5j / government-organization
            :name (s5jn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :aspect performance)
    :op3 (s5k / 坚持-01
        :ARG0 s5p
        :ARG1 (s5w / 温书-01 :ARG0 s5p :aspect activity)
        :mod 仍然
        :condition (s5h / have-91
            :ARG1 s5p
            :ARG2 (s5lh / product :name (s5ln / name :op1 "连花清瘟" :op2 "胶囊"))
            :mod 只
            :aspect state)
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5p
        :temporal (s5qf / 前 :op1 (s5yd / festival :name (s5yn / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-03
        :ARG0 (s6p / 他
            :refer-person 3rd
            :refer-number singular
            :mod (s6bj / 编者
                :mod (s6w / publication :name (s6wn / name :op1 "维基百科"))))
        :ARG1 (s6g / 工作 :place s6w)
        :polarity -
        :mod 也
        :mod 一点
        :temporal (s6tt / 同时)
        :purpose (s6m / 缓解-01 :ARG0 s6p :ARG1 (s6y / 压力))
        :aspect performance)
    :op2 (s6c / 完成-01
        :ARG0 s6p
        :ARG1 (s6mb / 计划-01
            :mod 目标
            :ARG1 (s6zt / 专题 :place (s6us / country :name (s6un / name :op1 "美国")))
            :aspect endeavor)
        :mod 成功
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7w / 完成-01
        :ARG0 (s7p / individual-person :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7f / and
            :op1 (s7fa / 分卷
                :mod 数学
                :mod (s7d / 考试 :name (s7dn / name :op1 "DSE"))
                :mod 所有
                :temporal (s7t1 / between
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7fb / 分卷
                :mod 化学
                :mod s7d
                :mod 所有
                :temporal (s7t2 / between
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 s7y2))
            :op3 (s7fc / 分卷
                :mod 英文
                :mod s7d
                :mod 所有
                :temporal (s7t3 / between
                    :op1 (s7y4 / date-entity :year 2012)
                    :op2 s7y2)))
        :temporal (s7dd / 到 :op1 (s7qz / 初 :op1 (s7m4 / date-entity :month 4)))
        :mod 已经
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7p
        :ARG1 (s7sx / 试题 :mod 模拟 :quant 大量)
        :mod 还
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8h / 表示-01
    :ARG0 (s8p / individual-person :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8rr / have-reason-91
        :ARG1 (s8ii / identity-91
            :ARG1 (s8ya / 压力)
            :ARG2 (s8hs / 坏事 :quant 1 :unit 件)
            :polarity -
            :temporal (s8yo / 有时)
            :aspect state)
        :ARG2 (s8tu / 推动-01
            :ARG0 s8ya
            :ARG1 (s8ren / 人 :quant 1 :unit 个)
            :ARG2 (s8and / and
                :op1 (s8fh / 发挥-01
                    :ARG0 s8ren
                    :ARG1 (s8li / 力 :mod 所有 :possessor s8ren))
                :op2 (s8bf / 爆发-01
                    :ARG0 s8ren
                    :ARG1 (s8xy / 小宇宙 :possessor s8ren)))
            :mod 只
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1j)
               (s1j :contained s1k)
               (document-creation-time :before s1v)
               (s1v :overlap s1k)
               (s1v :before s1c)
               (s1v :overlap s1z)
               (s1z :after s1cx)
               (s1z :overlap s1hm)
               (s1z :overlap s1x)
               (s1z :overlap s1kr)
               (s1x :overlap s1sz)
               (s1x :overlap s1tm)
               (document-creation-time :before s2b)
               (document-creation-time :before s2q)
               (s2fh :overlap s2q)
               (s2b :overlap s2ru)
               (s2fh :after s2ru)
               (s2ru :overlap s2xw)
               (s2ry :after s2ru)
               (s2gx :overlap s2ry)
               (s2gd :overlap s2ry)
               (s2dj :overlap s2tui)
               (s2tui :overlap s2cx)
               (s2tui :overlap s2h)
               (s2rx :after s2tui)
               (s2zh :overlap s2dj)
               (document-creation-time :before s3j)
               (s3dt :contained s3j)
               (document-creation-time :before s3dt)
               (s3z :after s3j)
               (s3z :overlap s3i)
               (s3r :overlap s3rd)
               (s3r :overlap s3lk)
               (s3r :overlap s3lk2)
               (document-creation-time :before s4b)
               (document-creation-time :before s4b2)
               (s4b :overlap s4t)
               (s4t :overlap s4j)
               (s4b :overlap s4g)
               (s4g :overlap s4gl)
               (s4g :overlap s4zc)
               (s4b :overlap s4gd)
               (s4gd :overlap s4tg)
               (s4b2 :overlap s4fn)
               (s4b2 :overlap s4yy)
               (document-creation-time :before s5r)
               (document-creation-time :before s5d)
               (s5d :contained s5r)
               (s5r :overlap s5cd)
               (s5cd :overlap s5k)
               (s5k :overlap s5w)
               (s5k :overlap s5h)
               (s5k :overlap s5kf)
               (s5kf :after s5qf)
               (document-creation-time :before s6c)
               (s6c :overlap s6mb)
               (s6l :overlap s6tt)
               (s6l :overlap s6m)
               (document-creation-time :before s7m4)
               (document-creation-time :before s7w)
               (s7w :overlap s7dd)
               (s7w :overlap s7zz)
               (s7w :overlap s7t1)
               (s7w :overlap s7t2)
               (s7w :overlap s7t3)
               (document-creation-time :before s8h)
               (s8h :overlap s8tu)
               (s8tu :overlap s8fh)
               (s8tu :overlap s8bf)
               (s8h :overlap s8ii)
               (s8ii :overlap s8yo))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c)
            (author :full-affirmative s1z)
            (author :full-affirmative s1cx)
            (author :full-affirmative s1hm)
            (author :full-affirmative s1x)
            (author :full-affirmative s1kr)
            (author :full-affirmative s1tm)
            (author :full-affirmative s2b)
            (author :full-affirmative s2fh)
            (author :full-negative s2ru)
            (author :full-affirmative s2xw)
            (author :full-affirmative s2ry)
            (author :full-negative s2gx)
            (author :full-affirmative s2gd)
            (author :full-affirmative s2dj)
            (author :full-affirmative s2tui)
            (author :full-affirmative s2cx)
            (author :full-affirmative s2rx)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3r)
            (author :full-affirmative s3rd)
            (author :full-affirmative s3j)
            (author :full-negative s3lk)
            (author :full-negative s3lk2)
            (author :full-affirmative s4t)
            (author :full-affirmative s4j)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4gl)
            (author :full-affirmative s4zc)
            (author :full-affirmative s4gd)
            (author :full-affirmative s4tg)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4fn)
            (author :full-affirmative s4yy)
            (author :full-affirmative s5r)
            (author :full-affirmative s5cd)
            (author :full-affirmative s5k)
            (author :full-affirmative s5w)
            (author :full-affirmative s5h)
            (author :full-affirmative s5kf)
            (author :full-affirmative s6c)
            (author :full-affirmative s6mb)
            (author :full-affirmative s6m)
            (author :full-negative s6l)
            (author :full-affirmative s7w)
            (author :full-affirmative s7zz)
            (author :full-affirmative s8h)
            (author :full-affirmative s8tu)
            (author :full-affirmative s8fh)
            (author :full-affirmative s8bf)
            (author :full-negative s8ii))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1u :same-entity s2zd)
            (s2zd :same-entity s4zd)
            (s2cd :same-entity s4cd)
            (s1e :same-entity s2e)
            (s2e :same-entity s7d)
            (s1cx :same-event s2cx))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1o / 开考-01
        :ARG1 (s1e / 考试
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试"))
        :temporal (s1j / 今日
            :op1 (s1d / date-entity :month 4 :day 21))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1k / 考生 :quant 1 :unit 位
            :mod (s1wk / 维基人)
            :ARG0-of (s1c / 参加-01
                :ARG1 s1e
                :frequency 2
                :aspect performance))
        :aspect performance)
    :op3 (s1b / but-91
        :ARG1 (s1zs / 直言-00
            :ARG0 s1k
            :ARG1 (s1m / have-mod-91
                :ARG1 (s1p / 压力
                    :experiencer s1k
                    :cause (s1ch / 重考-01
                        :ARG0 s1k
                        :ARG1 s1e
                        :aspect performance))
                :ARG2 (s1big / 大 :degree intensifier)
                :aspect state)
            :aspect performance)
        :ARG2 (s1ks / 坚定-01
            :ARG1 (s1g / 目标
                :possessor s1k
                :topic (s1ru / 考入-01
                    :ARG0 s1k
                    :ARG1 (s1u / university
                        :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                    :aspect performance))
            :mod (s1zhi / 只)
            :mod (s1yf / 愈发)
            :temporal (s1sz / 随着
                :op1 (s1tui / 推移-01
                    :ARG0 (s1ti / 时间)
                    :aspect process))
            :aspect state)))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2p / person :name (s2n / name :op1 "阿耀"))
    :ARG2 (s2w / newspaper :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2f / 发挥-01
            :ARG0 s2p
            :ARG1 (s2k / 科 :quant 1 :unit 科)
            :manner (s2ms / 失常-00 :aspect state)
            :place (s2e / 考试 :name (s2en / name :op1 "DSE"))
            :temporal (s2ny / 去年)
            :aspect performance)
        :op2 (s2r1 / 入读-01
            :ARG0 s2p
            :ARG1 (s2zd / university
                :name (s2zdn / name :op1 "中大")
                :ARG1-of (s2xw / 希望-01 :ARG0 s2p :aspect state))
            :polarity -
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2p
            :ARG1 (s2cd / university :name (s2cdn / name :op1 "城大"))
            :theme (s2pro / 专业 :quant 1 :unit 个
                :ARG1-of (s2gx / 感兴趣-01 :ARG0 s2p :polarity - :mod (s2bing / 并) :aspect state))
            :mod (s2zh / 只)
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2p
            :ARG1 (s2tk / 痛苦 :degree intensifier)
            :topic (s2ci / 此 :refer-number singular)
            :aspect state)
        :op5 (s2j / 决心-01
            :ARG0 s2p
            :ARG1 (s2cons / consecutive
                :op1 (s2tx / 退学-01 :ARG0 s2p :aspect performance)
                :op2 (s2cx / 重考-01 :ARG0 s2p :ARG1 s2e :aspect performance))
            :temporal (s2zuihou / 最后)
            :temporal (s2hou / 后
                :op1 (s2rx / 入学-01 :ARG0 s2p :aspect performance)
                :duration (s2y1 / temporal-quantity :quant 1 :unit 月))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3zy / 直言-00
        :ARG0 (s3p / person :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3z / 这 :refer-number singular)
                :ARG2 (s3d / 决定 :quant 1 :unit 个 :mod 痛苦)
                :aspect state)
            :ARG2 (s3m / have-mod-91
                :ARG1 (s3rd / 读-01
                    :ARG0 s3p
                    :ARG1 (s3zy2 / 专业 :ARG1-of (s3xz / 喜欢-01 :ARG0 s3p :polarity - :aspect state))
                    :place (s3xl / 学校 :ARG1-of (s3xl2 / 喜欢-01 :ARG0 s3p :polarity - :aspect state))
                    :aspect activity)
                :ARG2 (s3pain / 痛苦 :mod 更 :experiencer s3p)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3p
        :ARG1 (s3dui / 队伍 :mod (s3kao / 考生 :mod (s3e2 / 考试 :name (s3en / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3d2 / date-entity :month 10)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4and / and
    :op1 (s4t / 提到-01
        :ARG0 (s4p / person :name (s4n / name :op1 "阿耀"))
        :ARG1 (s4r / 原因
            :topic (s4j / 坚持-01 :ARG0 s4p :aspect activity))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4p
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4many / or
                    :op1 (s4xt / 同学 :place (s4cd / university :name (s4cdn / name :op1 "城大")))
                    :op2 (s4pf / 朋友 :place (s4zd / university :name (s4zdn / name :op1 "中大"))))
                :ARG1 (s4and2 / and
                    :op1 (s4en / 鼓励-01 :ARG0 s4many :ARG1 s4p :aspect activity)
                    :op2 (s4zc / 支持-01 :ARG0 s4many :ARG1 s4p :aspect activity))
                :ARG2 s4p
                :mod (s4mo / 莫大)
                :aspect performance)
            :ARG2 (s4gan / 感到-01
                :ARG0 (s4tea / 老师 :quant 一些 :mod (s4sch / 时代 :mod (s4mid / 中学)))
                :ARG1 (s4and3 / and
                    :op1 (s4cuo / 错愕-01 :ARG0 s4tea :aspect state)
                    :op2 (s4bj / 不解-01 :ARG0 s4tea :aspect state))
                :temporal (s4shi / 时
                    :op1 (s4tl / 听闻-01
                        :ARG0 s4tea
                        :ARG1 (s4ci / 事 :mod (s4ci2 / 此 :refer-number singular))
                        :aspect performance))
                :aspect performance))
        :aspect performance)
    :op3 (s4b2 / 表示-01
        :ARG0 s4p
        :topic (s4cis / 此 :refer-number singular)
        :ARG1 (s4hc / have-condition-91
            :ARG1 (s4fun / 好玩-01
                :ARG1 (s4game / 游戏 :mod 人生 :mod (s4zhe / 这))
                :aspect state)
            :ARG2 (s4hv / have-91
                :ARG1 s4game
                :ARG2 (s4ud / 大起大落)
                :aspect state))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5ry / 染疫-00
        :ARG1 (s5p / person :name (s5n / name :op1 "阿耀"))
        :temporal (s5ny / 年底 :year 2022)
        :condition (s5xia / 下
            :op1 (s5yq / 疫情
                :mod (s5cov / disease :name (s5cn / name :op1 "COVID-19"))
                :mod 反复))
        :aspect performance)
    :op2 (s5ct / 渡过-01
        :ARG0 s5p
        :ARG1 (s5xs / festival :name (s5xsn / name :op1 "圣诞"))
        :place (s5qy / government-organization :name (s5qyn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5jc / 坚持-01
        :ARG0 s5p
        :ARG1 (s5ws / 温书-01 :ARG0 s5p :aspect activity)
        :mod (s5rr / 仍然)
        :condition (s5xia2 / 下
            :op1 (s5qk / 情况
                :ARG1-of (s5hv / have-91
                    :ARG1 s5p
                    :ARG2 (s5lh / product :name (s5lhn / name :op1 "连花清瘟" :op2 "胶囊"))
                    :mod (s5zi / 只)
                    :aspect state)))
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5p
        :mod (s5bing / 并)
        :temporal (s5qian / 前
            :op1 (s5yd / festival :name (s5ydn / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6lx / 落下-03
        :ARG0 (s6p / 他 :refer-person 3rd :refer-number singular
            :ARG1-of (s6hr / have-role-91
                :ARG2 (s6ed / 编者 :mod (s6wk / publication :name (s6wkn / name :op1 "维基百科")))
                :aspect state))
        :ARG1 (s6gz / 工作 :place s6wk)
        :polarity -
        :mod (s6yd / 一点)
        :mod (s6ye / 也)
        :purpose (s6hj / 缓解-01
            :ARG0 s6p
            :ARG1 (s6pr / 压力)
            :aspect process)
        :temporal (s6tong / 同时)
        :aspect state)
    :op2 (s6wc / 完成-01
        :ARG0 s6p
        :ARG1 (s6plan / 计划
            :mod 目标
            :topic (s6zt / 专题
                :place (s6us / country :name (s6usn / name :op1 "美国"))))
        :mod (s6suc / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7wc / 完成-01
        :ARG0 (s7p / person :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7and / and
            :op1 (s7f1 / 分卷 :quant 所有 :mod 数学
                :mod (s7d1 / 考试 :name (s7dn1 / name :op1 "DSE"))
                :temporal (s7r1 / date-interval :op1 (date-entity :year 1980) :op2 (date-entity :year 2022)))
            :op2 (s7f2 / 分卷 :quant 所有 :mod 化学
                :mod (s7d2 / 考试 :name (s7dn2 / name :op1 "DSE"))
                :temporal (s7r2 / date-interval :op1 (date-entity :year 1984) :op2 (date-entity :year 2022)))
            :op3 (s7f3 / 分卷 :quant 所有 :mod 英文
                :mod (s7d3 / 考试 :name (s7dn3 / name :op1 "DSE"))
                :temporal (s7r3 / date-interval :op1 (date-entity :year 2012) :op2 (date-entity :year 2022))))
        :mod (s7yj / 已经)
        :temporal (s7dao / 到
            :op1 (s7ch / 初 :op1 (s7m / date-entity :month 4)))
        :aspect performance)
    :op2 (s7zu / 做-01
        :ARG0 s7p
        :ARG1 (s7sj / 试题 :quant 大量 :mod 模拟)
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / person :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8id / identity-91
            :ARG1 (s8pr / 压力)
            :ARG2 (s8bad / 事 :quant 1 :unit 件 :mod 坏)
            :polarity -
            :temporal (s8yt / 有时)
            :mod (s8bing / 并)
            :aspect state)
        :ARG2 (s8hc / have-condition-91
            :ARG1 (s8tn / 推动-01
                :ARG0 s8pr
                :ARG1 (s8person / 人 :quant 1 :unit 个)
                :ARG2 (s8and / and
                    :op1 (s8fh / 发挥-01
                        :ARG0 s8person
                        :ARG1 (s8li / 力 :possessor s8person :quant 所有)
                        :aspect performance)
                    :op2 (s8bf / 爆发-01
                        :ARG0 s8person
                        :ARG1 (s8xy / 小宇宙 :possessor s8person)
                        :aspect performance))
                :aspect performance)
            :ARG2 s8pr))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1j)
               (s1j :contained s1o)
               (s1j :contained s1v)
               (document-creation-time :before s1v)
               (document-creation-time :before s1c)
               (s1zs :after s1v)
               (s1zs :overlap s1m)
               (s1ch :after s1zs)
               (document-creation-time :before s1ru)
               (document-creation-time :overlap s1ks)
               (document-creation-time :overlap s1tui)
               (document-creation-time :overlap s1sz)
               (document-creation-time :before s2b)
               (document-creation-time :before s2ny)
               (s2ny :contained s2f)
               (s2f :overlap s2ms)
               (s2r1 :after s2f)
               (s2r2 :after s2f)
               (s2r1 :overlap s2xw)
               (document-creation-time :overlap s2gx)
               (s2g :after s2r2)
               (document-creation-time :before s2rx)
               (s2j :after s2rx)
               (s2tx :after s2j)
               (s2cx :after s2tx)
               (document-creation-time :before s2zuihou)
               (document-creation-time :before s2hou)
               (document-creation-time :before s3zy)
               (s3j :after s3zy)
               (document-creation-time :before s3d2)
               (s3d2 :contained s3j)
               (document-creation-time :overlap s3id)
               (document-creation-time :overlap s3m)
               (document-creation-time :overlap s3rd)
               (s3rd :overlap s3xz)
               (s3rd :overlap s3xl2)
               (document-creation-time :before s4t)
               (document-creation-time :before s4b)
               (document-creation-time :before s4j)
               (document-creation-time :before s4g)
               (document-creation-time :before s4en)
               (document-creation-time :before s4zc)
               (document-creation-time :before s4tl)
               (s4gan :overlap s4tl)
               (document-creation-time :before s4cuo)
               (document-creation-time :before s4bj)
               (document-creation-time :overlap s4b2)
               (present-reference :overlap s4fun)
               (present-reference :overlap s4hv)
               (document-creation-time :before s5ny)
               (s5ny :contained s5ry)
               (s5jc :overlap s5ry)
               (s5ct :after s5ry)
               (s5ct :overlap s5jc)
               (s5ws :overlap s5jc)
               (s5jc :overlap s5hv)
               (s5kf :after s5ry)
               (s5yd :after s5kf)
               (document-creation-time :before s6wc)
               (s6wc :overlap s6tong)
               (s6lx :overlap s6wc)
               (document-creation-time :overlap s6hr)
               (s6hj :overlap s6lx)
               (document-creation-time :before s7dao)
               (s7dao :contained s7wc)
               (s7zu :overlap s7wc)
               (document-creation-time :before s7r1)
               (document-creation-time :before s7r2)
               (document-creation-time :before s7r3)
               (document-creation-time :before s8b)
               (present-reference :overlap s8id)
               (present-reference :overlap s8yt)
               (present-reference :overlap s8tn)
               (s8tn :overlap s8fh)
               (s8tn :overlap s8bf))
    :modal ((root :modal author)
            (author :full-affirmative s1o)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c)
            (author :full-affirmative s1zs)
            (author :full-affirmative s1m)
            (author :full-affirmative s1ch)
            (author :full-affirmative s1ru)
            (author :full-affirmative s1ks)
            (author :full-affirmative s1tui)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-affirmative s2ms)
            (author :full-negative s2r1)
            (author :full-affirmative s2r2)
            (author :full-affirmative s2xw)
            (author :full-negative s2gx)
            (author :full-affirmative s2g)
            (author :full-affirmative s2j)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cx)
            (author :full-affirmative s2rx)
            (author :full-affirmative s3zy)
            (author :full-affirmative s3id)
            (author :full-affirmative s3m)
            (author :full-affirmative s3rd)
            (author :full-negative s3xz)
            (author :full-negative s3xl2)
            (author :full-affirmative s3j)
            (author :full-affirmative s4t)
            (author :full-affirmative s4b)
            (author :full-affirmative s4j)
            (author :full-affirmative s4g)
            (author :full-affirmative s4en)
            (author :full-affirmative s4zc)
            (author :full-affirmative s4gan)
            (author :full-affirmative s4tl)
            (author :full-affirmative s4cuo)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4fun)
            (author :full-affirmative s4hv)
            (author :full-affirmative s5ry)
            (author :full-affirmative s5ct)
            (author :full-affirmative s5jc)
            (author :full-affirmative s5ws)
            (author :full-affirmative s5hv)
            (author :full-affirmative s5kf)
            (author :full-negative s6lx)
            (author :full-affirmative s6hr)
            (author :full-affirmative s6hj)
            (author :full-affirmative s6wc)
            (author :full-affirmative s7wc)
            (author :full-affirmative s7zu)
            (author :full-affirmative s8b)
            (author :full-negative s8id)
            (author :full-affirmative s8tn)
            (author :full-affirmative s8fh)
            (author :full-affirmative s8bf))
    :coref ((s1k :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1u :same-entity s2zd)
            (s2zd :same-entity s4zd)
            (s2cd :same-entity s4cd)
            (s1ch :same-event s2cx)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人; 人 :mod 维基人; 维基人; 人 :quant 一; 一 ... (26 more)
  you have, the gold does not: and; and :op1 开考-01; 考试 :mod city; city; city :name name; 考试 :mod 中学; 考试 :mod 文凭; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 1; 考生 :unit 位; 考生 :mod 维基人; 参加-01 :ARG0 考生 ... (23 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91 ... (37 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 科; 科 :unit 科; 科 :place 考试; 考试; 考试 :name name; 发挥-01 :mod 失常; 发挥-01 :temporal 去年; 入读-01 :ARG0 individual-person; 入读-01 :ARG1 university; 希望-01 :ARG1 university ... (36 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: 直言-01 :ARG0 person; person; person :name name; 决定 :quant 一; 一; 决定 :unit 个; 个; 痛苦-01 :cause 决定; 痛苦-01; but-91 :ARG2 痛苦-01; 痛苦-01; 痛苦-01 :ARG0 他; 他; 他 :refer-person 3rd ... (21 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 决定 :mod 痛苦; but-91 :ARG2 让-01; 让-01; 让-01 :ARG0 读-01; 读-01 :ARG0 individual-person; 喜欢-01 :ARG0 individual-person; 喜欢-01 :ARG0 individual-person; 读-01 :aspect activity; 让-01 :ARG1 individual-person; 让-01 :ARG2 痛苦; 痛苦 ... (12 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; 莫大; and :op2 支持; 支持; 给-01 :ARG2 他; 他 ... (37 more)
  you have, the gold does not: and :op1 提到-01; 坚持-01 :ARG1 原因; 坚持-01; 坚持-01 :ARG0 individual-person; individual-person; individual-person :name name; 坚持-01 :aspect activity; and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多 ... (32 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情; 疫情 :mod covid-19; covid-19 ... (18 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 individual-person; 染疫-00 :temporal 年底; 年底 :year 2022; and :op2 渡过-01; 渡过-01 :ARG0 individual-person; and :op3 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :ARG1 温书-01; 温书-01; 温书-01 :ARG0 individual-person; 温书-01 :aspect activity; 坚持-01 :condition have-91; have-91 :ARG1 individual-person ... (4 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点; 落下-01 :aspect performance; 完成-01 :ARG1 计划; 计划 ... (9 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 他; 他 :mod 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基百科"; 落下-03 :ARG1 工作; 工作 :place publication; 落下-03 :polarity -; 落下-03 :mod 也; 落下-03 :mod 一点; 落下-03 :temporal 同时 ... (11 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年 ... (30 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod 考试; 考试; 考试 :name name; name; name :op1 "DSE"; 分卷 :mod 所有; 分卷 :temporal between; between; between :op1 date-entity; date-entity ... (31 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一; 一; 个 ... (15 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; 坏事 :quant 1; identity-91 :polarity -; have-reason-91 :ARG2 推动-01; 人 :quant 1; 发挥-01 :ARG0 人; 力 :possessor 人; 爆发-01 :ARG0 人; 爆发-01 :ARG1 小宇宙 ... (3 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 痛苦-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)); (提到-01(s4) :depends-on 表示-01(s4)) ... (24 more)
  you have, the gold does not: (document-creation-time :before 今日(s1)); (今日(s1) :contained 开考-01(s1)); (document-creation-time :before 访问-01(s1)); (访问-01(s1) :overlap 开考-01(s1)); (访问-01(s1) :before 参加-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (直言-01(s1) :after 重考-01(s1)); (直言-01(s1) :overlap have-mod-91(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (直言-01(s1) :overlap 考入-01(s1)); (坚定-01(s1) :overlap 随着(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (author :full-affirmative have-mod-91(s1)); (document-creation-time :before 去年(s2)); (发挥-01(s2) :overlap 去年(s2)); (表示-01(s2) :overlap 入读-01(s2)); (发挥-01(s2) :after 入读-01(s2)); (入读-01(s2) :overlap 希望-01(s2)); (入读-01(s2) :after 入读-01(s2)); (感兴趣-01(s2) :overlap 入读-01(s2)); (感到-01(s2) :overlap 入读-01(s2)); (决定-01(s2) :overlap 退学-01(s2)); (退学-01(s2) :overlap 重考-01(s2)); (退学-01(s2) :overlap 后(s2)); (入学-01(s2) :after 退学-01(s2)); (最后(s2) :overlap 决定-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 希望-01(s2)) ... (81 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; name :op5 "（DSE）"; 今日 :time date-entity; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人; 人 :mod 维基人; 人 :quant 一; 一; 人 :unit 位; 位; and-91 :op3 直言-01 ... (25 more)
  you have, the gold does not: and; and :op1 开考-01; 今日 :op1 date-entity; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 1; 考生 :unit 位; 考生 :mod 维基人; 参加-01 :ARG0 考生; and :op3 but-91; but-91 :ARG1 直言-00; 直言-00; 直言-00 :ARG0 考生 ... (22 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: person :mod 化名; 化名; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG2 university; 入读-01 :mod 无法; 无法 ... (31 more)
  you have, the gold does not: 发挥-01 :ARG1 科; 科 :unit 科; 发挥-01 :manner 失常-00; 失常-00; 失常-00 :aspect state; 发挥-01 :place 考试; 考试; 考试 :name name; 发挥-01 :temporal 去年; 入读-01 :ARG1 university; 希望-01 :ARG1 university; 希望-01; 希望-01 :ARG0 person; 希望-01 :aspect state ... (36 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01; 直言-01 :ARG0 person; 直言-01 :ARG1 identity-91; 决定 :quant 一; 一; 个; 痛苦-01 :cause 决定; 痛苦-01; 直言-01 :aspect performance; but-91 :ARG2 痛苦-01; 痛苦-01; 痛苦-01 :ARG0 他 ... (22 more)
  you have, the gold does not: consecutive :op1 直言-00; 直言-00; 直言-00 :ARG0 person; 直言-00 :ARG1 but-91; but-91 :ARG1 identity-91; 决定 :quant 1; 决定 :mod 痛苦; identity-91 :aspect state; but-91 :ARG2 have-mod-91; have-mod-91; have-mod-91 :ARG1 读-01; 读-01 :ARG0 person; 喜欢-01 :ARG0 person; 喜欢-01 :ARG0 person ... (18 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持; 支持; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd ... (28 more)
  you have, the gold does not: and :op1 提到-01; 提到-01 :ARG0 person; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 person; 坚持-01 :aspect activity; and :op2 表示-01; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 or; or; or :op1 同学; or :op2 朋友; and :op1 鼓励-01 ... (49 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19 ... (16 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 person; person; person :name name; 染疫-00 :temporal 年底; 年底 :year 2022; 染疫-00 :condition 下; 下; 下 :op1 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 疫情 :mod 反复 ... (22 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance; 目标; 专题 :mod country; 完成-01 :manner 成功 ... (3 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 他; have-role-91 :ARG1 他; have-role-91; have-role-91 :ARG2 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基百科"; have-role-91 :aspect state; 落下-03 :ARG1 工作; 工作 :place publication; 落下-03 :polarity - ... (11 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 所有; 分卷 :mod DSE ... (25 more)
  you have, the gold does not: and :op1 完成-01; 分卷 :quant 所有; 分卷 :mod 考试; 考试; 考试 :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 None; None; None :year 1980; date-interval :op2 None; None :year 2022; None :year 1984 ... (35 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; 压力; 人 :quant 一; 一; 个; 力 :mod 所有; 所有 ... (10 more)
  you have, the gold does not: 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; identity-91 :polarity -; identity-91 :mod 并; 并; have-cause-91 :ARG2 have-condition-91; 人 :quant 1; 发挥-01 :ARG0 人 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 直言-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 直言-01(s3)); (author :full-affirmative 痛苦-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)) ... (26 more)
  you have, the gold does not: (document-creation-time :before 今日(s1)); (今日(s1) :contained 开考-01(s1)); (今日(s1) :contained 访问-01(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 参加-01(s1)); (直言-00(s1) :after 访问-01(s1)); (直言-00(s1) :overlap have-mod-91(s1)); (重考-01(s1) :after 直言-00(s1)); (document-creation-time :before 考入-01(s1)); (document-creation-time :overlap 推移-01(s1)); (document-creation-time :overlap 随着(s1)); (author :full-affirmative 直言-00(s1)); (author :full-affirmative have-mod-91(s1)); (document-creation-time :before 去年(s2)); (去年(s2) :contained 发挥-01(s2)); (发挥-01(s2) :overlap 失常-00(s2)); (入读-01(s2) :after 发挥-01(s2)); (入读-01(s2) :after 发挥-01(s2)); (入读-01(s2) :overlap 希望-01(s2)); (document-creation-time :overlap 感兴趣-01(s2)); (感到-01(s2) :after 入读-01(s2)); (document-creation-time :before 入学-01(s2)); (决心-01(s2) :after 入学-01(s2)); (退学-01(s2) :after 决心-01(s2)); (重考-01(s2) :after 退学-01(s2)); (document-creation-time :before 最后(s2)); (document-creation-time :before 后(s2)); (author :full-affirmative 发挥-01(s2)) ... (88 more)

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
(s1x / and
    :snt1 (s1a / and
        :op1 (s1r / 重创-01
            :ARG0 (s1yb / 暴雨)
            :ARG1 (s1h / and
                :op1 (s1hk / city
                    :name (s1n / name :op1 "香港"))
                :op2 (s1sz / city
                    :name (s1n2 / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1c / 出现-01
            :ARG0 (s1d / 地 :mod 多)
            :ARG1 (s1w / and
                :op1 (s1sj / 水浸)
                :op2 (s1pt / 倾泻-01
                    :ARG1 (s1ms / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1q / and
        :op1 (s1qi / 启动-01
            :ARG0 s1hk
            :ARG1 (s1qs / 情况 :mod 极端)
            :duration (s1t / temporal-quantity :quant 16 :unit 小时)
            :aspect performance)
        :op2 (s1xx / 形容-03
            :ARG0 (s1j / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1o / 遇-01
                :ARG1 s1y
                :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit 年))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 影响-01
        :ARG0 (s2c / 云带 :mod 残留 :source (s2s / natural-disaster :mod 风暴 :name (s2sn / name :op1 "海葵")))
        :ARG1 (s2r / 降-01
            :ARG1 (s2rn / 暴雨)
            :place (s2qu / 区 :mod 各 :part-of (s2hk / city :name (s2hkn / name :op1 "香港")))
            :temporal (s2q / 起 :op1 (s2d / date-entity :day 7))
            :mod 普遍
            :aspect performance)
        :aspect performance)
    :op2 (s2y / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2tp / and
            :op1 (s2lo / 大堂 :part-of (s2st / station
                :name (s2stn / name :op1 "黄大仙")
                :mod (s2mtr / company :name (s2mtn / name :op1 "港铁"))))
            :op2 (s2pl / 月台 :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3is / identity-91
        :ARG1 (s3c / 中心 :mod 黄大仙 :mod 邻近)
        :ARG2 (s3z / 重灾区 :mod 另 :quant 1 :unit 个))
    :op2 (s3sk / 淹没-01
        :ARG1 (s3rt / 餐厅 :place (s3bt / 底层 :mod 地下))
        :temporal (s3d8 / date-entity :day 8)
        :aspect performance)
    :op3 (s3ps / 浸泡-01
        :ARG0 (s3f / 洪水)
        :ARG1 (s3e / 电梯 :mod 扶手)
        :aspect activity)
    :op4 (s3pf / 漂浮-01
        :ARG0 (s3wp / 杂物 :example (s3tc / 桌椅))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4sp / 暂停-01
        :ARG1 (s4svc / 服务
            :quant 所有
            :mod 几乎
            :mod (s4ad / and :op1 (s4bus / 巴士) :op2 (s4tr / 电车))
            :place (s4hk / city :name (s4hkn / name :op1 "香港")))
        :mod 都
        :duration (s4dur / temporal-quantity :quant 数 :unit 小时)
        :aspect performance)
    :op2 (s4hf / 恢复-01
        :ARG0 s4svc
        :temporal (s4zl / 直至 :op1 (s4aft / date-entity :dayperiod 下午))
        :aspect performance)
    :op3 (s4xn / 需要-01
        :ARG1 (s4cl / 关闭-01
            :ARG1 (s4zd / 站点 :quant 多 :unit 个
                :possessor (s4mtr / company :name (s4mtrn / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5fa / 发出-01
        :ARG0 (s5tyw / organization
            :name (s5tn / name :op1 "天文台")
            :mod 气象机构)
        :ARG1 (s5ag / and
            :op1 (s5y / 信号 :mod 黄色 :mod 警告 :mod 暴雨)
            :op2 (s5r / 信号 :mod 红色 :mod 警告 :mod 暴雨)
            :op3 (s5bk / 信号 :mod 最高 :mod 黑色 :mod 警告 :mod 暴雨))
        :temporal (s5tl / 内 :op1 (temporal-quantity :quant 2 :unit 小时))
        :mod 相继
        :aspect performance)
    :op2 (s5wx / 维持-01
        :ARG1 (s5hy / natural-disaster :name (s5hyn / name :op1 "黑雨"))
        :duration (more-than :op1 (temporal-quantity :quant 16 :unit 小时))
        :mod 一共
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x / and
    :snt1 (s6a / and
        :op1 (s6qi / 启动-01
            :ARG0 (s6gv / 政府)
            :ARG1 (s6qs / 情况 :mod 极端)
            :mod 又
            :mod 首次
            :aspect performance)
        :op2 (s6tk / 停课-01
            :ARG1 (s6xx / 学校 :place (s6gk / 港 :mod 全))
            :aspect performance)
        :op3 (s6sh / 上班-01
            :polarity -
            :ARG0 (s6sj / 上班族 :quant 大部分)
            :aspect state))
    :snt2 (s6b / 指-02
        :ARG0 (s6mh / government-organization :mod 公立 :name (s6mn / name :op1 "医管局"))
        :ARG1 (s6and / and
            :op1 (s6sh2 / 受伤-01
                :ARG0 (s6ppl / 人 :quant 110)
                :place (s6rain / 暴雨)
                :temporal (s6fri / date-entity :weekday 星期五 :dayperiod 下午)
                :aspect performance)
            :op2 (s6sy / 送院-01
                :ARG1 s6ppl
                :aspect performance)
            :op3 (s6q / have-mod-91
                :ARG1 (s6qs2 / 情况 :possessor (s6p4 / 人 :quant 4))
                :ARG2 严重
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / and
    :op1 (s7a / 录得-01
        :ARG0 (s7t / organization :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7rain / 雨量 :quant 158.1 :unit 毫米 :mod 每小时)
        :temporal (s7tm / 至
            :op1 (s7z / date-entity :weekday 星期四 :dayperiod 晚 :time 23h00m)
            :op2 (s7mid / date-entity :time 00h00m))
        :aspect performance)
    :op2 (s7c / 创下-01
        :ARG0 s7rain
        :ARG1 (s7mx / 最高
            :temporal (s7lai / 以来 :op1 (s7yr / date-entity :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 影响-01
        :ARG0 (s8rain / 暴雨)
        :ARG1 (s8sz / city :name (s8szn / name :op1 "深圳"))
        :mod 同样
        :aspect performance)
    :op2 (s8hp / have-place-91
        :ARG1 (s8st / station :mod s8sz)
        :ARG2 (s8lh / city-district :name (s8lhn / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8ps / 遭遇-01
        :ARG0 (s8ent / 出入口 :part-of s8st)
        :ARG1 (s8sj / 水浸)
        :mod 同样
        :aspect performance)
    :op4 (s8kn / 困-01
        :ARG1 (s8pp / 人 :quant 100 :mod 约)
        :ARG2 s8st
        :aspect performance)
    :op5 (s8tr / 停驶-01
        :ARG1 (s8train / 列车
            :ARG0-of (s8kx / 开往-01
                :ARG1 s8sz
                :ARG2 (s8dd / 地 :quant 多)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9lu / 录得-01
        :ARG1 (s9rr / 降雨量 :quant 465.5 :unit 毫米
            :duration (s9dur / temporal-quantity :quant 12 :unit 小时))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9cx / 创下-01
        :ARG0 s9rr
        :ARG1 (s9nh / 新高
            :temporal (s9lai / 以来 :op1 (s9jl / 纪录)))
        :place (s9ld / 当地)
        :mod 同样
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10sz / city :name (s10n / name :op1 "深圳"))
    :ARG1 (s10and / and
        :op1 (s10st / 开始-01
            :ARG1 (s10pd / 排洪-01
                :ARG0 s10sz
                :aspect performance)
            :temporal (s10tm / date-entity :time 00h15m)
            :aspect performance)
        :op2 (s10jj / 加大-01
            :ARG0 s10sz
            :ARG1 (s10ll / 流量 :mod 排洪)
            :temporal (s10h / 后 :op1 (temporal-quantity :quant 3 :unit 小时))
            :aspect performance))
    :temporal (s10w / date-entity :weekday 星期五 :time 00h00m)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11x / and
    :op1 (s11yg / 预告-01
        :ARG0 (s11gw / government-organization :name (s11gwn / name :op1 "港府"))
        :ARG1 (s11pf / 排洪-01
            :temporal (s11zt / date-entity :time 00h00m)
            :aspect performance)
        :temporal (s11dd / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11off / 官员)
        :ARG1 (s11ea / 提早-01
            :ARG1 (s11rc / 接获-01
                :ARG0 s11off
                :ARG1 (s11tg / 通知 :source (s11sz / city :name (s11szn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11mn / temporal-quantity :quant 45 :unit 分钟)
            :aspect performance)
        :aspect performance)
    :op3 (s11lx / 联络-01
        :ARG0 s11gw
        :ARG1 (s11dep / 部门 :quant 各)
        :ARG2 (s11zb / 准备-01
            :ARG0 s11dep
            :aspect performance)
        :aspect performance)
    :op4 (s11bh / 表示-01
        :ARG0 s11gw
        :ARG1 (s11gx / 关系-01
            :polarity -
            :ARG0 s11pf
            :ARG1 (s11sj2 / 水浸 :mod 多区)
            :mod 直接
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12f / 形容-03
        :ARG0 (s12gw / government-organization :name (s12gwn / name :op1 "港府"))
        :ARG1 (s12y / 雨势 :possessor (s12hk / city :name (s12hkn / name :op1 "香港")))
        :ARG2 (s12o / 遇-01
            :ARG1 s12y
            :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit 年))
            :aspect habitual)
        :aspect performance)
    :op2 (s12dd / 达到-01
        :ARG1 (s12pr / 概率 :quant 0.002 :topic (s12rs / 雨势 :mod 如此))
        :temporal (s12my / 每年)
        :aspect performance)
    :op3 (s12tz / 提早-01
        :ARG0 s12gw
        :ARG1 (s12yd / 应对-01
            :ARG0 s12gw
            :ARG1 s12y
            :aspect performance)
        :mod 大幅
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13p / person
        :name (s13pn / name :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13gov / government-organization :name (s13gn / name :op1 "政务司"))
            :ARG3 (s13t / 司长)))
    :ARG1 (s13and / and
        :op1 (s13ha / have-mod-91
            :ARG1 (s13rain / 雨势)
            :ARG2 (s13big / 大 :degree intensifier))
        :op2 (s13id / identity-91
            :ARG1 (s13it / 它 :refer-person 3rd :refer-number singular)
            :ARG2 (s13yr / 遇-01
                :ARG1 s13it
                :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit 年))
                :aspect habitual))
        :op3 (s13hm / have-mod-91
            :ARG1 (s13yu / 雨)
            :ARG2 (s13and2 / and :op1 大 :op2 突然)
            :mod 又)
        :op4 (s13pp / 预测-01
            :ARG1 (s13dg / 程度 :mod 低 :mod 很)
            :aspect state)
        :op5 (s13rs / have-reason-91
            :ARG1 (s13wf / 应对-01
                :polarity -
                :ARG0 (s13we / 我们 :refer-person 1st :refer-number plural)
                :ARG1 (s13ta / 提早-01
                    :ARG0 s13we
                    :ARG1 (s13yg / 预告-01
                        :ARG0 s13we
                        :aspect performance)
                    :mod 大幅
                    :aspect performance)
                :manner (s13tf / natural-disaster :mod 台风 :name (s13tfn / name :op1 "苏拉"))
                :aspect performance)
            :ARG2 s13pp)))

# ::snt 14
# sentence level graph:
(s14x / and
    :snt1 (s14a / and
        :op1 (s14bu / but-91
            :ARG1 (s14m / and
                :op1 (s14xj / 宣布-01
                    :ARG0 (s14g / 政府)
                    :ARG1 (s14q / 启动-01
                        :ARG0 s14g
                        :ARG1 (s14s / 情况 :mod 极端)
                        :aspect performance)
                    :temporal (s14t / date-entity :dayperiod 清晨 :time 05h30m)
                    :aspect performance)
                :op2 (s14rq / 要求-02
                    :ARG0 s14g
                    :ARG1 (s14sc / 停课-01
                        :ARG1 (s14sh / 学校 :quant 所有)
                        :aspect performance)
                    :aspect performance))
            :ARG2 (s14hu / 呼吁-01
                :ARG0 s14g
                :ARG1 (s14e / 雇主)
                :ARG2 (s14cn / 参考-01
                    :ARG0 s14e
                    :ARG1 (s14tf / 情况 :mod 台风)
                    :aspect performance)
                :mod 只
                :aspect performance))
        :op2 (s14fa / 发出-01
            :ARG0 s14g
            :ARG1 (s14gd / 指引)
            :mod 另
            :temporal (s14zj / 直至 :op1 (s14mo / date-entity :dayperiod 早上 :time 07h00m))
            :aspect performance)
        :op3 (s14zh / 指-02
            :ARG0 s14gd
            :ARG1 (s14yy / 要求-02
                :polarity -
                :ARG0 s14gd
                :ARG1 (s14fr / 返回-01
                    :ARG1 (s14yz / 雇员 :mod (s14wi / 外 :op1 (s14pn / 人员 :mod 必要)))
                    :goal (s14gk / 地点 :mod 工作)
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :snt2 (s14b / and
        :op1 (s14jd / 解释-01
            :ARG0 (s14dj / 当局)
            :ARG1 (s14is / identity-91
                :ARG1 s14gd
                :ARG2 (s14bc / 资料 :mod 补充))
            :aspect performance)
        :op2 (s14zc / 指-02
            :ARG0 s14dj
            :ARG1 (s14jj / 行之有效-01
                :ARG0 (s14jz / 机制)
                :aspect state)
            :mod 又
            :aspect performance)
        :op3 (s14hz / 回应-01
            :polarity -
            :ARG0 s14dj
            :ARG1 (s14yq / 作出-01
                :polarity -
                :ARG0 s14dj
                :ARG1 (s14yk / 要求-02
                    :ARG0 s14dj
                    :ARG1 umr-unknown
                    :temporal (s14sw / 时 :op1 s14q)
                    :mod 一并
                    :aspect performance)
                :aspect performance)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15x / and
    :op1 (s15uu / 使用-01
        :polarity -
        :ARG1 (s15sys / 系统
            :mod 紧急
            :mod 短讯
            :ARG1-of (s15bd / 搭建-01
                :instrument (s15mq / monetary-quantity :quant 150000000 :unit 港元)
                :aspect performance))
        :place (s15rain / 暴雨)
        :aspect performance)
    :op2 (s15a / 说-01
        :ARG0 (s15p / person
            :name (s15pn / name :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15g / government-organization :name (s15gn / name :op1 "政务司"))
                :ARG3 (s15tt / 副司长)))
        :ARG1 (s15cg / 认为-01
            :ARG0 (s15w / 我 :refer-person 1st :refer-number singular)
            :ARG1 (s15rr / have-reason-91
                :ARG1 (s15nn / 告知-01
                    :polarity -
                    :ARG0 s15sys
                    :ARG1 (s15ss / 情况 :mod 明显 :mod 如此)
                    :ARG2 (s15cc / 市民)
                    :aspect performance)
                :ARG2 (s15ll / 知道-01
                    :ARG0 (s15pp / 公众 :quant 所有 :mod 清醒)
                    :ARG1 (s15jj / 降-01
                        :ARG1 s15rain
                        :aspect performance)
                    :mod 都
                    :aspect state))
            :aspect performance)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1r)
               (s1r :overlap s1c)
               (s1r :overlap s1pt)
               (document-creation-time :before s1qi)
               (s1qi :overlap s1xx)
               (present-reference :overlap s1o)
               (document-creation-time :before s2x)
               (s2x :overlap s2r)
               (s2x :overlap s2y)
               (document-creation-time :before s2q)
               (s2q :contained s2r)
               (document-creation-time :before s3d8)
               (s3d8 :contained s3sk)
               (s3sk :overlap s3ps)
               (s3sk :overlap s3pf)
               (document-creation-time :before s4sp)
               (s4sp :after s4hf)
               (document-creation-time :before s4aft)
               (s4aft :contained s4hf)
               (document-creation-time :overlap s4xn)
               (s4xn :overlap s4cl)
               (document-creation-time :before s5tl)
               (s5tl :contained s5fa)
               (s5fa :overlap s5wx)
               (document-creation-time :before s6qi)
               (s6qi :overlap s6tk)
               (s6qi :overlap s6sh)
               (document-creation-time :before s6b)
               (document-creation-time :before s6fri)
               (s6fri :contained s6sh2)
               (s6b :overlap s6sh2)
               (s6sh2 :overlap s6sy)
               (document-creation-time :before s7tm)
               (s7tm :contained s7a)
               (s7a :overlap s7c)
               (document-creation-time :before s8y)
               (s8y :overlap s8ps)
               (s8y :overlap s8kn)
               (s8y :overlap s8tr)
               (s8tr :overlap s8kx)
               (document-creation-time :before s9d)
               (s9d :contained s9lu)
               (s9lu :overlap s9cx)
               (document-creation-time :before s10a)
               (s10w :contained s10a)
               (s10a :after s10st)
               (s10st :overlap s10pd)
               (s10st :after s10jj)
               (document-creation-time :before s10tm)
               (s10tm :contained s10st)
               (document-creation-time :before s11dd)
               (s11dd :contained s11yg)
               (s11yg :after s11pf)
               (s11zt :contained s11pf)
               (document-creation-time :before s11zh)
               (s11zh :overlap s11ea)
               (s11zh :overlap s11lx)
               (s11ea :overlap s11rc)
               (s11lx :overlap s11zb)
               (document-creation-time :before s11bh)
               (s11bh :overlap s11gx)
               (document-creation-time :before s12x)
               (s12x :overlap s12tz)
               (s12tz :overlap s12yd)
               (present-reference :overlap s12o)
               (present-reference :overlap s12dd)
               (document-creation-time :before s13a)
               (s13a :overlap s13pp)
               (s13a :overlap s13wf)
               (s13wf :overlap s13ta)
               (s13ta :overlap s13yg)
               (present-reference :overlap s13yr)
               (document-creation-time :before s14xj)
               (s14xj :overlap s14q)
               (s14xj :overlap s14rq)
               (s14rq :overlap s14hu)
               (s14hu :overlap s14cn)
               (document-creation-time :before s14mo)
               (s14mo :contained s14fa)
               (s14xj :after s14fa)
               (s14fa :overlap s14zh)
               (s14zh :overlap s14yy)
               (s14yy :overlap s14fr)
               (document-creation-time :before s14jd)
               (s14jd :overlap s14zc)
               (s14zc :overlap s14jj)
               (document-creation-time :before s14hz)
               (s14hz :overlap s14yq)
               (s14yq :overlap s14yk)
               (document-creation-time :before s15uu)
               (s15bd :before s15uu)
               (s15uu :overlap s15a)
               (s15a :overlap s15cg)
               (s15a :overlap s15nn)
               (s15cg :overlap s15ll)
               (s15ll :overlap s15jj))
    :modal ((root :modal author)
            (author :full-affirmative s1r)
            (author :full-affirmative s1c)
            (author :full-affirmative s1pt)
            (author :full-affirmative s1qi)
            (author :full-affirmative s1xx)
            (author :full-affirmative s1o)
            (author :full-affirmative s2x)
            (author :full-affirmative s2r)
            (author :full-affirmative s2y)
            (author :full-affirmative s2f)
            (author :full-affirmative s3sk)
            (author :full-affirmative s3ps)
            (author :full-affirmative s3pf)
            (author :full-affirmative s4sp)
            (author :full-affirmative s4hf)
            (author :full-affirmative s4xn)
            (author :full-affirmative s4cl)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5wx)
            (author :full-affirmative s6qi)
            (author :full-affirmative s6tk)
            (author :full-negative s6sh)
            (author :full-affirmative s6b)
            (author :full-affirmative s6sh2)
            (author :full-affirmative s6sy)
            (author :full-affirmative s7a)
            (author :full-affirmative s7c)
            (author :full-affirmative s8y)
            (author :full-affirmative s8ps)
            (author :full-affirmative s8kn)
            (author :full-affirmative s8tr)
            (author :full-affirmative s8kx)
            (author :full-affirmative s9lu)
            (author :full-affirmative s9cx)
            (author :full-affirmative s10a)
            (author :full-affirmative s10st)
            (author :full-affirmative s10pd)
            (author :full-affirmative s10jj)
            (author :full-affirmative s11yg)
            (author :full-affirmative s11pf)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11ea)
            (author :full-affirmative s11rc)
            (author :full-affirmative s11lx)
            (author :full-affirmative s11zb)
            (author :full-affirmative s11bh)
            (author :neutral-negative s11gx)
            (author :full-affirmative s12x)
            (author :full-affirmative s12o)
            (author :full-affirmative s12dd)
            (author :partial-negative s12tz)
            (author :full-affirmative s12yd)
            (author :full-affirmative s13a)
            (author :full-affirmative s13yr)
            (author :neutral-affirmative s13pp)
            (author :full-negative s13wf)
            (author :full-negative s13ta)
            (author :full-negative s13yg)
            (author :full-affirmative s14xj)
            (author :full-affirmative s14q)
            (author :full-affirmative s14rq)
            (author :full-affirmative s14hu)
            (author :full-affirmative s14cn)
            (author :full-affirmative s14fa)
            (author :full-affirmative s14zh)
            (author :partial-negative s14yy)
            (author :full-affirmative s14fr)
            (author :full-affirmative s14jd)
            (author :full-affirmative s14zc)
            (author :full-affirmative s14jj)
            (author :full-negative s14hz)
            (author :full-negative s14yq)
            (author :full-negative s14yk)
            (author :full-negative s15uu)
            (author :full-affirmative s15a)
            (author :full-affirmative s15cg)
            (author :full-affirmative s15ll)
            (author :full-affirmative s15jj)
            (author :full-negative s15nn)
            (author :full-affirmative s15bd))
    :coref ((s1hk :same-entity s2hk)
            (s2hk :same-entity s4hk)
            (s4hk :same-entity s12hk)
            (s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s5tyw :same-entity s7t)
            (s1j :same-entity s14dj)
            (s6gv :same-entity s14g)
            (s11gw :same-entity s12gw)
            (s1yb :same-entity s2rn)
            (s2rn :same-entity s6rain)
            (s6rain :same-entity s8rain)
            (s8rain :same-entity s15rain)
            (s1y :same-entity s12y)
            (s12y :same-entity s13rain)
            (s1qs :same-entity s6qs)
            (s6qs :same-entity s14s)
            (s1xx :same-event s12f)
            (s1o :same-event s12o)
            (s12o :same-event s13yr)
            (s1qi :same-event s6qi)
            (s6qi :same-event s14q)
            (s11yg :same-event s13yg)
            (s10pd :same-event s11pf)
            (s12yd :same-event s13wf)
            (s6tk :same-event s14sc)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1x / and
    :snt1 (s1a / and
        :op1 (s1c / 重创-01
            :ARG0 (s1r / 暴雨)
            :ARG1 (s1b / and
                :op1 (s1h / city
                    :name (s1hn / name :op1 "香港"))
                :op2 (s1sz / city
                    :name (s1szn / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1p / 地方 :quant 多)
            :ARG1 (s1w / and
                :op1 (s1ws / 水浸)
                :op2 (s1q / 倾泻-00
                    :ARG1 (s1m / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1y / and
        :op1 (s1l / 启动-01
            :ARG0 s1h
            :ARG1 (s1qy / 情况 :mod 极端)
            :duration (s1t / temporal-quantity :quant 16 :unit 小时)
            :aspect performance)
        :op2 (s1f / 形容-03
            :ARG0 (s1j / 当局)
            :ARG1 (s1ys / 雨势)
            :ARG2 (s1e / 遇-01
                :frequency (s1rt / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1tq / temporal-quantity :quant 500 :unit 年))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2x / and
    :op1 (s2i / 影响-01
        :ARG0 (s2y / 云带
            :mod 残留
            :source (s2s / natural-disaster
                :name (s2sn / name :op1 "海葵")
                :mod 风暴))
        :ARG1 (s2h / city
            :name (s2hn / name :op1 "香港"))
        :aspect performance)
    :op2 (s2d / 降-03
        :ARG1 (s2r / 暴雨)
        :place (s2q / 区 :mod 各 :part-of s2h)
        :mod 普遍
        :temporal (s2st / 起 :op1 (s2dt / date-entity :day 7))
        :aspect performance)
    :op3 (s2rs / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2and / and
            :op1 (s2dtl / 大堂 :part-of (s2z / station
                :mod 港铁
                :name (s2zn / name :op1 "黄大仙")))
            :op2 (s2yt / 月台 :part-of s2z))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3x / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / building
            :mod 邻近
            :name (s3cn / name :op1 "黄大仙" :op2 "中心"))
        :ARG2 (s3r / 地区 :mod 重灾 :mod 另 :quant 1 :unit 个)
        :aspect state)
    :op2 (s3sh / 淹没-01
        :ARG0 (s3f / 洪水)
        :ARG1 (s3cy / 餐厅
            :place (s3d / 底层 :mod 地下))
        :temporal (s3dt / date-entity :day 8)
        :aspect performance)
    :op3 (s3j / 浸泡-01
        :ARG0 s3f
        :ARG1 (s3e / 电梯 :mod 扶手)
        :aspect activity)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3w / 杂物 :example (s3z / 桌椅))
        :aspect process))

# ::snt 4
# sentence level graph:
(s4x / and
    :op1 (s4t / 暂停-01
        :ARG1 (s4f / 服务
            :quant 所有
            :mod (s4and / and
                :op1 (s4b / 巴士)
                :op2 (s4tr / 电车))
            :possessor (s4h / city
                :name (s4hn / name :op1 "香港")))
        :mod 几乎
        :duration (s4q / temporal-quantity :quant 数 :unit 小时)
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4f
        :temporal (s4xw / 直至 :op1 (s4xa / 下午))
        :aspect performance)
    :op3 (s4cl / 关闭-01
        :ARG1 (s4z / station :quant 多 :mod 港铁)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5x / and
    :op1 (s5f / 发出-01
        :ARG0 (s5w / organization
            :mod 气象机构
            :name (s5wn / name :op1 "天文台"))
        :ARG1 (s5xh / 信号
            :mod 警告
            :mod 暴雨
            :mod (s5a / and
                :op1 黄色
                :op2 红色
                :op3 (s5hei / 黑色 :mod 最高)))
        :temporal (s5in / 内 :op1 (s5tq / temporal-quantity :quant 2 :unit 小时))
        :aspect performance)
    :op2 (s5wm / 维持-01
        :ARG1 (s5hy / natural-disaster
            :name (s5hyn / name :op1 "黑雨"))
        :duration (s5m / more-than
            :op1 (s5tq2 / temporal-quantity :quant 16 :unit 小时))
        :mod 一共
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / and
    :snt1 (s6a / and
        :op1 (s6q / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6e / 情况 :mod 极端)
            :mod 又
            :mod 首次
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6s / 学校
                :quant 所有
                :place (s6h / 港 :mod 全))
            :aspect performance)
        :op3 (s6sb / 上班-01
            :ARG0 (s6sw / 上班族 :quant 大部分)
            :polarity -
            :aspect state))
    :snt2 (s6b / 指-02
        :ARG0 (s6m / government-organization
            :mod 公立
            :name (s6mn / name :op1 "医管局"))
        :ARG1 (s6and / and
            :op1 (s6sh / 受伤-01
                :ARG0 (s6p / person :quant 110 :unit 人)
                :cause (s6r / 暴雨)
                :temporal (s6dt / date-entity :weekday 5 :dayperiod 下午)
                :aspect performance)
            :op2 (s6sy / 送院-00
                :ARG1 s6p
                :aspect performance)
            :op3 (s6yz / 严重-00
                :ARG1 (s6qk / 情况
                    :possessor (s6p2 / person :quant 4 :unit 人))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / and
    :op1 (s7l / 录得-01
        :ARG0 (s7t / organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7y / 雨量
            :quant 158.1
            :unit 毫米
            :frequency (s7r / rate-entity-91
                :ARG1 1
                :ARG2 (s7h / temporal-quantity :quant 1 :unit 小时)))
        :temporal (s7z / 至
            :op1 (s7d / date-entity
                :weekday 4
                :dayperiod 晚
                :time (s7tm / 11h00m))
            :op2 (s7mn / 午夜))
        :aspect performance)
    :op2 (s7cr / 创下-01
        :ARG0 s7y
        :ARG1 (s7zg / 最高
            :temporal (s7yi / 以来
                :op1 (s7ji / 纪录-00
                    :temporal (s7dy / date-entity :year 1884)
                    :aspect state)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / and
    :op1 (s8i / 影响-01
        :ARG0 (s8r / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name :op1 "深圳"))
        :mod 同样
        :mod 一河之隔
        :aspect performance)
    :op2 (s8ye / 遭遇-01
        :ARG0 (s8cr / 出入口
            :part-of (s8ss / station
                :mod 深圳
                :place (s8lh / city-district
                    :name (s8lhn / name :op1 "罗湖"))))
        :ARG1 (s8sw / 水浸)
        :mod 同样
        :aspect performance)
    :op3 (s8k / 困-01
        :ARG1 (s8p / person :quant 100 :mod 约)
        :ARG2 s8ss
        :aspect performance)
    :op4 (s8t / 停驶-00
        :ARG1 (s8lc / 列车
            :ARG0-of (s8kw / 开往-01
                :ARG1 s8sz
                :ARG2 (s8d / 地方 :quant 多)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9x / and
    :op1 (s9l / 录得-01
        :ARG1 (s9y / 降雨量
            :quant 465.5
            :unit 毫米
            :duration (s9tq / temporal-quantity :quant 12 :unit 小时))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 (s9dd / 地方 :mod 当地 :mod 同样)
        :ARG1 (s9xg / 新高
            :temporal (s9yi / 以来
                :op1 (s9ji / 纪录-00 :aspect state)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10x / and
    :op1 (s10b / 表示-01
        :ARG0 (s10sz / city
            :name (s10szn / name :op1 "深圳"))
        :ARG1 (s10k / 开始-01
            :ARG1 (s10pp / 排洪-01 :ARG0 s10sz :aspect performance)
            :temporal (s10t / date-entity :time 00h15m)
            :aspect performance)
        :temporal (s10w / 午夜 :op1 (s10dw / date-entity :weekday 5))
        :aspect performance)
    :op2 (s10j / 加大-01
        :ARG0 s10sz
        :ARG1 (s10lq / 流量 :mod 排洪)
        :temporal (s10h / 后 :op1 (s10q / temporal-quantity :quant 3 :unit 小时))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / and
    :op1 (s11y / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11gn / name :op1 "港府"))
        :ARG1 (s11p / 排洪-01
            :temporal (s11t / date-entity :time 00h00m)
            :aspect performance)
        :temporal (s11d / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (s11z / 指-02
        :ARG0 (s11o / 官员)
        :ARG1 (s11j / 接获-01
            :ARG0 s11g
            :ARG1 (s11tz / 通知
                :source (s11sz / city
                    :name (s11szn2 / name :op1 "深圳")))
            :extent (s11e / temporal-quantity :quant 45 :unit 分钟)
            :mod 提早
            :aspect performance)
        :aspect performance)
    :op3 (s11l / 联络-01
        :ARG0 s11g
        :ARG1 (s11bm / 部门 :mod 各)
        :aspect performance)
    :op4 (s11zb / 准备-01
        :ARG0 s11g
        :aspect performance)
    :op5 (s11b / 表示-01
        :ARG0 s11g
        :ARG1 (s11gx / 关系-00
            :polarity -
            :mod 直接
            :ARG1 (s11sw / 水浸)
            :ARG2 s11p
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12f / 形容-03
        :ARG0 (s12g / government-organization
            :name (s12gn / name :op1 "港府"))
        :ARG1 (s12y / 雨势
            :possessor (s12h / city
                :name (s12hn / name :op1 "香港")))
        :ARG2 (s12e / 遇-01
            :frequency (s12r / rate-entity-91
                :ARG1 1
                :ARG3 (s12tq / temporal-quantity :quant 500 :unit 年))
            :aspect habitual)
        :aspect performance)
    :op2 (s12p / 概率
        :quant 0.002
        :mod (s12d / 达到-01
            :ARG1 (s12yy / 雨势 :mod 如此)
            :frequency (s12fq / rate-entity-91
                :ARG1 1
                :ARG2 (s12tq2 / temporal-quantity :quant 1 :unit 年))
            :aspect performance))
    :op3 (s12y2 / 应对-01
        :ARG0 s12g
        :ARG1 s12y
        :mod 大幅
        :mod 提早
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 说-01
    :ARG0 (s13p / person
        :name (s13pn / name :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-92
            :ARG2 (s13g / government-organization
                :name (s13gn / name :op1 "政务司"))
            :ARG3 (s13t / 司长)))
    :ARG1 (s13and / and
        :op1 (s13m / have-mod-91
            :ARG1 (s13yr / 雨势)
            :ARG2 (s13d / 大 :degree intensifier :mod 非常))
        :op2 (s13id / identity-91
            :ARG1 (s13it / 它)
            :ARG2 (s13w / 遇-01
                :frequency (s13rr / rate-entity-91
                    :ARG1 1
                    :ARG3 (s13tq / temporal-quantity :quant 500 :unit 年))
                :aspect habitual)
            :aspect state)
        :op3 (s13rain / have-mod-91
            :ARG1 (s13r / 雨)
            :ARG2 (s13dd / and :op1 大 :op2 突然))
        :op4 (s13pr / 预测-01
            :ARG1 (s13pd / 程度 :mod 很低)
            :aspect state)
        :op5 (s13yy / 应对-01
            :polarity -
            :ARG0 (s13we / 我们 :refer-person 1st :refer-number plural)
            :ARG1 (s13yx / 预告-01
                :mod 大幅
                :mod 提早
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14x / and
    :snt1 (s14a / and
        :op1 (s14xj / 宣布-01
            :ARG0 (s14g / 政府)
            :ARG1 (s14qi / 启动-01
                :ARG0 s14g
                :ARG1 (s14qy / 情况 :mod 极端)
                :aspect performance)
            :temporal (s14tm / date-entity :dayperiod 清晨 :time 05h30m)
            :aspect performance)
        :op2 (s14yq / 要求-02
            :ARG0 s14g
            :ARG1 (s14xx / 学校 :quant 所有)
            :ARG2 (s14tk / 停课-01
                :ARG0 s14xx
                :aspect performance)
            :aspect performance)
        :op3 (s14hy / 呼吁-01
            :ARG0 s14g
            :ARG1 (s14e / 雇主)
            :ARG2 (s14cj / 参考-01
                :ARG0 s14e
                :ARG1 (s14qk / 情况 :mod 台风)
                :ARG2 (s14an / 安排-01
                    :ARG1 (s14gz / 工作 :mod 弹性))
                :aspect performance)
            :mod 只
            :aspect performance)
        :op4 (s14fy / 发出-01
            :ARG0 s14g
            :ARG1 (s14zd / 指引)
            :temporal (s14zh / 直至
                :op1 (s14zq / date-entity :dayperiod 早上 :time 07h00m))
            :mod 另
            :aspect performance)
        :op5 (s14zv / 指-02
            :ARG0 s14zd
            :ARG1 (s14nr / 要求-02
                :polarity -
                :ARG1 (s14rq / 雇员)
                :ARG2 (s14rt / 返回-01
                    :ARG0 s14rq
                    :ARG1 (s14dd / 地点 :mod 工作))
                :aspect state)
            :aspect performance))
    :snt2 (s14jj / and
        :op1 (s14jx / 解释-01
            :ARG0 (s14dj / 当局)
            :ARG1 s14zd
            :ARG3 (s14zl / 资料 :mod 补充)
            :aspect performance)
        :op2 (s14zs / 指-02
            :ARG0 s14dj
            :ARG1 (s14yx / 有效-00
                :ARG1 (s14jz / 机制)
                :aspect state)
            :aspect performance)
        :op3 (s14hy2 / 回应-01
            :ARG0 s14dj
            :ARG1 (s14wh / umr-unknown)
            :polarity -
            :mod 正面
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15x / and
    :op1 (s15sy / 使用-01
        :ARG1 (s15sys / 系统
            :mod 紧急
            :mod 短讯
            :ARG1-of (s15bj / 搭建-01
                :extent (s15m / monetary-quantity :quant 150000000 :unit 港元)))
        :temporal (s15q / 期间 :op1 (s15r / 暴雨))
        :polarity -
        :aspect performance)
    :op2 (s15s / 说-01
        :ARG0 (s15p / person
            :name (s15pn / name :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-92
                :ARG2 (s15g / government-organization
                    :name (s15gn / name :op1 "政务司"))
                :ARG3 (s15t / 司长 :mod 副)))
        :ARG1 (s15rs / have-reason-91
            :ARG1 (s15bh / 必要-00
                :polarity -
                :ARG1 (s15gz / 告知-01
                    :ARG0 s15sys
                    :ARG1 (s15qk / 情况 :mod 明显 :mod 如此)
                    :ARG2 (s15sm / 市民)
                    :aspect performance)
                :aspect state)
            :ARG2 (s15and / 认为-01
                :ARG0 (s15w / 我 :refer-person 1st :refer-number singular)
                :ARG1 (s15k / 知道-01
                    :ARG0 (s15gg / 公众 :mod 清醒 :quant 所有)
                    :ARG1 (s15j / 降-03
                        :ARG1 (s15rn / 暴雨)
                        :aspect performance)
                    :aspect state)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (s1c :overlap s1o)
               (s1c :overlap s1q)
               (s1c :overlap s1l)
               (s1c :overlap s1f)
               (s1f :overlap s1e)
               (document-creation-time :before s2i)
               (s2i :overlap s2d)
               (s2i :overlap s2rs)
               (document-creation-time :before s2dt)
               (s2dt :contained s2d)
               (document-creation-time :before s3sh)
               (s3sh :overlap s3j)
               (s3sh :overlap s3p)
               (s3sh :overlap s3i)
               (document-creation-time :before s3dt)
               (s3dt :contained s3sh)
               (document-creation-time :before s4t)
               (s4t :overlap s4r)
               (s4t :overlap s4cl)
               (document-creation-time :before s5f)
               (s5f :overlap s5wm)
               (document-creation-time :before s6q)
               (s6q :overlap s6t)
               (s6q :overlap s6sb)
               (s6q :overlap s6b)
               (s6b :overlap s6sh)
               (s6sh :overlap s6sy)
               (s6sh :overlap s6yz)
               (document-creation-time :before s6dt)
               (document-creation-time :before s7l)
               (s7l :overlap s7cr)
               (document-creation-time :before s7d)
               (s7d :contained s7l)
               (document-creation-time :before s8i)
               (s8i :overlap s8ye)
               (s8i :overlap s8k)
               (s8i :overlap s8t)
               (document-creation-time :before s9l)
               (s9l :overlap s9c)
               (document-creation-time :before s9d)
               (s9d :contained s9l)
               (document-creation-time :before s10b)
               (s10b :overlap s10k)
               (s10b :overlap s10j)
               (document-creation-time :before s11y)
               (s11y :overlap s11j)
               (s11y :overlap s11z)
               (s11y :overlap s11l)
               (s11y :overlap s11zb)
               (s11y :overlap s11b)
               (document-creation-time :before s11d)
               (s11d :contained s11y)
               (document-creation-time :before s12f)
               (s12f :overlap s12d)
               (s12f :overlap s12y2)
               (document-creation-time :before s13x)
               (s13x :overlap s13id)
               (s13x :overlap s13pr)
               (s13x :overlap s13yy)
               (document-creation-time :before s14xj)
               (s14xj :overlap s14qi)
               (s14xj :overlap s14yq)
               (s14xj :overlap s14hy)
               (s14xj :overlap s14fy)
               (document-creation-time :before s14tm)
               (s14tm :contained s14xj)
               (document-creation-time :before s15sy)
               (s15sy :overlap s15s))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1o)
            (author :full-affirmative s1q)
            (author :full-affirmative s1l)
            (author :full-affirmative s1f)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s2rs)
            (author :full-affirmative s3sh)
            (author :full-affirmative s3j)
            (author :full-affirmative s3p)
            (author :full-affirmative s3i)
            (author :full-affirmative s4t)
            (author :full-affirmative s4r)
            (author :full-affirmative s4cl)
            (author :full-affirmative s5f)
            (author :full-affirmative s5wm)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-negative s6sb)
            (author :full-affirmative s6b)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6sy)
            (author :full-affirmative s6yz)
            (author :full-affirmative s7l)
            (author :full-affirmative s7cr)
            (author :full-affirmative s8i)
            (author :full-affirmative s8ye)
            (author :full-affirmative s8k)
            (author :full-affirmative s8t)
            (author :full-affirmative s9l)
            (author :full-affirmative s9c)
            (author :full-affirmative s10b)
            (author :full-affirmative s10k)
            (author :full-affirmative s10j)
            (author :full-affirmative s11y)
            (author :full-affirmative s11j)
            (author :full-affirmative s11z)
            (author :full-affirmative s11l)
            (author :full-affirmative s11zb)
            (author :full-affirmative s11b)
            (author :neutral-negative s11gx)
            (author :full-affirmative s12f)
            (author :full-affirmative s12d)
            (author :partial-negative s12y2)
            (author :full-affirmative s13x)
            (author :full-affirmative s13id)
            (author :full-affirmative s13pr)
            (author :full-negative s13yy)
            (author :full-affirmative s14xj)
            (author :full-affirmative s14qi)
            (author :full-affirmative s14yq)
            (author :full-affirmative s14hy)
            (author :full-affirmative s14fy)
            (author :full-affirmative s14zv)
            (author :full-affirmative s14jx)
            (author :full-affirmative s14zs)
            (author :full-negative s14hy2)
            (author :full-affirmative s15sy)
            (author :full-affirmative s15s)
            (author :full-affirmative s15and))
    :coref ((s1h :same-entity s2h)
            (s2h :same-entity s4h)
            (s4h :same-entity s12h)
            (s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s5w :same-entity s7t)
            (s6g :same-entity s14g)
            (s11g :same-entity s12g)
            (s10pp :same-event s11p)))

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
  the gold has, you do not: 地 :part and; 多; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity; temporal-quantity; temporal-quantity :unit 小时; 小时 ... (7 more)
  you have, the gold does not: and :op1 水浸; 水浸; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; 启动-01 :duration s1temporal-quantity; s1temporal-quantity; s1temporal-quantity :quant 16; s1temporal-quantity :unit 小时; 遇-01 :ARG1 雨势; 遇-01 :frequency None; None; None :ARG1 1; None :ARG3 None; None ... (2 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster ... (9 more)
  you have, the gold does not: and :op1 影响-01; 云带 :mod 残留; 云带 :source natural-disaster; natural-disaster :mod 风暴; name :op1 "海葵"; 影响-01 :ARG1 降-01; 降-01 :place 区; 区; 区 :mod 各; city :part 区; 降-01 :mod 普遍; 降-01 :aspect performance; and :op2 涌入-01; and ... (7 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name; name :op1 "黄大仙"; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state; 另 ... (16 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod 黄大仙; 中心 :mod 邻近; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example 桌椅; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有; 所有 :mod 几乎; 几乎; and :place city; temporal-quantity :quant "数"; 小时; 都; and-91 :op2 恢复-01 ... (8 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :quant 所有; 服务 :mod 几乎; 服务 :mod and; and; 服务 :place city; temporal-quantity :quant 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 直至 :op1 date-entity; date-entity; date-entity :dayperiod 下午 ... (7 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 气象; 发出-01 :ARG1 信号; 警告; 暴雨; 信号 :mod and; and :op1 黄色; 黄色; and :op2 红色; 红色; and :op3 黑色; 黑色; identity-91 :ARG1 黑色; identity-91 ... (21 more)
  you have, the gold does not: organization :mod 气象机构; 发出-01 :ARG1 and; and :op1 信号; 信号 :mod 黄色; and :op2 信号; 信号; 信号 :mod 红色; 信号 :mod 警告; 信号 :mod 暴雨; and :op3 信号; 信号; 信号 :mod 最高; 信号 :mod 黑色; 信号 :mod 警告 ... (12 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 极端; 又; and :cause 启动-01; and :op1 停课-01; 停课-01 :ARG0 学校; 港 :possessor 学校; 全; and :op2 上班-01; 上班族 :mod 大部分; 大部分; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次 ... (27 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; and :op2 停课-01; 停课-01 :ARG1 学校; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; and :snt2 指-02; government-organization :mod 公立; and :op1 受伤-01; 受伤-01 :place 暴雨; 受伤-01 :temporal date-entity; and :op2 送院-01; 送院-01 ... (8 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91 ... (12 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :mod 每小时; 录得-01 :temporal 至; 至; 至 :op1 date-entity; 至 :op2 date-entity; date-entity :time 00h00m; and :op2 创下-01; 创下-01; 创下-01 :ARG0 雨量; 创下-01 :ARG1 最高; 最高; 最高 :temporal 以来 ... (2 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 同样; and :op2 遭遇-01; 出入口 :part station; station :name name; name :op1 "深圳"; name :op2 "火车站"; 位于-01 :ARG0 station; 位于-01 ... (26 more)
  you have, the gold does not: and :op2 have-place-91; have-place-91; have-place-91 :ARG1 station; station :mod city; have-place-91 :ARG2 city-district; have-place-91 :aspect state; and :op3 遭遇-01; station :part 出入口; 遭遇-01 :ARG1 水浸; 水浸; and :op4 困-01; 人 :quant 100; 人 :mod 约; 困-01 :ARG2 station ... (7 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 毫米; 降雨量 :duration 小时; 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高; 新高; 新高 :temporal 以来; 创下-01 :place 当地; 创下-01 :mod 同样 ... (1 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :unit 小时; 小时; temporal-quantity :quant 3; 星期五; date-entity :dayperiod 午夜 ... (1 more)
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect performance; 开始-01 :temporal date-entity; 开始-01 :aspect performance; 加大-01 :ARG0 city; 流量 :mod 排洪; 后 :op1 None; None; None :quant 3; None :unit 小时; date-entity :time 00h00m
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 00h00m; 排洪-01 :aspect activity; 23h44m; 指-02 :ARG1 and; and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :temporal 提早-01; 分钟; and :op2 联络-01; 部门 :mod 各; 各; 联络-01 :ARG2 准备-02; 准备-02 ... (25 more)
  you have, the gold does not: 排洪-01 :aspect performance; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 官员; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 部门 :quant 各; 联络-01 :ARG2 准备-01; 准备-01; 准备-01 :ARG0 部门; 准备-01 :aspect performance; and :op4 表示-01; 表示-01 :ARG1 关系-01 ... (8 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity; temporal-quantity :quant 500; temporal-quantity :unit 年; 年; 形容-01 :aspect state ... (33 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 遇-01 :ARG1 雨势; 遇-01 :frequency None; None; None :ARG1 1; None :ARG3 None; None; None :quant 500 ... (16 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常 ... (59 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 雨势; have-mod-91 :ARG2 大; 大; 大 :degree intensifier; and :op2 identity-91; identity-91; identity-91 :ARG1 它; 它; 它 :refer-person 3rd ... (40 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: 启动-01 :ARG1 状况; 状况; 状况 :mod 极端; 极端; 清晨; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 停课-01 :ARG0 学校; 学校 :mod 所有; 所有 ... (60 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 停课-01; 停课-01 :ARG1 学校; 学校 :quant 所有; 要求-02 :aspect performance; 情况 :mod 台风; 呼吁-01 :mod 只; and :op2 发出-01; 发出-01; 发出-01 :ARG0 政府 ... (34 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯; 短讯 :mod 紧急; 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; 港元; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 认为-01 :ARG0 person ... (20 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument monetary-quantity; monetary-quantity :quant 150000000; 使用-01 :place 暴雨; 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; 认为-01 :ARG0 我; 我; 我 :refer-person 1st; 我 :refer-number singular; 认为-01 :ARG1 have-reason-91; have-reason-91 :ARG1 告知-01; 告知-01 :polarity - ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (author :full-affirmative 浸-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (author :full-affirmative 送院-00(s6)); (author :full-affirmative 严重-01(s6)) ... (107 more)
  you have, the gold does not: (重创-01(s1) :overlap 倾泻-01(s1)); (document-creation-time :before 启动-01(s1)); (启动-01(s1) :overlap 形容-03(s1)); (document-creation-time :before 影响-01(s2)); (影响-01(s2) :overlap 降-01(s2)); (影响-01(s2) :overlap 涌入-01(s2)); (document-creation-time :before 起(s2)); (起(s2) :contained 降-01(s2)); (author :full-affirmative 洪水(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before date-entity(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 恢复-01(s4)); (document-creation-time :overlap 需要-01(s4)); (city(s2) :same-entity city(s4)); (发出-01(s5) :overlap 维持-01(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 上班-01(s6)); (document-creation-time :before date-entity(s6)); (指-02(s6) :overlap 受伤-01(s6)); (受伤-01(s6) :overlap 送院-01(s6)); (author :full-affirmative 送院-01(s6)); (暴雨(s2) :same-entity 暴雨(s6)); (情况(s1) :same-entity 情况(s6)); (启动-01(s1) :same-event 启动-01(s6)) ... (88 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; and :op1 浸-01; 浸-01; 浸-01 :ARG2 水; 水; 浸-01 :aspect process; and :op2 倾泻-01; 倾泻-01; 倾泻-01 :ARG1 山泥; 倾泻-01 :aspect process ... (7 more)
  you have, the gold does not: 出现-01 :ARG0 地方; 地方; 地方 :quant 多; and :op1 水浸; 水浸; and :op2 倾泻-00; 倾泻-00; 倾泻-00 :ARG1 山泥; 倾泻-00 :aspect performance; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1 ... (1 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵 ... (12 more)
  you have, the gold does not: and :op1 影响-01; 云带 :mod 残留; 云带 :source natural-disaster; name :op1 "海葵"; natural-disaster :mod 风暴; 影响-01 :ARG1 city; and :op2 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 区; 区 :mod 各; city :part 区; 降-03 :mod 普遍 ... (7 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state; identity-91 :ARG2 重灾区; 重灾区; 重灾区 :mod 另; 另; 重灾区 :quant 1; 重灾区 :unit 个; 个 ... (14 more)
  you have, the gold does not: and :op1 identity-91; building :mod 邻近; identity-91 :ARG2 地区; 地区; 地区 :mod 重灾; 地区 :mod 另; 地区 :quant 1; 地区 :unit 个; and :op2 淹没-01; 淹没-01 :ARG0 洪水; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01 ... (2 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有; 所有 :mod 几乎; 几乎; and :place city; temporal-quantity :quant "数"; 小时; 暂停-01 :mod 都; 都 ... (13 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :quant 所有; 服务 :mod and; and; 服务 :possessor city; 暂停-01 :mod 几乎; temporal-quantity :quant 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; and :op3 关闭-01; 关闭-01 :ARG1 station; station ... (2 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 气象; 警告; 暴雨; 黄色; 红色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; have-degree-91; have-degree-91 :ARG2 高; 高 ... (13 more)
  you have, the gold does not: organization :mod 气象机构; 黑色 :mod 最高; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :duration more-than; more-than; more-than :op1 temporal-quantity; temporal-quantity; temporal-quantity :unit 小时; 维持-01 :mod 一共; 维持-01 :aspect performance
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 极端; 又; and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 全; and :op2 上班-01; 上班族 :mod 大部分; 大部分; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1 ... (30 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; and :op2 停课-01; 学校 :quant 所有; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; and :snt2 指-02; government-organization :mod 公立; and :op1 受伤-01; 受伤-01 :ARG0 person; person; person :quant 110; person :unit 人 ... (13 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91 ... (14 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 录得-01 :temporal 至; 至; 至 :op1 date-entity; date-entity :weekday 4; date-entity :time 11h00m ... (13 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 同样; 出入口 :part station; station :name name; name :op1 "深圳"; name :op2 "火车站"; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district ... (27 more)
  you have, the gold does not: 影响-01 :mod 一河之隔; station :part 出入口; station :mod 深圳; station :place city-district; 遭遇-01 :ARG1 水浸; 水浸; and :op3 困-01; 困-01 :ARG1 person; person; person :quant 100; person :mod 约; 困-01 :ARG2 station; 困-01 :aspect performance; and :op4 停驶-00 ... (5 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 毫米; 降雨量 :duration 小时; 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; exist-91 :ARG2 纪录 ... (3 more)
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 地方; 地方; 地方 :mod 当地; 地方 :mod 同样; 创下-01 :ARG1 新高; 新高 ... (5 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 小时; 表示-01 :temporal date-entity; date-entity :weekday 星期五; 星期五; date-entity :dayperiod 午夜
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect performance; 开始-01 :temporal date-entity; 开始-01 :aspect performance; 表示-01 :temporal 午夜; 午夜 :op1 date-entity; date-entity :weekday 5; 加大-01 :ARG0 city; 流量 :mod 排洪
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 00h00m; 排洪-01 :aspect activity; 23h44m; 指-02 :ARG1 and; and; and :op1 接获-01; 接获-01 :temporal 提早-01; 提早-01; 提早-01 :ARG2 temporal-quantity; 分钟; and :op2 联络-01; 各; 联络-01 :ARG2 准备-02; 准备-02 ... (25 more)
  you have, the gold does not: 排洪-01 :aspect performance; 指-02 :ARG1 接获-01; 接获-01 :extent temporal-quantity; 接获-01 :mod 提早; 指-02 :aspect performance; and :op3 联络-01; and :op4 准备-01; 准备-01; 准备-01 :ARG0 government-organization; 准备-01 :aspect performance; and :op5 表示-01; 表示-01 :ARG1 关系-00; 关系-00; 关系-00 :polarity - ... (5 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 年; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 如此; rate-entity-91 :ARG3 temporal-quantity ... (21 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 概率; 概率 :quant 0.002; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; 达到-01 :aspect performance; and :op3 应对-01 ... (5 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场 ... (64 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 雨势; have-mod-91 :ARG2 大; 大; 大 :degree intensifier; 大 :mod 非常; and :op2 identity-91 ... (30 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: 启动-01 :ARG1 状况; 状况; 状况 :mod 极端; 极端; 清晨; 05h30m; and :op2 but-91; but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 所有 ... (69 more)
  you have, the gold does not: 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; and :op3 呼吁-01; 情况 :mod 台风; 参考-01 :ARG2 安排-01; 安排-01 :ARG1 工作; 工作; 工作 :mod 弹性; 呼吁-01 :mod 只 ... (25 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯; 短讯 :mod 紧急; 紧急; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; 港元; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person ... (26 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :extent monetary-quantity; monetary-quantity :quant 150000000; 使用-01 :temporal 期间; 期间; 期间 :op1 暴雨; 说-01 :ARG0 person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副 ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 浸-01(s1)); (author :full-affirmative 倾泻-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (author :full-affirmative 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)) ... (136 more)
  you have, the gold does not: (重创-01(s1) :overlap 倾泻-00(s1)); (重创-01(s1) :overlap 启动-01(s1)); (重创-01(s1) :overlap 形容-03(s1)); (形容-03(s1) :overlap 遇-01(s1)); (author :full-affirmative 倾泻-00(s1)); (document-creation-time :before 影响-01(s2)); (影响-01(s2) :overlap 降-03(s2)); (影响-01(s2) :overlap 涌入-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 降-03(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (淹没-01(s3) :overlap identity-91(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (暂停-01(s4) :overlap 关闭-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 上班-01(s6)); (启动-01(s6) :overlap 指-02(s6)); (指-02(s6) :overlap 受伤-01(s6)); (受伤-01(s6) :overlap 送院-00(s6)); (受伤-01(s6) :overlap 严重-00(s6)) ... (55 more)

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
(s1x / and
    :op1 (s1i / identity-91
        :ARG1 (s1w / 内战
            :mod (s1c / country :name (s1n / name :op1 "缅甸"))
            :temporal (s1z / 至今 :op1 (s1d / date-entity :year 2021))
            :ARG1-of (s1c2 / 称-01
                :mod 也
                :ARG2 (s1o / and
                    :op1 (s1r / 革命 :mod 春季 :mod s1c)
                    :op2 (s1b2 / 保卫战 :mod 人民))
                :aspect state))
        :ARG2 (s1w2 / 内战
            :quant 1 :unit 场 :mod 持续
            :ARG0-of (s1b / 伴随-01
                :ARG1 (s1u / 内乱 :mod s1c :mod 长期)
                :aspect state))
        :aspect state)
    :op2 (s1up / 升级-02
        :ARG1 s1u
        :mod 大幅
        :cause (s1o3 / and
            :op1 (s1cp / 政变-00 :mod 军事 :temporal (s1d2 / date-entity :year 2021) :aspect performance)
            :op2 (s1rp / 镇压-01
                :ARG1 (s1ag / 活动 :mod 抗议 :topic (s1cp2 / 政变-00 :mod 反 :aspect performance))
                :mod 暴力
                :temporal (s1sh / 随后)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2x / and
    :op1 (s2s / 不战而降-01
        :ARG0 (s2sol / 士兵 :quant 数千 :unit 名)
        :temporal (s2z / 截至 :op1 (s2d / date-entity :year 2024 :month 2))
        :aspect performance)
    :op2 (s2i / include-91
        :ARG1 (s2g / 将军 :quant 6 :unit 名)
        :ARG2 (s2m / military
            :name (s2n / name :op1 "缅甸" :op2 "国防军")
            :mod (s2r / 政权 :refer-number singular))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3w / 写-01
    :ARG0 (s3o / 观察家 :quant 1 :unit 群)
    :ARG1 (s3and / and
        :op1 (s3q / 强大-01
            :ARG0 (s3j / 军队 :possessor (s3mj / military :name (s3n / name :op1 "缅军")))
            :mod 仍然
            :aspect state)
        :op2 (s3e / have-mod-91 :ARG1 s3j :ARG2 精良 :aspect state)
        :op3 (s3h / have-91
            :ARG1 s3j
            :ARG2 (s3ally / and
                :op1 (s3ll / 盟友 :mod 外部)
                :op2 (s3res / 资源 :mod 经济))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 估计-01
    :ARG0 (u / international-organization :name (n / name :op1 "联合国"))
    :ARG1 (s4a / and
        :op1 (s4h / have-91
            :ARG1 (s4c / country :name (s4cn / name :op1 "缅甸"))
            :ARG2 (s4p / 人
                :quant 1760万
                :ARG0-of (s4nd / 需要-01
                    :ARG1 (s4hh / 援助-01 :mod 人道 :aspect state)
                    :aspect state))
            :temporal (s4yl / 以来 :op1 (s4dd / date-entity :year 2021 :month 2))
            :aspect state)
        :op2 (s4l / 流离失所-00
            :ARG1 (s4p2 / 人 :quant 160万)
            :place (s4in / 境内)
            :aspect state)
        :op3 (s4d / 摧毁-01
            :ARG1 (s4b / 建筑 :quant (s4mt / more-than :op1 55000) :unit 座 :mod 民用)
            :aspect performance))
    :temporal (s4z / 截至 :op1 (s4date / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (u5 / international-organization
        :name (n5 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
    :ARG1 (s5e / 逃-01
        :ARG0 (p5 / 人 :quant (m5 / more-than :op1 40000))
        :ARG2 (s5n / 邻国 :example (s5and / and
            :op1 (c5a / country :name (n5a / name :op1 "孟加拉"))
            :op2 (c5b / country :name (n5b / name :op1 "印度"))
            :op3 (c5c / country :name (n5c / name :op1 "泰国"))))
        :mod 已
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6k / 开始-01
        :ARG0 (s6o / 反对派)
        :ARG1 (s6u / 联合-03
            :ARG1 s6o
            :place (s6w / 周围 :op1 (s6g / 政府 :mod 民族 :mod 团结))
            :temporal (s6l / 里 :op1 (s6t / temporal-quantity
                :quant 几
                :unit 月
                :mod (s6h / 后 :op1 (s6c / 政变-00 :aspect performance))))
            :aspect performance)
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6att / 进攻-01 :ARG1 (j6 / 军政府) :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7r / 领土 :mod 大片 :mod 稀少)
    :temporal (s7z / 到 :op1 (s7d / date-entity :year 2022))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8g / 军政府)
        :place (s8pl / and
            :op1 (s8v / 村庄 :quant 许多)
            :op2 (s8t / 城镇))
        :aspect performance)
    :ARG1 (s8e / 驱逐-01
        :ARG1 (s8p / 人 :quant 数万)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 承认-01
    :ARG0 (s9per / person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9ro / have-org-role-91
            :ARG2 (s9org / government-organization
                :name (s9on / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9t / 主席)))
    :ARG1 (s9lost / 失去-01
        :ARG0 s9per
        :ARG1 (s9ctl / 控制-01
            :ARG1 (s9town / 镇区 :quant (s9mt / more-than :op1 (s9pct / percentage-entity :value 33.3)))
            :mod 稳定
            :aspect state)
        :aspect state)
    :temporal (s9j / 之际 :op1 (s9d / date-entity :year 2023 :month 2))
    :mod (s9an / 周年 :quant 2 :mod (s9cp / 政变-00 :aspect performance))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10o / 观察员 :mod 独立)
    :ARG1 (s10a / and
        :op1 (s10dg / have-degree-92
            :ARG1 (s10h / 高-01 :ARG0 (s10d / 数字 :mod 实际) :aspect state)
            :ARG2 多
            :aspect state)
        :op2 (s10ct / have-concession-91
            :ARG1 (s10c / 控制-01
                :ARG0 (s10mil / military :name (s10n / name :op1 "缅军"))
                :ARG1 (s10t / 镇区 :quant 72 :unit 个 :part-of (s10all / 镇区 :quant 330 :unit 个))
                :mod 只有
                :mod 仍
                :aspect state)
            :ARG2 (s10inc / include-91
                :ARG1 (s10c2 / 中心 :mod 人口 :mod 主要 :quant 所有)
                :ARG2 (s10z / 镇区 :mod 这些)
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11m / military :name (s11n / name :op1 "缅军"))
        :ARG1 (s11t / 领土
            :quant (s11l / less-than :op1 (s11p / percentage-entity :value 40))
            :possessor (s11g / 该国 :refer-number singular))
        :temporal (s11d / 截至 :op1 (s11dt / date-entity :year 2023 :month 10))
        :aspect state)
    :ARG2 (s11k / 坚称-01
        :ARG0 (s11they / 他们 :refer-person 3rd :refer-number plural)
        :ARG1 (s11c2 / 控制-01
            :ARG0 s11they
            :ARG1 (s11f / 乡镇
                :quant 三分之二
                :mod 约
                :part-of (s11z / 乡镇 :quant 330 :unit 个 :part-of s11g))
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12c / 占领-01
        :ARG0 (s12m / military :name (s12n / name :op1 "钦兰" :op2 "国防军"))
        :ARG1 (s12d / 地区
            :quant 大部分
            :part-of (s12st / state :name (s12sn / name :op1 "钦邦")))
        :temporal (s12t / 下半年 :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12l / and
            :op1 (s12cz / 地区 :mod 城市)
            :op2 (s12bd / 沿线 :mod 边境 :mod 印缅))
        :ARG2 (s12f / 分子 :quant 少数 :mod 顽固)
        :mod 仅
        :aspect state))

# ::snt 13
# sentence level graph:
(s13x / and
    :op1 (s13s / 开始-01
        :ARG0 (s13m / military :name (s13mn / name :op1 "缅军"))
        :ARG1 (s13y / 面临-01
            :ARG0 s13m
            :ARG1 (s13p / 问题 :mod 人力)
            :aspect state)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13h / have-mod-91
        :ARG1 (s13q / 情况 :topic (s13a / and
            :op1 (s13kx / 开小差-00)
            :op2 (s13lo / 低落-00 :ARG1 (s13sh / 士气))))
        :ARG2 (s13pu / 普遍 :degree intensifier :mod 极为)
        :aspect state)
    :op3 (s13f / 发动-01
        :ARG0 (s13and / and
            :op1 (s13pdf / military :name (s13pdfn / name :op1 "人民" :op2 "防卫军"))
            :op2 (s13tb / armed-organization :name (s13tbn / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13g / 攻势 :mod 大规模 :mod 叛军)
        :place (s13w / 西部 :part-of (s13gc / 该国 :refer-number singular))
        :temporal (s13cz / 恰逢 :op1 s13d)
        :aspect performance)
    :op4 (s13id / identity-91
        :ARG1 s13g
        :ARG2 (s13war / war :name (s13warn / name :op1 "1027" :op2 "行动"))
        :aspect state)
    :op5 (s13ov / 占领-01
        :ARG0 s13war
        :ARG1 (s13x2 / and
            :op1 (s13bs / 基地 :quant 80 :unit 个)
            :op2 (s13pst / 阵地 :quant 220 :unit 个 :mod 军政府)
            :op3 (s13ct / 城镇 :quant 几 :unit 个))
        :mod 成功
        :temporal (s13b / 之前 :op1 (s13dd / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 发生-01
        :ARG1 (s14fg / 反攻-01 :quant 一系列 :aspect performance)
        :temporal (s14t / and
            :op1 (date-entity :year 2023 :month 10)
            :op2 (date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s14i / include-91
        :ARG1 (s14and / and
            :op1 (s14w / war
                :name (s14wn / name :op1 "1111" :op2 "行动")
                :mod (s14sg / 围困-01
                    :ARG1 (s14c / city :name (s14cn / name :op1 "垒固") :mod 首府)
                    :aspect performance))
            :op2 (s14bf / 爆发-01
                :ARG0 (s14mil / 部队 :mod 军政府 :mod 反)
                :ARG1 (s14cf / 冲突)
                :place (s14pl / and
                    :op1 (s14ry / state :name (s14rn / name :op1 "若开"))
                    :op2 (s14bei / 北部 :part-of (s14qb / state :name (s14qn / name :op1 "钦" :op2 "邦"))))
                :mod 重新
                :aspect performance))
        :ARG2 s14fg
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15k / 夺取-01
        :ARG0 (s15m / 武装 :mod 军政府 :mod 反)
        :ARG1 (s15t / human-settlement
            :name (s15tn / name :op1 "高林")
            :mod 县级
            :part-of (s15r / local-region :name (s15rn / name :op1 "实皆")))
        :mod (s15q / 起 :op1 (s15w / war :name (s15wn / name :op1 "1027" :op2 "行动")))
        :temporal (s15x / 上旬 :year 2023 :month 11)
        :aspect performance)
    :op2 (s15o / 占领-01
        :ARG0 s15m
        :ARG1 (s15cit / city
            :name (s15cn / name :op1 "老街")
            :mod 首府
            :part-of (s15gk / local-region :name (s15gkn / name :op1 "果敢" :op2 "自治区")))
        :temporal (s15v / 上旬 :year 2024 :month 1)
        :aspect performance)
    :op3 (s15rc / 收复-01
        :ARG0 (s15jf / 部队 :mod 军政府)
        :ARG1 s15t
        :mod 后
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 继续-01
        :ARG1 (s16j / 进行-01 :ARG1 (s16w / war :name (s16wn / name :op1 "1027" :op2 "行动")) :aspect activity)
        :temporal (s16h / 后 :op1 (s16t / 停火-01
            :place (s16bei / 北部 :part-of (s16sh / state :name (s16shn / name :op1 "掸邦")))
            :aspect performance))
        :aspect activity)
    :op2 (s16lo / 落入-01
        :ARG0 (s16de / 地区 :example (s16mh / local-region :name (s16mhn / name :op1 "谬杭")))
        :ARG1 (s16hd / 手 :possessor (s16ka / military :name (s16kan / name :op1 "若开" :op2 "军部队")))
        :temporal (s16d / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1c2)
               (s1i :overlap s1b)
               (document-creation-time :before s1d2)
               (s1d2 :contained s1cp)
               (document-creation-time :before s1up)
               (s1up :overlap s1rp)
               (s1rp :overlap s1cp2)
               (document-creation-time :before s2d)
               (s2d :contained s2s)
               (s2s :overlap s2i)
               (document-creation-time :before s3w)
               (s3w :overlap s3q)
               (s3w :overlap s3e)
               (s3w :overlap s3h)
               (document-creation-time :before s4x)
               (s4x :overlap s4h)
               (s4h :overlap s4nd)
               (s4h :overlap s4l)
               (s4x :overlap s4d)
               (document-creation-time :before s4dd)
               (document-creation-time :before s4date)
               (s4date :contained s4x)
               (document-creation-time :before s5b)
               (s5b :overlap s5e)
               (document-creation-time :before s6k)
               (s6k :overlap s6u)
               (s6k :overlap s6f)
               (s6f :overlap s6att)
               (s6c :before s6u)
               (document-creation-time :before s7d)
               (s7d :contained s7c)
               (document-creation-time :before s8c)
               (s8c :overlap s8a)
               (s8c :overlap s8e)
               (document-creation-time :before s9x)
               (s9x :overlap s9lost)
               (s9lost :overlap s9ctl)
               (document-creation-time :before s9d)
               (s9d :contained s9x)
               (document-creation-time :overlap s10x)
               (s10x :overlap s10dg)
               (s10x :overlap s10ct)
               (document-creation-time :overlap s11h)
               (s11h :overlap s11c)
               (s11h :overlap s11k)
               (s11k :overlap s11c2)
               (document-creation-time :before s11dt)
               (s11dt :contained s11c)
               (document-creation-time :before s12c)
               (s12c :overlap s12e)
               (document-creation-time :before s12t)
               (s12t :contained s12c)
               (document-creation-time :before s13s)
               (s13s :overlap s13y)
               (document-creation-time :before s13d)
               (s13d :contained s13y)
               (s13s :overlap s13h)
               (s13s :overlap s13f)
               (s13f :overlap s13id)
               (document-creation-time :before s13dd)
               (s13dd :contained s13ov)
               (document-creation-time :before s14f)
               (s14f :overlap s14fg)
               (s14f :overlap s14i)
               (s14i :overlap s14sg)
               (s14i :overlap s14bf)
               (document-creation-time :before s15k)
               (s15k :overlap s15rc)
               (s15k :overlap s15o)
               (document-creation-time :before s15x)
               (s15x :contained s15k)
               (document-creation-time :before s15v)
               (s15v :contained s15o)
               (document-creation-time :before s16c)
               (s16c :overlap s16j)
               (s16c :before s16t)
               (document-creation-time :before s16d)
               (s16d :contained s16lo))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1c2)
            (author :full-affirmative s1b)
            (author :full-affirmative s1up)
            (author :full-affirmative s1rp)
            (author :full-affirmative s1cp)
            (author :full-affirmative s1cp2)
            (author :full-affirmative s2s)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3e)
            (author :full-affirmative s3h)
            (author :full-affirmative s4x)
            (author :full-affirmative s4h)
            (author :full-affirmative s4nd)
            (author :full-affirmative s4hh)
            (author :full-affirmative s4l)
            (author :full-affirmative s4d)
            (author :full-affirmative s5b)
            (author :full-affirmative s5e)
            (author :full-affirmative s6k)
            (author :full-affirmative s6u)
            (author :full-affirmative s6c)
            (author :full-affirmative s6f)
            (author :full-affirmative s6att)
            (author :full-affirmative s7c)
            (author :full-affirmative s8c)
            (author :full-affirmative s8a)
            (author :full-affirmative s8e)
            (author :full-affirmative s9x)
            (author :full-affirmative s9lost)
            (author :full-affirmative s9ctl)
            (author :full-affirmative s9cp)
            (author :full-affirmative s10x)
            (author :full-affirmative s10dg)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10ct)
            (author :full-affirmative s10c)
            (author :full-affirmative s10inc)
            (author :full-affirmative s11h)
            (author :full-affirmative s11c)
            (author :full-affirmative s11k)
            (author :full-affirmative s11c2)
            (author :full-affirmative s12c)
            (author :full-affirmative s12e)
            (author :full-affirmative s13s)
            (author :full-affirmative s13y)
            (author :full-affirmative s13h)
            (author :full-affirmative s13f)
            (author :full-affirmative s13id)
            (author :full-affirmative s13ov)
            (author :full-affirmative s14f)
            (author :full-affirmative s14fg)
            (author :full-affirmative s14i)
            (author :full-affirmative s14sg)
            (author :full-affirmative s14bf)
            (author :full-affirmative s15k)
            (author :full-affirmative s15rc)
            (author :full-affirmative s15o)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s16t)
            (author :full-affirmative s16lo))
    :coref ((s1c :same-entity s4c)
            (s4c :same-entity s11g)
            (s11g :same-entity s13gc)
            (u :same-entity u5)
            (s3mj :same-entity s10mil)
            (s10mil :same-entity s11m)
            (s11m :same-entity s13m)
            (j6 :same-entity s8g)
            (s6o :same-entity s7o)
            (s1cp :same-event s6c)
            (s6c :same-event s9cp)
            (s13war :same-event s15w)
            (s15w :same-event s16w)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / war
            :name (s1n / name :op1 "缅甸" :op2 "内战")
            :temporal (s1t / 至今 :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1a2 / and
            :op1 (s1g / 革命 :mod 缅甸 :mod 春季)
            :op2 (s1b / 保卫战 :mod 人民))
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w3 / war
            :mod 持续
            :quant 1
            :unit 场
            :ARG0-of (s1e / 伴随-01
                :ARG1 (s1i2 / 内乱
                    :place (s1c1 / country :name (s1n2 / name :op1 "缅甸"))
                    :mod 长期)
                :aspect state))
        :aspect state)
    :op3 (s1u / 升级-01
        :ARG0 s1i2
        :cause (s1z / and
            :op1 (s1p2 / 政变-01 :mod 军事 :temporal s1d)
            :op2 (s1mm / 镇压-01
                :ARG1 (s1ac / 抗议-01 :ARG1 s1p2 :aspect activity)
                :aspect performance))
        :mod 大幅
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2s / 不战而降-01
        :actor (s2t / 士兵 :quant 数千 :unit 名)
        :temporal (s2x / 截至 :op1 (s2d / date-entity :year 2024 :month 2))
        :aspect performance)
    :op2 (s2b / 包括-01
        :ARG0 s2t
        :ARG1 (s2g / 将军 :quant 6 :unit 名
            :part-of (s2m / military :name (s2n / name :op1 "缅甸" :op2 "国防军")))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家 :quant 1 :unit 群)
    :ARG1 (s3and / and
        :op1 (s3hm / have-mod-91
            :ARG1 (s3army / 军队
                :part-of (s3mil / military :name (s3n / name :op1 "缅军")))
            :ARG2 (s3st / and
                :op1 强大
                :op2 (s3eq / 装备-01 :ARG1 s3army :mod 精良 :aspect state))
            :aspect state)
        :op2 (s3hv / 拥有-01
            :ARG0 s3army
            :ARG1 (s3r / and
                :op1 (s3al / 盟友 :mod 外部)
                :op2 (s3res / 资源 :mod 经济))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4un / international-organization :name (s4un2 / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4h / have-91
            :ARG1 (s4c1 / country :name (s4n1 / name :op1 "缅甸"))
            :ARG2 (s4p1 / person :quant 1760万
                :ARG0-of (s4nd / 需要-01
                    :ARG1 (s4aid / 援助 :mod 人道)
                    :aspect state))
            :temporal (s4y / 以来 :op1 (s4c / 政变-01 :temporal (s4d2 / date-entity :year 2021 :month 2)))
            :aspect state)
        :op2 (s4ld / 流离失所-01
            :ARG0 (s4p2 / person :quant 160万)
            :place (s4in / 境内)
            :aspect state)
        :op3 (s4ds / 摧毁-01
            :ARG1 (s4b / 建筑 :quant (s4m / more-than :op1 55000) :unit 座 :mod 民用)
            :aspect performance))
    :temporal (s4x / 截至 :op1 (s4d / date-entity :year 2023 :month 3))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5s / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
    :ARG1 (s5e / 逃往-01
        :ARG0 (s5p / person :quant (s5m / more-than :op1 40000))
        :ARG1 (s5nb / 邻国 :example (s5and / and
            :op1 (s5c1 / country :name (s5n1 / name :op1 "孟加拉"))
            :op2 (s5c2 / country :name (s5n2 / name :op1 "印度"))
            :op3 (s5c3 / country :name (s5n3 / name :op1 "泰国"))))
        :mod 已
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6st / 开始-01
        :ARG0 (s6opp / 反对派)
        :ARG1 (s6lh / 联合-03
            :ARG1 s6opp
            :place (s6ar / 周围 :op1 (s6gg / 政府 :mod 民族 :mod 团结))
            :aspect activity)
        :temporal (s6h / 后 :op1 (s6c / 政变-01))
        :aspect performance)
    :op2 (s6fq / 发起-01
        :ARG0 s6opp
        :ARG1 (s6jq / 进攻-01
            :ARG0 s6opp
            :ARG1 (s6g2 / 政府 :mod 军))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7opp / 反对派)
    :ARG1 (s7t / 领土 :mod 大片 :mod 稀少)
    :temporal (s7dao / 到 :op1 (s7d / date-entity :year 2022))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG0 (s8at / 袭击-01
        :ARG0 (s8g / 政府 :mod 军)
        :place (s8v / and :op1 村庄 :op2 城镇 :quant 许多)
        :aspect performance)
    :ARG1 (s8dq / 驱逐-01
        :ARG1 (s8p / person :quant 数万)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9ch / 承认-01
    :ARG0 (s9m / person :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (have-org-role-92
            :ARG2 (s9o / government-organization
                :name (s9on / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)))
    :ARG1 (s9lost / 失去-01
        :ARG0 s9m
        :ARG1 (s9ctl / 控制-01
            :ARG0 s9m
            :ARG1 (s9t / 镇区 :quant (s9more / more-than :op1 三分之一))
            :mod 稳定
            :aspect state)
        :aspect performance)
    :temporal (s9zj / 之际 :op1 (s9d / date-entity :year 2023 :month 2))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10o / 指出-01
    :ARG0 (s10ob / 观察员 :mod 独立)
    :ARG1 (s10and / and
        :op1 (s10hd / have-degree-91
            :ARG1 (s10num / 数字 :mod 实际)
            :ARG2 高
            :ARG3 多
            :aspect state)
        :op2 (s10cp / have-concession-91
            :ARG1 (s10ctl / 控制-01
                :ARG0 (s10mil / military :name (s10mn / name :op1 "缅军"))
                :ARG1 (s10q / 镇区 :quant 72 :unit 个
                    :part-of (s10t / 镇区 :quant 330 :unit 个))
                :mod 只
                :mod 仍
                :aspect state)
            :ARG2 (s10inc / 包括-01
                :ARG0 s10t
                :ARG1 (s10ctr / 中心 :quant 所有 :mod 主要 :mod 人口)
                :aspect state)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11cp / have-concession-91
    :ARG1 (s11ctl1 / 控制-01
        :ARG0 (s11mil / military :name (s11mn / name :op1 "缅军"))
        :ARG1 (s11t / 领土
            :quant (s11les / less-than :op1 (s11pp / percentage-entity :value 40))
            :part-of (s11c / 该国 :refer-number singular))
        :temporal (s11x / 截至 :op1 (s11d / date-entity :year 2023 :month 10))
        :aspect state)
    :ARG2 (s11zc / 坚称-01
        :ARG0 (s11ta / 他们 :refer-person 3rd :refer-number plural)
        :ARG1 (s11ctl2 / 控制-01
            :ARG0 s11ta
            :ARG1 (s11q / 乡镇 :quant 三分之二 :mod 约
                :part-of (s11x2 / 乡镇 :quant 330 :unit 个 :part-of s11c))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12zh / 占领-01
        :ARG0 (s12mil / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12bang / state :name (s12sn / name :op1 "钦邦")))
        :ARG1 (s12dz / 地区 :quant 大部分 :part-of s12bang)
        :temporal (s12h / 下半年 :year 2023)
        :aspect performance)
    :op2 (s12ex / exist-91
        :ARG1 (s12and2 / and
            :op1 (s12city / 地区 :mod 城市)
            :op2 (s12yx / 沿线 :op1 (s12bj / 边境 :mod 印缅)))
        :ARG2 (s12fz / 分子 :quant 少数 :mod 顽固)
        :mod 仅
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13kc / 开始-01
        :ARG0 (s13mil / military :name (s13mn / name :op1 "缅军"))
        :ARG1 (s13mx / 面临-01
            :ARG0 s13mil
            :ARG1 (s13wt / 问题 :mod 人力)
            :aspect state)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13hm / have-mod-91
        :ARG1 (s13qk / 情况
            :mod (s13and2 / and
                :op1 (s13kx / 开小差-01 :aspect performance)
                :op2 (s13lq / 低落-01 :ARG1 (s13sq / 士气) :aspect state)))
        :ARG2 (s13pu / 普遍 :degree intensifier)
        :aspect state)
    :op3 (s13lh / 恰逢
        :op1 (s13fd / 发动-01
            :ARG0 (s13and3 / and
                :op1 (s13pdf / military :name (s13pdn / name :op1 "人民" :op2 "防卫军"))
                :op2 (s13ta / armed-organization
                    :name (s13tn / name :op1 "三兄弟" :op2 "联盟")))
            :ARG1 (s13gs / 攻势 :mod 叛军 :mod 大规模)
            :place (s13wst / 西部 :part-of (s13gov0 / 该国 :refer-number singular))
            :aspect performance))
    :op4 (s13idt / identity-91
        :ARG1 s13gs
        :ARG2 (s13w / war :name (s13wn / name :op1 "1027" :op2 "行动"))
        :aspect state)
    :op5 (s13zhan / 占领-01
        :ARG0 s13w
        :ARG1 (s13a3 / and
            :op1 (s13jd / 基地 :quant 80 :unit 个)
            :op2 (s13zd / 阵地 :quant 220 :unit 个
                :possessor (s13gv / 政府 :mod 军))
            :op3 (s13cz / 城镇 :quant 几 :unit 个))
        :temporal (s13zq / 之前 :op1 (s13d2 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14fa / 发生-01
        :ARG1 (s14fg / 反攻-01 :quant 一系列 :aspect performance)
        :temporal (s14and / and
            :op1 (s14d1 / date-entity :year 2023 :month 10)
            :op2 (s14d2 / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s14bh / 包括-01
        :ARG0 s14fg
        :ARG1 (s14w2 / war
            :name (s14wn / name :op1 "1111" :op2 "行动")
            :ARG0-of (s14wl / 围困-01
                :ARG1 (s14lg / city :name (s14ln / name :op1 "垒固") :mod 州 :mod 首府)
                :aspect performance))
        :aspect state)
    :op3 (s14bd / 爆发-01
        :ARG0 (s14bd2 / 部队 :mod 反 :mod (s14gg / 政府 :mod 军))
        :ARG1 (s14cf / 冲突)
        :place (s14and2 / and
            :op1 (s14rk / state :name (s14rn / name :op1 "若开" :op2 "邦"))
            :op2 (s14bn / 北部
                :part-of (s14qb / state :name (s14qn / name :op1 "钦" :op2 "邦"))))
        :mod 重新
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15sz / 夺取-01
        :ARG0 (s15wz / 武装 :mod 反 :mod (s15g / 政府 :mod 军))
        :ARG1 (s15gl / city :name (s15gn / name :op1 "高林") :mod 县级
            :part-of (s15sg / local-region :name (s15sn / name :op1 "实皆" :op2 "地区")))
        :temporal (s15sx / 上旬 :op1 (s15d3 / date-entity :year 2023 :month 11))
        :manner (s15zx / 之下
            :op1 (s15gs / 攻势
                :source (s15w / war :name (s15wn / name :op1 "1027" :op2 "行动"))))
        :aspect performance)
    :op2 (s15sh / 收复-01
        :ARG0 (s15g2 / 部队 :mod (s15g3 / 政府 :mod 军))
        :ARG1 s15gl
        :temporal (s15hh / 后)
        :aspect performance)
    :op3 (s15zb / 占领-01
        :ARG0 s15wz
        :ARG1 (s15lj / city :name (s15ljn / name :op1 "老街") :mod 首府
            :part-of (s15gg / territory :name (s15gn2 / name :op1 "果敢" :op2 "自治区")))
        :temporal (s15sx2 / 上旬 :op1 (s15d4 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16jx / 进行-02
        :ARG1 (s16w / war :name (s16wn / name :op1 "1027" :op2 "行动"))
        :mod 继续
        :temporal (s16hh / 后 :op1 (s16tg / 停火-01
            :ARG0 s16w
            :place (s16bj / 北部
                :part-of (s16sb / state :name (s16sn / name :op1 "掸邦")))
            :aspect performance))
        :aspect activity)
    :op2 (s16lr / 落入-01
        :ARG0 (s16dq / 地区 :example (s16mh / city :name (s16mn / name :op1 "谬杭")))
        :ARG1 (s16sh / 手 :possessor (s16bl / military :name (s16bln / name :op1 "若开" :op2 "军部队")))
        :temporal (s16d / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :contained s1p2)
        (s1u :before s1p2)
        (document-creation-time :overlap s1c)
        (s1c :overlap s1i)
        (s1i :overlap s1e)
        (s1u :overlap s1mm)
        (s1mm :overlap s1ac)
        (document-creation-time :before s2x)
        (s2x :before s2s)
        (s2x :overlap s2b)
        (document-creation-time :before s3w)
        (s3w :overlap s3hm)
        (s3w :overlap s3hv)
        (s3hm :overlap s3eq)
        (document-creation-time :before s4x)
        (s4x :overlap s4e)
        (s4e :overlap s4h)
        (s4e :overlap s4nd)
        (s4e :overlap s4ld)
        (s4e :overlap s4ds)
        (document-creation-time :before s4d2)
        (s4d2 :contained s4c)
        (document-creation-time :before s5s)
        (s5s :overlap s5e)
        (document-creation-time :before s6c)
        (s6st :before s6c)
        (s6st :overlap s6lh)
        (s6st :overlap s6fq)
        (s6fq :overlap s6jq)
        (document-creation-time :before s7dao)
        (s7dao :overlap s7k)
        (document-creation-time :before s8c)
        (s8c :overlap s8at)
        (s8c :overlap s8dq)
        (document-creation-time :before s9d)
        (s9d :contained s9ch)
        (s9ch :overlap s9lost)
        (s9lost :overlap s9ctl)
        (document-creation-time :before s10o)
        (s10o :overlap s10hd)
        (s10o :overlap s10ctl)
        (s10ctl :overlap s10inc)
        (document-creation-time :before s11x)
        (s11x :overlap s11ctl1)
        (s11ctl1 :overlap s11zc)
        (s11zc :overlap s11ctl2)
        (document-creation-time :before s12h)
        (s12h :contained s12zh)
        (s12zh :overlap s12ex)
        (document-creation-time :before s13d)
        (s13d :contained s13kc)
        (s13kc :overlap s13mx)
        (s13kc :overlap s13hm)
        (s13kc :overlap s13fd)
        (s13fd :overlap s13idt)
        (s13hm :overlap s13kx)
        (s13hm :overlap s13lq)
        (document-creation-time :before s13zq)
        (s13zq :before s13zhan)
        (document-creation-time :before s14d1)
        (s14d1 :contained s14fa)
        (document-creation-time :before s14d2)
        (s14d2 :contained s14fa)
        (s14fa :overlap s14fg)
        (s14fa :overlap s14bh)
        (s14fa :overlap s14wl)
        (s14fa :overlap s14bd)
        (document-creation-time :before s15sx)
        (s15sx :contained s15sz)
        (s15sz :before s15gs)
        (s15sh :before s15sz)
        (document-creation-time :before s15sx2)
        (s15sx2 :contained s15zb)
        (s15zb :before s15sz)
        (document-creation-time :before s16jx)
        (s16jx :before s16tg)
        (document-creation-time :before s16d)
        (s16d :contained s16lr))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1i)
        (author :full-affirmative s1e)
        (author :full-affirmative s1u)
        (author :full-affirmative s1p2)
        (author :full-affirmative s1mm)
        (author :full-affirmative s1ac)
        (author :full-affirmative s2s)
        (author :full-affirmative s2b)
        (author :full-affirmative s3w)
        (author :full-affirmative s3hm)
        (author :full-affirmative s3hv)
        (author :full-affirmative s3eq)
        (author :full-affirmative s4e)
        (author :full-affirmative s4h)
        (author :full-affirmative s4nd)
        (author :full-affirmative s4ld)
        (author :full-affirmative s4ds)
        (author :full-affirmative s4c)
        (author :full-affirmative s5s)
        (author :full-affirmative s5e)
        (author :full-affirmative s6st)
        (author :full-affirmative s6lh)
        (author :full-affirmative s6fq)
        (author :full-affirmative s6jq)
        (author :full-affirmative s6c)
        (author :full-affirmative s7k)
        (author :full-affirmative s8c)
        (author :full-affirmative s8at)
        (author :full-affirmative s8dq)
        (author :full-affirmative s9ch)
        (author :full-affirmative s9lost)
        (author :full-affirmative s9ctl)
        (author :full-affirmative s10o)
        (author :neutral-affirmative s10hd)
        (author :full-affirmative s10ctl)
        (author :full-affirmative s10inc)
        (author :full-affirmative s11ctl1)
        (author :full-affirmative s11zc)
        (author :full-affirmative s11ctl2)
        (author :full-affirmative s12zh)
        (author :full-affirmative s12ex)
        (author :full-affirmative s13kc)
        (author :full-affirmative s13mx)
        (author :full-affirmative s13hm)
        (author :full-affirmative s13fd)
        (author :full-affirmative s13idt)
        (author :full-affirmative s13kx)
        (author :full-affirmative s13lq)
        (author :full-affirmative s13zhan)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14fg)
        (author :full-affirmative s14bh)
        (author :full-affirmative s14wl)
        (author :full-affirmative s14bd)
        (author :full-affirmative s15sz)
        (author :full-affirmative s15sh)
        (author :full-affirmative s15zb)
        (author :full-affirmative s15gs)
        (author :full-affirmative s16jx)
        (author :full-affirmative s16tg)
        (author :full-affirmative s16lr))
    :coref ((s3mil :same-entity s10mil)
        (s10mil :same-entity s11mil)
        (s11mil :same-entity s13mil)
        (s11mil :same-entity s11ta)
        (s6opp :same-entity s7opp)
        (s1p2 :same-event s4c)
        (s4c :same-event s6c)
        (s6g2 :same-entity s8g)
        (s8g :same-entity s13gv)
        (s13gv :same-entity s14gg)
        (s14gg :same-entity s15g)
        (s13w :same-entity s15w)
        (s15w :same-entity s16w)
        (s5u :subset-of s4un)))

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
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; 称为-01; 称为-01 :ARG2 and; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :aspect state; 称为-01 :mod 也 ... (40 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 内战; 内战 :mod country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; 称-01 :ARG1 内战; 称-01; 称-01 :mod 也; 称-01 :ARG2 and; and :op1 革命; 革命; 革命 :mod 春季; 革命 :mod country ... (28 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and :op1 士兵; 名; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 政权 :mod 该; 该; 该 :refer-person 3rd; 该 :refer-number singular ... (4 more)
  you have, the gold does not: and :op1 不战而降-01; 不战而降-01 :ARG0 士兵; and :op2 include-91; include-91; include-91 :ARG1 将军; include-91 :ARG2 military; military; military :name name; military :mod 政权; 政权 :refer-number singular; include-91 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 写道-01; 写道-01 :ARG0 观察家; 群; 写道-01 :ARG1 and; and :op1 and; 军队 :part military; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; 仍然; and :op2 have-91 ... (6 more)
  you have, the gold does not: 写-01; 写-01 :ARG0 观察家; 写-01 :ARG1 and; 军队 :possessor military; 强大-01 :mod 仍然; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 军队; have-mod-91 :ARG2 精良; have-mod-91 :aspect state; and :op3 have-91; have-91 :ARG1 军队; have-91 :ARG2 and; 写-01 :aspect performance
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 人道; and :op2 流离失所-01; 流离失所-01; 流离失所-01 :ARG0 have-quant-91 ... (19 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 country; have-91 :ARG2 人; 人 :quant 1760万; 需要-01 :ARG0 人; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 援助-01 :aspect state; have-91 :temporal 以来; 以来; 以来 :op1 date-entity; have-91 :aspect state ... (10 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 表示-01 :ARG1 逃往-01; 逃往-01; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance; 逃往-01 :ARG1 邻国 ... (1 more)
  you have, the gold does not: 表示-01 :ARG1 逃-01; 逃-01; 逃-01 :ARG0 人; 人 :quant more-than; more-than; more-than :op1 40000; 逃-01 :ARG2 邻国; 逃-01 :mod 已; 逃-01 :aspect performance
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization; government-organization :name name; name; name :op1 "民族"; name :op2 "团结"; name :op3 "政府"; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity ... (9 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG0 反对派; 开始-01 :ARG1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 政府; 政府; 政府 :mod 民族; 政府 :mod 团结; 联合-03 :temporal 里; 里 :op1 temporal-quantity; temporal-quantity :unit 月 ... (6 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; 大片; but-91 :op2 稀少-01; 稀少-01; 人口 :ARG0 稀少-01; 人口; 控制-01 :aspect performance
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 稀少; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; and :quant 许多; 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 村庄 :quant 许多; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: 承认-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 稳定 ... (8 more)
  you have, the gold does not: 承认-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 person; 镇区 :quant more-than; more-than; more-than :op1 percentage-entity; percentage-entity; percentage-entity :value 33.3; 控制-01 :mod 稳定 ... (10 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 独立; and :op1 高-02; 高-02; 高-02 :ARG1 数字; 实际; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; and :op2 控制-01; 控制-01 :ARG0 缅军 ... (21 more)
  you have, the gold does not: and :op1 have-degree-92; have-degree-92; have-degree-92 :ARG1 高-01; 高-01; 高-01 :ARG0 数字; 高-01 :aspect state; have-degree-92 :ARG2 多; have-degree-92 :aspect state; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name ... (16 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 控制-01 :aspect performance; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02 ... (7 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :quant less-than; less-than; less-than :op1 percentage-entity; 领土 :possessor 该国; 控制-01 :aspect state; 坚称-01 :ARG0 他们; 他们; 他们 :refer-person 3rd; 他们 :refer-number plural ... (11 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; exist-91 :ARG1 分子; 顽固; 少数; exist-91 :place and; and :op1 城市; 城市; 城市 :mod 地区; and :op2 边境 ... (7 more)
  you have, the gold does not: state :part 地区; state; state :name name; name :op1 "钦邦"; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :mod 边境; 沿线 :mod 印缅; exist-91 :ARG2 分子
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 人力; 面临-01 :temporal date-entity; and :op2 普遍-01; 普遍-01; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; 情况 :mod and; and :op2 低落-01; 低落-01; 低落-01 :ARG0 士气; 普遍-01 :aspect state ... (26 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 military; 开始-01 :temporal date-entity; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 情况; 情况 :topic and; and :op2 低落-00; 低落-00; 低落-00 :ARG1 士气; have-mod-91 :ARG2 普遍; 普遍; 普遍 :degree intensifier; 普遍 :mod 极为 ... (16 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city ... (15 more)
  you have, the gold does not: and :op1 发生-01; 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :quant 一系列; 反攻-01 :aspect performance; 发生-01 :temporal and; and :op1 None; None; None :year 2023; None :month 10; and :op2 None; None :year 2023; None :month 11; and :op2 include-91 ... (17 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (30 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 军政府; 武装 :mod 反; 夺取-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; human-settlement :mod 县级; local-region :part human-settlement; local-region; local-region :name name; name :op1 "实皆"; 夺取-01 :mod 起; 起 ... (22 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name; 落入-01 :ARG1 military; 落入-01 :time date-entity
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 继续-01 :aspect activity; and :op2 落入-01; 地区 :example local-region; local-region; local-region :name name; 落入-01 :ARG1 手 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 称为-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :before 写道-01(s3)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (author :full-affirmative 写道-01(s3)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (author :full-affirmative 流离失所-01(s4)); (document-creation-time :before 逃往-01(s5)); (author :full-affirmative 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :before 指出-01(s10)) ... (23 more)
  you have, the gold does not: (identity-91(s1) :overlap 称-01(s1)); (identity-91(s1) :overlap 伴随-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 政变-00(s1)); (document-creation-time :before 升级-02(s1)); (升级-02(s1) :overlap 镇压-01(s1)); (镇压-01(s1) :overlap 政变-00(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 称-01(s1)); (author :full-affirmative 政变-00(s1)); (author :full-affirmative 政变-00(s1)); (u :same-entity u5); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 不战而降-01(s2)); (不战而降-01(s2) :overlap include-91(s2)); (author :full-affirmative include-91(s2)); (document-creation-time :before 写-01(s3)); (写-01(s3) :overlap 强大-01(s3)); (写-01(s3) :overlap have-mod-91(s3)); (写-01(s3) :overlap have-91(s3)); (author :full-affirmative 写-01(s3)); (author :full-affirmative have-mod-91(s3)); (author :full-affirmative have-91(s3)); (估计-01(s4) :overlap have-91(s4)); (have-91(s4) :overlap 需要-01(s4)); (have-91(s4) :overlap 流离失所-00(s4)); (估计-01(s4) :overlap 摧毁-01(s4)); (document-creation-time :before date-entity(s4)) ... (87 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :mod 也; 也; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; identity-91 :ARG2 内战; 内战; 持续-01 :ARG0 内战; 持续-01 ... (36 more)
  you have, the gold does not: and :op1 称为-01; war :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod 缅甸; 革命 :mod 春季; and :op2 保卫战; 保卫战; 保卫战 :mod 人民; and :op2 identity-91; identity-91 :ARG2 war; war ... (18 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and :op1 士兵; 名; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 政权; 政权 :mod 该; 该; 该 :refer-person 3rd ... (5 more)
  you have, the gold does not: and :op1 不战而降-01; 不战而降-01 :actor 士兵; and :op2 包括-01; 包括-01; 包括-01 :ARG0 士兵; 包括-01 :ARG1 将军; military :part 将军; military; military :name name; 包括-01 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 群; and :op1 and; and :op1 强大-01; 强大-01; 强大-01 :ARG0 军队; 军队 :part military; 强大-01 :aspect state; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; 仍然 ... (7 more)
  you have, the gold does not: and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 军队; military :part 军队; have-mod-91 :ARG2 and; and :op1 强大; and :op2 装备-01; 装备-01; 装备-01 :ARG1 军队; 装备-01 :mod 精良; 装备-01 :aspect state; have-mod-91 :aspect state; and :op2 拥有-01; 拥有-01 ... (3 more)
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 人; 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人; 人 ... (13 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 country; have-91 :ARG2 person; person; person :quant 1760万; 需要-01 :ARG0 person; have-91 :temporal 以来; 以来; 以来 :op1 政变-01; 政变-01 :temporal date-entity; have-91 :aspect state; 流离失所-01 :ARG0 person; person ... (6 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance
  you have, the gold does not: 逃往-01 :ARG0 person; person; person :quant more-than; more-than; more-than :op1 40000; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization; government-organization :name name; name; name :op1 "民族"; name :op2 "团结"; name :op3 "政府"; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity ... (13 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG0 反对派; 开始-01 :ARG1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 政府; 政府; 政府 :mod 民族; 政府 :mod 团结; 联合-03 :aspect activity; 开始-01 :temporal 后; and :op2 发起-01 ... (4 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; 大片; but-91 :op2 稀少-01; 稀少-01; 人口 :ARG0 稀少-01; 人口; 控制-01 :aspect performance
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 稀少; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :ARG0 军政府; 军政府; 村庄; 城镇; 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人; 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 袭击-01 :ARG0 政府; 政府; 政府 :mod 军; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 person; person; person :quant 数万
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: 承认-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 镇区 :quant 三分之一; 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance ... (10 more)
  you have, the gold does not: 承认-01 :ARG0 person; person; person :name name; None :ARG1 person; None; None :ARG2 government-organization; government-organization; government-organization :name name; None :ARG3 主席; 失去-01 :ARG0 person; 控制-01 :ARG0 person; 镇区 :quant more-than; more-than; more-than :op1 三分之一 ... (5 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 独立; and :op1 高-02; 高-02; 高-02 :ARG1 数字; 实际; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; and :op2 控制-01; 控制-01 :ARG0 缅军 ... (19 more)
  you have, the gold does not: and :op1 have-degree-91; have-degree-91; have-degree-91 :ARG1 数字; have-degree-91 :ARG2 高; have-degree-91 :ARG3 多; have-degree-91 :aspect state; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军" ... (9 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 控制-01 :aspect performance; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己; 坚称-01 :ARG1 控制-02 ... (8 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :quant less-than; less-than; less-than :op1 percentage-entity; 该国 :part 领土; 控制-01 :aspect state; 坚称-01 :ARG0 他们; 他们; 他们 :refer-person 3rd; 他们 :refer-number plural ... (11 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; exist-91 :ARG1 分子; 顽固; 少数; exist-91 :place and; and :op1 城市; 城市; 城市 :mod 地区; and :op2 边境 ... (6 more)
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; state :part 地区; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :op1 边境; 边境 :mod 印缅; exist-91 :ARG2 分子
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 人力; 面临-01 :temporal date-entity; and :op2 普遍-01; 普遍-01; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; and :op1 开小差-00; 开小差-00; 低落-01 :ARG0 士气; 普遍-01 :aspect state; and :temporal 恰逢 ... (24 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 military; 开始-01 :temporal date-entity; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 情况; and :op1 开小差-01; 开小差-01; 开小差-01 :aspect performance; 低落-01 :ARG1 士气; 低落-01 :aspect state; have-mod-91 :ARG2 普遍; 普遍; 普遍 :degree intensifier ... (15 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war; war :place city ... (14 more)
  you have, the gold does not: and :op1 发生-01; 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :quant 一系列; 反攻-01 :aspect performance; 发生-01 :temporal and; and :op1 date-entity; date-entity :month 10; and :op2 date-entity; date-entity; date-entity :year 2023; date-entity :month 11; and :op2 包括-01; 包括-01 ... (19 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (22 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反; 武装 :mod 政府; 政府; 政府 :mod 军; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; local-region :part city; local-region; local-region :name name; name :op1 "实皆" ... (26 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 继续-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county ... (3 more)
  you have, the gold does not: and; and :op1 进行-02; 进行-02; 进行-02 :ARG1 war; 进行-02 :mod 继续; 进行-02 :temporal 后; 停火-01 :ARG0 war; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 进行-02 :aspect activity; and :op2 落入-01 ... (8 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 强大-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)) ... (25 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 政变-01(s1)); (升级-01(s1) :before 政变-01(s1)); (document-creation-time :overlap 称为-01(s1)); (称为-01(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap 伴随-01(s1)); (升级-01(s1) :overlap 镇压-01(s1)); (镇压-01(s1) :overlap 抗议-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 抗议-01(s1)); (document-creation-time :before 截至(s2)); (截至(s2) :before 不战而降-01(s2)); (截至(s2) :overlap 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap have-mod-91(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (have-mod-91(s3) :overlap 装备-01(s3)); (author :full-affirmative have-mod-91(s3)); (author :full-affirmative 拥有-01(s3)); (author :full-affirmative 装备-01(s3)); (document-creation-time :before 截至(s4)); (截至(s4) :overlap 估计-01(s4)); (估计-01(s4) :overlap have-91(s4)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-01(s4)); (估计-01(s4) :overlap 摧毁-01(s4)); (document-creation-time :before date-entity(s4)) ... (88 more)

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
