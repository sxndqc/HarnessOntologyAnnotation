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

- Format: write exactly one `# ::snt N` graph for each numbered sentence, using the document's own numbering. Each sentence is ONE rooted graph. Never write two or more top-level graphs under one `# ::snt`. If a sentence has several clauses, join them under `and`, `consecutive`, `but-91` or similar, or make one clause a `:cause`, `:purpose` or `:temporal` of the other. Never split a sentence into "15b" and never skip a sentence. The output must be final and clean: no "Note:" lines, no "draft" disclaimers, no fix-it instructions. Write each variable at its first use. Never use a variable you have not defined (one run used `s29k` and never defined it).
- Every concept node needs its own variable. This includes small modifiers, adverbs, units, numbers-as-words, abstract nodes and the top node of each graph: `:mod (s2x4 / 自由)`, `:temporal (s3x16 / 后 :op1 ...)`, `(s7b / but-91 ...)`, `(s2a / and ...)`, `:unit (s3x4 / 美分)`, `:quant (s13x2 / 约 :op1 100)`, `(s1t / temporal-quantity ...)`, `(s16d / distance-quantity ...)`. These are errors: a bare concept such as `:mod 自由`, `(and :op1 ...)` with no variable, `(约 :op1 100)` with no variable, `(have-cause-91 ...)` with no variable, or `:mod (基本 生活所需)` with two words in one node. One run left hundreds of nodes without a variable, and every one of them was lost. Only attribute values stay bare: `-`, numbers, `intensifier`, `1st`, `plural`, `performance`, the strings inside `name`, and `:dayperiod`/`:ord` values only when they are inside their entity.
- Use only the roles in the specification. Invented roles such as `:poss`, `:location`, `:domain`, `:conj`, `:quantity`, `:part-of?`, or `:opN` under an event predicate are errors. Use `:possessor`, `:place` and `:part`/`:part-of`. In the temporal group, never use relations that are not in the spec (`:contains`, `:same-event`).
- Do not put `:modal-strength` inside sentence graphs. Modal strength goes only in the document-level `:modal` group.
- Lexical concepts are the Chinese words as written in the sentence (after segmentation): 年, 天, 小时, 米, 公里, 汽车, 医院, 人, 人们, 以为-01. English words such as year, car or think-01 are wrong. English is used only for abstract concepts (spec 2.1/2.2) and named-entity types.
- Predicates: look up EVERY verb, adjective predicate and event noun with propbank_lookup, and use a sense it lists. Most common verbs have a -01 sense. Use `-00` only when the lookup returns nothing.
  - Senses confirmed by the gold: 设计-01, 授权-01 (ARG0 authorizer, ARG1 the thing authorized, e.g. 发行-01), 认为-01, 想-01 (also for 想办法), 方便-01, 获得-01, 生产-01, 发行-01, 通过-01, 停产-01, 中止-01, 刻有-01 (ARG1 = the thing carved on, ARG2 = what is carved), 头戴-01, 组成-01, 发生-01, 造成-01, 发布-01, 罹难-01, 受伤-01, 留置-01, 失联-01, 倒塌-01, 损毁-01, 停驶-01, 启动-01, 接驳-01, 封闭-01, 影响-01, 贴出-01, 外宿-01, 散落-01, 批评-01, 移除-01, 表示-01, 接受-01, 访问-01, 宣布-01, 捐出-01, 捐-01, 称-02, 质疑-01, 引用-01, 发言-01, 一心-00, 遇袭-00, 相隔-00, 隔-00, 葬-00, 穿着-00, 运-02, 运回-01, 移送-01, 不治身亡-01, 营养不良-01, 致力于-01, 作为-02 (ARG0 the thing, ARG1 what it serves as), 混-03, 居-02 (ARG0 resident, ARG1 place), 来自-01 (ARG0 person, ARG1 origin), 简称-01 (ARG1 full name, ARG2 abbreviation), 用于-01 / 用以-01, 位于-01 (ARG0 the thing, ARG1 the place), 长达-01 (ARG0 thing, ARG1 length), 离-02 (ARG0 thing, ARG1 reference point, ARG2 distance), 予以-01 (ARG1 the action, e.g. 反击-01), 获-01, 得到-01, 发动-01 (ARG1 the attack event), 存活-01, 移动-01, 逃跑-01, 命中-01, 武装-01, 灭绝-01, 需-01, 安全-01.
  - 要求: use 要求-02 when someone is asked to do something (ARG0 asker, ARG1 the person asked, ARG2 the requested action). Example: "要求 以色列 保证 …" is `(要求-02 :ARG0 法官 :ARG1 以色列 :ARG2 (保证-01 …))`. Use 要求-01 for asking for a thing.
  - Keep the word as segmented: 刻有-01, not 刻-01; 头戴-01, not 戴-01; 致力于-01, not 致力-01; 不治身亡-01 as one word.
  - Light verb 进行 ("进行 封锁/分析/空袭") is dropped: annotate the event noun itself (封锁-01, 分析-01). 予以 and 发动 are kept as predicates, with the event as their ARG1.
- Event nouns get predicate senses when they denote actions (援助-01, 救援-01, 行动-01, 空袭-01, 发言-01, 工作-01). Nominalized events also get `:aspect` and modal triples. A modifying event noun with no time of its own (救援 物资, 援助 粮) gets `:aspect process`.
- A section header line that is a lone noun ("争议 ：") is just `(s8a / 争议)`, with no sense and no aspect.
- Generic noun plus content ("空袭 事件", "X 的 行为", "这次 空袭 是 … 意外"): keep the generic noun and link the content by identity-91: `(事件 :ARG1-of (identity-91 :ARG2 (空袭-01)))`, `(行为 :ARG1-of (identity-91 :ARG2 (and :op1 作为-02 :op2 袭击-01)))`. Apposition works the same way. "人道主义 组织 世界 中央 厨房" is `(international-organization :name … :ARG1-of (identity-91 :ARG2 (组织 :mod 人道主义)))`.
- Do not resolve anaphoric nouns to names: 该 组织 is `(组织 :mod (该))`, 该 团体 is `(团体 :mod (该))`, 以方/以军 is `(军队 …)`. Link them by coref instead.
- Adjective and stative predicates: prefer the adjective as its own predicate with its PropBank sense: 少-01 (ARG1 the thing that is few), 有限-01 (ARG0), 薄-01 (ARG0), 别具一格-01, 离谱-01 (ARG0), 不同. Use `have-mod-91` only when no sense exists. Degree words 很/非常/最为/太 become `:degree intensifier` on the adjective, e.g. `(罕见 :degree intensifier)`, `(离谱-01 :ARG0 金额 :degree intensifier)`.
- Copula 是/为/是指:
  - With a nominal predicate it is `identity-91` (ARG1 subject, ARG2 predicate noun), never `be-01` or 指-01.
  - "X 是 为了 Y" is `(identity-91 :ARG1 X :purpose Y)`.
  - A 是…的 cleft with a full verb inside ("X 是 由 Y 设计 …… 生产 的 一种 金币") is rooted in the verb, not in identity-91: `(设计-01 :ARG0 Y :ARG1 X)`. The other relative-clause verbs hang on X (`:ARG0-of 获得-01`, `:ARG1-of 生产-01`).
  - A negated 不是 X 而是 Y puts the negation on the inner event. "加沙 不 是 正 面临 大饥荒 的 危机，而是 正在 发生 大饥荒" is `(and-but :op1 (面临-01 :ARG0 加沙 :ARG1 危机 …) :op2 (发生-01 …))`, with full-negative on 面临-01.
- Subsets with 其中 / 中: use include-91 (ARG1 subset, ARG2 superset).
  - "31 人 死亡，其中 27 人 为 儿童" is `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童)))))`.
  - "遇难者 中 1 人 为 X，1 人 来自 Y …" is rooted in `(include-91 :ARG1 (and :op1 (person :quant 1 …) :op2 …) :ARG2 (遇难者))`.
  - "X 等 缘故" is `(缘故 :ARG2-of (include-91 :ARG1 X))`.
  - A relative clause inside these stays a predicate: 来自-01, 居-02, `have-91 :ARG2 (国籍)`.
- Embedded yes/no questions (是否): "调查 事件 是否 涉及 X" is `(调查-01 :ARG1 (truth-value :polarity-of (涉及-01 …)))`. Do not use `:polarity umr-unknown`.
- Sources and aliases:
  - "根据/据 X (的 说法)" is `:ARG1-of (have-source-91 :ARG2 X)` on the reported event, or the reporting verb (报告-01) when one exists.
  - "（简称 UNRWA）" is `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - A parenthetical English gloss is `:ARG1-of (identity-91 :ARG2 (deconflicted-zone))`, written lowercase with hyphens. Do not add it to the name.
- Existential/possessive 有:
  - "处所 有 X" is `exist-91` (ARG1 the location, ARG2 the theme), or `有-03` with `:place` for the location: "周围 有 花环" is `(有-03 :ARG1 硬币 :ARG2 花环 :place (周围))`.
  - "X 有/存在/具有 Y" for ownership or parts is `have-91` (ARG1 possessor, ARG2 possessum). "确保 A 和 B 有 区别" is `exist-91 :ARG1 (and A B) :ARG2 区别`.
- Parts of an object as the location of a description: "硬币 正面 刻有 X" is `(刻有-01 :ARG1 硬币 :ARG2 X :place (正面))`. "背面 的 中间 是 Y" is `(identity-91 :ARG1 硬币 :ARG2 Y :place (背面 :part (中间)))`.
- Region phrases: the gold chains them with `:part` from the smaller place outward.
  - "加沙 南部 的 医院" is `(医院 :part (南部 :part (local-region "加沙")))`.
  - "加沙 地带 中部 城市 代尔拜莱赫" is `(city "代尔拜莱赫" :part (中部 :part (local-region "加沙" "地带")))`.
  - Do not put 南部 inside the name.
- Relative clauses with 位于/用以/用于 stay predicates on the noun: `(仓库 :ARG0-of (位于-01 :ARG1 city) :ARG0-of (用以-01 :ARG1 (存放-01 …)))`. Do not write have-place-91 or :purpose for them. "由 3 辆 汽车 组成 的 车队" is `(车队 :ARG0-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))`.
- 工作 人员 is `(人员 :ARG0-of (工作-01))`, not `:mod 工作`. 武装 成员/人员 is `:mod (武装-01)`. "哈马斯 成员" is `(成员 :ARG1-of (have-org-role-92 :ARG2 哈马斯))`. "厨师 和 餐馆 老板 X" is `(person :name X :ARG1-of (have-role-91 :ARG3 (and :op1 厨师 :op2 (老板 :possessor 餐馆))))`.
- Numbers with classifiers or units:
  - Put them straight on the noun: `(金币 :quant 3 :unit (美元))`, `(人 :quant 17)`, `(工作者 :quant 7 :unit (名))`. Do not wrap them in person. A number written as a Chinese word stays a node: 两天 is `:quant (两) :unit (天)`, 一 小时 is `:quant (一)`.
  - Use distance-quantity, temporal-quantity and seismic-quantity only for real measures (15.5 千米, magnitude 7.2 级 as `(seismic-quantity :quant 7.2 :unit (级))`), with the Chinese unit word.
  - Write 约 N as `(sNx / 约 :op1 N)`.
  - Keep demonstrative + classifier as two nodes: 这种 is `:mod (这) :unit (种)`. Likewise 该次 is `:mod (该) :unit (次)`, and 多种 is `:quant (多) :unit (种)`.
  - "X 等 28 位 议员" is `(议员 :quant 28 :example (person :name X))`.
  - Ordinals carry their classifier: 第一 辆 汽车 is `(汽车 :ord (ordinal-entity :value 1 :unit (辆)))`, and 第三次 袭击 is `(袭击-01 :ord (ordinal-entity :value 3 :unit (次)))`. "3 次 空袭" is `(空袭-01 :frequency 3 :unit (次))`.
  - Distances between places are predicates: "离 X 约 900 米" is `(离-02 :ARG0 车 :ARG1 X :ARG2 (distance-quantity …))`, and "距离 长达 2.43 公里" is `(长达-01 :ARG0 距离 :ARG1 (distance-quantity …))`.
  - "X 被 击毁 的 位置" is `(位置 :place-of (击毁-01 :ARG1 X))`.
- Relative time words become a node with `:op1`, attached by `:temporal`:
  - "X 后" is `:temporal (后 :op1 X)`.
  - "X 时" is `(时 :op1 X)`.
  - "X 期间" is `(期间 :op1 X)`.
  - "截至/至 date" is `(截至 :op1 date-entity)`, using the word as written (至 stays 至).
  - "两年后" is `(后 :op1 (两年))`. 此后 is `(后 :op1 (此))`.
  - "事发 前 3 天" is `(temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - Do not resolve relative times to computed dates (次年 stays 次年).
  - Keep adverbs as `:mod`/`:temporal` nodes on the EVENT they modify: 立刻 (on the verb, not on its object), 已, 又, 就, 均, 原本, 最终, 全员, 一致, 只能, 只好, 再也, 随后, 此后, 后续, 一度, 全面, 特别, 清楚 (`:manner`).
- Discourse connectives:
  - 但/但是/还是/虽然…但 (adversative) is `but-91` or `contrast-91`, and its children are ALWAYS `:op1` (first clause) and `:op2` (the 但 clause), never `:ARG1`/`:ARG2`. This includes 即使…还是. Do not give the connective node an `:aspect`.
  - 而/则 contrast between two parallel clauses is `contrast-91` with `:op1`/`:op2`. 而是 (after 不是) is `and-but`.
  - 并/并且/及/和/以及 between clauses is `and`.
  - Clear temporal succession (然后, 随即, 随后, 次年, 尔后, 在 X 后 Y 首先 …) between clauses is `consecutive`, with the events in order.
  - 因/由于/因为 X is `:cause X` (or `:reason`) on the main event. Do not use `consecutive` for this.
    - "Y 受 X 影响 而 封闭" is `(封闭-01 :ARG1 Y :cause (影响-01 :ARG0 X))`.
    - "因 X，A，后续 B" is `(and :op1 A :op2 B :cause X)`.
    - "因为 营养 不良 或 脱水 而 死亡" is `(死亡-01 :ARG0 (or :op1 营养不良-01 :op2 脱水-01) …)`.
  - "移动 到 车 上 逃跑" / "继续 逃命": the second verb is the `:purpose` of the first.
  - A clause that spells out a general statement ("情况 截然 不同 ，特别 是 …", "想 了 多种 办法 ，不但…而且…") attaches as `:example` or as an identity-91 under the general node. It is not a sister `:opN`.
  - Light causal verbs such as 致使 ("X 致使 Y") are `(have-cause-91 :ARG1 Y :ARG2 X)`.
- Named entities:
  - Put the name in `name`, one `:opN` per segmented token, punctuation tokens included ("何塞" "·" "安德烈斯", "以色列" "—" "哈马斯" "战争"). A token that is a single word of the text stays ONE op: "傅崐萁", "张维倩", "徐榛蔚", "王如意", "张启楷", "柯文哲", "中横公路", "苏花公路". Never split a Chinese personal name into surname + given name.
  - Do not include generic words that are separate concepts (行为, 案, 事件, 车队, 遇袭). Do not include an abbreviation in parentheses in the name; it goes in 简称-01 or identity-91.
  - Type choices from the gold:
    - 世界中央厨房 / 联合国 bodies: `international-organization`.
    - 以色列国防军: `(armed-organization :name "国防军")` linked to `(country "以色列")`.
    - 哈马斯: `armed-organization`.
    - 加沙/加沙地带: `local-region`.
    - 国会/联邦国会/中央气象署: `government-organization`.
    - 美国铸币局: `(government-organization :name "铸币局" :possessor (country "美国"))`.
    - 以军: `(军队)` linked to `(country "以色列")`.
    - 台铁北回线: `railway-line`.
    - Named highways: `road`.
    - 国民党 / 民主进步党: `political-party`.
    - A named earthquake ("恒春 地震"): `earthquake`.
    - A named operation: `event` with all words in the name.
    - A named war: `war`.
    - A named hospital: `facility` with 医院 in the name.
    - 英国皇家海军陆战队: `armed-organization`.
    - Nationality modifiers (澳大利亚 籍, 美国 和 加拿大 国籍): `nationality`.
    - A named person is `person` (or `individual-person`) with `:name`.
  - A chain of administrative place names written together can be one named node with all tokens: 台湾 花莲 县 is `(county :name (name :op1 "台湾" :op2 "花莲" :op3 "县"))`.
- Titles and roles:
  - "机构 + 职位 + 人名": `(person :name … :ARG1-of (have-org-role-92 :ARG2 机构 :ARG3 职位))`.
  - An unnamed official: `(法官 :ARG3-of (have-org-role-92 :ARG2 机构))`.
  - Kinship ("与 妻子 X"): put it inside the same graph on X: `:ARG1-of (have-rel-role-92 :ARG2 <spouse> :ARG4 (妻子))`.
- Pronouns are `person` with refer attributes: 我们 is `(person :refer-person 1st :refer-number plural)`, 咱…大家 is `:refer-person incl`.
- Quoted or reported speech:
  - The content is the ARG1 of the speech verb (称-02, 表示-01, 指出-01, 写道-01), inside the same graph.
  - "裁决 中 写道" makes the document the source: `(写道-01 :ARG1 … :ARG2 (裁决-01))`.
  - Annotate the quoted clauses fully: negation, imperative `:mode` for 要/应 exhortations, conditionals with `have-condition-91`, causes with `have-cause-91`, and 都是 X as identity-91.
  - Don't collapse quoted clauses into noun nodes.
- Aspect choices from the gold:
  - performance: completed past events.
  - state: descriptions such as 刻有, 有, 位于, identity-91, 面临, and adjective predicates.
  - activity: ongoing 正在/正 events, and events framed by 时 (地震 发生 时, 接受 访问 时).
  - habitual: general or repeated practice and generic statements.
  - endeavor: an incomplete or interrupted attempt (计划 to do X, 逃命, a journey cut short).
  - process: event nouns used as modifiers.
- Document-level temporal:
  - Use `(document-creation-time :before E)` for the main past event of each sentence.
  - Relate the other events of the sentence to the main event: `(Main :after Sub)` means Sub is after Main, and `(Main :before Sub)` means Sub is before Main. Use `(时-node :overlap E)` or `(期间-node :contained E)` for events placed by 时 or 期间. A date or time expression contains its event: `(date :contained E)`.
  - Never use `root` as a temporal parent.
  - Don't dump events under `past-reference`. Use `present-reference :overlap` only for current states (coin designs, existing versions, a person's origin 来自).
  - Every event needs a temporal parent, including subordinate ones. Only use variables that exist in your graphs, and use event variables, not entity variables.
- Document-level modal:
  - Write `(root :modal author)` once.
  - Give EVERY event node (main, subordinate, relative-clause, nominalized, and events inside quotes) a triple, normally `(author :full-affirmative E)`.
  - Negated events (不, 没有, 不可, polarity -) get `(author :full-negative E)`. Hedged events (难得 = rarely) get partial-negative.
  - Only events take modal triples: no persons, no dates, no connective nodes.
  - Don't invent triples like `(X :quote Y)` in the modal group.
- Coreference: keep it minimal. The gold links only a few clear pairs: 3 in a 10-sentence document, none in a 13-sentence one, 8 in a 29-sentence one. Don't chain a recurring entity or event (the organization's name, "the attack") through every sentence, and don't link every mention of 地震 or of a person. Good candidates are an anaphoric noun and its antecedent (该 组织 → the named organization, 事发 → the attack, 此 → the war), and a part event `:subset-of` the whole event (第二次 空袭 `:subset-of` 这次 空袭). Link from the earlier mention to the later, and write each pair once, in the coref group only.

The practice material is given to you in 2 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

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
(s1d / 设计-01
    :ARG0 (s1p / person
        :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
        :ARG1-of (s1h / have-org-role-92
            :ARG2 (s1o / government-organization
                :name (s1on / name :op1 "铸币局")
                :possessor (s1c2 / country :name (s1cn / name :op1 "美国")))
            :ARG3 (s1j / 雕刻师 :mod (s1sh / 首席))
            :aspect state))
    :ARG1 (s1c / 金币
        :quant 3
        :unit (s1u / 美元)
        :ARG1-of (s1i / identity-91 :ARG2 (s1g / three-dollar-piece) :aspect state)
        :ARG0-of (s1g2 / 获得-01
            :ARG1 (s1a / 授权-01 :ARG1 s1c :aspect performance)
            :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1pr / 生产-01
            :temporal (s1q / 期间 :op1 (s1ir / date-interval
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889)))
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2t / 头像
            :mod (s2nv / 女神
                :mod (s2zy / 自由)
                :ARG0-of (s2tw / 头戴-01
                    :ARG1 (s2tf / 头饰
                        :mod (s2gz / 公主
                            :mod (s2yz / 原住民
                                :mod (s2my / 美洲))))
                    :aspect state)))
        :place (s2f / 正面)
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2c
        :ARG2 (s2jm / and :op1 (s2mz / 面值) :op2 (s2nf / 年份))
        :place (s2b / 背面 :part (s2zj / 中间))
        :aspect state)
    :op3 (s2h / 有-03
        :ARG1 s2c
        :ARG2 (s2hw / 花环
            :ARG0-of (s2zu / 组成-01
                :ARG1 (s2l / and :op1 (s2y / 玉米) :op2 (s2xm / 小麦) :op3 (s2mh / 棉花) :op4 (s2yc / 烟草))
                :aspect state))
        :place (s2zw / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3gn / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3y / 银质)
            :quant 3
            :unit (s3u / 美分))
        :purpose (s3p / 需要-01
            :ARG0 (s3r / 人们)
            :ARG1 (s3sy / 使用-01
                :ARG0 s3r
                :ARG1 (s3fb / 分币
                    :mod (s3tn / 铜质)
                    :ARG0-of (s3bd / 不得人心-01 :degree intensifier :aspect state))
                :aspect activity)
            :mod (s3zai / 再)
            :temporal (s3jh / 今后)
            :temporal (s3sh / 时
                :op1 (s3gm / 购买-01
                    :ARG0 s3r
                    :ARG1 (s3yp / 邮票 :quant 3 :unit (s3u2 / 美分))
                    :aspect activity))
            :polarity -
            :aspect state)
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization :name (s4gn / name :op1 "国会"))
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4fa / 发行-01
                :ARG1 (s4j / 金币 :quant 3 :unit (s4u / 美元))
                :aspect performance)
            :aspect performance))
    :temporal (s4h / 后 :op1 (s4y / 两年))
    :mod (s4yo / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5src / 来源 :mod (s5bf / 部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5c / 金币 :mod (s5z / 这) :unit (s5zz / 种))
        :purpose (s5f / 方便-01
            :ARG0 s5c
            :ARG1 (s5r2 / 人们)
            :ARG2 (s5b / 购买-01
                :ARG0 s5r2
                :ARG1 (s5yp / 邮票)
                :mod (s5dl / 大量)
                :aspect activity)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6t / 想-01
    :ARG0 (s6p / person :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6b / 办法
        :quant (s6duo / 多)
        :unit (s6z / 种)
        :example (s6ex / and
            :op1 (s6cy / 采用-01
                :ARG0 s6p
                :ARG1 (s6pi / 坯饼
                    :ARG0-of (s6bo / 薄-01 :degree intensifier :aspect state))
                :aspect performance)
            :op2 (s6sj / 设计-01
                :ARG0 s6p
                :ARG1 (s6tu / 图案
                    :ARG0-of (s6bjy / 别具一格-01 :mod (s6ye / 也) :aspect state))
                :aspect performance)))
    :purpose (s6qs / 确保-01
        :ARG1 (s6ex2 / exist-91
            :ARG1 (s6and / and
                :op1 (s6nb / 新币)
                :op2 (s6c2 / 金币 :quant 2.5 :unit (s6u2 / 美元)))
            :ARG2 (s6qb / 区别
                :ARG0-of (s6xz / 显著-01 :aspect state))
            :aspect state)
        :aspect activity)
    :temporal (s6si / 时
        :op1 (s6sj0 / 设计-01
            :ARG0 s6p
            :ARG1 s6nb
            :aspect activity))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :op1 (s7ch / 出产-01
        :ARG1 (s7g / 金币
            :quant (s7mt / more-than :op1 100000)
            :unit (s7m / 枚))
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7tp / 投产-01
                    :ARG1 (s7c / 金币)
                    :aspect performance)))
        :mod (s7jj / 就)
        :aspect performance)
    :op2 (s7yx / 有限-01
        :ARG0 (s7cd / 程度
            :topic (s7lt / 流通-01
                :ARG0 s7c
                :aspect state))
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :op1 (s8ac / and
        :op1 (s8jsh / 接受-01
            :ARG0 (s8dq / 地区
                :mod (s8bf / 部分)
                :part (s8xa / 西岸
                    :part (s8cou / country :name (s8cn / name :op1 "美国"))))
            :ARG1 (s8zp / 纸币)
            :polarity -
            :aspect state)
        :op2 (s8use / 使用-01
            :ARG0 s8dq
            :ARG1 (s8and / and :op1 (s8jb / 金币) :op2 (s8yb / 银币))
            :mod (s8zn / 只能)
            :aspect activity))
    :op2 (s8tc / 截然不同-01
        :ARG0 (s8q / 情况 :mod (s8ee / 东部))
        :example (s8ex / and
            :op1 (s8hd / 难得-01
                :ARG0 (s8jj / 见-01
                    :ARG1 (s8kk / 金币 :quant 3 :unit (s8mm / 美元))
                    :mod (s8jb2 / 基本上)
                    :place (s8jy / 交易-01
                        :ARG1 (s8sp / 商品)
                        :place s8ee
                        :aspect state)
                    :temporal (s8hh / 后
                        :op1 (s8jin / 陷入-01
                            :ARG0 (s8jing / 经济)
                            :ARG1 (s8dd / 动荡)
                            :cause (s8bao / 爆发-01 :ARG1 (s8nei / 内战))
                            :aspect performance))
                    :aspect state)
                :aspect state)
            :op2 (s8cy / 出现-01
                :ARG1 (s8ll / 流通-01
                    :ARG0 s8kk
                    :mod (s8dfw / 大范围)
                    :aspect state)
                :mod (s8zai / 再也)
                :polarity -
                :temporal (s8ci / 后 :op1 (s8ch / 此))
                :aspect performance)))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9t / 停产-01
        :ARG0 (s9g / 金币 :quant 3 :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9gg / government-organization :name (s9gn / name :op1 "国会"))
        :ARG1 (s9a / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9g
                :aspect endeavor)
            :aspect performance)
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :op1 (s10a / and
        :op1 (s10e / 存在-01
            :ARG0 (s10hd / 硬币 :mod (s10z / 这) :unit (s10zz / 种))
            :ARG1 (s10vers / 版本 :quant (s10duo / 多) :unit (s10zh / 种) :mod (s10nf / 年份))
            :aspect state)
        :op2 (s10in / include-91
            :ARG1 (s10sub / 版本 :quant (s10xd / 许多))
            :ARG2 s10vers
            :ARG3 (s10sh / 少-01
                :ARG1 (s10mc / 铸造量 :possessor s10sub)
                :mod (s10du / 都)
                :degree intensifier
                :aspect state)
            :aspect state))
    :op2 (s10ca / and
        :op1 (s10id / identity-91
            :ARG1 (s10pin / 品种
                :ARG0-of (s10rh / 罕见-01 :degree intensifier :aspect state))
            :ARG2 (s10ver / 版
                :mod (s10nm / 1870-S)
                :ARG1-of (s10dz / 打造-01
                    :ARG0 (s10mint / government-organization
                        :name (s10mn / name :op1 "铸币局")
                        :possessor (s10sf / city :name (s10sfn / name :op1 "旧金山")))
                    :temporal (s10y70 / date-entity :year 1870)
                    :aspect performance))
            :mod (s10hu / 还是)
            :aspect state)
        :op2 (s10qr / 确认-01
            :ARG1 (s10cz / 存在-01
                :ARG1 (s10y2 / 硬币 :quant (s10yi / 一) :unit (s10mei / 枚) :mod (s10j / 仅))
                :aspect state)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1g2 :before s1d)
               (s1g2 :overlap s1a)
               (s1g2 :after s1pr)
               (s1dt :contained s1g2)
               (s1q :contained s1pr)
               (present-reference :overlap s1h)
               (present-reference :overlap s1i)
               (present-reference :overlap s2k)
               (present-reference :overlap s2tw)
               (present-reference :overlap s2i)
               (present-reference :overlap s2h)
               (present-reference :overlap s2zu)
               (document-creation-time :before s3a)
               (s3a :after s3f)
               (s3d :contained s3a)
               (future-reference :overlap s3jh)
               (s3jh :contained s3p)
               (s3jh :contained s3gm)
               (s3jh :contained s3sy)
               (s3sh :overlap s3p)
               (present-reference :overlap s3bd)
               (s3d :after s4t)
               (s3d :depends-on s4h)
               (s4t :overlap s4a)
               (s4a :after s4fa)
               (present-reference :overlap s5r)
               (present-reference :overlap s5i)
               (future-reference :overlap s5f)
               (future-reference :overlap s5b)
               (document-creation-time :before s6t)
               (s6t :overlap s6sj0)
               (document-creation-time :before s6cy)
               (document-creation-time :before s6sj)
               (s6t :after s6qs)
               (present-reference :overlap s6ex2)
               (present-reference :overlap s6bo)
               (present-reference :overlap s6bjy)
               (present-reference :overlap s6xz)
               (document-creation-time :before s7ch)
               (s7ch :before s7tp)
               (s7y :contained s7ch)
               (present-reference :overlap s7yx)
               (present-reference :overlap s7lt)
               (present-reference :overlap s8jsh)
               (present-reference :overlap s8use)
               (present-reference :overlap s8tc)
               (document-creation-time :before s8bao)
               (s8bao :after s8jin)
               (present-reference :overlap s8jj)
               (present-reference :overlap s8hd)
               (present-reference :overlap s8jy)
               (s8jin :after s8cy)
               (present-reference :overlap s8ll)
               (document-creation-time :before s9t)
               (s9d :contained s9t)
               (s9d :depends-on s9y)
               (s9y :contained s9z)
               (s9t :after s9z)
               (s9z :overlap s9a)
               (s9a :overlap s9f)
               (document-creation-time :before s10dz)
               (s10y70 :contained s10dz)
               (present-reference :overlap s10e)
               (present-reference :overlap s10in)
               (present-reference :overlap s10sh)
               (present-reference :overlap s10id)
               (present-reference :overlap s10rh)
               (present-reference :overlap s10qr)
               (present-reference :overlap s10cz))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g2)
            (author :full-affirmative s1a)
            (author :full-affirmative s1pr)
            (author :full-affirmative s1h)
            (author :full-affirmative s1i)
            (author :full-affirmative s2k)
            (author :full-affirmative s2tw)
            (author :full-affirmative s2i)
            (author :full-affirmative s2h)
            (author :full-affirmative s2zu)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3p)
            (author :full-affirmative s3sy)
            (author :full-affirmative s3gm)
            (author :full-affirmative s3bd)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4fa)
            (author :full-affirmative s5r)
            (author :full-affirmative s5i)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6t)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6sj)
            (author :full-affirmative s6sj0)
            (author :full-affirmative s6bo)
            (author :full-affirmative s6bjy)
            (author :full-affirmative s6qs)
            (author :full-affirmative s6ex2)
            (author :full-affirmative s6xz)
            (author :full-affirmative s7ch)
            (author :full-affirmative s7tp)
            (author :full-affirmative s7yx)
            (author :full-affirmative s7lt)
            (author :full-negative s8jsh)
            (author :full-affirmative s8use)
            (author :full-affirmative s8tc)
            (author :full-affirmative s8bao)
            (author :full-affirmative s8jin)
            (author :partial-negative s8hd)
            (author :partial-negative s8jj)
            (author :full-affirmative s8jy)
            (author :full-negative s8cy)
            (author :full-negative s8ll)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9a)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10in)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10id)
            (author :full-affirmative s10rh)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10qr)
            (author :full-affirmative s10cz))
    :coref ((s1p :same-entity s6p)
            (s4j :same-entity s5c)
            (s1c :same-entity s10hd)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1d / 设计-01
    :ARG0 (s1p / person
        :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
        :ARG1-of (s1r / have-org-role-92
            :ARG2 (s1o / government-organization
                :name (s1on / name :op1 "铸币局")
                :possessor (s1c / country
                    :name (s1cn / name :op1 "美国")))
            :ARG3 (s1j / 雕刻师
                :mod (s1x / 首席))))
    :ARG1 (s1m / 金币
        :quant 3
        :unit (s1u / 美元)
        :ARG1-of (s1id / identity-91
            :ARG2 (s1g / three-dollar-piece))
        :ARG0-of (s1h / 获得-01
            :ARG1 (s1a / 授权-01
                :aspect performance)
            :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1pr / 生产-01
            :temporal (s1per / 期间
                :op1 (s1di / date-interval
                    :op1 (s1d1 / date-entity :year 1854)
                    :op2 (s1d2 / date-entity :year 1889)))
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2c / 刻有-01
        :ARG1 (s2coin / 硬币)
        :ARG2 (s2h / 头像
            :mod (s2g / 女神
                :mod (s2f / 自由)
                :ARG0-of (s2hd / 头戴-01
                    :ARG1 (s2t / 头饰
                        :possessor (s2p / 公主
                            :mod (s2y / 原住民
                                :mod (s2am / 美洲))))
                    :aspect state)))
        :place (s2z / 正面)
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2coin
        :ARG2 (s2mv / and :op1 (s2mz / 面值) :op2 (s2nj / 年份))
        :place (s2b / 背面
            :part (s2m / 中间))
        :aspect state)
    :op3 (s2e / 有-03
        :ARG1 s2coin
        :ARG2 (s2hw / 花环
            :ARG0-of (s2zc / 组成-01
                :ARG1 (s2and2 / and
                    :op1 (s2yms / 玉米)
                    :op2 (s2xm / 小麦)
                    :op3 (s2mh / 棉花)
                    :op4 (s2yc / 烟草))
                :aspect state))
        :place (s2zw / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3gn / name :op1 "国会")
        :mod (s3l / 联邦))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3y / 银质)
            :quant 3
            :unit (s3u / 美分))
        :purpose (s3n / 需要-01
            :polarity -
            :ARG0 (s3p / 人们)
            :ARG1 (s3sy / 使用-01
                :ARG0 s3p
                :ARG1 (s3fb / 分币
                    :mod (s3tz / 铜质)
                    :ARG0-of (s3bd / 不得人心-01
                        :degree intensifier
                        :aspect state)))
            :mod (s3zai / 再)
            :temporal (s3jh / 今后)
            :temporal (s3shi / 时
                :op1 (s3gm / 购买-01
                    :ARG0 s3p
                    :ARG1 (s3sp / 邮票
                        :quant 3
                        :unit (s3u2 / 美分))
                    :aspect activity))
            :aspect state)
        :aspect performance)
    :temporal (s3dt / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4gn / name :op1 "国会"))
    :ARG1 (s4fa / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4f / 发行-01
                :ARG1 (s4j / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect performance)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4l / 两年))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5l / 来源
        :quant (s5bf / 部分))
    :ARG1 (s5i / identity-91
        :ARG1 (s5jin / 金币
            :mod (s5z / 这)
            :unit (s5zz / 种))
        :purpose (s5fb / 方便-01
            :ARG1 (s5p / 人们)
            :ARG2 (s5gm / 购买-01
                :ARG0 s5p
                :ARG1 (s5yp / 邮票)
                :mod (s5dl / 大量)
                :aspect activity)
            :aspect activity)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6t / 想-01
    :ARG0 (s6p / person
        :name (s6n / name :op1 "朗埃克"))
    :temporal (s6shi / 时
        :op1 (s6d / 设计-01
            :ARG0 s6p
            :ARG1 (s6jin / 金币)
            :aspect activity))
    :ARG1 (s6b / 办法
        :quant (s6duo / 多)
        :unit (s6zhong / 种)
        :purpose (s6qb / 确保-01
            :ARG0 s6b
            :ARG1 (s6ex / exist-91
                :ARG1 (s6and / and
                    :op1 (s6xb / 新币)
                    :op2 (s6jin2 / 金币
                        :quant 2.5
                        :unit (s6u2 / 美元)))
                :ARG2 (s6qy / 区别
                    :mod (s6xz / 显著))
                :aspect state)
            :aspect endeavor)
        :example (s6add / additive
            :op1 (s6bo / 薄-01
                :ARG0 (s6pi / 坯饼
                    :ARG1-of (s6cy / 采用-01
                        :aspect performance))
                :mod (s6geng / 更)
                :aspect state)
            :op2 (s6bd / 别具一格-01
                :ARG0 (s6tu / 图案
                    :ARG1-of (s6sj / 设计-01
                        :ARG0 s6p
                        :aspect performance))
                :mod (s6ye / 也)
                :aspect state)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :op1 (s7c / 出产-01
        :ARG1 (s7mei / 枚
            :quant (s7m / more-than
                :op1 100000))
        :temporal (s7nian / 年
            :ord (s7o / ordinal-entity
                :value 1
                :unit (s7nu / 年))
            :temporal (s7h / 后
                :op1 (s7tc / 投产-01
                    :ARG1 (s7jin / 金币)
                    :aspect performance)))
        :mod (s7jiu / 就)
        :aspect performance)
    :op2 (s7yx / 有限-01
        :ARG0 (s7cd / 程度
            :mod (s7lt / 流通-01
                :ARG0 s7jin
                :aspect process))
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :op1 (s8and1 / and
        :op1 (s8jsh / 接受-01
            :polarity -
            :ARG0 (s8di / 地区
                :quant (s8bfr / 部分)
                :part (s8xa / 西岸
                    :part (s8us / country
                        :name (s8usn / name :op1 "美国"))))
            :ARG1 (s8zh / 纸币)
            :aspect habitual)
        :op2 (s8sy / 使用-01
            :ARG0 s8di
            :ARG1 (s8and2 / and
                :op1 (s8jb / 金币)
                :op2 (s8yb / 银币))
            :mod (s8zn / 只能)
            :aspect habitual))
    :op2 (s8bt / 不同-01
        :ARG1 (s8qk / 情况
            :mod (s8dong / 东部))
        :degree intensifier
        :example (s8ex / and
            :op1 (s8nd / 难得-01
                :ARG0 (s8jn / 金币
                    :quant 3
                    :unit (s8mu / 美元))
                :mod (s8ji / 基本上)
                :temporal (s8hou / 后
                    :op1 (s8ly / 陷入-01
                        :ARG0 (s8jj / 经济)
                        :ARG1 (s8dl / 动荡-01
                            :ARG0 s8jj)
                        :cause (s8bf2 / 爆发-01
                            :ARG1 (s8nz / 内战))
                        :aspect performance))
                :place (s8zhong / 中
                    :part (s8jy / 交易-01
                        :ARG1 (s8sp / 商品)
                        :place s8dong))
                :aspect state)
            :op2 (s8cx / 出现-01
                :polarity -
                :ARG1 (s8lt / 流通-01
                    :mod (s8dfw / 大范围))
                :temporal (s8ci / 后
                    :op1 (s8ct / 此))
                :mod (s8zai / 再也)
                :aspect performance))
        :aspect state))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9t / 停产-01
        :ARG0 (s9j / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9y / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "国会"))
        :ARG1 (s9q / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9j
                :aspect performance)
            :aspect performance)
        :temporal (s9cn / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :op1 (s10and / and
        :op1 (s10cz / 存在-01
            :ARG0 (s10co / 硬币
                :mod (s10zh / 这)
                :unit (s10zz / 种))
            :ARG1 (s10ver / 版本
                :mod (s10nf / 年份)
                :quant (s10duo / 多)
                :unit (s10z2 / 种))
            :aspect state)
        :op2 (s10inc / include-91
            :ARG1 (s10sub / 版本
                :quant (s10xu / 许多))
            :ARG2 s10ver)
        :op3 (s10sh / 少-01
            :ARG1 (s10zj / 铸造量
                :possessor s10sub)
            :mod (s10dou / 都)
            :degree intensifier
            :aspect state))
    :op2 (s10id / identity-91
        :ARG1 (s10pz / 品种
            :ARG0-of (s10rz / 罕见-01
                :degree intensifier
                :mod (s10huan / 还是)
                :aspect state))
        :ARG2 (s10ver2 / 版本
            :name (s10nm / name :op1 "1870-S")
            :ARG1-of (s10da / 打造-01
                :ARG0 (s10mint / government-organization
                    :name (s10mn / name :op1 "铸币局")
                    :possessor (s10city / city
                        :name (s10cn / name :op1 "旧金山")))
                :temporal (s10d1870 / date-entity :year 1870)
                :aspect performance)
            :ARG1-of (s10qr / 确认-01
                :ARG1 (s10cz2 / 存在-01
                    :ARG1 (s10one / 枚
                        :quant 1
                        :mod (s10jz / 仅有))
                    :aspect state)
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :after s1h)
               (s1d :after s1pr)
               (s1dt :contained s1h)
               (s1dt :contained s1a)
               (s1per :contained s1pr)
               (present-reference :overlap s2c)
               (present-reference :overlap s2hd)
               (present-reference :overlap s2i)
               (present-reference :overlap s2e)
               (present-reference :overlap s2zc)
               (document-creation-time :before s3a)
               (s3dt :contained s3a)
               (s3a :after s3f)
               (s3a :after s3n)
               (s3a :after s3gm)
               (document-creation-time :before s3jh)
               (s3shi :overlap s3n)
               (s3n :overlap s3sy)
               (document-creation-time :before s4t)
               (s3dt :depends-on s4h)
               (s4h :contained s4t)
               (s4h :contained s4a)
               (s4t :after s4f)
               (present-reference :overlap s5r)
               (s5r :overlap s5i)
               (s5r :overlap s5fb)
               (s5fb :overlap s5gm)
               (document-creation-time :before s6t)
               (s6shi :overlap s6t)
               (s6t :overlap s6d)
               (s6t :after s6qb)
               (s6qb :overlap s6ex)
               (s6t :overlap s6bo)
               (s6t :overlap s6bd)
               (s6t :overlap s6cy)
               (s6t :overlap s6sj)
               (document-creation-time :before s7c)
               (s7nian :contained s7c)
               (s7tc :after s7nian)
               (s7tc :depends-on s7h)
               (present-reference :overlap s7yx)
               (s7c :overlap s7lt)
               (document-creation-time :before s8bf2)
               (s8bf2 :after s8ly)
               (s8ly :depends-on s8hou)
               (s8hou :overlap s8nd)
               (s8nd :depends-on s8ci)
               (s8ci :overlap s8cx)
               (s8nd :overlap s8jy)
               (s8cx :overlap s8lt)
               (present-reference :overlap s8jsh)
               (s8jsh :overlap s8sy)
               (present-reference :overlap s8bt)
               (s8ly :overlap s8dl)
               (document-creation-time :before s9t)
               (s9y :contained s9t)
               (s9y :depends-on s9cn)
               (s9cn :contained s9z)
               (s9t :after s9z)
               (s9z :overlap s9q)
               (s9q :overlap s9f)
               (document-creation-time :before s10da)
               (s10d1870 :contained s10da)
               (present-reference :overlap s10cz)
               (present-reference :overlap s10inc)
               (present-reference :overlap s10sh)
               (present-reference :overlap s10rz)
               (present-reference :overlap s10id)
               (present-reference :overlap s10qr)
               (s10qr :overlap s10cz2))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1h)
            (author :full-affirmative s1a)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2c)
            (author :full-affirmative s2hd)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2zc)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-negative s3sy)
            (author :full-affirmative s3gm)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s5r)
            (author :partial-affirmative s5i)
            (author :partial-affirmative s5fb)
            (author :partial-affirmative s5gm)
            (author :full-affirmative s6t)
            (author :full-affirmative s6d)
            (author :full-affirmative s6qb)
            (author :full-affirmative s6ex)
            (author :full-affirmative s6bo)
            (author :full-affirmative s6bd)
            (author :full-affirmative s6cy)
            (author :full-affirmative s6sj)
            (author :full-affirmative s7c)
            (author :full-affirmative s7tc)
            (author :full-affirmative s7yx)
            (author :full-affirmative s7lt)
            (author :full-negative s8jsh)
            (author :full-affirmative s8sy)
            (author :full-affirmative s8bt)
            (author :full-affirmative s8ly)
            (author :full-affirmative s8bf2)
            (author :partial-negative s8nd)
            (author :full-affirmative s8jy)
            (author :full-negative s8cx)
            (author :full-negative s8lt)
            (author :full-affirmative s8dl)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9q)
            (author :full-affirmative s9f)
            (author :full-affirmative s10cz)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10rz)
            (author :full-affirmative s10id)
            (author :full-affirmative s10da)
            (author :full-affirmative s10qr)
            (author :full-affirmative s10cz2))
    :coref ((s1p :same-entity s6p)
            (s1m :same-entity s5jin)
            (s1m :same-entity s6xb)
            (s1m :same-entity s10co))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; 金币 :name three-dollar-piece; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 获得-01 :ARG1 授权 ... (5 more)
  you have, the gold does not: 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 雕刻师; 雕刻师 :mod 首席; have-org-role-92 :aspect state; 金币 :quant 3 ... (19 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; identity-91; and :op1 年份; and :op2 面值; 有-03 :ARG1 s2c; s2c
  you have, the gold does not: 头像 :mod 女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; and :op1 面值; and :op2 年份; 有-03 :ARG1 硬币; 组成-01 :aspect state
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :material 银质; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 分币 :material 铜质; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 购买-01 :temporal 今后
  you have, the gold does not: 硬币 :mod 银质; 发行-01 :purpose 需要-01; 使用-01 :ARG0 人们; 分币 :mod 铜质; 不得人心-01 :ARG0 分币; 不得人心-01; 不得人心-01 :degree intensifier; 不得人心-01 :aspect state; 使用-01 :aspect activity; 需要-01 :mod 再; 再; 需要-01 :temporal 今后; 需要-01 :temporal 时; 需要-01 :polarity - ... (2 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :temporal 后; 通过-01 :mod 又; 又; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 方便-01 :ARG0 金币; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 购买-01 :aspect activity; 方便-01 :aspect state; identity-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 办法 :purpose 确保-01; 区别 :mod 显著; 显著; 确保-01 :aspect state; identity-91 :ARG1 办法; identity-91; identity-91 :ARG2 and; and :op1 薄-01; and :op2 别具一格-01; 设计 :part 图案; 设计; 设计-01 :ARG1 金币; 金币
  you have, the gold does not: 办法 :example and; and :op1 采用-01; 采用-01; 采用-01 :ARG0 person; 采用-01 :ARG1 坯饼; 薄-01 :degree intensifier; 采用-01 :aspect performance; and :op2 设计-01; 设计-01 :ARG1 图案; 别具一格-01 :mod 也; 也; 设计-01 :aspect performance; 想-01 :purpose 确保-01; 显著-01 :ARG0 区别 ... (8 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; 有限-01 :ARG0 流通-01; 流通-01 :part 程度; 有限-01 :degree 非常 ... (1 more)
  you have, the gold does not: 金币 :quant more-than; more-than; more-than :op1 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 金币; 出产-01 :mod 就; 就; 有限-01 :ARG0 程度; 程度 :topic 流通-01; 流通-01 :ARG0 金币; 流通-01 :aspect state ... (1 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: 地区 :place 西岸; country :part 西岸; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state; 不同 :example and; and :op1 一见 ... (21 more)
  you have, the gold does not: 地区 :part 西岸; 西岸 :part country; 接受-01 :polarity -; 使用-01 :ARG0 地区; 使用-01 :aspect activity; but-91 :op2 截然不同-01; 截然不同-01; 截然不同-01 :ARG0 情况; 情况 :mod 东部; 东部; 截然不同-01 :example and; and :op1 难得-01; 难得-01; 难得-01 :ARG0 见-01 ... (25 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 发行-01 :ARG1 授权-01
  you have, the gold does not: 授权-01 :ARG1 发行-01; 发行-01 :aspect endeavor
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; and :op2 少-01; 版本 :mod 其中; 其中; 品种 :mod 罕见; 罕见; 罕见 :degree intensifier; identity-91 :ARG2 product ... (17 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :quant 多; 多; 版本 :unit 种; 种; 存在-01 :aspect state; and :op2 include-91; include-91; include-91 :ARG1 版本; include-91 :ARG2 版本; include-91 :ARG3 少-01; 少-01 :mod 都 ... (35 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (author :full-affirmative 刻有-01(s2)); (金币(s1) :same-entity 硬币(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (root :partial-affirmative 购买-01(s5)); (想-01(s6) :after identity-91(s6)); (设计-01(s6) :overlap 想-01(s6)); (薄-01(s6) :overlap 别具一格-01(s6)) ... (24 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (获得-01(s1) :before 设计-01(s1)); (获得-01(s1) :overlap 授权-01(s1)); (获得-01(s1) :after 生产-01(s1)); (date-entity(s1) :contained 获得-01(s1)); (期间(s1) :contained 生产-01(s1)); (present-reference :overlap have-org-role-92(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative 授权-01(s1)); (author :full-affirmative have-org-role-92(s1)); (author :full-affirmative identity-91(s1)); (present-reference :overlap 头戴-01(s2)); (present-reference :overlap 组成-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before 授权-01(s3)); (date-entity(s3) :contained 授权-01(s3)); (future-reference :overlap 今后(s3)); (今后(s3) :contained 需要-01(s3)); (今后(s3) :contained 购买-01(s3)); (今后(s3) :contained 使用-01(s3)); (时(s3) :overlap 需要-01(s3)); (present-reference :overlap 不得人心-01(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (author :full-affirmative 不得人心-01(s3)); (date-entity(s3) :after 通过-01(s4)) ... (61 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; 金币 :name three-dollar-piece; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 获得-01 :ARG1 授权 ... (5 more)
  you have, the gold does not: 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 雕刻师; 雕刻师 :mod 首席; 金币 :quant 3; 金币 :unit 美元 ... (16 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: identity-91 :ARG1 头像; identity-91 :ARG2 女神; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; identity-91; and :op1 年份; and :op2 面值; 有-03 :ARG1 s2c; s2c
  you have, the gold does not: 头像 :mod 女神; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; and :op1 面值; and :op2 年份; 有-03 :ARG1 硬币; 组成-01 :aspect state
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: name :op1 "联邦"; name :op2 "国会"; 硬币 :material 银质; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 分币 :material 铜质; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 购买-01 :temporal 今后
  you have, the gold does not: name :op1 "国会"; government-organization :mod 联邦; 联邦; 硬币 :mod 银质; 发行-01 :purpose 需要-01; 需要-01 :polarity -; 使用-01 :ARG0 人们; 分币 :mod 铜质; 不得人心-01 :ARG0 分币; 不得人心-01; 不得人心-01 :degree intensifier; 不得人心-01 :aspect state; 需要-01 :mod 再; 再 ... (4 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 来源 :quant 部分; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 购买-01 :aspect activity; 方便-01 :aspect activity; identity-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 确保-01 :aspect state; identity-91 :ARG1 办法; identity-91; identity-91 :ARG2 and; and; and :op1 薄-01; and :op2 别具一格-01; 设计 :part 图案; 设计
  you have, the gold does not: 设计-01 :aspect activity; 确保-01 :ARG0 办法; exist-91 :aspect state; 确保-01 :aspect endeavor; 办法 :example additive; additive; additive :op1 薄-01; 采用-01 :ARG1 坯饼; 采用-01; 采用-01 :aspect performance; 薄-01 :mod 更; 更; additive :op2 别具一格-01; 设计-01 :ARG1 图案 ... (5 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; 有限-01 :ARG0 流通-01; 流通-01 :part 程度 ... (2 more)
  you have, the gold does not: 出产-01 :ARG1 枚; 枚 :quant more-than; more-than; more-than :op1 100000; 出产-01 :temporal 年; 年 :ord ordinal-entity; ordinal-entity :unit 年; 年; 年 :temporal 后; 出产-01 :mod 就; 就; 有限-01 :ARG0 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币 ... (2 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: 地区 :mod 部分; 地区 :place 西岸; country :part 西岸; 接受-01 :aspect state; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state ... (25 more)
  you have, the gold does not: 接受-01 :polarity -; 地区 :quant 部分; 地区 :part 西岸; 西岸 :part country; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :aspect habitual; but-91 :op2 不同-01; 不同-01; 不同-01 :ARG1 情况; 情况 :mod 东部; 东部; 不同-01 :degree intensifier; 不同-01 :example and ... (28 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 发行-01 :ARG1 授权-01
  you have, the gold does not: 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 硬币; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; and :op2 少-01; 版本 :mod 其中; 其中; but-91 :op2 and; and; and :op1 identity-91; 品种 :mod 罕见 ... (19 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :quant 多; 多; 版本 :unit 种; 种; 存在-01 :aspect state; and :op2 include-91; include-91; include-91 :ARG1 版本; include-91 :ARG2 版本; and :op3 少-01; 少-01 :mod 都 ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (author :full-affirmative 刻有-01(s2)); (金币(s1) :same-entity 硬币(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (author :full-affirmative 购买-01(s5)); (author :full-affirmative 方便-01(s5)); (root :partial-affirmative 购买-01(s5)); (金币(s4) :same-entity 金币(s5)); (想-01(s6) :after identity-91(s6)); (设计-01(s6) :overlap 想-01(s6)); (薄-01(s6) :overlap 别具一格-01(s6)); (author :full-affirmative 想-01(s6)) ... (24 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (设计-01(s1) :after 获得-01(s1)); (date-entity(s1) :contained 获得-01(s1)); (date-entity(s1) :contained 授权-01(s1)); (期间(s1) :contained 生产-01(s1)); (author :full-affirmative 授权-01(s1)); (present-reference :overlap 头戴-01(s2)); (present-reference :overlap 组成-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before 授权-01(s3)); (date-entity(s3) :contained 授权-01(s3)); (授权-01(s3) :after 需要-01(s3)); (document-creation-time :before 今后(s3)); (时(s3) :overlap 需要-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 购买-01(s3)); (document-creation-time :before 通过-01(s4)); (date-entity(s3) :depends-on 后(s4)); (后(s4) :contained 通过-01(s4)); (后(s4) :contained 授权-01(s4)); (通过-01(s4) :after 发行-01(s4)); (author :full-affirmative 通过-01(s4)); (present-reference :overlap 认为-01(s5)); (认为-01(s5) :overlap identity-91(s5)); (认为-01(s5) :overlap 方便-01(s5)); (author :partial-affirmative identity-91(s5)) ... (58 more)

## Practice document 2 (zh-t0013)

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
    :ARG0 (s1q / 地震
        :mod (s1r / 逆冲))
    :place (s1c / county
        :name (s1n / name :op1 "台湾" :op2 "花莲" :op3 "县")
        :part (s1o / 近海))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod 上午 :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2d / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2g / 观测-01
            :ARG0 (s2gov / government-organization
                :name (s2gn / name :op1 "中央" :op2 "气象署"))
            :aspect process))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2zx / 震中)
            :ARG1 (s2ll / and
                :op1 (s2la / angle-quantity :quant 23.77 :unit (s2du / 度) :mod (北纬))
                :op2 (s2lo / angle-quantity :quant 121.66 :unit (s2du2 / 度) :mod (东经)))
            :aspect state)
        :op2 (s2d2 / 达到-01
            :ARG0 (s2sm / 震级
                :possessor (s2eq / 地震 :mod (s2qi / 其)))
            :ARG1 (s2ml / seismic-quantity :quant 7.2 :unit (s2lv / 级) :scale (s2ri / 里氏))
            :aspect performance)
        :op3 (s2id / identity-91
            :ARG1 (s2dp / 深度 :mod (s2zs / 震源))
            :ARG2 (s2km / distance-quantity :quant 15.5 :unit (s2qian / 千米))
            :aspect state)
        :op4 (s2o / 观测-01
            :ARG1 (s2and / and
                :op1 (s2eq2 / 地震
                    :mod (s2yd / 烈度
                        :mod (s2zd / 最大)
                        :quant 6
                        :mod (s2qiang / 强)))
                :op2 (s2ld / 烈度 :quant 8 :unit (s2du3 / 度) :mod (s2mg / 麦加利)))
            :place (s2hs / human-settlement
                :name (s2hsn / name :op1 "和平" :op2 "村")
                :part (s2xl / human-settlement
                    :name (s2xln / name :op1 "秀林" :op2 "乡")
                    :part (s2xian / county
                        :name (s2xn / name :op1 "花莲" :op2 "县"))))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3t / country-region
        :name (s3tn / name :op1 "台湾")
        :mod (s3q / 全))
    :ARG1 (s3w / 警报 :quant 2 :unit (s3u / 则) :mod (s3g / 国家级))
    :mod (s3x / 共)
    :temporal (s3p / 期间 :op1 (s3eq / 地震))
    :temporal (s3and / and
        :op1 (s3d / date-entity :dayperiod 上午 :time "07:58:18")
        :op2 (s3e / date-entity :dayperiod 上午 :time "07:58:24"))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4eq / 地震 :mod (s4g / 该) :unit (s4c / 次))
        :ARG1 (s4and / and
            :op1 (s4r / 罹难-01 :ARG0 (s4p1 / 人 :quant 17))
            :op2 (s4sh / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155))
            :op3 (s4lz / 留置-01 :ARG1 (s4p3 / 人 :quant 37))
            :op4 (s4sl / 失联-01 :ARG1 (s4p4 / 人 :quant 2)))
        :place (s4t / country-region
            :name (s4tn / name :op1 "台湾")
            :mod (s4q / 全))
        :temporal (s4j / 截至
            :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
        :aspect performance)
    :op2 (s4dq / 倒塌-01
        :ARG0 (s4hs / 房屋 :quant (s4duo / 多) :unit (s4dong / 栋))
        :aspect performance)
    :op3 (s4sd / 损毁-01
        :ARG0 s4eq
        :ARG1 (s4ji / 基建
            :mod (s4xu / 许多)
            :example (and
                :op1 (s4dl / 道路)
                :op2 (s4ql / 桥梁)
                :op3 (s4ws / 维生流水线)
                :op4 (s4xx / 学校)))
        :extent (s4cd / 程度 :mod (s4bt / 不同))
        :aspect performance)
    :op4 (s4yan / 严重-01
        :ARG1 (s4fc / 灾情
            :place (s4dong2 / 东部
                :part (s4tw / country-region
                    :name (s4twn / name :op1 "台湾"))))
        :degree intensifier
        :mod (s4you / 又)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5cs / consecutive
    :op1 (s5s / 停驶-01
        :ARG1 (and
            :op1 (s5r / railway-line :name (s5rn / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5hz / 高铁)
            :op3 (s5sys / 系统 :mod (s5mrt / 捷运) :mod (s5ge / 各)))
        :mod (s5yd / 一度)
        :mod (s5qm / 全面)
        :cause (s5ss / 适逢-01
            :ARG0 (s5sh / 时
                :op1 (s5fa / 发生-01
                    :ARG0 (s5eq / 地震)))
            :ARG1 (s5tp / 时段
                :mod (s5gf / 高峰 :mod (s5tq / 通勤)))
            :aspect activity)
        :aspect performance)
    :op2 (s5q / 启动-01
        :ARG0 (s5b / 业者 :quant (s5duo / 多) :unit (s5jia / 家) :mod (s5kz / 客运))
        :mod (s5hh / 后续)
        :ARG1 (and
            :op1 (s5jb / 接驳-01
                :ARG1 (s5ppl / 人潮 :mod (s5tq2 / 通勤))
                :mod (s5lin / 临时)
                :aspect performance)
            :op2 (s5sp / 疏运-00 :ARG1 s5ppl :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
    :ARG1 (s6and / and
        :op1 (s6r1 / road :name (s6n1 / name :op1 "中横公路"))
        :op2 (s6r2 / road :name (s6n2 / name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (s6n3 / name :op1 "苏花改")))
    :mod (s6jun / 均)
    :cause (s6y / 影响-01
        :ARG0 (s6eq / 地震)
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :place (s7tw / country-region :name (s7twn / name :op1 "台湾"))
        :ARG0 (s7q / 地震
            :quant 7
            :unit (s7c / 次)
            :ARG1-of (s7d1 / 达到-01
                :ARG0 (s7gm / 规模)
                :ARG1 (s7al / at-least
                    :op1 (s7sq / seismic-quantity :quant 7.0 :unit (s7lv / 级)))
                :aspect state))
        :temporal (s7p / 期间
            :op1 (s7tq / temporal-quantity :quant 50 :unit (s7yr / 年) :mod (s7g / 过去)))
        :mod (s7gong / 共)
        :aspect performance)
    :op2 (s7id / identity-91
        :ARG1 (s7e / 地震
            :mod (s7z / 最近)
            :quant (s7yi / 一)
            :unit (s7c2 / 次)
            :ARG1-of (s7d2 / 达到-01
                :ARG0 (s7zj / 震级)
                :ARG1 (s7al2 / at-least
                    :op1 (s7sq2 / seismic-quantity :quant 7.0 :unit (s7lv2 / 级)))
                :aspect state))
        :ARG2 (s7eq / earthquake
            :name (s7eqn / name :op1 "恒春" :op2 "地震")
            :temporal (s7yy / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9e / 贴出-01
        :ARG0 (s9p / person
            :name (s9n / name :op1 "傅崐萁")
            :mod (s9py / political-party :name (s9pn / name :op1 "国民党"))
            :ARG1-of (s9o / have-org-role-92
                :ARG2 (s9cty / county :name (s9cn / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9lw / 委员 :mod (s9lf / 立法))))
        :ARG1 (s9st / 状况 :mod (s9zh / 灾情) :mod (s9zi / 自家))
        :medium (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9sc / 散落-01
        :ARG0 (s9wu / 物品 :place (s9wz / 屋中))
        :place (s9di / 地 :quant (s9y / 一))
        :aspect performance)
    :op3 (s9wg / 外宿-01
        :ARG0 s9p
        :mod (s9zhi / 只好)
        :companion (s9xu / person
            :name (s9xun / name :op1 "徐榛蔚")
            :ARG1-of (s9ro / have-rel-role-92 :ARG2 s9p :ARG4 (s9qi / 妻子))
            :ARG1-of (s9oc / have-org-role-92
                :ARG2 (s9cty2 / county :name (s9cn2 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9cz / 县长)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / and
    :op1 (s10c / consecutive
        :op1 (s10p / 批评-01
            :ARG0 (s10wj / 网友 :mod (s10db / 大批))
            :ARG1 (s10q / and
                :op1 (s10sh / 收-01
                    :ARG0 (s10fk / person :name (s10fkn / name :op1 "傅崐萁"))
                    :ARG1 (s10li / 礼)
                    :extent (s10sr / 手软-00)
                    :aspect performance)
                :op2 (s10id / identity-91
                    :ARG1 (s10dd / thing :mod (s10du / 都))
                    :ARG2 (s10mz / 民脂民膏)
                    :aspect state))
            :temporal (s10hh / 后
                :op1 (s10fb / 发布-01
                    :ARG1 (s10sp / 视频)
                    :aspect performance))
            :aspect performance)
        :op2 (s10m / 移除-01
            :ARG0 s10fk
            :ARG1 s10sp
            :aspect performance))
    :op2 (s10b / 表示-01
        :ARG0 s10fk
        :ARG1 (s10qq / and
            :op1 (have-condition-91
                :ARG1 (s10xz / 息灾-00
                    :ARG0 (s10we / person :refer-person 1st :refer-number plural)
                    :aspect habitual)
                :ARG2 (s10xf / 惜福-00
                    :ARG0 s10we
                    :mode imperative
                    :aspect habitual))
            :op2 (have-condition-91
                :ARG1 (s10hy / 祸延-00
                    :ARG1 (s10zi / 子孙)
                    :mod (s10dou / 都)
                    :aspect habitual)
                :ARG2 (s10z / 造-01
                    :ARG1 (s10kyk / 口业 :mod (s10rh / 任何))
                    :aspect habitual))
            :temporal (s10gu / 自古以来))
        :temporal (s10sj / 时
            :op1 (s10jb / 接受-01
                :ARG0 s10fk
                :ARG1 (s10fw / 访问-01
                    :ARG0 (s10mt / 媒体)
                    :ARG1 s10fk
                    :aspect performance)
                :temporal (s10d / date-entity :day 6)
                :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11yy / 议员
        :quant 28
        :mod (s11lg / government-organization
            :name (s11lgn / name :op1 "新北市" :op2 "议会"))
        :example (person
            :name (s11zwn / name :op1 "张维倩")
            :ARG1-of (s11o / have-org-role-92
                :ARG2 (s11pp / political-party
                    :name (s11ppn / name :op1 "民主" :op2 "进步" :op3 "党"))
                :ARG3 (s11zz / 总召 :mod (s11dt / 党团)))))
    :ARG1 (s11j / 捐出-01
        :ARG0 s11yy
        :ARG1 (s11and / and
            :op1 (s11xin / 薪资 :quant 2000 :unit (s11yuan / 元) :mod (s11mr / 每人))
            :op2 (s11mo / monetary-quantity :quant 5.6 :unit (s11wan / 万元) :mod (s11gong / 共)))
        :aspect performance)
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12dd / 对比-01
        :ARG0 (s12and / and
            :op1 (s12zq / person
                :name (s12zqn / name :op1 "张启楷")
                :ARG1-of (s12o1 / have-org-role-92
                    :ARG2 (s12pty / political-party
                        :name (s12ptn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (s12lw / 委员 :mod (s12lf / 立法))))
            :op2 (s12wr / person
                :name (s12wrn / name :op1 "王如意")
                :ARG1-of (s12o2 / have-org-role-92
                    :ARG2 (s12gh / government-organization :name (s12ghn / name :op1 "国会"))
                    :ARG3 (s12zr / 主任 :mod (s12bg / 办公室)))))
        :ARG1 (s12jx / 捐-01
            :ARG0 (s12gov / government-organization
                :name (s12gn / name :op1 "金门县" :op2 "议会")
                :part (s12zy / 职员 :mod (s12qt / 全体)))
            :ARG1 (s12xin / 薪资
                :quant (s12yi / 一)
                :unit (s12ri / 日)
                :mod (s12suo / 所得))
            :aspect performance)
        :aspect performance)
    :op2 (s12cc / 称-02
        :ARG0 s12and
        :ARG1 (s12lp / 离谱-01
            :ARG0 (s12jn / 金额
                :mod (s12mon / monetary-quantity :quant 5.6 :unit (s12wy / 万元)))
            :degree intensifier
            :mod (s12zhen / 真的))
        :aspect performance)
    :op3 (s12zz / 质疑-01
        :ARG0 (s12gz / 公众)
        :mod (s12gu / 广)
        :ARG1 (s12fy / 发言-01
            :ARG0 s12and
            :aspect performance)
        :ARG2 (s12ss / 勒索 :mod (s12dd2 / 道德))
        :aspect performance)
    :op4 (s12yy / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :ARG0 (s12kwz / person
                :name (s12kwzn / name :op1 "柯文哲")
                :ARG1-of (s12o3 / have-org-role-92
                    :ARG2 (s12ptj / political-party
                        :name (s12ptjn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                    :ARG3 (s12zx / 主席)))
            :temporal (s12rn / 期间
                :op1 (s12tbm / 市长
                    :mod (s12tbc / city :name (s12tbn / name :op1 "台北市")))))
        :aspect performance)
    :op5 (s12pp / 批评-01
        :ARG0 s12wm
        :ARG1 (s12q / and
            :op1 (s12nn / 讨厌-01
                :ARG0 s12kwz
                :ARG1 (s12yd / 遇到-01
                    :ARG1 (s12zh / 灾难 :example (s12dz / 地震)))
                :mod (s12zui / 最)
                :aspect habitual)
            :op2 (s12jq / 捐-01
                :ARG1 (s12yy2 / 薪水 :quant (s12yy3 / 一) :unit (s12m / 个月))
                :aspect habitual)
            :op3 (s12mo / 贪污-01
                :ARG0 s12kwz
                :mod (s12you / 又)
                :aspect performance))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13zq / person
        :name (s13zqn / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13and / and
        :op1 (identity-91
            :ARG1 (s13jx / 捐-01
                :ARG0 (s13mg / 人 :mod (s13mc / 每个))
                :ARG1 (s13ds / 多少)
                :aspect habitual)
            :ARG2 (s13xs / 心意 :quant (s13yw / 一) :unit (s13fen / 份))
            :mod (s13du / 都)
            :aspect state)
        :op2 (s13wt / 问题
            :polarity -
            :mod (s13dd / 多少))
        :op3 (s13yx / 一心-00
            :ARG0 (s13ren / person :refer-person incl :refer-number plural
                :mod (s13tw / country-region :name (s13twn / name :op1 "台湾")))
            :aspect state))
    :temporal (s13jj / 节骨眼
        :mod (s13zhe / 这)
        :mod (s13jz / 救灾-01 :aspect process))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1d :contained s1f)
               (document-creation-time :before s2d)
               (s2d :before s2g)
               (s2d :before s2d2)
               (s2d :before s2o)
               (present-reference :overlap s2w)
               (present-reference :overlap s2id)
               (document-creation-time :before s3f)
               (s3p :contained s3f)
               (s3and :contained s3f)
               (document-creation-time :before s4z)
               (s4d :before s4z)
               (s4z :overlap s4r)
               (s4z :overlap s4sh)
               (s4z :overlap s4lz)
               (s4z :overlap s4sl)
               (s4z :overlap s4dq)
               (s4z :overlap s4sd)
               (present-reference :overlap s4yan)
               (document-creation-time :before s5s)
               (s5s :after s5q)
               (s5sh :overlap s5fa)
               (s5sh :overlap s5ss)
               (s5q :overlap s5jb)
               (s5q :overlap s5sp)
               (document-creation-time :before s6c)
               (s6c :before s6y)
               (document-creation-time :before s7f)
               (s7f :overlap s7d1)
               (present-reference :overlap s7d2)
               (present-reference :overlap s7id)
               (document-creation-time :before s7yy)
               (document-creation-time :before s9e)
               (s9d :contained s9e)
               (s9e :overlap s9sc)
               (s9e :overlap s9wg)
               (document-creation-time :before s10b)
               (s10b :before s10p)
               (s10p :before s10fb)
               (s10m :after s10p)
               (s10sj :overlap s10b)
               (s10sj :overlap s10jb)
               (s10d :contained s10jb)
               (s10jb :overlap s10fw)
               (s10p :overlap s10sh)
               (s10p :overlap s10id)
               (s10b :overlap s10xf)
               (s10b :overlap s10xz)
               (s10b :overlap s10hy)
               (s10b :overlap s10z)
               (document-creation-time :before s11a)
               (s11d :contained s11a)
               (s11a :overlap s11j)
               (document-creation-time :before s12dd)
               (s12dd :overlap s12cc)
               (s12dd :overlap s12fy)
               (s12dd :overlap s12zz)
               (s12dd :overlap s12jx)
               (s12dd :overlap s12yy)
               (s12yy :overlap s12pp)
               (s12pp :overlap s12nn)
               (s12pp :overlap s12yd)
               (s12pp :overlap s12jq)
               (s12pp :overlap s12mo)
               (document-creation-time :before s13c)
               (s13c :overlap s13jx)
               (s13c :overlap s13id)
               (s13c :overlap s13jz)
               (s13c :overlap s13yx))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2d)
            (author :full-affirmative s2g)
            (author :full-affirmative s2w)
            (author :full-affirmative s2d2)
            (author :full-affirmative s2id)
            (author :full-affirmative s2o)
            (author :full-affirmative s3f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4r)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4lz)
            (author :full-affirmative s4sl)
            (author :full-affirmative s4dq)
            (author :full-affirmative s4sd)
            (author :full-affirmative s4yan)
            (author :full-affirmative s5s)
            (author :full-affirmative s5ss)
            (author :full-affirmative s5fa)
            (author :full-affirmative s5q)
            (author :full-affirmative s5jb)
            (author :full-affirmative s5sp)
            (author :full-affirmative s6c)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d1)
            (author :full-affirmative s7d2)
            (author :full-affirmative s7id)
            (author :full-affirmative s9e)
            (author :full-affirmative s9sc)
            (author :full-affirmative s9wg)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10p)
            (author :full-affirmative s10m)
            (author :full-affirmative s10jb)
            (author :full-affirmative s10fw)
            (author :full-affirmative s10b)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10id)
            (author :full-affirmative s10xf)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10z)
            (author :full-affirmative s11a)
            (author :full-affirmative s11j)
            (author :full-affirmative s12dd)
            (author :full-affirmative s12jx)
            (author :full-affirmative s12cc)
            (author :full-affirmative s12fy)
            (author :full-affirmative s12zz)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12pp)
            (author :full-affirmative s12nn)
            (author :full-affirmative s12yd)
            (author :full-affirmative s12jq)
            (author :full-negative s12mo)
            (author :full-affirmative s13c)
            (author :full-affirmative s13jx)
            (author :full-affirmative s13id)
            (author :full-affirmative s13jz)
            (author :full-affirmative s13yx))
    :coref ((s1q :same-entity s4eq)
            (s9p :same-entity s10fk)
            (s12zq :same-entity s13zq)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1q / 地震
        :mod (s1r / 逆冲))
    :place (s1n / 近海
        :part (s1c / county
            :name (name :op1 "台湾" :op2 "花莲" :op3 "县")))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod 上午 :time "07:58:09")
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2d / 资料
        :mod (s2g / 观测-01
            :ARG0 (s2o / government-organization
                :name (s2n / name :op1 "中央" :op2 "气象署"))
            :aspect process))
    :ARG1 (s2a / and
        :op1 (s2p / 位于-01
            :ARG0 (s2z / 震中)
            :ARG1 (s2l / and
                :op1 (s2b / 北纬 :quant 23.77 :unit (s2bu / 度))
                :op2 (s2e / 东经 :quant 121.66 :unit (s2eu / 度)))
            :aspect state)
        :op2 (s2r / 达到-01
            :ARG0 (s2mg / 震级
                :mod (s2li / 里氏)
                :possessor (s2q / 地震
                    :mod (s2qt / 其)))
            :ARG1 (s2v / seismic-quantity :quant 7.2 :unit (s2vu / 级))
            :aspect performance)
        :op3 (s2i / identity-91
            :ARG1 (s2dp / 深度
                :possessor (s2zy / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2dqu / 千米))
            :aspect state)
        :op4 (s2ob / 观测-01
            :ARG0 s2o
            :ARG1 (s2a2 / and
                :op1 (s2e1 / 地震
                    :ARG1-of (s2h1 / have-mod-91
                        :ARG2 (s2in / 烈度
                            :quant 6
                            :mod (s2qi / 强)
                            :mod (s2mx / 最大))))
                :op2 (s2e2 / 烈度
                    :quant 8
                    :unit (s2du / 度)
                    :mod (s2mj / 麦加利)))
            :place (s2pv / human-settlement
                :name (name :op1 "和平" :op2 "村")
                :part (s2xl / human-settlement
                    :name (name :op1 "秀林" :op2 "乡")
                    :part (s2cn / county
                        :name (name :op1 "花莲" :op2 "县"))))
            :aspect performance))
    :ARG1-of (s2hs / have-source-91 :ARG2 s2o)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3t / 台 :mod (s3qa / 全))
    :ARG1 (s3al / 警报
        :quant 2
        :unit (s3ze / 则)
        :mod (s3gj / 国家)
        :mod (s3ji / 级))
    :mod (s3co / 共)
    :mod (s3fb / 分别)
    :temporal (s3qq / 期间
        :op1 (s3dz / 地震))
    :temporal (s3a / and
        :op1 (s3d1 / date-entity :dayperiod 上午 :time "07:58:18")
        :op2 (s3d2 / date-entity :time "07:58:24"))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4e / 地震
            :mod (s4gai / 该)
            :unit (s4ci / 次))
        :ARG1 (s4b / and
            :op1 (s4r / 罹难-01 :ARG0 (s4p1 / 人 :quant 17))
            :op2 (s4sh / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155))
            :op3 (s4lz / 留置-01 :ARG1 (s4p3 / 人 :quant 37))
            :op4 (s4ls / 失联-01 :ARG0 (s4p4 / 人 :quant 2)))
        :place (s4tt / 台 :mod (s4qq / 全))
        :temporal (s4jz / 截至
            :op1 (s4dd / date-entity :year 2024 :month 4 :day 13 :time "11:45"))
        :aspect performance)
    :op2 (s4or / or
        :op1 (s4cl / 倒塌-01
            :ARG1 (s4hs2 / 房屋 :quant (s4duo / 多) :unit (s4dong / 栋))
            :aspect performance)
        :op2 (s4bd / 半倒-00 :ARG1 s4hs2 :aspect performance))
    :op3 (s4ds / 损毁-01
        :ARG1 (s4infra / 基建
            :example (s4rd / and
                :op1 (s4road / 道路 :mod (s4xd / 许多))
                :op2 (s4br / 桥梁)
                :op3 (s4wl / 流水线 :mod (s4wx / 维生))
                :op4 (s4xx / 学校)))
        :extent (s4cd / 程度 :mod (s4bt / 不同))
        :aspect performance)
    :op4 (s4sv / 严重-01
        :ARG1 (s4gz / 灾情
            :mod (s4ed / 东部
                :part (s4tw2 / country :name (name :op1 "台湾"))))
        :degree intensifier
        :mod (s4yi / 又)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :mod (s5lw / 另外)
    :op1 (s5t / 停驶-01
        :ARG1 (s5and / and
            :op1 (s5rail / railway-line :name (name :op1 "台铁" :op2 "北回线"))
            :op2 (s5hsr / 高铁)
            :op3 (s5sys / 系统 :mod (s5g / 各) :mod (s5jy / 捷运)))
        :mod (s5yd / 一度)
        :manner (s5qm / 全面)
        :cause (s5a / 适逢-00
            :ARG1 (s5ps / 时段 :mod (s5tr2 / 通勤) :mod (s5gf / 高峰))
            :temporal (s5tm / 时
                :op1 (s5h / 发生-01
                    :ARG0 (s5q / 地震)
                    :aspect activity))
            :aspect performance)
        :aspect performance)
    :op2 (s5qd / 启动-01
        :ARG0 (s5y / 业者
            :quant (s5duo / 多)
            :unit (s5jia / 家)
            :mod (s5ke / 客运))
        :ARG1 (s5jb / 接驳-01
            :ARG0 s5y
            :ARG1 (s5rp / 人潮 :mod (s5tr / 通勤))
            :mod (s5ln / 临时)
            :purpose (s5sy / 疏运-00 :ARG1 s5rp :aspect performance)
            :aspect performance)
        :mod (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 封闭-01
    :ARG1 (s6a / and
        :op1 (s6r1 / road :name (name :op1 "中横公路"))
        :op2 (s6r2 / road :name (name :op1 "苏花公路"))
        :op3 (s6r3 / road :name (name :op1 "苏花改")))
    :cause (s6i / 影响-01
        :ARG0 (s6q / 地震)
        :aspect performance)
    :mod (s6j / 均)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7e / 地震
            :quant 7
            :unit (s7ci / 次)
            :ARG1-of (s7d / 达到-01
                :ARG0 (s7r / 规模)
                :ARG1 (s7at / at-least
                    :op1 (s7v / seismic-quantity :quant 7.0 :unit (s7vu / 级)))))
        :ARG1 (s7tw / country :name (name :op1 "台湾"))
        :mod (s7go / 共)
        :temporal (s7pd / 期间
            :op1 (s7tq / temporal-quantity
                :quant 50
                :unit (s7yr / 年)
                :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e2 / 地震
            :mod (s7zj / 最近)
            :quant 1
            :unit (s7ci2 / 次)
            :ARG1-of (s7d2 / 达到-01
                :ARG0 (s7zj2 / 震级)
                :ARG1 (s7at2 / at-least
                    :op1 (s7v2 / seismic-quantity :quant 7.0 :unit (s7vu2 / 级)))))
        :ARG2 (s7q2 / earthquake
            :name (name :op1 "恒春")
            :temporal (s7y / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9tie / 贴出-01
        :ARG0 (s9fk / person
            :name (name :op1 "傅崐萁")
            :ARG1-of (have-org-role-92
                :ARG2 (s9kmt / political-party
                    :name (name :op1 "中国" :op2 "国民党")))
            :ARG1-of (have-org-role-92
                :ARG3 (s9lg / 立法委员
                    :mod (s9cn / county
                        :name (name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9zt / 状况
            :mod (s9zq / 灾情)
            :mod (s9zj / 自家))
        :medium (s9fb / product :name (name :op1 "Facebook"))
        :temporal (s9dt / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9sb / 散落-01
        :ARG0 (s9wp / 物品 :mod (s9wu / 屋中))
        :ARG1 (s9yd / 地 :quant (s9yi / 一))
        :aspect state)
    :op3 (s9w / 外宿-01
        :ARG0 (and
            :op1 s9fk
            :op2 (s9xu / person
                :name (name :op1 "徐榛蔚")
                :ARG1-of (have-org-role-92
                    :ARG2 (s9cn2 / county :name (name :op1 "花莲" :op2 "县"))
                    :ARG3 (s9cz / 县长))
                :ARG1-of (have-rel-role-92
                    :ARG2 s9fk
                    :ARG4 (s9wf / 妻子))))
        :mod (s9hao / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10pl / 批评-01
        :ARG0 (s10wj / 网友 :mod (s10dp / 大批))
        :ARG1 (s10a / and
            :op1 (s10sh / 收礼-00
                :ARG1 (s10hd / 手软-00))
            :op2 (s10ff / identity-91
                :ARG2 (s10mj / 民脂民膏)
                :mod (s10du1 / 都)
                :aspect state))
        :temporal (s10hou / 后
            :op1 (s10fb / 发布-01
                :ARG1 (s10sp / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10yj / 移除-01
        :ARG0 (s10fk / person :name (name :op1 "傅崐萁"))
        :ARG1 s10sp
        :mod (s10sui / 随后)
        :aspect performance)
    :op3 (s10bd / 表示-01
        :ARG0 s10fk
        :ARG1 (s10q / and
            :op1 (s10ad / 大难
                :mod (s10dz / 大灾)
                :temporal (s10gl / 以来
                    :op1 (s10gu / 自古)))
            :op2 (s10xf / 惜福-00
                :ARG0 (s10we / person :refer-person 1st :refer-number plural)
                :mode imperative
                :aspect activity)
            :op3 (s10cd / have-condition-91
                :ARG1 (s10xi / 息灾-00 :aspect endeavor)
                :ARG2 s10xf)
            :op4 (s10cd2 / have-condition-91
                :ARG1 (s10sx / 祸延-00
                    :ARG1 (s10zs / 子孙)
                    :mod (s10du / 都)
                    :aspect performance)
                :ARG2 (s10zz / 造-01
                    :ARG1 (s10kye / 口业 :mod (s10ry / 任何))
                    :aspect performance)))
        :temporal (s10shi / 时
            :op1 (s10jsh / 接受-01
                :ARG0 s10fk
                :ARG1 (s10fang / 访问-01
                    :ARG0 (s10mt / 媒体)
                    :ARG1 s10fk
                    :aspect performance)
                :temporal (s10dt / date-entity :day 6)
                :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11ym / 议员
        :quant 28
        :example (s11zw / person
            :name (name :op1 "张维倩")
            :ARG1-of (have-org-role-92
                :ARG2 (s11mp / political-party
                    :name (name :op1 "民主" :op2 "进步" :op3 "党"))
                :ARG3 (s11zt / 总召 :mod (s11dt / 党团)))))
    :ARG1 (s11jc / 捐出-01
        :ARG0 s11ym
        :ARG1 (s11x2 / 薪资 :quant 2000 :unit (s11yuan / 元))
        :mod (s11mr / 每人)
        :quant (s11tot / monetary-quantity :quant 56000 :unit (s11yuan2 / 元))
        :aspect performance)
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12dui / 对比-01
        :ARG0 (s12wrs / person
            :name (name :op1 "王如意")
            :ARG1-of (have-org-role-92
                :ARG2 (s12gov / government-organization :name (name :op1 "国会"))
                :ARG3 (s12zr / 主任
                    :mod (s12bg / 办公室
                        :possessor (s12zq / person
                            :name (name :op1 "张启楷")
                            :ARG1-of (have-org-role-92
                                :ARG2 (s12tpp / political-party
                                    :name (name :op1 "台湾" :op2 "民众" :op3 "党"))
                                :ARG3 (s12lfy / 立法委员))))))
        :ARG1 (s12jm / 捐-01
            :ARG0 (s12zy / 职员
                :mod (s12qt / 全体)
                :possessor (s12jy / 议会
                    :mod (s12jm2 / county :name (name :op1 "金门" :op2 "县"))))
            :ARG1 (s12so / 所得
                :mod (s12xs / 薪资)
                :quant (s12yi / 一)
                :unit (s12ri / 日))
            :aspect performance)
        :aspect performance)
    :op2 (s12c / 称-02
        :ARG0 s12wrs
        :ARG1 (s12lf / 离谱-01
            :ARG0 (s12j / 金额 :quant 5.6 :unit (s12wan / 万元))
            :mod (s12zh / 真的)
            :degree intensifier
            :aspect state)
        :aspect performance)
    :op3 (s12f / 质疑-01
        :ARG0 (s12gm / 公众)
        :ARG1 (s12ms / identity-91
            :ARG1 (s12fy / 发言-01
                :ARG0 s12wrs
                :aspect performance)
            :ARG2 (s12ds / 勒索 :mod (s12dd / 道德))
            :aspect state)
        :mod (s12gg / 广)
        :aspect performance)
    :op4 (s12yy / 批评-01
        :ARG0 (s12wy / 网民 :mod (s12geng / 更))
        :ARG1 (s12yl / 言论
            :ARG0 (s12ke / person
                :name (name :op1 "柯文哲")
                :ARG1-of (have-org-role-92
                    :ARG2 s12tpp
                    :ARG3 (s12zx / 主席)))
            :mod (s12gw / 过往)
            :temporal (s12rn / 任内
                :op1 (s12tp / 市长
                    :mod (s12tb / city :name (name :op1 "台北市"))))
            :ARG1 (s12and / and
                :op1 (s12tl / 讨厌-01
                    :ARG0 s12ke
                    :ARG1 (s12ci / have-condition-91
                        :ARG1 (s12jy2 / 捐-01
                            :ARG0 s12ke
                            :ARG1 (s12yue / 薪水
                                :quant 1
                                :unit (s12gy / 个月))
                            :aspect habitual)
                        :ARG2 (s12yu / 遇到-01
                            :ARG0 s12ke
                            :ARG1 (s12zh2 / 灾难
                                :example (s12dz / 地震))
                            :aspect habitual))
                    :degree intensifier
                    :aspect state)
                :op2 (s12lb / 贪污-01
                    :ARG0 (s12wo / person :refer-person 1st :refer-number singular)
                    :polarity -
                    :mod (s12you / 又)
                    :aspect performance)
                :op3 (s12yy2 / 有-03
                    :ARG0 s12wo
                    :ARG1 (s12qian / 钱
                        :quant (s12duo2 / 多)
                        :mod (s12na / 那么))
                    :mod (s12zm / 怎么)
                    :mode interrogative
                    :aspect state)))
        :manner (s12yd / 引用-01
            :ARG0 s12wy
            :ARG1 s12yl
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13zk / person
        :name (name :op1 "张启楷")
        :mod (s13bj / 本人))
    :ARG1 (s13an / and
        :op1 (s13id / identity-91
            :ARG1 (s13jj / 捐-01
                :ARG0 (s13ren / 人 :mod (s13mei / 每个))
                :ARG1 (s13du / 多少)
                :temporal (s13jgj / 节骨眼
                    :mod (s13zh / 这)
                    :mod (s13jg / 救灾-01 :aspect process))
                :aspect habitual)
            :ARG2 (s13xs / 心意
                :quant (s13yi2 / 一)
                :unit (s13fen / 份))
            :mod (s13dou / 都)
            :aspect state)
        :op2 (s13ww / 有-03
            :ARG1 (s13wt / 问题 :quant (s13du2 / 多少))
            :polarity -
            :aspect state)
        :op3 (s13cc / have-concessive-condition-91
            :ARG1 (s13yi3 / 一心-00
                :ARG0 (s13zan / person
                    :refer-person incl
                    :refer-number plural
                    :mod (s13tw / nationality :name (name :op1 "台湾")))
                :aspect state)
            :ARG2 (s13wu / and
                :op1 (s13wz / 物质)
                :op2 (s13jl / 精神))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1f)
               (document-creation-time :before s2x)
               (s2x :overlap s2ob)
               (s2x :overlap s2g)
               (s2x :overlap s2r)
               (s2x :overlap s2i)
               (s2x :overlap s2hs)
               (present-reference :overlap s2p)
               (present-reference :overlap s2h1)
               (document-creation-time :before s3qq)
               (s3qq :contained s3f)
               (s3d1 :contained s3f)
               (s3d2 :contained s3f)
               (document-creation-time :before s4c)
               (s4dd :contained s4c)
               (s4c :overlap s4r)
               (s4c :overlap s4sh)
               (s4c :overlap s4lz)
               (s4c :overlap s4ls)
               (s4c :overlap s4cl)
               (s4c :overlap s4bd)
               (s4c :overlap s4ds)
               (s4c :overlap s4sv)
               (document-creation-time :before s5t)
               (s5t :overlap s5a)
               (document-creation-time :before s5tm)
               (s5tm :overlap s5h)
               (s5t :after s5qd)
               (s5qd :overlap s5jb)
               (s5qd :overlap s5sy)
               (document-creation-time :before s6f)
               (s6f :overlap s6i)
               (document-creation-time :before s7f)
               (s7f :overlap s7d)
               (document-creation-time :before s7pd)
               (s7pd :contained s7f)
               (present-reference :overlap s7i)
               (present-reference :overlap s7d2)
               (document-creation-time :before s7y)
               (document-creation-time :before s9tie)
               (s9tie :overlap s9sb)
               (s9tie :overlap s9w)
               (s9dt :contained s9tie)
               (document-creation-time :before s10pl)
               (s10fb :after s10pl)
               (s10pl :after s10yj)
               (s10yj :after s10bd)
               (s10bd :overlap s10jsh)
               (s10jsh :overlap s10fang)
               (s10bd :overlap s10xf)
               (s10bd :overlap s10xi)
               (s10bd :overlap s10sx)
               (s10bd :overlap s10zz)
               (s10pl :overlap s10sh)
               (s10pl :overlap s10hd)
               (s10pl :overlap s10ff)
               (document-creation-time :before s10dt)
               (document-creation-time :before s11x)
               (s11d :contained s11x)
               (s11x :overlap s11jc)
               (document-creation-time :before s12dui)
               (s12dui :overlap s12jm)
               (s12dui :overlap s12c)
               (s12c :overlap s12lf)
               (s12c :after s12f)
               (s12f :overlap s12ms)
               (s12f :overlap s12fy)
               (s12f :after s12yy)
               (s12yy :overlap s12yd)
               (s12yy :overlap s12tl)
               (s12yy :overlap s12lb)
               (s12yy :overlap s12yy2)
               (s12tl :overlap s12jy2)
               (s12tl :overlap s12yu)
               (document-creation-time :before s12rn)
               (document-creation-time :before s13c)
               (s13c :overlap s13id)
               (s13c :overlap s13ww)
               (s13c :overlap s13yi3)
               (s13id :overlap s13jj)
               (s13jj :overlap s13jg)
               (document-creation-time :before s13jgj))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2g)
            (author :full-affirmative s2p)
            (author :full-affirmative s2r)
            (author :full-affirmative s2i)
            (author :full-affirmative s2ob)
            (author :full-affirmative s2h1)
            (author :full-affirmative s2hs)
            (author :full-affirmative s3f)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4lz)
            (author :full-affirmative s4ls)
            (author :full-affirmative s4cl)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4ds)
            (author :full-affirmative s4sv)
            (author :full-affirmative s5t)
            (author :full-affirmative s5a)
            (author :full-affirmative s5h)
            (author :full-affirmative s5qd)
            (author :full-affirmative s5jb)
            (author :full-affirmative s5sy)
            (author :full-affirmative s6f)
            (author :full-affirmative s6i)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s7d2)
            (author :full-affirmative s9tie)
            (author :full-affirmative s9sb)
            (author :full-affirmative s9w)
            (author :full-affirmative s10pl)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10yj)
            (author :full-affirmative s10bd)
            (author :full-affirmative s10jsh)
            (author :full-affirmative s10fang)
            (author :full-affirmative s10xf)
            (author :full-affirmative s10xi)
            (author :full-affirmative s10sx)
            (author :full-affirmative s10zz)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10hd)
            (author :full-affirmative s10ff)
            (author :full-affirmative s11x)
            (author :full-affirmative s11jc)
            (author :full-affirmative s12dui)
            (author :full-affirmative s12jm)
            (author :full-affirmative s12c)
            (author :full-affirmative s12lf)
            (author :full-affirmative s12f)
            (author :full-affirmative s12ms)
            (author :full-affirmative s12fy)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12yd)
            (author :full-affirmative s12tl)
            (author :full-affirmative s12jy2)
            (author :full-affirmative s12yu)
            (author :full-affirmative s12yy2)
            (author :full-negative s12lb)
            (author :full-affirmative s13c)
            (author :full-affirmative s13jj)
            (author :full-affirmative s13jg)
            (author :full-affirmative s13id)
            (author :full-negative s13ww)
            (author :full-affirmative s13yi3))
    :coref ((s1q :same-entity s2q)
            (s1q :same-entity s4e)
            (s12zq :same-entity s13zk)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 发生-01 :place county; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77 ... (46 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; 观测-01 :aspect process; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 angle-quantity; angle-quantity; angle-quantity :quant 23.77; angle-quantity :unit 度; angle-quantity :mod None; None ... (40 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :ARG0 country-region; country-region; country-region :name name; name :op1 "台湾"; country-region :mod 全; 全; 发布-01 :mod 共; 共; 发布-01 :temporal and; date-entity :dayperiod 上午; date-entity :time "07:58:18"; date-entity :dayperiod 上午; date-entity :time "07:58:24"
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 造成-01 :ARG1 and; and; and :op1 罹难-01; 罹难-01 :ARG1 人; 罹难-01 :aspect performance; and :op2 受伤-01; 受伤-01 :ARG1 人; 受伤-01 :aspect performance; and :op3 留置-01 ... (36 more)
  you have, the gold does not: s4andx; s4andx :op1 造成-01; 地震 :mod 该; 该; 地震 :unit 次; 次; 造成-01 :ARG1 s4andx; s4andx; s4andx :op1 罹难-01; 罹难-01 :ARG0 人; s4andx :op2 受伤-01; 受伤-01 :ARG0 人; s4andx :op3 留置-01; s4andx :op4 失联-01 ... (38 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and; and :op1 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; and :op2 高铁; and :op3 系统; and :op2 启动-01; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; and :op2 疏运 ... (7 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-01; 停驶-01 :ARG1 None; None; None :op1 railway-line; None :op2 高铁; None :op3 系统; None :op1 接驳-01; 接驳-01 :mod 临时; None :op2 疏运-00; 疏运-00; 疏运-00 :ARG1 人潮; 疏运-00 :aspect performance; 停驶-01 :cause 适逢-01 ... (7 more)
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间; 地震 :quant 1 ... (4 more)
  you have, the gold does not: 发生-01 :place country-region; country-region; country-region :name name; 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 at-least; at-least; at-least :op1 seismic-quantity; seismic-quantity :unit 级; 级 ... (25 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; 中国 :part political-party; 中国; 委员 :place county; have-org-role-91 :aspect state; 贴出-01 :place platform; platform; platform :name name ... (23 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; person :mod political-party; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 county; name :op2 "县"; have-org-role-92 :ARG3 委员; 状况 :mod 自家; 自家; 贴出-01 :medium product; product; product :name name ... (30 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; identity-91 :mod 都 ... (40 more)
  you have, the gold does not: and :op1 consecutive; 网友 :mod 大批; 大批; and :op1 收-01; 收-01; 收-01 :ARG0 person; 收-01 :ARG1 礼; 礼; 收-01 :extent 手软-00; 手软-00; 收-01 :aspect performance; identity-91 :ARG1 thing; thing; thing :mod 都 ... (32 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city ... (8 more)
  you have, the gold does not: 议员 :mod government-organization; government-organization; government-organization :name name; name :op2 "议会"; 议员 :example None; None; None :name name; have-org-role-92 :ARG1 None; have-org-role-92; have-org-role-92 :ARG2 political-party; have-org-role-92 :ARG3 总召; 总召 :mod 党团; 捐出-01 :ARG0 议员; 捐出-01 :ARG1 and ... (11 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person; individual-person :name name ... (75 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 and; and :op1 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party; political-party :name name; have-org-role-92 :ARG3 委员; 委员; 委员 :mod 立法; 立法; and :op2 person ... (72 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 救灾; 是-01 :ARG2 心意; 心意 :quant 1; 是-01 :aspect state; and :op2 have-91 ... (6 more)
  you have, the gold does not: and :op1 None; None; None :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :aspect habitual; None :ARG2 心意; 心意 :quant 一; 一; None :mod 都; 都; None :aspect state ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 疏运(s5)); (author :full-affirmative 启动-01(s5)); (影响-01(s6) :after 封闭-01(s6)); (author :full-affirmative 封闭-01(s6)); (过去50年间(s7) :contained 发生-01(s7)) ... (46 more)
  you have, the gold does not: (date-entity(s1) :contained 发生-01(s1)); (显示-01(s2) :before 观测-01(s2)); (显示-01(s2) :before 观测-01(s2)); (present-reference :overlap 位于-01(s2)); (present-reference :overlap identity-91(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (document-creation-time :before 发布-01(s3)); (and(s3) :contained 发布-01(s3)); (date-entity(s4) :before 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (present-reference :overlap 严重-01(s4)); (author :full-affirmative 严重-01(s4)); (地震(s1) :same-entity 地震(s4)); (时(s5) :overlap 发生-01(s5)); (时(s5) :overlap 适逢-01(s5)); (启动-01(s5) :overlap 接驳-01(s5)); (启动-01(s5) :overlap 疏运-00(s5)); (author :full-affirmative 疏运-00(s5)); (封闭-01(s6) :before 影响-01(s6)); (发生-01(s7) :overlap 达到-01(s7)) ... (50 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; county :part 近海; county :name name; name; name :op1 "台湾"; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 近海 :part county; county :name None; None; None :op1 "台湾"; None :op2 "花莲"; None :op3 "县"; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time "07:58:09"
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; government-organization :name name; name; name :op1 "中央"; name :op2 "气象署"; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location ... (54 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :ARG0 government-organization; government-organization :name s2name; s2name; s2name :op1 "中央"; s2name :op2 "气象署"; 观测-01 :aspect process; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬 ... (48 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :ARG0 台; 台; 台 :mod 全; 全; 警报 :mod 国家; 国家; 警报 :mod 级; 级; 发布-01 :mod 共; 共; 发布-01 :mod 分别; 分别; 发布-01 :temporal and; date-entity :dayperiod 上午 ... (2 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 罹难-01 :aspect performance; 受伤-01 :ARG1 人; 受伤-01 :aspect performance; 留置-01 :aspect performance; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and ... (23 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :unit 次; 次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; 失联-01 :ARG0 人; 造成-01 :place 台; 台; 台 :mod 全; 全; date-entity :time "11:45"; and :op2 or ... (29 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; and; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; 停驶-01 :mod 全面; and :op2 启动-01; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and; and :op1 接驳-01; and :op2 疏运 ... (10 more)
  you have, the gold does not: consecutive; consecutive :mod 另外; 另外; consecutive :op1 停驶-01; railway-line :name None; None; None :op1 "台铁"; None :op2 "北回线"; 停驶-01 :manner 全面; 停驶-01 :cause 适逢-00; 适逢-00; 适逢-00 :ARG1 时段; 时段 :mod 通勤; 适逢-00 :temporal 时 ... (13 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: road :name name; name; name :op1 "中横公路"; road :name name; name; name :op1 "苏花公路"; road :name name; name; name :op1 "苏花改"
  you have, the gold does not: road :name None; None; None :op1 "中横公路"; None :op1 "苏花公路"; None :op1 "苏花改"; road :name None; road :name None
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; name; name :op1 "台湾"; 发生-01 :temporal 过去50年间 ... (9 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 at-least; at-least; at-least :op1 seismic-quantity; seismic-quantity :unit 级; 级; 发生-01 :ARG1 country; country; country :name None ... (25 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: and; and :op1 贴出-01; 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "傅崐萁"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party :name name; name ... (41 more)
  you have, the gold does not: s9and; s9and :op1 贴出-01; 贴出-01 :ARG0 person; person; person :name None; None; None :op1 "傅崐萁"; None :op1 "中国"; None :op2 "国民党"; None :op1 "花莲"; None :op2 "县"; None :op1 "Facebook"; None :op1 "徐榛蔚"; None :op1 "花莲" ... (44 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance ... (37 more)
  you have, the gold does not: 网友 :mod 大批; 大批; and :op1 收礼-00; 收礼-00; 收礼-00 :ARG1 手软-00; 手软-00; identity-91 :aspect state; 移除-01 :ARG0 person; person :name None; None; None :op1 "傅崐萁"; 移除-01 :mod 随后; 随后; 表示-01 :ARG0 person ... (30 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: person :name name; name; name :op1 "张维倩"; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-party :name name; name; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party ... (17 more)
  you have, the gold does not: person :name None; None; None :op1 "张维倩"; None :op1 "民主"; None :op2 "进步"; None :op3 "党"; None :ARG1 person; None; None :ARG2 political-party; political-party :name None; None :ARG3 总召; 总召 :mod 党团; 捐出-01 :ARG0 议员; 捐出-01 :mod 每人 ... (9 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; name; name :op1 "张启楷"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "台湾" ... (89 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 person; person :name None; None; None :op1 "王如意"; None :op1 "国会"; None :op1 "张启楷"; None :op1 "台湾"; None :op2 "民众"; None :op3 "党"; None :op1 "金门"; None :op2 "县"; None :op1 "柯文哲" ... (97 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: person :name name; name; name :op1 "张启楷"; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person :mod "每个"; person :unit 个; 个; 节骨眼 :op1 救灾; 救灾; 是-01 :ARG2 心意; 心意 :quant 1 ... (10 more)
  you have, the gold does not: person :name None; None; None :op1 "张启楷"; None :op1 "台湾"; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 节骨眼 :mod 这; 这; 节骨眼 :mod 救灾-01 ... (27 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 疏运(s5)); (author :full-affirmative 适逢-01(s5)); (author :full-affirmative 启动-01(s5)) ... (46 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (显示-01(s2) :overlap 观测-01(s2)); (显示-01(s2) :overlap 观测-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap have-source-91(s2)); (present-reference :overlap 位于-01(s2)); (present-reference :overlap have-mod-91(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (author :full-affirmative have-mod-91(s2)); (author :full-affirmative have-source-91(s2)); (地震(s1) :same-entity 地震(s2)); (document-creation-time :before 期间(s3)); (date-entity(s3) :contained 发布-01(s3)); (date-entity(s3) :contained 发布-01(s3)); (date-entity(s4) :contained 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-00(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)) ... (73 more)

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
