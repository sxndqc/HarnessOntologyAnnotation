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
  - Write exactly ONE rooted graph per sentence line. If a line has several clauses or several sentences, wrap them under one root: `and`, `but-91`, `have-reason-91` and so on.
  - When a line holds two full sentences (split by 。), the gold writes `(x / and :snt1 (...) :snt2 (...))`, not `multi-sentence`.
- A second top-level graph, a comment line in the middle of a graph, or an unbalanced parenthesis makes the sentence fail, and can make the rest of the document fail too. A trailing clause (…，计划因此告吹; …，主要播放普通话节目) goes inside the root (`have-reason-91`, `and`, or `:ARG0-of` on the noun), never as a new graph after the first one is closed.
- Concepts never contain spaces. `1760 万`, `村庄 和 城镇`, `国家 行政 委员会`, `仅 有 少数 顽固分子` and `高 得 多` all broke the parse.
  - Write a coordination as `(a / and :op1 村庄 :op2 城镇)`.
  - Write a multi-word name as a named entity, one `:opN` per token.
  - Write a number with 万 as one token (`1760万`) or in digits (17600000).
- Use only roles that exist in the spec. Invented roles such as `:op-list`, `:quant-approx`, `:quant-of`, `:scope` break the scoring. Never use `:location` (write `:place`), `:poss` (write `:possessor`) or `:time` outside a date-entity. Exception: the gold uses `:end-state` for the result of 改组为/转型为 (below).
- Never put `:modal-strength` inside the sentence graphs. Modality goes only in the document-level `:modal` list.
- Clock times are never written with a colon. Write `(d / date-entity :time (t / 23h44m))`; 零时 is `00h00m`, 0时15分 is `00h15m`, 五时半 is `05h30m`. `:time 23:44` breaks the parse.
- Negation needs both: `:polarity -` on the event in the graph, AND `(author :full-negative event)` in the document level. Examples: 不被允许, 未能启播, 不设, 没有被使用, 无需上班 (write `上班-01 :polarity -`; do not add a 需要 node).
- Tokens: follow the given word segmentation. Each separately written token is its own concept; never glue tokens into one concept.
  - `贞孝 节烈 牌坊` is `牌坊 :mod 贞孝 :mod 节烈`, but the single token `贞孝节烈` stays one concept.
  - More cases from the gold:
    - `极端 情况` → `情况 :mod 极端`
    - `扶手 电梯` → `电梯 :mod 扶手`
    - `暴雨 警告 信号` → `信号 :mod 警告 :mod 暴雨`
    - `外部 盟友` → `盟友 :mod 外部`
    - `风俗 习惯` → `习惯 :mod 风俗`
  - Never write concepts like `五百年一遇`, `下暴雨`, `大幅提早`, `极端情况`.
  - A pattern like `五百 年 一 遇` is an event: `遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit 年)) :aspect habitual`.
- Names get one `:opN` per token as segmented: `加拿大 中文 电视 有限 公司` gives five ops, `新 时代` gives `:op1 "新" :op2 "时代"`. A single token such as 敏昂莱 stays one op; do not split it.
- Units and classifiers stay in Chinese:
  - A classifier is `:unit`, with the number as `:quant`: 一间收费电视台 → `电视台 :quant 1 :unit 间`.
  - More cases: 两条频道 `:unit 条`, 三套 `:unit 套`, 两项 `:unit 项`, 一座 `:unit 座`, 一位考生 `:unit 位`, 一个专业 `:unit 个`, 数千名士兵 `:quant 数千 :unit 名`.
  - Measure units are also the Chinese word: `temporal-quantity :quant 16 :unit 小时`, `:unit 毫米`, `:unit 年`, `:unit 分钟`, `:unit 港元`. Do not write hour, millimeter or dollar.
- Approximate and vague numbers stay as Chinese words in `:quant`: 数千, 数万, 几, 许多, 大量, 一些, 所有. But 大部分 is `:mod`: 大部分时段 → `时段 :mod 大部分`.
- Pronouns stay as concepts of the word itself with person and number: `(t / 他 :refer-person 3rd :refer-number singular)`, and the same for 其, 我, 我们. This holds even when the antecedent is in the same sentence (…考生，他直言…其压力: 他 and 其 are their own nodes). Do not replace them with a re-entrancy to the named person; link them by coreference instead. Demonstratives are `:mod` on the noun: 该台 → `(t / 台 :mod (g / 该))`, 此牌照 → `牌照 :mod 此`, 这座牌坊 → `牌坊 :mod 这`. Do not give them :refer-number.
- Named-entity types used in the gold:
  - TV broadcasters and business groups: `company`
  - CRTC, 礼部, 港府, 医管局, 竹篙湾检疫中心: `government-organization`
- Plain 政府 and 当局 are not named entities, and each keeps its own word: 当局 → `(x / 当局)`, 政府 → `(x / 政府)`. Never rewrite 当局 as 政府.
  - 天文台: `organization`
  - 联合国 and UNOCHA: `international-organization`
  - Armed groups such as 缅军, 钦兰国防军, 人民防卫军, 若开军部队: `military`
  - Named operations (1027行动, 1111行动) and named civil wars: `war`
  - 维基新闻: `newspaper`
  - DSE: `test` or `考试`
  - 香港中文大学, 中大, 城大: `university`
  - 圣诞, 元旦: `festival`
  - Named storms (海葵, 苏拉) and 黑雨: `natural-disaster`
  - 香港, 深圳: `city`
  - 罗湖: `city-district`
  - 中国, 美国, 缅甸, 孟加拉: `country`
  - 台湾, 中国大陆, 加东, 加西: `country-region`
  - 大温哥华地区: `local-region`
  - Malls and buildings: `building`
  - Channels and programs: `broadcast-program`
  - Named individuals: `individual-person`
  - Named products (连花清瘟胶囊): `product`
- Languages (普通话, 粤语, 中文, 韩语, 越南语…) are named entities `(l / language :name (n / name :op1 "普通话"))`. Attach them with `:medium`:
  - 以普通话广播 → `广播-01 :medium language`
  - 中文电视台 → `电视台 :medium language`
- Office holders: `person :ARG1-of (have-org-role-91 :ARG2 organization :ARG3 title)`. Examples: 政务司司长陈国基, 国家行政委员会主席敏昂莱. Write the label exactly `have-org-role-91`, NOT have-org-role-92, even though the spec lists -92: the gold always uses -91. ARG1 is the holder, ARG2 the organization, ARG3 the title, and the role node hangs off the person. Never use `:mod` for it, and never give it an ARG0.
- Relations:
  - Location of an entity is `:place`: 加拿大的电视台 → `电视台 :place country`. Administrative nesting is `:part-of`.
  - 原属X的牌照 → `牌照 :ARG0-of (属-02 :ARG1 X :mod 原)`.
  - "X 等 Y" (邻国如孟加拉、印度等; 谬杭等地区) → `Y :example X`.
- "X 是/为 (一间/一个) Y" equating copula: `identity-91` (ARG1 X, ARG2 Y). Never write `是-01` or `为-01`. Also identity-91: "最大股东为 X"; "主要服务语言为粤语和普通话" → `identity-91 :ARG1 (语言 :mod 主要 :medium-of 服务-01) :ARG2 (and …)`; "节目长度为一小时" → `identity-91 :ARG1 长度 :ARG2 (temporal-quantity …)`.
  - A thetic 有/在…有 (there are a few holdouts in…) is `exist-91` (ARG1 location, ARG2 theme). Possession (拥有, 只有X) is `have-91`.
- Temporal and prepositional words stay as concepts, with the time or event as `:op1`. Do not drop them into a bare date-entity.
  - `截至 2024年2月` → `:temporal (x / 截至 :op1 (date-entity :year 2024 :month 2))`
  - The same holds for 自…以来, 到 2022年, 直至 下午, 起, 恰逢, X 后 / X 前: `(h / 后 :op1 event-or-date)`.
  - 今日（4月21日） → `今日 :time (date-entity :month 4 :day 21)`.
  - 2023年下半年 → `(下半年 :year 2023)`.
  - Historical eras (清代, 明代, 古代…) are plain concepts.
- Chinese discourse connectives:
  - 但/但是/虽然…但: `but-91` (ARG1 first clause, ARG2 the 但 clause). Never use `and-contrast` or `contrast-91`.
  - 尽管 X, Y: `have-concession-91` (ARG1 Y, ARG2 X), or `:concession X` on Y.
- 因为/由于 (also when the sentence goes on with 所以): `have-cause-91` or `:cause`. Examples: 由于…看重…，所以…是奖励 and 因为…不同，所以…区分 are both have-cause-91.
- 因此/有见于, or 所以 with no 因为/由于 before it: `have-reason-91` (ARG1 result, ARG2 reason).
  - 于是 (and then): `consecutive`.
  - 除了 X 外，亦 Y: `subtract-91` (ARG1 Y, ARG2 X).
  - 只有…才 (only if): `have-condition-91`.
  - Plain lists of clauses: `and`.
- Verbs missing from PropBank (开考, 重考, 不战而降 and others): the gold writes `-01`, as in `开考-01`, `重考-01`, `不战而降-01`.
- Look the compound up first. If it is absent, split it into PropBank parts where natural: 启播 → `(启-01 :ARG0 station :ARG1 (播-01 :aspect habitual) :aspect performance)`, with the station on 启, not on 播. 批予 → `批-01 :ARG1 (予-01 …)`.
  - 获批 → `批-01` (the thing approved is ARG1). 迁至 → `迁至-01`. 售予 → `售-01`.
- Senses seen in the gold:
  - 追溯-02: ARG0 history, ARG1 origin
  - 限于-02: ARG0 thing limited, ARG1 range, ARG2 predicate. 限于-01 is for "范围限于".
  - 形容-03: ARG0 describer, ARG1 entity described, ARG2 what it is described as
  - 降-01 (降暴雨)
  - 落下-01
  - 升级-02
  - 控制-01
  - 承认-01
  - 获-01, 不同-01, 发展-05, 转型-01
- Aspect:
  - Recurring activities, like a station broadcasting or 担任主播 by turns, are `habitual`.
  - 计划-01 is `endeavor`, and the planned events under it are `process`.
  - One-time acts with a date are `performance`.
  - Ongoing actions (持续, 进行, 联合 over months) are `activity`.
  - States (needing, having, being severe, not liking) are `state`.
- Keep adverbs as concepts with `:mod`: 亦, 也, 又, 仍, 仍然, 再度, 重新, 曾, 遂, 分别, 一直, 主要, 只, 都, 已. Time words like 现时, 当时, 随后, 后来, 最后, 同时, 有时 go under `:temporal`. 每天播放两次 → `:frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit 天))`. 二度参加 → `:frequency 2`.
- Document-level temporal: every event needs a temporal parent. Do not use `past-reference` or `root :depends-on`; write no :depends-on triples at all.
  - Anchor each sentence's main event on DCT: `(document-creation-time :before e)` for a past event, `(document-creation-time :overlap e)` for a current state.
  - Chain the other events of the sentence to that main event with `:overlap`, `:before` or `:after`.
- A dated event gets `(date :overlap e)`, plus `(document-creation-time :before date)`.
- Do not use present-reference. Descriptive, generic and current statements (X 是 Y, X 为牌坊的一种, 一般为牌楼形式) are `(document-creation-time :overlap e)`.
- Document-level modal:
  - Give every event `(author :full-affirmative e)`. This includes events in quotes and in 表示, 说, 指, 计划, 申请 or 认为 clauses: the gold uses `author` as the conceiver there, not the speaker.
  - Negated events get `:full-negative`.
  - Events hedged with 可/可能/似乎 get `neutral-affirmative`.
  - 难以 Y gives Y `partial-negative`.
  - Name every event node in the list, including events inside nominal modifiers.
- Coref:
- Chain each repeated entity, earlier mention first: 该台 → the earlier 城市电视; 他/其 → the named person. Link each mention to the mention just before it (s1 → s2, s2 → s3 …), not every mention to the first one.
  - Mark a repeated event noun with `:same-event`.
  - Use `:subset-of` (member first) for one item of an earlier group.
  - Never put a `name` node in a coref triple; link the entity nodes.
- Use the token's own verb when PropBank has it; never substitute a synonym or a shorter verb: 批准 → 批准-01 (not 批-01), 改为 → 改为-01 (ARG1 thing changed, ARG2 changed to; not 改变-01), 购自 → 购自-01 (ARG2 source; not 购-01 or 购入), 来自 → 来自-01 (ARG0 entity, ARG1 source), 称为 → 称为-01 (ARG1 thing named, ARG2 name; not 称-01), 写道 → 写道-01 (not 写-01), 逃往 → 逃往-01 (ARG1 destination; not 逃-01).
- A bare event noun that refers back to an earlier event (申请 获批, 计划 告吹, 此 限制 取消) is a plain concept with no sense and no aspect: `(x / 申请)`. Link it to the earlier event with `:same-event`.
- Clock times use the 24-hour clock: 晚上11:30 / 当晚11:30 → 23h30m, 每晚7:30 → 19h30m.
- 必须, 才能 and 需要 do not lower modal strength. Events under them stay `full-affirmative` unless they are negated.
- Historical governments are not named entities. 北洋 政府 → `(g / 政府 :mod 北洋)`. The single token 国民政府 stays one concept: `(g / 国民政府)`.
- Every node, however small, needs its own variable: `(s4r / rate-entity-91 …)`, `(s4t / temporal-quantity …)`, `(s7d1 / date-entity :year 1980)`, `(s9h / have-org-role-91 …)`. A bare `(rate-entity-91 …)` or `(date-entity …)` becomes a None node and everything under it is lost.
- Adjectives used as predicates are events with their own PropBank sense and `:aspect state`, not have-mod-91. Examples: 压力很大 → `(大-01 :ARG0 压力)`; 情况严重 → `严重-01`; 极为普遍 → `普遍-01`; 强大/精良 → `强大-01`/`精良-01`; 程度很低 → `低-01`; 数字高得多 → `高-02`. 感到痛苦 / 让他痛苦 → `痛苦-01 :ARG0 person :ARG1 (cause)`. Keep have-mod-91 only where no such sense exists.
- Degree adverbs are the word itself under `:degree`: 十分 → `:degree (x / 十分)`, and the same for 极为, 更, 得多 and 一点. 非常 on a noun-headed property → `have-degree-92 :ARG2 非常`. Do not write `:degree intensifier`, and do not put these words under :mod.
- Modal and limiting verbs stay as `:mod` concepts on the event: 无法入读 → `入读-01 :mod 无法` (plus full-negative in the modal list); the same for 只能, 不得不, 可能 and 要. Do not drop them.
- With aspectual verbs (继续, 坚持, or an inchoative 开始 like 开始面临) the main verb is the head: 开始面临问题 → `(面临-01 … :ARG1-of (开始-01))`; 坚持温书 → `温书 :ARG1-of 坚持-01`. But when an agent starts doing an activity (城市电视开始播放…, 开始全国播放), 开始-01 is the head: `(开始-01 :ARG0 company :ARG1 (播放-01 :ARG0 company))`.
- 受 X 影响, Y: Y is the head and the influence is its cause: `(降-01 … :cause (影响-01 :ARG0 X))`. Do not make 影响-01 the root with Y as its ARG1.
- Superlatives and records: 最高 / 新高 / 最高级别 / 最大股东 / 最早 → `X :ARG1-of (have-degree-91 :ARG2 (高 / 大 / 早) :ARG3 (最))` (or `:ARG3 新`). Never write a single concept such as 最高, 最大, 最早 or 新高, as a concept or under :mod. 首次 → `:ord (ordinal-entity :value 1 :unit 次)`.
- Do not convert approximate or comparative numbers into more-than, less-than or percentage values. 4万多 → `:quant 4万多`; 超过三分之一 → `:quant (三分之一 :mod 超过)`; 超过55,000 → `:quant (55000 :mod 超过)`; 一亿五千万港元 → `:quant "一亿五千万"`.
- 水浸 (flooding) → `(x / 浸-01 :ARG2 (w / 水) :aspect process)`, not a single concept 水浸.
- Light verb 进行 + event noun (进行改组, 进行改革): drop 进行 and make the event noun the head, with 进行's subject as its argument: 两台进行改组 → `(改组-01 :ARG0 (台 :quant 2))`. Exception: when a degree word or negation is attached (并未真正进行关怀), keep `关怀-01 … :ARG1-of (进行-01)`.
- Change-into verbs: 改组为 X → `(改组-01 :ARG1 thing :end-state X)`, not 改为-01. 从 A 转型为 B → `(转型-01 :ARG0 entity :source A :end-state B)`, not 转型-03.
- More verb cases from the gold: 斥资 M 收购 Y → `(斥资-01 :ARG0 buyer :ARG1 (收购-01 :ARG1 Y) :ARG2 money)` (斥资 is the head, not a :mod). 表示无意放弃 X → `表示-01 :ARG1 (无意-01 :ARG0 Z :ARG1 (放弃-01 …))`, with no :polarity on 放弃. 简称 → `简称-01` (ARG1 the full name, ARG2 the short name).
- Parenthetical glosses: an abbreviation in brackets is a second named entity linked by identity-91: 加拿大视讯委员会（CRTC） → `(g / government-organization :name (n / name :op1 "加拿大" :op2 "视讯" :op3 "委员会") :ARG1-of (i / identity-91 :ARG2 (o / organization :name (n2 / name :op1 "CRTC"))))`. A kinship gloss 章建国（即章小蕙之父） → `章建国 :ARG1-of (have-rel-role-91 :ARG2 (章小蕙) :ARG3 (父))`.
- 以 X / 在 X 系统 as a means of broadcasting or receiving (以同一讯号播放, 以有线电视接收, 在宽带电视系统播放) is `:medium X`, not :instrument or :place. Alternatives listed with 、和 for the means of reception are `or`.
- Never write placeholders or guesses in a graph (`have-part-91?`, `X-of-placeholder`, `?`). If unsure, use the plainest valid form (`:mod`, `:possessor`). Variables use only ASCII letters and digits after s + number (`s28x`, never `s28现`).
- Coref also covers organizations and places that recur across sentences: chain every CRTC mention (and 当局 when it refers to CRTC), 卑诗省, 温哥华 and so on, each mention to the one before.

## Edits so far (most recent last)

- applied add: gold decomposes superlatives and first-time
- applied add: runs wrote more-than / 33.3% / 150000000 where the gold keeps the Chinese words
- applied modify: run 1 again shortened 称为/写道/逃往
- applied modify: runs reused the antecedent variable for 他/其 within a sentence
- applied add: gold writes this the same way three times in doc 4
- applied modify: both runs replaced 当局 with 政府; gold keeps 当局
- applied modify: runs used have-reason-91 for 由于/因为…所以; gold have-cause-91
- applied modify: limit have-reason-91 to sentences without 因为/由于
- applied modify: gold heads on 开始-01 with ARG0/ARG1 for agentive 开始播放 (doc1 s13, s20)
- applied add: run 1 headed on 进行-01; gold drops the light verb
- applied modify: gold uses :end-state; runs wrote :scope and :poss
- applied add: both runs used 改为-01 / 转型-03; gold 改组-01 / 转型-01 with :end-state
- applied add: runs made 收购 the head and turned 无意 into polarity
- applied modify: runs wrote 股东 :mod 最大; the rule only named 最高
- applied add: runs dropped the full name or the CRTC alias and the kinship gloss
- applied modify: runs wrote 服务-01 as the head or 为-01 for 为-copulas
- applied add: gold uses :medium for signals and systems; runs used :instrument
- applied modify: run 1 again wrote second root graphs in doc1 s16 and s22
- applied add: run 2 wrote placeholder concepts and a Chinese-character variable
- applied add: runs left the cross-sentence organization chains out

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
(s1b / but-91
    :ARG1 (s1an / and
        :op1 (s1kk / 开考-01
            :ARG1 (s1e / 考试
                :name (s1en / name :op1 "DSE")
                :mod (s1wp / 文凭 :mod (s1zx / 中学))
                :place (s1hk / city :name (s1hkn / name :op1 "香港")))
            :temporal (s1jr / 今日 :time (s1dt / date-entity :month 4 :day 21))
            :aspect performance)
        :op2 (s1a / 访问-01
            :ARG0 (s1wx / newspaper :name (s1wxn / name :op1 "维基" :op2 "新闻"))
            :ARG1 (s1p / and
                :op1 (s1k / 考生 :quant 1 :unit 位
                    :ARG0-of (s1cj / 参加-01
                        :ARG1 s1e
                        :frequency 2
                        :aspect performance))
                :op2 (s1wk / 维基人))
            :aspect performance)
        :op3 (s1zy / 直言-01
            :ARG0 (s1ta / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s1dd / 大-01
                :ARG0 (s1yl / 压力 :possessor (s1qi / 其 :refer-person 3rd :refer-number singular))
                :cause (s1cz / 重考-01 :ARG1 s1e :aspect performance)
                :aspect state)
            :aspect performance))
    :ARG2 (s1g / 坚定-01
        :ARG1 (s1mb / 目标 :possessor (s1qi2 / 其 :refer-person 3rd :refer-number singular)
            :purpose (s1ru / 考入-01
                :ARG0 s1qi2
                :ARG1 (s1uni / university :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                :aspect performance))
        :temporal (s1sz / 随着 :op1 (s1ts / 推移-01 :ARG0 (s1sj / 时间)))
        :mod (s1o / 只会)
        :mod (s1v / 愈发)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / person :name (s2an / name :op1 "阿耀"))
    :ARG2 (s2w / newspaper :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2sc / 失常-00
            :ARG1 (s2fh / 发挥-01 :ARG0 (s2k / 科 :quant 1 :unit 科))
            :place (s2ex / 考试 :name (s2exn / name :op1 "DSE") :temporal (s2ly / 去年))
            :aspect performance)
        :op2 (s2ry / 入读-01
            :ARG0 (s2ta1 / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s2zh / university :name (s2zhn / name :op1 "中大") :ARG1-of (s2hope / 希望-01 :ARG0 s2ta1))
            :mod 无法
            :aspect performance)
        :op3 (s2ry2 / 入读-01
            :ARG0 s2ta1
            :ARG1 (s2zy / 专业 :quant 1 :unit 个
                :place (s2cd / university :name (s2cdn / name :op1 "城大"))
                :ARG1-of (s2ik / 感兴趣-01
                    :ARG0 (s2ta2 / 他 :refer-person 3rd :refer-number singular)
                    :polarity -
                    :mod 并
                    :aspect state))
            :mod 只能
            :aspect performance)
        :op4 (s2tt / 痛苦-01
            :ARG0 (s2ta3 / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s2ci / 此)
            :degree (s2sh / 十分)
            :aspect state)
        :op5 (s2dx / 下定决心-01
            :ARG0 (s2ta4 / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s2and2 / and
                :op1 (s2tx / 退学-01 :ARG0 s2ta4 :aspect performance)
                :op2 (s2cx / 重考-01 :ARG0 s2ta4 :ARG1 s2ex :aspect performance))
            :temporal (s2hou / 后
                :op1 (s2rx / 入学-00 :ARG0 s2ta4 :aspect performance)
                :quant (s2mo / temporal-quantity :quant 1 :unit 月))
            :temporal (s2zh2 / 最后)
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3root / consecutive
    :op1 (s3bt / but-91
        :ARG1 (s3zy / 直言-01
            :ARG0 (s3a / person :name (s3an / name :op1 "阿耀"))
            :ARG1 (s3id / identity-91
                :ARG1 (s3zh / 这)
                :ARG2 (s3jd / 决定 :quant 1 :unit 个 :mod 痛苦))
            :aspect performance)
        :ARG2 (s3tk / 痛苦-01
            :ARG0 (s3ta / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s3dy / 读-01
                :ARG0 s3ta
                :ARG1 (s3zy2 / 专业 :ARG1-of (s3xh2 / 喜欢-01 :ARG0 s3ta :polarity - :aspect state))
                :place (s3sch / 学校 :ARG1-of (s3xh1 / 喜欢-01 :ARG0 s3ta :polarity - :aspect state))
                :aspect performance)
            :degree (s3geng / 更)
            :aspect state))
    :op2 (s3jr / 加入-01
        :ARG0 s3ta
        :ARG1 (s3dui / 队伍
            :mod (s3ks / 考生
                :ARG0-of (s3cj / 参加-01
                    :ARG1 (s3ex / 考试 :name (s3exn / name :op1 "DSE"))
                    :aspect performance)))
        :mod (s3cong / 重新)
        :temporal (s3yue / date-entity :month 10)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4and / and
    :op1 (s4t / 提到-01
        :ARG1 (s4r / 原因 :mod (s4jc / 坚持-01 :ARG0 (s4a / person :name (s4an / name :op1 "阿耀")) :aspect activity))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4a
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4mm / 人 :quant 许多
                    :mod (s4or / or :op1 (s4tx / 同学) :op2 (s4fr / 朋友)))
                :ARG1 (s4en / and :op1 (s4en1 / 鼓励 :mod 莫大) :op2 (s4en2 / 支持))
                :ARG2 s4a
                :aspect performance)
            :ARG2 (s4f / 感到-01
                :ARG0 (s4lp / 老师 :quant 一些 :mod 中学)
                :ARG1 (s4bs / and
                    :op1 (s4cuo / 错愕-01 :ARG0 s4lp)
                    :op2 (s4bj / 不解-01 :ARG0 s4lp))
                :temporal (s4sh / 时 :op1 (s4ting / 听闻-01 :ARG0 s4lp :ARG1 (s4cs / 此事)))
                :aspect state))
        :aspect performance)
    :op3 (s4ds / 表示-01
        :ARG0 s4a
        :ARG1 (s4hc / have-condition-91
            :ARG1 (s4hao / 好玩-01 :ARG0 (s4yx / 游戏 :mod 人生 :mod 这) :aspect state)
            :ARG2 (s4hv / have-91 :ARG1 s4yx :ARG2 (s4dq / 大起大落) :mod 要 :aspect state))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5rx / 染疫-00
        :ARG0 (s5ta / person :name (s5an / name :op1 "阿耀"))
        :temporal (s5ye / 年底 :year 2022)
        :condition (s5zh / 震荡-01
            :ARG0 (s5yq / 疫情
                :mod (s5cov / medical-condition :name (s5cn / name :op1 "COVID-19"))
                :mod (s5fl / 反复))
            :aspect activity)
        :aspect performance)
    :op2 (s5dc / 渡过-01
        :ARG0 s5ta
        :ARG1 (s5sd / festival :name (s5sdn / name :op1 "圣诞"))
        :place (s5zj / government-organization :name (s5zjn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5wx / 温书-01
        :ARG0 s5ta
        :ARG1-of (s5ci / 坚持-01
            :ARG0 s5ta
            :mod (s5rr / 仍然)
            :condition (s5q / 情况
                :mod (s5o / 只有)
                :ARG1-of (s5h / have-91 :ARG2 (s5lh / product :name (s5lhn / name :op1 "连花清瘟" :op2 "胶囊"))))
            :aspect activity)
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5ta
        :temporal (s5qf / 前 :op1 (s5yd / festival :name (s5ydn / name :op1 "元旦")))
        :mod (s5bing / 并)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6lx / 落下-03
        :ARG0 (s6ta / 他 :refer-person 3rd :refer-number singular
            :ARG1-of (s6zu / 作为-01
                :ARG2 (s6ed / 编者 :mod (s6w / publication :name (s6wn / name :op1 "维基百科")))))
        :ARG1 (s6gz / 工作 :place s6w)
        :polarity -
        :mod 也
        :mod 一点
        :temporal (s6ts / 同时)
        :purpose (s6hu / 缓解-01 :ARG1 (s6ys / 压力) :aspect performance)
        :aspect performance)
    :op2 (s6cc / 完成-01
        :ARG0 s6ta
        :ARG1 (s6jh / 计划
            :mod (s6mu / 目标)
            :topic (s6zt / 专题 :mod (s6mg / country :name (s6mgn / name :op1 "美国"))))
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7wc / 完成-01
        :ARG0 (s7ta / person :name (s7tan / name :op1 "阿耀"))
        :ARG1 (s7aa / and
            :op1 (s7f1 / 分卷 :quant 所有 :mod 数学
                :part-of (s7e1 / 考试 :name (s7en1 / name :op1 "DSE"))
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷 :quant 所有 :mod 化学
                :part-of s7e1
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷 :quant 所有 :mod 英文
                :part-of s7e1
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7dao / 到 :op1 (s7m / date-entity :month 4))
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7ta
        :ARG1 (s7sx / 试题 :quant 大量 :mod 模拟)
        :mod (s7hai / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / person :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8p / 压力)
            :ARG2 (s8g / 坏事 :quant 1 :unit 件)
            :polarity -
            :temporal (s8yo / 有时)
            :mod (s8bg / 并)
            :aspect state)
        :ARG2 (s8t / have-condition-91
            :ARG1 (s8tui / 推动-01
                :ARG0 s8p
                :ARG1 (s8r / 人 :quant 1 :unit 个)
                :ARG2 (s8and / and
                    :op1 (s8fh / 发挥-01
                        :ARG0 s8r
                        :ARG1 (s8li / 力 :possessor (s8ta / 他 :refer-person 3rd :refer-number singular) :mod 所有)
                        :aspect performance)
                    :op2 (s8bp / 爆发-01
                        :ARG0 s8r
                        :ARG1 (s8xy / 小宇宙 :possessor (s8ta2 / 他 :refer-person 3rd :refer-number singular))
                        :aspect performance))
                :mod (s8hui / 会)
                :aspect performance)
            :ARG2 s8p)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
        (s1dt :overlap s1kk)
        (document-creation-time :before s1a)
        (s1a :overlap s1zy)
        (s1a :before s1cj)
        (s1zy :overlap s1dd)
        (s1dd :overlap s1cz)
        (document-creation-time :overlap s1g)
        (s1g :overlap s1ru)
        (s1g :overlap s1ts)
        (document-creation-time :before s2b)
        (document-creation-time :before s2ly)
        (s2ly :overlap s2sc)
        (s2b :before s2sc)
        (s2sc :overlap s2fh)
        (s2b :overlap s2ry)
        (s2b :overlap s2ry2)
        (s2b :overlap s2hope)
        (s2b :overlap s2ik)
        (s2b :overlap s2tt)
        (s2b :before s2rx)
        (s2dx :before s2rx)
        (s2dx :overlap s2tx)
        (s2dx :overlap s2cx)
        (document-creation-time :before s3zy)
        (s3zy :overlap s3id)
        (s3zy :overlap s3tk)
        (s3tk :overlap s3dy)
        (s3dy :overlap s3xh1)
        (s3dy :overlap s3xh2)
        (s3jr :before s3zy)
        (s3jr :overlap s3cj)
        (document-creation-time :before s3yue)
        (s3yue :overlap s3jr)
        (document-creation-time :before s4b)
        (s4b :overlap s4t)
        (s4b :overlap s4jc)
        (s4b :overlap s4g)
        (s4g :overlap s4f)
        (s4f :overlap s4cuo)
        (s4f :overlap s4bj)
        (s4f :overlap s4ting)
        (s4b :overlap s4ds)
        (s4ds :overlap s4hao)
        (s4hao :overlap s4hv)
        (document-creation-time :before s5ye)
        (s5ye :overlap s5rx)
        (document-creation-time :before s5rx)
        (s5rx :overlap s5zh)
        (s5rx :overlap s5dc)
        (s5rx :overlap s5ci)
        (s5ci :overlap s5wx)
        (s5rx :overlap s5kf)
        (document-creation-time :before s5yd)
        (s5yd :overlap s5kf)
        (document-creation-time :before s5sd)
        (s5sd :overlap s5dc)
        (document-creation-time :before s6cc)
        (s6cc :overlap s6lx)
        (s6lx :overlap s6hu)
        (s6lx :overlap s6ts)
        (s6cc :overlap s6zu)
        (document-creation-time :before s7wc)
        (s7wc :overlap s7zz)
        (document-creation-time :before s7m)
        (s7m :overlap s7wc)
        (document-creation-time :before s7i1)
        (document-creation-time :before s7i2)
        (document-creation-time :before s7i3)
        (document-creation-time :before s8b)
        (document-creation-time :overlap s8i)
        (s8i :overlap s8tui)
        (s8tui :overlap s8fh)
        (s8tui :overlap s8bp)
        (document-creation-time :overlap s8yo))
    :modal ((root :modal author)
        (author :full-affirmative s1kk)
        (author :full-affirmative s1a)
        (author :full-affirmative s1zy)
        (author :full-affirmative s1dd)
        (author :full-affirmative s1cz)
        (author :full-affirmative s1cj)
        (author :full-affirmative s1g)
        (author :full-affirmative s1ru)
        (author :full-affirmative s1ts)
        (author :full-affirmative s2b)
        (author :full-affirmative s2sc)
        (author :full-affirmative s2fh)
        (author :full-negative s2ry)
        (author :full-affirmative s2ry2)
        (author :full-negative s2ik)
        (author :full-affirmative s2hope)
        (author :full-affirmative s2tt)
        (author :full-affirmative s2rx)
        (author :full-affirmative s2dx)
        (author :full-affirmative s2tx)
        (author :full-affirmative s2cx)
        (author :full-affirmative s3zy)
        (author :full-affirmative s3id)
        (author :full-affirmative s3tk)
        (author :full-affirmative s3dy)
        (author :full-negative s3xh1)
        (author :full-negative s3xh2)
        (author :full-affirmative s3jr)
        (author :full-affirmative s3cj)
        (author :full-affirmative s4t)
        (author :full-affirmative s4jc)
        (author :full-affirmative s4b)
        (author :full-affirmative s4g)
        (author :full-affirmative s4f)
        (author :full-affirmative s4cuo)
        (author :full-affirmative s4bj)
        (author :full-affirmative s4ting)
        (author :full-affirmative s4ds)
        (author :full-affirmative s4hao)
        (author :full-affirmative s4hv)
        (author :full-affirmative s5rx)
        (author :full-affirmative s5zh)
        (author :full-affirmative s5dc)
        (author :full-affirmative s5ci)
        (author :full-affirmative s5wx)
        (author :full-affirmative s5kf)
        (author :full-negative s6lx)
        (author :full-affirmative s6hu)
        (author :full-affirmative s6zu)
        (author :full-affirmative s6cc)
        (author :full-affirmative s7wc)
        (author :full-affirmative s7zz)
        (author :full-affirmative s8b)
        (author :full-negative s8i)
        (author :full-affirmative s8tui)
        (author :full-affirmative s8fh)
        (author :full-affirmative s8bp))
    :coref ((s1p :same-entity s1ta)
        (s1ta :same-entity s1qi)
        (s1qi :same-entity s1qi2)
        (s1qi2 :same-entity s2a)
        (s2a :same-entity s2ta1)
        (s2ta1 :same-entity s2ta2)
        (s2ta2 :same-entity s2ta3)
        (s2ta3 :same-entity s2ta4)
        (s2ta4 :same-entity s3a)
        (s3a :same-entity s3ta)
        (s3ta :same-entity s4a)
        (s4a :same-entity s5ta)
        (s5ta :same-entity s6ta)
        (s6ta :same-entity s7ta)
        (s7ta :same-entity s8a)
        (s8r :same-entity s8ta)
        (s8ta :same-entity s8ta2)
        (s1e :same-entity s2ex)
        (s2ex :same-entity s3ex)
        (s1uni :same-entity s2zh)
        (s1wx :same-entity s2w)
        (s2w :same-entity s8w)
        (s1yl :same-entity s8p)
        (s1cz :same-event s2cx))))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1b / but-91
    :ARG1 (s1a / and
        :op1 (s1k / 开考-01
            :ARG1 (s1e / test
                :name (s1en / name :op1 "DSE"))
            :temporal (s1jt / 今日
                :op1 (s1dt / date-entity :month 4 :day 21))
            :aspect performance)
        :op2 (s1v / 访问-01
            :ARG0 (s1w / newspaper
                :name (s1wn / name :op1 "维基" :op2 "新闻"))
            :ARG1 (s1p / 考生
                :quant 1
                :unit 位
                :mod (s1wk / 维基人)
                :ARG0-of (s1c / 参加-01
                    :ARG1 s1e
                    :frequency 2
                    :aspect performance))
            :aspect performance)
        :op3 (s1z / 直言-01
            :ARG0 (s1h / 他
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s1d / 大-01
                :ARG0 (s1y / 压力
                    :possessor (s1q / 其
                        :refer-person 3rd
                        :refer-number singular))
                :cause (s1r / 重考-01
                    :ARG0 s1h
                    :ARG1 s1e
                    :aspect performance)
                :degree (s1dg / 很)
                :aspect state)
            :aspect performance))
    :ARG2 (s1g / 坚定-01
        :ARG1 (s1m / 目标
            :possessor (s1q2 / 其
                :refer-person 3rd
                :refer-number singular)
            :purpose (s1k2 / 考入-01
                :ARG0 s1q2
                :ARG1 (s1u / university
                    :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                :aspect performance))
        :temporal (s1ts / 随着
            :op1 (s1tui / 推移-01
                :ARG0 (s1t / 时间)
                :aspect process))
        :mod 只会
        :mod 愈发
        :aspect state))

# ::snt 2
# sentence level graph:
(s2t / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2an / name :op1 "阿耀")
        :mod (s2hm / 化名))
    :ARG2 (s2w / newspaper
        :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2and / and
        :op1 (s2f / 发挥-01
            :ARG0 (s2h / 他
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s2k / 科
                :quant 1
                :unit 科)
            :manner (s2sc / 失常-01
                :aspect state)
            :place (s2e / test
                :name (s2en / name :op1 "DSE")
                :temporal (s2y / 去年))
            :aspect performance)
        :op2 (s2ru / 入读-01
            :ARG0 s2h
            :ARG1 (s2zd / university
                :name (s2zdn / name :op1 "中大")
                :ARG1-of (s2xw / 希望-01
                    :ARG0 s2h))
            :mod 无法
            :aspect performance)
        :op3 (s2cn / 入读-01
            :ARG0 s2h
            :ARG1 (s2cd / university
                :name (s2cdn / name :op1 "城大")
                :part (s2m / 专业
                    :quant 1
                    :unit 个
                    :ARG1-of (s2gx / 感兴趣-01
                        :ARG0 s2h
                        :polarity -
                        :mod 并
                        :aspect state)))
            :mod 只能
            :aspect performance)
        :op4 (s2p / 痛苦-01
            :ARG0 s2h
            :cause (s2c / 此)
            :degree (s2sh / 十分)
            :aspect state)
        :op5 (s2j / 决心-01
            :ARG0 s2h
            :ARG1 (s2tx / and
                :op1 (s2tui / 退学-01
                    :ARG0 s2h
                    :aspect performance)
                :op2 (s2zc / 重考-01
                    :ARG0 s2h
                    :ARG1 (s2e2 / test
                        :name (s2en2 / name :op1 "DSE"))
                    :aspect performance))
            :temporal (s2zh / 最后
                :op1 (s2hou / 后
                    :op1 (s2ru2 / 入学-01
                        :ARG0 s2h
                        :aspect performance)
                    :mod (s2yue / temporal-quantity
                        :quant 1
                        :unit 月)))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3a / individual-person
            :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3zh / 这)
                :ARG2 (s3d / 决定
                    :quant 1
                    :unit 个
                    :mod 痛苦))
            :ARG2 (s3r / 让-01
                :ARG0 (s3rd / 读-01
                    :ARG0 (s3h / 他
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3lk2 / 喜欢-01
                            :ARG0 s3h
                            :polarity -
                            :aspect state))
                    :place (s3xx / 学校
                        :ARG1-of (s3lk / 喜欢-01
                            :ARG0 s3h
                            :polarity -
                            :aspect state))
                    :aspect performance)
                :ARG1 s3h
                :ARG2 (s3p / 痛苦-01
                    :ARG0 s3h
                    :degree (s3dg / 更)
                    :aspect state)
                :aspect performance))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3a
        :ARG1 (s3q3 / 队伍
            :mod (s3k / 考生
                :mod (s3e3 / test
                    :name (s3en / name :op1 "DSE"))))
        :mod 重新
        :temporal (s3dt / date-entity
            :month 10
            :ARG1-of (s3tui / 退-01
                :ARG1 (s3sq / 暑气)
                :polarity -
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4x / and
    :op1 (s4t / 提到-01
        :ARG1 (s4r / 原因
            :cause-of (s4j / 坚持-01
                :ARG0 (s4a / individual-person
                    :name (s4an / name :op1 "阿耀"))
                :aspect activity))
        :aspect performance)
    :op2 (s4bu / but-91
        :ARG1 (s4b / 表示-01
            :ARG0 s4a
            :ARG1 (s4g / 给-01
                :ARG0 (s4pl / person
                    :quant 许多
                    :mod (s4or / inclusive-disj
                        :op1 (s4tx / 同学
                            :place (s4cd / university
                                :name (s4cdn / name :op1 "城大")))
                        :op2 (s4fr / 朋友
                            :place (s4zd / university
                                :name (s4zdn / name :op1 "中大")))))
                :ARG1 (s4en / and
                    :op1 鼓励
                    :op2 支持
                    :mod 莫大)
                :ARG2 (s4h2 / 他
                    :refer-person 3rd
                    :refer-number singular)
                :aspect performance)
            :aspect performance)
        :ARG2 (s4ls / 感到-01
            :ARG0 (s4lao / 老师
                :quant 一些
                :mod (s4zx / 中学)
                :mod 时代)
            :ARG1 (s4ce / and
                :op1 (s4cuo / 错愕-01
                    :ARG0 s4lao
                    :aspect state)
                :op2 (s4bj / 不解-01
                    :ARG0 s4lao
                    :aspect state))
            :temporal (s4ting / 听闻-01
                :ARG0 s4lao
                :ARG1 (s4sh / 事
                    :mod 此)
                :aspect performance)
            :aspect performance))
    :op3 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4cond / have-condition-91
            :ARG1 (s4hp / 好玩-01
                :ARG0 (s4y / 游戏
                    :mod 人生
                    :mod 这)
                :quote s4b2
                :aspect state)
            :ARG2 (s4yo / 有-07
                :ARG0 s4y
                :ARG1 (s4dq / 大起大落)
                :mod 要
                :aspect state))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5and / and
    :temporal (s5xia / 下
        :op1 (s5zd / 震荡-01
            :ARG1 (s5yq / 疫情
                :mod (s5cv / disease
                    :name (s5cn / name :op1 "COVID-19")))
            :mod 反复
            :aspect activity))
    :op1 (s5r / 染疫-01
        :ARG1 (s5a / individual-person
            :name (s5an / name :op1 "阿耀"))
        :temporal (s5nd / 年底
            :year 2022)
        :aspect performance)
    :op2 (s5yd / 渡过-01
        :ARG0 s5a
        :ARG1 (s5sh / festival
            :name (s5sn / name :op1 "圣诞"))
        :place (s5zc / government-organization
            :name (s5zcn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod 不得不
        :aspect performance)
    :op3 (s5ww / 温书-01
        :ARG0 s5a
        :ARG1-of (s5j / 坚持-01
            :ARG0 s5a
            :mod 仍然
            :temporal (s5xia2 / 下
                :op1 (s5q / 情况
                    :mod 只有
                    :mod (s5lh / product
                        :name (s5lhn / name :op1 "连花清瘟" :op2 "胶囊"))))
            :aspect activity)
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5a
        :temporal (s5qian / 前
            :op1 (s5yd2 / festival
                :name (s5yd2n / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6lx / 落下-03
        :ARG0 (s6h / 他
            :refer-person 3rd
            :refer-number singular
            :mod (s6bj / 编者
                :mod (s6wk2 / publication
                    :name (s6wkn / name :op1 "维基百科"))))
        :ARG1 (s6gz / 工作
            :place s6wk2)
        :temporal (s6tm / 同时)
        :purpose (s6hu / 缓解-01
            :ARG1 (s6ya / 压力))
        :mod 也
        :degree (s6dg / 一点)
        :polarity -
        :aspect performance)
    :op2 (s6wc / 完成-01
        :ARG0 s6h
        :ARG1 (s6pl / 计划
            :mod (s6tg / 目标)
            :mod (s6zt / 专题
                :place (s6us / country
                    :name (s6usn / name :op1 "美国"))))
        :mod 成功
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7and / and
    :temporal (s7d / 到
        :op1 (s7mm / 初
            :op1 (s7m / date-entity :month 4)))
    :op1 (s7wc / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7an / name :op1 "阿耀"))
        :ARG1 (s7l / and
            :op1 (s7f1 / 分卷
                :mod 数学
                :mod (s7t / test
                    :name (s7tn / name :op1 "DSE"))
                :mod 所有
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod 化学
                :mod s7t
                :mod 所有
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod 英文
                :mod s7t
                :mod 所有
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7a
        :ARG1 (s7sx / 试题
            :quant 大量
            :mod 模拟)
        :mod 还
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8sp / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8bs / 事
                :quant 1
                :unit 件
                :mod 坏)
            :polarity -
            :temporal (s8yous / 有时))
        :ARG2 (s8c / have-condition-91
            :ARG1 (s8pu / 推动-01
                :ARG0 s8y
                :ARG1 (s8one / person
                    :quant 1
                    :unit 个)
                :ARG2 (s8and / and
                    :op1 (s8fa / 发挥-01
                        :ARG0 s8one
                        :ARG1 (s8li / 力
                            :mod 所有
                            :possessor (s8h / 他
                                :refer-person 3rd
                                :refer-number singular))
                        :aspect performance)
                    :op2 (s8bf / 爆发-01
                        :ARG0 s8one
                        :ARG1 (s8xy / 小宇宙
                            :possessor s8h)
                        :aspect performance))
                :aspect performance)
            :ARG2 s8y)
        :quote s8sp)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1jt)
        (s1jt :overlap s1k)
        (s1jt :overlap s1v)
        (s1v :before s1c)
        (s1v :overlap s1z)
        (s1z :overlap s1r)
        (s1z :overlap s1d)
        (document-creation-time :overlap s1g)
        (s1g :overlap s1k2)
        (s1g :overlap s1tui)
        (document-creation-time :before s2t)
        (s2t :before s2f)
        (s2f :overlap s2sc)
        (s2f :overlap s2ru)
        (s2f :overlap s2xw)
        (s2f :overlap s2cn)
        (s2f :overlap s2gx)
        (s2f :overlap s2p)
        (s2f :overlap s2ru2)
        (s2ru2 :overlap s2j)
        (s2j :overlap s2tui)
        (s2j :overlap s2zc)
        (document-creation-time :overlap s3z)
        (s3z :after s3j)
        (document-creation-time :before s3dt)
        (s3dt :overlap s3j)
        (s3dt :overlap s3tui)
        (s3z :overlap s3r)
        (s3r :overlap s3rd)
        (s3r :overlap s3lk)
        (s3r :overlap s3lk2)
        (s3r :overlap s3p)
        (document-creation-time :overlap s4t)
        (s4t :overlap s4j)
        (s4t :overlap s4b)
        (s4b :overlap s4g)
        (s4t :overlap s4ls)
        (s4ls :overlap s4ting)
        (s4ls :overlap s4cuo)
        (s4ls :overlap s4bj)
        (s4t :overlap s4b2)
        (s4b2 :overlap s4hp)
        (s4b2 :overlap s4yo)
        (document-creation-time :before s5nd)
        (s5nd :overlap s5r)
        (s5r :overlap s5zd)
        (s5r :overlap s5yd)
        (s5r :overlap s5ww)
        (s5r :overlap s5j)
        (s5r :overlap s5kf)
        (document-creation-time :overlap s6lx)
        (s6lx :overlap s6hu)
        (s6lx :overlap s6wc)
        (document-creation-time :before s7d)
        (s7d :overlap s7wc)
        (s7wc :overlap s7zz)
        (document-creation-time :before s8sp)
        (s8sp :overlap s8pu)
        (s8pu :overlap s8fa)
        (s8pu :overlap s8bf))
    :modal ((root :modal author)
        (author :full-affirmative s1k)
        (author :full-affirmative s1v)
        (author :full-affirmative s1c)
        (author :full-affirmative s1z)
        (author :full-affirmative s1r)
        (author :full-affirmative s1d)
        (author :full-affirmative s1g)
        (author :full-affirmative s1k2)
        (author :full-affirmative s1tui)
        (author :full-affirmative s2t)
        (author :full-affirmative s2f)
        (author :full-affirmative s2sc)
        (author :full-negative s2ru)
        (author :full-affirmative s2xw)
        (author :full-affirmative s2cn)
        (author :full-negative s2gx)
        (author :full-affirmative s2p)
        (author :full-affirmative s2j)
        (author :full-affirmative s2tui)
        (author :full-affirmative s2zc)
        (author :full-affirmative s2ru2)
        (author :full-affirmative s3z)
        (author :full-affirmative s3j)
        (author :full-affirmative s3r)
        (author :full-affirmative s3rd)
        (author :full-negative s3lk)
        (author :full-negative s3lk2)
        (author :full-affirmative s3p)
        (author :full-negative s3tui)
        (author :full-affirmative s4t)
        (author :full-affirmative s4j)
        (author :full-affirmative s4b)
        (author :full-affirmative s4g)
        (author :full-affirmative s4ls)
        (author :full-affirmative s4ting)
        (author :full-affirmative s4cuo)
        (author :full-affirmative s4bj)
        (author :full-affirmative s4b2)
        (author :full-affirmative s4hp)
        (author :full-affirmative s4yo)
        (author :full-affirmative s5r)
        (author :full-affirmative s5yd)
        (author :full-affirmative s5ww)
        (author :full-affirmative s5j)
        (author :full-affirmative s5kf)
        (author :full-affirmative s5zd)
        (author :full-negative s6lx)
        (author :full-affirmative s6hu)
        (author :full-affirmative s6wc)
        (author :full-affirmative s7wc)
        (author :full-affirmative s7zz)
        (author :full-affirmative s8sp)
        (author :full-affirmative s8pu)
        (author :full-affirmative s8fa)
        (author :full-affirmative s8bf))
    :coref ((s1p :same-entity s1h)
        (s1h :same-entity s1q)
        (s1q :same-entity s1q2)
        (s1q2 :same-entity s2a)
        (s2a :same-entity s2h)
        (s2h :same-entity s3a)
        (s3a :same-entity s3h)
        (s3h :same-entity s4a)
        (s4a :same-entity s4h2)
        (s4h2 :same-entity s5a)
        (s5a :same-entity s6h)
        (s6h :same-entity s7a)
        (s7a :same-entity s8a)
        (s1e :same-entity s2e)
        (s2e :same-entity s2e2)
        (s2e2 :same-entity s3e3)
        (s3e3 :same-entity s7t)
        (s1w :same-entity s2w)
        (s2w :same-entity s8w)
        (s2zd :same-entity s4zd)
        (s2cd :same-entity s4cd)
        (s1y :same-entity s6ya)
        (s6ya :same-entity s8y)
        (s2j :same-event s3d)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人; 人 :mod 维基人; 人 :quant 一; 一; 人 :unit 位 ... (20 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 开考-01; 考试 :mod 文凭; 文凭; 文凭 :mod 中学; 中学; 考试 :place city; city; city :name name; and :op2 访问-01; 访问-01 :ARG1 and; and; and :op1 考生 ... (29 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: person :mod 化名; 化名; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91 ... (32 more)
  you have, the gold does not: and :op1 失常-00; 失常-00; 失常-00 :ARG1 发挥-01; 发挥-01 :ARG0 科; 科 :unit 科; 失常-00 :place 考试; 考试; 考试 :name name; 考试 :temporal 去年; 失常-00 :aspect performance; 入读-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular ... (41 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: 这 :refer-number singular; 决定 :quant 一; 一; 个; 痛苦-01 :cause 决定; 痛苦-01; 痛苦-01 :cause 读-01; 读-01 :aspect state; 考生 :mod DSE; DSE; 重新-01 :ARG0 加入-01; 重新-01; 加入-01 :temporal month; month ... (7 more)
  you have, the gold does not: 决定 :quant 1; 决定 :mod 痛苦; 痛苦-01 :ARG1 读-01; 读-01 :ARG0 他; 喜欢-01 :ARG0 他; 喜欢-01 :ARG0 他; 读-01 :aspect performance; 参加-01 :ARG0 考生; 参加-01; 参加-01 :ARG1 考试; 考试; 考试 :name name; name; name :op1 "DSE" ... (6 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; university; university :name name; name; name :op1 "城大"; and :op2 朋友; 朋友 :place university; university; university :name name; name ... (41 more)
  you have, the gold does not: and :op1 提到-01; 原因 :mod 坚持-01; 坚持-01; 坚持-01 :ARG0 person; 坚持-01 :aspect activity; and :op2 表示-01; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 人 :mod or; or; or :op1 同学 ... (35 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; consecutive :temporal 震荡-01; 疫情 :mod covid-19; covid-19; 震荡-01 :mod 反复 ... (15 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG0 person; person; person :name name; 染疫-00 :temporal 年底; 年底 :year 2022; 染疫-00 :condition 震荡-01; 疫情 :mod medical-condition; medical-condition; medical-condition :name name; name :op1 "COVID-19"; 疫情 :mod 反复; 震荡-01 :aspect activity; and :op2 渡过-01 ... (19 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点; 落下-01 :aspect performance; 完成-01 :manner 成功; and :temporal 同时 ... (1 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 他; 作为-01 :ARG1 他; 作为-01; 作为-01 :ARG2 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基百科"; 落下-03 :ARG1 工作; 工作 :place publication; 落下-03 :polarity -; 落下-03 :mod 也 ... (6 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 所有; 分卷 :mod DSE ... (26 more)
  you have, the gold does not: and :op1 完成-01; 分卷 :quant 所有; 考试 :part 分卷; 考试; 考试 :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity; date-entity; date-entity :year 2022 ... (29 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :quote identity-91; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; 压力; 人 :quant 一; 一; 个; 所有; 他 :possessor 力; 爆发-01 :ARG0 小宇宙; s8x16 :possessor 小宇宙; s8x16 ... (4 more)
  you have, the gold does not: 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; 坏事 :quant 1; identity-91 :polarity -; identity-91 :mod 并; 并; have-cause-91 :ARG2 have-condition-91; 人 :quant 1; 发挥-01 :ARG0 人; 力 :possessor 他; 爆发-01 :ARG0 人; 爆发-01 :ARG1 小宇宙; 小宇宙 :possessor 他 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)); (提到-01(s4) :depends-on 表示-01(s4)); (表示-01(s4) :before 给-01(s4)) ... (20 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开考-01(s1)); (document-creation-time :before 访问-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (访问-01(s1) :before 参加-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (大-01(s1) :overlap 重考-01(s1)); (坚定-01(s1) :overlap 考入-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (author :full-affirmative 大-01(s1)); (and(s1) :same-entity 他(s1)); (他(s1) :same-entity 其(s1)); (其(s1) :same-entity 其(s1)); (document-creation-time :before 去年(s2)); (去年(s2) :overlap 失常-00(s2)); (表示-01(s2) :before 失常-00(s2)); (失常-00(s2) :overlap 发挥-01(s2)); (表示-01(s2) :overlap 入读-01(s2)); (表示-01(s2) :overlap 入读-01(s2)); (表示-01(s2) :overlap 希望-01(s2)); (表示-01(s2) :overlap 感兴趣-01(s2)); (表示-01(s2) :overlap 痛苦-01(s2)); (表示-01(s2) :before 入学-00(s2)); (下定决心-01(s2) :before 入学-00(s2)); (下定决心-01(s2) :overlap 退学-01(s2)); (下定决心-01(s2) :overlap 重考-01(s2)); (author :full-affirmative 失常-00(s2)); (author :full-affirmative 发挥-01(s2)) ... (92 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 今日 :time date-entity; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (23 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 开考-01; 开考-01 :ARG1 test; 今日 :op1 date-entity; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 1; 考生 :unit 位; 考生 :mod 维基人; 参加-01 :ARG0 考生; 参加-01 :ARG1 test; and :op3 直言-01 ... (23 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG0 person; 入读-01 :ARG2 university; 无法; 入读-01 :ARG1 专业 ... (27 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 发挥-01 :ARG1 科; 科 :unit 科; 发挥-01 :manner 失常-01; 失常-01; 失常-01 :aspect state; 入读-01 :ARG0 他 ... (36 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; 决定 :quant 一; 一; 个; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01; 痛苦-01 :cause 读-01 ... (12 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; 决定 :quant 1; 决定 :mod 痛苦; but-91 :ARG2 让-01; 让-01; 让-01 :ARG0 读-01; 读-01 :ARG0 他; 喜欢-01 :ARG0 他; 喜欢-01 :ARG0 他 ... (17 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: 表示-01 :ARG0 person; person :name name; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 鼓励; 鼓励 :mod 莫大; 莫大; 支持; 表示-01 :topic 原因; 原因 :mod 坚持; 坚持; 感到-01 :ARG0 中学老师; 中学老师 ... (25 more)
  you have, the gold does not: and :op1 提到-01; 坚持-01 :cause 原因; 坚持-01; 坚持-01 :ARG0 individual-person; individual-person; individual-person :name name; 坚持-01 :aspect activity; and :op2 but-91; 表示-01 :ARG0 individual-person; 给-01 :ARG0 person; person :quant 许多; person :mod inclusive-disj; inclusive-disj; inclusive-disj :op1 同学 ... (35 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; 染疫-00 :aspect performance; consecutive :op2 渡过-01; consecutive :temporal 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19; covid-19 ... (20 more)
  you have, the gold does not: and :temporal 下; 下; 下 :op1 震荡-01; 震荡-01 :ARG1 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-01 :aspect activity; and :op1 染疫-01; 染疫-01; 染疫-01 :ARG1 individual-person; 染疫-01 :temporal 年底; 年底 :year 2022 ... (20 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance; 计划 :topic 专题; 专题 :mod country; 完成-01 :manner 成功 ... (4 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 他; 他 :mod 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基百科"; 落下-03 :ARG1 工作; 工作 :place publication; 落下-03 :temporal 同时; 落下-03 :purpose 缓解-01; 落下-03 :mod 也; 落下-03 :degree 一点 ... (6 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年 ... (29 more)
  you have, the gold does not: and :temporal 到; 到; 到 :op1 初; 初 :op1 date-entity; date-entity; date-entity :month 4; and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod test; test; test :name name; name ... (33 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; 压力; 推动-01 :ARG1 人; 人; 人 :quant 一 ... (12 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; identity-91 :polarity -; have-reason-91 :ARG2 have-condition-91; 推动-01 :ARG1 person ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)); (提到-01(s4) :depends-on 表示-01(s4)); (表示-01(s4) :before 给-01(s4)); (给-01(s4) :overlap 感到-01(s4)); (感到-01(s4) :after 表示-01(s4)); (author :full-affirmative 好玩-01(s4)) ... (21 more)
  you have, the gold does not: (document-creation-time :before 今日(s1)); (今日(s1) :overlap 开考-01(s1)); (今日(s1) :overlap 访问-01(s1)); (访问-01(s1) :before 参加-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (直言-01(s1) :overlap 重考-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (坚定-01(s1) :overlap 考入-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (author :full-affirmative 大-01(s1)); (考生(s1) :same-entity 他(s1)); (他(s1) :same-entity 其(s1)); (其(s1) :same-entity 其(s1)); (发挥-01(s2) :overlap 失常-01(s2)); (发挥-01(s2) :overlap 入读-01(s2)); (发挥-01(s2) :overlap 希望-01(s2)); (发挥-01(s2) :overlap 入读-01(s2)); (发挥-01(s2) :overlap 感兴趣-01(s2)); (发挥-01(s2) :overlap 痛苦-01(s2)); (发挥-01(s2) :overlap 入学-01(s2)); (入学-01(s2) :overlap 决心-01(s2)); (决心-01(s2) :overlap 退学-01(s2)); (决心-01(s2) :overlap 重考-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 失常-01(s2)); (author :full-affirmative 希望-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 决心-01(s2)) ... (76 more)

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
(s1 / and
    :snt1 (s1a / and
        :op1 (s1c / 重创-01
            :ARG0 (s1r / 暴雨)
            :ARG1 (s1x / and
                :op1 (s1h / city
                    :name (s1hn / name :op1 "香港"))
                :op2 (s1sz / city
                    :name (s1szn / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1m / 地 :mod 多)
            :ARG1 (s1y / and
                :op1 (s1w / 浸-01
                    :ARG2 (s1wa / 水)
                    :aspect process)
                :op2 (s1q / 倾泻-01
                    :ARG1 (s1sh / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1b / and
        :op1 (s1l / 启动-01
            :ARG0 s1h
            :ARG1 (s1qq / 情况 :mod 极端)
            :duration (s1t / temporal-quantity :quant 16 :unit 小时)
            :aspect performance)
        :op2 (s1f / 形容-03
            :ARG0 (s1g / 政府)
            :ARG1 (s1yx / 雨势)
            :ARG2 (s1e / 遇-01
                :frequency (s1rt / rate-entity-91 :ARG1 1 :ARG3 (s1tq / temporal-quantity :quant 500 :unit 年))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2 / and
    :op1 (s2j / 降-01
        :ARG1 (s2r / 暴雨)
        :cause (s2y / 影响-01
            :ARG0 (s2c / 云带
                :mod 残留
                :mod (s2s / natural-disaster
                    :name (s2sn / name :op1 "海葵")
                    :mod 风暴))
            :aspect performance)
        :place (s2a / 区
            :mod 各
            :part-of (s2h / city
                :name (s2hn / name :op1 "香港")))
        :temporal (s2q / 起
            :op1 (s2d / date-entity :day 7))
        :mod 普遍
        :aspect performance)
    :op2 (s2k / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2t / and
            :op1 (s2lb / 大堂
                :part-of (s2st / station
                    :name (s2stn / name :op1 "黄大仙")
                    :possessor (s2mtr / company
                        :name (s2mtrn / name :op1 "港铁"))))
            :op2 (s2pl / 月台
                :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3 / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / 中心
            :mod 黄大仙
            :mod 邻近
            :place (s3ms / 地铁站))
        :ARG2 (s3hz / 重灾区
            :mod 另
            :quant 1
            :unit 个))
    :op2 (s3f / 淹没-01
        :ARG1 (s3ca / 餐厅
            :place (s3dt / 底层
                :mod 地下))
        :temporal (s3d / date-entity :day 8)
        :aspect performance)
    :op3 (s3q / 浸泡-01
        :ARG0 (s3hw / 洪水)
        :ARG1 (s3e / 电梯
            :mod 扶手)
        :aspect activity)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3za / 杂物
            :example 桌椅)
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4 / and
    :op1 (s4a / 暂停-01
        :ARG1 (s4s / 服务
            :quant 所有
            :mod (s4x / and
                :op1 巴士
                :op2 电车)
            :place (s4h / city
                :name (s4hn / name :op1 "香港")))
        :mod 几乎
        :mod 都
        :duration (s4t / temporal-quantity :quant 数 :unit 小时)
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4s
        :temporal (s4p / 直至
            :op1 (s4pm / 下午))
        :aspect performance)
    :op3 (s4n / 需要-01
        :ARG1 (s4g / 关闭-01
            :ARG1 (s4zd / 站点
                :quant 多
                :unit 个
                :possessor (s4mtr / company
                    :name (s4mtrn / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5 / and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / organization
            :name (s5tn / name :op1 "天文台")
            :mod 气象机构)
        :ARG1 (s5sg / and
            :op1 (s5y / 信号
                :mod 黄色
                :mod 警告
                :mod 暴雨)
            :op2 (s5rd / 信号
                :mod 红色
                :mod 警告
                :mod 暴雨)
            :op3 (s5bl / 信号
                :mod 黑色
                :mod 警告
                :mod 暴雨
                :ARG1-of (s5hd / have-degree-91
                    :ARG2 (s5g / 高)
                    :ARG3 (s5zu / 最))))
        :temporal (s5n / 内
            :op1 (s5tq / temporal-quantity :quant 2 :unit 小时))
        :mod 相继
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5hy / natural-disaster
            :name (s5hyn / name :op1 "黑雨"))
        :duration (s5dq / temporal-quantity :quant (16 :mod 超过) :unit 小时)
        :mod 一共
        :aspect state))

# ::snt 6
# sentence level graph:
(s6 / and
    :snt1 (s6a / and
        :op1 (s6l / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6qj / 情况 :mod 极端)
            :mod 又
            :ord (s6o / ordinal-entity :value 1 :unit 次)
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6xx / 学校
                :mod 全
                :place (s6hk / city
                    :name (s6hkn / name :op1 "香港")))
            :aspect performance)
        :op3 (s6s / 上班-01
            :ARG0 (s6sj / 上班族 :mod 大部分)
            :polarity -
            :aspect performance))
    :snt2 (s6b / 指-02
        :ARG0 (s6h / government-organization
            :name (s6hn2 / name :op1 "医管局")
            :mod (s6jg / 机构
                :mod 公立
                :mod 医疗))
        :ARG1 (s6and / and
            :op1 (s6sh / 受伤-01
                :ARG0 (s6p / 人 :quant 110)
                :place (s6rain / 暴雨)
                :temporal (s6wd / date-entity :weekday 5 :dayperiod 下午)
                :aspect performance)
            :op2 (s6sy / 送院-00
                :theme s6p
                :aspect performance)
            :op3 (s6yz / 严重-01
                :ARG1 (s6qq / 情况
                    :possessor (s6p4 / 人 :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7 / and
    :op1 (s7l / 录得-01
        :ARG0 (s7t / organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7r / 雨量
            :quant 158.1
            :unit 毫米
            :mod (s7rt / rate-entity-91
                :ARG2 (s7h / temporal-quantity :quant 1 :unit 小时)))
        :temporal (s7b / between
            :op1 (s7x / date-entity :weekday 4 :time 23h00m)
            :op2 (s7m / date-entity :time 00h00m))
        :aspect performance)
    :op2 (s7c / 创下-01
        :ARG0 s7r
        :ARG1 (s7hi / 纪录
            :ARG1-of (s7hd / have-degree-91
                :ARG2 高
                :ARG3 最)
            :temporal (s7yi / 以来
                :op1 (s7y1 / date-entity :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8 / and
    :op1 (s8y / 影响-01
        :ARG0 (s8rain / 暴雨)
        :ARG1 (s8sz / city
            :name (s8szn / name :op1 "深圳"))
        :mod 同样
        :mod 隔
        :aspect performance)
    :op2 (s8e / 遭遇-01
        :ARG0 (s8ex / 出入口
            :mod 同样
            :part-of (s8st / station
                :name (s8stn / name :op1 "深圳" :op2 "火车站")
                :place (s8lh / city-district
                    :name (s8lhn / name :op1 "罗湖"))))
        :ARG1 (s8w / 浸-01
            :ARG2 (s8wa / 水)
            :aspect process)
        :aspect performance)
    :op3 (s8k / 困-01
        :ARG1 (s8ppl / 人
            :quant 100
            :mod 约)
        :ARG2 s8st
        :aspect state)
    :op4 (s8t / 停驶-00
        :ARG1 (s8ch / 列车
            :ARG0-of (s8kw / 开往-01
                :ARG1 s8sz
                :ARG2 (s8dd / 地 :mod 多)
                :aspect performance))
        :mod 要
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9 / and
    :op1 (s9l / 录得-01
        :ARG1 (s9r / 降雨量
            :quant 465.5
            :unit 毫米
            :mod (s9t / temporal-quantity :quant 12 :unit 小时))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 s9r
        :place (s9lo / 当地)
        :mod 同样
        :ARG1 (s9x / 纪录
            :ARG1-of (s9hd / have-degree-91
                :ARG2 高
                :ARG3 新))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10 / 表示-01
    :ARG0 (s10sz / city
        :name (s10szn / name :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10k / 开始-01
            :ARG1 (s10p / 排洪-01
                :ARG0 s10sz
                :aspect process)
            :temporal (s10t / date-entity :time 00h15m)
            :mod 会
            :aspect performance)
        :op2 (s10j / 加大-01
            :ARG0 s10sz
            :ARG1 (s10lu / 流量 :mod 排洪)
            :temporal (s10h / 后
                :op1 (s10tq / temporal-quantity :quant 3 :unit 小时))
            :mod 并
            :aspect performance))
    :temporal (s10d / date-entity :weekday 5 :time 00h00m)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11 / and
    :op1 (s11y / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11gn / name :op1 "港府"))
        :ARG1 (s11p / 排洪-01
            :temporal (s11z0 / date-entity :time 00h00m)
            :aspect process)
        :temporal (s11d / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (s11zh / 指-02
        :ARG0 (s11o / 官员)
        :ARG1 (s11tt / 提早-01
            :ARG1 (s11j / 接获-01
                :ARG0 s11o
                :ARG1 (s11tn / 通知
                    :source (s11sz / city
                        :name (s11szn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11mi / temporal-quantity :quant 45 :unit 分钟)
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG0 s11o
        :ARG1 (s11bu / 部门 :mod 各)
        :purpose (s11zb / 准备-01
            :ARG0 s11o
            :aspect performance)
        :mod 并
        :aspect performance)
    :op4 (s11bb / 表示-01
        :ARG0 s11g
        :mod 又
        :ARG1 (s11x / 似乎-01
            :ARG0 (s11rl / 关系
                :mod 直接
                :polarity -
                :ARG1 (s11and / and
                    :op1 (s11w / 浸-01
                        :ARG2 (s11wa / 水)
                        :place (s11dz / 区 :quant 多)
                        :aspect process)
                    :op2 s11p))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12 / and
    :op1 (s12f / 形容-03
        :ARG0 (s12g / government-organization
            :name (s12gn / name :op1 "港府"))
        :ARG1 (s12y / 雨势
            :possessor (s12h / city
                :name (s12hn / name :op1 "香港")))
        :ARG2 (s12e / 遇-01
            :frequency (s12rt / rate-entity-91
                :ARG1 1
                :ARG3 (s12tq / temporal-quantity :quant 500 :unit 年))
            :aspect habitual)
        :aspect performance)
    :op2 (s12ap / 应对-01
        :ARG0 s12g
        :mod 难以
        :mod 大幅
        :mod 提早
        :aspect performance)
    :op3 (s12p / 概率
        :quant 千分之二
        :source (s12rec / 雨量
            :mod 记载
            :mod 过往)
        :topic (s12d / 达到-01
            :ARG1 s12y
            :frequency (s12rf / rate-entity-91
                :ARG1 1
                :ARG2 (s12yt / temporal-quantity :quant 1 :unit 年))
            :aspect habitual)))

# ::snt 13
# sentence level graph:
(s13 / 说-01
    :ARG0 (s13p / person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (s13r / have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13gn / name :op1 "政务司"))
            :ARG3 (s13ti / 司长)))
    :topic (s13rain / 大雨 :mod 这)
    :ARG1 (s13q / and
        :op1 (s13dg / 大-01
            :ARG0 (s13ys / 雨势)
            :degree (s13dd / 非常)
            :aspect state)
        :op2 (s13tt / 提及-01
            :ARG0 (s13co / 同事)
            :ARG1 (s13e / 遇-01
                :ARG1 (s13pt / 它
                    :refer-person 3rd
                    :refer-number singular)
                :frequency (s13rt / rate-entity-91
                    :ARG1 1
                    :ARG3 (s13tq / temporal-quantity :quant 500 :unit 年))
                :aspect habitual)
            :aspect performance)
        :op3 (s13bg / 大-01
            :ARG0 (s13rn / 雨)
            :mod 又
            :mod 突然
            :aspect state)
        :op4 (s13lo / 低-01
            :ARG1 (s13cd / 程度
                :mod (s13pd / 预测-01
                    :ARG1 s13rn
                    :mod 可
                    :aspect state))
            :degree (s13vv / 很)
            :aspect state)
        :op5 (s13rs / have-reason-91
            :ARG1 (s13yg / 预告-01
                :ARG0 (s13we / 我们
                    :refer-person 1st
                    :refer-number plural)
                :mod 无法
                :mod 大幅
                :mod 提早
                :manner (s13ya / 应对-01
                    :ARG0 s13we
                    :ARG1 (s13su / natural-disaster
                        :name (s13sun / name :op1 "苏拉")
                        :mod 台风)
                    :temporal (s13bf / 之前)
                    :aspect performance)
                :aspect performance)
            :ARG2 s13lo))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14 / and
    :snt1 (s14a / and
        :op1 (s14ann / 宣布-01
            :ARG0 (s14g / 政府)
            :ARG1 (s14l / 启动-01
                :ARG0 s14g
                :ARG1 (s14q / 情况 :mod 极端)
                :aspect performance)
            :temporal (s14d / date-entity :dayperiod 清晨 :time 05h30m)
            :aspect performance)
        :op2 (s14bu / but-91
            :ARG1 (s14yq / 要求-01
                :ARG0 s14g
                :ARG1 (s14tk / 停课-01
                    :ARG0 (s14xx / 学校 :quant 所有)
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14hu / 呼吁-01
                :ARG0 s14g
                :ARG1 (s14yg / 雇主)
                :ARG2 (s14ct / 参考-01
                    :ARG0 s14yg
                    :ARG1 (s14tf / 情况 :mod 台风)
                    :ARG2 (s14an / 安排
                        :mod 弹性
                        :mod 工作)
                    :mod 要
                    :aspect performance)
                :mod 只
                :aspect performance))
        :op3 (s14fa / 发出-01
            :ARG0 s14g
            :ARG1 (s14zd / 指引
                :ARG0-of (s14ii / 指-02
                    :ARG1 (s14yy / 要求-01
                        :ARG0 s14g
                        :ARG1 (s14rr / 返回-01
                            :ARG1 (s14e / 雇员
                                :mod (s14x / 外
                                    :op1 (s14nec / 人员 :mod 必要)))
                            :goal (s14wp / 地点 :mod 工作)
                            :polarity -
                            :aspect performance)
                        :mod 应
                        :polarity -
                        :aspect performance)
                    :aspect performance))
            :temporal (s14zt / 直至
                :op1 (s14sv / date-entity :dayperiod 早上 :time 07h00m))
            :mod 另
            :mod 才
            :aspect performance)))
    :snt2 (s14b / and
        :op1 (s14jx / 解释-01
            :ARG0 (s14k2 / 政府)
            :ARG1 (s14id / identity-91
                :ARG1 (s14zdb / 指引)
                :ARG2 (s14zs / 资料 :mod 补充))
            :aspect performance)
        :op2 (s14zz / 指-02
            :ARG0 s14k2
            :ARG1 (s14xc / 行之有效-01
                :ARG0 (s14mc / 机制)
                :aspect state)
            :mod 又
            :aspect performance)
        :op3 (s14hz / 回应-01
            :ARG0 s14k2
            :mod 正面
            :polarity -
            :cause (s14uq / umr-unknown)
            :ARG1 (s14wd / 作出-01
                :ARG0 s14k2
                :ARG1 (s14rq / 要求-01
                    :ARG0 s14k2
                    :aspect performance)
                :mod 一并
                :polarity -
                :temporal (s14sp / 时
                    :op1 (s14st2 / 启动-01
                        :ARG0 s14k2
                        :ARG1 (s14qj / 情况 :mod 极端)
                        :aspect performance))
                :aspect performance)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15 / and
    :op1 (s15b / 搭建-01
        :ARG1 (s15s / 系统
            :mod 紧急
            :mod 短讯)
        :instrument (s15m / monetary-quantity :quant "一亿五千万" :unit 港元)
        :aspect performance)
    :op2 (s15u / 使用-01
        :ARG1 s15s
        :place (s15rain / 暴雨)
        :polarity -
        :aspect performance)
    :op3 (s15sp / 说-01
        :ARG0 (s15p / person
            :name (s15n / name :op1 "卓永兴")
            :ARG1-of (s15ro / have-org-role-91
                :ARG2 (s15gg / government-organization
                    :name (s15gn / name :op1 "政务司"))
                :ARG3 (s15tt / 司长 :mod 副)))
        :ARG1 (s15wo / 认为-01
            :ARG0 (s15w / 我
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15r / have-reason-91
                :ARG1 (s15nec2 / 必要-01
                    :polarity -
                    :ARG1 (s15g / 告知-01
                        :ARG0 s15s
                        :ARG1 (s15q / 情况
                            :mod 如此
                            :mod 明显)
                        :ARG2 (s15c / 市民)
                        :instrument (s15fx / 发信-01
                            :ARG1 s15c)
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15kn / 知道-01
                    :ARG0 (s15pub / 公众
                        :quant 所有
                        :mod 清醒)
                    :ARG1 (s15dv / 降-01
                        :ARG1 s15rain
                        :aspect performance)
                    :mod 都
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
        (s1c :overlap s1o)
        (s1o :overlap s1w)
        (s1o :overlap s1q)
        (document-creation-time :before s1l)
        (s1l :overlap s1f)
        (document-creation-time :overlap s1e)
        (document-creation-time :before s2d)
        (s2d :overlap s2j)
        (s2j :overlap s2k)
        (s2j :before s2y)
        (document-creation-time :overlap s3i)
        (document-creation-time :before s3d)
        (s3d :overlap s3f)
        (s3f :overlap s3q)
        (s3q :overlap s3p)
        (document-creation-time :before s4a)
        (s4a :overlap s4n)
        (s4n :overlap s4g)
        (document-creation-time :before s4p)
        (s4p :overlap s4r)
        (s4a :overlap s4r)
        (document-creation-time :before s5f)
        (s5f :overlap s5n)
        (s5f :overlap s5w)
        (document-creation-time :before s6l)
        (s6l :overlap s6t)
        (s6l :overlap s6s)
        (document-creation-time :before s6b)
        (document-creation-time :before s6wd)
        (s6wd :overlap s6sh)
        (s6sh :overlap s6sy)
        (s6b :overlap s6yz)
        (document-creation-time :before s7x)
        (s7x :overlap s7l)
        (s7l :overlap s7c)
        (document-creation-time :before s7y1)
        (document-creation-time :before s8y)
        (s8y :overlap s8e)
        (s8y :overlap s8w)
        (s8y :overlap s8k)
        (s8y :overlap s8t)
        (s8y :overlap s8kw)
        (document-creation-time :before s9d)
        (s9d :overlap s9l)
        (s9l :overlap s9c)
        (document-creation-time :before s10d)
        (s10d :overlap s10)
        (s10 :overlap s10k)
        (s10k :overlap s10p)
        (s10k :overlap s10t)
        (s10k :after s10j)
        (s10j :overlap s10h)
        (document-creation-time :before s11d)
        (s11d :overlap s11y)
        (s11y :after s11p)
        (s11p :overlap s11z0)
        (s11y :before s11j)
        (s11j :overlap s11tt)
        (s11y :overlap s11zh)
        (s11y :overlap s11lk)
        (s11lk :overlap s11zb)
        (s11y :overlap s11bb)
        (document-creation-time :overlap s11x)
        (s11x :overlap s11w)
        (document-creation-time :before s12f)
        (s12f :overlap s12ap)
        (document-creation-time :overlap s12e)
        (document-creation-time :overlap s12d)
        (document-creation-time :before s13)
        (s13 :overlap s13dg)
        (s13 :overlap s13tt)
        (s13 :overlap s13bg)
        (s13 :overlap s13lo)
        (s13 :overlap s13pd)
        (s13 :overlap s13yg)
        (s13 :overlap s13ya)
        (s13ya :overlap s13bf)
        (document-creation-time :overlap s13e)
        (document-creation-time :before s14d)
        (s14d :overlap s14ann)
        (s14ann :overlap s14l)
        (s14ann :overlap s14yq)
        (s14yq :overlap s14tk)
        (s14yq :overlap s14hu)
        (s14hu :overlap s14ct)
        (s14ann :overlap s14fa)
        (document-creation-time :before s14sv)
        (s14sv :overlap s14fa)
        (s14fa :overlap s14zt)
        (s14fa :overlap s14ii)
        (s14ii :overlap s14yy)
        (s14yy :overlap s14rr)
        (document-creation-time :before s14jx)
        (s14jx :overlap s14zz)
        (s14zz :overlap s14xc)
        (s14zz :overlap s14hz)
        (s14hz :overlap s14wd)
        (s14wd :overlap s14rq)
        (s14wd :overlap s14st2)
        (document-creation-time :overlap s14id)
        (document-creation-time :before s15b)
        (s15b :overlap s15u)
        (document-creation-time :before s15sp)
        (s15sp :overlap s15wo)
        (document-creation-time :overlap s15nec2)
        (document-creation-time :overlap s15g)
        (document-creation-time :overlap s15kn)
        (document-creation-time :overlap s15dv)
        (document-creation-time :overlap s15fx))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1o)
        (author :full-affirmative s1w)
        (author :full-affirmative s1q)
        (author :full-affirmative s1l)
        (author :full-affirmative s1f)
        (author :full-affirmative s1e)
        (author :full-affirmative s2j)
        (author :full-affirmative s2y)
        (author :full-affirmative s2k)
        (author :full-affirmative s3i)
        (author :full-affirmative s3f)
        (author :full-affirmative s3q)
        (author :full-affirmative s3p)
        (author :full-affirmative s4a)
        (author :full-affirmative s4n)
        (author :full-affirmative s4g)
        (author :full-affirmative s4r)
        (author :full-affirmative s5f)
        (author :full-affirmative s5w)
        (author :full-affirmative s6l)
        (author :full-affirmative s6t)
        (author :full-negative s6s)
        (author :full-affirmative s6b)
        (author :full-affirmative s6sh)
        (author :full-affirmative s6sy)
        (author :full-affirmative s6yz)
        (author :full-affirmative s7l)
        (author :full-affirmative s7c)
        (author :full-affirmative s8y)
        (author :full-affirmative s8e)
        (author :full-affirmative s8w)
        (author :full-affirmative s8k)
        (author :full-affirmative s8t)
        (author :full-affirmative s8kw)
        (author :full-affirmative s9l)
        (author :full-affirmative s9c)
        (author :full-affirmative s10)
        (author :full-affirmative s10k)
        (author :full-affirmative s10p)
        (author :full-affirmative s10j)
        (author :full-affirmative s11y)
        (author :full-affirmative s11p)
        (author :full-affirmative s11j)
        (author :full-affirmative s11tt)
        (author :full-affirmative s11zh)
        (author :full-affirmative s11lk)
        (author :full-affirmative s11zb)
        (author :full-affirmative s11bb)
        (author :neutral-affirmative s11x)
        (author :neutral-affirmative s11w)
        (author :full-affirmative s12f)
        (author :partial-negative s12ap)
        (author :full-affirmative s12e)
        (author :full-affirmative s12d)
        (author :full-affirmative s13)
        (author :full-affirmative s13dg)
        (author :full-affirmative s13tt)
        (author :full-affirmative s13e)
        (author :full-affirmative s13bg)
        (author :full-affirmative s13lo)
        (author :neutral-affirmative s13pd)
        (author :full-negative s13yg)
        (author :full-affirmative s13ya)
        (author :full-affirmative s14ann)
        (author :full-affirmative s14l)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14tk)
        (author :full-affirmative s14hu)
        (author :full-affirmative s14ct)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14ii)
        (author :full-negative s14yy)
        (author :full-negative s14rr)
        (author :full-affirmative s14jx)
        (author :full-affirmative s14zz)
        (author :full-affirmative s14xc)
        (author :full-negative s14hz)
        (author :full-negative s14wd)
        (author :full-affirmative s14rq)
        (author :full-affirmative s14st2)
        (author :full-affirmative s14id)
        (author :full-affirmative s15b)
        (author :full-negative s15u)
        (author :full-affirmative s15sp)
        (author :full-affirmative s15wo)
        (author :full-negative s15nec2)
        (author :full-affirmative s15g)
        (author :full-affirmative s15kn)
        (author :full-affirmative s15dv)
        (author :full-affirmative s15fx))
    :coref ((s1h :same-entity s2h)
        (s2h :same-entity s4h)
        (s4h :same-entity s6hk)
        (s6hk :same-entity s12h)
        (s1sz :same-entity s8sz)
        (s8sz :same-entity s9lo)
        (s9lo :same-entity s10sz)
        (s10sz :same-entity s11sz)
        (s2mtr :same-entity s4mtr)
        (s2st :same-entity s3ms)
        (s5t :same-entity s7t)
        (s1r :same-entity s2r)
        (s2r :same-entity s6rain)
        (s6rain :same-entity s8rain)
        (s8rain :same-entity s13rain)
        (s13rain :same-entity s13pt)
        (s13pt :same-entity s13rn)
        (s13rn :same-entity s15rain)
        (s2f :same-entity s3hw)
        (s1yx :same-entity s12y)
        (s12y :same-entity s13ys)
        (s1g :same-entity s6g)
        (s6g :same-entity s14g)
        (s14g :same-entity s14k2)
        (s11g :same-entity s12g)
        (s1qq :same-entity s6qj)
        (s6qj :same-entity s14q)
        (s14q :same-entity s14qj)
        (s6xx :same-entity s14xx)
        (s1w :same-event s8w)
        (s8w :same-event s11w)
        (s10p :same-event s11p)
        (s1e :same-event s12e)
        (s12e :same-event s13e)
        (s14l :same-event s14st2)))

### The annotator's annotation, run 2

# ::snt 1
(s1a / and
    :snt1 (s1c / and
        :op1 (s1r / 重创-01
            :ARG0 (s1rn / 暴雨)
            :ARG1 (s1x / and
                :op1 (s1h / city
                    :name (s1hn / name :op1 "香港"))
                :op2 (s1s / city
                    :name (s1sn / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1p / 地方 :mod 多)
            :ARG1 (s1y / and
                :op1 (s1w / 浸-01
                    :ARG2 (s1sw / 水)
                    :aspect process)
                :op2 (s1m / 倾泻-01
                    :ARG1 (s1ml / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1e / and
        :op1 (s1q / 启动-01
            :ARG0 s1h
            :ARG1 (s1qq / 情况 :mod 极端
                :duration (s1t / temporal-quantity :quant 16 :unit 小时))
            :aspect performance)
        :op2 (s1f / 形容-03
            :ARG0 (s1d / 当局)
            :ARG1 (s1yx / 雨势)
            :ARG2 (s1yr / 遇-01
                :ARG1 s1yx
                :frequency (s1rt / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1tt / temporal-quantity :quant 500 :unit 年))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
(s2a / and
    :op1 (s2d / 降-01
        :ARG1 (s2rain / 暴雨)
        :mod 普遍
        :place (s2z / 区 :mod 各 :part-of (s2h / city
            :name (s2hn / name :op1 "香港")))
        :temporal (s2q / 起 :op1 (s2dd / date-entity :day 7))
        :cause (s2i / 影响-01
            :ARG0 (s2y / 云带 :mod 残留 :source (s2s / natural-disaster
                :name (s2sn / name :op1 "海葵"))))
        :aspect performance)
    :op2 (s2f / 涌入-01
        :ARG0 (s2flood / 洪水)
        :ARG1 (s2or / and
            :op1 (s2lo / 大堂 :part-of (s2st / station
                :name (s2stn / name :op1 "黄大仙")
                :mod (s2co / company :name (s2cn / name :op1 "港铁"))))
            :op2 (s2pl / 月台 :part-of s2st))
        :aspect performance))

# ::snt 3
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / 中心 :name (s3cn / name :op1 "黄大仙") :mod 邻近)
        :ARG2 (s3z / 重灾区 :mod 另 :quant 1 :unit 个))
    :op2 (s3s / 淹没-01
        :ARG1 (s3r / 餐厅 :place (s3b / 底层 :mod 地下))
        :temporal (s3d / date-entity :day 8)
        :aspect performance)
    :op3 (s3f / 浸泡-01
        :ARG0 (s3w / 洪水)
        :ARG1 (s3e / 电梯 :mod 扶手)
        :aspect activity)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3m / 杂物 :example (s3t / 桌椅))
        :aspect activity))

# ::snt 4
(s4a / and
    :op1 (s4p / 暂停-01
        :ARG1 (s4s / 服务 :quant 所有 :mod 几乎
            :mod (s4and / and :op1 巴士 :op2 电车))
        :mod 都
        :duration (s4du / temporal-quantity :quant 数 :unit 小时)
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4s
        :temporal (s4x / 直至 :op1 (s4py / date-entity :dayperiod 下午))
        :aspect performance)
    :op3 (s4n / 需要-01
        :ARG1 (s4cl / 关闭-01
            :ARG1 (s4st / 站点 :quant 多 :unit 个
                :part-of (s4c / company :name (s4cn / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / organization
            :name (s5tn / name :op1 "天文台")
            :mod (s5j / 机构 :mod 气象))
        :ARG1 (s5sig / 信号
            :mod 警告
            :mod 暴雨
            :mod (s5col / and
                :op1 黄色
                :op2 红色
                :op3 (s5bk / 黑色
                    :ARG1-of (have-degree-91 :ARG2 高 :ARG3 最))))
        :temporal (s5n / 内 :op1 (s5tq / temporal-quantity :quant 2 :unit 小时))
        :mod 相继
        :aspect performance)
    :op2 (s5mx / 维持-01
        :ARG1 (s5hy / natural-disaster :name (s5hn / name :op1 "黑雨"))
        :duration (s5dq / temporal-quantity :quant (16 :mod 超过) :unit 小时)
        :mod 一共
        :aspect state))

# ::snt 6
(s6a / and
    :snt1 (s6c / and
        :op1 (s6s / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6q / 情况 :mod 极端)
            :ord (s6o / ordinal-entity :value 1 :unit 次)
            :mod 又
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6xx / 学校 :quant 全 :place (s6hk / 港 :mod 全))
            :aspect performance)
        :op3 (s6w / 上班-01
            :ARG0 (s6p / 上班族 :mod 大部分)
            :polarity -
            :aspect activity))
    :snt2 (s6z / 指-02
        :ARG0 (s6med / government-organization
            :name (s6mn / name :op1 "医管局")
            :mod (s6j / 机构 :mod 医疗 :mod 公立))
        :ARG1 (s6and / and
            :op1 (s6inj / 受伤-01
                :ARG0 (s6ppl / 人 :quant 110)
                :place (s6rain / 暴雨)
                :temporal (s6day / date-entity :weekday 星期五 :dayperiod 下午)
                :aspect performance)
            :op2 (s6ss / 送院-00
                :ARG1 s6ppl
                :aspect performance)
            :op3 (s6bad / 严重-01
                :ARG1 (s6cs / 情况 :possessor (s6four / 人 :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
(s7a / and
    :op1 (s7lu / 录得-01
        :ARG0 (s7t / organization :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7r / rate-entity-91
            :ARG1 (s7q / 雨量 :quant 158.1 :unit 毫米)
            :ARG2 (s7h / temporal-quantity :quant 1 :unit 小时))
        :temporal (s7tm / 至
            :op1 (s7d / date-entity :weekday 星期四 :dayperiod 晚上 :time 23h00m)
            :op2 (s7mid / 午夜))
        :aspect performance)
    :op2 (s7b / 创下-01
        :ARG0 s7t
        :ARG1 (s7rec / 纪录 :ARG1-of (have-degree-91 :ARG2 高 :ARG3 最))
        :temporal (s7l / 以来 :op1 (s7y / date-entity :year 1884))
        :aspect performance))

# ::snt 8
(s8a / and
    :op1 (s8i / 影响-01
        :ARG0 (s8rain / 暴雨)
        :ARG1 (s8sz / city :name (s8szn / name :op1 "深圳"))
        :mod 同样
        :aspect performance)
    :op2 (s8e / 遭遇-01
        :ARG0 (s8ex / 出入口 :part-of (s8st / station
            :name (s8stn / name :op1 "深圳" :op2 "火车站")
            :place (s8lh / city-district :name (s8lhn / name :op1 "罗湖"))))
        :ARG1 (s8w / 浸-01
            :ARG2 (s8sw / 水)
            :aspect process)
        :mod 同样
        :aspect performance)
    :op3 (s8k / 困-01
        :ARG1 (s8pp / 人 :quant 约一百)
        :ARG2 s8st
        :aspect state)
    :op4 (s8sp / 停驶-00
        :ARG1 (s8tr / 列车
            :ARG0-of (s8kai / 开往-01
                :ARG1 s8sz
                :ARG2 (s8d / 地方 :quant 多)))
        :mod 要
        :aspect performance))

# ::snt 9
(s9a / and
    :op1 (s9l / 录得-01
        :ARG1 (s9r / 降雨量 :quant 465.5 :unit 毫米
            :duration (s9t / temporal-quantity :quant 12 :unit 小时))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 s9r
        :ARG1 (s9rec / 纪录 :ARG1-of (have-degree-91 :ARG2 高 :ARG3 新))
        :place (s9dd / 地方 :mod 当地)
        :mod 同样
        :temporal (s9yy / 以来 :op1 (s9nn / 纪录))
        :aspect performance))

# ::snt 10
(s10a / and
    :op1 (s10b / 表示-01
        :ARG0 (s10sz / city :name (s10n / name :op1 "深圳"))
        :temporal (s10t / date-entity :weekday 星期五 :time 00h00m)
        :ARG1 (s10k / 开始-01
            :ARG1 (s10p / 排洪-01 :ARG0 s10sz)
            :temporal (s10tm / date-entity :time 00h15m)
            :aspect performance)
        :aspect performance)
    :op2 (s10j / 加大-01
        :ARG0 s10sz
        :ARG1 (s10fl / 流量 :mod (s10pf / 排洪-01))
        :temporal (s10hh / 后 :op1 (s10th / temporal-quantity :quant 3 :unit 小时))
        :aspect performance))

# ::snt 11
(s11a / and
    :op1 (s11p / 预告-01
        :ARG0 (s11g / government-organization :name (s11gn / name :op1 "港府"))
        :ARG1 (s11fl / 排洪-01
            :temporal (s11zl / date-entity :time 00h00m)
            :aspect performance)
        :temporal (s11d / date-entity :day 7 :time 23h44m)
        :aspect performance)
    :op2 (s11z / 指-02
        :ARG0 (s11o / 官员)
        :ARG1 (s11tt / 提早-01
            :ARG1 (s11jie / 接获-01
                :ARG0 s11g
                :ARG1 (s11tz / 通知-01
                    :ARG0 (s11sz / city :name (s11szn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11m / temporal-quantity :quant 45 :unit 分钟)
            :aspect performance)
        :aspect performance)
    :op3 (s11lian / 联络-01
        :ARG0 s11o
        :ARG1 (s11bm / 部门 :quant 各)
        :ARG2 (s11zb / 准备-01 :ARG0 s11o)
        :aspect performance)
    :op4 (s11bb / 表示-01
        :ARG0 s11o
        :ARG1 (s11rel / 关系
            :mod 直接
            :polarity -
            :ARG1 (s11and / and
                :op1 (s11wj / 浸-01
                    :ARG2 (s11sw / 水)
                    :aspect process)
                :op2 (s11pq / 排洪-01 :aspect performance)))
        :aspect performance))

# ::snt 12
(s12a / and
    :op1 (s12x / 形容-03
        :ARG0 (s12g / government-organization :name (s12gn / name :op1 "港府"))
        :ARG1 (s12r / 雨势 :possessor (s12h / city :name (s12hn / name :op1 "香港")))
        :ARG2 (s12y / 遇-01
            :ARG1 s12r
            :frequency (s12rt / rate-entity-91
                :ARG1 1
                :ARG3 (s12tt / temporal-quantity :quant 500 :unit 年))
            :aspect habitual)
        :aspect performance)
    :op2 (s12z / 应对-01
        :ARG0 s12g
        :mod 难以
        :manner (s12sz / 提早-01 :mod 大幅 :aspect performance)
        :cause (s12p / 概率 :quant 千分之二
            :mod (s12ct / 达到-01
                :ARG1 (s12ys / 雨势 :mod 如此)
                :frequency (s12yr2 / rate-entity-91
                    :ARG1 1
                    :ARG2 (s12nn / temporal-quantity :quant 1 :unit 年))
                :aspect performance))
        :aspect performance)
    :op3 (s12j / 按照-01
        :ARG1 (s12jz / 记载-01
            :ARG1 (s12yy / 雨量 :mod 过往))
        :aspect performance))

# ::snt 13
(s13a / 说-01
    :ARG0 (s13c / person
        :name (s13cn / name :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13g / government-organization :name (s13gn / name :op1 "政务司"))
            :ARG3 司长))
    :ARG1 (s13and / and
        :op1 (s13d / 大-01
            :ARG1 (s13rain / 雨势)
            :degree (s13x / 非常)
            :aspect state)
        :op2 (s13yk / 遇-01
            :ARG1 (s13ta / 它 :refer-person 3rd :refer-number singular)
            :frequency (s13rt / rate-entity-91
                :ARG1 1
                :ARG3 (s13tt / temporal-quantity :quant 500 :unit 年))
            :aspect habitual)
        :op3 (s13yu / and
            :op1 (s13big / 大-01
                :ARG1 (s13yv / 雨)
                :mod 又
                :aspect state)
            :op2 (s13sud / 突然-00
                :ARG1 s13yv
                :mod 又
                :aspect state))
        :op4 (s13lo / 低-01
            :ARG1 (s13cd / 程度
                :mod (s13pr / 预测-01 :ARG1 s13ta :mod 可))
            :degree (s13ver / 很)
            :aspect state)
        :op5 (s13pg / 预告-01
            :ARG0 (s13wm / 我们 :refer-person 1st :refer-number non-singular)
            :mod 无法
            :mod 大幅
            :manner (s13yy2 / 应对-01
                :ARG1 (s13ty / natural-disaster
                    :name (s13tyn / name :op1 "苏拉")
                    :temporal (s13bf / 之前))
                :mod 如
                :aspect performance)
            :aspect performance)
        :quote s13a))

# ::snt 14
(s14a / and
    :snt1 (s14s / and
        :op1 (s14b / but-91
            :ARG1 (s14bs / and
                :op1 (s14c / 宣布-01
                    :ARG0 (s14g / 政府)
                    :ARG1 (s14q / 启动-01
                        :ARG0 s14g
                        :ARG1 (s14st / 状况 :mod 极端)
                        :aspect performance)
                    :temporal (s14t / date-entity :dayperiod 清晨 :time 05h30m)
                    :aspect performance)
                :op2 (s14yq / 要求-02
                    :ARG0 s14g
                    :ARG1 (s14sc / 学校 :quant 所有)
                    :ARG2 (s14tk / 停课-01 :ARG0 s14sc :aspect performance)
                    :aspect performance))
            :ARG2 (s14hu / 呼吁-01
                :ARG0 s14g
                :ARG1 (s14e / 雇主)
                :ARG2 (s14cn / 参考-01
                    :ARG0 s14e
                    :ARG1 (s14tf / 情况 :mod 台风)
                    :ARG2 (s14an / 安排-01 :ARG1 (s14wk / 工作 :mod 弹性))
                    :aspect performance)
                :mod 只
                :aspect performance))
        :op2 (s14fa / 发出-01
            :ARG0 s14g
            :ARG1 (s14zl / 指引
                :ARG0-of (s14zz / 指-02
                    :ARG1 (s14bn / 要求-02
                        :polarity -
                        :mod 应
                        :ARG1 (s14yy / 雇员
                            :mod (s14wai / 外 :op1 (s14bye / 人员 :mod 必要)))
                        :ARG2 (s14ret / 返回-01
                            :ARG1 s14yy
                            :goal (s14dd / 地点 :mod 工作))
                        :aspect performance)
                    :aspect performance))
            :mod 另
            :temporal (s14lt / 直至 :op1 (s14dt / date-entity :dayperiod 早上 :time 07h00m))
            :aspect performance))
    :snt2 (s14h / and
        :op1 (s14jie / 解释-01
            :ARG0 (s14dj / 当局)
            :ARG1 (s14id / identity-91
                :ARG1 (s14gz / 指引)
                :ARG2 (s14bc / 资料 :mod 补充))
            :aspect performance)
        :op2 (s14zh / 指-02
            :ARG0 s14dj
            :ARG1 (s14yx / 有效-01 :ARG1 (s14jzz / 机制))
            :mod 又
            :aspect performance)
        :op3 (s14hz / 回应-01
            :ARG0 s14dj
            :polarity -
            :mod 正面
            :ARG1 (s14wh / 作出-01
                :polarity -
                :mod 一并
                :ARG0 s14dj
                :ARG1 (s14yq3 / 要求-02 :ARG0 s14dj)
                :temporal (s14tt2 / 时
                    :op1 (s14qi / 启动-01 :ARG0 s14dj :ARG1 s14st))
                :reason (s14uu / umr-unknown)
                :aspect performance)
            :aspect performance)))

# ::snt 15
(s15a / and
    :op1 (s15u / 使用-01
        :ARG1 (s15s / 系统
            :mod 紧急
            :mod 短讯
            :quant "一亿五千万"
            :unit 港元
            :ARG1-of (s15bj / 搭建-01))
        :polarity -
        :temporal (s15z / 中 :op1 暴雨)
        :aspect performance)
    :op2 (s15sy / 说-01
        :ARG0 (s15y / person
            :name (s15yn / name :op1 "卓永兴")
            :ARG1-of (s15hr / have-org-role-91
                :ARG2 (s15gv / government-organization :name (s15gn / name :op1 "政务司"))
                :ARG3 (s15fs / 司长 :mod 副)))
        :ARG1 (s15rk / 认为-01
            :ARG0 (s15wo / 我 :refer-person 1st :refer-number singular)
            :ARG1 (s15kn / and
                :op1 (s15kz / 知道-01
                    :ARG0 (s15gg / 公众 :quant 所有 :mod 清醒)
                    :ARG1 (s15xg / 降-01
                        :ARG1 (s15bx / 暴雨)
                        :aspect performance)
                    :mod 都
                    :aspect state)
                :op2 (s15ss / 使用-01
                    :ARG1 s15s
                    :mod (s15bh / 必要 :polarity -)
                    :purpose (s15gg2 / 告知-01
                        :ARG0 s15s
                        :ARG1 (s15qq / 情况 :mod 明显 :mod 如此)
                        :ARG2 (s15cit / 市民))
                    :aspect performance)
                :quote s15sy)
            :aspect performance)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1r)
        (s1r :overlap s1o)
        (s1o :overlap s1m)
        (s1o :overlap s1w)
        (s1q :overlap s1t)
        (document-creation-time :before s1q)
        (s1q :overlap s1f)
        (s1f :overlap s1yr)
        (document-creation-time :before s2dd)
        (s2dd :overlap s2d)
        (s2d :overlap s2i)
        (s2d :overlap s2f)
        (s2d :overlap s2q)
        (document-creation-time :before s3d)
        (s3d :overlap s3s)
        (s3s :overlap s3f)
        (s3s :overlap s3p)
        (document-creation-time :before s4p)
        (s4p :overlap s4r)
        (s4r :overlap s4x)
        (s4x :overlap s4py)
        (s4p :overlap s4n)
        (s4n :overlap s4cl)
        (document-creation-time :before s5f)
        (s5f :overlap s5mx)
        (s5f :overlap s5n)
        (document-creation-time :before s6s)
        (s6s :overlap s6t)
        (s6s :overlap s6w)
        (document-creation-time :before s6z)
        (s6z :overlap s6inj)
        (document-creation-time :before s6day)
        (s6day :overlap s6inj)
        (s6inj :overlap s6ss)
        (s6inj :overlap s6bad)
        (document-creation-time :before s7d)
        (s7d :overlap s7lu)
        (s7lu :overlap s7b)
        (s7b :overlap s7l)
        (s7l :overlap s7y)
        (document-creation-time :before s8i)
        (s8i :overlap s8e)
        (s8i :overlap s8k)
        (s8i :overlap s8sp)
        (s8i :overlap s8kai)
        (s8e :overlap s8w)
        (document-creation-time :before s9d)
        (s9d :overlap s9l)
        (s9l :overlap s9c)
        (s9c :overlap s9yy)
        (document-creation-time :before s10t)
        (s10t :overlap s10b)
        (s10b :overlap s10k)
        (s10k :overlap s10p)
        (s10k :overlap s10tm)
        (s10b :overlap s10j)
        (s10j :overlap s10hh)
        (s10j :overlap s10pf)
        (document-creation-time :before s11d)
        (s11d :overlap s11p)
        (s11p :overlap s11fl)
        (s11fl :overlap s11zl)
        (s11p :overlap s11z)
        (s11z :overlap s11tt)
        (s11tt :overlap s11jie)
        (s11tt :overlap s11m)
        (s11jie :overlap s11tz)
        (s11p :overlap s11lian)
        (s11lian :overlap s11zb)
        (s11p :overlap s11bb)
        (s11bb :overlap s11wj)
        (s11bb :overlap s11pq)
        (document-creation-time :before s12x)
        (s12x :overlap s12y)
        (s12x :overlap s12z)
        (s12z :overlap s12ct)
        (s12z :overlap s12sz)
        (s12x :overlap s12j)
        (document-creation-time :before s13a)
        (s13a :overlap s13yk)
        (document-creation-time :overlap s13d)
        (s13a :overlap s13big)
        (s13a :overlap s13sud)
        (document-creation-time :overlap s13lo)
        (s13lo :overlap s13pr)
        (s13a :overlap s13pg)
        (s13pg :overlap s13yy2)
        (document-creation-time :before s14t)
        (s14t :overlap s14c)
        (document-creation-time :before s14c)
        (s14c :overlap s14q)
        (s14c :overlap s14yq)
        (s14yq :overlap s14tk)
        (s14c :overlap s14hu)
        (s14hu :overlap s14cn)
        (s14c :after s14fa)
        (s14dt :overlap s14fa)
        (s14fa :overlap s14zz)
        (s14zz :overlap s14bn)
        (s14bn :overlap s14ret)
        (document-creation-time :before s14jie)
        (s14jie :overlap s14zh)
        (s14jie :overlap s14hz)
        (s14hz :overlap s14wh)
        (s14wh :overlap s14qi)
        (document-creation-time :before s15u)
        (document-creation-time :before s15sy)
        (s15u :overlap s15z)
        (s15sy :overlap s15rk)
        (s15rk :overlap s15kz)
        (s15kz :overlap s15xg)
        (s15rk :overlap s15ss)
        (s15ss :overlap s15gg2)
        (document-creation-time :before s15bj))
    :modal ((root :modal author)
        (author :full-affirmative s1r)
        (author :full-affirmative s1o)
        (author :full-affirmative s1m)
        (author :full-affirmative s1w)
        (author :full-affirmative s1q)
        (author :full-affirmative s1f)
        (author :full-affirmative s1yr)
        (author :full-affirmative s2d)
        (author :full-affirmative s2i)
        (author :full-affirmative s2f)
        (author :full-affirmative s3s)
        (author :full-affirmative s3f)
        (author :full-affirmative s3p)
        (author :full-affirmative s4p)
        (author :full-affirmative s4r)
        (author :full-affirmative s4n)
        (author :full-affirmative s4cl)
        (author :full-affirmative s5f)
        (author :full-affirmative s5mx)
        (author :full-affirmative s6s)
        (author :full-affirmative s6t)
        (author :full-negative s6w)
        (author :full-affirmative s6z)
        (author :full-affirmative s6inj)
        (author :full-affirmative s6ss)
        (author :full-affirmative s6bad)
        (author :full-affirmative s7lu)
        (author :full-affirmative s7b)
        (author :full-affirmative s8i)
        (author :full-affirmative s8e)
        (author :full-affirmative s8w)
        (author :full-affirmative s8k)
        (author :full-affirmative s8sp)
        (author :full-affirmative s8kai)
        (author :full-affirmative s9l)
        (author :full-affirmative s9c)
        (author :full-affirmative s10b)
        (author :full-affirmative s10k)
        (author :full-affirmative s10p)
        (author :full-affirmative s10j)
        (author :full-affirmative s11p)
        (author :full-affirmative s11fl)
        (author :full-affirmative s11z)
        (author :full-affirmative s11tt)
        (author :full-affirmative s11jie)
        (author :full-affirmative s11tz)
        (author :full-affirmative s11lian)
        (author :full-affirmative s11zb)
        (author :full-affirmative s11bb)
        (author :full-affirmative s11wj)
        (author :full-affirmative s11pq)
        (author :full-affirmative s12x)
        (author :full-affirmative s12y)
        (author :partial-negative s12z)
        (author :full-affirmative s12ct)
        (author :full-affirmative s12j)
        (author :full-affirmative s12sz)
        (author :full-affirmative s13a)
        (author :full-affirmative s13yk)
        (author :full-affirmative s13d)
        (author :full-affirmative s13big)
        (author :full-affirmative s13sud)
        (author :full-affirmative s13lo)
        (author :neutral-affirmative s13pr)
        (author :full-negative s13pg)
        (author :full-affirmative s13yy2)
        (author :full-affirmative s14c)
        (author :full-affirmative s14q)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14tk)
        (author :full-affirmative s14hu)
        (author :full-affirmative s14cn)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14zz)
        (author :neutral-negative s14bn)
        (author :neutral-negative s14ret)
        (author :full-affirmative s14jie)
        (author :full-affirmative s14zh)
        (author :full-negative s14hz)
        (author :full-negative s14wh)
        (author :full-affirmative s14qi)
        (author :full-negative s15u)
        (author :full-affirmative s15sy)
        (author :full-affirmative s15rk)
        (author :full-affirmative s15kz)
        (author :full-affirmative s15xg)
        (author :full-negative s15ss)
        (author :full-affirmative s15gg2)
        (author :full-affirmative s15bj))
    :coref ((s1h :same-entity s2h)
        (s2h :same-entity s12h)
        (s1s :same-entity s8sz)
        (s8sz :same-entity s10sz)
        (s10sz :same-entity s11sz)
        (s11g :same-entity s12g)
        (s1rn :same-entity s2rain)
        (s2rain :same-entity s6rain)
        (s6rain :same-entity s8rain)
        (s1yx :same-entity s12r)
        (s12r :same-entity s13rain)
        (s13rain :same-entity s13ta)
        (s1qq :same-entity s6q)
        (s6q :same-entity s14st)
        (s1d :same-entity s14dj)
        (s6g :same-entity s14g)
        (s5t :same-entity s7t)
        (s14zl :same-entity s14gz)
        (s1yr :same-event s12y)
        (s12y :same-event s13yk)
        (s1q :same-event s6s)
        (s6s :same-event s14q)
        (s1w :same-event s8w)
        (s8w :same-event s11wj)
        (s10p :same-event s11fl)
        (s11fl :same-event s11pq)))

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
  the gold has, you do not: 地 :part and; 多; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity; 小时; 极端; 形容-03 :ARG0 当局; 当局; 遇-01 :frequency temporal-quantity; 年
  you have, the gold does not: 倾泻-01 :aspect performance; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; 形容-03 :ARG0 政府; 政府; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 普遍; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91 ... (8 more)
  you have, the gold does not: and :op1 降-01; 云带 :mod 残留; 云带 :mod natural-disaster; name :op1 "海葵"; natural-disaster :mod 风暴; 降-01 :place 区; 区; 区 :mod 各; city :part 区; 降-01 :mod 普遍; 降-01 :aspect performance; and :op2 涌入-01; and; station :part 大堂 ... (6 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name; name :op1 "黄大仙"; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 邻近-01 :aspect state; 另; 个 ... (16 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod 黄大仙; 中心 :mod 邻近; 中心 :place 地铁站; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example 桌椅; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; 巴士; 电车; and :quant 所有; 所有; 所有 :mod 几乎; 几乎; and :place city; temporal-quantity :quant "数"; 小时 ... (8 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :quant 所有; 服务 :mod and; and; 服务 :place city; 暂停-01 :mod 几乎; temporal-quantity :quant 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; and :op3 需要-01; 站点 :quant 多; 站点 :possessor company ... (4 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 气象; 发出-01 :ARG1 信号; 警告; 暴雨; 信号 :mod and; and :op1 黄色; 黄色; and :op2 红色; 红色; and :op3 黑色; 黑色; identity-91 :ARG1 黑色; identity-91 ... (14 more)
  you have, the gold does not: organization :mod 气象机构; 发出-01 :ARG1 and; and :op1 信号; 信号 :mod 黄色; and :op2 信号; 信号; 信号 :mod 红色; 信号 :mod 警告; 信号 :mod 暴雨; and :op3 信号; 信号; 信号 :mod 黑色; 信号 :mod 警告; 信号 :mod 暴雨 ... (11 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 极端; 又; and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港; 港 :mod 全; 全; and :op2 上班-01; 大部分; 上班-01 :aspect state; 次; and :op2 指-02; identity-91 :ARG1 government-organization ... (18 more)
  you have, the gold does not: and :snt1 and; and :op2 停课-01; 学校 :mod 全; 学校 :place city; city; city :name name; name :op1 "香港"; and :op3 上班-01; 上班-01 :aspect performance; and :snt2 指-02; name; government-organization :mod 机构; and :op1 受伤-01; 受伤-01 :place 暴雨 ... (7 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; 高; 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity ... (10 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :mod rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 录得-01 :temporal between; between; between :op1 date-entity; date-entity :weekday 4; between :op2 date-entity; date-entity :time 00h00m ... (8 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 同样; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; 遭遇-01 :mod 同样; 同样; and :cause 遭遇-01 ... (13 more)
  you have, the gold does not: 影响-01 :mod 隔; 出入口 :mod 同样; station :part 出入口; station :place city-district; and :op3 困-01; 人 :quant 100; 人 :mod 约; 困-01 :ARG2 station; and :op4 停驶-00; 开往-01 :ARG1 city; 开往-01 :aspect performance; 停驶-00 :mod 要; 停驶-00 :aspect performance
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 毫米; 降雨量 :duration 小时; 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; 高; 新; have-degree-91 :range 以来; 以来; 以来 :op1 纪录; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :mod temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :place 当地; 创下-01 :mod 同样; 创下-01 :ARG1 纪录; have-degree-91 :ARG1 纪录; 创下-01 :aspect performance
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 小时; date-entity :weekday 星期五; 星期五; date-entity :dayperiod 午夜; 午夜
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect process; 开始-01 :temporal date-entity; 开始-01 :mod 会; 开始-01 :aspect performance; 加大-01 :ARG0 city; 流量 :mod 排洪; 加大-01 :mod 并; date-entity :weekday 5; date-entity :time 00h00m
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 00h00m; 排洪-01 :aspect activity; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG0 government-organization; 接获-01 :temporal 提早-01; 分钟; and :op2 联络-01; 联络-01 :ARG0 government-organization; 各; 联络-01 :ARG2 准备-02; 准备-02; 准备-02 :ARG0 s11x15 ... (14 more)
  you have, the gold does not: 排洪-01 :aspect process; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 官员; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG0 官员; 联络-01 :purpose 准备-01; 准备-01; 准备-01 :ARG0 官员; 准备-01 :aspect performance; 联络-01 :mod 并; and :op4 表示-01 ... (8 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 年; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 雨势 ... (23 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 形容-03 :aspect performance; and :op2 应对-01; 应对-01 :ARG0 government-organization; 应对-01 :mod 难以; 应对-01 :mod 大幅; 应对-01 :mod 提早; 应对-01 :aspect performance ... (9 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; 遇-01 :ARG1 大雨 ... (38 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; 说-01 :topic 大雨; 大雨 :mod 这; 大-01 :degree 非常; 遇-01 :ARG1 它; 它; 它 :refer-person 3rd; 它 :refer-number singular; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity ... (27 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: 启动-01 :ARG1 状况; 状况; 状况 :mod 极端; 极端; 清晨; 05h30m; 学校 :mod 所有; 所有; 雇主; 台风 :possessor 情况; 台风; 参考-01 :ARG2 作-01; 作-01; 作-01 :ARG0 雇主 ... (83 more)
  you have, the gold does not: 启动-01 :ARG0 政府; 学校 :quant 所有; 情况 :mod 台风; 参考-01 :ARG2 安排; 安排; 安排 :mod 弹性; 安排 :mod 工作; 参考-01 :mod 要; 呼吁-01 :mod 只; and :op3 发出-01; 发出-01; 发出-01 :ARG0 政府; 发出-01 :ARG1 指引; 指-02 :ARG0 指引 ... (20 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: and :op1 使用-01; 短讯; 短讯 :mod 紧急; 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; 港元; 使用-01 :temporal 暴雨; and :op2 说-01; 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person ... (19 more)
  you have, the gold does not: and :op1 搭建-01; 系统 :mod 紧急; 搭建-01 :instrument monetary-quantity; and :op2 使用-01; 使用-01 :place 暴雨; and :op3 说-01; 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 认为-01 :ARG0 我; 我 ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (present-reference :overlap 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (date-entity(s6) :contained 受伤-01(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (document-creation-time :before range-91(s7)); (range-91(s7) :contained 录得-01(s7)); (录得-01(s7) :before have-start-91(s7)) ... (110 more)
  you have, the gold does not: (document-creation-time :before 启动-01(s1)); (启动-01(s1) :overlap 形容-03(s1)); (document-creation-time :overlap 遇-01(s1)); (document-creation-time :before s13); (author :full-affirmative s13); (author :full-affirmative s10); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-01(s2)); (降-01(s2) :before 影响-01(s2)); (author :full-affirmative s13); (author :full-affirmative s10); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (author :full-affirmative s13); (author :full-affirmative s10); (station(s2) :same-entity 地铁站(s3)); (洪水(s2) :same-entity 洪水(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 直至(s4)); (直至(s4) :overlap 恢复-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (author :full-affirmative s13); (author :full-affirmative s10); (city(s2) :same-entity city(s4)); (company(s2) :same-entity company(s4)) ... (133 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 小时; 极端; 遇-01 :frequency temporal-quantity; 年
  you have, the gold does not: 出现-01 :ARG0 地方; 地方; 地方 :mod 多; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; 遇-01 :ARG1 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 普遍; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91 ... (9 more)
  you have, the gold does not: and :op1 降-01; 降-01 :mod 普遍; 降-01 :place 区; 区; 区 :mod 各; city :part 区; 云带 :mod 残留; 云带 :source natural-disaster; name :op1 "海葵"; 降-01 :aspect performance; and :op2 涌入-01; and; station :part 大堂; station :mod company ... (5 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state; 另; 个; identity-91 :aspect state ... (14 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :name name; 中心 :mod 邻近; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example 桌椅; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; 巴士; 电车; and :quant 所有; 所有; 所有 :mod 几乎; 几乎; and :place city; city; city :name name ... (13 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :quant 所有; 服务 :mod 几乎; 服务 :mod and; and; temporal-quantity :quant 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; 直至 :op1 date-entity; date-entity; date-entity :dayperiod 下午; and :op3 需要-01 ... (5 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 气象; 警告; 暴雨; 黄色; 红色; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; have-degree-91; have-degree-91 :ARG2 高; 高 ... (13 more)
  you have, the gold does not: organization :mod 机构; 机构; 机构 :mod 气象; None :ARG1 黑色; None; None :ARG2 高; None :ARG3 最; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 发出-01 :mod 相继; 维持-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant None; None ... (3 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 极端; 又; and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 全; and :op2 上班-01; 大部分; 上班-01 :aspect state; 次; and :op2 指-02; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 机构 ... (15 more)
  you have, the gold does not: and :snt1 and; and :op2 停课-01; 学校 :quant 全; 学校 :place 港; and :op3 上班-01; 上班-01 :aspect activity; and :snt2 指-02; government-organization :mod 机构; and :op1 受伤-01; 受伤-01 :place 暴雨; 受伤-01 :temporal date-entity; and :op2 送院-00; 送院-00 :ARG1 人; and :op3 严重-01 ... (2 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG1 雨量; 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91 ... (13 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG1 rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 雨量; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 录得-01 :temporal 至; 至; 至 :op1 date-entity; date-entity :dayperiod 晚上; 至 :op2 午夜 ... (11 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 同样; 出入口 :part station; 位于-01 :ARG0 station; 位于-01; 位于-01 :ARG1 city-district; 同样; and :cause 遭遇-01; and ... (15 more)
  you have, the gold does not: station :part 出入口; station :place city-district; and :op3 困-01; 人 :quant 约一百; 困-01 :ARG2 station; and :op4 停驶-00; 开往-01 :ARG1 city; 开往-01 :ARG2 地方; 地方; 地方 :quant 多; 停驶-00 :mod 要; 停驶-00 :aspect performance
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 毫米; 降雨量 :duration 小时; 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地 ... (1 more)
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 纪录; None :ARG1 纪录; None; None :ARG2 高; None :ARG3 新 ... (7 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; 流量 :aspect performance; 小时; 星期五; date-entity :dayperiod 午夜; 午夜
  you have, the gold does not: and :op1 表示-01; date-entity :time 00h00m; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 开始-01 :temporal date-entity; 开始-01 :aspect performance; 加大-01 :ARG0 city
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 00h00m; 排洪-01 :aspect activity; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 分钟; and :op2 联络-01; 联络-01 :ARG0 government-organization; 部门 :mod 各; 各 ... (20 more)
  you have, the gold does not: 排洪-01 :aspect performance; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG0 官员; 部门 :quant 各; 联络-01 :ARG2 准备-01; 准备-01; 准备-01 :ARG0 官员 ... (7 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 年; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 如此; rate-entity-91 :ARG3 temporal-quantity ... (17 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 遇-01 :ARG1 雨势; 形容-03 :aspect performance; and :op2 应对-01; 应对-01 :ARG0 government-organization; 应对-01 :mod 难以; 应对-01 :manner 提早-01; 提早-01 :mod 大幅 ... (12 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 司长; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; and :op2 提及-01 ... (47 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; 大-01 :ARG1 雨势; 大-01 :degree 非常; and :op2 遇-01; 遇-01 :ARG1 它; 它; 它 :refer-person 3rd; 它 :refer-number singular; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity ... (27 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: 极端; 清晨; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 所有; 要求-01 :aspect performance; 雇主; 台风 :possessor 情况; 台风 ... (58 more)
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; 情况 :mod 台风; 参考-01 :ARG2 安排-01; 安排-01 :ARG1 工作; 工作; 工作 :mod 弹性 ... (41 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯; 短讯 :mod 紧急; 紧急; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :unit 港元; 港元; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; 说-01 :ARG0 individual-person; individual-person; individual-person :name name ... (27 more)
  you have, the gold does not: 系统 :mod 紧急; 系统 :quant "一亿五千万"; 系统 :unit 港元; 使用-01 :temporal 中; 中; 中 :op1 暴雨; 说-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 认为-01 :ARG0 我; 我 ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (present-reference :overlap 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (残留-01(s2) :overlap 影响-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (author :full-affirmative identity-91(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (date-entity(s6) :contained 受伤-01(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (document-creation-time :before range-91(s7)); (range-91(s7) :contained 录得-01(s7)) ... (104 more)
  you have, the gold does not: (启动-01(s1) :overlap temporal-quantity(s1)); (document-creation-time :before 启动-01(s1)); (启动-01(s1) :overlap 形容-03(s1)); (形容-03(s1) :overlap 遇-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 影响-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (恢复-01(s4) :overlap 直至(s4)); (直至(s4) :overlap date-entity(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (发出-01(s5) :overlap 内(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 上班-01(s6)); (指-02(s6) :overlap 受伤-01(s6)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 受伤-01(s6)); (受伤-01(s6) :overlap 送院-00(s6)); (受伤-01(s6) :overlap 严重-01(s6)); (暴雨(s2) :same-entity 暴雨(s6)); (情况(s1) :same-entity 情况(s6)) ... (111 more)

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
(s1r / and
    :op1 (s1c / 称为-01
        :mod 也
        :ARG1 (s1w / 内战
            :mod 缅甸
            :temporal (s1z / 至今
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1a / and
            :op1 (s1g / 革命
                :mod 缅甸
                :mod 春季)
            :op2 (s1b / 保卫战
                :mod 人民))
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1n / 内战
            :quant 1
            :unit 场
            :mod 持续
            :ARG0-of (s1ac / 伴随-01
                :ARG1 (s1nl / 内乱
                    :mod 缅甸
                    :mod 长期)
                :aspect state)))
    :op3 (s1e / 升级-01
        :ARG0 s1nl
        :cause (s1ca / and
            :op1 (s1m / 政变
                :mod 军事
                :temporal s1d)
            :op2 (s1f / 镇压-01
                :ARG1 (s1h / 活动
                    :mod 抗议
                    :ARG1-of (s1ho / 反对-01
                        :ARG1 s1m))
                :mod 暴力
                :aspect performance))
        :mod 大幅
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2r / and
    :op1 (s2a / 不战而降-01
        :ARG0 (s2s / 士兵
            :quant 数千
            :unit 名)
        :temporal (s2j / 截至
            :op1 (s2d / date-entity :year 2024 :month 2))
        :aspect performance)
    :op2 (s2b / 包括-01
        :ARG0 s2s
        :ARG1 (s2g / 将军
            :quant 6
            :unit 名
            :part-of (s2m / 国防军
                :mod 缅甸
                :mod (s2p / 政权
                    :mod 该)))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家
        :quant 1
        :unit 群)
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3m / 军队
                :mod 缅军)
            :mod 仍然
            :aspect state)
        :op2 (s3q2 / 精良-01
            :ARG0 s3m
            :aspect state)
        :op3 (s3h / have-91
            :ARG1 s3m
            :ARG2 (s3y / and
                :op1 (s3l / 盟友
                    :mod 外部)
                :op2 (s3r / 资源
                    :mod 经济))))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4un / name :op1 "联合国"))
    :ARG1 (s4a / and
        :op1 (s4x / exist-91
            :ARG1 (s4c / country
                :name (s4cn / name :op1 "缅甸"))
            :ARG2 (s4p / 人
                :quant 1760万)
            :temporal (s4l / 以来
                :op1 (s4bc / 政变
                    :temporal (s4d2 / date-entity :year 2021 :month 2))))
        :op2 (s4n2 / 需要-01
            :ARG0 s4p
            :ARG1 (s4aid / 援助
                :mod 人道)
            :aspect state)
        :op3 (s4f / 流离失所-01
            :ARG0 (s4p2 / 人
                :quant 160万)
            :place (s4in / 境内)
            :aspect state)
        :op4 (s4dm / 摧毁-01
            :ARG1 (s4b / 建筑
                :quant (55000 :mod 超过)
                :unit 座
                :mod 民用)
            :aspect performance))
    :temporal (s4t / 截至
        :op1 (s4d / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5e / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5p / 人
            :quant 4万多)
        :ARG1 (s5nb / 邻国
            :example (s5c / and
                :op1 (s5c1 / country
                    :name (s5n1 / name :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n2 / name :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n3 / name :op1 "泰国"))))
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
            :place (s6zh / 周围
                :op1 (s6gv / 政府
                    :mod 民族团结))
            :aspect process)
        :temporal (s6h / 后
            :op1 (s6c / 政变)
            :mod (s6m / temporal-quantity :quant 几 :unit 月))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6x / 进攻-01
            :ARG0 s6o
            :ARG1 (s6j / 军政府)
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod 大片
        :ARG1-of (s7j / 稀少-01
            :ARG1 (s7pop / 人口)
            :aspect state))
    :temporal (s7d / 到
        :op1 (s7dd / date-entity :year 2022))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8e / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8g / 军政府)
        :place (s8v / and
            :op1 (s8vi / 村庄
                :quant 许多)
            :op2 (s8t / 城镇))
        :aspect performance)
    :ARG1 (s8d / 驱逐-01
        :ARG1 (s8p / 人
            :quant 数万)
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
            :ARG3 (s9z / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9c / 控制-01
            :ARG1 (s9t / 镇区
                :quant (三分之一 :mod 超过))
            :mod 稳定
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 指出-01
    :ARG0 (s10o / 观察员
        :mod 独立)
    :ARG1 (s10a / and
        :op1 (s10h / 高-02
            :ARG1 (s10n / 数字
                :mod 实际)
            :mod 可能
            :mod 要
            :degree (s10d / 得多)
            :aspect state)
        :op2 (s10c / have-concession-91
            :ARG1 (s10k / 控制-01
                :ARG0 (s10m / 缅军)
                :ARG1 (s10z / 镇区
                    :quant 72
                    :unit 个
                    :part-of (s10y / 镇区
                        :quant 330
                        :unit 个))
                :mod 只
                :mod 仍
                :aspect state)
            :ARG2 (s10q / 包括-01
                :ARG0 (s10x / 镇区
                    :mod 这些)
                :ARG1 (s10v / 中心
                    :quant 所有
                    :mod 主要
                    :mod 人口)
                :aspect state)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11r / have-concession-91
    :ARG1 (s11c / 控制-01
        :ARG0 (s11mm / 缅军)
        :ARG1 (s11l / 领土
            :part-of (s11g / 国
                :mod 该)
            :quant (40 :mod 不到))
        :temporal (s11d / 截至
            :op1 (s11dd / date-entity :year 2023 :month 10))
        :aspect state)
    :ARG2 (s11k / 坚称-01
        :ARG0 (s11t / 他们
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s11z / 控制-01
            :ARG0 s11t
            :ARG1 (s11zz / 乡镇
                :quant (三分之二 :mod 约)
                :part-of (s11q / 乡镇
                    :quant 330
                    :unit 个
                    :part-of s11g))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12p / 占领-01
        :ARG0 (s12m / military
            :name (s12mn / name :op1 "钦兰" :op2 "国防军")
            :place (s12st / state
                :name (s12sn / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :mod 大部分
            :part-of s12st)
        :temporal (s12h / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :mod 仅
        :ARG1 (s12a / and
            :op1 (s12c / 地区
                :mod 城市)
            :op2 (s12l / 沿线
                :mod 印缅
                :mod 边境))
        :ARG2 (s12f / 分子
            :quant 少数
            :mod 顽固)))

# ::snt 13
# sentence level graph:
(s13r / and
    :op1 (s13m / 面临-01
        :ARG0 (s13c / 缅军)
        :ARG1 (s13p / 问题
            :mod 人力)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :ARG1-of (s13k / 开始-01
            :aspect performance)
        :aspect process)
    :op2 (s13q / 普遍-01
        :ARG1 (s13cs / 情况
            :mod (s13ca / and
                :op1 (s13kx / 开小差-00)
                :op2 (s13lw / 低落-01
                    :ARG1 (s13sg / 士气))))
        :degree (s13j / 极为)
        :aspect state)
    :op3 (s13h / 恰逢
        :op1 (s13f / 发动-01
            :ARG0 (s13ad / and
                :op1 (s13mil / military
                    :name (s13mn / name :op1 "人民" :op2 "防卫军"))
                :op2 (s13al / armed-organization
                    :name (s13an / name :op1 "三兄弟" :op2 "联盟")))
            :ARG1 (s13id / identity-91
                :ARG1 (s13g / 攻势
                    :mod 叛军
                    :mod 大规模)
                :ARG2 (s13w1 / war
                    :name (s13wn / name :op1 "1027" :op2 "行动")))
            :place (s13wx / 西部
                :part-of (s13g2 / 国
                    :mod 该))
            :aspect performance))
    :op4 (s13b / 成功-01
        :ARG1 (s13o / 占领-01
            :ARG0 s13w1
            :ARG1 (s13and / and
                :op1 (s13bj / 基地
                    :quant 80
                    :unit 个)
                :op2 (s13yd / 阵地
                    :quant 220
                    :unit 个
                    :mod 军政府)
                :op3 (s13ct / 城镇
                    :quant 几
                    :unit 个))
            :temporal (s13pre / 前
                :op1 (s13dd2 / date-entity :year 2023 :month 11 :day 28))
            :aspect performance)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14r / and
    :op1 (s14e / 发生-01
        :ARG1 (s14a / 反攻-01
            :quant 一系列
            :aspect performance)
        :temporal (s14dt / and
            :op1 (s14d1 / date-entity :year 2023 :month 10)
            :op2 (s14d2 / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s14inc / 包括-01
        :ARG0 s14a
        :ARG1 (s14op / and
            :op1 (s14w / war
                :name (s14wn / name :op1 "1111" :op2 "行动")
                :ARG0-of (s14wj / 围困-01
                    :ARG1 (s14c / city
                        :mod 首府
                        :part-of (s14st / state
                            :mod 州)
                        :name (s14cn / name :op1 "垒固"))
                    :aspect performance))
            :op2 (s14bf / 爆发-01
                :ARG0 (s14m / military
                    :ARG0-of (s14o / 反对-01
                        :ARG1 (s14g / 军政府)))
                :ARG1 (s14cf / 冲突)
                :mod 重新
                :place (s14pl / and
                    :op1 (s14ro / state
                        :name (s14rn / name :op1 "若开"))
                    :op2 (s14bei / 北部
                        :part-of (s14kn / state
                            :name (s14kn2 / name :op1 "钦")))))
            :aspect performance)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15c / 夺取-01
        :ARG0 (s15m / 武装
            :ARG0-of (s15o / 反对-01
                :ARG1 (s15g / 军政府)))
        :ARG1 (s15h / human-settlement
            :name (s15hn / name :op1 "高林")
            :mod 县级
            :part-of (s15r1 / local-region
                :name (s15rn / name :op1 "实皆")))
        :temporal (s15t1 / 上旬
            :op1 (s15d1 / date-entity :year 2023 :month 11))
        :manner (s15zh / 之下
            :op1 (s15y / 攻势
                :source (s15w / war
                    :name (s15wn / name :op1 "1027" :op2 "行动"))))
        :aspect performance)
    :op2 (s15b / 收复-01
        :ARG0 (s15mil / military
            :mod 军政府)
        :ARG1 s15h
        :temporal (s15hou / 后
            :op1 s15c)
        :aspect performance)
    :op3 (s15p / 占领-01
        :ARG0 s15m
        :ARG1 (s15cy / city
            :name (s15cn2 / name :op1 "老街")
            :mod 首府
            :part-of (s15s / state
                :name (s15sn / name :op1 "果敢")
                :mod 自治区))
        :temporal (s15t2 / 上旬
            :op1 (s15d2 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16c / 进行-01
        :ARG1 (s16w / war
            :name (s16wn / name :op1 "1027" :op2 "行动"))
        :ARG1-of (s16k / 继续-01
            :aspect performance)
        :temporal (s16hou / 后
            :op1 (s16s / 停火-01
                :ARG0 s16w
                :place (s16bei / 北部
                    :part-of (s16st / state
                        :name (s16stn / name :op1 "掸邦")))
                :aspect performance))
        :aspect activity)
    :op2 (s16f / 落入-01
        :ARG0 (s16d / 地区
            :example (s16mh / location
                :name (s16mhn / name :op1 "谬杭")))
        :ARG1 (s16sh / 手
            :possessor (s16mil / military
                :name (s16mn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16dd / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
        (s1c :overlap s1ac)
        (s1c :before s1e)
        (s1e :before s1f)
        (document-creation-time :before s1d)
        (document-creation-time :before s2a)
        (s2a :overlap s2b)
        (document-creation-time :before s2d)
        (s2d :overlap s2a)
        (document-creation-time :before s3w)
        (s3w :overlap s3q)
        (s3w :overlap s3q2)
        (document-creation-time :before s4e)
        (document-creation-time :before s4d)
        (s4d :overlap s4e)
        (s4e :overlap s4n2)
        (s4e :overlap s4f)
        (s4e :before s4dm)
        (document-creation-time :before s4l)
        (document-creation-time :before s5e)
        (s5e :before s5f)
        (document-creation-time :before s6k)
        (s6k :overlap s6u)
        (s6k :overlap s6f)
        (s6f :overlap s6x)
        (document-creation-time :before s7dd)
        (s7dd :overlap s7c)
        (s7c :overlap s7j)
        (document-creation-time :before s8e)
        (s8e :overlap s8a)
        (s8e :overlap s8d)
        (document-creation-time :before s9d)
        (s9d :overlap s9a)
        (s9a :before s9l)
        (s9l :overlap s9c)
        (document-creation-time :before s10r)
        (s10r :overlap s10h)
        (s10r :overlap s10k)
        (s10r :overlap s10q)
        (document-creation-time :before s11dd)
        (s11dd :overlap s11c)
        (s11c :overlap s11k)
        (s11k :overlap s11z)
        (document-creation-time :before s12h)
        (s12h :overlap s12p)
        (document-creation-time :before s13d)
        (s13d :overlap s13m)
        (s13m :overlap s13k)
        (s13d :overlap s13q)
        (s13d :overlap s13f)
        (s13f :after s13o)
        (document-creation-time :before s13dd2)
        (s13dd2 :before s13o)
        (s13o :overlap s13b)
        (document-creation-time :before s14d1)
        (document-creation-time :before s14d2)
        (s14d1 :overlap s14e)
        (s14d2 :overlap s14e)
        (s14e :overlap s14inc)
        (s14e :overlap s14a)
        (s14e :overlap s14wj)
        (s14e :overlap s14bf)
        (document-creation-time :before s15d1)
        (s15d1 :overlap s15c)
        (s15c :overlap s15o)
        (s15c :after s15b)
        (document-creation-time :before s15d2)
        (s15d2 :overlap s15p)
        (s15c :after s15p)
        (document-creation-time :before s16dd)
        (s16dd :overlap s16f)
        (s16c :overlap s16f)
        (s16c :overlap s16k)
        (s16c :before s16s))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1ac)
        (author :full-affirmative s1e)
        (author :full-affirmative s1f)
        (author :full-affirmative s1ho)
        (author :full-affirmative s2a)
        (author :full-affirmative s2b)
        (author :full-affirmative s3w)
        (author :full-affirmative s3q)
        (author :full-affirmative s3q2)
        (author :full-affirmative s4e)
        (author :full-affirmative s4n2)
        (author :full-affirmative s4f)
        (author :full-affirmative s4dm)
        (author :full-affirmative s5e)
        (author :full-affirmative s5f)
        (author :full-affirmative s6k)
        (author :full-affirmative s6u)
        (author :full-affirmative s6f)
        (author :full-affirmative s6x)
        (author :full-affirmative s7c)
        (author :full-affirmative s7j)
        (author :full-affirmative s8e)
        (author :full-affirmative s8a)
        (author :full-affirmative s8d)
        (author :full-affirmative s9a)
        (author :full-affirmative s9l)
        (author :full-affirmative s9c)
        (author :full-affirmative s10r)
        (author :neutral-affirmative s10h)
        (author :full-affirmative s10k)
        (author :full-affirmative s10q)
        (author :full-affirmative s11c)
        (author :full-affirmative s11k)
        (author :full-affirmative s11z)
        (author :full-affirmative s12p)
        (author :full-affirmative s13m)
        (author :full-affirmative s13k)
        (author :full-affirmative s13q)
        (author :full-affirmative s13f)
        (author :full-affirmative s13o)
        (author :full-affirmative s13b)
        (author :full-affirmative s14e)
        (author :full-affirmative s14a)
        (author :full-affirmative s14inc)
        (author :full-affirmative s14wj)
        (author :full-affirmative s14bf)
        (author :full-affirmative s15c)
        (author :full-affirmative s15b)
        (author :full-affirmative s15p)
        (author :full-affirmative s15o)
        (author :full-affirmative s16c)
        (author :full-affirmative s16k)
        (author :full-affirmative s16s)
        (author :full-affirmative s16f))
    :coref ((s1m :same-event s4bc)
        (s4bc :same-event s6c)
        (s3m :same-entity s10m)
        (s10m :same-entity s11mm)
        (s11mm :same-entity s13c)
        (s10z :subset-of s10y)
        (s11g :same-entity s13g2)
        (s4u :same-entity s5u)
        (s6o :same-entity s7o)
        (s6j :same-entity s8g)
        (s8g :same-entity s14g)
        (s14g :same-entity s15g)
        (s11mm :same-entity s11t)
        (s13w1 :same-event s15w)
        (s15w :same-event s16w)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :mod (s1ye / 也)
        :ARG1 (s1w / 内战
            :place (s1m / country
                :name (s1mn / name :op1 "缅甸"))
            :temporal (s1z / 至今
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1g / and
            :op1 (s1g1 / 革命
                :mod 春季
                :place s1m)
            :op2 (s1g3 / 保卫战
                :mod 人民))
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1w
        :ARG2 (s1w2 / 内战
            :quant 1
            :unit 场
            :ARG0-of (s1ch / 持续-01
                :aspect activity)
            :ARG0-of (s1ac / 伴随-01
                :ARG1 (s1ir / 内乱
                    :mod 长期
                    :place s1m)
                :aspect state))
        :aspect state)
    :op3 (s1up / 升级-01
        :ARG0 s1ir
        :mod 大幅
        :cause (s1ca / and
            :op1 (s1zb / 政变-00
                :mod 军事
                :temporal (s1y / date-entity :year 2021)
                :aspect performance)
            :op2 (s1cc / 镇压-01
                :ARG1 (s1ah / 活动
                    :mod (s1ky / 抗议-01
                        :ARG1 s1zb
                        :mod 反
                        :aspect activity))
                :mod 暴力
                :temporal (s1sh / 随后)
                :aspect performance))
        :aspect process))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 不战而降-01
        :ARG0 (s2s / 士兵
            :quant 数千
            :unit 名)
        :temporal (s2jz / 截至
            :op1 (s2d / date-entity :year 2024 :month 2))
        :aspect performance)
    :op2 (s2i / 包括-01
        :ARG0 s2s
        :ARG1 (s2j / 将军
            :quant 6
            :unit 名
            :part-of (s2m / military
                :name (s2mn / name :op1 "缅甸" :op2 "国防军")
                :mod (s2z / 政权
                    :mod (s2g / 该))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3ob / 观察家
        :quant 1
        :unit 群)
    :ARG1 (s3a / and
        :op1 (s3q / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3m / military
                    :name (s3mn / name :op1 "缅军")))
            :mod 仍然
            :aspect state)
        :op2 (s3p / 精良-01
            :ARG0 s3j
            :aspect state)
        :op3 (s3hv / 拥有-01
            :ARG0 s3j
            :ARG1 (s3r / and
                :op1 (s3al / 盟友
                    :mod 外部)
                :op2 (s3zy / 资源
                    :mod 经济))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4un / name :op1 "联合国"))
    :temporal (s4jz / 截至
        :op1 (s4d / date-entity :year 2023 :month 3))
    :ARG1 (s4b / and
        :op1 (s4y / have-91
            :ARG1 (s4m / country
                :name (s4mn / name :op1 "缅甸"))
            :ARG2 (s4p / 人
                :quant 1760万
                :ARG0-of (s4n / 需要-01
                    :ARG1 (s4h / 援助
                        :mod 人道)
                    :aspect state))
            :temporal (s4yl / 以来
                :op1 (s4zb / 政变
                    :temporal (s4dd / date-entity :year 2021 :month 2)))
            :aspect state)
        :op2 (s4lf / 流离失所-01
            :ARG1 (s4p2 / 人
                :quant 160万)
            :place (s4jx / 境内)
            :aspect state)
        :op3 (s4cd / 摧毁-01
            :ARG1 (s4bd / 建筑
                :quant (s4q / 55000
                    :mod (s4ch / 超过))
                :unit 座
                :mod 民用)
            :aspect performance))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5o / international-organization
        :name (s5on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5p / person
            :quant 4万多)
        :ARG1 (s5nb / 邻国
            :example (s5and / and
                :op1 (s5bg / country
                    :name (s5bgn / name :op1 "孟加拉"))
                :op2 (s5in / country
                    :name (s5inn / name :op1 "印度"))
                :op3 (s5th / country
                    :name (s5thn / name :op1 "泰国"))))
        :mod 已
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6k / 开始-01
        :ARG0 (s6o / 反对派)
        :ARG1 (s6l / 联合-01
            :ARG0 s6o
            :place (s6g / 政府
                :mod 民族
                :mod 团结)
            :mod 周围
            :aspect activity)
        :temporal (s6h / 后
            :op1 (s6zb / 政变)
            :duration (s6t / temporal-quantity
                :quant 几
                :unit 月))
        :aspect performance)
    :op2 (s6f / 发起-01
        :ARG0 s6o
        :ARG1 (s6j / 进攻-01
            :ARG0 s6o
            :ARG1 (s6g2 / 政府
                :mod 军)
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod 大片
        :mod (s7x / 稀少-01
            :ARG1 (s7pp / 人口)
            :aspect state))
    :temporal (s7d / 到
        :op1 (s7y / date-entity :year 2022))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8g / 政府
            :mod 军)
        :place (s8v / and
            :op1 (s8vc / 村庄
                :quant 许多)
            :op2 (s8ct / 城镇))
        :aspect performance)
    :ARG1 (s8e / 驱逐-01
        :ARG1 (s8pp / person
            :quant 数万)
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9pn / name :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9org / government-organization
                :name (s9orgn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9zh / 主席)))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG1 (s9t / 镇区
                :quant (s9f / 三分之一
                    :mod (s9ch / 超过)))
            :mod 稳定
            :aspect state)
        :aspect performance)
    :temporal (s9j / 际
        :op1 (s9d / date-entity :year 2023 :month 2)
        :mod (s9z / 周年
            :quant 2
            :unit 年
            :mod (s9zb / 政变)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :ARG0 (s10gc / 观察员
        :mod 独立)
    :ARG1 (s10a / and
        :op1 (s10h / 高-02
            :ARG1 (s10sh / 数字
                :mod 实际)
            :mod 可能
            :mod 要
            :degree (s10d / 得多)
            :aspect state)
        :op2 (s10k / 控制-01
            :ARG0 (s10m / military
                :name (s10mn / name :op1 "缅军"))
            :ARG1 (s10w / 镇区
                :quant 72
                :unit 个
                :part-of (s10zw / 镇区
                    :quant 330
                    :unit 个))
            :mod 只有
            :mod 仍
            :concession (s10b / 包括-01
                :ARG0 (s10zt / 镇区
                    :mod 这些)
                :ARG1 (s10z / 中心
                    :mod 人口
                    :mod 主要
                    :quant 所有)
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11k / 控制-01
    :ARG0 (s11m / military
        :name (s11mn / name :op1 "缅军"))
    :ARG1 (s11lt / 领土
        :quant (s11q / 40
            :mod (s11bd / 不到))
        :part-of (s11c / 国家
            :mod (s11g / 该)))
    :temporal (s11jz / 截至
        :op1 (s11d / date-entity :year 2023 :month 10))
    :concession (s11cj / 坚称-01
        :ARG0 (s11t / 他们
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s11k2 / 控制-01
            :ARG0 (s11zj / 自己
                :refer-person 3rd
                :refer-number plural)
            :ARG1 (s11zh / 乡镇
                :quant (s11sf / 三分之二
                    :mod (s11yu / 约))
                :part-of (s11zw / 乡镇
                    :quant 330
                    :unit 个
                    :part-of s11c))
            :aspect state)
        :aspect performance)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12q / military
            :name (s12qn / name :op1 "钦兰" :op2 "国防军"))
        :ARG1 (s12d / 地区
            :mod 大部分
            :part-of (s12cz / state
                :name (s12czn / name :op1 "钦邦")))
        :temporal (s12x / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12and / and
            :op1 (s12cs / 地区
                :mod 城市)
            :op2 (s12yb / 沿线
                :mod 边境
                :mod 印缅))
        :ARG2 (s12f / 分子
            :quant 少数
            :mod 顽固)
        :mod 仅
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13m1 / 面临-01
        :ARG0 (s13m / military
            :name (s13mn / name :op1 "缅军"))
        :ARG1 (s13pr / 问题
            :mod 人力)
        :ARG1-of (s13kt / 开始-01
            :aspect performance)
        :aspect state)
    :op2 (s13pb / 普遍-01
        :ARG0 (s13qk / 情况
            :mod (s13and / and
                :op1 (s13kx / 开小差-01
                    :aspect activity)
                :op2 (s13dl / 低落-01
                    :ARG1 (s13sq / 士气)
                    :aspect state)))
        :degree (s13jw / 极为)
        :aspect state)
    :op3 (s13fd / 发动-01
        :ARG0 (s13and2 / and
            :op1 (s13pdf / military
                :name (s13pdfn / name :op1 "人民" :op2 "防卫军"))
            :op2 (s13sbl / organization
                :name (s13sbln / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13jg / 进攻-01
            :ARG0 (s13bj / 叛军)
            :mod 大规模
            :aspect performance)
        :place (s13xb / 西部
            :part-of (s13gu / 国家
                :mod (s13gg / 该)))
        :temporal (s13qf / 恰逢
            :op1 (s13d / date-entity :year 2023 :month 10))
        :aspect performance)
    :op4 (s13i / identity-91
        :ARG1 s13jg
        :ARG2 (s13w / war
            :name (s13wn / name :op1 "1027" :op2 "行动"))
        :aspect state)
    :op5 (s13zl / 占领-01
        :ARG0 s13w
        :ARG1 (s13and3 / and
            :op1 (s13jd / 基地
                :quant 80
                :unit 个)
            :op2 (s13zd / 阵地
                :quant 220
                :unit 个
                :possessor (s13zjz / 政府
                    :mod 军))
            :op3 (s13cz / 城镇
                :quant 几
                :unit 个))
        :mod 成功
        :temporal (s13qz / 之前
            :op1 (s13d28 / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 发生-01
        :ARG0 (s14fg / 反攻-01
            :mod 一系列
            :aspect performance)
        :temporal (s14da / and
            :op1 (s14d10 / date-entity :year 2023 :month 10)
            :op2 (s14d11 / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s14b / 包括-01
        :ARG0 s14fg
        :ARG1 (s14and / and
            :op1 (s14w2 / war
                :name (s14w2n / name :op1 "1111" :op2 "行动")
                :ARG0-of (s14w / 围困-01
                    :ARG1 (s14lg / city
                        :name (s14lgn / name :op1 "垒固")
                        :mod 州
                        :mod 首府)
                    :aspect performance))
            :op2 (s14bf / 爆发-01
                :ARG0 (s14bd / 部队
                    :mod 反
                    :mod (s14zf / 政府
                        :mod 军))
                :ARG1 (s14cx / 冲突-01
                    :aspect activity)
                :place (s14and2 / and
                    :op1 (s14ruo / state
                        :name (s14ruon / name :op1 "若开"))
                    :op2 (s14qb / 北部
                        :part-of (s14qbz / state
                            :name (s14qbn / name :op1 "钦"))))
                :mod 重新
                :aspect performance))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15dq / 夺取-01
        :ARG0 (s15wz / armed-organization
            :mod 反
            :mod (s15zf / 政府
                :mod 军))
        :ARG1 (s15gl / city
            :name (s15gln / name :op1 "高林")
            :mod 县级
            :mod 城镇
            :part-of (s15sj / city-district
                :name (s15sjn / name :op1 "实皆")
                :mod 地区)
            :ARG1-of (s15sf / 收复-01
                :ARG0 (s15bd2 / 部队
                    :mod (s15jz / 政府
                        :mod 军))
                :temporal (s15hou / 后)
                :aspect performance))
        :cause (s15gx / 攻势
            :source (s15w15 / war
                :name (s15w15n / name :op1 "1027" :op2 "行动")))
        :temporal (s15sx / 上旬
            :part-of (s15d23 / date-entity :year 2023 :month 11))
        :aspect performance)
    :op2 (s15zl / 占领-01
        :ARG0 s15wz
        :ARG1 (s15lj / city
            :name (s15ljn / name :op1 "老街")
            :mod 首府
            :part-of (s15gk / state
                :name (s15gkn / name :op1 "果敢" :op2 "自治区")))
        :temporal (s15sx2 / 上旬
            :part-of (s15d24 / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16jx / 进行-01
        :ARG1 (s16w16 / war
            :name (s16w16n / name :op1 "1027" :op2 "行动"))
        :ARG1-of (s16cx / 继续-01
            :temporal (s16hou / 后
                :op1 (s16tz / 停火-01
                    :ARG0 s16w16
                    :place (s16bm / 北部
                        :part-of (s16sb / state
                            :name (s16sbn / name :op1 "掸邦")))
                    :aspect performance))
            :aspect state)
        :aspect activity)
    :op2 (s16lr / 落入-01
        :ARG0 (s16dq / 地区
            :example (s16mh / city
                :name (s16mhn / name :op1 "谬杭")))
        :ARG1 (s16sh / 手
            :possessor (s16ark / military
                :name (s16arkn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16d / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1c)
        (s1c :overlap s1ch)
        (s1c :overlap s1ac)
        (s1c :overlap s1i)
        (document-creation-time :overlap s1z)
        (document-creation-time :before s1d)
        (document-creation-time :before s1up)
        (s1up :before s1cc)
        (s1cc :overlap s1sh)
        (s1up :before s1zb)
        (document-creation-time :before s1y)
        (s1y :overlap s1zb)
        (s1zb :overlap s1ky)
        (document-creation-time :before s2d)
        (s2d :before s2b)
        (s2b :overlap s2i)
        (document-creation-time :before s2jz)
        (document-creation-time :before s3w)
        (s3w :overlap s3q)
        (s3w :overlap s3p)
        (s3w :overlap s3hv)
        (document-creation-time :before s4d)
        (s4d :overlap s4e)
        (document-creation-time :before s4jz)
        (s4e :overlap s4y)
        (s4e :overlap s4n)
        (s4e :overlap s4lf)
        (s4e :overlap s4cd)
        (document-creation-time :before s4dd)
        (s4dd :overlap s4zb)
        (document-creation-time :overlap s4yl)
        (document-creation-time :before s5b)
        (s5b :overlap s5f)
        (document-creation-time :before s6k)
        (s6k :overlap s6l)
        (s6k :overlap s6f)
        (s6f :overlap s6j)
        (document-creation-time :before s6zb)
        (s6k :overlap s6h)
        (s6h :overlap s6t)
        (document-creation-time :before s7d)
        (s7d :overlap s7k)
        (s7d :overlap s7y)
        (document-creation-time :before s8c)
        (s8c :overlap s8a)
        (s8c :overlap s8e)
        (document-creation-time :before s9a)
        (s9a :overlap s9l)
        (s9l :overlap s9k)
        (s9a :before s9zb)
        (document-creation-time :before s9d)
        (s9d :overlap s9a)
        (s9d :overlap s9j)
        (s9d :overlap s9z)
        (document-creation-time :before s10p)
        (s10p :overlap s10h)
        (s10p :overlap s10k)
        (s10k :overlap s10b)
        (document-creation-time :before s11jz)
        (document-creation-time :before s11d)
        (s11d :overlap s11k)
        (s11k :overlap s11cj)
        (s11cj :overlap s11k2)
        (document-creation-time :before s12x)
        (s12x :overlap s12o)
        (s12x :overlap s12e)
        (document-creation-time :before s13d)
        (s13d :overlap s13m1)
        (s13d :overlap s13fd)
        (document-creation-time :before s13qf)
        (s13m1 :overlap s13kt)
        (s13m1 :overlap s13pb)
        (s13pb :overlap s13kx)
        (s13pb :overlap s13dl)
        (s13fd :overlap s13jg)
        (s13fd :overlap s13i)
        (document-creation-time :before s13zl)
        (s13d28 :before s13zl)
        (document-creation-time :before s13d28)
        (document-creation-time :before s13qz)
        (document-creation-time :before s14d10)
        (document-creation-time :before s14d11)
        (s14d10 :overlap s14f)
        (s14d11 :overlap s14f)
        (document-creation-time :before s14f)
        (s14f :overlap s14fg)
        (s14f :overlap s14b)
        (s14b :overlap s14w)
        (s14b :overlap s14bf)
        (s14bf :overlap s14cx)
        (document-creation-time :before s15d23)
        (s15d23 :overlap s15sx)
        (s15d23 :overlap s15dq)
        (s15dq :overlap s15gx)
        (s15dq :after s15sf)
        (s15sf :overlap s15hou)
        (document-creation-time :before s15d24)
        (s15d24 :overlap s15sx2)
        (s15d24 :overlap s15zl)
        (document-creation-time :before s15zl)
        (document-creation-time :before s16tz)
        (s16cx :before s16tz)
        (s16cx :overlap s16jx)
        (s16cx :overlap s16hou)
        (document-creation-time :before s16d)
        (s16d :overlap s16lr))
    :modal ((root :modal author)
        (author :full-affirmative s1c)
        (author :full-affirmative s1ch)
        (author :full-affirmative s1ac)
        (author :full-affirmative s1up)
        (author :full-affirmative s1cc)
        (author :full-affirmative s1zb)
        (author :full-affirmative s1ky)
        (author :full-affirmative s1i)
        (author :full-affirmative s2b)
        (author :full-affirmative s2i)
        (author :full-affirmative s3w)
        (author :full-affirmative s3q)
        (author :full-affirmative s3p)
        (author :full-affirmative s3hv)
        (author :full-affirmative s4e)
        (author :full-affirmative s4y)
        (author :full-affirmative s4n)
        (author :full-affirmative s4lf)
        (author :full-affirmative s4cd)
        (author :full-affirmative s4zb)
        (author :full-affirmative s5b)
        (author :full-affirmative s5f)
        (author :full-affirmative s6k)
        (author :full-affirmative s6l)
        (author :full-affirmative s6f)
        (author :full-affirmative s6j)
        (author :full-affirmative s6zb)
        (author :full-affirmative s7k)
        (author :full-affirmative s8c)
        (author :full-affirmative s8a)
        (author :full-affirmative s8e)
        (author :full-affirmative s9a)
        (author :full-affirmative s9l)
        (author :full-affirmative s9k)
        (author :full-affirmative s9zb)
        (author :full-affirmative s10p)
        (author :neutral-affirmative s10h)
        (author :full-affirmative s10k)
        (author :full-affirmative s10b)
        (author :full-affirmative s11k)
        (author :full-affirmative s11cj)
        (author :full-affirmative s11k2)
        (author :full-affirmative s12o)
        (author :full-affirmative s12e)
        (author :full-affirmative s13m1)
        (author :full-affirmative s13kt)
        (author :full-affirmative s13pb)
        (author :full-affirmative s13kx)
        (author :full-affirmative s13dl)
        (author :full-affirmative s13fd)
        (author :full-affirmative s13jg)
        (author :full-affirmative s13i)
        (author :full-affirmative s13zl)
        (author :full-affirmative s14f)
        (author :full-affirmative s14fg)
        (author :full-affirmative s14b)
        (author :full-affirmative s14w)
        (author :full-affirmative s14bf)
        (author :full-affirmative s14cx)
        (author :full-affirmative s15dq)
        (author :full-affirmative s15sf)
        (author :full-affirmative s15zl)
        (author :full-affirmative s15gx)
        (author :full-affirmative s16tz)
        (author :full-affirmative s16cx)
        (author :full-affirmative s16jx)
        (author :full-affirmative s16lr))
    :coref ((s1m :same-entity s4m)
        (s4m :same-entity s11c)
        (s11c :same-entity s13gu)
        (s3m :same-entity s10m)
        (s10m :same-entity s11m)
        (s11m :same-entity s11t)
        (s11t :same-entity s11zj)
        (s11zj :same-entity s13m)
        (s1zb :same-event s4zb)
        (s4zb :same-event s6zb)
        (s6zb :same-event s9zb)
        (s5o :subset-of s4u)
        (s6o :same-entity s7o)
        (s6g2 :same-entity s8g)
        (s8g :same-entity s13zjz)
        (s13zjz :same-entity s14zf)
        (s14zf :same-entity s15zf)
        (s15zf :same-entity s15jz)
        (s13w :same-event s15w15)
        (s15w15 :same-event s16w16)
        (s13jg :same-event s15gx)
        (s9t :subset-of s10zw)
        (s10zw :same-entity s10zt)
        (s12cz :same-entity s14qbz)))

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
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name; name :op1 "缅甸"; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 也; war :temporal 至今-01 ... (43 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :mod 缅甸; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod 缅甸; 革命 :mod 春季; and :op2 保卫战; 保卫战; 保卫战 :mod 人民; and :op2 identity-91 ... (21 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and :op1 士兵; 名; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; name; name :op1 "缅甸"; name :op2 "国防军"; 政权 :possessor organization; 该 ... (6 more)
  you have, the gold does not: and :op1 不战而降-01; 不战而降-01 :ARG0 士兵; and :op2 包括-01; 包括-01; 包括-01 :ARG0 士兵; 包括-01 :ARG1 将军; 国防军 :part 将军; 国防军; 国防军 :mod 缅甸; 国防军 :mod 政权; 包括-01 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 群; and :op1 and; 军队 :part military; military; military :name name; name; name :op1 "缅军"; 装备 :ARG0 精良-01; 装备; and :mod 仍然; 仍然; and :op2 have-91; have-91 :ARG0 军队; have-91 :ARG1 and ... (4 more)
  you have, the gold does not: 军队 :mod 缅军; 强大-01 :mod 仍然; 精良-01 :ARG0 军队; and :op3 have-91; have-91 :ARG1 军队; have-91 :ARG2 and
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 人道; and :op2 流离失所-01; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人 ... (14 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 country; exist-91 :ARG2 人; 人 :quant 1760万; exist-91 :temporal 以来; 以来; 以来 :op1 政变; 政变; 政变 :temporal date-entity; and :op2 需要-01; 需要-01 :ARG0 人; and :op3 流离失所-01; 流离失所-01 :ARG0 人 ... (6 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance
  you have, the gold does not: 逃往-01 :ARG0 人; 人 :quant 4万多; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization; government-organization :name name; name; name :op1 "民族"; name :op2 "团结"; name :op3 "政府"; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity ... (10 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG0 反对派; 开始-01 :ARG1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 政府; 政府; 政府 :mod 民族团结; 联合-03 :aspect process; 开始-01 :temporal 后; 后 :op1 政变; 政变 ... (4 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :aspect performance
  you have, the gold does not: 领土 :mod 大片; 稀少-01 :ARG1 领土; 稀少-01 :ARG1 人口; 稀少-01 :aspect state; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; and :quant 许多; 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 村庄 :quant 许多; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 人; 人 :quant 数万
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: 承认-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一; 三分之一 :mod 超过; 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 稳定 ... (7 more)
  you have, the gold does not: 承认-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 person; 镇区 :quant None; None; None :mod 超过; 控制-01 :mod 稳定; 控制-01 :aspect state
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 独立; 实际; 要; 可能; and :op2 控制-01; 个; 镇区 :mod 只有; 只有; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330; implicit-argument :unit 个; 个; 控制-01 :concession 包括-01 ... (9 more)
  you have, the gold does not: and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 镇区 :part 镇区; 镇区 :quant 330; 镇区 :unit 个; 控制-01 :mod 只; 控制-01 :aspect state; have-concession-91 :ARG2 包括-01; 包括-01 :ARG0 镇区; 镇区; 镇区 :mod 这些; 包括-01 :ARG1 中心; 指出-01 :aspect performance
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; percentage-entity; percentage-entity :value 40; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己 ... (11 more)
  you have, the gold does not: 国 :part 领土; 国; 国 :mod 该; 领土 :quant None; None; None :mod 不到; 控制-01 :aspect state; 坚称-01 :ARG0 他们; 他们; 他们 :refer-person 3rd; 他们 :refer-number plural; 坚称-01 :ARG1 控制-01; 控制-01; 控制-01 :ARG0 他们 ... (10 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 地区 :quant 大部分; 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; exist-91 :ARG1 分子; 顽固; 少数; exist-91 :place and; and :op1 城市; 城市; 城市 :mod 地区 ... (9 more)
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; 地区 :mod 大部分; state :part 地区; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :mod 印缅; 沿线 :mod 边境; exist-91 :ARG2 分子
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; 面临-01 :ARG0 military; name :op1 "缅军"; 人力; 面临-01 :aspect state; 情况 :ARG0 普遍-01; 低落-01 :ARG0 士气; and :temporal 恰逢; military; military :name name; name :op3 "PDF"; and :op2 military; military; military :name name ... (27 more)
  you have, the gold does not: 面临-01 :ARG0 缅军; 缅军; 面临-01 :aspect process; 普遍-01 :ARG1 情况; 低落-01 :ARG1 士气; and :op3 恰逢; and :op2 armed-organization; armed-organization; armed-organization :name name; 发动-01 :ARG1 identity-91; 发动-01 :place 西部; 国 :part 西部; 国; 国 :mod 该 ... (10 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and :op1 military; military :name name; name :op2 "邦"; and :op2 state; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city ... (16 more)
  you have, the gold does not: and :op1 发生-01; 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :quant 一系列; 反攻-01 :aspect performance; 发生-01 :temporal and; and :op1 date-entity; date-entity :month 10; and :op2 date-entity; date-entity; date-entity :year 2023; date-entity :month 11; and :op2 包括-01; 包括-01 ... (23 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级; 县级 ... (23 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 反对-01 :ARG0 武装; 反对-01; 反对-01 :ARG1 军政府; 军政府; 夺取-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; human-settlement :mod 县级; local-region :part human-settlement; local-region; local-region :name name; name :op1 "实皆" ... (25 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name; 落入-01 :ARG1 military; 落入-01 :time date-entity
  you have, the gold does not: and; and :op1 进行-01; 继续-01 :aspect performance; 停火-01 :ARG0 war; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; and :op2 落入-01; 地区 :example location; location; location :name name; 落入-01 :ARG1 手 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (document-creation-time :before 坚称-01(s11)); (document-creation-time :before 控制-01(s11)) ... (19 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (称为-01(s1) :overlap 伴随-01(s1)); (称为-01(s1) :before 升级-01(s1)); (升级-01(s1) :before 镇压-01(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 反对-01(s1)); (document-creation-time :before 不战而降-01(s2)); (不战而降-01(s2) :overlap 包括-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 不战而降-01(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 精良-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-01(s4)); (估计-01(s4) :before 摧毁-01(s4)); (document-creation-time :before 以来(s4)); (政变(s1) :same-event 政变(s4)); (表示-01(s5) :before 逃往-01(s5)); (international-organization(s4) :same-entity international-organization(s5)); (document-creation-time :before 开始-01(s6)); (开始-01(s6) :overlap 联合-03(s6)); (开始-01(s6) :overlap 发起-01(s6)); (发起-01(s6) :overlap 进攻-01(s6)); (author :full-affirmative 开始-01(s6)) ... (71 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 场 ... (34 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :place country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; and :op1 革命; 革命; 革命 :mod 春季; 革命 :place country; and :op2 保卫战; 保卫战; 保卫战 :mod 人民; and :op2 identity-91 ... (26 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and :op1 士兵; 名; 数千; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; 名 ... (2 more)
  you have, the gold does not: and :op1 不战而降-01; 不战而降-01 :ARG0 士兵; and :op2 包括-01; 包括-01; 包括-01 :ARG0 士兵; 包括-01 :ARG1 将军; military :part 将军; military; military :name name; military :mod 政权; 包括-01 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: 群; and :op1 and; 军队 :part military; 装备 :ARG0 精良-01; 装备; and :mod 仍然; 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; 外部; 经济 ... (1 more)
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; 精良-01 :ARG0 军队; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; and :op1 需要-01; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人; 民用 ... (9 more)
  you have, the gold does not: 截至 :op1 date-entity; and :op1 have-91; have-91; have-91 :ARG1 country; have-91 :ARG2 人; 人 :quant 1760万; 需要-01 :ARG0 人; have-91 :temporal 以来; 以来; 以来 :op1 政变; 政变; 政变 :temporal date-entity; have-91 :aspect state; 流离失所-01 :ARG1 人 ... (2 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance
  you have, the gold does not: 逃往-01 :ARG0 person; person; person :quant 4万多; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01 :place government-organization; government-organization; government-organization :name name; name; name :op1 "民族"; name :op2 "团结"; name :op3 "政府"; government-organization :mod 周围; 周围; consecutive :op2 发起-01; 进攻-01 :ARG1 军政府; 军政府 ... (9 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG0 反对派; 联合-01 :place 政府; 政府; 政府 :mod 民族; 政府 :mod 团结; 联合-01 :mod 周围; 开始-01 :temporal 后; 后 :op1 政变; 政变; 后 :duration temporal-quantity; temporal-quantity :unit 月; and :op2 发起-01 ... (4 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :aspect performance
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 稀少-01; 稀少-01 :ARG1 人口; 稀少-01 :aspect state; 控制-01 :aspect state
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; 袭击-01 :ARG0 军政府; 军政府; and :quant 许多; 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; 数万; have-quant-91 :unit 人; 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 袭击-01 :ARG0 政府; 政府; 政府 :mod 军; 村庄 :quant 许多; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 person; person; person :quant 数万
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG2 organization; organization; organization :name name; 控制-01 :aspect performance; 控制-01 :manner 稳定; 稳定; 承认-01 :temporal date-entity; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际
  you have, the gold does not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 individual-person; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 际; 际 :op1 date-entity; 际 :mod 周年; 周年 :quant 2; 周年 :unit 年; 周年 :mod 政变; 政变
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: 独立; 实际; 要; 可能; 控制-01 :ARG0 缅军; 缅军; 个; 镇区 :mod 只有; 只有; 镇区 :part implicit-argument; implicit-argument; implicit-argument :quant 330; implicit-argument :unit 个; 个 ... (9 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 镇区 :part 镇区; 镇区 :quant 330; 镇区 :unit 个; 控制-01 :mod 只有; 包括-01 :ARG0 镇区; 镇区; 镇区 :mod 这些; 包括-01 :ARG1 中心; 控制-01 :aspect state ... (1 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; percentage-entity; percentage-entity :value 40; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; have-concession-91 :ARG2 坚称-01 ... (13 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :quant 40; 40; 40 :mod 不到; 不到; 国家 :part 领土; 国家; 国家 :mod 该; 该; 控制-01 :concession 坚称-01 ... (19 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 地区 :quant 大部分; 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; exist-91 :ARG1 分子; 顽固; 少数; exist-91 :place and; and :op1 城市; 城市; 城市 :mod 地区 ... (8 more)
  you have, the gold does not: 地区 :mod 大部分; state :part 地区; state; state :name name; name :op1 "钦邦"; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :mod 边境; 沿线 :mod 印缅; exist-91 :ARG2 分子
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; 人力; 面临-01 :temporal date-entity; 情况 :ARG0 普遍-01; and :op1 开小差-00; 开小差-00; 低落-01 :ARG0 士气; and :temporal 恰逢; 恰逢 :op1 发动-01; name :op3 "PDF"; and :op2 military; military; military :name name; 发动-01 :ARG1 攻势 ... (24 more)
  you have, the gold does not: 普遍-01 :ARG0 情况; and :op1 开小差-01; 开小差-01; 开小差-01 :aspect activity; 低落-01 :ARG1 士气; 低落-01 :aspect state; and :op3 发动-01; and :op2 organization; organization; organization :name name; 发动-01 :ARG1 进攻-01; 进攻-01; 进攻-01 :ARG0 叛军; 进攻-01 :mod 大规模 ... (17 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 一系列; 反攻 :place and; and :op1 military; military; military :name name; name :op2 "邦"; and :op2 state; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and ... (16 more)
  you have, the gold does not: and :op1 发生-01; 发生-01 :ARG0 反攻-01; 反攻-01; 反攻-01 :mod 一系列; 反攻-01 :aspect performance; 发生-01 :temporal and; and :op1 date-entity; date-entity :month 10; and :op2 date-entity; date-entity; date-entity :year 2023; date-entity :month 11; and :op2 包括-01; 包括-01 ... (22 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (21 more)
  you have, the gold does not: 夺取-01 :ARG0 armed-organization; armed-organization; armed-organization :mod 反; armed-organization :mod 政府; 政府; 政府 :mod 军; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; city :mod 城镇; city-district :part city; city-district; city-district :name name ... (23 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name; 落入-01 :ARG1 military; 落入-01 :time date-entity
  you have, the gold does not: and; and :op1 进行-01; 继续-01 :temporal 后; 停火-01 :ARG0 war; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 继续-01 :aspect state; and :op2 落入-01; 地区 :example city; city; city :name name ... (5 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (document-creation-time :before 坚称-01(s11)); (document-creation-time :before 控制-01(s11)); (author :full-affirmative 控制-02(s11)) ... (16 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (称为-01(s1) :overlap 持续-01(s1)); (称为-01(s1) :overlap 伴随-01(s1)); (称为-01(s1) :overlap identity-91(s1)); (document-creation-time :overlap 至今(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :before 升级-01(s1)); (升级-01(s1) :before 镇压-01(s1)); (镇压-01(s1) :overlap 随后(s1)); (升级-01(s1) :before 政变-00(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 政变-00(s1)); (政变-00(s1) :overlap 抗议-01(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 政变-00(s1)); (author :full-affirmative 抗议-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :before 不战而降-01(s2)); (不战而降-01(s2) :overlap 包括-01(s2)); (document-creation-time :before 截至(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 强大-01(s3)); (写道-01(s3) :overlap 精良-01(s3)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 拥有-01(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)) ... (121 more)

In the lists of differences, relations are written with concepts in place of variables: `parent :role child`; a concept alone is a node.

## Tools

You have two tools. `search_guidelines` searches the full UMR guidelines: the gold was annotated by them, and the specification above is only a short extract. `propbank_lookup` gives the PropBank rolesets (senses and numbered roles) of a lemma; language is "zh".

## How to work

1. Go through the differences and summarize the annotator's errors: which mistakes it makes in both runs and in several documents, which are one-off, and, if there are notes, which come from a point of the notes that is wrong or misleading.
2. Call `search_guidelines` for the points you found, one search per point, and `propbank_lookup` where a point is about a sense or its roles. Do this before you write: do not skip this step.
3. Decide what to change in the notes as they stand: what to **modify** (a point that is wrong, unclear or too narrow), what to **add** (a point that is missing), what to **delete** (a point that the gold contradicts, that repeats the specification or another point, or that did not help).

- The notes are a list of bullet points: every line starts with `- ` and makes one point.
- Decide for yourself, point by point, whether a point is best written as a general rule or as a recorded case (particular words or a construction with the correct annotation): whichever will help most on other documents.
- The notes are never rewritten as a whole: whatever your edits do not touch stays exactly as it is. Make the edits the errors call for, each for an error you found.
- The notes come after the specification; do not repeat what the specification already says.
- The annotator reads the notes in full before every annotation. Notes that grow too long may become hard to follow.

## Your answer

First a section `## Errors`: the errors you found, one bullet each. Then a section `## Edits` holding one JSON list in a ```json block and nothing after it. Each edit is an object:

- `{"op": "modify", "old": "<a whole line of the notes, copied exactly>", "new": "- <the line as it should read>", "why": "<one line, like a commit message>"}`
- `{"op": "add", "new": "- <the new line>", "why": "..."}`
- `{"op": "delete", "old": "<a whole line of the notes, copied exactly>", "why": "..."}`

An edit whose `old` is not exactly one line of the notes is not applied. An empty list is a valid answer.
