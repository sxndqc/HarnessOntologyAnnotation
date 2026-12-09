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
- Possession ("X 的 Y"): the possessed noun Y is the parent and the possessor X is its `:possessor` child (guidelines; gold 头饰 :possessor 公主, 铸造量 :possessor 版本, 言论 :possessor 柯文哲, 资料/观测 :possessor 气象署). Never write `:possessor-of` under the possessed noun: that reverses the relation.
- Part and whole: the smaller thing is the parent and the larger area or group is its `:part-of` child, nested (`:part` would mean the child is the part). Gold: 花莲县近海 → `(近海 :part-of (county …))`; 美国西岸 → `(西岸 :part-of (country 美国))`. Write the examples below with `:part-of` in place of `:part`:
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
- "X 是 由 … 设计 … 的 一种 金币" (the predicate noun only restates the subject's category): make the first verb of the relative clause the root, with X as its argument, and add no identity-91. If several verbs modify the same noun (…设计，…获得授权，于…生产的金币), attach the others to X as `:ARG0-of (获得-01 …)` and `:ARG1-of (生产-01 …)`, not as an `and` of clauses.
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
- Coreference: the gold keeps very few links, about 0–5 per document, mostly an anaphoric mention (这场袭击, 这种金币, 该次地震) linked to its antecedent. Do not link every repeated mention of the same event, organization, person or vehicle. When in doubt, leave the link out. Never link a node to itself, and never list a triple twice.
- A locative noun as the subject of 刻有/是/有 (硬币正面刻有 Y; 背面的中间是 Y; 周围有 Y) goes on `:place` of the predicate, and the object (and the coin, if named) are the arguments: `(刻有-01 :ARG1 硬币 :ARG2 头像 :place (正面))`, `(identity-91 :ARG1 硬币 :ARG2 (and …) :place (背面 …))`.
- 据 X 显示 / X 显示 → `显示-01 :ARG0 X :ARG1 (content)` as the predicate. Keep have-source-91 only for 根据.
- Senses: 授权 发行 X with no authorized party expressed → 授权-01 :ARG1 (发行-01 …), not 授权-02 :ARG2. 不需要 使用 → 需要-01 :ARG1 使用-01.
- X 造成 A、B、C，另有 D、E: keep one 造成-01 with all the results under it (`:ARG1 (and casualties…)`, plus `:ARG2 (and damage…)` for the 另有 part), not an `and` of separate clauses. Keep 人 as the concept for N 人: `(人 :quant 17)`, not person.
- "X 是为了 Y" → `identity-91 :ARG1 X :purpose Y`. Do not put :purpose directly on a noun, and do not use have-purpose-91.
- More connectives: 不但…而且 → `and` (never and-but). "X 于 1889 年 停产，Y 在 次年 中止…" and other dated successive events → `consecutive`. A clause that forces the next one (…散落一地，他只好外宿) → `:reason` on the later event, not `and`.
- Taiwan (台湾, 台, 全台) → `region`, not country. A place written as one consecutive string is one named entity with one op per token: 台湾 花莲 县 → `(county :name (name :op1 "台湾" :op2 "花莲" :op3 "县"))`; 花莲 县 秀林 乡 和平 村 → one county name with six ops.

## Edits so far (most recent last)

- applied modify: the :possessor-of advice made the runs reverse every possession; the gold and the guidelines use Y :possessor X
- applied modify: the guidelines define :part-of with the part as parent; the gold uses :part-of and the runs' :part was reversed
- applied modify: both runs built and over the three relative-clause verbs; the gold has one root with the others hung on the noun
- applied add: the runs made 正面/中间/周围 core arguments
- applied add: run 2 turned 据…资料显示 into have-source-91; the gold uses 显示-01
- applied add: both runs wrote 授权-02 and 需要-04 where the gold has -01
- applied add: both runs split the result list of 造成 into separate top-level clauses and wrote person
- applied add: the runs used a bare noun :purpose or have-purpose-91; the gold uses identity-91 :purpose
- applied add: the runs used and-but, used and for a dated sequence, and missed the implicit reason
- applied add: the runs typed Taiwan as country and nested place names that the gold writes as one name
- applied modify: the gold had 0 and 3 links; the runs chained every 地震 and organization mention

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

# ::snt 1
# sentence level graph:
(s1a / identity-91
    :ARG1 (s1b / 案
        :mod (s1c / 遇袭-00
            :ARG1 (s1d / 车队
                :possessor-of (s1e / international-organization
                    :name (s1f / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :place (s1g / local-region
                :name (s1h / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1i / 空袭-01
        :ARG0 (s1j / armed-organization
            :name (s1k / name :op1 "国防军")
            :possessor-of (s1l / country
                :name (s1m / name :op1 "以色列")))
        :ARG1 s1d
        :instrument (s1n / 无人机)
        :frequency 3
        :unit (s1o / 次)
        :temporal (s1p / date-entity
            :year 2024
            :month 4
            :day 1
            :dayperiod (s1q / 晚))
        :temporal (s1r / 提供-01
            :ARG0 s1d
            :ARG1 (s1s / 援助-01
                :mod (s1t / 人道)
                :theme (s1u / 粮食)
                :aspect process)
            :place (s1v / city
                :name (s1w / name :op1 "代尔拜莱赫")
                :part (s1x / 中部
                    :part (s1y / local-region
                        :name (s1z / name :op1 "加沙" :op2 "地带"))))
            :temporal (s1a2 / 当时)
            :aspect activity)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / have-cause-91
    :ARG1 (s2b / 身亡-01
        :ARG0 (s2c / 工作者
            :quant 7
            :unit (s2d / 名)
            :mod (s2e / 人道)
            :part (s2f / 车队))
        :aspect performance)
    :ARG2 (s2g / 袭击-01
        :mod (s2h / 这)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3c / international-organization
            :name (s3d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3e / 暂停-01
            :ARG1 (s3f / 行动-01
                :possessor-of s3c
                :mod (s3g / 援助-01
                    :mod (s3h / 人道)
                    :aspect process)
                :place (s3i / local-region
                    :name (s3j / name :op1 "加沙" :op2 "地带"))
                :aspect process)
            :aspect performance)
        :temporal (s3k / 后
            :op1 (s3l / 发生-01
                :ARG0 (s3m / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3n / 指出-01
        :ARG0 s3c
        :ARG1 (s3o / 饶恕-01
            :polarity -
            :ARG1 (s3p / 行为
                :mod (s3q / and
                    :op1 (s3r / 作为-02
                        :ARG0 (s3s / 粮食)
                        :ARG1 (s3t / 武器
                            :mod (s3u / 战争))
                        :aspect habitual)
                    :op2 (s3v / 袭击-01
                        :ARG1 (s3w / 援助者
                            :mod (s3x / 人道))
                        :aspect habitual)))
            :aspect state)
        :aspect performance)
    :op3 (s3y / 表示-01
        :ARG0 (s3z / 领袖
            :mod (s3a2 / 各国
                :part (s3b2 / 世界)))
        :ARG1 (s3c2 / 震惊)
        :aspect performance)
    :op4 (s3d2 / 谴责-01
        :ARG0 s3z
        :ARG1 (s3e2 / 空袭-01
            :mod (s3f2 / 事件)
            :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / but-91
    :ARG1 (s4b / and
        :op1 (s4c / 承认-01
            :ARG0 (s4d / country
                :name (s4e / name :op1 "以色列"))
            :ARG1 (s4f / 责任)
            :temporal (s4g / 立刻)
            :aspect performance)
        :op2 (s4h / 道歉-01
            :ARG0 s4d
            :aspect performance))
    :ARG2 (s4i / 坚持-01
        :ARG0 (s4j / 以方)
        :ARG1 (s4k / 导致-01
            :ARG0 (s4l / 以为-01
                :ARG0 s4j
                :manner (s4m / 误)
                :ARG1 (s4n / 混入-01
                    :ARG1 (s4o / 成员
                        :mod (s4p / 武装)
                        :ARG1-of (s4q / have-org-role-92
                            :ARG2 (s4r / armed-organization
                                :name (s4s / name :op1 "哈马斯"))))
                    :place (s4t / 车队)
                    :aspect performance)
                :aspect state)
            :ARG1 (s4u / 空袭-01
                :mod (s4v / 这次)
                :ARG1-of (s4w / identity-91
                    :ARG2 (s4x / 意外
                        :mod (s4y / 不幸)))
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5b / 发动-01
        :ARG0 (s5c / armed-organization
            :name (s5d / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5f / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5g / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5h / and
        :op1 (s5i / 予以-01
            :ARG0 (s5j / 方面
                :possessor-of (s5k / country
                    :name (s5l / name :op1 "以色列")))
            :ARG1 (s5m / 反击-01
                :aspect performance)
            :temporal (s5n / 随即)
            :aspect performance)
        :op2 (s5o / 宣战-01
            :ARG0 s5j
            :ARG1 s5c
            :aspect performance))
    :op3 (s5p / 爆发-01
        :ARG1 (s5q / war
            :name (s5r / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 面临-01
    :ARG0 (s6b / local-region
        :name (s6c / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6d / 饥荒
        :mod (s6e / 人为)
        :mod (s6f / 大))
    :temporal (s6g / 后
        :op1 (s6h / 此))
    :cause (s6i / 缘故
        :ARG2-of (s6j / include-91
            :ARG1 (s6k / 封锁-01
                :ARG0 (s6l / country
                    :name (s6m / name :op1 "以色列"))
                :ARG1 s6b
                :aspect activity)))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7a / 身亡-01
    :ARG0 (s7b / 人员
        :quant 173
        :unit (s7c / 名)
        :ARG1-of (s7d / have-org-role-92
            :ARG2 (s7e / international-organization
                :name (s7f / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7g / 简称-01
                    :ARG2 (s7h / unrwa))
                :ARG0-of (s7i / 提供-01
                    :ARG1 (s7j / 援助-01
                        :mod (s7k / 人道主义)
                        :aspect process)
                    :ARG2 (s7l / 平民
                        :part (s7m / local-region
                            :name (s7n / name :op1 "加沙")))
                    :aspect state))))
    :temporal (s7o / 至
        :op1 (s7p / date-entity
            :year 2024
            :month 4
            :day 2))
    :temporal (s7q / 中
        :op1 (s7r / 行动-01
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 通过-01
    :ARG0 (s8b / 法官
        :ARG3-of (s8c / have-org-role-92
            :ARG2 (s8d / international-organization
                :name (s8e / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8f / 参与-01
            :ARG1 (s8g / 审理-01
                :ARG1 (s8h / 诉-01
                    :ARG0 (s8i / country
                        :name (s8j / name :op1 "南非"))
                    :ARG1 (s8k / 犯下-01
                        :ARG0 (s8l / country
                            :name (s8m / name :op1 "以色列"))
                        :ARG1 (s8n / 罪
                            :mod (s8o / 种族灭绝))
                        :aspect performance)
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :ARG1 (s8p / 裁决-01
        :mod (s8q / 临时)
        :aspect performance)
    :manner (s8r / 一致)
    :temporal (s8s / temporal-quantity
        :quant 3
        :unit (s8t / 天)
        :mod (s8u / 前
            :op1 (s8v / 事发-01
                :aspect performance)))
    :ARG0-of (s8w / 要求-02
        :ARG1 s8l
        :ARG2 (s8x / and
            :op1 (s8y / 保证-01
                :ARG1 (s8z / 进入-01
                    :ARG1 (s8a2 / 物资
                        :mod (s8b2 / 救援))
                    :ARG2 (s8c2 / local-region
                        :name (s8d2 / name :op1 "加沙"))
                    :manner (s8e2 / 阻碍-01
                        :polarity -
                        :ARG1 s8a2
                        :quant (s8f2 / 任何)
                        :aspect state)
                    :aspect performance)
                :aspect performance)
            :op2 (s8g2 / 保证-01
                :ARG1 (s8h2 / 供应-01
                    :ARG1 (s8i2 / 水电
                        :mod (s8j2 / 所需
                            :mod (s8k2 / 基本)
                            :topic (s8l2 / 生活)))
                    :place (s8m2 / local-region
                        :name (s8n2 / name :op1 "加沙" :op2 "地带"))
                    :aspect endeavor)
                :aspect performance)
            :op3 (s8o2 / 展开-01
                :ARG1 (s8p2 / 救援-01
                    :mod (s8q2 / 人道主义)
                    :aspect process)
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 写道-01
    :ARG2 (s9b / 裁决-01
        :mod (s9c / 临时)
        :aspect performance)
    :ARG1 (s9d / and-but
        :op1 (s9e / 面临-01
            :polarity -
            :ARG0 (s9f / local-region
                :name (s9g / name :op1 "加沙"))
            :ARG1 (s9h / 危机
                :mod (s9i / 大饥荒))
            :aspect activity)
        :op2 (s9j / 发生-01
            :ARG0 (s9k / 大饥荒)
            :ARG1 s9f
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 报告-01
    :ARG0 (s10b / 观察员
        :ARG3-of (s10c / have-org-role-92
            :ARG2 (s10d / international-organization
                :name (s10e / name :op1 "联合国"))))
    :ARG1 (s10f / 死亡-01
        :ARG1 (s10g / 人
            :quant 31
            :ARG2-of (s10h / include-91
                :ARG1 (s10i / 人
                    :quant 27
                    :ARG1-of (s10j / identity-91
                        :ARG2 (s10k / 儿童)))))
        :cause (s10l / or
            :op1 (s10m / 营养不良-01
                :aspect state)
            :op2 (s10n / 脱水-00
                :aspect state))
        :place (s10o / local-region
            :name (s10p / name :op1 "加沙"))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 创办-01
        :ARG0 (s11c / person
            :name (s11d / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
            :ARG1-of (s11e / identity-91
                :ARG2 (s11f / and
                    :op1 (s11g / 厨师
                        :mod (s11h / 著名))
                    :op2 (s11i / 老板
                        :mod (s11j / 餐馆)))))
        :ARG1 (s11k / international-organization
            :name (s11l / name :op1 "世界" :op2 "中央" :op3 "厨房")
            :mod (s11m / 人道主义))
        :aspect performance)
    :op2 (s11n / 致力于-01
        :ARG0 s11k
        :ARG1 (s11o / 提供-01
            :ARG1 (s11p / 援助-01
                :mod (s11q / 食品)
                :aspect process)
            :ARG2 (s11r / and
                :op1 (s11s / 灾民)
                :op2 (s11t / 难民)
                :ARG1-of (s11u / 影响-01
                    :ARG0 (s11v / or
                        :op1 (s11w / 灾害
                            :mod (s11x / 自然))
                        :op2 (s11y / 冲突
                            :mod (s11z / 武装)))
                    :aspect state)
                :place (s11a2 / 各地
                    :part (s11b2 / 世界)))
            :aspect habitual)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 开火-01
        :ARG0 (s12c / 狙击手
            :possessor-of (s12d / armed-organization
                :name (s12e / name :op1 "国防军")
                :possessor-of (s12f / country
                    :name (s12g / name :op1 "以色列"))))
        :ARG1 (s12h / 汽车
            :possessor-of (s12i / international-organization
                :name (s12j / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12k / temporal-quantity
            :quant 2
            :unit (s12l / 天)
            :mod (s12m / 前
                :op1 (s12n / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s12o / 投诉-01
        :ARG0 s12i
        :ARG2 s12f
        :temporal (s12p / 立刻)
        :aspect performance)
    :op3 (s12q / 要求-02
        :ARG0 s12i
        :ARG1 s12f
        :ARG2 (s12r / 保障-01
            :ARG1 (s12s / 安全
                :possessor-of (s12t / 人员
                    :mod (s12u / 人道)
                    :mod (s12v / 工作)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / 卸下-01
    :ARG0 (s13b / international-organization
        :name (s13c / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13d / 粮食
        :quant (s13e / 约
            :op1 100)
        :unit (s13f / 公吨)
        :ARG1-of (s13g / 用于-01
            :ARG2 (s13h / 救援-01
                :mod (s13i / 人道主义)
                :aspect process)
            :aspect state))
    :source (s13j / 货船
        :place (s13k / 港口
            :part (s13l / 北部
                :part (s13m / local-region
                    :name (s13n / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13o / temporal-quantity
        :quant 1
        :unit (s13p / 小时)
        :mod (s13q / 前
            :op1 (s13r / 发生-01
                :ARG0 (s13s / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 前往-01
    :ARG0 (s14b / 货车
        :quant 1
        :unit (s14c / 辆)
        :possessor-of (s14d / 组织)
        :ARG0-of (s14e / 运送-01
            :ARG1 (s14f / 物资
                :mod (s14g / 救援))
            :aspect state))
    :ARG1 (s14h / 仓库
        :ARG1-of (s14i / 位于-01
            :ARG2 (s14j / city
                :name (s14k / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG1-of (s14l / 用以-01
            :ARG2 (s14m / 存放-01
                :ARG1 (s14n / 粮食
                    :mod (s14o / 救援))
                :aspect state)
            :aspect state))
    :manner (s14p / 护送-01
        :ARG0 (s14q / 车队
            :ARG2-of (s14r / 组成-01
                :ARG1 (s14s / 汽车
                    :quant 3
                    :unit (s14t / 辆))
                :aspect state))
        :ARG1 s14b
        :aspect performance)
    :temporal (s14u / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / and
        :op1 (s15c / 卸下-01
            :ARG0 (s15d / 车队)
            :ARG1 (s15e / 粮食)
            :aspect performance)
        :op2 (s15f / 离开-01
            :ARG0 s15d
            :ARG1 (s15g / 仓库)
            :aspect performance))
    :op2 (s15h / 命中-01
        :ARG0 (s15i / 导弹
            :mod (s15j / 小型)
            :mod (s15k / 精确制导)
            :possessor-of (s15l / 无人机
                :possessor-of (s15m / 军队
                    :possessor-of (s15n / country
                        :name (s15o / name :op1 "以色列")))))
        :ARG1 (s15p / 汽车
            :ord (s15q / ordinal-entity
                :value 1
                :unit (s15r / 辆)))
        :temporal (s15s / 首先)
        :aspect performance)
    :op3 (s15t / and
        :op1 (s15u / 移动-01
            :ARG1 (s15v / 人员
                :ARG0-of (s15w / 存活-01
                    :aspect performance))
            :ARG2 (s15x / 车
                :ord (s15y / ordinal-entity
                    :value 2
                    :unit (s15z / 辆)))
            :aspect performance)
        :op2 (s15a2 / 逃跑-01
            :ARG0 s15v
            :aspect endeavor)
        :op3 (s15b2 / 呼救-01
            :ARG0 s15v
            :ARG1 (s15c2 / 上级)
            :instrument (s15d2 / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 命中-01
        :ARG0 (s16c / 导弹)
        :ARG1 (s16d / 车
            :ord (s16e / ordinal-entity
                :value 2
                :unit (s16f / 辆)))
        :temporal (s16g / 后
            :op1 (s16h / 行驶-01
                :ARG0 s16d
                :duration (s16i / temporal-quantity
                    :quant 数十
                    :unit (s16j / 秒钟))
                :aspect endeavor))
        :mod (s16k / 也)
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16d
        :ARG1 (s16m / 位置
            :ARG1-of (s16n / 击毁-01
                :ARG1 (s16o / 汽车
                    :ord (s16p / ordinal-entity
                        :value 1
                        :unit (s16q / 辆)))
                :aspect performance))
        :ARG2 (s16r / distance-quantity
            :quant (s16s / 约
                :op1 900)
            :unit (s16t / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17b / and
        :op1 (s17c / 移动-01
            :ARG1 (s17d / 幸存者)
            :ARG2 (s17e / 汽车
                :ord (s17f / ordinal-entity
                    :value 3
                    :unit (s17g / 辆)))
            :aspect performance)
        :op2 (s17h / 逃命-01
            :ARG0 s17d
            :aspect endeavor))
    :ARG2 (s17i / and
        :op1 (s17j / 袭击-01
            :ARG0 (s17k / 无人机)
            :ARG1 s17d
            :ord (s17l / ordinal-entity
                :value 3)
            :temporal (s17m / 后
                :op1 (s17n / 驶离-01
                    :ARG0 s17d
                    :ARG1 (s17o / 地点
                        :place-of (s17p / 袭击-01
                            :ARG1 (s17q / 车
                                :ord (s17r / ordinal-entity
                                    :value 2
                                    :unit (s17s / 辆)))
                            :aspect performance))
                    :extent (s17t / distance-quantity
                        :quant (s17u / 约
                            :op1 1.6)
                        :unit (s17v / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17w / 身亡-01
            :ARG0 (s17x / 工作者
                :quant 7
                :unit (s17y / 名)
                :mod (s17z / 人道)
                :part (s17a2 / 车队))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 长达-01
        :ARG0 (s18c / 距离
            :mod (s18d / 整个)
            :ARG1-of (s18e / 逃离-01
                :ARG1 (s18f / 追杀-01
                    :aspect activity)
                :aspect performance))
        :ARG1 (s18g / distance-quantity
            :quant 2.43
            :unit (s18h / 公里))
        :aspect state)
    :op2 (s18i / 命中-01
        :ARG1 (s18j / 车
            :quant 每一
            :unit (s18k / 辆)
            :mod (s18l / 几乎))
        :manner (s18m / 精确)
        :temporal (s18n / 中
            :op1 (s18o / 过程))
        :aspect performance)
    :op3 (s18p / 命中-01
        :ARG1 (s18q / 车
            :ord (s18r / ordinal-entity
                :value 2
                :unit (s18s / 辆)))
        :manner (s18t / 直接)
        :degree intensifier
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / but-91
    :ARG1 (s19b / and
        :op1 (s19c / 得到-01
            :ARG0 (s19d / 军队
                :possessor-of (s19e / country
                    :name (s19f / name :op1 "以色列")))
            :ARG1 (s19g / 情报
                :ARG1-of (s19h / 称-01
                    :ARG2 (s19i / 发现-01
                        :ARG1 (s19j / 混-01
                            :ARG1 (s19k / 人员
                                :quant 1
                                :unit (s19l / 名)
                                :mod (s19m / 武装)
                                :ARG0-of (s19n / 持有-01
                                    :ARG1 (s19o / 枪械)
                                    :aspect state))
                            :place (s19p / 货车)
                            :aspect state)
                        :temporal (s19q / 当时)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s19r / contrast-91
            :ARG1 (s19s / 停留-01
                :ARG1 (s19t / and
                    :op1 s19k
                    :op2 s19p)
                :place (s19u / 仓库)
                :aspect state)
            :ARG2 (s19v / 离开-01
                :ARG0 (s19w / 车队
                    :possessor-of (s19x / international-organization
                        :name (s19y / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19u
                :manner (s19z / 路线
                    :ARG1-of (s19a2 / 获得-01
                        :ARG0 s19w
                        :ARG2 s19d
                        :ARG1-of (s19b2 / 批准-01
                            :aspect performance)
                        :temporal (s19c2 / 事先)
                        :aspect performance))
                :aspect performance)))
    :ARG2 (s19d2 / 下达-01
        :ARG0 (s19e2 / 部门
            :ARG0-of (s19f2 / 负责-01
                :ARG1 (s19g2 / 确保-01
                    :ARG1 (s19h2 / 安全
                        :possessor-of (s19i2 / 路线
                            :mod (s19j2 / 行驶)
                            :possessor-of s19w))
                    :aspect state)
                :aspect state))
        :ARG1 (s19k2 / 命令
            :mod (s19l2 / 攻击))
        :ARG2 (s19m2 / 操作员
            :mod (s19n2 / 无人机))
        :purpose (s19o2 / 确保-01
            :ARG1 (s19p2 / 安全
                :mod (s19q2 / 交通路线))
            :aspect state)
        :aspect performance)
    :ARG1-of (s19r2 / have-source-91
        :ARG2 s19d))

# ::snt 20
# sentence level graph:
(s20a / 指出-01
    :ARG0 (s20b / international-organization
        :name (s20c / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20d / but-91
        :ARG1 (s20e / 印有-01
            :ARG0 (s20f / 标志
                :possessor-of (s20g / 团体))
            :ARG1 (s20h / and
                :op1 (s20i / 车顶)
                :op2 (s20j / 侧面)
                :part (s20k / 汽车
                    :part (s20l / 车队)))
            :manner (s20m / 清楚)
            :aspect state)
        :ARG2 (s20n / 发动-01
            :ARG0 (s20o / 军队
                :possessor-of (s20p / country
                    :name (s20q / name :op1 "以色列")))
            :ARG1 (s20r / 袭击-01
                :ARG1 s20l
                :place (s20s / 去冲突地带
                    :ARG1-of (s20t / identity-91
                        :ARG2 (s20u / deconflicted-zone))
                    :ARG1-of (s20v / 控制-01
                        :ARG0 s20o
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 进行-01
        :ARG0 (s21c / association
            :name (s21d / name :op1 "啤令猫")
            :mod (s21e / 调查报导))
        :ARG1 (s21f / 分析-01
            :mod (s21g / 影像)
            :aspect performance)
        :aspect performance)
    :op2 (s21h / 报导-01
        :ARG0 s21c
        :ARG1 (s21i / exist-91
            :ARG1 (s21j / 空袭-01
                :mod (s21k / 这次)
                :aspect performance)
            :ARG2 (s21l / 特征
                :possessor-of (s21m / 空袭-01
                    :mod (s21n / 精准)
                    :possessor-of (s21o / country
                        :name (s21p / name :op1 "以色列"))
                    :aspect habitual))
            :aspect state)
        :aspect performance)
    :op3 (s21q / identity-91
        :ARG1 (s21r / 坐标
            :mod (s21s / 全球定位)
            :possessor-of (s21t / 空袭-01
                :ord (s21u / ordinal-entity :value 1)
                :aspect performance))
        :ARG2 (s21v / and
            :op1 (s21w / 北纬
                :quant 31.4118
                :unit (s21x / °))
            :op2 (s21y / 东经
                :quant 34.3231
                :unit (s21z / °)))
        :aspect state)
    :op4 (s21a2 / identity-91
        :ARG1 (s21b2 / 坐标
            :possessor-of (s21c2 / 空袭-01
                :ord (s21d2 / ordinal-entity :value 2)
                :aspect performance))
        :ARG2 (s21e2 / and
            :op1 (s21f2 / 北纬
                :quant 31.4168
                :unit (s21g2 / °))
            :op2 (s21h2 / 东经
                :quant 34.3290
                :unit (s21i2 / °)))
        :aspect state)
    :op5 (s21j2 / identity-91
        :ARG1 (s21k2 / 坐标
            :possessor-of (s21l2 / 空袭-01
                :ord (s21m2 / ordinal-entity :value 3)
                :aspect performance))
        :ARG2 (s21n2 / and
            :op1 (s21o2 / 北纬
                :quant 31.4005
                :unit (s21p2 / °))
            :op2 (s21q2 / 东经
                :quant 34.3115
                :unit (s21r2 / °)))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 离-02
        :ARG0 (s22c / 位置
            :ARG1-of (s22d / 发生-01
                :ARG0 (s22e / 空袭-01
                    :ord (s22f / ordinal-entity :value 2)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s22g / 空袭-01
            :ord (s22h / ordinal-entity :value 1)
            :aspect performance)
        :ARG2 (s22i / distance-quantity
            :quant 800
            :unit (s22j / 米))
        :aspect state)
    :op2 (s22k / 离-02
        :ARG0 (s22l / 空袭-01
            :ord (s22m / ordinal-entity :value 3)
            :aspect performance)
        :ARG1 (s22n / 位置
            :possessor-of (s22o / 空袭-01
                :ord (s22p / ordinal-entity :value 2)
                :aspect performance))
        :ARG2 (s22q / distance-quantity
            :quant 1.6
            :unit (s22r / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / contrast-91
    :ARG1 (s23b / 指定-01
        :ARG0 (s23c / country
            :name (s23d / name :op1 "以色列"))
        :ARG1 (s23e / 道路
            :part (s23f / 地点
                :mod (s23g / 遇袭-00
                    :ord (s23h / ordinal-entity :value 2)
                    :aspect performance)))
        :ARG2 (s23i / 人道主义援助可用道路
            :ARG1-of (s23j / identity-91
                :ARG2 (s23k / accessible-road-for-humanitarian-aid)))
        :aspect performance)
    :ARG2 (s23l / have-place-91
        :ARG1 (s23m / 地点
            :mod (s23n / 遇袭-00
                :ord (s23o / ordinal-entity :value 3)
                :aspect performance))
        :ARG2 (s23p / 旁边
            :op1 (s23q / 公路
                :mod (s23r / 这条)))
        :aspect state)
    :ARG1-of (s23s / have-source-91
        :ARG2 (s23t / international-organization
            :name (s23u / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
            :ARG1-of (s23v / identity-91
                :ARG2 (s23w / ocha)))))

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 移送-01
        :ARG0 (s24c / association
            :name (s24d / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月会"))
        :ARG1 (s24e / 工作者
            :quant 7
            :unit (s24f / 名)
            :mod (s24g / 人道)
            :possessor-of (s24h / international-organization
                :name (s24i / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24j / 穿着-01
                :ARG1 (s24k / 装备
                    :mod (s24l / 保护))
                :aspect state))
        :ARG2 (s24m / facility
            :name (s24n / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24o / city
                :name (s24p / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (s24q / 抢救-01
            :aspect performance)
        :aspect performance)
    :ARG2 (s24r / 不治身亡-01
        :ARG0 s24e
        :temporal (s24s / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 运-02
    :ARG1 (s25b / 遗体)
    :ARG2 (s25c / 医院
        :part (s25d / 南部
            :part (s25e / local-region
                :name (s25f / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / contrast-91
    :ARG1 (s26b / 运回-01
        :ARG1 (s26c / 遗体
            :possessor-of (s26d / 人员
                :quant 6
                :unit (s26e / 名)
                :mod (s26f / 外籍)
                :mod (s26g / 工作)))
        :ARG2 (s26h / 原居国)
        :path (s26i / country
            :name (s26j / name :op1 "埃及"))
        :temporal (s26k / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :ARG2 (s26l / 葬-01
        :ARG1 (s26m / 雇员
            :mod (s26n / country
                :name (s26o / name :op1 "巴勒斯坦")))
        :place (s26p / local-region
            :name (s26q / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / include-91
        :ARG1 (s27c / and
            :op1 (s27d / 人
                :quant 1
                :ARG1-of (s27e / identity-91
                    :ARG2 (s27f / 人
                        :mod (s27g / country
                            :name (s27h / name :op1 "巴勒斯坦"))
                        :ARG0-of (s27i / 原居于-01
                            :ARG1 (s27j / city
                                :name (s27k / name :op1 "拉法")
                                :part (s27l / 南部
                                    :part (s27m / local-region
                                        :name (s27n / name :op1 "加沙"))))
                            :aspect state))))
            :op2 (s27o / 人
                :quant 1
                :ARG0-of (s27p / 来自-01
                    :ARG1 (s27q / country
                        :name (s27r / name :op1 "波兰"))
                    :aspect state))
            :op3 (s27s / 人
                :quant 1
                :ARG0-of (s27t / 来自-01
                    :ARG1 (s27u / country
                        :name (s27v / name :op1 "澳大利亚"))
                    :aspect state))
            :op4 (s27w / 人
                :quant 1
                :ARG0-of (s27x / have-91
                    :ARG2 (s27y / 国籍
                        :mod (s27z / 双重)
                        :mod (s27a2 / and
                            :op1 (s27b2 / country
                                :name (s27c2 / name :op1 "美国"))
                            :op2 (s27d2 / country
                                :name (s27e2 / name :op1 "加拿大"))))
                    :aspect state))
            :op5 (s27f2 / 人
                :quant 3
                :mod (s27g2 / 另外)
                :ARG0-of (s27h2 / 来自-01
                    :ARG1 (s27i2 / country
                        :name (s27j2 / name :op1 "英国"))
                    :aspect state)))
        :ARG2 (s27k2 / 遇难者)
        :aspect state)
    :op2 (s27l2 / 服役-01
        :ARG0 (s27m2 / 工作者
            :quant 2
            :unit (s27n2 / 名)
            :mod (s27o2 / 人道)
            :mod (s27p2 / 遇难)
            :mod (s27q2 / nationality
                :name (s27r2 / name :op1 "英国")))
        :place (s27s2 / armed-organization
            :name (s27t2 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / contrast-91
    :ARG1 (s28b / 要求-02
        :ARG0 (s28c / 家属
            :possessor-of (s28d / 工作者
                :mod (s28e / 人道)
                :mod (s28f / nationality
                    :name (s28g / name :op1 "澳大利亚"))))
        :ARG2 (s28h / 调查-01
            :ARG1 (s28i / 涉及-01
                :ARG0 (s28j / 事件)
                :ARG1 (s28k / 罪行
                    :mod (s28l / 战争))
                :polarity umr-unknown
                :aspect state)
            :aspect performance)
        :aspect performance)
    :ARG2 (s28m / and
        :op1 (s28n / 拒绝-01
            :ARG0 (s28o / 家属
                :possessor-of (s28p / 工作者
                    :mod (s28q / 人道)
                    :mod (s28r / nationality
                        :name (s28s / name :op1 "美加"))))
            :ARG1 (s28t / 接受-01
                :ARG0 s28o
                :ARG1 (s28u / 道歉-01
                    :ARG0 (s28v / country
                        :name (s28w / name :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28x / 要求-02
            :ARG0 s28o
            :ARG2 (s28y / 展开-01
                :ARG1 (s28z / 调查-01
                    :mod (s28a2 / 独立)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op3 (s28b2 / 要求-02
            :ARG0 s28o
            :ARG1 (s28c2 / country
                :name (s28d2 / name :op1 "美国"))
            :ARG2 (s28e2 / 停止-01
                :ARG0 s28c2
                :ARG1 (s28f2 / 提供-01
                    :ARG0 s28c2
                    :ARG1 (s28g2 / 武器)
                    :ARG2 s28v
                    :aspect habitual)
                :aspect performance)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29a / but-91
    :ARG1 (s29b / 计划-01
        :ARG0 (s29c / international-organization
            :name (s29d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29e / 协调-01
            :ARG1 (s29f / 供应-01
                :ARG1 (s29g / 粮食
                    :quant 340
                    :unit (s29h / 公吨))
                :ARG2 (s29i / 平民
                    :part (s29j / local-region
                        :name (s29k / name :op1 "加沙")))
                :aspect endeavor)
            :aspect endeavor)
        :aspect state)
    :ARG2 (s29l / and
        :op1 (s29m / 折返-01
            :ARG0 (s29n / 船队
                :mod (s29o / 货船)
                :ord (s29p / ordinal-entity
                    :value 2
                    :unit (s29q / 队))
                :ARG0-of (s29r / 前往-01
                    :ARG1 s29j
                    :purpose (s29s / 运送-01
                        :ARG1 (s29t / 粮食
                            :mod (s29u / 救援))
                        :aspect endeavor)
                    :aspect endeavor))
            :ARG2 (s29v / country
                :name (s29w / name :op1 "塞浦路斯"))
            :temporal (s29x / date-entity
                :month 4
                :day 3)
            :temporal (s29y / 后
                :op1 (s29z / 宣布-01
                    :ARG0 s29c
                    :ARG1 (s29a2 / 暂停-01
                        :ARG1 (s29b2 / 行动-01
                            :mod (s29c2 / 人道主义)
                            :place s29j
                            :aspect process)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29d2 / identity-91
            :ARG1 (s29e2 / 粮食
                :quant (s29f2 / 约
                    :op1 240)
                :unit (s29g2 / 公吨)
                :ARG1-of (s29h2 / 运载-01
                    :ARG0 s29n
                    :aspect state))
            :ARG2 (s29i2 / 批
                :ord 2
                :part (s29j2 / 粮
                    :mod (s29k2 / 援助)))
            :aspect state)
        :op3 (s29l2 / identity-91
            :ARG1 (s29m2 / 批次
                :ord 1
                :quant 100
                :unit (s29n2 / 公吨))
            :ARG2 (s29o2 / 批
                :ARG1-of (s29p2 / 卸下-01
                    :path (s29q2 / 港口
                        :part (s29r2 / 北部
                            :part s29j))
                    :temporal (s29s2 / 前
                        :op1 (s29t2 / 空袭-01
                            :mod (s29u2 / 本次)
                            :mod (s29v2 / 事件)
                            :aspect performance))
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1i)
               (document-creation-time :before s1c)
               (s1i :overlap s1r)
               (document-creation-time :before s2b)
               (document-creation-time :before s3b)
               (document-creation-time :before s3n)
               (s3l :before s3b)
               (document-creation-time :before s3y)
               (document-creation-time :before s3d2)
               (document-creation-time :before s4c)
               (document-creation-time :before s4h)
               (document-creation-time :before s4i)
               (document-creation-time :before s5b)
               (s5b :before s5i)
               (s5i :before s5p)
               (document-creation-time :before s5o)
               (document-creation-time :before s6a)
               (document-creation-time :before s7a)
               (document-creation-time :before s8a)
               (document-creation-time :before s8v)
               (document-creation-time :before s9a)
               (document-creation-time :before s10a)
               (document-creation-time :before s10f)
               (present-reference :overlap s11b)
               (present-reference :overlap s11n)
               (document-creation-time :before s12b)
               (document-creation-time :before s12o)
               (document-creation-time :before s12q)
               (document-creation-time :before s13a)
               (document-creation-time :before s14a)
               (s13a :before s14a)
               (document-creation-time :before s15c)
               (s15c :before s15h)
               (s15h :before s15u)
               (s15u :before s16b)
               (s16b :before s17j)
               (document-creation-time :before s17c)
               (document-creation-time :before s17w)
               (document-creation-time :before s18i)
               (document-creation-time :before s19c)
               (document-creation-time :before s19d2)
               (document-creation-time :before s20a)
               (document-creation-time :before s20n)
               (document-creation-time :before s21b)
               (document-creation-time :before s21h)
               (document-creation-time :before s22b)
               (document-creation-time :before s23b)
               (document-creation-time :before s24b)
               (s24b :before s24r)
               (document-creation-time :before s25a)
               (document-creation-time :before s26b)
               (document-creation-time :before s26l)
               (document-creation-time :before s27l2)
               (document-creation-time :before s28b)
               (document-creation-time :before s28n)
               (document-creation-time :before s28x)
               (document-creation-time :before s28b2)
               (document-creation-time :before s29b)
               (document-creation-time :before s29m)
               (s29z :before s29m))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1c)
            (author :full-affirmative s1i)
            (author :full-affirmative s1r)
            (author :full-affirmative s2a)
            (author :full-affirmative s2b)
            (author :full-affirmative s2g)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3l)
            (author :full-affirmative s3n)
            (author :full-affirmative s3o)
            (author :full-affirmative s3r)
            (author :full-affirmative s3v)
            (author :full-affirmative s3y)
            (author :full-affirmative s3d2)
            (author :full-affirmative s3e2)
            (author :full-affirmative s4c)
            (author :full-affirmative s4h)
            (author :full-affirmative s4i)
            (author :full-affirmative s4k)
            (author :full-affirmative s4l)
            (author :full-affirmative s4n)
            (author :full-affirmative s4u)
            (author :full-affirmative s5b)
            (author :full-affirmative s5i)
            (author :full-affirmative s5m)
            (author :full-affirmative s5o)
            (author :full-affirmative s5p)
            (author :full-affirmative s6a)
            (author :full-affirmative s6k)
            (author :full-affirmative s7a)
            (author :full-affirmative s7i)
            (author :full-affirmative s7r)
            (author :full-affirmative s8a)
            (author :full-affirmative s8f)
            (author :full-affirmative s8g)
            (author :full-affirmative s8h)
            (author :full-affirmative s8k)
            (author :full-affirmative s8v)
            (author :full-affirmative s8w)
            (author :full-affirmative s8y)
            (author :full-affirmative s8z)
            (author :full-negative s8e2)
            (author :full-affirmative s8g2)
            (author :full-affirmative s8h2)
            (author :full-affirmative s8o2)
            (author :full-affirmative s8p2)
            (author :full-affirmative s9a)
            (author :full-negative s9e)
            (author :full-affirmative s9j)
            (author :full-affirmative s10a)
            (author :full-affirmative s10f)
            (author :full-affirmative s10m)
            (author :full-affirmative s10n)
            (author :full-affirmative s11b)
            (author :full-affirmative s11n)
            (author :full-affirmative s11o)
            (author :full-affirmative s11u)
            (author :full-affirmative s12b)
            (author :full-affirmative s12n)
            (author :full-affirmative s12o)
            (author :full-affirmative s12q)
            (author :full-affirmative s12r)
            (author :full-affirmative s13a)
            (author :full-affirmative s13g)
            (author :full-affirmative s13h)
            (author :full-affirmative s13r)
            (author :full-affirmative s13s)
            (author :full-affirmative s14a)
            (author :full-affirmative s14e)
            (author :full-affirmative s14i)
            (author :full-affirmative s14l)
            (author :full-affirmative s14m)
            (author :full-affirmative s14p)
            (author :full-affirmative s14r)
            (author :full-affirmative s15c)
            (author :full-affirmative s15f)
            (author :full-affirmative s15h)
            (author :full-affirmative s15u)
            (author :full-affirmative s15w)
            (author :full-affirmative s15a2)
            (author :full-affirmative s15b2)
            (author :full-affirmative s16b)
            (author :full-affirmative s16h)
            (author :full-affirmative s16l)
            (author :full-affirmative s16n)
            (author :full-affirmative s17c)
            (author :full-affirmative s17h)
            (author :full-affirmative s17j)
            (author :full-affirmative s17n)
            (author :full-affirmative s17p)
            (author :full-affirmative s17w)
            (author :full-affirmative s18b)
            (author :full-affirmative s18e)
            (author :full-affirmative s18f)
            (author :full-affirmative s18i)
            (author :full-affirmative s18p)
            (author :full-affirmative s19c)
            (author :full-affirmative s19h)
            (author :full-affirmative s19i)
            (author :full-affirmative s19j)
            (author :full-affirmative s19n)
            (author :full-affirmative s19s)
            (author :full-affirmative s19v)
            (author :full-affirmative s19a2)
            (author :full-affirmative s19b2)
            (author :full-affirmative s19d2)
            (author :full-affirmative s19f2)
            (author :full-affirmative s19g2)
            (author :full-affirmative s19o2)
            (author :full-affirmative s20a)
            (author :full-affirmative s20e)
            (author :full-affirmative s20n)
            (author :full-affirmative s20r)
            (author :full-affirmative s20v)
            (author :full-affirmative s21b)
            (author :full-affirmative s21f)
            (author :full-affirmative s21h)
            (author :full-affirmative s21i)
            (author :full-affirmative s21j)
            (author :full-affirmative s21q)
            (author :full-affirmative s21a2)
            (author :full-affirmative s21j2)
            (author :full-affirmative s22b)
            (author :full-affirmative s22d)
            (author :full-affirmative s22k)
            (author :full-affirmative s23b)
            (author :full-affirmative s23l)
            (author :full-affirmative s24b)
            (author :full-affirmative s24j)
            (author :full-affirmative s24q)
            (author :full-affirmative s24r)
            (author :full-affirmative s25a)
            (author :full-affirmative s26b)
            (author :full-affirmative s26l)
            (author :full-affirmative s27b)
            (author :full-affirmative s27i)
            (author :full-affirmative s27p)
            (author :full-affirmative s27t)
            (author :full-affirmative s27x)
            (author :full-affirmative s27h2)
            (author :full-affirmative s27l2)
            (author :full-affirmative s28b)
            (author :full-affirmative s28h)
            (author :full-affirmative s28i)
            (author :full-affirmative s28n)
            (author :full-affirmative s28t)
            (author :full-affirmative s28u)
            (author :full-affirmative s28x)
            (author :full-affirmative s28y)
            (author :full-affirmative s28z)
            (author :full-affirmative s28b2)
            (author :full-affirmative s28e2)
            (author :full-affirmative s28f2)
            (author :full-affirmative s29b)
            (author :full-affirmative s29e)
            (author :full-affirmative s29f)
            (author :full-affirmative s29m)
            (author :full-affirmative s29r)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29a2)
            (author :full-affirmative s29b2)
            (author :full-affirmative s29d2)
            (author :full-affirmative s29h2)
            (author :full-affirmative s29l2)
            (author :full-affirmative s29p2)
            (author :full-affirmative s29t2))
    :coref ((s1i :same-event s2g)
            (s1i :same-event s3e2)
            (s1i :same-event s4u)
            (s1i :same-event s13s)
            (s1i :same-event s21j)
            (s8v :same-event s12n)
            (s2b :same-event s17w)
            (s1i :same-event s29t2)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / 案
        :mod (s1b / 遇袭-00
            :ARG1 (s1c / 车队
                :possessor-of (s1d / international-organization
                    :name (s1e / name :op1 "世界" :op2 "中央" :op3 "厨房")
                    :mod (s1f / 人道主义)))
            :place (s1g / local-region
                :name (s1h / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1j / 空袭-01
        :ARG0 (s1k / armed-organization
            :name (s1l / name :op1 "国防军")
            :possessor-of (s1m / country
                :name (s1n / name :op1 "以色列")))
        :ARG1 s1c
        :frequency 3
        :unit (s1o / 次)
        :temporal (s1p / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1q / 晚))
        :temporal (s1r / 时
            :op1 (s1s / 提供-01
                :ARG0 s1c
                :ARG1 (s1t / 援助-01
                    :mod (s1u / 人道)
                    :ARG1 (s1v / 粮食)
                    :aspect process)
                :place (s1w / city
                    :name (s1x / name :op1 "代尔拜莱赫")
                    :part (s1y / 中部
                        :part (s1z / local-region
                            :name (s1z2 / name :op1 "加沙地带"))))
                :aspect activity))
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / have-cause-91
    :ARG1 (s2b / 身亡-01
        :ARG0 (s2c / 工作者
            :quant 7
            :unit (s2d / 名)
            :mod (s2e / 人道)
            :part (s2f / 车队))
        :aspect performance)
    :ARG2 (s2g / 袭击-01
        :mod (s2h / 这)
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3c / international-organization
            :name (s3d / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3e / 暂停-01
            :ARG1 (s3f / 行动-01
                :ARG0 s3c
                :mod (s3g / 援助-01
                    :mod (s3h / 人道)
                    :aspect process)
                :place (s3i / local-region
                    :name (s3j / name :op1 "加沙地带"))
                :aspect process)
            :aspect performance)
        :temporal (s3k / 后
            :op1 (s3l / 发生-01
                :ARG0 (s3m / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3n / 指出-01
        :ARG0 s3c
        :ARG1 (s3o / 饶恕-01
            :polarity -
            :ARG1 (s3p / 行为
                :mod (s3q / and
                    :op1 (s3r / 作为-02
                        :ARG0 (s3s / 粮食)
                        :ARG1 (s3t / 武器
                            :mod (s3u / 战争))
                        :aspect habitual)
                    :op2 (s3v / 袭击-01
                        :ARG1 (s3w / person
                            :ARG0-of (s3x / 援助-01
                                :mod (s3y / 人道)
                                :aspect process))
                        :aspect habitual)))
            :aspect state)
        :aspect performance)
    :op3 (s3z / 表示-01
        :ARG0 (s3a2 / 领袖
            :part (s3b2 / 国
                :mod (s3c2 / 各)
                :mod (s3d2 / 世界)))
        :ARG1 (s3e2 / 震惊-01
            :ARG1 s3a2
            :aspect state)
        :aspect performance)
    :op4 (s3f2 / 谴责-01
        :ARG0 s3a2
        :ARG1 (s3g2 / 空袭-01
            :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / but-91
    :ARG1 (s4b / and
        :op1 (s4c / 承认-01
            :ARG0 (s4d / country
                :name (s4e / name :op1 "以色列"))
            :ARG1 (s4f / 责任)
            :temporal (s4g / 立刻)
            :aspect performance)
        :op2 (s4h / 道歉-01
            :ARG0 s4d
            :aspect performance))
    :ARG2 (s4i / 坚持-01
        :ARG0 (s4j / 以方)
        :ARG1 (s4l / identity-91
            :ARG1 (s4m / 空袭-01
                :mod (s4n / 这)
                :aspect performance)
            :ARG2 (s4o / 意外
                :mod (s4p / 不幸)
                :cause (s4q / 以为-01
                    :ARG0 s4j
                    :ARG1 (s4r / 混入-01
                        :ARG1 (s4s / 成员
                            :mod (s4t / 武装)
                            :ARG1-of (s4u / have-org-role-92
                                :ARG2 (s4v / armed-organization
                                    :name (s4w / name :op1 "哈马斯"))))
                        :place (s4x / 中
                            :op1 (s4y / 车队))
                        :aspect performance)
                    :mod (s4z / 误)
                    :aspect state))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5b / 发动-01
        :ARG0 (s5c / armed-organization
            :name (s5d / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5f / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5g / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5h / and
        :op1 (s5i / 予以-01
            :ARG0 (s5j / country
                :name (s5k / name :op1 "以色列"))
            :ARG1 (s5l / 反击-01
                :aspect performance)
            :temporal (s5m / 随即)
            :aspect performance)
        :op2 (s5n / 宣战-01
            :ARG0 s5j
            :ARG1 s5c
            :aspect performance))
    :op3 (s5o / 爆发-01
        :ARG1 (s5p / war
            :name (s5q / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 面临-01
    :ARG0 (s6b / local-region
        :name (s6c / name :op1 "加沙地带"))
    :ARG1 (s6d / 饥荒
        :mod (s6e / 人为)
        :mod (s6f / 大))
    :temporal (s6g / 后
        :op1 (s6h / 此))
    :cause (s6i / 缘故
        :ARG2-of (s6j / include-91
            :ARG1 (s6k / 封锁-01
                :ARG0 (s6l / country
                    :name (s6m / name :op1 "以色列"))
                :ARG1 (s6n / local-region
                    :name (s6o / name :op1 "加沙地带"))
                :aspect process)))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7a / 身亡-01
    :ARG0 (s7b / 人员
        :quant 173
        :unit (s7c / 名)
        :mod (s7d / 工作)
        :ARG1-of (s7e / have-org-role-92
            :ARG2 (s7f / international-organization
                :name (s7g / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7h / 简称-01
                    :ARG2 (s7i / unrwa))
                :ARG0-of (s7j / 提供-01
                    :ARG1 (s7k / 援助-01
                        :mod (s7l / 人道主义)
                        :aspect process)
                    :ARG2 (s7m / 平民
                        :part (s7n / local-region
                            :name (s7o / name :op1 "加沙")))
                    :aspect state))))
    :temporal (s7p / 至
        :op1 (s7q / date-entity :year 2024 :month 4 :day 2))
    :temporal (s7r / 中
        :op1 (s7s / 行动-01
            :aspect process))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 通过-01
    :ARG0 (s8b / 法官
        :ARG3-of (s8c / have-org-role-92
            :ARG2 (s8d / international-organization
                :name (s8e / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8f / 参与-01
            :ARG1 (s8g / 审理-01
                :ARG1 (s8h / 诉-00
                    :ARG0 (s8i / country
                        :name (s8j / name :op1 "南非"))
                    :ARG1 (s8k / country
                        :name (s8l / name :op1 "以色列"))
                    :ARG2 (s8m / 犯下-01
                        :ARG0 s8k
                        :ARG1 (s8n / 罪
                            :mod (s8o / 种族灭绝))
                        :aspect performance)
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :manner (s8p / 一致)
    :ARG1 (s8q / 裁决-01
        :mod (s8r / 临时)
        :ARG0-of (s8s / 要求-02
            :ARG1 (s8t / country
                :name (s8u / name :op1 "以色列"))
            :ARG2 (s8v / and
                :op1 (s8w / 保证-01
                    :ARG1 (s8x / 进入-01
                        :ARG1 (s8y / 物资
                            :mod (s8z / 救援-01
                                :aspect process))
                        :ARG2 (s8a2 / local-region
                            :name (s8b2 / name :op1 "加沙"))
                        :manner (s8c2 / 阻碍-01
                            :polarity -
                            :mod (s8d2 / 任何)
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :op2 (s8e2 / 保证-01
                    :ARG1 (s8f2 / 供应-01
                        :ARG1 (s8g2 / 水电
                            :mod (s8h2 / 所需)
                            :mod (s8i2 / 基本生活))
                        :place (s8j2 / local-region
                            :name (s8k2 / name :op1 "加沙地带"))
                        :aspect endeavor)
                    :aspect performance)
                :op3 (s8l2 / 展开-01
                    :ARG1 (s8m2 / 救援-01
                        :mod (s8n2 / 人道主义)
                        :aspect process)
                    :aspect performance))
            :aspect performance))
    :temporal (s8o2 / temporal-quantity
        :quant 3
        :unit (s8p2 / 天)
        :mod (s8q2 / 前
            :op1 (s8r2 / 事发-01
                :aspect performance)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9e / and-but
    :op1 (s9f / 面临-01
        :polarity -
        :ARG0 (s9g / local-region
            :name (s9h / name :op1 "加沙"))
        :ARG1 (s9i / 危机
            :topic (s9j / 大饥荒))
        :aspect activity)
    :op2 (s9k / 发生-01
        :ARG0 (s9l / 大饥荒)
        :ARG1 s9g
        :aspect activity)
    :quote (s9a / 写道-01
        :ARG2 (s9b / 中
            :op1 (s9c / 裁决-01
                :mod (s9d / 临时)
                :aspect performance))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 报告-01
    :ARG0 (s10b / 观察员
        :ARG3-of (s10c / have-org-role-92
            :ARG2 (s10d / international-organization
                :name (s10e / name :op1 "联合国"))))
    :ARG1 (s10f / 死亡-01
        :ARG1 (s10g / 人
            :quant 31
            :ARG2-of (s10h / include-91
                :ARG1 (s10i / 人
                    :quant 27
                    :ARG1-of (s10j / identity-91
                        :ARG2 (s10k / 儿童)))))
        :cause (s10l / or
            :op1 (s10m / 营养不良-01
                :aspect state)
            :op2 (s10n / 脱水-01
                :aspect state))
        :place (s10o / local-region
            :name (s10p / name :op1 "加沙"))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 创办-01
        :ARG0 (s11c / person
            :name (s11d / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
            :ARG1-of (s11e / identity-91
                :ARG2 (s11f / and
                    :op1 (s11g / 厨师
                        :mod (s11h / 著名))
                    :op2 (s11i / 老板
                        :mod (s11j / 餐馆)))))
        :ARG1 (s11k / international-organization
            :name (s11l / name :op1 "世界" :op2 "中央" :op3 "厨房")
            :mod (s11m / 人道主义))
        :aspect performance)
    :op2 (s11n / 致力于-01
        :ARG0 s11k
        :ARG1 (s11o / 提供-01
            :ARG1 (s11p / 援助-01
                :mod (s11q / 食品)
                :aspect process)
            :ARG2 (s11r / and
                :op1 (s11s / 灾民)
                :op2 (s11t / 难民)
                :ARG1-of (s11u / 影响-01
                    :ARG0 (s11v / or
                        :op1 (s11w / 灾害
                            :mod (s11x / 自然))
                        :op2 (s11y / 冲突
                            :mod (s11z / 武装-01
                                :aspect process)))
                    :aspect state))
            :place (s11a2 / 地
                :mod (s11b2 / 世界)
                :mod (s11c2 / 各))
            :aspect habitual)
        :aspect habitual))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 开火-01
        :ARG0 (s12c / 狙击手
            :possessor-of (s12d / armed-organization
                :name (s12e / name :op1 "国防军")
                :possessor-of (s12f / country
                    :name (s12g / name :op1 "以色列"))))
        :ARG1 (s12h / 汽车
            :possessor-of (s12i / international-organization
                :name (s12j / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12k / temporal-quantity
            :quant 2
            :unit (s12l / 天)
            :mod (s12m / 前
                :op1 (s12n / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s12o / and
        :op1 (s12p / 投诉-01
            :ARG0 (s12q / international-organization
                :name (s12r / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG2 (s12s / country
                :name (s12t / name :op1 "以色列"))
            :temporal (s12u / 立刻)
            :aspect performance)
        :op2 (s12v / 要求-02
            :ARG0 s12q
            :ARG1 s12s
            :ARG2 (s12w / 保障-01
                :ARG1 (s12x / 安全
                    :possessor-of (s12y / 人员
                        :mod (s12z / 人道)
                        :mod (s12a2 / 工作)))
                :aspect state)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / 卸下-01
    :ARG0 (s13b / international-organization
        :name (s13c / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13d / 粮食
        :quant (s13e / 约 :op1 100)
        :unit (s13f / 公吨)
        :ARG1-of (s13g / 用于-01
            :ARG2 (s13h / 救援-01
                :mod (s13i / 人道主义)
                :aspect process)
            :aspect state))
    :source (s13j / 货船
        :place (s13k / 港口
            :part (s13l / 北部
                :part (s13m / local-region
                    :name (s13n / name :op1 "加沙地带")))))
    :temporal (s13o / temporal-quantity
        :quant 1
        :unit (s13p / 小时)
        :mod (s13q / 前
            :op1 (s13r / 发生-01
                :ARG0 (s13s / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 前往-01
    :ARG0 (s14b / 货车
        :quant 1
        :unit (s14c / 辆)
        :possessor-of (s14d / 组织
            :mod (s14e / 该))
        :ARG0-of (s14f / 运送-01
            :ARG1 (s14g / 物资
                :mod (s14h / 救援))
            :aspect state)
        :ARG1-of (s14i / 护送-01
            :ARG0 (s14j / 车队
                :ARG1-of (s14k / 组成-01
                    :ARG2 (s14l / 汽车
                        :quant 3
                        :unit (s14m / 辆))
                    :aspect state))
            :aspect performance))
    :ARG1 (s14n / 仓库
        :ARG0-of (s14o / 位于-01
            :ARG1 (s14p / city
                :name (s14q / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG0-of (s14r / 用以-01
            :ARG1 (s14s / 存放-01
                :ARG1 (s14t / 粮食
                    :mod (s14u / 救援))
                :aspect state)
            :aspect state))
    :temporal (s14v / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / 命中-01
        :ARG0 (s15c / 导弹
            :mod (s15d / 小型)
            :mod (s15e / 精确)
            :mod (s15f / 制导)
            :possessor-of (s15g / 无人机
                :possessor-of (s15h / 军队
                    :possessor-of (s15i / country
                        :name (s15j / name :op1 "以色列")))))
        :ARG1 (s15k / 汽车
            :ord (s15l / ordinal-entity :value 1 :unit (s15m / 辆)))
        :temporal (s15n / 首先)
        :temporal (s15o / 后
            :op1 (s15p / and
                :op1 (s15q / 卸下-01
                    :ARG0 (s15r / 车队)
                    :ARG1 (s15s / 粮食)
                    :aspect performance)
                :op2 (s15t / 离开-01
                    :ARG0 s15r
                    :ARG1 (s15u / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15v / and
        :op1 (s15w / 移动-01
            :ARG1 (s15x / 人员
                :ARG0-of (s15y / 存活-01
                    :aspect performance))
            :ARG2 (s15z / 车
                :ord (s15a2 / ordinal-entity :value 2 :unit (s15b2 / 辆)))
            :aspect performance)
        :op2 (s15c2 / 逃跑-01
            :ARG0 s15x
            :aspect performance)
        :op3 (s15d2 / 呼救-01
            :ARG0 s15x
            :ARG2 (s15e2 / 上级)
            :instrument (s15f2 / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 命中-01
        :ARG0 (s16c / 导弹)
        :ARG1 (s16d / 车
            :ord (s16e / ordinal-entity :value 2 :unit (s16f / 辆)))
        :temporal (s16g / 后
            :op1 (s16h / 行驶-01
                :ARG0 s16d
                :duration (s16i / temporal-quantity
                    :quant (s16j / 数十)
                    :unit (s16k / 秒钟))
                :aspect endeavor))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16d
        :ARG1 (s16m / 位置
            :place-of (s16n / 击毁-01
                :ARG1 (s16o / 汽车
                    :ord (s16p / ordinal-entity :value 1 :unit (s16q / 辆)))
                :aspect performance))
        :ARG2 (s16r / distance-quantity
            :quant (s16s / 约 :op1 900)
            :unit (s16t / 米)
            :mod (s16u / 仅))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17b / and
        :op1 (s17c / 移动-01
            :ARG1 (s17d / 幸存者)
            :ARG2 (s17e / 汽车
                :ord (s17f / ordinal-entity :value 3 :unit (s17g / 辆)))
            :aspect performance)
        :op2 (s17h / 继续-01
            :ARG0 s17d
            :ARG1 (s17i / 逃命-01
                :ARG0 s17d
                :aspect endeavor)
            :aspect performance))
    :ARG2 (s17j / and
        :op1 (s17k / 袭击-01
            :ARG0 (s17l / 无人机)
            :ARG1 s17d
            :ord (s17m / ordinal-entity :value 3)
            :temporal (s17n / 后
                :op1 (s17o / 驶离-01
                    :ARG1 s17d
                    :ARG2 (s17p / 地点
                        :place-of (s17q / 袭击-01
                            :ARG1 (s17r / 车
                                :ord (s17s / ordinal-entity :value 2 :unit (s17t / 辆)))
                            :aspect performance))
                    :extent (s17u / distance-quantity
                        :quant (s17v / 约 :op1 1.6)
                        :unit (s17w / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17x / 身亡-01
            :ARG0 (s17y / 工作者
                :quant 7
                :unit (s17z / 名)
                :mod (s17a2 / 人道)
                :part (s17b2 / 车队))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 长达-01
        :ARG0 (s18c / 距离
            :mod (s18d / 逃离-01
                :ARG1 (s18e / 追杀-01
                    :aspect process)
                :aspect process)
            :mod (s18f / 整个))
        :ARG2 (s18g / distance-quantity
            :quant 2.43
            :unit (s18h / 公里))
        :aspect state)
    :op2 (s18i / 命中-01
        :ARG1 (s18j / 车
            :mod (s18k / 几乎)
            :mod (s18l / 每)
            :quant 1
            :unit (s18m / 辆))
        :manner (s18n / 精确)
        :temporal (s18o / 中
            :op1 (s18p / 过程))
        :aspect performance)
    :op3 (s18q / 命中-01
        :ARG1 (s18r / 车
            :ord (s18s / ordinal-entity :value 2 :unit (s18t / 辆)))
        :manner (s18u / 直接
            :degree intensifier)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / but-91
    :ARG1 (s19b / 得到-01
        :ARG0 (s19c / 军队
            :possessor-of (s19d / country
                :name (s19e / name :op1 "以色列")))
        :ARG1 (s19f / 情报
            :ARG0-of (s19g / 称-01
                :ARG1 (s19h / and
                    :op1 (s19i / 发现-01
                        :ARG1 (s19j / 混-01
                            :ARG1 (s19k / 人员
                                :quant 1
                                :unit (s19l / 名)
                                :mod (s19m / 武装)
                                :ARG0-of (s19n / 持有-01
                                    :ARG1 (s19o / 枪械)
                                    :aspect state))
                            :place (s19p / 中
                                :op1 (s19q / 货车
                                    :mod (s19r / 该)))
                            :aspect state)
                        :temporal (s19s / 当时)
                        :aspect performance)
                    :op2 (s19t / contrast-91
                        :ARG1 (s19u / 停留-01
                            :ARG0 (s19v / and
                                :op1 s19k
                                :op2 s19q)
                            :place (s19w / 仓库)
                            :aspect state)
                        :ARG2 (s19x / 离开-01
                            :ARG0 (s19y / 车队
                                :possessor-of (s19z / international-organization
                                    :name (s19a2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                            :ARG1 s19w
                            :path (s19b2 / 路线
                                :ARG1-of (s19c2 / 批准-01
                                    :ARG0 s19c
                                    :temporal (s19d2 / 事先)
                                    :aspect performance))
                            :aspect performance)))
                :aspect performance))
        :ARG1-of (s19e2 / have-source-91
            :ARG2 s19c)
        :aspect performance)
    :ARG2 (s19f2 / 下达-01
        :ARG0 (s19g2 / 部门
            :ARG0-of (s19h2 / 负责-01
                :ARG1 (s19i2 / 确保-01
                    :ARG1 (s19j2 / 安全
                        :possessor-of (s19k2 / 路线
                            :mod (s19l2 / 行驶)
                            :possessor-of s19y))
                    :aspect state)
                :aspect state))
        :ARG1 (s19m2 / 命令
            :mod (s19n2 / 攻击))
        :ARG2 (s19o2 / 操作员
            :mod (s19p2 / 无人机))
        :purpose (s19q2 / 确保-01
            :ARG1 (s19r2 / 安全
                :possessor-of (s19s2 / 路线
                    :mod (s19t2 / 交通)))
            :aspect state)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 指出-01
    :ARG0 (s20b / international-organization
        :name (s20c / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20d / but-91
        :ARG1 (s20e / 印有-01
            :ARG0 (s20f / 标志
                :possessor-of (s20g / 团体
                    :mod (s20h / 该)))
            :ARG1 (s20i / and
                :op1 (s20j / 车顶
                    :part (s20k / 汽车
                        :part (s20l / 车队)))
                :op2 (s20m / 侧面
                    :part s20k))
            :manner (s20n / 清楚)
            :aspect state)
        :ARG2 (s20o / 发动-01
            :ARG0 (s20p / 军队
                :possessor-of (s20q / country
                    :name (s20r / name :op1 "以色列")))
            :ARG1 (s20s / 袭击-01
                :ARG1 s20l
                :place (s20t / 去冲突地带
                    :ARG1-of (s20u / identity-91
                        :ARG2 (s20v / deconflicted-zone))
                    :ARG1-of (s20w / 控制-01
                        :ARG0 s20p
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / 分析-01
        :ARG0 (s21c / association
            :name (s21d / name :op1 "啤令猫")
            :mod (s21e / 调查)
            :mod (s21f / 报导))
        :ARG1 (s21g / 影像)
        :aspect performance)
    :op2 (s21h / 报导-01
        :ARG0 s21c
        :ARG1 (s21i / exist-91
            :ARG1 (s21j / 空袭-01
                :mod (s21k / 这次)
                :aspect performance)
            :ARG2 (s21l / 特征
                :possessor-of (s21m / 空袭-01
                    :ARG0 (s21n / country
                        :name (s21o / name :op1 "以色列"))
                    :mod (s21p / 精准)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op3 (s21q / identity-91
        :ARG1 (s21r / 坐标
            :mod (s21s / 全球定位)
            :possessor-of (s21t / 空袭-01
                :ord (s21u / ordinal-entity :value 1)
                :aspect performance))
        :ARG2 (s21v / and
            :op1 (s21w / 北纬 :quant 31.4118 :unit (s21x / °))
            :op2 (s21y / 东经 :quant 34.3231 :unit (s21z / °)))
        :aspect state)
    :op4 (s21a2 / contrast-91
        :ARG1 (s21b2 / identity-91
            :ARG1 (s21c2 / 坐标
                :possessor-of (s21d2 / 空袭-01
                    :ord (s21e2 / ordinal-entity :value 2)
                    :aspect performance))
            :ARG2 (s21f2 / and
                :op1 (s21g2 / 北纬 :quant 31.4168 :unit (s21h2 / °))
                :op2 (s21i2 / 东经 :quant 34.3290 :unit (s21j2 / °)))
            :aspect state)
        :ARG2 (s21k2 / identity-91
            :ARG1 (s21l2 / 坐标
                :possessor-of (s21m2 / 空袭-01
                    :ord (s21n2 / ordinal-entity :value 3)
                    :aspect performance))
            :ARG2 (s21o2 / and
                :op1 (s21p2 / 北纬 :quant 31.4005 :unit (s21q2 / °))
                :op2 (s21r2 / 东经 :quant 34.3115 :unit (s21s2 / °)))
            :aspect state)))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 离-02
        :ARG0 (s22c / 位置
            :place-of (s22d / 发生-01
                :ARG0 (s22e / 空袭-01
                    :ord (s22f / ordinal-entity :value 2)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s22g / 空袭-01
            :ord (s22h / ordinal-entity :value 1)
            :aspect performance)
        :ARG2 (s22i / distance-quantity
            :quant 800
            :unit (s22j / 米))
        :aspect state)
    :op2 (s22k / 离-02
        :ARG0 (s22l / 空袭-01
            :ord (s22m / ordinal-entity :value 3)
            :aspect performance)
        :ARG1 (s22n / 位置
            :possessor-of (s22o / 空袭-01
                :ord (s22p / ordinal-entity :value 2)
                :aspect performance))
        :ARG2 (s22q / distance-quantity
            :quant 1.6
            :unit (s22r / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / contrast-91
    :ARG1 (s23b / 指定-01
        :ARG0 (s23c / country
            :name (s23d / name :op1 "以色列"))
        :ARG1 (s23e / 道路
            :part (s23f / 地点
                :mod (s23g / 遇袭-00
                    :mod (s23h / 头)
                    :quant 2
                    :unit (s23i / 次)
                    :aspect performance)))
        :ARG2 (s23j / 人道主义援助可用道路
            :ARG1-of (s23k / identity-91
                :ARG2 (s23l / accessible-road-for-humanitarian-aid)))
        :ARG1-of (s23m / have-source-91
            :ARG2 (s23n / international-organization
                :name (s23o / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23p / identity-91
                    :ARG2 (s23q / ocha))))
        :aspect performance)
    :ARG2 (s23r / have-place-91
        :ARG1 (s23s / 地点
            :mod (s23t / 遇袭-00
                :ord (s23u / ordinal-entity :value 3)
                :aspect performance))
        :ARG2 (s23v / 旁边
            :op1 (s23w / 公路
                :mod (s23x / 这)
                :unit (s23y / 条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 移送-01
        :ARG0 (s24c / association
            :name (s24d / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24e / 工作者
            :quant 7
            :unit (s24f / 名)
            :mod (s24g / 人道)
            :part (s24h / international-organization
                :name (s24i / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24j / 穿着-01
                :ARG1 (s24k / 装备
                    :mod (s24l / 保护))
                :aspect state))
        :ARG2 (s24m / facility
            :name (s24n / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :part (s24o / city
                :name (s24p / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (s24q / 抢救-01
            :aspect performance)
        :aspect performance)
    :ARG2 (s24r / 不治身亡-01
        :ARG0 s24e
        :temporal (s24s / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 运-02
    :ARG1 (s25b / 遗体)
    :ARG2 (s25c / 医院
        :part (s25d / 南部
            :part (s25e / local-region
                :name (s25f / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / contrast-91
    :ARG1 (s26b / 运回-01
        :ARG1 (s26c / 遗体
            :possessor-of (s26d / 人员
                :quant 6
                :unit (s26e / 名)
                :mod (s26f / 外籍)
                :mod (s26g / 工作)))
        :ARG2 (s26h / 原居国)
        :path (s26i / country
            :name (s26j / name :op1 "埃及"))
        :temporal (s26k / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26l / 葬-01
        :ARG1 (s26m / 雇员
            :mod (s26n / country
                :name (s26o / name :op1 "巴勒斯坦")))
        :place (s26p / local-region
            :name (s26q / name :op1 "加沙地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27b / include-91
        :ARG1 (s27c / and
            :op1 (s27d / 人
                :quant 1
                :ARG1-of (s27e / identity-91
                    :ARG2 (s27f / 人
                        :mod (s27g / country
                            :name (s27h / name :op1 "巴勒斯坦"))
                        :ARG0-of (s27i / 原居-00
                            :place (s27j / city
                                :name (s27k / name :op1 "拉法")
                                :part (s27l / 南部
                                    :part (s27m / local-region
                                        :name (s27n / name :op1 "加沙"))))
                            :aspect state))))
            :op2 (s27o / 人
                :quant 1
                :ARG0-of (s27p / 来自-01
                    :ARG1 (s27q / country
                        :name (s27r / name :op1 "波兰"))
                    :aspect state))
            :op3 (s27s / 人
                :quant 1
                :ARG0-of (s27t / 来自-01
                    :ARG1 (s27u / country
                        :name (s27v / name :op1 "澳大利亚"))
                    :aspect state))
            :op4 (s27w / 人
                :quant 1
                :ARG1-of (s27x / have-91
                    :ARG2 (s27y / 国籍
                        :mod (s27z / 双重)
                        :mod (s27a2 / and
                            :op1 (s27b2 / country
                                :name (s27c2 / name :op1 "美国"))
                            :op2 (s27d2 / country
                                :name (s27e2 / name :op1 "加拿大"))))
                    :aspect state))
            :op5 (s27f2 / 人
                :quant 3
                :ARG0-of (s27g2 / 来自-01
                    :ARG1 (s27h2 / country
                        :name (s27i2 / name :op1 "英国"))
                    :aspect state)))
        :ARG2 (s27j2 / 遇难者)
        :aspect state)
    :op2 (s27k2 / 服役-01
        :ARG0 (s27l2 / 工作者
            :quant 2
            :unit (s27m2 / 名)
            :mod (s27n2 / nationality
                :name (s27o2 / name :op1 "英国"))
            :mod (s27p2 / 人道)
            :ARG0-of (s27q2 / 遇难-00
                :aspect performance))
        :place (s27r2 / armed-organization
            :name (s27s2 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / contrast-91
    :ARG1 (s28b / 要求-02
        :ARG0 (s28c / 家属
            :possessor-of (s28d / 工作者
                :mod (s28e / nationality
                    :name (s28f / name :op1 "澳大利亚"))
                :mod (s28g / 人道)))
        :ARG2 (s28h / 调查-01
            :ARG1 (s28i / 涉及-01
                :polarity umr-unknown
                :ARG0 (s28j / 事件)
                :ARG1 (s28k / 罪行
                    :mod (s28l / 战争))
                :aspect state)
            :aspect performance)
        :aspect performance)
    :ARG2 (s28m / and
        :op1 (s28n / 拒绝-01
            :ARG0 (s28o / 家属
                :possessor-of (s28p / 工作者
                    :mod (s28q / nationality
                        :name (s28r / name :op1 "美加"))
                    :mod (s28s / 人道)))
            :ARG1 (s28t / 接受-01
                :ARG1 (s28u / 道歉-01
                    :ARG0 (s28v / country
                        :name (s28w / name :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28x / 要求-02
            :ARG0 s28o
            :ARG2 (s28y / 展开-01
                :ARG1 (s28z / 调查-01
                    :mod (s28a2 / 独立)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op3 (s28b2 / 要求-02
            :ARG0 s28o
            :ARG1 (s28c2 / country
                :name (s28d2 / name :op1 "美国"))
            :ARG2 (s28e2 / 停止-01
                :ARG1 (s28f2 / 提供-01
                    :ARG0 s28c2
                    :ARG1 (s28g2 / 武器)
                    :ARG2 (s28h2 / country
                        :name (s28i2 / name :op1 "以色列"))
                    :aspect habitual)
                :aspect performance)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29c / 计划-01
            :ARG0 (s29d / international-organization
                :name (s29e / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1 (s29f / 协调-01
                :ARG1 (s29g / 供应-01
                    :ARG1 (s29h / 粮食
                        :quant 340
                        :unit (s29i / 公吨))
                    :ARG2 (s29j / 平民
                        :part (s29k / local-region
                            :name (s29l / name :op1 "加沙")))
                    :aspect endeavor)
                :aspect endeavor)
            :aspect state)
        :ARG2 (s29m / 折返-01
            :ARG0 (s29n / 船队
                :mod (s29o / 货船)
                :ord (s29p / ordinal-entity :value 2 :unit (s29q / 队))
                :ARG0-of (s29r / 前往-01
                    :ARG1 (s29s / local-region
                        :name (s29t / name :op1 "加沙"))
                    :purpose (s29u / 运送-01
                        :ARG1 (s29v / 粮食
                            :mod (s29w / 救援))
                        :aspect endeavor)
                    :aspect endeavor))
            :ARG1 (s29x / country
                :name (s29y / name :op1 "塞浦路斯"))
            :temporal (s29z / date-entity :month 4 :day 3)
            :temporal (s29a2 / 后
                :op1 (s29b2 / 宣布-01
                    :ARG0 s29d
                    :ARG1 (s29c2 / 暂停-01
                        :ARG1 (s29d2 / 行动-01
                            :mod (s29e2 / 人道主义)
                            :place (s29f2 / local-region
                                :name (s29g2 / name :op1 "加沙"))
                            :aspect process)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op2 (s29h2 / identity-91
        :ARG1 (s29i2 / 粮食
            :quant (s29j2 / 约 :op1 240)
            :unit (s29k2 / 公吨)
            :ARG1-of (s29l2 / 运载-01
                :ARG0 s29n
                :aspect state))
        :ARG2 (s29m2 / 批
            :ord (s29n2 / ordinal-entity :value 2)
            :part (s29o2 / 粮
                :mod (s29p2 / 援助)))
        :aspect state)
    :op3 (s29q2 / identity-91
        :ARG1 (s29r2 / 批次
            :ord (s29s2 / ordinal-entity :value 1)
            :quant 100
            :unit (s29t2 / 公吨))
        :ARG2 (s29u2 / 批
            :ARG1-of (s29v2 / 卸下-01
                :path (s29w2 / 港口
                    :part (s29x2 / 北部
                        :part (s29y2 / local-region
                            :name (s29z2 / name :op1 "加沙"))))
                :temporal (s29a3 / 前
                    :op1 (s29b3 / 空袭-01
                        :mod (s29c3 / 本次)
                        :aspect performance))
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (document-creation-time :before s1j)
               (s1j :overlap s1s)
               (document-creation-time :before s2b)
               (document-creation-time :before s2g)
               (document-creation-time :before s3b)
               (s3b :before s3l)
               (document-creation-time :before s3n)
               (document-creation-time :before s3z)
               (document-creation-time :before s3f2)
               (document-creation-time :before s4c)
               (document-creation-time :before s4h)
               (document-creation-time :before s4i)
               (document-creation-time :before s5g)
               (document-creation-time :before s5b)
               (s5b :before s5i)
               (s5b :before s5n)
               (s5b :before s5o)
               (document-creation-time :before s6a)
               (document-creation-time :before s7q)
               (document-creation-time :before s7a)
               (document-creation-time :before s8a)
               (document-creation-time :before s8r2)
               (document-creation-time :before s9a)
               (document-creation-time :before s9k)
               (document-creation-time :before s10a)
               (document-creation-time :before s10f)
               (present-reference :overlap s11b)
               (present-reference :overlap s11n)
               (document-creation-time :before s12b)
               (document-creation-time :before s12p)
               (document-creation-time :before s12v)
               (document-creation-time :before s13a)
               (document-creation-time :before s13r)
               (document-creation-time :before s14a)
               (document-creation-time :before s15b)
               (s15b :before s15q)
               (s15b :before s15t)
               (document-creation-time :before s15w)
               (document-creation-time :before s15c2)
               (document-creation-time :before s15d2)
               (document-creation-time :before s16b)
               (document-creation-time :before s16l)
               (document-creation-time :before s17c)
               (document-creation-time :before s17k)
               (document-creation-time :before s17x)
               (document-creation-time :before s18i)
               (document-creation-time :before s18q)
               (document-creation-time :before s19i)
               (document-creation-time :before s19f2)
               (document-creation-time :before s20o)
               (document-creation-time :before s20a)
               (document-creation-time :before s21b)
               (document-creation-time :before s21h)
               (document-creation-time :before s22d)
               (document-creation-time :before s23b)
               (document-creation-time :before s24b)
               (s24b :before s24r)
               (document-creation-time :before s25a)
               (document-creation-time :before s26k)
               (document-creation-time :before s26b)
               (document-creation-time :before s26l)
               (document-creation-time :before s27k2)
               (document-creation-time :before s28b)
               (document-creation-time :before s28n)
               (document-creation-time :before s29z)
               (document-creation-time :before s29m)
               (document-creation-time :before s29b2)
               (document-creation-time :before s29v2))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1j)
            (author :full-affirmative s1s)
            (author :full-affirmative s2b)
            (author :full-affirmative s2g)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3l)
            (author :full-affirmative s3n)
            (author :full-negative s3o)
            (author :full-affirmative s3z)
            (author :full-affirmative s3e2)
            (author :full-affirmative s3f2)
            (author :full-affirmative s4c)
            (author :full-affirmative s4h)
            (author :full-affirmative s4i)
            (author :full-affirmative s4q)
            (author :full-affirmative s5b)
            (author :full-affirmative s5i)
            (author :full-affirmative s5n)
            (author :full-affirmative s5o)
            (author :full-affirmative s6a)
            (author :full-affirmative s6k)
            (author :full-affirmative s7a)
            (author :full-affirmative s8a)
            (author :full-affirmative s8s)
            (author :full-affirmative s8w)
            (author :full-negative s8c2)
            (author :full-affirmative s8e2)
            (author :full-affirmative s8l2)
            (author :full-negative s9f)
            (author :full-affirmative s9k)
            (author :full-affirmative s9a)
            (author :full-affirmative s10a)
            (author :full-affirmative s10f)
            (author :full-affirmative s11b)
            (author :full-affirmative s11n)
            (author :full-affirmative s12b)
            (author :full-affirmative s12p)
            (author :full-affirmative s12v)
            (author :full-affirmative s13a)
            (author :full-affirmative s14a)
            (author :full-affirmative s15b)
            (author :full-affirmative s15w)
            (author :full-affirmative s15c2)
            (author :full-affirmative s15d2)
            (author :full-affirmative s16b)
            (author :full-affirmative s16l)
            (author :full-affirmative s17c)
            (author :full-affirmative s17h)
            (author :full-affirmative s17k)
            (author :full-affirmative s17x)
            (author :full-affirmative s18b)
            (author :full-affirmative s18i)
            (author :full-affirmative s18q)
            (author :full-affirmative s19b)
            (author :full-affirmative s19g)
            (author :full-affirmative s19f2)
            (author :full-affirmative s20a)
            (author :full-affirmative s20e)
            (author :full-affirmative s20o)
            (author :full-affirmative s21b)
            (author :full-affirmative s21h)
            (author :full-affirmative s22b)
            (author :full-affirmative s22k)
            (author :full-affirmative s23b)
            (author :full-affirmative s24b)
            (author :full-affirmative s24r)
            (author :full-affirmative s25a)
            (author :full-affirmative s26b)
            (author :full-affirmative s26l)
            (author :full-affirmative s27k2)
            (author :full-affirmative s28b)
            (author :full-affirmative s28n)
            (author :full-affirmative s28x)
            (author :full-affirmative s28b2)
            (author :full-affirmative s29c)
            (author :full-affirmative s29m)
            (author :full-affirmative s29b2))
    :coref ((s1j :same-event s2g)
            (s1j :same-event s4m)
            (s1j :same-event s13s)
            (s1j :same-event s21j)
            (s1j :same-event s29b3)
            (s1j :same-event s3g2)
            (s8r2 :same-event s12n)
            (s1c :same-entity s20l)))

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房" ... (17 more)
  you have, the gold does not: 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; identity-91 :ARG2 空袭-01; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 提供-01 :ARG0 车队; 援助-01 :theme 粮食; 提供-01 :temporal 当时; 当时
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 工作者 :unit 名; 名; 袭击-01 :mod 这; 这; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 行动-01 :possessor international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :aspect state; 袭击-01 :aspect performance; and :op3 and; and; and :op1 表示-01; 国 :possessor 领袖; 国; 国 :mod 各 ... (8 more)
  you have, the gold does not: international-organization :possessor 行动-01; 援助-01 :mod 人道; 援助-01 :aspect process; 行动-01 :aspect process; 宣布-01 :temporal 后; 行为 :mod and; 作为-02 :aspect habitual; 袭击-01 :aspect habitual; and :op3 表示-01; 领袖 :mod 各国; 各国; 各国 :part 世界; 表示-01 :ARG1 震惊; 震惊 ... (4 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 坚持-01 :ARG1 identity-91; 导致-01 :ARG1 意外; 以为-01 :ARG0 country; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; 坚持-01 :ARG1 导致-01; 以为-01 :ARG0 以方; 混入-01 :ARG1 成员; 成员 :mod 武装; 武装; have-org-role-92 :ARG2 armed-organization; armed-organization; armed-organization :name name; name ... (4 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 予以-01 :ARG0 country; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and
  you have, the gold does not: 予以-01 :ARG0 方面; 方面; country :possessor 方面; 予以-01 :temporal 随即; 随即; 宣战-01 :ARG0 方面; 宣战-01 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 封锁-01 :aspect performance
  you have, the gold does not: 封锁-01 :aspect activity; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :aspect state; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :mod 已; 已; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: have-org-role-92 :ARG1 人员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 援助-01 :aspect process; 平民 :part local-region; 提供-01 :aspect state; 身亡-01 :temporal 中; 中; 中 :op1 行动-01; 行动-01 :aspect performance
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 种族; 灭绝-01 :aspect performance; 诉-00 :aspect performance; 通过-01 :mod 一致; and :op2 要求-02 ... (22 more)
  you have, the gold does not: 审理-01 :ARG1 诉-01; 诉-01; 诉-01 :ARG0 country; 诉-01 :ARG1 犯下-01; 罪 :mod 种族灭绝; 种族灭绝; 诉-01 :aspect performance; 裁决-01 :mod 临时; 临时; 通过-01 :manner 一致; 通过-01 :temporal temporal-quantity; 事发-01 :aspect performance; 要求-02 :ARG0 通过-01; 进入-01 :ARG1 物资 ... (22 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; and-but :quote 写道-01; 写道-01 :aspect state
  you have, the gold does not: 面临-01 :polarity -; 危机 :mod 大饥荒; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; or :op2 脱水-01; 脱水-01; identity-91 :aspect state
  you have, the gold does not: 死亡-01 :cause or; 营养不良-01 :aspect state; or :op2 脱水-00; 脱水-00; 脱水-00 :aspect state
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; identity-91 :ARG1 international-organization; identity-91 :ARG2 组织; 组织; 创办-01 :ARG1 组织; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; 组织 :mod 人道主义; identity-91 :aspect state; 援助-01 :ARG1 食品; 援助-01 :aspect performance ... (8 more)
  you have, the gold does not: and :op1 创办-01; identity-91 :ARG1 person; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; 创办-01 :ARG1 international-organization; international-organization :mod 人道主义; 援助-01 :mod 食品; 援助-01 :aspect process; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or; or :op1 灾害 ... (3 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 要求-01; 要求-01 :ARG0 international-organization; 要求-01 :ARG1 country ... (7 more)
  you have, the gold does not: armed-organization :possessor 狙击手; temporal-quantity :quant 2; and :op2 投诉-01; 投诉-01 :temporal 立刻; 立刻; and :op3 要求-02; 要求-02; 要求-02 :ARG0 international-organization; 要求-02 :ARG1 country; 要求-02 :ARG2 保障-01; 人员 :mod 人道; 人员 :mod 工作; 工作; 保障-01 :aspect performance ... (1 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 北部 :part country-region; country-region; country-region :name name; temporal-quantity :quant 一; 一
  you have, the gold does not: 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect process; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant 1
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :mod 该; 该; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01 :ARG1 city; 用以-01 :ARG0 仓库; 用以-01 :ARG1 存放-01; 粮食 :mod 救援-01; 救援-01 ... (7 more)
  you have, the gold does not: 物资 :mod 救援; 救援; 运送-01 :aspect state; 位于-01 :ARG1 仓库; 位于-01 :ARG2 city; 用以-01 :ARG1 仓库; 用以-01 :ARG2 存放-01; 粮食 :mod 救援; 救援; 存放-01 :aspect state; 组成-01 :ARG2 车队; 护送-01 :ARG1 货车; 前往-01 :temporal 尔后; 尔后 ... (1 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: 导弹 :mod 无人机; 导弹 :mod 制导; 制导; 制导 :mod 精确; 精确; 军队 :possessor 导弹; 汽车 :part 车队; 移动-01 :ARG0 人员; 存活-01 :aspect state; 移动-01 :goal 车; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; and :op2 呼救-01
  you have, the gold does not: 导弹 :mod 精确制导; 精确制导; 无人机 :possessor 导弹; 军队 :possessor 无人机; 命中-01 :temporal 首先; 首先; 移动-01 :ARG1 人员; 存活-01 :aspect performance; 移动-01 :ARG2 车; and :op2 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect endeavor; and :op3 呼救-01
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 数十; 击毁-01 :place 位置
  you have, the gold does not: 行驶-01 :ARG0 车; 命中-01 :mod 也; 也; 击毁-01 :ARG1 位置
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车; 遭到-01 :ARG1 袭击-01; ordinal-entity :unit 次 ... (5 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; and; and :op1 移动-01; 移动-01 :ARG1 幸存者; and :op2 逃命-01; 逃命-01 :ARG0 幸存者; but-91 :ARG2 and; and; and :op1 袭击-01; 袭击-01 :ARG1 幸存者; 袭击-01 :temporal 后; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点 ... (1 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :mode expressive
  you have, the gold does not: 逃离-01 :ARG1 距离; 车 :quant 每一; 车 :unit 辆; 车 :mod 几乎; 辆; 命中-01 :degree intensifier
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车; 货车 :mod 该; 该 ... (39 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 称-01 :ARG1 情报; 称-01; 称-01 :ARG2 发现-01; 发现-01 :ARG1 混-01; 混-01; 混-01 :ARG1 人员; 人员 :mod 武装; 武装; 混-01 :place 货车; 混-01 :aspect state; 称-01 :aspect performance; and :op2 contrast-91 ... (24 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 团体 :mod 该; 该; 汽车 :possessor and; 车队 :part 汽车; 车队; 发动-01 :place 去冲突地带
  you have, the gold does not: and :part 汽车; 汽车 :part 车队; 袭击-01 :place 去冲突地带
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and :op1 分析-01; 分析-01 :ARG0 organization; organization; organization :name name; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; 分析-01 :ARG1 影像; and :op2 报导-01 ... (31 more)
  you have, the gold does not: and :op1 进行-01; 进行-01; 进行-01 :ARG0 association; association; association :name name; association :mod 调查报导; 调查报导; 进行-01 :ARG1 分析-01; 分析-01 :mod 影像; 进行-01 :aspect performance; 报导-01 :ARG0 association; 空袭-01 :possessor 特征; 空袭-01 :mod 精准; country :possessor 空袭-01 ... (60 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument ... (4 more)
  you have, the gold does not: and :op1 离-02; 离-02; 离-02 :ARG0 位置; 发生-01 :ARG1 位置; 发生-01; 发生-01 :ARG0 空袭-01; 发生-01 :aspect performance; 离-02 :ARG1 空袭-01; 离-02 :ARG2 distance-quantity; distance-quantity :unit 米; 米; 离-02 :aspect state; and :op2 离-02; 离-02 ... (14 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; 指定-01 :ARG2 道路 ... (16 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 指定-01; 道路 :part 地点; 地点 :mod 遇袭-00; ordinal-entity :value 2; 指定-01 :ARG2 人道主义援助可用道路; 人道主义援助可用道路; identity-91 :ARG1 人道主义援助可用道路; contrast-91 :ARG2 have-place-91; 地点 :mod 遇袭-00; 遇袭-00 :ord ordinal-entity; 旁边 :op1 公路; 公路; 公路 :mod 这条 ... (2 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01 :ARG0 organization; organization; organization :name name; name :op3 "新月"; name :op4 "会"; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization ... (6 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 移送-01 :ARG0 association; association; association :name name; name :op3 "新月会"; international-organization :possessor 工作者; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; facility :place city; name :op1 "代尔" ... (3 more)
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00; 葬-00 :ARG0 雇员; 葬-00 :place local-region; 葬-00 :aspect performance
  you have, the gold does not: contrast-91 :ARG1 运回-01; 人员 :mod 工作; 工作; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-01; 葬-01; 葬-01 :ARG1 雇员; 葬-01 :place local-region; 葬-01 :aspect performance
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person; person; person :quant 1; 来自-01 :ARG0 person ... (23 more)
  you have, the gold does not: and :op1 include-91; and :op1 人; 人; 人 :quant 1; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 人; 人; 人 :mod country; 原居于-01 :ARG0 人; 原居于-01; 原居于-01 :ARG1 city; 原居于-01 :aspect state; and :op2 人 ... (33 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 要求-01 :aspect performance; and :op2 and; and; 工作者 :mod and; and; and :op1 nationality; and :op2 nationality ... (14 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-02; 要求-02 :ARG2 调查-01; 调查-01 :ARG1 涉及-01; 涉及-01 :polarity umr-unknown; contrast-91 :ARG2 and; 工作者 :mod nationality; name :op1 "美加"; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; 调查-01 :aspect performance; 展开-01 :aspect performance; and :op3 要求-02; 要求-02 ... (3 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 计划-01 :mod 原本; 原本; 计划-01 :aspect performance; but-91 :ARG2 折返-01; 运送-01 :ARG0 船队 ... (45 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :part local-region; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队; 前往-01; 前往-01 :ARG1 local-region; 前往-01 :purpose 运送-01 ... (26 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-negative 饶恕-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)) ... (241 more)
  you have, the gold does not: (document-creation-time :before 空袭-01(s1)); (document-creation-time :before 遇袭-00(s1)); (document-creation-time :before 身亡-01(s2)); (author :full-affirmative have-cause-91(s2)); (document-creation-time :before 宣布-01(s3)); (document-creation-time :before 指出-01(s3)); (发生-01(s3) :before 宣布-01(s3)); (document-creation-time :before 表示-01(s3)); (document-creation-time :before 谴责-01(s3)); (author :full-affirmative 饶恕-01(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (document-creation-time :before 道歉-01(s4)); (document-creation-time :before 坚持-01(s4)); (空袭-01(s1) :same-event 空袭-01(s4)); (document-creation-time :before 发动-01(s5)); (发动-01(s5) :before 予以-01(s5)); (予以-01(s5) :before 爆发-01(s5)); (document-creation-time :before 宣战-01(s5)); (document-creation-time :before 面临-01(s6)); (document-creation-time :before 身亡-01(s7)); (document-creation-time :before 通过-01(s8)); (author :full-affirmative 诉-01(s8)); (author :full-affirmative 事发-01(s8)); (document-creation-time :before 死亡-01(s10)); (author :full-affirmative 营养不良-01(s10)); (author :full-affirmative 脱水-00(s10)); (present-reference :overlap 创办-01(s11)); (present-reference :overlap 致力于-01(s11)) ... (53 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房" ... (20 more)
  you have, the gold does not: 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; international-organization :mod 人道主义; identity-91 :ARG2 空袭-01; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 空袭-01 :temporal 时; 时; 时 :op1 提供-01; 提供-01 :ARG0 车队 ... (1 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 工作者 :unit 名; 名; 袭击-01 :mod 这; 这; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; name :op1 "加沙"; name :op2 "地带"; 行动-01 :possessor international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :aspect state; 袭击-01 :ARG1 援助者; 援助者; 援助者 :mod 人道; 袭击-01 :aspect performance; and :op3 and ... (10 more)
  you have, the gold does not: 行动-01 :ARG0 international-organization; 援助-01 :mod 人道; 援助-01 :aspect process; name :op1 "加沙地带"; 行动-01 :aspect process; 宣布-01 :temporal 后; 行为 :mod and; 作为-02 :aspect habitual; 袭击-01 :ARG1 person; person; 援助-01 :ARG0 person; 援助-01; 援助-01 :mod 人道; 援助-01 :aspect process ... (10 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 空袭-01 :mod 这次; 这次; 导致-01 :ARG1 意外; 导致-01; 导致-01 :ARG0 以为-01; 以为-01 :ARG0 country; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance ... (5 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; 空袭-01 :mod 这; 这; 意外 :cause 以为-01; 以为-01 :ARG0 以方; 混入-01 :ARG1 成员; 成员 :mod 武装; 武装; have-org-role-92 :ARG2 armed-organization; armed-organization ... (7 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 宣战-01 :ARG1 and
  you have, the gold does not: 予以-01 :temporal 随即; 随即; 宣战-01 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: name :op1 "加沙"; name :op2 "地带"; 面临-01 :aspect state; 封锁-01 :aspect performance
  you have, the gold does not: name :op1 "加沙地带"; local-region; local-region :name name; name; name :op1 "加沙地带"; 封锁-01 :aspect process; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :aspect state; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :mod 已; 已; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 人员 :mod 工作; 工作; have-org-role-92 :ARG1 人员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 援助-01 :aspect process; 平民 :part local-region; 提供-01 :aspect state; 身亡-01 :temporal 中; 中; 中 :op1 行动-01; 行动-01 :aspect process
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 种族; 灭绝-01 :aspect performance; 裁决-01 :aspect performance; 通过-01 :mod 一致; and :op2 要求-02; 要求-02 :ARG0 法官; and; 进入-01 :ARG0 物资; 救援-01 :aspect performance; 进入-01 :ARG1 local-region ... (15 more)
  you have, the gold does not: 罪 :mod 种族灭绝; 种族灭绝; 通过-01 :manner 一致; 裁决-01 :mod 临时; 临时; 要求-02 :ARG0 裁决-01; country; country :name name; name :op1 "以色列"; 进入-01 :ARG1 物资; 救援-01 :aspect process; 进入-01 :ARG2 local-region; name; 进入-01 :manner 阻碍-01 ... (16 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 写道-01 :ARG2 裁决-01; 写道-01 :aspect state
  you have, the gold does not: 面临-01 :polarity -; 危机 :topic 大饥荒; 写道-01 :ARG2 中; 中; 中 :op1 裁决-01; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; identity-91 :aspect state
  you have, the gold does not: 死亡-01 :cause or; 营养不良-01 :aspect state; 脱水-01 :aspect state
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; identity-91 :ARG1 international-organization; identity-91 :ARG2 组织; 组织; 创办-01 :ARG1 组织; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; 老板 :possessor 餐馆; and :mod 著名; 组织 :mod 人道主义; identity-91 :aspect state; 援助-01 :ARG1 食品; 援助-01 :aspect performance ... (13 more)
  you have, the gold does not: and :op1 创办-01; identity-91 :ARG1 person; identity-91 :ARG2 and; 厨师 :mod 著名; 老板 :mod 餐馆; 创办-01 :ARG1 international-organization; international-organization :mod 人道主义; 援助-01 :mod 食品; 援助-01 :aspect process; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or; or :op1 灾害 ... (11 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; temporal-quantity :quant 两; 两; and :op2 要求-01; 要求-01; 要求-01 :ARG0 international-organization; 要求-01 :ARG1 country; 要求-01 :ARG2 保障-01; 工作-01 :ARG0 人员; 工作-01; 工作-01 :mod 人道; 工作-01 :aspect state; 要求-01 :aspect performance
  you have, the gold does not: armed-organization :possessor 狙击手; temporal-quantity :quant 2; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; name; 投诉-01 :temporal 立刻; 立刻; and :op2 要求-02; 要求-02; 要求-02 :ARG0 international-organization; 要求-02 :ARG1 country ... (5 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 北部 :part country-region; country-region; country-region :name name; name :op1 "加沙"; name :op2 "地带"; temporal-quantity :quant 一; 一
  you have, the gold does not: 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect process; 北部 :part local-region; local-region; local-region :name name; name :op1 "加沙地带"; temporal-quantity :quant 1
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity; 前往-01 :aspect activity; 前往-01 :manner 护送-01; 车队 :quant 1; 车队 :unit 个 ... (3 more)
  you have, the gold does not: 物资 :mod 救援; 救援; 运送-01 :aspect state; 护送-01 :ARG1 货车; 组成-01 :ARG1 车队; 组成-01 :ARG2 汽车; 粮食 :mod 救援; 救援; 存放-01 :aspect state; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 制导 :mod 精确; 军队 :possessor 导弹; 汽车 :part 车队; consecutive :op3 and; 移动-01 :ARG0 人员; 存活-01 :aspect state; 移动-01 :goal 车; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; and :op2 呼救-01 ... (1 more)
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :mod 精确; 无人机 :possessor 导弹; 军队 :possessor 无人机; 命中-01 :temporal 首先; 首先; 命中-01 :temporal 后; 后; 后 :op1 and; consecutive :op2 and; 移动-01 :ARG1 人员; 存活-01 :aspect performance; 移动-01 :ARG2 车; and :op2 逃跑-01 ... (4 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  you have, the gold does not: 行驶-01 :ARG0 车; distance-quantity :mod 仅; 仅
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :purpose 继续-01; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车; 遭到-01 :ARG1 袭击-01; ordinal-entity :unit 次; 次; 遭到-01 :temporal 后 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; and; and :op1 移动-01; 移动-01 :ARG1 幸存者; and :op2 继续-01; 继续-01 :ARG0 幸存者; 逃命-01 :ARG0 幸存者; 继续-01 :aspect performance; but-91 :ARG2 and; and; and :op1 袭击-01; 袭击-01 :ARG1 幸存者; 袭击-01 :temporal 后 ... (2 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :mode expressive
  you have, the gold does not: 距离 :mod 逃离-01; 追杀-01 :aspect process; 逃离-01 :aspect process; 长达-01 :ARG2 distance-quantity; 车 :mod 几乎; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 辆; 直接 :degree intensifier
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车; 混-03 :aspect state; and :op2 停留-01 ... (37 more)
  you have, the gold does not: but-91 :ARG1 得到-01; 称-01 :ARG0 情报; 称-01; 称-01 :ARG1 and; and :op1 发现-01; 发现-01 :ARG1 混-01; 混-01; 混-01 :ARG1 人员; 人员 :mod 武装; 武装; 混-01 :place 中; 中; 中 :op1 货车; 混-01 :aspect state ... (24 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 汽车 :possessor and; 车队 :part 汽车; 车队; 发动-01 :place 去冲突地带
  you have, the gold does not: 车顶 :part 汽车; 汽车 :part 车队; 侧面 :part 汽车; 袭击-01 :place 去冲突地带
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 分析-01 :ARG0 organization; organization; organization :name name; identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG0 organization ... (29 more)
  you have, the gold does not: 分析-01 :ARG0 association; association; association :name name; association :mod 调查; 调查; association :mod 报导; 报导; 报导-01 :ARG0 association; 空袭-01 :possessor 特征; 空袭-01 :ARG0 country; 空袭-01 :mod 精准; exist-91 :aspect state; and :op3 identity-91; identity-91 :ARG1 坐标 ... (59 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument ... (4 more)
  you have, the gold does not: and :op1 离-02; 离-02; 离-02 :ARG0 位置; 发生-01 :place 位置; 发生-01; 发生-01 :ARG0 空袭-01; 发生-01 :aspect performance; 离-02 :ARG1 空袭-01; 离-02 :ARG2 distance-quantity; distance-quantity :unit 米; 米; 离-02 :aspect state; and :op2 离-02; 离-02 ... (14 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; 指定-01 :ARG2 道路 ... (17 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 指定-01; 道路 :part 地点; 地点 :mod 遇袭-00; 遇袭-00 :mod 头; 头; 遇袭-00 :quant 2; 遇袭-00 :unit 次; 次; 指定-01 :ARG2 人道主义援助可用道路; 人道主义援助可用道路; identity-91 :ARG1 人道主义援助可用道路; have-source-91 :ARG1 指定-01; contrast-91 :ARG2 have-place-91 ... (7 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 移送-01 :ARG0 organization; organization; organization :name name; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; name :op1 "代尔拜莱赫"; but-91 :op2 不治身亡-01; 不治身亡-01 :mod 全员 ... (2 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 移送-01 :ARG0 association; association; association :name name; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; name :op1 "代尔"; name :op2 "拜莱赫"; but-91 :ARG2 不治身亡-01; 不治身亡-01 :temporal 最终
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00; 葬-00 :ARG0 雇员; 葬-00 :place local-region; name :op1 "加沙"; name :op2 "地带"; 葬-00 :aspect performance
  you have, the gold does not: contrast-91 :ARG1 运回-01; 人员 :mod 工作; 工作; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-01; 葬-01; 葬-01 :ARG1 雇员; 葬-01 :place local-region; name :op1 "加沙地带"; 葬-01 :aspect performance
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person; person; person :quant 1; 来自-01 :ARG0 person ... (24 more)
  you have, the gold does not: and :op1 include-91; and :op1 人; 人; 人 :quant 1; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 人; 人; 人 :mod country; 原居-00 :ARG0 人; 原居-00; 原居-00 :place city; 原居-00 :aspect state; and :op2 人 ... (33 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 调查-01; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 要求-01 :aspect performance; and :op2 and; and; 工作者 :mod and; and; and :op1 nationality; and :op2 nationality ... (11 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-02; 要求-02 :ARG2 调查-01; 调查-01 :ARG1 涉及-01; 涉及-01 :polarity umr-unknown; contrast-91 :ARG2 and; 工作者 :mod nationality; name :op1 "美加"; 接受-01 :ARG1 道歉-01; 调查-01 :aspect performance; 展开-01 :aspect performance; and :op3 要求-02; 要求-02; 要求-02 :ARG0 家属 ... (2 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 计划-01 :mod 原本; 原本; 计划-01 :aspect performance; 运送-01 :ARG0 船队; 粮食 :mod 救援-01; 救援-01 ... (37 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :part local-region; 计划-01 :aspect state; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队; 前往-01; 前往-01 :ARG1 local-region; 前往-01 :purpose 运送-01; 粮食 :mod 救援; 救援 ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)); (author :full-affirmative 空袭-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)) ... (310 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before 空袭-01(s1)); (document-creation-time :before 身亡-01(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (document-creation-time :before 指出-01(s3)); (document-creation-time :before 表示-01(s3)); (document-creation-time :before 谴责-01(s3)); (author :full-affirmative 震惊-01(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (document-creation-time :before 道歉-01(s4)); (document-creation-time :before 坚持-01(s4)); (空袭-01(s1) :same-event 空袭-01(s4)); (document-creation-time :before 发动-01(s5)); (发动-01(s5) :before 予以-01(s5)); (发动-01(s5) :before 宣战-01(s5)); (发动-01(s5) :before 爆发-01(s5)); (document-creation-time :before 面临-01(s6)); (document-creation-time :before 身亡-01(s7)); (document-creation-time :before 通过-01(s8)); (document-creation-time :before 发生-01(s9)); (document-creation-time :before 死亡-01(s10)); (present-reference :overlap 创办-01(s11)); (present-reference :overlap 致力于-01(s11)); (document-creation-time :before 开火-01(s12)); (document-creation-time :before 投诉-01(s12)); (document-creation-time :before 要求-02(s12)); (author :full-affirmative 要求-02(s12)) ... (41 more)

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
