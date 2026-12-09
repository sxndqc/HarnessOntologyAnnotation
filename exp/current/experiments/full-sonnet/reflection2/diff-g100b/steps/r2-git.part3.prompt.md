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

- These notes apply to every document: biographies, programme descriptions, news. Many of the rules below were broken in both practice runs, so check your output against each one before you finish.
**Form (runs keep breaking these)**
- Never use `:poss`; write `:possessor`. Never use `:domain`, `:time` on an event or `:beneficiary`. Do not invent role names.
- Write one graph per sentence line. Never use `multi-sentence`, even when the line holds two sentences. In that case the gold root is `(x / and :snt1 … :snt2 …)`.
- Every concept needs its own variable: `:mod (s1x / 同性)`, never `:mod 同性`. The same goes for `:ARG3 (s1t / 教宗)`, `:temporal (s9t / 事先)`, `:quant (x / 所有)` and `:mod (x / 一定)`. Only numbers and `-`/`+` are bare. Do not quote a phrase as a string: decompose it.
- Never put `:modal-strength` in a sentence graph.
**People and nouns**
- A named person is `person` or `individual-person` with `:name`. The biographies used `individual-person`, and the news document used `person`.
- An unnamed human is never `person`. Keep the Chinese word:
  - 人, 别人, 网友, 评审 (评审们 → `:refer-number plural`).
  - 人们 → `(人们)`. 所有人 → `(人 :quant (所有))`. 那些…的人 → `(人 :mod (那些))`.
  - 同性恋者 → `(者 :mod (同性恋))`.
  - Write `(人 :quant 17)`.
- A pronoun 他/她 is `(x / individual-person :refer-person 3rd :refer-number singular)`.
- A demonstrative pronoun 这 used as subject or object is `(x / 这)`, not `thing`.
- A dropped subject is `(x / implicit-argument)`. A missing predicate (an elided verb, or a quoted clause with no reporting verb) is `(x / implicit-predicate :ARG0 … :ARG1 …)`. Example: 达到完美及彻底道德分析 → `(and :op1 (达到-01 … 完美) :op2 (implicit-predicate :ARG1 (分析 …)))`.
- Compound words are split into a head and a `:mod`: 性少数群体 → `(群体 :mod (性 :mod (少数)))`. 罗马天主教会 (not a name here) → `(天主教会 :place (罗马))`. 天主教堂 → `(教堂 :mod (天主))`.
- X的Y, where X is a type or kind rather than an owner, is `:mod`: 婚礼的服饰 → `(服饰 :mod (婚礼))`.
- Every classifier or measure word is a `:unit` next to `:quant`:
  - 16位设计师 → `(设计师 :quant 16 :unit (位))`.
  - 一份文件 → `(文件 :quant 1 :unit (份))`.
  - The same goes for 款, 名, 个, 辆, 部, 套, 则, 次, 场.
- Money and time units are Chinese words:
  - `(monetary-quantity :quant 1000 :unit (美元))`.
- Digits written with 万 stay: 5.6万元 → `:quant 5.6 :unit (万元)`. Amounts in Chinese numerals are converted and the unit loses 万: 五万美元 → `:quant 50000 :unit (美元)`, 二万五千美元 → 25000, 一万美元 → 10000.
  - `(temporal-quantity :quant 1 :unit (天))`, also `(月)` and `(年)`.
- Distributives:
  - 每位设计师 → `(设计师 :mod (每位))`.
  - 每队设计师 → `(设计师 :part (每队))`.
  - 两队设计师 → `(设计师 :part (队 :quant 2))`.
- 剩下的N强设计师 → `(设计师 :mod (N强) :ARG0-of (剩下-01 :aspect state))`.
**Named-entity types**
- A TV programme or season is `show`. 天桥骄子第十一季 → `(show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季)))`.
- Other types:
  - Magazines: `magazine`. Newspapers: `newspaper`.
  - Teams (梦之队): `organization`. Companies: `company`.
  - A car model: `vehicle`.
  - The army band: `armed-organization`.
  - 全国政协: `political-organization`. 管乐学会: `association`.
  - Named shows: `show`. 文化大革命: `event`.
  - 天主教: `religious-organization`. 梵蒂冈: `country`.
  - A ministry such as 教义部: `organization` with `:name (name :op1 "教义部")`.
- A foreign-script name given in brackets after a Chinese name gets its own node: `:ARG1-of (identity-91 :ARG2 (person :name (name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández")))`.
- An ordinal (第十一届, 第三次) is not part of the name. It is `:ord (ordinal-entity :value 11 :unit (届))`. 最后一场挑战 → `:ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场))`.
**Senses**
- Always run propbank_lookup on every predicate and use a sense it gives. Use `-00` only when the lookup returns nothing.
- The runs wrongly wrote these as -00. Correct senses: 得到-01, 来到-01, 胜出-01, 刊登-01, 刊载-01, 分-01, 用作-01, 创办-01, 采用-01, 前往-01, 选出-01, 点出-01, 回顾-01, 运用-01, 贴出-01, 移除-01, 留-01, 罹难-01, 受伤-01, 留置-01, 失联-01, 倒塌-01, 半倒-01, 停驶-01, 适逢-01, 具有-01, 进行-01, 出现-01, 成为-01, 坚定-01, 表明-01, 结合-01, 受到-01, 视-01, 吸引-01.
- Other senses from the lookup:
  - 有别-01 (ARG0 = the thing that differs).
- 进行 with an object (进行对比, 进行监督) → 进行-01 (ARG1 = what is carried out). Intransitive "X proceeds" (所有挑战以队制形式进行) → 进行-04 :ARG0 X :manner …, aspect performance.
  - 包含-01 (ARG0 = whole, ARG1 = part).
  - 地震-01, 发生-01, 自学-01, 报名-01, 入选-01, 知名-01, 满-02, 为主-01, 成长-01, 评价-02, 认为-02, 要求-02 (ARG1 = the person asked, ARG2 = the event), 批准-01/-02, 决定-01.
- A light verb + event noun becomes one predicate: 做出决定 → `决定-01`.
- Nouns with no roleset stay bare nouns: 考究, 分析, 缓和, 祝福 (as a modifier: `仪式 :mod (祝福)`), 结合 (民事结合 → `(结合 :mod (民事))`).
- Chinese PropBank often numbers the theme or described entity ARG0. Follow the roleset exactly:
  - 知名-01: ARG0 = the famous person.
  - 入选-01: ARG0 = the one selected.
  - 成为-01: ARG0 = the theme, ARG1 = what it becomes.
  - 具有-01: ARG0 = the entity, ARG1 = what it has.
  - 满-02: ARG0 = the entity, ARG1 = the point reached. 未满15岁 → `(满-02 :ARG0 他 :ARG1 (temporal-quantity :quant 15 :unit (岁)) :polarity -)`.
  - 成长-01 takes ARG0.
- Turn adjectives and nouns with an event meaning into predicates when the lookup has them:
  - 有关-01: `(节目 :ARG0-of 有关-01 :ARG2 设计-01)`.
  - 专访-01: ARG0 = magazine, ARG1 = the person interviewed.
  - Also 价值-01, 竞赛-01, 投票-01, 心爱-01.
**Modal words**
- 须 / 必须 in a "rules of the challenge" text is its own predicate: `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`, and the subject is re-used inside the event. Document level: `(author :full-affirmative 须-01)` and `(须-01 :unspecified EVENT)`.
- These words get no node: 可, 可以, 应, 应该, 能, 不可, 不应, 会, 将.
- In the news document every event hung straight from author, including events under 认为 and 表示:
  - `(author :full-affirmative 祝福-01)` for 可以祝福.
  - `(author :full-negative 受到-01)` for 不应受到.
  - Do not build nested conceiver chains such as `(认为 :partial-negative X)`.
- 可 / 可以 + event (可得到, 可选择) in any document: no node, and `(author :neutral-affirmative EVENT)`.
**Copulas and descriptions**
- Copular 是 / 为 and appositive descriptions use `identity-91` (ARG1 the subject, ARG2 the description). Do not use have-role-91 or have-mod-91 for these. Use one identity-91 per description, joined under `and`. Example: `(person :name … :ARG1-of (identity-91 :ARG2 (名模 :mod (超级))))`.
- 是 / 视为 + a location-like phrase (婚姻是一男一女之间) → `(exist-91 :ARG1 (之间 :op1 (and :op1 (男 :quant 1) :op2 (女 :quant 1))) :ARG2 婚姻)`. Never use English `between`.
- Nominal place of origin: `(x / 人 :place (city … :place (province …)))`.
- 位于 X → `have-place-91 :ARG1 entity :ARG2 X`.
- 预算 / 时间 with an amount: `(预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity …)))`.
- …有X的预算和Y的时间完成作品 → `(have-91 :ARG1 设计师 :ARG2 (and 预算 时间) :purpose (完成-01 …))`.
- 以X为灵感 → `(为-02 :ARG0 X :ARG1 (灵感) :purpose (设计-01 …))`.
- 以X作为材料 → `(作为-01 :ARG1 X :ARG2 (材料) :purpose …)` with `:aspect state`.
- 作为 meaning "serve as" → 作为-02 (ARG0 the thing, ARG1 the role).
**Office titles: write `have-org-role-91`, not `-92`**
- The gold always writes `have-org-role-91`, with ARG1 the holder, ARG2 the organization and ARG3 the title. Write -91 even though the specification says -92. Both runs lost every title by writing -92.
- A named holder: `(person :name … :ARG1-of (have-org-role-91 :ARG2 (religious-organization :name …) :ARG3 (教宗)))`.
- If no organization is given, leave ARG2 out. Repeat the role on every later mention of the person with the title (教宗方济各 → `:ARG1-of (have-org-role-91 :ARG3 (教宗))`).
- Several titles of one person: one node with `:ARG3 (and :op1 (部长) :op2 (总主教))`.
- A title without a named person: `(总监 :ARG3-of (have-org-role-91 :ARG2 (magazine …)))`.
- Inside 任 / 现任 / 担任 / 出任 / 当选 / 聘 / 推举, the verb's ARG1 is the TITLE noun, and the title carries the role: `当选-01 :ARG0 他 :ARG1 (委员 :ARG3-of (have-org-role-91 :ARG2 (organization …)))`. Several titles in one organization share one role node: `任-01 :ARG1 (and :op1 (演奏员 :ARG3-of (h / have-org-role-91 :ARG2 org)) :op2 (指挥 :ARG3-of h))`. In that case give the role node no ARG1 holder and no :aspect.
**Event-like nouns and recorded phrases**
- Agent nouns and nominalized events are decomposed:
  - 建议人 → `(人 :ARG0-of (建议-01 …))`.
  - 提案 → `提案-01`.
  - 国歌演奏 → `演奏-01 :ARG1 国歌`.
  - 为国歌立法 → `立法-01 :affectee 国歌`.
- 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 …)))`, with `:aspect process` on both 豁免-01 and 淘汰-01.
- 机会 + content → `(机会 :ARG1-of (identity-91 :ARG2 EVENT))`.
- 为X设计 / 为X祝福 → `:affectee X`, or ARG1 if the roleset has it (祝福-01 :ARG1 伴侣).
- 不足一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`.
- 等 at the end of a list is kept as the last `:opN (x / 等)`.
**Discourse connectives**
- 但 / 但是 / 不过 → `but-91`, never `and-but`:
  - Between two clauses: ARG1 the first clause, ARG2 the 但 clause.
  - 不过 starting a sentence: `(but-91 :ARG2 MAIN-EVENT)`.
  - 虽然…但 → `but-91`, ARG1 the 虽然 clause, ARG2 the 但 clause. Do not use have-concession-91.
- 而 contrasting two clauses, and 但…却 between two parallel statements (X 不是罪，但 Y 却是) → `contrast-91` (ARG1, ARG2).
- 例如 at the start of a sentence → `(have-example-91 :ARG2 MAIN-EVENT)` as root.
- 先后 / 之后 / 并 / 从此 / 结果 / "X, then Y" → `consecutive`. In biographies, successive life events joined by commas also take it: 当选…，从此进入…，并于2013年连任; 通过体检，并…考入; 提出提案，成为…. "After X, Y" as a whole sentence (考入…之后，才开始学习) → `(consecutive :op1 X :op2 Y)`. Use `and` only for simultaneous or unordered items, or a plain list.
- Adverbs are `:mod` nodes on their own event: 却, 同样, 都, 也, 曾, 才, 仍然, 通常, 不仅, 分别, 一度, 全面, 连续, 只能. 一直 → `:temporal (一直)`.
- 或 alternatives → `or`.
**Causes and reasons**
- 因为 X: the news gold used `:cause X`. In biographies, 因 / 因为 / 由于 take `:reason X`. 因X而Y as the whole sentence is the root `(have-reason-91 :ARG1 Y :ARG2 X)`: 因曾担任…而知名 → `have-reason-91 :ARG1 知名-01 :ARG2 担任-01`.
- 由于 / 鉴于…的关系 / 凭借 → `:reason` or `have-reason-91` (ARG1 result, ARG2 reason), as the biography gold did. 凭借 is its own event: `:reason (凭借-01 :ARG0 他 :ARG1 …)`.
- 受地震影响而封闭 → `:cause (影响-01 :ARG0 地震)`.
- 为此 → `:reason (thing :refer-person 3rd :refer-number singular)`.
- 通过 X 来 Y → `Y :manner X`.
**Temporal and locative words**
- The Chinese word itself is the concept, with `:op1`. Do not use English `after`/`before`/`between`/`now`:
  - X后 → `:temporal (后 :op1 X)`.
- X时 / 在X时, where X is a clause: put the event straight under `:temporal` (发表文章时 → `:temporal (发表-01 …)`). Use `(时 :op1 X)` only when X is a noun.
  - X期间 → `(期间 :op1 X)`.
  - X之间 → `(之间 :op1 X)`.
  - 截至DATE → `(截至 :op1 date-entity)`.
  - 由X起 → `:range (起 :op1 X)`.
  - 会上 → `(上 :op1 (会))`.
  - 1968年底 → `(底 :part-of (date-entity :year 1968))`.
  - 1990年至2011年间 → `:duration (between :op1 … :op2 …)`.
- These all become `:place`:
  - 根据这份声明 → `:place (声明 :mod (这份))`.
  - 在逐案的基础上 → `:place (基础 :mod (逐案))`.
  - 道德上的完美 → `(完美 :place (道德))`.
  - 本次挑战 at the start of a sentence → `:place (挑战 :mod (本次))`.
- A date on an event: `:temporal (date-entity …)`. Clock time: `:time "7h58m09s"` inside the date-entity.
**有 / 没有**
- Locative or thetic existence (只有8个名额; 国歌中有…; 立场有了一定的缓和 → `exist-91 :ARG1 立场 :ARG2 (缓和 :mod (一定))`) → `exist-91` (ARG1 location or domain, ARG2 theme).
- Possession → `have-91`.
**Aspect, as the gold uses it**
- Single completed or planned one-off events → `performance`. The gold almost never uses `activity`.
  - Examples: 学习, 设计, 获得, 演出, 选出, 穿, 祝福-01, 批准, 宣布, 决定, 接受, 改变, 进入.
- Holding a post, identity-91, exist-91, have-91, 须-01, 具有, 成为, 受到, 视, 表明, and negated rules (不应进行 / 不可出现) → `state`.
- An institution stating its position (表示 / 指出 / 教导) is often `state`.
- Repeated actions over years (一直试图吸引) and general permissions or rules (神父可被允许祝福) → `habitual`.
**Document-level temporal (spec reading: B relative to A)**
- A past event is `(document-creation-time :before EVENT)`. Never write `(document-creation-time :after EVENT)`.
- A date and its event: `(date :overlap event)`. Do not use `:contained`.
- Chain the events of a sentence to its main event, mostly with `:overlap`. Each sentence anchors its main event to DCT.
**Document-level modal**
- Write `(root :modal author)` once. Each event gets `(author :full-affirmative X)`, or `:full-negative` when negated (不 / 不应 / 不能 / 没有), including reported content.
**Coref**
- Chain repeated mentions with `:same-entity` (or `:same-event`), earlier to later:
  - the main person, the show / 本季, the magazine, the companies, the city;
  - 梵蒂冈, 文件 / 声明, 神父, 上帝, 教会;
  - repeated events (祝福 sentence to sentence).
- Never write a self-loop.
- 是 + titles, or titles in apposition: `(identity-91 :ARG1 他 :ARG2 (and :op1 (委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization …))) :op2 (主席 :ARG3-of (have-org-role-91 :ARG2 …))))`, with `:aspect state` on the identity-91. Never make have-org-role-91 the clause predicate. 是X大学的兼职教授 → `identity-91 :ARG2 (教授 :mod (兼职) :place (大学 …))`.
- Look up the verb exactly as written and never swap in a synonym. The gold wrote 到-01 (not 前往), 分配-01 (ARG1 the task, ARG2 the person; not 分), 放到-01, 自办-01 (not 创办), 现任-01, 出任-01, 连任-01, 评为-01 (for 获评为), 带队-01, 招生-01, 虚报-01, 参政-01, 表决-01, 空缺-01, 体检-01, 咳嗽-01, 了解-02, 摸索-02 and 脱颖而出-01. Other numbers it used: 呼吁-01 (ARG2 = the action, not -02), 认为-02, 评价-02; 称 = "say/claim" (称 "…") → 称-02 (ARG0 speaker, ARG1 content); 称-01 only for naming (ARG2 = the name).
- Causative 让 is its own predicate `让-02` (ARG1 the person made to act, ARG2 the event). 让他再次体检的通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 :ARG1 他)))`. 呼吁要让更多孩子喜欢管乐 → `(呼吁-01 :ARG2 (让-02 :ARG1 孩子 :ARG2 喜欢-01))`.
- 必须 / 理应 in reported reasoning are predicates with the event as ARG0: `(必须-01 :ARG0 (立法-01 :purpose 保护-01))`, `(理应-00 :ARG0 (受到-01 …))`. A chain 是…，理应…，所以必须… becomes nested have-reason-91: ARG1 the conclusion, ARG2 the reason.
- A modifier naming the subject matter of a noun is `:topic`: 工程兵 → `(兵 :topic (工程))`, 语录歌 → `(歌 :topic (语录))`, 乐评界 → `(界 :topic (乐评))`, 庆典活动 → `(活动 :topic (庆典))`, 音乐比赛 → `(比赛 :topic (音乐))`, 中国故事 → `(故事 :topic (country :name …))`. A negated adjective is split: 不尊重 → `(尊重 :polarity -)`.
- A quoted event or honour title is a named entity whose words are all name ops: “中国首届非职业优秀管乐团队展演” → `show` with 首届 kept inside the name; “第四届北京十大杰出青年” → `award` named 北京 十大 杰出 青年, with `:ord` for 第四届. More types: 国务院 → `government-organization`; 音乐周报 → `magazine`; 解放军总政治部 → `(政治部 :mod (总) :part (armed-organization :name "解放军"))`. 首任主席 → `(主席 :mod (首任))`, not an ordinal.
- Keep lexicalized compounds as ONE node; do not split off 者/本/各: 优胜者 → `(优胜者)` (两位优胜设计师 → `(优胜者 :quant 2 :unit (位))`), 本季, 本集, 各季 (以往各季 → `(各季 :temporal (以往))`), 生死战, 侍应服, 球童服, 国家级. Only split true X+Y phrases (同性恋者 is an exception, not a model).
- 本季有N位设计师争取X (有 + subject of a following verb) is not exist-91: the verb is the root, `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :ARG1 头衔 :temporal (本季))`.
- 并 / 而…并 joining rules or facts in a programme description (节目组并事先分为两队; 本次挑战并会采用…) → `and`, with `:mod (并)` on that event. Keep `consecutive` for narrative life events and 结果 clauses (结果 → also `:mod (结果)`).
- 设计 meaning a designer's work (优胜设计, 其设计, 心爱设计) → `(设计-01 :ARG0 designer :mod (优胜))`, not the noun 设计 with :possessor.
- 本次挑战的材料 / 本次挑战的X → `(X :place (挑战 :mod (本次)))`, not :possessor or :mod.
- More `:topic` cases: 缝纫助手 → `(助手 :topic (缝纫))`, 时尚编辑 → `(编辑 :topic (时尚))`, 秋装系列 → `(系列 :topic (秋装))`, 香水发布会 → `(发布会 :topic (香水))`, 毕业晚会礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`.
- A generic head word written right after a name stays as the last name op: 美丽佳人杂志 → `magazine :name (name :op1 "美丽" :op2 "佳人" :op3 "杂志")`; Lexus GS 汽车 → op3 "汽车"; 恒春地震 → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`. Types: 公路 names → `road`; 台铁北回线 → `railway-line`; 中央气象署 → `government-organization`; 美术馆 → `museum`.
- Magnitude 7.2级 → `(seismic-quantity :quant 7.2 :unit (级))`; 15.5千米 → `(distance-quantity :quant 15.5 :unit (千米))`. 位于 is ALWAYS `have-place-91` (ARG1 entity, ARG2 location), never 位于-01.
- Run 2 again wrote -00 for 停驶, 封闭, 失联, 散落 and 外宿. Write 停驶-01, 封闭-01, 失联-01, 散落-01 and 外宿-01: the gold uses -01 even where the lookup is empty.
- A recap of a broadcast TV season (challenge rules, budgets, prizes, 须 / 会 statements) is past: anchor every sentence's main event as `(document-creation-time :before EVENT)`, never :overlap.

## Edits so far (most recent last)

- applied modify: The gold put the event directly under :temporal in three sentences; the runs added a 时 node.
- applied add: The runs dropped 必须 and 理应, and flattened the reasoning.
- applied add: The gold used :topic and split negation where the runs used :mod or one compound node.
- applied add: The runs decomposed quoted titles and mistyped several organizations.
- applied add: Runs split 优胜者/本季/本集 that the gold keeps whole
- applied add: Both runs built exist-91 where gold has the verb as predicate
- applied modify: Gold used 进行-04 for intransitive 进行; note forbade it
- applied modify: Run 1 gave events under 可 full-affirmative; gold neutral in programme text too
- applied add: Runs used consecutive where gold used and + :mod 并
- applied add: Gold uses 设计-01 with ARG0 for design works
- applied modify: Runs wrote quant 5 unit 万美元; gold converts Chinese-numeral amounts
- applied add: Runs used :possessor/:mod for 材料 of the challenge
- applied modify: Gold aspect process for exemption/elimination, runs used performance/state
- applied modify: Both runs used performance; gold state
- applied add: Runs used :mod where gold used :topic
- applied add: Runs dropped generic heads from names and mistyped roads/agencies
- applied add: Runs used bare nouns for quantities and 位于-01 despite the notes
- applied add: Repeated -00 senses where gold uses -01
- applied modify: Runs used 称-01 for reported speech; gold and PropBank use 称-02
- applied add: Run 2 anchored programme rules with DCT :overlap; gold :before

The practice material is given to you in 3 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 4 (zh-t0014)

The document, one sentence per line: the sentence number, a tab, its words.

1	天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。
2	不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手势 。
3	教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。
4	梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的 一部分 ， 也 不 应 与 民事 结合 或 婚礼 联系 起来 。
5	教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在 各种 情况 下 可能 通过 简单 的 祝福 寻求 上帝 帮助 的 人 。 ”
6	梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出 决定 。
7	梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。
8	教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 仍然 坚定 。
9	根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。
10	梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。
11	在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然 天主教堂 没有 改变 其 基本 立场 ， 但 这 表明 天主教堂 在 这个 问题 上 的 立场 有 了 一定 的 缓和 。
12	方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。
13	例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1x / and
    :op1 (s1p / 批准-01
        :ARG0 (s1a / individual-person
            :name (s1n / name :op1 "方济各")
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s1o / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1rn / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1b / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1u / 结合
                :mod (s1q / 伴侣
                    :mod (s1m / 同性)))
            :aspect habitual)
        :aspect performance)
    :op2 (s1c / 认为-01
        :ARG0 s1a
        :ARG1 (s1d / 受到-01
            :ARG0 (s1i / implicit-argument)
            :ARG1 (s1k / 考究
                :mod (s1w / 道德))
            :polarity -
            :temporal (s1t / 时
                :op1 (s1g / 获得-01
                    :ARG0 s1i
                    :ARG1 (s1e / and
                        :op1 (s1f / 恩典
                            :possessor (s1h / 上帝))
                        :op2 (s1l / 慈爱))
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2r / 重申-01
        :ARG0 (s2f / individual-person
            :name (s2n / name :op1 "方济各")
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s2a / and
            :op1 (s2c / contrast-91
                :ARG1 (s2e / exist-91
                    :ARG1 (s2z / 之间
                        :op1 (s2d / and
                            :op1 (s2m / 男 :quant 1)
                            :op2 (s2w / 女 :quant 1)))
                    :ARG2 (s2h / 婚姻)
                    :mod (s2y / 只能)
                    :aspect state)
                :ARG2 (s2j / 进行-01
                    :ARG0 (s2s / 仪式
                        :mod (s2k / 祝福))
                    :companion (s2u / 结合
                        :mod (s2v / 民事))
                    :temporal (s2t / 同时)
                    :polarity -
                    :aspect state))
            :op2 (s2o / 出现-01
                :ARG1 (s2x / and
                    :op1 (s2fu / 服饰
                        :mod (s2l / 婚礼))
                    :op2 (s2g / 手势))
                :polarity -
                :mod (s2q / 亦)
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3x / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3f / individual-person
            :name (s3n / name :op1 "方济各")
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s3o / have-org-role-91
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3p / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3b / 祝福-01
                :ARG0 s3s
                :ARG1 (s3q / 伴侣
                    :mod (s3m / 同性))
                :place (s3c / 情况
                    :mod (s3k / 某些))
                :aspect habitual)
            :aspect habitual)
        :aspect performance)
    :op2 (s3h / 具有-01
        :ARG0 (s3z / 这)
        :ARG1 (s3y / 意义
            :mod (s3w / 重要)
            :affectee (s3sh / 社区
                :mod (s3t / 同性恋)
                :place (s3ch / 天主教会
                    :place (s3r / 罗马))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4s / 表示-01
    :ARG0 (s4v / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b2 / but-91
        :ARG1 (s4p / 允许-01
            :ARG1 (s4sh / 神父)
            :ARG2 (s4b / 祝福-01
                :ARG0 s4sh
                :ARG1 (s4a / and
                    :op1 (s4q / 伴侣
                        :mod (s4m / 同性))
                    :op2 (s4q2 / 伴侣
                        :mod (s4t / 传统
                            :polarity -)))
                :place (s4c / 情况
                    :mod (s4k / 某些))
                :aspect habitual)
            :aspect habitual)
        :ARG2 (s4x / and
            :op1 (s4e / 成为-01
                :ARG0 (s4z / 这)
                :ARG1 (s4pt / 部分
                    :quant 1
                    :part-of (s4r / 仪式
                        :mod (s4j / 教堂)
                        :mod (s4f / 正式)))
                :polarity -
                :aspect state)
            :op2 (s4l / 联系-02
                :ARG0 s4z
                :ARG1 (s4o / or
                    :op1 (s4u / 结合
                        :mod (s4v2 / 民事))
                    :op2 (s4w / 婚礼))
                :polarity -
                :mod (s4y / 也)
                :aspect state)))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5x / and
    :op1 (s5p / 批准-01
        :ARG0 (s5f / individual-person
            :name (s5n / name :op1 "方济各")
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s5o / have-org-role-91
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5d / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5fa / 发布-01
                :ARG0 (s5v / country
                    :name (s5vn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5de / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5a / 宣布-01
        :ARG0 s5f
        :ARG1 (s5c / 变化
            :mod (s5th / 这一))
        :aspect performance)
    :op3 (s5q / implicit-predicate
        :ARG0 s5d
        :ARG1 (s5y / and
            :op1 (s5b / 阻止-02
                :ARG0 (s5r / 人们)
                :ARG1 (s5h / 教会)
                :ARG2 (s5t / 接触-01
                    :ARG0 (s5aa / and
                        :op1 s5h
                        :op2 (s5ps / 人
                            :ARG0-of (s5s / 寻求-01
                                :ARG1 (s5hh / 帮助-01
                                    :ARG0 (s5g / 上帝))
                                :manner (s5m / 祝福
                                    :mod (s5i / 简单))
                                :place (s5c2 / 情况
                                    :mod (s5k2 / 各种))
                                :aspect habitual)))
                    :aspect performance)
                :polarity -
                :aspect state)
            :op2 (s5k / 禁止-01
                :ARG0 s5r
                :ARG1 s5t
                :polarity -
                :aspect state))))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6s / 表示-01
        :ARG0 (s6v / country
            :name (s6vn / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6z / 这)
            :ARG1 (s6bz / 标志
                :mod (s6a / and
                    :op1 (s6w / 欢迎-01
                        :ARG0 (s6g / 上帝)
                        :ARG1 (s6r / 人
                            :quant (s6q / 所有))
                        :aspect state)
                    :op2 (s6j / 接纳-01
                        :ARG0 (s6t / 天主)
                        :ARG1 s6r
                        :aspect state)))
            :aspect state)
        :aspect state)
    :ARG2 (s6zh / 指出-01
        :ARG0 (s6d / 文件
            :mod (s6gx / 该))
        :ARG1 (s6m / 须-01
            :ARG0 (s6sh / 神父)
            :ARG1 (s6de / 决定-01
                :ARG0 s6sh
                :place (s6k / 基础
                    :mod (s6ze / 逐案))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7s / 表示-01
    :ARG0 (s7v / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7sh / 视-01
        :ARG0 s7v
        :ARG1 (s7e / exist-91
            :ARG1 (s7z / 之间
                :op1 (s7a / and
                    :op1 (s7m / 男 :quant 1)
                    :op2 (s7w / 女 :quant 1)))
            :ARG2 (s7h / 婚姻)
            :aspect state)
        :mod (s7r / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8s / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8o / have-org-role-91
            :ARG2 (s8or / organization
                :name (s8on / name :op1 "教义部"))
            :ARG3 (s8a / and
                :op1 (s8b / 部长)
                :op2 (s8c / 总主教)))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8f / individual-person
                :name (s8fn / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8j / 坚定-01
        :ARG1 (s8d / 声明
            :mod (s8x / 新))
        :place (s8t / 教义
            :mod (s8ch / 传统)
            :topic (s8h / 婚姻)
            :possessor (s8k / 教会))
        :mod (s8r / 仍然)
        :aspect state)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9r / 要求-02
    :ARG1 (s9p / 人
        :mod (s9t / 那些)
        :ARG0-of (s9a / 接受-01
            :ARG1 (s9z / 祝福-01)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9p
        :ARG1 (s9x / and
            :op1 (s9w / 完美
                :place (s9m / 道德))
            :op2 (s9i / implicit-predicate
                :ARG1 (s9f / 分析
                    :mod (s9c / 彻底)
                    :mod (s9m2 / 道德))))
        :aspect performance)
    :polarity -
    :place (s9s / 声明
        :mod (s9h / 这份))
    :temporal (s9e / 事先)
    :aspect state)

# ::snt 10
# sentence level graph:
(s10s / 表示-01
    :ARG0 (s10v / country
        :name (s10n / name :op1 "梵蒂冈"))
    :ARG1 (s10b / 祝福-01
        :ARG0 (s10sh / 神父)
        :ARG1 (s10h / 婚姻
            :mod (s10m / 同性))
        :polarity -
        :cause (s10c / 祝福-01
            :ARG0 (s10g / 上帝)
            :ARG1 (s10z / 罪恶)
            :polarity -
            :aspect habitual)
        :aspect habitual)
    :temporal (s10de / date-entity :year 2021)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :snt1 (s11x / and
        :op1 (s11i / identity-91
            :ARG1 (s11b / 祝福-01
                :aspect habitual)
            :ARG2 (s11r / 仪式
                :quant 1
                :unit (s11u / 种)
                :mod (s11l / 礼拜)
                :mod (s11o / or
                    :op1 (s11p / 祈祷)
                    :op2 (s11q2 / 祈求)))
            :place (s11t / 天主教堂)
            :aspect state)
        :op2 (s11e / 执行-01
            :ARG0 (s11sh / 神父)
            :ARG1 s11b
            :frequency (s11f / 通常)
            :aspect habitual)
        :op3 (s11q / 请求-01
            :ARG0 s11sh
            :ARG1 (s11g / 上帝)
            :ARG2 (s11bs / 表示-01
                :ARG0 s11g
                :ARG1 (s11rc / 仁慈)
                :ARG2 (s11or / or
                    :op1 (s11pe / 人
                        :ARG1-of (s11bl / 祝福-01
                            :aspect performance))
                    :op2 (s11pl / 人民))
                :aspect habitual)
            :aspect habitual))
    :snt2 (s11b2 / but-91
        :ARG1 (s11c / 改变-01
            :ARG0 (s11t2 / 天主教堂)
            :ARG1 (s11st / 立场
                :mod (s11j / 基本)
                :possessor s11t2)
            :polarity -
            :aspect performance)
        :ARG2 (s11m / 表明-01
            :ARG2 (s11z / 这)
            :ARG1 (s11ex / exist-91
                :ARG1 (s11st2 / 立场
                    :possessor (s11t3 / 天主教堂)
                    :place (s11pr / 问题
                        :mod (s11zg / 这个)))
                :ARG2 (s11hz / 缓和
                    :mod (s11yd / 一定))
                :aspect state)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12x / and
    :snt1 (s12e / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各")
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s12o / have-org-role-91
            :ARG1 s12p
            :ARG3 (s12j / 教宗))
        :temporal (s12de / date-entity :year 2013)
        :aspect performance)
    :snt2 (s12t / 试图-01
        :ARG0 (s12h / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s12a / 吸引-01
            :ARG0 s12h
            :ARG1 (s12g / 群体
                :mod (s12xg / 性
                    :mod (s12sh / 少数)))
            :manner (s12c / 改变-01
                :ARG0 s12h
                :ARG1 (s12d / 教义
                    :mod (s12m / 道德)
                    :mod (s12k / 某些))
                :aspect performance)
            :purpose (s12i / 进入-01
                :ARG0 s12g
                :ARG1 (s12ch / 教会)
                :aspect performance)
            :aspect habitual)
        :temporal (s12y / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13e / have-example-91
    :ARG2 (s13t / 教导-01
        :ARG0 (s13ch / 教会)
        :ARG2 (s13c / contrast-91
            :ARG1 (s13i1 / identity-91
                :ARG1 (s13a / and
                    :op1 (s13z / 者
                        :mod (s13h / 同性恋))
                    :op2 (s13x / 吸引
                        :mod (s13m / 同性)))
                :ARG2 (s13s / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i2 / identity-91
                :ARG1 (s13p / 性行为
                    :mod (s13m2 / 同性))
                :ARG2 s13s
                :mod (s13q / 却)
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (s1p :overlap s1c)
               (s1c :overlap s1d)
               (s1d :overlap s1g)
               (s1p :after s1b)
               (document-creation-time :before s2r)
               (s2r :overlap s2e)
               (s2r :overlap s2j)
               (s2r :overlap s2o)
               (document-creation-time :before s3a)
               (s3a :overlap s3p)
               (s3p :overlap s3b)
               (s3a :overlap s3h)
               (document-creation-time :before s4s)
               (s4s :overlap s4p)
               (s4p :overlap s4b)
               (s4s :overlap s4e)
               (s4s :overlap s4l)
               (document-creation-time :before s5p)
               (s5p :overlap s5fa)
               (s5p :overlap s5a)
               (s5a :overlap s5q)
               (s5q :overlap s5b)
               (s5q :overlap s5k)
               (s5b :overlap s5t)
               (s5t :overlap s5s)
               (s5de :overlap s5p)
               (document-creation-time :before s6s)
               (s6s :overlap s6c)
               (s6c :overlap s6w)
               (s6c :overlap s6j)
               (s6s :overlap s6zh)
               (s6zh :overlap s6m)
               (s6m :after s6de)
               (document-creation-time :before s7s)
               (s7s :overlap s7sh)
               (s7sh :overlap s7e)
               (document-creation-time :before s8s)
               (s8s :overlap s8j)
               (document-creation-time :overlap s9r)
               (s9r :after s9d)
               (s9a :before s9d)
               (document-creation-time :after s10de)
               (s10de :overlap s10s)
               (s10s :overlap s10b)
               (s10b :overlap s10c)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11e)
               (s11e :overlap s11q)
               (s11q :overlap s11bs)
               (s11bs :before s11bl)
               (document-creation-time :overlap s11b2)
               (s11c :overlap s11m)
               (s11m :overlap s11ex)
               (s12de :before document-creation-time)
               (s12de :overlap s12e)
               (document-creation-time :before s12t)
               (s12t :overlap s12a)
               (s12a :overlap s12c)
               (s12a :overlap s12i)
               (document-creation-time :overlap s13t)
               (s13t :overlap s13i1)
               (s13t :overlap s13i2))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1b)
            (author :full-affirmative s1c)
            (author :full-negative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s2r)
            (author :full-affirmative s2e)
            (author :full-negative s2j)
            (author :full-negative s2o)
            (author :full-affirmative s3a)
            (author :full-affirmative s3p)
            (author :full-affirmative s3b)
            (author :full-affirmative s3h)
            (author :full-affirmative s4s)
            (author :full-affirmative s4p)
            (author :full-affirmative s4b)
            (author :full-negative s4e)
            (author :full-negative s4l)
            (author :full-affirmative s5p)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5a)
            (author :full-affirmative s5q)
            (author :full-negative s5b)
            (author :full-negative s5k)
            (author :full-affirmative s5t)
            (author :full-affirmative s5s)
            (author :full-affirmative s6s)
            (author :full-affirmative s6c)
            (author :full-affirmative s6w)
            (author :full-affirmative s6j)
            (author :full-affirmative s6zh)
            (author :full-affirmative s6m)
            (s6m :unspecified s6de)
            (author :full-affirmative s7s)
            (author :full-affirmative s7sh)
            (author :full-affirmative s7e)
            (author :full-affirmative s8s)
            (author :full-affirmative s8j)
            (author :full-negative s9r)
            (author :full-affirmative s9a)
            (author :full-affirmative s9d)
            (author :full-affirmative s9i)
            (author :full-affirmative s10s)
            (author :full-negative s10b)
            (author :full-negative s10c)
            (author :full-affirmative s11i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11q)
            (author :full-affirmative s11bs)
            (author :full-affirmative s11bl)
            (author :full-negative s11c)
            (author :full-affirmative s11m)
            (author :full-affirmative s11ex)
            (author :full-affirmative s12e)
            (author :full-affirmative s12t)
            (author :full-affirmative s12a)
            (author :full-affirmative s12c)
            (author :full-affirmative s12i)
            (author :full-affirmative s13t)
            (author :full-negative s13i1)
            (author :full-affirmative s13i2))
    :coref ((s1a :same-entity s2f)
            (s2f :same-entity s3f)
            (s3f :same-entity s5f)
            (s5f :same-entity s12p)
            (s12p :same-entity s12h)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1s :same-entity s3s)
            (s3s :same-entity s4sh)
            (s4sh :same-entity s6sh)
            (s6sh :same-entity s10sh)
            (s10sh :same-entity s11sh)
            (s1h :same-entity s5g)
            (s5g :same-entity s6g)
            (s6g :same-entity s10g)
            (s10g :same-entity s11g)
            (s5d :same-entity s6d)
            (s1b :same-event s3b)
            (s3b :same-event s4b)
            (s4b :same-event s10b)
            (s10b :same-event s11b)
            (s2h :same-entity s7h)
            (s5h :same-entity s8k)
            (s8k :same-entity s12ch)
            (s12ch :same-entity s13ch)
            (s11t :same-entity s11t2)
            (s11t2 :same-entity s11t3)
            (s5s :same-event s5s)))

Wait — correction: the last coref triple in the block above, `(s5s :same-event s5s)`, is a self-loop, and I shouldn't have written it. Drop it. The coref block should end at `(s11t2 :same-entity s11t3)`.

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1p2 / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1b / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1j2 / 结合
                :mod (s1b2 / 伴侣
                    :mod (s1t / 同性)))
            :aspect habitual)
        :aspect performance)
    :op2 (s1c / 认为-01
        :ARG0 s1p
        :ARG1 (s1e / 受到-01
            :ARG0 (s1i / implicit-argument)
            :ARG1 (s1k / 考究
                :mod (s1d / 道德))
            :polarity -
            :temporal (s1w / 时
                :op1 (s1g / 获得-01
                    :ARG0 s1i
                    :ARG1 (s1a2 / and
                        :op1 (s1en / 恩典
                            :possessor (s1god / 上帝))
                        :op2 (s1ci / 慈爱))
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2c / 重申-01
        :ARG0 (s2p / individual-person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2a / and
            :op1 (s2k / contrast-91
                :ARG1 (s2e / exist-91
                    :ARG1 (s2z / 之间
                        :op1 (s2a2 / and
                            :op1 (s2m / 男 :quant 1)
                            :op2 (s2f / 女 :quant 1)))
                    :ARG2 (s2h2 / 婚姻)
                    :mod (s2o / 只能)
                    :aspect state)
                :ARG2 (s2g / 进行-01
                    :ARG1 (s2r / 仪式
                        :mod (s2s / 祝福))
                    :temporal (s2t / 同时
                        :op1 (s2u / 结合
                            :mod (s2v / 民事)))
                    :polarity -
                    :aspect state))
            :op2 (s2x / 出现-01
                :ARG1 (s2y / and
                    :op1 (s2w / 服饰
                        :mod (s2q / 婚礼))
                    :op2 (s2d / 手势))
                :polarity -
                :mod (s2i / 亦)
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3b / 祝福-01
                :ARG0 s3s
                :ARG1 (s3b2 / 伴侣
                    :mod (s3t / 同性))
                :place (s3q / 情况
                    :mod (s3m / 某些))
                :aspect habitual)
            :aspect habitual)
        :aspect performance)
    :op2 (s3c / 具有-01
        :ARG0 (s3d / 这)
        :ARG1 (s3e / 意义
            :mod (s3f / 重要)
            :affectee (s3g / 社区
                :mod (s3i / 同性恋)
                :place (s3k / 天主教会
                    :place (s3l / 罗马))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4v / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4s / 神父)
            :ARG2 (s4w / 祝福-01
                :ARG0 s4s
                :ARG1 (s4a / and
                    :op1 (s4p / 伴侣
                        :mod (s4t / 同性))
                    :op2 (s4p2 / 伴侣
                        :mod (s4u / 传统
                            :polarity -)))
                :place (s4q / 情况
                    :mod (s4m / 某些))
                :aspect habitual)
            :aspect habitual)
        :ARG2 (s4c / and
            :op1 (s4d / 成为-01
                :ARG0 (s4e / 这)
                :ARG1 (s4f / 一部分
                    :part-of (s4g / 仪式
                        :mod (s4h / 正式)
                        :mod (s4i / 教堂)))
                :polarity -
                :aspect state)
            :op2 (s4j / 联系-02
                :ARG0 s4e
                :ARG1 (s4k / or
                    :op1 (s4l / 结合
                        :mod (s4r / 民事))
                    :op2 (s4z / 婚礼))
                :polarity -
                :mod (s4o / 也)
                :aspect state)))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5d / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5f / 发布-01
                :ARG0 (s5v / country
                    :name (s5n2 / name :op1 "梵蒂冈"))))
        :temporal (s5t / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5c / 宣布-01
        :ARG0 s5d
        :ARG1 (s5e / 变化
            :mod (s5g / 这一))
        :quote-of (s5o / or
            :op1 (s5q / 阻止-01
                :ARG0 (s5r / 人们)
                :ARG1 (s5s / 接触-01
                    :ARG0 (s5k / 教会)
                    :ARG0 (s5m / 人
                        :ARG0-of (s5n3 / 寻求-01
                            :ARG1 (s5w / 帮助
                                :possessor (s5x / 上帝))
                            :manner (s5y / 祝福
                                :mod (s5z / 简单))
                            :place (s5q2 / 情况
                                :mod (s5g2 / 各种))
                            :aspect habitual))
                    :aspect habitual)
                :polarity -
                :aspect state)
            :op2 (s5i / 禁止-01
                :ARG0 s5r
                :ARG1 s5s
                :polarity -
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 表示-01
    :ARG0 (s6v / country
        :name (s6n / name :op1 "梵蒂冈"))
    :ARG1 (s6b / but-91
        :ARG1 (s6c / 成为-01
            :ARG0 (s6d / 这)
            :ARG1 (s6e / 标志
                :mod (s6f / and
                    :op1 (s6g / 欢迎-01
                        :ARG0 (s6h / 上帝)
                        :ARG1 (s6i / 人
                            :quant (s6j / 所有))
                        :aspect state)
                    :op2 (s6k / 接纳-01
                        :ARG0 (s6l / 天主)
                        :ARG1 s6i
                        :aspect state)))
            :aspect state)
        :ARG2 (s6m / 指出-01
            :ARG0 (s6n2 / 文件
                :mod (s6o / 该))
            :ARG1 (s6p / 决定-01
                :ARG0 (s6q / 神父)
                :place (s6r / 基础
                    :mod (s6s / 逐案))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7v / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7a / 视-01
        :ARG0 (s7i / implicit-argument)
        :ARG1 (s7e / exist-91
            :ARG1 (s7z / 之间
                :op1 (s7a2 / and
                    :op1 (s7m / 男 :quant 1)
                    :op2 (s7f / 女 :quant 1)))
            :ARG2 (s7h / 婚姻)
            :aspect state)
        :mod (s7o / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name :op1 "教义部"))
            :ARG3 (s8a / and
                :op1 (s8b / 部长)
                :op2 (s8c / 总主教)))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / individual-person
                :name (s8n3 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8d / 坚定-01
        :ARG0 (s8e / 声明
            :mod (s8f / 新))
        :place (s8g / 方面
            :mod (s8j / 教义
                :mod (s8k / 传统)
                :possessor (s8l / 教会)
                :topic (s8m / 婚姻)))
        :mod (s8r / 仍然)
        :aspect state)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9x / 要求-02
    :ARG0 (s9i / implicit-argument)
    :ARG1 (s9p / 人
        :mod (s9t / 那些)
        :ARG0-of (s9a / 接受-01
            :ARG1 (s9b / 祝福)
            :aspect performance))
    :ARG2 (s9c / and
        :op1 (s9d / 达到-01
            :ARG0 s9p
            :ARG1 (s9e / 完美
                :place (s9f / 道德))
            :temporal (s9g / 事先)
            :aspect performance)
        :op2 (s9h / implicit-predicate
            :ARG0 s9p
            :ARG1 (s9j / 分析
                :mod (s9k / 彻底)
                :mod (s9l / 道德))
            :aspect performance))
    :place (s9m / 声明
        :mod (s9n / 这份))
    :polarity -
    :aspect state)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10v / country
        :name (s10n / name :op1 "梵蒂冈"))
    :ARG1 (s10b / 祝福-01
        :ARG0 (s10s / 神父)
        :ARG1 (s10m / 婚姻
            :mod (s10t / 同性))
        :polarity -
        :cause (s10c / 祝福-01
            :ARG0 (s10g / 上帝)
            :ARG1 (s10z / 罪恶)
            :polarity -
            :aspect state)
        :aspect state)
    :temporal (s10d / date-entity :year 2021)
    :aspect state)

# ::snt 11
# sentence level graph:
(s11a / and
    :snt1 (s11b / and
        :op1 (s11c / identity-91
            :ARG1 (s11d / 祝福)
            :ARG2 (s11e / 仪式
                :quant 1
                :unit (s11f / 种)
                :mod (s11g / 礼拜)
                :mod (s11h / or
                    :op1 (s11i / 祈祷)
                    :op2 (s11j / 祈求-01)))
            :place (s11k / 教堂
                :mod (s11l / 天主))
            :aspect state)
        :op2 (s11m / 执行-01
            :ARG0 (s11n / 神父)
            :ARG1 s11d
            :mod (s11o / 通常)
            :aspect habitual)
        :op3 (s11p / 请求-01
            :ARG0 s11n
            :ARG1 (s11q / 上帝)
            :ARG2 (s11r / 表示-01
                :ARG0 s11q
                :ARG1 (s11s / 仁慈)
                :ARG2 (s11t / or
                    :op1 (s11u / 人
                        :ARG1-of (s11v / 祝福-01
                            :aspect performance))
                    :op2 (s11w / 人民))
                :aspect performance)
            :aspect habitual))
    :snt2 (s11x / but-91
        :ARG1 (s11y / 改变-01
            :ARG0 (s11z / 教堂
                :mod (s11z1 / 天主))
            :ARG1 (s11a2 / 立场
                :possessor s11z
                :mod (s11b2 / 基本))
            :polarity -
            :aspect performance)
        :ARG2 (s11c2 / 表明-01
            :ARG0 (s11d2 / 这)
            :ARG1 (s11e2 / exist-91
                :ARG1 (s11f2 / 立场
                    :possessor (s11g2 / 教堂
                        :mod (s11h2 / 天主)))
                :ARG2 (s11i2 / 缓和
                    :mod (s11j2 / 一定))
                :place (s11k2 / 问题
                    :mod (s11l2 / 这个))
                :aspect state)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12c / 试图-01
        :ARG0 (s12h / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s12e / 吸引-02
            :ARG0 s12h
            :ARG1 (s12f / 群体
                :mod (s12g / 性
                    :mod (s12i / 少数)))
            :ARG2 (s12k / 进入-01
                :ARG0 s12f
                :ARG1 (s12l / 教会)
                :aspect performance)
            :manner (s12m / 改变-01
                :ARG0 s12h
                :ARG1 (s12o / 教义
                    :mod (s12q / 道德)
                    :mod (s12s / 某些))
                :aspect performance)
            :aspect habitual)
        :temporal (s12r / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13e / have-example-91
    :ARG2 (s13t / 教导-01
        :ARG0 (s13c / 教会)
        :ARG2 (s13k / contrast-91
            :ARG1 (s13i / identity-91
                :ARG1 (s13a / and
                    :op1 (s13z / 者
                        :mod (s13h / 同性恋))
                    :op2 (s13x / 吸引
                        :mod (s13y / 同性)))
                :ARG2 (s13r / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13j / identity-91
                :ARG1 (s13b / 行为
                    :mod (s13g / 性)
                    :mod (s13u / 同性))
                :ARG2 (s13r2 / 罪)
                :mod (s13v / 却)
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p2)
               (s1p2 :overlap s1b)
               (s1p2 :overlap s1c)
               (s1c :overlap s1e)
               (s1e :overlap s1g)
               (document-creation-time :before s2c)
               (s2c :overlap s2e)
               (s2c :overlap s2g)
               (s2c :overlap s2x)
               (document-creation-time :before s3x)
               (s3x :overlap s3y)
               (s3y :overlap s3b)
               (s3x :overlap s3c)
               (document-creation-time :before s4x)
               (s4x :overlap s4y)
               (s4y :overlap s4w)
               (s4x :overlap s4d)
               (s4x :overlap s4j)
               (document-creation-time :before s5t)
               (s5t :overlap s5b)
               (s5b :overlap s5c)
               (s5c :overlap s5q)
               (s5q :overlap s5s)
               (s5s :overlap s5n3)
               (s5c :overlap s5i)
               (document-creation-time :before s6x)
               (s6x :overlap s6c)
               (s6c :overlap s6g)
               (s6c :overlap s6k)
               (s6x :overlap s6m)
               (s6m :overlap s6p)
               (document-creation-time :before s7x)
               (s7x :overlap s7a)
               (s7a :overlap s7e)
               (document-creation-time :before s8x)
               (s8x :overlap s8d)
               (document-creation-time :before s9x)
               (s9x :overlap s9d)
               (s9x :overlap s9a)
               (s9x :overlap s9h)
               (document-creation-time :before s10d)
               (s10d :overlap s10x)
               (s10x :overlap s10b)
               (s10b :overlap s10c)
               (document-creation-time :overlap s11c)
               (s11c :overlap s11m)
               (s11c :overlap s11p)
               (s11p :overlap s11r)
               (document-creation-time :overlap s11y)
               (s11y :overlap s11c2)
               (s11c2 :overlap s11e2)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (document-creation-time :before s12c)
               (s12c :overlap s12e)
               (s12e :overlap s12k)
               (s12e :overlap s12m)
               (document-creation-time :overlap s13e)
               (s13e :overlap s13t)
               (s13t :overlap s13k)
               (s13k :overlap s13i)
               (s13k :overlap s13j))
    :modal ((root :modal author)
            (author :full-affirmative s1p2)
            (author :full-affirmative s1b)
            (author :full-affirmative s1c)
            (author :full-negative s1e)
            (author :full-affirmative s1g)
            (author :full-affirmative s2c)
            (author :full-affirmative s2e)
            (author :full-negative s2g)
            (author :full-negative s2x)
            (author :full-affirmative s3x)
            (author :full-affirmative s3y)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s4x)
            (author :full-affirmative s4y)
            (author :full-affirmative s4w)
            (author :full-negative s4d)
            (author :full-negative s4j)
            (author :full-affirmative s5b)
            (author :full-affirmative s5c)
            (author :full-negative s5q)
            (author :full-affirmative s5s)
            (author :full-affirmative s5n3)
            (author :full-negative s5i)
            (author :full-affirmative s6x)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6k)
            (author :full-affirmative s6m)
            (author :full-affirmative s6p)
            (author :full-affirmative s7x)
            (author :full-affirmative s7a)
            (author :full-affirmative s7e)
            (author :full-affirmative s8x)
            (author :full-affirmative s8d)
            (author :full-negative s9x)
            (author :full-affirmative s9d)
            (author :full-affirmative s9a)
            (author :full-affirmative s9h)
            (author :full-affirmative s10x)
            (author :full-negative s10b)
            (author :full-negative s10c)
            (author :full-affirmative s11c)
            (author :full-affirmative s11m)
            (author :full-affirmative s11p)
            (author :full-affirmative s11r)
            (author :full-affirmative s11v)
            (author :full-negative s11y)
            (author :full-affirmative s11c2)
            (author :full-affirmative s11e2)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :full-affirmative s12e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12m)
            (author :full-affirmative s13e)
            (author :full-affirmative s13t)
            (author :full-negative s13i)
            (author :full-affirmative s13j))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s12p :same-entity s12h)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s4s :same-entity s6q)
            (s6q :same-entity s10s)
            (s10s :same-entity s11n)
            (s1god :same-entity s5x)
            (s5x :same-entity s6h)
            (s6h :same-entity s10g)
            (s10g :same-entity s11q)
            (s5k :same-entity s8l)
            (s8l :same-entity s12l)
            (s5d :same-entity s6n2)
            (s8e :same-entity s9m)
            (s2h2 :same-entity s7h)
            (s7h :same-entity s8m)
            (s2u :same-entity s4l)
            (s1b2 :same-entity s3b2)
            (s3b2 :same-entity s4p)
            (s11z :same-entity s11g2)
            (s1b :same-event s3b)
            (s3b :same-event s4w)
            (s4w :same-event s10b)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a3 / and
    :op1 (s1x / 批准-01
        :ARG0 (s1p2 / person
            :name (s1n / name
                :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name
                        :op1 (s1x17 / 天主教)))
                :ARG3 (s1x18 / 教宗)))
        :ARG1 (s1x2 / 祝福-01
            :ARG0 (s1x6 / 神父)
            :ARG1 (s1x3 / 结合-01
                :ARG1 (s1x4 / 伴侣
                    :mod (s1x5 / 同性)))
            :aspect performance)
        :aspect performance)
    :op2 (s1x7 / 认为-01
        :ARG0 s1p2
        :ARG1 (s1x9 / 受到-01
            :ARG1 (s1x10 / 考究
                :topic (s1x11 / 道德))
            :polarity -
            :aspect state
            :temporal (s1x8 / 获得-01
                :ARG1 (s1a / and
                    :op1 (s1x13 / 恩典
                        :possessor-of (s1x14 / 上帝))
                    :op2 (s1x12 / 慈爱
                        :possessor-of (s1s / s1x16)))
                :aspect performance))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2x / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name
                :op1 "方济各"))
        :ARG1 (s2c / contrast-91
            :ARG1 (s2e / exist-91
                :ARG1 (s2x2 / 之间
                    :op1 (s2a / and
                        :op1 (s2x16 / 男
                            :quant (s2x17 / 一))
                        :op2 (s2x7 / 女
                            :quant (s2x15 / 一))))
                :ARG2 (s2x19 / 婚姻)
                :mod (s2x14 / 只能)
                :aspect state)
            :ARG2 (s2a4 / and
                :op1 (s2x3 / 进行-01
                    :ARG0 (s2x8 / 仪式
                        :mod (s2x9 / 祝福))
                    :temporal (s2x4 / 同时)
                    :ARG0 (s2x5 / 结合
                        :mod (s2x6 / 民事))
                    :polarity -
                    :aspect state)
                :op2 (s2x10 / 出现-01
                    :ARG0 s2x8
                    :ARG1 (s2a2 / and
                        :op1 (s2x12 / 服饰
                            :mod (s2x13 / 婚礼))
                        :op2 (s2x11 / 手势
                            :mod s2x13))
                    :aspect state
                    :polarity -)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3x / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name
            :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG3 (s3x2 / 教宗)))
    :ARG1 (s3x3 / 允许-01
        :ARG1 (s3x4 / 祝福-01
            :ARG0 (s3x5 / 神父)
            :ARG1 (s3x6 / 伴侣
                :mod (s3x7 / 同性))
            :condition (s3x8 / 情况
                :mod (s3x9 / 某些))
            :aspect performance)
        :ARG0-of (s3x10 / 具有-01
            :ARG1 (s3x15 / 意义
                :mod (s3x16 / 重要))
            :aspect state
            :affectee (s3x11 / 社区
                :part (s3x12 / 天主教会
                    :place (s3x13 / 罗马))
                :mod (s3x14 / 同性恋)))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4c2 / country
        :name (s4n / name
            :op1 (s4x2 / 梵蒂冈)))
    :ARG1 (s4a / and
        :op1 (s4x3 / 允许-01
            :ARG1 (s4x4 / 祝福-01
                :ARG0 (s4x5 / 神父)
                :ARG1 (s4a2 / and
                    :op1 (s4x6 / 伴侣
                        :mod (s4x7 / 同性))
                    :op2 (s4x8 / 伴侣
                        :mod (s4x9 / 非
                            :mod (s4x10 / 传统))))
                :condition (s4x11 / 情况
                    :mod (s4x12 / 某些))
                :aspect habitual)
            :aspect habitual)
        :op2 (s4b / but-91
            :ARG1 (s4x13 / 成为-01
                :ARG1 (s4x14 / 部分
                    :quant 1
                    :mod (s4x15 / 教堂
                        :mod (s4x16 / 正式)
                        :ARG1-of (s4x17 / 仪式-01)))
                :aspect habitual)
            :ARG2 (s4c / contact-01
                :ARG1 (s4a3 / or
                    :op1 (s4x18 / 结合-01
                        :ARG1 (s4x19 / 民事)
                        :aspect habitual)
                    :op2 (s4x20 / 婚礼))
                :aspect habitual))))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 批准-02
        :ARG0 (s5p / person
            :name (s5n2 / name
                :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5x25 / 教宗)))
        :ARG1 (s5x22 / 文件
            :ARG1-of (s5x23 / 发布-01
                :ARG0 (s5c / country
                    :name (s5n / name
                        :op1 "梵蒂冈")))
            :unit (s5x24 / 份)
            :quant 1)
        :aspect performance
        :temporal (s5d / date-entity
            :day 18
            :month 12))
    :op2 (s5x2 / 宣布-01
        :ARG0 s5p
        :ARG1 (s5a2 / and
            :op1 (s5x20 / 变化
                :mod (s5x21 / 这)
                :quant 1))
        :aspect performance)
    :op3 (s5i2 / implicit-predicate
        :ARG0 s5p
        :ARG1 (s5o / or
            :op1 (s5x4 / 阻止-02
                :ARG0 (s5x16 / 人们)
                :ARG1 (s5x15 / 教会)
                :ARG2 (s5x5 / 接触-01
                    :ARG0 (s5s3 / s5x15)
                    :ARG0 (s5x6 / 人
                        :ARG0-of (s5x7 / 寻求-01
                            :ARG1 (s5x13 / 帮助-01
                                :ARG0 (s5x14 / 上帝))
                            :mod (s5x8 / 在-下
                                :op1 (s5x18 / 情况
                                    :mod (s5x17 / 各种)))
                            :manner (s5x9 / 通过-04
                                :ARG1 (s5x11 / 祝福
                                    :mod (s5x12 / 简单-的))
                                :mod (s5x10 / 可能)))))
                :aspect state
                :polarity -
                :quote s5i2)
            :op2 (s5x3 / 禁止-01
                :ARG0 (s5s2 / s5x27)
                :ARG1 (s5s / s5x29)
                :aspect state
                :polarity -
                :quote s5i2))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6x / 表示-01
        :ARG0 (s6c / country
            :name (s6n / name
                :op1 (s6x2 / 梵蒂冈)))
        :ARG1 (s6x3 / 成为-01
            :ARG0 (s6x19 / 这)
            :ARG1 (s6x4 / 标志
                :mod (s6a / and
                    :op1 (s6x5 / 欢迎-01
                        :ARG0 (s6x6 / 上帝)
                        :ARG1 (s6x7 / 人
                            :quant (s6x8 / 所有)))
                    :op2 (s6x9 / 接纳-01
                        :ARG0 (s6x10 / 天主)
                        :ARG1 s6x7)))
            :aspect state)
        :aspect state)
    :ARG2 (s6x11 / 指出-01
        :ARG0 (s6x12 / 文件
            :mod (s6x13 / 该))
        :ARG1 (s6x14 / 决定-01
            :ARG0 (s6x15 / 神父)
            :place (s6x17 / 基础
                :mod (s6x18 / 逐案))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7c / country
        :name (s7n / name
            :op1 (s7x2 / 梵蒂冈)))
    :ARG1 (s7x3 / 视-01
        :ARG0 s7c
        :ARG1 (s7x4 / 婚姻)
        :ARG2 (s7e / exist-91
            :ARG1 (s7x5 / 之间
                :op1 (s7a / and
                    :op1 (s7x6 / 男
                        :quant (s7x9 / 一))
                    :op2 (s7x7 / 女
                        :quant (s7x10 / 一)))))
        :mod (s7x8 / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name
                    :op1 (s8x2 / 教义-部)))
            :ARG3 (s8a2 / and
                :op1 (s8x3 / 部长)
                :op2 (s8x4 / 总-主教)))
        :ARG1-of (s8i2 / identity-91
            :ARG2 (s8p2 / person
                :name (s8n3 / name
                    :op1 (s8v / víctor)
                    :op2 (s8m / manuel)
                    :op3 (s8f / fernández)))))
    :ARG1 (s8a / 坚定-01
        :ARG1 (s8d / 声明
            :mod (s8d2 / 新))
        :topic (s8y / 教义
            :mod (s8y2 / 传统)
            :topic (s8x5 / 婚姻)
            :possessor-of (s8x6 / 教会))
        :aspect state
        :mod (s8x7 / 仍然)))

# ::snt 9
# sentence level graph:
(s9x / 要求-02
    :ARG1 (s9x4 / 人
        :ARG0-of (s9x5 / 接受-01
            :ARG1 (s9x6 / 祝福)
            :aspect performance)
        :mod (s9x7 / 那些))
    :ARG2 (s9a / and
        :op1 (s9x8 / 达到-01
            :ARG0 s9x4
            :ARG1 (s9x13 / 完美
                :place (s9x14 / 道德))
            :temporal (s9x9 / 事先)
            :aspect performance)
        :op2 (s9i2 / implicit-predicate
            :ARG1 (s9x10 / 分析
                :mod (s9x11 / 道德)
                :mod (s9x12 / 彻底))
            :aspect performance))
    :place (s9x2 / 声明
        :mod (s9x3 / 这份))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c / country
        :name (s10n / name
            :op1 (s10x2 / 梵蒂冈)))
    :ARG1 (s10x3 / 祝福-01
        :ARG0 (s10x4 / 神父)
        :ARG1 (s10x5 / 婚姻
            :mod (s10x6 / 同性))
        :polarity -
        :aspect performance
        :cause (s10x7 / 祝福-01
            :ARG0 (s10x8 / 上帝)
            :ARG1 (s10x9 / 罪恶)
            :polarity -
            :aspect performance
            :quote (s10q / quote
                :content "祝福罪恶")))
    :temporal (s10d / date-entity
        :year 2021))

# ::snt 11
# sentence level graph:
(s11m / and
    :snt1 (s11a / and
        :op1 (s11i2 / identity-91
            :ARG1 (s11x15 / 祝福
                :place (s11x16 / 教堂
                    :mod (s11x17 / 天主)))
            :ARG2 (s11x / 仪式
                :mod (s11x2 / 礼拜)
                :mod (s11o2 / or
                    :op1 (s11x5 / 祈祷)
                    :op2 (s11x4 / 祈求)))
            :aspect state)
        :op2 (s11x3 / 执行-01
            :ARG0 (s11x8 / 神父)
            :ARG1 s11x15
            :mod (s11x7 / 通常))
        :op3 (s11x6 / 请求-01
            :ARG0 (s11s4 / s11x8)
            :ARG1 (s11x11 / 上帝)
            :ARG2 (s11x10 / 表示-01
                :ARG0 s11x11
                :ARG1 (s11x9 / 仁慈)
                :ARG2 (s11o / or
                    :op1 (s11x13 / 人)
                    :op2 (s11x12 / 人民)
                    :ARG1-of (s11x14 / 祝福-01
                        :ARG0 s11x11)))))
    :snt2 (s11b / but-91
        :ARG1 (s11x26 / 改变-01
            :ARG0 (s11x24 / 教堂
                :mod (s11x25 / 天主))
            :ARG1 (s11x22 / 立场
                :mod (s11x23 / 基本)
                :possessor-of (s11s3 / s11x24))
            :polarity -
            :aspect state)
        :ARG2 (s11x27 / 表明-01
            :ARG0 (s11x28 / 这)
            :ARG1 (s11e / exist-91
                :ARG1 (s11x29 / 立场
                    :topic (s11x19 / 问题
                        :mod (s11x20 / 这个))
                    :possessor-of (s11s / s11x24))
                :ARG2 (s11x30 / 缓和
                    :mod (s11x31 / 一定-的)))
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name
                :op1 "方济各"))
        :ARG1 (s12x4 / 教宗)
        :time (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12x2 / 试图-01
        :ARG0 s12p
        :ARG1 (s12x3 / 吸引-01
            :ARG1 (s12x5 / 群体
                :mod (s12s / 性
                    :mod (s12s2 / 少数))
                :ARG0-of (s12e / 进入-01
                    :ARG1 (s12x6 / 教会)
                    :aspect performance))
            :manner (s12c2 / 改变-01
                :ARG1 (s12d2 / 教义
                    :mod (s12m / 道德)
                    :mod (s12q / 某些))
                :aspect performance)
            :aspect habitual)
        :temporal (s12t / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13h / have-example-91
    :ARG2 (s13x / 教导-01
        :ARG0 (s13x7 / 教会)
        :ARG2 (s13c / contrast-91
            :ARG1 (s13i2 / identity-91
                :ARG1 (s13a / and
                    :op1 (s13x5 / 者
                        :mod (s13x6 / 同性恋))
                    :op2 (s13x3 / 吸引
                        :mod (s13x4 / 同性)))
                :ARG2 (s13x2 / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i3 / identity-91
                :ARG1 (s13x8 / 性行为
                    :mod (s13x9 / 同性))
                :ARG2 (s13x10 / 罪)
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :modal ((root :modal author)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (author :full-negative s1x9)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)))

### Differences between run 1 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; 认为-01 :ARG0 person; 考究 :topic 道德; 受到-01 :temporal 获得-01; 上帝 :possessor 恩典 ... (2 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :refer-person 3rd; individual-person :refer-number singular; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 祝福-01 :ARG1 结合; 结合; 结合 :mod 伴侣; 祝福-01 :aspect habitual; 认为-01 :ARG0 individual-person; 受到-01 :ARG0 implicit-argument; implicit-argument ... (6 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; 男 :quant 一; 一; 女 :quant 一; 一; contrast-91 :ARG2 and; and :op1 进行-01; 进行-01 :ARG0 结合; 出现-01 :ARG0 仪式; 手势 :mod 婚礼; 重申-01 :aspect performance
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :refer-person 3rd; individual-person :refer-number singular; 重申-01 :ARG1 and; and :op1 contrast-91; 男 :quant 1; 女 :quant 1; contrast-91 :ARG2 进行-01; 进行-01 :companion 结合; 出现-01 :mod 亦; 亦; 重申-01 :aspect state
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :refer-person 3rd; individual-person :refer-number singular; have-org-role-91 :ARG1 individual-person; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 具有-01 ... (4 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :mod 教堂; 教堂 :mod 正式; 仪式-01 :ARG1 教堂 ... (10 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 情况; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 这; 这; 仪式 :part 部分; 仪式 ... (16 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and :op1 变化; 变化 :mod 这; 这 ... (26 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :refer-person 3rd; individual-person :refer-number singular; have-org-role-91 :ARG1 individual-person; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化 ... (18 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 指出-01 :ARG1 决定-01; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 欢迎-01 :aspect state; 接纳-01 :aspect state; 指出-01 :ARG1 须-01; 须-01; 须-01 :ARG0 神父; 须-01 :ARG1 决定-01; 须-01 :aspect state
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; 男 :quant 一; 一; 女 :quant 一; 一
  you have, the gold does not: name :op1 "梵蒂冈"; 视-01 :ARG1 exist-91; 男 :quant 1; 女 :quant 1; exist-91 :ARG2 婚姻; exist-91 :aspect state
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 教义-部; 教义-部; and :op2 总-主教; 总-主教; identity-91 :ARG1 person; identity-91 :ARG2 person; person; person :name name; name :op1 víctor; víctor ... (6 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "教义部"; and :op2 总主教; 总主教; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández" ... (3 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 达到-01 :temporal 事先; implicit-predicate :aspect performance; 要求-02 :aspect performance
  you have, the gold does not: 接受-01 :ARG1 祝福-01; 祝福-01; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 要求-02 :temporal 事先; 要求-02 :aspect state
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect habitual; 祝福-01 :aspect habitual; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; 改变-01 :ARG0 教堂; 教堂 ... (11 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect habitual; 仪式 :quant 1; 仪式 :unit 种; 种; identity-91 :place 天主教堂; 天主教堂; 执行-01 :ARG1 祝福-01; 执行-01 :frequency 通常; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01; 祝福-01 :aspect performance ... (13 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: and :op1 当选-01; 当选-01 :ARG0 person; person; person :name name; 当选-01 :ARG1 教宗; 当选-01 :time date-entity; and :op2 试图-01; 试图-01 :ARG0 person
  you have, the gold does not: and :snt1 当选-01; 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :refer-person 3rd; individual-person :refer-number singular; 当选-01 :ARG1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG3 教宗; 当选-01 :temporal date-entity; and :snt2 试图-01; 试图-01 :ARG0 individual-person; individual-person ... (5 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: 罪
  you have, the gold does not: identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (批准-01(s1) :after 祝福-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (祝福-01(s1) :same-event 祝福-01(s3)); (document-creation-time :before 表示-01(s4)) ... (134 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 天主教; 天主教; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; 认为-01 :ARG0 person; 考究 :topic 道德; 受到-01 :temporal 获得-01; 上帝 :possessor 恩典 ... (2 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "天主教"; 祝福-01 :ARG1 结合; 结合; 结合 :mod 伴侣; 祝福-01 :aspect habitual; 认为-01 :ARG0 individual-person; 受到-01 :ARG0 implicit-argument; implicit-argument; 考究 :mod 道德; 受到-01 :temporal 时 ... (4 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; 男 :quant 一; 一; 女 :quant 一; 一; contrast-91 :ARG2 and; and :op1 进行-01; 进行-01 :ARG0 仪式; 进行-01 :ARG0 结合; 出现-01 :ARG0 仪式; 手势 :mod 婚礼 ... (1 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 contrast-91; 男 :quant 1; 女 :quant 1; contrast-91 :ARG2 进行-01; 进行-01 :ARG1 仪式; 同时 :op1 结合; 出现-01 :mod 亦; 亦; 重申-01 :aspect state
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :place 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 具有-01; 具有-01 :ARG0 这; 这 ... (2 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; and :op2 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG1 部分; 部分; 部分 :quant 1 ... (13 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :place 情况; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 这; 这; 成为-01 :ARG1 一部分; 一部分 ... (18 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and; and :op1 变化; 变化 :mod 这 ... (35 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; 批准-01 :ARG1 文件; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 文件; 宣布-01 :ARG1 变化; 变化 :mod 这一; 这一; or :quote 宣布-01 ... (18 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 决定-01 :aspect performance; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 欢迎-01 :aspect state; 接纳-01 :aspect state; 决定-01 :aspect habitual
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; 男 :quant 一; 一; 女 :quant 一; 一
  you have, the gold does not: name :op1 "梵蒂冈"; 视-01 :ARG0 implicit-argument; implicit-argument; 视-01 :ARG1 exist-91; 男 :quant 1; 女 :quant 1; exist-91 :ARG2 婚姻; exist-91 :aspect state
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; name :op1 教义-部; 教义-部; and :op2 总-主教; 总-主教; identity-91 :ARG1 person; identity-91 :ARG2 person; person; person :name name; name :op1 víctor; víctor ... (7 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; name :op1 "教义部"; and :op2 总主教; 总主教; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández" ... (6 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02 :aspect performance
  you have, the gold does not: 要求-02 :ARG0 implicit-argument; implicit-argument; implicit-predicate :ARG0 人; 要求-02 :aspect state
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect state; 祝福-01 :aspect state; 表示-01 :aspect state
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: 祝福 :place 教堂; or :op2 祈求; 祈求; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; s11x24 :possessor 立场; s11x24; 改变-01 :aspect state; 立场 :topic 问题; s11x24 :possessor 立场; s11x24; 缓和 :mod 一定-的 ... (1 more)
  you have, the gold does not: 仪式 :quant 1; 仪式 :unit 种; 种; or :op2 祈求-01; 祈求-01; identity-91 :place 教堂; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01 :aspect performance; 表示-01 :aspect performance; 请求-01 :aspect habitual; 立场 :possessor 教堂; 改变-01 :aspect performance ... (8 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 吸引-01 :manner 改变-01; 吸引-01 :aspect habitual
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 吸引-02 :ARG2 进入-01; 吸引-02 :manner 改变-01 ... (2 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: identity-91 :ARG1 性行为; 性行为; 性行为 :mod 同性
  you have, the gold does not: identity-91 :ARG1 行为; 行为; 行为 :mod 性; 性; 行为 :mod 同性; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (伴侣(s1) :same-entity 伴侣(s3)); (祝福-01(s1) :same-event 祝福-01(s3)) ... (131 more)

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
