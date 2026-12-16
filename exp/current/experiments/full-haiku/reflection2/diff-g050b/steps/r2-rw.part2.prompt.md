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

- Format: write exactly one `# ::snt N` graph for each numbered sentence, using the document's own numbering. Each sentence is ONE rooted graph. Never write two or more top-level graphs under one `# ::snt`. If a sentence has several clauses, join them under `and`, `consecutive`, `but-91` or similar, or make one clause a `:cause`, `:purpose` or `:temporal` of the other. Never split a sentence into "15b", never skip a sentence, and never add free-text "Note:" lines.
- Every concept node needs its own variable. This includes small modifiers, adverbs, units and abstract nodes: `:mod (s2x4 / 自由)`, `:temporal (s3x16 / 今后)`, `(s7b / but-91 ...)`, `(s2a / and ...)`, `:unit (s3x4 / 美分)`. A bare concept such as `:mod 自由`, `(and :op1 面值 ...)`, `(争议)` or `:unit 种` is an error. Only attribute values stay bare: `-`, numbers, `intensifier`, `1st`, `plural`, `performance`, and the strings inside `name`.
- Use only the roles in the specification. Invented roles such as `:poss`, `:location`, `:conj`, `:quantity`, `:same-event-marker`, or `:opN` under an event predicate are errors. Use `:possessor`, `:place`, and `:part`/`:part-of`. Never use temporal relations that are not in the spec (`:contains`, `:same-event`) in the temporal group.
- Do not put `:modal-strength` inside sentence graphs. Modal strength goes only in the document-level `:modal` group.
- Lexical concepts are the Chinese words as written in the sentence (after segmentation): 年, 天, 小时, 米, 公里, 汽车, 医院, 人, 人们, 以为-01. English words such as year, car or think-01 are wrong. English is used only for abstract concepts (spec 2.1/2.2) and named-entity types.
- Predicates: look up EVERY verb, adjective predicate and event noun with propbank_lookup, and use a sense it lists. Most common verbs have a -01 sense. Use `-00` only when the lookup returns nothing.
  - Senses confirmed by the gold: 设计-01, 授权-01 (ARG0 authorizer, ARG1 the thing authorized, e.g. 发行-01), 认为-01, 想-01 (also for 想办法), 方便-01, 获得-01, 生产-01, 发行-01, 通过-01, 停产-01, 中止-01, 刻有-01 (ARG1 = the thing carved on, ARG2 = what is carved), 头戴-01, 组成-01, 发生-01, 造成-01, 发布-01, 罹难-01, 受伤-01, 留置-01, 失联-01, 倒塌-01, 损毁-01, 停驶-01, 启动-01, 接驳-01, 封闭-01, 影响-01, 贴出-01, 外宿-01, 散落-01, 批评-01, 移除-01, 表示-01, 接受-01, 访问-01, 宣布-01, 捐出-01, 捐-01, 称-02, 质疑-01, 引用-01, 发言-01, 一心-00.
  - Keep the word as segmented: 刻有-01, not 刻-01; 头戴-01, not 戴-01.
- Event nouns get predicate senses when they denote actions (援助-01, 救援-01, 行动-01, 空袭-01, 发言-01). Nominalized events also get `:aspect` and modal triples.
- A section header line that is a lone noun ("争议 ：") is just `(s8a / 争议)`, with no sense and no aspect.
- Adjective and stative predicates: prefer the adjective as its own predicate with its PropBank sense: 少-01 (ARG1 the thing that is few), 有限-01 (ARG0), 薄-01 (ARG0), 别具一格-01, 离谱-01 (ARG0), 不同. Use `have-mod-91` only when no sense exists. Degree words 很/非常/最为/太 become `:degree intensifier` on the adjective, e.g. `(罕见 :degree intensifier)`, `(离谱-01 :ARG0 金额 :degree intensifier)`.
- Copula 是:
  - With a nominal predicate it is `identity-91` (ARG1 subject, ARG2 predicate noun), never `be-01`.
  - "X 是 为了 Y" is `(identity-91 :ARG1 X :purpose Y)`.
  - A 是…的 cleft with a full verb inside ("X 是 由 Y 设计 …… 生产 的 一种 金币") is rooted in the verb, not in identity-91: `(设计-01 :ARG0 Y :ARG1 X)`. The other relative-clause verbs hang on X (`:ARG0-of 获得-01`, `:ARG1-of 生产-01`).
- Existential/possessive 有:
  - "处所 有 X" is `exist-91` (ARG1 the location, ARG2 the theme), or `有-03` with `:place` for the location: "周围 有 花环" is `(有-03 :ARG1 硬币 :ARG2 花环 :place (周围))`.
  - "X 有/存在 Y" for ownership or parts is `have-91` (ARG1 possessor, ARG2 possessum). "确保 A 和 B 有 区别" is `exist-91 :ARG1 (and A B) :ARG2 区别`.
- Parts of an object as the location of a description: "硬币 正面 刻有 X" is `(刻有-01 :ARG1 硬币 :ARG2 X :place (正面))`. "背面 的 中间 是 Y" is `(identity-91 :ARG1 硬币 :ARG2 Y :place (背面 :part (中间)))`.
- Numbers with classifiers or units:
  - Put them straight on the noun: `(金币 :quant 3 :unit (美元))`, `(人 :quant 17)`, `(警报 :quant 2 :unit (则))`. Do not wrap them in person.
  - Use distance-quantity, temporal-quantity and seismic-quantity only for real measures (15.5 千米, magnitude 7.2 级 as `(seismic-quantity :quant 7.2 :unit (级))`), with the Chinese unit word.
  - Write 约 N as `(约 :op1 N)`.
  - Keep demonstrative + classifier as two nodes: 这种 is `:mod (这) :unit (种)`. Likewise 该次 is `:mod (该) :unit (次)`, and 多种 is `:quant (多) :unit (种)`.
  - "X 等 28 位 议员" is `(议员 :quant 28 :example (person :name X))`.
- Relative time words become a node with `:op1`, attached by `:temporal`:
  - "X 后" is `:temporal (后 :op1 X)`.
  - "X 时" is `(时 :op1 X)`.
  - "X 期间" is `(期间 :op1 X)`.
  - "截至 date" is `(截至 :op1 date-entity)`.
  - "两年后" is `(后 :op1 (两年))`.
  - Do not resolve relative times to computed dates (次年 stays 次年).
  - Keep adverbs as `:mod`/`:temporal` nodes: 立刻, 已, 又, 就, 均, 原本, 最终, 只能, 只好, 再也, 随后, 此后, 后续, 一度, 全面, 特别.
- Discourse connectives:
  - 但/但是/还是 (adversative) is `but-91`. In the gold its children are written `:op1` (first clause) and `:op2` (the 但 clause). This includes 虽然…但 and 即使…还是.
  - 而/而是 contrast is `contrast-91` or `and-but`.
  - 并/并且/及/和 between clauses is `and`.
  - Clear temporal succession (然后, 随即, 随后, 次年, 尔后) between clauses is `consecutive`.
  - 因/由于/因为 X is `:cause X` (or `:reason`) on the main event. Do not use `consecutive` for this.
    - "Y 受 X 影响 而 封闭" is `(封闭-01 :ARG1 Y :cause (影响-01 :ARG0 X))`.
    - "因 X，A，后续 B" is `(and :op1 A :op2 B :cause X)`.
  - A clause that spells out a general statement ("情况 截然 不同 ，特别 是 …", "想 了 多种 办法 ，不但…而且…") attaches as `:example` or as an identity-91 under the general node. It is not a sister `:opN`.
  - Light causal verbs such as 致使 ("X 致使 Y") are `(have-cause-91 :ARG1 Y :ARG2 X)`.
- Named entities:
  - Put the name in `name`, one `:opN` per segmented token. A token that is a single word of the text stays ONE op: "傅崐萁", "张维倩", "徐榛蔚", "王如意", "张启楷", "柯文哲", "中横公路", "苏花公路". Never split a Chinese personal name into surname + given name.
  - Do not include generic words that are separate concepts (行为, 案, 事件).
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
    - A named person is `person` (or `individual-person`) with `:name`.
  - A chain of administrative place names written together can be one named node with all tokens: 台湾 花莲 县 is `(county :name (name :op1 "台湾" :op2 "花莲" :op3 "县"))`.
- Titles and roles:
  - "机构 + 职位 + 人名": `(person :name … :ARG1-of (have-org-role-92 :ARG2 机构 :ARG3 职位))`.
  - An unnamed official: `(法官 :ARG3-of (have-org-role-92 :ARG2 机构))`.
  - Kinship ("与 妻子 X"): put it inside the same graph on X: `:ARG1-of (have-rel-role-92 :ARG2 <spouse> :ARG4 (妻子))`.
- Pronouns are `person` with refer attributes: 我们 is `(person :refer-person 1st :refer-number plural)`, 咱…大家 is `:refer-person incl`.
- Quoted or reported speech:
  - The content is the ARG1 of the speech verb (称-02, 表示-01, 指出-01, 写道-01), inside the same graph.
  - Annotate the quoted clauses fully: negation, imperative `:mode` for 要/应 exhortations, conditionals with `have-condition-91`, causes with `have-cause-91`, and 都是 X as identity-91.
  - Don't collapse quoted clauses into noun nodes.
- Aspect choices from the gold:
  - performance: completed past events.
  - state: descriptions such as 刻有, 有, 位于, identity-91, and adjective predicates.
  - activity: ongoing 正在/正 events, and events framed by 时 (地震 发生 时, 接受 访问 时).
  - habitual: general or repeated practice and generic statements.
  - endeavor: an incomplete or interrupted attempt.
- Document-level temporal:
  - Use `(document-creation-time :before E)` for the main past event of each sentence.
  - Relate the other events of the sentence to the main event: `(Main :after Sub)` means Sub is after Main, and `(Main :before Sub)` means Sub is before Main. Use `(时-node :overlap E)` or `(期间-node :contained E)` for events placed by 时 or 期间.
  - Never use `root` as a temporal parent.
  - Don't dump events under `past-reference`. Use `present-reference :overlap` only for current states (coin designs, existing versions).
  - Every event needs a temporal parent, including subordinate ones.
- Document-level modal:
  - Write `(root :modal author)` once.
  - Give EVERY event node (main, subordinate, relative-clause, nominalized, and events inside quotes) a triple, normally `(author :full-affirmative E)`.
  - Negated events (不, 没有, 不可, polarity -) get `(author :full-negative E)`. Hedged events (难得 = rarely) get partial-negative.
  - Only events take modal triples: no persons, no dates.
  - Don't invent triples like `(X :quote Y)` in the modal group.
- Coreference: keep it minimal. The gold links only a few clear pairs (here 3 in a 10-sentence document, and none in a 13-sentence one). Don't chain a recurring entity or event through every sentence, and don't link every mention of 地震 or of a person. Link at most the clearest same-entity pairs, from the earlier mention to the later. Write each pair once, in the coref group only.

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

I checked PropBank for the verbs and searched the guidelines for the constructions. Below is the full annotation: 29 sentence graphs and one document-level graph. Several judgement calls were needed for the most complex sentences (5, 8, 19, 20, 28, 29), so treat those as the least certain.

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / 案
        :mod (s1h / 遇袭-00
            :ARG1 (s1cv / 车队
                :possessor (s1w / international-organization
                    :name (s1wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
                :ARG0-of (s1p / 提供-01
                    :ARG1 (s1yy / 援助-01
                        :ARG1 (s1f / 粮食 :mod (s1rd / 人道)))
                    :temporal (s1dang / 当时)
                    :aspect activity))
            :place (s1g / local-region
                :name (s1gn / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1e / 空袭-01
        :ARG0 (s1army / armed-organization
            :name (s1an / name :op1 "国防军")
            :mod (s1isr / country
                :name (s1in / name :op1 "以色列")))
        :ARG1 s1cv
        :instrument (s1d / 无人机)
        :quant 3
        :unit (s1ci / 次)
        :temporal (s1dt / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1ni / 晚))
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2m / 名)
            :mod (s2r / 人道)
            :mod (s2q / 全员)
            :possessor (s2c / 车队))
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :ARG1 s2c
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3root / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3w / international-organization
            :name (s3wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3w
            :ARG1 (s3xg / 行动-01
                :ARG0 s3w
                :ARG1 (s3ye / 援助-01
                    :mod (s3rd / 人道)
                    :place (s3gz / local-region
                        :name (s3gzn / name :op1 "加沙" :op2 "地带")))
                :aspect performance)
            :aspect performance)
        :temporal (s3hou / 后
            :op1 (s3f / 发生-01
                :ARG0 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3w
        :ARG1 (s3b / 饶恕-01
            :polarity -
            :ARG1 (s3act / and
                :op1 (s3zuo / 作为-01
                    :ARG1 (s3lp / 粮食)
                    :ARG2 (s3wq / 武器 :mod (s3zh / 战争))
                    :aspect performance)
                :op2 (s3jx / 袭击-01
                    :ARG1 (s3ry / 援助者 :mod (s3rd2 / 人道))
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op3 (s3bl / and
        :op1 (s3biao / 表示-01
            :ARG0 (s3lx / 领袖
                :mod (s3sj / 世界)
                :mod (s3gg / 各国))
            :ARG1 (s3jing / 震惊-01
                :ARG1 s3lx
                :aspect state)
            :aspect performance)
        :op2 (s3qian / 谴责-01
            :ARG0 s3lx
            :ARG1 (s3k / 空袭-01 :aspect performance)
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4cr / 承认-01
            :ARG0 (s4il / country
                :name (s4in / name :op1 "以色列"))
            :ARG1 (s4z / 责任 :mod (s4li / 立刻))
            :aspect performance)
        :op2 (s4dq / 道歉-01
            :ARG0 s4il
            :aspect performance))
    :ARG2 (s4jc / 坚持-01
        :ARG0 s4il
        :ARG1 (s4id / identity-91
            :ARG1 (s4kz / 空袭-01 :aspect performance)
            :ARG2 (s4yi / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4dv / 导致-01
                    :ARG0 (s4yw / 以为-01
                        :ARG0 s4il
                        :ARG1 (s4hr / 混入-01
                            :ARG0 (s4cm / 成员
                                :mod (s4wz / 武装)
                                :part-of (s4hm / armed-organization
                                    :name (s4hmn / name :op1 "哈马斯")))
                            :ARG1 (s4cx / 车队)
                            :aspect performance)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / consecutive
    :op1 (s5a / 发动-01
        :ARG0 (s5hm / armed-organization
            :name (s5hmn / name :op1 "哈马斯"))
        :ARG1 (s5ev / event
            :name (s5evn / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5dt / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5and / and
        :op1 (s5fk / 反击-01
            :ARG0 (s5is / country
                :name (s5isn / name :op1 "以色列"))
            :ARG1 s5ev
            :aspect performance)
        :op2 (s5zx / 宣战-01
            :ARG0 s5is
            :ARG1 s5hm
            :aspect performance))
    :op3 (s5e / 爆发-01
        :ARG1 (s5w / war
            :name (s5wn / name :op1 "以色列" :op2 "哈马斯" :op3 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6l / local-region
        :name (s6ln / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6f / 饥荒
        :mod (s6r / 人为)
        :mod (s6d / 大))
    :temporal (s6ci / 此后)
    :cause (s6bl / 封锁-01
        :ARG0 (s6il / country
            :name (s6iln / name :op1 "以色列"))
        :ARG1 s6l
        :aspect activity)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7d / 身亡-01
    :ARG0 (s7w / 人员
        :quant 173
        :unit (s7c / 名)
        :mod (s7g / 工作)
        :possessor (s7u / international-organization
            :name (s7un / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处" :op9 "UNRWA")
            :ARG0-of (s7p / 提供-01
                :ARG1 (s7y / 援助-01
                    :mod (s7rd / 人道主义))
                :ARG2 (s7pm / 平民
                    :mod (s7gz / local-region
                        :name (s7gzn / name :op1 "加沙")))
                :aspect activity)))
    :temporal (s7t / 截至
        :op1 (s7dt / date-entity :year 2024 :month 4 :day 2))
    :place (s7x / 行动-01 :aspect performance)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8r / 通过-01
    :ARG0 (s8j / 法官
        :ARG3-of (s8ro / have-org-role-92
            :ARG2 (s8ic / international-organization
                :name (s8icn / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8c / 参与-01
            :ARG1 (s8ld / 审理-01
                :ARG1 (s8sue / 诉-00
                    :ARG0 (s8nf / country
                        :name (s8nfn / name :op1 "南非"))
                    :ARG1 (s8cr / 犯下-01
                        :ARG0 (s8isr / country
                            :name (s8isn / name :op1 "以色列"))
                        :ARG1 (s8zz / 罪 :mod (s8zzh / 种族灭绝))
                        :aspect performance)
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :ARG1 (s8cj / 裁决-01
        :mod (s8lin / 临时)
        :ARG0 s8j
        :ARG1 (s8yq / 要求-01
            :ARG0 s8j
            :ARG1 (s8and / and
                :op1 (s8bz / 保证-01
                    :ARG0 s8isr
                    :ARG1 (s8jr / 进入-01
                        :ARG0 (s8wz / 物资 :mod (s8jy / 救援))
                        :ARG1 (s8gz / local-region
                            :name (s8gzn / name :op1 "加沙"))
                        :manner (s8zh / 阻碍-01
                            :polarity -
                            :ARG1 s8wz
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :op2 (s8bz2 / 保证-01
                    :ARG0 s8isr
                    :ARG1 (s8gx / 供应-01
                        :ARG1 (s8sd / 水电)
                        :ARG2 s8gz
                        :aspect habitual)
                    :aspect performance)
                :op3 (s8zk / 展开-01
                    :ARG0 s8isr
                    :ARG1 (s8rj / 救援-01 :mod (s8rj2 / 人道主义))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :temporal (s8tq / temporal-quantity
        :quant 3
        :unit (s8tu / 天)
        :mod (s8qian / 前
            :op1 (s8sh / 事发-01 :aspect performance)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9j / 裁决 :mod (s9lin / 临时))
    :ARG1 (s9c / contrast-91
        :ARG1 (s9id / identity-91
            :polarity -
            :ARG1 (s9gz / local-region
                :name (s9gzn / name :op1 "加沙"))
            :ARG2 (s9wj / 危机
                :ARG0-of (s9mz / 面临-01
                    :ARG1 (s9dj / 饥荒
                        :mod (s9dz / 大))
                    :aspect activity))
            :aspect state)
        :ARG2 (s9fs / 发生-01
            :ARG1 (s9dj2 / 饥荒
                :mod (s9dz2 / 大))
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 报告-01
    :ARG0 (s10o / 观察员
        :ARG3-of (s10ro / have-org-role-92
            :ARG2 (s10un / international-organization
                :name (s10unn / name :op1 "联合国"))))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10p / 人
            :quant 31
            :unit (s10m / 名)
            :part (s10c / 人
                :quant 27
                :unit (s10m2 / 名)
                :mod (s10ch / 儿童)))
        :cause (s10or / or
            :op1 (s10y / 营养-01
                :polarity -
                :ARG0 s10p
                :aspect state)
            :op2 (s10tp / 脱水-01
                :ARG0 s10p
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11root / and
    :op1 (s11i / identity-91
        :ARG1 (s11w / international-organization
            :name (s11wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11o / 组织
            :mod (s11rd / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / person
                    :name (s11pn / name :op1 "何塞" :op2 "安德烈斯")
                    :mod (s11cz / 著名))
                :aspect performance))
        :aspect state)
    :op2 (s11zl / 致力-01
        :ARG0 s11w
        :ARG1 (s11t / 提供-01
            :ARG0 s11w
            :ARG1 (s11yj / 援助-01
                :mod (s11sp / 食品))
            :ARG2 (s11and2 / and
                :op1 (s11lm / 灾民
                    :ARG1-of (s11yx / 影响-01
                        :ARG0 (s11or / or
                            :op1 (s11zr / 灾害 :mod (s11zy / 自然))
                            :op2 (s11cf / 冲突 :mod (s11wq / 武装)))
                        :aspect state))
                :op2 (s11nan / 难民))
            :aspect habitual)
        :aspect habitual))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12f / 开火-01
        :ARG0 (s12sn / 狙击手
            :possessor (s12m / armed-organization
                :name (s12mn / name :op1 "国防军")
                :mod (s12is / country
                    :name (s12in / name :op1 "以色列"))))
        :ARG1 (s12c / 汽车
            :possessor (s12w / international-organization
                :name (s12wn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12tq / temporal-quantity
            :quant 2
            :unit (s12d / 天)
            :mod (s12q / 前
                :op1 (s12sh / 事发-01 :aspect performance)))
        :aspect performance)
    :op2 (s12t / 投诉-01
        :ARG0 s12w
        :ARG2 s12is
        :aspect performance)
    :op3 (s12y / 要求-01
        :ARG0 s12w
        :ARG1 (s12b / 保障-01
            :ARG0 s12is
            :ARG1 (s12an / 安全
                :possessor (s12ry / 工作人员 :mod (s12rd / 人道))))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x / 卸下-01
    :ARG0 (s13w / international-organization
        :name (s13wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (约 :op1 100)
        :unit (s13g / 公吨)
        :purpose (s13jy / 救援-01
            :mod (s13rd / 人道主义)
            :aspect performance))
    :source (s13b / 货船
        :place (s13pt / 港口
            :mod (s13bn / 北部)
            :place (s13gz / local-region
                :name (s13gzn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13tq / temporal-quantity
        :quant 1
        :unit (s13h / 小时)
        :mod (s13q / 前
            :op1 (s13fa / 发生-01
                :ARG0 (s13k / 空袭-01 :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14h / 前往-01
    :ARG0 (s14t / 货车
        :quant 1
        :unit (s14c / 辆)
        :possessor (s14w / international-organization
            :name (s14wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14wz / 物资 :mod (s14jy / 救援))
            :aspect performance))
    :ARG1 (s14cang / 仓库
        :place (s14dai / city
            :name (s14dn / name :op1 "代尔拜莱赫"))
        :purpose (s14cu / 存放-01
            :ARG1 (s14rd / 粮食 :mod (s14jy2 / 救援))
            :aspect endeavor))
    :manner (s14hu / 护送-01
        :ARG0 (s14cd / 车队
            :part (s14qc / 汽车
                :quant 3
                :unit (s14qn / 辆)))
        :ARG1 s14t
        :aspect performance)
    :temporal (s14er / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15root / and
    :op1 (s15h / 命中-01
        :ARG0 (s15w / 无人机
            :possessor (s15mil / 军队
                :mod (s15is / country
                    :name (s15isn / name :op1 "以色列"))))
        :ARG1 (s15cc / 汽车
            :ord (s15o / ordinal-entity :value 1))
        :instrument (s15dz / 导弹
            :mod (s15xx / 小型)
            :mod (s15jz / 精确)
            :mod (s15zd / 制导))
        :temporal (s15hou / 后
            :op1 (s15and / and
                :op1 (s15xa / 卸下-01
                    :ARG0 (s15team / 车队)
                    :ARG1 (s15cl / 粮食)
                    :aspect performance)
                :op2 (s15lk / 离开-01
                    :ARG0 s15team
                    :ARG1 (s15wh / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15cy / 存活-01
        :ARG0 (s15ry / 人员)
        :aspect state)
    :op3 (s15y / 移动-01
        :ARG1 s15ry
        :goal (s15c2 / 车
            :ord (s15o2 / ordinal-entity :value 2))
        :aspect performance)
    :op4 (s15t / 逃跑-01
        :ARG0 s15ry
        :aspect performance)
    :op5 (s15hj / 呼救-01
        :ARG0 s15ry
        :ARG1 (s15sup / 上级)
        :instrument (s15wx / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16root / and
    :op1 (s16h / 命中-01
        :ARG0 (s16dz / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity :value 2))
        :temporal (s16hou / 后
            :op1 (s16xs / 行驶-01
                :ARG0 s16c
                :duration (s16tq / temporal-quantity
                    :quant 数十
                    :unit (s16mz / 秒钟))
                :aspect performance))
        :aspect performance)
    :op2 (s16pos / 位置
        :ARG1-of (s16jm / 击毁-01
            :ARG1 (s16c1 / 汽车
                :ord (s16o1 / ordinal-entity :value 1))
            :aspect performance)
        :extent (distance-quantity
            :quant (约 :op1 900)
            :unit (s16mi / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17and / and
        :op1 (s17y / 移动-01
            :ARG1 (s17s / 幸存者)
            :goal (s17c / 汽车
                :ord (s17o / ordinal-entity :value 3))
            :aspect performance)
        :op2 (s17t / 逃命-01
            :ARG0 s17s
            :aspect activity))
    :ARG2 (s17and2 / and
        :op1 (s17ex / 遭到-01
            :ARG0 s17s
            :ARG1 (s17x / 袭击-01
                :ARG0 (s17w / 无人机)
                :ARG1 (s17cy / 车队)
                :ord (s17o2 / ordinal-entity :value 3)
                :aspect performance)
            :temporal (s17hou / 后
                :op1 (s17l / 驶离-01
                    :ARG0 s17s
                    :ARG1 (s17c2 / 汽车
                        :ord (s17o3 / ordinal-entity :value 2))
                    :extent (distance-quantity
                        :quant (约 :op1 1.6)
                        :unit (s17gl / 公里))
                    :aspect performance))
            :aspect performance)
        :op2 (s17sh / 身亡-01
            :ARG0 (s17gw / 工作者
                :quant 7
                :unit (s17gu / 名)
                :mod (s17rd / 人道)
                :mod (s17qy / 全员)
                :possessor s17cy)
            :aspect performance))
    :aspect state)

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18m / 命中-01
        :ARG1 (s18c / 车
            :unit (s18u / 辆)
            :mod (s18j / 几乎)
            :mod (s18mei / 每))
        :manner (s18z / 精确)
        :aspect performance)
    :op2 (s18d / 命中-01
        :ARG1 (s18e / 车
            :ord (s18o / ordinal-entity :value 2))
        :manner (s18zj / 直接)
        :mod (s18geng / 更)
        :aspect performance)
    :op3 (s18dist / 距离
        :mod (s18zh / 整个)
        :quant 2.43
        :unit (s18gl / 公里)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19and / and
        :op1 (s19c / 称-02
            :ARG0 (s19mil / 军队
                :mod (s19is / country
                    :name (s19isn / name :op1 "以色列")))
            :ARG1 (s19f / 发现-01
                :ARG0 s19mil
                :ARG1 (s19p / 人员
                    :quant 1
                    :unit (s19ge / 名)
                    :mod (s19wz / 武装)
                    :ARG0-of (s19h / 持有-01
                        :ARG1 (s19qx / 枪械)
                        :aspect state)
                    :ARG1-of (s19mixi / 混入-01
                        :ARG1 (s19hc / 货车
                            :mod (s19gz / 该))
                        :aspect performance))
                :temporal (s19dang / 当时)
                :aspect performance)
            :aspect performance)
        :op2 (s19lk2 / 离开-01
            :ARG0 (s19cw / 车队
                :possessor (s19w / international-organization
                    :name (s19wn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 (s19wh / 仓库)
            :manner (s19lu / 路线
                :mod (s19sx / 事先))
            :aspect performance)
        :op3 (s19t / 停留-01
            :ARG0 s19p
            :ARG1 s19wh
            :aspect state)
        :aspect performance)
    :ARG2 (s19xa / 下达-01
        :ARG0 (s19bm / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19aq / 安全
                    :possessor (s19rt / 路线
                        :part-of s19cw))
                :aspect state))
        :ARG1 (s19aa / 攻击-01
            :ARG0 s19bm
            :ARG1 s19cw
            :aspect performance)
        :ARG2 (s19op / 操作员
            :mod (s19ww / 无人机))
        :aspect performance)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20w / international-organization
        :name (s20wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20b / but-91
        :ARG1 (s20y / 印有-01
            :ARG0 (s20bz / 标志
                :possessor s20w)
            :ARG1 (s20c / and
                :op1 (s20ch / 车顶
                    :part-of (s20cy / 汽车
                        :part-of? (s20cz / 车队)))
                :op2 (s20sd / 侧面
                    :part-of s20cy))
            :aspect state)
        :ARG2 (s20xd / 袭击-01
            :ARG0 (s20ms / 军队
                :mod (s20is / country
                    :name (s20isn / name :op1 "以色列")))
            :ARG1 (s20cl / 车队)
            :place (s20zz / 地带
                :ARG1-of (s20kz / 控制-01
                    :ARG0 s20ms
                    :aspect state)
                :mod (s20dz / 去)
                :mod (s20cf / 冲突))
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / organization
            :name (s21on / name :op1 "啤令猫"))
        :ARG1 (s21im / 影像)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21and / and
            :op1 (s21h / have-91
                :ARG1 (s21k / 空袭-01
                    :ord (s21ord1 / ordinal-entity :value 0)
                    :mod (s21dz / 这次)
                    :aspect performance)
                :ARG2 (s21tz / 特征
                    :mod (s21zh / 精准)
                    :mod (s21yc / 以色列))
                :aspect state)
            :op2 (s21id1 / identity-91
                :ARG1 (s21pc1 / 坐标
                    :possessor (s21k1 / 空袭-01
                        :ord (s21o4 / ordinal-entity :value 1)
                        :aspect performance))
                :ARG2 (s21c1 / 坐标
                    :mod (s21n1 / 北纬 :quant 31.4118 :unit (度))
                    :mod (s21e1 / 东经 :quant 34.3231 :unit (度)))
                :aspect state)
            :op3 (s21id2 / identity-91
                :ARG1 (s21pc2 / 坐标
                    :possessor (s21k2 / 空袭-01
                        :ord (s21o5 / ordinal-entity :value 2)
                        :aspect performance))
                :ARG2 (s21c2 / 坐标
                    :mod (s21n2 / 北纬 :quant 31.4168 :unit (度))
                    :mod (s21e2 / 东经 :quant 34.3290 :unit (度)))
                :aspect state)
            :op4 (s21id3 / identity-91
                :ARG1 (s21pc3 / 坐标
                    :possessor (s21k3 / 空袭-01
                        :ord (s21o6 / ordinal-entity :value 3)
                        :aspect performance))
                :ARG2 (s21c3 / 坐标
                    :mod (s21n3 / 北纬 :quant 31.4005 :unit (度))
                    :mod (s21e3 / 东经 :quant 34.3115 :unit (度)))
                :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-01
        :ARG0 (s22p / 位置
            :part-of (s22k / 空袭
                :ord (s22o / ordinal-entity :value 2)))
        :ARG1 (s22d / distance-quantity :quant 800 :unit (米))
        :aspect state)
    :op2 (s22y / 相隔-01
        :ARG0 (s22r / 位置
            :part-of (s22k2 / 空袭
                :ord (s22o2 / ordinal-entity :value 3)))
        :ARG1 (s22d2 / distance-quantity :quant 1.6 :unit (公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 指定-01
        :ARG0 (s23il / country
            :name (s23in / name :op1 "以色列"))
        :ARG1 (s23dl / 道路
            :quant 2
            :unit (s23u / 处))
        :ARG2 (s23rd / 道路
            :mod (s23hz / 人道主义)
            :mod (s23yy / 援助)
            :mod (s23kr / 可用))
        :aspect performance)
    :op2 (s23hp / have-place-91
        :ARG1 (s23dd / 地点
            :ord (s23o7 / ordinal-entity :value 3)
            :mod (s23yz / 遇袭))
        :ARG2 (s23side / 旁边
            :part-of (s23gl / 公路
                :mod (s23zh / 这)
                :unit (s23tt / 条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24rc / organization
            :name (s24rcn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24rd / 人道)
            :possessor (s24wz / international-organization
                :name (s24wzn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :ARG2 (s24h / 医院
            :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨")
            :place (s24dl / city
                :name (s24dn / name :op1 "代尔拜莱赫")))
        :purpose (s24jz / 抢救-01
            :ARG0 s24h
            :ARG1 s24w
            :aspect performance)
        :aspect performance)
    :ARG2 (s24and / and
        :op1 (s24bz / 不治-01
            :ARG0 s24w
            :mod (s24zj / 最终)
            :aspect performance)
        :op2 (s24sy / 身亡-01
            :ARG0 s24w
            :aspect performance))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25b / 遗体)
    :ARG2 (s25h / 医院
        :place (s25pl / local-region
            :name (s25pn / name :op1 "加沙" :op2 "南部")))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运回-01
        :ARG1 (s26t / 遗体
            :quant 6
            :unit (s26u / 名)
            :mod (s26wq / 外籍)
            :mod (s26gz / 工作))
        :path (s26e / country
            :name (s26en / name :op1 "埃及"))
        :ARG2 (s26o / 原居国)
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26z / 葬-00
        :ARG1 (s26w / 雇员
            :mod (s26pa / country
                :name (s26pn / name :op1 "巴勒斯坦")))
        :place (s26g / local-region
            :name (s26gn / name :op1 "加沙" :op2 "地带"))
        :aspect performance)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27r / 遇难-00
    :ARG1 (s27p / 人
        :quant 7
        :unit (s27u / 名)
        :part (s27a / person
            :quant 1
            :mod (s27an / country
                :name (s27ann / name :op1 "巴勒斯坦"))
            :place (s27ci / city
                :name (s27cn / name :op1 "拉法")))
        :part (s27b / person
            :quant 1
            :mod (s27bn / country
                :name (s27bnn / name :op1 "波兰")))
        :part (s27c / person
            :quant 1
            :mod (s27cn2 / country
                :name (s27cnn / name :op1 "澳大利亚")))
        :part (s27d / person
            :quant 1
            :mod (s27dn / country
                :name (s27dnn / name :op1 "美国"))
            :mod (s27dn2 / country
                :name (s27dnn2 / name :op1 "加拿大")))
        :part (s27e / person
            :quant 1
            :mod (s27en / country
                :name (s27enn / name :op1 "英国")))
        :part (s27f / person
            :quant 2
            :mod (s27fn / country
                :name (s27fnn / name :op1 "英国"))
            :ARG0-of (s27g / 服役-01
                :place (s27h / military
                    :name (s27hn / name :op1 "皇家" :op2 "海军陆战队"))
                :aspect performance)))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28c / contrast-91
    :ARG1 (s28y / 要求-01
        :ARG0 (s28j / 家属
            :possessor (s28jp / person
                :mod (s28rd / 人道)
                :mod (s28aus / country
                    :name (s28ausn / name :op1 "澳大利亚"))))
        :ARG1 (s28dc / 调查-01
            :ARG1 (s28tj / 涉及-00
                :ARG0 (s28ev / 事件)
                :ARG1 (s28zz / 罪行 :mod (s28zh / 战争))
                :polarity umr-unknown
                :aspect state)
            :aspect performance)
        :aspect performance)
    :ARG2 (s28and / and
        :op1 (s28f / 拒绝-01
            :ARG0 (s28m / 家属
                :possessor (s28mp / person
                    :mod (s28rd2 / 人道)
                    :mod (s28us / country
                        :name (s28usn / name :op1 "美国"))
                    :mod (s28ca / country
                        :name (s28can / name :op1 "加拿大"))))
            :ARG1 (s28ac / 接受-01
                :ARG0 s28m
                :ARG1 (s28dx / 道歉-01
                    :ARG0 (s28il / country
                        :name (s28iln / name :op1 "以色列")))
                :aspect performance)
            :aspect performance)
        :op2 (s28y2 / 要求-01
            :ARG0 s28m
            :ARG1 (s28and2 / and
                :op1 (s28k / 展开-01
                    :ARG0 s28m
                    :ARG1 (s28dc2 / 调查-01
                        :mod (s28dl / 独立)
                        :aspect performance)
                    :aspect performance)
                :op2 (s28tg / 停止-01
                    :ARG0 (s28usg / country
                        :name (s28usgn / name :op1 "美国"))
                    :ARG1 (s28tg2 / 提供-01
                        :ARG0 s28usg
                        :ARG1 (s28wp / 武器)
                        :ARG2 s28il
                        :aspect activity)
                    :aspect performance))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29b / but-91
    :ARG1 (s29j / 计划-01
        :ARG0 (s29w / international-organization
            :name (s29wn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29x / 协调-01
            :ARG0 s29w
            :ARG1 (s29g / 供应-01
                :ARG0 s29w
                :ARG1 (s29fl / 粮食
                    :quant 340
                    :unit (s29gu / 公吨))
                :ARG2 (s29pp / 平民
                    :mod (s29gz / local-region
                        :name (s29gzn / name :op1 "加沙")))
                :aspect endeavor)
            :aspect endeavor)
        :aspect performance)
    :ARG2 (s29z / 折返-01
        :ARG0 (s29s / 船队
            :ARG0-of (s29y / 运送-01
                :ARG1 (s29rf / 粮食 :mod (s29jy / 救援))
                :ARG2 (s29gaz / local-region
                    :name (s29gan / name :op1 "加沙"))
                :aspect performance)
            :ARG0-of (s29yz / 运载-01
                :ARG1 (s29lf / 粮食
                    :quant (约 :op1 240)
                    :unit (s29lu / 公吨))
                :aspect performance))
        :ARG1 (s29cy / country
            :name (s29cyn / name :op1 "塞浦路斯"))
        :temporal (s29dt / date-entity :month 4 :day 3)
        :aspect performance)
    :temporal (s29hou / 后
        :op1 (s29sh / 暂停-01
            :ARG0 s29w
            :ARG1 (s29xg / 行动-01
                :ARG0 s29w
                :mod (s29rd2 / 人道主义)
                :place (s29gz2 / local-region
                    :name (s29gzn2 / name :op1 "加沙"))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1dt)
               (s1dt :contained s1h)
               (s1dt :contained s1e)
               (s1e :overlap s1p)
               (s1p :contained s1yy)
               (present-reference :overlap s1i)
               (document-creation-time :before s2d)
               (s2a :after s2d)
               (document-creation-time :before s2h)
               (document-creation-time :before s3a)
               (s3f :after s3a)
               (s3a :overlap s3p)
               (s3p :contained s3xg)
               (s3p :contained s3ye)
               (s3a :overlap s3z)
               (s3z :contained s3b)
               (s3z :contained s3zuo)
               (s3z :contained s3jx)
               (s3a :overlap s3biao)
               (s3biao :contained s3jing)
               (s3a :overlap s3qian)
               (s3f :contained s3k)
               (document-creation-time :before s4cr)
               (s4cr :overlap s4dq)
               (document-creation-time :before s4jc)
               (s4jc :contained s4id)
               (s4id :contained s4kz)
               (document-creation-time :before s4dv)
               (s4yw :after s4dv)
               (s4dv :contained s4hr)
               (document-creation-time :before s5a)
               (s5a :after s5fk)
               (s5a :after s5zx)
               (s5a :after s5e)
               (s5dt :contained s5a)
               (document-creation-time :before s6m)
               (s6bl :after s6m)
               (s6m :contained s6ci)
               (document-creation-time :before s7d)
               (s7d :contained s7x)
               (s7d :contained s7p)
               (s7p :contained s7y)
               (document-creation-time :before s8sh)
               (s8sh :after s8r)
               (s8r :contained s8c)
               (s8c :contained s8ld)
               (s8ld :contained s8sue)
               (s8sue :contained s8cr)
               (s8r :contained s8cj)
               (s8cj :contained s8yq)
               (s8yq :contained s8bz)
               (s8yq :contained s8bz2)
               (s8yq :contained s8zk)
               (s8bz :contained s8jr)
               (s8jr :contained s8zh)
               (s8bz2 :contained s8gx)
               (document-creation-time :before s9w)
               (s9w :contained s9id)
               (s9id :contained s9mz)
               (s9id :contained s9fs)
               (document-creation-time :before s10b)
               (s10d :after s10b)
               (s10b :contained s10y)
               (s10b :contained s10tp)
               (present-reference :overlap s11i)
               (document-creation-time :before s11c)
               (present-reference :overlap s11zl)
               (s11zl :contained s11t)
               (s11t :contained s11yj)
               (s11yj :contained s11yx)
               (document-creation-time :before s12f)
               (s12sh :after s12f)
               (s12f :overlap s12t)
               (s12f :overlap s12y)
               (s12y :contained s12b)
               (document-creation-time :before s13x)
               (s13x :after s13k)
               (s13k :contained s13fa)
               (s13tq :contained s13k)
               (document-creation-time :before s14h)
               (s14h :contained s14y)
               (s14h :contained s14hu)
               (s14hu :contained s14cu)
               (s14er :contained s14h)
               (document-creation-time :before s15h)
               (s15h :contained s15xa)
               (s15h :contained s15lk)
               (s15h :after s15cy)
               (s15cy :contained s15y)
               (s15y :contained s15t)
               (s15t :contained s15hj)
               (document-creation-time :before s16h)
               (s16h :contained s16xs)
               (s16pos :contained s16jm)
               (document-creation-time :before s17b)
               (s17x :contained s17l)
               (s17t :contained s17ex)
               (s17ex :contained s17sh)
               (document-creation-time :before s18m)
               (s18m :contained s18d)
               (document-creation-time :before s19c)
               (s19c :contained s19f)
               (s19f :contained s19mixi)
               (s19c :contained s19lk2)
               (s19lk2 :contained s19t)
               (s19dang :contained s19f)
               (s19b :contained s19xa)
               (s19xa :contained s19aa)
               (document-creation-time :before s20z)
               (s20z :contained s20y)
               (s20b :contained s20xd)
               (s20xd :contained s20kz)
               (document-creation-time :before s21f)
               (s21f :overlap s21b)
               (s21b :contained s21h)
               (s21b :contained s21id1)
               (s21id1 :contained s21id2)
               (s21id2 :contained s21id3)
               (s21k :contained s21h)
               (s21k1 :contained s21id1)
               (document-creation-time :before s22x)
               (s22x :overlap s22y)
               (document-creation-time :before s23b)
               (s23b :contained s23hp)
               (document-creation-time :before s24m)
               (s24m :contained s24jz)
               (s24m :after s24and)
               (s24and :contained s24bz)
               (document-creation-time :before s25y)
               (document-creation-time :before s26y)
               (s26y :contained s26z)
               (s26d :contained s26y)
               (document-creation-time :before s27r)
               (s27r :contained s27g)
               (document-creation-time :before s28y)
               (s28y :contained s28dc)
               (s28c :contained s28f)
               (s28f :contained s28ac)
               (s28y2 :contained s28k)
               (s28k :contained s28tg)
               (document-creation-time :before s29j)
               (s29j :contained s29x)
               (s29x :contained s29g)
               (s29b :contained s29z)
               (s29dt :contained s29z)
               (s29sh :after s29xg))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1h)
            (author :full-affirmative s1p)
            (author :full-affirmative s1yy)
            (author :full-affirmative s1e)
            (author :full-affirmative s2h)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3a)
            (author :full-affirmative s3p)
            (author :full-affirmative s3xg)
            (author :full-affirmative s3ye)
            (author :full-affirmative s3f)
            (author :full-affirmative s3z)
            (author :full-negative s3b)
            (author :full-affirmative s3zuo)
            (author :full-affirmative s3jx)
            (author :full-affirmative s3biao)
            (author :full-affirmative s3jing)
            (author :full-affirmative s3qian)
            (author :full-affirmative s3k)
            (author :full-affirmative s4cr)
            (author :full-affirmative s4dq)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4id)
            (author :full-affirmative s4kz)
            (author :full-affirmative s4dv)
            (author :full-affirmative s4yw)
            (author :full-affirmative s4hr)
            (author :full-affirmative s5a)
            (author :full-affirmative s5fk)
            (author :full-affirmative s5zx)
            (author :full-affirmative s5e)
            (author :full-affirmative s6m)
            (author :full-affirmative s6bl)
            (author :full-affirmative s7d)
            (author :full-affirmative s7p)
            (author :full-affirmative s7y)
            (author :full-affirmative s7x)
            (author :full-affirmative s8r)
            (author :full-affirmative s8c)
            (author :full-affirmative s8ld)
            (author :full-affirmative s8sue)
            (author :full-affirmative s8cr)
            (author :full-affirmative s8cj)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8bz)
            (author :full-affirmative s8bz2)
            (author :full-affirmative s8jr)
            (author :full-negative s8zh)
            (author :full-affirmative s8gx)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8sh)
            (author :full-negative s9id)
            (author :full-affirmative s9fs)
            (author :full-affirmative s9mz)
            (author :full-affirmative s9w)
            (author :full-affirmative s10b)
            (author :full-affirmative s10d)
            (author :full-negative s10y)
            (author :full-affirmative s10tp)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11zl)
            (author :full-affirmative s11t)
            (author :full-affirmative s11yj)
            (author :full-affirmative s11yx)
            (author :full-affirmative s12f)
            (author :full-affirmative s12sh)
            (author :full-affirmative s12t)
            (author :full-affirmative s12y)
            (author :full-affirmative s12b)
            (author :full-affirmative s13x)
            (author :full-affirmative s13jy)
            (author :full-affirmative s13fa)
            (author :full-affirmative s13k)
            (author :full-affirmative s14h)
            (author :full-affirmative s14y)
            (author :full-affirmative s14cu)
            (author :full-affirmative s14hu)
            (author :full-affirmative s15h)
            (author :full-affirmative s15xa)
            (author :full-affirmative s15lk)
            (author :full-affirmative s15cy)
            (author :full-affirmative s15y)
            (author :full-affirmative s15t)
            (author :full-affirmative s15hj)
            (author :full-affirmative s16h)
            (author :full-affirmative s16xs)
            (author :full-affirmative s16jm)
            (author :full-affirmative s16pos)
            (author :full-affirmative s17b)
            (author :full-affirmative s17y)
            (author :full-affirmative s17t)
            (author :full-affirmative s17ex)
            (author :full-affirmative s17x)
            (author :full-affirmative s17l)
            (author :full-affirmative s17sh)
            (author :full-affirmative s18m)
            (author :full-affirmative s18d)
            (author :full-affirmative s19c)
            (author :full-affirmative s19f)
            (author :full-affirmative s19mixi)
            (author :full-affirmative s19lk2)
            (author :full-affirmative s19t)
            (author :full-affirmative s19xa)
            (author :full-affirmative s19aa)
            (author :full-affirmative s20z)
            (author :full-affirmative s20y)
            (author :full-affirmative s20b)
            (author :full-affirmative s20xd)
            (author :full-affirmative s20kz)
            (author :full-affirmative s21f)
            (author :full-affirmative s21b)
            (author :full-affirmative s21h)
            (author :full-affirmative s21k)
            (author :full-affirmative s21id1)
            (author :full-affirmative s21id2)
            (author :full-affirmative s21id3)
            (author :full-affirmative s22x)
            (author :full-affirmative s22y)
            (author :full-affirmative s23b)
            (author :full-affirmative s23hp)
            (author :full-affirmative s24b)
            (author :full-affirmative s24m)
            (author :full-affirmative s24jz)
            (author :full-affirmative s24bz)
            (author :full-affirmative s24sy)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26z)
            (author :full-affirmative s26d)
            (author :full-affirmative s27r)
            (author :full-affirmative s27g)
            (author :full-affirmative s28y)
            (author :full-affirmative s28dc)
            (author :unspecified s28tj)
            (author :full-affirmative s28f)
            (author :full-affirmative s28ac)
            (author :full-affirmative s28dx)
            (author :full-affirmative s28y2)
            (author :full-affirmative s28k)
            (author :full-affirmative s28tg)
            (author :full-affirmative s29j)
            (author :full-affirmative s29x)
            (author :full-affirmative s29g)
            (author :full-affirmative s29z)
            (author :full-affirmative s29y)
            (author :full-affirmative s29yz)
            (author :full-negative s29sh)
            (author :full-affirmative s29xg))
    :coref ((s1e :same-event s2a)
            (s1e :same-event s3k)
            (s1e :same-event s4kz)
            (s1e :same-event s13k)
            (s1e :same-event s21k)
            (s1w :same-entity s3w)
            (s3w :same-entity s11w)
            (s11w :same-entity s12w)
            (s12w :same-entity s13w)
            (s13w :same-entity s29w)
            (s1cv :same-entity s2c)
            (s2c :same-entity s4cx)
            (s2w :same-entity s17gw)
            (s17gw :same-entity s24w)
            (s1army :same-entity s12m)
            (s4il :same-entity s5is)
            (s3p :same-event s29sh)
            (s13x :same-event s29xg))
    )

### The annotator's annotation, run 2

I ran the PropBank lookups and guideline checks, but the annotation below is a best-effort draft. Several constructions (quoted content, nested relative clauses, and some verbs not in PropBank such as 遇袭, 供应, 葬, 存活) are simplified or use -00 senses I could not verify. Treat it as a draft to review, not a gold-quality annotation.

# ::snt 1
# sentence level graph:
(s1r / 指-01
    :ARG1 (s1e / event
        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房" :op4 "车队" :op5 "加沙" :op6 "遇袭"))
    :ARG2 (s1a / 空袭-01
        :ARG0 (s1g / armed-organization
            :name (s1n2 / name :op1 "国防军")
            :part-of (s1c / country :name (s1n3 / name :op1 "以色列")))
        :ARG1 (s1v / 车队
            :part-of (s1o / international-organization
                :name (s1n4 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :instrument (s1u / 无人机)
        :frequency (s1f / 次 :quant 3)
        :mod (s1j / 连续)
        :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod 晚)
        :temporal (s1t / 提供-01
            :ARG0 s1v
            :ARG1 (s1h / 援助-01
                :ARG0 s1v
                :ARG1 (s1x / 粮食 :mod (s1y / 人道))
                :aspect activity)
            :place (s1pl / city :name (s1pn / name :op1 "代尔拜莱赫"))
            :aspect activity)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(have-cause-91
    :ARG1 (s2d / 身亡-01
        :ARG0 (s2w / 工作者 :quant 7
            :mod (s2m / 人道)
            :part-of (s2v / 车队))
        :mod (全员)
        :aspect performance)
    :ARG2 (s2x / 袭击-01
        :mod (这)
        :unit (场)
        :ARG1 s2v
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(and
    :op1 (s3s / 宣布-01
        :ARG0 (s3o / international-organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3a / 行动-01
                :ARG0 s3o
                :ARG1 (s3r / 援助-01
                    :ARG0 s3o
                    :mod (s3q / 人道)
                    :place (s3j / local-region :name (s3jn / name :op1 "加沙" :op2 "地带"))
                    :aspect activity)
                :aspect activity)
            :aspect performance)
        :temporal (后 :op1 (s3f / 发生-01
            :ARG0 (s3e / 事件)
            :aspect performance))
        :aspect performance)
    :op2 (s3i / 指出-01
        :ARG0 s3o
        :ARG1 (s3m / have-mod-91
            :ARG1 (s3h / 行为
                :mod (s3q1 / 作为-00
                    :ARG1 (s3g1 / 粮食)
                    :ARG2 (s3k1 / 武器 :mod (战争))
                    :aspect activity)
                :mod (s3q2 / 袭击-01
                    :ARG1 (s3q3 / 援助者 :mod 人道)
                    :aspect activity))
            :ARG2 (s3g / 饶恕-00
                :polarity -
                :aspect state)
            :aspect state)
        :aspect performance)
    :op3 (s3t / 表示-01
        :ARG0 (s3w / 领袖 :mod (各国) :mod (世界))
        :ARG1 (and
            :op1 (s3k / 震惊-00
                :ARG1 s3w
                :aspect state)
            :op2 (s3l / 谴责-01
                :ARG0 s3w
                :ARG1 (s3x / 空袭-01 :aspect performance)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(but-91
    :ARG1 (and
        :op1 (s4c / 承认-01
            :ARG0 (s4k / country :name (s4kn / name :op1 "以色列"))
            :ARG1 (s4z / 责任)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4k
            :aspect performance))
    :ARG2 (s4e / 坚持-01
        :ARG0 s4k
        :ARG1 (s4g / identity-91
            :ARG1 (s4a / 空袭-01
                :mod (s4b / 这次)
                :aspect performance)
            :ARG2 (s4i / 意外
                :mod (不幸)
                :ARG1-of (s4j / 导致-01
                    :ARG0 (s4p / 以为-01
                        :ARG0 s4k
                        :ARG1 (s4q / 混入-01
                            :ARG0 (s4r / 成员 :mod (哈马斯武装))
                            :ARG1 (s4t / 车队)
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)))
        :aspect performance))

# ::snt 5
# sentence level graph:
(and
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5e / event
            :name (s5en / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5r / 反击-01
        :ARG0 (s5il / country :name (s5iln / name :op1 "以色列"))
        :ARG1 s5f
        :mod (随即)
        :aspect performance)
    :op3 (s5y / 宣战-01
        :ARG0 s5il
        :ARG1 s5h
        :aspect performance)
    :op4 (s5j / 爆发-01
        :ARG1 (s5w / 战争
            :ARG0 s5il
            :ARG1 s5h)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6f / 面临-01
    :ARG0 (s6k / local-region :name (s6kn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6g / 饥荒 :mod (人为) :mod 大)
    :cause (s6c / 进行-01
        :ARG0 (s6i / country :name (s6in / name :op1 "以色列"))
        :ARG1 (s6j / 封锁-01
            :ARG0 s6i
            :ARG1 s6k
            :mod (等)
            :aspect performance)
        :aspect performance)
    :temporal (此后)
    :mod (正)
    :aspect activity)

# ::snt 7
# sentence level graph:
(身亡-01
    :ARG0 (s7w / 工作人员 :quant 173
        :part-of (s7u / international-organization
            :name (s7un / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG0-of (s7p / 提供-01
                :ARG1 (s7x / 援助-01 :mod (人道主义) :aspect activity)
                :ARG2 (s7pl / 平民 :mod 加沙)
                :aspect performance)))
    :mod (已)
    :place (s7a / 行动-01 :aspect performance)
    :temporal (至 :op1 (s7dd / date-entity :year 2024 :month 4 :day 2))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8t / 通过-01
    :ARG0 (s8j / 法官
        :ARG3-of (s8h / have-org-role-92
            :ARG2 (s8o / international-organization
                :name (s8on / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8k / 审理-01
            :ARG1 (s8l / 诉-01
                :ARG0 (s8m / country :name (s8mn / name :op1 "南非"))
                :ARG1 (s8n / country :name (s8nn / name :op1 "以色列"))
                :topic (s8p / 犯下-01
                    :ARG0 s8n
                    :ARG1 (s8q / 罪 :mod (种族灭绝))
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :ARG1 (s8r / 裁决-01
        :mod (临时)
        :ARG1 (and
            :op1 (s8s / 要求-01
                :ARG0 s8j
                :ARG1 (s8u / 保证-01
                    :ARG0 s8n
                    :ARG1 (s8v / 进入-01
                        :ARG0 (s8w / 物资 :mod 救援)
                        :ARG1 (s8x / local-region :name (s8xn / name :op1 "加沙"))
                        :manner (s8y / 阻碍-01
                            :polarity -
                            :ARG1 s8w
                            :aspect state)
                        :aspect performance)
                    :aspect performance)
                :aspect performance)
            :op2 (s8z / 保证-01
                :ARG0 s8n
                :ARG1 (s8zz / 供应-00
                    :ARG1 (s8zy / 水电 :mod (基本 生活所需))
                    :aspect activity)
                :aspect performance)
            :op3 (s8aa / 展开-01
                :ARG0 s8n
                :ARG1 (s8ab / 救援-01
                    :ARG0 s8n
                    :mod (人道主义)
                    :aspect activity)
                :aspect performance))
        :aspect performance)
    :temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (s8ev / 事发-01 :aspect performance)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(写道-01
    :ARG0 (s9j / 裁决-01 :mod (临时) :aspect performance)
    :ARG1 (contrast-91
        :ARG1 (s9f / 面临-01
            :polarity -
            :ARG0 (s9g / local-region :name (s9gn / name :op1 "加沙"))
            :ARG1 (s9h / 危机 :mod (s9i / 饥荒 :mod 大))
            :aspect activity)
        :ARG2 (s9k / 发生-01
            :ARG0 (s9l / 饥荒 :mod 大)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(报告-01
    :ARG0 (s10o / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10u / international-organization :name (s10un / name :op1 "联合国"))))
    :ARG1 (and
        :op1 (s10d / 死亡-01
            :ARG1 (s10p / 人 :quant 31)
            :place (s10g / local-region :name (s10gn / name :op1 "加沙"))
            :cause (or
                :op1 (s10x / 营养不良-00)
                :op2 (s10y / 脱水-01 :ARG0 s10p :aspect performance))
            :mod (已经)
            :aspect performance)
        :op2 (identity-91
            :ARG1 (s10q / 人 :quant 27 :part-of s10p)
            :ARG2 (s10c / 儿童)))
    :aspect performance)

# ::snt 11
# sentence level graph:
(and
    :op1 (identity-91
        :ARG1 (s11o / international-organization :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11t / 组织
            :mod (s11hm / 人道主义)
            :ARG1-of (s11c / 创办-01
                :ARG0 (s11p / person
                    :name (s11pn / name :op1 "何塞" :op2 "安德烈斯")
                    :mod (著名)
                    :mod (厨师 和 餐馆 老板))
                :ARG1 s11o
                :aspect performance)))
    :op2 (s11g / 致力-01
        :ARG0 s11o
        :ARG1 (s11h / 提供-01
            :ARG0 s11o
            :ARG1 (s11f / 食品 :mod (s11j / 援助-01 :aspect habitual))
            :ARG2 (and
                :op1 (s11x / 灾民
                    :ARG1-of (s11y / 影响-01
                        :ARG0 (or :op1 (s11z / 自然灾害) :op2 (s11zz / 武装冲突))
                        :aspect state))
                :op2 (s11xx / 难民))
            :aspect habitual)
        :aspect activity))

# ::snt 12
# sentence level graph:
(and
    :op1 (s12f / 开火-01
        :ARG0 (s12k / 狙击手
            :part-of (s12i / armed-organization
                :name (s12in / name :op1 "国防军")
                :part-of (s12c / country :name (s12cn / name :op1 "以色列"))))
        :ARG1 (s12t / 汽车
            :part-of (s12o / international-organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (temporal-quantity :quant 2 :unit (天) :mod (前 :op1 (s12e / 事发-01 :aspect performance)))
        :mod (曾)
        :aspect performance)
    :op2 (s12v / 投诉-01
        :ARG0 s12o
        :ARG2 s12c
        :mod (立刻)
        :aspect performance)
    :op3 (s12w / 要求-02
        :ARG0 s12o
        :ARG1 (s12x / 保证-01
            :ARG0 s12c
            :ARG1 (安全 :domain (s12y / 工作人员 :mod (人道)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(卸下-01
    :ARG0 (s13o / international-organization
        :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13f / 粮食
        :quant (约 :op1 100)
        :unit (公吨)
        :purpose (s13r / 救援-01 :mod (人道主义) :aspect activity))
    :source (s13q / 货船
        :place (s13p / 港口
            :mod (北部)
            :part-of (s13g / local-region :name (s13gn / name :op1 "加沙" :op2 "地带"))))
    :temporal (temporal-quantity :quant 1 :unit (小时)
        :mod (前 :op1 (s13h / 发生-01
            :ARG0 (s13a / 空袭-01 :aspect performance)
            :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(前往-01
    :ARG0 (s14t / 货车 :quant 1 :unit (辆)
        :part-of (s14org / 组织)
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资 :mod (救援))
            :aspect performance))
    :ARG1 (s14wh / 仓库
        :ARG1-of (have-place-91
            :ARG2 (s14cy / city :name (s14cyn / name :op1 "代尔拜莱赫"))
            :aspect state)
        :purpose (s14c / 存放-01
            :ARG1 (s14cg / 粮食 :mod (救援))
            :aspect performance))
    :manner (s14sh / 护送-01
        :ARG0 (s14cl / 车队 :part (汽车 :quant 3 :unit (辆)))
        :ARG1 s14t
        :aspect performance)
    :temporal (尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(and
    :op1 (s15h / 命中-01
        :ARG0 (s15d / 无人机
            :part-of (s15m / military
                :part-of (s15cn / country :name (s15cnn / name :op1 "以色列"))))
        :instrument (s15p / 导弹 :mod (小型) :mod (精确) :mod (制导))
        :ARG1 (s15c / 汽车 :ord 1)
        :mod (首先)
        :temporal (后 :op1 (and
            :op1 (s15x / 卸下-01 :ARG0 (s15t / 车队) :ARG1 (s15g / 粮食) :aspect performance)
            :op2 (s15l / 离开-01 :ARG0 s15t :ARG1 (s15wh / 仓库) :aspect performance)))
        :aspect performance)
    :op2 (s15mv / 移动-00
        :ARG0 (s15r / 人员 :ARG1-of (s15sv / 存活-00 :aspect performance))
        :goal (s15c2 / 车 :ord 2)
        :aspect performance)
    :op3 (s15ff / 逃跑-00
        :ARG0 s15r
        :aspect performance)
    :op4 (s15hu / 呼救-01
        :ARG0 s15r
        :ARG1 (s15sh / 上级)
        :instrument (s15wr / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(and
    :op1 (s16h / 命中-01
        :ARG0 (s16m / 导弹)
        :ARG1 (s16c / 车 :ord 2)
        :mod (也)
        :temporal (后 :op1 (s16d / 行驶-01
            :ARG0 s16c
            :duration (temporal-quantity :quant (数十) :unit (秒钟))
            :aspect performance))
        :aspect performance)
    :op2 (s16r / 相隔-01
        :ARG0 (s16p / 位置 :ARG1-of (s16j / 击毁-01 :ARG1 (s16q / 汽车 :ord 1) :aspect performance))
        :ARG1 (distance-quantity :quant (约 :op1 900) :unit (米))
        :mod (仅)
        :aspect state))

# ::snt 17
# sentence level graph:
(and
    :op1 (but-91
        :ARG1 (and
            :op1 (s17m / 移动-00
                :ARG0 (s17s / 幸存者)
                :goal (s17c / 汽车 :ord 3)
                :aspect performance)
            :op2 (s17n / 逃命-01
                :ARG0 s17s
                :aspect endeavor))
        :ARG2 (s17x / 遭到-01
            :ARG0 s17s
            :ARG1 (s17a / 袭击-01
                :ARG0 (s17u / 无人机)
                :ord (次 :quant 3)
                :ARG1 s17c
                :temporal (后 :op1 (s17d / 驶离-01
                    :ARG0 s17s
                    :ARG1 (s17e / 车 :ord 2)
                    :ARG2 (s17l / 地点 :ARG1-of (s17f / 袭击-01 :ARG1 s17e :aspect performance))
                    :extent (distance-quantity :quant (约 :op1 1.6) :unit (公里))
                    :aspect performance))
                :aspect performance)
            :aspect performance))
    :op2 (s17z / 身亡-01
        :ARG0 (s17w / 工作者 :quant 7 :mod (人道) :part-of (s17v / 车队))
        :mod (全员)
        :aspect performance))

# ::snt 18
# sentence level graph:
(and
    :op1 (have-mod-91
        :ARG1 (s18d / 距离 :mod (整个) :ARG1-of (s18e / 逃离-01 :ARG0 (s18f / 车队) :aspect performance))
        :ARG2 (distance-quantity :quant 2.43 :unit (公里)))
    :op2 (s18m / 命中-01
        :ARG1 (s18c / 车 :mod (每) :unit (辆))
        :mod (几乎)
        :mod (精确)
        :temporal (中 :op1 s18e)
        :aspect performance)
    :op3 (s18h / 命中-01
        :ARG1 (s18t / 车 :ord 2)
        :mod (更)
        :mod (直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(contrast-91
    :ARG1 (称-02
        :ARG0 (s19i / 情报
            :ARG1-of (得到-01
                :ARG0 (s19m / military :part-of (s19c / country :name (s19cn / name :op1 "以色列")))
                :aspect performance))
        :ARG1 (发现-01
            :ARG0 s19m
            :ARG1 (s19x / 混入-01
                :ARG0 (s19p / 人员
                    :quant 1
                    :mod (武装)
                    :ARG0-of (s19ho / 持有-01 :ARG1 (枪械 :aspect state)))
                :ARG1 (s19q / 货车 :mod (该))
                :aspect performance)
            :temporal (当时)
            :aspect performance)
        :aspect performance)
    :ARG2 (but-91
        :ARG1 (离开-01
            :ARG0 (s19t / 车队 :part-of (s19o / 组织))
            :ARG1 (s19wh / 仓库)
            :manner (按照-01
                :ARG1 (s19rt / 路线
                    :ARG1-of (批准-01 :ARG0 s19m :temporal (事先) :aspect performance)))
            :aspect performance)
        :ARG2 (下达-01
            :ARG0 (s19dep / 部门
                :ARG0-of (s19f / 负责-01
                    :ARG1 (s19g / 确保-01
                        :ARG0 s19dep
                        :ARG1 (s19h / 安全 :domain (路线 :mod (交通)))
                        :aspect activity)
                    :aspect state))
            :ARG1 (s19mm / 命令
                :purpose (攻击-01
                    :ARG1 s19t
                    :aspect performance))
            :ARG2 (s19op / 操作员 :mod (无人机))
            :mod (还是)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(指出-01
    :ARG0 (s20o / international-organization :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (but-91
        :ARG1 (印有-01
            :ARG0 (s20b / 标志 :part-of s20o)
            :ARG1 (and
                :op1 (s20cv / 车顶 :part-of (s20cz / 汽车 :part-of (s20cy / 车队)))
                :op2 (s20sd / 侧面 :part-of s20cz))
            :mod (清楚)
            :aspect state)
        :ARG2 (发动-01
            :ARG0 (s20m / military :part-of (s20c / country :name (s20cn / name :op1 "以色列")))
            :ARG1 (s20a / 袭击-01
                :ARG0 s20m
                :ARG1 s20cy
                :place (s20zz / 地带
                    :mod (去冲突)
                    :ARG1-of (s20k / 控制-01 :ARG0 s20m :aspect state))
                :aspect performance)
            :mod (还是)
            :aspect performance))
    :aspect performance)

# ::snt 21
# sentence level graph:
(and
    :op1 (报导-01
        :ARG0 (s21o / organization :name (s21on / name :op1 "啤令猫"))
        :ARG1 (have-91
            :ARG1 (s21k / 空袭-01 :mod (这次) :aspect performance)
            :ARG2 (s21f / 特征
                :mod (精准 :possessor (s21ci / country :name (s21cn / name :op1 "以色列")))))
        :aspect performance)
    :op2 (进行-01
        :ARG0 s21o
        :ARG1 (s21an / 分析-00 :mod (影像) :aspect performance)
        :aspect performance)
    :op3 (identity-91
        :ARG1 (s21g1 / 坐标 :mod (全球 定位) :part-of (s21r1 / 空袭-01 :ord 1 :aspect performance))
        :ARG2 (and
            :op1 (北纬 :quant 31.4118 :unit (度))
            :op2 (东经 :quant 34.3231 :unit (度))))
    :op4 (identity-91
        :ARG1 (s21g2 / 坐标 :part-of (s21r2 / 空袭-01 :ord 2 :aspect performance))
        :ARG2 (and
            :op1 (北纬 :quant 31.4168 :unit (度))
            :op2 (东经 :quant 34.3290 :unit (度))))
    :op5 (identity-91
        :ARG1 (s21g3 / 坐标 :part-of (s21r3 / 空袭-01 :ord 3 :aspect performance))
        :ARG2 (and
            :op1 (北纬 :quant 31.4005 :unit (度))
            :op2 (东经 :quant 34.3115 :unit (度)))))

# ::snt 22
# sentence level graph:
(and
    :op1 (相隔-01
        :ARG0 (s22p / 位置 :part-of (s22r2 / 空袭-01 :ord 2 :aspect performance))
        :ARG1 (distance-quantity :quant 800 :unit (米))
        :other-role (s22q / 位置 :part-of (s22r1 / 空袭-01 :ord 1 :aspect performance))
        :aspect state)
    :op2 (相隔-01
        :ARG0 (s22p2 / 位置 :part-of (s22r3 / 空袭-01 :ord 3 :aspect performance))
        :ARG1 (distance-quantity :quant 1.6 :unit (公里))
        :other-role (s22q2 / 位置 :part-of s22r2)
        :aspect state))

# ::snt 23
# sentence level graph:
(and
    :op1 (指定-01
        :ARG0 (s23c / country :name (s23cn / name :op1 "以色列"))
        :ARG1 (s23d / 道路
            :part-of (s23e / 地点
                :ord 2
                :ARG1-of (s23f / 遇袭-00 :aspect performance)))
        :ARG2 (s23g / road :name (s23gn / name :op1 "人道主义" :op2 "援助" :op3 "可用" :op4 "道路"))
        :source (s23o / international-organization
            :name (s23on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅"))
        :aspect performance)
    :op2 (have-place-91
        :ARG1 (s23h / 地点 :ord 3 :ARG1-of (s23i / 遇袭-00 :aspect performance))
        :ARG2 (s23j / 旁边 :part-of (s23k / road :mod (这条) :mod (公路)))
        :aspect state))

# ::snt 24
# sentence level graph:
(but-91
    :ARG1 (移送-01
        :ARG0 (s24o / organization :name (s24on / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者 :quant 7 :part-of (s24k / international-organization :name (s24kn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :ARG2 (医院 :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨") :part-of (s24c / city :name (s24cn / name :op1 "代尔拜莱赫")))
        :purpose (抢救-01 :ARG1 s24w :aspect performance)
        :aspect performance)
    :ARG2 (不治-01
        :ARG0 s24w
        :mod (最终)
        :mod (全员)
        :aspect performance))

# ::snt 25
# sentence level graph:
(运-01
    :ARG1 (s25b / 遗体)
    :ARG2 (s25h / 医院
        :part-of (s25r / local-region :name (s25rn / name :op1 "加沙") :mod (南部)))
    :aspect performance)

# ::snt 26
# sentence level graph:
(contrast-91
    :ARG1 (运-02
        :ARG1 (s26b / 遗体 :quant 6 :mod (外籍) :mod (工作人员))
        :ARG2 (s26c / 国家 :mod (原居))
        :path (s26e / country :name (s26en / name :op1 "埃及"))
        :temporal (date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (葬-00
        :ARG1 (s26f / 雇员 :mod (巴勒斯坦))
        :place (s26g / local-region :name (s26gn / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(and
    :op1 (遇难-01
        :ARG0 (s27v / 遇难者 :quant 7
            :part (s27a / 人 :quant 1
                :mod (巴勒斯坦)
                :ARG1-of (have-place-91
                    :ARG2 (s27c / city :name (s27cn / name :op1 "拉法"))
                    :aspect state))
            :part (s27b / 人 :quant 1
                :source (country :name (s27bn / name :op1 "波兰")))
            :part (s27d / 人 :quant 1
                :source (country :name (s27dn / name :op1 "澳大利亚")))
            :part (s27e / 人 :quant 1
                :ARG1-of (have-91
                    :ARG2 (s27f / 国籍 :mod (双重)
                        :mod (and :op1 (country :name (s27fn / name :op1 "美国")) :op2 (country :name (s27fm / name :op1 "加拿大")))))
            :part (s27g / 人 :quant 3
                :source (country :name (s27gn / name :op1 "英国"))))
        :aspect performance)
    :op2 (服役-01
        :ARG0 (s27h / 人 :quant 2 :mod (英国) :mod (人道工作者))
        :place (military :name (s27mn / name :op1 "英国" :op2 "皇家" :op3 "海军陆战队"))
        :temporal (曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(contrast-91
    :ARG1 (要求-02
        :ARG0 (s28a / 家属 :mod (澳大利亚))
        :ARG1 (调查-01
            :ARG1 (s28e / 涉及-00
                :ARG0 (s28ev / 事件)
                :ARG1 (s28f / 罪行 :mod (战争))
                :polarity umr-unknown
                :aspect state)
            :aspect performance)
        :aspect performance)
    :ARG2 (and
        :op1 (拒绝-01
            :ARG0 (s28g / 家属 :mod (美加))
            :ARG1 (接受-01
                :ARG0 s28g
                :ARG1 (道歉-01 :ARG0 (country :name (s28cc / name :op1 "以色列")) :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (要求-02
            :ARG0 s28g
            :ARG1 (展开-01
                :ARG0 s28g
                :ARG1 (调查-01 :mod (独立) :aspect performance)
                :aspect performance)
            :aspect performance)
        :op3 (要求-02
            :ARG0 s28g
            :ARG1 (停止-01
                :ARG0 (country :name (s28uu / name :op1 "美国"))
                :ARG1 (提供-01
                    :ARG0 s28uu
                    :ARG1 (武器)
                    :ARG2 (country :name (s28ii / name :op1 "以色列")))
                :aspect performance)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(but-91
    :ARG1 (计划-01
        :ARG0 s29k
        :ARG1 (协调-01
            :ARG0 s29k
            :ARG1 (供应-00
                :ARG1 (粮食 :quant 340 :unit (公吨))
                :ARG2 (平民 :mod (加沙)))
            :aspect performance)
        :aspect state)
    :ARG2 (and
        :op1 (折返-01
            :ARG0 (s29q / 船队 :ord 2 :mod (货船)
                :ARG0-of (s29y / 运送-01
                    :ARG1 (粮食 :mod (救援))
                    :ARG2 (local-region :name (s29gn / name :op1 "加沙"))
                    :aspect performance))
            :ARG1 (country :name (s29cy / name :op1 "塞浦路斯"))
            :temporal (后 :op1 (宣布-01
                :ARG0 s29k
                :ARG1 (暂停-01 :ARG0 s29k :aspect performance)
                :aspect performance))
            :temporal (date-entity :month 4 :day 3)
            :aspect performance)
        :op2 (identity-91
            :ARG1 (粮食 :quant (约 :op1 240) :unit (公吨)
                :ARG1-of (s29z / 运载-01 :ARG0 s29q :aspect performance))
            :ARG2 (批 :ord 2 :part-of (粮食 :mod (援助))))
        :op3 (identity-91
            :ARG1 (批 :ord 1 :quant 100 :unit (公吨))
            :ARG2 (批 :ARG1-of (卸下-01
                :ARG0 s29k
                :source (港口 :mod (北部) :part-of (local-region :name (s29gn2 / name :op1 "加沙")))
                :temporal (前 :op1 (空袭-01 :mod (本次) :aspect performance))
                :aspect performance)))))

Note on the s29k reference: in sentence 29 I used s29k as the kitchen; it should be defined once at first use, so the first occurrence (ARG0 of 计划) should carry the full organization node: `(s29k / international-organization :name (s29kn / name :op1 "世界" :op2 "中央" :op3 "厨房"))`. Apply that fix when using this draft.

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :contained s1a)
               (s1a :overlap s1t)
               (s1t :contained s1h)
               (present-reference :overlap s1r)
               (document-creation-time :before s2x)
               (s2x :overlap s2h)
               (s2x :after s2d)
               (document-creation-time :before s3s)
               (s3s :before s3f)
               (s3s :overlap s3i)
               (s3s :overlap s3p)
               (s3p :overlap s3a)
               (s3a :overlap s3r)
               (s3s :overlap s3t)
               (s3t :overlap s3k)
               (s3t :overlap s3l)
               (s3l :overlap s3x)
               (s3s :overlap s3m)
               (s3s :overlap s3q1)
               (s3s :overlap s3q2)
               (document-creation-time :before s4e)
               (s4e :overlap s4c)
               (s4c :overlap s4d)
               (s4e :overlap s4a)
               (s4e :overlap s4j)
               (s4j :overlap s4p)
               (s4p :overlap s4q)
               (document-creation-time :before s5f)
               (s5f :after s5r)
               (s5r :overlap s5y)
               (s5r :overlap s5j)
               (document-creation-time :before s6f)
               (s6f :overlap s6c)
               (s6c :overlap s6j)
               (document-creation-time :before s7dd)
               (s7dd :after s7d)
               (s7d :overlap s7p)
               (s7p :overlap s7x)
               (s7d :overlap s7a)
               (document-creation-time :before s8t)
               (s8t :overlap s8k)
               (s8k :overlap s8l)
               (s8l :overlap s8p)
               (s8t :overlap s8r)
               (s8r :overlap s8s)
               (s8s :overlap s8u)
               (s8u :overlap s8v)
               (s8r :overlap s8z)
               (s8r :overlap s8aa)
               (s8t :after s8ev)
               (document-creation-time :before s9j)
               (s9j :overlap s9k)
               (s9j :overlap s9f)
               (document-creation-time :before s10d)
               (s10d :overlap s10y)
               (s10d :overlap s10x)
               (document-creation-time :before s11g)
               (s11g :overlap s11c)
               (s11c :before s11h)
               (s11h :overlap s11j)
               (s11g :overlap s11y)
               (document-creation-time :before s12f)
               (s12f :overlap s12v)
               (s12v :overlap s12w)
               (document-creation-time :before s13h)
               (s13h :overlap s13a)
               (s13h :before s13g)
               (s13h :after s13r)
               (document-creation-time :before s14sh)
               (s14sh :overlap s14y)
               (s14sh :after s14s)
               (document-creation-time :before s15h)
               (s15h :overlap s15l)
               (s15h :after s15x)
               (s15h :before s15mv)
               (s15mv :overlap s15ff)
               (s15mv :overlap s15hu)
               (document-creation-time :before s16h)
               (s16h :after s16d)
               (s16h :overlap s16r)
               (document-creation-time :before s17x)
               (s17x :overlap s17m)
               (s17m :overlap s17n)
               (s17x :after s17d)
               (s17x :overlap s17z)
               (document-creation-time :before s18m)
               (s18m :overlap s18h)
               (s18e :overlap s18m)
               (document-creation-time :before s19s)
               (s19s :overlap s19x)
               (s19x :overlap s19t)
               (s19s :overlap s19f)
               (document-creation-time :before s20o)
               (s20o :overlap s20a)
               (s20a :overlap s20k)
               (document-creation-time :before s21r1)
               (s21r1 :before s21r2)
               (s21r2 :before s21r3)
               (s21k :overlap s21r1)
               (document-creation-time :before s22r2)
               (s22r2 :before s22r1)
               (s22r2 :before s22r3)
               (document-creation-time :before s23i)
               (s23i :overlap s23f)
               (document-creation-time :before s24w)
               (s24w :overlap s24k)
               (document-creation-time :before s25b)
               (s25b :after s25h)
               (document-creation-time :before s26c)
               (s26c :overlap s26e)
               (s26c :overlap s26f)
               (document-creation-time :before s27v)
               (s27v :overlap s27h)
               (document-creation-time :before s28ev)
               (s28ev :overlap s28f)
               (s28f :overlap s28g)
               (document-creation-time :before s29q)
               (s29q :overlap s29y)
               (s29q :overlap s29z))
    :modal ((root :modal author)
            (author :full-affirmative s1r)
            (author :full-affirmative s1a)
            (author :full-affirmative s1t)
            (author :full-affirmative s1h)
            (author :full-affirmative s2x)
            (author :full-affirmative s2d)
            (author :full-affirmative s2h)
            (author :full-affirmative s3s)
            (author :full-affirmative s3f)
            (author :full-affirmative s3p)
            (author :full-affirmative s3a)
            (author :full-affirmative s3r)
            (author :full-affirmative s3i)
            (author :full-affirmative s3m)
            (author :full-affirmative s3t)
            (author :full-affirmative s3k)
            (author :full-affirmative s3l)
            (author :full-affirmative s3x)
            (author :full-affirmative s3q1)
            (author :full-affirmative s3q2)
            (author :full-negative s3g)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4e)
            (author :full-affirmative s4a)
            (author :full-affirmative s4j)
            (author :full-affirmative s4p)
            (author :full-affirmative s4q)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s5j)
            (author :full-affirmative s6f)
            (author :full-affirmative s6c)
            (author :full-affirmative s6j)
            (author :full-affirmative s7d)
            (author :full-affirmative s7p)
            (author :full-affirmative s7x)
            (author :full-affirmative s7a)
            (author :full-affirmative s8t)
            (author :full-affirmative s8k)
            (author :full-affirmative s8l)
            (author :full-affirmative s8p)
            (author :full-affirmative s8r)
            (author :full-affirmative s8s)
            (author :full-affirmative s8u)
            (author :full-affirmative s8v)
            (author :full-negative s8y)
            (author :full-affirmative s8z)
            (author :full-affirmative s8aa)
            (author :full-affirmative s8ev)
            (author :full-affirmative s9j)
            (author :full-negative s9f)
            (author :full-affirmative s9k)
            (author :full-affirmative s10d)
            (author :full-affirmative s10y)
            (author :full-affirmative s11g)
            (author :full-affirmative s11c)
            (author :full-affirmative s11h)
            (author :full-affirmative s12f)
            (author :full-affirmative s12v)
            (author :full-affirmative s12w)
            (author :full-affirmative s13h)
            (author :full-affirmative s13a)
            (author :full-affirmative s13r)
            (author :full-affirmative s14sh)
            (author :full-affirmative s14y)
            (author :full-affirmative s15h)
            (author :full-affirmative s15mv)
            (author :full-affirmative s15hu)
            (author :full-affirmative s16h)
            (author :full-affirmative s16d)
            (author :full-affirmative s17x)
            (author :full-affirmative s17m)
            (author :full-affirmative s17n)
            (author :full-affirmative s18m)
            (author :full-affirmative s18h)
            (author :full-affirmative s19s)
            (author :full-affirmative s19x)
            (author :full-affirmative s20o)
            (author :full-affirmative s20a)
            (author :full-affirmative s21k)
            (author :full-affirmative s22r2)
            (author :full-affirmative s23i)
            (author :full-affirmative s24w)
            (author :full-affirmative s25b)
            (author :full-affirmative s26c)
            (author :full-affirmative s27v)
            (author :full-affirmative s28ev)
            (author :full-affirmative s29q)
            (author :full-affirmative s29y))
    :coref ((s1a :same-event s2x)
            (s1a :same-event s3x)
            (s1a :same-event s4a)
            (s1a :same-event s13a)
            (s1v :same-entity s2v)
            (s1v :same-entity s15t)
            (s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s8r :same-event s9j)
            (s2w :same-entity s24w)))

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; country :possessor armed-organization; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name ... (35 more)
  you have, the gold does not: 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; 提供-01 :ARG0 车队; 粮食 :mod 人道; 提供-01 :temporal 当时; 当时; identity-91 :ARG2 空袭-01; armed-organization :mod country; 空袭-01 :quant 3; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4 ... (2 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: 工作者 :unit "名"; 工作者 :part 车队; 袭击-01 :mod 这场; 这场
  you have, the gold does not: 工作者 :unit 名; 名; 工作者 :mod 全员; 全员; 工作者 :possessor 车队; 袭击-01 :ARG1 车队; have-cause-91 :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; 饶恕-01 :ARG1 行为; 行为; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 作为-02; 作为-02; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器 ... (11 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 行动-01 :ARG0 international-organization; 行动-01 :ARG1 援助-01; 援助-01 :mod 人道; 援助-01 :place local-region; 行动-01 :aspect performance; 宣布-01 :temporal 后; 饶恕-01 :ARG1 and; and :op1 作为-01; 作为-01; 作为-01 :ARG1 粮食; 作为-01 :ARG2 武器; 作为-01 :aspect performance; 领袖 :mod 世界 ... (7 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 空袭-01 :mod 这次; 这次; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员; have-org-role-92; have-org-role-92 :ARG2 哈马斯; 哈马斯; 以为-01 :manner 误 ... (1 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 责任 :mod 立刻; but-91 :ARG2 坚持-01; 成员 :mod 武装; 武装; armed-organization :part 成员; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; but-91 :aspect performance
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; 宣战-01 :ARG1 and; name :op2 "—"; name :op3 "哈马斯"; name :op4 "战争"
  you have, the gold does not: and :op1 反击-01; 反击-01 :ARG0 country; 反击-01 :ARG1 event; 宣战-01 :ARG1 armed-organization; name :op2 "哈马斯"; name :op3 "战争"
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: 面临-01 :temporal 此后; 此后; 面临-01 :cause 封锁-01; 封锁-01 :aspect activity; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 平民 :place local-region; 身亡-01 :mod 已; 已; 身亡-01 :temporal 至; 至 ... (3 more)
  you have, the gold does not: 人员 :mod 工作; 工作; 人员 :possessor international-organization; name :op9 "UNRWA"; 平民 :mod local-region; 身亡-01 :temporal 截至; 截至; 截至 :op1 date-entity; 身亡-01 :place 行动-01; 行动-01 :aspect performance
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; 诉-00 :ARG1 country; 诉-00 :ARG2 犯下-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 种族; 灭绝-01 :aspect performance; 通过-01 :mod 一致; 一致; and :op2 要求-02; 要求-02; 要求-02 :ARG0 法官; 要求-02 :ARG1 country ... (22 more)
  you have, the gold does not: 诉-00 :ARG1 犯下-01; 罪 :mod 种族灭绝; 种族灭绝; 裁决-01 :mod 临时; 临时; 裁决-01 :ARG0 法官; 裁决-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 法官; 要求-01 :ARG1 and; 保证-01 :ARG0 country; 物资 :mod 救援; 救援; 进入-01 :manner 阻碍-01 ... (11 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; 面临-01 :ARG0 local-region; 面临-01 :ARG1 危机; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01 ... (4 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; 写道-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 面临-01 :ARG0 危机; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大 ... (7 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; include-91 :ARG2 人; include-91; include-91 :ARG1 人; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 儿童; identity-91 :aspect state; 死亡-01 :place local-region; local-region; local-region :name name; name ... (1 more)
  you have, the gold does not: 人 :unit 名; 名; 人 :part 人; 人 :unit 名; 名; 人 :mod 儿童; 死亡-01 :cause or; or :op1 营养-01; 营养-01; 营养-01 :polarity -; 营养-01 :ARG0 人; 营养-01 :aspect state; 脱水-01 :ARG0 人; 脱水-01 :aspect performance
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: name :op2 "·"; name :op3 "安德烈斯"; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and :op1 厨师; 厨师; and :op2 老板; 老板; 老板 :possessor 餐馆; 餐馆; and :mod 著名; and :op2 致力于-01; 致力于-01 ... (18 more)
  you have, the gold does not: name :op2 "安德烈斯"; person :mod 著名; and :op2 致力-01; 致力-01; 致力-01 :ARG0 international-organization; 致力-01 :ARG1 提供-01; 提供-01 :ARG0 international-organization; 援助-01 :mod 食品; and :op1 灾民; 影响-01 :ARG1 灾民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突 ... (3 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 要求-01 :ARG1 country ... (8 more)
  you have, the gold does not: 狙击手 :possessor armed-organization; armed-organization :mod country; 汽车 :possessor international-organization; temporal-quantity :quant 2; and :op2 投诉-01; and :op3 要求-01; 要求-01 :ARG1 保障-01; 保障-01 :ARG0 country; 安全 :possessor 工作人员; 工作人员; 工作人员 :mod 人道
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 粮食 :quant 约; 约; 约 :op1 100; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 港口 :part 北部; 北部 :part country-region; country-region ... (3 more)
  you have, the gold does not: 粮食 :quant None; None; None :op1 100; 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 港口 :mod 北部; 港口 :place local-region; local-region; local-region :name name; temporal-quantity :quant 1
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 组织; 组织 :mod 该; 该; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state ... (16 more)
  you have, the gold does not: 货车 :possessor international-organization; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 物资 :mod 救援; 救援; 运送-01 :aspect performance; 仓库 :place city; name; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援 ... (6 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 无人机; 制导 :mod 精确; 军队 :possessor 导弹; country :possessor 军队; ordinal-entity :unit 辆; 辆; 汽车 :part 车队; consecutive :op3 and; and :op1 移动-01; 移动-01 :ARG0 人员 ... (6 more)
  you have, the gold does not: and :op1 命中-01; 命中-01 :ARG0 无人机; 无人机 :possessor 军队; 军队 :mod country; 命中-01 :instrument 导弹; 导弹 :mod 精确; 命中-01 :temporal 后; 后; 后 :op1 and; and :op2 存活-01; and :op3 移动-01; 移动-01 :ARG1 人员; and :op4 逃跑-01; 逃跑-01 :ARG0 人员 ... (2 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: ordinal-entity :unit 辆; 辆; 行驶-01 :aspect endeavor; 数十; and :op2 离-02; 离-02; 离-02 :ARG0 车; 离-02 :ARG1 位置; 击毁-01 :place 位置; ordinal-entity :unit 辆; 辆; 离-02 :ARG2 distance-quantity; distance-quantity; distance-quantity :quant 约 ... (4 more)
  you have, the gold does not: 行驶-01 :ARG0 车; 行驶-01 :aspect performance; and :op2 位置; 击毁-01 :ARG1 位置; 位置 :extent None; None; None :quant None; None; None :op1 900; None :unit 米; 位置 :aspect state
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01 ... (21 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; and; and :op1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :goal 汽车; and :op2 逃命-01; 逃命-01 :ARG0 幸存者; 逃命-01 :aspect activity; but-91 :ARG2 and; and; and :op1 遭到-01; 遭到-01 :ARG0 幸存者; 袭击-01 :ARG1 车队 ... (15 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; distance-quantity; distance-quantity :quant 2.43; distance-quantity :unit 公里; 长达-01 :aspect state ... (10 more)
  you have, the gold does not: and :op1 命中-01; 车 :unit 辆; 车 :mod 几乎; 车 :mod 每; 每; 命中-01 :mod 更; 更; and :op3 距离; 距离 :quant 2.43; 距离 :unit 公里; 距离 :aspect state
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; country :possessor 军队; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03; 混-03 :ARG0 人员 ... (59 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 称-02; 称-02; 称-02 :ARG0 军队; 军队 :mod country; 称-02 :ARG1 发现-01; 发现-01 :ARG0 军队; 发现-01 :ARG1 人员; 人员 :mod 武装; 武装; 混入-01 :ARG1 人员; 混入-01; 混入-01 :ARG1 货车; 混入-01 :aspect performance ... (17 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 团体 :possessor 标志; 团体; 团体 :mod 该; 该; 汽车 :possessor and; 车队 :part 汽车; 印有-01 :manner 清楚; 清楚; but-91 :ARG2 发动-01; 发动-01; 发动-01 :ARG0 军队; country :possessor 军队; 发动-01 :ARG1 袭击-01; 发动-01 :aspect performance ... (7 more)
  you have, the gold does not: 标志 :possessor international-organization; 汽车 :part 车顶; 汽车 :part-of? 车队; 汽车 :part 侧面; but-91 :ARG2 袭击-01; 袭击-01 :ARG0 军队; 军队 :mod country; 袭击-01 :place 地带; 地带; 控制-01 :ARG1 地带; 地带 :mod 去; 去; 地带 :mod 冲突; 冲突 ... (1 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01 ... (34 more)
  you have, the gold does not: 报导-01 :ARG1 and; and :op1 have-91; have-91; have-91 :ARG1 空袭-01; ordinal-entity :value 0; have-91 :ARG2 特征; 特征 :mod 精准; 特征 :mod 以色列; 以色列; have-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 坐标; 坐标; 坐标 :possessor 空袭-01 ... (51 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state ... (14 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 空袭 :part 位置; 空袭; 空袭 :ord ordinal-entity; 相隔-01 :ARG1 distance-quantity; distance-quantity :unit None; None; 相隔-01 :aspect state; and :op2 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 位置 ... (7 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; 遇袭-00; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 遇袭-00 :aspect performance; 获-01 :ARG1 指定-01; 道路 ... (35 more)
  you have, the gold does not: and :op1 指定-01; 道路 :quant 2; 道路 :unit 处; 处; 道路 :mod 人道主义; 道路 :mod 援助; 援助; 道路 :mod 可用; 可用; 地点 :ord ordinal-entity; 地点 :mod 遇袭; 遇袭; 公路 :part 旁边; 公路 ... (4 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; 移送-01 :ARG2 facility; facility; facility :name name; name :op3 "医院" ... (8 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 工作者 :possessor international-organization; 移送-01 :ARG2 医院; 医院; 医院 :name name; 医院 :place city; 抢救-01 :ARG0 医院; 抢救-01 :ARG1 工作者; but-91 :ARG2 and; and; and :op1 不治-01; 不治-01; 不治-01 :ARG0 工作者; 不治-01 :mod 最终 ... (6 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部; 南部 :part local-region
  you have, the gold does not: 医院 :place local-region; name :op2 "南部"
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 人员 :quant 6; 人员 :unit 名; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :quant 6; 遗体 :unit 名; 遗体 :mod 外籍; 遗体 :mod 工作; 工作; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 雇员; contrast-91 :aspect performance
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and; and :op1 person; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部; 南部 :part local-region; local-region; local-region :name name; name :op1 "加沙"; 居-02 :mod 原 ... (54 more)
  you have, the gold does not: 遇难-00; 遇难-00 :ARG1 人; 人; 人 :quant 7; 人 :unit 名; 名; 人 :part person; person :place city; 人 :part person; person :mod country; 人 :part person; person :mod country; 人 :part person; person :mod country ... (21 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 工作者 :mod nationality; nationality; nationality :name name; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01; 涉及-01 :ARG0 事件; 涉及-01 :ARG1 罪行; 涉及-01 :aspect state ... (31 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-01; 家属 :possessor person; person; person :mod 人道; person :mod country; 调查-01 :ARG1 涉及-00; 涉及-00; 涉及-00 :ARG0 事件; 涉及-00 :ARG1 罪行; 涉及-00 :polarity umr-unknown; 涉及-00 :aspect state; contrast-91 :ARG2 and; 家属 :possessor person ... (24 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 计划-01 :mod 原本; 原本; 船队 :mod 货船; 货船 ... (72 more)
  you have, the gold does not: 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :mod local-region; 粮食 :mod 救援; 救援; 运送-01 :ARG2 local-region; 运送-01 :aspect performance; 粮食 :quant None; None; None :op1 240; 粮食 :unit 公吨 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 空袭-01(s4)); (发动-01(s5) :after 予以-01(s5)); (予以-01(s5) :overlap 反击-01(s5)); (反击-01(s5) :overlap 宣战-01(s5)) ... (259 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 遇袭-00(s1)); (date-entity(s1) :contained 空袭-01(s1)); (提供-01(s1) :contained 援助-01(s1)); (present-reference :overlap identity-91(s1)); (document-creation-time :before 身亡-01(s2)); (document-creation-time :before have-cause-91(s2)); (author :full-affirmative have-cause-91(s2)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (暂停-01(s3) :contained 行动-01(s3)); (暂停-01(s3) :contained 援助-01(s3)); (指出-01(s3) :contained 饶恕-01(s3)); (指出-01(s3) :contained 作为-01(s3)); (指出-01(s3) :contained 袭击-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (表示-01(s3) :contained 震惊-01(s3)); (宣布-01(s3) :overlap 谴责-01(s3)); (发生-01(s3) :contained 空袭-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative 作为-01(s3)); (author :full-affirmative 震惊-01(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (document-creation-time :before 坚持-01(s4)); (坚持-01(s4) :contained identity-91(s4)) ... (149 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91; identity-91 :ARG1 案; 案; identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; 遇袭-00 :place local-region; local-region; local-region :name name; name :op1 "加沙"; 遇袭-00 :aspect performance ... (37 more)
  you have, the gold does not: 指-01; 指-01 :ARG1 event; event; event :name name; name :op4 "车队"; name :op5 "加沙"; name :op6 "遇袭"; 指-01 :ARG2 空袭-01; country :part armed-organization; international-organization :part 车队; 空袭-01 :frequency 次; 次 :quant 3; 空袭-01 :mod 连续; 空袭-01 :temporal date-entity ... (10 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01; 袭击-01 :mod 这场; 这场
  you have, the gold does not: None; None :ARG1 身亡-01; 车队 :part 工作者; 身亡-01 :mod None; None; None :ARG2 袭击-01; 袭击-01 :mod None; None; 袭击-01 :unit None; None; 袭击-01 :ARG1 车队; None :aspect state
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: and; and :op1 宣布-01; international-organization :polarity -; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; and :op2 指出-01; 指出-01 :ARG1 饶恕-01; 饶恕-01; 饶恕-01 :ARG1 行为; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and ... (30 more)
  you have, the gold does not: None; None :op1 宣布-01; 暂停-01 :ARG0 international-organization; 行动-01 :ARG0 international-organization; 行动-01 :ARG1 援助-01; 援助-01 :ARG0 international-organization; 援助-01 :mod 人道; 援助-01 :place local-region; 援助-01 :aspect activity; 行动-01 :aspect activity; 宣布-01 :temporal None; None; None :op1 发生-01; None :op2 指出-01 ... (29 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; and; and :op1 承认-01; 承认-01 :temporal 立刻; 立刻; and :op2 道歉-01; contrast-01 :op2 坚持-01; 意外 :mod 不幸; 不幸; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员 ... (8 more)
  you have, the gold does not: None; None :ARG1 None; None; None :op1 承认-01; None :op2 道歉-01; None :ARG2 坚持-01; 意外 :mod None; None; 成员 :mod None; None; 以为-01 :aspect performance; 坚持-01 :aspect performance
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; consecutive :op2 and; and; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; and :op2 宣战-01; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; 爆发-01 :ARG1 war; war ... (6 more)
  you have, the gold does not: None; None :op1 发动-01; None :op2 反击-01; 反击-01 :ARG0 country; 反击-01 :ARG1 发动-01; 反击-01 :mod None; None; None :op3 宣战-01; 宣战-01 :ARG1 armed-organization; None :op4 爆发-01; 爆发-01 :ARG1 战争; 战争; 战争 :ARG0 country; 战争 :ARG1 armed-organization
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 大; 饥荒 :mod 人为; 人为; 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: 饥荒 :mod None; None; 面临-01 :cause 进行-01; 进行-01; 进行-01 :ARG0 country; 进行-01 :ARG1 封锁-01; 封锁-01 :mod None; None; 进行-01 :aspect performance; 面临-01 :temporal None; None; 面临-01 :mod None; None; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 身亡-01; 身亡-01 :ARG0 人员; 人员; 人员 :quant 173; 人员 :unit 名; 名; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa ... (17 more)
  you have, the gold does not: None; None :ARG0 工作人员; 工作人员; 工作人员 :quant 173; international-organization :part 工作人员; 援助-01 :mod None; None; 援助-01 :aspect activity; 平民 :mod 加沙; 提供-01 :aspect performance; None :mod None; None; None :place 行动-01; 行动-01 :aspect performance ... (4 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and; and :op1 通过-01; 通过-01; 通过-01 :ARG0 法官; 法官; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; international-organization; international-organization :name name; name; name :op1 "联合国"; name :op2 "国际法院"; 参与-01 :ARG0 法官 ... (97 more)
  you have, the gold does not: empty
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: 写道-01; 写道-01 :ARG1 and-but; and-but; and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 大饥荒; and-but :op2 发生-01; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01 ... (3 more)
  you have, the gold does not: None; None :ARG0 裁决-01; 裁决-01 :mod None; None; None :ARG1 None; None; None :ARG1 面临-01; 面临-01 :polarity -; 危机 :mod 饥荒; 饥荒; 饥荒 :mod 大; None :ARG2 发生-01; 发生-01 :ARG0 饥荒; 饥荒 ... (2 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 报告-01; 报告-01 :ARG0 观察员; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; include-91 :ARG2 人; include-91; include-91 :ARG1 人; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 儿童 ... (2 more)
  you have, the gold does not: None; None :ARG0 观察员; None :ARG1 None; None; None :op1 死亡-01; 死亡-01 :cause None; None; None :op1 营养不良-00; 营养不良-00; None :op2 脱水-01; 脱水-01 :ARG0 人; 脱水-01 :aspect performance; 死亡-01 :mod None; None ... (6 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and; and :op1 identity-91; identity-91; identity-91 :ARG1 international-organization; international-organization; international-organization :name name; name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; identity-91 :ARG2 组织; 组织; 创办-01 :ARG1 组织; 创办-01 ... (58 more)
  you have, the gold does not: empty
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: and; and :op1 开火-01; 狙击手 :part armed-organization; country :possessor armed-organization; international-organization :possessor 汽车; 开火-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前; 前 :op1 事发-01; temporal-quantity :unit 天; 天; temporal-quantity :quant 两; 两 ... (24 more)
  you have, the gold does not: None; None :op1 开火-01; armed-organization :part 狙击手; country :part armed-organization; international-organization :part 汽车; 开火-01 :temporal None; None; None :quant 2; None :unit None; None; None :mod None; None; None :op1 事发-01; 开火-01 :mod None ... (18 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01; 卸下-01 :ARG0 international-organization; 卸下-01 :ARG1 粮食; 粮食 :quant 约; 约; 约 :op1 100; 粮食 :unit 公吨; 公吨; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义 ... (19 more)
  you have, the gold does not: None; None :ARG0 international-organization; None :ARG1 粮食; 粮食 :quant None; None; None :op1 100; 粮食 :unit None; None; 粮食 :purpose 救援-01; 救援-01 :mod None; None; 救援-01 :aspect activity; None :source 货船; 港口 :mod None ... (13 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 前往-01; 前往-01 :ARG0 货车; 货车 :unit 辆; 辆; 组织 :possessor 货车; 组织 :mod 该; 该; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 前往-01 :ARG1 仓库 ... (25 more)
  you have, the gold does not: None; None :ARG0 货车; 货车 :unit None; None; 组织 :part 货车; 物资 :mod None; None; 运送-01 :aspect performance; None :ARG1 仓库; None :ARG1 仓库; None; None :ARG2 city; None :aspect state; 仓库 :purpose 存放-01 ... (11 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; and; and :op1 卸下-01; and :op2 离开-01; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 无人机; 导弹 :mod 小型; 小型; 导弹 :mod 制导; 制导; 制导 :mod 精确; 精确 ... (29 more)
  you have, the gold does not: None; None :op1 命中-01; 命中-01 :ARG0 无人机; military :part 无人机; military; country :part military; 命中-01 :instrument 导弹; 导弹 :mod None; None; 导弹 :mod None; None; 导弹 :mod None; None; 汽车 :ord 1 ... (21 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: and; and :op1 命中-01; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 2; 命中-01 :temporal 后; 后; 后 :op1 行驶-01; 行驶-01 :aspect endeavor; 行驶-01 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 数十 ... (21 more)
  you have, the gold does not: None; None :op1 命中-01; 车 :ord 2; 命中-01 :mod None; None; 命中-01 :temporal None; None; None :op1 行驶-01; 行驶-01 :ARG0 车; 行驶-01 :duration None; None; None :quant None; None; None :unit None ... (17 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 继续-01 :aspect activity ... (32 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 None; None :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 袭击-01 :ord None; None; None :quant 3; 袭击-01 :ARG1 汽车; 袭击-01 :temporal None; None; None :op1 驶离-01; 驶离-01 :ARG0 幸存者 ... (24 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and; and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 长达-01 :ARG1 distance-quantity; distance-quantity; distance-quantity :quant 2.43; distance-quantity :unit 公里 ... (22 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG1 距离; 距离 :mod None; None; 逃离-01 :ARG1 距离; 逃离-01 :ARG0 车队; 车队; None :ARG2 None; None; None :quant 2.43; None :unit None; None ... (18 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; 得到-01 :ARG1 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01; 发现-01 :ARG1 and; and; and :op1 混-03 ... (93 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 情报; None :ARG1 情报; None; None :ARG0 military; military; country :part military; None :aspect performance; None :ARG1 None; None; None :ARG0 military; None :ARG1 混入-01 ... (56 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01; 指出-01 :ARG0 international-organization; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 印有-01; 印有-01 :ARG0 标志; 团体 :possessor 标志; 团体; 团体 :mod 该; 该; 印有-01 :ARG1 and; and; and :op1 车顶 ... (22 more)
  you have, the gold does not: None; None :ARG0 international-organization; None :ARG1 None; None; None :ARG1 None; None; None :ARG0 标志; international-organization :part 标志; None :ARG1 None; None; None :op1 车顶; 汽车 :part 车顶; None :op2 侧面; 汽车 :part 侧面 ... (20 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: and; and :op1 分析-01; 分析-01; 分析-01 :ARG0 organization; organization; organization :name name; name; name :op1 "啤令猫"; identity-91 :ARG1 organization; identity-91; identity-91 :ARG2 组织; 组织; 组织 :mod and; and ... (68 more)
  you have, the gold does not: empty
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and; and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity ... (19 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 位置; 空袭-01 :part 位置; 空袭-01 :ord 2; None :ARG1 None; None; None :quant 800; None :unit None; None; None :quant 1.6; None :unit None; None ... (17 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 指定-01 ... (37 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 country; None :ARG1 道路; 地点 :part 道路; 地点 :ord 2; 遇袭-00 :ARG1 地点; None :ARG2 road; road; road :name name; name :op1 "人道主义"; name :op2 "援助"; name :op3 "可用" ... (17 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91; but-91 :op1 移送-01; 移送-01; 移送-01 :ARG0 organization; 移送-01 :ARG1 工作者; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization ... (21 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 organization; None :ARG1 工作者; international-organization :part 工作者; None :ARG2 None; None; None :name name; city :part None; None :purpose None; None; None :ARG1 工作者; None :aspect performance ... (9 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02; 运-02 :ARG1 遗体; 运-02 :ARG2 医院; 医院 :part 南部; 南部; 南部 :part local-region; 运-02 :aspect performance
  you have, the gold does not: None; None :ARG1 遗体; None :ARG2 医院; local-region :part 医院; local-region :mod None; None; None :aspect performance
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 运回-01; 运回-01 :ARG1 遗体; 人员 :possessor 遗体; 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :mod 外籍; 外籍; 人员 :quant 6; 人员 :unit 名; 名 ... (18 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG1 遗体; 遗体 :quant 6; 遗体 :mod None; None; 遗体 :mod None; None; None :ARG2 国家; 国家; 国家 :mod None; None; None :path country ... (12 more)
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91; include-91 :ARG1 and; and; and :op1 person; person; person :mod country; country; country :name name; name :op1 "巴勒斯坦"; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部 ... (74 more)
  you have, the gold does not: None; None :op1 None; None; None :ARG0 遇难者; 遇难者 :quant 7; 遇难者 :part 人; 人; 人 :quant 1; 人 :mod None; None; None :ARG1 人; None; None :ARG2 city; None :aspect state ... (46 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and; and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 工作者; 工作者 :mod 人道; 人道; 工作者 :mod nationality; nationality; nationality :name name; name :op1 "澳大利亚"; 要求-01 :ARG1 调查-01; 调查-01 ... (75 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 家属; 家属 :mod None; None; None :ARG1 None; None; None :ARG1 涉及-00; 涉及-00; 涉及-00 :ARG0 事件; 涉及-00 :ARG1 罪行; 罪行 :mod None; None ... (48 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; but-91; but-91 :ARG1 计划-01; 计划-01; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; name :op1 "世界"; name :op2 "中央"; name :op3 "厨房"; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01 ... (120 more)
  you have, the gold does not: None; None :ARG1 None; None; None :ARG0 s29k; None :ARG1 None; None; None :ARG0 s29k; None :ARG1 None; None; None :ARG1 None; None; None :quant 340; None :unit None; None ... (76 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 作为-02(s3)); (author :full-negative 饶恕-01(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative identity-91(s4)) ... (335 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 空袭-01(s1)); (提供-01(s1) :contained 援助-01(s1)); (present-reference :overlap 指-01(s1)); (author :full-affirmative 指-01(s1)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (行动-01(s3) :overlap 援助-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (表示-01(s3) :overlap 震惊-00(s3)); (谴责-01(s3) :overlap 空袭-01(s3)); (宣布-01(s3) :overlap have-mod-91(s3)); (宣布-01(s3) :overlap 作为-00(s3)); (宣布-01(s3) :overlap 袭击-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative have-mod-91(s3)); (author :full-affirmative 震惊-00(s3)); (author :full-affirmative 作为-00(s3)); (author :full-negative 饶恕-00(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (document-creation-time :before 坚持-01(s4)); (坚持-01(s4) :overlap 承认-01(s4)); (坚持-01(s4) :overlap 空袭-01(s4)); (坚持-01(s4) :overlap 导致-01(s4)) ... (79 more)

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
