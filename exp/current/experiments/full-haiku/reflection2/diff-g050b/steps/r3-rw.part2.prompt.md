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

- Format: write exactly one `# ::snt N` graph for each numbered sentence, using the document's own numbering. Each sentence is ONE rooted graph. Never write two or more top-level graphs under one `# ::snt`. If a sentence has several clauses, join them under `and`, `consecutive`, `but-91` or similar, or make one clause a `:cause`, `:purpose` or `:temporal` of the other. Never split a sentence into "15b" and never skip a sentence. The output must be final and clean: no "Note:" lines, no "draft" disclaimers, no fix-it instructions. Write each variable at its first use. Never use a variable you have not defined.
- Every concept node needs its own variable. This is the most costly error: in one run every node without a variable was lost, which was most of the document. The rule covers:
  - EVERY `name` node: `:name (s9n / name :op1 "傅崐萁")`, never `:name (name :op1 …)`.
  - Every role node: `(s9h / have-org-role-92 …)`, never `:ARG1-of (have-org-role-92 …)`.
  - Every `and`/`or`/`have-condition-91`/`identity-91`, and the top node of every graph: `(s5a / and …)`, `(s7b / but-91 …)`.
  - Every modifier, adverb, unit and number written as a word: `:mod (s2x4 / 自由)`, `:mod (s2b / 北纬)`, `:unit (s3x4 / 美分)`, `:quant (s13x2 / 约 :op1 100)`.
  - Never write `:mod 自由`, `:mod (北纬)` or `(and :op1 …)` without a variable. Never put two words in one node (`:mod (基本 生活所需)`).
  - Before you finish, check every "(" in your output: a slash must follow its variable.
  - Only attribute values stay bare: `-`, numbers, `intensifier`, `1st`, `plural`, `performance`, the strings inside `name`, and `:dayperiod`/`:ord` values inside their entity.
- Use only the roles in the specification. Invented roles such as `:poss`, `:location`, `:domain`, `:conj`, `:quantity`, `:time` on an event, or `:opN` under an event predicate are errors. Use `:possessor`, `:place`, `:temporal` and `:part`/`:part-of`. In the temporal group, never use relations that are not in the spec (`:contains`, `:same-event`).
- Do not put `:modal-strength` inside sentence graphs. Modal strength goes only in the document-level `:modal` group.
- Negation of an event (不, 没有, 不再, 再也没有) is NOT written as `:polarity -` in the graph. The event takes `(author :full-negative E)` in the modal group, and nothing else marks it.
  - "不 接受 纸币" is `(接受-01 :ARG1 纸币)` plus full-negative.
  - "不 再 需要 使用 …": the full-negative goes on the event that is actually negated (使用-01 in the gold).
  - "没有 多少 的 问题" is `(have-91 :ARG1 (问题 :mod (多少)))` plus full-negative.
- Lexical concepts are the Chinese words as written in the sentence (after segmentation): 年, 天, 小时, 米, 公里, 汽车, 医院, 人, 人们, 以为-01. English words such as year, car or think-01 are wrong. English is used only for abstract concepts (spec 2.1/2.2) and named-entity types.
- Predicates: look up EVERY verb, adjective predicate and event noun with propbank_lookup, and use a sense it lists (适逢-01 and 半倒-01 exist; do not write -00 for them). Use `-00` only when the lookup returns nothing (失联, 疏运, 息灾).
  - Senses confirmed by the gold: 设计-01, 授权-01 (ARG0 authorizer, ARG1 the thing authorized, e.g. 发行-01), 认为-01, 想-01 (also for 想办法), 方便-01 (ARG0 the people helped, ARG1 the activity, e.g. 购买-01), 获得-01, 生产-01, 发行-01, 通过-01, 停产-01, 中止-01, 刻有-01 (ARG1 = the thing carved on, ARG2 = what is carved), 头戴-01, 组成-01, 造成-01, 发布-01, 留置-01, 倒塌-01, 半倒-01, 损毁-01, 停驶-01, 启动-01, 接驳-01, 封闭-01, 影响-01, 贴出-01, 外宿-01, 散落-01, 批评-01, 移除-01, 表示-01, 接受-01, 访问-01, 宣布-01, 捐出-01, 捐-01, 收礼-01, 称-02, 质疑-01, 引用-01, 发言-01, 适逢-01, 一心-00, 遇袭-00, 相隔-00, 隔-00, 葬-00, 穿着-00, 运-02, 运回-01, 移送-01, 不治身亡-01, 营养不良-01, 致力于-01, 作为-02 (ARG0 the thing, ARG1 what it serves as), 混-03, 居-02 (ARG0 resident, ARG1 place), 来自-01 (ARG0 person, ARG1 origin), 简称-01 (ARG1 full name, ARG2 abbreviation), 用于-01 / 用以-01, 位于-01 (ARG0 the thing, ARG1 the place), 长达-01 (ARG0 thing, ARG1 length), 离-02 (ARG0 thing, ARG1 reference point, ARG2 distance), 予以-01 (ARG1 the action, e.g. 反击-01), 获-01, 得到-01, 发动-01 (ARG1 the attack event), 存活-01, 移动-01, 逃跑-01, 命中-01, 武装-01, 灭绝-01, 需-01, 安全-01, 薄-01 (ARG0), 别具一格-01 (ARG0), 有限-01 (ARG0), 少-01 (ARG1).
  - The gold departs from the PropBank numbering here: "X 发生 地震" is `(发生-01 :ARG1 (地震-01 …))`. 罹难-01, 受伤-01, 失联-00 and 留置-01 take the person as `:ARG1` ("17 人 罹难" is `(罹难-01 :ARG1 (人 :quant 17))`).
  - 要求: use 要求-02 when someone is asked to do something (ARG0 asker, ARG1 the person asked, ARG2 the requested action). Example: "要求 以色列 保证 …" is `(要求-02 :ARG0 法官 :ARG1 以色列 :ARG2 (保证-01 …))`. Use 要求-01 for asking for a thing.
  - Keep the word as segmented: 刻有-01, not 刻-01; 头戴-01, not 戴-01; 致力于-01; 不治身亡-01 as one word; 收礼-01, not 收-01 + 礼.
  - Light verb 进行 ("进行 封锁/分析/空袭") is dropped: annotate the event noun itself (封锁-01, 分析-01). 予以 and 发动 are kept as predicates, with the event as their ARG1.
- Event nouns get predicate senses when they denote actions (援助-01, 救援-01, 行动-01, 空袭-01, 发言-01, 工作-01). Nominalized events also get `:aspect` and modal triples. A modifying event noun with no time of its own (救援 物资, 援助 粮) gets `:aspect process`.
- A section header line that is a lone noun ("争议 ：") is just `(s8a / 争议)`, with no sense and no aspect.
- Generic noun plus content ("空袭 事件", "X 的 行为", "这次 空袭 是 … 意外"): keep the generic noun and link the content by identity-91.
  - "空袭 事件" is `(事件 :ARG1-of (identity-91 :ARG2 (空袭-01)))`.
  - "X 的 行为" is `(行为 :ARG1-of (identity-91 :ARG2 (and :op1 作为-02 :op2 袭击-01)))`.
  - Apposition works the same way. "人道主义 组织 世界 中央 厨房" is `(international-organization :name … :ARG1-of (identity-91 :ARG2 (组织 :mod 人道主义)))`.
- Do not resolve anaphoric nouns to names: 该 组织 is `(组织 :mod (该))`, 该 团体 is `(团体 :mod (该))`, 以方/以军 is `(军队 …)`. Link them by coref instead.
- Adjectives:
  - A PREDICATIVE adjective (the main predicate of its clause) takes its PropBank sense: "坯饼 更 薄" is `(薄-01 :ARG0 坯饼)`, and "流通 程度 非常 有限" is `(有限-01 …)`. Use `have-mod-91` only when no sense exists.
  - An ATTRIBUTIVE adjective before a noun (X 的 N, or adjective + noun) is a plain `:mod` word with no sense and no aspect: `(区别 :mod (s6x7 / 显著))`, `(分币 :mod (不得人心))`, `(品种 :mod (罕见 :degree intensifier))`.
  - Degree words 很/非常/最为/太 become `:degree intensifier` on the adjective.
- Materials: 银质/铜质/金质 on an object is `:material (银质)`, not `:mod`.
- Copula 是/为/是指:
  - With a nominal predicate it is `identity-91` (ARG1 subject, ARG2 predicate noun), never `be-01` or 指-01.
  - "X 是 为了 Y" is `(identity-91 :ARG1 X :purpose Y)`.
  - A 是…的 cleft with a full verb inside ("X 是 由 Y 设计 …… 生产 的 一种 金币") is rooted in the verb, not in identity-91: `(设计-01 :ARG0 Y :ARG1 X)`. The other relative-clause verbs hang on X (`:ARG0-of 获得-01`, `:ARG1-of 生产-01`).
  - A negated 不是 X 而是 Y puts the negation (modal full-negative) on the inner event. "加沙 不 是 正 面临 大饥荒 的 危机，而是 正在 发生 大饥荒" is `(and-but :op1 (面临-01 …) :op2 (发生-01 …))`, with full-negative on 面临-01.
- Possession and existence:
  - "X 存在/有/具有 Y" where X owns or has Y as parts or versions is `have-91` (ARG1 possessor, ARG2 possessum). "这种 硬币 存在 多种 年份 版本" is `(have-91 :ARG1 硬币 :ARG2 (版本 :mod (年份 …)))`. Do NOT use 存在-01 here.
  - "处所 有 X" is `exist-91` (ARG1 the location, ARG2 the theme), or `有-03` with `:place` for the location: "周围 有 花环" is `(有-03 :ARG1 硬币 :ARG2 花环 :place (周围))`.
  - "确保 A 和 B 有 区别" is `exist-91 :ARG1 (and A B) :ARG2 区别`.
- Subsets with 其中 / 中: use include-91 (ARG1 subset, ARG2 superset).
  - "31 人 死亡，其中 27 人 为 儿童" is `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童)))))`.
  - "遇难者 中 1 人 为 X …" is rooted in `(include-91 :ARG1 (and …) :ARG2 (遇难者))`.
  - "X 等 缘故" is `(缘故 :ARG2-of (include-91 :ARG1 X))`.
  - Inside such a sentence, a following predicate about the subset stays its own clause: "其中 许多 版本 的 铸造量 都 很 少" is `(少-01 :ARG1 (铸造量 :possessor (版本 :quant (许多) :mod (其中))))`.
- Embedded yes/no questions (是否): "调查 事件 是否 涉及 X" is `(调查-01 :ARG1 (truth-value :polarity-of (涉及-01 …)))`.
- Sources and aliases:
  - "根据/据 X (的 说法)" is `:ARG1-of (have-source-91 :ARG2 X)` on the reported event, or the reporting verb (报告-01, 显示-01) when one exists.
  - "（简称 UNRWA）" is `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - A parenthetical English gloss is `:ARG1-of (identity-91 :ARG2 (deconflicted-zone))`, written lowercase with hyphens. Do not add it to the name.
- Parts of an object as the location of a description: "硬币 正面 刻有 X" is `(刻有-01 :ARG1 硬币 :ARG2 X :place (正面))`. "背面 的 中间 是 Y" is `(identity-91 :ARG1 硬币 :ARG2 Y :place (背面 :part (中间)))`.
- Part-whole in places follows the guidelines: the PART is the parent and the whole hangs below it with `:part-of`. The located thing takes the region by `:place`.
  - "台湾 花莲 县 近海" is `(近海 :part-of (county "台湾" "花莲" "县"))`.
  - "美国 西岸 部分 地区" is `(地区 :mod (部分) :place (西岸 :part-of (country "美国")))`.
  - "加沙 南部 的 医院" is `(医院 :place (南部 :part-of (local-region "加沙")))`.
  - Do not put 南部 inside the name.
- A chain of administrative place names written together is ONE named node with all the tokens. 台湾 花莲 县 is `(county :name (s1n / name :op1 "台湾" :op2 "花莲" :op3 "县"))`. "花莲 县 秀林 乡 和平 村" is one `county` with six ops. Do not nest village, township and county.
- Relative clauses with 位于/用以/用于 stay predicates on the noun: `(仓库 :ARG0-of (位于-01 :ARG1 city) :ARG0-of (用以-01 :ARG1 (存放-01 …)))`. "由 3 辆 汽车 组成 的 车队" is `(车队 :ARG0-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))`.
- Roles of people:
  - 工作 人员 is `(人员 :ARG0-of (工作-01))`.
  - 武装 成员/人员 is `:mod (武装-01)`.
  - "哈马斯 成员" is `(成员 :ARG1-of (have-org-role-92 :ARG2 哈马斯))`.
  - "厨师 和 餐馆 老板 X" is `(person :name X :ARG1-of (have-role-91 :ARG3 (and :op1 厨师 :op2 (老板 :possessor 餐馆))))`.
- Numbers with classifiers or units:
  - Put them straight on the noun: `(金币 :quant 3 :unit (美元))`, `(人 :quant 17)`, `(工作者 :quant 7 :unit (名))`. Do not wrap them in person. A number written as a Chinese word stays a node: 两天 is `:quant (两) :unit (天)`, 一 小时 is `:quant (一)`.
  - Sums of money standing alone ("共 5.6 万元", "5.6 万元 的 金额") use the unit as written: `(monetary-quantity :quant 5.6 :unit (万元))`. Do not convert to 56000.
  - Use distance-quantity, temporal-quantity and seismic-quantity only for real measures, with the Chinese unit word (15.5 千米; magnitude 7.2 级 is `(seismic-quantity :quant 7.2 :unit (级))`).
  - "规模/震级 达 7.0 以上 的 地震" is `(地震 :mod (seismic-quantity :quant 7.0 :scale (以上)))`. Do not use 达到-01 + at-least.
  - Write 约 N as `(sNx / 约 :op1 N)`.
  - Keep demonstrative + classifier as two nodes: 这种 is `:mod (这) :unit (种)`. Likewise 该次 is `:mod (该) :unit (次)`, and 多种 is `:quant (多) :unit (种)`.
  - "X 等 28 位 议员" is `(议员 :quant 28 :example (person :name X))`.
  - Ordinals carry their classifier: 第一 辆 汽车 is `(汽车 :ord (ordinal-entity :value 1 :unit (辆)))`, and 第三次 袭击 is `(袭击-01 :ord (ordinal-entity :value 3 :unit (次)))`.
  - A count of occurrences with 次 is `(空袭-01 :frequency 3 :unit (次))`, or as in a later gold "共 发生 7 次 地震" `(发生-01 :mod (frequency-quantity :quant 7 :unit (次)))`.
  - Distances between places are predicates: "离 X 约 900 米" is `(离-02 :ARG0 车 :ARG1 X :ARG2 (distance-quantity …))`, and "距离 长达 2.43 公里" is `(长达-01 :ARG0 距离 :ARG1 (distance-quantity …))`.
  - "X 被 击毁 的 位置" is `(位置 :place-of (击毁-01 :ARG1 X))`.
- Relative time words become a node with `:op1`, attached by `:temporal`:
  - "X 后" is `:temporal (后 :op1 X)`; "X 时" is `(时 :op1 X)`; "X 期间" is `(期间 :op1 X)`.
  - "截至/至 date" is `(截至 :op1 date-entity)`, using the word as written (至 stays 至).
  - "两年后" is `(后 :op1 (两年))`; 此后 is `(后 :op1 (此))`.
  - "事发 前 3 天" is `(temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - Do not resolve relative times to computed dates (次年 stays 次年).
  - Keep adverbs as `:mod`/`:temporal` nodes on the EVENT they modify: 立刻 (on the verb, not on its object), 已, 又, 就, 均, 原本, 最终, 全员, 一致, 只能, 只好, 再也, 随后, 此后, 后续, 一度, 全面, 特别, 清楚 (`:manner`).
- Discourse connectives:
  - 但/但是/还是/虽然…但 (adversative) is `but-91` or `contrast-91`, and its children are ALWAYS `:op1` (first clause) and `:op2` (the 但 clause), never `:ARG1`/`:ARG2`. This includes 即使…还是. Do not give the connective node an `:aspect`.
  - 而/则 contrast between two parallel clauses is `contrast-91` with `:op1`/`:op2`. 而是 (after 不是) is `and-but`.
  - 并/并且/及/和/以及 between clauses is `and`.
  - Clear temporal succession (然后, 随即, 随后, 次年, 尔后) between clauses is `consecutive`, with the events in order.
  - 因/由于/因为 X is `:cause X` (or `:reason`) on the main event. Do not use `consecutive` for this.
    - "Y 受 X 影响 而 封闭" is `(封闭-01 :ARG1 Y :cause (影响-01 :ARG0 X))`.
    - "因 X，A，后续 B" is `(and :op1 A :op2 B :cause X)`: the cause sits on the top `and`, not inside A, and the top is `and`, not consecutive. Example: "因 地震 发生 时 适逢 通勤 高峰 时段，… 停驶，后续 … 启动 …" is `(and :op1 停驶-01 :op2 启动-01 :cause (适逢-01 :ARG1 时段 :temporal (时 :op1 发生-01)))`.
    - "因为 营养 不良 或 脱水 而 死亡" is `(死亡-01 :ARG0 (or :op1 营养不良-01 :op2 脱水-01) …)`.
  - A clause followed by "他 只好 Y" gives the reason for Y: `(Y :reason X :mod (只好))`. Example: "物品 散落 一 地，他 只好 外宿" has 散落-01 as the `:reason` of 外宿-01.
  - "移动 到 车 上 逃跑" / "继续 逃命": the second verb is the `:purpose` of the first.
  - A clause that spells out a general noun ("多种 办法，不但 A 而且 B", "情况 截然 不同，特别 是 …") attaches under the general node, never as a sister `:opN`. Prefer identity-91: `(办法 :ARG1-of (identity-91 :ARG2 (and :op1 薄-01 :op2 别具一格-01)))`. After a predicate (不同-01) use `:example`.
  - "确保 …" after "想 办法" is the `:purpose` of 办法.
  - Light causal verbs such as 致使 ("X 致使 Y") are `(have-cause-91 :ARG1 Y :ARG2 X)`.
- Named entities:
  - Put the name in `name`, one `:opN` per segmented token. A token that is a single word of the text stays ONE op: "傅崐萁", "张维倩", "徐榛蔚", "王如意", "张启楷", "柯文哲", "中横公路", "苏花公路". Never split a Chinese personal name into surname + given name.
  - A named earthquake keeps 地震 in its name: `(earthquake :name (s7n / name :op1 "恒春" :op2 "地震"))`.
  - Otherwise do not include generic words that are separate concepts (行为, 案, 事件, 车队, 遇袭). Do not include an abbreviation in parentheses in the name; it goes in 简称-01 or identity-91.
  - Type choices from the gold:
    - 世界中央厨房 / 联合国 bodies: `international-organization`.
    - 以色列国防军: `(armed-organization :name "国防军")` linked to `(country "以色列")`.
    - 哈马斯: `armed-organization`.
    - 加沙/加沙地带: `local-region`.
    - 台湾 standing alone (全 台, 台湾 东部): `region`.
    - 国会/联邦国会/中央气象署: `government-organization`.
    - 美国铸币局: `(government-organization :name "铸币局" :possessor (country "美国"))`.
    - 以军: `(军队)` linked to `(country "以色列")`.
    - 台铁北回线: `railway-line`.
    - Named highways: `road`.
    - 国民党 / 民主进步党: `political-party`.
    - A named operation: `event` with all words in the name.
    - A named war: `war`.
    - A named hospital: `facility` with 医院 in the name.
    - 英国皇家海军陆战队: `armed-organization`.
    - A named coin version ("1870-S 版"): `(product :name (… :op1 "1870-S" :op2 "版"))`.
    - Nationality modifiers (澳大利亚 籍, 美国 和 加拿大 国籍): `nationality`.
    - A named person is `person` (or `individual-person`) with `:name`.
- Titles and roles:
  - "机构 + 职位 + 人名": `(person :name … :ARG1-of (have-org-role-92 :ARG2 机构 :ARG3 职位))`.
  - An unnamed official: `(法官 :ARG3-of (have-org-role-92 :ARG2 机构))`.
  - Kinship ("与 妻子 X"): put it inside the same graph on X: `:ARG1-of (have-rel-role-92 :ARG2 <spouse> :ARG4 (妻子))`.
- Pronouns are `person` with refer attributes: 我们 is `(person :refer-person 1st :refer-number plural)`, 咱…大家 is `:refer-person incl`.
- Quoted or reported speech:
  - The content is the ARG1 of the speech verb (称-02, 表示-01, 指出-01, 写道-01), inside the same graph.
  - "裁决 中 写道" makes the document the source: `(写道-01 :ARG1 … :ARG2 (裁决-01))`.
  - Annotate the quoted clauses fully: imperative `:mode` for 要/应 exhortations, conditionals with `have-condition-91`, causes with `have-cause-91`, and 都是 X as identity-91. Express negation in the modal group (see the negation point).
  - Don't collapse quoted clauses into noun nodes.
- Aspect choices from the gold:
  - performance: completed past events.
  - state: descriptions such as 刻有, 有, 位于, have-91, identity-91, 面临, adjective predicates, and standing situations such as "不 接受 纸币" and "只能 使用 金币".
  - activity: ongoing 正在/正 events, and events framed by 时 (地震 发生 时, 接受 访问 时).
  - habitual: general or repeated practice and generic statements.
  - endeavor: an incomplete or interrupted attempt (计划 to do X, 逃命, a journey cut short).
  - process: event nouns used as modifiers.
- Document-level temporal:
  - Use `(document-creation-time :before E)` for the main past event of each sentence.
  - Relate the other events of the sentence to the main event: `(Main :after Sub)` means Sub is after Main, and `(Main :before Sub)` means Sub is before Main.
  - Use `(时-node :overlap E)` or `(期间-node :contained E)` for events placed by 时 or 期间. A date or time expression contains its event: `(date :contained E)`.
  - Never use `root` as a temporal parent.
  - Don't dump events under `past-reference`. Use `present-reference :overlap` only for current states (coin designs, existing versions, a person's origin 来自).
  - Every event needs a temporal parent, including subordinate ones. Only use variables that exist in your graphs, and use event variables, not entity variables.
- Document-level modal:
  - Write `(root :modal author)` once.
  - Give EVERY event node (main, subordinate, relative-clause, nominalized, and events inside quotes) a triple, normally `(author :full-affirmative E)`.
  - Negated events get `(author :full-negative E)`. Hedged events (难得 = rarely) get partial-negative. Events reported by "部分 来源 认为" may get partial-affirmative.
  - Only events take modal triples: no persons, no dates, no connective nodes.
  - Don't invent triples like `(X :quote Y)` in the modal group.
- Coreference: keep it minimal. The gold links only a few clear pairs: 3 in a 10-sentence document, none in two 13-sentence documents, 8 in a 29-sentence one.
  - Don't chain a recurring entity or event (the organization's name, "the attack", 地震, a person) through every sentence.
  - Good candidates are an anaphoric noun and its antecedent (该 组织 → the named organization, 事发 → the attack, 此 → the war, 硬币 in a description → the coin named in sentence 1), and a part event `:subset-of` the whole event (第二次 空袭 `:subset-of` 这次 空袭).
  - Link from the earlier mention to the later, and write each pair once, in the coref group only.

The practice material is given to you in 2 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 3 (zh-t0018)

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

I looked up the predicates and checked the guidelines on temporal, modal and coreference relations. The annotation is below. Some graphs rest on judgement calls, noted where they matter: the cause and purpose links, the handling of nominalized events, and the coreference pairs.

# ::snt 1
# sentence level graph:
(s1r / and
    :op1 (s1a / identity-91
        :ARG1 (s1c / 案
            :mod (s1w / 遇袭-00
                :ARG1 (s1q / 车队
                    :possessor (s1o / international-organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :place (s1l / local-region
                    :name (s1ln / name :op1 "加沙"))))
        :ARG2 (s1j / 事件
            :ARG1-of (identity-91
                :ARG2 (s1x / 空袭-01
                    :ARG0 (s1m / armed-organization
                        :name (s1mn / name :op1 "国防军")
                        :mod (s1k / country
                            :name (s1kn / name :op1 "以色列")))
                    :ARG1 s1q
                    :frequency 3
                    :unit (s1u / 次)
                    :instrument (s1d / 无人机)
                    :mod (s1g / 连续)
                    :temporal (s1dt / date-entity :year 2024 :month 4 :day 1 :dayperiod 晚)
                    :aspect performance)))
        :aspect state)
    :op2 (s1p / 提供-01
        :ARG0 s1q
        :ARG1 (s1f / 援助-01
            :ARG0 s1q
            :ARG1 (s1g2 / 粮食 :mod (s1h / 人道))
            :aspect process)
        :place (s1ct / city
            :name (s1cn / name :op1 "代尔拜莱赫")
            :part (s1mid / 中部
                :part (s1ld / local-region
                    :name (s1ldn / name :op1 "加沙" :op2 "地带"))))
        :temporal (s1dz / 当时)
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2r / 人道)
            :possessor (s2q / 车队))
        :mod (s2m / 全员)
        :aspect performance)
    :ARG2 (s2k / 袭击-01
        :ARG1 s2q
        :mod (s2t / 这)
        :unit (s2y / 场)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3p / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3b / 暂停-01
            :ARG0 s3o
            :ARG1 (s3y / 援助-01
                :ARG0 s3o
                :mod (s3hm / 人道)
                :place (s3ld / local-region :name (s3ldn / name :op1 "加沙" :op2 "地带"))
                :aspect process)
            :aspect performance)
        :temporal (s3h / 后
            :op1 (s3e / 发生-01
                :ARG0 (s3ev / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3i / 指出-01
        :ARG0 s3o
        :ARG1 (s3q / 饶恕-01
            :polarity -
            :ARG1 (s3x / 行为
                :ARG1-of (identity-91
                    :ARG2 (and
                        :op1 (s3z / 作为-02
                            :ARG0 (s3f / 粮食)
                            :ARG1 (s3wp / 武器 :mod (s3wr / 战争)))
                        :op2 (s3j / 袭击-01
                            :ARG1 (s3jr / 援助者 :mod (s3jh / 人道)))))))
        :aspect performance)
    :op3 (s3c / 表示-01
        :ARG0 (s3l / 领袖 :mod (s3gc / 各国 :mod (s3ws / 世界)))
        :ARG1 (and
            :op1 (s3sh / 震惊-01 :ARG1 s3l :aspect performance)
            :op2 (s3sp / 谴责-01
                :ARG0 s3l
                :ARG1 (s3ke / 事件 :mod (s3kx / 空袭-01 :aspect performance))
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4r / but-91
    :op1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country :name (s4in / name :op1 "以色列"))
            :ARG1 (s4y / 责任)
            :mod (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :op2 (s4g / 坚持-01
        :ARG0 (s4m / 军队 :mod s4i)
        :ARG1 (s4id / identity-91
            :ARG1 (s4air / 空袭-01
                :mod (s4th / 这次)
                :aspect performance)
            :ARG2 (s4un / 意外
                :mod (s4bu / 不幸)
                :ARG1-of (s4cs / 导致-01
                    :ARG0 (s4mis / 误以为-00
                        :ARG0 s4m
                        :ARG1 (s4mx / 混入-01
                            :ARG0 (s4hm / 成员
                                :mod (s4wu / 武装-01)
                                :ARG1-of (have-org-role-92 :ARG2 (s4hm2 / armed-organization :name (s4hmn / name :op1 "哈马斯"))))
                            :ARG1 (s4cv / 车队)
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5r / and
    :op1 (s5a / 发动-01
        :ARG0 (s5h / armed-organization :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5f / event :name (s5fn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5dt / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5b / consecutive
        :op1 (s5c / 予以-01
            :ARG0 (s5i / 方面 :mod (s5ic / country :name (s5in / name :op1 "以色列")))
            :ARG1 (s5d / 反击-01
                :ARG0 s5i
                :ARG1 s5h
                :aspect performance)
            :mod (s5rj / 随即)
            :aspect performance)
        :op2 (s5e / 宣战-01
            :ARG0 s5i
            :ARG1 s5h
            :aspect performance))
    :op3 (s5g / 爆发-01
        :ARG1 (s5w / war :name (s5wn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 面临-01
    :ARG0 (s6l / local-region :name (s6ln / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6h / 饥荒
        :mod (s6j / 人为)
        :mod (s6k / 大))
    :cause (s6c / 缘故
        :ARG2-of (include-91
            :ARG1 (s6p / 封锁-01
                :ARG0 (s6ic / country :name (s6icn / name :op1 "以色列"))
                :ARG1 s6l
                :aspect performance)))
    :temporal (s6t / 后 :op1 (s6th / 此))
    :mod (s6z / 正)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7w / 人员
        :quant 173
        :unit (s7u / 名)
        :ARG0-of (s7g / 工作-01))
    :place (s7x / 行动)
    :mod (s7y / 已)
    :temporal (s7t / 截至
        :op1 (s7dt / date-entity :year 2024 :month 4 :day 2))
    :ARG1-of (have-source-91 :ARG2 (s7e / 简称-01
        :ARG1 (s7o / international-organization
            :name (s7on / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG0-of (s7p / 提供-01
                :ARG1 (s7a / 援助-01
                    :ARG1 (s7ar / 人道主义)
                    :ARG2 (s7pe / 平民 :mod (s7ps / 加沙)))
                :ARG2 s7pe))
        :ARG2 (s7u2 / unrwa)))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8t / 通过-01
    :ARG0 (s8j / 法官
        :ARG3-of (have-org-role-92 :ARG2 (s8o / international-organization :name (s8on / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8pr / 参与-01 :ARG1 (s8sn / 审理-01 :ARG1 (s8sn2 / 诉 :ARG0 (s8ns / country :name (s8nsn / name :op1 "南非")) :ARG1 (s8ic / 犯下-01 :ARG0 (s8is / country :name (s8isn / name :op1 "以色列")) :ARG1 (s8gen / 罪 :mod (s8gz / 种族灭绝))))))
    :ARG1 (s8rl / 裁决 :mod (s8lw / 临时))
    :mod (s8yz / 一致)
    :temporal (s8e / temporal-quantity :quant (s8q3 / 3) :unit (s8dd / 天) :mod (s8qq / 前 :op1 (s8e2 / 事发-01)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG1 (s9a / and-but
        :op1 (s9f / 面临-01
            :ARG0 (s9ct / local-region :name (s9cn / name :op1 "加沙"))
            :ARG1 (s9dan / 危机 :mod (s9dj / 大饥荒))
            :polarity -
            :aspect state)
        :op2 (s9h / 发生-01
            :ARG0 (s9hs / 饥荒 :mod (s9hd / 大))
            :mod (s9z / 正在)
            :aspect activity))
    :ARG2 (s9j / 裁决-01
        :mod (s9ju / 临时)
        :aspect performance)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :ARG0 (s10o / 观察员 :mod (s10u / 联合国))
    :ARG1 (s10e / include-91
        :ARG1 (s10c / 人
            :quant 27
            :ARG1-of (identity-91 :ARG2 (s10ch / 儿童)))
        :ARG2 (s10p / 人
            :quant 31
            :ARG0-of (s10d / 死亡-01
                :ARG0 (s10or / or
                    :op1 (s10ny / 营养不良-01 :aspect state)
                    :op2 (s10tw / 脱水-01 :aspect state))
                :place (s10gz / local-region :name (s10gn / name :op1 "加沙"))
                :aspect performance)))
    :mod (s10jj / 已经)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11r / and
    :op1 (s11a / identity-91
        :ARG1 (s11w / international-organization
            :name (s11wn / name :op1 "世界" :op2 "中央" :op3 "厨房")
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / person
                    :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                    :ARG1-of (have-role-91 :ARG3 (and :op1 (s11k / 厨师 :mod (s11zz / 著名)) :op2 (s11l / 老板 :possessor (s11rs / 餐馆)))))
                :aspect performance))
        :ARG2 (s11g / 组织 :mod (s11h / 人道主义))
        :aspect state)
    :op2 (s11t / 致力于-01
        :ARG0 s11w
        :ARG1 (s11f / 提供-01
            :ARG0 s11w
            :ARG1 (s11ff / 援助-01
                :ARG1 (s11fd / 食品))
            :ARG2 (s11vi / 灾民 :ARG1-of (s11y / 影响-01
                :ARG0 (s11or / or
                    :op1 (s11nd / 自然灾害)
                    :op2 (s11ar / 武装冲突))
                :aspect state))
            :aspect habitual)
        :aspect habitual))

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12f / 开火-01
        :ARG0 (s12s / 狙击手 :part-of (s12m / armed-organization
            :name (s12mn / name :op1 "国防军")
            :mod (s12c / country :name (s12cn / name :op1 "以色列"))))
        :ARG1 (s12a / 汽车 :possessor (s12o / international-organization :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12t / temporal-quantity :quant (两) :unit (天) :mod (前 :op1 (s12e / 事发-01)))
        :mod (s12z / 曾)
        :aspect performance)
    :op2 (s12y / 投诉-01
        :ARG0 s12o
        :ARG2 s12c
        :mod (s12l / 立刻)
        :aspect performance)
    :op3 (s12q / 要求-02
        :ARG0 s12o
        :ARG1 s12c
        :ARG2 (s12b / 保障-01
            :ARG0 s12c
            :ARG1 (s12an / 安全-01
                :ARG1 (s12p / 人员
                    :mod (s12h / 人道)
                    :ARG0-of (s12g / 工作-01)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13r / 卸下-01
    :ARG0 (s13o / international-organization :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :ARG0 (s13g / 用于-01 :ARG1 (s13h / 援助-01 :ARG1 (s13hh / 救援-01 :aspect process)))
        :quant (s13q / 100)
        :unit (s13w / 公吨)
        :ARG1-of (s13l / 卸下-01))
    :ARG0-of ...)

# ::snt 14
# sentence level graph:
(s14r / and
    :op1 (s14a / 运送-01
        :ARG0 (s14c / 货车 :ARG1-of (s14w / 救援-01))
        :ARG1 (s14m / 物资 :mod (s14n / 救援-01))
        :aspect performance)
    :op2 (s14b / 护送-01
        :ARG0 (s14e / 车队 :quant (s14e2 / 3) :unit (s14ct / 辆) :ARG0-of (s14cz / 组成-01 :ARG1 (s14st / 汽车)))
        :ARG1 s14c
        :aspect performance)
    :op3 (s14d / 前往-01
        :ARG0 s14c
        :ARG1 (s14wh / 仓库 :ARG0-of (s14wp / 位于-01 :ARG1 (s14dt / city :name (s14dn / name :op1 "代尔拜莱赫"))) :ARG0-of (s14uy / 用以-01 :ARG1 (s14sp / 存放-01 :ARG1 (s14rf / 粮食 :mod (s14rs / 救援-01)))))
        :aspect performance)
    :temporal (s14t / 后 :op1 (s14tt / 尔后))
    :mod (s14k / 一个 ...))

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15a / 卸下-01
        :ARG0 (s15c / 车队)
        :ARG1 (s15f / 粮食)
        :aspect performance)
    :op2 (s15b / 离开-01
        :ARG0 s15c
        :ARG1 (s15w / 仓库)
        :aspect performance)
    :op3 (s15d / 命中-01
        :ARG0 (s15u / 导弹
            :mod (s15uu / 小型)
            :mod (s15pr / 精确制导))
        :ARG1 (s15e / 汽车 :ord (ordinal-entity :value 1 :unit (辆)))
        :ARG2 (s15g / 无人机 :mod (以军))
        :mod (s15h / 首先)
        :aspect performance)
    :op4 (s15i / 移动-01
        :ARG0 (s15j / 人员 :ARG1-of (s15ks / 存活-01))
        :ARG1 s15j
        :ARG2 (s15k / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :purpose (s15l / 逃跑-01 :ARG0 s15j :aspect performance)
        :aspect performance)
    :op5 (s15m / 呼救-01
        :ARG0 s15j
        :ARG2 (s15n / 上级)
        :instrument (s15o / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16a / 命中-01
        :ARG1 (s16b / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :temporal (s16c / 后 :op1 (s16d / 行驶-01 :ARG0 s16b :quant (数十) :unit (秒钟) :aspect activity))
        :mod (s16e / 也)
        :aspect performance)
    :op2 (s16f / 离-02
        :ARG0 s16b
        :ARG1 (s16g / 位置
            :place-of (s16h / 击毁-01 :ARG1 (s16i / 汽车 :ord (ordinal-entity :value 1 :unit (辆)))))
        :ARG2 (s16j / distance-quantity :quant 900 :unit (米) :mod (s16k / 约)))
    :mod (s16l / 仅有)
    :aspect state)

# ::snt 17
# sentence level graph:
(s17r / but-91
    :op1 (s17a / 移动-01
        :ARG0 (s17b / 幸存者)
        :ARG1 (s17c / 车 :ord (ordinal-entity :value 3 :unit (辆)))
        :purpose (s17d / 逃命-01 :ARG0 s17b :aspect endeavor)
        :aspect performance)
    :op2 (s17e / 遭到-01
        :ARG0 (s17f / 袭击-01
            :ord (ordinal-entity :value 3 :unit (次))
            :ARG0 (s17g / 无人机)
            :ARG1 s17c
            :place (s17h / 地点 :ARG1-of (s17i / 袭击-01 :ARG1 (s17j / 车 :ord (ordinal-entity :value 2 :unit (辆)))))
            :temporal (s17k / 后 :op1 (s17l / 驶离-01 :ARG0 s17c :ARG1 (s17m / 车 :ord (ordinal-entity :value 2 :unit (辆))) :distance (s17n / distance-quantity :quant 1.6 :unit (公里))))
            :aspect performance)
        :aspect performance)
    :op3 (s17o / 身亡-01
        :ARG0 (s17p / 工作者 :quant 7 :unit (名) :mod (s17q / 人道) :possessor (s17r2 / 车队))
        :mod (s17s / 全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18a / 长达-01
        :ARG0 (s18b / 距离
            :ARG1-of (s18c / 逃离-01 :ARG0 (s18d / 追杀-01 :aspect performance)))
        :ARG1 (s18e / distance-quantity :quant 2.43 :unit (公里))
        :aspect state)
    :op2 (s18f / 命中-01
        :ARG1 (s18g / 车 :quant (几乎每一辆) :mod (s18h / 每))
        :mod (s18i / 精确)
        :mod (s18j / 几乎)
        :aspect performance)
    :op3 (s18k / 命中-01
        :ARG1 (s18l / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :mod (s18m / 直接)
        :mod (s18n / 更)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / but-91
    :op1 (s19a / 称-02
        :ARG0 (s19b / 以军)
        :ARG1 (s19c / 发现-01
            :ARG0 (s19d / 情报)
            :ARG1 (s19e / 武装-01 :ARG0 (s19f / 人员 :quant 1 :unit (名) :ARG1-of (s19g / 持有-01 :ARG1 (s19h / 枪械))))
            :ARG2 (s19i / 混-03 :ARG1 (s19j / 货车 :mod (s19k / 该)) :location...)
            :aspect performance)
        :ARG1-of (have-source-91 :ARG2 s19b)
        :aspect performance)
    :op2 (s19l / 批准-01
        :ARG0 (s19m / 以军)
        :ARG1 (s19n / 路线 :ARG1-of (s19o / 获得-01 :ARG0 (s19p / 世界 中央 厨房) :temporal (s19q / 事先)))
        :aspect performance)
    :op3 (s19r2 / 下达-01
        :ARG0 (s19s / 部门 :ARG0-of (s19t / 确保-01 :ARG1 (s19u / 安全-01 :ARG1 (s19v / 路线))))
        :ARG1 (s19w / 攻击-01 :ARG0 (s19x / 无人机操作员))
        :mod (s19y / 还是)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20r / 指出-01
    :ARG0 (s20o / international-organization :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20c / 袭击-01
        :ARG0 (s20a / armed-organization :mod (s20ar / 以军))
        :ARG1 (s20b / 车队)
        :location (s20l / 区域 :mod (s20lz / deconflicted-zone))
        :concession (s20q / 印有-01
            :ARG1 (s20t / 车顶 :part-of (s20cv / 汽车))
            :ARG2 (s20tn / 标志 :mod (s20sh / 团体 :mod (s20gj / 该)))
            :mod (s20cl / 清楚)
            :aspect state)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21r / 报导-01
    :ARG0 (s21o / organization :name (s21on / name :op1 "啤令猫") :ARG1-of (s21rn / 调查-01 :ARG0 (s21ct / 报道)))
    :ARG1 (s21a / 空袭-01
        :mod (s21t / 这次)
        :ARG1-of (具有-01 :ARG2 (s21c / 特征 :mod (s21ct2 / 精准)))
        :aspect performance)
    :ARG2 (s21cc / 坐标 :mod (s21cg / 全球定位)
        :ARG1-of (identity-91
            :ARG2 (s21co / 北纬 :quant 31.4118 :unit (度) :ARG2-of (s21x1 / 东经 :quant 34.3231 :unit (度)))))
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22r / and
    :op1 (s22a / 相隔-00
        :ARG0 (s22b / 空袭-01 :ord (ordinal-entity :value 2 :unit (次)) :place (s22c / 位置))
        :ARG1 (s22d / 空袭-01 :ord (ordinal-entity :value 1 :unit (次)))
        :quant (s22e / distance-quantity :quant 800 :unit (米))
        :aspect state)
    :op2 (s22f / 隔-00
        :ARG0 (s22g / 空袭-01 :ord (ordinal-entity :value 3 :unit (次)))
        :ARG1 (s22h / 位置 :ARG1-of (s22i / 空袭-01 :ord (ordinal-entity :value 2 :unit (次))))
        :quant (s22j / distance-quantity :quant 1.6 :unit (公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23r / and
    :op1 (s23a / 获-01
        :ARG0 (s23b / country :name (s23n / name :op1 "以色列"))
        :ARG1 (s23c / 道路
            :ARG1-of (s23d / 遇袭-00 :ord (ordinal-entity :value 2 :unit (次)) :ARG0 (s23e / 地点)))
        :ARG2 (s23f / 可用-01 :ARG1 (s23g / 公路 :mod (s23h / 人道主义 :mod (s23i / 援助))))
        :aspect performance)
    :op2 (s23j / 位于-01
        :ARG0 (s23k / 地点 :ord (ordinal-entity :value 3 :unit (次)) :ARG0-of (s23l / 遇袭-00))
        :ARG1 (s23m / 旁边 :part-of (s23n2 / 公路 :mod (s23o / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24r / and
    :op1 (s24a / 移送-01
        :ARG0 (s24b / armed-organization :name (s24bn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24c / 人员 :quant 7 :unit (名)
            :mod (s24d / 人道)
            :ARG0-of (s24e / 穿着-00 :ARG1 (s24f / 装备 :mod (s24g / 保护))))
        :destination (s24h / hospital :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院") :place (s24i / city :name (s24in / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24j / 抢救-01 :ARG1 s24c :aspect performance)
        :aspect performance)
    :op2 (s24k / 不治身亡-01
        :ARG1 s24c
        :mod (s24l / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25r / 运-02
    :ARG1 (s25a / 遗体 :ARG1-of (s25b / 运-02 :ARG2 (s25c / 医院 :place (s25d / local-region :name (s25dn / name :op1 "加沙") :part (s25e / 南部)))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26r / and
    :op1 (s26a / 运回-01
        :ARG0 (s26b / 原居国)
        :ARG1 (s26c / 人员 :quant 6 :unit (名) :mod (s26d / 外籍) :ARG0-of (s26e / 工作-01) :ARG1-of (s26f / 遗体 ...))
        :ARG2 (s26g / 埃及)
        :temporal (s26h / date-entity :month 4 :day 3)
        :aspect performance)
    :op2 (s26i / 葬-00
        :ARG1 (s26j / 人员 :mod (s26k / 巴勒斯坦 雇员))
        :ARG2 (s26l / local-region :name (s26m / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27r / and
    :op1 (s27a / 遇难-01 :ARG0 (s27b / person :ARG0-of ...))
    :op2 (s27c / 居-02 :ARG0 (s27d / person :mod (s27e / 巴勒斯坦)) :ARG1 (s27f / 南部 :part (s27g / 拉法 :part-of (s27h / city :name (s27hn / name :op1 "拉法" :op2 "市")))))
    :op3 (s27i / 来自-01 :ARG0 (s27j / person) :ARG1 (s27k / country :name (s27kn / name :op1 "波兰")))
    :op4 (s27l / 来自-01 :ARG0 (s27m / person) :ARG1 (s27n / country :name (s27nn / name :op1 "澳大利亚")))
    :op5 (s27o / have-91 :ARG1 (s27p / person) :ARG2 (s27q / 国籍 :mod (s27r2 / 双重) :ARG1-of (s27s / identity-91 :ARG2 (and :op1 (s27t / country :name (s27tn / name :op1 "美国")) :op2 (s27u / country :name (s27un / name :op1 "加拿大"))))))
    :op6 (s27v / 来自-01 :ARG0 (s27w / person :quant 3) :ARG1 (s27x / country :name (s27xn / name :op1 "英国")))
    :op7 (s27y / 服役-01 :ARG0 (s27z / person :mod (s27zz / 英国) :quant 2) :ARG1 (s27ab / armed-organization :name (s27abn / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队")) :aspect performance))

# ::snt 28
# sentence level graph:
(s28r / and
    :op1 (s28a / 要求-02
        :ARG0 (s28b / 家属 :mod (s28c / 人道工作者) :ARG1-of (s28d / have-rel-role-92 :ARG2 ... ))
        :ARG1 (s28e / 调查-01 :ARG1 (s28f / truth-value :polarity-of (s28g / 涉及-01 :ARG0 (s28h / 事件) :ARG1 (s28i / 罪行 :mod (s28j / 战争)))))
        :aspect performance)
    :op2 (s28k / 拒绝-01
        :ARG0 (s28l / 家属)
        :ARG1 (s28m / 接受-01 :ARG0 s28l :ARG1 (s28n / 道歉 :ARG1-of (s28o / have-source-91 :ARG2 (s28p / country :name (s28pn / name :op1 "以色列"))))))
    :op3 (s28q / 展开-01
        :ARG0 s28l
        :ARG1 (s28r2 / 调查 :mod (s28s / 独立)))
    :op4 (s28t / 要求-02
        :ARG0 s28l
        :ARG1 (s28u / country :name (s28un / name :op1 "美国"))
        :ARG2 (s28v / 停止-01 :ARG0 s28u :ARG1 (s28w / 提供-01 :ARG0 s28u :ARG1 (s28x / 武器) :ARG2 (s28y / country :name (s28yn / name :op1 "以色列")))))
  )

# ::snt 29
# sentence level graph:
(s29r / and
    :op1 (s29a / 计划-01
        :ARG0 (s29b / 世界 中央 厨房 ...)
        :ARG1 (s29c / 协调-01 :ARG1 (s29d / 供应-01 :ARG1 (s29e / 粮食 :quant 340 :unit (公吨)) :ARG2 (s29f / 平民 :mod (s29g / 加沙))))
        :aspect state)
    :op2 (s29h / 折返-01
        :ARG0 (s29i / 船队 :ord (ordinal-entity :value 2 :unit (队)) :ARG0-of (s29j / 运送-01 :ARG1 (s29k / 货船 :ARG1-of (s29l / 运载-01)) :ARG2 (s29m / 加沙)))
        :ARG1 (s29n / country :name (s29nn / name :op1 "塞浦路斯"))
        :temporal (s29o / date-entity :month 4 :day 3)
        :aspect performance)
    :op3 (s29p / identity-91
        :ARG1 (s29q / 粮食 :quant 240 :unit (公吨) :ARG1-of (s29r3 / 运载-01 :ARG0 (s29s2 / 船队)))
        :ARG2 (s29t / 批 :ord (ordinal-entity :value 2) :part-of (s29u / 粮食 :mod (s29v / 援助))))
    :op4 (s29w / identity-91
        :ARG1 (s29x / 批次 :ord (ordinal-entity :value 1) :quant 100 :unit (公吨))
        :ARG2 (s29y / 空袭-01 :mod (s29z / 本次) :ARG1-of (s29zz / 卸下-01 :location (s29aa / 北部 :part (s29ab / port))) :temporal (s29ac / 前 ...)))
    )

# document level relations:
(d / document
    :temporal ((document-creation-time :after s1dt)
        (document-creation-time :before s1x)
        (document-creation-time :before s2d)
        (document-creation-time :before s3p)
        (document-creation-time :before s4g)
        (document-creation-time :before s5a)
        (document-creation-time :before s6f)
        (document-creation-time :before s7d)
        (document-creation-time :before s8t)
        (document-creation-time :before s9w)
        (document-creation-time :before s10r)
        (document-creation-time :before s11t)
        (document-creation-time :before s12f)
        (document-creation-time :before s13r)
        (document-creation-time :before s14d)
        (document-creation-time :before s15r)
        (document-creation-time :before s16r)
        (document-creation-time :before s17r)
        (document-creation-time :before s18r)
        (document-creation-time :before s19r)
        (document-creation-time :before s20r)
        (document-creation-time :before s21r)
        (document-creation-time :before s22r)
        (document-creation-time :before s23r)
        (document-creation-time :before s24r)
        (document-creation-time :before s25r)
        (document-creation-time :before s26r)
        (document-creation-time :before s27r)
        (document-creation-time :before s28r)
        (document-creation-time :before s29r)
        (s1dt :contained s1x)
        (s1dz :overlap s1p)
        (s1x :before s1p)
        (s1p :after s1x)
        (s8e :contained s8t)
        (s5dt :contained s5a)
        (s1dt :contained s1x)
        (s26h :contained s26a))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1w)
        (author :full-affirmative s1p)
        (author :full-affirmative s1f)
        (author :full-affirmative s1a)
        (author :full-affirmative s2k)
        (author :full-affirmative s2d)
        (author :full-affirmative s3p)
        (author :full-affirmative s3b)
        (author :full-affirmative s3i)
        (author :full-negative s3q)
        (author :full-affirmative s3c)
        (author :full-affirmative s4c)
        (author :full-affirmative s4d)
        (author :full-affirmative s4g)
        (author :full-affirmative s4air)
        (author :partial-negative s4mis)
        (author :full-affirmative s4mx)
        (author :full-affirmative s5a)
        (author :full-affirmative s5d)
        (author :full-affirmative s5e)
        (author :full-affirmative s5g)
        (author :full-affirmative s6f)
        (author :full-affirmative s6p)
        (author :full-affirmative s7d)
        (author :full-affirmative s8t)
        (author :full-affirmative s8g)
        (author :full-affirmative s9w)
        (author :full-negative s9f)
        (author :full-affirmative s9h)
        (author :full-affirmative s10r)
        (author :full-affirmative s10d)
        (author :full-affirmative s11t)
        (author :full-affirmative s11f)
        (author :full-affirmative s12f)
        (author :full-affirmative s12y)
        (author :full-affirmative s12b)
        (author :full-affirmative s13r)
        (author :full-affirmative s14a)
        (author :full-affirmative s14b)
        (author :full-affirmative s14d)
        (author :full-affirmative s15a)
        (author :full-affirmative s15b)
        (author :full-affirmative s15d)
        (author :full-affirmative s15i)
        (author :full-affirmative s16a)
        (author :full-affirmative s16f)
        (author :full-affirmative s17a)
        (author :full-affirmative s17e)
        (author :full-affirmative s17o)
        (author :full-affirmative s18a)
        (author :full-affirmative s18f)
        (author :full-affirmative s19a)
        (author :full-affirmative s19l)
        (author :full-affirmative s20r)
        (author :full-affirmative s21r)
        (author :full-affirmative s22a)
        (author :full-affirmative s23a)
        (author :full-affirmative s24a)
        (author :full-affirmative s25r)
        (author :full-affirmative s26a)
        (author :full-affirmative s27a)
        (author :full-affirmative s28a)
        (author :full-affirmative s29a))
    :coref ((s1x :same-event s2k)
        (s1x :same-event s8e2)
        (s11w :same-entity s14o)
        (s11w :same-entity s20o)
        (s22a :subset-of s21a)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1and / and
    :op1 (s1i / identity-91
        :aspect state
        :ARG1 (s1a / 案
            :mod (s1g / 遇袭-00
                :aspect process
                :ARG1 (s1k / 车队
                    :possessor (s1o / international-organization
                        :name (s1on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
                :place (s1gz / local-region
                    :name (s1gzn / name :op1 "加沙"))))
        :ARG2 (s1ka / 空袭-01
            :aspect performance
            :ARG0 (s1mil / armed-organization
                :name (s1mln / name :op1 "国防军")
                :possessor (s1isr / country
                    :name (s1isrn / name :op1 "以色列")))
            :ARG1 s1k
            :instrument (s1uav / 无人机)
            :frequency 3
            :unit (s1cc / 次)
            :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod 晚)))
    :op2 (s1pv / 提供-01
        :aspect activity
        :ARG0 s1k
        :ARG1 (s1ha / 援助-01
            :aspect process
            :ARG1 (s1fd / 粮食
                :mod (s1rd / 人道)))
        :place (s1dl / city
            :name (s1dln / name :op1 "代尔拜莱赫")
            :part (s1zb / 中部
                :part (s1gzd / local-region
                    :name (s1gzdn / name :op1 "加沙" :op2 "地带"))))
        :temporal s1d))

# ::snt 2
# sentence level graph:
(s2hc / have-cause-91
    :aspect state
    :ARG1 (s2d / 身亡-01
        :aspect performance
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2mg / 名)
            :mod (s2rd / 人道)
            :possessor (s2k / 车队))
        :mod (s2qy / 全员))
    :ARG2 (s2a / 袭击-01
        :aspect performance
        :mod (s2z / 这)
        :unit (s2c / 场)
        :ARG1 s2k))

# ::snt 3
# sentence level graph:
(s3and / and
    :op1 (s3sb / 宣布-01
        :aspect performance
        :ARG0 (s3wk / international-organization
            :name (s3wkn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3zt / 暂停-01
            :aspect performance
            :ARG0 s3wk
            :ARG1 (s3act / 行动-01
                :aspect process
                :possessor s3wk
                :ARG1 (s3ha / 援助-01
                    :aspect process
                    :mod (s3rd / 人道))
                :place (s3gz / local-region
                    :name (s3gzn / name :op1 "加沙" :op2 "地带"))))
        :temporal (s3hou / 后
            :op1 (s3fs / 发生-01
                :aspect performance
                :ARG0 (s3e / 事件))))
    :op2 (s3zj / 指出-01
        :aspect performance
        :ARG0 s3wk
        :ARG1 (s3rx / 饶恕-00
            :aspect state
            :polarity -
            :ARG1 (s3bh / 行为
                :ARG1-of (s3ii / identity-91
                    :aspect state
                    :ARG2 (s3and2 / and
                        :op1 (s3zw / 作为-02
                            :aspect state
                            :ARG0 (s3lg / 粮食)
                            :ARG1 (s3wp / 武器
                                :mod (s3zz / 战争)))
                        :op2 (s3xj / 袭击-01
                            :aspect performance
                            :ARG1 (s3ym / 援助者
                                :mod (s3rd2 / 人道))))))))
    :op3 (s3bs / 表示-01
        :aspect performance
        :ARG0 (s3ld / 领袖
            :mod (s3gq / 各国)
            :mod (s3ws / 世界))
        :ARG1 (s3and3 / and
            :op1 (s3sh / 震惊-01
                :aspect state
                :ARG1 s3ld)
            :op2 (s3qz / 谴责-01
                :aspect performance
                :ARG0 s3ld
                :ARG1 (s3kj / 事件
                    :ARG1-of (s3id / identity-91
                        :aspect state
                        :ARG2 (s3kq / 空袭-01
                            :aspect performance)))))))

# ::snt 4
# sentence level graph:
(s4but / but-91
    :op1 (s4and / and
        :op1 (s4cs / 承认-01
            :aspect performance
            :ARG0 (s4isr / country :name (s4isrn / name :op1 "以色列"))
            :ARG1 (s4zr / 责任))
        :op2 (s4ds / 道歉-01
            :aspect performance
            :ARG0 s4isr))
    :op2 (s4jj / 坚持-01
        :aspect performance
        :ARG0 (s4fa / 军队
            :possessor s4isr)
        :ARG1 (s4id / identity-91
            :aspect state
            :ARG1 (s4ka / 空袭-01
                :aspect performance
                :mod (s4z / 这)
                :unit (s4y / 次))
            :ARG2 (s4yc / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4dd / 导致-01
                    :aspect performance
                    :ARG0 (s4wu / 以为-01
                        :aspect performance
                        :mod (s4wz / 误)
                        :ARG0 s4fa
                        :ARG1 (s4hr / 混入-01
                            :aspect performance
                            :ARG0 (s4cm / 成员
                                :mod (s4wf / 武装-01)
                                :ARG1-of (s4hg / have-org-role-92
                                    :ARG2 (s4hm / armed-organization
                                        :name (s4hmn / name :op1 "哈马斯"))))
                            :ARG1 (s4cc / 车队
                                :place (s4zh / 中)))))))))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5f / 发动-01
        :aspect performance
        :ARG0 (s5hm / 哈马斯)
        :ARG1 (s5ah / event
            :name (s5ahn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7))
    :op2 (s5and / and
        :op1 (s5yj / 予以-01
            :aspect performance
            :ARG0 (s5yf / 军队
                :possessor (s5isr / country :name (s5isrn / name :op1 "以色列")))
            :ARG1 (s5fj / 反击-01
                :aspect performance
                :ARG0 s5yf
                :ARG1 s5f)
            :temporal (s5sj / 随即))
        :op2 (s5xz / 宣战-01
            :aspect performance
            :ARG0 s5yf
            :ARG1 s5hm))
    :op3 (s5bf / 爆发-01
        :aspect performance
        :ARG1 (s5war / war
            :name (s5wn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :aspect state
    :ARG0 (s6dz / local-region
        :name (s6dzn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6fj / 饥荒
        :mod (s6rd / 人为)
        :mod (s6d / 大))
    :temporal (s6h / 后
        :op1 (s6c / 此))
    :cause (s6yg / 缘故
        :ARG2-of (s6in / include-91
            :ARG1 (s6fz / 封锁-01
                :aspect performance
                :ARG0 (s6is / country :name (s6isn / name :op1 "以色列"))
                :ARG1 s6dz))))

# ::snt 7
# sentence level graph:
(s7f / 身亡-01
    :aspect performance
    :ARG0 (s7w / 人员
        :quant 173
        :unit (s7g / 名)
        :possessor (s7un / international-organization
            :name (s7nn / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG0-of (s7tg / 提供-01
                :aspect performance
                :ARG1 (s7ha / 援助-01
                    :aspect process
                    :mod (s7rd / 人道主义))
                :ARG2 (s7pm / 平民
                    :mod (s7lg / local-region
                        :name (s7lgn / name :op1 "加沙"))))
            :ARG1-of (s7jc / 简称-01
                :aspect state
                :ARG2 (s7ab / unrwa)))
        :ARG0-of (s7gz / 工作-01
            :aspect activity))
    :place (s7xd / 行动-01
        :aspect process)
    :mod (s7yi / 已)
    :temporal (s7j / 截至
        :op1 (s7d / date-entity :year 2024 :month 4 :day 2)))

# ::snt 8
# sentence level graph:
(s8and / and
    :op1 (s8t / 通过-01
        :aspect performance
        :ARG0 (s8fg / 法官
            :ARG1-of (have-org-role-92
                :ARG2 (s8ict / international-organization
                    :name (s8icn / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8cy / 参与-01
                :aspect performance
                :ARG1 (s8sh / 审理-01
                    :aspect performance
                    :ARG1 (s8sc / 诉
                        :ARG0 (s8nz / country :name (s8nzn / name :op1 "南非"))
                        :ARG1 (s8isr / country :name (s8isrn / name :op1 "以色列")))))
        :ARG1 (s8cj / 裁决
            :mod (s8lp / 临时))
        :mod (s8yz / 一致)
        :temporal (s8tq / temporal-quantity
            :quant 3
            :unit (s8tt / 天)
            :mod (s8qf / 前
                :op1 (s8sf / 事发-01
                    :aspect performance))))
    :op2 (s8yq / 要求-02
        :aspect performance
        :ARG0 s8fg
        :ARG1 s8isr
        :ARG2 (s8and2 / and
            :op1 (s8bz / 保证-01
                :aspect performance
                :ARG0 s8isr
                :ARG1 (s8jr / 进入-01
                    :aspect performance
                    :ARG0 (s8wz / 物资
                        :mod (s8lr / 救援-01
                            :aspect process))
                    :ARG1 s8dz
                    :manner (s8zh / 阻碍-01
                        :aspect state
                        :polarity -)))
            :op2 (s8bz2 / 保证-01
                :aspect performance
                :ARG0 s8isr
                :ARG1 (s8sy / 供应
                    :aspect process
                    :ARG1 (s8sw / 水电
                        :mod (s8jb / 基本 生活所需))
                    :ARG2 (s8dz / local-region
                        :name (s8dzn / name :op1 "加沙" :op2 "地带"))))
            :op3 (s8zk / 展开-01
                :aspect performance
                :ARG0 s8isr
                :ARG1 (s8rd / 救援
                    :mod (s8rd2 / 人道主义)
                    :aspect process))))))

# ::snt 9
# sentence level graph:
(s9wr / 写道-01
    :aspect performance
    :ARG1 (s9ab / and-but
        :op1 (s9m / 面临-01
            :aspect state
            :ARG0 (s9gz / local-region
                :name (s9gzn / name :op1 "加沙"))
            :ARG1 (s9fj / 饥荒
                :mod (s9d / 大)))
        :op2 (s9f / 发生-01
            :aspect activity
            :ARG0 (s9fj2 / 饥荒
                :mod (s9d2 / 大))))
    :ARG2 (s9j / 裁决-01
        :mod (s9lp / 临时)))

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :aspect performance
    :ARG0 (s10gy / 观察员
        :mod (s10ln / 联合国))
    :ARG1 (s10d / 死亡-01
        :aspect performance
        :ARG0 (s10or / or
            :op1 (s10yy / 营养不良-01
                :aspect state)
            :op2 (s10tx / 脱水-01
                :aspect performance))
        :ARG1 (s10p / 人
            :quant 31
            :ARG2-of (s10in / include-91
                :ARG1 (s10p2 / 人
                    :quant 27
                    :ARG1-of (s10id / identity-91
                        :aspect state
                        :ARG2 (s10et / 儿童)))))
        :place (s10gz / local-region
            :name (s10gzn / name :op1 "加沙"))
        :mod (s10ij / 已经)))

# ::snt 11
# sentence level graph:
(s11and / and
    :op1 (s11c / 创办-01
        :aspect performance
        :ARG0 (s11p / person
            :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
            :mod (s11zz / 著名)
            :ARG1-of (s11rl / have-role-91
                :ARG3 (s11an / and
                    :op1 (s11cs / 厨师)
                    :op2 (s11lb / 老板
                        :possessor (s11rs / 餐馆)))))
        :ARG1 (s11o / international-organization
            :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房")
            :ARG1-of (s11id / identity-91
                :aspect state
                :ARG2 (s11z / 组织
                    :mod (s11r / 人道主义)))))
    :op2 (s11zl / 致力于-01
        :aspect habitual
        :ARG0 s11o
        :ARG1 (s11tg / 提供-01
            :aspect habitual
            :ARG0 s11o
            :ARG1 (s11sy / 援助-01
                :aspect process
                :mod (s11sp / 食品))
            :ARG2 (s11and2 / and
                :op1 (s11hm / 灾民
                    :ARG1-of (s11yx / 影响-01
                        :aspect state
                        :ARG0 (s11or2 / or
                            :op1 (s11zh / 灾害
                                :mod (s11zr / 自然))
                            :op2 (s11ch / 冲突
                                :mod (s11wq / 武装)))))
                :op2 (s11nm / 难民)))
        :place (s11gd / 地
            :mod (s11sj / 世界))))

# ::snt 12
# sentence level graph:
(s12c / consecutive
    :op1 (s12k / 开火-01
        :aspect performance
        :ARG0 (s12j / 狙击手
            :possessor (s12gj / armed-organization
                :name (s12gjn / name :op1 "国防军")
                :possessor (s12isr / country :name (s12isrn / name :op1 "以色列"))))
        :ARG1 (s12c2 / 汽车
            :possessor (s12wk / international-organization
                :name (s12wkn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12cen / 曾)
        :temporal (s12t / temporal-quantity
            :quant (两)
            :unit (s12u / 天)
            :mod (s12f / 前
                :op1 (s12g / 事发-01
                    :aspect performance))))
    :op2 (and
        :op1 (s12ts / 投诉-01
            :aspect performance
            :ARG0 s12wk
            :ARG2 s12isr
            :mod (s12li / 立刻))
        :op2 (s12yq / 要求-02
            :aspect performance
            :ARG0 s12wk
            :ARG1 s12isr
            :ARG2 (s12bz / 保障-01
                :aspect activity
                :ARG1 (s12an / 安全
                    :possessor (s12rs / 人员
                        :mod (s12rd / 人道)
                        :ARG0-of (s12gz / 工作-01)))))))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :aspect performance
    :ARG0 (s13w / international-organization
        :name (s13wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (s13y / 约 :op1 100)
        :unit (s13gt / 公吨)
        :ARG1-of (s13yt / 用于-01
            :aspect state
            :ARG2 (s13rs / 救援-01
                :aspect process
                :mod (s13rd / 人道主义))))
    :source (s13sh / 货船
        :place (s13pt / port
            :part (s13nb / 北部
                :part (s13lr / local-region
                    :name (s13lrn / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13t / temporal-quantity
        :quant (一)
        :unit (s13tu / 小时)
        :mod (s13f / 前
            :op1 (s13k / 发生-01
                :aspect performance
                :ARG0 (s13ka / 空袭-01
                    :aspect performance)))))

# ::snt 14
# sentence level graph:
(s14g / 前往-01
    :aspect performance
    :ARG0 (s14t / 货车
        :quant (一)
        :unit (s14u / 辆)
        :ARG0-of (s14yn / 运送-01
            :aspect performance
            :ARG1 (s14w / 物资
                :mod (s14r / 救援-01
                    :aspect process))))
    :ARG1 (s14cw / 仓库
        :ARG0-of (s14wz / 位于-01
            :aspect state
            :ARG1 (s14cy / city
                :name (s14cn / name :op1 "代尔拜莱赫")))
        :ARG0-of (s14yy / 用以-01
            :aspect state
            :ARG1 (s14cq / 存放-01
                :aspect process
                :ARG1 (s14gt / 粮食
                    :mod (s14lr / 救援-01
                        :aspect process)))))
    :manner (s14h / 护送-01
        :aspect performance
        :ARG0 (s14c / 车队
            :ARG0-of (s14zu / 组成-01
                :aspect state
                :ARG1 (s14cz / 汽车
                    :quant 3
                    :unit (s14cu / 辆))))
        :ARG1 s14t)
    :temporal (s14e / 尔后))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15h / 命中-01
        :aspect performance
        :ARG0 (s15w / 无人机
            :possessor (s15jd / 军队
                :possessor (s15isr / country :name (s15isrn / name :op1 "以色列"))))
        :ARG1 (s15car / 汽车
            :ord (s15or / ordinal-entity :value 1 :unit (s15cu / 辆)))
        :instrument (s15m / 导弹
            :mod (s15xs / 小型)
            :mod (s15jz / 精确 制导))
        :mod (s15sx / 首先)
        :temporal (s15hou / 后
            :op1 (s15and / and
                :op1 (s15x / 卸下-01
                    :aspect performance
                    :ARG0 (s15wk / 车队)
                    :ARG1 (s15cf / 粮食))
                :op2 (s15l / 离开-01
                    :aspect performance
                    :ARG0 s15wk
                    :ARG1 (s15cang / 仓库)))))
    :op2 (and
        :op1 (s15y / 移动-01
            :aspect performance
            :ARG1 (s15pp / 人员
                :ARG0-of (s15cs / 存活-01
                    :aspect performance))
            :goal (s15c2 / 车
                :ord (s15or2 / ordinal-entity :value 2 :unit (s15u2 / 辆)))
            :purpose (s15t / 逃跑-01
                :aspect endeavor
                :ARG0 s15pp))
        :op2 (s15h2 / 呼救-01
            :aspect performance
            :ARG0 s15pp
            :ARG1 (s15sj / 上级)
            :instrument (s15rd / 无线电))))

# ::snt 16
# sentence level graph:
(s16and / and
    :op1 (s16h / 命中-01
        :aspect performance
        :ARG0 (s16m / 导弹)
        :ARG1 (s16c / 车
            :ord (s16or / ordinal-entity :value 2 :unit (s16cu / 辆)))
        :mod (s16y / 也)
        :temporal (s16hou / 后
            :op1 (s16xs / 行驶-01
                :aspect performance
                :ARG0 s16c
                :duration (s16tq / temporal-quantity
                    :quant (s16sn / 数十)
                    :unit (s16mu / 秒钟)))))
    :op2 (s16l / 离-02
        :aspect state
        :ARG0 s16c
        :ARG1 (s16pos / 位置
            :place-of (s16j / 击毁-01
                :aspect performance
                :ARG1 (s16car1 / 汽车
                    :ord (s16or1 / ordinal-entity :value 1 :unit (s16cu1 / 辆)))))
        :ARG2 (s16dq / distance-quantity
            :quant (s16ap / 约 :op1 900)
            :unit (s16mm / 米)
            :mod (s16jj / 仅有))))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :op1 (s17m / 移动-01
        :aspect performance
        :ARG1 (s17p / 幸存者)
        :goal (s17c / 汽车
            :ord (s17or / ordinal-entity :value 3 :unit (s17cu / 辆)))
        :purpose (s17ln / 逃命-01
            :aspect endeavor
            :ARG0 s17p
            :mod (s17jx / 继续)))
    :op2 (s17d / 身亡-01
        :aspect performance
        :ARG0 (s17w / 工作者
            :quant 7
            :unit (s17u / 名)
            :mod (s17r / 人道)
            :possessor (s17t / 车队))
        :mod (s17q / 全员)
        :cause (s17y / 遭到-01
            :aspect performance
            :ARG0 s17t
            :ARG1 (s17a / 袭击-01
                :aspect performance
                :ARG0 (s17uav / 无人机)
                :ord (s17or3 / ordinal-entity :value 3 :unit (s17ci / 次)))
            :temporal (s17hou / 后
                :op1 (s17ds / 驶离-01
                    :aspect performance
                    :ARG0 s17p
                    :ARG1 (s17cr / 车
                        :ord (s17or2 / ordinal-entity :value 2 :unit (s17cu2 / 辆)))
                    :ARG2 (s17lo / 地点
                        :place-of (s17bb / 袭击-01
                            :aspect performance
                            :ARG1 s17cr))
                    :extent (s17dq / distance-quantity
                        :quant (s17ap / 约 :op1 1.6)
                        :unit (s17km / 公里)))))))

# ::snt 18
# sentence level graph:
(s18and / and
    :op1 (s18c / 长达-01
        :aspect state
        :ARG0 (s18d / 距离
            :mod (s18z / 整个)
            :ARG1-of (s18e / 逃离-01
                :aspect performance
                :ARG1 (s18f / 追杀-01)))
        :ARG1 (s18dq / distance-quantity
            :quant 2.43
            :unit (s18km / 公里)))
    :op2 (s18h / 命中-01
        :aspect performance
        :ARG1 (s18cc / 车
            :mod (每)
            :quant (一)
            :unit (s18u / 辆))
        :mod (s18jh / 几乎)
        :mod (s18j / 都)
        :manner (s18jj / 精确)
        :place (s18pl / 过程
            :ARG1-of (s18gg / 中)))
    :op3 (s18h2 / 命中-01
        :aspect performance
        :ARG1 (s18ec / 车
            :ord (s18or / ordinal-entity :value 2 :unit (s18us / 辆))
            :ARG1-of (s18in / include-91
                :ARG2 s18cc))
        :mod (s18geng / 更)
        :mod (s18zj / 直接)))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :op1 (s19and / and
        :op1 (s19dl / 得到-01
            :aspect performance
            :ARG0 (s19ta / 他们)
            :ARG1 (s19qb / 情报
                :ARG1-of (s19cz / 称-02
                    :aspect performance
                    :ARG0 s19ta
                    :ARG1 (s19c / contrast-91
                        :op1 (s19fx / 发现-01
                            :aspect performance
                            :ARG0 s19ta
                            :ARG1 (s19rw / 人员
                                :quant (一)
                                :unit (s19mg / 名)
                                :mod (s19wf / 武装-01)
                                :ARG0-of (s19cy / 持有-01
                                    :aspect state
                                    :ARG1 (s19qj / 枪械))
                                :ARG0-of (s19hn / 混-03
                                    :aspect performance
                                    :place (s19gc / 货车
                                        :mod (s19gai / 该)))))
                        :op2 (s19li / 停留-01
                            :aspect performance
                            :ARG0 (s19and2 / and
                                :op1 s19rw
                                :op2 (s19hc / 货车
                                    :mod (s19gai2 / 该)))
                            :ARG1 (s19ck / 仓库))))
                :ARG1-of (s19ms / have-source-91
                    :ARG2 (s19jd / 军队
                        :possessor (s19isr / country :name (s19isrn / name :op1 "以色列")))))))
        :op2 (s19lk / 离开-01
            :aspect performance
            :ARG0 (s19wk / 车队
                :possessor (s19wk2 / international-organization
                    :name (s19wkn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19ck
            :manner (s19an / 按照-01
                :aspect performance
                :ARG1 (s19lx / 路线
                    :ARG1-of (s19pz / 批准-01
                        :aspect performance
                        :ARG0 s19jd)))))
    :op2 (s19xd / 下达-01
        :aspect performance
        :ARG0 (s19bm / 部门
            :ARG0-of (s19ak / 确保-01
                :aspect performance
                :ARG1 (s19rt / 安全
                    :possessor (s19wk3 / 车队
                        :possessor s19wk2))))
        :ARG1 (s19mc / 命令
            :ARG1-of (s19gc2 / 攻击-01
                :aspect performance
                :ARG0 (s19uv / 无人机
                    :possessor s19jd)))
        :ARG2 (s19yz / 操作员
            :possessor s19uv)
        :mod (s19hy / 还是)))

# ::snt 20
# sentence level graph:
(s20c / 指出-01
    :aspect performance
    :ARG0 (s20wk / international-organization
        :name (s20wkn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20b / but-91
        :op1 (s20yz / 印有-01
            :aspect state
            :ARG0 (s20bq / 标志
                :possessor (s20gt / 团体
                    :mod (s20gai / 该)))
            :ARG1 (s20sc / 汽车
                :part (s20cd / 车顶)
                :part (s20cs / 侧面))
            :mod (s20qc / 清楚))
        :op2 (s20fa / 发动-01
            :aspect performance
            :ARG0 (s20jd / 军队
                :possessor (s20isr / country :name (s20isrn / name :op1 "以色列")))
            :ARG1 (s20xj / 袭击-01
                :aspect performance
                :ARG1 (s20cq / 车队))
            :place (s20zd / 地带
                :mod (s20qc2 / 去 冲突)
                :ARG1-of (s20ii / identity-91
                    :aspect state
                    :ARG2 (s20dz / deconflicted-zone))
                :ARG1-of (s20kz / 控制-01
                    :aspect state
                    :ARG0 s20jd)))
        :mod (s20ff / 还是)))

# ::snt 21
# sentence level graph:
(s21and / and
    :op1 (s21fx / 分析-01
        :aspect performance
        :ARG0 (s21org / organization
            :name (s21orgn / name :op1 "啤令猫")
            :mod (s21jd / 调查))
        :ARG1 (s21rp / 影像))
    :op2 (s21bd / 报导-01
        :aspect performance
        :ARG0 s21org
        :ARG1 (s21hx / 具有-01
            :aspect state
            :ARG0 (s21kg / 空袭-01
                :aspect performance
                :mod (s21zh / 这)
                :unit (s21cz / 次))
            :ARG1 (s21ty / 特征
                :mod (s21jz / 精准)
                :ARG1-of (s21yy2 / identity-91
                    :aspect state
                    :ARG2 (s21xl / 空袭-01
                        :aspect performance
                        :ARG0 (s21isr / country :name (s21isrn / name :op1 "以色列"))
                        :mod (s21jzz / 精准))))))
    :op3 (s21c1 / identity-91
        :aspect state
        :ARG1 (s21zb1 / 坐标
            :mod (s21dw / 全球 定位)
            :possessor (s21ka1 / 空袭-01
                :ord (s21or1 / ordinal-entity :value 1 :unit (s21u1 / 次))))
        :ARG2 (s21pt1 / thing
            :mod (s21bw1 / 北纬 :quant 31.4118 :unit (s21d1 / 度))
            :mod (s21dx1 / 东经 :quant 34.3231 :unit (s21d2 / 度)))))

# ::snt 22
# sentence level graph:
(s22and / and
    :op1 (s22xb / 相隔-01
        :aspect state
        :ARG0 (s22pa / 位置
            :place-of (s22kg / 发生-01
                :aspect performance
                :ARG0 (s22k1 / 空袭-01
                    :ord (s22or1 / ordinal-entity :value 2 :unit (s22u1 / 次)))))
        :ARG1 (s22dq1 / distance-quantity
            :quant 800
            :unit (s22mu1 / 米)))
    :op2 (s22lx / 离-02
        :aspect state
        :ARG0 (s22k2 / 空袭-01
            :ord (s22or2 / ordinal-entity :value 3 :unit (s22u2 / 次)))
        :ARG1 (s22pb / 位置
            :place-of (s22k3 / 空袭-01
                :ord (s22or3 / ordinal-entity :value 2 :unit (s22u3 / 次))))
        :ARG2 (s22dq2 / distance-quantity
            :quant 1.6
            :unit (s22km2 / 公里))))

# ::snt 23
# sentence level graph:
(s23c / contrast-91
    :op1 (s23z / 指定-01
        :aspect performance
        :ARG0 (s23isr / country :name (s23isrn / name :op1 "以色列"))
        :ARG1 (s23rd / 道路
            :quant (两)
            :mod (头)
            :ARG1-of (s23wx / 遇袭-00
                :aspect performance
                :place (s23pl / 地点
                    :quant (两)
                    :ord (s23or / ordinal-entity :value 1 :range 2))))
        :ARG2 (s23ad / 道路
            :mod (s23rm / 人道主义 援助 可用)
            :ARG1-of (s23ai / identity-91
                :aspect state
                :ARG2 (s23ac / accessible-road-for-humanitarian-aid)))
        :ARG1-of (s23src / have-source-91
            :ARG2 (s23oc / organization
                :name (s23ocn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :mod (s23ocx / OCHA-abbr)))
    :op2 (s23lw / 位于-01
        :aspect state
        :ARG0 (s23sx / 地点
            :ord (s23or2 / ordinal-entity :value 3 :unit (s23u4 / 次))
            :ARG1-of (s23wx2 / 遇袭-00
                :aspect performance))
        :ARG1 (s23gx / 旁边
            :part (s23gl / 公路
                :mod (s23zt / 这条)))))

# ::snt 24
# sentence level graph:
(s24but / but-91
    :op1 (s24yy / 移送-01
        :aspect performance
        :ARG0 (s24hcs / organization
            :name (s24hcsn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24rs / 人道 工作者
            :quant 7
            :unit (s24u / 名)
            :possessor (s24wk / international-organization
                :name (s24wkn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24cz / 穿着-00
                :aspect state
                :ARG1 (s24hz / 装备
                    :mod (s24bh / 保护))))
        :ARG2 (s24hos / facility
            :name (s24hosn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24cty / city
                :name (s24ctyn / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (s24zj / 抢救-01
            :aspect performance
            :ARG1 s24rs))
    :op2 (s24bz / 不治身亡-01
        :aspect performance
        :ARG0 s24rs
        :mod (s24zz / 最终)
        :mod (s24qy / 全员)))

# ::snt 25
# sentence level graph:
(s25yy / 运-02
    :aspect performance
    :ARG1 (s25ty / 遗体)
    :ARG2 (s25hos / 医院
        :part (s25nb / 南部
            :part (s25lr / local-region
                :name (s25lrn / name :op1 "加沙"))))))

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :op1 (s26yh / 运回-01
        :aspect performance
        :ARG1 (s26gt / 遗体
            :quant 6
            :unit (s26u / 名)
            :mod (s26wm / 外籍)
            :ARG0-of (s26gz / 工作-01))
        :ARG2 (s26ygj / 国家
            :mod (s26yj / 原居))
        :path (s26eg / country :name (s26egn / name :op1 "埃及"))
        :temporal (s26d / date-entity :month 4 :day 3))
    :op2 (s26zz / 葬-00
        :aspect performance
        :ARG1 (s26py / 雇员
            :mod (s26pl / 巴勒斯坦))
        :place (s26lr2 / local-region
            :name (s26lrn2 / name :op1 "加沙" :op2 "地带"))))

# ::snt 27
# sentence level graph:
(s27i / include-91
    :ARG1 (s27and / and
        :op1 (s27p1 / person
            :quant 1
            :ARG1-of (s27id / identity-91
                :aspect state
                :ARG2 (s27pal / person
                    :mod (s27nat / nationality :name (s27natn / name :op1 "巴勒斯坦"))))
            :ARG0-of (s27ju / 居-02
                :aspect state
                :ARG1 (s27cy / city
                    :name (s27cyn / name :op1 "拉法")
                    :part (s27sb / 南部
                        :part (s27gz / local-region
                            :name (s27gzn / name :op1 "加沙")))))
            :mod (s27yj / 原))
        :op2 (s27p2 / person
            :quant 1
            :ARG0-of (s27lz / 来自-01
                :aspect state
                :ARG1 (s27pl / country :name (s27pln / name :op1 "波兰"))))
        :op3 (s27p3 / person
            :quant 1
            :ARG0-of (s27lz2 / 来自-01
                :aspect state
                :ARG1 (s27au / country :name (s27aun / name :op1 "澳大利亚"))))
        :op4 (s27hv / have-91
            :aspect state
            :ARG1 (s27p4 / person :quant 1)
            :ARG2 (s27gj / 国籍
                :mod (s27sc / 双重)
                :op? (s27ust / and
                    :op1 (s27us / country :name (s27usn / name :op1 "美国"))
                    :op2 (s27ca / country :name (s27can / name :op1 "加拿大")))))
        :op5 (s27y3 / person
            :quant 3
            :mod (s27ld / 另外)
            :ARG0-of (s27lz3 / 来自-01
                :aspect state
                :ARG1 (s27uk / country :name (s27ukn / name :op1 "英国")))))
    :ARG2 (s27ysh / 遇难者))

# ::snt 28
# sentence level graph:
(s28c / contrast-91
    :op1 (s28yq / 要求-02
        :aspect performance
        :ARG0 (s28js / 家属
            :possessor (s28gz / 工作者
                :mod (s28rd / 人道)
                :mod (s28nt / nationality :name (s28ntn / name :op1 "澳大利亚"))))
        :ARG2 (s28tz / 调查-01
            :aspect performance
            :ARG1 (s28tv / truth-value
                :polarity-of (s28sj / 涉及-01
                    :aspect performance
                    :ARG0 s28sh
                    :ARG1 (s28zz / 罪行
                        :mod (s28zh / 战争)))))
    :op2 (s28jj / 拒绝-01
        :aspect performance
        :ARG0 (s28jj2 / 家属
            :possessor (s28gz2 / 工作者
                :mod (s28rd2 / 人道)
                :mod (s28nt2 / nationality :name (s28ntn2 / name :op1 "美加")))
        :ARG1 (s28jy / 接受-01
            :aspect performance
            :polarity -
            :ARG0 s28jj2
            :ARG1 (s28dq / 道歉-01
                :aspect performance
                :ARG0 (s28isr / country :name (s28isrn / name :op1 "以色列"))))))
    :op3 (s28yq2 / 要求-02
        :aspect performance
        :ARG0 s28jj2
        :ARG1 (s28usa / country :name (s28usan / name :op1 "美国"))
        :ARG2 (s28zk / 展开-01
            :aspect performance
            :ARG0 s28jj2
            :ARG1 (s28dl / 调查-01
                :aspect performance
                :mod (s28du / 独立)))
    :op4 (s28tz2 / 停止-01
        :aspect performance
        :ARG0 s28usa
        :ARG1 (s28tg / 提供-01
            :aspect activity
            :ARG0 s28usa
            :ARG1 (s28wp / 武器)
            :ARG2 (s28isr2 / country :name (s28isrn2 / name :op1 "以色列")))))

# ::snt 29
# sentence level graph:
(s29but / but-91
    :op1 (s29jh / 计划-01
        :aspect endeavor
        :ARG0 (s29wk / international-organization
            :name (s29wkn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29gy / 供应-01
            :aspect process
            :ARG0 s29wk
            :ARG1 (s29lf / 粮食
                :quant 340
                :unit (s29gt / 公吨))
            :ARG2 (s29pm / 平民
                :mod (s29lg / local-region
                    :name (s29lgn / name :op1 "加沙"))))
        :mod (s29yb / 原本)
        :temporal (s29hou / 后
            :op1 (s29xb / 宣布-01
                :aspect performance
                :ARG0 s29wk
                :ARG1 (s29zt / 暂停-01
                    :aspect performance
                    :ARG0 s29wk
                    :ARG1 (s29act / 行动-01
                        :aspect process
                        :place (s29lg2 / local-region
                            :name (s29lgn2 / name :op1 "加沙"))
                        :mod (s29rd / 人道主义)))))
    :op2 (s29and / and
        :op1 (s29zz / 折返-00
            :aspect performance
            :ARG1 (s29fl / 船队
                :mod (s29hb / 货船)
                :ord (s29or / ordinal-entity :value 2 :unit (s29dl / 队))
                :ARG0-of (s29qq / 前往-01
                    :aspect performance
                    :ARG1 (s29lg3 / local-region
                        :name (s29lgn3 / name :op1 "加沙"))
                    :purpose (s29yy / 运送-01
                        :aspect performance
                        :ARG1 (s29gl / 粮食
                            :mod (s29ry / 救援-01
                                :aspect process)))))
            :goal (s29gg / country :name (s29ggn / name :op1 "塞浦路斯"))
            :temporal (s29dte / date-entity :month 4 :day 3))
        :op2 (s29cc / contrast-91
            :op1 (identity-91-a / identity-91
                :aspect state
                :ARG1 (s29zl / 粮食
                    :quant (约 :op1 240)
                    :unit (s29gt2 / 公吨)
                    :ARG1-of (s29yz / 运载-00
                        :aspect performance
                        :ARG0 s29fl))
                :ARG2 (s29pi / 批
                    :ord (s29or2 / ordinal-entity :value 2)
                    :part-of (s29yz2 / 粮食
                        :mod (s29yz3 / 援助))))
            :op2 (identity-91-b / identity-91
                :aspect state
                :ARG1 (s29yc / 粮食
                    :quant 100
                    :unit (s29gt3 / 公吨))
                :ARG2 (s29pi2 / 批
                    :ord (s29or3 / ordinal-entity :value 1)
                    :ARG1-of (s29xs / 卸下-01
                        :aspect performance
                        :place (s29pt2 / port
                            :part (s29nb2 / 北部
                                :part (s29lr2 / local-region
                                    :name (s29lrn2 / name :op1 "加沙" :op2 "地带"))))
                        :temporal (s29fp / 前
                            :op1 (s29sb / 空袭-01
                                :aspect performance
                                :mod (s29ben / 本次)
                                :ARG1-of (s29shi / 事件)))))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1ka)
               (s1d :contained s1ka)
               (s1d :contained s1pv)
               (present-reference :overlap s1i)
               (document-creation-time :before s2a)
               (s2a :overlap s2d)
               (s2a :overlap s2hc)
               (document-creation-time :before s3sb)
               (s3sb :before s3fs)
               (s3sb :overlap s3zt)
               (s3sb :overlap s3zj)
               (s3sb :overlap s3bs)
               (s3zt :overlap s3act)
               (s3zj :overlap s3rx)
               (s3bs :overlap s3qz)
               (document-creation-time :before s4jj)
               (s4jj :before s4cs)
               (s4jj :before s4ds)
               (document-creation-time :before s5f)
               (s5f :before s5bf)
               (s5f :before s5yj)
               (document-creation-time :before s6m)
               (s6m :overlap s6fz)
               (s7j :contained s7f)
               (document-creation-time :before s7f)
               (document-creation-time :before s8t)
               (s8t :before s8yq)
               (s8sf :before s8t)
               (document-creation-time :before s9wr)
               (present-reference :overlap s9m)
               (s9m :overlap s9f)
               (document-creation-time :before s10r)
               (s10r :before s10d)
               (document-creation-time :before s11c)
               (s11c :before s11zl)
               (document-creation-time :before s12k)
               (s12k :before s12ts)
               (s1ka :before s12k)
               (document-creation-time :before s13x)
               (s13x :after s13k)
               (s13x :after s14g)
               (document-creation-time :before s14g)
               (document-creation-time :before s15h)
               (s15h :before s15x)
               (s15h :after s15y)
               (s15h :after s15h2)
               (document-creation-time :before s16h)
               (s15h :after s16h)
               (document-creation-time :before s17m)
               (s17m :overlap s17d)
               (document-creation-time :before s18c)
               (s18c :overlap s18h)
               (document-creation-time :before s19dl)
               (s19dl :overlap s19xd)
               (document-creation-time :before s20c)
               (s20c :overlap s20fa)
               (document-creation-time :before s21bd)
               (s21bd :overlap s21fx)
               (document-creation-time :before s22xb)
               (s22xb :overlap s22lx)
               (document-creation-time :before s23z)
               (s23z :overlap s23lw)
               (document-creation-time :before s24yy)
               (s24yy :before s24bz)
               (document-creation-time :before s25yy)
               (document-creation-time :before s26yh)
               (s26yh :overlap s26zz)
               (present-reference :overlap s27lz)
               (document-creation-time :before s28yq)
               (s28yq :overlap s28jj)
               (document-creation-time :before s29xb)
               (s29xb :before s29zt))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1ka)
            (author :full-affirmative s1pv)
            (author :full-affirmative s1ha)
            (author :full-affirmative s1g)
            (author :full-affirmative s2hc)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3sb)
            (author :full-affirmative s3zt)
            (author :full-affirmative s3act)
            (author :full-affirmative s3ha)
            (author :full-affirmative s3fs)
            (author :full-affirmative s3zj)
            (author :full-negative s3rx)
            (author :full-affirmative s3zw)
            (author :full-affirmative s3xj)
            (author :full-affirmative s3bs)
            (author :full-affirmative s3sh)
            (author :full-affirmative s3qz)
            (author :full-affirmative s3kq)
            (author :full-affirmative s3ii)
            (author :full-affirmative s4cs)
            (author :full-affirmative s4ds)
            (author :full-affirmative s4jj)
            (author :full-affirmative s4id)
            (author :full-affirmative s4ka)
            (author :full-affirmative s4wu)
            (author :full-affirmative s4hr)
            (author :full-affirmative s4dd)
            (author :full-affirmative s5f)
            (author :full-affirmative s5yj)
            (author :full-affirmative s5fj)
            (author :full-affirmative s5xz)
            (author :full-affirmative s5bf)
            (author :full-affirmative s6m)
            (author :full-affirmative s6fz)
            (author :full-affirmative s7f)
            (author :full-affirmative s7tg)
            (author :full-affirmative s7ha)
            (author :full-affirmative s7xd)
            (author :full-affirmative s7jc)
            (author :full-affirmative s8t)
            (author :full-affirmative s8cy)
            (author :full-affirmative s8sh)
            (author :full-affirmative s8sf)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8bz)
            (author :full-negative s8zh)
            (author :full-affirmative s8bz2)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8lr)
            (author :full-affirmative s9wr)
            (author :full-negative s9m)
            (author :full-affirmative s9f)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s10yy)
            (author :full-affirmative s10tx)
            (author :full-affirmative s11c)
            (author :full-affirmative s11zl)
            (author :full-affirmative s11tg)
            (author :full-affirmative s11sy)
            (author :full-affirmative s11yx)
            (author :full-affirmative s12k)
            (author :full-affirmative s12ts)
            (author :full-affirmative s12yq)
            (author :full-affirmative s12bz)
            (author :full-affirmative s13x)
            (author :full-affirmative s13k)
            (author :full-affirmative s13ka)
            (author :full-affirmative s13rs)
            (author :full-affirmative s14g)
            (author :full-affirmative s14yn)
            (author :full-affirmative s14h)
            (author :full-affirmative s14cq)
            (author :full-affirmative s14r)
            (author :full-affirmative s15h)
            (author :full-affirmative s15x)
            (author :full-affirmative s15l)
            (author :full-affirmative s15y)
            (author :full-affirmative s15t)
            (author :full-affirmative s15h2)
            (author :full-affirmative s16h)
            (author :full-affirmative s16xs)
            (author :full-affirmative s16l)
            (author :full-affirmative s16j)
            (author :full-affirmative s17m)
            (author :full-affirmative s17ln)
            (author :full-affirmative s17d)
            (author :full-affirmative s17y)
            (author :full-affirmative s17a)
            (author :full-affirmative s17ds)
            (author :full-affirmative s18c)
            (author :full-affirmative s18h)
            (author :full-affirmative s18h2)
            (author :full-affirmative s18e)
            (author :full-affirmative s19dl)
            (author :full-affirmative s19fx)
            (author :full-affirmative s19li)
            (author :full-affirmative s19lk)
            (author :full-affirmative s19xd)
            (author :full-affirmative s19an)
            (author :full-affirmative s20c)
            (author :full-affirmative s20yz)
            (author :full-affirmative s20fa)
            (author :full-affirmative s20xj)
            (author :full-affirmative s21fx)
            (author :full-affirmative s21bd)
            (author :full-affirmative s21hx)
            (author :full-affirmative s21kg)
            (author :full-affirmative s22xb)
            (author :full-affirmative s22lx)
            (author :full-affirmative s23z)
            (author :full-affirmative s23lw)
            (author :full-affirmative s24yy)
            (author :full-affirmative s24bz)
            (author :full-affirmative s25yy)
            (author :full-affirmative s26yh)
            (author :full-affirmative s26zz)
            (author :full-affirmative s27lz)
            (author :full-affirmative s27ju)
            (author :full-affirmative s28yq)
            (author :full-affirmative s28jj)
            (author :full-negative s28jy)
            (author :full-affirmative s28tz)
            (author :full-affirmative s28zk)
            (author :full-affirmative s28tz2)
            (author :full-affirmative s29jh)
            (author :full-affirmative s29gy)
            (author :full-affirmative s29xb)
            (author :full-affirmative s29zt)
            (author :full-affirmative s29zz)
            (author :full-affirmative s29qq)
            (author :full-affirmative s29yy)
            (author :full-affirmative s29xs))
    :coref ((s1ka :same-event s13ka)
            (s1ka :same-event s12g)
            (s3sb :same-event s29xb)
            (s2k :same-entity s1k)))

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
  the gold has, you do not: identity-91; identity-91 :ARG1 案; identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 遇袭-00 :aspect performance; identity-91 :ARG2 事件; 事件 :mod 空袭-01; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization ... (23 more)
  you have, the gold does not: and; and :op1 s1identity-91; s1identity-91; s1identity-91 :ARG1 案; 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; s1identity-91 :ARG2 事件; None :ARG1 事件; None; None :ARG2 空袭-01; armed-organization :mod country; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity ... (12 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 工作者 :unit 名; 名; 工作者 :possessor 车队; 身亡-01 :mod 全员; 全员; 袭击-01 :ARG1 车队; 袭击-01 :mod 这; 这; 袭击-01 :unit 场; 场
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: and; and :op1 宣布-01; international-organization :polarity -; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; and :op2 指出-01; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and ... (18 more)
  you have, the gold does not: s3and; s3and :op1 宣布-01; 暂停-01 :ARG0 international-organization; 暂停-01 :ARG1 援助-01; 援助-01 :ARG0 international-organization; 援助-01 :mod 人道; 援助-01 :place local-region; 援助-01 :aspect process; 宣布-01 :temporal 后; s3and :op2 指出-01; None :ARG1 行为; None; None :ARG2 None; None ... (14 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 导致-01 :ARG0 以为-01; 以为-01; 以为-01 :ARG0 country; 以为-01 :ARG1 混入-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯; 哈马斯 ... (5 more)
  you have, the gold does not: but-91; but-91 :op1 and; 承认-01 :mod 立刻; but-91 :op2 坚持-01; 坚持-01 :ARG0 军队; 军队; 军队 :mod country; 导致-01 :ARG0 误以为-00; 误以为-00; 误以为-00 :ARG0 军队; 误以为-00 :ARG1 混入-01; None :ARG1 成员; None; None :ARG2 armed-organization ... (6 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive :op1 发动-01; consecutive :op2 and; and :op1 予以-01; 予以-01 :ARG0 country; and :op2 宣战-01; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and; consecutive :op3 爆发-01
  you have, the gold does not: and :op1 发动-01; and :op2 consecutive; consecutive :op1 予以-01; 予以-01 :ARG0 方面; 方面; 方面 :mod country; 反击-01 :ARG0 方面; 反击-01 :ARG1 armed-organization; 予以-01 :mod 随即; 随即; consecutive :op2 宣战-01; 宣战-01 :ARG0 方面; 宣战-01 :ARG1 armed-organization; and :op3 爆发-01
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01
  you have, the gold does not: None :ARG2 缘故; None; None :ARG1 封锁-01; 面临-01 :mod 正; 正
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :aspect state; 援助-01 :mod 人道主义; 平民 :place local-region; local-region; local-region :name name; name; name :op1 "加沙"; 提供-01 :aspect activity; 身亡-01 :temporal 至; 至; 至 :op1 date-entity; 身亡-01 :temporal 行动-01 ... (2 more)
  you have, the gold does not: 身亡-01 :place 行动; 行动; 身亡-01 :temporal 截至; 截至; 截至 :op1 date-entity; None :ARG1 身亡-01; None; None :ARG2 简称-01; 援助-01 :ARG1 人道主义; 援助-01 :ARG2 平民; 平民 :mod 加沙; 加沙
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and; and :op1 通过-01; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 种族 ... (64 more)
  you have, the gold does not: None :ARG3 法官; None; None :ARG2 international-organization; 审理-01 :ARG1 诉; 诉; 诉 :ARG0 country; 诉 :ARG1 犯下-01; 罪 :mod 种族灭绝; 种族灭绝; 法官 :ARG1 裁决; 裁决; 裁决 :mod 临时; 临时; 法官 :mod 一致 ... (3 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :aspect state
  you have, the gold does not: 危机 :mod 大饥荒; 面临-01 :polarity -; 面临-01 :aspect state; 发生-01 :ARG0 饥荒; 饥荒; 饥荒 :mod 大; 大; 发生-01 :mod 正在; 正在; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "联合国"; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG1 人; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 儿童; identity-91 :aspect state; name
  you have, the gold does not: 观察员 :mod 联合国; 联合国; 报告-01 :ARG1 include-91; None :ARG1 人; None; None :ARG2 儿童; 死亡-01 :ARG0 人; 营养不良-01 :aspect state; 脱水-01 :aspect state; 报告-01 :mod 已经; 已经
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and; and :op1 identity-91; 创办-01 :ARG1 组织; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and; and :op1 厨师; and :op2 老板; and :mod 著名; and :op2 致力于-01; 援助-01 :aspect performance; 提供-01 :ARG2 and; and ... (20 more)
  you have, the gold does not: s11and; s11and :op1 identity-91; 创办-01 :ARG1 international-organization; None :ARG1 person; None; None :ARG3 None; None; None :op1 厨师; 厨师 :mod 著名; None :op2 老板; s11and :op2 致力于-01; 提供-01 :ARG0 international-organization; 提供-01 :ARG2 灾民; 影响-01 :ARG1 灾民 ... (8 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; temporal-quantity :mod 前; 前; 前 :op1 事发-01; 事发-01 :aspect performance; temporal-quantity :unit 天; 天; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01 ... (16 more)
  you have, the gold does not: armed-organization :part 狙击手; armed-organization :mod country; 汽车 :possessor international-organization; temporal-quantity :quant None; None; temporal-quantity :unit None; None; temporal-quantity :mod None; None; None :op1 事发-01; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :mod 立刻 ... (13 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 粮食 :quant 约; 约; 约 :op1 100; 用于-01 :ARG1 粮食; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 卸下-01 :source 货船; 货船; 货船 :place 港口 ... (24 more)
  you have, the gold does not: 粮食 :ARG0 用于-01; 用于-01 :ARG1 援助-01; 援助-01; 援助-01 :ARG1 救援-01; 救援-01 :aspect process; 粮食 :quant 100; 100; 卸下-01 :ARG1 粮食; 卸下-01; 卸下-01 :ARG0-of ...
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 前往-01; 前往-01 :ARG0 货车; 货车; 货车 :unit 辆; 辆; 货车 :quant 1; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 运送-01 :ARG0 货车; 运送-01 ... (44 more)
  you have, the gold does not: empty
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 导弹 :mod 制导; 制导; 制导 :mod 精确; 精确; 军队 :possessor 导弹; 军队; country :possessor 军队; country; country :name name; name ... (22 more)
  you have, the gold does not: and :op3 命中-01; 导弹 :mod 精确制导; 精确制导; 汽车 :ord None; None; None :value 1; None :unit None; None; None :value 2; None :unit None; 命中-01 :ARG2 无人机; 无人机 :mod None; None; 命中-01 :mod 首先 ... (10 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 命中-01 :ARG0 导弹; 导弹; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 2; 行驶-01 :aspect endeavor; 行驶-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 数十; 数十; temporal-quantity :unit 秒钟; 秒钟 ... (11 more)
  you have, the gold does not: 车 :ord None; None; None :value 2; None :unit None; None; None :value 1; None :unit None; 行驶-01 :ARG0 车; 行驶-01 :quant None; None; 行驶-01 :unit None; None; 行驶-01 :aspect activity; 命中-01 :mod 也 ... (9 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 继续-01 :aspect activity; contrast-91 :op2 consecutive ... (28 more)
  you have, the gold does not: but-91; but-91 :op1 移动-01; 移动-01 :ARG1 车; 车 :ord None; None; None :value 3; None :unit None; None; None :value 3; None :unit None; None; None :value 2; None :unit None; None :value 2 ... (25 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; distance-quantity :unit 公里; 公里; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :manner 精确; 命中-01 :temporal 中; 中 ... (9 more)
  you have, the gold does not: 逃离-01 :ARG1 距离; 逃离-01 :ARG0 追杀-01; 追杀-01 :aspect performance; distance-quantity :unit None; None; 车 :quant None; None; 车 :mod 每; 每; 命中-01 :mod 精确; 命中-01 :mod 几乎; 车 :ord None; None; None :value 2 ... (5 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name; name :op1 "以色列"; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91 ... (113 more)
  you have, the gold does not: empty
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; and; and :op1 车顶; and :op2 侧面; 侧面; 汽车 :possessor and; 车队 :part 汽车; 印有-01 :manner 清楚; but-91 :ARG2 发动-01 ... (21 more)
  you have, the gold does not: 指出-01 :ARG1 袭击-01; 袭击-01 :ARG0 armed-organization; armed-organization; armed-organization :mod 以军; 以军; 袭击-01 :location 区域; 区域; 区域 :mod deconflicted-zone; 袭击-01 :concession 印有-01; 印有-01 :ARG1 车顶; 汽车 :part 车顶; 印有-01 :ARG2 标志; 标志 :mod 团体; 印有-01 :mod 清楚
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01 :aspect process; and :op2 报导-01; 报导-01 :aspect process ... (54 more)
  you have, the gold does not: 调查-01 :ARG1 organization; 调查-01 :ARG0 报道; 报道; 报导-01 :ARG1 空袭-01; None :ARG1 空袭-01; None; None :ARG2 特征; 特征 :mod 精准; 报导-01 :ARG2 坐标; 坐标; 坐标 :mod 全球定位; 全球定位; None :ARG1 坐标; None ... (9 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 相隔-00 :ARG0 位置; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 隔-00 :ARG0 implicit-argument; implicit-argument ... (8 more)
  you have, the gold does not: 相隔-00 :ARG0 空袭-01; 空袭-01 :ord None; None; None :value 2; None :unit None; None; None :value 1; None :unit None; None :value 3; None :unit None; None :value 2; None :unit None; 相隔-00 :ARG1 空袭-01; 空袭-01 :ord None ... (13 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 遇袭-00 :aspect performance; 获-01 :ARG1 指定-01; 指定-01; 指定-01 :ARG0 country; 指定-01 :ARG1 道路 ... (41 more)
  you have, the gold does not: 获-01 :ARG0 country; 获-01 :ARG1 道路; 遇袭-00 :ARG1 道路; 遇袭-00 :ord None; None; None :value 2; None :unit None; None; None :value 3; None :unit None; 遇袭-00 :ARG0 地点; 获-01 :ARG2 可用-01; 可用-01 :ARG1 公路; 公路 ... (14 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91; but-91 :op1 移送-01; 移送-01 :ARG0 organization; organization; organization :name name; 移送-01 :ARG1 工作者; 工作者; 穿着-00 :ARG0 工作者; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :quant 7; 工作者 :part international-organization ... (18 more)
  you have, the gold does not: and; and :op1 移送-01; 移送-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 移送-01 :ARG1 人员; 人员; 人员 :quant 7; 人员 :unit None; None; 人员 :mod 人道; 穿着-00 :ARG0 人员; 装备 :mod 保护; 保护 ... (10 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 运-02 :ARG1 遗体; 运-02; 医院 :place local-region; local-region :part 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 遗体; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 外籍; 人员 :quant 6; 人员 :unit 名 ... (29 more)
  you have, the gold does not: empty
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and; and :op1 person; person :mod country; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; local-region; local-region :name name; name :op1 "加沙"; 居-02 :mod 原 ... (38 more)
  you have, the gold does not: s27and; s27and :op1 遇难-01; 遇难-01; 遇难-01 :ARG0 person; person :ARG0-of ...; s27and :op2 居-02; person :mod 巴勒斯坦; 巴勒斯坦; 居-02 :ARG1 南部; 南部 :part 拉法; 拉法; city :part 拉法; name :op2 "市"; s27and :op3 来自-01 ... (19 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 人道; 工作者 :mod nationality; nationality; nationality :name name; name :op1 "澳大利亚"; 要求-01 :ARG1 调查-01; 涉及-01 :aspect state; 调查-01 :aspect performance ... (38 more)
  you have, the gold does not: 家属 :mod 人道工作者; 人道工作者; have-rel-role-92 :ARG1 家属; have-rel-role-92; have-rel-role-92 :ARG2 ...; 要求-02 :ARG1 调查-01; and :op2 拒绝-01; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉; 道歉; have-source-91 :ARG1 道歉; have-source-91; have-source-91 :ARG2 country; and :op3 展开-01 ... (6 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 计划-01; 计划-01; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 计划-01 :ARG1 consecutive; consecutive ... (132 more)
  you have, the gold does not: empty
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-affirmative 空袭-01(s3)); (author :full-affirmative 谴责-01(s3)); (author :full-affirmative 发生-01(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)) ... (341 more)
  you have, the gold does not: (document-creation-time :after date-entity(s1)); (document-creation-time :before 空袭-01(s1)); (date-entity(s1) :contained 空袭-01(s1)); (当时(s1) :overlap 提供-01(s1)); (空袭-01(s1) :before 提供-01(s1)); (提供-01(s1) :after 空袭-01(s1)); (author :full-affirmative s1identity-91(s1)); (document-creation-time :before 身亡-01(s2)); (document-creation-time :before 宣布-01(s3)); (document-creation-time :before 坚持-01(s4)); (author :partial-negative 误以为-00(s4)); (document-creation-time :before 发动-01(s5)); (document-creation-time :before 面临-01(s6)); (document-creation-time :before 身亡-01(s7)); (document-creation-time :before 通过-01(s8)); (空袭-01(s1) :same-event 事发-01(s8)); (document-creation-time :before 致力于-01(s11)); (document-creation-time :before 开火-01(s12)); (document-creation-time :before 卸下-01(s13)); (document-creation-time :before and(s15)); (document-creation-time :before and(s16)); (document-creation-time :before but-91(s17)); (document-creation-time :before and(s18)); (international-organization(s11) :same-entity international-organization(s20)); (document-creation-time :before 报导-01(s21)); (document-creation-time :before and(s22)); (相隔-00(s22) :subset-of 空袭-01(s21)); (document-creation-time :before and(s23)) ... (4 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 遇袭-00 :place local-region; 遇袭-00 :aspect performance; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization ... (23 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 遇袭-00; 遇袭-00 :aspect process; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; 车队 :place local-region; 案 :ARG2 空袭-01; armed-organization :possessor country; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1 ... (5 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: have-cause-91 :aspect state; 工作者 :unit 名; 名; 工作者 :possessor 车队; 身亡-01 :mod 全员; 全员; 袭击-01 :mod 这; 这; 袭击-01 :unit 场; 场; 袭击-01 :ARG1 车队
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 指出-01 :ARG1 饶恕-01; 饶恕-01; 饶恕-01 :ARG1 行为; 饶恕-01 :aspect state; 饶恕-01 :polarity -; and :op3 and; and :op1 表示-01; 国 :possessor 领袖; 国; 国 :mod 各; 各 ... (2 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 行动-01 :aspect process; 行动-01 :ARG1 援助-01; 援助-01 :aspect process; 援助-01 :mod 人道; 宣布-01 :temporal 后; 指出-01 :ARG1 饶恕-00; 饶恕-00; 饶恕-00 :aspect state; 饶恕-00 :polarity -; 饶恕-00 :ARG1 行为; identity-91 :aspect state; and :op3 表示-01; 领袖 :mod 各国 ... (9 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; 立刻; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 空袭-01 :mod 这次; 这次; 以为-01 :ARG0 country; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯; 以为-01 :manner 误; 以为-01 :aspect state ... (1 more)
  you have, the gold does not: but-91; but-91 :op1 and; but-91 :op2 坚持-01; 坚持-01 :aspect performance; 坚持-01 :ARG0 军队; 军队; 军队 :possessor country; 空袭-01 :mod 这; 这; 空袭-01 :unit 次; 次; 以为-01 :aspect performance; 以为-01 :mod 误; 以为-01 :ARG0 军队 ... (7 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "哈马斯"; 予以-01 :ARG0 country; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and; name
  you have, the gold does not: 发动-01 :ARG0 哈马斯; 哈马斯; 予以-01 :ARG0 军队; 军队; 军队 :possessor country; 反击-01 :ARG0 军队; 反击-01 :ARG1 发动-01; 予以-01 :temporal 随即; 随即; 宣战-01 :ARG0 军队; 宣战-01 :ARG1 哈马斯
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 工作-01 :place international-organization; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :temporal 至; 至; 至 :op1 date-entity; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 人员 :possessor international-organization; 提供-01 :aspect performance; 援助-01 :aspect process; 平民 :mod local-region; 工作-01 :aspect activity; 身亡-01 :place 行动-01; 行动-01 :aspect process; 身亡-01 :temporal 截至; 截至; 截至 :op1 date-entity
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and; and :op1 通过-01; 通过-01; 通过-01 :ARG0 法官; 法官; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name; name :op1 "联合国"; name :op2 "国际法院"; 参与-01 :ARG0 法官 ... (97 more)
  you have, the gold does not: empty
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 面临-01 :ARG1 危机; 危机; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :aspect performance; 面临-01 :aspect state; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 发生-01 :ARG0 饥荒; 饥荒; 饥荒 :mod 大; 大
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "联合国"; name
  you have, the gold does not: 观察员 :mod 联合国; 联合国; 营养不良-01 :aspect state; 脱水-01 :aspect performance; 死亡-01 :mod 已经; 已经
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; 创办-01 :ARG1 组织; and :mod 著名; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and :op1 难民; and :op2 灾民; 影响-01 :ARG1 and; 影响-01 :ARG0 and; and; and :op1 灾害; and :op2 冲突; 影响-01 :place 各地; 各地 ... (3 more)
  you have, the gold does not: and :op1 创办-01; person :mod 著名; 创办-01 :ARG1 international-organization; 致力于-01 :aspect habitual; 提供-01 :aspect habitual; 提供-01 :ARG0 international-organization; 援助-01 :aspect process; 援助-01 :mod 食品; and :op1 灾民; 影响-01 :ARG1 灾民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突 ... (4 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and; and :op1 开火-01; 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列" ... (10 more)
  you have, the gold does not: consecutive; consecutive :op1 开火-01; 狙击手 :possessor armed-organization; armed-organization :possessor country; 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; temporal-quantity :quant None; None; consecutive :op2 None; None; None :op1 投诉-01; 投诉-01 :mod 立刻; 立刻 ... (9 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 货船 :place 港口; 港口; 港口 :part 北部; 北部 :part country-region; country-region; country-region :name name; temporal-quantity :quant 一; 一
  you have, the gold does not: 救援-01 :aspect process; 救援-01 :mod 人道主义; 人道主义; 货船 :place port; port; port :part 北部; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant None; None
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 货车 :quant 1; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 运送-01 :aspect activity; 存放-01 :aspect activity; 前往-01 :aspect activity; 车队 :quant 1; 车队 :unit 个; 个
  you have, the gold does not: 前往-01 :aspect performance; 货车 :quant None; None; 运送-01 :aspect performance; 存放-01 :aspect process; 护送-01 :ARG1 货车; 前往-01 :temporal 尔后; 尔后
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and; and :op1 卸下-01; 卸下-01; 卸下-01 :ARG0 车队; 车队; 卸下-01 :ARG1 粮食; 粮食; 卸下-01 :aspect performance; and :op2 离开-01; 离开-01; 离开-01 :ARG0 车队; 离开-01 :ARG1 仓库 ... (59 more)
  you have, the gold does not: empty
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor
  you have, the gold does not: 命中-01 :mod 也; 也; 行驶-01 :aspect performance; 行驶-01 :ARG0 车; distance-quantity :mod 仅有; 仅有
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; consecutive :op2 身亡-01; 工作者 :part 车队
  you have, the gold does not: but-91; but-91 :op1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :goal 汽车; 移动-01 :purpose 逃命-01; 逃命-01 :ARG0 幸存者; 逃命-01 :mod 继续; 继续; but-91 :op2 身亡-01; 工作者 :possessor 车队; 身亡-01 :mod 全员; 全员; 身亡-01 :cause 遭到-01; 遭到-01 :ARG0 车队 ... (2 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 追杀-01 :aspect activity; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中 :op1 过程; 命中-01 :manner 直接; 命中-01 :mode expressive
  you have, the gold does not: 逃离-01 :ARG1 距离; 车 :mod None; None; 车 :quant None; None; 车 :unit 辆; 命中-01 :mod 几乎; 命中-01 :mod 都; 都; 命中-01 :place 过程; 中 :ARG1 过程; 辆; include-91 :ARG1 车; include-91 ... (4 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; country :possessor 军队; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 人员 :quant 1; 武装-01 :aspect performance; 混-03 :aspect state; and :op2 停留-01; 停留-01 :aspect state; 发现-01 :temporal 当时 ... (56 more)
  you have, the gold does not: but-91 :op1 and; and :op1 得到-01; 得到-01 :ARG0 他们; 他们; 称-02 :ARG1 情报; 称-02; 称-02 :aspect performance; 称-02 :ARG0 他们; 称-02 :ARG1 contrast-91; contrast-91 :op1 发现-01; 发现-01 :ARG0 他们; 发现-01 :ARG1 人员; 人员 :quant None; None ... (12 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01; 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 标志 ... (43 more)
  you have, the gold does not: empty
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; organization; organization :name name; name; name :op1 "啤令猫"; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod and; and ... (68 more)
  you have, the gold does not: empty
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :aspect performance; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument ... (6 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :aspect state; 相隔-01 :ARG0 位置; 发生-01 :place 位置; 发生-01; 发生-01 :aspect performance; 发生-01 :ARG0 空袭-01; ordinal-entity :unit 次; 次; 相隔-01 :ARG1 distance-quantity; distance-quantity :unit 米; 米; and :op2 离-02 ... (13 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 道路; 地点 :place 道路; 地点; 遇袭-00 :place 地点; 遇袭-00; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity ... (57 more)
  you have, the gold does not: empty
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91; but-91 :op1 移送-01; 移送-01; 移送-01 :ARG0 organization; organization; organization :name name; name; name :op1 "巴勒斯坦"; name :op2 "红"; name :op3 "新月"; name :op4 "会"; 移送-01 :ARG1 工作者; 工作者; 穿着-00 :ARG0 工作者 ... (43 more)
  you have, the gold does not: empty
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01 :aspect performance; 人员 :mod 外籍; 人员 :quant 6; 人员 :unit 名; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; 葬-00 :ARG0 雇员; 雇员 :mod country; country; country :name name ... (2 more)
  you have, the gold does not: 遗体 :quant 6; 遗体 :unit 名; 遗体 :mod 外籍; 工作-01 :ARG0 遗体; 运回-01 :ARG2 国家; 国家; 国家 :mod 原居; 原居; 运回-01 :temporal date-entity; 葬-00 :ARG1 雇员; 雇员 :mod 巴勒斯坦; 巴勒斯坦
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: person :mod country; 居-02 :mod 原; and :op4 person; include-91 :ARG2 国籍; include-91; include-91 :ARG1 and; and :op1 nationality; and :op2 nationality; nationality; nationality :name name; include-91 :ARG2 person; include-91; include-91 :ARG1 工作者; 工作者 ... (14 more)
  you have, the gold does not: identity-91 :ARG1 person; identity-91; identity-91 :aspect state; identity-91 :ARG2 person; person :mod nationality; person :mod 原; and :op4 have-91; 国籍 :op? and; and :op1 country; and :op2 country; person; country; country :name name
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and; and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 要求-01 :ARG1 调查-01; 涉及-01 :ARG0 事件; 事件; 涉及-01 :aspect state; 要求-01 :aspect performance; and :op2 and; and; and :op1 拒绝-01; 工作者 :possessor 家属 ... (18 more)
  you have, the gold does not: contrast-91; contrast-91 :op1 要求-02; 家属 :possessor 工作者; 要求-02 :ARG2 调查-01; 涉及-01 :aspect performance; 涉及-01 :ARG0 s28sh; 要求-02 :op2 拒绝-01; 家属 :possessor 工作者; 工作者 :mod nationality; name :op1 "美加"; 家属 :ARG1 接受-01; 接受-01 :polarity -; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01 ... (7 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; but-91 :ARG1 计划-01; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :aspect performance ... (52 more)
  you have, the gold does not: but-91 :op1 计划-01; 计划-01 :aspect endeavor; 计划-01 :ARG1 供应-01; 供应-01 :aspect process; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :mod local-region; 计划-01 :temporal 后; 暂停-01 :ARG0 international-organization; 行动-01 :aspect process; 计划-01 :op2 and; and :op1 折返-00; 折返-00; 折返-00 :aspect performance ... (54 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (author :full-negative international-organization(s3)); (author :full-negative 饶恕-01(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)) ... (301 more)
  you have, the gold does not: (document-creation-time :before 空袭-01(s1)); (date-entity(s1) :contained 空袭-01(s1)); (date-entity(s1) :contained 提供-01(s1)); (present-reference :overlap identity-91(s1)); (袭击-01(s2) :overlap 身亡-01(s2)); (袭击-01(s2) :overlap have-cause-91(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s2) :same-entity 车队(s1)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (指出-01(s3) :overlap 饶恕-00(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-negative 饶恕-00(s3)); (author :full-affirmative 震惊-01(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :before 坚持-01(s4)); (坚持-01(s4) :before 承认-01(s4)); (坚持-01(s4) :before 道歉-01(s4)); (document-creation-time :before 发动-01(s5)); (发动-01(s5) :before 爆发-01(s5)); (发动-01(s5) :before 予以-01(s5)); (document-creation-time :before 面临-01(s6)); (面临-01(s6) :overlap 封锁-01(s6)); (截至(s7) :contained 身亡-01(s7)); (document-creation-time :before 身亡-01(s7)) ... (36 more)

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
