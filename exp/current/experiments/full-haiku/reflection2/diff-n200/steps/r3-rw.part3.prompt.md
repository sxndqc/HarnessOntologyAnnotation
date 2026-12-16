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

- HARD FORMAT RULES. Breaking any of them loses whole sentences, and that costs more than all content errors put together.
  - Write ONE graph per `# ::snt N` line. If one line holds two sentences, the root is `(sNa / and :op1 … :op2 …)`. NEVER write `multi-sentence`: both runs used it in zh-t0014 and zh-t0015, and gold had `and` both times. No `#` comments, `...` or `?` inside graphs. Write no prose before the first graph.
  - The first line of every graph is `(sN? / concept`: write `(s2h / have-cause-91`, `(s3a / and`.
  - EVERY `(` is followed by `variable / concept`. All of these became broken `None` nodes in recent runs: `(have-org-role-92 :ARG2 …)` (in every sentence of zh-t0013 that has a title, in both runs), `(have-rel-role-92 …)`, `(identity-91 :ARG2 …)`, `(ordinal-entity :value 1 …)`, `(and :op1 …)`, `(or :op1 …)`, `(种)`, `(元)`, `(country :name …)`. Write `:ARG1-of (s9h / have-org-role-91 …)` and `:unit (s4u / 种)`. Before you finish each graph, check every `(`.
  - Never define the same variable twice in a document. Give every node its own new variable, and before you finish each graph, scan it for duplicates.
  - Never write a bare word as a value: `:mod 贞孝` and `:degree intensifier` are wrong. Only Arabic numbers, `-`, `+` and quoted strings may be bare.
  - A variable is `s` + sentence number + lowercase letters + optional digits. Never use a concept name as a variable. A repeated mention inside one sentence reuses the same variable.
  - Balance the parentheses. No spaces inside a concept. No `:modal-strength` inside a graph.
  - Use only the relations of the specification, plus `:end-state`, which gold uses. Never write `:poss`, `:location`, `:domain`, `:range`, `:distance`, `:consecutive`, `:conj`, or `:time` outside a date-entity.
  - Never point `:quote` back to the node it hangs under.
- Discourse rolesets (have-cause-91, have-reason-91, but-91, have-condition-91, …), `and`, `or` and `consecutive` get NO `:aspect`.
- Tokens: each space-separated token is ONE concept, and modifiers hang off their head with `:mod`.
  - Never split a fused token. These stay whole: 这场, 这次, 该次, 每一辆, 头两次, 定义户, 另一条, 数码制式, 子公司, 首款, 头戴 (头戴-01), 不得人心, 大操大办, 国家级 and 多家. So do 遇袭-00, 事发-01, 停驶-01, 失联-01, 送院-00, 写道-01, 移除-01, 购自-01, 购入-01, 自制-01, 迁至-01, 改为-01, 回放-00 and 染疫-00.
  - Gold writes `-01` on most compounds and `-00` on some (染疫-00, 送院-00, 遇袭-00, 葬-00, 告吹-00, 回放-00, 一心-00). It wrote 罹难-01, 半倒-01, 适逢-01, 外宿-01, 收礼-01 and 着-01.
  - Idioms count as one predicate: 不 战而降 → 不战而降-01; 不治 身亡 → 不治身亡-01.
  - Recorded splits: 获批 → 批-01 (no ARG1 needed); 批予 → (批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient)); 售予 → 售-01; 设于 → 设-01 with :ARG3 the place; 于 X 设有 Y → (设-01 :ARG1 Y :ARG3 X); 水浸 → (浸-01 :ARG2 水); 不同 → 不同-01.
  - 启播 → (启-01 :ARG0 station :ARG1 (播-01 :aspect habitual)).
  - Recorded glues: 每 小时 → :frequency (每小时); 副 司长 → (副司长).
- Keep words in Chinese, exactly as written. Use no English concepts except the NE types and abstract concepts of the specification. Quantity units are Chinese words.
- Pronouns stay as their own word node, with person and number, even when you know the antecedent. 他 → `(s3t / 他 :refer-person 3rd :refer-number singular)`, and the same for 其, 她, 之, 您, 我 and 我们. Do not replace a pronoun with `person` or `thing`, and do not reuse the antecedent's variable for it.
- Indefinite 有 + noun as the subject (有 学校 强制 …, 有 学生 发 视频, 有 校 提供, 有 中学生 家长 投诉) → the noun with `:quant (sNx / 有)`. 有 is not a predicate here.
- Light verbs: 进行 + event noun → the noun is the predicate and 进行 is dropped. 进行 改组 → (改组-01 :ARG0 X); 再度 进行 改革 → (改革-01 :ARG1 X :mod (再度)). 有 + verb (有 自制 节目) → the verb (自制-01).
- Keep the verb of every clause. 收入 来自 X → (来自-01 :ARG0 (收入) :ARG1 X). Do not reduce it to (收入 :source X).
- Cleft 是…的: X 是 由 A 设计 … 的 一种 金币 → no identity-91. The verb is the root: (设计-01 :ARG0 A :ARG1 X …), and the other relative clauses hang on X. X 是 为了 Y → (identity-91 :ARG1 X :purpose Y).
- Change of state:
  - A 从 X 转型 为 Y → (转型-01 :ARG0 A :source X :end-state Y).
  - 改组 为 Y → (改组-01 :ARG1 thing :end-state Y).
  - 将 X 从 A 改为 B → (改为-01 :ARG1 X :ARG2 B :source A).
  - 对象 由 A 转移 为 B → (转移-01 :ARG1 对象 :ARG2 A :ARG3 B).
  - 降价 至 N → (降价-01 :ARG1 X :end-state money).
- Numbers:
  - Arabic digits are numbers: `:quant 173`. 半小时 → `:quant 0.5 :unit (小时)`.
  - Money amounts: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)). Gold wrote 14 万元 and 5.6 万元 as `:quant 14 :unit (万元)` and `:quant 5.6 :unit (万元)`, keeping 万元 as the unit.
  - A denomination that names a kind of coin or stamp is not a monetary-quantity. 3 美元 金币 → (金币 :quant 3 :unit (s1u / 美元)).
  - Prices are monetary-quantity. 定价 3,499 美元 → (装置 :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元)))).
  - Numbers written in Chinese characters stay as word nodes: 两天 → `:quant (s12q / 两)`. Classifier counts on nouns are digits: 两条 频道 → (频道 :quant 2 :unit (条)); 一份 心意 → (心意 :quant 1 :unit (份)). 二度 参加 → `:frequency 2`.
  - Approximators stay as words: 约 100 → `:quant (约 :op1 100)`.
  - 大部分 X, 一些 X → (X :mod (大部分)). 小 部分 X → (X :quant (部分 :mod (小))).
  - Put `:quant` and `:unit` directly on the noun: 一间 电视台 → (电视台 :quant 1 :unit (间)).
  - Earthquake magnitudes and intensities → seismic-quantity. 震级 达到 ML 7.2 级 → (达到-01 :ARG0 (震级) :ARG1 (seismic-quantity :quant 7.2 :unit (级))). 规模 达 7.0 以上 的 地震 → (地震 :mod (seismic-quantity :quant 7.0 :scale (以上))).
  - A count of events: 发生 7 次 地震 → (发生-01 :mod (frequency-quantity :quant 7 :unit (次))). Do not put :quant on 地震.
  - Temperatures: 3.3 度 → (度 :quant 3.3).
- Ordinals: 第二 辆 车 → (车 :ord (sNo / ordinal-entity :value 2 :unit (辆))). The ordinal-entity needs its own variable. Fused 首款 or 首次 → `:mod (首款)`.
- Materials: 银质, 铜质 and the like → `:material`. 银质 硬币 → (硬币 :material (银质)).
- Possession and parts:
  - X 的 Y, with X the owner → (Y :possessor X). Do not default to :possessor-of.
  - Part and whole: nest the locations as a chain. 卑诗省 大 温哥华 地区 的 列治文 → (city 列治文 :part-of (local-region 大温哥华地区 :part-of (province 卑诗省))). In zh-t0013 gold instead put the whole administrative chain in one name: 花莲 县 秀林 乡 和平 村 → (county :name (name :op1 "花莲" :op2 "县" :op3 "秀林" :op4 "乡" :op5 "和平" :op6 "村")). 台湾 花莲 县 近海 → (近海 :part-of (county "台湾" "花莲" "县")).
  - X 子公司 → (公司 :mod (子) :part X). A country's army: 以军 → (军队 :possessor (country "以色列")).
- Office holders and relations: write `have-org-role-91` and `have-rel-role-91` (gold uses -91, NOT the -92 of the specification), always with a variable. ARG1 is the holder, ARG2 the org or the other person, ARG3 the role.
  - A title before a name: 教宗 方济各 → (person :name … :ARG1-of (s3h / have-org-role-91 :ARG3 (s3x / 教宗))). 天主教 教宗 方济各 → add :ARG2 (religious-organization "天主教"). Do not attach the title with `:mod`.
  - 章建国 （ 即 章小蕙 之父 ） → (person :ARG1-of (have-rel-role-91 :ARG2 (person 章小蕙) :ARG3 (父))). 妻子 X → (X :ARG1-of (have-rel-role-91 :ARG2 husband :ARG4 (妻子))) in zh-t0013.
  - In zh-t0008 and zh-t0010 gold used have-rel-role-91 for a person working for an organization: 维基 新闻 记者 → (记者 :ARG1-of (have-rel-role-91 :ARG2 (newspaper "维基" "新闻"))).
- Modality (document level only): the conceiver is `author`. Write `(author :full-affirmative e)` for EVERY event, including events inside relative clauses.
  - Negated events (不, 没, 未, 未能, 并未, 无法, 非, 不应, 不可, 不能, 不要) get `:polarity -` and `(author :full-negative e)`. Gold used full-negative, not partial-negative, for 不 应 受到 (zh-t0014).
  - 无意 X → no polarity on X: 无意-01 is itself the predicate (ARG0 the subject).
  - 可能 and 似乎 → `(author :neutral-affirmative e)`. For 可以 (permission), gold zh-t0014 kept full-affirmative.
  - 难以, 难 and 难得 X → `(author :partial-negative X)`, or :polarity - on X (gold zh-t0013 and zh-t0015 used 保暖-01 :polarity -).
  - 应, 要, 会, 只能, 必须, 已, 仍 and 才能 stay as `:mod` words, or are dropped.
  - Modal and temporal triples always name an EVENT variable.
- Temporal group. Gold chains the events of a sentence. Do NOT link every event to document-creation-time.
  - Link the sentence's main EVENT directly: `(document-creation-time :before s9x)` for past events. NEVER write `(document-creation-time :before <date-entity>)`: both runs of zh-t0013 did this, and it was wrong. The date-entity is not linked at all.
  - Link every other event of the sentence to the main event or to a neighbour: `(s1b :overlap s1x)`, or `(s9x4 :before s9x10)` for an earlier event. For X 后 Y write `(X :after Y)`. For 期间 X → `(期间node :contained event)`.
  - Past events: :before. Present states: `(present-reference :overlap e)`. Generic statements: `(present-reference :overlap e)`. Never write `root :depends-on`.
  - 同年, 当年 or 同时 referring to a date already in the sentence → reuse that date variable: `:temporal s6d`.
- Coreference: link only clearly identical mentions of the central participants (the main named person, the main named organization, the main product). Gold was very sparse: zh-t0014 had none, and zh-t0015 had four. Do NOT chain generic nouns that recur (学生, 学校, 校服, 神父, 上帝, 教会, 地震, 寒潮), and do not chain places.
  - Link each mention to the PREVIOUS mention, as a chain.
  - Never link different entities, never link `name` nodes, and never link a node to itself.
- Predicates: look up Chinese predicates before writing a sense.
  - Recorded senses: 贴出-01, 捐出-01, 刻有-01, 批准-01, 有限-01, 困难-01, 运-02, 离-02, 作为-02, 设-01, 讲-01, 无意-01, 有利于-01, 称-02, 表示-01, 指出-01, 宣布-01, 称为-01, 估计-01, 承认-01, 来自-01, 居-02, 用于-01, 事发-01, 追溯-02, 处于-01, 限制-02, 落地-01, 加入-02, 发展-05, 属-02 (aspect state), 收费-01, 想-01 (想 办法, in gold), 相同-01, 一样-01, 开考-01, 发挥-01, 落下-01, 重考-01, 导致-01, 配有-01 (ARG1 the device, ARG2 the part), 批评-01, 适逢-01, 发出-01, 至-02, 决定-01 (做出 决定 → 决定-01) and 吸引-01.
  - 刻有: 硬币 正面 刻有 X → (刻有-01 :ARG1 (硬币) :ARG2 X :place (正面) :aspect state).
  - 限于: X 限于 Y → (限于-01 :ARG0 X :ARG1 Y). 限于 X 以内 广播 → (限于-02 :ARG0 station :ARG1 (以内 :op1 X) :ARG2 (广播-01)).
  - 满足 条款 → (满足-01 :ARG2 条款). 告吹 → (告吹-00 :ARG0 计划). 包括-01: ARG0 the whole, ARG1 the parts.
  - 需要 + verb → (需要-01 :ARG1 verb). 发生-01: the event is ARG1. 视 X 为 Y → 视-01 (ARG1 X, ARG2 Y).
  - 允许-01: ARG1 the action allowed (gold zh-t0014: (允许-01 :ARG1 (祝福-01 :ARG0 神父 …))).
  - 要求 someone to do something → 要求-02 (ARG0 the asker, ARG1 the askee, ARG2 the action). 要求-01 is for asking for a thing.
  - 提醒 and 通知 used as verbs → 提醒-01 (ARG0, ARG1 the one reminded, ARG2 the action) and 通知-01. As nouns (发出 提醒, 下达 通知) → bare 提醒 and 通知.
  - X 位于 Y → (have-place-91 :ARG1 X :ARG2 Y) in zh-t0013.
- Event nouns:
  - 援助-01, 救援-01, 行动-01, 裁决-01, 解放-01, 倡议-01, 政变-01, 袭击-01, 进攻-01, 服务-01, 安排-01, 关注-01 (引发 广泛 关注) and 授权-01 (when it is a verb) get `-01`.
  - These stay bare: 授权 (as a noun, 获得 授权), 申请, 争议, 计划 (as a noun), 限制 (as a noun) and 考究.
  - 收费 X → (X :mod (收费-01 :aspect state)). 起步 阶段 → (阶段 :temporal-of (起步-01)). 本地 制作 → (制作-01 :place (本地)).
- Property predication: an adjective is itself the event, never have-mod-91. Degree words go on `:degree` as word nodes. 最X → (have-degree-91 :ARG1 thing :ARG2 (X) :ARG3 (最)).
- Possession and existence:
  - 有 / 拥有 / 具有 meaning "has" → have-91 (ARG1 the possessor, ARG2 the thing). Never write 有-03.
  - 在 X 有 Y, with X a location: gold used have-91. Y is ARG2, the owner (if any) is ARG1, and X goes on :place.
  - 缅甸 有 N 人 需要 援助 → drop 有.
  - 没有 新 产品 发布 → (发布-01 :polarity -).
- Subsets and lists:
  - X、Y 等 Z → (Z :example (and :op1 X :op2 Y)), with no node for 等. Gold did this in four documents, including 张维倩 等 28 位 议员 → (议员 :quant 28 :example (person 张维倩)).
  - 其中 / 中, picking a subset → include-91 (ARG1 the subset, ARG2 the whole).
  - 特别 是 X → :example X.
- Distributive coordination: 韩语 及 越南语 节目 时段 → (and :op1 (时段 :mod 节目 :medium 韩语) :op2 (时段 :mod 节目 :medium 越南语)). Alternatives (可 以 A、B 和 C 接收) → `or`.
- Relative-like trailing clauses: a clause that describes the object attaches to the object, not to a new `and` op.
  - 播放 三套 电视剧 ， 主要 购自 X → (电视剧 :ARG1-of (购自-01 :ARG2 X :mod 主要)).
  - 设有 两条 频道 ， 分别 是 A 和 B → (频道 :ARG1-of (identity-91 :ARG2 (and A B))).
- Coordinated subjects: X 联同 Y 宣布 … → (宣布-01 :ARG0 (and :op1 X :op2 Y)). Two clauses announced → `:ARG1 (and …)`. 斥资 X 收购 Y → (斥资-01 :ARG1 (收购-01) :ARG2 money).
- Speech: indirect speech → (表示-01 :ARG1 content). A direct quotation in “ ” after 表示 or 称 → also :ARG1 content, in zh-t0013 gold.
- Sources: 根据 X → (main :ARG1-of (have-source-91 :ARG2 X)); gold zh-t0014 used :place X instead. 据 X 显示 → (显示-01 :ARG0 X).
- Instruments and media:
  - 以 X 语言 广播 → :medium language. 以 单一 讯号 覆盖 → :medium. 在 X 系统 播放 → :medium 系统.
  - 以 X 技术 引入 → :instrument. 以 N 元 收购 → :instrument money.
- Times:
  - Gregorian dates → date-entity. Never invent a year. Clock times have no leading zeros and keep the seconds: 7 时 58 分 18 秒 → `:time (s3h / h7m58s18)`; 11 时 45 分 → h11m45. 每晚 7 : 30 → (rate-entity-91 :ARG2 (s7d / date-entity :time (s7t / h19m30))).
  - 上午 / 下午 next to a time → `:mod (上午)` on the event, not :dayperiod.
  - Weekday plus a time → one date-entity. Eras → `:era`.
  - 今后, 当时, 当年, 现时, 此前, 近年, 同时, 随后, 后来, 今年, 今日, 次年, 近期, 过去 and 不久 → `:temporal (word)`.
  - X 后 → (后 :op1 X). X 时 → (时 :op1 X). X 内 → (内 :op1 X). X 期间 → (期间 :op1 X). 截至 DATE → (截至 :op1 date). 随着 X → :temporal (随着 :op1 X).
  - 工作日 节目 长度 为 一 小时 → (identity-91 :ARG1 (长度 :duration-of 节目) :ARG2 (temporal-quantity …) :temporal (工作日)).
- Copulas and appositions:
  - 是, 为, 即 and 系 → identity-91 (ARG1 X, ARG2 Y). 主要 服务 语言 为 A 和 B → (identity-91 :ARG1 (语言 :medium-of 服务-01 :mod 主要) :ARG2 (and A B)).
  - Appositions: (X :ARG1-of (identity-91 :ARG2 Y)). 温哥华 华裔 商人 冯永发 → (person :ARG1-of (identity-91 :ARG2 (商人 :mod 华裔 :place city))). A foreign name in parentheses → a second person node in an apposition: 费尔南德斯 （ Víctor Manuel Fernández ） → (person "费尔南德斯" :ARG1-of (identity-91 :ARG2 (person :name (name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández")))).
  - 节目 《X》 → (show :name … :ARG1-of (identity-91 :ARG2 (节目 …))).
  - 简称 X → (org :ARG1-of (简称-01 :ARG2 (X))).
- Discourse connectives:
  - Inline 因, 因为 and 受 X 影响 而 Y → `:cause` on the main event: (封闭-01 :cause (影响-01 :ARG0 地震)); (停驶-01 … :cause (适逢-01 …)). Gold did this in zh-t0013 and zh-t0014.
  - 因此, 有见于 and 令 X 得以 → have-reason-91 (ARG1 the result, ARG2 the cause). When 导致 is written as a verb, keep (导致-01 :ARG0 X :ARG1 Y).
  - When a sentence ends with "… 因此 Y", have-reason-91 is the ROOT, with ARG1 Y and ARG2 (and …) of all the preceding clauses. Its opening 然而 is dropped.
  - 但, 但是, 然而 and 虽然…但 → but-91 (ARG1 the first clause, ARG2 the contrast). A sentence that BEGINS with 不过 or 但 → (but-91 :ARG2 the whole sentence), with no ARG1.
  - A sentence that begins with 例如 → (have-example-91 :ARG2 the whole sentence).
  - X，而 Y 则 Z, with contrasting subjects → contrast-91. Contrasting clauses inside reported content (A 是 …，而 B 不 应 …; X 不是 罪，但 Y 是) → contrast-91 in zh-t0014. A clause that merely adds a further feature → just another op of `and`. Parallel 并, 另外 and lists → `and`.
  - 不是 X 而是 Y → and-but. 尽管 X → `:concession`. 除了 X 外, 还/亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 于是, 然后, 随即 and 随后 linking a sequence of separate actions → consecutive. When the first clause only states a cause or a setting (因 …，A 停驶，后续 B 启动), use `and` with the cause on :cause.
  - 以, 以便 and 为了 → `:purpose`, attached to the event the purpose belongs to. 计划 X ， 以 Y → (计划-01 :purpose Y).
  - 通过 X 来 Y → (Y :manner X). 必须 X 才能 Y → (Y :condition X). 在 某些 情况 下 → `:condition (情况 :mod 某些)`.
- Named entities: include the type word that is part of the name, with one `:opN` per space-separated token: "列治文" "时代坊" "商场". A name written as ONE token stays ONE op: 中横公路 → :op1 "中横公路"; 苏花改 → :op1 "苏花改". Do not cut it into "中横" "公路".
  - Leave out punctuation tokens: 詹姆斯 · 巴顿 · 朗埃克 → :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克".
  - A model or brand name + its generic noun forms one product name: M2 处理器 → "M2" "处理器"; 连花清瘟 胶囊 → "连花清瘟" "胶囊".
  - A place word inside a name that belongs to another entity → `:place`. 中国 中央 电视台 → (company "中央" "电视台" :place (country "中国")). City bureaus: 广州 市 教育局, 泉州 教育局 → (教育局 :place (city "广州")), with no name on 教育局.
  - An abbreviation in parentheses: gold uses an apposition, (org :ARG1-of (identity-91 :ARG2 (organization "CRTC"))), or one name with an extra op ("联合国" "UN").
  - Do not invent a country or province.
- NE type choices:
  - Persons → `person` (gold zh-t0014). Gold zh-t0013 used individual-person. 阿耀 （ 化名 ） → (person :name … :mod (化名)).
  - Armies → military or armed-organization.
  - 政府, 国会, 铸币局 → government-organization with the word as the name. A country goes on with :mod: 中国 政府 → (government-organization "政府" :mod (country "中国")).
  - The UN and its organs → international-organization. TV stations and companies → company. 维基 新闻 → newspaper. Named programmes and channels → broadcast-program. 圣诞 and 元旦 → festival. Languages → language, attached by `:medium`. Named earthquakes (恒春 地震) → earthquake. Railway lines → railway-line, roads → road.
  - 中国 → country. 台湾 and 中国 大陆 → country-region in earlier documents, region in zh-t0013. 香港 → city. 广东 → province. 梵蒂冈 → country.
- Adverbs:
  - `:mod` words: 也, 亦, 又, 都, 均, 仍, 仍然, 已经, 还, 只, 仅, 曾, 原, 重新, 再次, 遂, 一直, 主要, 重点, 分别, 全面, 一度, 旗下, 陆续, 最后, 同样 and 通常.
  - `:manner`: 逐步, 逐渐, 相继, 轮流, 集中, 直接, 亲 and 适度.
  - `:frequency`: 每天. `:extent`: 大幅, 广泛.
  - 为 X (for someone) → `:affectee X`.
- Aspect:
  - `habitual`: customs, rules and policies stated generally (允许 / 要求 / 强制 in guidelines, what the church teaches), what stations broadcast regularly, and 播-01 under 启.
  - `state`: identity-91, have-91, exist-91, have-place-91, 来自, 认为, 限于, 属, 讲 (a language), 操 (a language), 收费 used as a modifier, 设有, 刻有 and descriptions of what an object carries (搭载, 配有, 配置).
  - `performance`: single completed past actions: 设-01 of a headquarters in gold, 创办, 获, 批, 迁至, 改组, 发布, 宣布, and 发行 under a past 授权.
  - `process`: an event under a plan, an application or a purpose that is not completed (售 under 计划, 创办 under 申请, 收购 under 宣布 斥资, 放弃 under 无意, 播放 under 不 允许, 捐出 under 宣布).
  - `endeavor`: 计划 itself, and actions begun but not completed.
  - `activity`: ongoing processes (持续, 行驶, 运送, 维持, and an event that a 时 clause hangs on, such as 地震 发生 时).

The practice material is given to you in 5 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 8 (zh-t0016)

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
(s1m / multi-sentence
    :snt1 (s1a / and
        :op1 (s1z / 重创-01
            :ARG0 (s1r / 暴雨)
            :ARG1 (s1x / and
                :op1 (s1h / city
                    :name (s1n / name :op1 "香港"))
                :op2 (s1s / city
                    :name (s1n2 / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1c / 出现-01
            :ARG0 (s1d / 多地)
            :ARG1 (s1y / and
                :op1 (s1w / 浸-01
                    :ARG2 (s1sw / 水))
                :op2 (s1q / 倾泻-01
                    :ARG1 (s1sl / 山泥)))
            :aspect performance))
    :snt2 (s1a2 / and
        :op1 (s1g / 启动-01
            :ARG0 s1h
            :ARG1 (s1e / 情况
                :mod (s1j / 极端)
                :duration (s1t / temporal-quantity
                    :quant 16
                    :unit (s1u / 小时)))
            :aspect performance)
        :op2 (s1f / 形容-01
            :ARG0 (s1q2 / 当局)
            :ARG1 (s1yr / 雨势)
            :ARG2 (s1wu / 遇-01
                :ARG1 (s1yu / 雨)
                :frequency (s1fy / temporal-quantity
                    :quant (s1wb / 五百)
                    :unit (s1yn / 年)))
            :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2g / 降-03
        :ARG1 (s2r / 暴雨)
        :mod (s2pu / 普遍)
        :place (s2q / 区
            :mod (s2ge / 各)
            :part-of (s2h / city
                :name (s2n / name :op1 "香港")))
        :temporal (s2d / date-entity :day 7)
        :cause (s2y / 影响-01
            :ARG0 (s2c / 云带
                :mod (s2z / 残留)
                :source (s2s / natural-disaster
                    :name (s2n0 / name :op1 "海葵")))
            :aspect performance)
        :aspect performance)
    :op2 (s2e / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2and / and
            :op1 (s2dt / 大堂
                :part-of (s2st / station
                    :name (s2sn / name :op1 "黄大仙")
                    :mod (s2mt / 港铁)))
            :op2 (s2yt / 月台
                :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3b / building
            :name (s3n / name :op1 "黄大仙" :op2 "中心")
            :mod (s3j / 邻近))
        :ARG2 (s3r / 重灾区
            :mod (s3ot / 另)
            :quant 1)
        :aspect state)
    :op2 (s3e / 淹没-01
        :ARG1 (s3ca / 餐厅
            :place (s3dx / 底层
                :mod (s3dy / 地下)))
        :temporal (s3d / date-entity :day 8)
        :aspect performance)
    :op3 (s3g / 浸泡-01
        :ARG0 (s3hw / 洪水)
        :ARG1 (s3es / 电梯
            :mod (s3fs / 扶手))
        :aspect activity)
    :op4 (s3f / 漂浮-01
        :ARG0 (s3z / 杂物
            :example (s3zt / 桌椅))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4p / 暂停-01
        :ARG1 (s4s / 服务-01
            :ARG0 (s4ba / and
                :op1 (s4b / 巴士)
                :op2 (s4t / 电车))
            :mod (s4al / 几乎)
            :mod (s4ao / 所有)
            :place (s4h / city
                :name (s4hn / name :op1 "香港")))
        :duration (s4du / temporal-quantity
            :quant (s4sh / 数)
            :unit (s4u / 小时))
        :aspect performance)
    :op2 (s4r / 恢复-01
        :ARG0 s4s
        :temporal (s4d / 下午)
        :aspect performance)
    :op3 (s4xq / 需要-01
        :ARG1 (s4x / 关闭-01
            :ARG1 (s4ps / 站点
                :mod (s4mt / 港铁)
                :quant (s4mg / 多个))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5o / government-organization
            :name (s5n / name :op1 "天文台")
            :mod (s5j / 机构
                :mod (s5q / 气象)))
        :ARG1 (s5sg / 信号
            :mod (s5w / 警告
                :mod (s5r / 暴雨)
                :mod (s5ba / and
                    :op1 (s5y / 黄色)
                    :op2 (s5rd / 红色)
                    :op3 (s5bl / 黑色
                        :mod (s5hd / have-degree-91
                            :ARG1 (s5lv / 级别)
                            :ARG2 (s5gao / 高)
                            :ARG3 (s5zui / 最))))))
        :temporal (s5ti / 内
            :op1 (s5tq / temporal-quantity
                :quant 2
                :unit (s5hu / 小时)))
        :manner (s5xj / 相继)
        :aspect performance)
    :op2 (s5wd / 维持-01
        :ARG1 (s5hy / 雨
            :mod (s5hei / 黑))
        :duration (s5mt / more-than
            :op1 (s5t / temporal-quantity
                :quant 16
                :unit (s5tu / 小时)))
        :aspect activity))

# ::snt 6
# sentence level graph:
(s6m / multi-sentence
    :snt1 (s6a / and
        :op1 (s6q / 启动-01
            :ARG0 (s6g / 政府)
            :ARG1 (s6qj / 情况
                :mod (s6j / 极端))
            :mod (s6yu / 又)
            :mod (s6sh / 首次)
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG0 (s6xs / 学校
                :mod (s6qg / 全港))
            :aspect performance)
        :op3 (s6n / 需要-01
            :polarity -
            :ARG1 (s6w / 上班-00
                :ARG0 (s6zs / 上班族
                    :mod (s6dp / 大部分)))
            :aspect state))
    :snt2 (s6c / and
        :op1 (s6u / 指-02
            :ARG0 (s6og / government-organization
                :name (s6on / name :op1 "医管局")
                :mod (s6oj / 机构
                    :mod (s6pk / 公立)
                    :mod (s6ym / 医疗)))
            :ARG1 (s6v / 受伤-00
                :ARG1 (s6pp / 人
                    :quant 110)
                :cause (s6rr / 暴雨)
                :temporal (s6dd / date-entity
                    :weekday "星期五"
                    :dayperiod "下午")
                :aspect performance)
            :aspect performance)
        :op2 (s6sy / 送院-00
            :ARG1 s6pp
            :aspect performance)
        :op3 (s6hh / 严重-01
            :ARG1 (s6qq / 情况
                :possessor (s6pa / 人
                    :quant 4))
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7c / 创下-01
    :ARG0 (s7l / 录得-01
        :ARG0 (s7o / government-organization
            :name (s7on / name :op1 "天文台"))
        :ARG1 (s7rf / 雨量
            :quant 158.1
            :unit (s7mm / 毫米)
            :frequency (s7mh / 每小时))
        :temporal (s7d / date-entity
            :weekday "星期四"
            :dayperiod "晚"
            :time (s7t / h23m00))
        :aspect performance)
    :ARG1 (s7zg / 最高
        :temporal (s7lw / 以来
            :op1 (s7yr / date-entity :year 1884)))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 影响-01
        :ARG0 (s8r / 暴雨)
        :ARG1 (s8c / city
            :name (s8cn / name :op1 "深圳")
            :mod (s8g / 一河之隔))
        :mod (s8tx / 同样)
        :aspect performance)
    :op2 (s8w / 遭遇-01
        :ARG0 (s8ck / 出入口
            :part-of (s8st / station
                :name (s8sn / name :op1 "深圳" :op2 "火车站")))
        :ARG1 (s8j / 浸-01
            :ARG2 (s8sw / 水))
        :mod (s8tx2 / 同样)
        :aspect performance)
    :op3 (s8wy / 位于-01
        :ARG1 s8st
        :ARG2 (s8lh / city
            :name (s8lhn / name :op1 "罗湖"))
        :aspect state)
    :op4 (s8kn / 困-01
        :ARG1 (s8pp / 人
            :quant (s8ya / 约
                :op1 (s8yb / 一百)))
        :ARG2 (s8nei / 内
            :op1 s8st)
        :aspect performance)
    :op5 (s8ts / 停驶-00
        :ARG1 (s8lc / 列车
            :source s8c
            :ARG1-of (s8kw / 开往-00
                :ARG2 (s8mdy / 多地)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9l / 录得-01
        :ARG1 (s9rf / 降雨量
            :quant 465.5
            :unit (s9mm / 毫米)
            :duration (s9t / temporal-quantity
                :quant 12
                :unit (s9u / 小时)))
        :temporal (s9d / date-entity :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 (s9dd / 当地)
        :ARG1 (s9x / 新高
            :temporal (s9lw / 以来
                :op1 (s9j / 纪录)))
        :mod (s9tx / 同样)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 表示-01
        :ARG0 (s10c / city
            :name (s10cn / name :op1 "深圳"))
        :ARG1 (s10k / 开始-01
            :ARG1 (s10p / 排洪-01
                :ARG0 s10c)
            :temporal (s10t / date-entity
                :time (s10h / h00m15))
            :aspect performance)
        :temporal (s10w / date-entity
            :weekday "星期五"
            :dayperiod "午夜")
        :aspect performance)
    :op2 (s10j / 加大-01
        :ARG0 s10c
        :ARG1 (s10l / 流量
            :mod (s10pq / 排洪-01))
        :temporal (s10aft / 后
            :op1 (s10q / temporal-quantity
                :quant (s10sa / 三)
                :unit (s10xs / 小时)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 预告-01
        :ARG0 (s11g2 / 港府)
        :ARG1 (s11pd / 排洪-01
            :temporal (s11zl / date-entity
                :time (s11h0 / h00m00)))
        :temporal (s11dt / date-entity
            :day 7
            :time (s11h2 / h23m44))
        :aspect performance)
    :op2 (s11z / 指-02
        :ARG0 (s11off / 官员)
        :ARG1 (s11ti / 提早-01
            :ARG1 (s11jj / 接获-01
                :ARG1 (s11tz / 通知
                    :source (s11c / city
                        :name (s11cn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11mn / temporal-quantity
                :quant 45
                :unit (s11mu / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG0 s11g2
        :ARG1 (s11bm / 部门
            :mod (s11ge / 各))
        :ARG2 (s11zb / 准备-01
            :ARG0 s11bm)
        :aspect performance)
    :op4 (s11bb / 表示-01
        :ARG0 s11g2
        :ARG1 (s11gx / 关系-00
            :polarity -
            :ARG1 (s11and / and
                :op1 (s11wa / 浸-01
                    :ARG1 (s11dq / 区
                        :quant (s11dqq / 多))
                    :ARG2 (s11sh / 水))
                :op2 (s11pl / 排洪-01))
            :mod (s11zz / 直接)
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12z / and
    :op1 (s12a / 形容-01
        :ARG0 (s12g / 港府)
        :ARG1 (s12y / 雨势
            :possessor (s12h / city
                :name (s12hn / name :op1 "香港")))
        :ARG2 (s12w / 遇-01
            :ARG1 (s12rr / 雨)
            :frequency (s12f / temporal-quantity
                :quant (s12wb / 五百)
                :unit (s12yr / 年)))
        :aspect performance)
    :op2 (s12e / 达到-01
        :ARG0 (s12p / 概率
            :quant 0.002)
        :ARG1 (s12rs / 雨势
            :mod (s12ru / 如此))
        :frequency (s12eh / 每年)
        :aspect performance)
    :op3 (s12jj / 记载-01
        :ARG1 (s12ry / 雨量)
        :mod (s12gw / 过往)
        :aspect state)
    :op4 (s12tt / 提早-01
        :ARG1 (s12yy / 应对-01
            :ARG0 s12g)
        :extent (s12dh / 大幅)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13p / person
        :name (s13pn / name :op1 "陈国基")
        :ARG1-of (have-org-role-92
            :ARG2 (s13o / government-organization
                :name (s13on / name :op1 "政务司"))
            :ARG3 (s13jz / 司长)))
    :ARG1 (s13w / and
        :op1 (s13d / have-degree-91
            :ARG1 (s13ry / 雨势)
            :ARG2 (s13da / 大)
            :ARG3 (s13fc / 非常))
        :op2 (s13tt / 提及-01
            :ARG0 (s13tg / 同事))
        :op3 (s13i / identity-91
            :ARG1 s13ry
            :ARG2 (s13yi / 遇-01
                :ARG1 (s13yu2 / 雨)
                :frequency (s13fs / temporal-quantity
                    :quant (s13wu / 五百)
                    :unit (s13ny / 年)))
            :aspect state)
        :op4 (s13kd / and
            :op1 (s13yd / 大-00
                :ARG1 s13yu2
                :aspect state)
            :op2 (s13tu / 突然-00
                :ARG1 s13yu2
                :aspect state))
        :op5 (s13ck / 预测-01
            :ARG1 (s13cx / 程度
                :mod (s13lw / 低))
            :aspect state)
        :op6 (s13yz / 应对-01
            :polarity -
            :ARG0 (s13wo / 我们
                :refer-person 1st
                :refer-number plural)
            :ARG1 (s13tf / 台风
                :name (s13tfn / name :op1 "苏拉")
                :temporal (s13pr / 之前))
            :manner (s13ban / 般)
            :aspect performance)
        :op7 (s13tz / 提早-01
            :ARG1 (s13yt / 预告-01
                :ARG0 s13wo)
            :extent (s13dh2 / 大幅)
            :aspect performance)
        :quote s13s))

# ::snt 14
# sentence level graph:
(s14m / multi-sentence
    :snt1 (s14a / and
        :op1 (s14bj / 宣布-01
            :ARG0 (s14g / 政府)
            :ARG1 (s14qd / 启动-01
                :ARG1 (s14zt / 状况
                    :mod (s14jd / 极端))
                :aspect performance)
            :temporal (s14sd / date-entity
                :dayperiod "清晨"
                :time (s14hh / h05m30))
            :aspect performance)
        :op2 (s14yq / 要求-01
            :ARG0 s14g
            :ARG1 (s14xx / 学校
                :mod (s14sq / 所有))
            :ARG2 (s14tk / 停课-01
                :ARG0 s14xx
                :aspect performance)
            :aspect process)
        :op3 (s14hz / 呼吁-01
            :ARG0 s14g
            :ARG1 (s14gz / 雇主)
            :ARG2 (s14ck / 参考-01
                :ARG0 s14gz
                :ARG1 (s14tf / 情况
                    :mod (s14tt / 台风))
                :ARG2 (s14an / 安排-01
                    :ARG1 (s14wk / 工作
                        :mod (s14fl / 弹性)))
                :aspect process)
            :aspect performance)
        :op4 (s14fa / 发出-01
            :ARG0 s14g
            :ARG1 (s14yz / 指引)
            :temporal (s14dz / date-entity
                :dayperiod "早上"
                :time (s14h7 / h07m00))
            :aspect performance)
        :op5 (s14zz / 指-02
            :ARG0 s14yz
            :ARG1 (s14yy / 要求-01
                :ARG0 s14yz
                :polarity -
                :ARG1 (s14rt / 返回-00
                    :ARG0 (s14rq / 雇员
                        :mod (s14rr / 人员
                            :mod (s14ny / 必要)))
                    :ARG2 (s14dd / 地点
                        :mod (s14ww / 工作))
                    :aspect performance)
                :aspect process)
            :aspect performance))
    :snt2 (s14c / and
        :op1 (s14ex / 解释-01
            :ARG0 (s14d / 当局)
            :ARG1 (s14ii / identity-91
                :ARG1 s14yz
                :ARG2 (s14zl / 资料
                    :mod (s14bc / 补充))
                :aspect state)
            :aspect performance)
        :op2 (s14zhi / 指-02
            :ARG0 s14d
            :ARG1 (s14jz / 行之有效-00
                :ARG1 (s14jq / 机制)
                :aspect state)
            :aspect performance)
        :op3 (s14hu / 回应-01
            :polarity -
            :ARG0 s14d
            :ARG1 (s14uk / umr-unknown)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15u / 使用-01
        :polarity -
        :ARG1 (s15sy / 系统
            :mod (s15jn / 紧急)
            :mod (s15ds / 短讯)
            :ARG1-of (s15db / 搭建-01
                :ARG2 (s15mq / monetary-quantity
                    :quant 150000000
                    :unit (s15gw / 港元))))
        :temporal (s15bx / 暴雨)
        :aspect performance)
    :op2 (s15s / 说-01
        :ARG0 (s15p / person
            :name (s15pn / name :op1 "卓永兴")
            :ARG1-of (have-org-role-92
                :ARG2 (s15o / government-organization
                    :name (s15on / name :op1 "政务司"))
                :ARG3 (s15jj / 副司长)))
        :ARG1 (s15ak / 认为-01
            :ARG0 (s15me / thing
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15zh / 知道-01
                :ARG0 (s15gg / 公众
                    :mod (s15qq / 清醒)
                    :mod (s15aa / 所有))
                :ARG1 (s15xy / 下-01
                    :ARG1 (s15bb / 暴雨))
                :aspect state)
            :aspect state)
        :aspect performance)
    :op3 (s15hr / have-reason-91
        :ARG1 (s15bq / 必要-00
            :polarity -
            :ARG1 (s15kz / 发信-00
                :ARG0 s15sy
                :ARG1 (s15bj / 情况
                    :mod (s15mm / 明显)
                    :mod (s15qj / 如此))
                :ARG2 (s15cz / 市民)
                :aspect process)
            :aspect state)
        :ARG2 s15zh))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1z)
        (s1z :overlap s1c)
        (s1z :overlap s1g)
        (s1g :overlap s1f)
        (document-creation-time :before s2g)
        (s2g :overlap s2e)
        (s2g :overlap s2y)
        (document-creation-time :before s3e)
        (s3e :overlap s3g)
        (s3e :overlap s3f)
        (document-creation-time :before s4p)
        (s4p :overlap s4r)
        (s4p :overlap s4xq)
        (document-creation-time :before s5f)
        (s5f :overlap s5wd)
        (document-creation-time :before s6q)
        (s6q :overlap s6t)
        (s6q :overlap s6n)
        (document-creation-time :before s6u)
        (s6u :overlap s6sy)
        (document-creation-time :before s7c)
        (s7c :overlap s7l)
        (document-creation-time :before s8y)
        (s8y :overlap s8w)
        (s8w :overlap s8kn)
        (s8kn :overlap s8ts)
        (document-creation-time :before s9l)
        (s9l :overlap s9c)
        (document-creation-time :before s10b)
        (s10b :overlap s10k)
        (s10b :overlap s10j)
        (document-creation-time :before s11y)
        (s11y :overlap s11z)
        (s11y :overlap s11lk)
        (s11y :overlap s11bb)
        (document-creation-time :before s12a)
        (s12a :overlap s12e)
        (s12a :overlap s12tt)
        (document-creation-time :before s13s)
        (s13s :overlap s13ck)
        (s13s :overlap s13tz)
        (document-creation-time :before s14bj)
        (s14bj :overlap s14yq)
        (s14bj :overlap s14hz)
        (s14bj :overlap s14fa)
        (document-creation-time :before s14ex)
        (s14ex :overlap s14hu)
        (document-creation-time :before s15s)
        (s15s :overlap s15hr))
    :modal ((root :modal author)
        (author :full-affirmative s1z)
        (author :full-affirmative s1c)
        (author :full-affirmative s1w)
        (author :full-affirmative s1q)
        (author :full-affirmative s1g)
        (author :full-affirmative s1f)
        (author :full-affirmative s2g)
        (author :full-affirmative s2y)
        (author :full-affirmative s2e)
        (author :full-affirmative s3i)
        (author :full-affirmative s3e)
        (author :full-affirmative s3g)
        (author :full-affirmative s3f)
        (author :full-affirmative s4p)
        (author :full-affirmative s4s)
        (author :full-affirmative s4r)
        (author :full-affirmative s4xq)
        (author :full-affirmative s4x)
        (author :full-affirmative s5f)
        (author :full-affirmative s5wd)
        (author :full-affirmative s6q)
        (author :full-negative s6n)
        (author :full-affirmative s6t)
        (author :full-affirmative s6u)
        (author :full-affirmative s6v)
        (author :full-affirmative s6sy)
        (author :full-affirmative s6hh)
        (author :full-affirmative s7c)
        (author :full-affirmative s7l)
        (author :full-affirmative s8y)
        (author :full-affirmative s8w)
        (author :full-affirmative s8j)
        (author :full-affirmative s8wy)
        (author :full-affirmative s8kn)
        (author :full-affirmative s8ts)
        (author :full-affirmative s9l)
        (author :full-affirmative s9c)
        (author :full-affirmative s10b)
        (author :full-affirmative s10k)
        (author :full-affirmative s10j)
        (author :full-affirmative s11y)
        (author :full-affirmative s11z)
        (author :full-affirmative s11ti)
        (author :full-affirmative s11jj)
        (author :full-affirmative s11lk)
        (author :full-affirmative s11bb)
        (author :full-negative s11gx)
        (author :full-affirmative s12a)
        (author :full-affirmative s12w)
        (author :full-affirmative s12e)
        (author :full-affirmative s12jj)
        (author :partial-negative s12tt)
        (author :full-affirmative s12yy)
        (author :full-affirmative s13s)
        (author :full-affirmative s13tt)
        (author :full-affirmative s13i)
        (author :full-affirmative s13yd)
        (author :full-affirmative s13tu)
        (author :full-affirmative s13d)
        (author :full-affirmative s13ck)
        (author :full-negative s13yz)
        (author :full-affirmative s13tz)
        (author :full-affirmative s13yt)
        (author :full-affirmative s14bj)
        (author :full-affirmative s14qd)
        (author :full-affirmative s14yq)
        (author :full-affirmative s14tk)
        (author :full-affirmative s14hz)
        (author :full-affirmative s14ck)
        (author :full-affirmative s14an)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14zz)
        (author :full-negative s14yy)
        (author :full-affirmative s14rt)
        (author :full-affirmative s14ex)
        (author :full-affirmative s14ii)
        (author :full-affirmative s14zhi)
        (author :full-affirmative s14jz)
        (author :full-negative s14hu)
        (author :full-negative s15u)
        (author :full-affirmative s15s)
        (author :full-affirmative s15ak)
        (author :full-affirmative s15zh)
        (author :full-negative s15bq)
        (author :full-affirmative s15kz)
        (author :full-affirmative s15hr))
    :coref ((s1s :same-entity s8c)
        (s8c :same-entity s10c)
        (s10c :same-entity s11c)
        (s1h :same-entity s2h)
        (s2h :same-entity s4h)
        (s4h :same-entity s12h)
        (s1q2 :same-entity s6g)
        (s6g :same-entity s11g2)
        (s11g2 :same-entity s12g)
        (s12g :same-entity s14g)
        (s14g :same-entity s14d)
        (s5o :same-entity s7o)
        (s1yr :same-entity s12y)
        (s12y :same-entity s13ry)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1m / multi-sentence
    :snt1 (s1a / and
        :op1 (s1c / 重创-01
            :ARG0 (s1b / 暴雨)
            :ARG1 (s1x / and
                :op1 (s1h / city
                    :name (s1n / name :op1 "香港"))
                :op2 (s1sz / city
                    :name (s1n2 / name :op1 "深圳")))
            :aspect performance)
        :op2 (s1o / 出现-01
            :ARG0 (s1dd / 多地)
            :ARG1 (s1y / and
                :op1 (s1j / 浸-01
                    :ARG2 (s1w / 水)
                    :aspect performance)
                :op2 (s1ps / 倾泻-01
                    :ARG1 (s1sn / 山泥)
                    :aspect performance))
            :aspect performance))
    :snt2 (s1yy / and
        :op1 (s1q / 启动-01
            :ARG0 s1h
            :ARG1 (s1e / 情况
                :mod (s1ej / 极端))
            :duration (s1d / temporal-quantity
                :quant 16
                :unit (s1u / 小时))
            :aspect performance)
        :op2 (s1f / 形容-03
            :ARG0 (s1db / 当局)
            :ARG1 (s1r / 雨势)
            :ARG2 (s1yr / 五百年一遇)
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / 影响-01
        :ARG0 (s2cl / 云带
            :mod (s2s / 风暴
                :mod 海葵)
            :ARG0-of (s2c / 残留-01
                :aspect state))
        :ARG1 (s2q / 区
            :mod 各
            :part-of (s2h / city
                :name (s2n / name :op1 "香港")))
        :aspect performance)
    :op2 (s2r / 降-03
        :ARG1 (s2rn / 暴雨)
        :place s2q
        :mod 普遍
        :temporal (s2t / 起
            :op1 (s2d / date-entity
                :day 7))
        :aspect performance)
    :op3 (s2y / 涌入-01
        :ARG0 (s2f / 洪水)
        :ARG1 (s2z / and
            :op1 (s2dt / 大堂
                :part-of (s2st / station
                    :name (s2nn / name :op1 "黄大仙")
                    :mod 港铁))
            :op2 (s2yt / 月台
                :part-of s2st))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3c / 中心
            :mod 黄大仙
            :mod 邻近
            :place (s3st / station
                :mod 地铁))
        :ARG2 (s3r / 重灾区
            :mod 另
            :quant 1
            :unit (s3g / 个))
        :aspect state)
    :op2 (s3sm / 淹没-01
        :ARG1 (s3rs / 餐厅
            :place (s3d / 底层
                :mod 地下))
        :temporal (s3dt / date-entity
            :day 8)
        :aspect performance)
    :op3 (s3b / 浸泡-01
        :ARG0 (s3f / 洪水)
        :ARG1 (s3e / 电梯
            :mod 扶手)
        :aspect performance)
    :op4 (s3p / 漂浮-01
        :ARG0 (s3hx / and
            :op1 (s3zy / 桌椅)
            :op2 (s3za / 杂物
                :mod 等))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4z / 暂停-01
        :ARG1 (s4sv / 服务-01
            :ARG1 (s4bt / and
                :op1 (s4bu / 巴士)
                :op2 (s4dc / 电车))
            :mod 所有
            :mod 几乎
            :aspect activity)
        :place (s4h / city
            :name (s4hn / name :op1 "香港"))
        :duration (s4q / temporal-quantity
            :quant (s4sh / 数)
            :unit (s4u / 小时))
        :aspect performance)
    :op2 (s4hf / 恢复-01
        :ARG0 s4sv
        :temporal (s4ds / 直至
            :op1 (s4pm / date-entity
                :dayperiod "下午"))
        :aspect performance)
    :op3 (s4n / 需要-01
        :ARG1 (s4g / 关闭-01
            :ARG1 (s4z2 / 站点
                :mod 多个
                :part-of (s4mtr / company
                    :name (s4mn / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5f / 发出-01
        :ARG0 (s5t / government-organization
            :name (s5n / name :op1 "天文台")
            :mod (s5j / 机构
                :mod 气象))
        :ARG1 (s5x / 信号
            :mod (s5wg / 警告
                :mod (s5w2 / 暴雨))
            :mod (s5pc / and
                :op1 (s5b / 黄色)
                :op2 (s5c / 红色)
                :op3 (s5d / 黑色
                    :mod (s5g / 最高级别))))
        :manner (s5m / 相继)
        :temporal (s5h / 内
            :op1 (s5q / temporal-quantity
                :quant (s5z / 两)
                :unit (s5u / 小时)))
        :aspect performance)
    :op2 (s5wv / 维持-01
        :ARG1 (s5bl / 黑雨)
        :mod 一共
        :duration (s5mt / more-than
            :op1 (s5tq / temporal-quantity
                :quant 16
                :unit (s5u2 / 小时)))
        :aspect activity))

# ::snt 6
# sentence level graph:
(s6m / multi-sentence
    :snt1 (s6a / and
        :op1 (s6q / 启动-01
            :ARG0 (s6gov / 政府)
            :ARG1 (s6e / 情况
                :mod 极端)
            :mod 又
            :mod 首次
            :aspect performance)
        :op2 (s6t / 停课-01
            :ARG1 (s6sc / 学校
                :mod 全
                :mod 港)
            :aspect performance)
        :op3 (s6xn / 需要-01
            :polarity -
            :ARG0 (s6w / 上班族
                :mod 大部分)
            :ARG1 (s6sh / 上班-01
                :ARG0 s6w
                :aspect activity)
            :aspect state))
    :snt2 (s6b / and
        :op1 (s6zh / 指-02
            :ARG0 (s6yg / government-organization
                :name (s6yn / name :op1 "医管局")
                :mod (s6yj / 机构
                    :mod 公立
                    :mod 医疗))
            :ARG1 (s6zz / and
                :op1 (s6cs / 受伤-01
                    :ARG0 (s6p / 人
                        :quant 110)
                    :cause (s6rain / 暴雨)
                    :temporal (s6dw / date-entity
                        :weekday (s6wd / 星期五)
                        :dayperiod "下午")
                    :aspect performance)
                :op2 (s6sy / 送院-00
                    :ARG1 s6p
                    :aspect performance))
            :aspect performance)
        :op2 (s6sv / 严重
            :ARG1 (s6c / 情况
                :possessor (s6four / 人
                    :quant (s6qq / 四)))
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 录得-01
        :ARG0 (s7t / government-organization
            :name (s7tn / name :op1 "天文台"))
        :ARG1 (s7r / 雨量
            :quant 158.1
            :unit (s7u / 毫米)
            :frequency (s7h / 每小时))
        :temporal (s7tt / 至
            :op1 (s7dd / date-entity
                :weekday (s7wd / 星期四)
                :dayperiod "晚"
                :time (s7tm / h23m00))
            :op2 (s7mn / 午夜))
        :aspect performance)
    :op2 (s7c / 创下-01
        :ARG0 s7r
        :ARG1 (s7mx / 高
            :degree (s7dg / 最)
            :temporal (s7yl / 以来
                :op1 (s7yy / date-entity
                    :year 1884)))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8i / 影响-01
        :ARG0 (s8rn / 暴雨)
        :ARG1 (s8sz / city
            :name (s8nn / name :op1 "深圳")
            :mod (s8yh / 一河之隔)
            :mod 同样)
        :aspect performance)
    :op2 (s8w / 位于-01
        :ARG1 (s8rs / station
            :name (s8nr / name :op1 "深圳" :op2 "火车站")
            :part (s8ko / 出入口
                :mod 同样))
        :ARG2 (s8lh / city-district
            :name (s8nl / name :op1 "罗湖"))
        :aspect state)
    :op3 (s8y / 遭遇-01
        :ARG0 s8ko
        :ARG1 (s8ws / 浸-01
            :ARG2 (s8w2 / 水)
            :aspect performance)
        :aspect performance)
    :op4 (s8k / 困-01
        :ARG1 (s8ppl / 人
            :quant (s8ya / 约
                :op1 (s8yb / 一百)))
        :place (s8in / 内
            :op1 s8rs)
        :aspect performance)
    :op5 (s8t / 停驶-01
        :ARG1 (s8tr / 列车
            :source s8sz
            :goal (s8di / 地
                :quant (s8duo / 多)))
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9l / 录得-01
        :ARG1 (s9r / 降雨量
            :quant 465.5
            :unit (s9u / 毫米)
            :temporal (s9tq / temporal-quantity
                :quant 12
                :unit (s9h / 小时)))
        :temporal (s9d / date-entity
            :day 8)
        :aspect performance)
    :op2 (s9c / 创下-01
        :ARG0 s9r
        :ARG1 (s9hi / 新高
            :temporal (s9yl / 以来
                :op1 (s9rec / 纪录)))
        :place (s9dd / 当地)
        :mod 同样
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10sz / city
        :name (s10n / name :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10k / 开始-01
            :ARG1 (s10p / 排洪-01
                :ARG0 s10sz
                :aspect process)
            :temporal (s10t / date-entity
                :time (s10t2 / h00m15))
            :mod 会
            :aspect performance)
        :op2 (s10j / 加大-01
            :ARG0 s10sz
            :ARG1 (s10f / 流量
                :mod (s10pf / 排洪-01
                    :aspect process))
            :temporal (s10h / 后
                :op1 (s10x / temporal-quantity
                    :quant (s10sn / 三)
                    :unit (s10hh / 小时)))
            :aspect process))
    :temporal (s10d / date-entity
        :weekday (s10w / 星期五)
        :time (s10m / h00m00))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11y / 预告-01
        :ARG0 (s11gov / 港府)
        :ARG1 (s11pp / 排洪-01
            :temporal (s11zl / date-entity
                :time (s11t0 / h00m00)))
        :temporal (s11dd / date-entity
            :day 7
            :time (s11t1 / h23m44))
        :aspect performance)
    :op2 (s11z / 指-02
        :ARG0 (s11off / 官员)
        :ARG1 (s11tz / 提早-01
            :ARG1 (s11jh / 接获-01
                :ARG0 s11off
                :ARG1 (s11tg / 通知
                    :source (s11sz / city
                        :name (s11nn / name :op1 "深圳")))
                :aspect performance)
            :ARG2 (s11q / temporal-quantity
                :quant 45
                :unit (s11mn / 分钟))
            :aspect performance)
        :aspect performance)
    :op3 (s11lk / 联络-01
        :ARG0 s11off
        :ARG1 (s11bu / 部门
            :mod 各)
        :ARG2 (s11zz / 作-01
            :ARG1 (s11zhb / 准备))
        :aspect performance)
    :op4 (s11b / 表示-01
        :ARG0 s11gov
        :ARG1 (s11yo / 有关-01
            :polarity -
            :ARG1 (s11ws / 浸-01
                :ARG2 (s11w / 水)
                :mod 多区
                :aspect performance)
            :ARG2 (s11pz / 排洪-01
                :aspect process)
            :mod 直接
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12f / 形容-03
        :ARG0 (s12gov / 港府)
        :ARG1 (s12rain / 雨势
            :possessor (s12hk / city
                :name (s12hn / name :op1 "香港")))
        :ARG2 (s12ww / 五百年一遇)
        :aspect performance)
    :op2 (s12i / identity-91
        :ARG1 (s12rr / 雨量
            :mod (s12jz / 记载
                :mod 过往))
        :ARG2 (s12pr / 概率
            :mod (s12dr / 达到-01
                :ARG1 (s12ru / 雨势
                    :mod 如此)
                :frequency (s12ny / 每年)
                :aspect performance)
            :quant (s12qq / 千分之二))
        :aspect state)
    :op3 (s12t / 提早-01
        :ARG0 s12gov
        :ARG1 (s12yd / 应对-01
            :ARG0 s12gov
            :ARG1 s12rain
            :aspect performance)
        :extent (s12dq / 大幅)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13s / 说-01
    :ARG0 (s13p / person
        :name (s13n / name :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-92
            :ARG2 (s13g / government-organization
                :name (s13gn / name :op1 "政务司"))
            :ARG3 (s13z / 司长)))
    :ARG1 (s13c / and
        :op1 (s13d / 大
            :ARG1 (s13y / 雨势)
            :degree (s13fc / 非常))
        :op2 (s13id / identity-91
            :ARG1 (s13big / 大雨
                :mod 这场)
            :ARG2 (s13w / 五百年一遇)
            :aspect state)
        :op3 (s13rr / 大
            :ARG1 (s13yu / 雨)
            :mod 又)
        :op4 (s13tu / 突然
            :ARG1 s13yu
            :mod 又)
        :op5 (s13ll / 低
            :ARG1 (s13cd / 程度
                :mod (s13yc / 预测-01
                    :mod 可
                    :aspect process))
            :degree (s13hen / 很)
            :aspect state)
        :op6 (s13tj / 提及-01
            :ARG0 (s13tong / 同事)
            :ARG1 s13big
            :aspect performance)
        :op7 (s13rs / have-reason-91
            :ARG1 (s13tz / 提早-01
                :polarity -
                :ARG0 (s13wm / 我们
                    :refer-person 1st
                    :refer-number plural)
                :ARG1 (s13yg / 预告-01
                    :ARG0 s13wm
                    :aspect performance)
                :extent (s13dh / 大幅)
                :manner (s13ly / 应对-01
                    :ARG1 (s13tf / 台风
                        :name (s13ntf / name :op1 "苏拉")
                        :mod 之前)
                    :mod 如
                    :aspect performance)
                :aspect performance)
            :ARG2 s13yu))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14m / multi-sentence
    :snt1 (s14r / and
        :op1 (s14bu / but-91
            :ARG1 (s14a / and
                :op1 (s14s / 宣布-01
                    :ARG0 (s14gov / 政府)
                    :ARG1 (s14q / 启动-01
                        :ARG0 s14gov
                        :ARG1 (s14st / 状况
                            :mod 极端)
                        :aspect performance)
                    :temporal (s14tm / date-entity
                        :dayperiod "清晨"
                        :time (s14t / h05m30))
                    :aspect performance)
                :op2 (s14y / 要求-01
                    :ARG0 s14gov
                    :ARG1 (s14xs / 停课-01
                        :ARG1 (s14sc / 学校
                            :mod 所有)
                        :aspect performance)
                    :aspect performance))
            :ARG2 (s14h / 呼吁-01
                :ARG0 s14gov
                :ARG1 (s14yz / 雇主)
                :ARG2 (s14c / 参考-01
                    :ARG0 s14yz
                    :ARG1 (s14qing / 情况
                        :mod (s14tf / 台风))
                    :purpose (s14an / 安排-01
                        :ARG1 (s14gz / 工作
                            :mod 弹性)
                        :aspect performance)
                    :aspect performance)
                :mod 只
                :aspect performance))
        :op2 (s14f / 发出-02
            :ARG0 s14gov
            :ARG1 (s14zy / 指引)
            :temporal (s14zd / 直至
                :op1 (s14dt / date-entity
                    :dayperiod "早上"
                    :time (s14t2 / h07m00)))
            :mod 另
            :mod 才
            :aspect performance)
        :op3 (s14zh / 指-02
            :ARG0 s14zy
            :ARG1 (s14yn / 要求-01
                :polarity -
                :ARG2 (s14fh / 返回-01
                    :ARG0 (s14gy / 雇员
                        :mod (s14wy / 外
                            :op1 (s14bx / 人员
                                :mod 必要)))
                    :goal (s14dd / 地点
                        :mod 工作)
                    :aspect performance)
                :aspect state)
            :aspect performance))
    :snt2 (s14b / and
        :op1 (s14j / 解释-01
            :ARG0 (s14dj / 当局)
            :ARG1 (s14id / identity-91
                :ARG1 (s14zy2 / 指引)
                :ARG2 (s14zi / 资料
                    :mod 补充)
                :aspect state)
            :aspect performance)
        :op2 (s14zz / 指-02
            :ARG0 s14dj
            :ARG1 (s14yx / 行之有效-01
                :ARG1 (s14jz / 机制)
                :aspect state)
            :aspect performance)
        :op3 (s14hz / 回应-01
            :polarity -
            :ARG0 s14dj
            :ARG1 (s14zw / 作出-01
                :polarity -
                :ARG0 s14gov
                :ARG1 (s14yq / 要求-01
                    :ARG0 s14gov
                    :aspect performance)
                :temporal (s14sh / 时
                    :op1 (s14q2 / 启动-01
                        :ARG1 (s14st2 / 状况
                            :mod 极端)
                        :aspect performance))
                :mod 一并
                :aspect performance)
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15sy2 / 使用-01
        :polarity -
        :ARG1 (s15sy / 系统
            :mod 紧急
            :mod 短讯
            :ARG1-of (s15zb / 搭建-01
                :instrument (s15m / monetary-quantity
                    :quant 150000000
                    :unit (s15u / 港元))
                :aspect performance))
        :aspect performance)
    :op2 (s15s / 说-01
        :ARG0 (s15p / person
            :name (s15pn / name :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-92
                :ARG2 (s15g / government-organization
                    :name (s15gn / name :op1 "政务司"))
                :ARG3 (s15fz / 副司长)))
        :ARG1 (s15c / and
            :op1 (s15k / 认为-01
                :ARG0 (s15w / person
                    :refer-person 1st
                    :refer-number singular)
                :ARG1 (s15zh / 知道-01
                    :ARG0 (s15pub / 公众
                        :mod 所有
                        :mod 清醒)
                    :ARG1 (s15j / 降-03
                        :ARG1 (s15ra / 暴雨))
                    :aspect state)
                :aspect state)
            :op2 (s15rs / have-reason-91
                :ARG1 (s15xn / 需要-01
                    :polarity -
                    :ARG1 (s15g2 / 告知-01
                        :ARG0 s15sy
                        :ARG1 (s15q / 情况
                            :mod 明显
                            :mod 如此)
                        :ARG2 (s15sm / 市民)
                        :aspect performance)
                    :aspect state)
                :ARG2 s15zh))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1c)
               (s1o :overlap s1c)
               (s1q :overlap s1c)
               (s1f :overlap s1q)
               (document-creation-time :before s2i)
               (s2r :overlap s2i)
               (s2y :overlap s2r)
               (document-creation-time :before s3sm)
               (s3i :overlap s3sm)
               (s3b :overlap s3sm)
               (s3p :overlap s3sm)
               (document-creation-time :before s4z)
               (s4hf :after s4z)
               (s4n :overlap s4z)
               (s4g :after s4n)
               (document-creation-time :before s5f)
               (s5wv :overlap s5f)
               (document-creation-time :before s6q)
               (s6t :overlap s6q)
               (s6xn :overlap s6q)
               (s6zh :overlap s6q)
               (document-creation-time :before s7l)
               (s7c :after s7l)
               (document-creation-time :before s8i)
               (s8w :overlap s8i)
               (s8y :overlap s8i)
               (s8k :overlap s8y)
               (s8t :overlap s8k)
               (document-creation-time :before s9l)
               (s9d :overlap s9l)
               (s9c :overlap s9l)
               (document-creation-time :before s10b)
               (s10k :overlap s10b)
               (s10j :after s10k)
               (document-creation-time :before s11y)
               (s11pp :after s11y)
               (s11z :overlap s11y)
               (s11b :overlap s11y)
               (document-creation-time :before s12f)
               (s12i :overlap s12f)
               (s12t :overlap s12f)
               (document-creation-time :before s13s)
               (s13d :overlap s13s)
               (s13tj :before s13s)
               (s13tz :overlap s13s)
               (document-creation-time :before s14s)
               (s14y :overlap s14s)
               (s14h :overlap s14s)
               (s14f :after s14s)
               (document-creation-time :before s15s)
               (s15sy2 :before s15s))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1o)
            (author :full-affirmative s1ps)
            (author :full-affirmative s1j)
            (author :full-affirmative s1q)
            (author :full-affirmative s1f)
            (author :full-affirmative s2i)
            (author :full-affirmative s2c)
            (author :full-affirmative s2r)
            (author :full-affirmative s2y)
            (author :full-affirmative s3i)
            (author :full-affirmative s3sm)
            (author :full-affirmative s3b)
            (author :full-affirmative s3p)
            (author :full-affirmative s4z)
            (author :full-affirmative s4sv)
            (author :full-affirmative s4hf)
            (author :full-affirmative s4n)
            (author :full-affirmative s4g)
            (author :full-affirmative s5f)
            (author :full-affirmative s5wv)
            (author :full-affirmative s6q)
            (author :full-affirmative s6t)
            (author :full-negative s6xn)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6zh)
            (author :full-affirmative s6cs)
            (author :full-affirmative s6sy)
            (author :full-affirmative s6sv)
            (author :full-affirmative s7l)
            (author :full-affirmative s7c)
            (author :full-affirmative s8i)
            (author :full-affirmative s8w)
            (author :full-affirmative s8y)
            (author :full-affirmative s8ws)
            (author :full-affirmative s8k)
            (author :full-affirmative s8t)
            (author :full-affirmative s9l)
            (author :full-affirmative s9c)
            (author :full-affirmative s10b)
            (author :full-affirmative s10k)
            (author :full-affirmative s10p)
            (author :full-affirmative s10j)
            (author :full-affirmative s11y)
            (author :full-affirmative s11pp)
            (author :full-affirmative s11z)
            (author :full-affirmative s11tz)
            (author :full-affirmative s11jh)
            (author :full-affirmative s11lk)
            (author :full-affirmative s11zz)
            (author :full-affirmative s11b)
            (author :partial-negative s11yo)
            (author :full-affirmative s12f)
            (author :full-affirmative s12i)
            (author :partial-negative s12t)
            (author :full-affirmative s13s)
            (author :full-affirmative s13d)
            (author :full-affirmative s13id)
            (author :full-affirmative s13rr)
            (author :full-affirmative s13tu)
            (author :full-affirmative s13ll)
            (author :neutral-affirmative s13yc)
            (author :full-affirmative s13tj)
            (author :full-negative s13tz)
            (author :full-affirmative s14s)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14h)
            (author :full-affirmative s14c)
            (author :full-affirmative s14f)
            (author :full-affirmative s14zh)
            (author :full-negative s14yn)
            (author :full-affirmative s14j)
            (author :full-affirmative s14zz)
            (author :full-affirmative s14yx)
            (author :full-negative s14hz)
            (author :full-negative s14zw)
            (author :full-affirmative s14q2)
            (author :full-negative s15sy2)
            (author :full-affirmative s15s)
            (author :full-affirmative s15k)
            (author :full-affirmative s15zh)
            (author :full-affirmative s15j)
            (author :full-negative s15xn)
            (author :full-affirmative s15g2)
            (author :full-affirmative s15zb))
    :coref ((s1h :same-entity s2h)
            (s2h :same-entity s4h)
            (s4h :same-entity s12hk)
            (s1sz :same-entity s8sz)
            (s8sz :same-entity s10sz)
            (s10sz :same-entity s11sz)
            (s6gov :same-entity s11gov)
            (s11gov :same-entity s12gov)
            (s1db :same-entity s14dj)
            (s5t :same-entity s7t)
            (s1q :same-event s6q)
            (s6q :same-event s14q)))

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
  the gold has, you do not: and :snt1 and; 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 浸-01 :aspect process; 倾泻-01 :aspect process; and :snt2 and; and; 启动-01 :ARG0 s1c; s1c; and :op2 形容-03; 形容-03 ... (6 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; 出现-01 :ARG0 多地; 多地; multi-sentence :snt2 and; 启动-01 :ARG0 city; and :op2 形容-01; 形容-01; 形容-01 :ARG0 当局; 形容-01 :ARG1 雨势; 形容-01 :ARG2 遇-01; 遇-01 :ARG1 雨; 雨; temporal-quantity :quant 五百 ... (2 more)
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵 ... (12 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :mod 普遍; 降-03 :place 区; 区; 区 :mod 各; 各; city :part 区; 降-03 :temporal date-entity; 降-03 :cause 影响-01; 云带 :mod 残留; 残留; 云带 :source natural-disaster ... (7 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state; 重灾区 :unit 个; 个; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01 ... (7 more)
  you have, the gold does not: and :op1 identity-91; building :mod 邻近; 邻近; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example 桌椅; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; 暂停-01 :mod 都; 都; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至; 直至; 直至 :op1 下午 ... (5 more)
  you have, the gold does not: and :op1 暂停-01; 服务-01 :ARG0 and; and; 服务-01 :mod 几乎; 服务-01 :mod 所有; 服务-01 :place city; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务-01; 恢复-01 :temporal 下午; and :op3 需要-01; 站点 :mod 港铁; 站点 :quant 多个 ... (1 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 信号 :mod 暴雨; 信号 :mod and; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name ... (7 more)
  you have, the gold does not: 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; 警告 :mod and; 黑色 :mod have-degree-91; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG1 雨; 雨; 雨 :mod 黑 ... (7 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港; 港 :mod 全; 全; and :op2 上班-01; 上班-01; 上班-01 :ARG0 上班族; 上班-01 :polarity -; 上班-01 :aspect state; 启动-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 次 ... (26 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; 启动-01 :mod 首次; 首次; and :op2 停课-01; 学校 :mod 全港; 全港; and :op3 需要-01; 需要-01; 需要-01 :polarity -; 需要-01 :ARG1 上班-00; 上班-00; 上班-00 :ARG0 上班族; 需要-01 :aspect state ... (16 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91 ... (16 more)
  you have, the gold does not: 创下-01; 创下-01 :ARG0 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; 录得-01 :temporal date-entity; date-entity :weekday "星期四"; date-entity :dayperiod "晚"; date-entity :time h23m00; h23m00; 创下-01 :ARG1 最高; 最高; 最高 :temporal 以来; 以来 :op1 date-entity ... (1 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 出入口 :part station; 位于-01 :ARG0 station; 位于-01 :ARG1 city-district; city-district; city-district :name name; 浸-01 :aspect process; and :cause 遭遇-01; and ... (16 more)
  you have, the gold does not: city :mod 一河之隔; 一河之隔; station :part 出入口; and :op3 位于-01; 位于-01 :ARG1 station; 位于-01 :ARG2 city; city; city :name name; 位于-01 :aspect state; and :op4 困-01; 约 :op1 一百; 一百; 困-01 :ARG2 内; 内 ... (9 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 当地; 创下-01 :ARG1 新高; 新高; 新高 :temporal 以来; 创下-01 :mod 同样; 同样 ... (1 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance; temporal-quantity :quant 3; date-entity :weekday 星期五; 星期五; date-entity :dayperiod 午夜; 午夜
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :aspect performance; date-entity :weekday "星期五"; date-entity :dayperiod "午夜"; 加大-01 :ARG0 city; temporal-quantity :quant 三; 三
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and :op1 接获-01; 接获-01 :ARG0 government-organization; name; 接获-01 :temporal 提早-01 ... (22 more)
  you have, the gold does not: 预告-01 :ARG0 港府; 港府; date-entity :time h00m00; h00m00; date-entity :time h23m44; h23m44; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG0 港府; 联络-01 :ARG2 准备-01; 准备-01 ... (12 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; city :possessor 雨势; name; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity :quant 500; 遇-01 :aspect habitual; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01 ... (25 more)
  you have, the gold does not: and; and :op1 形容-01; 形容-01 :ARG0 港府; 港府; 雨势 :possessor city; 遇-01 :ARG1 雨; 雨; 遇-01 :frequency temporal-quantity; temporal-quantity :quant 五百; 五百; 形容-01 :aspect performance; and :op2 达到-01; 达到-01 :ARG0 概率; 概率 :quant 0.002 ... (10 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 大雨; 大雨 :mod 这场; 这场 ... (57 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; None :ARG1 person; None; None :ARG2 government-organization; None :ARG3 司长; and :op1 have-degree-91; have-degree-91; have-degree-91 :ARG1 雨势; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 非常; and :op3 identity-91; identity-91 ... (41 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; date-entity :dayperiod 清晨; 清晨; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91; but-91 :ARG1 要求-01; 要求-01 :ARG1 停课-01; 要求-01 :aspect performance; but-91 :ARG2 呼吁-01; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01 ... (71 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; date-entity :dayperiod "清晨"; date-entity :time h05m30; h05m30; and :op2 要求-01; 要求-01 :ARG1 学校; 要求-01 :ARG2 停课-01; 要求-01 :aspect process; and :op3 呼吁-01; 情况 :mod 台风; 参考-01 :ARG2 安排-01; 安排-01 :ARG1 工作; 工作 ... (37 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :aspect performance; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 认为-01 :ARG0 person ... (18 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :ARG2 monetary-quantity; monetary-quantity :quant 150000000; 说-01 :ARG0 person; person :name name; None :ARG1 person; None; None :ARG2 government-organization; None :ARG3 副司长; 认为-01 :ARG0 thing; thing; thing :refer-person 1st; thing :refer-number singular; 认为-01 :ARG1 知道-01 ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)) ... (127 more)
  you have, the gold does not: (重创-01(s1) :overlap 启动-01(s1)); (启动-01(s1) :overlap 形容-01(s1)); (author :full-affirmative 形容-01(s1)); (document-creation-time :before 降-03(s2)); (降-03(s2) :overlap 涌入-01(s2)); (降-03(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before 淹没-01(s3)); (淹没-01(s3) :overlap 漂浮-01(s3)); (document-creation-time :before 暂停-01(s4)); (暂停-01(s4) :overlap 恢复-01(s4)); (author :full-affirmative 服务-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (启动-01(s6) :overlap 停课-01(s6)); (启动-01(s6) :overlap 需要-01(s6)); (指-02(s6) :overlap 送院-00(s6)); (author :full-negative 需要-01(s6)); (author :full-affirmative 受伤-00(s6)); (当局(s1) :same-entity 政府(s6)); (document-creation-time :before 创下-01(s7)); (创下-01(s7) :overlap 录得-01(s7)); (author :full-affirmative 创下-01(s7)); (government-organization(s5) :same-entity government-organization(s7)); (困-01(s8) :overlap 停驶-00(s8)); (author :full-affirmative 位于-01(s8)) ... (54 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 出现-01 :ARG0 地; 地; 地 :part and; 地 :mod 多; 多; 浸-01 :aspect process; 倾泻-01 :aspect process; and :snt2 and; and; 启动-01 :ARG0 s1c; s1c; 情况 :duration temporal-quantity; 形容-03 :ARG2 遇-01 ... (7 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; 出现-01 :ARG0 多地; 多地; 浸-01 :aspect performance; 倾泻-01 :aspect performance; multi-sentence :snt2 and; 启动-01 :ARG0 city; 启动-01 :duration temporal-quantity; 形容-03 :ARG2 五百年一遇; 五百年一遇
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 普遍; 降-01 :cause 影响-01; 残留-01 :cause natural-disaster; natural-disaster; natural-disaster :name name; name :op1 海葵 ... (12 more)
  you have, the gold does not: and :op1 影响-01; 云带 :mod 风暴; 风暴 :mod 海葵; 残留-01 :aspect state; 影响-01 :ARG1 区; 区; 区 :mod 各; city :part 区; and :op2 降-03; 降-03; 降-03 :ARG1 暴雨; 降-03 :place 区; 降-03 :mod 普遍; 降-03 :temporal 起 ... (6 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; identity-91 :ARG1 building; building; building :name name; name; name :op1 "黄大仙"; name :op2 "中心"; 邻近-01 :ARG0 building; 邻近-01; 邻近-01 :ARG1 地铁站; 地铁站; 邻近-01 :aspect state; 另 ... (14 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 中心; 中心; 中心 :mod 黄大仙; 中心 :mod 邻近; 中心 :place station; station; station :mod 地铁; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect performance; and :op4 漂浮-01; 漂浮-01 :ARG0 and ... (4 more)
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 服务-01 :mod and; and :quant 所有; 所有; 所有 :mod 几乎; 几乎; and :place city; temporal-quantity :quant "数"; 暂停-01 :mod 都; 都; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 直至 :op1 下午 ... (7 more)
  you have, the gold does not: and :op1 暂停-01; 服务-01 :ARG1 and; and; 服务-01 :mod 所有; 服务-01 :mod 几乎; 服务-01 :aspect activity; 暂停-01 :place city; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务-01; 直至 :op1 date-entity; date-entity; date-entity :dayperiod "下午" ... (7 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; organization :mod 气象; 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91; identity-91 :ARG2 级别; 级别; have-degree-91 :ARG1 级别; have-degree-91; have-degree-91 :ARG2 高; 高 ... (14 more)
  you have, the gold does not: 发出-01 :ARG0 government-organization; government-organization; government-organization :name name; government-organization :mod 机构; 机构; 机构 :mod 气象; 警告 :mod 暴雨; 黑色 :mod 最高级别; 最高级别; 内 :op1 temporal-quantity; temporal-quantity :quant 两; 两; 维持-01 :ARG1 黑雨; 黑雨 ... (7 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 极端; 又; and :cause 启动-01; and :op1 停课-01; 停课-01 :ARG0 学校; 港 :possessor 学校; 港; 港 :mod 全; 全; and :op2 上班-01; 大部分; 上班-01 :polarity -; 上班-01 :aspect state; 启动-01 :ord ordinal-entity ... (26 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; 启动-01 :mod 首次; and :op2 停课-01; 停课-01 :ARG1 学校; 学校 :mod 全; 学校 :mod 港; and :op3 需要-01; 需要-01; 需要-01 :polarity -; 需要-01 :ARG0 上班族; 需要-01 :ARG1 上班-01; 上班-01 :aspect activity; 需要-01 :aspect state ... (16 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; have-degree-91 :ARG1 雨量; have-degree-91; have-degree-91 :ARG2 高; have-degree-91 :ARG3 最; have-degree-91 :range 以来; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91 ... (11 more)
  you have, the gold does not: and; and :op1 录得-01; 录得-01 :ARG0 government-organization; government-organization; government-organization :name name; 录得-01 :temporal 至; 至; 至 :op1 date-entity; date-entity :dayperiod "晚"; date-entity :time h23m00; h23m00; 至 :op2 午夜; and :op2 创下-01; 创下-01 ... (6 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 河; 河 :quant 1; 隔-01 :aspect state; 影响-01 :mod 同样; 同样; and :op2 遭遇-01; 出入口 :part station; 位于-01 :ARG0 station; 位于-01 :ARG1 city-district; 浸-01 :aspect process; 遭遇-01 :mod 同样 ... (19 more)
  you have, the gold does not: city :mod 一河之隔; 一河之隔; city :mod 同样; and :op2 位于-01; 位于-01 :ARG1 station; station :part 出入口; 出入口 :mod 同样; 位于-01 :ARG2 city-district; 位于-01 :aspect state; and :op3 遭遇-01; 浸-01 :aspect performance; and :op4 困-01; 约 :op1 一百; 一百 ... (11 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG1 降雨量; have-degree-91; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; have-degree-91 :range 以来; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: and; and :op1 录得-01; 降雨量 :temporal temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; and :op2 创下-01; 创下-01; 创下-01 :ARG0 降雨量; 创下-01 :ARG1 新高; 新高; 新高 :temporal 以来; 创下-01 :place 当地; 创下-01 :mod 同样 ... (1 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :aspect performance; 加大-01 :aspect performance; temporal-quantity :quant 3; date-entity :dayperiod 午夜; 午夜
  you have, the gold does not: and :op1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect process; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :mod 会; 开始-01 :aspect performance; 加大-01 :ARG0 city; 排洪-01 :aspect process; temporal-quantity :quant 三; 三 ... (3 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 指-02 :ARG1 and; and; and :op1 接获-01; 接获-01 :ARG0 government-organization; name ... (29 more)
  you have, the gold does not: 预告-01 :ARG0 港府; 港府; date-entity :time h00m00; h00m00; date-entity :time h23m44; h23m44; 指-02 :ARG1 提早-01; 提早-01 :ARG1 接获-01; 接获-01 :ARG0 官员; 提早-01 :aspect performance; 指-02 :aspect performance; and :op3 联络-01; 联络-01 :ARG0 官员; 联络-01 :ARG2 作-01 ... (16 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "港府"; 形容-01 :ARG1 雨势; city :possessor 雨势; name; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG3 temporal-quantity ... (34 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 港府; 港府; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 五百年一遇; 五百年一遇; 形容-03 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 雨量; 雨量 :mod 记载 ... (15 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; and :op1 大-01; 大-01; 大-01 :ARG0 雨势; 大雨 :possessor 雨势; 这场; have-degree-92 :ARG1 雨势; have-degree-92 ... (57 more)
  you have, the gold does not: 说-01 :ARG0 person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; and :op1 大; 大; 大 :ARG1 雨势; 大 :degree 非常; and :op2 identity-91; identity-91; identity-91 :ARG1 大雨; identity-91 :ARG2 五百年一遇 ... (40 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; 极端; date-entity :dayperiod 清晨; 清晨; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 停课-01 :ARG0 学校; 所有; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01 ... (60 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; and :op1 but-91; but-91 :ARG1 and; 启动-01 :ARG0 政府; date-entity :dayperiod "清晨"; date-entity :time h05m30; h05m30; and :op2 要求-01; 停课-01 :ARG1 学校; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :ARG1 工作; 工作 ... (48 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯; 短讯 :mod 紧急; 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; 说-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization ... (19 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument monetary-quantity; monetary-quantity :quant 150000000; 说-01 :ARG0 person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 副司长; 说-01 :ARG1 and; and; and :op1 认为-01; person; 认为-01 :ARG1 知道-01 ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (author :full-affirmative 邻近-01(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (需要-01(s4) :overlap 关闭-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)) ... (135 more)
  you have, the gold does not: (出现-01(s1) :overlap 重创-01(s1)); (启动-01(s1) :overlap 重创-01(s1)); (形容-03(s1) :overlap 启动-01(s1)); (document-creation-time :before 影响-01(s2)); (降-03(s2) :overlap 影响-01(s2)); (涌入-01(s2) :overlap 降-03(s2)); (author :full-affirmative 残留-01(s2)); (author :full-affirmative 降-03(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before 淹没-01(s3)); (identity-91(s3) :overlap 淹没-01(s3)); (浸泡-01(s3) :overlap 淹没-01(s3)); (漂浮-01(s3) :overlap 淹没-01(s3)); (document-creation-time :before 暂停-01(s4)); (恢复-01(s4) :after 暂停-01(s4)); (需要-01(s4) :overlap 暂停-01(s4)); (关闭-01(s4) :after 需要-01(s4)); (author :full-affirmative 服务-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (维持-01(s5) :overlap 发出-01(s5)); (停课-01(s6) :overlap 启动-01(s6)); (需要-01(s6) :overlap 启动-01(s6)); (指-02(s6) :overlap 启动-01(s6)); (author :full-negative 需要-01(s6)); (author :full-affirmative 上班-01(s6)); (author :full-affirmative 严重(s6)); (启动-01(s1) :same-event 启动-01(s6)) ... (62 more)

## Practice document 9 (zh-t0017)

The document, one sentence per line: the sentence number, a tab, its words.

1	2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 因 2021 年 军事 政变 和 随后 对 反 政变 抗议 活动 的 暴力 镇压 而 大幅 升级 。
2	截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。
3	一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。
4	截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 160 万 人 在 境内 流离失所 ， 超过 55,000 座 民用 建筑 被 摧毁 。
5	联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。
6	政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。
7	到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。
8	在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。
9	2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。
10	独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 主要 人口 中心 。
11	截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分之二 。
12	2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。
13	2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 联盟 在 该 国 西部 发动 大规模 叛军 攻势 ， 即 1027 行动 ； 在 2023 年 11 月 28 日 之前 ， 该 行动 成功 占领 了 80 个 基地 、 220 个 军政府 阵地 和 几个 城镇 。
14	2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 钦 邦 北部 重新 爆发 冲突 。
15	起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 收复 ）， 并 于 2024 年 1 月 上旬 占领 了 果敢 自治区 首府 老街 。
16	1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1w / 内战
            :mod (s1c / country :name (s1n / name :op1 "缅甸"))
            :mod (s1z / 至今)
            :temporal (s1d / date-entity :year 2021)
            :ARG1-of (s1ch / 称为-01
                :mod (s1y / 也)
                :ARG2 (s1and / and
                    :op1 (s1rev / 革命
                        :mod (s1c2 / country :name (s1n2 / name :op1 "缅甸"))
                        :mod (s1sp / 春季))
                    :op2 (s1bz / 保卫战 :mod (s1rm / 人民)))
                :aspect state))
        :ARG2 (s1w2 / 内战
            :quant 1
            :unit (s1cc / 场)
            :mod (s1cx / 持续-01 :aspect activity)
            :ARG0-of (s1bs / 伴随-01
                :ARG1 (s1nl / 内乱
                    :mod (s1c3 / country :name (s1n3 / name :op1 "缅甸"))
                    :mod (s1lq / 长期))
                :aspect state))
        :aspect state)
    :op2 (s1rs / have-reason-91
        :ARG1 (s1up / 升级-01
            :ARG0 s1nl
            :extent (s1db / 大幅)
            :aspect performance)
        :ARG2 (s1cau / and
            :op1 (s1co / 政变-01
                :mod (s1tm / 军事)
                :temporal (s1d2 / date-entity :year 2021)
                :aspect performance)
            :op2 (s1zy / 镇压-01
                :ARG1 (s1hd / 活动
                    :mod (s1kl / 抗议)
                    :mod (s1fz / 政变 :mod (s1fan / 反)))
                :manner (s1bl / 暴力)
                :temporal (s1sh / 随后)
                :aspect performance))))

# ::snt 2
# sentence level graph:
(s2t / 截至-01
    :ARG0 (s2d / date-entity :year 2024 :month 2)
    :ARG1 (s2b / and
        :op1 (s2e / 不战而降-01
            :ARG1 (s2s / 士兵
                :quant (s2q / 数千)
                :unit (s2m / 名))
            :aspect performance)
        :op2 (s2inc / 包括-01
            :ARG0 s2s
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2m2 / 名)
                :possessor (s2mil / military :name (s2nn / name :op1 "缅甸" :op2 "国防军")))
            :aspect state))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3g / 观察家 :quant 1 :unit (s3gq / 群))
    :ARG1 (s3and / and
        :op1 (s3q / 强大-00
            :ARG1 (s3m / 军队 :possessor (s3mil / military :name (s3nn / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3x / 精良-00 :ARG1 s3m :aspect state)
        :op3 (s3own / 拥有-01
            :ARG0 s3m
            :ARG1 (s3and2 / and
                :op1 (s3al / 盟友 :mod (s3wa / 外部))
                :op2 (s3res / 资源 :mod (s3jj / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 截至-01
    :ARG0 (s4d / date-entity :year 2023 :month 3)
    :ARG1 (s4e / 估计-01
        :ARG0 (s4un / international-organization :name (s4nm / name :op1 "联合国" :op2 "UN"))
        :ARG1 (s4and / and
            :op1 (s4need / 需要-01
                :ARG0 (s4p / person :quant "1760万" :unit (s4r / 人) :place (s4cn / country :name (s4nn / name :op1 "缅甸")))
                :ARG1 (s4aid / 援助-01 :mod (s4rh / 人道) :aspect process)
                :aspect state)
            :op2 (s4disp / 流离失所-01
                :ARG0 (s4p2 / person :quant "160万" :unit (s4r2 / 人))
                :place (s4bj / 境内)
                :aspect state)
            :op3 (s4bd / 摧毁-01
                :ARG1 (s4bu / 建筑 :quant (s4ch / 超过 :op1 55000) :unit (s4z / 座) :mod (s4mm / 民用))
                :aspect performance)))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5t / 表示-01
    :ARG0 (s5o / international-organization :name (s5nm / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅" :op6 "UNOCHA"))
    :ARG1 (s5f / 逃往-01
        :ARG0 (s5p / person :quant (s5q / 多 :op1 40000) :unit (s5u / 人))
        :ARG1 (s5nb / 邻国
            :ARG2-of (s5inc / include-91
                :ARG1 (s5and / and
                    :op1 (s5c1 / country :name (s5n1 / name :op1 "孟加拉"))
                    :op2 (s5c2 / country :name (s5n2 / name :op1 "印度"))
                    :op3 (s5c3 / country :name (s5n3 / name :op1 "泰国"))
                    :op4 (s5dd / 等))
                :aspect state))
        :mod (s5y / 已)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6k / 开始-01
        :ARG0 (s6o / 反对派)
        :ARG1 (s6u / 联合-03
            :ARG1 s6o
            :place (s6g / government-organization :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府") :mod (s6zw / 周围))
            :aspect process)
        :temporal (s6mo / 月 :quant (s6jg / 几) :mod (s6hh / 后 :op1 (s6cu / 政变-01 :aspect performance)))
        :aspect performance)
    :op2 (s6fq / 发起-01
        :ARG0 s6o
        :ARG1 (s6jj / 进攻-01
            :ARG0 s6o
            :ARG1 (s6jf / 军政府)
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7o / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7b / 大片)
        :mod (s7x / 稀少-00 :ARG1 (s7pp / 人口)))
    :temporal (s7d / date-entity :year 2022)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / 导致-01
    :ARG0 (s8a / 袭击-01
        :ARG0 (s8g / 军政府)
        :place (s8and / and
            :op1 (s8v / 村庄 :mod (s8xu / 许多))
            :op2 (s8ct / 城镇))
        :aspect performance)
    :ARG1 (s8d / 驱逐-01
        :ARG1 (s8p / person :quant (s8q / 数万) :unit (s8u / 人))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9ps / person
        :name (s9nm / name :op1 "敏昂莱")
        :ARG1-of (s9hr / have-org-role-92
            :ARG2 (s9org / government-organization :name (s9nn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9zx / 主席)
            :aspect state))
    :ARG1 (s9lo / 失去-01
        :ARG0 s9ps
        :ARG1 (s9ct / 控制-01
            :ARG0 s9ps
            :ARG1 (s9zq / 镇区 :quant (s9ch / 超过 :op1 (s9fr / 三分之一)))
            :mod (s9wd / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9ji / 际 :op1 (s9an / 周年 :quant (s9two / 两) :mod (s9bc / 政变-01 :aspect performance)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10obs / 观察员 :mod (s10ind / 独立))
    :ARG1 (s10and / and
        :op1 (s10h / 高-00
            :ARG1 (s10sz / 数字 :mod (s10sj / 实际))
            :mod (s10duo / 多)
            :aspect state)
        :op2 (s10c / 控制-01
            :ARG0 (s10jun / military :name (s10nn / name :op1 "缅军"))
            :ARG1 (s10sub / 镇区
                :quant 72
                :unit (s10g / 个)
                :ARG1-of (s10inc / include-91
                    :ARG2 (s10sup / 镇区 :quant 330 :unit (s10g2 / 个))
                    :aspect state))
            :mod (s10r / 仍)
            :concession (s10bao / 包括-01
                :ARG0 s10sup
                :ARG1 (s10zx / 中心 :mod (s10pp / 人口) :mod (s10ms / 主要) :mod (s10all / 所有))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11t / 截至-01
    :ARG0 (s11d / date-entity :year 2023 :month 10)
    :ARG1 (s11c / 控制-01
        :ARG0 (s11j / military :name (s11n / name :op1 "缅军"))
        :ARG1 (s11tt / 领土
            :possessor (s11co / 国 :mod (s11gai / 该))
            :quant (s11bd / 不到 :op1 (s11pe / percentage-entity :value 40)))
        :concession (s11ccd / 坚称-01
            :ARG0 s11j
            :ARG1 (s11c2 / 控制-01
                :ARG0 s11j
                :ARG1 (s11part / 乡镇
                    :quant (s11yue / 约 :op1 (s11sf / 三分之二))
                    :ARG1-of (s11inc / include-91
                        :ARG2 (s11xz / 乡镇 :quant 330 :unit (s11g / 个) :possessor s11co)
                        :aspect state))
                :aspect state)
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / armed-organization :name (s12n / name :op1 "钦兰" :op2 "国防军") :place (s12st / state :name (s12nm / name :op1 "钦邦")))
        :ARG1 (s12dp / 地区 :mod (s12dd / 大部分) :part-of s12st)
        :temporal (s12x / 下半年 :mod (s12d / date-entity :year 2023))
        :aspect performance)
    :op2 (s12ex / exist-91
        :ARG1 (s12z / and
            :op1 (s12c / 地区 :mod (s12cy / 城市))
            :op2 (s12bl / 沿线 :mod (s12bo / 边境 :mod (s12inm / 印缅))))
        :ARG2 (s12fz / 分子 :mod (s12sh / 少数) :mod (s12wg / 顽固))
        :mod (s12jin / 仅)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13r / and
    :op1 (s13k / 开始-01
        :ARG0 (s13j / military :name (s13jn / name :op1 "缅军"))
        :ARG1 (s13m / 面临-01
            :ARG0 s13j
            :ARG1 (s13q / 问题 :mod (s13rl / 人力))
            :aspect performance)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13dg / have-degree-91
        :ARG1 (s13sit / 情况
            :mod (s13x / and
                :op1 (s13kf / 开小差-00 :aspect performance)
                :op2 (s13ld / 低落-00 :ARG1 (s13sh / 士气) :aspect state)))
        :ARG2 (s13pu / 普遍-00 :ARG1 s13sit :aspect state)
        :ARG3 (s13ji / 极为)
        :aspect state)
    :op3 (s13fd / 发动-01
        :ARG0 (s13and2 / and
            :op1 (s13pdf / armed-organization :name (s13pn / name :op1 "人民" :op2 "防卫军" :op3 "PDF"))
            :op2 (s13tb / armed-organization :name (s13tn / name :op1 "三兄弟" :op2 "联盟")))
        :ARG1 (s13gs / 攻势
            :mod (s13dm / 大规模)
            :mod (s13lj / 叛军)
            :ARG1-of (s13id / identity-91
                :ARG2 (s13act / 行动-01 :name (s13nm / name :op1 "1027" :op2 "行动"))
                :aspect state))
        :place (s13xb / 西部 :part-of (s13co / 国 :mod (s13gai / 该)))
        :mod (s13qia / 恰逢-00)
        :aspect performance)
    :op4 (s13cf / 占领-01
        :ARG0 s13act
        :ARG1 (s13and3 / and
            :op1 (s13jd / 基地 :quant 80 :unit (s13ge / 个))
            :op2 (s13jz / 阵地 :quant 220 :unit (s13g2 / 个) :mod (s13jz2 / 军政府))
            :op3 (s13ch / 城镇 :quant (s13jjj / 几)))
        :temporal (s13qian / 之前 :op1 (s13d2 / date-entity :year 2023 :month 11 :day 28))
        :mod (s13cg / 成功-01 :ARG0 s13act)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14s / 发生-01
    :ARG0 (s14fg / 反攻-01 :mod (s14yx / 一系列) :aspect performance)
    :ARG1 (s14inc / 包括-01
        :ARG0 s14fg
        :ARG1 (s14and / and
            :op1 (s14wk / 围困-01
                :ARG0 (s14xx / 行动-01 :name (s14nm / name :op1 "1111" :op2 "行动"))
                :ARG1 (s14lg / city :name (s14nl / name :op1 "垒固") :mod (s14sc / 首府 :mod (s14zh / 州)))
                :aspect performance)
            :op2 (s14ch / 爆发-01
                :ARG0 (s14fj / 部队 :mod (s14jz / 军政府) :mod (s14fz / 反))
                :ARG1 (s14cc / 冲突-01 :ARG0 s14fj :aspect performance)
                :place (s14and2 / and
                    :op1 (s14rak / state :name (s14n1 / name :op1 "若开" :op2 "邦"))
                    :op2 (s14bei / 北部 :part-of (s14qin / state :name (s14n2 / name :op1 "钦" :op2 "邦"))))
                :mod (s14cx / 重新)
                :aspect performance))
        :aspect state)
    :temporal (s14d / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15qu / 夺取-01
        :ARG0 (s15wz / 武装 :mod (s15jz / 军政府) :mod (s15fz / 反))
        :ARG1 (s15gl / city
            :name (s15n2 / name :op1 "高林")
            :mod (s15sg / 县级)
            :part-of (s15sj / local-region :name (s15n3 / name :op1 "实皆") :mod (s15dq / 地区)))
        :mod (s15xia / 之下
            :op1 (s15gs / 攻势
                :ARG0-of (s15qi / 起自-01
                    :ARG1 (s15act / 行动-01 :name (s15nm / name :op1 "1027" :op2 "行动"))
                    :aspect state)))
        :temporal (s15d1 / date-entity :year 2023 :month 11)
        :aspect performance)
    :op2 (s15zh / 占领-01
        :ARG0 s15wz
        :ARG1 (s15lk / city
            :name (s15nl / name :op1 "老街")
            :mod (s15sh / 首府)
            :part-of (s15gk / state :name (s15n5 / name :op1 "果敢" :op2 "自治区")))
        :temporal (s15d2 / date-entity :year 2024 :month 1)
        :aspect performance)
    :op3 (s15shou / 收复-01
        :ARG0 (s15jd / 部队 :mod (s15jz2 / 军政府))
        :ARG1 s15gl
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16cx / 继续-01
        :ARG1 (s16xing / 进行-02
            :ARG1 (s16act / 行动-01 :name (s16nm / name :op1 "1027" :op2 "行动"))
            :aspect activity)
        :temporal (s16h / 后
            :op1 (s16tg / 停火-01
                :ARG0 s16act
                :place (s16bei / 北部 :part-of (s16shan / state :name (s16n1 / name :op1 "掸邦")))
                :aspect performance))
        :aspect state)
    :op2 (s16lr / 落入-01
        :ARG0 (s16mh / 地区 :example (s16mz / city :name (s16nmh / name :op1 "谬杭")) :mod (s16deng / 等))
        :ARG1 (s16sh / 手 :possessor (s16rk / military :name (s16nn / name :op1 "若开" :op2 "军" :op3 "部队")))
        :temporal (s16d / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
        (present-reference :overlap s1d)
        (document-creation-time :before s1up)
        (document-creation-time :before s2d)
        (s2d :overlap s2e)
        (document-creation-time :before s3w)
        (s3w :overlap s3own)
        (document-creation-time :before s4d)
        (s4d :overlap s4e)
        (document-creation-time :before s5t)
        (s5t :overlap s5f)
        (document-creation-time :before s6k)
        (s6cu :after s6k)
        (document-creation-time :before s7d)
        (s7d :overlap s7k)
        (document-creation-time :before s8c)
        (s8a :after s8d)
        (document-creation-time :before s9d)
        (s9d :overlap s9a)
        (document-creation-time :before s10a)
        (s10a :overlap s10c)
        (document-creation-time :before s11d)
        (s11d :overlap s11c)
        (document-creation-time :before s12x)
        (s12o :overlap s12ex)
        (document-creation-time :before s13d)
        (s13d :overlap s13k)
        (s13k :overlap s13fd)
        (s13d2 :before s13cf)
        (document-creation-time :before s14d1)
        (s14d1 :overlap s14s)
        (document-creation-time :before s15d1)
        (s15d1 :overlap s15qu)
        (s15qu :after s15zh)
        (s15qu :after s15shou)
        (document-creation-time :before s16d)
        (s16d :overlap s16lr)
        (s16tg :after s16cx))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1ch)
        (author :full-affirmative s1bs)
        (author :full-affirmative s1up)
        (author :full-affirmative s1co)
        (author :full-affirmative s1zy)
        (author :full-affirmative s2t)
        (author :full-affirmative s2e)
        (author :full-affirmative s2inc)
        (author :full-affirmative s3w)
        (author :full-affirmative s3q)
        (author :full-affirmative s3x)
        (author :full-affirmative s3own)
        (author :full-affirmative s4t)
        (author :full-affirmative s4e)
        (author :full-affirmative s4need)
        (author :full-affirmative s4aid)
        (author :full-affirmative s4disp)
        (author :full-affirmative s4bd)
        (author :full-affirmative s5t)
        (author :full-affirmative s5f)
        (author :full-affirmative s6k)
        (author :full-affirmative s6u)
        (author :full-affirmative s6cu)
        (author :full-affirmative s6fq)
        (author :full-affirmative s6jj)
        (author :full-affirmative s7k)
        (author :full-affirmative s8c)
        (author :full-affirmative s8a)
        (author :full-affirmative s8d)
        (author :full-affirmative s9a)
        (author :full-affirmative s9bc)
        (author :full-affirmative s9lo)
        (author :full-affirmative s9ct)
        (author :neutral-affirmative s10h)
        (author :full-affirmative s10a)
        (author :full-affirmative s10c)
        (author :full-affirmative s10bao)
        (author :full-affirmative s11t)
        (author :full-affirmative s11c)
        (author :full-affirmative s11ccd)
        (author :full-affirmative s11c2)
        (author :full-affirmative s12o)
        (author :full-affirmative s12ex)
        (author :full-affirmative s13k)
        (author :full-affirmative s13m)
        (author :full-affirmative s13pu)
        (author :full-affirmative s13kf)
        (author :full-affirmative s13ld)
        (author :full-affirmative s13fd)
        (author :full-affirmative s13cf)
        (author :full-affirmative s14s)
        (author :full-affirmative s14fg)
        (author :full-affirmative s14inc)
        (author :full-affirmative s14wk)
        (author :full-affirmative s14ch)
        (author :full-affirmative s14cc)
        (author :full-affirmative s15qu)
        (author :full-affirmative s15zh)
        (author :full-affirmative s15shou)
        (author :full-affirmative s15qi)
        (author :full-affirmative s16cx)
        (author :full-affirmative s16xing)
        (author :full-affirmative s16tg)
        (author :full-affirmative s16lr))
    :coref ((s1c3 :same-entity s4cn)
        (s4cn :same-entity s11co)
        (s11co :same-entity s13co)
        (s2mil :same-entity s3mil)
        (s3mil :same-entity s10jun)
        (s10jun :same-entity s11j)
        (s11j :same-entity s13j)
        (s5o :subset-of s4un)
        (s6o :same-entity s7o)
        (s6jf :same-entity s8g)
        (s8g :same-entity s13jz2)
        (s13jz2 :same-entity s14jz)
        (s14jz :same-entity s15jz)
        (s9zq :subset-of s10sup)
        (s1co :same-event s6cu)
        (s6cu :same-event s9bc)
        (s12st :same-entity s14qin)
        (s13gs :same-event s15gs)
        (s13act :same-event s15act)
        (s15act :same-event s16act)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :aspect state
    :ARG1 (s1w / 内战
        :mod (s1c / country
            :name (s1cn / name :op1 "缅甸"))
        :temporal (s1z / 至今
            :op1 (s1d / date-entity :year 2021))
        :ARG1-of (s1ac / 称为-01
            :aspect performance
            :ARG2 (s1m / and
                :op1 (s1g / 革命
                    :mod (s1sp / 春季)
                    :mod s1c)
                :op2 (s1pd / 保卫战
                    :mod (s1pp / 人民)))))
    :ARG2 (s1x / 内战
        :quant 1
        :unit (s1ch / 场)
        :ARG1-of (s1y / 伴随-01
            :aspect activity
            :ARG2 (s1l / 内乱
                :mod s1c
                :mod (s1ln / 长期)))
        :ARG1-of (s1ci / 持续-01
            :aspect activity)
        :ARG1-of (s1ry / have-reason-91
            :ARG1 (s1up / 升级-01
                :ARG1 s1l
                :aspect performance)
            :ARG2 (s1zb / 镇压-01
                :aspect performance
                :ARG1 (s1hd / 活动
                    :mod (s1kz / 抗议-01
                        :aspect performance
                        :mod (s1fz / 反)
                        :ARG1 (s1pb / 政变-01
                            :aspect performance)))))))

# ::snt 2
# sentence level graph:
(s2bh / 包括-01
    :aspect state
    :ARG0 (s2s / 士兵
        :quant (s2q / 数千)
        :unit (s2u / 名)
        :ARG1-of (s2bz / 不战而降-01
            :aspect performance))
    :ARG1 (s2g / 将军
        :quant 6
        :unit (s2u2 / 名)
        :possessor (s2gf / military
            :name (s2mn / name :op1 "缅甸" :op2 "国防军")
            :mod (s2zc / 该)
            :mod (s2zz / 政权)))
    :temporal (s2z / 截至
        :op1 (s2d / date-entity :year 2024 :month 2)))

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :aspect performance
    :ARG0 (s3g / 观察家
        :quant 1
        :unit (s3q / 群))
    :ARG1 (s3j / and
        :op1 (s3k / 强大-01
            :aspect state
            :ARG1 (s3m / 军队
                :mod (s3ml / 仍然)
                :possessor (s3c / military
                    :name (s3cn / name :op1 "缅军"))))
        :op2 (s3l / 装备-01
            :aspect state
            :ARG1 s3m
            :mod (s3lj / 精良))
        :op3 (s3o / 拥有-01
            :aspect state
            :ARG0 s3c
            :ARG1 (s3y / and
                :op1 (s3al / 盟友
                    :mod (s3wb / 外部))
                :op2 (s3zr / 资源
                    :mod (s3jj / 经济)))))))

# ::snt 4
# sentence level graph:
(s4e / 估计-01
    :aspect performance
    :ARG0 (s4un / international-organization
        :name (s4n / name :op1 "联合国" :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x / 需要-01
            :aspect state
            :ARG0 (s4p / person
                :quant "1760万"
                :unit (s4u / 人))
            :ARG1 (s4hh / 援助-01
                :aspect state
                :mod (s4rd / 人道)))
        :op2 (s4y / 流离失所-01
            :aspect performance
            :ARG0 (s4p2 / person
                :quant "160万"
                :unit (s4u2 / 人))
            :place (s4j / 境内))
        :op3 (s4zz / 摧毁-01
            :aspect performance
            :ARG1 (s4bd / 建筑
                :quant (s4cg / 超过 :op1 55000)
                :unit (s4u3 / 座)
                :mod (s4mm / 民用))))
    :temporal (s4z / 截至
        :op1 (s4d / date-entity :year 2023 :month 3))
    :temporal (s4yi / 以来
        :op1 (s4bz / 政变-01
            :aspect performance
            :temporal (s4d2 / date-entity :year 2021 :month 2))))

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :aspect performance
    :ARG0 (s5o / international-organization
        :name (s5on / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
        :ARG1-of (s5i / identity-91
            :aspect state
            :ARG2 (s5oc / organization
                :name (s5on2 / name :op1 "UNOCHA"))))
    :ARG1 (s5f / 逃往-01
        :aspect performance
        :ARG0 (s5p / person
            :quant (s5q / 多 :op1 40000)
            :unit (s5u / 人))
        :ARG1 (s5a / and
            :op1 (s5c1 / country
                :name (s5cn1 / name :op1 "孟加拉"))
            :op2 (s5c2 / country
                :name (s5cn2 / name :op1 "印度"))
            :op3 (s5c3 / country
                :name (s5cn3 / name :op1 "泰国"))
            :mod (s5l / 邻国))))

# ::snt 6
# sentence level graph:
(s6k / 开始-01
    :aspect performance
    :ARG0 (s6d / 反对派)
    :ARG1 (s6a / and
        :op1 (s6u / 联合-03
            :aspect performance
            :ARG1 s6d
            :place (s6g / government-organization
                :name (s6gn / name :op1 "民族" :op2 "团结" :op3 "政府")))
        :op2 (s6f / 发起-01
            :aspect performance
            :ARG0 s6d
            :ARG1 (s6j / 进攻-01
                :aspect performance
                :ARG1 (s6jj / 军政府))))
    :temporal (s6h / 后
        :op1 (s6y / 政变-01
            :aspect performance)))

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :aspect performance
    :ARG0 (s7f / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7d / 大片)
        :ARG1-of (s7x / 稀少-01
            :aspect state
            :ARG1 (s7p / 人口)))
    :temporal (s7y / 到
        :op1 (s7d2 / date-entity :year 2022)))

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8q / 驱逐-01
        :aspect performance
        :ARG1 (s8p / person
            :quant (s8n / 数万)
            :unit (s8u / 人)))
    :ARG2 (s8a / 袭击-01
        :aspect performance
        :ARG0 (s8g / 军政府)
        :place (s8c / and
            :op1 (s8v / 村庄
                :mod (s8x / 许多))
            :op2 (s8t / 城镇))))

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :aspect performance
    :ARG0 (s9m / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9o / have-org-role-91
            :aspect state
            :ARG2 (s9g / government-organization
                :name (s9gn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9r / 主席)))
    :ARG1 (s9lo / 失去-01
        :aspect performance
        :ARG0 s9m
        :ARG1 (s9c / 控制-01
            :aspect state
            :ARG1 (s9ter / 镇区
                :quant (s9q / 超过 :op1 (s9t / 三分之一))
                :mod (s9st / 稳定))))
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9y / 际
        :op1 (s9z / 周年
            :quant (s9l / 两)
            :mod (s9p / 政变-01
                :aspect performance))))

# ::snt 10
# sentence level graph:
(s10z / 指出-01
    :aspect performance
    :ARG0 (s10o / 观察员
        :mod (s10i / 独立))
    :ARG1 (s10a / and
        :op1 (s10dg / have-degree-91
            :ARG1 (s10sz / 数字
                :mod (s10sj / 实际))
            :ARG2 (s10g / 高-01
                :aspect state)
            :ARG3 (s10duo / 多))
        :op2 (s10dc / have-concession-91
            :ARG1 (s10kz / 控制-01
                :aspect state
                :ARG0 (s10mil / military
                    :name (s10mn / name :op1 "缅军"))
                :ARG1 (s10sub / 镇区
                    :quant 72
                    :unit (s10g2 / 个)
                    :mod (s10zy / 只有)
                    :ARG1-of (s10inc / include-91
                        :ARG2 (s10wh / 镇区
                            :quant 330
                            :unit (s10g3 / 个)))))
            :ARG2 (s10bao / 包括-01
                :aspect state
                :ARG0 (s10zl / 镇区
                    :mod (s10zhe / 这些))
                :ARG1 (s10zh / 中心
                    :quant (s10sz2 / 所有)
                    :mod (s10zhu / 主要)
                    :mod (s10rk / 人口))))))

# ::snt 11
# sentence level graph:
(s11ca / have-concession-91
    :ARG1 (s11k1 / 控制-01
        :aspect performance
        :ARG0 (s11m / military
            :name (s11mn / name :op1 "缅军"))
        :ARG1 (s11l / 领土
            :possessor (s11co / country
                :mod (s11gd / 该))
            :quant (s11q / 不到
                :op1 (s11pe / percentage-entity :value 40)))
        :temporal (s11z / 截至
            :op1 (s11d / date-entity :year 2023 :month 10)))
    :ARG2 (s11kz / 坚称-01
        :aspect performance
        :ARG0 s11m
        :ARG1 (s11k2 / 控制-01
            :aspect state
            :ARG0 s11m
            :ARG1 (s11t / 乡镇
                :quant 330
                :unit (s11g2 / 个)
                :possessor s11co)
            :ARG2 (s11ap / 约
                :op1 (s11x / 三分之二)))))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 占领-01
        :aspect performance
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :mod (s12st / state
                :name (s12sn / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :mod (s12bf / 大部分)
            :possessor s12st)
        :temporal (s12yh / 下半年
            :op1 (s12y / date-entity :year 2023)))
    :op2 (s12e / exist-91
        :aspect state
        :ARG1 (s12and / and
            :op1 (s12c / 地区
                :mod (s12cs / 城市))
            :op2 (s12bd / 沿线
                :mod (s12bo / 边境)))
        :ARG2 (s12fz / 分子
            :quant (s12sn2 / 少数)
            :mod (s12wg / 顽固))
        :mod (s12jj / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 开始-01
        :aspect performance
        :ARG0 (s13m / military
            :name (s13mn / name :op1 "缅军"))
        :ARG1 (s13f / 面临-01
            :aspect state
            :ARG0 s13m
            :ARG1 (s13q / 问题
                :mod (s13r / 人力)))
        :temporal (s13d / date-entity :year 2023 :month 10))
    :op2 (s13cc / 普遍-01
        :aspect state
        :ARG1 (s13q2 / 情况
            :mod (s13y / 开小差)
            :mod (s13sg / 士气低落)
            :mod (s13jz / 极为)))
    :op3 (s13fa / 发动-01
        :aspect performance
        :ARG0 (s13and / and
            :op1 (s13pd / armed-organization
                :name (s13pn / name :op1 "人民" :op2 "防卫军" :op3 "PDF"))
            :op2 (s13lm / organization
                :name (s13nb / name :op1 "三兄弟" :op2 "联盟")))
        :place (s13wb / 西部
            :part-of (s13c / country
                :mod (s13g / 该)))
        :ARG1 (s13atk / 攻势
            :mod (s13lg / 大规模)
            :mod (s13rb / 叛军)
            :ARG1-of (s13id / identity-91
                :aspect state
                :ARG2 (s13act / 行动
                    :name (s13nn / name :op1 "1027")))))
    :op4 (s13oc / 占领-01
        :aspect performance
        :ARG0 s13act
        :mod (s13cg / 成功)
        :ARG1 (s13and2 / and
            :op1 (s13jd / 基地
                :quant 80
                :unit (s13g4 / 个))
            :op2 (s13zd / 阵地
                :quant 220
                :unit (s13g5 / 个)
                :mod (s13jd2 / 军政府))
            :op3 (s13cs2 / 城镇
                :quant (s13jg / 几)))
        :temporal (s13bf / 之前
            :op1 (s13d2 / date-entity :year 2023 :month 11 :day 28))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 发生-01
        :aspect performance
        :ARG1 (s14fa / 反攻-01
            :quant (s14yx / 一系列)
            :part (s14bao / 行动
                :name (s14an / name :op1 "1111")
                :ARG1 (s14wg / 围困-01
                    :aspect performance
                    :ARG1 (s14city / city
                        :name (s14cn / name :op1 "垒固")
                        :mod (s14sh / 州)))))
        :temporal (s14dt / and
            :op1 (s14d1 / date-entity :year 2023 :month 10)
            :op2 (s14d2 / date-entity :year 2023 :month 11)))
    :op2 (s14bf / 爆发-01
        :aspect performance
        :mod (s14chong / 重新)
        :ARG0 (s14bd / 部队
            :mod (s14fm / 反军政府))
        :ARG1 (s14cf / 冲突)
        :place (s14pl / and
            :op1 (s14ra / state
                :name (s14rn / name :op1 "若开"))
            :op2 (s14qn / 北部
                :part-of (s14qs / state
                    :name (s14qn2 / name :op1 "钦"))))))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15k / 夺取-01
        :aspect performance
        :ARG0 (s15wq / 武装
            :mod (s15fg / 反军政府))
        :ARG1 (s15g / city
            :name (s15gn / name :op1 "高林")
            :mod (s15xj / 县级)
            :part-of (s15sd / local-region
                :name (s15sn / name :op1 "实皆" :op2 "地区")))
        :temporal (s15dt / 上旬
            :op1 (s15d / date-entity :year 2023 :month 11)))
    :op2 (s15sh / 收复-01
        :aspect performance
        :ARG0 (s15jd / 部队
            :mod (s15jn / 军政府))
        :ARG1 s15g)
    :op3 (s15z / 占领-01
        :aspect performance
        :ARG0 s15wq
        :ARG1 (s15lj / city
            :name (s15ln / name :op1 "老街")
            :possessor (s15gk / local-region
                :name (s15gkn / name :op1 "果敢")
                :mod (s15ok / 自治区)))
        :temporal (s15yn / 上旬
            :op1 (s15d2 / date-entity :year 2024 :month 1))))

# ::snt 16
# sentence level graph:
(s16c / and
    :op1 (s16j / 继续-01
        :aspect process
        :ARG1 (s16xj / 进行-02
            :aspect activity
            :ARG1 (s16act / 行动
                :name (s16an / name :op1 "1027")))
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :aspect performance
                :place (s16nb / 北部
                    :part-of (s16sb / state
                        :name (s16sbn / name :op1 "掸邦"))))))
    :op2 (s16lk / 落入-01
        :aspect performance
        :ARG0 (s16dz / 地区
            :name (s16dzn / name :op1 "谬杭"))
        :ARG1 (s16sh2 / 手
            :possessor (s16ar / armed-organization
                :name (s16arn / name :op1 "若开" :op2 "军部队")))
        :temporal (s16dt / date-entity :year 2024 :month 2)))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
        (document-creation-time :before s2bh)
        (document-creation-time :before s3w)
        (document-creation-time :before s4e)
        (s4d :overlap s4e)
        (document-creation-time :before s5b)
        (s5b :before s5f)
        (document-creation-time :before s6k)
        (s6y :after s6k)
        (document-creation-time :before s7k)
        (s7d2 :overlap s7k)
        (document-creation-time :before s8h)
        (document-creation-time :before s9a)
        (s9d :overlap s9a)
        (document-creation-time :before s10z)
        (document-creation-time :before s11ca)
        (document-creation-time :before s12a)
        (document-creation-time :before s13a)
        (document-creation-time :before s14a)
        (document-creation-time :before s15a)
        (document-creation-time :before s16c))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1ac)
        (author :full-affirmative s1y)
        (author :full-affirmative s1ci)
        (author :full-affirmative s1up)
        (author :full-affirmative s1zb)
        (author :full-affirmative s1pb)
        (author :full-affirmative s2bh)
        (author :full-affirmative s2bz)
        (author :full-affirmative s3w)
        (author :full-affirmative s3k)
        (author :full-affirmative s3l)
        (author :full-affirmative s3o)
        (author :full-affirmative s4e)
        (author :full-affirmative s4x)
        (author :full-affirmative s4hh)
        (author :full-affirmative s4y)
        (author :full-affirmative s4zz)
        (author :full-affirmative s4bz)
        (author :full-affirmative s5b)
        (author :full-affirmative s5f)
        (author :full-affirmative s6k)
        (author :full-affirmative s6u)
        (author :full-affirmative s6f)
        (author :full-affirmative s6j)
        (author :full-affirmative s6y)
        (author :full-affirmative s7k)
        (author :full-affirmative s7x)
        (author :full-affirmative s8q)
        (author :full-affirmative s8a)
        (author :full-affirmative s9a)
        (author :full-affirmative s9lo)
        (author :full-affirmative s9c)
        (author :full-affirmative s9p)
        (author :full-affirmative s10z)
        (author :full-affirmative s10kz)
        (author :full-affirmative s10bao)
        (author :neutral-affirmative s10g)
        (author :full-affirmative s11k1)
        (author :full-affirmative s11kz)
        (author :full-affirmative s11k2)
        (author :full-affirmative s12p)
        (author :full-affirmative s12e)
        (author :full-affirmative s13k)
        (author :full-affirmative s13f)
        (author :full-affirmative s13cc)
        (author :full-affirmative s13fa)
        (author :full-affirmative s13oc)
        (author :full-affirmative s14f)
        (author :full-affirmative s14fa)
        (author :full-affirmative s14bf)
        (author :full-affirmative s15k)
        (author :full-affirmative s15sh)
        (author :full-affirmative s15z)
        (author :full-affirmative s16j)
        (author :full-affirmative s16t)
        (author :full-affirmative s16lk))
    :coref ((s3c :same-entity s10mil)
        (s10mil :same-entity s11m)
        (s11m :same-entity s13m)
        (s6d :same-entity s7f)
        (s6jj :same-entity s8g)
        (s1c :same-entity s11co)
        (s5o :subset-of s4un)
        (s13act :same-event s16act)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1w / war
            :name (s1n4 / name
                :op1 "缅甸"
                :op2 "内战")
            :ARG1-of (s1x10 / 称为-01
                :ARG2 (s1a2 / and
                    :op1 (s1x19 / 缅甸春季革命)
                    :op2 (s1x4 / 人民保卫战))
                :aspect state
                :mod (s1x / 也))
            :temporal (s1x7 / 至今-01
                :op1 (s1d / date-entity
                    :year 2021)))
        :ARG2 (s1x2 / 内战
            :ARG0-of (s1x3 / 持续-01
                :aspect activity)
            :unit (s1x8 / 场)
            :quant 1
            :ARG1-of (s1x5 / 伴随-01
                :ARG0 (s1x14 / 内乱
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "缅甸"))
                    :mod (s1x17 / 长期))
                :aspect activity)))
    :ARG2 (s1h / have-cause-91
        :ARG1 (s1x24 / 升级-02
            :ARG0 (s1x18 / 内乱
                :place (s1c2 / country
                    :name (s1n2 / name
                        :op1 "缅甸")))
            :extent (s1x25 / 大幅)
            :aspect performance)
        :ARG2 (s1a5 / and
            :op1 (s1x15 / 政变-01
                :mod (s1x16 / 军事)
                :year 2021
                :aspect performance)
            :op2 (s1x11 / 镇压-01
                :ARG1 (s1x13 / 活动
                    :mod (s1x21 / 抗议)
                    :topic (s1x26 / 反政变))
                :manner (s1x12 / 暴力)
                :aspect performance
                :mod (s1x9 / 随后)))))

# ::snt 2
# sentence level graph:
(s2x / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2x2 / 士兵
            :unit (s2x3 / 名)
            :quant (s2x4 / 数千))
        :op2 (s2h / have-org-role-91
            :ARG1 (s2o / organization
                :name (s2n / name
                    :op1 "缅甸"
                    :op2 "国防军")
                :possessor-of (s2x9 / 政权
                    :mod (s2x6 / 该
                        :refer-person 3rd
                        :refer-number singular)))
            :ARG2 (s2x8 / 将军
                :quant 6
                :unit (s2x7 / 名)))
        :mod (s2x5 / 包括))
    :aspect performance
    :temporal (s2x11 / 截至
        :op1 (s2d2 / date-entity
            :year 2024
            :month 2)))

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3x2 / 观察家
        :unit (s3x3 / 群)
        :quant 1)
    :ARG1 (s3a / and
        :op1 (s3a3 / and
            :op1 (s3x13 / 强大-01
                :ARG0 (s3x5 / 军队
                    :part (s3m2 / military
                        :name (s3n2 / name
                            :op1 "缅军")))
                :aspect state)
            :op2 (s3x14 / 精良-01
                :ARG0-of (s3x15 / 装备)
                :aspect state)
            :mod (s3x4 / 仍然))
        :op2 (s3h2 / have-91
            :ARG0 s3x5
            :ARG1 (s3a2 / and
                :op1 (s3x8 / 盟友
                    :mod (s3x9 / 外部))
                :op2 (s3x10 / 资源
                    :mod (s3x11 / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 估计-01
    :ARG0 (s4i2 / international-organization
        :name (s4n / name
            :op1 "联合国"
            :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x2 / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4x20 / 1760万)
                :unit (s4x21 / 人))
            :ARG1 (s4x11 / 援助
                :mod (s4x12 / 人道))
            :aspect state)
        :op2 (s4x3 / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4x9 / 160万)
                :unit (s4x10 / 人))
            :place (s4x15 / 境内)
            :aspect state)
        :op3 (s4x4 / 摧毁-01
            :ARG1 (s4x16 / 建筑
                :mod (s4x17 / 民用)
                :unit (s4x18 / 座)
                :quant (s4x5 / 55000
                    :mod (s4x6 / 超过)))
            :aspect performance))
    :temporal (s4x7 / 自
        :time (s4d / date-entity
            :year 2021
            :month 2)
        :temporal-of (s4x8 / 政变-01))
    :temporal (s4x19 / 截至
        :time (s4d2 / date-entity
            :year 2023
            :month 3))
    :aspect performance
    :place (s4c2 / country
        :name (s4n2 / name
            :op1 "缅甸")))

# ::snt 5
# sentence level graph:
(s5x / 表示-01
    :ARG0 (s5i2 / international-organization
        :name (s5n / name
            :op1 "联合国"
            :op2 "人道"
            :op3 "事务"
            :op4 "协调"
            :op5 "厅"
            :op6 "（"
            :op7 "UNOCHA"
            :op8 "）"))
    :ARG1 (s5x2 / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5x4 / 4万多)
            :unit (s5x3 / 人)
            :mod (s5x6 / 已)
            :aspect performance)
        :ARG1 (s5x5 / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5n2 / name
                        :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name
                        :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name
                        :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6x11 / 联合-01
        :ARG0 (s6x2 / 反对派)
        :place (s6g / government-organization
            :name (s6n / name
                :op1 "民族"
                :op2 "团结"
                :op3 "政府")
            :mod (s6x6 / 周围))
        :ARG1-of (s6x13 / 开始-01
            :aspect performance)
        :aspect activity)
    :op2 (s6x14 / 发起-01
        :ARG0 s6x2
        :ARG1 (s6x15 / 进攻-01
            :ARG1 (s6x16 / 军政府)
            :aspect performance)
        :aspect performance)
    :duration (s6t / temporal-quantity
        :temporal (s6x7 / 后
            :op1 (s6x8 / 政变-01))
        :mod (s6x9 / 里)
        :quant (s6x10 / 几)
        :unit (s6x12 / 个月)))

# ::snt 7
# sentence level graph:
(s7x / 控制-01
    :ARG0 (s7x2 / 反对派)
    :ARG1 (s7x3 / 领土
        :mod (s7b / but-91
            :op1 (s7x7 / 大片)
            :op2 (s7x8 / 稀少-01
                :ARG0-of (s7x9 / 人口))))
    :aspect performance
    :temporal (s7x4 / 到
        :op1 (s7d / date-entity
            :year 2022)))

# ::snt 8
# sentence level graph:
(s8x / 导致-01
    :ARG1 (s8x2 / 袭击-01
        :ARG0 (s8x9 / 军政府)
        :place (s8a / and
            :op1 (s8x4 / 村庄)
            :op2 (s8x5 / 城镇)
            :quant (s8x3 / 许多))
        :aspect performance)
    :ARG2 (s8x6 / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8x10 / 数万)
            :unit (s8x11 / 人))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 承认-01
    :ARG0 (s9i / individual-person
        :name (s9n / name
            :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9o / organization
                :name (s9n2 / name
                    :op1 "国家"
                    :op2 "行政"
                    :op3 "委员会"))
            :ARG3 (s9x2 / 主席)))
    :ARG1 (s9x6 / 失去-01
        :ARG1 (s9x3 / 控制-01
            :ARG1 (s9x7 / 镇区
                :quant (s9x11 / 三分之一
                    :mod (s9x12 / 超过)))
            :aspect performance
            :manner (s9x5 / 稳定))
        :aspect performance)
    :temporal (s9d / date-entity
        :year 2023
        :month 2
        :temporal-of (s9x8 / 政变-01
            :quant 2
            :unit (s9x13 / 周年)
            :mod (s9x4 / 际)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 观察员
        :mod (s10x3 / 独立))
    :ARG1 (s10a / and
        :op1 (s10x4 / 高-02
            :ARG1 (s10x5 / 数字
                :mod (s10x6 / 实际))
            :degree (s10x9 / 得多)
            :aspect state
            :mod (s10x8 / 要)
            :mod (s10x7 / 可能))
        :op2 (s10x10 / 控制-01
            :ARG0 (s10x11 / 缅军)
            :ARG1 (s10x12 / 镇区
                :quant 72
                :unit (s10x13 / 个)
                :mod (s10x16 / 只有)
                :part (s10i2 / implicit-argument
                    :quant 330
                    :unit (s10x14 / 个)))
            :concession (s10x17 / 包括-01
                :ARG1 (s10x18 / 镇区
                    :quant (s10x19 / 这些))
                :ARG2 (s10x20 / 中心
                    :quant (s10x21 / 所有)
                    :mod (s10x22 / 主要)
                    :mod (s10x23 / 人口))
                :aspect state)
            :aspect activity
            :mod (s10x15 / 仍))))

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11x / 控制-01
        :ARG0 (s11x4 / 缅军)
        :ARG1 (s11x10 / 领土
            :quant (s11x11 / 不到-01
                :ARG0 (s11p / percentage-entity
                    :value 40))
            :possessor-of (s11x12 / 该国
                :refer-number singular))
        :aspect performance
        :temporal (s11x9 / 截至
            :op1 (s11d2 / date-entity
                :year 2023
                :month 10)))
    :ARG2 (s11x2 / 坚称-01
        :ARG0 (s11p2 / person
            :refer-person 3rd
            :refer-number plural
            :mod (s11x7 / 自己))
        :ARG1 (s11x3 / 控制-02
            :ARG1 (s11x5 / 乡镇
                :unit (s11x13 / 个)
                :possessor s11x12
                :quant (s11x6 / 三分之二
                    :ratio-of 330))
            :aspect activity)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name
                :op1 "钦兰"
                :op2 "国防军")
            :possessor-of (s12x4 / 钦邦))
        :ARG1 (s12x5 / 地区
            :quant (s12x6 / 大部分)
            :possessor-of (s12x7 / 该邦
                :refer-number singular))
        :temporal (s12x17 / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12x14 / 分子
            :mod (s12x15 / 顽固)
            :quant (s12x16 / 少数))
        :place (s12a2 / and
            :op1 (s12x3 / 城市
                :mod (s12x8 / 地区))
            :op2 (s12x11 / 边境
                :mod (s12x13 / 沿线)
                :possessor-of (s12c2 / country-region
                    :name (s12n3 / name
                        :op1 "印缅"))))
        :aspect state
        :mod (s12x2 / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13a2 / and
        :op1 (s13x / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name
                    :op1 "缅军"))
            :ARG1 (s13x2 / 问题
                :mod (s13x3 / 人力))
            :ARG1-of (s13x4 / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity
                :year 2023
                :month 10)
            :aspect state)
        :op2 (s13x5 / 普遍-01
            :degree (s13x6 / 极为)
            :ARG0-of (s13x7 / 情况
                :mod (s13a3 / and
                    :op1 (s13x8 / 开小差-00)
                    :op2 (s13x9 / 低落-01
                        :ARG0 (s13x10 / 士气))))
            :aspect state)
        :temporal (s13x29 / 恰逢
            :op1 (s13x11 / 发动-01
                :ARG0 (s13a4 / and
                    :op1 (s13m3 / military
                        :name (s13n4 / name
                            :op1 "人民"
                            :op2 "防卫军"
                            :op3 "PDF"))
                    :op2 (s13m2 / military
                        :name (s13n3 / name
                            :op1 "三兄弟"
                            :op2 "联盟")))
                :ARG1 (s13x15 / 攻势
                    :mod (s13x16 / 大规模)
                    :mod (s13x30 / 叛军)
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13w / war
                            :name (s13n2 / name
                                :op1 "1027"
                                :op2 "行动"))))
                :aspect activity
                :place (s13x13 / 该国
                    :part-of (s13x14 / 西部)
                    :refer-number singular))))
    :op2 (s13x17 / 占领-01
        :ARG1 (s13a5 / and
            :op1 (s13x23 / 基地
                :quant 80
                :unit (s13x24 / 个))
            :op2 (s13x21 / 阵地
                :quant 220
                :unit (s13x22 / 个)
                :possessor-of (s13x28 / 军政府))
            :op3 (s13x25 / 城镇
                :unit (s13x26 / 个)
                :quant (s13x27 / 几)))
        :duration (s13x18 / 行动
            :mod (s13x19 / 该
                :refer-number singular))
        :manner (s13x20 / 成功)
        :temporal (s13x12 / 之前
            :op1 (s13d3 / date-entity
                :year 2023
                :month 11
                :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 发生-01
    :ARG1 (s14a / 反攻
        :quant (s14x4 / 一系列)
        :place (s14a3 / and
            :op1 (s14m2 / military
                :name (s14n5 / name
                    :op1 "若开"
                    :op2 "邦"))
            :op2 (s14s2 / state
                :name (s14n6 / name
                    :op1 "钦"
                    :op2 "邦")))
        :ARG1-of (s14h / have-example-91
            :ARG2 (s14a2 / and
                :op1 (s14w / war
                    :name (s14n4 / name
                        :op1 "1111"
                        :op2 "行动")
                    :place (s14c / city
                        :name (s14n2 / name
                            :op1 "垒固")
                        :mod (s14x8 / 首府)
                        :part (s14s3 / state
                            :name (s14n7 / name
                                :op1 "围困"
                                :op2 "州"))))
                :op2 (s14x2 / 爆发-01
                    :ARG0 (s14x6 / 部队
                        :mod (s14x7 / 反军政府))
                    :ARG1 (s14x5 / 冲突)
                    :aspect performance
                    :ARG0-of (s14x3 / 重新-01)))))
    :aspect performance
    :temporal (s14d / date-entity
        :year 2023
        :month (s14a4 / and
            :op1 10
            :op2 11)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 夺取-01
        :ARG0 (s15m / military
            :name (s15n4 / name
                :op1 "反"
                :op2 "军政府"
                :op3 "武装"))
        :ARG1 (s15l / 城镇
            :name (s15n / name
                :op1 "高林")
            :place (s15d / 地区
                :name (s15x4 / 实皆))
            :level (s15x3 / 县级)
            :ARG1-of (s15x5 / 收复-01
                :ARG0 (s15x7 / 部队
                    :possessor-of (s15m2 / military
                        :name (s15n2 / name
                            :op1 "军政府")))
                :temporal (s15x6 / 后)))
        :temporal (s15t / date-entity
            :year 2023
            :month 11
            :part-of (s15x8 / 上旬))
        :aspect performance
        :start (s15o / 攻势
            :mod (s15w / war
                :name (s15n5 / name
                    :op1 "1027"
                    :op2 "行动"))
            :mod (s15x9 / 起自)))
    :op2 (s15x2 / 占领-01
        :ARG1 (s15c / 首府
            :name (s15n3 / name
                :op1 "老街")
            :place (s15z / 自治区
                :name (s15x10 / 果敢)))
        :time (s15t2 / date-entity
            :year 2024
            :month 1
            :part-of (s15x11 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name
                :op1 "1027"
                :op2 "行动"))
        :aspect activity
        :ARG1-of (s16x3 / 继续-01)
        :temporal (s16x8 / 后
            :op1 (s16x9 / 停火-01
                :aspect performance)
            :place (s16x5 / 掸邦
                :part (s16x6 / 北部))))
    :op2 (s16x7 / 落入-01
        :ARG0 (s16x13 / 地区
            :example (s16c3 / county
                :name (s16n2 / name
                    :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name
                :op1 "若开"
                :op2 "军部队"))
        :time (s16d / date-entity
            :year 2024
            :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i2)
        (document-creation-time :before s1x15)
        (s1x15 :after s1x11)
        (document-creation-time :overlap s2x)
        (document-creation-time :before s3x)
        (document-creation-time :overlap s3x13)
        (document-creation-time :overlap s3x14)
        (document-creation-time :before s4x)
        (document-creation-time :before s4x2)
        (document-creation-time :before s4x3)
        (document-creation-time :before s4x4)
        (document-creation-time :before s5x)
        (document-creation-time :before s5x2)
        (document-creation-time :before s7x)
        (document-creation-time :before s8x)
        (document-creation-time :before s8x2)
        (document-creation-time :before s8x6)
        (s8x2 :after s8x6)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x6)
        (s6x13 :before s9x8)
        (document-creation-time :before s10x)
        (document-creation-time :overlap s10x4)
        (document-creation-time :overlap s10x17)
        (document-creation-time :before s11x2)
        (document-creation-time :before s11x)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x8)
        (document-creation-time :before s13x)
        (document-creation-time :before s13x5)
        (document-creation-time :before s13x11)
        (document-creation-time :before s13x17)
        (s13d :after s13x17)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x2)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x2)
        (s15x :after s15x2)
        (document-creation-time :before s16x2)
        (document-creation-time :before s16x7)
        (s15x2 :after s16x7))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x21)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x5)
        (root :modal author)
        (author :full-negative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :neutral-affirmative s10x4)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x10)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x3)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x8)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x5)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x17)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x2)
        (root :modal author)
        (author :full-affirmative s16x2)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x9))
    :coref ((s6x2 :same-entity s7x2)
        (s8x9 :same-entity s6x16)
        (s4c2 :same-entity s11x9)
        (s4c2 :same-entity s11x12)
        (s11p2 :subset-of s11x7)))

### Differences between run 1 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战 ... (18 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 内战; 内战 :mod country; 内战 :mod 至今; 至今; 内战 :temporal date-entity; 称为-01 :ARG1 内战; and :op1 革命; 革命; 革命 :mod country; 革命 :mod 春季; 春季; and :op2 保卫战; 保卫战 ... (27 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 政权; 政权 :mod 该; 该; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军 ... (5 more)
  you have, the gold does not: 截至-01; 截至-01 :ARG0 date-entity; 截至-01 :ARG1 and; and :op1 不战而降-01; 不战而降-01 :ARG1 士兵; and :op2 包括-01; 包括-01; 包括-01 :ARG0 士兵; 包括-01 :ARG1 将军; 将军 :possessor military; military; military :name name; 包括-01 :aspect state; 截至-01 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; and :op1 强大-01; 强大-01; 强大-01 :ARG0 军队; 军队 :part military; 强大-01 :aspect state; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91; have-91 ... (4 more)
  you have, the gold does not: and :op1 强大-00; 强大-00; 强大-00 :ARG1 军队; 军队 :possessor military; 强大-00 :mod 仍然; 强大-00 :aspect state; and :op2 精良-00; 精良-00; 精良-00 :ARG1 军队; 精良-00 :aspect state; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and ... (1 more)
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人; 建筑 :quant 55000 ... (15 more)
  you have, the gold does not: 截至-01; 截至-01 :ARG0 date-entity; 截至-01 :ARG1 估计-01; 需要-01 :ARG0 person; person; person :quant "1760万"; person :unit 人; person :place country; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 援助-01 :aspect process; 流离失所-01 :ARG0 person; person ... (5 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; have-quant-91 :aspect performance; 邻国 :example and
  you have, the gold does not: name :op6 "UNOCHA"; 逃往-01 :ARG0 person; person; person :quant 多; 多; 多 :op1 40000; person :unit 人; include-91 :ARG2 邻国; include-91; include-91 :ARG1 and; and :op4 等; 等; include-91 :aspect state; 逃往-01 :mod 已
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; temporal-quantity :mod 里; 里; temporal-quantity :quant 几 ... (2 more)
  you have, the gold does not: and; and :op1 开始-01; 开始-01 :ARG0 反对派; 开始-01 :ARG1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place government-organization; 联合-03 :aspect process; 开始-01 :temporal 月; 月; 月 :quant 几; 月 :mod 后; 政变-01 :aspect performance; and :op2 发起-01 ... (1 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :temporal 到; 到; 到 :op1 date-entity
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 稀少-00; 稀少-00; 稀少-00 :ARG1 人口; 控制-01 :temporal date-entity
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01 :ARG1 袭击-01; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人
  you have, the gold does not: 导致-01 :ARG0 袭击-01; 村庄 :mod 许多; 导致-01 :ARG1 驱逐-01; 驱逐-01 :ARG1 person; person; person :quant 数万; person :unit 人
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: 承认-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 镇区 :quant 三分之一; 三分之一 :mod 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity ... (3 more)
  you have, the gold does not: 承认-01 :ARG0 person; person; person :name name; have-org-role-92 :ARG1 person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; have-org-role-92 :aspect state; 失去-01 :ARG0 person; 控制-01 :ARG0 person; 镇区 :quant 超过; 超过 :op1 三分之一 ... (8 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有 ... (10 more)
  you have, the gold does not: and :op1 高-00; 高-00; 高-00 :ARG1 数字; 高-00 :mod 多; 多; 高-00 :aspect state; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; include-91 :ARG1 镇区; include-91; include-91 :ARG2 镇区 ... (8 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 控制-01 :aspect performance; 控制-01 :temporal 截至; 截至; 截至 :op1 date-entity ... (15 more)
  you have, the gold does not: 截至-01; 截至-01 :ARG0 date-entity; 截至-01 :ARG1 控制-01; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 国; 国; 国 :mod 该; 该; 领土 :quant 不到; 不到 ... (21 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 占领-01 :ARG0 military; military; military :name name; 钦邦 :possessor military; 钦邦; 地区 :quant 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; 分子 :quant 少数; exist-91 :place and; and :op1 城市 ... (7 more)
  you have, the gold does not: 占领-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; armed-organization :place state; state; state :name name; name :op1 "钦邦"; state :part 地区; 地区 :mod 大部分; 下半年 :mod date-entity; date-entity; date-entity :year 2023; exist-91 :ARG1 and; and :op1 地区 ... (7 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :temporal date-entity; 面临-01 :aspect state; and :op2 普遍-01; 普遍-01; 普遍-01 :degree 极为; 情况 :ARG0 普遍-01; and :op2 低落-01; 低落-01; 低落-01 :ARG0 士气; 普遍-01 :aspect state; and :temporal 恰逢; 恰逢 ... (26 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 military; 面临-01 :aspect performance; 开始-01 :temporal date-entity; and :op2 have-degree-91; have-degree-91; have-degree-91 :ARG1 情况; 开小差-00 :aspect performance; and :op2 低落-00; 低落-00; 低落-00 :ARG1 士气; 低落-00 :aspect state; have-degree-91 :ARG2 普遍-00; 普遍-00 ... (28 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war; war; war :name name ... (15 more)
  you have, the gold does not: 发生-01 :ARG0 反攻-01; 反攻-01; 反攻-01 :mod 一系列; 反攻-01 :aspect performance; 发生-01 :ARG1 包括-01; 包括-01; 包括-01 :ARG0 反攻-01; 包括-01 :ARG1 and; and :op1 围困-01; 围困-01; 围困-01 :ARG0 行动-01; 行动-01; 行动-01 :name name; 围困-01 :ARG1 city ... (26 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级; 收复-01 :ARG1 城镇 ... (23 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 军政府; 军政府; 武装 :mod 反; 反; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; local-region :part city; local-region; local-region :name name; name :op1 "实皆" ... (26 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county ... (5 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :ARG1 行动-01; 行动-01; 行动-01 :name name; 进行-02 :aspect activity; 继续-01 :temporal 后; 停火-01 :ARG0 行动-01; 停火-01 :place 北部; state :part 北部; state; state :name name ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 强大-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :neutral-affirmative 高-02(s10)) ... (23 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (present-reference :overlap date-entity(s1)); (document-creation-time :before 升级-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 不战而降-01(s2)); (author :full-affirmative 截至-01(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 强大-00(s3)); (author :full-affirmative 精良-00(s3)); (author :full-affirmative 拥有-01(s3)); (military(s2) :same-entity military(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (author :full-affirmative 截至-01(s4)); (author :full-affirmative 援助-01(s4)); (country(s1) :same-entity country(s4)); (表示-01(s5) :overlap 逃往-01(s5)); (international-organization(s5) :subset-of international-organization(s4)); (document-creation-time :before 开始-01(s6)); (政变-01(s6) :after 开始-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 联合-03(s6)); (author :full-affirmative 政变-01(s6)); (author :full-affirmative 发起-01(s6)); (author :full-affirmative 进攻-01(s6)) ... (54 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :aspect state; 称为-01 :mod 也; 也 ... (37 more)
  you have, the gold does not: identity-91 :aspect state; identity-91 :ARG1 内战; 内战 :mod country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; 称为-01 :ARG1 内战; 称为-01 :aspect performance; and :op1 革命; 革命; 革命 :mod 春季; 春季; 革命 :mod country; and :op2 保卫战 ... (20 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 政权 :mod 该; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括 ... (2 more)
  you have, the gold does not: 包括-01; 包括-01 :aspect state; 包括-01 :ARG0 士兵; 不战而降-01 :ARG1 士兵; 包括-01 :ARG1 将军; 将军 :possessor military; military; military :name name; military :mod 该; military :mod 政权; 包括-01 :temporal 截至
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 强大-01 :ARG0 军队; 军队 :part military; and :op2 精良-01; 精良-01; 装备 :ARG0 精良-01; 装备; 精良-01 :aspect state; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and ... (1 more)
  you have, the gold does not: 强大-01 :ARG1 军队; 军队 :mod 仍然; 军队 :possessor military; and :op2 装备-01; 装备-01; 装备-01 :aspect state; 装备-01 :ARG1 军队; 装备-01 :mod 精良; 精良; and :op3 拥有-01; 拥有-01; 拥有-01 :aspect state; 拥有-01 :ARG0 military; 拥有-01 :ARG1 and
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人; 流离失所-01 :aspect state ... (13 more)
  you have, the gold does not: 需要-01 :ARG0 person; person; person :quant "1760万"; person :unit 人; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :aspect state; 援助-01 :mod 人道; 流离失所-01 :aspect performance; 流离失所-01 :ARG0 person; person; person :quant "160万"; person :unit 人; 建筑 :quant 超过 ... (7 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance; 逃往-01 :ARG1 邻国; 邻国 :example and
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :aspect state; identity-91 :ARG2 organization; organization; organization :name name; name :op1 "UNOCHA"; 逃往-01 :ARG0 person; person; person :quant 多; 多; 多 :op1 40000; person :unit 人; 逃往-01 :ARG1 and ... (2 more)
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; temporal-quantity :mod 里 ... (5 more)
  you have, the gold does not: 开始-01 :ARG0 反对派; 开始-01 :ARG1 and; and; and :op1 联合-03; 联合-03; 联合-03 :aspect performance; 联合-03 :ARG1 反对派; 联合-03 :place government-organization; and :op2 发起-01; 开始-01 :temporal 后; 政变-01 :aspect performance
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01
  you have, the gold does not: 领土 :mod 大片; 稀少-01 :ARG1 领土; 稀少-01 :aspect state; 稀少-01 :ARG1 人口
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人; 导致-01 :aspect performance
  you have, the gold does not: have-cause-91; have-cause-91 :ARG1 驱逐-01; 驱逐-01 :ARG1 person; person; person :quant 数万; person :unit 人; have-cause-91 :ARG2 袭击-01; 村庄 :mod 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG2 organization; organization; organization :name name; 镇区 :quant 三分之一; 三分之一 :mod 超过; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际
  you have, the gold does not: have-org-role-91 :aspect state; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; 失去-01 :ARG0 individual-person; 控制-01 :aspect state; 镇区 :quant 超过; 超过 :op1 三分之一; 镇区 :mod 稳定; 承认-01 :temporal 际; 际 :op1 周年; 周年 :quant 两; 两; 周年 :mod 政变-01 ... (1 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; and :op2 控制-01; 控制-01 :ARG0 缅军; 缅军; 镇区 :part implicit-argument ... (10 more)
  you have, the gold does not: 指出-01 :aspect performance; and :op1 have-degree-91; have-degree-91; have-degree-91 :ARG1 数字; have-degree-91 :ARG2 高-01; 高-01; 高-01 :aspect state; have-degree-91 :ARG3 多; 多; and :op2 have-concession-91; have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :aspect state; 控制-01 :ARG0 military ... (14 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; 坚称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; person :mod 自己; 自己 ... (8 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor country; country; country :mod 该; 该; 领土 :quant 不到; 不到; 不到 :op1 percentage-entity; 坚称-01 :aspect performance; 坚称-01 :ARG0 military ... (10 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 地区 :quant 大部分; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境 ... (3 more)
  you have, the gold does not: military :mod state; state; state :name name; name :op1 "钦邦"; 地区 :mod 大部分; 地区 :possessor state; 下半年 :op1 date-entity; date-entity; date-entity :year 2023; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :mod 边境 ... (1 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :temporal date-entity; 普遍-01 :degree 极为; 情况 :ARG0 普遍-01; 情况 :mod and; and :op1 开小差-00; 开小差-00; and :op2 低落-01; 低落-01; 低落-01 :ARG0 士气; 士气; and :temporal 恰逢; 恰逢 ... (26 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 military; 开始-01 :temporal date-entity; 普遍-01 :ARG1 情况; 情况 :mod 开小差; 开小差; 情况 :mod 士气低落; 士气低落; 情况 :mod 极为; and :op3 发动-01; 发动-01 :aspect performance; and :op1 armed-organization; armed-organization; armed-organization :name name ... (14 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 发生-01 :ARG1 反攻; 反攻; 反攻 :quant 一系列; 反攻 :place and; and :op1 military; military; military :name name; name :op2 "邦"; and :op2 state; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; and :op1 war ... (16 more)
  you have, the gold does not: and :op1 发生-01; 发生-01 :ARG1 反攻-01; 反攻-01; 反攻-01 :quant 一系列; 反攻-01 :part 行动; 行动; 行动 :name name; 行动 :ARG1 围困-01; 围困-01; 围困-01 :aspect performance; 围困-01 :ARG1 city; city :mod 州; 州; 发生-01 :temporal and ... (13 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级 ... (28 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反军政府; 反军政府; 夺取-01 :ARG1 city; city; city :name name; city :mod 县级; local-region :part city; local-region; local-region :name name; name :op1 "实皆"; name :op2 "地区"; 夺取-01 :temporal 上旬 ... (18 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; name :op2 "行动"; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01 ... (7 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :aspect process; 继续-01 :ARG1 进行-02; 进行-02; 进行-02 :aspect activity; 进行-02 :ARG1 行动; 行动; 行动 :name name; 继续-01 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name ... (10 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (author :full-affirmative 精良-01(s3)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 袭击-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (author :full-affirmative 导致-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :neutral-affirmative 高-02(s10)); (document-creation-time :before 坚称-01(s11)); (document-creation-time :before 控制-01(s11)) ... (21 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (document-creation-time :before 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (author :full-affirmative 装备-01(s3)); (author :full-affirmative 拥有-01(s3)); (date-entity(s4) :overlap 估计-01(s4)); (author :full-affirmative 援助-01(s4)); (author :full-affirmative 政变-01(s4)); (表示-01(s5) :before 逃往-01(s5)); (international-organization(s5) :subset-of international-organization(s4)); (document-creation-time :before 开始-01(s6)); (政变-01(s6) :after 开始-01(s6)); (author :full-affirmative 开始-01(s6)); (author :full-affirmative 联合-03(s6)); (author :full-affirmative 发起-01(s6)); (author :full-affirmative 进攻-01(s6)); (author :full-affirmative 政变-01(s6)); (date-entity(s7) :overlap 控制-01(s7)); (author :full-affirmative 稀少-01(s7)); (document-creation-time :before have-cause-91(s8)); (军政府(s6) :same-entity 军政府(s8)); (date-entity(s9) :overlap 承认-01(s9)); (author :full-affirmative 政变-01(s9)); (author :neutral-affirmative 高-01(s10)); (military(s3) :same-entity military(s10)); (document-creation-time :before have-concession-91(s11)) ... (15 more)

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
