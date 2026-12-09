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

- **Use PropBank numbered arguments.** Look up every predicate and use the `:ARG0`/`:ARG1`/`:ARG2` numbers that PropBank gives. Never put `:actor`, `:theme`, `:undergoer`, `:experiencer`, `:recipient`, `:goal` or `:source` on a predicate whose roleset numbers that participant.
- **Never invent concepts or placeholders.** For example, `have-reason-91-placeholder` is not allowed. Every concept must be a real word, a PropBank sense or an abstract concept from the specification.
- **Senses: always run the lookup, and use `-01` (or the right sense) whenever PropBank has the lemma.**
  - 限于-01 (ARG0 theme, ARG1 range) and 限于-02 (ARG0 thing limited, ARG1 theme, ARG2 predicate).
  - 服务-01, 来自-01 (ARG0 the thing, ARG1 the source), 发放-01, 引入-01, 担任-01, 满足-01, 顶替-01, 改革-01, 介乎-01, 迎合-01, 配合-01, 采用-01, 无意-01, 入学-01, 别具一格-01, 不得人心-01, 好玩-01, 连线-01.
  - 收礼-01, 半倒-01, 促进-01, 做好-01, 倒塌-01, 罹难-01, 受伤-01 (the one who dies or is injured is :ARG0).
  - 加入: 加入-01 = join (加入 队伍 / 组织; ARG0 joiner, ARG1 group). 加入-02 = add something into something (ARG0 agent, ARG1 theme, ARG2 what it is added into).
  - 设-01 (ARG1 thing set up, ARG3 location). 追溯-02 (ARG0 thing, ARG1 what it goes back to). 属-02 (ARG0 owner, ARG1 what belongs).
  - 定价-01: ARG0 the thing priced, ARG1 the price. 下跌-01: ARG0 the thing, ARG1 the extent. 搭载-01: ARG0 carrier, ARG1 what it carries. 配有-01: ARG0 thing equipped, ARG1 equipment. 提及-01: ARG0 agent, ARG1 thing mentioned, ARG2 the text where it is mentioned. 导致-01: ARG0 cause, ARG1 result. 痛苦-01: ARG0 the one suffering, ARG1 the cause. 给-01: ARG0 giver, ARG1 thing given, ARG2 receiver.
  - 视 X 为 Y → 视-02 (ARG0 considerer, ARG1 X, ARG2 Y).
  - 批准 X 为 / 做 Y → 批准-02; plain 批准 X → 批准-01.
  - 当选-01: ARG0 the person elected, ARG1 the position.
  - 令-01: ARG0 causer, ARG1 causee, ARG2 predicate.
  - 允许-01: ARG0 allower, ARG1 allowed party, ARG2 the allowed act.
  - Earlier documents: 指出-01, 开火-01, 投诉-01, 饶恕-01, 行动-01, 援助-01, 空袭-01, 袭击-01, 废除-01, 执政-01, 同-01.
  - Weather and disaster vocabulary (both runs used -00 where PropBank has the lemma):
    - 隔-01: ARG0 the thing separated, ARG1 what separates (一 河 之 隔 的 深圳 → (city :ARG0-of (隔-01 :ARG1 (河 :quant 1)))).
    - 开往-01: ARG0 the vehicle, ARG1 the source, ARG2 the goal.
    - 残留-01, 倾泻-01 (ARG1 what pours), 浸-01 (ARG2 what it is soaked in), 政变-01, 至今-01, 精良-01 (ARG0 thing described), 开小差-01, 提早-01 (ARG2 the amount), 联合-01 (联合 起来 → ARG0 the parties), 控制-01.
    - 降 暴雨 → 降-01 :ARG1 暴雨.
  - 形容 X 是 / 为 Y → 形容-03 (:ARG0 describer, :ARG1 X, :ARG2 Y). Plain 形容 X → 形容-01.
  - Use `-00` only after the lookup comes back empty: 遇袭-00, 送院-00, 停驶-00, 失联-00, 移除-00, 外宿-00, 相隔-00, 建坊-00, 回放-00, 告吹-00, 开考-00, 重考-00, 染疫-00, 不战而降-00 (one node: do not split it into 投降 + 战).
  - Use the lemma as written when PropBank has it: 改为-01 (not 改-01; ARG1 thing changed, ARG2 what it becomes), 写道-01, 购自-01, 迁至-01, 自制-01, 不治身亡-01, 致力于-01.
- **Verb plus complement written as two tokens:** look up the joined form. If PropBank has it, use it: 贴 出 → 贴出-01 (ARG0 agent, ARG1 thing posted, ARG2 place). This is the only exception to the rule against joining tokens.
- **A verb compound that PropBank lacks, but whose verb part it has, becomes that verb.**
  - 获批 → 批-01 (:ARG1 申请).
  - 批予 → (批-01 :ARG1 (予-01 :ARG2 recipient)).
  - 售予 → 售-01 :ARG2 buyer.
  - 掉往 / 调往 → 调往-01.
  - 启播 → (启-01 :ARG1 (播-01)).
  - The gold splits these flood nouns: 水浸 → `(浸-01 :ARG2 (水))`; 山泥 倾泻 → `(倾泻-01 :ARG1 (山泥))`, both with aspect process.
  - Do not split other single noun tokens.
- **Light verbs:** 做出 决定 → 决定-01 (:ARG0 the decider); no node for 做出.
- **Aspectual verbs 开始 / 继续 + verb:** the main verb is the head, and the aspectual verb attaches to it as `:ARG1-of`.
  - 缅军 开始 面临 问题 → `(面临-01 :ARG0 … :ARG1 (问题) :ARG1-of (开始-01 :aspect performance))`.
  - 继续 进行 → `(进行-01 :ARG1-of (继续-01))`.
  - Never `:mod 开始`, and do not make 开始 the root.
- **Chinese adjectival rolesets put the thing described as `:ARG0`.** Check the lookup each time.
  - 大-01 :ARG0 雨势; 有限-01 :ARG0 数目; 同-01 :ARG0 形式; 薄-01 :ARG0 坯饼; 困难-01 :ARG0 X; 均匀-01 :ARG0 比例; 相同-01 / 一样-01 :ARG0 the entities compared; 精良-01 :ARG0 X.
  - 长达-01 :ARG0 距离 :ARG1 distance-quantity; 离-02 :ARG0 车 :ARG1 位置 :ARG2 distance.
  - 容易 / 易 + verb is the predicate, not :mod: (容易-01 :ARG0 学生 :ARG1 (感冒-01)).
  - Exceptions: 高-02 takes :ARG1; 少-01 takes :ARG1 for the thing that is small in quantity.
  - 位于-01 :ARG0 entity :ARG1 place. 下 暴雨 → 下-05 :ARG0 暴雨.
  - 浸泡-01 :ARG1 thing soaked :ARG2 the water: 洪水 浸泡 扶手 电梯 → (浸泡-01 :ARG1 电梯 :ARG2 洪水). Both runs wrongly made 洪水 the :ARG0.
- **Copulas and possession.**
  - 是 / 为 / 即 / 是指 (X is Y) → `identity-91` :ARG1 X :ARG2 Y. Never `have-role-91`.
  - An appositive, a parenthetical gloss or a name given in its original language also goes through identity-91:
    - (company "新 时代 传媒 集团" :ARG1-of (identity-91 :ARG2 (公司 :mod 子 :part company "新 时代 集团")));
    - 装置 "Apple Vision Pro" → (装置 :ARG1-of (identity-91 :ARG2 (product :name …)));
    - 费尔南德斯 （Víctor Manuel Fernández） → (person :ARG1-of (identity-91 :ARG2 (person :name "Víctor" "Manuel" "Fernández"))).
  - An abbreviation in brackets after an organization name (联合国 （UN）) is added to the same name as further `:opN`: `:op1 "联合国" :op2 "UN"`. Do not use a second node with identity-91.
  - 拥有 / 具有 → `have-91`, never 拥有-01. Both runs wrote 拥有-01.
  - 某地 有 N 座 X (a place) → exist-91.
  - An object that has something on one of its parts or sides (头盔 的 正面 有 荧幕; 硬币 周围 有 花环) → `(have-91 :ARG1 头盔 :ARG2 荧幕 :place (正面))`. The side is `:place` on the clause; it is not the ARG1 of exist-91.
  - Likewise 硬币 正面 刻有 X → (刻有-01 :ARG1 硬币 :ARG2 X :place (正面)).
  - 有 before an indefinite subject (有 学校 强制…, 有 学生 发 视频, 有 家长 投诉) → `(学校 :quant (有))`, not exist-91. Do not drop it.
- **Prices.**
  - A price given for a product (…，定价 3,499 美元; 价格 为 X) goes on the product: `(装置 :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元))))`.
  - Do not make the price a separate `and` clause, or identity-91 with 价格.
  - A total (共 5.6 万元) → `:ARG1-of (identity-91 :ARG2 (monetary-quantity …))` on the donated amount.
- **Material:** 银质 / 铜质 / 金质 X → `(X :material (银质))`, not :mod.
- **Negation written inside a word becomes the positive predicate plus `:polarity -`.**
  - 不同 → 同-01 :polarity -; 不可 饶恕 → 饶恕-01 :polarity -; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -; 不解 → 解 :polarity -.
  - 无需 上班 → (上班-01 :polarity -), with no 需要 node. 无法 预告 → (预告-01 :polarity -), with no 无法 node. A plain 需要 + verb keeps 需要-01.
  - Exception: 无意 has its own roleset, 无意-01.
- **One graph per sentence line.**
  - A line with one sentence and several clauses gets one `and` (or `consecutive` / `but-91` / have-concession-91) root, with every clause under it.
  - A line with two sentences (two 。) → `(and :snt1 (and …clauses of sentence 1…) :snt2 (and …clauses of sentence 2…))`. The gold did this twice.
  - Never `multi-sentence`, never `and-but`, never a second top-level node.
- **Never write any of these inside sentence graphs:**
  - `:poss`, `:domain`, `:location`, `:modal-strength`;
  - `between`, `date-interval`, `relative-position`;
  - `:season` for 年底 / 初;
  - English concepts such as before / after / night;
  - aspect particles 了 / 着 / 过 as nodes.
  - Write `:possessor` for a possessor, usually from the possessed thing: (牌照 :possessor company).
- **Every concept is a node with its own variable:** `:mod (x / 主)`, `:manner (x / 轮流)`, `:quant (x / 一些)`, `:ARG3 (x / 父)`, `:time (x / 23h00m)`. Only digits, `-` / `+`, quoted name strings and attribute values may stand bare. Run 2 wrote `:time (h23m00)` with no variable; that is invalid.
- **Never join space-separated tokens into one concept, and never split a single token.** The exceptions are verb plus complement and the 水浸 / 山泥 倾泻 cases above.
  - Run 2 still joined tokens: 极端情况, 五百年一遇, 山泥倾泻, 政务司司长, 反政变, 多区.
  - 发挥 失常 → (发挥-01 :manner (失常)), not 发挥失常-00.
  - 流通 程度 → two nodes, not 流通程度. 中学 时代 → (时代 :mod 中学). 人工 智能 → (智能 :mod 人工). 首席 雕刻师 → (雕刻师 :mod 首席).
  - 有线 电视 → (电视 :mod 有线); 收费 电视 牌照 → (牌照 :mod (电视 :mod 收费)); 人道 援助 → (援助-01 :mod 人道); 种族 灭绝 罪 → (罪 :mod (灭绝-01 :ARG1 种族)); 国会 办公室 → (办公室 :mod 国会).
  - Single tokens stay one node: 新闻节目, 该台, 贞孝节烈, 两年, 次年, 今后, 婚后, 近年来, 重灾区, 邻国, 每小时.
  - Exception the gold makes: the token 这种 before a noun → `:mod (这) :unit (种)`.
- **Classifiers become `:unit` on the counted noun, with the number as `:quant`.** Never drop the classifier.
  - 一间 电视台 → :quant 1 :unit (间); 两条 频道 → :unit (条); 一个 专业 → :unit (个); 一面 荧幕 → :unit (面); 一位 考生 → :unit (位); 一场 内战 → :unit (场).
  - Ordinals keep their classifier: 第三次 袭击 → `:ord (ordinal-entity :value 3 :unit (次))`. 首次 → `:ord (ordinal-entity :value 1 :unit (次))`, not :mod 首次.
  - 连续 3 次 空袭 → `:frequency 3 :unit (次)`.
  - N 人 (17 人 罹难; 110 人 受伤; 四人) → `(人 :quant 17)`: the concept 人, not `person`, and no `:unit (人)`.
- **Numbers and measures.**
  - Simple Chinese numerals become digits: 一 → 1, 两 → 2, 三 → 3, 六 → 6, 一百 → 100, 五百 → 500. The gold did this throughout the last two documents.
  - Vague or compound amounts stay as concept nodes: 数, 几, 多, 数千, 数万, 4万多, 三分之一, 千分之二, 一亿五千万.
  - Do not multiply out 1760 万.
  - 约 X → `:quant (约 :op1 X)`. 至少 X → :mod (至少). 超过 X / 不到 X → :mod (超过) / (不到) on the number. Do not use more-than, less-than or at-least.
  - A measure on a noun goes straight on it: (粮食 :quant 100 :unit (公吨)).
  - A quantity concept (monetary-quantity, temporal-quantity, distance-quantity) is used when the measure is itself an argument, a price or a duration. 百分之 0.8 → percentage-entity :value 0.8.
- **Frequencies.** X 年 一 遇 (五百年 一 遇) → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`. As the description in 形容 → it is the :ARG2 of 形容-03.
- **`:medium` for languages and channels.**
  - 以 普通话 广播 → :medium (language "普通话"); 越南语 节目 → (节目 :medium language); 以 有线 电视 接收 → :medium.
  - Not :manner, :instrument or :mod language.
- **Discourse connectives.**
  - 但 / 但是 / 不过 / 然而 / 却 / 虽然 … 但 inside a sentence → `but-91` (:ARG1 the first clause, :ARG2 the clause after 但).
  - A sentence that opens with 不过 / 但 and contrasts with the previous sentence → `(but-91 :ARG2 <the whole sentence>)`, with no :ARG1 and no :mod 不过.
  - Two clauses contrasted without 但 (others do X, 苹果 就 没有 …; … ，而 Y …; parallel "A 不是 罪，但 B 却 是") → contrast-91.
  - 尽管 / 虽然 without 但 → `have-concession-91` (:ARG1 main clause, :ARG2 the 尽管 clause), or `:concession` on the main event.
  - A verb 导致 / 促使 / 令 / 使 written in the sentence is the predicate:
    - 由于 A … 导致 B → (导致-01 :ARG0 A :ARG1 B);
    - 或 令 学生 难以 保暖 → (令-01 :ARG0 X :ARG1 学生 :ARG2 (保暖-01 :polarity -)).
  - 因 / 因为 / 由于 / 受 X 影响 (而) with no such verb → the `:cause` role on the result event:
    - (封闭-01 … :cause (影响-01 :ARG0 地震));
    - 受 风暴 影响 ， 降 暴雨 → (降-01 … :cause (影响-01 …)).
    - Do not use have-cause-91 there.
  - 所以 / 因此 / 由于…所以 between a reason and a result → `have-reason-91` (:ARG1 result, :ARG2 reason). Never have-cause-91 for 所以.
  - Results listed after an event that brought them about (启动 极端 情况 ， 学校 停课 ， 上班族 无需 上班; 出入口 水浸 ， 人 被 困 ， 列车 停驶) → `(EVENT :cause-of (and :op1 result1 :op2 result2))`.
  - 随着 X ， Y → Y `:temporal (随着 :op1 X)`. 恰逢 X → `:temporal (恰逢 :op1 X)`.
  - 例如 ， S → `(have-example-91 :ARG2 S)`, not :mod 例如.
  - 除了 X 外 , (亦) Y → `(subtract-91 :ARG1 Y :ARG2 X)`.
  - 以 / 为 / 为了 / 以便 + purpose → `:purpose`.
  - Successive past events in time order (…于 1889 年 停产 ， 次年 …; 于是; 随即; 然后; 随后; …后 …; 开始 联合 ， 发起 进攻) → `consecutive`, not `and`.
  - 包括 A、B … → `(X :ARG0-of (包括-01 :ARG1 (and …)))`.
  - A、B 等 X / 如 / 例如 → `(X :example (and :op1 A :op2 B))`. 谬杭 等 地区 → (地区 :example (county "谬杭")).
    - Drop 等: no `等` node and no include-91 for 等. Both runs still wrote include-91 with an 等 node.
  - 其中 N / 330 个 中 72 个 → include-91 (:ARG1 subset, :ARG2 superset).
  - 据 X 显示 (the verb 显示 is written) → `(显示-01 :ARG0 X :ARG1 content)`. Bare 根据 / 据 X → `:ARG1-of (have-source-91 :ARG2 X)` on the reported clause.
- **Change of state, reorganization, conversion.**
  - 改组 为 Y / 转型 为 Y → `:end-state Y`, and 从 X → `:source X`. Example: (改组-01 :ARG1 牌照 :end-state company).
  - 原 属 X 的 牌照 → (牌照 :ARG0-of (属-02 :ARG1 X :mod (原))).
- **Localizers and time frames stay as Chinese concept nodes, with what they govern under `:op1`.**
  - 改组 后 → :temporal (后 :op1 (改组-01)); 卑诗省 以内 → (以内 :op1 province); 两年 后 → (后 :op1 (两年)); 下午 恢复 with 直至 → :temporal (直至 :op1 (下午)).
  - 在 购买 … 时 / 设计 金币 时 / 操作 时 / 地震 发生 时 / 接受 访问 时 → `:temporal (时 :op1 (购买-01 …))`.
  - 元旦 前 → (前 :op1 元旦); 2022 年 年底 → (年底 :op1 (date-entity :year 2022)); 四月 初 → (初 :op1 (date-entity :month 4)); 地震 期间 → (期间 :op1 地震); 截至 DATE → (截至 :op1 date-entity).
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - 在 暴雨 中 → `:temporal (暴雨)`, not :place.
  - 当年 / 现时 / 当时 / 随后 / 同时 / 此前 / 今后 / 当日 / 其后 / 后续 / 过往 → `:temporal (x / 当年)`.
- **Date-entities and times.**
  - Clock time is a concept written hours h minutes m, with two digits each: 23 时 44 分 → `:time (x / 23h44m)`; 0 时 15 分 → 00h15m; 零时 → `(date-entity :time (x / 00h00m))`; 五时半 → 05h30m. The gold wrote this form six times in the last document.
  - Weekday and season are Chinese concept nodes: `:weekday (星期一)`, `:season (秋季)`. Day periods: `:dayperiod (下午)`.
  - 介乎 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time (10h00m)) :op2 (date-entity :time (12h00m))))`.
  - 每天 → `:frequency (每天)`. With a count → rate-entity-91.
  - Historical periods → `:era (清代)`.
- **Named entities.**
  - One `:opN` per token of the name. Never glue tokens into one string.
  - Quotation marks “ ” and the middle dot · are not name tokens: "詹姆斯" "巴顿" "朗埃克"; "Apple" "Vision" "Pro". 《 》 around titles may be kept.
  - A trailing generic word that is part of the name is kept: "大" "温哥华" "地区"; "列治文" "时代坊" "商场"; "M2" "处理器"; "Mac" "电脑"; "连花清瘟" "胶囊"; "竹篙湾" "检疫" "中心"; "花莲" "县"; "1027" "行动".
  - A place written before an organization name becomes its possessor: 美国 铸币局 → (government-organization :name "铸币局" :possessor (country "美国")); 旧金山 铸币局 likewise.
- **Named-entity types used by the gold:**
  - TV stations, media groups and tech firms (城市 电视, 新 时代 集团, 中央 电视台, 苹果, 微软, Meta, 英特尔) → `company`.
  - News outlets (维基 新闻) → `newspaper`.
  - Legislatures, commissions and authorities (国会, 联邦 国会, CRTC, 港府, 铸币局, 中央 气象署, 医管局, 政务司) → `government-organization` with a name.
  - The observatory 天文台 and 国家 行政 委员会 → `organization` with a name.
  - Armies and armed groups (缅军, 缅甸 国防军, 钦兰 国防军, 人民 防卫军, 三兄弟 联盟, 若开 军) → `military`.
  - Named military operations (1027 行动, 1111 行动) → `war`.
  - 梵蒂冈 → `country`. Churches (天主教) → religious-organization. Parties (国民党, 民进党, 民众党) → political-party.
  - Products and devices (Apple Vision Pro, MacBook Air, Quest Pro, M2 处理器) → `product`.
  - Festivals (圣诞, 元旦) → `festival`. Diseases (COVID-19) → `disease`. Named earthquakes → earthquake. Named storms (海葵, 苏拉) → natural-disaster. Roads → road. Rail lines (台铁 北回线) → railway-line. Stations → station.
  - Named programs → `broadcast-program`.
  - Regions: 台湾, 中国 大陆, 香港 → `country-region`. 中国, 加拿大, 美国, 缅甸 → country. Cities → city. Provinces → province. Myanmar 邦 (若开 邦, 钦 邦) → state. Counties and townships (谬杭) → county. Universities (中大, 城大) → university.
  - Persons → `person` / `individual-person`. Languages → `language`.
  - Earlier documents: 联合国 X → international-organization; 哈马斯 → armed-organization; wars → war.
- **Roles and relations.**
  - A title written before a name (教宗 方济各, 天主教 教宗, 立法 委员 X, 部长 X, 政务司 司长 X) → `(person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`.
    - 政务司 司长 陈国基 → (individual-person "陈国基" :ARG1-of (have-org-role-92 :ARG2 (government-organization :name "政务司") :ARG3 (司长))).
    - 国家 行政 委员会 主席 敏昂莱 likewise.
    - Never `:mod` of the title, never identity-91 for a title, and the organization is never folded into the title node.
  - Several titles in one office → `:ARG3 (and :op1 (部长) :op2 (主教 :mod 总))`.
  - Use have-org-role-92 for a person or an office in an organization (:ARG1 person, :ARG2 organization, :ARG3 title).
  - Use have-rel-role-92 for kin, colleague, sister station and the like:
    - 妻子 X → :ARG1-of (have-rel-role-92 :ARG2 husband :ARG3 (妻子)).
    - X 之父 → (X :ARG1-of (have-rel-role-92 :ARG2 child :ARG3 (父))).
  - The person is always reached by `:ARG1-of`. Never use :ARG0-of or :ARG2-of on these rolesets: run 1 wrote :ARG2-of and run 2 :ARG0-of.
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
- **Pronouns and generic people.**
  - A written personal pronoun keeps its own node: 他 / 其 → (他 :refer-person 3rd :refer-number singular). 我们 → (person 1st plural). 咱 / 咱们 → `:refer-person incl`.
  - Demonstrative 这 / 此 used as a pronoun → a `(这)` node. If it refers to a clause of the same sentence (…允许 祝福 ，这 … 具有 意义), use a re-entrancy to that event.
  - 之 / 它 → (thing :refer-person 3rd :refer-number singular). 他们 → person 3rd plural.
  - 人们 → (人们); do not turn it into person.
  - 该台 → (台 :mod 该) or the token 该台.
- **Re-entrancy.** An entity mentioned twice in one sentence (视频 … 视频; 花莲 县 … 县长 of the same county; 他 = the subject named earlier) is one node, reused by its variable. Never create a second node for it.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs.
- **Adverbs written in the sentence become `:mod` concepts:** 亦, 也, 又, 都, 仍, 仍然, 已, 曾, 遂, 再, 再次, 重新, 一直, 分别, 主要, 还, 只能, 只有, 均, 同样, 另.
  - 很 / 非常 / 十分 / 极为 / 太 / 得多 → `:degree`.
  - 最 大 → `(have-degree-91 :ARG1 X :ARG2 (大) :ARG3 (最))`.
- **Modal auxiliaries are not nodes.** 应 / 应该 / 须 / 必须 / 要 / 将 / 能 / 能够 / 不能 / 无法 / 可 / 可以 / 会 / 宜 / 不得不 on an event get no :mod node.
  - A 不 that goes with them stays as `:polarity -` on the event (不 应 受到 → 受到-01 :polarity -; 不能 祝福 → 祝福-01 :polarity -).
  - The runs still wrote :mod 会 / 应 / 要 / 无法; the gold has none.
- **Clause-level adjectives are events with a sense, not have-mod-91.**
- A heading line is a bare noun node with no sense and no aspect.
- **Modal dependency: every triple is `(author :<strength> X)`, apart from `(root :modal author)`.** Never use an event as conceiver.
  - Negated events → `(author :full-negative X)`.
  - Events under 计划 / 申请 / 要求 / 表示 → `(author :full-affirmative X)`.
  - neutral-affirmative only for an explicit 可 / 可能 / 可以 / 能够 on that very event. The gold often keeps full-affirmative even there.
  - 难以 / 难得 → partial-negative.
- **Aspect:**
  - Single completed past acts → performance.
  - Ongoing past situations → state or activity.
  - Customs, broadcasts, schedules and teachings (教导) → habitual or state.
  - Descriptions of an object (刻有, 搭载, 配有) → state.
  - Plans and attempts → endeavor; the planned event → process. An announced future operation (排洪) → activity.
  - A closure, collapse or stoppage caused by an event (封闭, 停驶, 倒塌) → performance.
  - Seizing or gaining control (占领, 夺取, 控制 了) → performance.
- **Temporal dependency:**
  - Past events: `(document-creation-time :before X)`. Never `(document-creation-time :after …)`.
  - A dated event: `(document-creation-time :before DATE)` plus `(DATE :contained EVENT)`.
  - Timeless descriptions of an object or custom (a coin's design, a device's features, a custom, a 五百年一遇 frequency) → `(present-reference :overlap X)`.
  - Current states → `(document-creation-time :overlap X)`.
  - Order clauses in the same sentence with :overlap / :after / :before, one parent per event.
  - The complement event of 要求 / 提醒 / 建议 / 禁止 / 表示 may be linked `(MAIN :depends-on COMPLEMENT)`.
- **Coreference: keep it very sparse.** The guidelines focus coreference on pronouns.
  - In the last three documents the gold had zero, two and five links, while the runs wrote 17 to 28. Every extra link is an error. Aim for at most about five per document.
  - Link a pronoun (他们, 自己, 它) to its antecedent, using `:subset-of` for 他们 ⊂ 自己 and the like. Beyond that, link only an obvious repeated mention of the same main actor in nearby sentences (反对派 s6 → 反对派 s7; 军政府 s6 → 军政府 s8).
  - Chain each later mention to the previous one.
  - Do not coref:
    - events (政变, 启动, 排洪);
    - places, cities or countries mentioned in passing;
    - generic nouns (暴雨, 地震, 水浸, 彩礼, 节目, 牌照);
    - quantities.
  - Never coref inside one sentence (use re-entrancy), never coref a node to itself, never coref a name node or an `and` node.
- **Reported speech.** The content of 称 / 表示 / 认为 / 直言 / 指出 / 强调 / 回应 / 说 / 写道 goes under :ARG1; the addressee of 对 / 向 X 表示 is :ARG2. Do not make 根据 or 说 the root.

The practice material is given to you in 5 parts; this is part 4. The current notes already hold what you wrote from the earlier parts.

## Practice document 10 (zh-t0018)

The document, one sentence per line: the sentence number, a tab, its words.

1	世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的 3 次 无人机 空袭 事件 ， 当时 该 车队 正在 加沙 地带 中部 城市 代尔拜莱赫 提供 人道 粮食 援助 。
2	这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。
3	事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 人道 援助者 进行 袭击 ” 的 行为 是 不可 饶恕 的 ， 世界 各国 领袖 表示 震惊 并 谴责 空袭 事件 。
4	虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意外 ” 。
5	2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆发 。
6	此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。
7	至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 有 173 名 工作 人员 在 行动 中 身亡 。
8	事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援 物资 能够 不受 任何 阻碍 地 进入 加沙 ， 保证 加沙 地带 的 基本 生活 所需 水电 供应 ， 并 展开 人道主义 救援 。
9	临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”
10	据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。
11	世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲突 影响 的 灾民 和 难民 提供 食品 援助 。
12	事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工作 人员 的 安全 。
13	空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。
14	尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 救援 粮食 的 仓库 。
15	在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆 车 上 逃跑 并 用 无线电 向 上级 呼救 。
16	第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。
17	幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7 名 人道 工作者 全员 身亡 。
18	整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。
19	根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在 仓库 中 ， 而 世界 中央 厨房 的 车队 则 按照 事先 获得 以军 批准 的 路线 离开 仓库 ， 但 负责 确保 世界 中央 厨房 车队 行驶 路线 安全 的 部门 “为了确保交通路线安全”， 还是 向 无人机 操作员 下达 了 攻击 命令 。
20	世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （ deconflicted zone ） ” 对 车队 发动 了 袭击 。
21	调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北纬 31.4118 ° 东经 34.3231 ° [ 坐标 1 ] ， 第二次 是 北纬 31.4168 ° 东经 34.3290 ° [ 坐标 2 ] ， 而 第三次 是 北纬 31.4005 ° 东经 34.3115 ° [ 坐标 3 ] 。
22	第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。
23	根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ accessible road for humanitarian aid ） ” ， 第 三次 遇袭 地点 则 在 这条 公路 的 旁边 。
24	世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 ， 但 最终 全员 不治 身亡 。
25	遗体 被 运 至 加沙 南部 的 医院 。
26	4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。
27	遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大 双重 国籍 ， 另外 3 人 来自 英国 ， 其中 两名 遇难 的 英国 人 道工作者 曾 在 英国 皇家 海军 陆战队 服役 。
28	澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们 要求 展开 独立 调查 并 要求 美国 停止 为 以色列 提供 武器 。
29	世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 加沙 运送 救援 粮食 的 货船 船队 于 4 月 3 日 折返回 塞浦路斯 ， 该 船队 运载 的 约 240 公吨 粮食 即是 援助 粮 中 的 第二 批 ， 而 第一 批次 的 100 公吨 即是 本次 空袭 事件 前 经 加沙 北部 港口 卸下 的 那 一 批 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1b / 案
            :ARG1-of (s1y / 遇袭-00
                :ARG1 (s1c / 车队
                    :possessor (s1w / international-organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")
                        :ARG1-of (s1i2 / identity-91
                            :ARG2 (s1z / 组织
                                :mod (s1h0 / 人道主义)))))
                :place (s1g / local-region
                    :name (s1n2 / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1e / 事件
            :mod (s1k / 空袭-01
                :ARG0 (s1m / military
                    :name (s1n3 / name :op1 "以色列" :op2 "国防军"))
                :ARG1 s1c
                :mod (s1l / 连续)
                :frequency 3
                :unit (s1u / 次)
                :instrument (s1j / 无人机)
                :temporal (s1d2 / date-entity
                    :year 2024 :month 4 :day 1
                    :dayperiod (s1v / 晚))
                :aspect performance))
        :aspect state)
    :op2 (s1t / 提供-01
        :ARG0 s1c
        :ARG1 (s1h / 援助-01
            :mod (s1h2 / 人道)
            :ARG1 (s1f / 粮食)
            :aspect activity)
        :place (s1d / city
            :name (s1n4 / name :op1 "代尔拜莱赫")
            :part-of (s1r / local-region
                :name (s1n5 / name :op1 "加沙" :op2 "地带")
                :mod (s1m2 / 中部)))
        :temporal (s1x / 当时)
        :mod (s1p / 正在)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2p / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2m / 人道)
            :possessor (s2c / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :mod (s2z / 这场)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3w / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3s / 暂停-01
            :ARG0 s3w
            :ARG1 (s3h / 行动
                :mod (s3h2 / 援助-01
                    :mod (s3r / 人道))
                :possessor s3w
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带")))
            :aspect process)
        :temporal (s3b / 后
            :op1 (s3f / 发生-01
                :ARG0 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3w
        :ARG1 (s3u / 饶恕-01
            :polarity -
            :ARG1 (s3t / 行为
                :mod (s3c / and
                    :op1 (s3j / 作为-01
                        :ARG1 (s3l / 粮食)
                        :ARG2 (s3o / 武器
                            :mod (s3q / 战争))
                        :mod (s3j2 / 将)
                        :aspect process)
                    :op2 (s3k / 进行-01
                        :ARG1 (s3m / 袭击-01
                            :ARG1 (s3y / 援助者
                                :mod (s3r2 / 人道))
                            :aspect process)
                        :aspect process)))
            :aspect state)
        :aspect performance)
    :op3 (s3v / 表示-01
        :ARG0 (s3p / 领袖
            :mod (s3d / 各国
                :mod (s3e2 / 世界)))
        :ARG1 (s3k2 / 震惊-00
            :aspect state)
        :aspect performance)
    :op4 (s3rr / 谴责-01
        :ARG0 s3p
        :ARG1 (s3ev / 事件
            :mod (s3ks / 空袭))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4r / 承认-01
            :ARG0 (s4c / country
                :name (s4n / name :op1 "以色列"))
            :ARG1 (s4z / 责任)
            :manner (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4c
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 (s4f / 以方)
        :ARG1 (s4i / identity-91
            :ARG1 (s4k / 空袭
                :mod (s4t / 这次))
            :ARG2 (s4y / 意外
                :mod (s4u / 不幸)
                :ARG1-of (s4g / 导致-01
                    :ARG0 (s4e / 以为-00
                        :mod (s4w / 误)
                        :ARG0 s4f
                        :ARG1 (s4h / 混入-01
                            :ARG1 (s4m / 成员
                                :mod (s4o / 武装)
                                :possessor (s4p / armed-organization
                                    :name (s4n2 / name :op1 "哈马斯")))
                            :place (s4q / 车队))
                        :aspect state)
                    :aspect state))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5o / war
            :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5b / and
        :op1 (s5r / 反击-01
            :ARG0 (s5c / country
                :name (s5n3 / name :op1 "以色列"))
            :mod (s5s / 随即)
            :aspect performance)
        :op2 (s5w / 宣战-01
            :ARG0 s5c
            :ARG1 s5h
            :aspect performance))
    :op3 (s5e / 爆发-01
        :ARG1 (s5v / war
            :name (s5n4 / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6h / have-cause-91
    :ARG1 (s6m / 面临-01
        :ARG0 (s6g / local-region
            :name (s6n / name :op1 "加沙" :op2 "地带"))
        :ARG1 (s6k / 饥荒
            :mod (s6d / 大)
            :mod (s6r / 人为))
        :mod (s6z / 正)
        :temporal (s6t / 后
            :op1 (s6c / 此))
        :aspect state)
    :ARG2 (s6f / 封锁-01
        :ARG0 (s6i / country
            :name (s6n2 / name :op1 "以色列"))
        :ARG1 s6g
        :aspect activity)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7s / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7u / 名)
        :mod (s7w / 工作)
        :ARG2-of (s7o / have-org-role-92
            :ARG1 (s7a / international-organization
                :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7i / identity-91
                    :ARG2 (s7b / international-organization
                        :name (s7n2 / name :op1 "UNRWA")))
                :ARG0-of (s7t / 提供-01
                    :ARG1 (s7h / 援助-01
                        :mod (s7r / 人道主义))
                    :ARG2 (s7c / 平民
                        :mod (s7g / local-region
                            :name (s7n3 / name :op1 "加沙")))
                    :aspect habitual))))
    :place (s7x / 行动)
    :mod (s7y / 已)
    :temporal (s7d / date-entity
        :year 2024 :month 4 :day 2)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8t / 通过-01
        :ARG0 (s8j / 法官
            :ARG2-of (s8o / have-org-role-92
                :ARG1 (s8g / international-organization
                    :name (s8n / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8p / 参与-01
                :ARG1 (s8s / 审理-01
                    :ARG1 (s8q / 诉-00
                        :ARG0 (s8r / country
                            :name (s8n2 / name :op1 "南非"))
                        :ARG1 (s8i / country
                            :name (s8n3 / name :op1 "以色列"))
                        :ARG2 (s8f / 犯下-00
                            :ARG0 s8i
                            :ARG1 (s8z / 罪
                                :mod (s8m / 灭绝-01
                                    :ARG1 (s8k / 种族)))
                            :aspect performance)
                        :aspect performance)
                    :aspect activity)
                :aspect activity))
        :ARG1 (s8c / 裁决
            :mod (s8l / 临时))
        :manner (s8y / 一致)
        :temporal (s8d / temporal-quantity
            :quant 3
            :unit (s8u / 天)
            :mod (s8b / 前
                :op1 (s8e / 事发-00)))
        :aspect performance)
    :op2 (s8w / 要求-02
        :ARG0 s8j
        :ARG1 s8i
        :ARG2 (s8x / and
            :op1 (s8v / 保证-01
                :ARG0 s8i
                :ARG1 (s8n4 / 进入-01
                    :ARG0 (s8h / 物资
                        :mod (s8h2 / 救援))
                    :ARG1 (s8gz / local-region
                        :name (s8n5 / name :op1 "加沙"))
                    :manner (s8za / 阻碍
                        :polarity -
                        :mod (s8zb / 任何))
                    :mod (s8zc / 能够)
                    :aspect process)
                :mod (s8zd / 必须)
                :aspect process)
            :op2 (s8v2 / 保证-01
                :ARG0 s8i
                :ARG1 (s8ze / 供应
                    :mod (s8zf / 水电)
                    :mod (s8zg / 所需
                        :mod (s8zh / 基本 :mod (s8zi / 生活)))
                    :place (s8gt / local-region
                        :name (s8n6 / name :op1 "加沙" :op2 "地带")))
                :aspect process)
            :op3 (s8zj / 展开-01
                :ARG0 s8i
                :ARG1 (s8zk / 救援
                    :mod (s8zl / 人道主义))
                :aspect process))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9c / 裁决
        :mod (s9l / 临时))
    :ARG1 (s9a / and
        :op1 (s9f / 面临-01
            :polarity -
            :ARG0 (s9g / local-region
                :name (s9n / name :op1 "加沙"))
            :ARG1 (s9k / 危机
                :mod (s9d / 大饥荒))
            :mod (s9z / 正)
            :aspect state)
        :op2 (s9h / 发生-01
            :ARG0 (s9e / 大饥荒)
            :ARG1 s9g
            :mod (s9y / 正在)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10d / have-cause-91
        :ARG1 (s10s / 死亡-01
            :ARG1 (s10p / 人
                :quant 31
                :place (s10g / local-region
                    :name (s10n / name :op1 "加沙")))
            :mod (s10y / 已经)
            :aspect performance)
        :ARG2 (s10o / or
            :op1 (s10b / 良-01
                :polarity -
                :ARG0 (s10c / 营养)
                :aspect state)
            :op2 (s10e / 脱水
                :aspect state))
        :ARG1-of (s10r / have-source-91
            :ARG2 (s10t / 报告
                :mod (s10m / 观察员
                    :mod (s10u / international-organization
                        :name (s10n2 / name :op1 "联合国")))))
        :aspect state)
    :op2 (s10i / include-91
        :ARG1 (s10q / 人
            :quant 27
            :ARG1-of (s10z / identity-91
                :ARG2 (s10k / 儿童)
                :aspect state))
        :ARG2 s10p))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11w / international-organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11o / 组织
            :mod (s11h / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11n2 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (s11i2 / identity-91
                        :ARG2 (s11b / and
                            :op1 (s11x / 厨师
                                :mod (s11z / 著名))
                            :op2 (s11l / 老板
                                :mod (s11r / 餐馆)))
                        :aspect state))
                :aspect performance))
        :aspect state)
    :op2 (s11t / 致力于-01
        :ARG0 s11w
        :ARG1 (s11f / 提供-01
            :ARG0 s11w
            :ARG1 (s11e / 援助-01
                :mod (s11d / 食品))
            :ARG2 (s11m / and
                :op1 (s11j / 灾民)
                :op2 (s11k / 难民)
                :ARG1-of (s11y / 影响-01
                    :ARG0 (s11q / or
                        :op1 (s11g / 灾害
                            :mod (s11g2 / 自然))
                        :op2 (s11v / 冲突
                            :mod (s11v2 / 武装)))
                    :aspect state)
                :place (s11u / 各地
                    :mod (s11s / 世界)))
            :aspect habitual)
        :aspect habitual))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12f / 开火-01
        :ARG0 (s12s / 狙击手
            :ARG2-of (s12o / have-org-role-92
                :ARG1 (s12m / military
                    :name (s12n / name :op1 "以色列" :op2 "国防军"))))
        :ARG1 (s12c / 汽车
            :possessor (s12w / international-organization
                :name (s12n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12z / 曾)
        :temporal (s12d / temporal-quantity
            :quant (s12q / 两)
            :unit (s12u / 天)
            :mod (s12b / 前
                :op1 (s12e / 事发-00)))
        :aspect performance)
    :op2 (s12t / 投诉-01
        :ARG0 s12w
        :ARG2 (s12i / country
            :name (s12n3 / name :op1 "以色列"))
        :manner (s12l / 立刻)
        :aspect performance)
    :op3 (s12r / 要求-02
        :ARG0 s12w
        :ARG1 s12i
        :ARG2 (s12g / 保障-01
            :ARG1 (s12y / 安全
                :possessor (s12p / 人员
                    :mod (s12h / 人道)
                    :mod (s12k / 工作)))
            :aspect process)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13w / international-organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13y / 约
            :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13g / 用于-00
            :ARG2 (s13r / 救援
                :mod (s13z / 主义
                    :mod (s13h / 人道)))
            :aspect state))
    :source (s13c / 货船
        :place (s13p / 港口
            :mod (s13b / 北部)
            :place (s13d / local-region
                :name (s13n2 / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13t / temporal-quantity
        :quant (s13q / 一)
        :unit (s13v / 小时)
        :mod (s13k / 前
            :op1 (s13e / 发生-01
                :ARG0 (s13a / 空袭)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14o / 组织
            :mod (s14m / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资
                :mod (s14w2 / 救援))
            :aspect habitual)
        :ARG1-of (s14e / 护送-01
            :ARG0 (s14c / 车队
                :quant 1
                :unit (s14u2 / 个)
                :ARG1-of (s14z / 组成-01
                    :ARG2 (s14a / 汽车
                        :quant 3
                        :unit (s14u3 / 辆))
                    :aspect state))
            :aspect activity))
    :ARG1 (s14k / 仓库
        :ARG0-of (s14l / 位于-01
            :ARG1 (s14d / city
                :name (s14n / name :op1 "代尔拜莱赫"))
            :aspect state)
        :purpose (s14p / 存放-01
            :ARG1 (s14f / 粮食
                :mod (s14f2 / 救援))
            :aspect process))
    :temporal (s14t / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / and
        :op1 (s15x / 卸下-01
            :ARG0 (s15c / 车队)
            :ARG1 (s15g / 粮食)
            :aspect performance)
        :op2 (s15l / 离开-01
            :ARG0 s15c
            :ARG1 (s15k / 仓库)
            :aspect performance))
    :op2 (s15h / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15e / 小型)
            :mod (s15f / 精确制导)
            :possessor (s15m / 无人机
                :possessor (s15j / 以军)))
        :ARG1 (s15q / 汽车
            :ord (s15o / ordinal-entity
                :value 1
                :unit (s15u / 辆)))
        :mod (s15s / 首先)
        :aspect performance)
    :op3 (s15z / and
        :op1 (s15y / 移动-01
            :ARG0 (s15p / 人员
                :ARG0-of (s15r / 存活-01
                    :aspect performance))
            :ARG2 (s15v / 车
                :ord (s15o2 / ordinal-entity
                    :value 2
                    :unit (s15u2 / 辆)))
            :aspect performance)
        :op2 (s15t / 逃跑-01
            :ARG0 s15p
            :aspect performance)
        :op3 (s15w / 呼救-01
            :ARG0 s15p
            :instrument (s15i / 无线电)
            :ARG2 (s15n / 上级)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16h / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity
                :value 2
                :unit (s16u / 辆)))
        :mod (s16y / 也)
        :temporal (s16t / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16q / temporal-quantity
                    :quant (s16s / 数十)
                    :unit (s16m / 秒钟))
                :aspect activity))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16p / 位置
            :ARG1-of (s16k / 击毁-01
                :ARG1 (s16e / 汽车
                    :ord (s16o2 / ordinal-entity
                        :value 1
                        :unit (s16u2 / 辆)))
                :aspect performance))
        :ARG2 (s16r / distance-quantity
            :quant (s16z / 约
                :op1 900)
            :unit (s16w / 米))
        :mod (s16v / 仅有)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / but-91
        :ARG1 (s17c / and
            :op1 (s17m / 移动-01
                :ARG0 (s17s / 幸存者)
                :ARG2 (s17t / 汽车
                    :ord (s17o / ordinal-entity
                        :value 3
                        :unit (s17u / 辆)))
                :aspect performance)
            :op2 (s17e / 逃命-01
                :ARG0 s17s
                :mod (s17j / 继续)
                :aspect activity))
        :ARG2 (s17r / 袭击-01
            :ARG0 (s17w / 无人机)
            :ARG1 s17s
            :ord (s17o2 / ordinal-entity
                :value 3
                :unit (s17u2 / 次))
            :temporal (s17h / 后
                :op1 (s17d / 驶离-01
                    :ARG0 s17s
                    :ARG1 (s17p / 地点
                        :ARG1-of (s17q / 袭击-01
                            :ARG1 (s17v / 车
                                :ord (s17o3 / ordinal-entity
                                    :value 2
                                    :unit (s17u3 / 辆)))
                            :aspect performance))
                    :extent (s17k / distance-quantity
                        :quant (s17y / 约
                            :op1 1.6)
                        :unit (s17z / 公里))
                    :aspect performance))
            :aspect performance))
    :op2 (s17x / 身亡-01
        :ARG0 (s17g / 工作者
            :quant 7
            :unit (s17u4 / 名)
            :mod (s17f / 人道)
            :possessor (s17l / 车队))
        :mod (s17n / 全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18z / 整个)
            :mod (s18e / 逃离-01
                :ARG1 (s18f / 追杀)
                :aspect activity))
        :ARG1 (s18q / distance-quantity
            :quant 2.43
            :unit (s18u / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18c / 车
            :quant 1
            :unit (s18u2 / 辆)
            :mod (s18m / 每)
            :mod (s18j / 几乎))
        :manner (s18p / 精确)
        :mod (s18k / 都)
        :temporal (s18g / 过程)
        :aspect performance)
    :op3 (s18i / include-91
        :ARG1 (s18v / 车
            :ord (s18o / ordinal-entity
                :value 2
                :unit (s18u3 / 辆))
            :ARG1-of (s18w / 命中-01
                :manner (s18x / 直接)
                :mod (s18y / 更)
                :aspect performance))
        :ARG2 s18c))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19g / 得到-01
            :ARG0 (s19t / person
                :refer-person 3rd
                :refer-number plural)
            :ARG1 (s19q / 情报
                :ARG1-of (s19c / 称-01
                    :ARG1 (s19f / 发现-01
                        :ARG1 (s19p / 人员
                            :mod (s19w / 武装)
                            :quant 1
                            :unit (s19u / 名)
                            :ARG0-of (s19h / 持有-01
                                :ARG1 (s19k / 枪械)
                                :aspect state)
                            :ARG1-of (s19m / 混-00
                                :place (s19r / 货车
                                    :mod (s19d / 该))
                                :aspect state))
                        :temporal (s19e / 当时)
                        :aspect state)
                    :aspect performance))
            :aspect performance)
        :op2 (s19s / 停留-01
            :ARG0 (s19z / and
                :op1 (s19p2 / 人员
                    :mod (s19w2 / 武装)
                    :mod (s19x / 该名))
                :op2 s19r)
            :place (s19v / 仓库)
            :aspect state)
        :op3 (s19l / 离开-01
            :ARG0 (s19y / 车队
                :possessor (s19o / international-organization
                    :name (s19n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19v
            :manner (s19i / 按照-00
                :ARG1 (s19j / 路线
                    :ARG1-of (s19z2 / 批准-01
                        :ARG0 (s19y2 / 以军)
                        :mod (s19y3 / 事先)
                        :aspect performance)))
            :aspect performance)
        :ARG1-of (s19r2 / have-source-91
            :ARG2 (s19sh / 说法
                :possessor s19y2)))
    :ARG2 (s19xa / 下达-01
        :ARG0 (s19bu / 部门
            :ARG0-of (s19fu / 负责-01
                :ARG1 (s19qu / 确保-01
                    :ARG1 (s19an / 安全
                        :possessor (s19ro / 路线
                            :possessor (s19c2 / 车队
                                :possessor s19o)))
                    :aspect process)
                :aspect state))
        :ARG1 (s19cm / 命令
            :mod (s19at / 攻击))
        :ARG2 (s19op / 操作员
            :mod (s19dr / 无人机))
        :purpose (s19pu / 确保-01
            :ARG1 (s19sf / 安全
                :possessor (s19rt / 路线
                    :mod (s19tr / 交通)))
            :aspect process)
        :mod (s19st / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20w / international-organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20h / have-concessive-condition-91
        :ARG1 (s20f / 发动-01
            :ARG0 (s20j / 以军)
            :ARG1 (s20r / 袭击-01
                :ARG1 (s20c / 车队)
                :aspect performance)
            :place (s20d / 地带
                :mod (s20q / 去冲突)
                :ARG1-of (s20k / 控制-01
                    :ARG0 s20j
                    :aspect state))
            :mod (s20s / 还是)
            :aspect performance)
        :ARG2 (s20y / 印有-00
            :ARG1 (s20a / and
                :op1 (s20t / 车顶)
                :op2 (s20u / 侧面)
                :possessor (s20e / 汽车
                    :possessor s20c))
            :ARG2 (s20g / 标志
                :possessor (s20l / 团体
                    :mod (s20m / 该)))
            :manner (s20v / 清楚)
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 进行-01
        :ARG0 (s21o / organization
            :name (s21n / name :op1 "啤令猫")
            :ARG1-of (s21i / identity-91
                :ARG2 (s21z / 组织
                    :mod (s21y / 报导
                        :mod (s21x / 调查)))))
        :ARG1 (s21b / 分析
            :mod (s21c / 影像))
        :aspect performance)
    :op2 (s21r / 报导-01
        :ARG0 s21o
        :ARG1 (s21h / 具有-01
            :ARG0 (s21k / 空袭
                :mod (s21t / 这次))
            :ARG1 (s21e / 特征
                :possessor (s21p / 空袭
                    :mod (s21j / 精准)
                    :possessor (s21q / country
                        :name (s21n2 / name :op1 "以色列"))))
            :aspect state)
        :aspect performance)
    :op3 (s21i1 / identity-91
        :ARG1 (s21c1 / 坐标
            :mod (s21g / 全球定位)
            :possessor (s21k1 / 空袭
                :ord (s21o1 / ordinal-entity
                    :value 1
                    :unit (s21u1 / 次))))
        :ARG2 (s21d1 / and
            :op1 (s21b1 / 北纬
                :quant 31.4118
                :unit (s21u4 / °))
            :op2 (s21e1 / 东经
                :quant 34.3231
                :unit (s21u5 / °)))
        :aspect state)
    :op4 (s21i2 / identity-91
        :ARG1 (s21k2 / 空袭
            :ord (s21o2 / ordinal-entity
                :value 2
                :unit (s21u2 / 次)))
        :ARG2 (s21d2 / and
            :op1 (s21b2 / 北纬
                :quant 31.4168
                :unit (s21u6 / °))
            :op2 (s21e2 / 东经
                :quant 34.3290
                :unit (s21u7 / °)))
        :aspect state)
    :op5 (s21i3 / identity-91
        :ARG1 (s21k3 / 空袭
            :ord (s21o3 / ordinal-entity
                :value 3
                :unit (s21u3 / 次)))
        :ARG2 (s21d3 / and
            :op1 (s21b3 / 北纬
                :quant 31.4005
                :unit (s21u8 / °))
            :op2 (s21e3 / 东经
                :quant 34.3115
                :unit (s21u9 / °)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG0 (s22p / 位置
            :possessor (s22k / 空袭
                :ord (s22o / ordinal-entity
                    :value 2
                    :unit (s22u / 次))
                :ARG0-of (s22f / 发生-01
                    :aspect performance)))
        :ARG1 (s22k1 / 空袭
            :ord (s22o1 / ordinal-entity
                :value 1
                :unit (s22u1 / 次)))
        :ARG2 (s22d / distance-quantity
            :quant 800
            :unit (s22m / 米))
        :aspect state)
    :op2 (s22y / 隔-00
        :ARG0 (s22k3 / 空袭
            :ord (s22o3 / ordinal-entity
                :value 3
                :unit (s22u3 / 次)))
        :ARG1 (s22p2 / 位置
            :possessor (s22k2 / 空袭
                :ord (s22o2 / ordinal-entity
                    :value 2
                    :unit (s22u2 / 次))))
        :ARG2 (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22m2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23z / 指定-01
        :ARG0 (s23i / country
            :name (s23n / name :op1 "以色列"))
        :ARG1 (s23d / 道路
            :possessor (s23p / 地点
                :ord (s23o / ordinal-entity
                    :value 2
                    :range-start 1
                    :unit (s23u / 次))
                :ARG1-of (s23y / 遇袭-00
                    :aspect performance)))
        :ARG2 (s23r / 道路
            :mod (s23k / 可用
                :ARG1 (s23h / 援助
                    :mod (s23g / 人道主义))))
        :ARG1-of (s23s / have-source-91
            :ARG2 (s23q / organization
                :name (s23n2 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23w / identity-91
                    :ARG2 (s23x / organization
                        :name (s23n3 / name :op1 "OCHA")))))
        :aspect performance)
    :op2 (s23l / have-place-91
        :ARG1 (s23t / 地点
            :ord (s23o3 / ordinal-entity
                :value 3
                :unit (s23u2 / 次))
            :ARG1-of (s23y2 / 遇袭-00
                :aspect performance))
        :ARG2 (s23b / 旁边
            :op1 (s23c / 公路
                :mod (s23m / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-00
        :ARG0 (s24r / organization
            :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24p / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24h / 人道)
            :possessor (s24w / international-organization
                :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24c / 穿着-01
                :ARG1 (s24e / 装备
                    :mod (s24g / 保护))
                :aspect state))
        :ARG2 (s24f / facility
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24k / city
                :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :aspect process)
        :aspect performance)
    :ARG2 (s24d / 身亡-01
        :ARG0 s24p
        :mod (s24z / 全员)
        :mod (s24y / 最终)
        :manner (s24t / 治-01
            :polarity -)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-01
    :ARG1 (s25c / 遗体)
    :ARG2 (s25h / 医院
        :place (s25n / 南部
            :part-of (s25g / local-region
                :name (s25n2 / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26y / 运-01
        :ARG1 (s26c / 遗体
            :possessor (s26p / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26w / 外籍)
                :mod (s26k / 工作)))
        :path (s26e / country
            :name (s26n / name :op1 "埃及"))
        :ARG2 (s26g / 国
            :mod (s26o / 原居))
        :temporal (s26d / date-entity
            :month 4 :day 3)
        :aspect performance)
    :op2 (s26z / 葬-01
        :ARG1 (s26q / 雇员
            :mod (s26b / 巴勒斯坦))
        :place (s26r / local-region
            :name (s26n2 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / identity-91
        :ARG1 (s27p / 人
            :quant 1
            :part-of (s27v / 遇难者))
        :ARG2 (s27b / 巴勒斯坦人
            :ARG1-of (s27y / 居-00
                :mod (s27o / 原)
                :place (s27c / city
                    :name (s27n / name :op1 "拉法" :op2 "市")
                    :part-of (s27s / 南部
                        :part-of (s27g / local-region
                            :name (s27n2 / name :op1 "加沙"))))
                :aspect state))
        :aspect state)
    :op2 (s27l / 来自-01
        :ARG0 (s27p2 / 人
            :quant 1
            :part-of s27v)
        :ARG1 (s27c2 / country
            :name (s27n3 / name :op1 "波兰"))
        :aspect state)
    :op3 (s27l2 / 来自-01
        :ARG0 (s27p3 / 人
            :quant 1
            :part-of s27v)
        :ARG1 (s27c3 / country
            :name (s27n4 / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27h / have-91
        :ARG1 (s27p4 / 人
            :quant 1
            :part-of s27v)
        :ARG2 (s27k / 国籍
            :mod (s27d / 双重)
            :mod (s27e / and
                :op1 (s27c4 / country
                    :name (s27n5 / name :op1 "美国"))
                :op2 (s27c5 / country
                    :name (s27n6 / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27l3 / 来自-01
        :ARG0 (s27p5 / 人
            :quant 3
            :mod (s27m / 另外)
            :part-of s27v)
        :ARG1 (s27c6 / country
            :name (s27n7 / name :op1 "英国"))
        :aspect state)
    :op6 (s27w / include-91
        :ARG1 (s27z / 工作者
            :quant (s27q / 两)
            :unit (s27u / 名)
            :mod (s27r / 英国人)
            :mod (s27f / 人道)
            :mod (s27t / 遇难)
            :ARG0-of (s27x / 服役-01
                :place (s27mm / military
                    :name (s27n8 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
                :mod (s27ze / 曾)
                :aspect state))
        :ARG2 s27p5))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28r / 要求-02
        :ARG0 (s28j / 家属
            :mod (s28g / 工作者
                :mod (s28h / 人道)
                :mod (s28c / 澳大利亚籍)))
        :ARG2 (s28d / 调查-01
            :ARG1 (s28s / 涉及-01
                :ARG0 (s28e / 事件)
                :ARG1 (s28z / 罪行
                    :mod (s28w / 战争))
                :polarity umr-unknown
                :aspect state)
            :aspect process)
        :aspect performance)
    :op2 (s28f / 拒绝-01
        :ARG0 (s28k / 家属
            :mod (s28i / 工作者
                :mod (s28l / 人道)
                :mod (s28m / 美加籍)))
        :ARG1 (s28t / 接受-01
            :ARG0 s28k
            :ARG1 (s28y / 道歉-01
                :ARG0 (s28q / country
                    :name (s28n / name :op1 "以色列"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s28u / 要求-02
        :ARG0 s28k
        :ARG2 (s28v / 展开-01
            :ARG1 (s28x / 调查-01
                :mod (s28o / 独立)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op4 (s28b / 要求-02
        :ARG0 s28k
        :ARG1 (s28p / country
            :name (s28n2 / name :op1 "美国"))
        :ARG2 (s28st / 停止-01
            :ARG0 s28p
            :ARG1 (s28ti / 提供-01
                :ARG0 s28p
                :ARG1 (s28wu / 武器)
                :ARG2 s28q
                :aspect activity)
            :aspect process)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29p / 计划-01
        :ARG0 (s29w / international-organization
            :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29x / 协调-01
            :ARG1 (s29s / 供应-01
                :ARG1 (s29f / 粮食
                    :quant 340
                    :unit (s29u / 公吨))
                :ARG2 (s29c / 平民
                    :mod (s29g / local-region
                        :name (s29n2 / name :op1 "加沙")))
                :aspect process)
            :aspect process)
        :mod (s29y / 原本)
        :aspect endeavor)
    :ARG2 (s29a / and
        :op1 (s29z / 折返-01
            :ARG0 (s29q / 船队
                :ord (s29o / ordinal-entity
                    :value 2
                    :unit (s29u2 / 队))
                :mod (s29h / 货船)
                :ARG0-of (s29v / 前往-01
                    :ARG1 s29g
                    :purpose (s29r / 运送-01
                        :ARG1 (s29j / 粮食
                            :mod (s29k / 救援))
                        :aspect process)
                    :aspect activity))
            :ARG2 (s29i / country
                :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29d / date-entity
                :month 4 :day 3)
            :temporal (s29t / 后
                :op1 (s29e / 宣布-01
                    :ARG0 s29w
                    :ARG1 (s29l / 暂停-01
                        :ARG1 (s29m / 行动
                            :mod (s29m2 / 人道主义)
                            :place s29g)
                        :aspect process)
                    :aspect performance))
            :aspect performance)
        :op2 (s29i2 / identity-91
            :ARG1 (s29f2 / 粮食
                :quant (s29ap / 约
                    :op1 240)
                :unit (s29u3 / 公吨)
                :ARG1-of (s29yu / 运载-01
                    :ARG0 (s29c2 / 船队
                        :mod (s29ga / 该))
                    :aspect activity))
            :ARG2 (s29pi / 批
                :ord (s29o2 / ordinal-entity
                    :value 2)
                :part-of (s29ya / 粮
                    :mod (s29yb / 援助)))
            :aspect state)
        :op3 (s29i3 / identity-91
            :ARG1 (s29pc / 批次
                :ord (s29o3 / ordinal-entity
                    :value 1)
                :quant 100
                :unit (s29u4 / 公吨))
            :ARG2 (s29pd / 批
                :quant (s29qa / 那)
                :ARG1-of (s29xl / 卸下-01
                    :place (s29pp / 港口
                        :mod (s29bu / 北部)
                        :place (s29gd / local-region
                            :name (s29n4 / name :op1 "加沙")))
                    :temporal (s29qb / 前
                        :op1 (s29kk / 事件
                            :mod (s29kc / 空袭)))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d2)
               (s1d2 :contained s1k)
               (s1k :overlap s1y)
               (s1k :overlap s1t)
               (document-creation-time :overlap s1i)
               (s1k :overlap s2a)
               (document-creation-time :before s2d)
               (s2a :overlap s2d)
               (s2a :before s3f)
               (s3f :before s3x)
               (s3x :overlap s3s)
               (s3x :before s3z)
               (s3z :overlap s3v)
               (s3z :overlap s3rr)
               (document-creation-time :before s3j)
               (document-creation-time :before s3k)
               (document-creation-time :overlap s3u)
               (document-creation-time :before s4r)
               (s4r :overlap s4d)
               (s4d :before s4j)
               (document-creation-time :before s5d)
               (s5d :contained s5f)
               (s5f :before s5r)
               (s5r :overlap s5w)
               (s5w :before s5e)
               (s5e :before s6m)
               (document-creation-time :overlap s6m)
               (s6m :overlap s6f)
               (document-creation-time :before s7d)
               (s7d :contained s7s)
               (s7s :overlap s7t)
               (document-creation-time :before s8t)
               (s8t :before s1k)
               (s8t :overlap s8w)
               (s8w :overlap s8v)
               (s8w :overlap s8v2)
               (s8w :overlap s8zj)
               (document-creation-time :before s9w)
               (s9w :overlap s9f)
               (s9w :overlap s9h)
               (document-creation-time :before s10s)
               (document-creation-time :overlap s10o)
               (document-creation-time :overlap s11c)
               (document-creation-time :overlap s11t)
               (s11t :overlap s11f)
               (document-creation-time :before s12f)
               (s12f :before s1k)
               (s12f :before s12t)
               (s12t :before s12r)
               (s12r :overlap s12g)
               (document-creation-time :before s13x)
               (s13x :before s13e)
               (s13x :before s14q)
               (s14q :overlap s14y)
               (s14q :overlap s14e)
               (s14q :overlap s14l)
               (s14q :before s14p)
               (s14q :before s15x)
               (s15x :overlap s15l)
               (s15l :before s15h)
               (s15h :before s15y)
               (s15y :before s15t)
               (s15t :overlap s15w)
               (s15h :before s16h)
               (s16x :before s16h)
               (s16h :overlap s16l)
               (s16h :before s16k)
               (s16h :before s17m)
               (s17m :overlap s17e)
               (s17d :before s17r)
               (s17r :overlap s17x)
               (document-creation-time :before s18e)
               (s18e :overlap s18l)
               (s18e :overlap s18h)
               (s18e :overlap s18w)
               (s17x :before s19g)
               (document-creation-time :before s19c)
               (s19c :overlap s19f)
               (s19c :overlap s19s)
               (s19s :overlap s19l)
               (s19l :before s19xa)
               (s19xa :overlap s19qu)
               (s19qu :overlap s19pu)
               (document-creation-time :before s20z)
               (s20z :after s20f)
               (s20f :overlap s20y)
               (document-creation-time :before s21f)
               (s21f :before s21r)
               (s21r :overlap s21h)
               (document-creation-time :overlap s21i1)
               (document-creation-time :overlap s21i2)
               (document-creation-time :overlap s21i3)
               (document-creation-time :overlap s22x)
               (document-creation-time :overlap s22y)
               (document-creation-time :before s22f)
               (document-creation-time :before s23z)
               (document-creation-time :before s23y)
               (document-creation-time :before s23y2)
               (document-creation-time :overlap s23l)
               (document-creation-time :before s24m)
               (s24m :before s24d)
               (s24m :overlap s24q)
               (s24d :overlap s24t)
               (document-creation-time :overlap s24c)
               (s24m :before s25y)
               (document-creation-time :before s26d)
               (s26d :contained s26y)
               (s26y :overlap s26z)
               (document-creation-time :before s27x)
               (document-creation-time :overlap s27i)
               (document-creation-time :overlap s27l)
               (document-creation-time :overlap s27l2)
               (document-creation-time :overlap s27h)
               (document-creation-time :overlap s27l3)
               (document-creation-time :overlap s27y)
               (document-creation-time :before s28r)
               (s28r :overlap s28d)
               (document-creation-time :before s28f)
               (s28f :overlap s28t)
               (s28f :overlap s28y)
               (document-creation-time :before s28u)
               (s28u :overlap s28v)
               (s28u :overlap s28x)
               (document-creation-time :before s28b)
               (s28b :overlap s28st)
               (s28st :overlap s28ti)
               (document-creation-time :before s29p)
               (s29p :overlap s29x)
               (s29x :overlap s29s)
               (s29p :before s29e)
               (s29e :before s29l)
               (s29d :after s29e)
               (s29d :contained s29z)
               (s29z :overlap s29v)
               (s29z :overlap s29r)
               (document-creation-time :before s29yu)
               (document-creation-time :before s29xl)
               (document-creation-time :overlap s29i2)
               (document-creation-time :overlap s29i3)
               (s29xl :before s29kk))
    :modal ((root :modal author)
            (author :full-affirmative s1y)
            (author :full-affirmative s1k)
            (author :full-affirmative s1t)
            (author :full-affirmative s1i)
            (author :full-affirmative s1h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3x)
            (author :full-affirmative s3s)
            (author :full-affirmative s3f)
            (author :full-affirmative s3z)
            (author :full-negative s3u)
            (author :full-affirmative s3j)
            (author :full-affirmative s3k)
            (author :full-affirmative s3m)
            (author :full-affirmative s3v)
            (author :full-affirmative s3k2)
            (author :full-affirmative s3rr)
            (author :full-affirmative s4r)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s4i)
            (author :full-affirmative s4g)
            (author :full-affirmative s4e)
            (author :full-affirmative s4h)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5e)
            (author :full-affirmative s6m)
            (author :full-affirmative s6f)
            (author :full-affirmative s7s)
            (author :full-affirmative s7t)
            (author :full-affirmative s8t)
            (author :full-affirmative s8p)
            (author :full-affirmative s8s)
            (author :full-affirmative s8q)
            (author :full-affirmative s8f)
            (author :full-affirmative s8w)
            (author :full-affirmative s8v)
            (author :full-affirmative s8n4)
            (author :full-affirmative s8v2)
            (author :full-affirmative s8zj)
            (author :full-affirmative s9w)
            (author :full-negative s9f)
            (author :full-affirmative s9h)
            (author :full-affirmative s10s)
            (author :full-affirmative s10b)
            (author :full-affirmative s10e)
            (author :full-affirmative s11c)
            (author :full-affirmative s11t)
            (author :full-affirmative s11f)
            (author :full-affirmative s11y)
            (author :full-affirmative s12f)
            (author :full-affirmative s12t)
            (author :full-affirmative s12r)
            (author :full-affirmative s12g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13e)
            (author :full-affirmative s13g)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14e)
            (author :full-affirmative s14z)
            (author :full-affirmative s14l)
            (author :full-affirmative s14p)
            (author :full-affirmative s15x)
            (author :full-affirmative s15l)
            (author :full-affirmative s15h)
            (author :full-affirmative s15y)
            (author :full-affirmative s15r)
            (author :full-affirmative s15t)
            (author :full-affirmative s15w)
            (author :full-affirmative s16h)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s16k)
            (author :full-affirmative s17m)
            (author :full-affirmative s17e)
            (author :full-affirmative s17r)
            (author :full-affirmative s17d)
            (author :full-affirmative s17q)
            (author :full-affirmative s17x)
            (author :full-affirmative s18l)
            (author :full-affirmative s18e)
            (author :full-affirmative s18h)
            (author :full-affirmative s18w)
            (author :full-affirmative s19g)
            (author :full-affirmative s19c)
            (author :full-affirmative s19f)
            (author :full-affirmative s19h)
            (author :full-affirmative s19m)
            (author :full-affirmative s19s)
            (author :full-affirmative s19l)
            (author :full-affirmative s19z2)
            (author :full-affirmative s19xa)
            (author :full-affirmative s19fu)
            (author :full-affirmative s19qu)
            (author :full-affirmative s19pu)
            (author :full-affirmative s20z)
            (author :full-affirmative s20f)
            (author :full-affirmative s20r)
            (author :full-affirmative s20k)
            (author :full-affirmative s20y)
            (author :full-affirmative s21f)
            (author :full-affirmative s21r)
            (author :full-affirmative s21h)
            (author :full-affirmative s21i1)
            (author :full-affirmative s21i2)
            (author :full-affirmative s21i3)
            (author :full-affirmative s22x)
            (author :full-affirmative s22y)
            (author :full-affirmative s22f)
            (author :full-affirmative s23z)
            (author :full-affirmative s23y)
            (author :full-affirmative s23y2)
            (author :full-affirmative s23l)
            (author :full-affirmative s24m)
            (author :full-affirmative s24q)
            (author :full-affirmative s24d)
            (author :full-negative s24t)
            (author :full-affirmative s24c)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26z)
            (author :full-affirmative s27i)
            (author :full-affirmative s27y)
            (author :full-affirmative s27l)
            (author :full-affirmative s27l2)
            (author :full-affirmative s27h)
            (author :full-affirmative s27l3)
            (author :full-affirmative s27x)
            (author :full-affirmative s28r)
            (author :full-affirmative s28d)
            (author :full-affirmative s28s)
            (author :full-affirmative s28f)
            (author :full-affirmative s28t)
            (author :full-affirmative s28y)
            (author :full-affirmative s28u)
            (author :full-affirmative s28v)
            (author :full-affirmative s28x)
            (author :full-affirmative s28b)
            (author :full-affirmative s28st)
            (author :full-affirmative s28ti)
            (author :full-affirmative s29p)
            (author :full-affirmative s29x)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29v)
            (author :full-affirmative s29r)
            (author :full-affirmative s29e)
            (author :full-affirmative s29l)
            (author :full-affirmative s29yu)
            (author :full-affirmative s29xl)
            (author :full-affirmative s29i2)
            (author :full-affirmative s29i3))
    :coref ((s1w :same-entity s3w)
            (s3w :same-entity s11w)
            (s11w :same-entity s12w)
            (s12w :same-entity s13w)
            (s13w :same-entity s19o)
            (s19o :same-entity s20w)
            (s20w :same-entity s24w)
            (s24w :same-entity s29w)
            (s1c :same-entity s2c)
            (s2c :same-entity s4q)
            (s4q :same-entity s14c)
            (s14c :same-entity s15c)
            (s15c :same-entity s17l)
            (s17l :same-entity s19y)
            (s19y :same-entity s20c)
            (s1k :same-event s2a)
            (s2a :same-event s3ks)
            (s3ks :same-event s4k)
            (s4k :same-event s13a)
            (s13a :same-event s21k)
            (s21k :same-event s29kc)
            (s2p :same-entity s17g)
            (s17g :same-entity s24p)
            (s1k :same-event s21k1)
            (s1m :same-entity s12m)
            (s1r :same-entity s3g)
            (s3g :same-entity s6g)
            (s6g :same-entity s13d)
            (s13d :same-entity s26r)
            (s1g :same-entity s7g)
            (s1d :same-entity s14d)
            (s1c :same-entity s14h)
            (s4c :same-entity s5c)
            (s5c :same-entity s6i)
            (s6i :same-entity s8i)
            (s8i :same-entity s12i)
            (s12i :same-entity s23i)
            (s23i :same-entity s28q)
            (s4p :same-entity s5h)
            (s5v :same-event s5e)
            (s8c :same-event s9c)
            (s17p :same-entity s16p)
            (s16c :same-entity s17v)
            (s15v :same-entity s16c)
            (s15q :same-entity s16e)
            (s21k2 :same-event s22k)
            (s21k1 :same-event s22k1)
            (s21k3 :same-event s22k3)
            (s22k :same-event s23p)
            (s17r :same-event s21k3)
            (s14p :same-event s13f)
            (s19r :same-entity s14h)
            (s19v :same-entity s14k)
            (s15k :same-entity s14k)
            (s29f :subset-of s29b)
            (s29f2 :subset-of s29f)
            (s29pc :subset-of s29f)
            (s2p :subset-of s24p)
            (s27v :same-entity s24p)
            (s28j :subset-of s27v)
            (s28k :subset-of s27v)
            (s29e :same-event s3x)
            (s29l :same-event s3s)
            (s13f :same-entity s29pd)
            (s1t :same-event s1h)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1r / and
    :op1 (s1i / identity-91
        :ARG1 (s1a / 案
            :mod (s1v / 遇袭-00
                :ARG1 (s1c / 车队
                    :possessor (s1w / international-organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")
                        :mod (s1h / 人道主义)))
                :place (s1g / local-region
                    :name (s1n2 / name :op1 "加沙"))
                :aspect performance))
        :ARG2 (s1e / 事件
            :mod (s1k / 空袭-01
                :ARG0 (s1m / armed-organization
                    :name (s1n3 / name :op1 "以色列" :op2 "国防军"))
                :ARG1 s1c
                :mod (s1u / 无人机)
                :mod (s1l / 连续)
                :frequency 3
                :unit (s1ci / 次)
                :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1x / 晚))
                :aspect performance))
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1c
        :ARG1 (s1o / 援助-01
            :mod (s1j / 人道)
            :theme (s1f / 粮食))
        :place (s1y / city
            :name (s1n4 / name :op1 "代尔拜莱赫")
            :mod (s1z / 中部)
            :part-of (s1q / local-region
                :name (s1n5 / name :op1 "加沙" :op2 "地带")))
        :temporal (s1t / 当时)
        :mod (s1b / 正在)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :mod (s2m / 人道)
            :quant 7
            :unit (s2u / 名)
            :part-of (s2c / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :quant (s2t / 这)
        :unit (s2f / 场)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3w / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3w
            :ARG1 (s3k / 行动-01
                :mod (s3j0 / 援助-01 :mod (s3h / 人道))
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带"))
                :possessor s3w)
            :aspect process)
        :temporal (s3t / 后
            :op1 (s3o / 发生-01
                :ARG1 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3w
        :ARG1 (s3r / 饶恕-01
            :polarity -
            :mod (s3ke / 可)
            :ARG1 (s3b / 行为
                :mod (s3d1 / and
                    :op1 (s3u / 作为-00
                        :ARG1 (s3f / 粮食)
                        :ARG2 (s3m / 武器 :mod (s3zw / 战争))
                        :aspect process)
                    :op2 (s3j / 进行-01
                        :ARG1 (s3q / 袭击-01
                            :ARG1 (s3y / 援助者 :mod (s3h2 / 人道))
                            :aspect process)
                        :aspect process)))
            :aspect state)
        :aspect performance)
    :op3 (s3s / 表示-01
        :ARG0 (s3l / 领袖
            :mod (s3gj / 各国)
            :mod (s3sj / 世界))
        :ARG1 (s3d / 震惊-00
            :ARG1 s3l
            :aspect state)
        :aspect performance)
    :op4 (s3c / 谴责-01
        :ARG0 s3l
        :ARG1 (s3v / 事件
            :mod (s3k2 / 空袭-01 :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country :name (s4n / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :mod (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 (s4f / 以方)
        :ARG1 (s4id / identity-91
            :ARG1 (s4s / 空袭-01
                :mod (s4z / 这次)
                :aspect performance)
            :ARG2 (s4u / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4h / have-cause-91
                    :ARG2 (s4y / 以为-01
                        :ARG0 s4f
                        :manner (s4w / 误)
                        :ARG1 (s4m / 混入-00
                            :ARG1 (s4p / 成员
                                :mod (s4q / 武装)
                                :part-of (s4o / armed-organization :name (s4n2 / name :op1 "哈马斯")))
                            :place (s4v / 车队)
                            :aspect performance)
                        :aspect state)))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5o / war :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5a / and
        :op1 (s5r / 反击-01
            :ARG0 (s5i / country :name (s5n3 / name :op1 "以色列") :mod (s5m / 方面))
            :ARG1 s5f
            :mod (s5s / 随即)
            :aspect performance)
        :op2 (s5z / 宣战-01
            :ARG0 s5i
            :ARG1 s5h
            :aspect performance))
    :op3 (s5b / 爆发-01
        :ARG1 (s5w / war :name (s5n4 / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / have-cause-91
    :ARG1 (s6m / 面临-01
        :ARG0 (s6g / local-region :name (s6n / name :op1 "加沙" :op2 "地带"))
        :ARG1 (s6e / 饥荒 :mod (s6d / 大) :mod (s6r / 人为))
        :mod (s6z / 正)
        :temporal (s6t / 后 :op1 (s6x / 此))
        :aspect state)
    :ARG2 (s6b / 封锁-01
        :ARG0 (s6i / country :name (s6n2 / name :op1 "以色列"))
        :ARG1 s6g
        :mod (s6q / 等)
        :aspect activity))

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7p / 人员
        :mod (s7w / 工作)
        :quant 173
        :unit (s7n / 名)
        :part-of (s7u / international-organization
            :name (s7n1 / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (s7i / identity-91
                :ARG2 (s7r / international-organization :name (s7n2 / name :op1 "UNRWA"))
                :aspect state)
            :ARG0-of (s7v / 提供-01
                :ARG1 (s7o / 援助-01 :mod (s7h / 人道主义))
                :ARG2 (s7m / 平民 :mod (s7g / local-region :name (s7n3 / name :op1 "加沙")))
                :aspect activity)))
    :temporal (s7t / date-entity :year 2024 :month 4 :day 2)
    :temporal (s7a / 行动-01 :aspect activity)
    :mod (s7y / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8t / 通过-01
    :ARG0 (s8f / 法官
        :part-of (s8u / international-organization :name (s8n / name :op1 "联合国" :op2 "国际法院"))
        :ARG0-of (s8s / 审理-01
            :ARG1 (s8z / 诉-01
                :ARG0 (s8n2 / country :name (s8n3 / name :op1 "南非"))
                :ARG1 (s8i / country :name (s8n4 / name :op1 "以色列"))
                :ARG2 (s8q / 犯下-01
                    :ARG0 s8i
                    :ARG1 (s8y / 罪 :mod (s8g / 灭绝-01 :ARG1 (s8j / 种族)))
                    :aspect performance)
                :aspect performance)
            :aspect activity))
    :ARG1 (s8d / 裁决
        :mod (s8l0 / 临时)
        :ARG0-of (s8r / 要求-02
            :ARG1 s8i
            :ARG2 (s8a / and
                :op1 (s8b1 / 保证-01
                    :ARG0 s8i
                    :mod (s8bz / 必须)
                    :ARG1 (s8e / 进入-01
                        :ARG0 (s8w / 物资 :mod (s8jy / 救援))
                        :ARG1 (s8l / local-region :name (s8n5 / name :op1 "加沙"))
                        :manner (s8m / 阻碍-01 :polarity - :quant (s8rh / 任何) :aspect state)
                        :mod (s8ng / 能够)
                        :aspect process)
                    :aspect process)
                :op2 (s8b2 / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8v / 供应-00
                        :ARG1 (s8x / 水电 :mod (s8jb / 基本) :mod (s8sh / 生活) :mod (s8sx / 所需))
                        :place (s8g2 / local-region :name (s8n6 / name :op1 "加沙" :op2 "地带"))
                        :aspect process)
                    :aspect process)
                :op3 (s8k / 展开-01
                    :ARG0 s8i
                    :ARG1 (s8h / 救援-00 :mod (s8rd / 人道主义))
                    :aspect process))
            :aspect performance))
    :manner (s8y2 / 一致)
    :temporal (s8x2 / temporal-quantity
        :quant 3
        :unit (s8dy / 天)
        :mod (s8q2 / 前 :op1 (s8o / 事发-01 :aspect performance)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9d / 裁决 :mod (s9l / 临时))
    :ARG1 (s9c / contrast-91
        :ARG1 (s9m / 面临-01
            :polarity -
            :ARG0 (s9g / local-region :name (s9n / name :op1 "加沙"))
            :ARG1 (s9r / 危机 :mod (s9h / 大饥荒))
            :mod (s9z / 正)
            :aspect state)
        :ARG2 (s9o / 发生-01
            :ARG1 (s9e / 大饥荒)
            :mod (s9y / 正在)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10d / 死亡-01
        :ARG1 (s10p / 人 :quant 31)
        :place (s10g / local-region :name (s10n / name :op1 "加沙"))
        :mod (s10y / 已经)
        :ARG1-of (s10h / have-cause-91
            :ARG2 (s10o / or
                :op1 (s10m / 营养不良-00 :aspect state)
                :op2 (s10w / 脱水-00 :aspect state)))
        :ARG1-of (s10s / have-source-91
            :ARG2 (s10v / 观察员
                :mod (s10u / international-organization :name (s10n2 / name :op1 "联合国"))
                :ARG0-of (s10b / 报告-01 :aspect performance)))
        :aspect performance)
    :op2 (s10i / include-91
        :ARG1 (s10q / 人 :quant 27)
        :ARG2 s10p
        :aspect state)
    :op3 (s10e / identity-91
        :ARG1 s10q
        :ARG2 (s10c / 儿童)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11w / international-organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11z / 组织
            :mod (s11m / 人道主义)
            :ARG1-of (s11h / 创办-01
                :ARG0 (s11r / individual-person
                    :name (s11n2 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (s11x / identity-91
                        :ARG2 (s11o / and
                            :op1 (s11c / 厨师 :mod (s11k / 著名))
                            :op2 (s11l / 老板 :mod (s11q / 餐馆)))
                        :aspect state))
                :aspect performance))
        :aspect state)
    :op2 (s11d / 致力于-01
        :ARG0 s11w
        :ARG1 (s11p / 提供-01
            :ARG0 s11w
            :ARG1 (s11e / 援助-01 :mod (s11s / 食品))
            :ARG2 (s11l2 / and
                :op1 (s11z2 / 灾民)
                :op2 (s11n3 / 难民)
                :ARG1-of (s11f / 影响-01
                    :ARG0 (s11o2 / or
                        :op1 (s11g / 灾害 :mod (s11t / 自然))
                        :op2 (s11u / 冲突 :mod (s11v / 武装)))
                    :aspect state))
            :place (s11y / 地 :mod (s11ge / 各) :mod (s11sj / 世界))
            :aspect activity)
        :aspect habitual))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :possessor (s12m / armed-organization :name (s12n / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12v / 汽车
            :possessor (s12w / international-organization
                :name (s12n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12z / 曾)
        :temporal (s12d / 两天 :mod (s12q / 前 :op1 (s12o / 事发-01 :aspect performance)))
        :aspect performance)
    :op2 (s12b / and
        :op1 (s12c / 投诉-01
            :ARG0 s12w
            :ARG2 (s12t / country :name (s12n3 / name :op1 "以色列"))
            :mod (s12l / 立刻)
            :aspect performance)
        :op2 (s12r / 要求-01
            :ARG0 s12w
            :ARG2 s12t
            :ARG1 (s12g / 保障-01
                :ARG1 (s12e / 安全
                    :possessor (s12h / 人员 :mod (s12j / 人道) :mod (s12x / 工作)))
                :aspect process)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13c / 卸下-01
    :ARG0 (s13w / international-organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13y / 约 :op1 100)
        :unit (s13u / 公吨)
        :purpose (s13p / 救援-00 :mod (s13h / 人道主义) :aspect process))
    :source (s13s / 货船
        :place (s13b / 港口
            :mod (s13r / 北部)
            :part-of (s13g / local-region :name (s13n2 / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13t / temporal-quantity
        :quant (s13o / 一)
        :unit (s13x / 小时)
        :mod (s13q / 前 :op1 (s13v / 发生-01 :ARG1 (s13k / 空袭-01 :aspect performance) :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14f / 前往-01
    :ARG0 (s14h / 货车
        :quant (s14i / 一)
        :unit (s14j / 辆)
        :possessor (s14o / 组织 :mod (s14m / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资 :mod (s14x / 救援))
            :aspect activity)
        :ARG1-of (s14e / 护送-01
            :ARG0 (s14c / 车队
                :part (s14q / 汽车 :quant 3 :unit (s14u0 / 辆)))
            :aspect activity))
    :ARG1 (s14k / 仓库
        :ARG0-of (s14l / 位于-01
            :ARG1 (s14d / city :name (s14n / name :op1 "代尔拜莱赫"))
            :aspect state)
        :purpose (s14u / 存放-01
            :ARG1 (s14r / 粮食 :mod (s14z / 救援))
            :aspect process))
    :temporal (s14t / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15m / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15s / 小型)
            :mod (s15g0 / 制导 :mod (s15jq / 精确))
            :possessor (s15u / 无人机
                :possessor (s15j / military :name (s15n / name :op1 "以军"))))
        :ARG1 (s15c / 汽车
            :ord (ordinal-entity :value 1 :unit (s15w0 / 辆)))
        :mod (s15z0 / 首先)
        :temporal (s15t / 后
            :op1 (s15b / and
                :op1 (s15x / 卸下-01
                    :ARG0 (s15v / 车队)
                    :ARG1 (s15f / 粮食)
                    :aspect performance)
                :op2 (s15l / 离开-01
                    :ARG0 s15v
                    :ARG1 (s15k / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15y / 移动-01
        :ARG0 (s15r / 人员 :ARG1-of (s15z / 存活-00 :aspect performance))
        :goal (s15e / 车 :ord (ordinal-entity :value 2 :unit (s15w1 / 辆)))
        :aspect performance)
    :op3 (s15g / 逃跑-01
        :ARG0 s15r
        :aspect performance)
    :op4 (s15h / 呼救-01
        :ARG0 s15r
        :instrument (s15wl / 无线电)
        :ARG2 (s15o / 上级)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16m / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车 :ord (ordinal-entity :value 2 :unit (s16w / 辆)))
        :mod (s16y / 也)
        :temporal (s16t / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16s / 秒钟 :quant (s16q / 数十))
                :aspect activity))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16p / 位置
            :mod (s16k / 击毁-00
                :ARG1 (s16q1 / 汽车 :ord (ordinal-entity :value 1 :unit (s16w2 / 辆)))
                :aspect performance))
        :ARG2 (s16e / distance-quantity :quant (s16y1 / 约 :op1 900) :unit (s16m1 / 米))
        :mod (s16j / 仅)
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / but-91
        :ARG1 (s17y / and
            :op1 (s17m / 移动-01
                :ARG0 (s17s / 幸存者)
                :goal (s17c / 汽车 :ord (ordinal-entity :value 3 :unit (s17w / 辆)))
                :aspect performance)
            :op2 (s17f / 逃命-00
                :ARG0 s17s
                :mod (s17j / 继续)
                :aspect activity))
        :ARG2 (s17r / 袭击-01
            :ARG0 (s17u / 无人机)
            :ARG1 s17s
            :ord (ordinal-entity :value 3 :unit (s17ci / 次))
            :temporal (s17t / 后
                :op1 (s17v / 驶离-00
                    :ARG0 s17s
                    :ARG1 (s17l / 地点
                        :mod (s17x / 袭击-01
                            :ARG1 (s17e / 车 :ord (ordinal-entity :value 2 :unit (s17w2 / 辆)))
                            :aspect performance))
                    :extent (s17d1 / distance-quantity :quant (s17y1 / 约 :op1 1.6) :unit (s17g / 公里))
                    :aspect performance))
            :aspect performance))
    :op2 (s17d / 身亡-01
        :ARG0 (s17h / 工作者
            :mod (s17m2 / 人道)
            :quant 7
            :unit (s17n / 名)
            :part-of (s17k / 车队))
        :mod (s17q / 全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18z0 / 整个)
            :mod (s18e / 逃离-01
                :ARG1 (s18z / 追杀-00 :aspect activity)
                :aspect activity))
        :ARG1 (s18q / distance-quantity :quant 2.43 :unit (s18g / 公里))
        :aspect state)
    :op2 (s18m / 命中-01
        :ARG1 (s18c / 车
            :quant (s18y / 一)
            :unit (s18w / 辆)
            :mod (s18x / 每))
        :manner (s18j / 精确)
        :mod (s18h / 几乎)
        :mod (s18du / 都)
        :temporal (s18t / 过程)
        :aspect performance)
    :op3 (s18n / 命中-01
        :ARG1 (s18v / 车
            :ord (ordinal-entity :value 2 :unit (s18w2 / 辆))
            :ARG1-of (s18i / include-91 :ARG2 s18c))
        :manner (s18zj / 直接)
        :mod (s18gn / 更)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19g / 得到-01
        :ARG0 (s19t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s19i / 情报
            :ARG0-of (s19c0 / 称-01
                :ARG1 (s19f / 发现-01
                    :ARG1 (s19m / 混-00
                        :ARG0 (s19r / 人员
                            :mod (s19q0 / 武装)
                            :quant (s19o0 / 一)
                            :unit (s19n0 / 名)
                            :ARG0-of (s19h / 持有-01 :ARG1 (s19u / 枪械) :aspect state))
                        :place (s19v / 货车 :mod (s19k0 / 该))
                        :aspect state)
                    :temporal (s19x / 当时)
                    :aspect performance)
                :aspect performance))
        :ARG1-of (s19s2 / have-source-91
            :ARG2 (s19s / 说法 :possessor (s19j / military :name (s19n / name :op1 "以军"))))
        :aspect performance)
    :op2 (s19b / but-91
        :ARG1 (s19c / contrast-91
            :ARG1 (s19l / 停留-01
                :ARG0 (s19a2 / and :op1 s19r :op2 s19v)
                :place (s19k / 仓库)
                :aspect state)
            :ARG2 (s19e / 离开-01
                :ARG0 (s19q / 车队
                    :possessor (s19wc / international-organization
                        :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19k
                :manner (s19o / 路线
                    :ARG1-of (s19p / 批准-01
                        :ARG0 s19j
                        :temporal (s19z0 / 事先)
                        :aspect performance))
                :aspect performance))
        :ARG2 (s19d / 下达-01
            :ARG0 (s19n3 / 部门
                :ARG0-of (s19z / 负责-01
                    :ARG1 (s19w / 确保-01
                        :ARG1 (s19y / 安全 :mod (s19ro / 路线 :mod (s19jt / 交通)))
                        :aspect process)
                    :aspect state))
            :ARG1 (s19m2 / 命令 :mod (s19ga / 攻击))
            :ARG2 (s19o2 / 操作员 :mod (s19w2 / 无人机))
            :mod (s19hs / 还是)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20w / international-organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20f / 发动-01
        :ARG0 (s20j / military :name (s20n2 / name :op1 "以军"))
        :ARG1 (s20a / 袭击-01 :ARG1 (s20c / 车队) :aspect performance)
        :place (s20p / local-region
            :name (s20n3 / name :op1 "去" :op2 "冲突" :op3 "地带")
            :ARG1-of (s20k / 控制-01 :ARG0 s20j :aspect state))
        :mod (s20hs / 还是)
        :ARG1-of (s20h / have-concessive-condition-91
            :ARG2 (s20i / 印有-01
                :ARG1 (s20b / 标志 :possessor (s20t / 团体 :mod (s20m / 该)))
                :place (s20q / and
                    :op1 (s20r / 车顶 :part-of (s20v / 汽车 :part-of s20c))
                    :op2 (s20s / 侧面 :part-of s20v))
                :manner (s20ql / 清楚)
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21j / 进行-01
        :ARG0 (s21o / organization
            :name (s21n / name :op1 "啤令猫")
            :mod (s21m / 调查)
            :mod (s21r / 报导))
        :ARG1 (s21y / 分析-01 :mod (s21x / 影像) :aspect activity)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21h / have-91
            :ARG1 (s21k / 空袭-01 :mod (s21z / 这次) :aspect performance)
            :ARG2 (s21t / 特征
                :possessor (s21i2 / 空袭-01
                    :ARG0 (s21c / country :name (s21n2 / name :op1 "以色列"))
                    :mod (s21jz / 精准)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op3 (s21d1 / identity-91
        :ARG1 (s21co1 / 坐标
            :possessor (s21k1 / 空袭-01 :ord (ordinal-entity :value 1 :unit (s21c1 / 次)) :aspect performance))
        :ARG2 (s21a1 / and
            :op1 (s21b1 / 北纬 :quant 31.4118 :unit (s21u1 / °))
            :op2 (s21e1 / 东经 :quant 34.3231 :unit (s21u2 / °)))
        :aspect state)
    :op4 (s21d2 / identity-91
        :ARG1 (s21co2 / 坐标
            :possessor (s21k2 / 空袭-01 :ord (ordinal-entity :value 2 :unit (s21c2 / 次)) :aspect performance))
        :ARG2 (s21a2 / and
            :op1 (s21b2 / 北纬 :quant 31.4168 :unit (s21u3 / °))
            :op2 (s21e2 / 东经 :quant 34.3290 :unit (s21u4 / °)))
        :aspect state)
    :op5 (s21d3 / identity-91
        :ARG1 (s21co3 / 坐标
            :possessor (s21k3 / 空袭-01 :ord (ordinal-entity :value 3 :unit (s21c3 / 次)) :aspect performance))
        :ARG2 (s21a3 / and
            :op1 (s21b3 / 北纬 :quant 31.4005 :unit (s21u5 / °))
            :op2 (s21e3 / 东经 :quant 34.3115 :unit (s21u6 / °)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG1 (s22p / 位置
            :mod (s22v / 发生-01
                :ARG1 (s22k / 空袭-01 :ord (ordinal-entity :value 2 :unit (s22c2 / 次)) :aspect performance)
                :aspect performance))
        :ARG2 (s22k1 / 空袭-01 :ord (ordinal-entity :value 1 :unit (s22c1 / 次)) :aspect performance)
        :extent (s22e / distance-quantity :quant 800 :unit (s22m / 米))
        :aspect state)
    :op2 (s22y / 相隔-00
        :ARG1 (s22c / 空袭-01 :ord (ordinal-entity :value 3 :unit (s22c3 / 次)) :aspect performance)
        :ARG2 (s22q / 位置 :possessor s22k)
        :extent (s22e2 / distance-quantity :quant 1.6 :unit (s22g / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23z / 指定-01
        :ARG0 (s23i / country :name (s23n / name :op1 "以色列"))
        :ARG1 (s23d / 道路
            :part-of (s23k / 地点
                :mod (s23m / 遇袭-00 :quant 2 :mod (s23t / 头) :aspect performance)))
        :ARG2 (s23r / 道路
            :mod (s23u / 可用-01
                :ARG1 (s23e / 援助-01 :mod (s23h0 / 人道主义))
                :aspect state))
        :ARG1-of (s23s / have-source-91
            :ARG2 (s23o / organization
                :name (s23n2 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23oi / identity-91
                    :ARG2 (s23oc / organization :name (s23n3 / name :op1 "OCHA"))
                    :aspect state)))
        :aspect performance)
    :op2 (s23h / have-place-91
        :ARG1 (s23l / 地点
            :mod (s23m2 / 遇袭-00 :ord (ordinal-entity :value 3 :unit (s23ci / 次)) :aspect performance))
        :ARG2 (s23p / 旁边 :op1 s23d)
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-00
        :ARG0 (s24o2 / organization
            :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月会"))
        :ARG1 (s24w / 工作者
            :mod (s24r / 人道)
            :quant 7
            :unit (s24u / 名)
            :possessor (s24o / international-organization
                :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24q / 穿着-01
                :ARG1 (s24z / 装备 :mod (s24y / 保护))
                :aspect state))
        :goal (s24h / facility
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24c / city
                :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24j / 进行-01
            :ARG1 (s24k / 抢救-01 :aspect process)
            :aspect process)
        :aspect performance)
    :ARG2 (s24d / 身亡-01
        :ARG0 s24w
        :mod (s24x / 全员)
        :temporal (s24t / 最终)
        :manner (s24g / 治-00 :polarity - :aspect process)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-00
    :ARG1 (s25i / 遗体)
    :ARG2 (s25h / 医院
        :place (s25n / 南部
            :part-of (s25g / local-region :name (s25n2 / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运回-01
        :ARG1 (s26i / 遗体
            :possessor (s26p / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26w / 外籍)
                :mod (s26k / 工作)))
        :path (s26e / country :name (s26n / name :op1 "埃及"))
        :goal (s26g0 / 国 :mod (s26y2 / 原居))
        :temporal (s26t / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26b / 葬-01
        :ARG1 (s26q / 雇员 :mod (s26r / 巴勒斯坦))
        :place (s26g / local-region :name (s26n2 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / identity-91
        :ARG1 (s27p1 / 人
            :quant 1
            :part-of (s27v / 遇难者))
        :ARG2 (s27b / 巴勒斯坦人
            :ARG1-of (s27y / 居于-00
                :place (s27l / city
                    :name (s27n / name :op1 "拉法" :op2 "市")
                    :mod (s27s0 / 南部)
                    :part-of (s27g / local-region :name (s27n2 / name :op1 "加沙")))
                :mod (s27z / 原)
                :aspect state))
        :aspect state)
    :op2 (s27l1 / 来自-01
        :ARG0 (s27p2 / 人 :quant 1 :part-of s27v)
        :ARG1 (s27pl / country :name (s27n3 / name :op1 "波兰"))
        :aspect state)
    :op3 (s27l2 / 来自-01
        :ARG0 (s27p3 / 人 :quant 1 :part-of s27v)
        :ARG1 (s27au / country :name (s27n4 / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27h / have-91
        :ARG1 (s27p4 / 人 :quant 1 :part-of s27v)
        :ARG2 (s27gj / 国籍
            :mod (s27sh / 双重)
            :mod (s27an / and
                :op1 (s27us / country :name (s27n5 / name :op1 "美国"))
                :op2 (s27ca / country :name (s27n6 / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27l3 / 来自-01
        :ARG0 (s27p5 / 人 :quant 3 :mod (s27ow / 另外) :part-of s27v)
        :ARG1 (s27uk / country :name (s27n7 / name :op1 "英国"))
        :aspect state)
    :op6 (s27f / 服役-01
        :ARG0 (s27w / 工作者
            :quant (s27q / 两)
            :unit (s27u / 名)
            :mod (s27r / 人道)
            :mod (s27e / 英国)
            :ARG0-of (s27d / 遇难-00 :aspect performance)
            :ARG1-of (s27in / include-91 :ARG2 s27p5))
        :place (s27m / military
            :name (s27n8 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27z2 / 曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28r1 / 要求-02
        :ARG0 (s28h1 / 家属
            :possessor (s28w1 / 工作者 :mod (s28m1 / 人道) :mod (s28a1 / 澳大利亚籍)))
        :ARG2 (s28d1 / 调查-01
            :ARG1 (s28j / 涉及-01
                :polarity umr-unknown
                :ARG0 (s28e / 事件)
                :ARG1 (s28z / 罪行 :mod (s28zz / 战争))
                :aspect state)
            :aspect process)
        :aspect performance)
    :op2 (s28r2 / 拒绝-01
        :ARG0 (s28h2 / 家属
            :possessor (s28w2 / 工作者 :mod (s28m2 / 人道) :mod (s28a2 / 美加籍)))
        :ARG1 (s28c / 接受-01
            :ARG0 s28h2
            :ARG1 (s28d / 道歉-01
                :ARG0 (s28i / country :name (s28n / name :op1 "以色列"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s28r3 / 要求-02
        :ARG0 s28h2
        :ARG2 (s28k / 展开-01
            :ARG1 (s28d2 / 调查-01 :mod (s28du / 独立) :aspect process)
            :aspect process)
        :aspect performance)
    :op4 (s28r4 / 要求-02
        :ARG0 s28h2
        :ARG1 (s28us / country :name (s28n2 / name :op1 "美国"))
        :ARG2 (s28t / 停止-01
            :ARG0 s28us
            :ARG1 (s28p / 提供-01
                :ARG0 s28us
                :ARG1 (s28wq / 武器)
                :ARG2 s28i
                :aspect activity)
            :aspect process)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29p0 / 计划-01
            :ARG0 (s29w / international-organization
                :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1 (s29c / 协调-01
                :ARG0 s29w
                :ARG1 (s29s / 供应-01
                    :ARG0 s29w
                    :ARG1 (s29f / 粮食 :quant 340 :unit (s29u / 公吨))
                    :ARG2 (s29m / 平民 :mod (s29g / local-region :name (s29n2 / name :op1 "加沙")))
                    :aspect process)
                :aspect process)
            :mod (s29y / 原本)
            :aspect endeavor)
        :ARG2 (s29z / 折返-01
            :ARG0 (s29q / 船队
                :mod (s29h / 货船)
                :ord (ordinal-entity :value 2 :unit (s29d / 队))
                :ARG0-of (s29k / 前往-01
                    :ARG1 s29g
                    :purpose (s29x / 运送-01
                        :ARG1 (s29j0 / 粮食 :mod (s29jy / 救援))
                        :aspect process)
                    :aspect activity))
            :goal (s29c2 / country :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29t / date-entity :month 4 :day 3)
            :temporal (s29h2 / 后
                :op1 (s29e / 宣布-01
                    :ARG0 s29w
                    :ARG1 (s29p / 暂停-01
                        :ARG1 (s29ac / 行动-01 :mod (s29rd / 人道主义) :place s29g)
                        :aspect process)
                    :aspect performance))
            :aspect performance))
    :op2 (s29i / identity-91
        :ARG1 (s29g2 / 粮食
            :quant (s29y2 / 约 :op1 240)
            :unit (s29u2 / 公吨)
            :ARG1-of (s29v / 运载-01 :ARG0 s29q :aspect activity))
        :ARG2 (s29o / 批
            :ord (ordinal-entity :value 2)
            :part-of (s29r / 粮 :mod (s29ey / 援助)))
        :aspect state)
    :op3 (s29i2 / identity-91
        :ARG1 (s29j / 批次
            :ord (ordinal-entity :value 1)
            :quant 100
            :unit (s29u3 / 公吨))
        :ARG2 (s29o2 / 批
            :quant (s29yi / 一)
            :ARG1-of (s29xe / 卸下-01
                :path (s29bt / 港口 :mod (s29bu / 北部) :part-of (s29gz / local-region :name (s29n4 / name :op1 "加沙")))
                :temporal (s29qq / 前 :op1 (s29ev / 事件 :mod (s29kk / 空袭-01 :mod (s29bc / 本次) :aspect performance)))
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1k)
               (s1k :overlap s1v)
               (s1k :overlap s1p)
               (document-creation-time :overlap s1i)
               (s1k :overlap s2a)
               (s2a :after s2d)
               (s2d :overlap s2h)
               (s1k :overlap s3o)
               (s3o :after s3x)
               (s3x :overlap s3z)
               (s3x :overlap s3p)
               (s3x :after s3s)
               (s3s :overlap s3d)
               (s3s :overlap s3c)
               (s3z :overlap s3r)
               (s3z :overlap s3u)
               (s3z :overlap s3j)
               (s3j :overlap s3q)
               (s3c :overlap s3k2)
               (document-creation-time :before s4c)
               (s4c :overlap s4d)
               (s4c :before s4s)
               (s4c :after s4k)
               (s4s :overlap s4y)
               (s4y :overlap s4m)
               (s4k :overlap s4id)
               (document-creation-time :before s5d)
               (s5d :contained s5f)
               (s5f :after s5r)
               (s5r :overlap s5z)
               (s5r :after s5b)
               (s5b :after s6m)
               (document-creation-time :overlap s6m)
               (s6m :overlap s6b)
               (document-creation-time :before s7t)
               (s7t :contained s7d)
               (s7d :overlap s7a)
               (document-creation-time :overlap s7v)
               (document-creation-time :overlap s7i)
               (s1k :depends-on s8x2)
               (s8x2 :contained s8t)
               (s8t :overlap s8s)
               (s8s :overlap s8z)
               (s8z :after s8q)
               (s8t :overlap s8r)
               (s8r :after s8b1)
               (s8r :after s8b2)
               (s8r :after s8k)
               (s8b1 :overlap s8e)
               (s8b1 :overlap s8m)
               (s8b2 :overlap s8v)
               (s8k :overlap s8h)
               (s8t :overlap s9w)
               (s9w :overlap s9m)
               (s9w :overlap s9o)
               (document-creation-time :before s10d)
               (s10d :overlap s10m)
               (s10d :overlap s10w)
               (document-creation-time :before s10b)
               (s10b :after s10d)
               (s10d :overlap s10i)
               (s10d :overlap s10e)
               (document-creation-time :overlap s11i)
               (s11i :after s11h)
               (document-creation-time :overlap s11d)
               (s11d :overlap s11p)
               (s11p :overlap s11f)
               (s1k :depends-on s12d)
               (s12d :contained s12k)
               (s12k :after s12c)
               (s12c :overlap s12r)
               (s12r :after s12g)
               (s1k :depends-on s13t)
               (s13t :contained s13c)
               (s13c :overlap s13p)
               (s13c :depends-on s14t)
               (s14t :contained s14f)
               (s14f :overlap s14y)
               (s14f :overlap s14e)
               (s14f :after s14u)
               (s14f :overlap s14l)
               (s14f :overlap s15x)
               (s15x :after s15l)
               (s15x :after s15m)
               (s15m :after s15z)
               (s15m :after s15y)
               (s15y :overlap s15g)
               (s15y :overlap s15h)
               (s15m :after s16x)
               (s16x :after s16m)
               (s16m :overlap s16l)
               (s16m :before s16k)
               (s16m :after s17v)
               (s17v :before s17x)
               (s17v :after s17r)
               (s17r :after s17m)
               (s17m :overlap s17f)
               (s17r :overlap s17d)
               (document-creation-time :before s18l)
               (s18l :overlap s18e)
               (s18e :overlap s18z)
               (s18l :overlap s18t)
               (s18t :contained s18m)
               (s18m :overlap s18n)
               (document-creation-time :before s19g)
               (s19g :overlap s19f)
               (s19g :overlap s19x)
               (s19x :contained s19m)
               (s19m :overlap s19h)
               (s19f :overlap s19l)
               (s19l :overlap s19e)
               (s19e :after s19d)
               (s19e :before s19p)
               (s19d :overlap s19z)
               (s19d :overlap s19w)
               (document-creation-time :before s20f)
               (s20z :after s20f)
               (s20f :overlap s20a)
               (s20f :overlap s20i)
               (s20f :overlap s20k)
               (document-creation-time :before s21j)
               (s21j :overlap s21b)
               (s21b :overlap s21h)
               (document-creation-time :overlap s21d1)
               (document-creation-time :overlap s21d2)
               (document-creation-time :overlap s21d3)
               (document-creation-time :overlap s21y)
               (document-creation-time :overlap s22x)
               (document-creation-time :overlap s22y)
               (s22x :overlap s22v)
               (document-creation-time :before s23z)
               (s23z :overlap s23h)
               (s23z :overlap s23u)
               (document-creation-time :before s24m)
               (s24m :after s24d)
               (s24m :overlap s24j)
               (s24j :overlap s24k)
               (s24m :overlap s24q)
               (s24d :overlap s24g)
               (s24d :after s25y)
               (document-creation-time :before s26t)
               (s26t :contained s26y)
               (s26t :contained s26b)
               (document-creation-time :before s27i)
               (document-creation-time :before s27l1)
               (document-creation-time :before s27l2)
               (document-creation-time :before s27h)
               (document-creation-time :before s27l3)
               (document-creation-time :before s27f)
               (document-creation-time :before s27d)
               (s27i :overlap s27y)
               (document-creation-time :before s28r1)
               (s28r1 :after s28d1)
               (s28d1 :overlap s28j)
               (document-creation-time :before s28r2)
               (s28r2 :after s28c)
               (s28c :after s28d)
               (s28r2 :overlap s28r3)
               (s28r3 :after s28k)
               (s28k :overlap s28d2)
               (s28r3 :overlap s28r4)
               (s28r4 :after s28t)
               (s28t :overlap s28p)
               (document-creation-time :before s29p0)
               (s29p0 :after s29c)
               (s29c :overlap s29s)
               (s29t :contained s29z)
               (document-creation-time :before s29t)
               (s29z :after s29e)
               (s29e :overlap s29p)
               (s29z :overlap s29k)
               (s29k :after s29x)
               (s29i :overlap s29v)
               (s1k :depends-on s29qq)
               (s29qq :contained s29xe))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1v)
            (author :full-affirmative s1k)
            (author :full-affirmative s1p)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3x)
            (author :full-affirmative s3p)
            (author :full-affirmative s3o)
            (author :full-affirmative s3z)
            (author :full-negative s3r)
            (author :full-affirmative s3u)
            (author :full-affirmative s3j)
            (author :full-affirmative s3q)
            (author :full-affirmative s3s)
            (author :full-affirmative s3d)
            (author :full-affirmative s3c)
            (author :full-affirmative s3k2)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4k)
            (author :full-affirmative s4id)
            (author :full-affirmative s4s)
            (author :full-affirmative s4y)
            (author :full-affirmative s4m)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7d)
            (author :full-affirmative s7v)
            (author :full-affirmative s7i)
            (author :full-affirmative s7a)
            (author :full-affirmative s8t)
            (author :full-affirmative s8s)
            (author :full-affirmative s8z)
            (author :full-affirmative s8q)
            (author :full-affirmative s8r)
            (author :full-affirmative s8b1)
            (author :full-affirmative s8e)
            (author :full-negative s8m)
            (author :full-affirmative s8b2)
            (author :full-affirmative s8v)
            (author :full-affirmative s8k)
            (author :full-affirmative s8h)
            (author :full-affirmative s8o)
            (author :full-affirmative s9w)
            (author :full-negative s9m)
            (author :full-affirmative s9o)
            (author :full-affirmative s10d)
            (author :full-affirmative s10m)
            (author :full-affirmative s10w)
            (author :full-affirmative s10b)
            (author :full-affirmative s10i)
            (author :full-affirmative s10e)
            (author :full-affirmative s11i)
            (author :full-affirmative s11h)
            (author :full-affirmative s11x)
            (author :full-affirmative s11d)
            (author :full-affirmative s11p)
            (author :full-affirmative s11f)
            (author :full-affirmative s12k)
            (author :full-affirmative s12o)
            (author :full-affirmative s12c)
            (author :full-affirmative s12r)
            (author :full-affirmative s12g)
            (author :full-affirmative s13c)
            (author :full-affirmative s13p)
            (author :full-affirmative s13v)
            (author :full-affirmative s14f)
            (author :full-affirmative s14y)
            (author :full-affirmative s14e)
            (author :full-affirmative s14l)
            (author :full-affirmative s14u)
            (author :full-affirmative s15m)
            (author :full-affirmative s15x)
            (author :full-affirmative s15l)
            (author :full-affirmative s15z)
            (author :full-affirmative s15y)
            (author :full-affirmative s15g)
            (author :full-affirmative s15h)
            (author :full-affirmative s16m)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s16k)
            (author :full-affirmative s17m)
            (author :full-affirmative s17f)
            (author :full-affirmative s17r)
            (author :full-affirmative s17v)
            (author :full-affirmative s17x)
            (author :full-affirmative s17d)
            (author :full-affirmative s18l)
            (author :full-affirmative s18e)
            (author :full-affirmative s18z)
            (author :full-affirmative s18m)
            (author :full-affirmative s18n)
            (author :full-affirmative s19g)
            (author :full-affirmative s19c0)
            (author :full-affirmative s19f)
            (author :full-affirmative s19m)
            (author :full-affirmative s19h)
            (author :full-affirmative s19l)
            (author :full-affirmative s19e)
            (author :full-affirmative s19p)
            (author :full-affirmative s19d)
            (author :full-affirmative s19z)
            (author :full-affirmative s19w)
            (author :full-affirmative s20z)
            (author :full-affirmative s20f)
            (author :full-affirmative s20a)
            (author :full-affirmative s20i)
            (author :full-affirmative s20k)
            (author :full-affirmative s21j)
            (author :full-affirmative s21y)
            (author :full-affirmative s21b)
            (author :full-affirmative s21h)
            (author :full-affirmative s21k)
            (author :full-affirmative s21i2)
            (author :full-affirmative s21d1)
            (author :full-affirmative s21d2)
            (author :full-affirmative s21d3)
            (author :full-affirmative s22x)
            (author :full-affirmative s22v)
            (author :full-affirmative s22y)
            (author :full-affirmative s23z)
            (author :full-affirmative s23m)
            (author :full-affirmative s23u)
            (author :full-affirmative s23h)
            (author :full-affirmative s23m2)
            (author :full-affirmative s24m)
            (author :full-affirmative s24q)
            (author :full-affirmative s24j)
            (author :full-affirmative s24k)
            (author :full-affirmative s24d)
            (author :full-negative s24g)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26b)
            (author :full-affirmative s27i)
            (author :full-affirmative s27y)
            (author :full-affirmative s27l1)
            (author :full-affirmative s27l2)
            (author :full-affirmative s27h)
            (author :full-affirmative s27l3)
            (author :full-affirmative s27f)
            (author :full-affirmative s27d)
            (author :full-affirmative s28r1)
            (author :full-affirmative s28d1)
            (author :unspecified s28j)
            (author :full-affirmative s28r2)
            (author :full-affirmative s28c)
            (author :full-affirmative s28d)
            (author :full-affirmative s28r3)
            (author :full-affirmative s28k)
            (author :full-affirmative s28d2)
            (author :full-affirmative s28r4)
            (author :full-affirmative s28t)
            (author :full-affirmative s28p)
            (author :full-affirmative s29p0)
            (author :full-affirmative s29c)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29k)
            (author :full-affirmative s29x)
            (author :full-affirmative s29e)
            (author :full-affirmative s29p)
            (author :full-affirmative s29i)
            (author :full-affirmative s29v)
            (author :full-affirmative s29i2)
            (author :full-affirmative s29xe)
            (author :full-affirmative s29kk))
    :coref ((s1w :same-entity s3w)
            (s3w :same-entity s11w)
            (s11w :same-entity s12w)
            (s12w :same-entity s13w)
            (s13w :same-entity s14o)
            (s14o :same-entity s19wc)
            (s19wc :same-entity s20w)
            (s20w :same-entity s24o)
            (s24o :same-entity s29w)
            (s1c :same-entity s2c)
            (s2c :same-entity s4v)
            (s4v :same-entity s14c)
            (s14c :same-entity s15v)
            (s15v :same-entity s17k)
            (s17k :same-entity s19q)
            (s19q :same-entity s20c)
            (s1k :same-event s2a)
            (s2a :same-event s3e)
            (s3e :same-event s3v)
            (s3v :same-event s4s)
            (s4s :same-event s8o)
            (s8o :same-event s12o)
            (s12o :same-event s13v)
            (s13v :same-event s21k)
            (s21k :same-event s29kk)
            (s2d :same-event s17d)
            (s17d :same-event s24d)
            (s2w :same-entity s17h)
            (s17h :same-entity s24w)
            (s4i :same-entity s5i)
            (s5i :same-entity s6i)
            (s6i :same-entity s8i)
            (s8i :same-entity s12t)
            (s12t :same-entity s23i)
            (s23i :same-entity s28i)
            (s1m :same-entity s12m)
            (s12m :same-entity s15j)
            (s15j :same-entity s19j)
            (s19j :same-entity s20j)
            (s4o :same-entity s5h)
            (s1q :same-entity s3g)
            (s3g :same-entity s6g)
            (s6g :same-entity s8g2)
            (s8g2 :same-entity s13g)
            (s13g :same-entity s26g)
            (s1g :same-entity s7g)
            (s7g :same-entity s8l)
            (s8l :same-entity s9g)
            (s9g :same-entity s10g)
            (s1y :same-entity s14d)
            (s14d :same-entity s24c)
            (s3p :same-event s29p)
            (s3x :same-event s29e)
            (s3k :same-event s29ac)
            (s26t :same-entity s29t)
            (s15e :same-entity s16c)
            (s16c :same-entity s17e)
            (s17e :same-entity s18v)
            (s15c :same-entity s16q1)
            (s13f :same-entity s29j)
            (s29g2 :subset-of s29f)
            (s29j :subset-of s29f)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1x14 / 案
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x15 / 遇袭-00
                :ARG0 (s1x16 / 车队
                    :possessor-of (s1i6 / international-organization
                        :name (s1n7 / name
                            :op1 "世界"
                            :op2 "中央"
                            :op3 "厨房")))
                :place (s1l / local-region
                    :name (s1n / name
                        :op1 "加沙"))
                :aspect performance)))
    :ARG2 (s1x4 / 事件
        :mod (s1x / 空袭-01
            :ARG0 (s1a / armed-organization
                :name (s1n3 / name
                    :op1 "国防军")
                :possessor-of (s1c / country
                    :name (s1n2 / name
                        :op1 "以色列")))
            :ARG1 (s1x2 / 车队
                :possessor-of (s1i4 / international-organization
                    :name (s1n4 / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")
                    :ARG1-of (s1i5 / identity-91
                        :ARG2 (s1x6 / 组织
                            :mod (s1x7 / 人道主义)))))
            :instrument (s1x5 / 无人机)
            :frequency 3
            :manner (s1x3 / 连续)
            :temporal (s1t / temporal-quantity
                :year 2024
                :month 4
                :day 1
                :dayperiod (s1x8 / 晚))
            :temporal (s1x9 / 提供-01
                :ARG0 s1i4
                :ARG1 (s1x10 / 援助-01
                    :ARG1 (s1x11 / 粮食)
                    :mod (s1x12 / 人道)
                    :aspect process)
                :place (s1c2 / city
                    :name (s1n5 / name
                        :op1 "代尔拜莱赫")
                    :part (s1x13 / 中部
                        :part (s1l2 / local-region
                            :name (s1n6 / name
                                :op1 "加沙"
                                :op2 "地带"))))
                :aspect activity)
            :aspect performance
            :unit (s1x17 / 次)))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2x4 / 身亡-01
        :ARG0 (s2x6 / 工作者
            :mod (s2x7 / 人道)
            :quant 7
            :unit "名"
            :part (s2x8 / 车队))
        :aspect performance)
    :ARG2 (s2x2 / 袭击-01
        :mod (s2x / 这场)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3i2 / international-organization
            :name (s3n / name
                :op1 "世界"
                :op2 "中央"
                :op3 "厨房")
            :polarity -)
        :ARG1 (s3x2 / 暂停-01
            :ARG1 (s3x3 / 行动-01
                :mod (s3x4 / 人道)
                :mod (s3x18 / 援助-01)
                :place (s3l / local-region
                    :name (s3n2 / name
                        :op1 "加沙"
                        :op2 "地带"))
                :possessor s3i2)
            :aspect performance)
        :aspect performance)
    :op2 (s3x5 / 指出-01
        :ARG0 s3i2
        :ARG1 (s3x6 / 饶恕-01
            :ARG1 (s3x7 / 行为
                :ARG1-of (s3i3 / identity-91
                    :ARG2 (s3a2 / and
                        :op1 (s3x8 / 作为-02
                            :ARG0 (s3x9 / 粮食)
                            :ARG1 (s3x10 / 武器
                                :mod (s3x20 / 战争))
                            :aspect state)
                        :op2 (s3x21 / 袭击-01
                            :ARG1 (s3x22 / 援助者
                                :mod (s3x23 / 人道))
                            :aspect performance))))
            :aspect state
            :polarity -)
        :aspect performance)
    :op3 (s3a3 / and
        :op1 (s3x11 / 表示-01
            :ARG0 (s3x12 / 领袖
                :possessor-of (s3x13 / 国
                    :mod (s3x14 / 各)
                    :part (s3x26 / 世界)))
            :aspect performance)
        :op2 (s3x15 / 谴责-01
            :ARG0 s3x12
            :ARG1 (s3x24 / 事件
                :ARG1-of (s3i4 / identity-91
                    :ARG2 (s3x25 / 空袭-01
                        :aspect performance)))
            :aspect performance))
    :temporal (s3x16 / 后
        :op1 (s3x17 / 发生-01
            :ARG0 s3x24
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4c / contrast-01
    :op1 (s4a / and
        :op1 (s4x / 承认-01
            :ARG0 (s4c2 / country
                :name (s4n / name
                    :op1 "以色列"))
            :ARG1 (s4x2 / 责任)
            :temporal (s4x3 / 立刻)
            :aspect performance)
        :op2 (s4x4 / 道歉-01
            :ARG0 s4c2
            :aspect performance))
    :op2 (s4x5 / 坚持-01
        :ARG0 s4c2
        :ARG1 (s4i2 / identity-91
            :ARG1 (s4x10 / 空袭-01
                :mod (s4x11 / 这次)
                :aspect performance)
            :ARG2 (s4x6 / 意外
                :mod (s4x12 / 不幸)
                :ARG1-of (s4x13 / 导致-01
                    :ARG0 (s4x14 / 以为-01
                        :ARG0 s4c2
                        :ARG1 (s4x15 / 混入-01
                            :ARG0 (s4x17 / 成员
                                :mod (s4x18 / 武装-01
                                    :aspect performance)
                                :ARG1-of (s4h / have-org-role-92
                                    :ARG2 (s4x19 / 哈马斯)))
                            :ARG1 (s4x20 / 车队)
                            :aspect performance)
                        :manner (s4x16 / 误)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c2 / consecutive
    :op1 (s5x / 发动-01
        :ARG0 (s5a2 / armed-organization
            :name (s5n4 / name
                :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5n3 / name
                :op1 "阿克萨"
                :op2 "洪水"
                :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5a / and
        :op1 (s5x5 / 予以-01
            :ARG0 (s5c / country
                :name (s5n2 / name
                    :op1 "以色列"))
            :ARG1 (s5x6 / 反击-01
                :aspect performance)
            :aspect performance)
        :op2 (s5x4 / 宣战-01
            :ARG0 s5c
            :ARG1 s5a
            :aspect performance))
    :op3 (s5x2 / 爆发-01
        :ARG1 (s5w / war
            :name (s5n / name
                :op1 "以色列"
                :op2 "—"
                :op3 "哈马斯"
                :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 面临-01
    :ARG0 (s6l / local-region
        :name (s6n2 / name
            :op1 "加沙"
            :op2 "地带"))
    :ARG1 (s6x4 / 饥荒
        :mod (s6x5 / 大)
        :mod (s6x6 / 人为))
    :aspect state
    :cause (s6x2 / 缘故
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6x3 / 封锁-01
                :ARG0 (s6c2 / country
                    :name (s6n / name
                        :op1 "以色列"))
                :ARG1 s6l
                :aspect performance)))
    :temporal (s6x7 / 后
        :op1 (s6x8 / 此)))

# ::snt 7
# sentence level graph:
(s7x / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7x4 / 名)
        :ARG0-of (s7x5 / 工作-01
            :aspect habitual
            :place (s7i2 / international-organization
                :name (s7n2 / name
                    :op1 "联合国"
                    :op2 "近东"
                    :op3 "巴勒斯坦"
                    :op4 "难民"
                    :op5 "救济"
                    :op6 "和"
                    :op7 "工程"
                    :op8 "处")
                :ARG1-of (s7x6 / 简称-01
                    :ARG2 (s7u / unrwa)
                    :aspect state)
                :ARG0-of (s7x7 / 提供-01
                    :ARG1 (s7x9 / 援助-01
                        :mod (s7x11 / 人道主义))
                    :ARG2 (s7x8 / 平民
                        :place (s7l / local-region
                            :name (s7n / name
                                :op1 "加沙")))
                    :aspect activity))))
    :mod (s7a / 已)
    :aspect performance
    :temporal (s7x2 / 至
        :op1 (s7d / date-entity
            :year 2024
            :month 4
            :day 2))
    :temporal (s7x3 / 行动-01
        :aspect activity))

# ::snt 8
# sentence level graph:
(s8a2 / and
    :op1 (s8x / 通过-01
        :ARG0 (s8x22 / 法官
            :ARG3-of (s8h / have-org-role-92
                :ARG2 (s8i2 / international-organization
                    :name (s8n5 / name
                        :op1 "联合国"
                        :op2 "国际法院")))
            :ARG0-of (s8x23 / 参与-01
                :ARG1 (s8x24 / 审理-01
                    :ARG1 (s8x25 / 诉-00
                        :ARG0 (s8c / country
                            :name (s8n3 / name
                                :op1 "南非"))
                        :ARG1 (s8c2 / country
                            :name (s8n4 / name
                                :op1 "以色列"))
                        :ARG2 (s8x7 / 犯下-01
                            :ARG0 s8c2
                            :ARG1 (s8x26 / 罪
                                :mod (s8x27 / 灭绝-01
                                    :ARG1 (s8x28 / 种族)
                                    :aspect performance))
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s8x21 / 裁决-01
            :aspect performance)
        :mod (s8x31 / 一致)
        :aspect performance)
    :op2 (s8x30 / 要求-02
        :ARG0 s8x22
        :ARG1 s8c2
        :ARG2 (s8a / and
            :op1 (s8x11 / 保证-01
                :ARG1 (s8x12 / 进入-01
                    :ARG0 (s8x16 / 物资
                        :mod (s8x17 / 救援-01
                            :aspect performance))
                    :ARG1 (s8l / local-region
                        :name (s8n2 / name
                            :op1 "加沙"))
                    :ARG1-of (s8x14 / 阻碍-01
                        :mod (s8x15 / 任何)
                        :polarity -
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :op2 (s8x5 / 保证-01
                :ARG1 (s8x6 / 供应-01
                    :ARG1 (s8x8 / 水电
                        :ARG1-of (s8x9 / 需-01
                            :ARG0 (s8x10 / 生活
                                :mod (s8x13 / 基本))
                            :aspect state))
                    :ARG2 s8l
                    :aspect activity)
                :aspect state)
            :op3 (s8x2 / 展开-01
                :ARG1 (s8x3 / 救援-01
                    :mod (s8x4 / 人道主义))
                :aspect activity))
        :aspect performance)
    :temporal (s8t / temporal-quantity
        :quant 3
        :unit (s8x19 / 天)
        :mod (s8x18 / 前
            :op1 (s8x20 / 事发-01)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9x / 写道-01
    :ARG1 (s9a / and-but
        :op1 (s9x7 / 面临-01
            :ARG0 (s9l / local-region
                :name (s9n / name
                    :op1 "加沙"))
            :ARG1 (s9x5 / 危机
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9x6 / 大饥荒)))
            :aspect activity)
        :op2 (s9x4 / 发生-01
            :ARG0 (s9x8 / 大饥荒)
            :ARG1 s9l
            :aspect activity)
        :quote s9x)
    :ARG2 (s9x2 / 裁决-01
        :mod (s9x3 / 临时)
        :aspect performance)
    :aspect state)

# ::snt 10
# sentence level graph:
(s10x11 / 报告-01
    :ARG0 (s10x12 / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10i2 / international-organization
                :name (s10n / name
                    :op1 "联合国"))))
    :ARG1 (s10x / 死亡-01
        :ARG0 (s10o / or
            :op1 (s10x3 / 营养不良-01)
            :op2 (s10x2 / 脱水-01))
        :ARG1 (s10x6 / 人
            :quant 31
            :ARG2-of (s10i3 / include-91
                :ARG1 (s10x4 / 人
                    :quant 27
                    :ARG1-of (s10i4 / identity-91
                        :ARG2 (s10x5 / 儿童)
                        :aspect state))))
        :place (s10l / local-region
            :name (s10n2 / name
                :op1 "加沙"))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a2 / and
    :op1 (s11i2 / identity-91
        :ARG1 (s11i3 / international-organization
            :name (s11n2 / name
                :op1 "世界"
                :op2 "中央"
                :op3 "厨房"))
        :ARG2 (s11x / 组织
            :ARG1-of (s11x16 / 创办-01
                :ARG0 (s11p / person
                    :name (s11n / name
                        :op1 "何塞"
                        :op2 "·"
                        :op3 "安德烈斯")
                    :ARG1-of (s11h / have-role-91
                        :ARG3 (s11a / and
                            :op1 (s11x17 / 厨师)
                            :op2 (s11x18 / 老板
                                :possessor (s11x21 / 餐馆))
                            :mod (s11x22 / 著名))))
                :aspect performance)
            :mod (s11x20 / 人道主义))
        :aspect state)
    :op2 (s11x2 / 致力于-01
        :ARG0 s11i3
        :ARG1 (s11x3 / 提供-01
            :ARG1 (s11x14 / 援助-01
                :ARG1 (s11x15 / 食品)
                :aspect performance)
            :ARG2 (s11a3 / and
                :op1 (s11x4 / 难民)
                :op2 (s11x6 / 灾民)
                :ARG1-of (s11x5 / 影响-01
                    :ARG0 (s11a4 / and
                        :op1 (s11x9 / 灾害
                            :mod (s11x10 / 自然))
                        :op2 (s11x7 / 冲突
                            :mod (s11x8 / 武装)))
                    :place (s11x11 / 各地
                        :part (s11x12 / 世界))
                    :aspect state))
            :aspect performance)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 开火-01
        :ARG0 (s12x2 / 狙击手
            :part (s12m / armed-organization
                :name (s12n / name
                    :op1 "国防军")
                :possessor-of (s12c2 / country
                    :name (s12n4 / name
                        :op1 "以色列"))))
        :ARG1 (s12x3 / 汽车
            :possessor-of (s12i2 / international-organization
                :name (s12n2 / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房")))
        :aspect performance
        :temporal (s12t / temporal-quantity
            :mod (s12x8 / 前
                :op1 (s12x9 / 事发-01
                    :aspect performance))
            :unit (s12x10 / 天)
            :quant (s12x11 / 两)))
    :op2 (s12a2 / and
        :op1 (s12x4 / 投诉-01
            :ARG0 s12i2
            :ARG2 (s12c / country
                :name (s12n3 / name
                    :op1 "以色列"))
            :aspect performance)
        :op2 (s12x5 / 要求-01
            :ARG0 s12i2
            :ARG1 s12c
            :ARG2 (s12x6 / 保障-01
                :ARG1 (s12x7 / 安全
                    :possessor-of (s12x12 / 人员
                        :ARG0-of (s12x13 / 工作-01
                            :mod (s12x14 / 人道)
                            :aspect state)))
                :aspect state)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13i2 / international-organization
        :name (s13n / name
            :op1 "世界"
            :op2 "中央"
            :op3 "厨房"))
    :ARG1 (s13x5 / 粮食
        :quant (s13x2 / 约
            :op1 100)
        :unit (s13x6 / 公吨)
        :ARG1-of (s13x3 / 用于-01
            :ARG2 (s13x4 / 救援-01
                :aspect performance
                :mod (s13x7 / 主义
                    :topic (s13x8 / 人道)))
            :aspect state))
    :source (s13x10 / 货船
        :place (s13x11 / 港口
            :part (s13x9 / 北部
                :part (s13c / country-region
                    :name (s13n2 / name
                        :op1 "加沙"
                        :op2 "地带")))))
    :aspect performance
    :temporal (s13t / temporal-quantity
        :mod (s13x16 / 前
            :op1 (s13x15 / 发生-01
                :ARG0 (s13x12 / 空袭-01
                    :aspect performance)
                :aspect performance))
        :quant (s13x17 / 一)
        :unit (s13x18 / 小时)))

# ::snt 14
# sentence level graph:
(s14c2 / consecutive
    :op1 (s14x / 前往-01
        :ARG0 (s14x15 / 货车
            :unit (s14x16 / 辆)
            :quant 1
            :possessor-of (s14x17 / 组织
                :mod (s14x18 / 该))
            :ARG0-of (s14x19 / 运送-01
                :ARG1 (s14x20 / 物资
                    :mod (s14x21 / 救援-01
                        :aspect process))
                :aspect activity))
        :ARG1 (s14x8 / 仓库
            :ARG0-of (s14x9 / 位于-01
                :ARG1 (s14c / city
                    :name (s14n / name
                        :op1 "代尔拜莱赫"))
                :aspect state)
            :ARG0-of (s14x10 / 用以-01
                :ARG1 (s14x11 / 存放-01
                    :ARG1 (s14x12 / 粮食
                        :mod (s14x13 / 救援-01
                            :aspect process))
                    :aspect activity)
                :aspect state))
        :aspect activity
        :manner (s14x2 / 护送-01
            :ARG0 (s14x3 / 车队
                :quant 1
                :unit (s14x4 / 个)
                :ARG0-of (s14x5 / 组成-01
                    :ARG1 (s14x6 / 汽车
                        :unit (s14x7 / 辆)
                        :quant 3)
                    :aspect state))
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / and
        :op1 (s15x3 / 卸下-01
            :ARG0 (s15x5 / 车队)
            :ARG1 (s15x4 / 粮食)
            :aspect performance)
        :op2 (s15x / 离开-01
            :ARG0 s15x5
            :ARG1 (s15x2 / 仓库)
            :aspect performance))
    :op2 (s15x6 / 命中-01
        :ARG0 (s15x7 / 导弹
            :mod (s15x8 / 无人机)
            :mod (s15x9 / 小型)
            :mod (s15x11 / 制导
                :mod (s15x10 / 精确))
            :possessor-of (s15x20 / 军队
                :possessor-of (s15c2 / country
                    :name (s15n2 / name
                        :op1 "以色列"))))
        :ARG1 (s15x12 / 汽车
            :ord (s15o / ordinal-entity
                :value 1
                :unit (s15x13 / 辆))
            :part s15x5)
        :aspect performance)
    :op3 (s15a2 / and
        :op1 (s15x15 / 移动-01
            :ARG0 (s15x16 / 人员
                :ARG0-of (s15x14 / 存活-01
                    :aspect state))
            :goal (s15x17 / 车
                :ord (s15o2 / ordinal-entity
                    :value 2
                    :unit (s15x18 / 辆))
                :part s15x5)
            :aspect performance
            :purpose (s15x19 / 逃跑-01
                :aspect activity))
        :op2 (s15x21 / 呼救-01
            :ARG0 s15x16
            :ARG1 (s15x23 / 上级)
            :instrument (s15x22 / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 命中-01
        :ARG0 (s16x16 / 导弹)
        :ARG1 (s16x14 / 车
            :ord (s16o / ordinal-entity
                :unit (s16x15 / 辆)
                :value 2))
        :aspect performance
        :temporal (s16x6 / 后
            :op1 (s16x7 / 行驶-01
                :aspect endeavor
                :duration (s16t / temporal-quantity
                    :quant (s16x8 / 数十)
                    :unit (s16x9 / 秒钟)))))
    :op2 (s16x2 / 离-02
        :ARG0 s16x14
        :ARG1 (s16x3 / 位置
            :place-of (s16x10 / 击毁-01
                :ARG1 (s16x17 / 汽车
                    :ord (s16o2 / ordinal-entity
                        :unit (s16x18 / 辆)
                        :value 1))
                :aspect performance))
        :ARG2 (s16d / distance-quantity
            :quant (s16x5 / 约
                :op1 900)
            :unit (s16x4 / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17c / contrast-91
    :op1 (s17m / 移动-01
        :ARG0 (s17x21 / 幸存者)
        :ARG2 (s17c2 / 汽车
            :ord (s17o / ordinal-entity
                :value 3
                :unit (s17x13 / 辆)))
        :purpose (s17x14 / 继续-01
            :ARG1 (s17x15 / 逃命-01
                :aspect endeavor)
            :aspect activity)
        :aspect performance)
    :op2 (s17c4 / consecutive
        :op1 (s17x16 / 遭到-01
            :ARG0 s17c2
            :ARG1 (s17x / 袭击-01
                :ARG0 (s17x12 / 无人机)
                :ord (s17o2 / ordinal-entity
                    :unit (s17x6 / 次)
                    :value 3)
                :aspect performance)
            :temporal (s17x7 / 后
                :op1 (s17x8 / 驶离-01
                    :ARG2 (s17x9 / 地点
                        :place-of (s17x10 / 袭击-01
                            :ARG1 (s17x11 / 车
                                :ord (s17o3 / ordinal-entity
                                    :value 2
                                    :unit (s17x17 / 辆)))
                            :aspect performance))
                    :extent (s17d / distance-quantity
                        :unit (s17x18 / 公里)
                        :quant (s17x19 / 约
                            :op1 1.6))
                    :aspect performance))
            :aspect performance)
        :op2 (s17x2 / 身亡-01
            :ARG0 (s17x3 / 工作者
                :quant 7
                :unit (s17x4 / 名)
                :part (s17x5 / 车队)
                :mod (s17x20 / 人道))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 长达-01
        :ARG0 (s18x2 / 距离
            :mod (s18x4 / 整个)
            :extent-of (s18x3 / 逃离-01
                :ARG1 (s18x15 / 追杀-01
                    :aspect activity)
                :aspect performance))
        :ARG1 (s18d / distance-quantity
            :quant 2.43
            :unit (s18x5 / 公里))
        :aspect state)
    :op2 (s18x6 / 命中-01
        :ARG1 (s18x7 / 车
            :mod (s18x8 / 每一辆
                :mod (s18x16 / 几乎)))
        :manner (s18x10 / 精确)
        :aspect performance
        :temporal (s18x13 / 中
            :op1 (s18x17 / 过程)))
    :op3 (s18x11 / 命中-01
        :ARG1 (s18x12 / 车
            :ord (s18o / ordinal-entity
                :value 2
                :unit (s18x9 / 辆)))
        :manner (s18x14 / 直接)
        :aspect performance
        :mode expressive))

# ::snt 19
# sentence level graph:
(s19c / contrast-91
    :op1 (s19x5 / 得到-01
        :ARG0 (s19x2 / 军队
            :possessor-of (s19c3 / country
                :name (s19n3 / name
                    :op1 "以色列")))
        :ARG1 (s19x6 / 情报
            :ARG1-of (s19i2 / identity-91
                :ARG2 (s19x7 / 发现-01
                    :ARG1 (s19a / and
                        :op1 (s19x9 / 混-03
                            :ARG0 (s19x12 / 人员
                                :unit (s19x13 / 名)
                                :quant 1
                                :ARG0-of (s19x14 / 持有-01
                                    :ARG1 (s19x15 / 枪械)
                                    :aspect state)
                                :mod (s19x16 / 武装-01
                                    :aspect performance))
                            :place (s19x10 / 货车
                                :mod (s19x11 / 该))
                            :aspect state)
                        :op2 (s19x17 / 停留-01
                            :ARG0 (s19a2 / and
                                :op1 s19x12
                                :op2 s19x10)
                            :ARG1 (s19x18 / 仓库)
                            :aspect state))
                    :temporal (s19x8 / 当时)
                    :aspect performance)
                :aspect state))
        :ARG1-of (s19i3 / identity-91
            :ARG2 (s19x / 说法
                :ARG1-of (s19h / have-source-91
                    :ARG2 s19x2)))
        :aspect performance)
    :op2 (s19b / but-91
        :op1 (s19x3 / 离开-01
            :ARG0 (s19x19 / 车队
                :possessor-of (s19i4 / international-organization
                    :name (s19n / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")))
            :ARG1 s19x18
            :manner (s19x25 / 按照-01
                :ARG1 (s19x20 / 路线
                    :ARG0-of (s19x21 / 获得-01
                        :ARG1 (s19x24 / 批准-01
                            :aspect performance)
                        :ARG2 s19x2
                        :temporal (s19x22 / 事先)
                        :aspect performance))
                :aspect performance)
            :aspect performance)
        :op2 (s19x4 / 下达-01
            :ARG0 (s19x26 / 部门
                :ARG0-of (s19x29 / 负责-01
                    :ARG1 (s19x30 / 确保-01
                        :ARG1 (s19x23 / 安全-01
                            :ARG0 (s19x31 / 路线
                                :path-of (s19x32 / 行驶-01
                                    :ARG1 s19x19
                                    :aspect activity))
                            :aspect state)
                        :aspect performance)
                    :aspect state))
            :ARG1 (s19x27 / 命令
                :mod (s19x28 / 攻击-01
                    :aspect performance))
            :ARG2 (s19x38 / 操作员
                :mod (s19x39 / 无人机))
            :aspect performance
            :purpose (s19x34 / 确保-01
                :ARG1 (s19x35 / 安全-01
                    :ARG0 (s19x36 / 路线
                        :mod (s19x37 / 交通))
                    :aspect state)
                :aspect performance))))

# ::snt 20
# sentence level graph:
(s20x / 指出-01
    :ARG0 (s20i2 / international-organization
        :name (s20n / name
            :op1 "世界"
            :op2 "中央"
            :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20x2 / 印有-01
            :ARG0 (s20x12 / 标志
                :possessor-of (s20x13 / 团体
                    :mod (s20x22 / 该)))
            :ARG1 (s20a / and
                :op1 (s20x11 / 车顶)
                :op2 (s20x10 / 侧面)
                :possessor-of (s20x20 / 汽车
                    :part-of (s20x21 / 车队)))
            :manner (s20x23 / 清楚)
            :aspect state)
        :ARG2 (s20x3 / 发动-01
            :ARG0 (s20x19 / 军队
                :possessor-of (s20c / country
                    :name (s20n2 / name
                        :op1 "以色列")))
            :ARG1 (s20x17 / 袭击-01
                :ARG1 (s20x18 / 车队)
                :aspect performance)
            :aspect performance
            :place (s20x14 / 去冲突地带
                :ARG1-of (s20x4 / 控制-01
                    :ARG0 s20x19
                    :aspect state)
                :ARG1-of (s20i3 / identity-91
                    :ARG2 (s20d / deconflicted-zone)))))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x2 / 分析-01
        :ARG0 (s21o2 / organization
            :name (s21n2 / name
                :op1 "啤令猫")
            :ARG1-of (s21i2 / identity-91
                :ARG2 (s21x7 / 组织
                    :mod (s21a2 / and
                        :op1 (s21x8 / 调查-01
                            :aspect process)
                        :op2 (s21x9 / 报导-01
                            :aspect process)))))
        :ARG1 (s21x3 / 影像)
        :aspect performance)
    :op2 (s21x4 / 报导-01
        :ARG0 s21o2
        :ARG1 (s21e / exist-91
            :ARG1 (s21x / 空袭-01
                :mod (s21x5 / 这次)
                :ARG2-of (s21i3 / include-91
                    :ARG1 (s21a3 / and
                        :op1 (s21x12 / 空袭-01
                            :ord (s21o / ordinal-entity
                                :value 1)
                            :place (s21g / geographical-coordinate-entity
                                :lat 31.4118
                                :long 34.3231)
                            :aspect performance)
                        :op2 (s21i5 / implicit-predicate
                            :ord (s21o3 / ordinal-entity
                                :value 2)
                            :place (s21g2 / geographical-coordinate-entity
                                :lat 31.4168
                                :long 34.3290)
                            :aspect performance)
                        :op3 (s21i6 / implicit-predicate
                            :ord (s21o4 / ordinal-entity
                                :value 3)
                            :place (s21g3 / geographical-coordinate-entity
                                :lat 31.4005
                                :long 34.3115)
                            :aspect performance)))
                :aspect performance)
            :ARG2 (s21x6 / 特征
                :possessor-of (s21c2 / country
                    :name (s21n / name
                        :op1 "以色列"))
                :ARG1-of (s21i4 / identity-91
                    :ARG2 (s21x10 / 空袭-01
                        :manner (s21x11 / 精准)
                        :aspect process))))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG0 (s22x6 / 位置
            :place-of (s22x7 / 空袭-01
                :aspect performance
                :ord (s22o / ordinal-entity
                    :value 2)))
        :ARG1 (s22i2 / implicit-argument
            :ord (s22o2 / ordinal-entity
                :value 1))
        :ARG2 (s22d / distance-quantity
            :quant 800
            :unit "米")
        :aspect state)
    :op2 (s22x5 / 隔-00
        :ARG0 (s22i3 / implicit-argument
            :place-of (s22x4 / 空袭-01
                :aspect performance
                :ord (s22o3 / ordinal-entity
                    :value 3)))
        :ARG1 s22x6
        :ARG2 (s22d2 / distance-quantity
            :quant 1.6
            :unit (s22x2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a3 / and
    :op1 (s23x4 / 获-01
        :ARG0 (s23x10 / 道路
            :place-of (s23x12 / 地点
                :place-of (s23x13 / 遇袭-00
                    :ARG1-of (s23h / have-frequency-91
                        :ARG2 2
                        :ord (s23o2 / ordinal-entity
                            :value 1))
                    :aspect performance)))
        :ARG1 (s23x5 / 指定-01
            :ARG0 (s23c / country
                :name (s23n / name
                    :op1 "以色列"))
            :ARG1 (s23x11 / 道路)
            :ARG2 (s23x6 / 道路
                :ARG1-of (s23i5 / identity-91
                    :ARG2 (s23a2 / accessible-road-for-humanitarian-aid))
                :ARG0-of (s23x7 / 可用-01
                    :purpose (s23x8 / 援助-01
                        :aspect performance
                        :mod (s23x9 / 人道主义))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s23h2 / have-place-91
        :ARG1 (s23x3 / 地点
            :place-of (s23x14 / 遇袭-00
                :aspect performance
                :ord (s23o3 / ordinal-entity
                    :value 3)))
        :ARG2 (s23x / 旁边
            :possessor-of (s23x2 / 道路))
        :aspect state)
    :ARG1-of (s23h3 / have-source-91
        :ARG2 (s23i3 / international-organization
            :name (s23n2 / name
                :op1 "联合国"
                :op2 "人道"
                :op3 "事务"
                :op4 "协调"
                :op5 "厅")
            :ARG1-of (s23i4 / identity-91
                :ARG2 (s23o / ocha)))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :op1 (s24x / 移送-01
        :ARG0 (s24o / organization
            :name (s24n3 / name
                :op1 "巴勒斯坦"
                :op2 "红"
                :op3 "新月"
                :op4 "会"))
        :ARG1 (s24x6 / 工作者
            :ARG0-of (s24x9 / 穿着-00
                :ARG1 (s24x10 / 装备
                    :purpose (s24x11 / 保护-01)
                    :aspect process)
                :aspect perfective)
            :quant 7
            :part (s24i2 / international-organization
                :name (s24n4 / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房"))
            :unit (s24x12 / 名)
            :mod (s24x7 / 人道))
        :ARG2 (s24f / facility
            :name (s24n2 / name
                :op1 "舒哈达"
                :op2 "阿克萨"
                :op3 "医院")
            :part (s24c / city
                :name (s24n / name
                    :op1 "代尔拜莱赫")))
        :aspect performance
        :purpose (s24x5 / 抢救-01
            :aspect performance))
    :op2 (s24x2 / 不治身亡-01
        :ARG0 s24x6
        :mod (s24x3 / 全员)
        :aspect performance
        :mod (s24x4 / 最终)))

# ::snt 25
# sentence level graph:
(s25x / 运-02
    :ARG1 (s25x2 / 遗体)
    :ARG2 (s25x3 / 医院
        :part (s25x4 / 南部
            :part (s25l / local-region
                :name (s25n / name
                    :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c4 / contrast-91
    :op1 (s26x / 运回-01
        :ARG1 (s26x2 / 遗体
            :possessor-of (s26x4 / 人员
                :ARG0-of (s26x5 / 工作-01
                    :aspect performance)
                :mod (s26x6 / 外籍)
                :quant 6
                :unit (s26x7 / 名)))
        :ARG2 (s26x8 / 原居国)
        :path (s26c / country
            :name (s26n / name
                :op1 "埃及"))
        :time (s26d / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :op2 (s26x3 / 葬-00
        :ARG0 (s26x9 / 雇员
            :mod (s26c3 / country
                :name (s26n3 / name
                    :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26n4 / name
                :op1 "加沙"
                :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27i2 / include-91
    :ARG1 (s27a2 / and
        :op1 (s27p / person
            :mod (s27c / country
                :name (s27n / name
                    :op1 "巴勒斯坦"))
            :quant 1
            :ARG0-of (s27x2 / 居-02
                :ARG1 (s27c8 / city
                    :name (s27n9 / name
                        :op1 "拉法")
                    :part (s27x3 / 南部
                        :part (s27l / local-region
                            :name (s27n10 / name
                                :op1 "加沙"))))
                :mod (s27x4 / 原)
                :aspect state))
        :op2 (s27p2 / person
            :quant 1
            :ARG0-of (s27x5 / 来自-01
                :ARG1 (s27c3 / country
                    :name (s27n3 / name
                        :op1 "波兰"))
                :aspect state))
        :op3 (s27p3 / person
            :quant 1
            :ARG0-of (s27x6 / 来自-01
                :ARG1 (s27c4 / country
                    :name (s27n4 / name
                        :op1 "澳大利亚"))
                :aspect state))
        :op4 (s27p4 / person
            :quant 1
            :ARG1-of (s27h / have-91
                :ARG2 (s27x7 / 国籍
                    :mod (s27x8 / 双重)
                    :ARG2-of (s27i3 / include-91
                        :ARG1 (s27a3 / and
                            :op1 (s27n8 / nationality
                                :name (s27n6 / name
                                    :op1 "美国"))
                            :op2 (s27n12 / nationality
                                :name (s27n5 / name
                                    :op1 "加拿大")))))
                :aspect state))
        :op5 (s27p5 / person
            :quant 3
            :ARG0-of (s27x9 / 来自-01
                :ARG1 (s27c7 / country
                    :name (s27n7 / name
                        :op1 "英国"))
                :aspect state)
            :mod (s27x10 / 另外)
            :ARG2-of (s27i4 / include-91
                :ARG1 (s27x11 / 工作者
                    :mod (s27x12 / 人道)
                    :quant 2
                    :ARG0-of (s27x13 / 服役-01
                        :place (s27m / armed-organization
                            :name (s27n11 / name
                                :op1 "英国"
                                :op2 "皇家"
                                :op3 "海军"
                                :op4 "陆战队"))
                        :aspect performance)))))
    :ARG2 (s27x / 遇难者))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 要求-01
        :ARG0 (s28f / 家属
            :possessor-of (s28w / 工作者
                :mod (s28h / 人道)
                :mod (s28n6 / nationality
                    :name (s28n / name
                        :op1 "澳大利亚"))))
        :ARG1 (s28i / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28x3 / 涉及-01
                    :ARG0 (s28x4 / 事件)
                    :ARG1 (s28x6 / 罪行
                        :mod (s28x7 / 战争))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s28a5 / and
        :op1 (s28x5 / 拒绝-01
            :ARG0 (s28x10 / 家属
                :possessor-of (s28x11 / 工作者
                    :mod (s28x12 / 人道)
                    :mod (s28a3 / and
                        :op1 (s28n3 / nationality
                            :name (s28n7 / name
                                :op1 "美国"))
                        :op2 (s28n8 / nationality
                            :name (s28n9 / name
                                :op1 "加拿大")))))
            :ARG1 (s28x8 / 接受-01
                :ARG0 (s28x9 / 道歉-01
                    :ARG0 (s28c / country
                        :name (s28n2 / name
                            :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28a2 / and
            :op1 (s28x19 / 要求-02
                :ARG0 s28x10
                :ARG2 (s28x16 / 展开-01
                    :ARG1 (s28x17 / 调查-01
                        :mod (s28x18 / 独立))
                    :aspect activity)
                :aspect performance)
            :op2 (s28x2 / 要求-02
                :ARG0 s28x10
                :ARG1 (s28c2 / country
                    :name (s28n5 / name
                        :op1 "美国"))
                :ARG2 (s28x13 / 停止-01
                    :ARG0 s28c2
                    :ARG1 (s28x14 / 提供-01
                        :ARG1 (s28x15 / 武器)
                        :ARG2 (s28c3 / country
                            :name (s28n4 / name
                                :op1 "以色列"))
                        :aspect habitual)
                    :aspect performance)
                :aspect performance))))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29x / 计划-01
            :ARG0 (s29i2 / international-organization
                :name (s29n / name
                    :op1 "世界"
                    :op2 "中央"
                    :op3 "厨房"))
            :ARG1 (s29c3 / consecutive
                :op1 (s29x2 / 协调-01
                    :aspect endeavor)
                :op2 (s29x3 / 供应-01
                    :ARG1 (s29x5 / 粮食
                        :quant 340
                        :unit "公吨")
                    :ARG2 (s29x4 / 平民
                        :ARG2-of (s29e / exist-91
                            :ARG1 (s29l / local-region
                                :name (s29n2 / name
                                    :op1 "加沙"))))
                    :aspect endeavor))
            :mod (s29x15 / 原本)
            :aspect performance)
        :ARG2 (s29x8 / 折返-01
            :ARG0 (s29x10 / 船队
                :mod (s29x12 / 货船)
                :ARG0-of (s29x17 / 运送-01
                    :ARG1 (s29x11 / 粮食
                        :mod (s29x6 / 救援-01
                            :aspect process))
                    :goal (s29l2 / local-region
                        :name (s29n3 / name
                            :op1 "加沙"))
                    :aspect endeavor))
            :ARG1 (s29c2 / country
                :name (s29n4 / name
                    :op1 "塞浦路斯"))
            :temporal (s29d / date-entity
                :month 4
                :day 3)
            :temporal (s29x9 / 后
                :op1 (s29x13 / 宣布-01
                    :ARG0 s29i2
                    :ARG1 (s29x14 / 暂停-01
                        :ARG1 (s29x21 / 行动-01
                            :mod (s29x22 / 人道主义)
                            :place s29l2)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op2 (s29c / contrast-91
        :ARG1 (s29i3 / identity-91
            :ARG1 (s29x23 / 粮食
                :quant (s29x24 / 约
                    :op1 240)
                :ARG1-of (s29x25 / 运载-01
                    :ARG0 s29x10
                    :aspect performance))
            :ARG2 (s29x26 / 粮
                :ARG1-of (s29x27 / 援助-01
                    :aspect process)
                :ARG2-of (s29i5 / include-91
                    :ARG1 (s29i6 / implicit-argument
                        :ord (s29o / ordinal-entity
                            :value 2
                            :unit (s29x28 / 批)))))
            :aspect state)
        :ARG2 (s29i4 / identity-91
            :ARG1 (s29i7 / implicit-argument
                :ord (s29o2 / ordinal-entity
                    :value 1
                    :unit (s29x29 / 批次))
                :quant 100
                :unit (s29x30 / 公吨)
                :ARG1-of (s29i8 / include-91
                    :ARG2 s29x26))
            :ARG2 (s29i9 / implicit-argument
                :quant 1
                :unit (s29x31 / 批)
                :ARG1-of (s29x32 / 卸下-01
                    :place (s29x33 / 港口
                        :part (s29x34 / 北部
                            :part s29l2))
                    :temporal (s29x35 / 前
                        :op1 (s29x36 / 事件
                            :ARG1-of (s29i10 / identity-91
                                :ARG2 (s29x37 / 空袭-01
                                    :mod (s29x38 / 本次)
                                    :aspect performance))))
                    :aspect performance)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
        (s1t :contained s1x15)
        (s1x15 :overlap s1x)
        (s1x :overlap s1x9)
        (s1x9 :overlap s1x10)
        (s2x2 :after s2x4)
        (document-creation-time :before s2x2)
        (s3x17 :after s3x)
        (s3x17 :after s3x11)
        (document-creation-time :before s3x17)
        (s3x2 :overlap s3x3)
        (s3x :after s3x2)
        (s3x17 :overlap s3x21)
        (s3x17 :overlap s3x8)
        (s3x :overlap s3x5)
        (s3x5 :overlap s3x6)
        (s3x11 :overlap s3x15)
        (document-creation-time :before s4x)
        (s4x15 :overlap s4x18)
        (s4x :overlap s4x4)
        (s4x4 :overlap s4x5)
        (s4x5 :before s4x14)
        (s4x14 :after s4x15)
        (s4x14 :after s4x13)
        (s4x13 :overlap s4x10)
        (s5x :after s5x5)
        (s5x5 :overlap s5x6)
        (s5x6 :overlap s5x4)
        (s5x4 :overlap s5x2)
        (document-creation-time :before s5d)
        (s5d :contained s5x)
        (document-creation-time :before s6x8)
        (s6x8 :overlap s6x3)
        (s6x8 :after s6x)
        (document-creation-time :before s7d)
        (s7d :before s7x7)
        (s7x7 :overlap s7x9)
        (s7x9 :overlap s7x5)
        (s7x5 :overlap s7x3)
        (s7x5 :after s7x)
        (s8x23 :overlap s8x24)
        (s8x30 :after s8x11)
        (s8x11 :overlap s8x17)
        (s8x11 :after s8x12)
        (s8x11 :overlap s8x5)
        (s8x5 :overlap s8x9)
        (s8x5 :after s8x6)
        (s8x5 :overlap s8x2)
        (s8x2 :overlap s8x3)
        (s8t :before s8x23)
        (s8x24 :before s8x25)
        (s8x25 :before s8x7)
        (s8x7 :overlap s8x27)
        (s8x :overlap s8x21)
        (s8x21 :overlap s8x30)
        (document-creation-time :before s8x20)
        (s8t :contained s8x)
        (document-creation-time :before s9x)
        (s9x :overlap s9x4)
        (s9x :overlap s9x7)
        (document-creation-time :before s10x11)
        (s10x11 :before s10x3)
        (s10x3 :overlap s10x2)
        (s10x2 :after s10x)
        (document-creation-time :before s11x16)
        (s11x16 :after s11x2)
        (s11x2 :overlap s11x3)
        (s11x16 :overlap s11x5)
        (s11x3 :overlap s11x14)
        (s12x :after s12x4)
        (s12x4 :overlap s12x5)
        (s12x5 :after s12x6)
        (document-creation-time :before s12x9)
        (s12x9 :before s12t)
        (s12t :contained s12x)
        (s12x6 :overlap s12x13)
        (s13t :contained s13x)
        (document-creation-time :before s13t)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x4)
        (s13x :after s14x2)
        (s14x2 :overlap s14x)
        (s14x :overlap s14x19)
        (document-creation-time :before s14x19)
        (s14x19 :overlap s14x21)
        (s14x19 :overlap s14x10)
        (s14x10 :overlap s14x11)
        (s14x21 :overlap s14x13)
        (s15x3 :after s15x)
        (s15x :after s15x6)
        (s15x15 :after s15x19)
        (s14x :after s15x3)
        (s15x6 :after s15x14)
        (s15x14 :overlap s15x15)
        (s15x19 :overlap s15x21)
        (s15x19 :overlap s16x7)
        (s16x7 :contained s16x)
        (s16x7 :before s16x10)
        (s17m :after s17x8)
        (s16x :overlap s17x10)
        (s17x8 :after s17x16)
        (s17x16 :after s17x)
        (s17x :after s17x2)
        (s17x15 :after s17x2)
        (s16x :after s17m)
        (s16x :overlap s17x15)
        (s17m :overlap s17x15)
        (document-creation-time :before s18x3)
        (s18x3 :overlap s18x15)
        (s18x15 :overlap s18x6)
        (s18x6 :overlap s18x11)
        (document-creation-time :before s19x5)
        (s19x3 :overlap s19x29)
        (s19x29 :overlap s19x30)
        (s19x30 :overlap s19x32)
        (s19x32 :overlap s19x23)
        (s19x30 :overlap s19x34)
        (s19x34 :overlap s19x35)
        (s19x3 :overlap s19x4)
        (s19x3 :after s19x28)
        (s19x5 :before s19x7)
        (s19x7 :before s19x14)
        (s19x14 :overlap s19x9)
        (s19x14 :overlap s19x16)
        (s19x9 :overlap s19x17)
        (s19x17 :after s19x25)
        (s19x25 :before s19x21)
        (s19x21 :before s19x24)
        (document-creation-time :before s20x)
        (s20x :overlap s20x2)
        (s20x2 :overlap s20x4)
        (s20x4 :overlap s20x3)
        (s20x3 :overlap s20x17)
        (s21x2 :after s21x4)
        (s21x2 :before s21x)
        (s21x :overlap s21e)
        (document-creation-time :overlap s21x8)
        (s21x8 :overlap s21x9)
        (s21x9 :overlap s21x2)
        (s21x :overlap s21x12)
        (s21x :overlap s21i5)
        (s21x :overlap s21i6)
        (s21x :overlap s21x10)
        (document-creation-time :before s22x7)
        (s22x7 :after s22x4)
        (s23x13 :before s23x10)
        (s23x10 :overlap s23x5)
        (s23x13 :after s23x3)
        (document-creation-time :before s23x13)
        (s23x5 :overlap s23x8)
        (s23x5 :after s23x7)
        (document-creation-time :before s24x9)
        (s24x9 :overlap s24x)
        (s24x :after s24x5)
        (s24x5 :after s24x2)
        (document-creation-time :before s25x)
        (document-creation-time :before s26d)
        (s26d :contained s26x)
        (s26x :after s26x3)
        (s26d :before s26x5)
        (document-creation-time :before s27x2)
        (document-creation-time :before s27x13)
        (present-reference :overlap s27x5)
        (present-reference :overlap s27x6)
        (present-reference :overlap s27h)
        (present-reference :overlap s27x9)
        (document-creation-time :before s28x)
        (s28x :before s28x3)
        (document-creation-time :before s28x5)
        (s28x5 :overlap s28x8)
        (s28x8 :before s28x9)
        (s28x :after s28i)
        (s28x19 :after s28x16)
        (s28x16 :overlap s28x17)
        (s28x19 :overlap s28x2)
        (s28x5 :overlap s28x19)
        (s28x2 :after s28x13)
        (s28x13 :overlap s28x14)
        (document-creation-time :before s29x)
        (s29x :after s29x2)
        (s29x2 :after s29x3)
        (s29x :after s29x13)
        (s29x13 :after s29x14)
        (s29x13 :before s29x17)
        (s29x3 :overlap s29x6)
        (s29x13 :after s29d)
        (s29d :contained s29x8)
        (s29x17 :overlap s29x25)
        (s29x6 :overlap s29x27)
        (s29x13 :before s29x37)
        (s29x37 :before s29x32))
    :modal ((root :modal author)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1i2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x2)
        (root :modal author)
        (author :full-negative s3i2)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x21)
        (author :full-negative s3x6)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x25)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x17)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x10)
        (author :full-affirmative s4x18)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x13)
        (author :full-affirmative s4i2)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x10)
        (root :modal author)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x2)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x27)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x25)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x23)
        (author :full-affirmative s8x21)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x17)
        (author :full-negative s8x14)
        (author :full-affirmative s8x12)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x30)
        (author :full-affirmative s8x18)
        (root :modal author)
        (root :modal author)
        (author :full-negative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10i4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x16)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12x13)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x5)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x12)
        (author :full-affirmative s13x15)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x21)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x9)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x11)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s15x3)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x6)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x15)
        (author :full-affirmative s15x19)
        (author :full-affirmative s15x21)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s17x15)
        (author :full-affirmative s17x14)
        (author :full-affirmative s17m)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x10)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s18x15)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s19x14)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x9)
        (author :full-affirmative s19x17)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19i2)
        (author :full-affirmative s19x5)
        (author :full-affirmative s19x24)
        (author :full-affirmative s19x21)
        (author :full-affirmative s19x25)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x32)
        (author :full-affirmative s19x23)
        (author :full-affirmative s19x30)
        (author :full-affirmative s19x29)
        (author :full-affirmative s19x28)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x35)
        (author :full-affirmative s19x34)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x17)
        (author :full-affirmative s20x3)
        (author :full-affirmative s20x4)
        (author :full-affirmative s20x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s21x8)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x2)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21i5)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s22x7)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x5)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s23x13)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x4)
        (author :full-affirmative s23x14)
        (author :full-affirmative s23h2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x9)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s25x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x3)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27h)
        (author :full-affirmative s27x9)
        (author :full-affirmative s27x13)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28i)
        (author :full-affirmative s28x)
        (author :full-affirmative s28x9)
        (author :full-affirmative s28x8)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x19)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s29x2)
        (author :full-affirmative s29x3)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x6)
        (author :full-affirmative s29x17)
        (author :full-affirmative s29x14)
        (author :full-affirmative s29x13)
        (author :full-affirmative s29x8)
        (author :full-affirmative s29x25)
        (author :full-affirmative s29x27)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29x37)
        (author :full-affirmative s29x32)
        (root :modal author))
    :coref ((s1x :same-event s2x2)
        (s5x2 :same-event s6x8)
        (s4x10 :same-event s8x20)
        (s8x20 :same-event s12x9)
        (s13i2 :same-entity s14x17)
        (s21x :subset-of s22x7)
        (s21x :subset-of s22x4)
        (s21x :same-event s29x37)))

### Differences between run 1 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 空袭-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; country :possessor armed-organization; country; country :name name; 车队; international-organization :possessor 车队; international-organization ... (19 more)
  you have, the gold does not: and; and :op1 identity-91; 遇袭-00 :ARG1 案; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; 空袭-01 :ARG0 military; military; military :name name; name :op2 "国防军"; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4 ... (11 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队
  you have, the gold does not: 工作者 :unit 名; 名; 工作者 :possessor 车队; 身亡-01 :mod 全员; 全员; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; 暂停-01 :aspect performance; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 作为-02; 作为-02; 作为-02 :ARG0 粮食 ... (19 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 暂停-01 :ARG1 行动; 行动; 行动 :mod 援助-01; 援助-01 :mod 人道; 行动 :possessor international-organization; 行动 :place local-region; 暂停-01 :aspect process; 宣布-01 :temporal 后; 行为 :mod and; and :op1 作为-01; 作为-01; 作为-01 :ARG1 粮食; 作为-01 :ARG2 武器 ... (19 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; identity-91 :ARG1 空袭-01; 空袭-01; 空袭-01 :mod 这次; 空袭-01 :aspect performance; 导致-01 :ARG0 以为-01; 以为-01; 以为-01 :ARG0 country; 以为-01 :ARG1 混入-01; 混入-01 :ARG0 成员 ... (13 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :manner 立刻; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; identity-91 :ARG1 空袭; 空袭; 空袭 :mod 这次; 导致-01 :ARG0 以为-00; 以为-00; 以为-00 :mod 误; 以为-00 :ARG0 以方; 以为-00 :ARG1 混入-01 ... (12 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG1 event; event; event :name name; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; 宣战-01 :ARG1 and
  you have, the gold does not: 发动-01 :ARG1 war; and :op1 反击-01; 反击-01 :ARG0 country; 反击-01 :mod 随即; 随即; 宣战-01 :ARG1 armed-organization; war; war :name name
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 面临-01; 面临-01 :mod 正; 正; have-cause-91 :ARG2 封锁-01; 封锁-01 :aspect activity; have-cause-91 :aspect state
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :temporal 至; 至; 至 :op1 date-entity ... (3 more)
  you have, the gold does not: 人员 :mod 工作; 工作; have-org-role-92 :ARG2 人员; have-org-role-92; have-org-role-92 :ARG1 international-organization; identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UNRWA"; 平民 :mod local-region; name; 提供-01 :aspect habitual ... (3 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: have-org-role-92 :ARG3 法官; have-org-role-92 :ARG2 international-organization; 诉-00 :ARG2 犯下-01; 犯下-01; 犯下-01 :ARG0 country; 犯下-01 :ARG1 罪; 灭绝-01 :aspect performance; 犯下-01 :aspect performance; 审理-01 :aspect performance; 参与-01 :aspect performance; 通过-01 :ARG1 裁决-01; 裁决-01; 裁决-01 :aspect performance; 通过-01 :mod 一致 ... (29 more)
  you have, the gold does not: have-org-role-92 :ARG2 法官; have-org-role-92 :ARG1 international-organization; 诉-00 :ARG2 犯下-00; 犯下-00; 犯下-00 :ARG0 country; 犯下-00 :ARG1 罪; 犯下-00 :aspect performance; 审理-01 :aspect activity; 参与-01 :aspect activity; 通过-01 :ARG1 裁决; 裁决; 裁决 :mod 临时; 临时; 通过-01 :manner 一致 ... (36 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG1 and; and; and :op1 面临-01; 面临-01 :polarity -; 危机 :mod 大饥荒; 面临-01 :mod 正; 正; 面临-01 :aspect state; and :op2 发生-01; 发生-01 :mod 正在; 正在 ... (1 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 报告-01; 报告-01 :ARG0 观察员; have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; 死亡-01 :place local-region; 报告-01 :aspect performance
  you have, the gold does not: and; and :op1 have-cause-91; have-cause-91; have-cause-91 :ARG1 死亡-01; 人 :place local-region; 死亡-01 :mod 已经; 已经; have-cause-91 :ARG2 or; or :op1 良-01; 良-01; 良-01 :polarity -; 良-01 :ARG0 营养; 营养; 良-01 :aspect state ... (11 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and ... (6 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; identity-91 :aspect state; 提供-01 :ARG0 international-organization; 援助-01 :mod 食品; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or ... (7 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; 前 :op1 事发-01; 事发-01; 事发-01 :aspect performance; and :op2 and; and; and :op1 投诉-01; country; country :name name ... (13 more)
  you have, the gold does not: have-org-role-92 :ARG2 狙击手; have-org-role-92; have-org-role-92 :ARG1 military; military; military :name name; name :op2 "国防军"; 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; 前 :op1 事发-00; 事发-00; and :op2 投诉-01; 投诉-01 :manner 立刻; 立刻 ... (11 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义 :topic 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; 发生-01 :ARG0 空袭-01; 空袭-01 ... (1 more)
  you have, the gold does not: 用于-00 :ARG1 粮食; 用于-00; 用于-00 :ARG2 救援; 救援; 救援 :mod 主义; 主义 :mod 人道; 用于-00 :aspect state; 港口 :mod 北部; 港口 :place local-region; local-region; local-region :name name; 发生-01 :ARG0 空袭; 空袭
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity ... (6 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 运送-01 :aspect habitual; 护送-01 :ARG1 货车; 组成-01 :ARG1 车队; 组成-01 :ARG2 汽车; 护送-01 :aspect activity; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援; 存放-01 :aspect process; 前往-01 :temporal 尔后; 尔后 ... (1 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: 导弹 :mod 无人机; 导弹 :mod 制导; 制导; 制导 :mod 精确; 精确; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name; name :op1 "以色列"; 汽车 :part 车队; 存活-01 :aspect state ... (6 more)
  you have, the gold does not: 导弹 :mod 精确制导; 精确制导; 导弹 :possessor 无人机; 无人机 :possessor 以军; 以军; 命中-01 :mod 首先; 首先; 存活-01 :aspect performance; 移动-01 :ARG2 车; and :op2 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect performance; and :op3 呼救-01; 呼救-01 :ARG2 上级
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor; 击毁-01 :place 位置
  you have, the gold does not: 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :aspect activity; 击毁-01 :ARG1 位置; 离-02 :mod 仅有; 仅有
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车; 遭到-01 :ARG1 袭击-01; 遭到-01 :temporal 后 ... (5 more)
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 and; and; and :op1 移动-01; and :op2 逃命-01; 逃命-01 :ARG0 幸存者; 逃命-01 :mod 继续; 继续; 逃命-01 :aspect activity; but-91 :ARG2 袭击-01; 袭击-01 :ARG1 幸存者; 袭击-01 :temporal 后 ... (7 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程; and :op3 命中-01; 命中-01 :mode expressive
  you have, the gold does not: 距离 :mod 逃离-01; 逃离-01 :ARG1 追杀; 追杀; 逃离-01 :aspect activity; 车 :quant 1; 车 :unit 辆; 车 :mod 每; 每; 车 :mod 几乎; 命中-01 :mod 都; 都; 命中-01 :temporal 过程; and :op3 include-91; include-91 ... (5 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03 ... (46 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 称-01 :ARG1 情报; 称-01; 称-01 :ARG1 发现-01; 发现-01 :ARG1 人员; 人员 :mod 武装; 武装; 混-00 :ARG1 人员; 混-00 ... (38 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; 车队 :part 汽车; 印有-01 :manner 清楚; 印有-01 :aspect state; but-91 :ARG2 发动-01; 发动-01 :ARG0 军队; 军队 ... (14 more)
  you have, the gold does not: 指出-01 :ARG1 have-concessive-condition-91; have-concessive-condition-91; have-concessive-condition-91 :ARG1 发动-01; 发动-01 :ARG0 以军; 以军; 发动-01 :place 地带; 地带; 地带 :mod 去冲突; 去冲突; 控制-01 :ARG1 地带; 控制-01 :ARG0 以军; 发动-01 :mod 还是; 还是; have-concessive-condition-91 :ARG2 印有-00 ... (8 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; 分析-01 :ARG1 影像; 分析-01 :aspect performance; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91 ... (38 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 organization; 组织 :mod 报导; 报导; 报导 :mod 调查; 调查; 进行-01 :ARG1 分析; 分析; 分析 :mod 影像; 进行-01 :aspect performance; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭 ... (69 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; distance-quantity :unit "米"; 隔-00 :ARG0 implicit-argument; implicit-argument; 空袭-01 :place implicit-argument; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity
  you have, the gold does not: 位置 :possessor 空袭; 空袭; 空袭 :ord ordinal-entity; ordinal-entity :unit 次; 次; 发生-01 :ARG0 空袭; 发生-01; 发生-01 :aspect performance; 相隔-00 :ARG1 空袭; 空袭; 空袭 :ord ordinal-entity; ordinal-entity :unit 次; 次; distance-quantity :unit 米 ... (14 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; identity-91 :ARG1 道路; identity-91 :ARG2 accessible-road-for-humanitarian-aid ... (21 more)
  you have, the gold does not: and :op1 指定-01; 道路 :possessor 地点; 地点 :ord ordinal-entity; ordinal-entity :value 2; ordinal-entity :range-start 1; ordinal-entity :unit 次; 次; 遇袭-00 :ARG1 地点; 道路 :mod 可用; 可用; 可用 :ARG1 援助; 援助; 援助 :mod 人道主义; have-source-91 :ARG1 指定-01 ... (17 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01; 移送-01 :ARG0 organization; 移送-01 :ARG1 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 移送-01 :ARG2 facility; facility :part city ... (10 more)
  you have, the gold does not: but-91 :ARG1 移送-00; 移送-00; 移送-00 :ARG0 organization; 移送-00 :ARG1 工作者; 工作者 :possessor international-organization; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; 移送-00 :ARG2 facility; facility :place city; name :op1 "代尔" ... (14 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: 运-01; 运-01 :ARG1 遗体; 运-01 :ARG2 医院; 医院 :place 南部; local-region :part 南部; 运-01 :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 人员 :possessor 遗体; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 运回-01 :ARG2 原居国; 原居国; 运回-01 :path country; 运回-01 :time date-entity; 运回-01 :aspect performance; contrast-91 :op2 葬-00 ... (9 more)
  you have, the gold does not: and; and :op1 运-01; 运-01; 运-01 :ARG1 遗体; 遗体 :possessor 人员; 人员 :mod 工作; 工作; 运-01 :path country; 运-01 :ARG2 国; 国; 国 :mod 原居; 原居; 运-01 :temporal date-entity; 运-01 :aspect performance ... (7 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 居-02 :aspect state; and :op2 person ... (34 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; 遇难者 :part 人; 遇难者 :part 人; identity-91 :ARG2 巴勒斯坦人; 巴勒斯坦人; 居-00 :ARG1 巴勒斯坦人; 居-00; 居-00 :mod 原; 居-00 :place city; name :op2 "市" ... (45 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者 :mod nationality; nationality; nationality :name name; name :op1 "澳大利亚"; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 调查-01 :aspect performance; 要求-01 :aspect performance ... (28 more)
  you have, the gold does not: 家属 :mod 工作者; 工作者 :mod 澳大利亚籍; 澳大利亚籍; 要求-02 :ARG2 调查-01; 调查-01 :ARG1 涉及-01; 涉及-01 :polarity umr-unknown; 调查-01 :aspect process; and :op2 拒绝-01; 家属 :mod 工作者; 工作者 :mod 美加籍; 美加籍; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op3 要求-02 ... (9 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance; but-91 :ARG2 折返-01; 运送-01 :ARG0 船队 ... (49 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :mod local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect endeavor; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队; 前往-01 ... (41 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 空袭-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)) ... (246 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (document-creation-time :overlap identity-91(s1)); (提供-01(s1) :same-event 援助-01(s1)); (空袭-01(s1) :overlap 袭击-01(s2)); (document-creation-time :before 身亡-01(s2)); (袭击-01(s2) :overlap 身亡-01(s2)); (车队(s1) :same-entity 车队(s2)); (袭击-01(s2) :before 发生-01(s3)); (发生-01(s3) :before 宣布-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :before 指出-01(s3)); (指出-01(s3) :overlap 表示-01(s3)); (指出-01(s3) :overlap 谴责-01(s3)); (document-creation-time :before 作为-01(s3)); (document-creation-time :before 进行-01(s3)); (document-creation-time :overlap 饶恕-01(s3)); (author :full-affirmative 作为-01(s3)); (author :full-affirmative 进行-01(s3)); (author :full-affirmative 震惊-00(s3)); (international-organization(s1) :same-entity international-organization(s3)); (袭击-01(s2) :same-event 空袭(s3)); (local-region(s1) :same-entity local-region(s3)); (道歉-01(s4) :before 坚持-01(s4)); (author :full-affirmative 以为-00(s4)); (车队(s2) :same-entity 车队(s4)); (空袭(s3) :same-event 空袭(s4)) ... (182 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; name :op1 "国防军"; country :possessor armed-organization; country; country :name name; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界" ... (23 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; international-organization :mod 人道主义; name :op2 "国防军"; 空袭-01 :mod 无人机; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1 ... (10 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 工作者 :unit 名; 名; 车队 :part 工作者; 身亡-01 :mod 全员; 全员; 袭击-01 :quant 这; 这; 袭击-01 :unit 场; 场
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 暂停-01 :aspect performance; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 作为-02; 作为-02; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器; 作为-02 :aspect state; and :op2 袭击-01; 袭击-01 :aspect performance; and :op3 and ... (13 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 援助-01 :mod 人道; 暂停-01 :aspect process; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 饶恕-01 :mod 可; 可; 行为 :mod and; and :op1 作为-00; 作为-00; 作为-00 :ARG1 粮食; 作为-00 :ARG2 武器; 作为-00 :aspect process; and :op2 进行-01 ... (15 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 导致-01 :ARG1 意外; 导致-01; 导致-01 :ARG0 以为-01; 以为-01 :ARG0 country; 以为-01 :ARG1 混入-01; 混入-01; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01 ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :mod 立刻; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; have-cause-91 :ARG1 意外; have-cause-91; have-cause-91 :ARG2 以为-01; 以为-01 :ARG0 以方; 以为-01 :ARG1 混入-00; 混入-00; 混入-00 :ARG1 成员; 成员 :mod 武装 ... (8 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG1 event; event; event :name name; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; 宣战-01 :ARG1 and
  you have, the gold does not: 发动-01 :ARG1 war; and :op1 反击-01; 反击-01 :ARG0 country; country :mod 方面; 方面; 反击-01 :ARG1 发动-01; 反击-01 :mod 随即; 随即; 宣战-01 :ARG1 armed-organization; war; war :name name
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 面临-01; 面临-01 :mod 正; 正; have-cause-91 :ARG2 封锁-01; 封锁-01 :mod 等; 等; 封锁-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 平民 :place local-region; 身亡-01 :temporal 至; 至; 至 :op1 date-entity
  you have, the gold does not: 人员 :mod 工作; 工作; international-organization :part 人员; identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UNRWA"; identity-91 :aspect state; 平民 :mod local-region; name; 身亡-01 :temporal date-entity
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 灭绝-01 :aspect performance; 诉-00 :aspect performance ... (34 more)
  you have, the gold does not: international-organization :part 法官; 审理-01 :ARG0 法官; 审理-01 :ARG1 诉-01; 诉-01; 诉-01 :ARG0 country; 诉-01 :ARG1 country; 诉-01 :ARG2 犯下-01; 诉-01 :aspect performance; 审理-01 :aspect activity; 通过-01 :ARG1 裁决; 裁决; 裁决 :mod 临时; 临时; 要求-02 :ARG0 裁决 ... (36 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时 ... (2 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 面临-01; 面临-01 :polarity -; 危机 :mod 大饥荒; 面临-01 :mod 正; 正; 面临-01 :aspect state; contrast-91 :ARG2 发生-01; 发生-01 :ARG1 大饥荒; 发生-01 :mod 正在 ... (2 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01
  you have, the gold does not: and; and :op1 死亡-01; 死亡-01 :mod 已经; 已经; have-cause-91 :ARG1 死亡-01; have-cause-91; have-cause-91 :ARG2 or; or :op1 营养不良-00; 营养不良-00; 营养不良-00 :aspect state; or :op2 脱水-00; 脱水-00; 脱水-00 :aspect state; have-source-91 :ARG1 死亡-01 ... (6 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and ... (7 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; identity-91 :aspect state; 提供-01 :ARG0 international-organization; 援助-01 :mod 食品; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or ... (10 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; 开火-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :mod 前; temporal-quantity :unit 天; 天; temporal-quantity :quant 两; 两; country; country :name name; name ... (8 more)
  you have, the gold does not: 狙击手 :possessor armed-organization; name :op2 "国防军"; 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; 开火-01 :temporal 两天; 两天; 两天 :mod 前; 投诉-01 :mod 立刻; 立刻; 要求-01 :ARG2 country; 要求-01 :ARG1 保障-01; 安全 :possessor 人员; 人员 :mod 人道 ... (3 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name ... (1 more)
  you have, the gold does not: 粮食 :purpose 救援-00; 救援-00; 救援-00 :mod 人道主义; 人道主义; 救援-00 :aspect process; 港口 :mod 北部; local-region :part 港口; local-region; local-region :name name; 发生-01 :ARG1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 货车 :quant 1; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity ... (11 more)
  you have, the gold does not: 货车 :quant 一; 一; 货车 :possessor 组织; 物资 :mod 救援; 救援; 护送-01 :ARG1 货车; 车队 :part 汽车; 护送-01 :aspect activity; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援; 存放-01 :aspect process; 前往-01 :temporal 尔后; 尔后 ... (1 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 辆 ... (15 more)
  you have, the gold does not: and :op1 命中-01; 导弹 :possessor 无人机; 无人机 :possessor military; military; military :name name; name :op1 "以军"; 汽车 :ord None; None; None :value 1; None :unit 辆; None :value 2; None :unit 辆; 命中-01 :mod 首先; 首先 ... (13 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; ordinal-entity :value 2; 行驶-01 :aspect endeavor; 行驶-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 数十; temporal-quantity :unit 秒钟; 击毁-01 :place 位置; 击毁-01; 击毁-01 :ARG1 汽车; 汽车 :ord ordinal-entity; ordinal-entity ... (3 more)
  you have, the gold does not: 车 :ord None; None; None :value 2; None :unit 辆; None :value 1; None :unit 辆; 命中-01 :mod 也; 也; 行驶-01 :ARG0 车; 行驶-01 :duration 秒钟; 秒钟 :quant 数十; 行驶-01 :aspect activity; 位置 :mod 击毁-00; 击毁-00 ... (5 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive ... (23 more)
  you have, the gold does not: and; and :op1 but-91; but-91; but-91 :ARG1 and; and; and :op1 移动-01; 移动-01 :goal 汽车; 汽车 :ord None; None; None :value 3; None :unit 辆; None :value 3; None :unit 次; None :value 2 ... (23 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2 ... (2 more)
  you have, the gold does not: 距离 :mod 逃离-01; 逃离-01 :ARG1 追杀-00; 追杀-00; 追杀-00 :aspect activity; 逃离-01 :aspect activity; 车 :quant 一; 一; 车 :unit 辆; 车 :mod 每; 每; 命中-01 :mod 几乎; 命中-01 :mod 都; 都; 命中-01 :temporal 过程 ... (10 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员 ... (48 more)
  you have, the gold does not: and :op1 得到-01; 得到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 称-01 :ARG0 情报; 称-01; 称-01 :ARG1 发现-01; 发现-01 :ARG1 混-00; 混-00; 混-00 :ARG0 人员; 人员 :mod 武装; 武装; 人员 :quant 一 ... (29 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; but-91 :ARG2 发动-01; 发动-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列" ... (9 more)
  you have, the gold does not: 指出-01 :ARG1 发动-01; 发动-01 :ARG0 military; military; military :name name; name :op1 "以军"; 发动-01 :place local-region; local-region; local-region :name name; name; name :op1 "去"; name :op2 "冲突"; name :op3 "地带"; 控制-01 :ARG1 local-region; 控制-01 :ARG0 military ... (10 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; 分析-01 :ARG0 organization; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; 分析-01 :ARG1 影像; 分析-01 :aspect performance; and :op2 报导-01; 报导-01 ... (40 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 organization; organization :mod 调查; 调查; organization :mod 报导; 报导; 进行-01 :ARG1 分析-01; 分析-01 :mod 影像; 分析-01 :aspect activity; 进行-01 :aspect performance; 报导-01 :ARG1 have-91; have-91; have-91 :ARG1 空袭-01 ... (73 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; and :op2 隔-00; 隔-00 ... (9 more)
  you have, the gold does not: 相隔-00 :ARG1 位置; 位置 :mod 发生-01; 发生-01; 发生-01 :ARG1 空袭-01; 空袭-01 :ord None; None; None :value 2; None :unit 次; 次; None :value 1; None :unit 次; 次; None :value 3; None :unit 次 ... (18 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; identity-91 :ARG1 道路 ... (20 more)
  you have, the gold does not: and :op1 指定-01; 地点 :part 道路; 地点 :mod 遇袭-00; 遇袭-00 :quant 2; 遇袭-00 :mod 头; 头; 道路 :mod 可用-01; 可用-01 :ARG1 援助-01; have-source-91 :ARG1 指定-01; have-source-91 :ARG2 organization; organization; organization :name name; identity-91 :ARG1 organization; identity-91 :ARG2 organization ... (12 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01; 移送-01 :ARG0 organization; name :op3 "新月"; name :op4 "会"; 移送-01 :ARG1 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization ... (12 more)
  you have, the gold does not: but-91 :ARG1 移送-00; 移送-00; 移送-00 :ARG0 organization; name :op3 "新月会"; 移送-00 :ARG1 工作者; 工作者 :possessor international-organization; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; 移送-00 :goal facility; facility :place city ... (19 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: 运-00; 运-00 :ARG1 遗体; 运-00 :ARG2 医院; 医院 :place 南部; local-region :part 南部; 运-00 :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00; 葬-00 :ARG0 雇员; 雇员 :mod country; country; country :name name ... (4 more)
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 人员 :mod 工作; 工作; 运回-01 :goal 国; 国; 国 :mod 原居; 原居; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-01; 葬-01; 葬-01 :ARG1 雇员; 雇员 :mod 巴勒斯坦; 巴勒斯坦 ... (2 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 居-02 :aspect state; and :op2 person ... (33 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; 遇难者 :part 人; 遇难者 :part 人; identity-91 :ARG2 巴勒斯坦人; 巴勒斯坦人; 居于-00 :ARG1 巴勒斯坦人; 居于-00; 居于-00 :place city; name :op2 "市"; city :mod 南部 ... (45 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者 :mod nationality; nationality; nationality :name name; name :op1 "澳大利亚"; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 调查-01 :aspect performance; 要求-01 :aspect performance ... (28 more)
  you have, the gold does not: 家属 :possessor 工作者; 工作者 :mod 澳大利亚籍; 澳大利亚籍; 要求-02 :ARG2 调查-01; 调查-01 :ARG1 涉及-01; 涉及-01 :polarity umr-unknown; 调查-01 :aspect process; and :op2 拒绝-01; 家属 :possessor 工作者; 工作者 :mod 美加籍; 美加籍; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op3 要求-02 ... (9 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance; 运送-01 :ARG0 船队; 粮食 :mod 救援-01; 救援-01 ... (44 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :mod local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect endeavor; 船队 :ord None; None; None :value 2; None :unit 队; 队 ... (36 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 混入-01(s4)); (author :full-affirmative 导致-01(s4)); (author :full-affirmative 空袭-01(s4)); (发动-01(s5) :after 予以-01(s5)) ... (222 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (document-creation-time :overlap identity-91(s1)); (空袭-01(s1) :overlap 袭击-01(s2)); (身亡-01(s2) :overlap have-cause-91(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s1) :same-entity 车队(s2)); (空袭-01(s1) :overlap 发生-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :after 表示-01(s3)); (表示-01(s3) :overlap 震惊-00(s3)); (指出-01(s3) :overlap 作为-00(s3)); (指出-01(s3) :overlap 进行-01(s3)); (进行-01(s3) :overlap 袭击-01(s3)); (谴责-01(s3) :overlap 空袭-01(s3)); (author :full-affirmative 作为-00(s3)); (author :full-affirmative 进行-01(s3)); (author :full-affirmative 震惊-00(s3)); (international-organization(s1) :same-entity international-organization(s3)); (袭击-01(s2) :same-event 事件(s3)); (事件(s3) :same-event 事件(s3)); (local-region(s1) :same-entity local-region(s3)); (承认-01(s4) :before 空袭-01(s4)); (承认-01(s4) :after 坚持-01(s4)); (空袭-01(s4) :overlap 以为-01(s4)); (以为-01(s4) :overlap 混入-00(s4)); (坚持-01(s4) :overlap identity-91(s4)) ... (209 more)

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
