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
  - English words are never concepts: a run wrote `today` for 今日. Write the Chinese token (今日).
- **Every variable you reference must be defined in that sentence.** A run wrote `:ARG1 l17` with no l17 node: write the variable of the earlier node.
- **Exactly one graph per sentence.** Never write a second graph for a quoted remark ("4b"). Put the remark inside the sentence's root `and`.
- **Senses: always run the lookup, and use `-01` (or the right sense) whenever PropBank has the lemma.**
  - 限于:
    - 限于-01 (ARG0 theme, ARG1 range): X 的 广播 范围 限于 卑诗省 → (限于-01 :ARG0 (广播-01 :ARG0 X) :ARG1 province); the gold made 广播 范围 the event 广播-01.
    - 限于-02 (ARG0 thing limited, ARG1 range, ARG2 predicate): 城市 电视 继续 限于 卑诗省 以内 广播 → (继续-01 :ARG1 (限于-02 :ARG0 company :ARG1 (以内 :op1 province) :ARG2 (广播-01 :ARG0 company))).
  - 服务-01, 来自-01 (ARG0 the thing, ARG1 the source), 发放-01, 引入-01, 担任-01, 满足-01, 顶替-01, 改革-01, 介乎-01, 迎合-01, 配合-01, 采用-01, 无意-01, 入学-01, 别具一格-01, 不得人心-01, 好玩-01, 连线-01.
  - 头戴-01 (ARG0 the wearer, ARG1 what is worn), 温书-01, 入读-01 (ARG1 the institution), 发挥-01, 授权-01 (ARG0 authorizer, ARG1 the thing authorized; 授权 发行 X → 授权-01 :ARG1 (发行-01 …)), 落下-03 (ARG1 what is left behind).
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
    - The gold has also written 开考-01 / 重考-01. Either form is close enough.
  - Use the lemma as written when PropBank has it: 改为-01 (not 改-01; ARG1 thing changed, ARG2 what it becomes), 写道-01, 购自-01, 迁至-01, 自制-01, 致力于-01.
- **Space-separated tokens whose joined form PropBank has become one node.** Look up the joined form. This is the only exception to the rule against joining tokens.
  - 贴 出 → 贴出-01; 营养 不 良 → 营养不良-01; 不治 身亡 → 不治身亡-01 (ARG0 the dead; no 治 node).
  - 放 上 → 放上-01 :ARG1 thing :place (X :direction (上)).
  - A joined form PropBank lacks stays split: 难得 一见 → (一见 :mod (难得)), not 难得一见-01. 下定 决心 → keep 下定 and 决心 apart.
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
- **Light verbs: 进行 / 做出 + an eventive noun → the noun's event is the predicate, and the light verb gets no node.**
  - 进行 分析 → 分析-01; 进行 改组 / 改革 → 改组-01 / 改革-01; 对 X 进行 袭击 → 袭击-01 :ARG1 X; 做出 决定 → 决定-01.
  - The gold keeps these verbs as predicates:
    - 予以 反击 → (予以-01 :ARG1 (反击-01));
    - 遭到 袭击 / 冲击 → (遭到-01 :ARG0 victim :ARG1 (冲击-01));
    - 获得 批准 / 授权 → (获得-01 :ARG1 (批准-01));
    - 展开 调查 → (展开-01 :ARG1 …).
- **Aspectual verbs 开始 / 继续 + verb: the aspectual verb is the head of the clause.**
  - 城市 电视 开始 播放 X → (开始-01 :ARG0 company :ARG1 (播放-01 :ARG0 company …)).
  - 继续 限于 … → (继续-01 :ARG1 (限于-02 …)); 继续 逃命 → (继续-01 :ARG1 (逃命-01)).
  - Never `:mod 开始` or `:mod 继续`.
- **Chinese adjectival rolesets put the thing described as `:ARG0`.** Check the lookup each time.
  - 大-01 :ARG0 雨势; 有限-01 :ARG0 数目; 薄-01 :ARG0 坯饼; 困难-01 :ARG0 X; 均匀-01 :ARG0 X; 相同-01 / 一样-01 / 不同-01 :ARG0 the entities compared; 安全-01 :ARG0 路线.
  - 长达-01 :ARG0 距离 :ARG1 distance-quantity; 离-02 :ARG0 车 :ARG1 位置 :ARG2 distance.
  - 容易 / 易 + verb is the predicate: (容易-01 :ARG0 学生 :ARG1 (感冒-01)).
  - Exceptions: 高-02 takes :ARG1; 少-01 takes :ARG1.
  - 位于-01 :ARG0 entity :ARG1 place. 下 暴雨 → 下-05 :ARG0 暴雨.
  - 浸泡-01 :ARG1 thing soaked :ARG2 the water.
- **"X 是 (由 Y) V 的 (一种) N" defining sentences.** The gold made the verb of the relative clause the root, with X as its argument, rather than writing identity-91 with a second N node.
  - 3 美元 金币 是 由 … 雕刻师 … 设计 ，… 获得 授权 ，… 生产 的 一种 金币 → (设计-01 :ARG0 雕刻师 :ARG1 (金币 :ARG0-of (获得-01 …) :ARG1-of (生产-01 …))).
  - 这种 金币 是 为了 方便 … → (identity-91 :ARG1 金币 :purpose (方便-01 …)), with no :ARG2 thing.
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
    - bare …（OCHA） / （CRTC） / （DSE） → `:ARG1-of (identity-91 :ARG2 (ocha))`.
    - Never make a second named company or organization for the abbreviation.
  - 拥有 / 具有 → `have-91`.
  - 某地 有 N 座 X → exist-91 (ARG1 place, ARG2 theme). 有 before an indefinite subject (有 学校 强制…) → `(学校 :quant (有))`.
  - The object itself is the argument, and a side word (正面 / 背面 / 中间 / 周围) is `:place` on the event:
    - 头盔 的 正面 有 荧幕 → `(have-91 :ARG1 头盔 :ARG2 荧幕 :place (正面))`;
    - 硬币 正面 刻有 X → `(刻有-01 :ARG1 硬币 :ARG2 X :place (正面))`, not :ARG1 (正面 :part-of 硬币).
- **Prices.**
  - A product's price → `(product :ARG1-of (have-value-91 :ARG2 (monetary-quantity …)))`.
  - 推出 X ，定价 3,499 美元 → the root is 推出-01, with have-value-91 on X. Do not add an `and` + 定价-01.
  - 苹果 指 X 会 上市 ，价格 为 3,499 美元 → (指-02 :ARG1 (上市-01 :ARG0 (X :ARG1-of (have-value-91 :ARG2 …)))). No 价格 node and no identity-91.
  - Keep 定价-01 only when 定价 is the main verb of its own clause (Quest 3 则 定价 为 500 美元).
- **Denominations before a noun:** 3 美元 金币 / 3 美分 硬币 / 3 美分 邮票 → `(金币 :quant 3 :unit (美元))` on the noun itself. A noun is not a monetary-quantity :mod. Both runs got this wrong in every sentence.
- **Money amounts.**
  - Digits + a separate 万 token are multiplied out: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)).
  - When 万元 is one token, keep it as the unit: 14 万元 → (monetary-quantity :quant 14 :unit (万元)).
  - 半小时 → (temporal-quantity :quant 0.5 :unit (小时)).
- **Material:** 银质 X → `(X :material (银质))`.
- **Places.**
  - Nested named places, written large to small (卑诗省 大 温哥华 地区 的 列治文; 该 县 台源 镇 柳树 村) → a `:part-of` chain from the smaller: (city :part-of (local-region :part-of province)).
  - A sub-area word governing a place (各地, 南部, 中部, 北部, 西岸) → `(各地 :part (country "中国"))`; 加沙 南部 的 医院 → (医院 :part (南部 :part …)).
  - 中国 各地 → the token 各地 as one node.
  - Members of a group: 车队 的 7 名 工作者 → (工作者 :part 车队).
  - A country, city or region in front of a common noun says where it is → `:place`: 加拿大 一间 电视台 → (电视台 :place country); 中国 社会 → (社会 :place country); 台湾 TVBS → (company :place country-region).
  - A country in front of a named organization, army or government → `:possessor`:
    - 美国 铸币局, 以色列 国防军;
    - 中国 政府 → (government-organization :name (name :op1 "政府") :possessor (country "中国")).
  - Do not write `:mod country` for either.
  - X 的 位置 / 地点 where something happened → `(位置 :place-of (EVENT …))`.
  - 美国 西岸 时间 星期一 → (date-entity :weekday (星期一) :timezone (西岸 …)).
- **An elided head noun → `implicit-argument`** (离 第一次 相隔 800 米 → (implicit-argument :ord (ordinal-entity :value 1))).
- **Coordinates:** 北纬 A 东经 B → `(geographical-coordinate-entity :lat A :long B)` as `:place`.
- **Negation written inside a word becomes the positive predicate plus `:polarity -`.**
  - 不可 饶恕 → 饶恕-01 :polarity -; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -; 无需 上班 → (上班-01 :polarity -); 未能 启播 → 启-01 :polarity -, with no 能 node; 达不到 → 达到-01 :polarity -.
  - Exceptions: 无意-01, 不治身亡-01, 营养不良-01, 不同-01.
- **Embedded yes/no question:** 是否 X → `(truth-value :polarity-of X)`.
- **One graph per sentence line.**
  - A line with one sentence and several clauses gets one `and` (or consecutive / but-91 / contrast-91 / have-concession-91) root, with every clause under it.
  - A line with two sentences → `(and :op1 … :op2 …)`. Never `:snt1` / `:snt2` under `and`, never multi-sentence, and never a second top-level node.
  - Two verbs in series with one agent (考查 发现 X) → `(and :op1 (考查-01 :ARG0 org) :op2 (发现-01 :ARG0 org :ARG1 X))`, not :ARG1 or :manner.
  - and-but only for 不是 A ，而是 B.
- **Never write any of these inside sentence graphs:**
  - `:poss`, `:domain`, `:location`, `:modal-strength`;
  - `between`, `date-interval`, `relative-position`;
  - `:season` / `:time` / `:holiday` for 年底 / 初 / festivals;
  - English concepts;
  - 了 / 着 / 过 as nodes;
  - an ordinal-entity or clock time without a variable;
  - `:time` outside a date-entity.
- **Every concept is a node with its own variable:** `:mod (x / 主)`, `:quant (x / 一些)`, `:time (x / h19m30)`. Only digits, `-` / `+`, quoted name strings and attribute values may stand bare.
  - `:time (h07m30)` without a variable is broken: it scored as "None".
- **Never join space-separated tokens into one concept, and never split a single token,** apart from the PropBank joined forms and the flood cases above.
  - 精确 制导 → (制导 :mod 精确); 种族 灭绝 罪 → (罪 :mod (灭绝-01 :ARG1 种族)).
  - Single tokens stay one node: 新闻节目, 该台, 两年, 今后, 各地, 数码制式, 贞节牌坊, 近年, 婚后, 次年.
  - Demonstrative or quantifier + classifier tokens are split: 这种 / 这座 → `:quant (这) :unit (座)`; 每个 → `:quant (每) :unit (个)`; 一种 → `:quant (一) :unit (种)`. 这场 / 这次 / 本次 → `:mod (这场)`.
- **Classifiers become `:unit` on the counted noun, with the number as `:quant`.** Never drop the classifier.
  - 一间 电视台 → :quant 1 :unit (间); 三套 电视剧 → :quant 3 :unit (套).
  - Ordinals keep their classifier: 第三次 → `:ord (ordinal-entity :value 3 :unit (次))`.
  - 连续 3 次 空袭 → `:frequency 3 :unit (次) :manner (连续)`.
  - N 人 → `(人 :quant 17)`. A list under 遇难者 中 → include-91 :ARG2 (遇难者).
- **Numbers and measures.**
  - Simple Chinese numerals become digits (一 → 1, 三 → 3, 二度 → :frequency 2).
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
  - A sentence that opens with 但 / 不过 and has several clauses of its own: contrast inside the sentence first (但 这 举措 没有 得到 肯定 ，网民 认为 … → but-91 :ARG1 the first clause :ARG2 the rest). Only otherwise write `(but-91 :ARG2 <the whole sentence>)`.
  - Contrast without 但 → contrast-91. This covers …，而 Y 则 … and also two clauses about different actors set against each other: 微软 、 Google 陆续 投入 X ，苹果 就 没有 … → (contrast-91 :ARG1 投入-01 :ARG2 发布-01 :polarity -).
  - 尽管 / 虽然 without 但 → have-concession-91.
  - A written verb 导致 / 致使 / 促使 / 令 / 使 is the predicate.
  - 因 / 因为 / 由于 X (而) inside one clause, with no such verb → `:cause X` on the result event, not have-cause-91.
    - 因为 X 而 衍生 的 产物 → (identity-91 … :cause X).
  - 由于 / 因为 A ，所以 / 因此 B (two clauses) → `have-cause-91` or `have-reason-91` (:ARG1 result B, :ARG2 cause A). Do not nest a second have-cause-91 inside it.
  - 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`.
  - Results listed after an event → `(EVENT :cause-of (and …))`.
  - 随着 X → `:temporal (随着 :op1 X)`. 例如 / 如 , S → `(have-example-91 :ARG2 S)`.
  - 除了 / 除开 X 外 , (亦 / 还) Y → `(subtract-91 :ARG1 Y :ARG2 X)`.
  - 以 / 为 / 为了 / 以便 + purpose → `:purpose` on the main event: 计划 将 X 售予 Y ，以 发展 Z → (计划-01 … :purpose (发展-05 :ARG0 agent …)).
  - 在 X 的 护送 下 → `:manner (护送-01 :ARG0 X)`.
  - Successive past events (…后 …; 于是; 随即; 然后; 随后; X 年 停产 ，次年 中止) → `consecutive`, not `and`. Do not keep 随即 / 尔后 as nodes.
  - 包括 A、B → `(X :ARG0-of (包括-01 :ARG1 (and …)))`. A、B 等 X → `(X :example (and …))`, with no 等 node.
  - 其中 N → include-91 inside the superset node.
  - 据 X 报告 (the verb is written) → the verb is the root. Bare 根据 / 据 X (的 报道) → `:ARG1-of (have-source-91 :ARG2 X)` on the reported clause.
- **Change of state:** 改组 为 Y / 转型 为 Y / 改为 → `:end-state Y`; 从 X → `:source X`. 原 属 X 的 牌照 → (牌照 :ARG0-of (属-02 :ARG1 X :mod (原))).
- **Localizers and time frames stay as Chinese concept nodes, with what they govern under `:op1`.**
  - 改组 后 → :temporal (后 :op1 (改组-01)); 卑诗省 以内 → (以内 :op1 province); 在 购买 时 → :temporal (时 :op1 …).
  - 两年 后 → :temporal (后 :op1 (两年)); 2022 年 年底 → :temporal (年底 :op1 (date-entity :year 2022)).
  - 至 / 截至 DATE → `:temporal (至 :op1 (date-entity …))`.
  - 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - 当年 / 现时 / 当时 / 同时 / 此前 / 今后 / 当日 / 其后 / 立刻 / 后来 / 不久 / 次年 → `:temporal (x / 当年)`.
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
  - TV stations, media groups and tech firms → `company`. 城市 2 高清 台, Talentvision II, TV shows → `broadcast-program`.
  - News outlets, including 维基 新闻 → `newspaper`, never company.
  - Legislatures, commissions and authorities (CRTC, 国会, 港府, 铸币局, 礼部, 政府) → `government-organization`. 天文台, 国家 行政 委员会, 红 新月 会 → `organization`. UN bodies → `international-organization`.
  - Armies:
    - 缅军, 缅甸 国防军, 若开 军 → `military`;
    - 以色列 国防军, 哈马斯 → `armed-organization`.
  - Named operations: 1027 行动 → `war`; 阿克萨 洪水 行动 → `event`.
  - Other types:
    - 梵蒂冈 → country; 天主教 → religious-organization; parties → political-party;
    - products → product; festivals and holidays (圣诞, 元旦, 春节) → festival; diseases → disease; earthquakes → earthquake; storms → natural-disaster;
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
  - A written pronoun whose antecedent is in another sentence keeps its own node: 他 / 其 / 之 / 您 → (thing / 他 :refer-person 3rd :refer-number singular).
  - When the antecedent is in the same sentence, reuse its variable.
  - 该台 → (台 :mod 该) or the token 该台.
- **Re-entrancy.** An entity mentioned twice in one sentence is one node, reused by its variable.
- **Do not add unexpressed arguments.** Leave dropped subjects out of embedded verbs.
- **Adverbs written in the sentence become `:mod` concepts:** 亦, 也, 又, 都, 仍, 仍然, 已, 已经, 曾, 遂, 再, 再次, 再度, 重新, 一直, 分别, 主要, 还, 均, 另, 原本, 最终, 重点, 只能, 不得不, 只.
  - 正 / 正在 / 首先 / 更 / 则 are dropped. 就 was dropped in one gold and kept as `:temporal (就)` in another.
  - 很 / 非常 / 十分 / 太 / 极为 / 更 → `:degree`. 最 大 → `(have-degree-91 :ARG1 X :ARG2 (大) :ARG3 (最))`.
- **Modal auxiliaries are not nodes.** 应 / 须 / 必须 / 要 / 将 / 能 / 能够 / 无法 / 可 / 可以 / 会 / 宜 get no :mod node; 不 stays as `:polarity -`.
- **Clause-level adjectives are events with a sense, not have-mod-91.** A heading line is a bare noun node.
- **Modal dependency: every triple is `(author :<strength> X)`, apart from `(root :modal author)`.**
  - This holds even under 表示 / 认为 / 直言 / 指: never write `(表示-event :full-affirmative X)`. Both runs did, in two documents.
  - Negated events → full-negative.
  - Events under 计划 / 申请 / 要求 / 表示 → full-affirmative.
  - 可能 → neutral-affirmative. 可 / 可以 / 能够 → neutral-affirmative or full-affirmative.
  - 难以 / 难得 → partial-negative.
- **Aspect:**
  - Single completed past acts → performance (发行, 授权, 推出, 上市).
  - Ongoing past situations → state or activity.
  - Customs, broadcasts, schedules (播放, 广播, 播-01 under 启播, 彩礼 交还) → habitual.
  - Descriptions of an object → state.
  - Plans → endeavor, the planned event → process. Purpose events (以 迎合 / 满足 / 配合) → performance in the last gold.
  - Building or establishing over a period (在 明清 二代 大肆 兴建) → performance.
  - Closures, collapses, seizures → performance.
  - Driving or fleeing that is cut off → endeavor.
- **Temporal dependency:**
  - Past events: `(document-creation-time :before X)`. Never `(document-creation-time :after …)`.
  - A dated event: `(document-creation-time :before DATE)` plus `(DATE :contained EVENT)`.
  - Timeless descriptions (what a coin or device looks like, what a custom is) → `present-reference :overlap`, not document-creation-time. Both runs used DCT here again.
  - Current states → `(document-creation-time :overlap X)`.
  - Order clauses in one sentence with :overlap / :after / :before chains, one parent per event.
  - The complement of 要求 / 提醒 / 表示 may be `(MAIN :depends-on COMPLEMENT)`.
- **Coreference: keep the :coref list short.** The last golds had 0 to 3 links per document; the runs wrote 10 to 20 and lost precision.
  - Link:
    - pronouns (他 / 它 / 其 / 之 / 自己) to their antecedent;
    - 这种 / 这场 / 这次 / 该 X / 此 X to the mention they point back to (这种 金币 → the 金币 of the sentence before);
    - the document's central topic entity, at most once per new sentence that names it.
  - Do not chain:
    - every repeated name of a company, government or person;
    - :same-event links for events merely mentioned again;
    - places, dates, quantities, generic or repeated common nouns.
  - Never link:
    - anything inside one sentence (use re-entrancy);
    - a node to itself, a name node or an `and` node.
- **Reported speech.** The content of 称 / 表示 / 认为 / 指出 / 说 / 写道 / 直言 goes under :ARG1; the addressee of 对 / 向 X 表示 is :ARG2.
  - The document where something is written is :ARG2 of 写道-01.
  - Do not make 根据 or 说 the root.

The practice material is given to you in 5 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 5 (zh-t0013)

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
    :ARG0 (s1e / 地震
        :mod (s1m / 逆冲))
    :ARG1 (s1j / 近海
        :part-of (s1c / county
            :name (s1n / name :op1 "花莲" :op2 "县")
            :part-of (s1t / country-region
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity
        :year 2024
        :month 4
        :day 3
        :dayperiod (s1u / 上午)
        :time (s1h / h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2z / 资料
        :ARG1-of (s2o / 观测-01
            :ARG0 (s2g / government-organization
                :name (s2n / name :op1 "中央" :op2 "气象署"))
            :aspect performance))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2c / 震中)
            :ARG1 (s2k / geographical-coordinate-entity :lat 23.77 :long 121.66)
            :aspect state)
        :op2 (s2r / 达到-01
            :ARG0 (s2m / 震级
                :mod (s2li / 里氏)
                :possessor (s2t / thing
                    :refer-person 3rd
                    :refer-number singular))
            :ARG1 (s2l / 级
                :quant 7.2
                :mod (s2ml / ML))
            :aspect state)
        :op3 (s2i / identity-91
            :ARG1 (s2s / 深度
                :mod (s2y / 震源))
            :ARG2 (s2q / distance-quantity
                :quant 15.5
                :unit (s2u / 千米))
            :aspect state)
        :op4 (s2v / 观测-01
            :ARG1 (s2b / and
                :op1 (s2d / 烈度
                    :mod (s2e / 6强)
                    :mod (s2f / 最大)
                    :part-of (s2h / 分级
                        :mod (s2dz / 地震)
                        :possessor s2g))
                :op2 (s2j / 度
                    :quant 8
                    :part-of (s2p / 表
                        :mod (s2mj / 麦加利)
                        :mod (s2dl / 地震)
                        :mod (s2ly / 烈度))))
            :place (s2cun / human-settlement
                :name (s2n3 / name :op1 "和平" :op2 "村")
                :part-of (s2xiang / city-district
                    :name (s2n4 / name :op1 "秀林" :op2 "乡")
                    :part-of (s2xian / county
                        :name (s2n5 / name :op1 "花莲" :op2 "县"))))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3z / 则)
        :mod (s3j / 级
            :mod (s3g / 国家))
        :temporal (s3a / and
            :op1 (s3d1 / date-entity
                :time (s3h1 / h07m58s18))
            :op2 (s3d2 / date-entity
                :time (s3h2 / h07m58s24))))
    :place (s3t / 台
        :mod (s3q / 全))
    :mod (s3c / 共)
    :temporal (s3p / 期间
        :op1 (s3e / 地震))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4e / 地震
            :mod (s4g / 该)
            :unit (s4c / 次))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01
                :ARG0 (s4r / 人 :quant 17)
                :aspect performance)
            :op2 (s4s / 受伤-01
                :ARG0 (s4r2 / 人 :quant 1155)
                :aspect performance)
            :op3 (s4u / 留置-01
                :ARG1 (s4r3 / 人 :quant 37)
                :aspect performance)
            :op4 (s4v / 失联-00
                :ARG0 (s4r4 / 人 :quant 2)
                :aspect state))
        :place (s4t / 台
            :mod (s4q / 全))
        :temporal (s4j / 至
            :op1 (s4d / date-entity
                :year 2024
                :month 4
                :day 13
                :time (s4h / h11m45)))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4dt / 倒塌-01
            :ARG0 (s4hs / 房屋
                :quant (s4du / 多)
                :unit (s4dw / 栋))
            :mod (s4ling / 另)
            :aspect performance)
        :op2 (s4bd / 半倒-01
            :ARG0 s4hs
            :aspect performance))
    :op3 (s4sd / 受到-01
        :ARG0 (s4jj / 基建
            :quant (s4xu / 许多)
            :example (s4a2 / and
                :op1 (s4dl / 道路)
                :op2 (s4qL / 桥梁)
                :op3 (s4wl / 维生 流水线)
                :op4 (s4xx / 学校)))
        :ARG1 (s4sh / 损毁-01
            :ARG1 s4jj
            :extent (s4cd / 程度
                :ARG0-of (s4bt / 不同-01
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op4 (s4hd / have-degree-91
        :ARG1 (s4zq / 灾情
            :part-of (s4db / 东部
                :part-of (s4tw / country-region
                    :name (s4n / name :op1 "台湾"))))
        :ARG2 (s4yz / 严重)
        :ARG3 (s4zu / 最)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5t / 停驶-00
        :ARG0 (s5a / and
            :op1 (s5l1 / railway-line
                :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5l2 / railway-line
                :name (s5n2 / name :op1 "高铁"))
            :op3 (s5x / 系统
                :mod (s5jy / 捷运)
                :quant (s5g / 各)))
        :mod (s5yd / 一度)
        :mod (s5qm / 全面)
        :cause (s5s / 适逢-01
            :ARG0 (s5f / 发生-01
                :ARG0 (s5e / 地震)
                :aspect performance)
            :ARG1 (s5sd / 时段
                :mod (s5tq / 通勤)
                :mod (s5gf / 高峰))
            :aspect state)
        :aspect performance)
    :op2 (s5q / 启动-01
        :ARG0 (s5y / 业者
            :mod (s5k / 客运)
            :quant (s5dj / 多家))
        :ARG1 (s5j / 接驳
            :mod (s5ls / 临时)
            :purpose (s5sy / 疏运-00
                :ARG1 (s5rc / 人潮
                    :mod (s5tq2 / 通勤))
                :aspect performance))
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road
            :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road
            :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road
            :name (s6n3 / name :op1 "苏花改")))
    :cause (s6y / 影响-01
        :ARG0 (s6e / 地震)
        :ARG1 s6a
        :aspect performance)
    :mod (s6j / 均)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7e / 地震
            :quant 7
            :unit (s7c / 次)
            :ARG0-of (s7d / 达到-01
                :ARG0 (s7g / 规模)
                :ARG1 (s7y / 以上 :op1 7.0)
                :aspect state))
        :ARG1 (s7t / country-region
            :name (s7n / name :op1 "台湾"))
        :mod (s7gg / 共)
        :temporal (s7j / 间
            :op1 (s7q / temporal-quantity
                :quant 50
                :unit (s7ni / 年)
                :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e2 / 地震
            :quant 1
            :unit (s7c2 / 次)
            :mod (s7zj / 最近)
            :ARG0-of (s7d2 / 达到-01
                :ARG0 (s7zl / 震级)
                :ARG1 (s7y2 / 以上 :op1 7.0)
                :aspect state))
        :ARG2 (s7e3 / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7d3 / date-entity :year 2006))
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
            :ARG1-of (s9h / have-org-role-92
                :ARG2 (s9pa / political-party
                    :name (s9n2 / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9w / 委员
                    :mod (s9lf / 立法)
                    :place (s9x / county
                        :name (s9n3 / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9z / 状况
            :mod (s9zq / 灾情)
            :possessor (s9zj / 自家))
        :ARG2 (s9fb / product
            :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9s / 散落-01
        :ARG0 (s9wp / 物品
            :part-of (s9wz / 屋中))
        :ARG1 (s9di / 地 :quant 1)
        :aspect performance)
    :op3 (s9o / 外宿-00
        :ARG0 s9p
        :companion (s9q / person
            :name (s9n5 / name :op1 "徐榛蔚")
            :ARG1-of (s9r / have-rel-role-92
                :ARG2 s9p
                :ARG3 (s9qz / 妻子))
            :ARG1-of (s9h2 / have-org-role-92
                :ARG2 (s9x2 / county
                    :name (s9n6 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9xz / 县长)))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10p1 / 批评-02
        :ARG0 (s10w / 网友
            :mod (s10d / 大批))
        :ARG1 (s10p / person
            :name (s10n / name :op1 "傅崐萁")
            :refer-person 3rd
            :refer-number singular)
        :ARG2 (s10a / and
            :op1 (s10s / 收礼-01
                :ARG0 s10p
                :aspect performance)
            :op2 (s10i / identity-91
                :ARG1 (s10th / thing)
                :ARG2 (s10m / 民脂民膏)
                :aspect state))
        :temporal (s10h / 后
            :op1 (s10f / 发布-01
                :ARG1 (s10v / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10y / 移除-00
        :ARG0 s10p
        :ARG1 s10v
        :aspect performance)
    :op3 (s10b / 表示-01
        :ARG0 s10p
        :ARG2 (s10mt / 媒体)
        :ARG1 (s10q / and
            :op1 (s10x / 惜福-00
                :ARG0 (s10wm / thing
                    :refer-person 1st
                    :refer-number plural)
                :temporal (s10zg / 自古以来)
                :aspect state)
            :op2 (s10hc / have-condition-91
                :ARG1 (s10xz / 息灾-00
                    :aspect process)
                :ARG2 s10x)
            :op3 (s10hy / 祸延-00
                :ARG0 (s10zk / 造-01
                    :ARG1 (s10ky / 口业
                        :mod (s10rh / 任何))
                    :aspect process)
                :ARG1 (s10zs / 子孙)
                :aspect process))
        :temporal (s10sh / 时
            :op1 (s10jc / 接受-01
                :ARG0 s10p
                :ARG1 (s10fw / 访问-01
                    :ARG0 s10mt
                    :aspect performance)
                :aspect performance))
        :temporal (s10d2 / date-entity :day 6)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11y / 议员
        :quant 28
        :unit (s11w / 位)
        :example (s11p / person
            :name (s11n / name :op1 "张维倩")
            :ARG1-of (s11h / have-org-role-92
                :ARG2 (s11d / 党团
                    :mod (s11pa / political-party
                        :name (s11n2 / name :op1 "民主" :op2 "进步" :op3 "党"))
                    :part-of (s11g / government-organization
                        :name (s11n3 / name :op1 "新北市" :op2 "议会")))
                :ARG3 (s11z / 总召))))
    :ARG1 (s11j / 捐出-01
        :ARG0 s11y
        :ARG1 (s11xz / 薪资
            :ARG1-of (s11v / have-value-91
                :ARG2 (s11m / monetary-quantity
                    :quant 2000
                    :unit (s11yu / 元)))
            :ARG1-of (s11v2 / have-value-91
                :ARG2 (s11m2 / monetary-quantity
                    :quant 56000
                    :unit (s11yu2 / 元))
                :mod (s11gg / 共)))
        :manner (s11mr / 每人)
        :aspect performance)
    :temporal (s11d2 / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / 对比-01
        :ARG0 (s12w / person
            :name (s12n / name :op1 "王如意")
            :ARG1-of (s12h / have-org-role-92
                :ARG2 (s12o / 办公室
                    :mod (s12gh / 国会)
                    :possessor (s12z / person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12h2 / have-org-role-92
                            :ARG2 (s12pa / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 委员
                                :mod (s12lf / 立法)))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12j / 捐-01
            :ARG0 (s12zy / 职员
                :mod (s12qt / 全体)
                :part-of (s12g / government-organization
                    :name (s12n4 / name :op1 "金门县" :op2 "议会")))
            :ARG1 (s12so / 所得
                :mod (s12xz / 薪资
                    :duration (s12tq / temporal-quantity
                        :quant 1
                        :unit (s12ri / 日))))
            :aspect performance)
        :aspect performance)
    :op2 (s12c / 称-02
        :ARG0 s12w
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12je / 金额
                :ARG1-of (s12v / have-value-91
                    :ARG2 (s12m / monetary-quantity
                        :quant 56000
                        :unit (s12yu / 元))))
            :degree (s12t / 太)
            :mod (s12zd / 真的)
            :aspect state)
        :aspect performance)
    :op3 (s12q / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12ls / 勒索-01
            :ARG0 (s12fy / 发言
                :possessor s12w)
            :mod (s12dd / 道德))
        :mod (s12gu / 广)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op4 (s12y / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12k / person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12h3 / have-org-role-92
                    :ARG2 (s12pd / 党
                        :possessor s12w)
                    :ARG3 (s12zx / 主席)))
            :temporal (s12rn / 任内
                :op1 (s12sz / 台北市长))
            :topic (s12tl / 讨厌-01
                :ARG0 s12k
                :ARG1 (s12jj / 捐-01
                    :ARG1 (s12sx / 薪水
                        :quant (s12tq2 / temporal-quantity
                            :quant 1
                            :unit (s12yg / 月)))
                    :condition (s12yd / 遇到-01
                        :ARG1 (s12zn / 灾难
                            :example (s12dz / 地震)))
                    :aspect habitual)
                :degree (s12zu / 最)
                :aspect state)
            :ARG1-of (s12bx / and
                :op1 (s12ty / 贪污-01
                    :ARG0 (s12wo / thing
                        :refer-person 1st
                        :refer-number singular)
                    :polarity -
                    :aspect state)
                :op2 (s12hy / have-91
                    :ARG1 s12wo
                    :ARG2 (s12qi / 钱
                        :quant (s12nm / 那么多))
                    :mode interrogative
                    :aspect state)))
        :aspect performance)
    :op5 (s12p / 批评-01
        :ARG0 s12wm
        :ARG1 s12fy
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / person
        :name (s13n / name :op1 "张启楷")
        :mod (s13bz / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13r / 人
                    :quant (s13m / 每)
                    :unit (s13g / 个))
                :ARG1 (s13d / 多少)
                :aspect habitual)
            :ARG2 (s13x / 心意
                :quant 1
                :unit (s13f / 份))
            :temporal (s13jg / 节骨眼
                :mod (s13jz / 救灾))
            :aspect state)
        :op2 (s13e / exist-91
            :ARG2 (s13w / 问题
                :mod (s13ds / 多少))
            :polarity -
            :aspect state)
        :op3 (s13y / 一心-01
            :ARG0 (s13t / nationality
                :name (s13n2 / name :op1 "台湾")
                :refer-person 1st
                :refer-number plural)
            :manner (s13b / and
                :op1 (s13wz / 物质)
                :op2 (s13js / 精神))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1f)
               (document-creation-time :before s2x)
               (s1f :overlap s2o)
               (s2x :overlap s2w)
               (s2w :overlap s2r)
               (s2r :overlap s2i)
               (s2i :overlap s2v)
               (s1f :before s3f)
               (s3f :contained s3d1)
               (s3f :contained s3d2)
               (document-creation-time :before s4d)
               (s4d :contained s4z)
               (s4z :overlap s4l)
               (s4z :overlap s4s)
               (s4z :overlap s4u)
               (s4z :overlap s4v)
               (s4z :overlap s4dt)
               (s4dt :overlap s4bd)
               (s4z :overlap s4sd)
               (s4sd :overlap s4sh)
               (s4z :overlap s4hd)
               (document-creation-time :before s5t)
               (s5t :after s5q)
               (s5s :overlap s5t)
               (s5s :overlap s5f)
               (document-creation-time :before s6f)
               (s6f :overlap s6y)
               (document-creation-time :before s7f)
               (document-creation-time :overlap s7i)
               (s7d3 :contained s7e3)
               (document-creation-time :before s7d3)
               (s7e3 :overlap s7i)
               (s7f :overlap s7d)
               (s7i :overlap s7d2)
               (document-creation-time :before s9d)
               (s9d :contained s9t)
               (s9t :overlap s9s)
               (s9s :before s9o)
               (document-creation-time :before s10f)
               (s10f :before s10p1)
               (s10p1 :before s10s)
               (s10p1 :before s10y)
               (s10y :before s10b)
               (document-creation-time :before s10d2)
               (s10d2 :contained s10b)
               (s10b :overlap s10jc)
               (s10jc :overlap s10fw)
               (s10b :depends-on s10x)
               (s10x :before s10xz)
               (s10zk :before s10hy)
               (document-creation-time :before s11d2)
               (s11d2 :contained s11x)
               (s11x :after s11j)
               (document-creation-time :before s12d)
               (s12d :overlap s12j)
               (s12d :before s12c)
               (s12c :before s12q)
               (s12q :before s12y)
               (s12y :overlap s12tl)
               (s12y :before s12p)
               (s12tl :overlap s12jj)
               (s12tl :overlap s12yd)
               (document-creation-time :before s13c)
               (s13c :depends-on s13i)
               (s13i :overlap s13j)
               (s13c :overlap s13y))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2o)
            (author :full-affirmative s2w)
            (author :full-affirmative s2r)
            (author :full-affirmative s2i)
            (author :full-affirmative s2v)
            (author :full-affirmative s3f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4u)
            (author :full-affirmative s4v)
            (author :full-affirmative s4dt)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4sd)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4hd)
            (author :full-affirmative s5t)
            (author :full-affirmative s5s)
            (author :full-affirmative s5f)
            (author :full-affirmative s5q)
            (author :full-affirmative s5sy)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s7d2)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s9o)
            (author :full-affirmative s10p1)
            (author :full-affirmative s10s)
            (author :full-affirmative s10i)
            (author :full-affirmative s10f)
            (author :full-affirmative s10y)
            (author :full-affirmative s10b)
            (author :full-affirmative s10jc)
            (author :full-affirmative s10fw)
            (s10b :full-affirmative s10x)
            (s10b :full-affirmative s10xz)
            (s10b :full-affirmative s10hy)
            (s10b :full-affirmative s10zk)
            (author :full-affirmative s11x)
            (s11x :full-affirmative s11j)
            (author :full-affirmative s12d)
            (author :full-affirmative s12j)
            (author :full-affirmative s12c)
            (s12c :full-affirmative s12l)
            (author :full-affirmative s12q)
            (author :full-affirmative s12ls)
            (author :full-affirmative s12y)
            (author :full-affirmative s12p)
            (s12y :full-affirmative s12tl)
            (s12tl :full-affirmative s12jj)
            (s12tl :full-affirmative s12yd)
            (s12y :full-negative s12ty)
            (s12y :full-affirmative s12hy)
            (author :full-affirmative s13c)
            (s13c :full-affirmative s13i)
            (s13c :full-affirmative s13j)
            (s13c :full-negative s13e)
            (s13c :full-affirmative s13y))
    :coref ((s1e :same-entity s2t)
            (s1e :same-entity s3e)
            (s3e :same-entity s4e)
            (s4e :same-entity s5e)
            (s5e :same-entity s6e)
            (s9p :same-entity s10p)
            (s12z :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1d / 地震
        :mod (s1m / 逆冲))
    :place (s1j / 近海
        :part-of (s1h / county
            :name (s1n1 / name :op1 "花莲" :op2 "县")
            :part-of (s1t / country-region
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1e / date-entity :year 2024 :month 4 :day 3 :time (s1x / h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2w / 位于-01
        :ARG0 (s2z / 震中)
        :place (s2g / geographical-coordinate-entity :lat 23.77 :long 121.66)
        :ARG1-of (s2s / have-source-91
            :ARG2 (s2o / government-organization
                :name (s2n1 / name :op1 "中央" :op2 "气象署"))
            :aspect state)
        :aspect state)
    :op2 (s2d / 达到-01
        :ARG0 (s2j / 震级
            :mod (s2l / 里氏)
            :possessor (s2k / 地震
                :possessor (s2q / thing :refer-person 3rd :refer-number singular)))
        :ARG1 (s2m / seismic-quantity :quant 7.2 :scale (s2ml / ML))
        :aspect state)
    :op3 (s2i / identity-91
        :ARG1 (s2e / 深度 :mod (s2y / 震源))
        :ARG2 (s2u / distance-quantity :quant 15.5 :unit (s2v / 千米))
        :aspect state)
    :op4 (s2b / 观测-01
        :ARG1 (s2c / and
            :op1 (s2r / 烈度
                :mod (s2h / 最大)
                :mod (s2t / 6强)
                :part-of (s2f / 地震分级
                    :possessor s2o))
            :op2 (s2r2 / 烈度
                :quant 8
                :unit (s2u2 / 度)
                :part-of (s2bb / 麦加利地震烈度表)))
        :place (s2p / 和平
            :part-of (s2x / 秀林
                :part-of (s2h2 / county
                    :name (s2n2 / name :op1 "花莲" :op2 "县"))))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3j / 国家级)
        :ARG1-of (s3i / identity-91
            :ARG2 (s3a / and
                :op1 (s3d1 / date-entity :time (s3x1 / h07m58s18))
                :op2 (s3d2 / date-entity :time (s3x2 / h07m58s24)))))
    :place (s3t / 全台)
    :temporal (s3q / 期间
        :op1 (s3d / 地震))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4d / 地震 :mod (s4g / 该次))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01 :ARG0 (s4p1 / 人 :quant 17) :aspect performance)
            :op2 (s4s / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155) :aspect performance)
            :op3 (s4y / 留置-00 :ARG0 (s4p3 / 人 :quant 37) :aspect state)
            :op4 (s4m / 失联-00 :ARG0 (s4p4 / 人 :quant 2) :aspect state))
        :place (s4t / 全台)
        :temporal (s4j / 至 :op1 (s4e / date-entity :year 2024 :month 4 :day 13 :time (s4x / h11m45)))
        :aspect performance)
    :op2 (s4c / and
        :op1 (s4h / 倒塌-01 :ARG0 (s4f / 房屋 :quant (s4q / 多) :unit (s4u / 栋)) :aspect performance)
        :op2 (s4i / 半倒-01 :ARG0 s4f :aspect performance))
    :op3 (s4k / 损毁-01
        :ARG1 (s4n / 基建
            :example (s4o / and
                :op1 (s4r / 道路)
                :op2 (s4r2 / 桥梁)
                :op3 (s4r3 / 维生流水线)
                :op4 (s4r4 / 学校))
            :quant (s4v / 许多))
        :extent (s4w / 程度 :mod (s4bu / 不同-01 :ARG0 s4n))
        :aspect performance)
    :op4 (s4sv / 严重-01
        :ARG0 (s4zq / 灾情
            :part-of (s4dd / 东部
                :part-of (s4tw / country-region
                    :name (s4n3 / name :op1 "台湾"))))
        :degree (s4zu / 最为)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 停驶-00
        :ARG0 (s5b / and
            :op1 (s5r1 / railway-line :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5r2 / railway-line :name (s5n2 / name :op1 "高铁"))
            :op3 (s5r3 / 捷运系统 :mod (s5g / 各)))
        :cause (s5s / 适逢-00
            :ARG0 (s5f / 发生-01 :ARG0 (s5d / 地震) :aspect performance)
            :ARG1 (s5h / 时段 :mod (s5c / 通勤) :mod (s5k / 高峰))
            :aspect state)
        :frequency (s5y / 一度)
        :manner (s5q / 全面)
        :aspect performance)
    :op2 (s5e / 启动-01
        :ARG0 (s5o / 业者 :quant (s5m / 多) :unit (s5u / 家) :mod (s5kk / 客运))
        :ARG1 (s5j / 接驳-00
            :mod (s5l / 临时)
            :purpose (s5v / 疏运-00 :ARG1 (s5w / 人潮 :mod s5c) :aspect performance)
            :aspect performance)
        :temporal (s5hh / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :cause (s6y / 影响-01
        :ARG0 (s6d / 地震)
        :ARG1 s6a
        :aspect performance)
    :mod (s6j / 均)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7d / 地震
            :quant 7
            :unit (s7u / 次)
            :ARG1-of (s7r / 达到-01 :ARG0 (s7g / 规模) :ARG1 (s7h / 7.0以上) :aspect state))
        :place (s7t / country-region :name (s7n1 / name :op1 "台湾"))
        :temporal (s7j / 间
            :op1 (s7q / temporal-quantity :quant 50 :unit (s7y / 年) :mod (s7k / 过去)))
        :mod (s7z / 共)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e / 地震
            :mod (s7l / 最近)
            :quant 1
            :unit (s7u2 / 次)
            :mod (s7m / 震级 :mod (s7h2 / 7.0以上)))
        :ARG2 (s7e2 / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7de / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / person
            :name (s9n1 / name :op1 "傅崐萁")
            :mod (s9nat / nationality :name (s9n2 / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9o / have-org-role-92
                :ARG2 (s9co / county :name (s9n3 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9r / 立法委员)))
        :ARG1 (s9z / 状况 :mod (s9ze / 灾情) :possessor (s9s / 自家))
        :ARG2 (s9fb / company :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9e / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9sa / 散落-00
        :ARG0 (s9w / 物品 :place (s9wu / 屋中))
        :extent (s9yd / 一地)
        :aspect performance)
    :op3 (s9x / 外宿-00
        :ARG0 s9p
        :companion (s9f / person
            :name (s9n5 / name :op1 "徐榛蔚")
            :ARG1-of (s9re / have-rel-role-92 :ARG2 s9p :ARG3 (s9qi / 妻子))
            :ARG1-of (s9o2 / have-org-role-92 :ARG2 s9co :ARG3 (s9xz / 县长)))
        :mod (s9h / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10b / 批评-02
        :ARG0 (s10w / 网友 :mod (s10d / 大批))
        :ARG1 (s10q / person :refer-person 3rd :refer-number singular)
        :ARG2 (s10a / and
            :op1 (s10s / 收礼-01 :ARG0 s10q :aspect state)
            :op2 (s10i / identity-91 :ARG2 (s10m / 民脂民膏) :aspect state))
        :temporal (s10h / 后 :op1 (s10f / 发布-01 :ARG1 (s10v / 视频) :aspect performance))
        :aspect performance)
    :op2 (s10y / 移除-00
        :ARG0 (s10p / person :name (s10n1 / name :op1 "傅崐萁"))
        :ARG1 s10v
        :aspect performance)
    :op3 (s10x / 表示-01
        :ARG0 s10p
        :ARG1 (s10k / and
            :op1 (s10z / 息灾-00
                :condition (s10zz / 惜福-00
                    :ARG0 (s10u / 我们 :refer-person 1st :refer-number plural)
                    :aspect state)
                :temporal (s10zi / 自古以来)
                :aspect state)
            :op2 (s10zj / 祸延-00
                :ARG0 (s10zk / 口业 :mod (s10zl / 任何))
                :ARG1 (s10zm / 子孙)
                :aspect state))
        :ARG2 (s10me / 媒体)
        :temporal (s10t / 时 :op1 (s10r / 接受-01 :ARG0 s10p :ARG1 (s10fa / 访问-01 :ARG0 s10me :aspect performance) :aspect performance))
        :temporal (s10de / date-entity :day 6)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11m / 议员
        :quant 28
        :unit (s11u / 位)
        :example (s11p / person
            :name (s11n1 / name :op1 "张维倩")
            :ARG1-of (s11o / have-org-role-92
                :ARG2 (s11g / government-organization
                    :name (s11n2 / name :op1 "新北市" :op2 "议会"))
                :ARG3 (s11z / 总召))
            :part-of (s11pp / political-party
                :name (s11n3 / name :op1 "民主" :op2 "进步" :op3 "党"))))
    :ARG1 (s11d / 捐出-01
        :ARG0 s11m
        :ARG1 (s11s / 薪资
            :ARG1-of (s11h / have-value-91
                :ARG2 (s11q / monetary-quantity :quant 2000 :unit (s11y / 元))))
        :mod (s11k / 每人)
        :mod (s11gg / 共
            :op1 (s11q2 / monetary-quantity :quant 56000 :unit (s11y2 / 元)))
        :aspect performance)
    :temporal (s11e / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 对比-01
        :ARG0 (s12w / person
            :name (s12n1 / name :op1 "王如意")
            :ARG1-of (s12o / have-org-role-92
                :ARG2 (s12b / 国会办公室
                    :possessor (s12k / person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12o2 / have-org-role-92
                            :ARG2 (s12pa / political-party :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 立法委员))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12j / 捐-01
            :ARG0 (s12zy / 职员 :mod (s12qt / 全体) :part-of (s12ms / 议会 :place (s12jm / county :name (s12n4 / name :op1 "金门县"))))
            :ARG1 (s12sa / 所得 :mod (s12yr / 薪资 :quant 1 :unit (s12yu / 日)))
            :example-of (s12de / 等)
            :aspect performance)
        :aspect performance)
    :op2 (s12ch / 称-02
        :ARG0 s12w
        :ARG1 (s12li / 离谱-01
            :ARG0 (s12je / 金额 :possessor (s12mq / monetary-quantity :quant 56000 :unit (s12yq / 元)))
            :degree (s12tt / 太)
            :aspect state)
        :aspect performance)
    :op3 (s12z / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言 :possessor s12w)
        :ARG2 (s12ds / 勒索 :mod (s12dd / 道德))
        :mod (s12gf / 广)
        :aspect performance)
    :op4 (s12y / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12ke / person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12o3 / have-org-role-92 :ARG2 s12pa :ARG3 (s12zx / 主席)))
            :temporal (s12rn / 任内 :op1 (s12tb / 台北市长))
            :ARG1-of (s12tq / 讨厌-01
                :ARG0 s12ke
                :ARG1 (s12pj / 捐-01
                    :ARG0 (s12zz / person)
                    :ARG1 (s12xs / 薪水 :quant 1 :unit (s12yu2 / 个月))
                    :condition (s12yu3 / 遇到-01 :ARG1 (s12zh / 灾难 :example (s12dz / 地震)) :aspect performance)
                    :aspect habitual)
                :aspect state))
        :purpose (s12bp / 批评-01 :ARG0 s12wm :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13k / person :name (s13n1 / name :op1 "张启楷") :mod (s13b / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13d / 捐-01
                :ARG0 (s13r / 人 :quant (s13m / 每) :unit (s13u / 个))
                :ARG1 (s13dd / 多少)
                :temporal (s13j / 节骨眼 :mod (s13jz / 救灾))
                :aspect habitual)
            :ARG2 (s13x / 心意 :quant 1 :unit (s13u2 / 份))
            :aspect state)
        :op2 (s13e / exist-91
            :polarity -
            :ARG2 (s13w / 问题 :mod (s13dj / 多少))
            :aspect state)
        :op3 (s13y / 一心-00
            :ARG0 (s13t / 人
                :mod (s13tn / nationality :name (s13n2 / name :op1 "台湾"))
                :mod (s13df / 大家))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1e :contained s1f)
               (document-creation-time :before s2w)
               (s1f :overlap s2w)
               (s1f :overlap s2d)
               (s1f :overlap s2b)
               (document-creation-time :before s3f)
               (s3f :overlap s1f)
               (document-creation-time :before s4z)
               (s4e :contained s4z)
               (s4z :after s1f)
               (document-creation-time :overlap s4l)
               (s4z :overlap s4l)
               (s4z :overlap s4s)
               (s4z :overlap s4y)
               (s4z :overlap s4m)
               (s4z :overlap s4h)
               (s4z :overlap s4i)
               (s4z :overlap s4k)
               (s4z :overlap s4sv)
               (document-creation-time :before s5t)
               (s5f :before s5t)
               (s5t :before s5e)
               (document-creation-time :before s6f)
               (s6y :before s6f)
               (document-creation-time :before s7f)
               (s7f :before s7i)
               (document-creation-time :before s9t)
               (s9e :contained s9t)
               (s9t :overlap s9sa)
               (s9t :before s9x)
               (document-creation-time :before s10b)
               (s10f :before s10b)
               (s10b :before s10y)
               (s10y :before s10x)
               (s10de :contained s10x)
               (document-creation-time :before s11a)
               (s11e :contained s11a)
               (s11a :overlap s11d)
               (document-creation-time :before s12c)
               (s12c :overlap s12ch)
               (s12ch :before s12z)
               (s12z :before s12y)
               (document-creation-time :before s13c)
               (s12c :before s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2w)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2b)
            (author :full-affirmative s3f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4y)
            (author :full-affirmative s4m)
            (author :full-affirmative s4h)
            (author :full-affirmative s4i)
            (author :full-affirmative s4k)
            (author :full-affirmative s4sv)
            (author :full-affirmative s5t)
            (author :full-affirmative s5f)
            (author :full-affirmative s5s)
            (author :full-affirmative s5e)
            (author :full-affirmative s5j)
            (author :full-affirmative s5v)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7r)
            (author :full-affirmative s7i)
            (author :full-affirmative s9t)
            (author :full-affirmative s9sa)
            (author :full-affirmative s9x)
            (author :full-affirmative s10b)
            (author :full-affirmative s10f)
            (author :full-affirmative s10s)
            (author :full-affirmative s10i)
            (author :full-affirmative s10y)
            (author :full-affirmative s10x)
            (author :full-affirmative s10r)
            (author :full-affirmative s10fa)
            (s10x :full-affirmative s10z)
            (s10x :full-affirmative s10zz)
            (s10x :full-affirmative s10zj)
            (author :full-affirmative s11a)
            (s11a :full-affirmative s11d)
            (author :full-affirmative s12c)
            (author :full-affirmative s12j)
            (author :full-affirmative s12ch)
            (s12ch :full-affirmative s12li)
            (author :full-affirmative s12z)
            (author :full-affirmative s12y)
            (author :full-affirmative s12bp)
            (s12y :full-affirmative s12tq)
            (s12tq :full-affirmative s12pj)
            (s12tq :full-affirmative s12yu3)
            (author :full-affirmative s13c)
            (s13c :full-affirmative s13d)
            (s13c :full-affirmative s13i)
            (s13c :full-negative s13e)
            (s13c :full-affirmative s13y))
    :coref ((s1d :same-event s2k)
            (s1d :same-entity s2q)
            (s1d :same-entity s3d)
            (s3d :same-entity s4d)
            (s4d :same-entity s5d)
            (s5d :same-entity s6d)
            (s1f :same-event s4d)
            (s9p :same-entity s10p)
            (s9p :same-entity s10q)
            (s10v :same-entity s10v)
            (s11p :subset-of s11m)
            (s12k :same-entity s13k)
            (s12ke :same-entity s12ke)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 发生-01 :ARG1 近海; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and; and :op1 location; location; location :direction 北; 北; location :unit 度 ... (50 more)
  you have, the gold does not: 观测-01 :ARG1 资料; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect performance; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 geographical-coordinate-entity; geographical-coordinate-entity; geographical-coordinate-entity :lat 23.77; geographical-coordinate-entity :long 121.66; 位于-01 :aspect state; 震级 :possessor thing; thing ... (38 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 警报 :mod 级; 级; 级 :mod 国家; 国家; 警报 :temporal and; date-entity :time h07m58s18; h07m58s18; date-entity :time h07m58s24; h07m58s24; 发布-01 :place 台; 台; 台 :mod 全; 全; 发布-01 :mod 共 ... (1 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01; 造成-01 :ARG0 地震; 地震; 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01; 罹难-01 :ARG1 人 ... (77 more)
  you have, the gold does not: empty
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op2 高铁; 高铁; 系统 :mod 各; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 启动-01 :ARG1 and; and; and :op1 接驳-01 ... (16 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op2 railway-line; railway-line; railway-line :name name; name; name :op1 "高铁"; 系统 :quant 各; 停驶-00 :mod 一度; 停驶-00 :mod 全面; 停驶-00 :cause 适逢-01; 适逢-01 :ARG0 发生-01 ... (13 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (5 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG0 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 以上; 以上 :op1 7.0; 达到-01 :aspect state; 发生-01 :ARG1 country-region; country-region; country-region :name name; 发生-01 :mod 共; 共 ... (17 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; have-org-role-91 :aspect state; 贴出-01 :place platform; platform; platform :name name ... (25 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG3 委员; name :op2 "县"; 状况 :possessor 自家; 自家; 贴出-01 :ARG2 product; product ... (32 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软 ... (47 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :mod 大批; 大批; 批评-02 :ARG1 person; person :refer-person 3rd; person :refer-number singular; 批评-02 :ARG2 and; 收礼-01 :ARG0 person; identity-91 :ARG1 thing; thing; identity-91 :aspect state; 批评-02 :temporal 后 ... (30 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name; name; 薪资 :quant 2000 ... (8 more)
  you have, the gold does not: 议员 :unit 位; 位; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 党团; 党团 :mod political-party; government-organization :part 党团; government-organization; government-organization :name name; name :op2 "议会"; have-org-role-92 :ARG3 总召; 捐出-01 :ARG0 议员; have-value-91 :ARG1 薪资; have-value-91 ... (17 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person ... (86 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party ... (88 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91; have-91; have-91 :ARG1 问题 ... (10 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :quant 每; 每; 人 :unit 个; 捐-01 :aspect habitual; identity-91 :ARG2 心意; identity-91 :temporal 节骨眼; 节骨眼 :mod 救灾; identity-91 :aspect state; and :op2 exist-91 ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 受伤-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 倒塌-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)) ... (73 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (发生-01(s1) :overlap 观测-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (位于-01(s2) :overlap 达到-01(s2)); (达到-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 观测-01(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-entity thing(s2)); (发生-01(s1) :before 发布-01(s3)); (发布-01(s3) :contained date-entity(s3)); (发布-01(s3) :contained date-entity(s3)); (地震(s1) :same-entity 地震(s3)); (document-creation-time :before 停驶-00(s5)); (停驶-00(s5) :after 启动-01(s5)); (适逢-01(s5) :overlap 停驶-00(s5)); (适逢-01(s5) :overlap 发生-01(s5)); (author :full-affirmative 停驶-00(s5)); (author :full-affirmative 疏运-00(s5)); (封闭-01(s6) :overlap 影响-01(s6)); (地震(s5) :same-entity 地震(s6)); (document-creation-time :overlap identity-91(s7)); (date-entity(s7) :contained earthquake(s7)); (document-creation-time :before date-entity(s7)); (earthquake(s7) :overlap identity-91(s7)) ... (59 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 显示-01; 显示-01 :ARG0 资料; 资料; 资料 :mod 观测; 观测; 观测 :possessor government-organization; 显示-01 :ARG1 and; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and; and :op1 location ... (56 more)
  you have, the gold does not: and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :place geographical-coordinate-entity; geographical-coordinate-entity; geographical-coordinate-entity :lat 23.77; geographical-coordinate-entity :long 121.66; have-source-91 :ARG1 位于-01; have-source-91; have-source-91 :ARG2 government-organization; have-source-91 :aspect state; 位于-01 :aspect state; 震级 :possessor 地震; 地震 :possessor thing ... (27 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :time h07m58s18; h07m58s18; date-entity :time h07m58s24; h07m58s24; 发布-01 :place 全台; 全台
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; and :op3 留置-01; 留置-01; 留置-01 :ARG1 人; 留置-01 :aspect performance; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人 ... (29 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该次; 该次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; and :op3 留置-00; 留置-00; 留置-00 :ARG0 人; 留置-00 :aspect state; and :op4 失联-00; 失联-00; 失联-00 :ARG0 人; 失联-00 :aspect state; 造成-01 :place 全台 ... (34 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and :op2 高铁; 高铁; and :op3 系统; 系统; 系统 :mod 捷运; 捷运; 系统 :mod 各; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; 业者 :quant 多家 ... (23 more)
  you have, the gold does not: and :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op2 railway-line; railway-line; railway-line :name name; name; name :op1 "高铁"; and :op3 捷运系统; 捷运系统; 捷运系统 :mod 各; 停驶-00 :cause 适逢-00; 适逢-00; 适逢-00 :ARG0 发生-01 ... (20 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间 ... (7 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 7.0以上; 7.0以上; 达到-01 :aspect state; 发生-01 :place country-region; country-region; country-region :name name; 发生-01 :temporal 间; 间 ... (14 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county ... (32 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; person :mod nationality; nationality; nationality :name name; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 county; name :op2 "县"; have-org-role-92 :ARG3 立法委员; 立法委员 ... (31 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软 ... (53 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :mod 大批; 大批; 批评-02 :ARG1 person; person :refer-person 3rd; person :refer-number singular; 批评-02 :ARG2 and; 收礼-01 :ARG0 person; 收礼-01 :aspect state; identity-91 :aspect state; 批评-02 :temporal 后; 批评-02 :aspect performance ... (29 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name; name ... (10 more)
  you have, the gold does not: 议员 :unit 位; 位; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "议会"; have-org-role-92 :ARG3 总召; political-party :part person; 捐出-01 :ARG0 议员; have-value-91 :ARG1 薪资; have-value-91; have-value-91 :ARG2 monetary-quantity ... (15 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person ... (91 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 国会办公室; 国会办公室; 国会办公室 :possessor person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party; political-party :name name; have-org-role-92 :ARG3 立法委员 ... (61 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91; have-91; have-91 :ARG1 问题; have-91 :aspect state ... (6 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :quant 每; 每; 人 :unit 个; 节骨眼 :mod 救灾; 捐-01 :aspect habitual; identity-91 :ARG2 心意; identity-91 :aspect state; and :op2 exist-91; exist-91 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)) ... (68 more)
  you have, the gold does not: (date-entity(s1) :contained 发生-01(s1)); (document-creation-time :before 位于-01(s2)); (发生-01(s1) :overlap 位于-01(s2)); (发生-01(s1) :overlap 达到-01(s2)); (发生-01(s1) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (地震(s1) :same-entity thing(s2)); (document-creation-time :before 发布-01(s3)); (发布-01(s3) :overlap 发生-01(s1)); (地震(s1) :same-entity 地震(s3)); (date-entity(s4) :contained 造成-01(s4)); (造成-01(s4) :after 发生-01(s1)); (document-creation-time :overlap 罹难-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-00(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)); (author :full-affirmative 留置-00(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 严重-01(s4)); (地震(s3) :same-entity 地震(s4)) ... (55 more)

## Practice document 6 (zh-t0014)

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
    :op1 (s1b / 批准-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-92
                :ARG2 (s1o / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1c / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1d / 结合-01
                :ARG0 (s1e / 伴侣
                    :mod (s1f / 同性))
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op2 (s1g / 认为-01
        :ARG0 s1p
        :ARG1 (s1i / 受到-01
            :polarity -
            :ARG1 (s1k / 考究-00
                :mod (s1l / 道德)
                :aspect state)
            :temporal (s1m / 时
                :op1 (s1q / 获得-01
                    :ARG1 (s1r / and
                        :op1 (s1t / 恩典
                            :possessor (s1u / 上帝))
                        :op2 (s1v / 慈爱
                            :possessor s1u))
                    :aspect state))
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / but-91
    :ARG2 (s2b / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2c / and
            :op1 (s2d / identity-91
                :ARG1 (s2e / 婚姻)
                :ARG2 (s2f / 之间
                    :op1 (s2g / and
                        :op1 (s2h / 男 :quant 1)
                        :op2 (s2i / 女 :quant 1)))
                :aspect state)
            :op2 (s2j / 进行-01
                :polarity -
                :ARG1 (s2k / 仪式
                    :mod (s2l / 祝福))
                :temporal (s2m / 同时
                    :op1 (s2o / 结合-01
                        :mod (s2q / 民事)
                        :aspect state))
                :aspect process)
            :op3 (s2r / 出现-01
                :polarity -
                :ARG1 (s2s / and
                    :op1 (s2t / 服饰
                        :mod (s2u / 婚礼))
                    :op2 (s2v / 手势
                        :mod s2u))
                :mod (s2w / 亦)
                :aspect process))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3p / person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3h / have-org-role-92
                :ARG3 (s3j / 教宗)))
        :ARG1 (s3c / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3d / 祝福-01
                :ARG0 s3s
                :ARG1 (s3e / 伴侣
                    :mod (s3f / 同性))
                :condition (s3g / 情况
                    :mod (s3i / 某些))
                :aspect process)
            :aspect process)
        :aspect performance)
    :op2 (s3k / 具有-01
        :ARG0 (s3l / 这)
        :ARG1 (s3m / 意义
            :mod (s3o / 重要))
        :affectee (s3q / 社区
            :mod (s3r / 同性恋)
            :part-of (s3t / organization
                :name (s3u / name :op1 "罗马" :op2 "天主教会")))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4p / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4c / 允许-01
            :ARG1 (s4s / 神父)
            :ARG2 (s4d / 祝福-01
                :ARG0 s4s
                :ARG1 (s4e / 伴侣
                    :mod (s4g / and
                        :op1 (s4f / 同性)
                        :op2 (s4h / 传统 :polarity -)))
                :condition (s4i / 情况
                    :mod (s4o / 某些))
                :aspect process)
            :aspect process)
        :ARG2 (s4w2 / and
            :op1 (s4j / 成为-01
                :polarity -
                :ARG0 (s4k / 这)
                :ARG1 (s4l / 一部分
                    :part-of (s4m / 仪式
                        :mod (s4y / 教堂)
                        :mod (s4q / 正式)))
                :aspect state)
            :op2 (s4r / 联系-02
                :polarity -
                :ARG0 s4k
                :ARG1 (s4t / or
                    :op1 (s4u / 结合-01
                        :mod (s4v / 民事)
                        :aspect state)
                    :op2 (s4w / 婚礼))
                :mod (s4x / 也)
                :aspect state)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-92
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5c / 文件
            :quant 1
            :unit (s5d / 份)
            :ARG1-of (s5e / 发布-01
                :ARG0 (s5f / country
                    :name (s5g / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5i / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5k / 宣布-01
        :ARG0 s5p
        :ARG1 (s5l / 变化-01
            :mod (s5m / 这)
            :aspect performance)
        :aspect performance)
    :op3 (s5o / or
        :op1 (s5q / 阻止-02
            :polarity -
            :ARG0 (s5r / 人们)
            :ARG1 (s5s / 教会)
            :ARG2 (s5t / 接触-01
                :ARG0 s5s
                :companion (s5u / 人
                    :ARG0-of (s5v / 寻求-01
                        :ARG1 (s5w / 帮助-01
                            :ARG0 (s5x / 上帝))
                        :manner (s5y / 祝福-01
                            :mod (s5z / 简单))
                        :condition (s5a1 / 情况
                            :mod (s5b1 / 各种))
                        :aspect process))
                :aspect process)
            :aspect process)
        :op2 (s5c1 / 禁止-01
            :polarity -
            :ARG0 s5r
            :ARG1 s5t
            :aspect process)))

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6c / country
            :name (s6d / name :op1 "梵蒂冈"))
        :ARG1 (s6e / 成为-01
            :ARG0 (s6f / 这)
            :ARG1 (s6g / 标志
                :topic (s6h / and
                    :op1 (s6i / 欢迎-01
                        :ARG0 (s6j / 上帝)
                        :ARG1 (s6k / 人
                            :quant (s6l / 所有))
                        :aspect process)
                    :op2 (s6m / 接纳-01
                        :ARG0 (s6n / 天主)
                        :ARG1 (s6o / 人
                            :quant (s6p / 所有))
                        :aspect process)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6q / 指出-01
        :ARG0 (s6r / 文件
            :mod (s6s / 该))
        :ARG1 (s6t / 决定-01
            :ARG0 (s6u / 神父)
            :manner (s6v / 基础
                :mod (s6w / 逐案))
            :aspect process)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7b / country
        :name (s7c / name :op1 "梵蒂冈"))
    :ARG1 (s7d / 视-02
        :ARG0 s7b
        :ARG1 (s7e / 婚姻)
        :ARG2 (s7f / 之间
            :op1 (s7g / and
                :op1 (s7h / 男 :quant 1)
                :op2 (s7i / 女 :quant 1)))
        :mod (s7j / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8b / person
        :name (s8c / name :op1 "费尔南德斯")
        :ARG1-of (s8d / have-org-role-92
            :ARG2 (s8e / organization
                :name (s8f / name :op1 "教义" :op2 "部"))
            :ARG3 (s8g / 部长))
        :ARG1-of (s8h / have-org-role-92
            :ARG3 (s8i / 总主教))
        :ARG1-of (s8j / identity-91
            :ARG2 (s8k / person
                :name (s8l / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8m / 坚定-01
        :ARG1 (s8n / 声明
            :mod (s8o / 新))
        :mod (s8p / 仍然)
        :topic (s8q / 教义
            :mod (s8r / 传统)
            :topic (s8s / 婚姻)
            :possessor (s8t / 教会))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :polarity -
    :ARG1 (s9b / 人
        :ARG0-of (s9c / 接受-01
            :ARG1 (s9d / 祝福)
            :aspect performance))
    :ARG2 (s9e / 达到-01
        :ARG0 s9b
        :ARG1 (s9f / and
            :op1 (s9g / 完美
                :mod (s9h / 道德))
            :op2 (s9i / 分析-01
                :mod s9h
                :mod (s9j / 彻底)))
        :temporal (s9k / 事先)
        :aspect performance)
    :ARG1-of (s9l / have-source-91
        :ARG2 (s9m / 声明
            :mod (s9n / 这份)))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / country
        :name (s10c / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10e / 祝福-01
        :polarity -
        :ARG0 (s10f / 神父)
        :ARG1 (s10g / 婚姻
            :mod (s10h / 同性))
        :cause (s10i / 祝福-01
            :polarity -
            :ARG0 (s10j / 上帝)
            :ARG1 (s10k / 罪恶)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / and
        :op1 (s11c / identity-91
            :ARG1 (s11d / 祝福-01
                :aspect habitual)
            :ARG2 (s11e / 仪式
                :quant 1
                :unit (s11f / 种)
                :mod (s11g / 礼拜)
                :mod (s11h / or
                    :op1 (s11i / 祈祷)
                    :op2 (s11j / 祈求)))
            :place (s11k / 天主教堂)
            :aspect state)
        :op2 (s11l / 执行-01
            :ARG0 (s11m / 神父)
            :ARG1 s11d
            :frequency (s11n / 通常)
            :aspect habitual)
        :op3 (s11o / 请求-01
            :ARG0 s11m
            :ARG1 (s11p / 上帝)
            :ARG2 (s11q / 表示-01
                :ARG0 s11p
                :ARG1 (s11r / 仁慈)
                :ARG2 (s11s / or
                    :op1 (s11t / 人
                        :ARG1-of (s11u / 祝福-01
                            :aspect performance))
                    :op2 (s11v / 人民))
                :aspect process)
            :aspect habitual))
    :op2 (s11w / but-91
        :ARG1 (s11x / 改变-01
            :polarity -
            :ARG0 (s11y / 天主教堂)
            :ARG1 (s11z / 立场
                :mod (s11aa / 基本)
                :possessor s11y)
            :aspect performance)
        :ARG2 (s11ab / 表明-01
            :ARG0 (s11ac / 这)
            :ARG1 (s11ad / 缓和-01
                :ARG1 (s11ae / 立场
                    :possessor s11y
                    :topic (s11ag / 问题
                        :mod (s11ah / 这个)))
                :quant (s11ai / 一定)
                :aspect process)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12c / person
            :name (s12d / name :op1 "方济各"))
        :ARG1 (s12e / 教宗)
        :temporal (s12f / date-entity :year 2013)
        :aspect performance)
    :op2 (s12g / 试图-01
        :ARG0 s12c
        :mod (s12h / 一直)
        :ARG1 (s12i / 吸引-02
            :ARG0 s12c
            :ARG1 (s12j / 群体
                :mod (s12k / 少数
                    :mod (s12l / 性)))
            :ARG2 (s12m / 进入-01
                :ARG0 s12j
                :ARG1 (s12n / 教会)
                :aspect process)
            :manner (s12o / 改变-01
                :ARG0 s12c
                :ARG1 (s12p / 教义
                    :mod (s12q / 道德)
                    :mod (s12r / 某些))
                :aspect process)
            :aspect endeavor)
        :aspect activity))

# ::snt 13
# sentence level graph:
(s13a / have-example-91
    :ARG2 (s13b / but-91
        :ARG1 (s13c / 教导-01
            :ARG0 (s13d / 教会)
            :ARG2 (s13e / identity-91
                :polarity -
                :ARG1 (s13f / and
                    :op1 (s13g / 同性恋者)
                    :op2 (s13h / 吸引
                        :mod (s13i / 同性)))
                :ARG2 (s13j / 罪)
                :aspect state)
            :aspect habitual)
        :ARG2 (s13k / identity-91
            :ARG1 (s13l / 性行为
                :mod (s13m / 同性))
            :ARG2 s13j
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1c)
               (s1c :overlap s1d)
               (s1b :overlap s1g)
               (s1g :overlap s1i)
               (s1i :overlap s1q)
               (s1i :overlap s1k)
               (document-creation-time :before s2b)
               (s2b :overlap s2d)
               (s2b :overlap s2j)
               (s2b :overlap s2r)
               (s2j :overlap s2o)
               (document-creation-time :before s3b)
               (s3b :overlap s3c)
               (s3c :overlap s3d)
               (s3b :overlap s3k)
               (document-creation-time :before s4a)
               (s4a :overlap s4c)
               (s4c :overlap s4d)
               (s4a :overlap s4j)
               (s4a :overlap s4r)
               (s4r :overlap s4u)
               (document-creation-time :before s5i)
               (s5i :contained s5b)
               (s5b :before s5e)
               (s5b :overlap s5k)
               (s5k :overlap s5l)
               (s5k :overlap s5q)
               (s5q :overlap s5c1)
               (s5q :overlap s5t)
               (s5t :overlap s5v)
               (s5v :overlap s5w)
               (s5v :overlap s5y)
               (document-creation-time :before s6b)
               (document-creation-time :before s6q)
               (s6b :overlap s6e)
               (s6e :overlap s6i)
               (s6e :overlap s6m)
               (s6q :overlap s6t)
               (document-creation-time :before s7a)
               (s7a :overlap s7d)
               (document-creation-time :before s8a)
               (s8a :overlap s8m)
               (document-creation-time :overlap s9a)
               (s9a :overlap s9c)
               (s9a :after s9e)
               (document-creation-time :before s10d)
               (s10d :contained s10a)
               (s10a :overlap s10e)
               (s10e :overlap s10i)
               (present-reference :overlap s11c)
               (s11c :overlap s11d)
               (s11c :overlap s11l)
               (s11c :overlap s11o)
               (s11o :overlap s11q)
               (s11q :overlap s11u)
               (document-creation-time :overlap s11x)
               (s11x :overlap s11ab)
               (s11ab :overlap s11ad)
               (document-creation-time :before s12f)
               (s12f :contained s12b)
               (document-creation-time :overlap s12g)
               (s12g :overlap s12i)
               (s12i :overlap s12m)
               (s12i :overlap s12o)
               (present-reference :overlap s13c)
               (s13c :overlap s13e)
               (present-reference :overlap s13k))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :neutral-affirmative s1c)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g)
            (author :full-negative s1i)
            (author :full-affirmative s1q)
            (author :full-affirmative s1k)
            (author :full-affirmative s2b)
            (author :full-affirmative s2d)
            (author :full-negative s2j)
            (author :full-negative s2r)
            (author :full-affirmative s2o)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s3d)
            (author :full-affirmative s3k)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s4c)
            (author :neutral-affirmative s4d)
            (author :full-negative s4j)
            (author :full-negative s4r)
            (author :full-affirmative s4u)
            (author :full-affirmative s5b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5k)
            (author :full-affirmative s5l)
            (author :full-negative s5q)
            (author :full-negative s5c1)
            (author :full-affirmative s5t)
            (author :neutral-affirmative s5v)
            (author :neutral-affirmative s5w)
            (author :neutral-affirmative s5y)
            (author :full-affirmative s6b)
            (author :full-affirmative s6e)
            (author :full-affirmative s6i)
            (author :full-affirmative s6m)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-affirmative s7a)
            (author :full-affirmative s7d)
            (author :full-affirmative s8a)
            (author :full-affirmative s8m)
            (author :full-negative s9a)
            (author :full-affirmative s9c)
            (author :full-affirmative s9e)
            (author :full-affirmative s10a)
            (author :full-negative s10e)
            (author :full-negative s10i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11d)
            (author :full-affirmative s11l)
            (author :full-affirmative s11o)
            (author :full-affirmative s11q)
            (author :full-affirmative s11u)
            (author :full-negative s11x)
            (author :full-affirmative s11ab)
            (author :full-affirmative s11ad)
            (author :full-affirmative s12b)
            (author :full-affirmative s12g)
            (author :full-affirmative s12i)
            (author :full-affirmative s12m)
            (author :full-affirmative s12o)
            (author :full-affirmative s13c)
            (author :full-negative s13e)
            (author :full-affirmative s13k))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12c)
            (s4p :same-entity s5f)
            (s5f :same-entity s6c)
            (s6c :same-entity s7b)
            (s7b :same-entity s10b)
            (s5c :same-entity s6r)
            (s6r :same-entity s8n)
            (s8n :same-entity s9m)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s4s :same-entity s6u)
            (s6u :same-entity s10f)
            (s1e :same-entity s3e)
            (s3e :same-entity s4e)
            (s1c :same-event s3d)
            (s3d :same-event s4d)
            (s4d :same-event s4k)
            (s2o :same-event s4u)
            (s1u :same-entity s5x)
            (s5x :same-entity s6j)
            (s6j :same-entity s10j)
            (s11k :same-entity s11y)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1r / have-org-role-92
                :ARG2 (s1o / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1c / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1d / 结合-02
                :ARG1 (s1e / 伴侣
                    :mod (s1f / 同性)))
            :aspect process)
        :aspect performance)
    :op2 (s1g / 认为-01
        :ARG0 s1p
        :ARG1 (s1h / 受到-01
            :ARG1 (s1i / 考究
                :mod (s1k / 道德))
            :polarity -
            :temporal (s1l / 时
                :op1 (s1m / 获得-01
                    :ARG1 (s1q / and
                        :op1 (s1u / 恩典)
                        :op2 (s1v / 慈爱))
                    :ARG2 (s1w / 上帝)
                    :aspect state))
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / but-91
    :ARG2 (s2b / 重申-01
        :ARG0 (s2p / person
            :name (s2n / name :op1 "方济各"))
        :ARG1 (s2c / and
            :op1 (s2d / identity-91
                :ARG1 (s2e / 婚姻)
                :ARG2 (s2f / 之间
                    :op1 (s2g / and
                        :op1 (s2h / 男 :quant 1)
                        :op2 (s2i / 女 :quant 1)))
                :mod (s2j / 只)
                :aspect state)
            :op2 (s2k / 进行-01
                :ARG1 (s2l / 仪式
                    :mod (s2m / 祝福))
                :polarity -
                :temporal (s2o / 同时
                    :op1 (s2q / 结合
                        :mod (s2r / 民事)))
                :aspect process)
            :op3 (s2s / 出现-01
                :ARG1 (s2t / and
                    :op1 (s2u / 服饰
                        :mod (s2w / 婚礼))
                    :op2 (s2v / 手势
                        :mod s2w))
                :polarity -
                :mod (s2y / 亦)
                :aspect process))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3r / have-org-role-92
            :ARG3 (s3j / 教宗)))
    :ARG1 (s3b / and
        :op1 (s3c / 允许-01
            :ARG1 (s3d / 神父)
            :ARG2 (s3e / 祝福-01
                :ARG0 s3d
                :ARG1 (s3f / 伴侣
                    :mod (s3g / 同性))
                :condition (s3h / 情况
                    :quant (s3i / 某些))
                :aspect habitual)
            :aspect process)
        :op2 (s3k / have-91
            :ARG1 (s3l / 这)
            :ARG2 (s3m / 意义
                :mod (s3o / 重要))
            :affectee (s3q / 社区
                :mod (s3s / 同性恋)
                :part-of (s3t / organization
                    :name (s3u / name :op1 "罗马" :op2 "天主教会")))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4b / country
        :name (s4z / name :op1 "梵蒂冈"))
    :ARG1 (s4c / but-91
        :ARG1 (s4d / 允许-01
            :ARG1 (s4e / 神父)
            :ARG2 (s4f / 祝福-01
                :ARG0 s4e
                :ARG1 (s4g / and
                    :op1 (s4h / 伴侣
                        :mod (s4i / 同性))
                    :op2 (s4j / 伴侣
                        :mod (s4k / 传统
                            :polarity -)))
                :condition (s4w / 情况
                    :quant (s4x / 某些))
                :aspect habitual)
            :aspect process)
        :ARG2 (s4l / and
            :op1 (s4m / 成为-01
                :ARG0 (s4n / 这)
                :ARG1 (s4o / 一部分
                    :part-of (s4p / 仪式
                        :mod (s4y / 正式)
                        :mod (s4v / 教堂)))
                :polarity -
                :aspect state)
            :op2 (s4q / 联系-01
                :ARG0 s4n
                :ARG1 (s4r / or
                    :op1 (s4s / 结合
                        :mod (s4t / 民事))
                    :op2 (s4u / 婚礼))
                :polarity -
                :mod (s4aa / 也)
                :aspect state)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5w / have-org-role-92
                :ARG3 (s5x / 教宗)))
        :ARG1 (s5c / 文件
            :quant 1
            :unit (s5e / 份)
            :ARG1-of (s5f / 发布-01
                :ARG0 (s5g / country
                    :name (s5gn / name :op1 "梵蒂冈"))))
        :temporal (s5d / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5h / 宣布-01
        :ARG0 s5c
        :ARG1 (s5i / 变化
            :mod (s5i2 / 这)
            :quant 1)
        :aspect performance)
    :op3 (s5j / or
        :op1 (s5k / 阻止-02
            :ARG0 (s5l / 人们)
            :ARG1 (s5m / 教会)
            :ARG2 (s5o / 接触-01
                :ARG0 (s5q / and
                    :op1 s5m
                    :op2 (s5r / 人
                        :ARG0-of (s5s / 寻求-01
                            :ARG1 (s5t / 帮助
                                :possessor (s5u / 上帝))
                            :manner (s5v / 祝福
                                :mod (s5y / 简单))
                            :condition (s5z / 情况
                                :mod (s5z2 / 各种))
                            :aspect process)))
                :aspect process)
            :polarity -)
        :op2 (s5k2 / 禁止-01
            :ARG0 s5l
            :ARG1 s5o
            :polarity -)
        :quote s5h))

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6c / country
            :name (s6cn / name :op1 "梵蒂冈"))
        :ARG1 (s6d / 成为-01
            :ARG0 (s6e / 这)
            :ARG1 (s6f / 标志
                :topic (s6g / and
                    :op1 (s6h / 欢迎-01
                        :ARG0 (s6i / 上帝)
                        :ARG1 (s6j / 人
                            :quant (s6k / 所有)))
                    :op2 (s6l / 接纳-01
                        :ARG0 (s6m / 天主)
                        :ARG1 s6j)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6n / 指出-01
        :ARG0 (s6o / 文件
            :mod (s6p / 该))
        :ARG1 (s6q / 决定-01
            :ARG0 (s6r / 神父)
            :manner (s6s / 基础
                :mod (s6t / 逐案))
            :aspect process)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7b / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7c / 视-02
        :ARG0 s7b
        :ARG1 (s7d / 婚姻)
        :ARG2 (s7e / 之间
            :op1 (s7f / and
                :op1 (s7g / 男 :quant 1)
                :op2 (s7h / 女 :quant 1)))
        :mod (s7i / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / person
                :name (s8m / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández")))
        :ARG1-of (s8r / have-org-role-92
            :ARG2 (s8o / organization
                :name (s8t / name :op1 "教义" :op2 "部"))
            :ARG3 (s8u / 部长))
        :ARG1-of (s8v / have-org-role-92
            :ARG3 (s8w / 总主教)))
    :ARG1 (s8x / 坚定-01
        :ARG1 (s8y / 声明
            :mod (s8z / 新))
        :mod (s8aa / 仍然)
        :topic (s8b / 教义
            :mod (s8d / 传统)
            :topic (s8e / 婚姻)
            :possessor (s8c / 教会))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :ARG1 (s9p / 人
        :ARG0-of (s9b / 接受-01
            :ARG1 (s9c / 祝福)
            :aspect state)
        :quant (s9d / 那些))
    :ARG2 (s9e / 达到-01
        :ARG0 s9p
        :ARG1 (s9f / and
            :op1 (s9g / 完美
                :mod (s9h / 道德))
            :op2 (s9i / 分析
                :mod (s9j / 彻底)
                :mod s9h))
        :aspect process)
    :polarity -
    :temporal (s9m / 事先)
    :ARG1-of (s9k / have-source-91
        :ARG2 (s9l / 声明
            :quant (s9n / 这)
            :unit (s9o / 份)))
    :aspect process)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / country
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10c / have-cause-91
        :ARG1 (s10e / 祝福-01
            :ARG0 (s10f / 神父)
            :ARG1 (s10g / 婚姻
                :mod (s10k / 同性))
            :polarity -
            :aspect process)
        :ARG2 (s10h / 祝福-01
            :ARG0 (s10i / 上帝)
            :ARG1 (s10j / 罪恶)
            :polarity -
            :aspect process))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :snt1 (s11b / and
        :op1 (s11c / identity-91
            :ARG1 (s11d / 祝福-01
                :aspect habitual)
            :ARG2 (s11e / 仪式
                :mod (s11f / 礼拜)
                :quant 1
                :unit (s11g / 种)
                :mod (s11h / or
                    :op1 (s11i / 祈祷)
                    :op2 (s11j / 祈求)))
            :place (s11k / 天主教堂)
            :frequency (s11l / 通常)
            :aspect state)
        :op2 (s11m / 执行-01
            :ARG0 (s11n / 神父)
            :ARG1 s11d
            :aspect habitual)
        :op3 (s11o / 请求-01
            :ARG0 s11n
            :ARG1 (s11p / 上帝)
            :ARG2 (s11q / 表示-01
                :ARG0 s11p
                :ARG1 (s11r / 仁慈)
                :ARG2 (s11s / or
                    :op1 (s11t / 人
                        :ARG1-of (s11u / 祝福-01))
                    :op2 (s11v / 人民)))
            :aspect habitual))
    :snt2 (s11w / but-91
        :ARG1 (s11x / 改变-01
            :ARG0 (s11y / 天主教堂)
            :ARG1 (s11z / 立场
                :mod (s11aa / 基本)
                :possessor s11y)
            :polarity -
            :aspect state)
        :ARG2 (s11ab / 表明-01
            :ARG0 (s11ac / 这)
            :ARG1 (s11ad / 缓和-01
                :ARG1 (s11ae / 立场
                    :possessor (s11af / 天主教堂)
                    :topic (s11ag / 问题
                        :mod (s11ah / 这个)))
                :quant (s11ai / 一定)
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12c / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12e / 试图-01
        :ARG0 s12p
        :ARG1 (s12f / 吸引-02
            :ARG0 s12p
            :ARG1 (s12g / 群体
                :mod (s12h / 少数)
                :mod (s12i / 性))
            :ARG2 (s12j / 进入-01
                :ARG1 s12g
                :ARG2 (s12k / 教会))
            :manner (s12l / 改变-01
                :ARG0 s12p
                :ARG1 (s12m / 教义
                    :mod (s12o / 道德)
                    :mod (s12q / 某些))
                :aspect process)
            :aspect process)
        :mod (s12r / 一直)
        :aspect activity))

# ::snt 13
# sentence level graph:
(s13a / have-example-91
    :ARG2 (s13b / but-91
        :ARG1 (s13c / 教导-01
            :ARG0 (s13d / 教会)
            :ARG1 (s13e / and
                :op1 (s13f / 同性恋者)
                :op2 (s13g / 吸引
                    :mod (s13h / 同性)))
            :ARG2 (s13i / identity-91
                :ARG1 s13e
                :ARG2 (s13j / 罪)
                :polarity -
                :aspect state)
            :aspect habitual)
        :ARG2 (s13k / identity-91
            :ARG1 (s13l / 性行为
                :mod (s13m / 同性))
            :ARG2 s13j
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1g)
               (s1b :after s1c)
               (s1g :overlap s1m)
               (document-creation-time :before s2b)
               (s2b :overlap s2d)
               (s2b :overlap s2k)
               (s2b :overlap s2s)
               (document-creation-time :before s3a)
               (s3a :after s3c)
               (s3c :after s3e)
               (s3a :overlap s3k)
               (document-creation-time :before s4a)
               (s4a :overlap s4d)
               (s4d :after s4f)
               (s4a :overlap s4m)
               (s4a :overlap s4q)
               (document-creation-time :before s5d)
               (s5d :contained s5b)
               (s5b :after s5h)
               (s5h :overlap s5k)
               (s5h :overlap s5k2)
               (s5k :overlap s5o)
               (s5o :overlap s5s)
               (document-creation-time :before s6b)
               (s6b :overlap s6d)
               (document-creation-time :before s6n)
               (s6n :depends-on s6q)
               (document-creation-time :before s7a)
               (s7a :overlap s7c)
               (document-creation-time :before s8a)
               (s8a :overlap s8x)
               (document-creation-time :overlap s9a)
               (s9a :after s9e)
               (s9a :overlap s9b)
               (document-creation-time :before s10d)
               (s10d :contained s10a)
               (s10a :overlap s10c)
               (s10c :overlap s10e)
               (s10c :overlap s10h)
               (present-reference :overlap s11c)
               (present-reference :overlap s11m)
               (present-reference :overlap s11o)
               (s11o :after s11q)
               (document-creation-time :overlap s11x)
               (document-creation-time :overlap s11ab)
               (s11ab :overlap s11ad)
               (document-creation-time :before s12d)
               (s12d :contained s12b)
               (document-creation-time :overlap s12e)
               (s12e :overlap s12f)
               (s12f :overlap s12l)
               (s12f :after s12j)
               (present-reference :overlap s13c)
               (s13c :overlap s13i)
               (present-reference :overlap s13k))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :neutral-affirmative s1c)
            (author :full-affirmative s1g)
            (author :full-negative s1h)
            (author :full-affirmative s1m)
            (author :full-affirmative s2b)
            (author :full-affirmative s2d)
            (author :full-negative s2k)
            (author :full-negative s2s)
            (author :full-affirmative s3a)
            (author :full-affirmative s3c)
            (author :neutral-affirmative s3e)
            (author :full-affirmative s3k)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s4d)
            (author :neutral-affirmative s4f)
            (author :full-negative s4m)
            (author :full-negative s4q)
            (author :full-affirmative s5b)
            (author :full-affirmative s5h)
            (author :full-negative s5k)
            (author :full-negative s5k2)
            (author :full-negative s5o)
            (author :neutral-affirmative s5s)
            (author :full-affirmative s6b)
            (author :full-affirmative s6d)
            (author :full-affirmative s6n)
            (author :full-affirmative s6q)
            (author :full-affirmative s7a)
            (author :full-affirmative s7c)
            (author :full-affirmative s8a)
            (author :full-affirmative s8x)
            (author :full-negative s9a)
            (author :full-negative s9e)
            (author :full-affirmative s9b)
            (author :full-affirmative s10a)
            (author :full-negative s10e)
            (author :full-negative s10h)
            (author :full-affirmative s11c)
            (author :full-affirmative s11m)
            (author :full-affirmative s11o)
            (author :full-affirmative s11q)
            (author :full-negative s11x)
            (author :full-affirmative s11ab)
            (author :full-affirmative s11ad)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12f)
            (author :full-affirmative s12j)
            (author :full-affirmative s12l)
            (author :full-affirmative s13c)
            (author :full-negative s13i)
            (author :full-affirmative s13k))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4b :same-entity s5g)
            (s5g :same-entity s6c)
            (s6c :same-entity s7b)
            (s7b :same-entity s10b)
            (s5c :same-entity s6o)
            (s6o :same-entity s9l)
            (s1s :same-entity s3d)
            (s3d :same-entity s4e)
            (s4e :same-entity s6r)
            (s6r :same-entity s10f)
            (s1w :same-entity s6i)
            (s6i :same-entity s10i)
            (s1c :same-event s3e)
            (s3e :same-event s4f)
            (s5m :same-entity s8c)
            (s8c :same-entity s13d)))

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
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 结合-01 :ARG1 伴侣; 受到-01 :ARG1 考究; 考究; 考究 :topic 道德; 受到-01 :temporal 获得-01; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16 ... (1 more)
  you have, the gold does not: have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 结合-01 :ARG0 伴侣; 结合-01 :aspect state; 受到-01 :ARG1 考究-00; 考究-00; 考究-00 :mod 道德; 考究-00 :aspect state; 受到-01 :temporal 时; 时; 时 :op1 获得-01 ... (3 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻; exist-91 :mod 只能; 只能; exist-91 :aspect state; contrast-91 :ARG2 and ... (9 more)
  you have, the gold does not: 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :aspect state; and :op2 进行-01; 进行-01 :ARG1 仪式; 同时 :op1 结合-01; 结合-01; 结合-01 :mod 民事; 结合-01 :aspect state ... (5 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马; 允许-01 :aspect state
  you have, the gold does not: and; and :op1 宣布-01; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 教宗; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :aspect process; 允许-01 :aspect process; and :op2 具有-01; 具有-01 :ARG0 这; 这; organization :part 社区; organization ... (4 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :ARG1 and; and :op1 伴侣; 伴侣 :mod 同性; and :op2 伴侣; 伴侣; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :aspect habitual ... (17 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :ARG1 伴侣; 伴侣 :mod and; and :op1 同性; and :op2 传统; 传统 :polarity -; 祝福-01 :aspect process; 允许-01 :aspect process; but-91 :ARG2 and; and :op1 成为-01 ... (21 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG1 and; and; and :op1 变化; 变化; 变化 :mod 这 ... (28 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 教宗; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG1 变化-01; 变化-01; 变化-01 :mod 这; 变化-01 :aspect performance ... (14 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 标志 :mod and; 表示-01 :aspect state; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 标志 :topic and; 欢迎-01 :aspect process; 人; 人 :quant 所有; 所有; 接纳-01 :aspect process; 表示-01 :aspect performance; 决定-01 :manner 基础; 决定-01 :aspect process; 指出-01 :aspect performance
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教; name :op1 víctor; víctor; name :op2 manuel; manuel ... (3 more)
  you have, the gold does not: have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 organization; name :op1 "教义"; name :op2 "部"; have-org-role-92 :ARG3 部长; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 总主教; 总主教; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; 教义 :possessor 教会 ... (1 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德; 道德; 分析 :mod 彻底; implicit-predicate :aspect performance ... (2 more)
  you have, the gold does not: 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析-01; 分析-01; 分析-01 :mod 道德; 分析-01 :mod 彻底; have-source-91 :ARG1 要求-02; have-source-91; have-source-91 :ARG2 声明; 要求-02 :aspect process
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :aspect performance; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 祝福-01 :aspect process; 祝福-01 :aspect process; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; and :snt2 but-91 ... (16 more)
  you have, the gold does not: and :op1 and; identity-91 :ARG1 祝福-01; 祝福-01 :aspect habitual; 仪式 :quant 1; 仪式 :unit 种; 种; identity-91 :place 天主教堂; 天主教堂; 执行-01 :ARG1 祝福-01; 执行-01 :frequency 通常; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01 ... (15 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 改变-01 :aspect performance; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :temporal date-entity; 试图-01 :mod 一直; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 少数 :mod 性; 吸引-02 :ARG2 进入-01; 进入-01 :aspect process; 吸引-02 :manner 改变-01; 改变-01 :ARG0 person; 改变-01 :aspect process; 吸引-02 :aspect endeavor ... (1 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; and :op1 者; 者; 者 :mod 同性恋; 同性恋; contrast-91 :ARG2 identity-91; 罪; 教导-01 :aspect state
  you have, the gold does not: have-example-91 :ARG2 but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG2 identity-91; and :op1 同性恋者; 同性恋者; 教导-01 :aspect habitual; but-91 :ARG2 identity-91
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (祝福-01(s1) :overlap 结合-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (受到-01(s1) :overlap 考究-00(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-affirmative 考究-00(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (进行-01(s2) :overlap 结合-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (author :full-affirmative 结合-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)) ... (138 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; 考究 :topic 道德; 受到-01 :temporal 获得-01; 上帝 :possessor 恩典; s1x16 :possessor 慈爱 ... (2 more)
  you have, the gold does not: have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 祝福-01 :ARG1 结合-02; 结合-02; 结合-02 :ARG1 伴侣; 祝福-01 :aspect process; 考究 :mod 道德; 受到-01 :temporal 时; 时; 时 :op1 获得-01; 获得-01 :ARG2 上帝 ... (1 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :ARG2 婚姻; exist-91 :mod 只能; 只能; exist-91 :aspect state; contrast-91 :ARG2 and ... (7 more)
  you have, the gold does not: 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :aspect state; and :op2 进行-01; 进行-01 :ARG1 仪式; 同时 :op1 结合; 进行-01 :aspect process ... (4 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 宣布-01 :ARG1 允许-01; 允许-01 :ARG1 祝福-01; 情况 :mod 某些; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01; 具有-01 :ARG1 意义; 具有-01 :aspect state; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会 ... (3 more)
  you have, the gold does not: have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 教宗; 宣布-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 情况 :quant 某些; 祝福-01 :aspect habitual; 允许-01 :aspect process; and :op2 have-91; have-91; have-91 :ARG1 这 ... (10 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 情况 :mod 某些; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG1 部分; 部分 ... (14 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 情况 :quant 某些; 允许-01 :aspect process; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 这; 这; 成为-01 :ARG1 一部分 ... (19 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and :op1 变化; and :op3 implicit-predicate; implicit-predicate ... (27 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 教宗; 批准-01 :ARG1 文件; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 文件; 宣布-01 :ARG1 变化; and :op3 or; 接触-01 :ARG0 and; and :op1 教会 ... (13 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 标志 :mod and; 表示-01 :aspect state; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 标志 :topic and; 表示-01 :aspect performance; 决定-01 :manner 基础; 决定-01 :aspect process; 指出-01 :aspect performance
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教; name :op1 víctor; víctor; name :op2 manuel; manuel ... (3 more)
  you have, the gold does not: name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 organization; name :op1 "教义"; name :op2 "部"; have-org-role-92 :ARG3 部长; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG3 总主教; 总主教; 教义 :possessor 教会 ... (1 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :aspect performance; 人 :mod 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :temporal 事先; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 道德; implicit-predicate :aspect performance; 要求-02 :place 声明 ... (3 more)
  you have, the gold does not: 接受-01 :aspect state; 人 :quant 那些; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 达到-01 :aspect process; 要求-02 :temporal 事先; have-source-91 :ARG1 要求-02; have-source-91; have-source-91 :ARG2 声明; 声明 :quant 这; 这 ... (3 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 祝福-01; 祝福-01 :aspect process; have-cause-91 :ARG2 祝福-01; 祝福-01 :aspect process; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝; 改变-01 :ARG0 教堂; 教堂 ... (13 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect habitual; 仪式 :quant 1; 仪式 :unit 种; 种; identity-91 :place 天主教堂; 天主教堂; identity-91 :frequency 通常; 执行-01 :ARG1 祝福-01; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :ARG1 人; 祝福-01; 请求-01 :aspect habitual ... (11 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 进入-01 :ARG0 群体; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 改变-01 :aspect performance; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :temporal date-entity; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 进入-01 :ARG1 群体; 进入-01 :ARG2 教会; 吸引-02 :manner 改变-01; 改变-01 :ARG0 person; 改变-01 :aspect process; 吸引-02 :aspect process; 试图-01 :mod 一直 ... (1 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; and :op1 者; 者; 者 :mod 同性恋; 同性恋; contrast-91 :ARG2 identity-91; 罪; 教导-01 :aspect state
  you have, the gold does not: have-example-91 :ARG2 but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 and; and :op1 同性恋者; 同性恋者; 教导-01 :ARG2 identity-91; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; have-example-91 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (批准-01(s1) :after 祝福-01(s1)); (认为-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :after 允许-01(s3)); (允许-01(s3) :after 祝福-01(s3)); (宣布-01(s3) :overlap have-91(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :neutral-affirmative 祝福-01(s3)); (author :full-affirmative have-91(s3)); (person(s2) :same-entity person(s3)); (神父(s1) :same-entity 神父(s3)); (祝福-01(s1) :same-event 祝福-01(s3)); (document-creation-time :before 表示-01(s4)) ... (109 more)

## Practice document 7 (zh-t0015)

The document, one sentence per line: the sentence number, a tab, its words.

1	随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。
2	面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。
3	随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。
4	面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。
5	部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。
6	有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。
7	冬至 广州 温 3.3 °C 至 12 °C 。
8	广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。
9	面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。
10	教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。
11	强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。
12	广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 宜 提供 学生 热饮 以 避寒 ，
13	宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。
14	专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。
15	而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。
16	教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。
17	泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。
18	专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 袭击-01
        :ARG0 (s1c / 寒潮
            :mod (s1c2 / 罕见)
            :ARG1-of (s1d / 带来-01
                :ARG0 (s1g / 冬至
                    :mod (s1g2 / 当日))
                :aspect performance))
        :ARG1 (s1e / province
            :name (s1e2 / name :op1 "广东"))
        :temporal (s1f / 随着
            :op1 s1d)
        :aspect performance)
    :op2 (s1h / identity-91
        :ARG1 (s1i / 气温
            :place (s1j / city
                :name (s1j2 / name :op1 "广州" :op2 "市")))
        :ARG2 (s1k / temperature-quantity
            :quant 3.3
            :unit (s1l / 度))
        :manner (s1m / 急骤)
        :aspect state)
    :op3 (s1n / 打破-01
        :ARG0 s1h
        :ARG1 (s1o / 纪录
            :temporal (s1p / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 面对-01
        :ARG1 (s2c / 学生
            :ARG0-of (s2d / 返校-01
                :temporal (s2e / 首次)
                :place (s2f / 环境
                    :mod (s2g / 严寒))
                :aspect performance))
        :aspect state)
    :op2 (s2h / 引发-01
        :ARG0 (s2i / 强制-01
            :ARG0 (s2j / 学校
                :quant (s2k / 有))
            :ARG1 (s2l / 学生)
            :ARG2 (s2m / 穿-01
                :ARG0 s2l
                :ARG1 (s2n / 校服)
                :temporal (s2o / 下
                    :op1 (s2p / 寒潮))
                :aspect activity)
            :aspect activity)
        :ARG1 (s2q / 关注-01
            :mod (s2r / 广泛)
            :aspect state)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :ARG0 (s3b / 地
        :example (s3c / and
            :op1 (s3d / province
                :name (s3d2 / name :op1 "广东"))
            :op2 (s3e / city
                :name (s3e2 / name :op1 "广州"))))
    :ARG1 (s3f / 温
        :mod (s3g / 最低)
        :temporal (s3h / 今年))
    :temporal (s3i / 随着
        :op1 (s3j / 带来-01
            :ARG0 (s3k / 积雪)
            :ARG1 (s3l / 寒潮
                :mod (s3m / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 面对-01
        :ARG1 (s4c / 学生
            :ARG0-of (s4d / 返校-01
                :temporal (s4e / 首次)
                :place (s4f / 天气
                    :mod (s4g / 寒冷))
                :aspect performance))
        :aspect state)
    :op2 (s4h / 发出-01
        :ARG0 (s4i / 部门
            :mod (s4j / 教育)
            :place (s4k / 多地))
        :ARG1 (s4l / 提醒-01
            :ARG0 s4i
            :aspect performance)
        :aspect performance)
    :op3 (s4m / 要求-02
        :ARG0 s4i
        :ARG1 (s4n / 学校)
        :ARG2 (s4o / 强迫-01
            :polarity -
            :ARG0 s4n
            :ARG1 s4c
            :ARG2 (s4p / 穿-01
                :ARG0 s4c
                :ARG1 (s4q / 校服)
                :aspect activity)
            :aspect activity)
        :aspect performance)
    :op4 (s4r / 重视-01
        :ARG0 s4i
        :ARG1 (s4s / 安全
            :possessor s4c)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 强制-01
            :polarity -
            :ARG0 (s5d / 小学
                :mod (s5e / 部分))
            :ARG2 (s5f / 校服
                :mod (s5g / 外穿))
            :aspect habitual)
        :op2 (s5h / 提供-01
            :ARG0 (s5i / 校
                :quant (s5j / 有))
            :ARG1 (s5k / 保暖服)
            :aspect habitual))
    :ARG2 (s5l / 投诉-01
        :ARG0 (s5m / 家长
            :mod (s5n / 中学生)
            :quant (s5o / 有))
        :ARG1 (s5p / and
            :op1 (s5q / 强制-01
                :ARG0 (s5r / 初中)
                :ARG1 (s5s / 外套)
                :ARG2 (s5t / 穿-01
                    :ARG0 (s5u / 学生)
                    :ARG1 (s5v / 校服)
                    :aspect activity)
                :aspect habitual)
            :op2 (s5w / 保暖-00
                :mod (s5x / 难)
                :aspect state))
        :mod (s5y / 也)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6b / 学生
        :quant (s6c / 有)
        :ARG0-of (s6d / 发-01
            :ARG1 (s6e / 视频)
            :aspect performance))
    :ARG1 (s6f / and
        :op1 (s6g / 要求-01
            :ARG0 (s6h / 学校)
            :ARG1 (s6i / 着-01
                :ARG1 (s6j / 校服)
                :place (s6k / 外
                    :op1 (s6l / 外套))
                :aspect activity)
            :aspect state)
        :op2 (s6m / 酷似-00
            :ARG0 (s6n / 学生
                :quant (s6o / 许多))
            :ARG1 (s6p / 人
                :mod (s6q / 轮胎))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / identity-91
    :ARG1 (s7b / 温
        :place (s7c / city
            :name (s7d / name :op1 "广州"))
        :temporal (s7e / 冬至))
    :ARG2 (s7f / value-interval
        :op1 (s7g / temperature-quantity
            :quant 3.3
            :unit (s7h / °C))
        :op2 (s7i / temperature-quantity
            :quant 12
            :unit (s7j / °C)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8b / government-organization
        :name (s8c / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8d / 要求-02
        :polarity -
        :manner (s8e / 强制)
        :ARG1 (s8f / 学生)
        :ARG2 (s8g / 穿-01
            :ARG0 s8f
            :ARG1 (s8h / 校服)
            :manner (s8i / 统一)
            :temporal (s8j / 返校-01
                :ARG0 s8f
                :aspect performance)
            :aspect activity)
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 面对-01
        :ARG1 (s9c / 情况
            :mod (s9d / 此))
        :aspect state)
    :op2 (s9e / 回应-01
        :ARG0 (s9f / government-organization
            :name (s9g / name :op1 "广州" :op2 "市" :op3 "教育局"))
        :ARG2 (s9h / and
            :op1 (s9i / 提醒-01
                :ARG0 s9f
                :ARG1 (s9j / 学校)
                :ARG2 (s9k / 重视-01
                    :ARG0 s9j
                    :ARG1 (s9l / 安全)
                    :aspect state)
                :mod (s9m / 已)
                :aspect performance)
            :op2 (s9n / and-but
                :op1 (s9o / 要求-02
                    :polarity -
                    :manner (s9p / 强制)
                    :ARG2 (s9q / 校服)
                    :aspect process)
                :op2 (s9r / 促进-01
                    :ARG0 s9f
                    :ARG1 (s9s / 做好-01
                        :ARG0 (s9t / 学生)
                        :ARG1 (s9u / 防寒保暖)
                        :aspect process)
                    :aspect process)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10b / 专家
        :mod (s10c / 教育))
    :ARG1 (s10d / and
        :op1 (s10e / 壮观-00
            :ARG0 (s10f / 下跌-01
                :ARG0 (s10g / 气温
                    :place (s10h / 地区
                        :mod (s10i / 南方)))
                :ARG1 (s10j / 幅度)
                :aspect performance)
            :temporal (s10k / 今年)
            :aspect state)
        :op2 (s10l / 易-01
            :ARG0 (s10m / 返校生
                :mod (s10n / 首批))
            :ARG1 (s10o / 感冒-01
                :ARG0 s10m
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :snt1 (s11b / 影响-01
        :ARG0 (s11c / 强制-01
            :ARG2 (s11d / 校服)
            :aspect state)
        :ARG1 (s11e / 安全)
        :aspect state)
    :snt2 (s11f / and
        :op1 (s11g / 指引-01
            :ARG0 (s11h / 部门
                :mod (s11i / 教育))
            :ARG1 (s11j / 学校)
            :ARG2 (s11k / 至上-00
                :ARG0 (s11l / 生命)
                :aspect state)
            :aspect performance)
        :op2 (s11m / 着重-01
            :ARG0 s11h
            :ARG1 (s11n / 体验-01
                :ARG0 (s11o / 学生)
                :ARG1 (s11p / 安全)
                :aspect state)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12b / government-organization
        :name (s12c / name :op1 "广州" :op2 "教育局"))
    :ARG1 (s12d / and
        :op1 (s12e / 提醒-01
            :ARG0 s12b
            :ARG1 (s12f / 学校
                :mod (s12g / 各))
            :ARG2 (s12h / and-but
                :op1 (s12i / 提醒-01
                    :ARG0 s12f
                    :ARG1 (s12j / 学生)
                    :ARG2 (s12k / 注意-01
                        :ARG0 s12j
                        :ARG1 (s12l / 保暖-00
                            :aspect state)
                        :aspect process)
                    :aspect process)
                :op2 (s12m / 要求-02
                    :polarity -
                    :manner (s12n / 强制)
                    :ARG1 s12j
                    :ARG2 (s12o / 穿-01
                        :ARG0 s12j
                        :ARG1 (s12p / 校服)
                        :aspect activity)
                    :aspect process))
            :temporal (s12q / 时
                :op1 (s12r / 通知-01
                    :ARG0 s12f
                    :ARG1 (s12s / 返校-01
                        :aspect performance)
                    :aspect process))
            :aspect performance)
        :op2 (s12t / 提供-01
            :ARG0 s12f
            :ARG1 (s12u / 热饮)
            :ARG2 s12j
            :purpose (s12v / 避寒-00
                :aspect performance)
            :mod (s12w / 也)
            :aspect process))
    :temporal (s12x / date-entity :day 22)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02
    :ARG0 (s13b / 学校
        :quant (s13c / 多)
        :unit (s13d / 所)
        :place (s13e / city
            :name (s13f / name :op1 "宁波")))
    :ARG1 (s13g / 穿-01
        :polarity -
        :ARG0 (s13h / 学生)
        :ARG1 (s13i / 校服)
        :purpose (s13j / 上下课)
        :temporal (s13k / 近期)
        :aspect activity)
    :mod (s13l / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / 异常-00
            :ARG0 (s14e / 速度
                :mod (s14f / 降温-00)
                :place (s14g / 地区
                    :mod (s14h / 南方)))
            :temporal (s14i / 今年)
            :aspect state)
        :op2 (s14j / 容易-01
            :ARG0 (s14k / 学生
                :ord (s14l / ordinal-entity :value 1 :unit (s14m / 批))
                :ARG0-of (s14n / 体验-01
                    :ARG1 (s14o / 寒冬)
                    :aspect activity))
            :ARG1 (s14p / 感冒-01
                :ARG0 s14k
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 令-01
    :ARG0 (s15b / 习惯-00
        :ARG0 (s15c / 中学
            :mod (s15d / 部分))
        :ARG1 (s15e / 强制-01
            :ARG2 (s15f / 校服)
            :aspect habitual)
        :temporal (s15g / 过去)
        :aspect state)
    :ARG1 (s15h / 学生)
    :ARG2 (s15i / 保暖-00
        :ARG0 s15h
        :mod (s15j / 难以)
        :place (s15k / 天气
            :mod (s15l / 严寒))
        :aspect state)
    :mod (s15m / 或)
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16b / 部门
        :mod (s16c / 教育))
    :ARG1 (s16d / 学校)
    :ARG2 (s16e / 视-02
        :ARG0 s16d
        :ARG1 (s16f / 安全
            :possessor (s16g / 学生))
        :ARG2 (s16h / 任务
            :mod (s16i / 首要))
        :manner (s16j / 安排-01
            :aspect process)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / government-organization
            :name (s17d / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17e / 通知-01
            :ARG1 (s17f / 禁止-01
                :ARG0 s17c
                :ARG1 (s17g / 强迫-01
                    :ARG0 (s17h / 校方)
                    :ARG1 (s17i / 学生)
                    :ARG2 (s17j / 穿-01
                        :ARG0 s17i
                        :ARG1 (s17k / 校服)
                        :aspect activity)
                    :aspect activity)
                :aspect process)
            :aspect performance)
        :mod (s17l / 也)
        :aspect performance)
    :op2 (s17m / 保障-01
        :ARG0 s17f
        :ARG1 (s17n / 做足-00
            :ARG0 s17i
            :ARG1 (s17o / 防护)
            :manner (s17p / 及时)
            :temporal (s17q / 情况
                :mod (s17r / 经历-01
                    :polarity -
                    :ARG0 s17i
                    :ARG1 (s17s / 寒潮)
                    :temporal (s17t / 久)
                    :aspect state))
            :aspect process)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :ARG0 (s18b / 专家)
    :ARG1 (s18c / or
        :op1 (s18d / 延后-01
            :ARG0 (s18e / 学校)
            :ARG1 (s18f / 日期
                :mod (s18g / 返校-01
                    :aspect performance))
            :manner (s18h / 适度)
            :aspect process)
        :op2 (s18i / 安排-01
            :ARG0 s18e
            :ARG1 (s18j / 返校-01
                :manner (s18k / 分批)
                :aspect process)
            :aspect process)
        :ARG0-of (s18l / 有利于-01
            :ARG1 (s18m / 适应-01
                :ARG0 (s18n / 学生)
                :aspect process)
            :mod (s18o / 均)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1h)
               (s1h :after s1n)
               (document-creation-time :before s2h)
               (document-creation-time :overlap s2d)
               (document-creation-time :before s3a)
               (document-creation-time :before s4h)
               (s4h :after s4m)
               (document-creation-time :before s5l)
               (document-creation-time :before s6a)
               (s6a :depends-on s6f)
               (document-creation-time :overlap s7a)
               (document-creation-time :before s8a)
               (s8a :depends-on s8d)
               (document-creation-time :before s9e)
               (document-creation-time :before s10a)
               (s10a :depends-on s10d)
               (document-creation-time :overlap s11b)
               (document-creation-time :before s11g)
               (document-creation-time :before s12x)
               (s12x :contained s12a)
               (s12a :depends-on s12d)
               (document-creation-time :before s13a)
               (document-creation-time :before s14a)
               (document-creation-time :overlap s15a)
               (document-creation-time :before s16a)
               (document-creation-time :before s17b)
               (s17b :after s17m)
               (document-creation-time :before s18a))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1h)
            (author :full-affirmative s1n)
            (author :full-affirmative s2h)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3a)
            (author :full-affirmative s4h)
            (author :full-affirmative s4m)
            (author :full-negative s4o)
            (author :full-affirmative s4r)
            (author :full-negative s5c)
            (author :full-affirmative s5h)
            (author :full-affirmative s5l)
            (author :full-affirmative s5q)
            (author :partial-negative s5w)
            (author :full-affirmative s6a)
            (author :full-affirmative s6g)
            (author :full-affirmative s6m)
            (author :full-affirmative s7a)
            (author :full-affirmative s8a)
            (author :full-negative s8d)
            (author :full-affirmative s9e)
            (author :full-affirmative s9i)
            (author :full-negative s9o)
            (author :full-affirmative s9r)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :partial-affirmative s10l)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11g)
            (author :full-affirmative s11m)
            (author :full-affirmative s12a)
            (author :full-affirmative s12e)
            (author :full-affirmative s12i)
            (author :full-negative s12m)
            (author :full-affirmative s12t)
            (author :full-affirmative s13a)
            (author :full-negative s13g)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :partial-affirmative s14j)
            (author :neutral-affirmative s15a)
            (author :full-affirmative s15b)
            (author :partial-negative s15i)
            (author :full-affirmative s16a)
            (author :full-affirmative s16e)
            (author :full-affirmative s17b)
            (author :full-affirmative s17f)
            (author :full-affirmative s17m)
            (author :full-affirmative s18a)
            (author :neutral-affirmative s18d)
            (author :neutral-affirmative s18i)
            (author :partial-affirmative s18l))
    :coref ((s1c :same-entity s3l)
            (s8b :same-entity s9f)
            (s9f :same-entity s12b)
            (s4i :same-entity s11h)
            (s11h :same-entity s16b)
            (s10b :same-entity s14b)
            (s14b :same-entity s18b)
            (s10m :same-entity s14k)
            (s15e :same-event s11c)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 下跌-02
        :ARG0 (s1c / 气温
            :place (s1d / city
                :name (s1e / name :op1 "广州" :op2 "市")))
        :ARG1 (s1f / temperature-quantity :quant 3.3 :unit (s1g / 度))
        :mod (s1h / 急骤)
        :temporal (s1i / 随着
            :op1 (s1j / 袭击-01
                :ARG0 (s1k / 寒潮
                    :mod (s1l / 罕见)
                    :ARG1-of (s1m / 带来-01
                        :ARG0 (s1n / 冬至
                            :mod (s1o / 当日))
                        :aspect performance))
                :ARG1 (s1p / province
                    :name (s1q / name :op1 "广东"))
                :aspect performance))
        :aspect performance)
    :op2 (s1r / 打破-01
        :ARG0 s1c
        :ARG1 (s1s / 纪录
            :mod (s1t / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 面对-01
        :ARG1 (s2c / 学生
            :ARG0-of (s2d / 返校-01
                :ord (s2e / 首次)
                :place (s2f / 环境
                    :mod (s2g / 严寒))
                :aspect performance))
        :aspect state)
    :op2 (s2h / 引发-01
        :ARG0 (s2i / 强制-01
            :ARG0 (s2j / 学校
                :quant (s2k / 有))
            :ARG1 (s2l / 学生)
            :ARG2 (s2m / 穿-01
                :ARG0 s2l
                :ARG1 (s2n / 校服)
                :temporal (s2o / 下
                    :op1 (s2p / 寒潮))
                :aspect state)
            :aspect performance)
        :ARG1 (s2q / 关注-01
            :mod (s2r / 广泛)
            :aspect state)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :ARG0 (s3b / 地
        :example (s3c / and
            :op1 (s3d / province
                :name (s3e / name :op1 "广东"))
            :op2 (s3f / city
                :name (s3g / name :op1 "广州"))))
    :ARG1 (s3h / 温
        :ARG1-of (s3i / have-degree-91
            :ARG2 (s3j / 低)
            :ARG3 (s3k / 最))
        :temporal (s3l / 今年))
    :temporal (s3m / 随着
        :op1 (s3n / 带来-01
            :ARG0 (s3o / 积雪)
            :ARG1 (s3p / 寒潮
                :mod (s3q / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 面对-01
        :ARG0 (s4c / 教育部门
            :mod (s4d / 多地))
        :ARG1 (s4e / 学生
            :ARG0-of (s4f / 返校-01
                :ord (s4g / 首次)
                :place (s4h / 天气
                    :mod (s4i / 寒冷))
                :aspect performance))
        :aspect state)
    :op2 (s4j / 发出-01
        :ARG0 s4c
        :ARG1 (s4k / 提醒-01
            :ARG0 s4c
            :ARG2 (s4l / and
                :op1 (s4m / 要求-02
                    :ARG0 s4c
                    :ARG1 (s4n / 学校)
                    :ARG2 (s4o / 强迫-01
                        :polarity -
                        :ARG0 s4n
                        :ARG1 (s4p / 学生)
                        :ARG2 (s4q / 穿-01
                            :ARG0 s4p
                            :ARG1 (s4r / 校服)
                            :aspect process)
                        :aspect process)
                    :aspect performance)
                :op2 (s4s / 重视-01
                    :ARG0 s4n
                    :ARG1 (s4t / 安全
                        :mod s4p)
                    :aspect process))
            :aspect performance)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5b / and
        :op1 (s5c / 强制-01
            :polarity -
            :ARG0 (s5d / 小学
                :quant (s5e / 部分))
            :ARG2 (s5f / 穿-01
                :ARG1 (s5g / 校服)
                :place (s5h / 外)
                :aspect habitual)
            :aspect habitual)
        :op2 (s5i / 提供-01
            :ARG0 (s5j / 校
                :quant (s5k / 有))
            :ARG1 (s5l / 保暖服)
            :aspect habitual))
    :ARG2 (s5m / 投诉-01
        :ARG0 (s5n / 家长
            :mod (s5o / 中学生)
            :quant (s5p / 有))
        :ARG1 (s5q / and
            :op1 (s5r / 强制-01
                :ARG0 (s5s / 初中)
                :ARG2 (s5t / 穿-01
                    :ARG1 (s5u / 校服)
                    :place (s5v / 外套)
                    :aspect habitual)
                :aspect habitual)
            :op2 (s5w / 保暖-00
                :polarity -
                :aspect state))
        :mod (s5x / 也)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 发-00
        :ARG0 (s6c / 学生
            :quant (s6d / 有))
        :ARG1 (s6e / 视频)
        :aspect performance)
    :op2 (s6f / 表示-01
        :ARG0 s6c
        :ARG1 (s6g / and
            :op1 (s6h / 要求-02
                :ARG0 (s6i / 学校)
                :ARG2 (s6j / 着-00
                    :ARG1 (s6k / 外套
                        :mod (s6l / 校服))
                    :place (s6m / 外)
                    :aspect habitual)
                :aspect state)
            :op2 (s6n / 酷似-01
                :ARG0 (s6o / 学生
                    :quant (s6p / 许多))
                :ARG1 (s6q / 人
                    :mod (s6r / 轮胎))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 温
    :place (s7b / city
        :name (s7c / name :op1 "广州"))
    :temporal (s7d / 冬至)
    :ARG1-of (s7e / have-value-91
        :ARG2 (s7f / value-interval
            :op1 (s7g / temperature-quantity :quant 3.3 :unit (s7h / °C))
            :op2 (s7i / temperature-quantity :quant 12 :unit (s7j / °C)))))

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8b / government-organization
        :name (s8c / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8d / 要求-02
        :polarity -
        :mode imperative
        :ARG1 (s8e / 学生)
        :ARG2 (s8f / and
            :op1 (s8g / 穿-01
                :ARG0 s8e
                :ARG1 (s8h / 校服)
                :manner (s8i / 统一)
                :aspect process)
            :op2 (s8j / 返校-01
                :ARG0 s8e
                :aspect process))
        :manner (s8k / 强制)
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 面对-01
        :ARG0 (s9c / government-organization
            :name (s9d / name :op1 "广州" :op2 "市" :op3 "教育局"))
        :ARG1 (s9e / 情况
            :mod (s9f / 此))
        :aspect state)
    :op2 (s9g / 回应-01
        :ARG0 s9c
        :ARG2 (s9h / and
            :op1 (s9i / 提醒-01
                :ARG0 s9c
                :ARG1 (s9j / 学校)
                :ARG2 (s9k / 重视-01
                    :ARG0 s9j
                    :ARG1 (s9l / 安全)
                    :aspect process)
                :mod (s9m / 已)
                :aspect performance)
            :op2 (s9n / and-but
                :op1 (s9o / 要求-01
                    :polarity -
                    :ARG0 s9c
                    :ARG1 (s9p / 校服)
                    :aspect process)
                :op2 (s9q / 促进-01
                    :ARG0 s9c
                    :ARG1 (s9r / 做好-01
                        :ARG0 (s9s / 学生)
                        :ARG1 (s9t / and
                            :op1 (s9u / 防寒)
                            :op2 (s9v / 保暖))
                        :aspect process)
                    :aspect process)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10b / 专家
        :mod (s10c / 教育))
    :ARG1 (s10d / and
        :op1 (s10e / 壮观-00
            :ARG0 (s10f / 下跌-01
                :ARG0 (s10g / 气温
                    :place (s10h / 地区
                        :mod (s10i / 南方)))
                :ARG1 (s10j / 幅度)
                :aspect performance)
            :temporal (s10k / 今年)
            :aspect state)
        :op2 (s10l / 容易-01
            :ARG0 (s10m / 返校生
                :mod (s10n / 首批))
            :ARG1 (s10o / 感冒-01
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :snt1 (s11b / 影响-01
        :ARG0 (s11c / 强制-01
            :ARG2 (s11d / 校服)
            :aspect habitual)
        :ARG1 (s11e / 安全)
        :aspect process)
    :snt2 (s11f / 指引-01
        :ARG0 (s11g / 教育部门)
        :ARG1 (s11h / 学校)
        :ARG2 (s11i / and
            :op1 (s11j / 至上-00
                :ARG0 (s11k / 生命)
                :aspect state)
            :op2 (s11l / 着重-01
                :ARG0 s11h
                :ARG1 (s11m / 体验-01
                    :ARG0 (s11n / 学生)
                    :ARG1 (s11o / 安全)
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12b / government-organization
        :name (s12c / name :op1 "广州" :op2 "教育局"))
    :temporal (s12d / date-entity :day 22)
    :ARG1 (s12e / and
        :op1 (s12f / 提醒-01
            :ARG0 s12b
            :ARG1 (s12g / 学校
                :mod (s12h / 各))
            :ARG2 (s12i / and-but
                :op1 (s12j / 提醒-01
                    :ARG0 s12g
                    :ARG1 (s12k / 学生)
                    :ARG2 (s12l / 注意-01
                        :ARG0 s12k
                        :ARG1 (s12m / 保暖)
                        :aspect process)
                    :temporal (s12n / 时
                        :op1 (s12o / 通知-02
                            :ARG0 s12g
                            :ARG2 (s12p / 返校-01
                                :ARG0 s12k
                                :aspect process)
                            :aspect process))
                    :aspect process)
                :op2 (s12q / 要求-02
                    :polarity -
                    :ARG0 s12g
                    :ARG1 s12k
                    :ARG2 (s12r / 穿-01
                        :ARG0 s12k
                        :ARG1 (s12s / 校服)
                        :aspect process)
                    :manner (s12t / 强制)
                    :aspect process))
            :aspect performance)
        :op2 (s12u / 提供-01
            :ARG0 s12g
            :ARG1 (s12v / 热饮)
            :ARG2 s12k
            :purpose (s12w / 避寒-00
                :aspect performance)
            :mod (s12x / 也)
            :aspect process))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-02
    :ARG0 (s13b / 学校
        :quant 多
        :unit (s13c / 所)
        :place (s13d / city
            :name (s13e / name :op1 "宁波")))
    :mod (s13f / 同样)
    :ARG1 (s13g / 穿-01
        :polarity -
        :ARG0 (s13h / 学生)
        :ARG1 (s13i / 校服)
        :purpose (s13j / 上下课-00
            :aspect habitual)
        :temporal (s13k / 近期)
        :aspect habitual)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / 异常-00
            :ARG0 (s14e / 降温-00
                :place (s14f / 地区
                    :mod (s14g / 南方))
                :ARG1 (s14h / 速度)
                :temporal (s14i / 今年)
                :aspect performance)
            :aspect state)
        :op2 (s14j / 容易-01
            :ARG0 (s14k / 学生
                :ARG0-of (s14l / 体验-01
                    :ARG1 (s14m / 寒冬)
                    :aspect performance)
                :ord (s14n / ordinal-entity :value 1 :unit (s14o / 批)))
            :ARG1 (s14p / 感冒-01
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 令-01
    :ARG0 (s15b / 习惯-01
        :ARG0 (s15c / 中学
            :quant (s15d / 部分))
        :ARG1 (s15e / 强制-01
            :ARG2 (s15f / 校服)
            :aspect habitual)
        :temporal (s15g / 过去)
        :aspect habitual)
    :ARG1 (s15h / 学生)
    :ARG2 (s15i / 保暖-00
        :ARG0 s15h
        :temporal (s15j / 天气
            :mod (s15k / 严寒))
        :mod (s15l / 难以)
        :aspect state)
    :aspect process)

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16b / 教育部门)
    :ARG1 (s16c / 学校)
    :ARG2 (s16d / 视-02
        :ARG0 s16c
        :ARG1 (s16e / 安全
            :mod (s16f / 学生))
        :ARG2 (s16g / 任务
            :mod (s16h / 首要))
        :manner (s16i / 安排-01
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / government-organization
            :name (s17d / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17e / 通知)
        :mod (s17f / 也)
        :aspect performance)
    :op2 (s17g / 禁止-01
        :ARG0 s17c
        :ARG1 (s17h / 强迫-01
            :ARG0 (s17i / 校方)
            :ARG1 (s17j / 学生)
            :ARG2 (s17k / 穿-01
                :ARG0 s17j
                :ARG1 (s17l / 校服)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s17m / 保障-01
        :ARG0 s17g
        :ARG1 (s17n / 做足-00
            :ARG0 s17j
            :ARG1 (s17o / 防护)
            :manner (s17p / 及时)
            :temporal (s17q / 情况
                :mod (s17r / 经历-00
                    :polarity -
                    :ARG0 s17j
                    :ARG1 (s17s / 寒潮)
                    :mod (s17t / 久)
                    :aspect state))
            :aspect process)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :ARG0 (s18b / 专家)
    :ARG1 (s18c / 有利于-01
        :ARG0 (s18d / or
            :op1 (s18e / 延后-01
                :ARG0 (s18f / 学校)
                :ARG1 (s18g / 日期
                    :mod (s18h / 返校-01
                        :aspect process))
                :manner (s18i / 适度)
                :aspect process)
            :op2 (s18j / 安排-02
                :ARG0 s18f
                :ARG2 (s18k / 返校-01
                    :manner (s18l / 分批)
                    :aspect process)
                :aspect process))
        :ARG1 (s18m / 适应-01
            :ARG0 (s18n / 学生)
            :aspect process)
        :mod (s18o / 均)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (document-creation-time :before s1j)
               (s1j :overlap s1b)
               (s1b :before s1r)
               (document-creation-time :before s2h)
               (document-creation-time :before s2d)
               (document-creation-time :before s3a)
               (document-creation-time :before s4j)
               (s4j :after s4k)
               (document-creation-time :before s5m)
               (document-creation-time :overlap s5c)
               (document-creation-time :before s6f)
               (document-creation-time :overlap s7a)
               (document-creation-time :before s8a)
               (document-creation-time :before s9g)
               (document-creation-time :before s10a)
               (document-creation-time :overlap s10e)
               (document-creation-time :before s11f)
               (document-creation-time :overlap s11b)
               (document-creation-time :before s12a)
               (s12d :contained s12a)
               (document-creation-time :before s12d)
               (document-creation-time :before s13a)
               (document-creation-time :before s14a)
               (document-creation-time :overlap s14d)
               (document-creation-time :before s15b)
               (document-creation-time :overlap s15a)
               (document-creation-time :before s16a)
               (document-creation-time :before s17b)
               (s17b :overlap s17g)
               (s17g :after s17m)
               (document-creation-time :before s18a))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1r)
            (author :full-affirmative s1j)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s3a)
            (author :full-affirmative s4j)
            (author :full-affirmative s4k)
            (author :full-affirmative s4m)
            (author :full-negative s4o)
            (author :full-negative s5c)
            (author :full-affirmative s5i)
            (author :full-affirmative s5m)
            (author :full-affirmative s6f)
            (author :full-affirmative s6n)
            (author :full-affirmative s7a)
            (author :full-affirmative s8a)
            (author :full-negative s8d)
            (author :full-affirmative s9g)
            (author :full-affirmative s9i)
            (author :full-negative s9o)
            (author :full-affirmative s9q)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10l)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11f)
            (author :full-affirmative s12a)
            (author :full-affirmative s12f)
            (author :full-negative s12q)
            (author :full-affirmative s12u)
            (author :full-affirmative s13a)
            (author :full-negative s13g)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14j)
            (author :neutral-affirmative s15a)
            (author :full-affirmative s15b)
            (author :full-affirmative s16a)
            (author :full-affirmative s17b)
            (author :full-affirmative s17g)
            (author :full-affirmative s17m)
            (author :full-affirmative s18a)
            (author :full-affirmative s18c))
    :coref ((s1k :same-entity s3p)
            (s2c :same-entity s4e)
            (s2l :same-entity s4p)
            (s2n :same-entity s4r)
            (s4r :same-entity s5g)
            (s5g :same-entity s5u)
            (s8b :same-entity s9c)
            (s9c :same-entity s12b)
            (s10b :same-entity s14b)
            (s14b :same-entity s18b)
            (s4c :same-entity s11g)
            (s11g :same-entity s16b)
            (s2j :same-entity s4n)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 急骤-01
    :ARG1 (s1x3 / 气温
        :ARG1-of (s1x4 / 至-02
            :ARG2 (s1x5 / 度
                :quant 3.3
                :cause-of (s1x6 / 打破-01
                    :ARG1 (s1x7 / 纪录
                        :mod (s1x8 / 近年))
                    :aspect performance))
            :aspect state)
        :place (s1c / city
            :name (s1n2 / name
                :op1 "广州市")))
    :aspect performance
    :temporal (s1x2 / 随着
        :op1 (s1x10 / 袭击-01
            :ARG1 (s1x11 / 寒潮
                :ARG1-of (s1x12 / 带来-01
                    :ARG0 (s1x14 / 冬至
                        :temporal (s1x15 / 当日))
                    :aspect performance)
                :mod (s1x16 / 罕见))
            :ARG2 (s1p / province
                :name (s1n / name
                    :op1 "广东"))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x21 / 强制-01
        :ARG0 (s2x4 / 学校
            :quant (s2x2 / 有))
        :ARG1 s2x20
        :ARG2 (s2x8 / 穿-01
            :ARG1 (s2x9 / 校服)
            :aspect state)
        :aspect performance
        :force (s2x7 / 寒潮))
    :op2 (s2x15 / 引发-01
        :ARG1 (s2x10 / 关注-01
            :extent (s2x3 / 广泛)
            :aspect performance)
        :aspect performance)
    :condition (s2x / 面对-01
        :ARG1 (s2x20 / 学生
            :ARG0-of (s2x14 / 返校-01
                :place (s2x17 / 环境
                    :mod (s2x18 / 寒
                        :extent (s2x19 / 严)))
                :aspect performance)
            :unit (s2x12 / 次
                :ord (s2x13 / 首)))
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 迎来-01
    :ARG0 (s3h / have-li-91
        :op1 (s3c / city
            :name (s3n / name
                :op1 "广州")
            :part (s3p / province
                :name (s3n2 / name
                    :op1 "广东"))))
    :ARG1 (s3x2 / 温
        :temporal (s3x4 / 今年)
        :mod (s3x10 / 低
            :degree (s3x11 / 最)))
    :temporal (s3x5 / 随着
        :op1 (s3x6 / 带来-01
            :ARG0 (s3x7 / 积雪)
            :ARG1 (s3x8 / 寒潮
                :source (s3x9 / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 发出-01
    :ARG0 (s4x2 / 部门
        :unit (s4x3 / 地
            :quant (s4x4 / 多))
        :mod (s4x5 / 教育))
    :ARG1 (s4x6 / 提醒)
    :temporal (s4x16 / 面对-01
        :ARG1 (s4x8 / 学生
            :ARG0-of (s4x19 / 返校-01
                :mod (s4x10 / 天气
                    :mod (s4x11 / 寒冷))
                :unit (s4x17 / 次
                    :ord (s4x18 / 首))
                :aspect process))
        :aspect activity)
    :purpose (s4x7 / 要求-02
        :ARG1 (s4x21 / 学校)
        :ARG2 (s4a / and
            :op1 (s4x14 / 强迫-01
                :ARG1 s4x8
                :ARG2 (s4x15 / 穿-01
                    :ARG1 (s4x20 / 校服))
                :polarity -
                :aspect habitual)
            :op2 (s4x12 / 重视-01
                :ARG2 (s4x13 / 安全
                    :possessor s4x8)
                :aspect habitual))
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5x18 / 强制-01
            :ARG0 (s5x4 / 小学
                :mod (s5x5 / 部分))
            :ARG1 (s5x19 / 穿-01
                :ARG1 (s5x2 / 校服))
            :polarity -
            :aspect habitual)
        :op2 (s5x6 / 提供-01
            :ARG0 (s5x7 / 学校
                :quant (s5x21 / 有))
            :ARG1 (s5x / 服
                :mod (s5x3 / 保暖))
            :aspect process))
    :ARG2 (s5x14 / 投诉-01
        :ARG0 (s5x16 / 家长
            :mod (s5x17 / 中学生)
            :quant (s5x20 / 有))
        :ARG1 (s5x9 / 强制-01
            :ARG0 (s5x8 / 初中)
            :ARG1 (s5x10 / 穿-01
                :ARG1 (s5x11 / 外套
                    :ARG0-of (s5x12 / 保暖-01
                        :aspect state
                        :polarity -)
                    :ARG0-of (s5i2 / identity-91
                        :ARG1 (s5x22 / 校服)))
                :aspect process))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x14 / 发-01
    :ARG0 (s6x2 / 学生
        :quant (s6x8 / 有))
    :ARG1 (s6x16 / 视频)
    :purpose (s6x17 / 表示-01
        :ARG1 (s6x9 / 要求-01
            :ARG0 (s6x13 / 学校)
            :ARG1 (s6x / 着-01
                :ARG1 (s6x11 / 外套
                    :mod (s6x12 / 校服))
                :manner (s6x10 / 外)
                :aspect state)
            :cause-of (s6x18 / 酷似-01
                :ARG0 (s6x6 / 学生
                    :quant (s6x7 / 许多))
                :ARG1 (s6x4 / 人
                    :mod (s6x5 / 轮胎))
                :aspect state)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 温
        :place (s7c / city
            :name (s7n / name
                :op1 "广州"))
        :temporal (s7x3 / 冬至))
    :ARG2 (s7r / range-entity
        :op1 (s7d2 / degree-entity
            :unit "°C"
            :value 3.3)
        :op2 (s7d3 / degree-entity
            :unit "°C"
            :value 12))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 强调-01
    :ARG0 (s8x2 / 教育局
        :place (s8x3 / 市
            :name (s8n / name
                :op1 "广州")))
    :ARG1 (s8x4 / 要求-01
        :ARG1 (s8x6 / 穿-01
            :ARG0 (s8x7 / 学生)
            :ARG1 (s8x8 / 校服)
            :mod (s8x5 / 统一)
            :purpose (s8x9 / 返校-01
                :aspect process)
            :aspect state)
        :mod (s8x11 / 强制))
    :aspect performance
    :ARG0 (s8g / government-organization
        :name (s8n2 / name
            :op1 "广州市"
            :op2 "教育局")))

# ::snt 9
# sentence level graph:
(s9x / 回应-01
    :ARG0 (s9x2 / 教育局
        :place (s9c2 / city
            :name (s9n2 / name
                :op1 "广州"
                :op2 "市")))
    :ARG2 (s9x19 / 提醒-01
        :ARG0 s9x2
        :ARG1 (s9x4 / 学校)
        :ARG2 (s9a3 / and
            :op1 (s9x20 / 重视-01
                :ARG0 s9x4
                :ARG1 (s9x22 / 安全)
                :aspect habitual)
            :op2 (s9a4 / and-but
                :op1 (s9x7 / 要求-02
                    :ARG1 (s9x6 / 校服)
                    :aspect habitual
                    :manner (s9x3 / 强制)
                    :polarity -)
                :op2 (s9x8 / 促进-01
                    :ARG0 s9x2
                    :ARG1 (s9x5 / 做好-01
                        :ARG0 (s9x14 / 学生)
                        :ARG1 (s9a2 / and
                            :op1 (s9x13 / 防寒)
                            :op2 (s9x12 / 保暖))
                        :aspect habitual))))
        :mod (s9x10 / 已)
        :aspect performance)
    :condition (s9x16 / 面对-01
        :ARG1 (s9x17 / 情况
            :quant (s9x18 / 此)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 专家
        :mod (s10x3 / 教育))
    :ARG1 (s10x15 / 下跌-01
        :ARG1 (s10x5 / 气温
            :place (s10x7 / 地区
                :direction (s10x8 / 南方))
            :temporal (s10x14 / 今年))
        :ARG2 (s10x9 / 幅度
            :extent (s10x10 / 壮观))
        :aspect performance
        :cause-of (s10x4 / 感冒-01
            :ARG0 (s10x12 / 返校生
                :unit (s10x6 / 批
                    :ord (s10x17 / 首)))
            :ARG0-of (s10x13 / 易-01
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a3 / and
    :op1 (s11o / or
        :op1 (s11x20 / 强制-01
            :ARG1 (s11x / 校服)
            :aspect habitual)
        :op2 (s11x21 / 影响-01
            :ARG1 (s11x23 / 安全)
            :aspect process)
        :mode interrogative)
    :op2 (s11x24 / 指引-01
        :ARG0 (s11x6 / 部门
            :mod (s11x7 / 教育))
        :ARG1 (s11x8 / 学校)
        :ARG2 (s11a2 / and
            :op1 (s11h / have-manner-91
                :ARG1 (s11x19 / 生命-至上)
                :aspect habitual)
            :op2 (s11x15 / 着重-01
                :ARG0 (s11i2 / implicit-argument)
                :ARG2 (s11x16 / 安全
                    :mod (s11x17 / 体验-01
                        :ARG0 (s11x18 / 学生)
                        :aspect process))
                :aspect habitual))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 表示-01
        :ARG0 (s12x2 / 教育局
            :place (s12l / city
                :name (s12n / name
                    :op1 "广州")))
        :ARG1 (s12a1 / and
            :op1 (s12x3 / 提醒-01
                :ARG0 s12x2
                :ARG1 (s12x4 / 学校
                    :quant (s12x5 / 各))
                :ARG2 (s12x8 / 提醒-01
                    :ARG0 s12x2
                    :ARG1 (s12x9 / 学生
                        :ARG0-of (s12x10 / 注意-01
                            :ARG1 (s12x11 / 保暖-01
                                :aspect state)
                            :aspect activity))
                    :temporal (s12x17 / 通知-01
                        :ARG0 s12x4
                        :ARG1 (s12x7 / 返校-01
                            :ARG0 (s12i2 / implicit-argument))
                        :aspect activity)
                    :aspect habitual)
                :aspect performance)
            :op2 (s12x13 / 要求-01
                :ARG0 s12x2
                :ARG1 (s12x14 / 穿-01
                    :ARG0 s12x9
                    :ARG1 (s12x15 / 校服)
                    :aspect state)
                :manner (s12x16 / 强制)
                :polarity -
                :aspect habitual)
            :degree intensifier)
        :temporal (s12d / date-entity
            :day 22)
        :aspect performance)
    :op2 (s12x6 / 宜-01
        :ARG1 (s12x12 / 提供-01
            :ARG0 (s12i3 / implicit-argument)
            :ARG1 (s12x18 / 饮
                :mod (s12x20 / 热))
            :ARG2 (s12x19 / 学生)
            :purpose (s12x22 / 避寒-01
                :ARG0 (s12i4 / implicit-argument)
                :aspect state)
            :aspect habitual)
        :aspect state)
    :degree (s12e / equal))

# ::snt 13
# sentence level graph:
(s13x9 / 呼吁-01
    :ARG0 (s13x / 学校
        :unit (s13x10 / 所)
        :quant (s13x3 / 多)
        :place (s13c / city
            :name (s13n / name
                :op1 "宁波")))
    :ARG1 (s13x4 / 可以-01
        :ARG0 (s13x6 / 必-01
            :ARG1 (s13x7 / 穿-01
                :ARG0 (s13x13 / 学生)
                :ARG1 (s13x11 / 校服)
                :aspect habitual
                :temporal (s13x8 / 上下课
                    :aspect habitual))
            :polarity -)
        :temporal (s13x5 / 近期))
    :mod (s13x20 / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14x / 指出-01
    :ARG0 (s14x2 / 专家)
    :ARG1 (s14x16 / 异常-01
        :ARG1 (s14x4 / 速度
            :mod (s14x5 / 降温-01
                :ARG0 (s14x7 / 地区
                    :mod (s14x8 / 南方))
                :aspect performance))
        :aspect state
        :cause-of (s14x17 / 容易-01
            :ARG0 (s14x9 / 学生
                :unit (s14x11 / 批
                    :ord (s14x12 / 第一))
                :ARG1-of (s14x13 / 体验-01
                    :ARG1 (s14x14 / 寒冬)))
            :ARG1 (s14x10 / 感冒-01
                :aspect state)
            :aspect habitual)
        :temporal (s14x3 / 年
            :quant (s14x6 / 今))))

# ::snt 15
# sentence level graph:
(s15c / or-91
    :op1 (s15x / 习惯-01
        :ARG0 (s15x2 / 中学
            :quant (s15x13 / 部分))
        :ARG1 (s15x4 / 强制-01
            :ARG1 (s15i2 / implicit-predicate
                :ARG1 (s15x3 / 校服))
            :aspect habitual)
        :temporal (s15x6 / 过去)
        :aspect habitual)
    :op2 (s15x7 / 令-01
        :ARG0 s15x2
        :ARG1 (s15x5 / 学生)
        :ARG2 (s15x8 / 保暖-01
            :place (s15x11 / 天气
                :mod (s15x12 / 寒
                    :extent (s15x9 / 严)))
            :polarity -
            :aspect performance)
        :aspect habitual))

# ::snt 16
# sentence level graph:
(s16x / 提醒-01
    :ARG0 (s16x2 / 部门
        :mod (s16x3 / 教育))
    :ARG1 (s16x12 / 安排-01
        :ARG0 (s16x5 / 学校)
        :mod (s16h / have-manner-91
            :op1 (s16i2 / identity-91
                :ARG1 (s16x9 / 安全-01
                    :ARG0-of (s16x13 / 学生)
                    :aspect state)
                :ARG2 (s16x14 / 任务
                    :extent (s16x15 / 首要))
                :aspect state)
            :aspect habitual)
        :aspect activity)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 下达-01
    :ARG0 (s17x2 / 教育局
        :place (s17l / 泉州))
    :ARG1 (s17x3 / 通知
        :content (s17x4 / 禁止-01
            :ARG1 (s17x5 / 强迫-01
                :ARG0 (s17x6 / 校方)
                :ARG1 (s17x7 / 学生
                    :ARG0-of (s17x8 / 穿-01
                        :ARG1 (s17x9 / 校服)
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :mod (s17x10 / 也)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 建议-01
    :ARG0 (s18x2 / 专家)
    :ARG1 (s18a / and
        :op1 (s18x3 / 延后-01
            :ARG0 (s18x7 / 学校)
            :ARG1 (s18x4 / 日期
                :mod (s18x5 / 返校))
            :manner (s18x6 / 适度)
            :aspect performance)
        :op2 (s18x8 / 安排-01
            :ARG0 s18x7
            :ARG1 (s18x9 / 返校
                :mod (s18x10 / 分批))
            :aspect performance))
    :purpose (s18x11 / 适应-01
        :ARG0 (s18x12 / 学生)
        :beneficiary s18x12
        :aspect habitual)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1x :before s1x10)
        (document-creation-time :before s1x)
        (s1x :overlap s1x6)
        (s2x21 :after s2x15)
        (s2x :depends-on s2x14)
        (s2x15 :depends-on s2x10)
        (s1x :depends-on s3x)
        (s3x :overlap s3x6)
        (document-creation-time :before s4x)
        (s4x :after s4x19)
        (s4x :overlap s4x16)
        (s4x7 :after s4x14)
        (s4x7 :after s4x12)
        (s4x14 :after s4x15)
        (s2a :depends-on s5b)
        (s5b :depends-on s5x18)
        (s5x18 :depends-on s5x19)
        (s5b :depends-on s5x6)
        (s5x6 :overlap s5x8)
        (s5x14 :before s5x9)
        (s5x9 :depends-on s5x10)
        (s5x10 :contained s5x12)
        (s2a :depends-on s6x14)
        (s6x14 :depends-on s6x17)
        (s6x14 :before s6x9)
        (s6x9 :depends-on s6x)
        (s6x :depends-on s6x18)
        (s2a :after s8x)
        (s8x :depends-on s8x4)
        (s8x4 :depends-on s8x6)
        (s2a :after s9x)
        (document-creation-time :before s9x)
        (s9x19 :depends-on s9x20)
        (s9x20 :overlap s9a4)
        (s9a4 :depends-on s9x7)
        (s9a4 :depends-on s9x8)
        (s1x :after s10x)
        (s10x :before s10x15)
        (s10x15 :after s10x4)
        (s10x4 :depends-on s10x13)
        (document-creation-time :before s12a)
        (s12x :depends-on s12x13)
        (s12x8 :overlap s12x17)
        (s12x :depends-on s12x3)
        (s12x3 :after s12x8)
        (s12x8 :depends-on s12x10)
        (s12x10 :depends-on s12x11)
        (s12x3 :after s12x17)
        (s12x17 :after s12x7)
        (s12a :overlap s13x9)
        (s13x9 :depends-on s13x4)
        (s13x4 :depends-on s13x6)
        (s13x6 :depends-on s13x7)
        (document-creation-time :before s14x)
        (s14x :overlap s14x16)
        (s14x16 :before s14x5)
        (s14x16 :after s14x17)
        (s14x17 :depends-on s14x10)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x7)
        (s15x7 :depends-on s15x8)
        (document-creation-time :before s16x)
        (s16x :after s16x12)
        (s16x12 :depends-on s16h)
        (document-creation-time :before s17x)
        (s17x :depends-on s17x4)
        (s17x4 :depends-on s17x5)
        (s17x5 :depends-on s17x8)
        (s16x :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :depends-on s18x3)
        (s18x :depends-on s18x8)
        (s18x :after s18x11))
    :modal ((author :full-affirmative s1x6)
        (author :full-affirmative s1x4)
        (root :modal author)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x10)
        (author :full-affirmative s2x15)
        (root :modal author)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x14)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x19)
        (author :full-affirmative s4x16)
        (author :full-negative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x21)
        (author :full-negative s5x18)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (author :full-affirmative s5x12)
        (author :full-affirmative s5x10)
        (author :full-affirmative s5x14)
        (author :full-negative s5x18)
        (root :modal author)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x14)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x18)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x9)
        (root :modal author)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-negative s8x4)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s9x19)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s9x20)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x5)
        (author :full-affirmative s9x20)
        (root :modal author)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x20)
        (author :full-affirmative s11x21)
        (author :full-affirmative s11h)
        (author :full-affirmative s11x17)
        (author :full-affirmative s11x15)
        (author :full-affirmative s11x24)
        (author :full-affirmative s11x24)
        (root :modal author)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x14)
        (author :full-negative s12x13)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x22)
        (author :full-affirmative s12x12)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x6)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (author :full-negative s13x6)
        (root :modal author)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x5)
        (author :full-negative s13x8)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x4)
        (author :full-affirmative s14x17)
        (root :modal author)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x16)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x10)
        (root :modal author)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x7)
        (root :modal author)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16i2)
        (author :full-affirmative s16h)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x8)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x))
    :coref ((s1x :same-entity s3x8)
        (s6x6 :subset-of s6x2)
        (s11x8 :same-entity s11i2)
        (s12x9 :same-entity s12x19)))

### Differences between run 1 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 :op1 袭击-01; 袭击-01 :ARG1 寒潮 ... (2 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 冬至 :mod 当日; 袭击-01 :ARG1 province; 袭击-01 :temporal 随着; 随着 :op1 带来-01; and :op2 identity-91; identity-91; identity-91 :ARG1 气温; name :op1 "广州"; name :op2 "市"; identity-91 :ARG2 temperature-quantity; temperature-quantity ... (8 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and :op1 强制-01; 穿-01 :aspect state; 强制-01 :aspect performance; 强制-01 :force 寒潮; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严; 严; 学生 :unit 次; 次; 次 :ord 首 ... (2 more)
  you have, the gold does not: and :op1 面对-01; 返校-01 :temporal 首次; 首次; 环境 :mod 严寒; 严寒; 面对-01 :aspect state; 引发-01 :ARG0 强制-01; 学生; 穿-01 :ARG0 学生; 穿-01 :temporal 下; 下; 下 :op1 寒潮; 穿-01 :aspect activity; 强制-01 :aspect activity ... (2 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低; 低 :degree 最; 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 province; and :op2 city; 温 :mod 最低; 最低; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity ... (7 more)
  you have, the gold does not: and :op1 面对-01; 返校-01 :temporal 首次; 首次; 返校-01 :place 天气; 返校-01 :aspect performance; 面对-01 :aspect state; and :op2 发出-01; 部门 :place 多地; 多地; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :aspect performance; and :op3 要求-02 ... (10 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 强制-01 :ARG1 穿-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 投诉-01 :ARG1 强制-01; 强制-01 :ARG1 穿-01; 穿-01; 穿-01 :ARG1 外套; 保暖-01 :ARG0 外套 ... (7 more)
  you have, the gold does not: 强制-01 :ARG2 校服; 校服 :mod 外穿; 外穿; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect habitual; 投诉-01 :ARG1 and; and; and :op1 强制-01; 强制-01 :ARG1 外套; 强制-01 :ARG2 穿-01 ... (11 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 着-01 :ARG1 外套; 外套 :mod 校服; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 酷似-01; 酷似-01 :ARG0 学生; 酷似-01 :ARG1 人; 酷似-01 :aspect state; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-01; 着-01 :ARG1 校服; 着-01 :place 外; 外 :op1 外套; 着-01 :aspect activity; 要求-01 :aspect state; and :op2 酷似-00; 酷似-00; 酷似-00 :ARG0 学生; 酷似-00 :ARG1 人; 酷似-00 :aspect state ... (1 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12
  you have, the gold does not: identity-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; name ... (2 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :manner 强制; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 穿-01 :temporal 返校-01; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 穿-01 :aspect activity; 要求-02 :aspect process
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 促进-01 :ARG0 教育局; 做好-01 :ARG1 and ... (7 more)
  you have, the gold does not: and :op1 面对-01; 情况 :mod 此; 面对-01 :aspect state; and :op2 回应-01; 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; 要求-02 :ARG2 校服 ... (6 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 感冒-01 :aspect state
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-00; 壮观-00; 壮观-00 :ARG0 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 壮观-00 :temporal 今年; 壮观-00 :aspect state; and :op2 易-01; 易-01 :ARG0 返校生; 返校生 :mod 首批; 首批 ... (2 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :ARG1 校服; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; and :op2 指引-01; 指引-01 :ARG2 and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上 ... (7 more)
  you have, the gold does not: and :snt1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :ARG2 校服; 强制-01 :aspect state; 影响-01 :aspect state; and :snt2 and; and :op1 指引-01; 指引-01 :ARG2 至上-00; 至上-00; 至上-00 :ARG0 生命; 生命; 至上-00 :aspect state; 着重-01 :ARG0 部门; 着重-01 :ARG1 体验-01 ... (3 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 注意-01 :ARG1 保暖-01; 保暖-01; 保暖-01 :aspect state ... (34 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 提醒-01 :ARG2 and-but; and-but; and-but :op1 提醒-01; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01; 注意-01 :ARG1 保暖-00; 保暖-00; 保暖-00 :aspect state ... (25 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期; 呼吁-01 :mod 同样; 呼吁-01 :aspect performance
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :purpose 上下课; 穿-01 :temporal 近期; 穿-01 :aspect activity; 呼吁-02 :mod 同样; 呼吁-02 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 速度 :mod 降温-01; 降温-01; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 异常-01 :aspect state; 容易-01 :cause 异常-01; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 感冒-01 :aspect state ... (5 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-00; 异常-00; 异常-00 :ARG0 速度; 速度 :mod 降温-00; 降温-00; 速度 :place 地区; 异常-00 :temporal 今年; 今年; 异常-00 :aspect state; and :op2 容易-01; 学生 :ord ordinal-entity; ordinal-entity ... (8 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 习惯-01; 习惯-01 :ARG0 中学; 中学 :quant 部分; 习惯-01 :ARG1 强制-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :temporal 过去; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 令-01 :ARG2 保暖-01 ... (9 more)
  you have, the gold does not: 令-01 :ARG0 习惯-00; 习惯-00; 习惯-00 :ARG0 中学; 中学 :mod 部分; 习惯-00 :ARG1 强制-01; 强制-01 :ARG2 校服; 习惯-00 :temporal 过去; 习惯-00 :aspect state; 令-01 :ARG2 保暖-00; 保暖-00; 保暖-00 :ARG0 学生; 保暖-00 :mod 难以; 难以; 保暖-00 :place 天气 ... (6 more)
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual ... (1 more)
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 视-02; 视-02; 视-02 :ARG0 学校; 视-02 :ARG1 安全; 安全; 安全 :possessor 学生; 视-02 :ARG2 任务; 任务 :mod 首要; 视-02 :manner 安排-01; 安排-01 :aspect process; 视-02 :aspect state
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance; 禁止-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; 下达-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG1 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01; 穿-01 :aspect activity ... (26 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :aspect performance; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect performance; 延后-01 :aspect process; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :manner 分批; 返校-01 :aspect process; 安排-01 :aspect process; 有利于-01 :ARG0 or ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 带来-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 穿-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 返校-01(s4)); (author :full-affirmative 面对-01(s4)) ... (124 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap identity-91(s1)); (identity-91(s1) :after 打破-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 引发-01(s2)); (document-creation-time :overlap 返校-01(s2)); (document-creation-time :before 迎来-01(s3)); (寒潮(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 要求-02(s4)); (document-creation-time :before 投诉-01(s5)); (author :full-affirmative 强制-01(s5)); (author :partial-negative 保暖-00(s5)); (document-creation-time :before 表示-01(s6)); (表示-01(s6) :depends-on and(s6)); (author :full-affirmative 酷似-00(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 强调-01(s8)); (强调-01(s8) :depends-on 要求-02(s8)); (author :full-negative 要求-02(s8)); (author :full-negative 要求-02(s9)); (author :full-affirmative 促进-01(s9)); (government-organization(s8) :same-entity government-organization(s9)); (document-creation-time :before 指出-01(s10)); (指出-01(s10) :depends-on and(s10)); (author :full-affirmative 壮观-00(s10)); (author :partial-affirmative 易-01(s10)); (document-creation-time :overlap 影响-01(s11)); (document-creation-time :before 指引-01(s11)) ... (28 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 袭击-01 :ARG1 寒潮; 冬至 :temporal 当日; 袭击-01 :ARG2 province
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :ARG0 气温; name :op1 "广州"; name :op2 "市"; 下跌-02 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 下跌-02 :mod 急骤; 急骤; 下跌-02 :temporal 随着; 袭击-01 :ARG0 寒潮 ... (5 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and :op1 强制-01; 强制-01 :force 寒潮; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严; 严; 学生 :unit 次; 次; 次 :ord 首; 首; 面对-01 :aspect process
  you have, the gold does not: and :op1 面对-01; 返校-01 :ord 首次; 首次; 环境 :mod 严寒; 严寒; 面对-01 :aspect state; 引发-01 :ARG0 强制-01; 学生; 穿-01 :ARG0 学生; 穿-01 :temporal 下; 下; 下 :op1 寒潮; 关注-01 :mod 广泛; 关注-01 :aspect state
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 province; and :op2 city; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 发出-01 :ARG0 部门; 部门; 部门 :unit 地; 地; 地 :quant 多; 多; 部门 :mod 教育; 教育; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次 ... (11 more)
  you have, the gold does not: and :op1 面对-01; 面对-01 :ARG0 教育部门; 教育部门; 教育部门 :mod 多地; 多地; 返校-01 :ord 首次; 首次; 返校-01 :place 天气; 返校-01 :aspect performance; 面对-01 :aspect state; and :op2 发出-01; 发出-01 :ARG0 教育部门; 发出-01 :ARG1 提醒-01; 提醒-01 ... (16 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 小学 :mod 部分; 强制-01 :ARG1 穿-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 投诉-01 :ARG1 强制-01; 强制-01 :ARG1 穿-01; 穿-01 :ARG1 外套; 保暖-01 :ARG0 外套 ... (7 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 穿-01; 穿-01 :place 外; 外; 穿-01 :aspect habitual; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect habitual; 投诉-01 :ARG1 and; and; and :op1 强制-01 ... (11 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01; 发-01 :ARG0 学生; 发-01 :ARG1 视频; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process ... (2 more)
  you have, the gold does not: and; and :op1 发-00; 发-00; 发-00 :ARG0 学生; 发-00 :ARG1 视频; 发-00 :aspect performance; and :op2 表示-01; 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 学校; 要求-02 :ARG2 着-00 ... (7 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: have-value-91 :ARG1 温; have-value-91; have-value-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 穿-01 :aspect state; 要求-01 :mod 强制; name; name :op1 "广州市" ... (1 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :mode imperative; 要求-02 :ARG1 学生; 要求-02 :ARG2 and; and; and :op1 穿-01; 穿-01 :manner 统一; 穿-01 :aspect process; and :op2 返校-01; 返校-01 :ARG0 学生 ... (2 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual ... (7 more)
  you have, the gold does not: and :op1 面对-01; 面对-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 情况 :mod 此; 面对-01 :aspect state; and :op2 回应-01; 回应-01 :ARG0 government-organization; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG0 government-organization; 提醒-01 :ARG2 重视-01; 重视-01 :aspect process ... (10 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 感冒-01 :ARG0 返校生; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 壮观-00; 壮观-00; 壮观-00 :ARG0 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 壮观-00 :temporal 今年; 壮观-00 :aspect state; and :op2 容易-01; 容易-01; 容易-01 :ARG0 返校生; 返校生 :mod 首批 ... (4 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :ARG1 校服; or :op2 影响-01; or :mode interrogative; and :op2 指引-01; 指引-01 :ARG0 部门; 部门; 部门 :mod 教育; 教育; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上 ... (7 more)
  you have, the gold does not: and :snt1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :ARG2 校服; and :snt2 指引-01; 指引-01 :ARG0 教育部门; 教育部门; and :op1 至上-00; 至上-00; 至上-00 :ARG0 生命; 生命; 至上-00 :aspect state; 着重-01 :ARG0 学校; 着重-01 :ARG1 体验-01; 体验-01 :ARG1 安全 ... (1 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 注意-01 :ARG1 保暖-01; 保暖-01; 保暖-01 :aspect state ... (37 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 提醒-01 :ARG2 and-but; and-but; and-but :op1 提醒-01; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01; 注意-01 :ARG1 保暖; 保暖; 注意-01 :aspect process ... (29 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 多; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期; 呼吁-01 :mod 同样 ... (1 more)
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :mod 同样; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :purpose 上下课-00; 上下课-00; 上下课-00 :aspect habitual; 穿-01 :temporal 近期; 呼吁-02 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 速度 :mod 降温-01; 降温-01; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 异常-01 :aspect state; 容易-01 :cause 异常-01; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 感冒-01 :aspect state ... (5 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-00; 异常-00; 异常-00 :ARG0 降温-00; 降温-00; 降温-00 :place 地区; 降温-00 :ARG1 速度; 降温-00 :temporal 今年; 今年; 降温-00 :aspect performance; 异常-00 :aspect state; and :op2 容易-01; 体验-01 :ARG0 学生 ... (8 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; or-91 :op2 令-01; 令-01 :ARG0 中学; 令-01 :ARG2 保暖-01; 保暖-01; 保暖-01 :place 天气; 天气 :mod 寒; 寒; 寒 :extent 严; 严 ... (3 more)
  you have, the gold does not: 令-01 :ARG0 习惯-01; 强制-01 :ARG2 校服; 令-01 :ARG2 保暖-00; 保暖-00; 保暖-00 :ARG0 学生; 保暖-00 :temporal 天气; 天气 :mod 严寒; 严寒; 保暖-00 :mod 难以; 难以; 保暖-00 :aspect state; 令-01 :aspect process
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG0 部门; 部门; 部门 :mod 教育; 教育; 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state ... (5 more)
  you have, the gold does not: 提醒-01 :ARG0 教育部门; 教育部门; 提醒-01 :ARG1 学校; 提醒-01 :ARG2 视-02; 视-02; 视-02 :ARG0 学校; 视-02 :ARG1 安全; 安全; 安全 :mod 学生; 视-02 :ARG2 任务; 任务 :mod 首要; 视-02 :manner 安排-01; 安排-01 :aspect process; 视-02 :aspect process
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; and :op2 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01; 穿-01 :aspect process; 强迫-01 :aspect process; and :op3 保障-01 ... (22 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :aspect performance; and :op2 安排-01; 安排-01; 安排-01 :ARG0 学校; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01 ... (2 more)
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :ARG0 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect process; 延后-01 :aspect process; or :op2 安排-02; 安排-02; 安排-02 :ARG0 学校; 安排-02 :ARG2 返校-01; 返校-01 ... (8 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 带来-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 穿-01(s2)); (author :full-affirmative 强制-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 返校-01(s4)) ... (126 more)
  you have, the gold does not: (document-creation-time :before 下跌-02(s1)); (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 下跌-02(s1)); (下跌-02(s1) :before 打破-01(s1)); (author :full-affirmative 下跌-02(s1)); (document-creation-time :before 引发-01(s2)); (document-creation-time :before 返校-01(s2)); (document-creation-time :before 迎来-01(s3)); (寒潮(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 提醒-01(s4)); (author :full-affirmative 提醒-01(s4)); (学生(s2) :same-entity 学生(s4)); (学生(s2) :same-entity 学生(s4)); (校服(s2) :same-entity 校服(s4)); (学校(s2) :same-entity 学校(s4)); (document-creation-time :before 投诉-01(s5)); (document-creation-time :overlap 强制-01(s5)); (校服(s4) :same-entity 校服(s5)); (校服(s5) :same-entity 校服(s5)); (document-creation-time :before 表示-01(s6)); (document-creation-time :overlap 温(s7)); (author :full-affirmative 温(s7)); (document-creation-time :before 强调-01(s8)); (author :full-negative 要求-02(s8)); (author :full-negative 要求-01(s9)); (author :full-affirmative 促进-01(s9)); (government-organization(s8) :same-entity government-organization(s9)); (document-creation-time :before 指出-01(s10)) ... (27 more)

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
