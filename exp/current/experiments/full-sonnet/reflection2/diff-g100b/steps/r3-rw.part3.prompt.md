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

- These notes apply to every document: biographies, programme descriptions and news. Many of the rules below were broken in both practice runs, so check your output against each one before you finish.

**Form**
- Never use `:poss`; write `:possessor`. Never use `:domain`, `:beneficiary`, or `:time` on an event. Do not invent role names (no `:quote-of` on an `or`, no `:frequency (通常)`).
- Write one graph per sentence line. Never use `multi-sentence`.
  - Use `(x / and :snt1 … :snt2 …)` only when the line holds two sentences ended by 。.
  - Two clauses of one sentence joined by a comma → `and :op1 … :op2 …`, never `:snt`.
- Every concept needs its own variable: `:mod (s1x / 同性)`, never `:mod 同性`. Only numbers and `-`/`+` are bare.
- Do not quote a phrase as a string: break it into its parts. Name strings, however, stay quoted: `:op1 "方济各"`.
- Never put `:modal-strength` in a sentence graph.
- Within one sentence, a pronoun or 这 whose antecedent is in the same sentence is the antecedent's variable again, not a new node.
  - 方济各于2013年当选教宗，他一直试图… → the ARG0 of 试图-01 is the 方济各 variable. Never write a new `individual-person :refer-person 3rd`.
  - 海蒂·克隆…，她会担任… → the ARG0 of 担任-01 is the 海蒂 variable.
  - 他们选择了 Michelle, with 他们 = 保持真我队 → :ARG0 is the team variable.
  - 本集为第十一季回顾，所有第十一季的设计师… → the 设计师 node gets `:part` pointing to the same implicit-argument variable used in 回顾-01.
  - A 这 that refers back to the clause just before it is that event: 神父将被允许…为同性伴侣祝福，这…具有重要意义 → `(允许-01 :ARG1 (祝福-01 …) :ARG0-of (具有-01 :ARG1 (意义 …) :affectee …))`. Do not write a 这 node and an `and` root.
- Do not add an `and` root just to attach a trailing clause about the same subject. 节目X是…节目，在2013年由美国首播 → `(identity-91 :ARG1 (show :ARG0-of (首播-01 :place (country 美国) :temporal date)) :ARG2 (节目 …))`.
- Do not add an implicit-argument for an unexpressed generic subject inside an embedded clause (…时，不应受到道德考究 has no subject node). Use implicit-argument only for the dropped subject of a main predicate that needs one.

**Senses: use the exact word of the sentence, then look it up**
- The predicate is the word as written, not a synonym or a shorter form:
  - 现任 → 现任-01 (not 任 + 现).
  - 自办 → 自办-01 (not 创办).
  - 到 → 到-01 (not 前往).
  - 分配 → 分配-01 (not 分-01).
  - 放到 → 放到-01 (not 放).
  - 带队 → 带队-01 (not 带 + 队).
  - 获评为 → 评为-01. 不再 → 不再-01. 出任 → 出任-01. 连任 → 连任-01. 收礼 → 收礼-01.
  - Exception: 分为两队 → `分-01` (ARG0 the divider, ARG1 the people divided, ARG2 the groups).
  - 存在 → 存在-01 (not exist-91): 教育意识存在问题 → `(存在-01 :ARG0 (意识 …) :ARG1 (问题))`.
- Run propbank_lookup on every predicate, including idioms and two-character verbs, and use the sense it gives.
  - Use `-00` only when the lookup returns nothing.
  - Exception: the gold wrote 停驶-01 and 失联-01, which are not in the lookup.
  - The runs wrongly wrote -00 or a bare word for words the lookup has: 封闭-01, 离谱-01, 接驳-01, 损毁-01, 虚报-01, 招生-01, 脱颖而出-01, 参政-01, 作出-01, 体检-01, 得到-01, 来到-01, 胜出-01, 刊登-01, 刊载-01, 用作-01, 创办-01, 采用-01, 选出-01, 点出-01, 回顾-01, 运用-01, 贴出-01, 移除-01 (never 移除-00), 散落-01, 留-01, 罹难-01, 受伤-01, 留置-01, 倒塌-01, 半倒-01, 适逢-01, 具有-01, 进行-01, 出现-01, 成为-01, 坚定-01, 表明-01, 结合-01, 受到-01, 视-01, 吸引-01.
- Do not drop a verb that governs another verb. Each of these is its own predicate:
  - 开始自学X → `(开始-01 :ARG0 he :ARG1 (自学-01 …))`.
  - 到山东招生 → `(到-01 :ARG0 org :ARG1 (province 山东) :purpose (招生-01 :ARG0 org))`.
  - 赴国外担任评委 → `(赴-01 :ARG0 he :ARG1 (国外) :purpose (担任-01 …))`.
  - 进入政界参政 → `(进入-01 :ARG1 (政界) :purpose (参政-01) :temporal (从此))`.
- Instrumental verb + main verb: the first verb is the head and the main verb is its `:purpose`. Under 须, the head is 须-01's ARG1. Both runs wrongly made 设计 the head with `:manner`.
  - 以花和五金素材作为材料，设计一个系列 → `(须-01 :ARG0 设计师 :ARG1 (作为-01 :ARG1 (and 花 素材) :ARG2 (材料 …) :purpose (设计-01 …)))`. The same for 以胶带作为材料设计….
  - 运用一万美元的预算设计系列 → `(运用-01 :ARG0 设计师 :ARG1 (预算 …) :purpose (设计-01 …))`.
  - 运用软件设计布料，并运用其布料设计时装 → two 运用-01, each with its `:purpose`.
  - 运用剩下的时间完成工作 → `(运用-01 :purpose (完成-01 …))`.
  - 以X为灵感，设计Y → `(为-02 :ARG0 X :ARG1 (灵感) :purpose (设计-01 …))`.
  - 前往X汲取灵感设计Y → `(前往-01 :purpose (and (汲取-01 …) (设计-01 …)))`.
- 进行 has two senses:
  - Transitive (进行对比, 进行监督) → 进行-01 (ARG0 the agent, ARG1 the activity).
  - Intransitive, with the activity as subject (所有挑战赛都会以队制形式进行) → ALWAYS `进行-04` (never 进行-01) with `:ARG0 (the activity)`. Write the manner as `:manner (形式 :mod (队制))`, keep `:mod (都)`, and use `:aspect performance`. Both runs wrote 进行-01.
- 称:
  - 称 meaning "say / claim" → 称-02 (ARG0 the speaker, ARG1 the content).
  - 称其“…” (calls / describes him as …) → 称-01 (ARG0 the speaker, ARG1 the person, ARG2 the description).
- Roles of other verbs, from the lookup or the gold:
  - 不再-01: ARG0 is the event that stops, not the person. 至2010年7月不再担任 → `(不再-01 :ARG0 (担任-01 :ARG0 he :ARG1 title) :temporal (至 :op1 date))`.
  - 被聘为X → `聘-01 :ARG0 hirer :ARG1 person :ARG2 X` (not 聘为-01).
  - 告知-01: ARG1 the content, ARG2 the person told (the lookup). When designers are told several things (…不会以队制进行，但鉴于…会有助手协助…，而助手却为…), all the clauses are one `and` under 告知-01's ARG1. Do not write but-91.
  - 用作-01: ARG1 the thing used, ARG2 the use. 礼服用作宣传 → `(礼服 :ARG1-of (用作-01 :ARG2 (宣传-01 …) :aspect state))`.
  - 取代-01: ARG0 the one who replaces, ARG1 the one replaced, ARG2 the position. 设计师取代迈可·寇斯在评审的位置 → `(取代-01 :ARG0 设计师 :ARG1 person :ARG2 (位置 …))`.
  - 指导-02 when a person is guided (ARG1 the person), with `:aspect performance`: 指导顾问 → `(顾问 :ARG0-of (指导-02 :ARG1 设计师 :aspect performance))`.
  - 专访-01: ARG0 the interviewer (the magazine), ARG1 the person interviewed. 美丽佳人的杂志内页特别专访 → `(专访-01 :ARG0 (magazine …) :ARG1 winner :mod (内页 :part (杂志)) :mod (特别))`.
  - 争取-01 (争取冠军头衔): `:aspect performance`, not activity.
  - 刊登美丽佳人 (appear in the magazine) → `刊登-01 :ARG0 magazine`.
  - 离谱-01: ARG0 the thing that is outrageous.
  - 发生 地震 → `(发生-01 :ARG1 (地震-01 …) :place PLACE)`. The place goes on 发生-01, not on 地震.
  - Elsewhere 地震 is a bare noun `(地震)`: 地震期间, 该次地震, 受地震影响, 地震发生时, 7次…的地震.
  - 罹难-01, 受伤-01, 失联-01 and 留置-01: the person is ARG1.
  - 停驶-01 and 封闭-01: the line or road is ARG1.
  - 造成-01: ARG1 the casualties, ARG2 the damage events.
  - 受到…损毁 → `(损毁-01 :ARG1 things)`.
  - 选择 X 加入 Y → `(选择-01 :ARG0 … :ARG1 (队员 :ARG0-of (加入-01 :ARG1 Y)))`.
  - The same pattern for 吸引X进入Y → `(吸引-01 :ARG1 (群体 :ARG0-of (进入-01 :ARG1 教会)) :manner …)`, not 吸引-02 with ARG2.
  - X会有Y协助Z完成作品 → `(协助-02 :ARG0 Y :ARG1 Z :ARG2 (完成-01 …))`, with no have-91.
  - Passive 被允许 (no allower) → the allowed event is ARG1 and the person is that event's ARG0: 神父被允许祝福X → `(允许-01 :ARG1 (祝福-01 :ARG0 神父 :ARG1 X))`. Do not write 允许 :ARG1 神父 :ARG2 event.
  - 视X为Y → `(视-01 :ARG0 subject :ARG1 X :ARG2 Y)`. The subject is the sentence's speaker or organization (re-entrancy), not implicit-argument.
  - 坚定-01: ARG1 the thing that stays firm (新声明), `:topic` for 在…方面.
  - 同性伴侣结合 → `(结合-01 :ARG1 (伴侣 :mod (同性)))`. 民事结合 → `(结合 :mod (民事))`.
  - 国歌的使用出现了乱象 → `(出现-01 :ARG0 (使用-01 :ARG1 国歌) :ARG1 (乱象 …))`.
  - 被X评选为Y → `(评选-01 :ARG0 X :ARG1 Y :ARG2 person)`. 获评为“award” → `(评为-01 :ARG1 person :ARG2 award)`.
  - 通过体检、政审 → `(通过-03 :ARG0 person :ARG1 (and (体检) (政审)))`: 体检 as the object of 通过 is a noun.
  - 未满年龄要求 → `(满-02 :ARG0 (年龄) :ARG1 (要求) :polarity -)`.
- Senses to choose with care:
  - 认为-02 (ARG1 the content). The gold also used 认为-01 with ARG0 and ARG1.
  - 评价-02: ARG0 the speaker, ARG1 the person, ARG2 what is said.
  - 誉为-01 (ARG0, ARG1 the one praised, ARG2 what it is praised as).
  - 呼吁-01: ARG2 the action, often `(让-02 :ARG1 people :ARG2 event)`.
  - 了解-02 (to know), 摸索-02.
  - 反映-02 for "reflect / bring out" (反映出来), with ARG1 the thing reflected. 通过立法反映 → `:medium (立法-01)`.
  - 受到-02 for 受到欢迎. 受到考究 → `受到-01 :ARG1 (考究 :topic (道德))`.
  - 具-01 for 最具 (ARG0 the entity).
  - 表决-01: 表决通过X → `(表决-01 :ARG0 meeting :ARG1 (通过-01 :ARG1 X))`.
  - 有别-01 (ARG0 本季, ARG1 各季).
  - 包含-01 (ARG0 the whole, ARG1 the part).
  - 要求-02 (ARG1 the person asked, ARG2 the event). Do not add an implicit ARG0.
  - 批准 a document → 批准-02. 批准 that someone may do something → 批准-01 :ARG1 event.
  - Also: 地震-01, 自学-01, 报名-01, 入选-01, 满-02, 为主-01, 成长-01, 决定-01.
- Chinese PropBank often numbers the theme ARG0. Follow the roleset exactly:
  - 入选-01: ARG0 the one selected.
  - 成为-01: ARG0 the theme, ARG1 what it becomes.
  - 具有-01: ARG0 the entity, ARG1 what it has.
  - 满-02: ARG0 the entity, ARG1 the point reached. 未满15岁 → `(满-02 :ARG0 他 :ARG1 (temporal-quantity :quant 15 :unit (岁)) :polarity -)`.
  - 分配-01: ARG1 the task, ARG2 the person it is given to.
- Adjectives in a description that have a roleset are predicates with ARG0 the thing described: 动作朴实大方，适度严谨 → `(and (朴实-01 :ARG0 动作) (大方-01 :ARG0 动作) (适度-01 …) (严谨-01 …))`. Use have-mod-91 only when there is no roleset.
- 知名:
  - As a predicate → 知名-01 (ARG0 the famous one).
  - Before a noun → `:mod (知名)`: 知名演员 → `(演员 :mod (知名))`.
- A light verb + event noun becomes one predicate: 做出决定 → `决定-01`.
- Other event nouns with a roleset also become predicates: 提案-01, 专访-01, 价值-01, 竞赛-01 (`节目 :mod (竞赛-01 :aspect performance)`), 投票-01, 心爱-01, 有关-01, 帮助-01 (上帝帮助 → `(帮助-01 :ARG0 上帝)`).
- 提案 is ALWAYS 提案-01 with ARG0 the proposer. 为X立法 → `立法-01 :affectee X`, never ARG1:
  - 他提出为国歌立法的提案 → `(提出-01 :ARG0 he :ARG1 (提案-01 :ARG0 he :ARG1 (立法-01 :affectee (国歌) :aspect process)))`.
  - 为我们的国歌立法 → `(立法-01 :affectee (国歌 :possessor (person :refer-person 1st :refer-number plural)))`.
- 设计:
  - Someone's or the winning design (其设计, 优胜设计, 其心爱设计) → `(设计-01 :ARG0 designer …)`. 其优胜设计 → `(设计-01 :ARG0 优胜者 :mod (优胜))`.
  - A counted design (6款设计) stays the noun 设计.
- Nouns with no roleset stay bare nouns:
  - 考究, 分析, 缓和.
  - 祝福 as a noun subject or object (接受祝福, 祝福是一种仪式) → `(祝福)`. As a modifier: `仪式 :mod (祝福)`.
  - Verbal 祝福 (神父祝福X) → 祝福-01.
- 让 meaning "make / let" is its own predicate: `(让-02 :ARG0 causer :ARG1 person :ARG2 event)`. 让他再次体检的通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 …)))`.
- Modal words:
  - In rules, challenge texts and a person's stated opinion, these are predicates with the event as their ARG0: 必须 → 必须-01, 理应 → 理应-00. 须 → `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`.
  - 认为 A，理应 B，所以必须 C (于海认为…) → `(认为-02 :ARG1 (have-reason-91 :ARG1 (必须-01 :ARG0 (立法-01 :purpose (保护-01 …))) :ARG2 (have-reason-91 :ARG1 (理应-00 :ARG0 (受到-01 :ARG1 (保护-01 :ARG0 法律 …))) :ARG2 (and identity-91 identity-91))))`.
  - In news reporting (该文件指出，神父必须…做出决定), the gold wrote no modal node: the event 决定-01 is directly the ARG1 of 指出. Never turn 必须 into 须-01.
- These words get no node: 可, 可以, 能, 能够, 不能, 应, 应该 (as an auxiliary), 不可, 不应, 会, 将, 要, 只好. They only change the modal triple at document level (see Document level).

**People, pronouns and nouns**
- A named person:
  - In biographies and programme descriptions → `individual-person`, in every sentence (never switch to `person` partway through). This includes people mentioned only once (迈可·寇斯 was `person` once in the gold, but use individual-person).
  - In news, the gold of the Taiwan earthquake/politics article mostly used `individual-person`, while the Vatican article used `person`. Pick one per document and keep it.
  - Never add `:refer-person` / `:refer-number` to a named person.
- X们 on a common noun → the noun with `:refer-number plural`: 评审们 → `(评审 :refer-number plural)`, never a node 评审们. Both runs got this wrong.
- Pronouns with no antecedent in the sentence:
  - 他 / 她 → `(individual-person :refer-person 3rd :refer-number singular)`. 幼年的他 → add `:mod (幼年)`.
  - 我们 → `(person :refer-person 1st :refer-number plural)`. 咱…大家 → `:refer-person incl`.
  - 这 used as subject or object, with no clause to point back to → `(x / 这)`.
- An unnamed human is never `person`. Keep the Chinese word:
  - 人, 别人, 网友, 评审, 孩子, 神父. 人们 → `(人们)`.
  - 所有人 → `(人 :quant (所有))`. 同性恋者 → `(者 :mod (同性恋))`. 建议人 → `(人 :ARG0-of (建议-01 …))`.
- Keep these as one node, do not split them:
  - 优胜者 (never `者 :mod 优胜`; 优胜的两位设计师 → `(优胜者 :quant 2 :unit (位))`).
  - 本季, 本集, 侍应服, 球童服, 国家级, 时尚之都, 性行为, 天主教会, 别人, 视唱练耳, 生死战.
- A dropped subject is `(x / implicit-argument)`. A missing predicate is `(x / implicit-predicate :ARG1 …)`.
  - 两人一队 → `(implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1))`.
  - 第十一季回顾 → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))) :aspect performance)`.
  - 不应被要求达到完美及彻底道德分析 → `(and :op1 (达到-01 …) :op2 (implicit-predicate :ARG1 (分析 …)))`.
- 本季的X (主持人, 冠军, 往事) → `(X :mod (本季))`, not `:possessor`.
- Compound words are split into a head + modifier:
  - 性少数群体 → `(群体 :mod (性 :mod (少数)))`. 天主教堂 → `(教堂 :mod (天主))`.
  - 电视广告 → `(广告 :mod (电视))`.
  - 杂志内页 / 杂志封面 → `(内页 :part (杂志))`, `(封面 :part (杂志))`. 杂志封面时装 → `(时装 :mod (封面 :part (杂志)))`.
  - 高级定制时装 → `(时装 :manner (定制) :mod (高级))`.
  - 样板戏片段 → `(片段 :part (戏 :topic (样板)))`.
- When the first part names the subject or field, use `:topic`:
  - 工程兵 → `(兵 :topic (工程))`. The same for 二奶歌, 商业活动, 庆典活动 and 道德考究.
  - 语录歌 → `(歌 :topic (语录))`.
  - 乐评界 → `(界 :topic (乐评))` (never one node 乐评界).
  - 音乐比赛 → `(比赛 :topic (音乐))`.
  - 爱国主义 → `(主义 :topic (爱国))`.
  - 缝纫助手 → `(助手 :topic (缝纫))`.
  - 时装系列 / 秋装系列 → `(系列 :topic …)`.
  - 毕业晚会 → `(晚会 :topic (毕业))`, also on its own (前往毕业晚会). 毕业晚会礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`.
  - 香水发布会 / 香水品牌 → `:topic (香水)`.
  - 时尚编辑 → `(编辑 :topic (时尚))`. But 时尚专栏总监 → `(总监 :mod (专栏 :mod (时尚)))`.
  - 乒乓社交俱乐部 → `(俱乐部 :topic (社交 :mod (乒乓)))`.
  - 中国故事 → `(故事 :topic (country :name …))`.
- 在X方面 / 在X问题上 qualifying a stance or claim → `:topic X`, with no 方面 node:
  - 在这个问题上的立场 → `(立场 :topic (问题 :mod (这个)))`.
  - 教会对婚姻的传统教义 → `(教义 :mod (传统) :topic (婚姻) :possessor (教会))`.
  - Exception: 在速度、力度等方面没有统一标准 → `(exist-91 :ARG1 (方面 :example (and …)) :ARG2 (标准 :mod (统一)) :polarity -)`.
- X的Y, where X is a kind rather than an owner, is `:mod`: 婚礼的服饰及手势 → `(and (服饰 :mod 婚礼) (手势 :mod 婚礼))`.
- Y in a containing group (天主教会中的社区) → `(社区 :part (天主教会 …))`.
- A unit inside an organization: 解放军总政治部 → `(政治部 :mod (总) :part (armed-organization :name (name :op1 "解放军")))`.
- 院校学习阶段 → `(阶段 :duration-of (学习-01 :ARG0 he :place (院校)) :mod (正规) :mod (紧张))`.
- Places and times:
  - 本次挑战的材料 → `(材料 :place (挑战 :mod (本次)))`.
  - 下一场挑战的淘汰豁免权 → `(淘汰-01 … :place (挑战 :mod (下一场)))`, not `:temporal`.
  - 以往各季 → `(各季 :temporal (以往))`. 在历史上 → `:place (历史)`.
- 在天主教堂，祝福是… → `:place` goes on the subject 祝福, not on identity-91.
- Counting articles in a definition:
  - 一种X is dropped: `(仪式 …)`, with no quant or unit.
  - 是一个X节目 keeps them: `(节目 :quant 1 :unit (个) …)`.
- Negated adjectives or nouns: 不尊重 → `(尊重 :polarity -)`.
- "X or Y" lists use `or`: a list of kinds of behaviour joined with "or", and 在婚丧、商业活动中 → `:place (or (婚丧) (活动 :topic (商业)))`.
- Classifiers are `:unit` next to `:quant`:
  - 16位设计师 → `(设计师 :quant 16 :unit (位))`.
  - The same goes for 份, 款, 名, 个, 辆, 部, 套, 则, 次, 场, 所, 处, 栋.
  - 这一变化 → `(变化 :mod (这) :quant 1)`.
  - 一男一女 → `(男 :quant (一))`, `(女 :quant (一))`.
- Vague numbers are concept nodes: `:quant (x / 几)`, `(x / 多)`, `(x / 许多)`, `(x / 数)`, `(x / 十余)`. Keep the word written: 数天 → 数, not 几. 70多岁 → `:age (多 :op1 70)`.
- Money and time units:
  - Digits with 万 stay as written: 5.6万元 → `:quant 5.6 :unit (万元)`.
  - Chinese-numeral amounts become full digits in 美元 or 元:
    - 五万美元 → `:quant 50000 :unit (美元)`.
    - 二万五千美元 → 25000.
    - 一万美元 → 10000.
  - A sum that names a thing (十万美元创业金) → `(创业金 :ARG1-of (identity-91 :ARG2 (monetary-quantity …)))`.
  - `(temporal-quantity :quant 1 :unit (天))`; also `(月)`, `(年)`, `(岁)`.
- Measurements:
  - 震级7.2级 → `(seismic-quantity :quant 7.2 :unit (级))`.
  - 规模达7.0以上的地震 → `(地震 :mod (seismic-quantity :quant 7.0 :scale (以上)))`.
  - 15.5千米 → `(distance-quantity :quant 15.5 :unit (千米))`.
  - 北纬23.77度 → `(location :direction (北) :quant 23.77 :unit (度))`.
  - 2013年型汽车 → `(vehicle … :mod (型 :temporal (date-entity :year 2013)))`.
- Distributives:
  - 每位设计师 → `(设计师 :mod (每位))`.
  - 每队设计师 → `(设计师 :part (每队))`.
  - 两队设计师 → `(设计师 :part (队 :quant 2))`.
  - 剩下的N强设计师 → `(设计师 :mod (N强) :ARG0-of (剩下-01 :aspect state))`. 剩下的时间 → `(时间 :mod (剩下))`.

**Named entities**
- A quoted title of an event, show or award is one name containing all its words, ordinals included:
  - “中国首届非职业优秀管乐团队展演” → `(show :name (name :op1 "中国" :op2 "首届" … :op7 "展演"))`.
  - “第四届北京十大杰出青年” → `(award :name (name :op1 "北京" … :op4 "青年") :ord (ordinal-entity :value 4 :unit (届)))`.
- A quoted honorary description or an article title that is an ordinary phrase is NOT a name. Break it into its parts:
  - 授予“德艺双馨的名师名家” → `:ARG1 (and (名师 :mod (德艺双馨)) (名家 :mod 德艺双馨))`.
  - 以《军中第一青年指挥》为题评价于海 → `(评价-02 :ARG0 paper :ARG1 于海 :instrument (题 :ARG0-of (为-01 :ARG1 (指挥 :mod (青年) :place (军中) :ord (ordinal-entity :value 1)))))`.
- Without quotes, an ordinal is not part of the name: `:ord (ordinal-entity :value 11 :unit (届))`.
  - In 第十一届全国政协委员, the ordinal goes on the organization (政协), not on 委员.
  - 第十一届、十二届全国政协委员 → `:ord (and (ordinal-entity 11 …) (ordinal-entity 12 …))` on the organization, with one 委员.
- 最后一场挑战 → `:ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场))`.
- A TV programme or season: 天桥骄子第十一季 → `(show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季)))`.
- How to split a name into ops:
  - Write a name with every word the sentence separates. 美丽 佳人 杂志 → three ops. Lexus GS 汽车 → three ops. 恒春 地震 → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`. 台湾 花莲 县 近海 → `(近海 :part-of (county :name (name :op1 "台湾" :op2 "花莲" :op3 "县")))`.
  - A name written as one token stays one op: "中横公路", "苏花公路", "所罗门·R·古根汉美术馆", "海蒂·克隆", "惠普公司".
- Province + city (山东日照) is two entities, every time (place of origin, birthplace): `(city :name (name :op1 "日照") :place (province :name (name :op1 "山东")))`. Never one name "山东 日照".
- Organization types:

  | Named entity | Type |
  |---|---|
  | 国务院, 全国人大常委会, 全国艺术教育委员会, 中央气象署, 县议会 | `government-organization` |
  | 全国政协 | `political-organization` |
  | 国民党, 民进党 | `political-party` |
  | 协会, 学会, 文联 | `organization` (gold in the last document) or `association` |
  | 解放军军乐团 | `armed-organization` |
  | Magazines, and 《音乐周报》 | `magazine` (once `publication`) |
  | Newspapers (报, 解放军报) | `newspaper` |
  | Companies and brands (SPiN, 惠普, 欧莱雅, 罗德与泰勒) | `company` |
  | Teams (梦之队) | `organization` |
  | 天主教 | `religious-organization` |
  | 梵蒂冈 | `country` |
  | A ministry (教义部) | `organization` |
  | Named schools and universities | `university` or `school` |

- Other named things:
  - Facebook → `platform`. A museum → `museum`.
  - Named roads (中横公路, 苏花改) → `road`. 台铁北回线 → `(railway-line :name (name :op1 "台铁" :op2 "北回线"))`. 高铁 is a plain noun `(高铁)`.
  - 全台 → `(region :name (name :op1 "全" :op2 "台"))`.
  - Festivals, and named 夏令营 listed with festivals → `festival`, with the name split into words. 文化大革命 → `event`. A car model → `vehicle`.
- A foreign-script name in brackets after a Chinese name gets its own node: `:ARG1-of (identity-91 :ARG2 (person :name …))`.

**Office titles: write `have-org-role-91`, not -92**
- The title is the head node, with the role attached by `:ARG3-of`. Do not give the role an ARG1: `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name …)))`.
  - This applies also to a title after an organization name used as a companion: 联同美丽佳人杂志时尚专栏总监 → `(总监 :mod (专栏 …) :ARG3-of (have-org-role-91 :ARG2 (magazine …)))`, not `:part magazine`.
  - The same for 美丽佳人高级时尚编辑.
- Under 任 / 现任 / 担任 / 出任 / 当选 / 聘 / 推举, the verb's ARG1 (ARG2 for 聘 and 推举) is that title node. With no organization: 当选教宗 → `当选-01 :ARG1 (教宗)`, with no have-org-role. 连任 has no ARG1.
- Several titles in one organization: `(and :op1 (演奏员 :ARG3-of h) :op2 (指挥 :ARG3-of h))`, re-using one have-org-role-91 h.
  - 任A、B、C (no 先后) → `consecutive` instead of `and`.
  - 先后任A、B、C → `and`, with `:mod (先后)` on 任-01.
- A title in apposition to a named person (news) → `(person :name … :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (教宗)))`. This holds even without an organization: 教宗方济各 → `:ARG1-of (have-org-role-91 :ARG3 (教宗))`.
- These get no have-org-role-91:
  - A title without an organization (艺术总监, 评委, 首任主席) that is not in apposition.
  - X等十余所大学的兼职教授 → `(教授 :mod (兼职) :place (大学 :quant (十余) :unit (所) :example (and school school school (等))))`.
  - 比赛的评委 → `(评委 :place (比赛 …))`.

**Copulas and descriptions**
- Copular 是 / 为 and appositive descriptions use `identity-91` (ARG1 the subject, ARG2 the description).
  - Use one identity-91 per description, joined under `and`.
  - A list of titles after one 是 (他是A，B，C) → one identity-91 whose ARG2 is `(and A B C)`.
  - X不是罪，但Y是 → two identity-91, each with its own 罪 node.
- A colon or 当中 that lists the members of a group → `include-91`:
  - 欧洲的时尚之都：伦敦、巴黎… → `(时尚之都 :ARG1-of (include-91 :ARG2 (and city …)))`.
  - 系列当中的3款设计 → `(设计 :ARG1-of (include-91 :ARG2 (系列 …)))`.
- Adjective predicates with no roleset → `have-mod-91`:
  - 乐谱版本不统一 → `(have-mod-91 版本 (统一) :polarity -)`.
  - 两队人数不均 → `(have-mod-91 :ARG1 (人数 :part (队 :quant 2)) :ARG2 (不均))`.
- 位于 X → `have-place-91` (ARG1 the thing, ARG2 the place). Never 位于-01.
- 有 introducing participants of an event inside a time span is dropped: 本季有16位设计师争取冠军头衔 → `(争取-01 :ARG0 (设计师 …) :ARG1 (头衔) :temporal (本季) :aspect performance)`, not exist-91.
- Other locative or thetic 有 → `exist-91`.
  - 是 + a location-like phrase → `exist-91`: 婚姻是一男一女之间 → `(exist-91 :ARG1 (之间 :op1 (and 男 女)) :ARG2 婚姻)`.
  - X中有Y → `(exist-91 :ARG1 (中 :op1 X) :ARG2 Y)`; the second time, re-use the same 中 node.
  - 立场有了一定的缓和 → `(exist-91 :ARG1 立场 :ARG2 (缓和 :mod (一定)))`.
- Possession → `have-91`.
  - 有N美元的预算和N天的时间完成作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 …)) :purpose (完成-01 …))`.
  - When each thing has its own purpose (有200美元的预算购买其他布料和两天的时间完成作品), write two have-91 under `and`, each with its own `:purpose`.
- 有了 + event noun → `(have-91 他 (掌握-01 …))`, with `:aspect state` on both.
- Place of origin: `(人 :place (city … :place (province …)))`.
- 以X为灵感 → `(为-02 :ARG0 X :ARG1 (灵感) :purpose …)`. 以X为题评价 → `:instrument (题 :ARG0-of (为-01 :ARG1 X))`.
- 作为:
  - 以X作为材料 → `作为-01` (ARG1 X, ARG2 材料) with `:aspect state`, as the head with `:purpose` (see Senses).
  - 作为 meaning "serve as" → `作为-02` (ARG0 the thing, ARG1 the role): 其优胜设计会作为SPiN的工作制服 → `(作为-02 :ARG0 (设计-01 …) :ARG1 (制服 …))`.
- 机会 + content → `(机会 :ARG1-of (identity-91 :ARG2 EVENT))`.
- 淘汰豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :ARG1 winner :aspect process) :aspect process))`.
- 为X立法 / 为X设计 → `:affectee X`. 对X具有意义 → `:affectee X`.
- 在某些情况下 → `:condition (情况 :mod (某些))` on the event, not `:place`.
- 不足一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …) :aspect state))`.
- 等 at the end of a list is kept as the last `:opN (等)`.
  - A list after 等 / 如 / 例如 that gives examples of a noun → `:example (and …)`. This holds also for X、Y、Z等民族乐器 → `(乐器 :mod (民族) :example (and X Y Z (等)))`.
  - 例如 at the start of a sentence → root `(have-example-91 :ARG2 main-event)`.
- 被祝福的人或人民 → `(or :op1 人 :op2 人民 :ARG1-of (祝福-01 …))`: the participle modifies the whole `or`.

**Discourse connectives**
- 而 / 但 / 不过 at the start of a sentence → no node. When the gold annotates a sentence-initial 不过 at all, it is `but-91 :ARG2 main`.
- 而 joining an extra clause inside a sentence:
  - When the clause adds a contrasting rule → `contrast-91 :ARG2`, and all the following negated clauses go together under one `and` as ARG2.
  - Otherwise → `and`, with the clauses as sibling ops: do not nest a second `and` inside the first.
- Use `contrast-91` for a real contrast (X不是…但Y却是). 却 is usually kept as `:mod (却)` on the identity-91 or verb of its clause.
- 但 / 但是 inside a sentence → `but-91` (ARG1 the first clause, ARG2 the 但 clause), never `and-but`. 虽然…但 → also but-91.
  - In X表示A，但该文件指出B the two speech events are the args: `(but-91 :ARG1 (表示-01 …) :ARG2 (指出-01 …))`.
  - Exception: when the 但 clause is part of what someone is told or says, it stays inside the content `and` (see 告知-01).
- 并 joining a clause:
  - In biographies the gold puts no node for 并: the clause goes under `and`, or under `consecutive` when it follows in time (自办X，并被推举为主席 → consecutive).
  - In programme texts the gold sometimes kept `:mod (并)` (分-01, 采用-01, 作为-02) and sometimes dropped it. Never put it on an `and` node.
- 因 / 因为 / 由于 / 鉴于 X:
  - 因X而Y, when it is the whole sentence → root `(have-reason-91 :ARG1 Y :ARG2 X)`. Both runs wrongly wrote `Y :reason X` for 于海因…而知名.
  - When it is one clause of several → `(have-reason-91 …)` for that clause, or `:reason X` on the event.
  - 鉴于X的关系，Y → `(Y :ARG1-of (have-reason-91 :ARG2 X))` or `:reason X`.
  - 只有3人晋身 → `(晋身-00 :ARG0 (人 :quant 3 :mod (只有)))`.
  - 所以 → `have-reason-91` (ARG1 the 所以 clause, ARG2 the reason).
  - News: 因为 / 受…影响 / 因…时适逢… → `:cause` (put it on the root when it explains several clauses).
- 凭借 → `:reason (凭借-01 :ARG0 subject …)`.
- 通过 / 透过:
  - 通过X来Y → `Y :manner X`. 通过立法反映 → `:medium`.
  - 透过X(，并)选出Y → `(选出-01 … :purpose-of (X))`, with 选出 as the root. Both runs got this wrong: one wrote `and`, the other `:manner`.
- 以投票方式 → `:manner (投票-01 :ARG0 …)` (no 方式 node).
- 穿着X拍摄A和出席B → `(and (穿-01 …) (拍摄 …) (出席-01 …))`, not `:purpose`.
- `consecutive`:
  - Use it for life events in time order, or with an explicit 之后 / 从此 / 后来 / 随后 / 结果 (结果 also gets `:mod (结果)`). 视频发布后遭批评，随后移除，并于6日表示 → consecutive.
  - 考入X之后，他才开始Y → `(consecutive :op1 (考入-01 …) :op2 (开始-01 … :mod (才)))`, not `:temporal (之后 …)`.
  - 从此 is also kept as `:temporal (从此)` on its event.
  - A list of tasks or rules → `and`.
- Adverbs:
  - Keep 才, 曾, 却, 同样, 仍然, 通常, 分别, 一度, 只, 只能, 全面, 均, 都, 甚至 as `:mod`. 成功(考入) → `:mod (成功)`. 顺利 → `:manner`.
  - 只有 (只 + 有) → `:mod (只)` on the exist-91 or have-91, not on the noun.
  - 亲自 and 一同 → `:manner`. 最后 → `:temporal (最后)`. 再次 → `:frequency`. 连续 → `:frequency` or `:mod`. 一直 → `:temporal (一直)`. 事先 → `:temporal` on the event it modifies (达到), not on 要求.
  - The gold usually drops 还, 也, 亦, 已经, 完全, 同时 (as a connective), 更, 不仅.
- A quoted sentence appended after a comma with no speech verb (…宣布了这一变化，“人们不应…”) → `(implicit-predicate :ARG0 speaker :ARG1 (content))`, as one more `:opN` of the `and`. Its content events carry `:quote` pointing back to the implicit-predicate.

**Temporal and locative words**
- The Chinese word is the concept, with `:op1`. Never use English after / before:
  - X后 → `(后 :op1 X)`. X之前 → `(之前 :op1 X)`. X期间 → `(期间 :op1 X)`.
  - 工作期间 → `(期间 :op1 (工作-01 :ARG0 …))`. When it covers two verbs (拜访和指导), put both as ops of the root `and` and re-use the 期间 node on each.
  - 截至 DATE → `(截至 :op1 date)`. 至 DATE → `(至 :op1 date)`: use the word written.
  - 四个月内 → `:range (内 :op1 (temporal-quantity …))` on the event.
  - 1968年底 → `:temporal (底 :part-of (date-entity :year 1968))`. Never put 底 inside a date-entity.
  - A span between two dates, never `date-interval`:
    - X年至Y年间 → `:duration (间 :op1 date1 :op2 date2)`.
    - 在X至Y间 → `:duration (between :op1 date1 :op2 date2)`.
- A time phrase that opens a sentence with several clauses (2010年7月后，他…，…，…) → `:temporal` on the root `and`, not on the first clause only.
- X时 with an event X:
  - Biographies → `:temporal X`, the event directly, with no 时 node.
  - In the news gold, `:temporal (时 :op1 X)` (地震发生时, 接受媒体访问时).
- 会上 → `:place (上 :op1 (会))`. 本次挑战 → `:place (挑战 :mod (本次))`.
- A date on an event: `:temporal (date-entity …)`. Clock time: `:time "7h58m09s"` inside the date-entity.

**Aspect**
- One-off completed events → `performance`:
  - 担任 in a programme, 选择, 告知, 竞赛-01, 争取, 回顾, and design and complete tasks.
  - 重申, 宣布, 批准, 当选, 决定, 成为, 建议 (in 建议人), 提案-01.
  - An event under 机会 (刊登-01, 销售-01) or under 有关 (设计-01).
  - An event under 可以 / 能 / 不能 / 不应 (神父可以祝福X, 神父不能祝福同性婚姻, 上帝不能祝福罪恶).
  - 不应被要求 → performance.
  - A negated experience (没有接触过) → performance.
  - Do not use habitual for these.
- 表示, 指出 and 视 → `state`. 允许 in an announced permission → `state` (habitual only in a rule list).
- An event nominalized under 提案 / 建议 / 希望 / 豁免 / 用作 / 宣传 → `process`.
- `state`:
  - Holding a post, identity-91 (also when it is the content of 告知), exist-91, have-91, have-mod-91.
  - 须-01, 作为-01, 作为-02, 用作-01, 包含, 具有, 喜欢, 知名, 凭借, 价值, 坚定, 满-02, 存在-01.
  - Negated rules and negated 改变 (没有改变立场).
- Repeated actions over years and general rules → `habitual` (试图, 吸引 with 一直).

**Document level**
- Temporal:
  - Every main event of a past report or programme description, rules included → `(document-creation-time :before EVENT)`. Never `:after` with document-creation-time.
  - A date and its event: `(date :overlap event)`.
  - Chain every other event of the sentence to the main event, mostly with `:overlap`. Use `:before` / `:after` only for a clear order (prize 获得 after the work: `(have-91 :after 获得-01)`).
- Modal:
  - Write `(root :modal author)` once.
  - Each event gets `(author :full-affirmative X)`, or `:full-negative` when negated (不 / 未 / 没有 / 不会), reported content included.
  - Ability or permission (可, 可以, 能, 能够 + verb) → `(author :neutral-affirmative EVENT)`. Both runs wrongly wrote full-affirmative for 能用乐器演奏 (gold: neutral-affirmative), 可得到, 可选择 and 能够晋身.
    - Exception: in the news gold, 批准神父可以祝福 had 祝福 full-affirmative, because the permission is granted by 批准.
  - 须-01: write `(author :full-affirmative 须-01)` and `(须-01 :unspecified X)` for its ARG1 event and every purpose event under it. Never `(author :full-affirmative X)` for those.
- Coref:
  - Chain repeated entities across sentences with `:same-entity`, earlier to later:
    - the main person, the designers, the judges (评审), the magazine, companies, cities (日照 in s1 and s6; 纽约), organizations (梵蒂冈, 教会), 上帝, the 缝纫助手, the teams.
    - 本季 with the show: link the show in s1 to the first 本季.
  - A dropped-subject `implicit-argument` that stands for the main person (任…, 自办…, 举办…) joins the person's coref chain too.
  - Chain repeated events with `:same-event`.
  - Never write a self-loop such as `(x :same-entity x)`, and never link two different people.
  - Same-sentence repeats are re-entrancies, not coref triples.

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
        :ARG0 (s1m / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r2 / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j2 / 教宗)))
        :ARG1 (s1s / 祝福-01
            :ARG0 (s1sf / 神父)
            :ARG1 (s1j / 结合-01
                :ARG1 (s1b / 伴侣
                    :mod (s1t / 同性))
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op2 (s1r / 认为-01
        :ARG0 s1m
        :ARG1 (s1u / 受到-01
            :ARG1 (s1k / 考究
                :topic (s1d / 道德))
            :temporal (s1hh / 获得-01
                :ARG1 (s1c / and
                    :op1 (s1e / 恩典)
                    :op2 (s1l / 慈爱))
                :ARG2 (s1o / 上帝)
                :aspect performance)
            :polarity -
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2p / 重申-01
    :ARG0 (s2f / person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2c / contrast-91
        :ARG1 (s2e / exist-91
            :ARG1 (s2z / 之间
                :op1 (s2a2 / and
                    :op1 (s2m1 / 男
                        :quant (s2o1 / 一))
                    :op2 (s2m2 / 女
                        :quant (s2o2 / 一))))
            :ARG2 (s2h / 婚姻)
            :mod (s2y / 只能)
            :aspect state)
        :ARG2 (s2a / and
            :op1 (s2j / 进行-01
                :ARG0 (s2r / 仪式
                    :mod (s2q / 祝福))
                :companion (s2v / 结合
                    :mod (s2w / 民事))
                :mod (s2tg / 同时)
                :polarity -
                :aspect state)
            :op2 (s2k / 出现-01
                :ARG1 (s2sa / and
                    :op1 (s2s1 / 服饰
                        :mod (s2hl / 婚礼))
                    :op2 (s2s2 / 手势
                        :mod s2hl))
                :polarity -
                :aspect state)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3p / 宣布-01
    :ARG0 (s3f / person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG3 (s3j2 / 教宗)))
    :ARG1 (s3a / 允许-01
        :ARG1 (s3z / 祝福-01
            :ARG0 (s3g / 神父)
            :ARG1 (s3b / 伴侣
                :mod (s3t / 同性))
            :condition (s3c / 情况
                :mod (s3m / 某些))
            :aspect performance)
        :ARG0-of (s3j / 具有-01
            :ARG1 (s3i / 意义
                :mod (s3w / 重要))
            :affectee (s3s / 社区
                :mod (s3hm / 同性恋)
                :part (s3r / religious-organization
                    :name (s3n2 / name :op1 "罗马" :op2 "天主教会")))
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4p / 表示-01
    :ARG0 (s4v / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4x / but-91
        :ARG1 (s4a / 允许-01
            :ARG1 (s4b / 祝福-01
                :ARG0 (s4g / 神父)
                :ARG1 (s4an / and
                    :op1 (s4b1 / 伴侣
                        :mod (s4t / 同性))
                    :op2 (s4b2 / 伴侣
                        :mod (s4tr / 传统
                            :polarity -)))
                :condition (s4c0 / 情况
                    :mod (s4m0 / 某些))
                :aspect performance)
            :aspect state)
        :ARG2 (s4n3 / and
            :op1 (s4c / 成为-01
                :ARG0 s4b
                :ARG1 (s4q / 部分
                    :part-of (s4r / 仪式
                        :mod (s4s / 教堂)
                        :mod (s4f / 正式)))
                :polarity -
                :aspect state)
            :op2 (s4l / 联系-02
                :ARG0 s4b
                :ARG1 (s4o / or
                    :op1 (s4m1 / 结合
                        :mod (s4w / 民事))
                    :op2 (s4m2 / 婚礼))
                :polarity -
                :aspect state)))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5x / and
    :op1 (s5p / 批准-02
        :ARG0 (s5f / person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h0 / have-org-role-91
                :ARG3 (s5j0 / 教宗)))
        :ARG1 (s5d / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5v / 发布-01
                :ARG0 (s5g / country
                    :name (s5n2 / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5t / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5q / 宣布-01
        :ARG0 s5f
        :ARG1 (s5c / 变化
            :mod (s5z / 这)
            :quant 1)
        :aspect performance)
    :op3 (s5i / implicit-predicate
        :ARG0 (s5sp / implicit-argument)
        :ARG1 (s5o / or
            :op1 (s5b / 阻止-01
                :ARG0 (s5h / 人们)
                :ARG1 (s5j / 接触-01
                    :ARG0 (s5an / and
                        :op1 (s5e / 教会)
                        :op2 (s5r / 人
                            :ARG0-of (s5s / 寻求-01
                                :ARG1 (s5hp / 帮助-01
                                    :ARG0 (s5god / 上帝)
                                    :aspect process)
                                :manner (s5bl / 祝福
                                    :mod (s5jd / 简单))
                                :condition (s5q2 / 情况
                                    :mod (s5gz / 各种))
                                :aspect performance)))
                    :aspect performance)
                :polarity -
                :quote s5i
                :aspect performance)
            :op2 (s5k / 禁止-01
                :ARG0 s5h
                :ARG1 s5j
                :polarity -
                :quote s5i
                :aspect performance))))

# ::snt 6
# sentence level graph:
(s6x / but-91
    :ARG1 (s6p / 表示-01
        :ARG0 (s6v / country
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6t / 这)
            :ARG1 (s6b / 标志
                :topic (s6a / and
                    :op1 (s6h / 欢迎-01
                        :ARG0 (s6g / 上帝)
                        :ARG1 (s6r / 人
                            :quant (s6q / 所有))
                        :aspect state)
                    :op2 (s6j / 接纳-01
                        :ARG0 (s6k / 天主)
                        :ARG1 s6r
                        :aspect state)))
            :aspect state)
        :aspect state)
    :ARG2 (s6i / 指出-01
        :ARG0 (s6d / 文件
            :mod (s6e / 该))
        :ARG1 (s6m / 决定-01
            :ARG0 (s6n2 / 神父)
            :manner (s6o / 基础
                :mod (s6l / 逐案))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7p / 表示-01
    :ARG0 (s7v / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7s / 视-01
        :ARG0 s7v
        :ARG1 (s7h / 婚姻)
        :ARG2 (s7z / 之间
            :op1 (s7a / and
                :op1 (s7m1 / 男
                    :quant (s7o1 / 一))
                :op2 (s7m2 / 女
                    :quant (s7o2 / 一))))
        :mod (s7y / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8p / 表示-01
    :ARG0 (s8f / person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name :op1 "教义" :op2 "部"))
            :ARG3 (s8m1 / 部长))
        :ARG1-of (s8h2 / have-org-role-91
            :ARG3 (s8z / 总主教))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / person
                :name (s8n3 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8j / 坚定-01
        :ARG1 (s8s / 声明
            :mod (s8x / 新))
        :topic (s8t / 教义
            :mod (s8c / 传统)
            :topic (s8m / 婚姻)
            :possessor (s8h3 / 教会))
        :mod (s8y / 仍然)
        :aspect state)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9r / 要求-02
    :ARG1 (s9p / 人
        :mod (s9n / 那些)
        :ARG0-of (s9a / 接受-01
            :ARG1 (s9b / 祝福)
            :aspect performance))
    :ARG2 (s9c / and
        :op1 (s9d / 达到-01
            :ARG0 s9p
            :ARG1 (s9e / 完美
                :mod (s9dd / 道德))
            :temporal (s9ts / 事先)
            :aspect performance)
        :op2 (s9i / implicit-predicate
            :ARG1 (s9f / 分析
                :mod (s9ch / 彻底)
                :mod (s9d2 / 道德))))
    :source (s9s / 声明
        :mod (s9z / 这)
        :quant 1
        :unit (s9u / 份))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10p / 表示-01
    :ARG0 (s10v / country
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10s / 祝福-01
        :ARG0 (s10g / 神父)
        :ARG1 (s10h / 婚姻
            :mod (s10t / 同性))
        :polarity -
        :cause (s10b / 祝福-01
            :ARG0 (s10o / 上帝)
            :ARG1 (s10z / 罪恶)
            :polarity -
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 11
# sentence level graph:
(s11x / and
    :snt1 (s11a / and
        :op1 (s11i / identity-91
            :ARG1 (s11z / 祝福
                :place (s11c / 天主教堂))
            :ARG2 (s11y / 仪式
                :mod (s11l / 礼拜)
                :mod (s11o / or
                    :op1 (s11q / 祈祷)
                    :op2 (s11r / 祈求)))
            :aspect state)
        :op2 (s11e / 执行-01
            :ARG0 (s11g / 神父)
            :ARG1 s11z
            :mod (s11t / 通常)
            :aspect habitual)
        :op3 (s11h / 请求-01
            :ARG0 s11g
            :ARG1 (s11d / 上帝)
            :ARG2 (s11m / 表示-01
                :ARG0 s11d
                :ARG1 (s11n / 仁慈)
                :ARG2 (s11k / or
                    :op1 (s11p / 人)
                    :op2 (s11u / 人民)
                    :ARG1-of (s11w / 祝福-01
                        :aspect performance))
                :aspect performance)
            :aspect performance))
    :snt2 (s11b / but-91
        :ARG1 (s11f / 改变-01
            :ARG0 (s11j / 天主教堂)
            :ARG1 (s11s / 立场
                :mod (s11v / 基本)
                :possessor s11j)
            :polarity -
            :aspect state)
        :ARG2 (s11ba / 表明-01
            :ARG1 (s11ex / exist-91
                :ARG1 (s11st / 立场
                    :topic (s11pr / 问题
                        :mod (s11zh / 这个))
                    :possessor s11j)
                :ARG2 (s11hh / 缓和
                    :mod (s11yd / 一定))
                :aspect state)
            :ARG2 s11f
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12x / and
    :op1 (s12d / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12dd / date-entity :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 s12p
        :ARG1 (s12a / 吸引-01
            :ARG1 (s12g / 群体
                :mod (s12s / 性
                    :mod (s12sh / 少数))
                :ARG0-of (s12i / 进入-01
                    :ARG1 (s12c0 / 教会)
                    :aspect performance))
            :manner (s12c / 改变-01
                :ARG0 s12p
                :ARG1 (s12h / 教义
                    :mod (s12m / 道德)
                    :mod (s12m2 / 某些))
                :aspect process)
            :aspect habitual)
        :temporal (s12y / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13r / have-example-91
    :ARG2 (s13b / but-91
        :ARG1 (s13j / 教导-01
            :ARG0 (s13c / 教会)
            :ARG2 (s13i / identity-91
                :ARG1 (s13a / and
                    :op1 (s13e / 者
                        :mod (s13m / 同性恋))
                    :op2 (s13f / 吸引
                        :mod (s13t / 同性)))
                :ARG2 (s13z / 罪)
                :polarity -
                :aspect state)
            :aspect habitual)
        :ARG2 (s13k / identity-91
            :ARG1 (s13h / 性行为
                :mod (s13t2 / 同性))
            :ARG2 (s13y / 罪
                :mod (s13q / 却))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (s1p :overlap s1r)
               (s1p :overlap s1s)
               (s1s :overlap s1j)
               (s1r :overlap s1u)
               (s1u :overlap s1hh)
               (document-creation-time :before s2p)
               (s2p :overlap s2e)
               (s2p :overlap s2j)
               (s2p :overlap s2k)
               (document-creation-time :before s3p)
               (s3p :overlap s3a)
               (s3a :overlap s3z)
               (s3a :overlap s3j)
               (document-creation-time :before s4p)
               (s4p :overlap s4a)
               (s4a :overlap s4b)
               (s4b :overlap s4c)
               (s4b :overlap s4l)
               (document-creation-time :before s5t)
               (s5t :overlap s5p)
               (document-creation-time :before s5p)
               (s5p :overlap s5q)
               (s5q :overlap s5i)
               (s5i :overlap s5b)
               (s5i :overlap s5k)
               (s5b :overlap s5j)
               (s5j :overlap s5s)
               (s5s :overlap s5hp)
               (document-creation-time :before s6p)
               (s6p :overlap s6c)
               (s6c :overlap s6h)
               (s6c :overlap s6j)
               (s6p :overlap s6i)
               (s6i :overlap s6m)
               (document-creation-time :before s7p)
               (s7p :overlap s7s)
               (document-creation-time :before s8p)
               (s8p :overlap s8j)
               (document-creation-time :before s9r)
               (s9r :overlap s9a)
               (s9r :overlap s9d)
               (document-creation-time :before s10d)
               (s10d :overlap s10p)
               (document-creation-time :before s10p)
               (s10p :overlap s10s)
               (s10s :overlap s10b)
               (document-creation-time :before s11i)
               (s11i :overlap s11e)
               (s11i :overlap s11h)
               (s11h :overlap s11m)
               (s11m :overlap s11w)
               (document-creation-time :before s11b)
               (s11b :overlap s11f)
               (s11b :overlap s11ba)
               (s11ba :overlap s11ex)
               (document-creation-time :before s12dd)
               (s12dd :overlap s12d)
               (document-creation-time :before s12d)
               (s12d :before s12t)
               (s12t :overlap s12a)
               (s12a :overlap s12c)
               (s12a :overlap s12i)
               (document-creation-time :before s13j)
               (s13j :overlap s13i)
               (s13j :overlap s13k))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1s)
            (author :full-affirmative s1j)
            (author :full-affirmative s1r)
            (author :full-negative s1u)
            (author :full-affirmative s1hh)
            (author :full-affirmative s2p)
            (author :full-affirmative s2e)
            (author :full-negative s2j)
            (author :full-negative s2k)
            (author :full-affirmative s3p)
            (author :full-affirmative s3a)
            (author :full-affirmative s3z)
            (author :full-affirmative s3j)
            (author :full-affirmative s4p)
            (author :full-affirmative s4a)
            (author :full-affirmative s4b)
            (author :full-negative s4c)
            (author :full-negative s4l)
            (author :full-affirmative s5p)
            (author :full-affirmative s5v)
            (author :full-affirmative s5q)
            (author :full-affirmative s5i)
            (author :full-negative s5b)
            (author :full-negative s5k)
            (author :neutral-affirmative s5j)
            (author :partial-affirmative s5s)
            (author :partial-affirmative s5hp)
            (author :full-affirmative s6p)
            (author :full-affirmative s6c)
            (author :full-affirmative s6h)
            (author :full-affirmative s6j)
            (author :full-affirmative s6i)
            (author :full-affirmative s6m)
            (author :full-affirmative s7p)
            (author :full-affirmative s7s)
            (author :full-affirmative s8p)
            (author :full-affirmative s8j)
            (author :full-negative s9r)
            (author :full-negative s9d)
            (author :neutral-affirmative s9a)
            (author :full-affirmative s10p)
            (author :full-negative s10s)
            (author :full-negative s10b)
            (author :full-affirmative s11i)
            (author :full-affirmative s11e)
            (author :full-affirmative s11h)
            (author :full-affirmative s11m)
            (author :full-affirmative s11w)
            (author :full-negative s11f)
            (author :full-affirmative s11ba)
            (author :full-affirmative s11ex)
            (author :full-affirmative s12d)
            (author :full-affirmative s12t)
            (author :full-affirmative s12a)
            (author :full-affirmative s12c)
            (author :full-affirmative s12i)
            (author :full-affirmative s13j)
            (author :full-negative s13i)
            (author :full-affirmative s13k))
    :coref ((s1m :same-entity s2f)
            (s2f :same-entity s3f)
            (s3f :same-entity s5f)
            (s5f :same-entity s12p)
            (s4v :same-entity s5g)
            (s5g :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1sf :same-entity s3g)
            (s3g :same-entity s4g)
            (s4g :same-entity s6n2)
            (s6n2 :same-entity s10g)
            (s1o :same-entity s5god)
            (s5god :same-entity s6g)
            (s6g :same-entity s10o)
            (s10o :same-entity s11d)
            (s1b :same-entity s3b)
            (s3b :same-entity s4b1)
            (s5d :same-entity s6d)
            (s3r :same-entity s5e)
            (s5e :same-entity s8h3)
            (s2h :same-entity s7h)
            (s7h :same-entity s8m)
            (s2v :same-entity s4m1)
            (s2hl :same-entity s4m2)
            (s3z :same-event s4b)
            (s11c :same-entity s11j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-91
                :ARG2 (s1r / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)))
        :ARG1 (s1c / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1d / 结合-01
                :ARG1 (s1e / 伴侣
                    :mod (s1g / 同性))
                :aspect process)
            :aspect performance)
        :aspect performance)
    :op2 (s1k / 认为-01
        :ARG0 s1p
        :ARG1 (s1m / 受到-01
            :ARG1 (s1o / 考究
                :topic (s1q / 道德))
            :temporal (s1t / 获得-01
                :ARG1 (s1u / and
                    :op1 (s1v / 恩典)
                    :op2 (s1w / 慈爱))
                :ARG2 (s1x / 上帝)
                :aspect performance)
            :polarity -
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2b / 重申-01
    :ARG0 (s2p / person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2c / contrast-91
        :ARG1 (s2d / exist-91
            :ARG1 (s2e / 之间
                :op1 (s2f / and
                    :op1 (s2g / 男 :quant 1)
                    :op2 (s2h / 女 :quant 1)))
            :ARG2 (s2i / 婚姻)
            :mod (s2j / 只)
            :aspect state)
        :ARG2 (s2k / and
            :op1 (s2l / 进行-01
                :ARG0 (s2m / 仪式
                    :mod (s2o / 祝福))
                :temporal (s2q / 同时
                    :op1 (s2r / 结合
                        :mod (s2s / 民事)))
                :polarity -
                :aspect state)
            :op2 (s2t / 出现-01
                :ARG1 (s2u / and
                    :op1 (s2v / 服饰
                        :mod (s2w / 婚礼))
                    :op2 (s2x / 手势
                        :mod s2w))
                :polarity -
                :aspect state)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG3 (s3j / 教宗)))
    :ARG1 (s3b / 允许-01
        :ARG1 (s3c / 祝福-01
            :ARG0 (s3s / 神父)
            :affectee (s3e / 伴侣
                :mod (s3g / 同性))
            :condition (s3i / 情况
                :mod (s3k / 某些))
            :aspect performance)
        :ARG0-of (s3m / 具有-01
            :ARG1 (s3o / 意义
                :mod (s3q / 重要))
            :affectee (s3r / 社区
                :mod (s3t / 同性恋)
                :part (s3u / religious-organization
                    :name (s3n2 / name :op1 "罗马" :op2 "天主教会")))
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4p / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / but-91
        :ARG1 (s4c / 允许-01
            :ARG1 (s4d / 祝福-01
                :ARG0 (s4s / 神父)
                :affectee (s4e / and
                    :op1 (s4f / 伴侣
                        :mod (s4g / 同性))
                    :op2 (s4h / 伴侣
                        :mod (s4i / 传统
                            :polarity -)))
                :condition (s4j / 情况
                    :mod (s4k / 某些))
                :aspect performance)
            :aspect state)
        :ARG2 (s4l / and
            :op1 (s4m / 成为-01
                :ARG0 s4d
                :ARG1 (s4o / 部分
                    :part-of (s4q / 仪式
                        :mod (s4r / 教堂)
                        :mod (s4t / 正式)))
                :polarity -
                :aspect state)
            :op2 (s4u / 联系-02
                :ARG0 s4d
                :ARG1 (s4v / or
                    :op1 (s4w / 结合
                        :mod (s4x / 民事))
                    :op2 (s4y / 婚礼))
                :polarity -
                :aspect performance)))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-02
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-91
                :ARG3 (s5j / 教宗)))
        :ARG1 (s5d / 文件
            :quant 1
            :unit (s5e / 份)
            :ARG1-of (s5f / 发布-01
                :ARG0 (s5g / country
                    :name (s5n2 / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5t / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5k / 宣布-01
        :ARG0 s5p
        :ARG1 (s5m / 变化
            :mod (s5o / 这)
            :quant 1)
        :aspect performance)
    :op3 (s5i / implicit-predicate
        :ARG0 (s5ia / implicit-argument)
        :ARG1 (s5q / or
            :op1 (s5r / 阻止-01
                :ARG0 (s5s / 人们)
                :ARG1 (s5u / 接触-01
                    :ARG0 (s5v / 教会)
                    :ARG1 (s5w / 人
                        :ARG0-of (s5x / 寻求-01
                            :ARG1 (s5y / 帮助-01
                                :ARG0 (s5z / 上帝)
                                :ARG1 s5w
                                :aspect process)
                            :manner (s5aa / 祝福
                                :mod (s5ab / 简单))
                            :condition (s5ac / 情况
                                :mod (s5ad / 各种))
                            :aspect habitual))
                    :aspect state)
                :polarity -
                :quote s5i
                :aspect performance)
            :op2 (s5ae / 禁止-01
                :ARG0 s5s
                :ARG1 s5u
                :polarity -
                :quote s5i
                :aspect performance))))

# ::snt 6
# sentence level graph:
(s6a / but-91
    :ARG1 (s6b / 表示-01
        :ARG0 (s6p / country
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6d / 这)
            :ARG1 (s6e / 标志
                :topic (s6f / and
                    :op1 (s6g / 欢迎-01
                        :ARG0 (s6h / 上帝)
                        :ARG1 (s6i / 人
                            :quant (s6j / 所有))
                        :aspect state)
                    :op2 (s6k / 接纳-01
                        :ARG0 (s6l / 天主)
                        :ARG1 (s6m / 人
                            :quant (s6x / 所有))
                        :aspect state)))
            :aspect state)
        :aspect state)
    :ARG2 (s6o / 指出-01
        :ARG0 (s6q / 文件
            :mod (s6r / 该))
        :ARG1 (s6s / 决定-01
            :ARG0 (s6t / 神父)
            :manner (s6u / 基础
                :mod (s6v / 逐案))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7p / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :ARG0 s7p
        :ARG1 (s7c / 婚姻)
        :ARG2 (s7d / 之间
            :op1 (s7e / and
                :op1 (s7f / 男 :quant 1)
                :op2 (s7g / 女 :quant 1)))
        :mod (s7h / 仍然)
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8h / have-org-role-91
            :ARG2 (s8o / organization
                :name (s8n2 / name :op1 "教义" :op2 "部"))
            :ARG3 (s8u / and
                :op1 (s8v / 部长)
                :op2 (s8w / 总主教)))
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / person
                :name (s8n3 / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))))
    :ARG1 (s8b / 坚定-01
        :ARG1 (s8c / 声明
            :mod (s8d / 新))
        :topic (s8e / 教义
            :mod (s8f / 传统)
            :topic (s8g / 婚姻)
            :possessor (s8k / 教会))
        :mod (s8l / 仍然)
        :aspect state)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :ARG1 (s9b / 人
        :mod (s9c / 那些)
        :ARG0-of (s9d / 接受-01
            :ARG1 (s9e / 祝福)
            :aspect state))
    :ARG2 (s9f / and
        :op1 (s9g / 达到-01
            :ARG0 s9b
            :ARG1 (s9h / 完美
                :mod (s9i / 道德))
            :temporal (s9j / 事先)
            :aspect performance)
        :op2 (s9k / implicit-predicate
            :ARG1 (s9l / 分析
                :mod (s9m / 彻底)
                :mod (s9n / 道德))))
    :source (s9o / 声明
        :mod (s9p / 这)
        :quant 1
        :unit (s9q / 份))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10b / country
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10e / 祝福-01
        :ARG0 (s10f / 神父)
        :ARG1 (s10g / 婚姻
            :mod (s10h / 同性))
        :polarity -
        :cause (s10j / 祝福-01
            :ARG0 (s10k / 上帝)
            :ARG1 (s10l / 罪恶)
            :polarity -
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 11
# sentence level graph:
(s11a / and
    :snt1 (s11b / identity-91
        :ARG1 (s11c / 祝福
            :place (s11d / 教堂
                :mod (s11e / 天主)))
        :ARG2 (s11f / 仪式
            :mod (s11g / 礼拜)
            :mod (s11h / or
                :op1 (s11i / 祈祷-01
                    :aspect process)
                :op2 (s11j / 祈求))
            :ARG1-of (s11k / 执行-01
                :ARG0 (s11l / 神父)
                :mod (s11m / 通常)
                :purpose (s11n / 请求-01
                    :ARG0 s11l
                    :ARG1 (s11o / 上帝)
                    :ARG2 (s11p / 表示-01
                        :ARG0 s11o
                        :ARG1 (s11q / 仁慈)
                        :ARG2 (s11r / or
                            :op1 (s11s / 人)
                            :op2 (s11t / 人民)
                            :ARG1-of (s11u / 祝福-01
                                :aspect state))
                        :aspect process)
                    :aspect habitual)
                :aspect habitual))
        :aspect state)
    :snt2 (s11v / but-91
        :ARG1 (s11w / 改变-01
            :ARG0 s11d
            :ARG1 (s11z / 立场
                :mod (s11aa / 基本)
                :possessor s11d)
            :polarity -
            :aspect state)
        :ARG2 (s11ab / 表明-01
            :ARG0 s11w
            :ARG1 (s11ac / exist-91
                :ARG1 (s11ad / 立场
                    :topic (s11ae / 问题
                        :mod (s11af / 这个))
                    :possessor s11d)
                :ARG2 (s11ag / 缓和
                    :mod (s11ah / 一定))
                :aspect state)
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
        :ARG1 (s12f / 吸引-01
            :ARG1 (s12g / 群体
                :mod (s12h / 性
                    :mod (s12i / 少数))
                :ARG0-of (s12j / 进入-01
                    :ARG1 (s12k / 教会)
                    :aspect process))
            :manner (s12l / 改变-01
                :ARG1 (s12m / 教义
                    :mod (s12o / 道德)
                    :mod (s12r / 某些))
                :aspect process)
            :aspect habitual)
        :temporal (s12q / 一直)
        :aspect habitual))

# ::snt 13
# sentence level graph:
(s13a / have-example-91
    :ARG2 (s13b / but-91
        :ARG1 (s13c / 教导-01
            :ARG0 (s13d / 教会)
            :ARG2 (s13e / identity-91
                :ARG1 (s13f / and
                    :op1 (s13g / 者
                        :mod (s13h / 同性恋))
                    :op2 (s13i / 吸引
                        :mod (s13j / 同性)))
                :ARG2 (s13k / 罪)
                :polarity -
                :aspect state)
            :aspect performance)
        :ARG2 (s13l / identity-91
            :ARG1 (s13m / 性行为
                :mod (s13n / 同性))
            :ARG2 (s13o / 罪)
            :mod (s13p / 却)
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1c)
               (s1c :overlap s1d)
               (s1b :overlap s1k)
               (s1k :overlap s1m)
               (s1m :overlap s1t)
               (document-creation-time :before s2b)
               (s2b :overlap s2d)
               (s2b :overlap s2l)
               (s2b :overlap s2t)
               (document-creation-time :before s3a)
               (s3a :overlap s3b)
               (s3b :overlap s3c)
               (s3b :overlap s3m)
               (document-creation-time :before s4a)
               (s4a :overlap s4c)
               (s4c :overlap s4d)
               (s4a :overlap s4m)
               (s4a :overlap s4u)
               (document-creation-time :before s5t)
               (s5t :overlap s5b)
               (s5b :overlap s5f)
               (s5b :overlap s5k)
               (s5b :overlap s5i)
               (s5i :overlap s5r)
               (s5i :overlap s5ae)
               (s5r :overlap s5u)
               (s5u :overlap s5x)
               (s5x :overlap s5y)
               (document-creation-time :before s6b)
               (document-creation-time :before s6o)
               (s6b :overlap s6c)
               (s6c :overlap s6g)
               (s6c :overlap s6k)
               (s6o :overlap s6s)
               (document-creation-time :before s7a)
               (s7a :overlap s7b)
               (document-creation-time :before s8a)
               (s8a :overlap s8b)
               (document-creation-time :before s9a)
               (s9a :overlap s9g)
               (s9a :overlap s9k)
               (s9a :overlap s9d)
               (document-creation-time :before s10d)
               (s10d :overlap s10a)
               (s10a :overlap s10e)
               (s10e :overlap s10j)
               (document-creation-time :before s11b)
               (s11b :overlap s11k)
               (s11k :overlap s11n)
               (s11n :overlap s11p)
               (s11p :overlap s11u)
               (s11b :overlap s11i)
               (document-creation-time :before s11w)
               (s11w :overlap s11ab)
               (s11ab :overlap s11ac)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (document-creation-time :before s12e)
               (s12e :overlap s12f)
               (s12f :overlap s12j)
               (s12f :overlap s12l)
               (document-creation-time :before s13c)
               (s13c :overlap s13e)
               (s13c :overlap s13l))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (s1b :full-affirmative s1c)
            (s1c :full-affirmative s1d)
            (author :full-affirmative s1k)
            (s1k :full-negative s1m)
            (s1k :full-affirmative s1t)
            (author :full-affirmative s2b)
            (s2b :full-affirmative s2d)
            (s2b :full-negative s2l)
            (s2b :full-negative s2t)
            (author :full-affirmative s3a)
            (s3a :full-affirmative s3b)
            (s3b :full-affirmative s3c)
            (author :full-affirmative s3m)
            (author :full-affirmative s4a)
            (s4a :full-affirmative s4c)
            (s4c :full-affirmative s4d)
            (s4a :full-negative s4m)
            (s4a :full-negative s4u)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s5k)
            (author :full-affirmative s5i)
            (s5i :full-negative s5r)
            (s5i :full-negative s5ae)
            (s5i :neutral-affirmative s5u)
            (s5i :neutral-affirmative s5x)
            (s5i :neutral-affirmative s5y)
            (author :full-affirmative s6b)
            (s6b :full-affirmative s6c)
            (s6b :full-affirmative s6g)
            (s6b :full-affirmative s6k)
            (author :full-affirmative s6o)
            (s6o :full-affirmative s6s)
            (author :full-affirmative s7a)
            (s7a :full-affirmative s7b)
            (author :full-affirmative s8a)
            (s8a :full-affirmative s8b)
            (author :full-negative s9a)
            (author :full-affirmative s9d)
            (author :full-negative s9g)
            (author :full-negative s9k)
            (author :full-affirmative s10a)
            (s10a :full-negative s10e)
            (s10a :full-negative s10j)
            (author :full-affirmative s11b)
            (author :full-affirmative s11i)
            (author :full-affirmative s11k)
            (author :full-affirmative s11n)
            (author :full-affirmative s11p)
            (author :full-affirmative s11u)
            (author :full-negative s11w)
            (author :full-affirmative s11ab)
            (s11ab :full-affirmative s11ac)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (s12e :full-affirmative s12f)
            (s12f :full-affirmative s12j)
            (s12e :full-affirmative s12l)
            (author :full-affirmative s13c)
            (s13c :full-negative s13e)
            (s13c :full-affirmative s13l))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4p :same-entity s5g)
            (s5g :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s10b)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s4s :same-entity s6t)
            (s6t :same-entity s10f)
            (s10f :same-entity s11l)
            (s1x :same-entity s5z)
            (s5z :same-entity s6h)
            (s6h :same-entity s10k)
            (s10k :same-entity s11o)
            (s3u :same-entity s5v)
            (s5v :same-entity s8k)
            (s8k :same-entity s12k)
            (s12k :same-entity s13d)
            (s1c :same-event s3c)
            (s3c :same-event s4d)
            (s1e :same-entity s3e)
            (s3e :same-entity s4f)
            (s5d :same-entity s6q)
            (s8c :same-entity s9o)
            (s2i :same-entity s7c)
            (s7c :same-entity s8g)
            (s2r :same-entity s4w)))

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
  the gold has, you do not: name :op1 天主教; 天主教; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16
  you have, the gold does not: name :op1 "天主教"; 结合-01 :aspect state; 获得-01 :ARG2 上帝
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 进行-01 :temporal 同时; 进行-01 :ARG0 结合; 出现-01 :ARG0 仪式
  you have, the gold does not: 进行-01 :companion 结合; 进行-01 :mod 同时
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马
  you have, the gold does not: 社区 :part religious-organization; religious-organization; religious-organization :name name; name; name :op1 "罗马"; name :op2 "天主教会"
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :quant 1; 部分 :mod 教堂; 教堂 :mod 正式 ... (11 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :aspect performance; 允许-01 :aspect state; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 祝福-01; 仪式 :part 部分; 仪式; 仪式 :mod 教堂; 仪式 :mod 正式 ... (12 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: 宣布-01 :ARG1 and; and :op1 变化; implicit-predicate :ARG0 person; or :op1 阻止-02; 阻止-02; 阻止-02 :ARG0 人们; 阻止-02 :ARG1 教会; 阻止-02 :ARG2 接触-01; 接触-01 :ARG0 s5x15; s5x15; 接触-01 :ARG0 人; 寻求-01 :mod 在-下; 在-下; 在-下 :op1 情况 ... (16 more)
  you have, the gold does not: 发布-01 :aspect performance; 宣布-01 :ARG1 变化; implicit-predicate :ARG0 implicit-argument; implicit-argument; or :op1 阻止-01; 阻止-01; 阻止-01 :ARG0 人们; 阻止-01 :ARG1 接触-01; 接触-01 :ARG0 and; and :op1 教会; and :op2 人; 帮助-01 :aspect process; 寻求-01 :manner 祝福; 祝福 :mod 简单 ... (10 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 标志 :mod and; 决定-01 :place 基础; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 标志 :topic and; 欢迎-01 :aspect state; 接纳-01 :aspect state; 决定-01 :manner 基础
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间
  you have, the gold does not: name :op1 "梵蒂冈"; 视-01 :ARG2 之间
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教; 总-主教; name :op1 víctor; víctor; name :op2 manuel; manuel; name :op3 fernández; fernández; 教会 :possessor 教义
  you have, the gold does not: name :op1 "教义"; name :op2 "部"; have-org-role-91 :ARG3 部长; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 总主教; 总主教; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; 教义 :possessor 教会; 表示-01 :aspect state
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 完美 :place 道德; implicit-predicate :aspect performance; 要求-02 :place 声明; 声明 :mod 这份; 这份
  you have, the gold does not: 完美 :mod 道德; 要求-02 :source 声明; 声明 :mod 这; 这; 声明 :quant 1; 声明 :unit 份; 份
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :aspect state
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG0 上帝; 改变-01 :ARG0 教堂; 教堂; 教堂 :mod 天主; 天主; s11x24 :possessor 立场; s11x24; 表明-01 :ARG0 这 ... (5 more)
  you have, the gold does not: 祝福 :place 天主教堂; 天主教堂; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 祝福-01 :aspect performance; 表示-01 :aspect performance; 请求-01 :aspect performance; 改变-01 :ARG0 天主教堂; 天主教堂; 立场 :possessor 天主教堂; 立场 :possessor 天主教堂; 缓和 :mod 一定; 一定; exist-91 :aspect state ... (1 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 改变-01 :aspect performance
  you have, the gold does not: 当选-01 :temporal date-entity; 改变-01 :ARG0 person; 改变-01 :aspect process
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; contrast-91 :ARG2 identity-91; 教导-01 :aspect state
  you have, the gold does not: have-example-91 :ARG2 but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG2 identity-91; 教导-01 :aspect habitual; but-91 :ARG2 identity-91; 罪 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (祝福-01(s1) :overlap 结合-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :full-affirmative 结合-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-negative 进行-01(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (允许-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (person(s2) :same-entity person(s3)); (神父(s1) :same-entity 神父(s3)) ... (132 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: name :op1 天主教; 天主教; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16
  you have, the gold does not: name :op1 "天主教"; 结合-01 :aspect process; 获得-01 :ARG2 上帝
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 男 :quant 一; 一; 女 :quant 一; 一; exist-91 :mod 只能; 只能; 进行-01 :ARG0 结合; 出现-01 :ARG0 仪式
  you have, the gold does not: 男 :quant 1; 女 :quant 1; exist-91 :mod 只; 只; 同时 :op1 结合
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 祝福-01 :ARG1 伴侣; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马
  you have, the gold does not: 祝福-01 :affectee 伴侣; 社区 :part religious-organization; religious-organization; religious-organization :name name; name; name :op1 "罗马"; name :op2 "天主教会"
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 祝福-01 :ARG1 and; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :quant 1; 部分 :mod 教堂 ... (12 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 祝福-01 :affectee and; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :aspect performance; 允许-01 :aspect state; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 祝福-01; 仪式 :part 部分; 仪式; 仪式 :mod 教堂 ... (13 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 变化; implicit-predicate :ARG0 person; or :op1 阻止-02; 阻止-02; 阻止-02 :ARG0 人们; 阻止-02 :ARG1 教会; 阻止-02 :ARG2 接触-01; 接触-01 :ARG0 s5x15; s5x15; 接触-01 :ARG0 人; 寻求-01 :mod 在-下; 在-下 ... (17 more)
  you have, the gold does not: 发布-01 :aspect performance; 宣布-01 :ARG1 变化; implicit-predicate :ARG0 implicit-argument; implicit-argument; or :op1 阻止-01; 阻止-01; 阻止-01 :ARG0 人们; 阻止-01 :ARG1 接触-01; 接触-01 :ARG0 教会; 接触-01 :ARG1 人; 帮助-01 :ARG1 人; 帮助-01 :aspect process; 寻求-01 :manner 祝福; 祝福 :mod 简单 ... (10 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 标志 :mod and; 决定-01 :place 基础; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 标志 :topic and; 欢迎-01 :aspect state; 人; 人 :quant 所有; 所有; 接纳-01 :aspect state; 决定-01 :manner 基础
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (1 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :mod 仍然; 视-02 :aspect state
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: name :op1 教义-部; 教义-部; and :op2 总-主教; 总-主教; name :op1 víctor; víctor; name :op2 manuel; manuel; name :op3 fernández; fernández; 教会 :possessor 教义
  you have, the gold does not: name :op1 "教义"; name :op2 "部"; and :op2 总主教; 总主教; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; 教义 :possessor 教会; 表示-01 :aspect state
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :aspect performance; 完美 :place 道德; implicit-predicate :aspect performance; 要求-02 :place 声明; 声明 :mod 这份; 这份
  you have, the gold does not: 接受-01 :aspect state; 完美 :mod 道德; 要求-02 :source 声明; 声明 :mod 这; 这; 声明 :quant 1; 声明 :unit 份; 份
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :aspect state
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; and :op1 identity-91; or :op1 祈祷; 祈祷; and :op2 执行-01; 执行-01 :ARG1 祝福; and :op3 请求-01; 请求-01 :ARG0 s11x8; s11x8; 祝福-01 :ARG0 上帝; 教堂; 教堂 :mod 天主; 天主 ... (8 more)
  you have, the gold does not: and :snt1 identity-91; or :op1 祈祷-01; 祈祷-01; 祈祷-01 :aspect process; 执行-01 :ARG1 仪式; 执行-01 :purpose 请求-01; 请求-01 :ARG0 神父; 祝福-01 :aspect state; 表示-01 :aspect process; 请求-01 :aspect habitual; 执行-01 :aspect habitual; 立场 :possessor 教堂; 表明-01 :ARG0 改变-01; 立场 :possessor 教堂 ... (3 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 进入-01 :aspect performance; 改变-01 :aspect performance
  you have, the gold does not: 当选-01 :temporal date-entity; 进入-01 :aspect process; 改变-01 :aspect process
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; contrast-91 :ARG2 identity-91; 教导-01 :aspect state
  you have, the gold does not: have-example-91 :ARG2 but-91; but-91; but-91 :ARG1 教导-01; 教导-01 :ARG2 identity-91; 教导-01 :aspect performance; but-91 :ARG2 identity-91; identity-91 :mod 却; 却; have-example-91 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-negative 受到-01(s1)); (author :full-affirmative 获得-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (祝福-01(s1) :overlap 结合-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (批准-01(s1) :full-affirmative 祝福-01(s1)); (祝福-01(s1) :full-affirmative 结合-01(s1)); (认为-01(s1) :full-negative 受到-01(s1)); (认为-01(s1) :full-affirmative 获得-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap exist-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (重申-01(s2) :full-affirmative exist-91(s2)); (重申-01(s2) :full-negative 进行-01(s2)); (重申-01(s2) :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (允许-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (宣布-01(s3) :full-affirmative 允许-01(s3)); (允许-01(s3) :full-affirmative 祝福-01(s3)) ... (139 more)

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
