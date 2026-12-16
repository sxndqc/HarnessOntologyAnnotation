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
  - Write ONE graph per `# ::snt N` line. If one line holds two sentences, use `and`, not `multi-sentence`. No `#` comments, `...` or `?` inside graphs. Write no prose before the first graph.
  - The first line of every graph is `(sN? / concept`: write `(s2h / have-cause-91`, `(s3a / and`.
  - EVERY `(` is followed by `variable / concept`. All of these became broken `None` nodes in recent runs: `(种)`, `(元)`, `(人)`, `(or :op1 …)`, `(and :op1 …)`, `(间)`, `(该)`, `(identity-91 :ARG2 …)`, `(country :name …)`, `(date-entity :time (h19m30))`. Write `:unit (s4u / 种)` and `:ARG1 (s7a2 / and :op1 …)`. Before you finish each graph, check every `(`.
  - Never define the same variable twice in a document. One run used `s10in` both for 吋 and for 英特尔, and the whole sentence was lost. Give every node its own new variable, and before you finish each graph, scan it for duplicates.
  - Never write a bare word as a value: `:mod 贞孝`, `:mod 联邦` and `:degree intensifier` are wrong. Only Arabic numbers, `-`, `+` and quoted strings may be bare.
  - A variable is `s` + sentence number + lowercase letters + optional digits. Never use a concept name as a variable. A repeated mention inside one sentence reuses the same variable.
  - Balance the parentheses. No spaces inside a concept. No `:modal-strength` inside a graph. Clock times go in a node: `(s7t / h19m30)`.
  - Use only the relations of the specification, plus `:end-state`, which gold uses. Never write `:poss`, `:location`, `:domain`, `:range`, `:distance`, `:consecutive`, `:conj`, or `:time` outside a date-entity.
  - Never point `:quote` back to the node it hangs under (`(表示-01 :ARG1 (and :quote s2b …))` is wrong).
- Discourse rolesets (have-cause-91, have-reason-91, but-91, have-condition-91, …), `and`, `or` and `consecutive` get NO `:aspect`.
- Tokens: each space-separated token is ONE concept, and modifiers hang off their head with `:mod`.
  - Never split a fused token. These stay whole: 这场, 这次, 每一辆, 头两次, 定义户, 另一条, 数码制式, 子公司, 首款, 首次, 头戴 (头戴-01), 不得人心 and 大操大办. So do 遇袭-00, 事发-01, 停驶-01, 失联-01, 送院-00, 写道-01, 移除-01, 购自-01, 购入-01, 自制-01, 迁至-01, 改为-01, 回放-00 and 染疫-00.
  - Gold writes `-01` on most compounds and `-00` on some (染疫-00, 送院-00, 遇袭-00, 葬-00, 告吹-00, 回放-00).
  - Idioms count as one predicate: 不 战而降 → 不战而降-01; 不治 身亡 → 不治身亡-01.
  - Recorded splits: 获批 → 批-01 (no ARG1 needed); 批予 → (批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient)); 售予 → 售-01; 设于 → 设-01 with :ARG3 the place; 于 X 设有 Y → (设-01 :ARG1 Y :ARG3 X); 水浸 → (浸-01 :ARG2 水); 不同 → 不同-01.
  - 启播 → (启-01 :ARG0 station :ARG1 (播-01 :aspect habitual)).
  - Recorded glues: 每 小时 → :frequency (每小时); 副 司长 → (副司长).
- Keep words in Chinese, exactly as written. Use no English concepts except the NE types and abstract concepts of the specification. Quantity units are Chinese words.
- Pronouns stay as their own word node, with person and number, even when you know the antecedent. 他 → `(s3t / 他 :refer-person 3rd :refer-number singular)`, and the same for 其, 她, 之 and 您. Do not replace a pronoun with `person`, and do not reuse the antecedent's variable for it: link the two by coreference instead.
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
  - Money amounts: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)). In zh-t0010 gold wrote 14 万元 as `:quant 14 :unit (万元)`, so the form varies.
  - A denomination that names a kind of coin or stamp is not a monetary-quantity. 3 美元 金币 → (金币 :quant 3 :unit (s1u / 美元)); 3 美分 邮票 → (邮票 :quant 3 :unit (美分)).
  - Prices are monetary-quantity. 定价 3,499 美元 or 价格 为 3,499 美元, said of a product → (装置 :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元)))).
  - Numbers written in Chinese characters stay as word nodes: 两天 → `:quant (s12q / 两)`; 一位 → `:quant (一) :unit (位)`. Classifier counts on nouns are digits: 两条 频道 → (频道 :quant 2 :unit (条)). 二度 参加 → `:frequency 2`.
  - Approximators stay as words: 约 100 → `:quant (约 :op1 100)`.
  - 大部分 X, 一些 X → (X :mod (大部分)). 小 部分 X → (X :quant (部分 :mod (小))).
  - Put `:quant` and `:unit` directly on the noun: 一间 电视台 → (电视台 :quant 1 :unit (间)).
- Ordinals: 第二 辆 车 → (车 :ord (ordinal-entity :value 2 :unit (辆))); 1 台 (channel 1) → (台 :ord (ordinal-entity :value 1)). Fused 首款 or 首次 → `:mod (首款)`, not an ordinal-entity.
- Materials: 银质, 铜质 and the like → `:material`. 银质 硬币 → (硬币 :material (银质)).
- Possession and parts:
  - X 的 Y, with X the owner → (Y :possessor X). Do not default to :possessor-of.
  - 城市 电视 的 历史 → (历史 :mod company).
  - Part and whole: nest the locations as a chain. 卑诗省 大 温哥华 地区 的 列治文 → (city 列治文 :part-of (local-region 大温哥华地区 :part-of (province 卑诗省))).
  - X 子公司 → (公司 :mod (子) :part X). A country's army: 以军 → (军队 :possessor (country "以色列")).
  - 该台 的 最大 股东 → (股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod 该))).
- Office holders and relations: gold writes have-org-role-91 and have-rel-role-91, with ARG1 the holder, ARG2 the org or the other person, and ARG3 the role.
  - 章建国 （ 即 章小蕙 之父 ） → (person :ARG1-of (have-rel-role-91 :ARG2 (person 章小蕙) :ARG3 (父))).
  - In zh-t0008 and zh-t0010 gold used have-rel-role-91 for a person working for an organization. 维基 新闻 记者 → (记者 :ARG1-of (have-rel-role-91 :ARG2 (newspaper "维基" "新闻"))).
- Modality (document level only): the conceiver is `author`. Write `(author :full-affirmative e)` for EVERY event, including events inside relative clauses.
  - Negated events (不, 没, 未, 未能, 并未, 无法, 非) get `:polarity -` and `(author :full-negative e)`.
  - 无意 X → no polarity on X: 无意-01 is itself the predicate (ARG0 the subject).
  - 可, 可能, 可以, 能够 and 似乎 → `(author :neutral-affirmative e)`.
  - 难以 and 难得 X → `(author :partial-negative X)`, with no :polarity.
  - 应, 要, 会, 只能, 必须, 已, 仍 and 才能 stay as `:mod` words, or are dropped.
  - Modal and temporal triples always name an EVENT variable.
- Temporal group. Gold chains the events of a sentence. Do NOT link every event to document-creation-time.
  - Link the sentence's main EVENT directly to the document: `(document-creation-time :before s9x)` for past events. Gold rarely writes date-to-event triples, so do not route the link through the date-entity.
  - Link every other event of the sentence to the main event or to a neighbour: `(s1b :overlap s1x)`, or `(s9x4 :before s9x10)` for an earlier relative-clause event. For X 后 Y write `(X :after Y)`.
  - Past events: :before. Present states, such as descriptions of an object: `(present-reference :overlap e)`. Generic statements: `(present-reference :overlap e)`. Never write `root :depends-on`.
  - 同年, 当年 or 同时 referring to a date already in the sentence → reuse that date variable: `:temporal s6d`.
- Coreference: link only clearly identical mentions of the central participants (the main person, the main product, the main organizations). Gold was sparse in zh-t0008–t0012, so skip incidental countries and generic nouns that merely repeat.
  - Link each mention to the PREVIOUS mention, as a chain: (s1c :same-entity s2t), (s2t :same-entity s3t) ….
  - Also link a pronoun to its antecedent, even inside the same sentence: (s1x6 :same-entity s1x25).
  - Never link different entities, never link `name` nodes, and never link a node to itself.
- Predicates: look up Chinese predicates before writing a sense.
  - Recorded senses: 贴出-01, 捐出-01, 刻有-01, 批准-01, 有限-01, 困难-01, 运-02, 离-02, 作为-02, 设-01, 讲-01, 无意-01, 有利于-01, 称-02, 表示-01, 指出-01, 宣布-01, 称为-01, 估计-01, 承认-01, 来自-01, 居-02, 用于-01, 事发-01, 追溯-02, 处于-01, 限制-02, 落地-01, 加入-02, 发展-05, 属-02 (aspect state), 收费-01, 想-01 (想 办法, in gold), 相同-01, 一样-01, 开考-01, 发挥-01, 落下-01, 重考-01, 导致-01, 配有-01 (ARG1 the device, ARG2 the part).
  - 刻有: 硬币 正面 刻有 X → (刻有-01 :ARG1 (硬币) :ARG2 X :place (正面) :aspect state).
  - 限于: X 限于 Y → (限于-01 :ARG0 X :ARG1 Y). 广播 范围 限于 卑诗省 → (限于-01 :ARG0 (广播-01 :ARG0 station) :ARG1 province). 限于 X 以内 广播 → (限于-02 :ARG0 station :ARG1 (以内 :op1 X) :ARG2 (广播-01)).
  - 满足 条款 → (满足-01 :ARG2 条款). 告吹 → (告吹-00 :ARG0 计划). 包括-01: ARG0 the whole, ARG1 the parts.
  - 需要 + verb → (需要-01 :ARG1 verb). 发生-01: the event is ARG1. 视 X 为 Y → 视-01 (ARG1 X, ARG2 Y).
  - 允许-01: ARG1 the one allowed, ARG2 the action (aspect process).
  - 要求-01 (not 要求-02): ARG0 the asker, ARG1 the askee or the thing asked, ARG2 the action.
- Event nouns:
  - 援助-01, 救援-01, 行动-01, 裁决-01, 解放-01, 倡议-01, 政变-01, 袭击-01, 进攻-01, 服务-01, 安排-01 and 授权-01 (when it is a verb) get `-01`.
  - These stay bare: 授权 (as a noun, 获得 授权), 申请, 提醒, 通知, 关注, 争议, 计划 (as a noun), 限制 (as a noun).
  - 收费 X → (X :mod (收费-01 :aspect state)). 起步 阶段 → (阶段 :temporal-of (起步-01)). 本地 制作 → (制作-01 :place (本地)).
- Property predication: an adjective is itself the event, never have-mod-91. Degree words go on `:degree` as word nodes. 最X → (have-degree-91 :ARG1 thing :ARG2 (X) :ARG3 (最)).
- Possession and existence:
  - 有 / 拥有 / 具有 meaning "has" → have-91 (ARG1 the possessor, ARG2 the thing). Never write 有-03.
  - 在 X 有 Y or X 有 Y with X a location: gold used have-91, not exist-91. Y is ARG2, the owner (if any) is ARG1, and X goes on :place. 在 头盔 的 正面 有 一面 荧幕 → (have-91 :ARG1 (头盔) :ARG2 (荧幕 …) :place (正面)). 在 中国 民间 有 一种 习俗 → (have-91 :ARG1 (习俗) :place (民间 :mod country)).
  - 缅甸 有 N 人 需要 援助 → drop 有.
  - 没有 新 产品 发布 → (发布-01 :polarity -).
- Subsets and lists:
  - X、Y 等 Z → (Z :example (and :op1 X :op2 Y)), with no node for 等. Gold did this in three documents. Examples: 微软 、 Google 等 科技 巨擎; 高价 彩礼 、 大操大办 等 … 问题.
  - 其中 / 中, picking a subset → include-91 (ARG1 the subset, ARG2 the whole).
  - 特别 是 X → :example X.
- Distributive coordination: 韩语 及 越南语 节目 时段 → (and :op1 (时段 :mod 节目 :medium 韩语) :op2 (时段 :mod 节目 :medium 越南语)). Alternatives (可 以 A、B 和 C 接收) → `or`.
- Relative-like trailing clauses: a clause that describes the object attaches to the object, not to a new `and` op.
  - 播放 三套 电视剧 ， 主要 购自 X → (电视剧 :ARG1-of (购自-01 :ARG2 X :mod 主要)).
  - 申请 创办 频道 ， 主要 播放 X → (频道 :ARG0-of (播放-01 :ARG1 X)).
  - 设有 两条 频道 ， 分别 是 A 和 B → (频道 :ARG1-of (identity-91 :ARG2 (and A B))).
- Coordinated subjects: X 联同 Y 宣布 … → (宣布-01 :ARG0 (and :op1 X :op2 Y)). Two clauses announced → `:ARG1 (and …)`. 斥资 X 收购 Y → (斥资-01 :ARG1 (收购-01) :ARG2 money).
- Speech: indirect speech → (表示-01 :ARG1 content). A direct quotation in “ ” → (表示-01 :ARG0 speaker :ARG2 hearer :quote content), with content the event inside the quotation marks.
- Sources: 根据 X → (main :ARG1-of (have-source-91 :ARG2 X)). 据 X 显示 → (显示-01 :ARG0 X).
- Instruments and media:
  - 以 X 语言 广播 → :medium language.
  - 以 单一 讯号 覆盖 → :medium. 在 X 系统 播放 → :medium 系统.
  - 以 X 技术 引入 → :instrument. 以 N 元 收购 → :instrument money.
- Times:
  - Gregorian dates → date-entity. Never invent a year. 7 : 30 / 每晚 7 : 30 → (rate-entity-91 :ARG2 (s7d / date-entity :time (s7t / h19m30))).
  - Weekday plus a time → one date-entity. Eras → `:era`.
  - 今后, 当时, 当年, 现时, 此前, 近年, 同时, 随后, 后来, 今年, 今日, 次年 and 不久 → `:temporal (word)`.
  - X 后 → (后 :op1 X). X 时 → (时 :op1 X). X 内 → (内 :op1 X).
  - 工作日 节目 长度 为 一 小时 → (identity-91 :ARG1 (长度 :duration-of 节目) :ARG2 (temporal-quantity …) :temporal (工作日)).
- Copulas and appositions:
  - 是, 为, 即 and 系 → identity-91 (ARG1 X, ARG2 Y). 主要 服务 语言 为 A 和 B → (identity-91 :ARG1 (语言 :medium-of 服务-01 :mod 主要) :ARG2 (and A B)).
  - Appositions: (X :ARG1-of (identity-91 :ARG2 Y)). 温哥华 华裔 商人 冯永发 → (person :ARG1-of (identity-91 :ARG2 (商人 :mod 华裔 :place city))).
  - 其 姊妹台 X → (X-channel :ARG1-of (identity-91 :ARG2 (姊妹台 :possessor other))).
  - 节目 《X》 → (show :name … :ARG1-of (identity-91 :ARG2 (节目 …))).
  - 简称 X → (org :ARG1-of (简称-01 :ARG2 (X))).
- Discourse connectives:
  - 因此, 有见于, 见 … 因此, 令 X 得以 and 因为 → have-reason-91 (ARG1 the result, ARG2 the cause). When 导致 is written as a verb (由于 X ， 导致 Y), keep (导致-01 :ARG0 X :ARG1 Y) as the predicate.
  - When a sentence ends with "… 因此 Y", have-reason-91 is the ROOT, with ARG1 Y and ARG2 (and …) of all the preceding clauses. Its opening 然而 is dropped.
  - 但, 但是, 不过, 然而 and 虽然…但 → but-91 (ARG1 the first clause, ARG2 the contrast).
  - X，而 Y 则 Z, with contrasting subjects → contrast-91. A clause that merely adds a further feature (而 在 头盔 正面 有 …) → just another op of `and`. Parallel 并 and lists → `and`.
  - 不是 X 而是 Y → and-but. 尽管 X → `:concession`. 除了 X 外, 还/亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 于是, 然后, 随即 and 随后 linking a sequence, and two dated events in order (于 1889 年 停产 ， 次年 中止 …) → consecutive.
  - 以, 以便 and 为了 → `:purpose`, attached to the event the purpose belongs to. 计划 X ， 以 Y → (计划-01 :purpose Y).
  - 通过 X 来 Y → (Y :manner X). 必须 X 才能 Y → (Y :condition X).
- Named entities: one `:opN` per word, and include the type word that is part of the name: "列治文" "时代坊" "商场" (building); "大" "温哥华" "地区".
  - Leave out punctuation tokens: 詹姆斯 · 巴顿 · 朗埃克 → :op1 "詹姆斯" :op2 "巴顿" :op3 "朗埃克".
  - A model or brand name + its generic noun forms one product name: M2 处理器 → (product :name (name :op1 "M2" :op2 "处理器")); Mac 电脑 → "Mac" "电脑"; 连花清瘟 胶囊 → "连花清瘟" "胶囊".
  - A place word inside a name that belongs to another entity → `:place`. 中国 中央 电视台 → (company "中央" "电视台" :place (country "中国")). 温哥华 市甘比街 → (road "甘比街" :place (city "温哥华" "市")).
  - An abbreviation in parentheses: gold uses an apposition, (org :ARG1-of (identity-91 :ARG2 (organization "CRTC"))), or one name with an extra op ("联合国" "UN").
  - Do not invent a country or province.
- NE type choices:
  - Persons → `person`, which gold used for most person mentions in zh-t0008 and zh-t0012. 阿耀 （ 化名 ） → (person :name … :mod (化名)).
  - Armies → military or armed-organization.
  - 政府, 国会, 铸币局 → government-organization with the word as the name: (government-organization :name (name :op1 "国会")), and (government-organization "联邦" "国会") for 联邦 国会. A country goes on with :mod: 中国 政府 → (government-organization "政府" :mod (country "中国")).
  - The UN and its organs → international-organization. CRTC → organization or government-organization.
  - TV stations and companies → company. 维基 新闻 → newspaper. Programmes and channels with names → broadcast-program.
  - 圣诞 and 元旦 → festival.
  - Languages → language, attached by `:medium`.
  - 中国 → country. 台湾 and 中国 大陆 → country-region. 香港 → city. 广东 → province.
- Adverbs:
  - `:mod` words: 也, 亦, 又, 都, 均, 仍, 已经, 还, 只, 仅, 曾, 原, 重新, 再次, 遂, 一直, 主要, 重点, 分别, 全面, 旗下, 陆续 and 最后.
  - `:manner`: 逐步, 逐渐, 相继, 轮流, 集中, 直接 and 亲.
  - `:frequency`: 每天. `:extent`: 大幅.
  - 为 X (for someone) → `:affectee X`.
- Aspect:
  - `habitual`: customs, rules, what stations broadcast regularly, and 播-01 under 启.
  - `state`: identity-91, have-91, exist-91, 位于, 来自, 认为, 限于, 属, 讲 (a language), 操 (a language), 收费 used as a modifier, 设有, 刻有 and descriptions of what an object carries (搭载, 配有, 配置).
  - `performance`: single completed past actions: 设-01 of a headquarters in gold, 创办, 获, 批, 迁至, 改组, and 发行 under a past 授权.
  - `process`: an event under a plan, an application or a purpose that is not completed (售 under 计划, 创办 under 申请, 收购 under 宣布 斥资, 放弃 under 无意, 播放 under 不 允许).
  - `endeavor`: 计划 itself, and actions begun but not completed.
  - `activity`: ongoing processes (持续, 行驶, 运送, 维持).

The practice material is given to you in 5 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

## Practice document 5 (zh-t0013)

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
    :ARG1 (s1e / 地震 :mod (s1l / 逆冲))
    :place (s1o / 近海 :part-of (s1c / county :name (s1n / name :op1 "花莲" :op2 "县") :part-of (s1k / country-region :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod "上午" :time (s1h / h07m58))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2d / 显示-01
    :ARG0 (s2dat / 资料 :possessor (s2gov / government-organization :name (s2gn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2and / and
        :op1 (s2pos / 位于-01
            :ARG1 (s2zz / 震中)
            :ARG2 (s2geo / and
                :op1 (s2la / 北纬 :quant 23.77 :unit (s2du / 度))
                :op2 (s2lo / 东经 :quant 121.66 :unit (s2du2 / 度)))
            :aspect state)
        :op2 (s2ev / 达到-01
            :ARG1 (s2mag / 震级 :mod (s2li / 里氏) :possessor (s2eq / 地震 :mod (s2x / thing :refer-person 3rd :refer-number singular)))
            :ARG2 (s2mv / 级 :quant 7.2 :mod (s2ml / ML))
            :aspect performance)
        :op3 (s2id / identity-91
            :ARG1 (s2dep / 深度 :possessor (s2src / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2km / 千米))
            :aspect state)
        :op4 (s2ob / 观测-01
            :ARG0 s2gov
            :ARG1 (s2and2 / and
                :op1 (s2e1 / 地震 :mod (s2i1 / 烈度 :mod (s2mx / 最大) :quant 6 :mod (s2q6 / 强) :part-of (s2sc / 分级 :mod (s2ge / 地震) :possessor s2gov)))
                :op2 (s2e2 / 地震 :mod (s2i2 / 烈度 :quant 8 :unit (s2du3 / 度) :part-of (s2tb / 表 :mod (s2mc / 麦加利) :mod (s2ge2 / 地震)))))
            :place (s2vil / country-partition :name (s2vn / name :op1 "和平" :op2 "村") :part-of (s2tw / country-partition :name (s2tn / name :op1 "秀林" :op2 "乡") :part-of (s2cty / county :name (s2cn / name :op1 "花莲" :op2 "县"))))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3tw / 台 :mod (s3q / 全))
    :ARG1 (s3w / 警报 :quant 2 :unit (s3u / 则) :mod (s3g / 国家级) :ARG1-of (s3id / identity-91 :ARG2 (s3and / and :op1 (s3d1 / date-entity :dayperiod "上午" :time (s3h1 / h07m58s18)) :op2 (s3d2 / date-entity :time (s3h2 / h07m58s24)))))
    :mod (s3c / 共)
    :temporal (s3p / 期间 :op1 (s3e0 / 地震))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4cz / 造成-01
    :ARG0 (s4eq / 地震 :mod (s4gc / 该次))
    :ARG1 (s4and / and
        :op1 (s4r1 / 罹难-00 :ARG1 (s4pp1 / person :quant 17) :aspect performance)
        :op2 (s4r2 / 受伤-01 :ARG1 (s4pp2 / person :quant 1155) :aspect performance)
        :op3 (s4r3 / 留置-01 :ARG1 (s4pp3 / person :quant 37) :aspect performance)
        :op4 (s4r4 / 失联-01 :ARG1 (s4pp4 / person :quant 2) :aspect performance)
        :op5 (s4fang / 倒塌-01 :ARG1 (s4hf / 房屋 :quant (s4dd / 多) :unit (s4dong / 栋)) :mod (s4ban / 半倒) :aspect performance)
        :op6 (s4ds / 损毁-01 :ARG1 (s4ji / 基建 :ARG2-of (s4inc / include-91 :ARG1 (s4ai / and :op1 (s4road / 道路) :op2 (s4br / 桥梁) :op3 (s4ws / 流水线 :mod (s4wv / 维生)) :op4 (s4sch / 学校) :op5 (s4deng / 等)))) :mod (s4cd / 程度 :mod (s4dif / 不同)) :aspect performance)
        :op7 (s4ss / have-degree-91 :ARG1 (s4dz / 灾情 :mod (s4td / 东部 :part-of (s4tw2 / country-region :name (s4tn3 / name :op1 "台湾")))) :ARG2 (s4yz / 严重) :ARG3 (s4zui / 最) :aspect state))
    :place (s4tw / 台 :mod (s4q / 全))
    :temporal (s4tt / 截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time (s4h / h11m45)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5cs / consecutive
    :op1 (s5hr / have-reason-91
        :ARG1 (s5st / 停驶-01
            :ARG1 (s5and / and
                :op1 (s5tl / railway-line :name (s5nm / name :op1 "台铁" :op2 "北回线"))
                :op2 (s5gr / 高铁)
                :op3 (s5mrt / 系统 :mod (s5jm / 捷运) :mod (s5ge2 / 各)))
            :temporal (s5yd / 一度)
            :mod (s5qm / 全面)
            :aspect performance)
        :ARG2 (s5ys / 适逢-00
            :ARG1 (s5sd / 时段 :mod (s5tq / 通勤) :mod (s5gf / 高峰))
            :temporal (s5sh / 时 :op1 (s5fs / 发生-01 :ARG1 (s5eq2 / 地震) :aspect performance))
            :aspect performance))
    :op2 (s5qd / 启动-01
        :ARG0 (s5yz / 业者 :mod (s5kr / 客运) :quant (s5dj / 多) :unit (s5jia / 家))
        :ARG1 (s5and2 / and
            :op1 (s5jb / 接驳-00 :mod (s5lin / 临时) :aspect process)
            :op2 (s5sy / 疏运-00 :ARG1 (s5rc / 人潮 :mod (s5tq2 / 通勤)) :aspect process))
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6cl / 封闭-01
    :ARG1 (s6and / and
        :op1 (s6zh / road :name (s6zn / name :op1 "中横" :op2 "公路"))
        :op2 (s6sh / road :name (s6sn / name :op1 "苏花" :op2 "公路"))
        :op3 (s6sg / road :name (s6sg2 / name :op1 "苏花" :op2 "改")))
    :mod (s6jun / 均)
    :cause (s6yx / 影响-01 :ARG0 (s6eq3 / 地震) :ARG1 s6and :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7f / 发生-01
        :ARG1 (s7dz / 地震 :quant 7 :unit (s7ci / 次) :mod (s7gm / 规模 :ARG1-of (s7dd / 达到-01 :ARG2 (s7at / at-least :op1 7.0) :aspect performance)))
        :place (s7tw / country-region :name (s7tn / name :op1 "台湾"))
        :temporal (s7g / 间 :op1 (s7tq / temporal-quantity :quant 50 :unit (s7un / 年) :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7id / identity-91
        :ARG1 (s7zj / 地震 :mod (s7zi / 最近) :quant 1 :unit (s7yc / 次) :mod (s7zl / 震级 :ARG1-of (s7zd / 达到-01 :ARG2 (s7zat / at-least :op1 7.0) :aspect performance)))
        :ARG2 (s7hc / earthquake :name (s7hn / name :op1 "恒春" :op2 "地震") :temporal (s7dd2 / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8d / 争议)

# ::snt 9
# sentence level graph:
(s9and / and
    :op1 (s9tq / 贴出-01
        :ARG0 (s9p / individual-person :name (s9pn / name :op1 "傅崐萁") :ARG1-of (have-org-role-92 :ARG2 (s9kmt / political-party :name (s9kn / name :op1 "中国" :op2 "国民党")) :ARG3 (s9lw / 立法委员 :place (s9hl / county :name (s9hn / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9zk / 状况 :mod (s9zq / 灾情) :possessor (s9zj / 自家))
        :place (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9sl / 散落-01 :ARG1 (s9wp / 物品 :part-of (s9wu / 屋 :mod (s9zh / 中))) :extent (s9yd / 地 :quant (s9yi / 一)) :aspect performance)
    :op3 (s9wz / 外宿-00 :ARG0 (s9ao / and :op1 s9p :op2 (s9xc / individual-person :name (s9xcn / name :op1 "徐榛蔚") :ARG1-of (have-org-role-92 :ARG2 s9hl :ARG3 (s9cz / 县长)) :ARG1-of (have-rel-role-92 :ARG2 s9p :ARG3 (s9w / 妻子)))) :mod (s9zz / 只好) :aspect performance))

# ::snt 10
# sentence level graph:
(s10cs / consecutive
    :op1 (s10bp / 批评-01
        :ARG0 (s10wm / 网友 :mod (s10da / 大批))
        :ARG1 (s10qi / thing :refer-person 3rd :refer-number singular)
        :temporal (s10hh / 后 :op1 (s10fb / 发布-01 :ARG1 (s10v / 视频) :aspect performance))
        :aspect performance)
    :op2 (s10ym / 移除-01
        :ARG0 (s10fu / individual-person :name (s10fn / name :op1 "傅崐萁"))
        :ARG1 s10v
        :aspect performance)
    :op3 (s10bb / 表示-01
        :ARG0 s10fu
        :ARG1 (s10c / and
            :op1 (s10c1 / 惜福-01 :ARG0 (s10we / person :refer-person 1st :refer-number plural) :aspect process)
            :op2 (s10c2 / 息灾-01 :condition s10c1 :aspect process)
            :op3 (s10c3 / 祸延-00 :ARG1 (s10zs / 子孙) :condition (s10zz / 造-01 :ARG1 (s10kh / 口业 :mod (s10ren / 任何)) :mod (s10du / 都) :aspect process) :aspect process))
        :temporal (s10sh / 时 :op1 (s10jsh / 接受-01 :ARG0 s10fu :ARG1 (s10fw / 访问-01 :ARG0 (s10md / 媒体) :ARG1 s10fu :aspect performance) :temporal (s10d6 / date-entity :day 6) :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11bx / 宣布-01
    :ARG0 (s11ag / and
        :op1 (s11zw / individual-person :name (s11zwn / name :op1 "张维倩") :ARG1-of (have-org-role-92 :ARG2 (s11dt / political-party :name (s11dn / name :op1 "民主" :op2 "进步" :op3 "党") :mod (s11dg / 党团)) :ARG3 (s11zh / 总召)))
        :op2 (s11yy / 议员 :quant 28 :unit (s11wei / 位) :mod (s11deng / 等)))
    :ARG1 (s11and / and
        :op1 (s11jc / 捐出-01 :ARG0 s11ag :ARG1 (s11mq / monetary-quantity :quant 2000 :unit (s11yuan / 元) :mod (s11sal / 薪资)) :aspect performance)
        :op2 (s11tot / monetary-quantity :quant 56000 :unit (s11yuan2 / 元) :mod (s11gg / 共)))
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12root / and
    :op1 (s12dz / 对比-01
        :ARG0 (s12ag / and
            :op1 (s12zq / individual-person :name (s12zqn / name :op1 "张启楷") :ARG1-of (have-org-role-92 :ARG2 (s12pp / political-party :name (s12ppn / name :op1 "台湾" :op2 "民众" :op3 "党")) :ARG3 (s12lw / 立法委员)))
            :op2 (s12wr / individual-person :name (s12wrn / name :op1 "王如意") :ARG1-of (have-org-role-92 :ARG2 (s12ko / organization :name (s12kn / name :op1 "国会" :op2 "办公室")) :ARG3 (s12zr / 主任))))
        :ARG1 (s12jm / 捐-01
            :ARG0 (s12zy / 职员 :mod (s12qt / 全体) :possessor (s12jy / organization :name (s12jn / name :op1 "金门县" :op2 "议会")))
            :ARG1 (s12xs / 薪资 :mod (s12yr / 一日) :mod (s12suo / 所得))
            :aspect performance)
        :aspect performance)
    :op2 (s12cc / 称-02
        :ARG0 s12wr
        :ARG1 (s12hd / have-degree-91 :ARG1 (s12je / 金额 :mod (s12mq0 / monetary-quantity :quant 56000 :unit (s12yy / 元))) :ARG2 (s12lp / 离谱) :ARG3 (s12tai / 太) :aspect state)
        :aspect performance)
    :op3 (s12zh / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言 :possessor (s12qi / thing :refer-person 3rd))
        :ARG2 (s12qs / 勒索 :mod (s12dl / 道德))
        :mod (s12gx / 广)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op4 (s12yn / 引用-01
        :ARG0 (s12wm / 网民 :mod (s12gc / 更有))
        :ARG1 (s12yl / 言论 :possessor (s12kr / individual-person :name (s12krn / name :op1 "柯文哲") :ARG1-of (have-org-role-92 :ARG2 s12pp :ARG3 (s12zc / 主席)))
            :mod (s12gw / 过往)
            :temporal (s12rn / 任内 :op1 (s12tbm / 台北市长))
            :topic (s12cn / and
                :op1 (s12dsl / 讨厌-01 :ARG0 (s12p1 / person :refer-person 1st) :ARG1 (s12gz1 / 遇到-01 :ARG0 s12p1 :ARG1 (s12dz3 / 灾难 :mod (s12eq / 地震)) :aspect process) :mod (s12zu / 最) :aspect state)
                :op2 (s12jd / 捐-01 :ARG0 s12p1 :ARG1 (s12sw / 薪水 :quant 1 :unit (s12mo / 月)) :aspect process)
                :op3 (s12ts / 贪污-01 :ARG0 s12p1 :polarity - :aspect performance)))
        :aspect performance)
    :op5 (s12bp / 批评-01 :ARG0 s12wm :ARG1 s12yl :aspect performance))

# ::snt 13
# sentence level graph:
(s13root / 称-02
    :ARG0 (s13zq / individual-person :name (s13zqn / name :op1 "张启楷") :mod (s13bj / 本人))
    :ARG1 (s13and / and
        :op1 (s13id1 / identity-91 :ARG1 (s13dj / 捐-01 :ARG0 (s13ren / 人 :mod (s13mg / 每个)) :ARG1 (s13dtt / 多少) :aspect process) :ARG2 (s13xy / 心意 :quant (s13yf / 一份)) :aspect state)
        :op2 (s13wt / 问题 :polarity - :mod (s13mu / 多少))
        :op3 (s13cc / have-concessive-condition-91 :ARG1 (s13yx / 一心-00 :ARG1 (s13pp2 / person :refer-person incl :refer-number plural :mod (s13dj2 / 大家) :mod (s13tw / country-region :name (s13twn / name :op1 "台湾"))) :aspect state) :ARG2 (s13and2 / and :op1 (s13wz / 物质) :op2 (s13js / 精神))))
    :temporal (s13jg / 节骨眼 :mod (s13jz / 救灾) :mod (s13zh / 这))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1d :overlap s1f)
        (s1f :after s2d)
        (s2d :overlap s2pos)
        (s2d :overlap s2ev)
        (s2d :overlap s2id)
        (s2d :overlap s2ob)
        (s1f :overlap s3f)
        (s1f :after s4cz)
        (s4d :overlap s4cz)
        (s4cz :overlap s4r1)
        (s4cz :overlap s4r2)
        (s4cz :overlap s4r3)
        (s4cz :overlap s4r4)
        (s4cz :overlap s4fang)
        (s4cz :overlap s4ds)
        (s4cz :overlap s4ss)
        (s1f :overlap s5ys)
        (s5ys :overlap s5st)
        (s5ys :overlap s5fs)
        (s5st :after s5qd)
        (s5qd :overlap s5jb)
        (s5qd :overlap s5sy)
        (s1f :overlap s6cl)
        (s6cl :overlap s6yx)
        (document-creation-time :before s7f)
        (s7f :overlap s7dd)
        (s7f :overlap s7zd)
        (s7f :overlap s7id)
        (s7f :overlap s7g)
        (s7dd2 :overlap s7id)
        (document-creation-time :before s9d)
        (s9d :overlap s9tq)
        (s9tq :overlap s9sl)
        (s9tq :overlap s9wz)
        (document-creation-time :before s10bp)
        (s10bp :before s10fb)
        (s10bp :after s10ym)
        (s10bp :overlap s10bb)
        (s10bb :overlap s10jsh)
        (s10jsh :overlap s10fw)
        (s10d6 :overlap s10jsh)
        (s10bb :overlap s10c1)
        (s10bb :overlap s10c2)
        (s10bb :overlap s10c3)
        (s10c3 :overlap s10zz)
        (document-creation-time :before s11d)
        (s11d :overlap s11bx)
        (s11bx :overlap s11jc)
        (document-creation-time :before s12dz)
        (s12dz :overlap s12jm)
        (s12dz :overlap s12cc)
        (s12dz :overlap s12hd)
        (s12dz :overlap s12zh)
        (s12dz :overlap s12yn)
        (s12yn :overlap s12bp)
        (s12yn :overlap s12dsl)
        (s12dsl :overlap s12gz1)
        (s12dsl :overlap s12jd)
        (s12dsl :overlap s12ts)
        (document-creation-time :before s13root)
        (s13root :overlap s13dj)
        (s13root :overlap s13id1)
        (s13root :overlap s13yx))
    :modal ((root :modal author)
        (author :full-affirmative s1f)
        (author :full-affirmative s2d)
        (author :full-affirmative s2pos)
        (author :full-affirmative s2ev)
        (author :full-affirmative s2id)
        (author :full-affirmative s2ob)
        (author :full-affirmative s3f)
        (author :full-affirmative s4cz)
        (author :full-affirmative s4r1)
        (author :full-affirmative s4r2)
        (author :full-affirmative s4r3)
        (author :full-affirmative s4r4)
        (author :full-affirmative s4fang)
        (author :full-affirmative s4ds)
        (author :full-affirmative s4ss)
        (author :full-affirmative s5st)
        (author :full-affirmative s5ys)
        (author :full-affirmative s5fs)
        (author :full-affirmative s5qd)
        (author :full-affirmative s5jb)
        (author :full-affirmative s5sy)
        (author :full-affirmative s6cl)
        (author :full-affirmative s6yx)
        (author :full-affirmative s7f)
        (author :full-affirmative s7dd)
        (author :full-affirmative s7zd)
        (author :full-affirmative s7id)
        (author :full-affirmative s9tq)
        (author :full-affirmative s9sl)
        (author :full-affirmative s9wz)
        (author :full-affirmative s10bp)
        (author :full-affirmative s10fb)
        (author :full-affirmative s10ym)
        (author :full-affirmative s10bb)
        (author :full-affirmative s10jsh)
        (author :full-affirmative s10fw)
        (author :full-affirmative s10c1)
        (author :full-affirmative s10c2)
        (author :full-affirmative s10c3)
        (author :full-affirmative s10zz)
        (author :full-affirmative s11bx)
        (author :full-affirmative s11jc)
        (author :full-affirmative s12dz)
        (author :full-affirmative s12jm)
        (author :full-affirmative s12cc)
        (author :full-affirmative s12hd)
        (author :full-affirmative s12zh)
        (author :full-affirmative s12yn)
        (author :full-affirmative s12bp)
        (author :full-affirmative s12dsl)
        (author :full-affirmative s12gz1)
        (author :full-affirmative s12jd)
        (author :full-negative s12ts)
        (author :full-affirmative s13root)
        (author :full-affirmative s13dj)
        (author :full-affirmative s13id1)
        (author :full-affirmative s13yx))
    :coref ((s1e :same-event s2eq)
        (s2eq :same-event s3e0)
        (s3e0 :same-event s4eq)
        (s4eq :same-event s5eq2)
        (s5eq2 :same-event s6eq3)
        (s1f :same-event s5fs)
        (s1c :same-entity s2cty)
        (s9p :same-entity s10fu)
        (s12zq :same-entity s13zq)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG1 (s1e / 地震
        :mod (s1r / 逆冲))
    :place (s1k / county
        :name (s1n / name :op1 "花莲" :op2 "县")
        :mod (s1l / 近海)
        :part-of (s1c / country-region
            :name (s1n2 / name :op1 "台湾")))
    :temporal (s1d / date-entity :year 2024 :month 4 :day 3 :dayperiod (s1dp / 上午) :time (s1h / h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2d / 显示-01
    :ARG0 (s2zl / 资料
        :mod (s2ob0 / 观测)
        :possessor (s2cw / government-organization
            :name (s2cwn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2and / and
        :op1 (s2w / 位于-01
            :ARG0 (s2z / 震中)
            :ARG1 (s2z2 / and
                :op1 (s2bl / 北纬 :quant 23.77 :unit (s2du / 度))
                :op2 (s2dl / 东经 :quant 121.66 :unit (s2du2 / 度)))
            :aspect state)
        :op2 (s2a / 达到-01
            :ARG0 (s2mg / 震级 :mod (s2li / 里氏) :possessor (s2eq / 地震))
            :ARG1 (s2mag / numerical-quantity :quant 7.2 :unit (s2ji / 级) :mod (s2ml / ML))
            :aspect performance)
        :op3 (s2id / identity-91
            :ARG1 (s2sd / 深度 :mod (s2zy / 震源))
            :ARG2 (s2dq / distance-quantity :quant 15.5 :unit (s2qm / 千米))
            :aspect state)
        :op4 (s2ob / 观测-01
            :place (s2v / human-settlement
                :name (s2vn / name :op1 "和平" :op2 "村")
                :part-of (s2xl / county
                    :name (s2xn / name :op1 "秀林" :op2 "乡")
                    :part-of (s2xk / county
                        :name (s2xn2 / name :op1 "花莲" :op2 "县"))))
            :ARG1 (s2ar / and
                :op1 (s2e6 / 地震
                    :mod (s2ls / 烈度 :quant 6 :mod (s2q / 强) :mod (s2cl / 最大)))
                :op2 (s2e8 / 烈度 :quant 8 :unit (s2vi / 度) :mod (s2vi2 / VIII)
                    :part-of (s2tb / 表 :mod (s2mj / 烈度 :mod (s2mj2 / 地震 :mod (s2mg2 / 麦加利))))))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3id / identity-91
    :ARG1 (s3pub / 发布-01
        :ARG0 (s3t / 台 :mod (s3q / 全))
        :ARG1 (s3al / 警报 :quant 2 :unit (s3ze / 则) :mod (s3gj / 国家 :mod (s3j / 级)))
        :mod (s3gx / 共)
        :temporal (s3p / 期间 :op1 (s3eq / 地震))
        :aspect performance)
    :ARG2 (s3and / and
        :op1 (s3d1 / date-entity :dayperiod (s3dp / 上午) :time (s3h1 / h07m58s18))
        :op2 (s3d2 / date-entity :time (s3h2 / h07m58s24)))
    :mod (s3fb / 分别)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4and / and
    :op1 (s4zao / 造成-01
        :ARG0 (s4e / 地震 :mod (s4ci / 次 :mod (s4gai / 该)))
        :place (s4pl / 台 :mod (s4qq / 全))
        :ARG1 (s4ar / and
            :op1 (s4rr / 罹难-01 :ARG0 (s4p1 / 人 :quant 17) :aspect performance)
            :op2 (s4sh / 受伤-01 :ARG0 (s4p2 / 人 :quant 1155) :aspect performance)
            :op3 (s4ll / 留置-01 :ARG1 (s4p3 / 人 :quant 37) :aspect performance)
            :op4 (s4lo / 失联-01 :ARG1 (s4p4 / 人 :quant 2) :aspect state))
        :temporal (s4x / 截至 :op1 (s4d / date-entity :year 2024 :month 4 :day 13 :time (s4h / h11m45)))
        :aspect performance)
    :op2 (s4or / or
        :op1 (s4dp / 倒塌-01 :ARG1 (s4hs / 房屋 :quant (s4dd / 多) :unit (s4dong / 栋)) :aspect performance)
        :op2 (s4bd / 半倒-00 :ARG1 s4hs :aspect performance))
    :op3 (s4sw / 受到-01
        :ARG0 (s4inf / 基建 :mod (s4xu / 许多) :example (s4ex / and :op1 (s4dl / 道路) :op2 (s4qb / 桥梁) :op3 (s4wl / 流水线 :mod (s4ws / 维生)) :op4 (s4xx / 学校)))
        :ARG1 (s4dm / 损毁-01 :ARG1 s4inf :mod (s4dg / 程度 :mod (s4bt / 不同-01)) :aspect performance)
        :aspect performance)
    :op4 (s4dg2 / have-degree-91
        :ARG1 (s4dis / 灾情 :mod (s4eo / 东部 :part-of (s4tw / country-region :name (s4twn / name :op1 "台湾"))))
        :ARG2 (s4sv / 严重)
        :ARG3 (s4zz / 最)
        :mod (s4qz / 其中)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5cons / consecutive
    :op1 (s5rs / have-reason-91
        :ARG1 (s5ds / 停驶-01
            :ARG1 (s5ar / and
                :op1 (s5tl / railway-line :name (s5ln / name :op1 "台铁" :op2 "北回线"))
                :op2 (s5hi / 高铁)
                :op3 (s5sy / 系统 :mod (s5mr / 捷运) :mod (s5ge / 各)))
            :mod (s5ym / 一度)
            :mod (s5qm / 全面)
            :aspect performance)
        :ARG2 (s5sh / 适逢-01
            :ARG0 (s5f / 发生-01 :ARG1 (s5e / 地震))
            :ARG1 (s5ps / 时段 :mod (s5pk / 高峰 :mod (s5tq / 通勤)))
            :aspect state))
    :op2 (s5qd / 启动-01
        :ARG0 (s5kx / 业者 :mod (s5kc / 客运) :quant (s5dj / 多) :unit (s5jia / 家))
        :ARG1 (s5ar2 / and
            :op1 (s5jb / 接驳-00 :mod (s5lt / 临时) :aspect performance)
            :op2 (s5sy2 / 疏运-00 :ARG1 (s5rc / 人潮 :mod (s5tq2 / 通勤)) :aspect performance))
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6rr / have-reason-91
    :ARG1 (s6c / 封闭-01
        :ARG1 (s6r / and
            :op1 (s6zh / road :name (s6zhn / name :op1 "中横" :op2 "公路"))
            :op2 (s6sh / road :name (s6shn / name :op1 "苏花" :op2 "公路"))
            :op3 (s6sg / road :name (s6sgn / name :op1 "苏花改"))
            :mod (s6j / 均))
        :aspect performance)
    :ARG2 (s6i / 影响-01
        :ARG0 (s6e / 地震)
        :ARG1 s6r
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7f / 发生-01
        :ARG1 (s7e / 地震 :quant 7 :unit (s7ci / 次) :ARG1-of (s7g / 达到-01 :ARG0 (s7gm / 规模) :ARG1 (s7a / at-least :op1 7.0) :aspect performance))
        :place (s7tw / country-region :name (s7twn / name :op1 "台湾"))
        :temporal (s7i / 间 :op1 (s7y / temporal-quantity :quant 50 :unit (s7nian / 年)) :mod (s7gu / 过去))
        :mod (s7go / 共)
        :aspect performance)
    :op2 (s7id / identity-91
        :ARG1 (s7lr / 地震 :mod (s7zj / 最近) :quant 1 :unit (s7ci2 / 次) :ARG1-of (s7dd / 达到-01 :ARG0 (s7zg / 震级) :ARG1 (s7a2 / at-least :op1 7.0) :aspect performance))
        :ARG2 (s7hh / earthquake :name (s7hhn / name :op1 "恒春" :op2 "地震") :temporal (s7tt / date-entity :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8c / 争议 :aspect state)

# ::snt 9
# sentence level graph:
(s9and / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / individual-person
            :name (s9pn / name :op1 "傅崐萁")
            :ARG1-of (have-org-role-92
                :ARG2 (s9pol / political-party :name (s9poln / name :op1 "中国" :op2 "国民党"))
                :ARG3 (s9rl / 委员 :mod (s9lf / 立法) :place (s9hl / county :name (s9hln / name :op1 "花莲" :op2 "县")))))
        :ARG1 (s9zk / 状况 :mod (s9gz / 灾情) :possessor (s9jia / 自家))
        :medium (s9fb / product :name (s9fbn / name :op1 "Facebook"))
        :temporal (s9d / date-entity :month 4 :day 5)
        :aspect performance)
    :op2 (s9sl / 散落-01
        :ARG0 (s9wp / 物品 :place (s9wu / 屋))
        :ARG1 (s9dd / 地 :quant 1)
        :aspect performance)
    :op3 (s9ws / 外宿-00
        :ARG0 s9p
        :companion (s9xu / individual-person
            :name (s9xun / name :op1 "徐榛蔚")
            :ARG1-of (identity-91 :ARG2 (s9wf / 妻子 :possessor s9p))
            :ARG1-of (have-org-role-92 :ARG2 (s9hlc / county :name (s9hlcn / name :op1 "花莲" :op2 "县")) :ARG3 (s9ch / 县长)))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10pi / 批评-02
        :ARG0 (s10wz / 网友 :mod (s10dp / 大批))
        :ARG1 (s10f / individual-person :name (s10fn / name :op1 "傅崐萁"))
        :ARG2 (s10ar / and
            :op1 (s10x / 收礼-00 :ARG0 s10f :mod (s10sr / 手软) :aspect state)
            :op2 (s10y / identity-91 :ARG1 s10f :ARG2 (s10mz / 民脂民膏) :mod (s10du / 都)))
        :temporal (s10hz / 后 :op1 (s10pb / 发布-01 :ARG1 (s10vv / 视频)))
        :aspect performance)
    :op2 (s10ar2 / and
        :op1 (s10mv / 移除-01 :ARG0 s10f :ARG1 s10vv :temporal (s10sb / 随后) :aspect performance)
        :op2 (s10jj / 表示-01
            :ARG0 s10f
            :ARG1 (s10qt / and
                :op1 (s10jf / 惜福-00 :ARG0 (s10we / 我们) :aspect state)
                :op2 (s10cd / have-condition-91 :ARG1 s10jf :ARG2 (s10xz / 息灾-00 :ARG0 s10we :aspect state))
                :op3 (s10kq / 祸延-00 :ARG0 (s10kv / 口业) :ARG1 (s10zi / 子孙) :mod (s10du2 / 都) :aspect state))
            :temporal (s10sj / 时 :op1 (s10jsh / 接受-01 :ARG0 s10f :ARG1 (s10fw / 访问-01 :ARG0 (s10mt / 媒体) :ARG1 s10f) :temporal (s10d / date-entity :day 6) :aspect performance))
            :aspect performance)))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11grp / 议员 :quant 28 :unit (s11wei / 位)
        :example (s11zw / individual-person
            :name (s11zwn / name :op1 "张维倩")
            :ARG1-of (have-org-role-92
                :ARG2 (s11pty / political-party :name (s11ptn / name :op1 "民主" :op2 "进步" :op3 "党"))
                :ARG3 (s11cs / 总召)))
        :place (s11nb / city :name (s11nbn / name :op1 "新北" :op2 "市")))
    :ARG1 (s11jq / 捐出-01
        :ARG0 s11grp
        :ARG1 (s11sal / 薪资 :quant 2000 :unit (s11yuan / 元))
        :extent (s11tot / monetary-quantity :quant 56000 :unit (s11yuan2 / 元) :mod (s11gg / 共))
        :aspect process)
    :temporal (s11d / date-entity :month 4 :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12and / and
    :op1 (s12dy / 对比-01
        :ARG0 (s12wr / individual-person
            :name (s12wrn / name :op1 "王如意")
            :ARG1-of (have-org-role-92
                :ARG2 (s12bg / government-organization
                    :name (s12bgn / name :op1 "国会" :op2 "办公室")
                    :possessor (s12zk / individual-person
                        :name (s12zkn / name :op1 "张启楷")
                        :ARG1-of (have-org-role-92
                            :ARG2 (s12mz / political-party :name (s12mzn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lg / 委员 :mod (s12lf / 立法)))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12jz / 捐-01
            :ARG0 (s12zz / 职员 :mod (s12qt / 全体) :part-of (s12gy / government-organization :name (s12gyn / name :op1 "金门县" :op2 "议会")))
            :ARG1 (s12ys / 薪资 :quant 1 :unit (s12ri / 日))
            :aspect performance)
        :aspect performance)
    :op2 (s12ch / 称-02
        :ARG0 s12wr
        :ARG1 (s12lp / 离谱-00
            :ARG1 (s12je / 金额 :quant 56000 :unit (s12yy / 元) :mod (s12zb / 真的))
            :mod (s12tai / 太)
            :aspect state)
        :aspect performance)
    :op3 (s12yf / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12id / identity-91
            :ARG1 (s12fy / 发言 :possessor s12wr)
            :ARG2 (s12ex / 勒索-00 :mod (s12mo / 道德))
            :aspect state)
        :mod (s12gg / 广)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op4 (s12yc / 引用-01
        :ARG0 (s12wm / 网民 :mod (s12gn / 更))
        :ARG1 (s12yy2 / 言论
            :possessor (s12kwz / individual-person
                :name (s12kwzn / name :op1 "柯文哲")
                :ARG1-of (have-org-role-92 :ARG2 s12mz :ARG3 (s12zc / 主席)))
            :mod (s12gw / 过往)
            :temporal (s12rn / 任内 :op1 (s12tpm / 市长 :place (s12tb / city :name (s12tbn / name :op1 "台北" :op2 "市")))))
        :aspect performance)
    :op5 (s12qp / 批评-01
        :ARG0 s12wm
        :ARG1 (s12qu / and
            :op1 (s12tl / 讨厌-01
                :ARG0 s12kwz
                :ARG1 (s12cd / have-condition-91
                    :ARG1 (s12ds / 捐-01 :ARG1 (s12ys2 / 薪水 :quant 1 :unit (s12yue / 个月)) :aspect process)
                    :ARG2 (s12yu / 遇到-01 :ARG1 (s12zh / 灾难 :example (s12dz / 地震)) :aspect state))
                :mod (s12zz2 / 最)
                :aspect state)
            :op2 (s12ww / 贪污-01 :ARG0 (s12me / 我 :refer-person 1st :refer-number singular) :polarity - :mod (s12you / 又) :aspect state)
            :op3 (s12hv / have-91 :ARG1 s12me :ARG2 (s12qq / 钱 :quant (s12dd2 / 多) :mod (s12na / 那么)) :mod (s12zx / 怎么) :aspect state))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / individual-person :name (s13zn / name :op1 "张启楷") :mod (s13bj / 本人))
    :ARG1 (s13and / and
        :op1 (s13id / identity-91
            :ARG1 (s13jq / 捐-01
                :ARG0 (s13ren / 人 :mod (s13mg / 每个))
                :ARG1 (s13dq / 多少)
                :temporal (s13jk / 节骨眼 :mod (s13gy / 救灾) :mod (s13zh / 这))
                :aspect process)
            :ARG2 (s13xy / 心意 :quant 1 :unit (s13fen / 份))
            :mod (s13du / 都)
            :aspect state)
        :op2 (s13wt / 问题 :polarity - :quant (s13ds / 多少))
        :op3 (s13cn / have-concessive-condition-91
            :ARG1 (s13yx / 一心-00 :ARG1 (s13ren2 / 人 :mod (s13tw / 台湾) :refer-person incl :refer-number plural) :aspect state)
            :ARG2 (s13wu / and :op1 (s13wz / 物质) :op2 (s13jp / 精神))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (s1f :overlap s3pub)
               (s1f :after s2d)
               (present-reference :overlap s2d)
               (s2d :overlap s2w)
               (s2d :overlap s2a)
               (s2d :overlap s2ob)
               (s2d :overlap s2id)
               (s3id :overlap s3pub)
               (s4d :overlap s4zao)
               (s4zao :overlap s4rr)
               (s4zao :overlap s4sh)
               (s4zao :overlap s4ll)
               (s4zao :overlap s4lo)
               (s4zao :overlap s4dp)
               (s4zao :overlap s4bd)
               (s4zao :overlap s4sw)
               (s4zao :overlap s4dm)
               (s4zao :overlap s4dg2)
               (document-creation-time :before s5ds)
               (s5ds :overlap s5sh)
               (s5sh :overlap s5f)
               (s5ds :after s5qd)
               (s5qd :overlap s5jb)
               (s5qd :overlap s5sy2)
               (document-creation-time :before s6c)
               (s6c :overlap s6i)
               (document-creation-time :before s7f)
               (s7f :overlap s7g)
               (s7f :overlap s7dd)
               (s7f :overlap s7id)
               (present-reference :overlap s8c)
               (document-creation-time :before s9d)
               (s9d :overlap s9t)
               (s9t :overlap s9sl)
               (s9t :overlap s9ws)
               (document-creation-time :before s10pi)
               (s10pb :after s10pi)
               (s10pi :overlap s10x)
               (s10pi :overlap s10y)
               (s10mv :overlap s10pi)
               (s10jsh :overlap s10mv)
               (s10fw :overlap s10jsh)
               (s10jj :overlap s10jsh)
               (s10jf :overlap s10jj)
               (s10xz :overlap s10jj)
               (s10kq :overlap s10jj)
               (document-creation-time :before s11d)
               (s11d :overlap s11a)
               (s11a :overlap s11jq)
               (document-creation-time :before s12ch)
               (s12ch :overlap s12dy)
               (s12dy :overlap s12jz)
               (s12ch :overlap s12lp)
               (s12ch :overlap s12yf)
               (s12yf :overlap s12id)
               (s12yf :overlap s12ex)
               (s12ch :overlap s12yc)
               (s12ch :overlap s12qp)
               (s12qp :overlap s12tl)
               (s12tl :overlap s12ds)
               (s12tl :overlap s12yu)
               (s12tl :overlap s12ww)
               (s12ww :overlap s12hv)
               (document-creation-time :before s13c)
               (s13c :overlap s13jq)
               (s13c :overlap s13yx)
               (s13c :overlap s13id))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2d)
            (author :full-affirmative s2w)
            (author :full-affirmative s2a)
            (author :full-affirmative s2ob)
            (author :full-affirmative s3pub)
            (author :full-affirmative s4zao)
            (author :full-affirmative s4rr)
            (author :full-affirmative s4sh)
            (author :full-affirmative s4ll)
            (author :full-affirmative s4lo)
            (author :full-affirmative s4dp)
            (author :full-affirmative s4bd)
            (author :full-affirmative s4sw)
            (author :full-affirmative s4dm)
            (author :full-affirmative s4dg2)
            (author :full-affirmative s5ds)
            (author :full-affirmative s5f)
            (author :full-affirmative s5qd)
            (author :full-affirmative s5jb)
            (author :full-affirmative s5sy2)
            (author :full-affirmative s5sh)
            (author :full-affirmative s6c)
            (author :full-affirmative s6i)
            (author :full-affirmative s7f)
            (author :full-affirmative s7g)
            (author :full-affirmative s7dd)
            (author :full-affirmative s8c)
            (author :full-affirmative s9t)
            (author :full-affirmative s9sl)
            (author :full-affirmative s9ws)
            (author :full-affirmative s10pi)
            (author :full-affirmative s10pb)
            (author :full-affirmative s10x)
            (author :full-affirmative s10mv)
            (author :full-affirmative s10jsh)
            (author :full-affirmative s10fw)
            (author :full-affirmative s10jj)
            (author :full-affirmative s10jf)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10kq)
            (author :full-affirmative s11a)
            (author :full-affirmative s11jq)
            (author :full-affirmative s12dy)
            (author :full-affirmative s12jz)
            (author :full-affirmative s12ch)
            (author :full-affirmative s12lp)
            (author :full-affirmative s12yf)
            (author :full-affirmative s12ex)
            (author :full-affirmative s12yc)
            (author :full-affirmative s12qp)
            (author :full-affirmative s12tl)
            (author :full-affirmative s12ds)
            (author :full-affirmative s12yu)
            (author :full-affirmative s12hv)
            (author :full-negative s12ww)
            (author :full-affirmative s13c)
            (author :full-affirmative s13jq)
            (author :full-affirmative s13yx))
    :coref ((s1e :same-event s2eq)
            (s2eq :same-event s3eq)
            (s3eq :same-event s4e)
            (s4e :same-event s5e)
            (s5e :same-event s6e)
            (s3t :same-entity s4pl)
            (s1c :same-entity s4tw)
            (s4tw :same-entity s7tw)
            (s1k :same-entity s2xk)
            (s2xk :same-entity s9hl)
            (s9hl :same-entity s9hlc)
            (s9p :same-entity s10f)
            (s12zk :same-entity s13z)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午; 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod "上午"; date-entity :time h07m58; h07m58
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 资料 :mod 观测; 观测; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77 ... (48 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG1 震中; 位于-01 :ARG2 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (49 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :ARG0 台; 台; 台 :mod 全; 全; identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :dayperiod "上午"; date-entity :time h07m58s18; h07m58s18; date-entity :time h07m58s24; h07m58s24; 发布-01 :mod 共; 共
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; and :op1 罹难-01; 罹难-01; 罹难-01 :ARG1 人; 人; 人 :quant 17; 罹难-01 :aspect performance; 受伤-01 :ARG1 人; 人; 人 :quant 1155 ... (29 more)
  you have, the gold does not: 地震 :mod 该次; 该次; and :op1 罹难-00; 罹难-00; 罹难-00 :ARG1 person; person; person :quant 17; 罹难-00 :aspect performance; 受伤-01 :ARG1 person; person; person :quant 1155; 留置-01 :ARG1 person; person; person :quant 37 ... (35 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01 :mod 一度; and :op2 启动-01; 业者 :quant 多家; 多家; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance ... (10 more)
  you have, the gold does not: consecutive; consecutive :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 停驶-01; 停驶-01 :temporal 一度; have-reason-91 :ARG2 适逢-00; 适逢-00; 适逢-00 :ARG1 时段; 时段 :mod 通勤; 适逢-00 :temporal 时; 发生-01 :ARG1 地震; 发生-01 :aspect performance; 适逢-00 :aspect performance; consecutive :op2 启动-01 ... (13 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: name :op1 "中横公路"; name :op1 "苏花公路"; name :op1 "苏花改"
  you have, the gold does not: name :op1 "中横"; name :op2 "公路"; name :op1 "苏花"; name :op2 "公路"; name :op1 "苏花"; name :op2 "改"; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (6 more)
  you have, the gold does not: 地震 :quant 7; 地震 :mod 规模; 规模; 达到-01 :ARG1 规模; 达到-01; 达到-01 :ARG2 at-least; at-least; at-least :op1 7.0; 达到-01 :aspect performance; 发生-01 :place country-region; country-region; country-region :name name; 发生-01 :temporal 间; 间 ... (16 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state; 贴出-01 :place platform; platform ... (22 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; None :ARG3 立法委员; 立法委员; 立法委员 :place county; name :op2 "县"; None :ARG1 individual-person; None :ARG2 county; None :ARG3 县长; 状况 :possessor 自家; 自家 ... (26 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; and :op2 identity-91; identity-91 ... (41 more)
  you have, the gold does not: 网友 :mod 大批; 大批; 批评-01 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; and :op1 惜福-01; 惜福-01; 惜福-01 :ARG0 person; 惜福-01 :aspect process; and :op2 息灾-01; 息灾-01; 息灾-01 :condition 惜福-01; 息灾-01 :aspect process ... (10 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 宣布-01 :ARG0 议员; 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name; name :op1 "议会" ... (18 more)
  you have, the gold does not: 宣布-01 :ARG0 and; and; and :op1 individual-person; individual-person; individual-person :name name; None :ARG1 individual-person; None; None :ARG2 political-party; political-party :mod 党团; None :ARG3 总召; and :op2 议员; 议员 :unit 位; 位; 议员 :mod 等 ... (21 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name ... (83 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 and; None :ARG1 individual-person; None; None :ARG2 political-party; political-party; political-party :name name; None :ARG3 立法委员; 立法委员; None :ARG1 individual-person; None :ARG2 organization; organization; organization :name name ... (75 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :temporal 节骨眼; 节骨眼 :op1 救灾; 是-01 :ARG2 心意 ... (13 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :aspect process; identity-91 :ARG2 心意; 心意 :quant 一份 ... (25 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 罹难-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)) ... (56 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (发生-01(s1) :after 显示-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (county(s1) :same-entity county(s2)); (发生-01(s1) :overlap 发布-01(s3)); (地震(s2) :same-event 地震(s3)); (发生-01(s1) :after 造成-01(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-00(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap have-degree-91(s4)); (author :full-affirmative 罹难-00(s4)); (author :full-affirmative have-degree-91(s4)); (地震(s3) :same-event 地震(s4)); (发生-01(s1) :overlap 适逢-00(s5)); (适逢-00(s5) :overlap 停驶-01(s5)); (适逢-00(s5) :overlap 发生-01(s5)) ... (58 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; 发生-01 :place 近海; county :part 近海; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG1 地震; 地震; 地震 :mod 逆冲; 发生-01 :place county; name :op1 "花莲"; name :op2 "县"; county :mod 近海; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58s09 ... (1 more)
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (45 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (42 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; region; region :name name; name; name :op1 "全"; name :op2 "台"; 警报 :mod 国家级; 国家级; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: identity-91; identity-91 :ARG1 发布-01; 发布-01 :ARG0 台; 台; 台 :mod 全; 全; 警报 :mod 国家; 国家; 国家 :mod 级; 级; 发布-01 :mod 共; 共; identity-91 :ARG2 and; date-entity :dayperiod 上午 ... (8 more)
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; region; region :name name; name :op1 "全"; name :op2 "台"; 罹难-01 :ARG1 人; 受伤-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; and :op1 倒塌-01; and :op2 半倒-01; 半倒-01; 半倒-01 :ARG1 房屋; 半倒-01 :aspect performance ... (18 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 次; 次; 次 :mod 该; 该; 造成-01 :place 台; 台; 台 :mod 全; 全; 罹难-01 :ARG0 人; 受伤-01 :ARG0 人; 失联-01 :aspect state; date-entity :time h11m45; h11m45 ... (36 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; and :op2 启动-01; 业者 :quant 多家; 多家; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance; and :op2 疏运; 疏运; 疏运 :ARG1 人潮; 疏运 :aspect performance; 启动-01 :mod 临时 ... (8 more)
  you have, the gold does not: consecutive; consecutive :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 停驶-01; have-reason-91 :ARG2 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :ARG1 地震; 适逢-01 :aspect state; consecutive :op2 启动-01; 业者 :quant 多; 多; 业者 :unit 家; 家; and :op1 接驳-00 ... (8 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: name :op1 "中横公路"; name :op1 "苏花公路"; 封闭-01 :cause 影响-01; 封闭-01 :mod 均
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 封闭-01; name :op1 "中横"; name :op2 "公路"; name :op1 "苏花"; name :op2 "公路"; and :mod 均; have-reason-91 :ARG2 影响-01; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (6 more)
  you have, the gold does not: 地震 :quant 7; 达到-01 :ARG1 地震; 达到-01; 达到-01 :ARG0 规模; 规模; 达到-01 :ARG1 at-least; at-least; at-least :op1 7.0; 达到-01 :aspect performance; 发生-01 :place country-region; country-region; country-region :name name; 发生-01 :temporal 间; 间 ... (18 more)
Sentence 8 (争议 ：)
  you have, the gold does not: 争议 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; have-org-role-91 :aspect state; 贴出-01 :place platform; platform; platform :name name; 贴出-01 :time date-entity; and :op2 外宿-01; 外宿-01 ... (19 more)
  you have, the gold does not: None :ARG1 individual-person; None; None :ARG2 political-party; name :op1 "中国"; name :op2 "国民党"; None :ARG3 委员; name :op2 "县"; None :ARG1 individual-person; None :ARG2 county; county; county :name name; name :op1 "花莲"; name :op2 "县"; None :ARG3 县长 ... (25 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 收礼-01 :aspect performance ... (47 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :mod 大批; 大批; 批评-02 :ARG1 individual-person; 批评-02 :ARG2 and; and :op1 收礼-00; 收礼-00; 收礼-00 :ARG0 individual-person; 收礼-00 :mod 手软; 收礼-00 :aspect state; identity-91 :ARG1 individual-person; 批评-02 :temporal 后 ... (26 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-organization :part political-party; political-organization; political-organization :name name; name :op1 "议会"; political-organization :possessor city ... (10 more)
  you have, the gold does not: 议员 :unit 位; 位; 议员 :example individual-person; individual-person; individual-person :name name; None :ARG1 individual-person; None; None :ARG2 political-party; None :ARG3 总召; 议员 :place city; name :op1 "新北"; name :op2 "市"; 捐出-01 :ARG0 议员; 捐出-01 :extent monetary-quantity ... (9 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization ... (76 more)
  you have, the gold does not: and :op1 对比-01; 对比-01; 对比-01 :ARG0 individual-person; None :ARG1 individual-person; None; None :ARG2 government-organization; government-organization :possessor individual-person; None :ARG1 individual-person; None :ARG2 political-party; political-party; political-party :name name; None :ARG3 委员; 委员; 委员 :mod 立法 ... (86 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 节骨眼 :op1 救灾; 是-01 :ARG2 心意 ... (12 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 节骨眼 :mod 救灾; 节骨眼 :mod 这; 这 ... (22 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (document-creation-time :before 显示-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)); (启动-01(s5) :contained 疏运(s5)); (author :full-affirmative 接驳-01(s5)) ... (56 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (发生-01(s1) :after 显示-01(s2)); (present-reference :overlap 显示-01(s2)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap 观测-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (county(s1) :same-entity county(s2)); (发生-01(s1) :overlap 发布-01(s3)); (identity-91(s3) :overlap 发布-01(s3)); (地震(s2) :same-event 地震(s3)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-01(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-00(s4)); (造成-01(s4) :overlap 受到-01(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap have-degree-91(s4)); (author :full-affirmative 半倒-00(s4)); (author :full-affirmative 受到-01(s4)); (author :full-affirmative have-degree-91(s4)); (地震(s3) :same-event 地震(s4)) ... (70 more)

## Practice document 6 (zh-t0014)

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
(s1a / 批准-01
    :ARG0 (s1p / individual-person
        :name (s1n / name :op1 "方济各")
        :ARG1-of (s1h / have-org-role-92
            :ARG2 (s1c / religious-organization
                :name (s1cn / name :op1 "天主教"))
            :ARG3 (s1jz / 教宗)))
    :ARG1 (s1and / and
        :op1 (s1bl / 祝福-01
            :ARG0 (s1sf / 神父)
            :ARG1 (s1bp / 伴侣
                :mod (s1tx / 同性)
                :ARG1-of (s1jh / 结合
                    :aspect process))
            :aspect process)
        :op2 (s1sh / 受到-01
            :ARG0 s1bp
            :ARG1 (s1kj / 考究-00
                :mod (s1dl / 道德)
                :aspect activity)
            :temporal (s1sh2 / 时
                :op1 (s1rn / 认为-01
                    :ARG0 s1bp
                    :ARG1 (s1hd / 获得-01
                        :ARG0 s1bp
                        :ARG1 (s1en / and
                            :op1 (s1g1 / 恩典
                                :possessor (s1sd / 上帝))
                            :op2 (s1ci / 慈爱
                                :possessor s1sd))
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2c / 重申-01
    :ARG0 (s2p / individual-person :name (s2n / name :op1 "方济各"))
    :ARG1 (s2and / and
        :op1 (s2i / identity-91
            :ARG1 (s2m / 婚姻)
            :ARG2 (s2zj / 之间
                :op1 (s2y / and
                    :op1 (s2y1 / 男 :quant 1)
                    :op2 (s2y2 / 女 :quant 1)))
            :mod (s2zh / 只)
            :aspect state)
        :op2 (s2jx / 进行-01
            :ARG1 (s2zf / 仪式 :mod (s2zh2 / 祝福))
            :companion (s2mj / 结合 :mod (s2mx / 民事))
            :mod (s2tw / 同时)
            :aspect process)
        :op3 (s2ch / 出现-01
            :ARG1 (s2zs / and
                :op1 (s2fs / 服饰 :mod (s2hl / 婚礼))
                :op2 (s2sh / 手势 :mod s2hl))
            :mod (s2yi / 亦)
            :aspect process))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 宣布-01
    :ARG0 (s3p / individual-person
        :name (s3n / name :op1 "方济各")
        :mod (s3jz / 教宗))
    :ARG1 (s3and / and
        :op1 (s3b / 允许-01
            :ARG1 (s3sf / 神父)
            :ARG2 (s3bl / 祝福-01
                :ARG0 s3sf
                :ARG1 (s3bp / 伴侣 :mod (s3tx / 同性))
                :mod (s3qk / 情况 :mod (s3mx / 某些))
                :aspect process)
            :aspect performance)
        :op2 (s3ds / 具有-01
            :ARG0 (s3zh / thing :refer-number singular)
            :ARG1 (s3yy / 意义 :mod (s3zy / 重要))
            :topic (s3sq / 社区
                :mod (s3xx / 同性恋)
                :place (s3tc / religious-organization
                    :name (s3tcn / name :op1 "罗马" :op2 "天主教会")))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4b / 表示-01
    :ARG0 (s4v / country :name (s4vn / name :op1 "梵蒂冈"))
    :ARG1 (s4bu / but-91
        :ARG1 (s4y / 允许-01
            :ARG1 (s4sf / 神父)
            :ARG2 (s4z / 祝福-01
                :ARG0 s4sf
                :ARG1 (s4fp / and
                    :op1 (s4tq / 伴侣 :mod (s4tx / 同性))
                    :op2 (s4fp2 / 伴侣 :mod (s4ftr / 传统 :polarity -)))
                :mod (s4qk / 情况 :mod (s4mx / 某些))
                :aspect process)
            :aspect performance)
        :ARG2 (s4and / and
            :op1 (s4cw / 成为-01
                :ARG0 (s4zh / thing :refer-number singular)
                :ARG1 (s4bf / 部分 :quant (s4yi / 一) :part-of (s4yy / 仪式 :mod (s4jt / 教堂 :mod (s4zs / 正式))))
                :aspect performance)
            :op2 (s4lx / 联系-01
                :ARG1 (s4or / or
                    :op1 (s4jh / 结合 :mod (s4ms / 民事))
                    :op2 (s4hl / 婚礼))
                :mod (s4ye / 也)
                :aspect process)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 批准-01
        :ARG0 (s5fj / individual-person
            :name (s5fjn / name :op1 "方济各")
            :mod (s5jz / 教宗))
        :ARG1 (s5w / 文件
            :quant 1
            :unit (s5fe / 份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5vg / country :name (s5vgn / name :op1 "梵蒂冈"))))
        :temporal (s5dt / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5y / 宣布-01
        :ARG0 s5fj
        :ARG1 (s5bh / 变化 :mod (s5zh / 这) :quant 1)
        :quote-of (s5qt / or
            :op1 (s5zd / 阻止-01
                :ARG0 (s5pl / 人们)
                :ARG1 (s5jh / 接触-01
                    :ARG0 (s5jh2 / 教会)
                    :ARG1 (s5ren / person
                        :ARG0-of (s5xq / 寻求-01
                            :ARG1 (s5sh / 帮助 :possessor (s5sd / 上帝))
                            :manner (s5zf / 祝福-01 :mod (s5jd / 简单))
                            :mod (s5qs / 情况 :mod (s5gz / 各种))
                            :aspect process)))
                :aspect process)
            :op2 (s5jj / 禁止-01
                :ARG0 s5pl
                :ARG1 s5jh))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6h / 表示-01
        :ARG0 (s6vg / country :name (s6vgn / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6zh / thing :refer-number singular)
            :ARG1 (s6bz / 标志
                :mod (s6and / and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6sd / 上帝)
                        :ARG1 (s6rr / 人 :mod (s6sy / 所有))
                        :aspect performance)
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tz / 天主)
                        :ARG1 (s6rr2 / 人 :mod s6sy)
                        :aspect performance)))
            :aspect state)
        :aspect performance)
    :ARG2 (s6zb / 指出-01
        :ARG0 (s6wj / 文件 :mod (s6gai / 该))
        :ARG1 (s6bq / 做出-01
            :ARG0 (s6sf / 神父)
            :ARG1 (s6jd / 决定)
            :manner (s6jc / 基础 :mod (s6zg / 逐案))
            :aspect performance)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7b / 表示-01
    :ARG0 (s7vg / country :name (s7vgn / name :op1 "梵蒂冈"))
    :ARG1 (s7sh / 视-01
        :ARG0 s7vg
        :ARG1 (s7hy / 婚姻)
        :ARG2 (s7zj / 之间
            :op1 (s7ya / and
                :op1 (s7y1 / 男 :quant 1)
                :op2 (s7y2 / 女 :quant 1)))
        :mod (s7rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯" :op2 "Víctor Manuel Fernández")
        :mod (s8zh / 总主教)
        :ARG1-of (s8h / have-org-role-92
            :ARG2 (s8o / organization :mod (s8yj / 教义))
            :ARG3 (s8bz / 部长)))
    :ARG1 (s8j / 坚定-01
        :ARG1 (s8sm / 声明 :mod (s8xs / 新))
        :topic (s8jy / 教义
            :mod (s8cs / 传统)
            :possessor (s8jh / 教会)
            :topic (s8hy / 婚姻))
        :mod (s8rs / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9y / 要求-01
    :ARG1-of (s9g / have-source-91
        :ARG2 (s9sm / 声明 :mod (s9zh / 这份)))
    :ARG1 (s9rr / 人
        :ARG0-of (s9jz / 接受-01
            :ARG1 (s9z / 祝福-01 :aspect process)
            :aspect performance))
    :ARG2 (s9da / 达到-01
        :ARG0 s9rr
        :ARG1 (s9and / and
            :op1 (s9wm / 完美 :mod (s9dl / 道德))
            :op2 (s9fx / 分析 :mod (s9tc / 彻底) :mod s9dl))
        :temporal (s9sc / 事先)
        :aspect performance)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10v / country :name (s10vn / name :op1 "梵蒂冈"))
    :ARG1 (s10r / have-reason-91
        :ARG1 (s10j / 祝福-01
            :ARG0 (s10sf / 神父)
            :ARG1 (s10hy / 婚姻 :mod (s10tx / 同性))
            :polarity -
            :aspect performance)
        :ARG2 (s10ss / 祝福-01
            :ARG0 (s10sd / 上帝)
            :ARG1 (s10zn / 罪恶)
            :polarity -
            :aspect performance))
    :temporal (s10d / date-entity :year 2021)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11m / multi-sentence
    :snt1 (s11a / and
        :op1 (s11i / identity-91
            :ARG1 (s11zf / 祝福-01
                :place (s11tz / 天主教堂)
                :aspect habitual)
            :ARG2 (s11lb / 仪式
                :quant 1
                :unit (s11yz / 种)
                :mod (s11lb2 / 礼拜)
                :mod (s11or / or
                    :op1 (s11qd / 祈祷-00)
                    :op2 (s11qj / 祈求-00)))
            :aspect state)
        :op2 (s11zx / 执行-01
            :ARG0 (s11sf / 神父)
            :ARG1 s11zf
            :mod (s11tn / 通常)
            :aspect habitual)
        :op3 (s11qq / 请求-01
            :ARG1 (s11sd / 上帝)
            :ARG2 (s11bx / 表示-01
                :ARG0 s11sd
                :ARG1 (s11rm / 仁慈)
                :ARG2 (s11or2 / or
                    :op1 (s11ren / 人 :ARG1-of s11zf)
                    :op2 (s11rm2 / 人民))
                :aspect performance)
            :aspect process))
    :snt2 (s11b / but-91
        :ARG1 (s11gb / 改变-01
            :ARG0 s11tz
            :ARG1 (s11lz / 立场
                :mod (s11jb / 基本)
                :possessor s11tz)
            :polarity -
            :aspect performance)
        :ARG2 (s11bh / 表明-01
            :ARG0 (s11zz / thing :refer-number singular)
            :ARG2 (s11hm / 缓和-01
                :ARG1 (s11lz2 / 立场
                    :possessor s11tz
                    :topic (s11wt / 问题 :mod (s11zh2 / 这个)))
                :mod (s11yd / 一定)
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / individual-person :name (s12n / name :op1 "方济各"))
        :ARG1 (s12jz / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12sw / 试图-01
        :ARG0 s12p
        :mod (s12yz / 一直)
        :ARG1 (s12jt / 吸引-02
            :ARG0 (s12gb / 改变-01
                :ARG0 s12p
                :ARG1 (s12jy / 教义 :mod (s12mz / 某些) :mod (s12dl / 道德))
                :aspect performance)
            :ARG1 (s12q / 群体 :mod (s12x / 性) :mod (s12y / 少数))
            :ARG2 (s12jr / 进入-01
                :ARG0 s12q
                :ARG1 (s12jh / 教会)
                :aspect process)
            :aspect process)
        :aspect activity))

# ::snt 13
# sentence level graph:
(s13b / 教导-01
    :ARG0 (s13jh / 教会)
    :ARG1 (s13ld / 人 :mod (s13tx / 同性恋))
    :ARG2 (s13but / but-91
        :ARG1 (s13id / identity-91
            :polarity -
            :ARG1 (s13xi / 吸引 :mod (s13tz / 同性))
            :ARG2 (s13zz / 罪)
            :aspect state)
        :ARG2 (s13id2 / identity-91
            :ARG1 (s13xx / 性行为 :mod s13tz)
            :ARG2 s13zz
            :aspect state))
    :mod (s13lr / 例如)
    :aspect habitual)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s2c :before s1a)
               (s3a :before s2c)
               (s4b :overlap s3a)
               (document-creation-time :before s5dt)
               (s5dt :overlap s5p)
               (s5y :before s5p)
               (s6h :overlap s4b)
               (s7b :overlap s6h)
               (s8b :overlap s7b)
               (s9y :before s8b)
               (document-creation-time :before s10d)
               (s10d :overlap s10b)
               (s10b :before s9y)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (s12sw :overlap s12b)
               (present-reference :overlap s11i)
               (present-reference :overlap s13b))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :neutral-affirmative s1bl)
            (author :full-affirmative s1jh)
            (author :partial-negative s1sh)
            (author :partial-negative s1kj)
            (author :full-affirmative s1rn)
            (author :full-affirmative s1hd)
            (author :full-affirmative s2c)
            (author :full-affirmative s2i)
            (author :partial-negative s2jx)
            (author :partial-negative s2ch)
            (author :full-affirmative s3a)
            (author :full-affirmative s3b)
            (author :neutral-affirmative s3bl)
            (author :full-affirmative s3ds)
            (author :full-affirmative s4b)
            (author :full-affirmative s4y)
            (author :neutral-affirmative s4z)
            (author :partial-negative s4cw)
            (author :partial-negative s4lx)
            (author :full-affirmative s5p)
            (author :full-affirmative s5fb)
            (author :full-affirmative s5y)
            (author :partial-negative s5zd)
            (author :partial-negative s5jh)
            (author :partial-negative s5jj)
            (author :neutral-affirmative s5xq)
            (author :full-affirmative s5zf)
            (author :full-affirmative s6h)
            (author :partial-affirmative s6c)
            (author :full-affirmative s6hy)
            (author :full-affirmative s6jn)
            (author :full-affirmative s6zb)
            (author :partial-affirmative s6bq)
            (author :full-affirmative s7b)
            (author :full-affirmative s7sh)
            (author :full-affirmative s8b)
            (author :full-affirmative s8j)
            (author :partial-negative s9y)
            (author :full-affirmative s9jz)
            (author :full-affirmative s9z)
            (author :partial-negative s9da)
            (author :full-affirmative s10b)
            (author :full-negative s10j)
            (author :full-negative s10ss)
            (author :full-affirmative s11i)
            (author :full-affirmative s11zf)
            (author :full-affirmative s11zx)
            (author :full-affirmative s11qq)
            (author :full-affirmative s11bx)
            (author :full-negative s11gb)
            (author :full-affirmative s11bh)
            (author :full-affirmative s11hm)
            (author :full-affirmative s11qd)
            (author :full-affirmative s11qj)
            (author :full-affirmative s12b)
            (author :full-affirmative s12sw)
            (author :full-affirmative s12jt)
            (author :full-affirmative s12gb)
            (author :full-affirmative s12jr)
            (author :full-affirmative s13b)
            (author :full-negative s13id)
            (author :full-affirmative s13id2))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5fj)
            (s5fj :same-entity s12p)
            (s1sf :same-entity s3sf)
            (s3sf :same-entity s4sf)
            (s4sf :same-entity s6sf)
            (s6sf :same-entity s10sf)
            (s10sf :same-entity s11sf)
            (s4v :same-entity s5vg)
            (s5vg :same-entity s6vg)
            (s6vg :same-entity s7vg)
            (s7vg :same-entity s10v)
            (s5w :same-entity s6wj)
            (s8sm :same-entity s9sm)
            (s5jh2 :same-entity s8jh)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1b / 批准-01
    :ARG0 (s1p / person
        :name (s1n / name :op1 "方济各")
        :mod (s1jz / 教宗)
        :mod (s1tj / 天主教))
    :ARG1 (s1bl / 祝福-01
        :ARG0 (s1sf / 神父)
        :ARG1 (s1pa / 伴侣
            :mod (s1ts / 同性)
            :ARG1-of (s1jh / 结合-02
                :aspect process))
        :aspect process)
    :reason (s1rr / 认为-01
        :ARG0 s1p
        :ARG1 (s1sh / 受到-02
            :ARG0 s1pa
            :ARG1 (s1kj / 考究
                :mod (s1dd / 道德))
            :polarity -
            :temporal (s1sj / 时
                :op1 (s1hd / 获得-01
                    :ARG0 s1pa
                    :ARG1 (s1a / and
                        :op1 (s1en / 恩典
                            :possessor (s1god / 上帝))
                        :op2 (s1ci / 慈爱
                            :possessor s1god))
                    :aspect performance))
            :aspect process)
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2r / 重申-01
    :ARG0 (s2f / person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2a / and
        :op1 (s2ct / contrast-91
            :ARG1 (s2i / identity-91
                :ARG1 (s2hy / 婚姻)
                :ARG2 (s2bt / between
                    :op1 (s2m / 男
                        :quant 1)
                    :op2 (s2w / 女
                        :quant 1))
                :mod (s2o / 只能)
                :aspect state)
            :ARG2 (s2jx / 进行-01
                :ARG1 (s2zf / 仪式
                    :mod (s2zh / 祝福-01
                        :aspect process))
                :companion (s2mj / 结合-02
                    :mod (s2ms / 民事)
                    :aspect process)
                :temporal (s2ts / 同时)
                :polarity -
                :aspect process))
        :op2 (s2cc / 出现-01
            :ARG1 (s2as / and
                :op1 (s2fs / 服饰
                    :possessor (s2hl / 婚礼))
                :op2 (s2sy / 手势
                    :possessor s2hl))
            :mod (s2yi / 亦)
            :polarity -
            :aspect process))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3s / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name :op1 "方济各")
        :mod (s3j / 教宗))
    :ARG1 (s3a / and
        :op1 (s3y / 允许-01
            :ARG1 (s3sf / 神父)
            :ARG2 (s3bl / 祝福-01
                :ARG0 s3sf
                :affectee (s3pa / 伴侣
                    :mod (s3ts / 同性))
                :aspect process)
            :place (s3qk / 情况
                :mod (s3mx / 某些))
            :aspect process)
        :op2 (s3h / have-91
            :ARG1 s3y
            :ARG2 (s3yy / 意义
                :mod (s3zz / 重要))
            :affectee (s3sq / 社区
                :mod (s3tq / 同性恋)
                :part-of (s3ch / 天主教会
                    :mod (s3lm / 罗马)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4b / 表示-01
    :ARG0 (s4g / country
        :name (s4gn / name :op1 "梵蒂冈"))
    :ARG1 (s4bu / but-91
        :ARG1 (s4yx / 允许-01
            :ARG1 (s4sf / 神父)
            :ARG2 (s4bl / 祝福-01
                :ARG0 s4sf
                :affectee (s4a1 / and
                    :op1 (s4pa / 伴侣
                        :mod (s4ts / 同性))
                    :op2 (s4pb / 伴侣
                        :mod (s4ft / 非传统)))
                :aspect process)
            :place (s4qk / 情况
                :mod (s4mx / 某些))
            :aspect process)
        :ARG2 (s4a2 / and
            :op1 (s4cn / 成为-01
                :ARG0 s4bl
                :ARG1 (s4bf / 部分
                    :quant 1
                    :part-of (s4lj / 仪式
                        :mod (s4zb / 正式)
                        :mod (s4jt / 教堂)))
                :polarity -
                :aspect state)
            :op2 (s4lh / 联系-02
                :ARG1 (s4or / or
                    :op1 (s4mj / 结合-02
                        :mod (s4ms / 民事)
                        :aspect process)
                    :op2 (s4hl / 婚礼))
                :mod (s4ye / 也)
                :polarity -
                :aspect process)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5e / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / person
            :name (s5n / name :op1 "方济各")
            :mod (s5j / 教宗))
        :ARG1 (s5w / 文件
            :quant 1
            :unit (s5fe / 份)
            :ARG1-of (s5fb / 发布-01
                :ARG0 (s5g / country
                    :name (s5gn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5d / date-entity
            :month 12
            :day 18)
        :aspect performance)
    :op2 (s5x / 宣布-01
        :ARG0 s5p
        :ARG1 (s5bh / 变化
            :mod (s5zh / 这)
            :ARG1-of (s5id / identity-91
                :ARG2 (s5so / or
                    :op1 (s5zz / 阻止-01
                        :ARG0 (s5rm / 人们)
                        :ARG1 (s5jc / 接触-01
                            :ARG0 (s5jh / 教会)
                            :ARG1 (s5ren / 人
                                :ARG0-of (s5xq / 寻求-01
                                    :ARG1 (s5bz / 帮助
                                        :possessor (s5god / 上帝))
                                    :manner (s5sb / 祝福-01
                                        :mod (s5jd / 简单)
                                        :aspect process)
                                    :place (s5qk / 情况
                                        :mod (s5gg / 各种))
                                    :aspect process))
                            :aspect process)
                        :polarity -
                        :aspect process)
                    :op2 (s5jz / 禁止-01
                        :ARG0 s5rm
                        :ARG1 s5jc
                        :polarity -
                        :aspect process))
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / 表示-01
    :ARG0 (s6g / country
        :name (s6gn / name :op1 "梵蒂冈"))
    :ARG1 (s6bu / but-91
        :ARG1 (s6ch / 成为-01
            :ARG0 (s6zh / thing
                :refer-number singular)
            :ARG1 (s6bz / 标志
                :mod (s6a / and
                    :op1 (s6hy / 欢迎-01
                        :ARG0 (s6god / 上帝)
                        :ARG1 (s6r1 / 人
                            :mod (s6so / 所有))
                        :aspect process)
                    :op2 (s6jn / 接纳-01
                        :ARG0 (s6tz / 天主)
                        :ARG1 (s6r2 / 人
                            :mod (s6so2 / 所有))
                        :aspect process)))
            :aspect state)
        :ARG2 (s6zi / 指出-01
            :ARG0 (s6wj / 文件
                :mod (s6gai / 该))
            :ARG1 (s6jd / 决定-01
                :ARG0 (s6sf / 神父)
                :manner (s6jc / 基础
                    :mod (s6zz / 逐案))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / 表示-01
    :ARG0 (s7g / country
        :name (s7gn / name :op1 "梵蒂冈"))
    :ARG1 (s7sh / 视-01
        :ARG0 s7g
        :ARG1 (s7mh / 婚姻)
        :ARG2 (s7bt / between
            :op1 (s7m / 男
                :quant 1)
            :op2 (s7w / 女
                :quant 1))
        :mod (s7rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯" :op2 "Víctor" :op3 "Manuel" :op4 "Fernández")
        :mod (s8j / 部长
            :mod (s8bu / 部
                :mod (s8jy0 / 教义)))
        :mod (s8zj / 主教
            :mod (s8zg / 总)))
    :ARG1 (s8jd / 坚定-01
        :ARG1 (s8sm / 声明
            :mod (s8xn / 新))
        :topic (s8jy / 教义
            :mod (s8cx / 传统)
            :possessor (s8jh / 教会)
            :topic (s8hy / 婚姻))
        :mod (s8rr / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9y / 要求-01
    :ARG1 (s9p / 人
        :mod (s9na / 那些)
        :refer-number plural
        :ARG0-of (s9j / 接受-01
            :ARG1 (s9b / 祝福-01
                :aspect process)
            :aspect performance))
    :ARG2 (s9d / 达到-01
        :ARG0 s9p
        :ARG1 (s9a / and
            :op1 (s9wm / 完美
                :mod (s9dd / 道德))
            :op2 (s9fx / 分析-01
                :mod (s9cd / 彻底)
                :mod (s9dd2 / 道德)
                :aspect process))
        :temporal (s9sx / 事先)
        :aspect process)
    :ARG1-of (s9hs / have-source-91
        :ARG2 (s9sh / 声明
            :mod (s9zf / 这份)))
    :polarity -
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 表示-01
    :ARG0 (s10g / country
        :name (s10gn / name :op1 "梵蒂冈"))
    :ARG1 (s10r / have-reason-91
        :ARG1 (s10bl / 祝福-01
            :ARG0 (s10sf / 神父)
            :ARG1 (s10m / 婚姻
                :mod (s10ts / 同性))
            :polarity -
            :aspect process)
        :ARG2 (s10sy / 祝福-01
            :ARG0 (s10god / 上帝)
            :ARG1 (s10zu / 罪恶)
            :polarity -
            :aspect process))
    :temporal (s10d / date-entity :year 2021)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11m / multi-sentence
    :snt1 (s11i / identity-91
        :ARG1 (s11zf / 祝福-01
            :aspect state)
        :ARG2 (s11ys / 仪式
            :quant 1
            :unit (s11uz / 种)
            :mod (s11lb / 礼拜)
            :mod (s11qd / 祈祷)
            :mod (s11qk / 祈求)
            :ARG1-of (s11zx / 执行-01
                :ARG0 (s11sf / 神父)
                :mod (s11tc / 通常)
                :aspect habitual)
            :purpose (s11qr / 请求-01
                :ARG1 (s11god / 上帝)
                :ARG2 (s11bx / 表示-01
                    :ARG0 s11god
                    :ARG1 (s11rf / 仁慈)
                    :ARG2 (s11or / or
                        :op1 (s11r / 人
                            :ARG1-of (s11bl / 祝福-01
                                :aspect process))
                        :op2 (s11rm / 人民))
                    :aspect performance)
                :aspect process))
        :place (s11tz / 天主教堂)
        :aspect state)
    :snt2 (s11b / but-91
        :ARG1 (s11gb / 改变-01
            :ARG0 s11tz
            :ARG1 (s11lz / 立场
                :mod (s11jb / 基本)
                :possessor s11tz)
            :polarity -
            :aspect performance)
        :ARG2 (s11bm / 表明-01
            :ARG1 (s11hl / 缓和-01
                :ARG1 (s11ls / 立场
                    :possessor s11tz
                    :topic (s11wt / 问题
                        :mod (s11zi / 这个)))
                :mod (s11yd / 一定)
                :aspect performance)
            :ARG2 (s11zh / thing
                :refer-number singular)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 当选-01
        :ARG0 (s12p / person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12t / 试图-01
        :ARG0 s12p
        :mod (s12y / 一直)
        :ARG1 (s12bg / 吸引-02
            :ARG1 (s12q / 群体
                :mod (s12x / 性)
                :mod (s12sh / 少数))
            :ARG2 (s12jr / 进入-01
                :ARG1 s12q
                :goal (s12jh / 教会)
                :aspect process)
            :manner (s12g / 改变-01
                :ARG0 s12p
                :ARG1 (s12jy / 教义
                    :mod (s12mz / 某些)
                    :mod (s12dd / 道德))
                :aspect process)
            :aspect process)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13j / 教导-01
        :ARG0 (s13jh / 教会)
        :ARG1 (s13rp / 同性恋者)
        :ARG2 (s13id / identity-91
            :ARG1 (s13xy / 吸引
                :mod (s13tx / 同性))
            :ARG2 (s13zz / 罪)
            :polarity -
            :aspect state)
        :aspect state)
    :ARG2 (s13sx / identity-91
        :ARG1 (s13xb / 性行为
            :mod (s13tx2 / 同性))
        :ARG2 s13zz
        :mod (s13q / 却)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
        (s1b :after s1bl)
        (s1b :overlap s1rr)
        (s1rr :overlap s1sh)
        (s1sh :before s1hd)
        (document-creation-time :before s2r)
        (s2r :overlap s2i)
        (s2r :overlap s2jx)
        (document-creation-time :before s3s)
        (s3s :overlap s3y)
        (s3s :overlap s3h)
        (document-creation-time :before s4b)
        (s4b :overlap s4yx)
        (s4b :overlap s4cn)
        (document-creation-time :before s5b)
        (s5b :overlap s5x)
        (s5d :overlap s5b)
        (document-creation-time :before s6r)
        (s6r :overlap s6ch)
        (document-creation-time :before s7b)
        (s7b :overlap s7sh)
        (document-creation-time :before s8b)
        (s8b :overlap s8jd)
        (document-creation-time :before s9y)
        (s9y :overlap s9d)
        (document-creation-time :before s10d)
        (s10d :overlap s10b)
        (present-reference :overlap s11i)
        (s11i :overlap s11bm)
        (document-creation-time :before s12d)
        (s12d :overlap s12c)
        (s12c :overlap s12t)
        (present-reference :overlap s13j)
        (s13j :overlap s13sx))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :neutral-affirmative s1bl)
        (author :full-affirmative s1jh)
        (author :full-affirmative s1rr)
        (author :full-negative s1sh)
        (author :full-affirmative s1hd)
        (author :full-affirmative s2r)
        (author :full-affirmative s2i)
        (author :full-negative s2jx)
        (author :full-affirmative s2mj)
        (author :full-affirmative s2zh)
        (author :full-negative s2cc)
        (author :full-affirmative s3s)
        (author :full-affirmative s3y)
        (author :neutral-affirmative s3bl)
        (author :full-affirmative s3h)
        (author :full-affirmative s4b)
        (author :neutral-affirmative s4yx)
        (author :neutral-affirmative s4bl)
        (author :full-negative s4cn)
        (author :full-negative s4lh)
        (author :full-affirmative s4mj)
        (author :full-affirmative s5b)
        (author :full-affirmative s5fb)
        (author :full-affirmative s5x)
        (author :full-negative s5zz)
        (author :full-negative s5jz)
        (author :full-affirmative s5jc)
        (author :neutral-affirmative s5xq)
        (author :full-affirmative s5sb)
        (author :full-affirmative s6r)
        (author :partial-affirmative s6ch)
        (author :full-affirmative s6hy)
        (author :full-affirmative s6jn)
        (author :full-affirmative s6zi)
        (author :partial-affirmative s6jd)
        (author :full-affirmative s7b)
        (author :full-affirmative s7sh)
        (author :full-affirmative s8b)
        (author :full-affirmative s8jd)
        (author :full-negative s9y)
        (author :partial-negative s9d)
        (author :partial-negative s9fx)
        (author :full-affirmative s9j)
        (author :full-affirmative s9b)
        (author :full-affirmative s10b)
        (author :full-negative s10bl)
        (author :full-negative s10sy)
        (author :full-affirmative s11i)
        (author :full-affirmative s11zf)
        (author :full-affirmative s11zx)
        (author :full-affirmative s11qr)
        (author :full-affirmative s11bx)
        (author :full-affirmative s11bl)
        (author :full-negative s11gb)
        (author :full-affirmative s11bm)
        (author :full-affirmative s11hl)
        (author :full-affirmative s12c)
        (author :full-affirmative s12t)
        (author :full-affirmative s12bg)
        (author :full-affirmative s12g)
        (author :full-affirmative s12jr)
        (author :full-affirmative s13j)
        (author :full-negative s13id)
        (author :full-affirmative s13sx))
    :coref ((s1p :same-entity s2f)
        (s2f :same-entity s3p)
        (s3p :same-entity s5p)
        (s5p :same-entity s12p)
        (s4g :same-entity s5g)
        (s5g :same-entity s6g)
        (s6g :same-entity s7g)
        (s7g :same-entity s10g)
        (s5w :same-entity s6wj)
        (s5bh :same-event s6zh)
        (s8sm :same-entity s9sh)
        (s3ch :same-entity s5jh)
        (s5jh :same-entity s8jh)
        (s8jh :same-entity s12jh)
        (s12jh :same-entity s13jh)
        (s1god :same-entity s5god)
        (s5god :same-entity s6god)
        (s6god :same-entity s10god)
        (s10god :same-entity s11god)
        (s1sf :same-entity s3sf)
        (s3sf :same-entity s4sf)
        (s4sf :same-entity s6sf)
        (s6sf :same-entity s10sf)
        (s10sf :same-entity s11sf)))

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
  the gold has, you do not: and :op1 批准-01; 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 批准-01 :ARG1 祝福-01; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣 ... (13 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; 批准-01 :ARG1 and; and :op1 祝福-01; 祝福-01 :ARG1 伴侣; 结合 :ARG1 伴侣; 结合; 结合 :aspect process ... (16 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一 ... (15 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :aspect state; and :op2 进行-01 ... (8 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 宣布-01 :ARG1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会 ... (3 more)
  you have, the gold does not: 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 教宗; 宣布-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :mod 情况; 祝福-01 :aspect process; 允许-01 :aspect performance; and :op2 具有-01; 具有-01 :ARG0 thing ... (9 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91; but-91 :ARG1 成为-01; 部分 :quant 1 ... (12 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :mod 情况; 祝福-01 :aspect process; 允许-01 :aspect performance; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 thing; thing ... (17 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and; and :op1 变化 ... (39 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 教宗; 批准-01 :ARG1 文件; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person; 宣布-01 :ARG1 变化; or :quote 宣布-01; or :op1 阻止-01; 阻止-01 ... (17 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 人 :quant 所有; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; thing :refer-number singular; 人 :mod 所有; 欢迎-01 :aspect performance; 人; 人 :mod 所有; 接纳-01 :aspect performance; 表示-01 :aspect performance; 指出-01 :ARG1 做出-01; 做出-01; 做出-01 :ARG0 神父; 做出-01 :ARG1 决定 ... (4 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 表示-01 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 视-01 :ARG2 之间; 男 :quant 1; 女 :quant 1; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization :name name; name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长; and :op2 总-主教 ... (14 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "Víctor Manuel Fernández"; individual-person :mod 总主教; 总主教; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization; organization :mod 教义; have-org-role-92 :ARG3 部长; 教义; 教义 :possessor 教会; 表示-01 :aspect performance
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02; 要求-02 :ARG1 人; 接受-01 :ARG1 祝福; 祝福; 人 :mod 那些; 那些; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 道德 ... (4 more)
  you have, the gold does not: 要求-01; have-source-91 :ARG1 要求-01; have-source-91; have-source-91 :ARG2 声明; 要求-01 :ARG1 人; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect process; 要求-01 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析; 要求-01 :aspect performance
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :cause 祝福-01; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; have-reason-91 :ARG2 祝福-01; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; or :op1 祈祷; 祈祷; or :op2 祈求; 祈求; 执行-01 :ARG1 祝福; 请求-01 :ARG0 s11x8 ... (23 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 and; identity-91 :ARG1 祝福-01; 祝福-01 :place 天主教堂; 天主教堂; 祝福-01 :aspect habitual; 仪式 :quant 1; 仪式 :unit 种; 种; or :op1 祈祷-00; 祈祷-00; or :op2 祈求-00; 祈求-00; 执行-01 :ARG1 祝福-01 ... (19 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :mod 一直; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 改变-01; 改变-01 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 进入-01 :aspect process ... (2 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者; 者 :mod 同性恋; and :op2 吸引; contrast-91 :ARG2 identity-91; 同性; 罪 ... (1 more)
  you have, the gold does not: 教导-01 :ARG1 人; 人; 人 :mod 同性恋; 教导-01 :ARG2 but-91; but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 吸引; but-91 :ARG2 identity-91; 教导-01 :mod 例如; 例如; 教导-01 :aspect habitual
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-negative 受到-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合(s1)); (author :partial-negative 受到-01(s1)); (author :partial-negative 考究-00(s1)); (重申-01(s2) :before 批准-01(s1)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :partial-negative 进行-01(s2)); (author :partial-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (宣布-01(s3) :before 重申-01(s2)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :neutral-affirmative 祝福-01(s3)); (author :full-affirmative 具有-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (神父(s1) :same-entity 神父(s3)); (表示-01(s4) :overlap 宣布-01(s3)); (root :modal author); (author :full-affirmative 表示-01(s4)); (author :full-affirmative 允许-01(s4)); (author :neutral-affirmative 祝福-01(s4)); (author :partial-negative 成为-01(s4)); (author :partial-negative 联系-01(s4)); (神父(s3) :same-entity 神父(s4)) ... (79 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: and :op1 批准-01; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :ARG1 结合-01; 结合-01; 结合-01 :ARG1 伴侣; 祝福-01 :aspect performance; and :op2 认为-01 ... (11 more)
  you have, the gold does not: person :mod 教宗; person :mod 天主教; 祝福-01 :ARG1 伴侣; 结合-02 :ARG1 伴侣; 结合-02; 结合-02 :aspect process; 祝福-01 :aspect process; 批准-01 :reason 认为-01; 认为-01 :ARG1 受到-02; 受到-02; 受到-02 :ARG0 伴侣; 受到-02 :ARG1 考究; 考究 :mod 道德; 受到-02 :polarity - ... (7 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG1 contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; and :op1 男; 男 :quant 一; 一; and :op2 女; 女 :quant 一; 一 ... (17 more)
  you have, the gold does not: 重申-01 :ARG1 and; and :op1 contrast-91; contrast-91 :ARG1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 between; between; between :op1 男; 男 :quant 1; between :op2 女; 女 :quant 1; identity-91 :mod 只能; identity-91 :aspect state; contrast-91 :ARG2 进行-01 ... (14 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 宣布-01 :ARG1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :ARG1 伴侣; 祝福-01 :condition 情况; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01; 具有-01 :ARG1 意义; 具有-01 :aspect state; 具有-01 :affectee 社区; 社区 :part 天主教会 ... (2 more)
  you have, the gold does not: person :mod 教宗; 宣布-01 :ARG1 and; and; and :op1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :affectee 伴侣; 祝福-01 :aspect process; 允许-01 :place 情况; 允许-01 :aspect process; and :op2 have-91; have-91; have-91 :ARG1 允许-01; have-91 :ARG2 意义 ... (4 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 and; and :op1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :ARG1 and; 伴侣 :mod 非; 非; 非 :mod 传统; 传统; 祝福-01 :condition 情况; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; and :op2 but-91 ... (14 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 允许-01; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :affectee and; 伴侣 :mod 非传统; 非传统; 祝福-01 :aspect process; 允许-01 :place 情况; 允许-01 :aspect process; but-91 :ARG2 and; and :op1 成为-01; 成为-01 :ARG0 祝福-01 ... (18 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG1 and; and; and :op1 变化; 变化 :quant 1; and :op3 implicit-predicate ... (35 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 person; person :mod 教宗; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG1 变化; identity-91 :ARG1 变化; identity-91; identity-91 :ARG2 or; or :op1 阻止-01; 阻止-01 ... (21 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 成为-01; 成为-01 :ARG0 这; 这; 人 :quant 所有; 表示-01 :aspect state; 决定-01 :place 基础; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 but-91; but-91 :ARG1 成为-01; 成为-01 :ARG0 thing; thing; thing :refer-number singular; 人 :mod 所有; 欢迎-01 :aspect process; 人; 人 :mod 所有; 所有; 接纳-01 :aspect process; 决定-01 :manner 基础; 指出-01 :aspect performance ... (1 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 之间; 之间 :op1 and; and; and :op1 男; 男 :quant 一; 一; and :op2 女; 女 :quant 一; 一 ... (1 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 视-01 :ARG2 between; between; between :op1 男; 男 :quant 1; between :op2 女; 女 :quant 1; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and; and :op1 部长 ... (15 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "Víctor"; name :op3 "Manuel"; name :op4 "Fernández"; individual-person :mod 部长; 部长 :mod 部; 部; 部 :mod 教义; individual-person :mod 主教; 主教; 主教 :mod 总; 总 ... (3 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 要求-02; 要求-02 :ARG1 人; 接受-01 :ARG1 祝福; 祝福; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :aspect performance; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德 ... (5 more)
  you have, the gold does not: 要求-01; 要求-01 :ARG1 人; 人 :refer-number plural; 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect process; 要求-01 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析-01; 分析-01; 分析-01 :mod 彻底; 分析-01 :mod 道德 ... (7 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; 祝福-01 :aspect process; have-reason-91 :ARG2 祝福-01; 祝福-01 :aspect process; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and; and :snt1 and; and; and :op1 identity-91; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 仪式 :mod or; or :op1 祈祷; or :op2 祈求; and :op2 执行-01 ... (27 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 identity-91; identity-91 :ARG1 祝福-01; 祝福-01 :aspect state; 仪式 :quant 1; 仪式 :unit 种; 种; 仪式 :mod 祈祷; 仪式 :mod 祈求; 执行-01 :ARG1 仪式; 执行-01 :aspect habitual; 仪式 :purpose 请求-01; 祝福-01 :ARG1 人; 祝福-01 ... (20 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :time date-entity; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 性 :mod 少数; 进入-01 :ARG0 群体; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 改变-01 :aspect performance; 吸引-01 :aspect habitual; 试图-01 :temporal 一直; 试图-01 :aspect habitual
  you have, the gold does not: 当选-01 :temporal date-entity; 试图-01 :mod 一直; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG1 群体; 群体 :mod 少数; 吸引-02 :ARG2 进入-01; 进入-01 :ARG1 群体; 进入-01 :goal 教会; 进入-01 :aspect process; 吸引-02 :manner 改变-01; 改变-01 :ARG0 person; 改变-01 :aspect process; 吸引-02 :aspect process ... (1 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; identity-91 :ARG1 and; and; and :op1 者; 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; contrast-91 :ARG2 identity-91; 罪
  you have, the gold does not: but-91; but-91 :ARG1 教导-01; 教导-01 :ARG1 同性恋者; 同性恋者; 教导-01 :ARG2 identity-91; identity-91 :ARG1 吸引; but-91 :ARG2 identity-91; identity-91 :mod 却; 却
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-negative 受到-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :after 祝福-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 受到-02(s1)); (受到-02(s1) :before 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-02(s1)); (author :full-negative 受到-02(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 进行-01(s2)); (author :full-affirmative 结合-02(s2)); (author :full-affirmative 祝福-01(s2)); (author :full-negative 出现-01(s2)); (person(s1) :same-entity person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 允许-01(s3)); (宣布-01(s3) :overlap have-91(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :neutral-affirmative 祝福-01(s3)); (author :full-affirmative have-91(s3)); (person(s2) :same-entity person(s3)) ... (104 more)

## Practice document 7 (zh-t0015)

The document, one sentence per line: the sentence number, a tab, its words.

1	随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。
2	面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。
3	随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。
4	面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。
5	部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。
6	有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。
7	冬至 广州 温 3.3 °C 至 12 °C 。
8	广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。
9	面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。
10	教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。
11	强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。
12	广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 宜 提供 学生 热饮 以 避寒 ，
13	宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。
14	专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。
15	而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。
16	教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。
17	泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。
18	专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1p / 打破-01
    :ARG0 (s1x / 至-00
        :ARG1 (s1w / 气温
            :possessor (s1g2 / city
                :name (s1n2 / name :op1 "广州" :op2 "市")))
        :ARG2 (s1k / temperature-quantity :quant 3.3 :unit (s1u / 度))
        :manner (s1j / 急骤)
        :aspect performance)
    :ARG1 (s1r / 纪录
        :temporal (s1y / 近年))
    :temporal (s1b / 带来-01
        :ARG0 (s1d / 冬至
            :mod (s1dd / 当日))
        :ARG1 (s1c / 寒潮
            :mod (s1ra / 罕见)
            :ARG0-of (s1a / 袭击-01
                :ARG1 (s1g / province
                    :name (s1n3 / name :op1 "广东"))
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2i / 引发-01
    :ARG0 (s2q / 强制-01
        :ARG0 (s2x / 学校)
        :ARG1 (s2s / 学生
            :ARG0-of (s2r / 返校-01
                :mod (s2f / 首次)
                :place (s2e / 环境 :mod (s2y / 严寒))
                :aspect performance))
        :ARG2 (s2c / 穿-01
            :ARG0 s2s
            :ARG1 (s2v / 校服)
            :temporal (s2w / 寒潮)
            :aspect process)
        :aspect performance)
    :ARG1 (s2g / 关注 :mod (s2h / 广泛))
    :cause (s2m / 面对-00
        :ARG1 s2s
        :aspect state)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3m / 迎来-01
    :ARG0 (s3a / and
        :op1 (s3g / province :name (s3n / name :op1 "广东"))
        :op2 (s3c / city :name (s3n2 / name :op1 "广州"))
        :op3 (s3d / 地 :mod (s3e / 等)))
    :ARG1 (s3w / 温
        :mod (s3z / 最低)
        :temporal (s3j / 今年))
    :temporal (s3b / 带来-01
        :ARG0 (s3x / 积雪)
        :ARG1 (s3p / 寒潮 :mod (s3q / 南方))
        :aspect performance)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :cause (s4m / 面对-00
        :ARG1 (s4s / 学生
            :ARG0-of (s4r / 返校-01
                :mod (s4f / 首次)
                :place (s4e / 天气 :mod (s4y / 寒冷))
                :aspect performance))
        :aspect state)
    :op1 (s4p / 发-01
        :ARG0 (s4d / 部门 :mod (s4t / 教育) :mod (s4o / 多地))
        :ARG1 (s4q / 提醒)
        :aspect performance)
    :op2 (s4j / 要求-01
        :ARG0 s4d
        :ARG1 (s4x / 学校)
        :ARG2 (s4k / 强迫-01
            :polarity -
            :ARG0 s4x
            :ARG1 s4s
            :ARG2 (s4c / 穿-01
                :ARG0 s4s
                :ARG1 (s4v / 校服)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s4z / 重视-01
        :ARG0 s4d
        :ARG1 (s4w / 安全 :possessor s4s)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5q / 强制-01
            :polarity -
            :ARG0 (s5x / school :mod (s5x2 / 小学) :mod (s5x3 / 部分))
            :ARG1 (s5v / 校服)
            :ARG2 (s5c / 穿-01
                :ARG1 s5v
                :manner (s5o / 外)
                :aspect process)
            :aspect state)
        :op2 (s5p / 提供-01
            :ARG0 (s5y / school)
            :ARG1 (s5z / 保暖服)
            :aspect performance))
    :ARG2 (s5f / 投诉-01
        :ARG0 (s5h / 家长
            :possessor (s5m / 中学生)
            :mod (s5i / 也))
        :ARG1 (s5g / and
            :op1 (s5j / 强制-01
                :ARG0 (s5k / school :mod (s5k2 / 初中))
                :ARG1 (s5n / 校服 :mod (s5w / 外套))
                :ARG2 (s5l / 穿-01 :ARG1 s5n :aspect process)
                :aspect performance)
            :op2 (s5r / 保暖-01
                :ARG0 s5n
                :aspect state))))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 表示-01
        :ARG0 (s6s / 学生
            :ARG0-of (s6f / 发-01
                :ARG1 (s6v / 视频)
                :aspect performance))
        :ARG1 (s6q / 要求-01
            :ARG0 (s6y / 学校)
            :ARG2 (s6p / 穿-01
                :ARG1 (s6j / 外套 :mod (s6j2 / 校服))
                :manner (s6o / 外)
                :aspect process)
            :aspect performance)
        :aspect performance)
    :op2 (s6k / 酷似-00
        :ARG0 (s6n / 学生 :mod (s6n2 / 许多))
        :ARG1 (s6t / 人 :mod (s6r / 轮胎))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7c / 至-00
    :ARG1 (s7t / 温
        :possessor (s7g / city :name (s7n / name :op1 "广州")))
    :ARG2 (s7v / value-interval
        :op1 (s7k / temperature-quantity :quant 3.3 :unit (s7u / °C))
        :op2 (s7k2 / temperature-quantity :quant 12 :unit (s7u2 / °C)))
    :temporal (s7d / 冬至)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8q / 强调-01
    :ARG0 (s8g / government-organization
        :name (s8n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8f / 强制-01
        :polarity -
        :ARG0 s8g
        :ARG1 (s8s / 学生
            :ARG0-of (s8r / 返校-01 :aspect performance))
        :ARG2 (s8c / 穿-01
            :ARG0 s8s
            :ARG1 (s8x / 校服 :mod (s8y / 统一))
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 回应-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :cause (s9m / 面对-00
        :ARG1 (s9c / 情况 :mod (s9d / 此))
        :aspect state)
    :ARG1 (s9b / and-but
        :op1 (s9e / and
            :op1 (s9p / 提醒-01
                :ARG0 s9g
                :ARG1 (s9x / 学校)
                :ARG2 (s9z / 重视-01
                    :ARG0 s9x
                    :ARG1 (s9a / 安全)
                    :aspect state)
                :aspect performance)
            :op2 (s9q / 强制-01
                :polarity -
                :ARG0 s9g
                :ARG2 (s9w / 穿-01
                    :ARG1 (s9v / 校服)
                    :aspect process)
                :aspect process))
        :op2 (s9f / 促进-01
            :ARG0 s9g
            :ARG1 (s9k / 做好-01
                :ARG0 (s9t / 学生)
                :ARG1 (and
                    :op1 (s9h / 防寒-01 :ARG0 s9t :aspect activity)
                    :op2 (s9j / 保暖-01 :ARG0 s9t :aspect activity))
                :aspect performance)
            :aspect process))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :ARG0 (s10e / 专家 :mod (s10e2 / 教育))
    :ARG1 (s10a / and
        :op1 (s10d / 下跌-01
            :ARG1 (s10g / 气温
                :possessor (s10r / 地区
                    :mod (s10f / 南方)
                    :temporal (s10j / 今年)))
            :extent (s10h / 幅度 :ARG1-of (s10k / 壮观-00))
            :aspect performance)
        :op2 (s10q / 感冒-01
            :ARG0 (s10v / 返校生 :mod (s10w / 首批))
            :aspect habitual))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11m / multi-sentence
    :snt1 (s11i / 影响-01
        :ARG0 (s11q / 强制-01 :ARG1 (s11v / 校服) :aspect state)
        :ARG1 (s11a / 安全)
        :aspect performance)
    :snt2 (s11g / and
        :op1 (s11x / 指引-01
            :ARG0 (s11d / 部门 :mod (s11d2 / 教育))
            :ARG1 (s11y / 学校)
            :ARG2 (s11z / 至上-00 :ARG1 (s11e / 生命) :aspect state)
            :aspect performance)
        :op2 (s11w / 着重-01
            :ARG0 s11d
            :ARG1 (s11f / 体验-01
                :ARG0 (s11h / 学生)
                :ARG1 (s11j / 安全)
                :aspect activity)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12p / 表示-01
    :ARG0 (s12g / government-organization
        :name (s12nn / name :op1 "广州" :op2 "教育局"))
    :temporal (s12d / date-entity :day 22)
    :ARG1 (s12a / and
        :op1 (s12q / 提醒-01
            :ARG0 s12g
            :ARG1 (s12x / 学校 :mod (s12k / 各))
            :temporal (s12t / 时
                :op1 (s12u / 通知-01
                    :ARG1 (s12v / 返校-01
                        :ARG0 (s12w / 学生))))
            :ARG2 (s12r / 注意-01
                :ARG0 s12w
                :ARG1 (s12y / 保暖-01 :ARG0 s12w :aspect activity)
                :aspect activity)
            :aspect performance)
        :op2 (s12n / 强制-01
            :polarity -
            :ARG0 s12g
            :ARG2 (s12o / 穿-01
                :ARG0 s12w
                :ARG1 (s12c / 校服)
                :aspect process)
            :aspect process)
        :op3 (s12z / 提供-01
            :ARG0 s12g
            :ARG1 (s12m / 热饮)
            :ARG2 s12w
            :purpose (s12p2 / 避寒-00 :ARG0 s12w :aspect activity)
            :mod (s12f / 也)
            :aspect performance))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13r / 呼吁-01
    :ARG0 (s13s / school
        :mod (s13t / 多)
        :mod (s13c / city :name (s13n / name :op1 "宁波")))
    :mod (s13m / 同样)
    :ARG1 (s13w / 穿-01
        :polarity -
        :ARG0 (s13x / 学生)
        :ARG1 (s13v / 校服)
        :temporal (s13y / 近期)
        :other-role (s13z / 上下课-00 :ARG0 s13x)
        :aspect process)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14p / 指出-01
    :ARG0 (s14e / 专家)
    :ARG1 (s14a / and
        :op1 (s14d / 异常-00
            :ARG1 (s14s / 速度
                :ARG1-of (s14g / 降温-01
                    :ARG1 (s14r / 地区
                        :mod (s14f / 南方)
                        :temporal (s14j / 今年))
                    :aspect performance))
            :aspect state)
        :op2 (s14q / 感冒-01
            :ARG0 (s14x / 学生
                :mod (s14y / 批 :ord (s14o / ordinal-entity :value 1))
                :ARG0-of (s14z / 体验-01
                    :ARG1 (s14w / 寒冬)
                    :aspect activity))
            :aspect state))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15l / 令-01
    :ARG0 (s15x / 习惯-01
        :ARG0 (s15z / school
            :mod (s15z2 / 中学)
            :mod (s15z3 / 部分))
        :ARG1 (s15q / 强制-01
            :ARG0 s15z
            :ARG1 (s15v / 校服)
            :aspect habitual)
        :temporal (s15t / 过去)
        :aspect state)
    :ARG1 (s15s / 学生)
    :ARG2 (s15m / 保暖-01
        :ARG0 s15s
        :place (s15e / 天气 :mod (s15f / 严寒))
        :aspect state)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16p / 提醒-01
    :ARG0 (s16d / 部门 :mod (s16e / 教育))
    :ARG1 (s16x / 学校)
    :manner (s16a / 安排-01 :ARG0 s16x :aspect performance)
    :ARG2 (s16i / identity-91
        :ARG1 (s16s / 安全 :possessor (s16q / 学生))
        :ARG2 (s16t / 任务 :mod (s16f / 首要))
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17d / 下达-01
        :ARG0 (s17g / government-organization
            :name (s17n / name :op1 "泉州" :op2 "教育局"))
        :ARG1 (s17t / 通知)
        :mod (s17u / 也)
        :aspect performance)
    :op2 (s17m / 禁止-01
        :ARG0 s17g
        :ARG1 (s17f / 强迫-01
            :ARG0 (s17c / 校方)
            :ARG1 (s17s / 学生)
            :ARG2 (s17v / 穿-01
                :ARG0 s17s
                :ARG1 (s17w / 校服)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s17b / 保障-01
        :ARG0 (s17h / 这)
        :ARG1 (s17j / 做足-00
            :ARG0 s17s
            :ARG1 (s17k / 防护)
            :manner (s17l / 及时)
            :aspect performance)
        :temporal (s17y / 情况
            :ARG1-of (s17p / 经历-01
                :ARG0 s17s
                :ARG1 (s17r / 寒潮)
                :mod (s17o / 久未)
                :aspect state))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18p / 建议-01
    :ARG0 (s18e / 专家)
    :ARG1 (s18h / 有利于-01
        :ARG0 (s18a / and
            :op1 (s18d / 延后-01
                :ARG0 (s18s / 学校)
                :ARG1 (s18r / 日期 :mod (s18r2 / 返校))
                :manner (s18m / 适度)
                :aspect performance)
            :op2 (s18o / 安排-01
                :ARG0 s18s
                :ARG1 (s18q / 返校-01
                    :mod (s18j / 分批)
                    :ARG0 (s18w / 学生))
                :aspect performance))
        :ARG1 (s18x / 适应-01
            :ARG0 (s18y / 学生)
            :aspect state)
        :mod (s18z / 均)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (s1b :after s1p)
               (s1a :overlap s1b)
               (s1x :overlap s1p)
               (s1d :overlap s1b)
               (s1p :before s1y)
               (document-creation-time :before s2i)
               (s2q :overlap s2i)
               (s2c :overlap s2q)
               (s2m :overlap s2i)
               (s2r :overlap s2q)
               (document-creation-time :before s3m)
               (s3b :overlap s3m)
               (s3j :overlap s3m)
               (document-creation-time :before s4p)
               (s4j :overlap s4p)
               (s4z :overlap s4p)
               (s4m :overlap s4p)
               (s4r :overlap s4m)
               (s4k :overlap s4j)
               (s4c :overlap s4k)
               (document-creation-time :before s5p)
               (s5q :overlap s5p)
               (s5f :overlap s5p)
               (s5j :overlap s5f)
               (s5r :overlap s5f)
               (s5c :overlap s5q)
               (s5l :overlap s5j)
               (document-creation-time :before s6x)
               (s6f :overlap s6x)
               (s6q :overlap s6x)
               (s6p :overlap s6q)
               (s6k :overlap s6x)
               (document-creation-time :before s7c)
               (s7d :overlap s7c)
               (document-creation-time :before s8q)
               (s8f :overlap s8q)
               (s8r :overlap s8f)
               (s8c :overlap s8f)
               (document-creation-time :before s9r)
               (s9m :overlap s9r)
               (s9p :overlap s9r)
               (s9q :overlap s9p)
               (s9z :overlap s9p)
               (s9w :overlap s9q)
               (s9f :overlap s9r)
               (s9k :overlap s9f)
               (s9h :overlap s9k)
               (s9j :overlap s9k)
               (document-creation-time :before s10p)
               (s10d :overlap s10p)
               (s10q :overlap s10p)
               (s10k :overlap s10d)
               (s10j :overlap s10d)
               (present-reference :overlap s11i)
               (s11q :overlap s11i)
               (present-reference :overlap s11w)
               (s11x :overlap s11w)
               (s11f :overlap s11w)
               (s11z :overlap s11x)
               (document-creation-time :before s12p)
               (s12d :overlap s12p)
               (s12q :overlap s12p)
               (s12u :overlap s12q)
               (s12r :overlap s12q)
               (s12y :overlap s12r)
               (s12n :overlap s12p)
               (s12o :overlap s12n)
               (s12z :overlap s12p)
               (s12p2 :overlap s12z)
               (document-creation-time :before s13r)
               (s13w :overlap s13r)
               (s13y :overlap s13w)
               (s13z :overlap s13w)
               (document-creation-time :before s14p)
               (s14d :overlap s14p)
               (s14g :overlap s14d)
               (s14j :overlap s14g)
               (s14q :overlap s14p)
               (s14z :overlap s14q)
               (present-reference :overlap s15l)
               (s15x :after s15l)
               (s15t :overlap s15x)
               (s15q :overlap s15x)
               (s15m :overlap s15l)
               (present-reference :overlap s16p)
               (s16a :overlap s16p)
               (s16i :overlap s16p)
               (document-creation-time :before s17d)
               (s17m :overlap s17d)
               (s17f :overlap s17m)
               (s17v :overlap s17f)
               (s17b :overlap s17d)
               (s17j :overlap s17b)
               (s17p :overlap s17b)
               (present-reference :overlap s18p)
               (s18h :overlap s18p)
               (s18d :overlap s18h)
               (s18o :overlap s18d)
               (s18q :overlap s18o)
               (s18x :overlap s18h))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1x)
            (author :full-affirmative s1b)
            (author :full-affirmative s1a)
            (author :full-affirmative s2i)
            (author :full-affirmative s2q)
            (author :full-affirmative s2c)
            (author :full-affirmative s2r)
            (author :full-affirmative s2m)
            (author :full-affirmative s3m)
            (author :full-affirmative s3b)
            (author :full-affirmative s4p)
            (author :full-affirmative s4j)
            (author :full-negative s4k)
            (author :full-affirmative s4c)
            (author :full-affirmative s4z)
            (author :full-affirmative s4m)
            (author :full-affirmative s4r)
            (author :full-negative s5q)
            (author :full-affirmative s5c)
            (author :full-affirmative s5p)
            (author :full-affirmative s5f)
            (author :full-affirmative s5j)
            (author :partial-negative s5r)
            (author :full-affirmative s5l)
            (author :full-affirmative s6x)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6p)
            (author :full-affirmative s6k)
            (author :full-affirmative s7c)
            (author :full-affirmative s8q)
            (author :full-negative s8f)
            (author :full-affirmative s8r)
            (author :full-affirmative s8c)
            (author :full-affirmative s9r)
            (author :full-affirmative s9p)
            (author :full-negative s9q)
            (author :full-affirmative s9w)
            (author :full-affirmative s9f)
            (author :full-affirmative s9k)
            (author :full-affirmative s9h)
            (author :full-affirmative s9j)
            (author :full-affirmative s9m)
            (author :full-affirmative s9z)
            (author :full-affirmative s10p)
            (author :full-affirmative s10d)
            (author :full-affirmative s10q)
            (author :full-affirmative s10k)
            (author :neutral-affirmative s11i)
            (author :full-affirmative s11q)
            (author :full-affirmative s11x)
            (author :full-affirmative s11w)
            (author :full-affirmative s11f)
            (author :full-affirmative s11z)
            (author :full-affirmative s12p)
            (author :full-affirmative s12q)
            (author :full-affirmative s12u)
            (author :full-affirmative s12r)
            (author :full-affirmative s12y)
            (author :full-negative s12n)
            (author :full-affirmative s12o)
            (author :full-affirmative s12z)
            (author :full-affirmative s12p2)
            (author :full-affirmative s13r)
            (author :neutral-negative s13w)
            (author :full-affirmative s14p)
            (author :full-affirmative s14d)
            (author :full-affirmative s14g)
            (author :full-affirmative s14q)
            (author :full-affirmative s14z)
            (author :neutral-affirmative s15l)
            (author :full-affirmative s15x)
            (author :full-affirmative s15q)
            (author :partial-negative s15m)
            (author :full-affirmative s16p)
            (author :full-affirmative s16a)
            (author :full-affirmative s17d)
            (author :full-affirmative s17m)
            (author :partial-negative s17f)
            (author :full-affirmative s17v)
            (author :full-affirmative s17b)
            (author :full-affirmative s17j)
            (author :full-affirmative s17p)
            (author :full-affirmative s18p)
            (author :full-affirmative s18h)
            (author :full-affirmative s18d)
            (author :neutral-affirmative s18o)
            (author :full-affirmative s18q)
            (author :full-affirmative s18x))
    :coref ((s2x :same-entity s4x)
            (s2s :same-entity s4s)
            (s4s :same-entity s8s)
            (s8s :same-entity s9t)
            (s9t :same-entity s11h)
            (s11h :same-entity s12w)
            (s12w :same-entity s14x)
            (s14x :same-entity s15s)
            (s15s :same-entity s16q)
            (s16q :same-entity s17s)
            (s17s :same-entity s18y)
            (s4x :same-entity s9x)
            (s9x :same-entity s11y)
            (s11y :same-entity s16x)
            (s16x :same-entity s18s)
            (s4d :same-entity s11d)
            (s11d :same-entity s16d)
            (s8g :same-entity s9g)
            (s9g :same-entity s12g)
            (s10r :same-entity s14r)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1b / 打破-01
    :ARG0 (s1q / 至-01
        :ARG0 (s1t / 气温 :possessor (s1c / city :name (s1n / name :op1 "广州" :op2 "市")))
        :ARG1 (s1k / temperature-quantity :quant 3.3 :unit (s1u / 度))
        :manner (s1j / 急骤)
        :aspect performance)
    :ARG1 (s1r / 纪录 :mod (s1y / 近年))
    :cause (s1l / 带来-01
        :ARG0 (s1d / 冬至 :mod (s1dd / 当日))
        :ARG1 (s1h / 寒潮 :mod (s1rr / 罕见) :ARG0-of (s1x / 袭击-01 :ARG1 (s1g / province :name (s1gn / name :op1 "广东")) :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2y / 引发-01
    :cause (s2m / 面对-01
        :ARG1 (s2st / 学生 :ARG0-of (s2r / 返校-01 :mod (s2sh / 首次) :place (s2e / 环境 :mod (s2yan / 严寒)) :aspect performance))
        :aspect performance)
    :ARG0 (s2f / 强制-01
        :ARG0 (s2sc / 学校)
        :ARG1 s2st
        :ARG2 (s2c / 穿-01 :ARG0 s2st :ARG1 (s2u / 校服) :temporal (s2xia / 下 :op1 (s2j / 寒潮)) :aspect performance)
        :aspect performance)
    :ARG1 (s2g / 关注 :mod (s2b / 广泛))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3y / 迎来-01
    :ARG0 (s3g / and :op1 (s3p / province :name (s3pn / name :op1 "广东")) :op2 (s3c / city :name (s3cn / name :op1 "广州")) :mod (s3d / 等))
    :ARG1 (s3t / 温 :mod (s3m / 最低) :temporal (s3j / 今年))
    :cause (s3l / 带来-01 :ARG0 (s3q / 积雪) :ARG1 (s3h / 寒潮 :mod (s3nf / 南方)) :aspect performance)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4f / 发出-01
    :cause (s4m / 面对-01
        :ARG1 (s4st / 学生 :ARG0-of (s4r / 返校-01 :mod (s4sh / 首次) :place (s4tq / 天气 :mod (s4hl / 寒冷)) :aspect performance))
        :aspect performance)
    :ARG0 (s4b / 部门 :mod (s4bj / 教育) :place (s4ld / 地 :mod (s4dd / 多)))
    :ARG1 (s4and / and
        :op1 (s4t / 提醒)
        :op2 (s4q / 要求-01 :ARG0 s4b :ARG1 (s4sc / 学校) :ARG2 (s4qq / 强迫-01 :polarity - :ARG0 s4sc :ARG1 s4st :ARG2 (s4c / 穿-01 :ARG0 s4st :ARG1 (s4u / 校服) :aspect performance) :aspect performance) :aspect performance)
        :op3 (s4zs / 重视-01 :ARG0 s4b :ARG1 (s4sa / 安全 :possessor s4st) :aspect performance))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5bt / but-91
    :ARG1 (s5a / and
        :op1 (s5g / 强制-01 :polarity - :ARG0 (s5xs / 小学 :mod (s5bf / 部分)) :ARG2 (s5w / 穿-01 :ARG1 (s5xf / 校服) :mod (s5wa / 外) :aspect activity) :aspect state)
        :op2 (s5p / 提供-01 :ARG0 (s5x2 / 校) :ARG1 (s5bn / 保暖服) :aspect performance))
    :ARG2 (s5k / 投诉-01 :ARG0 (s5pa / 家长 :mod (s5zs / 中学生)) :mod (s5ye / 也) :ARG1 (s5ct / and :op1 (s5cq / 强制-01 :ARG0 (s5cz / 初中) :ARG2 (s5c2 / 穿-01 :ARG1 (s5xt / 校服) :mod (s5jt / 外套) :aspect performance) :aspect performance) :op2 (s5nb / 保暖-01 :mod (s5nan / 难) :aspect state)) :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6b / 表示-01
    :ARG0 (s6s / 学生 :ARG0-of (s6f / 发-01 :ARG1 (s6v / 视频) :aspect performance))
    :ARG1 (s6and / and
        :op1 (s6r / 要求-01 :ARG0 (s6x / 学校) :ARG2 (s6z / 着-00 :ARG1 (s6ct / 外套 :mod (s6xf / 校服)) :mod (s6w / 外) :aspect process) :aspect performance)
        :op2 (s6k / 酷似-01 :ARG0 (s6xu / 学生 :mod (s6xm / 许多)) :ARG1 (s6tt / 人 :mod (s6ttx / 轮胎)) :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / 至-01
    :ARG0 (s7w / 温 :mod (s7c / city :name (s7n / name :op1 "广州")) :temporal (s7d / 冬至))
    :ARG1 (s7t / temperature-quantity :quant 12 :unit (s7u / °C))
    :ARG2 (s7t2 / temperature-quantity :quant 3.3 :unit (s7u2 / °C))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8q / 强调-01
    :ARG0 (s8e / government-organization :name (s8n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s8qz / 强制-01 :polarity - :ARG0 s8e :ARG1 (s8st / 学生) :ARG2 (s8c / 穿-01 :ARG0 s8st :ARG1 (s8u / 校服) :manner (s8tg / 统一) :temporal (s8fx / 返校-01 :ARG0 s8st :aspect performance) :aspect performance) :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 回应-01
    :cause (s9m / 面对-01 :ARG1 (s9q / 情况 :mod (s9ci / 此)) :aspect performance)
    :ARG0 (s9e / government-organization :name (s9n / name :op1 "广州" :op2 "市" :op3 "教育局"))
    :ARG1 (s9ab / and-but
        :op1 (s9ti / 提醒 :ARG0 s9e :ARG1 (s9xx / 学校) :ARG2 (s9ch / 重视-01 :ARG0 s9xx :ARG1 (s9aq / 安全) :aspect performance) :mod (s9yi / 已) :aspect performance)
        :op2 (s9cy / 促进-01 :ARG0 s9e :ARG1 (s9zb / 做好-01 :ARG0 (s9xs / 学生) :ARG1 (s9bn / 保暖 :mod (s9fh / 防寒)) :aspect performance) :aspect performance))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10p / 指出-01
    :ARG0 (s10e / 专家 :mod (s10j / 教育))
    :ARG1 (s10a / and
        :op1 (s10d / 下跌-01 :ARG0 (s10t / 气温 :place (s10r / 地区 :mod (s10n / 南方)) :temporal (s10y / 今年)) :ARG1 (s10f / 幅度 :mod (s10z / 壮观)) :aspect performance)
        :op2 (s10g / 感冒-01 :ARG0 (s10rr / 返校生 :mod (s10sh / 首批)) :mod (s10yi / 易) :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11m / multi-sentence
    :snt1 (s11y / 影响-01 :ARG0 (s11f / 强制-01 :ARG1 (s11u / 校服) :aspect performance) :ARG1 (s11an / 安全) :mod (s11hu / 或) :aspect performance)
    :snt2 (s11and / and
        :op1 (s11zl / 指引-01 :ARG0 (s11dp / 部门 :mod (s11jy / 教育)) :ARG1 (s11xu / 学校) :ARG2 (s11ms / 至上 :mod (s11sh2 / 生命)) :aspect performance)
        :op2 (s11z / 着重-01 :ARG0 s11dp :ARG1 (s11tg / 体验-01 :ARG0 (s11st / 学生) :ARG1 (s11aq / 安全) :aspect performance) :aspect performance))
    )

# ::snt 12
# sentence level graph:
(s12m / 表示-01
    :ARG0 (s12e / government-organization :name (s12n / name :op1 "广州" :op2 "教育局"))
    :temporal (s12d / date-entity :day 22)
    :ARG1 (s12a / and
        :op1 (s12t / 提醒 :ARG0 s12e :ARG1 (s12xx / 学校 :mod (s12g / 各)) :ARG2 (s12yz / 注意-01 :ARG0 (s12st / 学生) :ARG1 (s12bn / 保暖) :aspect performance) :temporal (s12tn / 通知 :ARG1 (s12rt / 返校-01 :ARG0 s12st :aspect performance)) :aspect performance)
        :op2 (s12qq / 强制-01 :polarity - :ARG0 s12e :ARG1 s12st :ARG2 (s12cs / 穿-01 :ARG0 s12st :ARG1 (s12u / 校服) :mod (s12bi / 必须) :aspect performance) :aspect state)
        :op3 (s12pt / 提供-01 :ARG0 s12xx :ARG1 (s12rd / 热饮) :ARG2 s12st :purpose (s12bh / 避寒-00 :ARG0 s12st :aspect process) :mod (s12ye / 也) :mod (s12yi / 宜) :aspect performance))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13h / 呼吁-02
    :ARG0 (s13xx / 学校 :quant (s13d / 多) :place (s13c / city :name (s13cn / name :op1 "宁波")))
    :mod (s13tg / 同样)
    :ARG1 (s13cw / 穿-01 :ARG0 (s13st / 学生) :ARG1 (s13u / 校服) :polarity - :temporal (s13jq / 近期) :temporal (s13sg / 上下课-00) :aspect performance)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14p / 指出-01
    :ARG0 (s14e / 专家)
    :ARG1 (s14a / and
        :op1 (s14d / 降温-01 :manner (s14sp / 速度 :mod (s14yc / 异常)) :temporal (s14j / 今年) :place (s14r / 地区 :mod (s14nf / 南方)) :aspect performance)
        :op2 (s14g / 感冒-01 :ARG0 (s14st / 学生 :ord (ordinal-entity :value 1 :unit (s14b / 批)) :ARG0-of (s14tx / 体验-01 :ARG1 (s14hd / 寒冬) :aspect performance)) :mod (s14ry / 容易) :aspect state))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15l / 令-01
    :ARG0 (s15x / 习惯-01 :ARG0 (s15m / 中学 :mod (s15bf / 部分)) :ARG1 (s15q / 强制-01 :ARG1 (s15cl / 校服)) :temporal (s15g / 过去) :aspect state)
    :ARG1 (s15st / 学生)
    :ARG2 (s15bn / 保暖-01 :ARG1 s15st :mod (s15nan / 难) :place (s15tq / 天气 :mod (s15yan / 严寒)) :aspect state)
    :mod (s15er / 而)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16t / 提醒 :ARG0 (s16b / 部门 :mod (s16e / 教育)) :ARG1 (s16sc / 学校) :ARG2 (s16ii / identity-91 :ARG1 (s16ss / 安全 :possessor (s16st / 学生)) :ARG2 (s16xy / 任务 :mod (s16sh / 首要)) :temporal (s16an / 安排-01 :ARG0 s16sc :aspect performance) :aspect state) :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17x / 下达-01 :ARG0 (s17e / government-organization :name (s17n / name :op1 "泉州" :op2 "教育局")) :ARG1 (s17tz / 通知 :topic (s17jz / 禁止-01 :ARG0 s17e :ARG1 (s17f / 强迫-01 :ARG0 (s17xf / 校方) :ARG1 (s17st / 学生) :ARG2 (s17c / 穿-01 :ARG0 s17st :ARG1 (s17u / 校服) :aspect performance) :aspect process) :aspect performance)) :mod (s17ye / 也) :aspect performance)
    :op2 (s17bz / 保障-01 :ARG0 (s17zh / 这) :ARG1 (s17bf / 做足-00 :ARG0 (s17st2 / 学生) :ARG1 (s17fh / 防护) :temporal (s17jj / 经历-01 :ARG0 s17st2 :ARG1 (s17cb / 寒潮) :mod (s17jw / 久未) :aspect performance) :manner (s17jsh / 及时) :aspect performance) :aspect performance))

# ::snt 18
# sentence level graph:
(s18j / 建议-01
    :ARG0 (s18e / 专家)
    :ARG1 (s18ar / 有利于-01
        :ARG0 (s18or / or
            :op1 (s18yq / 延后-01 :ARG0 (s18x / 学校) :ARG1 (s18rd / 日期 :mod (s18fx / 返校)) :manner (s18sd / 适度) :aspect performance)
            :op2 (s18an / 安排-01 :ARG0 s18x :ARG1 (s18fp / 返校-01 :manner (s18fb / 分批) :aspect performance) :aspect performance))
        :mod (s18jn / 均)
        :ARG1 (s18st / 学生)
        :ARG2 (s18sy / 适应-01 :ARG0 s18st :aspect process)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
        (s1l :after s1b)
        (document-creation-time :before s2y)
        (document-creation-time :before s3y)
        (s3l :after s3y)
        (document-creation-time :before s4f)
        (s4f :after s4m)
        (document-creation-time :before s5k)
        (document-creation-time :before s6b)
        (document-creation-time :before s7r)
        (document-creation-time :before s8q)
        (document-creation-time :before s9r)
        (s9r :before s9m)
        (document-creation-time :before s10p)
        (present-reference :overlap s11y)
        (document-creation-time :before s12m)
        (s12d :overlap s12m)
        (document-creation-time :before s13h)
        (document-creation-time :before s14p)
        (document-creation-time :before s15l)
        (document-creation-time :before s16t)
        (document-creation-time :before s17x)
        (present-reference :overlap s18j))
    :modal ((root :modal author)
        (author :full-affirmative s1b)
        (author :full-affirmative s1q)
        (author :full-affirmative s1l)
        (author :full-affirmative s1x)
        (author :full-affirmative s2y)
        (author :full-affirmative s2m)
        (author :full-affirmative s2f)
        (author :full-affirmative s2c)
        (author :full-affirmative s2r)
        (author :full-affirmative s3y)
        (author :full-affirmative s3l)
        (author :full-affirmative s4f)
        (author :full-affirmative s4m)
        (author :full-affirmative s4r)
        (author :full-affirmative s4q)
        (author :full-affirmative s4zs)
        (author :full-affirmative s4c)
        (author :full-affirmative s4t)
        (author :full-negative s4qq)
        (author :full-affirmative s5g)
        (author :full-affirmative s5w)
        (author :full-affirmative s5p)
        (author :full-affirmative s5k)
        (author :full-affirmative s5cq)
        (author :full-affirmative s5c2)
        (author :partial-negative s5nb)
        (author :full-affirmative s6b)
        (author :full-affirmative s6f)
        (author :full-affirmative s6r)
        (author :full-affirmative s6z)
        (author :full-affirmative s6k)
        (author :full-affirmative s7r)
        (author :full-affirmative s8q)
        (author :full-negative s8qz)
        (author :full-affirmative s8c)
        (author :full-affirmative s8fx)
        (author :full-affirmative s9r)
        (author :full-affirmative s9m)
        (author :full-affirmative s9ti)
        (author :full-affirmative s9ch)
        (author :full-affirmative s9cy)
        (author :full-affirmative s9zb)
        (author :full-affirmative s10p)
        (author :full-affirmative s10d)
        (author :full-affirmative s10g)
        (author :full-affirmative s11y)
        (author :full-affirmative s11f)
        (author :full-affirmative s11zl)
        (author :full-affirmative s11z)
        (author :full-affirmative s11tg)
        (author :full-affirmative s12m)
        (author :full-affirmative s12t)
        (author :full-affirmative s12yz)
        (author :full-affirmative s12tn)
        (author :full-affirmative s12rt)
        (author :full-negative s12qq)
        (author :full-affirmative s12cs)
        (author :full-affirmative s12pt)
        (author :full-affirmative s12bh)
        (author :full-affirmative s13h)
        (author :neutral-negative s13cw)
        (author :full-affirmative s14p)
        (author :full-affirmative s14d)
        (author :full-affirmative s14g)
        (author :full-affirmative s14tx)
        (author :full-affirmative s15l)
        (author :full-affirmative s15x)
        (author :full-affirmative s15q)
        (author :partial-negative s15bn)
        (author :full-affirmative s16t)
        (author :full-affirmative s16an)
        (author :full-affirmative s17x)
        (author :partial-negative s17jz)
        (author :partial-negative s17f)
        (author :partial-negative s17c)
        (author :full-affirmative s17bz)
        (author :full-affirmative s17bf)
        (author :full-affirmative s18j)
        (author :full-affirmative s18ar)
        (author :full-affirmative s18yq)
        (author :full-affirmative s18an)
        (author :full-affirmative s18fp)
        (author :full-affirmative s18sy))
    :coref ((s1g :same-entity s3p)
        (s1c :same-entity s3c)
        (s3c :same-entity s7c)
        (s1h :same-entity s2j)
        (s2j :same-entity s3h)
        (s2sc :same-entity s4sc)
        (s4sc :same-entity s9xx)
        (s9xx :same-entity s11xu)
        (s11xu :same-entity s12xx)
        (s12xx :same-entity s16sc)
        (s16sc :same-entity s18x)
        (s2st :same-entity s4st)
        (s4st :same-entity s8st)
        (s8st :same-entity s9xs)
        (s9xs :same-entity s12st)
        (s12st :same-entity s13st)
        (s13st :same-entity s14st)
        (s14st :same-entity s15st)
        (s15st :same-entity s16st)
        (s16st :same-entity s18st)
        (s4b :same-entity s11dp)
        (s11dp :same-entity s16b)
        (s8e :same-entity s9e)
        (s9e :same-entity s12e)
        (s10e :same-entity s14e)
        (s14e :same-entity s18e)
        (s2u :same-entity s4u)
        (s4u :same-entity s5xf)
        (s5xf :same-entity s5xt)
        (s5xt :same-entity s6xf)
        (s6xf :same-entity s8u)
        (s8u :same-entity s12u)
        (s12u :same-entity s13u)
        (s13u :same-entity s15cl)
        (s15cl :same-entity s17u)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 急骤-01
    :ARG1 (s1x3 / 气温
        :ARG1-of (s1x4 / 至-02
            :ARG2 (s1x5 / 度
                :quant 3.3
                :cause-of (s1x6 / 打破-01
                    :ARG1 (s1x7 / 纪录
                        :mod (s1x8 / 近年))
                    :aspect performance))
            :aspect state)
        :place (s1c / city
            :name (s1n2 / name
                :op1 "广州市")))
    :aspect performance
    :temporal (s1x2 / 随着
        :op1 (s1x10 / 袭击-01
            :ARG1 (s1x11 / 寒潮
                :ARG1-of (s1x12 / 带来-01
                    :ARG0 (s1x14 / 冬至
                        :temporal (s1x15 / 当日))
                    :aspect performance)
                :mod (s1x16 / 罕见))
            :ARG2 (s1p / province
                :name (s1n / name
                    :op1 "广东"))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x21 / 强制-01
        :ARG0 (s2x4 / 学校
            :quant (s2x2 / 有))
        :ARG1 s2x20
        :ARG2 (s2x8 / 穿-01
            :ARG1 (s2x9 / 校服)
            :aspect state)
        :aspect performance
        :force (s2x7 / 寒潮))
    :op2 (s2x15 / 引发-01
        :ARG1 (s2x10 / 关注-01
            :extent (s2x3 / 广泛)
            :aspect performance)
        :aspect performance)
    :condition (s2x / 面对-01
        :ARG1 (s2x20 / 学生
            :ARG0-of (s2x14 / 返校-01
                :place (s2x17 / 环境
                    :mod (s2x18 / 寒
                        :extent (s2x19 / 严)))
                :aspect performance)
            :unit (s2x12 / 次
                :ord (s2x13 / 首)))
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 迎来-01
    :ARG0 (s3h / have-li-91
        :op1 (s3c / city
            :name (s3n / name
                :op1 "广州")
            :part (s3p / province
                :name (s3n2 / name
                    :op1 "广东"))))
    :ARG1 (s3x2 / 温
        :temporal (s3x4 / 今年)
        :mod (s3x10 / 低
            :degree (s3x11 / 最)))
    :temporal (s3x5 / 随着
        :op1 (s3x6 / 带来-01
            :ARG0 (s3x7 / 积雪)
            :ARG1 (s3x8 / 寒潮
                :source (s3x9 / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 发出-01
    :ARG0 (s4x2 / 部门
        :unit (s4x3 / 地
            :quant (s4x4 / 多))
        :mod (s4x5 / 教育))
    :ARG1 (s4x6 / 提醒)
    :temporal (s4x16 / 面对-01
        :ARG1 (s4x8 / 学生
            :ARG0-of (s4x19 / 返校-01
                :mod (s4x10 / 天气
                    :mod (s4x11 / 寒冷))
                :unit (s4x17 / 次
                    :ord (s4x18 / 首))
                :aspect process))
        :aspect activity)
    :purpose (s4x7 / 要求-02
        :ARG1 (s4x21 / 学校)
        :ARG2 (s4a / and
            :op1 (s4x14 / 强迫-01
                :ARG1 s4x8
                :ARG2 (s4x15 / 穿-01
                    :ARG1 (s4x20 / 校服))
                :polarity -
                :aspect habitual)
            :op2 (s4x12 / 重视-01
                :ARG2 (s4x13 / 安全
                    :possessor s4x8)
                :aspect habitual))
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / and
        :op1 (s5x18 / 强制-01
            :ARG0 (s5x4 / 小学
                :mod (s5x5 / 部分))
            :ARG1 (s5x19 / 穿-01
                :ARG1 (s5x2 / 校服))
            :polarity -
            :aspect habitual)
        :op2 (s5x6 / 提供-01
            :ARG0 (s5x7 / 学校
                :quant (s5x21 / 有))
            :ARG1 (s5x / 服
                :mod (s5x3 / 保暖))
            :aspect process))
    :ARG2 (s5x14 / 投诉-01
        :ARG0 (s5x16 / 家长
            :mod (s5x17 / 中学生)
            :quant (s5x20 / 有))
        :ARG1 (s5x9 / 强制-01
            :ARG0 (s5x8 / 初中)
            :ARG1 (s5x10 / 穿-01
                :ARG1 (s5x11 / 外套
                    :ARG0-of (s5x12 / 保暖-01
                        :aspect state
                        :polarity -)
                    :ARG0-of (s5i2 / identity-91
                        :ARG1 (s5x22 / 校服)))
                :aspect process))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x14 / 发-01
    :ARG0 (s6x2 / 学生
        :quant (s6x8 / 有))
    :ARG1 (s6x16 / 视频)
    :purpose (s6x17 / 表示-01
        :ARG1 (s6x9 / 要求-01
            :ARG0 (s6x13 / 学校)
            :ARG1 (s6x / 着-01
                :ARG1 (s6x11 / 外套
                    :mod (s6x12 / 校服))
                :manner (s6x10 / 外)
                :aspect state)
            :cause-of (s6x18 / 酷似-01
                :ARG0 (s6x6 / 学生
                    :quant (s6x7 / 许多))
                :ARG1 (s6x4 / 人
                    :mod (s6x5 / 轮胎))
                :aspect state)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 温
        :place (s7c / city
            :name (s7n / name
                :op1 "广州"))
        :temporal (s7x3 / 冬至))
    :ARG2 (s7r / range-entity
        :op1 (s7d2 / degree-entity
            :unit "°C"
            :value 3.3)
        :op2 (s7d3 / degree-entity
            :unit "°C"
            :value 12))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 强调-01
    :ARG0 (s8x2 / 教育局
        :place (s8x3 / 市
            :name (s8n / name
                :op1 "广州")))
    :ARG1 (s8x4 / 要求-01
        :ARG1 (s8x6 / 穿-01
            :ARG0 (s8x7 / 学生)
            :ARG1 (s8x8 / 校服)
            :mod (s8x5 / 统一)
            :purpose (s8x9 / 返校-01
                :aspect process)
            :aspect state)
        :mod (s8x11 / 强制))
    :aspect performance
    :ARG0 (s8g / government-organization
        :name (s8n2 / name
            :op1 "广州市"
            :op2 "教育局")))

# ::snt 9
# sentence level graph:
(s9x / 回应-01
    :ARG0 (s9x2 / 教育局
        :place (s9c2 / city
            :name (s9n2 / name
                :op1 "广州"
                :op2 "市")))
    :ARG2 (s9x19 / 提醒-01
        :ARG0 s9x2
        :ARG1 (s9x4 / 学校)
        :ARG2 (s9a3 / and
            :op1 (s9x20 / 重视-01
                :ARG0 s9x4
                :ARG1 (s9x22 / 安全)
                :aspect habitual)
            :op2 (s9a4 / and-but
                :op1 (s9x7 / 要求-02
                    :ARG1 (s9x6 / 校服)
                    :aspect habitual
                    :manner (s9x3 / 强制)
                    :polarity -)
                :op2 (s9x8 / 促进-01
                    :ARG0 s9x2
                    :ARG1 (s9x5 / 做好-01
                        :ARG0 (s9x14 / 学生)
                        :ARG1 (s9a2 / and
                            :op1 (s9x13 / 防寒)
                            :op2 (s9x12 / 保暖))
                        :aspect habitual))))
        :mod (s9x10 / 已)
        :aspect performance)
    :condition (s9x16 / 面对-01
        :ARG1 (s9x17 / 情况
            :quant (s9x18 / 此)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 专家
        :mod (s10x3 / 教育))
    :ARG1 (s10x15 / 下跌-01
        :ARG1 (s10x5 / 气温
            :place (s10x7 / 地区
                :direction (s10x8 / 南方))
            :temporal (s10x14 / 今年))
        :ARG2 (s10x9 / 幅度
            :extent (s10x10 / 壮观))
        :aspect performance
        :cause-of (s10x4 / 感冒-01
            :ARG0 (s10x12 / 返校生
                :unit (s10x6 / 批
                    :ord (s10x17 / 首)))
            :ARG0-of (s10x13 / 易-01
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a3 / and
    :op1 (s11o / or
        :op1 (s11x20 / 强制-01
            :ARG1 (s11x / 校服)
            :aspect habitual)
        :op2 (s11x21 / 影响-01
            :ARG1 (s11x23 / 安全)
            :aspect process)
        :mode interrogative)
    :op2 (s11x24 / 指引-01
        :ARG0 (s11x6 / 部门
            :mod (s11x7 / 教育))
        :ARG1 (s11x8 / 学校)
        :ARG2 (s11a2 / and
            :op1 (s11h / have-manner-91
                :ARG1 (s11x19 / 生命-至上)
                :aspect habitual)
            :op2 (s11x15 / 着重-01
                :ARG0 (s11i2 / implicit-argument)
                :ARG2 (s11x16 / 安全
                    :mod (s11x17 / 体验-01
                        :ARG0 (s11x18 / 学生)
                        :aspect process))
                :aspect habitual))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 表示-01
        :ARG0 (s12x2 / 教育局
            :place (s12l / city
                :name (s12n / name
                    :op1 "广州")))
        :ARG1 (s12a1 / and
            :op1 (s12x3 / 提醒-01
                :ARG0 s12x2
                :ARG1 (s12x4 / 学校
                    :quant (s12x5 / 各))
                :ARG2 (s12x8 / 提醒-01
                    :ARG0 s12x2
                    :ARG1 (s12x9 / 学生
                        :ARG0-of (s12x10 / 注意-01
                            :ARG1 (s12x11 / 保暖-01
                                :aspect state)
                            :aspect activity))
                    :temporal (s12x17 / 通知-01
                        :ARG0 s12x4
                        :ARG1 (s12x7 / 返校-01
                            :ARG0 (s12i2 / implicit-argument))
                        :aspect activity)
                    :aspect habitual)
                :aspect performance)
            :op2 (s12x13 / 要求-01
                :ARG0 s12x2
                :ARG1 (s12x14 / 穿-01
                    :ARG0 s12x9
                    :ARG1 (s12x15 / 校服)
                    :aspect state)
                :manner (s12x16 / 强制)
                :polarity -
                :aspect habitual)
            :degree intensifier)
        :temporal (s12d / date-entity
            :day 22)
        :aspect performance)
    :op2 (s12x6 / 宜-01
        :ARG1 (s12x12 / 提供-01
            :ARG0 (s12i3 / implicit-argument)
            :ARG1 (s12x18 / 饮
                :mod (s12x20 / 热))
            :ARG2 (s12x19 / 学生)
            :purpose (s12x22 / 避寒-01
                :ARG0 (s12i4 / implicit-argument)
                :aspect state)
            :aspect habitual)
        :aspect state)
    :degree (s12e / equal))

# ::snt 13
# sentence level graph:
(s13x9 / 呼吁-01
    :ARG0 (s13x / 学校
        :unit (s13x10 / 所)
        :quant (s13x3 / 多)
        :place (s13c / city
            :name (s13n / name
                :op1 "宁波")))
    :ARG1 (s13x4 / 可以-01
        :ARG0 (s13x6 / 必-01
            :ARG1 (s13x7 / 穿-01
                :ARG0 (s13x13 / 学生)
                :ARG1 (s13x11 / 校服)
                :aspect habitual
                :temporal (s13x8 / 上下课
                    :aspect habitual))
            :polarity -)
        :temporal (s13x5 / 近期))
    :mod (s13x20 / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14x / 指出-01
    :ARG0 (s14x2 / 专家)
    :ARG1 (s14x16 / 异常-01
        :ARG1 (s14x4 / 速度
            :mod (s14x5 / 降温-01
                :ARG0 (s14x7 / 地区
                    :mod (s14x8 / 南方))
                :aspect performance))
        :aspect state
        :cause-of (s14x17 / 容易-01
            :ARG0 (s14x9 / 学生
                :unit (s14x11 / 批
                    :ord (s14x12 / 第一))
                :ARG1-of (s14x13 / 体验-01
                    :ARG1 (s14x14 / 寒冬)))
            :ARG1 (s14x10 / 感冒-01
                :aspect state)
            :aspect habitual)
        :temporal (s14x3 / 年
            :quant (s14x6 / 今))))

# ::snt 15
# sentence level graph:
(s15c / or-91
    :op1 (s15x / 习惯-01
        :ARG0 (s15x2 / 中学
            :quant (s15x13 / 部分))
        :ARG1 (s15x4 / 强制-01
            :ARG1 (s15i2 / implicit-predicate
                :ARG1 (s15x3 / 校服))
            :aspect habitual)
        :temporal (s15x6 / 过去)
        :aspect habitual)
    :op2 (s15x7 / 令-01
        :ARG0 s15x2
        :ARG1 (s15x5 / 学生)
        :ARG2 (s15x8 / 保暖-01
            :place (s15x11 / 天气
                :mod (s15x12 / 寒
                    :extent (s15x9 / 严)))
            :polarity -
            :aspect performance)
        :aspect habitual))

# ::snt 16
# sentence level graph:
(s16x / 提醒-01
    :ARG0 (s16x2 / 部门
        :mod (s16x3 / 教育))
    :ARG1 (s16x12 / 安排-01
        :ARG0 (s16x5 / 学校)
        :mod (s16h / have-manner-91
            :op1 (s16i2 / identity-91
                :ARG1 (s16x9 / 安全-01
                    :ARG0-of (s16x13 / 学生)
                    :aspect state)
                :ARG2 (s16x14 / 任务
                    :extent (s16x15 / 首要))
                :aspect state)
            :aspect habitual)
        :aspect activity)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 下达-01
    :ARG0 (s17x2 / 教育局
        :place (s17l / 泉州))
    :ARG1 (s17x3 / 通知
        :content (s17x4 / 禁止-01
            :ARG1 (s17x5 / 强迫-01
                :ARG0 (s17x6 / 校方)
                :ARG1 (s17x7 / 学生
                    :ARG0-of (s17x8 / 穿-01
                        :ARG1 (s17x9 / 校服)
                        :aspect state))
                :aspect performance)
            :aspect performance))
    :mod (s17x10 / 也)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 建议-01
    :ARG0 (s18x2 / 专家)
    :ARG1 (s18a / and
        :op1 (s18x3 / 延后-01
            :ARG0 (s18x7 / 学校)
            :ARG1 (s18x4 / 日期
                :mod (s18x5 / 返校))
            :manner (s18x6 / 适度)
            :aspect performance)
        :op2 (s18x8 / 安排-01
            :ARG0 s18x7
            :ARG1 (s18x9 / 返校
                :mod (s18x10 / 分批))
            :aspect performance))
    :purpose (s18x11 / 适应-01
        :ARG0 (s18x12 / 学生)
        :beneficiary s18x12
        :aspect habitual)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1x :before s1x10)
        (document-creation-time :before s1x)
        (s1x :overlap s1x6)
        (s2x21 :after s2x15)
        (s2x :depends-on s2x14)
        (s2x15 :depends-on s2x10)
        (s1x :depends-on s3x)
        (s3x :overlap s3x6)
        (document-creation-time :before s4x)
        (s4x :after s4x19)
        (s4x :overlap s4x16)
        (s4x7 :after s4x14)
        (s4x7 :after s4x12)
        (s4x14 :after s4x15)
        (s2a :depends-on s5b)
        (s5b :depends-on s5x18)
        (s5x18 :depends-on s5x19)
        (s5b :depends-on s5x6)
        (s5x6 :overlap s5x8)
        (s5x14 :before s5x9)
        (s5x9 :depends-on s5x10)
        (s5x10 :contained s5x12)
        (s2a :depends-on s6x14)
        (s6x14 :depends-on s6x17)
        (s6x14 :before s6x9)
        (s6x9 :depends-on s6x)
        (s6x :depends-on s6x18)
        (s2a :after s8x)
        (s8x :depends-on s8x4)
        (s8x4 :depends-on s8x6)
        (s2a :after s9x)
        (document-creation-time :before s9x)
        (s9x19 :depends-on s9x20)
        (s9x20 :overlap s9a4)
        (s9a4 :depends-on s9x7)
        (s9a4 :depends-on s9x8)
        (s1x :after s10x)
        (s10x :before s10x15)
        (s10x15 :after s10x4)
        (s10x4 :depends-on s10x13)
        (document-creation-time :before s12a)
        (s12x :depends-on s12x13)
        (s12x8 :overlap s12x17)
        (s12x :depends-on s12x3)
        (s12x3 :after s12x8)
        (s12x8 :depends-on s12x10)
        (s12x10 :depends-on s12x11)
        (s12x3 :after s12x17)
        (s12x17 :after s12x7)
        (s12a :overlap s13x9)
        (s13x9 :depends-on s13x4)
        (s13x4 :depends-on s13x6)
        (s13x6 :depends-on s13x7)
        (document-creation-time :before s14x)
        (s14x :overlap s14x16)
        (s14x16 :before s14x5)
        (s14x16 :after s14x17)
        (s14x17 :depends-on s14x10)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x7)
        (s15x7 :depends-on s15x8)
        (document-creation-time :before s16x)
        (s16x :after s16x12)
        (s16x12 :depends-on s16h)
        (document-creation-time :before s17x)
        (s17x :depends-on s17x4)
        (s17x4 :depends-on s17x5)
        (s17x5 :depends-on s17x8)
        (s16x :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :depends-on s18x3)
        (s18x :depends-on s18x8)
        (s18x :after s18x11))
    :modal ((author :full-affirmative s1x6)
        (author :full-affirmative s1x4)
        (root :modal author)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x10)
        (author :full-affirmative s2x15)
        (root :modal author)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x14)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x19)
        (author :full-affirmative s4x16)
        (author :full-negative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x7)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x21)
        (author :full-negative s5x18)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (author :full-affirmative s5x12)
        (author :full-affirmative s5x10)
        (author :full-affirmative s5x14)
        (author :full-negative s5x18)
        (root :modal author)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x14)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x18)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x17)
        (author :full-affirmative s6x9)
        (root :modal author)
        (author :full-affirmative s7i2)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x6)
        (author :full-negative s8x4)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s9x19)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s9x20)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x5)
        (author :full-affirmative s9x20)
        (root :modal author)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x20)
        (author :full-affirmative s11x21)
        (author :full-affirmative s11h)
        (author :full-affirmative s11x17)
        (author :full-affirmative s11x15)
        (author :full-affirmative s11x24)
        (author :full-affirmative s11x24)
        (root :modal author)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x17)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x14)
        (author :full-negative s12x13)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x22)
        (author :full-affirmative s12x12)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x6)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (author :full-negative s13x6)
        (root :modal author)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x5)
        (author :full-negative s13x8)
        (author :full-affirmative s13x4)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x4)
        (author :full-affirmative s14x17)
        (root :modal author)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x16)
        (author :full-affirmative s14x10)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x10)
        (root :modal author)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x7)
        (root :modal author)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16i2)
        (author :full-affirmative s16h)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x8)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x))
    :coref ((s1x :same-entity s3x8)
        (s6x6 :subset-of s6x2)
        (s11x8 :same-entity s11i2)
        (s12x9 :same-entity s12x19)))

### Differences between run 1 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 ... (4 more)
  you have, the gold does not: 打破-01 :ARG0 至-00; 至-00; 至-00 :ARG1 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市"; 至-00 :ARG2 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 至-00 :manner 急骤; 急骤; 至-00 :aspect performance; 纪录 :temporal 近年 ... (4 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 面对-01; 面对-01 :ARG1 学生 ... (9 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 返校-01 :mod 首次; 首次; 环境 :mod 严寒; 严寒; 穿-01 :ARG0 学生; 穿-01 :temporal 寒潮; 穿-01 :aspect process; 引发-01 :ARG1 关注; 关注; 关注 :mod 广泛; 引发-01 :cause 面对-00; 面对-00; 面对-00 :ARG1 学生 ... (1 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低; 低 :degree 最; 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 and; and; and :op1 province; and :op2 city; and :op3 地; 地; 地 :mod 等; 等; 温 :mod 最低; 最低; 迎来-01 :temporal 带来-01; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 发出-01; 发出-01 :ARG0 部门; 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :ARG1 提醒; 发出-01 :temporal 面对-01; 面对-01; 面对-01 :ARG1 学生; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首 ... (14 more)
  you have, the gold does not: and :cause 面对-00; 面对-00; 面对-00 :ARG1 学生; 返校-01 :mod 首次; 首次; 返校-01 :place 天气; 返校-01 :aspect performance; 面对-00 :aspect state; and :op1 发-01; 发-01; 发-01 :ARG0 部门; 部门 :mod 多地; 多地; 发-01 :ARG1 提醒 ... (15 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 强制-01 :ARG0 小学; 小学 :mod 部分; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :mod 中学生 ... (12 more)
  you have, the gold does not: 强制-01 :ARG0 school; school; school :mod 小学; school :mod 部分; 强制-01 :ARG1 校服; 强制-01 :ARG2 穿-01; 穿-01 :manner 外; 外; 强制-01 :aspect state; 提供-01 :ARG0 school; school; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect performance ... (17 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 酷似-01; 酷似-01 :ARG0 学生; 学生 :quant 许多; 酷似-01 :ARG1 人; 酷似-01 :aspect state ... (2 more)
  you have, the gold does not: and; and :op1 表示-01; 表示-01 :ARG0 学生; 要求-01 :ARG2 穿-01; 穿-01; 穿-01 :ARG1 外套; 穿-01 :manner 外; 穿-01 :aspect process; 要求-01 :aspect performance; 表示-01 :aspect performance; and :op2 酷似-00; 酷似-00; 酷似-00 :ARG0 学生; 学生 :mod 许多 ... (2 more)
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温 :place city; 温 :temporal 冬至; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12 ... (1 more)
  you have, the gold does not: 至-00; 至-00 :ARG1 温; 温 :possessor city; 至-00 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C ... (3 more)
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制 ... (3 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :polarity -; 强制-01 :ARG0 government-organization; 强制-01 :ARG1 学生; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 强制-01 :ARG2 穿-01; 校服 :mod 统一; 穿-01 :aspect process; 强制-01 :aspect process
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG2 and; and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but; and-but :op1 要求-02; 要求-02 ... (19 more)
  you have, the gold does not: 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :cause 面对-00; 面对-00; 面对-00 :ARG1 情况; 情况 :mod 此; 面对-00 :aspect state; 回应-01 :ARG1 and-but; and-but :op1 s9and; s9and; s9and :op1 提醒-01; 提醒-01 :ARG0 government-organization ... (24 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01 ... (2 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 下跌-01; 气温 :possessor 地区; 地区 :mod 南方; 地区 :temporal 今年; 下跌-01 :extent 幅度; 壮观-00 :ARG1 幅度; 壮观-00; and :op2 感冒-01; 返校生 :mod 首批; 首批; 感冒-01 :aspect habitual
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; and :op2 指引-01; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上 ... (7 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :aspect state; 影响-01 :aspect performance; multi-sentence :snt2 and; and :op1 指引-01; 指引-01 :ARG2 至上-00; 至上-00; 至上-00 :ARG1 生命; 生命; 至上-00 :aspect state; 着重-01 :ARG0 部门; 着重-01 :ARG1 体验-01 ... (3 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; 提醒-01 :ARG0 教育局; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG1 学生; 保暖-01 :aspect state ... (35 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; 提醒-01 :ARG0 government-organization; 学校 :mod 各; 提醒-01 :temporal 时; 时; 时 :op1 通知-01; 返校-01 :ARG0 学生; 提醒-01 :ARG2 注意-01; 保暖-01 :ARG0 学生; 保暖-01 :aspect activity; and :op2 强制-01 ... (17 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01 :ARG0 学校; 学校; 学校 :unit 所; 所; 学校 :quant 多; 学校 :place city; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课 ... (3 more)
  you have, the gold does not: 呼吁-01 :ARG0 school; school; school :mod 多; school :mod city; 呼吁-01 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :temporal 近期; 穿-01 :other-role 上下课-00; 上下课-00; 上下课-00 :ARG0 学生; 穿-01 :aspect process
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 速度 :mod 降温-01; 降温-01 :ARG0 地区; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01 ... (5 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-00; 异常-00; 异常-00 :ARG1 速度; 降温-01 :ARG1 速度; 降温-01 :ARG1 地区; 地区 :temporal 今年; 今年; 异常-00 :aspect state; and :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :mod 批; 批 :ord ordinal-entity ... (5 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 习惯-01 :ARG0 中学; 中学 :quant 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 天气 :mod 寒; 寒; 寒 :extent 严; 严 ... (3 more)
  you have, the gold does not: 令-01 :ARG0 习惯-01; 习惯-01 :ARG0 school; school; school :mod 中学; school :mod 部分; 强制-01 :ARG0 school; 强制-01 :ARG1 校服; 习惯-01 :aspect state; 保暖-01 :ARG0 学生; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; 令-01 :aspect performance
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :manner 安排-01; 安排-01 :aspect performance; 提醒-01 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; and :op2 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01; 穿-01 :aspect process; 强迫-01 :aspect process; and :op3 保障-01 ... (22 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :ARG0 and; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :mod 分批; 返校-01 :ARG0 学生; 有利于-01 :ARG1 适应-01; 学生; 适应-01 :aspect state; 有利于-01 :mod 均; 均; 有利于-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (document-creation-time :before 发出-01(s4)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 面对-01(s4)); (author :full-affirmative 要求-02(s4)); (author :full-affirmative 发出-01(s4)); (author :full-affirmative 学校(s4)) ... (104 more)
  you have, the gold does not: (document-creation-time :before 打破-01(s1)); (带来-01(s1) :after 打破-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (至-00(s1) :overlap 打破-01(s1)); (冬至(s1) :overlap 带来-01(s1)); (打破-01(s1) :before 近年(s1)); (author :full-affirmative 至-00(s1)); (document-creation-time :before 引发-01(s2)); (强制-01(s2) :overlap 引发-01(s2)); (穿-01(s2) :overlap 强制-01(s2)); (面对-00(s2) :overlap 引发-01(s2)); (返校-01(s2) :overlap 强制-01(s2)); (author :full-affirmative 面对-00(s2)); (document-creation-time :before 迎来-01(s3)); (带来-01(s3) :overlap 迎来-01(s3)); (今年(s3) :overlap 迎来-01(s3)); (document-creation-time :before 发-01(s4)); (要求-01(s4) :overlap 发-01(s4)); (重视-01(s4) :overlap 发-01(s4)); (面对-00(s4) :overlap 发-01(s4)); (返校-01(s4) :overlap 面对-00(s4)); (强迫-01(s4) :overlap 要求-01(s4)); (穿-01(s4) :overlap 强迫-01(s4)); (author :full-affirmative 发-01(s4)); (author :full-affirmative 要求-01(s4)); (author :full-affirmative 穿-01(s4)); (author :full-affirmative 面对-00(s4)); (学校(s2) :same-entity 学校(s4)) ... (127 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着; 随着 :op1 袭击-01 ... (3 more)
  you have, the gold does not: 打破-01 :ARG0 至-01; 至-01; 至-01 :ARG0 气温; 气温 :possessor city; name :op1 "广州"; name :op2 "市"; 至-01 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 至-01 :manner 急骤; 急骤; 至-01 :aspect performance; 打破-01 :cause 带来-01 ... (3 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 学校 :quant 有; 有; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒 ... (7 more)
  you have, the gold does not: 引发-01 :cause 面对-01; 返校-01 :mod 首次; 首次; 环境 :mod 严寒; 严寒; 面对-01 :aspect performance; 引发-01 :ARG0 强制-01; 穿-01 :ARG0 学生; 穿-01 :temporal 下; 下; 下 :op1 寒潮; 穿-01 :aspect performance; 引发-01 :ARG1 关注; 关注 ... (1 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低; 低 :degree 最; 最; 迎来-01 :temporal 随着; 随着; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 and; and; and :op1 province; and :op2 city; and :mod 等; 等; 温 :mod 最低; 最低; 迎来-01 :cause 带来-01; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地 :quant 多; 发出-01 :ARG1 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02; 要求-02 :ARG1 学校 ... (7 more)
  you have, the gold does not: 发出-01 :cause 面对-01; 返校-01 :mod 首次; 首次; 返校-01 :place 天气; 返校-01 :aspect performance; 面对-01 :aspect performance; 部门 :place 地; 地 :mod 多; 发出-01 :ARG1 and; and :op1 提醒; and :op2 要求-01; 要求-01; 要求-01 :ARG0 部门; 要求-01 :ARG1 学校 ... (10 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :quant 有; 有; 投诉-01 :ARG1 强制-01 ... (8 more)
  you have, the gold does not: 强制-01 :ARG2 穿-01; 穿-01 :mod 外; 外; 穿-01 :aspect activity; 强制-01 :aspect state; 提供-01 :ARG0 校; 校; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect performance; 投诉-01 :mod 也; 也; 投诉-01 :ARG1 and; and ... (10 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 学生 :quant 有; 有; 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01 :ARG1 着-01; 着-01; 着-01 :ARG1 外套; 着-01 :manner 外; 着-01 :aspect state; 酷似-01 :cause 要求-01; 学生 :quant 许多; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-01; 要求-01 :ARG2 着-00; 着-00; 着-00 :ARG1 外套; 着-00 :mod 外; 着-00 :aspect process; 要求-01 :aspect performance; and :op2 酷似-01; 学生 :mod 许多; 表示-01 :aspect performance
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 温; 温 :place city; identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12; identity-91 :aspect state
  you have, the gold does not: 至-01; 至-01 :ARG0 温; 温 :mod city; 至-01 :ARG1 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C; 至-01 :ARG2 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; 至-01 :aspect state
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 强调-01 :ARG0 教育局; 教育局; 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :purpose 返校-01; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强制 ... (3 more)
  you have, the gold does not: name :op2 "市"; name :op3 "教育局"; 强调-01 :ARG1 强制-01; 强制-01; 强制-01 :polarity -; 强制-01 :ARG0 government-organization; 强制-01 :ARG1 学生; 强制-01 :ARG2 穿-01; 穿-01 :manner 统一; 穿-01 :temporal 返校-01; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 穿-01 :aspect performance; 强制-01 :aspect process
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; 回应-01 :ARG2 提醒-01; 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG1 学校; 提醒-01 :ARG2 and; and; and :op1 重视-01; 重视-01 :aspect habitual; and :op2 and-but ... (18 more)
  you have, the gold does not: 回应-01 :cause 面对-01; 情况 :mod 此; 面对-01 :aspect performance; 回应-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op3 "教育局"; 回应-01 :ARG1 and-but; and-but :op1 提醒; 提醒; 提醒 :ARG0 government-organization; 提醒 :ARG1 学校; 提醒 :ARG2 重视-01; 重视-01 :aspect performance ... (7 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 下跌-01 :ARG1 气温; 地区 :direction 南方; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 感冒-01 :cause 下跌-01; 返校生 :unit 批; 批; 批 :ord 首; 首; 易-01 :ARG0 感冒-01; 易-01; 易-01 :aspect state
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 下跌-01; 下跌-01 :ARG0 气温; 地区 :mod 南方; 下跌-01 :ARG1 幅度; 幅度 :mod 壮观; and :op2 感冒-01; 返校生 :mod 首批; 首批; 感冒-01 :mod 易; 易
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; 影响-01 :aspect process; or :mode interrogative; and :op2 指引-01; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上 ... (7 more)
  you have, the gold does not: multi-sentence; multi-sentence :snt1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :aspect performance; 影响-01 :mod 或; 或; 影响-01 :aspect performance; multi-sentence :snt2 and; and :op1 指引-01; 指引-01 :ARG2 至上; 至上; 至上 :mod 生命; 生命; 着重-01 :ARG0 部门 ... (4 more)
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG0 教育局; 教育局; 教育局 :place city; city; city :name name; and; and :op1 提醒-01; 提醒-01; 提醒-01 :ARG0 教育局; 提醒-01 :ARG1 学校; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 ... (44 more)
  you have, the gold does not: 表示-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op2 "教育局"; and :op1 提醒; 提醒; 提醒 :ARG0 government-organization; 提醒 :ARG1 学校; 学校 :mod 各; 提醒 :ARG2 注意-01; 注意-01 :ARG1 保暖; 保暖; 注意-01 :aspect performance; 提醒 :temporal 通知 ... (28 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01; 呼吁-01 :ARG0 学校; 学校 :unit 所; 所; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity - ... (3 more)
  you have, the gold does not: 呼吁-02; 呼吁-02 :ARG0 学校; 呼吁-02 :mod 同样; 呼吁-02 :ARG1 穿-01; 穿-01 :polarity -; 穿-01 :temporal 近期; 穿-01 :temporal 上下课-00; 上下课-00; 穿-01 :aspect performance; 呼吁-02 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG1 速度; 速度 :mod 降温-01; 降温-01 :ARG0 地区; 异常-01 :aspect state; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 学生 :unit 批; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01 ... (5 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 降温-01; 降温-01 :manner 速度; 速度 :mod 异常; 异常; 降温-01 :temporal 今年; 今年; 降温-01 :place 地区; and :op2 感冒-01; 感冒-01 :ARG0 学生; 学生 :ord None; None; None :value 1 ... (6 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 中学 :quant 部分; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 强制-01 :aspect habitual; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01 :ARG0 中学; 天气 :mod 寒; 寒; 寒 :extent 严; 严 ... (3 more)
  you have, the gold does not: 令-01 :ARG0 习惯-01; 中学 :mod 部分; 强制-01 :ARG1 校服; 习惯-01 :aspect state; 保暖-01 :ARG1 学生; 保暖-01 :mod 难; 难; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; 令-01 :mod 而; 而; 令-01 :aspect performance
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :ARG1 安排-01; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; 任务 :extent 首要; have-manner-91 :aspect habitual; 安排-01 :aspect activity; 提醒-01 :aspect performance
  you have, the gold does not: 提醒; 提醒 :ARG0 部门; 提醒 :ARG1 学校; 提醒 :ARG2 identity-91; identity-91 :ARG1 安全; 安全; 安全 :possessor 学生; 任务 :mod 首要; identity-91 :temporal 安排-01; 安排-01 :aspect performance; 提醒 :aspect performance
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 下达-01 :ARG0 教育局; 教育局; 教育局 :place 泉州; 泉州; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance
  you have, the gold does not: and; and :op1 下达-01; 下达-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "泉州"; name :op2 "教育局"; 通知 :topic 禁止-01; 禁止-01 :ARG0 government-organization; 强迫-01 :ARG2 穿-01; 穿-01 :aspect performance; 强迫-01 :aspect process; and :op2 保障-01 ... (21 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :ARG0 or; or; or :op1 延后-01; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :manner 分批; 返校-01 :aspect performance; 有利于-01 :mod 均; 均; 有利于-01 :ARG1 学生; 有利于-01 :ARG2 适应-01 ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (发出-01(s4) :overlap 面对-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-affirmative 要求-02(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)) ... (104 more)
  you have, the gold does not: (document-creation-time :before 打破-01(s1)); (带来-01(s1) :after 打破-01(s1)); (author :full-affirmative 至-01(s1)); (document-creation-time :before 引发-01(s2)); (寒潮(s1) :same-entity 寒潮(s2)); (document-creation-time :before 迎来-01(s3)); (带来-01(s3) :after 迎来-01(s3)); (province(s1) :same-entity province(s3)); (city(s1) :same-entity city(s3)); (寒潮(s2) :same-entity 寒潮(s3)); (发出-01(s4) :after 面对-01(s4)); (author :full-affirmative 要求-01(s4)); (author :full-affirmative 穿-01(s4)); (author :full-affirmative 提醒(s4)); (学校(s2) :same-entity 学校(s4)); (学生(s2) :same-entity 学生(s4)); (校服(s2) :same-entity 校服(s4)); (document-creation-time :before 投诉-01(s5)); (author :full-affirmative 强制-01(s5)); (author :full-affirmative 强制-01(s5)); (author :full-affirmative 穿-01(s5)); (author :partial-negative 保暖-01(s5)); (校服(s4) :same-entity 校服(s5)); (校服(s5) :same-entity 校服(s5)); (document-creation-time :before 表示-01(s6)); (author :full-affirmative 着-00(s6)); (校服(s5) :same-entity 校服(s6)); (document-creation-time :before 至-01(s7)) ... (57 more)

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
