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

- One graph per sentence, with a single root. Never put a second top-level graph, a stray `:mod (...)` outside the root, or a `multi-sentence` inside one sentence: if a sentence holds several clauses, join them with `and`, `consecutive`, `but-91` and so on. Every concept needs its own variable: write `:mod (s2x / 人道主义)`, `:temporal (s3x / 事先)`, `:manner (s4x / 立刻)`, never `:mod 人道主义`. The only bare values are numbers, strings, `-` and `umr-unknown`.
- Do not use `:domain`, `:poss`, `:location` or `:quote-of`. Do not put `:modal-strength` on nodes in the graph; modal strength goes only in the document-level `:modal` triples.
- Possession ("X 的 Y"): the gold usually writes the possessed noun as the parent with `:possessor-of`: `(车队 :possessor-of (世界中央厨房))`, `(汽车 :possessor-of org)`, `(家属 :possessor-of 工作者)`, `(遗体 :possessor-of 人员)`, `(安全 :possessor-of 人员)`, `(特征 :possessor-of 以色列)`, `(国防军 :possessor-of 以色列)`.
- Part and whole as written in the gold: the smaller thing is the parent, and the larger area or group is its `:part` child, nested.
  - 加沙地带中部城市代尔拜莱赫 → `(city 代尔拜莱赫 :part (中部 :part (加沙地带)))`
  - 加沙南部的医院 → `(医院 :part (南部 :part 加沙))`
  - 车队的7名工作者 → `(工作者 :part 车队)`
  - 北部港口 → `(港口 :part (北部 :part 加沙地带))`
- Membership and office:
  - Members or officials of an organization → have-org-role-92 :ARG2 org, not `:part-of` or `:mod`.
  - 国际法院法官, 联合国观察员 → `(法官 :ARG3-of (have-org-role-92 :ARG2 org))`.
  - 哈马斯成员 → `(成员 :ARG1-of (have-org-role-92 :ARG2 哈马斯))`.
  - In have-org-role-92 and have-rel-role-92 the person is ARG1. Do not add `:ARG0`.
- Named-entity types used by the gold:
  - 世界中央厨房 → international-organization. Any 联合国 body (联合国国际法院, UNRWA, OCHA) → international-organization.
  - Gaza (加沙, 加沙地带) → local-region.
  - Armed groups (以色列国防军, 哈马斯, 英国皇家海军陆战队) → armed-organization. Write 以色列国防军 as `(armed-organization :name "国防军" :possessor-of (country 以色列))`.
  - 以军 → `(军队 :possessor-of (country 以色列))`.
  - A hospital name → facility.
  - 东部 as a region → country-region.
  - 国会 → government-organization.
  - Never use the general types `organization`, `location` or `geographic-entity` when a narrower type fits.
  - Nationality modifiers: 澳大利亚籍 and the countries of 国籍 are `nationality`. "巴勒斯坦 雇员/人" took `country`.
- Names: one `:opN` per token of the text, punctuation tokens included: 何塞 · 安德烈斯 → :op1 "何塞" :op2 "·" :op3 "安德烈斯"; 以色列 — 哈马斯 战争 → four ops.
  - Quoted descriptive labels are plain concepts, not names: 去冲突地带, 人道主义援助可用道路.
  - A parenthetical abbreviation or English gloss is `:ARG1-of (identity-91 :ARG2 (ocha))`, lower-case and hyphenated (deconflicted-zone). After 简称 use 简称-01 :ARG2 (unrwa).
- Concepts are the words as the text segments them. Keep compounds whole: 刻有-01, 贴出-01, 捐出-01, 收礼-01, 印有-01, 长达-01, 写道-01, 致力于-01, 不治身亡-01, 营养不良-01, 原居国.
- Chinese verb senses: look the word up before writing `-00`. Event nouns also take a sense: 空袭-01, 袭击-01, 援助-01, 救援-01, 行动-01, 裁决-01, 事发-01, 工作-01, 武装-01. Many other words have a -01 sense too, e.g. 罹难-01, 受伤-01, 投产-01, 头戴-01, 留置-01, 失联-01, 半倒-01, 适逢-01, 散落-01, 移除-01, 指出-01, 开火-01, 投诉-01, 表示-01, 饶恕-01. If a word is really missing from PropBank, the gold often uses the bare word with no sense number (观测, 争议, 流通, 疏运, 惜福, 区别).
- Some senses and argument numbers from PropBank and the gold:
  - 发生-01: the event is ARG0, the place is ARG1.
  - 罹难-01 and 身亡-01: the dead person is ARG0.
  - 死亡-01: the dead person is ARG1, the cause is ARG0.
  - 来自-01: `person :ARG0-of (来自-01 :ARG1 country)`.
  - 离-02 (X 离 Y N米): ARG0 X, ARG1 Y, ARG2 the distance-quantity.
  - 运-02: ARG2 destination, ARG3 origin. 运回-01 :ARG2 destination.
  - 移动-01 :ARG2 the destination.
  - 要求-02: ARG1 the person asked, ARG2 the thing demanded.
  - 作为-02 (将 A 作为 B): ARG0 A, ARG1 B.
  - 想 办法 ("figure out a method"): 想-04 :ARG1 办法.
  - 方便-01: ARG0 the person helped, ARG1 the activity (是为了方便人们购买 → 方便-01 :ARG0 人们 :ARG1 购买-01).
  - 有限-01: ARG0 the thing described.
  - 少-01: ARG1 what is few.
- Adjectives used as predicates (有限, 少, 不同, 离谱, 薄, 别具一格, 严重) are the predicate itself (`-01` if PropBank has it), with the subject as ARG0 or ARG1. Do not wrap them in have-mod-91. 非常/很/太 become `:degree intensifier` (or the word itself).
- Copulas and light verbs:
  - "X 是指 Y", "X 是 Y", "X 为 Y" (equating two referents) → identity-91 :ARG1 X :ARG2 Y, not 指-01 or 为-01.
  - 进行 + an event noun (连续进行的空袭, 进行影像分析) → the event noun alone is the predicate.
  - Keep 予以-01 :ARG1 反击-01, 获-01 (获…指定), 发动-01 :ARG1 袭击-01, 用于-01, 用以-01 and 位于-01 as predicates.
- "X 是 由 … 设计 … 的 一种 金币" (the predicate noun only restates the subject's category): make the verb of the relative clause the root, with X as its argument, and add no identity-91.
- Subsets:
  - 其中27人为儿童 → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 儿童))))`.
  - 遇难者中1人…，1人…，另外3人… → `include-91 :ARG1 (and :op1 (person …) :op2 …) :ARG2 遇难者`.
  - …等缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 event))`.
- Possession and existence:
  - 这种硬币存在多种版本 and "X 具有/有 Y" (possession) → have-91 :ARG1 X :ARG2 Y.
  - 具有…特征 → exist-91 :ARG1 X :ARG2 特征.
- Cause:
  - 致使/导致 when the result clause is the point → `have-cause-91 :ARG1 result :ARG2 cause` (这场袭击致使…身亡 → have-cause-91 :ARG1 身亡-01 :ARG2 袭击-01).
  - 由于…缘故 → `:cause`.
  - Drop 全员.
- Number + unit + noun: put `:quant` and `:unit` directly on the noun. This includes measures: 340 公吨 粮食 → `(粮食 :quant 340 :unit "公吨")`, and "3 美元 金币" → `(金币 :quant 3 :unit (美元))`. Use a `*-quantity` concept only for a free-standing amount or measure: a distance in 离…900米 / 长达2.43公里, a 5.6 万元 total, a 15.5 千米 depth, 7.2 级 as seismic-quantity.
- 约 N → `:quant (约 :op1 N)`, never `:mod 约`.
- Classifiers are always `:unit`:
  - 7 名 工作者 → :quant 7 :unit 名
  - 一辆货车 → :quant 1 :unit 辆
  - 第一辆汽车 → `:ord (ordinal-entity :value 1 :unit 辆)`
  - 这种金币 → 金币 :mod 这 :unit 种
  - 多种办法 → 办法 :quant 多 :unit 种
  - 2 则警报 → :quant 2 :unit 则
  - 一份心意 → :quant 1 :unit 份
  - 3 次 空袭 → `:frequency 3 :unit (次)`
- 银质/铜质 ("made of silver/copper") → `:material`.
- Locative and temporal nouns used like prepositions are concepts with `:op1`. Never use English `after`/`before`, and never relative-position:
  - X 后 → `:temporal (后 :op1 X)`
  - 此后 → `(后 :op1 (此))`
  - X 前 → `(前 :op1 X)`
  - X 时 / 在 X 时 → `(时 :op1 X)`
  - X 中 → `(中 :op1 X)`
  - X 期间 → `(期间 :op1 X)`
  - 截至 DATE → `(截至 :op1 date-entity)`
  - 至 DATE → `(至 :op1 date-entity)`
  - 事发前3天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`
  - 两年后 → `(后 :op1 (两年))`
- Dates and times:
  - Attach a date-entity with `:temporal` (the gold also uses `:time`).
  - Write clock times like `:time "7h58m09s"`.
  - Put 上午 as `:mod (上午)` on the event. 晚 is `:dayperiod (晚)`.
  - 立刻, 随即 and 当时 are `:temporal (…)`, not `:manner`. 今后, 次年 and 过往 also take `:temporal`.
- Discourse connectives. The annotator kept writing and-but and and-contrast: never use them for 但, 而 or 则.
  - 但/但是, including 虽然…但 → but-91, written with `:ARG1` and `:ARG2` (the gold also writes `:op1`/`:op2`).
  - 即使…还是 → but-91 :ARG1 (the 即使 clause) :ARG2 (the main clause). Do not use have-concession-91.
  - 而/则 contrasting two parallel facts → contrast-91.
  - 不是…而是 → and-but.
  - A sequence of events (…，随后…; 尔后; 在…后…，…; X, Y 随即反击, war broke out) → `consecutive`, with the ops in time order. The gold uses it often.
  - Plain coordination → `and`.
- Sources and quotes:
  - 根据 X / 根据 X 的说法 → `:ARG1-of (have-source-91 :ARG2 X)` on the clause, not 根据-01.
  - 据 X 报告 → 报告-01 as the root.
  - Quoted content after 写道 or 称: link it with `:quote` to the reporting event.
- Do not add arguments the sentence leaves unexpressed (pro-drop agents of 暂停, 确保, 使用, 发行, 保证, 展开 and similar). Use a re-entrancy only where the same participant is overtly shared.
- Aspect:
  - Completed past events, including 想办法 and 生产 over a span, are performance.
  - Properties, descriptions and relative-clause modifiers (持有, 位于, 用于) are state.
  - Repeated or general events are habitual.
  - Ongoing efforts such as 逃命, 行驶 and planned 供应 are endeavor.
  - 援助/救援 used as modifiers are process.
  - Use activity only for a past event that is ongoing and unbounded.
- Modal triples. Both runs broke these rules; follow them strictly:
  - Attach every event directly to author: `(author :full-affirmative X)`. This includes events inside reported speech, quotations, demands (要求), plans, purpose clauses and what a speaker claims (坚持, 称, 以为).
  - Negated events (不 / 没 / 没有 / 再也没有 / 不受阻碍) are `(author :full-negative X)`, even inside a quote.
  - Never write a triple whose first element is an event, such as `(s3b :full-affirmative s3e)` or `(s8r :partial-affirmative s8t)`, and never make speakers the conceivers.
- Temporal triples:
  - Past events: `(document-creation-time :before X)`.
  - Descriptions that still hold now (a coin's design, existing versions, where a person comes from): `(present-reference :overlap X)`.
  - Within a sentence, relate events to each other with `:after` / `:before` / `:overlap`. Leave out triples you are unsure of.
- Coreference: the gold keeps very few links, about 5–10 per document, mostly the same event mentioned again (空袭 … 这场袭击 … 本次空袭; 事发 in later sentences). Do not link every repeated organization or vehicle mention. Never link a node to itself, and never list a triple twice.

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
(s1a / and
    :op1 (s1d / 设计-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
            :ARG1-of (s1h / have-org-role-92
                :ARG2 (s1o / government-organization
                    :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
                :ARG3 (s1e / 雕刻师
                    :mod (s1s / 首席))))
        :ARG1 (s1c / 金币
            :quant 3
            :unit (s1u / 美元)
            :ARG1-of (s1i / identity-91
                :ARG2 (s1g / three-dollar-piece)))
        :aspect performance)
    :op2 (s1r / 获得-01
        :ARG0 s1c
        :ARG1 (s1z / 授权-01
            :ARG1 s1c
            :aspect performance)
        :temporal (s1t / date-entity
            :year 1853
            :month 2
            :day 21)
        :aspect performance)
    :op3 (s1m / 生产-01
        :ARG1 s1c
        :temporal (s1v / date-interval
            :op1 (s1y1 / date-entity :year 1854)
            :op2 (s1y2 / date-entity :year 1889))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2f / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2t / 头像
            :mod (s2g / 自由女神)
            :ARG1-of (s2w / 头戴-01
                :ARG0 s2g
                :ARG1 (s2h / 头饰
                    :mod (s2q / 公主
                        :mod (s2y / 原住民
                            :mod (s2m / place :name (s2n / name :op1 "美洲"))))
                    :aspect state)
                :aspect state))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2z / 中间
            :part (s2b / 背面
                :part-of s2c))
        :ARG2 (s2d / and
            :op1 (s2v / 面值)
            :op2 (s2e / 年份))
        :aspect state)
    :op3 (s2x / exist-91
        :ARG1 (s2r / 周围)
        :ARG2 (s2h2 / 花环
            :ARG1-of (s2o / 组成-01
                :ARG2 (s2l / and
                    :op1 (s2c1 / 玉米)
                    :op2 (s2c2 / 小麦)
                    :op3 (s2c3 / 棉花)
                    :op4 (s2c4 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3s / 授权-02
    :ARG0 (s3g / government-organization
        :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG2 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3y / 银质)
            :quant 3
            :unit (s3u / 美分))
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3x / 需要-04
        :polarity -
        :ARG0 (s3p / 人们)
        :ARG1 (s3e / 使用-01
            :ARG0 s3p
            :ARG1 (s3b / 分币
                :material (s3t / 铜质)
                :ARG0-of (s3w / 不得人心
                    :degree (s3k / intensifier)
                    :aspect state))
            :aspect performance)
        :temporal (s3m / 今后)
        :temporal (s3o / 时
            :op1 (s3q / 购买-01
                :ARG0 s3p
                :ARG1 (s3z / 邮票
                    :quant 3
                    :unit (s3u2 / 美分))
                :aspect performance))
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4n / name :op1 "国会"))
    :ARG1 (s4f / 法案
        :ARG0-of (s4s / 授权-02
            :ARG2 (s4i / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect performance)
            :aspect performance))
    :temporal (s4h / 后
        :op1 (s4y / 两年))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :mod (s5p / 部分))
    :ARG1 (s5c / 金币
        :mod (s5z / 这)
        :unit (s5k / 种)
        :purpose (s5f / 方便-01
            :ARG0 (s5h / 人们)
            :ARG1 (s5b / 购买-01
                :ARG0 s5h
                :ARG1 (s5y / 邮票)
                :degree (s5d / 大量)
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6t / 想-04
    :ARG0 (s6p / person
        :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6m / 办法
        :quant 多
        :unit (s6u / 种))
    :temporal (s6s / 时
        :op1 (s6d / 设计-01
            :ARG0 s6p
            :ARG1 (s6c / 金币)
            :aspect performance))
    :purpose (s6q / 确保-01
        :ARG1 (s6h / have-91
            :ARG1 (s6a / and
                :op1 (s6x / 新币)
                :op2 (s6y / 金币
                    :quant 2.5
                    :unit (s6u2 / 美元)))
            :ARG2 (s6b / 区别
                :mod (s6k / 显著))
            :aspect state)
        :manner (s6e / and-but
            :op1 (s6w / 薄
                :ARG0 (s6z / 坯饼
                    :ARG1-of (s6v / 采用-01
                        :aspect state))
                :degree (s6g / 更)
                :aspect state)
            :op2 (s6j / 别具一格
                :ARG0 (s6o / 图案
                    :ARG1-of (s6l / 设计-01
                        :aspect performance))
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (s7c / 金币
            :quant (s7m / more-than :op1 100000)
            :unit (s7u / 枚))
        :temporal (s7y / 年
            :ord (s7r / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 s7c
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7d / 程度
            :mod (s7f / 流通-01
                :ARG0 s7c
                :aspect habitual)
            :possessor-of s7c)
        :degree (s7i / intensifier)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :polarity -
            :ARG0 (s8d / 地区
                :mod (s8p / 部分)
                :part (s8x / 西岸
                    :part (s8m / country :name (s8n / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :aspect habitual)
        :op2 (s8u / 使用-01
            :ARG0 s8d
            :ARG1 (s8k / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :aspect habitual))
    :ARG2 (s8c / and
        :op1 (s8f / 不同-01
            :ARG0 (s8q / 情况
                :part (s8e / 东部))
            :degree (s8t / 截然)
            :aspect state)
        :op2 (s8h / 难得
            :ARG1 (s8i / 金币
                :quant 3
                :unit (s8v / 美元))
            :place (s8w / 中
                :op1 (s8r / 交易
                    :mod (s8s / 商品)
                    :part (s8e2 / 东部)))
            :temporal (s8o / 后
                :op1 (s8l / 陷入-01
                    :ARG0 (s8ec / 经济)
                    :ARG1 (s8dd / 动荡)
                    :cause (s8bb / 爆发-01
                        :ARG1 (s8ww / 内战)
                        :aspect performance)
                    :aspect performance))
            :degree (s8ba / 基本上)
            :aspect habitual)
        :op3 (s8ch / 出现-01
            :polarity -
            :ARG1 (s8cl / 流通-01
                :ARG0 s8i
                :mod (s8lg / 大范围)
                :aspect habitual)
            :temporal (s8th / 后
                :op1 (s8ths / 此))
            :aspect habitual)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name :op1 "国会"))
        :ARG1 (s9s / 授权-02
            :ARG2 (s9f / 发行-01
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10h / have-91
        :ARG1 (s10c / 硬币
            :mod (s10z / 这)
            :unit (s10k / 种))
        :ARG2 (s10v / 版本
            :quant 多
            :unit (s10u / 种)
            :mod (s10y / 年份)
            :ARG1-of (s10i / include-91
                :ARG2 (s10m / 版本
                    :quant 许多
                    :ARG1-of (s10s / 少-01
                        :ARG1 (s10q / 铸造量)
                        :degree (s10d / intensifier)
                        :aspect state))))
        :aspect state)
    :ARG2 (s10r / 罕见
        :ARG0 (s10p / 品种
            :ARG1-of (s10e / identity-91
                :ARG2 (s10x / 版
                    :name (s10n / name :op1 "1870-S")
                    :ARG1-of (s10t / 打造-01
                        :ARG0 (s10o / government-organization
                            :name (s10n2 / name :op1 "旧金山" :op2 "铸币局"))
                        :temporal (s10dt / date-entity :year 1870)
                        :aspect performance)
                    :ARG1-of (s10f / 确认-01
                        :ARG1 (s10w / 存在-01
                            :ARG1 (s10y2 / 版
                                :quant 1
                                :unit (s10u2 / 枚)
                                :mod (s10j / 仅有))
                            :aspect state)
                        :aspect performance))))
        :degree (s10g / 最)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1r)
               (document-creation-time :before s1m)
               (present-reference :overlap s2k)
               (present-reference :overlap s2i)
               (present-reference :overlap s2x)
               (document-creation-time :before s3s)
               (document-creation-time :before s3f)
               (s3s :before s3q)
               (document-creation-time :before s4t)
               (document-creation-time :before s4i)
               (s3s :before s4t)
               (document-creation-time :before s5r)
               (document-creation-time :before s6t)
               (document-creation-time :before s6d)
               (document-creation-time :before s7t)
               (s7t :before s7o)
               (document-creation-time :before s8l)
               (s8l :before s8h)
               (s8bb :before s8l)
               (document-creation-time :before s9t)
               (document-creation-time :before s9z)
               (s9t :before s9z)
               (document-creation-time :before s10t)
               (present-reference :overlap s10h))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1r)
            (author :full-affirmative s1z)
            (author :full-affirmative s1m)
            (author :full-affirmative s2k)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s2x)
            (author :full-affirmative s2o)
            (author :full-affirmative s3s)
            (author :full-affirmative s3f)
            (author :full-negative s3x)
            (author :full-affirmative s3e)
            (author :full-affirmative s3q)
            (author :full-affirmative s3w)
            (author :full-affirmative s4t)
            (author :full-affirmative s4s)
            (author :full-affirmative s4i)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6t)
            (author :full-affirmative s6d)
            (author :full-affirmative s6q)
            (author :full-affirmative s6h)
            (author :full-affirmative s6w)
            (author :full-affirmative s6v)
            (author :full-affirmative s6j)
            (author :full-affirmative s6l)
            (author :full-affirmative s7o)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f)
            (author :full-negative s8j)
            (author :full-affirmative s8u)
            (author :full-affirmative s8f)
            (author :full-affirmative s8h)
            (author :full-affirmative s8l)
            (author :full-affirmative s8bb)
            (author :full-negative s8ch)
            (author :full-affirmative s8cl)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9s)
            (author :full-affirmative s9f)
            (author :full-affirmative s10h)
            (author :full-affirmative s10s)
            (author :full-affirmative s10r)
            (author :full-affirmative s10t)
            (author :full-affirmative s10f)
            (author :full-affirmative s10w))
    :coref ((s1c :same-entity s4c)
            (s4c :same-entity s5c)
            (s3f :same-event s4i)
            (s4s :same-event s9s)))

Two things in this annotation are wrong, and some choices are uncertain.

- **Dangling variable:** the document-level triple `(document-creation-time :before s10t)` points to `s10t`, which is the 打造-01 node. It should be `s10t` only if that is the event I meant, and I didn't check.
- **Unchecked guidelines:** I ran only one search, on aspect. The other constructions, such as the `but-91` and `include-91` structures in sentences 7, 8 and 10, follow the specification sheet and my notes without a guidelines lookup. The `and-but` in sentence 6 is a judgment call.
- **Coreference:** the coref links, especially `(s3f :same-event s4i)` and `(s4s :same-event s9s)`, are guesses. Those mentions could instead be distinct events.

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1d / 设计-01
        :ARG0 (s1p / person
            :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
            :ARG1-of (s1h / have-org-role-92
                :ARG2 (s1g / government-organization
                    :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
                :ARG3 (s1e / 雕刻师
                    :mod (s1s / 首席))))
        :ARG1 (s1c / 金币
            :quant 3
            :unit (s1u / 美元)
            :ARG1-of (s1i / identity-91
                :ARG2 (s1t / three-dollar-piece)))
        :aspect performance)
    :op2 (s1r / 获得-01
        :ARG1 (s1q / 授权-01
            :aspect performance)
        :temporal (s1d2 / date-entity :year 1853 :month 2 :day 21)
        :aspect performance)
    :op3 (s1m / 生产-01
        :ARG1 s1c
        :temporal (s1j / date-interval
            :op1 (s1y1 / date-entity :year 1854)
            :op2 (s1y2 / date-entity :year 1889))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2z / 正面
            :part (s2b / 硬币))
        :ARG2 (s2t / 头像
            :possessor-of (s2f / 女神
                :mod (s2f2 / 自由)
                :ARG0-of (s2w / 头戴-01
                    :ARG1 (s2h / 头饰
                        :mod (s2g / 公主)
                        :mod (s2y / 原住民
                            :mod (s2m / 美洲)))
                    :aspect state)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2mid / 中间
            :part (s2bk / 背面
                :part s2b))
        :ARG2 (s2c / and
            :op1 (s2v / 面值)
            :op2 (s2yr / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2ar / 周围
            :part s2bk)
        :ARG2 (s2wr / 花环
            :ARG1-of (s2z2 / 组成-01
                :ARG0 s2wr
                :ARG1 (s2d / and
                    :op1 (s2c1 / 玉米)
                    :op2 (s2c2 / 小麦)
                    :op3 (s2c3 / 棉花)
                    :op4 (s2c4 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3s / 授权-02
    :ARG0 (s3g / government-organization
        :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG2 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3y / 银)
            :quant 3
            :unit (s3u / 美分))
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3x / 需要-04
        :polarity -
        :ARG0 (s3r / 人们)
        :ARG1 (s3us / 使用-01
            :ARG1 (s3q / 分币
                :material (s3cu / 铜)
                :mod (s3b / 不得人心
                    :degree intensifier))
            :aspect habitual)
        :temporal (s3j / 今后)
        :temporal (s3t / 时
            :op1 (s3p / 购买-01
                :ARG0 s3r
                :ARG1 (s3m / 邮票
                    :quant 3
                    :unit (s3u2 / 美分))
                :aspect habitual))
        :aspect habitual)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4n / name :op1 "国会"))
    :ARG1 (s4l / 法案
        :ARG0-of (s4a / 授权-02
            :ARG2 (s4f / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect performance)
            :aspect performance))
    :temporal (s4h / 后
        :op1 (s4y / 两年))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :quant 部分)
    :ARG1 (s5h / have-purpose-91
        :ARG1 (s5c / 金币
            :mod (s5d / 这)
            :unit (s5k / 种))
        :ARG2 (s5f / 方便-01
            :ARG0 (s5p / 人们)
            :ARG1 (s5b / 购买-01
                :ARG0 s5p
                :ARG1 (s5m / 邮票
                    :mod (s5l / 大量))
                :aspect habitual)
            :aspect habitual)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6t / 想-04
        :ARG0 (s6l / person
            :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6m / 办法
            :quant 多
            :unit (s6k2 / 种))
        :temporal (s6w / 时
            :op1 (s6d / 设计-01
                :ARG0 s6l
                :ARG1 (s6c / 金币)
                :aspect performance))
        :purpose (s6q / 确保-01
            :ARG1 (s6r / 区别-01
                :ARG0 (s6x / 币
                    :mod (s6y / 新))
                :ARG1 (s6g / 金币
                    :quant 2.5
                    :unit (s6u / 美元))
                :degree intensifier
                :aspect state)
            :aspect performance)
        :aspect performance)
    :op2 (s6b / and
        :op1 (s6o / 薄-01
            :ARG0 (s6p / 坯饼
                :ARG1-of (s6z / 采用-01
                    :aspect state))
            :degree intensifier
            :aspect state)
        :op2 (s6j / 别具一格-01
            :ARG0 (s6k / 图案
                :ARG1-of (s6e / 设计-01
                    :aspect performance))
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7p / 出产-01
        :ARG1 (s7e / 金币
            :quant (s7m / more-than :op1 100000)
            :unit (s7u / 枚))
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 (s7c / 金币)
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7f / 流通-01
            :ARG0 s7e
            :aspect state)
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :polarity -
            :ARG0 (s8r / 地区
                :quant 部分
                :part (s8w / 西岸
                    :part (s8u / country
                        :name (s8n3 / name :op1 "美国"))))
            :ARG1 (s8p / 纸币)
            :aspect habitual)
        :op2 (s8s / 使用-01
            :ARG0 s8r
            :ARG1 (s8x / and
                :op1 (s8k / 金币)
                :op2 (s8y / 银币))
            :aspect habitual))
    :ARG2 (s8c / and
        :op1 (s8d / 不同-01
            :ARG0 (s8q / 情况
                :part (s8e / country-region
                    :name (s8n / name :op1 "东部")))
            :degree intensifier
            :aspect state)
        :op2 (s8h / 难得一见
            :ARG0 (s8g / 金币
                :quant 3
                :unit (s8m / 美元))
            :temporal (s8z / 中
                :op1 (s8t / 交易
                    :mod (s8sp / 商品)
                    :part s8e))
            :temporal (s8af / 后
                :op1 (s8f / 陷入-01
                    :ARG0 (s8ec / 经济)
                    :ARG1 (s8dd / 动荡)
                    :cause (s8bf / 爆发-01
                        :ARG1 (s8w2 / 内战)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :op3 (s8o / 出现-01
            :polarity -
            :ARG1 (s8l / 流通-01
                :ARG0 s8g
                :mod (s8dg / 大范围))
            :temporal (s8v / 后
                :op1 (s8th / 此))
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name :op1 "国会"))
        :ARG1 (s9s / 授权-02
            :ARG2 (s9f / 发行-01
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10e / 存在-01
        :ARG0 (s10c / 硬币
            :mod (s10d / 这))
        :ARG1 (s10v / 版本
            :quant 多
            :unit (s10u / 种)
            :mod (s10y / 年份)
            :ARG2-of (s10i / include-91
                :ARG1 (s10v2 / 版本
                    :quant 许多)))
        :aspect state)
    :op2 (s10b / but-91
        :ARG1 (s10s / 少-01
            :ARG1 (s10z / 铸造量
                :possessor-of s10v2)
            :degree intensifier
            :aspect state)
        :ARG2 (s10r / 罕见-01
            :ARG0 (s10p / 品种
                :ARG1-of (s10id / identity-91
                    :ARG2 (s10x / 版
                        :name (s10n / name :op1 "1870-S")
                        :ARG1-of (s10m / 打造-01
                            :ARG0 (s10g / government-organization
                                :name (s10n2 / name :op1 "旧金山" :op2 "铸币局"))
                            :temporal (s10t / date-entity :year 1870)
                            :aspect performance)))
                :ARG1-of (s10q / 确认-01
                    :ARG1 (s10ex / 存在-01
                        :ARG1 (s10o / 版
                            :quant 1
                            :unit (s10k / 枚)
                            :mod (s10j / 仅))
                        :aspect state)
                    :aspect performance))
            :degree intensifier
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1r)
               (document-creation-time :before s1m)
               (present-reference :overlap s2k)
               (present-reference :overlap s2w)
               (present-reference :overlap s2i)
               (present-reference :overlap s2e)
               (present-reference :overlap s2z2)
               (document-creation-time :before s3s)
               (document-creation-time :before s3f)
               (s3s :before s3x)
               (s3x :overlap s3p)
               (s3x :overlap s3us)
               (s3s :after s4t)
               (document-creation-time :before s4t)
               (document-creation-time :before s4a)
               (document-creation-time :before s4f)
               (present-reference :overlap s5r)
               (present-reference :overlap s5h)
               (s5h :overlap s5f)
               (s5f :overlap s5b)
               (document-creation-time :before s6t)
               (s6t :overlap s6d)
               (s6t :before s6q)
               (s6q :overlap s6r)
               (document-creation-time :before s6o)
               (document-creation-time :before s6j)
               (document-creation-time :before s7t)
               (s7t :before s7p)
               (document-creation-time :before s7l)
               (document-creation-time :before s8j)
               (document-creation-time :before s8s)
               (document-creation-time :before s8d)
               (document-creation-time :before s8h)
               (s8f :before s8h)
               (s8bf :before s8f)
               (s8f :before s8o)
               (document-creation-time :before s8o)
               (document-creation-time :before s9t)
               (document-creation-time :before s9z)
               (s9t :before s9z)
               (present-reference :overlap s10e)
               (present-reference :overlap s10s)
               (present-reference :overlap s10r)
               (document-creation-time :before s10m)
               (present-reference :overlap s10q))
    :modal ((root :modal author)
            (author :full-affirmative s1d)
            (author :full-affirmative s1r)
            (author :full-affirmative s1q)
            (author :full-affirmative s1m)
            (author :full-affirmative s2k)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2z2)
            (author :full-affirmative s3s)
            (author :full-affirmative s3f)
            (author :full-negative s3x)
            (author :full-negative s3us)
            (author :full-affirmative s3p)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5h)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6t)
            (author :full-affirmative s6d)
            (author :full-affirmative s6q)
            (author :full-affirmative s6r)
            (author :full-affirmative s6o)
            (author :full-affirmative s6z)
            (author :full-affirmative s6j)
            (author :full-affirmative s6e)
            (author :full-affirmative s7p)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f)
            (author :full-negative s8j)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8h)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bf)
            (author :full-negative s8o)
            (author :full-affirmative s8l)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9s)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10s)
            (author :full-affirmative s10r)
            (author :full-affirmative s10m)
            (author :full-affirmative s10q)
            (author :full-affirmative s10ex))
    :coref ((s1c :same-entity s7c)
            (s7c :same-entity s9c)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (10 more)
  you have, the gold does not: and; and :op1 设计-01; 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; name :op2 "铸币局"; have-org-role-92 :ARG3 雕刻师 ... (20 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 女神; 女神 :mod 自由; 自由; 头戴-01 :ARG0 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 美洲; 刻有-01 :place 正面 ... (15 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 自由女神; 自由女神; 头戴-01 :ARG1 头像; 头戴-01 :ARG0 自由女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod place; place; place :name name; name; name :op1 "美洲"; 头饰 :aspect state ... (14 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; 授权-01 :ARG1 发行-01; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 需要-01 :ARG1 使用-01; 分币 :mod 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 购买-01 :temporal 今后; 购买-01 :aspect activity
  you have, the gold does not: 授权-02; 授权-02 :ARG0 government-organization; 授权-02 :ARG2 发行-01; 授权-02 :temporal date-entity; 授权-02 :purpose 需要-04; 需要-04; 需要-04 :polarity -; 需要-04 :ARG0 人们; 需要-04 :ARG1 使用-01; 使用-01 :ARG0 人们; 不得人心 :ARG0 分币; 不得人心 :degree intensifier; intensifier; 不得人心 :aspect state ... (6 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 发行-01 :manner 授权-01; 授权-01; 授权-01 :ARG0 法案; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-02 :ARG0 法案; 授权-02; 授权-02 :ARG2 发行-01; 授权-02 :aspect performance; 通过-01 :temporal 后; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; identity-91 :purpose 方便-01; 购买-01 :mod 大量; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 认为-01 :ARG1 金币; 金币 :purpose 方便-01; 购买-01 :ARG0 人们; 购买-01 :degree 大量; 购买-01 :aspect habitual; 方便-01 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; exist-91 :ARG2 区别; 确保-01 :aspect state; 多; identity-91 :ARG1 办法; identity-91; identity-91 :ARG2 and; and ... (12 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 想-04 :temporal 时; 设计-01 :aspect performance; 想-04 :purpose 确保-01; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 and; have-91 :ARG2 区别; have-91 :aspect state; 确保-01 :manner and-but; and-but; and-but :op1 薄 ... (17 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant more-than; more-than; more-than :op1 100000; 金币 :unit 枚; 金币 :possessor 程度; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币; 流通-01 :aspect habitual ... (2 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; country :part 西岸; 接受-01 :aspect state; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name ... (28 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 地区 :part 西岸; 西岸 :part country; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :aspect habitual; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :part 东部; 东部; 不同-01 :degree 截然 ... (31 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 中止-01 :ARG1 授权-01; 授权-01; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 中止-01 :ARG1 授权-02; 授权-02; 授权-02 :ARG2 发行-01; 发行-01 :aspect performance; 授权-02 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and; and :op1 have-91; 年份 :mod 多种; 多种; and :op2 少-01; 铸造量 :possessor 版本; 许多; 版本 :mod 其中; 其中; but-91 :op2 and; and; and :op1 identity-91; 品种 :mod 罕见 ... (19 more)
  you have, the gold does not: but-91 :ARG1 have-91; 版本 :quant 多; 版本 :unit 种; 种; include-91 :ARG1 版本; include-91; include-91 :ARG2 版本; 少-01 :ARG1 版本; 少-01 :degree intensifier; intensifier; but-91 :ARG2 罕见; 罕见 :ARG0 品种; identity-91 :ARG2 版; 版 ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (金币(s1) :same-entity 硬币(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (38 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (document-creation-time :before 获得-01(s1)); (document-creation-time :before 生产-01(s1)); (author :full-affirmative 授权-01(s1)); (present-reference :overlap exist-91(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before 授权-02(s3)); (document-creation-time :before 发行-01(s3)); (授权-02(s3) :before 购买-01(s3)); (author :full-affirmative 授权-02(s3)); (author :full-negative 需要-04(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (author :full-affirmative 不得人心(s3)); (document-creation-time :before 通过-01(s4)); (document-creation-time :before 发行-01(s4)); (授权-02(s3) :before 通过-01(s4)); (author :full-affirmative 通过-01(s4)); (author :full-affirmative 授权-02(s4)); (金币(s1) :same-entity 金币(s4)); (发行-01(s3) :same-event 发行-01(s4)); (document-creation-time :before 想-04(s6)); (document-creation-time :before 设计-01(s6)); (author :full-affirmative 想-04(s6)); (author :full-affirmative 设计-01(s6)); (author :full-affirmative have-91(s6)) ... (24 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (11 more)
  you have, the gold does not: and; and :op1 设计-01; 设计-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; name :op2 "铸币局"; have-org-role-92 :ARG3 雕刻师 ... (19 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值; identity-91 :place 背面 ... (8 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 正面 :part 硬币; 女神 :possessor 头像; 头饰 :mod 公主; 头饰 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; identity-91 :ARG1 中间; 中间 :part 背面; 背面 :part 硬币; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91 ... (6 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; 授权-01 :ARG1 发行-01; 硬币 :material 银质; 银质; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 需要-01 :ARG1 使用-01; 分币 :material 铜质; 铜质; 使用-01 :aspect endeavor ... (3 more)
  you have, the gold does not: 授权-02; 授权-02 :ARG0 government-organization; 授权-02 :ARG2 发行-01; 硬币 :material 银; 银; 授权-02 :temporal date-entity; 授权-02 :purpose 需要-04; 需要-04; 需要-04 :polarity -; 需要-04 :ARG0 人们; 需要-04 :ARG1 使用-01; 分币 :material 铜; 铜; 不得人心 :degree intensifier ... (6 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 发行-01 :manner 授权-01; 授权-01; 授权-01 :ARG0 法案; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-02 :ARG0 法案; 授权-02; 授权-02 :ARG2 发行-01; 授权-02 :aspect performance; 通过-01 :temporal 后; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; identity-91 :purpose 方便-01; 购买-01 :mod 大量; 购买-01 :aspect process
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 金币; have-purpose-91 :ARG2 方便-01; 购买-01 :ARG0 人们; 邮票 :mod 大量; 购买-01 :aspect habitual; have-purpose-91 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; and :op2 金币; exist-91 :ARG2 区别; 区别; 区别 :mod 显著; 显著 ... (9 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 person; 想-04 :ARG1 办法; 想-04 :temporal 时; 设计-01 :aspect performance; 想-04 :purpose 确保-01; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG0 币; 币; 币 :mod 新; 新; 区别-01 :ARG1 金币 ... (12 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 流通-01 :part 程度 ... (3 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant more-than; more-than; more-than :op1 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 金币; but-91 :ARG2 有限-01; 流通-01 :ARG0 金币; 流通-01 :aspect state; 有限-01 :degree intensifier
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 部分; 地区 :place 西岸; country :part 西岸; 接受-01 :aspect state; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; 不同 :aspect state ... (26 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 地区 :quant 部分; 地区 :part 西岸; 西岸 :part country; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :aspect habitual; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :part country-region; 不同-01 :degree intensifier ... (26 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 中止-01 :ARG1 授权-01; 授权-01; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 中止-01 :ARG1 授权-02; 授权-02; 授权-02 :ARG2 发行-01; 发行-01 :aspect performance; 授权-02 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; have-91 :ARG2 版本; 年份 :mod 多种; 多种; have-91 :aspect state; and :op2 少-01; 铸造量 :possessor 版本; 许多; 版本 :mod 其中; 其中 ... (24 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :quant 多; 版本 :unit 种; include-91 :ARG2 版本; include-91; include-91 :ARG1 版本; 存在-01 :aspect state; and :op2 but-91; but-91 :ARG1 少-01; 版本 :possessor 铸造量; 少-01 :degree intensifier; but-91 :ARG2 罕见-01 ... (25 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (金币(s1) :same-entity 硬币(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (root :partial-affirmative 购买-01(s5)) ... (35 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (document-creation-time :before 获得-01(s1)); (document-creation-time :before 生产-01(s1)); (author :full-affirmative 授权-01(s1)); (present-reference :overlap 头戴-01(s2)); (present-reference :overlap exist-91(s2)); (present-reference :overlap 组成-01(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before 授权-02(s3)); (document-creation-time :before 发行-01(s3)); (授权-02(s3) :before 需要-04(s3)); (需要-04(s3) :overlap 购买-01(s3)); (需要-04(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-02(s3)); (author :full-negative 需要-04(s3)); (author :full-affirmative 购买-01(s3)); (授权-02(s3) :after 通过-01(s4)); (document-creation-time :before 通过-01(s4)); (document-creation-time :before 授权-02(s4)); (document-creation-time :before 发行-01(s4)); (author :full-affirmative 通过-01(s4)); (author :full-affirmative 授权-02(s4)); (government-organization(s3) :same-entity government-organization(s4)); (present-reference :overlap 认为-01(s5)); (present-reference :overlap have-purpose-91(s5)); (have-purpose-91(s5) :overlap 方便-01(s5)) ... (41 more)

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
    :ARG0 (s1e / 地震
        :mod (s1n2 / 逆冲))
    :ARG1 (s1j / 近海
        :part (s1c / county
            :name (s1n / name :op1 "花莲" :op2 "县")
            :part (s1t / country
                :name (s1n3 / name :op1 "台湾"))))
    :temporal (s1d / date-entity
        :year 2024
        :month 4
        :day 3
        :time "7h58m09s"
        :mod (s1a / 上午))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2g / 观测-01
            :aspect state)
        :possessor-of (s2o / government-organization
            :name (s2n / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2zz / 震中)
            :ARG1 (s2b / and
                :op1 (s2b1 / 北纬
                    :quant 23.77
                    :unit (s2u1 / 度))
                :op2 (s2b2 / 东经
                    :quant 121.66
                    :unit (s2u2 / 度)))
            :aspect state)
        :op2 (s2d / 达到-01
            :ARG0 (s2m / 震级
                :mod (s2li / 里氏)
                :possessor-of (s2e / 地震))
            :ARG1 (s2s / seismic-quantity
                :quant 7.2
                :scale "ML")
            :aspect performance)
        :op3 (s2i / identity-91
            :ARG1 (s2y / 震源深度)
            :ARG2 (s2q / distance-quantity
                :quant 15.5
                :unit (s2u3 / 千米))
            :aspect state)
        :op4 (s2v / 观测-01
            :ARG1 (s2k / and
                :op1 (s2k1 / 地震
                    :ARG1-of (s2k3 / 烈度
                        :quant 6
                        :mod (s2k4 / 强))
                    :mod (s2k5 / 最大)
                    :part (s2k6 / 中央气象署地震分级))
                :op2 (s2k2 / 烈度
                    :quant 8
                    :unit (s2u4 / 度)
                    :part (s2k7 / 麦加利地震烈度表)))
            :place (s2p / 和平
                :part (s2p2 / 秀林
                    :part (s2c / county
                        :name (s2n2 / name :op1 "花莲" :op2 "县"))))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3g / 国家级))
    :place (s3t / country
        :name (s3n / name :op1 "台")
        :mod (s3q / 全))
    :temporal (s3p / 期间
        :op1 (s3e / 地震))
    :temporal (s3a / and
        :op1 (s3d1 / date-entity
            :time "7h58m18s"
            :mod (s3m / 上午))
        :op2 (s3d2 / date-entity
            :time "24s"))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 造成-01
        :ARG0 (s4e / 地震
            :mod (s4th / 该)
            :unit (s4k / 次))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01
                :ARG0 (s4p1 / 人
                    :quant 17)
                :aspect performance)
            :op2 (s4s / 受伤-01
                :ARG0 (s4p2 / 人
                    :quant 1155)
                :aspect performance)
            :op3 (s4y / 留置-01
                :ARG1 (s4p3 / 人
                    :quant 37)
                :aspect performance)
            :op4 (s4j / 失联-01
                :ARG0 (s4p4 / 人
                    :quant 2)
                :aspect performance))
        :place (s4t / country
            :name (s4n / name :op1 "台")
            :mod (s4q / 全))
        :temporal (s4c / 截至
            :op1 (s4d / date-entity
                :year 2024
                :month 4
                :day 13
                :time "11h45m"))
        :aspect performance)
    :op2 (s4o / and
        :op1 (s4d1 / 倒塌-01
            :ARG0 (s4h / 房屋
                :quant 多
                :unit (s4u / 栋))
            :aspect performance)
        :op2 (s4d2 / 半倒-01
            :ARG0 s4h
            :aspect performance))
    :op3 (s4m / 损毁-01
        :ARG1 (s4i / 基建
            :mod (s4x / and
                :op1 (s4r / 道路)
                :op2 (s4br / 桥梁)
                :op3 (s4w / 维生流水线)
                :op4 (s4sc / 学校))
            :quant 许多)
        :extent (s4g / 程度
            :mod (s4bt / 不同))
        :aspect performance)
    :op4 (s4v / 严重-01
        :ARG0 (s4zq / 灾情
            :part (s4db / 东部
                :part (s4tw / country
                    :name (s4n2 / name :op1 "台湾"))))
        :degree intensifier
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5t / 停驶
        :ARG0 (s5a / and
            :op1 (s5r1 / 台铁北回线)
            :op2 (s5r2 / 高铁)
            :op3 (s5r3 / 捷运系统
                :mod (s5g / 各)))
        :cause (s5s / 适逢-01
            :ARG0 (s5f / 发生-01
                :ARG0 (s5e / 地震)
                :aspect performance)
            :ARG1 (s5h / 时段
                :mod (s5tg / 通勤高峰))
            :aspect state)
        :temporal (s5y / 一度)
        :aspect performance)
    :op2 (s5q / 启动-01
        :ARG0 (s5y2 / 业者
            :quant 多
            :unit (s5u / 家)
            :mod (s5k / 客运))
        :ARG1 (s5j / 接驳
            :mod (s5l / 临时))
        :purpose (s5v / 疏运
            :ARG1 (s5p / 人潮
                :mod (s5tm / 通勤)))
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
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7e / 地震
            :quant 7
            :unit (s7u / 次)
            :ARG1-of (s7d / 达到-01
                :ARG0 (s7g / 规模)
                :ARG1 (s7m / at-least
                    :op1 7.0)
                :aspect state))
        :ARG1 (s7t / country
            :name (s7n / name :op1 "台湾"))
        :temporal (s7j / 间
            :op1 (s7q / temporal-quantity
                :quant 50
                :unit (s7y / 年)
                :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e2 / 地震
            :ord (s7o / ordinal-entity
                :value 1
                :unit (s7u2 / 次))
            :mod (s7z / 最近)
            :ARG1-of (s7zz / have-mod-91
                :ARG2 (s7zm / at-least
                    :op1 7.0)))
        :ARG2 (s7h / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7dd / date-entity
                :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9r / have-org-role-92
                :ARG2 (s9c / county
                    :name (s9n2 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9l / 立法委员))
            :ARG1-of (s9r2 / have-org-role-92
                :ARG2 (s9pp / political-party
                    :name (s9n3 / name :op1 "中国" :op2 "国民党"))))
        :ARG1 (s9z / 状况
            :mod (s9g / 灾情)
            :possessor (s9s / 自家))
        :place (s9f / Facebook)
        :temporal (s9d / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9sl / 散落-01
        :ARG0 (s9w / 物品)
        :ARG1 (s9y / 一地
            :part (s9wu / 屋))
        :aspect performance)
    :op3 (s9o / 外宿-00
        :ARG0 s9p
        :companion (s9q / person
            :name (s9n4 / name :op1 "徐榛蔚")
            :ARG1-of (s9rr / have-rel-role-92
                :ARG2 s9p
                :ARG3 妻子)
            :ARG1-of (s9r3 / have-org-role-92
                :ARG2 s9c
                :ARG3 (s9m / 县长)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10b / 批评-01
        :ARG0 (s10w / 网友
            :mod (s10d / 大批))
        :ARG1 (s10v / 视频)
        :ARG2 (s10l / and
            :op1 (s10s1 / 收礼-01
                :ARG0 s10v
                :degree intensifier)
            :op2 (s10s2 / identity-91
                :ARG1 s10v
                :ARG2 (s10m / 民脂民膏)))
        :temporal (s10h / 后
            :op1 (s10f / 发布-01
                :ARG1 s10v
                :aspect performance))
        :aspect performance)
    :op2 (s10a / and
        :op1 (s10y / 移除
            :ARG0 (s10p / person
                :name (s10n / name :op1 "傅崐萁"))
            :ARG1 s10v
            :aspect performance)
        :op2 (s10x / 表示-01
            :ARG0 s10p
            :ARG1 (s10q / and
                :op1 (s10xx / 惜福
                    :ARG0 (s10wo / 我们)
                    :ARG1-of (s10ob / 要求-02))
                :op2 (s10xi / 息灾)
                :op3 (s10zk / 祸延
                    :ARG0 (s10ky / 造-01
                        :ARG1 (s10kk / 口业
                            :mod (s10an / 任何)))
                    :ARG1 (s10zs / 子孙)))
            :ARG2 (s10mm / 媒体)
            :temporal (s10dt / date-entity
                :day 6)
            :aspect performance)))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11y / 议员
        :quant 28
        :unit (s11u / 位)
        :ARG2-of (s11i / include-91
            :ARG1 (s11p / person
                :name (s11n / name :op1 "张维倩")
                :ARG1-of (s11r / have-org-role-92
                    :ARG2 (s11g / government-organization
                        :name (s11n2 / name :op1 "新北市" :op2 "议会" :op3 "民主" :op4 "进步" :op5 "党" :op6 "党团"))
                    :ARG3 (s11z / 总召)))))
    :ARG1 (s11d / 捐出-01
        :ARG0 (s11m / 人
            :mod (s11e / 每))
        :ARG1 (s11s / 薪资
            :quant 2000
            :unit (s11yu / 元))
        :extent (s11q / monetary-quantity
            :quant 56000
            :unit (s11yu2 / 元))
        :aspect performance)
    :temporal (s11t / date-entity
        :month 4
        :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 称-02
        :ARG0 (s12w / person
            :name (s12n / name :op1 "王如意")
            :ARG1-of (s12r / have-org-role-92
                :ARG2 (s12o / 办公室
                    :possessor (s12z / person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12r2 / have-org-role-92
                            :ARG2 (s12pp / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 立法委员))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12j / 金额
                :quant 5.6
                :unit (s12yu / 万元))
            :degree intensifier
            :aspect state)
        :manner (s12d / 对比-01
            :ARG0 s12w
            :ARG1 (s12s / 薪资
                :ARG1-of (s12j2 / 捐-01
                    :ARG0 (s12zy / 职员
                        :mod (s12qt / 全体)
                        :part (s12jm / government-organization
                            :name (s12n4 / name :op1 "金门县" :op2 "议会")))
                    :quant 一日)
                :ARG2-of (s12ei / include-91
                    :ARG1 (s12eg / 所得)))
            :aspect performance)
        :aspect performance)
    :op2 (s12qz / 质疑-01
        :ARG0 (s12gz / 公众
            :mod (s12gd / 广))
        :ARG1 (s12fy / 发言
            :possessor s12w
            :ARG1-of (s12dd / identity-91
                :ARG2 (s12lk / 勒索
                    :mod (s12dm / 道德))))
        :temporal (s12qh / 其后)
        :aspect performance)
    :op3 (s12yy / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论
            :possessor (s12k / person
                :name (s12n5 / name :op1 "柯文哲")
                :ARG1-of (s12r3 / have-org-role-92
                    :ARG2 (s12 / 党
                        :ARG1-of (s12ss / have-org-role-92
                            :ARG1 s12z))
                    :ARG3 (s12zx / 主席))
                :ARG1-of (s12r4 / have-org-role-92
                    :ARG3 (s12tm / 台北市长)))
            :temporal (s12gq / 过往)
            :ARG1-of (s12ts / 讨厌-01
                :ARG0 s12k
                :ARG1 (s12jt / 捐-01
                    :ARG1 (s12xs / 薪水
                        :quant 1
                        :unit (s12yg / 个月))
                    :condition (s12yd / 遇到-01
                        :ARG1 (s12zn / 灾难
                            :example (s12dz / 地震)))
                    :degree intensifier
                    :aspect habitual)
                :aspect state))
        :purpose (s12pp2 / 批评-01
            :ARG0 s12wm
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / person
        :name (s13n / name :op1 "张启楷")
        :mod (s13b / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13r / 人
                    :mod (s13g / 每个))
                :ARG1 (s13d / 多少)
                :temporal (s13jg / 节骨眼
                    :mod (s13jz / 救灾)))
            :ARG2 (s13x / 心意
                :quant 1
                :unit (s13u / 份))
            :aspect state)
        :op2 (s13h / have-91
            :polarity -
            :ARG2 (s13w / 问题
                :mod (s13dl / 多少))
            :aspect state)
        :op3 (s13y / 一心
            :ARG0 (s13t / 人
                :mod (s13tw / nationality
                    :name (s13n2 / name :op1 "台湾"))
                :mod (s13dj / 大家))
            :concession (s13wz / 不管
                :op1 (s13m / and
                    :op1 (s13wl / 物质)
                    :op2 (s13jl / 精神)))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1f :overlap s1d)
               (document-creation-time :before s2x)
               (s1f :overlap s2x)
               (document-creation-time :before s3f)
               (s3e :overlap s3f)
               (document-creation-time :before s4z)
               (s4z :after s1f)
               (document-creation-time :before s4d1)
               (document-creation-time :before s5t)
               (s5t :before s5q)
               (document-creation-time :before s5q)
               (document-creation-time :before s6f)
               (document-creation-time :before s7f)
               (document-creation-time :before s9t)
               (s9t :before s10b)
               (document-creation-time :before s10y)
               (s10b :before s10y)
               (s10y :before s10x)
               (document-creation-time :before s10x)
               (document-creation-time :before s11x)
               (document-creation-time :before s12c)
               (document-creation-time :before s12qz)
               (s12c :before s12qz)
               (document-creation-time :before s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2w)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2v)
            (author :full-affirmative s3f)
            (author :full-affirmative s4z)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4y)
            (author :full-affirmative s4j)
            (author :full-affirmative s4d1)
            (author :full-affirmative s4d2)
            (author :full-affirmative s4m)
            (author :full-affirmative s4v)
            (author :full-affirmative s5t)
            (author :full-affirmative s5s)
            (author :full-affirmative s5f)
            (author :full-affirmative s5q)
            (author :full-affirmative s5v)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s8z)
            (author :full-affirmative s9t)
            (author :full-affirmative s9sl)
            (author :full-affirmative s9o)
            (author :full-affirmative s10b)
            (author :full-affirmative s10f)
            (author :full-affirmative s10s1)
            (author :full-affirmative s10s2)
            (author :full-affirmative s10y)
            (author :full-affirmative s10x)
            (author :full-affirmative s10xx)
            (author :full-affirmative s10xi)
            (author :full-affirmative s10zk)
            (author :full-affirmative s10ky)
            (author :full-affirmative s11x)
            (author :full-affirmative s11d)
            (author :full-affirmative s12c)
            (author :full-affirmative s12l)
            (author :full-affirmative s12d)
            (author :full-affirmative s12j2)
            (author :full-affirmative s12qz)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12ts)
            (author :full-affirmative s12jt)
            (author :full-affirmative s12yd)
            (author :full-affirmative s12pp2)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-negative s13h)
            (author :full-affirmative s13y))
    :coref ((s1e :same-event s2e)
            (s1e :same-event s3e)
            (s1e :same-event s4e)
            (s1e :same-event s5e)
            (s9p :same-entity s10p)
            (s12z :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1e / 地震
        :mod (s1q / 逆冲))
    :ARG1 (s1l / 近海
        :part (s1c / county
            :name (s1n1 / name :op1 "花莲" :op2 "县")
            :part (s1t / country
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity
        :year 2024
        :month 4
        :day 3
        :time "7h58m09s")
    :mod (s1m / 上午)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 位于-01
        :ARG0 (s2c / 震中)
        :ARG1 (s2d / and
            :op1 (s2e / 北纬
                :quant 23.77
                :unit (s2e2 / 度))
            :op2 (s2f / 东经
                :quant 121.66
                :unit (s2f2 / 度)))
        :aspect state)
    :op2 (s2g / 达到-01
        :ARG0 (s2h / 震级
            :mod (s2j / 里氏)
            :possessor-of (s2i / 地震))
        :ARG1 (s2k / seismic-quantity
            :quant 7.2
            :scale (s2l / ML))
        :aspect state)
    :op3 (s2m / identity-91
        :ARG1 (s2n / 震源深度)
        :ARG2 (s2o / distance-quantity
            :quant 15.5
            :unit (s2p / 千米))
        :aspect state)
    :op4 (s2q / 观测-01
        :ARG1 (s2r / and
            :op1 (s2s / 烈度
                :mod (s2s1 / 最大)
                :mod (s2s2 / 6强))
            :op2 (s2t / 烈度
                :quant 8
                :unit (s2u / 度)
                :part (s2v / 表
                    :mod (s2w / 麦加利)
                    :mod (s2w2 / 地震)
                    :mod (s2w3 / 烈度))))
        :place (s2z / human-settlement
            :name (s2n3 / name :op1 "和平" :op2 "村")
            :part (s2z2 / human-settlement
                :name (s2n4 / name :op1 "秀林" :op2 "乡")
                :part (s2z3 / county
                    :name (s2n5 / name :op1 "花莲" :op2 "县"))))
        :aspect performance)
    :ARG1-of (s2x / have-source-91
        :ARG2 (s2y / 资料
            :mod (s2y2 / 观测-01
                :aspect state)
            :possessor-of (s2y3 / government-organization
                :name (s2n6 / name :op1 "中央" :op2 "气象署")))))

# ::snt 3
# sentence level graph:
(s3p / 发布-01
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3j / 国家级)
        :ARG1-of (s3i / identity-91
            :ARG2 (s3a / and
                :op1 (s3d1 / date-entity
                    :time "7h58m18s"
                    :mod (s3m / 上午))
                :op2 (s3d2 / date-entity
                    :time "24s"))
            :aspect state))
    :place (s3t / 台
        :mod (s3q / 全))
    :temporal (s3k / 期间
        :op1 (s3e / 地震))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4e / 地震
            :mod (s4d / 该)
            :unit (s4k / 次))
        :ARG1 (s4b / and
            :op1 (s4r / 罹难-01
                :ARG0 (s4p1 / person
                    :quant 17)
                :aspect performance)
            :op2 (s4s / 受伤-01
                :ARG0 (s4p2 / person
                    :quant 1155)
                :aspect performance)
            :op3 (s4l / 留置-01
                :ARG1 (s4p3 / person
                    :quant 37)
                :aspect performance)
            :op4 (s4n / 失联-01
                :ARG0 (s4p4 / person
                    :quant 2)
                :aspect performance))
        :place (s4t / 台
            :mod (s4t2 / 全))
        :temporal (s4j / 截至
            :op1 (s4dt / date-entity
                :year 2024
                :month 4
                :day 13
                :time "11h45m"))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4h1 / 倒塌-01
            :ARG0 (s4h / 房屋
                :quant (s4q0 / 多)
                :unit (s4u / 栋))
            :aspect performance)
        :op2 (s4h2 / 半倒-01
            :ARG0 s4h
            :aspect performance))
    :op3 (s4m / 损毁-01
        :ARG1 (s4i / 基建
            :quant (s4q / 许多)
            :ARG2-of (s4in / include-91
                :ARG1 (s4g / and
                    :op1 (s4g1 / 道路)
                    :op2 (s4g2 / 桥梁)
                    :op3 (s4g3 / 维生流水线)
                    :op4 (s4g4 / 学校))))
        :extent (s4x / 程度
            :mod (s4y / 不同))
        :aspect performance)
    :op4 (s4v / 严重-01
        :ARG0 (s4z / 灾情
            :part (s4z2 / country-region
                :name (s4n2 / name :op1 "东部")
                :part (s4z3 / country
                    :name (s4n3 / name :op1 "台湾"))))
        :degree intensifier
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5t / 停驶-00
        :ARG0 (s5a / and
            :op1 (s5r1 / railway-line
                :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5r2 / railway-line
                :name (s5n2 / name :op1 "高铁"))
            :op3 (s5s / 系统
                :mod (s5m / 捷运)
                :mod (s5g / 各)))
        :cause (s5f / 适逢-01
            :ARG0 (s5e / 发生-01
                :ARG0 (s5q / 地震)
                :aspect performance)
            :ARG1 (s5h / 时段
                :mod (s5k / 通勤)
                :mod (s5l / 高峰))
            :aspect state)
        :temporal (s5o / 一度)
        :manner (s5w / 全面)
        :aspect performance)
    :op2 (s5b / 启动-01
        :ARG0 (s5y / 业者
            :quant (s5d / 多)
            :unit (s5u / 家)
            :mod (s5x / 客运))
        :ARG1 (s5j / 接驳-00
            :mod (s5i / 临时)
            :purpose (s5v / 疏运-00
                :ARG1 (s5p / 人潮
                    :mod (s5k2 / 通勤))
                :aspect process)
            :aspect performance)
        :temporal (s5z / 后续)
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
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7e / 地震
            :quant 7
            :unit (s7u / 次)
            :possessor-of (s7g / 规模
                :ARG0-of (s7d / 达到-01
                    :ARG1 (s7h / at-least
                        :op1 7.0)
                    :aspect state)))
        :ARG1 (s7t / country
            :name (s7n / name :op1 "台湾"))
        :temporal (s7j / 间
            :op1 (s7q / temporal-quantity
                :quant 50
                :unit (s7y / 年)
                :mod (s7x / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7k / 地震
            :mod (s7r / 最近)
            :quant 1
            :unit (s7p / 次)
            :possessor-of (s7s / 震级
                :ARG0-of (s7d2 / 达到-01
                    :ARG1 (s7h2 / at-least
                        :op1 7.0)
                    :aspect state)))
        :ARG2 (s7m / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7dt / date-entity
                :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / person
            :name (s9n / name :op1 "傅崐萁")
            :ARG1-of (s9o / have-org-role-92
                :ARG2 (s9c / county
                    :name (s9n2 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9l / 立法委员))
            :ARG1-of (s9o2 / have-org-role-92
                :ARG2 (s9y / political-party
                    :name (s9n3 / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9m / 籍)))
        :ARG1 (s9s / 状况
            :mod (s9j / 灾情)
            :possessor-of (s9h / 自家))
        :place (s9fb / product
            :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9dt / date-entity
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9v / 散落-01
        :ARG1 (s9w / 物品
            :part (s9x / 屋))
        :place (s9d / 地
            :quant 1)
        :aspect performance)
    :op3 (s9g / 外宿-00
        :ARG0 s9p
        :companion (s9q / person
            :name (s9n5 / name :op1 "徐榛蔚")
            :ARG1-of (s9r / have-rel-role-92
                :ARG2 s9p
                :ARG3 (s9f / 妻子))
            :ARG1-of (s9o3 / have-org-role-92
                :ARG2 (s9c2 / county
                    :name (s9n6 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9k / 县长)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / consecutive
    :op1 (s10b / 批评-02
        :ARG0 (s10w / 网友
            :quant (s10q / 大批))
        :ARG1 (s10p / person
            :refer-person 3rd)
        :ARG2 (s10l / and
            :op1 (s10r / 收礼-01
                :ARG0 s10p
                :extent (s10s / 手软-00
                    :aspect state)
                :aspect habitual)
            :op2 (s10m / identity-91
                :ARG1 (s10x / thing)
                :ARG2 (s10n / 民脂民膏)
                :aspect state))
        :temporal (s10h / 后
            :op1 (s10f / 发布-01
                :ARG1 (s10v / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10i / 移除-01
        :ARG0 (s10g / person
            :name (s10n2 / name :op1 "傅崐萁"))
        :ARG1 s10v
        :aspect performance)
    :op3 (s10j / 表示-01
        :ARG0 s10g
        :ARG2 (s10z / 媒体)
        :temporal (s10t / 时
            :op1 (s10k / 接受-01
                :ARG0 s10g
                :ARG1 (s10y / 访问-01
                    :ARG0 s10z
                    :aspect performance)
                :aspect performance))
        :temporal (s10dt / date-entity
            :day 6)
        :ARG1 (s10c / and
            :op1 (s10h2 / have-condition-91
                :ARG1 (s10x2 / 息灾-00
                    :aspect process)
                :ARG2 (s10w2 / 惜福-00
                    :ARG0 (s10o / person
                        :refer-person 1st
                        :refer-number plural)
                    :temporal (s10aa / 以来
                        :op1 (s10ab / 自古))
                    :temporal (s10dd / 大灾大难)
                    :aspect habitual))
            :op2 (s10h3 / have-condition-91
                :ARG1 (s10hy / 祸延-00
                    :ARG1 (s10zs / 子孙)
                    :aspect habitual)
                :ARG2 (s10zo / 造-01
                    :ARG1 (s10ko / 口业
                        :mod (s10re / 任何))
                    :aspect habitual)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11m / 议员
        :quant 28
        :unit (s11u / 位)
        :ARG2-of (s11i / include-91
            :ARG1 (s11z / person
                :name (s11n / name :op1 "张维倩")
                :ARG1-of (s11o / have-org-role-92
                    :ARG2 (s11g / 党团
                        :part (s11pa / political-party
                            :name (s11n2 / name :op1 "民主" :op2 "进步" :op3 "党"))
                        :part (s11cn / government-organization
                            :name (s11n3 / name :op1 "新北市" :op2 "议会")))
                    :ARG3 (s11r / 总召)))))
    :ARG1 (s11d / 捐出-01
        :ARG0 (s11e / 人
            :mod (s11ev / 每))
        :ARG1 (s11s / 薪资
            :quant 2000
            :unit (s11y / 元))
        :extent (s11q / monetary-quantity
            :quant 56000
            :unit (s11y2 / 元))
        :aspect performance)
    :temporal (s11dt / date-entity
        :month 4
        :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 对比-01
        :ARG0 (s12w / person
            :name (s12n1 / name :op1 "王如意")
            :ARG1-of (s12o / have-org-role-92
                :ARG2 (s12f / 办公室
                    :mod (s12g / 国会)
                    :possessor-of (s12z / person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12o2 / have-org-role-92
                            :ARG2 (s12pp / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 立法委员))))
                :ARG3 (s12h / 主任)))
        :ARG1 (s12c / 捐-01
            :ARG0 (s12d / 职员
                :mod (s12qt / 全体)
                :part (s12e / government-organization
                    :name (s12n4 / name :op1 "金门县" :op2 "议会")))
            :ARG1 (s12s / 薪资
                :quant 1
                :unit (s12u / 日))
            :aspect performance)
        :aspect performance)
    :op2 (s12k / 称-02
        :ARG0 s12w
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12m / 金额
                :mod (s12mq / monetary-quantity
                    :quant 56000
                    :unit (s12my / 元)))
            :degree intensifier
            :aspect state)
        :aspect performance)
    :op3 (s12q / 质疑-01
        :ARG0 (s12r / 公众)
        :ARG1 (s12t / identity-91
            :ARG1 (s12v / 发言-01
                :ARG0 s12w
                :aspect performance)
            :ARG2 (s12y / 勒索
                :mod (s12y2 / 道德))
            :aspect state)
        :aspect performance)
    :op4 (s12x / and
        :op1 (s12ya / 引用-01
            :ARG0 (s12nw / 网民)
            :ARG1 (s12yb / 言论
                :possessor-of (s12kw / person
                    :name (s12n5 / name :op1 "柯文哲")
                    :ARG1-of (s12o3 / have-org-role-92
                        :ARG2 s12pp
                        :ARG3 (s12zh / 主席))
                    :ARG1-of (s12o4 / have-org-role-92
                        :ARG2 (s12cy / city
                            :name (s12n6 / name :op1 "台北市"))
                        :ARG3 (s12sz / 市长)))
                :temporal (s12tn / 任内
                    :op1 s12sz)
                :temporal (s12gw / 过往))
            :aspect performance)
        :op2 (s12yc / 批评-01
            :ARG0 s12nw
            :ARG1 (s12yg / and
                :op1 (s12yd / 讨厌-01
                    :ARG0 s12kw
                    :ARG1 (s12hc / have-condition-91
                        :ARG1 (s12ye / 捐-01
                            :ARG1 (s12sx / 薪水
                                :quant 1
                                :unit (s12ge / 个月))
                            :aspect habitual)
                        :ARG2 (s12yf / 遇到-01
                            :ARG1 (s12zn / 灾难
                                :ARG2-of (s12in / include-91
                                    :ARG1 (s12dz / 地震)))
                            :aspect habitual))
                    :aspect state)
                :op2 (s12p1 / 贪污-01
                    :polarity -
                    :ARG0 (s12me / person
                        :refer-person 1st)
                    :aspect performance)
                :op3 (s12p2 / have-91
                    :polarity -
                    :ARG1 s12me
                    :ARG2 (s12qn / 钱
                        :quant (s12na / 那么多))
                    :aspect state))
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / person
        :name (s13n / name :op1 "张启楷"))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13d / 捐-01
                :ARG0 (s13p / 人
                    :mod (s13pm / 每个))
                :ARG1 (s13q / 多少)
                :aspect habitual)
            :ARG2 (s13x / 心意
                :quant 1
                :unit (s13u / 份))
            :temporal (s13t / 节骨眼
                :mod (s13m / 这)
                :mod (s13j / 救灾))
            :aspect state)
        :op2 (s13h / have-91
            :polarity -
            :ARG2 (s13w / 问题
                :mod (s13q2 / 多少))
            :aspect state)
        :op3 (s13cc / have-concessive-condition-91
            :ARG1 (s13y / 一心-00
                :ARG0 (s13r / 人
                    :mod (s13r1 / 台湾)
                    :mod (s13r2 / 咱)
                    :mod (s13r3 / 大家))
                :aspect state)
            :ARG2 (s13o / and
                :op1 (s13o1 / 物质)
                :op2 (s13o2 / 精神))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s3d1)
               (document-creation-time :before s3d2)
               (document-creation-time :before s4dt)
               (document-creation-time :before s7dt)
               (document-creation-time :before s9dt)
               (document-creation-time :before s10dt)
               (document-creation-time :before s11dt)
               (s1d :contained s1f)
               (s4dt :contained s4c)
               (s9dt :contained s9t)
               (s10dt :contained s10j)
               (s11dt :contained s11x)
               (document-creation-time :before s1f)
               (document-creation-time :before s2g)
               (document-creation-time :before s2q)
               (document-creation-time :before s3p)
               (document-creation-time :before s4c)
               (document-creation-time :before s4m)
               (document-creation-time :before s4v)
               (document-creation-time :before s5t)
               (document-creation-time :before s5b)
               (document-creation-time :before s6f)
               (document-creation-time :before s7f)
               (document-creation-time :before s7i)
               (present-reference :overlap s8z)
               (document-creation-time :before s9t)
               (document-creation-time :before s9v)
               (document-creation-time :before s9g)
               (document-creation-time :before s10b)
               (document-creation-time :before s10i)
               (document-creation-time :before s10j)
               (document-creation-time :before s11x)
               (document-creation-time :before s11d)
               (document-creation-time :before s12b)
               (document-creation-time :before s12k)
               (document-creation-time :before s12q)
               (document-creation-time :before s12ya)
               (document-creation-time :before s12yc)
               (document-creation-time :before s13c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2b)
            (author :full-affirmative s2g)
            (author :full-affirmative s2m)
            (author :full-affirmative s2q)
            (author :full-affirmative s3p)
            (author :full-affirmative s3i)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r)
            (author :full-affirmative s4s)
            (author :full-affirmative s4l)
            (author :full-affirmative s4n)
            (author :full-affirmative s4h1)
            (author :full-affirmative s4h2)
            (author :full-affirmative s4m)
            (author :full-affirmative s4v)
            (author :full-affirmative s5t)
            (author :full-affirmative s5f)
            (author :full-affirmative s5e)
            (author :full-affirmative s5b)
            (author :full-affirmative s5j)
            (author :full-affirmative s5v)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s7d2)
            (author :full-affirmative s7i)
            (author :full-affirmative s8z)
            (author :full-affirmative s9t)
            (author :full-affirmative s9v)
            (author :full-affirmative s9g)
            (author :full-affirmative s10b)
            (author :full-affirmative s10r)
            (author :full-affirmative s10m)
            (author :full-affirmative s10f)
            (author :full-affirmative s10i)
            (author :full-affirmative s10j)
            (author :full-affirmative s10k)
            (author :full-affirmative s10y)
            (author :full-affirmative s10x2)
            (author :full-affirmative s10w2)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10zo)
            (author :full-affirmative s11x)
            (author :full-affirmative s11d)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :full-affirmative s12k)
            (author :full-affirmative s12l)
            (author :full-affirmative s12q)
            (author :full-affirmative s12t)
            (author :full-affirmative s12v)
            (author :full-affirmative s12ya)
            (author :full-affirmative s12yc)
            (author :full-affirmative s12yd)
            (author :full-affirmative s12ye)
            (author :full-affirmative s12yf)
            (author :full-negative s12p1)
            (author :full-negative s12p2)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13d)
            (author :full-negative s13h)
            (author :full-affirmative s13y))
    :coref ((s1e :same-event s3e)
            (s1e :same-event s4e)
            (s1e :same-event s5q)
            (s1e :same-event s6e)
            (s9p :same-entity s10g)
            (s11q :same-entity s12mq)
            (s12z :same-entity s13z)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 发生-01 :ARG1 近海; 近海 :part county; name :op1 "花莲"; name :op2 "县"; county :part country; country; country :name name; name; 发生-01 :temporal date-entity; date-entity :mod 上午
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77 ... (53 more)
  you have, the gold does not: 资料 :mod 观测-01; 观测-01; 观测-01 :aspect state; government-organization :possessor 资料; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经 ... (32 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :place country; country; country :name name; name :op1 "台"; country :mod 全; 全; 发布-01 :temporal and; date-entity :time "7h58m18s"; date-entity :mod 上午; 上午; date-entity :time "24s"
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; 失联-01 :ARG1 人; 造成-01 :ARG2 and; 倒塌-01 :ARG1 房屋; 半倒-01 :ARG1 房屋; 损毁-01 :ARG1 and; and :op3 流水线; 流水线 ... (17 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :unit 次; 次; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; 失联-01 :ARG0 人; 造成-01 :place country; country; country :name name; name :op1 "台"; country :mod 全; 全 ... (24 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op1 railway-line; railway-line; railway-line :name name; name; name :op1 "台铁"; name :op2 "北回线"; and :op3 系统; 系统; 系统 :mod 捷运; 捷运 ... (28 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶; 停驶; 停驶 :ARG0 and; and :op1 台铁北回线; 台铁北回线; and :op3 捷运系统; 捷运系统; 捷运系统 :mod 各; 停驶 :cause 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :aspect performance; 时段 :mod 通勤高峰; 通勤高峰 ... (12 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :mod 均; 均
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间 ... (8 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 at-least; at-least; at-least :op1 7.0; 达到-01 :aspect state; 发生-01 :ARG1 country; country; country :name name; 发生-01 :temporal 间 ... (17 more)
Sentence 8 (争议 ：)
  you have, the gold does not: 争议 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法 ... (30 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 county; name :op2 "县"; have-org-role-92 :ARG3 立法委员; 立法委员; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党" ... (25 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 批评-01 :ARG1 and; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; identity-91 :mod 都; 都 ... (50 more)
  you have, the gold does not: 网友 :mod 大批; 大批; 批评-01 :ARG1 视频; 批评-01 :ARG2 and; 收礼-01 :ARG0 视频; 收礼-01 :degree intensifier; identity-91 :ARG1 视频; consecutive :op2 and; and :op1 移除; 移除; 移除 :ARG0 person; 移除 :ARG1 视频; 移除 :aspect performance; and :op2 表示-01 ... (12 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party; political-organization ... (16 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "议会"; name :op3 "民主"; name :op4 "进步"; name :op5 "党" ... (15 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person ... (84 more)
  you have, the gold does not: 称-02 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :possessor person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party; political-party :name name; have-org-role-92 :ARG3 立法委员; 立法委员; have-org-role-92 :ARG3 主任 ... (55 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state; have-91 :ARG1 问题; and :op3 一心-00; 一心-00 ... (7 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 节骨眼 :mod 救灾; identity-91 :ARG2 心意; identity-91 :aspect state; have-91 :polarity -; have-91 :ARG2 问题; and :op3 一心; 一心 ... (18 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 停驶-01(s5)); (author :full-affirmative 接驳-01(s5)) ... (52 more)
  you have, the gold does not: (发生-01(s1) :overlap date-entity(s1)); (发生-01(s1) :overlap 显示-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (document-creation-time :before 发布-01(s3)); (地震(s3) :overlap 发布-01(s3)); (地震(s1) :same-event 地震(s3)); (造成-01(s4) :after 发生-01(s1)); (document-creation-time :before 倒塌-01(s4)); (author :full-affirmative 严重-01(s4)); (地震(s1) :same-event 地震(s4)); (document-creation-time :before 停驶(s5)); (停驶(s5) :before 启动-01(s5)); (document-creation-time :before 启动-01(s5)); (author :full-affirmative 停驶(s5)); (地震(s1) :same-event 地震(s5)); (author :full-affirmative 达到-01(s7)); (author :full-affirmative 争议(s8)); (author :full-affirmative 外宿-00(s9)); (贴出-01(s9) :before 批评-01(s10)); (document-creation-time :before 移除(s10)); (批评-01(s10) :before 移除(s10)); (移除(s10) :before 表示-01(s10)); (document-creation-time :before 表示-01(s10)); (author :full-affirmative identity-91(s10)); (author :full-affirmative 移除(s10)) ... (13 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; 发生-01 :ARG1 近海; 近海 :part county; name :op1 "花莲"; name :op2 "县"; county :part country; country; country :name name; name; 发生-01 :temporal date-entity
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 显示-01; 显示-01 :ARG0 资料; 资料 :mod 观测; 观测; 观测 :possessor government-organization; 显示-01 :ARG1 and; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北 ... (51 more)
  you have, the gold does not: and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state; 地震 :possessor 震级 ... (39 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :time "7h58m18s"; date-entity :mod 上午; 上午; date-entity :time "24s"; identity-91 :aspect state; 发布-01 :place 台; 台; 台 :mod 全; 全
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 人; 人 :quant 17; 受伤-01 :ARG1 人; 人; 人 :quant 1155; 留置-01 :ARG1 人; 人; 人 :quant 37 ... (29 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :unit 次; 次; 罹难-01 :ARG0 person; person; person :quant 17; 受伤-01 :ARG0 person; person; person :quant 1155; 留置-01 :ARG1 person; person; person :quant 37 ... (40 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; and :op2 高铁; 高铁; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 业者 :quant 多家; 多家; 启动-01 :ARG1 and; and ... (17 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; and :op2 railway-line; railway-line; railway-line :name name; name; name :op1 "高铁"; 停驶-00 :cause 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :aspect performance; 时段 :mod 通勤; 适逢-01 :aspect state ... (17 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :mod 均; 均
  you have, the gold does not: 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间 ... (7 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 规模 :possessor 地震; 规模; 达到-01 :ARG0 规模; 达到-01; 达到-01 :ARG1 at-least; at-least; at-least :op1 7.0; 达到-01 :aspect state; 发生-01 :ARG1 country; country; country :name name; 发生-01 :temporal 间 ... (17 more)
Sentence 8 (争议 ：)
  you have, the gold does not: 争议 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: 贴出-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法 ... (28 more)
  you have, the gold does not: 贴出-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 county; name :op2 "县"; have-org-role-92 :ARG3 立法委员; 立法委员; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; name :op1 "中国"; name :op2 "国民党" ... (35 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; 收礼-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软 ... (40 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :quant 大批; 大批; 批评-02 :ARG1 person; person :refer-person 3rd; 批评-02 :ARG2 and; 收礼-01 :ARG0 person; 收礼-01 :extent 手软-00; 手软-00; 手软-00 :aspect state; 收礼-01 :aspect habitual; identity-91 :ARG1 thing ... (31 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city; city; city :name name; name ... (9 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 党团; 党团 :part political-party; 党团 :part government-organization; government-organization; government-organization :name name; name :op2 "议会"; have-org-role-92 :ARG3 总召 ... (13 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; individual-person ... (68 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 person; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; person :possessor 办公室; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party ... (68 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: person :mod 本人; 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意; 是-01 :aspect state ... (7 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :aspect habitual; identity-91 :ARG2 心意; identity-91 :temporal 节骨眼; 节骨眼 :mod 这; 这; 节骨眼 :mod 救灾; identity-91 :aspect state ... (18 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)) ... (54 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发生-01(s1)); (document-creation-time :before 达到-01(s2)); (document-creation-time :before 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (document-creation-time :before date-entity(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before 发布-01(s3)); (author :full-affirmative identity-91(s3)); (地震(s1) :same-event 地震(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :contained 造成-01(s4)); (document-creation-time :before 损毁-01(s4)); (document-creation-time :before 严重-01(s4)); (author :full-affirmative 严重-01(s4)); (地震(s1) :same-event 地震(s4)); (document-creation-time :before 停驶-00(s5)); (document-creation-time :before 启动-01(s5)); (author :full-affirmative 停驶-00(s5)); (author :full-affirmative 接驳-00(s5)); (author :full-affirmative 疏运-00(s5)); (地震(s1) :same-event 地震(s5)); (地震(s1) :same-event 地震(s6)); (document-creation-time :before date-entity(s7)); (document-creation-time :before identity-91(s7)); (author :full-affirmative 达到-01(s7)) ... (39 more)

In the lists of differences, relations are written with concepts in place of variables: `parent :role child`; a concept alone is a node.

## Tools

You have two tools. `search_guidelines` searches the full UMR guidelines: the gold was annotated by them, and the specification above is only a short extract. `propbank_lookup` gives the PropBank rolesets (senses and numbered roles) of a lemma; language is "zh".

## How to work

1. Go through the differences and summarize the annotator's errors: which mistakes it makes in both runs and in several documents, which are one-off, and, if there are notes, which come from a point of the notes that is wrong or misleading.
2. Call `search_guidelines` for the points you found, one search per point, and `propbank_lookup` where a point is about a sense or its roles. Do this before you write: do not skip this step.
3. Decide what to change in the notes as they stand: what to **modify** (a point that is wrong, unclear or too narrow), what to **add** (a point that is missing), what to **delete** (a point that the gold contradicts, that repeats the specification or another point, or that did not help).

- The notes are a list of bullet points: every line starts with `- ` and makes one point.
- Decide for yourself, point by point, whether a point is best written as a general rule or as a recorded case (particular words or a construction with the correct annotation): whichever will help most on other documents.
- The notes are never rewritten as a whole: whatever your edits do not touch stays exactly as it is. Make the edits the errors call for, each for an error you found.
- The notes come after the specification; do not repeat what the specification already says.
- The annotator reads the notes in full before every annotation. Notes that grow too long may become hard to follow.

## Your answer

First a section `## Errors`: the errors you found, one bullet each. Then a section `## Edits` holding one JSON list in a ```json block and nothing after it. Each edit is an object:

- `{"op": "modify", "old": "<a whole line of the notes, copied exactly>", "new": "- <the line as it should read>", "why": "<one line, like a commit message>"}`
- `{"op": "add", "new": "- <the new line>", "why": "..."}`
- `{"op": "delete", "old": "<a whole line of the notes, copied exactly>", "why": "..."}`

An edit whose `old` is not exactly one line of the notes is not applied. An empty list is a valid answer.
