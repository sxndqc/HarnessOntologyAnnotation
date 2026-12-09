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
- Every concept needs its own variable: `:mod (s1x / 同性)`, never `:mod 同性`. Only numbers and `-`/`+` are bare. Do not quote a phrase as a string: decompose it. Name strings, however, stay quoted: `:op1 "方济各"`.
- Never put `:modal-strength` in a sentence graph.
- Within one sentence, a pronoun or 这 whose antecedent is in the same sentence is the antecedent's variable again, not a new node. Both runs broke this rule again.
  - 方济各于2013年当选教宗，他一直试图… → 试图-01 :ARG0 is the 方济各 variable. Never write a new `individual-person :refer-person 3rd`.
  - 海蒂·克隆…，她会担任… → 担任-01 :ARG0 is the 海蒂 variable.
  - 他们选择了 Michelle, with 他们 = 保持真我队 → :ARG0 is the team variable.
  - 这 that refers back to the clause just before it is that event: 神父将被允许…为同性伴侣祝福，这…具有重要意义 → `(允许-01 :ARG1 (祝福-01 …) :ARG0-of (具有-01 :ARG1 (意义 …) :affectee …))`. Do not write a 这 node and an `and` root.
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
  - 获评为 → 评为-01. 不再 → 不再-01. 出任 → 出任-01. 连任 → 连任-01.
- Run propbank_lookup on every predicate, including idioms and two-character verbs, and use the sense it gives.
  - Use `-00` only when the lookup returns nothing.
  - Exception: the gold wrote 停驶-01 and 失联-01, which are not in the lookup.
  - The runs wrongly wrote -00 or a bare word for words the lookup has: 封闭-01, 离谱-01, 接驳-01, 损毁-01, 虚报-01, 招生-01, 脱颖而出-01, 参政-01, 作出-01, 体检-01, 得到-01, 来到-01, 胜出-01, 刊登-01, 刊载-01, 用作-01, 创办-01, 采用-01, 选出-01, 点出-01, 回顾-01, 运用-01, 贴出-01, 移除-01, 留-01, 罹难-01, 受伤-01, 留置-01, 倒塌-01, 半倒-01, 适逢-01, 具有-01, 进行-01, 出现-01, 成为-01, 坚定-01, 表明-01, 结合-01, 受到-01, 视-01, 吸引-01.
- 进行 has two senses:
  - Transitive (进行对比, 进行监督) → 进行-01 (ARG0 agent, ARG1 the activity).
  - Intransitive, with the activity as subject (所有挑战赛以队制形式进行; 祝福仪式不应与民事结合同时进行) → `进行-04` or `进行-01 :ARG0 (the activity)`, `:aspect performance` (state when negated as a rule).
- 称 meaning "say / claim" → 称-02 (ARG0 speaker, ARG1 content). 称-01 is only "call someone X" (ARG0, ARG1 the person, ARG2 the name).
- Roles of other verbs, from the lookup or the gold:
  - 告知-01: ARG1 the content, ARG2 the person told.
  - 用作-01: ARG1 the thing used, ARG2 the use. 礼服用作宣传 → `(礼服 :ARG1-of (用作-01 :ARG2 (宣传-01 …) :aspect state))`.
  - 取代-01: ARG0 the one who replaces, ARG1 the one replaced, ARG2 the position. 设计师取代迈可·寇斯在评审的位置 → `(取代-01 :ARG0 设计师 :ARG1 person :ARG2 (位置 …))`.
  - 指导-02 when a person is guided (ARG1 the person): 指导顾问 → `(顾问 :ARG0-of (指导-02 :ARG1 设计师))`.
  - 刊登美丽佳人 (appear in the magazine) → `刊登-01 :ARG0 magazine`.
  - 离谱-01: ARG0 the thing that is outrageous.
  - 发生 地震 → `(发生-01 :ARG1 (地震-01 …))`.
  - 罹难-01, 受伤-01, 失联-01 and 留置-01: the person is ARG1.
  - 停驶-01 and 封闭-01: the line or road is ARG1.
  - 造成-01: ARG1 the casualties, ARG2 the damage events.
  - 受到…损毁 → `(损毁-01 :ARG1 things)`.
  - 选择 X 加入 Y → `(选择-01 :ARG0 … :ARG1 (队员 :ARG0-of (加入-01 :ARG1 Y)))`. The same pattern for 吸引X进入Y → `(吸引-01 :ARG1 (群体 :ARG0-of (进入-01 :ARG1 教会)) :manner …)`, not 吸引-02 with ARG2.
  - Passive 被允许 (no allower) → the allowed event is ARG1 and the person is that event's ARG0: 神父被允许祝福X → `(允许-01 :ARG1 (祝福-01 :ARG0 神父 :ARG1 X))`. Do not write 允许 :ARG1 神父 :ARG2 event.
  - 视X为Y → `(视-01 :ARG0 subject :ARG1 X :ARG2 Y)`. The subject is the sentence's speaker or organization (re-entrancy), not implicit-argument.
  - 坚定-01: ARG1 the thing that stays firm (新声明), `:topic` for 在…方面.
  - 同性伴侣结合 → `(结合-01 :ARG1 (伴侣 :mod (同性)))`. 民事结合 → `(结合 :mod (民事))`.
- Senses to choose with care:
  - 认为-02 (ARG1 the content). The gold also used 认为-01 with ARG0 and ARG1.
  - 评价-02: ARG0 the speaker, ARG1 the person, ARG2 what is said.
  - 誉为-01 (ARG0, ARG1 the one praised, ARG2 what it is praised as).
  - 呼吁-01: ARG2 the action, often `(让-02 :ARG1 people :ARG2 event)`.
  - 了解-02 (to know), 摸索-02.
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
- 知名:
  - As a predicate → 知名-01 (ARG0 the famous one).
  - Before a noun → `:mod (知名)`: 知名演员 → `(演员 :mod (知名))`.
- A light verb + event noun becomes one predicate: 做出决定 → `决定-01`.
- Other event nouns with a roleset also become predicates: 提案-01 (with ARG0 the proposer), 专访-01, 价值-01, 竞赛-01 (`节目 :mod (竞赛-01 :aspect performance)`), 投票-01, 心爱-01, 有关-01, 帮助-01 (上帝帮助 → `(帮助-01 :ARG0 上帝)`).
- 设计 meaning someone's or the winning design (其设计, 优胜设计, 其心爱设计) → `(设计-01 :ARG0 designer …)`. A counted design (6款设计) stays the noun 设计.
- Nouns with no roleset stay bare nouns:
  - 考究, 分析, 缓和.
  - 祝福 as a noun subject or object (接受祝福, 祝福是一种仪式) → `(祝福)`. As a modifier: `仪式 :mod (祝福)`.
  - Verbal 祝福 (神父祝福X) → 祝福-01.
- 让 meaning "make / let" is its own predicate: `(让-02 :ARG0 causer :ARG1 person :ARG2 event)`. 让他再次体检的通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 …)))`.
- Modal words:
  - In rules or challenge texts, these are predicates with the event as their ARG0: 必须 → 必须-01, 理应 → 理应-00. 须 → `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`.
  - In news reporting (该文件指出，神父必须…做出决定), the gold wrote no modal node: the event 决定-01 is directly the ARG1 of 指出. Never turn 必须 into 须-01.
- These words get no node: 可, 可以, 能, 能够, 不能, 应, 应该 (as an auxiliary), 不可, 不应, 会, 将, 要, 只好. They only change the modal triple at document level (see Document level).

**People, pronouns and nouns**
- A named person:
  - In news articles (anything reporting statements, the Vatican, earthquakes…) → `person`, with `:name`. Both runs wrongly used individual-person in a news text.
  - In biographies and programme descriptions → `individual-person`.
  - Never add `:refer-person` / `:refer-number` to a named person.
- Pronouns with no antecedent in the sentence:
  - 他 / 她 → `(individual-person :refer-person 3rd :refer-number singular)`.
  - 我们 → `(person :refer-person 1st :refer-number plural)`. 咱…大家 → `:refer-person incl`.
  - 这 used as subject or object, with no clause to point back to → `(x / 这)`.
- An unnamed human is never `person`. Keep the Chinese word:
  - 人, 别人, 网友, 评审, 孩子, 神父. 人们 → `(人们)`.
  - 所有人 → `(人 :quant (所有))`. 同性恋者 → `(者 :mod (同性恋))`. 建议人 → `(人 :ARG0-of (建议-01 …))`.
- Keep these as one node, do not split them:
  - 优胜者 (never `者 :mod 优胜`; 优胜的两位设计师 → `(优胜者 :quant 2 :unit (位))`).
  - 本季, 本集, 侍应服, 球童服, 国家级, 时尚之都, 性行为, 天主教会.
- A dropped subject is `(x / implicit-argument)`. A missing predicate is `(x / implicit-predicate :ARG1 …)`.
  - 两人一队 → `(implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1))`.
  - 第十一季回顾 → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))))`.
  - 不应被要求达到完美及彻底道德分析 → `(and :op1 (达到-01 …) :op2 (implicit-predicate :ARG1 (分析 …)))`.
- Compound words are split into a head + modifier:
  - 性少数群体 → `(群体 :mod (性 :mod (少数)))`. 天主教堂 → `(教堂 :mod (天主))`.
  - 电视广告 → `(广告 :mod (电视))`.
  - 杂志内页 / 杂志封面 → `(内页 :part (杂志))`, `(封面 :part (杂志))`.
- When the first part names the subject or field, use `:topic`:
  - 工程兵 → `(兵 :topic (工程))`, 语录歌, 二奶歌, 乐评界, 音乐比赛, 商业活动, 爱国主义, 庆典活动, 道德考究.
  - 缝纫助手 → `(助手 :topic (缝纫))`.
  - 时装系列 / 秋装系列 → `(系列 :topic …)`.
  - 毕业晚会 → `(晚会 :topic (毕业))`. 毕业晚会礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`.
  - 香水发布会 / 香水品牌 → `:topic (香水)`.
  - 时尚编辑 → `(编辑 :topic (时尚))`.
  - 乒乓社交俱乐部 → `(俱乐部 :topic (社交 :mod (乒乓)))`.
  - 中国故事 → `(故事 :topic (country :name …))`.
- 在X方面 / 在X问题上 qualifying a stance or claim → `:topic X`, with no 方面 node:
  - 在这个问题上的立场 → `(立场 :topic (问题 :mod (这个)))`.
  - 教会对婚姻的传统教义 → `(教义 :mod (传统) :topic (婚姻) :possessor (教会))`.
- X的Y, where X is a kind rather than an owner, is `:mod`: 婚礼的服饰及手势 → `(and (服饰 :mod 婚礼) (手势 :mod 婚礼))`.
- Y in a containing group (天主教会中的社区) → `(社区 :part (天主教会 …))`.
- 本次挑战的材料 → `(材料 :place (挑战 :mod (本次)))`. 以往各季 → `(各季 :temporal (以往))`.
- 在天主教堂，祝福是… → `:place` goes on the subject 祝福, not on identity-91.
- 一种X in a definition is dropped: `(仪式 …)`, with no quant or unit.
- Negated adjectives or nouns: 不尊重 → `(尊重 :polarity -)`. An "X or Y or Z" list of kinds of behaviour → `or`.
- Classifiers are `:unit` next to `:quant`:
  - 16位设计师 → `(设计师 :quant 16 :unit (位))`.
  - The same goes for 份, 款, 名, 个, 辆, 部, 套, 则, 次, 场, 所, 处, 栋.
  - 这一变化 → `(变化 :mod (这) :quant 1)`.
  - 一男一女 → `(男 :quant (一))`, `(女 :quant (一))`.
- Vague numbers are concept nodes: `:quant (x / 几)`, `(x / 多)`, `(x / 许多)`. 70多岁 → `:age (多 :op1 70)`.
- Money and time units:
  - Digits with 万 stay as written: 5.6万元 → `:quant 5.6 :unit (万元)`.
  - Chinese-numeral amounts become full digits in 美元 or 元:
    - 五万美元 → `:quant 50000 :unit (美元)`.
    - 二万五千美元 → 25000.
    - 一万美元 → 10000.
  - `(temporal-quantity :quant 1 :unit (天))`; also `(月)`, `(年)`, `(岁)`.
- Measurements:
  - 震级7.2级 → `(seismic-quantity :quant 7.2 :unit (级))`.
  - 15.5千米 → `(distance-quantity :quant 15.5 :unit (千米))`.
  - 北纬23.77度 → `(location :direction (北) :quant 23.77 :unit (度))`.
- Distributives:
  - 每位设计师 → `(设计师 :mod (每位))`.
  - 每队设计师 → `(设计师 :part (每队))`.
  - 两队设计师 → `(设计师 :part (队 :quant 2))`.
  - 剩下的N强设计师 → `(设计师 :mod (N强) :ARG0-of (剩下-01 :aspect state))`. 剩下的时间 → `(时间 :mod (剩下))`.

**Named entities**
- A quoted title of an event, show or award is one name containing all its words, ordinals included:
  - “中国首届非职业优秀管乐团队展演” → `(show :name (name :op1 "中国" :op2 "首届" … :op7 "展演"))`.
  - “第四届北京十大杰出青年” → `(award :name (name :op1 "北京" … :op4 "青年") :ord (ordinal-entity :value 4 :unit (届)))`.
- Without quotes, an ordinal is not part of the name: `:ord (ordinal-entity :value 11 :unit (届))`. In 第十一届全国政协委员, the ordinal goes on the organization (政协), not on 委员.
- 最后一场挑战 → `:ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场))`.
- A TV programme or season: 天桥骄子第十一季 → `(show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季)))`.
- Write a name with every word that is written in it:
  - 美丽佳人杂志 → `:op1 "美丽" :op2 "佳人" :op3 "杂志"`.
  - Lexus GS 汽车 → three ops.
  - 恒春地震 → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`.
  - 台湾花莲县近海 → `(近海 :part-of (county :name (name :op1 "台湾" :op2 "花莲" :op3 "县")))`.
- Organization types:

  | Named entity | Type |
  |---|---|
  | 国务院, 全国人大常委会, 全国艺术教育委员会, 中央气象署, 县议会 | `government-organization` |
  | 全国政协 | `political-organization` |
  | 国民党, 民进党 | `political-party` |
  | 协会, 学会, 文联 | `organization` or `association` |
  | 解放军军乐团 | `armed-organization` |
  | Magazines | `magazine` (once `publication`) |
  | Newspapers | `newspaper` |
  | Companies and brands (SPiN, 惠普, 欧莱雅, 罗德与泰勒) | `company` |
  | Teams (梦之队) | `organization` |
  | 天主教 | `religious-organization` |
  | 梵蒂冈 | `country` |
  | A ministry (教义部) | `organization` |

- Other named things:
  - Facebook → `platform`. A museum → `museum`.
  - Named roads (中横公路, 苏花改) → `road`. 台铁北回线 → `(railway-line :name (name :op1 "台铁" :op2 "北回线"))`.
  - 全台 → `(region :name (name :op1 "全" :op2 "台"))`.
  - Festivals → `festival` with the name split into words. 文化大革命 → `event`. A car model → `vehicle`.
- A foreign-script name in brackets after a Chinese name gets its own node: `:ARG1-of (identity-91 :ARG2 (person :name …))`.

**Office titles: write `have-org-role-91`, not -92**
- The title is the head node, with the role attached by `:ARG3-of`. Do not give the role an ARG1: `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name …)))`.
- Under 任 / 现任 / 担任 / 出任 / 当选 / 聘 / 推举, the verb's ARG1 (ARG2 for 聘 and 推举) is that title node. With no organization: 当选教宗 → `当选-01 :ARG1 (教宗)`, with no have-org-role.
- Several titles in one organization: `(and :op1 (演奏员 :ARG3-of h) :op2 (指挥 :ARG3-of h))`, re-using one have-org-role-91 h. Use `consecutive` instead of `and` when 先后 says they came one after another.
- A title in apposition to a named person (news) → `(person :name … :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (教宗)))`. This holds even without an organization: 教宗方济各 → `:ARG1-of (have-org-role-91 :ARG3 (教宗))`.
- A title without an organization (艺术总监, 评委) that is not in apposition → no have-org-role-91.

**Copulas and descriptions**
- Copular 是 / 为 and appositive descriptions use `identity-91` (ARG1 the subject, ARG2 the description). Use one identity-91 per description, joined under `and`.
  - X不是罪，但Y是 → two identity-91, each with its own 罪 node.
- A colon or 当中 that lists the members of a group → `include-91`:
  - 欧洲的时尚之都：伦敦、巴黎… → `(时尚之都 :ARG1-of (include-91 :ARG2 (and city …)))`.
  - 系列当中的3款设计 → `(设计 :ARG1-of (include-91 :ARG2 (系列 …)))`.
- Adjective predicates with no roleset → `have-mod-91`:
  - 乐谱版本不统一 → `(have-mod-91 版本 (统一) :polarity -)`.
  - 两队人数不均 → `(have-mod-91 :ARG1 (人数 :part (队 :quant 2)) :ARG2 (不均))`.
- 位于 X → `have-place-91` (ARG1 the thing, ARG2 the place). Never 位于-01: both runs got this wrong.
- 有 introducing participants of an event inside a time span is dropped: 本季有16位设计师争取冠军头衔 → `(争取-01 :ARG0 (设计师 …) :ARG1 (头衔) :temporal (本季))`, not exist-91.
- Other locative or thetic 有 → `exist-91`.
  - 是 + a location-like phrase → `exist-91`: 婚姻是一男一女之间 → `(exist-91 :ARG1 (之间 :op1 (and 男 女)) :ARG2 婚姻)`.
  - X中有Y → `(exist-91 :ARG1 (中 :op1 X) :ARG2 Y)`.
  - 立场有了一定的缓和 → `(exist-91 :ARG1 立场 :ARG2 (缓和 :mod (一定)))`.
- Possession → `have-91`. 有N美元的预算和N天的时间完成作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 …)) :purpose (完成-01 …))`.
- 有了 + event noun → `(have-91 他 (掌握-01 …))`.
- Place of origin: `(人 :place (city … :place (province …)))`.
- 以X为灵感 → `(为-02 :ARG0 X :ARG1 (灵感) :purpose …)`. 以X为题评价 → `:instrument (题 :ARG0-of (为-01 :ARG1 X))`.
- 以X作为材料 → `作为-01` with `:aspect state`. 作为 meaning "serve as" → `作为-02`.
- 机会 + content → `(机会 :ARG1-of (identity-91 :ARG2 EVENT))`.
- 淘汰豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :ARG1 winner :aspect process) :aspect process))`.
- 为X立法 / 为X设计 → `:affectee X`. 对X具有意义 → `:affectee X`.
- 在某些情况下 → `:condition (情况 :mod (某些))` on the event, not `:place`.
- 不足一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`.
- 等 at the end of a list is kept as the last `:opN (等)`. A list after 等 / 如 / 例如 that gives examples of a noun → `:example (and …)`. 例如 at the start of a sentence → root `(have-example-91 :ARG2 main-event)`.
- 被祝福的人或人民 → `(or :op1 人 :op2 人民 :ARG1-of (祝福-01 …))`: the participle modifies the whole `or`.

**Discourse connectives**
- 而 / 但 / 不过 at the start of a sentence → no node. When the gold annotates a sentence-initial 不过 at all, it is `but-91 :ARG2 main`.
- 而 joining an extra clause inside a sentence:
  - When the clause adds a contrasting rule → `contrast-91 :ARG2`, and all the following negated clauses go together under one `and` as ARG2.
  - Otherwise → `and`.
- Use `contrast-91` for a real contrast (X不是…但Y却是). The gold kept 却 as `:mod (却)` once and dropped it once.
- 但 / 但是 inside a sentence → `but-91` (ARG1 the first clause, ARG2 the 但 clause), never `and-but`. 虽然…但 → also but-91.
  - In X表示A，但该文件指出B the two speech events are the args: `(but-91 :ARG1 (表示-01 …) :ARG2 (指出-01 …))`.
- 并 joining a clause → the clause goes under `and`, with `:mod (并)` on the verb.
- 因 / 因为 / 由于 / 鉴于 X:
  - When it is the whole sentence → root `(have-reason-91 :ARG1 Y :ARG2 X)`.
  - Otherwise → `:reason X` on the event, or `:ARG1-of (have-reason-91 :ARG2 X)`.
  - News: 因为 / 受…影响 → `:cause`.
- 凭借 → `:reason (凭借-01 …)`. 通过X来Y → `Y :manner X`.
- 以投票方式 → `:manner (投票-01 :ARG0 …)` (no 方式 node). 透过X选出Y → `(选出-01 … :purpose-of (X))`.
- `consecutive` only for life events in time order or an explicit 之后 / 从此 / 后来 / 结果 (结果 also gets `:mod (结果)`). A list of tasks or rules, and clauses with 并 → `and`.
- Adverbs:
  - Keep 才, 曾, 却, 同样, 仍然, 通常, 分别, 一度, 只, 只能, 全面, 均, 都 as `:mod`.
  - 亲自 and 一同 → `:manner`. 最后 → `:temporal (最后)`. 连续 / 再次 → `:frequency`. 一直 → `:temporal (一直)`. 事先 → `:temporal` on the event it modifies (达到), not on 要求.
  - The gold usually drops 还, 也, 亦, 已经, 完全, 同时 (as a connective), 更, 不仅.
- A quoted sentence appended after a comma with no speech verb (…宣布了这一变化，“人们不应…”) → `(implicit-predicate :ARG0 speaker :ARG1 (content))`, as one more `:opN` of the `and`. Its content events carry `:quote` pointing back to the implicit-predicate.

**Temporal and locative words**
- The Chinese word is the concept, with `:op1`. Never use English after / before:
  - X后 → `(后 :op1 X)`. X之前 → `(之前 :op1 X)`. X期间 → `(期间 :op1 X)`.
  - 工作期间 → `(期间 :op1 (工作-01 :ARG0 …))`.
  - 截至 DATE → `(截至 :op1 date)`.
  - 四个月内 → `:range (内 :op1 (temporal-quantity …))` on the event.
  - 1968年底 → `(底 :part-of (date-entity :year 1968))`.
- X时 with an event X → `:temporal X`, the event directly, with NO 时 node. Both runs wrongly wrote `(时 :op1 …)`.
- 会上 → `:place (上 :op1 (会))`. 本次挑战 → `:place (挑战 :mod (本次))`.
- A date on an event: `:temporal (date-entity …)`. Clock time: `:time "7h58m09s"` inside the date-entity.

**Aspect**
- One-off completed events → `performance`:
  - 担任 in a programme, 选择, 告知, 竞赛-01, and design and complete tasks.
  - 重申, 宣布, 批准, 当选, 决定.
  - An event under 可以 / 能 / 不能 / 不应 (神父可以祝福X, 神父不能祝福同性婚姻, 上帝不能祝福罪恶).
  - 不应被要求 → performance.
  - Do not use habitual for these.
- 表示, 指出 and 视 → `state`. 允许 in an announced permission → `state` (habitual only in a rule list).
- An event nominalized under 提案 / 建议 / 希望 / 豁免 / 用作 / 宣传 → `process`.
- `state`:
  - Holding a post, identity-91, exist-91, have-91, have-mod-91.
  - 须-01, 作为-01, 用作-01, 包含, 具有, 喜欢, 知名, 凭借, 价值, 坚定.
  - Negated rules and negated 改变 (没有改变立场).
- Repeated actions over years and general rules → `habitual` (试图, 吸引 with 一直).

**Document level**
- Temporal:
  - Every main event of a past report or programme description, rules included → `(document-creation-time :before EVENT)`. Never `:overlap` or `:after` with document-creation-time.
  - A date and its event: `(date :overlap event)`.
  - Chain every other event of the sentence to the main event, mostly with `:overlap`. Use `:before` / `:after` only for a clear order (prize 获得 after the work: `(have-91 :after 获得-01)`).
- Modal:
  - Write `(root :modal author)` once.
  - Each event gets `(author :full-affirmative X)`, or `:full-negative` when negated (不 / 未 / 没有 / 不会), reported content included.
  - Ability or permission (可, 可以, 能, 能够 + verb) → `(author :neutral-affirmative EVENT)`. Both runs wrongly wrote full-affirmative for 可得到, 可选择 and 能够晋身. Exception: in the news gold, 批准神父可以祝福 had 祝福 full-affirmative, because the permission is granted by 批准.
  - 须-01: write `(author :full-affirmative 须-01)` and `(须-01 :unspecified X)` for its ARG1 event and every purpose event under it. Never `(author :full-affirmative X)` for those.
- Coref:
  - Chain repeated entities across sentences with `:same-entity`, earlier to later: the main person, the designers, the judges (评审们), the magazine, companies, cities, organizations (梵蒂冈, 教会), 上帝, and 本季 with the show.
  - Chain repeated events with `:same-event`.
  - Never write a self-loop such as `(x :same-event x)`, and never link two different people.
  - Same-sentence repeats are re-entrancies, not coref triples.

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
    :op1 (s1i / identity-91
        :ARG1 (s1p / individual-person
            :name (s1n / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1n2 / name :op1 "山东" :op2 "日照")))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1z / 指挥家
            :mod (s1j / 军旅)
            :place (s1g / country
                :name (s1n3 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1d / 指挥
            :mod (s1g2 / 国家)
            :mod (s1y / 一级))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1x / 军衔
            :mod (s1s / 少将
                :mod (s1l / 陆军)))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1a2 / and
            :op1 (s1u / school
                :name (s1n4 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n5 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1o / armed-organization
            :name (s1n6 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1t / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2t / 任-01
        :ARG0 (s2i / implicit-argument)
        :ARG1 (s2c / consecutive
            :op1 (s2e / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG2 (s2o / armed-organization
                        :name (s2n / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s2e2 / 指挥
                :ARG3-of s2h)
            :op3 (s2e3 / 队长
                :mod (s2m / 乐队)
                :ARG3-of s2h)
            :op4 (s2e4 / 团长
                :mod (s2f / 副)
                :ARG3-of s2h)
            :op5 (s2e5 / 团长
                :ARG3-of s2h))
        :temporal (s2d / date-interval
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2x / 现任-01
        :ARG0 s2i
        :ARG1 (s2z / 总监
            :mod (s2y / 音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG2 s2o))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG2 (s3b / and
            :op1 (s3w / 委员
                :ARG3-of (s3h / have-org-role-91
                    :ARG2 (s3o / political-organization
                        :name (s3n / name :op1 "全国" :op2 "政协"))))
            :op2 (s3w2 / 委员
                :ARG3-of (s3h2 / have-org-role-91
                    :ARG2 (s3o2 / organization
                        :name (s3n2 / name :op1 "全国" :op2 "文联"))))
            :op3 (s3z / 主席
                :ARG3-of (s3h3 / have-org-role-91
                    :ARG2 (s3o3 / association
                        :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))))
            :op4 (s3l / 理事
                :ARG3-of (s3h4 / have-org-role-91
                    :ARG2 (s3o4 / association
                        :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会")))))
        :aspect state)
    :op2 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3m / 政府)
            :mod (s3m2 / 特殊)
            :ARG1-of (s3d / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n5 / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG0 (s4p / individual-person
        :name (s4n / name :op1 "于海"))
    :reason (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥
            :topic (s4y / 演奏-01
                :ARG1 (s4g / 国歌))
            :place (s4h / 活动
                :mod (s4m / 重大)
                :topic (s4q / 庆典)
                :mod (s4gj / 国家)))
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
        :ARG1 (s5z / 提案
            :topic (s5l / 立法-01
                :ARG1 (s5g / 国歌)))
        :place (s5h / 会议
            :mod (s5n / 全国政协))
        :duration (s5d / temporal-quantity :quant 10 :unit (s5u / 年))
        :temporal (s5b / 后
            :op1 (s5e / 当选-01
                :ARG0 s5p
                :ARG1 (s5w / 委员
                    :ARG3-of (s5h2 / have-org-role-91
                        :ARG2 (s5o / political-organization
                            :name (s5n2 / name :op1 "全国" :op2 "政协"))))
                :temporal (s5y / date-entity :year 2008)
                :aspect performance))
        :aspect habitual)
    :op2 (s5c / 成为-01
        :ARG0 s5p
        :ARG1 (s5r / 人
            :mod (s5m / 主要)
            :ARG0-of (s5j / 建议-01
                :ARG1 s5l
                :aspect process))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6n2 / name :op1 "山东" :op2 "日照"))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6p
        :place (s6c2 / city
            :name (s6n3 / name :op1 "高密"))
        :aspect process)
    :op3 (s6x / 喜欢-01
        :ARG0 s6p
        :ARG1 (s6w / 文艺)
        :temporal (s6s / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 参加-01
        :ARG0 (s7p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s7x / 宣传队
            :mod (s7s / 学校))
        :temporal (s7t / and
            :op1 (s7g / 三)
            :op2 (s7g2 / 四年级)
            :mod (s7xx / 小学))
        :aspect performance)
    :op2 (s7z / 自学-01
        :ARG0 s7p
        :ARG1 (s7y / 乐器
            :mod (s7m / 民族)
            :example (s7e / and
                :op1 (s7d / 竹笛)
                :op2 (s7k / 口琴)
                :op3 (s7er / 二胡)
                :op4 (s7dd / 等)))
        :mod (s7b / 并)
        :aspect activity)
    :op3 (s7q / 演奏-01
        :ARG0 s7p
        :ARG1 (s7a2 / and
            :op1 (s7r / 语录歌)
            :op2 (s7r2 / 片段
                :mod (s7r3 / 样板戏)))
        :instrument (s7i / 乐器
            :mod (s7j / 一些))
        :temporal (s7dg / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8w / 为主-01
        :ARG0 (s8b / and
            :op1 (s8x / 学习-01
                :ARG0 (s8p / individual-person
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s8y / 音乐)
                :aspect activity)
            :op2 (s8l / 了解-02
                :ARG0 s8p
                :ARG1 s8y
                :aspect activity))
        :ARG1 (s8m / 摸索-02
            :ARG0 s8p
            :aspect activity)
        :temporal (s8yy / 幼年)
        :aspect state)
    :op2 (s8t / 尽显-00
        :ARG0 (s8z / 天赋
            :mod s8y
            :possessor s8p)
        :temporal (s8h / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9g / temporal-quantity :quant 13 :unit (s9u / 岁)))
        :ARG1 (s9y / 年龄)
        :temporal (s9d / date-entity
            :year (s9dd / 底 :part-of (s9dy / date-entity :year 1968)))
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9p
        :purpose (s9c / 参加-01
            :ARG0 s9p
            :ARG1 (s9e / 兵
                :topic (s9t / 工程)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10a / and
            :op1 (s10x / 体检-01
                :ARG0 (s10p / individual-person
                    :refer-person 3rd
                    :refer-number singular))
            :op2 (s10y / 政审))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 s10p
        :polarity -
        :reason (s10r / 要求
            :mod (s10n / 年龄
                :ARG0-of (s10m / 满-02
                    :polarity -)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11z / 招生-01
        :ARG0 (s11o / armed-organization
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :goal (s11p / province
            :name (s11n2 / name :op1 "山东"))
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n3 / name :op1 "高密")
            :mod (s11y / 整个))
        :ARG2 (s11m / 名额
            :quant 8
            :unit (s11u / 个)
            :mod (s11j / 只))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12t / 入选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "于海"))
        :polarity -
        :reason (s12d / 导致-01
            :ARG0 (s12k / 咳嗽)
            :ARG1 (s12h / have-91
                :ARG1 (s12f / 肺部)
                :ARG2 (s12g / 钙化点)
                :aspect state)
            :aspect state)
        :aspect performance)
    :ARG2 (s12j / 接到-01
        :ARG0 s12p
        :ARG1 (s12x / 通知
            :ARG0-of (s12r / 让-02
                :ARG1 s12p
                :ARG2 (s12ti / 体检-01
                    :ARG0 s12p
                    :frequency (s12z / 再次)
                    :aspect performance)))
        :temporal (s12af / 后
            :op1 (s12q / temporal-quantity :quant (s12j2 / 数) :unit (s12u / 天)))
        :reason (s12kq / 空缺-01
            :ARG1 (s12m / 名额
                :quant 1
                :unit (s12ge / 个))
            :place (s12lx / 县
                :mod (s12ln / 临))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13t / 通过-03
        :ARG0 (s13p / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s13m / 满-02
                :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
                :polarity -
                :temporal (s13d / 当时)))
        :ARG1 (s13x / 体检-01
            :ARG0 s13p)
        :mod (s13s / 顺利)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13p
        :ARG1 (s13o / armed-organization
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :mod (s13b / 并)
        :manner (s13y / 成功)
        :reason (s13r / 凭借-01
            :ARG1 (s13a / and
                :op1 (s13e / 努力
                    :possessor s13p)
                :op2 (s13g / 天赋
                    :possessor s13p))
            :aspect state)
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
        :aspect activity)
    :temporal (s14h / 之后
        :op1 (s14c / 考入-01
            :ARG0 s14p
            :ARG1 (s14o / armed-organization
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :mod (s14y / 才)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15t / 接触-01
    :ARG0 (s15p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s15y / 乐器
        :mod (s15x / 西洋))
    :polarity -
    :temporal (s15b / 之前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15h / 家乡)
            :aspect performance))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16t / 分配-01
    :ARG0 (s16l / 老师)
    :ARG1 (s16c / 吹奏-01
        :ARG0 (s16p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s16d / 单簧管)
        :aspect activity)
    :ARG2 s16p
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16o / armed-organization
                :name (s16n / name :op1 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / have-91
        :ARG1 (s17x / 学员
            :part-of (s17o / armed-organization
                :name (s17n / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17t / 时间
            :mod (s17z / 学习
                :mod (s17zz / 专业))
            :ARG0-of (s17f / 不足-01
                :ARG2 (s17q / temporal-quantity :quant 1 :unit (s17u / 小时))))
        :frequency (s17d / 每天)
        :mod (s17j / 只)
        :reason (s17r / have-place-91
            :ARG1 (s17y / 当年)
            :ARG2 (s17w / 时期
                :mod (s17e / event
                    :name (s17n2 / name :op1 "文化" :op2 "大革命"))))
        :aspect state)
    :ARG2 (s17a / and
        :op1 (s17l / 利用-01
            :ARG0 (s17p / individual-person
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s17m / 时间
                :poss-placeholder-removed (s17k / 休息-01
                    :ARG0 (s17rn / 人
                        :mod (s17bi / 别))
                    :aspect activity))
            :manner (s17s / 偷偷)
            :aspect performance)
        :op2 (s17p2 / 练习-01
            :ARG0 s17p
            :ARG1 (s17d2 / 单簧管)
            :aspect activity)
        :op3 (s17p3 / 学习-01
            :ARG0 s17p
            :ARG1 (s17v / and
                :op1 (s17v1 / 视唱练耳)
                :op2 (s17v2 / 理论
                    :mod (s17v3 / 音乐)))
            :aspect activity)))

# ::snt 18
# sentence level graph:
(s18h / have-91
    :ARG1 (s18p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG2 (s18z / 掌握-01
        :ARG0 s18p
        :ARG1 (s18y / 要领
            :mod (s18x / 乐器
                :mod (s18w / 西洋)))
        :aspect performance)
    :reason (s18r / 凭借-01
        :ARG1 (s18a / and
            :op1 (s18q / 勤奋)
            :op2 (s18g / 悟性))
        :aspect state)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19t / 脱颖而出-01
        :ARG0 (s19p / individual-person
            :name (s19n / name :op1 "于海"))
        :temporal (s19k / 考核
            :temporal (s19h / 之后))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19p
        :ARG1 (s19x / 阶段
            :mod (s19y / 学习
                :mod (s19w / 院校))
            :mod (s19a / and
                :op1 (s19b / 正规)
                :op2 (s19d / 紧张)))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20t / 任-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20c / consecutive
            :op1 (s20e / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG2 (s20o / armed-organization
                        :name (s20n2 / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s20e2 / 指挥
                :ARG3-of s20h)
            :op3 (s20e3 / 队长
                :mod (s20m / 乐队)
                :ARG3-of s20h)
            :op4 (s20e4 / 团长
                :mod (s20f / 副)
                :ARG3-of s20h))
        :temporal (s20d / date-interval
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :aspect state)
    :op2 (s20x / 出任-01
        :ARG0 s20p
        :ARG1 (s20z / 团长
            :ARG3-of (s20h2 / have-org-role-91
                :ARG2 (s20o2 / armed-organization
                    :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20y / 不再-01
        :ARG0 s20p
        :ARG1 (s20w / 担任-01
            :ARG0 s20p
            :ARG1 s20z
            :aspect state)
        :temporal (s20q / 截至
            :op1 (s20d4 / date-entity :year 2010 :month 7))
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21t / 自办-01
        :ARG0 (s21i / implicit-argument)
        :ARG1 (s21o / association
            :name (s21n / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21p / 推举-01
        :ARG1 s21i
        :ARG2 (s21z / 主席
            :mod (s21y / 首任)
            :ARG3-of (s21h / have-org-role-91
                :ARG2 s21o))
        :mod (s21b / 并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22t / 举办-01
    :ARG0 (s22i / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23t / 放到-01
        :ARG0 (s23p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s23j / 精力
            :quant (s23m / 更多))
        :ARG2 (s23b / and
            :op1 (s23x / 推广-01
                :ARG0 s23p
                :ARG1 (s23g / 管乐))
            :op2 (s23y / 普及-01
                :ARG0 s23p
                :ARG1 s23g))
        :temporal (s23h / 后
            :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23k / 举办-01
        :ARG0 s23p
        :ARG1 (s23z / 讲座
            :mod (s23zz / 普及
                :topic (s23yy / 音乐)))
        :place (s23c / 高校
            :mod (s23e / 各大))
        :temporal (s23f / 先后)
        :aspect performance)
    :op3 (s23q / 带队-01
        :ARG0 s23p
        :purpose (s23r / 演出-01
            :ARG0 s23p
            :place (s23l / and
                :op1 (s23l1 / 部队)
                :op2 (s23l2 / 学校)
                :op3 (s23l3 / 机关)
                :op4 (s23l4 / 厂矿)
                :mod (s23l5 / 各地
                    :mod (s23l6 / 全国)))
            :aspect activity)
        :frequency (s23u / 经常)
        :aspect habitual)
    :op4 (s23v / 受到-02
        :ARG0 s23p
        :ARG1 (s23w / 欢迎
            :mod (s23x2 / 热烈))
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24t / 担任-01
        :ARG0 (s24p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s24b / and
            :op1 (s24x / 执委
                :mod (s24w / 评审
                    :mod (s24z / 资格)
                    :part-of (s24y / 系列
                        :mod (s24o / 解放军艺术)
                        :topic (s24m / 音乐
                            :mod (s24mz / 专业)))))
            :op2 (s24d / 主任
                :mod (s24f / 副)))
        :aspect state)
    :op2 (s24t2 / 担任-01
        :ARG0 s24p
        :ARG1 (s24j / 评委
            :part-of (s24c / 比赛
                :topic (s24mu / 音乐)
                :mod (s24q / 全国性)
                :mod (s24v / 许多)))
        :aspect state)
    :op3 (s24g / 赴-00
        :ARG0 s24p
        :goal (s24k / 国外)
        :purpose (s24t3 / 担任-01
            :ARG0 s24p
            :ARG1 (s24j2 / 评委
                :part-of (s24c2 / 大赛
                    :topic (s24l / 管乐)
                    :mod (s24n / 国际)))
            :aspect performance)
        :frequency (s24fm / 多次)
        :aspect performance)
    :op4 (s24pp / 聘为-01
        :ARG0 (s24e / government-organization
            :name (s24en / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24cw / 常委
            :ARG3-of (s24h / have-org-role-91
                :ARG2 (s24o2 / government-organization
                    :name (s24n2 / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))))
        :temporal (s24d2 / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i / identity-91
        :ARG1 (s25p / individual-person
            :name (s25n / name :op1 "于海"))
        :ARG2 (s25z / 教授
            :mod (s25j / 兼职)
            :ARG3-of (s25h / have-org-role-91
                :ARG2 (s25u / and
                    :op1 (s25u1 / university
                        :name (s25n1 / name :op1 "北京" :op2 "大学"))
                    :op2 (s25u2 / university
                        :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                    :op3 (s25u3 / school
                        :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                    :op4 (s25u4 / 等)
                    :quant (s25q / 十余)
                    :unit (s25ut / 所))))
        :aspect state)
    :op2 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (s25e / 活动
            :mod (s25d / 大型)
            :example (s25f / and
                :op1 (s25f1 / festival
                    :name (s25m1 / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                :op2 (s25f2 / festival
                    :name (s25m2 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                :op3 (s25f3 / event
                    :name (s25m3 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
                :op4 (s25f4 / 等)))
        :aspect performance)
    :op3 (s25g / 担任-01
        :ARG0 s25p
        :ARG1 (s25k / 总监
            :mod (s25l / 艺术))
        :mod (s25b / 并)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26t / 当选-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :ARG3-of (s26h / have-org-role-91
                :ARG2 (s26o / political-organization
                    :name (s26n2 / name :op1 "全国" :op2 "政协")
                    :ord (s26r / ordinal-entity :value 11 :unit (s26u / 届)))))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26c / consecutive
        :op1 (s26j / 进入-01
            :ARG0 s26p
            :ARG1 (s26z / 政界)
            :aspect performance)
        :op2 (s26k / 参政-01
            :ARG0 s26p
            :aspect activity))
    :op3 (s26l / 连任-01
        :ARG0 s26p
        :ARG1 s26w
        :temporal (s26d2 / date-entity :year 2013)
        :mod (s26b / 并)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s27z / 提案
        :topic (s27l / 立法-01
            :ARG1 (s27g / 国歌)))
    :place (s27h / 会议
        :mod (s27n / 全国政协))
    :duration (s27d / temporal-quantity :quant 10 :unit (s27u / 年))
    :temporal (s27b / 后
        :op1 (s27e / 当选-01
            :ARG0 s27p
            :ARG1 (s27w / 委员
                :ARG3-of (s27h2 / have-org-role-91
                    :ARG2 (s27o / political-organization
                        :name (s27n2 / name :op1 "全国" :op2 "政协"))))
            :temporal (s27y / date-entity :year 2008)
            :aspect performance))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28t / 表示-01
    :ARG0 (s28p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG1 (s28z / 乱象
            :quant (s28q / 一些)
            :topic (s28u / 使用-01
                :ARG1 (s28g / 国歌))
            :example (s28e / and
                :op1 (s28g1 / 改变-01
                    :ARG1 (s28a / and
                        :op1 (s28s / 速度
                            :possessor s28g)
                        :op2 (s28q2 / 情绪
                            :possessor s28g))
                    :manner (s28m / 随意)
                    :aspect performance)
                :op2 (s28b / and
                    :op1 (s28x1 / 嬉笑-00)
                    :op2 (s28x2 / 打闹-00)
                    :temporal (s28y / 演唱-01
                        :ARG1 s28g))
                :op3 (s28d / 播放-01
                    :ARG1 s28g
                    :place (s28h / 活动
                        :mod (s28i / 婚丧)
                        :mod (s28j / 商业)))))
        :temporal (s28f / 近年来)
        :aspect performance)
    :place (s28k / 上
        :op1 (s28m2 / 会))
    :aspect state)

# ::snt 29
# sentence level graph:
(s29t / 作出-01
    :ARG0 (s29p / 人
        :quant (s29q / 一些))
    :ARG1 (s29x / 行为
        :mod (s29o / or
            :op1 (s29a / 尊重
                :polarity -)
            :op2 (s29b / 亵渎)
            :op3 (s29c / 侮辱)))
    :ARG2 (s29g / 国歌)
    :example (s29e / 篡改-01
        :ARG0 (s29p2 / 人
            :quant (s29q2 / 一些))
        :ARG1 s29g
        :ARG2 (s29l / and
            :op1 (s29s1 / 歌
                :topic (s29n / 二奶))
            :op2 (s29s2 / 歌
                :topic (s29c2 / 炒股))
            :op3 (s29d / 等))
        :aspect performance)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30t / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30z / 变动
            :quant (s30q / 几)
            :unit (s30u / 次))
        :temporal (s30h / 历史)
        :aspect performance)
    :op2 (s30m / have-mod-91
        :ARG1 (s30b / 版本
            :mod (s30l / 乐谱))
        :ARG2 (s30x / 统一)
        :polarity -
        :aspect state)
    :op3 (s30e / exist-91
        :ARG1 (s30f / 方面
            :mod (s30f1 / and
                :op1 (s30s / 速度
                    :mod (s30y / 唱奏))
                :op2 (s30li / 力度)
                :op3 (s30d / 等)))
        :ARG2 (s30k / 标准
            :mod (s30n / 统一))
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31t / 看到-01
        :ARG0 (s31p / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31x / 新闻
            :ARG1-of (s31i / identity-91
                :ARG2 (s31f / 发现-01
                    :ARG0 (s31m / 音乐家
                        :mod (s31o / 老)
                        :quant 1
                        :unit (s31w / 位)
                        :age (s31g / 多 :op1 70))
                    :ARG1 (s31h / have-91
                        :ARG1 (s31v / 版本
                            :mod (s31c / 曲谱
                                :mod (s31gg / 国歌))
                            :ARG1-of (s31y / 引用-01
                                :place (s31b / 报道
                                    :mod (s31md / 媒体))))
                        :ARG2 (s31e / 错误
                            :quant (s31q / 几十)
                            :unit (s31u / 处)))
                    :aspect performance)))
        :temporal (s31b2 / 提交-01
            :ARG1 (s31d / 草案
                :mod (s31l / law
                    :name (s31n2 / name :op1 "国歌法")))
            :ARG2 (s31z / government-organization
                :name (s31n3 / name :op1 "全国" :op2 "人大" :op3 "常委会"))
            :purpose (s31ch / 初审)
            :temporal (s31dd / date-entity :year 2017 :month 6)
            :aspect performance)
        :aspect performance)
    :op2 (s31r / 表示-01
        :ARG0 s31p
        :ARG1 (s31k / have-mod-91
            :ARG1 (s31xx / 现象
                :mod (s31zz / 这些))
            :ARG2 (s31ap / 应该
                :polarity -
                :degree intensifier)
            :aspect state)
        :mod (s31bb / 并)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32t / 发表-01
        :ARG0 (s32p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s32w / 文章)
        :place (s32n / newspaper
            :name (s32nn / name :op1 "中国" :op2 "艺术" :op3 "报"))
        :aspect performance)
    :op2 (s32b / 表示-01
        :ARG0 s32p
        :ARG1 (s32e / exist-91
            :ARG1 (s32z / 意识
                :mod (s32y / 教育)
                :topic (s32g / 国歌))
            :ARG2 (s32q / 问题)
            :temporal (s32d / 当时)
            :aspect state)
        :temporal s32t
        :aspect state))

# ::snt 33
# sentence level graph:
(s33t / 认为-01
    :ARG0 (s33p / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33a / and
        :op1 (s33i / identity-91
            :ARG1 (s33g / 国歌)
            :ARG2 (s33b / and
                :op1 (s33s / 声音
                    :mod (s33o / 第一)
                    :possessor (s33c / 国家))
                :op2 (s33f / 标志
                    :topic (s33s2 / 声音
                        :possessor s33c)))
            :aspect state)
        :op2 (s33d / 受到-01
            :ARG1 s33g
            :ARG2 (s33l / 保护
                :possessor (s33w / 法律))
            :aspect state)
        :op3 (s33h / 立法-01
            :ARG1 (s33y / 保护-01
                :ARG1 s33g
                :aspect process)
            :ARG1-of (s33r / have-reason-91
                :ARG2 s33d)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34t / 希望-01
    :ARG0 (s34p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s34f / 反映-01
        :ARG0 s34p
        :ARG1 (s34a / and
            :op1 (s34x / 精神
                :mod (s34m / 民族))
            :op2 (s34y / 情结
                :mod (s34ai / 爱国主义))
            :op3 (s34z / 故事
                :topic (s34c / country
                    :name (s34n / name :op1 "中国")))
            :ARG1-of (s34s / 渗透-01
                :place (s34g / 国歌)))
        :manner (s34l / 立法-01
            :aspect process)
        :aspect process)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35t / 表决-01
    :ARG0 (s35m / 会议
        :ord (s35r / ordinal-entity :value 3 :unit (s35u / 次))
        :mod (s35h / 全体)
        :part-of (s35m2 / 会议
            :ord (s35r2 / ordinal-entity :value 29 :unit (s35u2 / 次))
            :part-of (s35o / government-organization
                :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")
                :ord (s35r3 / ordinal-entity :value 12 :unit (s35u3 / 届)))))
    :ARG1 (s35p / 通过-01
        :ARG1 (s35l / law
            :name (s35n2 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
        :aspect performance)
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36t / 写下-01
    :ARG0 (s36p / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36g / 感慨
        :ARG1-of (s36i / identity-91
            :ARG2 (s36a / and
                :op1 (s36e / exist-91
                    :ARG1 (s36z / 中
                        :op1 (s36gg / 国歌))
                    :ARG2 (s36y / 故事
                        :topic (s36c / country
                            :name (s36n2 / name :op1 "中国"))))
                :op2 (s36e2 / exist-91
                    :ARG1 (s36z2 / 中
                        :op1 s36gg)
                    :ARG2 (s36y2 / 精神
                        :mod (s36m / 民族)))
                :op3 (s36h / 喝彩-01
                    :ARG0 (s36w / person
                        :refer-person 1st
                        :refer-number plural)
                    :ARG1 (s36l / 立法-01
                        :ARG1 s36gg
                        :mod (s36f / 终于))))))
    :temporal (s36b / 后
        :op1 (s36x / 宣布-01
            :ARG1 (s36tg / 通过-01)
            :aspect performance))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37t / 呼吁-01
    :ARG0 (s37p / individual-person
        :name (s37n / name :op1 "于海"))
    :ARG2 (s37r / 让-02
        :ARG1 (s37c / 孩子
            :quant (s37m / 更多))
        :ARG2 (s37l / 喜欢-01
            :ARG0 s37c
            :ARG1 (s37y / 艺术
                :mod (s37g / 管乐))
            :aspect state))
    :place (s37h / 上
        :op1 (s37u / 会))
    :mod (s37z / 曾)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38t / 评为-01
        :ARG1 (s38p / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG2 (s38w / award
            :name (s38n2 / name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年")
            :ord (s38r / ordinal-entity :value 4 :unit (s38u / 届)))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38x / 评选-01
        :ARG0 (s38z / newspaper
            :name (s38n3 / name :op1 "音乐" :op2 "周报"))
        :ARG1 s38p
        :ARG2 (s38y / 人物
            :mod (s38m / 音乐)
            :mod (s38c / 中国)
            :mod (s38nn / 年度)
            :temporal (s38d2 / date-entity :year 2009))
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39t / 授予-01
    :ARG0 (s39o / government-organization
        :name (s39n / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39w / award
        :name (s39n2 / name :op1 "德艺双馨" :op2 "的" :op3 "名师" :op4 "名家"))
    :ARG2 (s39i / implicit-argument)
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40t / 评价-02
        :ARG0 (s40n / newspaper
            :name (s40nn / name :op1 "解放军报")
            :ARG1-of (s40c / 出版-01
                :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40p / individual-person
            :name (s40pn / name :op1 "于海"))
        :ARG2 (s40y / 指挥
            :mod (s40q / 青年)
            :mod (s40f / 第一)
            :place (s40j / 军中))
        :mod (s40g / 曾)
        :aspect performance)
    :op2 (s40s / 称-02
        :ARG0 s40n
        :ARG1 (s40b / and
            :op1 (s40h1 / have-mod-91
                :ARG1 (s40z / 动作
                    :mod (s40zz / 指挥))
                :ARG2 (s40m / and
                    :op1 (s40m1 / 朴实大方)
                    :op2 (s40m2 / 适度)
                    :op3 (s40m3 / 严谨))
                :aspect state)
            :op2 (s40h2 / have-mod-91
                :ARG1 (s40r / 柔
                    :part-of (s40g1 / 刚))
                :ARG2 (s40g2 / 刚)
                :aspect state)
            :op3 (s40h3 / 闪烁-01
                :ARG0 (s40k / and
                    :op1 (s40l / 生命
                        :mod (s40e / 活力))
                    :op2 (s40e2 / 光彩))
                :place (s40pl / 之间
                    :op1 (s40pt / and
                        :op1 (s40pd / 点)
                        :op2 (s40ln / 线)
                        :ARG1-of (s40yx / 运行-01
                            :ARG0 (s40bt / 指挥棒
                                :possessor s40p))))
                :aspect state))
        :aspect state)
    :op3 (s40v / 誉为-01
        :ARG0 (s40ye / 乐评界)
        :ARG1 s40p
        :ARG2 (s40jj / 指挥家
            :mod (s40jy / 军旅)
            :place (s40gn / 国内)
            :ARG0-of (s40ju / 具-01
                :ARG1 (s40ru / and
                    :op1 (s40rq / 人气)
                    :op2 (s40rr / 影响力))
                :degree intensifier))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1i)
               (document-creation-time :before s1b)
               (s1b :before s1k)
               (s1t :overlap s1k)
               (document-creation-time :before s2t)
               (s2d :overlap s2t)
               (document-creation-time :overlap s2x)
               (document-creation-time :before s3i)
               (s3i :overlap s3e)
               (document-creation-time :before s4k)
               (s4k :overlap s4d)
               (document-creation-time :before s5t)
               (s5t :after s5e)
               (s5t :overlap s5c)
               (document-creation-time :before s6b)
               (s6d :overlap s6b)
               (s6b :before s6g)
               (s6b :overlap s6x)
               (document-creation-time :before s7c)
               (s7c :overlap s7z)
               (s7c :overlap s7q)
               (document-creation-time :before s8w)
               (s8w :before s8t)
               (document-creation-time :before s9x)
               (s9x :before s9b)
               (s9b :overlap s9c)
               (document-creation-time :before s10l)
               (s10l :after s10t)
               (document-creation-time :before s11z)
               (s11d :overlap s11z)
               (s11z :overlap s11e)
               (document-creation-time :before s12t)
               (s12t :before s12j)
               (s12j :overlap s12ti)
               (document-creation-time :before s13t)
               (s13t :before s13k)
               (document-creation-time :before s14k)
               (s14k :after s14c)
               (s14k :overlap s14x)
               (document-creation-time :before s15t)
               (s15t :before s15l)
               (document-creation-time :before s16t)
               (s16t :after s16j)
               (s16t :overlap s16c)
               (document-creation-time :before s17h)
               (s17h :overlap s17l)
               (s17l :overlap s17p2)
               (s17l :overlap s17p3)
               (document-creation-time :before s18h)
               (s18h :overlap s18z)
               (document-creation-time :before s19t)
               (s19t :before s19j)
               (s19j :overlap s19j)
               (document-creation-time :before s20t)
               (s20t :before s20x)
               (s20x :before s20y)
               (s20d3 :overlap s20x)
               (document-creation-time :before s21t)
               (s21d :overlap s21t)
               (s21t :overlap s21p)
               (document-creation-time :before s22t)
               (s21t :before s22t)
               (document-creation-time :before s23t)
               (s23d :before s23t)
               (s23t :overlap s23k)
               (s23t :overlap s23q)
               (s23t :overlap s23v)
               (document-creation-time :before s24t)
               (s24t :overlap s24t2)
               (s24t :overlap s24g)
               (s24d2 :overlap s24pp)
               (document-creation-time :before s24pp)
               (document-creation-time :before s25i)
               (s25i :overlap s25c)
               (s25i :overlap s25g)
               (document-creation-time :before s26t)
               (s26d :overlap s26t)
               (s26t :before s26j)
               (s26j :before s26k)
               (s26d2 :overlap s26l)
               (document-creation-time :before s27t)
               (s27t :after s27e)
               (document-creation-time :before s28t)
               (s28t :overlap s28c)
               (s28c :overlap s28g1)
               (s28c :overlap s28d)
               (document-creation-time :before s29t)
               (s29t :overlap s29e)
               (document-creation-time :before s30t)
               (s30t :overlap s30m)
               (s30t :overlap s30e)
               (document-creation-time :before s31t)
               (s31dd :overlap s31b2)
               (s31t :overlap s31b2)
               (s31t :before s31f)
               (s31t :overlap s31r)
               (document-creation-time :before s32t)
               (s32t :overlap s32b)
               (s32b :overlap s32e)
               (document-creation-time :before s33t)
               (s33t :overlap s33i)
               (s33t :overlap s33d)
               (s33t :overlap s33h)
               (document-creation-time :before s34t)
               (s34t :overlap s34f)
               (document-creation-time :before s35t)
               (s35d :overlap s35t)
               (document-creation-time :before s36t)
               (s36t :after s36x)
               (s36t :overlap s36h)
               (document-creation-time :before s37t)
               (s37t :overlap s37l)
               (document-creation-time :before s38t)
               (s38d :overlap s38t)
               (s38d2 :overlap s38x)
               (document-creation-time :before s39t)
               (s39d :overlap s39t)
               (document-creation-time :before s40t)
               (s40d :overlap s40c)
               (s40t :overlap s40s)
               (s40t :overlap s40v))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s2t)
            (author :full-affirmative s2x)
            (author :full-affirmative s3i)
            (author :full-affirmative s3e)
            (author :full-affirmative s3d)
            (author :full-affirmative s4k)
            (author :full-affirmative s4d)
            (author :full-affirmative s5t)
            (author :full-affirmative s5e)
            (author :full-affirmative s5c)
            (author :full-affirmative s5j)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :full-affirmative s7q)
            (author :full-affirmative s8w)
            (author :full-affirmative s8x)
            (author :full-affirmative s8l)
            (author :full-affirmative s8m)
            (author :full-affirmative s8t)
            (author :full-affirmative s9x)
            (author :full-affirmative s9b)
            (author :full-affirmative s9c)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-affirmative s10x)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-negative s12t)
            (author :full-affirmative s12d)
            (author :full-affirmative s12h)
            (author :full-affirmative s12j)
            (author :full-affirmative s12ti)
            (author :full-affirmative s12kq)
            (author :full-affirmative s13t)
            (author :full-affirmative s13x)
            (author :full-affirmative s13k)
            (author :full-affirmative s13r)
            (author :full-negative s13m)
            (author :full-affirmative s14k)
            (author :full-affirmative s14x)
            (author :full-affirmative s14c)
            (author :full-negative s15t)
            (author :full-affirmative s15l)
            (author :full-affirmative s16t)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17h)
            (author :full-affirmative s17r)
            (author :full-affirmative s17l)
            (author :full-affirmative s17k)
            (author :full-affirmative s17p2)
            (author :full-affirmative s17p3)
            (author :full-affirmative s18h)
            (author :full-affirmative s18z)
            (author :full-affirmative s18r)
            (author :full-affirmative s19t)
            (author :full-affirmative s19j)
            (author :full-affirmative s20t)
            (author :full-affirmative s20x)
            (author :full-negative s20y)
            (author :full-negative s20w)
            (author :full-affirmative s21t)
            (author :full-affirmative s21p)
            (author :full-affirmative s22t)
            (author :full-affirmative s23t)
            (author :full-affirmative s23x)
            (author :full-affirmative s23y)
            (author :full-affirmative s23k)
            (author :full-affirmative s23q)
            (author :full-affirmative s23r)
            (author :full-affirmative s23v)
            (author :full-affirmative s24t)
            (author :full-affirmative s24t2)
            (author :full-affirmative s24g)
            (author :full-affirmative s24t3)
            (author :full-affirmative s24pp)
            (author :full-affirmative s25i)
            (author :full-affirmative s25c)
            (author :full-affirmative s25g)
            (author :full-affirmative s26t)
            (author :full-affirmative s26j)
            (author :full-affirmative s26k)
            (author :full-affirmative s26l)
            (author :full-affirmative s27t)
            (author :full-affirmative s27e)
            (author :full-affirmative s28t)
            (author :full-affirmative s28c)
            (s28t :full-affirmative s28c)
            (s28t :full-affirmative s28g1)
            (s28t :full-affirmative s28d)
            (s28t :full-affirmative s28y)
            (author :full-affirmative s29t)
            (author :full-affirmative s29e)
            (author :full-affirmative s30t)
            (author :full-affirmative s30m)
            (author :full-affirmative s30e)
            (author :full-affirmative s31t)
            (author :full-affirmative s31f)
            (author :full-affirmative s31h)
            (author :full-affirmative s31b2)
            (author :full-affirmative s31r)
            (author :full-affirmative s31k)
            (author :full-affirmative s32t)
            (author :full-affirmative s32b)
            (s32b :full-affirmative s32e)
            (author :full-affirmative s33t)
            (s33t :full-affirmative s33i)
            (s33t :full-affirmative s33d)
            (s33t :full-affirmative s33h)
            (author :full-affirmative s34t)
            (s34t :full-affirmative s34f)
            (author :full-affirmative s35t)
            (author :full-affirmative s35p)
            (author :full-affirmative s36t)
            (author :full-affirmative s36x)
            (s36t :full-affirmative s36e)
            (s36t :full-affirmative s36e2)
            (s36t :full-affirmative s36h)
            (author :full-affirmative s37t)
            (s37t :full-affirmative s37r)
            (s37t :full-affirmative s37l)
            (author :full-affirmative s38t)
            (author :full-affirmative s38x)
            (author :full-affirmative s39t)
            (author :full-affirmative s40t)
            (author :full-affirmative s40c)
            (author :full-affirmative s40s)
            (s40s :full-affirmative s40h1)
            (s40s :full-affirmative s40h2)
            (s40s :full-affirmative s40h3)
            (author :full-affirmative s40v))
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
            (s20p :same-entity s23p)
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
            (s38p :same-entity s40p)
            (s1o :same-entity s2o)
            (s2o :same-entity s11o)
            (s11o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s17o)
            (s17o :same-entity s20o)
            (s3o3 :same-entity s21o)
            (s3o :same-entity s5o)
            (s5o :same-entity s26o)
            (s5g :same-entity s27g)
            (s27g :same-entity s28g)
            (s28g :same-entity s29g)
            (s29g :same-entity s33g)
            (s33g :same-entity s36gg)
            (s5t :same-event s27t)
            (s5e :same-event s26t)
            (s5l :same-event s27l)
            (s27l :same-event s33h)))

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
            :mod (s1g / country
                :name (s1n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1p
        :ARG2 (s1h / 指挥
            :mod (s1y / 一级)
            :mod (s1gj / 国家))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1p
        :ARG2 (s1x / 军衔
            :mod (s1s / 少将
                :mod (s1l / 陆军)))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1p
        :ARG1 (s1u / and
            :op1 (s1u1 / university
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k / 考入-01
        :ARG0 s1p
        :ARG1 (s1m / armed-organization
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity
            :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2i / implicit-argument)
        :ARG1 (s2c / consecutive
            :op1 (s2t1 / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG2 (s2o / armed-organization
                        :name (s2n / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s2t2 / 指挥
                :ARG3-of s2h)
            :op3 (s2t3 / 队长
                :mod (s2y / 乐队)
                :ARG3-of s2h)
            :op4 (s2t4 / 团长
                :mod (s2f / 副)
                :ARG3-of s2h)
            :op5 (s2t5 / 团长
                :ARG3-of s2h))
        :temporal (s2d / date-interval
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2x / 现任-01
        :ARG0 s2i
        :ARG1 (s2z / 总监
            :mod (s2m / 音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG2 s2o))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i1 / identity-91
        :ARG1 (s3p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG2 (s3w / 委员
            :ARG3-of (s3h / have-org-role-91
                :ARG2 (s3o / political-organization
                    :name (s3n / name :op1 "全国" :op2 "政协")
                    :ord (s3od / ordinal-entity :value 11 :unit (s3u / 届))))
            :ord (s3od2 / ordinal-entity :value 12 :unit (s3u2 / 届)))
        :aspect state)
    :op2 (s3i2 / identity-91
        :ARG1 s3p
        :ARG2 (s3w2 / 委员
            :ARG3-of (s3h2 / have-org-role-91
                :ARG2 (s3o2 / organization
                    :name (s3n2 / name :op1 "全国" :op2 "文联"))))
        :aspect state)
    :op3 (s3i3 / identity-91
        :ARG1 s3p
        :ARG2 (s3w3 / 主席
            :ARG3-of (s3h3 / have-org-role-91
                :ARG2 (s3o3 / association
                    :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))))
        :aspect state)
    :op4 (s3i4 / identity-91
        :ARG1 s3p
        :ARG2 (s3w4 / 理事
            :ARG3-of (s3h4 / have-org-role-91
                :ARG2 (s3o4 / association
                    :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))))
        :aspect state)
    :op5 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3t / 政府)
            :mod (s3te / 特殊)
            :ARG1-of (s3f / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n5 / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG0 (s4p / individual-person
        :name (s4n / name :op1 "于海"))
    :reason (s4d / 担任-01
        :ARG0 s4p
        :ARG1 (s4z / 指挥
            :topic (s4y / 演奏-01
                :ARG1 (s4g / 国歌)
                :aspect performance)
            :place (s4h / 活动
                :mod (s4m / 重大)
                :mod (s4gj / 国家)
                :topic (s4q / 庆典)))
        :frequency (s4c / 多次)
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s5ti / 提案
            :topic (s5l / 立法-01
                :ARG1 (s5g / 国歌)
                :aspect process))
        :temporal (s5af / 后
            :op1 (s5d / 当选-01
                :ARG0 s5p
                :ARG1 (s5w / 委员
                    :ARG3-of (s5h / have-org-role-91
                        :ARG2 (s5o / political-organization
                            :name (s5n / name :op1 "全国" :op2 "政协"))))
                :temporal (s5dt / date-entity :year 2008)
                :aspect performance))
        :duration (s5q / temporal-quantity :quant 10 :unit (s5u / 年))
        :frequency (s5c / 连续)
        :place (s5pl / 上
            :op1 (s5m / 会议
                :mod (s5mo / political-organization
                    :name (s5n2 / name :op1 "全国" :op2 "政协"))))
        :aspect habitual)
    :op2 (s5b / 成为-01
        :ARG0 s5p
        :ARG1 (s5r / 人
            :ARG0-of (s5j / 建议-01
                :ARG1 (s5l2 / 立法-01
                    :ARG1 (s5g2 / 国歌)
                    :aspect process)
                :aspect process)
            :mod (s5z / 主要))
        :aspect performance))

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
        :temporal (s6cx / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 参加-01
        :ARG0 (s7p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s7x / 宣传队
            :mod (s7s / 学校))
        :temporal (s7t / 时
            :op1 (s7xx / and
                :op1 (s7y1 / 小学 :mod (s7m / 三))
                :op2 (s7y2 / 年级 :mod (s7m2 / 四))))
        :aspect performance)
    :op2 (s7z / 自学-01
        :ARG0 s7p
        :ARG1 (s7j / and
            :op1 (s7j1 / 竹笛)
            :op2 (s7j2 / 口琴)
            :op3 (s7j3 / 二胡)
            :op4 (s7j4 / 等)
            :example-of (s7q / 乐器 :mod (s7mz / 民族)))
        :mod (s7bing / 并)
        :aspect process)
    :op3 (s7y / 演奏-01
        :ARG0 s7p
        :ARG1 (s7g / and
            :op1 (s7g1 / 歌 :topic (s7yl / 语录))
            :op2 (s7g2 / 片段 :part-of (s7yb / 样板戏)))
        :instrument (s7i / 乐器 :quant (s7yi / 一些))
        :temporal (s7dk / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8w / 为主-01
        :ARG0 (s8x / and
            :op1 (s8x1 / 学习-01
                :ARG0 (s8p / individual-person
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s8y / 音乐)
                :aspect state)
            :op2 (s8x2 / 了解-02
                :ARG0 s8p
                :ARG1 s8y
                :aspect state))
        :ARG1 (s8m / 摸索-02
            :ARG0 s8p
            :aspect process)
        :temporal (s8yn / 幼年)
        :aspect state)
    :op2 (s8j / 尽显
        :ARG1 (s8t / 天赋
            :topic (s8y2 / 音乐)
            :possessor s8p)
        :temporal (s8zh / 之后)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9q / temporal-quantity :quant 13 :unit (s9u / 岁)))
        :ARG1 (s9ag / 年龄)
        :temporal (s9d / date-entity)
        :aspect performance)
    :op2 (s9b / 报名-01
        :ARG0 s9p
        :purpose (s9c / 参加-01
            :ARG0 s9p
            :ARG1 (s9g / 兵 :topic (s9gc / 工程))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10a / and
            :op1 (s10a1 / 体检-01
                :ARG0 (s10p / individual-person
                    :refer-person 3rd
                    :refer-number singular))
            :op2 (s10a2 / 政审))
        :mod (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 s10p
        :reason (s10r / 满-02
            :ARG0 s10p
            :ARG1 (s10y / 年龄 :mod (s10yq / 要求))
            :polarity -
            :aspect state)
        :polarity -
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11z / 招生-01
        :ARG0 (s11o / armed-organization
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11s / province
            :name (s11n2 / name :op1 "山东"))
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11g / 高密 :mod (s11zg / 整个))
        :ARG2 (s11m / 名额 :quant 8 :unit (s11u / 个))
        :mod (s11zy / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / 入选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "于海"))
        :reason (s12d / 导致-01
            :ARG0 (s12k / 咳嗽)
            :ARG1 (s12e / exist-91
                :ARG1 (s12f / 肺部)
                :ARG2 (s12g / 钙化点)
                :aspect state))
        :polarity -
        :aspect performance)
    :ARG2 (s12j / 接到-01
        :ARG0 s12p
        :ARG1 (s12t / 通知
            :ARG0-of (s12l / 让-02
                :ARG1 s12p
                :ARG2 (s12ti / 体检-01
                    :ARG0 s12p
                    :frequency (s12zc / 再次)
                    :aspect performance)))
        :temporal (s12h / 后
            :op1 (s12q / temporal-quantity :quant (s12sh / 几) :unit (s12u / 天)))
        :reason (s12v / 空缺-01
            :ARG1 (s12m / 名额 :quant 1 :unit (s12ug / 个))
            :place (s12lx / 临县)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 通过-03
        :ARG0 (s13p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s13c / 体检-01
            :ARG0 s13p)
        :manner (s13sh / 顺利)
        :temporal (s13hl / 后来)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13p
        :ARG1 (s13o / armed-organization
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :reason (s13f / 凭借-01
            :ARG0 s13p
            :ARG1 (s13x / and
                :op1 (s13x1 / 努力 :possessor s13p)
                :op2 (s13x2 / 天赋 :possessor s13p))
            :aspect state)
        :manner (s13cg / 成功)
        :mod (s13bing / 并)
        :aspect performance)
    :temporal (s13m / 满-02
        :ARG0 s13p
        :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
        :polarity -
        :aspect state))

# ::snt 14
# sentence level graph:
(s14s / 开始-01
    :ARG0 (s14p / individual-person
        :name (s14n / name :op1 "于海"))
    :ARG1 (s14x / 学习-01
        :ARG0 s14p
        :ARG1 (s14y / 音乐)
        :manner (s14z / 正式)
        :aspect process)
    :temporal (s14h / 之后
        :op1 (s14k / 考入-01
            :ARG0 s14p
            :ARG1 (s14o / armed-organization
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :mod (s14c / 才)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :ARG0 (s15p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s15y / 乐器 :mod (s15x / 西洋))
    :temporal (s15q / 之前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15h / 家乡)
            :aspect performance))
    :polarity -
    :aspect state)

# ::snt 16
# sentence level graph:
(s16f / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16c / 吹奏-01
        :ARG0 (s16p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s16d / 单簧管)
        :aspect performance)
    :ARG2 s16p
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
            :part-of (s17o / armed-organization
                :name (s17n / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17t / 时间
            :mod (s17z / 专业)
            :ARG0-of (s17bz / 不足-01
                :ARG2 (s17q / temporal-quantity :quant 1 :unit (s17u / 小时)))
            :frequency (s17my / 每天))
        :reason (s17c / 处于-01
            :ARG0 s17x
            :ARG1 (s17s / 时期 :mod (s17w / event :name (s17n2 / name :op1 "文化" :op2 "大革命")))
            :temporal (s17dn / 当年)
            :aspect state)
        :aspect state)
    :ARG2 (s17a / and
        :op1 (s17l / 利用-01
            :ARG0 (s17p / individual-person
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s17sj / 时间
                :ARG1-of (s17xx / 休息-01
                    :ARG0 (s17r / 人 :mod (s17bie / 别人))))
            :purpose (s17y / and
                :op1 (s17y1 / 练习-01
                    :ARG0 s17p
                    :ARG1 (s17d / 单簧管)
                    :manner (s17tt / 偷偷)
                    :aspect habitual)
                :op2 (s17y2 / and
                    :op1 (s17xi / 学习-01
                        :ARG0 s17p
                        :ARG1 (s17sc / 视唱练耳)
                        :aspect habitual)
                    :op2 (s17xl / 学习-01
                        :ARG0 s17p
                        :ARG1 (s17ml / 理论 :mod (s17yy / 音乐))
                        :aspect habitual)))
            :aspect habitual)))

# ::snt 18
# sentence level graph:
(s18y / 掌握-01
    :ARG0 (s18p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s18z / 要领
        :part-of (s18x / 乐器 :mod (s18w / 西洋)))
    :reason (s18f / 凭借-01
        :ARG0 s18p
        :ARG1 (s18a / and
            :op1 (s18q / 勤奋)
            :op2 (s18k / 悟性))
        :aspect state)
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19t / 脱颖而出-01
        :ARG0 (s19p / individual-person
            :name (s19n / name :op1 "于海"))
        :temporal (s19k / 考核
            :temporal (s19zh / 之后))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19p
        :ARG1 (s19s / 阶段
            :mod (s19x / 学习
                :mod (s19y / 院校))
            :mod (s19gz / and
                :op1 (s19z1 / 正规)
                :op2 (s19z2 / 紧张)))
        :temporal (s19zh2 / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20r / 任-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20c / consecutive
            :op1 (s20t1 / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG2 (s20o / armed-organization
                        :name (s20n2 / name :op1 "解放军" :op2 "军乐团"))))
            :op2 (s20t2 / 指挥 :ARG3-of s20h)
            :op3 (s20t3 / 队长 :mod (s20y / 乐队) :ARG3-of s20h)
            :op4 (s20t4 / 团长 :mod (s20f / 副) :ARG3-of s20h))
        :temporal (s20d / date-interval
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :aspect state)
    :op2 (s20x / 出任-01
        :ARG0 s20p
        :ARG1 (s20t5 / 团长
            :ARG3-of (s20h2 / have-org-role-91
                :ARG2 (s20o2 / armed-organization
                    :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect performance)
    :op3 (s20z / 不再-01
        :ARG0 s20p
        :ARG1 (s20d4 / 担任-01
            :ARG0 s20p
            :ARG1 s20t5
            :aspect state)
        :temporal (s20zj / 截至
            :op1 (s20d5 / date-entity :year 2010 :month 7))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21z / 自办-01
        :ARG0 (s21i / implicit-argument)
        :ARG1 (s21x / association
            :name (s21n / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21i
        :ARG2 (s21w / 主席
            :mod (s21s / 首任)
            :ARG3-of (s21h / have-org-role-91
                :ARG2 s21x))
        :mod (s21b / 并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22j / 举办-01
    :ARG0 (s22i / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23f / 放到-01
        :ARG0 (s23p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s23j / 精力 :quant (s23q / 更多) :possessor s23p)
        :ARG2 (s23t / and
            :op1 (s23t1 / 推广-01)
            :op2 (s23t2 / 普及-01 :ARG1 (s23g / 管乐)))
        :temporal (s23h / 后
            :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23b / 举办-01
        :ARG0 s23p
        :ARG1 (s23jz / 讲座 :topic (s23pj / 普及 :mod (s23yy / 音乐)))
        :place (s23gx / 高校 :mod (s23gd / 各大))
        :temporal (s23xh / 先后)
        :aspect performance)
    :op3 (s23y / 演出-01
        :ARG0 s23p
        :place (s23l / and
            :op1 (s23l1 / 部队)
            :op2 (s23l2 / 学校)
            :op3 (s23l3 / 机关)
            :op4 (s23l4 / 厂矿)
            :place (s23qg / 各地 :mod (s23qq / 全国)))
        :manner (s23dd / 带队-01 :ARG0 s23p)
        :frequency (s23jc / 经常)
        :aspect habitual)
    :op4 (s23s / 受到-02
        :ARG0 s23p
        :ARG2 (s23hy / 欢迎 :mod (s23rl / 热烈))
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24d / 担任-01
        :ARG0 (s24p / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s24e / and
            :op1 (s24e1 / 执委
                :mod (s24pg / 评审)
                :mod (s24zl / 资格)
                :part-of (s24xl / 系列 :mod (s24jf / 解放军) :topic (s24ys / 艺术) :mod (s24zy / 专业 :mod (s24yy / 音乐))))
            :op2 (s24e2 / 主任 :mod (s24f / 副)))
        :aspect state)
    :op2 (s24d2 / 担任-01
        :ARG0 s24p
        :ARG1 (s24pw / 评委
            :part-of (s24bs / 比赛 :mod (s24xm / 许多) :mod (s24qg / 全国性) :topic (s24yy2 / 音乐)))
        :aspect state)
    :op3 (s24d3 / 担任-01
        :ARG0 s24p
        :ARG1 (s24pw2 / 评委
            :part-of (s24db / 大赛 :mod (s24gj / 国际) :topic (s24gl / 管乐)))
        :place (s24gw / 国外)
        :frequency (s24dc / 多次)
        :aspect performance)
    :op4 (s24p2 / 聘为-01
        :ARG0 (s24jy / government-organization
            :name (s24n / name :op1 "教育部"))
        :ARG1 s24p
        :ARG2 (s24cw / 常委
            :ARG3-of (s24h / have-org-role-91
                :ARG2 (s24o / government-organization
                    :name (s24n2 / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))))
        :temporal (s24dt / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i / identity-91
        :ARG1 (s25p / individual-person
            :name (s25n / name :op1 "于海"))
        :ARG2 (s25j / 教授
            :mod (s25jz / 兼职)
            :ARG3-of (s25h / have-org-role-91
                :ARG2 (s25u / and
                    :op1 (s25u1 / university :name (s25n1 / name :op1 "北京" :op2 "大学"))
                    :op2 (s25u2 / university :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                    :op3 (s25u3 / university :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                    :op4 (s25u4 / 等)
                    :quant (s25q / 十余)
                    :unit (s25us / 所))))
        :aspect state)
    :op2 (s25c / 策划-01
        :ARG0 s25p
        :ARG1 (s25hd / 活动
            :mod (s25dx / 大型)
            :ARG1-of (s25in / include-91
                :ARG2 (s25l / and
                    :op1 (s25f1 / festival :name (s25n4 / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                    :op2 (s25f2 / festival :name (s25n5 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                    :op3 (s25f3 / 夏令营 :name (s25n6 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营")))))
        :aspect performance)
    :op3 (s25d / 担任-01
        :ARG0 s25p
        :ARG1 (s25zj / 总监 :mod (s25ys / 艺术))
        :mod (s25b / 并)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26d / 当选-01
        :ARG0 (s26p / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :ARG3-of (s26h / have-org-role-91
                :ARG2 (s26o / political-organization
                    :name (s26n2 / name :op1 "全国" :op2 "政协")
                    :ord (s26od / ordinal-entity :value 11 :unit (s26u / 届))))))
        :temporal (s26dt / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26p
        :ARG1 (s26zj / 政界)
        :purpose (s26cz / 参政-01 :ARG0 s26p :aspect process)
        :aspect performance)
    :op3 (s26l / 连任-01
        :ARG0 s26p
        :temporal (s26dt2 / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s27ti / 提案
        :topic (s27l / 立法-01
            :ARG1 (s27g / 国歌)
            :aspect process))
    :temporal (s27af / 后
        :op1 (s27d / 当选-01
            :ARG0 s27p
            :ARG1 (s27w / 委员
                :ARG3-of (s27h / have-org-role-91
                    :ARG2 (s27o / political-organization
                        :name (s27n / name :op1 "全国" :op2 "政协"))))
            :temporal (s27dt / date-entity :year 2008)
            :aspect performance))
    :duration (s27q / temporal-quantity :quant 10 :unit (s27u / 年))
    :frequency (s27c / 连续)
    :place (s27pl / 上
        :op1 (s27m / 会议
            :mod (s27mo / political-organization
                :name (s27n2 / name :op1 "全国" :op2 "政协"))))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28b / 表示-01
    :ARG0 (s28p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG1 (s28lx / 乱象 :quant (s28yx / 一些)
            :example (s28e / and
                :op1 (s28e1 / 改变-01
                    :ARG1 (s28sd / and
                        :op1 (s28s1 / 速度 :possessor (s28g2 / 国歌))
                        :op2 (s28s2 / 情绪 :possessor s28g2))
                    :manner (s28sy / 随意)
                    :aspect performance)
                :op2 (s28e2 / and
                    :op1 (s28x1 / 嬉笑-01)
                    :op2 (s28x2 / 打闹-01)
                    :temporal (s28sh / 演唱-01 :ARG1 s28g2))
                :op3 (s28e3 / 播放-01
                    :ARG1 s28g2
                    :place (s28hs / 活动
                        :mod (s28hz / 婚丧)
                        :topic (s28sy2 / 商业)))))
        :ARG2 (s28sy3 / 使用-01 :ARG1 (s28g / 国歌))
        :temporal (s28jn / 近年来)
        :aspect performance)
    :place (s28hu / 上 :op1 (s28hh / 会))
    :aspect state)

# ::snt 29
# sentence level graph:
(s29e / exist-91
    :ARG2 (s29x / 行为
        :ARG0-of (s29z / 作出-01
            :ARG0 (s29r / 人 :quant (s29yx / 一些))
            :ARG1 (s29b / or
                :op1 (s29b1 / 尊重 :polarity -)
                :op2 (s29b2 / 亵渎)
                :op3 (s29b3 / 侮辱))
            :ARG2 (s29g / 国歌)
            :aspect performance)
        :example (s29ex / and
            :op1 (s29q / 篡改-01
                :ARG0 (s29r2 / 人 :quant (s29yx2 / 一些))
                :ARG1 s29g
                :ARG2 (s29g1 / 歌 :topic (s29en / 二奶))
                :aspect performance)
            :op2 (s29g2 / 歌 :topic (s29cg / 炒股))
            :op3 (s29dg / 等)))
    :mod (s29h / 还有)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30j / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30b / 变动 :quant (s30jc / 几次))
        :place (s30ls / 历史)
        :aspect performance)
    :op2 (s30t / have-mod-91
        :ARG1 (s30v / 版本 :mod (s30lp / 乐谱))
        :ARG2 (s30ty / 统一)
        :polarity -
        :aspect state)
    :op3 (s30m / 统一-01
        :ARG1 (s30bz / 标准
            :topic (s30fm / and
                :op1 (s30f1 / 速度 :mod (s30cz / 唱奏))
                :op2 (s30f2 / 力度)
                :op3 (s30f3 / 等)))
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
                :ARG0 (s31y / 音乐家
                    :mod (s31lao / 老)
                    :age (s31ag / 多 :op1 70))
                :ARG1 (s31e / 有-01
                    :ARG0 (s31b / 版本
                        :mod (s31qp / 国歌曲谱)
                        :ARG1-of (s31yy / 引用-01 :place (s31bd / 报道 :mod (s31mt / 媒体))))
                    :ARG1 (s31er / 错误 :quant (s31jz / 几十) :unit (s31ch / 处))
                    :aspect state)
                :aspect performance))
        :temporal (s31t / 时
            :op1 (s31ti / 提交-01
                :ARG1 (s31ca / 草案 :mod (s31gf / law :name (s31n2 / name :op1 "国歌法")))
                :ARG2 (s31o / government-organization
                    :name (s31n3 / name :op1 "全国" :op2 "人大" :op3 "常委会"))
                :aspect performance))
        :aspect performance)
    :op2 (s31b2 / 表示-01
        :ARG0 s31p
        :ARG1 (s31xz / 不应该-01
            :ARG1 (s31xx / 现象 :mod (s31zx / 这些))
            :mod (s31tai / 太))
        :mod (s31bing / 并)
        :aspect state)
    :temporal (s31d / date-entity :year 2017 :month 6))

# ::snt 32
# sentence level graph:
(s32b / 表示-01
    :ARG0 (s32p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s32c / exist-91
        :ARG2 (s32w / 问题)
        :ARG1 (s32y / 意识
            :topic (s32jy / 教育)
            :possessor (s32g / 国歌))
        :temporal (s32dsh / 当时))
    :temporal (s32f / 发表-01
        :ARG0 s32p
        :ARG1 (s32wz / 文章)
        :place (s32z / newspaper
            :name (s32n / name :op1 "中国" :op2 "艺术" :op3 "报"))
        :aspect performance)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33r / 认为-02
        :ARG0 (s33p / individual-person
            :name (s33n / name :op1 "于海"))
        :ARG1 (s33b / and
            :op1 (s33i1 / identity-91
                :ARG1 (s33g / 国歌)
                :ARG2 (s33s1 / 声音 :mod (s33d / 第一) :possessor (s33gj / 国家))
                :aspect state)
            :op2 (s33i2 / identity-91
                :ARG1 s33g
                :ARG2 (s33bz / 标志 :topic (s33sy / 声音 :possessor s33gj))
                :aspect state))
        :aspect state)
    :op2 (s33l / 受到-01
        :ARG0 s33g
        :ARG1 (s33bh / 保护-01 :ARG0 (s33fl / 法律) :ARG1 s33g)
        :aspect state)
    :op3 (s33x / 必须-01
        :ARG0 (s33lf / 立法-01
            :ARG1 (s33bg / 保护-01 :ARG1 s33g)
            :aspect process)
        :reason-of s33l
        :aspect state))

# ::snt 34
# sentence level graph:
(s34x / 希望-01
    :ARG0 (s34p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s34f / 反映-01
        :ARG0 (s34l / 立法-01 :aspect process)
        :ARG1 (s34s / and
            :op1 (s34s1 / 精神 :mod (s34mz / 民族))
            :op2 (s34s2 / 情结 :topic (s34ag / 爱国主义))
            :op3 (s34s3 / 故事 :topic (s34zg / country :name (s34n / name :op1 "中国")))
            :ARG1-of (s34sh / 渗透-01 :place (s34g / 国歌)))
        :aspect process)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35b / 表决-01
    :ARG0 (s35h / 会议
        :ord (s35o / ordinal-entity :value 3 :unit (s35u / 次))
        :mod (s35qt / 全体)
        :part-of (s35h2 / 会议
            :ord (s35o2 / ordinal-entity :value 29 :unit (s35u2 / 次))
            :part-of (s35w / government-organization
                :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")
                :ord (s35o3 / ordinal-entity :value 12 :unit (s35u3 / 届)))))
    :ARG1 (s35t / 通过-01
        :ARG1 (s35l / law
            :name (s35n2 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法")))
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36p / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36g / 感慨
        :ARG1-of (s36q / identity-91
            :ARG2 (s36a / and
                :op1 (s36e1 / exist-91
                    :ARG1 (s36gg / 国歌)
                    :ARG2 (s36gs / 故事 :topic (s36zg / country :name (s36n2 / name :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36gg
                    :ARG2 (s36jsh / 精神 :mod (s36mz / 民族))
                    :aspect state)
                :op3 (s36hc / 喝彩-01
                    :ARG0 s36p
                    :ARG1 (s36l / 立法-01 :ARG1 s36gg :temporal (s36zy / 终于) :aspect process)
                    :aspect performance))))
    :temporal (s36h / 后
        :op1 (s36xb / 宣布-01
            :ARG1 (s36tg / 通过-01)
            :aspect performance))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37h / 呼吁-01
    :ARG0 (s37p / individual-person
        :name (s37n / name :op1 "于海"))
    :ARG2 (s37r / 让-02
        :ARG1 (s37c / 孩子 :quant (s37g / 更多))
        :ARG2 (s37x / 喜欢-01
            :ARG0 s37c
            :ARG1 (s37y / 艺术 :mod (s37gl / 管乐))
            :aspect state))
    :place (s37hu / 上 :op1 (s37hh / 会))
    :mod (s37ye / 曾)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38h / 评为-01
        :ARG1 (s38p / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG2 (s38aw / award
            :name (s38n2 / name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年")
            :ord (s38o / ordinal-entity :value 4 :unit (s38u / 届)))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38p2 / 评选-01
        :ARG0 (s38z / newspaper
            :name (s38n3 / name :op1 "音乐" :op2 "周报"))
        :ARG1 s38p
        :ARG2 (s38r / 人物
            :mod (s38nd / 年度)
            :topic (s38yy / 音乐 :mod (s38zg / country :name (s38n4 / name :op1 "中国")))
            :temporal (s38d2 / date-entity :year 2009))
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39s / 授予-01
    :ARG0 (s39z / government-organization
        :name (s39n / name :op1 "解放军" :op2 "总" :op3 "政治部"))
    :ARG1 (s39aw / award
        :name (s39n2 / name :op1 "德艺双馨" :op2 "的" :op3 "名师" :op4 "名家"))
    :ARG2 (s39p / individual-person
        :refer-person 3rd
        :refer-number singular)
    :temporal (s39d / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40p / 评价-02
        :ARG0 (s40b / newspaper
            :name (s40n / name :op1 "解放军报")
            :ARG1-of (s40cb / 出版-01
                :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40r / 称-02
            :ARG0 s40b
            :ARG1 (s40z / and
                :op1 (s40z1 / have-mod-91
                    :ARG1 (s40dz / 动作 :mod (s40zh / 指挥))
                    :ARG2 (s40pu / and
                        :op1 (s40pu1 / 朴实大方)
                        :op2 (s40pu2 / 严谨 :degree (s40sd / 适度))
                        :op3 (s40pu3 / 柔中有刚)
                        :op4 (s40pu4 / 刚中有柔))
                    :aspect state)
                :op2 (s40z2 / 闪烁-01
                    :ARG0 (s40sx / and
                        :op1 (s40sx1 / 点)
                        :op2 (s40sx2 / 线)
                        :part-of (s40zb / 指挥棒
                            :possessor (s40y / individual-person
                                :refer-person 3rd
                                :refer-number singular)))
                    :ARG1 (s40hl / and
                        :op1 (s40hl1 / 活力 :mod (s40sm / 生命))
                        :op2 (s40hl2 / 光彩))
                    :aspect state))
            :aspect state)
        :ARG2 (s40yu / person
            :name (s40nn / name :op1 "于海"))
        :instrument (s40t / 题
            :ARG0-of (s40w / 为-01
                :ARG1 (s40tt / 《军中第一青年指挥》)))
        :mod (s40ce / 曾)
        :aspect performance)
    :op2 (s40yw / 誉为-01
        :ARG0 (s40yp / 界 :topic (s40yl / 乐评))
        :ARG1 s40yu
        :ARG2 (s40jz / 指挥家
            :mod (s40jl / 军旅)
            :ARG0-of (s40j / 具-01
                :ARG1 (s40rq / and
                    :op1 (s40rq1 / 人气)
                    :op2 (s40rq2 / 影响力))
                :degree (s40zui / 最)
                :aspect state)
            :place (s40gn / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k)
               (document-creation-time :before s2r)
               (s2r :overlap s2d)
               (document-creation-time :overlap s2x)
               (document-creation-time :before s3e)
               (document-creation-time :before s4k)
               (s4k :overlap s4d)
               (document-creation-time :before s5t)
               (s5t :after s5d)
               (s5t :overlap s5b)
               (document-creation-time :before s6b)
               (s6b :before s6g)
               (s6g :overlap s6x)
               (document-creation-time :before s7c)
               (s7c :overlap s7z)
               (s7c :overlap s7y)
               (document-creation-time :before s8w)
               (s8w :before s8j)
               (document-creation-time :before s9x)
               (s9x :before s9b)
               (s9b :before s9c)
               (document-creation-time :before s10l)
               (s10l :after s10t)
               (document-creation-time :before s11z)
               (s11z :overlap s11e)
               (document-creation-time :before s12r)
               (s12r :before s12j)
               (s12j :before s12ti)
               (document-creation-time :before s13t)
               (s13t :before s13k)
               (document-creation-time :before s14s)
               (s14s :after s14k)
               (document-creation-time :before s15j)
               (s15j :before s15l)
               (document-creation-time :before s16f)
               (s16f :after s16j)
               (s16f :before s16c)
               (document-creation-time :before s17e)
               (s17e :overlap s17l)
               (s17l :overlap s17y1)
               (document-creation-time :before s18y)
               (s18y :after s18f)
               (document-creation-time :before s19t)
               (s19t :before s19j)
               (document-creation-time :before s20r)
               (s20r :before s20x)
               (s20x :before s20z)
               (document-creation-time :before s21z)
               (s21z :before s21t)
               (document-creation-time :before s22j)
               (s21z :before s22j)
               (document-creation-time :before s23f)
               (s23f :overlap s23b)
               (s23f :overlap s23y)
               (s23f :overlap s23s)
               (document-creation-time :before s24d)
               (s24d :overlap s24d2)
               (s24d :overlap s24d3)
               (s24d :overlap s24p2)
               (document-creation-time :before s25i)
               (s25i :overlap s25c)
               (s25i :overlap s25d)
               (document-creation-time :before s26d)
               (s26d :before s26j)
               (s26j :before s26l)
               (document-creation-time :before s27t)
               (s27t :after s27d)
               (document-creation-time :before s28b)
               (s28b :overlap s28c)
               (document-creation-time :before s29e)
               (document-creation-time :before s30j)
               (s30j :overlap s30t)
               (document-creation-time :before s31k)
               (s31k :overlap s31ti)
               (s31k :overlap s31b2)
               (s31k :after s31f)
               (document-creation-time :before s32b)
               (s32b :overlap s32f)
               (document-creation-time :before s33r)
               (s33r :overlap s33l)
               (document-creation-time :before s34x)
               (document-creation-time :before s35b)
               (document-creation-time :before s36x)
               (s36x :after s36xb)
               (s36x :overlap s36hc)
               (document-creation-time :before s37h)
               (document-creation-time :before s38h)
               (s38h :overlap s38p2)
               (document-creation-time :before s39s)
               (document-creation-time :before s40p)
               (s40p :overlap s40r)
               (s40p :overlap s40yw))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s2r)
            (author :full-affirmative s2x)
            (author :full-affirmative s3i1)
            (author :full-affirmative s3i2)
            (author :full-affirmative s3i3)
            (author :full-affirmative s3i4)
            (author :full-affirmative s3e)
            (author :full-affirmative s3f)
            (author :full-affirmative s4k)
            (author :full-affirmative s4d)
            (author :full-affirmative s4y)
            (author :full-affirmative s5t)
            (author :full-affirmative s5d)
            (author :full-affirmative s5b)
            (author :full-affirmative s5l)
            (author :full-affirmative s5j)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7z)
            (author :neutral-affirmative s7y)
            (author :full-affirmative s8w)
            (author :full-affirmative s8x1)
            (author :full-affirmative s8x2)
            (author :full-affirmative s8m)
            (author :full-affirmative s9x)
            (author :full-affirmative s9b)
            (author :full-affirmative s9c)
            (author :full-affirmative s10t)
            (author :full-affirmative s10a1)
            (author :full-negative s10l)
            (author :full-negative s10r)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-negative s12r)
            (author :full-affirmative s12d)
            (author :full-affirmative s12e)
            (author :full-affirmative s12j)
            (author :full-affirmative s12v)
            (author :full-affirmative s12ti)
            (author :full-affirmative s13t)
            (author :full-affirmative s13c)
            (author :full-affirmative s13k)
            (author :full-affirmative s13f)
            (author :full-negative s13m)
            (author :full-affirmative s14s)
            (author :full-affirmative s14x)
            (author :full-affirmative s14k)
            (author :full-negative s15j)
            (author :full-affirmative s15l)
            (author :full-affirmative s16f)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17e)
            (author :full-affirmative s17c)
            (author :full-affirmative s17l)
            (author :full-affirmative s17xx)
            (author :full-affirmative s17y1)
            (author :full-affirmative s17xi)
            (author :full-affirmative s17xl)
            (author :full-affirmative s18y)
            (author :full-affirmative s18f)
            (author :full-affirmative s19t)
            (author :full-affirmative s19j)
            (author :full-affirmative s20r)
            (author :full-affirmative s20x)
            (author :full-negative s20z)
            (author :full-affirmative s20d4)
            (author :full-affirmative s21z)
            (author :full-affirmative s21t)
            (author :full-affirmative s22j)
            (author :full-affirmative s23f)
            (author :full-affirmative s23t1)
            (author :full-affirmative s23t2)
            (author :full-affirmative s23b)
            (author :full-affirmative s23y)
            (author :full-affirmative s23s)
            (author :full-affirmative s24d)
            (author :full-affirmative s24d2)
            (author :full-affirmative s24d3)
            (author :full-affirmative s24p2)
            (author :full-affirmative s25i)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s26d)
            (author :full-affirmative s26j)
            (author :full-affirmative s26cz)
            (author :full-affirmative s26l)
            (author :full-affirmative s27t)
            (author :full-affirmative s27d)
            (author :full-affirmative s27l)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28e1)
            (author :full-affirmative s28x1)
            (author :full-affirmative s28x2)
            (author :full-affirmative s28sh)
            (author :full-affirmative s28e3)
            (author :full-affirmative s28y)
            (author :full-affirmative s28g)
            (author :full-affirmative s29e)
            (author :full-affirmative s29z)
            (author :full-affirmative s29q)
            (author :full-affirmative s30j)
            (author :full-negative s30t)
            (author :full-negative s30m)
            (author :full-affirmative s31k)
            (author :full-affirmative s31f)
            (author :full-affirmative s31e)
            (author :full-affirmative s31ti)
            (author :full-affirmative s31yy)
            (author :full-affirmative s31b2)
            (author :full-affirmative s31xz)
            (author :full-affirmative s32b)
            (author :full-affirmative s32c)
            (author :full-affirmative s32f)
            (author :full-affirmative s33r)
            (author :full-affirmative s33i1)
            (author :full-affirmative s33i2)
            (author :full-affirmative s33l)
            (author :full-affirmative s33x)
            (author :full-affirmative s33bh)
            (author :full-affirmative s33lf)
            (author :full-affirmative s34x)
            (author :full-affirmative s34f)
            (author :full-affirmative s34sh)
            (author :full-affirmative s34l)
            (author :full-affirmative s35b)
            (author :full-affirmative s35t)
            (author :full-affirmative s36x)
            (author :full-affirmative s36xb)
            (author :full-affirmative s36tg)
            (author :full-affirmative s36e1)
            (author :full-affirmative s36e2)
            (author :full-affirmative s36hc)
            (author :full-affirmative s36l)
            (author :full-affirmative s37h)
            (author :full-affirmative s37r)
            (author :full-affirmative s37x)
            (author :full-affirmative s38h)
            (author :full-affirmative s38p2)
            (author :full-affirmative s39s)
            (author :full-affirmative s40p)
            (author :full-affirmative s40r)
            (author :full-affirmative s40z1)
            (author :full-affirmative s40z2)
            (author :full-affirmative s40cb)
            (author :full-affirmative s40yw)
            (author :full-affirmative s40j))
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
            (s20p :same-entity s23p)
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
            (s38p :same-entity s40yu)
            (s1m :same-entity s2o)
            (s2o :same-entity s11o)
            (s11o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s17o)
            (s17o :same-entity s20o)
            (s5g :same-entity s27g)
            (s27g :same-entity s28g)
            (s28g :same-entity s29g)
            (s29g :same-entity s30g)
            (s30g :same-entity s33g)
            (s33g :same-entity s34g)
            (s34g :same-entity s36gg)
            (s5ti :same-entity s27ti)
            (s5t :same-event s27t)
            (s5d :same-event s27d)
            (s5d :same-event s26d)
            (s5l :same-event s27l)
            (s27l :same-event s33lf)
            (s5o :same-entity s26o)
            (s26o :same-entity s27o)
            (s5o :same-entity s3o)
            (s20t5 :same-entity s20t5)))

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
  the gold has, you do not: name :op1 "日照"; city :place province; province; province :name name; have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将 ... (8 more)
  you have, the gold does not: name :op2 "日照"; 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; and :op1 school; school; school :name name; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :duration 间; 间; 间 :op1 date-entity; 间 :op2 date-entity
  you have, the gold does not: 任-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: political-organization :ord and; and; and :op1 ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 11; and :op2 ordinal-entity; ordinal-entity; ordinal-entity :unit 届; 届; ordinal-entity :value 12; have-org-role-91 :ARG2 organization; organization ... (4 more)
  you have, the gold does not: have-org-role-91 :ARG2 association; association; association :name name; have-org-role-91 :ARG2 association; association; association :name name
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :mod 演奏-01; 演奏-01 :aspect performance; 庆典 :mod 重大; 庆典 :mod 国家
  you have, the gold does not: 知名-01 :reason 担任-01; 指挥 :topic 演奏-01; 活动 :mod 重大; 活动 :mod 国家
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG2 government-organization; government-organization ... (13 more)
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 立法-01 :ARG1 国歌; 会议 :mod 全国政协; 全国政协; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; and :op2 成为-01; 建议-01 :aspect process; 成为-01 :aspect state
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: name :op1 "日照"; city :place province; province; province :name name; 成长-01 :ARG0 出生-01; name; 成长-01 :aspect performance
  you have, the gold does not: name :op2 "日照"; 成长-01 :ARG0 individual-person; 成长-01 :aspect process
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; between :op2 年级; 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor ... (15 more)
  you have, the gold does not: 宣传队 :mod 学校; 参加-01 :temporal and; and :op1 三; 三; and :op2 四年级; 四年级; and :mod 小学; 参加-01 :aspect performance; and :op2 自学-01; 自学-01 :mod 并; 并; 自学-01 :aspect activity; and; and :op1 语录歌 ... (4 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; individual-person :mod 幼年; 学习-01 :aspect performance; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 摸索-02 :aspect performance; consecutive :op2 尽显-00; 音乐
  you have, the gold does not: and :op1 为主-01; and; 学习-01 :aspect activity; 了解-02 :ARG1 音乐; 了解-02 :aspect activity; 摸索-02 :aspect activity; 为主-01 :temporal 幼年; and :op2 尽显-00
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: 虚报-01 :temporal 底; 报名-01 :ARG0 s9i2; s9i2; 参加-01 :aspect performance
  you have, the gold does not: 虚报-01 :temporal date-entity; date-entity :year 底; date-entity; 报名-01 :ARG0 individual-person
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; 通过-03 :ARG1 and; and :op1 体检; 体检; 录取-01 :reason 满-02; 满-02 :ARG1 要求; 满-02 :aspect state
  you have, the gold does not: 通过-03 :ARG0 and; and :op1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 录取-01 :reason 要求; 要求 :mod 年龄
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; exist-91 :mod 只
  you have, the gold does not: and :op1 招生-01; 招生-01 :goal province; 招生-01 :temporal date-entity; 名额 :mod 只
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 体检-01 :ARG1 individual-person; have-reason-91 :ARG2 空缺-01; but-01 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 入选-01; have-reason-91 :ARG2 exist-91; exist-91; exist-91 :ARG0 肺部; exist-91 :ARG1 钙化点; exist-91 :reason 咳嗽-01 ... (5 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :reason 导致-01; 导致-01; 导致-01 :ARG0 咳嗽; 咳嗽; 导致-01 :ARG1 have-91; have-91; have-91 :ARG1 肺部; have-91 :ARG2 钙化点; have-91 :aspect state; 导致-01 :aspect state; but-91 :ARG2 接到-01; 体检-01 :ARG0 individual-person ... (6 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: 满-02 :aspect state; 通过-03 :ARG1 体检; 体检; 通过-03 :manner 顺利; 考入-01 :mod 成功; 凭借-01 :ARG0 individual-person
  you have, the gold does not: 通过-03 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 通过-03 :mod 顺利; 考入-01 :mod 并; 并; 考入-01 :manner 成功
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 学习-01 :aspect process; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :manner 正式; 正式; 学习-01 :aspect activity; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 individual-person; 接触-01 :ARG1 乐器; 接触-01 :polarity -; 接触-01 :temporal 之前; 接触-01 :aspect state
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual; 进入-01 :ARG1 军乐团; 军乐团
  you have, the gold does not: 分配-01 :ARG1 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 individual-person; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect activity; 进入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "军乐团"
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity; 到-01 :aspect state ... (19 more)
  you have, the gold does not: but-91 :ARG1 have-91; have-91 :ARG1 学员; armed-organization :part 学员; have-91 :ARG2 时间; 时间 :mod 学习; 学习; 学习 :mod 专业; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; have-91 :mod 只; 只; have-91 :reason have-place-91; have-place-91 ... (18 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 掌握-01 :aspect state; 凭借-01 :ARG0 individual-person; 凭借-01 :aspect performance
  you have, the gold does not: have-91 :ARG1 individual-person; have-91 :ARG2 掌握-01; 掌握-01 :aspect performance; 凭借-01 :aspect state
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 脱颖而出-01 :ARG1 考核; 学习-01 :duration 阶段; 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :place 院校; 学习-01 :aspect process; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: 脱颖而出-01 :temporal 考核; 阶段 :mod 学习; 学习; 学习 :mod 院校; 阶段 :mod and; and; and :op1 正规; and :op2 紧张
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive :op1 任-01; 任-01 :ARG1 and; and :op1 演奏员; and :op2 指挥; and :op3 队长; have-org-role-91 :ARG2 乐队; and :op4 团长; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; 先后; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity ... (8 more)
  you have, the gold does not: and :op1 任-01; 任-01 :ARG1 consecutive; consecutive :op1 演奏员; consecutive :op2 指挥; consecutive :op3 队长; 队长 :mod 乐队; consecutive :op4 团长; 任-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity; and :op2 出任-01; have-org-role-91 :ARG3 团长; 出任-01 :aspect performance ... (6 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; consecutive :op2 推举-01; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-01; and :op2 推举-01; have-org-role-91 :ARG3 主席; have-org-role-91; have-org-role-91 :ARG2 association; 推举-01 :mod 并; 并
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: 精力 :quant 精力; 精力; 推广-01 :aspect performance; 普及-01 :aspect performance; 普及-01 :cause 讲座; 普及-01; 普及-01 :ARG0 individual-person; 普及-01 :ARG1 音乐; 普及-01 :aspect performance; 带队-01 :aspect performance; 演出-01 :aspect performance; 受到-02 :ARG0 演出-01; 部队 :mod 各地; 各地 :part 全国 ... (4 more)
  you have, the gold does not: 精力 :quant 更多; 更多; 放到-01 :temporal 后; 讲座 :mod 普及; 普及; 普及 :topic 音乐; and :mod 各地; 各地 :mod 全国; 演出-01 :aspect activity; 带队-01 :aspect habitual; and :op4 受到-02; 受到-02 :ARG0 individual-person
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: have-org-role-91 :ARG3 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军"; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审"; have-org-role-91 :ARG3 主任; 评委 :place 比赛 ... (23 more)
  you have, the gold does not: 执委 :mod 评审; 评审; 评审 :mod 资格; 资格; 系列 :part 评审; 系列; 系列 :mod 解放军艺术; 解放军艺术; 系列 :topic 音乐; 音乐 :mod 专业; 专业; 担任-01 :aspect state; 比赛 :part 评委; 音乐 ... (20 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: 教授 :place 大学; 大学; 大学 :unit 所; 大学 :example and; and :op1 school; and :op2 school; school; school :name name; school; school :name name; 大学 :quant 十余; and :op3 festival; festival; festival :name name ... (1 more)
  you have, the gold does not: have-org-role-91 :ARG3 教授; have-org-role-91; have-org-role-91 :ARG2 and; and :op1 university; university; university :name name; and :op2 university; university; university :name name; and :quant 十余; and :unit 所; and :op3 event; event; event :name name ... (2 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive :op1 当选-01; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 政协 :mod 全国; 全国; consecutive :op2 进入-01; 进入-01 :temporal 从此; 从此; 进入-01 :purpose 参政-01; consecutive :op3 连任-01; 连任-01 :aspect state
  you have, the gold does not: and; and :op1 当选-01; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; political-organization :ord ordinal-entity; and :op2 consecutive; consecutive :op1 进入-01; consecutive :op2 参政-01; and :op3 连任-01; 连任-01 :ARG1 委员 ... (3 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 立法-01 :aspect process; 提案-01 :aspect performance; 提出-01 :mod 连续; 连续; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国; 全国; 提出-01 :aspect performance
  you have, the gold does not: 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 立法-01 :ARG1 国歌; 提出-01 :place 会议; 会议; 会议 :mod 全国政协; 全国政协; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协" ... (1 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 出现-01 :ARG0 使用-01; 使用-01 :aspect performance; 速度 :mod 国歌; 情绪 :mod 国歌; 嬉笑-00 :aspect performance; 打闹-00 :aspect performance; 演唱-01 :aspect performance; 播放-01 :aspect performance; 播放-01 :place or; or; or :op1 婚丧; or :op2 活动; 活动 :topic 商业; 出现-01 :aspect state ... (1 more)
  you have, the gold does not: 乱象 :topic 使用-01; 速度 :possessor 国歌; 情绪 :possessor 国歌; 播放-01 :place 活动; 活动 :mod 婚丧; 活动 :mod 商业; 出现-01 :aspect performance; 表示-01 :aspect state
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 侮辱 :mod 甚至; 甚至; 行为 :example 篡改-01; 篡改-01 :end-state have-example-91; have-example-91; have-example-91 :ARG2 and; 作出-01 :affectee 国歌
  you have, the gold does not: 作出-01 :ARG2 国歌; 作出-01 :example 篡改-01; 篡改-01 :ARG2 and
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 经历-01 :place 历史; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; 方面 :example and; 力度 :mod 唱奏
  you have, the gold does not: 经历-01 :temporal 历史; have-mod-91 :ARG1 版本; have-mod-91 :ARG2 统一; 方面 :mod and
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: identity-91 :ARG1 发现-01; 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 版本; 引用-01 :ARG0 报道-01; 报道-01; 报道-01 :ARG0 媒体; 报道-01 :aspect performance; 引用-01 :aspect performance; 曲谱 :part 国歌; 版本 :unit 个; 个; 版本 :quant 1; exist-91 :ARG2 错误 ... (9 more)
  you have, the gold does not: identity-91 :ARG2 发现-01; 发现-01 :ARG1 have-91; have-91; have-91 :ARG1 版本; 曲谱 :mod 国歌; 引用-01 :place 报道; 报道; 报道 :mod 媒体; have-91 :ARG2 错误; 发现-01 :aspect performance; 提交-01 :purpose 初审; 初审; 看到-01 :aspect performance; have-mod-91 :ARG1 现象 ... (6 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 存在-01 :aspect state
  you have, the gold does not: and; and :op1 发表-01; and :op2 表示-01; 表示-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 意识; 意识 :topic 国歌; exist-91 :ARG2 问题; exist-91 :temporal 当时; exist-91 :aspect state
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-reason-91; have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 立法-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 受到-01 :ARG1 保护-01; 保护-01 ... (24 more)
  you have, the gold does not: 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 and; identity-91 :ARG2 and; and; and :op1 声音; 声音 :mod 第一; 第一; 声音 :possessor 国家; and :op2 标志; 标志 :topic 声音; 声音 :possessor 国家; and :op2 受到-01; 受到-01 :ARG1 国歌 ... (10 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; 渗透-01 :ARG0 and; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01; 反映-02 :aspect performance
  you have, the gold does not: 希望-01 :ARG1 反映-01; 反映-01; 反映-01 :ARG0 individual-person; 反映-01 :ARG1 and; 情结 :mod 爱国主义; 爱国主义; 渗透-01 :ARG1 and; 渗透-01 :place 国歌; 反映-01 :manner 立法-01; 反映-01 :aspect process
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity
  you have, the gold does not: 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; government-organization :part 会议; government-organization; government-organization :name name; government-organization :ord ordinal-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: exist-91 :aspect state; exist-91 :aspect state; 立法-01 :temporal 终于; 立法-01 :affectee 国歌; 国歌; 国歌 :possessor person; 立法-01 :aspect performance; 喝彩-01 :aspect performance; identity-91 :aspect state; 通过-01 :aspect performance; 写下-01 :reason thing; thing; thing :refer-number singular; thing :refer-person 3rd
  you have, the gold does not: 中; 中 :op1 国歌; 喝彩-01 :ARG0 person; 立法-01 :ARG1 国歌; 立法-01 :mod 终于
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上
  you have, the gold does not: 呼吁-01 :place 上; 上; 上 :op1 会; 会; 呼吁-01 :mod 曾; 曾
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: 评选-01 :ARG0 magazine; magazine; magazine :name name; 评选-01 :ARG1 人物; 人物 :topic 音乐; 人物 :place country; country; country :name name; name; name :op1 "中国"; 评选-01 :ARG2 individual-person
  you have, the gold does not: 评选-01 :ARG0 newspaper; newspaper; newspaper :name name; 评选-01 :ARG1 individual-person; 评选-01 :ARG2 人物; 人物 :mod 音乐; 人物 :mod 中国; 中国
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家 ... (2 more)
  you have, the gold does not: 授予-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 award; award; award :name name; name; name :op1 "德艺双馨"; name :op2 "的"; name :op3 "名师"; name :op4 "名家"
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: 评价-02 :instrument 题; 题; 为-01 :ARG0 题; 为-01; 为-01 :ARG1 指挥; 指挥 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 为-01 :mod 曾; 为-01 :aspect state; and :op2 称-01; 称-01; 称-01 :ARG0 newspaper; 称-01 :ARG1 individual-person ... (47 more)
  you have, the gold does not: 评价-02 :ARG2 指挥; 指挥 :mod 第一; 第一; 评价-02 :mod 曾; and :op2 称-02; 称-02; 称-02 :ARG0 newspaper; 称-02 :ARG1 and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 动作; 动作 :mod 指挥; 指挥; have-mod-91 :ARG2 and ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (author :full-affirmative 演奏-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)); (author :full-affirmative 立法-01(s5)); (author :full-affirmative 提案-01(s5)); (author :full-affirmative 立法-01(s5)); (出生-01(s6) :after 成长-01(s6)); (成长-01(s6) :overlap 喜欢-01(s6)); (city(s1) :same-entity city(s6)) ... (183 more)
  you have, the gold does not: (document-creation-time :before identity-91(s1)); (document-creation-time :before 毕业-01(s1)); (毕业-01(s1) :before 考入-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 任-01(s2)); (date-interval(s2) :overlap 任-01(s2)); (document-creation-time :overlap 现任-01(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (author :full-affirmative identity-91(s3)); (individual-person(s1) :same-entity individual-person(s3)); (document-creation-time :before 知名-01(s4)); (知名-01(s4) :overlap 担任-01(s4)); (document-creation-time :before 提出-01(s5)); (提出-01(s5) :after 当选-01(s5)); (提出-01(s5) :overlap 成为-01(s5)); (political-organization(s3) :same-entity political-organization(s5)); (document-creation-time :before 出生-01(s6)); (出生-01(s6) :before 成长-01(s6)); (出生-01(s6) :overlap 喜欢-01(s6)); (参加-01(s7) :overlap 自学-01(s7)); (参加-01(s7) :overlap 演奏-01(s7)); (为主-01(s8) :before 尽显-00(s8)); (document-creation-time :before 虚报-01(s9)); (虚报-01(s9) :before 报名-01(s9)); (document-creation-time :before 录取-01(s10)); (录取-01(s10) :after 通过-03(s10)); (author :full-affirmative 体检-01(s10)) ... (114 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; implicit-predicate :aspect state; 考入-01 :ARG1 organization; organization; organization :name name
  you have, the gold does not: 指挥家 :mod 军旅; 指挥家 :mod country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :duration 间; 间; 间 :op1 date-entity; 间 :op2 date-entity
  you have, the gold does not: 任-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: identity-91 :ARG2 and; and; and :op1 委员; political-organization :ord and; and; and :op1 ordinal-entity; and :op2 ordinal-entity; and :op2 委员; and :op3 主席; have-org-role-91 :ARG2 organization; organization; organization :name name; and :op4 理事; have-org-role-91 :ARG2 organization ... (3 more)
  you have, the gold does not: identity-91 :ARG2 委员; political-organization :ord ordinal-entity; 委员 :ord ordinal-entity; and :op2 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 委员; identity-91 :aspect state; and :op3 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 主席; have-org-role-91 :ARG2 association; association ... (11 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :mod 演奏-01; 庆典 :mod 重大; 庆典 :mod 国家; 担任-01 :mod 曾; 曾
  you have, the gold does not: 知名-01 :reason 担任-01; 指挥 :topic 演奏-01; 活动 :mod 重大; 活动 :mod 国家
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 提案-01 :aspect performance; 提出-01 :place 会议; 会议 :mod government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG2 government-organization; government-organization ... (4 more)
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 立法-01 :ARG1 国歌; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; 提出-01 :place 上; 上; 上 :op1 会议; 会议 :mod political-organization; political-organization ... (4 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 成长-01 :ARG0 出生-01; 成长-01 :aspect performance
  you have, the gold does not: 成长-01 :ARG0 individual-person; 成长-01 :aspect process
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 宣传队 :possessor 学校; 参加-01 :temporal between; between; between :op1 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; between :op2 年级; 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor; and :op2 开始-01 ... (10 more)
  you have, the gold does not: 宣传队 :mod 学校; 参加-01 :temporal 时; 时; 时 :op1 and; and :op1 小学; 小学 :mod 三; 三; and :op2 年级; 年级 :mod 四; 四; 参加-01 :aspect performance; and :op2 自学-01; 自学-01 :ARG1 and; 自学-01 :mod 并 ... (5 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: consecutive; consecutive :op1 为主-01; individual-person :mod 幼年; 学习-01 :aspect performance; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 摸索-02 :aspect performance; consecutive :op2 尽显-00; 尽显-00; 尽显-00 :ARG0 天赋; 天赋 :mod 音乐; 尽显-00 :temporal 之后; 尽显-00 :aspect state
  you have, the gold does not: and :op1 为主-01; and; 学习-01 :aspect state; 了解-02 :ARG1 音乐; 了解-02 :aspect state; 摸索-02 :aspect process; 为主-01 :temporal 幼年; and :op2 尽显; 尽显; 尽显 :ARG1 天赋; 天赋 :topic 音乐; 尽显 :temporal 之后
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: 虚报-01 :temporal 底; 底; date-entity :part 底; date-entity :year 1968; 报名-01 :ARG0 s9i2; s9i2
  you have, the gold does not: 虚报-01 :temporal date-entity; 报名-01 :ARG0 individual-person
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; 通过-03 :ARG1 and; and :op1 体检; 体检; 满-02 :ARG0 年龄; 满-02 :ARG1 要求
  you have, the gold does not: 通过-03 :ARG0 and; and :op1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 满-02 :ARG0 individual-person; 满-02 :ARG1 年龄; 年龄 :mod 要求
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: and :op1 到-01; 到-01; 到-01 :ARG0 armed-organization; 到-01 :ARG1 province; 到-01 :aspect performance; 到-01 :temporal date-entity; 到-01 :purpose 招生-01; exist-91 :ARG1 city; city; city :name name; name; name :op1 "高密"; city :mod 整个
  you have, the gold does not: and :op1 招生-01; 招生-01 :ARG1 province; 招生-01 :temporal date-entity; exist-91 :ARG1 高密; 高密; 高密 :mod 整个
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 接到-01; 体检-01 :ARG1 individual-person; temporal-quantity :quant 数; 数; have-reason-91 :ARG2 空缺-01; 空缺-01 :place 县; 县; 县 :mod 临; 临; but-01 :ARG2 have-reason-91; have-reason-91 ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 入选-01; 入选-01 :reason 导致-01; 导致-01; 导致-01 :ARG0 咳嗽; 咳嗽; 导致-01 :ARG1 exist-91; exist-91 :ARG1 肺部; exist-91 :ARG2 钙化点; but-91 :ARG2 接到-01; 体检-01 :ARG0 individual-person; temporal-quantity :quant 几; 几; 接到-01 :reason 空缺-01 ... (7 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 满-02 :temporal 当时; 当时; 通过-03 :ARG1 体检; 体检; consecutive :op2 考入-01; 考入-01 :mod 成功
  you have, the gold does not: and :op1 通过-03; 通过-03 :ARG1 体检-01; 体检-01; 体检-01 :ARG0 individual-person; 通过-03 :temporal 后来; 后来; and :op2 考入-01; and; 考入-01 :manner 成功; 考入-01 :mod 并; 并; and :temporal 满-02
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :manner 正式; 正式; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 individual-person; 接触-01 :ARG1 乐器; 接触-01 :temporal 之前; 接触-01 :polarity -; 接触-01 :aspect state
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00; 吹奏-00 :ARG0 individual-person; 吹奏-00 :ARG1 单簧管; 吹奏-00 :aspect habitual
  you have, the gold does not: 分配-01 :ARG1 吹奏-01; 吹奏-01; 吹奏-01 :ARG0 individual-person; 吹奏-01 :ARG1 单簧管; 吹奏-01 :aspect performance
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91; have-91 :ARG0 学员; 学员 :part armed-organization; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity ... (21 more)
  you have, the gold does not: but-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 学员; armed-organization :part 学员; exist-91 :ARG2 时间; 时间 :mod 专业; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; 时间 :frequency 每天; exist-91 :reason 处于-01; 处于-01 :ARG0 学员; 时期 :mod event; 处于-01 :temporal 当年 ... (23 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 要领 :mod 乐器; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 乐器 :part 要领; 掌握-01 :reason 凭借-01; 凭借-01 :aspect state; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: consecutive; consecutive :op1 脱颖而出-01; 脱颖而出-01 :ARG1 考核; consecutive :op2 进入-01; 学习-01 :duration 阶段; 学习-01; 学习-01 :ARG0 individual-person; 学习-01 :place 院校; 学习-01 :aspect process; 阶段 :mod 正规; 阶段 :mod 紧张
  you have, the gold does not: and; and :op1 脱颖而出-01; 脱颖而出-01 :temporal 考核; and :op2 进入-01; 阶段 :mod 学习; 学习; 学习 :mod 院校; 阶段 :mod and; and; and :op1 正规; and :op2 紧张; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive :op1 任-01; 任-01 :ARG1 and; and :op1 演奏员; and :op2 指挥; and :op3 队长; have-org-role-91 :ARG2 乐队; and :op4 团长; 团长 :ARG3 have-org-role-91; 任-01 :mod 先后; 先后; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity ... (9 more)
  you have, the gold does not: and :op1 任-01; 任-01 :ARG1 consecutive; consecutive :op1 演奏员; consecutive :op2 指挥; consecutive :op3 队长; 队长 :mod 乐队; consecutive :op4 团长; 任-01 :temporal date-interval; date-interval; date-interval :op1 date-entity; date-interval :op2 date-entity; and :op2 出任-01; have-org-role-91 :ARG3 团长; 出任-01 :aspect performance ... (7 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; consecutive :op2 推举-01; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-01; and :op2 推举-01; have-org-role-91 :ARG3 主席; have-org-role-91; have-org-role-91 :ARG2 association; 推举-01 :mod 并; 并
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: 精力 :quant 精力; 精力; 推广-01 :ARG0 individual-person; 推广-01 :ARG1 管乐; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; 普及-01 :cause 讲座; 普及-01; 普及-01 :ARG0 individual-person; 普及-01 :ARG1 音乐; 普及-01 :aspect performance; and :op3 带队-01; 带队-01 :aspect performance ... (11 more)
  you have, the gold does not: 精力 :quant 更多; 更多; 精力 :possessor individual-person; 放到-01 :temporal 后; 讲座 :topic 普及; 普及; 普及 :mod 音乐; and :op3 演出-01; and :place 各地; 各地 :mod 全国; 演出-01 :manner 带队-01; 演出-01 :frequency 经常; 演出-01 :aspect habitual; and :op4 受到-02 ... (2 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: have-org-role-91 :ARG3 执委; have-org-role-91 :ARG2 association; association; association :name name; name :op1 "解放军"; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审"; have-org-role-91 :ARG3 主任; 评委 :place 比赛 ... (23 more)
  you have, the gold does not: 执委 :mod 评审; 评审; 执委 :mod 资格; 资格; 系列 :part 执委; 系列; 系列 :mod 解放军; 解放军; 系列 :topic 艺术; 艺术; 系列 :mod 专业; 专业; 专业 :mod 音乐; 担任-01 :aspect state ... (18 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: 教授 :place 大学; 大学; 大学 :unit 所; 大学 :example and; and :op1 school; school; school :name name; and :op2 school; school; school :name name; and :op3 school; school; school :name name; 大学 :quant 十余 ... (7 more)
  you have, the gold does not: have-org-role-91 :ARG3 教授; have-org-role-91; have-org-role-91 :ARG2 and; and :op1 university; university; university :name name; and :op2 university; university; university :name name; and :op3 university; university; university :name name; and :quant 十余; and :unit 所 ... (8 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 政协 :mod 全国; 全国; 当选-01 :temporal date-entity; 当选-01 :aspect performance; consecutive :op2 进入-01; 进入-01; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 政界; 政界; 进入-01 :aspect performance; 进入-01 :temporal 从此 ... (12 more)
  you have, the gold does not: have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; political-organization :ord ordinal-entity; consecutive :temporal date-entity; consecutive :aspect performance
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 立法-01 :affectee 国歌; 提案-01 :aspect performance; 提出-01 :mod 连续; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国; 全国; 提出-01 :aspect performance
  you have, the gold does not: 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 立法-01 :ARG1 国歌; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; 提出-01 :frequency 连续; 提出-01 :place 上; 上; 上 :op1 会议 ... (8 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 出现-01 :ARG0 使用-01; 使用-01 :aspect performance; 速度 :mod 国歌; 情绪 :mod 国歌; and :op1 嬉笑-00; 嬉笑-00; 嬉笑-00 :aspect performance; and :op2 打闹-00; 打闹-00; 打闹-00 :aspect performance; 演唱-01 :aspect performance; 播放-01 :aspect performance; 播放-01 :place or; or ... (4 more)
  you have, the gold does not: 速度 :possessor 国歌; 情绪 :possessor 国歌; and :op1 嬉笑-01; 嬉笑-01; and :op2 打闹-01; 打闹-01; 播放-01 :place 活动; 活动 :mod 婚丧; 出现-01 :ARG2 使用-01; 国歌; 出现-01 :aspect performance; 表示-01 :aspect state
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 作出-01 :ARG1 行为; 行为 :mod or; 侮辱 :mod 甚至; 甚至; 行为 :example 篡改-01; 篡改-01 :end-state have-example-91; have-example-91; have-example-91 :ARG2 and; and :op1 歌; 作出-01 :affectee 国歌
  you have, the gold does not: exist-91; exist-91 :ARG2 行为; 作出-01 :ARG0 行为; 作出-01 :ARG1 or; 作出-01 :ARG2 国歌; 行为 :example and; and :op1 篡改-01; 篡改-01 :ARG2 歌; exist-91 :mod 还有; 还有; exist-91 :aspect state
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 变动 :quant 几; 几; 变动 :unit 次; 次; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; and :op3 exist-91; exist-91; exist-91 :ARG1 方面; 方面; 方面 :example and; 力度 :mod 唱奏; exist-91 :ARG2 标准; 标准 :mod 统一 ... (3 more)
  you have, the gold does not: 变动 :quant 几次; 几次; have-mod-91 :ARG1 版本; have-mod-91 :ARG2 统一; and :op3 统一-01; 统一-01; 统一-01 :ARG1 标准; 标准 :topic and; 统一-01 :polarity -; 统一-01 :aspect state
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: identity-91 :ARG1 新闻; identity-91; identity-91 :ARG1 发现-01; 音乐家 :unit 位; 位; 音乐家 :quant 1; 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 版本; 引用-01 :ARG0 报道-01; 报道-01; 报道-01 :ARG0 媒体; 报道-01 :aspect performance; 引用-01 :aspect performance ... (24 more)
  you have, the gold does not: 新闻 :topic 发现-01; 发现-01 :ARG1 有-01; 有-01; 有-01 :ARG0 版本; 版本 :mod 国歌曲谱; 国歌曲谱; 引用-01 :place 报道; 报道; 报道 :mod 媒体; 有-01 :ARG1 错误; 有-01 :aspect state; 发现-01 :aspect performance; 看到-01 :temporal 时; 时 ... (12 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 意识 :mod 教育; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 存在-01 :aspect state
  you have, the gold does not: 表示-01 :ARG1 exist-91; exist-91; exist-91 :ARG2 问题; exist-91 :ARG1 意识; 意识 :topic 教育; 意识 :possessor 国歌; exist-91 :temporal 当时
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 认为-02 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 必须-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00; 理应-00 :ARG0 受到-01; 保护-01 :aspect process; 受到-01 :aspect performance; 理应-00 :aspect state; have-reason-91 :ARG2 and; 声音 :mod 国家 ... (11 more)
  you have, the gold does not: and :op1 认为-02; 认为-02 :ARG1 and; and; 声音 :mod 第一; 第一; 声音 :possessor 国家; 标志 :topic 声音; 声音 :possessor 国家; and :op2 受到-01; 受到-01 :ARG0 国歌; 受到-01 :aspect state; 受到-01 :reason 必须-01; and :op3 必须-01; 立法-01 :ARG1 保护-01 ... (2 more)
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 情结 :mod 主义; 主义; 主义 :topic 爱国; 爱国; 渗透-01 :ARG0 and; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01; 反映-02 :aspect performance
  you have, the gold does not: 希望-01 :ARG1 反映-01; 反映-01; 反映-01 :ARG0 立法-01; 反映-01 :ARG1 and; 情结 :topic 爱国主义; 爱国主义; 渗透-01 :ARG1 and; 渗透-01 :place 国歌; 反映-01 :aspect process
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; 通过-01 :aspect performance; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity
  you have, the gold does not: 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; government-organization :part 会议; government-organization; government-organization :name name; government-organization :ord ordinal-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: exist-91 :ARG1 中; 中; 中 :op1 国歌; exist-91 :ARG1 中; 立法-01 :affectee 国歌; 国歌; 国歌 :possessor person; person; person :refer-person 1st; person :refer-number plural; 立法-01 :aspect performance; identity-91 :aspect state; 通过-01 :aspect performance; 写下-01 :reason thing ... (3 more)
  you have, the gold does not: exist-91 :ARG1 国歌; exist-91 :ARG1 国歌; 喝彩-01 :ARG0 individual-person; 立法-01 :ARG1 国歌; 立法-01 :aspect process
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 让-02 :aspect endeavor; 呼吁-01 :place 会上; 会上
  you have, the gold does not: 呼吁-01 :place 上; 上; 上 :op1 会; 会; 呼吁-01 :mod 曾; 曾
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: 评选-01 :ARG0 magazine; magazine; magazine :name name; 评选-01 :ARG1 人物; 人物 :place country; 评选-01 :ARG2 individual-person
  you have, the gold does not: 评选-01 :ARG0 newspaper; newspaper; newspaper :name name; 评选-01 :ARG1 individual-person; 评选-01 :ARG2 人物; 音乐 :mod country
Sentence 39 (2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。)
  the gold has, you do not: 授予-01 :ARG0 政治部; 政治部; 政治部 :mod 总; 总; 政治部 :part armed-organization; armed-organization; armed-organization :name name; 授予-01 :ARG1 and; and; and :op1 名师; 名师; 名师 :mod 德艺双馨; 德艺双馨; and :op2 名家 ... (4 more)
  you have, the gold does not: 授予-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "总"; name :op3 "政治部"; 授予-01 :ARG1 award; award; award :name name; name; name :op1 "德艺双馨"; name :op2 "的"; name :op3 "名师"; name :op4 "名家"; 授予-01 :ARG2 individual-person ... (3 more)
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: 评价-02 :ARG1 individual-person; individual-person :name name; 为-01 :ARG1 指挥; 指挥 :mod 青年; 青年; 指挥 :place 军中; 军中; 指挥 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 为-01 :mod 曾; 为-01 :aspect state; and :op2 称-01; 称-01 ... (47 more)
  you have, the gold does not: 评价-02 :ARG1 称-02; 称-02; 称-02 :ARG0 newspaper; 称-02 :ARG1 and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 动作; 动作 :mod 指挥; have-mod-91 :ARG2 and; and :op1 朴实大方; 朴实大方; and :op2 严谨; 严谨; 严谨 :degree 适度 ... (26 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (date-entity(s1) :overlap 考入-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (担任-01(s4) :overlap 演奏-01(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (成为-01(s5) :overlap 建议-01(s5)); (author :full-affirmative 提案-01(s5)); (author :full-affirmative 立法-01(s5)); (date-entity(s6) :overlap 出生-01(s6)); (出生-01(s6) :after 成长-01(s6)) ... (183 more)
  you have, the gold does not: (document-creation-time :before 考入-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 任-01(s2)); (任-01(s2) :overlap date-interval(s2)); (document-creation-time :overlap 现任-01(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (document-creation-time :before 享受-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative identity-91(s3)); (individual-person(s1) :same-entity individual-person(s3)); (document-creation-time :before 知名-01(s4)); (知名-01(s4) :overlap 担任-01(s4)); (document-creation-time :before 提出-01(s5)); (提出-01(s5) :after 当选-01(s5)); (提出-01(s5) :overlap 成为-01(s5)); (political-organization(s5) :same-entity political-organization(s3)); (document-creation-time :before 出生-01(s6)); (出生-01(s6) :before 成长-01(s6)); (参加-01(s7) :overlap 自学-01(s7)); (参加-01(s7) :overlap 演奏-01(s7)); (为主-01(s8) :before 尽显(s8)); (document-creation-time :before 虚报-01(s9)); (虚报-01(s9) :before 报名-01(s9)); (报名-01(s9) :before 参加-01(s9)); (document-creation-time :before 录取-01(s10)) ... (100 more)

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
