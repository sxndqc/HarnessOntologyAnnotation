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
- Part and whole: the smaller thing is the parent and the larger area or group is nested under it. Gold documents differ on the relation. 花莲县近海 → `(近海 :part-of (county …))` and 美国西岸 → `(西岸 :part-of (country 美国))`. But the Gaza document's gold uses `:part`, exactly as below; keep these as written:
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
- Never use the general types `location` or `geographic-entity` when a narrower type fits. NGOs and media groups without a clear narrower type take `organization`, not association: 啤令猫, 巴勒斯坦红新月会. A descriptor before the name (调查报导组织 啤令猫) → `:ARG1-of (identity-91 :ARG2 (组织 :mod …))`.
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
- 银质/铜质 ("made of silver/copper") → `:material (银质)` / `:material (铜质)`, keeping the word as written (not 银/铜).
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
- 两年后 → `(后 :op1 (s4x / 两年))`: 两年 is one concept, not a temporal-quantity (both runs still wrote temporal-quantity).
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
- Attach every event node of the graph directly to author: `(author :full-affirmative X)`. That means every one, not only the main clauses: event nouns used as modifiers (援助-01, 救援-01), 事发-01 inside 前, relative-clause verbs, and events inside reported speech, quotations, demands (要求), plans, purpose clauses and claims (坚持, 称, 以为).
- Negated events (不 / 没 / 没有 / 再也没有 / 不受阻碍) are `(author :full-negative X)`, even inside a quote. The triple alone carries the negation: do not also write `:polarity -` on the event node (gold: 不再需要 使用, 不 接受, 再也没有 出现, 没有 问题; guidelines example with find-01 full-negative and no polarity).
  - Never write a triple whose first element is an event, such as `(s3b :full-affirmative s3e)` or `(s8r :partial-affirmative s8t)`, and never make speakers the conceivers.
- Temporal triples:
  - Past events: `(document-creation-time :before X)`.
  - Descriptions that still hold now (a coin's design, existing versions, where a person comes from): `(present-reference :overlap X)`.
- If a sentence has a time expression: anchor the main event to document-creation-time (`(document-creation-time :before EVENT)`) and relate the event to the time node. For a bare date-entity use `(DATE :overlap EVENT)` or `:contained`. When the time is wrapped in a temporal noun, use that noun node as the reference: `(期间 :contained 发布)`, `(截至 :before 造成)`, `(时 :overlap EVENT)`. Do not write `(document-creation-time :before DATE)`. Relate the other events of the sentence to that event, or to each other, with `:overlap` / `:after` / `:before` (`(A :after B)` = B is after A, e.g. `(袭击 :after 身亡)`). Do not give every event its own document-creation-time triple. Leave out triples you are unsure of.
- Coreference: the gold keeps very few links, about 0–5 per document, mostly an anaphoric mention (这场袭击, 这种金币, 该次地震) linked to its antecedent. Do not link every repeated mention of the same event, organization, person or vehicle. When in doubt, leave the link out. Never link a node to itself, and never list a triple twice.
- A locative noun as the subject of 刻有/是/有 (硬币正面刻有 Y; 背面的中间是 Y; 周围有 Y) goes on `:place` of the predicate, and the object (and the coin, if named) are the arguments: `(刻有-01 :ARG1 硬币 :ARG2 头像 :place (正面))`, `(identity-91 :ARG1 硬币 :ARG2 (and …) :place (背面 :part (中间)))` (the whole 背面 is the parent of :part), `(有-03 :ARG1 硬币 :ARG2 (花环 …) :place (周围))` (not exist-91).
- 据 X 显示 / X 显示 → `显示-01 :ARG0 X :ARG1 (content)` as the predicate. Keep have-source-91 only for 根据.
- Senses: 授权 发行 X with no authorized party expressed → 授权-01 :ARG1 (发行-01 …), not 授权-02 :ARG2. 不需要 使用 → 需要-01 :ARG1 使用-01.
- X 造成 A、B、C，另有 D、E: keep one 造成-01 with all the results under it (`:ARG1 (and casualties…)`, plus `:ARG2 (and damage…)` for the 另有 part), not an `and` of separate clauses. The ops are the result events themselves, with the people or things inside each: `:ARG1 (and :op1 (罹难-01 :ARG1 (人 :quant 17)) :op2 (受伤-01 :ARG1 (人 :quant 1155)) …)`, `:ARG2 (and :op1 (倒塌-01 :ARG1 (房屋)) :op2 (半倒-01 :ARG1 房屋) …)`, never `人 :ARG0-of 罹难-01`. Keep 人 as the concept for N 人: `(人 :quant 17)`, not person.
- "X 是为了 Y" → `identity-91 :ARG1 X :purpose Y`. Do not put :purpose directly on a noun, and do not use have-purpose-91.
- More connectives: 不但…而且 → `and` (never and-but). "X 于 1889 年 停产，Y 在 次年 中止…" and other dated successive events → `consecutive`. A clause that forces the next one (…散落一地，他只好外宿) → `:reason` on the later event, not `and`.
- Taiwan (台湾, 台, 全台) → `region`, not country. 全台 → `(region :name (name :op1 "全" :op2 "台"))`, and in 全台发布警报 it is the ARG0 of 发布, not :place. A place written as one consecutive string is one named entity with one op per token: 台湾 花莲 县 → `(county :name (name :op1 "台湾" :op2 "花莲" :op3 "县"))`; 花莲 县 秀林 乡 和平 村 → one county name with six ops.
- 工作人员 / 工作者 described as staff of an organization → `(人员 :ARG0-of (工作-01 :place org))`; without an organization, `人员 :ARG0-of (工作-01)`. Not have-org-role-92 and not `:mod 工作`.
- 是否 / embedded yes-no questions (调查事件是否涉及战争罪行) → `调查-01 :ARG1 (truth-value :polarity-of (涉及-01 …))`, not `:polarity umr-unknown`.
- A combined nationality (美加籍) → `:mod (and :op1 (nationality :name 美国) :op2 (nationality :name 加拿大))`; never a single name "美加".
- 要求: with a person asked plus the action demanded → 要求-02 (ARG1 person, ARG2 action). With only the thing demanded (要求调查 X) → 要求-01 :ARG1 thing. 法官通过裁决，要求以色列… → `(and :op1 (通过-01 …) :op2 (要求-02 :ARG0 法官 …))`, not 要求 as `:ARG0-of` of 通过/裁决. 移动-01: the person moving is ARG0.
- A 诉 B 犯下 X 罪 → `诉-00 :ARG0 A :ARG1 B :ARG2 (犯下-01 :ARG0 B …)`. 种族灭绝 → `灭绝-01 :ARG1 种族`.
- The coin rule (first verb as root, no identity-91) applies only when the predicate noun just restates the subject's category. If the predicate noun has its own modifier, keep identity-91 and hang the relative clause on the noun: 世界中央厨房是由…创办的人道主义组织 → `identity-91 :ARG1 org :ARG2 (组织 :mod 人道主义 :ARG1-of (创办-01 …))`. Professions before a name (著名厨师和餐馆老板 何塞) → `person :ARG1-of (have-role-91 :ARG3 (and …))`.
- Amounts written with 万: keep 万 in the unit and the number as written: 5.6 万元 → `:quant 5.6 :unit (万元)` (gold, sentences 11 and 12). Do not convert to 56000 or write "5.6万".
- Place + institution (美国 铸币局, 旧金山 铸币局, 新北市 议会): name only the institution word and put the place as its `:possessor`: `(government-organization :name (name :op1 "铸币局") :possessor (country :name (name :op1 "美国")))`.
- Adverbs 均, 都, 再也, 只能, 一度, 全面, 特别, 基本上 → `:mod (word)` on the event, not `:temporal`/`:degree`, and do not drop them.
- Senses: 称 introducing a claim or quote → 称-02 (ARG0 claimer, ARG1 thing claimed), not 称-01 (which is naming). 批评 X 'content' (网友批评其"…") → 批评-01 :ARG1 the criticized content.

## Edits so far (most recent last)

- applied modify: run 2 gave modal triples only to the main clauses; the gold lists every event
- applied modify: the runs anchored nearly every event to the document creation time; the gold uses date :contained plus chains between events
- applied add: both runs wrote have-org-role-92 or :mod 工作; the gold has 工作-01 in sentences 7, 12 and 26
- applied add: both runs used polarity umr-unknown; the gold and the guidelines use truth-value
- applied add: both runs wrote one nationality named 美加
- applied modify: the gold typed 啤令猫 and 红新月会 as organization; the runs used association
- applied add: the runs used 要求-02 everywhere, nested 要求 under 通过, and made the mover ARG1
- applied add: run 1 wrote 诉-01 with the charge as ARG1; the gold has 诉-00 with three arguments
- applied add: in sentence 11 both runs dropped identity-91 under the coin rule; the gold keeps it
- applied modify: both runs added :polarity - on negated events; the gold and the guidelines use only the modal triple
- applied modify: both runs nested the events under 人; the gold makes the events the ops
- applied modify: both runs shortened the concept to 银/铜
- applied add: the runs converted 5.6 万元 to 56000 or a string
- applied modify: the runs named 全台 as "台" or "台湾" and made it :place
- applied add: the runs wrote one combined name; the gold splits the place off as possessor three times
- applied modify: both runs ignored the existing note
- applied modify: the runs reversed 背面/中间 and used exist-91 for 周围有
- applied add: the runs dropped 均/只能/再也 and used :temporal 一度, :degree 全面; the gold has :mod
- applied modify: the gold anchors events, not dates, to the document creation time, and uses 期间/截至 nodes as reference times
- applied add: run 2 used 称-01 and run 1 used 批评-02; the gold has 称-02 and 批评-01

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
(s1i / identity-91
    :ARG1 (s1a / 案
        :topic (s1y / 遇袭-00
            :ARG1 (s1c / 车队
                :possessor (s1o / international-organization
                    :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :place (s1g / local-region
                :name (s1n2 / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1k / 空袭-01
        :ARG0 (s1m / armed-organization
            :name (s1n3 / name :op1 "国防军")
            :possessor-of (s1u / country
                :name (s1n4 / name :op1 "以色列")))
        :ARG1 (s1c2 / 车队
            :possessor (s1o2 / international-organization
                :name (s1n5 / name :op1 "世界" :op2 "中央" :op3 "厨房")
                :mod (s1h / 人道主义组织)))
        :frequency 3
        :unit (s1t / 次)
        :instrument (s1d / 无人机)
        :temporal (s1e / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1w / 晚))
        :temporal (s1s / 当时)
        :temporal (s1p / 提供-01
            :ARG0 s1c2
            :ARG1 (s1y2 / 援助-01
                :mod (s1r / 人道)
                :theme (s1f / 粮食)
                :aspect process)
            :place (s1q / city
                :name (s1n6 / name :op1 "代尔拜莱赫")
                :part (s1z / 中部
                    :part (s1l / local-region
                        :name (s1n7 / name :op1 "加沙" :op2 "地带"))))
            :aspect activity)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2m / 人道)
            :part (s2c / 车队))
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :mod (s2z / 这场)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3d / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3s / 暂停-01
            :ARG1 (s3x / 行动-01
                :mod (s3m / 人道)
                :theme (s3y / 援助-01 :aspect process)
                :place (s3g / local-region
                    :name (s3n2 / name :op1 "加沙" :op2 "地带"))
                :possessor s3o
                :aspect activity)
            :aspect performance)
        :temporal (s3h / 后
            :op1 (s3v / 发生-01
                :ARG0 (s3e0 / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3o
        :ARG1 (s3r / 饶恕-01
            :polarity -
            :ARG1 (s3t / 行为
                :mod (s3b0 / and
                    :op1 (s3w / 作为-02
                        :ARG0 (s3f / 粮食)
                        :ARG1 (s3p / 武器 :mod (s3q0 / 战争))
                        :aspect state)
                    :op2 (s3q / 袭击-01
                        :ARG1 (s3j / 人
                            :ARG0-of (s3j2 / 援助-01 :aspect process)
                            :mod (s3m2 / 人道))
                        :aspect habitual)))
            :aspect state)
        :aspect performance)
    :op3 (s3b / 表示-01
        :ARG0 (s3l / 领袖
            :mod (s3k0 / 各国
                :part (s3w2 / 世界)))
        :ARG1 (s3e / 震惊-01
            :ARG0 s3l
            :aspect state)
        :aspect performance)
    :op4 (s3c / 谴责-01
        :ARG0 s3l
        :ARG1 (s3k / 空袭-01 :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4u / country
                :name (s4n / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4u
            :aspect performance))
    :ARG2 (s4g / 坚持-01
        :ARG0 (s4f / 以方)
        :ARG1 (s4i / identity-91
            :ARG1 (s4k / 空袭-01
                :mod (s4z / 这次)
                :aspect performance)
            :ARG2 (s4y / 意外
                :mod (s4x / 不幸)
                :ARG1-of (s4o / 导致-01
                    :ARG0 (s4m / 以为-01
                        :ARG0 s4f
                        :ARG1 (s4h / 混入-01
                            :ARG1 (s4w / 成员
                                :mod (s4v / 武装)
                                :ARG1-of (s4q / have-org-role-92
                                    :ARG2 (s4p / armed-organization
                                        :name (s4n2 / name :op1 "哈马斯"))))
                            :place (s4c2 / 中
                                :op1 (s4t / 车队))
                            :aspect performance)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5n / name :op1 "哈马斯"))
        :ARG1 (s5x / incident
            :name (s5n2 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5a / and
        :op1 (s5r / 予以-01
            :ARG0 (s5i / country
                :name (s5n3 / name :op1 "以色列")
                :mod (s5m / 方面))
            :ARG1 (s5t / 反击-01
                :ARG0 s5i
                :ARG1 s5f
                :aspect performance)
            :temporal (s5s / 随即)
            :aspect performance)
        :op2 (s5w / 宣战-01
            :ARG0 s5i
            :ARG1 s5h
            :aspect performance))
    :op3 (s5b / 爆发-01
        :ARG1 (s5v / war
            :name (s5n4 / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 面临-01
    :ARG0 (s6g / local-region
        :name (s6n / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6k / 饥荒
        :mod (s6r / 人为)
        :mod (s6d / 大))
    :cause (s6c / 缘故
        :ARG2-of (s6i / include-91
            :ARG1 (s6b / 封锁-01
                :ARG0 (s6u / country
                    :name (s6n2 / name :op1 "以色列"))
                :ARG1 s6g
                :aspect activity)))
    :temporal (s6h / 后 :op1 (s6t / 此))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7r / 人员
        :quant 173
        :unit (s7u / 名)
        :ARG0-of (s7w / 工作-01
            :place (s7o / international-organization
                :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7j / 简称-01
                    :ARG2 (s7a / unrwa))
                :ARG0-of (s7p / 提供-01
                    :ARG1 (s7y / 援助-01
                        :mod (s7m / 人道主义)
                        :aspect process)
                    :ARG2 (s7c / 平民
                        :part (s7g / local-region
                            :name (s7n2 / name :op1 "加沙")))
                    :aspect state))
            :aspect state))
    :place (s7z / 中
        :op1 (s7x / 行动-01 :aspect performance))
    :temporal (s7t / 至
        :op1 (s7e / date-entity :year 2024 :month 4 :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8t / 通过-01
        :ARG0 (s8f / 法官
            :ARG3-of (s8h / have-org-role-92
                :ARG2 (s8o / international-organization
                    :name (s8n / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8s / 审理-01
                :ARG1 (s8d / 诉-00
                    :ARG0 (s8c / country
                        :name (s8n2 / name :op1 "南非"))
                    :ARG1 (s8i / country
                        :name (s8n3 / name :op1 "以色列"))
                    :ARG2 (s8z / 犯下-01
                        :ARG0 s8i
                        :ARG1 (s8g / 灭绝-01
                            :ARG1 (s8r / 种族))
                        :aspect performance))
                :aspect performance))
        :ARG1 (s8j / 裁决-01
            :mod (s8l / 临时)
            :aspect performance)
        :manner (s8y / 一致)
        :temporal (s8q / temporal-quantity
            :quant 3
            :unit (s8u / 天)
            :mod (s8b / 前
                :op1 (s8e / 事发-01 :aspect performance)))
        :aspect performance)
    :op2 (s8k / 要求-02
        :ARG0 s8f
        :ARG1 s8i
        :ARG2 (s8m / and
            :op1 (s8w / 保证-01
                :ARG1 (s8x / 进入-01
                    :ARG1 (s8p / 物资 :mod (s8v / 救援-01 :aspect process))
                    :ARG2 (s8g2 / local-region
                        :name (s8n4 / name :op1 "加沙"))
                    :manner (s8v2 / 受-01
                        :polarity -
                        :ARG1 (s8z2 / 阻碍 :mod (s8r2 / 任何))
                        :aspect process)
                    :aspect performance)
                :aspect performance)
            :op2 (s8w2 / 保证-01
                :ARG1 (s8y2 / 供应-01
                    :ARG1 (s8e2 / 水电
                        :mod (s8d2 / 所需
                            :mod (s8s2 / 基本 生活)))
                    :place (s8g3 / local-region
                        :name (s8n5 / name :op1 "加沙" :op2 "地带"))
                    :aspect endeavor)
                :aspect performance)
            :op3 (s8x2 / 展开-01
                :ARG1 (s8v3 / 救援-01
                    :mod (s8h2 / 人道主义)
                    :aspect process)
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9j / 裁决-01
        :mod (s9l / 临时)
        :aspect performance)
    :ARG1 (s9b / and-but
        :op1 (s9f / 面临-01
            :polarity -
            :ARG0 (s9g / local-region
                :name (s9n / name :op1 "加沙"))
            :ARG1 (s9c / 危机
                :mod (s9d / 大饥荒))
            :aspect state)
        :op2 (s9h / 发生-01
            :ARG0 (s9e / 大饥荒)
            :ARG1 s9g
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 报告-01
    :ARG0 (s10g / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10o / international-organization
                :name (s10n / name :op1 "联合国"))))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10r / 人
            :quant 31
            :ARG2-of (s10i / include-91
                :ARG1 (s10r2 / 人
                    :quant 27
                    :ARG1-of (s10j / identity-91
                        :ARG2 (s10k / 儿童)))))
        :cause (s10a / or
            :op1 (s10y / 营养不良-01 :aspect state)
            :op2 (s10t / 脱水-01 :aspect state))
        :place (s10c / local-region
            :name (s10n2 / name :op1 "加沙"))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11i / identity-91
    :ARG1 (s11o / international-organization
        :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11z / 组织
        :mod (s11m / 人道主义)
        :ARG1-of (s11c / 创办-01
            :ARG0 (s11p / person
                :name (s11n2 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                :ARG1-of (s11h / have-role-91
                    :ARG3 (s11a / and
                        :op1 (s11x / 厨师 :mod (s11w / 著名))
                        :op2 (s11y / 老板 :mod (s11r / 餐馆)))))
            :aspect performance)
        :ARG0-of (s11d / 致力于-01
            :ARG1 (s11t / 提供-01
                :ARG1 (s11e / 援助-01
                    :mod (s11f / 食品)
                    :aspect process)
                :ARG2 (s11g / and
                    :op1 (s11k / 灾民)
                    :op2 (s11l / 难民)
                    :ARG1-of (s11u / 影响-01
                        :ARG0 (s11q / or
                            :op1 (s11v / 灾害 :mod (s11s / 自然))
                            :op2 (s11b / 冲突 :mod (s11j / 武装)))
                        :aspect state)
                    :place (s11d2 / 各地
                        :part (s11w2 / 世界)))
                :aspect habitual)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :possessor (s12m / armed-organization
                :name (s12n / name :op1 "国防军")
                :possessor-of (s12u / country
                    :name (s12n2 / name :op1 "以色列"))))
        :ARG1 (s12c / 汽车
            :possessor (s12o / international-organization
                :name (s12n3 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12q / temporal-quantity
            :quant 2
            :unit (s12d / 天)
            :mod (s12b / 前
                :op1 (s12e / 事发-01 :aspect performance)))
        :aspect performance)
    :op2 (s12x / and
        :op1 (s12t / 投诉-01
            :ARG0 s12o
            :ARG2 s12u
            :temporal (s12l / 立刻)
            :aspect performance)
        :op2 (s12y / 要求-01
            :ARG0 s12o
            :ARG1 (s12z / 保障-01
                :ARG1 (s12w / 安全
                    :possessor (s12r / 人员
                        :ARG0-of (s12g / 工作-01 :aspect state)
                        :mod (s12h / 人道)))
                :aspect performance)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13o / international-organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (s13a / 约 :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13y / 用于-01
            :ARG2 (s13j / 救援-01
                :mod (s13h / 人道主义)
                :aspect process)
            :aspect state))
    :source (s13c / 货船
        :place (s13p / 港口
            :part (s13b / 北部
                :part (s13g / local-region
                    :name (s13n2 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13q / temporal-quantity
        :quant 1
        :unit (s13t / 小时)
        :mod (s13d / 前
            :op1 (s13k / 空袭-01
                :ARG0-of (s13v / 发生-01 :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14o / 组织 :mod (s14z / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资 :mod (s14j / 救援-01 :aspect process))
            :aspect activity))
    :ARG2 (s14c / 仓库
        :place-of (s14x / 位于-01
            :ARG1 s14c
            :ARG2 (s14d / city
                :name (s14n / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG1-of (s14v / 用以-01
            :ARG2 (s14s / 存放-01
                :ARG1 (s14f / 粮食 :mod (s14k / 救援-01 :aspect process))
                :aspect habitual)
            :aspect state))
    :manner (s14b / 护送-01
        :ARG0 (s14t / 车队
            :ARG1-of (s14a / 组成-01
                :ARG2 (s14e / 汽车 :quant 3 :unit (s14u2 / 辆))
                :aspect state)
            :quant 1
            :unit (s14u3 / 个))
        :ARG1 s14h
        :aspect activity)
    :temporal (s14r / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15a / and
        :op1 (s15x / 卸下-01
            :ARG0 (s15t / 车队)
            :ARG1 (s15f / 粮食)
            :aspect performance)
        :op2 (s15y / 离开-01
            :ARG0 s15t
            :ARG1 (s15w / 仓库)
            :aspect performance))
    :op2 (s15h / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15j / 小型)
            :mod (s15k / 精确 制导)
            :possessor (s15u / 无人机
                :possessor (s15m / 军队
                    :possessor-of (s15g / country
                        :name (s15n / name :op1 "以色列")))))
        :ARG1 (s15q / 汽车
            :ord (s15o / ordinal-entity :value 1 :unit (s15u2 / 辆)))
        :temporal (s15s / 首先)
        :aspect performance)
    :op3 (s15z / and
        :op1 (s15i / 移动-01
            :ARG0 (s15r / 人员
                :ARG0-of (s15v / 存活-01 :aspect performance))
            :ARG2 (s15e / 车
                :ord (s15o2 / ordinal-entity :value 2 :unit (s15u3 / 辆)))
            :aspect performance)
        :op2 (s15p / 逃跑-01
            :ARG0 s15r
            :aspect endeavor)
        :op3 (s15b / 呼救-01
            :ARG0 s15r
            :ARG2 (s15l / 上级)
            :instrument (s15k2 / 无线电)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16h / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity :value 2 :unit (s16u / 辆)))
        :temporal (s16b / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16t / temporal-quantity :quant "数十" :unit (s16s / 秒钟))
                :aspect endeavor))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16p / 位置
            :ARG1-of (s16j / 击毁-01
                :ARG1 (s16q / 汽车
                    :ord (s16o2 / ordinal-entity :value 1 :unit (s16u2 / 辆)))
                :aspect performance))
        :ARG2 (s16m / distance-quantity
            :quant (s16y / 约 :op1 900)
            :unit (s16z / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17a / and
        :op1 (s17m / 移动-01
            :ARG0 (s17s / 幸存者)
            :ARG2 (s17c / 汽车
                :ord (s17o / ordinal-entity :value 3 :unit (s17u / 辆)))
            :aspect performance)
        :op2 (s17t / 逃命-01
            :ARG0 s17s
            :aspect endeavor))
    :ARG2 (s17x / and
        :op1 (s17q / 袭击-01
            :ARG0 (s17w / 无人机)
            :ARG1 s17s
            :ord (s17o2 / ordinal-entity :value 3)
            :temporal (s17h / 后
                :op1 (s17j / 驶离-01
                    :ARG0 s17s
                    :ARG1 (s17e / 车
                        :ord (s17o3 / ordinal-entity :value 2 :unit (s17u2 / 辆))
                        :place-of (s17r / 袭击-01 :aspect performance))
                    :extent (s17d / distance-quantity
                        :quant (s17y / 约 :op1 1.6)
                        :unit (s17k / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17z / 身亡-01
            :ARG0 (s17g / 工作者
                :quant 7
                :unit (s17u3 / 名)
                :mod (s17f / 人道)
                :part (s17v / 车队))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18c / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18e / 逃离-01
                :ARG1 (s18z / 追杀-01 :aspect activity)
                :aspect activity))
        :ARG1 (s18q / distance-quantity
            :quant 2.43
            :unit (s18u / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18v / 车
            :quant (s18m / 几乎 每)
            :mod (s18j / 精确))
        :aspect performance)
    :op3 (s18i / 命中-01
        :ARG1 (s18w / 车
            :ord (s18o / ordinal-entity :value 2 :unit (s18u2 / 辆)))
        :manner (s18k / 直接)
        :degree intensifier
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19d / 得到-01
            :ARG0 (s19t / 军队
                :possessor-of (s19u / country
                    :name (s19n / name :op1 "以色列")))
            :ARG1 (s19q / 情报
                :ARG1-of (s19c / 称-01
                    :ARG2 (s19f / 发现-01
                        :ARG1 (s19r / 人员
                            :quant 1
                            :unit (s19i / 名)
                            :mod (s19m / 武装)
                            :ARG0-of (s19h / 持有-01
                                :ARG1 (s19g / 枪械)
                                :aspect state)
                            :ARG1-of (s19x / 混-01
                                :place (s19z / 货车)
                                :aspect state))
                        :temporal (s19s / 当时)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s19k / contrast-91
            :ARG1 (s19l / 停留-01
                :ARG0 (s19o / and
                    :op1 (s19r2 / 人员 :mod (s19m2 / 武装) :mod (s19y / 该名))
                    :op2 s19z)
                :place (s19w / 仓库)
                :aspect state)
            :ARG2 (s19e / 离开-01
                :ARG0 (s19v / 车队
                    :possessor (s19p / international-organization
                        :name (s19n2 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19w
                :manner (s19j / 按照-01
                    :ARG1 (s19y2 / 路线
                        :ARG1-of (s19h2 / 获得-01
                            :ARG0 s19v
                            :ARG1 (s19pp / 批准-01
                                :ARG0 s19t
                                :aspect performance)
                            :temporal (s19ss / 事先)
                            :aspect performance)))
                :aspect performance)))
    :ARG2 (s19n3 / 下达-01
        :ARG0 (s19bu / 部门
            :ARG0-of (s19fu / 负责-01
                :ARG1 (s19qu / 确保-01
                    :ARG1 (s19aq / 安全
                        :possessor (s19rt / 路线
                            :mod (s19ls / 行驶)
                            :possessor s19v))
                    :aspect state)
                :aspect state))
        :ARG1 (s19ml / 命令
            :mod (s19at / 攻击-01 :aspect performance))
        :ARG2 (s19op / 操作员
            :possessor (s19dr / 无人机))
        :purpose (s19ez / 确保-01
            :ARG1 (s19sf / 安全
                :possessor (s19tr / 路线 :mod (s19jt / 交通)))
            :aspect state)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / international-organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20y / 印有-01
            :ARG1 (s20f / 标志
                :possessor (s20t / 团体 :mod (s20h / 该)))
            :place (s20a / and
                :op1 (s20d / 车顶
                    :part-of (s20c / 汽车 :mod (s20v / 车队)))
                :op2 (s20e / 侧面 :part-of s20c))
            :manner (s20q / 清楚)
            :aspect state)
        :ARG2 (s20k / 发动-01
            :ARG0 (s20m / 军队
                :possessor-of (s20u / country
                    :name (s20n2 / name :op1 "以色列")))
            :ARG1 (s20r / 袭击-01
                :ARG1 (s20w / 车队)
                :place (s20g / 地带
                    :name (s20n3 / name :op1 "去冲突地带")
                    :ARG1-of (s20i / identity-91
                        :ARG2 (s20x / deconflicted-zone))
                    :ARG1-of (s20j / 控制-01
                        :ARG0 s20m
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / organization
            :name (s21n / name :op1 "啤令猫")
            :ARG1-of (s21i / identity-91
                :ARG2 (s21z / 组织
                    :mod (s21y / 调查 报导))))
        :ARG1 (s21e / 影像)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21x / exist-91
            :ARG1 (s21k / 空袭-01
                :mod (s21c / 这次)
                :aspect performance)
            :ARG2 (s21t / 特征
                :mod (s21p / 空袭
                    :mod (s21m / 精准)
                    :possessor (s21u / country
                        :name (s21n2 / name :op1 "以色列"))))
            :aspect state)
        :aspect performance)
    :op3 (s21g / and
        :op1 (s21h / identity-91
            :ARG1 (s21q / 坐标
                :mod (s21w / 全球 定位)
                :possessor (s21k2 / 空袭-01
                    :ord (s21o1 / ordinal-entity :value 1))
                :aspect state)
            :ARG2 (s21r / and
                :op1 (s21l / 北纬 :quant 31.4118 :unit (s21d / °))
                :op2 (s21j / 东经 :quant 34.3231 :unit (s21d2 / °))
                :mod (s21c1 / 坐标1))
            :aspect state)
        :op2 (s21h2 / identity-91
            :ARG1 (s21q2 / 坐标
                :possessor (s21k3 / 空袭-01
                    :ord (s21o2 / ordinal-entity :value 2)))
            :ARG2 (s21r2 / and
                :op1 (s21l2 / 北纬 :quant 31.4168 :unit (s21d3 / °))
                :op2 (s21j2 / 东经 :quant 34.3290 :unit (s21d4 / °))
                :mod (s21c2 / 坐标2))
            :aspect state)
        :op3 (s21h3 / identity-91
            :ARG1 (s21q3 / 坐标
                :possessor (s21k4 / 空袭-01
                    :ord (s21o3 / ordinal-entity :value 3)))
            :ARG2 (s21r3 / and
                :op1 (s21l3 / 北纬 :quant 31.4005 :unit (s21d5 / °))
                :op2 (s21j3 / 东经 :quant 34.3115 :unit (s21d6 / °))
                :mod (s21c3 / 坐标3))
            :aspect state)))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 隔-01
        :ARG0 (s22p / 位置
            :possessor (s22k / 空袭-01
                :ord (s22o / ordinal-entity :value 2)
                :ARG0-of (s22f / 发生-01 :aspect performance)))
        :ARG1 (s22k2 / 空袭-01
            :ord (s22o2 / ordinal-entity :value 1))
        :extent (s22q / distance-quantity :quant 800 :unit (s22u / 米))
        :aspect state)
    :op2 (s22y / 隔-01
        :ARG0 (s22k3 / 空袭-01
            :ord (s22o3 / ordinal-entity :value 3))
        :ARG1 (s22p2 / 位置
            :possessor (s22k4 / 空袭-01
                :ord (s22o4 / ordinal-entity :value 2)))
        :extent (s22q2 / distance-quantity :quant 1.6 :unit (s22u2 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23c / contrast-91
    :ARG1 (s23g / 获-01
        :ARG0 (s23d / 道路
            :part-of (s23p / 地点
                :ARG1-of (s23y / 遇袭-00 :aspect performance)
                :ord (s23o / ordinal-entity :value 2 :range-start 1)))
        :ARG1 (s23z / 指定-01
            :ARG0 (s23u / country
                :name (s23n / name :op1 "以色列"))
            :ARG1 s23d
            :ARG2 (s23r / 道路
                :name (s23n2 / name :op1 "人道主义援助可用道路")
                :ARG1-of (s23i / identity-91
                    :ARG2 (s23x / accessible-road-for-humanitarian-aid)))
            :aspect performance)
        :ARG1-of (s23h / have-source-91
            :ARG2 (s23q / international-organization
                :name (s23n3 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23j / identity-91
                    :ARG2 (s23k / ocha))))
        :aspect performance)
    :ARG2 (s23t / have-place-91
        :ARG1 (s23e / 地点
            :ord (s23o2 / ordinal-entity :value 3)
            :ARG1-of (s23y2 / 遇袭-00 :aspect performance))
        :ARG2 (s23b / 旁边
            :op1 (s23v / 公路 :mod (s23w / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24y / 移送-01
        :ARG0 (s24r / organization
            :name (s24n / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24m / 人道)
            :part (s24o / international-organization
                :name (s24n2 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24c / 穿着-01
                :ARG1 (s24z / 装备 :mod (s24p / 保护))
                :aspect state))
        :goal (s24h / facility
            :name (s24n3 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24d / city
                :name (s24n4 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :aspect performance)
        :aspect performance)
    :ARG2 (s24x / 不治身亡-01
        :ARG0 s24w
        :temporal (s24t / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25a / 遗体)
    :ARG2 (s25h / 医院
        :part (s25s / 南部
            :part (s25g / local-region
                :name (s25n / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运回-01
        :ARG1 (s26a / 遗体
            :possessor (s26w / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26m / 外籍)
                :ARG0-of (s26g / 工作-01 :aspect state)))
        :ARG2 (s26o / 原居国)
        :path (s26e / country
            :name (s26n / name :op1 "埃及"))
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26z / 葬-01
        :ARG1 (s26p / 雇员
            :mod (s26q / country
                :name (s26n2 / name :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26n3 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / include-91
        :ARG1 (s27b / and
            :op1 (s27p / 人
                :quant 1
                :ARG1-of (s27j / identity-91
                    :ARG2 (s27q / 人
                        :mod (s27c / nationality
                            :name (s27n / name :op1 "巴勒斯坦"))
                        :ARG0-of (s27y / 原居于-01
                            :ARG1 (s27r / city
                                :name (s27n2 / name :op1 "拉法" :op2 "市")
                                :part (s27s / 南部
                                    :part (s27g / local-region
                                        :name (s27n3 / name :op1 "加沙"))))
                            :aspect state))))
            :op2 (s27p2 / 人
                :quant 1
                :ARG0-of (s27z / 来自-01
                    :ARG1 (s27k / country
                        :name (s27n4 / name :op1 "波兰"))
                    :aspect state))
            :op3 (s27p3 / 人
                :quant 1
                :ARG0-of (s27z2 / 来自-01
                    :ARG1 (s27l / country
                        :name (s27n5 / name :op1 "澳大利亚"))
                    :aspect state))
            :op4 (s27p4 / 人
                :quant 1
                :ARG1-of (s27h / have-91
                    :ARG2 (s27d / 国籍
                        :mod (s27m / 双重)
                        :ARG2-of (s27e / and
                            :op1 (s27u / nationality
                                :name (s27n6 / name :op1 "美国"))
                            :op2 (s27v / nationality
                                :name (s27n7 / name :op1 "加拿大"))))
                    :aspect state))
            :op5 (s27p5 / 人
                :quant 3
                :mod (s27o / 另外)
                :ARG0-of (s27z3 / 来自-01
                    :ARG1 (s27w / country
                        :name (s27n8 / name :op1 "英国"))
                    :aspect state)))
        :ARG2 (s27t / 遇难者))
    :op2 (s27f / 服役-01
        :ARG0 (s27x / 人
            :quant 2
            :unit (s27u2 / 名)
            :mod (s27nn / nationality
                :name (s27n9 / name :op1 "英国"))
            :ARG0-of (s27yy / 遇难-01 :aspect performance)
            :mod (s27gg / 人道 工作者))
        :place (s27mm / armed-organization
            :name (s27n10 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28c / contrast-91
        :ARG1 (s28y / 要求-01
            :ARG0 (s28j / 家属
                :possessor (s28g / 工作者
                    :mod (s28h / 人道)
                    :mod (s28n / nationality
                        :name (s28n1 / name :op1 "澳大利亚"))))
            :ARG1 (s28d / 调查-01
                :ARG1 (s28t / truth-value
                    :polarity-of (s28s / 涉及-01
                        :ARG0 (s28e / 事件)
                        :ARG1 (s28z / 罪行 :mod (s28w / 战争))
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :ARG2 (s28r / 拒绝-01
            :ARG0 (s28k / 家属
                :possessor (s28g2 / 工作者
                    :mod (s28h2 / 人道)
                    :mod (s28a2 / and
                        :op1 (s28u / nationality :name (s28n2 / name :op1 "美国"))
                        :op2 (s28v / nationality :name (s28n3 / name :op1 "加拿大")))))
            :ARG1 (s28i / 接受-01
                :ARG0 s28k
                :ARG1 (s28q / 道歉-01
                    :ARG0 (s28o / country
                        :name (s28n4 / name :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :op2 (s28f / 要求-01
        :ARG0 s28k
        :ARG1 (s28x / 展开-01
            :ARG1 (s28p / 调查-01
                :mod (s28m / 独立)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op3 (s28b / 要求-02
        :ARG0 s28k
        :ARG1 (s28l / country
            :name (s28n5 / name :op1 "美国"))
        :ARG2 (s28z2 / 停止-01
            :ARG1 (s28w2 / 提供-01
                :ARG1 (s28aa / 武器)
                :ARG2 s28o
                :aspect habitual)
            :aspect performance)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29p / 计划-01
            :ARG0 (s29o / international-organization
                :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1 (s29x / 协调-01
                :ARG0 s29o
                :ARG1 (s29s / 供应-01
                    :ARG1 (s29f / 粮食 :quant 340 :unit (s29u / 公吨))
                    :recipient (s29c / 平民
                        :part (s29g / local-region
                            :name (s29n2 / name :op1 "加沙")))
                    :aspect endeavor)
                :aspect endeavor)
            :aspect state)
        :ARG2 (s29z / 折返-01
            :ARG0 (s29q / 船队
                :mod (s29h / 货船)
                :ord (s29o2 / ordinal-entity :value 2 :unit (s29u2 / 队))
                :ARG0-of (s29y / 前往-01
                    :ARG2 s29g
                    :purpose (s29w / 运送-01
                        :ARG1 (s29j / 粮食 :mod (s29k / 救援-01 :aspect process))
                        :aspect endeavor)
                    :aspect endeavor))
            :goal (s29r / country
                :name (s29n3 / name :op1 "塞浦路斯"))
            :temporal (s29d / date-entity :month 4 :day 3)
            :temporal (s29t / 后
                :op1 (s29e / 宣布-01
                    :ARG0 s29o
                    :ARG1 (s29m / 暂停-01
                        :ARG1 (s29l / 行动-01
                            :mod (s29v / 人道主义)
                            :place s29g
                            :aspect activity)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op2 (s29i / identity-91
        :ARG1 (s29ff / 粮食
            :quant (s29aa / 约 :op1 240)
            :unit (s29uu / 公吨)
            :ARG1-of (s29ca / 运载-01
                :ARG0 (s29qq / 船队 :mod (s29hh / 该))
                :aspect state))
        :ARG2 (s29bb / 批
            :ord (s29oo / ordinal-entity :value 2)
            :part (s29cc / 粮 :mod (s29dd / 援助-01 :aspect process)))
        :aspect state)
    :op3 (s29ii / identity-91
        :ARG1 (s29pp / 批次
            :ord (s29oo2 / ordinal-entity :value 1)
            :quant 100
            :unit (s29uu2 / 公吨))
        :ARG2 (s29ee / 批
            :mod (s29ggg / 那)
            :quant 1
            :ARG1-of (s29xx / 卸下-01
                :ARG0 (s29oq / 港口
                    :part (s29nb / 北部
                        :part s29g))
                :temporal (s29tt / 前
                    :op1 (s29kk / 空袭-01
                        :mod (s29bn / 本次)
                        :aspect performance))
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
               (s1e :contained s1k)
               (s1k :overlap s1p)
               (s1k :overlap s1y)
               (document-creation-time :before s2a)
               (s2a :overlap s2d)
               (document-creation-time :before s3d)
               (s3d :after s3v)
               (s3d :before s3z)
               (s3d :before s3b)
               (s3d :before s3c)
               (document-creation-time :before s4c)
               (s4c :overlap s4d)
               (s4c :before s4g)
               (document-creation-time :before s5d)
               (s5d :contained s5f)
               (s5f :before s5r)
               (s5r :before s5w)
               (s5w :before s5b)
               (document-creation-time :before s6f)
               (document-creation-time :before s7t)
               (s7t :contained s7d)
               (document-creation-time :before s8t)
               (s8t :before s8k)
               (s8t :before s8e)
               (document-creation-time :before s12k)
               (s12k :before s12t)
               (s12t :overlap s12y)
               (document-creation-time :before s13x)
               (s13x :before s13k)
               (document-creation-time :before s14q)
               (s14q :after s13x)
               (s15x :before s15h)
               (s15h :before s15i)
               (s15i :before s15p)
               (s15p :overlap s15b)
               (s16h :after s15h)
               (s17m :after s16h)
               (s17m :before s17q)
               (s17q :before s17z)
               (document-creation-time :before s19d)
               (s19d :before s19n3)
               (document-creation-time :before s20z)
               (document-creation-time :before s21f)
               (s21f :before s21b)
               (document-creation-time :before s24y)
               (s24y :before s24x)
               (document-creation-time :before s26d)
               (s26d :contained s26y)
               (s26y :overlap s26z)
               (document-creation-time :before s29d)
               (s29d :contained s29z)
               (s29e :before s29z))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1y)
            (author :full-affirmative s1k)
            (author :full-affirmative s1p)
            (author :full-affirmative s1y2)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3d)
            (author :full-affirmative s3s)
            (author :full-affirmative s3x)
            (author :full-affirmative s3y)
            (author :full-affirmative s3v)
            (author :full-affirmative s3z)
            (author :full-negative s3r)
            (author :full-affirmative s3w)
            (author :full-affirmative s3q)
            (author :full-affirmative s3j2)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3c)
            (author :full-affirmative s3k)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4g)
            (author :full-affirmative s4i)
            (author :full-affirmative s4k)
            (author :full-affirmative s4o)
            (author :full-affirmative s4m)
            (author :full-affirmative s4h)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5t)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6b)
            (author :full-affirmative s7d)
            (author :full-affirmative s7w)
            (author :full-affirmative s7p)
            (author :full-affirmative s7y)
            (author :full-affirmative s7x)
            (author :full-affirmative s7j)
            (author :full-affirmative s8t)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8z)
            (author :full-affirmative s8g)
            (author :full-affirmative s8j)
            (author :full-affirmative s8e)
            (author :full-affirmative s8k)
            (author :full-affirmative s8w)
            (author :full-affirmative s8x)
            (author :full-negative s8v2)
            (author :full-affirmative s8v)
            (author :full-affirmative s8w2)
            (author :full-affirmative s8y2)
            (author :full-affirmative s8x2)
            (author :full-affirmative s8v3)
            (author :full-affirmative s9w)
            (author :full-affirmative s9j)
            (author :full-negative s9f)
            (author :full-affirmative s9h)
            (author :full-affirmative s10b)
            (author :full-affirmative s10d)
            (author :full-affirmative s10y)
            (author :full-affirmative s10t)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11d)
            (author :full-affirmative s11t)
            (author :full-affirmative s11e)
            (author :full-affirmative s11u)
            (author :full-affirmative s12k)
            (author :full-affirmative s12e)
            (author :full-affirmative s12t)
            (author :full-affirmative s12y)
            (author :full-affirmative s12z)
            (author :full-affirmative s12g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13y)
            (author :full-affirmative s13j)
            (author :full-affirmative s13k)
            (author :full-affirmative s13v)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14j)
            (author :full-affirmative s14x)
            (author :full-affirmative s14v)
            (author :full-affirmative s14s)
            (author :full-affirmative s14k)
            (author :full-affirmative s14b)
            (author :full-affirmative s14a)
            (author :full-affirmative s15x)
            (author :full-affirmative s15y)
            (author :full-affirmative s15h)
            (author :full-affirmative s15v)
            (author :full-affirmative s15i)
            (author :full-affirmative s15p)
            (author :full-affirmative s15b)
            (author :full-affirmative s16h)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s16j)
            (author :full-affirmative s17m)
            (author :full-affirmative s17t)
            (author :full-affirmative s17q)
            (author :full-affirmative s17j)
            (author :full-affirmative s17r)
            (author :full-affirmative s17z)
            (author :full-affirmative s18c)
            (author :full-affirmative s18e)
            (author :full-affirmative s18z)
            (author :full-affirmative s18h)
            (author :full-affirmative s18i)
            (author :full-affirmative s19d)
            (author :full-affirmative s19c)
            (author :full-affirmative s19f)
            (author :full-affirmative s19h)
            (author :full-affirmative s19x)
            (author :full-affirmative s19l)
            (author :full-affirmative s19e)
            (author :full-affirmative s19h2)
            (author :full-affirmative s19pp)
            (author :full-affirmative s19n3)
            (author :full-affirmative s19fu)
            (author :full-affirmative s19qu)
            (author :full-affirmative s19at)
            (author :full-affirmative s19ez)
            (author :full-affirmative s20z)
            (author :full-affirmative s20y)
            (author :full-affirmative s20k)
            (author :full-affirmative s20r)
            (author :full-affirmative s20j)
            (author :full-affirmative s21f)
            (author :full-affirmative s21b)
            (author :full-affirmative s21x)
            (author :full-affirmative s21k)
            (author :full-affirmative s21h)
            (author :full-affirmative s21h2)
            (author :full-affirmative s21h3)
            (author :full-affirmative s22x)
            (author :full-affirmative s22f)
            (author :full-affirmative s22y)
            (author :full-affirmative s23g)
            (author :full-affirmative s23z)
            (author :full-affirmative s23y)
            (author :full-affirmative s23t)
            (author :full-affirmative s23y2)
            (author :full-affirmative s24y)
            (author :full-affirmative s24c)
            (author :full-affirmative s24q)
            (author :full-affirmative s24x)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26g)
            (author :full-affirmative s26z)
            (author :full-affirmative s27i)
            (author :full-affirmative s27y)
            (author :full-affirmative s27z)
            (author :full-affirmative s27z2)
            (author :full-affirmative s27h)
            (author :full-affirmative s27z3)
            (author :full-affirmative s27f)
            (author :full-affirmative s27yy)
            (author :full-affirmative s28y)
            (author :full-affirmative s28d)
            (author :full-affirmative s28s)
            (author :full-affirmative s28r)
            (author :full-affirmative s28i)
            (author :full-affirmative s28q)
            (author :full-affirmative s28f)
            (author :full-affirmative s28x)
            (author :full-affirmative s28p)
            (author :full-affirmative s28b)
            (author :full-affirmative s28z2)
            (author :full-affirmative s28w2)
            (author :full-affirmative s29p)
            (author :full-affirmative s29x)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29y)
            (author :full-affirmative s29w)
            (author :full-affirmative s29e)
            (author :full-affirmative s29m)
            (author :full-affirmative s29l)
            (author :full-affirmative s29k)
            (author :full-affirmative s29i)
            (author :full-affirmative s29ca)
            (author :full-affirmative s29dd)
            (author :full-affirmative s29ii)
            (author :full-affirmative s29xx)
            (author :full-affirmative s29kk))
    :coref ((s1k :same-event s2a)
            (s1k :same-event s4k)
            (s1k :same-event s3k)
            (s1c2 :same-entity s15t)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / 遇袭-00
        :ARG1 (s1c / 车队
            :possessor (s1o / international-organization
                :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :place (s1g / local-region
            :name (s1gn / name :op1 "加沙"))
        :aspect performance)
    :ARG2 (s1e / 空袭-01
        :ARG0 (s1m / armed-organization
            :name (s1mn / name :op1 "国防军")
            :possessor-of (s1k / country
                :name (s1kn / name :op1 "以色列")))
        :ARG1 s1c
        :instrument (s1w / 无人机)
        :quant 3
        :unit (s1u / 次)
        :temporal (s1d / date-entity
            :year 2024
            :month 4
            :day 1
            :dayperiod (s1dp / 晚))
        :temporal (s1t / 当时
            :mod (s1v / 提供-01
                :ARG0 s1c
                :ARG1 (s1y / 援助-01
                    :mod (s1h / 人道)
                    :mod (s1f / 粮食)
                    :aspect process)
                :place (s1z / city
                    :name (s1zn / name :op1 "代尔拜莱赫")
                    :part (s1b / 中部
                        :part (s1l / local-region
                            :name (s1ln / name :op1 "加沙" :op2 "地带"))))
                :aspect activity))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2d / have-cause-91
    :ARG1 (s2s / 身亡-01
        :ARG0 (s2p / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2h / 人道)
            :part (s2c / 车队))
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3z / 暂停-01
            :ARG1 (s3ac / 行动-01
                :mod (s3h / 人道)
                :mod (s3ay / 援助-01
                    :aspect process)
                :place (s3g / local-region
                    :name (s3gn / name :op1 "加沙" :op2 "地带"))
                :possessor s3o
                :aspect process)
            :aspect performance)
        :temporal (s3b2 / 后
            :op1 (s3fa / 发生-01
                :ARG0 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3y / 指出-01
        :ARG0 s3o
        :aspect performance)
    :op3 (s3f / 饶恕-01
        :ARG1 (s3ac2 / 行为
            :mod (s3ao / and
                :op1 (s3w / 作为-02
                    :ARG1 (s3wp / 武器
                        :mod (s3wr / 战争))
                    :ARG0 (s3wl / 粮食)
                    :aspect activity)
                :op2 (s3r / 袭击-01
                    :ARG1 (s3ah / 援助者
                        :mod (s3hh / 人道))
                    :aspect activity)))
        :polarity -
        :quote s3y
        :aspect state)
    :op4 (s3m / and
        :op1 (s3b / 表示-01
            :ARG0 (s3l / 领袖
                :mod (s3k / 各国
                    :mod (s3sj / 世界)))
            :ARG1 (s3zj / 震惊)
            :aspect performance)
        :op2 (s3q / 谴责-01
            :ARG0 s3l
            :ARG1 (s3kk / 空袭-01
                :aspect performance)
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country
                :name (s4in / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 (s4f / 以方)
        :ARG1 (s4e / identity-91
            :ARG1 (s4k / 空袭-01
                :mod (s4z / 这次)
                :aspect performance)
            :ARG2 (s4y / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4dz / 导致-01
                    :ARG0 (s4w / 以为-01
                        :ARG0 s4f
                        :ARG1 (s4h / 混入-01
                            :ARG1 (s4m / 成员
                                :mod (s4wz / 武装)
                                :ARG1-of (s4o / have-org-role-92
                                    :ARG2 (s4hm / armed-organization
                                        :name (s4hn / name :op1 "哈马斯"))))
                            :place (s4ch / 车队)
                            :aspect performance)
                        :manner (s4mu / 误)
                        :aspect state)
                    :aspect performance)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5x / event
            :name (s5xn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity
            :year 2023
            :month 10
            :day 7)
        :aspect performance)
    :op2 (s5a / and
        :op1 (s5r / 反击-01
            :ARG0 (s5i / 以色列方面
                :possessor-of (s5k / country
                    :name (s5kn / name :op1 "以色列")))
            :ARG1 s5f
            :temporal (s5s / 随即)
            :aspect performance)
        :op2 (s5w / 宣战-01
            :ARG0 s5i
            :ARG1 (s5h2 / armed-organization
                :name (s5h2n / name :op1 "哈马斯"))
            :aspect performance))
    :op3 (s5b / 爆发-01
        :ARG1 (s5z / war
            :name (s5zn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6g / local-region
        :name (s6gn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6f / 饥荒
        :mod (s6r / 人为)
        :mod (s6d / 大))
    :cause (s6c / 缘故
        :ARG2-of (s6i / include-91
            :ARG1 (s6b / 封锁-01
                :ARG0 (s6k / country
                    :name (s6kn / name :op1 "以色列"))
                :ARG1 (s6g2 / local-region
                    :name (s6g2n / name :op1 "加沙" :op2 "地带"))
                :aspect activity)))
    :temporal (s6h / 后
        :op1 (s6t / 此))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7s / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7u / 名)
        :ARG0-of (s7w / 工作-01
            :place (s7o / international-organization
                :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
                :ARG1-of (s7j / 简称-01
                    :ARG2 (s7a / unrwa))
                :ARG0-of (s7t / 提供-01
                    :ARG1 (s7y / 援助-01
                        :mod (s7h / 人道主义)
                        :aspect process)
                    :ARG2 (s7c / 平民
                        :mod (s7g / local-region
                            :name (s7gn / name :op1 "加沙")))
                    :aspect state))
            :aspect state))
    :temporal (s7z / 至
        :op1 (s7d / date-entity
            :year 2024
            :month 4
            :day 2))
    :temporal (s7m / 中
        :op1 (s7x / 行动-01
            :aspect process))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8t / 通过-01
        :ARG0 (s8f / 法官
            :ARG3-of (s8h / have-org-role-92
                :ARG2 (s8o / international-organization
                    :name (s8on / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8s / 审理-01
                :ARG1 (s8x / 诉-00
                    :ARG0 (s8n / country
                        :name (s8nn / name :op1 "南非"))
                    :ARG1 (s8i / country
                        :name (s8in / name :op1 "以色列"))
                    :ARG2 (s8y / 犯下-01
                        :ARG0 s8i
                        :ARG1 (s8z / 灭绝-01
                            :ARG1 (s8r / 种族)
                            :aspect performance)
                        :aspect performance))
                :aspect performance))
        :ARG1 (s8c / 裁决-01
            :mod (s8l / 临时)
            :aspect performance)
        :manner (s8yz / 一致)
        :temporal (s8q / temporal-quantity
            :quant 3
            :unit (s8d / 天)
            :mod (s8b / 前
                :op1 (s8e / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s8v / 要求-02
        :ARG0 s8f
        :ARG1 s8i
        :ARG2 (s8g / and
            :op1 (s8p / 保证-01
                :ARG1 (s8j / 进入-01
                    :ARG1 (s8w / 物资
                        :mod (s8jy / 救援-01
                            :aspect process))
                    :ARG2 (s8k / local-region
                        :name (s8kn / name :op1 "加沙"))
                    :manner (s8zh / 阻碍-01
                        :polarity -
                        :mod (s8rh / 任何)
                        :aspect performance)
                    :aspect performance)
                :aspect performance)
            :op2 (s8p2 / 保证-01
                :ARG1 (s8gy / 供应-01
                    :ARG1 (s8sd / 水电
                        :mod (s8sy / 基本)
                        :mod (s8sh / 生活)
                        :mod (s8sx / 所需))
                    :place (s8k2 / local-region
                        :name (s8k2n / name :op1 "加沙" :op2 "地带"))
                    :aspect endeavor)
                :aspect performance)
            :op3 (s8zk / 展开-01
                :ARG1 (s8jy2 / 救援-01
                    :mod (s8rd / 人道主义)
                    :aspect process)
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9c / 裁决-01
        :mod (s9l / 临时)
        :aspect performance)
    :aspect performance)
(s9a / and-but
    :op1 (s9m / 面临-01
        :ARG0 (s9g / local-region
            :name (s9gn / name :op1 "加沙"))
        :ARG1 (s9j / 危机
            :mod (s9d / 大饥荒))
        :polarity -
        :aspect state)
    :op2 (s9f / 发生-01
        :ARG0 (s9d2 / 大饥荒)
        :ARG1 s9g
        :aspect activity)
    :quote s9w)

# ::snt 10
# sentence level graph:
(s10b / 报告-01
    :ARG0 (s10g / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10o / international-organization
                :name (s10n / name :op1 "联合国"))))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10p / 人
            :quant 31
            :ARG2-of (s10i / include-91
                :ARG1 (s10c / 人
                    :quant 27
                    :ARG1-of (s10e / identity-91
                        :ARG2 (s10k / 儿童)))))
        :cause (s10a / or
            :op1 (s10y / 营养不良-01
                :aspect state)
            :op2 (s10t / 脱水-00
                :aspect state))
        :place (s10l / local-region
            :name (s10ln / name :op1 "加沙"))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11i / identity-91
    :ARG1 (s11o / international-organization
        :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11z / 组织
        :mod (s11h / 人道主义)
        :ARG1-of (s11c / 创办-01
            :ARG0 (s11p / person
                :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                :ARG1-of (s11r / have-role-91
                    :ARG3 (s11a / and
                        :op1 (s11k / 厨师
                            :mod (s11m / 著名))
                        :op2 (s11b / 老板
                            :mod (s11d / 餐馆)))))
            :aspect performance)
        :ARG0-of (s11t / 致力于-01
            :ARG1 (s11v / 提供-01
                :ARG1 (s11y / 援助-01
                    :mod (s11s / 食品)
                    :aspect process)
                :ARG2 (s11e / and
                    :op1 (s11f / 灾民)
                    :op2 (s11g / 难民)
                    :ARG1-of (s11x / 影响-01
                        :ARG0 (s11q / or
                            :op1 (s11w / 灾害
                                :mod (s11zr / 自然))
                            :op2 (s11u / 冲突
                                :mod (s11wz / 武装)))
                        :aspect performance)
                    :place (s11gd / 世界各地))
                :aspect endeavor)
            :aspect endeavor)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :part (s12m / armed-organization
                :name (s12mn / name :op1 "国防军")
                :possessor-of (s12i / country
                    :name (s12in / name :op1 "以色列"))))
        :ARG1 (s12c / 汽车
            :possessor (s12o / international-organization
                :name (s12n / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12q / temporal-quantity
            :quant 2
            :unit (s12d / 天)
            :mod (s12b / 前
                :op1 (s12e / 事发-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s12t / 投诉-01
        :ARG0 s12o
        :ARG2 s12i
        :temporal (s12l / 立刻)
        :aspect performance)
    :op3 (s12y / 要求-01
        :ARG0 s12o
        :ARG1 (s12z / 保障-01
            :ARG1 (s12w / 安全
                :possessor (s12r / 人员
                    :ARG0-of (s12g / 工作-01
                        :aspect process)
                    :mod (s12h / 人道)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13o / international-organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (s13y / 约
            :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13w / 用于-01
            :ARG2 (s13j / 救援-01
                :mod (s13h / 人道主义)
                :aspect process)
            :aspect state))
    :source (s13c / 货船
        :place (s13p / 港口
            :part (s13b / 北部
                :part (s13d / local-region
                    :name (s13dn / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13q / temporal-quantity
        :quant 1
        :unit (s13k / 小时)
        :mod (s13f / 前
            :op1 (s13e / 发生-01
                :ARG0 (s13a / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14o / 组织
            :mod (s14t / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资
                :mod (s14j / 救援-01
                    :aspect process))
            :aspect state))
    :ARG2 (s14c / 仓库
        :ARG1-of (s14l / 位于-01
            :ARG2 (s14d / city
                :name (s14dn / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG1-of (s14z / 用以-01
            :ARG2 (s14f / 存放-01
                :ARG1 (s14g / 粮食
                    :mod (s14j2 / 救援-01
                        :aspect process))
                :aspect state)
            :aspect state))
    :manner (s14s / 护送-01
        :ARG0 (s14v / 车队
            :ARG1-of (s14r / 组成-01
                :ARG2 (s14a / 汽车
                    :quant 3
                    :unit (s14u2 / 辆))
                :aspect state))
        :ARG1 s14h
        :aspect activity)
    :temporal (s14e / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15m / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15x / 小型)
            :mod (s15j / 精确)
            :mod (s15z / 制导)
            :possessor (s15w / 无人机
                :possessor (s15y / 军队
                    :possessor-of (s15k / country
                        :name (s15kn / name :op1 "以色列")))))
        :ARG1 (s15a / 汽车
            :ord (s15o / ordinal-entity
                :value 1
                :unit (s15u / 辆)))
        :temporal (s15s / 首先)
        :temporal (s15h / 后
            :op1 (s15b / and
                :op1 (s15e / 卸下-01
                    :ARG0 (s15v / 车队)
                    :ARG1 (s15g / 粮食)
                    :aspect performance)
                :op2 (s15l / 离开-01
                    :ARG0 s15v
                    :ARG1 (s15q / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15f / and
        :op1 (s15i / 移动-01
            :ARG0 (s15p / 人员
                :ARG1-of (s15n / 存活-01
                    :aspect performance))
            :ARG2 (s15r / 车
                :ord (s15o2 / ordinal-entity
                    :value 2
                    :unit (s15u2 / 辆)))
            :aspect performance)
        :op2 (s15t / 逃跑-01
            :ARG0 s15p
            :aspect performance)
        :op3 (s15u3 / 呼救-01
            :ARG0 s15p
            :instrument (s15wx / 无线电)
            :ARG2 (s15sj / 上级)
            :aspect performance)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16m / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity
                :value 2
                :unit (s16u / 辆)))
        :temporal (s16h / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16q / temporal-quantity
                    :quant 数十
                    :unit (s16s / 秒钟))
                :aspect performance))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16w / 位置
            :ARG1-of (s16j / 击毁-01
                :ARG1 (s16k / 汽车
                    :ord (s16o2 / ordinal-entity
                        :value 1
                        :unit (s16u2 / 辆)))
                :aspect performance))
        :ARG2 (s16r / distance-quantity
            :quant (s16y / 约
                :op1 900)
            :unit (s16mi / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17m / 移动-01
        :ARG0 (s17p / 幸存者)
        :ARG2 (s17c / 汽车
            :ord (s17o / ordinal-entity
                :value 3
                :unit (s17u / 辆)))
        :purpose (s17e / 逃命-01
            :aspect endeavor)
        :aspect performance)
    :ARG2 (s17a / and
        :op1 (s17x / 袭击-01
            :ARG0 (s17w / 无人机)
            :ARG1 s17c
            :ord (s17o2 / ordinal-entity
                :value 3
                :unit (s17u2 / 次))
            :temporal (s17h / 后
                :op1 (s17d / 驶离-00
                    :ARG0 s17p
                    :ARG1 (s17l / 地点
                        :ARG1-of (s17r / 袭击-01
                            :ARG1 (s17k / 车
                                :ord (s17o3 / ordinal-entity
                                    :value 2
                                    :unit (s17u3 / 辆)))
                            :aspect performance))
                    :extent (s17q / distance-quantity
                        :quant (s17y / 约
                            :op1 1.6)
                        :unit (s17km / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17s / 身亡-01
            :ARG0 (s17g / 工作者
                :quant 7
                :unit (s17u4 / 名)
                :mod (s17hh / 人道)
                :part (s17v / 车队))
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离
            :mod (s18z / 整个)
            :ARG1-of (s18t / 逃离-01
                :ARG1 (s18zs / 追杀-01
                    :aspect activity)
                :aspect endeavor))
        :ARG1 (s18q / distance-quantity
            :quant 2.43
            :unit (s18k / 公里))
        :aspect state)
    :op2 (s18m / 命中-01
        :ARG1 (s18c / 车
            :mod (s18e / 每)
            :quant (s18j / 几乎)
            :unit (s18u / 辆))
        :manner (s18p / 精确)
        :temporal (s18g / 中
            :op1 (s18h / 过程))
        :aspect performance)
    :op3 (s18n / 命中-01
        :ARG1 (s18s / 车
            :ord (s18o / ordinal-entity
                :value 2
                :unit (s18u2 / 辆)))
        :manner (s18x / 直接)
        :degree intensifier
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19a / and
        :op1 (s19g / 得到-01
            :ARG0 (s19y / 军队
                :possessor-of (s19k / country
                    :name (s19kn / name :op1 "以色列")))
            :ARG1 (s19q / 情报
                :ARG0-of (s19c / 称-01
                    :aspect performance))
            :aspect performance)
        :op2 (s19f / 发现-01
            :ARG0 s19y
            :ARG1 (s19m / 混-01
                :ARG1 (s19p / 人员
                    :mod (s19w / 武装)
                    :quant 1
                    :unit (s19u / 名)
                    :ARG0-of (s19h / 持有-01
                        :ARG1 (s19e / 枪械)
                        :aspect state))
                :place (s19t / 货车)
                :aspect state)
            :temporal (s19dd / 当时)
            :quote s19c
            :aspect performance)
        :op3 (s19z / contrast-91
            :ARG1 (s19s / 停留-01
                :ARG0 (s19ad / and
                    :op1 s19p
                    :op2 s19t)
                :place (s19c2 / 仓库)
                :aspect state)
            :ARG2 (s19l / 离开-01
                :ARG0 (s19v / 车队
                    :possessor (s19o / international-organization
                        :name (s19on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                :ARG1 s19c2
                :manner (s19r / 路线
                    :ARG1-of (s19x / 获得-01
                        :ARG0 s19v
                        :ARG1 (s19pz / 批准-01
                            :ARG0 s19y
                            :aspect performance)
                        :aspect performance))
                :aspect performance)))
    :ARG2 (s19i / 下达-01
        :ARG0 (s19d / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19qa / 确保-01
                    :ARG1 (s19an / 安全
                        :possessor (s19rt / 路线
                            :mod (s19xg / 行驶)
                            :possessor s19v))
                    :aspect state)
                :aspect state))
        :ARG1 (s19n / 命令-01
            :ARG1 (s19at / 攻击-01
                :aspect performance)
            :aspect performance)
        :ARG2 (s19op / 操作员
            :mod (s19wj / 无人机))
        :purpose (s19pu / 确保-01
            :ARG1 (s19sf / 安全
                :possessor (s19jt / 路线
                    :mod (s19jj / 交通)))
            :aspect state)
        :aspect performance)
    :ARG1-of (s19hs / have-source-91
        :ARG2 s19y))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / international-organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :aspect performance)
(s20b / but-91
    :ARG1 (s20y / 印有-01
        :ARG1 (s20c / 车顶
            :part-of (s20q / 汽车
                :part-of (s20ch / 车队)))
        :ARG2 (s20g / 标志
            :possessor (s20t / 团体
                :mod (s20th / 该)))
        :manner (s20m / 清楚)
        :aspect state)
    :ARG2 (s20f / 发动-01
        :ARG0 (s20j / 军队
            :possessor-of (s20k / country
                :name (s20kn / name :op1 "以色列")))
        :ARG1 (s20x / 袭击-01
            :ARG1 s20ch
            :place (s20d / 去冲突地带
                :ARG1-of (s20e / identity-91
                    :ARG2 (s20dz / deconflicted-zone))
                :ARG1-of (s20r / 控制-01
                    :ARG0 s20j
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :quote s20z)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / organization
            :name (s21n / name :op1 "啤令猫")
            :ARG1-of (s21i / identity-91
                :ARG2 (s21z / 组织
                    :mod (s21d / 调查)
                    :mod (s21e / 报导))))
        :ARG1 (s21y / 影像)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21x / exist-91
            :ARG1 (s21k / 空袭-01
                :mod (s21t / 这次)
                :aspect performance)
            :ARG2 (s21c / 特征
                :possessor (s21p / 空袭-01
                    :mod (s21j / 精准)
                    :possessor (s21kq / country
                        :name (s21kn / name :op1 "以色列")))))
        :aspect performance)
    :op3 (s21g / identity-91
        :ARG1 (s21w / 坐标
            :mod (s21q / 全球定位)
            :possessor (s21r / 空袭-01
                :ord (s21o1 / ordinal-entity
                    :value 1
                    :unit (s21u1 / 次))
                :aspect performance))
        :ARG2 (s21s1 / string-entity
            :value "北纬31.4118°东经34.3231°"))
    :op4 (s21h / identity-91
        :ARG1 (s21w2 / 坐标
            :mod (s21q2 / 全球定位)
            :possessor (s21r2 / 空袭-01
                :ord (s21o2 / ordinal-entity
                    :value 2
                    :unit (s21u2 / 次))
                :aspect performance))
        :ARG2 (s21s2 / string-entity
            :value "北纬31.4168°东经34.3290°"))
    :op5 (s21m / identity-91
        :ARG1 (s21w3 / 坐标
            :mod (s21q3 / 全球定位)
            :possessor (s21r3 / 空袭-01
                :ord (s21o3 / ordinal-entity
                    :value 3
                    :unit (s21u3 / 次))
                :aspect performance))
        :ARG2 (s21s3 / string-entity
            :value "北纬31.4005°东经34.3115°")))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22l / 离-02
        :ARG0 (s22p / 位置
            :possessor (s22k / 空袭-01
                :ord (s22o / ordinal-entity
                    :value 2
                    :unit (s22u / 次))
                :aspect performance))
        :ARG1 (s22j / 空袭-01
            :ord (s22o2 / ordinal-entity
                :value 1
                :unit (s22u2 / 次))
            :aspect performance)
        :ARG2 (s22q / distance-quantity
            :quant 800
            :unit (s22m / 米))
        :aspect state)
    :op2 (s22l2 / 离-02
        :ARG0 (s22k2 / 空袭-01
            :ord (s22o3 / ordinal-entity
                :value 3
                :unit (s22u3 / 次))
            :aspect performance)
        :ARG1 (s22p2 / 位置
            :possessor (s22k3 / 空袭-01
                :ord (s22o4 / ordinal-entity
                    :value 2
                    :unit (s22u4 / 次))
                :aspect performance))
        :ARG2 (s22q2 / distance-quantity
            :quant 1.6
            :unit (s22km / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23c / contrast-91
    :ARG1 (s23z / 指定-01
        :ARG0 (s23i / country
            :name (s23in / name :op1 "以色列"))
        :ARG1 (s23d / 道路
            :place-of (s23e / 地点
                :ARG1-of (s23y / 遇袭-00
                    :aspect performance)
                :mod (s23t / 头两次)))
        :ARG2 (s23r / 人道主义援助可用道路
            :ARG1-of (s23x / identity-91
                :ARG2 (s23w / accessible-road-for-humanitarian-aid)))
        :aspect performance)
    :ARG2 (s23h / have-place-91
        :ARG1 (s23g / 地点
            :ARG1-of (s23f / 遇袭-00
                :aspect performance)
            :ord (s23o / ordinal-entity
                :value 3
                :unit (s23u / 次)))
        :ARG2 (s23p / 旁边
            :op1 s23d)
        :aspect state)
    :ARG1-of (s23s / have-source-91
        :ARG2 (s23a / international-organization
            :name (s23n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
            :ARG1-of (s23b / identity-91
                :ARG2 (s23ch / ocha)))))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24o / organization
            :name (s24on / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24p / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24h / 人道)
            :part (s24w / international-organization
                :name (s24wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24c / 穿着-01
                :ARG1 (s24z / 装备
                    :mod (s24y / 保护))
                :aspect state))
        :ARG2 (s24f / facility
            :name (s24fn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24d / city
                :name (s24dn / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :aspect performance)
        :aspect performance)
    :ARG2 (s24s / 不治身亡-01
        :ARG0 s24p
        :temporal (s24t / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25i / 遗体)
    :ARG2 (s25h / 医院
        :part (s25s / 南部
            :part (s25g / local-region
                :name (s25gn / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运回-01
        :ARG1 (s26i / 遗体
            :possessor (s26p / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26w / 外籍)
                :ARG0-of (s26g / 工作-01
                    :aspect process)))
        :ARG2 (s26o / 原居国)
        :path (s26e / country
            :name (s26en / name :op1 "埃及"))
        :temporal (s26d / date-entity
            :month 4
            :day 3)
        :aspect performance)
    :ARG2 (s26z / 葬-00
        :ARG1 (s26k / 雇员
            :mod (s26b / country
                :name (s26bn / name :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26ln / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27i / include-91
        :ARG1 (s27b / and
            :op1 (s27p1 / 人
                :quant 1
                :mod (s27n1 / nationality
                    :name (s27nn1 / name :op1 "巴勒斯坦"))
                :ARG0-of (s27y / 原居-00
                    :place (s27c / city
                        :name (s27cn / name :op1 "拉法" :op2 "市")
                        :part (s27s / 南部
                            :part (s27g / local-region
                                :name (s27gn / name :op1 "加沙"))))
                    :aspect state))
            :op2 (s27p2 / 人
                :quant 1
                :ARG0-of (s27l / 来自-01
                    :ARG1 (s27pl / country
                        :name (s27pn / name :op1 "波兰"))
                    :aspect state))
            :op3 (s27p3 / 人
                :quant 1
                :ARG0-of (s27m / 来自-01
                    :ARG1 (s27au / country
                        :name (s27an / name :op1 "澳大利亚"))
                    :aspect state))
            :op4 (s27p4 / 人
                :quant 1
                :ARG1-of (s27h / have-91
                    :ARG2 (s27gj / 国籍
                        :mod (s27sc / 双重)
                        :mod (s27ac / and
                            :op1 (s27us / nationality
                                :name (s27un / name :op1 "美国"))
                            :op2 (s27ca / nationality
                                :name (s27cm / name :op1 "加拿大"))))
                    :aspect state))
            :op5 (s27p5 / 人
                :quant 3
                :mod (s27ow / 另外)
                :ARG0-of (s27r / 来自-01
                    :ARG1 (s27uk / country
                        :name (s27kn / name :op1 "英国"))
                    :aspect state)))
        :ARG2 (s27v / 遇难者))
    :op2 (s27f / 服役-01
        :ARG0 (s27w / 工作者
            :quant 2
            :unit (s27u / 名)
            :mod (s27h2 / 人道)
            :mod (s27uk2 / nationality
                :name (s27k2 / name :op1 "英国"))
            :ARG0-of (s27x / 遇难-01
                :aspect performance)
            :ARG2-of (s27i2 / include-91
                :ARG1 s27p5))
        :place (s27m2 / armed-organization
            :name (s27mn / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28c / contrast-91
    :ARG1 (s28y / 要求-01
        :ARG0 (s28j / 家属
            :possessor (s28g / 工作者
                :mod (s28h / 人道)
                :mod (s28n / nationality
                    :name (s28nn / name :op1 "澳大利亚"))))
        :ARG1 (s28d / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28s / 涉及-01
                    :ARG0 (s28e / 事件)
                    :ARG1 (s28z / 罪行
                        :mod (s28w / 战争))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :ARG2 (s28a / and
        :op1 (s28r / 拒绝-01
            :ARG0 (s28j2 / 家属
                :possessor (s28g2 / 工作者
                    :mod (s28h2 / 人道)
                    :mod (s28n2 / and
                        :op1 (s28u / nationality
                            :name (s28un / name :op1 "美国"))
                        :op2 (s28ca / nationality
                            :name (s28cn / name :op1 "加拿大")))))
            :ARG1 (s28q / 接受-01
                :ARG1 (s28p / 道歉-01
                    :ARG0 (s28i / country
                        :name (s28in / name :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28k / 要求-01
            :ARG0 s28j2
            :ARG1 (s28f / 展开-01
                :ARG1 (s28o / 调查-01
                    :mod (s28x / 独立)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op3 (s28m / 要求-02
            :ARG0 s28j2
            :ARG1 (s28us / country
                :name (s28usn / name :op1 "美国"))
            :ARG2 (s28v / 停止-01
                :ARG1 (s28l / 提供-01
                    :ARG0 s28us
                    :ARG1 (s28wq / 武器)
                    :ARG2 s28i
                    :aspect activity)
                :aspect performance)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29p / 计划-01
        :ARG0 (s29o / international-organization
            :name (s29n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29x / 协调-01
            :ARG1 (s29s / 供应-01
                :ARG1 (s29g / 粮食
                    :quant 340
                    :unit (s29u / 公吨))
                :ARG2 (s29c / 平民
                    :mod (s29l / local-region
                        :name (s29ln / name :op1 "加沙")))
                :aspect endeavor)
            :aspect endeavor)
        :temporal (s29y / 原本)
        :aspect state)
    :ARG2 (s29a / and
        :op1 (s29z / 折返-01
            :ARG0 (s29d / 船队
                :mod (s29h / 货船)
                :ord (s29o2 / ordinal-entity
                    :value 2
                    :unit (s29u2 / 队))
                :ARG0-of (s29q / 前往-01
                    :ARG2 (s29l2 / local-region
                        :name (s29l2n / name :op1 "加沙"))
                    :purpose (s29t / 运送-01
                        :ARG1 (s29j / 粮食
                            :mod (s29jy / 救援-01
                                :aspect process))
                        :aspect endeavor)
                    :aspect endeavor))
            :ARG2 (s29k / country
                :name (s29kn / name :op1 "塞浦路斯"))
            :temporal (s29dd / date-entity
                :month 4
                :day 3)
            :temporal (s29hh / 后
                :op1 (s29w / 宣布-01
                    :ARG0 s29o
                    :ARG1 (s29zt / 暂停-01
                        :ARG1 (s29xd / 行动-01
                            :mod (s29rd / 人道主义)
                            :place (s29l3 / local-region
                                :name (s29l3n / name :op1 "加沙"))
                            :aspect process)
                        :aspect performance)
                    :aspect performance))
            :aspect performance)
        :op2 (s29i / identity-91
            :ARG1 (s29f / 粮食
                :quant (s29ap / 约
                    :op1 240)
                :unit (s29u3 / 公吨)
                :ARG1-of (s29m / 运载-01
                    :ARG0 s29d
                    :aspect performance))
            :ARG2 (s29pi / 批
                :ord (s29o3 / ordinal-entity
                    :value 2
                    :unit (s29u4 / 批))
                :part-of (s29yl / 粮
                    :mod (s29yy / 援助-01
                        :aspect process))))
        :op3 (s29i2 / identity-91
            :ARG1 (s29e / 批次
                :ord (s29o4 / ordinal-entity
                    :value 1
                    :unit (s29u5 / 批次))
                :quant 100
                :unit (s29u6 / 公吨))
            :ARG2 (s29pp / 批
                :ARG1-of (s29xx / 卸下-01
                    :path (s29pt / 港口
                        :part (s29bb / 北部
                            :part (s29gg / local-region
                                :name (s29gn / name :op1 "加沙"))))
                    :temporal (s29qf / 前
                        :op1 (s29kk / 空袭-01
                            :mod (s29bk / 本次)
                            :aspect performance))
                    :aspect performance)))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1e)
               (s1e :overlap s1v)
               (s1e :overlap s1a)
               (document-creation-time :before s2a)
               (s2a :overlap s2s)
               (s1e :after s3fa)
               (s3fa :before s3x)
               (s3x :overlap s3y)
               (s3x :after s3b)
               (s3b :overlap s3q)
               (document-creation-time :before s4c)
               (s4c :overlap s4d)
               (s4d :before s4j)
               (document-creation-time :before s5d)
               (s5d :contained s5f)
               (s5f :before s5r)
               (s5r :overlap s5w)
               (s5w :before s5b)
               (document-creation-time :before s7d)
               (s7d :contained s7s)
               (document-creation-time :before s8t)
               (s8t :overlap s8v)
               (s8t :before s8e)
               (document-creation-time :before s9w)
               (s9w :overlap s9m)
               (document-creation-time :before s10d)
               (present-reference :overlap s11c)
               (present-reference :overlap s11t)
               (document-creation-time :before s12k)
               (s12k :before s12e)
               (s12k :before s12t)
               (s12t :overlap s12y)
               (s13e :after s13x)
               (document-creation-time :before s13x)
               (document-creation-time :before s14q)
               (s13x :before s14q)
               (document-creation-time :before s15m)
               (s14q :before s15m)
               (s15m :before s15i)
               (s15i :before s15t)
               (s15t :overlap s15u3)
               (document-creation-time :before s16m)
               (s15m :before s16m)
               (s16m :overlap s16l)
               (document-creation-time :before s17m)
               (s16m :before s17m)
               (s17m :before s17x)
               (s17x :overlap s17s)
               (document-creation-time :before s18l)
               (document-creation-time :before s19s)
               (s19s :overlap s19l)
               (s19l :before s19i)
               (document-creation-time :before s20f)
               (document-creation-time :before s21f)
               (s21f :before s21b)
               (document-creation-time :before s24m)
               (s24m :before s24s)
               (document-creation-time :before s25y)
               (document-creation-time :before s26d)
               (s26d :contained s26y)
               (s26y :overlap s26z)
               (document-creation-time :before s29dd)
               (s29dd :contained s29z)
               (s29w :before s29z))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1e)
            (author :full-affirmative s1v)
            (author :full-affirmative s1y)
            (author :full-affirmative s2s)
            (author :full-affirmative s2a)
            (author :full-affirmative s3x)
            (author :full-affirmative s3z)
            (author :full-affirmative s3ac)
            (author :full-affirmative s3ay)
            (author :full-affirmative s3fa)
            (author :full-affirmative s3y)
            (author :full-negative s3f)
            (author :full-affirmative s3w)
            (author :full-affirmative s3r)
            (author :full-affirmative s3b)
            (author :full-affirmative s3q)
            (author :full-affirmative s3kk)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s4k)
            (author :full-affirmative s4dz)
            (author :full-affirmative s4w)
            (author :full-affirmative s4h)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7s)
            (author :full-affirmative s7w)
            (author :full-affirmative s7t)
            (author :full-affirmative s7y)
            (author :full-affirmative s7x)
            (author :full-affirmative s8t)
            (author :full-affirmative s8s)
            (author :full-affirmative s8x)
            (author :full-affirmative s8y)
            (author :full-affirmative s8z)
            (author :full-affirmative s8c)
            (author :full-affirmative s8e)
            (author :full-affirmative s8v)
            (author :full-affirmative s8p)
            (author :full-affirmative s8j)
            (author :full-negative s8zh)
            (author :full-affirmative s8jy)
            (author :full-affirmative s8p2)
            (author :full-affirmative s8gy)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8jy2)
            (author :full-affirmative s9w)
            (author :full-negative s9m)
            (author :full-affirmative s9f)
            (author :full-affirmative s10b)
            (author :full-affirmative s10d)
            (author :full-affirmative s10y)
            (author :full-affirmative s10t)
            (author :full-affirmative s11c)
            (author :full-affirmative s11t)
            (author :full-affirmative s11v)
            (author :full-affirmative s11y)
            (author :full-affirmative s11x)
            (author :full-affirmative s12k)
            (author :full-affirmative s12e)
            (author :full-affirmative s12t)
            (author :full-affirmative s12y)
            (author :full-affirmative s12z)
            (author :full-affirmative s12g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s13e)
            (author :full-affirmative s13a)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14j)
            (author :full-affirmative s14l)
            (author :full-affirmative s14z)
            (author :full-affirmative s14f)
            (author :full-affirmative s14j2)
            (author :full-affirmative s14s)
            (author :full-affirmative s14r)
            (author :full-affirmative s15m)
            (author :full-affirmative s15e)
            (author :full-affirmative s15l)
            (author :full-affirmative s15i)
            (author :full-affirmative s15n)
            (author :full-affirmative s15t)
            (author :full-affirmative s15u3)
            (author :full-affirmative s16m)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s16j)
            (author :full-affirmative s17m)
            (author :full-affirmative s17e)
            (author :full-affirmative s17x)
            (author :full-affirmative s17d)
            (author :full-affirmative s17r)
            (author :full-affirmative s17s)
            (author :full-affirmative s18l)
            (author :full-affirmative s18t)
            (author :full-affirmative s18zs)
            (author :full-affirmative s18m)
            (author :full-affirmative s18n)
            (author :full-affirmative s19g)
            (author :full-affirmative s19c)
            (author :full-affirmative s19f)
            (author :full-affirmative s19m)
            (author :full-affirmative s19h)
            (author :full-affirmative s19s)
            (author :full-affirmative s19l)
            (author :full-affirmative s19x)
            (author :full-affirmative s19pz)
            (author :full-affirmative s19i)
            (author :full-affirmative s19fz)
            (author :full-affirmative s19qa)
            (author :full-affirmative s19n)
            (author :full-affirmative s19at)
            (author :full-affirmative s19pu)
            (author :full-affirmative s20z)
            (author :full-affirmative s20y)
            (author :full-affirmative s20f)
            (author :full-affirmative s20x)
            (author :full-affirmative s20r)
            (author :full-affirmative s21f)
            (author :full-affirmative s21b)
            (author :full-affirmative s21k)
            (author :full-affirmative s21p)
            (author :full-affirmative s21r)
            (author :full-affirmative s21r2)
            (author :full-affirmative s21r3)
            (author :full-affirmative s22l)
            (author :full-affirmative s22k)
            (author :full-affirmative s22j)
            (author :full-affirmative s22l2)
            (author :full-affirmative s22k2)
            (author :full-affirmative s22k3)
            (author :full-affirmative s23z)
            (author :full-affirmative s23y)
            (author :full-affirmative s23h)
            (author :full-affirmative s23f)
            (author :full-affirmative s24m)
            (author :full-affirmative s24c)
            (author :full-affirmative s24q)
            (author :full-affirmative s24s)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26g)
            (author :full-affirmative s26z)
            (author :full-affirmative s27y)
            (author :full-affirmative s27l)
            (author :full-affirmative s27m)
            (author :full-affirmative s27h)
            (author :full-affirmative s27r)
            (author :full-affirmative s27f)
            (author :full-affirmative s27x)
            (author :full-affirmative s28y)
            (author :full-affirmative s28d)
            (author :full-affirmative s28s)
            (author :full-affirmative s28r)
            (author :full-affirmative s28q)
            (author :full-affirmative s28p)
            (author :full-affirmative s28k)
            (author :full-affirmative s28f)
            (author :full-affirmative s28o)
            (author :full-affirmative s28m)
            (author :full-affirmative s28v)
            (author :full-affirmative s28l)
            (author :full-affirmative s29p)
            (author :full-affirmative s29x)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29q)
            (author :full-affirmative s29t)
            (author :full-affirmative s29jy)
            (author :full-affirmative s29w)
            (author :full-affirmative s29zt)
            (author :full-affirmative s29xd)
            (author :full-affirmative s29m)
            (author :full-affirmative s29xx)
            (author :full-affirmative s29kk)
            (author :full-affirmative s29yy))
    :coref ((s1e :same-event s3kk)
            (s1e :same-event s4k)
            (s1e :same-event s21k)
            (s2a :same-event s1e)))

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; international-organization :possessor 车队; identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod 人道主义 ... (11 more)
  you have, the gold does not: 案 :topic 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; identity-91 :ARG2 空袭-01; 车队 :possessor international-organization; international-organization :mod 人道主义组织; 人道主义组织; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 空袭-01 :temporal 当时 ... (3 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"
  you have, the gold does not: 工作者 :unit 名; 名; have-cause-91 :aspect performance
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 援助-01; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 袭击-01 :ARG1 援助者; 援助者; 援助者 :mod 人道; 袭击-01 :aspect performance; and :op3 and; and; and :op1 表示-01; 国 :possessor 领袖; 国 ... (9 more)
  you have, the gold does not: 行动-01 :theme 援助-01; 援助-01 :aspect process; 行动-01 :aspect activity; 宣布-01 :temporal 后; 行为 :mod and; 袭击-01 :ARG1 人; 人; 援助-01 :ARG0 人; 援助-01; 援助-01 :aspect process; 人 :mod 人道; 袭击-01 :aspect habitual; and :op3 表示-01; 领袖 :mod 各国 ... (8 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 以为-01 :ARG0 country; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队; 以为-01 :manner 误; 误
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; 以为-01 :ARG0 以方; 混入-01 :ARG1 成员; 成员 :mod 武装; 武装; have-org-role-92 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯" ... (3 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG1 event; event; event :name name; 宣战-01 :ARG1 and
  you have, the gold does not: 发动-01 :ARG1 incident; incident; incident :name name; country :mod 方面; 方面; 反击-01 :ARG0 country; 反击-01 :ARG1 发动-01; 予以-01 :temporal 随即; 随即; 宣战-01 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 封锁-01 :aspect performance
  you have, the gold does not: 封锁-01 :aspect activity; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 简称-01 :aspect state; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :mod 已; 已; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 援助-01 :aspect process; 平民 :part local-region; 提供-01 :aspect state; 工作-01 :aspect state; 身亡-01 :place 中; 中; 中 :op1 行动-01; 行动-01 :aspect performance
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and; and :op1 通过-01; 通过-01; 通过-01 :ARG0 法官; 法官; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name; name :op1 "联合国"; name :op2 "国际法院"; 参与-01 :ARG0 法官 ... (97 more)
  you have, the gold does not: empty
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决-01; 面临-01 :polarity -; 危机 :mod 大饥荒; 面临-01 :aspect state; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; identity-91 :aspect state
  you have, the gold does not: 死亡-01 :cause or; 营养不良-01 :aspect state; 脱水-01 :aspect state
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; 老板 :possessor 餐馆; and :mod 著名; and :op2 致力于-01; 致力于-01 :ARG0 international-organization; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and; and :op1 灾害; and :op2 冲突 ... (2 more)
  you have, the gold does not: 厨师 :mod 著名; 老板 :mod 餐馆; 致力于-01 :ARG0 组织; 援助-01 :mod 食品; 援助-01 :aspect process; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突; and :place 各地; 提供-01 :aspect habitual; 组织 :aspect state
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; international-organization :possessor 汽车; temporal-quantity :quant 两; 两; country; country :name name; name; name :op1 "以色列"; 要求-01 :ARG1 country; 要求-01 :ARG2 保障-01; 人员 :possessor 安全; 工作-01 :mod 人道; 保障-01 :aspect state
  you have, the gold does not: 狙击手 :possessor armed-organization; 汽车 :possessor international-organization; temporal-quantity :quant 2; 投诉-01 :temporal 立刻; 立刻; 要求-01 :ARG1 保障-01; 安全 :possessor 人员; 人员 :mod 人道; 保障-01 :aspect performance
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 北部 :part country-region; country-region; country-region :name name; 前 :op1 发生-01; temporal-quantity :quant 一; 一
  you have, the gold does not: 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect process; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant 1; 前 :op1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 前往-01 :ARG1 仓库; 位于-01 :ARG0 仓库; 位于-01 :ARG1 city; 用以-01 :ARG0 仓库; 用以-01 :ARG1 存放-01; 存放-01 :aspect activity; 前往-01 :aspect activity; 组成-01 :ARG0 车队; 组成-01 :ARG1 汽车; 护送-01 :aspect performance
  you have, the gold does not: 货车 :possessor 组织; 前往-01 :ARG2 仓库; 位于-01 :place 仓库; 位于-01 :ARG1 仓库; 位于-01 :ARG2 city; 用以-01 :ARG1 仓库; 用以-01 :ARG2 存放-01; 存放-01 :aspect habitual; 组成-01 :ARG1 车队; 组成-01 :ARG2 汽车; 护送-01 :ARG1 货车; 护送-01 :aspect activity; 前往-01 :temporal 尔后; 尔后 ... (1 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and; and :op1 卸下-01; 卸下-01; 卸下-01 :ARG0 车队; 车队; 卸下-01 :ARG1 粮食; 粮食; 卸下-01 :aspect performance; and :op2 离开-01; 离开-01; 离开-01 :ARG0 车队; 离开-01 :ARG1 仓库 ... (59 more)
  you have, the gold does not: empty
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: temporal-quantity :quant 数十; 数十; 击毁-01 :place 位置
  you have, the gold does not: 行驶-01 :ARG0 车; temporal-quantity :quant "数十"; 击毁-01 :ARG1 位置
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车; 遭到-01 :ARG1 袭击-01; ordinal-entity :unit 次; 次 ... (7 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; and; and :op1 移动-01; and :op2 逃命-01; 逃命-01 :ARG0 幸存者; but-91 :ARG2 and; and; and :op1 袭击-01; 袭击-01 :ARG1 幸存者; 袭击-01 :temporal 后; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 车; 袭击-01 :place 车 ... (1 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and; and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity ... (33 more)
  you have, the gold does not: empty
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车; 货车 :mod 该; 该 ... (33 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 称-01 :ARG1 情报; 称-01; 称-01 :ARG2 发现-01; 发现-01 :ARG1 人员; 人员 :mod 武装; 武装; 混-01 :ARG1 人员; 混-01; 混-01 :place 货车; 混-01 :aspect state; 称-01 :aspect performance; and :op2 contrast-91 ... (25 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 印有-01 :ARG0 标志; 团体 :possessor 标志; 印有-01 :ARG1 and; 汽车 :possessor and; 车队 :part 汽车; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; identity-91 :ARG1 去冲突地带
  you have, the gold does not: 印有-01 :ARG1 标志; 标志 :possessor 团体; 印有-01 :place and; 汽车 :part 车顶; 汽车 :mod 车队; 汽车 :part 侧面; 袭击-01 :place 地带; 地带; 地带 :name name; name; name :op1 "去冲突地带"; identity-91 :ARG1 地带; 控制-01 :ARG1 地带
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; organization; organization :name name; name; name :op1 "啤令猫"; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod and; and ... (68 more)
  you have, the gold does not: empty
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :aspect performance; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument ... (6 more)
  you have, the gold does not: and :op1 隔-01; 隔-01; 隔-01 :ARG0 位置; 位置 :possessor 空袭-01; 发生-01 :ARG0 空袭-01; 发生-01; 发生-01 :aspect performance; 隔-01 :ARG1 空袭-01; 隔-01 :extent distance-quantity; distance-quantity :unit 米; 米; 隔-01 :aspect state; and :op2 隔-01; 隔-01 ... (12 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 道路; 可用-01 :ARG0 道路; 可用-01; 可用-01 :purpose 援助-01; 援助-01 ... (10 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 获-01; 地点 :part 道路; 遇袭-00 :ARG1 地点; 地点 :ord ordinal-entity; ordinal-entity :value 2; ordinal-entity :range-start 1; 道路 :name name; name :op1 "人道主义援助可用道路"; have-source-91 :ARG1 获-01; name; contrast-91 :ARG2 have-place-91; 地点 :ord ordinal-entity; 遇袭-00 :ARG1 地点 ... (4 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; name :op3 "新月"; name :op4 "会"; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 移送-01 :ARG2 facility; facility :part city; name :op1 "代尔拜莱赫"; but-91 :op2 不治身亡-01 ... (3 more)
  you have, the gold does not: but-91 :ARG1 移送-01; name :op3 "新月会"; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; 移送-01 :goal facility; facility :place city; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; but-91 :ARG2 不治身亡-01 ... (1 more)
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00; 葬-00 :ARG0 雇员; 葬-00 :place local-region; 葬-00 :aspect performance
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 工作-01 :aspect state; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-01; 葬-01; 葬-01 :ARG1 雇员; 葬-01 :place local-region; 葬-01 :aspect performance
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and; and :op1 person; person; person :mod country; country; country :name name; name; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city ... (93 more)
  you have, the gold does not: empty
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; and :op2 and; and :op1 拒绝-01; 工作者 :possessor 家属; and; 接受-01 :ARG0 道歉-01; and :op2 and; and; and :op1 要求-02; 要求-02 :ARG2 展开-01; 展开-01 :aspect activity; and :op2 要求-02; 要求-02 ... (7 more)
  you have, the gold does not: and :op1 contrast-91; contrast-91; contrast-91 :ARG1 要求-01; 家属 :possessor 工作者; contrast-91 :ARG2 拒绝-01; 家属 :possessor 工作者; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op2 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 展开-01; 调查-01 :aspect performance; 展开-01 :aspect performance ... (2 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; consecutive :op2 供应-01; 粮食 :unit "公吨"; 供应-01 :ARG2 平民; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 计划-01 :mod 原本; 原本; 计划-01 :aspect performance; 运送-01 :ARG0 船队; 运送-01 :goal local-region ... (38 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 供应-01 :recipient 平民; 平民 :part local-region; 计划-01 :aspect state; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队; 前往-01; 前往-01 :ARG2 local-region; 前往-01 :purpose 运送-01 ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 空袭-01(s4)); (发动-01(s5) :after 予以-01(s5)) ... (259 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (袭击-01(s2) :overlap 身亡-01(s2)); (author :full-affirmative have-cause-91(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :after 发生-01(s3)); (宣布-01(s3) :before 指出-01(s3)); (宣布-01(s3) :before 表示-01(s3)); (宣布-01(s3) :before 谴责-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative 震惊-01(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (承认-01(s4) :before 坚持-01(s4)); (空袭-01(s1) :same-event 空袭-01(s4)); (发动-01(s5) :before 予以-01(s5)); (予以-01(s5) :before 宣战-01(s5)); (宣战-01(s5) :before 爆发-01(s5)); (document-creation-time :before 面临-01(s6)); (document-creation-time :before 至(s7)); (至(s7) :contained 身亡-01(s7)); (author :full-affirmative 援助-01(s7)); (author :full-affirmative 营养不良-01(s10)); (author :full-affirmative 脱水-01(s10)); (document-creation-time :before 开火-01(s12)); (开火-01(s12) :before 投诉-01(s12)) ... (25 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; 案; identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 车队; international-organization :possessor 车队; international-organization; international-organization :name name ... (23 more)
  you have, the gold does not: identity-91 :ARG1 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; identity-91 :ARG2 空袭-01; 空袭-01 :quant 3; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 空袭-01 :temporal 当时; 当时; 当时 :mod 提供-01 ... (2 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 工作者 :unit 名; 名
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 指出-01 :ARG1 饶恕-01; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :aspect state; 袭击-01 :aspect performance; and :op3 and; 国 :possessor 领袖; 国; 国 :mod 各; 各; 国 :part 世界; 谴责-01 :ARG1 事件 ... (4 more)
  you have, the gold does not: 援助-01 :aspect process; 行动-01 :aspect process; 宣布-01 :temporal 后; and :op3 饶恕-01; 行为 :mod and; 作为-02 :aspect activity; 袭击-01 :aspect activity; 饶恕-01 :quote 指出-01; and :op4 and; 领袖 :mod 各国; 各国; 各国 :mod 世界; 表示-01 :ARG1 震惊; 震惊 ... (1 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 以为-01 :ARG0 country; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队; identity-91 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; 坚持-01 :ARG0 以方; 以方; 以为-01 :ARG0 以方; 混入-01 :ARG1 成员; 成员 :mod 武装; 武装; have-org-role-92 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯" ... (1 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and
  you have, the gold does not: and :op1 反击-01; 反击-01 :ARG0 以色列方面; 以色列方面; country :possessor 以色列方面; 反击-01 :ARG1 发动-01; 反击-01 :temporal 随即; 随即; 宣战-01 :ARG0 以色列方面; 宣战-01 :ARG1 armed-organization; armed-organization; armed-organization :name name; name :op1 "哈马斯"; name
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 封锁-01 :aspect performance
  you have, the gold does not: local-region; local-region :name name; name; name :op1 "加沙"; name :op2 "地带"; 封锁-01 :aspect activity; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :aspect habitual; 简称-01 :aspect state; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :mod 已; 已; 身亡-01 :temporal 行动-01; 行动-01 :aspect activity
  you have, the gold does not: 援助-01 :aspect process; 平民 :mod local-region; 提供-01 :aspect state; 工作-01 :aspect state; 身亡-01 :temporal 中; 中; 中 :op1 行动-01; 行动-01 :aspect process
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 犯下-01 :ARG1 罪; 罪; 罪 :mod 灭绝-01; 诉-00 :aspect performance; 参与-01 :aspect performance; 通过-01 :mod 一致; 进入-01 :ARG0 物资; 救援-01 :aspect performance; 进入-01 :ARG1 local-region; 阻碍-01 :ARG1 进入-01; 保证-01 :aspect state ... (11 more)
  you have, the gold does not: 审理-01 :ARG0 法官; 犯下-01 :ARG1 灭绝-01; 裁决-01 :mod 临时; 临时; 通过-01 :manner 一致; 通过-01 :temporal temporal-quantity; 事发-01 :aspect performance; 进入-01 :ARG1 物资; 救援-01 :aspect process; 进入-01 :ARG2 local-region; 进入-01 :manner 阻碍-01; 保证-01 :aspect performance; 水电 :mod 基本; 水电 :mod 生活 ... (12 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; 面临-01; 面临-01 :ARG0 local-region; local-region; local-region :name name; name; name :op1 "加沙"; 面临-01 :ARG1 危机; 危机; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒 ... (11 more)
  you have, the gold does not: 写道-01 :ARG0 裁决-01; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; or :op2 脱水-01; 脱水-01; identity-91 :aspect state
  you have, the gold does not: 死亡-01 :cause or; 营养不良-01 :aspect state; or :op2 脱水-00; 脱水-00; 脱水-00 :aspect state
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; 老板 :possessor 餐馆; and :mod 著名; identity-91 :aspect state; and :op2 致力于-01; 致力于-01 :ARG0 international-organization; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and; and :op1 灾害 ... (8 more)
  you have, the gold does not: 厨师 :mod 著名; 老板 :mod 餐馆; 致力于-01 :ARG0 组织; 援助-01 :mod 食品; 援助-01 :aspect process; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突; 影响-01 :aspect performance; and :place 世界各地; 世界各地 ... (2 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 要求-01 :ARG1 country; 要求-01 :ARG2 保障-01; 人员 :possessor 安全 ... (3 more)
  you have, the gold does not: 汽车 :possessor international-organization; temporal-quantity :quant 2; and :op2 投诉-01; 投诉-01 :temporal 立刻; 立刻; and :op3 要求-01; 要求-01 :ARG1 保障-01; 安全 :possessor 人员; 工作-01 :aspect process; 人员 :mod 人道; 保障-01 :aspect performance
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 北部 :part country-region; country-region; country-region :name name; temporal-quantity :quant 一; 一
  you have, the gold does not: 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect process; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant 1
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 运送-01 :aspect activity; 前往-01 :ARG1 仓库; 位于-01 :ARG0 仓库; 位于-01 :ARG1 city; 用以-01 :ARG0 仓库; 用以-01 :ARG1 存放-01; 存放-01 :aspect activity; 前往-01 :aspect activity; 车队 :quant 1; 车队 :unit 个; 个 ... (3 more)
  you have, the gold does not: 货车 :possessor 组织; 运送-01 :aspect state; 前往-01 :ARG2 仓库; 位于-01 :ARG1 仓库; 位于-01 :ARG2 city; 用以-01 :ARG1 仓库; 用以-01 :ARG2 存放-01; 存放-01 :aspect state; 组成-01 :ARG1 车队; 组成-01 :ARG2 汽车; 护送-01 :ARG1 货车; 护送-01 :aspect activity; 前往-01 :temporal 尔后; 尔后 ... (1 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 制导 :mod 精确; 军队 :possessor 导弹; 汽车 :part 车队; consecutive :op3 and; 存活-01 :ARG0 人员; 存活-01 :aspect state; 移动-01 :goal 车; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; and :op2 呼救-01 ... (1 more)
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :mod 精确; 导弹 :possessor 无人机; 无人机 :possessor 军队; 命中-01 :temporal 首先; 首先; 命中-01 :temporal 后; 后; 后 :op1 and; consecutive :op2 and; 存活-01 :ARG1 人员; 存活-01 :aspect performance; 移动-01 :ARG2 车; and :op2 逃跑-01 ... (4 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor; 数十; 击毁-01 :place 位置
  you have, the gold does not: 行驶-01 :ARG0 车; 行驶-01 :aspect performance; 击毁-01 :ARG1 位置
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01; 遭到-01 :ARG0 汽车; 遭到-01 :ARG1 袭击-01; 遭到-01 :temporal 后; 后 :op1 驶离-01 ... (7 more)
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :purpose 逃命-01; but-91 :ARG2 and; and; and :op1 袭击-01; 袭击-01 :ARG1 汽车; 袭击-01 :temporal 后; 后 :op1 驶离-00; 驶离-00; 驶离-00 :ARG0 幸存者; 驶离-00 :ARG1 地点; 袭击-01 :ARG1 地点; 驶离-00 :extent distance-quantity ... (2 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :mode expressive
  you have, the gold does not: 逃离-01 :ARG1 距离; 逃离-01 :aspect endeavor; 车 :mod 每; 每; 车 :quant 几乎; 车 :unit 辆; 辆; 命中-01 :degree intensifier
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车; 货车 :mod 该; 该 ... (38 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 称-01 :ARG0 情报; 称-01; 称-01 :aspect performance; and :op2 发现-01; 发现-01 :ARG0 军队; 发现-01 :ARG1 混-01; 混-01; 混-01 :ARG1 人员; 人员 :mod 武装; 武装; 混-01 :place 货车; 混-01 :aspect state ... (27 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 标志; 团体 :possessor 标志; 团体; 团体 :mod 该; 该; 印有-01 :ARG1 and; and; and :op1 车顶; 车顶 ... (34 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; include-91 :ARG2 空袭-01; include-91; include-91 :ARG1 and; and; and :op1 空袭-01; 空袭-01 :place geographical-coordinate-entity ... (24 more)
  you have, the gold does not: 组织 :mod 调查; 调查; 组织 :mod 报导; 报导; 特征 :possessor 空袭-01; 空袭-01 :mod 精准; 空袭-01 :possessor country; and :op3 identity-91; identity-91 :ARG1 坐标; 坐标; 坐标 :mod 全球定位; 全球定位; 坐标 :possessor 空袭-01; ordinal-entity :unit 次 ... (34 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00; 隔-00; 隔-00 :ARG0 implicit-argument; implicit-argument ... (4 more)
  you have, the gold does not: and :op1 离-02; 离-02; 离-02 :ARG0 位置; 位置 :possessor 空袭-01; ordinal-entity :unit 次; 次; 离-02 :ARG1 空袭-01; ordinal-entity :unit 次; 次; 离-02 :ARG2 distance-quantity; distance-quantity :unit 米; 米; 离-02 :aspect state; and :op2 离-02 ... (19 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; 指定-01 :ARG2 道路; 道路 ... (17 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 指定-01; 遇袭-00 :ARG1 地点; 地点 :mod 头两次; 头两次; 指定-01 :ARG2 人道主义援助可用道路; 人道主义援助可用道路; identity-91 :ARG1 人道主义援助可用道路; contrast-91 :ARG2 have-place-91; 遇袭-00 :ARG1 地点; 地点 :ord ordinal-entity; ordinal-entity :unit 次; 次; 旁边 :op1 道路 ... (1 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; facility :part city; name :op1 "代尔拜莱赫"; but-91 :op2 不治身亡-01; 不治身亡-01 :mod 全员; 全员; 不治身亡-01 :mod 最终
  you have, the gold does not: but-91 :ARG1 移送-01; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; facility :place city; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; but-91 :ARG2 不治身亡-01; 不治身亡-01 :temporal 最终
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 工作-01 :aspect process; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 雇员
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person; person; person :quant 1; 来自-01 :ARG0 person ... (20 more)
  you have, the gold does not: and :op1 include-91; and :op1 人; 人; 人 :quant 1; 人 :mod nationality; 原居-00 :ARG0 人; 原居-00; 原居-00 :place city; name :op2 "市"; 原居-00 :aspect state; and :op2 人; 人; 人 :quant 1; 来自-01 :ARG0 人 ... (30 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; and :op2 and; 工作者 :possessor 家属; and; 接受-01 :ARG0 道歉-01; and :op2 and; and; and :op1 要求-02; 要求-02 :ARG2 展开-01; 展开-01 :aspect activity; and :op2 要求-02; 要求-02; 要求-02 :ARG0 家属 ... (7 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-01; 家属 :possessor 工作者; contrast-91 :ARG2 and; 家属 :possessor 工作者; 接受-01 :ARG1 道歉-01; and :op2 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 展开-01; 调查-01 :aspect performance; 展开-01 :aspect performance; 要求-01 :aspect performance; and :op3 要求-02 ... (2 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 计划-01 :mod 原本; 计划-01 :aspect performance; but-91 :ARG2 折返-01; 运送-01 :ARG0 船队; 运送-01 :goal local-region ... (32 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 平民 :mod local-region; 计划-01 :temporal 原本; 计划-01 :aspect state; but-91 :ARG2 and; and :op1 折返-01; 船队 :ord ordinal-entity; ordinal-entity :unit 队; 队; 前往-01 :ARG0 船队; 前往-01; 前往-01 :ARG2 local-region ... (33 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (author :full-negative international-organization(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative identity-91(s4)); (author :full-affirmative 空袭-01(s4)) ... (226 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (袭击-01(s2) :overlap 身亡-01(s2)); (袭击-01(s2) :same-event 空袭-01(s1)); (空袭-01(s1) :after 发生-01(s3)); (发生-01(s3) :before 宣布-01(s3)); (宣布-01(s3) :after 表示-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (道歉-01(s4) :before 坚持-01(s4)); (空袭-01(s1) :same-event 空袭-01(s4)); (发动-01(s5) :before 反击-01(s5)); (宣战-01(s5) :before 爆发-01(s5)); (date-entity(s7) :contained 身亡-01(s7)); (author :full-affirmative 援助-01(s7)); (document-creation-time :before 通过-01(s8)); (通过-01(s8) :overlap 要求-02(s8)); (通过-01(s8) :before 事发-01(s8)); (author :full-affirmative 事发-01(s8)); (author :full-affirmative 救援-01(s8)); (document-creation-time :before 死亡-01(s10)); (author :full-affirmative 营养不良-01(s10)); (author :full-affirmative 脱水-00(s10)); (present-reference :overlap 创办-01(s11)); (present-reference :overlap 致力于-01(s11)); (document-creation-time :before 开火-01(s12)) ... (46 more)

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
