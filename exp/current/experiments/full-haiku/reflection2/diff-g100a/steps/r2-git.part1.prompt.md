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
- Approximate and vague numbers stay as Chinese words in `:quant`: 数千, 数万, 几, 许多, 大量, 大部分, 一些, 所有.
- Pronouns stay as concepts of the word itself with person and number: `(t / 他 :refer-person 3rd :refer-number singular)`, and the same for 其, 我, 我们. Do not replace them with a re-entrancy to the named person; link them by coreference instead. Write 该国 and 此 with `:refer-number singular`.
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
- Office holders: `person :ARG1-of (have-org-role-91 :ARG2 organization :ARG3 title)`. Examples: 政务司司长陈国基, 国家行政委员会主席敏昂莱. The gold uses the label have-org-role-91 with ARG1 holder, ARG2 organization, ARG3 title, and the role node hangs off the person. Never use `:mod` for it, and never give it an ARG0.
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
  - Look the compound up first. If it is absent, split it into PropBank parts where natural: 启播 → `启-01 :ARG1 (播-01)`, 批予 → `批-01 :ARG1 (予-01 …)`.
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
  - A dated event gets `(date :contained e)`, plus `(document-creation-time :before date)`.
  - Only generic or timeless statements (五百年一遇) use `(present-reference :overlap e)`.
- Document-level modal:
  - Give every event `(author :full-affirmative e)`. This includes events in quotes and in 表示, 说, 指, 计划, 申请 or 认为 clauses: the gold uses `author` as the conceiver there, not the speaker.
  - Negated events get `:full-negative`.
  - Events hedged with 可/可能/似乎 get `neutral-affirmative`.
  - 难以 Y gives Y `partial-negative`.
  - Name every event node in the list, including events inside nominal modifiers.
- Coref:
  - Chain each repeated entity, earlier mention first: 该台 → the earlier 城市电视; 他/其 → the named person.
  - Mark a repeated event noun with `:same-event`.
  - Use `:subset-of` (member first) for one item of an earlier group.
  - Never put a `name` node in a coref triple; link the entity nodes.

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
(s1x / and
    :op1 (s1i / identity-91
        :ARG1 (s1t / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1tv / 电视台
            :quant 1
            :unit 间
            :mod 收费
            :place (s1ca / country
                :name (s1cn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1t
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :temporal (s1sd / 时段 :quant 大部分)
        :aspect habitual)
    :op3 (s1se / 设-01
        :ARG0 s1t
        :ARG1 (s1ps / 时段
            :mod (s1pg / 节目
                :medium (s1ko / and
                    :op1 (s1kr / language :name (s1kn / name :op1 "韩语"))
                    :op2 (s1vi / language :name (s1vn / name :op1 "越南语")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2x / and
    :op1 (s2i / identity-91
        :ARG1 (s2s / 股东
            :mod 最大
            :possessor (s2t / 台 :refer-number singular))
        :ARG2 (s2c / company
            :name (s2cn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :part-of (s2g / company
                :name (s2gn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2e / 设-01
        :ARG1 (s2h / 总部 :possessor s2t)
        :ARG3 (s2lz / city
            :name (s2lzn / name :op1 "列治文")
            :part-of (s2rg / local-region
                :name (s2rgn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2bc / province :name (s2bcn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2sy / 设-01
        :ARG0 s2t
        :ARG1 (s2fb / 分部)
        :ARG3 (s2ls / city
            :name (s2lsn / name :op1 "列治文山")
            :part-of (s2dt / local-region
                :name (s2dtn / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2on / province :name (s2onn / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3x / and
    :op1 (s3hv / have-91
        :ARG1 (s3t / 台 :refer-number singular)
        :ARG2 (s3ch / 频道 :quant 2 :unit 条)
        :temporal (s3xs / 现时)
        :aspect state)
    :op2 (s3id / identity-91
        :ARG1 (s3m / broadcast-program
            :mod 主
            :name (s3mn / name :op1 "1台")
            :ARG1-of (s3p / 播放-01 :manner 标清 :aspect habitual))
        :ARG2 (s3h / broadcast-program
            :name (s3hn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
            :ARG1-of (s3p2 / 播放-01 :manner 高清 :aspect habitual))
        :mod 分别
        :aspect state)
    :op3 (s3rc / 接收-01
        :ARG1 s3m
        :place 全国
        :instrument (s3ins / and
            :op1 (s3e1 / 电视 :mod 有线)
            :op2 (s3e2 / 电视 :mod 宽带)
            :op3 (s3e3 / 电视 :mod 卫星))
        :aspect habitual)
    :op4 (s3qb / 启-01
        :ARG1 (s3bb / 播-01 :ARG0 s3h :aspect performance)
        :aspect performance)
    :op5 (s3bo / 播放-01
        :ARG0 s3h
        :place (s3sys / 系统
            :mod (s3dsl / 电视 :mod 宽带)
            :possessor (s3bell / company
                :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3cq / 初期 :op1 s3qb)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4x / and
    :op1 (s4dif / 不同-01
        :ARG1 (s4ch / 频道
            :quant 2
            :unit 条
            :possessor (s4cy / company
                :name (s4cyn / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4m / 频道
            :mod 主
            :possessor (s4xs / company
                :name (s4xsn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :aspect state)
    :op2 (s4bo / 播放-01
        :ARG0 s4ch
        :place 全国
        :mod 各自
        :instrument (s4sig / 讯号 :mod 同一)
        :aspect activity)
    :op3 (s4sh / 设-01
        :polarity -
        :ARG0 s4cy
        :ARG1 (s4ban / and
            :op1 (s4b1 / 版 :mod (s4ce / country-region :name (s4cen / name :op1 "加东")))
            :op2 (s4b2 / 版 :mod (s4cw / country-region :name (s4cwn / name :op1 "加西"))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5j / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5t / company
            :name (s5tn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5c / city :name (s5cn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / and
    :op1 (s6cb / 创办-01
        :ARG0 (s6p / individual-person :name (s6pn / name :op1 "刘天均"))
        :ARG1 (s6t / 台 :refer-number singular)
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6l / 牌照
            :mod 地区性 :mod 收费 :mod 电视
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6c / government-organization
                    :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "CRTC"))
                :ARG2 s6t
                :aspect performance))
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6bb / 播-01 :ARG0 s6t :aspect performance)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / and
    :op1 (s7l / 限于-02
        :ARG0 (s7r / 范围
            :mod (s7bb / 广播-01
                :ARG0 (s7w / company
                    :name (s7wn / name :op1 "世界" :op2 "电视"))
                :aspect habitual))
        :ARG1 (s7bc / province :name (s7bcn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7sv / 服务-01
        :ARG0 s7w
        :ARG1 (s7sg / 社群 :mod 族裔 :mod 少数 :place (s7sn / 省内))
        :medium (s7lang / and
            :op1 (s7l1 / language :name (s7l1n / name :op1 "粤语"))
            :op2 (s7l2 / language :name (s7l2n / name :op1 "国语"))
            :op3 (s7l3 / language :name (s7l3n / name :op1 "旁遮普语")))
        :aspect habitual)
    :op3 (s7sh / 设-01
        :ARG1 (s7hq / 总部 :possessor s7w)
        :ARG3 (s7rd / road
            :name (s7rdn / name :op1 "甘比街")
            :part-of (s7ct / city :name (s7ctn / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8x / and
    :op1 (s8y / 允许-01
        :polarity -
        :ARG1 (s8t / 台 :refer-number singular)
        :ARG2 (s8bo / 播放-01
            :ARG0 s8t
            :ARG1 (s8ad / 广告)
            :temporal (s8dn / 当年)
            :aspect performance)
        :aspect state)
    :op2 (s8qu / 取消-01
        :ARG1 (s8lim / 限制-01 :mod 此 :aspect state)
        :temporal (s8dd / date-entity :year 1992)
        :aspect performance)
    :op3 (s8ls / have-source-91
        :ARG1 (s8in / 收入)
        :ARG2 (s8f / 收费 :mod (s8h / 户 :mod 定义))
        :aspect state))

# ::snt 9
# sentence level graph:
(s9x / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照 :mod 全国性 :mod 中文 :mod 收费 :mod 电视)
        :ARG2 (s9crtc / government-organization :name (s9cn / name :op1 "CRTC"))
        :temporal (s9y1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9b / 批-01
        :ARG0 (s9g / 政府)
        :ARG1 (s9yj / 予-01
            :ARG1 s9l
            :ARG2 (s9co / company
                :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cb / 创办-01
                    :ARG0 (s9j / individual-person
                        :name (s9jn / name :op1 "章建国")
                        :mod (s9f / 父
                            :possessor (s9zxh / individual-person
                                :name (s9zn / name :op1 "章小蕙"))))
                    :place (s9cty / city :name (s9ctn / name :op1 "多伦多"))
                    :aspect performance)))
        :temporal (s9y2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10x / and
    :op1 (s10a / 处于-00
        :theme (s10b / 业
            :mod 广播
            :place (s10cn / country :name (s10cnn / name :op1 "加拿大")))
        :other-role (s10st / 阶段 :mod 起步)
        :aspect state)
    :op2 (s10rt / 认为-01
        :ARG0 (s10g / 政府)
        :ARG1 (s10sup / 支持-01
            :ARG0 (s10rg / local-region
                :name (s10rgn / name :op1 "温哥华" :op2 "地区"))
            :ARG1 (s10tv / 电视台
                :quant 2 :unit 间 :mod 中文
                :ARG1-of (s10cm / 竞争-01 :mod 相互 :aspect state))
            :aspect state)
        :aspect state)
    :op3 (s10j / 加入-02
        :ARG0 s10g
        :ARG1 (s10cl / 条款)
        :ARG2 (s10lic / 牌照
            :possessor (s10co / company
                :name (s10con / name :op1 "中文" :op2 "电视")))
        :aspect performance)
    :op4 (s10x2 / 限制-01
        :ARG0 s10cl
        :ARG1 (s10t / 台 :refer-number singular)
        :ARG2 (s10lnd / 落地-01
            :polarity -
            :ARG0 s10t
            :place (s10bc / province :name (s10bcn / name :op1 "卑诗省"))
            :temporal (s10nei / 内 :op1 (s10tq / temporal-quantity :quant 2 :unit 年))
            :aspect state)
        :aspect state)
    :op5 (s10m / 维持-01
        :ARG0 (s10wt / company :name (s10wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s10dw / 地位
            :possessor s10wt
            :mod (s10dt / 电视台
                :mod 中文 :mod 唯一
                :place (s10sn / 省内)))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11x / and
    :op1 (s11sh / 宣布-01
        :ARG0 (s11g / company
            :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团")
            :part-of (s11f / individual-person
                :name (s11fn / name :op1 "冯永发")
                :mod 华裔
                :place (s11vc / city :name (s11vcn / name :op1 "温哥华"))))
        :companion (s11tv / company
            :name (s11tvn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司"))
        :ARG1 (s11sg / 收购-01
            :ARG0 s11g
            :ARG1 (s11zc / 资产
                :possessor (s11zg / company
                    :name (s11zgn / name :op1 "中文" :op2 "电视")))
            :other-role (s11mq / monetary-quantity :quant 9250000 :unit 加元)
            :aspect performance)
        :temporal (s11y / date-entity :year 1992)
        :aspect performance)
    :op2 (s11sg2 / 收购-01
        :ARG0 s11g
        :ARG1 (s11gt / company
            :name (s11gtn / name :op1 "国泰" :op2 "电视"))
        :other-role (s11mq2 / monetary-quantity :quant 3800000 :unit 元)
        :mod 同时
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12pa / 批-01
        :ARG0 (s12crtc / government-organization :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12jy / 交易 :quant 2 :unit 项)
        :temporal (s12d / and
            :op1 (date-entity :year 1993 :month 10)
            :op2 (date-entity :year 1993 :month 12))
        :mod 分别
        :aspect performance)
    :op2 (s12jg / 进行-01
        :ARG0 (s12t / 台 :quant 2 :unit 台)
        :ARG1 (s12ao / and
            :op1 (s12gz1 / 改组-01
                :ARG1 (s12l1 / 牌照
                    :mod 地区性 :mod 电视
                    :ARG0-of (s12y1 / 属-02
                        :ARG1 (s12gt / company :name (s12gtn / name :op1 "国泰" :op2 "电视"))
                        :mod 原
                        :aspect state))
                :goal (s12ct / company
                    :name (s12ctn / name :op1 "城市" :op2 "电视"))
                :aspect performance)
            :op2 (s12gz2 / 改组-01
                :ARG1 (s12l2 / 牌照
                    :mod 全国性 :mod 电视
                    :ARG0-of (s12y2 / 属-02
                        :ARG1 (s12zw / company :name (s12zwn / name :op1 "中文" :op2 "电视"))
                        :mod 原
                        :aspect state))
                :goal (s12nt / company :name (s12ntn / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect performance))
        :temporal (s12sh / 随后)
        :mod 亦
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / but-91
    :ARG1 (s13a / and
        :op1 (s13lim / 限于-02
            :ARG0 (s13c / company :name (s13cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13pr / province :name (s13prn / name :op1 "卑诗省"))
            :ARG2 (s13gb / 广播-01 :ARG0 s13c :aspect activity)
            :temporal (s13h / 后
                :op1 (s13g / 改组-01 :ARG1 s13c :aspect performance))
            :mod 继续
            :aspect state)
        :op2 (s13fw / 服务-01
            :ARG0 s13c
            :medium (s13ln / and
                :op1 (s13l1 / language :name (s13l1n / name :op1 "粤语"))
                :op2 (s13l2 / language :name (s13l2n / name :op1 "普通话")))
            :mod 主要
            :aspect habitual)
        :op3 (s13kz / 开始-01
            :ARG0 s13c
            :ARG1 (s13bo / 播放-01
                :ARG0 s13c
                :ARG1 (s13pg / 节目
                    :possessor (s13as / company
                        :name (s13asn / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s13zz / 制作-01
        :ARG0 s13c
        :ARG1 (s13pg2 / 节目 :quant 一些 :mod 本地)
        :mod 也
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14g / company
        :name (s14gn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14g
        :ARG1 (s14t / company
            :name (s14tn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14lz / company
            :name (s14lzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :purpose (s14f / 发展-05
        :theme (s14xs / company
            :name (s14xsn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect activity)
    :temporal (s14y / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15x / and
    :op1 (s15p / 计划-01
        :ARG0 (s15lz / company :name (s15lzn / name :op1 "罗渣士"))
        :ARG1 (s15z / 转型-01
            :ARG1 (s15zhi / 之 :refer-person 3rd :refer-number singular)
            :source (s15yx / 电视台 :mod 有线)
            :goal (s15pd / 频道 :mod 地面 :mod 广播)
            :aspect process)
        :temporal (s15dt / 当时)
        :aspect endeavor)
    :op2 (s15j / 加入-02
        :ARG0 s15lz
        :ARG1 (s15ym / 节目
            :mod 电视
            :medium (s15yy / 语言 :quant 11 :unit 种))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16x / and
    :op1 (s16g / 改变-01
        :ARG0 (s16xs / company
            :name (s16xsn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16cz / 初衷)
        :temporal (s16hl / 后来)
        :aspect performance)
    :op2 (s16r / have-reason-91
        :ARG1 (s16k / 告吹-01
            :ARG0 (s16pl / 计划-01
                :ARG0 (s16lz / company :name (s16lzn / name :op1 "罗渣士"))
                :aspect endeavor)
            :aspect performance)
        :ARG2 (s16b / 表示-01
            :ARG0 s16xs
            :ARG1 (s16f / 放弃-01
                :polarity -
                :ARG0 s16xs
                :ARG1 (s16pai / 牌照
                    :possessor (s16ct / company
                        :name (s16ctn / name :op1 "城市" :op2 "电视")))
                :aspect state)
            :place (s16hr / 听证会
                :mod (s16cr / government-organization
                    :name (s16crn / name :op1 "CRTC")))
            :aspect performance)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17x / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17j / 进行-01
            :ARG0 (s17cy / company
                :name (s17cyn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s17g / 改革-01 :ARG0 s17cy :aspect performance)
            :mod 再度
            :aspect performance)
        :op2 (s17t / 转型-01
            :ARG1 s17cy
            :goal (s17pf / 频道 :mod 全 :mod 普通话 :quant 1 :unit 个)
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17z / 转移-01
            :ARG1 (s17aud / 对象)
            :source (s17hk / 移民
                :mod 香港
                :ARG1-of (s17jj / 讲-01
                    :ARG1 (s17yy / language :name (s17yyn / name :op1 "粤语"))))
            :goal (s17cn / 移民
                :mod 中国
                :ARG1-of (s17jj2 / 讲-01
                    :ARG1 (s17pt / language :name (s17ptn / name :op1 "普通话"))))
            :aspect performance)
        :op4 (s17gg / 改变-01
            :ARG1 s17cy
            :ARG2 (s17bo / 播放-01
                :ARG0 s17cy
                :ARG1 (s17pg / 节目
                    :ARG1-of (s17zz / 制作-01
                        :ARG0 (s17tw / and
                            :op1 (s17cn2 / country-region
                                :name (s17cnn / name :op1 "中国" :op2 "大陆"))
                            :op2 (s17tw2 / 电视台
                                :place (s17twc / country-region
                                    :name (s17twn / name :op1 "台湾"))))
                        :aspect performance))
                :aspect activity)
            :aspect performance))
    :ARG2 (s17imm / 增加-01
        :ARG1 (s17mg / 移民
            :ARG1-of (s17ca / 操-01
                :ARG1 (s17pth / language :name (s17pthn / name :op1 "普通话"))))
        :source (s17src / and
            :op1 (s17zh / country :name (s17zhn / name :op1 "中国"))
            :op2 (s17tws / country-region :name (s17twsn / name :op1 "台湾")))
        :manner 逐渐
        :aspect process))

# ::snt 18
# sentence level graph:
(s18x / and
    :op1 (s18t / 顶替-01
        :ARG1 (s18nt / company
            :name (s18ntn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod 电视
            :possessor (s18mg / 移民
                :mod 香港
                :ARG1-of (s18jj / 讲-01
                    :ARG1 (s18gy / language :name (s18gyn / name :op1 "粤语")))))
        :aspect performance)
    :op2 (s18d / 掉-01
        :ARG1 (s18pg / 节目
            :quant 小部分
            :possessor (s18ya / company
                :name (s18yan / name :op1 "亚洲" :op2 "电视")))
        :goal s18nt
        :mod 亦
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19x / 申请-01
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG2 (s19crtc / government-organization :name (s19crn / name :op1 "CRTC"))
    :ARG1 (s19gb / 改变-01
        :ARG1 (s19l / 牌照 :possessor s19c)
        :source (s19f / 电视 :mod 收费 :mod 地区性)
        :ARG2 (s19g / 电视 :mod 收费 :mod 全国性)
        :aspect performance)
    :temporal (s19y / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20x / and
    :op1 (s20p / 批-01
        :ARG1 (s20sq / 申请-01 :aspect performance)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20t / company
            :name (s20tn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20b / 播放-01
            :ARG0 s20t
            :place 全国
            :aspect activity)
        :temporal (s20f / 秋季 :year 2001)
        :mod 亦
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21x / and
    :op1 (s21q / 迁至-01
        :ARG1 (s21hq / 总部
            :mod 加西 :mod 温哥华
            :possessor (s21t / 台 :refer-number singular))
        :source (s21jz / 旧址
            :place (s21bw / road
                :name (s21bwn / name :op1 "百老汇" :op2 "西街")))
        :goal (s21sf / market
            :name (s21sfn / name :op1 "时代坊")
            :place (s21lzw / city :name (s21lzn / name :op1 "列治文")))
        :companion (s21xs / company
            :name (s21xsn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21a / 采用-01
        :ARG0 s21t
        :ARG1 (s21yy / 用具 :mod 摄影 :mod 数码制式)
        :mod 全面
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / and
    :op1 (s22p / 申请-01
        :ARG0 (s22t / company
            :name (s22tn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s22crtc / government-organization :name (s22crn / name :op1 "CRTC"))
        :ARG1 (s22c / 创办-01
            :ARG0 s22t
            :ARG1 (s22ch / 频道
                :quant 1 :unit 条
                :mod 另 :mod 全国性 :mod 收费 :mod 电视)
            :aspect performance)
        :manner (s22n / 名义
            :mod (s22tv / broadcast-program
                :name (s22tvn / name :op1 "Talentvision" :op2 "II")))
        :temporal (s22y / date-entity :year 2008)
        :aspect performance)
    :op2 (s22bo / 播放-01
        :ARG0 s22ch
        :ARG1 (s22pu / 节目
            :medium (s22pt / language :name (s22ptn / name :op1 "普通话")))
        :mod 主要
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23x / but-91
    :ARG1 (s23a / 批-01
        :ARG1 (s23sq / 申请-01 :aspect performance)
        :mod 曾
        :temporal (s23y / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :polarity -
        :ARG1 (s23bb / 播-01
            :ARG0 (s23t / 台 :refer-number singular)
            :polarity -
            :aspect performance)
        :temporal (s23yi / 一直)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24x / and
    :op1 (s24sh / 申请-01
        :ARG0 (s24xt / company
            :name (s24xtn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cb / 创办-01
            :ARG1 (s24tv / broadcast-program
                :name (s24tvn / name :op1 "Talentvision" :op2 "II"))
            :aspect performance)
        :mod 重新
        :mod 遂
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 (s24tv2 / broadcast-program
            :name (s24tvn2 / name :op1 "Talentvision" :op2 "II"))
        :mod 再次
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG1 (s24bb / 播-01
            :ARG0 (s24hd / broadcast-program
                :name (s24hdn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
            :aspect performance)
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / and
    :op1 (s25bo / 播放-01
        :ARG0 (s25ch / 频道
            :mod 主
            :possessor (s25t / company
                :name (s25tn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25tv / 电视剧 :quant 3 :unit 套)
        :frequency (rate-entity-91 :ARG2 (temporal-quantity :quant 1 :unit 天))
        :mod 重点
        :temporal (s25xs / 现时)
        :aspect habitual)
    :op2 (s25gm / 购-01
        :ARG1 s25tv
        :source (s25cn / and
            :op1 (s25cc / country-region :name (s25ccn / name :op1 "中国" :op2 "大陆"))
            :op2 (s25tw / country-region :name (s25twn / name :op1 "台湾")))
        :mod 主要
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26x / have-purpose-91
    :ARG1 (s26bo / 播放-01
        :ARG1 (s26dx / 电视剧 :quant 3 :unit 文件)
        :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit 天))
        :mod 亦
        :purpose (s26yh / 迎合-01
            :ARG1 (s26zr / 观众 :mod 不同 :mod 时区)
            :aspect state)
        :aspect habitual)
    :ARG2 (s26pu / 配合-01
        :ARG0 (s26t / 台 :refer-number singular)
        :ARG1 (s26cv / 覆盖-01
            :ARG0 s26t
            :ARG1 (s26ts / 两岸 :mod 东西)
            :instrument (s26sg / 讯号 :mod 单一)
            :aspect performance)
        :aspect state))

# ::snt 27
# sentence level graph:
(s27x / subtract-91
    :ARG1 (s27y / have-91
        :ARG1 (s27t / company
            :name (s27tn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s27zh / 节目 :mod 自制 :mod 电视)
        :mod 亦
        :purpose (s27m / 满足-01
            :ARG1 (s27cl / 条款
                :mod 本地 :mod 制作
                :ARG1-of (s27dg / 定-01
                    :ARG0 (s27cr / government-organization
                        :name (s27crn / name :op1 "CRTC"))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :ARG2 (s27b / 购入-01
        :ARG0 s27t
        :ARG1 (s27yy / 节目 :mod 电视)
        :source (s27hw / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28x / and
    :op1 (s28bo / 播放-01
        :ARG1 (s28n / broadcast-program
            :name (s28nn / name :op1 "晚间" :op2 "新闻")
            :mod 自制 :mod 新闻
            :possessor (s28t / company
                :name (s28tn / name :op1 "城市" :op2 "电视")))
        :temporal (s28cs / 现时
            :op1 (s28dp / date-entity :dayperiod 晚 :time 19h30m))
        :aspect habitual)
    :op2 (s28ld / identity-91
        :ARG1 (s28chg / 长度 :possessor (s28gzr / 节目 :mod 工作日))
        :ARG2 (s28h / temporal-quantity :quant 1 :unit 小时)
        :aspect state)
    :op3 (s28ld2 / identity-91
        :ARG1 (s28chg2 / 长度 :possessor (s28wm / 节目 :mod 周末))
        :ARG2 (s28h2 / temporal-quantity :quant 0.5 :unit 小时)
        :mod 则
        :aspect state)
    :op4 (s28hs / 回放-01
        :ARG1 s28n
        :temporal (s28tb / and
            :op1 (s28d1 / date-entity :dayperiod 晚 :time 23h30m)
            :op2 (s28d2 / date-entity :weekday 6 :time 23h40m)
            :op3 (s28d3 / date-entity :weekday 7 :time 23h50m))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29x / and
    :op1 (s29z / 制作-01
        :ARG1 (s29pg / 节目)
        :place (s29zs / 直播室
            :part-of (s29bd / building
                :name (s29bdn / name :op1 "时代坊")))
        :aspect performance)
    :op2 (s29dz / 担任-01
        :ARG0 (s29a / and
            :op1 (s29p1 / individual-person :name (s29p1n / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person :name (s29p2n / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person :name (s29p3n / name :op1 "成松子")))
        :ARG1 (s29zb / 主播)
        :mod 轮流
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30x / and
    :op1 (s30yr / 引入-01
        :ARG0 (s30t / company
            :name (s30tn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30xw / 新闻节目
            :poss (s30zy / and
                :op1 (s30cc / company
                    :name (s30ccn / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30tv / company
                    :name (s30tvn / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30st / 技术 :mod 卫星)
        :mod 亦
        :aspect performance)
    :op2 (s30bc / 播出-01
        :ARG1 s30xw
        :temporal (s30sj / 时间 :mod 下列)
        :aspect performance)
    :op3 (s30zm / 自制-00
        :ARG0 s30t
        :ARG1 (s30jm / 节目
            :mod 其它 :mod 种类
            :example (s30ls / and
                :op1 (s30p1 / broadcast-program :name (s30p1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                :op2 (s30p2 / broadcast-program :name (s30p2n / name :op1 "城市" :op2 "大" :op3 "视界"))
                :op3 (s30p3 / broadcast-program :name (s30p3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
                :op4 (s30p4 / broadcast-program :name (s30p4n / name :op1 "枫华" :op2 "博览"))
                :op5 (s30p5 / broadcast-program :name (s30p5n / name :op1 "都市" :op2 "有约"))
                :op6 (s30p6 / broadcast-program :name (s30p6n / name :op1 "新" :op2 "枫采"))
                :op7 (s30p7 / broadcast-program :name (s30p7n / name :op1 "家国" :op2 "纵横"))
                :op8 (s30p8 / broadcast-program :name (s30p8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))))
        :mod 亦
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31x / and
    :op1 (s31jx / 介乎-00
        :theme (s31sd / 时段
            :mod (s31hy / 节目
                :medium (s31kr / language :name (s31krn / name :op1 "韩语"))
                :possessor (s31tc / company
                    :name (s31tcn / name :op1 "城市" :op2 "电视"))))
        :other-role (s31bt / between
            :op1 (s31t1 / date-entity :time 10h00m)
            :op2 (s31t2 / date-entity :time 12h00m))
        :aspect state)
    :op2 (s31bo / 播放-01
        :ARG1 (s31vy / 节目
            :medium (s31vn / language :name (s31vnn / name :op1 "越南语")))
        :temporal (s31bt2 / between
            :op1 (s31t3 / date-entity :time 01h30m)
            :op2 (s31t4 / date-entity :time 04h00m))
        :mod 则
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1se)
               (document-creation-time :overlap s1sd)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2e)
               (s2i :overlap s2sy)
               (document-creation-time :overlap s3hv)
               (s3hv :overlap s3id)
               (s3id :overlap s3p)
               (s3id :overlap s3p2)
               (s3hv :overlap s3rc)
               (s3hv :overlap s3bo)
               (s3bo :before s3qb)
               (s3qb :overlap s3bb)
               (document-creation-time :overlap s3xs)
               (document-creation-time :overlap s4dif)
               (s4dif :overlap s4bo)
               (s4dif :overlap s4sh)
               (document-creation-time :overlap s5j)
               (document-creation-time :before s6cb)
               (s6cb :overlap s6g)
               (s6cb :overlap s6f)
               (document-creation-time :before s6d)
               (s6d :contained s6g)
               (s6g :overlap s6q)
               (s6g :overlap s6y)
               (s6q :overlap s6bb)
               (document-creation-time :overlap s7l)
               (s7l :overlap s7bb)
               (s7l :overlap s7sv)
               (s7l :overlap s7sh)
               (document-creation-time :before s8y)
               (s8y :overlap s8bo)
               (document-creation-time :before s8dn)
               (document-creation-time :before s8dd)
               (s8dd :contained s8qu)
               (s8y :overlap s8qu)
               (s8y :overlap s8lim)
               (document-creation-time :overlap s8ls)
               (document-creation-time :before s9a)
               (s9y1 :contained s9a)
               (s9b :before s9a)
               (s9y2 :contained s9b)
               (document-creation-time :before s9cb)
               (s9cb :overlap s9yj)
               (document-creation-time :overlap s10a)
               (s10a :overlap s10rt)
               (s10rt :overlap s10sup)
               (s10sup :overlap s10cm)
               (s10rt :overlap s10j)
               (s10rt :overlap s10x2)
               (s10x2 :overlap s10lnd)
               (s10rt :overlap s10m)
               (document-creation-time :before s11sh)
               (s11y :contained s11sh)
               (s11sh :overlap s11sg)
               (s11sg :overlap s11sg2)
               (document-creation-time :before s12pa)
               (s12d :contained s12pa)
               (s12jg :before s12pa)
               (s12jg :overlap s12gz1)
               (s12jg :overlap s12gz2)
               (s12jg :overlap s12sh)
               (s12gz1 :overlap s12y1)
               (s12gz2 :overlap s12y2)
               (document-creation-time :before s13g)
               (s13lim :before s13g)
               (s13lim :overlap s13gb)
               (s13lim :overlap s13fw)
               (s13lim :overlap s13kz)
               (s13kz :overlap s13bo)
               (s13lim :overlap s13zz)
               (document-creation-time :before s14p)
               (s14p :overlap s14s)
               (s14p :overlap s14f)
               (document-creation-time :before s14y)
               (s14y :contained s14p)
               (document-creation-time :before s15p)
               (s15p :overlap s15z)
               (s15p :overlap s15j)
               (document-creation-time :before s15dt)
               (document-creation-time :before s16g)
               (s16g :overlap s16r)
               (s16r :overlap s16k)
               (s16r :overlap s16b)
               (s16b :overlap s16f)
               (s16pl :overlap s16k)
               (document-creation-time :overlap s17x)
               (s17x :overlap s17j)
               (s17j :overlap s17g)
               (s17x :overlap s17t)
               (s17d :contained s17t)
               (document-creation-time :before s17d)
               (s17t :overlap s17z)
               (s17t :overlap s17gg)
               (s17gg :overlap s17bo)
               (s17x :overlap s17imm)
               (s17x :overlap s17jj)
               (s17x :overlap s17jj2)
               (s17x :overlap s17zz)
               (s17x :overlap s17ca)
               (document-creation-time :overlap s18t)
               (s18t :overlap s18d)
               (s18t :overlap s18jj)
               (document-creation-time :before s19x)
               (s19y :contained s19x)
               (s19x :overlap s19gb)
               (document-creation-time :before s20p)
               (s20d :contained s20p)
               (s20p :overlap s20sq)
               (s20p :overlap s20k)
               (s20k :overlap s20b)
               (s20k :overlap s20f)
               (document-creation-time :before s21q)
               (s21d :contained s21q)
               (s21q :overlap s21a)
               (document-creation-time :before s22p)
               (s22y :contained s22p)
               (s22p :overlap s22c)
               (s22c :overlap s22bo)
               (document-creation-time :before s23a)
               (s23y :contained s23a)
               (s23a :overlap s23q)
               (s23q :overlap s23bb)
               (document-creation-time :before s24sh)
               (s24d :contained s24sh)
               (s24sh :overlap s24p)
               (s24sh :overlap s24cb)
               (s24p :overlap s24q)
               (s24d2 :contained s24p)
               (s24d3 :contained s24q)
               (document-creation-time :overlap s25xs)
               (s25xs :overlap s25bo)
               (s25bo :overlap s25gm)
               (document-creation-time :overlap s26x)
               (s26x :overlap s26bo)
               (s26bo :overlap s26yh)
               (s26x :overlap s26pu)
               (s26pu :overlap s26cv)
               (document-creation-time :overlap s27y)
               (s27y :overlap s27b)
               (s27y :overlap s27m)
               (s27m :overlap s27dg)
               (document-creation-time :overlap s28bo)
               (document-creation-time :overlap s28cs)
               (s28bo :overlap s28ld)
               (s28bo :overlap s28ld2)
               (s28bo :overlap s28hs)
               (document-creation-time :overlap s29z)
               (s29z :overlap s29dz)
               (document-creation-time :overlap s30yr)
               (s30yr :overlap s30bc)
               (s30yr :overlap s30zm)
               (document-creation-time :overlap s30sj)
               (document-creation-time :overlap s31jx)
               (s31jx :overlap s31bo))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1se)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2sy)
            (author :full-affirmative s3hv)
            (author :full-affirmative s3id)
            (author :full-affirmative s3p)
            (author :full-affirmative s3p2)
            (author :neutral-affirmative s3rc)
            (author :full-affirmative s3qb)
            (author :full-affirmative s3bb)
            (author :full-affirmative s3bo)
            (author :full-negative s4sh)
            (author :full-affirmative s4dif)
            (author :full-affirmative s4bo)
            (author :neutral-affirmative s5j)
            (author :full-affirmative s6cb)
            (author :full-affirmative s6g)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6bb)
            (author :full-affirmative s7l)
            (author :full-affirmative s7bb)
            (author :full-affirmative s7sv)
            (author :full-affirmative s7sh)
            (author :full-negative s8y)
            (author :full-affirmative s8bo)
            (author :full-affirmative s8qu)
            (author :full-affirmative s8lim)
            (author :full-affirmative s8ls)
            (author :full-affirmative s9a)
            (author :full-affirmative s9b)
            (author :full-affirmative s9yj)
            (author :full-affirmative s9cb)
            (author :full-affirmative s10a)
            (author :full-affirmative s10rt)
            (author :partial-negative s10sup)
            (author :full-affirmative s10cm)
            (author :full-affirmative s10j)
            (author :full-affirmative s10x2)
            (author :full-negative s10lnd)
            (author :neutral-affirmative s10m)
            (author :full-affirmative s11sh)
            (author :full-affirmative s11sg)
            (author :full-affirmative s11sg2)
            (author :full-affirmative s12pa)
            (author :full-affirmative s12jg)
            (author :full-affirmative s12gz1)
            (author :full-affirmative s12gz2)
            (author :full-affirmative s12y1)
            (author :full-affirmative s12y2)
            (author :full-affirmative s13g)
            (author :full-affirmative s13lim)
            (author :full-affirmative s13gb)
            (author :full-affirmative s13fw)
            (author :full-affirmative s13kz)
            (author :full-affirmative s13bo)
            (author :full-affirmative s13zz)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15z)
            (author :full-affirmative s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16r)
            (author :full-affirmative s16k)
            (author :full-affirmative s16pl)
            (author :full-affirmative s16b)
            (author :full-negative s16f)
            (author :full-affirmative s17x)
            (author :full-affirmative s17j)
            (author :full-affirmative s17g)
            (author :full-affirmative s17t)
            (author :full-affirmative s17z)
            (author :full-affirmative s17gg)
            (author :full-affirmative s17bo)
            (author :full-affirmative s17imm)
            (author :full-affirmative s17jj)
            (author :full-affirmative s17jj2)
            (author :full-affirmative s17zz)
            (author :full-affirmative s17ca)
            (author :full-affirmative s18t)
            (author :full-affirmative s18d)
            (author :full-affirmative s18jj)
            (author :full-affirmative s19x)
            (author :full-affirmative s19gb)
            (author :full-affirmative s20p)
            (author :full-affirmative s20sq)
            (author :full-affirmative s20k)
            (author :full-affirmative s20b)
            (author :full-affirmative s21q)
            (author :full-affirmative s21a)
            (author :full-affirmative s22p)
            (author :full-affirmative s22c)
            (author :full-affirmative s22bo)
            (author :full-affirmative s23a)
            (author :full-affirmative s23sq)
            (author :full-negative s23q)
            (author :full-negative s23bb)
            (author :full-affirmative s24sh)
            (author :full-affirmative s24cb)
            (author :full-affirmative s24p)
            (author :full-affirmative s24q)
            (author :full-affirmative s24bb)
            (author :full-affirmative s25bo)
            (author :full-affirmative s25gm)
            (author :full-affirmative s26x)
            (author :full-affirmative s26bo)
            (author :full-affirmative s26yh)
            (author :full-affirmative s26pu)
            (author :full-affirmative s26cv)
            (author :full-affirmative s27y)
            (author :full-affirmative s27b)
            (author :full-affirmative s27m)
            (author :full-affirmative s27dg)
            (author :full-affirmative s28bo)
            (author :full-affirmative s28ld)
            (author :full-affirmative s28ld2)
            (author :full-affirmative s28hs)
            (author :full-affirmative s29z)
            (author :full-affirmative s29dz)
            (author :full-affirmative s30yr)
            (author :full-affirmative s30bc)
            (author :full-affirmative s30zm)
            (author :full-affirmative s31jx)
            (author :full-affirmative s31bo))
    :coref ((s1t :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4cy)
            (s4cy :same-entity s5t)
            (s5t :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s10t)
            (s10t :same-entity s12ct)
            (s12ct :same-entity s13c)
            (s13c :same-entity s14t)
            (s14t :same-entity s15zhi)
            (s15zhi :same-entity s16ct)
            (s16ct :same-entity s17cy)
            (s17cy :same-entity s19c)
            (s19c :same-entity s20t)
            (s20t :same-entity s21t)
            (s21t :same-entity s22t)
            (s22t :same-entity s23t)
            (s23t :same-entity s25t)
            (s25t :same-entity s26t)
            (s26t :same-entity s27t)
            (s27t :same-entity s28t)
            (s28t :same-entity s30t)
            (s30t :same-entity s31tc)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10wt)
            (s9co :same-entity s10co)
            (s10co :same-entity s12zw)
            (s2g :same-entity s11g)
            (s11g :same-entity s14g)
            (s14g :same-entity s16xs)
            (s4xs :same-entity s14xs)
            (s14lz :same-entity s15lz)
            (s15lz :same-entity s16lz)
            (s6c :same-entity s9crtc)
            (s9crtc :same-entity s12crtc)
            (s12crtc :same-entity s19crtc)
            (s19crtc :same-entity s22crtc)
            (s22crtc :same-entity s27cr))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company :name (s1cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台 :quant 1 :unit 间 :mod 收费 :place (s1ca / country :name (s1can / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language :name (s1ln / name :op1 "普通话"))
        :temporal (s1tm / 时段 :quant 大部分)
        :aspect habitual)
    :op3 (s1e / 设-01
        :ARG0 s1c
        :ARG1 (s1p / 时段 :mod (s1y / 节目 :medium (s1k / and :op1 (s1ko / language :name (s1kn / name :op1 "韩语")) :op2 (s1kv / language :name (s1kvn / name :op1 "越南语")))))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2m / 股东 :possessor (s2t / 电视台 :refer-number singular) :mod 最大)
        :ARG2 (s2g / company :name (s2gn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团") :part-of (s2hc / company :name (s2hn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2s / 设-01
        :ARG1 (s2hq / 总部 :possessor s2t)
        :ARG3 (s2lz / city :name (s2lzn / name :op1 "列治文") :part-of (s2rg / local-region :name (s2rgn / name :op1 "大" :op2 "温哥华" :op3 "地区") :part-of (s2bc / province :name (s2bcn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2sy / 设有-01
        :ARG0 s2t
        :ARG1 (s2fb / 分部)
        :ARG2 (s2ll / city :name (s2lln / name :op1 "列治文山") :part-of (s2dr / local-region :name (s2drn / name :op1 "大" :op2 "多伦多" :op3 "地区") :part-of (s2on / province :name (s2onn / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 设有-01
        :ARG0 (s3t / 电视台 :refer-number singular)
        :ARG1 (s3ch / 频道 :quant 2 :unit 条)
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3d / identity-91
        :ARG1 (s3ma / 频道 :mod 主 :quant 1 :unit 台 :ARG1-of (s3pb / 播放-01 :manner 标清 :aspect habitual))
        :ARG2 (s3ga / 频道 :name (s3gn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台") :ARG1-of (s3pc / 播放-01 :manner 高清 :aspect habitual))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3ma
        :place (s3q / 全国)
        :instrument (s3ins / and :op1 (s3w / 电视 :mod 有线) :op2 (s3k / 电视 :mod 宽带) :op3 (s3l / 电视 :mod 卫星))
        :aspect habitual)
    :op4 (s3bf / 播放-01
        :ARG1 s3ga
        :place (s3sy / 系统 :mod (s3tv / 电视 :mod 宽带) :possessor (s3bl / company :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3cu / 初期 :mod (s3qb / 启-01 :ARG1 (s3ob / 播-01 :aspect activity) :aspect performance))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4m / 频道 :mod 主 :possessor (s4n / company :name (s4nn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG2 (s4c / 频道 :quant 2 :unit 条 :possessor (s4cc / company :name (s4ccn / name :op1 "城市" :op2 "电视")))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4c
        :place (s4qg / 全国)
        :manner (s4ga / 各自)
        :instrument (s4sg / 讯号 :mod 同一)
        :aspect habitual)
    :op3 (s4ds / 设-01
        :ARG0 s4cc
        :ARG1 (s4vv / and :op1 (s4v1 / 版 :mod 加东) :op2 (s4v2 / 版 :mod 加西))
        :polarity -
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-03
    :ARG1 (s5h / 历史 :possessor (s5c / company :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG2 (s5w / company :name (s5wn / name :op1 "世界" :op2 "电视") :place (s5v / city :name (s5vn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 创办-01
        :ARG0 (s6l2 / individual-person :name (s6ln / name :op1 "刘天均"))
        :ARG1 (s6t / 电视台 :refer-number singular)
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6li / 牌照 :mod 地区性 :mod (s6dv / 电视 :mod 收费) :ARG1-of (s6fa / 发放-01 :ARG0 (s6c / government-organization :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")) :ARG2 s6t :aspect performance))
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG0 s6t
        :ARG1 (s6pb / 播-01 :aspect activity)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围 :possessor (s7w / company :name (s7wn / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7bc / province :name (s7bcn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7sv / 服务-01
        :ARG0 s7w
        :ARG1 (s7sc / 社群 :mod 少数 :mod 族裔 :place s7bc)
        :medium (s7lg / and :op1 (s7l1 / language :name (s7l1n / name :op1 "粤语")) :op2 (s7l2 / language :name (s7l2n / name :op1 "国语")) :op3 (s7l3 / language :name (s7l3n / name :op1 "旁遮普语")))
        :aspect activity)
    :op3 (s7sd / 设-01
        :ARG0 s7w
        :ARG1 (s7hq / 总部 :possessor s7w)
        :ARG3 (s7gb / road :name (s7gbn / name :op1 "甘比街") :part-of (s7vc / city :name (s7vcn / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8al / 允许-01
        :ARG1 (s8t / 电视台 :refer-number singular)
        :ARG2 (s8pl / 播放-01 :ARG0 s8t :ARG1 (s8ad / 广告) :aspect performance)
        :temporal (s8dy / 当年)
        :polarity -
        :aspect state)
    :op2 (s8src / 来自-00
        :ARG1 (s8in / 收入)
        :source (s8fee / 收费 :mod (s8hu / 户 :mod 定义))
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8xz / 限制-01 :ARG1 s8pl :aspect state)
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9w / company :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lic / 牌照 :mod 全国性 :mod (s9tv / 电视 :mod 收费 :mod 中文))
        :ARG2 (s9crtc / government-organization :name (s9crn / name :op1 "CRTC"))
        :temporal (s9d1 / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9bb / 批-01
        :ARG0 (s9gov / 政府)
        :ARG1 (s9y / 予-01
            :ARG1 s9lic
            :ARG2 (s9co / company :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司") :ARG1-of (s9cr / 创办-01 :ARG0 (s9zjg / person :name (s9zn / name :op1 "章建国") :ARG1-of (s9hr / have-rel-role-92 :ARG2 (s9zxh / person :name (s9zxn / name :op1 "章小蕙")) :ARG3 (s9fa / 父亲) :aspect state)) :place (s9dt / city :name (s9dtn / name :op1 "多伦多")) :aspect performance))
            :aspect performance)
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10v / 见-01
        :ARG1 (s10ev / 处于-00
            :ARG1 (s10ind / 业 :mod 广播 :mod 中文 :place (s10cn / country :name (s10cnn / name :op1 "加拿大")))
            :ARG2 (s10st / 阶段 :mod 起步))
        :aspect state)
    :op2 (s10hr / have-reason-91
        :ARG1 (s10add / 加入-02
            :ARG0 (s10gv / 政府)
            :ARG1 (s10cl / 条款)
            :ARG2 (s10lic / 牌照 :possessor (s10ctv / company :name (s10ctn / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :ARG2 (s10rg / 认为-01
            :ARG0 s10gv
            :ARG1 (s10sup / 支持-01
                :ARG0 (s10reg / local-region :name (s10rn / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10tvs / 电视台 :quant 2 :unit 间 :ARG0-of (s10cmp / 竞争-01 :aspect activity))
                :aspect state)
            :aspect state))
    :op3 (s10lm / 限制-01
        :ARG0 s10gv
        :ARG1 (s10tv / 电视台 :refer-number singular)
        :ARG2 (s10fl / 落地-01 :ARG0 s10tv :place (s10bc / province :name (s10bcn / name :op1 "卑诗省")) :polarity - :aspect performance)
        :aspect state)
    :op4 (s10ms / 维持-01
        :ARG0 (s10w / company :name (s10wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s10dz / 地位 :possessor s10w :mod (s10one / 电视台 :mod 唯一 :mod 中文 :place s10bc))
        :cause s10lm
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11dec / 宣布-01
        :ARG0 (s11gr / and
            :op1 (s11g / company :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团") :possessor (s11f / individual-person :name (s11fn / name :op1 "冯永发") :mod (s11bm / 商人 :mod (s11hy / 华裔) :mod (s11vc / city :name (s11vn / name :op1 "温哥华")))))
            :op2 (s11tv / company :name (s11tvn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11acq / 收购-01
            :ARG0 s11g
            :ARG1 (s11zc / 资产 :possessor (s11zt / company :name (s11ztn / name :op1 "中文" :op2 "电视")))
            :quant (s11mq / monetary-quantity :quant 9250000 :unit 加元)
            :aspect performance)
        :temporal (s11d / date-entity :year 1992)
        :aspect performance)
    :op2 (s11acq2 / 收购-01
        :ARG0 s11g
        :ARG1 (s11gt / company :name (s11gtn / name :op1 "国泰" :op2 "电视"))
        :quant (s11mq2 / monetary-quantity :quant 3800000 :unit 元)
        :temporal (s11tm / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12pz / 批准-01
        :ARG0 (s12crtc / government-organization :name (s12crn / name :op1 "CRTC"))
        :ARG1 (s12tx / 交易 :quant 2 :unit 项)
        :temporal (s12or / or :op1 (date-entity :year 1993 :month 10) :op2 (date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12gx / 改组-01
        :ARG1 (s12two / 电视台 :quant 2 :unit 台)
        :mod 亦
        :temporal (s12sb / 随后)
        :aspect performance)
    :op3 (s12r1 / 改组-01
        :ARG1 (s12l1 / 牌照 :mod 地区性 :mod 电视 :ARG0-of (s12bl1 / 属-02 :ARG1 (s12gt / company :name (s12gtn / name :op1 "国泰" :op2 "电视")) :mod 原 :aspect state))
        :goal (s12c1 / company :name (s12c1n / name :op1 "城市" :op2 "电视"))
        :aspect performance)
    :op4 (s12r2 / 改组-01
        :ARG1 (s12l2 / 牌照 :mod 全国性 :mod 电视 :ARG0-of (s12bl2 / 属-02 :ARG1 (s12zt / company :name (s12ztn / name :op1 "中文" :op2 "电视")) :mod 原 :aspect state))
        :goal (s12c2 / company :name (s12c2n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13cx / 继续-01
            :ARG1 (s13l / 限于-01
                :ARG0 (s13c / company :name (s13cn / name :op1 "城市" :op2 "电视"))
                :ARG1 (s13p / province :name (s13pn / name :op1 "卑诗省"))
                :aspect state)
            :aspect state)
        :op2 (s13br / 广播-01
            :ARG0 s13c
            :place s13p
            :aspect habitual)
        :op3 (s13sv / 服务-01
            :ARG0 s13c
            :medium (s13lg / and :op1 (s13l1 / language :name (s13l1n / name :op1 "粤语")) :op2 (s13l2 / language :name (s13l2n / name :op1 "普通话")))
            :mod 主要
            :aspect habitual)
        :op4 (s13sr / 开始-01
            :ARG1 (s13bo / 播放-01
                :ARG0 s13c
                :ARG1 (s13ny / 节目 :possessor (s13yz / company :name (s13yzn / name :op1 "亚洲" :op2 "电视")))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s13zs / 制作-01
        :ARG0 s13c
        :ARG1 (s13bj / 节目 :quant 一些 :mod 本地)
        :mod 也
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14g / company :name (s14gn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14g
        :ARG1 (s14cc / company :name (s14ccn / name :op1 "城市" :op2 "电视"))
        :recipient (s14lx / company :name (s14lxn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14fa / 发展-05
            :ARG0 s14g
            :ARG1 (s14xs / company :name (s14xsn / name :op1 "新" :op2 "时代" :op3 "电视"))
            :manner 集中
            :aspect process)
        :aspect process)
    :temporal (s14d / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15lx / company :name (s15lxn / name :op1 "罗渣士"))
        :ARG1 (s15tx / 转型-01
            :ARG1 (s15zh / 之 :refer-person 3rd :refer-number singular)
            :source (s15yx / 电视台 :mod 有线)
            :goal (s15pd / 频道 :mod 地面 :mod 广播)
            :aspect process)
        :temporal (s15t / 当时)
        :aspect endeavor)
    :op2 (s15jr / 加入-02
        :ARG0 s15lx
        :ARG1 (s15ty / 电视节目 :medium (s15lg / 语言 :quant 11 :unit 种))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16c / 改变-01
        :ARG0 (s16xs / company :name (s16xsn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16ch / 初衷)
        :temporal (s16lh / 后来)
        :aspect performance)
    :op2 (s16b / 表示-01
        :ARG0 s16xs
        :ARG1 (s16fa / 放弃-01
            :ARG0 s16xs
            :ARG1 (s16pl / 牌照 :possessor (s16cc / company :name (s16ccn / name :op1 "城市" :op2 "电视")))
            :polarity -
            :aspect performance)
        :place (s16hr / 听证会 :mod (s16crtc / government-organization :name (s16crn / name :op1 "CRTC")))
        :aspect performance)
    :op3 (s16cj / have-reason-91
        :ARG1 (s16gx / 告吹-01
            :ARG0 (s16pj / 计划-01 :aspect endeavor)
            :aspect performance)
        :ARG2 s16c))

# ::snt 17
# sentence level graph:
(s17r / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17gg / 改革-01
            :ARG0 (s17cc / company :name (s17ccn / name :op1 "城市" :op2 "电视"))
            :mod 再度
            :aspect performance)
        :op2 (s17zt / 转型-01
            :ARG1 s17cc
            :goal (s17ch / 频道 :mod 全 :medium (s17pth / language :name (s17pthn / name :op1 "普通话")))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17zy / 转移-01
            :ARG1 (s17dx / 对象)
            :ARG2 (s17gm / and
                :op1 (s17m1 / 移民 :mod (s17cn / country :name (s17cnn / name :op1 "中国")) :ARG0-of (s17s2 / 说-01 :ARG1 (s17pth2 / language :name (s17pthn2 / name :op1 "普通话")) :aspect performance))
                :op2 (s17m2 / 移民 :mod (s17tw / country-region :name (s17twn / name :op1 "台湾")) :ARG0-of (s17s3 / 说-01 :ARG1 (s17pth3 / language :name (s17pthn3 / name :op1 "普通话")) :aspect performance)))
            :ARG3 (s17m3 / 移民 :mod (s17hk / city :name (s17hkn / name :op1 "香港")) :ARG0-of (s17s4 / 说-01 :ARG1 (s17yy / language :name (s17yyn / name :op1 "粤语")) :aspect performance))
            :aspect process)
        :op4 (s17gb / 改变-01
            :ARG0 s17cc
            :ARG1 (s17bo / 播放-01
                :ARG0 s17cc
                :ARG1 (s17jm / 节目 :ARG1-of (s17zz / 制作-01 :ARG0 (s17tt / and :op1 (s17e1 / 电视台 :place (s17cr1 / country-region :name (s17cr1n / name :op1 "中国大陆"))) :op2 (s17e2 / 电视台 :place (s17cr2 / country-region :name (s17cr2n / name :op1 "台湾"))) ) :aspect performance))
                :aspect process)
            :aspect performance))
    :ARG2 (s17zr / 增加-01
        :ARG1 (s17mi / 移民 :source (s17and / and :op1 (s17cn2 / country :name (s17cn2n / name :op1 "中国")) :op2 (s17tw2 / country-region :name (s17tw2n / name :op1 "台湾"))) :ARG0-of (s17s5 / 说-01 :ARG1 (s17pth4 / language :name (s17pth4n / name :op1 "普通话")) :aspect performance))
        :manner 逐渐
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18dt / 顶替-01
        :ARG1 (s18x / company :name (s18xn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场 :mod 电视 :possessor (s18pp / 移民 :mod (s18hk / city :name (s18hkn / name :op1 "香港")) :ARG0-of (s18sy / 说-01 :ARG1 (s18yue / language :name (s18yuen / name :op1 "粤语")) :aspect state)))
        :aspect state)
    :op2 (s18dl / 掉-01
        :ARG1 (s18ny / 节目 :quant 小部分 :mod 香港 :possessor (s18ya / company :name (s18yan / name :op1 "亚洲" :op2 "电视")))
        :goal s18x
        :purpose (s18bf / 播放-01 :ARG0 s18x :ARG1 s18ny :aspect activity)
        :mod 亦
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19gb / 改变-01
        :ARG1 (s19lic / 牌照 :possessor s19c)
        :source (s19s / 电视 :mod 收费 :mod 地区性)
        :ARG2 (s19g / 电视 :mod 收费 :mod 全国性)
        :aspect performance)
    :ARG2 (s19crtc / government-organization :name (s19crn / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20pz / 批-01
        :ARG1 (s20ap / 申请-01 :aspect performance)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20kh / 开始-01
        :ARG0 (s20c / company :name (s20cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20bf / 播放-01 :ARG0 s20c :place (s20qg / 全国) :aspect activity)
        :temporal (s20q / 秋季 :mod 同年)
        :mod 亦
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21q / 迁至-01
        :ARG1 (s21hq / 总部 :possessor (s21t / 电视台 :refer-number singular) :mod 加西 :mod 温哥华)
        :ARG2 (s21bd / building :name (s21bdn / name :op1 "列治文" :op2 "时代坊" :op3 "商场") :possessor (s21g / company :name (s21gn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :source (s21jz / 旧址 :place (s21bw / road :name (s21bwn / name :op1 "百老汇" :op2 "西街") :part-of (s21vc / city :name (s21vcn / name :op1 "温哥华"))))
        :companion (s21xt / company :name (s21xtn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21yy / 采用-01
        :ARG0 s21t
        :ARG1 (s21yj / 用具 :mod 摄影 :mod 数码制式)
        :mod 全面
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22ap / 申请-01
        :ARG0 (s22c / company :name (s22cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22cb / 创办-01
            :ARG0 s22c
            :ARG1 (s22ch / broadcast-program :name (s22chn / name :op1 "Talentvision" :op2 "II") :quant 1 :unit 条 :mod 另 :mod 全国性 :mod 收费)
            :aspect performance)
        :ARG2 (s22crtc / government-organization :name (s22crn / name :op1 "CRTC"))
        :temporal (s22d / date-entity :year 2008)
        :manner (s22nm / 名义)
        :aspect performance)
    :op2 (s22bo / 播放-01
        :ARG0 s22ch
        :ARG1 (s22pg / 节目 :medium (s22l / language :name (s22ln / name :op1 "普通话")))
        :mod 主要
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23pz / 批-01
        :ARG1 (s23ap / 申请-01 :aspect performance)
        :mod 曾
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23qb / 启-01
        :ARG0 (s23t / 电视台 :refer-number singular)
        :ARG1 (s23ob / 播-01 :aspect activity)
        :polarity -
        :mod 一直
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24ap / 申请-01
        :ARG0 (s24n / company :name (s24nn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cb / 创办-01 :ARG0 s24n :ARG1 (s24ch / broadcast-program :name (s24chn / name :op1 "Talentvision" :op2 "II")) :aspect performance)
        :mod 遂
        :mod 重新
        :temporal (s24d1 / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24pz / 批-01
        :ARG1 s24ap
        :mod 再次
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24qb / 启-01
        :ARG0 s24n
        :ARG1 (s24bo / 播-01 :aspect activity)
        :manner (s24nm / broadcast-program :name (s24nmn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :mod 再
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25bf / 播放-01
        :ARG0 (s25zp / 频道 :mod 主 :possessor (s25c / company :name (s25cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25tv / 电视剧 :quant 3 :unit 套)
        :temporal (s25m / 现时 :mod 每天)
        :mod 重点
        :aspect habitual)
    :op2 (s25gm / 购入-01
        :ARG1 s25tv
        :source (s25src / and :op1 (s25ch / country :name (s25chn2 / name :op1 "中国大陆")) :op2 (s25tw / country-region :name (s25twn / name :op1 "台湾")))
        :mod 主要
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG0 (s26t / 电视台 :refer-number singular)
    :ARG1 (s26tv / 电视剧 :quant 3 :unit 套)
    :mod 亦
    :frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit 天))
    :purpose (s26and / and
        :op1 (s26pe / 配合-01
            :ARG0 s26tv
            :ARG1 (s26cv / 覆盖-01
                :ARG0 s26t
                :ARG1 (s26ea / 两岸 :mod 东西)
                :instrument (s26xh / 讯号 :mod 单一)
                :aspect state)
            :aspect performance)
        :op2 (s26yh / 迎合-01
            :ARG0 s26tv
            :ARG1 (s26gz / 观众 :mod (s26sz / 时区 :mod 不同))
            :aspect performance))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27h / have-91
        :ARG1 (s27c / company :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s27pr / 节目 :mod 电视 :ARG1-of (s27zi / 自制-01
            :ARG0 s27c
            :purpose (s27mz / 满足-01
                :ARG0 s27c
                :ARG1 (s27tk / 条款 :mod 本地 :mod 制作 :ARG1-of (s27ding / 定下-01 :ARG0 (s27cr / government-organization :name (s27crn / name :op1 "CRTC")) :aspect state))
                :aspect performance)
            :aspect performance))
        :mod 亦
        :aspect state)
    :ARG2 (s27gm / 购入-01
        :ARG0 s27c
        :ARG1 (s27jm / 节目 :mod 电视)
        :source (s27hw / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28bf / 播放-01
        :ARG1 (s28pg / broadcast-program :name (s28pgn / name :op1 "晚间" :op2 "新闻") :mod 自制 :mod 新闻 :possessor (s28c / company :name (s28cn / name :op1 "城市" :op2 "电视")))
        :temporal (s28d / date-entity :dayperiod 晚上 :time 07h30m)
        :aspect habitual)
    :op2 (s28wd / 为-01
        :ARG0 (s28lg / 长度 :possessor (s28gr / 节目 :mod 工作日))
        :ARG1 (s28t1 / temporal-quantity :quant 1 :unit 小时)
        :aspect state)
    :op3 (s28we / 为-01
        :ARG0 (s28lg2 / 长度 :possessor (s28gr2 / 节目 :mod 周末))
        :ARG1 (s28t2 / temporal-quantity :quant 0.5 :unit 小时)
        :aspect state)
    :op4 (s28hb / 回放-00
        :ARG1 s28pg
        :temporal (s28dr / and :op1 (s28d2 / date-entity :dayperiod 晚上 :time 11h30m) :op2 (s28d3 / date-entity :weekday 星期六 :time 11h40m) :op3 (s28d4 / date-entity :weekday 星期日 :time 11h50m))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29zz / 制作-01
        :ARG1 (s29pg / 节目)
        :place (s29st / building :name (s29stn / name :op1 "列治文" :op2 "时代坊" :op3 "直播室"))
        :aspect performance)
    :op2 (s29dr / 担任-01
        :ARG0 (s29and / and
            :op1 (s29q / individual-person :name (s29qn / name :op1 "邱荣"))
            :op2 (s29y / individual-person :name (s29yn / name :op1 "叶一滔"))
            :op3 (s29c / individual-person :name (s29cn / name :op1 "成松子")))
        :ARG1 (s29anc / 主播)
        :manner 轮流
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30yr / 引入-01
        :ARG0 (s30c / company :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30xw / 新闻节目 :source (s30and / and :op1 (s30cc / company :name (s30ccn / name :op1 "中国" :op2 "中央" :op3 "电视台")) :op2 (s30tb / company :name (s30tbn / name :op1 "TVBS"))))
        :instrument (s30tech / 技术 :mod 卫星)
        :aspect performance)
    :op2 (s30bc / 播出-01
        :ARG0 s30c
        :ARG1 s30xw
        :temporal (s30sh / 时间 :mod 下列)
        :aspect habitual)
    :op3 (s30zz / 自制-01
        :ARG0 s30c
        :ARG1 (s30jm / 节目 :mod 其它 :mod 种类 :example (s30ex / and
            :op1 (s30p1 / broadcast-program :name (s30p1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
            :op2 (s30p2 / broadcast-program :name (s30p2n / name :op1 "城市" :op2 "大" :op3 "视界"))
            :op3 (s30p3 / broadcast-program :name (s30p3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
            :op4 (s30p4 / broadcast-program :name (s30p4n / name :op1 "枫华" :op2 "博览"))
            :op5 (s30p5 / broadcast-program :name (s30p5n / name :op1 "都市" :op2 "有约"))
            :op6 (s30p6 / broadcast-program :name (s30p6n / name :op1 "新" :op2 "枫采"))
            :op7 (s30p7 / broadcast-program :name (s30p7n / name :op1 "家国" :op2 "纵横"))
            :op8 (s30p8 / broadcast-program :name (s30p8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情"))))
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31j1 / 介乎-01
        :ARG0 (s31sl / 时段 :possessor (s31c / company :name (s31cn / name :op1 "城市" :op2 "电视")) :medium (s31kr / language :name (s31krn / name :op1 "韩语")))
        :ARG1 (s31bt / between :op1 (s31t1 / date-entity :time 10h00m) :op2 (s31t2 / date-entity :time 12h00m))
        :aspect state)
    :op2 (s31bf / 播放-01
        :ARG1 (s31ny / 节目 :medium (s31vn / language :name (s31vnn / name :op1 "越南语")))
        :temporal (s31j2 / 介乎-01
            :ARG0 s31ny
            :ARG1 (s31bt2 / between :op1 (s31t3 / date-entity :time 01h30m) :op2 (s31t4 / date-entity :time 04h00m))
            :aspect state)
        :mod 则
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1b)
        (s1b :overlap s1e)
        (present-reference :overlap s1tm)
        (document-creation-time :overlap s2i)
        (s2i :overlap s2s)
        (s2i :overlap s2sy)
        (document-creation-time :overlap s3e)
        (document-creation-time :overlap s3x)
        (s3e :overlap s3d)
        (s3e :overlap s3pb)
        (s3e :overlap s3pc)
        (document-creation-time :overlap s3r)
        (document-creation-time :before s3qb)
        (s3qb :overlap s3ob)
        (s3qb :overlap s3bf)
        (s3qb :overlap s3cu)
        (document-creation-time :overlap s4d)
        (s4d :overlap s4p)
        (s4d :overlap s4ds)
        (document-creation-time :before s5t)
        (document-creation-time :before s6d)
        (s6d :contained s6g)
        (s6g :overlap s6b)
        (s6g :overlap s6q)
        (s6g :overlap s6fa)
        (s6g :overlap s6pb)
        (s6g :overlap s6y)
        (document-creation-time :overlap s7l)
        (s7l :overlap s7sv)
        (s7l :overlap s7sd)
        (document-creation-time :before s8dy)
        (s8dy :contained s8al)
        (s8al :overlap s8pl)
        (document-creation-time :overlap s8src)
        (document-creation-time :before s8d)
        (s8d :contained s8q)
        (s8q :overlap s8xz)
        (document-creation-time :before s9d1)
        (s9d1 :contained s9a)
        (document-creation-time :before s9d2)
        (s9d2 :contained s9bb)
        (s9bb :overlap s9y)
        (s9y :overlap s9cr)
        (s9cr :overlap s9hr)
        (document-creation-time :before s10v)
        (s10v :overlap s10ev)
        (document-creation-time :before s10rg)
        (s10rg :overlap s10add)
        (s10rg :overlap s10sup)
        (s10sup :overlap s10cmp)
        (document-creation-time :before s10lm)
        (s10lm :overlap s10fl)
        (s10lm :overlap s10ms)
        (document-creation-time :before s11d)
        (s11d :contained s11dec)
        (s11dec :overlap s11acq)
        (s11dec :overlap s11acq2)
        (s11dec :overlap s11tm)
        (document-creation-time :before s12or)
        (s12or :contained s12pz)
        (s12pz :overlap s12gx)
        (s12pz :overlap s12r1)
        (s12pz :overlap s12r2)
        (s12pz :overlap s12bl1)
        (s12pz :overlap s12bl2)
        (s12gx :overlap s12sb)
        (document-creation-time :overlap s13cx)
        (s13cx :overlap s13l)
        (s13cx :overlap s13br)
        (s13cx :overlap s13sv)
        (s13cx :overlap s13sr)
        (s13sr :overlap s13bo)
        (s13cx :overlap s13zs)
        (document-creation-time :before s14d)
        (s14d :contained s14p)
        (s14p :overlap s14s)
        (s14s :overlap s14fa)
        (document-creation-time :before s15p)
        (s15p :overlap s15tx)
        (s15p :overlap s15jr)
        (s15p :overlap s15t)
        (document-creation-time :before s16c)
        (s16c :overlap s16b)
        (s16b :overlap s16fa)
        (s16c :overlap s16lh)
        (s16c :overlap s16pj)
        (s16c :overlap s16gx)
        (document-creation-time :before s17d)
        (s17d :contained s17zt)
        (s17zt :overlap s17gg)
        (s17zt :overlap s17zy)
        (s17zt :overlap s17gb)
        (s17zt :overlap s17bo)
        (s17zt :overlap s17zz)
        (document-creation-time :overlap s17zr)
        (s17zr :overlap s17s5)
        (s17zy :overlap s17s2)
        (s17zy :overlap s17s3)
        (s17zy :overlap s17s4)
        (document-creation-time :overlap s18dt)
        (s18dt :overlap s18dl)
        (s18dl :overlap s18bf)
        (s18dt :overlap s18sy)
        (document-creation-time :before s19d)
        (s19d :contained s19a)
        (s19a :overlap s19gb)
        (document-creation-time :before s20d)
        (s20d :contained s20pz)
        (document-creation-time :before s20q)
        (s20q :contained s20kh)
        (s20kh :overlap s20bf)
        (document-creation-time :before s21d)
        (s21d :contained s21q)
        (s21q :overlap s21yy)
        (document-creation-time :before s22d)
        (s22d :contained s22ap)
        (s22ap :overlap s22cb)
        (document-creation-time :overlap s22bo)
        (document-creation-time :before s23d)
        (s23d :contained s23pz)
        (s23pz :overlap s23qb)
        (s23qb :overlap s23ob)
        (document-creation-time :before s24d1)
        (s24d1 :contained s24ap)
        (document-creation-time :before s24d2)
        (s24d2 :contained s24pz)
        (document-creation-time :before s24d3)
        (s24d3 :contained s24qb)
        (s24ap :overlap s24cb)
        (s24qb :overlap s24bo)
        (document-creation-time :overlap s25bf)
        (s25bf :overlap s25gm)
        (document-creation-time :overlap s26p)
        (s26p :overlap s26pe)
        (s26p :overlap s26yh)
        (s26pe :overlap s26cv)
        (document-creation-time :overlap s27h)
        (s27h :overlap s27zi)
        (s27zi :overlap s27mz)
        (s27mz :overlap s27ding)
        (s27h :overlap s27gm)
        (document-creation-time :overlap s28bf)
        (s28bf :overlap s28wd)
        (s28bf :overlap s28we)
        (s28bf :overlap s28hb)
        (present-reference :overlap s28d)
        (present-reference :overlap s28dr)
        (document-creation-time :overlap s29zz)
        (s29zz :overlap s29dr)
        (document-creation-time :before s30yr)
        (s30yr :overlap s30bc)
        (s30yr :overlap s30zz)
        (document-creation-time :overlap s31j1)
        (document-creation-time :overlap s31bf)
        (s31bf :overlap s31j2))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1b)
        (author :full-affirmative s1e)
        (author :full-affirmative s2i)
        (author :full-affirmative s2s)
        (author :full-affirmative s2sy)
        (author :full-affirmative s3e)
        (author :full-affirmative s3d)
        (author :full-affirmative s3pb)
        (author :full-affirmative s3pc)
        (author :neutral-affirmative s3r)
        (author :full-affirmative s3qb)
        (author :full-affirmative s3ob)
        (author :full-affirmative s3bf)
        (author :full-affirmative s4d)
        (author :full-affirmative s4p)
        (author :full-negative s4ds)
        (author :neutral-affirmative s5t)
        (author :full-affirmative s6b)
        (author :full-affirmative s6g)
        (author :full-affirmative s6fa)
        (author :full-affirmative s6q)
        (author :full-affirmative s6pb)
        (author :full-affirmative s7l)
        (author :full-affirmative s7sv)
        (author :full-affirmative s7sd)
        (author :full-negative s8al)
        (author :full-negative s8pl)
        (author :full-affirmative s8src)
        (author :full-affirmative s8q)
        (author :full-affirmative s8xz)
        (author :full-affirmative s9a)
        (author :full-affirmative s9bb)
        (author :full-affirmative s9y)
        (author :full-affirmative s9cr)
        (author :full-affirmative s9hr)
        (author :full-affirmative s10v)
        (author :full-affirmative s10ev)
        (author :full-affirmative s10add)
        (author :full-affirmative s10rg)
        (author :partial-negative s10sup)
        (author :full-affirmative s10cmp)
        (author :full-affirmative s10lm)
        (author :full-negative s10fl)
        (author :full-affirmative s10ms)
        (author :full-affirmative s11dec)
        (author :full-affirmative s11acq)
        (author :full-affirmative s11acq2)
        (author :full-affirmative s12pz)
        (author :full-affirmative s12gx)
        (author :full-affirmative s12r1)
        (author :full-affirmative s12r2)
        (author :full-affirmative s12bl1)
        (author :full-affirmative s12bl2)
        (author :full-affirmative s13cx)
        (author :full-affirmative s13l)
        (author :full-affirmative s13br)
        (author :full-affirmative s13sv)
        (author :full-affirmative s13sr)
        (author :full-affirmative s13bo)
        (author :full-affirmative s13zs)
        (author :full-affirmative s14p)
        (author :full-affirmative s14s)
        (author :full-affirmative s14fa)
        (author :full-affirmative s15p)
        (author :full-affirmative s15tx)
        (author :full-affirmative s15jr)
        (author :full-affirmative s16c)
        (author :full-affirmative s16b)
        (author :full-negative s16fa)
        (author :full-affirmative s16pj)
        (author :full-affirmative s16gx)
        (author :full-affirmative s17gg)
        (author :full-affirmative s17zt)
        (author :full-affirmative s17zy)
        (author :full-affirmative s17gb)
        (author :full-affirmative s17bo)
        (author :full-affirmative s17zz)
        (author :full-affirmative s17zr)
        (author :full-affirmative s17s2)
        (author :full-affirmative s17s3)
        (author :full-affirmative s17s4)
        (author :full-affirmative s17s5)
        (author :full-affirmative s18dt)
        (author :full-affirmative s18dl)
        (author :full-affirmative s18bf)
        (author :full-affirmative s18sy)
        (author :full-affirmative s19a)
        (author :full-affirmative s19gb)
        (author :full-affirmative s20pz)
        (author :full-affirmative s20ap)
        (author :full-affirmative s20kh)
        (author :full-affirmative s20bf)
        (author :full-affirmative s21q)
        (author :full-affirmative s21yy)
        (author :full-affirmative s22ap)
        (author :full-affirmative s22cb)
        (author :full-affirmative s22bo)
        (author :full-affirmative s23pz)
        (author :full-affirmative s23ap)
        (author :full-negative s23qb)
        (author :full-negative s23ob)
        (author :full-affirmative s24ap)
        (author :full-affirmative s24cb)
        (author :full-affirmative s24pz)
        (author :full-affirmative s24qb)
        (author :full-affirmative s24bo)
        (author :full-affirmative s25bf)
        (author :full-affirmative s25gm)
        (author :full-affirmative s26p)
        (author :full-affirmative s26pe)
        (author :full-affirmative s26cv)
        (author :full-affirmative s26yh)
        (author :full-affirmative s27h)
        (author :full-affirmative s27zi)
        (author :full-affirmative s27mz)
        (author :full-affirmative s27ding)
        (author :full-affirmative s27gm)
        (author :full-affirmative s28bf)
        (author :full-affirmative s28wd)
        (author :full-affirmative s28we)
        (author :full-affirmative s28hb)
        (author :full-affirmative s29zz)
        (author :full-affirmative s29dr)
        (author :full-affirmative s30yr)
        (author :full-affirmative s30bc)
        (author :full-affirmative s30zz)
        (author :full-affirmative s31j1)
        (author :full-affirmative s31bf)
        (author :full-affirmative s31j2))
    :coref ((s1c :same-entity s2t)
        (s1c :same-entity s3t)
        (s1c :same-entity s4cc)
        (s1c :same-entity s5c)
        (s1c :same-entity s6t)
        (s1c :same-entity s8t)
        (s1c :same-entity s10tv)
        (s1c :same-entity s12c1)
        (s1c :same-entity s13c)
        (s1c :same-entity s14cc)
        (s14cc :same-entity s15zh)
        (s1c :same-entity s16cc)
        (s1c :same-entity s17cc)
        (s1c :same-entity s19c)
        (s1c :same-entity s20c)
        (s1c :same-entity s21t)
        (s1c :same-entity s22c)
        (s1c :same-entity s23t)
        (s1c :same-entity s25c)
        (s1c :same-entity s26t)
        (s1c :same-entity s27c)
        (s1c :same-entity s28c)
        (s1c :same-entity s30c)
        (s1c :same-entity s31c)
        (s2hc :same-entity s11g)
        (s11g :same-entity s14g)
        (s11g :same-entity s21g)
        (s14g :same-entity s16xs)
        (s16xs :same-entity s24n)
        (s5w :same-entity s7w)
        (s7w :same-entity s9w)
        (s9w :same-entity s10w)
        (s9co :same-entity s10ctv)
        (s9co :same-entity s11zt)
        (s9co :same-entity s12zt)
        (s11gt :same-entity s12gt)
        (s4n :same-entity s12c2)
        (s12c2 :same-entity s14xs)
        (s14xs :same-entity s18x)
        (s18x :same-entity s21xt)
        (s14lx :same-entity s15lx)
        (s6c :same-entity s9crtc)
        (s9crtc :same-entity s12crtc)
        (s12crtc :same-entity s16crtc)
        (s12crtc :same-entity s19crtc)
        (s19crtc :same-entity s22crtc)
        (s9crtc :same-entity s27cr)
        (s13yz :same-entity s18ya)
        (s5v :same-entity s7vc)
        (s7vc :same-entity s21vc)
        (s28pg :same-entity s29pg)
        (s19a :same-event s20ap)
        (s22ap :same-event s23ap)
        (s14p :same-event s16pj)
        (s3ga :same-entity s24nm)
        (s22ch :same-entity s24ch)
        (s3ma :subset-of s3ch)))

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
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 间; 时段 :mod 大部分; 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 电视台 :mod 收费; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台 :mod 该; 该; have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司 ... (6 more)
  you have, the gold does not: 股东 :mod 最大; 股东 :possessor 台; 台 :refer-number singular; company :part company; 总部 :possessor 台; 设-01 :aspect state; 设-01 :ARG0 台; 设-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 台 :mod 该; 该; 设有-01 :ARG1 频道; 条; identity-91 :ARG1 频道; identity-91 :ARG2 and; and :op1 频道; 频道; 频道 :mod 主; 主; identity-91 :ARG1 频道 ... (31 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 台; 台 :refer-number singular; have-91 :ARG2 频道; have-91 :temporal 现时; have-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 broadcast-program; broadcast-program :mod 主; name :op1 "1台"; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name ... (19 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; 条; company :part 频道; 全国; 播放-01 :medium 讯号 ... (4 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :possessor company; 播放-01 :mod 各自; 播放-01 :instrument 讯号; 播放-01 :aspect activity; 设-01 :ARG0 company
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 台 :mod 该; 该; 电视; 电视 :mod 收费; 收费; 地区性; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; and :op3 启-02 ... (6 more)
  you have, the gold does not: 台 :refer-number singular; 牌照 :mod 收费; name :op4 "CRTC"; 发放-01 :ARG2 台; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 播-01 :aspect performance; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 province; 限于-01 :aspect state; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言; include-91; include-91 :ARG1 and ... (4 more)
  you have, the gold does not: and :op1 限于-02; 限于-02; 限于-02 :ARG0 范围; 范围; 范围 :mod 广播-01; 限于-02 :ARG1 province; 限于-02 :aspect state; 社群 :mod 族裔; 社群 :mod 少数; 服务-01 :medium and; 总部 :possessor company; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 台 :mod 该; 该; 播放-01 :aspect process; 允许-01 :temporal 当年; and :op2 来自-01; 来自-01; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户; 来自-01 :aspect state; and :op3 取消-01; 取消-01 :ARG1 限制 ... (3 more)
  you have, the gold does not: 台 :refer-number singular; 播放-01 :temporal 当年; 播放-01 :aspect performance; and :op2 取消-01; 取消-01 :ARG1 限制-01; 限制-01; 限制-01 :mod 此; 限制-01 :aspect state; and :op3 have-source-91; have-source-91; have-source-91 :ARG1 收入; have-source-91 :ARG2 收费; 收费; 收费 :mod 户 ... (3 more)
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视; 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 全国性; 批-01 :ARG0 当局; 当局; 予-01 :ARG0 当局; 牌照; 牌照 :mod 此; 此 ... (20 more)
  you have, the gold does not: 牌照 :mod 中文; 牌照 :mod 收费; 批-01 :ARG0 政府; 政府; individual-person :mod 父; 父 :possessor individual-person; 创办-01 :place city; city; city :name name; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG0 当局; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01 ... (46 more)
  you have, the gold does not: and :op1 处于-00; 处于-00; 处于-00 :theme 业; 业; 业 :mod 广播; 业 :place country; country; country :name name; 处于-00 :other-role 阶段; 阶段 :mod 起步; 处于-00 :aspect state; 认为-01 :ARG0 政府; 政府; 电视台 :mod 中文 ... (23 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; company :mod 旗下; 旗下; company :possessor individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人; 商人 :mod 华裔; 华裔; 商人 :place city; and :op2 company; 宣布-01 :ARG1 and ... (11 more)
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; individual-person :part company; individual-person :mod 华裔; individual-person :place city; 宣布-01 :companion company; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 company; 收购-01 :other-role monetary-quantity; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; 收购-01 :other-role monetary-quantity ... (3 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 government-organization; 批准-01 :ARG1 交易; 项; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and :op1 date-entity; date-entity; date-entity :month 10; date-entity :year 1993; and :op2 date-entity; date-entity ... (19 more)
  you have, the gold does not: and :op1 批-01; 批-01; 批-01 :ARG0 government-organization; 批-01 :ARG1 交易; 批-01 :temporal and; and :op1 None; None; None :year 1993; None :month 10; and :op2 None; None :year 1993; None :month 12; 批-01 :mod 分别; 批-01 :aspect performance ... (12 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 广播-01 :aspect habitual; 继续-01 :aspect state; 继续-01 :temporal 后; and :op2 identity-91; identity-91; identity-91 :ARG1 语言; 语言; 服务-01 :medium 语言 ... (12 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-02; 限于-02 :ARG1 province; 广播-01 :aspect activity; 限于-02 :temporal 后; 改组-01 :ARG1 company; 限于-02 :mod 继续; and :op2 服务-01; 服务-01 :ARG0 company; 服务-01 :medium and; 服务-01 :mod 主要; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中; 集中
  you have, the gold does not: 发展-05 :theme company; 发展-05 :aspect activity
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 有线; 转型-01 :end-state 频道; 广播; 广播 :mod 地面; 地面; 加入-02 :ARG2 节目; 种 ... (2 more)
  you have, the gold does not: 计划-01 :ARG1 转型-01; 转型-01 :ARG1 之; 之; 之 :refer-person 3rd; 之 :refer-number singular; 转型-01 :goal 频道; 频道 :mod 地面; 加入-02 :ARG1 节目; 加入-02 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; and :op2 表示-01; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 放弃-01 :aspect process; 无意-01 :aspect state; 听证会 :place government-organization
  you have, the gold does not: and :op2 have-reason-91; have-reason-91 :ARG1 告吹-01; 告吹-01; 告吹-01 :ARG0 计划-01; 计划-01; 计划-01 :ARG0 company; name :op1 "罗渣士"; 计划-01 :aspect endeavor; 告吹-01 :aspect performance; have-reason-91 :ARG2 表示-01; 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; company; company :name name ... (4 more)
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: and :op1 改革-01; 改革-01 :ARG1 company; 改革-01 :mod 再度; 再度; 转型-01 :ARG0 company; 转型-01 :end-state 频道; 个; 全; 频道 :medium language; 转移-01 :ARG2 移民; 移民 :mod country-region; name :op1 "香港"; 讲-01 :ARG0 移民; 讲-01 :aspect state ... (43 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 company; 进行-01 :ARG1 改革-01; 改革-01 :ARG0 company; 进行-01 :mod 再度; 进行-01 :aspect performance; 转型-01 :ARG1 company; 转型-01 :goal 频道; 频道 :mod 普通话; 转移-01 :source 移民; 移民 :mod 香港; 讲-01 :ARG1 移民; 转移-01 :goal 移民 ... (13 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 电视; 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小 ... (18 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 讲-01 :ARG1 移民; 讲-01; 讲-01 :ARG1 language; and :op2 掉-01; 掉-01; 掉-01 :ARG1 节目; 节目 :quant 小部分; name :op1 "亚洲"; name :op2 "电视"; 掉-01 :goal company; 掉-01 :mod 亦; 掉-01 :aspect performance
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 全国性; 收费; 改为-01 :aspect process; 改为-01 :source 电视; 电视 :place 地区性; 地区性; 收费 ... (2 more)
  you have, the gold does not: 申请-01 :ARG1 改变-01; 改变-01; 改变-01 :ARG1 牌照; 改变-01 :source 电视; 电视 :mod 地区性; 改变-01 :ARG2 电视; 电视 :mod 全国性; 改变-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 全国; 播放-01 :aspect habitual; 亦; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播放-01 :aspect activity; 开始-01 :temporal 秋季; 秋季 :year 2001
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; name :op1 "温哥华"; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :ARG2 building; building; building :name name; name :op2 "时代坊"; name :op3 "商场"; 属-02 :ARG1 company ... (22 more)
  you have, the gold does not: 总部 :mod 加西; 总部 :mod 温哥华; 总部 :possessor 台; 台; 台 :refer-number singular; 迁至-01 :goal market; market; market :name name; name :op1 "时代坊"; market :place city; 采用-01 :ARG0 台; 用具 :mod 摄影
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视; 电视 :mod 收费; 收费; 全国性; 频道 :mod 另一条; 另一条; 主要; 创办-01 :aspect process; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 频道 :mod 另; 频道 :mod 收费; 创办-01 :aspect performance; 申请-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II" ... (1 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 曾; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :mod 一直; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播-01 :ARG0 台; 台; 台 :refer-number singular; 播-01 :polarity -; 播-01 :aspect performance; 启-01 :temporal 一直; 启-01 :aspect state
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG0 company; 创办-01 :aspect process; 重新; 遂; 再次; 播-01 :aspect habitual; 启-01 :mod 名义; 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 创办-01 :aspect performance; 批-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"; 播-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :name name; name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台" ... (1 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 主; 套; 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; 购自-01 :aspect performance; 购自-01 :mod 主要; 主要; 播放-01 :frequency 每天; 每天; 重点
  you have, the gold does not: and :op1 播放-01; 播放-01 :frequency None; None; None :ARG2 None; None; None :quant 1; None :unit 天; and :op2 购-01; 购-01; 购-01 :ARG1 电视剧; 购-01 :source and; and; 购-01 :mod 主要; 购-01 :aspect performance
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台 ... (20 more)
  you have, the gold does not: have-purpose-91; have-purpose-91 :ARG1 播放-01; 播放-01 :ARG1 电视剧; 电视剧 :unit 文件; 播放-01 :frequency None; None; None :ARG1 2; None :ARG2 None; None; None :quant 1; None :unit 天; 观众 :mod 不同; 观众 :mod 时区; 迎合-01 :aspect state ... (12 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 自制-01; 自制-01 :ARG0 company; 自制-01 :ARG1 节目; 电视; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 定下-01 :ARG1 条款; 定下-01; 定下-01 :ARG0 government-organization; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地 ... (7 more)
  you have, the gold does not: subtract-91 :ARG1 have-91; have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 节目 :mod 自制; have-91 :mod 亦; have-91 :purpose 满足-01; 满足-01 :ARG1 条款; 条款 :mod 本地; 条款 :mod 制作; 定-01 :ARG1 条款; 定-01; 定-01 :ARG0 government-organization; 定-01 :aspect performance ... (3 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 date-entity ... (25 more)
  you have, the gold does not: 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 自制; broadcast-program :mod 新闻; broadcast-program :possessor company; 现时 :op1 date-entity; date-entity :dayperiod 晚; date-entity :time 19h30m; 长度 :possessor 节目; 节目 :mod 工作日; 长度; 长度 :possessor 节目; 节目 :mod 周末 ... (12 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; building :place city; city; city :name name; name :op1 "列治文"; name; 担任-01 :manner 轮流; 轮流
  you have, the gold does not: 制作-01 :place 直播室; building :part 直播室; 担任-01 :mod 轮流
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (62 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :poss and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列 ... (31 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and :op1 介乎-01; 介乎-01; 介乎-01 :ARG0 时段; 节目 :temporal 时段; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; 介乎-01 :aspect state; and :op2 介乎-01 ... (11 more)
  you have, the gold does not: and :op1 介乎-00; 介乎-00; 介乎-00 :theme 时段; 时段 :mod 节目; 介乎-00 :other-role between; between; between :op1 date-entity; date-entity :time 10h00m; between :op2 date-entity; date-entity :time 12h00m; 介乎-00 :aspect state; and :op2 播放-01; 播放-01 :temporal between; between ... (5 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (播放-01(s4) :overlap 设-01(s4)); (创办-01(s6) :after 获-01(s6)); (date-entity(s6) :overlap 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)); (document-creation-time :before 限于-01(s7)); (限于-01(s7) :overlap 广播-01(s7)); (限于-01(s7) :overlap 服务-01(s7)); (服务-01(s7) :overlap 设-01(s7)) ... (190 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (document-creation-time :overlap 时段(s1)); (identity-91(s2) :overlap 设-01(s2)); (document-creation-time :overlap have-91(s3)); (have-91(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 播放-01(s3)); (identity-91(s3) :overlap 播放-01(s3)); (have-91(s3) :overlap 接收-01(s3)); (have-91(s3) :overlap 播放-01(s3)); (播放-01(s3) :before 启-01(s3)); (document-creation-time :overlap 现时(s3)); (author :full-affirmative have-91(s3)); (不同-01(s4) :overlap 设-01(s4)); (创办-01(s6) :overlap 获-01(s6)); (创办-01(s6) :overlap 发放-01(s6)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :contained 获-01(s6)); (获-01(s6) :overlap 启-01(s6)); (获-01(s6) :overlap 同年(s6)); (启-01(s6) :overlap 播-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :overlap 限于-02(s7)); (限于-02(s7) :overlap 广播-01(s7)); (限于-02(s7) :overlap 服务-01(s7)); (限于-02(s7) :overlap 设-01(s7)); (author :full-affirmative 限于-02(s7)); (company(s5) :same-entity company(s7)) ... (169 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 间; 时段 :mod 大部分; 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language ... (1 more)
  you have, the gold does not: 电视台 :mod 收费; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language; 设-01 :aspect performance
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最; identity-91 :ARG1 company; identity-91 ... (11 more)
  you have, the gold does not: 股东 :possessor 电视台; 电视台; 电视台 :refer-number singular; 股东 :mod 最大; company :part company; 总部 :possessor 电视台; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 电视台; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 设有-01 :ARG0 台; 台; 台 :mod 该; 该; 条; identity-91 :ARG2 and; and :op1 频道; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity ... (27 more)
  you have, the gold does not: 设有-01 :ARG0 电视台; 电视台; 电视台 :refer-number singular; and :op2 identity-91; 频道 :quant 1; 频道 :unit 台; 播放-01 :ARG1 频道; identity-91 :ARG2 频道; 频道; 频道 :name name; 播放-01 :ARG1 频道; and :op3 接收-01; 接收-01 :instrument and; and :op1 电视 ... (12 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; 条; company :part 频道; 播放-01 :medium 讯号; 同一 ... (12 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :possessor company; 播放-01 :manner 各自; 各自; 播放-01 :instrument 讯号; 设-01 :ARG0 company; 版 :mod 加东; 版 :mod 加西
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 追溯-02; 追溯-02 :ARG0 历史; 历史 :mod company; 追溯-02 :ARG1 company; company :mod city; 追溯-02 :aspect state
  you have, the gold does not: 追溯-03; 追溯-03 :ARG1 历史; 历史 :possessor company; 追溯-03 :ARG2 company; company :place city; 追溯-03 :aspect state
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG1 台; 台; 台 :mod 该; 该; 获-01 :ARG0 台; 收费; 地区性; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC" ... (7 more)
  you have, the gold does not: 创办-01 :ARG1 电视台; 电视台; 电视台 :refer-number singular; 获-01 :ARG0 电视台; 发放-01 :ARG2 电视台; and :op3 启-01; 启-01; 启-01 :ARG0 电视台; 启-01 :ARG1 播-01; 播-01 :aspect activity; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 族裔; 族裔 :mod 少数; 少数; 社群 :place 省内; 省内; 服务-01 :medium 语言; 语言; include-91 :ARG2 语言; include-91 ... (6 more)
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :possessor company; 社群 :mod 少数; 社群 :mod 族裔; 社群 :place province; 服务-01 :medium and; 服务-01 :aspect activity; 设-01 :ARG0 company; 总部 :possessor company; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 播放-01 :ARG0 台; 播放-01 :aspect process; and :op2 来自-01; 来自-01; 来自-01 :ARG0 收入; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户; 来自-01 :aspect state ... (4 more)
  you have, the gold does not: 允许-01 :ARG1 电视台; 电视台; 电视台 :refer-number singular; 播放-01 :ARG0 电视台; 播放-01 :aspect performance; and :op2 来自-00; 来自-00; 来自-00 :ARG1 收入; 来自-00 :source 收费; 收费; 收费 :mod 户; 户; 户 :mod 定义; 来自-00 :aspect state ... (4 more)
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; name :op1 "中文"; 收费-01 :ARG0 电视; 收费-01; 全国性; 批-01 :ARG0 当局; 当局; 予-01 :ARG0 当局; 牌照; 牌照 :mod 此; 此; 创办-01 :ARG0 individual-person ... (24 more)
  you have, the gold does not: 电视 :mod 收费; 电视 :mod 中文; 批-01 :ARG0 政府; 政府; 创办-01 :ARG0 person; person; person :name name; have-rel-role-92 :ARG1 person; have-rel-role-92; have-rel-role-92 :ARG2 person; person; person :name name; have-rel-role-92 :ARG3 父亲; 父亲 ... (5 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02 :ARG0 当局; 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01 :ARG0 company ... (49 more)
  you have, the gold does not: 见-01 :ARG1 处于-00; 处于-00; 处于-00 :ARG1 业; 业; 业 :mod 广播; 业 :mod 中文; 业 :place country; country; country :name name; 处于-00 :ARG2 阶段; 阶段 :mod 起步; and :op2 have-reason-91; have-reason-91 :ARG1 加入-02; 加入-02 :ARG0 政府 ... (23 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :mod 旗下; 旗下; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; 商人 :place city; 宣布-01 :ARG1 and; and :op1 斥资-01; 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; 斥资-01 :ARG2 monetary-quantity; 加元; 斥资-01 :aspect performance ... (1 more)
  you have, the gold does not: and :op1 宣布-01; individual-person :mod 商人; 商人 :mod city; 宣布-01 :ARG1 收购-01; 收购-01 :ARG0 company; 收购-01 :quant monetary-quantity; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 company; 收购-01 :quant monetary-quantity; monetary-quantity :unit 元; 收购-01 :aspect performance
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 项; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and; and :op1 date-entity; date-entity; date-entity :month 10; date-entity :year 1993; and :op2 date-entity; date-entity; date-entity :month 12; date-entity :year 1993; 改组-01 :ARG0 台 ... (11 more)
  you have, the gold does not: 批准-01 :temporal or; or; or :op1 None; None; None :year 1993; None :month 10; or :op2 None; None :year 1993; None :month 12; 改组-01 :ARG1 电视台; 电视台; 电视台 :quant 2; 电视台 :unit 台; 改组-01 :goal company ... (1 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 以内; 以内 :op1 province; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :temporal 后; 后; 后 :op1 改组-01; 改组-01; 改组-01 :aspect performance; and :op2 identity-91 ... (19 more)
  you have, the gold does not: but-91 :ARG1 and; 继续-01 :ARG1 限于-01; 限于-01; 限于-01 :ARG0 company; 限于-01 :ARG1 province; 限于-01 :aspect state; and :op2 广播-01; 广播-01 :place province; and :op3 服务-01; 服务-01 :ARG0 company; 服务-01 :medium and; 服务-01 :mod 主要; and :op4 开始-01; 开始-01 :aspect performance ... (3 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 售-01 :ARG2 company; 计划-01 :purpose 发展-05; 集中
  you have, the gold does not: 售-01 :recipient company; 售-01 :purpose 发展-05
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 有线; 转型-01 :end-state 频道; 广播; 广播 :mod 地面; 地面; 加入-02 :ARG2 节目; 节目 ... (4 more)
  you have, the gold does not: 计划-01 :ARG1 转型-01; 转型-01 :ARG1 之; 之; 之 :refer-person 3rd; 之 :refer-number singular; 转型-01 :goal 频道; 频道 :mod 地面; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :medium 语言
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 表示-01 :ARG1 无意-01; 无意-01; 无意-01 :ARG0 company; 无意-01 :ARG1 放弃-01; 放弃-01 :aspect process; 无意-01 :aspect state; 听证会 :place government-organization
  you have, the gold does not: 表示-01 :ARG1 放弃-01; 放弃-01 :polarity -; 放弃-01 :aspect performance; 听证会 :mod government-organization; and :op3 have-reason-91; have-reason-91 :ARG1 告吹-01; 告吹-01; 告吹-01 :ARG0 计划-01; 计划-01; 计划-01 :aspect endeavor; 告吹-01 :aspect performance; have-reason-91 :ARG2 改变-01
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :ARG1 company; 再度; 转型-01 :ARG0 company; 转型-01 :end-state 频道; 频道 :quant 1; 频道 :unit 个; 个; 全; 转移-01 :ARG2 移民; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 讲-01 :aspect state; 转移-01 :ARG3 and ... (28 more)
  you have, the gold does not: 改革-01 :ARG0 company; 转型-01 :ARG1 company; 转型-01 :goal 频道; 转移-01 :ARG2 and; 说-01 :ARG0 移民; 说-01; 说-01 :ARG1 language; 说-01 :aspect performance; 说-01 :ARG0 移民; 说-01; 说-01 :ARG1 language; 说-01 :aspect performance; 转移-01 :ARG3 移民; 移民 :mod city ... (25 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 电视; 市场 :mod 移民; 移民 :medium language; 顶替-01 :aspect performance; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; 节目 :quant 部分; 部分; 部分 :mod 小; 小; name :op1 "香港"; name :op2 "亚洲"; name :op3 "电视" ... (11 more)
  you have, the gold does not: 市场 :possessor 移民; 说-01 :ARG0 移民; 说-01; 说-01 :ARG1 language; 说-01 :aspect state; 顶替-01 :aspect state; and :op2 掉-01; 掉-01; 掉-01 :ARG1 节目; 节目 :quant 小部分; 节目 :mod 香港; name :op1 "亚洲"; name :op2 "电视"; 掉-01 :goal company ... (4 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01 :ARG1 改为-01; 改为-01; 改为-01 :ARG1 牌照; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 全国性; 收费; 改为-01 :aspect process; 改为-01 :source 电视; 电视 :place 地区性; 地区性; 收费 ... (2 more)
  you have, the gold does not: 申请-01 :ARG1 改变-01; 改变-01; 改变-01 :ARG1 牌照; 改变-01 :source 电视; 电视 :mod 地区性; 改变-01 :ARG2 电视; 电视 :mod 全国性; 改变-01 :aspect performance
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 播放-01 :aspect habitual; 亦; 开始-01 :temporal date-entity; date-entity; date-entity :year 2001; date-entity :season 秋季
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播放-01 :aspect activity; 开始-01 :temporal 秋季; 秋季 :mod 同年
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同; 同; name ... (10 more)
  you have, the gold does not: 总部 :possessor 电视台; 电视台; 电视台 :refer-number singular; 总部 :mod 加西; 总部 :mod 温哥华; building :possessor company; city :part road; 采用-01 :ARG0 电视台; 用具 :mod 摄影
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 创办-01 :ARG1 频道; 频道; 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 全国性; 全国性; 频道 :mod 另一条; 另一条; 播放-01 :ARG0 频道; 主要; 创办-01 :aspect process; 申请-01 :mod 名义 ... (3 more)
  you have, the gold does not: and; and :op1 申请-01; 创办-01 :ARG0 company; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"; broadcast-program :quant 1; broadcast-program :unit 条; broadcast-program :mod 另; broadcast-program :mod 全国性; broadcast-program :mod 收费; 创办-01 :aspect performance ... (3 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 曾; 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 一直
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :ARG0 电视台; 电视台; 电视台 :refer-number singular; 播-01 :aspect activity
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :aspect process; 重新; 遂; 再次; 播-01 :aspect habitual; 启-01 :mod 名义; 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 创办-01 :aspect performance; 批-01 :ARG1 申请-01; 启-01 :ARG0 company; 播-01 :aspect activity; 启-01 :manner broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"; 启-01 :mod 再
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 主; 套; 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; and :op1 country-region; name :op1 "中国"; name :op2 "大陆"; country-region; country-region :name name; 购自-01 :aspect performance; 购自-01 :mod 主要; 主要; 播放-01 :frequency 每天 ... (2 more)
  you have, the gold does not: and :op1 播放-01; 现时 :mod 每天; and :op2 购入-01; 购入-01; 购入-01 :ARG1 电视剧; 购入-01 :source and; and; and :op1 country; country; country :name name; name :op1 "中国大陆"; 购入-01 :mod 主要; 购入-01 :aspect performance
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台 ... (15 more)
  you have, the gold does not: 播放-01 :ARG0 电视台; 电视台; 电视台 :refer-number singular; 播放-01 :ARG1 电视剧; 电视剧 :unit 套; 播放-01 :frequency None; None; None :ARG1 2; None :ARG2 None; None; None :quant 1; None :unit 天; 播放-01 :purpose and; and :op1 配合-01 ... (10 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91 :ARG1 自制-01; 电视; 满足-01 :ARG2 条款; 定下-01 :aspect performance; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 本地; 制作-01 :aspect performance; 自制-01 :mod 亦; 亦; 电视; 购入-01 :place 海外
  you have, the gold does not: subtract-91 :ARG1 have-91; have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 条款 :mod 本地; 条款 :mod 制作; 定下-01 :aspect state; have-91 :mod 亦; have-91 :aspect state; 购入-01 :ARG0 company; 购入-01 :source 海外
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :temporal 现时; 现时 ... (31 more)
  you have, the gold does not: 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 自制; broadcast-program :mod 新闻; broadcast-program :possessor company; 播放-01 :temporal date-entity; date-entity :dayperiod 晚上; date-entity :time 07h30m; and :op2 为-01; 为-01; 为-01 :ARG0 长度; 长度 :possessor 节目; 节目 :mod 工作日 ... (15 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室; 直播室 :place building; name :op1 "时代坊"; building :place city; city; city :name name; name; 轮流
  you have, the gold does not: 制作-01 :place building; name :op2 "时代坊"; name :op3 "直播室"
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (59 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :source and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; and :op2 播出-01; 播出-01; 播出-01 :ARG0 company; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列 ... (26 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; and :op2 介乎-01; 节目; 节目 :medium language; 介乎-01 :ARG1 range ... (8 more)
  you have, the gold does not: 时段 :possessor company; 时段 :medium language; 介乎-01 :ARG1 between; between; between :op1 date-entity; date-entity :time 10h00m; between :op2 date-entity; date-entity :time 12h00m; and :op2 播放-01; 播放-01 :temporal 介乎-01; 介乎-01 :ARG1 between; between; between :op1 date-entity; date-entity :time 01h30m ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (台(s2) :same-entity 台(s3)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (document-creation-time :overlap 追溯-02(s5)); (author :neutral-affirmative 追溯-02(s5)); (company(s4) :same-entity company(s5)); (document-creation-time :before 创办-01(s6)); (创办-01(s6) :after 获-01(s6)); (date-entity(s6) :overlap 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)) ... (179 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (present-reference :overlap 时段(s1)); (identity-91(s2) :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (company(s1) :same-entity 电视台(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap 现时(s3)); (设有-01(s3) :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :before 启-01(s3)); (启-01(s3) :overlap 播放-01(s3)); (启-01(s3) :overlap 初期(s3)); (company(s1) :same-entity 电视台(s3)); (频道(s3) :subset-of 频道(s3)); (不同-01(s4) :overlap 设-01(s4)); (company(s1) :same-entity company(s4)); (document-creation-time :before 追溯-03(s5)); (author :neutral-affirmative 追溯-03(s5)); (company(s1) :same-entity company(s5)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :contained 获-01(s6)); (获-01(s6) :overlap 创办-01(s6)); (获-01(s6) :overlap 启-01(s6)); (获-01(s6) :overlap 发放-01(s6)); (获-01(s6) :overlap 播-01(s6)); (获-01(s6) :overlap 同年(s6)); (author :full-affirmative 启-01(s6)); (company(s1) :same-entity 电视台(s6)) ... (175 more)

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
        :ARG1 (s1p / 牌坊
            :mod (s1b / 贞孝)
            :mod (s1c / 节烈))
        :ARG2 (s1z / 种
            :quant 1
            :part-of (s1m / 牌坊))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1q / 产物
            :mod (s1w / 文化
                :place (s1k / country
                    :name (s1n / name
                        :op1 "中国")))
            :temporal (s1g / 古代))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2b / 贞孝)
        :mod (s2c / 节烈))
    :ARG2 (s2q / 产物
        :ARG0-of (s2d / 衍生-01
            :ARG1 (s2z / 制度
                :mod (s2e / 贞节)
                :mod (s2f / 旌表)
                :place (s2g / 社会
                    :mod (s2h / 封建)
                    :place (s2k / country
                        :name (s2n / name
                            :op1 "中国"))))
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3b / 贞孝)
            :mod (s3c / 节烈))
        :ARG2 (s3r / 奖励
            :ARG1-of (s3y / 用于-01
                :ARG2 (s3e / 表扬-01
                    :ARG1 (s3x / 行为
                        :mod (s3j / 守节-01
                            :ARG0 (s3f / 女性))
                        :mod (s3k / 守孝-01
                            :ARG0 s3f))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :ARG2 (s3v / 看重-01
        :ARG0 (s3o / 社会
            :place (s3g / country
                :name (s3n / name
                    :op1 "中国"))
            :temporal (s3t / 时代
                :mod (s3m / 封建)))
        :ARG1 (s3d / and
            :op1 (s3z / 贞操
                :mod (s3u / 妇女))
            :op2 (s3w / 孝义))
        :mod (s3q / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4u / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4b / 贞孝节烈))
        :ARG2 (s4a / and
            :op1 (s4q / 牌坊
                :mod (s4c / 贞节))
            :op2 (s4w / 牌坊
                :mod (s4d / 贞寿))
            :op3 (s4x / 牌坊
                :mod (s4e / 贞烈))
            :op4 (s4y / 牌坊
                :mod (s4f / 节孝))
            :op5 (s4z / 牌坊
                :mod (s4g / 节烈)))
        :mod (s4i / 亦)
        :aspect habitual)
    :ARG2 (s4m / have-mod-91
        :ARG1 (s4j / 事迹
            :mod (s4l / 生平)
            :possessor (s4n / 人士
                :ARG1-of (s4o / 表扬-01
                    :aspect state)))
        :ARG2 (s4r / 不同)
        :mod (s4t / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5c / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5d / 旌表)
            :mod (s5e / 贞节))
        :temporal (s5t / 早于
            :op1 (s5q / 秦代))
        :mod (s5x / 已经)
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5f / 追溯-02
            :ARG0 (s5r / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5g / 贞孝)
                    :mod (s5h / 节烈))
                :mod (s5y / 最早)
                :aspect state)
            :ARG1 (s5m / 明代)
            :aspect performance)
        :op2 (s5k / 得到-01
            :ARG0 s5p
            :ARG1 (s5v / 保证-01
                :mod (s5j / 法制))
            :mod (s5i / 亦)
            :temporal (s5n / 年间
                :mod (s5u / 明代))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6b / 贞孝节烈))
    :temporal (s6e / 二代
        :mod (s6c / 明清))
    :place (s6d / 地方
        :mod (s6f / 各)
        :part-of (s6k / country
            :name (s6n / name
                :op1 "中国")))
    :mod (s6g / 大肆)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7d / 拨发-01
        :ARG0 (s7g / 政府
            :mod (s7h / 当局))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7b / 贞孝)
                :mod (s7c / 节烈)))
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7z / 种
        :quant 1
        :part-of (s7m / 方法
            :quant 3
            :purpose (s7e / 表扬-01
                :ARG0 (s7o / 朝廷)
                :ARG1 (s7t / 旌表
                    :mod (s7u / 贞节)))))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-reason-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8d / 当局
            :temporal (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :temporal (s8l / 最后)
        :place (s8e / 地方
            :mod (s8f / 各)
            :part-of (s8c / country
                :name (s8n / name
                    :op1 "中国")))
        :aspect performance)
    :ARG2 (s8a / and
        :op1 (s8m / have-mod-91
            :ARG1 (s8o / 数目
                :mod (s8y / 银两))
            :ARG2 (s8v / 有限)
            :aspect state)
        :op2 (s8t / 达-01
            :polarity -
            :ARG0 s8o
            :ARG1 (s8g / 效果
                :purpose (s8w / 彰显-01
                    :ARG1 (s8u / and
                        :op1 (s8x / 守节-01)
                        :op2 (s8k / 守孝-01)))))
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name
            :op1 "北洋"
            :op2 "政府"))
    :ARG1 (s9r / 旌表
        :mod (s9b / 贞节))
    :mod (s9c / 仍)
    :temporal (s9h / 后
        :op1 (s9j / 建立-01
            :ARG1 (s9k / country
                :name (s9m / name
                    :op1 "中华民国"))
            :aspect performance))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10c / 冲击-01
    :ARG1 (s10x / 习惯
        :mod (s10y / 风俗)
        :ARG1-of (s10w / 要求-02
            :ARG1 (s10k / 恪守-01
                :ARG0 (s10f / 女性)
                :ARG1 (s10z / 贞节)
                :aspect state)
            :aspect state))
    :temporal (s10b / 不久)
    :cause (s10i / 引发-01
        :ARG0 (s10u / 运动
            :mod (s10v / 新文化))
        :ARG1 (s10a / and
            :op1 (s10l / 解放-01
                :ARG1 s10f)
            :op2 (s10p / 倡议
                :mod (s10e / 平等
                    :mod (s10t / 男女))))
        :aspect performance)
    :mod (s10q / 即)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name
            :op1 "国民"
            :op2 "政府"))
    :ARG1 (s11r / 旌表
        :mod (s11b / 贞节))
    :temporal (s11h / 后
        :op1 (s11z / 执政-01
            :ARG0 s11g
            :aspect state))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12c / 考查-01
    :ARG0 (s12w / 文物局
        :place (s12x / county
            :name (s12xn / name
                :op1 "衡阳县")
            :part-of (s12p / province
                :name (s12pn / name
                    :op1 "湖南省")
                :part-of (s12g / country
                    :name (s12gn / name
                        :op1 "中华"
                        :op2 "人民"
                        :op3 "共和国")))))
    :temporal (s12d / date-entity
        :year 2015)
    :ARG1 (s12f / 发现-01
        :ARG0 s12w
        :ARG1 (s12b / 牌坊
            :mod (s12q / 贞孝)
            :mod (s12r / 节烈)
            :mod (s12y / 现存)
            :mod (s12l / 最后)
            :quant 1
            :unit 座
            :place (s12k / country
                :name (s12kn / name
                    :op1 "中国"))
            :ARG1-of (s12v / 考证-01
                :ARG1 (s12t / 时间)
                :mod (s12o / 可)
                :aspect state)))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant 1
            :unit 座
            :mod (s13h / 这))
        :ARG1 (s13v / 村
            :mod (s13q / 柳树)
            :part-of (s13z / 镇
                :mod (s13r / 台源)
                :part-of (s13x / county
                    :mod (s13e / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13m / 村民
            :mod (s13t / 当地))
        :ARG1 s13p
        :purpose (s13g / 守节-01
            :ARG0 (s13l / person
                :name (s13n / name
                    :op1 "廖黄氏")
                :mod (s13o / 寡妇)))
        :temporal (s13d / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14b / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14s / string-entity
            :value "节励松筠"
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / person
                    :name (s14xn / name
                        :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14cn / name
                                :op1 "中华民国"))
                        :ARG3 (s14z / 总统
                            :mod (s14w / 大)
                            :ord (s14o / ordinal-entity
                                :value 2))))
                :aspect performance))
        :ARG2 s14b
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 不同-01
        :ARG1 (s15f / 形式
            :mod (s15h / 建筑))
        :cause (s15e / 地区
            :mod (s15c / 各))
        :mod (s15k / 略)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15p / 形式
                :mod (s15n / 牌楼))
            :mod (s15l / 一般)
            :aspect state)
        :op2 (s15j / identity-91
            :ARG1 (s15g / 形式
                :mod (s15h2 / 建筑)
                :quant (s15q / 少数))
            :ARG2 (s15m / 形式
                :mod (s15o / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16w / 大)
            :mod (s16v / 常用)
            :place (s16u / 上面))
        :ARG2 (s16s / string-entity
            :value "钦旌节孝")
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01
            :ARG1 (s16e / 事迹
                :mod (s16k / 节妇)
                :mod (s16j / 资料))
            :place (s16d / 下面
                :mod (s16h / 其))
            :mod (s16g / 可能)
            :aspect state)
        :op2 (s16f / 附-01
            :ARG1 (s16n / and
                :op1 (s16x / 对联
                    :mod (s16q / 相关))
                :op2 (s16y / 诗句))
            :place (s16l / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17d / 得到-01
    :ARG0 (s17p / 牌坊
        :mod (s17b / 贞孝)
        :mod (s17c / 节烈))
    :ARG1 (s17z / 准许-01
        :ARG0 (s17g / 官方)
        :ARG1 s17p
        :ARG2 (s17x / 兴建-01
            :ARG1 s17p
            :mod (s17n / 才能))
        :aspect state)
    :mod (s17m / 必须)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18h / 地方))
        :ARG1 (s18c / 程序
            :mod (s18i / 建造))
        :aspect state)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18d / 督抚
            :mod (s18j / 直省))
        :temporal (s18e / 后
            :op1 (s18q / 查访-01
                :ARG0 s18g
                :aspect performance))
        :aspect performance)
    :op3 (s18s / 奏请-01
        :ARG0 s18g
        :ARG1 (s18t / 旌表)
        :ARG2 (s18l / government-organization
            :name (s18m / name
                :op1 "礼部"))
        :temporal (s18r / 然后)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / government-organization
            :name (s19n / name
                :op1 "北洋"
                :op2 "政府"))
        :ARG1 (s19d / and
            :op1 (s19z / 褒扬-01
                :ARG1 (s19e / and
                    :op1 (s19w / 人)
                    :op2 (s19v / 家属))
                :aspect state)
            :op2 (s19b / 建-01
                :ARG0 (s19t / 同乡)
                :ARG1 (s19f / 坊)
                :affectee s19e
                :aspect performance)
            :op3 (s19l / 立-01
                :ARG0 s19t
                :ARG1 (s19c / 碑)
                :aspect performance))
        :temporal (s19q / 时期
            :mod s19g)
        :aspect state)
    :op2 (s19x / 撰写-01
        :ARG0 (s19o / 官员
            :mod (s19h / 地方))
        :ARG1 (s19k / 碑文)
        :mod (s19i / 亦)
        :mod (s19j / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20w / 撰写-01
    :ARG0 (s20h / person
        :name (s20hn / name
            :op1 "黄绶")
        :ARG1-of (s20r / have-org-role-92
            :ARG2 (s20o / government-organization
                :name (s20on / name
                    :op1 "四川"
                    :op2 "高等"
                    :op3 "检察厅"))
            :ARG3 (s20z / 检察长)))
    :ARG1 (s20k / 碑文)
    :affectee (s20p / person
        :name (s20pn / name
            :op1 "牛萧福贞")
        :mod (s20q / 寡妇)
        :ARG0-of (s20l / 惨死-01
            :place (s20c / city
                :name (s20cn / name
                    :op1 "成都"))
            :aspect performance))
    :temporal (s20d / date-entity
        :year 1924
        :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21d / 地区
            :mod (s21m / 台金))
        :ARG2 (s21p / 牌坊
            :quant (s21q / at-least
                :op1 10)
            :unit 座
            :mod (s21b / 贞孝)
            :mod (s21c / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21x / 牌坊
            :mod (s21f / 节孝)
            :possessor (s21g / person
                :mod (s21t / 母)
                :possessor (s21h / person
                    :name (s21k / name
                        :op1 "邱良功")))
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21y / county
                    :name (s21j / name
                        :op1 "金门"))))
        :ARG2 (s21z / 古迹
            :mod (s21u / 国定))
        :mod (s21v / 更)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22j / 牌坊
        :mod (s22r / 其他)
        :mod (s22t / 有名)
        :mod (s22u / 贞孝)
        :mod (s22v / 节烈))
    :ARG1 (s22a / and
        :op1 (s22x / 牌坊
            :mod (s22w / 贞孝)
            :possessor (s22h / person
                :name (s22k / name
                    :op1 "林氏"))
            :place (s22d / city-district
                :name (s22e / name
                    :op1 "大甲区")
                :part-of (s22c / city
                    :name (s22n / name
                        :op1 "台中市"))))
        :op2 (s22y / 牌坊
            :mod (s22z / 节孝)
            :possessor (s22g / person
                :name (s22f / name
                    :op1 "黄氏"))
            :place (s22p / park
                :name (s22q / name
                    :op1 "二二八"
                    :op2 "和平"
                    :op3 "纪念"
                    :op4 "公园")
                :part-of (s22l / city
                    :name (s22o / name
                        :op1 "台北市")))))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23e / exist-91
        :ARG1 (s23x / city
            :name (s23i / name
                :op1 "厦门市")
            :part-of (s23f / province
                :name (s23j / name
                    :op1 "福建省")))
        :ARG2 (s23p / 牌坊
            :quant 11
            :unit 座
            :mod (s23b / 贞孝)
            :mod (s23c / 节烈))
        :temporal (s23t / 现在)
        :mod (s23u / 还)
        :source (s23r / 报道-01
            :ARG0 (s23n / newspaper
                :name (s23k / name
                    :op1 "厦门"
                    :op2 "晚报"))
            :temporal (s23d / date-entity
                :year 2013))
        :aspect state)
    :op2 (s23o / exist-91
        :ARG1 (s23h / province
            :name (s23l / name
                :op1 "湖南省"))
        :ARG2 (s23q / 牌坊
            :quant (s23g / at-least
                :op1 1)
            :unit 座)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24m / 现代))
    :mod (s24q / 普遍)
    :ARG1 (s24i / identity-91
        :ARG1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24t / 贞节))
            :ARG1 (s24z / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :ARG2 (s24y / 糟粕
            :possessor (s24w / 社会
                :mod (s24v / 封建)))
        :aspect state)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代)
        :mod (s25k / 亦))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 牌坊
                :mod (s25t / 贞节))
            :ARG2 (s25g / 工具
                :purpose (s25y / 炫耀-01
                    :ARG0 (s25e / 人家
                        :mod (s25u / 大户)
                        :mod (s25v / 富有))
                    :ARG1 (s25d / 地位
                        :mod (s25w / 显赫)
                        :possessor s25e)
                    :aspect state))
            :mod (s25n / 其实)
            :aspect state)
        :op2 (s25j / 进行-01
            :polarity -
            :ARG1 (s25h / 关怀-01
                :ARG1 (s25f / 妇女
                    :ARG0-of (s25s / 守节-01))
                :mod (s25o / 真正)
                :aspect state)
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s3v)
               (s3v :overlap s3i)
               (s3i :overlap s3y)
               (s3y :overlap s3e)
               (s3e :overlap s3j)
               (s3e :overlap s3k)
               (present-reference :overlap s1i)
               (s1i :overlap s1j)
               (present-reference :overlap s2i)
               (s2i :overlap s2d)
               (present-reference :overlap s4u)
               (s4u :overlap s4m)
               (s4m :overlap s4o)
               (document-creation-time :before s5c)
               (s5c :overlap s5f)
               (s5f :overlap s5r)
               (s5f :overlap s5k)
               (s5k :overlap s5v)
               (document-creation-time :before s6x)
               (document-creation-time :before s7d)
               (s7d :overlap s7i)
               (s7d :overlap s7x)
               (s7d :overlap s7e)
               (document-creation-time :before s8s)
               (s8s :overlap s8m)
               (s8s :overlap s8t)
               (s8s :overlap s8w)
               (s8w :overlap s8x)
               (s8w :overlap s8k)
               (document-creation-time :before s9s)
               (s9s :before s9j)
               (document-creation-time :before s10c)
               (s10c :before s10i)
               (s10c :overlap s10w)
               (s10w :overlap s10k)
               (s10i :overlap s10l)
               (document-creation-time :before s11f)
               (s11f :before s11z)
               (document-creation-time :before s12d)
               (s12d :contained s12c)
               (s12c :overlap s12f)
               (s12c :overlap s12v)
               (document-creation-time :overlap s13w)
               (s13w :before s13j)
               (s13d :contained s13j)
               (document-creation-time :before s13d)
               (s13j :overlap s13g)
               (document-creation-time :overlap s14k)
               (s14k :overlap s14f)
               (s14k :before s14t)
               (present-reference :overlap s15d)
               (s15d :overlap s15i)
               (s15i :overlap s15j)
               (present-reference :overlap s16i)
               (s16i :overlap s16r)
               (s16i :overlap s16f)
               (present-reference :overlap s17d)
               (s17d :overlap s17z)
               (s17z :overlap s17x)
               (present-reference :overlap s18k)
               (s18k :overlap s18b)
               (s18b :overlap s18q)
               (s18b :overlap s18s)
               (document-creation-time :before s19y)
               (s19y :overlap s19z)
               (s19y :overlap s19b)
               (s19y :overlap s19l)
               (s19y :overlap s19x)
               (document-creation-time :before s20d)
               (s20d :contained s20w)
               (s20w :before s20l)
               (document-creation-time :overlap s21e)
               (s21e :overlap s21l)
               (s21l :overlap s21w)
               (document-creation-time :overlap s22b)
               (document-creation-time :overlap s23e)
               (s23e :overlap s23r)
               (s23e :overlap s23o)
               (s23d :contained s23r)
               (document-creation-time :before s23d)
               (document-creation-time :overlap s24r)
               (s24r :overlap s24i)
               (s24i :overlap s24b)
               (document-creation-time :overlap s25r)
               (s25r :overlap s25i)
               (s25i :overlap s25y)
               (s25r :overlap s25j)
               (s25j :overlap s25h)
               (s25h :overlap s25s))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3v)
            (author :full-affirmative s3y)
            (author :full-affirmative s3e)
            (author :full-affirmative s3j)
            (author :full-affirmative s3k)
            (author :full-affirmative s4u)
            (author :full-affirmative s4m)
            (author :full-affirmative s4o)
            (author :full-affirmative s5c)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5k)
            (author :full-affirmative s5v)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7d)
            (author :full-affirmative s7x)
            (author :full-affirmative s7e)
            (author :full-affirmative s8s)
            (author :full-affirmative s8m)
            (author :full-negative s8t)
            (author :full-affirmative s8w)
            (author :full-affirmative s8x)
            (author :full-affirmative s8k)
            (author :full-affirmative s9s)
            (author :full-affirmative s9j)
            (author :full-affirmative s10c)
            (author :full-affirmative s10i)
            (author :full-affirmative s10w)
            (author :full-affirmative s10k)
            (author :full-affirmative s10l)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12c)
            (author :full-affirmative s12f)
            (author :neutral-affirmative s12v)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s13g)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15j)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16r)
            (author :full-affirmative s16f)
            (author :partial-affirmative s17d)
            (author :partial-affirmative s17z)
            (author :partial-affirmative s17x)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s18s)
            (author :full-affirmative s19y)
            (author :full-affirmative s19z)
            (author :full-affirmative s19b)
            (author :full-affirmative s19l)
            (author :full-affirmative s19x)
            (author :full-affirmative s20w)
            (author :full-affirmative s20l)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s21w)
            (author :full-affirmative s22b)
            (author :full-affirmative s23e)
            (author :full-affirmative s23r)
            (author :full-affirmative s23o)
            (author :full-affirmative s24r)
            (author :full-affirmative s24i)
            (author :full-affirmative s24b)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-affirmative s25y)
            (author :full-negative s25j)
            (author :full-affirmative s25h)
            (author :full-affirmative s25s))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s3f :same-entity s10f)
            (s7g :same-entity s8d)
            (s9g :same-entity s19g)
            (s12b :same-entity s13p)
            (s13p :same-entity s14p)
            (s18g :same-entity s19o)
            (s24p :same-entity s25p)
            (s21x :subset-of s21p)
            (s22x :subset-of s22j)
            (s22y :subset-of s22j)
            (s3e :same-event s4o)
            (s3e :same-event s7e)
            (s5r :same-event s16r)
            (s6x :same-event s7x)
            (s7x :same-event s17x)
            (s19x :same-event s20w)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1x / and
    :op1 (s1i / identity-91
        :ARG1 (s1b / 牌坊
            :mod 贞孝
            :mod 节烈)
        :ARG2 (s1k / 种
            :quant 1
            :part-of (s1b2 / 牌坊))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1b
        :ARG2 (s1p / 产物
            :mod 文化
            :place (s1c / country
                :name (s1n / name :op1 "中国"))
            :temporal 古代)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2b / 牌坊
        :mod 贞孝
        :mod 节烈)
    :ARG2 (s2p / 产物)
    :cause (s2d / 衍生-01
        :ARG0 (s2z / 制度
            :mod 贞节
            :mod 旌表
            :place (s2s / 社会
                :mod 封建
                :place (s2c / country
                    :name (s2cn / name :op1 "中国"))))
        :ARG1 s2b
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3b / 牌坊
            :mod 贞孝
            :mod 节烈)
        :ARG2 (s3l / 奖励
            :purpose (s3h / 表扬-01
                :ARG1 (s3x / 行为
                    :ARG0 (s3f / 女性)
                    :mod (s3g / 守节-01 :ARG0 s3f)
                    :mod (s3j / 守孝-00 :ARG0 s3f))))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :place (s3c / country
                :name (s3cn / name :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3z / 贞操
                :possessor (s3w / 妇女))
            :op2 (s3y / 孝义))
        :temporal (s3t / 时代 :mod 封建)
        :mod 非常
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / have-reason-91
    :ARG1 (s4d / 区分-02
        :ARG1 (s4b / 牌坊 :mod 贞孝节烈)
        :ARG2 (s4a / and
            :op1 (s4t1 / 牌坊 :mod 贞节)
            :op2 (s4t2 / 牌坊 :mod 贞寿)
            :op3 (s4t3 / 牌坊 :mod 贞烈)
            :op4 (s4t4 / 牌坊 :mod 节孝)
            :op5 (s4t5 / 牌坊 :mod 节烈))
        :mod 亦
        :aspect habitual)
    :ARG2 (s4n / 不同-01
        :ARG1 (s4s / 事迹
            :mod 生平
            :possessor (s4h / 人士
                :mod 每个
                :ARG1-of (s4q / 表扬-01)))
        :mod 均
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / but-91
    :ARG1 (s5c / 存在-01
        :ARG1 (s5z / 制度
            :mod 旌表
            :mod 贞节)
        :temporal (s5e / 早于 :op1 (s5qd / 秦代))
        :mod 已经
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5r / 追溯-02
            :ARG0 (s5rec / 记载-01
                :ARG1 (s5w / 牌坊 :mod 贞孝节烈)
                :mod 最早
                :aspect performance)
            :ARG1 (s5m / 明代)
            :aspect performance)
        :op2 (s5g / 得到-01
            :ARG0 (s5w2 / 牌坊 :mod 贞孝节烈)
            :ARG1 (s5bz / 保证 :mod 法制)
            :mod 亦
            :temporal (s5n / 年间 :mod 明代)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6w / 牌坊 :mod 贞孝节烈)
    :temporal (s6t / 时代
        :mod 明清
        :quant 2)
    :place (s6p / 地方
        :mod 各
        :part-of (s6c / country
            :name (s6n / name :op1 "中国")))
    :mod 大肆
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7x / identity-91
    :ARG1 (s7p / 拨发-01
        :ARG0 (s7g / 政府 :mod 当局)
        :ARG1 (s7y / 银两)
        :purpose (s7u / 用以-01
            :ARG0 s7y
            :ARG1 (s7b / 兴建-01
                :ARG1 (s7wp / 牌坊
                    :mod 贞孝
                    :mod 节烈)))
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7c / 种
        :quant 1
        :part-of (s7f / 方法
            :quant 3
            :unit 种
            :mod (s7bb / 表扬-01
                :ARG0 (s7cw / 朝廷)
                :ARG1 (s7k / 旌表-00 :mod 贞节))))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / have-reason-91
    :ARG1 (s8e / 设立-01
        :ARG1 (s8ci / 祠 :mod 节孝)
        :place (s8l / 地方
            :mod 各
            :part-of (s8c / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8f / 达到-01
        :polarity -
        :ARG1 (s8xx / 效果
            :mod (s8g / 彰显-01))
        :cause (s8q / have-mod-91
            :ARG1 (s8y / 数目 :mod 银两)
            :ARG2 有限
            :aspect state)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9i / 实行-01
    :ARG0 (s9g / 政府 :mod 北洋)
    :ARG1 (s9z / 旌表-00 :mod 贞节)
    :temporal (s9ab / 后
        :op1 (s9j / 建立-01
            :ARG1 (s9c / country
                :name (s9cn / name :op1 "中华民国"))))
    :mod 仍
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 遭到-01
    :ARG0 (s10h / 习惯
        :mod 风俗
        :ARG1-of (s10y / 要求-01
            :ARG1 (s10k / 恪守-00
                :ARG0 (s10w / 女性)
                :ARG1 贞节)))
    :ARG1 (s10c / 冲击-01)
    :cause (s10q / 引发-01
        :ARG0 (s10m / 运动 :mod 新文化)
        :ARG1 (s10n / and
            :op1 (s10f / 解放-01
                :ARG1 (s10w2 / 女性))
            :op2 (s10p / 倡议-01
                :ARG1 (s10pp / 平等-01
                    :ARG1 男女))))
    :temporal (s10t / 不久)
    :mod 即
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11x / 废除-01
    :ARG0 (s11g / 政府 :mod 国民)
    :ARG1 (s11z / 旌表-00 :mod 贞节)
    :temporal (s11t / 后
        :op1 (s11e / 执政-01 :ARG0 s11g))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12x / 发现-01
    :ARG0 (s12w / 文物局
        :place (s12c / county
            :name (s12cn / name :op1 "衡阳县")
            :part-of (s12p / province
                :name (s12pn / name :op1 "湖南省")
                :part-of (s12co / country
                    :name (s12cc / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12b / 牌坊
        :mod 贞孝
        :mod 节烈
        :quant 1
        :unit 座
        :mod 最后
        :ARG1-of (s12y / 现存-01
            :ARG0 (s12cz / country
                :name (s12czn / name :op1 "中国")))
        :ARG1-of (s12e / 考证-01
            :ARG1 (s12tm / 时间)))
    :manner (s12k / 考查-01 :ARG0 s12w)
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13x / and
    :op1 (s13l / 位于-01
        :ARG0 (s13b / 牌坊)
        :ARG1 (s13v / 村
            :mod 柳树
            :part-of (s13z / 镇
                :mod 台源
                :part-of (s13xx / 县 :mod 该)))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13vc / 村民 :mod 当地)
        :ARG1 s13b
        :affectee (s13p / individual-person
            :name (s13pn / name :op1 "廖黄氏")
            :mod 寡妇
            :ARG0-of (s13s / 守节-01 :aspect state))
        :temporal (s13y / 于 :op1 (s13d / date-entity :year 1921))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / and
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14b / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14w / 字
            :quant 4
            :unit 字
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14p / person
                    :name (s14pn / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-91
                        :ARG2 (s14c / country
                            :name (s14cn / name :op1 "中华民国"))
                        :ARG3 (s14u / 总统
                            :mod 大
                            :ord (s14o / ordinal-entity :value 2)))))
            :mod (s14q / string-entity :value "节励松筠"))
        :ARG2 s14s
        :aspect state))

# ::snt 15
# sentence level graph:
(s15x / but-91
    :ARG1 (s15a / 不同-01
        :ARG1 (s15f / 形式 :mod 建筑)
        :cause (s15b / 因应-01
            :ARG0 s15f
            :ARG1 (s15d / 地区 :mod 各))
        :mod 略
        :aspect state)
    :ARG2 (s15e / and
        :op1 (s15i / identity-91
            :ARG1 (s15g / 一般)
            :ARG2 (s15h / 形式 :mod 牌楼)
            :aspect state)
        :op2 (s15j / identity-91
            :ARG1 (s15k / 少数)
            :ARG2 (s15m / 形式 :mod 墓碑)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16x / and
    :op1 (s16i / identity-91
        :ARG1 (s16c / 字
            :quant 4
            :unit 字
            :mod 大
            :ARG1-of (s16cy / 常用-01)
            :place (s16up / 上面))
        :ARG2 (s16d / string-entity :value "钦旌节孝")
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01
            :place (s16p / 位置 :mod 其下)
            :ARG1 (s16q / 事迹
                :mod 节妇
                :mod 资料)
            :aspect performance)
        :op2 (s16u / 附-00
            :ARG1 (s16v / and
                :op1 (s16dl / 对联)
                :op2 (s16sh / 诗句)
                :mod 相关)
            :place (s16w / 侧 :quant 2)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17x / have-condition-91
    :ARG1 (s17b / 兴建-01
        :ARG1 (s17w / 牌坊 :mod 贞孝节烈)
        :aspect performance)
    :ARG2 (s17m / 必须-01
        :ARG0 (s17g / 得到-01
            :ARG0 s17w
            :ARG1 (s17k / 准许-01
                :ARG0 (s17o / 官方)
                :ARG1 s17w)
            :aspect performance)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18x / and
    :op1 (s18a / 掌控-01
        :ARG0 (s18o / 官 :mod 地方)
        :ARG1 (s18p / 程序 :mod 建造)
        :aspect state)
    :op2 (s18c / consecutive
        :op1 (s18r / 报告-01
            :ARG0 s18o
            :ARG2 (s18d / 督抚 :mod 直省)
            :temporal (s18h / 后
                :op1 (s18q / 查访-00 :ARG0 s18o))
            :aspect performance)
        :op2 (s18u / 奏请-00
            :ARG0 s18o
            :ARG1 (s18f / 旌表-00)
            :ARG2 (s18l / government-organization
                :name (s18ln / name :op1 "礼部"))
            :manner (s18sb / 上报-00 :ARG2 s18l)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19x / and
    :op1 (s19a / 允许-01
        :ARG0 (s19g / 政府 :mod 北洋)
        :ARG1 (s19p / and
            :op1 (s19r / 人 :ARG1-of (s19l / 褒扬-01))
            :op2 (s19jf / 家属)
            :op3 (s19tg / 同乡))
        :ARG2 (s19b / and
            :op1 (s19jj / 建-01
                :ARG0 s19tg
                :ARG1 (s19zb / 坊))
            :op2 (s19k / 立-02
                :ARG1 (s19ct / 碑)))
        :temporal (s19t / 时期 :mod s19g)
        :aspect performance)
    :op2 (s19c / 撰写-01
        :ARG0 (s19o / 官员 :mod 地方)
        :ARG1 (s19bb / 碑文)
        :mod 亦
        :mod 亲
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20x / 撰写-01
    :ARG0 (s20p / person
        :name (s20pn / name :op1 "黄绶")
        :ARG1-of (s20r / have-org-role-91
            :ARG2 (s20o / 检察厅
                :mod 高等
                :part-of (s20pr / province
                    :name (s20prn / name :op1 "四川")))
            :ARG3 (s20cz / 检察长)))
    :ARG1 (s20bw / 碑文)
    :affectee (s20f / person
        :name (s20fn / name :op1 "牛萧福贞")
        :mod 寡妇
        :ARG1-of (s20xs / 惨死-00
            :place (s20cd / city
                :name (s20cdn / name :op1 "成都"))))
    :temporal (s20d / date-entity :year 1924 :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21x / and
    :op1 (s21e / exist-91
        :ARG1 (s21d / 地区 :mod 台金)
        :ARG2 (s21bb / 牌坊
            :quant 10
            :unit 座
            :mod 至少
            :mod 贞孝
            :mod 节烈)
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21f / 坊
            :mod 节孝
            :possessor (s21m / 母
                :possessor (s21p / individual-person
                    :name (s21pn / name :op1 "邱良功"))))
        :ARG2 (s21g / 古迹 :mod 国定)
        :mod 更
        :aspect performance)
    :op3 (s21w / 位于-01
        :ARG0 s21f
        :ARG1 (s21c / county
            :name (s21cn / name :op1 "金门" :op2 "县"))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22t / 牌坊
        :mod 其他
        :mod 有名
        :mod 贞孝
        :mod 节烈)
    :ARG1 (s22a / and
        :op1 (s22c / 坊
            :mod 贞孝
            :possessor (s22lin / 林氏)
            :ARG0-of (s22w1 / 位于-01
                :ARG1 (s22cd / city-district
                    :name (s22n1 / name :op1 "大甲" :op2 "区")
                    :part-of (s22cy / city
                        :name (s22n2 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22d / 坊
            :mod 节孝
            :possessor (s22hu / 黄氏)
            :ARG0-of (s22w2 / 位于-01
                :ARG1 (s22pk / park
                    :name (s22n3 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22tp / city
                        :name (s22n4 / name :op1 "台北市")))
                :aspect state))))

# ::snt 23
# sentence level graph:
(s23x / and
    :op1 (s23e1 / exist-91
        :ARG1 (s23xm / city
            :name (s23xmn / name :op1 "厦门市")
            :part-of (s23fj / province
                :name (s23fjn / name :op1 "福建省")))
        :ARG2 (s23k1 / 牌坊
            :quant 11
            :unit 座
            :mod 总共
            :mod 贞孝
            :mod 节烈)
        :mod 还
        :temporal (s23now / 现在)
        :aspect state)
    :op2 (s23e2 / exist-91
        :ARG1 (s23hn / province
            :name (s23hnn / name :op1 "湖南省"))
        :ARG2 (s23k2 / 牌坊
            :quant 1
            :unit 座
            :mod 至少
            :mod 贞孝
            :mod 节烈)
        :aspect state)
    :source (s23g / 根据
        :op1 (s23r / 报道-01
            :ARG0 (s23n / newspaper
                :name (s23nn / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity :year 2013)
            :aspect performance)))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24s / 社会 :mod 现代)
    :ARG1 (s24i / identity-91
        :ARG1 (s24b / 束缚-01
            :ARG0 (s24bd / 牌坊 :mod 贞节)
            :ARG1 (s24z / 自由
                :possessor (s24wm / 女子))
            :aspect state)
        :ARG2 (s24zz / 糟粕
            :possessor (s24j / 社会 :mod 封建))
        :aspect state)
    :mod 普遍
    :aspect state)

# ::snt 25
# sentence level graph:
(s25x / and
    :op1 (s25a / 认为-01
        :ARG0 (s25xs / 学者
            :mod 现代
            :quant 一些)
        :ARG1 (s25i / identity-91
            :ARG1 (s25b / 贞节牌坊)
            :ARG2 (s25t / 工具
                :ARG1-of (s25h / 炫耀-01
                    :ARG0 (s25r / 人家
                        :mod 大户
                        :mod 富有)
                    :ARG1 (s25dz / 地位
                        :mod 显赫
                        :possessor (s25qi / 其
                            :refer-person 3rd
                            :refer-number plural))))
            :mod 其实
            :aspect state)
        :mod 亦
        :aspect state)
    :op2 (s25j / 进行-01
        :polarity -
        :ARG1 (s25k / 关怀-01
            :ARG1 (s25wo / 妇女
                :ARG0-of (s25sj / 守节-01 :aspect state))
            :mod 真正)
        :mod 并
        :aspect performance))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
               (s1i :overlap s1i2)
               (present-reference :overlap s2i)
               (document-creation-time :before s2d)
               (document-creation-time :before s3t)
               (s3t :contained s3k)
               (document-creation-time :before s3k)
               (present-reference :overlap s3i)
               (present-reference :overlap s3h)
               (present-reference :overlap s3g)
               (s3g :overlap s3j)
               (present-reference :overlap s4d)
               (present-reference :overlap s4n)
               (present-reference :overlap s4q)
               (document-creation-time :before s5c)
               (document-creation-time :before s5qd)
               (document-creation-time :before s5r)
               (s5r :overlap s5rec)
               (document-creation-time :before s5g)
               (document-creation-time :before s5n)
               (document-creation-time :before s5m)
               (document-creation-time :before s6t)
               (s6t :contained s6b)
               (document-creation-time :before s7x)
               (document-creation-time :before s7q)
               (s7q :contained s7p)
               (s7p :overlap s7b)
               (s7p :overlap s7u)
               (document-creation-time :before s7bb)
               (document-creation-time :before s7k)
               (document-creation-time :before s8e)
               (document-creation-time :before s8f)
               (document-creation-time :before s8q)
               (document-creation-time :before s8g)
               (document-creation-time :before s9i)
               (s9i :before s9j)
               (s9i :overlap s9z)
               (document-creation-time :before s9ab)
               (document-creation-time :before s10x)
               (s10x :before s10q)
               (s10x :overlap s10c)
               (s10q :overlap s10f)
               (s10q :overlap s10p)
               (s10p :overlap s10pp)
               (document-creation-time :before s10t)
               (present-reference :overlap s10k)
               (present-reference :overlap s10y)
               (document-creation-time :before s11x)
               (s11x :before s11e)
               (s11x :overlap s11z)
               (document-creation-time :before s11t)
               (document-creation-time :before s12d)
               (s12d :contained s12x)
               (s12x :overlap s12k)
               (present-reference :overlap s12y)
               (present-reference :overlap s12e)
               (present-reference :overlap s13l)
               (document-creation-time :before s13d)
               (s13d :contained s13j)
               (document-creation-time :before s13s)
               (present-reference :overlap s14f)
               (present-reference :overlap s14k)
               (document-creation-time :before s14t)
               (document-creation-time :overlap s14h)
               (present-reference :overlap s15a)
               (present-reference :overlap s15b)
               (present-reference :overlap s15i)
               (present-reference :overlap s15j)
               (present-reference :overlap s16i)
               (present-reference :overlap s16r)
               (present-reference :overlap s16u)
               (present-reference :overlap s17b)
               (present-reference :overlap s17g)
               (present-reference :overlap s17k)
               (present-reference :overlap s17m)
               (present-reference :overlap s18a)
               (present-reference :overlap s18r)
               (s18r :before s18q)
               (present-reference :overlap s18u)
               (present-reference :overlap s18f)
               (document-creation-time :before s18h)
               (document-creation-time :before s19t)
               (s19t :contained s19a)
               (document-creation-time :before s19jj)
               (document-creation-time :before s19k)
               (document-creation-time :before s19l)
               (document-creation-time :before s19c)
               (document-creation-time :before s20d)
               (s20d :contained s20x)
               (document-creation-time :before s20xs)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21w)
               (document-creation-time :before s21l)
               (document-creation-time :overlap s22b)
               (document-creation-time :overlap s22w1)
               (document-creation-time :overlap s22w2)
               (document-creation-time :overlap s23e1)
               (document-creation-time :overlap s23e2)
               (document-creation-time :overlap s23now)
               (document-creation-time :before s23d)
               (s23d :contained s23r)
               (document-creation-time :overlap s24a)
               (s24a :overlap s24i)
               (present-reference :overlap s24b)
               (document-creation-time :overlap s25a)
               (s25a :overlap s25i)
               (s25a :overlap s25j)
               (present-reference :overlap s25h)
               (present-reference :overlap s25k)
               (present-reference :overlap s25sj))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3h)
            (author :full-affirmative s3g)
            (author :full-affirmative s3j)
            (author :full-affirmative s4d)
            (author :full-affirmative s4n)
            (author :full-affirmative s4q)
            (author :full-affirmative s5c)
            (author :full-affirmative s5r)
            (author :full-affirmative s5rec)
            (author :full-affirmative s5g)
            (author :full-affirmative s6b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7p)
            (author :full-affirmative s7u)
            (author :full-affirmative s7b)
            (author :full-affirmative s7bb)
            (author :full-affirmative s7k)
            (author :full-affirmative s8e)
            (author :full-negative s8f)
            (author :full-affirmative s8q)
            (author :full-affirmative s8g)
            (author :full-affirmative s9i)
            (author :full-affirmative s9j)
            (author :full-affirmative s9z)
            (author :full-affirmative s10x)
            (author :full-affirmative s10q)
            (author :full-affirmative s10c)
            (author :full-affirmative s10f)
            (author :full-affirmative s10p)
            (author :full-affirmative s10pp)
            (author :full-affirmative s10k)
            (author :full-affirmative s10y)
            (author :full-affirmative s11x)
            (author :full-affirmative s11e)
            (author :full-affirmative s11z)
            (author :full-affirmative s12x)
            (author :full-affirmative s12k)
            (author :full-affirmative s12y)
            (author :neutral-affirmative s12e)
            (author :full-affirmative s13l)
            (author :full-affirmative s13j)
            (author :full-affirmative s13s)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s14h)
            (author :full-affirmative s15a)
            (author :full-affirmative s15b)
            (author :full-affirmative s15i)
            (author :full-affirmative s15j)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16r)
            (author :full-affirmative s16u)
            (author :full-affirmative s17b)
            (author :full-affirmative s17g)
            (author :full-affirmative s17k)
            (author :full-affirmative s17m)
            (author :full-affirmative s18a)
            (author :full-affirmative s18r)
            (author :full-affirmative s18q)
            (author :full-affirmative s18u)
            (author :full-affirmative s18f)
            (author :full-affirmative s19a)
            (author :full-affirmative s19jj)
            (author :full-affirmative s19k)
            (author :full-affirmative s19l)
            (author :full-affirmative s19c)
            (author :full-affirmative s20x)
            (author :full-affirmative s20xs)
            (author :full-affirmative s21e)
            (author :full-affirmative s21w)
            (author :full-affirmative s21l)
            (author :full-affirmative s22b)
            (author :full-affirmative s22w1)
            (author :full-affirmative s22w2)
            (author :full-affirmative s23e1)
            (author :full-affirmative s23e2)
            (author :full-affirmative s23r)
            (author :full-affirmative s24a)
            (author :full-affirmative s24i)
            (author :full-affirmative s24b)
            (author :full-affirmative s25a)
            (author :full-affirmative s25i)
            (author :full-affirmative s25h)
            (author :full-affirmative s25k)
            (author :full-affirmative s25sj)
            (author :full-negative s25j))
    :coref ((s1b :same-entity s2b)
            (s2b :same-entity s3b)
            (s3b :same-entity s4b)
            (s4b :same-entity s5w)
            (s5w :same-entity s5w2)
            (s5w2 :same-entity s6w)
            (s6w :same-entity s7wp)
            (s7wp :same-entity s12b)
            (s12b :same-entity s13b)
            (s13b :same-entity s17w)
            (s1c :same-entity s2c)
            (s2c :same-entity s3c)
            (s3c :same-entity s6c)
            (s6c :same-entity s8c)
            (s9g :same-entity s19g)
            (s9c :same-entity s14c)
            (s12p :same-entity s23hn)
            (s6b :same-event s7b)
            (s7k :same-event s9z)
            (s9z :same-event s11z)
            (s11z :same-event s18f)
            (s21f :subset-of s21bb)
            (s22c :subset-of s21bb)
            (s25r :same-entity s25qi)))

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
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 文化 :place country; 产物 :temporal 古代; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节
  you have, the gold does not: 衍生-01 :ARG0 产物; 衍生-01; 衍生-01 :ARG1 制度; 制度 :mod 贞节; 衍生-01 :aspect state; 产物 :aspect state; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节; 守节; and :op2 守孝 ... (3 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 行为 :mod 守孝-01; 守孝-01 ... (8 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00 ... (11 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊; 牌坊 :mod 贞烈; and :op4 牌坊 ... (16 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (12 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 牌坊 :mod 贞孝; 贞孝 ... (15 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆; 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :temporal 二代; 二代; 二代 :mod 明清; 兴建-01 :place 地方; 地方; 地方 :mod 各; 各; country :part 地方; 兴建-01 :mod 大肆; 兴建-01 :aspect activity
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (4 more)
  you have, the gold does not: 拨发-01 :ARG0 政府; 政府; 政府 :mod 当局; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1; 方法 :part 种; 方法 :quant 3 ... (1 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :place country; country :quant 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01; 有限-01 :ARG0 数目; 拨发-01 :ARG1 银两; 拨发-01 ... (19 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :temporal 清代; 设立-01 :temporal 最后; 设立-01 :place 地方; 地方; 地方 :mod 各; country :part 地方; have-reason-91 :ARG2 and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 数目; have-mod-91 :ARG2 有限; 有限 ... (13 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01 ... (10 more)
  you have, the gold does not: 要求-02 :ARG1 习惯; 要求-02 :ARG1 恪守-01; 恪守-01 :ARG0 女性; 要求-02 :aspect state; 冲击-01 :temporal 不久; 冲击-01 :cause 引发-01; 引发-01 :ARG1 and; and :op2 倡议; 倡议; 倡议 :mod 平等; 平等; 平等 :mod 男女; 冲击-01 :mod 即; 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民"; name :op2 "政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (12 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 文物局; 文物局; 文物局 :place county; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country ... (22 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 座; 村 :name 柳树; 镇 :name 台源; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier; 建-01 :affectee individual-person; individual-person; individual-person :name name; name ... (4 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :quant 1; 牌坊 :mod 这; 村 :mod 柳树; 镇 :mod 台源; county :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊; 建-01 :purpose 守节-01; 守节-01; 守节-01 :ARG0 person; person; person :name name; person :mod 寡妇 ... (3 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (13 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 string-entity; string-entity; string-entity :value "节励松筠"; 题写-01 :ARG1 string-entity; 题写-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92 ... (9 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG1 形式; 不同-01 :cause 地区; 地区 :mod 各; 不同-01 :mod 略; 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般 ... (6 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (21 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; 字 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 节妇; 事迹 :mod 资料; 记载-01 :place 下面 ... (14 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 准许-01 :aspect performance; 兴建-01 :aspect performance
  you have, the gold does not: 得到-01 :ARG0 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 准许-01 :ARG2 兴建-01; 准许-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization; 上报-01 :purpose 奏请-00; 奏请-00; 奏请-00 :ARG1 旌表 ... (4 more)
  you have, the gold does not: and; and :op1 掌控-01; and :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; and :op3 奏请-01; 奏请-01; 奏请-01 :ARG0 官; 奏请-01 :ARG1 旌表; 奏请-01 :ARG2 government-organization; 奏请-01 :temporal 然后; 然后; 奏请-01 :aspect performance
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG0 政府; 政府; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91 ... (21 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :ARG0 government-organization; and :op1 褒扬-01; 褒扬-01 :ARG1 and; 褒扬-01 :aspect state; and :op2 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊; 建-01 :affectee and; 建-01 :aspect performance; and :op3 立-01; 立-01 :ARG0 同乡 ... (13 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; 撰写-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state ... (13 more)
  you have, the gold does not: 撰写-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; 撰写-01 :affectee person; person; person :name name; person :mod 寡妇; 惨死-01 :ARG0 person ... (6 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 座; 牌坊 :quant 10; and :ARG2 列为-01; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :aspect state ... (1 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant at-least; at-least; at-least :op1 10; and :op2 列为-01; 牌坊 :mod 节孝; 节孝; 牌坊 :possessor person; person; person :mod 母; 母; person :possessor person ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (8 more)
  you have, the gold does not: and :op1 牌坊; 牌坊; 牌坊 :mod 贞孝; 贞孝; 牌坊 :possessor person; person; person :name name; 牌坊 :place city-district; city-district; city-district :name name; city :part city-district; and :op2 牌坊; 牌坊; 牌坊 :mod 节孝 ... (9 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 座; 牌坊 :mod 总共; 总共; 有-03 :temporal 现在; 有-03 :mod 还 ... (15 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :source 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013 ... (9 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 关怀-01 :aspect process; 关怀-01 :polarity -; and-contrast :topic 贞节牌坊 ... (2 more)
  you have, the gold does not: 学者 :mod 亦; 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect state; identity-91 :aspect state; and :op2 进行-01; 进行-01 :polarity - ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)) ... (115 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (present-reference :overlap identity-91(s2)); (identity-91(s2) :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (看重-01(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 用于-01(s3)); (用于-01(s3) :overlap 表扬-01(s3)); (表扬-01(s3) :overlap 守节-01(s3)); (表扬-01(s3) :overlap 守孝-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-01(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (present-reference :overlap 区分-02(s4)); (区分-02(s4) :overlap have-mod-91(s4)); (have-mod-91(s4) :overlap 表扬-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative have-mod-91(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (表扬-01(s3) :same-event 表扬-01(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :overlap 追溯-02(s5)); (追溯-02(s5) :overlap 记载-01(s5)); (追溯-02(s5) :overlap 得到-01(s5)) ... (107 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 贞孝; 节烈; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 一; 牌坊 :unit 种; 文化; 产物 :era 古代; 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 1; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; 产物 :temporal 古代; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 贞孝; 节烈; identity-91 :cause 制度; 旌表; 旌表 :mod 贞节; 贞节; 封建
  you have, the gold does not: identity-91 :cause 衍生-01; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 衍生-01 :ARG1 牌坊; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; 封建; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节 ... (4 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 行为 :ARG0 女性; 行为 :mod 守节-01; 守节-01; 守节-01 :ARG0 女性; 行为 :mod 守孝-00; 守孝-00; 守孝-00 :ARG0 女性; identity-91 :aspect state; have-reason-91 :ARG2 看重-01; 贞操 :possessor 妇女 ... (2 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 贞孝节烈; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; 贞节; and :op2 贞寿; 贞寿; and :op3 贞烈; 贞烈; and :op4 节孝 ... (20 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊; 牌坊 :mod 贞烈; and :op4 牌坊 ... (14 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节; 贞节 :mod 旌表; 旌表; 存在-01 :temporal 秦代; 已经; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载 ... (13 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 记载-01 :mod 最早; 记载-01 :aspect performance ... (8 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 贞孝节烈; 兴建-01 :temporal 明清; 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆; 大肆
  you have, the gold does not: 兴建-01 :temporal 时代; 时代; 时代 :mod 明清; 时代 :quant 2; 兴建-01 :place 地方; 地方; 地方 :mod 各; country :part 地方; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 当局; 拨发-01 :purpose 兴建-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中 ... (11 more)
  you have, the gold does not: 拨发-01 :ARG0 政府; 政府; 政府 :mod 当局; 拨发-01 :purpose 用以-01; 用以-01; 用以-01 :ARG0 银两; 用以-01 :ARG1 兴建-01; 牌坊 :mod 贞孝; 牌坊 :mod 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 1 ... (8 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 设立-01 :ARG0 当局; 当局; 当局 :era 清代; 清代; 设立-01 :ARG1 节孝祠; 节孝祠; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive ... (26 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 设立-01 :ARG1 祠; 祠; 祠 :mod 节孝; 设立-01 :place 地方; 地方; 地方 :mod 各; country :part 地方; have-reason-91 :ARG2 达到-01; 效果 :mod 彰显-01; 达到-01 :cause have-mod-91; have-mod-91; have-mod-91 :ARG1 数目 ... (3 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 贞节; 仍; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :aspect performance; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :mod 贞节; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01; 恪守-01 :ARG1 贞节; 贞节; 恪守-01 :aspect state; 要求-02 :aspect performance; 冲击-01 :ARG1 习惯; 冲击-01 :aspect performance ... (12 more)
  you have, the gold does not: 要求-01 :ARG1 习惯; 要求-01; 要求-01 :ARG1 恪守-00; 恪守-00; 恪守-00 :ARG0 女性; 恪守-00 :ARG1 贞节; 遭到-01 :cause 引发-01; 引发-01 :ARG1 and; 倡议-01 :ARG1 平等-01; 遭到-01 :temporal 不久; 遭到-01 :mod 即
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :ARG1 旌表; 旌表; 旌表 :mod 贞节; 贞节; 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 政府; 政府; 政府 :mod 国民; 废除-01 :ARG1 旌表-00; 旌表-00; 旌表-00 :mod 贞节; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 政府
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (14 more)
  you have, the gold does not: 发现-01 :ARG0 文物局; 文物局; 文物局 :place county; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country; country :name name ... (18 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 村 :name 柳树; 柳树; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (9 more)
  you have, the gold does not: and :op1 位于-01; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊; 守节-01 :ARG0 individual-person; 守节-01; 守节-01 :aspect state; 建-01 :temporal 于; 于; 于 :op1 date-entity ... (2 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (14 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :unit 字; 题写-01 :ARG1 字; 题写-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person ... (12 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 建筑; 同-01 :reason 因应-01; 地区 :quant 各; 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG1 形式; 不同-01 :cause 因应-01; 因应-01 :ARG0 形式; 地区 :mod 各; 不同-01 :mod 略; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; and :op2 identity-91
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 大; 字 :quant 四; 四; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or ... (23 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :unit 字; 字 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :place 位置; 位置; 位置 :mod 其下; 记载-01 :ARG1 事迹; 事迹 :mod 节妇 ... (11 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; have-condition-91 :ARG2 必须-01; 必须-01; 必须-01 :ARG0 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊; 必须-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 地方; 建造; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; 直省; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01 ... (8 more)
  you have, the gold does not: and; and :op1 掌控-01; and :op2 consecutive; consecutive :op1 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :ARG0 官; consecutive :op2 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :ARG1 旌表-00; 旌表-00; 奏请-00 :ARG2 government-organization; 奏请-00 :manner 上报-00 ... (2 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡 ... (27 more)
  you have, the gold does not: and :op1 允许-01; 政府 :mod 北洋; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊; and :op2 立-02; 立-02; 立-02 :ARG1 碑; 碑; 允许-01 :temporal 时期; 时期 ... (9 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; 撰写-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op2 "高等"; name :op3 "检察厅" ... (17 more)
  you have, the gold does not: 撰写-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 检察厅; 检察厅; 检察厅 :mod 高等; province :part 检察厅; province; province :name name; have-org-role-91 :ARG3 检察长; 撰写-01 :affectee person; person ... (9 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; 台金; exist-91 :ARG1 牌坊; 至少; 节烈; 贞孝; 座; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name ... (4 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 坊; 坊; 坊 :mod 节孝; 坊 :possessor 母; 母; 母 :possessor individual-person; individual-person; individual-person :name name; 列为-01 :mod 更; and :op3 位于-01 ... (2 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 其他; 有名; 节烈; 贞孝; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏" ... (18 more)
  you have, the gold does not: and :op1 坊; 坊; 坊 :mod 贞孝; 坊 :possessor 林氏; 林氏; 位于-01 :ARG0 坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "大甲"; name :op2 "区"; city :part city-district; 位于-01 :aspect state ... (13 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 贞孝; 节烈; 座; 总共; 有-03 :temporal 现在 ... (15 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :mod 还; exist-91 :temporal 现在; exist-91 :aspect state; and :op2 exist-91; exist-91; exist-91 :ARG1 province; exist-91 :ARG2 牌坊; 牌坊 :mod 贞孝 ... (11 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 贞节; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建; 封建 ... (1 more)
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 现代; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 大户; 富有; 显赫; 炫耀-01 :aspect performance; 其实; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未 ... (6 more)
  you have, the gold does not: and; and :op1 认为-01; 学者 :quant 一些; 认为-01 :ARG1 identity-91; 炫耀-01 :ARG1 工具; 地位 :possessor 其; 其; 其 :refer-person 3rd; 其 :refer-number plural; identity-91 :aspect state; and :op2 进行-01; 进行-01 :polarity -; 守节-01 :ARG0 妇女; 守节-01 ... (3 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (document-creation-time :before 兴建-01(s6)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (author :full-affirmative 银两(s7)) ... (111 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (present-reference :overlap identity-91(s2)); (document-creation-time :before 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :before 时代(s3)); (时代(s3) :contained 看重-01(s3)); (present-reference :overlap identity-91(s3)); (present-reference :overlap 表扬-01(s3)); (present-reference :overlap 守节-01(s3)); (守节-01(s3) :overlap 守孝-00(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (present-reference :overlap 区分-02(s4)); (present-reference :overlap 不同-01(s4)); (present-reference :overlap 表扬-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 秦代(s5)); (document-creation-time :before 追溯-02(s5)) ... (136 more)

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
