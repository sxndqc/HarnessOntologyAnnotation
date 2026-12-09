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
  - 5.6万元 → `:quant 5.6 :unit (万元)`.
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
  - 进行-01 (ARG0 = what is carried out); 进行-04 only for "moves forward".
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
- In the biography data, 可得到 got `(author :neutral-affirmative EVENT)`.

**Copulas and descriptions**
- Copular 是 / 为 and appositive descriptions use `identity-91` (ARG1 the subject, ARG2 the description). Do not use have-role-91 or have-mod-91 for these. Use one identity-91 per description, joined under `and`. Example: `(person :name … :ARG1-of (identity-91 :ARG2 (名模 :mod (超级))))`.
- 是 / 视为 + a location-like phrase (婚姻是一男一女之间) → `(exist-91 :ARG1 (之间 :op1 (and :op1 (男 :quant 1) :op2 (女 :quant 1))) :ARG2 婚姻)`. Never use English `between`.
- Nominal place of origin: `(x / 人 :place (city … :place (province …)))`.
- 位于 X → `have-place-91 :ARG1 entity :ARG2 X`.
- 预算 / 时间 with an amount: `(预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity …)))`.
- …有X的预算和Y的时间完成作品 → `(have-91 :ARG1 设计师 :ARG2 (and 预算 时间) :purpose (完成-01 …))`.
- 以X为灵感 → `(为-02 :ARG0 X :ARG1 (灵感) :purpose (设计-01 …))`.
- 以X作为材料 → `(作为-01 :ARG1 X :ARG2 (材料) :purpose …)`.
- 作为 meaning "serve as" → 作为-02 (ARG0 the thing, ARG1 the role).

**Office titles: write `have-org-role-91`, not `-92`**
- The gold always writes `have-org-role-91`, with ARG1 the holder, ARG2 the organization and ARG3 the title. Write -91 even though the specification says -92. Both runs lost every title by writing -92.
- A named holder: `(person :name … :ARG1-of (have-org-role-91 :ARG2 (religious-organization :name …) :ARG3 (教宗)))`.
- If no organization is given, leave ARG2 out. Repeat the role on every later mention of the person with the title (教宗方济各 → `:ARG1-of (have-org-role-91 :ARG3 (教宗))`).
- Several titles of one person: one node with `:ARG3 (and :op1 (部长) :op2 (总主教))`.
- A title without a named person: `(总监 :ARG3-of (have-org-role-91 :ARG2 (magazine …)))`.
- Inside 任 / 担任 / 当选 / 聘, put this structure under the verb's ARG1. 当选教宗 → `当选-01 :ARG0 person :ARG1 (教宗)`.

**Event-like nouns and recorded phrases**
- Agent nouns and nominalized events are decomposed:
  - 建议人 → `(人 :ARG0-of (建议-01 …))`.
  - 提案 → `提案-01`.
  - 国歌演奏 → `演奏-01 :ARG1 国歌`.
  - 为国歌立法 → `立法-01 :affectee 国歌`.
- 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 …)))`.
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
- 先后 / 之后 / 并 (as sequence) / 结果 / "X, then Y" → `consecutive`. A plain list, or verbs sharing one subject (批准…，宣布…) → `and`.
- Adverbs are `:mod` nodes on their own event: 却, 同样, 都, 也, 曾, 才, 仍然, 通常, 不仅, 分别, 一度, 全面, 连续, 只能. 一直 → `:temporal (一直)`.
- 或 alternatives → `or`.

**Causes and reasons**
- 因为 X (a causal clause) → `:cause X` on the result. The guidelines and the news gold do this.
- 由于 / 鉴于…的关系 / 凭借 → `:reason` or `have-reason-91` (ARG1 result, ARG2 reason), as the biography gold did. 凭借 is its own event: `:reason (凭借-01 :ARG0 他 :ARG1 …)`.
- 受地震影响而封闭 → `:cause (影响-01 :ARG0 地震)`.
- 为此 → `:reason (thing :refer-person 3rd :refer-number singular)`.
- 通过 X 来 Y → `Y :manner X`.

**Temporal and locative words**
- The Chinese word itself is the concept, with `:op1`. Do not use English `after`/`before`/`between`/`now`:
  - X后 → `:temporal (后 :op1 X)`.
  - X时 → `(时 :op1 X)`.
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

The practice material is given to you in 3 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0005)

The document, one sentence per line: the sentence number, a tab, its words.

1	于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， 1970 年 考入 中国 人民 解放军 军乐团 。
2	1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 。
3	他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院 颁发 的 政府 特殊 津贴 。
4	于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。
5	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 建议 人 。
6	于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。
7	在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐器 演奏 出 语录歌 和 样板戏 片段 。
8	幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。
9	1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。
10	虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。
11	1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。
12	于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。
13	后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。
14	考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。
15	在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。
16	进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。
17	由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的 时间 偷偷 练习 单簧管 ， 学习 视唱 练耳 和 音乐 理论 。
18	凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。
19	在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。
20	于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任 中国 人民 解放军 军乐团 团长 ， 至 2010 年 7 月 不再 担任 。
21	2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。
22	翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。
23	2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 全国 各地 的 部队 、 学校 、 机关 、 厂矿 演出 ， 受到 热烈 欢迎 。
24	他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国际 管乐 大赛 评委 ， 2010 年 被 教育部 聘为 全国 艺术 教育 委员会 常委 。
25	此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 管乐 节 、 中国 青岛 青少年 管乐 夏令营 等 大型 活动 ， 并 担任 艺术 总监 。
26	于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。
27	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。
28	他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； 在 婚丧 、 商业 活动 中 播放 国歌 。
29	还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。
30	而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。
31	2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 中 引用 的 一个 国歌 曲谱 版本 有 几十处 错误 的 新闻 ， 并 表示 “ 这些 现象 都 太 不 应该 了 ” 。
32	他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。
33	为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 国歌 。
34	他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。
35	2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌 法 》 。
36	在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩 ” 。
37	另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。
38	于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。
39	2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。
40	1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， 适度 严谨 ， 柔中 有 刚 ， 刚中 有 柔 ， 他 的 指挥棒 运行 的 点 和 线 之间 闪烁着 生命 的 活力 与 光彩 ” ， 被 乐评界 誉为 国内 “ 最具 人气 和 影响力 的 军旅 指挥家 ” 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i1 / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1cn / name :op1 "日照")
                :place (s1pv / province
                    :name (s1pn / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1z / 指挥家
            :mod (s1m / 军旅)
            :place (s1g / country
                :name (s1gn / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1d / 指挥
            :mod (s1j / 一级)
            :mod (s1gj / 国家))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1x / 军衔
            :mod (s1sj / 少将
                :mod (s1ly / 陆军)))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1a2 / and
            :op1 (s1u1 / university
                :name (s1u1n / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1u2n / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1o / armed-organization
            :name (s1on / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1dt / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2i / implicit-argument)
        :ARG1 (s2h / have-org-role-91
            :ARG1 s2i
            :ARG2 (s2o / armed-organization
                :name (s2on / name :op1 "解放军" :op2 "军乐团"))
            :ARG3 (s2t / and
                :op1 (s2t1 / 演奏员)
                :op2 (s2t2 / 指挥)
                :op3 (s2t3 / 队长
                    :mod (s2t3m / 乐队))
                :op4 (s2t4 / 团长
                    :mod (s2t4m / 副))
                :op5 (s2t5 / 团长)))
        :duration (s2bt / between
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2r2 / 任-01
        :ARG0 s2i
        :ARG1 (s2h2 / have-org-role-91
            :ARG1 s2i
            :ARG2 s2o
            :ARG3 (s2t6 / 总监
                :mod (s2t6m / 音乐)))
        :temporal (s2n / 现)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h1 / have-org-role-91
        :ARG1 (s3p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG2 (s3o1 / political-organization
            :name (s3o1n / name :op1 "全国" :op2 "政协"))
        :ARG3 (s3t1 / 委员
            :ord (s3a2 / and
                :op1 (s3or1 / ordinal-entity :value 11 :unit (s3u1 / 届))
                :op2 (s3or2 / ordinal-entity :value 12 :unit (s3u2 / 届))))
        :mod (s3m / 同时)
        :mod (s3m2 / 也)
        :aspect state)
    :op2 (s3h2 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o2 / organization
            :name (s3o2n / name :op1 "全国" :op2 "文联"))
        :ARG3 (s3t2 / 委员)
        :aspect state)
    :op3 (s3h3 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o3 / association
            :name (s3o3n / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))
        :ARG3 (s3t3 / 主席)
        :aspect state)
    :op4 (s3h4 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o4 / association
            :name (s3o4n / name :op1 "中国" :op2 "音乐家" :op3 "协会"))
        :ARG3 (s3t4 / 理事)
        :aspect state)
    :op5 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3j1 / 政府)
            :mod (s3j2 / 特殊)
            :ARG1-of (s3g / 颁发-01
                :ARG0 (s3o5 / organization
                    :name (s3o5n / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG0 (s4p / individual-person
        :name (s4n / name :op1 "于海"))
    :cause (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥
            :mod (s4y / 演奏-01
                :ARG1 (s4g / 国歌)
                :aspect performance))
        :place (s4h / 活动
            :mod (s4h1 / 庆典)
            :mod (s4h2 / 重大)
            :mod (s4h3 / 国家))
        :frequency (s4f / 多次)
        :mod (s4c / 曾)
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s5ti / 提案-01
            :ARG1 (s5l / 立法-01
                :affectee (s5g / 国歌)
                :aspect performance)
            :aspect performance)
        :temporal (s5af / 后
            :op1 (s5d / 当选-01
                :ARG0 s5p
                :ARG1 (s5w / 委员
                    :mod (s5o / political-organization
                        :name (s5on / name :op1 "全国" :op2 "政协")))
                :temporal (s5dt / date-entity :year 2008)
                :aspect performance))
        :duration (s5q / temporal-quantity :quant 10 :unit (s5u / 年))
        :mod (s5m1 / 连续)
        :mod (s5m2 / 都)
        :place (s5hu / 上
            :op1 (s5hy / 会议
                :mod (s5o2 / political-organization
                    :name (s5o2n / name :op1 "全国" :op2 "政协"))))
        :aspect habitual)
    :op2 (s5c / 成为-01
        :ARG0 s5p
        :ARG1 (s5r / 人
            :ARG0-of (s5j / 建议-01
                :ARG1 (s5l2 / 立法-01
                    :affectee s5g
                    :aspect performance)
                :aspect state)
            :mod (s5zy / 主要))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6dt / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6cn / name :op1 "日照")
            :place (s6pv / province
                :name (s6pn / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6c2 / city
            :name (s6c2n / name :op1 "高密"))
        :aspect process)
    :op3 (s6x / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6ct / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 参加-01
        :ARG0 (s7p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s7d / 队
            :mod (s7d1 / 学校)
            :mod (s7d2 / 宣传))
        :temporal (s7s / 时
            :op1 (s7nj / 年级
                :ord (s7nj2 / and
                    :op1 (s7o1 / ordinal-entity :value 3)
                    :op2 (s7o2 / ordinal-entity :value 4))
                :mod (s7xx / 小学)))
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG0 s7p
        :ARG1 (s7z / 自学-01
            :ARG0 s7p
            :ARG1 (s7y / 乐器
                :mod (s7ym / 民族)
                :example (s7e / and
                    :op1 (s7e1 / 竹笛)
                    :op2 (s7e2 / 口琴)
                    :op3 (s7e3 / 二胡)
                    :op4 (s7e4 / 等)))
            :aspect activity)
        :aspect performance)
    :op3 (s7y2 / 演奏-01
        :ARG0 s7p
        :ARG1 (s7f / and
            :op1 (s7f1 / 语录歌)
            :op2 (s7f2 / 片段
                :mod (s7f3 / 样板戏)))
        :instrument (s7i / 乐器
            :quant (s7q / 一些))
        :temporal (s7dg / 当时)
        :mod (s7yj / 已经)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8w / 为主-01
        :ARG0 (s8x / and
            :op1 (s8x1 / 学习-01
                :ARG0 (s8p / individual-person
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s8m / 音乐)
                :aspect process)
            :op2 (s8x2 / 了解-01
                :ARG0 s8p
                :ARG1 s8m
                :aspect process))
        :ARG1 (s8s / 摸索
            :possessor (s8z / 自己))
        :temporal (s8y / 幼年)
        :aspect state)
    :op2 (s8t / 尽显-00
        :ARG1 (s8tf / 天赋
            :mod s8m
            :possessor s8p)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-00
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9q / temporal-quantity :quant 13 :unit (s9u / 岁)))
        :ARG1 (s9nl / 年龄)
        :temporal (s9d / 底
            :part-of (s9dt / date-entity :year 1968))
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9p
        :purpose (s9c / 参加-01
            :ARG0 s9p
            :ARG1 (s9g / 工程兵)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s10a / and
            :op1 (s10a1 / 体检)
            :op2 (s10a2 / 政审))
        :mod (s10m / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 s10p
        :polarity -
        :cause (s10k / 满-02
            :ARG0 s10p
            :ARG1 (s10y / 要求
                :mod (s10y2 / 年龄))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11q / 前往-01
        :ARG0 (s11o / armed-organization
            :name (s11on / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11s / province
            :name (s11sn / name :op1 "山东"))
        :purpose (s11z / 招生-00
            :ARG0 s11o
            :aspect performance)
        :temporal (s11dt / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11g / city
            :name (s11gn / name :op1 "高密")
            :mod (s11zg / 整个))
        :ARG2 (s11m / 名额
            :quant 8
            :unit (s11u / 个))
        :mod (s11zy / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / 入选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "于海"))
        :polarity -
        :cause (s12d / 导致-01
            :ARG0 (s12k / 咳嗽)
            :ARG1 (s12h / have-91
                :ARG1 (s12f / 肺部)
                :ARG2 (s12g / 钙化点)
                :aspect state)
            :aspect performance)
        :aspect performance)
    :ARG2 (s12j / 接到-01
        :ARG0 s12p
        :ARG1 (s12t / 通知
            :topic (s12c / 体检-01
                :ARG0 s12p
                :mod (s12z / 再次)
                :aspect performance))
        :temporal (s12af / 后
            :op1 (s12tq / temporal-quantity :quant 数 :unit (s12u / 天)))
        :reason (s12e / 空缺-00
            :ARG1 (s12m / 名额
                :quant 1
                :unit (s12u2 / 个))
            :place (s12x / 临县)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 通过-03
        :ARG0 (s13p / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s13m / 满-02
                :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
                :polarity -
                :aspect state))
        :ARG1 (s13c / 体检)
        :mod (s13s / 顺利)
        :temporal (s13h / 后来)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13p
        :ARG1 (s13o / armed-organization
            :name (s13on / name :op1 "解放军" :op2 "军乐团"))
        :mod (s13g / 成功)
        :reason (s13j / 凭借-01
            :ARG0 s13p
            :ARG1 (s13e / and
                :op1 (s13e1 / 努力)
                :op2 (s13e2 / 天赋)))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14k / 开始-01
    :ARG0 (s14p / individual-person
        :name (s14n / name :op1 "于海"))
    :ARG1 (s14x / 学习-01
        :ARG0 s14p
        :ARG1 (s14m / 音乐)
        :manner (s14z / 正式)
        :aspect process)
    :mod (s14c / 才)
    :temporal (s14af / 后
        :op1 (s14r / 考入-01
            :ARG0 s14p
            :ARG1 (s14o / armed-organization
                :name (s14on / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :ARG0 (s15p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s15y / 乐器
        :mod (s15x / 西洋))
    :polarity -
    :mod (s15w / 完全)
    :temporal (s15b / 前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15h / 家乡
                :possessor s15p)
            :aspect performance))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16f / 分-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG2 (s16c / 吹奏-01
        :ARG0 s16p
        :ARG1 (s16d / 单簧管)
        :aspect performance)
    :temporal (s16af / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16o / armed-organization
                :name (s16on / name :op1 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17e / exist-91
        :ARG1 (s17x / 学员
            :part-of (s17o / armed-organization
                :name (s17on / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17t / 时间
            :ARG0-of (s17bz / 不足-01
                :ARG2 (s17q / temporal-quantity :quant 1 :unit (s17u / 小时))
                :aspect state)
            :mod (s17xx / 学习
                :mod (s17zy / 专业)))
        :frequency (s17f / 每天)
        :mod (s17zz / 只)
        :reason (s17c / 处于-00
            :ARG0 (s17dn / 当年)
            :ARG1 (s17sq / 时期
                :mod (s17wh / event
                    :name (s17whn / name :op1 "文化" :op2 "大革命")))
            :aspect state)
        :aspect state)
    :ARG2 (s17l / 利用-01
        :ARG0 (s17p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17s / 时间
            :mod (s17xi / 休息-01
                :ARG0 (s17br / 别人)
                :aspect activity))
        :purpose (s17a / and
            :op1 (s17ly / 练习-01
                :ARG0 s17p
                :ARG1 (s17d / 单簧管)
                :manner (s17tt / 偷偷)
                :aspect habitual)
            :op2 (s17xy / 学习-01
                :ARG0 s17p
                :ARG1 (s17a2 / and
                    :op1 (s17sc / 视唱练耳)
                    :op2 (s17ll / 理论
                        :mod (s17yy / 音乐)))
                :aspect habitual))
        :mod (s17ye / 也)
        :aspect habitual))

# ::snt 18
# sentence level graph:
(s18g / 掌握-01
    :ARG0 (s18p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s18y / 要领
        :mod (s18x / 乐器
            :mod (s18w / 西洋)))
    :reason (s18j / 凭借-01
        :ARG0 s18p
        :ARG1 (s18a / and
            :op1 (s18a1 / 勤奋)
            :op2 (s18a2 / 悟性))
        :aspect state)
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19t / 脱颖而出-01
        :ARG0 (s19p / individual-person
            :name (s19n / name :op1 "于海"))
        :place (s19k / 考核
            :temporal (s19z / 之后))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19p
        :ARG1 (s19s / 阶段
            :mod (s19x / 学习
                :mod (s19y / 院校))
            :mod (s19a / and
                :op1 (s19a1 / 正规)
                :op2 (s19a2 / 紧张)))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20r / 任-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20h / have-org-role-91
            :ARG1 s20p
            :ARG2 (s20o / armed-organization
                :name (s20on / name :op1 "解放军" :op2 "军乐团"))
            :ARG3 (s20c / consecutive
                :op1 (s20t1 / 演奏员)
                :op2 (s20t2 / 指挥)
                :op3 (s20t3 / 队长
                    :mod (s20t3m / 乐队))
                :op4 (s20t4 / 团长
                    :mod (s20t4m / 副))))
        :duration (s20bt / between
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :aspect state)
    :op2 (s20x / 出任-00
        :ARG0 s20p
        :ARG1 (s20h2 / have-org-role-91
            :ARG1 s20p
            :ARG2 (s20o2 / armed-organization
                :name (s20o2n / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
            :ARG3 (s20t5 / 团长))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20q / 担任-01
        :ARG0 s20p
        :ARG1 (s20t6 / 团长)
        :polarity -
        :mod (s20zz / 再)
        :temporal (s20js / 截至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21c / 创办-01
        :ARG0 (s21p / implicit-argument)
        :ARG1 (s21o / association
            :name (s21on / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :mod (s21z / 自)
        :temporal (s21dt / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21p
        :ARG2 (s21h / have-org-role-91
            :ARG1 s21p
            :ARG2 s21o
            :ARG3 (s21zx / 主席
                :ord (s21or / ordinal-entity :value 1 :unit (s21u / 任))))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22j / 举办-01
    :ARG0 (s22p / implicit-argument)
    :ARG1 (s22z / 展演
        :mod (s22t / 团队
            :mod (s22t1 / 管乐)
            :mod (s22t2 / 优秀)
            :mod (s22t3 / 非职业))
        :ord (s22or / ordinal-entity :value 1 :unit (s22u / 届))
        :place (s22c / country
            :name (s22cn / name :op1 "中国")))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23f / 放-00
        :ARG0 (s23p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s23j / 精力
            :quant (s23m / 更多))
        :ARG2 (s23b / and
            :op1 (s23b1 / 推广-01
                :ARG1 (s23g / 管乐)
                :aspect process)
            :op2 (s23b2 / 普及-01
                :ARG1 s23g
                :aspect process))
        :temporal (s23af / 后
            :op1 (s23dt / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23h / 举办-01
        :ARG0 s23p
        :ARG1 (s23k / 讲座
            :mod (s23k1 / 普及
                :mod (s23k2 / 音乐)))
        :place (s23g2 / 高校
            :mod (s23g3 / 各大))
        :mod (s23x / 先后)
        :aspect performance)
    :op3 (s23y / 演出-01
        :ARG0 s23p
        :place (s23c / and
            :op1 (s23c1 / 部队)
            :op2 (s23c2 / 学校)
            :op3 (s23c3 / 机关)
            :op4 (s23c4 / 厂矿))
        :manner (s23d / 带-00
            :ARG0 s23p
            :ARG1 (s23dd / 队)
            :aspect performance)
        :frequency (s23fr / 经常)
        :mod (s23hh / 还)
        :aspect habitual)
    :op4 (s23s / 受到-01
        :ARG0 s23p
        :ARG1 (s23hy / 欢迎
            :mod (s23rl / 热烈))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24d1 / 担任-01
        :ARG0 (s24p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s24h1 / have-org-role-91
            :ARG1 s24p
            :ARG2 (s24o1 / organization
                :name (s24o1n / name :op1 "解放军" :op2 "艺术" :op3 "系列"))
            :ARG3 (s24t1 / and
                :op1 (s24t11 / 执委
                    :mod (s24t12 / 评审
                        :mod (s24t13 / 资格)))
                :op2 (s24t14 / 主任
                    :mod (s24t15 / 副))))
        :mod (s24hh / 还)
        :aspect state)
    :op2 (s24d2 / 担任-01
        :ARG0 s24p
        :ARG1 (s24h2 / have-org-role-91
            :ARG1 s24p
            :ARG2 (s24b / 比赛
                :mod (s24b1 / 音乐)
                :mod (s24b2 / 全国性)
                :quant (s24b3 / 许多))
            :ARG3 (s24t2 / 评委))
        :aspect habitual)
    :op3 (s24f / 赴-00
        :ARG0 s24p
        :ARG1 (s24g / 国外)
        :frequency (s24c / 多次)
        :purpose (s24d3 / 担任-01
            :ARG0 s24p
            :ARG1 (s24h3 / have-org-role-91
                :ARG1 s24p
                :ARG2 (s24b4 / 大赛
                    :mod (s24b5 / 管乐)
                    :mod (s24b6 / 国际))
                :ARG3 (s24t3 / 评委))
            :aspect habitual)
        :aspect habitual)
    :op4 (s24c2 / 聘-01
        :ARG0 (s24o2 / organization
            :name (s24o2n / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24h4 / have-org-role-91
            :ARG1 s24p
            :ARG2 (s24o3 / organization
                :name (s24o3n / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))
            :ARG3 (s24t4 / 常委))
        :temporal (s24dt / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25h / have-org-role-91
        :ARG1 (s25p / individual-person
            :name (s25n / name :op1 "于海"))
        :ARG2 (s25u / 大学
            :quant (s25q / at-least :op1 10)
            :unit (s25un / 所)
            :example (s25e / and
                :op1 (s25u1 / university
                    :name (s25u1n / name :op1 "北京" :op2 "大学"))
                :op2 (s25u2 / university
                    :name (s25u2n / name :op1 "中国" :op2 "人民" :op3 "大学"))
                :op3 (s25u3 / university
                    :name (s25u3n / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                :op4 (s25u4 / 等)))
        :ARG3 (s25t / 教授
            :mod (s25tm / 兼职))
        :mod (s25ye / 也)
        :aspect state)
    :op2 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (s25v / 活动
            :mod (s25vd / 大型)
            :example (s25ve / and
                :op1 (s25f1 / festival
                    :name (s25f1n / name :op1 "南昌" :op2 "国际" :op3 "军乐节"))
                :op2 (s25f2 / festival
                    :name (s25f2n / name :op1 "上海" :op2 "管乐节"))
                :op3 (s25f3 / event
                    :name (s25f3n / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
                :op4 (s25f4 / 等)))
        :aspect performance)
    :op3 (s25d / 担任-01
        :ARG0 s25p
        :ARG1 (s25h2 / have-org-role-91
            :ARG1 s25p
            :ARG3 (s25t2 / 总监
                :mod (s25t3 / 艺术)))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26d / 当选-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :mod (s26o / political-organization
                :name (s26on / name :op1 "全国" :op2 "政协"))
            :ord (s26or / ordinal-entity :value 11 :unit (s26u / 届)))
        :temporal (s26dt / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26p
        :ARG1 (s26g / 政界)
        :purpose (s26c / 参政-00
            :ARG0 s26p
            :aspect activity)
        :temporal (s26cv / 从此)
        :aspect performance)
    :op3 (s26l / 任-01
        :ARG0 s26p
        :mod (s26lj / 连)
        :temporal (s26dt2 / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s27ti / 提案-01
        :ARG1 (s27l / 立法-01
            :affectee (s27g / 国歌)
            :aspect performance)
        :aspect performance)
    :temporal (s27af / 后
        :op1 (s27d / 当选-01
            :ARG0 s27p
            :ARG1 (s27w / 委员
                :mod (s27o / political-organization
                    :name (s27on / name :op1 "全国" :op2 "政协")))
            :temporal (s27dt / date-entity :year 2008)
            :aspect performance))
    :duration (s27q / temporal-quantity :quant 10 :unit (s27u / 年))
    :mod (s27m1 / 连续)
    :mod (s27m2 / 都)
    :place (s27hu / 上
        :op1 (s27hy / 会议
            :mod (s27o2 / political-organization
                :name (s27o2n / name :op1 "全国" :op2 "政协"))))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28b / 表示-01
    :ARG0 (s28p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG0 (s28l / 乱象
            :quant (s28q / 一些)
            :topic (s28s / 使用-01
                :ARG1 (s28g / 国歌)
                :aspect process)
            :example (s28a / and
                :op1 (s28x1 / 改变-01
                    :ARG1 (s28a2 / and
                        :op1 (s28sd / 速度
                            :possessor s28g)
                        :op2 (s28qx / 情绪
                            :possessor s28g))
                    :mod (s28sy / 随意)
                    :aspect performance)
                :op2 (s28a3 / and
                    :op1 (s28x2 / 嬉笑-01
                        :aspect activity)
                    :op2 (s28x3 / 打闹-01
                        :aspect activity)
                    :temporal (s28s2 / 时
                        :op1 (s28x4 / 演唱-01
                            :ARG1 s28g
                            :aspect activity)))
                :op3 (s28x5 / 播放-01
                    :ARG1 s28g
                    :place (s28a4 / and
                        :op1 (s28h1 / 婚丧)
                        :op2 (s28h2 / 活动
                            :mod (s28h3 / 商业)))
                    :aspect performance)))
        :temporal (s28j / 近年来)
        :aspect performance)
    :place (s28hu / 上
        :op1 (s28hy / 会))
    :aspect state)

# ::snt 29
# sentence level graph:
(s29z / 作出-00
    :ARG0 (s29p / 人
        :quant (s29q / 一些))
    :ARG1 (s29x / 行为
        :mod (s29a / and
            :op1 (s29a1 / 不尊重)
            :op2 (s29a2 / 亵渎)
            :op3 (s29a3 / 侮辱
                :mod (s29a4 / 甚至)))
        :example (s29c / 篡改-01
            :ARG0 (s29p2 / 人
                :quant (s29q2 / 一些))
            :ARG1 (s29g / 国歌)
            :ARG2 (s29e / and
                :op1 (s29e1 / 二奶歌)
                :op2 (s29e2 / 炒股歌)
                :op3 (s29e3 / 等))
            :aspect performance))
    :affectee s29g
    :mod (s29h / 还)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30j / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30b / 变动
            :quant 几
            :unit (s30u / 次))
        :place (s30l / 历史)
        :aspect performance)
    :op2 (s30t / 统一-01
        :ARG1 (s30v / 版本
            :mod (s30y / 乐谱))
        :polarity -
        :aspect state)
    :op3 (s30e / exist-91
        :ARG1 (s30f / 方面
            :example (s30f1 / and
                :op1 (s30f2 / 速度
                    :mod (s30f3 / 唱奏))
                :op2 (s30f4 / 力度)
                :op3 (s30f5 / 等)))
        :ARG2 (s30s / 标准
            :mod (s30s2 / 统一))
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31k / 看到-01
        :ARG0 (s31p / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31x / 新闻
            :topic (s31f / 发现-01
                :ARG0 (s31m / 音乐家
                    :mod (s31ld / 老)
                    :age (s31q / temporal-quantity :quant 70 :unit (s31u / 岁)))
                :ARG1 (s31h / have-91
                    :ARG1 (s31v / 版本
                        :quant 1
                        :mod (s31v1 / 曲谱
                            :mod (s31g / 国歌))
                        :ARG1-of (s31y / 引用-01
                            :place (s31b / 报道
                                :mod (s31md / 媒体))
                            :aspect performance))
                    :ARG2 (s31e / 错误
                        :quant 几十
                        :unit (s31cu / 处))
                    :aspect state)
                :aspect performance))
        :temporal (s31d / date-entity :year 2017 :month 6)
        :temporal (s31s / 时
            :op1 (s31t / 提交-01
                :ARG1 (s31c / 草案
                    :mod (s31fa / law
                        :name (s31fn / name :op1 "国歌法")))
                :ARG2 (s31cw / 常委会
                    :part-of (s31rd / political-organization
                        :name (s31rn / name :op1 "全国" :op2 "人大")))
                :purpose (s31cs / 初审
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op2 (s31b2 / 表示-01
        :ARG0 s31p
        :ARG1 (s31bd / 应该-00
            :ARG1 (s31xz / 现象
                :mod (s31xz2 / 这些))
            :polarity -
            :degree intensifier
            :aspect state)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32b / 表示-01
    :ARG0 (s32p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s32c / 存在-01
        :ARG0 (s32y / 意识
            :mod (s32j / 教育)
            :topic (s32g / 国歌))
        :ARG1 (s32w / 问题)
        :temporal (s32d / 当时)
        :mod (s32e / 也)
        :aspect state)
    :temporal (s32s / 时
        :op1 (s32f / 发表-01
            :ARG0 s32p
            :ARG1 (s32wz / 文章)
            :place (s32n / newspaper
                :name (s32nn / name :op1 "中国" :op2 "艺术" :op3 "报"))
            :aspect performance))
    :mod (s32h / 还)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33r / 认为-01
    :ARG0 (s33p / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33a / and
        :op1 (s33i / identity-91
            :ARG1 (s33g / 国歌)
            :ARG2 (s33b / and
                :op1 (s33s1 / 声音
                    :ord (s33or / ordinal-entity :value 1)
                    :possessor (s33c1 / 国家))
                :op2 (s33s2 / 标志
                    :mod (s33s3 / 声音
                        :possessor (s33c2 / 国家))))
            :aspect state)
        :op2 (s33d / 受到-01
            :ARG0 s33g
            :ARG1 (s33bh / 保护-01
                :ARG0 (s33f / 法律)
                :ARG1 s33g
                :aspect state)
            :aspect state)
        :op3 (s33l / 保护-01
            :ARG1 s33g
            :manner (s33l2 / 立法-01
                :aspect performance)
            :aspect performance))
    :reason (s33t / thing
        :refer-person 3rd
        :refer-number singular)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34h / 希望-01
    :ARG0 (s34p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s34f / 反映-02
        :ARG1 (s34a / and
            :op1 (s34a1 / 精神
                :mod (s34a2 / 民族))
            :op2 (s34a3 / 情结
                :mod (s34a4 / 主义
                    :mod (s34a5 / 爱国)))
            :op3 (s34a6 / 故事
                :mod (s34a7 / 中国))
            :ARG1-of (s34s / 渗透-01
                :place (s34g / 国歌)
                :aspect state))
        :manner (s34l / 立法-01
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35t / 通过-01
    :ARG0 (s35h / 会议
        :ord (s35or / ordinal-entity :value 3 :unit (s35u / 次))
        :mod (s35q / 全体)
        :part-of (s35h2 / 会议
            :ord (s35or2 / ordinal-entity :value 29 :unit (s35u2 / 次))
            :part-of (s35o / political-organization
                :name (s35on / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")
                :ord (s35or3 / ordinal-entity :value 12 :unit (s35u3 / 届)))))
    :ARG1 (s35l / law
        :name (s35ln / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :manner (s35b / 表决-01
        :aspect performance)
    :temporal (s35dt / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36p / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36g / 感慨
        :ARG1-of (s36i / identity-91
            :ARG2 (s36a / and
                :op1 (s36e1 / exist-91
                    :ARG1 (s36g1 / 国歌)
                    :ARG2 (s36s1 / 故事
                        :mod (s36c1 / 中国))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36g1
                    :ARG2 (s36s2 / 精神
                        :mod (s36c2 / 民族))
                    :aspect state)
                :op3 (s36h / 喝彩-01
                    :ARG0 s36p
                    :ARG1 (s36l / 立法-01
                        :affectee (s36g2 / 国歌
                            :possessor (s36w / 我们))
                        :mod (s36z / 终于)
                        :aspect performance)
                    :aspect performance))))
    :temporal (s36af / 后
        :op1 (s36b / 宣布-01
            :ARG1 (s36t / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36th / thing
        :refer-person 3rd
        :refer-number singular)
    :mod (s36ye / 也)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37h / 呼吁-02
    :ARG0 (s37p / individual-person
        :name (s37n / name :op1 "于海"))
    :ARG1 (s37x / 喜欢-01
        :ARG0 (s37k / 孩子
            :quant (s37q / 更多))
        :ARG1 (s37y / 艺术
            :mod (s37g / 管乐))
        :aspect state)
    :place (s37hu / 上
        :op1 (s37hy / 会))
    :mod (s37ye / 也)
    :mod (s37c / 曾)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38p1 / 评选-01
        :ARG1 (s38q / 青年
            :mod (s38q1 / 杰出)
            :mod (s38q2 / 十大)
            :place (s38c / city
                :name (s38cn / name :op1 "北京"))
            :ord (s38or / ordinal-entity :value 4 :unit (s38u / 届)))
        :ARG2 (s38p / individual-person
            :name (s38n / name :op1 "于海"))
        :temporal (s38dt / date-entity :year 2000)
        :aspect performance)
    :op2 (s38p2 / 评选-01
        :ARG0 (s38z / newspaper
            :name (s38zn / name :op1 "音乐" :op2 "周报"))
        :ARG1 (s38r / 人物
            :mod (s38r1 / 年度)
            :mod (s38r2 / 音乐)
            :mod (s38r3 / 中国)
            :temporal (s38dt2 / date-entity :year 2009))
        :ARG2 s38p
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39s / 授予-01
    :ARG0 (s39o / organization
        :name (s39on / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39a / and
        :op1 (s39a1 / 名师
            :mod (s39d / 德艺双馨))
        :op2 (s39a2 / 名家
            :mod s39d))
    :ARG2 (s39p / implicit-argument)
    :temporal (s39dt / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40p / 评价-01
        :ARG0 (s40n / newspaper
            :name (s40nn / name :op1 "解放军报")
            :ARG1-of (s40c / 出版-01
                :temporal (s40dt / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40y / individual-person
            :name (s40yn / name :op1 "于海"))
        :manner (s40t / 题
            :mod (s40t1 / 指挥
                :mod (s40t2 / 青年
                    :ord (s40or / ordinal-entity :value 1)
                    :place (s40t3 / 军中))))
        :mod (s40z / 曾)
        :aspect performance)
    :op2 (s40s / 称-00
        :ARG0 s40n
        :ARG1 s40y
        :ARG2 (s40q / and
            :op1 (s40h1 / have-mod-91
                :ARG1 (s40d / 动作
                    :mod (s40d2 / 指挥))
                :ARG2 (s40a2 / and
                    :op1 (s40m1 / 朴实)
                    :op2 (s40m2 / 大方)
                    :op3 (s40m3 / 严谨
                        :degree intensifier))
                :aspect state)
            :op2 (s40e1 / exist-91
                :ARG1 (s40r / 柔)
                :ARG2 (s40g / 刚)
                :aspect state)
            :op3 (s40e2 / exist-91
                :ARG1 s40g
                :ARG2 s40r
                :aspect state)
            :op4 (s40x / 闪烁-01
                :ARG0 (s40hl / and
                    :op1 (s40hl1 / 活力
                        :mod (s40sm / 生命))
                    :op2 (s40hl2 / 光彩
                        :mod s40sm))
                :place (s40zj / 之间
                    :op1 (s40pl / and
                        :op1 (s40dd / 点)
                        :op2 (s40xx / 线)
                        :ARG1-of (s40yx / 运行-01
                            :ARG0 (s40bg / 指挥棒
                                :possessor s40y)
                            :aspect process)))
                :aspect state))
        :aspect state)
    :op3 (s40v / 誉为-00
        :ARG0 (s40l / 乐评界)
        :ARG1 s40y
        :ARG2 (s40jz / 指挥家
            :mod (s40jl / 军旅)
            :ARG0-of (s40j / 具有-01
                :ARG1 (s40jr / and
                    :op1 (s40jr1 / 人气)
                    :op2 (s40jr2 / 影响力))
                :degree (s40ms / 最)
                :aspect state)
            :place (s40gn / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k)
               (s1k :overlap s1b)
               (s1dt :overlap s1k)
               (document-creation-time :before s2r)
               (s2d1 :overlap s2r)
               (document-creation-time :overlap s2r2)
               (document-creation-time :overlap s3h1)
               (s3h1 :overlap s3h2)
               (s3h2 :overlap s3h3)
               (s3h3 :overlap s3h4)
               (s3h4 :overlap s3e)
               (s3e :overlap s3g)
               (document-creation-time :before s4k)
               (s4k :overlap s4d)
               (s4d :overlap s4y)
               (document-creation-time :before s5t)
               (s5t :after s5d)
               (s5dt :overlap s5d)
               (s5t :overlap s5c)
               (s5c :overlap s5j)
               (s5ti :overlap s5t)
               (document-creation-time :before s6b)
               (s6dt :overlap s6b)
               (s6b :before s6g)
               (s6g :overlap s6x)
               (document-creation-time :before s7c)
               (s7c :before s7k)
               (s7k :overlap s7z)
               (s7k :overlap s7y2)
               (document-creation-time :before s8w)
               (s8w :overlap s8x1)
               (s8w :overlap s8x2)
               (s8w :before s8t)
               (document-creation-time :before s9x)
               (s9dt :overlap s9x)
               (s9x :before s9b)
               (s9b :overlap s9c)
               (document-creation-time :before s10t)
               (s10t :overlap s10l)
               (s10l :overlap s10k)
               (document-creation-time :before s11q)
               (s11dt :overlap s11q)
               (s11q :overlap s11z)
               (s11q :overlap s11e)
               (document-creation-time :before s12r)
               (s12r :overlap s12d)
               (s12d :overlap s12h)
               (s12r :before s12j)
               (s12j :after s12e)
               (s12j :overlap s12c)
               (document-creation-time :before s13t)
               (s13t :before s13k)
               (s13k :overlap s13j)
               (s13t :overlap s13m)
               (document-creation-time :before s14k)
               (s14r :before s14k)
               (s14k :overlap s14x)
               (document-creation-time :before s15j)
               (s15l :after s15j)
               (document-creation-time :before s16f)
               (s16j :before s16f)
               (s16f :overlap s16c)
               (document-creation-time :before s17e)
               (s17e :overlap s17c)
               (s17e :overlap s17bz)
               (s17e :overlap s17l)
               (s17l :overlap s17ly)
               (s17l :overlap s17xy)
               (s17l :overlap s17xi)
               (document-creation-time :before s18g)
               (s18g :overlap s18j)
               (document-creation-time :before s19t)
               (s19t :before s19j)
               (document-creation-time :before s20r)
               (s20r :before s20x)
               (s20d3 :overlap s20x)
               (s20x :before s20q)
               (s20d4 :overlap s20q)
               (document-creation-time :before s21c)
               (s21dt :overlap s21c)
               (s21c :before s21t)
               (document-creation-time :before s22j)
               (s21c :before s22j)
               (document-creation-time :before s23f)
               (s23dt :before s23f)
               (s23f :overlap s23b1)
               (s23f :overlap s23b2)
               (s23f :overlap s23h)
               (s23f :overlap s23y)
               (s23f :overlap s23s)
               (document-creation-time :before s24d1)
               (s24d1 :overlap s24d2)
               (s24d2 :overlap s24f)
               (s24f :overlap s24d3)
               (document-creation-time :before s24c2)
               (s24dt :overlap s24c2)
               (document-creation-time :overlap s25h)
               (document-creation-time :before s25c)
               (s25c :overlap s25d)
               (document-creation-time :before s26d)
               (s26dt :overlap s26d)
               (s26d :before s26j)
               (s26j :overlap s26c)
               (s26j :before s26l)
               (s26dt2 :overlap s26l)
               (document-creation-time :before s27t)
               (s27t :after s27d)
               (s27dt :overlap s27d)
               (s27ti :overlap s27t)
               (document-creation-time :before s28b)
               (s28b :overlap s28c)
               (s28c :overlap s28s)
               (s28c :overlap s28x1)
               (s28c :overlap s28x4)
               (s28c :overlap s28x2)
               (s28c :overlap s28x3)
               (s28c :overlap s28x5)
               (document-creation-time :before s29z)
               (s29z :overlap s29c)
               (document-creation-time :before s30j)
               (s30j :overlap s30t)
               (s30j :overlap s30e)
               (document-creation-time :before s31k)
               (s31d :overlap s31k)
               (s31k :overlap s31t)
               (s31k :after s31f)
               (s31f :overlap s31h)
               (s31f :after s31y)
               (s31k :before s31b2)
               (document-creation-time :before s32b)
               (s32b :overlap s32f)
               (s32b :overlap s32c)
               (document-creation-time :before s33r)
               (s33r :overlap s33i)
               (s33r :overlap s33d)
               (s33r :overlap s33l)
               (document-creation-time :before s34h)
               (s34h :overlap s34f)
               (s34f :overlap s34l)
               (s34f :overlap s34s)
               (document-creation-time :before s35t)
               (s35dt :overlap s35t)
               (s35t :overlap s35b)
               (document-creation-time :before s36x)
               (s36x :after s36b)
               (s36b :before s36t)
               (s36x :overlap s36e1)
               (s36x :overlap s36e2)
               (s36x :overlap s36h)
               (s36h :overlap s36l)
               (document-creation-time :before s37h)
               (s37h :overlap s37x)
               (document-creation-time :before s38p1)
               (s38dt :overlap s38p1)
               (document-creation-time :before s38p2)
               (s38dt2 :overlap s38p2)
               (document-creation-time :before s39s)
               (s39dt :overlap s39s)
               (document-creation-time :before s40p)
               (s40dt :overlap s40p)
               (s40p :overlap s40c)
               (s40p :overlap s40s)
               (s40s :overlap s40h1)
               (s40s :overlap s40e1)
               (s40s :overlap s40e2)
               (s40s :overlap s40x)
               (s40s :overlap s40yx)
               (s40p :before s40v)
               (s40v :overlap s40j))
    :modal ((root :modal author)
            (author :full-affirmative s1i1)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s2r)
            (author :full-affirmative s2r2)
            (author :full-affirmative s3h1)
            (author :full-affirmative s3h2)
            (author :full-affirmative s3h3)
            (author :full-affirmative s3h4)
            (author :full-affirmative s3e)
            (author :full-affirmative s3g)
            (author :full-affirmative s4k)
            (author :full-affirmative s4d)
            (author :full-affirmative s4y)
            (author :full-affirmative s5t)
            (author :full-affirmative s5ti)
            (author :full-affirmative s5l)
            (author :full-affirmative s5d)
            (author :full-affirmative s5c)
            (author :full-affirmative s5j)
            (author :full-affirmative s5l2)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7k)
            (author :full-affirmative s7z)
            (author :full-affirmative s7y2)
            (author :full-affirmative s8w)
            (author :full-affirmative s8x1)
            (author :full-affirmative s8x2)
            (author :full-affirmative s8t)
            (author :full-affirmative s9x)
            (author :full-affirmative s9b)
            (author :full-affirmative s9c)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-negative s10k)
            (author :full-affirmative s11q)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-negative s12r)
            (author :full-affirmative s12d)
            (author :full-affirmative s12h)
            (author :full-affirmative s12j)
            (author :full-affirmative s12c)
            (author :full-affirmative s12e)
            (author :full-negative s13m)
            (author :full-affirmative s13t)
            (author :full-affirmative s13k)
            (author :full-affirmative s13j)
            (author :full-affirmative s14k)
            (author :full-affirmative s14x)
            (author :full-affirmative s14r)
            (author :full-negative s15j)
            (author :full-affirmative s15l)
            (author :full-affirmative s16f)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17e)
            (author :full-affirmative s17bz)
            (author :full-affirmative s17c)
            (author :full-affirmative s17l)
            (author :full-affirmative s17xi)
            (author :full-affirmative s17ly)
            (author :full-affirmative s17xy)
            (author :full-affirmative s18g)
            (author :full-affirmative s18j)
            (author :full-affirmative s19t)
            (author :full-affirmative s19j)
            (author :full-affirmative s20r)
            (author :full-affirmative s20x)
            (author :full-negative s20q)
            (author :full-affirmative s21c)
            (author :full-affirmative s21t)
            (author :full-affirmative s22j)
            (author :full-affirmative s23f)
            (author :full-affirmative s23b1)
            (author :full-affirmative s23b2)
            (author :full-affirmative s23h)
            (author :full-affirmative s23y)
            (author :full-affirmative s23d)
            (author :full-affirmative s23s)
            (author :full-affirmative s24d1)
            (author :full-affirmative s24d2)
            (author :full-affirmative s24f)
            (author :full-affirmative s24d3)
            (author :full-affirmative s24c2)
            (author :full-affirmative s25h)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s26d)
            (author :full-affirmative s26j)
            (author :full-affirmative s26c)
            (author :full-affirmative s26l)
            (author :full-affirmative s27t)
            (author :full-affirmative s27ti)
            (author :full-affirmative s27l)
            (author :full-affirmative s27d)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28s)
            (author :full-affirmative s28x1)
            (author :full-affirmative s28x2)
            (author :full-affirmative s28x3)
            (author :full-affirmative s28x4)
            (author :full-affirmative s28x5)
            (author :full-affirmative s29z)
            (author :full-affirmative s29c)
            (author :full-affirmative s30j)
            (author :full-negative s30t)
            (author :full-negative s30e)
            (author :full-affirmative s31k)
            (author :full-affirmative s31f)
            (author :full-affirmative s31h)
            (author :full-affirmative s31y)
            (author :full-affirmative s31t)
            (author :full-affirmative s31b2)
            (author :full-negative s31bd)
            (author :full-affirmative s32b)
            (author :full-affirmative s32c)
            (author :full-affirmative s32f)
            (author :full-affirmative s33r)
            (author :full-affirmative s33i)
            (author :full-affirmative s33d)
            (author :full-affirmative s33bh)
            (author :full-affirmative s33l)
            (author :full-affirmative s33l2)
            (author :full-affirmative s34h)
            (author :full-affirmative s34f)
            (author :full-affirmative s34l)
            (author :full-affirmative s34s)
            (author :full-affirmative s35t)
            (author :full-affirmative s35b)
            (author :full-affirmative s36x)
            (author :full-affirmative s36e1)
            (author :full-affirmative s36e2)
            (author :full-affirmative s36h)
            (author :full-affirmative s36l)
            (author :full-affirmative s36b)
            (author :full-affirmative s36t)
            (author :full-affirmative s37h)
            (author :full-affirmative s37x)
            (author :full-affirmative s38p1)
            (author :full-affirmative s38p2)
            (author :full-affirmative s39s)
            (author :full-affirmative s40p)
            (author :full-affirmative s40c)
            (author :full-affirmative s40s)
            (author :full-affirmative s40h1)
            (author :full-affirmative s40e1)
            (author :full-affirmative s40e2)
            (author :full-affirmative s40x)
            (author :full-affirmative s40yx)
            (author :full-affirmative s40v)
            (author :full-affirmative s40j))
    :coref ((s1p :same-entity s2i)
            (s2i :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s9p)
            (s9p :same-entity s10p)
            (s10p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s19p)
            (s19p :same-entity s20p)
            (s20p :same-entity s21p)
            (s21p :same-entity s22p)
            (s22p :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s31p)
            (s31p :same-entity s32p)
            (s32p :same-entity s33p)
            (s33p :same-entity s34p)
            (s34p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s39p)
            (s39p :same-entity s40y)
            (s1o :same-entity s2o)
            (s2o :same-entity s11o)
            (s11o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s17o)
            (s17o :same-entity s20o)
            (s5o :same-entity s5o2)
            (s5o2 :same-entity s26o)
            (s26o :same-entity s27o)
            (s5g :same-entity s27g)
            (s27g :same-entity s28g)
            (s28g :same-entity s29g)
            (s29g :same-entity s30g)
            (s30g :same-entity s32g)
            (s32g :same-entity s33g)
            (s33g :same-entity s34g)
            (s34g :same-entity s36g1)
            (s5l :same-event s27l)
            (s5ti :same-event s27ti)
            (s5t :same-event s27t)
            (s5d :same-event s27d)
            (s1u1 :same-entity s25u3)
            (s1u2 :same-entity s25u1)
            (s3o1 :same-entity s5o)
            (s20o2 :same-entity s20o)
            (s21o :same-entity s3o4)
            (s5l2 :same-event s33l2)
            (s33l2 :same-event s34l)
            (s34l :same-event s36l)
            (s6c :same-entity s1c)
            (s2o :same-entity s20o)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1n2 / name :op1 "日照")
                :place (s1pr / province
                    :name (s1n3 / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1z / 指挥家
            :mod (s1j / 军旅)
            :place (s1g / country
                :name (s1n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1z2 / 指挥
            :mod (s1y / 一级
                :mod (s1gj / 国家)))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1x / 军衔
            :mod (s1sj / 少将
                :mod (s1lj / 陆军)))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1u / and
            :op1 (s1m / university
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1m2 / university
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1o / armed-organization
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2x / implicit-argument)
        :ARG1 (s2h / have-org-role-91
            :ARG1 s2x
            :ARG2 (s2o / armed-organization
                :name (s2n / name :op1 "解放军" :op2 "军乐团"))
            :ARG3 (s2l / and
                :op1 (s2t1 / 演奏员)
                :op2 (s2t2 / 指挥)
                :op3 (s2t3 / 队长
                    :mod (s2m / 乐队))
                :op4 (s2t4 / 团长
                    :mod (s2f / 副))
                :op5 (s2t5 / 团长))
            :aspect state)
        :duration (s2b / between
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2r2 / 任-01
        :ARG0 s2x
        :ARG1 (s2h2 / have-org-role-91
            :ARG1 s2x
            :ARG2 s2o
            :ARG3 (s2t6 / 总监
                :mod (s2m2 / 音乐))
            :aspect state)
        :temporal (s2w / 现)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h1 / have-org-role-91
        :ARG1 (s3p / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s3o1 / political-organization
            :name (s3n1 / name :op1 "全国" :op2 "政协"))
        :ARG3 (s3t1 / 委员
            :ord (s3oa / and
                :op1 (s3o11 / ordinal-entity :value 11 :unit (s3u1 / 届))
                :op2 (s3o12 / ordinal-entity :value 12 :unit (s3u2 / 届))))
        :mod (s3m / 同时)
        :aspect state)
    :op2 (s3h2 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o2 / organization
            :name (s3n2 / name :op1 "全国" :op2 "文联"))
        :ARG3 (s3t2 / 委员)
        :aspect state)
    :op3 (s3h3 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o3 / association
            :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))
        :ARG3 (s3t3 / 主席)
        :aspect state)
    :op4 (s3h4 / have-org-role-91
        :ARG1 s3p
        :ARG2 (s3o4 / organization
            :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))
        :ARG3 (s3t4 / 理事)
        :aspect state)
    :op5 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3z / 政府)
            :mod (s3te / 特殊)
            :ARG1-of (s3d / 颁发-01
                :ARG0 (s3g / 国务院)
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG0 (s4p / individual-person
        :name (s4n / name :op1 "于海"))
    :cause (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥
            :mod (s4y / 演奏-01
                :ARG1 (s4g / 国歌)
                :place (s4h / 活动
                    :mod (s4q / 庆典
                        :mod (s4zd / 重大)
                        :mod (s4gj / 国家)))
                :aspect performance))
        :frequency (s4c / 多次)
        :mod (s4ce / 曾)
        :aspect habitual)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s5ti / 提案-01
            :ARG1 (s5l / 立法-01
                :affectee (s5g / 国歌)
                :aspect performance)
            :aspect performance)
        :temporal (s5h / 后
            :op1 (s5d / 当选-01
                :ARG0 s5p
                :ARG1 (s5ho / have-org-role-91
                    :ARG1 s5p
                    :ARG2 (s5o / political-organization
                        :name (s5n / name :op1 "全国" :op2 "政协"))
                    :ARG3 (s5w / 委员)
                    :aspect state)
                :temporal (s5da / date-entity :year 2008)
                :aspect performance))
        :duration (s5du / temporal-quantity :quant 10 :unit (s5u / 年))
        :mod (s5lx / 连续)
        :mod (s5do / 都)
        :place (s5s / 上
            :op1 (s5hy / 会议
                :mod (s5o2 / political-organization
                    :name (s5n2 / name :op1 "全国" :op2 "政协"))))
        :aspect habitual)
    :op2 (s5c / 成为-01
        :ARG0 s5p
        :ARG1 (s5r / 人
            :ARG0-of (s5j / 建议-01
                :ARG1 (s5l2 / 立法-01
                    :affectee (s5g2 / 国歌)
                    :aspect performance)
                :aspect performance)
            :mod (s5zy / 主要))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6n2 / name :op1 "日照")
            :place (s6pr / province
                :name (s6n3 / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6gm / city
            :name (s6n4 / name :op1 "高密"))
        :aspect process)
    :op3 (s6x / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6t / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7c / 参加-01
        :ARG0 (s7p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s7x / 宣传队
            :mod (s7xx / 学校))
        :temporal (s7t / 时
            :op1 (s7n / 年级
                :op1 (s7an / and
                    :op1 (s7e1 / 三)
                    :op2 (s7e2 / 四))
                :place (s7xs / 小学)))
        :aspect performance)
    :op2 (s7z / 自学-01
        :ARG0 s7p
        :ARG1 (s7l / and
            :op1 (s7l1 / 竹笛)
            :op2 (s7l2 / 口琴)
            :op3 (s7l3 / 二胡)
            :op4 (s7l4 / 等)
            :mod (s7mz / 民族))
        :mod (s7ks / 开始)
        :aspect performance)
    :op3 (s7y / 演奏-01
        :ARG0 s7p
        :ARG1 (s7g / and
            :op1 (s7g1 / 语录歌)
            :op2 (s7g2 / 片段
                :mod (s7g3 / 样板戏)))
        :instrument (s7ya / 乐器
            :quant (s7q / 一些))
        :temporal (s7dd / 当时)
        :mod (s7yj / 已经)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8w / 为主-01
        :ARG0 (s8c / and
            :op1 (s8x / 学习-01
                :ARG0 (s8p / individual-person :refer-person 3rd :refer-number singular)
                :ARG1 (s8y / 音乐)
                :aspect activity)
            :op2 (s8l / 了解
                :ARG0 s8p
                :ARG1 s8y))
        :ARG1 (s8m / 摸索
            :possessor s8p)
        :temporal (s8yn / 幼年)
        :mod (s8zy / 主要)
        :aspect state)
    :op2 (s8t / 尽显-00
        :ARG0 (s8tf / 天赋
            :mod (s8ym / 音乐)
            :possessor s8p)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-00
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9g / temporal-quantity :quant 13 :unit (s9u / 岁)))
        :ARG1 (s9nl / 年龄)
        :temporal (s9d / 底
            :part-of (s9da / date-entity :year 1968))
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9p
        :purpose (s9c / 参加-01
            :ARG0 s9p
            :ARG1 (s9gc / 工程兵)
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s10a / and
            :op1 (s10x1 / 体检)
            :op2 (s10x2 / 政审))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 s10p
        :polarity -
        :cause (s10m / 满-02
            :ARG0 s10p
            :ARG1 (s10y / 要求
                :mod (s10nl / 年龄))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11q / 前往-01
        :ARG0 (s11o / armed-organization
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11s / province
            :name (s11n2 / name :op1 "山东"))
        :purpose (s11z / 招生-00
            :ARG0 s11o
            :aspect performance)
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11g / 高密
            :mod (s11zg / 整个))
        :ARG2 (s11m / 名额
            :quant 8
            :unit (s11u / 个)
            :mod (s11zz / 只有))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / 入选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "于海"))
        :polarity -
        :cause (s12e / exist-91
            :ARG1 (s12f / 肺部)
            :ARG2 (s12g / 钙化点)
            :cause (s12k / 咳嗽)
            :aspect state)
        :aspect performance)
    :ARG2 (s12j / 接到-01
        :ARG0 s12p
        :ARG1 (s12t / 通知
            :purpose (s12x / 体检-00
                :ARG0 s12p
                :mod (s12z / 再次)
                :aspect performance))
        :temporal (s12h / 后
            :op1 (s12d / temporal-quantity :quant 数 :unit (s12u / 天)))
        :reason (s12l / 空缺-00
            :ARG1 (s12m / 名额
                :quant 1
                :unit (s12um / 个))
            :place (s12x2 / 临县)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 通过-03
        :ARG0 (s13p / individual-person :refer-person 3rd :refer-number singular
            :ARG0-of (s13m / 满-02
                :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
                :polarity -
                :aspect state))
        :ARG1 (s13x / 体检)
        :mod (s13s / 顺利)
        :temporal (s13h / 后来)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13p
        :ARG1 (s13o / armed-organization
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :reason (s13j / 凭借-01
            :ARG0 s13p
            :ARG1 (s13c / and
                :op1 (s13e / 努力)
                :op2 (s13f / 天赋))
            :aspect state)
        :mod (s13g / 成功)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14l / 学习-01
    :ARG0 (s14p / individual-person
        :name (s14n / name :op1 "于海"))
    :ARG1 (s14y / 音乐)
    :mod (s14c / 才)
    :mod (s14k / 开始)
    :manner (s14z / 正式)
    :temporal (s14h / 之后
        :op1 (s14r / 考入-01
            :ARG0 s14p
            :ARG1 (s14o / armed-organization
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect activity)

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :ARG0 (s15p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s15l / 乐器
        :mod (s15x / 西洋))
    :polarity -
    :mod (s15w / 完全)
    :temporal (s15h / 之前
        :op1 (s15k / 离开-01
            :ARG0 s15p
            :ARG1 (s15g / 家乡)
            :aspect performance))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16f / 分配-01
    :ARG0 (s16l / 老师)
    :ARG1 (s16p / individual-person :refer-person 3rd :refer-number singular)
    :ARG2 (s16c / 吹奏-00
        :ARG0 s16p
        :ARG1 (s16d / 单簧管)
        :aspect performance)
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16o / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17e / exist-91
        :ARG1 (s17x / 学员
            :mod (s17o / 军乐团))
        :ARG2 (s17t / 时间
            :ARG0-of (s17bz / 不足-01
                :ARG2 (s17q / temporal-quantity :quant 1 :unit (s17u / 小时))
                :aspect state)
            :mod (s17s / 学习
                :mod (s17zy / 专业)))
        :frequency (s17m / 每天)
        :reason (s17c / 处于-00
            :ARG1 (s17sq / 时期
                :mod (s17wh / event
                    :name (s17n / name :op1 "文化" :op2 "大革命")))
            :temporal (s17dn / 当年)
            :aspect state)
        :aspect state)
    :ARG2 (s17a / and
        :op1 (s17l / 练习-01
            :ARG0 (s17p / individual-person :refer-person 3rd :refer-number singular)
            :ARG1 (s17d / 单簧管)
            :manner (s17tt / 偷偷)
            :aspect habitual)
        :op2 (s17x2 / 学习-01
            :ARG0 s17p
            :ARG1 (s17c2 / and
                :op1 (s17s1 / 视唱练耳)
                :op2 (s17s2 / 理论
                    :mod (s17y / 音乐)))
            :aspect habitual)
        :manner (s17li / 利用-01
            :ARG0 s17p
            :ARG1 (s17sj / 时间
                :mod (s17xx / 休息-01
                    :ARG0 (s17br / 别人)
                    :aspect activity))
            :aspect habitual)
        :mod (s17ye / 也)))

# ::snt 18
# sentence level graph:
(s18z / 掌握-01
    :ARG0 (s18p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领
        :mod (s18l / 乐器
            :mod (s18x / 西洋)))
    :reason (s18j / 凭借-01
        :ARG0 s18p
        :ARG1 (s18c / and
            :op1 (s18q / 勤奋)
            :op2 (s18w / 悟性))
        :aspect state)
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19t / 脱颖而出-00
        :ARG0 (s19p / individual-person
            :name (s19n / name :op1 "于海"))
        :place (s19k / 考核
            :temporal (s19h / 之后))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19p
        :ARG1 (s19s / 阶段
            :mod (s19x / 学习
                :mod (s19y / 院校))
            :mod (s19c / and
                :op1 (s19z / 正规)
                :op2 (s19jz / 紧张)))
        :temporal (s19h2 / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20r / 任-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20h / have-org-role-91
            :ARG1 s20p
            :ARG2 (s20o / armed-organization
                :name (s20n2 / name :op1 "解放军" :op2 "军乐团"))
            :ARG3 (s20c / consecutive
                :op1 (s20t1 / 演奏员)
                :op2 (s20t2 / 指挥)
                :op3 (s20t3 / 队长
                    :mod (s20m / 乐队))
                :op4 (s20t4 / 团长
                    :mod (s20f / 副)))
            :aspect state)
        :duration (s20b / between
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :aspect state)
    :op2 (s20c2 / 出任-01
        :ARG0 s20p
        :ARG1 (s20h2 / have-org-role-91
            :ARG1 s20p
            :ARG2 (s20o2 / armed-organization
                :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
            :ARG3 (s20t5 / 团长)
            :aspect state)
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20d / 担任-01
        :ARG0 s20p
        :ARG1 (s20t6 / 团长)
        :polarity -
        :mod (s20z / 再)
        :temporal (s20j / 截至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21c / 创办-01
        :ARG0 (s21p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s21o / association
            :name (s21n / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :mod (s21z / 自)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21p
        :ARG2 (s21h / have-org-role-91
            :ARG1 s21p
            :ARG2 s21o
            :ARG3 (s21x / 主席
                :mod (s21s / 首任))
            :aspect state)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22j / 举办-01
    :ARG0 (s22p / implicit-argument)
    :ARG1 (s22e / event
        :name (s22n / name :op1 "中国" :op2 "非职业" :op3 "优秀" :op4 "管乐" :op5 "团队" :op6 "展演")
        :ord (s22o / ordinal-entity :value 1 :unit (s22u / 届)))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23f / 放到-00
        :ARG0 (s23p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力
            :mod (s23g / 更多))
        :ARG2 (s23c / and
            :op1 (s23t / 推广
                :ARG1 (s23gy / 管乐))
            :op2 (s23pj / 普及
                :ARG1 s23gy))
        :temporal (s23h / 后
            :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23b / 举办-01
        :ARG0 s23p
        :ARG1 (s23jz / 讲座
            :mod (s23pp / 普及
                :mod (s23y / 音乐)))
        :place (s23gx / 高校
            :mod (s23gd / 各大))
        :aspect habitual)
    :op3 (s23e / 演出-01
        :ARG0 s23p
        :manner (s23dd / 带-01
            :ARG0 s23p
            :ARG1 (s23dw / 队)
            :aspect habitual)
        :place (s23pl / and
            :op1 (s23bd / 部队)
            :op2 (s23xx / 学校)
            :op3 (s23jg / 机关)
            :op4 (s23cx / 厂矿)
            :mod (s23qg / 全国各地))
        :frequency (s23jc / 经常)
        :aspect habitual)
    :op4 (s23s / 受到-01
        :ARG0 s23p
        :ARG1 (s23hy / 欢迎
            :mod (s23rl / 热烈))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24d / 担任-01
        :ARG0 (s24p / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s24h / have-org-role-91
            :ARG1 s24p
            :ARG2 (s24o / 评审
                :mod (s24z / 资格)
                :mod (s24x / 系列
                    :mod (s24y / 艺术
                        :mod (s24j / 解放军))
                    :mod (s24zy / 音乐专业)))
            :ARG3 (s24c / and
                :op1 (s24t1 / 执委)
                :op2 (s24t2 / 主任
                    :mod (s24f / 副)))
            :aspect state)
        :mod (s24h2 / 还)
        :aspect state)
    :op2 (s24d2 / 担任-01
        :ARG0 s24p
        :ARG1 (s24pw / 评委
            :mod (s24bs / 比赛
                :quant (s24xd / 许多)
                :mod (s24qgx / 全国性)
                :mod (s24ym / 音乐)))
        :aspect state)
    :op3 (s24f2 / 赴-00
        :ARG0 s24p
        :ARG1 (s24gw / 国外)
        :purpose (s24d3 / 担任-01
            :ARG0 s24p
            :ARG1 (s24pw2 / 评委
                :mod (s24dsai / 大赛
                    :mod (s24gj / 国际)
                    :mod (s24gy / 管乐)))
            :aspect state)
        :frequency (s24dc / 多次)
        :aspect performance)
    :op4 (s24p2 / 聘-01
        :ARG0 (s24jy / organization
            :name (s24n / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24h3 / have-org-role-91
            :ARG1 s24p
            :ARG2 (s24w / 委员会
                :mod (s24yj / 教育
                    :mod (s24ys / 艺术))
                :mod (s24qg / 全国))
            :ARG3 (s24cw / 常委)
            :aspect state)
        :temporal (s24da / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25h / have-org-role-91
        :ARG1 (s25p / individual-person
            :name (s25n / name :op1 "于海"))
        :ARG2 (s25u / 大学
            :quant 十余
            :unit (s25us / 所)
            :example (s25l / and
                :op1 (s25u1 / university
                    :name (s25n1 / name :op1 "北京" :op2 "大学"))
                :op2 (s25u2 / university
                    :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                :op3 (s25u3 / university
                    :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                :op4 (s25u4 / 等)))
        :ARG3 (s25j / 教授
            :mod (s25jz / 兼职))
        :mod (s25ye / 也)
        :aspect state)
    :op2 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (s25hd / 活动
            :mod (s25dx / 大型)
            :example (s25l2 / and
                :op1 (s25f1 / festival
                    :name (s25n4 / name :op1 "南昌" :op2 "国际" :op3 "军乐节"))
                :op2 (s25f2 / festival
                    :name (s25n5 / name :op1 "上海" :op2 "管乐节"))
                :op3 (s25f3 / event
                    :name (s25n6 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))))
        :aspect performance)
    :op3 (s25d / 担任-01
        :ARG0 s25p
        :ARG1 (s25zj / 总监
            :mod (s25ys / 艺术))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26d / 当选-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26h / have-org-role-91
            :ARG1 s26p
            :ARG2 (s26o / political-organization
                :name (s26n2 / name :op1 "全国" :op2 "政协"))
            :ARG3 (s26w / 委员
                :ord (s26or / ordinal-entity :value 11 :unit (s26u / 届)))
            :aspect state)
        :temporal (s26da / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26p
        :ARG1 (s26zj / 政界)
        :purpose (s26c / 参政-00
            :ARG0 s26p
            :aspect activity)
        :temporal (s26cc / 从此)
        :aspect performance)
    :op3 (s26l / 连任-00
        :ARG0 s26p
        :temporal (s26d2 / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s27ti / 提案-01
        :ARG1 (s27l / 立法-01
            :affectee (s27g / 国歌)
            :aspect performance)
        :aspect performance)
    :temporal (s27h / 后
        :op1 (s27d / 当选-01
            :ARG0 s27p
            :ARG1 (s27ho / have-org-role-91
                :ARG1 s27p
                :ARG2 (s27o / political-organization
                    :name (s27n / name :op1 "全国" :op2 "政协"))
                :ARG3 (s27w / 委员)
                :aspect state)
            :temporal (s27da / date-entity :year 2008)
            :aspect performance))
    :duration (s27du / temporal-quantity :quant 10 :unit (s27u / 年))
    :mod (s27lx / 连续)
    :mod (s27do / 都)
    :place (s27s / 上
        :op1 (s27hy / 会议
            :mod (s27o2 / political-organization
                :name (s27n2 / name :op1 "全国" :op2 "政协"))))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28b / 表示-01
    :ARG0 (s28p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG1 (s28l / 乱象
            :quant (s28q / 一些)
            :mod (s28sy / 使用-01
                :ARG1 (s28g / 国歌)
                :aspect state)
            :example (s28a / and
                :op1 (s28gb / 改变-01
                    :ARG1 (s28ds / and
                        :op1 (s28sd / 速度)
                        :op2 (s28qx / 情绪)
                        :possessor s28g)
                    :manner (s28sy2 / 随意)
                    :aspect performance)
                :op2 (s28xn / and
                    :op1 (s28x1 / 嬉笑-00
                        :aspect activity)
                    :op2 (s28x2 / 打闹-00
                        :aspect activity)
                    :temporal (s28sh / 时
                        :op1 (s28yc / 演唱-01
                            :ARG1 s28g
                            :aspect activity)))
                :op3 (s28bf / 播放-01
                    :ARG1 s28g
                    :place (s28pl / and
                        :op1 (s28hs / 婚丧)
                        :op2 (s28hd / 活动
                            :mod (s28sye / 商业)))
                    :aspect activity)))
        :temporal (s28jn / 近年来)
        :aspect performance)
    :place (s28hu / 上
        :op1 (s28h / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29x / 作出-00
    :ARG0 (s29r / 人
        :quant (s29q / 一些))
    :ARG1 (s29h / 行为
        :mod (s29a / and
            :op1 (s29b1 / 不尊重)
            :op2 (s29b2 / 亵渎)
            :op3 (s29b3 / 侮辱)
            :mod (s29sz / 甚至)))
    :ARG2 (s29g / 国歌)
    :example (s29p / 篡改-01
        :ARG0 (s29r2 / 人
            :quant (s29q2 / 一些))
        :ARG1 s29g
        :ARG2 (s29l / and
            :op1 (s29e / 二奶歌)
            :op2 (s29c / 炒股歌)
            :op3 (s29d / 等))
        :aspect performance)
    :mod (s29h2 / 还有)
    :aspect habitual)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30j / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30b / 变动
            :quant 几
            :unit (s30u / 次))
        :place (s30ls / 历史)
        :aspect performance)
    :op2 (s30t / 统一-01
        :ARG1 (s30v / 版本
            :mod (s30y / 乐谱))
        :polarity -
        :aspect state)
    :op3 (s30e / exist-91
        :ARG1 (s30f / 方面
            :op1 (s30fc / and
                :op1 (s30sd / 速度
                    :mod (s30cz / 唱奏))
                :op2 (s30ld / 力度)
                :op3 (s30dn / 等)))
        :ARG2 (s30bz / 标准
            :mod (s30ty / 统一))
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31k / 看到-00
        :ARG0 (s31p / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31x / 新闻
            :topic (s31f / 发现-01
                :ARG0 (s31y / 音乐家
                    :quant 1
                    :unit (s31w / 位)
                    :mod (s31l / 老)
                    :age (s31sui / temporal-quantity :quant 70多 :unit (s31u / 岁)))
                :ARG1 (s31h / have-91
                    :ARG1 (s31bn / 版本
                        :quant 1
                        :unit (s31ge / 个)
                        :mod (s31qp / 曲谱
                            :mod (s31g / 国歌))
                        :ARG1-of (s31yy / 引用-01
                            :place (s31bd / 报道
                                :mod (s31mt / 媒体))
                            :aspect performance))
                    :ARG2 (s31cw / 错误
                        :quant 几十
                        :unit (s31ch / 处))
                    :aspect state)
                :aspect performance))
        :temporal (s31sh / 时
            :op1 (s31t / 提交-01
                :ARG1 (s31c / 草案
                    :mod (s31fl / law
                        :name (s31fn / name :op1 "国歌法")))
                :ARG2 (s31rd / political-organization
                    :name (s31rn / name :op1 "全国" :op2 "人大" :op3 "常委会"))
                :purpose (s31cs / 初审)
                :aspect performance))
        :aspect performance)
    :op2 (s31b / 表示-01
        :ARG0 s31p
        :ARG1 (s31ip / implicit-predicate
            :ARG1 (s31xz / 现象
                :mod (s31zx / 这些))
            :polarity -
            :mod (s31ta / 太)
            :aspect state)
        :temporal (s31d / date-entity :year 2017 :month 6)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32b / 表示-01
    :ARG0 (s32p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s32e / exist-91
        :ARG1 (s32y / 意识
            :mod (s32jy / 教育)
            :possessor (s32g / 国歌))
        :ARG2 (s32w / 问题)
        :temporal (s32dsh / 当时)
        :mod (s32ye / 也)
        :aspect state)
    :temporal (s32sh / 时
        :op1 (s32f / 发表-01
            :ARG0 s32p
            :ARG1 (s32wz / 文章)
            :place (s32bz / newspaper
                :name (s32n / name :op1 "中国" :op2 "艺术" :op3 "报"))
            :aspect performance))
    :mod (s32h / 还)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33r / 认为-01
    :ARG0 (s33p / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33l / 立法-01
        :purpose (s33b / 保护-01
            :ARG1 (s33g / 国歌)
            :aspect performance)
        :cause (s33a / and
            :op1 (s33i / identity-91
                :ARG1 s33g
                :ARG2 (s33c / and
                    :op1 (s33s1 / 声音
                        :ord (s33or / ordinal-entity :value 1)
                        :possessor (s33gj / 国家))
                    :op2 (s33s2 / 标志
                        :mod (s33s3 / 声音
                            :possessor s33gj)))
                :aspect state)
            :op2 (s33d / 受到-01
                :ARG0 s33g
                :ARG1 (s33bh / 保护-01
                    :ARG0 (s33f / 法律)
                    :ARG1 s33g
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :reason (s33w / thing :refer-person 3rd :refer-number singular)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34h / 希望-01
    :ARG0 (s34p / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s34f / 反映-02
        :ARG0 (s34l / 立法-01
            :aspect performance)
        :ARG1 (s34c / and
            :op1 (s34j / 精神
                :mod (s34mz / 民族))
            :op2 (s34q / 情结
                :mod (s34aq / 爱国主义))
            :op3 (s34g / 故事
                :mod (s34zg / 中国))
            :ARG1-of (s34s / 渗透-01
                :place (s34gg / 国歌)
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35t / 通过-01
    :ARG0 (s35h / 会议
        :ord (s35o1 / ordinal-entity :value 3 :unit (s35u1 / 次))
        :mod (s35q / 全体)
        :part-of (s35h2 / 会议
            :ord (s35o2 / ordinal-entity :value 29 :unit (s35u2 / 次))
            :part-of (s35o / political-organization
                :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")
                :ord (s35o3 / ordinal-entity :value 12 :unit (s35u3 / 届)))))
    :ARG1 (s35l / law
        :name (s35n2 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :manner (s35b / 表决-00
        :aspect performance)
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36p / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36g / 感慨
        :ARG1-of (s36i / identity-91
            :ARG2 (s36a / and
                :op1 (s36e1 / exist-91
                    :ARG1 (s36g1 / 国歌)
                    :ARG2 (s36z1 / 故事
                        :mod (s36zg / 中国))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36g1
                    :ARG2 (s36j / 精神
                        :mod (s36mz / 民族))
                    :aspect state)
                :op3 (s36h / 喝彩-00
                    :ARG0 (s36im / implicit-argument)
                    :ARG1 (s36l / 立法-01
                        :affectee (s36g2 / 国歌
                            :possessor (s36w / 我们))
                        :mod (s36zz / 终于)
                        :aspect performance)
                    :aspect performance))))
    :temporal (s36sh / 后
        :op1 (s36b / 宣布-01
            :ARG1 (s36t / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36th / thing :refer-person 3rd :refer-number singular)
    :mod (s36ye / 也)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37h / 呼吁-02
    :ARG0 (s37p / individual-person
        :name (s37n / name :op1 "于海"))
    :ARG1 (s37x / 喜欢-01
        :ARG0 (s37k / 孩子
            :quant (s37g / 更多))
        :ARG1 (s37y / 艺术
            :mod (s37gy / 管乐))
        :aspect state)
    :place (s37hu / 上
        :op1 (s37hy / 会))
    :mod (s37ye / 也)
    :mod (s37ce / 曾)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38h / 获评-00
        :ARG0 (s38p / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG1 (s38q / 青年
            :ord (s38o / ordinal-entity :value 4 :unit (s38u / 届))
            :mod (s38j / 杰出)
            :quant (s38s / 十大)
            :place (s38bj / city
                :name (s38n2 / name :op1 "北京")))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38x / 评选-01
        :ARG0 (s38z / newspaper
            :name (s38n3 / name :op1 "音乐" :op2 "周报"))
        :ARG1 (s38r / 人物
            :mod (s38nd / 年度)
            :mod (s38ym / 音乐)
            :mod (s38zg / 中国)
            :temporal (s38d2 / date-entity :year 2009))
        :ARG2 s38p
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39s / 授予-01
    :ARG0 (s39o / organization
        :name (s39n / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39m / and
        :op1 (s39m1 / 名师)
        :op2 (s39m2 / 名家)
        :mod (s39d / 德艺双馨))
    :ARG2 (s39p / implicit-argument)
    :temporal (s39da / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40p / 评价-01
        :ARG0 (s40z / newspaper
            :name (s40n / name :op1 "解放军报")
            :ARG1-of (s40c / 出版-01
                :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40y / individual-person
            :name (s40n2 / name :op1 "于海"))
        :manner (s40t / 题
            :name (s40n3 / name :op1 "军中" :op2 "第一" :op3 "青年" :op4 "指挥"))
        :mod (s40ce / 曾)
        :aspect performance)
    :op2 (s40ch / 称-02
        :ARG0 s40z
        :ARG1 (s40b / and
            :op1 (s40dz / 动作
                :mod (s40zh / 指挥)
                :mod (s40bb / and
                    :op1 (s40k1 / 朴实)
                    :op2 (s40k2 / 大方)
                    :op3 (s40k3 / 适度)
                    :op4 (s40k4 / 严谨)))
            :op2 (s40e1 / exist-91
                :ARG1 (s40r / 柔)
                :ARG2 (s40g / 刚)
                :aspect state)
            :op3 (s40e2 / exist-91
                :ARG1 s40g
                :ARG2 s40r
                :aspect state)
            :op4 (s40sh / 闪烁-01
                :ARG0 (s40hl / and
                    :op1 (s40hli / 活力
                        :mod (s40sm / 生命))
                    :op2 (s40gc / 光彩))
                :place (s40zj / 之间
                    :op1 (s40pl / and
                        :op1 (s40di / 点)
                        :op2 (s40xi / 线)
                        :ARG1-of (s40yx / 运行-01
                            :ARG0 (s40bg / 指挥棒
                                :possessor (s40ta / individual-person :refer-person 3rd :refer-number singular))
                            :aspect activity)))
                :aspect state))
        :aspect performance)
    :op3 (s40yw / 誉为-01
        :ARG0 (s40yp / 乐评界)
        :ARG1 s40y
        :ARG2 (s40zj2 / 指挥家
            :mod (s40jl / 军旅)
            :ARG0-of (s40jy / 具有-01
                :ARG1 (s40rq / and
                    :op1 (s40rq1 / 人气)
                    :op2 (s40yl / 影响力))
                :mod (s40zui / 最)
                :aspect state)
            :place (s40gn / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (document-creation-time :before s1k)
               (s1d :overlap s1k)
               (s1k :after s1b)
               (document-creation-time :before s2r)
               (s2d1 :overlap s2r)
               (document-creation-time :overlap s2r2)
               (s2r :before s2r2)
               (document-creation-time :overlap s3h1)
               (document-creation-time :overlap s3h2)
               (document-creation-time :overlap s3h3)
               (document-creation-time :overlap s3h4)
               (document-creation-time :overlap s3e)
               (s3e :after s3d)
               (document-creation-time :before s4d)
               (document-creation-time :overlap s4k)
               (s4d :overlap s4y)
               (document-creation-time :before s5t)
               (s5d :before s5t)
               (s5da :overlap s5d)
               (s5t :before s5c)
               (s5ti :overlap s5t)
               (document-creation-time :before s6b)
               (s6d :overlap s6b)
               (s6b :before s6g)
               (s6g :overlap s6x)
               (document-creation-time :before s7c)
               (s7c :before s7z)
               (s7z :before s7y)
               (document-creation-time :before s8w)
               (s8w :before s8t)
               (document-creation-time :before s9x)
               (s9da :overlap s9x)
               (s9x :before s9b)
               (s9b :overlap s9c)
               (document-creation-time :before s10t)
               (s10t :before s10l)
               (document-creation-time :before s11q)
               (s11d :overlap s11q)
               (s11q :overlap s11e)
               (s11q :overlap s11z)
               (document-creation-time :before s12r)
               (s12r :before s12j)
               (s12j :after s12e)
               (document-creation-time :before s13t)
               (s13t :before s13k)
               (s13k :overlap s13j)
               (document-creation-time :before s14l)
               (s14r :before s14l)
               (document-creation-time :before s15j)
               (s15k :before s15j)
               (document-creation-time :before s16f)
               (s16j :before s16f)
               (document-creation-time :overlap s17e)
               (s17e :overlap s17l)
               (s17l :overlap s17x2)
               (s17l :overlap s17li)
               (document-creation-time :before s18z)
               (s18j :overlap s18z)
               (document-creation-time :before s19t)
               (s19t :before s19j)
               (document-creation-time :before s20r)
               (s20d1 :overlap s20r)
               (s20r :before s20c2)
               (s20d3 :overlap s20c2)
               (s20c2 :before s20d)
               (s20d4 :overlap s20d)
               (document-creation-time :before s21c)
               (s21d :overlap s21c)
               (s21c :before s21t)
               (s21d :depends-on s22y)
               (document-creation-time :before s22j)
               (s22y :overlap s22j)
               (document-creation-time :before s23f)
               (s23d :overlap s23f)
               (s23f :before s23b)
               (s23b :overlap s23e)
               (s23e :overlap s23s)
               (document-creation-time :before s24d)
               (s24d :overlap s24d2)
               (s24d2 :overlap s24f2)
               (s24f2 :overlap s24d3)
               (document-creation-time :before s24p2)
               (s24da :overlap s24p2)
               (document-creation-time :overlap s25h)
               (s25h :overlap s25c)
               (s25c :before s25d)
               (document-creation-time :before s26d)
               (s26da :overlap s26d)
               (s26d :before s26j)
               (s26j :before s26l)
               (s26d2 :overlap s26l)
               (document-creation-time :before s27t)
               (s27d :before s27t)
               (s27da :overlap s27d)
               (document-creation-time :before s28b)
               (s28b :after s28c)
               (s28c :overlap s28gb)
               (s28c :overlap s28bf)
               (document-creation-time :before s29x)
               (s29x :overlap s29p)
               (document-creation-time :before s30j)
               (s30j :overlap s30t)
               (s30t :overlap s30e)
               (document-creation-time :before s31k)
               (s31d :overlap s31k)
               (s31t :overlap s31k)
               (s31k :before s31b)
               (document-creation-time :before s32b)
               (s32f :overlap s32b)
               (document-creation-time :before s33r)
               (s33r :overlap s33l)
               (document-creation-time :before s34h)
               (s34h :before s34f)
               (document-creation-time :before s35t)
               (s35d :overlap s35t)
               (document-creation-time :before s36x)
               (s36b :before s36x)
               (s35t :before s36b)
               (document-creation-time :before s37h)
               (document-creation-time :before s38h)
               (s38d :overlap s38h)
               (document-creation-time :before s38x)
               (s38d2 :overlap s38x)
               (document-creation-time :before s39s)
               (s39da :overlap s39s)
               (document-creation-time :before s40p)
               (s40d :overlap s40p)
               (s40p :overlap s40ch)
               (s40p :overlap s40yw))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s2r)
            (author :full-affirmative s2r2)
            (author :full-affirmative s3h1)
            (author :full-affirmative s3h2)
            (author :full-affirmative s3h3)
            (author :full-affirmative s3h4)
            (author :full-affirmative s3e)
            (author :full-affirmative s3d)
            (author :full-affirmative s4k)
            (author :full-affirmative s4d)
            (author :full-affirmative s4y)
            (author :full-affirmative s5t)
            (author :full-affirmative s5ti)
            (author :full-affirmative s5l)
            (author :full-affirmative s5d)
            (author :full-affirmative s5c)
            (author :full-affirmative s5j)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :full-affirmative s7y)
            (author :full-affirmative s8w)
            (author :full-affirmative s8x)
            (author :full-affirmative s8l)
            (author :full-affirmative s8t)
            (author :full-affirmative s9x)
            (author :full-affirmative s9b)
            (author :full-affirmative s9c)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-negative s10m)
            (author :full-affirmative s11q)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-negative s12r)
            (author :full-affirmative s12e)
            (author :full-affirmative s12j)
            (author :full-affirmative s12x)
            (author :full-affirmative s12l)
            (author :full-affirmative s13t)
            (author :full-negative s13m)
            (author :full-affirmative s13k)
            (author :full-affirmative s13j)
            (author :full-affirmative s14l)
            (author :full-affirmative s14r)
            (author :full-negative s15j)
            (author :full-affirmative s15k)
            (author :full-affirmative s16f)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17e)
            (author :full-affirmative s17bz)
            (author :full-affirmative s17c)
            (author :full-affirmative s17l)
            (author :full-affirmative s17x2)
            (author :full-affirmative s17li)
            (author :full-affirmative s17xx)
            (author :full-affirmative s18z)
            (author :full-affirmative s18j)
            (author :full-affirmative s19t)
            (author :full-affirmative s19j)
            (author :full-affirmative s20r)
            (author :full-affirmative s20c2)
            (author :full-negative s20d)
            (author :full-affirmative s21c)
            (author :full-affirmative s21t)
            (author :full-affirmative s22j)
            (author :full-affirmative s23f)
            (author :full-affirmative s23t)
            (author :full-affirmative s23pj)
            (author :full-affirmative s23b)
            (author :full-affirmative s23e)
            (author :full-affirmative s23dd)
            (author :full-affirmative s23s)
            (author :full-affirmative s24d)
            (author :full-affirmative s24d2)
            (author :full-affirmative s24f2)
            (author :full-affirmative s24d3)
            (author :full-affirmative s24p2)
            (author :full-affirmative s25h)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s26d)
            (author :full-affirmative s26j)
            (author :full-affirmative s26c)
            (author :full-affirmative s26l)
            (author :full-affirmative s27t)
            (author :full-affirmative s27ti)
            (author :full-affirmative s27l)
            (author :full-affirmative s27d)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28sy)
            (author :full-affirmative s28gb)
            (author :full-affirmative s28x1)
            (author :full-affirmative s28x2)
            (author :full-affirmative s28yc)
            (author :full-affirmative s28bf)
            (author :full-affirmative s29x)
            (author :full-affirmative s29p)
            (author :full-affirmative s30j)
            (author :full-negative s30t)
            (author :full-negative s30e)
            (author :full-affirmative s31k)
            (author :full-affirmative s31f)
            (author :full-affirmative s31h)
            (author :full-affirmative s31yy)
            (author :full-affirmative s31t)
            (author :full-affirmative s31b)
            (author :full-negative s31ip)
            (author :full-affirmative s32b)
            (author :full-affirmative s32e)
            (author :full-affirmative s32f)
            (author :full-affirmative s33r)
            (author :full-affirmative s33l)
            (author :full-affirmative s33b)
            (author :full-affirmative s33i)
            (author :full-affirmative s33d)
            (author :full-affirmative s33bh)
            (author :full-affirmative s34h)
            (author :full-affirmative s34f)
            (author :full-affirmative s34l)
            (author :full-affirmative s34s)
            (author :full-affirmative s35t)
            (author :full-affirmative s35b)
            (author :full-affirmative s36x)
            (author :full-affirmative s36e1)
            (author :full-affirmative s36e2)
            (author :full-affirmative s36h)
            (author :full-affirmative s36l)
            (author :full-affirmative s36b)
            (author :full-affirmative s36t)
            (author :full-affirmative s37h)
            (author :full-affirmative s37x)
            (author :full-affirmative s38h)
            (author :full-affirmative s38x)
            (author :full-affirmative s39s)
            (author :full-affirmative s40p)
            (author :full-affirmative s40c)
            (author :full-affirmative s40ch)
            (author :full-affirmative s40e1)
            (author :full-affirmative s40e2)
            (author :full-affirmative s40sh)
            (author :full-affirmative s40yx)
            (author :full-affirmative s40yw)
            (author :full-affirmative s40jy))
    :coref ((s1p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s9p)
            (s9p :same-entity s10p)
            (s10p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s19p)
            (s19p :same-entity s20p)
            (s20p :same-entity s21p)
            (s21p :same-entity s24p)
            (s24p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s31p)
            (s31p :same-entity s32p)
            (s32p :same-entity s33p)
            (s33p :same-entity s34p)
            (s34p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s38p)
            (s38p :same-entity s40y)
            (s1o :same-entity s11o)
            (s11o :same-entity s13o)
            (s13o :same-entity s14o)
            (s4g :same-entity s5g)
            (s5g :same-entity s27g)
            (s27g :same-entity s28g)
            (s28g :same-entity s29g)
            (s29g :same-entity s31g)
            (s31g :same-entity s33g)
            (s33g :same-entity s36g1)
            (s5l :same-event s27l)
            (s5t :same-event s27t)
            (s5d :same-event s27d)
            (s5ti :same-event s27ti)
            (s5l2 :same-event s33l)
            (s5o :same-entity s26o)
            (s26o :same-entity s27o)
            (s1o :same-entity s20o)
            (s2o :same-entity s20o)
            (s21o :same-entity s3o3)
            (s20h :same-event s2h)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i5 / identity-91
        :ARG1 (s1i3 / individual-person
            :name (s1n4 / name
                :op1 "于海"))
        :ARG2 (s1x11 / 人
            :place (s1c2 / city
                :name (s1n3 / name
                    :op1 "日照")
                :place (s1p / province
                    :name (s1n2 / name
                        :op1 "山东"))))
        :aspect state)
    :op2 (s1i6 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x10 / 指挥家
            :ARG3-of (s1h3 / have-org-role-91
                :ARG2 (s1x12 / 军旅
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "中华"
                            :op2 "人民"
                            :op3 "共和国")))))
        :aspect state)
    :op3 (s1i7 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x6 / 指挥
            :mod (s1x7 / 国家)
            :mod (s1x8 / 一级))
        :aspect state)
    :op4 (s1i8 / implicit-predicate
        :ARG1 s1i3
        :ARG1 (s1x2 / 军衔
            :ARG1-of (s1i4 / identity-91
                :ARG2 (s1x3 / 少将
                    :mod (s1x4 / 陆军))))
        :aspect state)
    :op5 (s1x / 毕业-01
        :ARG0 s1i3
        :ARG1 (s1a2 / and
            :op1 (s1u / university
                :name (s1n5 / name
                    :op1 "中央"
                    :op2 "音乐"
                    :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name
                    :op1 "北京"
                    :op2 "大学")))
        :aspect performance)
    :op6 (s1x5 / 考入-01
        :ARG0 s1i3
        :ARG1 (s1o / organization
            :name (s1n7 / name
                :op1 "中国"
                :op2 "人民"
                :op3 "解放军"
                :op4 "军乐团"))
        :temporal (s1d2 / date-entity
            :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 任-01
        :ARG0 (s2i2 / implicit-argument)
        :ARG1 (s2c / consecutive
            :op1 (s2x2 / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG2 (s2a3 / armed-organization
                        :name (s2n2 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s2x3 / 指挥
                :ARG3-of s2h)
            :op3 (s2x4 / 队长
                :mod (s2x8 / 乐队)
                :ARG3-of s2h)
            :op4 (s2x5 / 团长
                :mod (s2x9 / 副)
                :ARG3-of s2h)
            :op5 (s2x6 / 团长
                :ARG3-of s2h))
        :aspect state
        :duration (s2x14 / 间
            :op1 (s2d2 / date-entity
                :year 1990)
            :op2 (s2d3 / date-entity
                :month 7
                :year 2011)))
    :op2 (s2x10 / 现任-01
        :ARG0 s2i2
        :ARG1 (s2x11 / 总监
            :mod (s2x12 / 音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG2 s2a3))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3i3 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG2 (s3a3 / and
            :op1 (s3x10 / 委员
                :ARG3-of (s3h5 / have-org-role-91
                    :ARG2 (s3p3 / political-organization
                        :name (s3n6 / name
                            :op1 "全国"
                            :op2 "政协")
                        :ord (s3a4 / and
                            :op1 (s3o5 / ordinal-entity
                                :unit (s3x11 / 届)
                                :value 11)
                            :op2 (s3o6 / ordinal-entity
                                :unit (s3x12 / 届)
                                :value 12)))))
            :op2 (s3x8 / 委员
                :ARG3-of (s3h3 / have-org-role-91
                    :ARG2 (s3o3 / organization
                        :name (s3n4 / name
                            :op1 "全国"
                            :op2 "文联"))))
            :op3 (s3x7 / 主席
                :ARG3-of (s3h2 / have-org-role-91
                    :ARG2 (s3o2 / organization
                        :name (s3n3 / name
                            :op1 "中国"
                            :op2 "音协"
                            :op3 "管乐"
                            :op4 "学会"))))
            :op4 (s3x6 / 理事
                :ARG3-of (s3h / have-org-role-91
                    :ARG2 (s3o / organization
                        :name (s3n2 / name
                            :op1 "中国"
                            :op2 "音乐家"
                            :op3 "协会")))))
        :aspect state)
    :op2 (s3x / 享受-01
        :ARG0 s3i3
        :ARG1 (s3x2 / 津贴
            :ARG1-of (s3x3 / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n / name
                        :op1 "国务院"))
                :aspect performance)
            :mod (s3x4 / 政府)
            :mod (s3x5 / 特殊))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4x9 / 知名-01
        :ARG0 (s4i3 / individual-person
            :name (s4n / name
                :op1 "于海"))
        :aspect state)
    :ARG2 (s4x / 担任-01
        :ARG0 s4i3
        :ARG1 (s4x2 / 指挥
            :mod (s4x3 / 演奏-01
                :ARG1 (s4x4 / 国歌)
                :aspect performance)
            :place (s4x5 / 活动
                :topic (s4x6 / 庆典
                    :mod (s4x7 / 重大)
                    :mod (s4x8 / 国家))))
        :frequency (s4x10 / 多次)
        :mod (s4x11 / 曾)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5x6 / 提出-01
        :ARG0 (s5i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s5x8 / 提案-01
            :ARG0 s5i2
            :ARG1 (s5x9 / 立法-01
                :affectee (s5x10 / 国歌)
                :aspect process)
            :aspect performance)
        :place (s5x7 / 会议
            :mod (s5g2 / government-organization
                :name (s5n2 / name
                    :op1 "全国"
                    :op2 "政协")))
        :temporal (s5x / 后
            :op1 (s5x2 / 当选-01
                :ARG0 s5i2
                :ARG1 (s5x3 / 委员
                    :ARG3-of (s5h / have-org-role-91
                        :ARG2 (s5g / government-organization
                            :name (s5n / name
                                :op1 "全国"
                                :op2 "政协"))))
                :temporal (s5d / date-entity
                    :year 2008)
                :aspect performance))
        :duration (s5t / temporal-quantity
            :quant 10
            :unit (s5x4 / 年))
        :frequency (s5x5 / 连续)
        :aspect habitual)
    :op2 (s5x11 / 成为-01
        :ARG0 s5i2
        :ARG1 (s5x12 / 人
            :ARG0-of (s5x13 / 建议-01
                :ARG1 (s5x15 / 立法-01
                    :affectee (s5x16 / 国歌)
                    :aspect process)
                :aspect performance)
            :mod (s5x14 / 主要))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 出生-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "于海"))
        :temporal (s6d / date-entity
            :year 1955
            :month 3)
        :place (s6c / city
            :name (s6n2 / name
                :op1 "日照")
            :place (s6p / province
                :name (s6n3 / name
                    :op1 "山东")))
        :aspect performance)
    :op2 (s6x2 / 成长-01
        :ARG0 s6x
        :place (s6c2 / city
            :name (s6n4 / name
                :op1 "高密"))
        :aspect performance)
    :op3 (s6x3 / 喜欢-01
        :ARG0 s6i2
        :ARG1 (s6x4 / 文艺)
        :temporal (s6x5 / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 参加-01
        :ARG0 (s7i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s7x25 / 宣传队
            :possessor (s7x26 / 学校))
        :temporal (s7b / between
            :op1 (s7x22 / 年级
                :ord (s7o / ordinal-entity
                    :value 3)
                :temporal (s7x24 / 小学))
            :op2 (s7x23 / 年级
                :value 4
                :temporal s7x24))
        :aspect endeavor)
    :op2 (s7x5 / 开始-01
        :ARG0 s7i2
        :ARG1 (s7x6 / 自学-01
            :ARG0 s7i2
            :ARG1 (s7x7 / 乐器
                :mod (s7x8 / 民族)
                :example (s7a2 / and
                    :op1 (s7x9 / 竹笛)
                    :op2 (s7x10 / 口琴)
                    :op3 (s7x11 / 二胡)
                    :op4 (s7x12 / 等)))
            :aspect endeavor)
        :aspect performance)
    :op3 (s7x13 / 演奏-01
        :ARG0 s7i2
        :ARG1 (s7a3 / and
            :op1 (s7x14 / 歌
                :topic (s7x18 / 语录))
            :op2 (s7x15 / 片段
                :part (s7x16 / 戏
                    :topic (s7x17 / 样板))))
        :instrument (s7x19 / 乐器
            :quant (s7x20 / 一些))
        :temporal (s7x21 / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x10 / 为主-01
        :ARG0 (s8a / and
            :op1 (s8x5 / 学习-01
                :ARG0 (s8i2 / individual-person
                    :mod (s8x7 / 幼年)
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s8x6 / 音乐)
                :aspect performance)
            :op2 (s8x4 / 了解-02
                :ARG0 s8i2
                :ARG1 (s8s / s8x7)
                :aspect performance))
        :ARG1 (s8x8 / 摸索-02
            :ARG0 s8i2
            :aspect performance)
        :aspect state)
    :op2 (s8x / 尽显-00
        :ARG0 (s8x2 / 天赋
            :mod (s8x3 / 音乐)
            :possessor s8i2)
        :temporal (s8x9 / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-01
        :ARG0 (s9i2 / individual-person
            :name (s9n / name
                :op1 "于海")
            :age (s9t / temporal-quantity
                :quant 13
                :unit (s9x6 / 岁)))
        :ARG1 (s9x7 / 年龄)
        :temporal (s9x8 / 底
            :part-of (s9d / date-entity
                :year 1968))
        :aspect performance)
    :op2 (s9x2 / 报名-01
        :ARG0 (s9s / s9i2)
        :aspect performance
        :purpose (s9x3 / 参加-01
            :ARG0 s9i2
            :ARG1 (s9x4 / 兵
                :topic (s9x5 / 工程))
            :aspect performance)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10x / 通过-03
        :ARG0 (s10i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s10a / and
            :op1 (s10x2 / 体检)
            :op2 (s10x3 / 政审))
        :mod (s10x4 / 全部)
        :aspect performance)
    :ARG2 (s10x5 / 录取-01
        :ARG1 s10i2
        :reason (s10x6 / 满-02
            :ARG0 (s10x8 / 年龄)
            :ARG1 (s10x7 / 要求)
            :aspect state
            :polarity -)
        :aspect performance
        :polarity -))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 到-01
        :ARG0 (s11a2 / armed-organization
            :name (s11n4 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n / name
                :op1 "山东"))
        :aspect performance
        :temporal (s11d / date-entity
            :month 10
            :year 1969)
        :purpose (s11x2 / 招生-01
            :ARG0 s11a2
            :aspect performance))
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n2 / name
                :op1 "高密")
            :mod (s11x5 / 整个))
        :ARG2 (s11x6 / 名额
            :quant 8
            :unit (s11x7 / 个))
        :mod (s11x8 / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-01
    :ARG1 (s12h3 / have-reason-91
        :ARG1 (s12x6 / 接到-01
            :ARG0 (s12i3 / individual-person
                :name (s12n2 / name
                    :op1 "于海"))
            :ARG1 (s12x9 / 通知
                :ARG0-of (s12x10 / 让-02
                    :ARG1 s12i3
                    :ARG2 (s12x11 / 体检-01
                        :ARG1 s12i3
                        :frequency (s12x12 / 再次)
                        :aspect performance)))
            :temporal (s12x13 / 后
                :op1 (s12t / temporal-quantity
                    :quant (s12x14 / 数)
                    :unit (s12x15 / 天)))
            :aspect performance)
        :ARG2 (s12x5 / 空缺-01
            :place (s12x7 / 县
                :mod (s12x8 / 临))
            :aspect state))
    :ARG2 (s12h / have-reason-91
        :ARG1 (s12x / 入选-01
            :ARG0 s12i3
            :aspect performance
            :polarity -)
        :ARG2 (s12e / exist-91
            :ARG0 (s12x2 / 肺部)
            :ARG1 (s12x3 / 钙化点)
            :reason (s12x4 / 咳嗽-01
                :ARG0 s12i3
                :aspect habitual)
            :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 通过-03
        :ARG0 (s13i2 / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s13x4 / 满-02
                :ARG1 (s13t / temporal-quantity
                    :quant 15
                    :unit (s13x13 / 岁))
                :temporal (s13x5 / 当时)
                :aspect state
                :polarity -))
        :ARG1 (s13x7 / 体检)
        :manner (s13x6 / 顺利)
        :aspect performance)
    :op2 (s13x3 / 考入-01
        :ARG0 s13i2
        :ARG1 (s13a / armed-organization
            :name (s13n / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance
        :mod (s13x10 / 成功)
        :reason (s13x2 / 凭借-01
            :ARG0 s13i2
            :ARG1 (s13a2 / and
                :op1 (s13x9 / 努力
                    :possessor s13i2)
                :op2 (s13x8 / 天赋
                    :possessor s13i2))
            :aspect state)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 考入-01
        :ARG1 (s14a2 / armed-organization
            :name (s14n3 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance)
    :op2 (s14x2 / 开始-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "于海"))
        :ARG1 (s14x3 / 学习-01
            :ARG1 (s14x4 / 音乐)
            :aspect process)
        :mod (s14x7 / 才)
        :aspect activity))

# ::snt 15
# sentence level graph:
(s15x / 接触-00
    :ARG0 (s15i3 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s15x2 / 乐器
        :mod (s15x3 / 西洋))
    :temporal (s15x4 / 之前
        :op1 (s15x5 / 离开-01
            :ARG0 s15i3
            :ARG1 (s15x6 / 家乡)
            :aspect performance))
    :aspect performance
    :polarity -)

# ::snt 16
# sentence level graph:
(s16x / 分配-01
    :ARG0 (s16x2 / 老师)
    :ARG1 (s16x3 / 吹奏-00
        :ARG0 (s16i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s16x4 / 单簧管)
        :aspect habitual)
    :ARG2 s16i3
    :temporal (s16x5 / 后
        :op1 (s16x6 / 进入-01
            :ARG0 s16i3
            :ARG1 (s16x7 / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / have-reason-91
        :ARG1 (s17h2 / have-91
            :ARG0 (s17x4 / 学员
                :part (s17a3 / armed-organization
                    :name (s17n2 / name
                        :op1 "解放军"
                        :op2 "军乐团")))
            :ARG1 (s17x5 / 时间
                :purpose (s17x7 / 学习-01
                    :ARG0 s17x4
                    :ARG1 (s17x8 / 专业)
                    :aspect performance)
                :ARG0-of (s17x6 / 到-01
                    :ARG0 (s17t / temporal-quantity
                        :quant 1
                        :unit (s17x9 / 小时))
                    :aspect state
                    :polarity -))
            :frequency (s17x11 / 每天)
            :aspect state)
        :ARG2 (s17x / 处于-01
            :ARG0 (s17x2 / 当年)
            :ARG1 (s17x3 / 时期
                :temporal-of (s17e / event
                    :name (s17n / name
                        :op1 "文化"
                        :op2 "大革命")))
            :aspect state))
    :ARG2 (s17x18 / 利用-01
        :ARG0 (s17i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17x19 / 时间
            :duration-of (s17x20 / 休息-01
                :ARG0 (s17x21 / 别人)
                :aspect state))
        :purpose (s17x16 / 练习-01
            :ARG0 s17i3
            :ARG1 (s17x17 / 单簧管)
            :aspect performance)
        :purpose (s17x10 / 学习-01
            :ARG0 s17i3
            :ARG1 (s17a2 / and
                :op1 (s17x23 / 视唱练耳)
                :op2 (s17x12 / 理论
                    :mod (s17x13 / 音乐)))
            :aspect performance)
        :aspect performance
        :mod (s17x22 / 也)))

# ::snt 18
# sentence level graph:
(s18h / have-91
    :ARG0 (s18i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s18x2 / 掌握-01
        :ARG0 s18i2
        :ARG1 (s18x3 / 要领
            :mod (s18x4 / 乐器
                :mod (s18x5 / 西洋)))
        :aspect state)
    :reason (s18x6 / 凭借-01
        :ARG0 s18i2
        :ARG1 (s18a / and
            :op1 (s18x7 / 勤奋)
            :op2 (s18x8 / 悟性))
        :aspect performance)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19x / 脱颖而出-01
        :ARG0 (s19i2 / individual-person
            :name (s19n / name
                :op1 "于海"))
        :ARG1 (s19x8 / 考核
            :temporal (s19x9 / 之后))
        :aspect performance)
    :op2 (s19x2 / 进入-01
        :ARG0 s19i2
        :ARG1 (s19x3 / 阶段
            :duration-of (s19x4 / 学习-01
                :ARG0 s19i2
                :place (s19x5 / 院校)
                :aspect process)
            :mod (s19x6 / 正规)
            :mod (s19x7 / 紧张))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20c / consecutive
    :op1 (s20x / 任-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "于海"))
        :ARG1 (s20a2 / and
            :op1 (s20x2 / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG2 (s20a / armed-organization
                        :name (s20n4 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s20x6 / 指挥
                :ARG3-of s20h)
            :op3 (s20x7 / 队长
                :ARG3-of (s20h2 / have-org-role-91
                    :ARG2 (s20x11 / 乐队)))
            :op4 (s20x8 / 团长
                :ARG3 s20h
                :mod (s20x12 / 副)))
        :mod (s20x5 / 先后)
        :duration (s20b / between
            :op1 (s20d4 / date-entity
                :year 1990)
            :op2 (s20d5 / date-entity
                :year 2003
                :month 3))
        :aspect state)
    :op2 (s20x9 / 出任-01
        :ARG0 s20i2
        :ARG1 (s20x10 / 团长
            :ARG3-of (s20h3 / have-org-role-91
                :ARG2 (s20a3 / armed-organization
                    :name (s20n3 / name
                        :op1 "中国"
                        :op2 "人民"
                        :op3 "解放军"
                        :op4 "军乐团"))))
        :temporal (s20d / date-entity
            :year 2003
            :month 3)
        :aspect state)
    :op3 (s20x14 / 不再-01
        :ARG0 (s20x15 / 担任-01
            :ARG0 s20i2
            :ARG1 s20x10
            :aspect state)
        :aspect state
        :temporal (s20x4 / 至
            :op1 (s20d2 / date-entity
                :month 7
                :year 2010))))

# ::snt 21
# sentence level graph:
(s21c / consecutive
    :op1 (s21x / 自办-01
        :ARG0 (s21i2 / implicit-argument)
        :ARG1 (s21a / association
            :name (s21n / name
                :op1 "中国"
                :op2 "音乐家"
                :op3 "协会"
                :op4 "管乐"
                :op5 "学会"))
        :temporal (s21d / date-entity
            :year 2004)
        :aspect performance)
    :op2 (s21x2 / 推举-01
        :ARG1 s21i2
        :ARG2 (s21x3 / 主席
            :mod (s21x4 / 首任))
        :temporal s21d
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 举办-01
    :ARG0 (s22i2 / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name
            :op1 "中国"
            :op2 "首届"
            :op3 "非职业"
            :op4 "优秀"
            :op5 "管乐"
            :op6 "团队"
            :op7 "展演"))
    :temporal (s22x2 / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23x20 / 放到-01
        :ARG0 (s23i2 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s23x21 / 精力
            :quant (s23x22 / 精力))
        :ARG2 (s23a4 / and
            :op1 (s23x23 / 推广-01
                :ARG0 s23i2
                :ARG1 (s23x25 / 管乐)
                :aspect performance)
            :op2 (s23x24 / 普及-01
                :ARG0 s23i2
                :ARG1 s23x25
                :aspect performance))
        :aspect performance)
    :op2 (s23x / 举办-01
        :ARG0 s23i2
        :ARG1 (s23x2 / 讲座
            :cause-of (s23x3 / 普及-01
                :ARG0 s23i2
                :ARG1 (s23x4 / 音乐)
                :aspect performance))
        :place (s23x5 / 高校
            :mod (s23x6 / 各大))
        :temporal (s23x7 / 先后)
        :aspect performance)
    :op3 (s23x8 / 带队-01
        :ARG0 s23i2
        :aspect performance
        :frequency (s23x9 / 经常)
        :purpose (s23x10 / 演出-01
            :ARG0 s23i2
            :aspect performance
            :ARG0-of (s23x11 / 受到-02
                :ARG1 (s23x12 / 欢迎
                    :mod (s23x13 / 热烈))
                :aspect performance)
            :place (s23a3 / and
                :op1 (s23x17 / 部队
                    :mod (s23x18 / 各地
                        :part (s23x19 / 全国)))
                :op2 (s23x16 / 学校
                    :mod s23x19)
                :op3 (s23x15 / 机关
                    :mod s23x19)
                :op4 (s23x14 / 厂矿
                    :mod s23x19))))
    :temporal (s23x26 / 后
        :op1 (s23d / date-entity
            :month 7
            :year 2010)))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 担任-01
        :ARG0 (s24i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s24a2 / and
            :op1 (s24x7 / 执委
                :ARG3-of (s24h3 / have-org-role-91
                    :ARG2 (s24a3 / association
                        :name (s24n2 / name
                            :op1 "解放军"
                            :op2 "艺术"
                            :op3 "系列"
                            :op4 "（"
                            :op5 "音乐"
                            :op6 "专业"
                            :op7 "）"
                            :op8 "资格"
                            :op9 "评审"))))
            :op2 (s24x8 / 主任
                :mod (s24x9 / 副)
                :ARG3-of s24h3))
        :aspect performance)
    :op2 (s24x2 / 担任-01
        :ARG0 s24i2
        :ARG1 (s24x10 / 评委
            :place (s24x11 / 比赛
                :topic (s24x12 / 音乐)
                :mod (s24x13 / 全国性)
                :quant (s24x14 / 许多)))
        :aspect performance)
    :op3 (s24x3 / 赴-01
        :ARG0 s24i2
        :ARG1 (s24x17 / 国外)
        :aspect performance
        :frequency (s24x16 / 多次)
        :purpose (s24x15 / 担任-01
            :ARG0 s24i2
            :ARG1 (s24x18 / 评委
                :ARG3-of (s24h2 / have-org-role-91
                    :ARG2 (s24x19 / 大赛
                        :mod (s24x20 / 国际)
                        :topic (s24x21 / 管乐))))
            :aspect performance))
    :op4 (s24x4 / 聘-01
        :ARG0 (s24x5 / 教育部)
        :ARG1 s24i2
        :ARG2 (s24x6 / 常委
            :ARG3-of (s24h / have-org-role-91
                :ARG2 (s24g / government-organization
                    :name (s24n / name
                        :op1 "全国"
                        :op2 "艺术"
                        :op3 "教育"
                        :op4 "委员会"))))
        :temporal (s24d / date-entity
            :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i2 / identity-91
        :ARG1 (s25i3 / individual-person
            :name (s25n4 / name
                :op1 "于海"))
        :ARG2 (s25x8 / 教授
            :mod (s25x9 / 兼职)
            :place (s25x10 / 大学
                :unit (s25x11 / 所)
                :example (s25a3 / and
                    :op1 (s25s / school
                        :name (s25n5 / name
                            :op1 "北京"
                            :op2 "大学"))
                    :op2 (s25s2 / school
                        :name (s25n6 / name
                            :op1 "中国"
                            :op2 "人民"
                            :op3 "大学"))
                    :op3 (s25s3 / school
                        :name (s25n7 / name
                            :op1 "中央"
                            :op2 "音乐"
                            :op3 "学院"))
                    :op4 (s25x12 / 等))
                :quant (s25x13 / 十余)))
        :aspect state)
    :op2 (s25x / 策划-01
        :ARG0 s25i3
        :ARG1 (s25x3 / 活动
            :mod (s25x4 / 大型)
            :example (s25a2 / and
                :op1 (s25f / festival
                    :name (s25n / name
                        :op1 "南昌"
                        :op2 "国际"
                        :op3 "军乐"
                        :op4 "节"))
                :op2 (s25f2 / festival
                    :name (s25n2 / name
                        :op1 "上海"
                        :op2 "管乐"
                        :op3 "节"))
                :op3 (s25f3 / festival
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "青岛"
                        :op3 "青少年"
                        :op4 "管乐"
                        :op5 "夏令营"))
                :op4 (s25x5 / 等)))
        :aspect performance)
    :op3 (s25x2 / 担任-01
        :ARG0 s25i3
        :ARG1 (s25x6 / 总监
            :mod (s25x7 / 艺术))
        :aspect state
        :place s25x3))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 当选-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "于海"))
        :ARG1 (s26x2 / 委员
            :ARG3-of (s26h / have-org-role-91
                :ARG2 (s26x3 / 政协
                    :ord (s26o / ordinal-entity
                        :unit (s26x4 / 届)
                        :value 11)
                    :mod (s26x5 / 全国))))
        :temporal (s26d / date-entity
            :year 2008)
        :aspect performance)
    :op2 (s26x6 / 进入-01
        :ARG0 s26i2
        :ARG1 (s26x9 / 政界)
        :aspect performance
        :temporal (s26x7 / 从此)
        :purpose (s26x8 / 参政-01
            :ARG0 s26i2
            :aspect activity))
    :op3 (s26x10 / 连任-01
        :ARG0 s26i2
        :temporal (s26d2 / date-entity
            :year 2013)
        :aspect state))

# ::snt 27
# sentence level graph:
(s27x / 提出-01
    :ARG0 (s27i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s27x2 / 提案-01
        :ARG0 s27i2
        :ARG1 (s27x3 / 立法-01
            :affectee (s27x4 / 国歌)
            :aspect process)
        :aspect performance)
    :duration (s27t / temporal-quantity
        :quant 10
        :unit (s27x5 / 年))
    :mod (s27x6 / 连续)
    :temporal (s27x7 / 后
        :op1 (s27x8 / 当选-01
            :ARG0 s27i2
            :ARG1 (s27x9 / 委员
                :ARG3-of (s27h / have-org-role-91
                    :ARG2 (s27x10 / 政协
                        :mod (s27x11 / 全国))))
            :temporal (s27d / date-entity
                :year 2008)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28x / 表示-01
    :ARG0 (s28i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s28x2 / 出现-01
        :ARG0 (s28x3 / 使用-01
            :ARG1 (s28x4 / 国歌)
            :aspect performance)
        :ARG1 (s28x5 / 乱象
            :quant (s28x6 / 一些)
            :example (s28a / and
                :op1 (s28x7 / 改变-01
                    :ARG1 (s28a2 / and
                        :op1 (s28x9 / 速度
                            :mod s28x4)
                        :op2 (s28x10 / 情绪
                            :mod s28x4))
                    :manner (s28x8 / 随意)
                    :aspect performance)
                :op2 (s28a3 / and
                    :op1 (s28x12 / 嬉笑-00
                        :aspect performance)
                    :op2 (s28x13 / 打闹-00
                        :aspect performance)
                    :temporal (s28x14 / 演唱-01
                        :ARG1 s28x4
                        :aspect performance))
                :op3 (s28x16 / 播放-01
                    :ARG1 s28x4
                    :aspect performance
                    :place (s28o / or
                        :op1 (s28x20 / 婚丧)
                        :op2 (s28x21 / 活动
                            :topic (s28x22 / 商业))))))
        :aspect state
        :temporal (s28x15 / 近年来))
    :place (s28x11 / 上
        :op1 (s28x18 / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29x / 作出-01
    :ARG0 (s29x2 / 人
        :quant (s29x3 / 一些))
    :ARG1 (s29x4 / 行为
        :mod (s29o / or
            :op1 (s29x5 / 尊重
                :polarity -)
            :op2 (s29x6 / 亵渎)
            :op3 (s29x7 / 侮辱
                :mod (s29x8 / 甚至)))
        :example (s29x9 / 篡改-01
            :ARG0 (s29x10 / 人
                :quant (s29x11 / 一些))
            :ARG1 s29x12
            :aspect performance
            :end-state (s29h / have-example-91
                :ARG2 (s29a / and
                    :op1 (s29x14 / 歌
                        :topic (s29x16 / 二奶))
                    :op2 (s29x15 / 歌
                        :topic (s29x17 / 炒股))
                    :op3 (s29x13 / 等)))))
    :affectee (s29x12 / 国歌)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a2 / and
    :op1 (s30x / 经历-01
        :ARG0 (s30x2 / 国歌)
        :ARG1 (s30x3 / 变动
            :quant (s30x4 / 几)
            :unit (s30x5 / 次))
        :place (s30x6 / 历史)
        :aspect performance)
    :op2 (s30h / have-mod-91
        :ARG0 (s30x7 / 版本
            :mod (s30x8 / 乐谱))
        :ARG1 (s30x9 / 统一)
        :aspect state
        :polarity -)
    :op3 (s30e / exist-91
        :ARG1 (s30x12 / 方面
            :example (s30a / and
                :op1 (s30x13 / 速度
                    :mod (s30x14 / 唱奏))
                :op2 (s30x15 / 力度
                    :mod s30x14)
                :op3 (s30x16 / 等)))
        :ARG2 (s30x10 / 标准
            :mod (s30x11 / 统一))
        :aspect state
        :polarity -))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 看到-01
        :ARG0 (s31i2 / individual-person
            :name (s31n / name
                :op1 "于海"))
        :ARG1 (s31x25 / 新闻
            :ARG1-of (s31i3 / identity-91
                :ARG1 (s31x2 / 发现-01
                    :ARG0 (s31x14 / 音乐家
                        :age (s31x15 / 多
                            :op1 70)
                        :unit (s31x16 / 位)
                        :quant 1
                        :mod (s31x17 / 老))
                    :ARG1 (s31e / exist-91
                        :ARG1 (s31x7 / 版本
                            :ARG1-of (s31x8 / 引用-01
                                :ARG0 (s31x9 / 报道-01
                                    :ARG0 (s31x10 / 媒体)
                                    :aspect performance)
                                :aspect performance)
                            :mod (s31x11 / 曲谱
                                :part (s31x12 / 国歌))
                            :unit (s31x13 / 个)
                            :quant 1)
                        :ARG2 (s31x6 / 错误
                            :quant (s31x4 / 几十)
                            :unit (s31x5 / 处)))
                    :aspect state)))
        :temporal (s31x22 / 提交-01
            :ARG1 (s31x23 / 草案
                :mod (s31l / law
                    :name (s31n2 / name
                        :op1 "国歌法")))
            :ARG2 (s31g / government-organization
                :name (s31n3 / name
                    :op1 "全国"
                    :op2 "人大"
                    :op3 "常委会"))
            :purpose (s31x3 / 初审-00)
            :temporal (s31d / date-entity
                :year 2017
                :month 6)
            :aspect performance)
        :aspect state)
    :op2 (s31x18 / 表示-01
        :ARG0 s31i2
        :ARG1 (s31h2 / have-mod-91
            :ARG0 (s31x19 / 现象
                :quant (s31x20 / 这些))
            :ARG1 (s31x21 / 应该
                :degree intensifier)
            :aspect state)
        :aspect performance
        :temporal s31x22))

# ::snt 32
# sentence level graph:
(s32x / 表示-01
    :ARG0 (s32i2 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s32x4 / 存在-01
        :ARG0 (s32x6 / 意识
            :mod (s32x7 / 教育
                :mod (s32x8 / 国歌)))
        :ARG1 (s32x10 / 问题)
        :mod (s32x5 / 也)
        :temporal (s32x9 / 当时)
        :aspect state)
    :temporal (s32x2 / 发表-01
        :ARG0 s32i2
        :ARG1 (s32x3 / 文章)
        :place (s32n / newspaper
            :name (s32n2 / name
                :op1 "中国"
                :op2 "艺术"
                :op3 "报"))
        :aspect performance)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33x / 认为-02
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "于海"))
    :ARG1 (s33h / have-reason-91
        :ARG1 (s33x11 / 必须-01
            :ARG0 (s33x12 / 立法-01
                :purpose (s33x13 / 保护-01
                    :ARG1 (s33x14 / 国歌))))
        :ARG2 (s33h2 / have-reason-91
            :ARG1 (s33x17 / 理应-00
                :ARG0 (s33x3 / 受到-01
                    :ARG1 (s33x5 / 保护-01
                        :ARG0 (s33x16 / 法律)
                        :ARG1 s33x14
                        :aspect process)
                    :aspect performance)
                :aspect state)
            :ARG2 (s33a / and
                :op1 (s33i4 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x9 / 声音
                        :mod (s33x10 / 国家)
                        :ord (s33o / ordinal-entity
                            :value 1))
                    :aspect state)
                :op2 (s33i3 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x6 / 标志
                        :mod (s33x7 / 声音
                            :mod (s33x8 / 国家)))
                    :aspect state)))
        :aspect state)
    :reason (s33t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 希望-01
    :ARG0 (s34i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s34x2 / 反映-02
        :ARG1 (s34a / and
            :op1 (s34x8 / 精神
                :mod (s34x9 / 民族))
            :op2 (s34x5 / 情结
                :mod (s34x6 / 主义
                    :topic (s34x7 / 爱国)))
            :op3 (s34x4 / 故事
                :topic (s34c / country
                    :name (s34n / name
                        :op1 "中国")))
            :ARG0-of (s34x3 / 渗透-01
                :ARG1 (s34x10 / 国歌)
                :aspect performance))
        :medium (s34x11 / 立法-01
            :aspect process)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 表决-01
    :ARG0 (s35x4 / 会议
        :ord (s35o2 / ordinal-entity
            :value 29
            :unit (s35x6 / 次))
        :part (s35p / political-organization
            :name (s35n2 / name
                :op1 "全国"
                :op2 "人民"
                :op3 "代表"
                :op4 "大会"
                :op5 "常务"
                :op6 "委员会")
            :ord (s35o3 / ordinal-entity
                :value 12
                :unit (s35x7 / 届))))
    :ARG1 (s35x2 / 通过-01
        :ARG1 (s35l / law
            :name (s35n / name
                :op1 "中华"
                :op2 "人民"
                :op3 "共和国"
                :op4 "国歌"
                :op5 "法"))
        :aspect performance)
    :aspect performance
    :temporal (s35d / date-entity
        :year 2017
        :month 9
        :day 1)
    :mod (s35x3 / 全体)
    :ord (s35o / ordinal-entity
        :unit (s35x5 / 次)
        :value 3))

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36i2 / individual-person
        :name (s36n / name
            :op1 "于海"))
    :ARG1 (s36x2 / 感慨
        :ARG1-of (s36i3 / identity-91
            :ARG2 (s36a / and
                :op1 (s36e / exist-91
                    :ARG1 (s36x6 / 中
                        :op1 (s36x15 / 国歌))
                    :ARG2 (s36x7 / 故事
                        :topic (s36c / country
                            :name (s36n2 / name
                                :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36x6
                    :ARG2 (s36x9 / 精神
                        :mod (s36x10 / 民族))
                    :aspect state)
                :op3 (s36x11 / 喝彩-01
                    :ARG1 (s36x12 / 立法-01
                        :temporal (s36x13 / 终于)
                        :affectee (s36x14 / 国歌
                            :possessor (s36p / person
                                :refer-person 1st
                                :refer-number plural))
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :temporal (s36x3 / 后
        :op1 (s36x4 / 宣布-01
            :ARG1 (s36x5 / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 呼吁-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "于海"))
    :ARG2 (s37x2 / 让-02
        :ARG1 (s37x6 / 孩子
            :quant (s37x7 / 更多))
        :ARG2 (s37x3 / 喜欢-01
            :ARG0 s37x6
            :ARG1 (s37x4 / 艺术
                :mod (s37x5 / 管乐))
            :aspect state)
        :aspect endeavor)
    :place (s37x8 / 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x5 / 评为-01
        :ARG1 (s38i3 / individual-person
            :name (s38n3 / name
                :op1 "于海"))
        :ARG2 (s38a2 / award
            :name (s38n / name
                :op1 "北京"
                :op2 "十大"
                :op3 "杰出"
                :op4 "青年")
            :ord (s38o / ordinal-entity
                :unit (s38x6 / 届)
                :value 4))
        :aspect performance
        :temporal (s38d2 / date-entity
            :year 2000))
    :op2 (s38x / 评选-01
        :ARG0 (s38m / magazine
            :name (s38n4 / name
                :op1 "音乐"
                :op2 "周报"))
        :ARG1 (s38x2 / 人物
            :mod (s38x3 / 年度)
            :temporal (s38d / date-entity
                :year 2009)
            :topic (s38x4 / 音乐)
            :place (s38c / country
                :name (s38n2 / name
                    :op1 "中国")))
        :ARG2 s38i3
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39x / 授予-01
    :ARG0 (s39x5 / 政治部
        :mod (s39x6 / 总)
        :part (s39a2 / armed-organization
            :name (s39n / name
                :op1 "解放军")))
    :ARG1 (s39a / and
        :op1 (s39x2 / 名师
            :mod (s39x4 / 德艺双馨))
        :op2 (s39x3 / 名家
            :mod s39x4))
    :ARG2 (s39i2 / implicit-argument)
    :temporal (s39d / date-entity
        :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40x / 评价-02
        :ARG0 (s40n / newspaper
            :name (s40n2 / name
                :op1 "解放军报")
            :ARG1-of (s40x4 / 出版-01
                :temporal (s40d / date-entity
                    :year 1995
                    :month 11
                    :day 20)
                :aspect performance))
        :ARG1 (s40i2 / individual-person
            :name (s40n3 / name
                :op1 "于海"))
        :aspect performance
        :instrument (s40x13 / 题
            :ARG0-of (s40x14 / 为-01
                :ARG1 (s40x15 / 指挥
                    :mod (s40x16 / 青年)
                    :place (s40x17 / 军中)
                    :ord (s40o / ordinal-entity
                        :value 1))
                :mod (s40x18 / 曾)
                :aspect state)))
    :op2 (s40x2 / 称-01
        :ARG0 s40n
        :ARG1 s40i2
        :ARG2 (s40a3 / and
            :op1 (s40x34 / 朴实-01
                :ARG0 (s40x19 / 动作
                    :ARG1-of (s40i3 / identity-91
                        :ARG2 (s40x20 / 指挥-01
                            :ARG0 s40i2))))
            :op2 (s40x35 / 大方-01
                :ARG0 s40x19)
            :op3 (s40x22 / 适度-01
                :ARG0 s40x19)
            :op4 (s40x36 / 严谨-01
                :ARG0 s40x19)
            :op5 (s40e / exist-91
                :ARG1 (s40x21 / 柔)
                :ARG2 (s40x23 / 刚)
                :topic s40x19)
            :op6 (s40e2 / exist-91
                :ARG2 (s40x24 / 刚)
                :ARG2 (s40x25 / 柔)
                :topic s40x19)
            :op7 (s40x26 / 闪烁-00
                :ARG0 (s40a5 / and
                    :op1 (s40x27 / 点
                        :mod (s40x29 / 运行-01
                            :ARG1 (s40x30 / 指挥棒
                                :possessor s40i2)))
                    :op2 (s40x28 / 线
                        :mod s40x27))
                :ARG1 (s40a6 / and
                    :op1 (s40x31 / 活力
                        :mod (s40x33 / 生命))
                    :op2 (s40x32 / 光彩
                        :mod s40x33))
                :aspect state))
        :aspect performance)
    :op3 (s40x3 / 誉为-01
        :ARG0 (s40x5 / 界
            :topic (s40x6 / 乐评))
        :ARG1 s40i2
        :ARG2 (s40x7 / 指挥家
            :mod (s40x8 / 军旅)
            :ARG0-of (s40x9 / 具-01
                :ARG1 (s40a2 / and
                    :op1 (s40x10 / 人气)
                    :op2 (s40x11 / 影响力))
                :aspect state)
            :place (s40x12 / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1i6 :overlap s1i7)
        (s1i7 :overlap s1i8)
        (s1i8 :before s1x)
        (s1d2 :overlap s1x5)
        (s2x14 :overlap s2x)
        (s2x :after s2x10)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x)
        (s3x :overlap s3x3)
        (document-creation-time :overlap s4x9)
        (s4x9 :before s4x)
        (s4x :overlap s4x3)
        (s5x :overlap s5x6)
        (s5x6 :overlap s5x8)
        (s5x6 :before s5x2)
        (s5x6 :after s5x11)
        (s5x11 :overlap s5x13)
        (s6d :overlap s6x)
        (s6x :after s6x2)
        (s6x2 :overlap s6x3)
        (document-creation-time :before s7x)
        (s7x :overlap s7x5)
        (s7x5 :overlap s7x6)
        (s7x5 :overlap s7x13)
        (document-creation-time :before s8x10)
        (s8x10 :overlap s8x5)
        (s8x10 :overlap s8x4)
        (s8x10 :overlap s8x8)
        (s8x10 :after s8x)
        (s9x8 :overlap s9x)
        (s9x :overlap s9x2)
        (s9x2 :overlap s9x3)
        (s9x2 :overlap s10x)
        (s10x :after s10x5)
        (s10x5 :overlap s10x6)
        (s11d :overlap s11x)
        (s11x :overlap s11x2)
        (s11x :overlap s11e)
        (s11e :overlap s12x)
        (s12x5 :overlap s12x6)
        (s12x6 :overlap s12x10)
        (s12x10 :overlap s12x11)
        (s12x6 :before s12e)
        (s12e :before s12x4)
        (s12e :overlap s12x)
        (document-creation-time :before s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x2)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s14x2 :after s14x3)
        (document-creation-time :before s15x)
        (s15x :after s15x5)
        (document-creation-time :before s16x)
        (s16x :overlap s16x3)
        (s16x :before s16x6)
        (s17x3 :overlap s17x)
        (s17h2 :overlap s17x6)
        (s17x6 :overlap s17x7)
        (s17h2 :overlap s17x)
        (s17h2 :overlap s17x18)
        (s17x18 :overlap s17x20)
        (s17x18 :overlap s17x16)
        (s17x16 :overlap s17x10)
        (document-creation-time :before s18h)
        (s18h :overlap s18x2)
        (s18x2 :overlap s18x6)
        (document-creation-time :before s19x)
        (s19x :after s19x2)
        (s19x2 :overlap s19x4)
        (s20b :overlap s20x)
        (s20d :overlap s20x9)
        (s20x4 :overlap s20x14)
        (s20x14 :overlap s20x15)
        (s21d :overlap s21x)
        (s21x :overlap s21x2)
        (s22x2 :overlap s22x)
        (s21d :after s22x2)
        (s23x26 :overlap s23x20)
        (s23x20 :overlap s23x23)
        (s23x20 :overlap s23x24)
        (s23x20 :overlap s23x)
        (s23x :overlap s23x3)
        (s23x :overlap s23x8)
        (s23x8 :overlap s23x10)
        (s23x10 :overlap s23x11)
        (document-creation-time :before s24x)
        (s24x :overlap s24x2)
        (s24x2 :overlap s24x3)
        (s24x3 :overlap s24x15)
        (s24d :overlap s24x4)
        (document-creation-time :before s25i2)
        (s25i2 :overlap s25x)
        (s25x :overlap s25x2)
        (s26d :overlap s26x)
        (s26d2 :overlap s26x10)
        (s26x :after s26x6)
        (s26d :after s26d2)
        (s27d :overlap s27x8)
        (s27x8 :after s27x)
        (s27x :overlap s27x2)
        (s27x2 :overlap s27x3)
        (document-creation-time :before s28x)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x4)
        (s28x2 :overlap s28x7)
        (s28x2 :overlap s28x12)
        (s28x12 :overlap s28x14)
        (s28x2 :overlap s28x13)
        (s28x2 :overlap s28x16)
        (document-creation-time :before s29x)
        (s29x :overlap s29x9)
        (document-creation-time :before s30x)
        (s30x :overlap s30h)
        (s31d :overlap s31x)
        (s31d :overlap s31x18)
        (s31x :before s31x2)
        (s31x2 :overlap s31e)
        (s31x2 :before s31x8)
        (s31x8 :overlap s31x9)
        (s31d :overlap s31x22)
        (s31x18 :overlap s31h2)
        (s31x22 :overlap s31x3)
        (document-creation-time :before s32x)
        (s32x :overlap s32x4)
        (s32x :overlap s32x2)
        (document-creation-time :before s33x)
        (s33x :overlap s33x11)
        (s33x11 :overlap s33x12)
        (s33x12 :overlap s33x13)
        (s33x :overlap s33i3)
        (s33x :overlap s33i4)
        (s33x :overlap s33x8)
        (s33x8 :overlap s33x9)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (s34x2 :before s34x3)
        (s34x :overlap s34x11)
        (s35d :overlap s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s36x)
        (s36x :overlap s36e)
        (s36x :overlap s36e2)
        (s36x :overlap s36x11)
        (s36x :before s36x4)
        (s36x4 :before s36x5)
        (document-creation-time :before s37x)
        (s37x :overlap s37x2)
        (s37x2 :overlap s37x3)
        (s38d2 :overlap s38x5)
        (s38x5 :after s38x3)
        (s39d :overlap s39x)
        (s40d :overlap s40x4)
        (s40x :overlap s40x4)
        (s40x :overlap s40x14)
        (s40x :overlap s40x2)
        (s40x26 :overlap s40x29)
        (s40x2 :overlap s40x3)
        (s40x3 :overlap s40x9)
        (s40x2 :overlap s40x34)
        (s40x34 :overlap s40x20)
        (s40x2 :overlap s40x35)
        (s40x2 :overlap s40x22)
        (s40x2 :overlap s40x36)
        (s40x2 :overlap s40e)
        (s40x2 :overlap s40e2))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1i6)
        (author :full-affirmative s1i7)
        (author :full-affirmative s1i8)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x10)
        (root :modal author)
        (author :full-affirmative s3h2)
        (author :full-affirmative s3h3)
        (author :full-affirmative s3h5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x9)
        (root :modal author)
        (author :full-affirmative s5x9)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x15)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x11)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x3)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x13)
        (author :neutral-affirmative s7x13)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9i2)
        (s9i2 :full-affirmative s9x2)
        (s9x2 :unspecified s9x3)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-negative s10x5)
        (author :full-negative s10x6)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11e)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x4)
        (author :full-negative s12x)
        (author :full-affirmative s12h)
        (author :full-affirmative s12e)
        (root :modal author)
        (author :full-negative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x2)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-negative s15x)
        (author :full-affirmative s15x5)
        (root :modal author)
        (author :full-affirmative s16x3)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x7)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17h2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x20)
        (author :full-affirmative s17x18)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x10)
        (root :modal author)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18h)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x9)
        (author :full-affirmative s20x15)
        (author :full-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x23)
        (author :full-affirmative s23x24)
        (author :full-affirmative s23x20)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x11)
        (root :modal author)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (author :full-affirmative s24x3)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x4)
        (root :modal author)
        (author :full-affirmative s25i2)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x6)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x10)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x8)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x7)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x2)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x5)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-negative s30h)
        (root :modal author)
        (author :full-affirmative s31x16)
        (author :full-affirmative s31x15)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x22)
        (author :full-affirmative s31x)
        (author :full-negative s31x21)
        (author :full-affirmative s31x18)
        (author :full-affirmative s31x9)
        (author :full-affirmative s31x8)
        (author :full-negative s31h2)
        (root :modal author)
        (author :full-affirmative s32x4)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33i4)
        (author :full-affirmative s33x9)
        (author :strong-partial-affirmative s33x8)
        (author :full-affirmative s33h)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34x3)
        (author :full-affirmative s34x11)
        (author :full-affirmative s34x2)
        (author :neutral-affirmative s34x)
        (root :modal author)
        (author :full-affirmative s35x2)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36e)
        (author :full-affirmative s36e2)
        (author :full-affirmative s36x12)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36i3)
        (author :full-affirmative s36x5)
        (author :full-affirmative s36x4)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x2)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x2)
        (author :full-affirmative s38x3)
        (author :full-affirmative s38x5)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (author :full-affirmative s40x4)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x14)
        (author :full-affirmative s40x26)
        (author :full-affirmative s40x9))
    :coref ((s1i3 :same-entity s2i2)
        (s2i2 :same-entity s3i3)
        (s3i3 :same-entity s4i3)
        (s4i3 :same-entity s5i2)
        (s5i2 :same-entity s6i2)
        (s1c2 :same-entity s6c)
        (s6i2 :same-entity s7i2)
        (s7i2 :same-entity s8i2)
        (s8i2 :same-entity s9i2)
        (s9i2 :same-entity s10i2)
        (s10i2 :same-entity s12i3)
        (s12i3 :same-entity s13i2)
        (s13i2 :same-entity s14i2)
        (s14i2 :same-entity s15i3)
        (s15i3 :same-entity s16i3)
        (s18i2 :same-entity s19i2)
        (s19i2 :same-entity s20i2)
        (s20i2 :same-entity s21i2)
        (s21i2 :same-entity s22i2)
        (s22i2 :same-entity s23i2)
        (s23i2 :same-entity s24i2)
        (s24i2 :same-entity s25i3)
        (s25i3 :same-entity s26i2)
        (s26i2 :same-entity s27i2)
        (s27i2 :same-entity s28i2)
        (s28i2 :same-entity s31i2)
        (s31i2 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s32x4 :same-event s33t)
        (s33i2 :same-entity s34i2)
        (s34i2 :same-entity s36i2)
        (s35x2 :same-event s36x5)
        (s36x5 :same-event s36t)
        (s36i2 :same-entity s37i2)
        (s35x4 :same-entity s37x8)
        (s37i2 :same-entity s38i3)
        (s37i2 :same-entity s39i2)
        (s39i2 :same-entity s40i2)))

### Differences between run 1 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; implicit-predicate :aspect state; 考入-01 :ARG1 organization; organization; organization :name name
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长; consecutive :op5 团长; have-org-role-91 :ARG3 团长; 任-01 :duration 间; 间 ... (7 more)
  you have, the gold does not: 任-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 implicit-argument; have-org-role-91 :ARG3 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity; and :op2 任-01 ... (7 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 and; and :op1 委员; political-organization :ord and; and; and :op2 委员; and :op3 主席; have-org-role-91 :ARG2 organization; and :op4 理事; have-org-role-91 :ARG2 organization; organization; organization :name name ... (5 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91 :ARG1 individual-person; 委员 :ord and; have-org-role-91 :mod 同时; 同时; have-org-role-91 :mod 也; 也; have-org-role-91 :aspect state; and :op2 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :aspect state; and :op3 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 association ... (11 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :place 活动; 活动 :topic 庆典; 庆典 :mod 重大; 庆典 :mod 国家
  you have, the gold does not: 知名-01 :cause 担任-01; 担任-01 :place 活动; 活动 :mod 庆典; 活动 :mod 重大; 活动 :mod 国家
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 提出-01 :place 会议; 会议 :mod government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 提出-01 :frequency 连续 ... (5 more)
  you have, the gold does not: and; and :op1 提出-01; 立法-01 :aspect performance; 委员 :mod political-organization; political-organization; political-organization :name name; 提出-01 :mod 连续; 提出-01 :mod 都; 都; 提出-01 :place 上; 上; 上 :op1 会议; 会议 :mod political-organization; political-organization ... (5 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 成长-01 :ARG0 出生-01; 成长-01 :aspect performance
  you have, the gold does not: 成长-01 :ARG0 individual-person; 成长-01 :aspect process
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 参加-01 :ARG1 宣传队; 宣传队; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; 年级 :temporal 小学; between :op2 年级; 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor; 自学-01 :aspect endeavor ... (8 more)
  you have, the gold does not: 参加-01 :ARG1 队; 队; 队 :mod 学校; 队 :mod 宣传; 宣传; 参加-01 :temporal 时; 时; 时 :op1 年级; 年级 :ord and; and :op1 ordinal-entity; and :op2 ordinal-entity; ordinal-entity; ordinal-entity :value 4; 年级 :mod 小学 ... (9 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: individual-person :mod 幼年; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 为主-01 :ARG1 摸索-02; 摸索-02; 摸索-02 :ARG0 individual-person; 摸索-02 :aspect performance; 尽显-00 :ARG0 天赋; 音乐 ... (3 more)
  you have, the gold does not: 学习-01 :aspect process; and :op2 了解-01; 了解-01; 了解-01 :ARG0 individual-person; 了解-01 :ARG1 音乐; 了解-01 :aspect process; 为主-01 :ARG1 摸索; 摸索; 摸索 :possessor 自己; 自己; 为主-01 :temporal 幼年; 尽显-00 :ARG1 天赋; 尽显-00 :aspect performance
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and :op1 虚报-01; 虚报-01; 虚报-01 :ARG0 individual-person; 虚报-01 :ARG1 年龄; 虚报-01 :temporal 底; 虚报-01 :aspect performance; 报名-01 :ARG0 s9i2; s9i2; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程
  you have, the gold does not: and :op1 虚报-00; 虚报-00; 虚报-00 :ARG0 individual-person; 虚报-00 :ARG1 年龄; 虚报-00 :temporal 底; 虚报-00 :aspect performance; 报名-01 :ARG0 individual-person; 参加-01 :ARG1 工程兵; 工程兵
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 录取-01 :reason 满-02; 满-02 :ARG0 年龄
  you have, the gold does not: 录取-01 :cause 满-02; 满-02 :ARG0 individual-person; 要求 :mod 年龄
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; 招生-01; 招生-01 :ARG0 armed-organization; 招生-01 :aspect performance
  you have, the gold does not: and :op1 前往-01; 前往-01; 前往-01 :ARG0 armed-organization; 前往-01 :ARG1 province; 前往-01 :purpose 招生-00; 招生-00; 招生-00 :ARG0 armed-organization; 招生-00 :aspect performance; 前往-01 :temporal date-entity; 前往-01 :aspect performance
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 让-02 :ARG0 通知; 让-02; 让-02 :ARG1 individual-person; 让-02 :ARG2 体检-01; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 数; have-reason-91 :ARG2 空缺-01; 空缺-01; 空缺-01 :place 县 ... (17 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :cause 导致-01; 导致-01; 导致-01 :ARG0 咳嗽; 咳嗽; 导致-01 :ARG1 have-91; have-91; have-91 :ARG1 肺部; have-91 :ARG2 钙化点; have-91 :aspect state; 导致-01 :aspect performance; but-91 :ARG2 接到-01; 通知 :topic 体检-01 ... (12 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 满-02 :temporal 当时; 当时; 通过-03 :manner 顺利; consecutive :op2 考入-01; 努力 :possessor individual-person; 天赋 :possessor individual-person; 凭借-01 :aspect state
  you have, the gold does not: and :op1 通过-03; 通过-03 :mod 顺利; 通过-03 :temporal 后来; 后来; and :op2 考入-01; and
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :manner 正式; 正式; 开始-01 :temporal 后; 后; 后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 之前; 之前 :op1 离开-01; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 individual-person; 接触-01 :ARG1 乐器; 接触-01 :polarity -; 接触-01 :mod 完全; 完全; 接触-01 :temporal 前; 前; 前 :op1 离开-01; 家乡 :possessor individual-person; 接触-01 :aspect state
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01; 分配-01 :ARG0 老师; 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 分配-01 :temporal 后; 进入-01 :ARG1 军乐团; 军乐团; 分配-01 :aspect performance
  you have, the gold does not: 分-01; 分-01 :ARG0 老师; 分-01 :ARG1 individual-person; 分-01 :ARG2 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 individual-person; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect performance; 分-01 :temporal 后; 进入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "军乐团" ... (1 more)
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity ... (18 more)
  you have, the gold does not: but-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 学员; armed-organization :part 学员; exist-91 :ARG2 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; 不足-01 :aspect state; 时间 :mod 学习; 学习; 学习 :mod 专业; exist-91 :frequency 每天; exist-91 :mod 只 ... (19 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :reason 凭借-01; 凭借-01 :aspect state; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 学习-01 :duration 阶段; 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :place 院校; 学习-01 :aspect process; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: 脱颖而出-01 :place 考核; 阶段 :mod 学习; 学习; 学习 :mod 院校; 阶段 :mod and; and; and :op1 正规; and :op2 紧张
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive :op1 任-01; 任-01 :ARG1 and; and :op1 演奏员; have-org-role-91 :ARG3 演奏员; and :op2 指挥; have-org-role-91 :ARG3 指挥; and :op3 队长; have-org-role-91 :ARG3 队长; have-org-role-91 :ARG2 乐队; and :op4 团长; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; 先后; consecutive :op2 出任-01 ... (13 more)
  you have, the gold does not: and :op1 任-01; 任-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG3 consecutive; consecutive :op1 演奏员; consecutive :op2 指挥; consecutive :op3 队长; 队长 :mod 乐队; consecutive :op4 团长; and :op2 出任-00; 出任-00; 出任-00 :ARG0 individual-person; 出任-00 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person ... (10 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; 自办-01 :ARG1 association; 自办-01 :temporal date-entity; 自办-01 :aspect performance; consecutive :op2 推举-01; 推举-01 :ARG2 主席; 主席 :mod 首任; 首任; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 创办-01; 创办-01; 创办-01 :ARG0 implicit-argument; 创办-01 :ARG1 association; 创办-01 :mod 自; 自; 创办-01 :temporal date-entity; 创办-01 :aspect performance; and :op2 推举-01; 推举-01 :ARG2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 implicit-argument; have-org-role-91 :ARG2 association ... (6 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG1 show; show; show :name name; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"
  you have, the gold does not: 举办-01 :ARG1 展演; 展演; 展演 :mod 团队; 团队; 团队 :mod 管乐; 管乐; 团队 :mod 优秀; 优秀; 团队 :mod 非职业; 非职业; 展演 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 届 ... (4 more)
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 放到-01; 放到-01 :ARG0 individual-person; 放到-01 :ARG1 精力; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; 放到-01 :aspect performance; 普及-01 :cause 讲座; 普及-01 ... (23 more)
  you have, the gold does not: and :op1 放-00; 放-00; 放-00 :ARG0 individual-person; 放-00 :ARG1 精力; 精力 :quant 更多; 更多; 放-00 :ARG2 and; 推广-01 :aspect process; 普及-01 :aspect process; 放-00 :temporal 后; 放-00 :aspect performance; 讲座 :mod 普及; 普及; 普及 :mod 音乐 ... (17 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG1 and; have-org-role-91 :ARG3 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审"; have-org-role-91 :ARG3 主任; 担任-01 :aspect performance; 担任-01 :ARG1 评委 ... (19 more)
  you have, the gold does not: 担任-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 and; 执委 :mod 评审; 评审; 评审 :mod 资格; 资格; 担任-01 :mod 还; 还; 担任-01 :aspect state; 担任-01 :ARG1 have-org-role-91 ... (27 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 教授; 教授 :place 大学; and :op1 school; school; school :name name; and :op2 school; school; school :name name; and :op3 school; school; school :name name ... (12 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 大学; 大学 :quant at-least; at-least; at-least :op1 10; and :op1 university; university; university :name name; and :op2 university; university; university :name name; and :op3 university ... (15 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 政协 :mod 全国; 全国; consecutive :op2 进入-01; 进入-01 :purpose 参政-01; 参政-01; 参政-01 :ARG0 individual-person; 参政-01 :aspect activity ... (5 more)
  you have, the gold does not: and; and :op1 当选-01; 委员 :mod political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 委员 :ord ordinal-entity; and :op2 进入-01; 进入-01 :purpose 参政-00; 参政-00; 参政-00 :ARG0 individual-person; 参政-00 :aspect activity ... (7 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提案-01 :ARG0 individual-person; 立法-01 :aspect process; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国; 全国; 提出-01 :aspect performance
  you have, the gold does not: 立法-01 :aspect performance; 委员 :mod political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 提出-01 :mod 都; 都; 提出-01 :place 上; 上; 上 :op1 会议; 会议; 会议 :mod political-organization ... (6 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 出现-01 :ARG0 使用-01; 使用-01 :aspect performance; 出现-01 :ARG1 乱象; 速度 :mod 国歌; 情绪 :mod 国歌; 改变-01 :manner 随意; and :op1 嬉笑-00; 嬉笑-00; 嬉笑-00 :aspect performance; and :op2 打闹-00; 打闹-00; 打闹-00 :aspect performance; and :temporal 演唱-01; 演唱-01 :aspect performance ... (7 more)
  you have, the gold does not: 出现-01 :ARG0 乱象; 乱象 :topic 使用-01; 使用-01 :aspect process; 速度 :possessor 国歌; 情绪 :possessor 国歌; 改变-01 :mod 随意; and :op1 嬉笑-01; 嬉笑-01; 嬉笑-01 :aspect activity; and :op2 打闹-01; 打闹-01; 打闹-01 :aspect activity; and :temporal 时; 时 ... (9 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01; 作出-01 :ARG0 人; 作出-01 :ARG1 行为; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; or :op3 侮辱; 篡改-01 :end-state have-example-91; have-example-91; have-example-91 :ARG2 and; and :op1 歌 ... (9 more)
  you have, the gold does not: 作出-00; 作出-00 :ARG0 人; 作出-00 :ARG1 行为; 行为 :mod and; and :op1 不尊重; 不尊重; and :op2 亵渎; and :op3 侮辱; 篡改-01 :ARG2 and; and; and :op1 二奶歌; 二奶歌; and :op2 炒股歌; 炒股歌 ... (4 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 几; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; 力度 :mod 唱奏; 统一
  you have, the gold does not: and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :age 多; 多; 多 :op1 70; 音乐家 :unit 位; 位; 音乐家 :quant 1; 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 版本; 引用-01 :ARG0 报道-01; 报道-01 ... (27 more)
  you have, the gold does not: 新闻 :topic 发现-01; 音乐家 :age temporal-quantity; temporal-quantity; temporal-quantity :quant 70; temporal-quantity :unit 岁; 岁; 发现-01 :ARG1 have-91; have-91; have-91 :ARG1 版本; 曲谱 :mod 国歌; 引用-01 :place 报道; 报道; 报道 :mod 媒体; have-91 :ARG2 错误 ... (23 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 教育 :mod 国歌; 表示-01 :temporal 发表-01
  you have, the gold does not: 意识 :topic 国歌; 表示-01 :temporal 时; 时; 时 :op1 发表-01; 表示-01 :mod 还; 还
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 保护-01 :aspect process ... (14 more)
  you have, the gold does not: 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 and; identity-91 :ARG2 and; and; and :op1 声音; 声音 :possessor 国家; and :op2 标志; 声音 :possessor 国家; and :op2 受到-01; 受到-01 :ARG0 国歌; 保护-01 :aspect state; 受到-01 :aspect state; and :op3 保护-01 ... (5 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 主义 :topic 爱国; 故事 :topic country; country; country :name name; name; name :op1 "中国"; 渗透-01 :ARG0 and; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01; 立法-01 :aspect process
  you have, the gold does not: 主义 :mod 爱国; 故事 :mod 中国; 中国; 渗透-01 :ARG1 and; 渗透-01 :place 国歌; 渗透-01 :aspect state; 反映-02 :manner 立法-01; 立法-01 :aspect performance
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01 :ARG0 会议; 会议 :part political-organization; 表决-01 :ARG1 通过-01; 表决-01 :temporal date-entity; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity
  you have, the gold does not: 通过-01 :ARG0 会议; 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; political-organization :part 会议; 通过-01 :manner 表决-01; 通过-01 :temporal date-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: exist-91 :ARG1 中; 中; 中 :op1 国歌; 故事 :topic country; country; country :name name; name; name :op1 "中国"; exist-91 :ARG1 中; 立法-01 :temporal 终于; 国歌 :possessor person; person; person :refer-person 1st; person :refer-number plural ... (1 more)
  you have, the gold does not: exist-91 :ARG1 国歌; 故事 :mod 中国; 中国; exist-91 :ARG1 国歌; 喝彩-01 :ARG0 individual-person; 国歌 :possessor 我们; 我们; 立法-01 :mod 终于; 写下-01 :mod 也; 也
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 individual-person; 呼吁-01 :ARG2 让-02; 让-02; 让-02 :ARG1 孩子; 让-02 :ARG2 喜欢-01; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上; 呼吁-01 :aspect performance
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 individual-person; 呼吁-02 :ARG1 喜欢-01; 呼吁-02 :place 上; 上; 上 :op1 会; 会; 呼吁-02 :mod 也; 也; 呼吁-02 :mod 曾; 曾; 呼吁-02 :aspect performance
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; award; award :name name; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; 评为-01 :aspect performance; 评为-01 :temporal date-entity; 评选-01 :ARG0 magazine; magazine ... (7 more)
  you have, the gold does not: and :op1 评选-01; 评选-01 :ARG1 青年; 青年; 青年 :mod 杰出; 杰出; 青年 :mod 十大; 十大; 青年 :place city; city; city :name name; 青年 :ord ordinal-entity; 评选-01 :temporal date-entity; 评选-01; 评选-01 :ARG0 newspaper ... (7 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name
  you have, the gold does not: 授予-01 :ARG0 organization; organization; organization :name name; name :op2 "总"; name :op3 "政治部"
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :place 军中; 指挥 :ord ordinal-entity; 为-01 :mod 曾; 为-01 :aspect state; and :op2 称-01 ... (50 more)
  you have, the gold does not: and :op1 评价-01; 评价-01; 评价-01 :ARG0 newspaper; 评价-01 :ARG1 individual-person; 评价-01 :manner 题; 题 :mod 指挥; 青年 :ord ordinal-entity; 青年 :place 军中; 评价-01 :mod 曾; 评价-01 :aspect performance; and :op2 称-00; 称-00; 称-00 :ARG0 newspaper; 称-00 :ARG1 individual-person ... (45 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (author :full-affirmative 届(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (出生-01(s6) :after 成长-01(s6)); (city(s1) :same-entity city(s6)); (参加-01(s7) :overlap 开始-01(s7)); (author :neutral-affirmative 演奏-01(s7)); (为主-01(s8) :overlap 了解-02(s8)); (为主-01(s8) :overlap 摸索-02(s8)); (为主-01(s8) :after 尽显-00(s8)); (author :full-affirmative 了解-02(s8)); (author :full-affirmative 音乐(s8)); (author :full-affirmative 摸索-02(s8)); (底(s9) :overlap 虚报-01(s9)); (虚报-01(s9) :overlap 报名-01(s9)) ... (170 more)
  you have, the gold does not: (document-creation-time :before 考入-01(s1)); (考入-01(s1) :overlap 毕业-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 任-01(s2)); (date-entity(s2) :overlap 任-01(s2)); (document-creation-time :overlap 任-01(s2)); (author :full-affirmative 任-01(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (document-creation-time :overlap have-org-role-91(s3)); (have-org-role-91(s3) :overlap have-org-role-91(s3)); (have-org-role-91(s3) :overlap have-org-role-91(s3)); (have-org-role-91(s3) :overlap have-org-role-91(s3)); (have-org-role-91(s3) :overlap 享受-01(s3)); (author :full-affirmative have-org-role-91(s3)); (document-creation-time :before 知名-01(s4)); (知名-01(s4) :overlap 担任-01(s4)); (document-creation-time :before 提出-01(s5)); (提出-01(s5) :after 当选-01(s5)); (date-entity(s5) :overlap 当选-01(s5)); (提出-01(s5) :overlap 成为-01(s5)); (提案-01(s5) :overlap 提出-01(s5)); (political-organization(s5) :same-entity political-organization(s5)); (political-organization(s3) :same-entity political-organization(s5)); (document-creation-time :before 出生-01(s6)); (出生-01(s6) :before 成长-01(s6)); (city(s6) :same-entity city(s1)); (参加-01(s7) :before 开始-01(s7)) ... (185 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; 指挥 :mod 国家; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; implicit-predicate :aspect state; 考入-01 :ARG1 organization; organization ... (1 more)
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :place country; 一级 :mod 国家; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长; consecutive :op5 团长; have-org-role-91 :ARG3 团长; 任-01 :duration 间; 间 ... (7 more)
  you have, the gold does not: 任-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 implicit-argument; have-org-role-91 :ARG3 and; and; and :op1 演奏员; and :op2 指挥; and :op3 队长; and :op4 团长; and :op5 团长; have-org-role-91 :aspect state; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity ... (9 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 and; and :op1 委员; political-organization :ord and; and; and :op2 委员; and :op3 主席; and :op4 理事; have-org-role-91 :ARG2 organization; organization; organization :name name; identity-91 :aspect state ... (6 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91 :ARG1 individual-person; 委员 :ord and; have-org-role-91 :mod 同时; 同时; have-org-role-91 :aspect state; and :op2 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :aspect state; and :op3 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 association; association; association :name name ... (7 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :place 活动; 活动 :topic 庆典; 担任-01 :aspect performance
  you have, the gold does not: 知名-01 :cause 担任-01; 演奏-01 :place 活动; 活动 :mod 庆典; 担任-01 :aspect habitual
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 提出-01 :place 会议; 会议 :mod government-organization; government-organization; government-organization :name name; 当选-01 :ARG1 委员; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 提出-01 :frequency 连续; consecutive :op2 成为-01 ... (2 more)
  you have, the gold does not: and; and :op1 提出-01; 立法-01 :aspect performance; 当选-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; have-org-role-91 :aspect state; 提出-01 :mod 连续; 提出-01 :mod 都; 都; 提出-01 :place 上; 上 ... (7 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 成长-01 :ARG0 出生-01; 成长-01 :aspect performance
  you have, the gold does not: 成长-01 :ARG0 individual-person; 成长-01 :aspect process
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: and :op1 参加-01; 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; between :op2 年级; 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor ... (19 more)
  you have, the gold does not: consecutive; consecutive :op1 参加-01; 宣传队 :mod 学校; 参加-01 :temporal 时; 时; 时 :op1 年级; 年级 :op1 and; and :op1 三; 三; and :op2 四; 四; 年级 :place 小学; 参加-01 :aspect performance; consecutive :op2 自学-01 ... (12 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: individual-person :mod 幼年; 学习-01 :aspect performance; and :op2 了解-02; 了解-02; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 为主-01 :ARG1 摸索-02; 摸索-02; 摸索-02 :ARG0 individual-person; 摸索-02 :aspect performance; 尽显-00 :temporal 之后; 之后 ... (1 more)
  you have, the gold does not: 学习-01 :aspect activity; and :op2 了解; 了解; 了解 :ARG0 individual-person; 了解 :ARG1 音乐; 为主-01 :ARG1 摸索; 摸索; 摸索 :possessor individual-person; 为主-01 :temporal 幼年; 为主-01 :mod 主要; 主要; 尽显-00 :aspect performance
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: and :op1 虚报-01; 虚报-01; 虚报-01 :ARG0 individual-person; 虚报-01 :ARG1 年龄; 虚报-01 :temporal 底; 虚报-01 :aspect performance; 报名-01 :ARG0 s9i2; s9i2; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程
  you have, the gold does not: and :op1 虚报-00; 虚报-00; 虚报-00 :ARG0 individual-person; 虚报-00 :ARG1 年龄; 虚报-00 :temporal 底; 虚报-00 :aspect performance; 报名-01 :ARG0 individual-person; 参加-01 :ARG1 工程兵; 工程兵
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 录取-01 :reason 满-02; 满-02 :ARG0 年龄
  you have, the gold does not: 录取-01 :cause 满-02; 满-02 :ARG0 individual-person; 要求 :mod 年龄
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; 招生-01; 招生-01 :ARG0 armed-organization; 招生-01 :aspect performance; exist-91 :ARG1 city; city; city :name name; name ... (4 more)
  you have, the gold does not: and :op1 前往-01; 前往-01; 前往-01 :ARG0 armed-organization; 前往-01 :ARG1 province; 前往-01 :purpose 招生-00; 招生-00; 招生-00 :ARG0 armed-organization; 招生-00 :aspect performance; 前往-01 :temporal date-entity; 前往-01 :aspect performance; exist-91 :ARG1 高密; 高密; 高密 :mod 整个; 名额 :mod 只有 ... (1 more)
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 让-02 :ARG0 通知; 让-02; 让-02 :ARG1 individual-person; 让-02 :ARG2 体检-01; 体检-01; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 体检-01 :aspect performance; 数; have-reason-91 :ARG2 空缺-01 ... (17 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :cause exist-91; exist-91 :ARG1 肺部; exist-91 :ARG2 钙化点; exist-91 :cause 咳嗽; 咳嗽; but-91 :ARG2 接到-01; 通知 :purpose 体检-00; 体检-00; 体检-00 :ARG0 individual-person; 体检-00 :mod 再次; 体检-00 :aspect performance; 接到-01 :reason 空缺-00 ... (9 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 满-02 :temporal 当时; 当时; 通过-03 :manner 顺利; consecutive :op2 考入-01; 努力 :possessor individual-person; 天赋 :possessor individual-person
  you have, the gold does not: and :op1 通过-03; 通过-03 :mod 顺利; 通过-03 :temporal 后来; 后来; and :op2 考入-01; and
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01; 开始-01 :ARG0 individual-person; 开始-01 :ARG1 学习-01; 学习-01 :aspect process; 开始-01 :mod 才; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :mod 才; 学习-01 :mod 开始; 开始; 学习-01 :manner 正式; 正式; 学习-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 学习-01 :aspect activity
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 individual-person; 接触-01 :ARG1 乐器; 接触-01 :polarity -; 接触-01 :mod 完全; 完全; 接触-01 :temporal 之前; 接触-01 :aspect state
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person
  you have, the gold does not: 分配-01 :ARG1 individual-person; 分配-01 :ARG2 吹奏-00; 吹奏-00 :aspect performance
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; armed-organization; armed-organization :name name; name :op1 "解放军"; name :op2 "军乐团"; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业 ... (25 more)
  you have, the gold does not: but-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 学员; 学员 :mod 军乐团; 军乐团; exist-91 :ARG2 时间; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; 不足-01 :aspect state; 时间 :mod 学习; 学习; 学习 :mod 专业; exist-91 :frequency 每天 ... (20 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :reason 凭借-01; 凭借-01 :aspect state; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: consecutive :op1 脱颖而出-01; 脱颖而出-01; 脱颖而出-01 :ARG0 individual-person; 脱颖而出-01 :ARG1 考核; 脱颖而出-01 :aspect performance; 学习-01 :duration 阶段; 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :place 院校; 学习-01 :aspect process; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: consecutive :op1 脱颖而出-00; 脱颖而出-00; 脱颖而出-00 :ARG0 individual-person; 脱颖而出-00 :place 考核; 脱颖而出-00 :aspect performance; 阶段 :mod 学习; 学习; 学习 :mod 院校; 阶段 :mod and; and; and :op1 正规; and :op2 紧张; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive :op1 任-01; 任-01 :ARG1 and; and :op1 演奏员; have-org-role-91 :ARG3 演奏员; and :op2 指挥; have-org-role-91 :ARG3 指挥; and :op3 队长; have-org-role-91 :ARG3 队长; have-org-role-91 :ARG2 乐队; and :op4 团长; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; 先后; consecutive :op2 出任-01 ... (10 more)
  you have, the gold does not: and :op1 任-01; 任-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG3 consecutive; consecutive :op1 演奏员; consecutive :op2 指挥; consecutive :op3 队长; 队长 :mod 乐队; consecutive :op4 团长; have-org-role-91 :aspect state; and :op2 出任-01; 出任-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :aspect state ... (9 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; implicit-argument; 自办-01 :ARG1 association; 自办-01 :temporal date-entity; 自办-01 :aspect performance; 推举-01 :ARG1 implicit-argument; 推举-01 :ARG2 主席; 推举-01 :temporal date-entity
  you have, the gold does not: consecutive :op1 创办-01; 创办-01; 创办-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 创办-01 :ARG1 association; 创办-01 :temporal date-entity; 创办-01 :mod 自; 自; 创办-01 :aspect performance; 推举-01 :ARG1 individual-person; 推举-01 :ARG2 have-org-role-91; have-org-role-91 ... (4 more)
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG1 show; show; show :name name; name :op2 "首届"; name :op3 "非职业"; name :op4 "优秀"; name :op5 "管乐"; name :op6 "团队"; name :op7 "展演"
  you have, the gold does not: 举办-01 :ARG1 event; event; event :name name; name :op2 "非职业"; name :op3 "优秀"; name :op4 "管乐"; name :op5 "团队"; name :op6 "展演"; event :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 届; 届
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: and :op1 放到-01; 放到-01; 放到-01 :ARG0 individual-person; 放到-01 :ARG1 精力; 精力 :quant 精力; 精力; 放到-01 :ARG2 and; and :op1 推广-01; 推广-01; 推广-01 :ARG0 individual-person; 推广-01 :ARG1 管乐; 推广-01 :aspect performance; and :op2 普及-01; 普及-01 ... (31 more)
  you have, the gold does not: and :op1 放到-00; 放到-00; 放到-00 :ARG0 individual-person; 放到-00 :ARG1 精力; 精力 :mod 更多; 更多; 放到-00 :ARG2 and; and :op1 推广; 推广; 推广 :ARG1 管乐; and :op2 普及; 普及; 普及 :ARG1 管乐; 放到-00 :temporal 后 ... (21 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG1 and; have-org-role-91 :ARG3 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军"; name :op2 "艺术"; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审" ... (28 more)
  you have, the gold does not: 担任-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 评审; 评审; 评审 :mod 资格; 资格; 评审 :mod 系列; 系列; 系列 :mod 艺术; 艺术; 艺术 :mod 解放军; 解放军; 系列 :mod 音乐专业; 音乐专业 ... (33 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 教授; 教授 :place 大学; and :op1 school; school; school :name name; and :op2 school; school; school :name name; and :op3 school; school; school :name name ... (12 more)
  you have, the gold does not: and :op1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 大学; and :op1 university; university; university :name name; and :op2 university; university; university :name name; and :op3 university; university; university :name name; have-org-role-91 :ARG3 教授 ... (8 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: 当选-01 :ARG1 委员; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 政协 :mod 全国; 全国; 进入-01 :purpose 参政-01; 参政-01; 参政-01 :ARG0 individual-person; 参政-01 :aspect activity; consecutive :op3 连任-01; 连任-01; 连任-01 :ARG0 individual-person; 连任-01 :temporal date-entity ... (1 more)
  you have, the gold does not: 当选-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 委员 :ord ordinal-entity; have-org-role-91 :aspect state; 进入-01 :purpose 参政-00; 参政-00; 参政-00 :ARG0 individual-person; 参政-00 :aspect activity ... (5 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提案-01 :ARG0 individual-person; 立法-01 :aspect process; 当选-01 :ARG1 委员; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国; 全国; 提出-01 :aspect performance
  you have, the gold does not: 立法-01 :aspect performance; 当选-01 :ARG1 have-org-role-91; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; have-org-role-91 :aspect state; 提出-01 :mod 都; 都; 提出-01 :place 上; 上 ... (9 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 出现-01 :ARG0 使用-01; 使用-01 :aspect performance; 速度 :mod 国歌; 情绪 :mod 国歌; 嬉笑-00 :aspect performance; 打闹-00 :aspect performance; and :temporal 演唱-01; 演唱-01 :aspect performance; 播放-01 :aspect performance; 播放-01 :place or; or; or :op1 婚丧; or :op2 活动; 活动 :topic 商业 ... (1 more)
  you have, the gold does not: 乱象 :mod 使用-01; 使用-01 :aspect state; and :possessor 国歌; 嬉笑-00 :aspect activity; 打闹-00 :aspect activity; and :temporal 时; 时; 时 :op1 演唱-01; 演唱-01 :aspect activity; 播放-01 :place and; and; and :op1 婚丧; and :op2 活动; 活动 :mod 商业 ... (2 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01; 作出-01 :ARG0 人; 作出-01 :ARG1 行为; 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; or :op3 侮辱; 侮辱 :mod 甚至; 行为 :example 篡改-01; 篡改-01 :end-state have-example-91; have-example-91 ... (11 more)
  you have, the gold does not: 作出-00; 作出-00 :ARG0 人; 作出-00 :ARG1 行为; 行为 :mod and; and :op1 不尊重; 不尊重; and :op2 亵渎; and :op3 侮辱; and :mod 甚至; 作出-00 :ARG2 国歌; 作出-00 :example 篡改-01; 篡改-01 :ARG2 and; and; and :op1 二奶歌 ... (6 more)
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 几; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; have-mod-91 :aspect state; have-mod-91 :polarity -; 方面 :example and; 力度 :mod 唱奏; 统一
  you have, the gold does not: and :op2 统一-01; 统一-01; 统一-01 :ARG1 版本; 统一-01 :polarity -; 统一-01 :aspect state; 方面 :op1 and
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: and :op1 看到-01; 看到-01; 看到-01 :ARG0 individual-person; 看到-01 :ARG1 新闻; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :age 多; 多; 多 :op1 70; 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 版本; 引用-01 :ARG0 报道-01 ... (24 more)
  you have, the gold does not: and :op1 看到-00; 看到-00; 看到-00 :ARG0 individual-person; 看到-00 :ARG1 新闻; 新闻 :topic 发现-01; 音乐家 :age temporal-quantity; temporal-quantity; temporal-quantity :quant 70多; temporal-quantity :unit 岁; 岁; 发现-01 :ARG1 have-91; have-91; have-91 :ARG1 版本; 曲谱 :mod 国歌 ... (24 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 存在-01 :temporal 当时; 存在-01 :aspect state; 表示-01 :temporal 发表-01; 表示-01 :aspect state
  you have, the gold does not: 表示-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 意识; 意识 :possessor 国歌; exist-91 :ARG2 问题; exist-91 :temporal 当时; exist-91 :mod 也; exist-91 :aspect state; 表示-01 :temporal 时; 时; 时 :op1 发表-01; 表示-01 :mod 还; 还; 表示-01 :aspect performance
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 保护-01 :aspect process; 受到-01 :aspect performance ... (14 more)
  you have, the gold does not: 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 立法-01; 保护-01 :aspect performance; 立法-01 :cause and; identity-91 :ARG2 and; and; and :op1 声音; 声音 :possessor 国家; and :op2 标志; 声音 :possessor 国家; and :op2 受到-01; 受到-01 :ARG0 国歌; 保护-01 :aspect performance ... (4 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; 故事 :topic country; country; country :name name; name; name :op1 "中国"; 渗透-01 :ARG0 and; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01; 立法-01 :aspect process
  you have, the gold does not: 反映-02 :ARG0 立法-01; 立法-01 :aspect performance; 情结 :mod 爱国主义; 爱国主义; 故事 :mod 中国; 中国; 渗透-01 :ARG1 and; 渗透-01 :place 国歌; 渗透-01 :aspect state
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01; 表决-01 :ARG0 会议; 会议 :part political-organization; 表决-01 :ARG1 通过-01; 表决-01 :aspect performance; 表决-01 :temporal date-entity; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity
  you have, the gold does not: 通过-01 :ARG0 会议; 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; political-organization :part 会议; 通过-01 :manner 表决-00; 表决-00; 表决-00 :aspect performance; 通过-01 :temporal date-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: exist-91 :ARG1 中; 中; 中 :op1 国歌; 故事 :topic country; country; country :name name; name; name :op1 "中国"; exist-91 :ARG1 中; and :op3 喝彩-01; 喝彩-01; 喝彩-01 :ARG1 立法-01; 立法-01 :temporal 终于; 国歌 :possessor person ... (5 more)
  you have, the gold does not: exist-91 :ARG1 国歌; 故事 :mod 中国; 中国; exist-91 :ARG1 国歌; and :op3 喝彩-00; 喝彩-00; 喝彩-00 :ARG0 implicit-argument; implicit-argument; 喝彩-00 :ARG1 立法-01; 国歌 :possessor 我们; 我们; 立法-01 :mod 终于; 喝彩-00 :aspect performance; 写下-01 :mod 也 ... (1 more)
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 individual-person; 呼吁-01 :ARG2 让-02; 让-02; 让-02 :ARG1 孩子; 让-02 :ARG2 喜欢-01; 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上; 呼吁-01 :aspect performance
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 individual-person; 呼吁-02 :ARG1 喜欢-01; 呼吁-02 :place 上; 上; 上 :op1 会; 会; 呼吁-02 :mod 也; 也; 呼吁-02 :mod 曾; 曾; 呼吁-02 :aspect performance
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: and :op1 评为-01; 评为-01; 评为-01 :ARG1 individual-person; 评为-01 :ARG2 award; award; award :name name; name :op2 "十大"; name :op3 "杰出"; name :op4 "青年"; award :ord ordinal-entity; 评为-01 :aspect performance; 评为-01 :temporal date-entity; 评选-01 :ARG0 magazine; magazine ... (7 more)
  you have, the gold does not: and :op1 获评-00; 获评-00; 获评-00 :ARG0 individual-person; 获评-00 :ARG1 青年; 青年; 青年 :ord ordinal-entity; 青年 :mod 杰出; 杰出; 青年 :quant 十大; 十大; 青年 :place city; city; city :name name; 获评-00 :temporal date-entity ... (7 more)
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 名师 :mod 德艺双馨; 名家 :mod 德艺双馨
  you have, the gold does not: 授予-01 :ARG0 organization; organization; organization :name name; name :op2 "总"; name :op3 "政治部"; and :mod 德艺双馨
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: and :op1 评价-02; 评价-02; 评价-02 :ARG0 newspaper; 评价-02 :ARG1 individual-person; 评价-02 :aspect performance; 评价-02 :instrument 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 军中; 指挥 :ord ordinal-entity ... (51 more)
  you have, the gold does not: and :op1 评价-01; 评价-01; 评价-01 :ARG0 newspaper; 评价-01 :ARG1 individual-person; 评价-01 :manner 题; 题 :name name; name; name :op1 "军中"; name :op2 "第一"; name :op3 "青年"; name :op4 "指挥"; 评价-01 :mod 曾; 评价-01 :aspect performance; and :op2 称-02 ... (42 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (author :full-affirmative 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative 届(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (知名-01(s4) :before 担任-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)); (author :full-affirmative 立法-01(s5)); (出生-01(s6) :after 成长-01(s6)); (city(s1) :same-entity city(s6)); (参加-01(s7) :overlap 开始-01(s7)); (开始-01(s7) :overlap 自学-01(s7)); (开始-01(s7) :overlap 演奏-01(s7)); (author :full-affirmative 开始-01(s7)); (author :neutral-affirmative 演奏-01(s7)); (为主-01(s8) :overlap 学习-01(s8)) ... (197 more)
  you have, the gold does not: (document-creation-time :before 毕业-01(s1)); (document-creation-time :before 考入-01(s1)); (考入-01(s1) :after 毕业-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 任-01(s2)); (date-entity(s2) :overlap 任-01(s2)); (document-creation-time :overlap 任-01(s2)); (任-01(s2) :before 任-01(s2)); (author :full-affirmative 任-01(s2)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap have-org-role-91(s3)); (document-creation-time :overlap 享受-01(s3)); (享受-01(s3) :after 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (individual-person(s1) :same-entity individual-person(s3)); (document-creation-time :before 担任-01(s4)); (document-creation-time :before 提出-01(s5)); (当选-01(s5) :before 提出-01(s5)); (date-entity(s5) :overlap 当选-01(s5)); (提出-01(s5) :before 成为-01(s5)); (提案-01(s5) :overlap 提出-01(s5)); (国歌(s4) :same-entity 国歌(s5)); (document-creation-time :before 出生-01(s6)); (出生-01(s6) :before 成长-01(s6)); (参加-01(s7) :before 自学-01(s7)) ... (154 more)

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
