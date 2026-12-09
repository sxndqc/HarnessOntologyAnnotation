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
- A named person is `individual-person` with `:name` by default: biographies, programme descriptions (海蒂·克隆, 提姆·冈恩) and the earthquake news (傅崐萁, 张启楷) all used it. ONLY the 梵蒂冈 / 方济各 news used `person`. Never put `:refer-person`/`:refer-number` on a named person.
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
- 须 / 必须 in a "rules of the challenge" text is its own predicate: `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`, and the subject is re-used inside the event. Document level: `(SUBJECT :full-affirmative 须-01)` (the gold uses the subject variable as conceiver), plus `(须-01 :unspecified EVENT)` for EVERY event under 须, including purpose events.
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
- 由X起 → `:range (起 :op1 X)`, never `:temporal`. 在四个月内 → `:range (内 :op1 (temporal-quantity :quant 4 :unit (月)))`, not `:duration`.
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
- 设计 meaning a designer's work (优胜设计, 其设计, 心爱设计) → `(设计-01 :ARG0 designer :mod (优胜))`, not the noun 设计 with :possessor. But counted designs inside a collection (包含6款设计的系列) are the noun: `(设计 :quant 6 :unit (款))`.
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
- Disaster and stoppage verbs take the affected entity as ARG1, not ARG0, even though the lookup says ARG0: `(罹难-01 :ARG1 (人 :quant 17))`. The same goes for 受伤-01, 失联-01, 留置-01, 倒塌-01, 半倒-01, 停驶-01 and 封闭-01.
- A chain of place names written together is ONE named node of the largest unit, with all words as ops: 台湾花莲县 → `(county :name (name :op1 "台湾" :op2 "花莲" :op3 "县"))`; 花莲县秀林乡和平村 → one county named 花莲 县 秀林 乡 和平 村. 全台 → `(region :name (name :op1 "全" :op2 "台"))`. 花莲县近海 → `(近海 :part-of county)`.
- More senses: 穿 / 穿着 → 穿-01; 晋身-00; 投选-00; 竞赛节目 → `(节目 :mod (竞赛-01 :aspect performance))`; 以投票方式 → `:manner (投票-01 :ARG0 voter)`; 心爱设计 → `(设计-01 :ARG1-of (心爱-01 :ARG0 …))`; 指导顾问 → `(顾问 :ARG0-of (指导-02 :ARG1 设计师))`. 取代X在Y的位置 → `(取代-01 :ARG1 X :ARG2 (位置 :ARG1-of (identity-91 :ARG2 Y)))`.
- X是…节目，在DATE由COUNTRY首播 → the root is identity-91, with the show carrying `:ARG0-of (首播-01 :place (country …) :temporal (date-entity …))`. 由 + country + broadcast verb → `:place`, not ARG0.
- 并会 / 并 → `:mod (并)`, never a 并会 node. 优胜的N位设计师 → `(优胜者 :quant N :unit (位))`, not `设计师 :mod 优胜`.
- A part named after its whole takes `:part`: 杂志内页 → `(内页 :part (杂志))`, 杂志封面 → `(封面 :part (杂志))`, 美丽佳人美国版的封面 → `(封面 :part (magazine …))`. X的时尚之都：A、B、C → `(时尚之都 :place X :ARG1-of (include-91 :ARG2 (and A B C)))`, not identity-91.
- In a programme recap, a sentence-initial 但 / 而 linking to the previous sentence gets NO node (no but-91). 鉴于X(的关系) → `:ARG1-of (have-reason-91 :ARG2 X)` on the main event. In 被告知 A，但鉴于…B, both A and B are the told content: `(告知-01 :ARG1 (and :op1 A :op2 B …) :ARG2 person)`.
- A bare season reference (第十一季 without the show name) → `(implicit-argument :ord (ordinal-entity :value 11 :unit (季)))`, re-used: 所有第十一季的设计师 → `(设计师 :quant (所有) :part <that node>)`.
- Titles in the news: 花莲县立法委员 → `(委员 :mod (立法) :place (county …))`, never one 立法委员 node. A wife: `(person … :ARG1-of (have-rel-role-91 :ARG2 husband :ARG4 (妻子)))`. 多家客运业者 → `(业者 :quant (多家))`: 多 + classifier is one :quant node with no :unit.

## Edits so far (most recent last)

- applied modify: Gold used :frequency for 多次/连续/再次 and dropped 也/还/都/同时 in the biography
- applied add: Runs invented 他 nodes for dropped subjects in s21, s22 and s39
- applied add: Both runs swapped the arguments of 评选-01
- applied add: Runs used 体检-01, :cause, and the person as ARG0 of 满-02
- applied add: Runs flattened 到…招生, 不再担任 and 有了掌握
- applied add: Runs omitted 提案-01 ARG0 and gave 立法-01 performance
- applied add: Run 2 used include-91 / have-example-91 where the gold uses :example
- applied modify: Gold used individual-person in docs 2 and 3; runs wrote person after the news rule
- applied add: Gold consistently used ARG1 here; both runs used ARG0
- applied add: Runs nested :place chains of separate entities
- applied add: Runs used 穿着-01, 晋身-01, bare 竞赛/投票/心爱 and :place 位置
- applied add: Both runs built an and root with the country as ARG0 of 首播
- applied add: Run 1 wrote a 并会 node; both runs wrote 设计师 :mod 优胜
- applied modify: Both runs wrote :temporal 起 and :duration for 内
- applied add: Runs used :mod/:place/:topic and identity-91 here
- applied add: Runs built but-91/contrast-91 roots in s24 and s32; gold has none
- applied add: Runs wrote a 第十一季 concept
- applied modify: Gold used the subject as conceiver; run 1 omitted all :unspecified triples
- applied add: Runs kept 立法委员 whole, nested 妻子 and split 多/家
- applied modify: Run 2 wrote 设计-01 inside 包含; gold used the noun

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
(s1a / and
    :op1 (s1p3 / 批准-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1z / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1c / 结合-01
                :ARG1 (s1b / 伴侣
                    :mod (s1t / 同性))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s1k / 认为-02
        :ARG0 s1p
        :ARG1 (s1v / 受到-01
            :ARG0 s1b
            :ARG1 (s1x / 考究
                :topic (s1d / 道德))
            :polarity -
            :temporal (s1w / 获得-01
                :ARG0 s1b
                :ARG1 (s1e / and
                    :op1 (s1e1 / 恩典)
                    :op2 (s1e2 / 慈爱))
                :ARG2 (s1g / 上帝)
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2r / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2k / contrast-91
            :ARG1 (s2e / exist-91
                :ARG1 (s2z / 之间
                    :op1 (s2a / and
                        :op1 (s2m1 / 男 :quant (s2o1 / 一))
                        :op2 (s2m2 / 女 :quant (s2o2 / 一))))
                :ARG2 (s2h / 婚姻)
                :mod (s2w / 只能)
                :aspect state)
            :ARG2 (s2c / and
                :op1 (s2j / 进行-04
                    :ARG0 (s2x / 仪式
                        :mod (s2f / 祝福))
                    :manner (s2t / 同时
                        :op1 (s2i / 结合
                            :mod (s2u / 民事)))
                    :polarity -
                    :aspect performance)
                :op2 (s2o / 出现-01
                    :ARG1 (s2q / and
                        :op1 (s2y / 服饰
                            :mod (s2l / 婚礼))
                        :op2 (s2s / 手势))
                    :polarity -
                    :aspect state)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3d / 宣布-01
        :ARG0 (s3p / person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3z / 祝福-01
                :ARG0 (s3s / 神父)
                :ARG1 (s3b / 伴侣
                    :mod (s3t / 同性))
                :condition (s3q / 情况
                    :mod (s3m / 某些))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s3v / 具有-01
        :ARG0 (s3x / 这)
        :ARG1 (s3i / 意义
            :mod (s3w / 重要))
        :affectee (s3c / 社区
            :mod (s3l / 同性恋)
            :place (s3k / 天主教会
                :place (s3r / 罗马)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / 表示-01
    :ARG0 (s4c / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4z / 祝福-01
                :ARG0 (s4s / 神父)
                :ARG1 (s4a / and
                    :op1 (s4p1 / 伴侣
                        :mod (s4t / 同性))
                    :op2 (s4p2 / 伴侣
                        :mod (s4f / 非
                            :mod (s4g / 传统))))
                :condition (s4q / 情况
                    :mod (s4m / 莫些))
                :aspect performance)
            :aspect performance)
        :ARG2 (s4d / and
            :op1 (s4w / 成为-01
                :ARG0 (s4x / 这)
                :ARG1 (s4u / 部分
                    :part-of (s4i / 仪式
                        :mod (s4j / 正式)
                        :place (s4k / 教堂)))
                :polarity -
                :aspect state)
            :op2 (s4l / 联系-01
                :ARG0 (s4o / implicit-argument)
                :ARG1 (s4x2 / or
                    :op1 (s4e / 结合
                        :mod (s4v / 民事))
                    :op2 (s4h / 婚礼))
                :polarity -
                :aspect state)))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5f / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5g / 发布-01
                :ARG0 (s5c / country
                    :name (s5n2 / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5s / 宣布-01
        :ARG0 s5p
        :ARG1 (s5v / 变化
            :mod (s5z / 这)
            :quant 1)
        :aspect performance)
    :op3 (s5i / implicit-predicate
        :ARG0 s5p
        :ARG1 (s5o / and
            :op1 (s5x / 阻止-01
                :ARG0 (s5m / 人们)
                :ARG1 (s5t / 接触-01
                    :ARG0 (s5k / and
                        :op1 (s5e / 教会)
                        :op2 (s5r / 人
                            :ARG0-of (s5q / 寻求-01
                                :ARG1 (s5w / 帮助-01
                                    :ARG0 (s5g2 / 上帝))
                                :manner (s5l / 祝福
                                    :mod (s5y / 简单))
                                :condition (s5c2 / 情况
                                    :mod (s5v2 / 各种))
                                :aspect habitual)))
                    :aspect state)
                :polarity -
                :quote s5i
                :aspect state)
            :op2 (s5x2 / 禁止-01
                :ARG0 s5m
                :ARG1 s5t
                :polarity -
                :quote s5i
                :aspect state))))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6r / 表示-01
        :ARG0 (s6c / country
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6w / 成为-01
            :ARG0 (s6x / 这)
            :ARG1 (s6m / 标志
                :ARG1-of (s6i / identity-91
                    :ARG2 (s6a / and
                        :op1 (s6h / 欢迎-01
                            :ARG0 (s6g / 上帝)
                            :ARG1 (s6p / 人
                                :quant (s6q / 所有))
                            :aspect state)
                        :op2 (s6j / 接纳-01
                            :ARG0 (s6t / 天主)
                            :ARG1 (s6p2 / 人
                                :quant (s6q2 / 所有))
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect state)
    :ARG2 (s6z / 指出-01
        :ARG0 (s6f / 文件
            :mod (s6u / 该))
        :ARG1 (s6d / 决定-01
            :ARG0 (s6s / 神父)
            :place (s6k / 基础
                :mod (s6l / 逐案))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7r / 表示-01
    :ARG0 (s7c / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7s / 视-01
        :ARG0 s7c
        :ARG1 (s7h / 婚姻)
        :ARG2 (s7e / exist-91
            :ARG1 (s7z / 之间
                :op1 (s7a / and
                    :op1 (s7m1 / 男 :quant (s7o1 / 一))
                    :op2 (s7m2 / 女 :quant (s7o2 / 一)))))
        :mod (s7w / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8r / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name :op1 "教义部"))
            :ARG3 (s8a / and
                :op1 (s8b / 部长)
                :op2 (s8c / 总主教)))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / person
                :name (s8n3 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8j / 坚定-01
        :ARG1 (s8s / 声明
            :mod (s8x / 新))
        :topic (s8d / 教义
            :mod (s8t / 传统)
            :topic (s8m / 婚姻)
            :possessor (s8e / 教会))
        :mod (s8w / 仍然)
        :aspect state)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9q / 要求-02
    :ARG1 (s9p / 人
        :mod (s9m / 那些)
        :ARG0-of (s9r / 接受-01
            :ARG1 (s9b / 祝福)
            :aspect performance))
    :ARG2 (s9a / and
        :op1 (s9d / 达到-01
            :ARG0 s9p
            :ARG1 (s9w / 完美
                :place (s9o / 道德))
            :aspect performance)
        :op2 (s9i / implicit-predicate
            :ARG1 (s9f / 分析
                :mod (s9c / 彻底)
                :topic (s9o2 / 道德))))
    :polarity -
    :temporal (s9t / 事先)
    :place (s9s / 声明
        :mod (s9z / 这份))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 表示-01
    :ARG0 (s10c / country
        :name (s10n / name :op1 "梵蒂冈"))
    :ARG1 (s10z / 祝福-01
        :ARG0 (s10s / 神父)
        :ARG1 (s10h / 婚姻
            :mod (s10t / 同性))
        :polarity -
        :cause (s10g / 祝福-01
            :ARG0 (s10b / 上帝)
            :ARG1 (s10x / 罪恶)
            :polarity -
            :quote (s10q / quote :content "祝福罪恶")
            :aspect performance)
        :aspect performance)
    :temporal (s10d / date-entity :year 2021)
    :aspect state)

# ::snt 11
# sentence level graph:
(s11a / and
    :snt1 (s11b / and
        :op1 (s11i / identity-91
            :ARG1 (s11f / 祝福
                :place (s11j / 教堂
                    :mod (s11k / 天主)))
            :ARG2 (s11y / 仪式
                :mod (s11l / 礼拜)
                :mod (s11o / or
                    :op1 (s11q / 祈祷)
                    :op2 (s11r / 祈求)))
            :aspect state)
        :op2 (s11e / 执行-01
            :ARG0 (s11s / 神父)
            :ARG1 f11dummy
            :mod (s11t / 通常)
            :aspect habitual)
        :op3 (s11u / 请求-01
            :ARG0 s11s
            :ARG1 (s11g / 上帝)
            :ARG2 (s11v / 表示-01
                :ARG0 s11g
                :ARG1 (s11w / 仁慈)
                :ARG2 (s11x / or
                    :op1 (s11h / 人
                        :ARG1-of (s11z / 祝福-01
                            :aspect performance))
                    :op2 (s11m / 人民))
                :aspect performance)
            :aspect performance))
    :snt2 (s11c / but-91
        :ARG1 (s11d / 改变-01
            :ARG0 (s11n / 教堂
                :mod (s11p / 天主))
            :ARG1 (s11ls / 立场
                :mod (s11ji / 基本)
                :possessor s11n)
            :polarity -
            :aspect state)
        :ARG2 (s11bm / 表明-01
            :ARG0 (s11th / 这)
            :ARG1 (s11ex / exist-91
                :ARG1 (s11l2 / 立场
                    :topic (s11pr / 问题
                        :mod (s11zg / 这个))
                    :possessor s11n)
                :ARG2 (s11hh / 缓和
                    :mod (s11yd / 一定))
                :aspect state)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12t / date-entity :year 2013)
        :aspect performance)
    :op2 (s12s / 试图-01
        :ARG0 s12p
        :temporal (s12y / 一直)
        :ARG1 (s12x / 吸引-01
            :ARG1 (s12g / 群体
                :mod (s12q / 性
                    :mod (s12r / 少数))
                :ARG0-of (s12i / 进入-01
                    :ARG1 (s12e / 教会)
                    :aspect performance))
            :manner (s12c / 改变-01
                :ARG1 (s12z / 教义
                    :mod (s12m / 道德)
                    :mod (s12k / 某些))
                :aspect performance)
            :aspect habitual)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13x / have-example-91
    :ARG2 (s13j / 教导-01
        :ARG0 (s13c / 教会)
        :ARG1 (s13k / contrast-91
            :ARG1 (s13i / identity-91
                :ARG1 (s13a / and
                    :op1 (s13h / 者
                        :mod (s13t / 同性恋))
                    :op2 (s13u / 吸引
                        :mod (s13v / 同性)))
                :ARG2 (s13z / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i2 / identity-91
                :ARG1 (s13b / 性行为
                    :mod (s13w / 同性))
                :ARG2 s13z
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p3)
               (s1p3 :overlap s1z)
               (s1p3 :overlap s1k)
               (s1k :overlap s1v)
               (s1v :overlap s1w)
               (document-creation-time :before s2r)
               (s2r :overlap s2e)
               (s2r :overlap s2j)
               (s2r :overlap s2o)
               (document-creation-time :before s3d)
               (s3d :overlap s3y)
               (s3y :overlap s3z)
               (s3d :overlap s3v)
               (document-creation-time :before s4r)
               (s4r :overlap s4y)
               (s4y :overlap s4z)
               (s4r :overlap s4w)
               (s4r :overlap s4l)
               (document-creation-time :before s5b)
               (s5d :overlap s5b)
               (s5b :overlap s5s)
               (s5s :overlap s5x)
               (s5s :overlap s5x2)
               (s5x :overlap s5t)
               (s5t :overlap s5q)
               (document-creation-time :before s6z)
               (s6z :overlap s6d)
               (document-creation-time :before s6r)
               (s6r :overlap s6w)
               (s6w :overlap s6h)
               (s6w :overlap s6j)
               (document-creation-time :before s7r)
               (s7r :overlap s7s)
               (document-creation-time :before s8r)
               (s8r :overlap s8j)
               (document-creation-time :before s9q)
               (s9q :overlap s9d)
               (s9q :overlap s9r)
               (document-creation-time :before s10r)
               (s10d :overlap s10r)
               (s10r :overlap s10z)
               (s10z :overlap s10g)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11e)
               (s11i :overlap s11u)
               (s11u :overlap s11v)
               (document-creation-time :overlap s11d)
               (s11d :overlap s11bm)
               (document-creation-time :before s12d)
               (s12t :overlap s12d)
               (s12d :before s12s)
               (s12s :overlap s12x)
               (s12x :overlap s12i)
               (s12x :overlap s12c)
               (document-creation-time :overlap s13j)
               (s13j :overlap s13i)
               (s13j :overlap s13i2))
    :modal ((root :modal author)
            (author :full-affirmative s1p3)
            (author :neutral-affirmative s1z)
            (author :full-affirmative s1c)
            (author :full-affirmative s1k)
            (author :full-negative s1v)
            (author :full-affirmative s1w)
            (author :full-affirmative s2r)
            (author :full-affirmative s2e)
            (author :full-negative s2j)
            (author :full-negative s2o)
            (author :full-affirmative s3d)
            (author :full-affirmative s3y)
            (author :full-affirmative s3z)
            (author :full-affirmative s3v)
            (author :full-affirmative s4r)
            (author :full-affirmative s4y)
            (author :full-affirmative s4z)
            (author :full-negative s4w)
            (author :full-negative s4l)
            (author :full-affirmative s5b)
            (author :full-affirmative s5g)
            (author :full-affirmative s5s)
            (author :full-negative s5x)
            (author :full-negative s5x2)
            (author :full-affirmative s5t)
            (author :neutral-affirmative s5q)
            (author :full-affirmative s6r)
            (author :full-affirmative s6w)
            (author :full-affirmative s6h)
            (author :full-affirmative s6j)
            (author :full-affirmative s6z)
            (author :full-affirmative s6d)
            (author :full-affirmative s7r)
            (author :full-affirmative s7s)
            (author :full-affirmative s8r)
            (author :full-affirmative s8j)
            (author :full-negative s9q)
            (author :full-affirmative s9d)
            (author :full-affirmative s9r)
            (author :full-affirmative s10r)
            (author :full-negative s10z)
            (author :full-negative s10g)
            (author :full-affirmative s11i)
            (author :full-affirmative s11e)
            (author :full-affirmative s11u)
            (author :full-affirmative s11v)
            (author :full-affirmative s11z)
            (author :full-negative s11d)
            (author :full-affirmative s11bm)
            (author :full-affirmative s12d)
            (author :full-affirmative s12s)
            (author :full-affirmative s12x)
            (author :full-affirmative s12i)
            (author :full-affirmative s12c)
            (author :full-affirmative s13j)
            (author :full-negative s13i)
            (author :full-affirmative s13i2))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s1z :same-event s3z)
            (s3z :same-event s4z)
            (s1b :same-entity s3b)
            (s3b :same-entity s4p1)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s4s :same-entity s6s)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s7c)
            (s7c :same-entity s10c)
            (s1g :same-entity s6g)
            (s6g :same-entity s10b)
            (s1e :same-entity s5e)
            (s5e :same-entity s12e)
            (s5f :same-entity s6f)
            (s6f :same-entity s8s)
            (s8s :same-entity s9s)
            (s2h :same-entity s7h)
            (s7h :same-entity s8m)
            (s2f :same-entity s11f)
            (s11f :same-entity s9b)
            (s1z :same-event s10z)
            (s10z :same-event s10g)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1p1 / 批准-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1rn / name :op1 "天主教"))
                :ARG3 (s1t / 教宗)))
        :ARG1 (s1z / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1j / 结合-01
                :ARG1 (s1b / 伴侣
                    :mod (s1m / 同性))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s1k / 认为-02
        :ARG0 s1p
        :ARG1 (s1d / 受到-01
            :ARG0 (s1i / implicit-argument)
            :ARG1 (s1c / 考究
                :topic (s1o / 道德))
            :polarity -
            :temporal (s1g / 获得-01
                :ARG0 s1i
                :ARG1 (s1a2 / and
                    :op1 (s1e / 恩典
                        :possessor (s1gd / 上帝))
                    :op2 (s1ci / 慈爱
                        :possessor s1gd))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / but-91
    :ARG2 (s2r / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2c / contrast-91
            :ARG1 (s2e / exist-91
                :ARG1 (s2z / 之间
                    :op1 (s2a / and
                        :op1 (s2m / 男
                            :quant (s2o / 一))
                        :op2 (s2f / 女
                            :quant (s2o2 / 一))))
                :ARG2 (s2h / 婚姻)
                :mod (s2y / 只能)
                :aspect state)
            :ARG2 (s2a2 / and
                :op1 (s2j / 进行-04
                    :ARG0 (s2x / 仪式
                        :mod (s2k / 祝福))
                    :temporal (s2t / 同时
                        :op1 (s2u / 结合
                            :mod (s2v / 民事)))
                    :polarity -
                    :aspect state)
                :op2 (s2ch / 出现-01
                    :ARG1 (s2a3 / and
                        :op1 (s2fs / 服饰
                            :mod (s2w / 婚礼))
                        :op2 (s2sh / 手势))
                    :polarity -
                    :aspect state)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3d / 宣布-01
        :ARG0 (s3p / person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-91
                :ARG3 (s3t / 教宗)))
        :ARG1 (s3y / 允许-01
            :ARG1 (s3z / 祝福-01
                :ARG0 (s3s / 神父)
                :ARG1 (s3b / 伴侣
                    :mod (s3m / 同性))
                :condition (s3q / 情况
                    :mod (s3o / 某些))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s3j / 具有-01
        :ARG0 (s3th / 这)
        :ARG1 (s3i / 意义
            :mod (s3g / 重要))
        :affectee (s3c / 社区
            :mod (s3tx / 同性恋)
            :place (s3ch / 天主教会
                :place (s3r / 罗马)))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4b / 表示-01
    :ARG0 (s4c / country
        :name (s4cn / name :op1 "梵蒂冈"))
    :ARG1 (s4bt / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4z / 祝福-01
                :ARG0 (s4s / 神父)
                :ARG1 (s4a / and
                    :op1 (s4p1 / 伴侣
                        :mod (s4m / 同性))
                    :op2 (s4p2 / 伴侣
                        :mod (s4f / 非
                            :mod (s4t / 传统))))
                :condition (s4q / 情况
                    :mod (s4o / 某些))
                :aspect performance)
            :aspect habitual)
        :ARG2 (s4a2 / and
            :op1 (s4w / 成为-01
                :ARG0 (s4th / 这)
                :ARG1 (s4pt / 部分
                    :part-of (s4cm / 仪式
                        :mod (s4zs / 正式)
                        :mod (s4jt / 教堂)))
                :polarity -
                :aspect state)
            :op2 (s4l / 联系-02
                :ARG0 s4th
                :ARG1 (s4o2 / or
                    :op1 (s4u / 结合
                        :mod (s4v / 民事))
                    :op2 (s4h / 婚礼))
                :mod (s4e / 也)
                :polarity -
                :aspect state)))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p1 / 批准-01
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5t / 教宗)))
        :ARG1 (s5f / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5i / 发布-01
                :ARG0 (s5c / country
                    :name (s5cn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5x / 宣布-01
        :ARG0 s5p
        :ARG1 (s5ch / 变化
            :mod (s5th / 这)
            :quant 1)
        :aspect performance)
    :op3 (s5q / implicit-predicate
        :ARG0 s5p
        :ARG1 (s5o / or
            :op1 (s5pr / 阻止-01
                :ARG0 (s5r / 人们)
                :ARG1 (s5ct / 接触-01
                    :ARG0 (s5ch2 / 教会)
                    :ARG1 (s5pe / 人
                        :ARG0-of (s5s / 寻求-01
                            :ARG1 (s5hp / 帮助-01
                                :ARG0 (s5g / 上帝)
                                :ARG1 s5pe
                                :aspect performance)
                            :manner (s5b / 祝福
                                :mod (s5si / 简单))
                            :condition (s5q2 / 情况
                                :mod (s5v / 各种))
                            :aspect performance))
                    :aspect performance)
                :polarity -
                :quote s5q
                :aspect performance)
            :op2 (s5pr2 / 禁止-01
                :ARG0 s5r
                :ARG1 s5ct
                :polarity -
                :quote s5q
                :aspect performance))))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6s1 / 表示-01
        :ARG0 (s6c / country
            :name (s6cn / name :op1 "梵蒂冈"))
        :ARG1 (s6w / 成为-01
            :ARG0 (s6th / 这)
            :ARG1 (s6z / 标志
                :topic (s6a / and
                    :op1 (s6h / 欢迎-01
                        :ARG0 (s6g / 上帝)
                        :ARG1 (s6p / 人
                            :quant (s6q / 所有))
                        :aspect state)
                    :op2 (s6j / 接纳-01
                        :ARG0 (s6tz / 天主)
                        :ARG1 s6p
                        :aspect state)))
            :aspect state)
        :aspect state)
    :ARG2 (s6zc / 指出-01
        :ARG0 (s6f / 文件
            :mod (s6g2 / 该))
        :ARG1 (s6d / 决定-01
            :ARG0 (s6s / 神父)
            :place (s6j2 / 基础
                :mod (s6zc2 / 逐案))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / 表示-01
    :ARG0 (s7c / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7s / 视-01
        :ARG0 s7c
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7e / exist-91
            :ARG1 (s7z / 之间
                :op1 (s7a / and
                    :op1 (s7nan / 男
                        :quant (s7o / 一))
                    :op2 (s7nv / 女
                        :quant (s7o2 / 一)))))
        :mod (s7r / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8on / name :op1 "教义部"))
            :ARG3 (s8a / and
                :op1 (s8m / 部长)
                :op2 (s8z / 主教
                    :mod (s8t / 总))))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8p2 / person
                :name (s8n2 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))
            :aspect state))
    :ARG1 (s8j / 坚定-01
        :ARG1 (s8s / 声明
            :mod (s8x / 新))
        :topic (s8d / 教义
            :mod (s8c / 传统)
            :possessor (s8ch / 教会)
            :topic (s8h2 / 婚姻))
        :mod (s8r / 仍然)
        :aspect state)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9r / 要求-02
    :ARG1 (s9p / 人
        :mod (s9n / 那些)
        :ARG0-of (s9a / 接受-01
            :ARG1 (s9z / 祝福)
            :aspect performance))
    :ARG2 (s9a2 / and
        :op1 (s9d / 达到-01
            :ARG0 s9p
            :ARG1 (s9w / 完美
                :place (s9m / 道德))
            :temporal (s9t / 事先)
            :aspect performance)
        :op2 (s9i / implicit-predicate
            :ARG1 (s9f / 分析
                :mod (s9c / 彻底)
                :topic (s9m2 / 道德))))
    :place (s9s / 声明
        :mod (s9x / 这份))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10c / country
        :name (s10cn / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10z / 祝福-01
        :ARG0 (s10s / 神父)
        :ARG1 (s10m / 婚姻
            :mod (s10t / 同性))
        :polarity -
        :cause (s10z2 / 祝福-01
            :ARG0 (s10g / 上帝)
            :ARG1 (s10s2 / 罪恶)
            :polarity -
            :quote (s10q / quote :content "祝福罪恶")
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 11
# sentence level graph:
(s11a / and
    :snt1 (s11a1 / and
        :op1 (s11i / identity-91
            :ARG1 (s11z / 祝福
                :place (s11c / 教堂
                    :mod (s11t / 天主)))
            :ARG2 (s11y / 仪式
                :mod (s11l / 礼拜)
                :mod (s11o / or
                    :op1 (s11q / 祈祷)
                    :op2 (s11q2 / 祈求)))
            :aspect state)
        :op2 (s11x / 执行-01
            :ARG0 (s11s / 神父)
            :ARG1 s11z
            :mod (s11tg / 通常)
            :aspect habitual)
        :op3 (s11r / 请求-01
            :ARG0 s11s
            :ARG1 (s11g / 上帝)
            :ARG2 (s11b / 表示-01
                :ARG0 s11g
                :ARG1 (s11rc / 仁慈)
                :ARG2 (s11o2 / or
                    :op1 (s11p / 人
                        :ARG1-of (s11bz / 祝福-01
                            :aspect performance))
                    :op2 (s11m / 人民))
                :aspect performance)
            :aspect performance))
    :snt2 (s11bt / but-91
        :ARG1 (s11gb / 改变-01
            :ARG0 (s11c2 / 教堂
                :mod (s11t2 / 天主))
            :ARG1 (s11li / 立场
                :mod (s11j / 基本)
                :possessor s11c2)
            :polarity -
            :aspect state)
        :ARG2 (s11bm / 表明-01
            :ARG2 (s11th / 这)
            :ARG1 (s11e / exist-91
                :ARG1 (s11l2 / 立场
                    :possessor (s11c3 / 教堂
                        :mod (s11t3 / 天主))
                    :topic (s11w / 问题
                        :mod (s11zg / 这个)))
                :ARG2 (s11h / 缓和
                    :mod (s11yd / 一定)))
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12t / 教宗)
        :temporal (s12y / date-entity :year 2013)
        :aspect performance)
    :op2 (s12s / 试图-01
        :ARG0 s12p
        :ARG1 (s12x / 吸引-01
            :ARG0 s12p
            :ARG1 (s12g / 群体
                :mod (s12q / 性
                    :mod (s12sh / 少数))
                :ARG0-of (s12j / 进入-01
                    :ARG1 (s12c / 教会)
                    :aspect performance))
            :manner (s12m / 改变-01
                :ARG0 s12p
                :ARG1 (s12d2 / 教义
                    :mod (s12o / 道德)
                    :mod (s12z / 某些))
                :aspect performance)
            :aspect performance)
        :temporal (s12e / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13e / have-example-91
    :ARG2 (s13j / 教导-01
        :ARG0 (s13c / 教会)
        :ARG2 (s13k / contrast-91
            :ARG1 (s13i / identity-91
                :ARG1 (s13a / and
                    :op1 (s13z / 者
                        :mod (s13t / 同性恋))
                    :op2 (s13x / 吸引
                        :mod (s13m / 同性)))
                :ARG2 (s13s / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i2 / identity-91
                :ARG1 (s13h / 性行为
                    :mod (s13m2 / 同性))
                :ARG2 s13s
                :aspect state))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p1)
               (s1p1 :overlap s1k)
               (s1k :overlap s1d)
               (s1d :overlap s1g)
               (s1p1 :overlap s1z)
               (s1z :overlap s1j)
               (document-creation-time :before s2r)
               (s2r :overlap s2e)
               (s2r :overlap s2j)
               (s2r :overlap s2ch)
               (document-creation-time :before s3d)
               (s3d :overlap s3y)
               (s3y :overlap s3z)
               (s3d :overlap s3j)
               (document-creation-time :before s4b)
               (s4b :overlap s4y)
               (s4y :overlap s4z)
               (s4b :overlap s4w)
               (s4b :overlap s4l)
               (document-creation-time :before s5d)
               (document-creation-time :before s5p1)
               (s5d :overlap s5p1)
               (s5p1 :before s5i)
               (s5p1 :overlap s5x)
               (s5x :overlap s5q)
               (s5q :overlap s5pr)
               (s5q :overlap s5pr2)
               (document-creation-time :before s6s1)
               (s6s1 :overlap s6w)
               (s6w :overlap s6h)
               (s6w :overlap s6j)
               (document-creation-time :before s6zc)
               (s6zc :overlap s6d)
               (document-creation-time :before s7b)
               (s7b :overlap s7s)
               (s7s :overlap s7e)
               (document-creation-time :before s8b)
               (s8b :overlap s8j)
               (document-creation-time :before s9r)
               (s9r :overlap s9d)
               (s9r :overlap s9a)
               (document-creation-time :before s10d)
               (s10d :overlap s10b)
               (s10b :overlap s10z)
               (s10z :overlap s10z2)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11x)
               (s11i :overlap s11r)
               (s11r :overlap s11b)
               (document-creation-time :overlap s11bm)
               (s11bm :overlap s11gb)
               (s11bm :overlap s11e)
               (document-creation-time :before s12y)
               (s12y :overlap s12d)
               (document-creation-time :before s12s)
               (s12s :overlap s12x)
               (s12x :overlap s12m)
               (s12x :overlap s12j)
               (document-creation-time :overlap s13j)
               (s13j :overlap s13i)
               (s13j :overlap s13i2))
    :modal ((root :modal author)
            (author :full-affirmative s1p1)
            (author :full-affirmative s1z)
            (author :full-affirmative s1j)
            (author :full-affirmative s1k)
            (author :full-negative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s2r)
            (author :full-affirmative s2e)
            (author :full-negative s2j)
            (author :full-negative s2ch)
            (author :full-affirmative s3d)
            (author :full-affirmative s3y)
            (author :full-affirmative s3z)
            (author :full-affirmative s3j)
            (author :full-affirmative s4b)
            (author :full-affirmative s4y)
            (author :full-affirmative s4z)
            (author :full-negative s4w)
            (author :full-negative s4l)
            (author :full-affirmative s5p1)
            (author :full-affirmative s5i)
            (author :full-affirmative s5x)
            (author :full-negative s5pr)
            (author :full-negative s5pr2)
            (author :full-affirmative s6s1)
            (author :full-affirmative s6w)
            (author :full-affirmative s6h)
            (author :full-affirmative s6j)
            (author :full-affirmative s6zc)
            (author :full-affirmative s6d)
            (author :full-affirmative s7b)
            (author :full-affirmative s7s)
            (author :full-affirmative s8b)
            (author :full-affirmative s8j)
            (author :full-negative s9r)
            (author :full-affirmative s9d)
            (author :full-affirmative s9a)
            (author :full-affirmative s10b)
            (author :full-negative s10z)
            (author :full-negative s10z2)
            (author :full-affirmative s11i)
            (author :full-affirmative s11x)
            (author :full-affirmative s11r)
            (author :full-affirmative s11b)
            (author :full-negative s11gb)
            (author :full-affirmative s11bm)
            (author :full-affirmative s11e)
            (author :full-affirmative s12d)
            (author :full-affirmative s12s)
            (author :full-affirmative s12x)
            (author :full-affirmative s12m)
            (author :full-affirmative s12j)
            (author :full-affirmative s13j)
            (author :full-negative s13i)
            (author :full-affirmative s13i2))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s7c)
            (s7c :same-entity s10c)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s4s :same-entity s6s)
            (s6s :same-entity s10s)
            (s10s :same-entity s11s)
            (s1b :same-entity s3b)
            (s3b :same-entity s4p1)
            (s1z :same-event s3z)
            (s3z :same-event s4z)
            (s1gd :same-entity s5g)
            (s5g :same-entity s6g)
            (s6g :same-entity s10g)
            (s10g :same-entity s11g)
            (s5f :same-entity s6f)
            (s5f :same-entity s8s)
            (s6f :same-entity s9s)
            (s3ch :same-entity s5ch2)
            (s5ch2 :same-entity s8ch)
            (s8ch :same-entity s12c)
            (s12c :same-entity s13c)
            (s1k :same-event s5x)
            (s9z :same-event s10z)
            (s11c :same-entity s11c2)
            (s11c2 :same-entity s11c3)
            (s7m :same-entity s8h2)
            (s2h :same-entity s7m)))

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
  the gold has, you do not: name :op1 天主教; 天主教; and :op2 认为-01; 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 受到-01; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16; 认为-01 :aspect state
  you have, the gold does not: name :op1 "天主教"; 结合-01 :aspect performance; and :op2 认为-02; 认为-02; 认为-02 :ARG0 person; 认为-02 :ARG1 受到-01; 受到-01 :ARG0 伴侣; 获得-01 :ARG0 伴侣; 获得-01 :ARG2 上帝; 认为-02 :aspect state
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 仪式; 进行-01 :temporal 同时; 进行-01 :ARG0 结合; 进行-01 :polarity -; 进行-01 :aspect state; 出现-01 :ARG0 仪式; 手势 :mod 婚礼
  you have, the gold does not: and :op1 进行-04; 进行-04; 进行-04 :ARG0 仪式; 进行-04 :manner 同时; 同时 :op1 结合; 进行-04 :polarity -; 进行-04 :aspect performance
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; 允许-01 :aspect performance; and :op2 具有-01; 具有-01 :ARG0 这; 这; 社区 :place 天主教会
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 情况 :mod 某些; 某些; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :quant 1; 部分 :mod 教堂; 教堂 :mod 正式; 仪式-01 :ARG1 教堂 ... (10 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 情况 :mod 莫些; 莫些; 祝福-01 :aspect performance; 允许-01 :aspect performance; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 这; 这; 仪式 :part 部分; 仪式; 仪式 :mod 正式 ... (14 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG1 and; and :op1 变化; implicit-predicate :ARG1 or; or; or :op1 阻止-02; 阻止-02; 阻止-02 :ARG0 人们; 阻止-02 :ARG1 教会 ... (23 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 person; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG1 变化; implicit-predicate :ARG1 and; and :op1 阻止-01; 阻止-01; 阻止-01 :ARG0 人们; 阻止-01 :ARG1 接触-01; 接触-01 :ARG0 and ... (15 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 标志 :mod and; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; identity-91 :ARG1 标志; identity-91; identity-91 :ARG2 and; 欢迎-01 :aspect state; 人; 人 :quant 所有; 所有; 接纳-01 :aspect state; identity-91 :aspect state
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈
  you have, the gold does not: name :op1 "梵蒂冈"
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: name :op1 教义-部; 教义-部; and :op2 总-主教; 总-主教; name :op1 víctor; víctor; name :op2 manuel; manuel; name :op3 fernández; fernández; 教会 :possessor 教义
  you have, the gold does not: name :op1 "教义部"; and :op2 总主教; 总主教; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; 教义 :possessor 教会; 表示-01 :aspect state
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 达到-01 :temporal 事先; 分析 :mod 道德; implicit-predicate :aspect performance
  you have, the gold does not: 分析 :topic 道德; 要求-02 :temporal 事先
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :aspect state
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: 执行-01 :ARG1 祝福; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; s11x24 :possessor 立场; s11x24; s11x24 :possessor 立场; s11x24; 缓和 :mod 一定-的; 一定-的
  you have, the gold does not: 执行-01 :ARG1 f11dummy; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01 :aspect performance; 表示-01 :aspect performance; 请求-01 :aspect performance; 立场 :possessor 教堂; 立场 :possessor 教堂; 缓和 :mod 一定; 一定; exist-91 :aspect state
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity
  you have, the gold does not: 当选-01 :temporal date-entity
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: 教导-01 :ARG2 contrast-91; 罪
  you have, the gold does not: 教导-01 :ARG1 contrast-91
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-affirmative 认为-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (批准-01(s1) :overlap 认为-02(s1)); (认为-02(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-affirmative 认为-02(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-04(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-negative 进行-04(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (person(s2) :same-entity person(s3)) ... (123 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: name :op1 天主教; 天主教; and :op2 认为-01; 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 受到-01; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16; 认为-01 :aspect state
  you have, the gold does not: name :op1 "天主教"; 结合-01 :aspect performance; and :op2 认为-02; 认为-02; 认为-02 :ARG0 person; 认为-02 :ARG1 受到-01; 受到-01 :ARG0 implicit-argument; implicit-argument; 获得-01 :ARG0 implicit-argument; 恩典 :possessor 上帝; 慈爱 :possessor 上帝; 认为-02 :aspect state
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 仪式; 进行-01 :temporal 同时; 进行-01 :ARG0 结合; 进行-01 :polarity -; 进行-01 :aspect state; 出现-01 :ARG0 仪式; 手势 :mod 婚礼
  you have, the gold does not: and :op1 进行-04; 进行-04; 进行-04 :ARG0 仪式; 进行-04 :temporal 同时; 同时 :op1 结合; 进行-04 :polarity -; 进行-04 :aspect state
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; 允许-01 :aspect performance; and :op2 具有-01; 具有-01 :ARG0 这; 这; 社区 :place 天主教会
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 祝福-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :quant 1; 部分 :mod 教堂; 教堂 :mod 正式; 仪式-01 :ARG1 教堂; 仪式-01; 成为-01 :aspect habitual; but-91 :ARG2 contact-01 ... (7 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 祝福-01 :aspect performance; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 这; 这; 仪式 :part 部分; 仪式; 仪式 :mod 正式; 仪式 :mod 教堂; 成为-01 :polarity -; 成为-01 :aspect state ... (12 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG1 and; and; and :op1 变化; or :op1 阻止-02; 阻止-02; 阻止-02 :ARG0 人们; 阻止-02 :ARG1 教会; 阻止-02 :ARG2 接触-01 ... (22 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 person; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG1 变化; or :op1 阻止-01; 阻止-01; 阻止-01 :ARG0 人们; 阻止-01 :ARG1 接触-01; 接触-01 :ARG0 教会; 接触-01 :ARG1 人 ... (14 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 标志 :mod and; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 标志 :topic and; 欢迎-01 :aspect state; 接纳-01 :aspect state
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈
  you have, the gold does not: name :op1 "梵蒂冈"
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: name :op1 教义-部; 教义-部; and :op2 总-主教; 总-主教; name :op1 víctor; víctor; name :op2 manuel; manuel; name :op3 fernández; fernández; 教会 :possessor 教义
  you have, the gold does not: name :op1 "教义部"; and :op2 主教; 主教; 主教 :mod 总; 总; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; identity-91 :aspect state; 教义 :possessor 教会; 表示-01 :aspect state
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 分析 :mod 道德; implicit-predicate :aspect performance
  you have, the gold does not: 分析 :topic 道德
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :aspect state
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; s11x24 :possessor 立场; s11x24; 表明-01 :ARG0 这; s11x24 :possessor 立场; s11x24; 缓和 :mod 一定-的; 一定-的
  you have, the gold does not: 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01 :aspect performance; 表示-01 :aspect performance; 请求-01 :aspect performance; 立场 :possessor 教堂; 表明-01 :ARG2 这; 立场 :possessor 教堂; 教堂; 教堂 :mod 天主; 天主; 缓和 :mod 一定; 一定
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 吸引-01 :aspect habitual
  you have, the gold does not: 当选-01 :temporal date-entity; 吸引-01 :ARG0 person; 改变-01 :ARG0 person; 吸引-01 :aspect performance
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: 罪
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 认为-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-02(s1)); (认为-02(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (祝福-01(s1) :overlap 结合-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-affirmative 认为-02(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-04(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-negative 进行-04(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (person(s2) :same-entity person(s3)) ... (130 more)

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
