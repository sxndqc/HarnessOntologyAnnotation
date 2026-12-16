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
  - A second top-level graph, a comment line in the middle of a graph, or an unbalanced parenthesis makes the sentence fail, and can make the rest of the document fail too.
- Concepts never contain spaces. `1760 万`, `村庄 和 城镇`, `国家 行政 委员会`, `仅 有 少数 顽固分子` and `高 得 多` all broke the parse.
  - Write a coordination as `(a / and :op1 村庄 :op2 城镇)`.
  - Write a multi-word name as a named entity, one `:opN` per token.
  - Write a number with 万 as one token (`1760万`) or in digits (17600000).
- Use only roles that exist in the spec. Invented roles such as `:op-list`, `:quant-approx`, `:quant-of`, `:end-state` break the scoring. Never use `:location` (write `:place`), `:poss` (write `:possessor`) or `:time` outside a date-entity.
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
  - Plain 政府 and 当局 are not named entities: write `(g / 政府)`.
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
  - "X 是 (一间/一个) Y" equating copula: `identity-91` (ARG1 X, ARG2 Y). Never write `是-01`. "最大股东为 X" is also `identity-91`.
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
  - 因为/由于: `have-cause-91` or `:cause`.
  - 所以/因此/有见于…: `have-reason-91` (ARG1 result, ARG2 reason).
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
- With aspectual verbs (开始, 继续, 坚持) the main verb is the head and the aspectual verb hangs off it: 开始面临问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续进行 → `进行-01 :ARG1-of (继续-01)`; 坚持温书 → `温书 :ARG1-of 坚持-01`.
- 受 X 影响, Y: Y is the head and the influence is its cause: `(降-01 … :cause (影响-01 :ARG0 X))`. Do not make 影响-01 the root with Y as its ARG1.
- Superlatives and records: 最高 / 新高 / 最高级别 → `X :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最))` (or `:ARG3 新`). Do not write a single concept 最高 or 新高. 首次 → `:ord (ordinal-entity :value 1 :unit 次)`.
- Do not convert approximate or comparative numbers into more-than, less-than or percentage values. 4万多 → `:quant 4万多`; 超过三分之一 → `:quant (三分之一 :mod 超过)`; 超过55,000 → `:quant (55000 :mod 超过)`; 一亿五千万港元 → `:quant "一亿五千万"`.
- 水浸 (flooding) → `(x / 浸-01 :ARG2 (w / 水) :aspect process)`, not a single concept 水浸.

## Edits so far (most recent last)

- applied add: gold writes 申请/计划/限制 as plain nouns here
- applied modify: gold puts ARG0 on 启 and gives 播 habitual
- applied modify: gold uses :overlap between a date and its event
- applied modify: annotator overused present-reference; gold anchors these on DCT
- applied modify: run 2 made a star from the first mention; gold chains consecutive mentions
- applied add: run 2 wrote 11h30m for a night-time slot
- applied add: run 1 used partial-affirmative for 必须; gold full-affirmative
- applied add: both runs mishandled 北洋政府/国民政府: name nodes or a split token
- applied add: both runs lost whole subtrees to variable-less nodes
- applied modify: run 2 wrote have-org-role-92 in two documents despite the note
- applied add: gold uses adjective predicates where both runs wrote have-mod-91
- applied add: gold keeps degree words lexically; runs used the intensifier value or :mod
- applied add: runs dropped 无法/不得不/可能, which the gold keeps as :mod
- applied add: gold heads on the main verb; runs made 开始/继续/坚持 the head
- applied add: both runs inverted the 受…影响 construction
- applied add: gold decomposes superlatives and first-time
- applied add: runs wrote more-than / 33.3% / 150000000 where the gold keeps the Chinese words
- applied modify: run 1 again shortened 称为/写道/逃往
- applied modify: runs reused the antecedent variable for 他/其 within a sentence
- applied add: gold writes this the same way three times in doc 4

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
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1t / company :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1tv / 电视台 :quant 1 :unit 间 :mod 收费 :place (s1c / country :name (s1cn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01 :ARG0 s1t :medium (s1l / language :name (s1ln / name :op1 "普通话")) :temporal (s1sh / 时段 :mod 大部分) :aspect habitual)
    :op3 (s1s / 设-01 :ARG0 s1t :ARG1 (s1sl / 时段 :mod (s1y / 节目 :mod (s1yy / and :op1 (s1k / language :name (s1kn / name :op1 "韩语")) :op2 (s1v / language :name (s1vn / name :op1 "越南语"))))) :aspect state))

# ::snt 2
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东 :mod 最大 :possessor (s2t / 台 :mod (s2d / 该)))
        :ARG2 (s2c / company :name (s2cn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团") :part-of (s2p / company :name (s2pn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2s / 设-01 :ARG1 (s2hq / 总部) :ARG3 (s2lz / city :name (s2lzn / name :op1 "列治文") :part-of (s2rg / local-region :name (s2rgn / name :op1 "大" :op2 "温哥华" :op3 "地区")) :part-of (s2bc / province :name (s2bcn / name :op1 "卑诗省"))) :aspect state)
    :op3 (s2sy / 设-01 :ARG1 (s2fb / 分部) :ARG3 (s2lsh / city :name (s2lshn / name :op1 "列治文山") :part-of (s2rg2 / local-region :name (s2rg2n / name :op1 "大" :op2 "多伦多" :op3 "地区")) :part-of (s2ont / province :name (s2ontn / name :op1 "安大略省"))) :aspect state))

# ::snt 3
(s3a / and
    :op1 (s3s / 设-01 :ARG0 (s3t / 台 :mod (s3d / 该)) :ARG1 (s3ch / 频道 :quant 2 :unit 条) :temporal (s3x / 现时) :aspect state)
    :op2 (s3i / identity-91
        :ARG1 (s3c1 / 频道 :mod 主 :ARG1-of (s3b1 / 播放-01 :manner 标清 :aspect habitual))
        :ARG2 (s3c2 / 台 :name (s3cn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台") :ARG1-of (s3b2 / 播放-01 :manner 高清 :aspect habitual))
        :aspect state)
    :op3 (s3r / 接收-01 :ARG1 s3c1 :mod 可 :place (s3qg / 国家 :mod 全国) :instrument (s3and / and :op1 (s3yx / 电视 :mod 有线) :op2 (s3kd / 电视 :mod 宽带) :op3 (s3wx / 电视 :mod 卫星)) :aspect state)
    :op4 (s3q / 启-01 :ARG0 s3c2 :ARG1 (s3pb / 播放-01 :ARG0 s3c2 :place (s3sy / 系统 :mod (s3kd2 / 电视 :mod 宽带) :possessor (s3bl / company :name (s3bln / name :op1 "贝尔" :op2 "公司"))) :aspect habitual) :temporal (s3ci / 初期) :aspect performance))

# ::snt 4
(s4a / and
    :op1 (s4d / 不同-01 :ARG0 (s4ch / 频道 :quant 2 :unit 条 :possessor (s4t / company :name (s4n / name :op1 "城市" :op2 "电视"))))
    :op2 (s4b / 播放-01 :ARG0 s4ch :manner (s4ps / 各自) :instrument (s4sig / 讯号 :mod 同一) :place (s4qq / 全国) :aspect habitual)
    :op3 (s4c / 设-01 :polarity - :ARG0 s4t :ARG1 (s4cj / and :op1 (s4v1 / 版 :mod (s4r1 / country-region :name (s4r1n / name :op1 "加东"))) :op2 (s4v2 / 版 :mod (s4r2 / country-region :name (s4r2n / name :op1 "加西")))) :aspect state))

# ::snt 5
(s5z / 追溯-02 :ARG0 (s5h / 历史 :possessor (s5c / company :name (s5cn / name :op1 "城市" :op2 "电视"))) :ARG1 (s5w / company :name (s5wn / name :op1 "世界" :op2 "电视") :place (s5cy / city :name (s5cyn / name :op1 "温哥华"))) :mod 可 :aspect state)

# ::snt 6
(s6a / and
    :op1 (s6c / 创办-01 :ARG0 (s6l / individual-person :name (s6ln / name :op1 "刘" :op2 "天均")) :ARG1 (s6t / 台 :mod (s6d / 该)) :aspect performance)
    :op2 (s6g / 获-01 :ARG0 s6t :ARG1 (s6li / 牌照 :mod 地区性 :mod (s6tv / 电视 :mod 收费) :ARG1-of (s6f / 发放-01 :ARG0 (s6cr / government-organization :name (s6crn / name :op1 "CRTC")))) :temporal (s6y / date-entity :year 1982) :aspect performance)
    :op3 (s6q / 启-01 :ARG0 s6t :ARG1 (s6bo / 播放-01 :ARG0 s6t :aspect habitual) :temporal (s6yy / 同年) :aspect performance))

# ::snt 7
(s7a / and
    :op1 (s7x / 限于-02 :ARG0 (s7fw / 范围 :mod (s7gb / 广播-01 :ARG0 s7wt :aspect habitual)) :ARG1 (s7bc / province :name (s7bcn / name :op1 "卑诗省")) :aspect state)
    :op2 (s7s / 服务-01 :ARG0 s7wt :ARG1 (s7mn / 社群 :mod 少数 :mod 族裔 :place s7bc) :medium (s7y / 语言 :example (s7and / and :op1 (s7lc / language :name (s7lcn / name :op1 "粤语")) :op2 (s7lg / language :name (s7lgn / name :op1 "国语")) :op3 (s7lp / language :name (s7lpn / name :op1 "旁遮普语")))) :aspect habitual)
    :op3 (s7sh / 设-01 :ARG1 (s7hq / 总部) :ARG3 (s7gb2 / street :name (s7gbn / name :op1 "甘比" :op2 "街") :part-of (s7cv / city :name (s7cvn / name :op1 "温哥华"))) :aspect state)
    :op4 (s7wt / company :name (s7wtn / name :op1 "世界" :op2 "电视")))

# ::snt 8
(s8a / and
    :op1 (s8t1 / 允许-01 :polarity - :ARG1 (s8gb / 台 :mod (s8d / 该) :mod 当年) :ARG2 (s8bg / 播放-01 :ARG1 (s8ad / 广告) :aspect habitual) :aspect state)
    :op2 (s8in / 来自-01 :ARG0 (s8sr / 收入) :ARG1 (s8sf / 收费-01 :ARG1 (s8hs / 户 :mod 定义) :aspect habitual) :aspect state)
    :op3 (s8lim / 取消-01 :ARG1 (s8xl / 限制 :mod 此) :temporal (s8y / date-entity :year 1992) :aspect performance))

# ::snt 9
(s9a / but-91
    :ARG1 (s9ap / 申请-01 :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视")) :ARG1 (s9l1 / 牌照 :mod 全国性 :mod 收费 :mod (s9tv / 电视 :medium (s9lg / language :name (s9lgn / name :op1 "中文")))) :ARG2 (s9cr / government-organization :name (s9crn / name :op1 "CRTC")) :temporal (s9y1 / date-entity :year 1983) :aspect performance)
    :ARG2 (s9bp / 批-01 :ARG0 (s9g / 政府) :ARG1 (s9yy / 予-01 :ARG1 (s9lc / 牌照 :mod 此) :ARG2 (s9co / company :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司") :ARG1-of (s9cb / 创办-01 :ARG0 (s9zj / individual-person :name (s9zjn / name :op1 "章" :op2 "建国")) :place (s9tr / city :name (s9trn / name :op1 "多伦多")) :aspect performance) :ARG1-of (s9jc / 简称-00 :ARG2 (s9zh / company :name (s9zhn / name :op1 "中文" :op2 "电视")))) :aspect performance) :temporal (s9y2 / date-entity :year 1984) :aspect performance))

# ::snt 10
(s10a / and
    :op1 (s10see / 见-01 :ARG1 (s10cy / 处于-01 :ARG0 (s10ye / 业 :mod 广播 :mod 电视 :place (s10cn / country :name (s10cnn / name :op1 "加拿大"))) :ARG1 (s10qj / 阶段 :mod 起步) :temporal (s10dd / 当年) :aspect state))
    :op2 (s10rs / 认为-01 :ARG0 (s10g1 / 政府) :ARG1 (s10sz / 支持-01 :ARG0 (s10dq / local-region :name (s10dqn / name :op1 "温哥华" :op2 "地区")) :ARG1 (s10tv / 电视台 :quant 2 :unit 间 :ARG1-of (s10jz / 竞争-01 :ARG0 s10tv :mod 相互) :medium (s10lg / language :name (s10lgn / name :op1 "中文"))) :mod 难以 :aspect state) :aspect state)
    :op3 (s10rr / have-reason-91 :ARG1 (s10jr / 加入-02 :ARG0 s10g1 :ARG1 (s10tk / 条款) :ARG2 (s10pz / 牌照 :possessor (s10zw / company :name (s10zwn / name :op1 "中文" :op2 "电视"))) :aspect performance) :ARG2 s10rs)
    :op4 (s10xz / 限制-02 :ARG0 s10tk :ARG1 (s10tt / 台 :mod 该) :ARG2 (s10ld / 落地-01 :polarity - :place (s10bc / province :name (s10bcn / name :op1 "卑诗省")) :temporal (s10ly / temporal-quantity :quant 2 :unit 年) :aspect performance) :aspect performance)
    :op5 (s10wh / 维持-01 :ARG0 (s10wt / company :name (s10wtn / name :op1 "世界" :op2 "电视")) :ARG1 (s10dw / 地位 :possessor s10wt :mod 唯一) :aspect state))

# ::snt 11
(s11a / and
    :op1 (s11xb / 宣布-01 :ARG0 (s11sj / company :name (s11sjn / name :op1 "新" :op2 "时代" :op3 "集团") :possessor (s11fy / person :name (s11fyn / name :op1 "冯永发") :mod 华裔 :place (s11wh / city :name (s11whn / name :op1 "温哥华")))) :ARG1 (s11gs / 收购-01 :ARG0 s11sj :ARG1 (s11zc / 资产 :possessor (s11zw / company :name (s11zwn / name :op1 "中文" :op2 "电视"))) :companion (s11lt / company :name (s11ltn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")) :mod (s11cz / 斥资-01 :ARG2 (s11ya / monetary-quantity :quant 925万 :unit 加元)) :aspect performance) :temporal (s11y / date-entity :year 1992) :aspect performance)
    :op2 (s11gt / 收购-01 :ARG0 s11sj :ARG1 (s11gtv / company :name (s11gtn / name :op1 "国泰" :op2 "电视")) :instrument (s11ya2 / monetary-quantity :quant 380万 :unit 元) :temporal (s11tm / 同时) :aspect performance))

# ::snt 12
(s12a / and
    :op1 (s12b / 批-01 :ARG0 (s12cr / government-organization :name (s12crn / name :op1 "CRTC")) :ARG1 (s12jy / 交易 :quant 2 :unit 项) :temporal (s12d / and :op1 (date-entity :year 1993 :month 10) :op2 (date-entity :year 1993 :month 12)) :mod 分别 :aspect performance)
    :op2 (s12jg / 进行-01 :ARG0 (s12lt / 台 :quant 2) :ARG1 (s12cz / 改组-01 :ARG1 s12lt :mod 亦 :temporal 随后 :aspect performance) :aspect performance)
    :op3 (s12c1 / 改为-01 :ARG1 (s12l1 / 牌照 :mod 地区性 :mod 电视 :ARG0-of (s12sh / 属-02 :ARG1 (s12gt2 / company :name (s12gtn / name :op1 "国泰" :op2 "电视")) :mod 原)) :ARG2 (s12cy / company :name (s12cyn / name :op1 "城市" :op2 "电视")) :aspect performance)
    :op4 (s12c2 / 改为-01 :ARG1 (s12l2 / 牌照 :mod 全国性 :mod 电视 :ARG0-of (s12sh2 / 属-02 :ARG1 (s12zw / company :name (s12zwn / name :op1 "中文" :op2 "电视")) :mod 原)) :ARG2 (s12xs / company :name (s12xsn / name :op1 "新" :op2 "时代" :op3 "电视")) :aspect performance))

# ::snt 13
(s13a / and
    :op1 (s13j / 继续-01 :ARG1 (s13x / 限于-02 :ARG0 (s13c / company :name (s13cn / name :op1 "城市" :op2 "电视")) :ARG1 (s13pr / province :name (s13prn / name :op1 "卑诗省")) :ARG2 (s13bo / 广播-01 :ARG0 s13c) :aspect state) :aspect state)
    :op2 (s13h / 后 :op1 (s13g / 改组-01 :ARG1 s13c :aspect performance))
    :op3 (s13sv / 服务-01 :ARG0 s13c :ARG1 (s13y / 语言 :mod 主要) :medium (s13yy / and :op1 (s13lc / language :name (s13lcn / name :op1 "粤语")) :op2 (s13lp / language :name (s13lpn / name :op1 "普通话"))) :aspect habitual)
    :op4 (s13bt / but-91
        :ARG1 (s13kb / 开始-01 :ARG0 s13c :ARG1 (s13bo2 / 播放-01 :ARG0 s13c :ARG1 (s13jm / 节目 :possessor (s13at / company :name (s13atn / name :op1 "亚洲" :op2 "电视"))) :aspect habitual) :aspect performance)
        :ARG2 (s13zz / 制作-01 :ARG0 s13c :ARG1 (s13jm2 / 节目 :quant 一些 :mod 本地) :mod 也 :mod 会 :aspect habitual))
    )

# ::snt 14
(s14a / 计划-01 :ARG0 (s14x / company :name (s14xn / name :op1 "新" :op2 "时代" :op3 "集团")) :ARG1 (s14sl / 售-01 :ARG0 s14x :ARG1 (s14cs / company :name (s14csn / name :op1 "城市" :op2 "电视")) :ARG2 (s14lz / company :name (s14lzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团")) :temporal (s14y / date-entity :year 1995) :aspect performance) :purpose (s14fz / 发展-05 :ARG0 s14x :ARG1 (s14nx / company :name (s14nxn / name :op1 "新" :op2 "时代" :op3 "电视")) :mod 集中) :aspect endeavor)

# ::snt 15
(s15a / and
    :op1 (s15j / 计划-01 :ARG0 (s15lz / company :name (s15lzn / name :op1 "罗渣士")) :ARG1 (s15zh / 转型-03 :ARG1 (s15z / 之 :refer-person 3rd :refer-number singular) :ARG3 (s15yx / 频道 :mod 有线 :mod 电视 :mod 台) :ARG2 (s15dm / 频道 :mod 地面 :mod 广播) :aspect process) :temporal (s15d / 当时) :aspect endeavor)
    :op2 (s15jr / 加入-02 :ARG0 s15lz :ARG1 (s15dy / 电视节目 :medium (s15yy / 语言 :quant 11 :unit 种)) :aspect process))

# ::snt 16
(s16a / but-91
    :ARG1 (s16g / 改变-01 :ARG0 (s16sj / company :name (s16sjn / name :op1 "新" :op2 "时代")) :ARG1 (s16cz / 初衷) :temporal (s16h / 后来) :aspect performance)
    :ARG2 (s16bb / 表示-01 :ARG0 s16sj :ARG1 (s16fq / 放弃-01 :polarity - :ARG0 s16sj :ARG1 (s16pl / 牌照 :possessor (s16cy2 / company :name (s16cyn2 / name :op1 "城市" :op2 "电视"))) :aspect state) :place (s16ct / 听证会 :mod (s16cr / government-organization :name (s16crn / name :op1 "CRTC"))) :aspect performance)
    )
(s16z / have-reason-91 :ARG1 (s16gg / 告吹-00 :ARG1 (s16pj / 计划) :aspect performance) :ARG2 s16g)

# ::snt 17
(s17a / have-reason-91
    :ARG1 (s17sx / 增加-01 :ARG1 (s17mz / 移民 :ARG1-of (s17lz / 来自-01 :ARG1 (s17gz / and :op1 (s17zg / company :name (s17zgn / name :op1 "中国")) :op2 (s17tw / country-region :name (s17twn / name :op1 "台湾")))) :mod 逐渐 :aspect process)
    :ARG2 (s17and / and
        :op1 (s17jx / 进行-01 :ARG0 (s17cs / company :name (s17csn / name :op1 "城市" :op2 "电视")) :ARG1 (s17gg2 / 改革-01 :ARG0 s17cs :mod 再度) :aspect performance)
        :op2 (s17zh / 转型-03 :ARG1 s17cs :ARG2 (s17pd / 频道 :quant 1 :unit 个 :mod 全 :mod (s17pt / 普通话)) :temporal (s17dd / date-entity :year 1998 :month 6 :day 1) :aspect performance)
        :op3 (s17zy / 转移-01 :ARG1 (s17dx / 对象) :ARG2 (s17m2 / 移民 :medium (s17y2 / language :name (s17y2n / name :op1 "普通话")) :ARG1-of (s17r2 / 讲-01 :ARG1 (s17y2b / language :name (s17y2bn / name :op1 "普通话"))) :mod 中国) :ARG3 (s17m3 / 移民 :mod 香港 :medium (s17y3 / language :name (s17y3n / name :op1 "粤语"))) :aspect performance)
        :op4 (s17gh / 改为-01 :ARG1 s17cs :ARG2 (s17bf / 播放-01 :ARG0 s17cs :ARG1 (s17jm / 节目 :ARG1-of (s17zz / 制作-01 :ARG0 (s17ds / 电视台 :place (s17dl / country-region :name (s17dln / name :op1 "中国" :op2 "大陆")) :mod 台湾)))) :aspect performance)))

# ::snt 18
(s18a / and
    :op1 (s18t / 顶替-01 :ARG1 (s18sg / company :name (s18sgn / name :op1 "新" :op2 "时代" :op3 "电视")) :ARG2 (s18m / 市场 :mod 电视 :possessor (s18pe / 移民 :mod 香港 :medium (s18y / language :name (s18yn / name :op1 "粤语")))) :aspect performance)
    :op2 (s18dt / 转移-02 :ARG1 (s18jm / 节目 :mod 小部分 :possessor (s18at / company :name (s18atn / name :op1 "亚洲" :op2 "电视")) :mod 香港) :ARG2 (s18sg2 / company :name (s18sgn2 / name :op1 "新" :op2 "时代" :op3 "电视")) :mod 亦 :aspect performance))

# ::snt 19
(s19a / 申请-01 :ARG0 (s19c / company :name (s19cn / name :op1 "城市" :op2 "电视")) :ARG2 (s19cr / government-organization :name (s19crn / name :op1 "CRTC")) :ARG1 (s19g / 改为-01 :ARG1 (s19l / 牌照 :possessor (s19q / 其 :refer-person 3rd :refer-number singular)) :ARG2 (s19n / 电视 :mod 收费 :mod 全国性) :source (s19o / 电视 :mod 收费 :mod 地区性) :aspect performance) :temporal (s19y / date-entity :year 2000) :aspect performance)

# ::snt 20
(s20a / and
    :op1 (s20p / 批-01 :ARG1 (s20sq / 申请) :temporal (s20d / date-entity :year 2001 :month 5) :aspect performance)
    :op2 (s20k / 开始-01 :ARG0 (s20c / company :name (s20cn / name :op1 "城市" :op2 "电视")) :ARG1 (s20bo / 播放-01 :ARG0 s20c :scope (s20qg / 国家 :mod 全国) :aspect habitual) :temporal (s20x / 秋季 :mod 同年) :mod 亦 :aspect performance))

# ::snt 21
(s21a / and
    :op1 (s21m / 迁至-01 :ARG1 (s21zt / 总部 :possessor (s21tt / 台 :mod (s21d / 该) :mod 加西 :place (s21cv / city :name (s21cvn / name :op1 "温哥华")))) :ARG2 (s21sc / 商场 :name (s21scn / name :op1 "列治文" :op2 "时代坊" :op3 "商场") :part-of (s21jt / company :name (s21jtn / name :op1 "新" :op2 "时代" :op3 "集团"))) :source (s21jz / 旧址 :place (s21xj / street :name (s21xjn / name :op1 "百老汇" :op2 "西街"))) :companion (s21xs / company :name (s21xsn / name :op1 "新" :op2 "时代" :op3 "电视")) :temporal (s21y / date-entity :year 2006 :month 2) :aspect performance)
    :op2 (s21ca / 采用-01 :ARG0 s21tt :ARG1 (s21ys / 用具 :mod 摄影 :mod (s21zx / 制式 :mod 数码)) :mod 全面 :aspect performance))

# ::snt 22
(s22a / 申请-01 :ARG0 (s22c / company :name (s22cn / name :op1 "城市" :op2 "电视")) :ARG2 (s22cr / government-organization :name (s22crn / name :op1 "CRTC")) :ARG1 (s22cz / 创办-01 :ARG0 s22c :ARG1 (s22ch / 频道 :name (s22chn / name :op1 "Talentvision" :op2 "II") :quant 1 :unit 条 :mod 另 :mod 全国性 :mod (s22sh / 收费 ) :mod (s22dt / 电视)) :aspect performance) :temporal (s22y / date-entity :year 2008) :aspect performance)
(s22b / 播放-01 :ARG0 s22ch :ARG1 (s22pt / 节目 :mod 普通话) :mod 主要 :aspect habitual)

# ::snt 23
(s23a / but-91
    :ARG1 (s23p / 批-01 :ARG1 (s23sq / 申请) :temporal (s23y / date-entity :year 2009) :mod 曾 :aspect performance)
    :ARG2 (s23q / 启-01 :ARG0 (s23t / 台 :mod (s23d / 该)) :ARG1 (s23b / 播放-01 :ARG0 s23t :aspect habitual) :mod 一直 :mod 未能 :aspect performance))

# ::snt 24
(s24a / and
    :op1 (s24ap / 申请-01 :ARG0 (s24x / company :name (s24xn / name :op1 "新" :op2 "时代")) :ARG1 (s24cz / 创办-01 :ARG1 (s24ch / 频道 :name (s24chn / name :op1 "Talentvision" :op2 "II"))) :mod 遂 :mod 重新 :temporal (s24y / date-entity :year 2012 :month 6) :aspect performance)
    :op2 (s24pp / 批-01 :ARG1 s24ap :mod 再次 :temporal (s24y2 / date-entity :year 2013 :month 2) :aspect performance)
    :op3 (s24qk / 启-01 :ARG0 (s24tv / 台 :name (s24tvn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")) :temporal (s24y3 / date-entity :year 2013 :month 5 :day 23) :mod 再 :aspect performance))

# ::snt 25
(s25a / and
    :op1 (s25p / 播放-01 :ARG0 (s25m / 频道 :mod 主 :possessor (s25c / company :name (s25cn / name :op1 "城市" :op2 "电视"))) :ARG1 (s25d / 电视剧 :quant 3 :unit 套) :mod 重点 :frequency (rate-entity-91 :ARG1 1 :ARG2 (temporal-quantity :quant 1 :unit 天)) :temporal 现时 :aspect habitual)
    :op2 (s25g / 购自-01 :ARG1 s25d :ARG2 (s25h / and :op1 (s25ch / country-region :name (s25chn / name :op1 "中国" :op2 "大陆")) :op2 (s25tw / country-region :name (s25twn / name :op1 "台湾"))) :mod 主要 :aspect state))

# ::snt 26
(s26a / 播放-01 :ARG0 (s26d / 电视剧 :quant 3 :unit 套 :mod (s26g / 该)) :mod 亦 :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit 天)) :purpose (s26p / 迎合-01 :ARG0 s26d :ARG1 (s26v / 观众 :mod (s26tz / 时区 :mod 不同))) :purpose (s26c / 覆盖-01 :ARG0 (s26sx / 讯号 :mod 单一) :ARG1 (s26dl / 两岸 :mod 东西 :quant 两) :ARG2 (s26tt / 台 :mod (s26dm / 该))) :aspect habitual)

# ::snt 27
(s27a / subtract-91
    :ARG1 (s27y / 有-01 :ARG0 (s27c / company :name (s27cn / name :op1 "城市" :op2 "电视")) :ARG1 (s27z / 节目 :mod 自制 :mod 电视) :purpose (s27mm / 满足-01 :ARG0 s27c :ARG2 (s27tk / 条款 :mod 本地 :ARG1-of (s27dx / 定-01 :ARG0 (s27cr / government-organization :name (s27crn / name :op1 "CRTC"))) :ARG1-of (s27zq / 制作-01)) :aspect performance) :mod 亦 :aspect state)
    :ARG2 (s27gm / 购入-00 :ARG0 s27c :ARG1 (s27ej / 节目 :mod 电视) :source (s27hw / 海外) :aspect habitual))

# ::snt 28
(s28a / and
    :op1 (s28p / 播放-01 :ARG1 (s28jm / 节目 :name (s28jmn / name :op1 "晚间" :op2 "新闻") :mod 自制 :mod 新闻 :poss (s28c / company :name (s28cn / name :op1 "城市" :op2 "电视"))) :temporal (s28d / date-entity :time 19h30m :frequency (rate-entity-91 :ARG1 1 :ARG2 (temporal-quantity :quant 1 :unit 天))) :temporal 现时 :aspect habitual)
    :op2 (s28i / identity-91 :ARG1 (s28len / 长度 :possessor (s28gc / 节目 :mod 工作日)) :ARG2 (s28l1 / temporal-quantity :quant 1 :unit 小时) :aspect state)
    :op3 (s28l2 / identity-91 :ARG1 (s28len2 / 长度 :possessor (s28gc2 / 节目 :mod 周末)) :ARG2 (s28l3 / temporal-quantity :quant 0.5 :unit 小时) :aspect state)
    :op4 (s28hp / 回放-00 :ARG1 s28jm :temporal (s28dd / date-entity :time 23h30m :mod 当晚) :mod (s28w1 / and :op1 (s28w1a / date-entity :weekday 星期六 :time 23h40m) :op2 (s28w1b / date-entity :weekday 星期日 :time 23h50m)) :aspect performance))

# ::snt 29
(s29a / and
    :op1 (s29z / 制作-01 :ARG1 (s29jm / 节目) :place (s29zs / 直播室 :part-of (s29b / building :name (s29bn / name :op1 "列治文" :op2 "时代坊"))) :aspect habitual)
    :op2 (s29d / 担任-01 :ARG0 (s29pp / and :op1 (s29p1 / person :name (s29n1 / name :op1 "邱荣")) :op2 (s29p2 / person :name (s29n2 / name :op1 "叶一滔")) :op3 (s29p3 / person :name (s29n3 / name :op1 "成松子"))) :ARG1 (s29zb / 主播) :mod 轮流 :aspect habitual))

# ::snt 30
(s30a / and
    :op1 (s30y / 引入-01 :ARG0 (s30c / company :name (s30cn / name :op1 "城市" :op2 "电视")) :ARG1 (s30xw / 新闻节目 :source (s30and / and :op1 (s30zy / company :name (s30zyn / name :op1 "中国" :op2 "中央" :op3 "电视台")) :op2 (s30tv / company :name (s30tvn / name :op1 "TVBS")))) :instrument (s30js / 技术 :mod 卫星) :mod 亦 :aspect performance)
    :op2 (s30b / 播出-01 :ARG1 s30xw :temporal (s30ts / 时间 :mod 下列) :aspect habitual)
    :op3 (s30m / 制作-01 :ARG0 s30c :ARG1 (s30jm / 节目 :mod 其它 :mod 种类 :example (s30ex / and :op1 (s30p1 / broadcast-program :name (s30n1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语")) :op2 (s30p2 / broadcast-program :name (s30n2 / name :op1 "城市" :op2 "大" :op3 "视界")) :op3 (s30p3 / broadcast-program :name (s30n3 / name :op1 "专家" :op2 "来" :op3 "开讲")) :op4 (s30p4 / broadcast-program :name (s30n4 / name :op1 "枫华" :op2 "博览")) :op5 (s30p5 / broadcast-program :name (s30n5 / name :op1 "都市" :op2 "有约")) :op6 (s30p6 / broadcast-program :name (s30n6 / name :op1 "新" :op2 "枫采")) :op7 (s30p7 / broadcast-program :name (s30n7 / name :op1 "家国" :op2 "纵横")) :op8 (s30p8 / broadcast-program :name (s30n8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情"))) ) :aspect habitual))

# ::snt 31
(s31a / and
    :op1 (s31j / 介乎-01 :ARG0 (s31sj / 时段 :mod (s31yj / 节目 :medium (s31kl / language :name (s31kn / name :op1 "韩语"))) :possessor (s31c / company :name (s31cn / name :op1 "城市" :op2 "电视"))) :ARG1 (s31b1 / between :op1 (s31t1 / date-entity :time 10h00m) :op2 (s31t2 / date-entity :time 12h00m)) :aspect state)
    :op2 (s31p / 播放-01 :ARG1 (s31vy / 节目 :medium (s31vn / language :name (s31vnn / name :op1 "越南语"))) :temporal (s31b2 / between :op1 (s31t3 / date-entity :time 01h30m) :op2 (s31t4 / date-entity :time 04h00m)) :mod 则 :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1b)
        (document-creation-time :overlap s1s)
        (s1i :overlap s1b)
        (document-creation-time :overlap s2i)
        (document-creation-time :overlap s2s)
        (document-creation-time :overlap s2sy)
        (document-creation-time :overlap s3s)
        (s3s :overlap s3r)
        (document-creation-time :before s3q)
        (s3q :overlap s3pb)
        (document-creation-time :overlap s4c)
        (s4c :overlap s4b)
        (document-creation-time :overlap s5z)
        (document-creation-time :before s6g)
        (s6g :before s6c)
        (s6g :overlap s6q)
        (document-creation-time :before s7x)
        (s7x :overlap s7s)
        (document-creation-time :before s8t1)
        (s8t1 :overlap s8lim)
        (s8lim :overlap s8in)
        (document-creation-time :before s9ap)
        (s9ap :before s9bp)
        (document-creation-time :before s10see)
        (s10see :overlap s10rs)
        (s10rs :before s10rr)
        (s10rr :before s10xz)
        (document-creation-time :before s11xb)
        (s11xb :overlap s11gt)
        (document-creation-time :before s12b)
        (s12b :overlap s12jg)
        (s12jg :overlap s12c1)
        (document-creation-time :before s13j)
        (s13j :overlap s13bt)
        (document-creation-time :before s14a)
        (s14a :before s14sl)
        (document-creation-time :before s15j)
        (s15j :overlap s15jr)
        (document-creation-time :before s16a)
        (s16g :before s16bb)
        (document-creation-time :before s17sx)
        (s17sx :overlap s17and)
        (document-creation-time :before s18t)
        (s18t :overlap s18dt)
        (document-creation-time :before s19a)
        (document-creation-time :before s20p)
        (s20p :before s20k)
        (document-creation-time :before s21m)
        (s21m :overlap s21ca)
        (document-creation-time :before s22a)
        (s22a :overlap s22b)
        (document-creation-time :before s23p)
        (s23p :before s23q)
        (document-creation-time :before s24ap)
        (s24ap :before s24pp)
        (s24pp :before s24qk)
        (document-creation-time :overlap s25p)
        (s25p :overlap s25g)
        (document-creation-time :overlap s26a)
        (document-creation-time :overlap s27y)
        (s27y :overlap s27gm)
        (document-creation-time :overlap s28p)
        (document-creation-time :overlap s29z)
        (s29z :overlap s29d)
        (document-creation-time :overlap s30y)
        (s30y :overlap s30b)
        (document-creation-time :overlap s31j)
        (s31j :overlap s31p))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1b)
        (author :full-affirmative s1s)
        (author :full-affirmative s2i)
        (author :full-affirmative s2s)
        (author :full-affirmative s2sy)
        (author :full-affirmative s3s)
        (author :neutral-affirmative s3r)
        (author :full-affirmative s3q)
        (author :full-affirmative s3pb)
        (author :full-negative s4c)
        (author :full-affirmative s4b)
        (author :neutral-affirmative s5z)
        (author :full-affirmative s6c)
        (author :full-affirmative s6g)
        (author :full-affirmative s6q)
        (author :full-affirmative s7x)
        (author :full-affirmative s7s)
        (author :full-negative s8t1)
        (author :full-negative s8bg)
        (author :full-affirmative s8in)
        (author :full-affirmative s8lim)
        (author :full-affirmative s9ap)
        (author :full-affirmative s9bp)
        (author :full-affirmative s10see)
        (author :full-affirmative s10rs)
        (s10sz :partial-negative s10sz)
        (author :partial-negative s10sz)
        (author :full-affirmative s10rr)
        (author :full-negative s10ld)
        (author :full-affirmative s10wh)
        (author :full-affirmative s11xb)
        (author :full-affirmative s11gs)
        (author :full-affirmative s11gt)
        (author :full-affirmative s12b)
        (author :full-affirmative s12jg)
        (author :full-affirmative s12c1)
        (author :full-affirmative s12c2)
        (author :full-affirmative s13j)
        (author :full-affirmative s13bt)
        (author :full-affirmative s14a)
        (author :full-affirmative s14sl)
        (author :full-affirmative s15j)
        (author :full-affirmative s15jr)
        (author :full-affirmative s16g)
        (author :full-negative s16fq)
        (author :full-affirmative s16bb)
        (author :full-affirmative s17sx)
        (author :full-affirmative s17and)
        (author :full-affirmative s18t)
        (author :full-affirmative s18dt)
        (author :full-affirmative s19a)
        (author :full-affirmative s20p)
        (author :full-affirmative s20k)
        (author :full-affirmative s21m)
        (author :full-affirmative s21ca)
        (author :full-affirmative s22a)
        (author :full-affirmative s22b)
        (author :full-affirmative s23p)
        (author :full-negative s23q)
        (author :full-affirmative s24ap)
        (author :full-affirmative s24pp)
        (author :full-affirmative s24qk)
        (author :full-affirmative s25p)
        (author :full-affirmative s25g)
        (author :full-affirmative s26a)
        (author :full-affirmative s27y)
        (author :full-negative s27gm)
        (author :full-affirmative s28p)
        (author :full-affirmative s28i)
        (author :full-affirmative s28hp)
        (author :full-affirmative s29z)
        (author :full-affirmative s29d)
        (author :full-affirmative s30y)
        (author :full-affirmative s30b)
        (author :full-affirmative s30m)
        (author :full-affirmative s31j)
        (author :full-affirmative s31p))
    :coref ((s1t :same-entity s2t)
        (s2t :same-entity s3t)
        (s3t :same-entity s4t)
        (s4t :same-entity s5c)
        (s5c :same-entity s6t)
        (s6t :same-entity s8gb)
        (s8gb :same-entity s10tt)
        (s5w :same-entity s7wt)
        (s7wt :same-entity s9w)
        (s9w :same-entity s10wt)
        (s3c2 :same-entity s24tv)
        (s11sj :same-entity s14x)
        (s14x :same-entity s16sj)
        (s19c :same-entity s19q)
        (s9ap :same-event s22cz)
        (s19sq :same-event s20sq)
        (s22a :same-event s23sq)
        (s14a :same-event s16pj)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1tv / 电视台
            :quant 1
            :unit 间
            :mod 收费
            :place (s1ca / country
                :name (s1cn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1pt / language
            :name (s1pn / name :op1 "普通话"))
        :temporal (s1sh / 时段
            :mod 大部分)
        :aspect habitual)
    :op3 (s1s / 设-01
        :ARG0 s1c
        :ARG1 (s1ys / 时段
            :mod 节目
            :medium (s1hv / and
                :op1 (s1kl / language :name (s1kn / name :op1 "韩语"))
                :op2 (s1vl / language :name (s1vn / name :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东
            :mod 最大
            :possessor (s2t / 台
                :mod (s2d / 该)))
        :ARG2 (s2c / company
            :name (s2cn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :part-of (s2g / company
                :name (s2gn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2s / 设-01
        :ARG1 (s2hq / 总部)
        :ARG3 (s2lz / city
            :name (s2lzn / name :op1 "列治文")
            :part-of (s2rg / local-region
                :name (s2rgn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2bc / province :name (s2bcn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2y / 设有-01
        :ARG0 s2t
        :ARG1 (s2fb / 分部)
        :ARG2 (s2lzs / city
            :name (s2lzsn / name :op1 "列治文山")
            :part-of (s2dtr / local-region
                :name (s2dtn / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2on / province :name (s2onn / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3d / 设有-01
        :ARG0 (s3t / 台 :mod (s3dm / 该))
        :ARG1 (s3ch / 频道 :quant 2 :unit 条)
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3ch
        :ARG2 (s3and / and
            :op1 (s3m / broadcast-program
                :mod 主
                :name (s3mn / name :op1 "1" :op2 "台")
                :ARG1-of (s3p1 / 播放-01
                    :manner 标清
                    :aspect habitual))
            :op2 (s3hd / broadcast-program
                :name (s3hdn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3p2 / 播放-01
                    :manner 高清
                    :aspect habitual)))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3m
        :mod 可
        :place (s3qg / 全国)
        :instrument (s3ins / and
            :op1 (s3yx / 电视 :mod 有线)
            :op2 (s3kd / 电视 :mod 宽带)
            :op3 (s3wx / 电视 :mod 卫星))
        :aspect state)
    :op4 (s3q / 启-01
        :ARG0 s3hd
        :ARG1 (s3pb / 播-01
            :ARG0 s3hd
            :place (s3bs / 系统
                :mod 电视
                :mod 宽带
                :part-of (s3bell / company
                    :name (s3bn / name :op1 "贝尔" :op2 "公司")))
            :aspect habitual)
        :temporal (s3cc / 初期)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4m / 频道
            :mod 主
            :part-of (s4xn / company
                :name (s4xnn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG1 (s4c / 频道
            :quant 2
            :unit 条
            :part-of (s4cc / company
                :name (s4ccn / name :op1 "城市" :op2 "电视")))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4c
        :mod 各自
        :instrument (s4sx / 讯号 :mod 同一)
        :place (s4qg / 全国)
        :aspect activity)
    :op3 (s4s / 设-01
        :polarity -
        :ARG0 s4cc
        :ARG1 (s4ban / and
            :op1 (s4v1 / 版 :mod (s4jd / country-region :name (s4jdn / name :op1 "加东")))
            :op2 (s4v2 / 版 :mod (s4jx / country-region :name (s4jxn / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5v / city :name (s5vn / name :op1 "温哥华")))
    :mod 可
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6pn / name :op1 "刘天均"))
        :ARG1 (s6t / 台 :mod (s6d / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6l / 牌照
            :mod 地区性
            :mod 收费
            :mod 电视
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6crtc / government-organization
                    :name (s6crtcn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会"))))
        :temporal (s6y / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG0 s6t
        :ARG1 (s6pb / 播-01 :aspect habitual)
        :temporal (s6sy / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :mod 广播
            :possessor (s7w / company
                :name (s7wn / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7sv / 服务-01
        :ARG0 s7w
        :ARG1 (s7sq / 社群
            :mod 少数
            :mod 族裔
            :place (s7sn / 省))
        :medium (s7yy / 语言
            :example (s7and / and
                :op1 (s7ya / language :name (s7yan / name :op1 "粤语"))
                :op2 (s7yb / language :name (s7ybn / name :op1 "国语"))
                :op3 (s7yc / language :name (s7ycn / name :op1 "旁遮普语"))))
        :aspect habitual)
    :op3 (s7d / 设-01
        :ARG0 s7w
        :ARG1 (s7hq / 总部)
        :ARG3 (s7gb / road
            :name (s7gbn / name :op1 "市甘比街")
            :part-of (s7cy / city :name (s7cyn / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01
        :polarity -
        :ARG1 (s8t / 台 :mod (s8d / 该))
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8ad / 广告)
            :aspect activity)
        :mod 并
        :temporal (s8dn / 当年)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8sr / 收入)
        :ARG1 (s8fee / 收费 :mod 定义户)
        :aspect state)
    :op3 (s8k / 取消-01
        :ARG1 (s8lim / 限制 :mod 此)
        :temporal (s8y / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9ap / 申请-01
        :ARG0 (s9sj / company
            :name (s9sjn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照 :mod 全国性 :mod 中文 :mod 收费 :mod 电视)
        :ARG2 (s9crtc / government-organization
            :name (s9crtcn / name :op1 "CRTC"))
        :temporal (s9d1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9pi / 批-01
        :ARG0 (s9g / 政府 :mod 当局)
        :ARG1 (s9yu / 予-01
            :ARG0 s9g
            :ARG1 s9l
            :ARG2 (s9co / company
                :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cb / 创办-01
                    :ARG0 (s9zj / individual-person
                        :name (s9zjn / name :op1 "章建国"))
                    :place (s9tr / city :name (s9trn / name :op1 "多伦多")))))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10j / 见-01
        :mod 又
        :ARG1 (s10p / 处于-01
            :ARG1 (s10b / 业 :mod 广播 :mod 电视 :mod 中文 :mod 加拿大)
            :ARG2 (s10st / 阶段 :mod 起步))
        :temporal (s10dd / 当年)
        :aspect state)
    :op2 (s10rs / have-reason-91
        :ARG1 (s10k / 加入-02
            :ARG0 (s10dg / 政府 :mod 当局)
            :ARG1 (s10tk / 条款
                :ARG1-of (s10xz / 限制-01
                    :ARG1 (s10t / 台 :mod 该)
                    :ARG2 (s10lc / 落地-01
                        :ARG0 s10t
                        :polarity -
                        :place (s10pv / province :name (s10pvn / name :op1 "卑诗省"))
                        :temporal (s10ny / 内 :op1 (s10qb / 启播))
                        :aspect performance)))
            :ARG2 (s10lic / 牌照
                :possessor (s10zw / company
                    :name (s10zwn / name :op1 "中文" :op2 "电视"))))
        :ARG2 (s10g / 认为-01
            :ARG0 s10dg
            :ARG1 (s10d / 支持-01
                :mod 难以
                :ARG0 (s10qy / local-region
                    :name (s10qyn / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10ch / 电视台
                    :quant 2
                    :unit 间
                    :mod 中文
                    :ARG1-of (s10c / 竞争-01 :mod 相互))
                :aspect state)
            :aspect state))
    :op3 (s10w / 维持-01
        :ARG0 (s10l / 令)
        :ARG1 (s10dw / 地位
            :possessor (s10sj / 电视台 :mod 唯一 :mod 中文 :mod 省内 ))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 宣布-01
        :ARG0 (s11g / company
            :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团")
            :ARG1-of (s11fy / have-part-91?))
        :temporal (s11d1 / date-entity :year 1992)
        :aspect performance)
    :op2 (s11b / 收购-01
        :ARG0 s11g
        :ARG1 (s11zc / 资产
            :possessor (s11zt / company
                :name (s11ztn / name :op1 "中文" :op2 "电视")))
        :aspect performance)
    :op3 (s11d / 收购-01
        :ARG0 s11g
        :ARG1 (s11gt / company
            :name (s11gtn / name :op1 "国泰" :op2 "电视"))
        :mod 同时
        :instrument (s11mq2 / monetary-quantity :quant "380万" :unit 元)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 s12c
        :ARG1 (s12dl / 交易 :quant 2 :unit 项)
        :mod 分别
        :temporal (s12dt / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12j / 改组-01
        :ARG1 (s12two / 台 :quant 2)
        :mod 亦
        :temporal (s12sb / 随后)
        :aspect performance)
    :op3 (s12g / 改为-01
        :ARG1 (s12l / 牌照
            :mod 地区性
            :mod 电视
            :ARG0-of (s12sh / 属-02
                :ARG1 (s12gt / company :name (s12gtn / name :op1 "国泰" :op2 "电视"))
                :mod 原))
        :ARG2 (s12cs / company
            :name (s12csn / name :op1 "城市" :op2 "电视"))
        :aspect performance)
    :op4 (s12r / 改为-01
        :ARG1 (s12l2 / 牌照
            :mod 全国性
            :mod 电视
            :ARG0-of (s12sh2 / 属-02
                :ARG1 (s12zw / company :name (s12zwn / name :op1 "中文" :op2 "电视"))
                :mod 原))
        :ARG2 (s12xs / company
            :name (s12xsn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13x / and
        :op1 (s13c / 继续-01
            :ARG1 (s13l / 限于-02
                :ARG0 (s13t / company
                    :name (s13tn / name :op1 "城市" :op2 "电视"))
                :ARG2 (s13g / 广播-01
                    :ARG0 s13t
                    :place (s13pv / province :name (s13pvn / name :op1 "卑诗省"))
                    :mod 以内)
                :aspect state)
            :temporal (s13hu / 后)
            :aspect state)
        :op2 (s13m / 服务-01
            :ARG0 s13t
            :medium (s13lg / and
                :op1 (s13yy / language :name (s13yyn / name :op1 "粤语"))
                :op2 (s13pt / language :name (s13ptn / name :op1 "普通话")))
            :aspect habitual)
        :op3 (s13pl / 播放-01
            :ARG0 s13t
            :ARG1 (s13ys / 节目
                :possessor (s13ay / company
                    :name (s13ayn / name :op1 "亚洲" :op2 "电视")))
            :ARG1-of (s13k / 开始-01)
            :aspect habitual))
    :ARG2 (s13ps / 制作-01
        :ARG0 s13t
        :ARG1 (s13pg / 节目
            :mod 本地
            :quant 一些)
        :mod 也
        :mod 会
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14p / 计划-01
        :ARG0 (s14g / company
            :name (s14gn / name :op1 "新" :op2 "时代" :op3 "集团"))
        :ARG1 (s14s / 售-01
            :ARG0 s14g
            :ARG1 (s14cc / company
                :name (s14ccn / name :op1 "城市" :op2 "电视"))
            :ARG2 (s14lz / company
                :name (s14lzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
            :purpose (s14f / 发展-05
                :ARG0 s14g
                :ARG1 (s14xb / company
                    :name (s14xbn / name :op1 "新" :op2 "时代" :op3 "电视"))
                :mod 集中
                :aspect process)
            :aspect process)
        :temporal (s14y / date-entity :year 1995)
        :aspect endeavor))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15co / company :name (s15con / name :op1 "罗渣士"))
        :ARG1 (s15t / 转型-03
            :ARG1 (s15z / 之 :refer-person 3rd :refer-number singular)
            :ARG2 (s15f / 频道
                :mod 地面
                :mod 广播)
            :ARG3 (s15y / 电视台 :mod 有线)
            :aspect process)
        :temporal (s15dd / 当时)
        :aspect endeavor)
    :op2 (s15j / 加入-02
        :ARG0 s15co
        :ARG1 (s15n / 节目
            :mod 电视
            :medium (s15lg / 语言
                :quant 11
                :unit 种))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / but-91
    :ARG1 (s16b / and
        :op1 (s16c / 改变-01
            :ARG0 (s16x / company :name (s16xn / name :op1 "新" :op2 "时代"))
            :ARG1 (s16ch / 初衷)
            :temporal (s16hl / 后来)
            :aspect performance)
        :op2 (s16d / 表示-01
            :ARG0 s16x
            :ARG1 (s16e / 放弃-01
                :ARG0 s16x
                :ARG1 (s16p / 牌照
                    :mod 城市电视-of-placeholder)
                :polarity -
                :aspect state)
            :place (s16h / 听证会
                :mod (s16crtc / government-organization
                    :name (s16crtcn / name :op1 "CRTC")))
            :aspect performance))
    :ARG2 (s16k / 告吹
        :ARG1 (s16pl / 计划)
        :mod 因此
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / have-reason-91
    :ARG1 (s17b / and
        :op1 (s17c / 改革-01
            :ARG0 (s17ct / company
                :name (s17ctn / name :op1 "城市" :op2 "电视"))
            :mod 再度
            :aspect performance)
        :op2 (s17d / 转型-03
            :ARG0 s17ct
            :ARG1 s17ct
            :ARG2 (s17f / 频道
                :mod 全
                :mod 普通话
                :quant 1
                :unit 个)
            :temporal (s17t / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17h / 转移-01
            :ARG1 (s17obj / 对象)
            :ARG3 (s17hk / 移民
                :mod 香港
                :ARG0-of (s17jy / 讲-01 :ARG1 (s17yy / language :name (s17yyn / name :op1 "粤语"))))
            :ARG2 (s17cn / and
                :op1 (s17zh / 移民
                    :mod 中国
                    :ARG0-of (s17jz / 讲-01 :ARG1 (s17pt / language :name (s17ptn / name :op1 "普通话"))))
                :op2 (s17tw / 移民 :mod 台湾))
            :aspect performance)
        :op4 (s17m / 改为-01
            :ARG0 s17ct
            :ARG1 (s17p / 播放-01
                :ARG0 s17ct
                :ARG1 (s17pg / 节目
                    :ARG1-of (s17zz / 制作-01
                        :ARG0 (s17and / and
                            :op1 (s17ccc / country-region :name (s17cc / name :op1 "中国大陆"))
                            :op2 (s17tv / 电视台 :mod 台湾))))
                :aspect habitual))
        :aspect performance)
    :ARG2 (s17ex / 增加-01
        :ARG1 (s17mig / 移民
            :ARG1-of (s17lk / 来自-01
                :ARG1 (s17ca / and
                    :op1 (s17cn2 / country :name (s17cn2n / name :op1 "中国"))
                    :op2 (s17tw2 / country-region :name (s17tw2n / name :op1 "台湾"))))
            :ARG0-of (s17cao / 操-01 :ARG1 (s17pu / language :name (s17pun / name :op1 "普通话"))))
        :mod 逐渐
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18x / company :name (s18xn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod 电视
            :possessor (s18pe / 移民
                :mod 香港
                :ARG0-of (s18jy / 讲-01 :ARG1 (s18yy / language :name (s18yyn / name :op1 "粤语")))))
        :mod 则
        :aspect performance)
    :op2 (s18u / 掉往-01
        :ARG1 (s18y / 节目
            :mod 小部分
            :possessor (s18as / company
                :name (s18asn / name :op1 "亚洲" :op2 "电视")
                :mod 香港))
        :ARG2 s18x
        :mod 亦
        :purpose (s18bf / 播放-01
            :ARG0 s18x
            :ARG1 s18y)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19co / company
        :name (s19con / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照 :possessor s19co)
        :ARG2 (s19n / 牌照
            :mod 全国性
            :mod 收费
            :mod 电视)
        :source (s19o / 牌照
            :mod 地区性
            :mod 收费
            :mod 电视)
        :aspect performance)
    :ARG2 (s19c / government-organization
        :name (s19cn / name :op1 "CRTC"))
    :temporal (s19y / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20ap / 申请)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20cy / company
            :name (s20cyn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20b / 播放-01
            :ARG0 s20cy
            :mod 全国
            :aspect habitual)
        :mod 亦
        :temporal (s20q / 秋季 :mod 同年)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG0 (s21t / 台
            :mod (s21d / 该)
            :mod 加西
            :mod 温哥华)
        :ARG1 (s21hq / 总部 :part-of s21t)
        :ARG2 (s21sc / 商场
            :mod 时代坊
            :mod 列治文
            :possessor (s21nc / company
                :name (s21ncn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :source (s21j / 旧址
            :place (s21rd / road
                :name (s21rdn / name :op1 "百老汇西街")
                :part-of (s21cy / city :name (s21cyn / name :op1 "温哥华市"))))
        :companion (s21ns / company
            :name (s21nsn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21dt / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21ad / 采用-01
        :ARG0 s21t
        :ARG1 (s21ph / 用具
            :mod 摄影
            :mod (s21zs / 制式 :mod 数码))
        :mod 全面
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22p / 申请-01
        :ARG0 (s22co / company
            :name (s22con / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22c / 创办-01
            :ARG0 s22co
            :ARG1 (s22ch / 频道
                :mod 另
                :quant 1
                :unit 条
                :mod 全国性
                :mod 收费
                :mod 电视))
        :ARG2 (s22crtc / government-organization
            :name (s22crtcn / name :op1 "CRTC"))
        :manner (s22nm / 名义
            :mod (s22tv / broadcast-program
                :name (s22tvn / name :op1 "Talentvision" :op2 "II")))
        :temporal (s22dt / date-entity :year 2008)
        :aspect performance)
    :op2 (s22b / 播放-01
        :ARG0 s22ch
        :ARG1 (s22pg / 节目 :mod 普通话)
        :mod 主要
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23a / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23ap / 申请)
        :temporal (s23d / date-entity :year 2009)
        :mod 曾
        :aspect performance)
    :ARG2 (s23n / 启-01
        :ARG0 (s23t / 台 :mod (s23dm / 该))
        :ARG1 (s23pb / 播-01
            :ARG0 s23t
            :aspect performance)
        :mod 一直
        :polarity -
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24p / 申请-01
        :ARG0 (s24x / company :name (s24xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cr / 创办-01
            :ARG0 s24x
            :ARG1 (s24tv / broadcast-program
                :name (s24tvn / name :op1 "Talentvision" :op2 "II")))
        :mod 遂
        :mod 重新
        :temporal (s24d1 / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24b / 批-01
        :ARG1 (s24a2 / 申请)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :mod 再次
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG0 (s24cs / broadcast-program
            :name (s24csn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :manner (s24nm / 名义)
        :mod 再
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 播放-01
        :ARG0 (s25m / 频道
            :mod 主
            :part-of (s25co / company
                :name (s25con / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25tv / 电视剧 :quant 3 :unit 套)
        :mod 重点
        :frequency (s25r / rate-entity-91
            :ARG2 (s25q / temporal-quantity :quant 1 :unit 天))
        :temporal (s25now / 现时)
        :aspect habitual)
    :op2 (s25k / 购自-01
        :ARG0 s25co
        :ARG1 s25tv
        :ARG2 (s25src / and
            :op1 (s25cn / country-region :name (s25cnn / name :op1 "中国大陆"))
            :op2 (s25tw / country-region :name (s25twn / name :op1 "台湾")))
        :mod 主要
        :aspect state))

# ::snt 26
# sentence level graph:
(s26x / 播放-01
    :ARG1 (s26tv / 电视剧
        :mod (s26d / 该)
        :quant 3
        :unit 文件)
    :mod 亦
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26q / temporal-quantity :quant 1 :unit 天))
    :purpose (s26p / 配合-01
        :ARG1 (s26cv / 覆盖-01
            :ARG0 (s26t / 台 :mod (s26dd / 该))
            :ARG1 (s26ax / 两岸 :mod 东 :mod 西)
            :instrument (s26s / 讯号 :mod 单一)
            :aspect activity)
        :aspect activity)
    :purpose (s26y / 迎合-01
        :ARG0 s26x
        :ARG1 (s26z / 观众
            :mod (s26tz / 时区 :mod 不同))
        :aspect activity)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27a / subtract-91
    :ARG1 (s27h / have-91
        :ARG1 (s27co / company
            :name (s27con / name :op1 "城市" :op2 "电视"))
        :ARG2 (s27zi / 节目 :mod 自制 :mod 电视)
        :mod 亦
        :purpose (s27sat / 满足-01
            :ARG0 s27zi
            :ARG1 (s27tk / 条款
                :mod 本地
                :mod 制作
                :ARG1-of (s27dx / 定下-01
                    :ARG0 (s27crt / government-organization
                        :name (s27crtn / name :op1 "CRTC")))))
        :aspect state)
    :ARG2 (s27ex / 购入-01
        :ARG0 s27co
        :ARG1 (s27tv / 节目 :mod 电视)
        :source (s27ov / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 播放-01
        :ARG1 (s28n / broadcast-program
            :name (s28nn / name :op1 "晚间" :op2 "新闻")
            :mod 自制
            :part-of (s28co / company
                :name (s28con / name :op1 "城市" :op2 "电视")))
        :temporal (s28现 / 现时)
        :frequency (s28f / rate-entity-91
            :ARG2 (s28dy / temporal-quantity :quant 1 :unit 天))
        :temporal (s28d0 / date-entity :time (s28t0 / 19h30m))
        :aspect habitual)
    :op2 (s28e / 为-01
        :ARG0 (s28wd / 节目 :mod 工作日)
        :ARG1 (s28len / temporal-quantity :quant 1 :unit 小时)
        :aspect state)
    :op3 (s28we / 为-01
        :ARG0 (s28wk / 节目 :mod 周末)
        :ARG1 (s28hh / temporal-quantity :quant 0.5 :unit 小时)
        :mod 则
        :aspect state)
    :op4 (s28r / 回放-01
        :ARG1 s28n
        :temporal (s28d1 / date-entity :time (s28t1 / 23h30m))
        :temporal (s28d2 / date-entity :weekday 星期六 :time (s28t2 / 23h40m))
        :temporal (s28d3 / date-entity :weekday 星期日 :time (s28t3 / 23h50m))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29n / 节目)
        :place (s29z / 直播室
            :mod 直播
            :part-of (s29m / building
                :name (s29mn / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29r / 担任-01
        :ARG0 (s29and / and
            :op1 (s29p1 / individual-person :name (s29p1n / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person :name (s29p2n / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person :name (s29p3n / name :op1 "成松子")))
        :ARG1 (s29zb / 主播)
        :mod 轮流
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30co / company
            :name (s30con / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30xw / 新闻节目
            :source (s30and / and
                :op1 (s30cc / broadcast-program
                    :name (s30ccn / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30tb / broadcast-program
                    :name (s30tbn / name :op1 "TVBS"))))
        :instrument (s30ss / 技术 :mod 卫星)
        :mod 亦
        :aspect performance)
    :op2 (s30b / 播出-01
        :ARG1 s30xw
        :temporal (s30sh / 时间 :mod 下列)
        :aspect performance)
    :op3 (s30c / 自制-01
        :ARG0 s30co
        :ARG1 (s30ps / 节目
            :mod 其它
            :mod 种类
            :example (s30ex / and
                :op1 (s30p1 / broadcast-program :name (s30p1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                :op2 (s30p2 / broadcast-program :name (s30p2n / name :op1 "城市" :op2 "大" :op3 "视界"))
                :op3 (s30p3 / broadcast-program :name (s30p3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
                :op4 (s30p4 / broadcast-program :name (s30p4n / name :op1 "枫华" :op2 "博览"))
                :op5 (s30p5 / broadcast-program :name (s30p5n / name :op1 "都市" :op2 "有约"))
                :op6 (s30p6 / broadcast-program :name (s30p6n / name :op1 "新" :op2 "枫采"))
                :op7 (s30p7 / broadcast-program :name (s30p7n / name :op1 "家国" :op2 "纵横"))
                :op8 (s30p8 / broadcast-program :name (s30p8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31a1 / 介乎-01
        :ARG1 (s31t / 时段
            :mod 节目
            :medium (s31kl / language :name (s31kn / name :op1 "韩语"))
            :possessor (s31co / company
                :name (s31con / name :op1 "城市" :op2 "电视")))
        :ARG2 (s31and / and
            :op1 (s31d1 / date-entity :time 10h00m)
            :op2 (s31d2 / date-entity :time 12h00m))
        :aspect state)
    :op2 (s31b / 介乎-01
        :ARG1 (s31vt / 时段
            :mod 节目
            :medium (s31vl / language :name (s31vn / name :op1 "越南语")))
        :ARG2 (s31and2 / and
            :op1 (s31d3 / date-entity :time 01h30m)
            :op2 (s31d4 / date-entity :time 04h00m))
        :mod 则
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1s)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2s)
               (s2i :overlap s2y)
               (document-creation-time :overlap s3d)
               (s3d :overlap s3i)
               (s3d :overlap s3r)
               (s3d :overlap s3p1)
               (s3d :overlap s3p2)
               (document-creation-time :before s3q)
               (s3q :overlap s3pb)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4p)
               (s4d :overlap s4s)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6c)
               (s6c :overlap s6g)
               (s6c :overlap s6f)
               (s6c :overlap s6q)
               (s6c :overlap s6pb)
               (s6y :overlap s6g)
               (document-creation-time :before s6y)
               (document-creation-time :overlap s7l)
               (s7l :overlap s7sv)
               (s7l :overlap s7d)
               (document-creation-time :before s8p)
               (s8p :overlap s8b)
               (s8p :overlap s8l)
               (document-creation-time :before s8k)
               (document-creation-time :before s9ap)
               (s9ap :overlap s9pi)
               (s9pi :overlap s9yu)
               (document-creation-time :before s10j)
               (s10j :overlap s10rs)
               (s10rs :overlap s10k)
               (s10rs :overlap s10g)
               (s10g :overlap s10d)
               (s10k :overlap s10xz)
               (s10xz :overlap s10lc)
               (s10j :overlap s10w)
               (document-creation-time :before s11x)
               (s11x :overlap s11y)
               (s11x :overlap s11b)
               (s11x :overlap s11d)
               (document-creation-time :before s12p)
               (s12p :overlap s12j)
               (s12j :overlap s12g)
               (s12j :overlap s12r)
               (document-creation-time :overlap s13c)
               (s13c :overlap s13l)
               (s13c :overlap s13m)
               (s13c :overlap s13pl)
               (s13c :overlap s13ps)
               (document-creation-time :before s14p)
               (s14p :overlap s14s)
               (s14p :overlap s14f)
               (document-creation-time :before s15p)
               (s15p :overlap s15t)
               (s15p :overlap s15j)
               (document-creation-time :before s16c)
               (s16c :overlap s16d)
               (s16d :overlap s16e)
               (s16c :overlap s16k)
               (document-creation-time :before s17c)
               (s17c :overlap s17d)
               (s17c :overlap s17h)
               (s17c :overlap s17m)
               (s17m :overlap s17p)
               (s17c :overlap s17ex)
               (document-creation-time :overlap s18d)
               (s18d :overlap s18u)
               (s18u :overlap s18bf)
               (document-creation-time :before s19a)
               (document-creation-time :before s20p)
               (s20p :overlap s20k)
               (s20k :overlap s20b)
               (document-creation-time :before s21m)
               (s21m :overlap s21ad)
               (document-creation-time :before s22p)
               (s22p :overlap s22c)
               (s22p :overlap s22b)
               (document-creation-time :before s23p)
               (s23p :overlap s23n)
               (document-creation-time :before s24p)
               (s24p :overlap s24cr)
               (s24p :overlap s24b)
               (s24b :overlap s24q)
               (document-creation-time :overlap s25b)
               (s25b :overlap s25k)
               (document-creation-time :overlap s26x)
               (s26x :overlap s26p)
               (s26p :overlap s26cv)
               (s26x :overlap s26y)
               (document-creation-time :overlap s27a)
               (s27a :overlap s27h)
               (s27a :overlap s27ex)
               (s27h :overlap s27sat)
               (document-creation-time :overlap s28b)
               (s28b :overlap s28e)
               (s28b :overlap s28we)
               (s28b :overlap s28r)
               (document-creation-time :overlap s29p)
               (s29p :overlap s29r)
               (document-creation-time :overlap s30c)
               (s30c :overlap s30i)
               (s30c :overlap s30b)
               (document-creation-time :overlap s31a1)
               (s31a1 :overlap s31b))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1s)
            (author :full-affirmative s2i)
            (author :full-affirmative s2s)
            (author :full-affirmative s2y)
            (author :full-affirmative s3d)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3p1)
            (author :full-affirmative s3p2)
            (author :full-affirmative s3q)
            (author :full-affirmative s3pb)
            (author :full-affirmative s4d)
            (author :full-negative s4s)
            (author :full-affirmative s4p)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6pb)
            (author :full-affirmative s6y)
            (author :full-affirmative s7l)
            (author :full-affirmative s7sv)
            (author :full-affirmative s7d)
            (author :full-negative s8p)
            (author :full-affirmative s8b)
            (author :full-affirmative s8l)
            (author :full-affirmative s8k)
            (author :full-affirmative s9ap)
            (author :full-affirmative s9pi)
            (author :full-affirmative s9yu)
            (author :full-affirmative s10j)
            (author :full-affirmative s10rs)
            (author :full-affirmative s10k)
            (author :full-affirmative s10g)
            (author :partial-negative s10d)
            (author :full-affirmative s10xz)
            (author :full-negative s10lc)
            (author :full-affirmative s10w)
            (author :full-affirmative s11x)
            (author :full-affirmative s11y)
            (author :full-affirmative s11b)
            (author :full-affirmative s11d)
            (author :full-affirmative s12p)
            (author :full-affirmative s12j)
            (author :full-affirmative s12g)
            (author :full-affirmative s12r)
            (author :full-affirmative s13c)
            (author :full-affirmative s13l)
            (author :full-affirmative s13m)
            (author :full-affirmative s13pl)
            (author :full-affirmative s13ps)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16d)
            (author :full-negative s16e)
            (author :full-affirmative s16k)
            (author :full-affirmative s17c)
            (author :full-affirmative s17d)
            (author :full-affirmative s17h)
            (author :full-affirmative s17m)
            (author :full-affirmative s17p)
            (author :full-affirmative s17ex)
            (author :full-affirmative s18d)
            (author :full-affirmative s18u)
            (author :full-affirmative s18bf)
            (author :full-affirmative s19a)
            (author :full-affirmative s20p)
            (author :full-affirmative s20k)
            (author :full-affirmative s20b)
            (author :full-affirmative s21m)
            (author :full-affirmative s21ad)
            (author :full-affirmative s22p)
            (author :full-affirmative s22c)
            (author :full-affirmative s22b)
            (author :full-affirmative s23p)
            (author :full-negative s23n)
            (author :full-affirmative s24p)
            (author :full-affirmative s24b)
            (author :full-affirmative s24q)
            (author :full-affirmative s25b)
            (author :full-affirmative s25k)
            (author :full-affirmative s26x)
            (author :full-affirmative s26p)
            (author :full-affirmative s26cv)
            (author :full-affirmative s26y)
            (author :full-affirmative s27a)
            (author :full-affirmative s27h)
            (author :full-affirmative s27sat)
            (author :full-affirmative s27ex)
            (author :full-affirmative s28b)
            (author :full-affirmative s28e)
            (author :full-affirmative s28we)
            (author :full-affirmative s28r)
            (author :full-affirmative s29p)
            (author :full-affirmative s29r)
            (author :full-affirmative s30c)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s31a1)
            (author :full-affirmative s31b))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4cc)
            (s4cc :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s10t)
            (s10t :same-entity s12cs)
            (s12cs :same-entity s13t)
            (s13t :same-entity s17ct)
            (s17ct :same-entity s19co)
            (s19co :same-entity s20cy)
            (s5w :same-entity s7w)
            (s7w :same-entity s9sj)
            (s6crtc :same-entity s9crtc)
            (s9crtc :same-entity s19cn)
            (s2g :same-entity s11g)
            (s11g :same-entity s14g)
            (s19a :same-event s20ap)
            (s20ap :same-event s23ap)
            (s23ap :same-event s24a2)
            (s14p :same-event s16pl))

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
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 间; 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 电视台 :mod 收费; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :mod and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子 ... (6 more)
  you have, the gold does not: 股东 :mod 最大; 股东 :possessor 台; company :part company; province :part city; 设-01 :aspect state; province :part city; 设-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 频道; 条; identity-91 :ARG2 and; and :op1 频道; 主; identity-91 :ARG1 频道; identity-91; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道 ... (32 more)
  you have, the gold does not: and :op1 设-01; 设-01; 设-01 :ARG0 台; 设-01 :ARG1 频道; 设-01 :temporal 现时; 设-01 :aspect state; and :op2 identity-91; 播放-01 :ARG1 频道; 台 :name name; 播放-01 :ARG1 台; and :op3 接收-01; 接收-01 :mod 可; 接收-01 :place 国家; 国家 ... (16 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; name :op1 "新"; name :op2 "时代"; name :op3 "电视"; 频道 :mod 主; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道 ... (11 more)
  you have, the gold does not: 不同-01 :ARG0 频道; 频道 :possessor company; 播放-01 :manner 各自; 各自; 播放-01 :instrument 讯号; 设-01 :ARG0 company
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: name :op1 "刘天均"; 收费; 地区性; name :op1 "加拿大"; name :op2 "视讯"; name :op3 "委员会"; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; 发放-01 :aspect performance; and :op3 启-02 ... (7 more)
  you have, the gold does not: name :op1 "刘"; name :op2 "天均"; and :op3 启-01; 启-01; 启-01 :ARG0 台; 启-01 :ARG1 播放-01; 播放-01; 播放-01 :ARG0 台; 播放-01 :aspect habitual; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 province; 限于-01 :aspect state; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 社群 :place 省内; 省内; include-91 :ARG2 语言; include-91; include-91 :ARG1 and ... (8 more)
  you have, the gold does not: and :op1 限于-02; 限于-02; 限于-02 :ARG0 范围; 范围; 范围 :mod 广播-01; 限于-02 :ARG1 province; 限于-02 :aspect state; 社群 :mod 少数; 社群 :mod 族裔; 社群 :place province; 语言 :example and; 设-01 :ARG3 street; street; street :name name ... (4 more)
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :ARG0 台; 播放-01 :aspect process; 允许-01 :temporal 当年; 当年; 收费-01 :ARG3 定义户; 定义户; 此
  you have, the gold does not: 台 :mod 当年; 播放-01 :aspect habitual; 收费-01 :ARG1 户; 户; 户 :mod 定义; 收费-01 :aspect habitual
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 收费-01 :ARG0 电视; 收费-01; 全国性; 批-01 :ARG0 当局; 当局; 予-01 :ARG0 当局; 此; name :op1 "章建国"; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "章小蕙" ... (16 more)
  you have, the gold does not: 牌照 :mod 收费; 批-01 :ARG0 政府; 政府; name :op1 "章"; name :op2 "建国"; 创办-01 :place city; city; city :name name; 简称-00 :ARG1 company; 简称-00; 简称-00 :ARG2 company; company; company :name name; name :op1 "中文" ... (2 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG0 当局; 牌照 :mod 电视; 电视; 电视 :medium language; and :op2 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 落地-01 :ARG0 company; 落地-01 :range 内; 内; 内 :op1 temporal-quantity; 年 ... (37 more)
  you have, the gold does not: 处于-01 :ARG0 业; 业; 业 :mod 广播; 业 :mod 电视; 业 :place country; country; country :name name; 阶段 :mod 起步; 处于-01 :temporal 当年; 当年; 认为-01 :ARG0 政府; 政府; 竞争-01 :ARG1 电视台; 支持-01 :mod 难以 ... (19 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; company :possessor individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔; 商人 :place city ... (10 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; company :possessor person; person; person :name name; person :mod 华裔; person :place city; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 company; 收购-01 :companion company; 收购-01 :mod 斥资-01; monetary-quantity :quant 925万; 宣布-01 :temporal date-entity; date-entity ... (5 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 government-organization; 批准-01 :ARG1 交易; 项; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and :op1 date-entity; date-entity; date-entity :month 10; date-entity :year 1993; and :op2 date-entity; date-entity ... (25 more)
  you have, the gold does not: and :op1 批-01; 批-01; 批-01 :ARG0 government-organization; 批-01 :ARG1 交易; 批-01 :temporal and; and :op1 None; None; None :year 1993; None :month 10; and :op2 None; None :year 1993; None :month 12; 批-01 :mod 分别; 批-01 :aspect performance ... (16 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 广播-01 :aspect habitual; 继续-01 :temporal 后; and :op2 identity-91; identity-91; identity-91 :ARG1 语言; 服务-01 :medium 语言; 主要; identity-91 :ARG2 and; identity-91 :aspect state; and :op3 开始-01; company ... (7 more)
  you have, the gold does not: 限于-02 :ARG1 province; and :op2 后; 改组-01 :ARG1 company; and :op3 服务-01; 服务-01 :ARG0 company; 服务-01 :ARG1 语言; 服务-01 :medium and; but-91 :ARG1 开始-01; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :mod 会; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 售-01 :aspect process; 计划-01 :temporal date-entity; 发展-05 :aspect process; 发展-05 :manner 集中; 集中
  you have, the gold does not: name :op3 "集团"; 售-01 :temporal date-entity; 售-01 :aspect performance; name :op2 "时代"; 发展-05 :mod 集中
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 有线; 转型-01 :end-state 频道; 广播 ... (9 more)
  you have, the gold does not: 计划-01 :ARG1 转型-03; 转型-03; 转型-03 :ARG1 之; 之; 之 :refer-person 3rd; 之 :refer-number singular; 转型-03 :ARG3 频道; 频道 :mod 有线; 频道 :mod 电视; 频道 :mod 台; 转型-03 :ARG2 频道; 频道; 频道 :mod 地面; 转型-03 :aspect process ... (3 more)
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and; and :op1 改变-01; and :op2 表示-01; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 改变-01; but-91 :ARG2 表示-01; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :aspect state; 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 改革-01; 改革-01 :ARG1 company; 再度; 改革-01 :aspect performance; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 个; 全; 频道 :medium language; 转型-01 :aspect performance ... (58 more)
  you have, the gold does not: have-reason-91 :ARG1 增加-01; 来自-01 :ARG1 移民; and :op1 company; 移民 :mod 逐渐; 移民 :aspect process; 增加-01 :ARG2 and; and :op1 进行-01; 进行-01; 进行-01 :ARG0 company; company; company :name name; 进行-01 :ARG1 改革-01; 改革-01 :ARG0 company; 进行-01 :aspect performance ... (18 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 电视; 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小; name :op1 "香港" ... (11 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; and :op2 转移-02; 转移-02; 转移-02 :ARG1 节目; 节目 :mod 小部分; name :op1 "亚洲"; name :op2 "电视"; 节目 :mod 香港; 转移-02 :ARG2 company; 转移-02 :mod 亦; 转移-02 :aspect performance
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 牌照 :possessor company; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 全国性; 收费; 改为-01 :aspect process; 电视 :place 地区性; 地区性; 收费; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 牌照 :possessor 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 地区性; 改为-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 播放-01 :place 全国; 全国; 亦; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: 播放-01 :scope 国家; 国家; 国家 :mod 全国; 开始-01 :temporal 秋季; 秋季 :mod 同年
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state ... (17 more)
  you have, the gold does not: 总部 :possessor 台; 台; 台 :mod 该; 该; 台 :mod 加西; 台 :place city; 迁至-01 :ARG2 商场; 商场; 商场 :name name; company :part 商场; 旧址 :place street; street; street :name name; 采用-01 :ARG0 台 ... (4 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 全国性; 频道 :mod 另一条; 另一条; 播放-01 :ARG0 频道; 播放-01; 播放-01 :ARG1 节目; 节目; 节目 :medium language; language; language :name name; name :op1 "普通话"; 播放-01 :aspect habitual; 播放-01 :mod 主要 ... (8 more)
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :name name; name :op1 "Talentvision"; name :op2 "II"; 频道 :quant 1; 频道 :unit 条; 频道 :mod 另; 频道 :mod 收费; 创办-01 :aspect performance
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 曾; 启-01 :ARG0 该台; 该台; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect process; 一直; 启-01 :polarity -
  you have, the gold does not: 启-01 :ARG0 台; 台; 台 :mod 该; 该; 启-01 :ARG1 播放-01; 播放-01; 播放-01 :ARG0 台; 播放-01 :aspect habitual; 启-01 :mod 未能
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG0 company; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; 创办-01 :aspect process; 重新; 遂; 再次; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义; 名义 :name name ... (4 more)
  you have, the gold does not: 创办-01 :ARG1 频道; 频道; 频道 :name name; 批-01 :ARG1 申请-01; 启-01 :ARG0 台; 台; 台 :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 启-01 :mod 再
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 主; 套; 购自-01 :aspect performance; 主要; 现时; 播放-01 :frequency 每天; 每天; 重点
  you have, the gold does not: and :op1 播放-01; 播放-01 :frequency None; None; None :ARG1 1; None :ARG2 None; None; None :quant 1; None :unit 天; and :op2 购自-01; and; 购自-01 :aspect state
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :purpose 配合-01; 配合-01; 配合-01 :ARG1 该台 ... (19 more)
  you have, the gold does not: 播放-01 :ARG0 电视剧; 电视剧 :unit 套; 电视剧 :mod 该; 该; 播放-01 :frequency None; None; None :ARG1 2; None :ARG2 None; None; None :quant 1; None :unit 天; 迎合-01 :ARG0 电视剧; 观众 :mod 时区; 播放-01 :purpose 覆盖-01 ... (9 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 电视; 自制-01 :purpose 满足-01; 定下-01 :ARG1 条款; 定下-01; 定下-01 :ARG0 government-organization; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01 :place 本地; 本地; 制作-01 :aspect performance ... (9 more)
  you have, the gold does not: subtract-91 :ARG1 有-01; 有-01; 有-01 :ARG0 company; 有-01 :ARG1 节目; 节目 :mod 自制; 有-01 :purpose 满足-01; 满足-01 :ARG0 company; 条款 :mod 本地; 定-01 :ARG1 条款; 定-01; 定-01 :ARG0 government-organization; 制作-01 :ARG1 条款; 有-01 :mod 亦; 有-01 :aspect state ... (6 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 现时; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity ... (30 more)
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :name name; 节目 :mod 自制; 节目 :poss company; 播放-01 :temporal date-entity; date-entity :time 19h30m; date-entity :frequency None; None; None :ARG1 1; None :ARG2 None; None; None :quant 1; None :unit 天; 长度 :possessor 节目 ... (21 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name; and :op3 individual-person ... (5 more)
  you have, the gold does not: 制作-01 :place 直播室; building :part 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual; and :op1 person; person; person :name name; and :op2 person; person; person :name name; and :op3 person; person; person :name name; 担任-01 :mod 轮流
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (62 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :source and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 播出-01 :aspect habitual ... (29 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; and :op2 介乎-01; 介乎-01; 介乎-01 :ARG0 节目; 介乎-01 :ARG1 range ... (8 more)
  you have, the gold does not: 时段 :mod 节目; 时段 :possessor company; 介乎-01 :ARG1 between; between; between :op1 date-entity; date-entity :time 10h00m; between :op2 date-entity; date-entity :time 12h00m; and :op2 播放-01; 播放-01 :temporal between; between; between :op1 date-entity; date-entity :time 01h30m; between :op2 date-entity ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :overlap 不同-01(s4)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (author :full-affirmative 不同-01(s4)); (document-creation-time :before 创办-01(s6)); (创办-01(s6) :after 获-01(s6)) ... (250 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (identity-91(s1) :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设-01(s3)); (设-01(s3) :overlap 接收-01(s3)); (document-creation-time :before 启-01(s3)); (启-01(s3) :overlap 播放-01(s3)); (author :full-affirmative 设-01(s3)); (document-creation-time :overlap 设-01(s4)); (设-01(s4) :overlap 播放-01(s4)); (document-creation-time :before 获-01(s6)); (获-01(s6) :before 创办-01(s6)); (获-01(s6) :overlap 启-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :before 限于-02(s7)); (限于-02(s7) :overlap 服务-01(s7)); (author :full-affirmative 限于-02(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (允许-01(s8) :overlap 取消-01(s8)); (取消-01(s8) :overlap 来自-01(s8)); (author :full-negative 播放-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请-01(s9)); (申请-01(s9) :before 批-01(s9)); (company(s7) :same-entity company(s9)) ... (64 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 间; 大部分; 设-01 :ARG1 and; and :op1 时段; 节目; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 电视台 :mod 收费; 设-01 :ARG0 company; 设-01 :ARG1 时段; 时段 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子 ... (8 more)
  you have, the gold does not: 股东 :mod 最大; 股东 :possessor 台; company :part company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 条; and :op1 频道; 频道; 频道 :mod 主; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 播放-01 :ARG0 频道; 标清 ... (25 more)
  you have, the gold does not: and :op2 identity-91; and :op1 broadcast-program; broadcast-program :mod 主; name :op1 "1"; name :op2 "台"; broadcast-program; broadcast-program :name name; 播放-01 :ARG1 broadcast-program; and :op3 接收-01; 接收-01 :ARG1 broadcast-program; 接收-01 :mod 可; 接收-01 :instrument and; and; and :op1 电视 ... (14 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; 条; 播放-01 :medium 讯号; 同一; 播放-01 :aspect habitual ... (2 more)
  you have, the gold does not: 不同-01 :ARG0 频道; 不同-01 :ARG1 频道; company :part 频道; 播放-01 :mod 各自; 播放-01 :instrument 讯号; 播放-01 :aspect activity; 设-01 :ARG0 company
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 电视; 电视 :mod 收费; 收费; 地区性; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; 发放-01 :aspect performance; and :op3 启-02; 启-02 ... (4 more)
  you have, the gold does not: 牌照 :mod 收费; and :op3 启-01; 启-01; 启-01 :ARG0 台; 启-01 :ARG1 播-01; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 社群 :place 省内; 省内; include-91 :ARG2 语言; include-91; include-91 :ARG1 and; and :op4 等 ... (4 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 范围 :possessor company; 社群 :mod 少数; 社群 :mod 族裔; 社群 :place 省; 省; 语言 :example and; 设-01 :ARG0 company; name :op1 "市甘比街"; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户; 此
  you have, the gold does not: 播放-01 :aspect activity; 允许-01 :mod 并; 来自-01 :ARG1 收费; 收费; 收费 :mod 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视; 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 全国性; 批-01 :ARG0 当局; 当局; 予-01 :ARG0 当局; 牌照; 牌照 :mod 此; 此 ... (26 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费; 批-01 :ARG0 政府; 政府; 政府 :mod 当局; 予-01 :ARG0 政府; 创办-01 :place city; city; city :name name; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG0 当局; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; 加入-02 :aspect performance; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01 ... (55 more)
  you have, the gold does not: 见-01 :mod 又; 处于-01 :ARG1 业; 业; 业 :mod 广播; 业 :mod 电视; 业 :mod 中文; 业 :mod 加拿大; 处于-01 :ARG2 阶段; 阶段 :mod 起步; 见-01 :temporal 当年; 当年; and :op2 have-reason-91; have-reason-91 :ARG1 加入-02; 加入-02 :ARG0 政府 ... (27 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; company :possessor individual-person; individual-person; individual-person :name name; name :op1 "冯永发"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔 ... (30 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; have-part-91? :ARG1 company; have-part-91?; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; and :op3 收购-01; 收购-01 :ARG0 company; 收购-01 :mod 同时; monetary-quantity :quant "380万"; monetary-quantity :unit 元; 收购-01 :aspect performance
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 批准-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "CRTC"; 项; 分别; 改组-01 :ARG0 台; 亦; and :op3 改组-01; 改组-01; 改组-01 :ARG1 牌照; 电视; 地区性; 原 ... (13 more)
  you have, the gold does not: 批准-01 :ARG0 s12c; 改组-01 :ARG1 台; and :op3 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 company; 改为-01 :aspect performance; and :op4 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 company; 改为-01 :aspect performance
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 广播-01 :aspect habitual; 后 :op1 改组-01; 改组-01; 改组-01 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 语言; 语言; 服务-01 :medium 语言; 语言 :mod 主要; 主要 ... (13 more)
  you have, the gold does not: but-91 :ARG1 and; 广播-01 :place province; 广播-01 :mod 以内; and :op2 服务-01; 服务-01 :ARG0 company; 服务-01 :medium and; and :op3 播放-01; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :mod 会; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 计划-01 :purpose 发展-05; 发展-05 :manner 集中; 集中
  you have, the gold does not: and; and :op1 计划-01; name :op3 "集团"; 售-01 :purpose 发展-05; name :op2 "时代"; 发展-05 :mod 集中
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 转型-01 :source 电视台; 有线; 转型-01 :end-state 频道; 广播; 广播 :mod 地面; 地面 ... (5 more)
  you have, the gold does not: 计划-01 :ARG1 转型-03; 转型-03; 转型-03 :ARG1 之; 之; 之 :refer-person 3rd; 之 :refer-number singular; 转型-03 :ARG2 频道; 频道 :mod 地面; 转型-03 :ARG3 电视台; 转型-03 :aspect process; 加入-02 :ARG1 节目; 加入-02 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 牌照 :possessor company; company; company :name name; name :op1 "城市" ... (5 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 表示-01 :ARG1 放弃-01; 牌照 :mod 城市电视-of-placeholder; 放弃-01 :polarity -; 放弃-01 :aspect state; 听证会 :mod government-organization; but-91 :ARG2 告吹; 告吹; 告吹 :ARG1 计划; 告吹 :mod 因此; 告吹 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :ARG1 company; 再度; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 个; 全; 频道 :medium language; 转型-01 :aspect performance; 转移-01 :ARG2 移民; 移民 :mod country-region; name :op1 "香港" ... (43 more)
  you have, the gold does not: 改革-01 :ARG0 company; and :op2 转型-03; 转型-03; 转型-03 :ARG0 company; 转型-03 :ARG1 company; 转型-03 :ARG2 频道; 频道 :mod 普通话; 转型-03 :temporal date-entity; 转型-03 :aspect performance; 转移-01 :ARG3 移民; 移民 :mod 香港; 转移-01 :ARG2 and; 移民 :mod 中国; 讲-01 :ARG0 移民 ... (11 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 电视; 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小 ... (15 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 顶替-01 :mod 则; and :op2 掉往-01; 掉往-01; 掉往-01 :ARG1 节目; 节目 :mod 小部分; name :op1 "亚洲"; name :op2 "电视"; company :mod 香港; 掉往-01 :ARG2 company ... (3 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 电视; 电视 :place 全国性; 全国性; 电视 :mod 收费; 收费; 改为-01 :aspect process; 改为-01 :source 电视; 电视; 电视 :place 地区性; 地区性; 电视 :mod 收费; 收费; government-organization :ARG2 牌照
  you have, the gold does not: 牌照 :mod 全国性; 牌照 :mod 收费; 改为-01 :source 牌照; 牌照 :mod 地区性; 牌照 :mod 收费; 牌照 :mod 电视; 改为-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 播放-01 :place 全国; 全国; 亦; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: 播放-01 :mod 全国; 开始-01 :temporal 秋季; 秋季 :mod 同年
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; name :op1 "温哥华"; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; name :op1 "列治文"; name :op2 "时代坊"; name :op3 "商场" ... (21 more)
  you have, the gold does not: 迁至-01 :ARG0 台; 台; 台 :mod 该; 该; 台 :mod 加西; 台 :mod 温哥华; 台 :part 总部; 迁至-01 :ARG2 商场; 商场; 商场 :mod 时代坊; 商场 :mod 列治文; 商场 :possessor company; name :op1 "百老汇西街"; city :part road ... (6 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视; 电视 :mod 收费; 收费; 全国性; 频道 :mod 另一条; 另一条; 节目 :medium language; language; language :name name; name :op1 "普通话"; 主要; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name ... (3 more)
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :mod 另; 频道 :quant 1; 频道 :unit 条; 频道 :mod 收费; 申请-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"; and :op2 播放-01 ... (1 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 曾; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 一直
  you have, the gold does not: 启-01 :ARG0 台; 台; 台 :mod 该; 该; 播-01 :ARG0 台; 播-01 :aspect performance
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :aspect process; 重新; 遂; 再次; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 启-01 :manner 名义; 启-01 :mod 再
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 主; 频道 :possessor company; 套; name :op1 "中国"; name :op2 "大陆"; 购自-01 :aspect performance; 主要; 播放-01 :frequency 每天; 每天; 重点
  you have, the gold does not: and :op1 播放-01; company :part 频道; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; and :op2 购自-01; 购自-01 :ARG0 company; and; name :op1 "中国大陆"; 购自-01 :aspect state
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 天; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and; and :op1 东; 东 ... (10 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东; 两岸 :mod 西; 覆盖-01 :instrument 讯号 ... (5 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 电视; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 本地; 制作-01 :aspect performance; 满足-01 :aspect performance ... (5 more)
  you have, the gold does not: subtract-91 :ARG1 have-91; have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 节目 :mod 自制; have-91 :mod 亦; have-91 :purpose 满足-01; 满足-01 :ARG0 节目; 满足-01 :ARG1 条款; 条款 :mod 本地; 条款 :mod 制作; have-91 :aspect state; 购入-01 :ARG0 company; 购入-01 :source 海外
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; rate-entity-91 :ARG2 date-entity; date-entity :time h19m30 ... (36 more)
  you have, the gold does not: 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 自制; company :part broadcast-program; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity :unit 天; 播放-01 :temporal date-entity; date-entity :time 19h30m; 19h30m; and :op2 为-01; 为-01; 为-01 :ARG0 节目; 节目 :mod 工作日 ... (24 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name; 担任-01 :manner 轮流; 轮流
  you have, the gold does not: 制作-01 :place 直播室; 直播室 :mod 直播; building :part 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual; 担任-01 :mod 轮流
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; company; company :name name; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目 ... (63 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :source and; name :op2 "中央"; name :op3 "电视台"; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 播出-01 :aspect performance; and :op3 自制-01; 节目 :mod 其它 ... (30 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 介乎-01 :ARG0 时段; 节目 :temporal 时段; 节目; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; 介乎-01 :ARG0 节目 ... (14 more)
  you have, the gold does not: 介乎-01 :ARG1 时段; 时段 :mod 节目; 时段 :medium language; 时段 :possessor company; 介乎-01 :ARG2 and; and; and :op1 date-entity; date-entity :time 10h00m; and :op2 date-entity; date-entity :time 12h00m; 介乎-01 :ARG1 时段; 时段; 时段 :mod 节目; 时段 :medium language ... (8 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播放-01(s3)); (播放-01(s4) :overlap 设-01(s4)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)); (document-creation-time :before 限于-01(s7)); (限于-01(s7) :overlap 广播-01(s7)); (服务-01(s7) :overlap 设-01(s7)); (author :full-affirmative 广播-01(s7)); (author :full-affirmative 总部(s7)); (author :full-affirmative 社群(s7)); (台(s6) :same-entity company(s7)) ... (200 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (identity-91(s2) :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (设有-01(s3) :overlap identity-91(s3)); (document-creation-time :before 启-01(s3)); (不同-01(s4) :overlap 设-01(s4)); (创办-01(s6) :overlap 获-01(s6)); (创办-01(s6) :overlap 发放-01(s6)); (创办-01(s6) :overlap 启-01(s6)); (创办-01(s6) :overlap 播-01(s6)); (document-creation-time :before date-entity(s6)); (author :full-affirmative 启-01(s6)); (author :full-affirmative date-entity(s6)); (document-creation-time :overlap 限于-01(s7)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 取消-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请-01(s9)); (申请-01(s9) :overlap 批-01(s9)); (company(s7) :same-entity company(s9)); (government-organization(s6) :same-entity government-organization(s9)); (document-creation-time :before 见-01(s10)); (见-01(s10) :overlap have-reason-91(s10)); (have-reason-91(s10) :overlap 加入-02(s10)) ... (91 more)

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
        :ARG1 (s1b / 牌坊 :mod 贞孝 :mod 节烈)
        :ARG2 (s1k / 种 :quant 1 :part-of (s1b2 / 牌坊))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1b
        :ARG2 (s1p / 产物 :mod 文化 :temporal (s1g / 古代 :mod (s1c / country :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2b / 牌坊 :mod 贞孝 :mod 节烈)
    :ARG2 (s2p / 产物
        :ARG1-of (s2d / 衍生-01
            :aspect performance
            :cause (s2z / 制度 :mod 贞节 :mod 旌表 :place (s2s / 社会 :mod 封建 :part-of (s2c / country :name (s2n / name :op1 "中国"))))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3b / 牌坊 :mod 贞孝 :mod 节烈)
        :ARG2 (s3j / 奖励 :purpose (s3p / 表扬-01 :aspect performance :ARG1 (s3x / 行为 :mod (s3y / 守节-01 :ARG0 (s3w / 女性) :aspect performance) :mod (s3z / 守孝-00 :ARG0 s3w :aspect performance))))
        :aspect state)
    :ARG2 (s3c / 看重-01
        :ARG0 (s3co / 社会 :mod (s3cn / country :name (s3n / name :op1 "中国")) :temporal (s3f / 时代 :mod 封建))
        :ARG1 (s3q / and :op1 (s3p1 / 贞操 :possessor (s3f2 / 妇女)) :op2 (s3p2 / 孝义 :possessor s3f2))
        :degree (s3d / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / have-reason-91
    :ARG1 (s4q / 区分-02
        :aspect performance
        :ARG1 (s4b / 牌坊 :mod 贞孝节烈)
        :ARG2 (s4a / and :op1 (s4t1 / 牌坊 :mod 贞节) :op2 (s4t2 / 牌坊 :mod 贞寿) :op3 (s4t3 / 牌坊 :mod 贞烈) :op4 (s4t4 / 牌坊 :mod 节孝) :op5 (s4t5 / 牌坊 :mod 节烈))
        :mod 亦)
    :ARG2 (s4d / 不同-01
        :ARG1 (s4j / 事迹 :mod 生平 :possessor (s4p / 人士 :mod (s4g / 每个) :ARG1-of (s4bb / 表扬-01 :aspect performance)))
        :mod 均
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5z / 制度 :mod 旌表 :mod 贞节)
        :temporal (s5ea / 早于-01 :ARG0 s5z :ARG1 (s5qin / 秦代))
        :mod 已经
        :aspect state)
    :ARG2 (s5and / and
        :op1 (s5zh / 追溯-02
            :ARG0 (s5jz / 记载 :mod 最早 :topic (s5bb / 牌坊 :mod 贞孝 :mod 节烈))
            :ARG1 (s5mdai / 明代)
            :aspect performance)
        :op2 (s5de / 得到-01
            :ARG0 s5bb
            :ARG1 (s5bh / 保证 :mod 法制)
            :temporal (s5nj / 年间 :mod (s5mdai2 / 明代))
            :mod 亦
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6b / 牌坊 :mod 贞孝 :mod 节烈)
    :temporal (s6e / 二代 :mod 明清)
    :place (s6l / 各地 :part-of (s6c / country :name (s6n / name :op1 "中国")))
    :mod 大肆
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7a / 拨发-01
        :ARG0 (s7g / 政府)
        :ARG1 (s7y / 银两)
        :purpose (s7b / 兴建-01 :ARG1 (s7bp / 牌坊 :mod 贞孝 :mod 节烈))
        :temporal (s7c / 清代)
        :aspect performance)
    :ARG2 (s7k / 种 :quant 1 :part-of (s7m / 方法 :quant 3 :unit 种 :purpose (s7r / 表扬-01 :ARG0 (s7cz / 朝廷) :ARG1 (s7q / 贞节) :aspect performance)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8r / have-reason-91
    :ARG1 (s8set / 设立-01
        :ARG1 (s8jx / 节孝祠)
        :place (s8dd / 地方 :mod 各 :part-of (s8cn / country :name (s8nn / name :op1 "中国")))
        :temporal (s8qing / 清代)
        :aspect performance)
    :ARG2 (s8dl / 达到-01
        :polarity -
        :ARG1 (s8e / 效果 :ARG1-of (s8zx / 彰显-01 :ARG1 (s8sj / 守节-01 :aspect performance) :aspect performance))
        :cause (s8yx / 有限-01 :ARG1 (s8y / 数目 :mod (s8yl / 银两 :purpose (s8jian / 建-01 :ARG1 (s8ppp / 牌坊) :aspect performance)) :aspect state))
        :temporal (s8last / 最后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9p / 实行-01
    :ARG0 (s9g / 政府 :mod 北洋)
    :ARG1 (s9t / 旌表-01 :mod 贞节)
    :temporal (s9h / 后 :op1 (s9j / 建立-01 :ARG1 (s9z / country :name (s9nn / name :op1 "中华民国"))))
    :mod 仍
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 遭到-01
    :ARG0 (s10x / 习惯 :mod 风俗 :ARG1-of (s10y / 要求-01 :ARG1 (s10z / 恪守-01 :ARG0 (s10w / 女性) :ARG1 (s10c / 贞节) :aspect state) :aspect state))
    :ARG1 (s10ch / 冲击-01
        :ARG0 (s10l / and
            :op1 (s10f / 解放-01 :ARG1 s10w :aspect performance)
            :op2 (s10g / 倡议 :mod (s10p / 平等 :mod 男女) :ARG1-of (s10q / 引发-01 :ARG0 (s10rv / 运动 :mod 新文化) :aspect performance)))
        :ARG1 s10x
        :aspect performance)
    :mod 但
    :temporal (s10bu / 不久)
    :mod 即
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11d / 废除-01
    :ARG0 (s11g / 国民政府)
    :ARG1 (s11t / 旌表-01 :mod 贞节)
    :temporal (s11h / 后 :op1 (s11e / 执政-01 :ARG0 s11g :aspect state))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12b / 文物局 :part-of (s12c / county :name (s12n / name :op1 "衡阳县") :part-of (s12p / province :name (s12n2 / name :op1 "湖南省") :part-of (s12co / country :name (s12n3 / name :op1 "中华" :op2 "人民" :op3 "共和国"))))
    :manner (s12k2 / 考查-01 :ARG0 s12b :aspect performance)
    :ARG1 (s12m / 牌坊 :quant 1 :unit 座 :mod 最后 :mod 贞孝 :mod 节烈
        :ARG1-of (s12e / 存在-01 :ARG0 (s12cn / country :name (s12nn / name :op1 "中国")) :mod 现 :aspect state)
        :ARG1-of (s12k / 考证-01 :ARG1 (s12t / 时间) :mod 可 :aspect state))
    :temporal (s12y / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13o / 位于-01
        :ARG0 (s13b / 牌坊 :mod 这 :quant 1 :unit 座)
        :ARG1 (s13v / human-settlement :name (s13n / name :op1 "柳树" :op2 "村") :part-of (s13t2 / human-settlement :name (s13n2 / name :op1 "台源" :op2 "镇") :part-of (s13c / county :mod 该)))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13v2 / 村民 :mod 当地)
        :ARG1 s13b
        :affectee (s13w / individual-person :name (s13nn / name :op1 "廖黄氏") :mod 寡妇 :ARG0-of (s13sx / 守节-01 :aspect performance))
        :temporal (s13yr / 于 :op1 (s13d / date-entity :year 1921))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14p / 放-01 :ARG1 (s14s / 石匾) :ARG2 (s14u / 上 :op1 (s14b / 牌坊)) :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14c / 字 :quant 4 :ARG1-of (s14w / 题写-01 :ARG0 (s14x / individual-person :name (s14nm / name :op1 "徐世昌") :ARG1-of (s14h / have-org-role-91 :ARG2 (s14cc / country :name (s14nc / name :op1 "中华民国")) :ARG3 (s14t / 总统 :mod 大 :ord (s14o / ordinal-entity :value 2)))) :ARG1 (s14q / string-entity :value "节励松筠") :aspect performance))
        :ARG2 s14s
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15n / 不同-01
        :ARG1 (s15f / 形式 :mod 建筑 :ARG0-of (s15g / 因应-01 :ARG1 (s15di / 地区 :mod 各)))
        :mod 略
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91 :ARG1 (s15bu / 建筑) :ARG2 (s15pl / 形式 :mod 牌楼) :mod 一般 :aspect state)
        :op2 (s15j / identity-91 :ARG1 (s15bu2 / 建筑 :mod 少数) :ARG2 (s15mb / 形式 :mod 墓碑) :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16w / 字 :quant 4 :mod 大 :place (s16up / 上面) :ARG1-of (s16cy / 常用-01 :aspect habitual))
        :ARG2 (s16e / string-entity :value "钦旌节孝")
        :aspect state)
    :op2 (s16o / or
        :op1 (s16rec / 记载-01 :ARG1 (s16p / 事迹 :mod 节妇 :mod 资料 :mod 相) :place (s16xa / 下 :op1 (s16y / 其 :refer-person 3rd :refer-number singular)) :aspect performance)
        :op2 (s16f / 附-01 :ARG1 (s16pj / 诗句 :mod 相关 :mod 对联) :place (s16ce / 侧 :quant 2) :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17b / 兴建-01 :ARG1 (s17p / 牌坊 :mod 贞孝 :mod 节烈) :aspect performance)
    :ARG2 (s17g / 得到-01 :ARG0 s17p :ARG1 (s17a / 准许-01 :ARG0 (s17o / 官方)) :mod 必须 :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18m / 掌控-01 :ARG0 (s18g / 官 :mod 地方) :ARG1 (s18p / 程序 :mod 建造) :aspect state)
    :op2 (s18r / 报告-01 :ARG0 s18g :ARG2 (s18d / 督抚 :mod 直省) :temporal (s18h / 后 :op1 (s18c / 查访-01 :ARG0 s18g :aspect performance)) :aspect performance)
    :op3 (s18qz / 奏请-01 :ARG0 s18g :ARG1 (s18tp / 旌表-01 :aspect performance) :ARG2 (s18li / government-organization :name (s18ln / name :op1 "礼部")) :temporal (s18rs / 然后) :manner (s18sl / 上报-01 :ARG0 s18g :ARG2 s18li :aspect performance) :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19z / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19b / and
            :op1 (s19c / 建-01 :ARG0 (s19p / and :op1 (s19ps / 人 :ARG1-of (s19bp / 褒扬-01 :aspect performance)) :op2 (s19j / 家属) :op3 (s19t / 同乡)) :ARG1 (s19bz / 坊) :affectee (s19qi / 其 :refer-person 3rd :refer-number singular) :aspect performance)
            :op2 (s19l / 立-01 :ARG1 (s19bq / 碑) :aspect performance))
        :temporal (s19tt / 时期 :mod (s19gb / 政府 :mod 北洋))
        :aspect performance)
    :op2 (s19q / 撰写-01 :ARG0 (s19gc / 官员 :mod 地方) :ARG1 (s19ba / 碑文) :mod 亦 :mod 亲 :aspect performance))

# ::snt 20
# sentence level graph:
(s20c / 撰写-01
    :ARG0 (s20h / individual-person :name (s20n / name :op1 "黄绶") :ARG1-of (s20o / have-org-role-91 :ARG2 (s20g / government-organization :name (s20nn / name :op1 "四川" :op2 "高等" :op3 "检察厅")) :ARG3 (s20t / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20w / individual-person :name (s20nw / name :op1 "牛萧福贞") :mod 寡妇 :ARG0-of (s20d / 惨死-01 :place (s20cc / city :name (s20nc / name :op1 "成都")) :aspect performance))
    :temporal (s20da / date-entity :year 1924 :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91 :ARG1 (s21l / 地区 :mod 台金) :ARG2 (s21p / 牌坊 :quant (10 :mod 至少) :unit 座 :mod 贞孝 :mod 节烈) :aspect state)
    :op2 (s21i / 列为-01
        :ARG1 (s21q / 牌坊 :mod 节孝 :possessor (s21m / individual-person :name (s21mn / name :op1 "邱良功") :mod 母) :ARG0-of (s21w / 位于-01 :ARG1 (s21c / county :name (s21cn / name :op1 "金门" :op2 "县"))))
        :ARG2 (s21g / 古迹 :mod 国定)
        :mod 更
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊 :mod 其他 :mod 有名 :mod 贞孝 :mod 节烈)
    :ARG1 (s22a / and
        :op1 (s22l / 牌坊 :mod 贞孝 :possessor (s22lp / individual-person :name (s22ln / name :op1 "林氏")) :place (s22lpl / city-district :name (s22lpn / name :op1 "大甲区") :part-of (s22lc / city :name (s22lcn / name :op1 "台中市"))))
        :op2 (s22m / 牌坊 :mod 节孝 :possessor (s22hp / individual-person :name (s22hn / name :op1 "黄氏")) :place (s22nei / 内 :op1 (s22park / park :name (s22pn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园") :part-of (s22tbj / city :name (s22tn / name :op1 "台北市")))))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 根据-01 :ARG1 (s23r / 报道-01 :ARG0 (s23n / newspaper :name (s23nn / name :op1 "厦门" :op2 "晚报")) :temporal (s23d / date-entity :year 2013) :aspect performance) :aspect state)
    :op2 (s23e / exist-91 :ARG1 (s23f / city :name (s23fn / name :op1 "厦门市") :part-of (s23fp / province :name (s23fpn / name :op1 "福建省"))) :ARG2 (s23p / 牌坊 :quant (11 :mod 总共) :unit 座 :mod 贞孝 :mod 节烈) :mod 还 :temporal (s23t / 现在) :aspect state)
    :op3 (s23e2 / exist-91 :ARG1 (s23h / province :name (s23hn / name :op1 "湖南省")) :ARG2 (s23p2 / 牌坊 :quant (1 :mod 至少) :unit 座) :aspect state))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24s / 社会 :mod 现代)
    :mod 普遍
    :ARG1 (s24i / identity-91
        :ARG1 (s24b / 束缚-01 :ARG0 (s24bn / 牌坊 :mod 贞节) :ARG1 (s24z / 自由 :possessor (s24w / 女子)) :aspect state)
        :ARG2 (s24t / 糟粕 :part-of (s24c / 社会 :mod 封建))
        :aspect state)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25c / 认为-01
    :ARG0 (s25sc / 学者 :mod 现代)
    :mod 亦
    :ARG1 (s25and / and
        :op1 (s25i / identity-91
            :ARG1 (s25bu / 牌坊 :mod 贞节)
            :ARG2 (s25t / 工具 :purpose (s25y / 炫耀-01 :ARG0 (s25h / 人家 :mod 大户 :ARG1-of (s25ry / 富有-01 :aspect state)) :ARG1 (s25dz / 地位 :mod 显赫 :possessor (s25q / 其 :refer-person 3rd :refer-number singular)) :aspect performance))
            :mod 其实
            :aspect state)
        :op2 (s25j / 进行-01
            :polarity -
            :ARG1 (s25gh / 关怀-01 :ARG1 (s25wo / 妇女 :ARG0-of (s25sj / 守节-01 :aspect performance)) :mod 真正 :aspect performance)
            :aspect activity))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (s1i :overlap s1i2)
        (document-creation-time :overlap s2i)
        (s2i :before s2d)
        (document-creation-time :overlap s3i)
        (s3i :overlap s3p)
        (s3i :overlap s3y)
        (s3i :overlap s3z)
        (s3i :overlap s3c)
        (s3i :overlap s3f)
        (document-creation-time :overlap s4q)
        (s4q :overlap s4d)
        (s4q :overlap s4bb)
        (document-creation-time :before s5zh)
        (s5zh :before s5e)
        (s5e :overlap s5ea)
        (s5ea :overlap s5qin)
        (s5zh :overlap s5de)
        (s5zh :overlap s5mdai)
        (document-creation-time :before s5mdai2)
        (s5de :overlap s5nj)
        (document-creation-time :before s6x)
        (s6x :overlap s6e)
        (document-creation-time :before s7a)
        (s7a :overlap s7i)
        (s7a :overlap s7b)
        (s7a :overlap s7r)
        (s7a :overlap s7c)
        (document-creation-time :before s8set)
        (s8set :overlap s8dl)
        (s8set :overlap s8qing)
        (s8dl :overlap s8zx)
        (s8dl :overlap s8sj)
        (s8dl :overlap s8yx)
        (s8yx :overlap s8jian)
        (s8dl :overlap s8last)
        (document-creation-time :before s9p)
        (s9p :before s9j)
        (s9p :overlap s9t)
        (document-creation-time :before s10r)
        (s10r :overlap s10ch)
        (s10r :overlap s10y)
        (s10r :overlap s10z)
        (s10r :overlap s10bu)
        (s10ch :overlap s10f)
        (s10ch :before s10q)
        (document-creation-time :before s11d)
        (s11d :before s11e)
        (s11d :overlap s11t)
        (document-creation-time :before s12f)
        (document-creation-time :before s12y)
        (s12y :overlap s12f)
        (s12f :overlap s12k2)
        (s12f :overlap s12e)
        (s12f :overlap s12k)
        (document-creation-time :before s13j)
        (s13j :overlap s13d)
        (document-creation-time :before s13d)
        (s13j :overlap s13sx)
        (s13j :overlap s13yr)
        (document-creation-time :overlap s13o)
        (document-creation-time :overlap s14p)
        (s14p :overlap s14k)
        (s14k :before s14w)
        (document-creation-time :overlap s15n)
        (s15n :overlap s15g)
        (s15n :overlap s15i)
        (s15n :overlap s15j)
        (document-creation-time :overlap s16i)
        (s16i :overlap s16cy)
        (s16i :overlap s16rec)
        (s16i :overlap s16f)
        (document-creation-time :overlap s17b)
        (s17b :overlap s17g)
        (s17b :overlap s17a)
        (document-creation-time :before s18m)
        (s18m :overlap s18r)
        (s18r :before s18c)
        (s18r :after s18qz)
        (s18qz :overlap s18tp)
        (s18qz :overlap s18sl)
        (s18qz :overlap s18rs)
        (document-creation-time :before s19z)
        (s19z :overlap s19c)
        (s19z :overlap s19l)
        (s19z :overlap s19bp)
        (s19z :overlap s19q)
        (s19z :overlap s19tt)
        (document-creation-time :before s20c)
        (s20c :overlap s20d)
        (s20c :overlap s20da)
        (document-creation-time :before s20da)
        (document-creation-time :overlap s21e)
        (s21e :overlap s21i)
        (s21i :overlap s21w)
        (document-creation-time :overlap s22b)
        (document-creation-time :before s23d)
        (s23d :overlap s23r)
        (s23r :overlap s23b)
        (document-creation-time :overlap s23e)
        (document-creation-time :overlap s23e2)
        (document-creation-time :overlap s23t)
        (document-creation-time :overlap s24a)
        (s24a :overlap s24b)
        (s24a :overlap s24i)
        (document-creation-time :overlap s25c)
        (s25c :overlap s25i)
        (s25c :overlap s25y)
        (s25c :overlap s25ry)
        (s25c :overlap s25j)
        (s25c :overlap s25gh)
        (s25c :overlap s25sj))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1i2)
        (author :full-affirmative s2i)
        (author :full-affirmative s2d)
        (author :full-affirmative s3i)
        (author :full-affirmative s3p)
        (author :full-affirmative s3y)
        (author :full-affirmative s3z)
        (author :full-affirmative s3c)
        (author :full-affirmative s4q)
        (author :full-affirmative s4d)
        (author :full-affirmative s4bb)
        (author :full-affirmative s5e)
        (author :full-affirmative s5ea)
        (author :full-affirmative s5zh)
        (author :full-affirmative s5de)
        (author :full-affirmative s6x)
        (author :full-affirmative s7a)
        (author :full-affirmative s7i)
        (author :full-affirmative s7b)
        (author :full-affirmative s7r)
        (author :full-affirmative s8set)
        (author :full-negative s8dl)
        (author :full-affirmative s8zx)
        (author :full-affirmative s8sj)
        (author :full-affirmative s8yx)
        (author :full-affirmative s8jian)
        (author :full-affirmative s9p)
        (author :full-affirmative s9j)
        (author :full-affirmative s9t)
        (author :full-affirmative s10r)
        (author :full-affirmative s10ch)
        (author :full-affirmative s10y)
        (author :full-affirmative s10z)
        (author :full-affirmative s10f)
        (author :full-affirmative s10q)
        (author :full-affirmative s11d)
        (author :full-affirmative s11e)
        (author :full-affirmative s11t)
        (author :full-affirmative s12f)
        (author :full-affirmative s12e)
        (author :full-affirmative s12k2)
        (author :neutral-affirmative s12k)
        (author :full-affirmative s13j)
        (author :full-affirmative s13sx)
        (author :full-affirmative s13o)
        (author :full-affirmative s14p)
        (author :full-affirmative s14k)
        (author :full-affirmative s14w)
        (author :full-affirmative s15n)
        (author :full-affirmative s15g)
        (author :full-affirmative s15i)
        (author :full-affirmative s15j)
        (author :full-affirmative s16i)
        (author :full-affirmative s16cy)
        (author :neutral-affirmative s16rec)
        (author :full-affirmative s16f)
        (author :full-affirmative s17b)
        (author :full-affirmative s17g)
        (author :full-affirmative s17a)
        (author :full-affirmative s18m)
        (author :full-affirmative s18r)
        (author :full-affirmative s18c)
        (author :full-affirmative s18qz)
        (author :full-affirmative s18tp)
        (author :full-affirmative s18sl)
        (author :full-affirmative s19z)
        (author :full-affirmative s19c)
        (author :full-affirmative s19l)
        (author :full-affirmative s19bp)
        (author :full-affirmative s19q)
        (author :full-affirmative s20c)
        (author :full-affirmative s20d)
        (author :full-affirmative s21e)
        (author :full-affirmative s21i)
        (author :full-affirmative s21w)
        (author :full-affirmative s22b)
        (author :full-affirmative s23b)
        (author :full-affirmative s23r)
        (author :full-affirmative s23e)
        (author :full-affirmative s23e2)
        (author :full-affirmative s24a)
        (author :full-affirmative s24b)
        (author :full-affirmative s24i)
        (author :full-affirmative s25c)
        (author :full-affirmative s25i)
        (author :full-affirmative s25y)
        (author :full-affirmative s25ry)
        (author :full-negative s25j)
        (author :full-affirmative s25gh)
        (author :full-affirmative s25sj))
    :coref ((s1b :same-entity s2b)
        (s2b :same-entity s3b)
        (s3b :same-entity s4b)
        (s4b :same-entity s5bb)
        (s5bb :same-entity s6b)
        (s6b :same-entity s7bp)
        (s7bp :same-entity s8ppp)
        (s8ppp :same-entity s12m)
        (s12m :same-entity s13b)
        (s13b :same-entity s14b)
        (s14b :same-entity s17p)
        (s17p :same-entity s21p)
        (s21q :subset-of s21p)
        (s1c :same-entity s2c)
        (s2c :same-entity s3cn)
        (s3cn :same-entity s6c)
        (s6c :same-entity s8cn)
        (s8cn :same-entity s12cn)
        (s3w :same-entity s10w)
        (s9g :same-entity s19gb)
        (s19gb :same-entity s19g)
        (s9z :same-entity s14cc)
        (s2z :same-entity s5z)
        (s12p :same-entity s23h)
        (s12c :same-entity s13c)
        (s9t :same-event s11t)
        (s11t :same-event s18tp)
        (s6x :same-event s7b)
        (s7b :same-event s17b)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and :op1 (s1i / identity-91 :ARG1 (s1p / 牌坊 :mod 贞孝 :mod 节烈) :ARG2 (s1k / 种 :quant 1 :part-of (s1b / 牌坊)) :aspect state) :op2 (s1i2 / identity-91 :ARG1 s1p :ARG2 (s1w / 产物 :mod 文化 :mod 古代 :place (s1c / country :name (s1n / name :op1 "中国"))) :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91 :ARG1 (s2p / 牌坊 :mod 贞孝 :mod 节烈) :ARG2 (s2c / 产物 :ARG1-of (s2d / 衍生-01 :ARG1 s2p :cause (s2z / 制度 :mod 旌表 :mod 贞节 :place (s2sh / 社会 :mod 封建 :place (s2co / country :name (s2n / name :op1 "中国")))) :aspect performance)) :aspect state)

# ::snt 3
# sentence level graph:
(s3r / have-reason-91 :ARG1 (s3i / identity-91 :ARG1 (s3p / 牌坊 :mod 贞孝 :mod 节烈) :ARG2 (s3k / 奖励 :purpose (s3b / 表扬-01 :ARG1 (s3xw / 行为 :ARG0 (s3nv / 女性) :mod (s3sx / 守节-01 :ARG0 s3nv :aspect state) :mod (s3sxx / 守孝-01 :ARG0 s3nv :aspect state)) :aspect habitual)) :aspect state) :ARG2 (s3f / 看重-01 :ARG0 (s3sh / 社会 :mod (s3c / country :name (s3cn / name :op1 "中国"))) :temporal (s3sd / 时代 :mod 封建) :ARG1 (s3a / and :op1 (s3zc / 贞操 :possessor (s3wn / 妇女)) :op2 孝义) :degree (s3ff / 非常) :aspect state))

# ::snt 4
# sentence level graph:
(s4r / have-reason-91 :ARG1 (s4q / 区分-01 :ARG1 (s4z / 牌坊 :mod 贞孝节烈) :ARG2 (s4p / 牌坊 :example (s4a / and :op1 贞节 :op2 贞寿 :op3 贞烈 :op4 节孝 :op5 节烈)) :mod 亦 :mod 会 :aspect performance) :ARG2 (s4d2 / 不同-01 :ARG1 (s4s / 事迹 :mod 生平 :possessor (s4r2 / 人士 :mod 每个 :ARG1-of (s4bp / 表扬-01 :aspect performance))) :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and :op1 (s5b / but-91 :ARG1 (s5e / 早于-01 :ARG1 (s5i / 存在-01 :ARG1 (s5z / 制度 :mod 旌表 :mod 贞节) :aspect state) :ARG2 (s5qd / 秦代) :mod 就 :mod 已经 :aspect state) :ARG2 (s5t / 追溯-02 :ARG1 (s5j / 记载-01 :ARG1 (s5p / 牌坊 :mod 贞孝 :mod 节烈) :mod (s5zao / 早 :degree (s5zui / 最)) :mod 有关) :goal (s5ms / 明代) :aspect state)) :op2 (s5g / 得到-01 :ARG0 s5p :ARG1 (s5bz / 保证 :mod 法制) :temporal (s5nj / 年间 :mod s5ms) :mod 亦 :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01 :ARG1 (s6p / 牌坊 :mod 贞孝节烈) :temporal (s6t / 代 :quant 2 :mod 明清) :place (s6l / 地 :mod 各 :part-of (s6c / country :name (s6n / name :op1 "中国"))) :mod 大肆 :aspect activity)

# ::snt 7
# sentence level graph:
(s7i / identity-91 :ARG1 (s7b / 拨发-01 :ARG0 (s7g / 政府 :mod 当局) :ARG1 (s7y / 银两) :purpose (s7x / 兴建-01 :ARG1 (s7p / 牌坊 :mod 贞孝 :mod 节烈) :aspect performance) :temporal (s7q / 清代) :aspect performance) :ARG2 (s7k / 种 :quant 1 :part-of (s7f / 方法 :quant 3 :mod 旌表 :purpose (s7z / 表扬-01 :ARG0 (s7ct / 朝廷) :ARG1 (s7zj / 贞节) :aspect habitual))) :aspect state)

# ::snt 8
# sentence level graph:
(s8r / have-reason-91 :ARG1 (s8e / 设立-01 :ARG0 (s8d / 当局 :mod 清代) :ARG1 (s8j / 祠 :mod 节孝) :place (s8l / 地 :mod 各 :part-of (s8c / country :name (s8n / name :op1 "中国"))) :aspect performance) :ARG2 (s8f / 达不到-01 :ARG1 (s8x / 效果 :mod (s8zh / 彰显-01 :ARG1 (s8a / and :op1 (s8sj / 守节-01 :aspect state) :op2 (s8sxx / 守孝-01 :aspect state)) :aspect performance)) :cause (s8yx / 有限-01 :ARG1 (s8sm / 数目 :mod (s8yl / 银两 :purpose (s8jz / 建-01 :ARG1 (s8p / 牌坊 :mod 贞孝 :mod 节烈) :aspect performance))) :aspect state) :temporal (s8z / 最后) :aspect performance))

# ::snt 9
# sentence level graph:
(s9p / 实行-01 :ARG0 (s9g / 政府 :mod 北洋) :ARG1 (s9z / 旌表 :mod 贞节) :temporal (s9h / 后 :op1 (s9j / 建立-01 :ARG1 (s9c / country :name (s9n / name :op1 "中华民国")) :aspect performance)) :mod 仍 :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 遭到-01 :ARG1 (s10c / 冲击-01 :ARG0 (s10ap / and :op1 (s10jf / 解放-01 :ARG1 (s10nv / 女性) :ARG1-of (s10yd / 引发-01 :ARG0 (s10xw / 运动 :mod 新文化) :aspect performance) :aspect performance) :op2 (s10qy / 倡议 :mod 平等 :mod 男女 :ARG1-of s10yd)) :ARG1 (s10x / 习惯 :mod 风俗 :ARG1-of (s10yq / 要求-01 :ARG1 (s10k / 恪守-01 :ARG0 s10nv :ARG1 (s10z / 贞节) :aspect state) :aspect state)) :aspect performance) :temporal (s10bj / 不久) :mod 但 :mod 即 :aspect performance)

# ::snt 11
# sentence level graph:
(s11p / 废除-01 :ARG0 (s11g / 国民政府) :ARG1 (s11z / 旌表 :mod 贞节) :temporal (s11h / 后 :op1 (s11e / 执政-01 :ARG0 s11g :aspect performance)) :aspect performance)

# ::snt 12
# sentence level graph:
(s12v / 考查-01 :ARG0 (s12w / 文物局 :place (s12x / county :name (s12xn / name :op1 "衡阳县") :part-of (s12p / province :name (s12pn / name :op1 "湖南省") :part-of (s12c / country :name (s12cn / name :op1 "中华" :op2 "人民" :op3 "共和国"))))) :ARG1 (s12f / 发现-01 :ARG0 s12w :ARG1 (s12b / 牌坊 :quant 1 :unit 座 :mod 最后 :mod 贞孝 :mod 节烈 :ARG1-of (s12e / 存在-01 :mod 现存 :place s12c :aspect state) :ARG1-of (s12k / 考证-01 :mod 可 :ARG1 (s12t / 时间) :aspect state)) :aspect performance) :temporal (s12d2 / date-entity :year 2015) :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and :op1 (s13l / 位于-01 :ARG1 (s13b / 牌坊 :mod 这) :place (s13cz / 村 :mod 柳树 :part-of (s13z / 镇 :mod 台源 :part-of (s13x / 县 :mod (s13g / 该)))) :aspect state) :op2 (s13j / 建-01 :ARG0 (s13v / 村民 :mod 当地) :ARG1 s13b :affectee (s13w / individual-person :name (s13wn / name :op1 "廖黄氏") :mod 寡妇 :mod (s13sj / 守节-01 :ARG0 s13w :aspect state)) :temporal (s13y / date-entity :year 1921) :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and :op1 (s14f / 放-01 :ARG1 (s14s / 石匾) :place (s14p / 牌坊) :aspect performance) :op2 (s14k / 刻-01 :ARG1 (s14z / 字 :quant 4 :ARG1-of (s14tx / 题写-01 :ARG0 (s14xs / person :name (s14xn / name :op1 "徐世昌") :ARG1-of (s14ho / have-org-role-91 :ARG2 (s14gc / country :name (s14gn / name :op1 "中华民国")) :ARG3 (s14tz / 总统 :mod 大 :ord (s14o / ordinal-entity :value 2)) :aspect state)) :ARG1 (s14sy / string-entity :value "节励松筠") :aspect performance)) :place s14s :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and :op1 (s15b / but-91 :ARG1 (s15c / 不同-01 :ARG1 (s15x / 形式 :mod 建筑 :ARG1-of (s15d / 因应-01 :ARG1 (s15g / 地区 :mod 各) :aspect state)) :degree 略 :aspect state) :ARG2 (s15i / identity-91 :ARG1 s15x :ARG2 (s15p / 形式 :mod 牌楼) :mod 一般 :aspect state)) :op2 (s15q / identity-91 :ARG1 (s15ss / 少数 :part-of s15x) :ARG2 (s15m / 形式 :mod 墓碑) :aspect state))

# ::snt 16
# sentence level graph:
(s16a / and :op1 (s16i / identity-91 :ARG1 (s16z / 字 :quant 4 :mod 大 :mod 常用 :place (s16sm / 上面)) :ARG2 (s16s / string-entity :value "钦旌节孝") :aspect state) :op2 (s16o / or :op1 (s16j / 记载-01 :ARG1 (s16sj / 事迹 :mod 节妇 :mod (s16zl / 资料 :mod 相)) :place (s16xa / 下 :mod (s16q / 其 :refer-person 3rd :refer-number singular)) :mod 可能 :aspect state) :op2 (s16k / 附-01 :ARG1 (s16dl / 诗句 :mod 对联 :mod 相关) :place (s16cc / 侧 :quant 2) :aspect state)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91 :ARG1 (s17x / 兴建-01 :ARG1 (s17p / 牌坊 :mod 贞孝节烈) :aspect performance) :ARG2 (s17de / 得到-01 :ARG0 s17p :ARG1 (s17z / 准许 :mod 官方) :mod 必须 :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and :op1 (s18c / 掌控-01 :ARG0 (s18o / 官 :mod 地方) :ARG1 (s18p / 程序 :mod 建造) :aspect habitual) :op2 (s18cn / consecutive :op1 (s18r / 报告-01 :ARG0 s18o :ARG2 (s18d / 督抚 :mod 直省) :temporal (s18h / 后 :op1 (s18q / 查访-01 :ARG0 s18o :aspect performance)) :aspect performance) :op2 (s18j / 奏请-01 :ARG1 (s18f / 旌表) :ARG2 (s18k / government-organization :name (s18kn / name :op1 "礼部")) :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and :op1 (s19e / 允许-01 :ARG0 (s19g0 / 政府 :mod 北洋) :ARG1 (s19b / 建-01 :ARG0 (s19c / and :op1 (s19d / 家属) :op2 (s19f / 同乡)) :ARG1 (s19gg / and :op1 (s19h / 坊) :op2 (s19i / 碑)) :affectee (s19j / 其 :refer-person 3rd :refer-number singular) :aspect performance) :temporal (s19t / 时期 :mod s19g0) :aspect state) :op2 (s19m / 撰-01 :ARG0 (s19o / 官员 :mod 地方) :ARG1 (s19q / 碑文) :mod 亦 :mod 会 :mod 亲 :aspect performance))

# ::snt 20
# sentence level graph:
(s20w / 撰写-01 :ARG0 (s20h / individual-person :name (s20hn / name :op1 "黄绶") :ARG1-of (s20ho / have-org-role-91 :ARG2 (s20o / government-organization :name (s20on / name :op1 "四川" :op2 "高等" :op3 "检察厅")) :ARG3 (s20z / 检察长) :aspect state)) :ARG1 (s20bei / 碑文) :affectee (s20xq / individual-person :name (s20xqn / name :op1 "牛萧福贞") :mod 寡妇 :ARG1-of (s20sc / 惨死-01 :place (s20cd / city :name (s20cdn / name :op1 "成都")) :aspect performance)) :temporal (s20dt / date-entity :year 1924 :month 11) :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and :op1 (s21e / exist-91 :ARG1 (s21d / 地区 :mod 台金) :ARG2 (s21p / 牌坊 :quant (10 :mod 至少) :mod 贞孝 :mod 节烈) :aspect state) :op2 (s21l / 列为-01 :ARG1 (s21j / 节孝坊 :affectee (s21m / 母 :possessor (s21q / individual-person :name (s21qn / name :op1 "邱良功"))) :ARG1-of (s21w / 位于-01 :place (s21co / county :name (s21con / name :op1 "金门" :op2 "县")) :aspect state)) :ARG2 (s21gd / 古迹 :mod 国定) :mod 更 :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01 :ARG1 (s22p / 牌坊 :mod 其他 :mod 有名 :mod 贞孝 :mod 节孝) :ARG2 (s22a / and :op1 (s22lin / 贞孝坊 :affectee (s22x / individual-person :name (s22xn / name :op1 "林氏")) :ARG1-of (s22wz / 位于-01 :place (s22dj / city-district :name (s22djn / name :op1 "大甲区") :part-of (s22tzs / city :name (s22tzn / name :op1 "台中市"))) :aspect state)) :op2 (s22hu / 节孝坊 :affectee (s22y / individual-person :name (s22yn / name :op1 "黄氏")) :ARG1-of (s22wz2 / 位于-01 :place (s22pk / park :name (s22pkn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园") :part-of (s22tb / city :name (s22tbn / name :op1 "台北市"))) :aspect state))) :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and :op1 (s23e / exist-91 :ARG1 (s23xm / city :name (s23xmn / name :op1 "厦门市") :part-of (s23fj / province :name (s23fjn / name :op1 "福建省"))) :ARG2 (s23p1 / 牌坊 :quant 11 :unit 座 :mod 总共 :mod 贞孝 :mod 节烈) :temporal (s23xz / 现在) :mod 还 :source (s23bd / 报道-01 :ARG0 (s23xw / newspaper :name (s23xwn / name :op1 "厦门" :op2 "晚报")) :temporal (s23dt / date-entity :year 2013) :aspect performance) :aspect state) :op2 (s23f / exist-91 :ARG1 (s23hn / province :name (s23hnn / name :op1 "湖南省")) :ARG2 (s23p2 / 牌坊 :quant (1 :mod 至少) :unit 座) :aspect state))

# ::snt 24
# sentence level graph:
(s24a / 认为-01 :ARG0 (s24s / 社会 :mod 现代) :ARG1 (s24i / identity-91 :ARG1 (s24b / 束缚-01 :ARG0 (s24p / 牌坊 :mod 贞节) :ARG1 (s24f / 自由 :possessor (s24w / 女子)) :aspect state) :ARG2 (s24z / 糟粕 :possessor (s24ss / 社会 :mod 封建)) :aspect state) :mod 普遍 :aspect state)

# ::snt 25
# sentence level graph:
(s25c / 认为-01 :ARG0 (s25s / 学者 :mod 现代) :mod 亦 :ARG1 (s25a / and :op1 (s25i / identity-91 :ARG1 (s25p / 牌坊 :mod 贞节) :ARG2 (s25g / 工具 :purpose (s25y / 炫耀-01 :ARG0 (s25h / 人家 :mod 大户 :mod 富有) :ARG1 (s25d / 地位 :mod 显赫 :possessor (s25q / 其 :refer-person 3rd :refer-number singular)) :aspect state)) :mod 其实 :aspect state) :op2 (s25j / 进行-01 :ARG1 (s25k / 关怀-01 :ARG1 (s25w / 妇女 :ARG0-of (s25x / 守节-01 :aspect state)) :mod 真正 :polarity - :aspect activity) :polarity - :aspect activity)) :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i) (s1i :overlap s1i2)
               (document-creation-time :overlap s2i) (s2i :before s2d)
               (document-creation-time :overlap s3i) (s3i :overlap s3b) (document-creation-time :before s3f) (s3f :overlap s3sx) (s3f :overlap s3sxx) (document-creation-time :before s3sd) (s3sd :overlap s3f)
               (document-creation-time :overlap s4q) (s4q :overlap s4d2) (s4q :overlap s4bp)
               (document-creation-time :before s5t) (s5t :before s5e) (s5e :overlap s5i) (s5t :overlap s5j) (s5t :overlap s5g) (document-creation-time :before s5ms) (s5ms :overlap s5nj) (s5nj :overlap s5g) (document-creation-time :before s5qd)
               (document-creation-time :before s6t) (s6t :overlap s6b)
               (document-creation-time :before s7q) (s7q :overlap s7b) (s7b :overlap s7x) (s7b :overlap s7z) (s7b :overlap s7i)
               (document-creation-time :before s8e) (s8e :before s8f) (s8f :overlap s8yx) (s8f :overlap s8zh) (s8f :overlap s8jz) (s8f :overlap s8sj) (s8f :overlap s8sxx)
               (document-creation-time :before s9p) (s9p :before s9j)
               (document-creation-time :before s10r) (s10r :overlap s10c) (s10c :before s10yd) (s10yd :overlap s10jf) (s10r :overlap s10bj) (document-creation-time :before s10k) (s10k :overlap s10r)
               (document-creation-time :before s11p) (s11p :before s11e)
               (document-creation-time :before s12v) (document-creation-time :before s12d2) (s12v :overlap s12d2) (s12v :overlap s12f) (s12v :overlap s12e) (s12v :overlap s12k)
               (document-creation-time :overlap s13l) (document-creation-time :before s13j) (s13j :overlap s13y) (document-creation-time :before s13y) (s13j :overlap s13sj)
               (document-creation-time :before s14f) (s14f :overlap s14k) (s14f :overlap s14tx) (document-creation-time :overlap s14ho)
               (document-creation-time :overlap s15c) (s15c :overlap s15d) (s15c :overlap s15i) (s15c :overlap s15q)
               (document-creation-time :overlap s16i) (s16i :overlap s16j) (s16i :overlap s16k)
               (document-creation-time :overlap s17x) (s17x :before s17de)
               (document-creation-time :overlap s18c) (s18c :overlap s18r) (s18c :overlap s18q) (s18r :before s18q) (s18j :before s18r)
               (document-creation-time :before s19e) (s19e :overlap s19t) (document-creation-time :before s19t) (s19e :overlap s19b) (s19e :overlap s19m)
               (document-creation-time :before s20dt) (s20dt :overlap s20w) (s20w :overlap s20sc) (document-creation-time :overlap s20ho)
               (document-creation-time :overlap s21e) (s21e :overlap s21l) (s21e :overlap s21w)
               (document-creation-time :overlap s22b) (s22b :overlap s22wz) (s22b :overlap s22wz2)
               (document-creation-time :before s23dt) (s23dt :overlap s23bd) (s23bd :before s23e) (document-creation-time :overlap s23e) (s23e :overlap s23f)
               (document-creation-time :overlap s24a) (s24a :overlap s24b) (s24a :overlap s24i)
               (document-creation-time :overlap s25c) (s25c :overlap s25i) (s25c :overlap s25y) (s25c :overlap s25j) (s25c :overlap s25k))
    :modal ((root :modal author)
            (author :full-affirmative s1i) (author :full-affirmative s1i2)
            (author :full-affirmative s2i) (author :full-affirmative s2d)
            (author :full-affirmative s3i) (author :full-affirmative s3b) (author :full-affirmative s3f) (author :full-affirmative s3sx) (author :full-affirmative s3sxx)
            (author :full-affirmative s4q) (author :full-affirmative s4d2) (author :full-affirmative s4bp)
            (author :full-affirmative s5e) (author :full-affirmative s5i) (author :full-affirmative s5t) (author :full-affirmative s5j) (author :full-affirmative s5g)
            (author :full-affirmative s6b)
            (author :full-affirmative s7i) (author :full-affirmative s7b) (author :full-affirmative s7x) (author :full-affirmative s7z)
            (author :full-affirmative s8e) (author :full-affirmative s8f) (author :full-affirmative s8yx) (author :full-affirmative s8zh) (author :full-affirmative s8jz) (author :full-affirmative s8sj) (author :full-affirmative s8sxx)
            (author :full-affirmative s9p) (author :full-affirmative s9j)
            (author :full-affirmative s10r) (author :full-affirmative s10c) (author :full-affirmative s10jf) (author :full-affirmative s10yd) (author :full-affirmative s10k) (author :full-affirmative s10yq)
            (author :full-affirmative s11p) (author :full-affirmative s11e)
            (author :full-affirmative s12v) (author :full-affirmative s12f) (author :full-affirmative s12e) (author :neutral-affirmative s12k)
            (author :full-affirmative s13l) (author :full-affirmative s13j) (author :full-affirmative s13sj)
            (author :full-affirmative s14f) (author :full-affirmative s14k) (author :full-affirmative s14tx) (author :full-affirmative s14ho)
            (author :full-affirmative s15c) (author :full-affirmative s15d) (author :full-affirmative s15i) (author :full-affirmative s15q)
            (author :full-affirmative s16i) (author :neutral-affirmative s16j) (author :full-affirmative s16k)
            (author :full-affirmative s17x) (author :full-affirmative s17de)
            (author :full-affirmative s18c) (author :full-affirmative s18r) (author :full-affirmative s18q) (author :full-affirmative s18j)
            (author :full-affirmative s19e) (author :full-affirmative s19b) (author :full-affirmative s19m)
            (author :full-affirmative s20w) (author :full-affirmative s20sc) (author :full-affirmative s20ho)
            (author :full-affirmative s21e) (author :full-affirmative s21l) (author :full-affirmative s21w)
            (author :full-affirmative s22b) (author :full-affirmative s22wz) (author :full-affirmative s22wz2)
            (author :full-affirmative s23e) (author :full-affirmative s23f) (author :full-affirmative s23bd)
            (author :full-affirmative s24a) (author :full-affirmative s24b) (author :full-affirmative s24i)
            (author :full-affirmative s25c) (author :full-affirmative s25i) (author :full-affirmative s25y) (author :full-negative s25j) (author :full-negative s25k) (author :full-affirmative s25x))
    :coref ((s1p :same-entity s2p) (s2p :same-entity s3p) (s3p :same-entity s4z) (s4z :same-entity s5p) (s5p :same-entity s6p) (s6p :same-entity s7p) (s7p :same-entity s8p) (s8p :same-entity s12b) (s12b :same-entity s13b) (s13b :same-entity s14p) (s14p :same-entity s17p) (s17p :same-entity s24p) (s24p :same-entity s25p) (s25h :same-entity s25q)
            (s2z :same-entity s5z) (s2sh :same-entity s3sh) (s3sh :same-entity s24ss) (s1c :same-entity s2co) (s2co :same-entity s3c) (s3c :same-entity s6c) (s6c :same-entity s8c) (s8c :same-entity s12c) (s9c :same-entity s14gc) (s9g :same-entity s19g0) (s12p :same-entity s23hn) (s18o :same-entity s19o) (s3nv :same-entity s10nv)
            (s6b :same-event s7x) (s7x :same-event s17x) (s21j :subset-of s21p))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 贞孝; 节烈; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 文化; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :temporal 古代; 古代 :mod country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 贞孝; 节烈; identity-91 :cause 制度; 旌表; 旌表 :mod 贞节; 贞节; 封建; 社会 :place country
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect performance; 衍生-01 :cause 制度; 制度 :mod 贞节; country :part 社会; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :era 时代; 封建; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节; and :op2 守孝 ... (2 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect performance; 行为 :mod 守孝-00; 守孝-00; 守孝-00 :ARG0 女性; 守孝-00 :aspect performance; identity-91 :aspect state; have-reason-91 :ARG2 看重-01 ... (4 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 贞孝节烈; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; 贞节; and :op2 贞寿; 贞寿; and :op3 贞烈; 贞烈; and :op4 节孝 ... (19 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :aspect performance; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊; 牌坊 :mod 贞烈 ... (15 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节; 贞节 :mod 旌表; 旌表; 存在-01 :temporal 秦代; 已经; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈 ... (11 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于-01; 早于-01; 早于-01 :ARG0 制度; 早于-01 :ARG1 秦代; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod 最早; 牌坊 :mod 贞孝; 牌坊 :mod 节烈 ... (6 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :temporal 明清; 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 各地 :part country; 兴建-01 :manner 大肆; 大肆
  you have, the gold does not: 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 兴建-01 :temporal 二代; 二代; 二代 :mod 明清; country :part 各地; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 ... (7 more)
  you have, the gold does not: 拨发-01 :ARG0 政府; 政府; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种; 方法 :quant 3; 方法 :unit 种; 表扬-01 :ARG1 贞节; identity-91 :aspect state
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 设立-01 :ARG0 当局; 当局; 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01 :ARG0 数目 ... (16 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 设立-01 :place 地方; 地方; 地方 :mod 各; country :part 地方; 设立-01 :temporal 清代; have-reason-91 :ARG2 达到-01; 彰显-01 :ARG1 效果; 彰显-01 :ARG1 守节-01; 守节-01; 守节-01 :aspect performance; 达到-01 :cause 有限-01; 有限-01 :ARG1 数目 ... (5 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 贞节; 仍; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :aspect performance; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :ARG1 旌表-01; 旌表-01; 旌表-01 :mod 贞节; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 遭到-01 :cause and; 女性; 引发-01 :ARG1 解放-01; 新文化; and :op2 倡议-01; 倡议-01 ... (9 more)
  you have, the gold does not: 要求-01 :ARG1 习惯; 要求-01; 要求-01 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 要求-01 :aspect state; 冲击-01 :ARG0 and; and :op2 倡议; 倡议; 倡议 :mod 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 倡议; 遭到-01 :mod 但; 遭到-01 :temporal 不久 ... (1 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 贞节; 废除-01 :temporal 执政-01; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 国民政府; 废除-01 :ARG1 旌表-01; 旌表-01; 旌表-01 :mod 贞节; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 发现-01 :ARG1 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (15 more)
  you have, the gold does not: 发现-01 :ARG0 文物局; 文物局; county :part 文物局; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country; country :name name ... (24 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 座; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county :name name ... (10 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 牌坊 :quant 1; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; county :part human-settlement ... (12 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; 任; have-rel-role-91 :quant 第二 ... (9 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 上; 上 :op1 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; 题写-01 :ARG1 字; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统 ... (9 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 地区 :quant 各; 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG1 形式; 因应-01 :ARG0 形式; 地区 :mod 各; 不同-01 :mod 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 建筑; identity-91 :mod 一般; and :op2 identity-91 ... (3 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 大; 字 :quant 四; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (20 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 节妇; 事迹 :mod 资料; 事迹 :mod 相; 记载-01 :place 下; 下 ... (9 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 地方; 建造; 掌控-01 :consecutive consecutive; consecutive; consecutive :ARG1 报告-01; 直省; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 奏请-00 ... (5 more)
  you have, the gold does not: and; and :op1 掌控-01; and :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; and :op3 奏请-01; 奏请-01; 奏请-01 :ARG0 官; 奏请-01 :ARG1 旌表-01; 旌表-01; 旌表-01 :aspect performance; 奏请-01 :ARG2 government-organization; 奏请-01 :temporal 然后; 然后 ... (3 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (25 more)
  you have, the gold does not: and :op1 允许-01; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :affectee 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 建-01 :aspect performance; and :op2 立-01; 立-01 :ARG1 碑; 碑 ... (14 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 寡妇; individual-person :place city ... (7 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; 惨死-01 :ARG0 individual-person; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :year 1924; date-entity :month 11
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 节烈; 贞孝; 座; 牌坊 :quant 10; and :ARG2 列为-01; 牌坊 :name name ... (4 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant None; None; None :mod 至少; and :op2 列为-01; 牌坊 :mod 节孝; 牌坊 :possessor individual-person; individual-person; individual-person :name name; individual-person :mod 母; name :op2 "县"; 列为-01 :mod 更
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 其他; 有名; 节烈; 贞孝; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; 贞孝坊 :place district; district; district :name name ... (8 more)
  you have, the gold does not: and :op1 牌坊; 牌坊; 牌坊 :mod 贞孝; 牌坊 :possessor individual-person; 牌坊 :place city-district; city-district; city-district :name name; city :part city-district; and :op2 牌坊; 牌坊; 牌坊 :mod 节孝; 牌坊 :possessor individual-person; 牌坊 :place 内; 内 :op1 park ... (5 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 贞孝; 节烈; 牌坊 :quant 11; 座; 牌坊 :mod 总共 ... (19 more)
  you have, the gold does not: and; and :op1 根据-01; 根据-01; 根据-01 :ARG1 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013; 报道-01 :aspect performance; 根据-01 :aspect state; and :op2 exist-91; exist-91; exist-91 :ARG1 city ... (16 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 贞节; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建; 封建 ... (1 more)
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; 社会 :part 糟粕; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 大户; 人家 :mod 富有; 富有; 显赫; 其实; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节 ... (8 more)
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 工具 :purpose 炫耀-01; 富有-01 :ARG1 人家; 富有-01; 富有-01 :aspect state; 地位 :possessor 其; 其; 其 :refer-person 3rd; 其 :refer-number singular ... (8 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)) ... (105 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (identity-91(s2) :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (identity-91(s3) :overlap 守节-01(s3)); (identity-91(s3) :overlap 守孝-00(s3)); (identity-91(s3) :overlap 看重-01(s3)); (identity-91(s3) :overlap 时代(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (document-creation-time :overlap 区分-02(s4)); (区分-02(s4) :overlap 不同-01(s4)); (区分-02(s4) :overlap 表扬-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 追溯-02(s5)); (追溯-02(s5) :before 存在-01(s5)); (存在-01(s5) :overlap 早于-01(s5)); (早于-01(s5) :overlap 秦代(s5)); (追溯-02(s5) :overlap 得到-01(s5)) ... (135 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 贞孝; 节烈; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 文化; 产物 :era 古代; 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :mod 古代; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 贞孝; 节烈; identity-91 :cause 制度; 旌表; 旌表 :mod 贞节; 贞节; 封建
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG1 牌坊; 衍生-01 :cause 制度; 制度 :mod 贞节; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 孝义; 妇女 :possessor and; 看重-01 :era 时代; 封建; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节 ... (4 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 行为 :ARG0 女性; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 守节-01 :aspect state; 行为 :mod 守孝-01; 守孝-01; 守孝-01 :ARG0 女性; 守孝-01 :aspect state; 表扬-01 :aspect habitual ... (5 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01 :ARG0 牌坊; 贞孝节烈; 牌坊 :mod and; 贞节; 贞寿; 贞烈; 节孝; 节烈; 亦; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹 ... (10 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-01; 区分-01 :ARG2 牌坊; 牌坊 :example and; 区分-01 :mod 会; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG1 事迹; 事迹 :possessor 人士; 人士 :mod 每个; 不同-01 :aspect state
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节; 贞节 :mod 旌表; 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 已经; 已经; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载 ... (14 more)
  you have, the gold does not: and; and :op1 but-91; but-91 :ARG1 早于-01; 早于-01; 早于-01 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 早于-01 :ARG2 秦代; 早于-01 :mod 就; 早于-01 :mod 已经; 早于-01 :aspect state; but-91 :ARG2 追溯-02; 追溯-02 :ARG1 记载-01; 记载-01 ... (13 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 贞孝节烈; 兴建-01 :temporal 明清; 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆; 大肆; 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :temporal 代; 代 :quant 2; 代 :mod 明清; 兴建-01 :place 地; 地; 地 :mod 各; country :part 地; 兴建-01 :mod 大肆; 兴建-01 :aspect activity
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (7 more)
  you have, the gold does not: 拨发-01 :ARG0 政府; 政府; 政府 :mod 当局; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种; 方法 :quant 3; 方法 :mod 旌表; 表扬-01 :ARG1 贞节 ... (2 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 清代; 设立-01 :ARG1 节孝祠; 节孝祠; 设立-01 :place country; country :quant 各; 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01 :ARG0 数目 ... (16 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 设立-01 :ARG1 祠; 祠; 祠 :mod 节孝; 设立-01 :place 地; 地 :mod 各; country :part 地; have-reason-91 :ARG2 达不到-01; 达不到-01; 达不到-01 :ARG1 效果; 效果 :mod 彰显-01; and :op1 守节-01 ... (13 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 贞节; 仍; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 习惯; 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 遭到-01 :cause and; 女性; 新文化; and :op2 倡议-01; 倡议-01 ... (9 more)
  you have, the gold does not: 冲击-01 :ARG0 and; and :op2 倡议; 倡议; 倡议 :mod 平等; 倡议 :mod 男女; 引发-01 :ARG1 倡议; 要求-01 :ARG1 习惯; 要求-01; 要求-01 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 要求-01 :aspect state; 遭到-01 :temporal 不久; 遭到-01 :mod 但; 遭到-01 :mod 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 贞节; 废除-01 :temporal 执政-01; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 国民政府; 废除-01 :temporal 后; 后 :op1 执政-01
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (14 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 文物局; 文物局; 文物局 :place county; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country ... (19 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG0 牌坊; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 位于-01 :ARG1 村; 村 :name 柳树; 柳树; 镇 :name 台源; 台源; county :part 镇; county; county :name name ... (10 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 牌坊; 牌坊 :mod 这; 位于-01 :place 村; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊; individual-person :mod 守节-01; 守节-01; 守节-01 :ARG0 individual-person ... (4 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (11 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :place 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; 题写-01 :ARG1 字; 题写-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 ... (10 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 建筑; 同-01 :reason 因应-01; 地区 :quant 各; 各; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast ... (9 more)
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG1 形式; 因应-01 :ARG1 形式; 地区 :mod 各; 不同-01 :degree 略; 不同-01 :aspect state; but-91 :ARG2 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and :op2 identity-91 ... (1 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 大; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument ... (24 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 字 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 节妇; 事迹 :mod 资料; 资料 :mod 相; 记载-01 :place 下 ... (13 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 得到-01 :ARG1 准许; 准许; 准许 :mod 官方
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 地方; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; 直省; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization ... (7 more)
  you have, the gold does not: and; and :op1 掌控-01; 掌控-01 :aspect habitual; and :op2 consecutive; consecutive :op1 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op2 奏请-01; 奏请-01; 奏请-01 :ARG1 旌表; 奏请-01 :ARG2 government-organization; 奏请-01 :aspect performance
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and :op1 人; 人; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; 褒扬-01 :aspect performance ... (33 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 允许-01 :ARG1 建-01; 建-01; 建-01 :ARG0 and; and :op1 家属; and :op2 同乡; 建-01 :ARG1 and; and :op1 坊; 坊; and :op2 碑; 碑; 建-01 :affectee 其; 其 ... (14 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 寡妇; individual-person :place city ... (7 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; have-org-role-91 :aspect state; 惨死-01 :ARG1 individual-person; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :year 1924; date-entity :month 11
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; 台金; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 节烈; 贞孝; 牌坊 :unit 座; 座; 牌坊 :quant 10; and :ARG2 列为-01 ... (8 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant None; None; None :mod 至少; and :op2 列为-01; 列为-01 :ARG1 节孝坊; 节孝坊; 节孝坊 :affectee 母; 母; 母 :possessor individual-person; individual-person; individual-person :name name ... (4 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 包括-01 :ARG0 牌坊; 其他; 有名; 牌坊 :mod 节烈; 节烈; 贞孝; 包括-01 :ARG1 and; 贞孝坊 :mod individual-person; 贞孝坊 :place district; district ... (7 more)
  you have, the gold does not: 包括-01 :ARG1 牌坊; 牌坊 :mod 节孝; 包括-01 :ARG2 and; 贞孝坊 :affectee individual-person; 位于-01 :ARG1 贞孝坊; 位于-01; 位于-01 :place city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; 节孝坊 :affectee individual-person; 位于-01 :ARG1 节孝坊; 位于-01 ... (6 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 贞孝; 节烈; 座; 总共; 有-03 :temporal 现在 ... (17 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :source 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013 ... (10 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 贞节; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建; 封建 ... (1 more)
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 大户; 富有; 显赫; 炫耀-01 :aspect performance; 其实; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节 ... (7 more)
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 炫耀-01 :aspect state; identity-91 :aspect state; and :op2 进行-01 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (document-creation-time :before 兴建-01(s6)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)) ... (110 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (identity-91(s2) :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 表扬-01(s3)); (看重-01(s3) :overlap 守节-01(s3)); (看重-01(s3) :overlap 守孝-01(s3)); (document-creation-time :before 时代(s3)); (时代(s3) :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-01(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (社会(s2) :same-entity 社会(s3)); (country(s2) :same-entity country(s3)); (区分-01(s4) :overlap 不同-01(s4)); (区分-01(s4) :overlap 表扬-01(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 追溯-02(s5)); (追溯-02(s5) :before 早于-01(s5)); (早于-01(s5) :overlap 存在-01(s5)); (追溯-02(s5) :overlap 记载-01(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (document-creation-time :before 明代(s5)) ... (130 more)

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
