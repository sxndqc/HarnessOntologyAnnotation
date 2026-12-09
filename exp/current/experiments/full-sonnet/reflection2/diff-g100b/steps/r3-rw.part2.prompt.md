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
- Every concept needs its own variable: `:mod (s1x / 同性)`, never `:mod 同性`. Only numbers and `-`/`+` are bare. Do not quote a phrase as a string: break it into its parts. Name strings, however, stay quoted: `:op1 "方济各"`.
- Never put `:modal-strength` in a sentence graph.
- Within one sentence, a pronoun or 这 whose antecedent is in the same sentence is the antecedent's variable again, not a new node.
  - 方济各于2013年当选教宗，他一直试图… → 试图-01 :ARG0 is the 方济各 variable. Never write a new `individual-person :refer-person 3rd`.
  - 海蒂·克隆…，她会担任… → 担任-01 :ARG0 is the 海蒂 variable.
  - 他们选择了 Michelle, with 他们 = 保持真我队 → :ARG0 is the team variable.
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
  - 获评为 → 评为-01. 不再 → 不再-01. 出任 → 出任-01. 连任 → 连任-01.
  - 存在 → 存在-01 (not exist-91): 教育意识存在问题 → `(存在-01 :ARG0 (意识 …) :ARG1 (问题))`.
- Run propbank_lookup on every predicate, including idioms and two-character verbs, and use the sense it gives.
  - Use `-00` only when the lookup returns nothing.
  - Exception: the gold wrote 停驶-01 and 失联-01, which are not in the lookup.
  - The runs wrongly wrote -00 or a bare word for words the lookup has: 封闭-01, 离谱-01, 接驳-01, 损毁-01, 虚报-01, 招生-01, 脱颖而出-01, 参政-01, 作出-01, 体检-01, 得到-01, 来到-01, 胜出-01, 刊登-01, 刊载-01, 用作-01, 创办-01, 采用-01, 选出-01, 点出-01, 回顾-01, 运用-01, 贴出-01, 移除-01, 留-01, 罹难-01, 受伤-01, 留置-01, 倒塌-01, 半倒-01, 适逢-01, 具有-01, 进行-01, 出现-01, 成为-01, 坚定-01, 表明-01, 结合-01, 受到-01, 视-01, 吸引-01.
- Do not drop a verb that governs another verb. Each of these is its own predicate:
  - 开始自学X → `(开始-01 :ARG0 he :ARG1 (自学-01 …))`.
  - 到山东招生 → `(到-01 :ARG0 org :ARG1 (province 山东) :purpose (招生-01 :ARG0 org))`.
  - 赴国外担任评委 → `(赴-01 :ARG0 he :ARG1 (国外) :purpose (担任-01 …))`.
  - 进入政界参政 → `(进入-01 :ARG1 (政界) :purpose (参政-01) :temporal (从此))`.
- 进行 has two senses:
  - Transitive (进行对比, 进行监督) → 进行-01 (ARG0 the agent, ARG1 the activity).
  - Intransitive, with the activity as subject (所有挑战赛以队制形式进行; 祝福仪式不应与民事结合同时进行) → `进行-04` or `进行-01 :ARG0 (the activity)`, with `:aspect performance` (state when negated as a rule).
- 称:
  - 称 meaning "say / claim" → 称-02 (ARG0 the speaker, ARG1 the content).
  - 称其“…” (calls / describes him as …) → 称-01 (ARG0 the speaker, ARG1 the person, ARG2 the description).
- Roles of other verbs, from the lookup or the gold:
  - 不再-01: ARG0 is the event that stops, not the person. 至2010年7月不再担任 → `(不再-01 :ARG0 (担任-01 :ARG0 he :ARG1 title) :temporal (至 :op1 date))`.
  - 被聘为X → `聘-01 :ARG0 hirer :ARG1 person :ARG2 X` (not 聘为-01).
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
- 提案 is ALWAYS 提案-01 with ARG0 the proposer; both runs got this wrong. 为X立法 → `立法-01 :affectee X`, never ARG1:
  - 他提出为国歌立法的提案 → `(提出-01 :ARG0 he :ARG1 (提案-01 :ARG0 he :ARG1 (立法-01 :affectee (国歌) :aspect process)))`.
  - 为我们的国歌立法 → `(立法-01 :affectee (国歌 :possessor (person :refer-person 1st :refer-number plural)))`.
- 设计 meaning someone's or the winning design (其设计, 优胜设计, 其心爱设计) → `(设计-01 :ARG0 designer …)`. A counted design (6款设计) stays the noun 设计.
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
  - In news articles (anything reporting statements, the Vatican, earthquakes…) → `person`, with `:name`.
  - In biographies and programme descriptions → `individual-person`, in every sentence (never switch to `person` partway through).
  - Never add `:refer-person` / `:refer-number` to a named person.
- Pronouns with no antecedent in the sentence:
  - 他 / 她 → `(individual-person :refer-person 3rd :refer-number singular)`. 幼年的他 → add `:mod (幼年)`.
  - 我们 → `(person :refer-person 1st :refer-number plural)`. 咱…大家 → `:refer-person incl`.
  - 这 used as subject or object, with no clause to point back to → `(x / 这)`.
- An unnamed human is never `person`. Keep the Chinese word:
  - 人, 别人, 网友, 评审, 孩子, 神父. 人们 → `(人们)`.
  - 所有人 → `(人 :quant (所有))`. 同性恋者 → `(者 :mod (同性恋))`. 建议人 → `(人 :ARG0-of (建议-01 …))`.
- Keep these as one node, do not split them:
  - 优胜者 (never `者 :mod 优胜`; 优胜的两位设计师 → `(优胜者 :quant 2 :unit (位))`).
  - 本季, 本集, 侍应服, 球童服, 国家级, 时尚之都, 性行为, 天主教会, 别人, 视唱练耳.
- A dropped subject is `(x / implicit-argument)`. A missing predicate is `(x / implicit-predicate :ARG1 …)`.
  - 两人一队 → `(implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1))`.
  - 第十一季回顾 → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))))`.
  - 不应被要求达到完美及彻底道德分析 → `(and :op1 (达到-01 …) :op2 (implicit-predicate :ARG1 (分析 …)))`.
- Compound words are split into a head + modifier:
  - 性少数群体 → `(群体 :mod (性 :mod (少数)))`. 天主教堂 → `(教堂 :mod (天主))`.
  - 电视广告 → `(广告 :mod (电视))`.
  - 杂志内页 / 杂志封面 → `(内页 :part (杂志))`, `(封面 :part (杂志))`.
  - 样板戏片段 → `(片段 :part (戏 :topic (样板)))`.
- When the first part names the subject or field, use `:topic`:
  - 工程兵 → `(兵 :topic (工程))`. The same for 二奶歌, 商业活动, 庆典活动 and 道德考究.
  - 语录歌 → `(歌 :topic (语录))`.
  - 乐评界 → `(界 :topic (乐评))` (never one node 乐评界).
  - 音乐比赛 → `(比赛 :topic (音乐))`.
  - 爱国主义 → `(主义 :topic (爱国))`.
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
  - Exception: 在速度、力度等方面没有统一标准 → `(exist-91 :ARG1 (方面 :example (and …)) :ARG2 (标准 :mod (统一)) :polarity -)`.
- X的Y, where X is a kind rather than an owner, is `:mod`: 婚礼的服饰及手势 → `(and (服饰 :mod 婚礼) (手势 :mod 婚礼))`.
- Y in a containing group (天主教会中的社区) → `(社区 :part (天主教会 …))`.
- A unit inside an organization: 解放军总政治部 → `(政治部 :mod (总) :part (armed-organization :name (name :op1 "解放军")))`.
- 院校学习阶段 → `(阶段 :duration-of (学习-01 :ARG0 he :place (院校)) :mod (正规) :mod (紧张))`.
- 本次挑战的材料 → `(材料 :place (挑战 :mod (本次)))`. 以往各季 → `(各季 :temporal (以往))`. 在历史上 → `:place (历史)`.
- 在天主教堂，祝福是… → `:place` goes on the subject 祝福, not on identity-91.
- 一种X in a definition is dropped: `(仪式 …)`, with no quant or unit.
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
- A quoted honorary description or an article title that is an ordinary phrase is NOT a name. Break it into its parts:
  - 授予“德艺双馨的名师名家” → `:ARG1 (and (名师 :mod (德艺双馨)) (名家 :mod 德艺双馨))`.
  - 以《军中第一青年指挥》为题评价于海 → `(评价-02 :ARG0 paper :ARG1 于海 :instrument (题 :ARG0-of (为-01 :ARG1 (指挥 :mod (青年) :place (军中) :ord (ordinal-entity :value 1)))))`.
- Without quotes, an ordinal is not part of the name: `:ord (ordinal-entity :value 11 :unit (届))`.
  - In 第十一届全国政协委员, the ordinal goes on the organization (政协), not on 委员.
  - 第十一届、十二届全国政协委员 → `:ord (and (ordinal-entity 11 …) (ordinal-entity 12 …))` on the organization, with one 委员.
- 最后一场挑战 → `:ord (ordinal-entity :value 1 :mod (最后) :range (本季) :unit (场))`.
- A TV programme or season: 天桥骄子第十一季 → `(show :name (name :op1 "天桥" :op2 "骄子") :ord (ordinal-entity :value 11 :unit (季)))`.
- Write a name with every word that is written in it:
  - 美丽佳人杂志 → `:op1 "美丽" :op2 "佳人" :op3 "杂志"`.
  - Lexus GS 汽车 → three ops.
  - 恒春地震 → `(earthquake :name (name :op1 "恒春" :op2 "地震"))`.
  - 台湾花莲县近海 → `(近海 :part-of (county :name (name :op1 "台湾" :op2 "花莲" :op3 "县")))`.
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
  - Named roads (中横公路, 苏花改) → `road`. 台铁北回线 → `(railway-line :name (name :op1 "台铁" :op2 "北回线"))`.
  - 全台 → `(region :name (name :op1 "全" :op2 "台"))`.
  - Festivals, and named 夏令营 listed with festivals → `festival`, with the name split into words. 文化大革命 → `event`. A car model → `vehicle`.
- A foreign-script name in brackets after a Chinese name gets its own node: `:ARG1-of (identity-91 :ARG2 (person :name …))`.

**Office titles: write `have-org-role-91`, not -92**
- The title is the head node, with the role attached by `:ARG3-of`. Do not give the role an ARG1: `(委员 :ARG3-of (have-org-role-91 :ARG2 (political-organization :name …)))`.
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
- 有 introducing participants of an event inside a time span is dropped: 本季有16位设计师争取冠军头衔 → `(争取-01 :ARG0 (设计师 …) :ARG1 (头衔) :temporal (本季))`, not exist-91.
- Other locative or thetic 有 → `exist-91`.
  - 是 + a location-like phrase → `exist-91`: 婚姻是一男一女之间 → `(exist-91 :ARG1 (之间 :op1 (and 男 女)) :ARG2 婚姻)`.
  - X中有Y → `(exist-91 :ARG1 (中 :op1 X) :ARG2 Y)`; the second time, re-use the same 中 node.
  - 立场有了一定的缓和 → `(exist-91 :ARG1 立场 :ARG2 (缓和 :mod (一定)))`.
- Possession → `have-91`. 有N美元的预算和N天的时间完成作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 …)) :purpose (完成-01 …))`.
- 有了 + event noun → `(have-91 他 (掌握-01 …))`, with `:aspect state` on both.
- Place of origin: `(人 :place (city … :place (province …)))`.
- 以X为灵感 → `(为-02 :ARG0 X :ARG1 (灵感) :purpose …)`. 以X为题评价 → `:instrument (题 :ARG0-of (为-01 :ARG1 X))`.
- 以X作为材料 → `作为-01` with `:aspect state`. 作为 meaning "serve as" → `作为-02`.
- 机会 + content → `(机会 :ARG1-of (identity-91 :ARG2 EVENT))`.
- 淘汰豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :ARG1 winner :aspect process) :aspect process))`.
- 为X立法 / 为X设计 → `:affectee X`. 对X具有意义 → `:affectee X`.
- 在某些情况下 → `:condition (情况 :mod (某些))` on the event, not `:place`.
- 不足一天 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`.
- 等 at the end of a list is kept as the last `:opN (等)`.
  - A list after 等 / 如 / 例如 that gives examples of a noun → `:example (and …)`. This holds also for X、Y、Z等民族乐器 → `(乐器 :mod (民族) :example (and X Y Z (等)))`.
  - 例如 at the start of a sentence → root `(have-example-91 :ARG2 main-event)`.
- 被祝福的人或人民 → `(or :op1 人 :op2 人民 :ARG1-of (祝福-01 …))`: the participle modifies the whole `or`.

**Discourse connectives**
- 而 / 但 / 不过 at the start of a sentence → no node. When the gold annotates a sentence-initial 不过 at all, it is `but-91 :ARG2 main`.
- 而 joining an extra clause inside a sentence:
  - When the clause adds a contrasting rule → `contrast-91 :ARG2`, and all the following negated clauses go together under one `and` as ARG2.
  - Otherwise → `and`.
- Use `contrast-91` for a real contrast (X不是…但Y却是). The gold kept 却 as `:mod (却)` once and dropped it once.
- 但 / 但是 inside a sentence → `but-91` (ARG1 the first clause, ARG2 the 但 clause), never `and-but`. 虽然…但 → also but-91.
  - In X表示A，但该文件指出B the two speech events are the args: `(but-91 :ARG1 (表示-01 …) :ARG2 (指出-01 …))`.
- 并 joining a clause:
  - In biographies the gold puts no node for 并: the clause goes under `and`, or under `consecutive` when it follows in time (自办X，并被推举为主席 → consecutive).
  - In other texts, `:mod (并)` on the verb is acceptable.
- 因 / 因为 / 由于 / 鉴于 X:
  - 因X而Y, when it is the whole sentence → root `(have-reason-91 :ARG1 Y :ARG2 X)`. Both runs wrongly wrote `Y :reason X` for 于海因…而知名.
  - When it is one clause of several → `(have-reason-91 …)` for that clause, or `:reason X` on the event.
  - 所以 → `have-reason-91` (ARG1 the 所以 clause, ARG2 the reason).
  - News: 因为 / 受…影响 → `:cause`.
- 凭借 → `:reason (凭借-01 :ARG0 subject …)`. 通过X来Y → `Y :manner X`; 通过立法反映 → `:medium`.
- 以投票方式 → `:manner (投票-01 :ARG0 …)` (no 方式 node). 透过X选出Y → `(选出-01 … :purpose-of (X))`.
- `consecutive`:
  - Use it for life events in time order, or with an explicit 之后 / 从此 / 后来 / 结果 (结果 also gets `:mod (结果)`).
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
  - 工作期间 → `(期间 :op1 (工作-01 :ARG0 …))`.
  - 截至 DATE → `(截至 :op1 date)`. 至 DATE → `(至 :op1 date)`: use the word written.
  - 四个月内 → `:range (内 :op1 (temporal-quantity …))` on the event.
  - 1968年底 → `:temporal (底 :part-of (date-entity :year 1968))`. Never put 底 inside a date-entity.
  - A span between two dates, never `date-interval`:
    - X年至Y年间 → `:duration (间 :op1 date1 :op2 date2)`.
    - 在X至Y间 → `:duration (between :op1 date1 :op2 date2)`.
- A time phrase that opens a sentence with several clauses (2010年7月后，他…，…，…) → `:temporal` on the root `and`, not on the first clause only.
- X时 with an event X → `:temporal X`, the event directly, with NO 时 node.
- 会上 → `:place (上 :op1 (会))`. 本次挑战 → `:place (挑战 :mod (本次))`.
- A date on an event: `:temporal (date-entity …)`. Clock time: `:time "7h58m09s"` inside the date-entity.

**Aspect**
- One-off completed events → `performance`:
  - 担任 in a programme, 选择, 告知, 竞赛-01, and design and complete tasks.
  - 重申, 宣布, 批准, 当选, 决定, 成为, 建议 (in 建议人), 提案-01.
  - An event under 可以 / 能 / 不能 / 不应 (神父可以祝福X, 神父不能祝福同性婚姻, 上帝不能祝福罪恶).
  - 不应被要求 → performance.
  - A negated experience (没有接触过) → performance.
  - Do not use habitual for these.
- 表示, 指出 and 视 → `state`. 允许 in an announced permission → `state` (habitual only in a rule list).
- An event nominalized under 提案 / 建议 / 希望 / 豁免 / 用作 / 宣传 → `process`.
- `state`:
  - Holding a post, identity-91, exist-91, have-91, have-mod-91.
  - 须-01, 作为-01, 用作-01, 包含, 具有, 喜欢, 知名, 凭借, 价值, 坚定, 满-02, 存在-01.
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
  - Ability or permission (可, 可以, 能, 能够 + verb) → `(author :neutral-affirmative EVENT)`. Both runs wrongly wrote full-affirmative for 能用乐器演奏 (gold: neutral-affirmative), 可得到, 可选择 and 能够晋身.
    - Exception: in the news gold, 批准神父可以祝福 had 祝福 full-affirmative, because the permission is granted by 批准.
  - 须-01: write `(author :full-affirmative 须-01)` and `(须-01 :unspecified X)` for its ARG1 event and every purpose event under it. Never `(author :full-affirmative X)` for those.
- Coref:
  - Chain repeated entities across sentences with `:same-entity`, earlier to later: the main person, the designers, the judges (评审们), the magazine, companies, cities (日照 in s1 and s6), organizations (梵蒂冈, 教会), 上帝, and 本季 with the show.
  - A dropped-subject `implicit-argument` that stands for the main person (任…, 自办…, 举办…) joins the person's coref chain too.
  - Chain repeated events with `:same-event`.
  - Never write a self-loop such as `(x :same-event x)`, and never link two different people.
  - Same-sentence repeats are re-entrancies, not coref triples.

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
(s1i / identity-91
    :ARG1 (s1s / show
        :name (s1n / name :op1 "天桥" :op2 "骄子")
        :ord (s1o / ordinal-entity :value 11 :unit (s1u / 季))
        :ARG0-of (s1p / 首播-01
            :place (s1c / country :name (s1m / name :op1 "美国"))
            :temporal (s1d / date-entity :year 2013 :month 1 :day 24)
            :aspect performance))
    :ARG2 (s1j / 节目
        :mod (s1r / 实境)
        :mod (s1k / 竞赛-01 :aspect performance)
        :ARG0-of (s1y / 有关-01
            :ARG1 (s1e / 设计-01 :ARG1 (s1f / 时装) :aspect process)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2o / and
    :op1 (s2y / 有别-01
        :ARG0 (s2a / 本季)
        :ARG1 (s2g / 各季 :temporal (s2p / 以往))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2a
        :ARG2 (s2z / 赛季 :mod (s2d / 团体))
        :aspect state)
    :op3 (s2j / 进行-01
        :ARG0 (s2t / 挑战赛 :quant (s2q / 所有))
        :manner (s2m / 队制)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3o / and
    :op1 (s3i / identity-91
        :ARG1 (s3z / 主持人 :possessor (s3a / 本季))
        :ARG2 (s3h / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3b / identity-91 :ARG2 (s3c / 名模 :mod (s3e / 超级))))
        :mod (s3y / 同样)
        :aspect state)
    :op2 (s3d / 担任-01
        :ARG0 s3h
        :ARG1 (s3k / 评审 :mod (s3l / 常座))
        :companion (s3g / 总监
            :topic (s3r2 / 专栏 :mod (s3f / 时尚))
            :part (s3x / magazine :name (s3n2 / name :op1 "美丽" :op2 "佳人" :op3 "杂志")))
        :aspect performance)
    :op3 (s3r / 取代-01
        :ARG0 (s3s / 设计师)
        :ARG1 (s3m / individual-person :name (s3n3 / name :op1 "迈可·寇斯"))
        :ARG2 (s3w / 位置 :place (s3k2 / 评审 :mod (s3l2 / 常座)))
        :temporal (s3q / 起 :op1 s3a)
        :aspect performance)
    :op4 (s3j / identity-91
        :ARG1 (s3t / individual-person :name (s3n4 / name :op1 "提姆·冈恩"))
        :ARG2 (s3u / 顾问 :ARG0-of (s3v / 指导-02 :ARG1 s3s))
        :mod (s3v2 / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4z / 争取-01
    :ARG0 (s4s / 设计师 :quant 16 :unit (s4u / 位))
    :ARG1 (s4t / 头衔 :mod (s4d / 冠军))
    :temporal (s4b / 本季)
    :aspect activity)

# ::snt 5
# sentence level graph:
(s5d / 得到-01
    :ARG0 (s5a / 设计师 :mod (s5m / 冠军))
    :ARG1 (s5h / and
        :op1 (s5y / 专访-01
            :ARG0 (s5b / 内页 :part (s5g / magazine :name (s5n / name :op1 "美丽佳人")))
            :mod (s5t / 特别)
            :aspect performance)
        :op2 (s5c / vehicle
            :name (s5n2 / name :op1 "Lexus" :op2 "GS" :op3 "汽车")
            :quant 1 :unit (s5u / 辆)
            :mod (s5x2 / 型 :mod (s5e / date-entity :year 2013)))
        :op3 (s5x / and
            :op1 (s5k / 科技)
            :op2 (s5q / 设备)
            :ARG1-of (s5p1 / 提供-01 :ARG0 (s5hp / company :name (s5n3 / name :op1 "惠普公司")))
            :ARG0-of (s5v / 价值-01
                :ARG1 (s5mq / monetary-quantity :quant 50000 :unit (s5my / 美元))
                :aspect state))
        :op4 (s5f / 创业金
            :quant 100000 :unit (s5my2 / 美元)
            :ARG1-of (s5p2 / 提供-01 :ARG0 (s5ol / company :name (s5n4 / name :op1 "欧莱雅"))))
        :op5 (s5w / 获得-01
            :ARG0 s5a
            :ARG1 (s5j / 机会
                :ARG1-of (s5i / identity-91
                    :ARG2 (s5s / 销售-01
                        :ARG1 (s5ch / 成衣 :ARG1-of (s5de / 设计-01 :ARG0 s5a))
                        :place (s5ld / company :name (s5n5 / name :op1 "罗德与泰勒"))
                        :aspect process))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6d / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6s / 胜出-01
            :companion (s6e / 设计师 :mod (s6c2 / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6j / 机会
            :ARG1-of (s6i / identity-91
                :ARG2 (s6k / 刊登-01
                    :ARG0 (s6g / magazine :name (s6n / name :op1 "美丽佳人"))
                    :aspect process)))
        :op2 (s6q / monetary-quantity
            :quant 25000 :unit (s6y / 美元)
            :ARG1-of (s6p / 提供-01 :ARG0 (s6c / company :name (s6n2 / name :op1 "欧莱雅")))))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 来到-01
        :ARG0 (s7d / 设计师 :quant 16 :unit (s7u / 位))
        :ARG1 (s7y / city :name (s7n / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG1 (s7i / identity-91
            :ARG1 (s7b / 本季)
            :ARG2 (s7z / 赛季 :mod (s7t / 团体))
            :aspect state)
        :ARG2 s7d
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (s7j / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队 :quant 2)
        :temporal (s7e / 事先)
        :mod (s7m / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8d / 设计师 :mod (s8e / 每位))
    :ARG1 (s8w / 为-02
        :ARG0 (s8y / city :name (s8n / name :op1 "纽约"))
        :ARG1 (s8l / 灵感)
        :purpose (s8s / 设计-01
            :ARG0 s8d
            :ARG1 (s8t / 时装
                :quant 1 :unit (s8u / 款)
                :ARG0-of (s8r / 代表-01
                    :ARG1 (s8f / 风格 :topic (s8g / 设计) :possessor s8d)
                    :aspect state))
            :aspect performance)
        :aspect state)
    :place (s8c / 挑战 :mod (s8m / 本次))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9d / 设计师 :part (s9p / 每队))
        :ARG2 (s9q / and
            :op1 (s9b / 预算
                :ARG1-of (s9i / identity-91
                    :ARG2 (s9m / monetary-quantity :quant 1000 :unit (s9y / 美元))))
            :op2 (s9t / 时间
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9u / temporal-quantity :quant 1 :unit (s9n / 天)))))
        :purpose (s9c / 完成-01 :ARG0 s9d :ARG1 (s9w / 作品) :aspect performance)
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9v / 优胜者)
        :ARG1 (s9r / 权
            :mod (s9x / 豁免-01
                :ARG1 (s9e / 淘汰-01
                    :ARG1 s9v
                    :temporal (s9k / 挑战 :mod (s9z / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10d / 设计师 :part (s10p / 每队))
        :ARG1 (s10s / 设计-01
            :ARG0 s10d
            :ARG1 (s10z / 制服 :quant 5 :unit (s10u / 款) :mod (s10g / 工作))
            :affectee (s10j / 俱乐部
                :topic (s10t / 社交 :mod (s10pp / 乒乓))
                :ARG1-of (s10c / 创办-01
                    :ARG0 (s10r / individual-person
                        :name (s10n / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i / identity-91 :ARG2 (s10y / 演员 :mod (s10k / 知名)))))
                :aspect performance)
            :aspect performance)
        :aspect state)
    :op2 (s10b / 包含-01
        :ARG0 s10z
        :ARG1 (s10o / and
            :op1 (s10f1 / 侍应服 :mod (s10m1 / 男))
            :op2 (s10f2 / 侍应服 :mod (s10m2 / 女))
            :op3 (s10f3 / 球童服))
        :aspect state)
    :op3 (s10e / 采用-01
        :ARG0 (s10h / 挑战 :mod (s10m / 本次))
        :ARG1 (s10l / and
            :op1 (s10q1 / 模特儿 :mod (s10w / 女) :quant 3 :unit (s10u2 / 名))
            :op2 (s10q2 / 模特儿 :mod (s10w2 / 男) :quant 2 :unit (s10u3 / 名)))
        :mod (s10v / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11d / 设计师 :part (s11p / 每队))
        :ARG2 (s11q / and
            :op1 (s11b / 预算
                :ARG1-of (s11i / identity-91
                    :ARG2 (s11m / monetary-quantity :quant 500 :unit (s11y / 美元))))
            :op2 (s11t / 时间
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11u / temporal-quantity :quant 1 :unit (s11n / 天)))))
        :purpose (s11c / 完成-01 :ARG0 s11d :ARG1 (s11w / 作品) :aspect performance)
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11v / 优胜者)
        :ARG1 (s11r / 权
            :mod (s11x / 豁免-01
                :ARG1 (s11e / 淘汰-01
                    :ARG1 s11v
                    :temporal (s11k / 挑战 :mod (s11z / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance)
    :op3 (s11s / 作为-02
        :ARG0 (s11o / 设计-01 :ARG0 s11v :mod (s11yy / 优胜) :aspect performance)
        :ARG1 (s11f / 制服
            :mod (s11gg / 工作)
            :possessor (s11cc / company :name (s11n2 / name :op1 "SPiN")))
        :mod (s11bg / 并)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 须-01
        :ARG0 (s12d / 设计师 :part (s12q / 队 :quant 2))
        :ARG1 (s12s / 设计-01
            :ARG0 s12d
            :ARG1 (s12l / 礼服
                :quant 2 :unit (s12u / 款)
                :ARG1-of (s12y / 用作-01
                    :ARG2 (s12z / 宣传-01
                        :ARG1 (s12b / 品牌
                            :topic (s12t / 香水)
                            :possessor s12h
                            :ARG1-of (s12i / identity-91
                                :ARG2 (s12c / company :name (s12n / name :op1 "Surprise"))))
                        :aspect process)
                    :aspect state))
            :affectee (s12h / individual-person :name (s12n2 / name :op1 "海蒂" :op2 "克隆"))
            :aspect performance)
        :aspect state)
    :op2 (s12x2 / 须-01
        :ARG0 (s12d2 / 设计师 :part (s12p / 每队))
        :ARG1 (s12s2 / 设计-01
            :ARG0 s12d2
            :ARG1 (s12o / and
                :op1 (s12l2 / 礼服
                    :quant 4 :unit (s12u2 / 款)
                    :ARG1-of (s12y2 / 用作-01
                        :ARG2 (s12k / 拍摄-01 :ARG1 (s12g / 广告 :mod (s12e / 电视)) :aspect process)
                        :aspect state))
                :op2 (s12l3 / 礼服
                    :quant 2 :unit (s12u3 / 款)
                    :ARG1-of (s12y3 / 用作-01
                        :ARG2 (s12m / 出席-01 :ARG1 (s12f / 发布会 :topic (s12t2 / 香水)) :aspect process)
                        :aspect state)))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13d / 设计师 :part (s13p / 每队))
        :ARG2 (s13q / and
            :op1 (s13b / 预算
                :ARG1-of (s13i / identity-91
                    :ARG2 (s13m / monetary-quantity :quant 1200 :unit (s13y / 美元))))
            :op2 (s13t / 时间
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13u / temporal-quantity :quant 1 :unit (s13n / 天)))))
        :purpose (s13c / 完成-01 :ARG0 s13d :ARG1 (s13w / 作品) :aspect performance)
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13v / 优胜者 :quant 2 :unit (s13z / 位))
        :ARG1 (s13r / 权
            :mod (s13x / 豁免-01
                :ARG1 (s13e / 淘汰-01
                    :ARG1 s13v
                    :temporal (s13k / 挑战 :mod (s13l / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance)
    :op3 (s13s / 穿-01
        :ARG0 (s13o / individual-person :name (s13n2 / name :op1 "海迪"))
        :ARG1 (s13de / 设计 :quant 2 :unit (s13u2 / 款) :mod (s13yy / 优胜))
        :purpose (s13pp / and
            :op1 (s13f / 拍摄-01 :ARG0 s13o :ARG1 (s13g2 / 广告 :mod (s13tv / 电视)) :aspect performance)
            :op2 (s13j / 出席-01 :ARG0 s13o :ARG1 (s13fb / 发布会 :topic (s13xs / 香水)) :aspect performance))
        :mod (s13bf / 分别)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 须-01
    :ARG0 (s14a / 设计师 :part (s14p / 每队))
    :ARG1 (s14o / and
        :op1 (s14z / 作为-01
            :ARG0 (s14h / and
                :op1 (s14f / 花)
                :op2 (s14s / 素材 :mod (s14w / 五金)))
            :ARG1 (s14m / 材料 :place (s14c / 挑战 :mod (s14b / 本次)))
            :aspect state)
        :op2 (s14d / 设计-01
            :ARG0 s14a
            :ARG1 (s14r / 系列
                :quant 1 :unit (s14u / 个)
                :ARG0-of (s14i / 包含-01
                    :ARG1 (s14e / 设计 :quant 6 :unit (s14k / 款))
                    :aspect state))
            :aspect performance))
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15d / 设计师 :part (s15p / 每队))
        :ARG2 (s15q / and
            :op1 (s15b / 预算
                :ARG1-of (s15i / identity-91
                    :ARG2 (s15m / monetary-quantity :quant 2500 :unit (s15y / 美元))))
            :op2 (s15t / 时间
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15u / temporal-quantity :quant 2 :unit (s15n / 天)))))
        :purpose (s15c / 完成-01 :ARG0 s15d :ARG1 (s15w / 作品) :aspect performance)
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15v / 优胜者)
        :ARG1 (s15r / 权
            :mod (s15x / 豁免-01
                :ARG1 (s15e / 淘汰-01
                    :ARG1 s15v
                    :temporal (s15k / 挑战 :mod (s15z / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16o / consecutive
    :op1 (s16x / 选择-01
        :ARG0 (s16d / 设计师
            :possessor (s16t / organization :name (s16n / name :op1 "梦之队")))
        :ARG1 (s16q / 队员
            :quant 2 :unit (s16u / 名)
            :part (s16r / organization :name (s16n2 / name :op1 "保持真我队"))
            :ARG0-of (s16j / 加入-01 :ARG1 s16t :aspect performance))
        :place (s16c / 挑战 :mod (s16m / 本次))
        :reason (s16h / have-mod-91
            :ARG1 (s16p / 人数 :part (s16d2 / 队 :quant 2))
            :ARG2 (s16b / 不均)
            :aspect state)
        :aspect performance)
    :op2 (s16y / 选择-01
        :ARG0 s16t
        :ARG1 (s16a / and
            :op1 (s16l / individual-person :name (s16n3 / name :op1 "Layana"))
            :op2 (s16s / individual-person :name (s16n4 / name :op1 "Stanley")))
        :mod (s16e / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17o / consecutive
    :op1 (s17x / 选择-01
        :ARG0 (s17r / organization :name (s17n / name :op1 "保持真我队"))
        :ARG1 (s17q / 队员
            :quant 1 :unit (s17u / 名)
            :part (s17t / organization :name (s17n2 / name :op1 "梦之队"))
            :ARG0-of (s17j / 加入-01 :ARG1 s17r :aspect performance))
        :mod (s17y / 同样)
        :aspect performance)
    :op2 (s17z / 选择-01
        :ARG0 s17r
        :ARG1 (s17m / individual-person :name (s17n3 / name :op1 "Michelle"))
        :mod (s17e / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18a / 设计师 :part (s18p / 每队))
    :ARG1 (s18s / 设计-01
        :ARG0 s18a
        :ARG1 (s18l / 礼裙
            :quant 1 :unit (s18u / 款)
            :topic (s18w / 晚会 :mod (s18b / 毕业)))
        :manner (s18z / 作为-01
            :ARG0 (s18j / 胶带)
            :ARG1 (s18m / 材料 :place (s18c / 挑战 :mod (s18n / 本次)))
            :aspect state)
        :aspect performance)
    :temporal (s18h / 后
        :op1 (s18r / 选择-01
            :ARG0 (s18d / 设计师
                :mod (s18q / 十强)
                :ARG0-of (s18y / 剩下-01 :aspect state))
            :ARG1 (s18t / 拍档 :possessor s18d)
            :mod (s18e / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19d / 设计师)
        :ARG2 (s19t / 时间
            :ARG0-of (s19z / 不足-01
                :ARG2 (s19u / temporal-quantity :quant 1 :unit (s19n / 天))))
        :purpose (s19c / 完成-01 :ARG0 s19d :ARG1 (s19w / 作品) :aspect performance)
        :place (s19m / 挑战 :mod (s19b / 本次))
        :aspect state)
    :op2 (s19q / 前往-01
        :ARG0 s19d
        :ARG1 (s19p / 晚会
            :mod (s19y / 毕业)
            :place (s19s / 学校 :mod (s19x / 某)))
        :temporal (s19e / 晚上)
        :purpose (s19f / 展示-01
            :ARG0 s19d
            :ARG1 (s19g / 设计-01 :ARG0 s19d)
            :recipient (s19j / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19k / 投选-00
        :ARG0 s19j
        :ARG1 (s19l / 设计 :ARG1-of (s19r / 心爱-01 :ARG0 s19j :aspect state))
        :manner (s19v / 投票-01 :ARG0 s19j :aspect performance)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (s20v / 优胜者 :place (s20c / 挑战 :mod (s20m / 本次)))
    :ARG1 (s20r / 权
        :mod (s20x / 豁免-01
            :ARG1 (s20e / 淘汰-01
                :ARG1 s20v
                :temporal (s20k / 挑战
                    :mod (s20z / 下一场)
                    :ord (s20o / ordinal-entity
                        :value 1 :mod (s20l / 最后) :range (s20b / 本季) :unit (s20u / 个)))
                :aspect process)
            :aspect process))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21x / 须-01
    :ARG0 (s21d / 设计师)
    :ARG1 (s21a / and
        :op1 (s21i / implicit-predicate
            :ARG0 (s21p / 人 :quant 2)
            :ARG2 (s21q / 队 :quant 1))
        :op2 (s21w / 为-02
            :ARG0 (s21m / museum :name (s21n / name :op1 "所罗门" :op2 "R" :op3 "古根汉" :op4 "美术馆"))
            :ARG1 (s21l / 灵感)
            :purpose (s21o / and
                :op1 (s21s / 设计-01
                    :ARG0 s21d
                    :ARG1 (s21b / 布料 :mod (s21h / 花纹))
                    :manner (s21y / 运用-01
                        :ARG0 s21d
                        :ARG1 (s21r / 软件
                            :topic (s21t / 设计 :topic (s21b2 / 布料))
                            :ARG1-of (s21v / 提供-01 :ARG0 (s21c / company :name (s21n2 / name :op1 "惠普公司"))))
                        :aspect performance)
                    :aspect performance)
                :op2 (s21s2 / 设计-01
                    :ARG0 s21d
                    :ARG1 (s21e / and
                        :op1 (s21f / 时装 :mod (s21g / 前卫派) :quant 1 :unit (s21u / 款))
                        :op2 (s21j / 成衣 :quant 1 :unit (s21u2 / 款)))
                    :manner (s21y2 / 运用-01 :ARG0 s21d :ARG1 s21b :aspect performance)
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 22
# sentence level graph:
(s22h / have-91
    :ARG1 (s22d / 设计师 :part (s22p / 每队))
    :ARG2 (s22q / and
        :op1 (s22b / 预算
            :ARG1-of (s22i / identity-91
                :ARG2 (s22m / monetary-quantity :quant 200 :unit (s22y / 美元)))
            :purpose (s22g / 购买-01 :ARG0 s22d :ARG1 (s22l / 布料 :mod (s22o / 其他)) :aspect performance))
        :op2 (s22t / 时间
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22u / temporal-quantity :quant 2 :unit (s22n / 天)))
            :purpose (s22c / 完成-01 :ARG0 s22d :ARG1 (s22w / 作品) :aspect performance)))
    :mod (s22e / 并)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (s23v / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23c / 计算机 :mod (s23b / 笔记本) :quant 1 :unit (s23u / 部))
        :op2 (s23m / monetary-quantity
            :quant 10000 :unit (s23y / 美元)
            :ARG1-of (s23p / 提供-01 :ARG0 (s23h / company :name (s23n / name :op1 "惠普公司")))))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24g / 告知-01
        :ARG1 (s24j / 进行-01
            :ARG0 (s24t / 挑战 :quant (s24q / 所有))
            :manner (s24m / 队制)
            :temporal (s24k / 起 :op1 (s24c / 挑战 :mod (s24n / 本次)))
            :polarity -
            :aspect state)
        :ARG2 (s24d / 设计师
            :mod (s24w / 五强)
            :ARG0-of (s24y / 剩下-01 :aspect state))
        :aspect performance)
    :ARG2 (s24a / and
        :op1 (s24h / have-91
            :ARG1 (s24d2 / 设计师)
            :ARG2 (s24z / 助手
                :topic (s24f / 缝纫)
                :ARG0-of (s24x / 协助-02
                    :ARG1 s24d2
                    :ARG2 (s24o / 完成-01 :ARG0 s24d2 :ARG1 (s24p / 作品) :aspect performance)
                    :aspect state))
            :reason (s24i / identity-91
                :ARG1 (s24b2 / 本季)
                :ARG2 (s24s / 赛季 :mod (s24e / 团体))
                :aspect state)
            :temporal (s24r / 后 :op1 (s24c2 / 挑战))
            :aspect state)
        :op2 (s24i2 / identity-91
            :ARG1 s24z
            :ARG2 (s24d3 / 设计师
                :ARG1-of (s24l / 淘汰-01 :temporal (s24v / 早前) :aspect performance))
            :mod (s24u / 却)
            :aspect state)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25d / 设计-01
        :ARG0 (s25s / 设计师)
        :ARG1 (s25t / 时装
            :quant 1 :unit (s25u / 套)
            :topic (s25c / 封面 :part (s25g / magazine :name (s25n / name :op1 "美丽佳人"))))
        :affectee s25g
        :place (s25m / 挑战 :mod (s25b / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25s2 / 设计师 :mod (s25e / 每位))
        :ARG2 (s25q / and
            :op1 (s25y / 预算
                :ARG1-of (s25i / identity-91
                    :ARG2 (s25mq / monetary-quantity :quant 250 :unit (s25my / 美元))))
            :op2 (s25z / 时间
                :ARG1-of (s25i2 / identity-91
                    :ARG2 (s25tq / temporal-quantity :quant 1 :unit (s25tu / 天)))))
        :purpose (s25w / 完成-01 :ARG0 s25s2 :ARG1 (s25k / 作品) :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26w / 穿-01
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26d / 设计-01 :mod (s26y / 优胜) :aspect performance)
        :aspect performance)
    :op2 (s26k / 刊载-01
        :ARG0 (s26c / 封面
            :part (s26g / magazine
                :name (s26n2 / name :op1 "美丽佳人" :op2 "美国版")
                :mod (s26e / date-entity :year 2013 :month 5)))
        :ARG1 s26d
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x / 须-01
    :ARG0 (s27d / 设计师)
    :ARG1 (s27q / 前往-01
        :ARG0 s27d
        :companion (s27z / 助手 :topic (s27f / 缝纫) :possessor s27d)
        :ARG1 (s27c / 时尚之都
            :place (s27e / continent :name (s27n / name :op1 "欧洲"))
            :ARG1-of (s27i / include-91
                :ARG2 (s27a / and
                    :op1 (s27l / city :name (s27n2 / name :op1 "伦敦"))
                    :op2 (s27p / city :name (s27n3 / name :op1 "巴黎"))
                    :op3 (s27b / city :name (s27n4 / name :op1 "柏林"))
                    :op4 (s27s / city :name (s27n5 / name :op1 "巴塞罗那")))))
        :purpose (s27g / 汲取-01
            :ARG0 s27d
            :ARG1 (s27k / 灵感)
            :purpose (s27h / 设计-01
                :ARG0 s27d
                :ARG1 (s27t / 时装 :mod (s27m / 高级定制) :quant 1 :unit (s27u / 款))
                :aspect performance)
            :aspect performance)
        :mod (s27v / 分别)
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28y / 运用-01
        :ARG0 (s28m / individual-person
            :name (s28n / name :op1 "Michelle")
            :ARG1-of (s28t / 淘汰-01
                :mod (s28x / 险)
                :place (s28c2 / 挑战 :mod (s28s / 上场))
                :aspect performance))
        :ARG1 (s28z / 战
            :mod (s28w / 生死)
            :mod (s28g / 给予-01
                :ARG0 (s28j / 评审们)
                :ARG1 (s28k / 机会 :ord (s28o / ordinal-entity :value 2 :unit (s28u / 次)))
                :ARG2 s28m
                :aspect performance))
        :place (s28c / 挑战 :mod (s28b / 本次))
        :mod (s28e / 同样)
        :aspect performance)
    :op2 (s28h / 须-01
        :ARG0 s28m
        :ARG1 (s28l / 留在-01
            :ARG1 s28m
            :ARG2 (s28p / city :name (s28n2 / name :op1 "纽约市"))
            :purpose (s28f / 找寻-01 :ARG0 s28m :ARG1 (s28i / 灵感) :aspect performance)
            :aspect performance)
        :mod (s28r / 却)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG1 (s29d / 设计师 :mod (s29e / 每位))
    :ARG2 (s29q / and
        :op1 (s29b / 预算
            :ARG1-of (s29i / identity-91
                :ARG2 (s29m / monetary-quantity :quant 1000 :unit (s29y / 美元))))
        :op2 (s29t / 时间
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29u / temporal-quantity :quant 2 :unit (s29n / 天)))))
    :purpose (s29c / 完成-01 :ARG0 s29d :ARG1 (s29w / 作品) :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / identity-91
        :ARG1 (s30c / 挑战 :mod (s30m / 本次))
        :ARG2 (s30c2 / 挑战
            :ord (s30o / ordinal-entity :value 1 :mod (s30l / 最后) :range (s30b / 本季) :unit (s30u / 场)))
        :mod (s30y / 同样)
        :aspect state)
    :op2 (s30x / 选出-01
        :ARG0 (s30j / 评审们)
        :ARG1 (s30d / 设计师
            :ARG0-of (s30g / 晋身-00 :ARG1 (s30z / 时装周) :aspect performance))
        :place s30c
        :mod (s30e / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 须-01
        :ARG0 (s31d / 设计师
            :mod (s31q / 四强)
            :ARG0-of (s31y / 剩下-01 :aspect state))
        :ARG1 (s31s / 设计-01
            :ARG0 s31d
            :ARG1 (s31r / 系列
                :quant 1 :unit (s31u / 个)
                :topic (s31f / 秋装)
                :ARG0-of (s31i / 包含-01
                    :ARG1 (s31e / 设计 :quant 12 :unit (s31k / 款))
                    :aspect state))
            :manner (s31m / 运用-01
                :ARG0 s31d
                :ARG1 (s31b / 预算
                    :ARG1-of (s31i2 / identity-91
                        :ARG2 (s31mq / monetary-quantity :quant 10000 :unit (s31my / 美元))))
                :aspect performance)
            :range (s31n / 内 :op1 (s31t / temporal-quantity :quant 4 :unit (s31v / 月)))
            :aspect performance)
        :aspect state)
    :op2 (s31o / and
        :op1 (s31p / 拜访-01
            :ARG0 (s31g / individual-person :name (s31n2 / name :op1 "提姆·冈恩"))
            :ARG1 s31d
            :manner (s31z / 亲自)
            :aspect performance)
        :op2 (s31c / 指导-02
            :ARG0 s31g
            :ARG1 s31d
            :aspect performance)
        :temporal (s31h / 期间 :op1 (s31w / 工作-01 :ARG0 s31d :aspect activity)))
    :op3 (s31j / have-91
        :ARG1 (s31d2 / 设计师)
        :ARG2 (s31l / 助手
            :topic (s31f2 / 缝纫)
            :ARG0-of (s31h2 / 协助-02
                :ARG1 s31d2
                :ARG2 (s31w2 / 完成-01 :ARG0 s31d2 :ARG1 (s31e2 / 设计) :aspect performance)
                :aspect state))
        :temporal (s31t2 / 后
            :op1 (s31r2 / 回到-01
                :ARG0 s31d2
                :ARG1 (s31y2 / city :name (s31n3 / name :op1 "纽约"))
                :aspect performance))
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 须-01
        :ARG0 (s32d / 设计师 :mod (s32q / 四强))
        :ARG1 (s32s / 展示-01
            :ARG0 s32d
            :ARG1 (s32e / 设计
                :quant 3 :unit (s32u / 款)
                :ARG1-of (s32i / include-91
                    :ARG2 (s32r / 系列 :possessor s32d)))
            :recipient (s32j / 评审们)
            :temporal (s32h / 后
                :op1 (s32c / 回到-01
                    :ARG0 s32d
                    :ARG1 (s32y / city :name (s32n / name :op1 "纽约"))
                    :aspect performance))
            :aspect performance)
        :reason (s32g / 晋身-00
            :ARG0 (s32p / 人 :quant 3)
            :ARG1 (s32z / 时装周)
            :mod (s32o / 只有)
            :aspect performance)
        :aspect state)
    :op2 (s32k / 选出-01
        :ARG0 s32j
        :ARG1 (s32m / 设计师
            :ARG0-of (s32l / 晋身-00 :ARG1 s32z :aspect performance))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 须-01
    :ARG0 (s33a / 设计师 :mod (s33q / 三强))
    :ARG1 (s33o / and
        :op1 (s33c / 继续-01
            :ARG0 s33a
            :ARG1 (s33w / 完成-01
                :ARG0 s33a
                :ARG1 (s33p / 准备-01
                    :ARG1 (s33r / 系列
                        :topic (s33z / 时装周)
                        :mod (s33l / 最后)))
                :aspect performance)
            :manner (s33y / 运用-01
                :ARG0 s33a
                :ARG1 (s33t / 时间 :mod (s33s / 剩下))
                :aspect performance)
            :aspect performance)
        :op2 (s33u / 试衣-01
            :ARG0 s33a
            :affectee (s33m / 模特儿)
            :aspect performance)
        :op3 (s33d / 讨论-01
            :ARG0 s33a
            :companion (s33g / 造型师)
            :ARG1 (s33e / 设计 :topic (s33h / and :op1 (s33f / 发型) :op2 (s33k / 化妆)))
            :aspect performance)
        :op4 (s33j / 展示-01
            :ARG0 s33a
            :ARG1 (s33v / 系列 :topic (s33b / 时装) :possessor s33a)
            :place s33z
            :temporal (s33n / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34d / 点出-01
        :ARG0 (s34j / 评审们)
        :ARG1 (s34o / and
            :op1 (s34y / 优点 :part (s34x / 系列 :possessor s34j))
            :op2 (s34z / 缺点 :part s34x))
        :temporal (s34l / 最后)
        :aspect performance)
    :op2 (s34k / 选出-01
        :ARG0 s34j
        :ARG1 (s34c / 冠军 :possessor (s34b / 本季))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i / identity-91
        :ARG1 (s35b / 本集)
        :ARG2 (s35r / 回顾-01
            :ARG1 (s35m / implicit-argument
                :ord (s35o / ordinal-entity :value 11 :unit (s35u / 季)))
            :aspect state)
        :aspect state)
    :op2 (s35h / 回顾-01
        :ARG0 (s35d / 设计师
            :quant (s35q / 所有)
            :ord (s35o2 / ordinal-entity :value 11 :unit (s35u2 / 季)))
        :ARG1 (s35w / 往事 :mod (s35s / 本季))
        :companion (s35e / 编辑
            :topic (s35f / 时尚)
            :mod (s35g / 高级)
            :part (s35k / magazine :name (s35n / name :op1 "美丽佳人")))
        :manner (s35y / 一同)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1i)
               (document-creation-time :before s1p)
               (document-creation-time :depends-on s1d)
               (s1d :overlap s1p)
               (s1i :overlap s1p)
               (document-creation-time :before s2y)
               (s2y :overlap s2i)
               (s2y :overlap s2j)
               (document-creation-time :before s3i)
               (s3i :overlap s3d)
               (s3i :overlap s3r)
               (s3i :overlap s3j)
               (document-creation-time :before s4z)
               (document-creation-time :before s5d)
               (s5d :overlap s5w)
               (document-creation-time :before s6d)
               (document-creation-time :before s7a)
               (s7l :before s7g)
               (s7g :overlap s7f)
               (document-creation-time :before s8x)
               (s8x :overlap s8s)
               (document-creation-time :before s9h)
               (s9h :overlap s9c)
               (s9h :before s9g)
               (document-creation-time :before s10x)
               (s10x :overlap s10s)
               (s10x :overlap s10b)
               (s10x :overlap s10e)
               (document-creation-time :before s11h)
               (s11h :before s11g)
               (s11g :before s11s)
               (document-creation-time :before s12x)
               (document-creation-time :before s12x2)
               (document-creation-time :before s13h)
               (s13h :before s13g)
               (s13g :before s13s)
               (document-creation-time :before s14x)
               (s14x :overlap s14d)
               (document-creation-time :before s15h)
               (s15h :before s15g)
               (document-creation-time :before s16x)
               (s16x :before s16y)
               (s16x :overlap s16j)
               (document-creation-time :before s17x)
               (s17x :before s17z)
               (document-creation-time :before s18x)
               (s18r :before s18x)
               (s18x :overlap s18s)
               (document-creation-time :before s19h)
               (s19h :overlap s19c)
               (s19h :before s19q)
               (s19q :before s19k)
               (document-creation-time :before s20g)
               (document-creation-time :before s21x)
               (s21x :overlap s21s)
               (document-creation-time :before s22h)
               (document-creation-time :before s23g)
               (document-creation-time :before s24b)
               (s24g :before s24h)
               (document-creation-time :before s25a)
               (s25d :overlap s25h)
               (document-creation-time :before s26a)
               (s26w :overlap s26k)
               (document-creation-time :before s27x)
               (s27q :before s27g)
               (s27g :before s27h)
               (document-creation-time :before s28a)
               (s28y :overlap s28h)
               (document-creation-time :before s29h)
               (document-creation-time :before s30a)
               (s30i :overlap s30x)
               (document-creation-time :before s31a)
               (s31x :overlap s31o)
               (s31x :before s31j)
               (document-creation-time :before s32a)
               (s32c :before s32s)
               (s32s :before s32k)
               (document-creation-time :before s33x)
               (s33c :before s33j)
               (document-creation-time :before s34a)
               (s34d :before s34k)
               (document-creation-time :before s35a)
               (s35i :overlap s35h))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1p)
            (author :full-affirmative s1y)
            (author :full-affirmative s1k)
            (author :full-affirmative s2y)
            (author :full-affirmative s2i)
            (author :full-affirmative s2j)
            (author :full-affirmative s3i)
            (author :full-affirmative s3d)
            (author :full-affirmative s3r)
            (author :full-affirmative s3j)
            (author :full-affirmative s4z)
            (author :neutral-affirmative s5d)
            (author :neutral-affirmative s5w)
            (author :full-affirmative s5y)
            (author :neutral-affirmative s6d)
            (author :full-affirmative s6k)
            (author :full-affirmative s7l)
            (author :full-affirmative s7g)
            (s7g :full-affirmative s7i)
            (author :full-affirmative s7f)
            (author :full-affirmative s8x)
            (s8x :unspecified s8w)
            (s8x :unspecified s8s)
            (author :full-affirmative s9h)
            (author :full-affirmative s9g)
            (author :full-affirmative s9c)
            (author :full-affirmative s10x)
            (s10x :unspecified s10s)
            (author :full-affirmative s10b)
            (author :full-affirmative s10e)
            (author :full-affirmative s11h)
            (author :full-affirmative s11g)
            (author :full-affirmative s11s)
            (author :full-affirmative s11c)
            (author :full-affirmative s12x)
            (s12x :unspecified s12s)
            (author :full-affirmative s12x2)
            (s12x2 :unspecified s12s2)
            (author :full-affirmative s13h)
            (author :full-affirmative s13g)
            (author :full-affirmative s13s)
            (author :full-affirmative s13c)
            (author :full-affirmative s14x)
            (s14x :unspecified s14z)
            (s14x :unspecified s14d)
            (author :full-affirmative s15h)
            (author :full-affirmative s15g)
            (author :full-affirmative s15c)
            (author :neutral-affirmative s16x)
            (author :full-affirmative s16j)
            (author :full-affirmative s16h)
            (author :full-affirmative s16y)
            (author :neutral-affirmative s17x)
            (author :full-affirmative s17j)
            (author :full-affirmative s17z)
            (author :full-affirmative s18x)
            (s18x :unspecified s18s)
            (s18x :unspecified s18z)
            (author :full-affirmative s18r)
            (author :full-affirmative s19h)
            (author :full-affirmative s19c)
            (author :full-affirmative s19q)
            (author :full-affirmative s19f)
            (author :full-affirmative s19k)
            (author :full-affirmative s19v)
            (author :full-affirmative s19r)
            (author :full-affirmative s20g)
            (author :full-affirmative s21x)
            (s21x :unspecified s21w)
            (s21x :unspecified s21s)
            (s21x :unspecified s21s2)
            (author :full-affirmative s22h)
            (author :full-affirmative s22g)
            (author :full-affirmative s22c)
            (author :full-affirmative s23g)
            (author :full-affirmative s24g)
            (author :full-negative s24j)
            (author :full-affirmative s24h)
            (author :full-affirmative s24i)
            (author :full-affirmative s24x)
            (author :full-affirmative s24i2)
            (author :full-affirmative s25d)
            (author :full-affirmative s25h)
            (author :full-affirmative s25w)
            (author :full-affirmative s26w)
            (author :full-affirmative s26k)
            (author :full-affirmative s27x)
            (s27x :unspecified s27q)
            (s27x :unspecified s27g)
            (s27x :unspecified s27h)
            (author :full-affirmative s28y)
            (author :full-affirmative s28t)
            (author :full-affirmative s28g)
            (author :full-affirmative s28h)
            (s28h :unspecified s28l)
            (s28h :unspecified s28f)
            (author :full-affirmative s29h)
            (author :full-affirmative s29c)
            (author :full-affirmative s30i)
            (author :full-affirmative s30x)
            (author :neutral-affirmative s30g)
            (author :full-affirmative s31x)
            (s31x :unspecified s31s)
            (s31x :unspecified s31m)
            (author :full-affirmative s31p)
            (author :full-affirmative s31c)
            (author :full-affirmative s31w)
            (author :full-affirmative s31j)
            (author :full-affirmative s31r2)
            (author :full-affirmative s32x)
            (s32x :unspecified s32s)
            (author :full-affirmative s32g)
            (author :full-affirmative s32c)
            (author :full-affirmative s32k)
            (author :neutral-affirmative s32l)
            (author :full-affirmative s33x)
            (s33x :unspecified s33c)
            (s33x :unspecified s33u)
            (s33x :unspecified s33d)
            (s33x :unspecified s33j)
            (author :full-affirmative s34d)
            (author :full-affirmative s34k)
            (author :full-affirmative s35i)
            (author :full-affirmative s35r)
            (author :full-affirmative s35h))
    :coref ((s2a :same-entity s3a)
            (s3a :same-entity s4b)
            (s4b :same-entity s7b)
            (s7b :same-entity s8m)
            (s3s :same-entity s4s)
            (s4s :same-entity s7d)
            (s7d :same-entity s8d)
            (s8d :same-entity s9d)
            (s3h :same-entity s12h)
            (s12h :same-entity s13o)
            (s3x :same-entity s5g)
            (s5g :same-entity s6g)
            (s6g :same-entity s25g)
            (s25g :same-entity s26g)
            (s26g :same-entity s35k)
            (s5hp :same-entity s21c)
            (s21c :same-entity s23h)
            (s5ol :same-entity s6c)
            (s16t :same-entity s17t)
            (s16r :same-entity s17r)
            (s3t :same-entity s31g)
            (s17m :same-entity s28m)
            (s3k :same-entity s28j)
            (s28j :same-entity s30j)
            (s30j :same-entity s32j)
            (s32j :same-entity s34j)
            (s24z :same-entity s27z)
            (s27z :same-entity s31l)
            (s30z :same-entity s32z)
            (s7y :same-entity s28p)
            (s28p :same-entity s31y2)
            (s8c :same-entity s10h)
            (s10h :same-entity s14c)
            (s9v :same-entity s11v)
            (s9e :same-event s11e)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / show
        :name (s1n / name :op1 "天桥" :op2 "骄子")
        :ord (s1o / ordinal-entity :value 11 :unit (s1u / 季))
        :ARG0-of (s1p / 首播-01
            :place (s1c / country :name (s1n2 / name :op1 "美国"))
            :temporal (s1t / date-entity :year 2013 :month 1 :day 24)
            :aspect performance))
    :ARG2 (s1j / 节目
        :mod (s1k / 实境)
        :mod (s1m / 竞赛-01 :aspect performance)
        :ARG0-of (s1g / 有关-01
            :ARG1 (s1d / 设计-01 :ARG1 (s1s / 时装) :aspect process)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 有别-01
        :ARG0 (s2b / 本季)
        :ARG1 (s2g / 各季 :temporal (s2e / 以往))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2b
        :ARG2 (s2s / 赛季 :mod (s2t / 团体))
        :aspect state)
    :op3 (s2j / 进行-01
        :ARG0 (s2c / 挑战赛 :quant (s2q / 所有))
        :manner (s2f / 形式 :mod (s2d / 队制))
        :mod (s2m / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3h / 主持人 :possessor (s3b / 本季))
        :ARG2 (s3p / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3i2 / identity-91
                :ARG2 (s3m / 名模 :mod (s3u / 超级))
                :aspect state))
        :mod (s3s / 同样)
        :aspect state)
    :op2 (s3d / 担任-01
        :ARG0 s3p
        :ARG1 (s3r / 评审 :mod (s3c / 常座))
        :companion (s3z / 总监
            :topic (s3k / 专栏 :topic (s3sh / 时尚))
            :ARG3-of (s3o / have-org-role-91
                :ARG2 (s3g / magazine
                    :name (s3n2 / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))))
        :aspect performance)
    :op3 (s3q / and
        :op1 (s3t / 取代-01
            :ARG0 (s3e / 设计师)
            :ARG1 (s3x / individual-person :name (s3n3 / name :op1 "迈可·寇斯"))
            :ARG2 (s3w / 位置 :topic (s3r2 / 评审 :mod (s3c2 / 常座)))
            :temporal (s3f / 起 :op1 s3b)
            :aspect performance)
        :op2 (s3j / identity-91
            :ARG1 (s3y / individual-person :name (s3n4 / name :op1 "提姆·冈恩"))
            :ARG2 (s3v / 顾问
                :ARG0-of (s3z2 / 指导-02 :ARG1 s3e :aspect state))
            :mod (s3k2 / 却)
            :aspect state)))

# ::snt 4
# sentence level graph:
(s4c / 争取-01
    :ARG0 (s4d / 设计师 :quant 16 :unit (s4u / 位))
    :ARG1 (s4t / 头衔 :mod (s4g / 冠军))
    :temporal (s4b / 本季)
    :aspect activity)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5g / 得到-01
        :ARG0 (s5d / 设计师 :mod (s5m / 冠军))
        :ARG1 (s5l / and
            :op1 (s5z / 专访-01
                :mod (s5te / 特别)
                :place (s5n / 内页
                    :part (s5mg / magazine :name (s5n1 / name :op1 "美丽佳人")))
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name :op1 "Lexus" :op2 "GS" :op3 "汽车")
                :quant 1
                :unit (s5u / 辆)
                :mod (s5y / date-entity :year 2013))
            :op3 (s5k / and
                :op1 (s5t / 科技)
                :op2 (s5e / 设备)
                :ARG1-of (s5r / 提供-01
                    :ARG0 (s5h / company :name (s5n3 / name :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5w / 价值-01
                    :ARG1 (s5q / monetary-quantity :quant 50000 :unit (s5us / 美元))
                    :aspect state))
            :op4 (s5c / 创业金
                :ARG1-of (s5r2 / 提供-01
                    :ARG0 (s5o / company :name (s5n4 / name :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i / identity-91
                    :ARG2 (s5q2 / monetary-quantity :quant 100000 :unit (s5us2 / 美元))
                    :aspect state)))
        :aspect performance)
    :op2 (s5h2 / 获得-01
        :ARG0 s5d
        :ARG1 (s5j / 机会
            :ARG1-of (s5i2 / identity-91
                :ARG2 (s5x / 销售-01
                    :ARG0 (s5lt / company :name (s5n5 / name :op1 "罗德与泰勒"))
                    :ARG1 (s5ch / 成衣
                        :ARG1-of (s5sj / 设计-01 :ARG0 s5d :aspect performance))
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6g / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w / 胜出-01
            :companion (s6d / 设计师 :mod (s6c / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6j / 机会
            :ARG1-of (s6i / identity-91
                :ARG2 (s6k / 刊登-01
                    :ARG0 (s6mg / magazine :name (s6n / name :op1 "美丽佳人"))
                    :aspect process)
                :aspect state))
        :op2 (s6q / monetary-quantity
            :quant 25000
            :unit (s6u / 美元)
            :ARG1-of (s6t / 提供-01
                :ARG0 (s6o / company :name (s6n2 / name :op1 "欧莱雅"))
                :aspect performance)))
    :mod (s6b / 并)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 来到-01
        :ARG0 (s7d / 设计师 :quant 16 :unit (s7u / 位))
        :ARG1 (s7y / city :name (s7n / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7t / 告知-01
        :ARG1 (s7i / identity-91
            :ARG1 (s7b / 本季)
            :ARG2 (s7s / 赛季 :mod (s7g / 团体))
            :aspect state)
        :ARG2 s7d
        :mod (s7m / 并)
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (s7z / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队 :quant 2)
        :temporal (s7e / 事先)
        :mod (s7m2 / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8d / 设计师 :mod (s8m / 每位))
    :ARG1 (s8w / 为-02
        :ARG0 (s8y / city :name (s8n / name :op1 "纽约"))
        :ARG1 (s8l / 灵感)
        :purpose (s8s / 设计-01
            :ARG0 s8d
            :ARG1 (s8f / 时装
                :quant 1
                :unit (s8u / 款)
                :ARG0-of (s8r / 代表-01
                    :ARG1 (s8g / 风格 :mod (s8e / 设计) :possessor s8d)
                    :aspect state))
            :place (s8c / 挑战 :mod (s8b / 本次))
            :aspect performance)
        :aspect state)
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
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9q2 / temporal-quantity :quant 1 :unit (s9u2 / 天))
                    :aspect state)))
        :purpose (s9c / 完成-01 :ARG0 s9d :ARG1 (s9w / 作品) :aspect performance)
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9v / 优胜者)
        :ARG1 (s9r / 权
            :mod (s9x / 豁免-01
                :ARG1 (s9e / 淘汰-01
                    :ARG1 s9v
                    :place (s9k / 挑战 :mod (s9n / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10d / 设计师 :part (s10t / 每队))
        :ARG1 (s10s / 设计-01
            :ARG0 s10d
            :ARG1 (s10z / 制服
                :quant 5
                :unit (s10u / 款)
                :mod (s10w / 工作)
                :ARG0-of (s10b / 包含-01
                    :ARG1 (s10l / and
                        :op1 (s10f1 / 侍应服 :mod (s10m1 / 男))
                        :op2 (s10f2 / 侍应服 :mod (s10m2 / 女))
                        :op3 (s10f3 / 球童服))
                    :aspect state))
            :affectee (s10c / 俱乐部
                :topic (s10so / 社交 :mod (s10p / 乒乓))
                :ARG1-of (s10v / 创办-01
                    :ARG0 (s10e / individual-person
                        :name (s10n / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i / identity-91
                            :ARG2 (s10y / 演员 :mod (s10k / 知名))
                            :aspect state))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s10m / 采用-01
        :ARG0 (s10ch / 挑战 :mod (s10bn / 本次))
        :ARG1 (s10g / and
            :op1 (s10mt1 / 模特儿 :mod (s10w1 / 女) :quant 3 :unit (s10u1 / 名))
            :op2 (s10mt2 / 模特儿 :mod (s10w2 / 男) :quant 2 :unit (s10u2 / 名)))
        :mod (s10bi / 并)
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
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11q2 / temporal-quantity :quant 1 :unit (s11u2 / 天))
                    :aspect state)))
        :purpose (s11c / 完成-01 :ARG0 s11d :ARG1 (s11w / 作品) :aspect performance)
        :aspect state)
    :op2 (s11b2 / and
        :op1 (s11g / 获得-01
            :ARG0 (s11v / 优胜者)
            :ARG1 (s11r / 权
                :mod (s11x / 豁免-01
                    :ARG1 (s11e / 淘汰-01
                        :ARG1 s11v
                        :place (s11k / 挑战 :mod (s11n / 下一场))
                        :aspect process)
                    :aspect process))
            :aspect performance)
        :op2 (s11z2 / 作为-01
            :ARG1 (s11s / 设计-01 :ARG0 s11v :mod (s11o / 优胜) :aspect state)
            :ARG2 (s11f / 制服
                :mod (s11w2 / 工作)
                :possessor (s11co / company :name (s11n2 / name :op1 "SPiN")))
            :mod (s11m / 并)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 须-01
        :ARG0 (s12d / 设计师 :part (s12q / 队 :quant 2))
        :ARG1 (s12s / 设计-01
            :ARG0 s12d
            :ARG1 (s12l / 礼服
                :quant 2
                :unit (s12u / 款)
                :ARG1-of (s12y / 用作-01
                    :ARG2 (s12p / 宣传-01
                        :ARG0 (s12h / individual-person :name (s12n / name :op1 "海蒂·克隆"))
                        :ARG1 (s12b / company
                            :name (s12n2 / name :op1 "Surprise")
                            :topic (s12x2 / 香水)
                            :possessor s12h)
                        :aspect process)
                    :aspect state))
            :affectee s12h
            :aspect performance)
        :aspect state)
    :op2 (s12x3 / 须-01
        :ARG0 (s12d2 / 设计师 :part (s12t / 每队))
        :ARG1 (s12s2 / 设计-01
            :ARG0 s12d2
            :ARG1 (s12c / and
                :op1 (s12l2 / 礼服
                    :quant 4
                    :unit (s12u2 / 款)
                    :ARG1-of (s12y2 / 用作-01
                        :ARG2 (s12p2 / 拍摄-01
                            :ARG1 (s12g / 广告 :mod (s12e / 电视)))
                        :aspect state))
                :op2 (s12l3 / 礼服
                    :quant 2
                    :unit (s12u3 / 款)
                    :ARG1-of (s12y3 / 用作-01
                        :ARG2 (s12p3 / 出席-01
                            :ARG1 (s12f / 发布会 :topic (s12x4 / 香水)))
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
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13q2 / temporal-quantity :quant 1 :unit (s13u2 / 天))
                    :aspect state)))
        :purpose (s13c / 完成-01 :ARG0 s13d :ARG1 (s13w / 作品) :aspect performance)
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13v / 优胜者 :quant 2 :unit (s13u3 / 位))
        :ARG1 (s13r / 权
            :mod (s13x / 豁免-01
                :ARG1 (s13e / 淘汰-01
                    :ARG1 s13v
                    :place (s13k / 挑战 :mod (s13n / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance)
    :op3 (s13w2 / 穿-01
        :ARG0 (s13hh / individual-person :name (s13n2 / name :op1 "海迪"))
        :ARG1 (s13s / 设计 :quant 2 :unit (s13u4 / 款) :mod (s13o / 优胜))
        :purpose (s13p / and
            :op1 (s13p1 / 拍摄-01
                :ARG0 s13hh
                :ARG1 (s13g2 / 广告 :mod (s13e2 / 电视))
                :aspect performance)
            :op2 (s13p2 / 出席-01
                :ARG0 s13hh
                :ARG1 (s13f / 发布会 :topic (s13x2 / 香水))
                :aspect performance))
        :mod (s13m / 分别)
        :mod (s13bi / 并)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 须-01
    :ARG0 (s14d / 设计师 :part (s14t / 每队))
    :ARG1 (s14s / 设计-01
        :ARG0 s14d
        :ARG1 (s14z / 系列
            :quant 1
            :unit (s14u / 个)
            :ARG0-of (s14b / 包含-01
                :ARG1 (s14e / 设计 :quant 6 :unit (s14u2 / 款))
                :aspect state))
        :manner (s14w / 作为-01
            :ARG0 s14d
            :ARG1 (s14a / and
                :op1 (s14h / 花)
                :op2 (s14su / 素材 :mod (s14wj / 五金)))
            :ARG2 (s14m / 材料 :place (s14c / 挑战 :mod (s14n / 本次)))
            :aspect state)
        :aspect performance)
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
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15q2 / temporal-quantity :quant 2 :unit (s15u2 / 天))
                    :aspect state)))
        :purpose (s15c / 完成-01 :ARG0 s15d :ARG1 (s15w / 作品) :aspect performance)
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15v / 优胜者)
        :ARG1 (s15r / 权
            :mod (s15x / 豁免-01
                :ARG1 (s15e / 淘汰-01
                    :ARG1 s15v
                    :place (s15k / 挑战 :mod (s15n / 下一场))
                    :aspect process)
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16c / 选择-01
        :ARG0 (s16d / 设计师
            :part (s16m / organization :name (s16n / name :op1 "梦之队")))
        :ARG1 (s16y / 队员
            :quant 2
            :unit (s16u / 名)
            :part (s16t / organization :name (s16n2 / name :op1 "保持真我队"))
            :ARG0-of (s16j / 加入-01 :ARG1 s16m :aspect performance))
        :reason (s16h / have-mod-91
            :ARG1 (s16r / 人数 :part (s16q / 队 :quant 2))
            :ARG2 (s16b / 不均)
            :aspect state)
        :place (s16ch / 挑战 :mod (s16bn / 本次))
        :aspect performance)
    :op2 (s16c2 / 选择-01
        :ARG0 s16m
        :ARG1 (s16e / and
            :op1 (s16p1 / individual-person :name (s16n3 / name :op1 "Layana"))
            :op2 (s16p2 / individual-person :name (s16n4 / name :op1 "Stanley")))
        :mod (s16k / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / consecutive
    :op1 (s17c / 选择-01
        :ARG0 (s17t / organization :name (s17n / name :op1 "保持真我队"))
        :ARG1 (s17y / 队员
            :quant 1
            :unit (s17u / 名)
            :part (s17m / organization :name (s17n2 / name :op1 "梦之队"))
            :ARG0-of (s17j / 加入-01 :ARG1 s17t :aspect performance))
        :mod (s17s / 同样)
        :mod (s17b / 并)
        :aspect performance)
    :op2 (s17c2 / 选择-01
        :ARG0 s17t
        :ARG1 (s17p / individual-person :name (s17n3 / name :op1 "Michelle"))
        :mod (s17k / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18d / 设计师 :part (s18t / 每队))
    :ARG1 (s18s / 设计-01
        :ARG0 s18d
        :ARG1 (s18l / 礼裙
            :quant 1
            :unit (s18u / 款)
            :topic (s18w / 晚会 :mod (s18b / 毕业)))
        :manner (s18z / 作为-01
            :ARG0 s18d
            :ARG1 (s18j / 胶带)
            :ARG2 (s18m / 材料 :place (s18c / 挑战 :mod (s18n / 本次)))
            :aspect state)
        :temporal (s18h / 后
            :op1 (s18r / 选择-01
                :ARG0 (s18d2 / 设计师
                    :mod (s18q / 十强)
                    :ARG0-of (s18y / 剩下-01 :aspect state))
                :ARG1 (s18p / 拍档 :possessor s18d2)
                :frequency (s18f / 重新)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19d / 设计师)
        :ARG2 (s19z / 时间
            :ARG0-of (s19b / 不足-01
                :ARG2 (s19q / temporal-quantity :quant 1 :unit (s19u / 天))
                :aspect state))
        :purpose (s19c / 完成-01 :ARG0 s19d :ARG1 (s19w / 作品) :aspect performance)
        :place (s19ch / 挑战 :mod (s19n / 本次))
        :aspect state)
    :op2 (s19f / 前往-01
        :ARG0 s19d
        :ARG1 (s19p / 晚会
            :mod (s19m / 毕业)
            :place (s19s / 学校 :mod (s19x / 某)))
        :temporal (s19e / 晚上)
        :purpose (s19y / 展示-01
            :ARG0 s19d
            :ARG1 (s19sj / 设计 :possessor s19d)
            :recipient (s19g / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19t / 投选-00
        :ARG0 s19g
        :ARG1 (s19sj2 / 设计-01
            :ARG0 s19d
            :ARG1-of (s19xa / 心爱-01 :ARG0 s19g :aspect state))
        :manner (s19v / 投票-01 :ARG0 s19g :aspect performance)
        :mod (s19bi / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (s20v / 优胜者 :place (s20c / 挑战 :mod (s20b / 本次)))
    :ARG1 (s20r / 权
        :mod (s20x / 豁免-01
            :ARG1 (s20e / 淘汰-01
                :ARG1 s20v
                :place (s20k / 挑战
                    :mod (s20n / 下一场)
                    :ord (s20o / ordinal-entity
                        :value 1
                        :mod (s20z / 最后)
                        :range (s20s / 本季)
                        :unit (s20u / 场)))
                :aspect process)
            :aspect process))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 须-01
        :ARG0 (s21d / 设计师)
        :ARG1 (s21i / implicit-predicate
            :ARG0 (s21p / 人 :quant 2)
            :ARG2 (s21q / 队 :quant 1))
        :aspect state)
    :op2 (s21x2 / 须-01
        :ARG0 (s21d2 / 设计师 :part (s21t / 每队))
        :ARG1 (s21b / and
            :op1 (s21w / 为-02
                :ARG0 (s21m / museum :name (s21n / name :op1 "所罗门·R·古根汉美术馆"))
                :ARG1 (s21l / 灵感)
                :purpose (s21s / 设计-01
                    :ARG0 s21d2
                    :ARG1 (s21f / 布料 :mod (s21h / 花纹))
                    :manner (s21y / 运用-01
                        :ARG0 s21d2
                        :ARG1 (s21r / 软件
                            :topic (s21g / 设计 :topic (s21bl / 布料))
                            :ARG1-of (s21v / 提供-01
                                :ARG0 (s21c / company :name (s21n2 / name :op1 "惠普公司"))
                                :aspect performance))
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :op2 (s21y2 / 运用-01
                :ARG0 s21d2
                :ARG1 s21f
                :purpose (s21s2 / 设计-01
                    :ARG0 s21d2
                    :ARG1 (s21e / and
                        :op1 (s21z / 时装 :mod (s21qy / 前卫派) :quant 1 :unit (s21u / 款))
                        :op2 (s21cy / 成衣 :quant 1 :unit (s21u2 / 款)))
                    :aspect performance)
                :mod (s21m2 / 并)
                :aspect performance))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22h / have-91
    :ARG1 (s22d / 设计师 :part (s22t / 每队))
    :ARG2 (s22b / and
        :op1 (s22y / 预算
            :ARG1-of (s22i / identity-91
                :ARG2 (s22q / monetary-quantity :quant 200 :unit (s22u / 美元))
                :aspect state)
            :purpose (s22g / 购买-01
                :ARG0 s22d
                :ARG1 (s22f / 布料 :mod (s22o / 其他))
                :aspect performance))
        :op2 (s22z / 时间
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22q2 / temporal-quantity :quant 2 :unit (s22u2 / 天))
                :aspect state)))
    :purpose (s22c / 完成-01 :ARG0 s22d :ARG1 (s22w / 作品) :aspect performance)
    :mod (s22m / 并)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (s23v / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23c / 计算机 :mod (s23b / 笔记本) :quant 1 :unit (s23u / 部))
        :op2 (s23q / monetary-quantity
            :quant 10000
            :unit (s23u2 / 美元)
            :ARG1-of (s23t / 提供-01
                :ARG0 (s23h / company :name (s23n / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24g / 告知-01
        :ARG1 (s24j / 进行-01
            :ARG0 (s24c / 挑战 :quant (s24q / 所有))
            :manner (s24f / 形式 :mod (s24d / 队制))
            :temporal (s24y / 起 :op1 (s24ch / 挑战 :mod (s24n / 本次)))
            :polarity -
            :aspect state)
        :ARG2 (s24s / 设计师
            :mod (s24w / 五强)
            :ARG0-of (s24x / 剩下-01 :aspect state))
        :aspect performance)
    :ARG2 (s24a / and
        :op1 (s24h / 协助-02
            :ARG0 (s24z / 助手 :topic (s24k / 缝纫))
            :ARG1 (s24d2 / 设计师)
            :ARG2 (s24c2 / 完成-01 :ARG0 s24d2 :ARG1 (s24w2 / 作品) :aspect performance)
            :temporal (s24ch2 / 挑战 :mod (s24r / 其后))
            :reason (s24i / identity-91
                :ARG1 (s24bj / 本季)
                :ARG2 (s24sj / 赛季 :mod (s24t / 团体))
                :aspect state)
            :aspect performance)
        :op2 (s24i2 / identity-91
            :ARG1 s24z
            :ARG2 (s24d3 / 设计师
                :ARG1-of (s24e / 淘汰-01 :temporal (s24zq / 早前) :aspect performance))
            :mod (s24qu / 却)
            :aspect state)))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25s / 设计-01
        :ARG0 (s25d / 设计师)
        :affectee (s25m / magazine :name (s25n / name :op1 "美丽佳人"))
        :ARG1 (s25f / 时装
            :quant 1
            :unit (s25u / 套)
            :mod (s25fm / 封面 :part (s25z / 杂志)))
        :place (s25c / 挑战 :mod (s25b / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25d2 / 设计师 :mod (s25e / 每位))
        :ARG2 (s25b2 / and
            :op1 (s25y / 预算
                :ARG1-of (s25i / identity-91
                    :ARG2 (s25q / monetary-quantity :quant 250 :unit (s25u2 / 美元))
                    :aspect state))
            :op2 (s25z2 / 时间
                :ARG1-of (s25i2 / identity-91
                    :ARG2 (s25q2 / temporal-quantity :quant 1 :unit (s25u3 / 天))
                    :aspect state)))
        :purpose (s25c2 / 完成-01 :ARG0 s25d2 :ARG1 (s25w / 作品) :aspect performance)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26c / 穿-01
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26d / 设计 :mod (s26y / 优胜))
        :aspect performance)
    :op2 (s26k / 刊载-01
        :ARG0 (s26f / 封面
            :part (s26m / magazine
                :name (s26n2 / name :op1 "美丽佳人" :op2 "美国版")
                :temporal (s26t / date-entity :year 2013 :month 5)))
        :ARG1 s26d
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x / 须-01
    :ARG0 (s27d / 设计师)
    :ARG1 (s27f / 前往-01
        :ARG0 s27d
        :companion (s27z / 助手 :topic (s27k / 缝纫) :possessor s27d)
        :ARG1 (s27c / 时尚之都
            :place (s27e / continent :name (s27n / name :op1 "欧洲"))
            :ARG1-of (s27i / include-91
                :ARG2 (s27a / and
                    :op1 (s27c1 / city :name (s27n1 / name :op1 "伦敦"))
                    :op2 (s27c2 / city :name (s27n2 / name :op1 "巴黎"))
                    :op3 (s27c3 / city :name (s27n3 / name :op1 "柏林"))
                    :op4 (s27c4 / city :name (s27n4 / name :op1 "巴塞罗那")))))
        :purpose (s27q / 汲取-01
            :ARG0 s27d
            :ARG1 (s27l / 灵感)
            :purpose (s27s / 设计-01
                :ARG0 s27d
                :ARG1 (s27h / 时装
                    :quant 1
                    :unit (s27u / 款)
                    :mod (s27o / 定制 :mod (s27g / 高级)))
                :aspect performance)
            :aspect performance)
        :mod (s27m / 分别)
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28i / identity-91
        :ARG1 (s28c / 挑战 :mod (s28b / 本次))
        :ARG2 (s28s / 生死战
            :ARG1-of (s28y / 运用-01
                :ARG0 (s28m / individual-person
                    :name (s28n / name :op1 "Michelle")
                    :ARG1-of (s28e / 淘汰-01
                        :temporal (s28ch / 挑战 :mod (s28sc / 上场))
                        :mod (s28x2 / 险)
                        :aspect performance))
                :aspect performance)
            :ARG1-of (s28g / 给予-01
                :ARG0 (s28r / 评审们)
                :ARG1 (s28j / 机会
                    :ord (s28o / ordinal-entity :value 2 :unit (s28u / 次)))
                :ARG2 s28m
                :aspect performance))
        :mod (s28t / 同样)
        :aspect state)
    :op2 (s28x / 须-01
        :ARG0 s28m
        :ARG1 (s28l / 留-01
            :ARG0 s28m
            :ARG1 (s28d / city :name (s28n2 / name :op1 "纽约市"))
            :purpose (s28f / 找寻-01
                :ARG0 s28m
                :ARG1 (s28ln / 灵感)
                :aspect performance)
            :aspect performance)
        :mod (s28q / 却)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG1 (s29d / 设计师 :mod (s29e / 每位))
    :ARG2 (s29b / and
        :op1 (s29y / 预算
            :ARG1-of (s29i / identity-91
                :ARG2 (s29q / monetary-quantity :quant 1000 :unit (s29u / 美元))
                :aspect state))
        :op2 (s29z / 时间
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29q2 / temporal-quantity :quant 2 :unit (s29u2 / 天))
                :aspect state)))
    :purpose (s29c / 完成-01 :ARG0 s29d :ARG1 (s29w / 作品) :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / identity-91
        :ARG1 (s30c / 挑战 :mod (s30b / 本次))
        :ARG2 (s30k / 挑战
            :ord (s30o / ordinal-entity
                :value 1
                :mod (s30z / 最后)
                :range (s30s / 本季)
                :unit (s30u / 场)))
        :mod (s30t / 同样)
        :aspect state)
    :op2 (s30x / 选出-01
        :ARG0 (s30r / 评审们)
        :ARG1 (s30d / 设计师
            :ARG0-of (s30j / 晋身-00
                :ARG1 (s30w / 时装周)
                :aspect performance))
        :place (s30c2 / 挑战 :mod (s30b2 / 本次))
        :mod (s30m / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 须-01
        :ARG0 (s31d / 设计师
            :mod (s31q / 四强)
            :ARG0-of (s31y / 剩下-01 :aspect state))
        :ARG1 (s31s / 设计-01
            :ARG0 s31d
            :ARG1 (s31z / 系列
                :quant 1
                :unit (s31u / 个)
                :topic (s31t / 秋装)
                :ARG0-of (s31b / 包含-01
                    :ARG1 (s31e / 设计 :quant 12 :unit (s31u2 / 款))
                    :aspect state))
            :manner (s31w / 运用-01
                :ARG0 s31d
                :ARG1 (s31y2 / 预算
                    :ARG1-of (s31i / identity-91
                        :ARG2 (s31m / monetary-quantity :quant 10000 :unit (s31u3 / 美元))
                        :aspect state))
                :aspect performance)
            :range (s31n / 内 :op1 (s31tq / temporal-quantity :quant 4 :unit (s31u4 / 月)))
            :aspect performance)
        :aspect state)
    :op2 (s31a2 / and
        :op1 (s31v / 拜访-01
            :ARG0 (s31p / individual-person :name (s31n2 / name :op1 "提姆·冈恩"))
            :ARG1 s31d
            :manner (s31f / 亲自)
            :temporal (s31g / 期间 :op1 (s31h / 工作-01 :ARG0 s31d :aspect activity))
            :aspect performance)
        :op2 (s31k / 指导-02
            :ARG0 s31p
            :ARG1 s31d
            :aspect performance)
        :mod (s31bi / 并))
    :op3 (s31c / 协助-02
        :ARG0 (s31zz / 助手 :topic (s31sw / 缝纫))
        :ARG1 (s31d2 / 设计师)
        :ARG2 (s31c2 / 完成-01 :ARG0 s31d2 :ARG1 (s31ds / 设计) :aspect performance)
        :temporal (s31hh / 后
            :op1 (s31r / 回到-01
                :ARG0 s31d2
                :ARG1 (s31cy / city :name (s31n3 / name :op1 "纽约"))
                :aspect performance))
        :mod (s31bi2 / 并)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 须-01
        :ARG0 (s32d / 设计师 :mod (s32q / 四强))
        :ARG1 (s32s / 展示-01
            :ARG0 s32d
            :ARG1 (s32e / 设计
                :quant 3
                :unit (s32u / 款)
                :ARG1-of (s32i / include-91
                    :ARG2 (s32z / 系列 :possessor s32d)))
            :recipient (s32r / 评审们)
            :temporal (s32h / 后
                :op1 (s32y / 回到-01
                    :ARG0 s32d
                    :ARG1 (s32c / city :name (s32n / name :op1 "纽约"))
                    :aspect performance))
            :aspect performance)
        :reason (s32j / 晋身-00
            :ARG0 (s32p / 人 :quant 3)
            :ARG1 (s32w / 时装周)
            :mod (s32m / 只)
            :aspect performance)
        :aspect state)
    :op2 (s32v / 选出-01
        :ARG0 s32r
        :ARG1 (s32d2 / 设计师
            :ARG0-of (s32j2 / 晋身-00 :ARG1 s32w :aspect performance))
        :mod (s32b / 并)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 须-01
    :ARG0 (s33d / 设计师 :mod (s33q / 三强))
    :ARG1 (s33a / and
        :op1 (s33c / 继续-01
            :ARG0 s33d
            :ARG1 (s33w / 完成-01
                :ARG0 s33d
                :ARG1 (s33p / 准备-01
                    :ARG1 (s33z / 系列
                        :topic (s33f / 时装周)
                        :mod (s33l / 最后))
                    :aspect process)
                :aspect performance)
            :manner (s33y / 运用-01
                :ARG0 s33d
                :ARG1 (s33t / 时间 :mod (s33s / 剩下))
                :aspect performance)
            :aspect performance)
        :op2 (s33v / 试衣-01
            :ARG0 s33d
            :affectee (s33m / 模特儿)
            :aspect performance)
        :op3 (s33k / 讨论-01
            :ARG0 s33d
            :companion (s33zy / 造型师)
            :ARG1 (s33e / 设计
                :topic (s33b / and :op1 (s33h / 发型) :op2 (s33hz / 化妆)))
            :aspect performance)
        :op4 (s33g / 展示-01
            :ARG0 s33d
            :ARG1 (s33xl / 系列 :topic (s33sz / 时装) :possessor s33d)
            :place (s33f2 / 时装周)
            :temporal (s33zu / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34r / 评审们)
    :ARG1 (s34c / 冠军 :possessor (s34b / 本季))
    :manner (s34d / 点出-01
        :ARG0 s34r
        :ARG1 (s34a / and
            :op1 (s34y / 优点 :possessor (s34z / 系列 :possessor (s34s / 设计师)))
            :op2 (s34q / 缺点 :possessor s34z))
        :aspect performance)
    :temporal (s34t / 最后)
    :mod (s34m / 并)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i / identity-91
        :ARG1 (s35b / 本集)
        :ARG2 (s35h / 回顾-01
            :ARG1 (s35ia / implicit-argument
                :ord (s35o / ordinal-entity :value 11 :unit (s35u / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35r / 回顾-01
        :ARG0 (s35d / 设计师
            :quant (s35q / 所有)
            :part (s35k / 季 :ord (s35o2 / ordinal-entity :value 11)))
        :companion (s35e / 编辑
            :mod (s35g / 高级)
            :topic (s35t / 时尚)
            :ARG3-of (s35y / have-org-role-91
                :ARG2 (s35m / magazine :name (s35n / name :op1 "美丽佳人"))))
        :manner (s35z / 一同)
        :ARG1 (s35w / 往事 :possessor (s35bj / 本季))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (document-creation-time :before s1p)
               (s1t :overlap s1p)
               (document-creation-time :before s1i)
               (s1i :overlap s1m)
               (s1i :overlap s1g)
               (s1g :overlap s1d)
               (document-creation-time :before s2y)
               (document-creation-time :before s2i)
               (document-creation-time :before s2j)
               (document-creation-time :before s3i)
               (s3i :overlap s3i2)
               (document-creation-time :before s3d)
               (document-creation-time :before s3t)
               (document-creation-time :before s3j)
               (s3j :overlap s3z2)
               (document-creation-time :before s4c)
               (document-creation-time :before s5g)
               (document-creation-time :before s5h2)
               (s5g :overlap s5z)
               (s5g :overlap s5r)
               (s5g :overlap s5w)
               (s5g :overlap s5r2)
               (s5g :overlap s5i)
               (s5h2 :overlap s5i2)
               (s5i2 :overlap s5x)
               (s5x :overlap s5sj)
               (document-creation-time :before s6g)
               (s6g :overlap s6w)
               (s6g :overlap s6i)
               (s6i :overlap s6k)
               (s6g :overlap s6t)
               (document-creation-time :before s7c)
               (s7c :before s7t)
               (s7t :overlap s7i)
               (document-creation-time :before s7f)
               (document-creation-time :before s8x)
               (s8x :overlap s8w)
               (s8w :overlap s8s)
               (s8s :overlap s8r)
               (document-creation-time :before s9h)
               (s9h :overlap s9i)
               (s9h :overlap s9i2)
               (s9h :overlap s9c)
               (document-creation-time :before s9g)
               (s9g :overlap s9x)
               (s9x :overlap s9e)
               (document-creation-time :before s10x)
               (s10x :overlap s10s)
               (s10s :overlap s10b)
               (s10s :overlap s10v)
               (document-creation-time :before s10m)
               (document-creation-time :before s11h)
               (s11h :overlap s11i)
               (s11h :overlap s11i2)
               (s11h :overlap s11c)
               (document-creation-time :before s11g)
               (s11g :overlap s11x)
               (s11x :overlap s11e)
               (document-creation-time :before s11z2)
               (document-creation-time :before s12x)
               (s12x :overlap s12s)
               (s12s :overlap s12y)
               (s12y :overlap s12p)
               (document-creation-time :before s12x3)
               (s12x3 :overlap s12s2)
               (s12s2 :overlap s12y2)
               (s12y2 :overlap s12p2)
               (s12s2 :overlap s12y3)
               (s12y3 :overlap s12p3)
               (document-creation-time :before s13h)
               (s13h :overlap s13i)
               (s13h :overlap s13i2)
               (s13h :overlap s13c)
               (document-creation-time :before s13g)
               (s13g :overlap s13x)
               (s13x :overlap s13e)
               (document-creation-time :before s13w2)
               (s13w2 :overlap s13p1)
               (s13w2 :overlap s13p2)
               (document-creation-time :before s14x)
               (s14x :overlap s14s)
               (s14s :overlap s14b)
               (s14s :overlap s14w)
               (document-creation-time :before s15h)
               (s15h :overlap s15i)
               (s15h :overlap s15i2)
               (s15h :overlap s15c)
               (document-creation-time :before s15g)
               (s15g :overlap s15x)
               (s15x :overlap s15e)
               (document-creation-time :before s16c)
               (s16c :overlap s16j)
               (s16c :overlap s16h)
               (s16c :before s16c2)
               (document-creation-time :before s17c)
               (s17c :overlap s17j)
               (s17c :before s17c2)
               (document-creation-time :before s18x)
               (s18x :overlap s18s)
               (s18r :before s18s)
               (s18s :overlap s18z)
               (s18r :overlap s18y)
               (document-creation-time :before s19h)
               (s19h :overlap s19b)
               (s19h :overlap s19c)
               (document-creation-time :before s19f)
               (s19f :overlap s19y)
               (document-creation-time :before s19t)
               (s19t :overlap s19v)
               (s19t :overlap s19xa)
               (s19sj2 :overlap s19xa)
               (document-creation-time :before s20g)
               (s20g :overlap s20x)
               (s20x :overlap s20e)
               (document-creation-time :before s21x)
               (document-creation-time :before s21x2)
               (s21x2 :overlap s21w)
               (s21w :overlap s21s)
               (s21s :overlap s21y)
               (s21y :overlap s21v)
               (s21x2 :overlap s21y2)
               (s21y2 :overlap s21s2)
               (document-creation-time :before s22h)
               (s22h :overlap s22i)
               (s22h :overlap s22i2)
               (s22h :overlap s22c)
               (s22h :overlap s22g)
               (document-creation-time :before s23g)
               (s23g :overlap s23t)
               (document-creation-time :before s24g)
               (s24g :overlap s24j)
               (s24g :overlap s24x)
               (document-creation-time :before s24h)
               (s24h :overlap s24c2)
               (s24h :overlap s24i)
               (document-creation-time :before s24i2)
               (s24i2 :after s24e)
               (document-creation-time :before s25s)
               (document-creation-time :before s25h)
               (s25h :overlap s25i)
               (s25h :overlap s25i2)
               (s25h :overlap s25c2)
               (document-creation-time :before s26c)
               (document-creation-time :before s26k)
               (s26t :overlap s26k)
               (document-creation-time :before s26t)
               (document-creation-time :before s27x)
               (s27x :overlap s27f)
               (s27f :overlap s27i)
               (s27f :before s27q)
               (s27q :before s27s)
               (document-creation-time :before s28i)
               (s28i :overlap s28y)
               (s28y :after s28e)
               (s28y :overlap s28g)
               (document-creation-time :before s28x)
               (s28x :overlap s28l)
               (s28l :overlap s28f)
               (document-creation-time :before s29h)
               (s29h :overlap s29i)
               (s29h :overlap s29i2)
               (s29h :overlap s29c)
               (document-creation-time :before s30i)
               (document-creation-time :before s30x)
               (s30x :overlap s30j)
               (document-creation-time :before s31x)
               (s31x :overlap s31s)
               (s31s :overlap s31w)
               (s31s :overlap s31b)
               (document-creation-time :before s31v)
               (s31v :overlap s31k)
               (s31v :overlap s31h)
               (document-creation-time :before s31c)
               (s31r :before s31c)
               (s31c :overlap s31c2)
               (document-creation-time :before s32x)
               (s32y :before s32s)
               (s32x :overlap s32s)
               (s32x :overlap s32j)
               (document-creation-time :before s32v)
               (s32v :overlap s32j2)
               (s32s :before s32v)
               (document-creation-time :before s33x)
               (s33x :overlap s33c)
               (s33c :overlap s33w)
               (s33w :overlap s33p)
               (s33w :overlap s33y)
               (s33c :before s33v)
               (s33v :before s33k)
               (s33k :before s33g)
               (document-creation-time :before s34x)
               (s34x :overlap s34d)
               (document-creation-time :before s35i)
               (s35i :overlap s35h)
               (document-creation-time :before s35r))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1i)
            (author :full-affirmative s1m)
            (author :full-affirmative s1g)
            (author :full-affirmative s1d)
            (author :full-affirmative s2y)
            (author :full-affirmative s2i)
            (author :full-affirmative s2j)
            (author :full-affirmative s3i)
            (author :full-affirmative s3i2)
            (author :full-affirmative s3d)
            (author :full-affirmative s3t)
            (author :full-affirmative s3j)
            (author :full-affirmative s3z2)
            (author :full-affirmative s4c)
            (author :neutral-affirmative s5g)
            (author :neutral-affirmative s5h2)
            (author :full-affirmative s5z)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5r2)
            (author :full-affirmative s5i)
            (author :full-affirmative s5i2)
            (author :full-affirmative s5x)
            (author :full-affirmative s5sj)
            (author :full-affirmative s6g)
            (author :full-affirmative s6w)
            (author :full-affirmative s6i)
            (author :full-affirmative s6k)
            (author :full-affirmative s6t)
            (author :full-affirmative s7c)
            (author :full-affirmative s7t)
            (author :full-affirmative s7i)
            (author :full-affirmative s7f)
            (author :full-affirmative s8x)
            (s8x :unspecified s8w)
            (s8x :unspecified s8s)
            (author :neutral-affirmative s8r)
            (author :full-affirmative s9h)
            (author :full-affirmative s9i)
            (author :full-affirmative s9i2)
            (author :full-affirmative s9c)
            (author :full-affirmative s9g)
            (author :full-affirmative s9x)
            (author :full-affirmative s9e)
            (author :full-affirmative s10x)
            (s10x :unspecified s10s)
            (author :full-affirmative s10b)
            (author :full-affirmative s10v)
            (author :full-affirmative s10i)
            (author :full-affirmative s10m)
            (author :full-affirmative s11h)
            (author :full-affirmative s11i)
            (author :full-affirmative s11i2)
            (author :full-affirmative s11c)
            (author :full-affirmative s11g)
            (author :full-affirmative s11x)
            (author :full-affirmative s11e)
            (author :full-affirmative s11z2)
            (author :full-affirmative s12x)
            (s12x :unspecified s12s)
            (author :full-affirmative s12y)
            (author :full-affirmative s12p)
            (author :full-affirmative s12x3)
            (s12x3 :unspecified s12s2)
            (author :full-affirmative s12y2)
            (author :full-affirmative s12p2)
            (author :full-affirmative s12y3)
            (author :full-affirmative s12p3)
            (author :full-affirmative s13h)
            (author :full-affirmative s13i)
            (author :full-affirmative s13i2)
            (author :full-affirmative s13c)
            (author :full-affirmative s13g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13e)
            (author :full-affirmative s13w2)
            (author :full-affirmative s13p1)
            (author :full-affirmative s13p2)
            (author :full-affirmative s14x)
            (s14x :unspecified s14s)
            (s14x :unspecified s14w)
            (author :full-affirmative s14b)
            (author :full-affirmative s15h)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s15c)
            (author :full-affirmative s15g)
            (author :full-affirmative s15x)
            (author :full-affirmative s15e)
            (author :neutral-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s16h)
            (author :full-affirmative s16c2)
            (author :neutral-affirmative s17c)
            (author :full-affirmative s17j)
            (author :full-affirmative s17c2)
            (author :full-affirmative s18x)
            (s18x :unspecified s18s)
            (s18x :unspecified s18z)
            (author :full-affirmative s18r)
            (author :full-affirmative s18y)
            (author :full-affirmative s19h)
            (author :full-affirmative s19b)
            (author :full-affirmative s19c)
            (author :full-affirmative s19f)
            (author :full-affirmative s19y)
            (author :full-affirmative s19t)
            (author :full-affirmative s19v)
            (author :full-affirmative s19xa)
            (author :full-affirmative s20g)
            (author :full-affirmative s20x)
            (author :full-affirmative s20e)
            (author :full-affirmative s21x)
            (s21x :unspecified s21i)
            (author :full-affirmative s21x2)
            (s21x2 :unspecified s21w)
            (s21x2 :unspecified s21s)
            (s21x2 :unspecified s21y)
            (s21x2 :unspecified s21y2)
            (s21x2 :unspecified s21s2)
            (author :full-affirmative s21v)
            (author :full-affirmative s22h)
            (author :full-affirmative s22i)
            (author :full-affirmative s22i2)
            (author :full-affirmative s22c)
            (author :full-affirmative s22g)
            (author :full-affirmative s23g)
            (author :full-affirmative s23t)
            (author :full-affirmative s24g)
            (author :full-negative s24j)
            (author :full-affirmative s24x)
            (author :full-affirmative s24h)
            (author :full-affirmative s24c2)
            (author :full-affirmative s24i)
            (author :full-affirmative s24i2)
            (author :full-affirmative s24e)
            (author :full-affirmative s25s)
            (author :full-affirmative s25h)
            (author :full-affirmative s25i)
            (author :full-affirmative s25i2)
            (author :full-affirmative s25c2)
            (author :full-affirmative s26c)
            (author :full-affirmative s26k)
            (author :full-affirmative s27x)
            (s27x :unspecified s27f)
            (s27x :unspecified s27q)
            (s27x :unspecified s27s)
            (author :full-affirmative s27i)
            (author :full-affirmative s28i)
            (author :full-affirmative s28y)
            (author :full-affirmative s28e)
            (author :full-affirmative s28g)
            (author :full-affirmative s28x)
            (s28x :unspecified s28l)
            (s28x :unspecified s28f)
            (author :full-affirmative s29h)
            (author :full-affirmative s29i)
            (author :full-affirmative s29i2)
            (author :full-affirmative s29c)
            (author :full-affirmative s30i)
            (author :full-affirmative s30x)
            (author :neutral-affirmative s30j)
            (author :full-affirmative s31x)
            (s31x :unspecified s31s)
            (s31x :unspecified s31w)
            (author :full-affirmative s31b)
            (author :full-affirmative s31v)
            (author :full-affirmative s31h)
            (author :full-affirmative s31k)
            (author :full-affirmative s31c)
            (author :full-affirmative s31r)
            (author :full-affirmative s31c2)
            (author :full-affirmative s32x)
            (s32x :unspecified s32s)
            (author :full-affirmative s32y)
            (author :full-affirmative s32j)
            (author :full-affirmative s32v)
            (author :neutral-affirmative s32j2)
            (author :full-affirmative s33x)
            (s33x :unspecified s33c)
            (s33x :unspecified s33w)
            (s33x :unspecified s33p)
            (s33x :unspecified s33y)
            (s33x :unspecified s33v)
            (s33x :unspecified s33k)
            (s33x :unspecified s33g)
            (author :full-affirmative s34x)
            (author :full-affirmative s34d)
            (author :full-affirmative s35i)
            (author :full-affirmative s35h)
            (author :full-affirmative s35r))
    :coref ((s1a :same-entity s2b)
            (s2b :same-entity s3b)
            (s3b :same-entity s7b)
            (s7b :same-entity s24bj)
            (s24bj :same-entity s34b)
            (s34b :same-entity s35bj)
            (s4d :same-entity s7d)
            (s7d :same-entity s8d)
            (s8d :same-entity s9d)
            (s9d :same-entity s10d)
            (s10d :same-entity s11d)
            (s11d :same-entity s12d)
            (s12d :same-entity s13d)
            (s13d :same-entity s14d)
            (s14d :same-entity s15d)
            (s15d :same-entity s18d)
            (s18d :same-entity s19d)
            (s19d :same-entity s21d)
            (s21d :same-entity s22d)
            (s22d :same-entity s25d)
            (s25d :same-entity s27d)
            (s27d :same-entity s31d)
            (s31d :same-entity s32d)
            (s32d :same-entity s33d)
            (s5d :same-entity s6d)
            (s3p :same-entity s12h)
            (s12h :same-entity s13hh)
            (s3g :same-entity s5mg)
            (s5mg :same-entity s6mg)
            (s6mg :same-entity s25m)
            (s25m :same-entity s26m)
            (s26m :same-entity s35m)
            (s5h :same-entity s21c)
            (s21c :same-entity s23h)
            (s5o :same-entity s6o)
            (s3y :same-entity s31p)
            (s16m :same-entity s17m)
            (s16t :same-entity s17t)
            (s28m :same-entity s17p)
            (s24z :same-entity s27z)
            (s27z :same-entity s31zz)
            (s28r :same-entity s30r)
            (s30r :same-entity s32r)
            (s32r :same-entity s34r)
            (s30w :same-entity s32w)
            (s10s :same-event s11s)
            (s9v :same-entity s11v)
            (s11v :same-entity s13v)
            (s13v :same-entity s15v)
            (s15v :same-entity s20v)
            (s20v :same-entity s23v)))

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
  the gold has, you do not: 节目 :quant 1; 节目 :unit 个; 个; 有关-01 :ARG2 设计-01; 设计-01 :aspect performance
  you have, the gold does not: 有关-01 :ARG1 设计-01; 设计-01 :aspect process
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op3 进行-04; 进行-04; 进行-04 :ARG0 挑战赛; 进行-04 :manner 形式; 形式; 形式 :mod 队制; 进行-04 :mod 都; 都; 进行-04 :aspect performance
  you have, the gold does not: identity-91 :aspect state; and :op3 进行-01; 进行-01; 进行-01 :ARG0 挑战赛; 进行-01 :manner 队制; 进行-01 :aspect performance
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 总监 :mod 专栏; have-org-role-91 :ARG3 总监; have-org-role-91; have-org-role-91 :ARG2 magazine; 取代-01 :ARG1 person; person; person :name name; identity-91 :ARG1 位置; identity-91 :ARG2 评审; identity-91; 设计师; 指导-02 :aspect performance; identity-91 :aspect state
  you have, the gold does not: 主持人 :possessor 本季; 总监 :topic 专栏; 总监 :part magazine; 取代-01 :ARG1 individual-person; 位置 :place 评审; 取代-01 :temporal 起; 起; 起 :op1 本季; individual-person; individual-person :name name
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔; 争取-01 :aspect performance
  you have, the gold does not: 争取-01 :ARG1 头衔; 争取-01 :aspect activity
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 得到-01; 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; 型 :temporal date-entity; and; 提供-01 :aspect performance; 50000; 提供-01 :aspect performance; identity-91 :ARG1 创业金; identity-91 :ARG2 monetary-quantity; monetary-quantity ... (11 more)
  you have, the gold does not: 专访-01 :ARG0 内页; 内页 :part magazine; 型 :mod date-entity; 创业金 :quant 100000; 创业金 :unit 美元; and :op5 获得-01; identity-91 :ARG2 销售-01; 销售-01 :aspect process; and :aspect performance
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 刊登-01 :aspect performance; 25000; 提供-01 :aspect performance
  you have, the gold does not: 刊登-01 :aspect process
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 分-01 :aspect performance
  you have, the gold does not: 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state; 告知-01 :ARG2 设计师; and :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :temporal 事先; 分为-01 :mod 并; 分为-01 :aspect performance
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance
  you have, the gold does not: 风格 :topic 设计; 设计; 风格 :possessor 设计师; 须-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; identity-91 :aspect state; identity-91 :aspect state; 淘汰-01 :place 挑战
  you have, the gold does not: 设计师 :part 每队; have-91 :ARG2 and; 淘汰-01 :temporal 挑战
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; 创办-01 :aspect performance; and :op2 采用-01
  you have, the gold does not: 设计师 :part 每队; 每队; 俱乐部 :aspect performance; and :op2 包含-01; and :op3 采用-01
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: have-91 :ARG1 and; identity-91 :aspect state; identity-91 :aspect state; 淘汰-01 :ARG0 优胜者; 淘汰-01 :place 挑战
  you have, the gold does not: have-91 :ARG2 and; 淘汰-01 :ARG1 优胜者; 淘汰-01 :temporal 挑战
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 宣传-01 :ARG1 company; identity-91 :ARG1 company; identity-91 :ARG2 品牌; 品牌 :name name; name :op1 surprise; surprise; name; 设计师 :mod 每队; 设计-01 :aspect process
  you have, the gold does not: 宣传-01 :ARG1 品牌; identity-91 :ARG1 品牌; identity-91 :ARG2 company; 设计师 :part 每队; 设计-01 :aspect performance; 须-01 :aspect state
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: have-91 :ARG1 and; identity-91 :aspect state; identity-91 :aspect state; 淘汰-01 :place 挑战; 获得-01 :mod 不仅; 不仅; and :op3 and; and :op1 穿-01; 穿-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜; 设计-01 :aspect performance; 设计-01 :unit 款 ... (7 more)
  you have, the gold does not: have-91 :ARG2 and; 淘汰-01 :ARG1 优胜者; 淘汰-01 :temporal 挑战; and :op3 穿-01; 穿-01 :ARG1 设计; 设计; 设计 :quant 2; 设计 :unit 款; 设计 :mod 优胜; 穿-01 :purpose and; and :op1 拍摄-01; 拍摄-01; 拍摄-01 :ARG0 individual-person; 拍摄-01 :ARG1 广告 ... (2 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01 :ARG1 作为-01; 作为-01 :ARG1 and; 素材 :material 五金; 作为-01 :ARG2 材料; 作为-01 :purpose 设计-01
  you have, the gold does not: 须-01 :ARG1 and; and :op1 作为-01; 作为-01 :ARG0 and; and; 素材 :mod 五金; 作为-01 :ARG1 材料; and :op2 设计-01; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: have-91 :ARG1 and; identity-91 :aspect state; identity-91 :aspect state; 淘汰-01 :place 挑战
  you have, the gold does not: have-91 :ARG2 and; 淘汰-01 :temporal 挑战
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: 设计师 :part organization; organization :part 队员; have-mod-91 :ARG0 人数
  you have, the gold does not: 设计师 :possessor organization; 队员 :part organization; have-mod-91 :ARG1 人数; have-mod-91 :aspect state
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive :ARG2 选择-01; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name
  you have, the gold does not: 加入-01 :aspect performance; consecutive :op2 选择-01; 选择-01 :ARG1 individual-person; individual-person; individual-person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01 :ARG1 作为-01; 作为-01 :ARG1 胶带; 作为-01 :ARG2 材料; 作为-01 :purpose 设计-01; 设计师 :mod 剩下; 剩下; 拍档 :mod 设计师
  you have, the gold does not: 须-01 :ARG1 设计-01; 设计-01 :manner 作为-01; 作为-01 :ARG0 胶带; 作为-01 :ARG1 材料; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 拍档 :possessor 设计师; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 不足-01 :aspect state; 晚会 :topic 毕业; 展示-01 :ARG2 高中生; 投选-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 心爱-01 :ARG1 设计-01
  you have, the gold does not: 完成-01 :ARG0 设计师; 晚会 :mod 毕业; 前往-01 :temporal 晚上; 晚上; 展示-01 :ARG0 设计师; 展示-01 :recipient 高中生; 投选-00 :ARG1 设计; 设计; 心爱-01 :ARG1 设计; 心爱-01 :aspect state; 投票-01 :aspect performance
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 豁免-01 :ARG2 挑战; ordinal-entity :quant 1; 获得-01 :aspect state; 获得-01 :modal-strength full-affirmative
  you have, the gold does not: 淘汰-01 :ARG1 优胜者; 淘汰-01 :temporal 挑战; ordinal-entity :value 1; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and :op1 须-01; 须-01 :ARG1 implicit-predicate; implicit-predicate :aspect state; and :op2 须-01; 须-01; and :op1 为-01; 为-01; 为-01 :ARG0 museum; name :op1 "所罗门·R·古根汉美术馆"; 为-01 :ARG1 灵感; 为-01 :aspect state; and :op2 运用-01; 提供-01 :aspect performance; 软件 :topic 设计-01 ... (11 more)
  you have, the gold does not: and :op1 implicit-predicate; and :op2 为-02; 为-02; 为-02 :ARG0 museum; name :op1 "所罗门"; name :op2 "R"; name :op3 "古根汉"; name :op4 "美术馆"; 为-02 :ARG1 灵感; 为-02 :purpose and; and :op1 设计-01; 设计-01 :manner 运用-01; 软件 :topic 设计; 设计 ... (4 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91 :ARG2 预算; identity-91 :aspect state; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; identity-91 :aspect state; have-91 :purpose 完成-01; have-91 :aspect state
  you have, the gold does not: have-91 :ARG2 and; and :op1 预算; 预算 :purpose 购买-01; and :op2 时间; 时间 :purpose 完成-01; have-91 :mod 并; 并
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: monetary-quantity :value 10000; 提供-01 :aspect performance
  you have, the gold does not: monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; 进行-04; 进行-04 :ARG0 挑战; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 进行-04 :aspect performance; and :op2 协助-02; 协助-02 :place 挑战; 挑战 :mod 其后 ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 告知-01; 告知-01 :ARG1 进行-01; 进行-01; 进行-01 :ARG0 挑战; 进行-01 :manner 队制; 进行-01 :temporal 起; 进行-01 :polarity -; 进行-01 :aspect state; but-91 :ARG2 and; and :op1 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 助手 ... (11 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: 时装 :mod 封面; 封面 :part 杂志; 杂志; 设计-01 :affectee publication; publication; publication :name name; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity
  you have, the gold does not: 时装 :topic 封面; 封面 :part magazine; magazine; magazine :name name; 设计-01 :affectee magazine; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: 穿-01 :ARG1 设计; 设计; 设计 :mod 优胜; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: 穿-01 :ARG1 设计-01; 设计-01; 设计-01 :mod 优胜; 设计-01 :aspect performance; magazine :mod date-entity; 刊载-01 :ARG1 设计-01
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 前往-01 :purpose and; and; and :op1 汲取-01; and :op2 设计-01; 时装 :manner 定制; 定制; 时装 :mod 高级; 高级
  you have, the gold does not: 助手 :possessor 设计师; 前往-01 :purpose 汲取-01; 汲取-01 :purpose 设计-01; 时装 :mod 高级定制; 高级定制; 前往-01 :mod 分别; 分别; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91; identity-91 :ARG1 挑战; identity-91 :ARG2 生死战; 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; 运用-01 :ARG1 机会; 给予-01 :ARG0 评审; 评审; 评审 :refer-number plural; 须-01 :ARG1 留-01; 留-01; 留-01 :ARG0 individual-person ... (6 more)
  you have, the gold does not: 淘汰-01 :place 挑战; 挑战 :mod 上场; 上场; 运用-01 :ARG1 战; 战; 战 :mod 生死; 生死; 战 :mod 给予-01; 给予-01 :ARG0 评审们; 评审们; 给予-01 :aspect performance; 运用-01 :place 挑战; 挑战; 运用-01 :mod 同样 ... (7 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and; identity-91 :aspect state; identity-91 :aspect state
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 and
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 设计师 :ARG1 晋身-00; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 选出-01 :ARG0 评审们; 评审们; 晋身-00 :ARG0 设计师; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 须-01 :ARG1 运用-01; identity-91 :aspect state; 运用-01 :purpose 设计-01; and :op2 拜访-01; 拜访-01 :temporal 期间; and :op3 指导-01; 指导-01; 指导-01 :ARG0 individual-person; 指导-01 :ARG1 设计师; 指导-01 :temporal 期间; 指导-01 :manner 亲自; 指导-01 :aspect performance; and :op4 协助-02; 协助-02 :temporal 后 ... (1 more)
  you have, the gold does not: 须-01 :ARG1 设计-01; 设计-01 :manner 运用-01; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; and :op2 指导-02; 指导-02; 指导-02 :ARG0 individual-person; 指导-02 :ARG1 设计师; 指导-02 :aspect performance; and :temporal 期间; 工作-01 :aspect activity; and :op3 have-91 ... (8 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91 :aspect state; 设计-01 :aspect performance; 展示-00 :ARG2 评审; 评审; 评审 :refer-number plural ... (10 more)
  you have, the gold does not: 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; include-91 :ARG1 设计; 展示-01 :recipient 评审们; 评审们; 展示-01 :temporal 后; 展示-01 :aspect performance; 须-01 :reason 晋身-00; 晋身-00 :mod 只有 ... (2 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: and :op1 运用-01; 运用-01 :purpose 完成-01; 完成-01 :ARG1 工作; 工作; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣; 衣; 试-01 :aspect performance; and :op2 讨论-01 ... (16 more)
  you have, the gold does not: and :op1 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 完成-01 :ARG1 准备-01; 系列 :topic 时装周; 系列 :mod 最后; 继续-01 :manner 运用-01; 继续-01 :aspect performance; and :op2 试衣-01; 试衣-01; 试衣-01 :ARG0 设计师; 试衣-01 :affectee 模特儿; 试衣-01 :aspect performance ... (7 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 冠军 :mod 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG0 评审; and :part 系列; 系列 :mod 其; 其; 选出-01 :temporal 最后
  you have, the gold does not: and :op1 点出-01; 点出-01 :ARG0 评审们; 评审们; and; 优点 :part 系列; 系列 :possessor 评审们; 缺点 :part 系列; 点出-01 :temporal 最后; and :op2 选出-01; 选出-01 :ARG0 评审们; 冠军 :possessor 本季
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 设计师 :part implicit-argument; have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 magazine; 回顾-01 :aspect performance
  you have, the gold does not: 回顾-01 :aspect state; 设计师 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 编辑 :part magazine
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 设计-01(s1)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 进行-04(s2)); (show(s1) :same-entity 本季(s2)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 提供-01(s5)); (author :full-affirmative 价值-01(s5)); (author :full-affirmative 提供-01(s5)); (author :full-affirmative identity-91(s5)); (author :full-affirmative 设计-01(s5)); (author :full-affirmative 销售-01(s5)); (author :full-affirmative identity-91(s5)); (得到-01(s6) :overlap 刊登-01(s6)); (得到-01(s6) :overlap 提供-01(s6)); (author :full-affirmative 胜出-01(s6)); (author :full-affirmative 提供-01(s6)); (author :full-affirmative 得到-01(s6)); (设计师(s5) :same-entity 设计师(s6)) ... (285 more)
  you have, the gold does not: (document-creation-time :before identity-91(s1)); (document-creation-time :before 首播-01(s1)); (document-creation-time :depends-on date-entity(s1)); (identity-91(s1) :overlap 首播-01(s1)); (有别-01(s2) :overlap 进行-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 进行-01(s2)); (identity-91(s3) :overlap 取代-01(s3)); (identity-91(s3) :overlap identity-91(s3)); (设计师(s3) :same-entity 设计师(s4)); (magazine(s3) :same-entity magazine(s5)); (author :neutral-affirmative 得到-01(s6)); (document-creation-time :before and(s7)); (来到-01(s7) :before 告知-01(s7)); (告知-01(s7) :overlap 分为-01(s7)); (告知-01(s7) :full-affirmative identity-91(s7)); (author :full-affirmative 分为-01(s7)); (须-01(s8) :overlap 设计-01(s8)); (须-01(s8) :unspecified 为-02(s8)); (须-01(s8) :unspecified 设计-01(s8)); (本季(s7) :same-entity 本次(s8)); (have-91(s9) :before 获得-01(s9)); (author :full-affirmative have-91(s9)); (author :full-affirmative 获得-01(s9)); (author :full-affirmative 完成-01(s9)); (设计师(s8) :same-entity 设计师(s9)); (须-01(s10) :overlap 包含-01(s10)); (须-01(s10) :unspecified 设计-01(s10)) ... (100 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 节目 :quant 1; 节目 :unit 个; 个; 有关-01 :ARG2 设计-01; 设计-01 :aspect performance
  you have, the gold does not: 有关-01 :ARG1 设计-01; 设计-01 :aspect process
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op3 进行-04; 进行-04; 进行-04 :ARG0 挑战赛; 进行-04 :manner 形式; 进行-04 :mod 都; 进行-04 :aspect performance
  you have, the gold does not: identity-91 :aspect state; and :op3 进行-01; 进行-01; 进行-01 :ARG0 挑战赛; 进行-01 :manner 形式; 进行-01 :mod 都; 进行-01 :aspect performance
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 总监 :mod 专栏; 专栏 :mod 时尚; and :op3 取代-01; 取代-01 :ARG1 person; person; person :name name; identity-91 :ARG1 位置; identity-91 :ARG2 评审; and :op4 identity-91; identity-91; 设计师; 指导-02 :aspect performance
  you have, the gold does not: 主持人 :possessor 本季; 总监 :topic 专栏; 专栏 :topic 时尚; and :op3 and; and; and :op1 取代-01; 取代-01 :ARG1 individual-person; 位置 :topic 评审; 取代-01 :temporal 起; 起; 起 :op1 本季; and :op2 identity-91; individual-person; individual-person :name name ... (1 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔; 争取-01 :aspect performance
  you have, the gold does not: 争取-01 :ARG1 头衔; 争取-01 :aspect activity
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; vehicle :mod 型; 型; 型 :temporal date-entity; 50000; 100000; identity-91 :ARG1 销售-01; 销售-01 :place company; 销售-01 :aspect performance
  you have, the gold does not: 专访-01 :place 内页; 内页 :part magazine; vehicle :mod date-entity; identity-91 :ARG2 销售-01; 销售-01 :ARG0 company; 销售-01 :aspect process
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 刊登-01 :aspect performance; 25000
  you have, the gold does not: 刊登-01 :aspect process; identity-91 :aspect state; 得到-01 :mod 并; 并
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 分-01 :aspect performance
  you have, the gold does not: 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state; 告知-01 :ARG2 设计师; 告知-01 :mod 并; and :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :temporal 事先; 分为-01 :mod 并; 并; 分为-01 :aspect performance
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance
  you have, the gold does not: 风格 :mod 设计; 设计; 风格 :possessor 设计师; 设计-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and
  you have, the gold does not: 设计师 :part 每队; have-91 :ARG2 and
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每
  you have, the gold does not: 设计师 :part 每队; 每队; identity-91 :aspect state
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: have-91 :ARG1 and; and :op2 获得-01; 淘汰-01 :ARG0 优胜者; and :op3 作为-02; 作为-02; 作为-02 :ARG0 设计-01; 设计-01 :aspect performance; 作为-02 :ARG1 制服; 作为-02 :aspect state; 作为-02 :mod 并
  you have, the gold does not: have-91 :ARG2 and; and :op2 and; and; and :op1 获得-01; 淘汰-01 :ARG1 优胜者; and :op2 作为-01; 作为-01; 作为-01 :ARG1 设计-01; 设计-01 :aspect state; 作为-01 :ARG2 制服; 作为-01 :mod 并; 作为-01 :aspect state
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: identity-91 :ARG1 company; identity-91; identity-91 :ARG2 品牌; 品牌; 品牌 :name name; name :op1 surprise; surprise; 品牌 :topic 香水; 品牌 :possessor individual-person; name; name :op1 "海蒂"; name :op2 "克隆"; 设计师 :mod 每队; 拍摄-01 :aspect process ... (2 more)
  you have, the gold does not: 宣传-01 :ARG0 individual-person; name :op1 "海蒂·克隆"; company :topic 香水; company :possessor individual-person; 设计师 :part 每队; 设计-01 :aspect performance; 须-01 :aspect state
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: have-91 :ARG1 and; 获得-01 :mod 不仅; 不仅; and :op3 and; and :op1 穿-01; 穿-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜; 设计-01 :aspect performance; 设计-01 :unit 款; 设计-01 :quant 2; and :op2 拍摄-00; 拍摄-00 ... (4 more)
  you have, the gold does not: have-91 :ARG2 and; 淘汰-01 :ARG1 优胜者; and :op3 穿-01; 穿-01 :ARG1 设计; 设计; 设计 :quant 2; 设计 :unit 款; 设计 :mod 优胜; 穿-01 :purpose and; and :op1 拍摄-01; 拍摄-01; 拍摄-01 :ARG0 individual-person; 拍摄-01 :ARG1 广告; 拍摄-01 :aspect performance ... (3 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01 :ARG1 作为-01; 素材 :material 五金; 作为-01 :purpose 设计-01
  you have, the gold does not: 须-01 :ARG1 设计-01; 设计-01 :manner 作为-01; 作为-01 :ARG0 设计师; 素材 :mod 五金; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: have-91 :ARG1 and
  you have, the gold does not: have-91 :ARG2 and
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: organization :part 队员; have-mod-91 :ARG0 人数
  you have, the gold does not: 队员 :part organization; have-mod-91 :ARG1 人数; have-mod-91 :aspect state
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive :ARG2 选择-01; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name
  you have, the gold does not: 加入-01 :aspect performance; 选择-01 :mod 并; 并; consecutive :op2 选择-01; 选择-01 :ARG1 individual-person; individual-person; individual-person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01 :ARG1 作为-01; 作为-01 :purpose 设计-01; 须-01 :temporal 后; 设计师 :mod 剩下; 剩下; 拍档 :mod 设计师; 选择-01 :mod 重新
  you have, the gold does not: 须-01 :ARG1 设计-01; 设计-01 :manner 作为-01; 作为-01 :ARG0 设计师; 设计-01 :temporal 后; 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 拍档 :possessor 设计师; 选择-01 :frequency 重新; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 晚会 :topic 毕业; 展示-01 :ARG1 设计-01; 展示-01 :ARG2 高中生; 设计-01; 设计-01 :ARG0 设计师
  you have, the gold does not: 完成-01 :ARG0 设计师; 晚会 :mod 毕业; 前往-01 :temporal 晚上; 晚上; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :possessor 设计师; 展示-01 :recipient 高中生; 心爱-01 :aspect state; 投票-01 :aspect performance; 投选-00 :mod 并; 并
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 豁免-01 :ARG2 挑战; ordinal-entity :quant 1; ordinal-entity :unit 个; 个; 获得-01 :aspect state; 获得-01 :modal-strength full-affirmative
  you have, the gold does not: 淘汰-01 :ARG1 优胜者; 淘汰-01 :place 挑战; ordinal-entity :value 1; ordinal-entity :unit 场; 场; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: implicit-predicate :aspect state; and :op1 为-01; 为-01; 为-01 :ARG0 museum; 为-01 :ARG1 灵感; 为-01 :aspect state; 软件 :topic 设计-01; 设计-01 :aspect process; 设计-01 :ARG1 布料; and :op3 运用-01; 布料; implicit-predicate :ARG1 布料; implicit-predicate; implicit-predicate :ARG0 设计师 ... (3 more)
  you have, the gold does not: 须-01 :ARG0 设计师; 设计师; 设计师 :part 每队; 每队; and :op1 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感; 为-02 :purpose 设计-01; 设计-01 :manner 运用-01; 软件 :topic 设计; 设计; 设计 :topic 布料; 为-02 :aspect state ... (3 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91 :ARG2 预算; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; have-91 :aspect state
  you have, the gold does not: have-91 :ARG2 and; and :op1 预算; 预算 :purpose 购买-01; and :op2 时间; have-91 :mod 并; 并
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: monetary-quantity :value 10000
  you have, the gold does not: monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; 进行-04; 进行-04 :ARG0 挑战; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 进行-04 :aspect performance; and :op2 协助-02; 协助-02 :place 挑战; have-reason-91 :ARG1 协助-02 ... (6 more)
  you have, the gold does not: but-91; but-91 :ARG1 告知-01; 告知-01 :ARG1 进行-01; 进行-01; 进行-01 :ARG0 挑战; 进行-01 :manner 形式; 形式; 形式 :mod 队制; 进行-01 :temporal 起; 进行-01 :polarity -; 进行-01 :aspect state; but-91 :ARG2 and; and :op1 协助-02; 完成-01 :ARG0 设计师 ... (6 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: 设计-01 :affectee publication; publication; publication :name name; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity
  you have, the gold does not: 设计-01 :affectee magazine; magazine; magazine :name name; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; identity-91 :aspect state
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: magazine :temporal date-entity; 刊载-01 :ARG1 设计
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 前往-01 :purpose and; and; and :op1 汲取-01; and :op2 设计-01; 时装 :manner 定制; 时装 :mod 高级
  you have, the gold does not: 助手 :possessor 设计师; 前往-01 :purpose 汲取-01; 汲取-01 :purpose 设计-01; 时装 :mod 定制; 定制 :mod 高级; 前往-01 :mod 分别; 分别; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and :op1 运用-01; 运用-01 :ARG1 机会; 给予-01 :ARG0 评审; 评审; 评审 :refer-number plural; 留-01 :mod 却; 留-01 :aspect state
  you have, the gold does not: and :op1 identity-91; 运用-01 :ARG1 生死战; 淘汰-01 :temporal 挑战; 挑战; 挑战 :mod 上场; 上场; 给予-01 :ARG1 生死战; 给予-01 :ARG0 评审们; 评审们; 给予-01 :aspect performance; 留-01 :aspect performance; 须-01 :mod 却
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 and
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 设计师 :ARG1 晋身-00
  you have, the gold does not: 选出-01 :ARG0 评审们; 评审们; 晋身-00 :ARG0 设计师; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 须-01 :ARG1 运用-01; 运用-01 :purpose 设计-01; and :op2 拜访-01; and :op3 指导-01; 指导-01; 指导-01 :ARG0 individual-person; 指导-01 :ARG1 设计师; 指导-01 :temporal 期间; 指导-01 :manner 亲自; 指导-01 :aspect performance; and :op4 协助-02
  you have, the gold does not: 须-01 :ARG1 设计-01; 设计-01 :manner 运用-01; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; 工作-01 :aspect activity; and :op2 指导-02; 指导-02; 指导-02 :ARG0 individual-person; 指导-02 :ARG1 设计师; 指导-02 :aspect performance; and :mod 并; 并 ... (5 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91 :aspect state; 设计-01 :aspect performance; 展示-00 :ARG2 评审; 评审; 评审 :refer-number plural ... (11 more)
  you have, the gold does not: 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; include-91 :ARG1 设计; 展示-01 :recipient 评审们; 评审们; 展示-01 :temporal 后; 展示-01 :aspect performance; 须-01 :reason 晋身-00; 晋身-00 :mod 只 ... (5 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: and :op1 运用-01; 运用-01 :purpose 完成-01; 完成-01 :ARG1 工作; 工作; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣; 衣; 试-01 :aspect performance; and :op2 讨论-01 ... (15 more)
  you have, the gold does not: and :op1 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 完成-01 :ARG1 准备-01; 系列 :topic 时装周; 系列 :mod 最后; 准备-01 :aspect process; 继续-01 :manner 运用-01; 继续-01 :aspect performance; and :op2 试衣-01; 试衣-01; 试衣-01 :ARG0 设计师; 试衣-01 :affectee 模特儿 ... (8 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 冠军 :mod 本季; 点出-01 :purpose 选出-01; 点出-01 :ARG0 评审; and :part 系列; 系列 :mod 其; 其
  you have, the gold does not: 选出-01 :ARG0 评审们; 评审们; 冠军 :possessor 本季; 选出-01 :manner 点出-01; 点出-01 :ARG0 评审们; 优点 :possessor 系列; 系列 :possessor 设计师; 设计师; 缺点 :possessor 系列; 选出-01 :mod 并; 并
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 设计师 :part implicit-argument; 往事 :mod 本季
  you have, the gold does not: 设计师 :part 季; 季; 季 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; 往事 :possessor 本季
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 进行-04(s2)); (identity-91(s3) :overlap 担任-01(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (本季(s3) :same-entity 本季(s4)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (得到-01(s6) :overlap 刊登-01(s6)); (来到-01(s7) :overlap 告知-01(s7)); (告知-01(s7) :before 分-01(s7)); (author :full-affirmative 分-01(s7)); (本季(s4) :same-entity 本季(s7)); (代表-01(s8) :overlap 设计-01(s8)); (author :full-affirmative 为-02(s8)); (author :full-affirmative 设计-01(s8)); (author :full-affirmative 代表-01(s8)); (author :full-affirmative 设计-01(s8)); (city(s7) :same-entity city(s8)); (have-91(s9) :after 获得-01(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (设计师(s9) :full-affirmative 豁免-01(s9)) ... (194 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before 首播-01(s1)); (document-creation-time :before identity-91(s1)); (identity-91(s1) :overlap 竞赛-01(s1)); (identity-91(s1) :overlap 有关-01(s1)); (有关-01(s1) :overlap 设计-01(s1)); (document-creation-time :before identity-91(s2)); (document-creation-time :before 进行-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 进行-01(s2)); (identity-91(s3) :overlap identity-91(s3)); (document-creation-time :before 担任-01(s3)); (document-creation-time :before 取代-01(s3)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 指导-02(s3)); (document-creation-time :before 获得-01(s5)); (得到-01(s5) :overlap identity-91(s5)); (获得-01(s5) :overlap identity-91(s5)); (identity-91(s5) :overlap 销售-01(s5)); (销售-01(s5) :overlap 设计-01(s5)); (magazine(s3) :same-entity magazine(s5)); (得到-01(s6) :overlap 胜出-01(s6)); (得到-01(s6) :overlap identity-91(s6)); (identity-91(s6) :overlap 刊登-01(s6)); (author :full-affirmative identity-91(s6)); (来到-01(s7) :before 告知-01(s7)); (告知-01(s7) :overlap identity-91(s7)); (document-creation-time :before 分为-01(s7)) ... (204 more)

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
    :ARG1 (s1e / 地震-01
        :ARG0 (s1j / 近海
            :part-of (s1c / county
                :name (s1n / name :op1 "台湾" :op2 "花莲" :op3 "县")))
        :mod (s1m / 逆冲)
        :aspect performance)
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1a / 上午) :time "7h58m09s")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2o / 观测-01
            :ARG0 (s2g / government-organization
                :name (s2n / name :op1 "中央" :op2 "气象署"))
            :aspect activity))
    :ARG1 (s2a / and
        :op1 (s2h / have-place-91
            :ARG1 (s2e / 震中)
            :ARG2 (s2q / and
                :op1 (s2l / location :direction (s2b / 北) :quant 23.77 :unit (s2d / 度))
                :op2 (s2l2 / location :direction (s2b2 / 东) :quant 121.66 :unit (s2d2 / 度)))
            :aspect state)
        :op2 (s2r / 达到-01
            :ARG0 (s2m / 震级
                :mod (s2li / 里氏)
                :possessor (s2k / 地震-01 :aspect performance))
            :ARG1 (s2s / seismic-quantity :quant 7.2 :unit (s2u / 级) :mod (s2ml / ML))
            :aspect state)
        :op3 (s2i / identity-91
            :ARG1 (s2sd / 深度 :mod (s2sy / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2km / 千米))
            :aspect state)
        :op4 (s2v / 观测-01
            :ARG1 (s2w / and
                :op1 (s2t / 烈度
                    :mod (s2zd / 最大)
                    :quant (s2q6 / 6强)
                    :place (s2fj / 分级 :topic (s2dz / 地震) :possessor s2g))
                :op2 (s2t2 / 烈度
                    :quant 8
                    :unit (s2d3 / 度)
                    :place (s2bi / 表
                        :topic (s2lie / 烈度)
                        :mod (s2mj / 地震 :mod (s2mj2 / 麦加利)))))
            :place (s2p / human-settlement
                :name (s2n2 / name :op1 "花莲" :op2 "县" :op3 "秀林" :op4 "乡" :op5 "和平" :op6 "村"))
            :mod (s2bg / 并)
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3a / 警报 :quant 2 :unit (s3z / 则) :mod (s3g / 国家级))
    :place (s3r / region
        :name (s3n / name :op1 "全" :op2 "台"))
    :temporal (s3q / 期间
        :op1 (s3e / 地震-01 :aspect performance))
    :temporal (s3t / and
        :op1 (s3d1 / date-entity :time "7h58m18s")
        :op2 (s3d2 / date-entity :time "7h58m24s"))
    :mod (s3c / 共)
    :mod (s3b / 分别)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4e / 地震-01 :mod (s4t / 该次) :aspect performance)
        :ARG1 (s4l / and
            :op1 (s4l1 / 罹难-01 :ARG1 (s4p1 / 人 :quant 17) :aspect performance)
            :op2 (s4l2 / 受伤-01 :ARG1 (s4p2 / 人 :quant 1155) :aspect performance)
            :op3 (s4l3 / 留置-01 :ARG1 (s4p3 / 人 :quant 37) :aspect performance)
            :op4 (s4l4 / 失联-01 :ARG1 (s4p4 / 人 :quant 2) :aspect performance))
        :ARG2 (s4d / and
            :op1 (s4o / or
                :op1 (s4b1 / 倒塌-01
                    :ARG0 (s4h / 房屋 :quant (s4m / 多) :unit (s4u / 栋))
                    :aspect performance)
                :op2 (s4b2 / 半倒-01 :ARG0 s4h :aspect performance))
            :op2 (s4s / 损毁-01
                :ARG1 (s4i / 基建
                    :example (s4ex / and
                        :op1 (s4r1 / 道路 :quant (s4mx / 许多))
                        :op2 (s4r2 / 桥梁)
                        :op3 (s4r3 / 维生流水线)
                        :op4 (s4r4 / 学校)
                        :op5 (s4dg / 等)))
                :extent (s4x / 程度 :mod (s4y / 不同))
                :aspect performance))
        :place (s4r / region
            :name (s4rn / name :op1 "全" :op2 "台"))
        :temporal (s4j / 截至
            :op1 (s4dt / date-entity :year 2024 :month 4 :day 13 :time "11h45m"))
        :aspect performance)
    :op2 (s4v / have-mod-91
        :ARG1 (s4z / 灾情
            :place (s4q / 东部
                :part-of (s4tw / country
                    :name (s4tn / name :op1 "台湾"))))
        :ARG2 (s4k / 严重 :degree intensifier)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5s / 停驶-01
        :ARG1 (s5l / and
            :op1 (s5t / railway-line
                :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5g / 高铁)
            :op3 (s5x / 系统 :mod (s5j / 捷运) :mod (s5ge / 各)))
        :mod (s5y / 一度)
        :mod (s5q / 全面)
        :reason (s5r / 适逢-01
            :ARG0 (s5f / 发生-01
                :ARG1 (s5e / 地震-01 :aspect performance)
                :aspect performance)
            :ARG1 (s5h / 时段
                :mod (s5k / 高峰 :mod (s5tt / 通勤)))
            :aspect state)
        :aspect performance)
    :op2 (s5q2 / 启动-01
        :ARG0 (s5z / 业者
            :quant (s5d / 多)
            :unit (s5u / 家)
            :topic (s5kk / 客运))
        :ARG1 (s5jj / 接驳-01
            :mod (s5ls / 临时)
            :purpose (s5yy / 疏运-00
                :ARG1 (s5rc / 人潮 :mod (s5tg / 通勤))
                :aspect process)
            :aspect process)
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6j / 均)
    :cause (s6y / 影响-01
        :ARG0 (s6e / 地震-01 :aspect performance)
        :ARG1 s6a
        :aspect state)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG1 (s7e / 地震-01
            :ARG0 (s7c / country
                :name (s7n / name :op1 "台湾"))
            :quant 7
            :unit (s7ci / 次)
            :mod (s7gm / 规模
                :ARG0-of (s7r / 达到-01
                    :ARG1 (s7at / at-least :op1 7.0)
                    :aspect state))
            :aspect performance)
        :temporal (s7j / 间
            :op1 (s7t / temporal-quantity :quant 50 :unit (s7y / 年) :mod (s7g / 过去)))
        :mod (s7gg / 共)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7l / 地震-01
            :mod (s7z / 最近)
            :quant 1
            :unit (s7ci2 / 次)
            :mod (s7zj / 震级 :quant (s7at2 / at-least :op1 7.0))
            :aspect performance)
        :ARG2 (s7h / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7d / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9h1 / have-org-role-91
                :ARG2 (s9d / political-party
                    :name (s9n2 / name :op1 "中国" :op2 "国民党")))
            :ARG1-of (s9h2 / have-org-role-91
                :ARG3 (s9l / 立法委员
                    :mod (s9c / county
                        :name (s9n6 / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9z / 状况 :topic (s9q / 灾情) :possessor s9p)
        :ARG2 (s9f / platform
            :name (s9n3 / name :op1 "Facebook"))
        :temporal (s9d2 / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9s / 散落-00
        :ARG0 (s9w / 物品
            :place (s9zz / 中 :op1 (s9u / 屋)))
        :place (s9di / 地 :quant 1)
        :aspect process)
    :op3 (s9o / 外宿-00
        :ARG0 s9p
        :companion (s9y / 妻子
            :ARG1-of (s9i / identity-91
                :ARG2 (s9m / person
                    :name (s9n4 / name :op1 "徐榛蔚")
                    :ARG1-of (s9h3 / have-org-role-91
                        :ARG3 (s9mm / 县长 :mod s9c)))
                :aspect state))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 批评-02
        :ARG0 (s10w / 网友 :quant (s10d / 大批))
        :ARG1 (s10p / person
            :name (s10n / name :op1 "傅崐萁"))
        :ARG2 (s10l / and
            :op1 (s10r / 收-01
                :ARG0 s10p
                :ARG1 (s10g / 礼)
                :extent (s10ro / have-mod-91
                    :ARG1 (s10sh / 手)
                    :ARG2 (s10ru / 软)
                    :aspect state)
                :aspect performance)
            :op2 (s10i / identity-91
                :ARG1 (s10im / implicit-argument)
                :ARG2 (s10mg / 民脂民膏)
                :mod (s10dd / 都)
                :aspect state)
            :op3 (s10dg / 等))
        :temporal (s10h / 后
            :op1 (s10fb / 发布-01 :ARG1 (s10v / 视频) :aspect performance))
        :aspect performance)
    :op2 (s10m / 移除-01
        :ARG0 s10p
        :ARG1 s10v
        :temporal (s10sh2 / 随后)
        :aspect performance)
    :op3 (s10x / 表示-01
        :ARG0 s10p
        :ARG1 (s10c / and
            :op1 (s10xf / 惜福-00
                :ARG0 (s10wo / person :refer-person 1st :refer-number plural)
                :temporal (s10zg / 自古以来)
                :condition (s10dz / and
                    :op1 (s10z1 / 灾 :mod (s10z2 / 大))
                    :op2 (s10n1 / 难 :mod (s10z3 / 大)))
                :aspect performance)
            :op2 (s10xz / 息灾-00
                :ARG0 s10wo
                :mod (s10cai / 才)
                :aspect process)
            :op3 (s10hy / 祸延-00
                :ARG0 (s10ky / 口业 :mod (s10rh / 任何))
                :ARG1 (s10zs / 子孙)
                :mod (s10dou / 都)
                :condition (s10zao / 造-01
                    :ARG0 s10wo
                    :ARG1 s10ky
                    :aspect performance)
                :aspect state))
        :temporal (s10dt / date-entity :day 6)
        :temporal (s10j / 接受-01
            :ARG0 s10p
            :ARG1 (s10fa / 访问-01 :ARG0 (s10me / 媒体) :aspect performance)
            :aspect performance)
        :mod (s10bi / 并)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11m / 议员
        :quant 28
        :unit (s11w / 位)
        :example (s11e / and
            :op1 (s11p / person
                :name (s11n / name :op1 "张维倩")
                :ARG1-of (s11h / have-org-role-91
                    :ARG2 (s11t / 党团
                        :mod (s11d / political-party
                            :name (s11n2 / name :op1 "民主" :op2 "进步" :op3 "党"))
                        :part-of (s11c / government-organization
                            :name (s11n3 / name :op1 "新北市" :op2 "议会")))
                    :ARG3 (s11z / 总召)))
            :op2 (s11dg / 等)))
    :ARG1 (s11j / 捐出-01
        :ARG0 (s11r / 人 :mod (s11mei / 每))
        :ARG1 (s11s / 薪资 :quant 2000 :unit (s11y / 元))
        :extent (s11q / monetary-quantity :quant 5.6 :unit (s11wy / 万元) :mod (s11gong / 共))
        :aspect performance)
    :temporal (s11d2 / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12j / 进行-01
        :ARG0 (s12w / person
            :name (s12n / name :op1 "王如意")
            :ARG1-of (s12h / have-org-role-91
                :ARG2 (s12o / 办公室
                    :mod (s12gh / 国会)
                    :possessor (s12z / person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12h2 / have-org-role-91
                            :ARG2 (s12d / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12l / 立法委员))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12c / 对比-01
            :ARG1 (s12m / and
                :op1 (s12ju / 捐-01
                    :ARG0 (s12zy / 职员
                        :mod (s12qt / 全体)
                        :part-of (s12ci / government-organization
                            :name (s12n4 / name :op1 "金门县" :op2 "议会")))
                    :ARG1 (s12sd / 所得
                        :mod (s12sz / 薪资 :quant 1 :unit (s12ri / 日)))
                    :aspect performance)
                :op2 (s12dg / 等))
            :aspect performance)
        :aspect performance)
    :op2 (s12cl / 称-02
        :ARG0 s12w
        :ARG1 (s12lp / 离谱-01
            :ARG0 (s12je / 金额
                :ARG1-of (s12i1 / identity-91
                    :ARG2 (s12mq / monetary-quantity :quant 5.6 :unit (s12wy / 万元))
                    :aspect state))
            :degree intensifier
            :aspect state)
        :aspect performance)
    :op3 (s12zh / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言 :possessor s12w)
        :ARG2 (s12ls / 勒索 :mod (s12dd / 道德))
        :mod (s12gs / 广)
        :aspect state)
    :op4 (s12yy / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12k / person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12h3 / have-org-role-91
                    :ARG2 s12d
                    :ARG3 (s12zx / 主席)))
            :temporal (s12ng / 过往)
            :temporal (s12nei / 内
                :op1 (s12r / have-org-role-91
                    :ARG1 s12k
                    :ARG3 (s12sz2 / 市长
                        :mod (s12tb / city
                            :name (s12n6 / name :op1 "台北市")))
                    :aspect state))
            :ARG1-of (s12ii / identity-91
                :ARG2 (s12ct / and
                    :op1 (s12tt / 讨厌-01
                        :ARG0 s12k
                        :ARG1 (s12jy / 捐-01
                            :ARG1 (s12xs / 薪水 :quant 1 :unit (s12gy / 个月))
                            :condition (s12yj / 遇到-00
                                :ARG1 (s12zn / 灾难
                                    :example (s12ex / and
                                        :op1 (s12dz / 地震)
                                        :op2 (s12dg2 / 等)))
                                :aspect performance)
                            :aspect performance)
                        :aspect state)
                    :op2 (s12q / and
                        :op1 (s12tn / 贪污-01
                            :ARG0 (s12wo / person :refer-person 1st :refer-number singular)
                            :polarity -
                            :aspect state)
                        :op2 (s12yo / have-91
                            :ARG1 s12wo
                            :ARG2 (s12qi / 钱 :quant (s12dn / 那么多))
                            :mode interrogative
                            :aspect state)))
                :aspect state))
        :purpose (s12pj / 批评-01
            :ARG0 s12wm
            :ARG1 s12w
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13p / person
        :name (s13n / name :op1 "张启楷")
        :mod (s13b / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13d / 捐-01
                :ARG0 (s13r / 人 :mod (s13ge / 每个))
                :ARG1 (s13dc / umr-unknown)
                :aspect performance)
            :ARG2 (s13x / 心意 :quant 1 :unit (s13f / 份))
            :mod (s13dou / 都)
            :temporal (s13t / 节骨眼 :mod (s13jc / 救灾) :mod (s13zh / 这))
            :aspect state)
        :op2 (s13e / exist-91
            :ARG2 (s13w / 问题 :topic (s13m / umr-unknown))
            :polarity -
            :aspect state)
        :op3 (s13y / have-mod-91
            :ARG1 (s13u / person
                :refer-person incl
                :refer-number plural
                :mod (s13tw / 台湾人))
            :ARG2 (s13yx / 一心)
            :concessive-condition (s13o / or
                :op1 (s13wz / 物质)
                :op2 (s13js / 精神))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (document-creation-time :before s1d)
               (s1d :overlap s1f)
               (s1f :overlap s1e)
               (document-creation-time :before s2x)
               (s2x :overlap s2o)
               (s2x :overlap s2h)
               (s2x :overlap s2r)
               (s2x :overlap s2i)
               (s2x :overlap s2v)
               (document-creation-time :before s3f)
               (s3f :overlap s3e)
               (document-creation-time :before s3d1)
               (document-creation-time :before s3d2)
               (s3d1 :overlap s3f)
               (s3d2 :overlap s3f)
               (document-creation-time :before s4c)
               (document-creation-time :before s4v)
               (document-creation-time :before s4dt)
               (s4dt :overlap s4c)
               (s4c :overlap s4e)
               (s4c :overlap s4l1)
               (s4c :overlap s4l2)
               (s4c :overlap s4l3)
               (s4c :overlap s4l4)
               (s4c :overlap s4b1)
               (s4c :overlap s4b2)
               (s4c :overlap s4s)
               (s4c :overlap s4v)
               (document-creation-time :before s5s)
               (document-creation-time :before s5q2)
               (s5s :overlap s5r)
               (s5r :overlap s5f)
               (s5f :overlap s5e)
               (s5s :before s5q2)
               (s5q2 :overlap s5jj)
               (s5jj :overlap s5yy)
               (document-creation-time :before s6f)
               (s6f :overlap s6y)
               (s6y :overlap s6e)
               (document-creation-time :before s7f)
               (document-creation-time :before s7i)
               (document-creation-time :before s7d)
               (s7f :overlap s7e)
               (s7f :overlap s7r)
               (s7i :overlap s7l)
               (s7d :overlap s7l)
               (document-creation-time :before s9t)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9t)
               (s9t :overlap s9s)
               (s9t :overlap s9o)
               (document-creation-time :before s10b)
               (document-creation-time :before s10m)
               (document-creation-time :before s10x)
               (document-creation-time :before s10dt)
               (s10b :before s10fb)
               (s10b :after s10m)
               (s10b :overlap s10r)
               (s10b :overlap s10i)
               (s10dt :overlap s10x)
               (s10x :overlap s10j)
               (s10x :overlap s10xf)
               (s10x :overlap s10xz)
               (s10x :overlap s10hy)
               (s10hy :overlap s10zao)
               (document-creation-time :before s11x)
               (document-creation-time :before s11d2)
               (s11d2 :overlap s11x)
               (s11x :overlap s11j)
               (document-creation-time :before s12j)
               (document-creation-time :before s12cl)
               (document-creation-time :before s12zh)
               (document-creation-time :before s12yy)
               (s12j :overlap s12c)
               (s12c :overlap s12ju)
               (s12cl :overlap s12lp)
               (s12yy :overlap s12pj)
               (s12yy :overlap s12tt)
               (s12tt :overlap s12jy)
               (s12jy :overlap s12yj)
               (s12yy :overlap s12tn)
               (s12yy :overlap s12yo)
               (document-creation-time :before s13c)
               (s13c :overlap s13i)
               (s13i :overlap s13d)
               (s13c :overlap s13e)
               (s13c :overlap s13y))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1e)
            (author :full-affirmative s2x)
            (author :full-affirmative s2o)
            (author :full-affirmative s2h)
            (author :full-affirmative s2r)
            (author :full-affirmative s2i)
            (author :full-affirmative s2v)
            (author :full-affirmative s3f)
            (author :full-affirmative s3e)
            (author :full-affirmative s4c)
            (author :full-affirmative s4l1)
            (author :full-affirmative s4l2)
            (author :full-affirmative s4l3)
            (author :full-affirmative s4l4)
            (author :full-affirmative s4b1)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4s)
            (author :full-affirmative s4v)
            (author :full-affirmative s5s)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (author :full-affirmative s5q2)
            (author :full-affirmative s5jj)
            (author :full-affirmative s5yy)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7r)
            (author :full-affirmative s7i)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s9o)
            (author :full-affirmative s10b)
            (author :full-affirmative s10r)
            (author :full-affirmative s10i)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10m)
            (author :full-affirmative s10x)
            (author :full-affirmative s10j)
            (author :full-affirmative s10xf)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10zao)
            (author :full-affirmative s11x)
            (author :full-affirmative s11j)
            (author :full-affirmative s12j)
            (author :full-affirmative s12c)
            (author :full-affirmative s12ju)
            (author :full-affirmative s12cl)
            (author :full-affirmative s12lp)
            (author :full-affirmative s12zh)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12pj)
            (author :full-affirmative s12r)
            (author :full-affirmative s12tt)
            (author :full-affirmative s12jy)
            (author :full-affirmative s12yj)
            (author :full-negative s12tn)
            (author :full-affirmative s12yo)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13d)
            (author :full-negative s13e)
            (author :full-affirmative s13y))
    :coref ((s1e :same-event s2k)
            (s2k :same-event s3e)
            (s3e :same-event s4e)
            (s4e :same-event s5e)
            (s5e :same-event s6e)
            (s1f :same-event s5f)
            (s1c :same-entity s9c)
            (s3r :same-entity s4r)
            (s4tw :same-entity s7c)
            (s9p :same-entity s10p)
            (s11q :same-entity s12mq)
            (s12z :same-entity s13p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 发生-01
    :ARG1 (s1b / 地震-01
        :mod (s1c / 逆冲)
        :aspect performance)
    :place (s1d / 近海
        :part-of (s1e / county
            :name (s1f / name :op1 "台湾" :op2 "花莲" :op3 "县")))
    :temporal (s1g / date-entity :year 2024 :month 4 :day 3 :time "7h58m09s")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / 显示-01
    :ARG0 (s2b / 资料
        :mod (s2c / 观测-01
            :ARG0 (s2d / government-organization
                :name (s2e / name :op1 "中央" :op2 "气象署"))
            :aspect performance))
    :ARG1 (s2f / and
        :op1 (s2g / have-place-91
            :ARG1 (s2h / 震中)
            :ARG2 (s2i / and
                :op1 (s2j / location :direction (s2k / 北) :quant 23.77 :unit (s2l / 度))
                :op2 (s2m / location :direction (s2n / 东) :quant 121.66 :unit (s2o / 度)))
            :aspect state)
        :op2 (s2p / 达到-01
            :ARG0 (s2q / 震级
                :mod (s2r / 里氏)
                :possessor (s2s / 地震-01 :aspect performance))
            :ARG1 (s2t / seismic-quantity :quant 7.2 :unit (s2u / 级))
            :aspect state)
        :op3 (s2v / identity-91
            :ARG1 (s2w / 震源深度)
            :ARG2 (s2x / distance-quantity :quant 15.5 :unit (s2y / 千米))
            :aspect state)
        :op4 (s2z / 观测-01
            :ARG0 s2d
            :ARG1 (s2aa / and
                :op1 (s2ab / 烈度
                    :mod (s2ac / 最大)
                    :mod (s2ad / 6强)
                    :place (s2ae / 分级
                        :mod (s2af / 地震)
                        :possessor s2d))
                :op2 (s2ag / 烈度
                    :quant 8
                    :unit (s2ah / 度)
                    :place (s2ai / 表
                        :mod (s2aj / 麦加利)
                        :topic (s2ak / 烈度
                            :mod (s2al / 地震)))))
            :place (s2am / human-settlement
                :name (s2an / name :op1 "花莲" :op2 "县" :op3 "秀林" :op4 "乡" :op5 "和平" :op6 "村"))
            :mod (s2ao / 并)
            :aspect performance)
    :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 发布-01
    :ARG1 (s3b / 警报
        :quant 2
        :unit (s3c / 则)
        :mod (s3d / 国家级))
    :place (s3e / region
        :name (s3f / name :op1 "全" :op2 "台"))
    :mod (s3g / 共)
    :temporal (s3h / 期间
        :op1 (s3i / 地震-01 :aspect performance))
    :temporal (s3j / and
        :op1 (s3k / date-entity :time "7h58m18s")
        :op2 (s3l / date-entity :time "7h58m24s")
        :mod (s3m / 分别))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4a / 造成-01
        :ARG0 (s4b / 地震-01
            :mod (s4c / 该次)
            :aspect performance)
        :ARG1 (s4d / and
            :op1 (s4e / 罹难-01 :ARG1 (s4f / 人 :quant 17) :aspect performance)
            :op2 (s4g / 受伤-01 :ARG1 (s4h / 人 :quant 1155) :aspect performance)
            :op3 (s4i / 留置-01 :ARG1 (s4j / 人 :quant 37) :aspect performance)
            :op4 (s4k / 失联-01 :ARG1 (s4l / 人 :quant 2) :aspect performance))
        :ARG2 (s4m / and
            :op1 (s4n / or
                :op1 (s4o / 倒塌-01 :ARG0 (s4p / 房屋 :quant (s4q / 多) :unit (s4u / 栋)) :aspect performance)
                :op2 (s4t / 半倒-01 :ARG0 s4p :aspect performance))
            :op2 (s4v / 损毁-01
                :ARG1 (s4w / 基建
                    :example (s4x / and
                        :op1 (s4y / 道路 :quant (s4ab0 / 许多))
                        :op2 (s4aa / 桥梁)
                        :op3 (s4ab / 维生流水线)
                        :op4 (s4ac / 学校)
                        :op5 (s4ad / 等)))
                :extent (s4ae / 程度 :mod (s4af / 不同))
                :aspect state))
        :place (s4ao / region
            :name (s4ap0 / name :op1 "全" :op2 "台"))
        :temporal (s4ap / 截至
            :op1 (s4aq / date-entity :year 2024 :month 4 :day 13 :time "11h45m"))
        :aspect performance)
    :op2 (s4ag / have-degree-91
        :ARG1 (s4ah / 灾情
            :place (s4ai / 东部
                :part-of (s4aj / country
                    :name (s4ak / name :op1 "台湾"))))
        :ARG2 (s4al / 严重)
        :ARG3 (s4am / 最)
        :ARG5 (s4an / 其中)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 停驶-01
        :ARG1 (s5c / and
            :op1 (s5d / railway-line :name (s5e / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5f / railway-line :name (s5g / name :op1 "高铁"))
            :op3 (s5h / 系统 :mod (s5i / 捷运) :mod (s5j / 各)))
        :mod (s5k / 一度)
        :mod (s5l / 全面)
        :reason (s5m / 适逢-01
            :ARG0 (s5n / 发生-01
                :ARG1 (s5o / 地震-01 :aspect performance)
                :aspect performance)
            :ARG1 (s5p / 时段 :mod (s5q / 通勤) :mod (s5r / 高峰))
            :aspect state)
        :aspect performance)
    :op2 (s5s / 启动-01
        :ARG0 (s5t / 业者 :mod (s5u / 客运) :quant (s5v / 多) :unit (s5w / 家))
        :ARG1 (s5x / 接驳-01
            :mod (s5y / 临时)
            :purpose (s5z / 疏运-00
                :ARG1 (s5aa / 人潮 :mod (s5ab / 通勤))
                :aspect process)
            :aspect process)
        :temporal (s5ac / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 封闭-01
    :ARG1 (s6b / and
        :op1 (s6c / road :name (s6d / name :op1 "中横" :op2 "公路"))
        :op2 (s6e / road :name (s6f / name :op1 "苏花" :op2 "公路"))
        :op3 (s6g / road :name (s6h / name :op1 "苏花改")))
    :cause (s6i / 影响-01
        :ARG0 (s6j / 地震-01 :aspect performance)
        :ARG1 s6b
        :aspect performance)
    :mod (s6k / 均)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 发生-01
        :ARG1 (s7c / 地震-01
            :quant 7
            :unit (s7d / 次)
            :ARG1-of (s7e / 达到-01
                :ARG0 (s7f / 规模)
                :ARG1 (s7g / at-least :op1 7.0)
                :aspect state))
        :place (s7h / country :name (s7i / name :op1 "台湾"))
        :temporal (s7j / 间
            :op1 (s7k / temporal-quantity :quant 50 :unit (s7l / 年) :temporal (s7m / 过去)))
        :mod (s7n / 共)
        :aspect performance)
    :op2 (s7o / identity-91
        :ARG1 (s7p / 地震-01
            :mod (s7q / 最近)
            :quant 1
            :unit (s7r / 次)
            :ARG1-of (s7s / 达到-01
                :ARG0 (s7t / 震级)
                :ARG1 (s7u / at-least :op1 7.0)
                :aspect state))
        :ARG2 (s7v / earthquake
            :name (s7w / name :op1 "恒春" :op2 "地震")
            :temporal (s7x / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 贴出-01
        :ARG0 (s9c / person
            :name (s9d / name :op1 "傅崐萁")
            :ARG1-of (s9e / have-org-role-91
                :ARG2 (s9f / political-party
                    :name (s9g / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9h / 籍))
            :ARG1-of (s9i / have-org-role-91
                :ARG3 (s9j / 委员
                    :mod (s9k / 立法)
                    :place (s9l / county
                        :name (s9m / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9n / 状况
            :mod (s9o / 灾情)
            :possessor s9c)
        :ARG2 (s9p / platform :name (s9q / name :op1 "Facebook"))
        :temporal (s9r / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9s / 散落-00
        :ARG0 (s9t / 物品 :place (s9u / 中 :op1 (s9v / 屋)))
        :place (s9w / 地 :quant 1)
        :aspect performance)
    :op3 (s9x / 外宿-00
        :ARG0 (s9y / and
            :op1 s9c
            :op2 (s9z / person
                :name (s9aa / name :op1 "徐榛蔚")
                :ARG1-of (s9ab / have-rel-role-92
                    :ARG2 s9c
                    :ARG3 (s9ac / 妻子))
                :ARG1-of (s9ad / have-org-role-91
                    :ARG3 (s9ae / 县长
                        :place (s9af / county
                            :name (s9ag / name :op1 "花莲" :op2 "县"))))))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / consecutive
    :op1 (s10b / 批评-02
        :ARG0 (s10c / 网友 :quant (s10d / 大批))
        :ARG1 (s10e / person :name (s10f / name :op1 "傅崐萁"))
        :ARG2 (s10g / and
            :op1 (s10h / 收到-01
                :ARG0 s10e
                :ARG1 (s10i / 礼)
                :result (s10j / 软-00 :ARG1 (s10k / 手) :aspect state)
                :aspect performance)
            :op2 (s10l / identity-91
                :ARG1 (s10m / implicit-argument)
                :ARG2 (s10n / 民脂民膏)
                :mod (s10o / 都)
                :aspect state)
            :op3 (s10p / 等))
        :temporal (s10q / 后
            :op1 (s10r / 发布-01 :ARG1 (s10s / 视频) :aspect performance))
        :aspect performance)
    :op2 (s10t / 移除-00
        :ARG0 s10e
        :ARG1 s10s
        :aspect performance)
    :op3 (s10u / 表示-01
        :ARG0 s10e
        :ARG1 (s10v / and
            :op1 (s10w / 惜福-00
                :ARG0 (s10x / person :refer-person 1st :refer-number plural)
                :temporal (s10y / 自古以来)
                :topic (s10z / and
                    :op1 (s10aa / 灾 :mod (s10ab / 大))
                    :op2 (s10ac / 难 :mod (s10ad / 大)))
                :aspect habitual)
            :op2 (s10ae / 息灾-00
                :ARG0 s10x
                :mod (s10af / 才)
                :aspect habitual)
            :op3 (s10ag / 祸延-00
                :ARG1 (s10ah / 子孙)
                :condition (s10ai / 造-00
                    :ARG1 (s10aj / 口业 :mod (s10ak / 任何))
                    :aspect habitual)
                :mod (s10al / 都)
                :aspect habitual))
        :temporal (s10am / 接受-01
            :ARG0 s10e
            :ARG1 (s10an / 访问-00 :ARG0 (s10ao / 媒体) :aspect performance)
            :temporal (s10ap / date-entity :day 6)
            :aspect performance)
        :mod (s10aq / 并)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11b / 议员
        :quant 28
        :unit (s11c / 位)
        :example (s11d / and
            :op1 (s11e / person
                :name (s11f / name :op1 "张维倩")
                :ARG1-of (s11g / have-org-role-91
                    :ARG2 (s11h / 党团
                        :mod (s11i / political-party
                            :name (s11j / name :op1 "民主" :op2 "进步" :op3 "党"))
                        :part-of (s11k / government-organization
                            :name (s11l / name :op1 "新北市" :op2 "议会")))
                    :ARG3 (s11m / 总召)))
            :op2 (s11n / 等)))
    :ARG1 (s11o / 捐出-01
        :ARG0 s11b
        :ARG1 (s11p / 薪资 :quant 2000 :unit (s11q / 元))
        :mod (s11r / 每人)
        :extent (s11s / monetary-quantity :quant 5.6 :unit (s11t / 万元) :mod (s11u / 共))
        :aspect performance)
    :temporal (s11v / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 进行-01
        :ARG0 (s12c / person
            :name (s12d / name :op1 "王如意")
            :ARG1-of (s12e / have-org-role-91
                :ARG2 (s12f / 办公室
                    :mod (s12g / 国会)
                    :possessor (s12h / person
                        :name (s12i / name :op1 "张启楷")
                        :ARG1-of (s12j / have-org-role-91
                            :ARG2 (s12k / political-party
                                :name (s12l / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12m / 委员 :mod (s12n / 立法)))))
                :ARG3 (s12o / 主任)))
        :ARG1 (s12p / 对比
            :instrument (s12q / and
                :op1 (s12r / 捐-01
                    :ARG0 (s12s / 职员
                        :mod (s12t / 全体)
                        :part-of (s12u / government-organization
                            :name (s12v / name :op1 "金门县" :op2 "议会")))
                    :ARG1 (s12w / 所得 :mod (s12x / 薪资) :duration (s12y / temporal-quantity :quant 1 :unit (s12z / 日)))
                    :aspect performance)
                :op2 (s12aa / 等)))
        :mod (s12ab / 则)
        :aspect performance)
    :op2 (s12ac / 称-02
        :ARG0 s12c
        :ARG1 (s12ad / 离谱-01
            :ARG0 (s12ae / 金额
                :ARG1-of (s12af / identity-91
                    :ARG2 (s12ag / monetary-quantity :quant 5.6 :unit (s12ah / 万元))))
            :mod (s12ai / 太)
            :aspect state)
        :aspect state)
    :op3 (s12aj / 质疑-01
        :ARG0 (s12ak / 公众)
        :ARG1 (s12al / identity-91
            :ARG1 (s12am / 发言 :possessor s12c)
            :ARG2 (s12an / 勒索 :mod (s12ao / 道德))
            :aspect state)
        :temporal (s12ap / 其后)
        :mod (s12aq / 广)
        :aspect performance)
    :op4 (s12ar / 引用-01
        :ARG0 (s12as / 网民)
        :ARG1 (s12at / 言论
            :ARG0 (s12au / person
                :name (s12av / name :op1 "柯文哲")
                :ARG1-of (s12aw / have-org-role-91
                    :ARG2 s12k
                    :ARG3 (s12ax / 主席)))
            :temporal (s12ay / 任内 :op1 (s12az / 台北市长))
            :temporal (s12ba / 过往))
        :purpose (s12bb / 批评-01
            :ARG0 s12as
            :ARG1 s12am
            :ARG2 (s12bc / 讨厌-01
                :ARG0 s12au
                :ARG1 (s12bd / 捐-01
                    :ARG0 (s12be / implicit-argument)
                    :ARG1 (s12bf / 薪水)
                    :duration (s12bg / temporal-quantity :quant 1 :unit (s12bh / 月))
                    :condition (s12bi / 遇到-00
                        :ARG1 (s12bj / 灾难
                            :example (s12bk / and
                                :op1 (s12bl / 地震)
                                :op2 (s12bm / 等)))
                        :aspect performance)
                    :aspect performance)
                :mod (s12bn / 最)
                :aspect state)
            :aspect performance)
        :mod (s12bo / 更)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 称-02
    :ARG0 (s13b / person
        :name (s13c / name :op1 "张启楷")
        :mod (s13d / 本人))
    :ARG1 (s13e / and
        :op1 (s13f / identity-91
            :ARG1 (s13g / 捐-01
                :ARG0 (s13h / 人 :mod (s13i / 每个))
                :ARG1 (s13j / 多少)
                :aspect performance)
            :ARG2 (s13k / 心意 :quant 1 :unit (s13l / 份))
            :temporal (s13m / 节骨眼 :mod (s13n / 救灾) :mod (s13o / 这))
            :mod (s13p / 都)
            :aspect state)
        :op2 (s13q / exist-91
            :ARG2 (s13r / 问题 :topic (s13s / 多少))
            :polarity -
            :aspect state)
        :op3 (s13t / have-mod-91
            :ARG1 (s13u / 人
                :mod (s13v / country :name (s13w / name :op1 "台湾"))
                :refer-person incl
                :refer-number plural)
            :ARG2 (s13x / 一心)
            :ARG1-of (s13y / have-concessive-condition-91
                :ARG2 (s13z / or
                    :op1 (s13aa / 物质)
                    :op2 (s13ab / 精神)))
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s1g :overlap s1a)
               (s1a :overlap s2a)
               (s2a :overlap s2c)
               (s2a :overlap s2g)
               (s2a :overlap s2p)
               (s2a :overlap s2v)
               (s2a :overlap s2z)
               (s1a :overlap s3a)
               (s3a :overlap s3i)
               (s3a :overlap s3k)
               (s3a :overlap s3l)
               (s1a :overlap s4a)
               (s4a :overlap s4e)
               (s4a :overlap s4g)
               (s4a :overlap s4i)
               (s4a :overlap s4k)
               (s4aq :overlap s4a)
               (s4a :overlap s4o)
               (s4a :overlap s4t)
               (s4a :overlap s4v)
               (s4a :overlap s4ag)
               (document-creation-time :before s5b)
               (s5b :overlap s5m)
               (s5b :overlap s5n)
               (s5b :before s5s)
               (s5s :overlap s5x)
               (s5x :overlap s5z)
               (document-creation-time :before s6a)
               (s6a :overlap s6i)
               (document-creation-time :before s7b)
               (s7b :overlap s7e)
               (s7b :before s7o)
               (s7x :overlap s7o)
               (document-creation-time :before s9b)
               (s9r :overlap s9b)
               (s9b :overlap s9s)
               (s9b :overlap s9x)
               (document-creation-time :before s10b)
               (s10b :after s10r)
               (s10b :overlap s10h)
               (s10b :overlap s10l)
               (s10b :before s10t)
               (s10t :before s10u)
               (s10ap :overlap s10am)
               (s10am :overlap s10u)
               (s10u :overlap s10w)
               (s10u :overlap s10ae)
               (s10u :overlap s10ag)
               (s10ag :overlap s10ai)
               (document-creation-time :before s11a)
               (s11v :overlap s11a)
               (s11a :overlap s11o)
               (document-creation-time :before s12b)
               (s12b :overlap s12r)
               (s12b :overlap s12ac)
               (s12ac :overlap s12ad)
               (s12ac :before s12aj)
               (s12aj :before s12ar)
               (s12ar :overlap s12bb)
               (s12bb :overlap s12bc)
               (s12bc :overlap s12bd)
               (s12bd :overlap s12bi)
               (document-creation-time :before s13a)
               (s13a :overlap s13g)
               (s13a :overlap s13f)
               (s13a :overlap s13q)
               (s13a :overlap s13t))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1b)
            (author :full-affirmative s2a)
            (author :full-affirmative s2c)
            (author :full-affirmative s2g)
            (author :full-affirmative s2p)
            (author :full-affirmative s2v)
            (author :full-affirmative s2z)
            (author :full-affirmative s3a)
            (author :full-affirmative s3i)
            (author :full-affirmative s4a)
            (author :full-affirmative s4b)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4i)
            (author :full-affirmative s4k)
            (author :full-affirmative s4o)
            (author :full-affirmative s4t)
            (author :full-affirmative s4v)
            (author :full-affirmative s4ag)
            (author :full-affirmative s5b)
            (author :full-affirmative s5m)
            (author :full-affirmative s5n)
            (author :full-affirmative s5o)
            (author :full-affirmative s5s)
            (author :full-affirmative s5x)
            (author :full-affirmative s5z)
            (author :full-affirmative s6a)
            (author :full-affirmative s6i)
            (author :full-affirmative s6j)
            (author :full-affirmative s7b)
            (author :full-affirmative s7c)
            (author :full-affirmative s7e)
            (author :full-affirmative s7o)
            (author :full-affirmative s7p)
            (author :full-affirmative s7s)
            (author :full-affirmative s9b)
            (author :full-affirmative s9s)
            (author :full-affirmative s9x)
            (author :full-affirmative s10b)
            (author :full-affirmative s10r)
            (author :full-affirmative s10t)
            (author :full-affirmative s10u)
            (author :full-affirmative s10am)
            (author :full-affirmative s10an)
            (s10b :full-affirmative s10h)
            (s10b :full-affirmative s10l)
            (s10u :full-affirmative s10w)
            (s10u :full-affirmative s10ae)
            (s10u :full-affirmative s10ag)
            (s10u :full-affirmative s10ai)
            (author :full-affirmative s11a)
            (s11a :full-affirmative s11o)
            (author :full-affirmative s12b)
            (author :full-affirmative s12r)
            (author :full-affirmative s12ac)
            (s12ac :full-affirmative s12ad)
            (author :full-affirmative s12aj)
            (author :full-affirmative s12al)
            (author :full-affirmative s12ar)
            (author :full-affirmative s12bb)
            (s12bb :full-affirmative s12bc)
            (s12bc :full-affirmative s12bd)
            (s12bc :full-affirmative s12bi)
            (author :full-affirmative s13a)
            (s13a :full-affirmative s13g)
            (s13a :full-affirmative s13f)
            (s13a :full-negative s13q)
            (s13a :full-affirmative s13t))
    :coref ((s1b :same-event s2s)
            (s1b :same-event s3i)
            (s1b :same-event s4b)
            (s1b :same-event s5o)
            (s1b :same-event s6j)
            (s2d :same-entity s2d)
            (s9c :same-entity s10e)
            (s11s :same-entity s12ag)
            (s12h :same-entity s13b)
            (s12k :same-entity s12k)))

Correction to the coref block, which should read:

    :coref ((s1b :same-event s2s)
            (s1b :same-event s3i)
            (s1b :same-event s4b)
            (s1b :same-event s5o)
            (s1b :same-event s6j)
            (s9c :same-entity s10e)
            (s11s :same-entity s12ag)
            (s12h :same-entity s13b))

The two self-loop triples `(s2d :same-entity s2d)` and `(s12k :same-entity s12k)` in the block above should be dropped.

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
  the gold has, you do not: 发生-01 :place 近海; 发生-01 :time date-entity; 发生-01 :mod 上午
  you have, the gold does not: 地震-01 :ARG0 近海; 地震-01 :aspect performance; 发生-01 :temporal date-entity; date-entity :dayperiod 上午
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; 震级 :mod 地震; 深度 :possessor 震源; and :op2 观测; 观测; 观测 :ARG1 and; and; and :op1 identity-91; identity-91; identity-91 :ARG1 earthquake; earthquake ... (27 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect activity; have-place-91 :aspect state; 震级 :possessor 地震-01; 地震-01; 地震-01 :aspect performance; seismic-quantity :mod ML; ML; 深度 :mod 震源; identity-91 :aspect state; and :op4 观测-01; 观测-01 ... (24 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; 期间 :op1 地震; 地震; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :place region; 期间 :op1 地震-01; 地震-01; 地震-01 :aspect performance; 发布-01 :temporal and; date-entity :time "7h58m18s"; date-entity :time "7h58m24s"; 发布-01 :mod 共; 共; 发布-01 :mod 分别; 分别
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01 :ARG1 房屋; and :op3 损毁-01; 损毁-01 :ARG1 and; and :op3 流水线; 流水线; 流水线 :mod 维生; 维生; have-degree-92 :ARG3 损毁-01 ... (13 more)
  you have, the gold does not: and :op1 造成-01; 造成-01 :ARG0 地震-01; 地震-01; 地震-01 :mod 该次; 该次; 地震-01 :aspect performance; and :op1 or; or; or :op1 倒塌-01; 倒塌-01 :ARG0 房屋; 房屋 :quant 多; 多; 房屋 :unit 栋; 栋 ... (26 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: 业者 :mod 客运; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance; 启动-01 :mod 临时; 启动-01 :mod 后续 ... (8 more)
  you have, the gold does not: 停驶-01 :reason 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :aspect performance; 发生-01 :aspect performance; 适逢-01 :aspect state; 业者 :quant 多; 多; 业者 :unit 家; 家; 业者 :topic 客运; 启动-01 :ARG1 接驳-01; 接驳-01 :mod 临时 ... (6 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 影响-01 :ARG0 地震; 地震; 影响-01 :aspect performance
  you have, the gold does not: 影响-01 :ARG0 地震-01; 地震-01; 地震-01 :aspect performance; 影响-01 :ARG1 and; 影响-01 :aspect state
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name ... (13 more)
  you have, the gold does not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :ARG0 country; country; country :name name; 地震-01 :quant 7; 地震-01 :unit 次; 地震-01 :mod 规模; 规模; 达到-01 :ARG0 规模; 达到-01; 达到-01 :ARG1 at-least; at-least; at-least :op1 7.0 ... (24 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state ... (25 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG1 person; have-org-role-91 :ARG3 立法委员; 立法委员; 立法委员 :mod county; name :op2 "县"; 状况 :topic 灾情; 状况 :possessor person ... (26 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive; consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到 ... (51 more)
  you have, the gold does not: and :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :quant 大批; 大批; 批评-02 :ARG1 person; 批评-02 :ARG2 and; and :op1 收-01; 收-01; 收-01 :ARG0 person; 收-01 :ARG1 礼; 礼; 收-01 :extent have-mod-91; have-mod-91 ... (60 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name; name ... (6 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example and; and; and :op1 person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 党团; 党团 :mod political-party; government-organization :part 党团; government-organization; government-organization :name name; name :op2 "议会"; have-org-role-91 :ARG3 总召 ... (14 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person; individual-person :name name ... (71 more)
  you have, the gold does not: and :op1 进行-01; 进行-01 :ARG0 person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor person; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-party; political-party; political-party :name name; have-org-role-91 :ARG3 立法委员; 立法委员; have-org-role-91 :ARG3 主任 ... (87 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 多少; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91 ... (12 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :ARG1 umr-unknown; umr-unknown; 捐-01 :aspect performance; identity-91 :ARG2 心意; identity-91 :mod 都; 都; identity-91 :temporal 节骨眼 ... (25 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 疏运(s5)); (author :full-affirmative 启动-01(s5)); (影响-01(s6) :after 封闭-01(s6)); (author :full-affirmative 封闭-01(s6)) ... (52 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (发生-01(s1) :overlap 地震-01(s1)); (author :full-affirmative 地震-01(s1)); (显示-01(s2) :overlap 观测-01(s2)); (显示-01(s2) :overlap have-place-91(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative have-place-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震-01(s1) :same-event 地震-01(s2)); (document-creation-time :before 发布-01(s3)); (发布-01(s3) :overlap 地震-01(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 发布-01(s3)); (date-entity(s3) :overlap 发布-01(s3)); (author :full-affirmative 地震-01(s3)); (地震-01(s2) :same-event 地震-01(s3)); (document-creation-time :before have-mod-91(s4)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 地震-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)) ... (89 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :time date-entity; 发生-01 :mod 上午; 上午
  you have, the gold does not: 地震-01 :aspect performance; 发生-01 :temporal date-entity
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; 震级 :mod 地震; identity-91 :ARG1 深度; 深度; 深度 :possessor 震源; 震源; 显示-01 :aspect state; and :op2 观测; 观测; 观测 :ARG1 and; and ... (31 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect performance; have-place-91 :aspect state; 震级 :possessor 地震-01; 地震-01; 地震-01 :aspect performance; identity-91 :ARG1 震源深度; 震源深度; identity-91 :aspect state; and :op4 观测-01; 观测-01; 观测-01 :ARG0 government-organization ... (25 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; 期间 :op1 地震; 地震; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :place region; 发布-01 :mod 共; 共; 期间 :op1 地震-01; 地震-01; 地震-01 :aspect performance; 发布-01 :temporal and; date-entity :time "7h58m18s"; date-entity :time "7h58m24s"; and :mod 分别; 分别
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 造成-01 :ARG0 地震; 地震; 地震 :place region; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01 :ARG1 房屋; and :op3 损毁-01; 损毁-01 :ARG1 and; and :op3 流水线; 流水线; 流水线 :mod 维生; 维生; have-degree-92 :ARG3 损毁-01 ... (14 more)
  you have, the gold does not: and :op1 造成-01; 造成-01 :ARG0 地震-01; 地震-01; 地震-01 :mod 该次; 该次; 地震-01 :aspect performance; and :op1 or; or; or :op1 倒塌-01; 倒塌-01 :ARG0 房屋; 房屋 :quant 多; 多; 房屋 :unit 栋; 栋 ... (30 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op2 高铁; 高铁; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance; 启动-01 :mod 临时 ... (10 more)
  you have, the gold does not: and :op2 railway-line; railway-line; railway-line :name name; name; name :op1 "高铁"; 停驶-01 :reason 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :aspect performance; 发生-01 :aspect performance; 时段 :mod 通勤; 适逢-01 :aspect state; 业者 :quant 多 ... (11 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: name :op1 "中横公路"; name :op1 "苏花公路"; 影响-01 :ARG0 地震; 地震; 封闭-01 :aspect performance
  you have, the gold does not: name :op1 "中横"; name :op2 "公路"; name :op1 "苏花"; name :op2 "公路"; 影响-01 :ARG0 地震-01; 地震-01; 地震-01 :aspect performance; 影响-01 :ARG1 and; 封闭-01 :aspect state
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name ... (13 more)
  you have, the gold does not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :quant 7; 地震-01 :unit 次; 达到-01 :ARG1 地震-01; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 at-least; at-least; at-least :op1 7.0; 达到-01 :aspect state; 发生-01 :place country; country ... (25 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; have-org-role-91 :aspect state; 贴出-01 :place platform; 贴出-01 :time date-entity; and :op2 外宿-01; 外宿-01 ... (20 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG3 籍; 籍; have-org-role-91 :ARG1 person; have-org-role-91 :ARG3 委员; name :op2 "县"; 状况 :possessor person; 贴出-01 :ARG2 platform ... (32 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到 ... (57 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :quant 大批; 大批; 批评-02 :ARG1 person; 批评-02 :ARG2 and; and :op1 收到-01; 收到-01; 收到-01 :ARG0 person; 收到-01 :ARG1 礼; 礼; 收到-01 :result 软-00; 软-00 ... (60 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name; name ... (5 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example and; and; and :op1 person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 党团; 党团 :mod political-party; government-organization :part 党团; government-organization; government-organization :name name; name :op2 "议会"; have-org-role-91 :ARG3 总召 ... (12 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person; individual-person :name name ... (79 more)
  you have, the gold does not: and :op1 进行-01; 进行-01 :ARG0 person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor person; have-org-role-91 :ARG1 person; have-org-role-91 :ARG2 political-party; political-party; political-party :name name; have-org-role-91 :ARG3 委员; 委员; 委员 :mod 立法 ... (80 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; and :op2 have-91; have-91 ... (13 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :aspect performance; identity-91 :ARG2 心意; identity-91 :temporal 节骨眼; 节骨眼 :mod 救灾; 节骨眼 :mod 这; 这; identity-91 :mod 都 ... (31 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 疏运(s5)); (author :full-affirmative 启动-01(s5)) ... (60 more)
  you have, the gold does not: (author :full-affirmative 地震-01(s1)); (发生-01(s1) :overlap 显示-01(s2)); (显示-01(s2) :overlap 观测-01(s2)); (显示-01(s2) :overlap have-place-91(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative have-place-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震-01(s1) :same-event 地震-01(s2)); (government-organization(s2) :same-entity government-organization(s2)); (发生-01(s1) :overlap 发布-01(s3)); (发布-01(s3) :overlap 地震-01(s3)); (发布-01(s3) :overlap date-entity(s3)); (发布-01(s3) :overlap date-entity(s3)); (author :full-affirmative 地震-01(s3)); (地震-01(s1) :same-event 地震-01(s3)); (发生-01(s1) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-01(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)) ... (79 more)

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
