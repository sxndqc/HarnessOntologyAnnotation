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
- **Never invent concepts or placeholders.** For example, `have-reason-91-placeholder` is not allowed. Every concept must be a real word, a PropBank sense, an abstract concept from the specification, or one of the gold's devices listed in these notes (implicit-argument, geographical-coordinate-entity).
- **Senses: always run the lookup, and use `-01` (or the right sense) whenever PropBank has the lemma.**
  - 限于-01 (ARG0 theme, ARG1 range) and 限于-02 (ARG0 thing limited, ARG1 theme, ARG2 predicate).
  - 服务-01, 来自-01 (ARG0 the thing, ARG1 the source), 发放-01, 引入-01, 担任-01, 满足-01, 顶替-01, 改革-01, 介乎-01, 迎合-01, 配合-01, 采用-01, 无意-01, 入学-01, 别具一格-01, 不得人心-01, 好玩-01, 连线-01.
  - 收礼-01, 半倒-01, 促进-01, 做好-01, 倒塌-01, 罹难-01, 受伤-01, 身亡-01 (the one who dies or is injured is :ARG0).
  - 死亡-01: ARG0 the cause, ARG1 the one who dies. 因 营养不良 或 脱水 而 死亡 → (死亡-01 :ARG0 (or :op1 营养不良-01 :op2 脱水-01) :ARG1 (人 :quant 31)).
  - Senses from the last document: 事发-01, 犯下-01, 混入-01 (ARG0 the one who slips in, ARG1 where), 以为-01, 用于-01, 移送-01 (ARG0 agent, ARG1 theme, ARG2 destination), 击毁-01, 驶离-01 (ARG2 the place left), 追杀-01, 逃命-01, 按照-01, 混-03 (sneak in), 裁决-01 (临时 裁决 is an event), 简称-01 (ARG1 the full name, ARG2 the abbreviation), 用以-01 (ARG0 thing used, ARG1 purpose), 遭到-01 (ARG0 the sufferer, ARG1 what is suffered), 予以-01 (ARG0 agent, ARG1 the act).
  - 运 to a destination → 运-02 (ARG1 thing, ARG2 destination). 运回 → 运回-01. Runs wrote 运-01 or 运-00.
  - 作为 "X serves as Y" (将 粮食 作为 武器) → 作为-02 :ARG0 粮食 :ARG1 武器.
  - 要求 X 做 Y → 要求-02 (ARG1 X, ARG2 act). 要求 + act only → 要求-01 :ARG1 act.
  - 加入: 加入-01 = join (加入 队伍 / 组织; ARG0 joiner, ARG1 group). 加入-02 = add something into something (ARG0 agent, ARG1 theme, ARG2 what it is added into).
  - 设-01 (ARG1 thing set up, ARG3 location). 追溯-02 (ARG0 thing, ARG1 what it goes back to). 属-02 (ARG0 owner, ARG1 what belongs).
  - 定价-01: ARG0 the thing priced, ARG1 the price. 下跌-01: ARG0 the thing, ARG1 the extent. 搭载-01: ARG0 carrier, ARG1 what it carries. 配有-01: ARG0 thing equipped, ARG1 equipment. 提及-01: ARG0 agent, ARG1 thing mentioned, ARG2 the text where it is mentioned. 导致-01: ARG0 cause, ARG1 result. 痛苦-01: ARG0 the one suffering, ARG1 the cause. 给-01: ARG0 giver, ARG1 thing given, ARG2 receiver. 组成-01: ARG0 the whole, ARG1 its parts (由 3 辆 汽车 组成 的 车队 → (车队 :ARG0-of (组成-01 :ARG1 汽车))).
  - 视 X 为 Y → 视-02 (ARG0 considerer, ARG1 X, ARG2 Y).
  - 批准 X 为 / 做 Y → 批准-02; plain 批准 X → 批准-01.
  - 当选-01: ARG0 the person elected, ARG1 the position.
  - 令-01: ARG0 causer, ARG1 causee, ARG2 predicate.
  - 允许-01: ARG0 allower, ARG1 allowed party, ARG2 the allowed act.
  - Earlier documents: 指出-01, 开火-01, 投诉-01, 饶恕-01, 行动-01, 援助-01, 空袭-01, 袭击-01, 废除-01, 执政-01, 同-01.
  - Weather and disaster vocabulary:
    - 隔-01: ARG0 the thing separated, ARG1 what separates (一 河 之 隔 的 深圳 → (city :ARG0-of (隔-01 :ARG1 (河 :quant 1)))).
    - 开往-01: ARG0 the vehicle, ARG1 the source, ARG2 the goal.
    - 残留-01, 倾泻-01 (ARG1 what pours), 浸-01 (ARG2 what it is soaked in), 政变-01, 至今-01, 精良-01 (ARG0 thing described), 开小差-01, 提早-01 (ARG2 the amount), 联合-01 (联合 起来 → ARG0 the parties), 控制-01.
    - 降 暴雨 → 降-01 :ARG1 暴雨.
  - 形容 X 是 / 为 Y → 形容-03 (:ARG0 describer, :ARG1 X, :ARG2 Y). Plain 形容 X → 形容-01.
  - Use `-00` only after the lookup comes back empty: 遇袭-00, 送院-00, 停驶-00, 失联-00, 移除-00, 外宿-00, 相隔-00 (ARG0 one place, ARG1 the other, ARG2 the distance), 隔-00 in 离 X 隔 了 N (same roles), 诉-00, 葬-00 (ARG0 the buried), 穿着-00, 建坊-00, 回放-00, 告吹-00, 开考-00, 重考-00, 染疫-00, 不战而降-00 (one node: do not split it into 投降 + 战).
  - Use the lemma as written when PropBank has it: 改为-01 (not 改-01; ARG1 thing changed, ARG2 what it becomes), 写道-01, 购自-01, 迁至-01, 自制-01, 致力于-01.
- **Space-separated tokens whose joined form PropBank has become one node.** Look up the joined form. This is the only exception to the rule against joining tokens.
  - 贴 出 → 贴出-01 (ARG0 agent, ARG1 thing posted, ARG2 place).
  - 营养 不 良 → 营养不良-01.
  - 不治 身亡 → 不治身亡-01 (ARG0 the dead): no 治 node and no :polarity. Both runs split it.
- **A verb compound that PropBank lacks, but whose verb part it has, becomes that verb.**
  - 获批 → 批-01 (:ARG1 申请).
  - 批予 → (批-01 :ARG1 (予-01 :ARG2 recipient)).
  - 售予 → 售-01 :ARG2 buyer.
  - 掉往 / 调往 → 调往-01.
  - 启播 → (启-01 :ARG1 (播-01)).
  - The gold splits these flood nouns: 水浸 → `(浸-01 :ARG2 (水))`; 山泥 倾泻 → `(倾泻-01 :ARG1 (山泥))`, both with aspect process.
  - Do not split other single noun tokens.
- **Light verbs: 进行 / 做出 + an eventive noun → the noun's event is the predicate, and the light verb gets no node.**
  - 进行 分析 → 分析-01; 对 X 进行 袭击 → 袭击-01 :ARG1 X; 进行 封锁 → 封锁-01; 连续 进行 的 3 次 空袭 → 空袭-01; 进行 抢救 → 抢救-01; 做出 决定 → 决定-01.
  - Both runs wrote 进行-01.
  - The gold keeps these verbs as predicates: 予以 反击 → (予以-01 :ARG0 X :ARG1 (反击-01)); 获 以色列 指定 → (获-01 :ARG0 道路 :ARG1 (指定-01 :ARG0 country)); 遭到 袭击 → (遭到-01 :ARG0 victim :ARG1 (袭击-01)); 获得 以军 批准 → (获得-01 :ARG1 (批准-01) :ARG2 军队); 展开 调查 / 救援 → (展开-01 :ARG1 …).
- **Aspectual verbs 开始 / 继续 + verb.**
  - 缅军 开始 面临 问题 → `(面临-01 :ARG0 … :ARG1 (问题) :ARG1-of (开始-01 :aspect performance))`. Never `:mod 开始`.
  - The last gold made 继续 the head: 移动 到 第三 辆 汽车 继续 逃命 → (移动-01 … :purpose (继续-01 :ARG1 (逃命-01))).
  - Never write :mod 继续.
- **Chinese adjectival rolesets put the thing described as `:ARG0`.** Check the lookup each time.
  - 大-01 :ARG0 雨势; 有限-01 :ARG0 数目; 同-01 :ARG0 形式; 薄-01 :ARG0 坯饼; 困难-01 :ARG0 X; 均匀-01 :ARG0 比例; 相同-01 / 一样-01 :ARG0 the entities compared; 精良-01 :ARG0 X; 安全-01 :ARG0 路线 (确保 路线 安全 → (确保-01 :ARG1 (安全-01 :ARG0 路线))).
  - 长达-01 :ARG0 距离 :ARG1 distance-quantity; 离-02 :ARG0 车 :ARG1 位置 :ARG2 distance.
  - 容易 / 易 + verb is the predicate, not :mod: (容易-01 :ARG0 学生 :ARG1 (感冒-01)).
  - Exceptions: 高-02 takes :ARG1; 少-01 takes :ARG1 for the thing that is small in quantity.
  - 位于-01 :ARG0 entity :ARG1 place. 下 暴雨 → 下-05 :ARG0 暴雨.
  - 浸泡-01 :ARG1 thing soaked :ARG2 the water: 洪水 浸泡 扶手 电梯 → (浸泡-01 :ARG1 电梯 :ARG2 洪水).
- **Copulas and possession.**
  - 是 / 为 / 即 / 是指 (X is Y) → `identity-91` :ARG1 X :ARG2 Y. 是 指 → one identity-91, not two.
  - An appositive, a parenthetical gloss or a name given in its original language also goes through identity-91:
    - (company "新 时代 传媒 集团" :ARG1-of (identity-91 :ARG2 (公司 :mod 子 :part company "新 时代 集团")));
    - 装置 "Apple Vision Pro" → (装置 :ARG1-of (identity-91 :ARG2 (product :name …)));
    - 人道主义 组织 世界 中央 厨房 → (international-organization :ARG1-of (identity-91 :ARG2 (组织 :mod 人道主义))).
  - An English gloss in brackets after a Chinese term becomes a lowercase hyphenated concept:
    - 去 冲突 地带 （deconflicted zone） → (去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)));
    - likewise accessible-road-for-humanitarian-aid.
  - Abbreviations in brackets:
    - …（简称 UNRWA） → org `:ARG1-of (简称-01 :ARG2 (unrwa))`;
    - bare 联合国 人道 事务 协调 厅 （OCHA） → `:ARG1-of (identity-91 :ARG2 (ocha))`.
    - Do not make a second named organization for the abbreviation.
  - An occupation or description before a person's name, with no organization (著名 厨师 和 餐馆 老板 何塞·安德烈斯) → `(person :name … :ARG1-of (have-role-91 :ARG3 (and :op1 厨师 :op2 (老板 :possessor 餐馆) :mod 著名)))`. Do not use identity-91 there.
  - 拥有 / 具有 → `have-91`, never 拥有-01 / 具有-01. (Once the gold wrote exist-91 for 具有 特征.)
  - 某地 有 N 座 X (a place) → exist-91.
  - An object that has something on one of its parts or sides (头盔 的 正面 有 荧幕) → `(have-91 :ARG1 头盔 :ARG2 荧幕 :place (正面))`. 硬币 正面 刻有 X → (刻有-01 :ARG1 硬币 :ARG2 X :place (正面)).
  - 有 before an indefinite subject (有 学校 强制…, 有 家长 投诉) → `(学校 :quant (有))`, not exist-91.
- **Location and membership hierarchies: the gold writes `:part` downward from the smaller thing to its container.**
  - 加沙 南部 的 医院 → (医院 :part (南部 :part (local-region "加沙"))).
  - 加沙 地带 中部 城市 代尔拜莱赫 → (city :part (中部 :part (local-region "加沙 地带"))).
  - 北部 港口 → (港口 :part (北部 :part …)).
  - 车队 的 7 名 工作者 → (工作者 :part 车队); 世界 中央 厨房 的 工作者 → (工作者 :part org).
  - Do not use :part-of, :place or :mod for these.
- **The place of an event: X 的 位置 / 地点 where something happened → `(位置 :place-of (EVENT …))`.**
  - 第一 辆 汽车 被 击毁 的 位置 → (位置 :place-of (击毁-01 :ARG1 汽车)).
  - 第二次 空袭 发生 位置 → (位置 :place-of (空袭-01 :ord …)), with no 发生 node.
  - The runs used :ARG1-of, :mod or :possessor.
- **An elided head noun → `implicit-argument`.**
  - …离 第一次 相隔 800 米 (第一次 = the first strike's place) → `(implicit-argument :ord (ordinal-entity :value 1))`.
  - 第二 批 / 第一 批次 → `(implicit-argument :ord (ordinal-entity :value 2 :unit (批)))`.
- **Coordinates:** 北纬 A 东经 B → `(geographical-coordinate-entity :lat A :long B)`, as `:place` of the event located there, not identity-91 with 北纬 / 东经 nodes.
- **Prices.**
  - A price given for a product (…，定价 3,499 美元; 价格 为 X) goes on the product: `(装置 :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元))))`.
  - A total (共 5.6 万元) → `:ARG1-of (identity-91 :ARG2 (monetary-quantity …))` on the donated amount.
- **Material:** 银质 / 铜质 / 金质 X → `(X :material (银质))`, not :mod.
- **Negation written inside a word becomes the positive predicate plus `:polarity -`.**
  - 不同 → 同-01 :polarity -; 不可 饶恕 → 饶恕-01 :polarity -, with no 可 node; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -; 不受 任何 阻碍 → (阻碍-01 :polarity - :mod 任何).
  - 无需 上班 → (上班-01 :polarity -), with no 需要 node. 无法 预告 → (预告-01 :polarity -).
  - Exceptions: 无意-01, 不治身亡-01, 营养不良-01.
- **Embedded yes/no question:** 是否 X → `(truth-value :polarity-of X)`. Never `:polarity umr-unknown`.
  - 调查 事件 是否 涉及 战争 罪行 → (调查-01 :ARG1 (truth-value :polarity-of (涉及-01 …))).
- **One graph per sentence line.**
  - A line with one sentence and several clauses gets one `and` (or `consecutive` / `but-91` / contrast-91 / have-concession-91) root, with every clause under it.
  - A line with two sentences (two 。) → `(and :snt1 (…) :snt2 (…))`.
  - Never `multi-sentence` and never a second top-level node.
  - The only and-but the gold has written: 不是 A ，而是 B (inside a quote) → `(and-but :op1 A :op2 B)`, and A keeps no :polarity (its negation goes in the modal triple). Otherwise never write and-but.
- **Never write any of these inside sentence graphs:**
  - `:poss`, `:domain`, `:location`, `:modal-strength`;
  - `between`, `date-interval`, `relative-position`;
  - `:season` for 年底 / 初;
  - English concepts such as before / after / night;
  - aspect particles 了 / 着 / 过 as nodes;
  - an ordinal-entity without a variable.
  - Write `:possessor` for a possessor.
- **Every concept is a node with its own variable:** `:mod (x / 主)`, `:quant (x / 一些)`, `:ord (o / ordinal-entity …)`, `:time (x / 23h00m)`. Only digits, `-` / `+`, quoted name strings and attribute values may stand bare.
- **Never join space-separated tokens into one concept, and never split a single token.** The exceptions are the PropBank joined forms above and the 水浸 / 山泥 倾泻 cases.
  - 精确 制导 → (制导 :mod 精确). 中学 时代 → (时代 :mod 中学). 人工 智能 → (智能 :mod 人工). 有线 电视 → (电视 :mod 有线). 种族 灭绝 罪 → (罪 :mod (灭绝-01 :ARG1 种族)). 发挥 失常 → (发挥-01 :manner (失常)).
  - Single tokens stay one node: 新闻节目, 该台, 两年, 次年, 今后, 原居国, 去冲突地带, 每一辆, 大饥荒, 重灾区, 邻国.
  - Exception the gold makes: the token 这种 before a noun → `:mod (这) :unit (种)`. 这场 / 这次 / 本次 → `:mod (这场)`.
- **Classifiers become `:unit` on the counted noun, with the number as `:quant`.** Never drop the classifier.
  - 一间 电视台 → :quant 1 :unit (间); 7 名 工作者 → :quant 7 :unit (名); 一辆 货车 → :quant 1 :unit (辆).
  - Ordinals keep their classifier: 第三次 袭击 → `:ord (ordinal-entity :value 3 :unit (次))`; 第二 辆 车 → `:ord (ordinal-entity :value 2 :unit (辆))`; 首次 → value 1 :unit (次).
  - 连续 3 次 空袭 → `:frequency 3 :unit (次) :manner (连续)`.
  - N 人 (17 人 罹难; 31 人 死亡) → `(人 :quant 17)`. In a list of 1 人 来自 X, 1 人 … under 遇难者 中 → `(include-91 :ARG1 (and :op1 (person :quant 1 :ARG0-of (来自-01 …)) …) :ARG2 (遇难者))`.
- **Numbers and measures.**
  - Simple Chinese numerals usually become digits: 一 → 1, 两 → 2. Before a time unit (前 两天, 前 一 小时) the gold kept `:quant (两)` / `(一)` inside a temporal-quantity.
  - Vague or compound amounts stay as concept nodes: 数, 几, 多, 数十, 数千, 4万多, 三分之一, 一亿五千万.
  - 约 X → `:quant (约 :op1 X)`. 至少 / 超过 / 不到 X → :mod on the number. Do not use more-than, less-than or at-least.
  - A measure on a noun goes straight on it: (粮食 :quant 100 :unit (公吨)).
  - A quantity concept (monetary-quantity, temporal-quantity, distance-quantity) is used when the measure is itself an argument, a price, a distance or a duration (行驶 了 数十 秒钟 → :duration (temporal-quantity :quant (数十) :unit (秒钟))).
- **Frequencies.** X 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`.
- **`:medium` for languages and channels:** 以 普通话 广播 → :medium (language "普通话"); 越南语 节目 → (节目 :medium language).
- **Discourse connectives.**
  - 但 / 但是 / 不过 / 然而 / 却 / 虽然 … 但 inside a sentence → `but-91` (:ARG1 the first clause, :ARG2 the clause after 但).
  - 即使 A ，(X) 还是 B → `(but-91 :ARG1 A :ARG2 B)`, not have-concessive-condition-91.
  - A sentence that opens with 不过 / 但 and contrasts with the previous sentence → `(but-91 :ARG2 <the whole sentence>)`.
  - Two clauses contrasted without 但 (…，而 Y 则 …; others do X, 苹果 就 没有 …) → contrast-91.
  - 尽管 / 虽然 without 但 → `have-concession-91`.
  - A verb 导致 / 致使 / 促使 / 令 / 使 written in the sentence is the predicate:
    - 由于 A … 导致 B → (导致-01 :ARG0 A :ARG1 B);
    - 这场 袭击 致使 X 身亡 → have-cause-91 :ARG1 result :ARG2 cause.
  - 因 / 因为 / 由于 X (而) with no such verb → the `:cause` role on the result event (or ARG0 when the roleset has a cause argument, as 死亡-01 does). Do not use have-cause-91 there.
  - 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`.
  - 所以 / 因此 between a reason and a result → `have-reason-91` (:ARG1 result, :ARG2 reason).
  - Results listed after an event that brought them about → `(EVENT :cause-of (and :op1 result1 :op2 result2))`.
  - 随着 X ， Y → Y `:temporal (随着 :op1 X)`. 恰逢 X → `:temporal (恰逢 :op1 X)`.
  - 例如 ， S → `(have-example-91 :ARG2 S)`.
  - 除了 X 外 , (亦) Y → `(subtract-91 :ARG1 Y :ARG2 X)`.
  - 以 / 为 / 为了 / 以便 + purpose → `:purpose`. Moving somewhere in order to flee (移动 到 第二 辆 车 上 逃跑) → 逃跑-01 as `:purpose` of 移动.
  - 在 X 的 护送 下 → `:manner (护送-01 :ARG0 X)`.
  - Successive past events in time order (…后 …; 于是; 随即; 然后; 随后; 尔后) → `consecutive`, not `and`. Do not keep 随即 / 尔后 as nodes once consecutive expresses them.
  - 包括 A、B … → `(X :ARG0-of (包括-01 :ARG1 (and …)))`.
  - A、B 等 X → `(X :example (and :op1 A :op2 B))`, with no 等 node.
  - 其中 N / 330 个 中 72 个 → inside the superset node: `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 儿童))))`.
  - 据 X 报告 / 显示 (the verb is written) → the verb is the root: `(报告-01 :ARG0 X :ARG1 <content>)`. Bare 根据 / 据 X → `:ARG1-of (have-source-91 :ARG2 X)` on the reported clause.
  - 情报 称 X → (情报 :ARG1-of (identity-91 :ARG2 X)).
- **Change of state, reorganization, conversion.**
  - 改组 为 Y / 转型 为 Y → `:end-state Y`, and 从 X → `:source X`.
  - 原 属 X 的 牌照 → (牌照 :ARG0-of (属-02 :ARG1 X :mod (原))).
- **Localizers and time frames stay as Chinese concept nodes, with what they govern under `:op1`.**
  - 改组 后 → :temporal (后 :op1 (改组-01)); 此后 → :temporal (后 :op1 (此)); 卑诗省 以内 → (以内 :op1 province); 过程 中 → :temporal (中 :op1 (过程)).
  - 在 购买 … 时 → `:temporal (时 :op1 (购买-01 …))`.
  - 元旦 前 → (前 :op1 元旦); 2022 年 年底 → (年底 :op1 (date-entity :year 2022)); 地震 期间 → (期间 :op1 地震).
  - 至 / 截至 DATE → `:temporal (至 :op1 (date-entity …))`.
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - A clause-initial 事件 发生 后 governs the whole sentence: put `:temporal (后 …)` on the root `and`.
  - 当年 / 现时 / 当时 / 同时 / 此前 / 今后 / 当日 / 其后 / 事先 / 立刻 → `:temporal (x / 当年)`. 立刻 is :temporal, not :manner or :mod.
- **Date-entities and times.**
  - Clock time is hours h minutes m, two digits each: 23 时 44 分 → `:time (x / 23h44m)`; 零时 → `(date-entity :time (x / 00h00m))`.
  - Weekday and season are Chinese concept nodes: `:weekday (星期一)`, `:season (秋季)`. Day periods: `:dayperiod (晚)`.
  - 介乎 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time (10h00m)) :op2 (date-entity :time (12h00m))))`.
  - 每天 → `:frequency (每天)`. Historical periods → `:era (清代)`.
- **Named entities.**
  - One `:opN` per token of the name. Never glue tokens into one string.
  - Quotation marks “ ” are not name tokens. 《 》 around titles may be kept.
  - A trailing generic word that is part of the name is kept: "大" "温哥华" "地区"; "M2" "处理器"; "花莲" "县"; "1027" "行动"; "舒哈达" "阿克萨" "医院".
  - A country written before an organization or army name becomes its possessor:
    - 美国 铸币局 → (government-organization :name "铸币局" :possessor (country "美国"));
    - 以色列 国防军 → (armed-organization :name "国防军" :possessor (country "以色列")).
  - 以军 / 以方 (= Israel's army / side) → `(军队 :possessor (country "以色列"))`, or the country node itself for 以方. Never a name "以军" and never a bare 以军 / 以方 node.
- **Named-entity types used by the gold:**
  - TV stations, media groups and tech firms (城市 电视, 中央 电视台, 苹果, 微软, Meta, 英特尔) → `company`. News outlets (维基 新闻) → `newspaper`.
  - Legislatures, commissions and authorities (国会, CRTC, 港府, 铸币局, 中央 气象署, 医管局, 政务司) → `government-organization`. 天文台, 国家 行政 委员会, 巴勒斯坦 红 新月 会, 啤令猫 → `organization`.
  - UN bodies (联合国 X, 世界 中央 厨房) → `international-organization`.
  - Armies:
    - 缅军, 缅甸 国防军, 钦兰 国防军, 人民 防卫军, 三兄弟 联盟, 若开 军 → `military`;
    - 以色列 国防军, 哈马斯, 英国 皇家 海军 陆战队 → `armed-organization`.
  - Named operations: 1027 行动 → `war`; 阿克萨 洪水 行动 → `event`. Wars → war.
  - 梵蒂冈 → `country`. 天主教 → religious-organization. Parties → political-party.
  - Products and devices → `product`. Festivals → `festival`. Diseases → `disease`. Earthquakes → earthquake. Storms → natural-disaster. Roads → road. Rail lines → railway-line. Stations → station. Hospitals → `facility`. Programs → `broadcast-program`.
  - Regions:
    - 台湾, 中国 大陆, 香港 → country-region;
    - 加沙 / 加沙 地带 → local-region;
    - 中国, 美国, 以色列, 埃及 → country;
    - cities → city (drop a trailing 市 from the name: "拉法"; "代尔拜莱赫" even when written 代尔 拜莱赫 市);
    - provinces → province; Myanmar 邦 → state; counties → county; universities → university.
  - Nationality: X 籍 / X 国籍 / X 人 → `(nationality :name "X")`, e.g. 澳大利亚 籍 的 工作者 → (工作者 :mod (nationality "澳大利亚")); 美国 和 加拿大 双重 国籍 → (国籍 :mod 双重 :ARG2-of (include-91 :ARG1 (and nationality nationality))).
  - Persons → `person`. Languages → `language`.
- **Roles and relations.**
  - A title written before a name (教宗 方济各, 部长 X, 政务司 司长 X) → `(person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. Never `:mod` of the title, never identity-91 for a title, and the organization is never folded into the title node.
  - A title noun with no person named (联合国 观察员, 国际法院 法官) → the title node itself is ARG3: `(法官 :ARG3-of (have-org-role-92 :ARG2 (international-organization …)))`. Both runs wrote :ARG2-of with the organization as :ARG1.
  - A member of an organization's staff (UNRWA 的 173 名 工作 人员) → `(人员 :quant 173 :unit (名) :ARG0-of (工作-01 :place org))`. Plain 工作 人员 → (人员 :ARG0-of (工作-01)).
  - Several titles in one office → `:ARG3 (and :op1 (部长) :op2 (主教 :mod 总))`.
  - Use have-rel-role-92 for kin, colleague, sister station and the like:
    - 妻子 X → :ARG1-of (have-rel-role-92 :ARG2 husband :ARG3 (妻子));
    - X 之父 → (X :ARG1-of (have-rel-role-92 :ARG2 child :ARG3 (父))).
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
- **Pronouns and generic people.**
  - A written personal pronoun whose antecedent is in another sentence keeps its own node: 他 / 其 → (他 :refer-person 3rd :refer-number singular). 我们 → (person 1st plural). 咱 / 咱们 → `:refer-person incl`.
  - When the antecedent is in the same sentence (根据 以军 的 说法 ， 他们 …), reuse its variable; do not make a person node.
  - Demonstrative 这 / 此 used as a pronoun → a `(这)` node, or a re-entrancy to the event of the same sentence it refers to.
  - 人们 → (人们); 该台 → (台 :mod 该) or the token 该台.
- **Re-entrancy.** An entity mentioned twice in one sentence (视频 … 视频; 以色列 … 以方; 车队 … 该 车队; 世界 中央 厨房 … 其) is one node, reused by its variable. Never create a second node for it.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs: no :ARG0 on 暂停, 协调, 供应 or 提供 when the text does not repeat the agent.
- **Adverbs written in the sentence become `:mod` concepts:** 亦, 也, 又, 都, 仍, 已, 曾, 遂, 再, 再次, 重新, 一直, 分别, 主要, 还, 均, 另, 原本, 最终.
  - 正 / 正在 / 全员 / 首先 / 更 were dropped by the gold; do not add them.
  - 很 / 非常 / 十分 / 极为 / 太 → `:degree`. 最 大 → `(have-degree-91 :ARG1 X :ARG2 (大) :ARG3 (最))`.
- **Modal auxiliaries are not nodes.** 应 / 应该 / 须 / 必须 / 要 / 将 / 能 / 能够 / 无法 / 可 / 可以 / 会 / 宜 on an event get no :mod node. A 不 that goes with them stays as `:polarity -` on the event. The runs still wrote :mod 必须 / 能够 / 可 / 将.
- **Clause-level adjectives are events with a sense, not have-mod-91.**
- A heading line is a bare noun node with no sense and no aspect.
- **Modal dependency: every triple is `(author :<strength> X)`, apart from `(root :modal author)`.** Never use an event as conceiver.
  - Negated events → `(author :full-negative X)`.
  - Events under 计划 / 申请 / 要求 / 表示 → `(author :full-affirmative X)`.
  - neutral-affirmative only for an explicit 可 / 可能 / 可以 / 能够 on that very event; the gold often keeps full-affirmative even there.
  - 难以 / 难得 → partial-negative.
- **Aspect:**
  - Single completed past acts → performance. Ongoing past situations → state or activity.
  - Customs, broadcasts, schedules and teachings (教导) → habitual or state.
  - Descriptions of an object (刻有, 印有, 搭载, 配有) → state.
  - Plans and attempts → endeavor, the planned event → process. An announced future operation (排洪) → activity.
  - A closure, collapse, suspension or stoppage (封闭, 停驶, 倒塌, 暂停) → performance.
  - Seizing or gaining control (占领, 夺取, 控制 了) → performance.
  - Driving or fleeing that is cut off (行驶 了 数十 秒钟 后 被 命中; 逃命) → endeavor.
- **Temporal dependency:**
  - Past events: `(document-creation-time :before X)`. Never `(document-creation-time :after …)`.
  - A dated event: `(document-creation-time :before DATE)` plus `(DATE :contained EVENT)`.
  - Timeless descriptions of an object or custom, or a person's origin (来自, nationality) → `(present-reference :overlap X)`.
  - Current states → `(document-creation-time :overlap X)`.
  - Order clauses in the same sentence with :overlap / :after / :before, one parent per event.
  - The complement event of 要求 / 提醒 / 建议 / 禁止 / 表示 may be linked `(MAIN :depends-on COMPLEMENT)`.
- **Coreference: keep it very sparse. The gold had 8 links in a 29-sentence document; the runs wrote about 60.**
  - Link only a later mention that refers back by an anaphoric form:
    - 这场 / 这次 / 本次 + noun → its antecedent event (空袭 s1 → 这场 袭击 s2; 本次 空袭 s29 → the s21 strike);
    - 该 组织 / 该 团体 → the named organization (only the nearest previous mention);
    - 事发 / 此后 → the event they point to (事发 s8 → 事发 s12, chained);
    - pronouns 他们 / 它 / 自己, with `:subset-of` for a part of a group.
  - Never coref:
    - repeated proper names (世界 中央 厨房, 以色列, 加沙, 哈马斯) or repeated plain nouns (车队, 工作者, 仓库, 车);
    - places, generic nouns or quantities;
    - anything inside one sentence (use re-entrancy), a node to itself, a name node or an `and` node.
- **Reported speech.** The content of 称 / 表示 / 认为 / 直言 / 指出 / 强调 / 回应 / 说 / 写道 goes under :ARG1; the addressee of 对 / 向 X 表示 is :ARG2.
  - The document where something is written (临时 裁决 中 写道) is :ARG2 of 写道-01, not :ARG0.
  - Do not make 根据 or 说 the root.

The practice material is given to you in 5 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

## Practice document 11 (zh-t0011)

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
    :op1 (s1b / identity-91
        :ARG1 (s1c / 牌坊
            :mod (s1d / 贞孝)
            :mod (s1e / 节烈))
        :ARG2 (s1f / 牌坊
            :quant (s1g / 一)
            :unit (s1h / 种))
        :aspect state)
    :op2 (s1i / identity-91
        :ARG1 s1c
        :ARG2 (s1j / 产物
            :mod (s1k / 文化)
            :place (s1l / country
                :name (s1m / name :op1 "中国"))
            :mod (s1o / 古代))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / identity-91
    :ARG1 (s2b / 牌坊
        :mod (s2c / 贞孝)
        :mod (s2d / 节烈))
    :ARG2 (s2e / 产物
        :ARG1-of (s2f / 衍生-01
            :ARG0 (s2g / 制度
                :mod (s2h / 旌表)
                :mod (s2i / 贞节)
                :part-of (s2j / 社会
                    :mod (s2k / 封建)
                    :place (s2l / country
                        :name (s2m / name :op1 "中国"))))
            :ARG1-of (s2n / have-cause-91
                :ARG2 s2g)
            :aspect state))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / have-cause-91
    :ARG1 (s3b / identity-91
        :ARG1 (s3c / 牌坊
            :mod (s3d / 贞孝)
            :mod (s3e / 节烈))
        :ARG2 (s3f / 奖励
            :purpose (s3g / 表扬-01
                :ARG1 (s3h / 行为
                    :mod (s3i / 守节)
                    :mod (s3j / 守孝)
                    :actor (s3k / 女性))
                :aspect state))
        :aspect state)
    :ARG2 (s3l / 看重-01
        :ARG0 (s3m / 社会
            :mod (s3n / country
                :name (s3o / name :op1 "中国")))
        :ARG1 (s3p / and
            :op1 (s3q / 贞操
                :possessor (s3r / 妇女))
            :op2 (s3s / 孝义))
        :degree (s3t / 非常)
        :temporal (s3u / 时代
            :mod (s3v / 封建))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / have-cause-91
    :ARG1 (s4b / 区分-02
        :ARG1 (s4c / 牌坊
            :mod (s4d / 贞孝节烈))
        :ARG2 (s4e / and
            :op1 (s4f / 牌坊 :mod (s4g / 贞节))
            :op2 (s4h / 牌坊 :mod (s4i / 贞寿))
            :op3 (s4j / 牌坊 :mod (s4k / 贞烈))
            :op4 (s4l / 牌坊 :mod (s4m / 节孝))
            :op5 (s4n / 牌坊 :mod (s4o / 节烈))
            :op6 (s4p / 等))
        :mod (s4q / 亦)
        :mod (s4r / 会)
        :aspect state)
    :ARG2 (s4s / 同-01
        :polarity -
        :ARG0 (s4t / 事迹
            :mod (s4u / 生平)
            :possessor (s4v / 人士
                :quant (s4w / 每个)
                :ARG1-of (s4x / 表扬-01
                    :aspect performance)))
        :mod (s4y / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / but-91
        :ARG1 (s5c / 存在-01
            :ARG1 (s5d / 制度
                :mod (s5e / 旌表)
                :mod (s5f / 贞节))
            :temporal (s5g / 早于
                :op1 (s5h / 秦代))
            :mod (s5i / 就)
            :mod (s5j / 已经)
            :aspect state)
        :ARG2 (s5k / 追溯-02
            :ARG0 (s5l / 记载
                :mod (s5m / 最早)
                :topic (s5n / 牌坊
                    :mod (s5o / 贞孝)
                    :mod (s5p / 节烈)))
            :ARG1 (s5q / 明代)
            :mod (s5r / 则)
            :aspect state))
    :op2 (s5s / 得到-01
        :ARG0 (s5t / 牌坊
            :mod (s5u / 贞孝)
            :mod (s5v / 节烈))
        :ARG1 (s5w / 保证-01
            :mod (s5x / 法制))
        :mod (s5y / 亦)
        :temporal (s5z / 年间
            :op1 s5q)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 兴建-01
    :ARG1 (s6b / 牌坊
        :mod (s6c / 贞孝节烈))
    :temporal (s6d / 明清
        :quant (s6e / 二)
        :unit (s6f / 代))
    :place (s6g / 地
        :mod (s6h / 各)
        :part-of (s6i / country
            :name (s6j / name :op1 "中国")))
    :manner (s6k / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7c / 当局
            :mod (s7d / 政府))
        :ARG1 (s7e / 银两)
        :purpose (s7f / 兴建-01
            :ARG1 (s7g / 牌坊
                :mod (s7h / 贞孝)
                :mod (s7i / 节烈))
            :aspect process)
        :temporal (s7j / 清代)
        :aspect habitual)
    :ARG2 (s7k / 方法
        :quant (s7l / 一)
        :unit (s7m / 种)
        :ARG1-of (s7n / include-91
            :ARG2 (s7o / 方法
                :quant (s7p / 三)
                :unit (s7q / 种)
                :instrument-of (s7r / 表扬-01
                    :ARG0 (s7s / 朝廷)
                    :ARG1 (s7t / 旌表
                        :mod (s7u / 贞节))
                    :aspect habitual))))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / have-cause-91
    :ARG1 (s8b / 设立-01
        :ARG0 (s8c / 当局
            :mod (s8d / 清代))
        :ARG1 (s8e / 节孝祠)
        :place (s8f / 地
            :mod (s8g / 各)
            :part-of (s8h / country
                :name (s8i / name :op1 "中国")))
        :mod (s8j / 最后)
        :aspect performance)
    :ARG2 (s8k / 达不到-00
        :ARG1 (s8l / 效果
            :mod (s8m / 彰显-01
                :ARG1 (s8n / and
                    :op1 (s8o / 守节)
                    :op2 (s8p / 守孝))))
        :ARG1-of (s8q / have-cause-91
            :ARG2 (s8r / 有限-01
                :ARG0 (s8s / 数目
                    :possessor (s8t / 银两
                        :ARG1-of (s8u / 拨发-01
                            :purpose (s8v / 建-01
                                :ARG1 (s8w / 牌坊)))))
                :aspect state))
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / 实行-01
    :ARG0 (s9b / government-organization
        :name (s9c / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9d / 旌表
        :mod (s9e / 贞节))
    :mod (s9f / 仍)
    :temporal (s9g / 后
        :op1 (s9h / 建立-01
            :ARG1 (s9i / country
                :name (s9j / name :op1 "中华民国"))
            :aspect performance))
    :aspect state)

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 s9a
    :ARG2 (s10b / 冲击-01
        :ARG0 (s10c / 倡议
            :ARG1-of (s10d / 引发-01
                :ARG0 (s10e / 新文化运动)
                :aspect performance)
            :mod (s10f / and
                :op1 (s10g / 解放
                    :mod (s10h / 女性))
                :op2 (s10i / 平等
                    :mod (s10j / 男女))))
        :ARG1 (s10k / 习惯
            :mod (s10l / 风俗)
            :ARG0-of (s10m / 要求-02
                :ARG1 (s10n / 女性)
                :ARG2 (s10o / 恪守-01
                    :ARG0 s10n
                    :ARG1 (s10p / 贞节)
                    :aspect state)
                :aspect state))
        :mod (s10q / 即)
        :temporal (s10r / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 废除-01
    :ARG0 (s11b / government-organization
        :name (s11c / name :op1 "国民政府"))
    :ARG1 (s11d / 旌表
        :mod (s11e / 贞节))
    :temporal (s11f / 后
        :op1 (s11g / 执政-01
            :ARG0 s11b
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / 考查-01
    :ARG0 (s12b / government-organization
        :name (s12c / name :op1 "文物局")
        :part-of (s12d / county
            :name (s12e / name :op1 "衡阳县")
            :part-of (s12f / province
                :name (s12g / name :op1 "湖南省")
                :part-of (s12h / country
                    :name (s12i / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12j / 发现-01
        :ARG0 s12b
        :ARG1 (s12k / 牌坊
            :quant (s12l / 一)
            :unit (s12m / 座)
            :mod (s12n / 最后)
            :mod (s12o / 现存)
            :mod (s12p / 考证-01
                :ARG1 (s12q / 时间)
                :mod (s12r / 可)
                :aspect state)
            :mod (s12s / 贞孝)
            :mod (s12t / 节烈)
            :place (s12u / country
                :name (s12v / name :op1 "中国")))
        :aspect performance)
    :temporal (s12w / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 位于-01
        :ARG0 (s13c / 牌坊
            :quant (s13d / 这)
            :unit (s13e / 座))
        :ARG1 (s13f / human-settlement
            :name (s13g / name :op1 "柳树村")
            :part-of (s13h / human-settlement
                :name (s13i / name :op1 "台源镇")
                :part-of (s13j / 县
                    :mod (s13k / 该))))
        :aspect state)
    :op2 (s13l / 建-01
        :ARG0 (s13m / 村民
            :mod (s13n / 当地))
        :ARG1 s13c
        :affectee (s13o / individual-person
            :name (s13p / name :op1 "廖黄氏")
            :ARG1-of (s13q / identity-91
                :ARG2 (s13r / 寡妇
                    :mod (s13s / 守节))))
        :temporal (s13t / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 放-01
        :ARG1 (s14c / 石匾)
        :ARG2 (s14d / 牌坊)
        :aspect performance)
    :op2 (s14e / 刻-01
        :ARG1 (s14f / 四字
            :mod (s14g / string-entity :value "节励 松筠")
            :ARG1-of (s14h / 题写-01
                :ARG0 (s14i / individual-person
                    :name (s14j / name :op1 "徐世昌")
                    :ARG1-of (s14k / have-org-role-92
                        :ARG2 (s14l / country
                            :name (s14m / name :op1 "中华民国"))
                        :ARG3 (s14n / 总统
                            :mod (s14o / 大)
                            :ord (s14p / ordinal-entity :value 2 :unit (s14q / 任)))))
                :aspect performance))
        :ARG2 (s14r / 石匾
            :mod (s14s / 则))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / but-91
    :ARG1 (s15b / 同-01
        :polarity -
        :ARG0 (s15c / 形式
            :mod (s15d / 建筑))
        :mod (s15e / 略)
        :ARG1-of (s15f / have-cause-91
            :ARG2 (s15g / 地区
                :mod (s15h / 各)))
        :aspect state)
    :ARG2 (s15i / and
        :op1 (s15j / identity-91
            :ARG1 s15c
            :ARG2 (s15k / 形式
                :mod (s15l / 牌楼))
            :mod (s15m / 一般)
            :aspect state)
        :op2 (s15n / identity-91
            :ARG1 (s15o / 少数)
            :ARG2 (s15p / 形式
                :mod (s15q / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / identity-91
        :ARG1 (s16c / 字
            :quant (s16d / 四)
            :mod (s16e / 大)
            :ARG1-of (s16f / 用-00
                :frequency (s16g / 常)
                :aspect habitual)
            :place (s16h / 上面))
        :ARG2 (s16i / and
            :op1 (s16j / string-entity :value "钦 旌 节 孝")
            :op2 (s16k / 等))
        :aspect state)
    :op2 (s16l / or
        :op1 (s16m / 记载-01
            :ARG1 (s16n / and
                :op1 (s16o / 资料)
                :op2 (s16p / 事迹)
                :mod (s16q / 节妇)
                :mod (s16r / 相))
            :ARG2 (s16s / 其下)
            :mod (s16t / 可能)
            :aspect state)
        :op2 (s16u / 附-01
            :ARG1 (s16v / and
                :op1 (s16w / 对联)
                :op2 (s16x / 诗句)
                :mod (s16y / 相关))
            :place (s16z / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17a / 兴建-01
    :ARG1 (s17b / 牌坊
        :mod (s17c / 贞孝节烈))
    :ARG1-of (s17d / have-condition-91
        :ARG2 (s17e / 得到-01
            :ARG0 s17b
            :ARG1 (s17f / 准许-01
                :ARG0 (s17g / 官方)
                :aspect performance)
            :mod (s17h / 必须)
            :aspect performance))
    :aspect process)

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 掌控-01
        :ARG0 (s18c / 官
            :mod (s18d / 地方))
        :ARG1 (s18e / 程序
            :mod (s18f / 建造))
        :aspect state)
    :op2 (s18g / 报告-01
        :ARG0 s18c
        :ARG2 (s18h / 督抚
            :mod (s18i / 直省))
        :temporal (s18j / 后
            :op1 (s18k / 查访-00
                :aspect performance))
        :aspect habitual)
    :op3 (s18l / 上报-00
        :ARG2 (s18m / government-organization
            :name (s18n / name :op1 "礼部"))
        :purpose (s18o / 奏请-00
            :ARG1 (s18p / 旌表))
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 允许-01
        :ARG0 (s19c / 政府)
        :ARG1 (s19d / and
            :op1 (s19e / 人
                :ARG1-of (s19f / 褒扬-01
                    :aspect performance)
                :mod (s19g / 贞节旌表))
            :op2 (s19h / 家属)
            :op3 (s19i / 同乡))
        :ARG2 (s19j / and
            :op1 (s19k / 建-01
                :ARG1 (s19l / 坊)
                :affectee (s19m / thing :refer-person 3rd)
                :aspect process)
            :op2 (s19n / 立-01
                :ARG1 (s19o / 碑)
                :aspect process))
        :temporal (s19p / 时期
            :mod (s19q / government-organization
                :name (s19r / name :op1 "北洋" :op2 "政府")))
        :aspect state)
    :op2 (s19s / 撰-00
        :ARG0 (s19t / 官员
            :mod (s19u / 地方))
        :ARG1 (s19v / 碑文)
        :mod (s19w / 亦)
        :mod (s19x / 会)
        :mod (s19y / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20a / 撰写-01
    :ARG0 (s20b / individual-person
        :name (s20c / name :op1 "黄绶")
        :ARG1-of (s20d / have-org-role-92
            :ARG2 (s20e / government-organization
                :name (s20f / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20g / 检察长)))
    :ARG1 (s20h / 碑文)
    :affectee (s20i / individual-person
        :name (s20j / name :op1 "牛萧福贞")
        :ARG1-of (s20k / identity-91
            :ARG2 (s20l / 寡妇
                :ARG0-of (s20m / 惨死-01
                    :place (s20n / city
                        :name (s20o / name :op1 "成都"))
                    :aspect performance))))
    :temporal (s20p / date-entity
        :era (s20q / 民国)
        :year (s20r / 十三)
        :month (s20s / 十一))
    :ARG2-of (s20t / have-example-91
        :ARG1 s19s)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / exist-91
        :ARG1 (s21c / local-region
            :name (s21d / name :op1 "台金" :op2 "地区"))
        :ARG2 (s21e / 牌坊
            :quant 10
            :unit (s21f / 座)
            :mod (s21g / 至少)
            :mod (s21h / 贞孝)
            :mod (s21i / 节烈))
        :aspect state)
    :op2 (s21j / 列为-01
        :ARG1 (s21k / building
            :name (s21l / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG1-of (s21m / 位于-01
                :ARG1 (s21n / county
                    :name (s21o / name :op1 "金门县"))
                :aspect state)
            :ARG1-of (s21p / include-91
                :ARG2 s21e))
        :ARG2 (s21q / 古迹
            :mod (s21r / 国定))
        :mod (s21s / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / 包括-01
    :ARG0 (s22b / 牌坊
        :mod (s22c / 其他)
        :mod (s22d / 有名)
        :mod (s22e / 贞孝)
        :mod (s22f / 节烈))
    :ARG1 (s22g / and
        :op1 (s22h / building
            :name (s22i / name :op1 "林氏" :op2 "贞孝坊")
            :ARG1-of (s22j / 位于-01
                :ARG1 (s22k / city-district
                    :name (s22l / name :op1 "大甲区")
                    :part-of (s22m / city
                        :name (s22n / name :op1 "台中市")))
                :aspect state))
        :op2 (s22o / building
            :name (s22p / name :op1 "黄氏" :op2 "节孝坊")
            :ARG1-of (s22q / 位于-01
                :ARG1 (s22r / park
                    :name (s22s / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22t / city
                        :name (s22u / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / exist-91
        :ARG1 (s23c / city
            :name (s23d / name :op1 "厦门市")
            :part-of (s23e / province
                :name (s23f / name :op1 "福建省")))
        :ARG2 (s23g / 牌坊
            :quant 11
            :unit (s23h / 座)
            :mod (s23i / 总共)
            :mod (s23j / 贞孝)
            :mod (s23k / 节烈))
        :temporal (s23l / 现在)
        :mod (s23m / 还)
        :aspect state)
    :op2 (s23n / exist-91
        :ARG1 (s23o / province
            :name (s23p / name :op1 "湖南省"))
        :ARG2 (s23q / 牌坊
            :quant 1
            :unit (s23r / 座)
            :mod (s23s / 至少))
        :aspect state)
    :ARG1-of (s23t / have-source-91
        :ARG2 (s23u / 报道-01
            :ARG0 (s23v / newspaper
                :name (s23w / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23x / date-entity :year 2013)
            :aspect performance)))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24b / 社会
        :mod (s24c / 现代))
    :ARG1 (s24d / and
        :op1 (s24e / 束缚-01
            :ARG0 (s24f / 牌坊
                :mod (s24g / 贞节))
            :ARG1 (s24h / 自由
                :possessor (s24i / 女子))
            :aspect state)
        :op2 (s24j / identity-91
            :ARG1 s24f
            :ARG2 (s24k / 糟粕
                :possessor (s24l / 社会
                    :mod (s24m / 封建)))
            :aspect state))
    :mod (s24n / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25a / 认为-01
    :ARG0 (s25b / 学者
        :mod (s25c / 现代))
    :ARG1 (s25d / and
        :op1 (s25e / identity-91
            :ARG1 (s25f / 贞节牌坊)
            :ARG2 (s25g / 工具
                :purpose (s25h / 炫耀-01
                    :ARG0 (s25i / 人家
                        :mod (s25j / 大户)
                        :ARG0-of (s25k / 富有-01
                            :aspect state))
                    :ARG1 (s25l / 地位
                        :mod (s25m / 显赫)
                        :possessor s25i)
                    :aspect habitual))
            :mod (s25n / 其实)
            :aspect state)
        :op2 (s25o / 关怀-01
            :polarity -
            :ARG1 (s25p / 妇女
                :mod (s25q / 守节))
            :mod (s25r / 真正)
            :aspect state))
    :mod (s25s / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1b)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2a)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3l)
               (document-creation-time :overlap s4b)
               (s4b :overlap s4s)
               (document-creation-time :before s5c)
               (s5c :before s5k)
               (s5k :overlap s5s)
               (document-creation-time :before s6a)
               (document-creation-time :before s7b)
               (document-creation-time :before s8b)
               (s8b :after s8k)
               (document-creation-time :before s9h)
               (s9h :before s9a)
               (document-creation-time :before s10b)
               (s9a :before s10b)
               (document-creation-time :before s11g)
               (s11g :before s11a)
               (document-creation-time :before s12w)
               (s12w :contained s12a)
               (s12a :overlap s12j)
               (document-creation-time :before s13l)
               (s13t :contained s13l)
               (document-creation-time :before s13t)
               (document-creation-time :overlap s13b)
               (document-creation-time :before s14b)
               (s14b :before s14e)
               (document-creation-time :overlap s15b)
               (document-creation-time :overlap s15j)
               (document-creation-time :overlap s16b)
               (document-creation-time :overlap s16m)
               (document-creation-time :overlap s17a)
               (document-creation-time :overlap s18b)
               (s18b :before s18g)
               (s18g :before s18l)
               (document-creation-time :before s19b)
               (s19b :overlap s19s)
               (document-creation-time :before s20p)
               (s20p :contained s20a)
               (document-creation-time :overlap s21b)
               (document-creation-time :overlap s21j)
               (document-creation-time :overlap s22a)
               (document-creation-time :before s23x)
               (document-creation-time :overlap s23b)
               (document-creation-time :overlap s23n)
               (document-creation-time :overlap s24a)
               (document-creation-time :overlap s25a))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1i)
            (author :full-affirmative s2a)
            (author :full-affirmative s2f)
            (author :full-affirmative s3b)
            (author :full-affirmative s3g)
            (author :full-affirmative s3l)
            (author :full-affirmative s4b)
            (author :full-negative s4s)
            (author :full-affirmative s4x)
            (author :full-affirmative s5c)
            (author :full-affirmative s5k)
            (author :full-affirmative s5s)
            (author :full-affirmative s6a)
            (author :full-affirmative s7b)
            (author :full-affirmative s7f)
            (author :full-affirmative s7r)
            (author :full-affirmative s8b)
            (author :full-negative s8k)
            (author :full-affirmative s8r)
            (author :full-affirmative s9a)
            (author :full-affirmative s9h)
            (author :full-affirmative s10b)
            (author :full-affirmative s10d)
            (author :full-affirmative s10m)
            (author :full-affirmative s10o)
            (author :full-affirmative s11a)
            (author :full-affirmative s11g)
            (author :full-affirmative s12a)
            (author :full-affirmative s12j)
            (author :full-affirmative s13b)
            (author :full-affirmative s13l)
            (author :full-affirmative s14b)
            (author :full-affirmative s14e)
            (author :full-affirmative s14h)
            (author :full-negative s15b)
            (author :full-affirmative s15j)
            (author :full-affirmative s15n)
            (author :full-affirmative s16b)
            (author :partial-affirmative s16m)
            (author :full-affirmative s16u)
            (author :full-affirmative s17a)
            (author :full-affirmative s17e)
            (author :full-affirmative s18b)
            (author :full-affirmative s18g)
            (author :full-affirmative s18l)
            (author :full-affirmative s19b)
            (author :full-affirmative s19k)
            (author :full-affirmative s19n)
            (author :full-affirmative s19s)
            (author :full-affirmative s20a)
            (author :full-affirmative s20m)
            (author :full-affirmative s21b)
            (author :full-affirmative s21j)
            (author :full-affirmative s22a)
            (author :full-affirmative s23b)
            (author :full-affirmative s23n)
            (author :full-affirmative s23u)
            (author :full-affirmative s24a)
            (author :full-affirmative s24e)
            (author :full-affirmative s24j)
            (author :full-affirmative s25a)
            (author :full-affirmative s25e)
            (author :full-affirmative s25h)
            (author :full-negative s25o))
    :coref ((s1c :same-entity s2b)
            (s2b :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s5t)
            (s5t :same-entity s6b)
            (s6b :same-entity s7g)
            (s7g :same-entity s8w)
            (s12k :same-entity s13c)
            (s9d :same-entity s11d)
            (s11d :same-entity s19g)
            (s7c :same-entity s8c)
            (s9i :same-entity s14l)
            (s12f :same-entity s23o)
            (s18c :same-entity s19t)
            (s5q :same-entity s5z)
            (s21e :subset-of s22b)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1m / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1q / 牌坊
            :quant (s1u / 一种))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1r / 产物
            :mod (s1w / 文化)
            :mod (s1g / 古代
                :mod (s1c / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2r / 产物
        :ARG0-of (s2y / 衍生-01
            :ARG1-of (s2h / have-cause-91
                :ARG2 (s2z / 制度
                    :mod (s2j / 贞节)
                    :mod (s2j2 / 旌表)
                    :possessor (s2s / 社会
                        :mod (s2f / 封建)
                        :mod (s2c / country
                            :name (s2n / name :op1 "中国")))))
            :aspect state))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :purpose (s3b / 表扬-01
                :ARG1 (s3x / 行为
                    :actor (s3w / 女性)
                    :mod (s3d / 守节-00)
                    :mod (s3d2 / 守孝-00))
                :aspect process))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :mod (s3c / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3g / 贞操
                :possessor (s3f / 妇女))
            :op2 (s3y / 孝义))
        :degree (s3v / 非常)
        :temporal (s3t / 时代
            :mod (s3e / 封建))
        :aspect state)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG2 (s4x / 牌坊
            :ARG2-of (s4i / include-91
                :ARG1 (s4a / and
                    :op1 (s4a1 / 贞节)
                    :op2 (s4a2 / 贞寿)
                    :op3 (s4a3 / 贞烈)
                    :op4 (s4a4 / 节孝)
                    :op5 (s4a5 / 节烈)
                    :op6 (s4a6 / 等))))
        :mod (s4y / 亦)
        :mod (s4w / 会)
        :aspect state)
    :ARG2 (s4t / 同-01
        :polarity -
        :ARG0 (s4s / 事迹
            :mod (s4l / 生平)
            :possessor (s4r / 人士
                :quant (s4e / 每个)
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5j / 旌表)
            :mod (s5j2 / 贞节))
        :temporal (s5q / 早于
            :op1 (s5r / 秦代))
        :mod (s5v / 就)
        :mod (s5v2 / 已经)
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5t / 追溯-02
            :ARG0 (s5k / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5m / 贞孝)
                    :mod (s5m2 / 节烈))
                :ARG1-of (s5d / have-degree-91
                    :ARG2 (s5u / 早)
                    :ARG3 (s5w / 最))
                :aspect state)
            :ARG1 (s5x / 明代)
            :mod (s5y / 则)
            :aspect state)
        :op2 (s5g / 得到-01
            :ARG0 s5p
            :ARG1 (s5h / 保证-01
                :mod (s5f / 法制)
                :aspect state)
            :mod (s5l / 亦)
            :temporal (s5n / 年间
                :op1 (s5x2 / 明代))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6t / 明清
        :quant (s6q / 二)
        :unit (s6u / 代))
    :place (s6g / 各地
        :part-of (s6c / country
            :name (s6n / name :op1 "中国")))
    :manner (s6d / 大肆)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7g / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect process)
        :temporal (s7t / 清代)
        :aspect performance)
    :ARG2 (s7o / 一种
        :ARG1-of (s7j / include-91
            :ARG2 (s7f / 方法
                :quant 3
                :unit (s7u / 种)
                :purpose (s7e / 表扬-01
                    :ARG0 (s7c / 朝廷)
                    :ARG1 (s7r / 旌表
                        :mod (s7z / 贞节))
                    :aspect habitual))))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8d / 当局
            :mod (s8t / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8g / 各地
            :part-of (s8c / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8a / 达不到-00
        :ARG0 s8d
        :ARG1 (s8e / 效果
            :mod (s8x / 彰显-00
                :ARG1 (s8y / and
                    :op1 (s8y1 / 守节-00)
                    :op2 (s8y2 / 守孝-00))))
        :ARG1-of (s8h2 / have-cause-91
            :ARG2 (s8l / 有限-01
                :ARG0 (s8u / 数目
                    :possessor (s8i / 银两
                        :purpose (s8b / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect process)))
                :aspect state))
        :aspect state)
    :mod (s8z / 最后))

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9r / 旌表
        :mod (s9m / 贞节))
    :mod (s9y / 仍)
    :temporal (s9h / 后
        :op1 (s9j / 建立-01
            :ARG1 (s9c / country
                :name (s9n2 / name :op1 "中华民国"))
            :aspect performance))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10z / 遭到-01
        :ARG0 (s10x / 习惯
            :mod (s10f / 风俗)
            :ARG0-of (s10q / 要求-02
                :ARG1 (s10w / 女性)
                :ARG2 (s10k / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10m / 贞节)
                    :aspect process)
                :aspect state))
        :ARG1 (s10c / 冲击)
        :ARG1-of (s10h / have-cause-91
            :ARG2 (s10d / 倡议
                :mod (s10a / and
                    :op1 (s10j / 解放
                        :mod (s10w2 / 女性))
                    :op2 (s10p / 平等
                        :mod (s10n / 男女)))
                :ARG1-of (s10y / 引发-01
                    :ARG0 (s10u / 运动
                        :mod (s10v / 新文化))
                    :aspect performance)))
        :mod (s10i / 即)
        :temporal (s10t / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11r / 旌表
        :mod (s11m / 贞节))
    :temporal (s11h / 后
        :op1 (s11z / 执政-01
            :ARG0 s11g
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12g / government-organization
        :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
    :ARG1 (s12p / 牌坊
        :mod (s12m / 贞孝)
        :mod (s12m2 / 节烈)
        :quant (s12q / 一)
        :unit (s12u / 座)
        :ARG1-of (s12d / have-degree-91
            :ARG2 (s12h / 后)
            :ARG3 (s12z / 最))
        :mod (s12x / 现存)
        :mod (s12k / 考证-01
            :ARG1 (s12s / 时间
                :possessor s12p)
            :mod (s12y / 可)
            :aspect state)
        :place (s12c / country
            :name (s12n2 / name :op1 "中国")))
    :manner (s12v / 考查-01
        :ARG0 s12g
        :aspect performance)
    :temporal (s12t / date-entity
        :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13l / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / human-settlement
            :name (s13n / name :op1 "柳树" :op2 "村")
            :part-of (s13t / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (s13g / 该))))
        :aspect state)
    :op2 (s13b / 建-01
        :ARG0 (s13c / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13w / 寡妇
            :ARG0-of (s13s / 守节-00)
            :ARG1-of (s13i / identity-91
                :ARG2 (s13h / individual-person
                    :name (s13n3 / name :op1 "廖黄氏"))))
        :temporal (s13y / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 四字
            :mod (s14e / string-entity
                :value "节励 松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14o / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14d / 总统
                            :mod (s14m / 大)
                            :ord (s14r / ordinal-entity
                                :value 2
                                :unit (s14u / 任)))))
                :aspect performance))
        :ARG2 s14s
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15t / 同-01
        :polarity -
        :ARG0 (s15f / 形式
            :mod (s15j / 建筑))
        :ARG1-of (s15h / have-cause-91
            :ARG2 (s15d / 地区
                :mod (s15g / 各)))
        :degree (s15l / 略有)
        :aspect state)
    :ARG2 (s15a / and
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15p / 形式
                :mod (s15l2 / 牌楼))
            :mod (s15y / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 s15f
            :ARG2 (s15m / 形式
                :mod (s15n / 墓碑))
            :mod (s15s / 少数)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :mod (s16c / 常用)
            :place (s16u / 上面))
        :ARG2 (s16e / string-entity
            :value "钦 旌 节 孝"
            :mod (s16g / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16s / 资料
                :mod (s16t / 事迹)
                :mod (s16f / 节妇))
            :ARG2 (s16x / 其下)
            :mod (s16k / 可能)
            :aspect state)
        :op2 (s16h / 附-00
            :ARG1 (s16r / 诗句
                :mod (s16d2 / 对联)
                :mod (s16w / 相关))
            :place (s16l / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17x / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17m / 贞孝节烈))
        :mod (s17c / 才能)
        :aspect process)
    :ARG2 (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17z / 准许-00
            :ARG0 (s17g / 官方))
        :mod (s17b / 必须)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18d / 地方))
        :ARG1 (s18p / 程序
            :mod (s18j / 建造-00))
        :aspect habitual)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18t / 督抚
            :mod (s18s / 直省))
        :temporal (s18h / 后
            :op1 (s18f / 查访-00
                :aspect performance))
        :aspect habitual)
    :op3 (s18z / 奏请-00
        :ARG0 s18g
        :ARG1 (s18r / 旌表)
        :temporal (s18u / 上报-00
            :ARG2 (s18l / government-organization
                :name (s18n / name :op1 "礼部"))
            :aspect habitual)
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / government-organization
            :name (s19n / name :op1 "北洋" :op2 "政府"))
        :ARG1 (s19e / and
            :op1 (s19r / 人
                :ARG1-of (s19w / 褒扬-00)
                :mod (s19z / 旌表
                    :mod (s19m / 贞节)))
            :op2 (s19j / 家属)
            :op3 (s19t / 同乡))
        :ARG2 (s19b / and
            :op1 (s19c / 建-01
                :ARG0 s19e
                :ARG1 (s19f / 坊)
                :affectee s19r
                :aspect process)
            :op2 (s19l / 立-00
                :ARG0 s19e
                :ARG1 (s19p / 碑)
                :aspect process))
        :temporal (s19h / 时期
            :op1 s19g)
        :aspect state)
    :op2 (s19x / 撰-00
        :ARG0 (s19o / 官员
            :mod (s19d / 地方))
        :ARG1 (s19q / 碑文)
        :mod (s19i / 亦)
        :mod (s19k / 会)
        :mod (s19v / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20x / 撰写-01
    :ARG0 (s20h / individual-person
        :name (s20n / name :op1 "黄绶")
        :ARG1-of (s20o / have-org-role-92
            :ARG2 (s20g / government-organization
                :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
            :ARG3 (s20j / 检察长)))
    :ARG1 (s20b / 碑文)
    :affectee (s20w / individual-person
        :name (s20n3 / name :op1 "牛萧福贞")
        :ARG1-of (s20i / identity-91
            :ARG2 (s20d / 寡妇
                :ARG0-of (s20s / 惨死-00
                    :place (s20c / city
                        :name (s20n4 / name :op1 "成都"))))))
    :temporal (s20t / date-entity
        :era (s20e / 民国)
        :year (s20y / 十三)
        :month (s20m / 十一))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21r / local-region
            :name (s21n / name :op1 "台金" :op2 "地区"))
        :ARG2 (s21p / 牌坊
            :quant 10
            :unit (s21u / 座)
            :mod (s21z / 至少)
            :mod (s21m / 贞孝)
            :mod (s21m2 / 节烈))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21j / building
            :name (s21n2 / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG1-of (s21i / include-91
                :ARG2 s21p)
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21k / county
                    :name (s21n3 / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21g / 古迹
            :mod (s21d / 国定))
        :mod (s21y / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 牌坊
    :mod (s22o / 其他)
    :mod (s22y / 有名)
    :mod (s22m / 贞孝)
    :mod (s22m2 / 节烈)
    :ARG0-of (s22i / 包括-01
        :ARG1 (s22a / and
            :op1 (s22x / building
                :name (s22n / name :op1 "林氏" :op2 "贞孝坊")
                :ARG0-of (s22w / 位于-01
                    :ARG1 (s22d / city-district
                        :name (s22n2 / name :op1 "大甲区")
                        :part-of (s22c / city
                            :name (s22n3 / name :op1 "台中市")))
                    :aspect state))
            :op2 (s22z / building
                :name (s22n4 / name :op1 "黄氏" :op2 "节孝坊")
                :ARG0-of (s22v / 位于-01
                    :ARG1 (s22k / park
                        :name (s22n5 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :part-of (s22t / city
                            :name (s22n6 / name :op1 "台北市")))
                    :aspect state)))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23e / exist-91
        :ARG1 (s23c / city
            :name (s23n / name :op1 "厦门市")
            :part-of (s23f / province
                :name (s23n2 / name :op1 "福建省")))
        :ARG2 (s23p / 牌坊
            :quant 11
            :unit (s23u / 座)
            :mod (s23z / 总共)
            :mod (s23m / 贞孝)
            :mod (s23m2 / 节烈))
        :temporal (s23t / 现在)
        :mod (s23h / 还)
        :aspect state)
    :op2 (s23e2 / exist-91
        :ARG1 (s23g / province
            :name (s23n3 / name :op1 "湖南省"))
        :ARG2 (s23p2 / 牌坊
            :quant 1
            :unit (s23u2 / 座)
            :mod (s23z2 / 至少))
        :aspect state)
    :ARG1-of (s23s / have-source-91
        :ARG2 (s23b / 报道-01
            :ARG0 (s23w / newspaper
                :name (s23n4 / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity
                :year 2013)
            :aspect performance)))

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24x / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24m / 贞节))
            :ARG1 (s24z / 自由
                :possessor (s24n / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor (s24f / 社会
                    :mod (s24g / 封建)))
            :aspect state))
    :mod (s24y / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25t / 工具
                :purpose (s25s / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25d / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25z / 地位
                        :mod (s25k / 显赫)
                        :possessor s25h)
                    :aspect habitual))
            :mod (s25q / 其实)
            :aspect state)
        :op2 (s25g / 关怀-01
            :polarity -
            :ARG0 s25h
            :ARG1 (s25w / 妇女
                :ARG0-of (s25v / 守节-00))
            :mod (s25y / 真正)
            :aspect state))
    :mod (s25e / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s4q)
               (document-creation-time :before s5e)
               (s5e :before s5t)
               (s5t :overlap s5g)
               (document-creation-time :before s6x)
               (document-creation-time :before s7b)
               (document-creation-time :before s8s)
               (s8a :before s8s)
               (document-creation-time :before s9s)
               (s9j :before s9s)
               (document-creation-time :before s10z)
               (document-creation-time :before s11f)
               (s11z :before s11f)
               (document-creation-time :before s12t)
               (s12t :contained s12f)
               (document-creation-time :before s13b)
               (s13y :contained s13b)
               (document-creation-time :overlap s13l)
               (document-creation-time :overlap s14f)
               (s14f :overlap s14k)
               (document-creation-time :overlap s15t)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s17d)
               (s17d :before s17x)
               (document-creation-time :before s18k)
               (s18k :before s18b)
               (s18b :before s18z)
               (document-creation-time :before s19y)
               (s19y :overlap s19x)
               (document-creation-time :before s20t)
               (s20t :contained s20x)
               (document-creation-time :overlap s21e)
               (document-creation-time :overlap s21l)
               (document-creation-time :overlap s22i)
               (document-creation-time :before s23d)
               (s23d :contained s23b)
               (document-creation-time :overlap s23e)
               (document-creation-time :overlap s23e2)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s25r)
               (document-creation-time :overlap s25g))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2y)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3b)
            (author :full-affirmative s4q)
            (author :full-negative s4t)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7e)
            (author :full-affirmative s8s)
            (author :full-negative s8a)
            (author :full-affirmative s8l)
            (author :full-affirmative s9s)
            (author :full-affirmative s9j)
            (author :full-affirmative s10z)
            (author :full-affirmative s10q)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12f)
            (author :full-affirmative s12v)
            (author :neutral-affirmative s12k)
            (author :full-affirmative s13l)
            (author :full-affirmative s13b)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-negative s15t)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16h)
            (author :full-affirmative s17d)
            (author :full-affirmative s17x)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18z)
            (author :full-affirmative s19y)
            (author :full-affirmative s19c)
            (author :full-affirmative s19l)
            (author :full-affirmative s19x)
            (author :full-affirmative s20x)
            (author :full-affirmative s21e)
            (author :full-affirmative s21l)
            (author :full-affirmative s22i)
            (author :full-affirmative s23e)
            (author :full-affirmative s23e2)
            (author :full-affirmative s23b)
            (author :full-affirmative s24r)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-negative s25g)
            (author :full-affirmative s25s))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s1c :same-entity s2c)
            (s2c :same-entity s3c)
            (s3c :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s12c)
            (s12p :same-entity s13p)
            (s9g :same-entity s19g)
            (s5x :same-entity s5x2)
            (s5r :same-entity s9c)
            (s9r :same-entity s11r)
            (s7r :same-entity s9r)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; 产物 :mod 古代; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 社会 :part 制度; have-cause-91 :ARG1 衍生-01; have-cause-91; have-cause-91 :ARG2 制度; 衍生-01 :aspect state; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :mod 守节; 行为 :mod 守孝; 行为 :actor 女性; 表扬-01 :aspect state; identity-91 :aspect state; have-cause-91 :ARG2 看重-01; 社会 :mod country; 贞操 :possessor 妇女; 看重-01 :temporal 时代
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00 ... (9 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 and; and :op1 牌坊; 牌坊 :mod 贞节; and :op2 牌坊; 牌坊; 牌坊 :mod 贞寿; and :op3 牌坊; 牌坊; 牌坊 :mod 贞烈; and :op4 牌坊; 牌坊 ... (19 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早 ... (12 more)
  you have, the gold does not: and; and :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod 最早; 最早 ... (22 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :place 各地; 各地; 各地 :part country
  you have, the gold does not: 兴建-01 :place 地; 地; 地 :mod 各; 各; country :part 地
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (5 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 拨发-01 :temporal 清代; 拨发-01 :aspect habitual; identity-91 :ARG2 方法; 方法 :quant 一; 一; 方法 :unit 种 ... (12 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; 设立-01 :place country; country :quant 各; country :unit 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 建-01 :aspect process; 拨发-01 :aspect performance; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01; 达到-01 :ARG1 效果 ... (4 more)
  you have, the gold does not: 当局 :mod 清代; 设立-01 :place 地; 地 :mod 各; country :part 地; 设立-01 :mod 最后; have-cause-91 :ARG2 达不到-00; 达不到-00; 达不到-00 :ARG1 效果; 效果 :mod 彰显-01; have-cause-91 :ARG1 达不到-00; have-cause-91; have-cause-91 :ARG2 有限-01; 数目 :possessor 银两; 达不到-00 :aspect state
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect state
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91 :ARG2 遭到-01; 遭到-01; 遭到-01 :ARG0 习惯; 习惯 :mod 要求-02; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 引发-01 :ARG0 运动; 运动; 运动 :mod 新文化 ... (13 more)
  you have, the gold does not: but-91 :ARG1 s9a; but-91 :ARG2 冲击-01; 冲击-01 :ARG0 倡议; 倡议; 引发-01 :ARG1 倡议; 引发-01 :ARG0 新文化运动; 新文化运动; 倡议 :mod and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女 ... (6 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod and; and; and :op1 现存-01; 现存-01 ... (6 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 government-organization; name :op1 "文物局"; county :part government-organization; county; county :name name; name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province ... (22 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (4 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源镇"; 县 :part human-settlement; 县; 县 :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊 ... (7 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二 ... (4 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; 四字 :mod string-entity; string-entity; string-entity :value "节励 松筠"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 country; have-org-role-92 :ARG3 总统; 总统 :mod 大; 大 ... (7 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 同-01 :mod 略; 略; have-cause-91 :ARG1 同-01; have-cause-91; have-cause-91 :ARG2 地区; 地区 :mod 各; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and :op2 identity-91
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01 ... (17 more)
  you have, the gold does not: and :op1 identity-91; 用-00 :ARG1 字; 用-00; 用-00 :frequency 常; 常; 用-00 :aspect habitual; 字 :place 上面; identity-91 :ARG2 and; and :op1 string-entity; string-entity; string-entity :value "钦 旌 节 孝"; and :op2 等; 等; and :op2 or ... (20 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: have-condition-91 :ARG1 兴建-01; have-condition-91; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization ... (5 more)
  you have, the gold does not: consecutive :op1 掌控-01; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :aspect performance; 报告-01 :aspect habitual; consecutive :op3 上报-00; 上报-00; 上报-00 :ARG2 government-organization; 上报-00 :purpose 奏请-00; 上报-00 :aspect habitual
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (13 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 贞节旌表; 贞节旌表; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG1 坊; 坊; 建-01 :affectee thing; thing; thing :refer-person 3rd; 建-01 :aspect process; and :op2 立-01; 立-01 :ARG1 碑 ... (11 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; individual-person :mod 寡妇; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国 ... (2 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 寡妇; 惨死-01 :ARG0 寡妇; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal date-entity; date-entity ... (4 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊; name :op1 "金门"
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG1 building; name; name :op1 "金门县" ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (8 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG1 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (9 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (8 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; and :op2 exist-91; exist-91; exist-91 :ARG1 province; exist-91 :ARG2 牌坊; exist-91 :aspect state ... (9 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 人家 :mod 富有; 富有; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 富有-01 :ARG0 人家; 富有-01; 富有-01 :aspect state; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative identity-91(s7)); (牌坊(s1) :same-entity 牌坊(s7)) ... (114 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (区分-02(s4) :overlap 同-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-negative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :before 追溯-02(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (明代(s5) :same-entity 年间(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (设立-01(s8) :after 达不到-00(s8)); (author :full-negative 达不到-00(s8)); (牌坊(s7) :same-entity 牌坊(s8)); (当局(s7) :same-entity 当局(s8)); (document-creation-time :before 建立-01(s9)); (建立-01(s9) :before 实行-01(s9)); (实行-01(s9) :before 冲击-01(s10)) ... (42 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 牌坊 :unit 种; 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant 一种; 一种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :mod 古代; 古代 :mod country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :place country
  you have, the gold does not: 衍生-01 :ARG0 产物; 衍生-01; have-cause-91 :ARG1 衍生-01; have-cause-91; have-cause-91 :ARG2 制度; 制度 :mod 贞节; 制度 :possessor 社会; 社会 :mod country; 衍生-01 :aspect state; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 行为 :mod and; and; and :op1 守节; 守节; and :op2 守孝; 守孝; 表扬-01 :ARG2 女性 ... (1 more)
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 行为 :actor 女性; 行为 :mod 守节-00; 守节-00; 行为 :mod 守孝-00; 守孝-00; 表扬-01 :aspect process; identity-91 :mod 则; 则; identity-91 :aspect state ... (5 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个 ... (4 more)
  you have, the gold does not: have-cause-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; include-91 :ARG2 牌坊; include-91; include-91 :ARG1 and; and :op6 等; 等; 区分-02 :mod 亦; 区分-02 :mod 会; 会; 区分-02 :aspect state; have-cause-91 :ARG2 同-01 ... (9 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (11 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊 ... (23 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 各地 :part country; 兴建-01 :aspect performance
  you have, the gold does not: country :part 各地; 兴建-01 :aspect activity
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三" ... (2 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; include-91 :ARG1 一种; include-91; include-91 :ARG2 方法; 方法 :quant 3 ... (4 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 拨发-01 :ARG1 银两; 拨发-01; 拨发-01 :purpose 建-01; 拨发-01 :aspect performance ... (14 more)
  you have, the gold does not: 当局 :mod 清代; 设立-01 :place 各地; 各地; country :part 各地; have-cause-91 :ARG2 达不到-00; 达不到-00; 达不到-00 :ARG0 当局; 达不到-00 :ARG1 效果; 效果 :mod 彰显-00; 彰显-00; 彰显-00 :ARG1 and; and :op1 守节-00; 守节-00; and :op2 守孝-00 ... (8 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 冲击-01; 冲击-01 :ARG1 习惯; 冲击-01 :aspect performance; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01 ... (9 more)
  you have, the gold does not: 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 恪守-01 :aspect process; 要求-02 :aspect state; 遭到-01 :ARG1 冲击; 冲击; have-cause-91 :ARG1 遭到-01; have-cause-91; have-cause-91 :ARG2 倡议; 倡议; 倡议 :mod and; and :op1 解放; 解放; 解放 :mod 女性 ... (7 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod 最后; 最后; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国 ... (5 more)
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; have-degree-91 :ARG1 牌坊; have-degree-91; have-degree-91 :ARG2 后; 后; have-degree-91 :ARG3 最; 最; 牌坊 :mod 现存; 现存; 牌坊 :mod 考证-01; 时间 :possessor 牌坊 ... (14 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (7 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement; 县; 县 :mod 该 ... (12 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二 ... (6 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; 四字 :mod string-entity; string-entity; string-entity :value "节励 松筠"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 country; have-org-role-92 :ARG3 总统; 总统 :mod 大; 大 ... (6 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :mod 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 同-01; have-cause-91 :ARG1 同-01; have-cause-91; have-cause-91 :ARG2 地区; 地区 :mod 各; 同-01 :degree 略有; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and :op2 identity-91; identity-91 :ARG1 形式 ... (1 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (21 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; 字 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦 旌 节 孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 资料; 资料 :mod 事迹 ... (12 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 得到-01 :aspect performance; 准许-01 :aspect performance; 兴建-01 :aspect performance
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; 兴建-01 :aspect process; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 得到-01 :ARG1 准许-00; 准许-00; 准许-00 :ARG0 官方; 官方; 得到-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; 报告-01 :aspect performance ... (8 more)
  you have, the gold does not: consecutive :op1 掌控-01; 程序 :mod 建造-00; 建造-00; 掌控-01 :aspect habitual; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :aspect performance; 报告-01 :aspect habitual; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :temporal 上报-00; 上报-00 ... (3 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG0 政府; 政府; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 褒扬-01 :aspect performance; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state ... (16 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :ARG0 government-organization; 褒扬-00 :ARG1 人; 褒扬-00; 人 :mod 旌表; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :affectee 人; 建-01 :aspect process; and :op2 立-00 ... (14 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :mod 寡妇 ... (5 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 寡妇; 惨死-00 :ARG0 寡妇; 惨死-00; 惨死-00 :place city; 撰写-01 :temporal date-entity; date-entity ... (3 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; include-91 :ARG1 building; include-91; include-91 :ARG2 牌坊 ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (8 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (9 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (8 more)
  you have, the gold does not: and; and :op1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; and :op2 exist-91; exist-91; exist-91 :ARG1 province; exist-91 :ARG2 牌坊; exist-91 :aspect state ... (9 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 守节-00 :ARG0 妇女; 守节-00; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (author :full-affirmative identity-91(s7)); (牌坊(s1) :same-entity 牌坊(s7)) ... (114 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (document-creation-time :overlap identity-91(s3)); (author :full-affirmative identity-91(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (document-creation-time :overlap 区分-02(s4)); (author :full-affirmative 区分-02(s4)); (author :full-negative 同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (存在-01(s5) :before 追溯-02(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (明代(s5) :same-entity 明代(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (country(s3) :same-entity country(s6)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (达不到-00(s8) :before 设立-01(s8)); (author :full-negative 达不到-00(s8)); (牌坊(s7) :same-entity 牌坊(s8)); (country(s6) :same-entity country(s8)); (建立-01(s9) :before 实行-01(s9)); (秦代(s5) :same-entity country(s9)); (旌表(s7) :same-entity 旌表(s9)) ... (39 more)

## Practice document 12 (zh-t0003)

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
            :mod (s1m / 收费)
            :mod (s1k / country
                :name (s1n2 / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :duration (s1d / 时段
            :quant (s1q / 大部分))
        :aspect habitual)
    :op3 (s1s / 设-01
        :ARG0 s1c
        :ARG1 (s1e / 时段
            :mod (s1j / 节目
                :medium (s1g / and
                    :op1 (s1l2 / language
                        :name (s1n4 / name :op1 "韩语"))
                    :op2 (s1l3 / language
                        :name (s1n5 / name :op1 "越南语")))))
        :aspect habitual))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2s / 股东
            :ARG2-of (s2o / have-org-role-92
                :ARG1 (s2t / 台
                    :mod (s2m / 该)))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2d / 大)
                :ARG3 (s2e / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2z / 子公司
                    :possessor (s2g / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2p / 设-01
        :ARG1 (s2h2 / 总部
            :possessor s2c)
        :ARG3 (s2l / city
            :name (s2n3 / name :op1 "列治文")
            :part-of (s2r / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2v / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2q / 设有-01
        :ARG0 s2c
        :ARG1 (s2f / 分部)
        :ARG2 (s2y / city
            :name (s2n6 / name :op1 "列治文山")
            :part-of (s2r2 / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2v2 / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 设有-01
        :ARG0 (s3t / 台
            :mod (s3x / 该))
        :ARG1 (s3c / 频道
            :quant 2
            :unit (s3u / 条))
        :temporal (s3y / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3c
        :ARG2 (s3d / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :ARG1-of (s3h / identity-91
                    :ARG2 (s3o / 台
                        :ord (s3r1 / ordinal-entity :value 1)))
                :ARG1-of (s3p / 播放-01
                    :medium (s3b1 / 标清)
                    :aspect habitual))
            :op2 (s3g / broadcast-program
                :name (s3n / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG1-of (s3p2 / 播放-01
                    :medium (s3b2 / 高清)
                    :aspect habitual)))
        :mod (s3f / 分别)
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 (s3q / 前者)
        :place (s3w / 全国)
        :medium (s3e / and
            :op1 (s3e1 / 电视
                :mod (s3e2 / 有线))
            :op2 (s3e3 / 电视
                :mod (s3e4 / 宽带))
            :op3 (s3e5 / 电视
                :mod (s3e6 / 卫星)))
        :mod (s3k / 可)
        :aspect habitual)
    :op4 (s3v / 播放-01
        :ARG1 (s3q2 / 后者)
        :temporal (s3j / 初期
            :op1 (s3l / 启-01
                :ARG1 (s3l2 / 播-01
                    :aspect process)
                :aspect process))
        :medium (s3sy / 系统
            :mod (s3dt / 电视
                :mod (s3kd / 宽带))
            :possessor (s3bell / company
                :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :mod (s3ze / 则)
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 同-01
        :polarity -
        :ARG0 (s4e / and
            :op1 (s4c2 / 频道
                :quant 2
                :unit (s4u / 条)
                :possessor (s4w / company
                    :name (s4n / name :op1 "城市" :op2 "电视")))
            :op2 (s4c1 / 频道
                :mod (s4z / 主)
                :possessor (s4x / company
                    :name (s4n2 / name :op1 "新" :op2 "时代" :op3 "电视")
                    :ARG1-of (s4i / identity-91
                        :ARG2 (s4j / 姊妹台
                            :possessor s4w)))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4w
        :ARG1 s4c2
        :place (s4q / 全国)
        :medium (s4h / 讯号
            :mod (s4t / 同一))
        :manner (s4g / 各自)
        :aspect habitual)
    :op3 (s4s / 设-01
        :polarity -
        :ARG0 s4w
        :ARG1 (s4o / and
            :op1 (s4v1 / 版
                :mod (s4k1 / 加东))
            :op2 (s4v2 / 版
                :mod (s4k2 / 加西)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5v / city
            :name (s5n3 / name :op1 "温哥华")))
    :mod (s5k / 可)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 台
            :mod (s6m / 该))
        :aspect performance)
    :op2 (s6f / 发放-01
        :ARG0 (s6g / government-organization
            :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
            :ARG1-of (s6i / identity-91
                :ARG2 (s6g2 / government-organization
                    :name (s6n3 / name :op1 "CRTC"))))
        :ARG1 (s6l / 牌照
            :mod (s6z / 地区性)
            :mod (s6d1 / 电视
                :mod (s6s / 收费)))
        :ARG2 s6t
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6b / 播-01
            :aspect performance)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 广播范围
            :possessor (s7w / company
                :name (s7n / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7v / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7w
        :ARG1 (s7g / 社群
            :mod (s7z / 族裔
                :mod (s7m / 少数))
            :place (s7p / 省内))
        :medium (s7y / 语言
            :ARG2-of (s7i / include-91
                :ARG1 (s7o / and
                    :op1 (s7l1 / language
                        :name (s7n3 / name :op1 "粤语"))
                    :op2 (s7l2 / language
                        :name (s7n4 / name :op1 "国语"))
                    :op3 (s7l3 / language
                        :name (s7n5 / name :op1 "旁遮普语"))
                    :op4 (s7e / 等))))
        :aspect habitual)
    :op3 (s7h / 设-01
        :ARG1 (s7q / 总部
            :possessor s7w)
        :ARG3 (s7d / road
            :name (s7n6 / name :op1 "市甘比街")
            :part-of (s7c / city
                :name (s7n7 / name :op1 "温哥华")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01
        :polarity -
        :ARG1 (s8t / 台
            :mod (s8m / 该))
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8g / 广告)
            :aspect process)
        :temporal (s8d / 当年)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8f / 收费
            :mod (s8h / 户
                :mod (s8z / 定义)))
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8x / 限制
            :mod (s8c / 此))
        :temporal (s8y / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9w / company
            :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9q / 全国性)
            :mod (s9d1 / 电视
                :mod (s9s / 收费)
                :medium (s9g / language
                    :name (s9n2 / name :op1 "中文"))))
        :ARG2 (s9c / government-organization
            :name (s9n3 / name :op1 "CRTC"))
        :temporal (s9d / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批-01
        :ARG0 (s9j / 当局)
        :ARG1 (s9y / 予-01
            :ARG1 (s9l2 / 牌照
                :mod (s9t / 此))
            :ARG2 (s9m / company
                :name (s9n4 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9m2 / company
                        :name (s9n5 / name :op1 "「" :op2 "中文" :op3 "电视" :op4 "」")))
                :ARG1-of (s9f / 创办-01
                    :ARG0 (s9z / individual-person
                        :name (s9n6 / name :op1 "章建国")
                        :ARG1-of (s9r / have-rel-role-92
                            :ARG2 (s9z2 / individual-person
                                :name (s9n7 / name :op1 "章小蕙"))
                            :ARG3 (s9v / 父)))
                    :place (s9o / city
                        :name (s9n8 / name :op1 "多伦多"))
                    :aspect performance))
            :aspect performance)
        :temporal (s9e / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10j / 加入-02
        :ARG0 (s10d / 当局)
        :ARG1 (s10k / 条款
            :ARG0-of (s10l / 限制-01
                :ARG1 (s10t / 台
                    :mod (s10m / 该))
                :ARG2 (s10f / 落地-00
                    :polarity -
                    :ARG0 s10t
                    :place (s10v / province
                        :name (s10n / name :op1 "卑诗省"))
                    :temporal (s10w / 内
                        :op1 (s10q / temporal-quantity
                            :quant 2
                            :unit (s10u / 年)
                            :mod (s10b / 后
                                :op1 (s10x / 启-01
                                    :ARG1 (s10x2 / 播-01
                                        :aspect process)
                                    :aspect process))))
                    :mod (s10c / 能)
                    :aspect process)
                :ARG2-of (s10r / have-reason-91
                    :ARG1 (s10y / 维持-01
                        :ARG0 (s10w2 / company
                            :name (s10n2 / name :op1 "世界" :op2 "电视"))
                        :ARG1 (s10z / 地位
                            :possessor s10w2
                            :mod (s10e / 电视台
                                :mod (s10o / 唯一)
                                :medium (s10g / language
                                    :name (s10n3 / name :op1 "中文"))
                                :place (s10p / 省内)))
                        :aspect process))
                :aspect state))
        :ARG2 (s10i / 牌照
            :possessor (s10m2 / company
                :name (s10n4 / name :op1 "中文" :op2 "电视")))
        :aspect performance)
    :ARG2 (s10a / and
        :op1 (s10s / 处于-00
            :ARG0 (s10y2 / 广播业
                :mod (s10c2 / company
                    :name (s10n5 / name :op1 "加拿大" :op2 "中文" :op3 "电视")))
            :ARG1 (s10j2 / 阶段
                :mod (s10q2 / 起步))
            :temporal (s10d2 / 当年)
            :aspect state)
        :op2 (s10rn / 认为-01
            :ARG0 s10d
            :ARG1 (s10sp / 支持-01
                :ARG0 (s10dq / local-region
                    :name (s10n6 / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10tv / 电视台
                    :quant 2
                    :unit (s10u2 / 间)
                    :medium (s10g2 / language
                        :name (s10n7 / name :op1 "中文"))
                    :ARG0-of (s10jz / 竞争-01
                        :mod (s10xh / 相互)
                        :aspect state))
                :mod (s10nd / 难以)
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 宣布-01
        :ARG0 (s11g / and
            :op1 (s11c / company
                :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
                :possessor (s11p / individual-person
                    :name (s11n2 / name :op1 "冯永发")
                    :ARG1-of (s11i / identity-91
                        :ARG2 (s11b / 商人
                            :mod (s11h / 华裔)
                            :place (s11v / city
                                :name (s11n3 / name :op1 "温哥华")))))
                :mod (s11q / 旗下))
            :op2 (s11t / company
                :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
        :ARG1 (s11z / 斥资-01
            :ARG0 s11g
            :ARG1 (s11s / 收购-01
                :ARG0 s11g
                :ARG1 (s11r / 资产
                    :possessor (s11m / company
                        :name (s11n5 / name :op1 "中文" :op2 "电视")))
                :aspect process)
            :ARG2 (s11e / monetary-quantity
                :quant (s11w / 万 :quant 925)
                :unit (s11u / 加元))
            :aspect process)
        :temporal (s11y / date-entity :year 1992)
        :aspect performance)
    :op2 (s11x / 收购-01
        :ARG0 s11g
        :ARG1 (s11k / company
            :name (s11n6 / name :op1 "国泰" :op2 "电视"))
        :extent (s11f / monetary-quantity
            :quant (s11w2 / 万 :quant 380)
            :unit (s11u2 / 元))
        :temporal (s11o / 同时)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12p / 批准-01
        :ARG0 (s12g / government-organization
            :name (s12n / name :op1 "CRTC"))
        :ARG1 (s12d / 交易
            :quant 2
            :unit (s12u / 项))
        :temporal (s12a / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :mod (s12f / 分别)
        :aspect performance)
    :op2 (s12e / and
        :op1 (s12r1 / 改组-01
            :ARG1 (s12l1 / 牌照
                :mod (s12z1 / 地区性)
                :mod (s12t1 / 电视)
                :ARG0-of (s12s1 / 属-02
                    :ARG1 (s12k / company
                        :name (s12n2 / name :op1 "国泰" :op2 "电视"))
                    :mod (s12o1 / 原)))
            :end-state (s12c1 / company
                :name (s12n3 / name :op1 "城市" :op2 "电视"))
            :temporal (s12x / 随后)
            :mod (s12y / 亦)
            :aspect performance)
        :op2 (s12r2 / 改组-01
            :ARG1 (s12l2 / 牌照
                :mod (s12z2 / 全国性)
                :mod (s12t2 / 电视)
                :ARG0-of (s12s2 / 属-02
                    :ARG1 (s12m / company
                        :name (s12n4 / name :op1 "中文" :op2 "电视"))
                    :mod (s12o2 / 原)))
            :end-state (s12c2 / company
                :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13l / 限于-01
            :ARG0 (s13g / 广播-01
                :ARG0 (s13c / company
                    :name (s13n / name :op1 "城市" :op2 "电视"))
                :aspect habitual)
            :ARG1 (s13y / 以内
                :op1 (s13v / province
                    :name (s13n2 / name :op1 "卑诗省")))
            :temporal (s13h / 后
                :op1 (s13r / 改组-01
                    :aspect performance))
            :mod (s13j / 继续)
            :aspect state)
        :op2 (s13i / identity-91
            :ARG1 (s13u / 语言
                :ARG1-of (s13s / 服务-01
                    :mod (s13z / 主要)
                    :aspect habitual))
            :ARG2 (s13o / and
                :op1 (s13l1 / language
                    :name (s13n3 / name :op1 "粤语"))
                :op2 (s13l2 / language
                    :name (s13n4 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13k / 开始-01
            :ARG1 (s13p / 播放-01
                :ARG0 s13c
                :ARG1 (s13m / 节目
                    :possessor (s13t / company
                        :name (s13n5 / name :op1 "亚洲" :op2 "电视")))
                :aspect process)
            :aspect performance))
    :ARG2 (s13e / 制作-01
        :ARG0 s13c
        :ARG1 (s13d / 节目
            :quant (s13q / 一些)
            :mod (s13w / 本地))
        :mod (s13x / 也)
        :mod (s13f / 会)
        :aspect process))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14c / company
        :name (s14n / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14c
        :ARG1 (s14t / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14d / 发展-05
            :ARG1 (s14x / company
                :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :manner (s14j / 集中)
            :aspect process)
        :aspect process)
    :temporal (s14y / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15c / company
        :name (s15n / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15t / 转型-01
            :ARG0 (s15z / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15y / 台
                :mod (s15d / 电视
                    :mod (s15e / 有线)))
            :end-state (s15f / 频道
                :mod (s15g / 广播
                    :mod (s15h / 地面)))
            :aspect process)
        :op2 (s15j / 加入-02
            :ARG1 (s15k / 电视节目
                :mod (s15l / 语言
                    :quant 11
                    :unit (s15u / 种)))
            :aspect process))
    :temporal (s15w / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG2 (s16a / and
        :op1 (s16c / 改变-01
            :ARG0 (s16x / company
                :name (s16n / name :op1 "新" :op2 "时代"))
            :ARG1 (s16i / 初衷)
            :temporal (s16h / 后来)
            :aspect performance)
        :op2 (s16s / 表示-01
            :ARG0 s16x
            :ARG1 (s16w / 无意-01
                :ARG0 s16x
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16x
                    :ARG1 (s16l / 牌照
                        :possessor (s16t / company
                            :name (s16n2 / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16g / 听证会
                :mod (s16r / government-organization
                    :name (s16n3 / name :op1 "CRTC")))
            :aspect performance)
        :op3 (s16d / have-reason-91
            :ARG1 (s16p / 告吹-01
                :ARG0 (s16j / 计划)
                :aspect performance)
            :ARG2 s16s)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17g / 改革-01
            :ARG0 (s17c / company
                :name (s17n / name :op1 "城市" :op2 "电视"))
            :mod (s17z / 再度)
            :aspect performance)
        :op2 (s17t / 转型-01
            :ARG0 s17c
            :end-state (s17p / 频道
                :quant 1
                :unit (s17u / 个)
                :mod (s17q / 全)
                :mod (s17l / language
                    :name (s17n2 / name :op1 "普通话")))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17y / 转移-01
            :ARG1 (s17o / 对象)
            :source (s17m / 移民
                :mod (s17x / 香港)
                :ARG0-of (s17j / 讲-01
                    :ARG1 (s17l2 / language
                        :name (s17n3 / name :op1 "粤语"))
                    :aspect state))
            :end-state (s17e / and
                :op1 (s17m1 / 移民
                    :mod (s17k1 / country
                        :name (s17n4 / name :op1 "中国"))
                    :ARG0-of (s17j2 / 讲-01
                        :ARG1 (s17l3 / language
                            :name (s17n5 / name :op1 "普通话"))
                        :aspect state))
                :op2 (s17m2 / 移民
                    :mod (s17k2 / country-region
                        :name (s17n6 / name :op1 "台湾"))
                    :ARG0-of (s17j3 / 讲-01
                        :ARG1 l17
                        :aspect state)))
            :aspect performance)
        :op4 (s17w / 改为-01
            :ARG1 s17c
            :ARG2 (s17b / 播放-01
                :ARG0 s17c
                :ARG1 (s17r / 节目
                    :ARG1-of (s17v / 制作-01
                        :ARG0 (s17f / and
                            :op1 (s17t1 / 电视台
                                :mod (s17k3 / country-region
                                    :name (s17n7 / name :op1 "中国" :op2 "大陆")))
                            :op2 (s17t2 / 电视台
                                :mod (s17k4 / country-region
                                    :name (s17n8 / name :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17i / 增加-01
        :ARG1 (s17m3 / 移民
            :ARG1-of (s17s / 来自-01
                :ARG1 (s17k5 / and
                    :op1 (s17k6 / country
                        :name (s17n9 / name :op1 "中国"))
                    :op2 (s17k7 / country-region
                        :name (s17n10 / name :op1 "台湾")))
                :aspect state)
            :ARG0-of (s17ch / 操-01
                :ARG1 (s17l4 / language
                    :name (s17n11 / name :op1 "普通话"))
                :aspect state))
        :manner (s17gr / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18x / company
            :name (s18n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18m / 市场
            :mod (s18t / 电视)
            :possessor (s18y / 移民
                :mod (s18h / 香港)
                :mod (s18l / language
                    :name (s18n2 / name :op1 "粤语"))))
        :aspect performance)
    :op2 (s18p / 调往-01
        :ARG1 (s18j / 节目
            :quant (s18q / 部分
                :mod (s18z / 小))
            :possessor (s18c / company
                :name (s18n3 / name :op1 "亚洲" :op2 "电视")
                :place (s18k / country-region
                    :name (s18n4 / name :op1 "香港"))))
        :ARG2 s18x
        :mod (s18e / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :ARG2 (s19t2 / 电视
            :mod (s19q / 全国性)
            :mod (s19s2 / 收费))
        :source (s19t1 / 电视
            :mod (s19z / 地区性)
            :mod (s19s1 / 收费))
        :aspect process)
    :ARG2 (s19r / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请-01
            :aspect performance)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20b / 播放-01
            :ARG0 s20c
            :place (s20w / 全国)
            :aspect process)
        :temporal (s20d2 / date-entity
            :year (s20y / 同年)
            :season (s20q / 秋季))
        :mod (s20e / 亦)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG1 (s21h / 总部
            :possessor (s21t / 台
                :mod (s21x / 该))
            :place (s21v / city
                :name (s21n / name :op1 "温哥华")
                :part-of (s21w / country-region
                    :name (s21n2 / name :op1 "加西"))))
        :ARG2 (s21b / building
            :name (s21n3 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21s / 属-02
                :ARG0 (s21g / company
                    :name (s21n4 / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21o / 同)))
        :source (s21j / 旧址
            :part-of (s21r / road
                :name (s21n5 / name :op1 "百老汇" :op2 "西街")
                :part-of (s21c / city
                    :name (s21n6 / name :op1 "温哥华" :op2 "市"))))
        :companion (s21e / company
            :name (s21n7 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21p / 采用-01
        :ARG0 s21t
        :ARG1 (s21y / 摄影用具
            :mod (s21z / 制式
                :mod (s21q / 数码)))
        :mod (s21f / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22p / 申请-01
        :ARG0 (s22c / company
            :name (s22n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22f / 创办-01
            :ARG1 (s22h / 频道
                :quant 1
                :unit (s22u / 条)
                :mod (s22m / 另)
                :mod (s22q / 全国性)
                :mod (s22t / 电视
                    :mod (s22s / 收费))
                :ARG1-of (s22i / identity-91
                    :ARG2 (s22g / broadcast-program
                        :name (s22n2 / name :op1 "「" :op2 "Talentvision" :op3 "II" :op4 "」"))))
            :aspect process)
        :ARG2 (s22r / government-organization
            :name (s22n3 / name :op1 "CRTC"))
        :temporal (s22d / date-entity :year 2008)
        :aspect performance)
    :op2 (s22b / 播放-01
        :ARG0 s22h
        :ARG1 (s22j / 节目
            :medium (s22l / language
                :name (s22n4 / name :op1 "普通话")))
        :mod (s22z / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请-01
            :aspect performance)
        :temporal (s23d / date-entity :year 2009)
        :mod (s23z / 曾)
        :aspect performance)
    :ARG2 (s23k / 启-01
        :polarity -
        :ARG1 (s23b2 / 播-01
            :aspect process)
        :ARG0 (s23t / 台
            :mod (s23m / 该))
        :mod (s23y / 一直)
        :mod (s23c / 能)
        :aspect process))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24p / 申请-01
        :ARG0 (s24x / company
            :name (s24n / name :op1 "新" :op2 "时代"))
        :ARG1 (s24f / 创办-01
            :ARG1 (s24g / broadcast-program
                :name (s24n2 / name :op1 "「" :op2 "Talentvision" :op3 "II" :op4 "」"))
            :aspect process)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :mod (s24z / 遂)
        :mod (s24r / 重新)
        :aspect performance)
    :op2 (s24b / 批-01
        :ARG1 (s24s / 申请-01
            :aspect performance)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :mod (s24q / 再次)
        :aspect performance)
    :op3 (s24k / 启-01
        :ARG1 (s24j / 播-01
            :ARG1 (s24h / broadcast-program
                :name (s24n3 / name :op1 "「" :op2 "城市" :op3 "2" :op4 "高清" :op5 "台" :op6 "」"))
            :aspect performance)
        :temporal (s24d3 / date-entity
            :year (s24y / 同年)
            :month 5
            :day 23)
        :mod (s24w / 再)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25c / 频道
            :mod (s25m / 主)
            :possessor (s25t / company
                :name (s25n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25d / 电视剧
            :quant (s25q / 三)
            :unit (s25u / 套))
        :temporal (s25x / 现时)
        :frequency (s25f / 每天)
        :mod (s25z / 重点)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25d
        :ARG2 (s25o / and
            :op1 (s25k1 / country-region
                :name (s25n2 / name :op1 "中国" :op2 "大陆"))
            :op2 (s25k2 / country-region
                :name (s25n3 / name :op1 "台湾")))
        :mod (s25y / 主要)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26d / 电视剧
        :quant (s26q / 三)
        :unit (s26u / 文件)
        :mod (s26m / 该))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26u2 / 天)))
    :mod (s26e / 亦)
    :purpose (s26h / 配合-01
        :ARG1 (s26f / 覆盖-01
            :ARG0 (s26x / 台
                :mod (s26y / 该))
            :ARG1 (s26l / 两岸
                :mod (s26z / 东西))
            :medium (s26s / 讯号
                :mod (s26o / 单一))
            :aspect state)
        :aspect process)
    :purpose (s26i / 迎合-01
        :ARG1 (s26g / 观众
            :mod (s26k / 时区
                :ARG1-of (s26b / 同-01
                    :polarity -
                    :aspect state)))
        :aspect process)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27z / 自制-01
        :ARG0 (s27c / company
            :name (s27n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27j / 节目
            :mod (s27t / 电视))
        :mod (s27e / 亦)
        :purpose (s27m / 满足-01
            :ARG0 s27c
            :ARG2 (s27k / 条款
                :mod (s27p / 制作-01
                    :mod (s27b / 本地)
                    :aspect state)
                :ARG1-of (s27d / 定下-01
                    :ARG0 (s27r / government-organization
                        :name (s27n2 / name :op1 "CRTC"))
                    :aspect performance))
            :aspect process)
        :aspect habitual)
    :ARG2 (s27g / 购入-01
        :ARG0 s27c
        :ARG1 (s27j2 / 节目
            :mod (s27t2 / 电视))
        :source (s27h / 海外)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28j / 新闻节目
            :mod (s28z / 自制)
            :possessor (s28c / company
                :name (s28n / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28i / identity-91
                :ARG2 (s28g / show
                    :name (s28n2 / name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》"))))
        :temporal (s28x / 现时)
        :temporal (s28d / date-entity
            :dayperiod (s28w / 每晚)
            :time (h07m30))
        :aspect habitual)
    :op2 (s28i2 / identity-91
        :ARG1 (s28l1 / 节目长度
            :temporal (s28y / 工作日))
        :ARG2 (s28t1 / temporal-quantity
            :quant (s28q / 一)
            :unit (s28u / 小时))
        :aspect state)
    :op3 (s28i3 / identity-91
        :ARG1 (s28l2 / 节目长度
            :temporal (s28m / 周末))
        :ARG2 (s28h / 半小时)
        :aspect state)
    :op4 (s28r / 回放-00
        :ARG1 s28j
        :temporal (s28d2 / and
            :op1 (s28e1 / date-entity
                :dayperiod (s28k / 当晚)
                :time (h11m30))
            :op2 (s28e2 / date-entity
                :weekday (s28s / 星期六)
                :time (h11m40))
            :op3 (s28e3 / date-entity
                :weekday (s28r2 / 星期日)
                :time (h11m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29j / 节目)
        :place (s29z / 直播室
            :part-of (s29b / building
                :name (s29n / name :op1 "列治文时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29e / and
            :op1 (s29p1 / individual-person
                :name (s29n2 / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person
                :name (s29n3 / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person
                :name (s29n4 / name :op1 "成松子")))
        :ARG1 (s29x / 主播)
        :manner (s29m / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30c / company
            :name (s30n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30j / 新闻节目
            :possessor (s30g / and
                :op1 (s30t1 / company
                    :name (s30n2 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30t2 / company
                    :name (s30n3 / name :op1 "TVBS")
                    :place (s30k / country-region
                        :name (s30n4 / name :op1 "台湾")))))
        :instrument (s30s / 技术
            :mod (s30w / 卫星))
        :mod (s30e / 亦)
        :aspect habitual)
    :op2 (s30b / 播出-01
        :ARG1 s30j
        :temporal (s30h / 时间
            :mod (s30x / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30d / 节目
            :mod (s30y / 种类
                :mod (s30o / 其它))
            :ARG0-of (s30p / 包括-01
                :ARG1 (s30l / and
                    :op1 (s30g1 / broadcast-program
                        :name (s30n5 / name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》"))
                    :op2 (s30g2 / broadcast-program
                        :name (s30n6 / name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》"))
                    :op3 (s30g3 / broadcast-program
                        :name (s30n7 / name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》"))
                    :op4 (s30g4 / broadcast-program
                        :name (s30n8 / name :op1 "《" :op2 "枫华" :op3 "博览" :op4 "》"))
                    :op5 (s30g5 / broadcast-program
                        :name (s30n9 / name :op1 "《" :op2 "都市" :op3 "有约" :op4 "》"))
                    :op6 (s30g6 / broadcast-program
                        :name (s30n10 / name :op1 "《" :op2 "新" :op3 "枫采" :op4 "》"))
                    :op7 (s30g7 / broadcast-program
                        :name (s30n11 / name :op1 "《" :op2 "家国" :op3 "纵横" :op4 "》"))
                    :op8 (s30g8 / broadcast-program
                        :name (s30n12 / name :op1 "《" :op2 "两岸" :op3 "三地" :op4 "加国" :op5 "情" :op6 "》")))
                :aspect state))
        :mod (s30f / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i / 介乎-01
        :ARG0 (s31s / 时段
            :mod (s31j / 节目
                :medium (s31l / language
                    :name (s31n / name :op1 "韩语"))
                :possessor (s31c / company
                    :name (s31n2 / name :op1 "城市" :op2 "电视"))))
        :ARG1 (s31r / range
            :op1 (s31d1 / date-entity :time (h10m00))
            :op2 (s31d2 / date-entity :time (h12m00)))
        :aspect habitual)
    :op2 (s31p / 播放-01
        :ARG1 (s31j2 / 节目
            :medium (s31l2 / language
                :name (s31n3 / name :op1 "越南语")))
        :temporal (s31k / 介乎-01
            :ARG0 s31j2
            :ARG1 (s31r2 / range
                :op1 (s31d3 / date-entity :time (h01m30))
                :op2 (s31d4 / date-entity :time (h04m00)))
            :aspect habitual)
        :mod (s31z / 则)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1s)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2p)
               (document-creation-time :overlap s2q)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3v)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4p)
               (document-creation-time :overlap s4s)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6d)
               (s6d :contained s6f)
               (document-creation-time :before s6c)
               (s6c :before s6f)
               (s6f :before s6q)
               (document-creation-time :before s7l)
               (document-creation-time :before s7s)
               (document-creation-time :before s7h)
               (document-creation-time :before s8p)
               (document-creation-time :before s8l)
               (document-creation-time :before s8y)
               (s8y :contained s8q)
               (document-creation-time :before s9d)
               (s9d :contained s9a)
               (document-creation-time :before s9e)
               (s9e :contained s9p)
               (s9a :before s9p)
               (document-creation-time :before s10s)
               (document-creation-time :before s10rn)
               (document-creation-time :before s10j)
               (s10j :after s10l)
               (s10l :after s10y)
               (document-creation-time :before s11y)
               (s11y :contained s11d)
               (s11d :overlap s11s)
               (s11d :overlap s11x)
               (document-creation-time :before s12d1)
               (s12d1 :contained s12p)
               (s12p :before s12r1)
               (s12r1 :overlap s12r2)
               (document-creation-time :before s13l)
               (s12r2 :before s13l)
               (s13l :overlap s13i)
               (s13l :overlap s13k)
               (s13k :overlap s13e)
               (document-creation-time :before s14y)
               (s14y :contained s14p)
               (s14p :after s14s)
               (document-creation-time :before s15p)
               (s15p :after s15t)
               (s15p :after s15j)
               (document-creation-time :before s16c)
               (s16c :before s16s)
               (s16s :before s16p)
               (document-creation-time :before s17g)
               (s17g :before s17t)
               (s17d :contained s17t)
               (s17t :overlap s17y)
               (s17t :overlap s17w)
               (document-creation-time :before s18d)
               (s18d :overlap s18p)
               (document-creation-time :before s19d)
               (s19d :contained s19a)
               (document-creation-time :before s20d)
               (s20d :contained s20p)
               (s20p :before s20k)
               (document-creation-time :before s21d)
               (s21d :contained s21m)
               (s21m :overlap s21p)
               (document-creation-time :before s22d)
               (s22d :contained s22p)
               (s22p :before s22b)
               (document-creation-time :before s23d)
               (s23d :contained s23p)
               (s23p :before s23k)
               (document-creation-time :before s24d)
               (s24d :contained s24p)
               (s24d2 :contained s24b)
               (s24d3 :contained s24k)
               (s24p :before s24b)
               (s24b :before s24k)
               (document-creation-time :overlap s25p)
               (document-creation-time :overlap s25g)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s27z)
               (document-creation-time :overlap s27g)
               (document-creation-time :overlap s28p)
               (document-creation-time :overlap s28i2)
               (document-creation-time :overlap s28i3)
               (document-creation-time :overlap s28r)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30i)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s31i)
               (document-creation-time :overlap s31p))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1s)
            (author :full-affirmative s2i)
            (author :full-affirmative s2p)
            (author :full-affirmative s2q)
            (author :full-affirmative s3s)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3v)
            (author :full-negative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4s)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7h)
            (author :full-negative s8p)
            (author :full-affirmative s8l)
            (author :full-affirmative s8q)
            (author :full-affirmative s9a)
            (author :full-affirmative s9p)
            (author :full-affirmative s9f)
            (author :full-affirmative s10j)
            (author :full-negative s10f)
            (author :full-affirmative s10y)
            (author :full-affirmative s10s)
            (author :full-affirmative s10rn)
            (author :partial-negative s10sp)
            (author :full-affirmative s11d)
            (author :full-affirmative s11z)
            (author :full-affirmative s11s)
            (author :full-affirmative s11x)
            (author :full-affirmative s12p)
            (author :full-affirmative s12r1)
            (author :full-affirmative s12r2)
            (author :full-affirmative s13l)
            (author :full-affirmative s13i)
            (author :full-affirmative s13k)
            (author :full-affirmative s13e)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16c)
            (author :full-affirmative s16s)
            (author :full-affirmative s16w)
            (author :full-affirmative s16p)
            (author :full-affirmative s17g)
            (author :full-affirmative s17t)
            (author :full-affirmative s17y)
            (author :full-affirmative s17w)
            (author :full-affirmative s17i)
            (author :full-affirmative s18d)
            (author :full-affirmative s18p)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20p)
            (author :full-affirmative s20k)
            (author :full-affirmative s21m)
            (author :full-affirmative s21p)
            (author :full-affirmative s22p)
            (author :full-affirmative s22f)
            (author :full-affirmative s22b)
            (author :full-affirmative s23p)
            (author :full-negative s23k)
            (author :full-affirmative s24p)
            (author :full-affirmative s24b)
            (author :full-affirmative s24k)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26h)
            (author :full-affirmative s26i)
            (author :full-affirmative s27z)
            (author :full-affirmative s27m)
            (author :full-affirmative s27g)
            (author :full-affirmative s28p)
            (author :full-affirmative s28i2)
            (author :full-affirmative s28i3)
            (author :full-affirmative s28r)
            (author :full-affirmative s29p)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s31i)
            (author :full-affirmative s31p))
    :coref ((s1c :same-entity s3t)
            (s3t :same-entity s4w)
            (s4w :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s13c)
            (s13c :same-entity s14t)
            (s14t :same-entity s16t)
            (s16t :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22c :same-entity s23t)
            (s23t :same-entity s25t)
            (s25t :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s2g :same-entity s11c)
            (s11c :same-entity s14c)
            (s14c :same-entity s16x)
            (s16x :same-entity s24x)
            (s2c :same-entity s2g)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10w2)
            (s4x :same-entity s12c2)
            (s12c2 :same-entity s14x)
            (s14x :same-entity s18x)
            (s18x :same-entity s21e)
            (s12c1 :same-entity s13c)
            (s11k :same-entity s12k)
            (s9m :same-entity s10m2)
            (s10m2 :same-entity s11m)
            (s11m :same-entity s12m)
            (s6g2 :same-entity s9c)
            (s9c :same-entity s12g)
            (s12g :same-entity s16r)
            (s16r :same-entity s19r)
            (s19r :same-entity s22r)
            (s22r :same-entity s27r)
            (s9j :same-entity s10d)
            (s13t :same-entity s18c)
            (s7v :same-entity s10v)
            (s10v :same-entity s13v)
            (s2v :same-entity s10v)
            (s9a :same-event s20s)
            (s20s :same-event s23s)
            (s22f :same-event s24f)
            (s22g :same-entity s24g)
            (s24g :same-entity s24h)
            (s9l :same-entity s9l2)
            (s11s :same-event s10j)
            (s12d :same-entity s11d)
            (s11z :subset-of s12d)
            (s11x :subset-of s12d)
            (s21b :same-entity s2l)
            (s28j :same-entity s29j)
            (s25d :same-entity s26d)
            (s3m :same-entity s25c)
            (s3g :same-entity s24h)
            (s17k2 :same-entity s25k2)
            (s17k3 :same-entity s25k1)
            (s17k6 :same-entity s17k1)
            (s2y :same-entity s2y)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :mod (s1m / 收费)
            :mod (s1k / country
                :name (s1n2 / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :temporal (s1s / 时段
            :mod (s1d / 大部分))
        :medium (s1l / language
            :name (s1n3 / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1e / 设-01
        :ARG0 s1c
        :ARG1 (s1p / 时段
            :mod (s1j / 节目
                :medium (s1o / and
                    :op1 (s1l2 / language
                        :name (s1n4 / name :op1 "韩语"))
                    :op2 (s1l3 / language
                        :name (s1n5 / name :op1 "越南语")))))
        :aspect habitual))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :ARG2-of (s2o / have-org-role-92
                :ARG1 (s2t / 该台))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2d / 大)
                :ARG3 (s2z / 最)))
        :ARG2 (s2c / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2s / 子公司
                    :possessor (s2c0 / company
                        :name (s2n0 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2e / 设-01
        :ARG1 (s2q / 总部
            :possessor s2c)
        :ARG3 (s2y / city
            :name (s2n2 / name :op1 "列治文")
            :part-of (s2r / local-region
                :name (s2n3 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2pv / province
                    :name (s2n4 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2f / 设-01
        :ARG0 s2c
        :ARG1 (s2b / 分部)
        :ARG3 (s2y2 / city
            :name (s2n5 / name :op1 "列治文山")
            :part-of (s2r2 / local-region
                :name (s2n6 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2pv2 / province
                    :name (s2n7 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3e / 设-01
        :ARG0 (s3t / 该台)
        :ARG1 (s3c / 频道
            :quant 2
            :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3c
        :ARG2 (s3an / and
            :op1 (s3m / 频道
                :mod (s3z / 主)
                :ARG1-of (s3i2 / identity-91
                    :ARG2 (s3j / 台
                        :ord (s3o / ordinal-entity :value 1)))
                :ARG1-of (s3p / 播放-01
                    :medium (s3b / 标清)
                    :aspect habitual))
            :op2 (s3h / 频道
                :ARG1-of (s3i3 / identity-91
                    :ARG2 (s3g / broadcast-program
                        :name (s3n / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
                :ARG1-of (s3p2 / 播放-01
                    :medium (s3g2 / 高清)
                    :aspect habitual)))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3m
        :place (s3q / 全国)
        :medium (s3d / and
            :op1 (s3d1 / 电视 :mod (s3y / 有线))
            :op2 (s3d2 / 电视 :mod (s3w / 宽带))
            :op3 (s3d3 / 电视 :mod (s3v / 卫星)))
        :mod (s3k / 可)
        :aspect habitual)
    :op4 (s3p3 / 播放-01
        :ARG1 s3h
        :temporal (s3f / 初期
            :op1 (s3q2 / 启-01
                :ARG1 (s3b2 / 播-01)
                :aspect performance))
        :place (s3s / 系统
            :mod (s3d4 / 电视 :mod (s3w2 / 宽带))
            :possessor (s3c2 / company
                :name (s3n2 / name :op1 "贝尔")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 同-01
        :polarity -
        :ARG0 (s4an / and
            :op1 (s4m / 频道
                :mod (s4z / 主)
                :possessor (s4c / company
                    :name (s4n / name :op1 "新" :op2 "时代" :op3 "电视")
                    :ARG1-of (s4i / identity-91
                        :ARG2 (s4s / 姊妹台
                            :possessor (s4c2 / company
                                :name (s4n2 / name :op1 "城市" :op2 "电视"))))))
            :op2 (s4h / 频道
                :quant 2
                :unit (s4u / 条)
                :possessor s4c2))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4h
        :place (s4q / 全国)
        :manner (s4g / 各自)
        :medium (s4x / 讯号 :mod (s4t / 同一))
        :aspect habitual)
    :op3 (s4e / 设-01
        :polarity -
        :ARG1 (s4o / and
            :op1 (s4v / 版 :mod (s4r / country-region
                :name (s4n3 / name :op1 "加东")))
            :op2 (s4v2 / 版 :mod (s4r2 / country-region
                :name (s4n4 / name :op1 "加西"))))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5n / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5y / city
            :name (s5n3 / name :op1 "温哥华")))
    :mod (s5k / 可)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "刘天均"))
        :ARG1 (s6t / 该台)
        :aspect performance)
    :op2 (s6f / 发放-01
        :ARG0 (s6g / government-organization
            :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
            :ARG1-of (s6i / identity-91
                :ARG2 (s6g2 / government-organization
                    :name (s6n3 / name :op1 "CRTC"))))
        :ARG1 (s6l / 牌照
            :mod (s6m / 地区性)
            :mod (s6d2 / 电视 :mod (s6s / 收费)))
        :ARG2 s6t
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6b / 播-01)
        :temporal (s6y / 同年)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :mod (s7g / 广播)
            :possessor (s7w / company
                :name (s7n / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7v / 服务-01
        :ARG0 s7w
        :ARG1 (s7c / 社群
            :mod (s7z / 族裔 :mod (s7s / 少数))
            :place (s7i / 省内))
        :medium (s7y / 语言
            :ARG2-of (s7x / include-91
                :ARG1 (s7o / and
                    :op1 (s7l1 / language :name (s7n3 / name :op1 "粤语"))
                    :op2 (s7l2 / language :name (s7n4 / name :op1 "国语"))
                    :op3 (s7l3 / language :name (s7n5 / name :op1 "旁遮普语"))
                    :op4 (s7d / 等))))
        :aspect state)
    :op3 (s7e / 设-01
        :ARG1 (s7h / 总部
            :possessor s7w)
        :ARG3 (s7q / road
            :name (s7n6 / name :op1 "温哥华" :op2 "市甘比街"))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 允许-01
        :polarity -
        :ARG1 (s8b / 播放-01
            :ARG0 (s8t / 该台)
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8d / 当年)
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8f / 收费
            :mod (s8h / 户 :mod (s8y / 定义)))
        :aspect state)
    :op3 (s8c / 取消-01
        :ARG1 (s8x / 限制
            :mod (s8z / 此))
        :temporal (s8e / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9w / company
            :name (s9n / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9q / 全国性)
            :mod (s9d3 / 电视
                :mod (s9s / 收费)
                :mod (s9z / 中文)))
        :ARG2 (s9c / government-organization
            :name (s9n2 / name :op1 "CRTC"))
        :temporal (s9d / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9p / 批-01
        :ARG0 (s9g / 当局)
        :ARG1 (s9y / 予-01
            :ARG1 (s9l2 / 牌照
                :mod (s9t / 此))
            :ARG2 (s9co / company
                :name (s9n3 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9f / 创办-01
                    :ARG0 (s9r / individual-person
                        :name (s9n4 / name :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-92
                            :ARG2 (s9x / individual-person
                                :name (s9n5 / name :op1 "章小蕙"))
                            :ARG3 (s9fa / 父)))
                    :place (s9tc / city
                        :name (s9n6 / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9i / identity-91
                    :ARG2 (s9ab / company
                        :name (s9n7 / name :op1 "中文" :op2 "电视")))))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10j / 加入-02
        :ARG0 (s10g / 当局)
        :ARG1 (s10t / 条款
            :ARG0-of (s10x / 限制-01
                :ARG1 (s10l / 落地-00
                    :polarity -
                    :ARG0 (s10w / 该台)
                    :place (s10p / province
                        :name (s10n / name :op1 "卑诗省"))
                    :temporal (s10nn / 内
                        :op1 (s10tq / temporal-quantity
                            :quant 2
                            :unit (s10y / 年)
                            :mod (s10af / 后
                                :op1 (s10k / 启-01
                                    :ARG1 (s10b / 播-01)
                                    :aspect performance))))
                    :aspect process)
                :ARG2-of (s10rr / have-reason-91
                    :ARG1 (s10m / 维持-01
                        :ARG0 (s10v / company
                            :name (s10n2 / name :op1 "世界" :op2 "电视"))
                        :ARG1 (s10d / 地位
                            :possessor s10v
                            :mod (s10u / 电视台
                                :mod (s10z / 中文)
                                :mod (s10o / 唯一)
                                :place (s10i / 省内)))
                        :aspect state))
                :aspect process))
        :ARG2 (s10e / 牌照
            :possessor (s10cc / company
                :name (s10n3 / name :op1 "中文" :op2 "电视")))
        :aspect performance)
    :ARG2 (s10a / and
        :op1 (s10q / 处于-00
            :ARG0 (s10ye / 业正
                :mod (s10gb / 广播
                    :mod (s10dv / 电视
                        :mod (s10zw / 中文)
                        :mod (s10ca / country
                            :name (s10n4 / name :op1 "加拿大")))))
            :ARG1 (s10st / 阶段 :mod (s10qb / 起步))
            :temporal (s10dn / 当年)
            :aspect state)
        :op2 (s10c / 认为-01
            :ARG0 s10g
            :ARG1 (s10s / 支持-01
                :ARG0 (s10r / 地区
                    :mod (s10cy / city
                        :name (s10n5 / name :op1 "温哥华")))
                :ARG1 (s10tv / 电视台
                    :quant 2
                    :unit (s10ui / 间)
                    :mod (s10zz / 中文)
                    :ARG0-of (s10cp / 竞争-01
                        :mod (s10xh / 相互)
                        :aspect state))
                :mod (s10nd / 难以)
                :aspect process)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 宣布-01
        :ARG0 (s11g / company
            :name (s11n / name :op1 "新" :op2 "时代" :op3 "集团")
            :mod (s11uq / 旗下)
            :possessor (s11p / individual-person
                :name (s11n2 / name :op1 "冯永发")
                :mod (s11bz / 商人
                    :mod (s11hy / 华裔)
                    :place (s11cy / city
                        :name (s11n3 / name :op1 "温哥华")))))
        :companion (s11c / company
            :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司"))
        :ARG1 (s11s / 斥资-01
            :ARG1 (s11b / 收购-01
                :ARG1 (s11z / 资产
                    :possessor (s11ct / company
                        :name (s11n5 / name :op1 "中文" :op2 "电视")))
                :aspect process)
            :ARG2 (s11m / monetary-quantity
                :quant (s11w / 万 :quant 925)
                :unit (s11jy / 加元))
            :aspect process)
        :temporal (s11y / date-entity :year 1992)
        :aspect performance)
    :op2 (s11b2 / 收购-01
        :ARG1 (s11gt / company
            :name (s11n6 / name :op1 "国泰" :op2 "电视"))
        :ARG2 (s11m2 / monetary-quantity
            :quant (s11w2 / 万 :quant 380)
            :unit (s11yu / 元))
        :temporal (s11tx / 同时)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 (s12c / government-organization
            :name (s12n / name :op1 "CRTC"))
        :ARG1 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :mod (s12f / 分别)
        :temporal (s12d / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12r / and
        :temporal (s12s / 随后)
        :op1 (s12g / 改组-01
            :ARG1 (s12l / 牌照
                :ARG0-of (s12o / 属-02
                    :ARG1 (s12t / company
                        :name (s12n2 / name :op1 "国泰" :op2 "电视"))
                    :mod (s12y / 原))
                :mod (s12q / 地区性)
                :mod (s12dv / 电视))
            :end-state (s12cc / company
                :name (s12n3 / name :op1 "城市" :op2 "电视"))
            :mod (s12ya / 亦)
            :aspect performance)
        :op2 (s12g2 / 改组-01
            :ARG1 (s12l2 / 牌照
                :ARG0-of (s12o2 / 属-02
                    :ARG1 (s12t2 / company
                        :name (s12n4 / name :op1 "中文" :op2 "电视"))
                    :mod (s12y2 / 原))
                :mod (s12q2 / 全国性)
                :mod (s12dv2 / 电视))
            :end-state (s12cc2 / company
                :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :mod (s12ya2 / 亦)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / and
        :op1 (s13l / 限于-01
            :ARG0 (s13g / 广播-01
                :ARG0 (s13c / company
                    :name (s13n / name :op1 "城市" :op2 "电视"))
                :aspect habitual)
            :ARG1 (s13y / 以内
                :op1 (s13p / province
                    :name (s13n2 / name :op1 "卑诗省")))
            :mod (s13j / 继续)
            :temporal (s13h / 后
                :op1 (s13r / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13i / identity-91
            :ARG1 (s13e / 语言
                :ARG1-of (s13f / 服务-01
                    :ARG0 s13c
                    :mod (s13z / 主要)
                    :aspect habitual))
            :ARG2 (s13o / and
                :op1 (s13l1 / language :name (s13n3 / name :op1 "粤语"))
                :op2 (s13l2 / language :name (s13n4 / name :op1 "普通话")))
            :aspect state)
        :op3 (s13k / 开始-01
            :ARG1 (s13d / 播放-01
                :ARG0 s13c
                :ARG1 (s13m / 节目
                    :possessor (s13at / company
                        :name (s13n5 / name :op1 "亚洲" :op2 "电视")))
                :aspect process)
            :aspect performance))
    :ARG2 (s13x / 制作-01
        :ARG0 s13c
        :ARG1 (s13bn / 节目
            :mod (s13bd / 本地)
            :quant (s13ys / 一些))
        :mod (s13ye / 也)
        :mod (s13hu / 会)
        :aspect process))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14g / company
        :name (s14n / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG1 (s14c / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14d / 发展-05
            :ARG1 (s14x / company
                :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :manner (s14j / 集中)
            :aspect process)
        :aspect process)
    :temporal (s14y / date-entity :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company
        :name (s15n / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15z / 转型-03
            :ARG1 (s15t / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15y / 台
                :mod (s15d / 电视 :mod (s15yx / 有线)))
            :end-state (s15f / 频道
                :mod (s15g / 广播 :mod (s15dm / 地面)))
            :aspect process)
        :op2 (s15j / 加入-02
            :ARG1 (s15v / 电视节目
                :mod (s15l / 语言
                    :quant 11
                    :unit (s15u / 种)))
            :aspect process))
    :temporal (s15dg / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16b / but-91
    :ARG2 (s16a / and
        :op1 (s16g / 改变-01
            :ARG0 (s16x / company
                :name (s16n / name :op1 "新" :op2 "时代"))
            :ARG1 (s16c / 初衷)
            :temporal (s16h / 后来)
            :aspect performance)
        :op2 (s16e / 表示-01
            :ARG0 s16x
            :ARG1 (s16w / 无意-01
                :ARG0 s16x
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16x
                    :ARG1 (s16l / 牌照
                        :possessor (s16d / company
                            :name (s16n2 / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16t / 听证会
                :mod (s16r / government-organization
                    :name (s16n3 / name :op1 "CRTC")))
            :aspect performance)
        :op3 (s16y / have-reason-91
            :ARG1 (s16k / 告吹-00
                :ARG1 (s16p / 计划)
                :aspect performance)
            :ARG2 s16e)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17g / 改革-01
            :ARG0 (s17c / company
                :name (s17n / name :op1 "城市" :op2 "电视"))
            :mod (s17z / 再度)
            :aspect performance)
        :op2 (s17t / 转型-03
            :ARG1 s17c
            :end-state (s17p / 频道
                :quant 1
                :unit (s17u / 个)
                :mod (s17q / 普通话 :mod (s17w / 全)))
            :temporal (s17d / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17m / 转移-01
            :ARG1 (s17o / 对象)
            :source (s17y / 移民
                :mod (s17x / 香港)
                :ARG0-of (s17j / 讲-01
                    :ARG1 (s17l / language :name (s17n2 / name :op1 "粤语"))
                    :aspect state))
            :goal (s17y2 / and
                :op1 (s17ya / 移民
                    :mod (s17zg / 中国))
                :op2 (s17yb / 移民
                    :mod (s17tw / 台湾))
                :ARG0-of (s17j2 / 讲-01
                    :ARG1 (s17l2 / language :name (s17n3 / name :op1 "普通话"))
                    :aspect state))
            :aspect performance)
        :op4 (s17b / 改为-01
            :ARG1 (s17bo / 播放-01
                :ARG0 s17c
                :ARG1 (s17jm / 节目
                    :ARG1-of (s17mk / 制作-01
                        :ARG0 (s17tv / 电视台
                            :mod (s17and / and
                                :op1 (s17dl / country-region
                                    :name (s17n4 / name :op1 "中国" :op2 "大陆"))
                                :op2 (s17tw2 / country-region
                                    :name (s17n5 / name :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17i / 增加-01
        :ARG1 (s17im / 移民
            :ARG1-of (s17ra / 来自-01
                :ARG1 (s17and2 / and
                    :op1 (s17c1 / country
                        :name (s17n6 / name :op1 "中国"))
                    :op2 (s17c2 / country-region
                        :name (s17n7 / name :op1 "台湾")))
                :aspect state)
            :ARG0-of (s17cz / 操-01
                :ARG1 (s17lg / language :name (s17n8 / name :op1 "普通话"))
                :aspect state))
        :manner (s17zj / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG0 (s18x / company
            :name (s18n / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18s / 市场
            :mod (s18v / 电视)
            :possessor (s18y / 移民
                :mod (s18h / 香港)
                :mod (s18yy / 粤语)))
        :aspect performance)
    :op2 (s18p / 调往-01
        :ARG1 (s18j / 节目
            :quant (s18b / 小部分)
            :possessor (s18c / company
                :name (s18n2 / name :op1 "亚洲" :op2 "电视")
                :mod (s18hk / 香港)))
        :ARG2 s18x
        :purpose (s18f / 播放-01
            :ARG0 s18x
            :ARG1 s18j
            :aspect habitual)
        :mod (s18ya / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19n / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :source (s19d / 电视
            :mod (s19q / 地区性)
            :mod (s19s / 收费))
        :ARG2 (s19e / 电视
            :mod (s19q2 / 全国性)
            :mod (s19s2 / 收费))
        :aspect process)
    :ARG2 (s19r / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19y / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请-01)
        :temporal (s20d / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG1 (s20b / 播放-01
            :ARG0 (s20c / company
                :name (s20n / name :op1 "城市" :op2 "电视"))
            :place (s20q / 全国)
            :aspect habitual)
        :temporal (s20d2 / date-entity
            :season (s20z / 秋季))
        :mod (s20ya / 亦)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21q / 迁至-01
        :ARG1 (s21h / 总部
            :possessor (s21t / 该台)
            :mod (s21w / city
                :name (s21n / name :op1 "温哥华")
                :part-of (s21e / country-region
                    :name (s21n2 / name :op1 "加西"))))
        :companion (s21x / company
            :name (s21n3 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :source (s21z / 址
            :mod (s21j / 旧)
            :place (s21r / road
                :name (s21n4 / name :op1 "温哥华" :op2 "市" :op3 "百老汇" :op4 "西街")))
        :goal (s21m / building
            :name (s21n5 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21o / 属-02
                :ARG0 (s21g / company
                    :name (s21n6 / name :op1 "新" :op2 "时代" :op3 "集团"))
                :mod (s21tg / 同)))
        :temporal (s21d / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21c / 采用-01
        :ARG0 s21t
        :ARG1 (s21y / 用具
            :mod (s21sy / 摄影)
            :mod (s21sz / 数码制式))
        :mod (s21qm / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22p / 申请-01
        :ARG0 (s22c / company
            :name (s22n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s22g / 创办-01
            :ARG1 (s22h / 频道
                :mod (s22l / 另)
                :quant 1
                :unit (s22u / 条)
                :mod (s22q / 全国性)
                :mod (s22d / 电视 :mod (s22s / 收费))
                :ARG1-of (s22i / identity-91
                    :ARG2 (s22b / broadcast-program
                        :name (s22n2 / name :op1 "Talentvision" :op2 "II"))))
            :aspect process)
        :ARG2 (s22r / government-organization
            :name (s22n3 / name :op1 "CRTC"))
        :manner (s22m / 名义
            :mod s22b)
        :temporal (s22y / date-entity :year 2008)
        :aspect performance)
    :op2 (s22f / 播放-01
        :ARG0 s22h
        :ARG1 (s22j / 节目
            :medium (s22lg / language
                :name (s22n4 / name :op1 "普通话")))
        :mod (s22z / 主要)
        :aspect habitual))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请-01)
        :temporal (s23d / date-entity :year 2009)
        :aspect performance)
    :ARG2 (s23k / 启-01
        :polarity -
        :ARG1 (s23b2 / 播-01
            :ARG0 (s23t / 该台))
        :mod (s23y / 一直)
        :aspect process))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24p / 申请-01
        :ARG0 (s24x / company
            :name (s24n / name :op1 "新" :op2 "时代"))
        :ARG1 (s24g / 创办-01
            :ARG1 (s24b / broadcast-program
                :name (s24n2 / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :mod (s24z / 遂)
        :mod (s24c / 重新)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect performance)
    :op2 (s24h / 批-01
        :ARG1 (s24s / 申请-01)
        :mod (s24zd / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG1 (s24bo / 播-01)
        :manner (s24m / 名义
            :mod (s24c2 / broadcast-program
                :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")))
        :mod (s24zi / 再)
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25p / 播放-01
        :ARG0 (s25m / 频道
            :mod (s25z / 主)
            :possessor (s25c / company
                :name (s25n / name :op1 "城市" :op2 "电视")))
        :ARG1 (s25d / 电视剧
            :quant 3
            :unit (s25u / 套))
        :temporal (s25x / 现时)
        :frequency (s25f / 每天)
        :mod (s25k / 重点)
        :aspect habitual)
    :op2 (s25g / 购自-01
        :ARG1 s25d
        :ARG2 (s25o / and
            :op1 (s25r / country-region
                :name (s25n2 / name :op1 "中国" :op2 "大陆"))
            :op2 (s25t / country-region
                :name (s25n3 / name :op1 "台湾")))
        :mod (s25y / 主要)
        :aspect habitual))

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26d / 电视剧
        :mod (s26g / 该)
        :quant (s26s / 三)
        :unit (s26w / 文件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26y / 天)))
    :mod (s26ya / 亦)
    :purpose (s26a / and
        :op1 (s26h / 配合-01
            :ARG1 (s26f / 覆盖-01
                :ARG0 (s26c / 该台)
                :ARG1 (s26l / 两岸
                    :mod (s26e / 东西))
                :medium (s26x / 讯号 :mod (s26dy / 单一))
                :aspect state)
            :aspect process)
        :op2 (s26j / 迎合-01
            :ARG1 (s26gz / 观众
                :mod (s26sq / 时区
                    :mod (s26bt / 不同)))
            :aspect process))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27z / 自制-01
        :ARG0 (s27c / company
            :name (s27n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27j / 节目 :mod (s27d / 电视))
        :mod (s27y / 亦)
        :purpose (s27m / 满足-01
            :ARG0 s27c
            :ARG1 (s27t / 条款
                :mod (s27zb / 制作 :mod (s27bd / 本地))
                :ARG1-of (s27q / 定下-01
                    :ARG0 (s27r / government-organization
                        :name (s27n2 / name :op1 "CRTC"))
                    :aspect performance))
            :aspect process)
        :aspect habitual)
    :ARG2 (s27g / 购入-01
        :ARG1 (s27j2 / 节目 :mod (s27d2 / 电视))
        :source (s27h / 海外)
        :aspect habitual))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28x / 新闻节目
            :ARG1-of (s28z / 自制-01
                :aspect habitual)
            :ARG1-of (s28i / identity-91
                :ARG2 (s28b / broadcast-program
                    :name (s28n / name :op1 "《" :op2 "晚间" :op3 "新闻" :op4 "》")))
            :possessor (s28c / company
                :name (s28n2 / name :op1 "城市" :op2 "电视")))
        :temporal (s28t / 现时)
        :frequency (s28f / 每晚)
        :time (s28d / date-entity :dayperiod (s28y / 晚) :time (h19m30))
        :aspect habitual)
    :op2 (s28i2 / identity-91
        :ARG1 (s28l / 长度
            :mod (s28j / 节目)
            :temporal (s28w / 工作日))
        :ARG2 (s28q / temporal-quantity
            :quant (s28h / 一)
            :unit (s28u / 小时))
        :aspect state)
    :op3 (s28i3 / identity-91
        :ARG1 (s28l2 / 长度
            :mod (s28j2 / 节目)
            :temporal (s28m / 周末))
        :ARG2 (s28q2 / temporal-quantity
            :quant (s28b2 / 半)
            :unit (s28u2 / 小时))
        :aspect state)
    :op4 (s28r / 回放-00
        :ARG1 s28x
        :temporal (s28dd / and
            :op1 (s28d1 / date-entity :dayperiod (s28dn / 当晚) :time (h23m30))
            :op2 (s28d2 / date-entity :weekday (s28sa / 星期六) :time (h23m40))
            :op3 (s28d3 / date-entity :weekday (s28su / 星期日) :time (h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29j / 节目)
        :place (s29z / 直播室
            :place (s29b / building
                :name (s29n / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29o / and
            :op1 (s29p1 / individual-person :name (s29n1 / name :op1 "邱荣"))
            :op2 (s29p2 / individual-person :name (s29n2 / name :op1 "叶一滔"))
            :op3 (s29p3 / individual-person :name (s29n3 / name :op1 "成松子")))
        :ARG1 (s29h / 主播)
        :manner (s29m / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30c / company
            :name (s30n / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30x / 新闻节目
            :possessor (s30o / and
                :op1 (s30t1 / company
                    :name (s30n1 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30t2 / company
                    :name (s30n2 / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30s / 技术 :mod (s30w / 卫星))
        :mod (s30y / 亦)
        :aspect habitual)
    :op2 (s30b / 播出-00
        :ARG1 s30x
        :temporal (s30h / 时间 :mod (s30l / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30j / 节目
            :mod (s30k / 种类 :mod (s30q / 其它))
            :ARG0-of (s30u / 包括-01
                :ARG1 (s30p / and
                    :op1 (s30p1 / broadcast-program
                        :name (s30m1 / name :op1 "《" :op2 "在" :op3 "加" :op4 "学" :op5 "英语" :op6 "》"))
                    :op2 (s30p2 / broadcast-program
                        :name (s30m2 / name :op1 "《" :op2 "城市" :op3 "大" :op4 "视界" :op5 "》"))
                    :op3 (s30p3 / broadcast-program
                        :name (s30m3 / name :op1 "《" :op2 "专家" :op3 "来" :op4 "开讲" :op5 "》"))
                    :op4 (s30p4 / broadcast-program
                        :name (s30m4 / name :op1 "《" :op2 "枫华" :op3 "博览" :op4 "》"))
                    :op5 (s30p5 / broadcast-program
                        :name (s30m5 / name :op1 "《" :op2 "都市" :op3 "有约" :op4 "》"))
                    :op6 (s30p6 / broadcast-program
                        :name (s30m6 / name :op1 "《" :op2 "新" :op3 "枫采" :op4 "》"))
                    :op7 (s30p7 / broadcast-program
                        :name (s30m7 / name :op1 "《" :op2 "家国" :op3 "纵横" :op4 "》"))
                    :op8 (s30p8 / broadcast-program
                        :name (s30m8 / name :op1 "《" :op2 "两岸" :op3 "三地" :op4 "加国" :op5 "情" :op6 "》")))))
        :mod (s30ya / 亦)
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31p / 介乎-01
        :ARG0 (s31s / 时段
            :mod (s31j / 节目
                :medium (s31l / language
                    :name (s31n / name :op1 "韩语")))
            :possessor (s31c / company
                :name (s31n2 / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31r / range
            :op1 (s31d1 / date-entity :time (h10m00))
            :op2 (s31d2 / date-entity :time (h12m00)))
        :aspect habitual)
    :op2 (s31q / 介乎-01
        :ARG0 (s31b / 播放-01
            :ARG1 (s31j2 / 节目
                :medium (s31l2 / language
                    :name (s31n3 / name :op1 "越南语")))
            :aspect habitual)
        :ARG1 (s31r2 / range
            :op1 (s31d3 / date-entity :time (h01m30))
            :op2 (s31d4 / date-entity :time (h04m00)))
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1b)
               (document-creation-time :overlap s1e)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s2f)
               (document-creation-time :overlap s3e)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3r)
               (document-creation-time :overlap s3p3)
               (document-creation-time :overlap s4d)
               (document-creation-time :overlap s4p)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6d)
               (s6d :contained s6c)
               (s6d :contained s6f)
               (s6d :contained s6q)
               (document-creation-time :before s7l)
               (s7l :overlap s7v)
               (s7l :overlap s7e)
               (document-creation-time :before s8d)
               (s8d :overlap s8p)
               (s8d :overlap s8l)
               (document-creation-time :before s8e)
               (s8e :contained s8c)
               (document-creation-time :before s9d)
               (s9d :contained s9a)
               (document-creation-time :before s9d2)
               (s9d2 :contained s9p)
               (s9d2 :after s9d)
               (s9d2 :contained s9f)
               (document-creation-time :before s10j)
               (s10j :overlap s10q)
               (s10j :overlap s10c)
               (s10j :overlap s10s)
               (s10j :overlap s10x)
               (s10j :overlap s10l)
               (s10j :overlap s10m)
               (s10k :before s10l)
               (document-creation-time :before s11y)
               (s11y :contained s11d)
               (s11y :contained s11b)
               (s11y :contained s11b2)
               (document-creation-time :before s12d1)
               (s12d1 :contained s12p)
               (s12d :after s11y)
               (s12p :before s12g)
               (s12g :overlap s12g2)
               (document-creation-time :before s13l)
               (s12g :before s13l)
               (s13l :overlap s13i)
               (s13l :overlap s13g)
               (s13l :before s13k)
               (s13l :overlap s13x)
               (document-creation-time :before s14y)
               (s14y :contained s14p)
               (s14p :before s14s)
               (document-creation-time :before s15p)
               (s15p :before s15z)
               (s15p :before s15j)
               (document-creation-time :before s16g)
               (s16g :before s16e)
               (s16e :before s16k)
               (document-creation-time :before s17d)
               (s17d :contained s17t)
               (s17d :overlap s17g)
               (s17d :overlap s17m)
               (s17d :overlap s17b)
               (s17i :before s17g)
               (document-creation-time :before s18d)
               (s18d :overlap s18p)
               (document-creation-time :before s19y)
               (s19y :contained s19a)
               (document-creation-time :before s20d)
               (s20d :contained s20p)
               (document-creation-time :before s20d2)
               (s20d2 :contained s20k)
               (document-creation-time :before s21d)
               (s21d :contained s21q)
               (s21d :contained s21c)
               (document-creation-time :before s22y)
               (s22y :contained s22p)
               (document-creation-time :overlap s22f)
               (document-creation-time :before s23d)
               (s23d :contained s23p)
               (s23p :overlap s23k)
               (document-creation-time :before s24d)
               (s24d :contained s24p)
               (document-creation-time :before s24d2)
               (s24d2 :contained s24h)
               (document-creation-time :before s24d3)
               (s24d3 :contained s24q)
               (document-creation-time :overlap s25p)
               (document-creation-time :overlap s25g)
               (document-creation-time :overlap s26p)
               (document-creation-time :overlap s26h)
               (document-creation-time :overlap s26j)
               (document-creation-time :overlap s27z)
               (document-creation-time :overlap s27g)
               (document-creation-time :overlap s28p)
               (document-creation-time :overlap s28i2)
               (document-creation-time :overlap s28i3)
               (document-creation-time :overlap s28r)
               (document-creation-time :overlap s29p)
               (document-creation-time :overlap s29d)
               (document-creation-time :overlap s30i)
               (document-creation-time :overlap s30b)
               (document-creation-time :overlap s30z)
               (document-creation-time :overlap s31p)
               (document-creation-time :overlap s31q))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3e)
            (author :full-affirmative s3i)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3p3)
            (author :full-negative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4e)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s7l)
            (author :full-affirmative s7v)
            (author :full-affirmative s7e)
            (author :full-negative s8p)
            (author :full-affirmative s8l)
            (author :full-affirmative s8c)
            (author :full-affirmative s9a)
            (author :full-affirmative s9p)
            (author :full-affirmative s9f)
            (author :full-affirmative s10j)
            (author :full-affirmative s10q)
            (author :full-affirmative s10c)
            (author :partial-negative s10s)
            (author :full-affirmative s10x)
            (author :full-negative s10l)
            (author :full-affirmative s10m)
            (author :full-affirmative s10k)
            (author :full-affirmative s11d)
            (author :full-affirmative s11s)
            (author :full-affirmative s11b)
            (author :full-affirmative s11b2)
            (author :full-affirmative s12p)
            (author :full-affirmative s12g)
            (author :full-affirmative s12g2)
            (author :full-affirmative s13l)
            (author :full-affirmative s13g)
            (author :full-affirmative s13i)
            (author :full-affirmative s13f)
            (author :full-affirmative s13k)
            (author :full-affirmative s13d)
            (author :full-affirmative s13x)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14d)
            (author :full-affirmative s15p)
            (author :full-affirmative s15z)
            (author :full-affirmative s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16e)
            (author :full-affirmative s16w)
            (author :full-affirmative s16f)
            (author :full-affirmative s16k)
            (author :full-affirmative s17g)
            (author :full-affirmative s17t)
            (author :full-affirmative s17m)
            (author :full-affirmative s17b)
            (author :full-affirmative s17bo)
            (author :full-affirmative s17i)
            (author :full-affirmative s17j)
            (author :full-affirmative s17j2)
            (author :full-affirmative s17mk)
            (author :full-affirmative s17ra)
            (author :full-affirmative s17cz)
            (author :full-affirmative s18d)
            (author :full-affirmative s18p)
            (author :full-affirmative s18f)
            (author :full-affirmative s19a)
            (author :full-affirmative s19g)
            (author :full-affirmative s20p)
            (author :full-affirmative s20k)
            (author :full-affirmative s20b)
            (author :full-affirmative s21q)
            (author :full-affirmative s21c)
            (author :full-affirmative s22p)
            (author :full-affirmative s22g)
            (author :full-affirmative s22f)
            (author :full-affirmative s23p)
            (author :full-negative s23k)
            (author :full-affirmative s24p)
            (author :full-affirmative s24g)
            (author :full-affirmative s24h)
            (author :full-affirmative s24q)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26h)
            (author :full-affirmative s26j)
            (author :full-affirmative s26f)
            (author :full-affirmative s27z)
            (author :full-affirmative s27g)
            (author :full-affirmative s27m)
            (author :full-affirmative s28p)
            (author :full-affirmative s28i2)
            (author :full-affirmative s28i3)
            (author :full-affirmative s28r)
            (author :full-affirmative s28z)
            (author :full-affirmative s29p)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s30u)
            (author :full-affirmative s31p)
            (author :full-affirmative s31q)
            (author :full-affirmative s31b))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c2)
            (s4c2 :same-entity s5c)
            (s5c :same-entity s6t)
            (s5w :same-entity s7w)
            (s7w :same-entity s8t)
            (s8t :same-entity s9w)
            (s9w :same-entity s10v)
            (s2c0 :same-entity s11g)
            (s9ab :same-entity s10cc)
            (s10cc :same-entity s11ct)
            (s11ct :same-entity s12t2)
            (s11gt :same-entity s12t)
            (s12cc :same-entity s13c)
            (s12cc2 :same-entity s14x)
            (s2c :same-entity s4c)
            (s4c :same-entity s12cc2)
            (s13c :same-entity s14c)
            (s14c :same-entity s16d)
            (s16d :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22c :same-entity s23t)
            (s23t :same-entity s25c)
            (s25c :same-entity s26c)
            (s26c :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s14g :same-entity s16x)
            (s16x :same-entity s24x)
            (s14x :same-entity s18x)
            (s18x :same-entity s21x)
            (s14r :same-entity s15r)
            (s6g :same-entity s9c)
            (s9c :same-entity s12c)
            (s12c :same-entity s16r)
            (s16r :same-entity s19r)
            (s19r :same-entity s22r)
            (s22r :same-entity s27r)
            (s2g :same-entity s2c)
            (s1k :same-entity s10ca)
            (s2pv :same-entity s7p)
            (s7p :same-entity s10p)
            (s10p :same-entity s13p)
            (s8x :same-event s8c)
            (s9a :same-event s20s)
            (s20s :same-event s23s)
            (s9a :same-event s23s)
            (s22g :same-event s24g)
            (s22b :same-entity s24b)
            (s22h :same-entity s23b2)
            (s6q :same-event s20k)
            (s3m :same-entity s25m)
            (s3h :same-entity s24c2)
            (s12j :subset-of s11d)
            (s11b :subset-of s12j)
            (s11b2 :subset-of s12j)
            (s17ya :same-entity s17im)
            (s25d :same-entity s26d)
            (s28x :same-entity s29j)))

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
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视台 :place country; 广播-01 :temporal 时段; 时段 :mod 大部分; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language ... (1 more)
  you have, the gold does not: 电视台 :mod 收费; 收费; 电视台 :mod country; 广播-01 :duration 时段; 时段 :quant 大部分; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language; 设-01 :aspect habitual
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部; 设-01 :ARG3 city; 设-01 :aspect performance
  you have, the gold does not: have-org-role-92 :ARG2 股东; have-org-role-92; have-org-role-92 :ARG1 台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; 总部 :possessor company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 播放-01 :ARG0 频道; 播放-01 :manner 标清; 播放-01 :ARG0 broadcast-program; 播放-01 :manner 高清; and :op2 接收-01; 接收-01 :ARG1 频道; 接收-01 :medium or; or; or :op1 电视; or :op2 电视; or :op3 电视; and :op3 播放-01; 播-01 :aspect habitual; 启-01 :aspect performance ... (3 more)
  you have, the gold does not: and :op2 identity-91; 播放-01 :ARG1 频道; 播放-01 :medium 标清; 播放-01 :medium 高清; identity-91 :mod 分别; 分别; and :op3 接收-01; 接收-01 :ARG1 前者; 前者; 接收-01 :medium and; and; and :op1 电视; and :op2 电视; and :op3 电视 ... (13 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: and :op1 不同-01; 不同-01; 不同-01 :ARG0 and; 频道 :part company; identity-91 :ARG1 频道; company :part 频道; 不同-01 :aspect state; 播放-01 :ARG0 频道; 设-01 :ARG0 频道; 版 :mod country-region; country-region; country-region :name name; name; name :op1 "加东" ... (5 more)
  you have, the gold does not: and :op1 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG0 and; 频道 :possessor company; 频道 :possessor company; identity-91 :ARG1 company; 同-01 :aspect state; 播放-01 :ARG0 company; 播放-01 :ARG1 频道; 播放-01 :manner 各自; 各自; 设-01 :ARG0 company; 版 :mod 加东 ... (3 more)
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可; 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; identity-91 :ARG2 organization; organization; organization :name name; 获-01 :temporal date-entity; 获-01 :aspect performance; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual ... (2 more)
  you have, the gold does not: and :op2 发放-01; identity-91 :ARG2 government-organization; government-organization; government-organization :name name; 发放-01 :ARG2 台; 发放-01 :temporal date-entity; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :aspect performance; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; name :op1 "甘比街"; road :place city; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 广播范围; 广播范围; 广播范围 :possessor company; 社群 :mod 族裔; 总部 :possessor company; name :op1 "市甘比街"; city :part road
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户
  you have, the gold does not: 来自-01 :ARG1 收费; 收费; 收费 :mod 户; 户; 户 :mod 定义; 定义
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 收费-01 :ARG0 电视; 收费-01; 予-01 :ARG0 当局; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province; province :name name; 简称-01 :ARG1 company; 简称-01; 简称-01 :ARG2 name; name :op1 中文 ... (6 more)
  you have, the gold does not: 电视 :mod 收费; 收费; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 company; company; company :name name; name :op1 "「"; name :op2 "中文"; name :op3 "电视"; name :op4 "」"; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person ... (5 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 牌照 :mod 电视; 电视; 电视 :medium language; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01; 落地-01 :ARG0 company; 落地-01 :place province; 落地-01 :aspect performance ... (24 more)
  you have, the gold does not: have-reason-91 :ARG1 加入-02; 限制-01 :ARG0 条款; 限制-01; 限制-01 :ARG1 台; 台; 台 :mod 该; 该; 限制-01 :ARG2 落地-00; 落地-00; 落地-00 :polarity -; 落地-00 :ARG0 台; 落地-00 :place province; 落地-00 :temporal 内; temporal-quantity :mod 后 ... (33 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG1 and; and :op1 斥资-01; monetary-quantity :quant 9250000; 斥资-01 :aspect performance; 收购-01 :aspect performance; 收购-01 :instrument monetary-quantity; monetary-quantity :quant 3800000
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG1 斥资-01; 斥资-01 :ARG0 and; 收购-01 :ARG0 and; monetary-quantity :quant 万; 万; 万 :quant 925; 斥资-01 :aspect process; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG0 and; 收购-01 :extent monetary-quantity; monetary-quantity :quant 万 ... (5 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 改组-01 :ARG0 台; 台; 台 :quant 2; and :op3 改组-01; 属-02 :aspect state; and :op4 改组-01; 改组-01; 属-02 :aspect state; 改组-01 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 批准-01; consecutive :op2 and; and :op1 改组-01
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 服务-01 :medium 语言; 语言 :mod 主要; 开始-01 :ARG0 company; company ... (6 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 以内; 限于-01 :temporal 后; 限于-01 :mod 继续; 继续; 限于-01 :aspect state; 服务-01 :ARG1 语言; 服务-01 :mod 主要; 播放-01 :aspect process; 开始-01 :aspect performance; but-91 :ARG2 制作-01 ... (4 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :purpose 发展-05; 发展-05 :ARG0 company
  you have, the gold does not: 售-01 :purpose 发展-05
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 加入-02 :ARG0 company; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视
  you have, the gold does not: 转型-01 :source 台; 台; 台 :mod 电视; 电视 :mod 有线; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91 :ARG1 告吹-00; 告吹-00; 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG2 and; 听证会 :mod government-organization; and :op3 have-reason-91; have-reason-91 :ARG1 告吹-01; 告吹-01; 告吹-01 :ARG0 计划; 告吹-01 :aspect performance; have-reason-91 :ARG2 表示-01
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :ARG1 company; 频道 :medium language; 转移-01 :ARG2 移民; name :op1 "香港"; 转移-01 :ARG3 and; 移民 :mod country-region; 讲-01 :ARG0 and; 电视台 :place country-region; 电视台 :place country-region; and :ARG0 移民; 操-01 :reason 来自-01; 来自-01 :ARG0 移民; and; country-region ... (3 more)
  you have, the gold does not: 改革-01 :ARG0 company; 频道 :mod language; 转移-01 :source 移民; 移民 :mod 香港; 香港; 转移-01 :end-state and; 讲-01 :ARG0 移民; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 l17; 讲-01 :aspect state; 改为-01 :ARG1 company; 播放-01 :ARG0 company; 电视台 :mod country-region ... (3 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; city; city :name name; 移民 :medium language; name :op1 "香港"; name :op2 "亚洲"; name :op3 "电视"; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "电视" ... (4 more)
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 香港; 移民 :mod language; name :op1 "亚洲"; name :op2 "电视"; company :place country-region; country-region; country-region :name name
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 地区性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 播放-01 :aspect habitual; date-entity :year 2001
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播放-01 :aspect process; date-entity :year 同年; 同年
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: city :place country-region; 总部 :possessor 该台; 该台; 属-02 :ARG1 company; 属-02 :aspect state; 旧址 :place road; road :place city; 采用-01 :ARG1 用具; 用具; 摄影 :instrument 用具; 摄影; 用具 :mod 数码制式; 数码制式
  you have, the gold does not: 总部 :possessor 台; 台; 台 :mod 该; 该; country-region :part city; 属-02 :ARG1 building; road :part 旧址; city :part road; 采用-01 :ARG0 台; 采用-01 :ARG1 摄影用具; 摄影用具; 摄影用具 :mod 制式; 制式; 制式 :mod 数码 ... (1 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 另一条; 另一条; 申请-01 :mod 名义; 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "「"; name :op2 "Talentvision" ... (3 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 启-01 :ARG0 台; 台; 台 :mod 该; 该; 启-01 :mod 能; 能; 启-01 :aspect process
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :ARG0 company; name :op1 "Talentvision"; name :op2 "II"; 播-01 :aspect habitual; date-entity :year 2013; 启-01 :mod 名义; 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: name :op1 "「"; name :op2 "Talentvision"; name :op3 "II"; name :op4 "」"; 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "「"; name :op2 "城市"; name :op3 "2"; name :op4 "高清" ... (7 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 电视剧 :quant 3
  you have, the gold does not: and :op1 播放-01; 电视剧 :quant 三; 三; and :op2 购自-01; and
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :quant 3; 电视剧 :unit 件; 件; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and; and :op1 东; 东 ... (7 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :quant 三; 三; 电视剧 :unit 文件; 文件; 电视剧 :mod 该; 该; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸; 两岸 ... (9 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :place 海外; 购入-01 :aspect performance
  you have, the gold does not: 满足-01 :ARG0 company; 制作-01 :mod 本地; 制作-01 :aspect state; 满足-01 :aspect process; 自制-01 :aspect habitual; 购入-01 :ARG0 company; 购入-01 :source 海外; 购入-01 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91 ... (23 more)
  you have, the gold does not: 播放-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :mod 自制; 自制; 新闻节目 :possessor company; identity-91 :ARG1 新闻节目; identity-91 :ARG2 show; name :op1 "《"; name :op2 "晚间"; name :op3 "新闻"; name :op4 "》"; 播放-01 :temporal date-entity; date-entity :dayperiod 每晚; 每晚 ... (21 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; name :op1 "时代坊"; building :place city; city; city :name name; name :op1 "列治文"; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; building :part 直播室; name :op1 "列治文时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (6 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列 ... (4 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; date-entity :time h10m00; h10m00; date-entity :time h12m00; h12m00; 介乎-01 :aspect state; and :op2 介乎-01; date-entity :time h01m30; h01m30; date-entity :time h04m00; h04m00; and :aspect state
  you have, the gold does not: 时段 :mod 节目; date-entity :time None; None; date-entity :time None; None; 介乎-01 :aspect habitual; and :op2 播放-01; 播放-01 :temporal 介乎-01; date-entity :time None; None; date-entity :time None; None; 介乎-01 :aspect habitual; 播放-01 :mod 则 ... (1 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (台(s2) :same-entity 台(s3)); (document-creation-time :overlap 不同-01(s4)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (author :full-affirmative 不同-01(s4)) ... (206 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (company(s2) :same-entity company(s2)); (city(s2) :same-entity city(s2)); (document-creation-time :overlap 设有-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (company(s1) :same-entity 台(s3)); (document-creation-time :overlap 同-01(s4)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (author :full-negative 同-01(s4)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :contained 发放-01(s6)); (创办-01(s6) :before 发放-01(s6)); (发放-01(s6) :before 启-01(s6)); (author :full-affirmative 启-01(s6)); (document-creation-time :before 服务-01(s7)); (document-creation-time :before 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (document-creation-time :before 来自-01(s8)); (date-entity(s8) :contained 取消-01(s8)); (台(s6) :same-entity 台(s8)) ... (118 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视台 :place country; 设-01 :ARG1 and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language; 设-01 :aspect state
  you have, the gold does not: 电视台 :mod 收费; 收费; 电视台 :mod country; 设-01 :ARG0 company; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language; 设-01 :aspect habitual
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; 设-01 :aspect performance
  you have, the gold does not: have-org-role-92 :ARG2 股东; have-org-role-92; have-org-role-92 :ARG1 该台; 该台; identity-91 :ARG2 子公司; 子公司; 子公司 :possessor company; 总部 :possessor company; 设-01 :aspect state; 设-01 :ARG0 company; 设-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 台 :mod 该; 该; 设有-01 :ARG1 频道; 台; 播放-01 :ARG0 频道; 播放-01 :manner 标清; and :op2 broadcast-program; 播放-01 :ARG0 broadcast-program; 播放-01 :manner 高清; 设有-01 :temporal 现时; 设有-01 :aspect state ... (13 more)
  you have, the gold does not: and :op1 设-01; 设-01; 设-01 :ARG0 该台; 该台; 设-01 :ARG1 频道; 设-01 :temporal 现时; 设-01 :aspect state; and :op2 identity-91; 播放-01 :ARG1 频道; 播放-01 :medium 标清; and :op2 频道; 频道; identity-91 :ARG1 频道; identity-91 ... (17 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: and :op1 不同-01; 不同-01; 不同-01 :ARG0 and; 频道 :part company; identity-91 :ARG1 频道; company :part 频道; 不同-01 :aspect state; 设-01 :ARG0 频道; 设-01 :aspect state
  you have, the gold does not: and :op1 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG0 and; 频道 :possessor company; identity-91 :ARG1 company; 频道 :possessor company; 同-01 :aspect state; 播放-01 :manner 各自; 各自; 设-01 :aspect habitual
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city; 追溯-02 :mod 可; 可
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG1 台; 台; 台 :mod 该; 该; and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; identity-91 :ARG2 organization; organization; organization :name name; 获-01 :temporal date-entity; 获-01 :aspect performance; and :op3 启-02 ... (6 more)
  you have, the gold does not: 创办-01 :ARG1 该台; 该台; and :op2 发放-01; identity-91 :ARG2 government-organization; government-organization; government-organization :name name; 发放-01 :ARG2 该台; 发放-01 :temporal date-entity; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 启-01 :temporal 同年; 同年; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 服务-01 :aspect habitual; name :op1 "甘比街"; road :place city; city; city :name name; name; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 社群 :mod 族裔; 服务-01 :aspect state; 总部 :possessor company; name :op2 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 允许-01 :ARG2 播放-01; 播放-01 :ARG0 台; 播放-01 :aspect process; 来自-01 :ARG1 收费-01; 收费-01; 收费-01 :ARG3 定义户; 定义户
  you have, the gold does not: 允许-01 :ARG1 播放-01; 播放-01 :ARG0 该台; 该台; 播放-01 :aspect habitual; 来自-01 :ARG1 收费; 收费; 收费 :mod 户; 户; 户 :mod 定义; 定义
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 收费-01; 予-01 :ARG0 当局; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province; province :name name; 简称-01 :ARG1 company ... (10 more)
  you have, the gold does not: 电视 :mod 收费; 收费; 电视 :mod 中文; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 company; company ... (3 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 牌照 :mod 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company; 限制-02 :ARG2 落地-01; 落地-01; 落地-01 :ARG0 company; 落地-01 :place province ... (40 more)
  you have, the gold does not: have-reason-91 :ARG1 加入-02; 限制-01 :ARG0 条款; 限制-01; 限制-01 :ARG1 落地-00; 落地-00; 落地-00 :polarity -; 落地-00 :ARG0 该台; 该台; 落地-00 :place province; 落地-00 :temporal 内; temporal-quantity :mod 后; 后; 后 :op1 启-01; 启-01 ... (42 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; and :op1 company; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 商人; and :op2 company; 宣布-01 :ARG1 and; and; and :op1 斥资-01; monetary-quantity :quant 9250000; 斥资-01 :aspect performance; 收购-01 :instrument monetary-quantity; monetary-quantity :quant 3800000
  you have, the gold does not: and :op1 宣布-01; 宣布-01 :ARG0 company; individual-person :mod 商人; 宣布-01 :companion company; 宣布-01 :ARG1 斥资-01; monetary-quantity :quant 万; 万; 万 :quant 925; 斥资-01 :aspect process; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992; 收购-01 :ARG2 monetary-quantity; monetary-quantity :quant 万 ... (4 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 改组-01 :ARG0 台; 台; 台 :quant 2; 改组-01 :temporal 随后; and :op3 改组-01; 属-02 :aspect state; and :op4 改组-01; 改组-01; 属-02 :aspect state; 改组-01 :aspect performance
  you have, the gold does not: and :op2 and; and; and :temporal 随后; and :op1 改组-01; 改组-01 :mod 亦; 亦
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 继续-01 :temporal 后; 服务-01 :medium 语言; 语言 :mod 主要; 开始-01 :ARG0 company; company ... (6 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 以内; 限于-01 :mod 继续; 继续; 限于-01 :temporal 后; 限于-01 :aspect state; 服务-01 :ARG1 语言; 服务-01 :ARG0 company; 服务-01 :mod 主要; 播放-01 :aspect process; 开始-01 :aspect performance ... (5 more)
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 售-01 :ARG0 company; 计划-01 :purpose 发展-05; 发展-05 :ARG0 company
  you have, the gold does not: 售-01 :purpose 发展-05
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; and :op1 转型-01; 转型-01; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 转型-01 :end-state 频道; 转型-01 :aspect process; 加入-02 :ARG0 company; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言 ... (1 more)
  you have, the gold does not: and :op1 转型-03; 转型-03; 转型-03 :ARG1 thing; 转型-03 :source 台; 台; 台 :mod 电视; 电视 :mod 有线; 转型-03 :end-state 频道; 转型-03 :aspect process; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :ARG0 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 听证会 :place government-organization
  you have, the gold does not: but-91; but-91 :ARG2 and; 听证会 :mod government-organization; and :op3 have-reason-91; 告吹-00 :ARG1 计划; 告吹-00 :aspect performance; have-reason-91 :ARG2 表示-01
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :ARG1 company; and :op2 转型-01; 转型-01; 转型-01 :ARG0 company; 转型-01 :temporal date-entity; 转型-01 :end-state 频道; 频道 :mod 全; 频道 :medium language; 转型-01 :aspect performance; 转移-01 :ARG2 移民; 移民 :mod country-region; name :op1 "香港"; 转移-01 :ARG3 and; 移民 :mod country ... (28 more)
  you have, the gold does not: 改革-01 :ARG0 company; and :op2 转型-03; 转型-03; 转型-03 :ARG1 company; 转型-03 :end-state 频道; 频道 :mod 普通话; 普通话; 普通话 :mod 全; 转型-03 :temporal date-entity; 转型-03 :aspect performance; 转移-01 :source 移民; 移民 :mod 香港; 香港; 转移-01 :goal and ... (12 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; language; language :name name; name; name :op1 "粤语"; 节目 :quant 部分; 部分 ... (12 more)
  you have, the gold does not: 顶替-01 :ARG0 company; 顶替-01 :ARG1 市场; 市场 :possessor 移民; 移民 :mod 香港; 香港; 移民 :mod 粤语; 粤语; 节目 :quant 小部分; 小部分; name :op1 "亚洲"; name :op2 "电视"; company :mod 香港; 香港; 调往-01 :purpose 播放-01
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :place 地区性; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 改为-01 :ARG2 电视; 电视 :mod 全国性
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 开始-01 :ARG0 company; date-entity :year 2001
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; 迁至-01 :ARG2 building; 属-02 :ARG1 company; 属-02 :aspect state; 迁至-01 :source 旧址; 旧址; 旧址 :place road; name :op1 "百老汇"; name :op2 "西街"; road :place city; city; city :name name; name ... (1 more)
  you have, the gold does not: 总部 :mod city; country-region :part city; 迁至-01 :source 址; 址; 址 :mod 旧; 旧; 址 :place road; name :op3 "百老汇"; name :op4 "西街"; 迁至-01 :goal building; 属-02 :ARG1 building; 采用-01 :ARG0 该台; 用具 :mod 摄影
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 另一条; 另一条; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: and; and :op1 申请-01; 频道 :mod 另; 另; 频道 :quant 1; 频道 :unit 条; 条; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II" ... (3 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 批-01 :mod 曾; 曾; 启-01 :ARG0 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 播-01 :ARG0 该台; 启-01 :aspect process
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 创办-01 :ARG0 company; and :op2 批-01; and :op3 启-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: consecutive; consecutive :op1 申请-01; consecutive :op2 批-01; 批-01 :ARG1 申请-01; 申请-01; consecutive :op3 启-01; 启-01 :manner 名义; 名义 :mod broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台" ... (2 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 购自-01 :aspect performance
  you have, the gold does not: and :op1 播放-01; and :op2 购自-01; and; 购自-01 :aspect habitual
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :quant 3; 电视剧 :unit 件; 件; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and :op1 东; 东; and :op2 西; 西 ... (4 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :quant 三; 三; 电视剧 :unit 文件; 文件; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西; 东西 ... (4 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 满足-01 :ARG2 条款; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :place 海外; 购入-01 :aspect performance
  you have, the gold does not: 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 条款 :mod 制作; 制作; 制作 :mod 本地; 满足-01 :aspect process; 自制-01 :aspect habitual; 购入-01 :source 海外; 购入-01 :aspect habitual
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; name :op1 "晚间"; name :op2 "新闻"; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 新闻; 自制-01 :ARG1 节目; 自制-01 :ARG0 company; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; rate-entity-91 ... (15 more)
  you have, the gold does not: 播放-01 :ARG1 新闻节目; 新闻节目; 自制-01 :ARG1 新闻节目; 自制-01 :aspect habitual; identity-91 :ARG1 新闻节目; identity-91 :ARG2 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "《"; name :op2 "晚间"; name :op3 "新闻"; name :op4 "》"; 新闻节目 :possessor company; 播放-01 :frequency 每晚 ... (24 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (12 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 引入-01 :aspect habitual; and :op2 播出-00; 播出-00; 播出-00 :ARG1 新闻节目; 播出-00 :temporal 时间; 时间 ... (5 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :possessor company; date-entity :time h10m00; h10m00; date-entity :time h12m00; h12m00; 介乎-01 :aspect state; 介乎-01 :ARG0 节目; date-entity :time h01m30; h01m30; date-entity :time h04m00; h04m00; and :aspect state
  you have, the gold does not: 时段 :mod 节目; 时段 :possessor company; date-entity :time None; None; date-entity :time None; None; 介乎-01 :aspect habitual; 介乎-01 :ARG0 播放-01; date-entity :time None; None; date-entity :time None; None; 介乎-01 :aspect habitual
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (identity-91(s2) :overlap 设-01(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (台(s2) :same-entity 台(s3)); (document-creation-time :overlap 不同-01(s4)); (不同-01(s4) :overlap 播放-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (author :full-affirmative 不同-01(s4)) ... (193 more)
  you have, the gold does not: (document-creation-time :overlap 广播-01(s1)); (document-creation-time :overlap 设-01(s1)); (document-creation-time :overlap 设-01(s2)); (document-creation-time :overlap 设-01(s2)); (company(s1) :same-entity 该台(s2)); (股东(s2) :same-entity company(s2)); (document-creation-time :overlap 设-01(s3)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 接收-01(s3)); (document-creation-time :overlap 播放-01(s3)); (author :full-affirmative 设-01(s3)); (该台(s2) :same-entity 该台(s3)); (document-creation-time :overlap 同-01(s4)); (document-creation-time :overlap 播放-01(s4)); (document-creation-time :overlap 设-01(s4)); (author :full-negative 同-01(s4)); (该台(s3) :same-entity company(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :contained 创办-01(s6)); (date-entity(s6) :contained 发放-01(s6)); (date-entity(s6) :contained 启-01(s6)); (author :full-affirmative 启-01(s6)); (company(s5) :same-entity 该台(s6)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (当年(s8) :overlap 来自-01(s8)); (date-entity(s8) :contained 取消-01(s8)) ... (133 more)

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
