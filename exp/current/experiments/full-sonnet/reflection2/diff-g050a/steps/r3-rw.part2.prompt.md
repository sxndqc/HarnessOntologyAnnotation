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

- Look up every predicate in PropBank (zh) before you choose a sense, and do not invent `-00` when a frame exists. Frames that exist include: 废除-01, 执政-01, 同-01, 恪守-01, 达到-01, 引发-01, 考证-01, 查访-01, 上报-01 (ARG2 = the one reported to), 褒扬-01, 关怀-01, 炫耀-01, 附-01, 常用-01, 搭建-01, 推移-01 (ARG0 = 时间), 准备-01/-02, 温书-01, 考查-01, 立-01, 浸-01, 遭到-01, 超过-01, 落下-01, 隔-01, 倾泻-01 (ARG1 = what pours, e.g. 山泥), 邻近-01 (ARG0 = the thing that is near, ARG1 = what it is near to), 位于-01 (ARG0 = the entity, ARG1 = the location), 惨死-01 (ARG0 = who dies), 入读-01 (ARG1 = the school), 考入-01 (ARG1 = the school), 因应-01 (ARG1 = what is responded to), 用于-01, 解放-01 (ARG1 = who is liberated), 平等-01, 倡议-01, 彰显-01 and 存在-01. 开考, 重考, 奏请, 撰 and 染疫 have no frame, so use `-00` with them.
- When a predicate has a frame, use its numbered `:ARGn` roles. Never put `:actor`, `:theme` or `:undergoer` on it. Use participant roles only for `-00` words and for circumstances (`:temporal`, `:place`, `:manner`, `:cause`, ...). If nothing decides between senses, prefer `-01`.
- Do not add arguments the sentence does not express. Write a re-entrant ARG0 or ARG1 only when that participant is overtly the argument of that word in the clause. For example, there is no ARG0 on 恪守 in "要求女性恪守贞节", no ARG0 on 关怀 in "并未对妇女进行关怀", and no ARG0 on 废除 when the subject belongs to "执政后" (国民政府执政后，废除…: the ARG0 goes on 执政 only).
- Event nouns that have a frame become predicates with their arguments: 女性解放 = `解放-01 :ARG1 女性`; 男女平等 = `平等-01` with 男女 as its argument; …倡议 = `倡议-01`. The light verbs 得到 and 进行 stay as predicates with the event as ARG1: 得到法制保证 = `得到-01 :ARG1 (保证 …)`; 进行关怀 = `关怀-01 :ARG1-of (进行-01)`.
- 达不到 / 达不到…效果 = `达到-01 :polarity -`, never `达不到-00`. In general, a V不V / V不到 form is the frame of the verb plus `:polarity -`.
- Stative adjectives used as the predicate of a clause take their PropBank frame, with ARG0 = the thing described. Do not use `have-mod-91` for them. Examples: 雨势很大 = `大-01 :ARG0 雨势`; 程度很低 = `低-01`; 情况严重 = `严重-01`; 数目有限 = `有限-01 :ARG0 数目`; 突然 = `突然-01`; 相关 = `相关-01` (used as `:ARG0-of`).
- Recorded senses and roles:
  - 不同 / 有不同 = `同-01 :polarity -`, with the entity described as ARG0 (not ARG1). 略有 is a `:mod (略有)` on it.
  - "因应 X 而 不同" = `同-01 :reason (因应-01 :ARG1 X)`.
  - "X 区分为 A、B…" = `区分-01 :ARG0 X :ARG1 (牌坊 :mod (and :op1 A :op2 B …))`. 等 (etc.) gets no node.
  - 包括 = `包括-01 :ARG0 whole :ARG1 parts`.
  - 要求 X 做 Y = `要求-02 :ARG1 X :ARG2 Y`.
  - "用于 X 的 Y" (Y used for X): drop 用于 and write `Y :purpose X`. Example: 用于表扬女性守节守孝行为的奖励 = `(奖励 :purpose (表扬-01 :ARG1 (行为 :mod (and :op1 守节 :op2 守孝)) :ARG2 (女性)))`.
  - 水浸 = `浸-01 :ARG2 (水)`; 下暴雨 = `下-05 :ARG0 暴雨`; 降暴雨 = `降-01 :ARG1 暴雨`.
  - "X 遭到冲击" = `遭到-01 :ARG0 X :ARG1 (冲击-01 :ARG1 X)`. The reason (因 …而) goes in `:cause` on 遭到-01.
  - 惨死的寡妇 = `寡妇` with `惨死-01` attached, never `惨死-00 :actor`.
- Concepts follow the token boundaries of the input. One spaced token is one concept: 贞孝 and 节烈 are two `:mod` nodes, 极端 is a `:mod` of 情况, 扶手 is a `:mod` of 电梯. Do not glue tokens together (no 极端情况, 五百年一遇, 几乎所有, 二代, 其中一种). A token already written as one word stays one concept, and is never split into a number or modifier plus a noun:
  - 贞孝节烈, 节孝祠, 下定决心 and 每小时 stay whole;
  - 坏事 is one concept (not 事 `:mod` 坏);
  - 四字 is one concept (not 字 `:quant 4`).
  - Numeral + classifier tokens follow the number rule below: "明清 二代" = `明清 :quant (二) :unit (代)`.
- Every lexical modifier is its own node with a variable. Never write a bare Chinese word as an attribute value (`:degree 非常` and `:mod 仍` are wrong).
  - Degree words (非常, 很, 十分, 更) become `:degree (x / 非常)`.
  - Superlatives use `have-degree-91`: 最高 = `:ARG1-of (h / have-degree-91 :ARG2 (高) :ARG3 (最))`.
- Keep the adverbs and modal words of the sentence as `:mod` nodes: 亦, 仍, 又, 也, 还, 都, 均, 同样, 已经, 只, 相继, 其实, 必须, 才能, 无法, 只能, 不得不, 可, 至少, 并未. 必须 and 无法 are not turned into modal strength.
  - Do not make nodes for the discourse particles 则, 即, 就, or for the auxiliary 会.
  - 亲 (亲撰) and 成功 (成功完成) are `:manner`.
- Conditions:
  - "必须 X 才能 Y" = `Y :condition X :mod (才能)`, with 必须 as a `:mod` on X. Example: 必须得到官方准许才能兴建 = `(兴建-01 :condition (准许-01 :ARG1-of (得到-01 :mod (必须))) :mod (才能))`.
  - "只有 X 才（会） Y" = `(have-condition-91 :ARG1 Y :ARG2 X)`. Do not put 只有 / 才 / 会 as mods.
- 后 / 前 and 直至:
  - "Event 后" (执政后, 建立后) is `:temporal (event :mod (后))`.
  - "Time/noun 前/后" is `(前 :op1 X)`: 元旦前 = `(前 :op1 (festival 元旦))`; 三小时后 = `(后 :op1 (temporal-quantity :quant 3 :unit (小时)))`.
  - "直至 X" is `(直至 :op1 X)`.
  - "在 X 下" (在疫情反复震荡下) is `:temporal X`.
- A time, purpose or 同时 at the start of a sentence that covers all its clauses goes on the top node, not on one clause. Examples: 但不久，… = `(but-91 … :temporal (不久))`; 同时为了缓解压力，A，B = `(and :op1 A :op2 B :temporal (同时) :purpose (缓解-01 …))`; 在清代，… = `:era (清代)` on the root.
- Numbers:
  - Numeral + classifier on a noun: write the numeral word as `:quant` and the classifier as `:unit`. Examples: 一种 = `:quant (一) :unit (种)`; 这座 = `:quant (这) :unit (座)`; 每个 = `:quant (每) :unit (个)`.
  - Counts of people, hours and years are written in digits: 四人 = `人 :quant 4`; 两小时 = `:quant 2 :unit (小时)`; 三小时 = `:quant 3`.
  - 约一百人 = `人 :quant (约 :quant 100)`.
  - 至少 10 座 = `:quant 10 :unit (座) :mod (至少)`. Do not use `at-least`.
  - 为期16小时 = `:duration (temporal-quantity :quant 16 :unit (小时))`.
- Frequency:
  - 二度参加 = `:frequency 2`.
  - "五百年一遇" = `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`.
- Copulas:
  - 是 / 为 between two nominals is `identity-91`. This includes "X 为 Y 的一种" and "…是…其中一种". Do not use `include-91` for these.
  - "如 …" (for example) is `(have-example-91 :ARG1 (implicit-predicate) :ARG2 <event>)`.
  - "常用的字为 'A' 等" lists an example: use `identity-91 :ARG2 (have-example-91 :ARG1 字 :ARG2 (A))`, not `string-entity`.
- Cause:
  - 因为/由于 X，所以 Y (also "由于 X 而 Y") is `(have-cause-91 :ARG1 Y :ARG2 X)` at the top.
  - A causal noun phrase in a copula sentence ("因为…制度而衍生的产物") becomes `identity-91 :ARG2 (产物) :cause (制度 …)`. Add no 衍生-01 node.
  - Causative 让/使 X 痛苦: drop 让. Write `痛苦-01 :ARG0 X :cause (the causing event)`.
- Contrast and sequence:
  - 但 / 但是 / 虽然…但 is `but-91` (`:ARG1` main, `:ARG2` contrastive clause), not `and-but`. A sentence-initial 但 that links back to the previous sentence gives `(but-91 :ARG2 <this clause>)` alone.
  - 而 / 则 contrasting two parallel clauses is `and-contrast`. A 而 that only adds a following step or fact, with no contrast, is plain `and` (牌坊上放上石匾，而石匾上则刻有… = `and`).
  - 然后 / 于是 sequences are `consecutive`.
  - A negated second clause that contrasts with an identity claim ("…其实是工具，并未…关怀") is `and-contrast`.
- A line with two sentences (two 。) gets top `and` with `:snt1` / `:snt2` children, not `multi-sentence`.
- "根据 X 的报道，…" is not a 报道-01 root. Annotate the reported clause as the root and add `:source (报道 :source (newspaper …))`.
- "X 兼 Y" (one person who is both) is one node with head `人`, not the first noun and not `and`. Example: 一位二度参加DSE的考生兼维基人 = `(人 :quant (一) :unit (位) :mod (维基人) :ARG0-of (参加-01 … :frequency 2))`.
- Negated predicates:
  - 无需上班 = `上班-01 :polarity -`.
  - 没有/并未 + V = V `:polarity -`.
  - In the modal list, a negated event gets `full-negative`.
- Modal strength: 可能 (may) gives `neutral-affirmative` to its event, and also to the alternative coordinated with it by 或.
- Named entities:
  - A named human is `individual-person` (廖黄氏, 徐世昌, 黄绶, 陈国基, 卓永兴, 阿耀).
  - 维基新闻 and 厦门晚报 are `newspaper`.
  - 港府 and 政务司 are `government-organization`; 天文台 is `organization`.
  - Typhoons and storms (苏拉, 海葵) are `natural-disaster`; 圣诞 and 元旦 are `festival`.
  - A named facility written as several tokens is one name: 竹篙湾 检疫 中心 = `:name (name :op1 "竹篙湾" :op2 "检疫" :op3 "中心")`. A named drug is `product` (连花清瘟 胶囊).
  - A memorial arch that has a full name (邱良功 母 节孝坊) is `牌坊 :name (name :op1 "邱良功" :op2 "母" :op3 "节孝坊")`.
  - Office: `:ARG1-of (have-org-role-92 :ARG2 org :ARG3 title)`. The holder is ARG1, never ARG0.
  - A chain of place names is one named entity per place, nested with `:part-of`: 台中市大甲区 = `(city-district :name (name :op1 "大甲区") :part-of (city :name (name :op1 "台中市")))`; 福建省厦门市 is written the same way.
- Place modifiers:
  - 中国社会 = `社会 :place (country 中国)`, not `:mod`.
  - 中国各地 = `(各地 :part (country 中国))`.
  - 地区内 / 公园内: write 内 as `:direction (内)` on the place.
- Pronouns (他, 其, 我们, 它) stay as their own nodes, e.g. `(x / 他 :refer-person 3rd :refer-number singular)`, or `person` with `:refer-person` for 我 / 我们. Do not replace them with a re-entrancy to the named antecedent.
- Possession: use `:possessor`, never `:poss`. The gold writes the possessor under the possessed noun as `:possessor-of`, e.g. 女子的自由 = `(自由 :possessor-of (女子))`. "X 社会的糟粕" is `糟粕 :mod (社会 …)`, not a possessor.
- Historical periods modifying a noun or event (古代, 封建, 清代, 封建时代) are written `:era`:
  - 产物 `:era` 古代;
  - 看重-01 `:era (时代 :mod (封建))`;
  - 封建社会 = `社会 :era (封建)`;
  - 清代当局 = `当局 :era (清代)`.
- Date entities:
  - Times go in the form `:time 23h44m`, `05h30m`, `00h15m`. Never write `23:44` or `0:15`: the colon breaks the graph.
  - Weekday and day period stay in Chinese: `:weekday 星期五 :dayperiod 下午`.
  - Write a Republican-era year as given: `民国` with `:year 十三 :month 十一`.
- Aspect:
  - Completed bounded events are `performance`, not `activity`. This includes past building campaigns (大肆兴建) and past showing-off (炫耀).
  - 是 / identity and lasting properties are `state`.
  - Habits (常用, 五百年一遇) are `habitual`.
- Document-level temporal triples:
  - A past event is `(document-creation-time :before X)`. Never use `:after` for the past: it puts X in the future.
  - Generic present facts are `(document-creation-time :overlap X)`.
  - Give every event a temporal parent, preferring DCT for main events. Relate subordinate events to their main event.
- Reported speech:
  - In the modal list, hang events in reported speech directly under `author :full-affirmative` (or `:full-negative`), not under the speech verb.
  - A direct quote (“…”) after 说 / 表示 is attached in the sentence graph as `:quote` on the speech verb, in place of `:ARG1`: `(表示-01 :ARG0 … :ARG2 (newspaper …) :quote (content))`. Never write `:quote` triples in the document-level lists.
- Coreference:
  - Coreference goes only in the document-level `:coref` list. Never write `:subset-of` or `:same-entity` inside a sentence graph.
  - Link a repeated entity (牌坊, 制度, 暴雨, a person) to its first mention.
  - Never link a node to itself, and never link two different kinds of thing (a city with 雨势, 云带 with a storm).

The practice material is given to you in 2 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 3 (zh-t0016)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年 一 遇 ” 。
2	受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。
3	邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 。
4	香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。
5	气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。
6	政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在 暴雨 中 受伤 送院 ， 四人 情况 严重 。
7	天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。
8	一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深圳 开往 多 地 的 列车 要 停驶 。
9	8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。
10	深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。
11	港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多区 水浸 似乎 和 排洪 没有 直接 关系 。
12	港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大幅 提早 应对 。
13	政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， 可 预测 程度 很 低 ， 所以 我们 无法 如 应对 之前 的 台风 苏拉 般 大幅 提早 预告 。”
14	政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排 ， 直至 早上 七时 许 才 另发 指引 指 不 应 要求 必要 人员 外 的 雇员 返回 工作 地点 。 当局 解释 指引 是 “ 补充 资料 ” ， 又 指 机制 行之有效 ， 没有 正面 回应 为何 不 在 启动 极端 情况 时 一并 作出 要求 。
15	使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 都 知道 下 暴雨 ， 所以 没有 必要 用 紧急 短讯 系统 发信 告知 市民 如此 明显 的 情况 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1b / and
        :op1 (s1c / 重创-01
            :ARG0 (s1d / 暴雨)
            :ARG1 (s1e / and
                :op1 (s1f / city
                    :name (s1g / name :op1 "香港"))
                :op2 (s1h / city
                    :name (s1i / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1j / 出现-01
            :ARG0 (s1k / 地
                :quant (s1k2 / 多))
            :ARG1 (s1l / and
                :op1 (s1m / 浸-01
                    :ARG2 (s1n / 水)
                    :aspect performance)
                :op2 (s1o / 倾泻-01
                    :ARG1 (s1p / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1q / and
        :op1 (s1r / 启动-01
            :ARG0 (s1s / city
                :name (s1t / name :op1 "香港"))
            :ARG1 (s1u / 情况
                :mod (s1v / 极端)
                :duration (s1w / temporal-quantity
                    :quant 16
                    :unit (s1x / 小时)))
            :aspect performance)
        :op2 (s1y / 形容-03
            :ARG0 (s1z / 当局)
            :ARG1 (s1a2 / 雨势)
            :ARG2 (s1b2 / 遇-01
                :ARG1 s1a2
                :frequency (s1c2 / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1d2 / temporal-quantity
                        :quant 500
                        :unit (s1e2 / 年)))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2m / and
    :op1 (s2a / 降-01
        :ARG1 (s2b / 暴雨)
        :place (s2c / 各区
            :part (s2d / city
                :name (s2e / name :op1 "香港")))
        :temporal (s2f / date-entity
            :day 7)
        :mod (s2g / 普遍)
        :cause (s2h / 影响-01
            :ARG0 (s2i / 云带
                :ARG1-of (s2j / 残留-01
                    :ARG0 (s2k / natural-disaster
                        :name (s2l / name :op1 "海葵")
                        :mod (s2l2 / 风暴))
                    :aspect state))
            :ARG1 s2c
            :aspect process)
        :aspect performance)
    :op2 (s2n / 涌入-01
        :ARG0 (s2o / 洪水)
        :ARG1 (s2p / and
            :op1 (s2q / 大堂
                :part-of (s2r / station
                    :name (s2s / name :op1 "黄大仙")
                    :mod (s2t / company
                        :name (s2u / name :op1 "港铁"))))
            :op2 (s2v / 月台
                :part-of s2r))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙" :op2 "中心")
            :ARG0-of (s3e / 邻近-01
                :ARG1 (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 重灾区
            :mod (s3h / 另)
            :quant (s3i / 一)
            :unit (s3j / 个))
        :aspect state)
    :op2 (s3k / 淹没-01
        :ARG1 (s3l / 餐厅
            :place (s3m / 底层
                :mod (s3n / 地下)))
        :temporal (s3o / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3p / and
        :op1 (s3q / 浸泡-01
            :ARG0 (s3r / 洪水)
            :ARG1 (s3s / 电梯
                :mod (s3t / 扶手))
            :aspect activity)
        :op2 (s3u / 漂浮-01
            :ARG0 (s3v / 杂物
                :example (s3w / 桌椅))
            :aspect state)))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4g / 所有
                :mod (s4h / 几乎)))
        :place (s4i / city
            :name (s4j / name :op1 "香港"))
        :mod (s4k / 都)
        :duration (s4l / temporal-quantity
            :quant (s4m / 数)
            :unit (s4n / 小时))
        :temporal (s4o / 直至
            :op1 (s4p / 恢复-01
                :ARG0 s4c
                :temporal (s4q / 下午)
                :aspect performance))
        :aspect performance)
    :op2 (s4r / 需要-01
        :ARG0 (s4s / 站点
            :mod (s4t / company
                :name (s4u / name :op1 "港铁"))
            :quant (s4v / 多)
            :unit (s4w / 个))
        :ARG1 (s4x / 关闭-01
            :ARG1 s4s
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / organization
            :name (s5d / name :op1 "天文台")
            :mod (s5e / 机构
                :mod (s5f / 气象)))
        :ARG1 (s5g / 信号
            :mod (s5h / 警告)
            :mod (s5i / 暴雨)
            :mod (s5j / and
                :op1 (s5k / 黄色)
                :op2 (s5l / 红色)
                :op3 (s5m / 黑色
                    :mod (s5n / 级别
                        :ARG1-of (s5o / have-degree-91
                            :ARG2 (s5p / 高)
                            :ARG3 (s5q / 最))))))
        :duration (s5r / temporal-quantity
            :quant 2
            :unit (s5s / 小时))
        :mod (s5t / 相继)
        :aspect performance)
    :op2 (s5u / 维持-01
        :ARG1 (s5v / 黑雨)
        :duration (s5w / temporal-quantity
            :quant (s5x / 超过
                :quant 16)
            :unit (s5y / 小时))
        :mod (s5z / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6c / 启动-01
            :ARG0 (s6d / 政府)
            :ARG1 (s6e / 情况
                :mod (s6f / 极端))
            :mod (s6g / 又)
            :mod (s6h / 首次)
            :aspect performance)
        :op2 (s6i / 停课-01
            :ARG0 (s6j / 学校
                :place (s6k / 港
                    :mod (s6l / 全)))
            :aspect performance)
        :op3 (s6m / 上班-01
            :polarity -
            :ARG0 (s6n / 上班族
                :quant (s6o / 大部分))
            :aspect activity))
    :snt2 (s6q / 指-01
        :ARG0 (s6r / organization
            :name (s6s / name :op1 "医管局")
            :mod (s6t / 机构
                :mod (s6u / 医疗)
                :mod (s6v / 公立)))
        :ARG1 (s6w / and
            :op1 (s6x / 受伤-01
                :ARG1 (s6y / 人
                    :quant 110)
                :cause (s6z / 暴雨)
                :temporal (s6a2 / date-entity
                    :weekday 星期五
                    :dayperiod 下午)
                :aspect performance)
            :op2 (s6b2 / 送院-00
                :ARG1 s6y
                :aspect performance)
            :op3 (s6c2 / 严重-01
                :ARG0 (s6d2 / 情况
                    :possessor (s6e2 / 人
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 录得-01
        :ARG0 (s7c / organization
            :name (s7d / name :op1 "天文台"))
        :ARG1 (s7e / 雨量
            :quant (s7f / distance-quantity
                :quant 158.1
                :unit (s7g / 毫米))
            :mod (s7h / 小时
                :quant (s7i / 每)))
        :temporal (s7j / date-interval
            :op1 (s7k / date-entity
                :weekday 星期四
                :dayperiod 晚
                :time 23h00m)
            :op2 (s7l / date-entity
                :dayperiod 午夜))
        :aspect performance)
    :op2 (s7m / 创下-01
        :ARG0 s7e
        :ARG1 (s7n / 最高
            :mod (s7o / 纪录
                :mod (s7p / 有))
            :temporal (s7q / 以来
                :op1 (s7r / date-entity
                    :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG0-of (s8f / 隔-01
                :instrument (s8g / 河
                    :quant (s8h / 一))
                :aspect state))
        :mod (s8i / 同样)
        :aspect process)
    :op2 (s8j / 遭遇-01
        :ARG0 (s8k / 出入口
            :part-of (s8l / 火车站
                :place (s8m / city
                    :name (s8n2 / name :op1 "深圳"))
                :ARG0-of (s8n / 位于-01
                    :ARG1 (s8o / city-district
                        :name (s8p / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8q / 浸-01
            :ARG2 (s8r / 水)
            :aspect performance)
        :mod (s8s / 同样)
        :aspect performance)
    :op3 (s8t / 困-01
        :ARG1 (s8u / 人
            :quant (s8v / 约
                :quant 100))
        :place (s8w / 站内)
        :aspect performance)
    :op4 (s8x / 停驶-01
        :ARG1 (s8y / 列车
            :ARG1-of (s8z / 开往-00
                :source (s8a2 / city
                    :name (s8b2 / name :op1 "深圳"))
                :goal (s8c2 / 地
                    :quant (s8d2 / 多))
                :aspect activity))
        :mod (s8e2 / 要)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG1 (s9c / 降雨量
            :quant (s9d / distance-quantity
                :quant 465.5
                :unit (s9e / 毫米))
            :duration (s9f / temporal-quantity
                :quant 12
                :unit (s9g / 小时)))
        :temporal (s9h / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9i / 创下-01
        :ARG0 s9c
        :ARG1 (s9j / 新高
            :mod (s9k / 纪录
                :mod (s9l / 有))
            :temporal (s9m / 以来))
        :place (s9n / 当地)
        :mod (s9o / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10e / and
        :op1 (s10f / 开始-01
            :ARG0 s10b
            :ARG1 (s10g / 排洪-00
                :ARG0 s10b
                :aspect process)
            :temporal (s10h / date-entity
                :time 00h15m)
            :mod (s10i / 会)
            :aspect performance)
        :op2 (s10j / 加大-01
            :ARG0 s10b
            :ARG1 (s10k / 流量
                :mod (s10l / 排洪-00))
            :temporal (s10m / 后
                :op1 (s10n / temporal-quantity
                    :quant 3
                    :unit (s10o / 小时)))
            :aspect performance))
    :temporal (s10d / date-entity
        :weekday 星期五
        :dayperiod 午夜)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-00
            :temporal (s11f / date-entity
                :time 00h00m)
            :aspect process)
        :temporal (s11g / date-entity
            :day 7
            :time 23h44m)
        :aspect performance)
    :op2 (s11h / 指-01
        :ARG0 (s11i / 官员)
        :ARG1 (s11j / and
            :op1 (s11k / 接获-01
                :ARG0 s11c
                :ARG1 (s11l / 通知-01
                    :ARG0 (s11m / city
                        :name (s11n / name :op1 "深圳")))
                :manner (s11o / 提早
                    :extent (s11p / temporal-quantity
                        :quant 45
                        :unit (s11q / 分钟)))
                :aspect performance)
            :op2 (s11r / 联络-01
                :ARG0 s11c
                :ARG1 (s11s / 部门
                    :mod (s11t / 各))
                :purpose (s11u / 准备-01
                    :aspect activity)
                :aspect performance))
        :aspect performance)
    :op3 (s11v / 表示-01
        :ARG0 s11i
        :ARG1 (s11w / 相关-01
            :polarity -
            :ARG0 (s11x / 浸-01
                :ARG2 (s11y / 水)
                :place (s11z / 多区)
                :aspect state)
            :ARG1 (s11a2 / 排洪-00)
            :mod (s11b2 / 似乎)
            :mod (s11c2 / 直接)
            :aspect state)
        :mod (s11d2 / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-03
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / 雨势
            :possessor (s12f / city
                :name (s12g / name :op1 "香港")))
        :ARG2 (s12h / 遇-01
            :ARG1 s12e
            :frequency (s12i / rate-entity-91
                :ARG1 1
                :ARG3 (s12j / temporal-quantity
                    :quant 500
                    :unit (s12k / 年)))
            :aspect habitual)
        :aspect performance)
    :op2 (s12l / 概率
        :quant (s12m / 千分之二)
        :mod (s12v / 即)
        :topic (s12n / 达到-01
            :ARG0 (s12s / 雨量
                :mod (s12t / 记载)
                :mod (s12u / 过往))
            :ARG1 (s12o / 雨势
                :mod (s12p / 如此))
            :frequency (s12q / 每年)
            :mod (s12r / 按照)
            :aspect habitual))
    :op3 (s12w / 难-01
        :ARG1 (s12x / 应对-01
            :manner (s12y / 提早
                :degree (s12z / 大幅))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :ARG1 (s13h / have-cause-91
        :ARG1 (s13i / 预告-01
            :ARG0 (s13l2 / person
                :refer-person 1st
                :refer-number plural)
            :manner (s13m2 / 提早
                :degree (s13n2 / 大幅))
            :mod (s13o2 / 无法)
            :manner (s13p2 / 应对-01
                :ARG1 (s13q2 / natural-disaster
                    :name (s13r2 / name :op1 "苏拉")
                    :mod (s13u2 / 台风))
                :temporal (s13s2 / 之前)
                :aspect performance)
            :aspect performance)
        :ARG2 (s13j / and
            :op1 (s13k / 大-01
                :ARG0 (s13l / 雨势
                    :topic (s13m / 大雨
                        :quant (s13n / 这)
                        :unit (s13o / 场)))
                :degree (s13p / 非常
                    :degree (s13q / 非常))
                :aspect state)
            :op2 (s13r / 提及-01
                :ARG0 (s13s / 同事)
                :ARG1 (s13t / identity-91
                    :ARG1 (s13u / 它
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG2 (s13v / 遇-01
                        :ARG1 s13u
                        :frequency (s13w / rate-entity-91
                            :ARG1 1
                            :ARG3 (s13x / temporal-quantity
                                :quant 500
                                :unit (s13y / 年)))
                        :aspect habitual)
                    :aspect state)
                :mod (s13z / 正如)
                :aspect performance)
            :op3 (s13a2 / and
                :op1 (s13b2 / 大-01
                    :ARG0 (s13c2 / 雨)
                    :mod (s13d2 / 又)
                    :aspect state)
                :op2 (s13e2 / 突然-01
                    :ARG0 s13c2
                    :mod (s13f2 / 又)
                    :aspect state))
            :op4 (s13g2 / 低-01
                :ARG0 (s13h2 / 程度
                    :mod (s13i2 / 预测-01
                        :mod (s13j2 / 可)))
                :degree (s13k2 / 很)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / but-91
        :ARG1 (s14c / and
            :op1 (s14d / 宣布-01
                :ARG0 (s14e / 政府)
                :ARG1 (s14f / 启动-01
                    :ARG0 s14e
                    :ARG1 (s14g / 状况
                        :mod (s14h / 极端))
                    :aspect performance)
                :temporal (s14i / date-entity
                    :dayperiod 清晨
                    :time 05h30m)
                :aspect performance)
            :op2 (s14j / 要求-02
                :ARG1 (s14k / 学校
                    :quant (s14l / 所有))
                :ARG2 (s14m / 停课-01
                    :ARG0 s14k
                    :aspect performance)
                :aspect performance))
        :ARG2 (s14n / and
            :op1 (s14o / 呼吁-01
                :ARG0 s14e
                :ARG1 (s14p / 雇主)
                :ARG2 (s14q / 参考-01
                    :ARG0 s14p
                    :ARG1 (s14r / 情况
                        :mod (s14s / 台风))
                    :purpose (s14t / 安排-01
                        :mod (s14u / 弹性)
                        :mod (s14v / 工作)
                        :aspect activity)
                    :mod (s14w / 要)
                    :aspect activity)
                :mod (s14x / 只)
                :aspect performance)
            :op2 (s14y / 另发-00
                :ARG0 s14e
                :ARG1 (s14z / 指引
                    :ARG0-of (s14a2 / 指-01
                        :ARG1 (s14b2 / 要求-02
                            :polarity -
                            :ARG1 (s14c2 / 雇员
                                :mod (s14d2 / 外
                                    :op1 (s14e2 / 人员
                                        :mod (s14f2 / 必要))))
                            :ARG2 (s14g2 / 返回-01
                                :ARG0 s14c2
                                :ARG1 (s14h2 / 地点
                                    :mod (s14i2 / 工作))
                                :aspect performance)
                            :mod (s14j2 / 应)
                            :aspect performance)
                        :aspect performance))
                :temporal (s14k2 / 直至
                    :op1 (s14l2 / date-entity
                        :dayperiod 早上
                        :time 07h00m))
                :mod (s14m2 / 才)
                :mod (s14n2 / 许)
                :aspect performance)))
    :snt2 (s14o2 / and
        :op1 (s14p2 / 解释-01
            :ARG0 (s14q2 / 当局)
            :ARG1 (s14r2 / identity-91
                :ARG1 (s14s2 / 指引)
                :ARG2 (s14t2 / 资料
                    :mod (s14u2 / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14v2 / 指-01
            :ARG0 s14q2
            :ARG1 (s14w2 / 行之有效-01
                :ARG0 (s14x2 / 机制)
                :aspect state)
            :mod (s14y2 / 又)
            :aspect performance)
        :op3 (s14z2 / 回应-01
            :polarity -
            :ARG0 s14q2
            :ARG1 (s14a3 / 要求-02
                :polarity -
                :cause (s14b3 / umr-unknown)
                :temporal (s14c3 / 启动-01
                    :ARG1 (s14d3 / 情况
                        :mod (s14e3 / 极端))
                    :aspect performance)
                :mod (s14f3 / 一并)
                :aspect performance)
            :mod (s14g3 / 正面)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 紧急)
            :mod (s15e / 短讯)
            :ARG1-of (s15f / 搭建-01
                :instrument (s15j / 使用-01
                    :ARG1 (s15g / monetary-quantity
                        :quant 一亿五千万
                        :unit (s15h / 港元))
                    :aspect performance)
                :aspect performance))
        :place (s15i / 暴雨)
        :aspect performance)
    :op2 (s15k / 说-01
        :ARG0 (s15l / individual-person
            :name (s15m / name :op1 "卓永兴")
            :ARG1-of (s15n / have-org-role-92
                :ARG2 (s15o / government-organization
                    :name (s15p / name :op1 "政务司"))
                :ARG3 (s15q / 司长
                    :mod (s15r / 副))))
        :ARG1 (s15s / 认为-01
            :ARG0 (s15t / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15u / have-cause-91
                :ARG1 (s15v / 必要-01
                    :polarity -
                    :ARG1 (s15w / 告知-01
                        :ARG1 (s15y / 情况
                            :mod (s15z / 明显
                                :degree (s15a2 / 如此)))
                        :ARG2 (s15x / 市民)
                        :manner (s15b2 / 发信-00)
                        :instrument s15c
                        :aspect performance)
                    :aspect state)
                :ARG2 (s15d2 / 知道-01
                    :ARG0 (s15e2 / 公众
                        :quant (s15f2 / 所有)
                        :ARG0-of (s15g2 / 清醒-01
                            :aspect state))
                    :ARG1 (s15h2 / 下-05
                        :ARG0 s15i
                        :aspect process)
                    :mod (s15j2 / 都)
                    :aspect state))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :before s1j)
               (s1j :overlap s1m)
               (s1j :overlap s1o)
               (document-creation-time :before s1r)
               (document-creation-time :before s1y)
               (document-creation-time :overlap s1b2)
               (document-creation-time :before s2a)
               (document-creation-time :before s2f)
               (s2f :contained s2a)
               (s2a :overlap s2h)
               (document-creation-time :before s2j)
               (document-creation-time :before s2n)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3e)
               (document-creation-time :before s3k)
               (document-creation-time :before s3o)
               (s3o :contained s3k)
               (document-creation-time :before s3q)
               (document-creation-time :before s3u)
               (document-creation-time :before s4b)
               (document-creation-time :before s4p)
               (s4b :after s4p)
               (document-creation-time :before s4q)
               (document-creation-time :before s4r)
               (document-creation-time :before s4x)
               (document-creation-time :before s5b)
               (document-creation-time :before s5u)
               (document-creation-time :before s6c)
               (document-creation-time :before s6i)
               (document-creation-time :before s6m)
               (document-creation-time :before s6q)
               (document-creation-time :before s6a2)
               (s6a2 :contained s6x)
               (document-creation-time :before s6x)
               (document-creation-time :before s6b2)
               (document-creation-time :before s6c2)
               (document-creation-time :before s7b)
               (document-creation-time :before s7j)
               (s7j :contained s7b)
               (document-creation-time :before s7m)
               (document-creation-time :before s8b)
               (document-creation-time :before s8j)
               (document-creation-time :overlap s8n)
               (document-creation-time :before s8t)
               (document-creation-time :before s8x)
               (document-creation-time :before s9b)
               (document-creation-time :before s9h)
               (s9h :contained s9b)
               (document-creation-time :before s9i)
               (document-creation-time :before s10a)
               (document-creation-time :before s10d)
               (s10d :contained s10a)
               (s10a :after s10f)
               (s10a :after s10j)
               (s10f :overlap s10g)
               (s10f :before s10j)
               (document-creation-time :before s10h)
               (document-creation-time :before s10m)
               (document-creation-time :before s11b)
               (document-creation-time :before s11g)
               (s11g :contained s11b)
               (s11b :after s11e)
               (document-creation-time :before s11f)
               (document-creation-time :before s11h)
               (document-creation-time :before s11k)
               (document-creation-time :before s11r)
               (s11r :overlap s11u)
               (document-creation-time :before s11v)
               (s11v :overlap s11w)
               (s11w :overlap s11x)
               (document-creation-time :before s12b)
               (document-creation-time :overlap s12h)
               (document-creation-time :overlap s12n)
               (document-creation-time :overlap s12w)
               (document-creation-time :overlap s12x)
               (document-creation-time :before s13a)
               (document-creation-time :before s13k)
               (document-creation-time :before s13r)
               (document-creation-time :overlap s13t)
               (document-creation-time :overlap s13v)
               (document-creation-time :before s13b2)
               (document-creation-time :before s13e2)
               (document-creation-time :overlap s13g2)
               (document-creation-time :before s13i)
               (document-creation-time :before s13p2)
               (document-creation-time :before s14d)
               (document-creation-time :before s14i)
               (s14i :contained s14d)
               (s14d :overlap s14f)
               (document-creation-time :before s14j)
               (s14j :after s14m)
               (document-creation-time :before s14o)
               (document-creation-time :before s14y)
               (document-creation-time :before s14l2)
               (s14l2 :contained s14y)
               (s14o :after s14q)
               (s14q :after s14t)
               (s14a2 :after s14b2)
               (s14b2 :after s14g2)
               (document-creation-time :before s14p2)
               (document-creation-time :overlap s14r2)
               (document-creation-time :before s14v2)
               (document-creation-time :overlap s14w2)
               (document-creation-time :before s14z2)
               (document-creation-time :before s14a3)
               (document-creation-time :before s14c3)
               (document-creation-time :before s15b)
               (document-creation-time :before s15j)
               (document-creation-time :before s15f)
               (document-creation-time :before s15k)
               (document-creation-time :overlap s15s)
               (document-creation-time :overlap s15d2)
               (document-creation-time :overlap s15h2)
               (document-creation-time :overlap s15v)
               (document-creation-time :before s15w))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1j)
            (author :full-affirmative s1m)
            (author :full-affirmative s1o)
            (author :full-affirmative s1r)
            (author :full-affirmative s1y)
            (author :full-affirmative s1b2)
            (author :full-affirmative s2a)
            (author :full-affirmative s2h)
            (author :full-affirmative s2j)
            (author :full-affirmative s2n)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3k)
            (author :full-affirmative s3q)
            (author :full-affirmative s3u)
            (author :full-affirmative s4b)
            (author :full-affirmative s4p)
            (author :full-affirmative s4r)
            (author :full-affirmative s4x)
            (author :full-affirmative s5b)
            (author :full-affirmative s5u)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-negative s6m)
            (author :full-affirmative s6q)
            (author :full-affirmative s6x)
            (author :full-affirmative s6b2)
            (author :full-affirmative s6c2)
            (author :full-affirmative s7b)
            (author :full-affirmative s7m)
            (author :full-affirmative s8b)
            (author :full-affirmative s8j)
            (author :full-affirmative s8n)
            (author :full-affirmative s8t)
            (author :full-affirmative s8x)
            (author :full-affirmative s9b)
            (author :full-affirmative s9i)
            (author :full-affirmative s10a)
            (author :full-affirmative s10f)
            (author :full-affirmative s10g)
            (author :full-affirmative s10j)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11r)
            (author :full-affirmative s11u)
            (author :full-affirmative s11v)
            (author :full-negative s11w)
            (author :full-affirmative s11x)
            (author :full-affirmative s12b)
            (author :full-affirmative s12h)
            (author :full-affirmative s12n)
            (author :full-affirmative s12w)
            (author :full-affirmative s12x)
            (author :full-affirmative s13a)
            (author :full-affirmative s13i)
            (author :full-affirmative s13k)
            (author :full-affirmative s13r)
            (author :full-affirmative s13t)
            (author :full-affirmative s13v)
            (author :full-affirmative s13b2)
            (author :full-affirmative s13e2)
            (author :full-affirmative s13g2)
            (author :full-affirmative s13p2)
            (s13h :quote s13a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14f)
            (author :full-affirmative s14j)
            (author :full-affirmative s14m)
            (author :full-affirmative s14o)
            (s14o :neutral-affirmative s14q)
            (s14q :neutral-affirmative s14t)
            (author :full-affirmative s14y)
            (author :full-affirmative s14a2)
            (author :full-negative s14b2)
            (s14b2 :neutral-affirmative s14g2)
            (author :full-affirmative s14p2)
            (author :full-affirmative s14r2)
            (author :full-affirmative s14v2)
            (author :full-affirmative s14w2)
            (author :full-negative s14z2)
            (author :full-negative s14a3)
            (author :full-affirmative s14c3)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15j)
            (author :full-affirmative s15k)
            (author :full-affirmative s15s)
            (s15s :quote s15k)
            (author :full-affirmative s15d2)
            (author :full-affirmative s15h2)
            (author :full-negative s15v)
            (author :full-affirmative s15w))
    :coref ((s1f :same-entity s2d)
            (s1f :same-entity s4i)
            (s1f :same-entity s12f)
            (s1h :same-entity s8d)
            (s1h :same-entity s8m)
            (s1h :same-entity s8a2)
            (s1h :same-entity s10b)
            (s1h :same-entity s11m)
            (s1d :same-entity s2b)
            (s1d :same-entity s6z)
            (s1d :same-entity s8c)
            (s6z :same-entity s15i)
            (s1a2 :same-entity s12e)
            (s12e :same-entity s12o)
            (s1b2 :same-event s12h)
            (s12h :same-event s13v)
            (s1u :same-entity s6e)
            (s6e :same-entity s14g)
            (s14g :same-entity s14d3)
            (s1r :same-event s6c)
            (s6c :same-event s14f)
            (s14f :same-event s14c3)
            (s1m :same-event s8q)
            (s8q :same-event s11x)
            (s5c :same-entity s7c)
            (s11c :same-entity s12c)
            (s6d :same-entity s14e)
            (s6j :same-entity s14k)
            (s10g :same-event s11e)
            (s11e :same-event s11a2)
            (s14z :same-entity s14s2)
            (s2t :same-entity s4t)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :snt1 (s1b / and
        :op1 (s1c / 重创-01
            :ARG0 (s1d / 暴雨)
            :ARG1 (s1e / and
                :op1 (s1f / city
                    :name (s1g / name :op1 "香港"))
                :op2 (s1h / city
                    :name (s1i / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1j / 出现-01
            :ARG0 (s1k / 地
                :quant 多)
            :ARG1 (s1l / and
                :op1 (s1m / 浸-01
                    :ARG2 (s1n / 水)
                    :aspect performance)
                :op2 (s1o / 倾泻-01
                    :ARG1 (s1p / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1q / and
        :op1 (s1r / 启动-01
            :ARG0 s1f
            :ARG1 (s1s / 情况
                :mod (s1t / 极端)
                :duration (s1u / temporal-quantity
                    :quant 16
                    :unit (s1v / 小时)))
            :aspect performance)
        :op2 (s1w / 形容-03
            :ARG0 (s1x / 当局)
            :ARG1 (s1y / 雨势)
            :ARG2 (s1z / 遇-01
                :ARG0 s1y
                :frequency (s1a2 / rate-entity-91
                    :ARG1 1
                    :ARG3 (s1b2 / temporal-quantity
                        :quant 500
                        :unit (s1c2 / 年)))
                :aspect habitual)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-01
        :ARG1 (s2c / 暴雨)
        :place (s2d / 各区
            :part (s2e / city
                :name (s2f / name :op1 "香港")))
        :temporal (s2g / 起
            :op1 (s2h / date-entity
                :day 7))
        :mod (s2i / 普遍)
        :cause (s2j / 影响-01
            :ARG0 (s2k / 云带
                :mod (s2l / 残留)
                :part-of (s2m / natural-disaster
                    :name (s2n / name :op1 "海葵")
                    :mod (s2o / 风暴)))
            :ARG1 s2d
            :aspect process)
        :aspect activity)
    :op2 (s2p / 涌入-01
        :ARG0 (s2q / 洪水)
        :ARG1 (s2r / and
            :op1 (s2s / 大堂)
            :op2 (s2t / 月台)
            :part-of (s2u / station
                :name (s2v / name :op1 "黄大仙" :op2 "站")
                :possessor (s2w / organization
                    :name (s2x / name :op1 "港铁"))))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙中心")
            :ARG0-of (s3e / 邻近-01
                :ARG1 (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 重灾区
            :mod (s3h / 另)
            :quant (s3i / 一)
            :unit (s3j / 个))
        :aspect state)
    :op2 (s3k / 淹没-01
        :ARG1 (s3l / 餐厅
            :place (s3m / 底层
                :mod (s3n / 地下)))
        :temporal (s3o / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3p / 浸泡-01
        :ARG0 (s3q / 洪水)
        :ARG1 (s3r / 电梯
            :mod (s3s / 扶手))
        :aspect process)
    :op4 (s3t / 漂浮-01
        :ARG0 (s3u / 杂物
            :example (s3v / 桌椅))
        :aspect process))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :place (s4g / city
                :name (s4h / name :op1 "香港"))
            :quant (s4i / 所有)
            :mod (s4j / 几乎))
        :mod (s4k / 都)
        :duration (s4l / temporal-quantity
            :quant (s4m / 数)
            :unit (s4n / 小时))
        :temporal (s4o / 直至
            :op1 (s4p / 恢复-01
                :ARG0 s4c
                :temporal (s4q / date-entity
                    :dayperiod 下午)
                :aspect performance))
        :aspect performance)
    :op2 (s4r / 需要-01
        :ARG0 (s4s / 站点
            :quant (s4t / 多)
            :unit (s4u / 个)
            :possessor (s4v / organization
                :name (s4w / name :op1 "港铁")))
        :ARG1 (s4x / 关闭-01
            :ARG1 s4s
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / organization
            :name (s5d / name :op1 "天文台")
            :mod (s5e / 机构
                :mod (s5f / 气象)))
        :ARG1 (s5g / 信号
            :mod (s5h / 警告)
            :mod (s5i / 暴雨)
            :mod (s5j / and
                :op1 (s5k / 黄色)
                :op2 (s5l / 红色)
                :op3 (s5m / 黑色
                    :mod (s5n / 级别
                        :ARG1-of (s5o / have-degree-91
                            :ARG2 (s5p / 高)
                            :ARG3 (s5q / 最))))))
        :temporal (s5r / 内
            :op1 (s5s / temporal-quantity
                :quant 2
                :unit (s5t / 小时)))
        :mod (s5u / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5w / 黑雨)
        :duration (s5x / temporal-quantity
            :quant (s5y / 超过
                :quant 16)
            :unit (s5z / 小时))
        :mod (s5a2 / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :snt1 (s6b / and
        :op1 (s6c / 启动-01
            :ARG0 (s6d / 政府)
            :ARG1 (s6e / 情况
                :mod (s6f / 极端))
            :mod (s6g / 又)
            :mod (s6h / 首次)
            :aspect performance)
        :op2 (s6i / 停课-00
            :actor (s6j / 学校
                :mod (s6k / 全)
                :place (s6l / 港))
            :aspect performance)
        :op3 (s6m / 上班-01
            :polarity -
            :ARG0 (s6n / 上班族
                :quant (s6o / 大部分))
            :aspect activity))
    :snt2 (s6p / 指-02
        :ARG0 (s6q / government-organization
            :name (s6r / name :op1 "医管局")
            :mod (s6s / 机构
                :mod (s6t / 医疗)
                :mod (s6u / 公立)))
        :ARG1 (s6v / and
            :op1 (s6w / 受伤-01
                :ARG0 (s6x / 人
                    :quant 110)
                :temporal (s6y / date-entity
                    :weekday 星期五
                    :dayperiod 下午)
                :cause (s6z / 暴雨)
                :aspect performance)
            :op2 (s6a2 / 送院-00
                :undergoer s6x
                :aspect performance)
            :op3 (s6b2 / 严重-01
                :ARG0 (s6c2 / 情况
                    :possessor (s6d2 / 人
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7a / 录得-01
        :ARG0 (s7b / organization
            :name (s7c / name :op1 "天文台"))
        :ARG1 (s7d / 雨量
            :quant 158.1
            :unit (s7e / 毫米)
            :mod (s7f / 小时
                :quant (s7g / 每)))
        :temporal (s7h / date-interval
            :op1 (s7i / date-entity
                :weekday 星期四
                :dayperiod 晚
                :time 11h)
            :op2 (s7j / date-entity
                :dayperiod 午夜))
        :aspect performance)
    :op2 (s7s / 创下-01
        :ARG0 s7d
        :ARG1 (s7k / thing
            :ARG1-of (s7l / have-degree-91
                :ARG2 (s7m / 高)
                :ARG3 (s7n / 最)))
        :temporal (s7o / 以来
            :op1 (s7p / date-entity
                :year 1884)
            :mod (s7q / 纪录))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG1-of (s8f / 隔-01
                :ARG0 (s8g / 河
                    :quant 一)
                :aspect state))
        :mod (s8h / 同样)
        :aspect state)
    :op2 (s8i / 遭遇-01
        :ARG0 (s8j / 出入口
            :part-of (s8k / station
                :name (s8l / name :op1 "深圳火车站")
                :ARG0-of (s8m / 位于-01
                    :ARG1 (s8n / city-district
                        :name (s8o / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8p / 浸-01
            :ARG2 (s8q / 水)
            :aspect performance)
        :mod (s8r / 同样)
        :aspect performance)
    :op3 (s8s / 困-01
        :ARG1 (s8t / 人
            :quant (s8u / 约
                :quant 100))
        :ARG2 (s8v / 站内)
        :aspect performance)
    :op4 (s8w / 停驶-00
        :theme (s8x / 列车
            :ARG1-of (s8y / 开往-00
                :source s8d
                :goal (s8z / 地
                    :quant (s8a2 / 多))
                :aspect process))
        :mod (s8b2 / 要)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 录得-01
        :ARG1 (s9c / 降雨量
            :quant 465.5
            :unit (s9d / 毫米)
            :duration (s9e / temporal-quantity
                :quant 12
                :unit (s9f / 小时)))
        :temporal (s9g / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9h / 创下-01
        :ARG0 s9c
        :ARG1 (s9i / 新高
            :temporal (s9j / 以来
                :op1 (s9k / 纪录)))
        :place (s9l / 当地)
        :mod (s9m / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :temporal (s10d / date-entity
        :weekday 星期五
        :dayperiod 午夜)
    :ARG1 (s10e / and
        :op1 (s10f / 开始-01
            :ARG0 s10b
            :ARG1 (s10g / 排洪-01
                :ARG0 s10b
                :aspect process)
            :temporal (s10h / date-entity
                :time 00h15m)
            :mod (s10i / 会)
            :aspect performance)
        :op2 (s10j / 加大-01
            :ARG0 s10b
            :ARG1 (s10k / 流量
                :mod (s10l / 排洪))
            :temporal (s10m / 后
                :op1 (s10n / temporal-quantity
                    :quant 3
                    :unit (s10o / 小时)))
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-01
            :temporal (s11f / date-entity
                :time 00h)
            :aspect performance)
        :temporal (s11g / date-entity
            :day 7
            :time 23h44m)
        :aspect performance)
    :op2 (s11h / 指-02
        :ARG0 (s11i / 官员)
        :ARG1 (s11j / and
            :op1 (s11k / 接获-01
                :ARG1 (s11l / 通知-00
                    :source (s11m / city
                        :name (s11n / name :op1 "深圳"))
                    :aspect performance)
                :manner (s11o / 提早
                    :duration (s11p / temporal-quantity
                        :quant 45
                        :unit (s11q / 分钟)))
                :aspect performance)
            :op2 (s11r / 联络-01
                :ARG1 (s11s / 部门
                    :quant (s11t / 各))
                :ARG2 (s11u / 准备-01
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op3 (s11v / 表示-01
        :ARG0 s11i
        :ARG1 (s11w / 相关-01
            :polarity -
            :ARG0 (s11x / 浸-01
                :ARG2 (s11y / 水)
                :place (s11z / 区
                    :quant (s11a2 / 多))
                :aspect state)
            :ARG1 (s11b2 / 排洪-01
                :aspect process)
            :mod (s11c2 / 直接)
            :mod (s11d2 / 似乎)
            :aspect state)
        :mod (s11e2 / 又)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-03
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / 雨势
            :possessor (s12f / city
                :name (s12g / name :op1 "香港")))
        :ARG2 (s12h / 遇-01
            :ARG0 s12e
            :frequency (s12i / rate-entity-91
                :ARG1 1
                :ARG3 (s12j / temporal-quantity
                    :quant 500
                    :unit (s12k / 年)))
            :aspect habitual)
        :aspect performance)
    :op2 (s12l / 概率
        :quant (s12m / 千分之二)
        :topic (s12n / 达到-01
            :ARG1 (s12o / 雨势
                :mod (s12p / 如此))
            :manner (s12q / 按照
                :op1 (s12r / 雨量
                    :mod (s12s / 记载
                        :mod (s12t / 过往))))
            :frequency (s12u / 每年)
            :aspect habitual))
    :op3 (s12v / 难-01
        :ARG0 (s12w / 应对-01
            :mod (s12x / 提早
                :degree (s12y / 大幅))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :ARG1 (s13h / have-cause-91
        :ARG1 (s13i / 预告-01
            :ARG0 (s13j / 我们
                :refer-person 1st
                :refer-number plural)
            :mod (s13k / 无法)
            :manner (s13l / 如
                :op1 (s13m / 应对-01
                    :ARG0 s13j
                    :ARG1 (s13n / natural-disaster
                        :name (s13o / name :op1 "苏拉")
                        :mod (s13p / 台风))
                    :temporal (s13q / 之前)
                    :aspect performance))
            :mod (s13r / 提早
                :degree (s13s / 大幅))
            :aspect performance)
        :ARG2 (s13t / and
            :op1 (s13u / 大-01
                :ARG0 (s13v / 雨势)
                :degree (s13w / 非常)
                :degree (s13x / 非常)
                :topic (s13y / 大雨
                    :quant (s13z / 这)
                    :unit (s13a2 / 场))
                :aspect state)
            :op2 (s13b2 / 遇-01
                :ARG0 (s13c2 / 它
                    :refer-person 3rd
                    :refer-number singular)
                :frequency (s13d2 / rate-entity-91
                    :ARG1 1
                    :ARG3 (s13e2 / temporal-quantity
                        :quant 500
                        :unit (s13f2 / 年)))
                :manner (s13g2 / 正如
                    :op1 (s13h2 / 提及-01
                        :ARG0 (s13i2 / 同事)
                        :aspect performance))
                :aspect habitual)
            :op3 (s13j2 / and
                :op1 (s13k2 / 大-01
                    :ARG0 (s13l2 / 雨)
                    :aspect state)
                :op2 (s13m2 / 突然-01
                    :ARG0 s13l2
                    :aspect state))
            :op4 (s13n2 / 低-01
                :ARG0 (s13o2 / 程度
                    :topic (s13p2 / 预测-01
                        :mod (s13q2 / 可)
                        :aspect state))
                :degree (s13r2 / 很)
                :aspect state)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :snt1 (s14b / but-91
        :ARG1 (s14c / and
            :op1 (s14d / 宣布-01
                :ARG0 (s14e / 政府)
                :ARG1 (s14f / 启动-01
                    :ARG0 s14e
                    :ARG1 (s14g / 状况
                        :mod (s14h / 极端))
                    :aspect performance)
                :temporal (s14i / date-entity
                    :dayperiod 清晨
                    :time 05h30m)
                :aspect performance)
            :op2 (s14j / 要求-02
                :ARG0 s14e
                :ARG1 (s14k / 学校
                    :quant (s14l / 所有))
                :ARG2 (s14m / 停课-00
                    :actor s14k
                    :aspect performance)
                :aspect performance))
        :ARG2 (s14n / and
            :op1 (s14o / 呼吁-01
                :ARG0 s14e
                :ARG1 (s14p / 雇主)
                :ARG2 (s14q / 参考-01
                    :ARG0 s14p
                    :ARG1 (s14r / 情况
                        :mod (s14s / 台风))
                    :purpose (s14t / 安排-00
                        :mod (s14u / 弹性)
                        :mod (s14v / 工作))
                    :mod (s14w / 要)
                    :aspect activity)
                :mod (s14x / 只)
                :aspect performance)
            :op2 (s14y / 另发-00
                :actor s14e
                :ARG1 (s14z / 指引)
                :temporal (s14a2 / 直至
                    :op1 (s14b2 / date-entity
                        :dayperiod 早上
                        :time 07h
                        :mod (s14c2 / 许)))
                :mod (s14d2 / 才)
                :aspect performance)
            :op3 (s14e2 / 指-02
                :ARG0 s14z
                :ARG1 (s14f2 / 要求-02
                    :polarity -
                    :mod (s14g2 / 应)
                    :ARG1 (s14h2 / 雇员
                        :mod (s14i2 / 外
                            :op1 (s14j2 / 人员
                                :mod (s14k2 / 必要))))
                    :ARG2 (s14l2 / 返回-00
                        :actor s14h2
                        :goal (s14m2 / 地点
                            :mod (s14n2 / 工作))
                        :aspect performance)
                    :aspect performance)
                :aspect performance)))
    :snt2 (s14o2 / and
        :op1 (s14p2 / 解释-01
            :ARG0 (s14q2 / 当局)
            :ARG1 (s14r2 / identity-91
                :ARG1 s14z
                :ARG2 (s14s2 / 资料
                    :mod (s14t2 / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14u2 / 指-02
            :ARG0 s14q2
            :ARG1 (s14v2 / 行之有效-01
                :ARG0 (s14w2 / 机制)
                :aspect state)
            :mod (s14x2 / 又)
            :aspect performance)
        :op3 (s14y2 / 回应-01
            :polarity -
            :ARG0 s14q2
            :mod (s14z2 / 正面)
            :ARG1 (s14a3 / 作出-00
                :polarity -
                :ARG1 (s14b3 / 要求-02
                    :aspect performance)
                :reason (s14c3 / umr-unknown)
                :temporal (s14d3 / 启动-01
                    :ARG1 (s14e3 / 情况
                        :mod (s14f3 / 极端))
                    :aspect performance)
                :mod (s14g3 / 一并)
                :aspect performance)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 紧急)
            :mod (s15e / 短讯)
            :ARG1-of (s15f / 搭建-01
                :instrument (s15g / 使用-01
                    :ARG1 (s15h / monetary-quantity
                        :quant 150000000
                        :unit (s15i / 港元))
                    :aspect performance)
                :aspect performance))
        :temporal (s15j / 暴雨)
        :aspect performance)
    :op2 (s15k / 说-01
        :ARG0 (s15l / individual-person
            :name (s15m / name :op1 "卓永兴")
            :ARG1-of (s15n / have-org-role-92
                :ARG2 (s15o / government-organization
                    :name (s15p / name :op1 "政务司"))
                :ARG3 (s15q / 司长
                    :mod (s15r / 副))))
        :ARG1 (s15s / have-cause-91
            :ARG1 (s15t / 必要-01
                :polarity -
                :ARG1 (s15u / 发信-00
                    :instrument s15c
                    :purpose (s15v / 告知-01
                        :ARG1 (s15w / 情况
                            :mod (s15x / 明显)
                            :mod (s15y / 如此))
                        :ARG2 (s15z / 市民)
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :ARG2 (s15a2 / 认为-01
                :ARG0 (s15b2 / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15c2 / 知道-01
                    :ARG0 (s15d2 / 公众
                        :mod (s15e2 / 清醒)
                        :quant (s15f2 / 所有))
                    :ARG1 (s15g2 / 下-05
                        :ARG0 (s15h2 / 暴雨)
                        :aspect process)
                    :mod (s15i2 / 都)
                    :aspect state)
                :aspect state))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (document-creation-time :before s1j)
               (document-creation-time :before s1m)
               (document-creation-time :before s1o)
               (document-creation-time :before s1r)
               (document-creation-time :before s1w)
               (document-creation-time :overlap s1z)
               (document-creation-time :before s2h)
               (s2h :contained s2b)
               (document-creation-time :before s2b)
               (s2b :overlap s2j)
               (document-creation-time :before s2p)
               (document-creation-time :overlap s3b)
               (document-creation-time :before s3e)
               (document-creation-time :before s3o)
               (s3o :contained s3k)
               (document-creation-time :before s3k)
               (document-creation-time :before s3p)
               (document-creation-time :before s3t)
               (document-creation-time :before s4b)
               (s4b :before s4p)
               (document-creation-time :before s4r)
               (s4r :before s4x)
               (document-creation-time :before s5b)
               (document-creation-time :before s5v)
               (document-creation-time :before s6c)
               (document-creation-time :before s6i)
               (document-creation-time :before s6m)
               (document-creation-time :before s6p)
               (document-creation-time :before s6y)
               (s6y :contained s6w)
               (document-creation-time :before s6w)
               (s6w :before s6a2)
               (document-creation-time :before s6b2)
               (document-creation-time :before s7h)
               (s7h :contained s7a)
               (document-creation-time :before s7a)
               (document-creation-time :before s7s)
               (document-creation-time :before s8b)
               (document-creation-time :before s8f)
               (document-creation-time :before s8i)
               (document-creation-time :before s8m)
               (document-creation-time :before s8p)
               (document-creation-time :before s8s)
               (document-creation-time :before s8w)
               (document-creation-time :before s8y)
               (document-creation-time :before s9g)
               (s9g :contained s9b)
               (document-creation-time :before s9b)
               (document-creation-time :before s9h)
               (document-creation-time :before s10a)
               (s10a :before s10f)
               (s10f :before s10g)
               (s10g :before s10j)
               (document-creation-time :before s11g)
               (s11g :contained s11b)
               (document-creation-time :before s11b)
               (s11b :before s11e)
               (document-creation-time :before s11h)
               (s11h :after s11k)
               (s11k :before s11r)
               (document-creation-time :before s11q)
               (document-creation-time :before s11u)
               (document-creation-time :before s11w)
               (document-creation-time :before s11x)
               (document-creation-time :before s11b2)
               (document-creation-time :before s12b)
               (document-creation-time :overlap s12h)
               (document-creation-time :overlap s12n)
               (document-creation-time :before s12v)
               (document-creation-time :before s12w)
               (document-creation-time :before s13a)
               (document-creation-time :before s13i)
               (document-creation-time :before s13m)
               (document-creation-time :before s13u)
               (document-creation-time :overlap s13b2)
               (document-creation-time :before s13h2)
               (document-creation-time :before s13k2)
               (document-creation-time :before s13m2)
               (document-creation-time :overlap s13n2)
               (document-creation-time :overlap s13p2)
               (document-creation-time :before s14d)
               (s14i :contained s14d)
               (s14d :overlap s14f)
               (document-creation-time :before s14j)
               (document-creation-time :before s14m)
               (document-creation-time :before s14o)
               (document-creation-time :before s14q)
               (document-creation-time :before s14y)
               (document-creation-time :before s14e2)
               (document-creation-time :before s14f2)
               (document-creation-time :before s14l2)
               (document-creation-time :before s14p2)
               (document-creation-time :overlap s14r2)
               (document-creation-time :before s14u2)
               (document-creation-time :overlap s14v2)
               (document-creation-time :before s14y2)
               (document-creation-time :before s14a3)
               (document-creation-time :before s14b3)
               (document-creation-time :before s14d3)
               (document-creation-time :before s15b)
               (document-creation-time :before s15f)
               (s15f :before s15g)
               (document-creation-time :before s15k)
               (document-creation-time :overlap s15t)
               (document-creation-time :overlap s15u)
               (document-creation-time :overlap s15v)
               (document-creation-time :before s15a2)
               (document-creation-time :before s15c2)
               (document-creation-time :before s15g2))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1j)
            (author :full-affirmative s1m)
            (author :full-affirmative s1o)
            (author :full-affirmative s1r)
            (author :full-affirmative s1w)
            (author :full-affirmative s1z)
            (author :full-affirmative s2b)
            (author :full-affirmative s2j)
            (author :full-affirmative s2p)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3k)
            (author :full-affirmative s3p)
            (author :full-affirmative s3t)
            (author :full-affirmative s4b)
            (author :full-affirmative s4p)
            (author :full-affirmative s4r)
            (author :full-affirmative s4x)
            (author :full-affirmative s5b)
            (author :full-affirmative s5v)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-negative s6m)
            (author :full-affirmative s6p)
            (author :full-affirmative s6w)
            (author :full-affirmative s6a2)
            (author :full-affirmative s6b2)
            (author :full-affirmative s7a)
            (author :full-affirmative s7s)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s8i)
            (author :full-affirmative s8m)
            (author :full-affirmative s8p)
            (author :full-affirmative s8s)
            (author :full-affirmative s8w)
            (author :full-affirmative s8y)
            (author :full-affirmative s9b)
            (author :full-affirmative s9h)
            (author :full-affirmative s10a)
            (author :full-affirmative s10f)
            (author :full-affirmative s10g)
            (author :full-affirmative s10j)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11l)
            (author :full-affirmative s11q)
            (author :full-affirmative s11u)
            (author :full-affirmative s11v)
            (author :full-negative s11w)
            (author :full-affirmative s11x)
            (author :full-affirmative s11b2)
            (author :full-affirmative s12b)
            (author :full-affirmative s12h)
            (author :full-affirmative s12n)
            (author :full-affirmative s12v)
            (author :full-affirmative s12w)
            (author :full-affirmative s13a)
            (author :full-negative s13i)
            (author :full-affirmative s13m)
            (author :full-affirmative s13u)
            (author :full-affirmative s13b2)
            (author :full-affirmative s13h2)
            (author :full-affirmative s13k2)
            (author :full-affirmative s13m2)
            (author :full-affirmative s13n2)
            (author :full-affirmative s13p2)
            (author :full-affirmative s14d)
            (author :full-affirmative s14f)
            (author :full-affirmative s14j)
            (author :full-affirmative s14m)
            (author :full-affirmative s14o)
            (author :neutral-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14e2)
            (author :full-negative s14f2)
            (author :full-affirmative s14l2)
            (author :full-affirmative s14p2)
            (author :full-affirmative s14r2)
            (author :full-affirmative s14u2)
            (author :full-affirmative s14v2)
            (author :full-negative s14y2)
            (author :full-negative s14a3)
            (author :full-affirmative s14b3)
            (author :full-affirmative s14d3)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15g)
            (author :full-affirmative s15k)
            (author :full-negative s15t)
            (author :full-negative s15u)
            (author :full-negative s15v)
            (author :full-affirmative s15a2)
            (author :full-affirmative s15c2)
            (author :full-affirmative s15g2)
            (s13a :quote s13h)
            (s15k :quote s15s))
    :coref ((s1d :same-entity s2c)
            (s2c :same-entity s6z)
            (s6z :same-entity s8c)
            (s8c :same-entity s15j)
            (s15j :same-entity s15h2)
            (s1f :same-entity s2e)
            (s2e :same-entity s4g)
            (s4g :same-entity s12f)
            (s1h :same-entity s8d)
            (s8d :same-entity s10b)
            (s10b :same-entity s11m)
            (s1y :same-entity s12e)
            (s1z :same-event s12h)
            (s12h :same-event s13b2)
            (s1r :same-event s6c)
            (s6c :same-event s14f)
            (s1s :same-entity s6e)
            (s6e :same-entity s14g)
            (s5c :same-entity s7b)
            (s10g :same-event s11e)
            (s11c :same-entity s12c)
            (s6d :same-entity s14e)
            (s13e :same-entity s15o)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1m2 / and
    :snt1 (s1a / and
        :op1 (s1x15 / 重创-01
            :ARG0 (s1x16 / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1c2 / city
                    :name (s1n2 / name
                        :op1 "香港"))
                :op2 (s1c / city
                    :name (s1n / name
                        :op1 "深圳")))
            :aspect performance)
        :op2 (s1x10 / 出现-01
            :ARG0 (s1x13 / 地
                :part s1a2
                :mod (s1x14 / 多))
            :ARG1 (s1a2 / and
                :op1 (s1x12 / 浸-01
                    :ARG2 (s1x18 / 水)
                    :aspect process)
                :op2 (s1x11 / 倾泻-01
                    :ARG1 (s1x17 / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1a4 / and
        :op1 (s1x6 / 启动-01
            :ARG0 (s1s / s1c)
            :ARG1 (s1x7 / 情况
                :duration (s1t2 / temporal-quantity
                    :unit (s1x8 / 小时)
                    :quant 16)
                :mod (s1x9 / 极端))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1x5 / 当局)
            :ARG1 (s1x4 / 雨势)
            :ARG2 (s1x2 / 遇-01
                :aspect habitual
                :frequency (s1t / temporal-quantity
                    :unit (s1x3 / 年)
                    :quant 500))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and-91
    :op1 (s2x / 降-01
        :ARG1 (s2x2 / 暴雨)
        :place (s2x3 / 各区
            :part (s2c / city
                :name (s2n4 / name
                    :op1 "香港")))
        :manner (s2x5 / 普遍)
        :cause (s2x6 / 影响-01
            :ARG0 (s2x7 / 云带
                :ARG0-of (s2x4 / 残留-01
                    :cause (s2n2 / natural-disaster
                        :name (s2n3 / name
                            :op1 (s2x9 / 海葵))
                        :ARG1-of (s2i2 / identity-91
                            :ARG2 (s2x8 / 风暴)))))
            :aspect performance)
        :aspect state
        :temporal (s2x10 / 起
            :op1 (s2d / date-entity
                :day 7)))
    :op2 (s2x11 / 涌入-01
        :ARG0 (s2x12 / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2x13 / 大堂)
            :op2 (s2x15 / 月台)
            :part (s2s / station
                :name (s2n / name
                    :op1 "黄大仙"
                    :op2 "站")
                :part (s2x14 / 港铁)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and-91
    :op1 (s3i2 / identity-91
        :ARG1 (s3b / building
            :name (s3n / name
                :op1 "黄大仙"
                :op2 "中心")
            :ARG0-of (s3x / 邻近-01
                :ARG1 (s3x2 / 地铁站)
                :aspect state))
        :ARG2 (s3x6 / 重灾区
            :mod (s3x7 / 另)
            :quant 1
            :unit (s3x8 / 个))
        :aspect state)
    :op2 (s3x9 / 淹没-01
        :ARG1 (s3x10 / 餐厅
            :place (s3x11 / 底层
                :mod (s3x12 / 地下)))
        :aspect performance
        :temporal (s3d / date-entity
            :day 8))
    :op3 (s3x13 / 浸泡-01
        :ARG1 (s3x14 / 电梯
            :mod (s3x15 / 扶手))
        :ARG2 (s3x16 / 洪水)
        :aspect state)
    :op4 (s3x17 / 漂浮-01
        :ARG0 (s3x18 / 杂物
            :ARG2-of (s3i3 / include-91
                :ARG1 (s3a2 / and
                    :op1 (s3x3 / 桌椅)
                    :op2 (s3x4 / 等))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and-91
    :op1 (s4x / 暂停-01
        :ARG1 (s4x2 / 服务-01
            :mod (s4a2 / and
                :op1 (s4x11 / 巴士)
                :op2 (s4x10 / 电车)
                :quant (s4x3 / 所有
                    :mod (s4x4 / 几乎))
                :place (s4c / city
                    :name (s4n / name
                        :op1 "香港"))))
        :duration (s4t / temporal-quantity
            :quant "数"
            :unit (s4u / 小时))
        :mod (s4m / 都)
        :aspect performance)
    :op2 (s4x5 / 恢复-01
        :ARG1 s4x2
        :temporal (s4x6 / 直至
            :op1 (s4t2 / 下午))
        :aspect performance)
    :op3 (s4x7 / 需要-01
        :ARG1 (s4x8 / 关闭-01
            :ARG1 (s4x9 / 站点
                :quant "多"
                :unit (s4x12 / 个)
                :part (s4x13 / 港铁))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name
                :op1 "天文台")
            :mod (s5x3 / 气象))
        :ARG1 (s5x5 / 信号
            :mod (s5x6 / 警告)
            :mod (s5x7 / 暴雨)
            :mod (s5a2 / and
                :op1 (s5x8 / 黄色)
                :op2 (s5x9 / 红色)
                :op3 (s5x10 / 黑色
                    :ARG1-of (s5i2 / identity-91
                        :ARG2 (s5x11 / 级别
                            :ARG1-of (s5h / have-degree-91
                                :ARG2 (s5x15 / 高)
                                :ARG3 (s5x17 / 最)))))))
        :temporal (s5x12 / 内
            :quant 2
            :unit (s5x13 / 小时))
        :aspect performance
        :manner (s5x16 / 相继))
    :op2 (s5x14 / 维持-01
        :ARG1 (s5n4 / natural-disaster
            :name (s5n5 / name
                :op1 "黑雨"))
        :duration (s5x2 / 超过-01
            :ARG1 (s5t / temporal-quantity
                :unit (s5x4 / 小时)
                :quant 16)
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 启动-01
        :ARG0 (s6g / 政府)
        :ARG1 (s6s / 情况
            :mod (s6e / 极端))
        :mod (s6a2 / 又)
        :aspect performance
        :cause-of (s6a3 / and
            :op1 (s6x2 / 停课-01
                :ARG0 (s6s2 / 学校
                    :possessor-of (s6x7 / 港
                        :mod (s6x8 / 全)))
                :aspect performance)
            :op2 (s6x3 / 上班-01
                :ARG0 (s6w / 上班族
                    :mod (s6m / 大部分))
                :polarity -
                :aspect state))
        :ord (s6o / ordinal-entity
            :unit (s6x19 / 次)
            :value 1))
    :op2 (s6x4 / 指-02
        :ARG0 (s6g3 / government-organization
            :name (s6n2 / name
                :op1 "医管局")
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x9 / 机构
                    :mod (s6x10 / 公立)
                    :mod (s6x11 / 医疗))))
        :ARG1 (s6a4 / and
            :op1 (s6c / consecutive
                :op1 (s6x5 / 受伤-01
                    :ARG0 (s6x21 / 人
                        :quant 110)
                    :aspect performance
                    :temporal (s6x13 / 暴雨))
                :op2 (s6x6 / 送院-00
                    :ARG0 (s6x14 / 人)
                    :aspect performance))
            :op2 (s6x15 / 严重-01
                :ARG0 (s6x16 / 情况
                    :possessor-of (s6x17 / 人
                        :quant 4))
                :aspect state)
            :temporal (s6d / date-entity
                :weekday (s6x12 / 星期五)
                :dayperiod (s6x20 / 下午)))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 录得-01
    :ARG0 (s7o / organization
        :name (s7n / name
            :op1 "天文台"))
    :ARG1 (s7x4 / 雨量
        :quant 158.1
        :unit (s7x5 / 毫米)
        :frequency (s7x3 / 每小时)
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7x11 / 高)
            :ARG3 (s7x12 / 最)
            :range (s7x13 / 以来
                :op1 (s7x14 / 纪录
                    :ARG1-of (s7h2 / have-start-91
                        :ARG2 (s7d2 / date-entity
                            :year 1884))))))
    :aspect performance
    :duration (s7r / range-91
        :ARG1 (s7d3 / date-entity
            :time (s7x7 / 23h00m))
        :ARG2 (s7d4 / date-entity
            :dayperiod (s7x2 / 午夜))
        :temporal (s7d / date-entity
            :weekday (s7x6 / 星期四)
            :dayperiod (s7x16 / 晚))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 影响-01
        :ARG0 (s8x5 / 暴雨)
        :ARG1 (s8c / city
            :name (s8n / name
                :op1 "深圳")
            :ARG0-of (s8x3 / 隔-01
                :ARG1 (s8x16 / 河
                    :quant 1)
                :aspect state))
        :mod (s8x6 / 同样)
        :aspect performance)
    :op2 (s8x7 / 遭遇-01
        :ARG0 (s8x8 / 出入口
            :part (s8s / station
                :name (s8n2 / name
                    :op1 "深圳"
                    :op2 "火车站")
                :ARG0-of (s8x2 / 位于-01
                    :ARG1 (s8c2 / city-district
                        :name (s8n3 / name
                            :op1 "罗湖")))))
        :ARG1 (s8x11 / 浸-01
            :ARG2 (s8x19 / 水)
            :aspect process)
        :mod (s8x12 / 同样)
        :aspect performance
        :cause-of (s8a2 / and
            :op1 (s8x17 / 困-01
                :ARG1 (s8x20 / 人
                    :quant (s8x21 / 约
                        :quant 100))
                :ARG2 (s8x18 / 站内
                    :part s8s)
                :aspect state)
            :op2 (s8x4 / 停驶-00
                :ARG1 (s8x9 / 列车
                    :ARG0-of (s8x10 / 开往-01
                        :ARG1 (s8x15 / 深圳)
                        :ARG2 (s8x13 / 地
                            :mod (s8x14 / 多))))
                :aspect state))))

# ::snt 9
# sentence level graph:
(s9x / 录得-01
    :ARG1 (s9x2 / 降雨量
        :quant 465.5
        :unit (s9x3 / 毫米)
        :duration (s9x4 / 小时
            :quant 12)
        :ARG1-of (s9h / have-degree-91
            :ARG2 (s9x5 / 高)
            :ARG3 (s9x6 / 新)
            :range (s9x7 / 以来
                :op1 (s9x8 / 纪录
                    :ARG2-of (s9e / exist-91
                        :ARG1 (s9x9 / 当地))))))
    :temporal (s9d / date-entity
        :day 8)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c2 / city
        :name (s10n / name
            :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10x2 / 排洪-01
            :aspect activity
            :temporal (s10d2 / date-entity
                :time (s10x8 / 00h15m)))
        :op2 (s10x3 / 加大-01
            :ARG1 (s10x4 / 流量
                :mod (s10x5 / 排洪-01)
                :aspect performance)
            :aspect performance
            :temporal (s10x7 / 后
                :op1 (s10t / temporal-quantity
                    :unit (s10x9 / 小时)
                    :quant 3))))
    :temporal (s10d3 / date-entity
        :weekday (s10w / 星期五)
        :dayperiod (s10x6 / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11n / name
                :op1 "港府"))
        :ARG1 (s11x2 / 排洪-01
            :temporal (s11d / date-entity
                :time (s11x19 / 00h00m))
            :aspect activity)
        :aspect performance
        :temporal (s11d3 / date-entity
            :day 7
            :time (s11x21 / 23h44m)))
    :op2 (s11x3 / 指-02
        :ARG0 (s11x12 / 官员)
        :ARG1 (s11a3 / and
            :op1 (s11x4 / 接获-01
                :ARG0 s11g
                :ARG1 (s11x13 / 通知
                    :source (s11c / city
                        :name (s11n2 / name
                            :op1 "深圳")))
                :temporal (s11x5 / 提早-01
                    :ARG2 (s11t / temporal-quantity
                        :unit (s11x9 / 分钟)
                        :quant 45))
                :aspect performance)
            :op2 (s11x6 / 联络-01
                :ARG0 s11g
                :ARG1 (s11x14 / 部门
                    :mod (s11x15 / 各))
                :ARG2 (s11x7 / 准备-02
                    :ARG0 (s11s / s11x15)
                    :aspect process)
                :aspect performance))
        :aspect state)
    :op3 (s11x8 / 表示-01
        :ARG0 s11g
        :ARG1 (s11e / exist-91
            :ARG1 (s11a2 / and
                :op1 (s11x10 / 浸-01
                    :ARG2 (s11x16 / 水)
                    :aspect process
                    :place (s11x17 / 区
                        :mod (s11x18 / 多)))
                :op2 s11x2)
            :ARG2 (s11x20 / 关系
                :mod (s11x11 / 直接))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / 形容-01
    :ARG0 (s12g / government-organization
        :name (s12n / name
            :op1 "港府"))
    :ARG1 (s12r / 雨势
        :possessor-of (s12l2 / city
            :name (s12n2 / name
                :op1 "香港")))
    :ARG2 (s12e / 遇-01
        :frequency (s12r3 / rate-entity-91
            :ARG1 1
            :ARG3 (s12t / temporal-quantity
                :quant 500
                :unit (s12x3 / 年)))
        :aspect habitual)
    :aspect state
    :ARG1-of (s12h2 / have-reason-91
        :ARG2 (s12h3 / have-value-91
            :ARG1 (s12x4 / 概率
                :mod (s12x6 / 达到-01
                    :ARG1 (s12x8 / 雨势
                        :mod (s12x9 / 如此))
                    :frequency (s12r5 / rate-entity-91
                        :ARG3 (s12t2 / temporal-quantity
                            :quant 1
                            :unit (s12x7 / 年)))))
            :ARG2 (s12r2 / rate-entity-91
                :ARG1 (s12x5 / 千分之二))
            :source (s12x10 / 雨量
                :ARG1-of (s12x11 / 记载-01
                    :aspect performance
                    :temporal (s12x12 / 过往)))
            :ARG2-of (s12h4 / have-reason-91
                :ARG1 (s12x2 / 应对-01
                    :aspect state
                    :ARG1-of (s12x13 / 提早-01
                        :ARG2 (s12x14 / 大幅))
                    :polarity -)))))

# ::snt 13
# sentence level graph:
(s13x / 说-01
    :ARG0 (s13i2 / individual-person
        :name (s13n / name
            :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13n2 / name
                    :op1 "政务司"))
            :ARG3 (s13r / 司长)))
    :ARG1 (s13a2 / and
        :op1 (s13x2 / 大-01
            :ARG0 (s13x17 / 雨势
                :possessor-of (s13x20 / 大雨
                    :mod (s13x15 / 这场))
                :ARG1-of (s13h3 / have-degree-92
                    :ARG2 (s13x14 / 非常)))
            :aspect state)
        :op2 (s13x13 / 提及-01
            :ARG0 (s13x22 / 同事
                :ARG2-of (s13h2 / have-rel-role-91
                    :ARG1 s13i2))
            :ARG1 (s13x23 / 遇-01
                :ARG1 s13x20
                :aspect habitual
                :frequency (s13r2 / rate-entity
                    :ARG1 1
                    :ARG3 (s13t / temporal-quantity
                        :quant 500
                        :unit (s13x12 / 年))))
            :aspect performance
            :mod (s13x5 / 正如))
        :op3 (s13a3 / and
            :op1 (s13x26 / 大-01
                :ARG0 s13x20
                :aspect state)
            :op2 (s13x28 / 突然-01
                :ARG0 s13x20
                :aspect state)
            :ARG2-of (s13h4 / have-reason-91
                :ARG1 (s13x3 / 低-01
                    :ARG0 (s13x16 / 程度
                        :possessor s13x20
                        :mod (s13x18 / 可预测))
                    :aspect state
                    :mod (s13x4 / 很)
                    :ARG2-of (s13h5 / have-reason-91
                        :ARG1 (s13x6 / 预告-01
                            :ARG0 (s13p / person
                                :refer-person 2nd
                                :refer-number plural)
                            :ARG1 s13x20
                            :ARG1-of (s13x7 / 提早-01
                                :ARG2 (s13x8 / 大幅))
                            :example (s13x9 / 应对-01
                                :ARG0 (s13s / s13p)
                                :ARG1 (s13n3 / natural-disaster
                                    :name (s13n4 / name
                                        :op1 "台风"
                                        :op2 "苏拉"))
                                :aspect performance)
                            :polarity -
                            :aspect performance)))))
        :quote s13x)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14m / and
    :snt1 (s14a3 / and
        :op1 (s14x / 宣布-01
            :ARG0 (s14x9 / 政府)
            :ARG1 (s14x4 / 启动-01
                :ARG1 (s14x7 / 状况
                    :mod (s14x8 / 极端))
                :aspect performance)
            :temporal (s14d / date-entity
                :dayperiod (s14x2 / 清晨)
                :time (s14x3 / 05h30m))
            :aspect performance)
        :op2 (s14b / but-91
            :ARG1 (s14x5 / 要求-01
                :ARG0 s14x9
                :ARG1 (s14x6 / 停课-01
                    :ARG0 (s14x10 / 学校
                        :mod (s14x11 / 所有))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14x12 / 呼吁-01
                :ARG0 s14x9
                :ARG1 (s14x47 / 雇主)
                :ARG2 (s14x17 / 参考-01
                    :ARG0 (s14x16 / 雇主)
                    :ARG1 (s14x22 / 情况
                        :possessor-of (s14x23 / 台风))
                    :ARG2 (s14x18 / 作-01
                        :ARG0 s14x16
                        :ARG1 (s14x19 / 安排-01
                            :ARG1 (s14x20 / 工作-01
                                :aspect process)
                            :mod (s14x21 / 弹性)
                            :aspect process)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :op3 (s14x24 / 发-01
            :ARG0 s14x9
            :ARG1 (s14x25 / 指引
                :ARG1-of (s14i3 / identity-91
                    :ARG1 (s14x27 / 要求-02
                        :ARG1 (s14x31 / 雇员
                            :subtraction (s14x32 / 人员
                                :mod (s14x33 / 必要)))
                        :ARG2 (s14x28 / 返回-01
                            :ARG1 (s14x29 / 地点
                                :place-of (s14x26 / 工作-01
                                    :aspect habitual))
                            :aspect performance)
                        :polarity -
                        :aspect state)))
            :aspect performance
            :mod (s14x30 / 另)
            :temporal (s14x48 / 直至
                :op1 (s14d2 / date-entity
                    :time (s14x49 / 许
                        :op1 (s14x50 / 07h00m))
                    :dayperiod (s14x51 / 早上)))))
    :snt2 (s14a4 / and
        :op1 (s14x13 / 解释-01
            :ARG0 (s14x34 / 当局)
            :ARG3 (s14i2 / identity-91
                :ARG1 s14x25
                :ARG2 (s14x36 / 资料
                    :mod (s14x37 / 补充))
                :aspect state)
            :aspect state)
        :op2 (s14x14 / 指-02
            :ARG0 s14x34
            :ARG1 (s14x38 / 行之有效-01
                :ARG0 (s14x39 / 机制)
                :aspect state)
            :aspect state)
        :op3 (s14x15 / 回应-01
            :ARG0 s14x34
            :ARG2 (s14u / umr-unknown
                :ARG2-of (s14h / have-reason-91
                    :ARG1 (s14x35 / 作出-01
                        :ARG1 (s14x45 / 要求-02)
                        :aspect performance
                        :polarity -
                        :temporal (s14x41 / 启动-01
                            :ARG0 s14x34
                            :ARG1 (s14x42 / 情况
                                :mod (s14x43 / 极端))
                            :aspect performance)
                        :manner (s14x44 / 一并))))
            :manner (s14x40 / 正面)
            :polarity -
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a2 / and
    :op1 (s15x / 使用-01
        :ARG1 (s15x6 / 系统
            :mod (s15x8 / 短讯
                :mod (s15x7 / 紧急))
            :ARG1-of (s15x2 / 搭建-01
                :aspect performance
                :manner (s15x12 / 使用-01
                    :ARG1 (s15m / monetary-quantity
                        :unit (s15x3 / 港元)
                        :quant "一亿五千万"))))
        :temporal (s15x4 / 暴雨)
        :polarity -
        :aspect performance)
    :op2 (s15x5 / 说-01
        :ARG0 (s15i3 / individual-person
            :name (s15n2 / name
                :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15g / government-organization
                    :name (s15n / name
                        :op1 "政务司"))
                :ARG3 (s15x9 / 副司长)))
        :ARG1 (s15x10 / 认为-01
            :ARG0 (s15p / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15x28 / 必要-01
                :ARG0 (s15x29 / 告知-01
                    :ARG1 (s15x18 / 情况
                        :mod (s15x19 / 明显
                            :mod (s15x20 / 如此)))
                    :ARG2 (s15x21 / 市民)
                    :instrument s15x6
                    :aspect performance)
                :polarity -
                :aspect state
                :ARG1-of (s15h2 / have-reason-91
                    :ARG2 (s15x11 / 知道-01
                        :ARG0 (s15x25 / 公众
                            :mod (s15x26 / 所有)
                            :mod (s15x27 / 清醒))
                        :ARG1 (s15x23 / 下-05
                            :ARG0 (s15x24 / 暴雨)
                            :aspect performance)
                        :aspect state))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x15)
        (s1x15 :overlap s1x10)
        (s1x15 :after s1x6)
        (s1x15 :after s1x)
        (s1x10 :overlap s1x12)
        (s1x10 :overlap s1x11)
        (present-reference :overlap s1x2)
        (document-creation-time :before s2x4)
        (s2x4 :overlap s2x)
        (s2x :overlap s2x11)
        (s2x :overlap s2x10)
        (s2x4 :overlap s2x6)
        (s3d :contained s3x9)
        (s3x9 :overlap s3x13)
        (s3x13 :overlap s3x17)
        (s2x11 :after s3d)
        (s4x :after s4x5)
        (document-creation-time :overlap s4x2)
        (s4x2 :overlap s4x)
        (s4x :overlap s4x7)
        (s4x7 :overlap s4x8)
        (document-creation-time :before s5x12)
        (s5x12 :contained s5x)
        (s5x12 :overlap s5x14)
        (s5x14 :overlap s5x2)
        (document-creation-time :before s6x)
        (s6x :after s6x2)
        (s6x :after s6x3)
        (document-creation-time :before s6x4)
        (s6x4 :before s6d)
        (s6d :contained s6x5)
        (s6x5 :after s6x6)
        (s6d :contained s6x6)
        (s6d :overlap s6x15)
        (document-creation-time :before s7r)
        (s7r :contained s7x)
        (s7x :before s7h2)
        (document-creation-time :before s8x)
        (s8x :overlap s8x7)
        (s8x7 :overlap s8x17)
        (s8x7 :overlap s8x10)
        (s8x7 :overlap s8x11)
        (s8x10 :overlap s8x4)
        (present-reference :overlap s8x3)
        (present-reference :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :contained s9x)
        (s9x :before s9e)
        (document-creation-time :before s10d3)
        (s10d3 :contained s10x)
        (s10d3 :after s10d2)
        (s10d2 :overlap s10x2)
        (s10d2 :after s10x7)
        (s10x7 :contained s10x3)
        (s10x2 :overlap s10x7)
        (document-creation-time :before s11d3)
        (s11d3 :after s11d)
        (s11d :overlap s11x2)
        (s11d3 :contained s11x)
        (s11x :overlap s11x3)
        (s11d3 :before s11x5)
        (s11x5 :contained s11x4)
        (s11x4 :after s11x6)
        (s11x6 :after s11x7)
        (s11x3 :after s11x8)
        (s11x8 :after s11x10)
        (s11x8 :after s11e)
        (document-creation-time :before s12x)
        (present-reference :overlap s12e)
        (present-reference :overlap s12x6)
        (s12x :overlap s12x11)
        (s12x :before s12x13)
        (s12x13 :before s12x2)
        (document-creation-time :before s13x)
        (s13x :overlap s13x2)
        (s13x :before s13x13)
        (present-reference :overlap s13x23)
        (s13x :overlap s13x26)
        (s13x :overlap s13x28)
        (s13x :overlap s13x3)
        (s13x13 :before s13x9)
        (s13x13 :before s13x7)
        (s13x7 :overlap s13x6)
        (document-creation-time :before s14d)
        (s14d :contained s14x)
        (s14x :after s14x4)
        (s14x :overlap s14x5)
        (s14x5 :after s14x6)
        (s14x5 :overlap s14x12)
        (s14x12 :after s14x17)
        (s14x17 :after s14x18)
        (s14x18 :after s14x20)
        (s14x18 :overlap s14x19)
        (s14d :after s14d2)
        (s14d2 :contained s14x24)
        (s14x24 :overlap s14x27)
        (s14x27 :overlap s14x26)
        (s14x24 :after s14x28)
        (s14x24 :after s14x13)
        (s14x13 :overlap s14x14)
        (s14x14 :overlap s14x38)
        (s14x14 :overlap s14x15)
        (s14x15 :before s14x41)
        (s14x41 :overlap s14x35)
        (s14x35 :overlap s14x45)
        (document-creation-time :before s15x12)
        (s15x12 :overlap s15x2)
        (s15x2 :after s15x4)
        (s15x4 :contained s15x)
        (s15x :after s15x5)
        (s15x5 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (s15x10 :overlap s15x28)
        (s15x28 :overlap s15x29))
    :modal ((root :modal author)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x17)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4x7)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x14)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-negative s6x3)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x15)
        (author :full-affirmative s6x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x17)
        (author :full-affirmative s8x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x3)
        (author :full-affirmative s10x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x6)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x10)
        (author :neutral-affirmative s11e)
        (author :full-affirmative s11x8)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12e)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x11)
        (author :full-negative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x23)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x26)
        (author :full-affirmative s13x28)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x9)
        (author :full-negative s13x6)
        (author :full-affirmative s13x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x20)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x18)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x12)
        (author :full-affirmative s14x26)
        (author :full-affirmative s14x28)
        (author :full-negative s14x27)
        (author :full-affirmative s14x24)
        (author :full-affirmative s14i2)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x38)
        (author :full-affirmative s14x14)
        (author :full-affirmative s14x35)
        (author :full-negative s14x35)
        (author :full-affirmative s14x41)
        (author :full-negative s14x15)
        (root :modal author)
        (s15i3 :full-affirmative s15x11)
        (root :modal author)
        (author :full-affirmative s15x2)
        (author :full-negative s15x)
        (author :full-affirmative s15x29)
        (author :full-negative s15x28)
        (author :full-affirmative s15x23)
        (author :full-affirmative s15x11)
        (s15i3 :full-negative s15x28))
    :coref ((s8c :same-entity s9x9)
        (s8x5 :same-event s13x20)))

### Differences between run 1 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 地 :part and; 地 :mod 多; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 遇-01 :frequency temporal-quantity
  you have, the gold does not: 地 :quant 多; 浸-01 :aspect performance; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; city; city :name name; name; name :op1 "香港"; 遇-01 :ARG1 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴; 影响-01 :aspect performance; 降-01 :aspect state; 降-01 :temporal 起; 起 ... (6 more)
  you have, the gold does not: and :op1 降-01; 降-01 :temporal date-entity; 降-01 :mod 普遍; 残留-01 :ARG1 云带; 残留-01 :ARG0 natural-disaster; name :op1 "海葵"; natural-disaster :mod 风暴; 残留-01 :aspect state; 影响-01 :ARG1 各区; 影响-01 :aspect process; 降-01 :aspect performance; and :op2 涌入-01; and; station :part 大堂 ... (6 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 重灾区 :quant 1; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91; include-91 :ARG1 and; and :op1 桌椅; and :op2 等; 等
  you have, the gold does not: and :op1 identity-91; 重灾区 :quant 一; 一; and :op2 淹没-01; and :op3 and; and; and :op1 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op2 漂浮-01; 杂物 :example 桌椅
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至 :op1 下午; and-91 :op3 需要-01; 站点 :quant "多" ... (2 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 暂停-01 :place city; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; 直至 :op1 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal 下午; and :op2 需要-01 ... (8 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 发出-01 :temporal 内; 内; 内 :quant 2; 内 :unit 小时; 发出-01 :manner 相继; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name; name; name :op1 "黑雨" ... (6 more)
  you have, the gold does not: organization :mod 机构; 机构; 机构 :mod 气象; 黑色 :mod 级别; 发出-01 :duration temporal-quantity; temporal-quantity :quant 2; 发出-01 :mod 相继; 维持-01 :ARG1 黑雨; 黑雨; 维持-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 超过; 超过; 超过 :quant 16 ... (4 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次; ordinal-entity :value 1; and :op2 指-02; 指-02; 指-02 :ARG0 government-organization ... (20 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :place 港; and :op3 上班-01; 上班族 :quant 大部分; 上班-01 :aspect activity; and :snt2 指-01; 指-01; 指-01 :ARG0 organization; organization; organization :name name; organization :mod 机构 ... (10 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :quant 158.1; 雨量 :unit 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91 ... (11 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :quant distance-quantity; distance-quantity; distance-quantity :quant 158.1; distance-quantity :unit 毫米; 雨量 :mod 小时; 小时; 小时 :quant 每; 每; 录得-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity ... (11 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG1 河; 河 :quant 1; 影响-01 :aspect performance; 出入口 :part station; station; station :name name; name :op2 "火车站"; 位于-01 :ARG0 station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 困-01 :ARG2 站内; 站内 :part station ... (11 more)
  you have, the gold does not: 隔-01 :instrument 河; 河 :quant 一; 一; 影响-01 :aspect process; 火车站 :part 出入口; 火车站; 火车站 :place city; city; city :name name; 位于-01 :ARG0 火车站; 位于-01 :aspect state; 浸-01 :aspect performance; and :op3 困-01; 困-01 :place 站内 ... (17 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :quant 465.5; 降雨量 :unit 毫米; 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; 以来 :op1 纪录; exist-91 :ARG2 纪录; exist-91 ... (1 more)
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :quant distance-quantity; distance-quantity; distance-quantity :quant 465.5; distance-quantity :unit 毫米; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高 ... (9 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 星期五; 午夜
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-00; 排洪-00; 排洪-00 :ARG0 city; 排洪-00 :aspect process; 开始-01 :temporal date-entity; 开始-01 :mod 会; 会; 开始-01 :aspect performance; 加大-01 :ARG0 city; 流量 :mod 排洪-00; 排洪-00
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG1 排洪-01; 排洪-01; 排洪-01 :temporal date-entity; 00h00m; 排洪-01 :aspect activity; 23h44m; and :op2 指-02; 指-02; 指-02 :ARG0 官员; 指-02 :ARG1 and; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01 ... (25 more)
  you have, the gold does not: 预告-01 :ARG1 排洪-00; 排洪-00; 排洪-00 :temporal date-entity; 排洪-00 :aspect process; and :op2 指-01; 指-01; 指-01 :ARG0 官员; 指-01 :ARG1 and; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 接获-01 :manner 提早; 提早; 提早 :extent temporal-quantity ... (20 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 达到-01 :frequency rate-entity-91; rate-entity-91 ... (21 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 遇-01 :ARG1 雨势; 形容-03 :aspect performance; and :op2 概率; 概率 :quant 千分之二; 概率 :mod 即; 即; 概率 :topic 达到-01 ... (17 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person ... (30 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 说-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 预告-01; person :refer-person 1st; 预告-01 :manner 提早; 提早; 提早 :degree 大幅; 预告-01 :mod 无法; 无法; 预告-01 :manner 应对-01 ... (40 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; 清晨; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01 ... (48 more)
  you have, the gold does not: and :snt1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-01; 要求-02 :aspect performance; but-91 :ARG2 and; and :op1 呼吁-01; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :mod 工作; 工作 ... (48 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; have-reason-91 :ARG1 必要-01; have-reason-91 ... (6 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument 使用-01; monetary-quantity :quant 一亿五千万; 使用-01 :place 暴雨; 使用-01 :aspect performance; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; 认为-01 :ARG1 have-cause-91; have-cause-91 ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (present-reference :overlap 遇-01(s1)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (document-creation-time :before 指-02(s6)); (指-02(s6) :before date-entity(s6)); (受伤-01(s6) :after 送院-00(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (author :full-affirmative 指-02(s6)) ... (110 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (document-creation-time :overlap 遇-01(s1)); (document-creation-time :before 降-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 降-01(s2)); (降-01(s2) :overlap 影响-01(s2)); (document-creation-time :before 涌入-01(s2)); (author :full-affirmative 残留-01(s2)); (city(s1) :same-entity city(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 邻近-01(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 恢复-01(s4)); (document-creation-time :before 下午(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 关闭-01(s4)); (city(s1) :same-entity city(s4)); (company(s2) :same-entity company(s4)); (document-creation-time :before 发出-01(s5)); (document-creation-time :before 维持-01(s5)); (document-creation-time :before 停课-01(s6)) ... (131 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: 地 :part and; 地 :mod 多; 多; 浸-01 :aspect process; 倾泻-01 :aspect process; 启动-01 :ARG0 s1c; s1c; 遇-01 :frequency temporal-quantity
  you have, the gold does not: 地 :quant 多; 浸-01 :aspect performance; 倾泻-01 :aspect performance; 启动-01 :ARG0 city; 遇-01 :ARG0 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :manner 普遍; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; identity-91 :ARG1 natural-disaster; identity-91; identity-91 :ARG2 风暴; 影响-01 :aspect performance; 降-01 :aspect state; and-91 :op2 涌入-01 ... (3 more)
  you have, the gold does not: and :op1 降-01; 降-01 :mod 普遍; 云带 :mod 残留; 残留; natural-disaster :part 云带; name :op1 "海葵"; natural-disaster :mod 风暴; 影响-01 :ARG1 各区; 影响-01 :aspect process; 降-01 :aspect activity; and :op2 涌入-01; and; station :part and; station :possessor organization ... (4 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; name :op1 "黄大仙"; name :op2 "中心"; 重灾区 :quant 1; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91; include-91 :ARG1 and; and :op1 桌椅 ... (3 more)
  you have, the gold does not: and :op1 identity-91; name :op1 "黄大仙中心"; 重灾区 :quant 一; 一; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect process; and :op4 漂浮-01; 杂物 :example 桌椅; 漂浮-01 :aspect process
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至 :op1 下午; 下午 ... (4 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :place city; 服务 :quant 所有; 服务 :mod 几乎; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; 直至 :op1 恢复-01; 恢复-01 :ARG0 服务; 恢复-01 :temporal date-entity ... (11 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 发出-01 :manner 相继; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name; name; name :op1 "黑雨"; 维持-01 :duration 超过-01; 超过-01 ... (4 more)
  you have, the gold does not: organization :mod 机构; 机构; 机构 :mod 气象; 黑色 :mod 级别; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 发出-01 :mod 相继; 维持-01 :ARG1 黑雨; 黑雨; 维持-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 超过; 超过; 超过 :quant 16 ... (4 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 停课-01; 停课-01 :ARG0 学校; 港 :possessor 学校; 港 :mod 全; 停课-01 :aspect performance; and :op2 上班-01; 上班族 :mod 大部分; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次; 次 ... (17 more)
  you have, the gold does not: and :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-00; 停课-00; 停课-00 :actor 学校; 学校 :mod 全; 学校 :place 港; 停课-00 :aspect performance; and :op3 上班-01; 上班族 :quant 大部分; 上班-01 :aspect activity; and :snt2 指-02; government-organization :mod 机构 ... (7 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG1 雨量; have-degree-91 :range 以来; 以来 :op1 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91; range-91; range-91 :ARG1 date-entity; date-entity :time 23h00m; 23h00m; range-91 :ARG2 date-entity ... (5 more)
  you have, the gold does not: and; and :op1 录得-01; 雨量 :mod 小时; 小时; 小时 :quant 每; 每; 录得-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-entity :time 11h; date-interval :op2 date-entity; and :op2 创下-01; 创下-01; 创下-01 :ARG0 雨量 ... (7 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01 :ARG1 河; 河 :quant 1; 影响-01 :aspect performance; 出入口 :part station; name :op1 "深圳"; name :op2 "火车站"; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 站内 :part station; 困-01 :aspect state; and :op2 停驶-00 ... (8 more)
  you have, the gold does not: 隔-01 :ARG1 city; 隔-01 :ARG0 河; 河 :quant 一; 影响-01 :aspect state; station :part 出入口; name :op1 "深圳火车站"; 位于-01 :aspect state; 浸-01 :aspect performance; and :op3 困-01; 困-01 :aspect performance; and :op4 停驶-00; 停驶-00 :theme 列车; 开往-00 :ARG1 列车; 开往-00 ... (7 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高; 新高; 新高 :temporal 以来; 创下-01 :place 当地; 创下-01 :mod 同样 ... (2 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 星期五; 午夜
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect process; 开始-01 :temporal date-entity; 开始-01 :mod 会; 会; 开始-01 :aspect performance; 加大-01 :ARG0 city; 流量 :mod 排洪; 排洪
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; 23h44m; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 提早-01; 提早-01 :ARG2 temporal-quantity; 联络-01 :ARG0 government-organization; 部门 :mod 各; 联络-01 :ARG2 准备-02 ... (19 more)
  you have, the gold does not: date-entity :time 00h; 排洪-01 :aspect performance; 接获-01 :ARG1 通知-00; 通知-00; 通知-00 :source city; 通知-00 :aspect performance; 接获-01 :manner 提早; 提早; 提早 :duration temporal-quantity; 部门 :quant 各; 联络-01 :ARG2 准备-01; 准备-01; 准备-01 :aspect performance; 指-02 :aspect performance ... (16 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 达到-01 :frequency rate-entity-91; rate-entity-91 ... (21 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 遇-01; 遇-01 :ARG0 雨势; 形容-03 :aspect performance; and :op2 概率; 概率 :quant 千分之二; 概率 :topic 达到-01; 达到-01 :manner 按照; 按照 ... (15 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 说-01 :ARG1 and; 大雨 :possessor 雨势; 大雨 :mod 这场; 这场; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; and :op2 提及-01; have-rel-role-91 :ARG2 同事; have-rel-role-91 ... (35 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 说-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 预告-01; 预告-01 :ARG0 我们; 我们; 我们 :refer-person 1st; 我们 :refer-number plural; 预告-01 :mod 无法; 无法; 预告-01 :manner 如 ... (41 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; 清晨; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 停课-01; 停课-01; 停课-01 :ARG0 学校; 学校 :mod 所有; 停课-01 :aspect performance; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01 ... (53 more)
  you have, the gold does not: and :snt1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; and :op2 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 学校; 学校 :quant 所有; 要求-02 :ARG2 停课-00; 停课-00; 停课-00 :actor 学校; 停课-00 :aspect performance; 要求-02 :aspect performance; but-91 :ARG2 and; and :op1 呼吁-01 ... (56 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; monetary-quantity :quant "一亿五千万"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01 :ARG1 必要-01; 必要-01 :ARG0 告知-01; 明显 :mod 如此; 告知-01 :instrument 系统; have-reason-91 :ARG1 必要-01 ... (4 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument 使用-01; monetary-quantity :quant 150000000; 使用-01 :aspect performance; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 必要-01 ... (14 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (受伤-01(s6) :after 送院-00(s6)) ... (112 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 浸-01(s1)); (document-creation-time :before 倾泻-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-03(s1)); (document-creation-time :overlap 遇-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 降-01(s2)); (document-creation-time :before 降-01(s2)); (降-01(s2) :overlap 影响-01(s2)); (document-creation-time :before 涌入-01(s2)); (暴雨(s1) :same-entity 暴雨(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :before 邻近-01(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :before 恢复-01(s4)); (document-creation-time :before 需要-01(s4)); (需要-01(s4) :before 关闭-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (document-creation-time :before 维持-01(s5)); (document-creation-time :before 停课-00(s6)); (document-creation-time :before 上班-01(s6)) ... (123 more)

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
