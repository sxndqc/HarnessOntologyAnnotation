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
- **Never invent concepts or placeholders.** For example, `have-reason-91-placeholder` is not allowed. Every concept must be one of these:
  - a real word;
  - a PropBank sense;
  - an abstract concept from the specification;
  - one of the gold's devices listed in these notes (implicit-argument, geographical-coordinate-entity).
- **Every variable you reference must be defined in that sentence.** A run wrote `:ARG1 l17` with no l17 node: write the variable of the earlier node.
- **Senses: always run the lookup, and use `-01` (or the right sense) whenever PropBank has the lemma.**
  - 限于:
    - 限于-01 (ARG0 theme, ARG1 range): X 的 广播 范围 限于 卑诗省 → (限于-01 :ARG0 (广播-01 :ARG0 X) :ARG1 province); the gold made 广播 范围 the event 广播-01.
    - 限于-02 (ARG0 thing limited, ARG1 range, ARG2 predicate): 城市 电视 继续 限于 卑诗省 以内 广播 → (继续-01 :ARG1 (限于-02 :ARG0 company :ARG1 (以内 :op1 province) :ARG2 (广播-01 :ARG0 company))).
  - 服务-01, 来自-01 (ARG0 the thing, ARG1 the source), 发放-01, 引入-01, 担任-01, 满足-01, 顶替-01, 改革-01, 介乎-01, 迎合-01, 配合-01, 采用-01, 无意-01, 入学-01, 别具一格-01, 不得人心-01, 好玩-01, 连线-01.
  - 设有-01: ARG0 agent, ARG1 thing set up, ARG2 location. 设 / 设于 → 设-01 (ARG1 thing, ARG3 location).
  - 转型 为 Y → 转型-01 :ARG0 the thing :end-state Y (:source for 从 X).
  - 不同 → 不同-01 :ARG0 the things compared (the last gold). The earlier gold wrote 同-01 :polarity -; both are accepted.
  - 收礼-01, 半倒-01, 促进-01, 做好-01, 倒塌-01, 罹难-01, 受伤-01, 身亡-01 (the one who dies or is injured is :ARG0).
  - 死亡-01: ARG0 the cause, ARG1 the one who dies. 因 营养不良 或 脱水 而 死亡 → (死亡-01 :ARG0 (or :op1 营养不良-01 :op2 脱水-01) :ARG1 (人 :quant 31)).
  - Senses from news documents:
    - 事发-01, 犯下-01, 以为-01, 用于-01, 击毁-01, 追杀-01, 逃命-01, 按照-01;
    - 混入-01 (ARG0 the one who slips in, ARG1 where), 混-03 (sneak in);
    - 移送-01 (ARG0 agent, ARG1 theme, ARG2 destination);
    - 驶离-01 (ARG2 the place left);
    - 裁决-01 (临时 裁决 is an event);
    - 简称-01 (ARG1 the full name, ARG2 the abbreviation);
    - 用以-01 (ARG0 thing used, ARG1 purpose);
    - 遭到-01 (ARG0 the sufferer, ARG1 what is suffered; 遭到 冲击 → :ARG1 (冲击-01));
    - 予以-01 (ARG0 agent, ARG1 the act).
  - 运 to a destination → 运-02 (ARG1 thing, ARG2 destination). 运回 → 运回-01.
  - 作为 "X serves as Y" (将 粮食 作为 武器) → 作为-02 :ARG0 粮食 :ARG1 武器.
  - 要求:
    - 要求 X 做 Y → 要求-02 (ARG1 X, ARG2 act);
    - 要求 + act only → 要求-01 :ARG1 act.
  - 加入:
    - 加入-01 = join (加入 队伍 / 组织; ARG0 joiner, ARG1 group);
    - 加入-02 = add something into something (ARG0 agent, ARG1 theme, ARG2 what it is added into).
  - 追溯-02 (ARG0 thing, ARG1 what it goes back to). 属-02 (ARG0 owner, ARG1 what belongs).
  - More roles:
    - 定价-01: ARG0 the thing priced, ARG1 the price.
    - 下跌-01: ARG0 the thing, ARG1 the extent.
    - 搭载-01: ARG0 carrier, ARG1 what it carries.
    - 配有-01: ARG0 thing equipped, ARG1 equipment.
    - 提及-01: ARG0 agent, ARG1 thing mentioned, ARG2 the text where it is mentioned.
    - 导致-01: ARG0 cause, ARG1 result.
    - 痛苦-01: ARG0 the one suffering, ARG1 the cause.
    - 给-01: ARG0 giver, ARG1 thing given, ARG2 receiver.
    - 组成-01: ARG0 the whole, ARG1 its parts.
  - 视 X 为 Y → 视-02 (ARG0 considerer, ARG1 X, ARG2 Y).
  - 批准 X 为 / 做 Y → 批准-02; plain 批准 X → 批准-01.
  - 当选-01: ARG0 the person elected, ARG1 the position.
  - 令-01: ARG0 causer, ARG1 causee, ARG2 predicate.
  - 允许-01: ARG0 allower, ARG1 allowed party, ARG2 the allowed act.
  - Earlier documents: 指出-01, 开火-01, 投诉-01, 饶恕-01, 行动-01, 援助-01, 空袭-01, 袭击-01, 废除-01, 执政-01, 同-01.
  - Weather and disaster vocabulary:
    - 隔-01: ARG0 the thing separated, ARG1 what separates.
    - 开往-01: ARG0 the vehicle, ARG1 the source, ARG2 the goal.
    - 残留-01, 倾泻-01 (ARG1 what pours), 浸-01 (ARG2 what it is soaked in), 政变-01, 至今-01, 精良-01, 开小差-01, 提早-01 (ARG2 the amount), 联合-01, 控制-01.
    - 降 暴雨 → 降-01 :ARG1 暴雨.
  - 形容 X 是 / 为 Y → 形容-03 (:ARG0 describer, :ARG1 X, :ARG2 Y). Plain 形容 X → 形容-01.
  - Use `-00` only after the lookup comes back empty:
    - 遇袭-00, 送院-00, 停驶-00, 失联-00, 移除-00, 外宿-00, 诉-00, 穿着-00, 建坊-00, 回放-00, 开考-00, 重考-00, 染疫-00, 奏请-00;
    - 相隔-00 (ARG0 one place, ARG1 the other, ARG2 the distance);
    - 葬-00 (ARG0 the buried);
    - 不战而降-00 (one node);
    - 告吹-00 (the gold wrote -00; ARG0 the plan).
  - Use the lemma as written when PropBank has it: 改为-01 (not 改-01; ARG1 thing changed, ARG2 what it becomes), 写道-01, 购自-01, 迁至-01, 自制-01, 致力于-01.
- **Space-separated tokens whose joined form PropBank has become one node.** Look up the joined form. This is the only exception to the rule against joining tokens.
  - 贴 出 → 贴出-01; 营养 不 良 → 营养不良-01; 不治 身亡 → 不治身亡-01 (ARG0 the dead; no 治 node).
  - 放 上 → 放上-01 :ARG1 thing :place (X :direction (上)).
- **A verb compound that PropBank lacks, but whose verb part it has, becomes that verb.**
  - 获批 → 批-01. A subject noun 申请 is the bare noun: 申请 获批 → (批-01 :ARG1 (申请)), not 申请-01.
  - 批予 → (批-01 :ARG1 (予-01 :ARG2 recipient)).
  - 售予 → 售-01 :ARG2 buyer.
  - 掉往 / 调往 → 调往-01.
  - 启播 → (启-01 :ARG1 (播-01 :aspect habitual)). With the station as agent → (启-02 :ARG0 台 :ARG1 (播-01)).
  - Flood nouns:
    - 水浸 → `(浸-01 :ARG2 (水))`;
    - 山泥 倾泻 → `(倾泻-01 :ARG1 (山泥))`.
  - Do not split other single noun tokens.
- **获 + agent + verb (获 X 发放 / 指定 / 批准) → 获-01 is the predicate:**
  - 该台 获 CRTC 发放 牌照 → (获-01 :ARG0 台 :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 org)));
  - 获 以色列 指定 → (获-01 :ARG0 道路 :ARG1 (指定-01 :ARG0 country)).
  - Both runs made 发放-01 the predicate.
- **Light verbs: 进行 / 做出 + an eventive noun → the noun's event is the predicate, and the light verb gets no node.**
  - 进行 分析 → 分析-01; 进行 改组 / 改革 → 改组-01 / 改革-01; 对 X 进行 袭击 → 袭击-01 :ARG1 X; 做出 决定 → 决定-01.
  - The gold keeps these verbs as predicates:
    - 予以 反击 → (予以-01 :ARG1 (反击-01));
    - 遭到 袭击 / 冲击 → (遭到-01 :ARG0 victim :ARG1 (冲击-01));
    - 获得 批准 → (获得-01 :ARG1 (批准-01));
    - 展开 调查 → (展开-01 :ARG1 …).
- **Aspectual verbs 开始 / 继续 + verb: the aspectual verb is the head of the clause.**
  - 城市 电视 开始 播放 X → (开始-01 :ARG0 company :ARG1 (播放-01 :ARG0 company …)).
  - 继续 限于 … → (继续-01 :ARG1 (限于-02 …)); 继续 逃命 → (继续-01 :ARG1 (逃命-01)).
  - Never `:mod 开始` or `:mod 继续`. Both runs wrote :mod 继续 again.
- **Chinese adjectival rolesets put the thing described as `:ARG0`.** Check the lookup each time.
  - 大-01 :ARG0 雨势; 有限-01 :ARG0 数目; 薄-01 :ARG0 坯饼; 困难-01 :ARG0 X; 相同-01 / 一样-01 / 不同-01 :ARG0 the entities compared; 安全-01 :ARG0 路线.
  - 长达-01 :ARG0 距离 :ARG1 distance-quantity; 离-02 :ARG0 车 :ARG1 位置 :ARG2 distance.
  - 容易 / 易 + verb is the predicate: (容易-01 :ARG0 学生 :ARG1 (感冒-01)).
  - Exceptions: 高-02 takes :ARG1; 少-01 takes :ARG1.
  - 位于-01 :ARG0 entity :ARG1 place. 下 暴雨 → 下-05 :ARG0 暴雨.
  - 浸泡-01 :ARG1 thing soaked :ARG2 the water.
- **Copulas and possession.**
  - 是 / 为 / 即 / 是指 (X is Y) → `identity-91` :ARG1 X :ARG2 Y. 是 指 → one identity-91.
  - An appositive, a parenthetical gloss or a name in its original language also goes through identity-91:
    - 新 时代 集团 子公司 新 时代 传媒 集团 → (company "新 时代 传媒 集团" :ARG1-of (identity-91 :ARG2 (公司 :mod 子 :part company "新 时代 集团")));
    - 人道主义 组织 世界 中央 厨房 → (org :ARG1-of (identity-91 :ARG2 (组织 :mod 人道主义))).
  - An occupation before a person's name:
    - with no organization → `(person :name … :ARG1-of (have-role-91 :ARG3 (厨师)))`;
    - the last gold also wrote (individual-person "廖黄氏" :mod (寡妇 :mod 守节)).
  - An English gloss in brackets after a Chinese term → a lowercase hyphenated concept via identity-91 (deconflicted-zone).
  - Abbreviations in brackets:
    - …（简称 UNRWA / 「中文 电视」） → `:ARG1-of (简称-01 :ARG2 (unrwa))`;
    - bare …（OCHA） / （CRTC） → `:ARG1-of (identity-91 :ARG2 (ocha))`.
    - Never make a second named company or organization for the abbreviation. Both runs did.
  - 拥有 / 具有 → `have-91`.
  - 某地 有 N 座 X → exist-91 (ARG1 place, ARG2 theme). 有 before an indefinite subject (有 学校 强制…) → `(学校 :quant (有))`.
  - 头盔 的 正面 有 荧幕 → `(have-91 :ARG1 头盔 :ARG2 荧幕 :place (正面))`.
- **Places.**
  - Nested named places, written large to small (卑诗省 大 温哥华 地区 的 列治文; 该 县 台源 镇 柳树 村) → a `:part-of` chain from the smaller: (city :part-of (local-region :part-of province)).
  - A sub-area word governing a place (各地, 南部, 中部, 北部) → `(各地 :part (country "中国"))`; 加沙 南部 的 医院 → (医院 :part (南部 :part …)).
  - 中国 各地 → the token 各地 as one node.
  - Members of a group: 车队 的 7 名 工作者 → (工作者 :part 车队).
  - A country, city or region in front of a common noun says where it is → `:place`: 加拿大 一间 电视台 → (电视台 :place country); 中国 社会 → (社会 :place country); 台湾 TVBS → (company :place country-region).
  - A country in front of a named organization or army → :possessor (美国 铸币局, 以色列 国防军).
  - Do not write `:mod country` for either.
  - X 的 位置 / 地点 where something happened → `(位置 :place-of (EVENT …))`.
- **An elided head noun → `implicit-argument`** (离 第一次 相隔 800 米 → (implicit-argument :ord (ordinal-entity :value 1))).
- **Coordinates:** 北纬 A 东经 B → `(geographical-coordinate-entity :lat A :long B)` as `:place`.
- **Prices and money.**
  - A product's price → `(装置 :ARG1-of (have-value-91 :ARG2 (monetary-quantity …)))`.
  - Digits + 万 are multiplied out: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)); 380 万元 → :quant 3800000. Never (万 :quant 925).
  - 半小时 → (temporal-quantity :quant 0.5 :unit (小时)).
- **Material:** 银质 X → `(X :material (银质))`.
- **Negation written inside a word becomes the positive predicate plus `:polarity -`.**
  - 不可 饶恕 → 饶恕-01 :polarity -; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -; 无需 上班 → (上班-01 :polarity -); 未能 启播 → 启-01 :polarity -, with no 能 node; 达不到 → 达到-01 :polarity -.
  - Exceptions: 无意-01, 不治身亡-01, 营养不良-01, 不同-01.
- **Embedded yes/no question:** 是否 X → `(truth-value :polarity-of X)`.
- **One graph per sentence line.**
  - A line with one sentence and several clauses gets one `and` (or consecutive / but-91 / contrast-91 / have-concession-91) root, with every clause under it.
  - A line with two sentences → `(and :snt1 … :snt2 …)`.
  - Never use multi-sentence and never a second top-level node.
  - Two verbs in series with one agent (考查 发现 X) → `(and :op1 (考查-01 :ARG0 org) :op2 (发现-01 :ARG0 org :ARG1 X))`, not :ARG1 or :manner.
  - and-but only for 不是 A ，而是 B.
- **Never write any of these inside sentence graphs:**
  - `:poss`, `:domain`, `:location`, `:modal-strength`;
  - `between`, `date-interval`, `relative-position`;
  - `:season` for 年底 / 初;
  - English concepts;
  - 了 / 着 / 过 as nodes;
  - an ordinal-entity or clock time without a variable;
  - `:time` outside a date-entity.
- **Every concept is a node with its own variable:** `:mod (x / 主)`, `:quant (x / 一些)`, `:time (x / h19m30)`. Only digits, `-` / `+`, quoted name strings and attribute values may stand bare.
  - `:time (h07m30)` without a variable is broken: it scored as "None".
- **Never join space-separated tokens into one concept, and never split a single token,** apart from the PropBank joined forms and the flood cases above.
  - 精确 制导 → (制导 :mod 精确); 种族 灭绝 罪 → (罪 :mod (灭绝-01 :ARG1 种族)).
  - Single tokens stay one node: 新闻节目, 该台, 两年, 今后, 各地, 数码制式, 贞节牌坊.
  - Demonstrative or quantifier + classifier tokens are split: 这种 / 这座 → `:quant (这) :unit (座)`; 每个 → `:quant (每) :unit (个)`; 一种 → `:quant (一) :unit (种)`. 这场 / 这次 / 本次 → `:mod (这场)`.
- **Classifiers become `:unit` on the counted noun, with the number as `:quant`.** Never drop the classifier.
  - 一间 电视台 → :quant 1 :unit (间); 三套 电视剧 → :quant 3 :unit (套).
  - Ordinals keep their classifier: 第三次 → `:ord (ordinal-entity :value 3 :unit (次))`.
  - 连续 3 次 空袭 → `:frequency 3 :unit (次) :manner (连续)`.
  - N 人 → `(人 :quant 17)`. A list under 遇难者 中 → include-91 :ARG2 (遇难者).
- **Numbers and measures.**
  - Simple Chinese numerals become digits (一 → 1, 三 → 3).
  - Vague amounts stay concept nodes: 数, 几, 多, 数十, 4万多, 三分之一, 大部分, 一些.
  - 约 X → `:quant (约 :op1 X)`. 至少 / 超过 / 总共 X → :mod on the noun.
  - A quantity concept is used when the measure is itself an argument, a price, a distance or a duration.
- **Frequencies.**
  - X 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`.
  - 每天 播放 两次 → `:frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
  - Plain 每天 → `:frequency (每天)`.
- **`:medium` for languages and channels:** 以 普通话 广播 → :medium (language "普通话"); 越南语 节目 → (节目 :medium language); 中文 电视 → (电视 :medium (language "中文")).
- **Discourse connectives.**
  - 但 / 但是 / 不过 / 然而 / 却 / 虽然 … 但 inside a sentence → `but-91` (:ARG1 first clause, :ARG2 the clause after 但).
  - 即使 A ，还是 B → but-91.
  - A sentence that opens with 不过 / 但 → `(but-91 :ARG2 <the whole sentence>)`.
  - Contrast without 但 (…，而 Y 则 …) → contrast-91.
  - 尽管 / 虽然 without 但 → have-concession-91.
  - A written verb 导致 / 致使 / 促使 / 令 / 使 is the predicate.
  - 因 / 因为 / 由于 X (而) inside one clause, with no such verb → `:cause X` on the result event, not have-cause-91.
    - 因为 X 而 衍生 的 产物 → (identity-91 … :cause X).
  - 由于 / 因为 A ，所以 / 因此 B (two clauses) → `have-cause-91` or `have-reason-91` (:ARG1 result B, :ARG2 cause A). Do not nest a second have-cause-91 inside it.
  - 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`.
  - Results listed after an event → `(EVENT :cause-of (and …))`.
  - 随着 X → `:temporal (随着 :op1 X)`. 例如 / 如 , S → `(have-example-91 :ARG2 S)`.
  - 除了 X 外 , (亦) Y → `(subtract-91 :ARG1 Y :ARG2 X)`.
  - 以 / 为 / 为了 / 以便 + purpose → `:purpose` on the main event: 计划 将 X 售予 Y ，以 发展 Z → (计划-01 … :purpose (发展-05 :ARG0 agent …)).
  - 在 X 的 护送 下 → `:manner (护送-01 :ARG0 X)`.
  - Successive past events (…后 …; 于是; 随即; 然后; 随后) → `consecutive`, not `and`. Do not keep 随即 / 尔后 as nodes.
  - 包括 A、B → `(X :ARG0-of (包括-01 :ARG1 (and …)))`. A、B 等 X → `(X :example (and …))`, with no 等 node.
  - 其中 N → include-91 inside the superset node.
  - 据 X 报告 (the verb is written) → the verb is the root. Bare 根据 / 据 X (的 报道) → `:ARG1-of (have-source-91 :ARG2 X)` on the reported clause.
- **Change of state:** 改组 为 Y / 转型 为 Y / 改为 → `:end-state Y`; 从 X → `:source X`. 原 属 X 的 牌照 → (牌照 :ARG0-of (属-02 :ARG1 X :mod (原))).
- **Localizers and time frames stay as Chinese concept nodes, with what they govern under `:op1`.**
  - 改组 后 → :temporal (后 :op1 (改组-01)); 卑诗省 以内 → (以内 :op1 province); 在 购买 时 → :temporal (时 :op1 …).
  - 至 / 截至 DATE → `:temporal (至 :op1 (date-entity …))`.
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - 当年 / 现时 / 当时 / 同时 / 此前 / 今后 / 当日 / 其后 / 立刻 / 后来 / 不久 → `:temporal (x / 当年)`.
- **Historical periods are `:era`, put directly on the event or entity they date (not :temporal):** 古代, 封建 时代, 明代, 清代 (在 清代 ， … → :era (清代) on the root). 民国 十三 年 十一 月 → (date-entity :era (民国) :year (十三) :month (十一)).
- **Date-entities and times.**
  - Clock times use the 24-hour clock, with a variable: 每晚 7 : 30 → `(date-entity :time (x / h19m30))`; 当晚 11 : 30 → h23m30; 零时 → h00m00.
  - 介乎 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time (x / h10m00)) :op2 (date-entity :time (y / h12m00))) :aspect state)`.
  - 同年 → the year itself (`:year 2001`) or a re-entrancy to that sentence's date-entity. Never `:year (同年)`.
  - Weekday and season are Chinese concept nodes: `:weekday (星期六)`, `:season (秋季)`.
- **Named entities.**
  - One `:opN` per token of the name. Never glue tokens into one string.
  - Quotation marks “ ” and 「 」 are not name tokens. 《 》 around titles may be kept.
  - A trailing generic word that is part of the name is kept: "大" "温哥华" "地区"; "花莲" "县"; "1027" "行动".
  - An office name written with its whole administrative chain in one run (中华 人民 共和国 湖南省 衡阳县 文物局) → one government-organization name with one :op per token.
  - 以军 / 以方 → `(军队 :possessor (country "以色列"))`, or the country node itself for 以方.
- **Named-entity types used by the gold:**
  - TV stations, media groups and tech firms → `company`. 城市 2 高清 台, Talentvision II, TV shows → `broadcast-program`. News outlets → `newspaper`.
  - Legislatures, commissions and authorities (CRTC, 国会, 港府, 铸币局, 礼部) → `government-organization`. 天文台, 国家 行政 委员会, 红 新月 会 → `organization`. UN bodies → `international-organization`.
  - Armies:
    - 缅军, 缅甸 国防军, 若开 军 → `military`;
    - 以色列 国防军, 哈马斯 → `armed-organization`.
  - Named operations: 1027 行动 → `war`; 阿克萨 洪水 行动 → `event`.
  - Other types:
    - 梵蒂冈 → country; 天主教 → religious-organization; parties → political-party;
    - products → product; festivals → festival; diseases → disease; earthquakes → earthquake; storms → natural-disaster;
    - roads → road; rail lines → railway-line; stations → station; hospitals → facility; parks → park.
  - Regions:
    - 台湾, 中国 大陆, 香港, 加东, 加西 → country-region;
    - 加沙 → local-region;
    - 中国, 美国, 加拿大 → country;
    - cities → city; provinces → province; counties → county; districts → city-district.
  - Nationality: X 籍 / X 人 → `(nationality :name "X")`.
- **Roles and relations.**
  - A title before a name (教宗 方济各, 四川 高等 检察厅 检察长 黄绶) → `(person :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`.
  - A title noun with no person named → `(法官 :ARG3-of (have-org-role-92 :ARG2 org))`.
  - 该台 的 最大 股东 → (股东 :ARG2-of (have-org-role-92 :ARG1 台)).
  - Staff: (人员 :ARG0-of (工作-01 :place org)).
  - Kin, sister station and the like → have-rel-role-92: X 之父 → (X :ARG1-of (have-rel-role-92 :ARG2 child :ARG3 (父))).
  - X 旗下 的 Y → (Y :possessor X :mod (旗下)).
- **Pronouns and generic people.**
  - A written pronoun whose antecedent is in another sentence keeps its own node: 他 / 其 / 之 → (thing / 他 :refer-person 3rd :refer-number singular).
  - When the antecedent is in the same sentence, reuse its variable.
  - 该台 → (台 :mod 该) or the token 该台.
- **Re-entrancy.** An entity mentioned twice in one sentence is one node, reused by its variable.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs.
- **Adverbs written in the sentence become `:mod` concepts:** 亦, 也, 又, 都, 仍, 已, 已经, 曾, 遂, 再, 再次, 再度, 重新, 一直, 分别, 主要, 还, 均, 另, 原本, 最终, 重点.
  - 正 / 正在 / 首先 / 更 / 则 / 就 were dropped by the gold.
  - 很 / 非常 / 十分 / 太 → `:degree`. 最 大 → `(have-degree-91 :ARG1 X :ARG2 (大) :ARG3 (最))`.
- **Modal auxiliaries are not nodes.** 应 / 须 / 必须 / 要 / 将 / 能 / 能够 / 无法 / 可 / 可以 / 会 / 宜 get no :mod node; 不 stays as `:polarity -`. The runs still wrote :mod 会 / 可 / 能 / 必须.
- **Clause-level adjectives are events with a sense, not have-mod-91.** A heading line is a bare noun node.
- **Modal dependency: every triple is `(author :<strength> X)`, apart from `(root :modal author)`.**
  - Negated events → full-negative.
  - Events under 计划 / 申请 / 要求 / 表示 → full-affirmative.
  - 可能 → neutral-affirmative. 可 / 可以 → neutral-affirmative or full-affirmative.
  - 难以 / 难得 → partial-negative.
- **Aspect:**
  - Single completed past acts → performance.
  - Ongoing past situations → state or activity.
  - Customs, broadcasts, schedules (播放, 广播, 播-01 under 启播) → habitual.
  - Descriptions of an object → state.
  - Plans → endeavor, the planned event → process. Purpose events (以 迎合 / 满足 / 配合) → performance in the last gold.
  - Building or establishing over a period (在 明清 二代 大肆 兴建) → performance.
  - Closures, collapses, seizures → performance.
  - Driving or fleeing that is cut off → endeavor.
- **Temporal dependency:**
  - Past events: `(document-creation-time :before X)`. Never `(document-creation-time :after …)`.
  - A dated event: `(document-creation-time :before DATE)` plus `(DATE :contained EVENT)`.
  - Timeless descriptions → present-reference :overlap. Current states → `(document-creation-time :overlap X)`.
  - Order clauses in one sentence with :overlap / :after / :before chains, one parent per event.
  - The complement of 要求 / 提醒 / 表示 may be `(MAIN :depends-on COMPLEMENT)`.
- **Coreference: link the document's recurring participants across sentences; leave out the rest.**
  - Do link:
    - each new mention of the topic entity (城市 电视 / 该台 …; 贞孝 节烈 牌坊 in an article about them) and of recurring organizations (CRTC, 新 时代 集团), chained to its previous mention;
    - 这场 / 这次 / 该 X / 此 X to their antecedent;
    - pronouns 他们 / 它 / 自己 / 其 / 之;
    - an event named again (申请 … 申请 获批 → :same-event);
    - a part of a group (:subset-of).
  - Never link:
    - places, dates, quantities, generic nouns, plain repeated common nouns that are not the topic;
    - anything inside one sentence (use re-entrancy);
    - a node to itself, a name node or an `and` node.
- **Reported speech.** The content of 称 / 表示 / 认为 / 指出 / 说 / 写道 goes under :ARG1; the addressee of 对 / 向 X 表示 is :ARG2.
  - The document where something is written is :ARG2 of 写道-01.
  - Do not make 根据 or 说 the root.

The practice material is given to you in 5 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0008)

The document, one sentence per line: the sentence number, a tab, its words.

1	3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 1853 年 2 月 21 日 获得 授权 ， 于 1854 至 1889 年 间 生产 的 一种 金币 。
2	硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草 组成 的 花环 。
3	1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 分币 。
4	两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。
5	部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。
6	朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 是 别具一格 。
7	金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。
8	虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷入 动荡 后 ， 3 美元 金币 基本上 在 东部 的 商品 交易 中 难得 一见 ， 并且 此后 再也 没有 出现 过 大范围 流通 。
9	3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。
10	这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1870-S 版 ， 确认 存在 的 仅有 一枚 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1j / 金币
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1u / 美元))
        :ARG1-of (s1i2 / identity-91
            :ARG2 (s1t / three-dollar-piece)))
    :ARG2 (s1k / 金币
        :quant 1
        :unit (s1u2 / 种)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / person
                :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克")
                :ARG1-of (s1h / have-org-role-92
                    :ARG2 (s1o / government-organization
                        :name (s1n2 / name :op1 "铸币局")
                        :possessor (s1c / country
                            :name (s1n3 / name :op1 "美国")))
                    :ARG3 (s1x / 雕刻师
                        :mod (s1x2 / 首席))))
            :aspect performance)
        :ARG0-of (s1g / 获得-01
            :ARG1 (s1a / 授权-01
                :temporal (s1e / date-entity :year 1853 :month 2 :day 21)
                :aspect performance)
            :aspect performance)
        :ARG1-of (s1s / 生产-01
            :temporal (s1w / 间
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2f / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2t / 头像
            :mod (s2n / 女神
                :mod (s2z / 自由)
                :ARG0-of (s2d / 头戴-00
                    :ARG1 (s2h / 头饰
                        :possessor (s2g / 公主
                            :mod (s2y / 原住民
                                :mod (s2m / 美洲))))
                    :aspect state)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2z2 / 中间
            :part-of (s2b / 背面))
        :ARG2 (s2a2 / and
            :op1 (s2v / 面值)
            :op2 (s2r / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2w / 周围)
        :ARG2 (s2h2 / 花环
            :ARG0-of (s2o / 组成-01
                :ARG1 (s2a3 / and
                    :op1 (s2y3 / 玉米)
                    :op2 (s2x / 小麦)
                    :op3 (s2m2 / 棉花)
                    :op4 (s2t2 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3s / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3y / 银质)
            :quant 3
            :unit (s3u / 美分))
        :aspect process)
    :purpose (s3x / 需要-04
        :ARG0 (s3p / 人们)
        :ARG1 (s3e / 使用-01
            :ARG1 (s3b / 分币
                :material (s3t / 铜质)
                :ARG0-of (s3d / 不得人心-01
                    :degree (s3h / 很)
                    :aspect state))
            :aspect performance)
        :polarity -
        :mod (s3z / 再)
        :temporal (s3j / 今后)
        :temporal (s3k / 时
            :op1 (s3q / 购买-01
                :ARG0 s3p
                :ARG1 (s3m / 邮票
                    :quant 3
                    :unit (s3u2 / 美分))
                :aspect activity))
        :aspect performance)
    :temporal (s3r / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4n / name :op1 "国会"))
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4i / 发行-01
                :ARG1 (s4j / 金币
                    :mod (s4m / monetary-quantity :quant 3 :unit (s4u / 美元)))
                :aspect process)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity :quant 2 :unit (s4u2 / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5l / 来源
        :quant (s5b / 部分))
    :ARG1 (s5f / 方便-01
        :ARG0 (s5j / 金币
            :quant (s5z / 这)
            :unit (s5u / 种))
        :ARG1 (s5p / 人们)
        :ARG2 (s5g / 购买-01
            :ARG0 s5p
            :ARG1 (s5y / 邮票)
            :manner (s5d / 大量)
            :aspect habitual)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 想-04
        :ARG0 (s6p / person
            :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6b / 办法
            :quant (s6d / 多)
            :unit (s6u / 种))
        :temporal (s6t / 时
            :op1 (s6s / 设计-01
                :ARG0 s6p
                :ARG1 (s6j / 金币)
                :aspect activity))
        :purpose (s6q / 确保-01
            :ARG0 s6b
            :ARG1 (s6h / have-91
                :ARG1 (s6c / 新币)
                :ARG2 (s6r / 区别
                    :mod (s6z / 显著))
                :companion (s6m / 金币
                    :mod (s6mq / monetary-quantity :quant 2.5 :unit (s6u2 / 美元)))
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op2 (s6e / and
        :op1 (s6o / 薄-01
            :ARG0 (s6k / 坯饼
                :ARG1-of (s6v / 采用-01
                    :ARG0 s6p
                    :aspect performance))
            :mod (s6g / 更)
            :aspect state)
        :op2 (s6w / 别具一格-01
            :ARG0 (s6y / 设计-01
                :ARG0 s6p
                :ARG1 (s6i / 图案)
                :aspect performance)
            :mod (s6l / 也)
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7c / 出产-01
        :ARG1 (s7j / 金币
            :quant 100000
            :unit (s7u / 枚)
            :mod (s7o / 超过))
        :temporal (s7y / 年
            :ord (s7r / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 s7j
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7d / 程度
            :mod (s7f / 流通-01
                :ARG0 s7j
                :aspect state))
        :degree (s7g / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :ARG0 (s8d / 地区
                :part-of (s8w / 西岸
                    :place (s8c / country
                        :name (s8n / name :op1 "美国")))
                :quant (s8q / 部分))
            :ARG1 (s8z / 纸币)
            :polarity -
            :aspect state)
        :op2 (s8s / 使用-01
            :ARG0 s8d
            :ARG1 (s8k / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :aspect state))
    :ARG2 (s8e / and
        :op1 (s8t / 不同-01
            :ARG0 (s8u / 情况
                :mod (s8o / 东部))
            :mod (s8x / 截然)
            :aspect state)
        :op2 (s8h / 难得一见-01
            :ARG0 (s8m / 金币
                :mod (s8mq / monetary-quantity :quant 3 :unit (s8u2 / 美元)))
            :place (s8p / 中
                :op1 (s8r / 交易
                    :mod (s8i / 商品)
                    :place (s8o2 / 东部)))
            :temporal (s8l / 后
                :op1 (s8v / 陷入-01
                    :ARG0 (s8f / 经济)
                    :ARG1 (s8dd / 动荡)
                    :cause (s8bf / 爆发-01
                        :ARG1 (s8nz / 内战)
                        :aspect performance)
                    :aspect performance))
            :mod (s8ji / 基本上)
            :aspect state)
        :op3 (s8ch / 出现-01
            :ARG1 (s8ll / 流通-01
                :ARG0 s8m
                :mod (s8dg / 大范围)
                :aspect state)
            :polarity -
            :mod (s8zz / 再也)
            :temporal (s8cs / 此后)
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9j / 金币
            :mod (s9m / monetary-quantity :quant 3 :unit (s9u / 美元)))
        :temporal (s9y / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name :op1 "国会"))
        :ARG1 (s9s / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9j
                :aspect process)
            :aspect performance)
        :temporal (s9y2 / date-entity :year 1890)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10e / 存在-01
            :ARG1 (s10v / 版本
                :mod (s10y / 年份)
                :quant (s10d / 多)
                :unit (s10u / 种)
                :ARG0-of (s10x / 属-02
                    :ARG1 (s10c / 硬币
                        :quant (s10z / 这)
                        :unit (s10u2 / 种))))
            :aspect state)
        :op2 (s10s / 少-01
            :ARG1 (s10m / 铸造量
                :part-of (s10v2 / 版本
                    :quant (s10k / 许多)
                    :ARG1-of (s10i / include-91
                        :ARG2 s10v)))
            :degree (s10h / 很)
            :mod (s10du / 都)
            :aspect state))
    :ARG2 (s10a2 / and
        :op1 (s10id / identity-91
            :ARG1 (s10p / 品种
                :ARG1-of (s10dg / have-degree-91
                    :ARG2 (s10r / 罕见-01)
                    :ARG3 (s10t / 最为)))
            :ARG2 (s10w / 版
                :name (s10n / name :op1 "1870-S")
                :ARG1-of (s10q / 打造-01
                    :ARG0 (s10o / government-organization
                        :name (s10n2 / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10yy / date-entity :year 1870)
                    :aspect performance))
            :mod (s10hs / 还是)
            :aspect state)
        :op2 (s10qr / 确认-01
            :ARG1 (s10ex / 存在-01
                :ARG1 (s10im / implicit-argument
                    :quant 1
                    :unit (s10u3 / 枚)
                    :mod (s10jn / 仅有))
                :aspect state)
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1a)
               (s1e :contained s1a)
               (s1a :before s1s)
               (document-creation-time :before s1g)
               (document-creation-time :before s1s)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2k)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2e)
               (document-creation-time :before s3s)
               (s3r :contained s3s)
               (s3s :before s3f)
               (s3s :before s3x)
               (s3x :overlap s3e)
               (s3q :overlap s3e)
               (document-creation-time :before s4t)
               (s3s :before s4t)
               (s4t :before s4a)
               (document-creation-time :overlap s5r)
               (document-creation-time :overlap s5f)
               (document-creation-time :overlap s5g)
               (document-creation-time :before s6x)
               (s6x :overlap s6s)
               (s6x :before s6q)
               (s6s :overlap s6h)
               (s6x :overlap s6o)
               (s6x :overlap s6w)
               (s6x :overlap s6v)
               (s6x :overlap s6y)
               (document-creation-time :before s7c)
               (s7t :before s7c)
               (document-creation-time :before s7t)
               (document-creation-time :overlap s7l)
               (s7c :overlap s7f)
               (document-creation-time :overlap s8j)
               (document-creation-time :overlap s8s)
               (document-creation-time :overlap s8t)
               (document-creation-time :before s8v)
               (document-creation-time :before s8bf)
               (s8bf :before s8v)
               (s8v :before s8h)
               (document-creation-time :overlap s8h)
               (document-creation-time :overlap s8ch)
               (document-creation-time :overlap s8ll)
               (document-creation-time :before s9t)
               (s9y :contained s9t)
               (document-creation-time :before s9z)
               (s9y2 :contained s9z)
               (s9t :before s9z)
               (s9z :overlap s9s)
               (s9z :before s9f)
               (document-creation-time :overlap s10e)
               (document-creation-time :overlap s10s)
               (document-creation-time :overlap s10id)
               (document-creation-time :before s10q)
               (s10yy :contained s10q)
               (document-creation-time :overlap s10qr)
               (document-creation-time :overlap s10ex))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s1a)
            (author :full-affirmative s1s)
            (author :full-affirmative s2k)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2o)
            (author :full-affirmative s2d)
            (author :full-affirmative s3s)
            (s3s :full-affirmative s3f)
            (author :full-affirmative s3x)
            (author :full-affirmative s3d)
            (author :full-negative s3e)
            (author :full-affirmative s3q)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (s4a :full-affirmative s4i)
            (author :full-affirmative s5r)
            (s5r :full-affirmative s5f)
            (s5r :full-affirmative s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s6s)
            (author :full-affirmative s6q)
            (author :full-affirmative s6h)
            (author :full-affirmative s6o)
            (author :full-affirmative s6w)
            (author :full-affirmative s6v)
            (author :full-affirmative s6y)
            (author :full-affirmative s7c)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f)
            (author :full-negative s8j)
            (author :full-affirmative s8s)
            (author :full-affirmative s8t)
            (author :partial-negative s8h)
            (author :full-affirmative s8v)
            (author :full-affirmative s8bf)
            (author :full-negative s8ch)
            (author :full-negative s8ll)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9s)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10s)
            (author :full-affirmative s10id)
            (author :full-affirmative s10q)
            (author :full-affirmative s10qr)
            (author :full-affirmative s10ex))
    :coref ((s1k :same-entity s2c)
            (s2c :same-entity s4j)
            (s4j :same-entity s5j)
            (s5j :same-entity s6j)
            (s6j :same-entity s7j)
            (s7j :same-entity s8m)
            (s8m :same-entity s9j)
            (s9j :same-entity s10c)
            (s1p :same-entity s6p)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s3s :same-event s4a)
            (s4a :same-event s9s)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1u / 美元))
        :ARG1-of (s1i2 / identity-91
            :ARG2 (s1g / three-dollar-piece)
            :aspect state))
    :ARG2 (s1c2 / 金币
        :quant 1
        :unit (s1u2 / 种)
        :ARG1-of (s1a / and
            :op1 (s1d / 设计-01
                :ARG0 (s1p / person
                    :name (s1n / name :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克")
                    :ARG1-of (s1r / have-org-role-92
                        :ARG2 (s1o / government-organization
                            :name (s1on / name :op1 "铸币局")
                            :possessor (s1k / country
                                :name (s1kn / name :op1 "美国")))
                        :ARG3 (s1t / 雕刻师
                            :mod (s1t2 / 首席))))
                :ARG1 s1c2
                :aspect performance)
            :op2 (s1h / 获得-01
                :ARG0 s1c2
                :ARG1 (s1z / 授权-01
                    :ARG1 s1c2
                    :aspect performance)
                :temporal (s1e / date-entity :year 1853 :month 2 :day 21)
                :aspect performance)
            :op3 (s1s / 生产-01
                :ARG1 s1c2
                :temporal (s1e2 / date-entity :year 1854)
                :temporal (s1e3 / date-entity :year 1889)
                :aspect performance)))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2f / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2h / 头像
            :part-of (s2g / 女神
                :mod (s2m / 自由)
                :ARG0-of (s2w / 头戴-00
                    :ARG1 (s2t / 头饰
                        :mod (s2p / 公主
                            :mod (s2y / 原住民
                                :mod (s2z / 美洲))))
                    :aspect state)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2d / 中间
            :part-of (s2b / 背面
                :part-of s2c))
        :ARG2 (s2n / and
            :op1 (s2v / 面值)
            :op2 (s2y2 / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2r / 周围
            :part-of s2b)
        :ARG2 (s2q / 花环
            :ARG0-of (s2o / 组成-01
                :ARG1 (s2l / and
                    :op1 (s2m1 / 玉米)
                    :op2 (s2m2 / 小麦)
                    :op3 (s2m3 / 棉花)
                    :op4 (s2m4 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3s / 授权-02
    :ARG0 (s3g / government-organization
        :name (s3gn / name :op1 "国会")
        :mod (s3l / 联邦))
    :ARG2 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3y / 银质)
            :mod (s3m / monetary-quantity
                :quant 3
                :unit (s3u / 美分)))
        :purpose (s3n / 需要-04
            :polarity -
            :ARG0 (s3p / 人们)
            :ARG1 (s3o / 使用-01
                :ARG1 (s3b / 分币
                    :material (s3t / 铜质)
                    :ARG0-of (s3h / 不得人心-01
                        :degree (s3d / 很)
                        :aspect state))
                :aspect process)
            :temporal (s3j / 今后)
            :temporal (s3w / 时
                :op1 (s3q / 购买-01
                    :ARG0 s3p
                    :ARG1 (s3x / 邮票
                        :mod (s3m2 / monetary-quantity
                            :quant 3
                            :unit (s3u2 / 美分)))
                    :aspect process))
            :mod (s3z / 再)
            :aspect state)
        :aspect process)
    :temporal (s3e / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4gn / name :op1 "国会"))
    :ARG1 (s4l / 法案
        :ARG0-of (s4a / 授权-02
            :ARG2 (s4f / 发行-01
                :ARG1 (s4c / 金币
                    :mod (s4m / monetary-quantity
                        :quant 3
                        :unit (s4u / 美元)))
                :aspect process)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4n / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :mod (s5b / 部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5c / 金币
            :quant (s5z / 这)
            :unit (s5k / 种))
        :ARG2 (s5x / thing)
        :purpose (s5f / 方便-01
            :ARG1 (s5p / 人们)
            :ARG2 (s5g / 购买-01
                :ARG0 s5p
                :ARG1 (s5e / 邮票)
                :mod (s5d / 大量)
                :aspect process)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-04
    :ARG0 (s6p / person
        :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6b / 办法
        :mod (s6d / 多种)
        :ARG0-of (s6q / 确保-01
            :ARG1 (s6t / 不同-01
                :ARG0 (s6a / and
                    :op1 (s6c / 新币)
                    :op2 (s6g / 金币
                        :mod (s6m / monetary-quantity
                            :quant 2.5
                            :unit (s6u / 美元))))
                :mod (s6k / 显著)
                :aspect state)
            :aspect performance)
        :example (s6e / and
            :op1 (s6h / 薄-01
                :ARG0 (s6z / 坯饼
                    :ARG1-of (s6y / 采用-01
                        :aspect performance))
                :degree (s6o / 更)
                :aspect state)
            :op2 (s6j / 别具一格-01
                :ARG0 (s6w / 图案
                    :ARG1-of (s6s / 设计-01
                        :aspect performance))
                :mod (s6v / 也)
                :aspect state)))
    :temporal (s6r / 时
        :op1 (s6f / 设计-01
            :ARG0 s6p
            :ARG1 (s6g2 / 金币)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (s7c / 金币
            :quant 100000
            :mod (s7m / 超过)
            :unit (s7u / 枚))
        :temporal (s7y / 年
            :ord (s7r / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 s7c
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7f / 流通-01
            :ARG0 s7c
            :aspect habitual)
        :degree (s7d / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :polarity -
            :ARG0 (s8d / 地区
                :mod (s8p / 部分)
                :part-of (s8w / 西岸
                    :part-of (s8k / country
                        :name (s8kn / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :aspect habitual)
        :op2 (s8u / 使用-01
            :ARG0 s8d
            :ARG1 (s8n / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :aspect habitual))
    :ARG2 (s8c / and
        :op1 (s8t / 不同-01
            :ARG0 (s8q / 情况
                :place (s8e / 东部))
            :degree (s8s / 截然)
            :aspect state)
        :op2 (s8r / 难得一见-01
            :ARG0 (s8m / 金币
                :mod (s8mq / monetary-quantity
                    :quant 3
                    :unit (s8mu / 美元)))
            :place (s8x / 交易
                :mod (s8h / 商品)
                :place s8e)
            :mod (s8i / 基本上)
            :temporal (s8f / 后
                :op1 (s8v / 陷入-01
                    :ARG0 (s8o / 经济)
                    :ARG1 (s8l / 动荡)
                    :cause (s8bp / 爆发-01
                        :ARG1 (s8nz / 内战)
                        :aspect performance)
                    :aspect performance))
            :aspect habitual)
        :op3 (s8ch / 出现-01
            :polarity -
            :ARG1 (s8lc / 流通-01
                :ARG0 s8m
                :mod (s8dd / 大范围)
                :aspect habitual)
            :temporal (s8ci / 此后)
            :mod (s8zz / 再也)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9t / 停产-01
        :ARG0 (s9g / 金币
            :mod (s9m / monetary-quantity
                :quant 3
                :unit (s9u / 美元)))
        :temporal (s9e / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9k / government-organization
            :name (s9kn / name :op1 "国会"))
        :ARG1 (s9a / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9g
                :aspect process)
            :aspect process)
        :temporal (s9e2 / date-entity :year 1890)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10e / 存在-01
            :ARG0 (s10c / 硬币
                :quant (s10z / 这)
                :unit (s10k / 种))
            :ARG1 (s10v / 版本
                :mod (s10m / 年份)
                :mod (s10d / 多种))
            :aspect state)
        :op2 (s10s / 少-01
            :ARG1 (s10q / 铸造量
                :part-of (s10x / 版本
                    :quant (s10xu / 许多)
                    :ARG2-of (s10in / include-91
                        :ARG1 s10x
                        :aspect state)))
            :degree (s10dg / 很)
            :mod (s10du / 都)
            :aspect state))
    :ARG2 (s10r / 罕见-01
        :ARG0 (s10p / 品种
            :ARG1-of (s10i / identity-91
                :ARG2 (s10y / product
                    :name (s10yn / name :op1 "1870-S" :op2 "版")
                    :ARG1-of (s10w / 打造-01
                        :ARG0 (s10o / government-organization
                            :name (s10on / name :op1 "旧金山" :op2 "铸币局"))
                        :temporal (s10t / date-entity :year 1870)
                        :aspect performance))
                :aspect state)
            :ARG1-of (s10h / have-degree-91
                :ARG2 (s10ra / 罕见)
                :ARG3 (s10zu / 最为)))
        :mod (s10hs / 还是)
        :ARG1-of (s10cf / 确认-01
            :ARG1 (s10ex / 存在-01
                :ARG1 (s10n / thing
                    :quant 1
                    :unit (s10un / 枚)
                    :mod (s10ju / 仅有))
                :aspect state)
            :aspect state)
        :aspect state))

# document level relations:
(d / document
    :temporal ((root :depends-on document-creation-time)
               (document-creation-time :before s1e)
               (s1e :contained s1h)
               (s1d :before s1h)
               (s1h :overlap s1z)
               (document-creation-time :before s1e2)
               (s1e2 :contained s1s)
               (s1s :after s1h)
               (document-creation-time :before s3e)
               (s3e :contained s3s)
               (s3s :before s3f)
               (s3f :before s3n)
               (document-creation-time :before s4t)
               (s3s :before s4t)
               (s4t :before s4a)
               (document-creation-time :before s6x)
               (s6x :overlap s6f)
               (document-creation-time :before s7o)
               (s7t :before s7o)
               (document-creation-time :overlap s7l)
               (document-creation-time :before s8ch)
               (s8v :before s8r)
               (document-creation-time :before s9e)
               (s9e :contained s9t)
               (document-creation-time :before s9e2)
               (s9e2 :contained s9z)
               (s9t :before s9z)
               (document-creation-time :overlap s10e)
               (document-creation-time :before s10t)
               (s10t :contained s10w))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1h)
            (author :full-affirmative s1z)
            (author :full-affirmative s1s)
            (author :full-affirmative s2k)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s3s)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-affirmative s3o)
            (author :full-affirmative s3q)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s5r)
            (s5r :full-affirmative s5i)
            (author :full-affirmative s6x)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-affirmative s6h)
            (author :full-affirmative s6j)
            (author :full-affirmative s6f)
            (author :full-affirmative s7o)
            (author :full-affirmative s7l)
            (author :full-negative s8j)
            (author :full-affirmative s8u)
            (author :full-affirmative s8t)
            (author :partial-negative s8r)
            (author :full-affirmative s8v)
            (author :full-negative s8ch)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s10e)
            (author :full-affirmative s10s)
            (author :full-affirmative s10r)
            (author :full-affirmative s10i)
            (author :full-affirmative s10w)
            (author :full-affirmative s10cf)
            (author :full-affirmative s10ex))
    :coref ((s1c2 :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6g2)
            (s6g2 :same-entity s7c)
            (s7c :same-entity s9g)
            (s9g :same-entity s10c)
            (s3g :same-entity s4g)
            (s4g :same-entity s9k)
            (s1p :same-entity s6p)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 设计-01
    :ARG0 (s1x2 / 雕刻师
        :name (s1n / name
            :op1 "詹姆斯"
            :op2 "巴顿"
            :op3 "朗埃克")
        :ARG1-of (s1h / have-rel-role-91
            :ARG2 (s1x7 / 首席
                :possessor (s1g / government-organization
                    :name (s1n3 / name
                        :op1 "铸币局")
                    :possessor (s1c / country
                        :name (s1n2 / name
                            :op1 "美国"))))))
    :ARG1 (s1x4 / 金币
        :name (s1t / three-dollar-piece)
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1x3 / 美元))
        :ARG0-of (s1x8 / 获得-01
            :ARG1 (s1x9 / 授权)
            :time (s1d / date-entity
                :year 1853
                :month 2
                :day 21)
            :aspect performance)
        :ARG1-of (s1x6 / 生产-01
            :year2 (s1d2 / date-interval
                :op1 1853
                :op2 1889)
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2x2 / 头像
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2x3 / 女神
                    :mod (s2x4 / 自由)
                    :ARG0-of (s2x13 / 头戴-01
                        :ARG1 (s2x14 / 头饰
                            :possessor (s2x6 / 公主
                                :ARG1-of (s2h / have-rel-role-91
                                    :ARG2 (s2x8 / 原住民
                                        :place (s2x5 / 美洲)))))))))
        :aspect state
        :place (s2x7 / 正面))
    :op2 (s2i4 / identity-91
        :ARG1 s2c
        :ARG2 (s2a3 / and
            :op1 (s2x12 / 年份)
            :op2 (s2x9 / 面值))
        :place (s2x10 / 背面
            :part (s2x11 / 中间))
        :aspect state)
    :op3 (s2x15 / 有-03
        :ARG1 (s2s2 / s2c)
        :ARG2 (s2w / 花环
            :ARG0-of (s2x17 / 组成-01
                :ARG1 (s2a2 / and
                    :op1 (s2x21 / 玉米)
                    :op2 (s2x20 / 小麦)
                    :op3 (s2x19 / 棉花)
                    :op4 (s2x18 / 烟草))))
        :aspect state
        :place (s2x16 / 周围)))

# ::snt 3
# sentence level graph:
(s3x / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name
            :op1 "联邦"
            :op2 "国会"))
    :ARG1 (s3x2 / 发行-01
        :ARG1 (s3x3 / 硬币
            :unit (s3x4 / 美分)
            :quant 3
            :material (s3x15 / 银质))
        :aspect performance)
    :aspect performance
    :time (s3d / date-entity
        :year 1851)
    :purpose (s3x10 / 需要-01
        :ARG0 (s3x5 / 人们)
        :ARG1 (s3x14 / 使用-01
            :ARG1 (s3x7 / 分币
                :material (s3x12 / 铜质)
                :mod (s3x13 / 不得人心))
            :aspect endeavor
            :temporal (s3x6 / 时
                :op1 (s3x9 / 购买-01
                    :ARG0 s3x5
                    :ARG1 (s3x19 / 邮票
                        :quant 3
                        :unit (s3x20 / 美分))
                    :temporal (s3x16 / 今后)
                    :aspect activity)))))

# ::snt 4
# sentence level graph:
(s4x / 发行-01
    :ARG0 (s4g / government-organization
        :name (s4n / name
            :op1 "国会"))
    :ARG1 (s4x7 / 金币
        :quant 3
        :unit (s4x8 / 美元))
    :temporal (s4x2 / 后
        :op1 (s4x3 / 两年))
    :aspect performance
    :manner (s4x5 / 授权-01
        :ARG0 (s4x6 / 法案)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5x / 认为-01
    :ARG0 (s5x2 / 来源
        :mod (s5x3 / 部分))
    :ARG1 (s5i2 / identity-91
        :ARG1 (s5x4 / 金币
            :mod (s5x5 / 这)
            :unit (s5x11 / 种))
        :purpose (s5x6 / 方便-01
            :ARG0 (s5x7 / 人们)
            :ARG1 (s5x8 / 购买-01
                :ARG1 (s5x9 / 邮票)
                :mod (s5x10 / 大量)
                :aspect process)
            :aspect habitual))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-01
    :ARG0 (s6p / person
        :name (s6n / name
            :op1 "朗埃克"))
    :ARG1 (s6x11 / 办法
        :purpose (s6e / 确保-01
            :ARG1 (s6e2 / exist-91
                :ARG1 (s6a2 / and
                    :op1 (s6x8 / 新币)
                    :op2 (s6x9 / 金币
                        :quant 2.5
                        :unit (s6x10 / 美元)))
                :ARG2 (s6x6 / 区别
                    :mod (s6x7 / 显著)))
            :aspect state)
        :quant (s6x3 / 多)
        :unit (s6x4 / 种)
        :ARG1-of (s6i2 / identity-91
            :ARG2 (s6a / and
                :op1 (s6x12 / 薄-01
                    :ARG0 (s6x13 / 坯饼)
                    :aspect state)
                :op2 (s6x14 / 别具一格-01
                    :ARG0 (s6x15 / 图案
                        :part-of (s6x16 / 设计))
                    :aspect state))))
    :aspect performance
    :temporal (s6t / 时
        :op1 (s6d2 / 设计-01
            :ARG0 s6p
            :ARG1 (s6x2 / 金币))))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :op1 (s7x / 出产-01
        :ARG1 (s7x1 / 金币
            :ARG1-of (s7x9 / 超过
                :unit (s7x10 / 枚)
                :quant "10万"
                :aspect performance))
        :aspect performance
        :temporal (s7x3 / 后
            :op1 (s7x4 / 投产-01
                :ARG1 s7x1
                :temporal (s7t2 / temporal-quantity
                    :unit (s7x6 / 年)
                    :ord (s7o / ordinal-entity
                        :value (s7x5 / 1)))
                :aspect performance)))
    :op2 (s7x7 / 有限-01
        :ARG0 (s7x11 / 流通-01
            :part (s7x2 / 程度))
        :degree (s7x8 / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b2 / but-91
    :op1 (s8a / and
        :op1 (s8x4 / 接受-01
            :ARG0 (s8x3 / 地区
                :mod (s8x8 / 部分)
                :place (s8x5 / 西岸
                    :part-of (s8c / country
                        :name (s8n / name
                            :op1 "美国"))))
            :ARG1 (s8x10 / 纸币)
            :aspect state)
        :op2 (s8x2 / 使用-01
            :ARG1 (s8a2 / and
                :op1 (s8x11 / 金币)
                :op2 (s8x12 / 银币))
            :mod (s8x6 / 只能)
            :aspect state))
    :op2 (s8j / 不同
        :ARG0 (s8k / 情况
            :place (s8c2 / country-region
                :name (s8n4 / name
                    :op1 "东部")))
        :aspect state
        :example (s8a3 / and
            :op1 (s8x17 / 一见
                :ARG1 (s8x18 / 金币
                    :quant 3
                    :unit (s8x19 / 美元))
                :place (s8c3 / country-region
                    :name (s8n3 / name
                        :op1 "东部")
                    :part-of (s8s / s8c))
                :aspect habitual
                :mod (s8x23 / 难得))
            :op2 (s8x24 / 出现-01
                :ARG1 (s8x15 / 流通
                    :ARG0 s8x18
                    :mod (s8x16 / 大范围))
                :aspect performance
                :mod (s8x14 / 再也))
            :temporal (s8x9 / 后
                :op1 (s8x13 / 陷入-01
                    :ARG0 (s8x21 / 经济)
                    :ARG1 (s8x7 / 动荡)
                    :reason (s8x20 / 爆发-01
                        :ARG0 (s8x22 / 内战))
                    :aspect performance)
                :mod (s8x / 特别)))))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 停产-01
        :ARG0 (s9x2 / 金币
            :quant 3
            :unit (s9x3 / 美元))
        :temporal (s9x4 / date-entity
            :year 1889)
        :aspect performance)
    :op2 (s9x5 / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name
                :op1 "国会"))
        :ARG1 (s9x9 / 授权-01
            :ARG1-of (s9x10 / 发行-01
                :ARG1 s9x2)
            :aspect performance)
        :aspect performance
        :temporal (s9x8 / 次年)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :op1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10x8 / 硬币
                :unit (s10x9 / 种)
                :mod (s10x10 / 这))
            :ARG2 (s10x2 / 版本
                :mod (s10x3 / 年份
                    :mod (s10x4 / 多种)))
            :aspect state)
        :op2 (s10x5 / 少-01
            :ARG1 (s10x6 / 铸造量
                :possessor (s10x7 / 版本
                    :quant (s10x16 / 许多)
                    :mod (s10x17 / 其中)))
            :aspect state))
    :op2 (s10a2 / and
        :op1 (s10i3 / identity-91
            :ARG1 (s10x11 / 品种
                :mod (s10x12 / 罕见
                    :degree intensifier))
            :ARG2 (s10p / product
                :name (s10n2 / name
                    :op1 "1870-S"
                    :op2 "版")
                :ARG1-of (s10x13 / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10n / name
                            :op1 "铸币局")
                        :possessor (s10x14 / 旧金山))
                    :aspect performance)
                :ARG1-of (s10x18 / 存在-01
                    :aspect activity)))
        :op2 (s10h3 / have-quant-91
            :ARG1 s10p
            :ARG2 (s10x15 / 一枚
                :quant 1
                :unit (s10x / 枚))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :after s1x)
        (s1x :after s1x6)
        (document-creation-time :before s2x)
        (document-creation-time :before s2i4)
        (present-reference :overlap s2x)
        (present-reference :overlap s2i4)
        (present-reference :overlap s2x15)
        (s3x :after s3x14)
        (document-creation-time :after s3x)
        (s3x6 :overlap s3x14)
        (s3x :after s3x2)
        (s3x :after s3x9)
        (s3x9 :overlap s3x14)
        (s3d :after s4x3)
        (s4x :after s4x2)
        (s4x :after s4x5)
        (document-creation-time :before s5x)
        (s5x6 :overlap s5x8)
        (s5x :after s5x6)
        (document-creation-time :before s6x)
        (s6x :after s6i2)
        (s6x :after s6e)
        (s6d2 :overlap s6x)
        (s6x12 :overlap s6x14)
        (document-creation-time :before s7x)
        (s7x :after s7x7)
        (s8x4 :contained s8x2)
        (s8x20 :after s8x13)
        (s8x13 :overlap s8x23)
        (s8x13 :after s8x24)
        (document-creation-time :before s8x4)
        (s8x20 :after s8x15)
        (s8x13 :after s8x17)
        (s9x :after s9x5)
        (document-creation-time :before s9x)
        (s9x5 :after s9x9)
        (s9x9 :after s9x10)
        (s10h :contained s10i3)
        (s10h :contained s10x13)
        (s10x13 :overlap s10x18)
        (present-reference :overlap s10x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x15)
        (author :full-affirmative s2i4)
        (author :full-affirmative s3x)
        (author :full-negative s3x14)
        (root :modal author)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x9)
        (author :partial-affirmative s3x9)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x)
        (root :partial-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x)
        (root :partial-affirmative s5x8)
        (author :full-affirmative s6x)
        (author :full-affirmative s6e2)
        (root :modal author)
        (author :full-affirmative s6e)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6x14)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x12)
        (root :modal author)
        (author :full-affirmative s7x9)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-negative s8x4)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8j)
        (author :partial-negative s8x17)
        (author :full-negative s8x24)
        (author :full-affirmative s8x13)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x9)
        (author :full-affirmative s9x5)
        (root :modal author)
        (author :full-affirmative s10a)
        (root :modal author)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h3)
        (author :full-affirmative s10x16))
    :coref ((s1x4 :same-entity s2c)
        (s4x7 :same-entity s5x4)
        (s9x2 :same-entity s10x8)))

### Differences between run 1 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; 金币 :name three-dollar-piece; 获得-01 :ARG1 授权; 授权; 获得-01 :time date-entity; 生产-01 :year2 date-interval; date-interval; date-interval :op1 1853; date-interval :op2 1889
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; identity-91 :ARG1 金币; identity-91; identity-91 :ARG2 three-dollar-piece; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person ... (17 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份 ... (9 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 头戴-00 :ARG0 女神; 头戴-00; 头戴-00 :ARG1 头饰; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-00 :aspect state; identity-91 :ARG1 中间; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91 ... (4 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 发行-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 需要-01 :ARG1 使用-01; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 购买-01 :temporal 今后
  you have, the gold does not: 发行-01 :aspect process; 授权-01 :purpose 需要-04; 需要-04; 需要-04 :ARG0 人们; 需要-04 :ARG1 使用-01; 不得人心-01 :ARG0 分币; 不得人心-01; 不得人心-01 :degree 很; 很; 不得人心-01 :aspect state; 使用-01 :aspect performance; 需要-04 :polarity -; 需要-04 :mod 再; 再 ... (4 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 发行-01 :aspect process; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity ... (4 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; identity-91 :purpose 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-01; 方便-01 :ARG0 金币; 金币 :quant 这; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 购买-01 :manner 大量; 购买-01 :aspect habitual; 方便-01 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; and :op2 金币; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 确保-01 :aspect state; identity-91 :ARG1 办法 ... (7 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 想-04 :temporal 时; 设计-01 :aspect activity; 想-04 :purpose 确保-01; 确保-01 :ARG0 办法; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 新币; have-91 :ARG2 区别; have-91 :companion 金币; 金币 :mod monetary-quantity ... (20 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01; 流通-01 :part 程度
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 100000; 金币 :unit 枚; 金币 :mod 超过; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币; 流通-01 :aspect state
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; country :part 西岸; 使用-01 :mod 只能; 只能; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部" ... (28 more)
  you have, the gold does not: but-91 :ARG1 and; 西岸 :part 地区; 西岸 :place country; 地区 :quant 部分; 接受-01 :polarity -; 使用-01 :ARG0 地区; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :mod 东部; 东部; 不同-01 :mod 截然; 截然 ... (33 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :quant 3; 金币 :unit 美元; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01; 中止-01 :temporal 次年; 次年
  you have, the gold does not: and; and :op1 停产-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; and :op2 中止-01; 授权-01 :ARG1 发行-01; 发行-01 :aspect process; 中止-01 :temporal date-entity; date-entity; date-entity :year 1890
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :mod 这; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; 铸造量 :possessor 版本; 版本 :mod 其中; 其中; but-91 :op2 and; 品种 :mod 罕见 ... (20 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG1 版本; 版本 :quant 多; 多; 版本 :unit 种; 属-02 :ARG0 版本; 属-02; 属-02 :ARG1 硬币; 硬币 :quant 这; 种; 存在-01 :aspect state; 版本 :part 铸造量; include-91 :ARG1 版本 ... (37 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (author :full-affirmative 发行-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (37 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (document-creation-time :before 授权-01(s1)); (date-entity(s1) :contained 授权-01(s1)); (授权-01(s1) :before 生产-01(s1)); (document-creation-time :before 获得-01(s1)); (document-creation-time :before 生产-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (document-creation-time :overlap identity-91(s2)); (document-creation-time :overlap exist-91(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (author :full-affirmative 头戴-00(s2)); (document-creation-time :before 授权-01(s3)); (date-entity(s3) :contained 授权-01(s3)); (授权-01(s3) :before 发行-01(s3)); (授权-01(s3) :before 需要-04(s3)); (需要-04(s3) :overlap 使用-01(s3)); (授权-01(s3) :full-affirmative 发行-01(s3)); (author :full-affirmative 需要-04(s3)); (author :full-affirmative 不得人心-01(s3)); (author :full-affirmative 购买-01(s3)); (document-creation-time :before 通过-01(s4)); (授权-01(s3) :before 通过-01(s4)); (通过-01(s4) :before 授权-01(s4)); (author :full-affirmative 通过-01(s4)) ... (66 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; 金币 :name three-dollar-piece; 获得-01 :ARG1 授权; 授权; 获得-01 :time date-entity; 生产-01 :year2 date-interval; date-interval; date-interval :op1 1853; date-interval :op2 1889
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; identity-91 :ARG1 金币; identity-91; identity-91 :ARG2 three-dollar-piece; identity-91 :aspect state; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; and :ARG1 金币; and; and :op1 设计-01 ... (22 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币 ... (10 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 女神 :part 头像; 头戴-00 :ARG0 女神; 头戴-00; 头戴-00 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-00 :aspect state; identity-91 :ARG1 中间; 硬币 :part 背面; and :op1 面值; and :op2 年份 ... (7 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; name :op1 "联邦"; name :op2 "国会"; 授权-01 :ARG1 发行-01; 硬币 :unit 美分; 硬币 :quant 3; 发行-01 :aspect performance; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 需要-01 :ARG1 使用-01 ... (8 more)
  you have, the gold does not: 授权-02; 授权-02 :ARG0 government-organization; name :op1 "国会"; government-organization :mod 联邦; 联邦; 授权-02 :ARG2 发行-01; 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 发行-01 :purpose 需要-04; 需要-04; 需要-04 :polarity -; 需要-04 :ARG0 人们 ... (20 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01; 授权-01; 授权-01 :ARG0 法案; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-02 :ARG0 法案; 授权-02; 授权-02 :ARG2 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 发行-01 :aspect process; 授权-02 :aspect performance; 通过-01 :mod 又; 又 ... (7 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 金币 :mod 这; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 方便-01 :aspect habitual
  you have, the gold does not: 金币 :quant 这; identity-91 :ARG2 thing; thing; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 方便-01 :aspect state; identity-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 区别; 区别 :mod 显著; 确保-01 :aspect state; 办法 :quant 多 ... (10 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 办法 :mod 多种; 多种; 确保-01 :ARG0 办法; 确保-01 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 and; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 2.5; monetary-quantity :unit 美元; 不同-01 :mod 显著 ... (16 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 流通-01 :part 程度; 程度
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 100000; 金币 :mod 超过; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; but-91 :ARG2 有限-01; 流通-01 :ARG0 金币; 流通-01 :aspect habitual
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; 接受-01 :aspect state; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部" ... (27 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 西岸 :part 地区; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :aspect habitual; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :place 东部; 东部; 不同-01 :degree 截然; 截然 ... (29 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 金币 :quant 3; 金币 :unit 美元; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance; 中止-01 :temporal 次年; 次年
  you have, the gold does not: 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 授权-01 :ARG1 发行-01; 发行-01 :aspect process; 授权-01 :aspect process; 中止-01 :temporal date-entity; date-entity; date-entity :year 1890
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :mod 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; 铸造量 :possessor 版本; 版本 :mod 其中; 其中; but-91 :op2 and; and; and :op1 identity-91 ... (15 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :quant 这; 存在-01 :ARG1 版本; 版本 :mod 多种; 存在-01 :aspect state; 版本 :part 铸造量; include-91 :ARG2 版本; include-91; include-91 :ARG1 版本; include-91 :aspect state; 少-01 :degree 很; 很 ... (31 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)) ... (41 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 获得-01(s1)); (设计-01(s1) :before 获得-01(s1)); (获得-01(s1) :overlap 授权-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 生产-01(s1)); (生产-01(s1) :after 获得-01(s1)); (root :depends-on document-creation-time); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (author :full-affirmative exist-91(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :contained 授权-02(s3)); (授权-02(s3) :before 发行-01(s3)); (发行-01(s3) :before 需要-04(s3)); (author :full-affirmative 授权-02(s3)); (author :full-negative 需要-04(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (document-creation-time :before 通过-01(s4)); (授权-02(s3) :before 通过-01(s4)); (通过-01(s4) :before 授权-02(s4)); (author :full-affirmative 通过-01(s4)); (author :full-affirmative 授权-02(s4)); (硬币(s2) :same-entity 金币(s4)); (government-organization(s3) :same-entity government-organization(s4)); (认为-01(s5) :full-affirmative identity-91(s5)); (document-creation-time :before 想-04(s6)) ... (27 more)

## Practice document 2 (zh-t0009)

The document, one sentence per line: the sentence number, a tab, its words.

1	苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。
2	苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。
3	头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。
4	和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。
5	头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。
6	苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。
7	目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest Pro 在 美国 刚 推出 时 售卖 1,500 美元 ， 其后 降价 至 999 美元 ， 而 针对 普及 市场 的 最新 款 产品 Quest 3 则 定价 为 500 美元 。
8	Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 跌 百分之 0.8 。
9	微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。
10	除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 MacBook Air 和 其他 星期一 新 发布 的 Mac 产品 一样 ， 处理器 全部 由 苹果 自主 研发 ， 而非 由 处理器 制造商 英特尔 提供 ， 英特尔 当日 股价 下挫 百分之 4.6 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1t / 推出-01
        :ARG0 (s1c / company
            :name (s1n / name :op1 "苹果"))
        :ARG1 (s1d / 装置
            :mod (s1x / 现实
                :mod (s1y / 增强))
            :mod (s1z / 首款)
            :possessor s1c
            :ARG1-of (s1i / identity-91
                :ARG2 (s1p / product
                    :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))))
        :aspect performance)
    :op2 (s1e / 定价-01
        :ARG0 s1d
        :ARG1 (s1m / monetary-quantity
            :quant 3499
            :unit (s1u / 美元))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2h / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :place (s2x / 西岸
            :part (s2o / country
                :name (s2n3 / name :op1 "美国"))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3t / 头戴))
        :ARG1 (s3a2 / and
            :op1 (s3c / 传感器
                :quant 5
                :unit (s3u / 个))
            :op2 (s3e / 镜头
                :quant 12
                :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3g / 配置-01
        :ARG0 s3d
        :ARG1 (s3h / 荧幕
            :quant 1
            :unit (s3u3 / 面)
            :mod (s3k / 4K))
        :ARG2 (s3y / 眼睛
            :quant 2)
        :mod (s3m / 各)
        :aspect state)
    :op3 (s3v / have-91
        :ARG1 (s3r / 头盔
            :part (s3z / 正面))
        :ARG2 (s3j / 荧幕
            :quant 1
            :unit (s3u4 / 面)
            :ARG0-of (s3s / 展示-01
                :ARG1 (s3q / 眼部
                    :part-of (s3w / 用家))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4k / 控制-01
        :ARG1 (s4h / 头盔)
        :instrument (s4b / and
            :op1 (s4e / 眼球)
            :op2 (s4f / 手部)
            :op3 (s4g / 语音))
        :manner (s4s / 相同-01
            :ARG0 (s4c / 传闻
                :mod (s4d / 早前))
            :aspect state)
        :aspect state)
    :op2 (s4l / 连线-01
        :ARG0 s4h
        :aspect state)
    :op3 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 (s4m / 电脑
            :possessor (s4p / company
                :name (s4n / name :op1 "苹果"))
            :mod (s4q / product
                :name (s4n2 / name :op1 "Mac")))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5c / 处理器
            :possessor (s5e / company
                :name (s5n / name :op1 "苹果"))
            :mod (s5m / product
                :name (s5n2 / name :op1 "M2")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 (s5g / 公司)
        :ARG1 (s5r / 减少-01
            :ARG0 (s5q / 处理器
                :mod (s5s / product
                    :name (s5n3 / name :op1 "R1"))
                :ARG1-of (s5y / 研发-01
                    :mod (s5z / 专门)
                    :mod (s5x / 新)
                    :aspect performance))
            :ARG1 (s5u / 不适
                :temporal (s5t / 时
                    :op1 (s5o / 操作-01
                        :ARG0 (s5w / 用家)
                        :aspect activity)))
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6a / and
        :op1 (s6s / 上市-01
            :ARG0 (s6d / 显示器
                :mod (s6t / 头戴))
            :temporal (s6m / 初
                :op1 (s6y / 明年))
            :place (s6o / country
                :name (s6n2 / name :op1 "美国"))
            :aspect process)
        :op2 (s6i / identity-91
            :ARG1 (s6p / 价格)
            :ARG2 (s6q / monetary-quantity
                :quant 3499
                :unit (s6u / 美元))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7m / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7s / 收购-01
                :ARG1 (s7o / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7y / date-entity
                    :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7b / and
                    :op1 (s7v / 现实
                        :mod (s7w / 虚拟)
                        :ARG1-of (s7i / identity-91
                            :ARG2 (s7vr / vr)))
                    :op2 (s7x / 现实
                        :mod (s7z / 增强)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7ar / ar))))))
        :temporal (s7t / 目前)
        :aspect state)
    :op2 (s7c / consecutive
        :op1 (s7e / 售卖-01
            :ARG0 s7m
            :ARG1 (s7q / 头盔
                :mod (s7g / 高端)
                :mod (s7j / 级)
                :ARG1-of (s7ii / identity-91
                    :ARG2 (s7pp / product
                        :name (s7n3 / name :op1 "Quest" :op2 "Pro")))
                :ARG1-of (s7hv / have-value-91
                    :ARG2 (s7u / monetary-quantity
                        :quant 1500
                        :unit (s7us / 美元))))
            :place (s7l / country
                :name (s7n4 / name :op1 "美国"))
            :temporal (s7r / 时
                :op1 (s7f / 推出-01
                    :ARG1 s7q
                    :mod (s7gg / 刚)
                    :aspect performance))
            :aspect habitual)
        :op2 (s7j2 / 降价-01
            :ARG1 s7q
            :goal (s7u2 / monetary-quantity
                :quant 999
                :unit (s7us2 / 美元))
            :temporal (s7qq / 其后)
            :aspect performance))
    :op3 (s7p / 定价-01
        :ARG0 (s7pr / 产品
            :mod (s7zz / 最新)
            :ARG1-of (s7ii2 / identity-91
                :ARG2 (s7pq / product
                    :name (s7n5 / name :op1 "Quest" :op2 "3")))
            :ARG0-of (s7zd / 针对-01
                :ARG1 (s7sc / 市场
                    :mod (s7pj / 普及))
                :aspect state))
        :ARG1 (s7u3 / monetary-quantity
            :quant 500
            :unit (s7us3 / 美元))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8d / 下跌-01
        :ARG0 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :mod (s8m / monetary-quantity
                :quant 184
                :unit (s8u / 美元)))
        :temporal (s8t / 后
            :op1 (s8p / 推出-01
                :ARG1 (s8x / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :temporal (s8y / 当日)
        :aspect performance)
    :op2 (s8b / 报-01
        :ARG1 (s8m2 / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8w / date-entity
            :weekday (s8z / 星期一))
        :temporal (s8s / 收市)
        :aspect performance)
    :op3 (s8f / 跌-01
        :ARG0 s8g
        :ARG1 (s8pc / percentage-entity
            :value 0.8)
        :temporal (s8q / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01
        :ARG0 (s9j / 巨擎
            :mod (s9k / 科技)
            :example (s9b / and
                :op1 (s9w / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g / company
                    :name (s9n2 / name :op1 "Google"))))
        :ARG1 (s9r / 竞逐-01
            :ARG1 (s9p / 平台
                :mod (s9d / 对话)
                :mod (s9i / 智能
                    :mod (s9h / 人工))))
        :mod (s9l / 陆续)
        :aspect activity)
    :op2 (s9f / 发布-01
        :polarity -
        :ARG0 (s9c / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9x / 产品
            :mod (s9y / 相关)
            :mod (s9z / 新))
        :place (s9m / 大会
            :mod (s9o / 开发商))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :snt1 (s10s / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10c / company
                :name (s10n / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10u / 吋)
                :part-of (s10m / product
                    :name (s10n2 / name :op1 "MacBook" :op2 "Air")
                    :ARG1-of (s10i / identity-91
                        :ARG2 (s10e / 电脑
                            :mod (s10q / 轻薄)
                            :mod (s10g / 个人)
                            :mod (s10h / 笔记本)))))
            :mod (s10o / 还)
            :mod (s10p / 首次)
            :aspect performance)
        :ARG2 (s10r / 更新-01
            :ARG1 (s10x / 操作系统
                :mod (s10y / 平台
                    :mod (s10z / 各个)))
            :mod (s10w / 年度)
            :aspect performance))
    :snt2 (s10b / and
        :op1 (s10k / 一样-01
            :ARG0 (s10d / and
                :op1 (s10nb / product
                    :name (s10n3 / name :op1 "MacBook" :op2 "Air")
                    :mod (s10xb / 新版))
                :op2 (s10pr / 产品
                    :mod (s10qq / product
                        :name (s10n4 / name :op1 "Mac"))
                    :mod (s10ot / 其他)
                    :ARG1-of (s10fb / 发布-01
                        :temporal (s10wd / date-entity
                            :weekday (s10wk / 星期一))
                        :mod (s10nw / 新)
                        :aspect performance)))
            :aspect state)
        :op2 (s10ct / contrast-91
            :ARG1 (s10dv / 研发-01
                :ARG0 s10c
                :ARG1 (s10cp / 处理器
                    :mod (s10al / 全部))
                :mod (s10zz / 自主)
                :aspect performance)
            :ARG2 (s10pv / 提供-01
                :polarity -
                :ARG0 (s10in / company
                    :name (s10n5 / name :op1 "英特尔")
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10mk / 制造商
                            :mod (s10pm / 处理器))))
                :ARG1 s10cp
                :aspect performance))
        :op3 (s10dr / 下挫-01
            :ARG0 (s10sp / 股价
                :possessor s10in)
            :ARG1 (s10pc / percentage-entity
                :value 4.6)
            :temporal (s10dy / 当日)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1e)
               (document-creation-time :before s2f)
               (s2d :contained s2f)
               (document-creation-time :overlap s3b)
               (s3b :overlap s3g)
               (s3b :overlap s3v)
               (s3v :overlap s3s)
               (document-creation-time :overlap s4k)
               (s4k :overlap s4l)
               (s4l :overlap s4o)
               (document-creation-time :overlap s5p)
               (document-creation-time :before s5b)
               (s5b :depends-on s5r)
               (document-creation-time :before s6z)
               (s6z :before s6s)
               (s6s :overlap s6i)
               (document-creation-time :overlap s7d)
               (document-creation-time :before s7s)
               (s7y :contained s7s)
               (document-creation-time :before s7e)
               (s7e :after s7f)
               (s7e :before s7j2)
               (document-creation-time :overlap s7p)
               (document-creation-time :before s8p)
               (s8p :before s8d)
               (document-creation-time :before s8b)
               (s8w :contained s8b)
               (s8b :overlap s8f)
               (document-creation-time :before s9t)
               (document-creation-time :before s9f)
               (s9t :overlap s9f)
               (document-creation-time :before s10t)
               (s10t :overlap s10r)
               (document-creation-time :overlap s10k)
               (document-creation-time :before s10dv)
               (s10dv :overlap s10pv)
               (document-creation-time :before s10dr))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3b)
            (author :full-affirmative s3g)
            (author :full-affirmative s3v)
            (author :neutral-affirmative s3s)
            (author :full-affirmative s4k)
            (author :full-affirmative s4l)
            (author :full-affirmative s4o)
            (author :full-affirmative s4s)
            (author :full-affirmative s5p)
            (author :full-affirmative s5b)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s5o)
            (author :full-affirmative s6z)
            (author :partial-affirmative s6s)
            (author :full-affirmative s6i)
            (author :full-affirmative s7d)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e)
            (author :full-affirmative s7f)
            (author :full-affirmative s7j2)
            (author :full-affirmative s7p)
            (author :full-affirmative s7zd)
            (author :full-affirmative s8d)
            (author :full-affirmative s8p)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9r)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10r)
            (author :full-affirmative s10k)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10dv)
            (author :full-negative s10pv)
            (author :full-affirmative s10dr))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4p)
            (s4p :same-entity s5e)
            (s5e :same-entity s5g)
            (s5g :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s10c)
            (s1t :same-event s2f)
            (s1p :same-entity s2p)
            (s2p :same-entity s8x)
            (s3d :same-entity s3r)
            (s3r :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6d)
            (s7q :same-entity s7q)
            (s8p :same-event s2f)
            (s7m :same-entity s7m)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1t / 推出-01
        :ARG0 (s1c / company
            :name (s1n / name :op1 "苹果"))
        :ARG1 (s1d / 装置
            :mod (s1m / 首款)
            :mod (s1r / 现实
                :mod (s1z / 增强))
            :possessor s1c
            :ARG1-of (s1i / identity-91
                :ARG2 (s1p / product
                    :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))))
        :aspect performance)
    :op2 (s1f / 定价-01
        :ARG0 s1d
        :ARG1 (s1q / monetary-quantity
            :quant 3499
            :unit (s1u / 美元))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2h / 活动
        :mod (s2x / 西岸
            :part (s2u / country
                :name (s2n3 / name :op1 "美国")))
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3m / 头戴))
        :ARG1 (s3c / and
            :op1 (s3s / 传感器
                :quant 5
                :unit (s3u / 个))
            :op2 (s3j / 镜头
                :quant 12
                :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3e / 配置-01
        :ARG1 (s3r / 荧幕
            :quant 1
            :unit (s3u3 / 面)
            :mod (s3k / 4K))
        :ARG2 (s3y / 眼睛
            :quant 2)
        :mod (s3g / 各)
        :aspect state)
    :op3 (s3h / have-91
        :ARG1 (s3t / 头盔)
        :ARG2 (s3r2 / 荧幕
            :quant 1
            :unit (s3u4 / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3o / 眼部
                    :possessor (s3v / 用家))
                :aspect habitual))
        :place (s3f / 正面)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 相同-01
        :ARG0 (s4c / 控制-01
            :ARG1 (s4h / 头盔)
            :instrument (s4e / and
                :op1 (s4y / 眼球)
                :op2 (s4s / 手部)
                :op3 (s4v / 语音))
            :aspect state)
        :companion (s4r / 传闻
            :temporal (s4q / 早前))
        :aspect state)
    :op2 (s4d / and
        :op1 (s4l / 连线-01
            :ARG0 s4h
            :companion (s4m / 电脑
                :possessor (s4p / company
                    :name (s4n / name :op1 "苹果"))
                :mod (s4k / Mac))
            :aspect state)
        :op2 (s4o / 操作-01
            :ARG0 s4h
            :ARG1 s4m
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5c / 处理器
            :possessor (s5g / company
                :name (s5n / name :op1 "苹果"))
            :mod (s5m / M2))
        :aspect state)
    :op2 (s5s / 表示-01
        :ARG0 s5g
        :ARG1 (s5r / 减少-01
            :ARG0 (s5z / 处理器
                :mod (s5k / R1)
                :ARG1-of (s5y / 研发-01
                    :mod (s5d / 专门)
                    :mod (s5x / 新)
                    :aspect performance))
            :ARG1 (s5b / 不适
                :temporal (s5t / 时
                    :op1 (s5o / 操作-01
                        :ARG0 (s5u / 用家)
                        :aspect activity)))
            :aspect process)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6b / and
        :op1 (s6u / 上市-01
            :ARG0 (s6d / 显示器
                :mod (s6m / 头戴))
            :temporal (s6e / 初
                :op1 (s6y / 明年))
            :place (s6k / country
                :name (s6n2 / name :op1 "美国"))
            :aspect process)
        :op2 (s6i / identity-91
            :ARG1 (s6j / 价格)
            :ARG2 (s6q / monetary-quantity
                :quant 3499
                :unit (s6x / 美元))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 主导-01
        :ARG0 (s7m / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7s / 收购-01
                :ARG1 (s7o / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7d / date-entity
                    :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7v / and
                    :op1 (s7v1 / 现实
                        :mod (s7x / 虚拟)
                        :mod (s7vr / VR))
                    :op2 (s7v2 / 现实
                        :mod (s7z / 增强)
                        :mod (s7ar / AR)))))
        :temporal (s7e / 目前)
        :aspect state)
    :op2 (s7c / consecutive
        :op1 (s7r / 售卖-01
            :ARG0 s7m
            :ARG1 (s7q / 头盔
                :mod (s7g / 级
                    :mod (s7g2 / 高端))
                :possessor s7m
                :ARG1-of (s7i / identity-91
                    :ARG2 (s7p / product
                        :name (s7n3 / name :op1 "Quest" :op2 "Pro"))))
            :extent (s7y / monetary-quantity
                :quant 1500
                :unit (s7u / 美元))
            :temporal (s7t / 时
                :op1 (s7w / 推出-01
                    :ARG1 s7q
                    :mod (s7l / 刚)
                    :aspect performance))
            :place (s7c2 / country
                :name (s7n4 / name :op1 "美国"))
            :aspect performance)
        :op2 (s7j / 降价-01
            :ARG1 s7q
            :goal (s7y2 / monetary-quantity
                :quant 999
                :unit (s7u2 / 美元))
            :temporal (s7f2 / 其后)
            :aspect performance))
    :op3 (s7f / 定价-01
        :ARG0 (s7z2 / 产品
            :mod (s7t2 / 最新)
            :mod (s7k2 / 款)
            :ARG0-of (s7d2 / 针对-00
                :ARG1 (s7m2 / 市场
                    :mod (s7p2 / 普及)))
            :ARG1-of (s7i2 / identity-91
                :ARG2 (s7p3 / product
                    :name (s7n5 / name :op1 "Quest" :op2 "3"))))
        :ARG1 (s7y3 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8d / 下跌-01
        :ARG0 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :mod (s8m / monetary-quantity
                :quant 184
                :unit (s8u / 美元))
            :temporal (s8x / 当日))
        :temporal (s8e / 后
            :op1 (s8t / 推出-01
                :ARG1 (s8p / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8b / 报-01
        :ARG1 (s8q / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8s / 收市
            :temporal (s8w / date-entity
                :weekday (s8w2 / 星期一)))
        :aspect performance)
    :op3 (s8f / 跌-01
        :ARG0 s8g
        :ARG1 (s8r / percentage-entity
            :value 0.8)
        :ARG2 (s8y / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01
        :ARG0 (s9j / 巨擎
            :mod (s9k / 科技)
            :example (s9e / and
                :op1 (s9m / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g2 / company
                    :name (s9n2 / name :op1 "Google"))))
        :ARG2 (s9c / 竞逐-01
            :ARG1 (s9p / 平台
                :mod (s9d / 对话)
                :mod (s9i / 智能
                    :mod (s9r / 人工))))
        :mod (s9l / 陆续)
        :aspect activity)
    :op2 (s9f / 发布-01
        :ARG0 (s9g / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9x / 产品
            :mod (s9y / 新)
            :mod (s9z / 相关))
        :place (s9h / 大会
            :mod (s9o / 开发商))
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :snt1 (s10s / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10c / company
                :name (s10n / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10u / 吋)
                :part-of (s10e / 电脑
                    :mod (s10b / 笔记本)
                    :mod (s10g / 个人)
                    :mod (s10x / 型
                        :mod (s10y / 轻薄))
                    :ARG1-of (s10i / identity-91
                        :ARG2 (s10p / product
                            :name (s10n2 / name :op1 "MacBook" :op2 "Air")))))
            :mod (s10f / 首次)
            :mod (s10h / 还)
            :aspect performance)
        :ARG2 (s10k / 更新-01
            :ARG1 (s10o / 操作系统
                :mod (s10l / 平台)
                :mod (s10m / 各个))
            :mod (s10q / 年度)
            :aspect performance))
    :snt2 (s10r / and
        :op1 (s10w / 一样-01
            :ARG0 (s10z / product
                :name (s10n3 / name :op1 "MacBook" :op2 "Air")
                :mod (s10z2 / 新版))
            :companion (s10d / 产品
                :mod (s10d2 / 其他)
                :mod (s10d3 / Mac)
                :ARG1-of (s10r2 / 发布-01
                    :mod (s10d4 / 新)
                    :temporal (s10d5 / date-entity
                        :weekday (s10d6 / 星期一))
                    :aspect performance))
            :aspect state)
        :op2 (s10j / contrast-91
            :ARG1 (s10y2 / 研发-01
                :ARG0 s10c
                :ARG1 (s10r3 / 处理器
                    :mod (s10q2 / 全部))
                :mod (s10z3 / 自主)
                :aspect performance)
            :ARG2 (s10y3 / 提供-01
                :ARG0 (s10m2 / 制造商
                    :mod (s10c2 / 处理器)
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10in / company
                            :name (s10n4 / name :op1 "英特尔"))))
                :ARG1 s10r3
                :polarity -
                :aspect performance))
        :op3 (s10x2 / 下挫-01
            :ARG0 (s10g2 / 股价
                :possessor s10in)
            :ARG1 (s10pc / percentage-entity
                :value 4.6)
            :temporal (s10dd / 当日)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1f)
               (document-creation-time :before s2d)
               (s2d :contained s2f)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3e)
               (document-creation-time :overlap s3h)
               (document-creation-time :overlap s4x)
               (document-creation-time :overlap s4l)
               (document-creation-time :overlap s4o)
               (document-creation-time :overlap s5p)
               (document-creation-time :before s5s)
               (s5s :depends-on s5r)
               (document-creation-time :before s6a)
               (document-creation-time :after s6u)
               (document-creation-time :overlap s6i)
               (document-creation-time :overlap s7b)
               (document-creation-time :before s7d)
               (s7d :contained s7s)
               (document-creation-time :before s7r)
               (s7r :after s7w)
               (s7r :before s7j)
               (document-creation-time :overlap s7f)
               (document-creation-time :before s8t)
               (s8t :before s8d)
               (document-creation-time :before s8w)
               (s8w :contained s8b)
               (s8w :overlap s8f)
               (document-creation-time :overlap s9t)
               (document-creation-time :before s9f)
               (document-creation-time :before s10d5)
               (s10d5 :contained s10t)
               (s10d5 :contained s10r2)
               (s10t :overlap s10k)
               (document-creation-time :before s10y2)
               (document-creation-time :before s10y3)
               (document-creation-time :before s10x2)
               (document-creation-time :overlap s10w))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1f)
            (author :full-affirmative s2f)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3h)
            (author :full-affirmative s3z)
            (author :full-affirmative s4x)
            (author :full-affirmative s4c)
            (author :full-affirmative s4l)
            (author :full-affirmative s4o)
            (author :full-affirmative s5p)
            (author :full-affirmative s5s)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s5o)
            (author :full-affirmative s6a)
            (author :full-affirmative s6u)
            (author :full-affirmative s6i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7s)
            (author :full-affirmative s7r)
            (author :full-affirmative s7w)
            (author :full-affirmative s7j)
            (author :full-affirmative s7f)
            (author :full-affirmative s8t)
            (author :full-affirmative s8d)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9c)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10k)
            (author :full-affirmative s10w)
            (author :full-affirmative s10r2)
            (author :full-affirmative s10y2)
            (author :full-negative s10y3)
            (author :full-affirmative s10x2))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4p)
            (s4p :same-entity s5g)
            (s5g :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s9g)
            (s9g :same-entity s10c)
            (s1p :same-entity s2p)
            (s2p :same-entity s3t)
            (s3t :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6d)
            (s6d :same-entity s8p)
            (s1f :same-event s6i)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name
            :op1 "苹果"))
    :ARG1 (s1x3 / 装置
        :mod (s1x4 / 增强
            :mod (s1x5 / 现实))
        :mod (s1x6 / 首款)
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1p2 / product
                :name (s1n2 / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1x7 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 发布-01
    :ARG0 (s2x2 / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2x3 / product
        :name (s2n2 / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2x4 / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :timezone (s2x5 / 西岸
            :part-of (s2x6 / 美国)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a3 / and
    :op1 (s4x3 / 相同-01
        :ARG1 (s4x / 传闻
            :mod (s4x14 / 早前))
        :aspect state)
    :op2 (s4x15 / 控制-01
        :ARG1 (s4x17 / 头盔)
        :manner-of (s4x6 / 透过
            :ARG1 (s4a / and
                :op1 (s4x9 / 眼球)
                :op2 (s4x8 / 手部)
                :op3 (s4x5 / 语音)))
        :aspect state)
    :op3 (s4a4 / and
        :op1 (s4x16 / 连线-01
            :ARG1 (s4p / product
                :name (s4n3 / name
                    :op1 "Mac"
                    :op2 "电脑")
                :possessor (s4c / company
                    :name (s4n / name
                        :op1 "苹果")))
            :aspect state)
        :op2 (s4x18 / 操作-01
            :ARG1 s4p
            :instrument (s4s / s4x17)
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x19 / 配有-01
        :ARG1 (s5x15 / 头盔)
        :ARG2 (s5p / product
            :name (s5n2 / name
                :op1 "M2"
                :op2 "处理器")
            :possessor-of (s5c / company
                :name (s5n / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5x3 / 表示-01
        :ARG0 (s5x4 / 公司)
        :ARG1 (s5x / 减少-01
            :ARG0 (s5p2 / product
                :name (s5n3 / name
                    :op1 "R1"
                    :op2 "处理器")
                :ARG1-of (s5x10 / 研发
                    :ARG0 s5x4
                    :mod (s5x11 / 专门)
                    :mod (s5x9 / 新)
                    :aspect performance))
            :ARG1 (s5x2 / 不适
                :temporal (s5x5 / 时
                    :op1 (s5x12 / 操作-01
                        :ARG0 (s5x8 / 用家))))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x6 / 指-02
    :ARG0 (s6c3 / company
        :name (s6n2 / name
            :op1 "苹果"))
    :ARG1 (s6x7 / 上市-01
        :ARG0 (s6x2 / 显示器
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :unit (s6x4 / 美元)
                    :quant 3499))
            :mod (s6x5 / 头戴))
        :place (s6c / country
            :name (s6n / name
                :op1 "美国"))
        :aspect performance
        :temporal (s6x / 初
            :op1 (s6x3 / 明年)))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name
                :op1 "Meta")
            :ARG0-of (s7x / 收购-01
                :ARG1 (s7c3 / company
                    :name (s7n6 / name
                        :op1 "Oculus"))
                :time (s7t / time
                    :year 2014)
                :aspect performance))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔
                :mod (s7a4 / and
                    :op1 (s7x8 / 现实
                        :mod (s7x9 / 虚拟)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7p / product
                                :name (s7n7 / name
                                    :op1 "VR"))))
                    :op2 (s7x10 / 现实
                        :mod (s7x11 / 增强)
                        :ARG1-of (s7i3 / identity-91
                            :ARG2 (s7p2 / product
                                :name (s7n8 / name
                                    :op1 "AR")))))))
        :aspect performance
        :temporal (s7x12 / 目前))
    :op2 (s7s / 售卖-01
        :ARG0 s7c
        :ARG1 (s7h2 / 头盔
            :mod (s7n2 / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g / 高端)
            :mod (s7l / 级))
        :place (s7c2 / country
            :name (s7n3 / name
                :op1 "美国"))
        :value (s7m2 / money-quantity
            :quant 1500
            :unit "美元")
        :aspect performance
        :temporal (s7x13 / 时
            :op1 (s7x2 / 推出-01
                :ARG1 s7h2
                :mod (s7x3 / 刚))))
    :op3 (s7r / 降价-01
        :ARG1 s7h2
        :value (s7m3 / money-quantity
            :quant 999
            :unit "美元")
        :aspect performance
        :temporal (s7x4 / 后
            :op1 "其"))
    :op4 (s7p3 / 定价-01
        :ARG1 (s7h3 / 头盔
            :mod (s7n4 / name
                :op1 "Quest"
                :op2 3)
            :mod (s7n5 / 最新款)
            :mod (s7p4 / 产品)
            :ARG0-of (s7x5 / 针对-01
                :ARG1 (s7x7 / 市场
                    :mod (s7x6 / 普及))
                :aspect state))
        :value (s7m4 / money-quantity
            :quant 500
            :unit "美元")
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 下跌-01
    :ARG1 (s8x3 / 股价
        :possessor-of (s8c / company
            :name (s8n2 / name
                :op1 "苹果"))
        :mod (s8x4 / 高位
            :quant 184
            :unit (s8u / 美元)
            :temporal (s8d / 当日))
        :ARG0-of (s8x9 / 跌-01
            :ARG1 (s8p2 / percentage-entity
                :value 0.8)
            :temporal (s8x10 / 较前一日)
            :aspect performance))
    :ARG2 (s8x5 / 报-01
        :ARG1 s8x3
        :ARG2 (s8m / money-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8x8 / 收市
            :weekday (s8x7 / 星期一))
        :aspect state)
    :temporal (s8x2 / 后
        :op1 (s8x11 / 推出-01
            :ARG1 (s8p / product
                :name (s8n / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 推出-01
        :ARG0 (s10x2 / company
            :name (s10n / name
                :op1 "苹果"))
        :ARG1 (s10x3 / 电脑
            :name (s10n2 / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10x4 / 笔记本
                :mod (s10x5 / 个人)
                :mod (s10x6 / 轻薄型))
            :possessor-of (s10x7 / 版本
                :unit (s10x8 / 吋)
                :quant 15))
        :ordinal-entity (s10x9 / 首次)
        :condition (s10x10 / 除开-01
            :ARG1 (s10x11 / 更新-01
                :ARG1 (s10x12 / 系统
                    :mod (s10x13 / 操作
                        :mod (s10x14 / 平台
                            :mod (s10x15 / 各个))))
                :aspect habitual
                :mod (s10x16 / 年度)))
        :aspect performance)
    :op2 (s10x17 / 研发-01
        :ARG0 s10x2
        :ARG1 (s10x18 / 处理器
            :mod (s10x19 / 全部)
            :ARG1-of (s10x37 / 一样-02
                :ARG1 (s10x20 / 产品
                    :mod (s10m / mac)
                    :mod (s10x24 / 其他)
                    :aspect performance
                    :ARG1-of (s10x22 / 发布-01
                        :weekday (s10x23 / 星期一)
                        :mod (s10x21 / 新)
                        :aspect performance))
                :aspect state)
            :possessor (s10p / product
                :name (s10n5 / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :mod (s10x28 / 自主)
        :aspect habitual)
    :op3 (s10b / but-91
        :ARG2 (s10x25 / 提供-01
            :ARG0 (s10x26 / 制造商
                :name (s10n3 / name
                    :op1 "英特尔")
                :mod (s10x27 / 处理器))
            :ARG1 s10x18
            :aspect state))
    :op4 (s10x33 / 下挫-01
        :ARG0 (s10x34 / 股价
            :possessor (s10c / company
                :name (s10n4 / name
                    :op1 "英特尔")))
        :ARG1 (s10p2 / percentage-entity
            :value 4.6)
        :day (s10x36 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :before s1x7)
        (document-creation-time :before s2x)
        (s3x :overlap s3x8)
        (s3x :overlap s3h)
        (present-reference :overlap s3x16)
        (present-reference :contained s3x)
        (s4x15 :overlap s4x16)
        (s4x16 :overlap s4x18)
        (document-creation-time :before s4x3)
        (s5x19 :after s5x3)
        (document-creation-time :before s5x10)
        (s5x10 :before s5x2)
        (present-reference :overlap s5x)
        (document-creation-time :before s6x6)
        (s6x6 :after s6x7)
        (s7d :before s7s)
        (s7s :after s7r)
        (s7s :after s7p3)
        (s7x12 :after s7x13)
        (s7c :contained s7x12)
        (document-creation-time :before s7x)
        (s7x2 :after s7r)
        (document-creation-time :before s7x5)
        (s8x :before s8x9)
        (s8x :after s8x5)
        (s8x2 :after s8x)
        (document-creation-time :before s8x11)
        (s8x :after s8x11)
        (s9x :overlap s9x10)
        (document-creation-time :before s9x)
        (s10x :overlap s10x22)
        (s10x :after s10x17)
        (s10x :overlap s10x33)
        (document-creation-time :before s10x)
        (s10x11 :after s10x)
        (s10x17 :after s10x33))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x7)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3h)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x15)
        (author :neutral-affirmative s4x16)
        (author :neutral-affirmative s4x18)
        (author :full-affirmative s4x15)
        (root :modal author)
        (author :full-affirmative s5x19)
        (author :full-affirmative s5x10)
        (author :partial-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x19)
        (root :modal author)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x6)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7d)
        (author :full-affirmative s7s)
        (author :full-affirmative s7r)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7p3)
        (author :full-affirmative s7d)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-negative s9x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x10)
        (author :full-affirmative s9x)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x33)
        (author :full-negative s10x25)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x37)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17))
    :coref ((s1p2 :same-entity s4x17)))

### Differences between run 1 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :mod 现实; 现实 :mod 增强; 装置 :possessor company; and :op2 定价-01; 定价-01; 定价-01 :ARG0 装置; 定价-01 :ARG1 monetary-quantity; 定价-01 :aspect state
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 活动 :place 西岸; 西岸 :part country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 眼睛 :unit 个; 个; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; 头盔 :part 正面; 展示-01 :ARG0 荧幕; 用家 :part 眼部; 展示-01 :aspect state
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01 :ARG1 传闻; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product; name :op2 "电脑"; product :possessor company; and :op2 操作-01; 操作-01 :ARG1 product ... (2 more)
  you have, the gold does not: and :op1 控制-01; 控制-01 :instrument and; 控制-01 :manner 相同-01; 相同-01 :ARG0 传闻; and :op2 连线-01; 连线-01 :ARG0 头盔; and :op3 操作-01; 操作-01 :ARG0 头盔; 操作-01 :ARG1 电脑; 电脑; 电脑 :possessor company; 电脑 :mod product
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; name :op2 "处理器"; company :possessor product; 减少-01 :ARG0 product; name :op2 "处理器"; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 表示-01 :aspect state
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :possessor company; 处理器 :mod product; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod product; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :mod 专门; 研发-01 :mod 新; 研发-01 :aspect performance; 操作-01 :aspect activity ... (1 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 上市-01 :aspect process; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; name :op1 "VR"; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 头盔 :mod name; name; 售卖-01 :value money-quantity; money-quantity; money-quantity :quant 1500; money-quantity :unit "美元"; 售卖-01 :aspect performance ... (23 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; identity-91 :ARG2 vr; vr; identity-91 :ARG2 ar; ar; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01; identity-91 :ARG1 头盔; identity-91; have-value-91 :ARG1 头盔 ... (30 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 高位 :temporal 当日; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (3 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; 高位 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; 下跌-01 :temporal 当日; and :op2 报-01; 报-01 :ARG1 monetary-quantity; monetary-quantity ... (9 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-01; and; 投入-01 :aspect activity; and :op2 发布-01
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统; 系统 :mod 操作 ... (23 more)
  you have, the gold does not: and :snt1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; product :part 版本; identity-91 :ARG1 product; identity-91; identity-91 :ARG2 电脑; 电脑 :mod 轻薄; 轻薄; 电脑 :mod 个人; 推出-01 :mod 还; 还; 推出-01 :mod 首次 ... (38 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (author :full-affirmative 发布-01(s2)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative 搭载-01(s3)); (document-creation-time :before 相同-01(s4)); (author :neutral-affirmative 连线-01(s4)); (author :neutral-affirmative 操作-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)); (推出-01(s7) :after 降价-01(s7)) ... (18 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (author :full-affirmative 定价-01(s1)); (date-entity(s2) :contained 发布-01(s2)); (company(s1) :same-entity company(s2)); (推出-01(s1) :same-event 发布-01(s2)); (product(s1) :same-entity product(s2)); (document-creation-time :overlap 搭载-01(s3)); (have-91(s3) :overlap 展示-01(s3)); (author :neutral-affirmative 展示-01(s3)); (显示器(s3) :same-entity 头盔(s3)); (document-creation-time :overlap 控制-01(s4)); (author :full-affirmative 连线-01(s4)); (author :full-affirmative 操作-01(s4)); (company(s2) :same-entity company(s4)); (头盔(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :depends-on 减少-01(s5)); (author :full-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)); (company(s4) :same-entity company(s5)); (company(s5) :same-entity 公司(s5)); (头盔(s4) :same-entity 头盔(s5)); (指-02(s6) :before 上市-01(s6)); (上市-01(s6) :overlap identity-91(s6)); (author :partial-affirmative 上市-01(s6)); (author :full-affirmative identity-91(s6)) ... (30 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :mod 现实; 现实 :mod 增强; 装置 :possessor company; and :op2 定价-01; 定价-01; 定价-01 :ARG0 装置; 定价-01 :ARG1 monetary-quantity; 定价-01 :aspect state
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 活动 :mod 西岸; 西岸 :part country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 眼睛 :unit 个; 个; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG2 眼睛; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect habitual; have-91 :place 正面
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 相同-01 :ARG1 传闻; 传闻 :mod 早前; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; 连线-01 :ARG1 product; product; product :name name; name :op1 "Mac"; name :op2 "电脑"; product :possessor company; name ... (3 more)
  you have, the gold does not: 相同-01 :ARG0 控制-01; 控制-01 :instrument and; 相同-01 :companion 传闻; 传闻 :temporal 早前; and :op2 and; 连线-01 :ARG0 头盔; 连线-01 :companion 电脑; 电脑; 电脑 :possessor company; 电脑 :mod Mac; Mac; 操作-01 :ARG0 头盔; 操作-01 :ARG1 电脑
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op1 "M2"; name :op2 "处理器"; company :possessor product; name; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product; product; product :name name; name ... (10 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :possessor company; 处理器 :mod M2; M2; 表示-01 :ARG0 company; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod R1; R1; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :mod 专门 ... (5 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 上市-01 :aspect process; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 头盔 :mod name; 头盔 :mod 高端; name; 售卖-01 :value money-quantity; money-quantity ... (28 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 现实 :mod AR; AR; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01; 级 :mod 高端; 头盔 :possessor company; identity-91 :ARG1 头盔 ... (31 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元; 收市 :weekday 星期一 ... (2 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; 高位 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :quant 179.58 ... (8 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01 :ARG1 竞逐-01; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-01; and; 投入-01 :ARG2 竞逐-01; 投入-01 :aspect activity; and :op2 发布-01
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统; 系统 :mod 操作 ... (24 more)
  you have, the gold does not: and :snt1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 电脑 :part 版本; 电脑 :mod 个人; 电脑 :mod 型; 型; 型 :mod 轻薄; 轻薄; identity-91 :ARG1 电脑; identity-91; identity-91 :ARG2 product; 推出-01 :mod 首次 ... (36 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap 配置-01(s3)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :neutral-affirmative 连线-01(s4)); (author :neutral-affirmative 操作-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)) ... (27 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (author :full-affirmative 定价-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (document-creation-time :overlap 搭载-01(s3)); (document-creation-time :overlap 配置-01(s3)); (document-creation-time :overlap have-91(s3)); (author :full-affirmative 展示-01(s3)); (product(s2) :same-entity 头盔(s3)); (document-creation-time :overlap 相同-01(s4)); (document-creation-time :overlap 连线-01(s4)); (document-creation-time :overlap 操作-01(s4)); (author :full-affirmative 连线-01(s4)); (author :full-affirmative 操作-01(s4)); (company(s2) :same-entity company(s4)); (头盔(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :depends-on 减少-01(s5)); (author :full-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)); (company(s4) :same-entity company(s5)); (头盔(s4) :same-entity 头盔(s5)); (document-creation-time :after 上市-01(s6)); (document-creation-time :overlap identity-91(s6)) ... (34 more)

## Practice document 3 (zh-t0010)

The document, one sentence per line: the sentence number, a tab, its words.

1	2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
2	此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。
3	本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。
4	在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “ 彩礼 ” 。
5	彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。
6	不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。
7	但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。
8	这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50 万元 彩礼 钱 ， 否则 拒绝 男女 双方 结婚 的 情况 。
9	中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央 一号 文件 ， 其中 就 有 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
10	“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 、 大操大办 等 重点 领域 突出 问题 专项 治理 。 推进 农村 丧葬 习俗 改革 。 ” —— 中共 中央 国务院 关于 做好 2023 年 全面 推进 乡村 振兴 重点 工作 的 意见
11	此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 承诺书 ， 以 抵制 “ 天价 彩礼 ” 。
12	但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存在 的 重男轻女 思想 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1f / 发布-01
        :ARG0 (s1g / government-organization
            :name (s1gn / name :op1 "中国" :op2 "政府"))
        :ARG1 (s1w / 文件
            :mod (s1m / 中央)
            :mod (s1o / 一号)
            :mod (s1y / date-entity :year 2023)
            :ARG0-of (s1q / 强调-01
                :ARG1 (s1r / 任务
                    :mod (s1z / 振兴-01
                        :ARG1 (s1x / 乡村)
                        :aspect process))
                :aspect performance))
        :temporal (s1d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op2 (s1t / 提及-01
        :ARG0 s1w
        :ARG1 (s1v / 整治-01
            :ARG1 (s1p / 问题
                :topic (s1c / 彩礼
                    :mod (s1h / 天价)
                    :place (s1n2 / 农村)))
            :aspect process)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2f / 发布-01
        :ARG0 (s2g / 政府
            :mod (s2l / 地方)
            :quant (s2b / 部分))
        :ARG1 (s2w / 文件)
        :temporal (s2e / 此前)
        :mod (s2m / 也)
        :aspect performance)
    :op2 (s2j / 禁止-01
        :ARG0 s2w
        :ARG1 (s2s / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2h / 天价))
            :aspect process)
        :aspect performance)
    :op3 (s2y / 要求-02
        :ARG0 s2w
        :ARG2 (s2d / 摒弃-01
            :ARG1 (s2x / 习俗
                :quant (s2k / 这)
                :unit (s2u / 种)
                :mod (s2v / 落后))
            :aspect process)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3t / 带-03
    :ARG0 (s3p / person
        :ARG1-of (s3r / have-org-role-92
            :ARG2 (s3c / company
                :name (s3cn / name :op1 "维基" :op2 "新闻"))
            :ARG3 (s3j / 记者)))
    :ARG1 (s3y / 您
        :refer-person 2nd
        :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG0 s3y
        :ARG1 (s3q / 情况
            :mod (s3s / 实际)
            :topic (s3c2 / 彩礼
                :place (s3k / country
                    :name (s3kn / name :op1 "中国")))))
    :place (s3z / 专题
        :mod (s3b / 本期)
        :mod (s3w / 新闻))
    :aspect endeavor)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :ARG1 (s4m / 民间
            :place (s4k / country
                :name (s4kn / name :op1 "中国")))
        :ARG2 (s4x / 习俗
            :quant 1
            :unit (s4u / 种))
        :aspect state)
    :op2 (s4g / 给予-01
        :ARG0 (s4n / 新郎)
        :ARG1 (s4o / or
            :op1 (s4p / 财产)
            :op2 (s4q / 首饰)
            :quant (s4y / 一部分))
        :ARG2 (s4r / 新娘)
        :temporal (s4t / 时
            :op1 (s4j / 结婚-01
                :ARG0 (s4v / 男女)
                :aspect activity))
        :purpose (s4z / 作为-02
            :ARG1 (s4b / 聘礼
                :mod (s4w / 结婚))
            :aspect performance)
        :aspect habitual)
    :op3 (s4c / 称为-01
        :ARG1 s4x
        :ARG2 (s4h / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5f / 夫妻
        :quant 2
        :unit (s5r / 人))
    :mod (s5t / 通常)
    :temporal (s5h / 婚后)
    :purpose (s5y / 用于-01
        :ARG0 s5c
        :ARG1 (s5g / 购置-01
            :ARG1 (s5o / or
                :op1 (s5k / 家具)
                :op2 (s5u / 用品
                    :mod (s5v / 生活)))
            :aspect performance)
        :aspect performance)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :polarity -
        :ARG0 (s6c / 彩礼
            :place (s6d / 地区
                :mod (s6b / 不同)))
        :mod (s6t / 通常)
        :aspect state)
    :op2 (s6j / 决定-01
        :ARG0 (s6n / 女方)
        :ARG1 (s6m / 金额)
        :temporal (s6q / 前
            :op1 (s6k / 结婚-01
                :aspect activity))
        :mod (s6e / 也)
        :manner (s6v / 视-01
            :ARG0 s6n
            :ARG1 (s6w / 条件
                :possessor (s6x / 男方))
            :aspect performance)
        :aspect habitual)
    :op3 (s6h / 出现-01
        :ARG0 (s6r / 地区
            :quant (s6s / 大部分)
            :place (s6z / country
                :name (s6zn / name :op1 "中国")))
        :ARG1 (s6p / 习俗
            :quant (s6g / 这)
            :unit (s6i / 种))
        :mod (s6u / 均)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG2 (s7d / 导致-01
        :ARG0 (s7a / and
            :op1 (s7e / 出现-01
                :ARG0 (s7c / country
                    :name (s7cn / name :op1 "中国"))
                :ARG1 (s7x / 现象
                    :mod (s7w / 萎缩-01
                        :ARG0 (s7p / 人口)
                        :aspect process))
                :aspect state)
            :op2 (s7m / 均匀-01
                :polarity -
                :ARG0 (s7r / 比例
                    :mod (s7n / 男女))
                :aspect state))
        :ARG1 (s7k / 困难-01
            :ARG0 (s7j / 结婚-01
                :place s7c
                :aspect activity)
            :degree (s7i / 极为)
            :aspect state)
        :temporal (s7t / 来
            :op1 (s7y / 近年))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况
            :quant (s8t / 这些))
        :ARG1 (s8f / 费用
            :mod (s8h / 彩礼))
        :ARG2 (s8s / 飙升-01
            :ARG0 s8f
            :aspect process)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8v / 平均)
            :place (s8r / 地区
                :quant (s8u / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 140000
            :unit (s8y / 元)
            :mod (s8z / 惊人))
        :aspect performance)
    :op3 (s8e / 出现-01
        :ARG1 (s8b / and
            :op1 (s8j / 要求-02
                :ARG0 (s8n / 家属
                    :mod (s8o / 女方))
                :ARG1 (s8x / 男方)
                :ARG2 (s8i / 给予-01
                    :ARG0 s8x
                    :ARG1 (s8h2 / 钱
                        :mod (s8h3 / 彩礼)
                        :quant (s8k2 / monetary-quantity
                            :quant 500000
                            :unit (s8y2 / 元)
                            :mod (s8l2 / 至少)))
                    :aspect process)
                :aspect performance)
            :op2 (s8l / 拒绝-01
                :ARG0 s8n
                :ARG1 (s8r2 / 结婚-01
                    :ARG0 (s8w2 / 双方
                        :mod (s8m2 / 男女))
                    :aspect process)
                :mod (s8ow / 否则)
                :aspect performance))
        :mod (s8w / 甚至)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "中国" :op2 "政府"))
        :ARG1 (s9c / 彩礼)
        :ARG2 (s9l / 陋习)
        :aspect state)
    :op2 (s9k / 开始-01
        :ARG0 s9g
        :ARG1 (s9z / 治理-02
            :ARG0 s9g
            :ARG1 s9c
            :manner (s9m / 逐步)
            :aspect process)
        :temporal (s9h / 后
            :op1 (s9j / 进入-01
                :ARG0 s9g
                :ARG1 (s9y / date-entity :year 2000)
                :aspect performance))
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9o / 中央)
            :mod (s9p2 / 一号)
            :mod (s9x / date-entity :year 2023))
        :temporal (s9d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op4 (s9t / 提及-01
        :ARG0 s9w
        :ARG1 (s9s / 整治-01
            :ARG1 (s9p / 问题
                :topic (s9c2 / 彩礼
                    :mod (s9h2 / 天价)
                    :place (s9n / 农村)))
            :aspect process)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 健全-01
        :ARG1 (s10c / 体系
            :mod (s10d / 乡村)
            :mod (s10e / 治理)
            :mod (s10f / 党组织))
        :aspect process)
    :op2 (s10g / 加强-01
        :ARG1 (s10h / 建设-01
            :ARG1 (s10i / 文明
                :mod (s10j / 精神)
                :place (s10k / 农村))
            :aspect process)
        :aspect process)
    :op3 (s10l / 带头-01
        :ARG0 (s10m / and
            :op1 (s10n / 党员)
            :op2 (s10o / 干部))
        :ARG1 (s10p / 示范-01
            :ARG0 s10m
            :aspect process)
        :aspect process)
    :op4 (s10q / 开展-01
        :ARG0 s10m
        :ARG1 (s10r / 治理-02
            :ARG1 (s10s / 问题
                :mod (s10t / 突出)
                :place (s10u / 领域
                    :mod (s10v / 重点))
                :example (s10w / and
                    :op1 (s10x / 彩礼
                        :mod (s10y / 高价))
                    :op2 (s10z / 大操大办-00
                        :aspect process)))
            :mod (s10a2 / 专项)
            :aspect process)
        :aspect process)
    :op5 (s10b2 / 推进-01
        :ARG1 (s10c2 / 改革-01
            :ARG1 (s10d2 / 习俗
                :mod (s10e2 / 丧葬)
                :place s10k)
            :aspect process)
        :aspect process)
    :ARG1-of (s10f2 / have-source-91
        :ARG2 (s10g2 / 意见
            :possessor (s10h2 / government-organization
                :name (s10n2 / name :op1 "中共" :op2 "中央" :op3 "国务院"))
            :topic (s10i2 / 工作
                :mod (s10j2 / 重点)
                :mod (s10k2 / date-entity :year 2023)
                :topic (s10m2 / 振兴-01
                    :ARG1 (s10o2 / 乡村)
                    :mod (s10p2 / 全面)
                    :aspect process)))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府
            :mod (s11l / 地方))
        :ARG1 (s11w / 文件)
        :temporal (s11e / 此前)
        :mod (s11m / 也)
        :aspect performance)
    :op2 (s11h / 举行-01
        :ARG0 s11g
        :ARG1 (s11i / 活动
            :mod (s11j / 相关))
        :aspect performance)
    :op3 (s11k / 禁止-01
        :ARG0 s11g
        :ARG1 (s11s / 收取-01
            :ARG0 (s11n / 女方)
            :ARG1 (s11c / 彩礼
                :mod (s11t / 天价))
            :aspect process)
        :aspect performance)
    :op4 (s11p / 举办-01
        :ARG0 s11g
        :ARG1 (s11q / 婚礼
            :mod (s11r / 集体))
        :place (s11u / 体育馆)
        :aspect performance)
    :op5 (s11y / 要求-02
        :ARG0 s11g
        :ARG1 s11n
        :ARG2 (s11z / 签署-01
            :ARG0 s11n
            :ARG1 (s11b / 承诺书
                :mod (s11d / 公开))
            :purpose (s11x / 抵制-01
                :ARG1 s11c
                :aspect performance)
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG2 (s12a / and
        :op1 (s12d / 得到-01
            :polarity -
            :ARG0 (s12m / 举措
                :mod (s12z / 这)
                :quant 1)
            :ARG1 (s12e / 肯定-01
                :aspect state)
            :aspect performance)
        :op2 (s12h / 回复-03
            :ARG0 (s12n / 网民
                :quant (s12q / 大部分))
            :place (s12x / 下方
                :op1 (s12l / 留言
                    :mod (s12r / 相关)))
            :aspect performance)
        :op3 (s12i / 认为-01
            :ARG0 s12n
            :ARG1 (s12c / and
                :op1 (s12s / 系-01
                    :ARG0 s12m
                    :ARG1 (s12t / 本末倒置-00
                        :aspect state)
                    :aspect state)
                :op2 (s12g / 管理-01
                    :ARG1 (s12k / 思想
                        :mod (s12j / 重男轻女-00)
                        :ARG1-of (s12y / 存在-01
                            :ARG0 (s12o / 民众)
                            :aspect state))
                    :mod (s12w / 先)
                    :aspect process))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1f)
               (s1d :contained s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1t)
               (s1t :depends-on s1v)
               (s1q :depends-on s1z)
               (document-creation-time :before s2f)
               (document-creation-time :before s2e)
               (s2f :after s2j)
               (s2j :depends-on s2s)
               (s2j :after s2y)
               (s2y :depends-on s2d)
               (document-creation-time :overlap s3t)
               (s3t :depends-on s3l)
               (present-reference :overlap s4e)
               (present-reference :overlap s4g)
               (s4g :overlap s4j)
               (s4g :overlap s4z)
               (present-reference :overlap s4c)
               (present-reference :overlap s5j)
               (s5j :overlap s5y)
               (s5y :depends-on s5g)
               (present-reference :overlap s6y)
               (present-reference :overlap s6j)
               (s6j :after s6k)
               (s6j :overlap s6v)
               (present-reference :overlap s6h)
               (document-creation-time :overlap s7d)
               (s7d :overlap s7e)
               (s7d :overlap s7m)
               (s7d :overlap s7k)
               (s7k :overlap s7j)
               (document-creation-time :overlap s8c)
               (s8c :overlap s8s)
               (document-creation-time :overlap s8d)
               (document-creation-time :overlap s8e)
               (s8e :overlap s8j)
               (s8j :depends-on s8i)
               (s8j :overlap s8l)
               (s8l :depends-on s8r2)
               (document-creation-time :overlap s9v)
               (document-creation-time :before s9j)
               (document-creation-time :before s9y)
               (s9j :after s9k)
               (s9k :depends-on s9z)
               (document-creation-time :before s9f)
               (document-creation-time :before s9d)
               (s9d :contained s9f)
               (s9f :overlap s9t)
               (s9t :depends-on s9s)
               (present-reference :overlap s10b)
               (present-reference :overlap s10g)
               (s10g :depends-on s10h)
               (present-reference :overlap s10l)
               (s10l :depends-on s10p)
               (present-reference :overlap s10q)
               (s10q :depends-on s10r)
               (s10r :overlap s10z)
               (present-reference :overlap s10b2)
               (s10b2 :depends-on s10c2)
               (present-reference :overlap s10m2)
               (document-creation-time :before s11f)
               (document-creation-time :before s11e)
               (s11f :overlap s11h)
               (s11f :overlap s11k)
               (s11k :depends-on s11s)
               (s11f :overlap s11p)
               (s11f :overlap s11y)
               (s11y :depends-on s11z)
               (s11z :overlap s11x)
               (document-creation-time :before s12d)
               (s12d :overlap s12h)
               (s12h :overlap s12i)
               (s12i :depends-on s12s)
               (s12i :depends-on s12g)
               (s12g :overlap s12y))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1v)
            (author :full-affirmative s1z)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2s)
            (author :full-affirmative s2y)
            (author :full-affirmative s2d)
            (author :full-affirmative s3t)
            (author :full-affirmative s3l)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4z)
            (author :full-affirmative s4c)
            (author :full-affirmative s5j)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-negative s6y)
            (author :full-affirmative s6j)
            (author :full-affirmative s6k)
            (author :full-affirmative s6v)
            (author :full-affirmative s6h)
            (author :full-affirmative s7d)
            (author :full-affirmative s7e)
            (author :full-affirmative s7w)
            (author :full-negative s7m)
            (author :full-affirmative s7k)
            (author :full-affirmative s7j)
            (author :full-affirmative s8c)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8j)
            (author :full-affirmative s8i)
            (author :full-affirmative s8l)
            (author :full-affirmative s8r2)
            (author :full-affirmative s9v)
            (author :full-affirmative s9k)
            (author :full-affirmative s9z)
            (author :full-affirmative s9j)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s10b)
            (author :full-affirmative s10g)
            (author :full-affirmative s10h)
            (author :full-affirmative s10l)
            (author :full-affirmative s10p)
            (author :full-affirmative s10q)
            (author :full-affirmative s10r)
            (author :full-affirmative s10z)
            (author :full-affirmative s10b2)
            (author :full-affirmative s10c2)
            (author :full-affirmative s10m2)
            (author :full-affirmative s11f)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11s)
            (author :full-affirmative s11p)
            (author :full-affirmative s11y)
            (author :full-affirmative s11z)
            (author :full-affirmative s11x)
            (author :full-negative s12d)
            (author :full-affirmative s12e)
            (author :full-affirmative s12h)
            (author :full-affirmative s12i)
            (author :full-affirmative s12s)
            (author :full-affirmative s12t)
            (author :full-affirmative s12g)
            (author :full-affirmative s12y))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s3c2)
            (s3c2 :same-entity s4h)
            (s4h :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8h)
            (s8h :same-entity s9c)
            (s9c :same-entity s10x)
            (s10x :same-entity s11c)
            (s1g :same-entity s9g)
            (s1w :same-entity s9w)
            (s1f :same-event s9f)
            (s1t :same-event s9t)
            (s1v :same-event s9s)
            (s2x :same-entity s4x)
            (s4x :same-entity s6p)
            (s2g :same-entity s11g)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1f / 发布-01
        :ARG0 (s1g / 政府
            :place (s1c / country
                :name (s1n / name :op1 "中国")))
        :ARG1 (s1w / 文件
            :mod (s1o / 中央)
            :mod (s1h / 一号)
            :temporal (s1y / date-entity :year 2023))
        :temporal (s1d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op2 (s1q / 强调-01
        :ARG0 s1g
        :ARG1 (s1k / 任务
            :mod (s1z / 振兴-01
                :ARG1 (s1x / 乡村)
                :aspect process))
        :aspect performance)
    :op3 (s1m / 提及-01
        :ARG0 s1w
        :ARG1 (s1r / 整治-01
            :ARG1 (s1b / 问题
                :mod (s1l / 彩礼
                    :mod (s1t / 天价)
                    :place (s1v / 农村)))
            :aspect process)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2f / 发布-01
        :ARG0 (s2g / 政府
            :mod (s2e / 地方)
            :quant (s2p / 部分))
        :ARG1 (s2d / 文件)
        :temporal (s2c / 此前)
        :mod (s2h / 也)
        :aspect performance)
    :op2 (s2j / 禁止-01
        :ARG0 s2g
        :ARG1 (s2s / 收取-01
            :ARG1 (s2l / 彩礼
                :mod (s2t / 天价))
            :aspect activity)
        :aspect performance)
    :op3 (s2y / 要求-01
        :ARG0 s2g
        :ARG1 (s2b / 摒弃-01
            :ARG1 (s2x / 习俗
                :quant (s2z / 这)
                :unit (s2k / 种)
                :mod (s2o / 落后))
            :aspect process)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3r / 记者
        :ARG0-of (s3w / 工作-01
            :place (s3c / company
                :name (s3n / name :op1 "维基" :op2 "新闻"))
            :aspect state))
    :ARG1 (s3u / person
        :refer-person 2nd
        :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG1 (s3q / 情况
            :mod (s3m / 实际)
            :topic (s3p / 彩礼
                :place (s3k / country
                    :name (s3n2 / name :op1 "中国"))))
        :aspect process)
    :medium (s3z / 专题
        :mod (s3b / 本期)
        :mod (s3v / 新闻))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :ARG1 (s4m / 民间
            :place (s4c / country
                :name (s4n1 / name :op1 "中国")))
        :ARG2 (s4h / 习俗
            :quant 1
            :unit (s4k / 种))
        :aspect state)
    :op2 (s4g / 给予-01
        :ARG0 (s4x / 新郎)
        :ARG1 (s4o / or
            :op1 (s4q / 财产
                :quant (s4r / 一部分))
            :op2 (s4j / 首饰))
        :ARG2 (s4n / 新娘)
        :temporal (s4t / 时
            :op1 (s4w / 结婚-01
                :ARG0 (s4p / person
                    :mod (s4v / 男女))
                :aspect performance))
        :purpose (s4u / 作为-02
            :ARG0 s4o
            :ARG1 (s4l / 聘礼
                :mod (s4y / 结婚))
            :aspect performance)
        :aspect habitual)
    :op3 (s4f / 称为-01
        :ARG1 s4h
        :ARG2 (s4b / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5d / 交还-01
    :ARG1 (s5l / 彩礼)
    :ARG2 (s5c / 夫妻
        :quant 2
        :unit (s5r / 人))
    :temporal (s5h / 婚后)
    :purpose (s5u / 用于-01
        :ARG1 s5l
        :ARG2 (s5g / 购置-01
            :ARG1 (s5o / or
                :op1 (s5j / 家具)
                :op2 (s5y / 用品
                    :mod (s5s / 生活)))
            :aspect habitual)
        :aspect habitual)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :polarity -
        :ARG0 (s6l / 彩礼
            :place (s6e / 地区
                :mod (s6u / 不同)))
        :aspect state)
    :op2 (s6d / 决定-01
        :ARG0 (s6f / 女方)
        :ARG1 (s6j / 金额)
        :temporal (s6q / 前
            :op1 (s6w / 结婚-01
                :aspect process))
        :manner (s6s / 视-01
            :ARG0 s6f
            :ARG1 (s6t / 条件
                :possessor (s6m / 男方))
            :aspect habitual)
        :mod (s6h / 也)
        :aspect habitual)
    :op3 (s6o / 出现-01
        :ARG0 (s6r / 地区
            :quant (s6k / 大部分)
            :place (s6c / country
                :name (s6n / name :op1 "中国")))
        :ARG1 (s6x / 习俗
            :quant (s6z / 这)
            :unit (s6i / 种))
        :mod (s6g / 均)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG2 (s7d / 导致-01
        :ARG0 (s7a / and
            :op1 (s7o / 出现-01
                :ARG0 (s7c / country
                    :name (s7n1 / name :op1 "中国"))
                :ARG1 (s7x / 现象
                    :mod (s7w / 萎缩-01
                        :ARG0 (s7p / 人口)
                        :aspect process))
                :aspect state)
            :op2 (s7j / 均匀-01
                :polarity -
                :ARG0 (s7r / 比例
                    :mod (s7v / 男女))
                :aspect state))
        :ARG1 (s7k / 困难-01
            :ARG0 (s7e / 结婚-01
                :place s7c
                :aspect habitual)
            :degree (s7g / 极为)
            :aspect state)
        :temporal (s7n / 近年来)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8z / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8t / 这些))
        :ARG1 (s8f / 费用
            :mod (s8l / 彩礼))
        :ARG2 (s8s / 飙升-01
            :ARG0 s8f
            :aspect process)
        :aspect state)
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8m / 平均)
            :place (s8r / 地区
                :quant (s8u / 部分)))
        :ARG1 (s8k / monetary-quantity
            :quant 140000
            :unit (s8e / 元)
            :ARG1-of (s8y / 惊人-01
                :aspect state))
        :aspect performance)
    :op3 (s8o / 出现-01
        :ARG1 (s8i / 情况
            :topic (s8c / and
                :op1 (s8w / 要求-02
                    :ARG0 (s8j / 家属
                        :possessor (s8n / 女方))
                    :ARG1 (s8b / 男方)
                    :ARG2 (s8g / 给予-01
                        :ARG0 s8b
                        :ARG1 (s8v / 钱
                            :mod (s8c2 / 彩礼)
                            :mod (s8h / 至少)
                            :quant (s8k2 / monetary-quantity
                                :quant 500000
                                :unit (s8e2 / 元)))
                        :aspect process)
                    :aspect performance)
                :op2 (s8x / 拒绝-01
                    :ARG0 s8j
                    :ARG1 (s8w2 / 结婚-01
                        :ARG0 (s8sh / 双方
                            :mod (s8nv / 男女))
                        :aspect process)
                    :aspect performance)))
        :mod (s8ji / 甚至)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-02
        :ARG0 (s9g / 政府
            :place (s9c / country
                :name (s9n1 / name :op1 "中国")))
        :ARG1 (s9l / 彩礼)
        :ARG2 (s9x / 陋习)
        :aspect state)
    :op2 (s9k / 开始-01
        :ARG0 s9g
        :ARG1 (s9r / 治理-02
            :ARG0 s9g
            :ARG1 s9l
            :manner (s9z / 逐步)
            :aspect activity)
        :temporal (s9b / 后
            :op1 (s9j / 进入-01
                :ARG0 s9g
                :ARG1 (s9y / date-entity :year 2000)
                :aspect performance))
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9o / 中央)
            :mod (s9h / 一号)
            :temporal (s9e / date-entity :year 2023))
        :temporal (s9d / date-entity :year 2023 :month 2)
        :aspect performance)
    :op4 (s9m / 提及-01
        :ARG0 s9w
        :ARG1 (s9n / 整治-01
            :ARG1 (s9p / 问题
                :mod (s9q / 彩礼
                    :mod (s9t / 天价)
                    :place (s9u / 农村)))
            :aspect process)
        :mod (s9i / 就)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :ARG1-of (s10hs / have-source-91
        :ARG2 (s10yi / 意见
            :possessor (s10og / and
                :op1 (s10po / political-organization
                    :name (s10n1 / name :op1 "中共" :op2 "中央"))
                :op2 (s10go / government-organization
                    :name (s10n2 / name :op1 "国务院")))
            :topic (s10zh / 做好-01
                :ARG1 (s10gz / 工作
                    :mod (s10zd / 重点)
                    :topic (s10t3 / 推进-01
                        :ARG1 (s10zx / 振兴-01
                            :ARG1 (s10xc / 乡村)
                            :aspect process)
                        :mod (s10qm / 全面)
                        :aspect process))
                :temporal (s10dt / date-entity :year 2023)
                :aspect process)))
    :op1 (s10h / 健全-01
        :ARG1 (s10t / 体系
            :mod (s10z / 治理-02
                :ARG1 (s10x / 乡村)
                :aspect state)
            :ARG1-of (s10l / 领导-01
                :ARG0 (s10d / 党组织)
                :aspect state))
        :aspect process)
    :op2 (s10j / 加强-01
        :ARG1 (s10b / 建设-01
            :ARG1 (s10w / 文明
                :mod (s10m / 精神))
            :place (s10n / 农村)
            :aspect process)
        :aspect process)
    :op3 (s10k / 开展-01
        :ARG0 (s10p / and
            :op1 (s10q / 党员)
            :op2 (s10r / 干部))
        :ARG1 (s10v / 治理-02
            :mod (s10u / 专项)
            :ARG1 (s10i / 问题
                :mod (s10o / 突出)
                :place (s10y / 领域
                    :mod (s10s / 重点))
                :example (s10c / and
                    :op1 (s10co / 彩礼
                        :mod (s10gj / 高价))
                    :op2 (s10dc / 大操大办)))
            :aspect process)
        :manner (s10e / and
            :op1 (s10f / 带头-01
                :ARG0 s10p
                :aspect process)
            :op2 (s10g / 示范-01
                :ARG0 s10p
                :aspect process))
        :aspect process)
    :op4 (s10t2 / 推进-01
        :ARG1 (s10re / 改革-01
            :ARG1 (s10xi / 习俗
                :mod (s10sz / 丧葬)
                :place (s10nc / 农村))
            :aspect process)
        :aspect process))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府
            :mod (s11e / 地方))
        :ARG1 (s11d / 文件)
        :temporal (s11c / 此前)
        :mod (s11z / 也)
        :aspect performance)
    :op2 (s11h / 举行-01
        :ARG0 s11g
        :ARG1 (s11v / 活动
            :mod (s11x / 相关))
        :aspect performance)
    :op3 (s11j / 禁止-01
        :ARG0 s11g
        :ARG1 (s11s / 收取-01
            :ARG0 (s11n / 女方)
            :ARG1 (s11l / 彩礼
                :mod (s11t / 天价))
            :aspect activity)
        :aspect performance)
    :op4 (s11b / 举办-01
        :ARG0 s11g
        :ARG1 (s11w / 婚礼
            :mod (s11i / 集体))
        :place (s11p / 体育馆)
        :aspect performance)
    :op5 (s11y / 要求-02
        :ARG0 s11g
        :ARG1 s11n
        :ARG2 (s11q / 签署-01
            :ARG0 s11n
            :ARG1 (s11r / 承诺书
                :mod (s11o / 公开))
            :aspect process)
        :purpose (s11u / 抵制-01
            :ARG0 s11g
            :ARG1 (s11k / 彩礼
                :mod (s11m / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG2 (s12a / and
        :op1 (s12k / 肯定-01
            :polarity -
            :ARG1 (s12j / 举措
                :mod (s12z / 这)
                :quant 1)
            :aspect performance)
        :op2 (s12r / 回复-03
            :ARG0 (s12w / 网民
                :quant (s12q / 大部分))
            :place (s12x / 下方
                :op1 (s12l / 留言
                    :mod (s12o / 相关)))
            :aspect performance)
        :op3 (s12c / 认为-01
            :ARG0 s12w
            :ARG1 (s12n / and
                :op1 (s12i / identity-91
                    :ARG1 s12j
                    :ARG2 (s12e / 本末倒置)
                    :aspect state)
                :op2 (s12m / 管理-01
                    :ARG1 (s12s / 思想
                        :mod (s12y / 重男轻女)
                        :ARG1-of (s12v / 存在-01
                            :ARG0 (s12p / 民众)
                            :aspect state))
                    :mod (s12f / 先)
                    :aspect process))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1y)
               (s1y :contained s1d)
               (s1d :contained s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1m)
               (s1m :after s1r)
               (document-creation-time :depends-on s2c)
               (s2c :contained s2f)
               (s2f :overlap s2j)
               (s2f :overlap s2y)
               (s2j :depends-on s2s)
               (s2y :depends-on s2b)
               (document-creation-time :overlap s3d)
               (s3d :overlap s3l)
               (present-reference :overlap s4e)
               (s4e :overlap s4g)
               (s4g :overlap s4t)
               (s4t :overlap s4w)
               (s4g :overlap s4u)
               (present-reference :overlap s4f)
               (present-reference :overlap s5d)
               (s5d :overlap s5u)
               (s5u :overlap s5g)
               (present-reference :overlap s5h)
               (present-reference :overlap s6y)
               (present-reference :overlap s6d)
               (s6d :overlap s6s)
               (s6d :overlap s6q)
               (s6q :after s6w)
               (present-reference :overlap s6o)
               (document-creation-time :depends-on s7n)
               (s7n :overlap s7o)
               (s7n :overlap s7j)
               (s7n :overlap s7d)
               (s7d :overlap s7k)
               (s7k :overlap s7e)
               (document-creation-time :overlap s8z)
               (s8z :overlap s8s)
               (document-creation-time :overlap s8d)
               (document-creation-time :before s8o)
               (s8o :overlap s8w)
               (s8o :overlap s8x)
               (s8w :after s8g)
               (s8x :after s8w2)
               (document-creation-time :overlap s9v)
               (document-creation-time :before s9b)
               (s9b :contained s9j)
               (s9j :after s9k)
               (s9k :overlap s9r)
               (document-creation-time :before s9e)
               (s9e :contained s9d)
               (s9d :contained s9f)
               (s9f :overlap s9m)
               (s9m :after s9n)
               (future-reference :overlap s10h)
               (future-reference :overlap s10l)
               (future-reference :overlap s10j)
               (future-reference :overlap s10b)
               (future-reference :overlap s10k)
               (future-reference :overlap s10f)
               (future-reference :overlap s10g)
               (future-reference :overlap s10v)
               (future-reference :overlap s10t2)
               (future-reference :overlap s10re)
               (future-reference :overlap s10zh)
               (future-reference :overlap s10t3)
               (future-reference :overlap s10zx)
               (future-reference :overlap s10z)
               (document-creation-time :depends-on s11c)
               (s11c :contained s11f)
               (s11f :overlap s11h)
               (s11f :overlap s11j)
               (s11f :overlap s11b)
               (s11f :overlap s11y)
               (s11j :depends-on s11s)
               (s11y :after s11q)
               (s11y :overlap s11u)
               (document-creation-time :before s12k)
               (document-creation-time :before s12r)
               (document-creation-time :before s12c)
               (s12c :depends-on s12m)
               (s12m :overlap s12v)
               (s12c :overlap s12i))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1m)
            (author :full-affirmative s1r)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-negative s2s)
            (author :full-affirmative s2y)
            (author :full-affirmative s2b)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4w)
            (author :full-affirmative s4u)
            (author :full-affirmative s4f)
            (author :full-affirmative s5d)
            (author :full-affirmative s5u)
            (author :full-affirmative s5g)
            (author :full-negative s6y)
            (author :full-affirmative s6d)
            (author :full-affirmative s6s)
            (author :full-affirmative s6w)
            (author :full-affirmative s6o)
            (author :full-affirmative s7d)
            (author :full-affirmative s7o)
            (author :full-negative s7j)
            (author :full-affirmative s7k)
            (author :full-affirmative s7e)
            (author :full-affirmative s8z)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8o)
            (author :full-affirmative s8w)
            (author :full-affirmative s8g)
            (author :full-affirmative s8x)
            (author :full-affirmative s8w2)
            (author :full-affirmative s9v)
            (author :full-affirmative s9k)
            (author :full-affirmative s9r)
            (author :full-affirmative s9j)
            (author :full-affirmative s9f)
            (author :full-affirmative s9m)
            (author :full-affirmative s9n)
            (author :full-affirmative s10h)
            (author :full-affirmative s10l)
            (author :full-affirmative s10j)
            (author :full-affirmative s10b)
            (author :full-affirmative s10k)
            (author :full-affirmative s10f)
            (author :full-affirmative s10g)
            (author :full-affirmative s10v)
            (author :full-affirmative s10t2)
            (author :full-affirmative s10re)
            (author :full-affirmative s10zh)
            (author :full-affirmative s10t3)
            (author :full-affirmative s10zx)
            (author :full-affirmative s10z)
            (author :full-affirmative s11f)
            (author :full-affirmative s11h)
            (author :full-affirmative s11j)
            (author :full-negative s11s)
            (author :full-affirmative s11b)
            (author :full-affirmative s11y)
            (author :full-affirmative s11q)
            (author :full-affirmative s11u)
            (author :full-negative s12k)
            (author :full-affirmative s12r)
            (author :full-affirmative s12c)
            (author :full-affirmative s12i)
            (author :neutral-affirmative s12m)
            (author :full-affirmative s12v))
    :coref ((s1g :same-entity s9g)
            (s1w :same-entity s9w)
            (s1f :same-event s9f)
            (s1m :same-event s9m)
            (s1r :same-event s9n)
            (s1l :same-entity s2l)
            (s2l :same-entity s3p)
            (s3p :same-entity s5l)
            (s5l :same-entity s6l)
            (s6l :same-entity s8l)
            (s8l :same-entity s9l)
            (s9l :same-entity s11l)
            (s4h :same-entity s6x)
            (s2g :same-entity s11g)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name
            :op1 "政府")
        :possessor-of (s1c2 / country
            :name (s1n3 / name
                :op1 "中国")))
    :ARG1 (s1x4 / 文件
        :mod (s1x5 / 中央)
        :mod (s1x6 / 一号)
        :mod (s1d / date-entity
            :year 2023)
        :ARG1-of (s1x2 / 提及-01
            :ARG2-of (s1x3 / 整治-01
                :ARG1 (s1x12 / 问题
                    :mod (s1x13 / 农村)
                    :mod (s1x14 / 彩礼
                        :mod (s1x15 / 天价)))
                :mod (s1x11 / 要)
                :aspect performance)
            :aspect state))
    :time (s1d2 / date-entity
        :year 2023
        :month 2)
    :purpose (s1x7 / 强调-01
        :ARG1 (s1x8 / 任务
            :mod (s1x9 / 振兴-01
                :ARG1 (s1x10 / 乡村)
                :aspect imperfective))
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 发布-01
        :ARG0 (s2g2 / government-organization
            :name (s2n / name
                :op1 "政府")
            :mod (s2x7 / 地方)
            :quant (s2x8 / 部分))
        :ARG1 (s2d / 文件)
        :aspect performance)
    :op2 (s2x2 / 禁止-01
        :ARG1 (s2x3 / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2p2 / 天价))
            :aspect performance)
        :place (s2s2 / s2d)
        :aspect state)
    :op3 (s2x4 / 要求-01
        :ARG1 (s2x5 / 摒弃-01
            :ARG1 (s2c2 / 习俗
                :mod (s2a2 / 落后)
                :mod (s2d2 / 这种))
            :aspect performance)
        :place (s2s / s2d)
        :aspect performance)
    :temporal (s2x6 / 此前))

# ::snt 3
# sentence level graph:
(s3x / 带-01
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-rel-role-91
            :ARG2 (s3n2 / newspaper
                :name (s3n3 / name
                    :op1 "维基"))))
    :ARG1 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect process)
    :ARG2 (s3p / person
        :name (s3n4 / name
            :op1 "您")
        :refer-person "2nd")
    :mod (s3x11 / 将)
    :topic (s3x12 / 专题
        :mod (s3x13 / 新闻
            :mod (s3x14 / 本期)))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a2 / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :unit (s4x2 / 种)
            :quant 1
            :ARG1-of (s4x15 / 称为-01
                :ARG2 (s4n2 / name
                    :ARG2 (s4x16 / 彩礼))
                :aspect habitual
                :mode imperative))
        :aspect habitual
        :place (s4x6 / 民间
            :mod (s4c / country
                :name (s4n / name
                    :op1 "中国"))))
    :op2 (s4x17 / 给予-01
        :ARG0 (s4x11 / 新郎)
        :ARG1 (s4x10 / 新娘)
        :ARG2 (s4a / and
            :op1 (s4x7 / 财产
                :quant (s4x8 / 一部分))
            :op2 (s4x9 / 首饰))
        :purpose (s4x12 / 聘礼
            :mod (s4x13 / 结婚))
        :temporal (s4x3 / 时
            :op1 (s4x4 / 结婚-01
                :ARG0 (s4x5 / 男女)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5x2 / 彩礼)
    :ARG2 (s5p / person
        :name (s5n / name
            :op1 "人")
        :quant 2
        :mod (s5x3 / 夫妻))
    :temporal (s5x5 / 婚后)
    :purpose (s5x6 / 用于-01
        :ARG1-of (s5x4 / 购置-01
            :ARG1-of (s5a2 / and
                :op1 (s5x12 / 家具)
                :op2 (s5x7 / 用品
                    :mod (s5x8 / 生活)))
            :aspect habitual))
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and-91
    :op1 (s6x20 / 一样-01
        :ARG1 (s6x2 / 彩礼
            :place (s6x3 / 地区
                :mod (s6x / 不同)))
        :manner (s6x4 / 通常)
        :aspect habitual)
    :op2 (s6x5 / 决定-01
        :ARG0 (s6x6 / 女方)
        :ARG1 (s6x7 / 金额)
        :temporal (s6x11 / 前
            :op1 (s6x21 / 结婚))
        :mod (s6x13 / 也)
        :aspect performance
        :manner (s6x8 / 视-01
            :ARG0 s6x6
            :ARG1 (s6x9 / 条件
                :possessor-of (s6x10 / 男方))
            :aspect habitual))
    :op3 (s6x14 / 出现-01
        :ARG1 (s6x15 / 习俗
            :mod (s6x16 / 这种))
        :place (s6x17 / 地区
            :mod (s6c / country
                :name (s6n / name
                    :op1 "中国")
                :mod (s6x12 / 大部分)))
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 促使-01
        :ARG0 (s8x2 / 情况
            :mod (s8x3 / 这些))
        :ARG1 (s8x4 / 飙升-01
            :ARG0 (s8x5 / 费用
                :possessor (s8x6 / 彩礼)))
        :aspect performance)
    :op2 (s8x7 / 达到-01
        :ARG1 (s8m / monetary-quantity
            :unit (s8x9 / 万元)
            :quant 14
            :mod (s8x10 / 惊人))
        :theme (s8x8 / 彩礼
            :possessor (s8x11 / 地区
                :mod (s8x12 / 部分))
            :mod (s8x13 / 平均))
        :aspect performance)
    :op3 (s8x14 / 出现-01
        :ARG0 s8x11
        :ARG1 (s8x15 / 要求-01
            :ARG0 (s8x16 / 家属
                :mod (s8x17 / 女方))
            :ARG1 (s8x18 / 男方)
            :ARG2 (s8x19 / 给予-01
                :ARG1 (s8m2 / monetary-quantity
                    :quant 50
                    :unit (s8x20 / 万元)
                    :mod (s8x21 / 彩礼))
                :aspect process)
            :aspect performance)
        :reason (s8x22 / 拒绝-01
            :ARG0 s8x16
            :theme (s8x23 / 情况
                :mod (s8x24 / 结婚-01
                    :ARG0 (s8x25 / 男女
                        :mod (s8x26 / 双方))
                    :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 视-01
        :ARG0 (s9g2 / government-organization
            :name (s9n3 / name
                :op1 "政府")
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9x2 / 彩礼)
        :ARG2 (s9x3 / 陋习)
        :aspect state)
    :op2 (s9x6 / 治理-02
        :time (s9x7 / 进入-01
            :op1 (s9x9 / 后)
            :year 2000)
        :manner (s9x10 / 逐步)
        :aspect activity)
    :op3 (s9x4 / 发布-01
        :ARG0 s9g2
        :ARG1 (s9l / literature
            :name (s9n2 / name
                :op1 "中央一号文件")
            :time (s9d / date-entity
                :year 2023))
        :time (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance)
    :op4 (s9x8 / 提及-01
        :ARG0 (s9s / s9d)
        :ARG1 (s9x12 / 整治-01
            :ARG1 (s9x5 / 问题
                :mod (s9x11 / 彩礼
                    :quote (s9x13 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x33 / 健全-01
        :ARG1 (s10x6 / 体系
            :mod (s10x7 / 领导-01
                :ARG0 (s10x8 / 党组织)
                :aspect state)
            :mod (s10x11 / 治理
                :ARG1 (s10x10 / 乡村)
                :aspect process))
        :aspect process)
    :op2 (s10x / 加强-01
        :ARG1 (s10x2 / 建设-01
            :mod (s10x3 / 文明
                :mod (s10x4 / 精神))
            :place (s10x5 / 农村))
        :aspect process)
    :op3 (s10a2 / and
        :op1 (s10x25 / 带头-01
            :ARG0 (s10a3 / and
                :op1 (s10x13 / 党员)
                :op2 (s10x14 / 干部))
            :ARG1 (s10x26 / 示范)
            :aspect process)
        :op2 (s10x9 / 开展-01
            :ARG0 (s10s2 / s10a3)
            :ARG1 (s10x15 / 治理-01
                :ARG1 (s10x17 / 问题
                    :example (s10a4 / and
                        :op1 (s10x20 / 彩礼
                            :mod (s10x21 / 高价))
                        :op2 (s10x18 / 大操大办))
                    :place (s10x22 / 领域
                        :mod (s10x23 / 重点))
                    :mod (s10x24 / 突出))
                :mod (s10x16 / 专项)
                :aspect process)
            :manner (s10x12 / 扎实)
            :aspect process))
    :op4 (s10x28 / 推进-01
        :ARG1 (s10x29 / 改革-01
            :ARG1 (s10x30 / 习俗
                :mod (s10x31 / 丧葬))
            :place (s10x32 / 农村)
            :aspect imperfective)
        :aspect process)
    :op5 (s10i3 / identity-91
        :ARG1 (s10x19 / 意见
            :aspect state)
        :ARG2 (s10x27 / 关于
            :ARG1 (s10x34 / 做好-01
                :ARG0 (s10g / government-organization
                    :name (s10n / name
                        :op1 "中共"
                        :op2 "中央"
                        :op3 "国务院"))
                :ARG1 (s10x35 / 工作
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10x36 / 推进-01
                            :ARG0 (s10s / s10g)
                            :ARG1 (s10x37 / 振兴
                                :mod (s10x38 / 乡村))
                            :mod (s10x39 / 全面)
                            :time (s10d / date-entity
                                :year 2023)
                            :aspect imperfective))
                    :mod (s10x40 / 重点))
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a2 / and
        :op1 (s11x / 发布-01
            :ARG0 (s11g / 政府
                :mod (s11l / 地方))
            :ARG1 (s11d / 文件)
            :aspect performance)
        :op2 (s11x2 / 举行-01
            :ARG0 s11g
            :ARG1 (s11a3 / 活动
                :mod (s11r / 相关))
            :aspect performance)
        :op3 (s11x3 / 禁止-01
            :ARG0 s11g
            :ARG1 (s11x4 / 收取-01
                :ARG0 (s11p2 / person
                    :mod (s11x12 / 女方))
                :ARG1 (s11x10 / 彩礼
                    :mod (s11x11 / 天价))
                :aspect performance)
            :aspect state)
        :temporal (s11x9 / 此前))
    :op2 (s11x5 / 举办-01
        :ARG1 (s11w2 / 婚礼
            :mod (s11c2 / 集体))
        :place (s11g2 / 体育馆)
        :aspect performance)
    :op3 (s11x6 / 要求-01
        :ARG0 s11g
        :ARG1 (s11x7 / 签署-01
            :ARG0 (s11p / person
                :mod (s11x14 / 女方))
            :ARG1 (s11d2 / 承诺书
                :mod (s11o / 公开)))
        :purpose (s11x8 / 抵制-01
            :ARG1 (s11m / 彩礼
                :mod (s11x13 / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / but-91
    :ARG1 (s12x / 得到-01
        :ARG0 (s12x2 / 举措
            :mod (s12x3 / 这)
            :quant 1)
        :ARG1 (s12x4 / 肯定)
        :polarity -
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12x5 / 回复-01
            :ARG0 (s12x6 / 网民
                :quant (s12x7 / 大部分))
            :ARG1 (s12x8 / 举措
                :mod (s12x9 / 这)
                :quant 1
                :ARG0-of (s12x20 / 本末倒置
                    :aspect performance))
            :place (s12x10 / 下方
                :part (s12x11 / 留言
                    :mod (s12x12 / 相关)))
            :aspect performance)
        :op2 (s12x13 / 管理-01
            :ARG1 (s12x14 / 思想
                :ARG1-of (s12x16 / 存在-01
                    :place (s12x17 / 中
                        :part (s12x18 / 民众))
                    :aspect state)
                :aspect state
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12x15 / 重男轻女)
                    :aspect state))
            :temporal (s12x19 / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :contained s1x7)
        (s1x :contained s1d2)
        (s1x :after s1x11)
        (s1x :overlap s1x2)
        (s1x2 :overlap s1x3)
        (s1x :after s1x9)
        (s1x :after s1x3)
        (s2x :after s2x2)
        (s2x2 :overlap s2x4)
        (document-creation-time :before s2x)
        (s2x4 :overlap s2x5)
        (s2x2 :after s2x3)
        (s2x :overlap s2x4)
        (document-creation-time :after s3x5)
        (s3x :overlap s3x5)
        (s4x4 :contained s4x17)
        (s5x :after s5x4)
        (s5x5 :contained s5x)
        (document-creation-time :before s6x14)
        (s6x11 :contained s6x5)
        (s6x5 :after s6x14)
        (present-reference :overlap s6x20)
        (s7x :overlap s7x6)
        (s7x :after s7x14)
        (s7x3 :contained s7x)
        (s7x4 :contained s7x12)
        (s7x3 :contained s7x5)
        (s8x4 :overlap s8x7)
        (s8x4 :contained s8x14)
        (s8x14 :contained s8x19)
        (s8x19 :overlap s8x22)
        (document-creation-time :before s8x4)
        (document-creation-time :before s8x)
        (s8x14 :overlap s8x19)
        (s9x6 :contained s9x4)
        (s9x4 :overlap s9x8)
        (s9x7 :contained s9x6)
        (s9x4 :after s9x12)
        (document-creation-time :before s9x)
        (s9x :after s9x6)
        (s10x33 :overlap s10x)
        (s10x33 :overlap s10x25)
        (document-creation-time :before s10x33)
        (s10x33 :overlap s10x7)
        (s10x7 :overlap s10x11)
        (s10x :overlap s10x2)
        (s11x :overlap s11x2)
        (s11x9 :contained s11x)
        (document-creation-time :before s11x)
        (s11x :after s11x4)
        (s11x4 :overlap s11x5)
        (s11x :contained s11x7)
        (s11x6 :contained s11x8)
        (s12x5 :overlap s12x13)
        (s12x :after s12x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x3)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x4)
        (root :modal author)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x)
        (author :partial-affirmative s3x5)
        (root :modal author)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x17)
        (author :neutral-affirmative s4x5)
        (author :partial-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :partial-affirmative s5x4)
        (root :modal author)
        (author :full-negative s6x20)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x14)
        (author :partial-affirmative s6x14)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-negative s7x6)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7c)
        (author :partial-negative s7x14)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x7)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x19)
        (author :full-affirmative s8x15)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x22)
        (author :partial-affirmative s8x14)
        (author :full-negative s8x24)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x4)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x12)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x8)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x25)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x29)
        (author :full-affirmative s10x28)
        (author :neutral-affirmative s10x19)
        (author :full-affirmative s10x36)
        (author :full-affirmative s10x34)
        (author :neutral-affirmative s10i3)
        (author :full-affirmative s10a2)
        (root :neutral-affirmative s11a2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x6)
        (author :neutral-affirmative s11x5)
        (author :full-negative s12x)
        (author :neutral-affirmative s12x5)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12x13)
        (author :partial-affirmative s12x13)))

### Differences between run 1 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: name :op1 "政府"; country :possessor government-organization; country; country :name name; name; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 问题 :mod 彩礼; 整治-01 :mod 要; 要; 整治-01 :aspect performance; 提及-01 :aspect state; 发布-01 :time date-entity ... (3 more)
  you have, the gold does not: and; and :op1 发布-01; name :op2 "政府"; 强调-01 :ARG0 文件; 振兴-01 :aspect process; 强调-01 :aspect performance; 发布-01 :temporal date-entity; and :op2 提及-01; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :topic 彩礼; 彩礼 :place 农村; 整治-01 :aspect process; 提及-01 :aspect performance
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01; 要求-01 :ARG1 摒弃-01 ... (7 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 禁止-01 :ARG0 文件; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op3 要求-02; 要求-02; 要求-02 :ARG0 文件; 要求-02 :ARG2 摒弃-01 ... (6 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; newspaper; newspaper :name name; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 了解-01 :aspect process; 带-01 :ARG2 person; person :name name; name ... (7 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 company; company; company :name name; name :op2 "新闻"; have-org-role-92 :ARG3 记者; 带-03 :ARG1 您; 您; 您 :refer-person 2nd; 您 :refer-number singular; 带-03 :ARG2 了解-01 ... (5 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; and ... (4 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; exist-91 :aspect state; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰; or :quant 一部分; 给予-01 :ARG2 新娘; 结婚-01 :aspect activity; 给予-01 :purpose 作为-02 ... (6 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品; 购置-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 交还-01 :mod 通常; 通常; 用于-01 :ARG0 彩礼; 用于-01 :ARG1 购置-01; 购置-01 :ARG1 or; or; or :op1 家具; or :op2 用品; 购置-01 :aspect performance; 用于-01 :aspect performance
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01; 习俗 :mod 这种; 这种 ... (4 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 一样-01 :ARG0 彩礼; 一样-01 :mod 通常; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect activity; 条件 :possessor 男方; 视-01 :aspect performance; 决定-01 :aspect habitual; and :op3 出现-01 ... (10 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 出现-01 :place country; 出现-01 :aspect performance; 均匀-01 :ARG1 比例; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country; country ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG2 导致-01; 导致-01 :ARG0 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :ARG0 人口; 萎缩-01 :aspect process; 出现-01 :aspect state; 均匀-01 :polarity -; 均匀-01 :ARG0 比例; 导致-01 :ARG1 困难-01; 困难-01 :ARG0 结婚-01; 结婚-01 ... (7 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 情况 :mod 这些; 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 男方 ... (16 more)
  you have, the gold does not: 情况 :quant 这些; 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect process; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 出现-01 :ARG1 and; and; and :op1 要求-02 ... (26 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; name :op1 "政府"; government-organization :mod country; country; country :name name; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后 ... (14 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 government-organization; name :op2 "政府"; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG0 government-organization; 开始-01 :ARG1 治理-02; 治理-02 :ARG0 government-organization; 治理-02 :ARG1 彩礼; 治理-02 :aspect process ... (22 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 领导-01; 领导-01 :ARG0 党组织; 领导-01 :aspect state; 治理 :ARG1 乡村; 治理 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; and :op3 and; and :op1 带头-01; 带头-01 :ARG1 示范; 示范; and :op2 开展-01; 开展-01 :ARG0 s10a3 ... (39 more)
  you have, the gold does not: 体系 :mod 乡村; 体系 :mod 党组织; 建设-01 :ARG1 文明; 文明 :place 农村; 建设-01 :aspect process; and :op3 带头-01; 带头-01 :ARG1 示范-01; 示范-01; 示范-01 :ARG0 and; 示范-01 :aspect process; and :op4 开展-01; 开展-01 :ARG0 and; 开展-01 :ARG1 治理-02; 治理-02 ... (20 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person ... (8 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 收取-01 :ARG0 女方; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op4 举办-01; 举办-01 :ARG0 政府; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 女方 ... (3 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 得到-01 :ARG1 肯定; 肯定; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置; 本末倒置 :aspect performance ... (14 more)
  you have, the gold does not: and :op1 得到-01; 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :aspect state; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect performance; and :op3 认为-01; 认为-01; 认为-01 :ARG0 网民; 认为-01 :ARG1 and ... (14 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (禁止-01(s2) :overlap 要求-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)); (document-creation-time :before 出现-01(s6)); (前(s6) :contained 决定-01(s6)) ... (60 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (提及-01(s1) :depends-on 整治-01(s1)); (强调-01(s1) :depends-on 振兴-01(s1)); (document-creation-time :before 此前(s2)); (禁止-01(s2) :depends-on 收取-01(s2)); (禁止-01(s2) :after 要求-02(s2)); (要求-02(s2) :depends-on 摒弃-01(s2)); (author :full-affirmative 要求-02(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :depends-on 了解-01(s3)); (author :full-affirmative 带-03(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (present-reference :overlap exist-91(s4)); (present-reference :overlap 给予-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 作为-02(s4)); (present-reference :overlap 称为-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (present-reference :overlap 交还-01(s5)); (交还-01(s5) :overlap 用于-01(s5)); (用于-01(s5) :depends-on 购置-01(s5)) ... (84 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 整治-01 :mod 要; 要; 整治-01 :aspect performance; 提及-01 :aspect state ... (4 more)
  you have, the gold does not: and; and :op1 发布-01; 发布-01 :ARG0 政府; 政府; 政府 :place country; 文件 :temporal date-entity; 发布-01 :temporal date-entity; and :op2 强调-01; 强调-01 :ARG0 政府; 振兴-01 :aspect process; 强调-01 :aspect performance; and :op3 提及-01; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01 ... (3 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; 习俗 :mod 这种; 这种; 摒弃-01 :aspect performance ... (3 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 禁止-01 :ARG0 政府; 收取-01 :aspect activity; 禁止-01 :aspect performance; 要求-01 :ARG0 政府; 习俗 :quant 这; 这; 习俗 :unit 种 ... (2 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; newspaper; newspaper :name name; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您" ... (6 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 工作-01 :ARG0 记者; 工作-01; 工作-01 :place company; company; company :name name; name :op2 "新闻"; 工作-01 :aspect state; 带-03 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-03 :ARG2 了解-01; 彩礼 :place country ... (3 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; and ... (4 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; exist-91 :aspect state; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰; 给予-01 :ARG2 新娘; 结婚-01 :ARG0 person; person; person :mod 男女 ... (9 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 or; or; or :op1 家具; or :op2 用品; 用于-01 :aspect habitual
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 一样-01 :manner 通常; 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; and-91 :op3 出现-01; 习俗 :mod 这种; 这种 ... (4 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 一样-01 :ARG0 彩礼; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect process; 条件 :possessor 男方; 决定-01 :aspect habitual; and :op3 出现-01; 出现-01 :ARG0 地区; 地区 :quant 大部分 ... (8 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 近年; 出现-01 :place country; 出现-01 :aspect performance; 均匀-01 :ARG1 比例; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚 ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG2 导致-01; 导致-01 :ARG0 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :ARG0 人口; 萎缩-01 :aspect process; 出现-01 :aspect state; 均匀-01 :polarity -; 均匀-01 :ARG0 比例; 导致-01 :ARG1 困难-01; 困难-01 :ARG0 结婚-01; 结婚-01 ... (8 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 促使-01 :aspect performance; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; monetary-quantity :mod 惊人; 惊人; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01 ... (17 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect process; 促使-01 :aspect state; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 惊人-01 :ARG1 monetary-quantity; 惊人-01; 惊人-01 :aspect state ... (28 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后 ... (13 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 政府; 政府; 政府 :place country; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG0 政府; 开始-01 :ARG1 治理-02; 治理-02 :ARG0 政府; 治理-02 :ARG1 彩礼 ... (24 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 建设-01 :mod 文明; and :op3 and; 带头-01 :ARG1 示范; 示范; and :op2 开展-01; 开展-01 :ARG0 s10a3; s10a3; 开展-01 :ARG1 治理-01; 治理-01 ... (27 more)
  you have, the gold does not: have-source-91 :ARG1 and; have-source-91; have-source-91 :ARG2 意见; 意见 :possessor and; and :op1 political-organization; political-organization; political-organization :name name; and :op2 government-organization; name; name :op1 "国务院"; 意见 :topic 做好-01; 工作 :topic 推进-01; 推进-01 :ARG1 振兴-01; 振兴-01 ... (26 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person ... (5 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 收取-01 :ARG0 女方; 收取-01 :aspect activity; 禁止-01 :aspect performance; and :op4 举办-01; 举办-01 :ARG0 政府; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 女方 ... (4 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 得到-01; 得到-01 :ARG0 举措; 得到-01 :ARG1 肯定; 肯定; 得到-01 :polarity -; 得到-01 :aspect performance; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这 ... (14 more)
  you have, the gold does not: and :op1 肯定-01; 肯定-01; 肯定-01 :polarity -; 肯定-01 :ARG1 举措; 肯定-01 :aspect performance; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect performance; and :op3 认为-01; 认为-01; 认为-01 :ARG0 网民 ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 收取-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)) ... (62 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained date-entity(s1)); (date-entity(s1) :contained 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (提及-01(s1) :after 整治-01(s1)); (document-creation-time :depends-on 此前(s2)); (此前(s2) :contained 发布-01(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (禁止-01(s2) :depends-on 收取-01(s2)); (要求-01(s2) :depends-on 摒弃-01(s2)); (author :full-negative 收取-01(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (present-reference :overlap exist-91(s4)); (exist-91(s4) :overlap 给予-01(s4)); (给予-01(s4) :overlap 时(s4)); (时(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 作为-02(s4)); (present-reference :overlap 称为-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (present-reference :overlap 交还-01(s5)); (交还-01(s5) :overlap 用于-01(s5)); (用于-01(s5) :overlap 购置-01(s5)) ... (88 more)

## Practice document 4 (zh-t0012)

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
    :op1 (s1k / 开考-00
        :ARG1 (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1dse / dse)))
        :temporal (s1t / today
            :ARG1-of (s1i2 / identity-91
                :ARG2 (s1d / date-entity :month 4 :day 21)))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / company
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant 1
            :unit (s1u / 位)
            :ARG1-of (s1i3 / identity-91
                :ARG2 (s1wk / 维基人))
            :ARG0-of (s1p / 参加-01
                :ARG1 s1e
                :frequency (s1f / 二度)
                :aspect performance))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1big / 大-01
                :ARG0 (s1y / 压力
                    :possessor s1c
                    :cause (s1r / 重考-00
                        :ARG0 s1c
                        :ARG1 s1e
                        :aspect activity))
                :degree (s1h / 很)
                :aspect state)
            :ARG2 (s1j / 坚定-01
                :ARG1 (s1g / 目标
                    :possessor s1c
                    :topic (s1ru / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1un / university
                            :name (s1n3 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :temporal (s1su / 随着
                    :op1 (s1tu / 推移-01
                        :ARG0 (s1ti / 时间)
                        :aspect process))
                :mod (s1yu / 愈发)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / person
        :name (s2n / name :op1 "阿耀")
        :mod (s2h / 化名))
    :ARG2 (s2w / company
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / consecutive
        :op1 (s2d / and
            :op1 (s2f / 发挥-01
                :ARG0 s2a
                :ARG1 (s2k / 科 :quant 1)
                :manner (s2sc / 失常)
                :temporal (s2ly / date-entity :year 2022)
                :aspect performance)
            :op2 (s2r / 入读-01
                :ARG0 s2a
                :ARG1 (s2z / university
                    :name (s2n3 / name :op1 "中大")
                    :ARG1-of (s2x / 希望-01
                        :ARG0 s2a))
                :polarity -
                :aspect performance)
            :op3 (s2r2 / 入读-01
                :ARG0 s2a
                :ARG1 (s2m / 专业
                    :quant 1
                    :unit (s2u / 个)
                    :ARG1-of (s2i / 感兴趣-01
                        :ARG0 s2a
                        :polarity -
                        :aspect state)
                    :part-of (s2c2 / university
                        :name (s2n4 / name :op1 "城大")))
                :mod (s2o / 只能)
                :aspect performance)
            :op4 (s2p / 痛苦-01
                :ARG0 s2a
                :ARG1 (s2th / 对此)
                :degree (s2sh / 十分)
                :aspect state))
        :op2 (s2dn / 下定-01
            :ARG0 s2a
            :ARG1 (s2de / 决心)
            :purpose (s2and / and
                :op1 (s2q / 退学-01
                    :ARG0 s2a
                    :aspect performance)
                :op2 (s2rt / 重考-00
                    :ARG0 s2a
                    :ARG1 (s2ds / dse)
                    :aspect process))
            :temporal (s2af / 后
                :op1 (s2en / 入学-01
                    :ARG0 s2a
                    :aspect performance)
                :quant (s2tq / temporal-quantity :quant 1 :unit (s2mo / 月)))
            :mod (s2la / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3z / 直言-01
        :ARG0 (s3p / person
            :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3th / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s3d / 决定-01
                    :ARG0 s3p
                    :ARG1-of (s3pa / 痛苦-01
                        :ARG0 s3p)
                    :quant 1
                    :unit (s3u / 个)
                    :aspect performance)
                :aspect state)
            :ARG2 (s3pn / 痛苦-01
                :ARG0 s3p
                :ARG1 (s3dd / 读-01
                    :ARG0 s3p
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3l / 喜欢-01
                            :ARG0 s3p
                            :polarity -))
                    :place (s3s / 学校
                        :ARG1-of (s3l2 / 喜欢-01
                            :ARG0 s3p
                            :polarity -))
                    :aspect state)
                :degree (s3g / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3j / consecutive
        :op1 s3z
        :op2 (s3jo / 加入-01
            :ARG0 s3p
            :ARG1 (s3q / 队伍
                :mod (s3k / 考生
                    :mod (s3d2 / dse)))
            :mod (s3rx / 重新)
            :temporal (s3oc / date-entity
                :month 10
                :ARG1-of (s3h / 退-01
                    :ARG0 (s3sq / 暑气)
                    :polarity -))
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4p / person
        :name (s4n / name :op1 "阿耀"))
    :ARG1 (s4b / but-91
        :ARG1 (s4g / 给-01
            :ARG0 (s4pe / 人
                :quant (s4m / 许多)
                :ARG2-of (s4inc / include-91
                    :ARG1 (s4o / or
                        :op1 (s4c1 / 同学
                            :temporal (s4sh / 时
                                :op1 (s4cd / university
                                    :name (s4n3 / name :op1 "城大"))))
                        :op2 (s4fr / 朋友
                            :place (s4cu / university
                                :name (s4n4 / name :op1 "中大"))))))
            :ARG1 (s4e / and
                :op1 (s4en / 鼓励-01
                    :ARG0 s4pe
                    :ARG1 s4p
                    :degree (s4mo / 莫大))
                :op2 (s4su / 支持-01
                    :ARG0 s4pe
                    :ARG1 s4p))
            :ARG2 s4p
            :mod (s4all / 都)
            :aspect performance)
        :ARG2 (s4and / and
            :op1 (s4sur / 错愕-01
                :ARG0 (s4t / 老师
                    :quant (s4so / 一些)
                    :mod (s4ti / 中学时代))
                :temporal (s4hr / 时
                    :op1 (s4ht / 听闻-01
                        :ARG0 s4t
                        :ARG1 (s4th / 此事)
                        :aspect performance))
                :aspect state)
            :op2 (s4un / 不解-01
                :ARG0 s4t
                :aspect state)))
    :ARG0-of (s4rs / 提到-01
        :ARG1 (s4r / 原因
            :topic (s4cp / 坚持-01
                :ARG0 s4p
                :aspect activity))
        :aspect performance)
    :aspect performance)

# ::snt 4b is not a separate sentence; the quoted remark is handled in the graph below.
(s4x / 表示-01
    :ARG0 s4p
    :ARG1 (s4f / 好玩-01
        :ARG0 (s4gm / 游戏
            :mod (s4l / 人生)
            :mod (s4ch / 这场))
        :condition (s4ud / 有-01
            :ARG1 (s4ba / 大起大落))
        :aspect state)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5r / 染疫-00
        :ARG0 (s5p / person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5d / date-entity :year 2022 :time (s5yt / 年底))
        :cause (s5z / 震荡-01
            :ARG0 (s5c / disease
                :name (s5n2 / name :op1 "COVID-19")
                :mod (s5e / 疫情))
            :mod (s5fa / 反复))
        :aspect performance)
    :op2 (s5s / 渡过-01
        :ARG0 s5p
        :ARG1 (s5x / 圣诞)
        :place (s5q / facility
            :name (s5n3 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5w / 温书-01
        :ARG0 s5p
        :mod (s5st / 仍然)
        :manner (s5ch / 坚持-01 :ARG0 s5p)
        :condition (s5h / 有-01
            :ARG1 (s5cap / 胶囊
                :mod (s5lh / 连花清瘟))
            :mod (s5on / 只))
        :aspect activity)
    :op4 (s5k / 康复-01
        :ARG0 s5p
        :temporal (s5b / 前
            :op1 (s5y / date-entity :holiday (s5ny / 元旦)))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-03
        :ARG0 (s6p / person
            :name (s6n / name :op1 "阿耀")
            :ARG0-of (s6ed / have-org-role-92
                :ARG2 (s6w / organization
                    :name (s6n2 / name :op1 "维基百科"))
                :ARG3 (s6e / 编者)))
        :ARG1 (s6wk / 工作
            :place s6w)
        :polarity -
        :mod (s6al / 也)
        :purpose (s6h / 缓解-01
            :ARG0 s6p
            :ARG1 (s6y / 压力)
            :aspect performance)
        :aspect performance)
    :op2 (s6c / 完成-01
        :ARG0 s6p
        :ARG1 (s6pl / 计划
            :mod (s6t / 目标)
            :topic (s6us / 专题
                :place (s6u / country
                    :name (s6n3 / name :op1 "美国"))))
        :mod (s6su / 成功)
        :aspect performance)
    :temporal (s6sa / 同时))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 完成-01
        :ARG0 (s7p / person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7f / and
            :op1 (s7m / 分卷
                :mod (s7ma / 数学)
                :mod (s7ds / dse)
                :mod (s7al / 所有)
                :temporal (s7y / date-entity :year 1980)
                :temporal (s7z / 至 :op1 (s7y2 / date-entity :year 2022)))
            :op2 (s7ch / 分卷
                :mod (s7che / 化学)
                :mod (s7ds2 / dse)
                :mod (s7al2 / 所有)
                :temporal (s7y3 / date-entity :year 1984)
                :temporal (s7z2 / 至 :op1 (s7y4 / date-entity :year 2022)))
            :op3 (s7e / 分卷
                :mod (s7en / 英文)
                :mod (s7ds3 / dse)
                :mod (s7al3 / 所有)
                :temporal (s7y5 / date-entity :year 2012)
                :temporal (s7z3 / 至 :op1 (s7y6 / date-entity :year 2022))))
        :mod (s7ya / 已经)
        :temporal (s7ap / 初
            :op1 (s7mo / date-entity :month 4))
        :aspect performance)
    :op2 (s7d / 做-01
        :ARG0 s7p
        :ARG1 (s7t / 试题
            :mod (s7mn / 模拟)
            :quant (s7lg / 大量))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / company
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8b / have-reason-91
        :ARG1 (s8bad / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8t / 事
                :quant 1
                :unit (s8u / 件)
                :mod (s8bm / 坏)
                :polarity -)
            :temporal (s8s / 有时)
            :aspect state)
        :ARG2 (s8pu / 推动-01
            :ARG0 s8y
            :ARG1 (s8pe / 人 :quant 1)
            :ARG2 (s8an / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8pe
                    :ARG1 (s8li / 力
                        :possessor s8pe
                        :mod (s8al / 所有)))
                :op2 (s8e / 爆发-01
                    :ARG0 s8pe
                    :ARG1 (s8xy / 小宇宙
                        :possessor s8pe)))
            :mod (s8on / 只有)
            :aspect habitual))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1t)
               (document-creation-time :before s1v)
               (document-creation-time :before s1z)
               (s1t :contained s1k)
               (s1z :overlap s1big)
               (s1z :overlap s1j)
               (document-creation-time :before s2b)
               (s2b :before s2f)
               (s2f :after s2r)
               (s2r :after s2r2)
               (s2r2 :overlap s2p)
               (s2r2 :before s2en)
               (s2en :before s2q)
               (s2q :before s2rt)
               (s2b :overlap s2dn)
               (document-creation-time :before s3z)
               (s3z :overlap s3pn)
               (s3pn :before s3jo)
               (document-creation-time :before s4a)
               (s4a :overlap s4g)
               (s4a :overlap s4sur)
               (s4sur :after s4ht)
               (s4a :overlap s4cp)
               (document-creation-time :before s4x)
               (s5d :contained s5r)
               (document-creation-time :before s5d)
               (s5r :before s5s)
               (s5s :overlap s5w)
               (s5w :before s5k)
               (document-creation-time :before s6l)
               (s6l :overlap s6c)
               (document-creation-time :before s7c)
               (s7c :overlap s7d)
               (document-creation-time :before s8a)
               (s8a :overlap s8pu)
               (document-creation-time :overlap s4x))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1z)
            (author :full-affirmative s1p)
            (s1z :full-affirmative s1big)
            (s1z :full-affirmative s1j)
            (s1z :full-affirmative s1r)
            (s1z :full-affirmative s1ru)
            (author :full-affirmative s2b)
            (s2b :full-affirmative s2f)
            (s2b :full-negative s2r)
            (s2b :full-affirmative s2r2)
            (s2b :full-affirmative s2p)
            (s2b :full-affirmative s2dn)
            (s2b :full-affirmative s2q)
            (s2b :full-affirmative s2rt)
            (s2b :full-affirmative s2en)
            (author :full-affirmative s3z)
            (s3z :full-affirmative s3i)
            (s3z :full-affirmative s3d)
            (s3z :full-affirmative s3pn)
            (s3z :full-affirmative s3dd)
            (author :full-affirmative s3jo)
            (author :full-affirmative s4a)
            (s4a :full-affirmative s4g)
            (s4a :full-affirmative s4en)
            (s4a :full-affirmative s4su)
            (s4a :full-affirmative s4sur)
            (s4a :full-affirmative s4un)
            (s4a :full-affirmative s4ht)
            (s4a :full-affirmative s4cp)
            (author :full-affirmative s4x)
            (s4x :full-affirmative s4f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5s)
            (author :full-affirmative s5w)
            (author :full-affirmative s5k)
            (author :full-affirmative s5z)
            (author :full-negative s6l)
            (author :full-affirmative s6h)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s8a)
            (s8a :full-affirmative s8bad)
            (s8a :full-affirmative s8pu)
            (s8a :full-affirmative s8f)
            (s8a :full-affirmative s8e))
    :coref ((s1c :same-entity s2a)
            (s2a :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1e :same-entity s2ds)
            (s2ds :same-entity s3d2)
            (s1r :same-event s2rt)
            (s2y :same-entity s8y)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1d / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1e / dse)))
        :temporal (s1j / 今日
            :ARG1-of (s1i2 / identity-91
                :ARG2 (s1t / date-entity :month 4 :day 21)))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / company
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant 1
            :unit (s1u / 位)
            :ARG1-of (s1i3 / identity-91
                :ARG2 (s1r / 维基人))
            :ARG0-of (s1p / 参加-01
                :ARG1 s1d
                :frequency 2
                :aspect performance))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1g / 大-01
                :ARG0 (s1y / 压力
                    :possessor s1c
                    :cause (s1x / 重考-00
                        :ARG0 s1c
                        :ARG1 s1d
                        :aspect process))
                :degree (s1q / 很)
                :aspect state)
            :ARG2 (s1m / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1c
                    :topic (s1l / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1x2 / university
                            :name (s1n3 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :temporal (s1s / 随着
                    :op1 (s1tm / 推移-01
                        :ARG0 (s1sj / 时间)
                        :aspect process))
                :mod (s1mm / 只)
                :mod (s1ma / 愈发)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / person
        :name (s2n / name :op1 "阿耀")
        :mod (s2m / 化名))
    :ARG2 (s2w / company
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2f / 发挥-00
            :ARG0 s2a
            :ARG1 (s2k / 科
                :quant 1
                :part-of (s2d / event
                    :name (s2n3 / name :op1 "DSE")))
            :manner (s2l / 失常)
            :temporal (s2e / 去年)
            :aspect performance)
        :op2 (s2r / 入读-01
            :ARG0 s2a
            :ARG1 (s2u / university
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2h / 希望-01
                    :ARG0 s2a
                    :aspect state))
            :polarity -
            :aspect process)
        :op3 (s2r2 / 入读-01
            :ARG0 s2a
            :ARG1 (s2z / 专业
                :quant 1
                :unit (s2t / 个)
                :part-of (s2cd / university
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2g / 感兴趣-01
                    :ARG0 s2a
                    :polarity -
                    :aspect state))
            :aspect performance)
        :op4 (s2p / 感到-01
            :ARG0 s2a
            :ARG1 (s2q / 痛苦-01
                :ARG0 s2a
                :degree (s2dg / 十分)
                :aspect state)
            :aspect state)
        :op5 (s2x / 下定决心-01
            :ARG0 s2a
            :ARG1 (s2y / and
                :op1 (s2o / 退学-01
                    :ARG0 s2a
                    :aspect performance)
                :op2 (s2x2 / 重考-00
                    :ARG0 s2a
                    :ARG1 (s2d2 / event
                        :name (s2n6 / name :op1 "DSE"))
                    :aspect process))
            :temporal (s2lt / temporal-quantity
                :quant 1
                :unit (s2yu / 月)
                :mod (s2af / 后
                    :op1 (s2e2 / 入学-01
                        :ARG0 s2a
                        :aspect performance)))
            :temporal (s2fn / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3z / 直言-01
    :ARG0 (s3a / person
        :name (s3n / name :op1 "阿耀"))
    :ARG1 (s3b / but-91
        :ARG1 (s3i / identity-91
            :ARG1 (s3t / 这
                :refer-person 3rd
                :refer-number singular)
            :ARG2 (s3d / 决定-01
                :quant 1
                :unit (s3u / 个)
                :ARG0-of (s3p / 痛苦-01
                    :aspect state)
                :aspect performance))
        :ARG2 (s3c / consecutive
            :op1 (s3l / 让-02
                :ARG0 (s3r / 读-01
                    :ARG0 s3a
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3x / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :place (s3s / 学校
                        :ARG1-of (s3x2 / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :ARG1 s3a
                :ARG2 (s3q / 痛苦-01
                    :ARG0 s3a
                    :aspect state)
                :aspect state)
            :op2 (s3j / 加入-01
                :ARG0 s3a
                :ARG1 (s3v / 队伍
                    :possessor (s3k / 考生
                        :mod (s3e / dse)))
                :mod (s3w / 重新)
                :temporal (s3m2 / date-entity
                    :month 10
                    :mod (s3n2 / 退-01
                        :ARG0 (s3h / 暑气)
                        :polarity -
                        :aspect state))
                :aspect performance)))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / and
    :op1 (s4b / 表示-01
        :ARG0 (s4a / person
            :name (s4n / name :op1 "阿耀"))
        :ARG3 (s4r / 原因
            :cause-of (s4k / 坚持-01
                :ARG0 s4a
                :aspect activity))
        :ARG1 (s4bt / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4p / 人
                    :quant (s4q / 许多)
                    :example (s4o / or
                        :op1 (s4t / 同学
                            :place (s4cd / university
                                :name (s4n2 / name :op1 "城大")))
                        :op2 (s4f / 朋友
                            :place (s4zd / university
                                :name (s4n3 / name :op1 "中大")))))
                :ARG1 (s4n4 / and
                    :op1 (s4e / 鼓励-02
                        :ARG0 s4p
                        :ARG1 s4a
                        :aspect performance)
                    :op2 (s4e3 / 支持-01
                        :ARG0 s4p
                        :ARG1 s4a
                        :aspect performance)
                    :mod (s4mo / 莫大))
                :ARG2 s4a
                :mod (s4d / 都)
                :aspect performance)
            :ARG2 (s4l / 感到-01
                :ARG0 (s4w / 老师
                    :quant (s4y / 一些)
                    :temporal (s4s / 时代
                        :mod (s4m / 中学)))
                :ARG1 (s4h / and
                    :op1 (s4e2 / 错愕-01
                        :ARG0 s4w
                        :aspect state)
                    :op2 (s4u / 不解-01
                        :ARG0 s4w
                        :aspect state))
                :temporal (s4v1 / 时
                    :op1 (s4v / 听闻-01
                        :ARG0 s4w
                        :ARG1 (s4sh / 此事)
                        :aspect performance))
                :aspect state))
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4j / 好玩-01
            :ARG0 (s4yx / 游戏
                :mod (s4zz / 这场)
                :mod (s4rs / 人生))
            :condition (s4hv / have-91
                :ARG1 s4yx
                :ARG2 (s4dq / 大起大落)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5r / 染疫-00
        :ARG0 (s5a / person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5d / date-entity
            :year 2022
            :mod (s5e / 年底))
        :temporal (s5x / 下
            :op1 (s5y / 震荡-00
                :ARG0 (s5i / 疫情
                    :mod (s5cv / disease
                        :name (s5n2 / name :op1 "COVID-19")))
                :manner (s5f / 反复)
                :aspect activity))
        :aspect performance)
    :op2 (s5g / 渡过-01
        :ARG0 s5a
        :ARG1 (s5h / 圣诞)
        :place (s5k / facility
            :name (s5n3 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :aspect performance)
    :op3 (s5m / 坚持-01
        :ARG0 s5a
        :ARG1 (s5w / 温书-01
            :ARG0 s5a
            :aspect activity)
        :mod (s5s / 仍然)
        :temporal (s5o / 下
            :op1 (s5p / have-91
                :ARG1 s5a
                :ARG2 (s5q / 胶囊
                    :mod (s5l / 连花清瘟)
                    :mod (s5t / 只有))
                :aspect state))
        :aspect activity)
    :op4 (s5u / 康复-01
        :ARG0 s5a
        :temporal (s5v / 前
            :op1 (s5z / 元旦))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / and
    :op1 (s6l / 落下-01
        :ARG0 (s6g / 工作
            :place (s6w / company
                :name (s6n / name :op1 "维基百科"))
            :possessor (s6h / 他
                :refer-person 3rd
                :refer-number singular
                :ARG0-of (s6z / 作为-02
                    :ARG1 (s6e / 编者
                        :mod s6w)
                    :aspect state)))
        :polarity -
        :quant (s6y1 / 一点)
        :mod (s6v / 也)
        :temporal (s6s / 同时)
        :purpose (s6k / 缓解-01
            :ARG0 s6h
            :ARG1 (s6y / 压力)
            :aspect performance)
        :aspect state)
    :op2 (s6f / 完成-01
        :ARG0 s6h
        :ARG1 (s6j / 计划
            :mod (s6m / 目标)
            :topic (s6x / 专题
                :place (s6u / country
                    :name (s6n2 / name :op1 "美国"))))
        :mod (s6q / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / and
    :op1 (s7f / 完成-01
        :ARG0 (s7a / person
            :name (s7n / name :op1 "阿耀"))
        :mod (s7y / 已经)
        :temporal (s7d / date-entity
            :month 4
            :mod (s7e / 初))
        :ARG1 (s7g / and
            :op1 (s7h / 分卷
                :mod (s7k / 所有)
                :mod (s7s / 数学)
                :mod (s7q / event
                    :name (s7qn / name :op1 "DSE"))
                :temporal (s7t / 至
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7h2 / 分卷
                :mod (s7k2 / 所有)
                :mod (s7s2 / 化学)
                :mod (s7q2 / event
                    :name (s7qn2 / name :op1 "DSE"))
                :temporal (s7t2 / 至
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7h3 / 分卷
                :mod (s7k3 / 所有)
                :mod (s7s3 / 英文)
                :mod (s7q3 / event
                    :name (s7qn3 / name :op1 "DSE"))
                :temporal (s7t3 / 至
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :aspect performance)
    :op2 (s7o / 做-01
        :ARG0 s7a
        :ARG1 (s7m / 试题
            :mod (s7mm / 模拟)
            :quant (s7dl / 大量))
        :mod (s7hh / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / company
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 坏事
                :quant 1
                :unit (s8u / 件))
            :polarity -
            :temporal (s8t / 有时)
            :aspect state)
        :ARG2 (s8d / 推动-01
            :ARG0 s8y
            :ARG1 (s8p / 人
                :quant 1
                :unit (s8n3 / 个))
            :ARG2 (s8e / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8p
                    :ARG1 (s8l / 力
                        :mod (s8k / 所有)
                        :possessor s8p)
                    :aspect process)
                :op2 (s8g / 爆发-01
                    :ARG0 s8p
                    :ARG1 (s8x / 小宇宙
                        :possessor s8p)
                    :aspect process))
            :aspect habitual))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1t)
               (s1t :contained s1k)
               (s1k :overlap s1v)
               (s1v :overlap s1z)
               (document-creation-time :before s1p)
               (s1z :overlap s1g)
               (s1g :overlap s1x)
               (s1z :overlap s1m)
               (s1m :after s1l)
               (s1m :overlap s1tm)
               (document-creation-time :before s2b)
               (document-creation-time :before s2e)
               (s2e :contained s2f)
               (s2f :after s2r)
               (s2r :overlap s2r2)
               (s2r2 :overlap s2p)
               (s2p :after s2x)
               (document-creation-time :before s2e2)
               (s2e2 :after s2x)
               (s2x :after s2o)
               (s2o :after s2x2)
               (document-creation-time :before s3z)
               (document-creation-time :before s3d)
               (s3z :overlap s3d)
               (s3d :after s3j)
               (s3l :overlap s3j)
               (document-creation-time :before s3m2)
               (s3m2 :contained s3j)
               (document-creation-time :before s4b)
               (s4b :overlap s4g)
               (s4g :overlap s4l)
               (document-creation-time :before s4v)
               (s4l :overlap s4v)
               (s4b :overlap s4b2)
               (document-creation-time :overlap s4k)
               (present-reference :overlap s4j)
               (document-creation-time :before s5d)
               (s5d :contained s5r)
               (s5r :overlap s5y)
               (s5r :after s5g)
               (s5g :overlap s5m)
               (s5m :overlap s5p)
               (s5m :after s5u)
               (document-creation-time :before s5z)
               (s5z :before s5u)
               (document-creation-time :before s6l)
               (document-creation-time :before s6f)
               (s6l :overlap s6k)
               (s6l :overlap s6f)
               (document-creation-time :before s7d)
               (document-creation-time :before s7t)
               (document-creation-time :before s7t2)
               (document-creation-time :before s7t3)
               (s7d :overlap s7f)
               (s7f :overlap s7o)
               (document-creation-time :before s8b)
               (s8b :overlap s8i)
               (s8b :overlap s8d)
               (s8d :after s8f)
               (s8f :overlap s8g))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1z)
            (author :full-affirmative s1p)
            (author :full-affirmative s1x)
            (author :full-affirmative s1g)
            (author :full-affirmative s1m)
            (author :full-affirmative s1l)
            (author :full-affirmative s1tm)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2r)
            (author :full-affirmative s2h)
            (author :full-affirmative s2r2)
            (author :full-negative s2g)
            (author :full-affirmative s2p)
            (author :full-affirmative s2q)
            (author :full-affirmative s2x)
            (author :full-affirmative s2o)
            (author :full-affirmative s2x2)
            (author :full-affirmative s2e2)
            (author :full-affirmative s3z)
            (author :full-affirmative s3d)
            (author :full-affirmative s3p)
            (author :full-affirmative s3l)
            (author :full-affirmative s3r)
            (author :full-negative s3x)
            (author :full-negative s3x2)
            (author :full-affirmative s3q)
            (author :full-affirmative s3j)
            (author :full-negative s3n2)
            (author :full-affirmative s4b)
            (author :full-affirmative s4k)
            (author :full-affirmative s4g)
            (author :full-affirmative s4e)
            (author :full-affirmative s4e3)
            (author :full-affirmative s4l)
            (author :full-affirmative s4e2)
            (author :full-affirmative s4u)
            (author :full-affirmative s4v)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4j)
            (author :full-affirmative s4hv)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-affirmative s5m)
            (author :full-affirmative s5w)
            (author :full-affirmative s5p)
            (author :full-affirmative s5u)
            (author :full-negative s6l)
            (author :full-affirmative s6k)
            (author :full-affirmative s6z)
            (author :full-affirmative s6f)
            (author :full-affirmative s7f)
            (author :full-affirmative s7o)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8d)
            (author :full-affirmative s8f)
            (author :full-affirmative s8g))
    :coref ((s1c :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6h)
            (s6h :same-entity s7a)
            (s7a :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1d :same-entity s2d)
            (s2d :same-entity s2d2)
            (s2d2 :same-entity s3e)
            (s3e :same-entity s7q)
            (s1y :same-entity s6y)
            (s1x :same-event s2x2)
            (s2x :same-event s3d)
            (s3d :same-event s4sh)
            (s1x2 :same-entity s2u)
            (s2u :same-entity s4zd)
            (s2cd :same-entity s4cd)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG0 newspaper; newspaper ... (38 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; identity-91 :ARG1 event; identity-91; identity-91 :ARG2 dse; dse; 开考-00 :temporal today; today; identity-91 :ARG1 today; identity-91 ... (42 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG1 and; 发挥-01 :place test; test; test :name name; name :op1 "DSE"; test :temporal 去年; 去年; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG2 university; 入读-01 :mod 无法; 无法; 感兴趣-01 :degree full-affirmative ... (25 more)
  you have, the gold does not: 表示-01 :ARG2 company; company; company :name name; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 and; 发挥-01 :ARG1 科; 发挥-01 :temporal date-entity; date-entity; date-entity :year 2022; 入读-01 :ARG1 university; 希望-01 :ARG1 university; 希望-01; 希望-01 :ARG0 person ... (28 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 痛苦-01 :cause 决定; 痛苦-01 :ARG0 他; 他 ... (17 more)
  you have, the gold does not: and; and :op1 直言-01; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :ARG0 person; 痛苦-01 :ARG1 决定-01; 痛苦-01 :ARG0 person; 决定-01 :quant 1 ... (21 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; and :op2 朋友; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持; 支持; 给-01 :ARG2 他; 他; 他 :refer-number singular ... (44 more)
  you have, the gold does not: 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 许多; include-91 :ARG2 人; include-91; include-91 :ARG1 or; or; or :op1 同学; 同学 :temporal 时; 时; 时 :op1 university ... (39 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞" ... (34 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG0 person; person; person :name name; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :time 年底; 染疫-00 :cause 震荡-01; 震荡-01 :ARG0 disease; disease; disease :name name; name :op1 "COVID-19"; disease :mod 疫情 ... (28 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点 ... (5 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 person; person; person :name name; name :op1 "阿耀"; have-org-role-92 :ARG0 person; have-org-role-92; have-org-role-92 :ARG2 organization; organization; organization :name name; name; name :op1 "维基百科"; have-org-role-92 :ARG3 编者 ... (12 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod DSE; DSE ... (19 more)
  you have, the gold does not: and :op1 完成-01; 分卷 :mod dse; dse; 分卷 :mod 所有; 分卷 :temporal date-entity; date-entity; date-entity :year 1980; 分卷 :temporal 至; 至; 至 :op1 date-entity; date-entity; date-entity :year 2022; 分卷 :mod dse; dse ... (31 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG2 newspaper; newspaper; newspaper :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (16 more)
  you have, the gold does not: 表示-01 :ARG2 company; company; company :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; 坏; 事 :polarity -; have-reason-91 :ARG2 推动-01 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (author :full-affirmative 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入读-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)) ... (41 more)
  you have, the gold does not: (document-creation-time :overlap today(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (today(s1) :contained 开考-00(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (author :full-affirmative 开考-00(s1)); (直言-01(s1) :full-affirmative 大-01(s1)); (直言-01(s1) :full-affirmative 坚定-01(s1)); (直言-01(s1) :full-affirmative 重考-00(s1)); (直言-01(s1) :full-affirmative 考入-01(s1)); (发挥-01(s2) :after 入读-01(s2)); (入读-01(s2) :after 入读-01(s2)); (入读-01(s2) :overlap 痛苦-01(s2)); (入读-01(s2) :before 入学-01(s2)); (入学-01(s2) :before 退学-01(s2)); (退学-01(s2) :before 重考-00(s2)); (表示-01(s2) :overlap 下定-01(s2)); (表示-01(s2) :full-affirmative 发挥-01(s2)); (表示-01(s2) :full-negative 入读-01(s2)); (表示-01(s2) :full-affirmative 入读-01(s2)); (表示-01(s2) :full-affirmative 痛苦-01(s2)); (表示-01(s2) :full-affirmative 下定-01(s2)); (表示-01(s2) :full-affirmative 退学-01(s2)); (表示-01(s2) :full-affirmative 重考-00(s2)); (表示-01(s2) :full-affirmative 入学-01(s2)); (考生(s1) :same-entity person(s2)); (company(s1) :same-entity company(s2)) ... (49 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG0 newspaper; newspaper; newspaper :name name ... (34 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; identity-91 :ARG1 event; identity-91; identity-91 :ARG2 dse; dse; 开考-00 :temporal 今日; identity-91 :ARG1 今日; identity-91; identity-91 :ARG2 date-entity ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: and :op1 发挥-01; 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG2 university; 入读-01 :mod 无法 ... (30 more)
  you have, the gold does not: 表示-01 :ARG2 company; company; company :name name; and :op1 发挥-00; 发挥-00; 发挥-00 :ARG0 person; 发挥-00 :ARG1 科; event :part 科; event; event :name name; 发挥-00 :manner 失常; 发挥-00 :temporal 去年; 发挥-00 :aspect performance; 入读-01 :ARG1 university ... (37 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG1 identity-91; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular ... (17 more)
  you have, the gold does not: 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; 这 :refer-person 3rd; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 1; 决定-01 :unit 个; 痛苦-01 :ARG0 决定-01; 决定-01 :aspect performance; but-91 :ARG2 consecutive; consecutive :op1 让-02; 让-02; 让-02 :ARG0 读-01; 读-01 :ARG0 person ... (21 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持; 支持; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd ... (36 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG3 原因; 坚持-01 :cause 原因; 坚持-01; 坚持-01 :ARG0 person; 坚持-01 :aspect activity; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 许多; 人 :example or; or ... (53 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and; and :op1 consecutive; 染疫-00 :ARG0 individual-person; individual-person; individual-person :name name; 染疫-00 :year 2022; 2022; 年底 :part 2022; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization ... (34 more)
  you have, the gold does not: 染疫-00 :ARG0 person; person; person :name name; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :mod 年底; 染疫-00 :temporal 下; 下; 下 :op1 震荡-00; 震荡-00; 震荡-00 :ARG0 疫情; 疫情 :mod disease; disease ... (32 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance; 专题 :mod country; 完成-01 :manner 成功; and :temporal 同时; and :purpose 缓解-01
  you have, the gold does not: 落下-01 :ARG0 工作; 工作 :place company; company; company :name name; name :op1 "维基百科"; 工作 :possessor 他; 作为-02 :ARG0 他; 作为-02; 作为-02 :ARG1 编者; 编者 :mod company; 作为-02 :aspect state; 落下-01 :polarity -; 落下-01 :quant 一点; 落下-01 :mod 也 ... (8 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod DSE; DSE ... (19 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :mod 已经; 已经; 完成-01 :temporal date-entity; date-entity; date-entity :month 4; date-entity :mod 初; 分卷 :mod 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal 至 ... (40 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG2 newspaper; newspaper; newspaper :name name; 表示-01 :quote identity-91; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一; 一; 他 :possessor 力; 他 ... (11 more)
  you have, the gold does not: 表示-01 :ARG2 company; company; company :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; 坏事 :quant 1; identity-91 :polarity -; have-cause-91 :ARG2 推动-01; 人 :quant 1; 发挥-01 :ARG0 人; 力 :possessor 人; 发挥-01 :aspect process; 爆发-01 :ARG0 人 ... (4 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)) ... (23 more)
  you have, the gold does not: (document-creation-time :depends-on date-entity(s1)); (date-entity(s1) :contained 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (document-creation-time :before 参加-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (大-01(s1) :overlap 重考-00(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (坚定-01(s1) :after 考入-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative 大-01(s1)); (document-creation-time :before 去年(s2)); (去年(s2) :contained 发挥-00(s2)); (发挥-00(s2) :after 入读-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 感到-01(s2)); (感到-01(s2) :after 下定决心-01(s2)); (document-creation-time :before 入学-01(s2)); (入学-01(s2) :after 下定决心-01(s2)); (下定决心-01(s2) :after 退学-01(s2)); (退学-01(s2) :after 重考-00(s2)); (author :full-affirmative 发挥-00(s2)); (author :full-affirmative 希望-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)) ... (80 more)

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
