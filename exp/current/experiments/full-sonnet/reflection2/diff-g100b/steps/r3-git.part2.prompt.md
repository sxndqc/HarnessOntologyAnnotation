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
- A named person is `person` or `individual-person` with `:name`. Biographies use `individual-person`. News documents (the 梵蒂冈 / 方济各 news) use `person`: both runs wrote individual-person there and lost every match. Never put `:refer-person`/`:refer-number` on a named person.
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
- Nouns with no roleset stay bare nouns: 考究, 分析, 缓和, 祝福 (as a modifier: `仪式 :mod (祝福)`), 结合 in 民事结合 → `(结合 :mod (民事))`. But 同性伴侣结合 (the couple unite) → `(结合-01 :ARG1 (伴侣 :mod (同性)))`.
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
- 而 contrasting two clauses, and 但…却 between two parallel statements (X 不是罪，但 Y 却是) → `contrast-91` (ARG1, ARG2). Under contrast-91, 却 gets NO `:mod` node, and 亦 in a negated rule gets none either. If the 而 clause holds two rules, ARG2 is `(and :op1 … :op2 …)`, and contrast-91 is the direct ARG1 of the reporting verb. Keep 性行为 as one node.
- 例如 at the start of a sentence → `(have-example-91 :ARG2 MAIN-EVENT)` as root.
- 先后 / 之后 / 并 / 从此 / 结果 / "X, then Y" → `consecutive`. In biographies, successive life events joined by commas also take it: 当选…，从此进入…，并于2013年连任; 通过体检，并…考入; 提出提案，成为…. "After X, Y" as a whole sentence (考入…之后，才开始学习) → `(consecutive :op1 X :op2 Y)`. Use `and` only for simultaneous or unordered items, or a plain list.
- Adverbs are `:mod` nodes on their own event: 却, 同样, 曾, 才, 仍然, 通常, 不仅, 分别, 一度, 全面, 只能, 成功. 一直 → `:temporal (一直)`. Frequency adverbs are `:frequency`, not `:mod`: 多次, 连续, 再次, 经常 (`:frequency (x / 多次)`). In biographies, additive 也 / 还 / 都 / 同时 / 此外 / 另外 get NO node (the 于海 gold dropped them almost everywhere).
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
- A pronoun (他/她/其) that refers to someone mentioned earlier in the SAME sentence is that person's variable again, not a new node: 方济各于2013年当选教宗，他一直试图… → `试图-01 :ARG0 s12p`.
- 允许 + event: `允许-01 :ARG1 EVENT` (the permitted event; the person allowed is the agent inside it): 神父被允许为伴侣祝福 → `(允许-01 :ARG1 (祝福-01 :ARG0 神父 :ARG1 伴侣))`. 在某些情况下 → `:condition (情况 :mod (某些))`, never `:place`.
- More `:topic` cases from the news gold: 道德考究 → `(考究 :topic (道德))`. 在X方面 → `:topic X` (新声明在…教义方面仍然坚定 → `(坚定-01 :ARG1 (声明 :mod (新)) :topic (教义 …))`, with no 方面 node and ARG1, not ARG0). 在这个问题上的立场 → `(立场 :topic (问题 :mod (这个)))`.
- 非 + adjective is kept as a node: 非传统伴侣 → `(伴侣 :mod (非 :mod (传统)))`, not `传统 :polarity -`. When the numeral is its own token (一 男 一 女), write it as a node: `(男 :quant (x / 一))`.
- 视X为Y → `(视-01 :ARG0 viewer :ARG1 X :ARG2 Y)`: 视婚姻为一男一女之间 → `(视-01 :ARG0 梵蒂冈 :ARG1 (婚姻) :ARG2 (exist-91 :ARG1 (之间 :op1 …)))`. This exist-91 has no ARG2 and no aspect.
- In news, 必须 / 应该 inside a reported statement (文件指出，神父必须…做出决定) gets NO node: `(指出-01 :ARG1 (决定-01 :ARG0 神父 …))`. 须-01 is only for programme-rule texts. When 但 joins two statements by different speakers (梵蒂冈表示…，但该文件指出…), the root is `(but-91 :ARG1 表示-01 :ARG2 指出-01)`.
- News aspect in the gold: 重申, 宣布, 批准 → performance. 祝福-01 as a single permitted or forbidden act (神父可以祝福 / 不能祝福) → performance. 不应该被要求 → 要求-02 performance. Negated 没有改变 (立场) → state. Write `执行 … 通常` as `:mod (通常)`, not `:frequency`.
- 一种X meaning "a kind of X" (祝福是一种…仪式) gets no :quant and no :unit: `(仪式 :mod …)`. 在天主教堂，祝福是… → `(祝福 :place (教堂 :mod (天主)))`, placed on the subject.
- 当选 / 任 a title with no organization named (当选教宗): the bare title is ARG1, `:ARG1 (教宗)`. Never make have-org-role-91 itself the ARG1.
- 吸引X进入Y → `(吸引-01 :ARG1 (X :ARG0-of (进入-01 :ARG1 Y)))`, not :purpose and not 吸引-02 ARG2.
- `:snt1`/`:snt2` under `and` only when the line holds two sentences split by 。. Clauses joined by a comma use `:op1`/`:op2`.
- A quote whose reporting is implied by 宣布 (宣布了这一变化，“人们不应该阻止…”) → `(implicit-predicate :ARG0 speaker :ARG1 (or …))`, and each quoted event carries `:quote <implicit-predicate>`. Never use `:quote-of` on 宣布. Scare-quoted words (上帝不能“祝福罪恶”) → on that event, `:quote (q / quote :content "祝福罪恶")`. 这一变化 → `(变化 :mod (这) :quant 1)`.
- A sentence with no written subject (2004年自办…; 翌年举办…; 2011年被…授予X) has `(x / implicit-argument)` as that argument, never a new 他 `individual-person` node, even when the person is obvious from the biography. Link it by coref.
- 评选 follows PropBank: `评选-01 :ARG0 elector :ARG1 TITLE :ARG2 PERSON` (被音乐周报评选为年度人物 → ARG1 人物, ARG2 于海). 评为-01 is the reverse: ARG1 the person, ARG2 the title.
- 通过体检/政审 → `通过-03 :ARG1 (and :op1 (体检) :op2 (政审))`, with nouns, not 体检-01. 因未满年龄要求而未被录取 → `录取-01 :polarity - :reason (满-02 :ARG0 (年龄) :ARG1 (要求) :polarity -)`.
- More recorded cases. X到Y招生 → `(到-01 :ARG0 X :ARG1 Y :purpose (招生-01 :ARG0 X))`. 至DATE不再担任 → `(不再-01 :ARG0 (担任-01 :ARG0 他 :ARG1 title) :temporal (至 :op1 date) :aspect state)`. 对X有了掌握 → `(have-91 :ARG0 他 :ARG1 (掌握-01 :ARG0 他 :ARG1 X :aspect state) :aspect state)`.
- 提出为国歌立法的提案 → `(提出-01 :ARG0 他 :ARG1 (提案-01 :ARG0 他 :ARG1 (立法-01 :affectee 国歌 :aspect process)))`. Nominal 立法 / 保护 inside 提案, 建议, 通过立法 or 受到…保护 takes aspect `process`.
- 如 / 例如 X、Y等 after a noun (乱象，如…; 行为，例如…) → `(noun :example (and :op1 X :op2 Y :op3 (等)))`. Do not use include-91 or have-example-91 here. have-example-91 is only for a sentence-initial 例如 introducing the whole clause.

## Edits so far (most recent last)

- applied add: Runs used ARG1 person / ARG2 event and :place; gold ARG1 event and :condition
- applied modify: Gold used 结合-01 ARG1 伴侣 where runs used bare 结合 :mod
- applied add: Runs used :mod/:place where gold used :topic
- applied add: Gold kept 非 and 一 as nodes
- applied add: Runs nested 婚姻 inside exist-91 as ARG1 of 视
- applied modify: Runs added :mod 却/亦 and an outer and; gold has neither
- applied add: Run 1 added 须-01; run 2 put but-91 inside 表示
- applied add: Runs used state/habitual where gold used performance and vice versa
- applied add: Runs added quant 1 unit 种; gold none
- applied add: Run 1 built have-org-role-91 as ARG1 of 当选
- applied add: Runs used :purpose / 吸引-02
- applied add: Run 1 used :snt on a single comma-joined sentence
- applied add: Run 2 used :quote-of and a double ARG0; gold marks quotes with :quote
- applied modify: Gold used :frequency for 多次/连续/再次 and dropped 也/还/都/同时 in the biography
- applied add: Runs invented 他 nodes for dropped subjects in s21, s22 and s39
- applied add: Both runs swapped the arguments of 评选-01
- applied add: Runs used 体检-01, :cause, and the person as ARG0 of 满-02
- applied add: Runs flattened 到…招生, 不再担任 and 有了掌握
- applied add: Runs omitted 提案-01 ARG0 and gave 立法-01 performance
- applied add: Run 2 used include-91 / have-example-91 where the gold uses :example

The practice material is given to you in 3 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 2 (zh-t0006)

The document, one sentence per line: the sentence number, a tab, its words.

1	天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播
2	本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行
3	本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取代 迈可·寇斯 在 常座 评审 的 位置 ， 而 提姆·冈恩 却 为 设计师 的 指导 顾问
4	本季 有 16 位 设计师 争取 冠军 的 头衔
5	而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 科技 和 设备 、 由 欧莱雅 提供 的 十万美元 创业金 ， 以及 获得 在 罗德与泰勒 销售 其 设计 的 成衣 的 机会
6	而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元
7	16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队
8	本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装
9	每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
10	每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ， 而 本次 挑战 并 会 采用 3名 女模特儿 和 2名 男模特儿
11	每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计 并会 作为 SPiN 的 工作 制服
12	两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍摄 电视广告 的 礼服 和 2 款 用作 出席 香水 发布会 的 礼服
13	每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 海迪 并 分别 会 穿着 两款 优胜 设计 拍摄 电视广告 和 出席 香水 发布会
14	每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列
15	每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
16	鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layana 和 Stanley
17	而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle
18	剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙
19	本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并 会 以 投票 方式 投选 其 心爱 设计
20	而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权
21	设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， 并 运用 其 布料 设计 一款 前卫派 时装 和 一款 成衣
22	每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品
23	而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元
24	剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战 会 有 缝纫 助手 协助 设计师 完成 作品 ， 而 缝纫 助手 却 为 早前 被 淘汰 的 设计师
25	本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品
26	而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上
27	设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装
28	而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 纽约市 找寻 灵感
29	而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品
30	本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师
31	剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲自 拜访 和 指导 四强 设计师 ， 而 设计师 回到 纽约 后 并 会 有 缝纫 助手 协助 设计师 完成 设计
32	但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选出 能够 晋身 时装周 的 设计师
33	三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ， 最后 在 时装周 展示 其 时装 系列
34	最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军
35	本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1s / show
            :name (s1n / name :op1 "天桥" :op2 "骄子")
            :ord (s1o / ordinal-entity :value 11 :unit (s1u / 季)))
        :ARG2 (s1j / 节目
            :quant 1
            :unit (s1k / 个)
            :mod (s1m / 实境)
            :mod (s1m2 / 竞赛)
            :ARG0-of (s1y / 有关-01
                :ARG2 (s1d / 设计-01
                    :ARG1 (s1f / 时装)
                    :aspect state)
                :aspect state))
        :aspect state)
    :op2 (s1p / 首播-01
        :ARG0 (s1c / country :name (s1n2 / name :op1 "美国"))
        :ARG1 s1s
        :temporal (s1e / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 有别-01
        :ARG0 (s2c / 本季)
        :other-role (s2d / 各季 :temporal (s2e / 以往))
        :aspect state)
    :op2 (s2f / identity-91
        :ARG1 s2c
        :ARG2 (s2h / 赛季 :mod (s2i / 团体))
        :aspect state)
    :op3 (s2j / 进行-04
        :ARG0 (s2k / 挑战赛 :quant (s2l / 所有))
        :manner (s2m / 形式 :mod (s2n / 队制))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / 主持人 :place (s3d / 本季))
        :ARG2 (s3e / person
            :name (s3f / name :op1 "海蒂·克隆")
            :ARG1-of (s3g / identity-91
                :ARG2 (s3h / 名模 :mod (s3i / 超级))
                :aspect state))
        :mod (s3j / 同样)
        :aspect state)
    :op2 (s3k / 担任-01
        :ARG0 s3e
        :ARG1 (s3m / 评审 :mod (s3n / 常座))
        :companion (s3o / 总监
            :topic (s3p / 专栏 :topic (s3r / 时尚))
            :ARG3-of (s3s / have-org-role-91
                :ARG2 (s3t / magazine :name (s3u / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))))
        :aspect state)
    :op3 (s3v / 取代-01
        :ARG0 (s3w / 设计师)
        :ARG1 (s3x / person :name (s3y / name :op1 "迈可·寇斯"))
        :ARG2 s3w
        :place (s3z / 位置 :mod (s3a2 / 评审 :mod (s3b2 / 常座)))
        :temporal (s3c2 / 起 :op1 s3d)
        :aspect performance)
    :op4 (s3d2 / identity-91
        :ARG1 (s3e2 / person :name (s3f2 / name :op1 "提姆·冈恩"))
        :ARG2 (s3g2 / 顾问 :mod (s3h2 / 指导) :affectee s3w)
        :mod (s3i2 / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 争取-01
    :ARG0 (s4b / 设计师 :quant 16 :unit (s4c / 位))
    :ARG1 (s4d / 头衔 :mod (s4e / 冠军))
    :temporal (s4f / 本季)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 得到-01
        :ARG0 (s5c / 设计师 :mod (s5d / 冠军))
        :ARG1 (s5e / and
            :op1 (s5f / 专访-01
                :ARG0 (s5g / magazine :name (s5h / name :op1 "美丽佳人"))
                :mod (s5i / 特别)
                :place (s5j / 内页)
                :aspect performance)
            :op2 (s5k / 汽车
                :quant 1
                :unit (s5l / 辆)
                :mod (s5m / vehicle :name (s5n / name :op1 "Lexus" :op2 "GS"))
                :mod (s5o / 型 :temporal (s5p / date-entity :year 2013)))
            :op3 (s5q / and
                :op1 (s5r / 科技)
                :op2 (s5s / 设备)
                :ARG1-of (s5t / 提供-01
                    :ARG0 (s5u / company :name (s5v / name :op1 "惠普公司"))
                    :aspect performance)
                :ARG1-of (s5w / 价值-01
                    :ARG2 (s5x / monetary-quantity :quant 50000 :unit (s5y / 美元))
                    :aspect state))
            :op4 (s5z / 创业金
                :ARG1-of (s5a2 / 提供-01
                    :ARG0 (s5b2 / company :name (s5c2 / name :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5d2 / identity-91
                    :ARG2 (s5e2 / monetary-quantity :quant 100000 :unit (s5f2 / 美元))
                    :aspect state)))
        :aspect performance)
    :op2 (s5g2 / 获得-01
        :ARG0 s5c
        :ARG1 (s5h2 / 机会
            :ARG1-of (s5i2 / identity-91
                :ARG2 (s5j2 / 销售-01
                    :ARG0 s5c
                    :ARG1 (s5k2 / 成衣 :ARG1-of (s5l2 / 设计-01 :ARG0 s5c :aspect performance))
                    :place (s5m2 / company :name (s5n2 / name :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6b / 模特儿
        :ARG0-of (s6c / 胜出-01
            :companion (s6d / 设计师 :mod (s6e / 冠军))
            :aspect performance))
    :ARG1 (s6f / and
        :op1 (s6g / 机会
            :ARG1-of (s6h / identity-91
                :ARG2 (s6i / 刊登-01
                    :ARG2 (s6j / magazine :name (s6k / name :op1 "美丽佳人"))
                    :aspect performance)
                :aspect state))
        :op2 (s6l / monetary-quantity
            :quant 25000
            :unit (s6m / 美元)
            :ARG1-of (s6n / 提供-01
                :ARG0 (s6o / company :name (s6p / name :op1 "欧莱雅"))
                :aspect performance)))
    :mod (s6q / 并)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 来到-01
        :ARG0 (s7c / 设计师 :quant 16 :unit (s7d / 位))
        :ARG1 (s7e / city :name (s7f / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG2 s7c
        :ARG1 (s7h / identity-91
            :ARG1 (s7i / 本季)
            :ARG2 (s7j / 赛季 :mod (s7k / 团体))
            :aspect state)
        :aspect performance)
    :op3 (s7l / 分-01
        :ARG0 (s7m / 节目组)
        :ARG1 s7c
        :ARG2 (s7n / 队 :quant 2)
        :mod (s7o / 并)
        :temporal (s7p / 事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 须-01
    :ARG0 (s8b / 设计师 :mod (s8c / 每位))
    :ARG1 (s8d / 为-02
        :ARG0 (s8e / city :name (s8f / name :op1 "纽约"))
        :ARG1 (s8g / 灵感)
        :purpose (s8h / 设计-01
            :ARG0 s8b
            :ARG1 (s8i / 时装
                :quant 1
                :unit (s8j / 款)
                :ARG0-of (s8k / 代表-01
                    :ARG1 (s8l / 风格 :mod (s8m / 设计) :possessor s8b)
                    :aspect state))
            :aspect performance)
        :aspect state)
    :place (s8n / 挑战 :mod (s8o / 本次))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / have-91
        :ARG1 (s9c / 设计师 :part (s9d / 每队))
        :ARG2 (s9e / and
            :op1 (s9f / 预算
                :ARG1-of (s9g / identity-91
                    :ARG2 (s9h / monetary-quantity :quant 1000 :unit (s9i / 美元))
                    :aspect state))
            :op2 (s9j / 时间
                :ARG1-of (s9k / identity-91
                    :ARG2 (s9l / temporal-quantity :quant 1 :unit (s9m / 天))
                    :aspect state)))
        :purpose (s9n / 完成-01 :ARG0 s9c :ARG1 (s9o / 作品) :aspect performance)
        :aspect state)
    :op2 (s9p / 获得-01
        :ARG0 (s9q / 优胜者)
        :ARG1 (s9r / 权
            :mod (s9s / 豁免-01
                :ARG1 (s9t / 淘汰-01
                    :place (s9u / 挑战 :mod (s9v / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 须-01
        :ARG0 (s10c / 设计师 :part (s10d / 每队))
        :ARG1 (s10e / 设计-01
            :ARG0 s10c
            :ARG1 (s10f / 制服
                :quant 5
                :unit (s10g / 款)
                :mod (s10h / 工作)
                :ARG0-of (s10i / 包含-01
                    :ARG1 (s10j / and
                        :op1 (s10k / 侍应服 :mod (s10l / and :op1 (s10m / 男) :op2 (s10n / 女)))
                        :op2 (s10o / 球童服))
                    :aspect state))
            :affectee (s10p / 俱乐部
                :mod (s10q / 乒乓)
                :mod (s10r / 社交)
                :ARG1-of (s10s / 创办-01
                    :ARG0 (s10t / person
                        :name (s10u / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10v / identity-91
                            :ARG2 (s10w / 演员 :mod (s10x / 知名))
                            :aspect state))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s10y / 采用-01
        :ARG0 (s10z / 挑战 :mod (s10a2 / 本次))
        :ARG1 (s10b2 / and
            :op1 (s10c2 / 模特儿 :mod (s10d2 / 女) :quant 3 :unit (s10e2 / 名))
            :op2 (s10f2 / 模特儿 :mod (s10g2 / 男) :quant 2 :unit (s10h2 / 名)))
        :mod (s10i2 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / have-91
        :ARG1 (s11c / 设计师 :part (s11d / 每队))
        :ARG2 (s11e / and
            :op1 (s11f / 预算
                :ARG1-of (s11g / identity-91
                    :ARG2 (s11h / monetary-quantity :quant 500 :unit (s11i / 美元))
                    :aspect state))
            :op2 (s11j / 时间
                :ARG1-of (s11k / identity-91
                    :ARG2 (s11l / temporal-quantity :quant 1 :unit (s11m / 天))
                    :aspect state)))
        :purpose (s11n / 完成-01 :ARG0 s11c :ARG1 (s11o / 作品) :aspect performance)
        :aspect state)
    :op2 (s11p / 获得-01
        :ARG0 (s11q / 优胜者)
        :ARG1 (s11r / 权
            :mod (s11s / 豁免-01
                :ARG1 (s11t / 淘汰-01
                    :place (s11u / 挑战 :mod (s11v / 下一场))
                    :aspect process)
                :aspect process))
        :mod (s11w / 不仅)
        :aspect performance)
    :op3 (s11x / 作为-02
        :ARG0 (s11y / 设计-01 :ARG0 s11q :mod (s11z / 优胜) :aspect performance)
        :ARG1 (s11a2 / 制服 :mod (s11b2 / 工作) :possessor (s11c2 / company :name (s11d2 / name :op1 "SPiN")))
        :mod (s11e2 / 并会)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 须-01
        :ARG0 (s12c / 设计师 :part (s12d / 队 :quant 2))
        :ARG1 (s12e / 设计-01
            :ARG0 s12c
            :ARG1 (s12f / 礼服
                :quant 2
                :unit (s12g / 款)
                :ARG0-of (s12h / 用作-01
                    :ARG2 (s12i / 宣传-01
                        :ARG1 (s12j / 品牌
                            :mod (s12k / 香水)
                            :possessor (s12l / person :name (s12m / name :op1 "海蒂" :op2 "克隆"))
                            :name (s12n / name :op1 "Surprise"))
                        :aspect performance)
                    :aspect state))
            :affectee s12l
            :aspect performance)
        :aspect state)
    :op2 (s12o / 须-01
        :ARG0 (s12p / 设计师 :part (s12q / 每队))
        :ARG1 (s12r / 设计-01
            :ARG0 s12p
            :ARG1 (s12s / and
                :op1 (s12t / 礼服
                    :quant 4
                    :unit (s12u / 款)
                    :ARG0-of (s12v / 用作-01
                        :ARG2 (s12w / 拍摄-01 :ARG1 (s12x / 电视广告) :aspect performance)
                        :aspect state))
                :op2 (s12y / 礼服
                    :quant 2
                    :unit (s12z / 款)
                    :ARG0-of (s12a2 / 用作-01
                        :ARG2 (s12b2 / 出席-01 :ARG1 (s12c2 / 发布会 :topic (s12d2 / 香水)) :aspect performance)
                        :aspect state)))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / have-91
        :ARG1 (s13c / 设计师 :part (s13d / 每队))
        :ARG2 (s13e / and
            :op1 (s13f / 预算
                :ARG1-of (s13g / identity-91
                    :ARG2 (s13h / monetary-quantity :quant 1200 :unit (s13i / 美元))
                    :aspect state))
            :op2 (s13j / 时间
                :ARG1-of (s13k / identity-91
                    :ARG2 (s13l / temporal-quantity :quant 1 :unit (s13m / 天))
                    :aspect state)))
        :purpose (s13n / 完成-01 :ARG0 s13c :ARG1 (s13o / 作品) :aspect performance)
        :aspect state)
    :op2 (s13p / 获得-01
        :ARG0 (s13q / 设计师 :mod (s13r / 优胜) :quant 2 :unit (s13s / 位))
        :ARG1 (s13t / 权
            :mod (s13u / 豁免-01
                :ARG1 (s13v / 淘汰-01
                    :place (s13w / 挑战 :mod (s13x / 下一场))
                    :aspect process)
                :aspect process))
        :mod (s13y / 不仅)
        :aspect performance)
    :op3 (s13z / 穿着-01
        :ARG0 (s13a2 / person :name (s13b2 / name :op1 "海迪"))
        :ARG1 (s13c2 / 设计-01 :ARG0 s13q :mod (s13d2 / 优胜) :quant 2 :unit (s13e2 / 款) :aspect performance)
        :purpose (s13f2 / and
            :op1 (s13g2 / 拍摄-01 :ARG1 (s13h2 / 电视广告) :aspect performance)
            :op2 (s13i2 / 出席-01 :ARG1 (s13j2 / 发布会 :topic (s13k2 / 香水)) :aspect performance))
        :mod (s13l2 / 并)
        :mod (s13m2 / 分别)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 须-01
    :ARG0 (s14b / 设计师 :part (s14c / 每队))
    :ARG1 (s14d / 作为-01
        :ARG0 s14b
        :ARG1 (s14e / and :op1 (s14f / 花) :op2 (s14g / 素材 :mod (s14h / 五金)))
        :ARG2 (s14i / 材料 :place (s14j / 挑战 :mod (s14k / 本次)))
        :purpose (s14l / 设计-01
            :ARG0 s14b
            :ARG1 (s14m / 系列
                :quant 1
                :unit (s14n / 个)
                :ARG0-of (s14o / 包含-01
                    :ARG1 (s14p / 设计 :quant 6 :unit (s14q / 款))
                    :aspect state))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / have-91
        :ARG1 (s15c / 设计师 :part (s15d / 每队))
        :ARG2 (s15e / and
            :op1 (s15f / 预算
                :ARG1-of (s15g / identity-91
                    :ARG2 (s15h / monetary-quantity :quant 2500 :unit (s15i / 美元))
                    :aspect state))
            :op2 (s15j / 时间
                :ARG1-of (s15k / identity-91
                    :ARG2 (s15l / temporal-quantity :quant 2 :unit (s15m / 天))
                    :aspect state)))
        :purpose (s15n / 完成-01 :ARG0 s15c :ARG1 (s15o / 作品) :aspect performance)
        :aspect state)
    :op2 (s15p / 获得-01
        :ARG0 (s15q / 优胜者)
        :ARG1 (s15r / 权
            :mod (s15s / 豁免-01
                :ARG1 (s15t / 淘汰-01
                    :place (s15u / 挑战 :mod (s15v / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 选择-01
        :ARG0 (s16c / 设计师 :part (s16d / organization :name (s16e / name :op1 "梦之队")))
        :ARG1 (s16f / 加入-01
            :ARG0 (s16g / 队员
                :quant 2
                :unit (s16h / 名)
                :part-of (s16i / organization :name (s16j / name :op1 "保持真我队")))
            :ARG1 s16d
            :aspect performance)
        :reason (s16k / 均
            :polarity -
            :ARG1 (s16l / 人数 :possessor (s16m / 队 :quant 2))
            :aspect state)
        :place (s16n / 挑战 :mod (s16o / 本次))
        :aspect performance)
    :op2 (s16p / 选择-01
        :ARG0 s16d
        :ARG1 (s16q / and
            :op1 (s16r / person :name (s16s / name :op1 "Layana"))
            :op2 (s16t / person :name (s16u / name :op1 "Stanley")))
        :mod (s16v / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / consecutive
    :op1 (s17b / 选择-01
        :ARG0 (s17c / organization :name (s17d / name :op1 "保持真我队"))
        :ARG1 (s17e / 队员
            :quant 1
            :unit (s17f / 名)
            :part-of (s17g / organization :name (s17h / name :op1 "梦之队"))
            :ARG0-of (s17i / 加入-01 :ARG1 s17c :aspect performance))
        :mod (s17j / 同样)
        :aspect performance)
    :op2 (s17k / 选择-01
        :ARG0 (s17l / 他们)
        :ARG1 (s17m / person :name (s17n / name :op1 "Michelle"))
        :mod (s17o / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 须-01
    :ARG0 (s18b / 设计师
        :part (s18c / 每队)
        :mod (s18d / 十强)
        :ARG0-of (s18e / 剩下-01 :aspect state))
    :ARG1 (s18f / 作为-01
        :ARG0 s18b
        :ARG1 (s18g / 胶带)
        :ARG2 (s18h / 材料 :place (s18i / 挑战 :mod (s18j / 本次)))
        :purpose (s18k / 设计-01
            :ARG0 s18b
            :ARG1 (s18l / 礼裙 :quant 1 :unit (s18m / 款) :topic (s18n / 晚会 :mod (s18o / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18p / 后
        :op1 (s18q / 选择-01
            :ARG0 s18b
            :ARG1 (s18r / 拍档 :possessor s18b)
            :mod (s18s / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / have-91
        :ARG1 (s19c / 设计师) 
        :ARG2 (s19d / 时间
            :ARG0-of (s19e / 不足-01
                :ARG2 (s19f / temporal-quantity :quant 1 :unit (s19g / 天))
                :aspect state))
        :purpose (s19h / 完成-01 :ARG0 s19c :ARG1 (s19i / 作品) :aspect performance)
        :place (s19j / 挑战 :mod (s19k / 本次))
        :aspect state)
    :op2 (s19l / 前往-01
        :ARG0 s19c
        :ARG1 (s19m / 晚会 :mod (s19n / 毕业) :place (s19o / 学校 :mod (s19p / 某)))
        :purpose (s19q / 展示-01
            :ARG0 s19c
            :ARG1 (s19r / 设计-01 :ARG0 s19c :aspect performance)
            :ARG2 (s19s / 高中生)
            :aspect performance)
        :temporal (s19t / 晚上)
        :mod (s19u / 更)
        :aspect performance)
    :op3 (s19v / 投选-01
        :ARG0 s19s
        :ARG1 (s19w / 设计-01 :ARG0 s19c :mod (s19x / 心爱) :aspect performance)
        :manner (s19y / 方式 :mod (s19z / 投票))
        :mod (s19a2 / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20b / 优胜者 :place (s20c / 挑战 :mod (s20d / 本次)))
    :ARG1 (s20e / 权
        :mod (s20f / 豁免-01
            :ARG1 (s20g / 淘汰-01
                :place (s20h / 挑战
                    :mod (s20i / 本季)
                    :mod (s20j / 最后)
                    :mod (s20k / 下一场)
                    :quant 1
                    :unit (s20l / 个))
                :aspect process)
            :aspect process))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 须-01
        :ARG0 (s21c / 设计师)
        :ARG1 (s21d / identity-91
            :ARG1 s21c
            :ARG2 (s21e / 队 :mod (s21f / 人 :quant 2))
            :aspect state)
        :aspect state)
    :op2 (s21g / 须-01
        :ARG0 (s21h / 设计师 :part (s21i / 每队))
        :ARG1 (s21j / 为-02
            :ARG0 (s21k / museum :name (s21l / name :op1 "所罗门·R·古根汉美术馆"))
            :ARG1 (s21m / 灵感)
            :purpose (s21n / and
                :op1 (s21o / 运用-01
                    :ARG0 s21h
                    :ARG1 (s21p / 软件
                        :mod (s21q / 设计 :topic (s21r / 布料))
                        :ARG1-of (s21s / 提供-01
                            :ARG0 (s21t / company :name (s21u / name :op1 "惠普公司"))
                            :aspect performance))
                    :purpose (s21v / 设计-01 :ARG0 s21h :ARG1 (s21w / 布料 :mod (s21x / 花纹)) :aspect performance)
                    :aspect performance)
                :op2 (s21y / 运用-01
                    :ARG0 s21h
                    :ARG1 s21w
                    :purpose (s21z / 设计-01
                        :ARG0 s21h
                        :ARG1 (s21a2 / and
                            :op1 (s21b2 / 时装 :quant 1 :unit (s21c2 / 款) :mod (s21d2 / 前卫派))
                            :op2 (s21e2 / 成衣 :quant 1 :unit (s21f2 / 款)))
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / have-91
    :ARG1 (s22b / 设计师 :part (s22c / 每队))
    :ARG2 (s22d / and
        :op1 (s22e / 预算
            :ARG1-of (s22f / identity-91
                :ARG2 (s22g / monetary-quantity :quant 200 :unit (s22h / 美元))
                :aspect state)
            :purpose (s22i / 购买-01 :ARG0 s22b :ARG1 (s22j / 布料 :mod (s22k / 其他)) :aspect performance))
        :op2 (s22l / 时间
            :ARG1-of (s22m / identity-91
                :ARG2 (s22n / temporal-quantity :quant 2 :unit (s22o / 天))
                :aspect state)
            :purpose (s22p / 完成-01 :ARG0 s22b :ARG1 (s22q / 作品) :aspect performance)))
    :mod (s22r / 并会)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (s23b / 优胜者)
    :ARG1 (s23c / and
        :op1 (s23d / 计算机 :mod (s23e / 笔记本) :quant 1 :unit (s23f / 部))
        :op2 (s23g / monetary-quantity
            :quant 10000
            :unit (s23h / 美元)
            :ARG1-of (s23i / 提供-01
                :ARG0 (s23j / company :name (s23k / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 告知-01
        :ARG2 (s24c / 设计师 :mod (s24d / 五强) :ARG0-of (s24e / 剩下-01 :aspect state))
        :ARG1 (s24f / 进行-04
            :ARG0 (s24g / 挑战 :quant (s24h / 所有))
            :manner (s24i / 形式 :mod (s24j / 队制))
            :polarity -
            :temporal (s24k / 起 :op1 (s24l / 挑战 :mod (s24m / 本次)))
            :aspect state)
        :aspect performance)
    :ARG2 (s24n / and
        :op1 (s24o / 协助-01
            :ARG0 (s24p / 助手 :topic (s24q / 缝纫))
            :ARG1 s24c
            :purpose (s24r / 完成-01 :ARG0 s24c :ARG1 (s24s / 作品) :aspect performance)
            :temporal (s24t / 挑战 :mod (s24u / 其后))
            :reason (s24v / identity-91
                :ARG1 (s24w / 本季)
                :ARG2 (s24x / 赛季 :mod (s24y / 团体))
                :aspect state)
            :aspect performance)
        :op2 (s24z / identity-91
            :ARG1 s24p
            :ARG2 (s24a2 / 设计师
                :ARG1-of (s24b2 / 淘汰-01 :temporal (s24c2 / 早前) :aspect performance))
            :mod (s24d2 / 却)
            :aspect state)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 须-01
        :ARG0 (s25c / 设计师)
        :ARG1 (s25d / 设计-01
            :ARG0 s25c
            :ARG1 (s25e / 时装 :quant 1 :unit (s25f / 套) :topic (s25g / 封面 :mod (s25h / 杂志)))
            :affectee (s25i / magazine :name (s25j / name :op1 "美丽佳人"))
            :aspect performance)
        :place (s25k / 挑战 :mod (s25l / 本次))
        :aspect state)
    :op2 (s25m / have-91
        :ARG1 (s25n / 设计师 :mod (s25o / 每位))
        :ARG2 (s25p / and
            :op1 (s25q / 预算
                :ARG1-of (s25r / identity-91
                    :ARG2 (s25s / monetary-quantity :quant 250 :unit (s25t / 美元))
                    :aspect state))
            :op2 (s25u / 时间
                :ARG1-of (s25v / identity-91
                    :ARG2 (s25w / temporal-quantity :quant 1 :unit (s25x / 天))
                    :aspect state)))
        :purpose (s25y / 完成-01 :ARG0 s25n :ARG1 (s25z / 作品) :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 穿着-01
        :ARG0 (s26c / person :name (s26d / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26e / 设计-01 :mod (s26f / 优胜) :aspect performance)
        :aspect performance)
    :op2 (s26g / 刊载-01
        :ARG2 s26e
        :place (s26h / 封面
            :part-of (s26i / magazine
                :name (s26j / name :op1 "美丽佳人" :op2 "美国版")
                :mod (s26k / 号 :temporal (s26l / date-entity :year 2013 :month 5))))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 须-01
    :ARG0 (s27b / 设计师)
    :ARG1 (s27c / 前往-01
        :ARG0 s27b
        :ARG1 (s27d / 时尚之都
            :part-of (s27e / continent :name (s27f / name :op1 "欧洲"))
            :ARG1-of (s27g / identity-91
                :ARG2 (s27h / and
                    :op1 (s27i / city :name (s27j / name :op1 "伦敦"))
                    :op2 (s27k / city :name (s27l / name :op1 "巴黎"))
                    :op3 (s27m / city :name (s27n / name :op1 "柏林"))
                    :op4 (s27o / city :name (s27p / name :op1 "巴塞罗那")))
                :aspect state))
        :companion (s27q / 助手 :topic (s27r / 缝纫) :possessor s27b)
        :purpose (s27s / 汲取-01
            :ARG0 s27b
            :ARG1 (s27t / 灵感)
            :purpose (s27u / 设计-01
                :ARG0 s27b
                :ARG1 (s27v / 时装 :quant 1 :unit (s27w / 款) :mod (s27x / 高级) :mod (s27y / 定制))
                :aspect performance)
            :aspect performance)
        :mod (s27z / 分别)
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / contrast-91
    :ARG1 (s28b / and
        :op1 (s28c / identity-91
            :ARG1 (s28d / 挑战 :mod (s28e / 本次))
            :ARG2 (s28f / 生死战
                :ARG1-of (s28g / 给予-01
                    :ARG0 (s28h / 评审 :refer-number plural)
                    :ARG1 (s28i / 机会 :ord (s28j / ordinal-entity :value 2 :unit (s28k / 次)))
                    :ARG2 (s28l / person :name (s28m / name :op1 "Michelle"))
                    :aspect performance))
            :mod (s28n / 同样)
            :aspect state)
        :op2 (s28o / 运用-01
            :ARG0 s28l
            :ARG1 s28f
            :aspect performance)
        :op3 (s28p / 淘汰-01
            :ARG1 s28l
            :place (s28q / 挑战 :mod (s28r / 上场))
            :mod (s28s / 险)
            :aspect performance))
    :ARG2 (s28t / 须-01
        :ARG0 s28l
        :ARG1 (s28u / 留-01
            :ARG0 s28l
            :ARG1 (s28v / city :name (s28w / name :op1 "纽约市"))
            :purpose (s28x / 找寻-01 :ARG0 s28l :ARG1 (s28y / 灵感) :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / have-91
    :ARG1 (s29b / 设计师 :mod (s29c / 每位))
    :ARG2 (s29d / and
        :op1 (s29e / 预算
            :ARG1-of (s29f / identity-91
                :ARG2 (s29g / monetary-quantity :quant 1000 :unit (s29h / 美元))
                :aspect state))
        :op2 (s29i / 时间
            :ARG1-of (s29j / identity-91
                :ARG2 (s29k / temporal-quantity :quant 2 :unit (s29l / 天))
                :aspect state)))
    :purpose (s29m / 完成-01 :ARG0 s29b :ARG1 (s29n / 作品) :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / identity-91
        :ARG1 (s30c / 挑战 :mod (s30d / 本次))
        :ARG2 (s30e / 挑战 :mod (s30f / 本季) :mod (s30g / 最后) :quant 1 :unit (s30h / 场))
        :mod (s30i / 同样)
        :aspect state)
    :op2 (s30j / 选出-01
        :ARG0 (s30k / 评审 :refer-number plural)
        :ARG1 (s30l / 设计师
            :ARG0-of (s30m / 晋身-01 :ARG1 (s30n / 时装周) :aspect performance))
        :place s30c
        :mod (s30o / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 须-01
        :ARG0 (s31c / 设计师 :mod (s31d / 四强) :ARG0-of (s31e / 剩下-01 :aspect state))
        :ARG1 (s31f / 设计-01
            :ARG0 s31c
            :ARG1 (s31g / 系列
                :quant 1
                :unit (s31h / 个)
                :topic (s31i / 秋装)
                :ARG0-of (s31j / 包含-01
                    :ARG1 (s31k / 设计 :quant 12 :unit (s31l / 款))
                    :aspect state))
            :instrument (s31m / 预算
                :ARG1-of (s31n / identity-91
                    :ARG2 (s31o / monetary-quantity :quant 10000 :unit (s31p / 美元))
                    :aspect state))
            :duration (s31q / temporal-quantity :quant 4 :unit (s31r / 月))
            :aspect performance)
        :aspect state)
    :op2 (s31s / and
        :op1 (s31t / 拜访-01
            :ARG0 (s31u / person :name (s31v / name :op1 "提姆·冈恩"))
            :ARG1 s31c
            :mod (s31w / 亲自)
            :aspect performance)
        :op2 (s31x / 指导-01 :ARG0 s31u :ARG1 s31c :aspect performance)
        :temporal (s31y / 期间 :op1 (s31z / 工作))
        :mod (s31a2 / 并))
    :op3 (s31b2 / have-91
        :ARG1 s31c
        :ARG2 (s31c2 / 助手 :topic (s31d2 / 缝纫) :ARG0-of (s31e2 / 协助-01 :ARG1 s31c :purpose (s31f2 / 完成-01 :ARG0 s31c :ARG1 (s31g2 / 设计) :aspect performance) :aspect performance))
        :temporal (s31h2 / 后
            :op1 (s31i2 / 回到-01 :ARG0 s31c :ARG1 (s31j2 / city :name (s31k2 / name :op1 "纽约")) :aspect performance))
        :mod (s31l2 / 并)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / but-91
    :ARG2 (s32b / consecutive
        :op1 (s32c / 须-01
            :ARG0 (s32d / 设计师 :mod (s32e / 四强))
            :ARG1 (s32f / 展示-01
                :ARG0 s32d
                :ARG1 (s32g / 设计
                    :quant 3
                    :unit (s32h / 款)
                    :part-of (s32i / 系列 :possessor s32d))
                :ARG2 (s32j / 评审 :refer-number plural)
                :temporal (s32k / 后
                    :op1 (s32l / 回到-01 :ARG0 s32d :ARG1 (s32m / city :name (s32n / name :op1 "纽约")) :aspect performance))
                :aspect performance)
            :reason (s32o / 晋身-01
                :ARG0 (s32p / 人 :quant 3)
                :ARG1 (s32q / 时装周)
                :mod (s32r / 只有)
                :aspect performance)
            :aspect state)
        :op2 (s32s / 选出-01
            :ARG0 s32j
            :ARG1 (s32t / 设计师 :ARG0-of (s32u / 晋身-01 :ARG1 s32q :aspect performance))
            :mod (s32v / 并)
            :aspect performance)))

# ::snt 33
# sentence level graph:
(s33a / 须-01
    :ARG0 (s33b / 设计师 :mod (s33c / 三强))
    :ARG1 (s33d / consecutive
        :op1 (s33e / 继续-01
            :ARG0 s33b
            :ARG1 (s33f / 完成-01
                :ARG0 s33b
                :ARG1 (s33g / 工作 :mod (s33h / 准备) :topic (s33i / 系列 :mod (s33j / 时装周) :mod (s33k / 最后)))
                :aspect performance)
            :manner (s33l / 运用-01
                :ARG0 s33b
                :ARG1 (s33m / 时间 :ARG0-of (s33n / 剩下-01 :aspect state))
                :aspect performance)
            :aspect performance)
        :op2 (s33o / 试衣-01 :ARG0 s33b :affectee (s33p / 模特儿) :aspect performance)
        :op3 (s33q / 讨论-01
            :ARG0 s33b
            :companion (s33r / 造型师)
            :ARG1 (s33s / 设计 :topic (s33t / and :op1 (s33u / 发型) :op2 (s33v / 化妆)))
            :aspect performance)
        :op4 (s33w / 展示-01
            :ARG0 s33b
            :ARG1 (s33x / 系列 :mod (s33y / 时装) :possessor s33b)
            :place (s33z / 时装周)
            :temporal (s33a2 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 选出-01
        :ARG0 (s34c / 评审 :refer-number plural)
        :ARG1 (s34d / 冠军 :mod (s34e / 本季))
        :manner (s34f / 点出-01
            :ARG0 s34c
            :ARG1 (s34g / 优缺点 :part-of (s34h / 系列 :possessor s34c))
            :aspect performance)
        :mod (s34i / 并)
        :temporal (s34j / 最后)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / identity-91
        :ARG1 (s35c / 本集)
        :ARG2 (s35d / 回顾
            :topic (s35e / show
                :name (s35f / name :op1 "天桥" :op2 "骄子")
                :ord (s35g / ordinal-entity :value 11 :unit (s35h / 季))))
        :aspect state)
    :op2 (s35i / 回顾-01
        :ARG0 (s35j / 设计师
            :quant (s35k / 所有)
            :part-of (s35l / 第十一季))
        :ARG1 (s35m / 往事 :mod (s35n / 本季))
        :companion (s35o / 编辑
            :topic (s35p / 时尚)
            :mod (s35q / 高级)
            :ARG3-of (s35r / have-org-role-91
                :ARG2 (s35s / magazine :name (s35t / name :op1 "美丽佳人"))))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (s1e :overlap s1p)
               (document-creation-time :before s1p)
               (s1p :overlap s1i)
               (document-creation-time :before s2f)
               (s2f :overlap s2b)
               (s2f :overlap s2j)
               (document-creation-time :before s3b)
               (s3b :overlap s3k)
               (s3b :overlap s3v)
               (s3b :overlap s3d2)
               (document-creation-time :before s4a)
               (document-creation-time :before s5b)
               (s5b :overlap s5g2)
               (document-creation-time :before s6a)
               (document-creation-time :before s7b)
               (s7b :before s7g)
               (s7g :overlap s7l)
               (document-creation-time :before s8a)
               (s8a :overlap s8h)
               (document-creation-time :before s9b)
               (s9b :overlap s9n)
               (s9b :overlap s9p)
               (document-creation-time :before s10b)
               (s10b :overlap s10e)
               (s10b :overlap s10y)
               (document-creation-time :before s11b)
               (s11b :overlap s11p)
               (s11b :overlap s11x)
               (document-creation-time :before s12b)
               (s12b :overlap s12o)
               (document-creation-time :before s13b)
               (s13b :overlap s13p)
               (s13b :overlap s13z)
               (document-creation-time :before s14a)
               (s14a :overlap s14l)
               (document-creation-time :before s15b)
               (s15b :overlap s15p)
               (document-creation-time :before s16b)
               (s16b :before s16p)
               (document-creation-time :before s17b)
               (s17b :before s17k)
               (document-creation-time :before s18a)
               (s18q :before s18a)
               (document-creation-time :before s19b)
               (s19b :overlap s19l)
               (s19l :before s19v)
               (document-creation-time :before s20a)
               (document-creation-time :before s21b)
               (s21b :overlap s21g)
               (document-creation-time :before s22a)
               (document-creation-time :before s23a)
               (document-creation-time :before s24b)
               (s24b :overlap s24o)
               (document-creation-time :before s25b)
               (s25b :overlap s25m)
               (document-creation-time :before s26b)
               (s26b :overlap s26g)
               (document-creation-time :before s27a)
               (s27a :overlap s27c)
               (document-creation-time :before s28c)
               (s28c :overlap s28t)
               (document-creation-time :before s29a)
               (document-creation-time :before s30b)
               (s30b :overlap s30j)
               (document-creation-time :before s31b)
               (s31b :overlap s31t)
               (s31b :overlap s31b2)
               (document-creation-time :before s32c)
               (s32l :before s32c)
               (s32c :before s32s)
               (document-creation-time :before s33a)
               (s33e :before s33o)
               (s33o :before s33q)
               (s33q :before s33w)
               (document-creation-time :before s34b)
               (s34f :overlap s34b)
               (document-creation-time :before s35b)
               (s35b :overlap s35i))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1p)
            (author :full-affirmative s1y)
            (author :full-affirmative s1d)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s3b)
            (author :full-affirmative s3g)
            (author :full-affirmative s3k)
            (author :full-affirmative s3v)
            (author :full-affirmative s3d2)
            (author :full-affirmative s4a)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s5t)
            (author :full-affirmative s5w)
            (author :full-affirmative s5a2)
            (author :full-affirmative s5g2)
            (author :full-affirmative s5j2)
            (author :full-affirmative s5l2)
            (author :full-affirmative s6a)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-affirmative s6n)
            (author :full-affirmative s7b)
            (author :full-affirmative s7g)
            (author :full-affirmative s7h)
            (author :full-affirmative s7l)
            (author :full-affirmative s8a)
            (author :full-affirmative s8d)
            (author :full-affirmative s8h)
            (author :full-affirmative s8k)
            (author :full-affirmative s9b)
            (author :full-affirmative s9n)
            (author :full-affirmative s9p)
            (author :full-affirmative s9s)
            (author :full-affirmative s9t)
            (author :full-affirmative s10b)
            (author :full-affirmative s10e)
            (author :full-affirmative s10i)
            (author :full-affirmative s10s)
            (author :full-affirmative s10y)
            (author :full-affirmative s11b)
            (author :full-affirmative s11n)
            (author :full-affirmative s11p)
            (author :full-affirmative s11s)
            (author :full-affirmative s11t)
            (author :full-affirmative s11x)
            (author :full-affirmative s11y)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12h)
            (author :full-affirmative s12i)
            (author :full-affirmative s12o)
            (author :full-affirmative s12r)
            (author :full-affirmative s12v)
            (author :full-affirmative s12w)
            (author :full-affirmative s12a2)
            (author :full-affirmative s12b2)
            (author :full-affirmative s13b)
            (author :full-affirmative s13n)
            (author :full-affirmative s13p)
            (author :full-affirmative s13u)
            (author :full-affirmative s13v)
            (author :full-affirmative s13z)
            (author :full-affirmative s13c2)
            (author :full-affirmative s13g2)
            (author :full-affirmative s13i2)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14l)
            (author :full-affirmative s14o)
            (author :full-affirmative s15b)
            (author :full-affirmative s15n)
            (author :full-affirmative s15p)
            (author :full-affirmative s15s)
            (author :full-affirmative s15t)
            (author :full-affirmative s16b)
            (author :full-affirmative s16f)
            (author :full-negative s16k)
            (author :full-affirmative s16p)
            (author :full-affirmative s17b)
            (author :full-affirmative s17i)
            (author :full-affirmative s17k)
            (author :full-affirmative s18a)
            (author :full-affirmative s18e)
            (author :full-affirmative s18f)
            (author :full-affirmative s18k)
            (author :full-affirmative s18q)
            (author :full-affirmative s19b)
            (author :full-affirmative s19e)
            (author :full-affirmative s19h)
            (author :full-affirmative s19l)
            (author :full-affirmative s19q)
            (author :full-affirmative s19r)
            (author :full-affirmative s19v)
            (author :full-affirmative s19w)
            (author :full-affirmative s20a)
            (author :full-affirmative s20f)
            (author :full-affirmative s20g)
            (author :full-affirmative s21b)
            (author :full-affirmative s21d)
            (author :full-affirmative s21g)
            (author :full-affirmative s21j)
            (author :full-affirmative s21o)
            (author :full-affirmative s21s)
            (author :full-affirmative s21v)
            (author :full-affirmative s21y)
            (author :full-affirmative s21z)
            (author :full-affirmative s22a)
            (author :full-affirmative s22i)
            (author :full-affirmative s22p)
            (author :full-affirmative s23a)
            (author :full-affirmative s23i)
            (author :full-affirmative s24b)
            (author :full-negative s24f)
            (author :full-affirmative s24e)
            (author :full-affirmative s24o)
            (author :full-affirmative s24r)
            (author :full-affirmative s24v)
            (author :full-affirmative s24z)
            (author :full-affirmative s24b2)
            (author :full-affirmative s25b)
            (author :full-affirmative s25d)
            (author :full-affirmative s25m)
            (author :full-affirmative s25y)
            (author :full-affirmative s26b)
            (author :full-affirmative s26e)
            (author :full-affirmative s26g)
            (author :full-affirmative s27a)
            (author :full-affirmative s27c)
            (author :full-affirmative s27g)
            (author :full-affirmative s27s)
            (author :full-affirmative s27u)
            (author :full-affirmative s28c)
            (author :full-affirmative s28g)
            (author :full-affirmative s28o)
            (author :full-affirmative s28p)
            (author :full-affirmative s28t)
            (author :full-affirmative s28u)
            (author :full-affirmative s28x)
            (author :full-affirmative s29a)
            (author :full-affirmative s29m)
            (author :full-affirmative s30b)
            (author :full-affirmative s30j)
            (author :full-affirmative s30m)
            (author :full-affirmative s31b)
            (author :full-affirmative s31e)
            (author :full-affirmative s31f)
            (author :full-affirmative s31j)
            (author :full-affirmative s31t)
            (author :full-affirmative s31x)
            (author :full-affirmative s31b2)
            (author :full-affirmative s31e2)
            (author :full-affirmative s31f2)
            (author :full-affirmative s31i2)
            (author :full-affirmative s32c)
            (author :full-affirmative s32f)
            (author :full-affirmative s32l)
            (author :full-affirmative s32o)
            (author :full-affirmative s32s)
            (author :full-affirmative s32u)
            (author :full-affirmative s33a)
            (author :full-affirmative s33e)
            (author :full-affirmative s33f)
            (author :full-affirmative s33l)
            (author :full-affirmative s33n)
            (author :full-affirmative s33o)
            (author :full-affirmative s33q)
            (author :full-affirmative s33w)
            (author :full-affirmative s34b)
            (author :full-affirmative s34f)
            (author :full-affirmative s35b)
            (author :full-affirmative s35i))
    :coref ((s1s :same-entity s2c)
            (s2c :same-entity s3d)
            (s3d :same-entity s4f)
            (s4f :same-entity s7i)
            (s7i :same-entity s24w)
            (s24w :same-entity s34e)
            (s1s :same-entity s35e)
            (s3e :same-entity s12l)
            (s12l :same-entity s13b2)
            (s5g :same-entity s6j)
            (s6j :same-entity s25i)
            (s25i :same-entity s26i)
            (s26i :same-entity s35s)
            (s3t :same-entity s5g)
            (s5u :same-entity s21t)
            (s5b2 :same-entity s6o)
            (s7c :same-entity s8b)
            (s9q :same-entity s11q)
            (s16d :same-entity s17g)
            (s16i :same-entity s17c)
            (s28l :same-entity s17m)
            (s3e2 :same-entity s31u)
            (s9r :same-entity s11r)
            (s11r :same-entity s13t)
            (s13t :same-entity s15r)
            (s15r :same-entity s20e)
            (s24p :same-entity s27q)
            (s27q :same-entity s31c2)
            (s28h :same-entity s30k)
            (s30k :same-entity s32j)
            (s32j :same-entity s34c)
            (s30n :same-entity s32q)
            (s32q :same-entity s33z)
            (s28d :same-entity s30c)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1s / show
            :name (s1n / name :op1 "天桥" :op2 "骄子")
            :ord (s1o / ordinal-entity :value 11 :unit (s1u / 季)))
        :ARG2 (s1p / 节目
            :quant 1
            :unit (s1q / 个)
            :mod (s1m / 实境)
            :topic (s1c / 竞赛)
            :ARG0-of (s1y / 有关-01
                :ARG2 (s1d / 设计-01 :ARG1 (s1h / 时装) :aspect process)
                :aspect state))
        :aspect state)
    :op2 (s1f / 首播-01
        :ARG0 (s1g / country :name (s1n2 / name :op1 "美国"))
        :ARG1 s1s
        :temporal (s1t / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 有别-01
        :ARG0 (s2c / 本季)
        :ARG1 (s2d / 各季 :temporal (s2e / 以往))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2c
        :ARG2 (s2f / 赛季 :mod (s2g / 团体))
        :aspect state)
    :op3 (s2j / 进行-04
        :ARG0 (s2k / 挑战赛 :quant (s2q / 所有))
        :manner (s2m / 形式 :mod (s2n / 队制))
        :mod (s2o / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3h / 主持人 :place (s3b / 本季))
        :ARG2 (s3p / person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3i2 / identity-91 :ARG2 (s3m / 名模 :mod (s3s / 超级)) :aspect state))
        :mod (s3t / 同样)
        :aspect state)
    :op2 (s3d / 担任-01
        :ARG0 s3p
        :ARG1 (s3e / 评审 :mod (s3c / 常座))
        :companion (s3z / 总监
            :topic (s3k / 专栏 :mod (s3l / 时尚))
            :ARG3-of (s3o / have-org-role-91
                :ARG2 (s3g / magazine :name (s3n2 / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))))
        :aspect performance)
    :op3 (s3x / contrast-91
        :ARG1 (s3u / 取代-01
            :ARG0 (s3v / 设计师)
            :ARG1 (s3w / person :name (s3n3 / name :op1 "迈可·寇斯"))
            :place (s3y / 位置 :mod (s3q / 评审 :mod (s3c2 / 常座)))
            :temporal (s3r / 起 :op1 (s3b2 / 本季))
            :aspect performance)
        :ARG2 (s3j / identity-91
            :ARG1 (s3f / person :name (s3n4 / name :op1 "提姆·冈恩"))
            :ARG2 (s3k2 / 顾问 :mod (s3m2 / 指导) :affectee s3v)
            :aspect state)))

# ::snt 4
# sentence level graph:
(s4a / 争取-01
    :ARG0 (s4d / 设计师 :quant 16 :unit (s4u / 位))
    :ARG1 (s4t / 头衔 :mod (s4c / 冠军))
    :temporal (s4b / 本季)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 得到-01
    :ARG0 (s5d / 设计师 :mod (s5g / 冠军))
    :ARG1 (s5b / and
        :op1 (s5c / 专访-01
            :ARG0 (s5m / magazine :name (s5n / name :op1 "美丽佳人"))
            :ARG1 s5d
            :mod (s5t / 特别)
            :place (s5y / 内页 :mod (s5z / 杂志))
            :aspect performance)
        :op2 (s5e / vehicle
            :name (s5n2 / name :op1 "Lexus" :op2 "GS" :op3 "汽车")
            :quant 1
            :unit (s5u / 辆)
            :mod (s5x / 型 :temporal (s5w / date-entity :year 2013)))
        :op3 (s5f / and
            :op1 (s5h / 科技)
            :op2 (s5i / 设备)
            :ARG0-of (s5j / 价值-01
                :ARG1 (s5k / monetary-quantity :quant 50000 :unit (s5l / 美元))
                :aspect state)
            :ARG1-of (s5o / 提供-01
                :ARG0 (s5p / company :name (s5n3 / name :op1 "惠普公司"))
                :aspect performance))
        :op4 (s5q / 创业金
            :ARG1-of (s5r / identity-91
                :ARG2 (s5s / monetary-quantity :quant 100000 :unit (s5l2 / 美元))
                :aspect state)
            :ARG1-of (s5v / 提供-01
                :ARG0 (s5p2 / company :name (s5n4 / name :op1 "欧莱雅"))
                :aspect performance))
        :op5 (s5aa / 获得-01
            :ARG0 s5d
            :ARG1 (s5ab / 机会
                :ARG1-of (s5ac / identity-91
                    :ARG2 (s5ad / 销售-01
                        :ARG0 s5d
                        :ARG1 (s5ae / 成衣
                            :ARG1-of (s5af / 设计-01 :ARG0 s5d :aspect performance))
                        :place (s5ag / company :name (s5n5 / name :op1 "罗德与泰勒"))
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w / 胜出-01
            :companion (s6d / 设计师 :mod (s6c / 冠军))
            :aspect performance))
    :ARG1 (s6b / and
        :op1 (s6j / 机会
            :ARG1-of (s6i / identity-91
                :ARG2 (s6k / 刊登-01
                    :ARG1 (s6n / magazine :name (s6n1 / name :op1 "美丽佳人"))
                    :ARG2 s6m
                    :aspect performance)
                :aspect state))
        :op2 (s6q / monetary-quantity
            :quant 25000
            :unit (s6u / 美元)
            :ARG1-of (s6p / 提供-01
                :ARG0 (s6o / company :name (s6n2 / name :op1 "欧莱雅"))
                :aspect performance)))
    :mod (s6x / 并)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / consecutive
        :op1 (s7d / 来到-01
            :ARG0 (s7e / 设计师 :quant 16 :unit (s7u / 位))
            :ARG1 (s7n / city :name (s7n1 / name :op1 "纽约"))
            :aspect performance)
        :op2 (s7g / 告知-01
            :ARG2 s7e
            :ARG1 (s7i / identity-91
                :ARG1 (s7b / 本季)
                :ARG2 (s7s / 赛季 :mod (s7t / 团体))
                :aspect state)
            :aspect performance))
    :op2 (s7h / 分为-01
        :ARG0 (s7j / 节目组)
        :ARG1 s7e
        :ARG2 (s7k / 队 :quant 2)
        :temporal (s7l / 事先)
        :mod (s7m / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 须-01
    :ARG0 (s8d / 设计师 :mod (s8m / 每位))
    :ARG1 (s8w / 为-02
        :ARG0 (s8c / city :name (s8n / name :op1 "纽约"))
        :ARG1 (s8l / 灵感)
        :purpose (s8e / 设计-01
            :ARG0 s8d
            :ARG1 (s8s / 时装
                :quant 1
                :unit (s8u / 款)
                :ARG0-of (s8r / 代表-01
                    :ARG1 (s8f / 风格 :mod (s8g / 设计) :possessor s8d)
                    :aspect state))
            :aspect performance)
        :aspect state)
    :place (s8p / 挑战 :mod (s8b / 本次))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9d / 设计师 :part (s9t / 每队))
        :ARG2 (s9b / and
            :op1 (s9y / 预算
                :ARG1-of (s9i / identity-91
                    :ARG2 (s9q / monetary-quantity :quant 1000 :unit (s9u / 美元))
                    :aspect state))
            :op2 (s9z / 时间
                :ARG1-of (s9j / identity-91
                    :ARG2 (s9r / temporal-quantity :quant 1 :unit (s9v / 天))
                    :aspect state)))
        :purpose (s9c / 完成-01 :ARG0 s9d :ARG1 (s9w / 作品) :aspect performance)
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9o / 优胜者)
        :ARG1 (s9x / 权
            :mod (s9e / 豁免-01
                :ARG1 (s9f / 淘汰-01
                    :place (s9k / 挑战 :mod (s9l / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 须-01
        :ARG0 (s10d / 设计师 :part (s10t / 每队))
        :ARG1 (s10c / 设计-01
            :ARG0 s10d
            :affectee (s10e / 俱乐部
                :mod (s10f / 乒乓)
                :mod (s10g / 社交)
                :ARG1-of (s10h / 创办-01
                    :ARG0 (s10p / person
                        :name (s10n / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i / identity-91
                            :ARG2 (s10j / 演员 :ARG0-of (s10k / 知名-01 :aspect state))
                            :aspect state))
                    :aspect performance))
            :ARG1 (s10m / 制服
                :quant 5
                :unit (s10u / 款)
                :mod (s10w / 工作)
                :ARG0-of (s10x / 包含-01
                    :ARG1 (s10y / and
                        :op1 (s10z / 侍应服 :mod (s10aa / 男))
                        :op2 (s10ab / 侍应服 :mod (s10ac / 女))
                        :op3 (s10ad / 球童服))
                    :aspect state))
            :aspect performance)
        :aspect state)
    :op2 (s10q / 采用-01
        :ARG0 (s10r / 挑战 :mod (s10s / 本次))
        :ARG1 (s10v / and
            :op1 (s10ae / 模特儿 :mod (s10af / 女) :quant 3 :unit (s10ag / 名))
            :op2 (s10ah / 模特儿 :mod (s10ai / 男) :quant 2 :unit (s10aj / 名)))
        :mod (s10ak / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11d / 设计师 :part (s11t / 每队))
        :ARG2 (s11b / and
            :op1 (s11y / 预算
                :ARG1-of (s11i / identity-91
                    :ARG2 (s11q / monetary-quantity :quant 500 :unit (s11u / 美元))
                    :aspect state))
            :op2 (s11z / 时间
                :ARG1-of (s11j / identity-91
                    :ARG2 (s11r / temporal-quantity :quant 1 :unit (s11v / 天))
                    :aspect state)))
        :purpose (s11c / 完成-01 :ARG0 s11d :ARG1 (s11w / 作品) :aspect performance)
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11o / 优胜者)
        :ARG1 (s11x / 权
            :mod (s11e / 豁免-01
                :ARG1 (s11f / 淘汰-01
                    :place (s11k / 挑战 :mod (s11l / 下一场))
                    :aspect process)
                :aspect process))
        :mod (s11n / 不仅)
        :aspect performance)
    :op3 (s11za / 作为-02
        :ARG0 (s11zb / 设计-01 :ARG0 s11o :mod (s11zc / 优胜) :aspect performance)
        :ARG1 (s11zd / 制服
            :mod (s11ze / 工作)
            :possessor (s11s / organization :name (s11n2 / name :op1 "SPiN")))
        :mod (s11m / 并)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 须-01
        :ARG0 (s12d / 设计师 :part (s12t / 队 :quant 2))
        :ARG1 (s12c / 设计-01
            :ARG0 s12d
            :affectee (s12p / person :name (s12n / name :op1 "海蒂" :op2 "·" :op3 "克隆"))
            :ARG1 (s12l / 礼服
                :quant 2
                :unit (s12u / 款)
                :ARG1-of (s12y / 用作-01
                    :purpose (s12w / 宣传-01
                        :ARG1 (s12r / product
                            :name (s12n2 / name :op1 "Surprise")
                            :mod (s12k / 香水品牌)
                            :possessor s12p)
                        :aspect performance)
                    :aspect state))
            :aspect performance)
        :aspect state)
    :op2 (s12e / 须-01
        :ARG0 (s12f / 设计师 :part (s12g / 每队))
        :ARG1 (s12h / 设计-01
            :ARG0 s12f
            :ARG1 (s12i / and
                :op1 (s12j / 礼服
                    :quant 4
                    :unit (s12v / 款)
                    :ARG1-of (s12z / 用作-01
                        :purpose (s12aa / 拍摄-01 :ARG1 (s12ab / 电视广告) :aspect performance)
                        :aspect state))
                :op2 (s12m / 礼服
                    :quant 2
                    :unit (s12x / 款)
                    :ARG1-of (s12ac / 用作-01
                        :purpose (s12ad / 出席-01
                            :ARG1 (s12ae / 发布会 :topic (s12af / 香水))
                            :aspect performance)
                        :aspect state)))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13d / 设计师 :part (s13t / 每队))
        :ARG2 (s13b / and
            :op1 (s13y / 预算
                :ARG1-of (s13i / identity-91
                    :ARG2 (s13q / monetary-quantity :quant 1200 :unit (s13u / 美元))
                    :aspect state))
            :op2 (s13z / 时间
                :ARG1-of (s13j / identity-91
                    :ARG2 (s13r / temporal-quantity :quant 1 :unit (s13v / 天))
                    :aspect state)))
        :purpose (s13c / 完成-01 :ARG0 s13d :ARG1 (s13w / 作品) :aspect performance)
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13o / 设计师 :quant 2 :unit (s13x / 位) :mod (s13e / 优胜))
        :ARG1 (s13k / 权
            :mod (s13l / 豁免-01
                :ARG1 (s13m / 淘汰-01
                    :place (s13n / 挑战 :mod (s13p / 下一场))
                    :aspect process)
                :aspect process))
        :mod (s13s / 不仅)
        :aspect performance)
    :op3 (s13aa / 穿-01
        :ARG0 (s13ab / person :name (s13ac / name :op1 "海迪"))
        :ARG1 (s13ad / 设计-01 :quant 2 :unit (s13ae / 款) :mod (s13af / 优胜) :aspect performance)
        :purpose (s13ag / and
            :op1 (s13ah / 拍摄-01 :ARG1 (s13ai / 电视广告) :aspect performance)
            :op2 (s13aj / 出席-01
                :ARG1 (s13ak / 发布会 :topic (s13al / 香水))
                :aspect performance))
        :mod (s13am / 并)
        :mod (s13an / 分别)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 须-01
    :ARG0 (s14d / 设计师 :part (s14t / 每队))
    :ARG1 (s14w / 作为-01
        :ARG1 (s14b / and
            :op1 (s14c / 花)
            :op2 (s14e / 素材 :mod (s14f / 五金)))
        :ARG2 (s14m / 材料 :place (s14p / 挑战 :mod (s14q / 本次)))
        :purpose (s14s / 设计-01
            :ARG0 s14d
            :ARG1 (s14x / 系列
                :quant 1
                :unit (s14u / 个)
                :ARG0-of (s14i / 包含-01
                    :ARG1 (s14j / 设计-01 :quant 6 :unit (s14v / 款) :aspect performance)
                    :aspect state))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15d / 设计师 :part (s15t / 每队))
        :ARG2 (s15b / and
            :op1 (s15y / 预算
                :ARG1-of (s15i / identity-91
                    :ARG2 (s15q / monetary-quantity :quant 2500 :unit (s15u / 美元))
                    :aspect state))
            :op2 (s15z / 时间
                :ARG1-of (s15j / identity-91
                    :ARG2 (s15r / temporal-quantity :quant 2 :unit (s15v / 天))
                    :aspect state)))
        :purpose (s15c / 完成-01 :ARG0 s15d :ARG1 (s15w / 作品) :aspect performance)
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15o / 优胜者)
        :ARG1 (s15x / 权
            :mod (s15e / 豁免-01
                :ARG1 (s15f / 淘汰-01
                    :place (s15k / 挑战 :mod (s15l / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 选择-01
        :ARG0 (s16d / 设计师
            :part-of (s16m / organization :name (s16n / name :op1 "梦之队")))
        :ARG1 (s16q / 队员
            :quant 2
            :unit (s16u / 名)
            :part-of (s16r / organization :name (s16n2 / name :op1 "保持真我队"))
            :ARG0-of (s16j / 加入-01 :ARG1 s16m :aspect performance))
        :place (s16p / 挑战 :mod (s16t / 本次))
        :reason (s16w / 均
            :polarity -
            :ARG1 (s16x / 人数 :part (s16y / 队 :quant 2)))
        :aspect performance)
    :op2 (s16c / 选择-01
        :ARG0 s16m
        :ARG1 (s16e / and
            :op1 (s16f / person :name (s16n3 / name :op1 "Layana"))
            :op2 (s16g / person :name (s16n4 / name :op1 "Stanley")))
        :mod (s16h / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / consecutive
    :op1 (s17b / 选择-01
        :ARG0 (s17m / organization :name (s17n / name :op1 "保持真我队"))
        :ARG1 (s17q / 队员
            :quant 1
            :unit (s17u / 名)
            :part-of (s17r / organization :name (s17n2 / name :op1 "梦之队"))
            :ARG0-of (s17j / 加入-01 :ARG1 s17m :aspect performance))
        :mod (s17t / 同样)
        :mod (s17w / 并)
        :aspect performance)
    :op2 (s17c / 选择-01
        :ARG0 (s17h / individual-person :refer-person 3rd :refer-number plural)
        :ARG1 (s17p / person :name (s17n3 / name :op1 "Michelle"))
        :mod (s17x / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 须-01
    :ARG0 (s18d / 设计师
        :mod (s18m / 十强)
        :part (s18t / 每队)
        :ARG0-of (s18r / 剩下-01 :aspect state))
    :ARG1 (s18w / 作为-01
        :ARG1 (s18j / 胶带)
        :ARG2 (s18k / 材料 :place (s18p / 挑战 :mod (s18q / 本次)))
        :purpose (s18s / 设计-01
            :ARG0 s18d
            :ARG1 (s18l / 礼裙
                :quant 1
                :unit (s18u / 款)
                :topic (s18v / 晚会 :mod (s18x / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18h / 后
        :op1 (s18e / 选择-01
            :ARG0 s18d
            :ARG1 (s18f / 拍档 :possessor s18d)
            :mod (s18g / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / have-91
        :ARG1 (s19d / 设计师)
        :ARG2 (s19t / 时间
            :ARG0-of (s19u / 不足-01
                :ARG2 (s19q / temporal-quantity :quant 1 :unit (s19v / 天))
                :aspect state))
        :purpose (s19c / 完成-01 :ARG0 s19d :ARG1 (s19w / 作品) :aspect performance)
        :place (s19p / 挑战 :mod (s19x / 本次))
        :aspect state)
    :op2 (s19e / 前往-01
        :ARG0 s19d
        :ARG1 (s19f / 晚会
            :mod (s19g / 毕业)
            :place (s19h / 学校 :mod (s19i / 某)))
        :temporal (s19j / 晚上)
        :mod (s19k / 更)
        :purpose (s19l / 展示-01
            :ARG0 s19d
            :ARG1 (s19m / 设计-01 :ARG0 s19d :aspect performance)
            :recipient (s19n / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19o / 投选-00
        :ARG0 s19n
        :ARG1 (s19r / 设计-01
            :ARG0 s19d
            :ARG1-of (s19s / 心爱-01 :ARG0 s19n :aspect state)
            :aspect performance)
        :manner (s19y / 方式 :topic (s19z / 投票))
        :mod (s19aa / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20o / 优胜者 :place (s20p / 挑战 :mod (s20q / 本次)))
    :ARG1 (s20x / 权
        :mod (s20e / 豁免-01
            :ARG1 (s20f / 淘汰-01
                :place (s20k / 挑战
                    :mod (s20l / 下一场)
                    :ord (s20r / ordinal-entity
                        :value 1
                        :mod (s20s / 最后)
                        :range (s20t / 本季)
                        :unit (s20u / 个)))
                :aspect process)
            :aspect process))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 须-01
        :ARG0 (s21d / 设计师)
        :ARG1 (s21c / 队 :mod (s21e / 人 :quant 2))
        :aspect state)
    :op2 (s21f / 须-01
        :ARG0 (s21g / 设计师 :part (s21h / 每队))
        :ARG1 (s21i / 为-02
            :ARG0 (s21j / museum :name (s21n / name :op1 "所罗门·R·古根汉美术馆"))
            :ARG1 (s21k / 灵感)
            :purpose (s21l / and
                :op1 (s21m / 运用-01
                    :ARG0 s21g
                    :ARG1 (s21o / 软件
                        :mod (s21p / 布料设计)
                        :ARG1-of (s21q / 提供-01
                            :ARG0 (s21r / company :name (s21n2 / name :op1 "惠普公司"))
                            :aspect performance))
                    :purpose (s21s / 设计-01
                        :ARG0 s21g
                        :ARG1 (s21t / 布料 :mod (s21u / 花纹))
                        :aspect performance)
                    :aspect performance)
                :op2 (s21v / 运用-01
                    :ARG0 s21g
                    :ARG1 (s21w / 布料 :possessor s21g)
                    :purpose (s21x / 设计-01
                        :ARG0 s21g
                        :ARG1 (s21y / and
                            :op1 (s21z / 时装 :quant 1 :unit (s21aa / 款) :mod (s21ab / 前卫派))
                            :op2 (s21ac / 成衣 :quant 1 :unit (s21ad / 款)))
                        :aspect performance)
                    :mod (s21ae / 并)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / have-91
    :ARG1 (s22d / 设计师 :part (s22t / 每队))
    :ARG2 (s22b / and
        :op1 (s22y / 预算
            :ARG1-of (s22i / identity-91
                :ARG2 (s22q / monetary-quantity :quant 200 :unit (s22u / 美元))
                :aspect state)
            :purpose (s22p / 购买-01
                :ARG0 s22d
                :ARG1 (s22l / 布料 :mod (s22m / 其他))
                :aspect performance))
        :op2 (s22z / 时间
            :ARG1-of (s22j / identity-91
                :ARG2 (s22r / temporal-quantity :quant 2 :unit (s22v / 天))
                :aspect state)))
    :purpose (s22c / 完成-01 :ARG0 s22d :ARG1 (s22w / 作品) :aspect performance)
    :mod (s22x / 并)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (s23o / 优胜者)
    :ARG1 (s23b / and
        :op1 (s23c / 计算机 :quant 1 :unit (s23u / 部) :mod (s23m / 笔记本))
        :op2 (s23q / monetary-quantity
            :quant 10000
            :unit (s23v / 美元)
            :ARG1-of (s23p / 提供-01
                :ARG0 (s23r / company :name (s23n / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / contrast-91
    :ARG1 (s24b / but-91
        :ARG1 (s24c / 告知-01
            :ARG2 (s24d / 设计师
                :mod (s24m / 五强)
                :ARG0-of (s24r / 剩下-01 :aspect state))
            :ARG1 (s24e / 进行-04
                :ARG0 (s24f / 挑战 :quant (s24q / 所有))
                :manner (s24g / 形式 :mod (s24h / 队制))
                :polarity -
                :temporal (s24i / 起 :op1 (s24j / 挑战 :mod (s24k / 本次)))
                :aspect state)
            :aspect performance)
        :ARG2 (s24l / 协助-02
            :ARG0 (s24n / 助手 :topic (s24o / 缝纫))
            :ARG1 (s24p / 设计师)
            :ARG2 (s24s / 完成-01 :ARG0 s24p :ARG1 (s24t / 作品) :aspect performance)
            :place (s24u / 挑战 :mod (s24v / 其后))
            :reason (s24w / identity-91
                :ARG1 (s24x / 本季)
                :ARG2 (s24y / 赛季 :mod (s24z / 团体))
                :aspect state)
            :aspect performance))
    :ARG2 (s24aa / identity-91
        :ARG1 s24n
        :ARG2 (s24ab / 设计师
            :ARG1-of (s24ac / 淘汰-01 :temporal (s24ad / 早前) :aspect performance))
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 设计-01
        :ARG0 (s25d / 设计师)
        :affectee (s25m / magazine :name (s25n / name :op1 "美丽佳人"))
        :ARG1 (s25s / 时装
            :quant 1
            :unit (s25u / 套)
            :mod (s25v / 封面 :mod (s25w / 杂志)))
        :place (s25p / 挑战 :mod (s25q / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25e / 设计师 :mod (s25t / 每位))
        :ARG2 (s25i / and
            :op1 (s25y / 预算
                :ARG1-of (s25j / identity-91
                    :ARG2 (s25k / monetary-quantity :quant 250 :unit (s25x / 美元))
                    :aspect state))
            :op2 (s25z / 时间
                :ARG1-of (s25l / identity-91
                    :ARG2 (s25o / temporal-quantity :quant 1 :unit (s25r / 天))
                    :aspect state)))
        :purpose (s25c / 完成-01 :ARG0 s25e :ARG1 (s25aa / 作品) :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 穿-01
        :ARG0 (s26p / person :name (s26n / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26d / 设计-01 :mod (s26m / 优胜) :aspect performance)
        :aspect performance)
    :op2 (s26c / 刊载-01
        :ARG0 (s26f / 封面
            :part-of (s26g / magazine :name (s26n2 / name :op1 "美丽佳人" :op2 "美国版")))
        :ARG1 s26d
        :temporal (s26t / date-entity :year 2013 :month 5)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 须-01
    :ARG0 (s27d / 设计师)
    :ARG1 (s27b / 前往-01
        :ARG0 s27d
        :companion (s27c / 助手 :topic (s27e / 缝纫) :possessor s27d)
        :ARG1 (s27f / 时尚之都
            :place (s27g / continent :name (s27n / name :op1 "欧洲"))
            :ARG1-of (s27h / identity-91
                :ARG2 (s27i / and
                    :op1 (s27j / city :name (s27n1 / name :op1 "伦敦"))
                    :op2 (s27k / city :name (s27n2 / name :op1 "巴黎"))
                    :op3 (s27l / city :name (s27n3 / name :op1 "柏林"))
                    :op4 (s27o / city :name (s27n4 / name :op1 "巴塞罗那")))
                :aspect state))
        :mod (s27m / 分别)
        :purpose (s27p / 汲取-01
            :ARG0 s27d
            :ARG1 (s27q / 灵感)
            :purpose (s27r / 设计-01
                :ARG0 s27d
                :ARG1 (s27s / 时装 :quant 1 :unit (s27u / 款) :mod (s27v / 高级定制))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / contrast-91
    :ARG1 (s28b / 运用-01
        :ARG0 (s28m / person
            :name (s28n / name :op1 "Michelle")
            :ARG1-of (s28d / 淘汰-01
                :mod (s28x / 险)
                :place (s28y / 挑战 :mod (s28z / 上场))
                :aspect performance))
        :ARG1 (s28f / 生死战
            :ARG0-of (s28g / 给予-01
                :ARG0 (s28h / 评审 :refer-number plural)
                :ARG2 s28m
                :ARG1 (s28i / 机会 :ord (s28j / ordinal-entity :value 2 :unit (s28k / 次)))
                :aspect performance))
        :place (s28p / 挑战 :mod (s28q / 本次))
        :mod (s28r / 同样)
        :aspect performance)
    :ARG2 (s28s / 须-01
        :ARG0 s28m
        :ARG1 (s28t / 留-01
            :ARG0 s28m
            :ARG1 (s28u / city :name (s28n2 / name :op1 "纽约市"))
            :purpose (s28v / 找寻-01 :ARG0 s28m :ARG1 (s28w / 灵感) :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / have-91
    :ARG1 (s29d / 设计师 :mod (s29t / 每位))
    :ARG2 (s29b / and
        :op1 (s29y / 预算
            :ARG1-of (s29i / identity-91
                :ARG2 (s29q / monetary-quantity :quant 1000 :unit (s29u / 美元))
                :aspect state))
        :op2 (s29z / 时间
            :ARG1-of (s29j / identity-91
                :ARG2 (s29r / temporal-quantity :quant 2 :unit (s29v / 天))
                :aspect state)))
    :purpose (s29c / 完成-01 :ARG0 s29d :ARG1 (s29w / 作品) :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / identity-91
        :ARG1 (s30c / 挑战 :mod (s30d / 本次))
        :ARG2 (s30e / 挑战
            :ord (s30f / ordinal-entity
                :value 1
                :mod (s30g / 最后)
                :range (s30h / 本季)
                :unit (s30u / 场)))
        :mod (s30i / 同样)
        :aspect state)
    :op2 (s30j / 选出-01
        :ARG0 (s30k / 评审 :refer-number plural)
        :ARG1 (s30l / 设计师
            :ARG0-of (s30m / 晋身-00 :ARG1 (s30n / 时装周) :aspect performance))
        :place s30c
        :mod (s30o / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 须-01
        :ARG0 (s31d / 设计师
            :mod (s31m / 四强)
            :ARG0-of (s31r / 剩下-01 :aspect state))
        :ARG1 (s31c / 运用-01
            :ARG0 s31d
            :ARG1 (s31e / 预算
                :ARG1-of (s31f / identity-91
                    :ARG2 (s31g / monetary-quantity :quant 10000 :unit (s31u / 美元))
                    :aspect state))
            :purpose (s31h / 设计-01
                :ARG0 s31d
                :ARG1 (s31i / 系列
                    :quant 1
                    :unit (s31v / 个)
                    :topic (s31j / 秋装)
                    :ARG0-of (s31k / 包含-01
                        :ARG1 (s31l / 设计-01 :quant 12 :unit (s31w / 款) :aspect performance)
                        :aspect state))
                :aspect performance)
            :duration (s31n / temporal-quantity :quant 4 :unit (s31x / 月))
            :aspect performance)
        :aspect state)
    :op2 (s31o / and
        :op1 (s31p / 拜访-01
            :ARG0 (s31q / person :name (s31n2 / name :op1 "提姆·冈恩"))
            :ARG1 s31d
            :mod (s31y / 亲自)
            :mod (s31aa / 并)
            :aspect performance)
        :op2 (s31s / 指导-02
            :ARG0 s31q
            :ARG1 s31d
            :aspect performance)
        :temporal (s31t / 期间 :op1 (s31z / 工作-01 :aspect process)))
    :op3 (s31ab / 协助-02
        :ARG0 (s31ac / 助手 :topic (s31ad / 缝纫))
        :ARG1 (s31ae / 设计师)
        :ARG2 (s31af / 完成-01
            :ARG0 s31ae
            :ARG1 (s31ag / 设计-01 :aspect performance)
            :aspect performance)
        :temporal (s31ah / 后
            :op1 (s31ai / 回到-01
                :ARG0 s31ae
                :ARG1 (s31aj / city :name (s31n3 / name :op1 "纽约"))
                :aspect performance))
        :mod (s31ak / 并)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / but-91
    :ARG2 (s32b / and
        :op1 (s32c / 须-01
            :ARG0 (s32d / 设计师 :mod (s32m / 四强))
            :ARG1 (s32e / 展示-01
                :ARG0 s32d
                :ARG1 (s32f / 设计-01
                    :quant 3
                    :unit (s32u / 款)
                    :part-of (s32g / 系列 :possessor s32d)
                    :aspect performance)
                :recipient (s32h / 评审 :refer-number plural)
                :aspect performance)
            :temporal (s32i / 后
                :op1 (s32j / 回到-01
                    :ARG0 s32d
                    :ARG1 (s32k / city :name (s32n / name :op1 "纽约"))
                    :aspect performance))
            :reason (s32l / 晋身-00
                :ARG0 (s32q / 人 :quant 3)
                :ARG1 (s32o / 时装周)
                :mod (s32p / 只有)
                :aspect performance)
            :aspect state)
        :op2 (s32r / 选出-01
            :ARG0 s32h
            :ARG1 (s32s / 设计师
                :ARG0-of (s32t / 晋身-00 :ARG1 s32o :aspect performance))
            :mod (s32v / 并)
            :aspect performance)))

# ::snt 33
# sentence level graph:
(s33a / 须-01
    :ARG0 (s33d / 设计师 :mod (s33m / 三强))
    :ARG1 (s33b / and
        :op1 (s33c / 运用-01
            :ARG0 s33d
            :ARG1 (s33e / 时间 :ARG0-of (s33f / 剩下-01 :aspect state))
            :purpose (s33g / 继续-01
                :ARG0 s33d
                :ARG1 (s33h / 完成-01
                    :ARG0 s33d
                    :ARG1 (s33i / 工作
                        :mod (s33j / 准备)
                        :topic (s33k / 系列 :mod (s33l / 时装周) :mod (s33n / 最后)))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s33o / 试衣-01 :ARG0 s33d :affectee (s33p / 模特儿) :aspect performance)
        :op3 (s33q / 讨论-01
            :ARG0 s33d
            :companion (s33r / 造型师)
            :ARG1 (s33s / 设计
                :topic (s33t / and :op1 (s33u / 发型) :op2 (s33v / 化妆)))
            :aspect performance)
        :op4 (s33w / 展示-01
            :ARG0 s33d
            :ARG1 (s33x / 系列 :mod (s33y / 时装) :possessor s33d)
            :place (s33z / 时装周)
            :temporal (s33aa / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / 选出-01
    :ARG0 (s34b / 评审 :refer-number plural)
    :ARG1 (s34c / 冠军 :place (s34d / 本季))
    :manner (s34e / 点出-01
        :ARG0 s34b
        :ARG1 (s34f / and
            :op1 (s34g / 优点 :part-of (s34i / 系列 :possessor s34b))
            :op2 (s34h / 缺点 :part-of s34i))
        :aspect performance)
    :temporal (s34j / 最后)
    :mod (s34k / 并)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / identity-91
        :ARG1 (s35c / 本集)
        :ARG2 (s35d / 回顾-01 :ARG1 (s35e / 第十一季) :aspect performance)
        :aspect state)
    :op2 (s35f / 回顾-01
        :ARG0 (s35g / 设计师 :quant (s35q / 所有) :mod (s35h / 第十一季))
        :ARG1 (s35i / 往事 :place (s35j / 本季))
        :companion (s35k / 编辑
            :mod (s35l / 高级)
            :topic (s35m / 时尚)
            :ARG3-of (s35n / have-org-role-91
                :ARG2 (s35o / magazine :name (s35p / name :op1 "美丽佳人"))))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1t :overlap s1f)
               (s1f :overlap s1i)
               (s1i :overlap s1y)
               (s1y :overlap s1d)
               (document-creation-time :before s2i)
               (s2i :overlap s2b)
               (s2i :overlap s2j)
               (document-creation-time :before s3d)
               (s3d :overlap s3i)
               (s3d :overlap s3u)
               (s3d :overlap s3j)
               (document-creation-time :before s4a)
               (document-creation-time :before s5a)
               (s5a :overlap s5c)
               (s5a :overlap s5o)
               (s5a :overlap s5v)
               (s5a :overlap s5aa)
               (s5aa :overlap s5ad)
               (document-creation-time :before s6a)
               (s6a :overlap s6w)
               (s6a :overlap s6k)
               (s6a :overlap s6p)
               (document-creation-time :before s7d)
               (s7d :before s7g)
               (s7g :overlap s7i)
               (s7d :overlap s7h)
               (document-creation-time :before s8a)
               (s8a :overlap s8w)
               (s8w :overlap s8e)
               (document-creation-time :before s9h)
               (s9h :overlap s9c)
               (s9h :overlap s9g)
               (s9g :overlap s9e)
               (s9e :overlap s9f)
               (document-creation-time :before s10b)
               (s10b :overlap s10c)
               (s10c :overlap s10h)
               (s10c :overlap s10x)
               (s10b :overlap s10q)
               (document-creation-time :before s11h)
               (s11h :overlap s11c)
               (s11h :overlap s11g)
               (s11g :overlap s11e)
               (s11e :overlap s11f)
               (s11g :overlap s11za)
               (document-creation-time :before s12b)
               (s12b :overlap s12c)
               (s12c :overlap s12y)
               (s12y :overlap s12w)
               (s12b :overlap s12e)
               (s12e :overlap s12h)
               (s12h :overlap s12z)
               (s12z :overlap s12aa)
               (s12h :overlap s12ac)
               (s12ac :overlap s12ad)
               (document-creation-time :before s13h)
               (s13h :overlap s13c)
               (s13h :overlap s13g)
               (s13g :overlap s13l)
               (s13l :overlap s13m)
               (s13g :overlap s13aa)
               (s13aa :overlap s13ah)
               (s13aa :overlap s13aj)
               (document-creation-time :before s14a)
               (s14a :overlap s14w)
               (s14w :overlap s14s)
               (s14s :overlap s14i)
               (document-creation-time :before s15h)
               (s15h :overlap s15c)
               (s15h :overlap s15g)
               (s15g :overlap s15e)
               (s15e :overlap s15f)
               (document-creation-time :before s16b)
               (s16b :overlap s16j)
               (s16b :before s16c)
               (s16b :overlap s16w)
               (document-creation-time :before s17b)
               (s17b :overlap s17j)
               (s17b :before s17c)
               (document-creation-time :before s18a)
               (s18a :overlap s18w)
               (s18w :overlap s18s)
               (s18e :before s18a)
               (document-creation-time :before s19b)
               (s19b :overlap s19c)
               (s19b :before s19e)
               (s19e :overlap s19l)
               (s19e :overlap s19o)
               (document-creation-time :before s20a)
               (s20a :overlap s20e)
               (s20e :overlap s20f)
               (document-creation-time :before s21b)
               (s21b :overlap s21f)
               (s21f :overlap s21i)
               (s21i :overlap s21m)
               (s21m :overlap s21s)
               (s21m :overlap s21q)
               (s21i :overlap s21v)
               (s21v :overlap s21x)
               (document-creation-time :before s22a)
               (s22a :overlap s22c)
               (s22a :overlap s22p)
               (document-creation-time :before s23a)
               (s23a :overlap s23p)
               (document-creation-time :before s24c)
               (s24c :overlap s24e)
               (s24c :overlap s24l)
               (s24l :overlap s24s)
               (s24c :overlap s24aa)
               (s24aa :overlap s24ac)
               (document-creation-time :before s25b)
               (s25b :overlap s25h)
               (s25h :overlap s25c)
               (document-creation-time :before s26b)
               (s26t :overlap s26c)
               (s26b :before s26c)
               (document-creation-time :before s27a)
               (s27a :overlap s27b)
               (s27b :overlap s27p)
               (s27p :overlap s27r)
               (document-creation-time :before s28b)
               (s28b :overlap s28g)
               (s28d :before s28b)
               (s28b :overlap s28s)
               (s28s :overlap s28t)
               (s28t :overlap s28v)
               (document-creation-time :before s29a)
               (s29a :overlap s29c)
               (document-creation-time :before s30b)
               (s30b :overlap s30j)
               (s30j :overlap s30m)
               (document-creation-time :before s31b)
               (s31b :overlap s31c)
               (s31c :overlap s31h)
               (s31b :overlap s31p)
               (s31p :overlap s31s)
               (s31s :overlap s31z)
               (s31b :before s31ab)
               (s31ai :before s31ab)
               (s31ab :overlap s31af)
               (document-creation-time :before s32c)
               (s32j :before s32c)
               (s32c :overlap s32e)
               (s32c :overlap s32l)
               (s32c :overlap s32r)
               (document-creation-time :before s33a)
               (s33a :overlap s33c)
               (s33c :before s33o)
               (s33o :before s33q)
               (s33q :before s33w)
               (s33c :overlap s33g)
               (document-creation-time :before s34a)
               (s34a :overlap s34e)
               (document-creation-time :before s35b)
               (s35b :overlap s35d)
               (s35b :overlap s35f))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1y)
            (author :full-affirmative s1d)
            (author :full-affirmative s1f)
            (author :full-affirmative s2b)
            (author :full-affirmative s2i)
            (author :full-affirmative s2j)
            (author :full-affirmative s3i)
            (author :full-affirmative s3d)
            (author :full-affirmative s3u)
            (author :full-affirmative s3j)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s5a)
            (author :full-affirmative s5c)
            (author :full-affirmative s5j)
            (author :full-affirmative s5o)
            (author :full-affirmative s5r)
            (author :full-affirmative s5v)
            (author :full-affirmative s5aa)
            (author :full-affirmative s5ac)
            (author :full-affirmative s5ad)
            (author :full-affirmative s5af)
            (author :full-affirmative s6a)
            (author :full-affirmative s6w)
            (author :full-affirmative s6i)
            (author :full-affirmative s6k)
            (author :full-affirmative s6p)
            (author :full-affirmative s7d)
            (author :full-affirmative s7g)
            (author :full-affirmative s7i)
            (author :full-affirmative s7h)
            (author :full-affirmative s8a)
            (s8a :unspecified s8w)
            (s8w :unspecified s8e)
            (author :full-affirmative s8r)
            (author :full-affirmative s9h)
            (author :full-affirmative s9i)
            (author :full-affirmative s9j)
            (author :full-affirmative s9c)
            (author :full-affirmative s9g)
            (author :full-affirmative s9e)
            (author :full-affirmative s9f)
            (author :full-affirmative s10b)
            (s10b :unspecified s10c)
            (author :full-affirmative s10h)
            (author :full-affirmative s10i)
            (author :full-affirmative s10k)
            (author :full-affirmative s10x)
            (author :full-affirmative s10q)
            (author :full-affirmative s11h)
            (author :full-affirmative s11i)
            (author :full-affirmative s11j)
            (author :full-affirmative s11c)
            (author :full-affirmative s11g)
            (author :full-affirmative s11e)
            (author :full-affirmative s11f)
            (author :full-affirmative s11za)
            (author :full-affirmative s11zb)
            (author :full-affirmative s12b)
            (s12b :unspecified s12c)
            (author :full-affirmative s12y)
            (author :full-affirmative s12w)
            (author :full-affirmative s12e)
            (s12e :unspecified s12h)
            (author :full-affirmative s12z)
            (author :full-affirmative s12aa)
            (author :full-affirmative s12ac)
            (author :full-affirmative s12ad)
            (author :full-affirmative s13h)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-affirmative s13c)
            (author :full-affirmative s13g)
            (author :full-affirmative s13l)
            (author :full-affirmative s13m)
            (author :full-affirmative s13aa)
            (author :full-affirmative s13ad)
            (author :full-affirmative s13ah)
            (author :full-affirmative s13aj)
            (author :full-affirmative s14a)
            (s14a :unspecified s14w)
            (s14w :unspecified s14s)
            (author :full-affirmative s14i)
            (author :full-affirmative s14j)
            (author :full-affirmative s15h)
            (author :full-affirmative s15i)
            (author :full-affirmative s15j)
            (author :full-affirmative s15c)
            (author :full-affirmative s15g)
            (author :full-affirmative s15e)
            (author :full-affirmative s15f)
            (author :neutral-affirmative s16b)
            (author :full-affirmative s16j)
            (author :full-negative s16w)
            (author :full-affirmative s16c)
            (author :neutral-affirmative s17b)
            (author :full-affirmative s17j)
            (author :full-affirmative s17c)
            (author :full-affirmative s18a)
            (s18a :unspecified s18w)
            (s18w :unspecified s18s)
            (author :full-affirmative s18r)
            (author :full-affirmative s18e)
            (author :full-affirmative s19b)
            (author :full-affirmative s19u)
            (author :full-affirmative s19c)
            (author :full-affirmative s19e)
            (author :full-affirmative s19l)
            (author :full-affirmative s19m)
            (author :full-affirmative s19o)
            (author :full-affirmative s19r)
            (author :full-affirmative s19s)
            (author :full-affirmative s20a)
            (author :full-affirmative s20e)
            (author :full-affirmative s20f)
            (author :full-affirmative s21b)
            (author :full-affirmative s21f)
            (s21f :unspecified s21i)
            (author :full-affirmative s21m)
            (author :full-affirmative s21q)
            (author :full-affirmative s21s)
            (author :full-affirmative s21v)
            (author :full-affirmative s21x)
            (author :full-affirmative s22a)
            (author :full-affirmative s22i)
            (author :full-affirmative s22j)
            (author :full-affirmative s22c)
            (author :full-affirmative s22p)
            (author :full-affirmative s23a)
            (author :full-affirmative s23p)
            (author :full-affirmative s24c)
            (author :full-negative s24e)
            (author :full-affirmative s24l)
            (author :full-affirmative s24r)
            (author :full-affirmative s24s)
            (author :full-affirmative s24w)
            (author :full-affirmative s24aa)
            (author :full-affirmative s24ac)
            (author :full-affirmative s25b)
            (author :full-affirmative s25h)
            (author :full-affirmative s25c)
            (author :full-affirmative s26b)
            (author :full-affirmative s26c)
            (author :full-affirmative s27a)
            (s27a :unspecified s27b)
            (author :full-affirmative s27p)
            (author :full-affirmative s27r)
            (author :full-affirmative s28b)
            (author :full-affirmative s28d)
            (author :full-affirmative s28g)
            (author :full-affirmative s28s)
            (s28s :unspecified s28t)
            (author :full-affirmative s28v)
            (author :full-affirmative s29a)
            (author :full-affirmative s29c)
            (author :full-affirmative s30b)
            (author :full-affirmative s30j)
            (author :full-affirmative s30m)
            (author :full-affirmative s31b)
            (s31b :unspecified s31c)
            (author :full-affirmative s31h)
            (author :full-affirmative s31p)
            (author :full-affirmative s31s)
            (author :full-affirmative s31z)
            (author :full-affirmative s31ab)
            (author :full-affirmative s31af)
            (author :full-affirmative s31ai)
            (author :full-affirmative s32c)
            (s32c :unspecified s32e)
            (author :full-affirmative s32j)
            (author :full-affirmative s32l)
            (author :full-affirmative s32r)
            (author :full-affirmative s33a)
            (s33a :unspecified s33c)
            (author :full-affirmative s33g)
            (author :full-affirmative s33h)
            (author :full-affirmative s33o)
            (author :full-affirmative s33q)
            (author :full-affirmative s33w)
            (author :full-affirmative s34a)
            (author :full-affirmative s34e)
            (author :full-affirmative s35b)
            (author :full-affirmative s35d)
            (author :full-affirmative s35f))
    :coref ((s2c :same-entity s3b)
            (s3b :same-entity s3b2)
            (s3b2 :same-entity s4b)
            (s4b :same-entity s7b)
            (s7b :same-entity s24x)
            (s24x :same-entity s34d)
            (s34d :same-entity s35j)
            (s4d :same-entity s7e)
            (s5d :same-entity s6d)
            (s3g :same-entity s5m)
            (s5m :same-entity s6n)
            (s6n :same-entity s25m)
            (s25m :same-entity s26g)
            (s26g :same-entity s35o)
            (s5p :same-entity s21r)
            (s21r :same-entity s23r)
            (s5p2 :same-entity s6o)
            (s3p :same-entity s12p)
            (s12p :same-entity s13ab)
            (s3f :same-entity s31q)
            (s16m :same-entity s17r)
            (s16r :same-entity s17m)
            (s17p :same-entity s28m)
            (s28h :same-entity s30k)
            (s30k :same-entity s32h)
            (s32h :same-entity s34b)
            (s24n :same-entity s31ac)
            (s7n :same-entity s8c)
            (s8c :same-entity s28u)
            (s28u :same-entity s31aj)
            (s31aj :same-entity s32k)
            (s30n :same-entity s32o)
            (s32o :same-entity s33z)
            (s1s :same-entity s35e)
            (s9f :same-event s11f)
            (s11f :same-event s13m)
            (s13m :same-event s15f)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1s / show
        :name (s1n / name
            :op1 "天桥"
            :op2 "骄子")
        :ARG0-of (s1x / 首播-01
            :place (s1c / country
                :name (s1n2 / name
                    :op1 "美国"))
            :temporal (s1d / date-entity
                :year 2013
                :month 1
                :day 24)
            :aspect performance)
        :ord (s1o / ordinal-entity
            :value 11
            :unit (s1x9 / 季)))
    :ARG2 (s1x2 / 节目
        :mod (s1x3 / 竞赛-01
            :aspect performance)
        :mod (s1x4 / 实境)
        :quant 1
        :unit (s1x5 / 个)
        :ARG0-of (s1x6 / 有关-01
            :ARG2 (s1x7 / 设计-01
                :ARG1 (s1x8 / 时装)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 有别-01
        :ARG0 (s2x2 / 本季)
        :ARG1 (s2x3 / 各季
            :temporal (s2x4 / 以往))
        :aspect state)
    :op2 (s2i2 / identity-91
        :ARG1 s2x2
        :ARG2 (s2x5 / 赛季
            :mod (s2x7 / 团体)))
    :op3 (s2x6 / 进行-04
        :ARG0 (s2x17 / 挑战赛
            :quant (s2x9 / 所有))
        :manner (s2x19 / 形式
            :mod (s2x20 / 队制))
        :mod (s2x8 / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3x / 主持人
            :mod (s3x2 / 本季))
        :ARG2 (s3i4 / individual-person
            :name (s3n2 / name
                :op1 "海蒂·克隆")
            :ARG1-of (s3i3 / identity-91
                :ARG2 (s3x4 / 名模
                    :mod (s3x5 / 超级))))
        :mod (s3x3 / 同样)
        :aspect state)
    :op2 (s3x23 / 担任-01
        :ARG0 s3i4
        :ARG1 (s3x6 / 评审
            :mod (s3x25 / 常座))
        :companion (s3x8 / 总监
            :mod (s3x10 / 专栏
                :mod (s3x11 / 时尚))
            :ARG3-of (s3h / have-org-role-91
                :ARG2 (s3m / magazine
                    :name (s3n / name
                        :op1 "美丽"
                        :op2 "佳人"
                        :op3 "杂志"))))
        :aspect performance)
    :op3 (s3x15 / 取代-01
        :ARG0 (s3x16 / 设计师)
        :ARG1 (s3p4 / person
            :name (s3n3 / name
                :op1 "迈可·寇斯"))
        :ARG2 (s3x17 / 位置
            :ARG1-of (s3i6 / identity-91
                :ARG2 (s3x12 / 评审
                    :mod (s3x13 / 常座))
                :aspect state))
        :aspect performance)
    :op4 (s3i7 / identity-91
        :ARG1 (s3i8 / individual-person
            :name (s3n4 / name
                :op1 "提姆·冈恩"))
        :ARG2 (s3x9 / 顾问
            :ARG0-of (s3x14 / 指导-02
                :ARG1 (s3x18 / 设计师)
                :aspect performance))
        :aspect state
        :mod (s3x7 / 却)))

# ::snt 4
# sentence level graph:
(s4x / 争取-01
    :ARG0 (s4x2 / 设计师
        :quant 16
        :unit (s4x6 / 位))
    :ARG2 (s4x4 / 头衔
        :mod (s4x5 / 冠军))
    :aspect performance
    :temporal (s4x3 / 本季))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 得到-01
        :ARG0 (s5x2 / 设计师
            :mod (s5x3 / 冠军))
        :ARG1 (s5a2 / and
            :op1 (s5x4 / 专访-01
                :ARG0 (s5m3 / magazine
                    :name (s5n / name
                        :op1 "美丽佳人"))
                :ARG1 s5x2
                :mod (s5x5 / 内页
                    :part (s5x6 / 杂志))
                :mod (s5x8 / 特别)
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name
                    :op1 "Lexus"
                    :op2 "GS"
                    :op3 "汽车")
                :mod (s5x9 / 型
                    :temporal (s5d / date-entity
                        :year 2013))
                :quant 1
                :unit (s5x10 / 辆))
            :op3 (s5a3 / and
                :op1 (s5x11 / 科技)
                :op2 (s5x12 / 设备)
                :ARG1-of (s5x13 / 提供-01
                    :ARG0 (s5c / company
                        :name (s5n3 / name
                            :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5x14 / 价值-01
                    :ARG1 (s5m / monetary-quantity
                        :unit (s5x15 / 美元)
                        :quant (s5x7 / 50000))
                    :aspect state))
            :op4 (s5x17 / 创业金
                :ARG1-of (s5x20 / 提供-01
                    :ARG0 (s5c2 / company
                        :name (s5n4 / name
                            :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i2 / identity-91
                    :ARG2 (s5m2 / monetary-quantity
                        :unit (s5x16 / 美元)
                        :quant (s5x18 / 100000))
                    :aspect state)))
        :aspect performance)
    :op2 (s5x27 / 获得-01
        :ARG0 s5x2
        :ARG1 (s5x21 / 机会
            :ARG1-of (s5i3 / identity-91
                :ARG1 (s5x22 / 销售-01
                    :ARG1 (s5x23 / 成衣
                        :ARG1-of (s5x24 / 设计-01
                            :ARG0 s5x2
                            :aspect performance))
                    :place (s5c3 / company
                        :name (s5n5 / name
                            :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 得到-01
    :ARG0 (s6x9 / 模特儿
        :ARG0-of (s6x10 / 胜出-01
            :companion (s6x11 / 设计师
                :mod (s6x12 / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6x4 / 机会
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x2 / 刊登-01
                    :ARG0 (s6m2 / magazine
                        :name (s6n / name
                            :op1 "美丽佳人"))
                    :aspect performance)))
        :op2 (s6m / monetary-quantity
            :quant (s6x3 / 25000)
            :unit (s6x7 / 美元)
            :ARG1-of (s6x8 / 提供-01
                :ARG0 (s6c / company
                    :name (s6n2 / name
                        :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 来到-01
        :ARG0 (s7x13 / 设计师
            :quant 16
            :unit (s7x14 / 位))
        :ARG1 (s7c / city
            :name (s7n / name
                :op1 "纽约"))
        :aspect performance)
    :op2 (s7x2 / 告知-01
        :ARG1 s7x13
        :ARG2 (s7i2 / identity-91
            :ARG1 (s7x6 / 本季)
            :ARG2 (s7x15 / 赛季
                :manner (s7x16 / 团体)))
        :aspect performance)
    :op3 (s7x3 / 分-01
        :ARG0 (s7x4 / 节目组)
        :ARG1 s7x13
        :ARG2 (s7x5 / 队
            :quant 2)
        :temporal (s7x8 / 事先)
        :mod (s7x10 / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8x15 / 设计师
        :mod (s8x16 / 每位))
    :ARG1 (s8x8 / 为-02
        :ARG0 (s8c / city
            :name (s8n / name
                :op1 "纽约"))
        :ARG1 (s8x7 / 灵感)
        :aspect state
        :purpose (s8x2 / 设计-01
            :ARG0 s8x15
            :ARG1 (s8x5 / 时装
                :ARG0-of (s8x6 / 代表-01
                    :ARG1 (s8x9 / 风格
                        :manner-of (s8x10 / 设计-01
                            :ARG0 s8x15
                            :aspect performance))
                    :aspect state)
                :unit (s8x3 / 款)
                :quant 1)
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9x14 / 设计师
            :part-of (s9x16 / 每队))
        :ARG1 (s9a2 / and
            :op1 (s9x8 / 预算
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9m / monetary-quantity
                        :unit (s9x9 / 美元)
                        :quant 1000)
                    :aspect state))
            :op2 (s9x6 / 时间
                :ARG1-of (s9i3 / identity-91
                    :ARG2 (s9t / temporal-quantity
                        :unit (s9x7 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s9x18 / 完成-01
            :ARG0 s9x14
            :ARG1 (s9x19 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s9x11 / 获得-01
        :ARG0 (s9x12 / 优胜者)
        :ARG1 (s9x13 / 权
            :mod (s9x4 / 豁免-01
                :ARG1 (s9x15 / 淘汰-01
                    :ARG1 s9x12
                    :aspect process
                    :place (s9x / 挑战
                        :mod (s9x2 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10x3 / 设计师
            :part (s10x31 / 队
                :mod (s10x32 / 每)))
        :ARG1 (s10x15 / 设计-01
            :ARG0 s10x3
            :ARG1 (s10x16 / 制服
                :ARG0-of (s10x19 / 包含-01
                    :ARG1 (s10a4 / and
                        :op1 (s10x17 / 侍应服
                            :mod (s10x21 / 男))
                        :op2 (s10x20 / 侍应服
                            :mod (s10x29 / 女))
                        :op3 (s10x18 / 球童服))
                    :aspect state)
                :unit (s10x23 / 款)
                :quant 5
                :mod (s10x24 / 工作))
            :affectee (s10x25 / 俱乐部
                :ARG1-of (s10x26 / 创办-01
                    :ARG0 (s10i2 / individual-person
                        :name (s10n / name
                            :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i3 / identity-91
                            :ARG2 (s10x22 / 演员
                                :mod (s10x30 / 知名))))
                    :aspect performance)
                :topic (s10x27 / 社交
                    :mod (s10x28 / 乒乓)))
            :aspect performance)
        :aspect state)
    :op2 (s10x2 / 采用-01
        :ARG0 (s10x12 / 挑战
            :mod (s10x13 / 本次))
        :ARG1 (s10a3 / and
            :op1 (s10x9 / 模特儿
                :mod (s10x10 / 女)
                :quant 3
                :unit (s10x11 / 名))
            :op2 (s10x6 / 模特儿
                :mod (s10x7 / 男)
                :quant 2
                :unit (s10x8 / 名)))
        :mod (s10x5 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11x31 / 设计师
            :part (s11x32 / 每队))
        :ARG1 (s11a5 / and
            :op1 (s11x33 / 预算
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11m2 / monetary-quantity
                        :unit (s11x34 / 美元)
                        :quant 500)
                    :aspect state))
            :op2 (s11x35 / 时间
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11t2 / temporal-quantity
                        :unit (s11x36 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s11x37 / 完成-01
            :ARG0 s11x31
            :ARG1 (s11x38 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s11x3 / 获得-01
        :ARG0 (s11x11 / 优胜者)
        :ARG1 (s11x4 / 权
            :mod (s11x6 / 豁免-01
                :ARG1 (s11x10 / 淘汰-01
                    :ARG0 s11x11
                    :aspect process
                    :place (s11x7 / 挑战
                        :mod (s11x8 / 下一场)))
                :aspect process))
        :aspect performance)
    :op3 (s11x5 / 作为-02
        :ARG0 (s11x / 设计-01
            :ARG0 s11x11
            :mod (s11x21 / 优胜)
            :aspect performance)
        :ARG1 (s11x2 / 制服
            :mod (s11x18 / 工作)
            :possessor (s11c / company
                :name (s11n / name
                    :op1 "SPiN")))
        :aspect state
        :mod (s11x9 / 并)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 须-01
        :ARG0 (s12x18 / 设计师
            :part (s12x19 / 队
                :quant 2))
        :ARG1 (s12x17 / 设计-01
            :ARG0 s12x18
            :ARG1 (s12x20 / 礼服
                :ARG1-of (s12x21 / 用作-01
                    :ARG2 (s12x22 / 宣传-01
                        :ARG1 (s12c2 / company
                            :name (s12n3 / name
                                :op1 "Surprise")
                            :ARG1-of (s12i3 / identity-91
                                :ARG2 (s12x23 / 品牌
                                    :name (s12n / name
                                        :op1 (s12s / surprise))
                                    :topic (s12x24 / 香水)
                                    :possessor s12i2)))
                        :aspect process)
                    :aspect state)
                :unit (s12x26 / 款)
                :quant 2)
            :affectee (s12i2 / individual-person
                :name (s12n2 / name
                    :op1 "海蒂"
                    :op2 "克隆"))
            :aspect performance))
    :op2 (s12x27 / 须-01
        :ARG0 (s12x15 / 设计师
            :mod (s12x16 / 每队))
        :ARG1 (s12x2 / 设计-01
            :ARG0 s12x15
            :ARG1 (s12a3 / and
                :op1 (s12x9 / 礼服
                    :ARG1-of (s12x10 / 用作-01
                        :ARG2 (s12x11 / 拍摄-01
                            :ARG1 (s12x12 / 广告
                                :mod (s12x13 / 电视))
                            :aspect process)
                        :aspect state)
                    :quant 4
                    :unit (s12x14 / 款))
                :op2 (s12x3 / 礼服
                    :unit (s12x4 / 款)
                    :quant 2
                    :ARG1-of (s12x5 / 用作-01
                        :ARG2 (s12x6 / 出席-01
                            :ARG1 (s12x7 / 发布会
                                :topic (s12x8 / 香水))
                            :aspect process)
                        :aspect state)))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13x14 / 设计师
            :part (s13x15 / 每队))
        :ARG1 (s13a3 / and
            :op1 (s13x16 / 预算
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13m / monetary-quantity
                        :unit (s13x17 / 美元)
                        :quant 1200)
                    :aspect state))
            :op2 (s13x18 / 时间
                :ARG1-of (s13i3 / identity-91
                    :ARG2 (s13t / temporal-quantity
                        :unit (s13x19 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s13x20 / 完成-01
            :ARG0 s13x14
            :ARG1 (s13x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s13x7 / 获得-01
        :ARG0 (s13x8 / 优胜者
            :unit (s13x26 / 位)
            :quant 2)
        :ARG1 (s13x9 / 权
            :mod (s13x10 / 豁免-01
                :ARG1 (s13x11 / 淘汰-01
                    :aspect process
                    :place (s13x12 / 挑战
                        :mod (s13x13 / 下一场)))
                :aspect process))
        :aspect performance
        :mod (s13x49 / 不仅))
    :op3 (s13a2 / and
        :op1 (s13x / 穿-01
            :ARG0 (s13i4 / individual-person
                :name (s13n / name
                    :op1 "海迪"))
            :ARG1 (s13x4 / 设计-01
                :ARG0 s13x8
                :mod (s13x6 / 优胜)
                :aspect performance
                :unit (s13x27 / 款)
                :quant 2)
            :mod (s13x5 / 分别)
            :aspect performance)
        :op2 (s13x2 / 拍摄-00
            :ARG1 s13i4
            :ARG2 (s13x22 / 广告
                :mod (s13x23 / 电视))
            :aspect performance)
        :op3 (s13x3 / 出席-01
            :ARG0 s13i4
            :ARG1 (s13x24 / 发布会
                :topic (s13x25 / 香水))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 须-01
    :ARG0 (s14x15 / 设计师
        :part (s14x16 / 每队))
    :ARG1 (s14x8 / 作为-01
        :ARG1 (s14a2 / and
            :op1 (s14x11 / 花)
            :op2 (s14x12 / 素材
                :material (s14x13 / 五金)))
        :ARG2 (s14x14 / 材料
            :place (s14x17 / 挑战
                :mod (s14x18 / 本次)))
        :purpose (s14x2 / 设计-01
            :ARG0 s14x15
            :ARG1 (s14x3 / 系列
                :ARG0-of (s14x4 / 包含-01
                    :ARG1 (s14x5 / 设计
                        :quant 6
                        :unit (s14x6 / 款))
                    :aspect state)
                :quant 1
                :unit (s14x7 / 个))
            :aspect performance)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15x14 / 设计师
            :part (s15x15 / 每队))
        :ARG1 (s15a3 / and
            :op1 (s15x16 / 预算
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15m / monetary-quantity
                        :unit (s15x17 / 美元)
                        :quant 2500)
                    :aspect state))
            :op2 (s15x18 / 时间
                :ARG1-of (s15i3 / identity-91
                    :ARG2 (s15t / temporal-quantity
                        :unit (s15x19 / 天)
                        :quant 2)
                    :aspect state)))
        :purpose (s15x20 / 完成-01
            :ARG0 s15x14
            :ARG1 (s15x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s15x7 / 获得-01
        :ARG0 (s15x8 / 优胜者)
        :ARG1 (s15x9 / 权
            :mod (s15x10 / 豁免-01
                :ARG1 (s15x11 / 淘汰-01
                    :ARG1 s15x8
                    :aspect process
                    :place (s15x12 / 挑战
                        :mod (s15x13 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 选择-01
        :ARG0 (s16x3 / 设计师
            :part (s16o2 / organization
                :name (s16n4 / name
                    :op1 "梦之队")))
        :ARG1 (s16x4 / 队员
            :quant 2
            :unit (s16x5 / 名)
            :part-of (s16o3 / organization
                :name (s16n5 / name
                    :op1 "保持真我队"))
            :ARG0-of (s16x6 / 加入-01
                :ARG1 s16o2
                :aspect performance))
        :place (s16x7 / 挑战
            :mod (s16x8 / 本次))
        :aspect performance
        :reason (s16h / have-mod-91
            :ARG0 (s16x10 / 人数
                :part (s16x11 / 队
                    :quant 2))
            :ARG2 (s16x12 / 不均)))
    :op2 (s16x / 选择-01
        :ARG0 s16o2
        :ARG1 (s16a / and
            :op1 (s16i2 / individual-person
                :name (s16n2 / name
                    :op1 "Layana"))
            :op2 (s16i3 / individual-person
                :name (s16n / name
                    :op1 "Stanley")))
        :aspect performance
        :mod (s16x9 / 结果)))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17x4 / 选择-01
        :ARG0 (s17o / organization
            :name (s17n2 / name
                :op1 "保持真我队"))
        :ARG1 (s17x5 / 队员
            :unit (s17x6 / 名)
            :quant 1
            :part (s17o2 / organization
                :name (s17n3 / name
                    :op1 "梦之队"))
            :ARG0-of (s17x3 / 加入-01
                :ARG1 s17o))
        :aspect performance
        :mod (s17x7 / 同样))
    :ARG2 (s17x / 选择-01
        :ARG0 s17o
        :ARG1 (s17i2 / individaul-person
            :name (s17n / name
                :op1 "Michelle"))
        :aspect performance
        :mod (s17x2 / 结果)))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18x8 / 设计师
        :part (s18x9 / 每队))
    :ARG1 (s18x7 / 作为-01
        :ARG1 (s18x10 / 胶带)
        :ARG2 (s18x11 / 材料
            :place (s18x12 / 挑战
                :mod (s18x13 / 本次)))
        :purpose (s18x2 / 设计-01
            :ARG0 s18x8
            :ARG1 (s18x3 / 礼裙
                :quant 1
                :unit (s18x4 / 款)
                :topic (s18x5 / 晚会
                    :mod (s18x6 / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18x21 / 后
        :op1 (s18x18 / 选择-01
            :ARG0 (s18x15 / 设计师
                :mod (s18x16 / 剩下)
                :mod (s18x17 / 十强))
            :ARG1 (s18x19 / 拍档
                :mod s18x15)
            :mod (s18x14 / 重新)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19x14 / 设计师)
        :ARG2 (s19x15 / 时间
            :ARG0-of (s19x16 / 不足-01
                :ARG2 (s19t / temporal-quantity
                    :unit (s19x17 / 天)
                    :quant 1)
                :aspect state))
        :purpose (s19x20 / 完成-01
            :ARG1 (s19x21 / 作品)
            :aspect performance)
        :aspect state
        :place (s19x18 / 挑战
            :mod (s19x19 / 本次)))
    :op2 (s19x / 前往-01
        :ARG0 s19x14
        :ARG1 (s19x7 / 晚会
            :topic (s19x8 / 毕业)
            :place (s19x9 / 学校
                :mod (s19x10 / 某)))
        :purpose (s19x3 / 展示-01
            :ARG1 (s19x2 / 设计-01
                :ARG0 s19x14)
            :ARG2 (s19x4 / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19x5 / 投选-00
        :ARG0 s19x4
        :ARG1 (s19x6 / 设计-01
            :ARG0 s19x14
            :ARG1-of (s19x11 / 心爱-01
                :ARG0 s19x4))
        :aspect performance
        :manner (s19x12 / 投票-01
            :ARG0 s19x4)))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 获得-01
        :ARG0 (s20x7 / 优胜者
            :place (s20x8 / 挑战
                :mod (s20x9 / 本次)))
        :ARG1 (s20x2 / 权
            :mod (s20x3 / 豁免-01
                :ARG1 (s20x6 / 淘汰-01
                    :aspect process)
                :ARG2 (s20x4 / 挑战
                    :mod (s20x5 / 下一场)
                    :ord (s20o / ordinal-entity
                        :quant 1
                        :unit (s20x10 / 个)
                        :range (s20x11 / 本季)
                        :mod (s20x12 / 最后)))
                :aspect process))
        :aspect state
        :modal-strength full-affirmative))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 须-01
        :ARG0 (s21x3 / 设计师)
        :ARG1 (s21i2 / implicit-predicate
            :ARG0 (s21x4 / 人
                :quant 2)
            :ARG2 (s21x5 / 队
                :quant 1)
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 须-01
        :ARG1 (s21a2 / and
            :op1 (s21x23 / 为-01
                :ARG0 (s21m / museum
                    :name (s21n2 / name
                        :op1 "所罗门·R·古根汉美术馆"))
                :ARG1 (s21x24 / 灵感)
                :aspect state)
            :op2 (s21x18 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x19 / 软件
                    :ARG1-of (s21x20 / 提供-01
                        :ARG0 (s21c / company
                            :name (s21n / name
                                :op1 "惠普公司"))
                        :aspect performance)
                    :topic (s21x21 / 设计-01
                        :ARG1 (s21x22 / 布料)
                        :aspect process))
                :purpose (s21x15 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21x28 / 布料
                        :mod (s21x29 / 花纹))
                    :aspect performance)
                :aspect performance)
            :op3 (s21x7 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x8 / 布料
                    :ARG1-of (s21i3 / implicit-predicate
                        :ARG0 s21x3
                        :aspect performance))
                :purpose (s21x6 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21a4 / and
                        :op1 (s21x10 / 时装
                            :mod (s21x11 / 前卫派)
                            :quant 1
                            :unit (s21x12 / 款))
                        :op2 (s21x13 / 成衣
                            :quant 1
                            :unit (s21x14 / 款)))
                    :aspect performance)
                :aspect performance))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22h / have-91
        :ARG1 (s22x27 / 设计师
            :part (s22x28 / 每队))
        :ARG2 (s22x8 / 预算
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22m / monetary-quantity
                    :quant 200
                    :unit (s22x9 / 美元))
                :aspect state))
        :aspect state
        :purpose (s22x4 / 购买-01
            :ARG0 s22x27
            :ARG1 (s22x6 / 布料
                :mod (s22x7 / 其他))
            :aspect performance))
    :op2 (s22h2 / have-91
        :ARG1 s22x27
        :ARG2 (s22x / 时间
            :ARG1-of (s22i3 / identity-91
                :ARG2 (s22t2 / temporal-quantity
                    :quant 2
                    :unit (s22x5 / 天))
                :aspect state))
        :purpose (s22x2 / 完成-01
            :ARG0 s22x27
            :ARG1 (s22x3 / 作品)
            :aspect performance)
        :aspect state))

# ::snt 23
# sentence level graph:
(s23x / 获得-01
    :ARG0 (s23x2 / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23x3 / 计算机
            :mod (s23x5 / 笔记本)
            :quant 1
            :unit (s23x6 / 部))
        :op2 (s23m / monetary-quantity
            :value 10000
            :unit (s23x4 / 美元)
            :ARG1-of (s23x7 / 提供-01
                :ARG0 (s23c / company
                    :name (s23n / name
                        :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 告知-01
    :ARG1 (s24a / and
        :op1 (s24x5 / 进行-04
            :ARG0 (s24x10 / 挑战
                :quant (s24x11 / 所有))
            :ARG1-of (s24h / have-manner-91
                :ARG2 (s24x12 / 队制)
                :polarity -
                :aspect state)
            :range (s24x7 / 起
                :op1 (s24x8 / 挑战
                    :mod (s24x9 / 本次)))
            :aspect performance)
        :op2 (s24x6 / 协助-02
            :ARG0 (s24x13 / 助手
                :topic (s24x14 / 缝纫))
            :ARG1 (s24x15 / 设计师)
            :ARG2 (s24x16 / 完成-01
                :ARG1 (s24x17 / 作品)
                :aspect performance)
            :place (s24x18 / 挑战
                :mod (s24x19 / 其后))
            :ARG1-of (s24h2 / have-reason-91
                :ARG2 (s24i3 / identity-91
                    :ARG1 (s24x20 / 本季)
                    :ARG2 (s24x21 / 赛季
                        :manner (s24x22 / 团体)))
                :aspect state)
            :aspect performance)
        :op3 (s24i2 / identity-91
            :ARG1 s24x13
            :ARG2 (s24x23 / 设计师
                :ARG1 (s24x24 / 淘汰-01
                    :temporal (s24x25 / 早前)
                    :aspect performance))
            :aspect state
            :mod (s24x26 / 却)))
    :ARG2 (s24x2 / 设计师
        :mod (s24x3 / 五强)
        :ARG0-of (s24x4 / 剩下-01
            :aspect state))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25x / 设计-01
        :ARG0 (s25x13 / 设计师)
        :ARG1 (s25x2 / 时装
            :unit (s25x5 / 套)
            :quant 1
            :mod (s25x11 / 封面
                :part (s25x12 / 杂志)))
        :affectee (s25p / publication
            :name (s25n / name
                :op1 "美丽佳人"))
        :place (s25x3 / 挑战
            :mod (s25x4 / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25x10 / 设计师
            :mod (s25x14 / 每位))
        :ARG2 (s25a2 / and
            :op1 (s25x8 / 预算
                :mod (s25m / monetary-quantity
                    :unit (s25x9 / 美元)
                    :quant 250))
            :op2 (s25x6 / 时间
                :mod (s25t / temporal-quantity
                    :unit (s25x7 / 天)
                    :quant 1)))
        :aspect state
        :purpose (s25x15 / 完成-01
            :ARG0 s25x10
            :ARG1 (s25x16 / 作品)
            :aspect performance)))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 穿-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26x2 / 设计
            :mod (s26x3 / 优胜))
        :aspect performance)
    :op2 (s26x4 / 刊载-01
        :ARG0 (s26x5 / 封面
            :part (s26m / magazine
                :name (s26n2 / name
                    :op1 "美丽佳人"
                    :op2 "美国版")
                :time (s26d / date-entity
                    :year 2013
                    :month 5)))
        :ARG1 s26x
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x / 须-01
    :ARG0 (s27x14 / 设计师)
    :ARG1 (s27x7 / 前往-01
        :ARG0 s27x14
        :ARG1 (s27x9 / 时尚之都
            :place (s27c / continent
                :name (s27n / name
                    :op1 "欧洲"))
            :ARG1-of (s27i2 / include-91
                :ARG2 (s27a2 / and
                    :op1 (s27c2 / city
                        :name (s27n2 / name
                            :op1 "伦敦"))
                    :op2 (s27c3 / city
                        :name (s27n3 / name
                            :op1 "巴黎"))
                    :op3 (s27c4 / city
                        :name (s27n4 / name
                            :op1 "柏林"))
                    :op4 (s27c5 / city
                        :name (s27n5 / name
                            :op1 "巴塞罗那")))))
        :companion (s27x10 / 助手
            :topic (s27x11 / 缝纫)
            :ARG1-of (s27i3 / implicit-predicate
                :ARG0 s27x14))
        :purpose (s27a3 / and
            :op1 (s27x8 / 汲取-01
                :ARG0 s27x14
                :ARG1 (s27x12 / 灵感)
                :aspect performance)
            :op2 (s27x2 / 设计-01
                :ARG0 s27x14
                :ARG1 (s27x3 / 时装
                    :manner (s27x4 / 定制)
                    :quant 1
                    :unit (s27x6 / 款)
                    :mod (s27x5 / 高级))
                :aspect performance))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28i2 / identity-91
    :ARG1 (s28x / 挑战
        :mod (s28x4 / 本次))
    :ARG2 (s28x3 / 生死战
        :ARG1-of (s28i3 / identity-91
            :ARG2 (s28a / and
                :op1 (s28x5 / 运用-01
                    :ARG0 (s28i4 / individual-person
                        :name (s28n / name
                            :op1 "Michelle")
                        :ARG1-of (s28x7 / 淘汰-01
                            :mod (s28x8 / 险)
                            :aspect performance))
                    :ARG1 (s28x9 / 机会
                        :ord (s28o / ordinal-entity
                            :value 2
                            :unit (s28x10 / 次))
                        :ARG1-of (s28x11 / 给予-01
                            :ARG0 (s28x12 / 评审
                                :refer-number plural)
                            :ARG2 s28i4))
                    :aspect performance)
                :op2 (s28x6 / 须-01
                    :ARG0 s28i4
                    :ARG1 (s28x13 / 留-01
                        :ARG0 s28i4
                        :ARG1 (s28c / city
                            :name (s28n2 / name
                                :op1 "纽约市"))
                        :mod (s28x14 / 却)
                        :purpose (s28x15 / 找寻-01
                            :ARG0 s28i4
                            :ARG1 (s28x16 / 灵感)
                            :aspect performance)
                        :aspect state)
                    :aspect state))
            :aspect state))
    :mod (s28x2 / 同样))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG0 (s29x8 / 设计师
        :mod (s29x9 / 每位))
    :ARG1 (s29a / and
        :op1 (s29x3 / 预算
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29m / monetary-quantity
                    :quant 1000
                    :unit (s29x4 / 美元))
                :aspect state))
        :op2 (s29x5 / 时间
            :ARG1-of (s29i3 / identity-91
                :ARG2 (s29t / temporal-quantity
                    :quant 2
                    :unit (s29x6 / 天))
                :aspect state)))
    :purpose (s29x / 完成-01
        :ARG0 s29x8
        :ARG1 (s29x7 / 作品)
        :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i2 / identity-91
        :ARG1 (s30x2 / 挑战
            :mod (s30x3 / 本次))
        :ARG2 (s30x / 挑战
            :ord (s30o / ordinal-entity
                :range (s30x11 / 本季)
                :value 1
                :mod (s30x12 / 最后)
                :unit (s30x13 / 场)))
        :mod (s30x14 / 同样)
        :aspect state)
    :op2 (s30x4 / 选出-01
        :ARG0 (s30x10 / 评审
            :refer-number plural)
        :ARG1 (s30x5 / 设计师
            :ARG1 (s30x6 / 晋身-00
                :ARG1 (s30x7 / 时装周)
                :aspect performance))
        :place (s30x8 / 挑战
            :mod (s30x9 / 本次))
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x30 / 须-01
        :ARG0 (s31x2 / 设计师
            :mod (s31x3 / 四强)
            :ARG0-of (s31x4 / 剩下-01
                :aspect state))
        :ARG1 (s31x5 / 运用-01
            :ARG0 s31x2
            :ARG1 (s31x6 / 预算
                :ARG1-of (s31i2 / identity-91
                    :ARG2 (s31m / monetary-quantity
                        :unit (s31x8 / 美元)
                        :quant 10000)
                    :aspect state))
            :purpose (s31x / 设计-01
                :ARG0 s31x2
                :ARG1 (s31x13 / 系列
                    :ARG0-of (s31x14 / 包含-01
                        :ARG1 (s31x31 / 设计
                            :unit (s31x32 / 款)
                            :quant 12)
                        :aspect state)
                    :unit (s31x33 / 个)
                    :quant 1
                    :topic (s31x34 / 秋装))
                :aspect performance
                :range (s31x7 / 内
                    :op1 (s31t2 / temporal-quantity
                        :quant 4
                        :unit (s31x9 / 月))))
            :aspect performance))
    :op2 (s31x10 / 拜访-01
        :ARG0 (s31i3 / individual-person
            :name (s31n / name
                :op1 "提姆·冈恩"))
        :ARG1 s31x2
        :aspect performance
        :manner (s31x12 / 亲自)
        :temporal (s31x11 / 期间
            :op1 (s31x15 / 工作-01
                :ARG0 s31x2)))
    :op3 (s31x16 / 指导-01
        :ARG0 s31i3
        :ARG1 s31x2
        :temporal s31x11
        :manner s31x12
        :aspect performance)
    :op4 (s31x19 / 协助-02
        :ARG0 (s31x26 / 助手
            :topic (s31x27 / 缝纫))
        :ARG1 s31x2
        :ARG2 (s31x20 / 完成-01
            :ARG1 (s31x22 / 设计)
            :aspect performance)
        :temporal (s31x17 / 后
            :op1 (s31x18 / 回到-01
                :ARG0 s31x2
                :ARG1 (s31c / city
                    :name (s31n2 / name
                        :op1 "纽约"))
                :aspect performance))
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 须-01
        :ARG0 (s32x16 / 设计师
            :mod (s32x17 / 四强))
        :ARG2 (s32x9 / 展示-00
            :ARG0 s32x16
            :ARG1 (s32x2 / 设计-01
                :ARG0 s32x16
                :quant 3
                :unit (s32x11 / 款)
                :ARG1-of (s32i2 / include-91
                    :ARG2 (s32x3 / 系列
                        :possessor s32x16)
                    :aspect state)
                :aspect performance)
            :ARG2 (s32x19 / 评审
                :refer-number plural)
            :aspect performance)
        :temporal (s32x18 / 后
            :op1 (s32x15 / 回到-01
                :ARG0 s32x16
                :ARG1 (s32c / city
                    :name (s32n / name
                        :op1 "纽约"))
                :aspect performance))
        :ARG1-of (s32h / have-reason-91
            :ARG2 (s32x10 / 晋身-00
                :ARG0 (s32x12 / 人
                    :quant 3
                    :mod (s32x14 / 只有))
                :ARG1 (s32x13 / 时装周)
                :aspect performance)
            :aspect state))
    :op2 (s32x5 / 选出-01
        :ARG0 (s32x4 / 评审)
        :ARG1 (s32x6 / 设计师
            :ARG0-of (s32x7 / 晋身-00
                :ARG1 (s32x8 / 时装周)
                :aspect performance))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 须-01
    :ARG0 (s33x24 / 设计师
        :mod (s33x25 / 三强))
    :ARG1 (s33a3 / and
        :op1 (s33x9 / 运用-01
            :ARG0 s33x24
            :ARG1 (s33x10 / 时间
                :mod (s33x11 / 剩下))
            :purpose (s33x4 / 完成-01
                :ARG0 s33x24
                :ARG1 (s33x8 / 工作
                    :ARG1-of (s33i2 / include-91
                        :ARG2 (s33a / and
                            :op1 (s33x17 / 试-01
                                :ARG0 (s33x18 / 模特儿)
                                :ARG1 (s33x22 / 衣)
                                :aspect performance)
                            :op2 (s33x12 / 讨论-01
                                :ARG0 s33x24
                                :ARG1 (s33x14 / 设计-01
                                    :topic (s33x16 / 发型)
                                    :topic (s33x15 / 化妆)
                                    :aspect performance)
                                :companion (s33x13 / 造型师)
                                :aspect performance))
                        :aspect state)
                    :ARG1-of (s33i3 / identity-91
                        :ARG2 (s33x7 / 准备-01
                            :ARG0 s33x24
                            :ARG1 (s33x19 / 系列
                                :part-of (s33x20 / 时装周
                                    :mod (s33x21 / 最后)))
                            :aspect performance)
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :op2 (s33x2 / 展示-01
            :ARG0 s33x24
            :ARG1 (s33x3 / 系列
                :topic (s33x5 / 时装)
                :possessor s33x24)
            :place (s33x6 / 时装周)
            :temporal (s33x23 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34x11 / 评审
        :refer-number plural)
    :ARG1 (s34x3 / 冠军
        :mod (s34x4 / 本季))
    :aspect performance
    :purpose-of (s34x2 / 点出-01
        :ARG0 s34x11
        :ARG1 (s34a2 / and
            :op1 (s34x6 / 优点)
            :op2 (s34x7 / 缺点)
            :part (s34x8 / 系列
                :mod (s34x9 / 其)))
        :aspect performance)
    :temporal (s34x5 / 最后))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i2 / identity-91
        :ARG1 (s35x2 / 本集)
        :ARG2 (s35x / 回顾-01
            :ARG1 (s35i3 / implicit-argument
                :ord (s35o2 / ordinal-entity
                    :value 11
                    :unit (s35x11 / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35x3 / 回顾-01
        :ARG0 (s35x6 / 设计师
            :quant (s35x7 / 所有)
            :part s35i3)
        :ARG1 (s35x4 / 往事
            :mod (s35x5 / 本季))
        :manner (s35x12 / 一同)
        :companion (s35x8 / 编辑
            :topic (s35x9 / 时尚)
            :ARG3-of (s35h / have-org-role-91
                :ARG2 (s35m / magazine
                    :name (s35n / name
                        :op1 "美丽佳人")))
            :mod (s35x10 / 高级))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :overlap s1i2)
        (document-creation-time :before s2x)
        (s2x :overlap s2i2)
        (s2i2 :overlap s2x6)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x23)
        (s3x23 :overlap s3x15)
        (s3x15 :overlap s3i7)
        (document-creation-time :before s4x)
        (document-creation-time :before s5x)
        (s5x :overlap s5x4)
        (s5x :overlap s5x13)
        (s5x :overlap s5x14)
        (s5x :overlap s5x20)
        (s5x :overlap s5x27)
        (s5x27 :overlap s5x22)
        (s5x22 :before s5x24)
        (document-creation-time :before s6x)
        (s6x :overlap s6x2)
        (s6x :overlap s6x8)
        (document-creation-time :before s7x)
        (s7x :overlap s7x2)
        (s7x2 :before s7x3)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x8 :overlap s8x2)
        (s8x2 :overlap s8x6)
        (s8x6 :overlap s8x10)
        (document-creation-time :before s9h)
        (s9h :overlap s9x18)
        (s9h :after s9x11)
        (s9x11 :overlap s9x4)
        (s9x4 :overlap s9x15)
        (document-creation-time :before s10x)
        (s10x :overlap s10x15)
        (s10x15 :overlap s10x19)
        (s10x15 :before s10x26)
        (s10x :overlap s10x2)
        (document-creation-time :before s11h)
        (s11h :overlap s11x37)
        (s11h :after s11x3)
        (s11x3 :overlap s11x6)
        (s11x6 :overlap s11x10)
        (s11x3 :overlap s11x5)
        (s11x5 :before s11x)
        (document-creation-time :before s12x)
        (s12x :overlap s12x17)
        (s12x17 :overlap s12x21)
        (s12x21 :overlap s12x22)
        (s12x :overlap s12x27)
        (s12x27 :overlap s12x2)
        (s12x10 :overlap s12x11)
        (s12x2 :overlap s12x6)
        (s12x2 :after s12x5)
        (s12x2 :after s12x5)
        (document-creation-time :before s13h)
        (s13h :overlap s13x20)
        (s13h :after s13x7)
        (s13x7 :overlap s13x10)
        (s13x10 :overlap s13x11)
        (s13x7 :after s13x)
        (s13x :before s13x4)
        (s13x :overlap s13x2)
        (s13x :overlap s13x3)
        (s14x8 :overlap s14x2)
        (document-creation-time :before s15h)
        (s15h :overlap s15x20)
        (s15h :after s15x7)
        (s15x7 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (document-creation-time :before s16x2)
        (s16x2 :overlap s16x6)
        (s16x2 :overlap s16x)
        (document-creation-time :before s17x4)
        (s17x4 :overlap s17x3)
        (s17x4 :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :overlap s18x7)
        (s18x7 :overlap s18x2)
        (s18x2 :before s18x18)
        (document-creation-time :before s19h)
        (s19h :overlap s19x16)
        (s19h :overlap s19x20)
        (s19x20 :after s19x)
        (s19x :overlap s19x3)
        (s19x3 :before s19x2)
        (s19x :after s19x5)
        (s19x5 :before s19x6)
        (s19x5 :overlap s19x11)
        (s19x5 :overlap s19x12)
        (document-creation-time :before s20x)
        (document-creation-time :overlap s21x)
        (s21x :overlap s21i2)
        (s21x :overlap s21x2)
        (s21x2 :overlap s21x23)
        (s21x2 :overlap s21x18)
        (s21x18 :overlap s21x20)
        (s21x18 :overlap s21x15)
        (s21x2 :overlap s21x7)
        (s21x7 :overlap s21i3)
        (s21x7 :overlap s21x6)
        (document-creation-time :before s22h)
        (s22h :overlap s22x4)
        (s22h :overlap s22h2)
        (s22h2 :overlap s22x2)
        (s22x2 :after s23x)
        (s23x :overlap s23x7)
        (document-creation-time :before s24x)
        (s24x :after s24x5)
        (s24x :after s24x6)
        (s24x6 :overlap s24x16)
        (s24x :after s24i2)
        (s24i2 :before s24x24)
        (s24x :overlap s24x4)
        (document-creation-time :before s25x)
        (s25x :overlap s25h)
        (s25h :overlap s25x15)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (document-creation-time :before s27x)
        (s27x :overlap s27x7)
        (s27x7 :overlap s27i2)
        (s27x7 :overlap s27x8)
        (s27x7 :overlap s27x2)
        (document-creation-time :before s28i2)
        (s28i2 :overlap s28x5)
        (s28x5 :before s28x7)
        (s28x7 :overlap s28x11)
        (s28x5 :overlap s28x6)
        (s28x6 :overlap s28x13)
        (s28x13 :overlap s28x15)
        (document-creation-time :before s29h)
        (s29h :overlap s29x)
        (document-creation-time :before s30i2)
        (s30i2 :overlap s30x4)
        (s30x4 :overlap s30x6)
        (document-creation-time :before s31x30)
        (s31x30 :overlap s31x4)
        (s31x30 :overlap s31x5)
        (s31x5 :overlap s31x)
        (s31x :overlap s31x14)
        (s31x30 :overlap s31x10)
        (s31x10 :overlap s31x15)
        (s31x10 :overlap s31x16)
        (s31x16 :overlap s31x19)
        (s31x19 :overlap s31x20)
        (s31x19 :before s31x18)
        (document-creation-time :before s32x)
        (s32x :overlap s32x9)
        (s32x9 :before s32x2)
        (s32x9 :overlap s32i2)
        (s32x9 :before s32x15)
        (s32x :overlap s32x5)
        (s32x :after s32x5)
        (s32x5 :overlap s32x7)
        (document-creation-time :before s33x)
        (s33x :overlap s33x9)
        (s33x9 :overlap s33x4)
        (s33x4 :overlap s33i2)
        (s33i2 :overlap s33x17)
        (s33x17 :overlap s33x12)
        (s33x12 :overlap s33x14)
        (s33i2 :overlap s33i3)
        (s33i3 :overlap s33x7)
        (s33x9 :after s33x2)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (document-creation-time :before s35i2)
        (s35i2 :overlap s35x)
        (s35x :overlap s35x3))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x6)
        (root :modal author)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x23)
        (author :full-affirmative s3i6)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3i7)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x20)
        (author :full-affirmative s5i2)
        (author :neutral-affirmative s5x)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x22)
        (author :full-affirmative s5i3)
        (author :neutral-affirmative s5x27)
        (root :modal author)
        (author :full-affirmative s6x10)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x3)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x10)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (s9x14 :full-affirmative s9x4)
        (s9x4 :unspecified s9x15)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (root :modal author)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x26)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x2)
        (root :modal author)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (s11x31 :full-affirmative s11x6)
        (s11x6 :unspecified s11x10)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (root :modal author)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x)
        (s12x :unspecified s12x17)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x27)
        (s12x27 :unspecified s12x2)
        (author :full-affirmative s12x18)
        (root :modal author)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (s13x14 :full-affirmative s13x10)
        (s13x10 :unspecified s13x11)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (root :modal author)
        (author :full-affirmative s14x15)
        (s14x15 :full-affirmative s14x)
        (s14x :unspecified s14x2)
        (author :full-affirmative s14x15)
        (root :modal author)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (s15x14 :full-affirmative s15x10)
        (s15x10 :unspecified s15x11)
        (s15x14 :full-affirmative s15x7)
        (s15x7 :unspecified s15x10)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :neutral-affirmative s16x2)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :neutral-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x2)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x7)
        (author :full-affirmative s18x8)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x20)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x5)
        (root :modal author)
        (s21x3 :full-affirmative s21x)
        (s21x :unspecified s21i2)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x23)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x15)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x18)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x6)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x7)
        (root :modal author)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22h)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22i3)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22h2)
        (root :modal author)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x16)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x6)
        (author :full-affirmative s24x24)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x4)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x15)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x4)
        (root :modal author)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x8)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x2)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x7)
        (root :modal author)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x15)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x13)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (author :full-negative s28i4)
        (root :modal author)
        (author :full-affirmative s29i2)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29h)
        (root :modal author)
        (author :full-affirmative s30i2)
        (author :neutral-affirmative s30x6)
        (author :full-affirmative s30x4)
        (root :modal author)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (s32x16 :full-affirmative s32x)
        (s32x :unspecified s32x9)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :partial-affirmative s32x16)
        (author :full-affirmative s32x16)
        (root :modal author)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x17)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x14)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x12)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x4)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x9)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x2)
        (author :full-affirmative s33x24)
        (root :modal author)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35i2)
        (author :full-affirmative s35x3))
    :coref ((s1s :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4x3)
        (s5x2 :same-entity s6x11)
        (s5m3 :same-entity s6m2)
        (s5c2 :same-entity s6c)
        (s4x3 :same-entity s7x6)
        (s4x2 :same-entity s7x13)
        (s7c :same-entity s8c)
        (s7x13 :same-entity s8x15)
        (s9x14 :same-entity s10x3)
        (s11x31 :same-entity s12x18)
        (s12x18 :same-entity s12x15)
        (s3i4 :same-entity s12i2)
        (s12x15 :same-entity s13x14)
        (s12i2 :same-entity s13i4)
        (s13x14 :same-entity s14x15)
        (s14x15 :same-entity s15x14)
        (s7x5 :same-entity s16x11)
        (s16o3 :same-entity s17o)
        (s16o2 :same-entity s17o2)
        (s18x8 :same-entity s19x14)
        (s7x6 :same-entity s20x11)
        (s21x3 :same-entity s22x27)
        (s21c :same-entity s23c)
        (s24x2 :same-entity s25x13)
        (s3m :same-entity s25p)
        (s25p :same-entity s26m)
        (s25x13 :same-entity s27x14)
        (s24x13 :same-entity s27x10)
        (s17i2 :same-entity s28i4)
        (s8c :same-entity s28c)
        (s27x14 :same-entity s29x8)
        (s1s :same-entity s30x13)
        (s24x20 :same-entity s30x11)
        (s28x12 :same-entity s30x10)
        (s3i8 :same-entity s31i3)
        (s28c :same-entity s31c)
        (s31x2 :same-entity s32x16)
        (s30x10 :same-entity s32x4)
        (s31c :same-entity s32c)
        (s32x12 :same-entity s33x24)
        (s32x4 :same-entity s34x11)
        (s33x3 :same-entity s34x8)
        (s1s :same-entity s35i3)
        (s4x2 :same-entity s35x6)
        (s26m :same-entity s35m)))

### Differences between run 1 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 设计-01 :aspect performance
  you have, the gold does not: and; and :op1 identity-91; 节目 :mod 竞赛; 竞赛; 设计-01 :aspect state; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: 有别-01 :ARG1 各季; 进行-04 :mod 都; 都
  you have, the gold does not: 有别-01 :other-role 各季; identity-91 :aspect state
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; 担任-01 :ARG0 individual-person; 总监 :mod 专栏; 专栏 :mod 时尚; 担任-01 :aspect performance; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审; identity-91; identity-91 :ARG1 individual-person ... (7 more)
  you have, the gold does not: 主持人 :place 本季; identity-91 :ARG2 person; identity-91 :ARG1 person; 担任-01 :ARG0 person; 总监 :topic 专栏; 专栏 :topic 时尚; 担任-01 :aspect state; person; person :name name; 取代-01 :ARG2 设计师; 取代-01 :place 位置; 位置 :mod 评审; 取代-01 :temporal 起; 起 ... (7 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔
  you have, the gold does not: 争取-01 :ARG1 头衔
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; and :op2 vehicle; name :op3 "汽车"; vehicle :mod 型; vehicle :quant 1; vehicle :unit 辆; 价值-01 :ARG0 and; 价值-01 :ARG1 monetary-quantity; 50000; 100000; identity-91 :ARG1 销售-01
  you have, the gold does not: 专访-01 :place 内页; and :op2 汽车; 汽车; 汽车 :quant 1; 汽车 :unit 辆; 汽车 :mod vehicle; 汽车 :mod 型; 价值-01 :ARG1 and; 价值-01 :ARG2 monetary-quantity; identity-91 :ARG2 销售-01; 销售-01 :ARG0 设计师
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 刊登-01 :ARG0 magazine; 25000
  you have, the gold does not: 刊登-01 :ARG2 magazine; identity-91 :aspect state; 得到-01 :mod 并; 并
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体
  you have, the gold does not: 告知-01 :ARG2 设计师; 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance
  you have, the gold does not: 风格 :mod 设计; 设计; 风格 :possessor 设计师; 须-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; 淘汰-01 :ARG1 优胜者
  you have, the gold does not: 设计师 :part 每队; have-91 :ARG2 and
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; 侍应服 :mod 男; and :op2 侍应服; 侍应服; 侍应服 :mod 女; and :op3 球童服; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; 俱乐部 :topic 社交 ... (1 more)
  you have, the gold does not: 设计师 :part 每队; 每队; 侍应服 :mod and; and :op1 男; and :op2 女; and :op2 球童服; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; 创办-01 :ARG0 person; person; person :name name; identity-91 :ARG1 person; identity-91 :aspect state; and
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: have-91 :ARG1 and; 淘汰-01 :ARG0 优胜者; 作为-02 :mod 并; 并
  you have, the gold does not: have-91 :ARG2 and; 获得-01 :mod 不仅; 不仅; 作为-02 :mod 并会; 并会
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 用作-01 :ARG1 礼服; 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 品牌; name :op1 surprise; surprise; 品牌 :topic 香水; 品牌 :possessor individual-person; 宣传-01 :aspect process; 设计-01 :affectee individual-person; individual-person ... (12 more)
  you have, the gold does not: 用作-01 :ARG0 礼服; 宣传-01 :ARG1 品牌; 品牌 :mod 香水; 品牌 :possessor person; person; person :name name; 宣传-01 :aspect performance; 设计-01 :affectee person; 设计师 :part 每队; 用作-01 :ARG0 礼服; 拍摄-01 :ARG1 电视广告; 电视广告; 拍摄-01 :aspect performance; 用作-01 :ARG0 礼服 ... (3 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: have-91 :ARG1 and; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :unit 位; 优胜者 :quant 2; and :op3 and; and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person; individual-person; individual-person :name name; 穿-01 :ARG1 设计-01; 设计-01 :ARG0 优胜者; 穿-01 :mod 分别 ... (11 more)
  you have, the gold does not: have-91 :ARG2 and; 获得-01 :ARG0 设计师; 设计师; 设计师 :mod 优胜; 设计师 :quant 2; 设计师 :unit 位; and :op3 穿着-01; 穿着-01; 穿着-01 :ARG0 person; person; person :name name; 穿着-01 :ARG1 设计-01; 设计-01 :ARG0 设计师; 优胜 ... (11 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 素材 :material 五金
  you have, the gold does not: 作为-01 :ARG0 设计师; 素材 :mod 五金; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: have-91 :ARG1 and; 淘汰-01 :ARG1 优胜者
  you have, the gold does not: have-91 :ARG2 and
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: 选择-01 :ARG1 队员; 选择-01 :reason have-mod-91; have-mod-91; have-mod-91 :ARG0 人数; 人数 :part 队; have-mod-91 :ARG2 不均; 不均; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name
  you have, the gold does not: 选择-01 :ARG1 加入-01; 选择-01 :reason 均; 均; 均 :polarity -; 均 :ARG1 人数; 人数 :possessor 队; 均 :aspect state; and :op1 person; person; person :name name; and :op2 person; person; person :name name
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: 队员 :part organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name
  you have, the gold does not: organization :part 队员; 加入-01 :aspect performance; consecutive :op2 选择-01; 选择-01 :ARG0 他们; 他们; 选择-01 :ARG1 person; person; person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 设计师; 设计师 :mod 剩下; 剩下; 拍档 :mod 设计师
  you have, the gold does not: 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 作为-01 :ARG0 设计师; 拍档 :possessor 设计师; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 晚会 :topic 毕业; and :op3 投选-00; 投选-00; 投选-00 :ARG0 高中生; 投选-00 :ARG1 设计-01; 心爱-01 :ARG1 设计-01; 心爱-01; 心爱-01 :ARG0 高中生; 投选-00 :aspect performance; 投选-00 :manner 投票-01; 投票-01; 投票-01 :ARG0 高中生
  you have, the gold does not: 完成-01 :ARG0 设计师; 晚会 :mod 毕业; 展示-01 :ARG0 设计师; 设计-01 :aspect performance; 前往-01 :temporal 晚上; 晚上; 前往-01 :mod 更; 更; and :op3 投选-01; 投选-01; 投选-01 :ARG0 高中生; 投选-01 :ARG1 设计-01; 设计-01 :mod 心爱; 心爱 ... (8 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :quant 1; ordinal-entity :unit 个; ordinal-entity :range 本季; ordinal-entity :mod 最后; 获得-01 :aspect state; 获得-01 :modal-strength full-affirmative
  you have, the gold does not: 淘汰-01 :place 挑战; 挑战 :mod 本季; 挑战 :mod 最后; 挑战 :quant 1; 挑战 :unit 个; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; implicit-predicate :ARG2 队; 队 :quant 1; implicit-predicate :aspect state; 须-01 :ARG1 and; and :op1 为-01; 为-01; 为-01 :ARG0 museum; 为-01 :ARG1 灵感; 为-01 :aspect state; 软件 :topic 设计-01; 设计-01 :aspect process ... (8 more)
  you have, the gold does not: 须-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 设计师; identity-91 :ARG2 队; 队 :mod 人; identity-91 :aspect state; 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感 ... (7 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91 :ARG2 预算; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; have-91 :purpose 完成-01; have-91 :aspect state
  you have, the gold does not: have-91 :ARG2 and; and :op1 预算; 预算 :purpose 购买-01; and :op2 时间; 时间 :purpose 完成-01; have-91 :mod 并会; 并会
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: monetary-quantity :value 10000
  you have, the gold does not: monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 进行-04 :aspect performance; and :op2 协助-02; 协助-02; 协助-02 :ARG0 助手; 协助-02 :ARG1 设计师; 协助-02 :ARG2 完成-01 ... (10 more)
  you have, the gold does not: but-91; but-91 :ARG1 告知-01; 告知-01 :ARG1 进行-04; 进行-04 :manner 形式; 形式; 形式 :mod 队制; 进行-04 :polarity -; 进行-04 :temporal 起; 进行-04 :aspect state; but-91 :ARG2 and; and :op1 协助-01; 协助-01; 协助-01 :ARG0 助手; 协助-01 :ARG1 设计师 ... (9 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and :op1 设计-01; 时装 :mod 封面; 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity
  you have, the gold does not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 设计-01; 时装 :topic 封面; 封面 :mod 杂志; 设计-01 :affectee magazine; magazine; magazine :name name; 须-01 :place 挑战; 须-01 :aspect state; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity ... (5 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person; individual-person; individual-person :name name; 穿-01 :ARG1 设计; 设计; 设计 :mod 优胜; 穿-01 :aspect performance; 刊载-01 :ARG0 封面; 封面 :part magazine; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: and :op1 穿着-01; 穿着-01; 穿着-01 :ARG0 person; person; person :name name; 穿着-01 :ARG1 设计-01; 设计-01; 设计-01 :mod 优胜; 设计-01 :aspect performance; 穿着-01 :aspect performance; 刊载-01 :ARG2 设计-01; 刊载-01 :place 封面; magazine :part 封面; magazine :mod 号 ... (2 more)
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 时尚之都 :place continent; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 前往-01 :purpose and; and; and :op1 汲取-01; and :op2 设计-01; 时装 :manner 定制
  you have, the gold does not: continent :part 时尚之都; identity-91 :ARG1 时尚之都; identity-91; identity-91 :ARG2 and; identity-91 :aspect state; 助手 :possessor 设计师; 前往-01 :purpose 汲取-01; 汲取-01 :purpose 设计-01; 时装 :mod 定制; 前往-01 :mod 分别; 分别; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and :op1 运用-01; 运用-01 :ARG0 individual-person; individual-person; individual-person :name name; 淘汰-01 :ARG1 individual-person; 运用-01 :ARG1 机会; 给予-01 :ARG2 individual-person; and :op2 须-01; 须-01 :ARG0 individual-person; 留-01 :ARG0 individual-person; 留-01 :mod 却 ... (3 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 and; and :op1 identity-91; 给予-01 :ARG1 生死战; 给予-01 :ARG2 person; person; person :name name; 给予-01 :aspect performance; and :op2 运用-01; 运用-01 :ARG0 person; 运用-01 :ARG1 生死战; and :op3 淘汰-01; 淘汰-01 :ARG1 person; 淘汰-01 :place 挑战 ... (8 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 and
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; ordinal-entity :unit 场; 设计师 :ARG1 晋身-00; 晋身-00; 晋身-00 :ARG1 时装周; 晋身-00 :aspect performance; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 挑战 :mod 本季; 挑战 :mod 最后; 挑战 :quant 1; 挑战 :unit 场; 晋身-01 :ARG0 设计师; 晋身-01; 晋身-01 :ARG1 时装周; 晋身-01 :aspect performance; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 须-01 :ARG1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 预算; 运用-01 :purpose 设计-01; 设计-01 :range 内; 内; 内 :op1 temporal-quantity; 运用-01 :aspect performance; and :op2 拜访-01; 拜访-01 :ARG0 individual-person; individual-person; individual-person :name name; 拜访-01 :manner 亲自 ... (15 more)
  you have, the gold does not: 须-01 :ARG1 设计-01; 设计-01 :instrument 预算; 设计-01 :duration temporal-quantity; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; 拜访-01 :ARG0 person; person; person :name name; 拜访-01 :mod 亲自; and :op2 指导-01; 指导-01 :ARG0 person; and :temporal 期间 ... (18 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and; and :op1 须-01; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列; include-91 :aspect state ... (20 more)
  you have, the gold does not: but-91; but-91 :ARG2 consecutive; consecutive; consecutive :op1 须-01; 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; 系列 :part 设计; 展示-01 :ARG2 评审; 展示-01 :temporal 后 ... (15 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01 :ARG1 and; and :op1 运用-01; 时间 :mod 剩下; 剩下; 运用-01 :purpose 完成-01; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣; 衣 ... (20 more)
  you have, the gold does not: 须-01 :ARG1 consecutive; consecutive; consecutive :op1 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 工作 :mod 准备; 准备; 工作 :topic 系列; 系列 :mod 时装周; 系列 :mod 最后; 继续-01 :manner 运用-01; 剩下-01 :ARG0 时间; 剩下-01 ... (15 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其
  you have, the gold does not: and :op1 选出-01; 选出-01 :manner 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 系列 :part 优缺点; 系列 :possessor 评审; 选出-01 :mod 并; 并
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: identity-91 :ARG2 回顾-01; 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 回顾-01; 设计师 :part implicit-argument; 回顾-01 :manner 一同; 一同; 回顾-01 :aspect performance
  you have, the gold does not: identity-91 :ARG2 回顾; 回顾; 回顾 :topic show; show; show :name name; name :op1 "天桥"; name :op2 "骄子"; show :ord ordinal-entity; 第十一季 :part 设计师; 第十一季; name
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative identity-91(s5)); (author :neutral-affirmative 得到-01(s5)); (author :full-affirmative identity-91(s5)); (author :neutral-affirmative 获得-01(s5)); (得到-01(s6) :overlap 刊登-01(s6)); (得到-01(s6) :overlap 提供-01(s6)); (设计师(s5) :same-entity 设计师(s6)); (来到-01(s7) :overlap 告知-01(s7)); (告知-01(s7) :before 分-01(s7)); (设计师(s4) :same-entity 设计师(s7)); (须-01(s8) :overlap 为-02(s8)); (为-02(s8) :overlap 设计-01(s8)); (设计-01(s8) :overlap 代表-01(s8)); (代表-01(s8) :overlap 设计-01(s8)); (author :full-affirmative 设计-01(s8)) ... (284 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before 首播-01(s1)); (首播-01(s1) :overlap identity-91(s1)); (document-creation-time :before identity-91(s2)); (identity-91(s2) :overlap 有别-01(s2)); (author :full-affirmative identity-91(s2)); (identity-91(s3) :overlap 取代-01(s3)); (identity-91(s3) :overlap identity-91(s3)); (author :full-affirmative 得到-01(s5)); (author :full-affirmative 获得-01(s5)); (magazine(s3) :same-entity magazine(s5)); (来到-01(s7) :before 告知-01(s7)); (告知-01(s7) :overlap 分-01(s7)); (author :full-affirmative identity-91(s7)); (须-01(s8) :overlap 设计-01(s8)); (have-91(s9) :overlap 获得-01(s9)); (author :full-affirmative have-91(s9)); (author :full-affirmative 完成-01(s9)); (author :full-affirmative 获得-01(s9)); (author :full-affirmative 豁免-01(s9)); (author :full-affirmative 淘汰-01(s9)); (have-91(s11) :overlap 获得-01(s11)); (have-91(s11) :overlap 作为-02(s11)); (author :full-affirmative have-91(s11)); (author :full-affirmative 完成-01(s11)); (author :full-affirmative 获得-01(s11)); (author :full-affirmative 豁免-01(s11)); (author :full-affirmative 淘汰-01(s11)) ... (143 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 设计-01 :aspect performance
  you have, the gold does not: and; and :op1 identity-91; 节目 :topic 竞赛; 竞赛; 设计-01 :aspect process; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  you have, the gold does not: identity-91 :aspect state
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; 担任-01 :ARG0 individual-person; 总监 :mod 专栏; and :op3 取代-01; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审; and :op4 identity-91; identity-91; identity-91 :ARG1 individual-person ... (9 more)
  you have, the gold does not: 主持人 :place 本季; identity-91 :ARG2 person; identity-91 :ARG1 person; 担任-01 :ARG0 person; 总监 :topic 专栏; and :op3 contrast-91; contrast-91; contrast-91 :ARG1 取代-01; person; person :name name; 取代-01 :place 位置; 位置 :mod 评审; 取代-01 :temporal 起; 起 ... (9 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔
  you have, the gold does not: 争取-01 :ARG1 头衔
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 得到-01; 专访-01 :mod 内页; 内页 :part 杂志; and; 50000; 100000; and :op2 获得-01; identity-91 :ARG1 销售-01
  you have, the gold does not: 专访-01 :place 内页; 内页 :mod 杂志; and :op5 获得-01; identity-91 :ARG2 销售-01; 销售-01 :ARG0 设计师
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 刊登-01 :ARG0 magazine; 25000
  you have, the gold does not: 刊登-01 :ARG1 magazine; 刊登-01 :ARG2 模特儿; identity-91 :aspect state; 得到-01 :mod 并; 并
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: and :op1 来到-01; and :op2 告知-01; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 分-01 :aspect performance
  you have, the gold does not: and :op1 consecutive; consecutive; consecutive :op1 来到-01; consecutive :op2 告知-01; 告知-01 :ARG2 设计师; 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state; and :op2 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :temporal 事先 ... (2 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance
  you have, the gold does not: 风格 :mod 设计; 设计; 风格 :possessor 设计师; 须-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; 淘汰-01 :ARG1 优胜者
  you have, the gold does not: 设计师 :part 每队; have-91 :ARG2 and
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; 演员 :mod 知名; 知名; 俱乐部 :topic 社交; 社交 :mod 乒乓
  you have, the gold does not: 设计师 :part 每队; 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; 创办-01 :ARG0 person; person; person :name name; identity-91 :ARG1 person; 知名-01 :ARG0 演员; 知名-01; 知名-01 :aspect state; identity-91 :aspect state
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: have-91 :ARG1 and; 淘汰-01 :ARG0 优胜者; 制服 :possessor company; company; company :name name
  you have, the gold does not: have-91 :ARG2 and; 获得-01 :mod 不仅; 不仅; 制服 :possessor organization; organization; organization :name name
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 用作-01 :ARG2 宣传-01; 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 品牌; 品牌; 品牌 :name name; name :op1 surprise; surprise; 品牌 :topic 香水; 品牌 :possessor individual-person; 宣传-01 :aspect process ... (16 more)
  you have, the gold does not: 设计-01 :affectee person; person; person :name name; name :op2 "·"; name :op3 "克隆"; 用作-01 :purpose 宣传-01; 宣传-01 :ARG1 product; product; product :name name; product :mod 香水品牌; 香水品牌; product :possessor person; 宣传-01 :aspect performance; 设计师 :part 每队 ... (8 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: have-91 :ARG1 and; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :unit 位; 优胜者 :quant 2; and :op3 and; and :op1 穿-01; 穿-01 :ARG0 individual-person; individual-person; individual-person :name name; 设计-01 :ARG0 优胜者; and :op2 拍摄-00; 拍摄-00; 拍摄-00 :ARG1 individual-person ... (7 more)
  you have, the gold does not: have-91 :ARG2 and; 获得-01 :ARG0 设计师; 设计师; 设计师 :quant 2; 设计师 :unit 位; 设计师 :mod 优胜; and :op3 穿-01; 穿-01 :ARG0 person; person; person :name name; 优胜; 穿-01 :purpose and; and :op1 拍摄-01; 拍摄-01 ... (6 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 素材 :material 五金; 包含-01 :ARG1 设计; 设计; 设计 :quant 6; 设计 :unit 款
  you have, the gold does not: 素材 :mod 五金; 包含-01 :ARG1 设计-01; 设计-01; 设计-01 :quant 6; 设计-01 :unit 款; 设计-01 :aspect performance; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: have-91 :ARG1 and; 淘汰-01 :ARG1 优胜者
  you have, the gold does not: have-91 :ARG2 and
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: 设计师 :part organization; 选择-01 :reason have-mod-91; have-mod-91; have-mod-91 :ARG0 人数; have-mod-91 :ARG2 不均; 不均; and :op1 individual-person; individual-person; individual-person :name name; and :op2 individual-person; individual-person; individual-person :name name
  you have, the gold does not: organization :part 设计师; 选择-01 :reason 均; 均; 均 :polarity -; 均 :ARG1 人数; and :op1 person; person; person :name name; and :op2 person; person; person :name name
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: 队员 :part organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name
  you have, the gold does not: organization :part 队员; 加入-01 :aspect performance; 选择-01 :mod 并; 并; consecutive :op2 选择-01; 选择-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number plural; 选择-01 :ARG1 person; person; person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 设计师; 设计师 :mod 剩下; 剩下; 拍档 :mod 设计师
  you have, the gold does not: 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 拍档 :possessor 设计师; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 晚会 :topic 毕业; 展示-01 :ARG2 高中生; 投选-00 :manner 投票-01; 投票-01; 投票-01 :ARG0 高中生
  you have, the gold does not: 完成-01 :ARG0 设计师; 晚会 :mod 毕业; 前往-01 :temporal 晚上; 晚上; 前往-01 :mod 更; 更; 展示-01 :ARG0 设计师; 设计-01 :aspect performance; 展示-01 :recipient 高中生; 心爱-01 :aspect state; 设计-01 :aspect performance; 投选-00 :manner 方式; 方式; 方式 :topic 投票 ... (3 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 豁免-01 :ARG2 挑战; ordinal-entity :quant 1; 获得-01 :aspect state; 获得-01 :modal-strength full-affirmative
  you have, the gold does not: 淘汰-01 :place 挑战; ordinal-entity :value 1; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; implicit-predicate :ARG2 队; 队 :quant 1; implicit-predicate :aspect state; 须-01 :ARG1 and; and :op1 为-01; 为-01; 为-01 :ARG0 museum; 为-01 :ARG1 灵感; 为-01 :aspect state; 软件 :topic 设计-01; 设计-01 :aspect process ... (8 more)
  you have, the gold does not: 须-01 :ARG1 队; 队 :mod 人; 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感; 为-02 :purpose and; and :op1 运用-01; 软件 :mod 布料设计; 布料设计 ... (5 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91 :ARG2 预算; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; have-91 :aspect state
  you have, the gold does not: have-91 :ARG2 and; and :op1 预算; 预算 :purpose 购买-01; and :op2 时间; have-91 :mod 并; 并
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: monetary-quantity :value 10000
  you have, the gold does not: monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and; and :op1 进行-04; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 进行-04 :aspect performance; and :op2 协助-02; have-reason-91 :ARG1 协助-02; have-reason-91; have-reason-91 :ARG2 identity-91 ... (6 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 but-91; but-91; but-91 :ARG1 告知-01; 告知-01 :ARG1 进行-04; 进行-04 :manner 形式; 形式; 形式 :mod 队制; 进行-04 :polarity -; 进行-04 :temporal 起; 进行-04 :aspect state; but-91 :ARG2 协助-02; 完成-01 :ARG0 设计师; 协助-02 :reason identity-91 ... (4 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity
  you have, the gold does not: 设计-01 :affectee magazine; magazine; magazine :name name; 封面 :mod 杂志; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; identity-91 :aspect state
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: 穿-01 :ARG0 individual-person; individual-person; individual-person :name name; 穿-01 :ARG1 设计; 设计; 设计 :mod 优胜; 封面 :part magazine; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: 穿-01 :ARG0 person; person; person :name name; 穿-01 :ARG1 设计-01; 设计-01; 设计-01 :mod 优胜; 设计-01 :aspect performance; magazine :part 封面; 刊载-01 :ARG1 设计-01; 刊载-01 :temporal date-entity
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 前往-01 :purpose and; and; and :op1 汲取-01; and :op2 设计-01; 时装 :manner 定制; 定制; 时装 :mod 高级; 高级
  you have, the gold does not: 助手 :possessor 设计师; identity-91 :ARG1 时尚之都; identity-91; identity-91 :ARG2 and; identity-91 :aspect state; 前往-01 :mod 分别; 分别; 前往-01 :purpose 汲取-01; 汲取-01 :purpose 设计-01; 时装 :mod 高级定制; 高级定制; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91; identity-91 :ARG1 挑战; identity-91 :ARG2 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and; and :op1 运用-01; 运用-01 :ARG0 individual-person; individual-person; individual-person :name name; 淘汰-01 :ARG1 individual-person; 运用-01 :ARG1 机会; 给予-01 :ARG2 individual-person ... (9 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 运用-01; 运用-01 :ARG0 person; person; person :name name; 淘汰-01 :ARG1 person; 淘汰-01 :place 挑战; 挑战 :mod 上场; 上场; 运用-01 :ARG1 生死战; 给予-01 :ARG0 生死战; 给予-01 :ARG2 person; 给予-01 :aspect performance; 运用-01 :place 挑战 ... (7 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 and
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 设计师 :ARG1 晋身-00; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 晋身-00 :ARG0 设计师; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 包含-01 :ARG1 设计; 设计; 设计 :unit 款; 设计 :quant 12; 设计-01 :range 内; 内; 内 :op1 temporal-quantity; and :op2 拜访-01; 拜访-01 :ARG0 individual-person; individual-person; individual-person :name name; 拜访-01 :manner 亲自; 拜访-01 :temporal 期间; 工作-01 :ARG0 设计师 ... (10 more)
  you have, the gold does not: 包含-01 :ARG1 设计-01; 设计-01; 设计-01 :quant 12; 设计-01 :unit 款; 设计-01 :aspect performance; 运用-01 :duration temporal-quantity; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; 拜访-01 :ARG0 person; person; person :name name; 拜访-01 :mod 亲自 ... (17 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01 :ARG0 设计师; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列; include-91 :aspect state; 展示-00 :ARG2 评审; 展示-00 :aspect performance; have-reason-91 :ARG1 须-01; have-reason-91; have-reason-91 :ARG2 晋身-00 ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG2 and; 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计-01; 系列 :part 设计-01; 展示-01 :recipient 评审; 展示-01 :aspect performance; 须-01 :reason 晋身-00; 晋身-00 :mod 只有; 须-01 :aspect state; 选出-01 :mod 并; 并
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 时间 :mod 剩下; 剩下; 运用-01 :purpose 完成-01; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣; 衣; 试-01 :aspect performance; and :op2 讨论-01; 讨论-01 :ARG1 设计-01 ... (17 more)
  you have, the gold does not: 剩下-01 :ARG0 时间; 剩下-01; 剩下-01 :aspect state; 运用-01 :purpose 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 工作 :mod 准备; 准备; 工作 :topic 系列; 系列 :mod 时装周; 系列 :mod 最后; 继续-01 :aspect performance; and :op2 试衣-01 ... (12 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 冠军 :mod 本季; 点出-01 :purpose 选出-01; and :part 系列; 系列 :mod 其; 其
  you have, the gold does not: 冠军 :place 本季; 选出-01 :manner 点出-01; 系列 :part 优点; 系列 :possessor 评审; 系列 :part 缺点; 选出-01 :mod 并; 并
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 设计师 :part implicit-argument; 往事 :mod 本季; 回顾-01 :manner 一同; 一同
  you have, the gold does not: 回顾-01 :ARG1 第十一季; 第十一季; 设计师 :mod 第十一季; 第十一季; 往事 :place 本季
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (得到-01(s5) :overlap 价值-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :neutral-affirmative 获得-01(s5)); (来到-01(s7) :overlap 告知-01(s7)); (告知-01(s7) :before 分-01(s7)); (author :full-affirmative 分-01(s7)); (设计-01(s8) :overlap 代表-01(s8)); (代表-01(s8) :overlap 设计-01(s8)); (author :full-affirmative 为-02(s8)); (author :full-affirmative 设计-01(s8)); (author :full-affirmative 设计-01(s8)); (设计师(s7) :same-entity 设计师(s8)); (have-91(s9) :after 获得-01(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (设计师(s9) :full-affirmative 豁免-01(s9)) ... (212 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (首播-01(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap 有关-01(s1)); (有关-01(s1) :overlap 设计-01(s1)); (document-creation-time :before identity-91(s2)); (identity-91(s2) :overlap 有别-01(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :before 担任-01(s3)); (担任-01(s3) :overlap identity-91(s3)); (担任-01(s3) :overlap identity-91(s3)); (本季(s3) :same-entity 本季(s3)); (author :full-affirmative 获得-01(s5)); (magazine(s3) :same-entity magazine(s5)); (得到-01(s6) :overlap 胜出-01(s6)); (author :full-affirmative identity-91(s6)); (来到-01(s7) :before 告知-01(s7)); (告知-01(s7) :overlap identity-91(s7)); (来到-01(s7) :overlap 分为-01(s7)); (author :full-affirmative identity-91(s7)); (author :full-affirmative 分为-01(s7)); (须-01(s8) :unspecified 为-02(s8)); (为-02(s8) :unspecified 设计-01(s8)); (have-91(s9) :overlap 获得-01(s9)); (author :full-affirmative have-91(s9)); (author :full-affirmative identity-91(s9)); (author :full-affirmative identity-91(s9)); (author :full-affirmative 完成-01(s9)); (author :full-affirmative 获得-01(s9)) ... (161 more)

## Practice document 3 (zh-t0013)

The document, one sentence per line: the sentence number, a tab, its words.

1	2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。
2	据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， 震源 深度 为 15.5 千米 ， 并 在 花莲 县 秀林 乡 和平 村 观测 到 中央 气象署 地震 分级 中 最大 烈度 6 强 的 地震 和 麦加利 地震 烈度 表 中 的 8 （VIII） 度 。
3	地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。
4	截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 2 人 失联 ， 另有 多 栋 房屋 倒塌 或 半倒 ， 许多 道路 、 桥梁 、 维生 流水线 、 学校 等 基建 受到 不同 程度 的 损毁 ， 其中 又 以 台湾 东部 的 灾情 最为 严重 。
5	另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时 接驳 疏运 通勤 人潮 。
6	中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。
7	过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。
8	争议 ：
9	中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只好 与 妻子 花莲 县长 徐榛蔚 外宿 。
10	视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 媒体 访问 时 表示 “ 自古 以来 大灾 大难 ， 我们 要 惜福 ， 才能 息灾 ， 造 任何 口业 ， 都 会 祸延 子孙 。”
11	新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。
12	台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元 的 金额 真的 是 太 离谱 了 ！” 其 发言 其后 广受 公众 质疑 为 道德 勒索 ， 更有 网民 引用 其 党 主席 柯文哲 过往 于 台北市长 任内 之 言论 批评 ： “ 最 讨厌 遇到 地震 等 灾难 就要 捐 一个月 的 薪水 ， ‘ 我 又 没 贪污 ， 我 怎么 （ 有 ） 那么 多 钱 ？ ’ ” 。
13	张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人 大家 一心 。 ”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1e / 地震-01
        :mod (s1n / 逆冲)
        :aspect performance)
    :place (s1j / 近海
        :place (s1c / county
            :name (s1m / name :op1 "花莲" :op2 "县")
            :place (s1t / country
                :name (s1m2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :time "7h58m09s")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2g / 观测-01
            :ARG0 (s2o / government-organization
                :name (s2n1 / name :op1 "中央" :op2 "气象署"))
            :aspect performance))
    :ARG1 (s2a / and
        :op1 (s2h / have-place-91
            :ARG1 (s2zz / 震中)
            :ARG2 (s2c / and
                :op1 (s2b / 北纬 :quant 23.77 :unit (s2d / 度))
                :op2 (s2e / 东经 :quant 121.66 :unit (s2d2 / 度)))
            :aspect state)
        :op2 (s2r / 达到-01
            :ARG0 (s2s / 震级
                :mod (s2li / 里氏)
                :part-of (s2q / 地震))
            :ARG1 (s2k / seismic-quantity :quant 7.2 :unit (s2ji / 级) :scale (s2ml / ML))
            :aspect state)
        :op3 (s2i / identity-91
            :ARG1 (s2sh / 深度 :mod (s2y / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2qm / 千米))
            :aspect state)
        :op4 (s2ob / 观测-01
            :ARG0 s2o
            :ARG1 (s2an / and
                :op1 (s2li2 / 烈度
                    :mod (s2mx / 最大)
                    :quant (s2s6 / 6强)
                    :place (s2fj / 分级
                        :mod (s2dz / 地震)
                        :part-of s2o))
                :op2 (s2li3 / 烈度
                    :quant 8
                    :place (s2bi / 表
                        :name (s2n3 / name :op1 "麦加利" :op2 "地震" :op3 "烈度" :op4 "表"))))
            :place (s2cu / 村
                :name (s2n4 / name :op1 "和平")
                :place (s2xi / 乡
                    :name (s2n5 / name :op1 "秀林")
                    :place (s2hl / county
                        :name (s2n6 / name :op1 "花莲" :op2 "县"))))
            :mod (s2bg / 并)
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3j / 警报
        :quant 2
        :unit (s3z / 则)
        :mod (s3g / 国家级)
        :ARG1-of (s3i / identity-91
            :ARG2 (s3a / and
                :op1 (s3d1 / date-entity :time "7h58m18s")
                :op2 (s3d2 / date-entity :time "24s"))
            :mod (s3fb / 分别)
            :aspect state))
    :place (s3t / 全台)
    :temporal (s3q / 期间 :op1 (s3e / 地震))
    :mod (s3gg / 共)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4e / 地震 :mod (s4th / 该次))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01 :ARG0 (s4p1 / 人 :quant 17) :aspect performance)
            :op2 (s4s / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155) :aspect performance)
            :op3 (s4u / 留置-01 :ARG1 (s4p3 / 人 :quant 37) :aspect performance)
            :op4 (s4m / 失联-01 :ARG0 (s4p4 / 人 :quant 2) :aspect performance))
        :place (s4t / 全台)
        :temporal (s4c / 截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time "11h45m"))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4d1 / 倒塌-01 :ARG0 (s4h / 房屋 :quant (s4mu / 多) :unit (s4dd / 栋)) :aspect performance)
        :op2 (s4d2 / 半倒-01 :ARG0 s4h :aspect performance)
        :mod (s4ly / 另有))
    :op3 (s4r / 受到-01
        :ARG0 (s4i / and
            :op1 (s4rd / 道路)
            :op2 (s4br / 桥梁)
            :op3 (s4lf / 流水线 :mod (s4wz / 维生))
            :op4 (s4sc / 学校)
            :op5 (s4de / 等)
            :quant (s4xu / 许多)
            :mod (s4ji / 基建))
        :ARG1 (s4sh / 损毁 :mod (s4cd / 程度 :mod (s4bt / 不同)))
        :aspect state)
    :op4 (s4g / have-degree-91
        :ARG1 (s4zq / 灾情 :place (s4df / 东部 :part-of (s4tw / 台湾)))
        :ARG2 (s4y / 严重)
        :ARG3 (s4zu / 最)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 停驶-01
        :ARG0 (s5an / and
            :op1 (s5x / railway-line :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5gt / 高铁)
            :op3 (s5xt / 系统 :mod (s5jy / 捷运) :mod (s5ge / 各)))
        :cause (s5s / 适逢-01
            :ARG0 (s5fs / 发生-01 :ARG0 (s5e / 地震) :aspect performance)
            :ARG1 (s5sd / 时段 :mod (s5tq / 通勤高峰))
            :aspect state)
        :mod (s5yd / 一度)
        :mod (s5qm / 全面)
        :aspect performance)
    :op2 (s5q / 启动-01
        :ARG0 (s5yz / 业者 :mod (s5kg / 客运) :quant (s5dj / 多) :unit (s5jia / 家))
        :ARG1 (s5jb / 接驳 :mod (s5ls / 临时))
        :purpose (s5sy / 疏运-01
            :ARG0 s5yz
            :ARG1 (s5rc / 人潮 :mod (s5tg / 通勤))
            :aspect performance)
        :temporal (s5hx / 后续)
        :aspect performance)
    :mod (s5lw / 另外))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6j / 均)
    :cause (s6y / 影响-01 :ARG0 (s6e / 地震) :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7e / 地震
            :quant 7
            :unit (s7ci / 次)
            :mod (s7gm / 规模 :quant (s7at / at-least :op1 7.0)))
        :place (s7tw / country :name (s7n / name :op1 "台湾"))
        :duration (s7d / temporal-quantity :quant 50 :unit (s7nn / 年))
        :temporal (s7gq / 过去)
        :mod (s7gg / 共)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7z / 地震
            :mod (s7zj / 最近)
            :quant 1
            :unit (s7ci2 / 次)
            :mod (s7zl / 震级 :quant (s7at2 / at-least :op1 7.0)))
        :ARG2 (s7h / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7da / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9r / have-org-role-91
                :ARG2 (s9pa / political-party :name (s9n2 / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9lw / 立法委员 :place (s9c / county :name (s9n3 / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9zk / 状况 :mod (s9zq / 灾情) :possessor (s9zj / 自家)
            :ARG0-of (s9sl / 散落-01
                :ARG0 (s9wp / 物品 :place (s9w / 屋中))
                :ARG1 (s9yd / 一地)
                :aspect state))
        :ARG2 (s9fb / company :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9w2 / 外宿-01
        :ARG0 (s9b / and
            :op1 (s9h / individual-person :refer-person 3rd :refer-number singular)
            :op2 (s9q / 妻子
                :ARG1-of (s9i / identity-91
                    :ARG2 (s9p2 / person
                        :name (s9n5 / name :op1 "徐榛蔚")
                        :ARG1-of (s9r2 / have-org-role-91
                            :ARG2 s9c
                            :ARG3 (s9xz / 县长))))))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10b / 批评-02
        :ARG0 (s10w / 网友 :quant (s10dp / 大批))
        :ARG1 (s10p / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s10a / and
            :op1 (s10s / 收-01 :ARG0 s10p :ARG1 (s10l / 礼) :extent (s10r / 手软) :aspect performance)
            :op2 (s10i / identity-91 :ARG1 (s10th / thing) :ARG2 (s10m / 民脂民膏) :mod (s10d / 都) :aspect state))
        :temporal (s10h / 后 :op1 (s10fb / 发布-01 :ARG1 (s10v / 视频) :aspect performance))
        :aspect performance)
    :op2 (s10y / 移除-01
        :ARG0 (s10f / person :name (s10n / name :op1 "傅崐萁"))
        :ARG1 s10v
        :temporal (s10sh / 随后)
        :aspect performance)
    :op3 (s10x / 表示-01
        :ARG0 s10f
        :ARG1 (s10q / and
            :op1 (s10xf / 惜福-01 :ARG0 (s10wm / individual-person :refer-person 1st :refer-number plural) :aspect performance
                :temporal (s10zg / 自古以来 :mod (s10dz / 大灾大难)))
            :op2 (s10xz / 息灾-01 :ARG0 s10wm :condition s10xf :aspect performance)
            :op3 (s10hy / 祸延-01
                :ARG0 (s10zz / 造-01 :ARG0 (s10rr / 人) :ARG1 (s10ky / 口业 :mod (s10rh / 任何)) :aspect performance)
                :ARG1 (s10zs / 子孙)
                :mod (s10du / 都)
                :aspect performance))
        :temporal (s10js / 接受-01
            :ARG0 s10f
            :ARG1 (s10fw / 访问 :ARG0 (s10mt / 媒体))
            :temporal (s10dd / date-entity :day 6)
            :aspect performance)
        :mod (s10bn / 并)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11m / 议员
        :quant 28
        :unit (s11w / 位)
        :mod (s11hy / 议会 :place (s11c / city :name (s11n1 / name :op1 "新北市")))
        :example (s11p / person
            :name (s11n / name :op1 "张维倩")
            :ARG1-of (s11r / have-org-role-91
                :ARG2 (s11pt / 党团 :part-of (s11dp / political-party :name (s11n2 / name :op1 "民主" :op2 "进步" :op3 "党")))
                :ARG3 (s11zz / 总召)))
        :mod (s11de / 等))
    :ARG1 (s11a / and
        :op1 (s11j / 捐出-01
            :ARG0 (s11rn / 人 :mod (s11mei / 每))
            :ARG1 (s11xz / 薪资 :quant 2000 :unit (s11yuan / 元))
            :aspect performance)
        :op2 (s11i / identity-91
            :ARG1 (s11zj / 总额)
            :ARG2 (s11mq / monetary-quantity :quant 5.6 :unit (s11wy / 万元))
            :mod (s11gg / 共)
            :aspect state))
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 称-02
        :ARG0 (s12w / person
            :name (s12n1 / name :op1 "王如意")
            :ARG1-of (s12r / have-org-role-91
                :ARG2 (s12bg / 办公室
                    :mod (s12gh / 国会)
                    :part-of (s12z / person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12r0 / have-org-role-91
                            :ARG2 (s12pp / political-party :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 立法委员))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12l / 离谱
            :ARG1 (s12je / 金额 :mod (s12mq / monetary-quantity :quant 5.6 :unit (s12wy / 万元)))
            :degree intensifier)
        :manner (s12j / 进行-01
            :ARG0 s12w
            :ARG1 (s12db / 对比-01
                :ARG1 (s12ju / 捐-01
                    :ARG0 (s12zy / 职员 :mod (s12qt / 全体) :mod (s12yh / 议会 :place (s12jm / county :name (s12n4 / name :op1 "金门县"))))
                    :ARG1 (s12sd / 所得 :mod (s12xz / 薪资) :quant 1 :unit (s12ri / 日))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :mod (s12ze / 则)
        :aspect state)
    :op2 (s12zy2 / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12i / identity-91
            :ARG1 (s12fy / 发言 :possessor s12w)
            :ARG2 (s12ls / 勒索 :mod (s12dd / 道德))
            :aspect state)
        :mod (s12gf / 广)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op3 (s12yy / 引用-01
        :ARG0 (s12wm / 网民 :mod (s12gy / 更有))
        :ARG1 (s12yl / 言论
            :possessor (s12k / person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12r2 / have-org-role-91 :ARG2 s12pp :ARG3 (s12zx / 主席))
                :ARG1-of (s12r3 / have-org-role-91 :ARG3 (s12sz / 台北市长)))
            :temporal (s12gq / 过往 :mod (s12rn / 任内)))
        :purpose (s12pb / 批评-01
            :ARG0 s12wm
            :ARG1 (s12im / implicit-predicate
                :ARG0 s12k
                :ARG1 (s12an / and
                    :op1 (s12tj / 讨厌-01
                        :ARG0 s12k
                        :ARG1 (s12jq / 捐-01
                            :ARG1 (s12sx / 薪水 :quant 1 :unit (s12ge / 月))
                            :condition (s12yd / 遇到-01 :ARG1 (s12zn / 灾难 :example (s12dz / 地震)) :aspect performance)
                            :aspect performance)
                        :degree intensifier
                        :aspect state)
                    :op2 (s12tq / and
                        :op1 (s12tw / 贪污-01 :ARG0 (s12wo / individual-person :refer-person 1st :refer-number singular) :polarity - :aspect performance)
                        :op2 (s12yo / have-91 :ARG1 s12wo :ARG2 (s12qn / 钱 :mod (s12nm / 那么多)) :manner (s12zm / 怎么) :aspect state))))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / person
        :name (s13n / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13r / 人 :mod (s13mg / 每个))
                :ARG1 (s13dx / 多少)
                :aspect performance)
            :ARG2 (s13xy / 心意 :quant 1 :unit (s13f / 份))
            :place (s13jg / 节骨眼 :mod (s13jz / 救灾) :mod (s13zg / 这))
            :mod (s13d / 都)
            :aspect state)
        :op2 (s13e / exist-91
            :ARG2 (s13w / 问题 :mod (s13ds / 多少))
            :polarity -
            :aspect state)
        :op3 (s13y / 一心-01
            :ARG0 (s13t / 人 :refer-person 1st :mod (s13tw / 台湾) :quant (s13dj / 大家))
            :manner (s13o / or :op1 (s13wz / 物质) :op2 (s13js / 精神))
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1d :overlap s1f)
               (s1f :overlap s1e)
               (document-creation-time :before s2x)
               (s2x :overlap s2h)
               (s2x :overlap s2r)
               (s2x :overlap s2i)
               (s2x :overlap s2ob)
               (document-creation-time :before s3f)
               (s3f :overlap s3e)
               (document-creation-time :before s4z)
               (s4z :overlap s4l)
               (s4z :overlap s4s)
               (s4z :overlap s4u)
               (s4z :overlap s4m)
               (s4z :overlap s4d1)
               (s4z :overlap s4d2)
               (s4z :overlap s4r)
               (s4z :overlap s4g)
               (document-creation-time :before s5t)
               (s5t :overlap s5s)
               (s5t :overlap s5fs)
               (s5t :before s5q)
               (s5q :before s5sy)
               (document-creation-time :before s6f)
               (s6f :overlap s6y)
               (document-creation-time :before s7f)
               (document-creation-time :before s7i)
               (document-creation-time :before s9t)
               (s9d :overlap s9t)
               (s9t :overlap s9sl)
               (s9t :before s9w2)
               (document-creation-time :before s10b)
               (s10b :after s10fb)
               (s10b :before s10y)
               (s10y :before s10x)
               (s10js :overlap s10x)
               (s10dd :overlap s10js)
               (document-creation-time :before s11x)
               (s11d :overlap s11x)
               (s11x :overlap s11j)
               (document-creation-time :before s12c)
               (s12c :overlap s12j)
               (document-creation-time :before s12zy2)
               (s12c :before s12zy2)
               (s12zy2 :before s12yy)
               (document-creation-time :before s13c)
               (s13c :overlap s13i)
               (s13c :overlap s13y))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2h)
            (author :full-affirmative s2r)
            (author :full-affirmative s2i)
            (author :full-affirmative s2ob)
            (author :full-affirmative s2g)
            (author :full-affirmative s3f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4u)
            (author :full-affirmative s4m)
            (author :full-affirmative s4d1)
            (author :full-affirmative s4d2)
            (author :full-affirmative s4r)
            (author :full-affirmative s4g)
            (author :full-affirmative s5t)
            (author :full-affirmative s5q)
            (author :full-affirmative s5s)
            (author :full-affirmative s5sy)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7i)
            (author :full-affirmative s9t)
            (author :full-affirmative s9sl)
            (author :full-affirmative s9w2)
            (author :full-affirmative s10b)
            (author :full-affirmative s10s)
            (author :full-affirmative s10i)
            (author :full-affirmative s10y)
            (author :full-affirmative s10x)
            (author :full-affirmative s10xf)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10zz)
            (author :full-affirmative s10js)
            (author :full-affirmative s11x)
            (author :full-affirmative s11j)
            (author :full-affirmative s11i)
            (author :full-affirmative s12c)
            (author :full-affirmative s12j)
            (author :full-affirmative s12db)
            (author :full-affirmative s12ju)
            (author :full-affirmative s12zy2)
            (author :full-affirmative s12i)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12pb)
            (author :full-affirmative s12tj)
            (author :full-affirmative s12jq)
            (author :full-affirmative s12yd)
            (author :full-negative s12tw)
            (author :full-affirmative s12yo)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-negative s13e)
            (author :full-affirmative s13y))
    :coref ((s1e :same-event s2q)
            (s1e :same-entity s3e)
            (s3e :same-entity s4e)
            (s4e :same-entity s5e)
            (s5e :same-entity s6e)
            (s2o :same-entity s2o)
            (s9p :same-entity s10f)
            (s9p :same-entity s10p)
            (s9h :same-entity s10p)
            (s9c :same-entity s9c)
            (s11m :same-entity s11rn)
            (s12w :same-entity s12w)
            (s12z :same-entity s13z)
            (s10v :same-entity s10v)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 发生-01
    :ARG0 (s1e / 地震
        :mod (s1m / 逆冲))
    :place (s1j / 近海
        :place (s1c / county
            :name (s1n1 / name :op1 "花莲" :op2 "县")
            :place (s1t / country
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1u / 上午) :time "7h58m09s")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2o / 观测)
        :source (s2g / government-organization
            :name (s2n1 / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2b / and
        :op1 (s2h / have-place-91
            :ARG1 (s2c / 震中)
            :ARG2 (s2i / and
                :op1 (s2j / 北纬 :quant 23.77 :unit (s2k / 度))
                :op2 (s2l / 东经 :quant 121.66 :unit (s2m / 度)))
            :aspect state)
        :op2 (s2d / 达到-01
            :ARG0 (s2e / 震级
                :mod (s2f / 里氏)
                :part-of (s2q / 地震
                    :place s2c))
            :ARG1 (s2r / seismic-quantity :quant 7.2 :unit (s2s / 级))
            :aspect state)
        :op3 (s2t / identity-91
            :ARG1 (s2u / 深度
                :mod (s2v0 / 震源))
            :ARG2 (s2v / distance-quantity :quant 15.5 :unit (s2w / 千米))
            :aspect state)
        :op4 (s2x / 观测-01
            :ARG1 (s2y / and
                :op1 (s2aa / 烈度
                    :mod (s2ab / 最大)
                    :quant (s2ac / 6强)
                    :place (s2ad / 分级
                        :mod (s2ae / 地震)
                        :possessor (s2af / government-organization
                            :name (s2n2 / name :op1 "中央" :op2 "气象署"))))
                :op2 (s2ag / 烈度
                    :quant 8
                    :unit (s2ah / 度)
                    :place (s2ai / 表
                        :mod (s2aj / 烈度)
                        :mod (s2ak / 麦加利)
                        :mod (s2al / 地震))))
            :place (s2am / human-settlement
                :name (s2n3 / name :op1 "和平" :op2 "村")
                :place (s2an / human-settlement
                    :name (s2n4 / name :op1 "秀林" :op2 "乡")
                    :place (s2ao / county
                        :name (s2n5 / name :op1 "花莲" :op2 "县"))))
            :mod (s2ap / 并)
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / 发布-01
    :ARG1 (s3b / 警报
        :quant 2
        :unit (s3c / 则)
        :mod (s3d / 国家级))
    :place (s3f / 全台)
    :temporal (s3g / 期间
        :op1 (s3e / 地震))
    :mod (s3h / 共)
    :mod (s3i / 分别)
    :temporal (s3j / and
        :op1 (s3k / date-entity :dayperiod (s3l / 上午) :time "7h58m18s")
        :op2 (s3m / date-entity :time "24s"))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 造成-01
        :ARG0 (s4e / 地震
            :mod (s4f / 该次))
        :ARG1 (s4g / and
            :op1 (s4h / 罹难-01
                :ARG0 (s4i / 人 :quant 17)
                :aspect performance)
            :op2 (s4j / 受伤-01
                :ARG0 (s4k / 人 :quant 1155)
                :aspect performance)
            :op3 (s4l / 留置-01
                :ARG1 (s4m / 人 :quant 37)
                :aspect performance)
            :op4 (s4n / 失联-01
                :ARG0 (s4o / 人 :quant 2)
                :aspect performance))
        :place (s4p / 全台)
        :temporal (s4q / 截至
            :op1 (s4r / date-entity :year 2024 :month 4 :day 13 :time "11h45m"))
        :aspect performance)
    :op2 (s4s / or
        :op1 (s4t / 倒塌-01
            :ARG0 (s4u / 房屋 :quant (s4v / 多) :unit (s4w / 栋))
            :aspect performance)
        :op2 (s4x / 半倒-01
            :ARG0 s4u
            :aspect performance))
    :op3 (s4y / 受到-01
        :ARG0 (s4z / and
            :op1 (s4aa / 道路)
            :op2 (s4ab / 桥梁)
            :op3 (s4ac / 流水线 :mod (s4ad / 维生))
            :op4 (s4ae / 学校)
            :op5 (s4af / 等))
        :ARG1 (s4ag / 损毁
            :quant (s4ah / 程度 :mod (s4ai / 不同)))
        :aspect state)
    :op4 (s4aj / have-degree-91
        :ARG1 (s4ak / 灾情
            :place (s4al / 东部
                :part-of (s4am / country
                    :name (s4n1 / name :op1 "台湾"))))
        :ARG2 (s4an / 严重)
        :ARG3 (s4ao / 最为)
        :mod (s4ap / 其中)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 停驶-01
        :ARG0 (s5c / and
            :op1 (s5d / railway-line
                :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5e / 高铁)
            :op3 (s5f / 系统 :mod (s5g / 捷运) :mod (s5h / 各)))
        :cause (s5i / 适逢-01
            :ARG0 (s5j / 发生-01
                :ARG0 (s5k / 地震)
                :aspect performance)
            :ARG1 (s5l / 时段 :mod (s5m / 通勤) :mod (s5o / 高峰))
            :aspect state)
        :mod (s5p / 一度)
        :mod (s5q / 全面)
        :aspect performance)
    :op2 (s5r / 启动-01
        :ARG0 (s5s / 业者 :quant (s5t / 多) :unit (s5u / 家) :mod (s5v / 客运))
        :ARG1 (s5w / 接驳 :mod (s5x / 临时))
        :purpose (s5y / 疏运-01
            :ARG0 s5s
            :ARG1 (s5z / 人潮 :mod (s5aa / 通勤))
            :aspect performance)
        :temporal (s5ab / 后续)
        :aspect performance)
    :mod (s5ac / 另外))

# ::snt 6
# sentence level graph:
(s6a / 封闭-01
    :ARG1 (s6b / and
        :op1 (s6c / road
            :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6d / road
            :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6e / road
            :name (s6n3 / name :op1 "苏花改")))
    :cause (s6f / 影响-01
        :ARG0 (s6g / 地震)
        :ARG1 s6b
        :aspect performance)
    :mod (s6h / 均)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 发生-01
        :ARG0 (s7c / 地震
            :quant 7
            :unit (s7d / 次)
            :ARG1-of (s7e / 达到-01
                :ARG0 (s7f / 规模)
                :ARG1 (s7g / at-least :op1 7.0)
                :aspect state))
        :place (s7h / country
            :name (s7n1 / name :op1 "台湾"))
        :temporal (s7i / 间
            :op1 (s7j / temporal-quantity :quant 50 :unit (s7k / 年) :mod (s7l / 过去)))
        :mod (s7m / 共)
        :aspect performance)
    :op2 (s7o / identity-91
        :ARG1 (s7p / 地震
            :quant 1
            :unit (s7q / 次)
            :mod (s7r / 最近)
            :ARG1-of (s7s / 达到-01
                :ARG0 (s7t / 震级)
                :ARG1 (s7u / at-least :op1 7.0)
                :aspect state))
        :ARG2 (s7v / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7w / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议-01
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 贴出-01
        :ARG0 (s9p / person
            :name (s9n1 / name :op1 "傅崐萁")
            :ARG1-of (s9q / have-org-role-91
                :ARG3 (s9r / 委员 :mod (s9s / 立法) :place (s9t / county :name (s9n2 / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9u / 状况 :mod (s9v / 灾情) :possessor s9p :mod (s9w / 自家))
        :place (s9x / Facebook)
        :temporal (s9y / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9c / 散落-01
        :ARG0 (s9d / 物品 :place (s9e / 屋))
        :ARG1 (s9f / 地 :quant 1)
        :aspect performance)
    :op3 (s9g / 外宿-01
        :ARG0 (s9h / and
            :op1 s9p
            :op2 (s9i / person
                :name (s9n3 / name :op1 "徐榛蔚")
                :ARG1-of (s9j / have-rel-role-92
                    :ARG2 s9p
                    :ARG3 (s9k / 妻子))
                :ARG1-of (s9l / have-org-role-91
                    :ARG2 (s9m / county :name (s9n4 / name :op1 "花莲" :op2 "县"))
                    :ARG3 (s9o / 县长))))
        :mod (s9z / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / consecutive
    :op1 (s10b / 批评-02
        :ARG0 (s10c / 网友 :mod (s10d / 大批))
        :ARG1 (s10e / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s10f / and
            :op1 (s10g / 收-01
                :ARG0 s10e
                :ARG1 (s10h / 礼)
                :extent (s10i / 软 :part-of (s10j / 手))
                :aspect performance)
            :op2 (s10k / identity-91
                :ARG1 (s10l / thing :refer-person 3rd :refer-number plural)
                :ARG2 (s10m / 民脂民膏)
                :mod (s10n / 都)
                :aspect state)
            :op3 (s10o / 等))
        :temporal (s10p / 后
            :op1 (s10q / 发布-01
                :ARG1 (s10r / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10s / 移除-01
        :ARG0 (s10t / person :name (s10n1 / name :op1 "傅崐萁"))
        :ARG1 s10r
        :temporal (s10u / 随后)
        :aspect performance)
    :op3 (s10v / 表示-01
        :ARG0 s10t
        :ARG1 (s10w / and
            :op1 (s10x / 惜福-01
                :ARG0 (s10y / individual-person :refer-person 1st :refer-number plural)
                :temporal (s10z / 自古以来)
                :topic (s10aa / 灾 :mod (s10ab / 大) :mod (s10ac / 难 :mod (s10ad / 大)))
                :purpose (s10ae / 息灾-01
                    :mod (s10af / 才)
                    :aspect performance)
                :aspect state)
            :op2 (s10ag / 祸延-01
                :ARG0 (s10ah / 口业 :mod (s10ai / 任何))
                :ARG1 (s10aj / 子孙)
                :condition (s10ak / 造-01
                    :ARG1 s10ah
                    :aspect performance)
                :mod (s10al / 都)
                :aspect performance))
        :temporal (s10am / 接受-01
            :ARG0 s10t
            :ARG1 (s10an / 访问-01
                :ARG0 (s10ao / 媒体)
                :aspect performance)
            :aspect performance)
        :temporal (s10ap / date-entity :day 6)
        :mod (s10aq / 并)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11b / 议员
        :quant 28
        :unit (s11c / 位)
        :example (s11d / person
            :name (s11n1 / name :op1 "张维倩")
            :ARG1-of (s11e / have-org-role-91
                :ARG2 (s11f / 党团
                    :part (s11g / political-party :name (s11n2 / name :op1 "民主" :op2 "进步" :op3 "党"))
                    :place (s11h / organization :name (s11n3 / name :op1 "新北市" :op2 "议会")))
                :ARG3 (s11i / 总召)))
        :mod (s11j / 等))
    :ARG1 (s11k / 捐出-01
        :ARG0 s11b
        :ARG1 (s11l / 薪资
            :quant (s11m / monetary-quantity :quant 2000 :unit (s11o / 元))
            :mod (s11p / 每人))
        :extent (s11q / monetary-quantity :quant 5.6 :unit (s11r / 万元))
        :mod (s11s / 共)
        :aspect performance)
    :temporal (s11t / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 称-02
        :ARG0 (s12c / person
            :name (s12n1 / name :op1 "王如意")
            :ARG1-of (s12d / have-org-role-91
                :ARG2 (s12e / 办公室 :mod (s12f / 国会) :possessor (s12g / person
                    :name (s12n2 / name :op1 "张启楷")
                    :ARG1-of (s12h / have-org-role-91
                        :ARG2 (s12i / political-party :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                        :ARG3 (s12j / 委员 :mod (s12k / 立法)))))
                :ARG3 (s12l / 主任)))
        :ARG1 (s12m / have-mod-91
            :ARG1 (s12n / 金额
                :mod (s12o / monetary-quantity :quant 5.6 :unit (s12p / 万元)))
            :ARG2 (s12q / 离谱 :degree intensifier)
            :aspect state)
        :manner (s12r / 进行-01
            :ARG0 s12c
            :ARG1 (s12s / 对比
                :ARG1 (s12t / and
                    :op1 (s12u / 捐-01
                        :ARG0 (s12v / 职员 :mod (s12w / 全体) :part-of (s12x / 议会 :place (s12y / county :name (s12n4 / name :op1 "金门县"))))
                        :ARG1 (s12z / 所得 :mod (s12aa / 薪资) :quant (s12ab / temporal-quantity :quant 1 :unit (s12ac / 日)))
                        :aspect performance)
                    :op2 (s12ad / 等)))
            :aspect performance)
        :aspect performance)
    :op2 (s12ae / 质疑-01
        :ARG0 (s12af / 公众)
        :ARG1 (s12ag / identity-91
            :ARG1 (s12ah / 发言 :possessor s12c)
            :ARG2 (s12ai / 勒索 :mod (s12aj / 道德))
            :aspect state)
        :mod (s12ak / 广)
        :temporal (s12al / 其后)
        :aspect state)
    :op3 (s12am / 引用-01
        :ARG0 (s12an / 网民)
        :ARG1 (s12ao / 言论
            :ARG0 (s12ap / person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12aq / have-org-role-91
                    :ARG2 (s12ar / political-party :name (s12n6 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (s12as / 主席)))
            :temporal (s12at / 任内
                :op1 (s12au / 市长
                    :ARG3-of (s12av / have-org-role-91
                        :ARG2 (s12aw / city :name (s12n7 / name :op1 "台北市")))))
            :temporal (s12ax / 过往)
            :ARG1-of (s12ay / and
                :op1 (s12az / 讨厌-01
                    :ARG0 s12ap
                    :ARG1 (s12ba / 捐-01
                        :ARG1 (s12bb / 薪水 :quant (s12bc / temporal-quantity :quant 1 :unit (s12bd / 月)))
                        :condition (s12be / 遇到-01
                            :ARG1 (s12bf / 灾难 :example (s12bg / 地震)))
                        :aspect performance)
                    :mod (s12bh / 最)
                    :aspect state)
                :op2 (s12bi / and
                    :op1 (s12bj / 贪污-01
                        :ARG0 (s12bk / individual-person :refer-person 1st :refer-number singular)
                        :polarity -
                        :mod (s12bl / 又)
                        :aspect state)
                    :op2 (s12bm / have-91
                        :ARG1 s12bk
                        :ARG2 (s12bn / 钱 :quant (s12bo / 那么多))
                        :mode interrogative
                        :aspect state))))
        :purpose (s12bp / 批评-01
            :ARG0 s12an
            :ARG1 s12ao
            :aspect performance)
        :mod (s12bq / 更)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 称-02
    :ARG0 (s13b / person
        :name (s13n1 / name :op1 "张启楷")
        :mod (s13c / 本人))
    :ARG1 (s13d / and
        :op1 (s13e / identity-91
            :ARG1 (s13f / 捐-01
                :ARG0 (s13g / 人 :mod (s13h / 每个))
                :ARG1 (s13i / umr-unknown)
                :aspect performance)
            :ARG2 (s13j / 心意 :quant 1 :unit (s13k / 份))
            :temporal (s13l / 节骨眼 :mod (s13m / 救灾) :mod (s13o / 这))
            :mod (s13p / 都)
            :aspect state)
        :op2 (s13q / exist-91
            :ARG2 (s13r / 问题 :mod (s13s / 多少))
            :polarity -
            :aspect state)
        :op3 (s13t / 一心-01
            :ARG0 (s13u / 人
                :mod (s13v / 台湾)
                :mod (s13w / 大家)
                :refer-person 1st
                :refer-number plural)
            :condition (s13x / 不管
                :op1 (s13y / and :op1 (s13z / 物质) :op2 (s13aa / 精神)))
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s1d :overlap s1a)
               (document-creation-time :before s2a)
               (s2a :overlap s2d)
               (document-creation-time :before s3a)
               (s1a :overlap s3a)
               (document-creation-time :before s4b)
               (s4q :overlap s4b)
               (document-creation-time :before s5b)
               (s5b :overlap s5r)
               (s5b :overlap s5i)
               (document-creation-time :before s6a)
               (document-creation-time :before s7b)
               (document-creation-time :before s7o)
               (s7w :overlap s7o)
               (document-creation-time :before s9b)
               (s9y :overlap s9b)
               (s9b :overlap s9c)
               (s9c :overlap s9g)
               (document-creation-time :before s10b)
               (s10b :before s10s)
               (s10s :before s10v)
               (s10ap :overlap s10v)
               (s10m :overlap s10v)
               (document-creation-time :before s11a)
               (s11t :overlap s11a)
               (s11a :overlap s11k)
               (document-creation-time :before s12b)
               (s12b :overlap s12r)
               (s12b :before s12ae)
               (s12ae :before s12am)
               (document-creation-time :before s13a))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s2a)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2t)
            (author :full-affirmative s2x)
            (author :full-affirmative s3a)
            (author :full-affirmative s4b)
            (author :full-affirmative s4h)
            (author :full-affirmative s4j)
            (author :full-affirmative s4l)
            (author :full-affirmative s4n)
            (author :full-affirmative s4t)
            (author :full-affirmative s4x)
            (author :full-affirmative s4y)
            (author :full-affirmative s4aj)
            (author :full-affirmative s5b)
            (author :full-affirmative s5i)
            (author :full-affirmative s5j)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s6a)
            (author :full-affirmative s6f)
            (author :full-affirmative s7b)
            (author :full-affirmative s7e)
            (author :full-affirmative s7o)
            (author :full-affirmative s7s)
            (author :full-affirmative s8a)
            (author :full-affirmative s9b)
            (author :full-affirmative s9c)
            (author :full-affirmative s9g)
            (author :full-affirmative s10b)
            (author :full-affirmative s10g)
            (author :full-affirmative s10k)
            (author :full-affirmative s10q)
            (author :full-affirmative s10s)
            (author :full-affirmative s10v)
            (author :full-affirmative s10x)
            (author :full-affirmative s10ae)
            (author :full-affirmative s10ag)
            (author :full-affirmative s10ak)
            (author :full-affirmative s10am)
            (author :full-affirmative s10an)
            (author :full-affirmative s11a)
            (author :full-affirmative s11k)
            (author :full-affirmative s12b)
            (author :full-affirmative s12m)
            (author :full-affirmative s12r)
            (author :full-affirmative s12u)
            (author :full-affirmative s12ae)
            (author :full-affirmative s12ag)
            (author :full-affirmative s12am)
            (author :full-affirmative s12az)
            (author :full-affirmative s12ba)
            (author :full-affirmative s12be)
            (author :full-negative s12bj)
            (author :full-affirmative s12bm)
            (author :full-affirmative s12bp)
            (author :full-affirmative s13a)
            (author :full-affirmative s13e)
            (author :full-affirmative s13f)
            (author :full-negative s13q)
            (author :full-affirmative s13t))
    :coref ((s1e :same-entity s2q)
            (s2q :same-entity s3e)
            (s3e :same-entity s4e)
            (s4e :same-entity s5k)
            (s5k :same-entity s6g)
            (s1a :same-event s5j)
            (s9p :same-entity s10t)
            (s10r :same-entity s10r)
            (s10t :same-entity s10e)
            (s11q :same-entity s12o)
            (s12g :same-entity s13b)
            (s12c :same-entity s12ah)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发生-01
    :ARG1 (s1x2 / 地震-01
        :mod (s1x3 / 逆冲))
    :place (s1x4 / 近海
        :part-of (s1c2 / county
            :name (s1n2 / name
                :op1 "台湾"
                :op2 "花莲"
                :op3 "县")))
    :aspect performance
    :time (s1d2 / date-entity
        :year 2024
        :month 4
        :day 3
        :time "7h58m09s")
    :mod (s1x6 / 上午))

# ::snt 2
# sentence level graph:
(s2a3 / and
    :op1 (s2x17 / 显示-01
        :ARG0 (s2x2 / 资料
            :mod (s2x3 / 观测
                :possessor (s2g / government-organization
                    :name (s2n / name
                        :op1 "中央"
                        :op2 "气象署"))))
        :ARG1 (s2a / and
            :op1 (s2h / have-place-91
                :ARG1 (s2x16 / 震中)
                :ARG2 (s2a2 / and
                    :op1 (s2l2 / location
                        :direction (s2x14 / 北)
                        :unit (s2x15 / 度)
                        :quant 23.77)
                    :op2 (s2l / location
                        :direction (s2x12 / 东)
                        :unit (s2x13 / 度)
                        :quant 121.66)))
            :op2 (s2x7 / 达到-01
                :ARG0 (s2x9 / 震级
                    :mod (s2x10 / 里氏)
                    :mod (s2x11 / 地震))
                :ARG1 (s2s / seismic-quantity
                    :unit (s2x8 / 级)
                    :quant 7.2)
                :aspect state)
            :op3 (s2i2 / identity-91
                :ARG1 (s2x5 / 深度
                    :possessor (s2x6 / 震源))
                :ARG2 (s2d / distance-quantity
                    :unit (s2x4 / 千米)
                    :quant 15.5)))
        :aspect state)
    :op2 (s2x / 观测
        :ARG1 (s2a4 / and
            :op1 (s2i3 / identity-91
                :ARG1 (s2e / earthquake
                    :name (s2n2 / name
                        :op1 "地震")
                    :possessor (s2x18 / 烈度
                        :mod (s2x20 / 最大)))
                :ARG2 (s2s2 / seismic-quantity
                    :quant 6
                    :unit (s2x19 / 强)))
            :op2 (s2i4 / identity-91
                :ARG2 (s2s3 / seismic-quantity
                    :quant 8)
                :unit (s2x23 / 度)
                :place (s2x21 / 表
                    :mod (s2x22 / 烈度
                        :possessor (s2e2 / earthquake
                            :name (s2n3 / name
                                :op1 "麦加利"
                                :op2 "地震"))))))
        :aspect performance)
    :place (s2c3 / county
        :name (s2n4 / name
            :op1 "花莲"
            :op2 "县"
            :op3 "秀林"
            :op4 "乡"
            :op5 "和平"
            :op6 "村")))

# ::snt 3
# sentence level graph:
(s3x / 发布-01
    :ARG0 (s3r / region
        :name (s3n / name
            :op1 "全"
            :op2 "台"))
    :ARG1 (s3x5 / 警报
        :quant 2
        :unit (s3x6 / 则)
        :mod (s3x7 / 国家级))
    :aspect performance
    :temporal (s3x8 / 期间
        :op1 (s3x9 / 地震))
    :time (s3a / and
        :op1 (s3d2 / date-entity
            :time (s3h2 / h7m58s18))
        :op2 (s3d / date-entity
            :time (s3h / h7m58s24))))

# ::snt 4
# sentence level graph:
(s4x / 造成-01
    :ARG0 (s4x2 / 地震
        :place (s4r / region
            :name (s4n / name
                :op1 "全"
                :op2 "台")))
    :ARG1 (s4a / and
        :op1 (s4x3 / 罹难-01
            :ARG1 (s4x9 / 人
                :quant 17)
            :aspect performance)
        :op2 (s4x4 / 受伤-01
            :ARG1 (s4x10 / 人
                :quant 1155)
            :aspect performance)
        :op3 (s4x5 / 留置-01
            :ARG1 (s4x11 / 人
                :quant 37)
            :aspect performance)
        :op4 (s4x6 / 失联-01
            :ARG1 (s4x12 / 人
                :quant 2)
            :aspect performance))
    :ARG2 (s4a2 / and
        :op1 (s4x7 / 倒塌-01
            :ARG1 (s4x13 / 房屋)
            :aspect performance)
        :op2 (s4x8 / 半倒-01
            :ARG1 s4x13
            :aspect performance)
        :op3 (s4x14 / 损毁-01
            :ARG1 (s4a3 / and
                :op1 (s4x15 / 道路)
                :op2 (s4x16 / 桥梁)
                :op3 (s4x17 / 流水线
                    :mod (s4x27 / 维生))
                :op4 (s4x18 / 学校))
            :ARG3-of (s4h / have-degree-92
                :ARG1 (s4x20 / 灾情)
                :ARG2 (s4x21 / 严重
                    :mod (s4x24 / 最为))
                :aspect state
                :place (s4r2 / region
                    :name (s4n2 / name
                        :op1 "台湾")
                    :mod (s4x19 / 东部)))
            :aspect performance
            :mod (s4x25 / 程度
                :mod (s4x26 / 不同))))
    :temporal (s4x22 / 截至
        :op1 (s4d2 / date-entity
            :year 2024
            :month 4
            :day 13
            :time (s4x23 / 11h45s)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a3 / and
    :op1 (s5x7 / 停驶-01
        :ARG1 (s5a2 / and
            :op1 (s5r / railway-line
                :name (s5n / name
                    :op1 "台铁"
                    :op2 "北回线"))
            :op2 (s5x12 / 高铁)
            :op3 (s5x10 / 系统
                :mod (s5x11 / 捷运)
                :mod (s5x22 / 各)))
        :aspect performance
        :mod (s5x8 / 全面)
        :mod (s5x9 / 一度))
    :op2 (s5x14 / 启动-01
        :ARG0 (s5x15 / 业者
            :mod (s5x16 / 客运)
            :quant (s5x17 / 多家))
        :ARG1 (s5a4 / and
            :op1 (s5x24 / 接驳-01
                :ARG1 (s5x19 / 人潮
                    :mod (s5x20 / 通勤))
                :aspect performance)
            :op2 (s5x25 / 疏运
                :ARG1 s5x19
                :aspect performance))
        :mod (s5x21 / 临时)
        :aspect performance
        :mod (s5x23 / 后续))
    :cause (s5x40 / 适逢-01
        :ARG1 (s5x36 / 时段
            :mod (s5x37 / 高峰
                :mod (s5x38 / 通勤)))
        :temporal (s5x41 / 时
            :op1 (s5x34 / 发生-01
                :ARG0 (s5x35 / 地震)
                :aspect activity))
        :aspect activity))

# ::snt 6
# sentence level graph:
(s6x / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r / road
            :name (s6n / name
                :op1 "中横公路"))
        :op2 (s6r2 / road
            :name (s6n2 / name
                :op1 "苏花公路"))
        :op3 (s6r3 / road
            :name (s6n3 / name
                :op1 "苏花改")))
    :cause (s6x5 / 影响-01
        :ARG0 (s6x6 / 地震)
        :aspect performance)
    :aspect performance
    :mod (s6x2 / 均))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 发生-01
        :ARG1 (s7x2 / 地震
            :mod (s7s2 / seismic-quantity
                :quant 7.0
                :scale (s7x10 / 以上)))
        :aspect performance
        :mod (s7f / frequency-quantity
            :unit (s7x3 / 次)
            :quant 7)
        :place (s7r / region
            :name (s7n2 / name
                :op1 "台湾"))
        :temporal (s7x5 / 过去50年间))
    :op2 (s7i2 / identity-91
        :ARG1 (s7x4 / 地震
            :mod (s7x7 / 最近)
            :unit (s7x8 / 次)
            :quant (s7x9 / 1)
            :mod (s7s / seismic-quantity
                :quant 7.0
                :scale (s7x12 / 以上)))
        :ARG2 (s7e / earthquake
            :name (s7n / name
                :op1 "恒春"
                :op2 "地震")
            :temporal (s7d / date-entity
                :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 贴出-01
        :ARG0 (s9i / individual-person
            :name (s9n / name
                :op1 "傅崐萁")
            :ARG1-of (s9h / have-org-role-91
                :ARG2 (s9x5 / 委员
                    :ARG0 (s9p / political-party
                        :name (s9n2 / name
                            :op1 "国民党")
                        :part-of (s9x3 / 中国))
                    :place (s9c / county
                        :name (s9n3 / name
                            :op1 "花莲"))
                    :mod (s9x4 / 立法))
                :aspect state))
        :ARG1 (s9s / 状况
            :mod (s9d / 灾情))
        :place (s9l / platform
            :name (s9n4 / name
                :op1 "Facebook"))
        :time (s9d2 / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9x2 / 外宿-01
        :ARG0 s9i
        :ARG1 (s9i2 / individual-person
            :name (s9n5 / name
                :op1 "徐榛蔚")
            :ARG1-of (s9h2 / have-org-role-91
                :ARG2 (s9r2 / 县长
                    :part-of s9c))
            :ARG1-of (s9h3 / have-rel-role-91
                :ARG2 s9i
                :ARG4 (s9x10 / 妻子)))
        :reason (s9e / 散落-01
            :ARG1 (s9t / thing
                :place (s9x7 / 中
                    :op1 (s9x8 / 屋)))
            :place (s9x6 / 一地)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10x / 批评-01
        :ARG0 (s10x2 / 网友)
        :ARG1 (s10a2 / and
            :op1 (s10x9 / 收礼-01
                :ARG0 (s10i2 / individual-person
                    :name (s10n2 / name
                        :op1 "其")
                    :refer-person 3rd
                    :refer-number plural)
                :mod (s10x28 / 收到
                    :mod (s10x17 / 手软))
                :aspect performance)
            :op2 (s10i3 / identity-91
                :ARG2 (s10x27 / 民脂民膏)
                :mod (s10x26 / 都)))
        :aspect performance
        :temporal (s10x6 / 后
            :op1 (s10x7 / 发布-01
                :ARG1 (s10x8 / 视频)
                :aspect performance)))
    :op2 (s10x4 / 移除-01
        :ARG0 (s10i / individual-person
            :name (s10n / name
                :op1 "傅崐萁"))
        :ARG1 (s10x3 / 视频)
        :aspect performance)
    :op3 (s10x5 / 表示-01
        :ARG0 s10i
        :ARG1 (s10a / and
            :op1 (s10x14 / 大灾-大难
                :temporal (s10x15 / 以来
                    :op1 (s10x16 / 自古)))
            :op2 (s10h / have-condition-91
                :ARG1 (s10x18 / 惜福
                    :ARG0 (s10p / person
                        :name (s10n3 / name
                            :op1 "我们")
                        :refer-number plural
                        :refer-person 1st)
                    :aspect imperfective
                    :mode imperative)
                :ARG2 (s10x19 / 息灾
                    :ARG1 s10p)
                :aspect habitual)
            :op3 (s10h2 / have-cause-91
                :ARG1 (s10x20 / 造-01
                    :ARG1 (s10x21 / 口业
                        :mod (s10x24 / 任何))
                    :aspect process)
                :ARG2 (s10x22 / 祸延
                    :ARG1 (s10x23 / 子孙)
                    :mod (s10x25 / 都)
                    :aspect process)
                :aspect habitual))
        :aspect performance
        :time (s10d / date-entity
            :day 6)
        :temporal (s10x10 / 时
            :op1 (s10x11 / 接受-01
                :ARG0 s10i
                :ARG1 (s10x12 / 访问-01
                    :ARG0 (s10x13 / 媒体)
                    :aspect activity)
                :aspect activity))))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11x2 / 议员
        :quant 28
        :example (s11p3 / person
            :name (s11n5 / name
                :op1 "张维倩")
            :ARG0-of (s11i2 / identity-91
                :ARG1 (s11x8 / 总召
                    :part-of (s11x9 / 党团))))
        :possessor (s11p4 / political-party
            :name (s11n / name
                :op1 "民主"
                :op2 "进步"
                :op3 "党")
            :part-of (s11p2 / political-organization
                :name (s11n4 / name
                    :op1 "议会")
                :possessor (s11c / city
                    :name (s11n3 / name
                        :op1 "新北市")))))
    :ARG1 (s11x3 / 捐出-01
        :ARG1 (s11x5 / 薪资
            :quant 2000
            :unit (s11u / 元))
        :manner (s11x4 / 每人)
        :aspect process
        :ARG1-of (s11i3 / identity-91
            :ARG2 (s11m / monetary-quantity
                :quant 5.6
                :unit (s11x6 / 万元))))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 称-02
        :ARG0 (s12a2 / and
            :op1 (s12i2 / individual-person
                :name (s12n6 / name
                    :op1 "张启楷")
                :ARG1-of (s12h4 / have-org-role-91
                    :ARG2 (s12p6 / political-organization
                        :name (s12n9 / name
                            :op1 "台湾"
                            :op2 "民众"
                            :op3 "党"
                            :op4 "立法"
                            :op5 "委员"))))
            :op2 (s12i3 / individual-person
                :name (s12n7 / name
                    :op1 "王如意")
                :ARG1-of (s12h7 / have-org-role-91
                    :ARG2 (s12p5 / political-organization
                        :name (s12n8 / name
                            :op1 "国会"
                            :op2 "办公室"
                            :op3 "主任"))))
            :manner (s12x25 / 捐-01
                :ARG0 (s12p3 / person
                    :name (s12n4 / name
                        :op1 "职员")
                    :possessor (s12g / government-organization
                        :name (s12n5 / name
                            :op1 "金门县"
                            :op2 "议会")))
                :ARG1 (s12x26 / 薪资
                    :quant (s12x27 / 1)
                    :unit (s12x28 / 日))
                :purpose (s12x29 / 进行-01
                    :ARG1 (s12x30 / 对比)
                    :aspect process)
                :aspect performance))
        :ARG1 (s12x4 / 离谱-01
            :ARG0 (s12x5 / 金额
                :quant 5.6
                :unit (s12x6 / 万元))
            :degree intensifier)
        :aspect performance)
    :op2 (s12x7 / 质疑-01
        :ARG0 (s12x8 / 公众)
        :ARG1 (s12i4 / identity-91
            :ARG1 (s12x9 / 发言-01
                :possessor s12a2
                :aspect performance)
            :ARG2 (s12x10 / 勒索
                :mod (s12x31 / 道德)))
        :aspect performance
        :temporal (s12x32 / 后
            :op1 s12x9))
    :op3 (s12x2 / 批评-01
        :ARG0 (s12p / person
            :name (s12n / name
                :op1 "网民")
            :ARG1-of (s12x11 / 引用-01
                :ARG1 (s12x3 / 言论
                    :possessor (s12p2 / person
                        :name (s12n2 / name
                            :op1 "柯文哲")
                        :ARG1-of (s12h / have-org-role-91
                            :ARG2 (s12x12 / 党-主席))
                        :ARG0-of (s12x14 / 任内
                            :ARG1 (s12x15 / 市长
                                :possessor (s12c / city
                                    :name (s12n10 / name
                                        :op1 "台北")))
                            :aspect performance
                            :temporal (s12x33 / 过往)))
                    :purpose (s12x13 / 批评-02
                        :ARG0 (s12s / s12p2)
                        :ARG2 (s12a3 / and
                            :op1 (s12x16 / 讨厌-01
                                :ARG1 (s12x17 / 捐-01
                                    :ARG1 (s12x18 / 薪水
                                        :quant (s12x19 / 一)
                                        :unit (s12x20 / 月))
                                    :temporal (s12x21 / 遇到-01
                                        :ARG1 (s12x22 / 地震)
                                        :aspect activity)
                                    :aspect activity)
                                :aspect state)
                            :op2 (s12x23 / 贪污-01
                                :ARG0 (s12i5 / individual-person
                                    :name (s12n3 / name
                                        :op1 "我"))
                                :polarity -
                                :cause-of (s12h3 / have-91
                                    :ARG0 s12i5
                                    :ARG1 (s12x24 / 钱)
                                    :polarity -
                                    :aspect state)
                                :aspect process))))
                :aspect performance))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 称-02
    :ARG0 (s13p / person
        :name (s13n / name
            :op1 "张启楷")
        :mod (s13m / 本人))
    :ARG1 (s13a / and
        :op1 (s13x3 / 是-01
            :ARG1 (s13x2 / 捐-01
                :ARG0 (s13p2 / person
                    :mod "每个"
                    :unit (s13x6 / 个))
                :ARG1 (s13x7 / 多少)
                :temporal (s13x12 / 节骨眼
                    :op1 (s13x13 / 救灾)))
            :ARG2 (s13x4 / 心意
                :quant 1
                :unit (s13x5 / 份))
            :aspect state)
        :op2 (s13h / have-91
            :ARG1 (s13x8 / 问题
                :mod (s13x9 / 多少))
            :aspect state)
        :op3 (s13x10 / 一心-00
            :ARG0 (s13p3 / person
                :mod (s13x11 / 台湾)
                :refer-number plural
                :refer-person incl)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1d2 :overlap s1x)
        (s2x17 :before s2x7)
        (document-creation-time :before s2x17)
        (s2x17 :overlap s2x3)
        (s2x17 :contained s2x)
        (s3x8 :contained s3x)
        (s3x :overlap s3a)
        (s4x22 :before s4x)
        (s4x7 :overlap s4x8)
        (s4x :overlap s4a2)
        (document-creation-time :before s4x)
        (s4x3 :overlap s4x4)
        (s4x4 :overlap s4x5)
        (s4x5 :overlap s4x6)
        (s4x6 :overlap s4x7)
        (s4x7 :overlap s4x14)
        (s5x40 :contained s5x7)
        (s5x7 :after s5x14)
        (document-creation-time :before s5x7)
        (s5x14 :contained s5x24)
        (s5x14 :contained s5x25)
        (s6x5 :after s6x)
        (document-creation-time :before s6x)
        (s7x5 :contained s7x)
        (document-creation-time :before s7x)
        (s9e :after s9x)
        (s9e :after s9x2)
        (document-creation-time :before s9x)
        (s9x :after s9x2)
        (s10x :after s10x4)
        (s10x11 :after s10x5)
        (s10x7 :after s10x)
        (document-creation-time :before s10x)
        (s10x :before s10x9)
        (s10x4 :after s10x12)
        (s10x12 :overlap s10x5)
        (s10x5 :after s10x18)
        (s10x20 :after s10x22)
        (s10x18 :after s10x19)
        (s11x :after s11x3)
        (document-creation-time :after s11x)
        (document-creation-time :after s12x)
        (s12x :after s12x7)
        (s12x7 :contained s12x2)
        (s12x2 :contained s12x11)
        (s12x25 :after s12x29)
        (s12x30 :after s12x)
        (s12x30 :after s12x4)
        (s12x9 :after s12x7)
        (s12x11 :overlap s12x2)
        (s12x23 :after s12h3)
        (document-creation-time :after s13x)
        (s13h :overlap s13x10)
        (s13x :overlap s13x10))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x17)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x17)
        (author :full-affirmative s2x)
        (root :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x)
        (root :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x25)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x34)
        (author :full-affirmative s5x40)
        (author :full-affirmative s5x14)
        (root :modal author)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7a)
        (root :modal author)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9h)
        (author :full-affirmative s9e)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x2)
        (root :modal author)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x20)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10h2)
        (author :full-affirmative s10x5)
        (author :neutral-affirmative s10x12)
        (author :full-affirmative s10x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x29)
        (author :full-affirmative s12x25)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x7)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12x21)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12h3)
        (author :full-affirmative s12x23)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x3)
        (author :full-negative s13h)
        (author :full-affirmative s13h)
        (author :full-affirmative s13x10)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x)))

### Differences between run 1 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震-01; 地震-01 :aspect performance; 近海 :place county; name :op1 "花莲"; name :op2 "县"; county :place country; country; country :name name; name; 发生-01 :temporal date-entity
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location; location :direction 东; 东 ... (38 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; government-organization :part 分级; 观测-01 :aspect performance; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; have-place-91 :aspect state ... (35 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :time "7h58m18s"; date-entity :time "24s"; identity-91 :mod 分别; 分别; identity-91 :aspect state; 发布-01 :place 全台; 全台; 发布-01 :mod 共; 共
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; 失联-01 :ARG1 人; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01 :ARG1 房屋 ... (20 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该次; 该次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; 失联-01 :ARG0 人; 造成-01 :place 全台; 全台; date-entity :time "11h45m"; and :op2 or; or; or :op1 倒塌-01; 倒塌-01 :ARG0 房屋; 房屋 :quant 多 ... (30 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: 停驶-01 :ARG1 and; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance; 启动-01 :mod 临时 ... (11 more)
  you have, the gold does not: 停驶-01 :ARG0 and; 停驶-01 :cause 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :aspect performance; 时段 :mod 通勤高峰; 通勤高峰; 适逢-01 :aspect state; 业者 :quant 多; 多; 业者 :unit 家; 家; 启动-01 :ARG1 接驳; 接驳; 接驳 :mod 临时 ... (8 more)
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间 ... (7 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 地震 :mod 规模; 规模; 规模 :quant at-least; at-least; at-least :op1 7.0; 发生-01 :place country; country; country :name name; 发生-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 50; temporal-quantity :unit 年 ... (11 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state; 贴出-01 :place platform ... (23 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG3 立法委员; 立法委员; 立法委员 :place county; name :op2 "县"; 状况 :possessor 自家; 自家; 散落-01 :ARG0 状况 ... (26 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person :name name; name :op1 "其"; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 收礼-01 :aspect performance; 批评-01 :aspect performance ... (48 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :quant 大批; 大批; 批评-02 :ARG1 individual-person; individual-person :refer-number singular; 批评-02 :ARG2 and; and :op1 收-01; 收-01; 收-01 :ARG0 individual-person; 收-01 :ARG1 礼; 礼; 收-01 :extent 手软 ... (43 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: identity-91 :ARG0 person; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; name; 宣布-01 :ARG1 捐出-01; 捐出-01 :manner 每人; 每人; 捐出-01 :aspect process ... (2 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :mod 议会; 议会; 议会 :place city; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 党团; political-party :part 党团; have-org-role-91 :ARG3 总召; 议员 :mod 等; 等; 宣布-01 :ARG1 and; and ... (16 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization ... (74 more)
  you have, the gold does not: 称-02 :ARG0 person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; person :part 办公室; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-party; political-party; political-party :name name; have-org-role-91 :ARG3 立法委员; 立法委员; have-org-role-91 :ARG3 主任; 主任 ... (82 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91; have-91 ... (11 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :aspect performance; identity-91 :ARG2 心意; identity-91 :place 节骨眼; 节骨眼 :mod 救灾; 节骨眼 :mod 这; 这; identity-91 :mod 都 ... (23 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative have-degree-92(s4)); (author :full-affirmative 损毁-01(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 接驳-01(s5)); (author :full-affirmative 疏运(s5)); (author :full-affirmative 发生-01(s5)) ... (54 more)
  you have, the gold does not: (发生-01(s1) :overlap 地震-01(s1)); (显示-01(s2) :overlap have-place-91(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative have-place-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 观测-01(s2)); (地震-01(s1) :same-event 地震(s2)); (government-organization(s2) :same-entity government-organization(s2)); (document-creation-time :before 发布-01(s3)); (发布-01(s3) :overlap 地震(s3)); (地震-01(s1) :same-entity 地震(s3)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap 受到-01(s4)); (造成-01(s4) :overlap have-degree-91(s4)); (author :full-affirmative 受到-01(s4)); (author :full-affirmative have-degree-91(s4)); (地震(s3) :same-entity 地震(s4)); (停驶-01(s5) :overlap 适逢-01(s5)); (停驶-01(s5) :overlap 发生-01(s5)); (停驶-01(s5) :before 启动-01(s5)) ... (48 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 近海 :place county; name :op1 "花莲"; name :op2 "县"; county :place country; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location; location :direction 东; 东; location :unit 度; location :quant 121.66 ... (36 more)
  you have, the gold does not: 资料 :source government-organization; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; have-place-91 :aspect state; 地震 :part 震级; 地震 :place 震中; 深度 :mod 震源; identity-91 :aspect state ... (39 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :place 全台; 全台; 发布-01 :mod 共; 共; 发布-01 :mod 分别; 分别; 发布-01 :temporal and; date-entity :dayperiod 上午; 上午; date-entity :time "7h58m18s"; date-entity :time "24s"
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; 失联-01 :ARG1 人; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01 :ARG1 房屋; and :op3 损毁-01 ... (17 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该次; 该次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; 失联-01 :ARG0 人; 造成-01 :place 全台; 全台; date-entity :time "11h45m"; and :op2 or; or; or :op1 倒塌-01; 倒塌-01 :ARG0 房屋; 房屋 :quant 多 ... (26 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: 停驶-01 :ARG1 and; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance; 启动-01 :mod 临时 ... (8 more)
  you have, the gold does not: 停驶-01 :ARG0 and; 停驶-01 :cause 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :aspect performance; 时段 :mod 通勤; 适逢-01 :aspect state; 业者 :quant 多; 多; 业者 :unit 家; 家; 启动-01 :ARG1 接驳; 接驳; 接驳 :mod 临时; 启动-01 :purpose 疏运-01 ... (7 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间 ... (7 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 at-least; at-least; at-least :op1 7.0; 达到-01 :aspect state; 发生-01 :place country; country; country :name name; 发生-01 :temporal 间 ... (19 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-01; 争议-01 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name :op1 "国民党"; 中国 :part political-party; 中国; have-org-role-91 :aspect state; 贴出-01 :place platform; platform ... (24 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG3 委员; name :op2 "县"; 状况 :possessor person; 状况 :mod 自家; 自家; 贴出-01 :place Facebook; Facebook; 贴出-01 :temporal date-entity; and :op2 散落-01; 散落-01 :ARG0 物品 ... (25 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person :name name; name :op1 "其"; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance ... (46 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :mod 大批; 大批; 批评-02 :ARG1 individual-person; individual-person :refer-number singular; 批评-02 :ARG2 and; and :op1 收-01; 收-01; 收-01 :ARG0 individual-person; 收-01 :ARG1 礼; 礼; 收-01 :extent 软 ... (53 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name; name; 薪资 :quant 2000 ... (6 more)
  you have, the gold does not: 议员 :unit 位; 位; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 党团; 党团 :part political-party; 党团 :place organization; organization; organization :name name; name :op2 "议会"; have-org-role-91 :ARG3 总召; 议员 :mod 等; 等; 捐出-01 :ARG0 议员 ... (13 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization ... (69 more)
  you have, the gold does not: 称-02 :ARG0 person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor person; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-party; political-party; political-party :name name; have-org-role-91 :ARG3 委员; 委员; 委员 :mod 立法; 立法 ... (97 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91 ... (13 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :ARG1 umr-unknown; umr-unknown; 捐-01 :aspect performance; identity-91 :ARG2 心意; identity-91 :temporal 节骨眼; 节骨眼 :mod 救灾; 节骨眼 :mod 这 ... (28 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative have-degree-92(s4)); (author :full-affirmative 损毁-01(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 接驳-01(s5)); (author :full-affirmative 疏运(s5)); (author :full-affirmative 启动-01(s5)) ... (51 more)
  you have, the gold does not: (显示-01(s2) :overlap 达到-01(s2)); (author :full-affirmative have-place-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-entity 地震(s2)); (document-creation-time :before 发布-01(s3)); (发生-01(s1) :overlap 发布-01(s3)); (地震(s2) :same-entity 地震(s3)); (截至(s4) :overlap 造成-01(s4)); (author :full-affirmative 受到-01(s4)); (author :full-affirmative have-degree-91(s4)); (地震(s3) :same-entity 地震(s4)); (停驶-01(s5) :overlap 启动-01(s5)); (停驶-01(s5) :overlap 适逢-01(s5)); (author :full-affirmative 疏运-01(s5)); (地震(s4) :same-entity 地震(s5)); (发生-01(s1) :same-event 发生-01(s5)); (地震(s5) :same-entity 地震(s6)); (document-creation-time :before identity-91(s7)); (date-entity(s7) :overlap identity-91(s7)); (author :full-affirmative 达到-01(s7)); (author :full-affirmative 达到-01(s7)); (author :full-affirmative 争议-01(s8)); (date-entity(s9) :overlap 贴出-01(s9)); (贴出-01(s9) :overlap 散落-01(s9)); (散落-01(s9) :overlap 外宿-01(s9)); (document-creation-time :before 批评-02(s10)); (批评-02(s10) :before 移除-01(s10)) ... (31 more)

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
