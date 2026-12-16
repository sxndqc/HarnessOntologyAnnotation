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

- HARD FORMAT RULES. Breaking any of them loses whole sentences. In the last document, run 1 broke them again in almost every sentence. That cost more than all its content errors put together. Run 2 kept them and scored far better.
  - Write ONE graph per `# ::snt N` line. No `#` comments, `...` or `?` inside graphs. Write no prose before the first graph.
  - The first line of every graph is `(sN? / concept`. Write `(s2h / have-cause-91`, `(s3a / and`. Never write `(and` or `(have-reason-91`.
  - EVERY `(` is followed by `variable / concept`. All of these became broken `None` nodes in the last runs: `(间)`, `(该)`, `(收费)`, `(and :op1 …)`, `(identity-91 :ARG2 …)`, `(电视 :mod (有线))`, `(属-02 …)`, `(country :name …)`, `(rate-entity-91 …)`, `(date-entity :time (h19m30))`, `(每天)`. Write `:unit (s1u / 间)`, `:medium (s3o / or :op1 (s3d / 电视 :mod (s3y / 有线)))`. Before you finish each graph, check every `(`.
  - Never write a bare word as a value: `:mod 贞孝`, `:season 秋季` and `:degree intensifier` are wrong. Only Arabic numbers, `-`, `+` and quoted strings may be bare.
  - A variable is `s` + sentence number + lowercase letters + optional digits. Never use a concept name as a variable (`s3identity-91` is wrong). Define each variable once and only in its own sentence. A repeated mention inside one sentence reuses the same variable.
  - Balance the parentheses. No spaces inside a concept. No `:modal-strength` inside a graph. Clock times go in a node: `(s7t / h19m30)`.
  - Use only the relations of the specification, plus `:end-state`, which gold uses (see below). Never write `:poss`, `:location`, `:domain`, `:range`, `:distance`, `:consecutive`, `:conj`, or `:time` outside a date-entity.
- Discourse rolesets (have-cause-91, have-reason-91, but-91, have-condition-91, …), `and`, `or` and `consecutive` get NO `:aspect`.
- Tokens: each space-separated token is ONE concept, and modifiers hang off their head with `:mod`.
  - Never split a fused token: 这场, 这次, 每一辆, 头两次, 定义户, 另一条, 数码制式 and 子公司 stay whole. 遇袭-00, 事发-01, 停驶-01, 失联-01, 送院-00, 写道-01, 移除-01, 购自-01, 购入-01, 自制-01, 迁至-01, 改为-01 and 回放-00 stay whole.
  - Gold writes `-01` on most compounds and `-00` on some (染疫-00, 送院-00, 遇袭-00, 葬-00, 告吹-00, 回放-00).
  - Idioms count as one predicate: 不 战而降 → 不战而降-01; 不治 身亡 → 不治身亡-01.
  - Recorded splits: 获批 → 批-01 (no ARG1 needed); 批予 → (批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient)); 售予 → 售-01; 设于 → 设-01 with :ARG3 the place; 于 X 设有 Y → (设-01 :ARG1 Y :ARG3 X); 水浸 → (浸-01 :ARG2 水); 不同 → 不同-01.
  - 启播 → (启-01 :ARG0 station :ARG1 (播-01 :aspect habitual)).
  - Recorded glues: 每 小时 → :frequency (每小时); 副 司长 → (副司长).
- Keep words in Chinese, exactly as written. Use no English concepts except the NE types and abstract concepts of the specification. Quantity units are Chinese words.
  - Pronouns stay as the word (之 → thing), with :refer-person and :refer-number.
- Light verbs: 进行 + event noun → the noun is the predicate and 进行 is dropped. 进行 改组 → (改组-01 :ARG0 X); 再度 进行 改革 → (改革-01 :ARG1 X :mod (再度)). 有 + verb (有 自制 节目) → the verb (自制-01). Never use 有-03.
- Keep the verb of every clause. 收入 来自 X → (来自-01 :ARG0 (收入) :ARG1 X). Do not reduce it to (收入 :source X).
- Change of state:
  - A 从 X 转型 为 Y → (转型-01 :ARG0 A :source X :end-state Y).
  - 改组 为 Y → (改组-01 :ARG1 thing :end-state Y).
  - 将 X 从 A 改为 B → (改为-01 :ARG1 X :ARG2 B :source A).
  - 对象 由 A 转移 为 B → (转移-01 :ARG1 对象 :ARG2 A :ARG3 B).
  - 改为 播放 X → (改为-01 :ARG2 (播放-01 …)).
- Numbers:
  - Arabic digits are numbers: `:quant 173`. 半小时 → `:quant 0.5 :unit (小时)`.
  - Money: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)); 380 万元 → :quant 3800000. An earlier document had `:quant "1760万"`, so use that form only for non-money counts.
  - Numbers written in Chinese characters stay as word nodes: 两天 → `:quant (s12q / 两)`. Classifier counts on nouns are digits: 两条 频道 → (频道 :quant 2 :unit (条)).
  - Approximators stay as words: 约 100 → `:quant (约 :op1 100)`.
  - 大部分 X, 一些 X → (X :mod (大部分)). 小 部分 X → (X :quant (部分 :mod (小))).
  - Put `:quant` and `:unit` directly on the noun: 一间 电视台 → (电视台 :quant 1 :unit (间)).
- Ordinals: 第二 辆 车 → (车 :ord (ordinal-entity :value 2 :unit (辆))). 1 台 (channel 1) → (台 :ord (ordinal-entity :value 1)).
- Possession and parts:
  - X 的 Y, with X the owner → (Y :possessor X), as gold wrote throughout zh-t0003: 资产, 节目, 牌照, 频道, 系统, 市场 and 地位. An earlier document had (Y :possessor-of X) in a few places, so do not use that as the default.
  - 城市 电视 的 历史 → (历史 :mod company).
  - Part and whole: nest the locations as a chain. 卑诗省 大 温哥华 地区 的 列治文 → (city 列治文 :part-of (local-region 大温哥华地区 :part-of (province 卑诗省))). Put each part-of on the next level up, not all on the city.
  - X 子公司 → (公司 :mod (子) :part X).
  - 该台 的 最大 股东 → (股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod 该))).
  - A country's army: 以军 → (军队 :possessor (country "以色列")).
- Office holders and relations: gold writes have-org-role-91 and have-rel-role-91, with ARG1 the holder, ARG2 the org or the other person and ARG3 the role. 章建国 （ 即 章小蕙 之父 ） → (person :ARG1-of (have-rel-role-91 :ARG2 (person 章小蕙) :ARG3 (父))).
- Modality (document level only): the conceiver is `author`. Write `(author :full-affirmative e)` for EVERY event, including events inside relative clauses.
  - Negated events (不, 没, 未, 未能, 并未, 无法, 非) get `:polarity -` and `(author :full-negative e)`.
  - 无意 X → no polarity on X: 无意-01 is itself the predicate (ARG0 the subject).
  - 可, 可能, 可以, 能够 and 似乎 → `(author :neutral-affirmative e)`.
  - 难以 X → `(author :partial-negative X)`, with no :polarity.
  - 应, 要, 会, 只能, 必须, 已, 仍 and 才能 stay as `:mod` words, or are dropped.
  - Modal and temporal triples always name an EVENT variable.
- Temporal group. Gold chains the events of a sentence. Do NOT link every event to document-creation-time.
  - Link only the sentence's main event, or its date, to the document: `(document-creation-time :before s9d)`. Link a date to its event with `(s9d :overlap s9x)`.
  - Link every other event of the sentence to the main event or to a neighbour: `(s1i :overlap s1b)`, `(s1b :overlap s1x)`, `(s9x4 :before s9x10)` for an earlier relative-clause event. For X 后 Y write `(X :after Y)`.
  - Past events: :before. Present states: :overlap. Generic statements: `(present-reference :overlap e)`. Never write `root :depends-on`.
  - 同年, 当年 or 同时 referring to a date already in the sentence → reuse that date variable: `:temporal s6d`.
- Coreference. In zh-t0003 gold linked every mention of the central organizations (该台, 城市 电视, 世界 电视, CRTC, 当局, 新 时代 集团), sentence after sentence.
  - Link each mention to the PREVIOUS mention, as a chain: (s1c :same-entity s2t), (s2t :same-entity s3t) …. Do not link every mention to the first one.
  - Also link anaphors (该台, 该国, 当地, 其, 之), the same event named again (申请 … 申请 获批 → :same-event), and members of a set (:subset-of).
  - Never link different entities, never link `name` nodes, never link a node to itself.
- Predicates: look up Chinese predicates before writing a sense. Recorded senses:
  - 贴出-01, 捐出-01, 刻有-01, 批准-01, 有限-01, 困难-01, 运-02, 离-02, 作为-02, 设-01, 讲-01, 无意-01, 有利于-01, 称-02, 表示-01, 指出-01, 宣布-01, 称为-01, 估计-01, 承认-01, 来自-01, 居-02, 用于-01, 事发-01, 追溯-02, 处于-01, 限制-02, 落地-01, 加入-02, 发展-05, 属-02 (aspect state), 收费-01.
  - 限于: X 限于 Y → (限于-01 :ARG0 X :ARG1 Y). 广播 范围 限于 卑诗省 → (限于-01 :ARG0 (广播-01 :ARG0 station) :ARG1 province). 限于 X 以内 广播 → (限于-02 :ARG0 station :ARG1 (以内 :op1 X) :ARG2 (广播-01)).
  - 满足 条款 → (满足-01 :ARG2 条款). 告吹 → (告吹-00 :ARG0 计划). 包括-01: ARG0 the whole, ARG1 the parts.
  - 需要 + verb → (需要-01 :ARG1 verb). 发生-01: the event is ARG1. 视 X 为 Y → 视-01 (ARG1 X, ARG2 Y).
  - 允许-01: ARG1 the one allowed, ARG2 the action (aspect process).
  - 要求-01: ARG0 the asker, ARG1 the askee or the thing asked, ARG2 the action.
- Event nouns:
  - 援助-01, 救援-01, 行动-01, 裁决-01, 解放-01, 倡议-01, 政变-01, 袭击-01, 进攻-01, 服务-01 and 安排-01 get `-01`.
  - These stay bare: 授权, 申请, 提醒, 通知, 关注, 争议, 计划 (as a noun), 限制 (as a noun).
  - 收费 X → (X :mod (收费-01 :aspect state)). 起步 阶段 → (阶段 :temporal-of (起步-01)). 本地 制作 → (制作-01 :place (本地)).
- Property predication: an adjective is itself the event, never have-mod-91. Degree words go on `:degree` as word nodes. 最X → (have-degree-91 :ARG1 thing :ARG2 (X) :ARG3 (最)).
- Possession and existence:
  - 有 / 拥有 / 具有 meaning "has" → have-91 (ARG1 the possessor, ARG2 the thing).
  - Existence → exist-91 (ARG1 the place, ARG2 the thing).
  - 缅甸 有 N 人 需要 援助 → drop 有.
  - 没有 新 产品 发布 → (发布-01 :polarity -).
- Subsets and lists: 其中 / 中 → include-91 (ARG1 the subset, ARG2 the whole).
  - 以 X、Y 和 Z 等 语言 → (语言 :ARG2-of (include-91 :ARG1 (and :op1 X :op2 Y :op3 Z :op4 (等)))). An earlier document had X、Y 等 Z → (Z :example (and …)).
- Distributive coordination: 韩语 及 越南语 节目 时段 → (and :op1 (时段 :mod 节目 :medium 韩语) :op2 (时段 :mod 节目 :medium 越南语)). Alternatives (可 以 A、B 和 C 接收) → `or`.
- Relative-like trailing clauses: a clause that describes the object attaches to the object, not to a new `and` op.
  - 播放 三套 电视剧 ， 主要 购自 X → (电视剧 :ARG1-of (购自-01 :ARG2 X :mod 主要)).
  - 申请 创办 频道 ， 主要 播放 X → (频道 :ARG0-of (播放-01 :ARG1 X)).
  - 设有 两条 频道 ， 分别 是 A 和 B → (频道 :ARG1-of (identity-91 :ARG2 (and A B))).
- Coordinated subjects: X 联同 Y 宣布 … → (宣布-01 :ARG0 (and :op1 X :op2 Y)). Two clauses announced → `:ARG1 (and …)`. 斥资 X 收购 Y → (斥资-01 :ARG1 (收购-01) :ARG2 money).
- Sources: 根据 X → (main :ARG1-of (have-source-91 :ARG2 X)). 据 X 显示 → (显示-01 :ARG0 X).
- Instruments and media:
  - 以 X 语言 广播 → :medium language.
  - 以 单一 讯号 覆盖 → :medium. 在 X 系统 播放 → :medium 系统.
  - 以 X 技术 引入 → :instrument. 以 N 元 收购 → :instrument money.
- Times:
  - Gregorian dates → date-entity. Never invent a year. 7 : 30 / 每晚 7 : 30 → (rate-entity-91 :ARG2 (date-entity :time (h19m30))).
  - Weekday plus a time → one date-entity. Eras → `:era`.
  - 今后, 当时, 当年, 现时, 此前, 近年, 同时, 随后, 后来, 今年 and 不久 → `:temporal (word)`.
  - X 后 → (后 :op1 X). X 时 → (时 :op1 X). X 内 → (内 :op1 X).
  - 工作日 节目 长度 为 一 小时 → (identity-91 :ARG1 (长度 :duration-of 节目) :ARG2 (temporal-quantity …) :temporal (工作日)).
- Copulas and appositions:
  - 是, 为, 即 and 系 → identity-91 (ARG1 X, ARG2 Y). 主要 服务 语言 为 A 和 B → (identity-91 :ARG1 (语言 :medium-of 服务-01 :mod 主要) :ARG2 (and A B)).
  - Appositions: (X :ARG1-of (identity-91 :ARG2 Y)). 温哥华 华裔 商人 冯永发 → (person :ARG1-of (identity-91 :ARG2 (商人 :mod 华裔 :place city))).
  - 其 姊妹台 X → (X-channel :ARG1-of (identity-91 :ARG2 (姊妹台 :possessor other))).
  - 节目 《X》 → (show :name … :ARG1-of (identity-91 :ARG2 (节目 …))).
  - 简称 X → (org :ARG1-of (简称-01 :ARG2 (X))).
- Discourse connectives:
  - 因此, 有见于, 见 … 因此 and 令 X 得以 → have-reason-91 (ARG1 the result, ARG2 the cause). In zh-t0003 gold used have-reason-91 for every causal link. Earlier documents used have-cause-91 for 因为, 由于 and 导致.
  - When a sentence ends with "… 因此 Y", have-reason-91 is the ROOT, with ARG1 Y and ARG2 (and …) of all the preceding clauses. Its opening 然而 is dropped.
  - 但, 但是, 不过, 然而 and 虽然…但 → but-91 (ARG1 the first clause, ARG2 the contrast).
  - X，而 Y 则 Z, contrasting subjects → contrast-91. Parallel 并 and lists → `and`.
  - 不是 X 而是 Y → and-but. 尽管 X → `:concession`. 除了 X 外, 还/亦 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 于是, 然后, 随即 and 随后 linking a sequence → consecutive.
  - 以, 以便 and 为了 → `:purpose`, attached to the event the purpose belongs to. 计划 X ， 以 Y → (计划-01 :purpose Y).
  - 通过 X 来 Y → (Y :manner X). 必须 X 才能 Y → (Y :condition X).
- Named entities: one `:opN` per token, and include the type word that is part of the name: "列治文" "时代坊" "商场" (building); "大" "温哥华" "地区".
  - A place word inside a name that belongs to another entity → `:place`. 中国 中央 电视台 → (company "中央" "电视台" :place (country "中国")). 温哥华 市甘比街 → (road "甘比街" :place (city "温哥华" "市")).
  - An abbreviation in parentheses: gold uses an apposition, (org :ARG1-of (identity-91 :ARG2 (organization "CRTC"))), or one name with an extra op ("联合国" "UN").
  - Do not invent a country or province.
- NE type choices:
  - Persons → individual-person. Armies → military or armed-organization.
  - The UN and its organs → international-organization. CRTC → organization or government-organization.
  - TV stations and companies → company. Programmes and channels with names → broadcast-program.
  - Languages → language, attached by `:medium`. 中国 → country. 台湾 and 中国 大陆 → country-region. 香港 → city. 广东 → province.
- Adverbs:
  - `:mod` words: 也, 亦, 又, 都, 均, 仍, 已经, 还, 只, 仅, 曾, 原, 重新, 再次, 遂, 一直, 主要, 重点, 分别, 全面 and 旗下.
  - `:manner`: 陆续, 逐步, 逐渐, 相继, 轮流, 集中, 直接 and 亲. `:frequency`: 每天. `:extent`: 大幅.
  - 为 X (for someone) → `:affectee X`.
- Aspect:
  - `habitual`: customs, rules, what stations broadcast regularly, and 播-01 under 启.
  - `state`: identity-91, have-91, exist-91, 位于, 来自, 认为, 限于, 属, 讲 (a language), 操 (a language), 收费 used as a modifier, and 设有.
  - `performance`: single completed past actions (设-01 of a headquarters in gold, 创办, 获, 批, 迁至, 改组).
  - `process`: an event under a plan, an application, a permission or a purpose that is not completed (售 under 计划, 创办 under 申请, 收购 under 宣布 斥资, 放弃 under 无意, 播放 under 不 允许).
  - `endeavor`: 计划 itself, and actions begun but not completed.
  - `activity`: ongoing processes (持续, 行驶, 运送, 维持).

The practice material is given to you in 5 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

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
(s1i / identity-91
    :ARG1 (s1c / 金币
        :mod (s1m / monetary-quantity :quant 3 :unit (s1u / 美元))
        :ARG1-of (s1d1 / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :mod (s1o / 雕刻师
                    :mod (s1x / 首席)))
            :aspect performance)
        :ARG0-of (s1h / 获得-01
            :ARG1 (s1a / 授权-01)
            :temporal (s1d / date-entity :year 1853 :month 2 :day 21)
            :aspect performance))
    :ARG2 (s1k / 金币
        :quant (s1y / 一)
        :unit (s1z / 种)
        :ARG1-of (s1g / 生产-02
            :ARG1 s1c
            :temporal (s1b / 间
                :op1 (s1r / date-interval
                    :op1 (s1d1x / date-entity :year 1854)
                    :op2 (s1d2x / date-entity :year 1889)))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2z / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2t / 头像
            :mod (s2n / 女神
                :mod (s2zi / 自由)
                :ARG0-of (s2d / 戴-01
                    :ARG1 (s2y / 头饰
                        :possessor (s2p / 公主
                            :mod (s2m / 原住民
                                :mod (s2am / 美洲)))))))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2mi / 中间
            :part-of (s2b / 背面
                :part-of s2c))
        :ARG2 (s2and / and
            :op1 (s2v / 面值)
            :op2 (s2e / 年份))
        :aspect state)
    :op3 (s2e2 / exist-91
        :ARG1 (s2w / 周围)
        :ARG2 (s2h2 / 花环
            :ARG0-of (s2g / 组成-01
                :ARG1 (s2and2 / and
                    :op1 (s2y1 / 玉米)
                    :op2 (s2y2 / 小麦)
                    :op3 (s2y3 / 棉花)
                    :op4 (s2y4 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3k / 国会
        :mod (s3lf / 联邦))
    :ARG1 (s3f / 发行-01
        :ARG0 s3k
        :ARG1 (s3c / 硬币
            :mod (s3sl / 银质)
            :mod (s3m / monetary-quantity :quant 3 :unit (s3u / 美分)))
        :aspect process)
    :purpose (s3n / 需要-01
        :polarity -
        :mod (s3z / 再)
        :ARG0 (s3r / 人们)
        :ARG1 (s3q / 使用-01
            :ARG0 s3r
            :ARG1 (s3d / 分币
                :mod (s3tq / 铜质)
                :ARG1-of (s3e / 不得人心-00
                    :degree (s3v / 很)
                    :aspect state))
            :aspect process)
        :temporal (s3j / 今后)
        :temporal (s3t / 时
            :op1 (s3g / 购买-01
                :ARG0 s3r
                :ARG1 (s3q2 / 邮票
                    :mod (s3m2 / monetary-quantity :quant 3 :unit (s3u2 / 美分)))
                :aspect habitual)))
    :temporal (s3d1 / date-entity :year 1851)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4k / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4i / 发行-01
                :ARG1 (s4c / 金币
                    :mod (s4m / monetary-quantity :quant 3 :unit (s4u / 美元)))
                :aspect process)
            :aspect performance))
    :mod (s4v / 又)
    :temporal (s4x / 后
        :op1 (s4tq / temporal-quantity :quant (s4q / 两) :unit (s4y / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5n / 认为-01
    :ARG0 (s5s / 来源
        :mod (s5p / 部分))
    :ARG1 (s5e / 方便-01
        :ARG0 (s5c / 金币
            :mod (s5zh / 这种))
        :ARG1 (s5r / 人们)
        :ARG2 (s5b / 购买-01
            :ARG0 s5r
            :ARG1 (s5mt / 邮票)
            :mod (s5dl / 大量)
            :aspect habitual)
        :aspect process)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6w / 想-01
    :ARG0 (s6l / individual-person
        :name (s6n / name :op1 "朗埃克"))
    :temporal (s6t / 时
        :op1 (s6d / 设计-01
            :ARG0 s6l
            :ARG1 (s6cg / 金币)
            :aspect performance))
    :ARG1 (s6bl / 办法
        :mod (s6md / 多种)
        :ARG0-of (s6ens / 确保-01
            :ARG1 (s6hv / have-91
                :ARG1 (s6and / and
                    :op1 (s6xb / 新币)
                    :op2 (s6cc / 金币
                        :mod (s6m2 / monetary-quantity :quant 2.5 :unit (s6u / 美元))))
                :ARG2 (s6qb / 区别
                    :mod (s6xs / 显著))
                :aspect state)
            :manner (s6a / additive
                :op1 (s6bp / have-degree-91
                    :ARG1 (s6pb / 坯饼
                        :ARG1-of (s6ad / 采用-01
                            :ARG0 s6l
                            :aspect process))
                    :ARG2 (s6bo / 薄)
                    :ARG3 (s6dg / 更)
                    :aspect state)
                :op2 (s6e / 别具一格-00
                    :ARG1 (s6pt / 图案
                        :ARG1-of (s6ds / 设计-01
                            :ARG0 s6l
                            :aspect performance))
                    :mod (s6ye / 也)
                    :aspect state))
            :aspect process))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7p / 出产-01
        :ARG1 (s7c / 金币
            :quant (s7x / 超过
                :op1 100000)
            :unit (s7z / 枚))
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :temporal (s7n / 后
                :op1 (s7k / 投产-00
                    :ARG1 s7c)))
        :mod (s7jiu / 就)
        :aspect performance)
    :ARG2 (s7f / 有限-01
        :ARG1 (s7d / 程度
            :mod (s7lu / 流通-01
                :ARG0 s7c))
        :degree (s7fd / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8ac / and
        :op1 (s8a / 接受-01
            :ARG0 (s8w / 地区
                :mod (s8bf / 部分)
                :part-of (s8x / 西岸
                    :part-of (s8co / country
                        :name (s8nc / name :op1 "美国"))))
            :ARG1 (s8p / 纸币)
            :polarity -
            :aspect habitual)
        :op2 (s8u / 使用-01
            :ARG0 s8w
            :ARG1 (s8and3 / and
                :op1 (s8gj / 金币)
                :op2 (s8yb / 银币))
            :mod (s8zn / 只能)
            :aspect habitual))
    :ARG2 (s8and4 / and
        :op1 (s8c / 不同-01
            :ARG1 (s8q / 情况
                :possessor (s8e / 东部))
            :mod (s8jr / 截然)
            :aspect state)
        :op2 (s8h / 难得一见-00
            :ARG1 (s8g / 金币
                :mod (s8m / monetary-quantity :quant 3 :unit (s8mu / 美元)))
            :place (s8tr / 交易
                :mod (s8sh / 商品)
                :place s8e)
            :mod (s8jb / 基本上)
            :temporal (s8t / 后
                :op1 (s8hr / have-reason-91
                    :ARG1 (s8k / 陷入-01
                        :ARG0 (s8j / 经济)
                        :ARG1 (s8dd / 动荡)
                        :aspect performance)
                    :ARG2 (s8r / 爆发-01
                        :ARG1 (s8w2 / 战争
                            :mod (s8nw / 内战))
                        :aspect performance)))
            :aspect state)
        :op3 (s8o / 出现-01
            :polarity -
            :ARG1 (s8l / 流通-01
                :mod (s8dl2 / 大范围))
            :temporal (s8cb / 此后)
            :mod (s8zai / 再也)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9and / and
    :op1 (s9st / 停产-01
        :ARG0 (s9c / 金币
            :mod (s9m / monetary-quantity :quant 3 :unit (s9u / 美元)))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9k / 国会)
        :ARG1 (s9au / 授权-01
            :ARG1 (s9fa / 发行-01
                :ARG1 s9c
                :aspect process)
            :aspect performance)
        :temporal (s9x / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10bu / but-91
    :ARG1 (s10and / and
        :op1 (s10ex / 存在-01
            :ARG0 (s10cd / 硬币
                :mod (s10zh / 这种))
            :ARG1 (s10v / 版本
                :mod (s10md / 多种)
                :mod (s10nf / 年份)
                :ARG2-of (s10inc / include-91
                    :ARG1 (s10a / 版本
                        :mod (s10xd / 许多))))
            :aspect state)
        :op2 (s10sm / 少-00
            :ARG1 (s10q / 铸造量
                :possessor s10a)
            :mod (s10du / 都)
            :degree (s10d / 很)
            :aspect state))
    :ARG2 (s10id / identity-91
        :ARG1 (s10pz / 品种
            :ARG1-of (s10hd / have-degree-91
                :ARG2 (s10rr / 罕见-00)
                :ARG3 (s10mo / 最为)))
        :ARG2 (s10bb / thing
            :mod (s10ver / 版)
            :name (s10nn / name :op1 "1870-S")
            :ARG1-of (s10dz / 打造-01
                :ARG0 (s10mint / government-organization
                    :name (s10mn / name :op1 "旧金山" :op2 "铸币局"))
                :temporal (s10y / date-entity :year 1870)
                :aspect performance)
            :ARG1-of (s10cf / 确认-01
                :ARG1 (s10ex2 / 存在-01
                    :ARG1 (s10oo / thing
                        :quant (s10y1 / 一)
                        :unit (s10mei / 枚)
                        :mod (s10jj / 仅))
                    :aspect state)
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1h)
               (s1b :after s1d)
               (present-reference :overlap s2k)
               (document-creation-time :before s3d1)
               (s3d1 :overlap s3a)
               (s4x :after s3d1)
               (s4t :overlap s4x)
               (present-reference :overlap s5n)
               (document-creation-time :before s6w)
               (document-creation-time :before s7p)
               (document-creation-time :before s8c)
               (document-creation-time :before s9st)
               (s9d :overlap s9st)
               (s9x :after s9d)
               (present-reference :overlap s10ex))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d1)
            (author :full-affirmative s1h)
            (author :full-affirmative s1a)
            (author :full-affirmative s1g)
            (author :full-affirmative s2i)
            (author :full-affirmative s2k)
            (author :full-affirmative s2d)
            (author :full-affirmative s2e2)
            (author :full-affirmative s2g)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-affirmative s3q)
            (author :full-affirmative s3g)
            (author :full-affirmative s3e)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4i)
            (author :full-affirmative s5n)
            (author :full-affirmative s5e)
            (author :full-affirmative s5b)
            (author :full-affirmative s6w)
            (author :full-affirmative s6d)
            (author :full-affirmative s6ens)
            (author :full-affirmative s6hv)
            (author :full-affirmative s6ad)
            (author :full-affirmative s6bp)
            (author :full-affirmative s6e)
            (author :full-affirmative s6ds)
            (author :full-affirmative s7p)
            (author :full-affirmative s7k)
            (author :full-affirmative s7f)
            (author :full-affirmative s7lu)
            (author :full-negative s8a)
            (author :full-affirmative s8u)
            (author :full-affirmative s8c)
            (author :full-affirmative s8k)
            (author :full-affirmative s8r)
            (author :full-affirmative s8h)
            (author :full-negative s8o)
            (author :full-affirmative s8l)
            (author :full-affirmative s9st)
            (author :full-affirmative s9z)
            (author :full-affirmative s9au)
            (author :full-affirmative s9fa)
            (author :full-affirmative s10ex)
            (author :full-affirmative s10sm)
            (author :full-affirmative s10inc)
            (author :full-affirmative s10hd)
            (author :full-affirmative s10id)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10cf)
            (author :full-affirmative s10ex2))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6cg)
            (s6cg :same-entity s7c)
            (s7c :same-entity s8g)
            (s8g :same-entity s9c)
            (s9c :same-entity s10cd)
            (s1p :same-entity s6l)
            (s3k :same-entity s4k)
            (s4k :same-entity s9k))))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :mod (s1m / monetary-quantity :quant 3 :unit (s1d / 美元))
        :ARG1-of (s1e / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :ARG1-of (s1k / identity-91
                    :ARG2 (s1j / 雕刻师
                        :mod (s1h / 首席)
                        :part-of (s1b / 铸币局
                            :mod (s1co / country :name (s1cn / name :op1 "美国"))))
                    :aspect state))
            :aspect performance)
        :ARG0-of (s1g / 获得-01
            :ARG1 (s1a / 授权 :ARG1 s1c :aspect performance)
            :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
            :aspect performance))
    :ARG2 (s1k2 / 金币
        :mod (s1t / 一种)
        :ARG1-of (s1ps / 生产-02
            :temporal (s1z / 间
                :op1 (s1r / date-interval
                    :op1 (s1y1 / date-entity :year 1854)
                    :op2 (s1y2 / date-entity :year 1889)))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2f / 正面 :part-of (s2c / 硬币))
        :ARG2 (s2h / 头像
            :mod (s2g / 女神
                :mod (s2z / 自由)
                :ARG0-of (s2w / 头戴-01
                    :ARG1 (s2t / 头饰
                        :mod (s2p / 公主
                            :mod (s2y / 原住民 :mod (s2m / 美洲))))
                    :aspect state)))
        :aspect performance)
    :op2 (s2i / identity-91
        :ARG1 (s2bm / 中间 :part-of (s2bk / 背面 :part-of s2c))
        :ARG2 (s2ad / and :op1 (s2d / 面值) :op2 (s2n / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2r / 周围)
        :ARG2 (s2hw / 花环
            :ARG0-of (s2zu / 组成-01
                :ARG1 (s2ad2 / and :op1 (s2ym / 玉米) :op2 (s2xm / 小麦) :op3 (s2mh / 棉花) :op4 (s2yc / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / 国会 :mod 联邦)
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :mod (s3q / 银质)
            :mod (s3m / monetary-quantity :quant 3 :unit (s3u / 美分)))
        :aspect process)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3n / 需要-01
        :polarity -
        :mod (s3r / 再)
        :temporal (s3sh / 时
            :mod (s3jh / 今后)
            :op1 (s3buy / 购买-01
                :ARG0 (s3p / person :refer-number plural)
                :ARG1 (s3st / 邮票 :mod (s3sm / monetary-quantity :quant 3 :unit (s3mu / 美分)))
                :aspect habitual))
        :ARG0 s3p
        :ARG1 (s3e / 使用-01
            :ARG0 s3p
            :ARG1 (s3b / 分币
                :mod (s3tn / 铜质)
                :ARG1-of (s3bd / 不得人心-00 :degree (s3hen / 很) :aspect state))
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4i / 发行-01
                :ARG1 (s4c / 金币
                    :mod (s4m / monetary-quantity :quant 3 :unit (s4d / 美元)))
                :aspect process)
            :aspect performance))
    :mod (s4x / 又)
    :temporal (s4p / 后
        :op1 (s4tq / temporal-quantity :quant (s4q / 两) :unit (s4y / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 认为-01
    :ARG0 (s5s / 来源 :mod (s5bf / 部分))
    :ARG1 (s5f / 方便-02
        :ARG0 (s5c / 金币 :mod (s5z / 这种))
        :ARG1 (s5b / 购买-01
            :ARG0 (s5pp / person :refer-number plural)
            :ARG1 (s5st / 邮票)
            :mod (s5dl / 大量)
            :aspect habitual)
        :aspect process)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6t / 想-04
    :ARG0 (s6p / individual-person :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6ad / additive
        :op1 (s6th / have-degree-91
            :ARG1 (s6pi / 坯饼 :ARG1-of (s6pc / 采用-01 :ARG0 s6p :aspect performance))
            :ARG2 (s6bo / 薄)
            :ARG3 (s6geng / 更)
            :aspect state)
        :op2 (s6bj / 别具一格-00
            :ARG1 (s6tu / 图案 :ARG1-of (s6sd / 设计-01 :ARG0 s6p :aspect performance))
            :mod (s6ye / 也)
            :aspect state)
        :purpose (s6e / 确保-01
            :ARG0 (s6m / 办法 :mod (s6mm / 多种))
            :ARG1 (s6h / have-91
                :ARG1 (s6and / and :op1 (s6x / 新币) :op2 (s6j / 金币 :mod (s6mq / monetary-quantity :quant 2.5 :unit (s6mu / 美元))))
                :ARG2 (s6dd / 区别 :mod (s6xr / 显著))
                :aspect state)
            :aspect process))
    :temporal (s6sj / 时
        :op1 (s6sh / 设计-01 :ARG0 s6p :ARG1 (s6jj / 金币) :aspect performance))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7cc / 出产-01
        :ARG1 (s7c / 金币 :quant (s7ch / 超过 :op1 100000) :unit (s7mei / 枚))
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :mod (s7hou / 后 :op1 (s7tc / 投产-01 :ARG1 s7c :aspect performance)))
        :mod (s7jiu / 就)
        :aspect performance)
    :ARG2 (s7yx / 有限-01
        :ARG1 (s7dg / 程度 :mod (s7lt / 流通-01 :ARG0 s7c :aspect activity))
        :degree (s7fc / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8x / and
        :op1 (s8ac / 接受-01
            :polarity -
            :ARG0 (s8dq / 地区
                :mod (s8bu / 部分)
                :mod (s8xa / 西岸)
                :part-of (s8us / country :name (s8usn / name :op1 "美国")))
            :ARG1 (s8zp / 纸币)
            :aspect state)
        :op2 (s8sy / 使用-01
            :ARG0 s8dq
            :ARG1 (s8gy / and :op1 (s8jin / 金币) :op2 (s8yin / 银币))
            :mod (s8zn / 只能)
            :aspect process))
    :ARG2 (s8bt / 不同-01
        :ARG1 (s8qq / 情况 :mod (s8ed / 东部))
        :mod (s8jr / 截然)
        :example (s8and / and
            :op1 (s8ny / 难得一见-00
                :ARG1 (s8gc / 金币 :mod (s8mq2 / monetary-quantity :quant 3 :unit (s8mu2 / 美元)))
                :mod (s8jb / 基本上)
                :place (s8jy / 交易 :mod (s8sp / 商品) :mod s8ed)
                :temporal (s8hu / 后
                    :op1 (s8lr / have-reason-91
                        :ARG1 (s8ch / 陷入-01 :ARG0 (s8jj / 经济) :ARG1 (s8dd / 动荡) :aspect performance)
                        :ARG2 (s8bf / 爆发-01 :ARG1 (s8nz / 内战) :aspect performance)))
                :aspect state)
            :op2 (s8ch2 / 出现-01
                :polarity -
                :ARG1 (s8lt / 流通-01 :mod (s8dfw / 大范围) :aspect activity)
                :mod (s8zai / 再也)
                :temporal (s8cs / 此后)
                :aspect performance))
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币 :mod (s9m / monetary-quantity :quant 3 :unit (s9d / 美元)))
        :temporal (s9y / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / 国会)
        :ARG1 (s9q / 授权 :ARG1 (s9f / 发行-01 :ARG1 s9c :aspect process) :aspect process)
        :temporal (s9cy / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10e / 存在-01
        :ARG0 (s10c / 硬币)
        :ARG1 (s10v / 版本 :mod (s10ny / 年份) :mod (s10dt / 多种))
        :aspect state)
    :op2 (s10bu / but-91
        :ARG1 (s10sh / 少-00
            :ARG1 (s10zl / 铸造量
                :possessor (s10xu / 版本
                    :mod (s10xu2 / 许多)
                    :ARG1-of (s10in / include-91 :ARG2 s10v)))
            :degree (s10hen2 / 很)
            :mod (s10dou / 都)
            :aspect state)
        :ARG2 (s10id / identity-91
            :ARG1 (s10pz / 品种
                :ARG1-of (s10hd / have-degree-91 :ARG2 (s10rj / 罕见-00) :ARG3 (s10zw / 最为)))
            :ARG2 (s10bb / 版本
                :name (s10nm / name :op1 "1870-S")
                :ARG1-of (s10dz / 打造-01
                    :ARG0 (s10mt / 铸币局 :mod (s10sf / city :name (s10sfn / name :op1 "旧金山")))
                    :temporal (s10y / date-entity :year 1870)
                    :aspect performance))
            :aspect state))
    :op3 (s10cz / 金币
        :quant 1
        :unit (s10mei / 枚)
        :mod (s10jn / 仅有)
        :ARG1-of (s10qr / 确认-01 :aspect performance)))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
               (s1dt :overlap s1g)
               (s1g :before s1e)
               (s1g :after s1ps)
               (s1g :overlap s1a)
               (s1i :overlap s1k)
               (present-reference :overlap s2k)
               (s2k :overlap s2i)
               (s2k :overlap s2e)
               (s2k :overlap s2w)
               (s2k :overlap s2zu)
               (document-creation-time :before s3a)
               (s3d :overlap s3a)
               (s3a :after s3f)
               (s3a :overlap s3n)
               (s3n :overlap s3buy)
               (s3n :overlap s3e)
               (s3e :overlap s3bd)
               (document-creation-time :before s4t)
               (s4t :overlap s4a)
               (s4a :overlap s4i)
               (s3d :after s4p)
               (present-reference :overlap s5a)
               (s5a :overlap s5f)
               (s5f :overlap s5b)
               (document-creation-time :before s6t)
               (s6t :overlap s6pc)
               (s6t :overlap s6sd)
               (s6t :overlap s6sh)
               (s6t :overlap s6e)
               (s6t :overlap s6h)
               (s6t :overlap s6th)
               (s6t :overlap s6bj)
               (document-creation-time :before s7cc)
               (s7cc :before s7tc)
               (s7tc :after s7y)
               (s7y :overlap s7cc)
               (present-reference :overlap s7yx)
               (s7yx :overlap s7lt)
               (present-reference :overlap s8bt)
               (s8bt :overlap s8ny)
               (s8ny :before s8ch)
               (s8ch :before s8bf)
               (s8ny :after s8ch2)
               (present-reference :overlap s8ac)
               (s8ac :overlap s8sy)
               (document-creation-time :before s9t)
               (s9t :overlap s9z)
               (s9z :overlap s9q)
               (s9q :overlap s9f)
               (s9y :overlap s9t)
               (s9y :after s9cy)
               (present-reference :overlap s10e)
               (s10e :overlap s10sh)
               (s10e :overlap s10id)
               (s10e :overlap s10qr)
               (s10e :overlap s10cz)
               (document-creation-time :before s10dz)
               (s10y :overlap s10dz))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1k)
            (author :full-affirmative s1e)
            (author :full-affirmative s1g)
            (author :full-affirmative s1a)
            (author :full-affirmative s1ps)
            (author :full-affirmative s2k)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2w)
            (author :full-affirmative s2zu)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-affirmative s3e)
            (author :full-affirmative s3bd)
            (author :full-affirmative s3buy)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4i)
            (author :full-affirmative s5a)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6t)
            (author :full-affirmative s6pc)
            (author :full-affirmative s6sd)
            (author :full-affirmative s6bj)
            (author :full-affirmative s6th)
            (author :full-affirmative s6e)
            (author :full-affirmative s6h)
            (author :full-affirmative s6sh)
            (author :full-affirmative s7cc)
            (author :full-affirmative s7tc)
            (author :full-affirmative s7yx)
            (author :full-affirmative s7lt)
            (author :full-affirmative s8bt)
            (author :full-negative s8ac)
            (author :full-affirmative s8sy)
            (author :full-affirmative s8ny)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8bf)
            (author :full-negative s8ch2)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9q)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10id)
            (author :full-affirmative s10dz)
            (author :full-affirmative s10qr))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6jj)
            (s6jj :same-entity s7c)
            (s7c :same-entity s8gc)
            (s8gc :same-entity s9c)
            (s9c :same-entity s10c)
            (s1p :same-entity s6p)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s1co :same-entity s8us)))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization; government-organization :name name; name; name :op1 "铸币局"; government-organization :possessor country; country ... (14 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; individual-person :mod 雕刻师; 雕刻师 :mod 首席; 获得-01 :ARG1 授权-01; 授权-01; 获得-01 :temporal date-entity ... (20 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份 ... (9 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 戴-01 :ARG0 女神; 戴-01; 戴-01 :ARG1 头饰; 公主 :mod 原住民; 原住民 :mod 美洲; identity-91 :ARG1 中间; 硬币 :part 背面; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91 ... (4 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 硬币 :unit 美分; 硬币 :quant 3; 硬币 :material 银质; 发行-01 :aspect performance; 授权-01 :time date-entity; 分币 :material 铜质; 分币 :mod 不得人心; 不得人心 ... (6 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 发行-01 :ARG0 国会; 硬币 :mod 银质; 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 发行-01 :aspect process; 需要-01 :polarity -; 需要-01 :mod 再; 再 ... (16 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 发行-01 :aspect process; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity ... (6 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 认为-01 :ARG1 方便-01; 方便-01 :ARG0 金币; 金币 :mod 这种; 这种; 方便-01 :ARG1 人们; 方便-01 :ARG2 购买-01; 购买-01 :ARG0 人们; 购买-01 :aspect habitual; 方便-01 :aspect process
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01 :ARG0 person; person; person :name name; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 确保-01 :aspect state; 办法 :quant 多; 多; 办法 :unit 种 ... (16 more)
  you have, the gold does not: 想-01 :ARG0 individual-person; individual-person; individual-person :name name; 设计-01 :ARG0 individual-person; 设计-01 :aspect performance; 办法 :mod 多种; 多种; 确保-01 :ARG0 办法; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 and; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 2.5 ... (28 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 后 :op1 投产-01; 投产-01; 投产-01 :ARG1 金币; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1 ... (4 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 超过; 超过 :op1 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 后 :op1 投产-00; 投产-00; 投产-00 :ARG1 金币; 出产-01 :mod 就; 就; but-91 :ARG2 有限-01; 有限-01 :ARG1 程度 ... (2 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; 接受-01 :aspect state; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state; 不同 :example and ... (26 more)
  you have, the gold does not: but-91 :ARG1 and; 西岸 :part 地区; 接受-01 :polarity -; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :aspect habitual; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG1 情况; 情况 :possessor 东部; 东部; 不同-01 :mod 截然; 截然 ... (32 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :quant 3; 金币 :unit 美元; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; and :op2 中止-01; 中止-01 :ARG0 国会; 国会; 授权-01 :ARG1 发行-01; 发行-01 :aspect process
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量 ... (28 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :mod 多种; include-91 :ARG2 版本; include-91; include-91 :ARG1 版本; 版本 :mod 许多; 存在-01 :aspect state; and :op2 少-00; 少-00 ... (38 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (37 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (间(s1) :after date-entity(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (author :full-affirmative 生产-02(s1)); (author :full-affirmative 戴-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 购买-01(s3)); (author :full-affirmative 不得人心-00(s3)); (后(s4) :after date-entity(s3)); (通过-01(s4) :overlap 后(s4)); (author :full-affirmative 通过-01(s4)); (硬币(s2) :same-entity 金币(s4)); (国会(s3) :same-entity 国会(s4)); (present-reference :overlap 认为-01(s5)); (author :full-affirmative 设计-01(s6)); (author :full-affirmative have-91(s6)); (author :full-affirmative 采用-01(s6)); (author :full-affirmative have-degree-91(s6)); (author :full-affirmative 别具一格-00(s6)); (author :full-affirmative 设计-01(s6)); (金币(s5) :same-entity 金币(s6)) ... (23 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; government-organization; government-organization :name name; name :op1 "铸币局"; government-organization :possessor country; name; 金币 :name three-dollar-piece ... (8 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿"; name :op4 "·"; name :op5 "朗埃克"; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 雕刻师; 雕刻师 :mod 首席; 铸币局 :part 雕刻师 ... (23 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :aspect state; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币; and :op1 年份; and :op2 面值 ... (8 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-01 :aspect state; 刻有-01 :aspect performance; identity-91 :ARG1 中间; 硬币 :part 背面; and :op1 面值; and :op2 年份; and :op3 exist-91; exist-91 ... (4 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 硬币 :unit 美分; 硬币 :quant 3; 硬币 :material 银质; 发行-01 :aspect performance; 授权-01 :time date-entity; 需要-01 :ARG0 人们; 人们; 分币 :material 铜质 ... (9 more)
  you have, the gold does not: 授权-01 :ARG0 国会; 国会; 国会 :mod 联邦; 硬币 :mod 银质; 硬币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美分; 发行-01 :aspect process; 授权-01 :temporal date-entity; 需要-01 :polarity -; 需要-01 :mod 再; 再; 需要-01 :temporal 时 ... (19 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 金币 :quant 3; 金币 :unit 美元; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; 发行-01 :aspect process; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity ... (6 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process; 方便-01 :aspect habitual
  you have, the gold does not: 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :ARG0 金币; 金币 :mod 这种; 这种; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 person; person; person :refer-number plural; 购买-01 :aspect habitual; 方便-02 :aspect process
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; 金币 :quant 2.5; 金币 :unit 美元; exist-91 :ARG2 区别; 确保-01 :aspect state; 办法 :quant 多 ... (20 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 additive; additive; additive :op1 have-degree-91; have-degree-91; have-degree-91 :ARG1 坯饼; 采用-01 :ARG1 坯饼; 采用-01; 采用-01 :ARG0 individual-person; 采用-01 :aspect performance; have-degree-91 :ARG2 薄 ... (32 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01; 流通-01 :part 程度
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 超过; 超过 :op1 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :mod 后; 出产-01 :mod 就; 就; but-91 :ARG2 有限-01; 有限-01 :ARG1 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币; 流通-01 :aspect activity
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :place 西岸; country :part 西岸; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state; 不同 :example and ... (25 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 地区 :mod 西岸; country :part 地区; 使用-01 :ARG0 地区; 使用-01 :aspect process; but-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG1 情况; 情况 :mod 东部; 东部; 不同-01 :mod 截然; 截然; 不同-01 :example and ... (30 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; 金币 :quant 3; 金币 :unit 美元; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 中止-01 :ARG1 授权-01; 授权-01; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance
  you have, the gold does not: and; and :op1 停产-01; 金币 :mod monetary-quantity; monetary-quantity; monetary-quantity :quant 3; monetary-quantity :unit 美元; and :op2 中止-01; 中止-01 :ARG0 国会; 国会; 中止-01 :ARG1 授权; 授权; 授权 :ARG1 发行-01; 发行-01 :aspect process; 授权 :aspect process
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; and :op2 少-01; 少-01; 少-01 :ARG1 铸造量 ... (31 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 存在-01 :ARG1 版本; 版本 :mod 多种; 存在-01 :aspect state; and :op2 but-91; but-91 :ARG1 少-00; 少-00; 少-00 :ARG1 铸造量; 版本 :mod 许多; include-91 :ARG1 版本; include-91; include-91 :ARG2 版本; 少-00 :degree 很 ... (34 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (author :full-affirmative 方便-01(s5)) ... (38 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (date-entity(s1) :overlap 获得-01(s1)); (获得-01(s1) :before 设计-01(s1)); (获得-01(s1) :after 生产-02(s1)); (获得-01(s1) :overlap 授权(s1)); (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权(s1)); (author :full-affirmative 生产-02(s1)); (刻有-01(s2) :overlap identity-91(s2)); (刻有-01(s2) :overlap exist-91(s2)); (刻有-01(s2) :overlap 头戴-01(s2)); (刻有-01(s2) :overlap 组成-01(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 头戴-01(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before 授权-01(s3)); (date-entity(s3) :overlap 授权-01(s3)); (授权-01(s3) :overlap 需要-01(s3)); (需要-01(s3) :overlap 购买-01(s3)); (需要-01(s3) :overlap 使用-01(s3)); (使用-01(s3) :overlap 不得人心-00(s3)); (author :full-negative 需要-01(s3)); (author :full-affirmative 使用-01(s3)); (author :full-affirmative 不得人心-00(s3)); (author :full-affirmative 购买-01(s3)); (document-creation-time :before 通过-01(s4)) ... (65 more)

## Practice document 2 (zh-t0009)

The document, one sentence per line: the sentence number, a tab, its words.

1	苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。
2	苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。
3	头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。
4	和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。
5	头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。
6	苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。
7	目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest Pro 在 美国 刚 推出 时 售卖 1,500 美元 ， 其后 降价 至 999 美元 ， 而 针对 普及 市场 的 最新 款 产品 Quest 3 则 定价 为 500 美元 。
8	Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 跌 百分之 0.8 。
9	微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。
10	除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 MacBook Air 和 其他 星期一 新 发布 的 Mac 产品 一样 ， 处理器 全部 由 苹果 自主 研发 ， 而非 由 处理器 制造商 英特尔 提供 ， 英特尔 当日 股价 下挫 百分之 4.6 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :ARG0 (s1p / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / 装置
        :mod (s1c / 公司)
        :ord (s1o / ordinal-entity :value 1 :unit (s1k / 款))
        :mod (s1x / 现实
            :mod (s1g / 增强))
        :ARG1-of (s1i / identity-91
            :ARG2 (s1v / product
                :name (s1vn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
            :aspect state)
        :ARG0-of (s1pr / 定价-01
            :ARG1 (s1m / monetary-quantity
                :quant 3499
                :unit (s1u / 美元))
            :aspect state))
    :aspect performance)
# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2p / company
        :name (s2pn / name :op1 "苹果"))
    :ARG1 (s2v / product
        :name (s2vn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2a / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一)
            :timezone (s2z / 时间
                :mod (s2x / 西岸
                    :mod (s2u / country
                        :name (s2un / name :op1 "美国"))))))
    :aspect performance)
# ::snt 3
# sentence level graph:
(s3c / contrast-91
    :ARG1 (s3a / and
        :op1 (s3s / 搭载-01
            :ARG0 (s3d / 显示器
                :mod (s3h / 头戴))
            :ARG1 (s3ar / and
                :op1 (s3t / 传感器
                    :quant 5
                    :unit (s3u / 个))
                :op2 (s3l / 镜头
                    :quant 12
                    :unit (s3u2 / 个)))
            :aspect state)
        :op2 (s3cf / 配置-01
            :ARG0 s3d
            :ARG1 (s3y / 荧幕
                :quant 1
                :unit (s3m / 面)
                :mod (s3k / 4K))
            :affectee (s3e / 眼睛
                :quant 2
                :unit (s3u3 / 个)
                :mod (s3g / 各))
            :aspect performance))
    :ARG2 (s3ex / exist-91
        :ARG1 (s3zh / 正面
            :possessor s3d)
        :ARG2 (s3r / 荧幕
            :quant 1
            :unit (s3m2 / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3ey / 眼部
                    :possessor (s3yh / 用家))
                :aspect process))
        :aspect state))
# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4y / 相同-00
        :ARG1 (s4c / 控制-01
            :ARG0 (s4h / 头盔)
            :manner (s4t / 透过-01
                :ARG0 s4h
                :ARG1 (s4ar / and
                    :op1 (s4e / 眼球)
                    :op2 (s4sh / 手部)
                    :op3 (s4v / 语音))
                :aspect process)
            :aspect process)
        :ARG2 (s4r / 传闻
            :temporal (s4ea / 早前))
        :aspect state)
    :op2 (s4cn / and
        :op1 (s4l / 连线-01
            :ARG0 s4h
            :goal (s4mc / 电脑
                :mod (s4mm / product
                    :name (s4mn / name :op1 "Mac"))
                :possessor (s4pc / company
                    :name (s4pn / name :op1 "苹果")))
            :aspect process)
        :op2 (s4o / 操作-01
            :ARG0 s4h
            :ARG1 s4mc
            :aspect process)))
# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5h / have-91
        :ARG1 (s5hm / 头盔)
        :ARG2 (s5pr / 处理器
            :mod (s5m / M2)
            :possessor (s5ap / company
                :name (s5an / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 s5ap
        :ARG1 (s5rd / 减少-01
            :ARG0 (s5r1 / 处理器
                :mod (s5r2 / R1)
                :ARG1-of (s5rs / 研发-01
                    :ARG0 s5ap
                    :mod (s5zh / 专门)
                    :mod (s5xin / 新)
                    :aspect performance))
            :ARG1 (s5bs / 不适
                :temporal (s5ts / 时
                    :op1 (s5op / 操作-01
                        :ARG0 (s5yh / 用家)
                        :aspect activity)))
            :aspect process)
        :aspect performance))
# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6z / 指-02
        :ARG0 (s6ap / company
            :name (s6an / name :op1 "苹果"))
        :ARG1 (s6shi / 上市-01
            :ARG0 (s6d / 显示器
                :mod (s6h / 头戴))
            :temporal (s6c / 初
                :mod (s6y / 明年))
            :place (s6us / country
                :name (s6un / name :op1 "美国"))
            :mod (s6hui / 会)
            :aspect process)
        :aspect performance)
    :op2 (s6id / identity-91
        :ARG1 (s6j / 价格)
        :ARG2 (s6m / monetary-quantity
            :quant 3499
            :unit (s6u / 美元))
        :aspect state))
# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7z / 主导-01
        :ARG0 (s7mt / company
            :name (s7mtn / name :op1 "Meta")
            :ARG0-of (s7gm / 收购-01
                :ARG1 (s7oc / company
                    :name (s7ocn / name :op1 "Oculus"))
                :temporal (s7yr / date-entity
                    :year 2014)
                :aspect performance))
        :ARG1 (s7mk / 市场
            :mod (s7hh / 头盔
                :mod (s7and / and
                    :op1 (s7rv / 现实
                        :mod (s7xu / 虚拟)
                        :mod (s7vr / VR))
                    :op2 (s7ar / 现实
                        :mod (s7zq / 增强)
                        :mod (s7arn / AR)))))
        :temporal (s7cu / 目前)
        :aspect state)
    :op2 (s7c / contrast-91
        :ARG1 (s7sr / and
            :op1 (s7sell / 售卖-01
                :ARG0 s7mt
                :ARG1 (s7q / 头盔
                    :mod (s7gd / 级
                        :mod (s7gao / 高端))
                    :possessor s7mt
                    :ARG1-of (s7id / identity-91
                        :ARG2 (s7qp / product
                            :name (s7qn / name :op1 "Quest" :op2 "Pro"))
                        :aspect state))
                :quant (s7mq / monetary-quantity
                    :quant 1500
                    :unit (s7u1 / 美元))
                :temporal (s7sh / 时
                    :op1 (s7tui / 推出-01
                        :ARG0 s7mt
                        :ARG1 s7q
                        :place (s7us / country
                            :name (s7usn / name :op1 "美国"))
                        :mod (s7g / 刚)
                        :aspect performance))
                :aspect performance)
            :op2 (s7jj / 降价-01
                :ARG1 s7q
                :end-state (s7m2 / monetary-quantity
                    :quant 999
                    :unit (s7u2 / 美元))
                :temporal (s7qh / 其后)
                :aspect performance))
        :ARG2 (s7dj / 定价-01
            :ARG0 (s7p3 / 产品
                :mod (s7k / 款
                    :mod (s7zx / 最新))
                :ARG1-of (s7zd / 针对-00
                    :ARG2 (s7pjs / 市场
                        :mod (s7pu / 普及))
                    :aspect state)
                :ARG1-of (s7id3 / identity-91
                    :ARG2 (s7q3 / product
                        :name (s7q3n / name :op1 "Quest" :op2 "3"))
                    :aspect state))
            :ARG1 (s7m3 / monetary-quantity
                :quant 500
                :unit (s7u3 / 美元))
            :aspect state)))
# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8xd / 下跌-01
        :ARG0 (s8sj / 股价
            :possessor (s8ap / company
                :name (s8an / name :op1 "苹果")))
        :source (s8hi / 高位
            :mod (s8dd / 当日)
            :quant (s8mo / monetary-quantity
                :quant 184
                :unit (s8uu / 美元)))
        :temporal (s8hou / 后
            :op1 (s8tui / 推出-01
                :ARG1 (s8v / product
                    :name (s8vn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8b / 报-01
        :ARG0 s8sj
        :ARG1 (s8mq / monetary-quantity
            :quant 179.58
            :unit (s8yy / 元))
        :temporal (s8sh / 收市-00
            :temporal (s8wd / date-entity
                :weekday (s8w / 星期一)))
        :aspect performance)
    :op3 (s8jd / 跌-01
        :ARG0 s8sj
        :ARG1 (s8pc / percentage-entity
            :value 0.8)
        :ARG2 (s8pd / 前一日)
        :mod (s8jiao / 较)
        :aspect performance))
# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9t / 投入-01
        :ARG0 (s9j / 巨擎
            :mod (s9kj / 科技)
            :ARG2-of (s9inc / include-91
                :ARG1 (s9a / and
                    :op1 (s9m / company
                        :name (s9mn / name :op1 "微软"))
                    :op2 (s9g / company
                        :name (s9gn / name :op1 "Google"))
                    :op3 (s9dd / 等))
                :aspect state))
        :ARG1 (s9jz / 竞逐-01
            :ARG1 (s9pf / 平台
                :mod (s9dl / 对话
                    :mod (s9rj / 人工智能)))
            :aspect process)
        :manner (s9lx / 陆续)
        :aspect activity)
    :ARG2 (s9fb / 发布-01
        :polarity -
        :ARG0 (s9ap / company
            :name (s9apn / name :op1 "苹果"))
        :ARG1 (s9cp / 产品
            :mod (s9xin / 新)
            :mod (s9xg / 相关))
        :place (s9dh / 大会
            :mod (s9kf / 开发商))
        :mod (s9jiu / 就)
        :aspect performance))
# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10sub / subtract-91
        :ARG1 (s10tui / 推出-01
            :ARG0 (s10ap / company
                :name (s10apn / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10in / 吋)
                :possessor (s10ma / 电脑
                    :mod (s10qb / 笔记本)
                    :mod (s10ge / 个人)
                    :mod (s10xx / 型
                        :mod (s10qq / 轻薄))
                    :ARG1-of (s10id0 / identity-91
                        :ARG2 (s10ptn / product
                            :name (s10mn / name :op1 "MacBook" :op2 "Air"))
                        :aspect state)))
            :mod (s10sh / 首次)
            :mod (s10hai / 还)
            :aspect performance)
        :ARG2 (s10gx / 更新-01
            :ARG1 (s10os / 操作系统
                :mod (s10pf / 平台)
                :mod (s10ge2 / 各个))
            :mod (s10nd / 年度)
            :aspect habitual))
    :op2 (s10rs / resemble-91
        :ARG1 s10v
        :ARG2 (s10ot / 产品
            :mod (s10oth / 其他)
            :mod (s10mac / Mac)
            :ARG1-of (s10fb2 / 发布-01
                :temporal (s10wd / date-entity
                    :weekday (s10w / 星期一))
                :mod (s10new / 新)
                :aspect performance))
        :aspect state)
    :op3 (s10cn / contrast-91
        :ARG1 (s10yf / 研发-01
            :ARG0 s10ap
            :ARG1 (s10pz / 处理器
                :mod (s10all / 全部))
            :mod (s10zz / 自主)
            :aspect performance)
        :ARG2 (s10tg / 提供-01
            :polarity -
            :ARG0 (s10it / company
                :name (s10itn / name :op1 "英特尔")
                :ARG1-of (s10idd / identity-91
                    :ARG2 (s10zz2 / 制造商
                        :mod (s10cpu / 处理器))
                    :aspect state))
            :ARG1 s10pz
            :aspect performance))
    :op4 (s10xc / 下挫-01
        :ARG0 (s10sj / 股价
            :possessor s10it)
        :ARG1 (s10pc / percentage-entity
            :value 4.6)
        :temporal (s10dr / 当日)
        :aspect performance))
# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1pr)
               (s1t :overlap s1i)
               (document-creation-time :before s2f)
               (s2d :overlap s2f)
               (present-reference :overlap s3s)
               (s3s :overlap s3cf)
               (s3s :overlap s3ex)
               (s3ex :overlap s3z)
               (present-reference :overlap s4y)
               (s4y :overlap s4c)
               (s4c :overlap s4t)
               (s4y :overlap s4l)
               (s4y :overlap s4o)
               (present-reference :overlap s5h)
               (s5h :overlap s5b)
               (s5b :overlap s5rs)
               (s5b :overlap s5rd)
               (s5b :overlap s5op)
               (document-creation-time :before s6z)
               (s6z :after s6shi)
               (s6z :overlap s6id)
               (document-creation-time :overlap s7z)
               (s7z :before s7gm)
               (s7yr :overlap s7gm)
               (s7z :before s7sell)
               (s7tui :overlap s7sell)
               (s7sell :after s7jj)
               (s7z :overlap s7dj)
               (s7dj :overlap s7zd)
               (s7z :overlap s7id)
               (s7z :overlap s7id3)
               (document-creation-time :before s8xd)
               (s8tui :after s8xd)
               (s8xd :overlap s8b)
               (s8xd :overlap s8jd)
               (s8b :overlap s8sh)
               (s8wd :overlap s8sh)
               (document-creation-time :before s9fb)
               (s9fb :overlap s9t)
               (s9t :overlap s9jz)
               (s9fb :overlap s9inc)
               (document-creation-time :before s10tui)
               (s10tui :overlap s10gx)
               (s10tui :overlap s10rs)
               (s10tui :overlap s10yf)
               (s10yf :overlap s10tg)
               (s10tui :overlap s10fb2)
               (s10wd :overlap s10fb2)
               (s10tui :overlap s10xc)
               (s10tui :overlap s10idd)
               (s10tui :overlap s10id0))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1i)
            (author :full-affirmative s1pr)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3cf)
            (author :full-affirmative s3ex)
            (author :neutral-affirmative s3z)
            (author :full-affirmative s4y)
            (author :neutral-affirmative s4c)
            (author :neutral-affirmative s4t)
            (author :neutral-affirmative s4l)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s5h)
            (author :full-affirmative s5b)
            (author :full-affirmative s5rs)
            (author :neutral-affirmative s5rd)
            (author :full-affirmative s5op)
            (author :full-affirmative s6z)
            (author :full-affirmative s6shi)
            (author :full-affirmative s6id)
            (author :full-affirmative s7z)
            (author :full-affirmative s7gm)
            (author :full-affirmative s7sell)
            (author :full-affirmative s7tui)
            (author :full-affirmative s7jj)
            (author :full-affirmative s7dj)
            (author :full-affirmative s7zd)
            (author :full-affirmative s7id)
            (author :full-affirmative s7id3)
            (author :full-affirmative s8xd)
            (author :full-affirmative s8tui)
            (author :full-affirmative s8b)
            (author :full-affirmative s8sh)
            (author :full-affirmative s8jd)
            (author :full-affirmative s9t)
            (author :full-affirmative s9jz)
            (author :full-negative s9fb)
            (author :full-affirmative s9inc)
            (author :full-affirmative s10tui)
            (author :full-affirmative s10gx)
            (author :full-affirmative s10fb2)
            (author :full-affirmative s10rs)
            (author :full-affirmative s10yf)
            (author :full-negative s10tg)
            (author :full-affirmative s10xc)
            (author :full-affirmative s10idd)
            (author :full-affirmative s10id0))
    :coref ((s1t :same-event s8tui)
            (s1d :same-entity s2v)
            (s2v :same-entity s3d)
            (s3d :same-entity s4h)
            (s4h :same-entity s5hm)
            (s5hm :same-entity s6d)
            (s6d :same-entity s8v)
            (s1p :same-entity s2p)
            (s2p :same-entity s4pc)
            (s4pc :same-entity s5ap)
            (s5ap :same-entity s6ap)
            (s6ap :same-entity s8ap)
            (s8ap :same-entity s9ap)
            (s9ap :same-entity s10ap)
            (s2u :same-entity s6us)
            (s6us :same-entity s7us))
    )

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / 装置
        :possessor s1c
        :ord (s1o / ordinal-entity :value 1)
        :mod (s1z / 增强)
        :mod (s1x / 现实)
        :ARG1-of (s1i / identity-91
            :ARG2 (s1v / product
                :name (s1vn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
            :aspect state)
        :ARG0-of (s1p / 定价-01
            :ARG1 (s1m / monetary-quantity
                :quant 3499
                :unit (s1y / 美元))
            :aspect state))
    :aspect performance)
# ::snt 2
# sentence level graph:
(s2p / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2v / product
        :name (s2vn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2e / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一)
            :timezone (s2z / 时间
                :mod (s2x / 西岸
                    :mod (s2y / 美国)))))
    :aspect performance)
# ::snt 3
# sentence level graph:
(s3c / and-contrast
    :op1 (s3a / and
        :op1 (s3s / 搭载-01
            :ARG0 (s3d / 显示器
                :mod (s3t / 头戴))
            :ARG1 (s3n / and
                :op1 (s3f2 / 传感器
                    :quant 5
                    :unit (s3g1 / 个))
                :op2 (s3j / 镜头
                    :quant 12
                    :unit (s3g2 / 个)))
            :aspect state)
        :op2 (s3p / 配置-01
            :ARG0 s3d
            :ARG1 (s3y / 荧幕
                :quant 1
                :unit (s3g3 / 面)
                :mod (s3f / 4K))
            :ARG2 (s3e / 眼睛
                :quant 2
                :unit (s3g4 / 个))
            :mod (s3g / 各)
            :aspect performance))
    :op2 (s3x / exist-91
        :ARG1 (s3m / 正面
            :possessor s3d)
        :ARG2 (s3r / 荧幕
            :quant 1
            :unit (s3g5 / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3eye / 眼部
                    :possessor (s3u / 用家))
                :aspect process))
        :aspect state))
# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / resemble-91
        :ARG1 (s4d / 头盔)
        :ARG2 (s4t / 传闻
            :temporal (s4e / 早前))
        :aspect state)
    :op2 (s4b / and
        :op1 (s4k / 控制-01
            :ARG1 s4d
            :manner (s4y / and
                :op1 (s4q / 眼球)
                :op2 (s4h / 手部)
                :op3 (s4v / 语音))
            :aspect process)
        :op2 (s4o / and
            :op1 (s4l / 连线-01
                :ARG0 s4d
                :aspect process)
            :op2 (s4op / 操作-01
                :ARG0 s4d
                :ARG1 (s4pc / 电脑
                    :possessor (s4c / company
                        :name (s4n / name :op1 "苹果"))
                    :mod (s4mac / product
                        :name (s4mn / name :op1 "Mac")))
                :aspect process))))
# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5y / 配有-01
        :ARG0 (s5d / 头盔)
        :ARG1 (s5p / 处理器
            :possessor (s5c / company
                :name (s5n / name :op1 "苹果"))
            :mod (s5m2 / product
                :name (s5m2n / name :op1 "M2")))
        :aspect state)
    :op2 (s5e / 表示-01
        :ARG0 s5c
        :ARG1 (s5k / 减少-01
            :ARG0 (s5r / 处理器
                :mod (s5r1 / product
                    :name (s5r1n / name :op1 "R1"))
                :ARG1-of (s5rd / 研发-01
                    :ARG0 s5c
                    :mod (s5zm / 专门)
                    :mod (s5xn / 新)
                    :aspect performance))
            :ARG1 (s5bu / 不适
                :experiencer (s5u / 用家)
                :temporal (s5sh / 时
                    :op1 (s5o / 操作-01
                        :ARG0 s5u
                        :aspect activity)))
            :aspect process)
        :aspect performance))
# ::snt 6
# sentence level graph:
(s6p / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6a / and
        :op1 (s6l / 上市-01
            :ARG0 (s6d / 显示器
                :mod (s6h / 头戴))
            :temporal (s6y / 明年
                :mod (s6z / 初))
            :place (s6u / country
                :name (s6un / name :op1 "美国"))
            :aspect process)
        :op2 (s6i / identity-91
            :ARG1 (s6pr / 价格)
            :ARG2 (s6m / monetary-quantity
                :quant 3499
                :unit (s6w / 美元))
            :aspect state))
    :aspect performance)
# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7d / 主导-01
        :ARG0 (s7m / company
            :name (s7mn / name :op1 "Meta")
            :ARG0-of (s7b / 收购-01
                :ARG1 (s7o / company
                    :name (s7on / name :op1 "Oculus"))
                :temporal (s7y / date-entity
                    :year 2014)
                :aspect performance))
        :ARG1 (s7mk / 市场
            :mod (s7hm / 头盔
                :mod (s7and / and
                    :op1 (s7vr / 现实
                        :mod (s7vx / 虚拟)
                        :mod (s7vs / string-entity :value "VR"))
                    :op2 (s7ar / 现实
                        :mod (s7ax / 增强)
                        :mod (s7as / string-entity :value "AR")))))
        :temporal (s7cu / 目前)
        :aspect state)
    :op2 (s7c / contrast-91
        :ARG1 (s7a / and
            :op1 (s7sell / 售卖-01
                :ARG0 (s7hx / 头盔
                    :possessor s7m
                    :mod (s7gd / 高端)
                    :mod (s7j / 级)
                    :ARG1-of (s7idn / identity-91
                        :ARG2 (s7q / product
                            :name (s7qn / name :op1 "Quest" :op2 "Pro"))
                        :aspect state))
                :ARG1 (s7m1 / monetary-quantity
                    :quant 1500
                    :unit (s7m1u / 美元))
                :temporal (s7ts / 时
                    :op1 (s7tui / 推出-01
                        :ARG1 s7hx
                        :place (s7us / country
                            :name (s7usn / name :op1 "美国"))
                        :mod (s7gg / 刚)
                        :aspect performance))
                :aspect performance)
            :op2 (s7jj / 降价-01
                :ARG1 s7hx
                :end-state (s7m2 / monetary-quantity
                    :quant 999
                    :unit (s7m2u / 美元))
                :temporal (s7qi / 其后)
                :aspect performance))
        :ARG2 (s7dj / 定价-01
            :ARG0 (s7pd / 产品
                :mod (s7zx / 最新)
                :mod (s7kn / 款)
                :ARG0-of (s7zd / 针对-01
                    :ARG1 (s7pm / 市场
                        :mod (s7pu / 普及))
                    :aspect state)
                :ARG1-of (s7pid / identity-91
                    :ARG2 (s7q3 / product
                        :name (s7q3n / name :op1 "Quest" :op2 "3"))
                    :aspect state))
            :ARG1 (s7m5 / monetary-quantity
                :quant 500
                :unit (s7m5u / 美元))
            :aspect state)))
# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 下跌-01
        :ARG0 (s8sp / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8hi / 高位
            :mod (s8dr / 当日)
            :quant (s8mq / monetary-quantity
                :quant 184
                :unit (s8mu / 美元)))
        :temporal (s8hou / 后
            :op1 (s8tui / 推出-01
                :ARG1 (s8v / product
                    :name (s8vn / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8bao / 报-01
        :ARG0 (s8sh / 收市-00
            :temporal (s8wd / date-entity
                :weekday (s8wk / 星期一))
            :aspect performance)
        :ARG1 (s8price / monetary-quantity
            :quant 179.58
            :unit (s8yuan / 元))
        :aspect performance)
    :op3 (s8kd / 跌-01
        :ARG0 s8sp
        :ARG1 (s8pc / percentage-entity
            :value 0.8)
        :ARG2 (s8pd / 前一日)
        :aspect performance))
# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9jt / 投入-01
        :ARG0 (s9g / 巨擎
            :mod (s9ke / 科技)
            :ARG2-of (s9inc / include-91
                :ARG1 (s9and / and
                    :op1 (s9ms / company
                        :name (s9msn / name :op1 "微软"))
                    :op2 (s9go / company
                        :name (s9gn / name :op1 "Google"))
                    :op3 (s9dy / 等))
                :aspect state))
        :ARG1 (s9jz / 竞逐-01
            :ARG1 (s9pf / 平台
                :mod (s9dh / 对话)
                :mod (s9ai / 智能
                    :mod (s9rg / 人工)))
            :aspect activity)
        :manner (s9ll / 陆续)
        :aspect activity)
    :ARG2 (s9fb / 发布-01
        :ARG0 (s9ap / company
            :name (s9apn / name :op1 "苹果"))
        :ARG1 (s9np / 产品
            :mod (s9xin / 新)
            :mod (s9xg / 相关))
        :place (s9conf / 大会
            :mod (s9kf / 开发商))
        :polarity -
        :aspect performance))
# ::snt 10
# sentence level graph:
(s10m / multi-sentence
    :snt1 (s10sub / subtract-91
        :ARG1 (s10t / 推出-01
            :ARG0 (s10c / company
                :name (s10n / name :op1 "苹果"))
            :ARG1 (s10v / 版本
                :quant 15
                :unit (s10in / 吋)
                :possessor (s10mba / product
                    :name (s10mn / name :op1 "MacBook" :op2 "Air")
                    :mod (s10lt / 轻薄)
                    :mod (s10px / 个人)
                    :mod (s10ntb / 笔记本)))
            :mod (s10sc / 首次)
            :mod (s10hai / 还)
            :aspect performance)
        :ARG2 (s10ud / 更新-01
            :ARG1 (s10os / 操作系统
                :mod (s10pl / 平台)
                :mod (s10dq / 各个))
            :mod (s10nd / 年度)
            :aspect performance))
    :snt2 (s10a / and
        :op1 (s10rs / resemble-91
            :ARG1 (s10nv / product
                :mod (s10nw / 新)
                :name (s10nvn / name :op1 "MacBook" :op2 "Air"))
            :ARG2 (s10mp / 产品
                :mod (s10mac / product
                    :name (s10macn / name :op1 "Mac"))
                :mod (s10other / 其他)
                :ARG1-of (s10fb / 发布-01
                    :temporal (s10wd / date-entity
                        :weekday (s10wk / 星期一))
                    :mod (s10nw2 / 新)
                    :aspect performance))
            :aspect state)
        :op2 (s10io / instead-of-91
            :ARG1 (s10yf / 研发-01
                :ARG0 s10c
                :ARG1 (s10cpu / 处理器
                    :mod (s10all / 全部))
                :manner (s10zz / 自主)
                :aspect performance)
            :ARG2 (s10tg / 提供-01
                :ARG0 (s10in / company
                    :name (s10inn / name :op1 "英特尔")
                    :ARG1-of (s10idn / identity-91
                        :ARG2 (s10zc / 制造商
                            :mod (s10cpu2 / 处理器))
                        :aspect state))
                :ARG1 s10cpu
                :aspect performance))
        :op3 (s10xi / 下挫-01
            :ARG0 (s10sh / 股价
                :possessor s10in)
            :ARG1 (s10pc / percentage-entity
                :value 4.6)
            :temporal (s10dd / 当日)
            :aspect performance)))
# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
        (s1t :overlap s1p)
        (s1t :overlap s1i)
        (document-creation-time :before s2d)
        (s2d :overlap s2p)
        (present-reference :overlap s3s)
        (s3s :overlap s3p)
        (s3s :overlap s3x)
        (s3x :overlap s3z)
        (present-reference :overlap s4x)
        (s4x :overlap s4k)
        (s4k :overlap s4l)
        (s4l :overlap s4op)
        (document-creation-time :before s5e)
        (s5e :overlap s5y)
        (s5e :overlap s5k)
        (s5k :overlap s5rd)
        (present-reference :overlap s5o)
        (document-creation-time :before s6p)
        (s6p :overlap s6i)
        (document-creation-time :after s6y)
        (s6y :overlap s6l)
        (document-creation-time :before s7sell)
        (s7sell :overlap s7tui)
        (s7sell :after s7jj)
        (present-reference :overlap s7d)
        (s7y :overlap s7b)
        (document-creation-time :before s7y)
        (present-reference :overlap s7dj)
        (present-reference :overlap s7idn)
        (present-reference :overlap s7pid)
        (present-reference :overlap s7zd)
        (document-creation-time :before s8tui)
        (s8tui :after s8x)
        (s8x :overlap s8bao)
        (s8x :overlap s8kd)
        (document-creation-time :before s8wd)
        (s8wd :overlap s8sh)
        (document-creation-time :before s9fb)
        (s9fb :overlap s9jt)
        (s9jt :overlap s9jz)
        (present-reference :overlap s9inc)
        (document-creation-time :before s10t)
        (s10t :overlap s10ud)
        (present-reference :overlap s10rs)
        (document-creation-time :before s10wd)
        (s10wd :overlap s10fb)
        (present-reference :overlap s10yf)
        (s10yf :overlap s10tg)
        (document-creation-time :before s10dd)
        (s10dd :overlap s10xi)
        (present-reference :overlap s10idn))
    :modal ((root :modal author)
        (author :full-affirmative s1t)
        (author :full-affirmative s1p)
        (author :full-affirmative s1i)
        (author :full-affirmative s2p)
        (author :full-affirmative s3s)
        (author :full-affirmative s3p)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3z)
        (author :full-affirmative s4x)
        (author :neutral-affirmative s4k)
        (author :neutral-affirmative s4l)
        (author :neutral-affirmative s4op)
        (author :full-affirmative s5y)
        (author :full-affirmative s5e)
        (author :neutral-affirmative s5k)
        (author :full-affirmative s5rd)
        (author :full-affirmative s5o)
        (author :full-affirmative s6p)
        (author :full-affirmative s6l)
        (author :full-affirmative s6i)
        (author :full-affirmative s7d)
        (author :full-affirmative s7b)
        (author :full-affirmative s7sell)
        (author :full-affirmative s7tui)
        (author :full-affirmative s7jj)
        (author :full-affirmative s7dj)
        (author :full-affirmative s7idn)
        (author :full-affirmative s7pid)
        (author :full-affirmative s7zd)
        (author :full-affirmative s8tui)
        (author :full-affirmative s8x)
        (author :full-affirmative s8bao)
        (author :full-affirmative s8sh)
        (author :full-affirmative s8kd)
        (author :full-affirmative s9jt)
        (author :full-affirmative s9jz)
        (author :full-affirmative s9inc)
        (author :full-negative s9fb)
        (author :full-affirmative s10t)
        (author :full-affirmative s10ud)
        (author :full-affirmative s10rs)
        (author :full-affirmative s10fb)
        (author :full-affirmative s10yf)
        (author :full-affirmative s10tg)
        (author :full-affirmative s10xi)
        (author :full-affirmative s10idn))
    :coref ((s1c :same-entity s2c)
        (s2c :same-entity s4c)
        (s4c :same-entity s5c)
        (s5c :same-entity s6c)
        (s6c :same-entity s8c)
        (s8c :same-entity s9ap)
        (s9ap :same-entity s10c)
        (s1v :same-entity s2v)
        (s2v :same-entity s3d)
        (s3d :same-entity s4d)
        (s4d :same-entity s5d)
        (s5d :same-entity s6d)
        (s6d :same-entity s8v)
        (s3u :same-entity s5u)
        (s1t :same-event s2p)
        (s2p :same-event s8tui)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name
            :op1 "苹果"))
    :ARG1 (s1x3 / 装置
        :mod (s1x4 / 增强
            :mod (s1x5 / 现实))
        :mod (s1x6 / 首款)
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1p2 / product
                :name (s1n2 / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1x7 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 发布-01
    :ARG0 (s2x2 / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2x3 / product
        :name (s2n2 / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2x4 / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :timezone (s2x5 / 西岸
            :part-of (s2x6 / 美国)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a3 / and
    :op1 (s4x3 / 相同-01
        :ARG1 (s4x / 传闻
            :mod (s4x14 / 早前))
        :aspect state)
    :op2 (s4x15 / 控制-01
        :ARG1 (s4x17 / 头盔)
        :manner-of (s4x6 / 透过
            :ARG1 (s4a / and
                :op1 (s4x9 / 眼球)
                :op2 (s4x8 / 手部)
                :op3 (s4x5 / 语音)))
        :aspect state)
    :op3 (s4a4 / and
        :op1 (s4x16 / 连线-01
            :ARG1 (s4p / product
                :name (s4n3 / name
                    :op1 "Mac"
                    :op2 "电脑")
                :possessor (s4c / company
                    :name (s4n / name
                        :op1 "苹果")))
            :aspect state)
        :op2 (s4x18 / 操作-01
            :ARG1 s4p
            :instrument (s4s / s4x17)
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x19 / 配有-01
        :ARG1 (s5x15 / 头盔)
        :ARG2 (s5p / product
            :name (s5n2 / name
                :op1 "M2"
                :op2 "处理器")
            :possessor-of (s5c / company
                :name (s5n / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5x3 / 表示-01
        :ARG0 (s5x4 / 公司)
        :ARG1 (s5x / 减少-01
            :ARG0 (s5p2 / product
                :name (s5n3 / name
                    :op1 "R1"
                    :op2 "处理器")
                :ARG1-of (s5x10 / 研发
                    :ARG0 s5x4
                    :mod (s5x11 / 专门)
                    :mod (s5x9 / 新)
                    :aspect performance))
            :ARG1 (s5x2 / 不适
                :temporal (s5x5 / 时
                    :op1 (s5x12 / 操作-01
                        :ARG0 (s5x8 / 用家))))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x6 / 指-02
    :ARG0 (s6c3 / company
        :name (s6n2 / name
            :op1 "苹果"))
    :ARG1 (s6x7 / 上市-01
        :ARG0 (s6x2 / 显示器
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :unit (s6x4 / 美元)
                    :quant 3499))
            :mod (s6x5 / 头戴))
        :place (s6c / country
            :name (s6n / name
                :op1 "美国"))
        :aspect performance
        :temporal (s6x / 初
            :op1 (s6x3 / 明年)))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name
                :op1 "Meta")
            :ARG0-of (s7x / 收购-01
                :ARG1 (s7c3 / company
                    :name (s7n6 / name
                        :op1 "Oculus"))
                :time (s7t / time
                    :year 2014)
                :aspect performance))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔
                :mod (s7a4 / and
                    :op1 (s7x8 / 现实
                        :mod (s7x9 / 虚拟)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7p / product
                                :name (s7n7 / name
                                    :op1 "VR"))))
                    :op2 (s7x10 / 现实
                        :mod (s7x11 / 增强)
                        :ARG1-of (s7i3 / identity-91
                            :ARG2 (s7p2 / product
                                :name (s7n8 / name
                                    :op1 "AR")))))))
        :aspect performance
        :temporal (s7x12 / 目前))
    :op2 (s7s / 售卖-01
        :ARG0 s7c
        :ARG1 (s7h2 / 头盔
            :mod (s7n2 / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g / 高端)
            :mod (s7l / 级))
        :place (s7c2 / country
            :name (s7n3 / name
                :op1 "美国"))
        :value (s7m2 / money-quantity
            :quant 1500
            :unit "美元")
        :aspect performance
        :temporal (s7x13 / 时
            :op1 (s7x2 / 推出-01
                :ARG1 s7h2
                :mod (s7x3 / 刚))))
    :op3 (s7r / 降价-01
        :ARG1 s7h2
        :value (s7m3 / money-quantity
            :quant 999
            :unit "美元")
        :aspect performance
        :temporal (s7x4 / 后
            :op1 "其"))
    :op4 (s7p3 / 定价-01
        :ARG1 (s7h3 / 头盔
            :mod (s7n4 / name
                :op1 "Quest"
                :op2 3)
            :mod (s7n5 / 最新款)
            :mod (s7p4 / 产品)
            :ARG0-of (s7x5 / 针对-01
                :ARG1 (s7x7 / 市场
                    :mod (s7x6 / 普及))
                :aspect state))
        :value (s7m4 / money-quantity
            :quant 500
            :unit "美元")
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 下跌-01
    :ARG1 (s8x3 / 股价
        :possessor-of (s8c / company
            :name (s8n2 / name
                :op1 "苹果"))
        :mod (s8x4 / 高位
            :quant 184
            :unit (s8u / 美元)
            :temporal (s8d / 当日))
        :ARG0-of (s8x9 / 跌-01
            :ARG1 (s8p2 / percentage-entity
                :value 0.8)
            :temporal (s8x10 / 较前一日)
            :aspect performance))
    :ARG2 (s8x5 / 报-01
        :ARG1 s8x3
        :ARG2 (s8m / money-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8x8 / 收市
            :weekday (s8x7 / 星期一))
        :aspect state)
    :temporal (s8x2 / 后
        :op1 (s8x11 / 推出-01
            :ARG1 (s8p / product
                :name (s8n / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 推出-01
        :ARG0 (s10x2 / company
            :name (s10n / name
                :op1 "苹果"))
        :ARG1 (s10x3 / 电脑
            :name (s10n2 / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10x4 / 笔记本
                :mod (s10x5 / 个人)
                :mod (s10x6 / 轻薄型))
            :possessor-of (s10x7 / 版本
                :unit (s10x8 / 吋)
                :quant 15))
        :ordinal-entity (s10x9 / 首次)
        :condition (s10x10 / 除开-01
            :ARG1 (s10x11 / 更新-01
                :ARG1 (s10x12 / 系统
                    :mod (s10x13 / 操作
                        :mod (s10x14 / 平台
                            :mod (s10x15 / 各个))))
                :aspect habitual
                :mod (s10x16 / 年度)))
        :aspect performance)
    :op2 (s10x17 / 研发-01
        :ARG0 s10x2
        :ARG1 (s10x18 / 处理器
            :mod (s10x19 / 全部)
            :ARG1-of (s10x37 / 一样-02
                :ARG1 (s10x20 / 产品
                    :mod (s10m / mac)
                    :mod (s10x24 / 其他)
                    :aspect performance
                    :ARG1-of (s10x22 / 发布-01
                        :weekday (s10x23 / 星期一)
                        :mod (s10x21 / 新)
                        :aspect performance))
                :aspect state)
            :possessor (s10p / product
                :name (s10n5 / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :mod (s10x28 / 自主)
        :aspect habitual)
    :op3 (s10b / but-91
        :ARG2 (s10x25 / 提供-01
            :ARG0 (s10x26 / 制造商
                :name (s10n3 / name
                    :op1 "英特尔")
                :mod (s10x27 / 处理器))
            :ARG1 s10x18
            :aspect state))
    :op4 (s10x33 / 下挫-01
        :ARG0 (s10x34 / 股价
            :possessor (s10c / company
                :name (s10n4 / name
                    :op1 "英特尔")))
        :ARG1 (s10p2 / percentage-entity
            :value 4.6)
        :day (s10x36 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :before s1x7)
        (document-creation-time :before s2x)
        (s3x :overlap s3x8)
        (s3x :overlap s3h)
        (present-reference :overlap s3x16)
        (present-reference :contained s3x)
        (s4x15 :overlap s4x16)
        (s4x16 :overlap s4x18)
        (document-creation-time :before s4x3)
        (s5x19 :after s5x3)
        (document-creation-time :before s5x10)
        (s5x10 :before s5x2)
        (present-reference :overlap s5x)
        (document-creation-time :before s6x6)
        (s6x6 :after s6x7)
        (s7d :before s7s)
        (s7s :after s7r)
        (s7s :after s7p3)
        (s7x12 :after s7x13)
        (s7c :contained s7x12)
        (document-creation-time :before s7x)
        (s7x2 :after s7r)
        (document-creation-time :before s7x5)
        (s8x :before s8x9)
        (s8x :after s8x5)
        (s8x2 :after s8x)
        (document-creation-time :before s8x11)
        (s8x :after s8x11)
        (s9x :overlap s9x10)
        (document-creation-time :before s9x)
        (s10x :overlap s10x22)
        (s10x :after s10x17)
        (s10x :overlap s10x33)
        (document-creation-time :before s10x)
        (s10x11 :after s10x)
        (s10x17 :after s10x33))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x7)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3h)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x15)
        (author :neutral-affirmative s4x16)
        (author :neutral-affirmative s4x18)
        (author :full-affirmative s4x15)
        (root :modal author)
        (author :full-affirmative s5x19)
        (author :full-affirmative s5x10)
        (author :partial-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x19)
        (root :modal author)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x6)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7d)
        (author :full-affirmative s7s)
        (author :full-affirmative s7r)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7p3)
        (author :full-affirmative s7d)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-negative s9x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x10)
        (author :full-affirmative s9x)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x33)
        (author :full-negative s10x25)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x37)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17))
    :coref ((s1p2 :same-entity s4x17)))

### Differences between run 1 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; 装置 :mod 首款; 首款; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: 装置 :mod 公司; 公司; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 款; 款; 装置 :mod 现实; 现实 :mod 增强; identity-91 :aspect state; 定价-01 :ARG0 装置; 定价-01; 定价-01 :ARG1 monetary-quantity; 定价-01 :aspect state
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :timezone 时间; 时间; 时间 :mod 西岸; 西岸 :mod country; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :aspect state; 配置-01 :mod 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: contrast-91; contrast-91 :ARG1 and; 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :affectee 眼睛; 眼睛 :mod 各; 配置-01 :aspect performance; contrast-91 :ARG2 exist-91; exist-91; exist-91 :ARG1 正面; 正面 :possessor 显示器; exist-91 :ARG2 荧幕; 展示-01 :ARG0 荧幕 ... (3 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01; 相同-01 :ARG1 传闻; 传闻 :mod 早前; 相同-01 :aspect state; and :op2 控制-01; 控制-01 :ARG1 头盔; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; 控制-01 :aspect state; and :op3 and; 连线-01 :ARG1 product; name :op2 "电脑" ... (6 more)
  you have, the gold does not: and :op1 相同-00; 相同-00; 相同-00 :ARG1 控制-01; 控制-01 :ARG0 头盔; 控制-01 :manner 透过-01; 透过-01; 透过-01 :ARG0 头盔; 透过-01 :ARG1 and; 透过-01 :aspect process; 控制-01 :aspect process; 相同-00 :ARG2 传闻; 传闻 :temporal 早前; 相同-00 :aspect state; and :op2 and ... (9 more)
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: and :op1 配有-01; 配有-01; 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; product; product :name name; name :op1 "M2"; name :op2 "处理器"; company :possessor product; name; 配有-01 :aspect state; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product ... (13 more)
  you have, the gold does not: and :op1 have-91; have-91; have-91 :ARG1 头盔; have-91 :ARG2 处理器; 处理器; 处理器 :mod M2; M2; 处理器 :possessor company; have-91 :aspect state; 表示-01 :ARG0 company; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod R1; R1 ... (9 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: and; and :op1 指-02; 初 :mod 明年; 上市-01 :mod 会; 会; 上市-01 :aspect process; 指-02 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 头盔 :mod name; 头盔 :mod 高端; 售卖-01 :place country; name; 售卖-01 :value money-quantity ... (29 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 现实 :mod AR; AR; 主导-01 :aspect state; and :op2 contrast-91; contrast-91; contrast-91 :ARG1 and; and; and :op1 售卖-01; 级 :mod 高端 ... (38 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 高位 :temporal 当日; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (5 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; 高位 :mod 当日; 高位 :quant monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :ARG0 股价; 报-01 :ARG1 monetary-quantity ... (14 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: 巨擎 :example and; 平台 :mod 智能; 智能; 智能 :mod 人工; 人工; 投入-01 :mod 陆续; 投入-01 :aspect performance; 发布-01 :temporal 就
  you have, the gold does not: include-91 :ARG2 巨擎; include-91; include-91 :ARG1 and; and :op3 等; 等; include-91 :aspect state; 对话 :mod 人工智能; 人工智能; 竞逐-01 :aspect process; 投入-01 :manner 陆续; 投入-01 :aspect activity; 发布-01 :mod 就
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: and :op1 推出-01; 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 推出-01 :ordinal-entity 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统; 系统 :mod 操作; 操作 ... (25 more)
  you have, the gold does not: and :op1 subtract-91; subtract-91; subtract-91 :ARG1 推出-01; 推出-01 :ARG1 版本; 电脑 :mod 个人; 电脑 :mod 型; 型; 型 :mod 轻薄; 轻薄; identity-91 :ARG1 电脑; identity-91; identity-91 :ARG2 product; identity-91 :aspect state; 推出-01 :mod 首次 ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 指-02(s6)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)) ... (22 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (推出-01(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 定价-01(s1)); (date-entity(s2) :overlap 发布-01(s2)); (装置(s1) :same-entity product(s2)); (company(s1) :same-entity company(s2)); (present-reference :overlap 搭载-01(s3)); (搭载-01(s3) :overlap exist-91(s3)); (exist-91(s3) :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (present-reference :overlap 相同-00(s4)); (相同-00(s4) :overlap 控制-01(s4)); (控制-01(s4) :overlap 透过-01(s4)); (相同-00(s4) :overlap 连线-01(s4)); (相同-00(s4) :overlap 操作-01(s4)); (author :full-affirmative 相同-00(s4)); (author :neutral-affirmative 控制-01(s4)); (author :neutral-affirmative 透过-01(s4)); (显示器(s3) :same-entity 头盔(s4)); (company(s2) :same-entity company(s4)); (present-reference :overlap have-91(s5)); (have-91(s5) :overlap 表示-01(s5)); (表示-01(s5) :overlap 研发-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (表示-01(s5) :overlap 操作-01(s5)) ... (54 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 增强 :mod 现实; 装置 :mod 首款; 首款; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: 装置 :possessor company; 装置 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 装置 :mod 现实; identity-91 :aspect state; 定价-01 :ARG0 装置; 定价-01; 定价-01 :ARG1 monetary-quantity; 定价-01 :aspect state
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸
  you have, the gold does not: date-entity :timezone 时间; 时间; 时间 :mod 西岸; 西岸 :mod 美国
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :aspect state; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: and-contrast; and-contrast :op1 and; 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; 配置-01 :aspect performance; and-contrast :op2 exist-91; exist-91; exist-91 :ARG1 正面; 正面 :possessor 显示器; exist-91 :ARG2 荧幕; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家 ... (2 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01; 相同-01 :ARG1 传闻; 传闻 :mod 早前; 相同-01 :aspect state; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; 控制-01 :aspect state; and :op3 and; 连线-01 :ARG1 product; name :op2 "电脑"; product :possessor company ... (5 more)
  you have, the gold does not: and :op1 resemble-91; resemble-91; resemble-91 :ARG1 头盔; resemble-91 :ARG2 传闻; 传闻 :temporal 早前; resemble-91 :aspect state; and :op2 and; and :op1 控制-01; 控制-01 :manner and; 控制-01 :aspect process; and :op2 and; and; 连线-01 :ARG0 头盔; 连线-01 :aspect process ... (6 more)
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; name :op2 "处理器"; company :possessor product; 表示-01 :ARG0 公司; 公司; 减少-01 :ARG0 product; name :op2 "处理器"; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance ... (2 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 处理器; 处理器; 处理器 :possessor company; 处理器 :mod product; 表示-01 :ARG0 company; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod product; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :ARG0 company; 研发-01 :mod 专门; 研发-01 :mod 新 ... (5 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 上市-01 :temporal 初; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 上市-01 :temporal 明年; 明年 :mod 初; 上市-01 :aspect process; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 售卖-01 :ARG0 company; 售卖-01 :ARG1 头盔; 头盔 :mod name; 售卖-01 :place country; name ... (27 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod string-entity; string-entity; string-entity :value "VR"; 现实 :mod string-entity; string-entity; string-entity :value "AR"; 主导-01 :aspect state; and :op2 contrast-91; contrast-91; contrast-91 :ARG1 and; and ... (36 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 高位 :temporal 当日; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (5 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; 高位 :mod 当日; 高位 :quant monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :ARG0 收市-00; 收市-00 ... (12 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: 巨擎 :example and; 投入-01 :mod 陆续; 投入-01 :aspect performance; 发布-01 :temporal 就; 就
  you have, the gold does not: include-91 :ARG2 巨擎; include-91; include-91 :ARG1 and; and :op3 等; 等; include-91 :aspect state; 竞逐-01 :aspect activity; 投入-01 :manner 陆续; 投入-01 :aspect activity
Sentence 10: your graph is missing or cannot be read.
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)) ... (28 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (推出-01(s1) :overlap identity-91(s1)); (author :full-affirmative 定价-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (推出-01(s1) :same-event 发布-01(s2)); (present-reference :overlap 搭载-01(s3)); (搭载-01(s3) :overlap exist-91(s3)); (exist-91(s3) :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (present-reference :overlap resemble-91(s4)); (resemble-91(s4) :overlap 控制-01(s4)); (author :full-affirmative resemble-91(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :before 表示-01(s5)); (表示-01(s5) :overlap 配有-01(s5)); (表示-01(s5) :overlap 减少-01(s5)); (减少-01(s5) :overlap 研发-01(s5)); (present-reference :overlap 操作-01(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)) ... (58 more)

## Practice document 3 (zh-t0010)

The document, one sentence per line: the sentence number, a tab, its words.

1	2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
2	此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。
3	本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。
4	在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “ 彩礼 ” 。
5	彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。
6	不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。
7	但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。
8	这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50 万元 彩礼 钱 ， 否则 拒绝 男女 双方 结婚 的 情况 。
9	中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央 一号 文件 ， 其中 就 有 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
10	“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 、 大操大办 等 重点 领域 突出 问题 专项 治理 。 推进 农村 丧葬 习俗 改革 。 ” —— 中共 中央 国务院 关于 做好 2023 年 全面 推进 乡村 振兴 重点 工作 的 意见
11	此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 承诺书 ， 以 抵制 “ 天价 彩礼 ” 。
12	但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存在 的 重男轻女 思想 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1p / 发布-01
    :ARG0 (s1g / government-organization
        :mod (s1c / country
            :name (s1n / name
                :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1z / 中央)
        :ord (s1y / ordinal-entity
            :value 1)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1x / 乡村)
                :mod (s1x2 / 振兴))
            :aspect performance)
        :ARG0-of (s1t / 提及-01
            :mod (s1qz / 其中)
            :ARG1 (s1ik / 整治-01
                :ARG1 (s1wt / 问题
                    :mod (s1nc / 农村)
                    :topic (s1cl / 彩礼
                        :mod (s1tj / 天价)))
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity
        :year 2023
        :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2p / 发布-01
    :mod (s2a / 也)
    :ARG0 (s2g / 政府
        :mod (s2di / 地方)
        :mod (s2bf / 部分))
    :ARG1 (s2w / 文件
        :ARG0-of (s2j / 禁止-01
            :ARG1 (s2sh / 收取-01
                :ARG1 (s2cl / 彩礼
                    :mod (s2tj / 天价))
                :aspect process)
            :aspect state)
        :ARG0-of (s2y / 要求-01
            :ARG2 (s2bq / 摒弃-01
                :ARG1 (s2xs / 习俗
                    :mod (s2zz / 这种)
                    :ARG1-of (s2lh / 落后-00
                        :aspect state))
                :aspect process)
            :aspect performance))
    :temporal (s2c / 此前)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3j / 记者
        :mod (s3w / publication
            :name (s3nn / name
                :op1 "维基"
                :op2 "新闻")))
    :ARG1 (s3you / 您
        :refer-person 2nd
        :refer-number singular)
    :ARG2 (s3l / 了解-01
        :ARG0 s3you
        :ARG1 (s3q / 情况
            :mod (s3sj / 实际)
            :topic (s3cl / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect activity)
    :topic (s3t / 专题
        :mod (s3xw / 新闻)
        :mod (s3b / 本期))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4cw / 称为-01
    :ARG1 (s4x / 习俗
        :quant 1
        :unit (s4zu / 种)
        :ARG2-of (s4e / exist-91
            :ARG1 (s4m / 民间
                :part-of (s4c / country
                    :name (s4n / name
                        :op1 "中国")))
            :aspect state)
        :topic (s4g / 给予-01
            :ARG0 (s4xl / 新郎)
            :ARG1 (s4or / or
                :op1 (s4cc / 财产
                    :mod (s4yb / 一部分))
                :op2 (s4sh / 首饰))
            :ARG2 (s4xn / 新娘)
            :purpose (s4zz / 作为-01
                :ARG1 s4or
                :ARG2 (s4pl / 聘礼
                    :mod (s4j / 结婚-01
                        :ARG0 (s4nv / 男女
                            :refer-number plural)
                        :aspect habitual))
                :aspect process)
            :temporal (s4t / 时
                :op1 s4j)
            :aspect habitual))
    :ARG2 (s4cl / 彩礼)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5w / 交还-01
    :ARG1 (s5cl / 彩礼)
    :ARG2 (s5fq / 夫妻
        :quant (s5er / 二)
        :unit (s5ru / 人))
    :temporal (s5hn / 后
        :op1 (s5hh / 婚))
    :mod (s5tk / 通常)
    :purpose (s5y / 用于-01
        :ARG1 s5cl
        :ARG2 (s5gz / 购置-01
            :ARG1 (s5or / or
                :op1 (s5jj / 家具)
                :op2 (s5yp / 用品
                    :mod (s5sh / 生活)))
            :aspect process)
        :aspect process)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6yy / 一样-01
        :polarity -
        :ARG0 (s6cl / 彩礼
            :possessor (s6dq / 地区
                :ARG1-of (s6bt / 不同-01
                    :aspect state)))
        :mod (s6tk / 通常)
        :aspect state)
    :op2 (s6jd / 决定-01
        :ARG0 (s6nf / 女方)
        :ARG1 (s6je / 金额)
        :manner (s6sh / 视-01
            :ARG0 s6nf
            :ARG1 (s6tj / 条件
                :possessor (s6nm / 男方))
            :aspect process)
        :temporal (s6qq / 前
            :op1 (s6jh / 结婚-01
                :aspect habitual))
        :mod (s6ye / 也)
        :aspect performance)
    :op3 (s6cx / 出现-01
        :ARG0 (s6dq2 / 地区
            :mod (s6bf / 大部分)
            :part-of (s6c2 / country
                :name (s6n / name
                    :op1 "中国")))
        :ARG1 (s6xs / 习俗
            :mod (s6zz / 这种))
        :mod (s6jj / 均)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / have-reason-91
    :ARG1 (s7h / 困难-01
        :ARG1 (s7jh / 结婚-01
            :place (s7c / country
                :name (s7n / name
                    :op1 "中国"))
            :aspect habitual)
        :degree (s7jz / 极为)
        :aspect state)
    :ARG2 (s7and / and
        :op1 (s7cx / 出现-01
            :ARG0 s7c
            :ARG1 (s7xc / 现象
                :ARG1-of (s7wx / 萎缩-02
                    :ARG0 (s7rk / 人口)
                    :aspect process))
            :aspect performance)
        :op2 (s7ju / 均匀-01
            :polarity -
            :ARG0 (s7bl / 比例
                :mod (s7nv / 男女))
            :aspect state))
    :mod (s7b / 但)
    :temporal (s7jn / 近年))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8p / 促使-01
        :ARG0 (s8qk / 情况
            :mod (s8zx / 这些))
        :ARG1 (s8fy / 费用
            :mod (s8cl / 彩礼))
        :ARG2 (s8bs / 飙升-01
            :ARG0 s8fy
            :aspect performance)
        :aspect performance)
    :op2 (s8dd / 达到-01
        :ARG0 (s8ccl / 彩礼
            :mod (s8pj / 平均)
            :possessor (s8dq / 地区
                :mod (s8bf / 部分)))
        :ARG1 (s8mq / monetary-quantity
            :quant 140000
            :unit (s8yu / 元)
            :ARG0-of (s8jr / 惊人-01
                :aspect state))
        :aspect performance)
    :op3 (s8cx / 出现-01
        :mod (s8sh / 甚至)
        :ARG1 (s8qk2 / 情况
            :topic (s8rq / and
                :op1 (s8yq / 要求-01
                    :ARG0 (s8jf / 家属
                        :mod (s8nf / 女方))
                    :ARG1 (s8nm / 男方)
                    :ARG2 (s8gy / 给予-01
                        :ARG0 s8nm
                        :ARG1 (s8cq / monetary-quantity
                            :quant (s8at / 至少
                                :op1 500000)
                            :unit (s8yu2 / 元)
                            :mod (s8cl2 / 彩礼))
                        :aspect process)
                    :aspect performance)
                :op2 (s8jj / 拒绝-01
                    :ARG0 s8jf
                    :mod (s8ff / 否则)
                    :ARG1 (s8jh / 结婚-01
                        :ARG0 (s8sf / 双方
                            :mod (s8nan / 男女))
                        :aspect process)
                    :aspect process)))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9v / 视-01
        :ARG0 (s9gov / government-organization
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9cl / 彩礼)
        :ARG2 (s9ln / 陋习)
        :aspect state)
    :op2 (s9kq / 开始-01
        :ARG1 (s9zl / 治理-01
            :ARG0 s9gov
            :manner (s9zb / 逐步)
            :aspect process)
        :temporal (s9h / 后
            :op1 (s9jr / 进入-01
                :ARG1 (s9y / date-entity
                    :year 2000)
                :aspect performance))
        :mod (s9bn / 便)
        :aspect performance)
    :op3 (s9fb / 发布-01
        :ARG0 s9gov
        :ARG1 (s9w / 文件
            :mod (s9zh / 中央)
            :ord (s9yi / ordinal-entity
                :value 1)
            :ARG0-of (s9t / 提及-01
                :mod (s9qz / 其中)
                :mod (s9jiu / 就)
                :ARG1 (s9ik / 整治-01
                    :ARG1 (s9wt / 问题
                        :mod (s9tj / 天价)
                        :mod (s9nc / 农村)
                        :topic s9cl)
                    :aspect process)
                :aspect performance))
        :temporal (s9d / date-entity
            :year 2023
            :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10cit / cite-91
    :ARG1 (s10pub / publication
        :ARG0 (s10org / government-organization
            :name (s10on / name
                :op1 "中共"
                :op2 "中央"
                :op3 "国务院"))
        :mod (s10yj / 意见)
        :topic (s10gz / 工作
            :mod (s10qy / 全面)
            :mod (s10xc2 / 乡村)
            :mod (s10zx / 振兴)
            :mod (s10zd / 重点)
            :temporal (s10y / date-entity
                :year 2023)))
    :ARG2 (s10a / and
        :op1 (s10j / 健全-01
            :ARG1 (s10t / 体系
                :mod (s10tz / 治理
                    :mod (s10xc / 乡村))
                :ARG1-of (s10ld / 领导-01
                    :ARG0 (s10dz / 党组织)
                    :aspect state))
            :aspect process)
        :op2 (s10jj / 加强-01
            :ARG1 (s10wm / 建设
                :mod (s10jm / 文明
                    :mod (s10jt / 精神
                        :mod (s10nc / 农村))))
            :aspect process)
        :op3 (s10dg / 带头-01
            :ARG0 (s10dy / and
                :op1 (s10dyp / 党员)
                :op2 (s10gb / 干部))
            :ARG1 (s10sf / 示范-01
                :ARG0 s10dy
                :aspect process)
            :aspect process)
        :op4 (s10kz / 开展-01
            :manner (s10zs / 扎实)
            :ARG1 (s10zl / 治理-01
                :mod (s10zx2 / 专项)
                :ARG1 (s10wt / 问题
                    :mod (s10ly / 突出)
                    :topic (s10lz / 领域
                        :mod (s10zd2 / 重点))
                    :example (s10xa / and
                        :op1 (s10cz / 彩礼
                            :mod (s10gj / 高价))
                        :op2 (s10dd / 大操大办)
                        :op3 (s10dn / 等))))
            :aspect process)
        :op5 (s10tg / 推进-01
            :ARG1 (s10gg / 改革-01
                :ARG1 (s10xs / 习俗
                    :mod (s10sz / 丧葬)
                    :mod (s10nc2 / 农村))
                :aspect process)
            :aspect process))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11fb / 发布-01
        :mod (s11ye / 也)
        :ARG0 (s11g / 政府
            :mod (s11dq / 地方))
        :ARG1 (s11w / 文件)
        :purpose (s11zz / 抵制-01
            :ARG0 s11g
            :ARG1 (s11cl / 彩礼
                :mod (s11t / 天价))
            :aspect process)
        :temporal (s11c / 此前)
        :aspect performance)
    :op2 (s11jx / 举行-01
        :ARG0 s11g
        :ARG1 (s11hd / 活动
            :mod (s11xg / 相关))
        :aspect performance)
    :op3 (s11jj / 禁止-01
        :ARG0 s11g
        :ARG1 (s11sh / 收取-01
            :ARG0 (s11nv / 女方)
            :ARG1 s11cl
            :aspect process)
        :aspect state)
    :op4 (s11jb / 举办-01
        :ARG0 s11g
        :ARG1 (s11hl / 婚礼
            :mod (s11jt2 / 集体)
            :place (s11tyg / 体育馆))
        :aspect performance)
    :op5 (s11yq / 要求-01
        :ARG0 s11g
        :ARG1 s11nv
        :ARG2 (s11qm / 签署-01
            :ARG0 s11nv
            :ARG1 (s11cn / 承诺书
                :mod (s11gk / 公开))
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12bu / but-91
    :ARG1 (s12dd / 得到-01
        :polarity -
        :ARG0 (s12jj / 举措
            :mod (s12zh / 这)
            :quant (s12yi / 一))
        :ARG1 (s12kd / 肯定)
        :aspect performance)
    :ARG2 (s12an / and
        :op1 (s12hf / 回复-03
            :ARG0 (s12wm / 网民
                :mod (s12bf / 大部分))
            :place (s12fb / 下方
                :part-of (s12lw / 留言
                    :mod (s12xg / 相关)))
            :aspect performance)
        :op2 (s12rz / 认为-01
            :ARG0 s12wm
            :ARG1 (s12an2 / and
                :op1 (s12id / identity-91
                    :ARG1 s12jj
                    :ARG2 (s12bm / 本末倒置-00
                        :aspect state)
                    :aspect state)
                :op2 (s12gl / 管理-01
                    :mod (s12yd / 应当)
                    :mod (s12xian / 先)
                    :ARG1 (s12sx / 思想
                        :mod (s12zn / 重男轻女)
                        :ARG1-of (s12cz / 存在-01
                            :ARG0 (s12mz / 民众)
                            :aspect state))
                    :aspect process))
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1p)
               (s1p :overlap s1q)
               (s1p :overlap s1t)
               (s1p :after s1ik)
               (s1p :before s2p)
               (s2p :overlap s2j)
               (s2p :overlap s2y)
               (s2j :overlap s2sh)
               (s2y :after s2bq)
               (present-reference :overlap s3d)
               (s3d :overlap s3l)
               (present-reference :overlap s4cw)
               (s4cw :overlap s4e)
               (s4cw :overlap s4g)
               (s4g :after s4zz)
               (s4j :overlap s4g)
               (present-reference :overlap s5w)
               (s5w :after s5y)
               (s5y :after s5gz)
               (present-reference :overlap s6jd)
               (s6jh :before s6jd)
               (s6jd :overlap s6sh)
               (s6yy :overlap s6bt)
               (present-reference :overlap s6cx)
               (present-reference :overlap s6yy)
               (present-reference :overlap s7cx)
               (s7cx :after s7h)
               (s7h :overlap s7jh)
               (s7cx :overlap s7wx)
               (s7cx :overlap s7ju)
               (present-reference :overlap s8p)
               (s8p :after s8bs)
               (s8bs :overlap s8dd)
               (s8p :overlap s8cx)
               (s8cx :overlap s8yq)
               (s8yq :after s8gy)
               (s8yq :overlap s8jj)
               (s8jh :overlap s8jj)
               (document-creation-time :before s9d)
               (s9d :overlap s9fb)
               (s1d :overlap s9d)
               (s9fb :overlap s9kq)
               (s9fb :overlap s9t)
               (s9t :overlap s9ik)
               (s9kq :after s9zl)
               (s9jr :after s9kq)
               (s9jr :overlap s9y)
               (present-reference :overlap s9v)
               (s1d :overlap s10cit)
               (s1d :overlap s10y)
               (s10kz :overlap s10zl)
               (present-reference :overlap s10j)
               (present-reference :overlap s10sf)
               (s1p :before s11fb)
               (s11fb :overlap s11jx)
               (s11fb :overlap s11jj)
               (s11jj :overlap s11sh)
               (s11fb :overlap s11jb)
               (s11fb :overlap s11yq)
               (s11yq :overlap s11qm)
               (s11fb :after s11zz)
               (document-creation-time :before s12dd)
               (s12dd :overlap s12hf)
               (s12dd :overlap s12rz)
               (present-reference :overlap s12id)
               (present-reference :overlap s12gl)
               (present-reference :overlap s12cz))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1ik)
            (author :full-affirmative s2p)
            (author :full-affirmative s2j)
            (author :full-affirmative s2sh)
            (author :full-affirmative s2y)
            (author :full-affirmative s2bq)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s4cw)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4zz)
            (author :full-affirmative s4j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5y)
            (author :full-affirmative s5gz)
            (author :full-negative s6yy)
            (author :full-affirmative s6jd)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6jh)
            (author :full-affirmative s6cx)
            (author :full-affirmative s6bt)
            (author :full-affirmative s7h)
            (author :full-affirmative s7jh)
            (author :full-affirmative s7cx)
            (author :full-affirmative s7wx)
            (author :full-negative s7ju)
            (author :full-affirmative s8p)
            (author :full-affirmative s8bs)
            (author :full-affirmative s8dd)
            (author :full-affirmative s8cx)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8gy)
            (author :full-affirmative s8jj)
            (author :full-affirmative s8jh)
            (author :full-affirmative s9fb)
            (author :full-affirmative s9v)
            (author :full-affirmative s9kq)
            (author :full-affirmative s9zl)
            (author :full-affirmative s9jr)
            (author :full-affirmative s9t)
            (author :full-affirmative s9ik)
            (author :full-affirmative s10cit)
            (author :full-affirmative s10j)
            (author :full-affirmative s10ld)
            (author :full-affirmative s10jj)
            (author :full-affirmative s10dg)
            (author :full-affirmative s10sf)
            (author :full-affirmative s10kz)
            (author :full-affirmative s10zl)
            (author :full-affirmative s10tg)
            (author :full-affirmative s10gg)
            (author :full-affirmative s11fb)
            (author :full-affirmative s11jx)
            (author :full-affirmative s11jj)
            (author :full-affirmative s11sh)
            (author :full-affirmative s11jb)
            (author :full-affirmative s11yq)
            (author :full-affirmative s11qm)
            (author :full-affirmative s11zz)
            (author :full-negative s12dd)
            (author :full-affirmative s12hf)
            (author :full-affirmative s12rz)
            (author :full-affirmative s12id)
            (author :full-affirmative s12bm)
            (author :full-affirmative s12gl)
            (author :full-affirmative s12cz))
    :coref ((s1g :same-entity s9gov)
            (s1c :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s6c2)
            (s6c2 :same-entity s7c)
            (s7c :same-entity s9c)
            (s1w :same-entity s9w)
            (s9w :same-entity s10pub)
            (s1wt :same-entity s9wt)
            (s1ik :same-event s9ik)
            (s1p :same-event s9fb)
            (s2p :same-event s11fb)
            (s2j :same-event s11jj)
            (s2sh :same-event s11sh)
            (s1cl :same-entity s2cl)
            (s2cl :same-entity s3cl)
            (s3cl :same-entity s4cl)
            (s4cl :same-entity s5cl)
            (s5cl :same-entity s6cl)
            (s6cl :same-entity s8ccl)
            (s8ccl :same-entity s9cl)
            (s9cl :same-entity s11cl)
            (s4x :same-entity s6xs)
            (s6nm :same-entity s8nm)
            (s6nf :same-entity s11nv)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG0 (s1g / 政府
        :mod (s1c / country
            :name (s1n / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1z / 中央)
        :ord (s1o / ordinal-entity :value 1)
        :temporal (s1y / date-entity :year 2023)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1x / 振兴
                    :mod (s1v / 乡村)))
            :aspect performance)
        :ARG0-of (s1t / 提及-01
            :mod (s1qq / 其中)
            :ARG1 (s1l / 整治-01
                :ARG1 (s1p / 问题
                    :topic (s1cl / 彩礼
                        :mod (s1nc / 农村)
                        :mod (s1tj / 天价)))
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2g / 政府
        :mod (s2b / 部分)
        :mod (s2d / 地方))
    :ARG1 (s2w / 文件
        :ARG0-of (s2j / 禁止-01
            :ARG1 (s2sh / 收取-01
                :ARG0 s2g
                :ARG1 (s2c / 彩礼
                    :mod (s2t / 天价))
                :aspect process)
            :aspect performance)
        :ARG0-of (s2y / 要求-01
            :ARG2 (s2bq / 摒弃-01
                :ARG1 (s2xi / 习俗
                    :mod (s2zh / 这种)
                    :mod (s2lh / 落后))
                :aspect process)
            :aspect performance))
    :temporal (s2ci / 此前)
    :mod (s2ye / 也)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3r / 记者
        :mod (s3w / newspaper
            :name (s3n / name :op1 "维基" :op2 "新闻")))
    :ARG1 (s3u / person :refer-person 2nd)
    :ARG2 (s3l / 了解-01
        :ARG0 s3u
        :ARG1 (s3q / 情况
            :mod (s3sj / 实际)
            :topic (s3cl / 彩礼
                :possessor (s3c / country
                    :name (s3cn / name :op1 "中国"))))
        :aspect process)
    :topic (s3p / 专题
        :mod (s3bq / 本期)
        :mod (s3xw / 新闻))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4cf / 称为-01
    :ARG1 (s4x / 习俗
        :quant 1
        :unit (种)
        :ARG2-of (s4e / exist-91
            :ARG1 (s4m / 民间
                :mod (s4c / country
                    :name (s4cn / name :op1 "中国")))
            :aspect state)
        :topic (s4gy / 给予-01
            :ARG0 (s4g / 新郎)
            :ARG1 (or
                :op1 (s4cc / 财产
                    :mod (s4bf / 部分))
                :op2 (s4sh / 首饰))
            :ARG2 (s4nb / 新娘)
            :temporal (s4t / 时
                :op1 (s4j / 结婚-01
                    :ARG0 (s4nv / and
                        :op1 (s4n / 男)
                        :op2 (s4nw / 女))
                    :aspect habitual))
            :purpose (s4zw / 作为-02
                :ARG1 (s4bl / 聘礼
                    :mod s4j))
            :aspect habitual))
    :ARG2 (s4cl / 彩礼)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5f / 夫妻
        :quant 2
        :unit (人))
    :mod (s5tc / 通常)
    :temporal (s5ht / 后
        :op1 (s5hn / 结婚-01
            :aspect performance))
    :purpose (s5yy / 用于-01
        :ARG1 s5c
        :ARG2 (s5gz / 购置-01
            :ARG0 s5f
            :ARG1 (or
                :op1 (s5jj / 家具)
                :op2 (s5sy / 用品
                    :mod (s5sh / 生活))))
        :aspect process)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6y / 一样-00
        :polarity -
        :ARG1 (s6c / 彩礼
            :mod (s6d / 地区
                :mod (s6bt / 不同-01
                    :aspect state)))
        :mod (s6tg / 通常)
        :aspect state)
    :op2 (s6jj / 决定-01
        :ARG0 (s6n / 女方)
        :ARG1 (s6je / 金额)
        :manner (s6sh / 视-01
            :ARG0 s6n
            :ARG1 (s6tj / 条件
                :possessor (s6ms / 男方))
            :aspect habitual)
        :temporal (s6qt / 前
            :op1 (s6jh / 结婚-01
                :ARG0 s6n
                :aspect habitual))
        :mod (s6ye / 也)
        :aspect habitual)
    :op3 (s6cu / 出现-01
        :ARG0 (s6dq2 / 地区
            :mod (s6db / 大部分)
            :part-of (s6cn / country
                :name (s6cnn / name :op1 "中国")))
        :ARG1 (s6xi / 习俗
            :mod (s6zh / 这种))
        :mod (s6jun / 均)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7rs / have-reason-91
    :ARG1 (s7kn / 困难-01
        :ARG1 (s7jh / 结婚-01
            :place (s7zg / country
                :name (s7zgn / name :op1 "中国"))
            :aspect habitual)
        :mod (s7jw / 极为)
        :aspect state)
    :ARG2 (s7ca / and
        :op1 (s7cy / 出现-01
            :ARG1 (s7xx / 现象
                :mod (s7ps / 萎缩-01
                    :ARG1 (s7rk / 人口)
                    :aspect state))
            :aspect performance)
        :op2 (s7uj / 均匀-01
            :polarity -
            :ARG1 (s7bl / 比例
                :mod (s7ng / 男女))
            :aspect state)
        :mod (s7qie / 且))
    :temporal (s7jn / 近年)
    :mod (s7dan / 但))

# ::snt 8
# sentence level graph:
(s8and / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8zx / 这些))
        :ARG1 (s8fy / 费用
            :mod (s8cl0 / 彩礼))
        :ARG2 (s8fe / 飙升-01
            :ARG0 s8fy
            :aspect performance)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8pj / 平均)
            :mod (s8dq / 地区
                :mod (s8bf / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 140000
            :unit (元)
            :mod (s8j / 惊人-01
                :aspect state))
        :aspect performance)
    :op3 (s8ch / 出现-01
        :ARG1 (s8yq / 要求-02
            :ARG0 (s8jz / 家属
                :mod (s8nv / 女方))
            :ARG1 (s8nf / 男方)
            :ARG2 (s8gy / 给予-01
                :ARG0 s8nf
                :ARG1 (s8qn / 钱
                    :mod (s8cl2 / 彩礼)
                    :quant (s8zl / 至少
                        :op1 500000)
                    :unit (元))
                :aspect process)
            :aspect performance)
        :aspect performance)
    :op4 (s8ju / 拒绝-01
        :ARG0 s8nv
        :ARG1 (s8jh / 结婚-01
            :ARG0 (s8hn / and
                :op1 (s8n / 男)
                :op2 (s8nw / 女))
            :aspect process)
        :mod (s8fo / 否则)
        :aspect process))

# ::snt 9
# sentence level graph:
(s9and / and
    :op1 (s9sh / 视-01
        :ARG0 (s9g / 政府
            :mod (s9c / country
                :name (s9cn / name :op1 "中国")))
        :ARG1 (s9cl / 彩礼)
        :ARG2 (s9lx / 陋习)
        :aspect state)
    :op2 (s9zh / 治理-01
        :ARG0 s9g
        :ARG1 s9lx
        :manner (s9bu / 逐步)
        :temporal (s9ht / 后
            :op1 (s9jr / 进入-01
                :ARG1 (s9yr / date-entity :year 2000)
                :aspect performance))
        :aspect activity)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9z / 中央)
            :ord (s9o / ordinal-entity :value 1)
            :temporal (s9y2 / date-entity :year 2023)
            :ARG0-of (s9t / 提及-01
                :mod (s9qq / 其中)
                :ARG1 (s9l / 整治-01
                    :ARG1 (s9p / 问题
                        :topic (s9cl2 / 彩礼
                            :mod (s9nc / 农村)
                            :mod (s9tj / 天价)))
                    :aspect process)
                :aspect performance))
        :temporal (s9d / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10y / 意见
    :ARG0 (s10g / government-organization
        :name (s10n / name :op1 "中共" :op2 "中央" :op3 "国务院"))
    :topic (s10and / and
        :op1 (s10zh / 做好-01
            :ARG1 (s10wk / 工作
                :mod (s10zj / 重点)
                :temporal (s10dy / date-entity :year 2023)
                :ARG1-of (s10pj / 推进-01
                    :ARG1 (s10zx / 振兴
                        :mod (s10cx / 乡村))
                    :mod (s10qm / 全面)
                    :aspect process))
            :aspect process)
        :op2 (s10j1 / 健全-01
            :ARG1 (s10tx / 体系
                :mod (s10zl / 治理-01
                    :ARG1 (s10xc / 乡村)
                    :aspect activity))
            :aspect performance)
        :op3 (s10j2 / 加强-01
            :ARG1 (s10jsz / 建设-01
                :ARG1 (s10wm / 文明
                    :mod (s10jsz2 / 精神)
                    :mod (s10nc / 农村))
                :aspect process)
            :aspect process)
        :op4 (s10j3 / 带头-01
            :ARG0 (s10dg / and
                :op1 (s10dy2 / 党员)
                :op2 (s10gb / 干部))
            :ARG1 (s10sf / 示范-01
                :ARG0 s10dg
                :aspect process)
            :aspect process)
        :op5 (s10j4 / 开展-01
            :ARG1 (s10zz / 治理-01
                :ARG1 (s10wt / 问题
                    :mod (s10tu / 突出)
                    :mod (s10zy / 领域
                        :mod (s10zd / 重点)
                        :topic (s10gx2 / and
                            :op1 (s10gj / 彩礼
                                :mod (s10gjj / 高价))
                            :op2 (s10dd / 大操大办))))
                :mod (s10zm / 专项)
                :aspect process)
            :manner (s10zs / 扎实-01
                :aspect state)
            :aspect process)
        :op6 (s10j5 / 推进-01
            :ARG1 (s10gc / 改革-01
                :ARG1 (s10sj / 习俗
                    :mod (s10sz / 丧葬)
                    :mod (s10nc2 / 农村))
                :aspect process)
            :aspect process)))

# ::snt 11
# sentence level graph:
(s11and / and
    :op1 (s11fa / 发布-01
        :ARG0 (s11gv / 政府
            :mod (s11dd / 地方))
        :ARG1 (s11wj / 文件)
        :mod (s11yy / 也)
        :temporal (s11c / 此前)
        :aspect performance)
    :op2 (s11jx / 举行-01
        :ARG0 s11gv
        :ARG1 (s11hd / 活动
            :mod (s11xg / 相关))
        :aspect performance)
    :op3 (s11jj / 禁止-01
        :ARG0 s11gv
        :ARG1 (s11sq / 收取-01
            :ARG0 (s11nv / 女方)
            :ARG1 (s11zt / 彩礼
                :mod (s11tj / 天价))
            :aspect process)
        :aspect performance)
    :op4 (s11jb / 举办-01
        :ARG1 (s11hl / 婚礼
            :mod (s11ji / 集体))
        :place (s11ty / 体育馆)
        :aspect performance)
    :op5 (s11yq / 要求-02
        :ARG0 s11gv
        :ARG1 s11nv
        :ARG2 (s11qq / 签署-01
            :ARG0 s11nv
            :ARG1 (s11cn / 承诺书
                :mod (s11gk / 公开))
            :aspect process)
        :purpose (s11zy / 抵制-01
            :ARG1 s11zt
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12but / but-91
    :ARG1 (s12d / 得到-01
        :polarity -
        :ARG0 (s12j / 举措
            :mod (s12z / 这))
        :ARG1 (s12kd / 肯定-01
            :ARG1 s12j
            :aspect performance)
        :mod (s12bg / 并)
        :aspect performance)
    :ARG2 (s12hf / 回复-03
        :ARG0 (s12w / 网民
            :mod (s12dd / 大部分))
        :ARG1 (s12ly / 留言
            :mod (s12xg / 相关))
        :place (s12xf / 下方
            :part-of s12ly)
        :manner (s12rr / 认为-01
            :ARG0 s12w
            :ARG1 (s12and / and
                :op1 (s12id / identity-91
                    :ARG1 s12j
                    :ARG2 (s12bm / 本末倒置-01
                        :ARG1 s12j
                        :aspect state)
                    :aspect state)
                :op2 (s12gl / 管理-01
                    :ARG1 (s12sx / 思想
                        :mod (s12zn / 重男轻女-00)
                        :ARG1-of (s12cz / 存在-01
                            :ARG0 (s12m / 民众)
                            :aspect state))
                    :mod (s12xa / 先)
                    :mod (s12yd / 应当)
                    :aspect process))
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1f)
               (s1d :overlap s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1t)
               (s1t :after s1l)
               (s1f :before s2ci)
               (s1f :before s2f)
               (s2f :overlap s2j)
               (s2f :overlap s2y)
               (present-reference :overlap s3d)
               (s3d :overlap s3l)
               (present-reference :overlap s4cf)
               (present-reference :overlap s5j)
               (s5hn :after s5j)
               (present-reference :overlap s6jj)
               (present-reference :overlap s7kn)
               (s7jn :overlap s7rs)
               (present-reference :overlap s8c)
               (s8c :overlap s8d)
               (s9yr :after s9f)
               (s9d :overlap s9f)
               (s9jr :after s9f)
               (present-reference :overlap s10zh)
               (s1f :before s11c)
               (s11fa :overlap s11jx)
               (s1f :after s12d))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1l)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2sh)
            (author :full-affirmative s2y)
            (author :full-affirmative s2bq)
            (author :full-affirmative s3d)
            (author :full-affirmative s3l)
            (author :full-affirmative s4cf)
            (author :full-affirmative s4e)
            (author :full-affirmative s4gy)
            (author :full-affirmative s4j)
            (author :full-affirmative s4zw)
            (author :full-affirmative s5j)
            (author :full-affirmative s5yy)
            (author :full-affirmative s5gz)
            (author :full-affirmative s5hn)
            (author :full-affirmative s6jj)
            (author :full-affirmative s6sh)
            (author :full-affirmative s6jh)
            (author :full-affirmative s6cu)
            (author :full-affirmative s6bt)
            (author :full-negative s6y)
            (author :full-affirmative s7kn)
            (author :full-affirmative s7jh)
            (author :full-affirmative s7cy)
            (author :full-negative s7uj)
            (author :full-affirmative s7ps)
            (author :full-affirmative s8c)
            (author :full-affirmative s8fe)
            (author :full-affirmative s8d)
            (author :full-affirmative s8j)
            (author :full-affirmative s8ch)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8gy)
            (author :full-affirmative s8ju)
            (author :full-affirmative s8jh)
            (author :full-affirmative s9sh)
            (author :full-affirmative s9zh)
            (author :full-affirmative s9jr)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9l)
            (author :full-affirmative s10zh)
            (author :full-affirmative s10j1)
            (author :full-affirmative s10j2)
            (author :full-affirmative s10j3)
            (author :full-affirmative s10j4)
            (author :full-affirmative s10j5)
            (author :full-affirmative s11fa)
            (author :full-affirmative s11jx)
            (author :full-affirmative s11jj)
            (author :full-affirmative s11sq)
            (author :full-affirmative s11jb)
            (author :full-affirmative s11yq)
            (author :full-affirmative s11qq)
            (author :full-affirmative s11zy)
            (author :full-negative s12d)
            (author :full-affirmative s12kd)
            (author :full-affirmative s12hf)
            (author :full-affirmative s12rr)
            (author :full-affirmative s12cz)
            (author :full-affirmative s12gl)
            (author :full-affirmative s12bm))
    :coref ((s1f :same-event s9f)
            (s1t :same-event s9t)
            (s1l :same-event s9l)
            (s1g :same-entity s9g)
            (s1w :same-entity s9w)
            (s1c :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s6cn)
            (s6cn :same-entity s7zg)
            (s7zg :same-entity s9c)
            (s1cl :same-entity s2c)
            (s2c :same-entity s4cl)
            (s4cl :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s9cl)
            (s9cl :same-entity s11zt)
            (s2xi :same-entity s4x)
            (s4x :same-entity s6xi))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name
            :op1 "政府")
        :possessor-of (s1c2 / country
            :name (s1n3 / name
                :op1 "中国")))
    :ARG1 (s1x4 / 文件
        :mod (s1x5 / 中央)
        :mod (s1x6 / 一号)
        :mod (s1d / date-entity
            :year 2023)
        :ARG1-of (s1x2 / 提及-01
            :ARG2-of (s1x3 / 整治-01
                :ARG1 (s1x12 / 问题
                    :mod (s1x13 / 农村)
                    :mod (s1x14 / 彩礼
                        :mod (s1x15 / 天价)))
                :mod (s1x11 / 要)
                :aspect performance)
            :aspect state))
    :time (s1d2 / date-entity
        :year 2023
        :month 2)
    :purpose (s1x7 / 强调-01
        :ARG1 (s1x8 / 任务
            :mod (s1x9 / 振兴-01
                :ARG1 (s1x10 / 乡村)
                :aspect imperfective))
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 发布-01
        :ARG0 (s2g2 / government-organization
            :name (s2n / name
                :op1 "政府")
            :mod (s2x7 / 地方)
            :quant (s2x8 / 部分))
        :ARG1 (s2d / 文件)
        :aspect performance)
    :op2 (s2x2 / 禁止-01
        :ARG1 (s2x3 / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2p2 / 天价))
            :aspect performance)
        :place (s2s2 / s2d)
        :aspect state)
    :op3 (s2x4 / 要求-01
        :ARG1 (s2x5 / 摒弃-01
            :ARG1 (s2c2 / 习俗
                :mod (s2a2 / 落后)
                :mod (s2d2 / 这种))
            :aspect performance)
        :place (s2s / s2d)
        :aspect performance)
    :temporal (s2x6 / 此前))

# ::snt 3
# sentence level graph:
(s3x / 带-01
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-rel-role-91
            :ARG2 (s3n2 / newspaper
                :name (s3n3 / name
                    :op1 "维基"))))
    :ARG1 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect process)
    :ARG2 (s3p / person
        :name (s3n4 / name
            :op1 "您")
        :refer-person "2nd")
    :mod (s3x11 / 将)
    :topic (s3x12 / 专题
        :mod (s3x13 / 新闻
            :mod (s3x14 / 本期)))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a2 / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :unit (s4x2 / 种)
            :quant 1
            :ARG1-of (s4x15 / 称为-01
                :ARG2 (s4n2 / name
                    :ARG2 (s4x16 / 彩礼))
                :aspect habitual
                :mode imperative))
        :aspect habitual
        :place (s4x6 / 民间
            :mod (s4c / country
                :name (s4n / name
                    :op1 "中国"))))
    :op2 (s4x17 / 给予-01
        :ARG0 (s4x11 / 新郎)
        :ARG1 (s4x10 / 新娘)
        :ARG2 (s4a / and
            :op1 (s4x7 / 财产
                :quant (s4x8 / 一部分))
            :op2 (s4x9 / 首饰))
        :purpose (s4x12 / 聘礼
            :mod (s4x13 / 结婚))
        :temporal (s4x3 / 时
            :op1 (s4x4 / 结婚-01
                :ARG0 (s4x5 / 男女)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5x2 / 彩礼)
    :ARG2 (s5p / person
        :name (s5n / name
            :op1 "人")
        :quant 2
        :mod (s5x3 / 夫妻))
    :temporal (s5x5 / 婚后)
    :purpose (s5x6 / 用于-01
        :ARG1-of (s5x4 / 购置-01
            :ARG1-of (s5a2 / and
                :op1 (s5x12 / 家具)
                :op2 (s5x7 / 用品
                    :mod (s5x8 / 生活)))
            :aspect habitual))
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and-91
    :op1 (s6x20 / 一样-01
        :ARG1 (s6x2 / 彩礼
            :place (s6x3 / 地区
                :mod (s6x / 不同)))
        :manner (s6x4 / 通常)
        :aspect habitual)
    :op2 (s6x5 / 决定-01
        :ARG0 (s6x6 / 女方)
        :ARG1 (s6x7 / 金额)
        :temporal (s6x11 / 前
            :op1 (s6x21 / 结婚))
        :mod (s6x13 / 也)
        :aspect performance
        :manner (s6x8 / 视-01
            :ARG0 s6x6
            :ARG1 (s6x9 / 条件
                :possessor-of (s6x10 / 男方))
            :aspect habitual))
    :op3 (s6x14 / 出现-01
        :ARG1 (s6x15 / 习俗
            :mod (s6x16 / 这种))
        :place (s6x17 / 地区
            :mod (s6c / country
                :name (s6n / name
                    :op1 "中国")
                :mod (s6x12 / 大部分)))
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 促使-01
        :ARG0 (s8x2 / 情况
            :mod (s8x3 / 这些))
        :ARG1 (s8x4 / 飙升-01
            :ARG0 (s8x5 / 费用
                :possessor (s8x6 / 彩礼)))
        :aspect performance)
    :op2 (s8x7 / 达到-01
        :ARG1 (s8m / monetary-quantity
            :unit (s8x9 / 万元)
            :quant 14
            :mod (s8x10 / 惊人))
        :theme (s8x8 / 彩礼
            :possessor (s8x11 / 地区
                :mod (s8x12 / 部分))
            :mod (s8x13 / 平均))
        :aspect performance)
    :op3 (s8x14 / 出现-01
        :ARG0 s8x11
        :ARG1 (s8x15 / 要求-01
            :ARG0 (s8x16 / 家属
                :mod (s8x17 / 女方))
            :ARG1 (s8x18 / 男方)
            :ARG2 (s8x19 / 给予-01
                :ARG1 (s8m2 / monetary-quantity
                    :quant 50
                    :unit (s8x20 / 万元)
                    :mod (s8x21 / 彩礼))
                :aspect process)
            :aspect performance)
        :reason (s8x22 / 拒绝-01
            :ARG0 s8x16
            :theme (s8x23 / 情况
                :mod (s8x24 / 结婚-01
                    :ARG0 (s8x25 / 男女
                        :mod (s8x26 / 双方))
                    :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 视-01
        :ARG0 (s9g2 / government-organization
            :name (s9n3 / name
                :op1 "政府")
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9x2 / 彩礼)
        :ARG2 (s9x3 / 陋习)
        :aspect state)
    :op2 (s9x6 / 治理-02
        :time (s9x7 / 进入-01
            :op1 (s9x9 / 后)
            :year 2000)
        :manner (s9x10 / 逐步)
        :aspect activity)
    :op3 (s9x4 / 发布-01
        :ARG0 s9g2
        :ARG1 (s9l / literature
            :name (s9n2 / name
                :op1 "中央一号文件")
            :time (s9d / date-entity
                :year 2023))
        :time (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance)
    :op4 (s9x8 / 提及-01
        :ARG0 (s9s / s9d)
        :ARG1 (s9x12 / 整治-01
            :ARG1 (s9x5 / 问题
                :mod (s9x11 / 彩礼
                    :quote (s9x13 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x33 / 健全-01
        :ARG1 (s10x6 / 体系
            :mod (s10x7 / 领导-01
                :ARG0 (s10x8 / 党组织)
                :aspect state)
            :mod (s10x11 / 治理
                :ARG1 (s10x10 / 乡村)
                :aspect process))
        :aspect process)
    :op2 (s10x / 加强-01
        :ARG1 (s10x2 / 建设-01
            :mod (s10x3 / 文明
                :mod (s10x4 / 精神))
            :place (s10x5 / 农村))
        :aspect process)
    :op3 (s10a2 / and
        :op1 (s10x25 / 带头-01
            :ARG0 (s10a3 / and
                :op1 (s10x13 / 党员)
                :op2 (s10x14 / 干部))
            :ARG1 (s10x26 / 示范)
            :aspect process)
        :op2 (s10x9 / 开展-01
            :ARG0 (s10s2 / s10a3)
            :ARG1 (s10x15 / 治理-01
                :ARG1 (s10x17 / 问题
                    :example (s10a4 / and
                        :op1 (s10x20 / 彩礼
                            :mod (s10x21 / 高价))
                        :op2 (s10x18 / 大操大办))
                    :place (s10x22 / 领域
                        :mod (s10x23 / 重点))
                    :mod (s10x24 / 突出))
                :mod (s10x16 / 专项)
                :aspect process)
            :manner (s10x12 / 扎实)
            :aspect process))
    :op4 (s10x28 / 推进-01
        :ARG1 (s10x29 / 改革-01
            :ARG1 (s10x30 / 习俗
                :mod (s10x31 / 丧葬))
            :place (s10x32 / 农村)
            :aspect imperfective)
        :aspect process)
    :op5 (s10i3 / identity-91
        :ARG1 (s10x19 / 意见
            :aspect state)
        :ARG2 (s10x27 / 关于
            :ARG1 (s10x34 / 做好-01
                :ARG0 (s10g / government-organization
                    :name (s10n / name
                        :op1 "中共"
                        :op2 "中央"
                        :op3 "国务院"))
                :ARG1 (s10x35 / 工作
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10x36 / 推进-01
                            :ARG0 (s10s / s10g)
                            :ARG1 (s10x37 / 振兴
                                :mod (s10x38 / 乡村))
                            :mod (s10x39 / 全面)
                            :time (s10d / date-entity
                                :year 2023)
                            :aspect imperfective))
                    :mod (s10x40 / 重点))
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a2 / and
        :op1 (s11x / 发布-01
            :ARG0 (s11g / 政府
                :mod (s11l / 地方))
            :ARG1 (s11d / 文件)
            :aspect performance)
        :op2 (s11x2 / 举行-01
            :ARG0 s11g
            :ARG1 (s11a3 / 活动
                :mod (s11r / 相关))
            :aspect performance)
        :op3 (s11x3 / 禁止-01
            :ARG0 s11g
            :ARG1 (s11x4 / 收取-01
                :ARG0 (s11p2 / person
                    :mod (s11x12 / 女方))
                :ARG1 (s11x10 / 彩礼
                    :mod (s11x11 / 天价))
                :aspect performance)
            :aspect state)
        :temporal (s11x9 / 此前))
    :op2 (s11x5 / 举办-01
        :ARG1 (s11w2 / 婚礼
            :mod (s11c2 / 集体))
        :place (s11g2 / 体育馆)
        :aspect performance)
    :op3 (s11x6 / 要求-01
        :ARG0 s11g
        :ARG1 (s11x7 / 签署-01
            :ARG0 (s11p / person
                :mod (s11x14 / 女方))
            :ARG1 (s11d2 / 承诺书
                :mod (s11o / 公开)))
        :purpose (s11x8 / 抵制-01
            :ARG1 (s11m / 彩礼
                :mod (s11x13 / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / but-91
    :ARG1 (s12x / 得到-01
        :ARG0 (s12x2 / 举措
            :mod (s12x3 / 这)
            :quant 1)
        :ARG1 (s12x4 / 肯定)
        :polarity -
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12x5 / 回复-01
            :ARG0 (s12x6 / 网民
                :quant (s12x7 / 大部分))
            :ARG1 (s12x8 / 举措
                :mod (s12x9 / 这)
                :quant 1
                :ARG0-of (s12x20 / 本末倒置
                    :aspect performance))
            :place (s12x10 / 下方
                :part (s12x11 / 留言
                    :mod (s12x12 / 相关)))
            :aspect performance)
        :op2 (s12x13 / 管理-01
            :ARG1 (s12x14 / 思想
                :ARG1-of (s12x16 / 存在-01
                    :place (s12x17 / 中
                        :part (s12x18 / 民众))
                    :aspect state)
                :aspect state
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12x15 / 重男轻女)
                    :aspect state))
            :temporal (s12x19 / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :contained s1x7)
        (s1x :contained s1d2)
        (s1x :after s1x11)
        (s1x :overlap s1x2)
        (s1x2 :overlap s1x3)
        (s1x :after s1x9)
        (s1x :after s1x3)
        (s2x :after s2x2)
        (s2x2 :overlap s2x4)
        (document-creation-time :before s2x)
        (s2x4 :overlap s2x5)
        (s2x2 :after s2x3)
        (s2x :overlap s2x4)
        (document-creation-time :after s3x5)
        (s3x :overlap s3x5)
        (s4x4 :contained s4x17)
        (s5x :after s5x4)
        (s5x5 :contained s5x)
        (document-creation-time :before s6x14)
        (s6x11 :contained s6x5)
        (s6x5 :after s6x14)
        (present-reference :overlap s6x20)
        (s7x :overlap s7x6)
        (s7x :after s7x14)
        (s7x3 :contained s7x)
        (s7x4 :contained s7x12)
        (s7x3 :contained s7x5)
        (s8x4 :overlap s8x7)
        (s8x4 :contained s8x14)
        (s8x14 :contained s8x19)
        (s8x19 :overlap s8x22)
        (document-creation-time :before s8x4)
        (document-creation-time :before s8x)
        (s8x14 :overlap s8x19)
        (s9x6 :contained s9x4)
        (s9x4 :overlap s9x8)
        (s9x7 :contained s9x6)
        (s9x4 :after s9x12)
        (document-creation-time :before s9x)
        (s9x :after s9x6)
        (s10x33 :overlap s10x)
        (s10x33 :overlap s10x25)
        (document-creation-time :before s10x33)
        (s10x33 :overlap s10x7)
        (s10x7 :overlap s10x11)
        (s10x :overlap s10x2)
        (s11x :overlap s11x2)
        (s11x9 :contained s11x)
        (document-creation-time :before s11x)
        (s11x :after s11x4)
        (s11x4 :overlap s11x5)
        (s11x :contained s11x7)
        (s11x6 :contained s11x8)
        (s12x5 :overlap s12x13)
        (s12x :after s12x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x3)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x4)
        (root :modal author)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x)
        (author :partial-affirmative s3x5)
        (root :modal author)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x17)
        (author :neutral-affirmative s4x5)
        (author :partial-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :partial-affirmative s5x4)
        (root :modal author)
        (author :full-negative s6x20)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x14)
        (author :partial-affirmative s6x14)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-negative s7x6)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7c)
        (author :partial-negative s7x14)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x7)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x19)
        (author :full-affirmative s8x15)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x22)
        (author :partial-affirmative s8x14)
        (author :full-negative s8x24)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x4)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x12)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x8)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x25)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x29)
        (author :full-affirmative s10x28)
        (author :neutral-affirmative s10x19)
        (author :full-affirmative s10x36)
        (author :full-affirmative s10x34)
        (author :neutral-affirmative s10i3)
        (author :full-affirmative s10a2)
        (root :neutral-affirmative s11a2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x6)
        (author :neutral-affirmative s11x5)
        (author :full-negative s12x)
        (author :neutral-affirmative s12x5)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12x13)
        (author :partial-affirmative s12x13)))

### Differences between run 1 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 彩礼; 整治-01 :mod 要; 要; 整治-01 :aspect performance; 提及-01 :aspect state ... (9 more)
  you have, the gold does not: government-organization :mod country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 强调-01 :ARG0 文件; 任务 :mod 乡村; 任务 :mod 振兴; 振兴; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :mod 其中; 其中; 提及-01 :ARG1 整治-01; 问题 :topic 彩礼 ... (3 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; and :op3 要求-01 ... (7 more)
  you have, the gold does not: 发布-01 :mod 也; 也; 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :mod 部分; 禁止-01 :ARG0 文件; 收取-01 :aspect process; 要求-01 :ARG0 文件; 要求-01 :ARG2 摒弃-01; 落后-00 :ARG1 习俗; 落后-00; 落后-00 :aspect state; 摒弃-01 :aspect process ... (1 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; newspaper; newspaper :name name; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 了解-01 :aspect process; 带-01 :ARG2 person; person; person :name name; name ... (7 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :mod publication; publication; publication :name name; name :op2 "新闻"; 带-03 :ARG1 您; 您; 您 :refer-person 2nd; 您 :refer-number singular; 带-03 :ARG2 了解-01; 了解-01 :ARG0 您; 了解-01 :aspect activity; 带-03 :topic 专题 ... (2 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; and :op2 给予-01; 给予-01 :ARG1 新娘 ... (8 more)
  you have, the gold does not: exist-91 :ARG2 习俗; exist-91; exist-91 :ARG1 民间; country :part 民间; exist-91 :aspect state; 习俗 :topic 给予-01; 给予-01 :ARG1 or; or; or :op1 财产; 财产 :mod 一部分; or :op2 首饰; 给予-01 :ARG2 新娘; 给予-01 :purpose 作为-01; 作为-01 ... (8 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品 ... (1 more)
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 二; 二; 夫妻 :unit 人; 人; 交还-01 :temporal 后; 后; 后 :op1 婚; 婚; 交还-01 :mod 通常; 通常; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 or ... (5 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 彩礼 :place 地区; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01 ... (4 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 一样-01 :ARG0 彩礼; 彩礼 :possessor 地区; 不同-01 :ARG1 地区; 不同-01; 不同-01 :aspect state; 一样-01 :mod 通常; 一样-01 :aspect state; and :op2 决定-01; 条件 :possessor 男方; 视-01 :aspect process; 前 :op1 结婚-01 ... (9 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; 均匀-01 :ARG1 比例; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚 ... (10 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect habitual; 困难-01 :degree 极为; 极为; 困难-01 :aspect state; have-reason-91 :ARG2 and; 出现-01 :ARG0 country; 萎缩-02 :ARG1 现象; 萎缩-02; 萎缩-02 :ARG0 人口 ... (6 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; monetary-quantity :mod 惊人; 惊人; 达到-01 :theme 彩礼; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; monetary-quantity :quant 50; monetary-quantity :unit 万元; 万元; 出现-01 :reason 拒绝-01 ... (5 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 惊人-01 :ARG0 monetary-quantity; 惊人-01; 惊人-01 :aspect state; 出现-01 :mod 甚至; 甚至; 出现-01 :ARG1 情况 ... (16 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: government-organization :name name; name :op1 "政府"; name; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :manner 逐步; 治理-02 :aspect activity; 发布-01 :ARG1 literature; literature; literature :name name; name ... (11 more)
  you have, the gold does not: and :op2 开始-01; 开始-01; 开始-01 :ARG1 治理-01; 治理-01; 治理-01 :ARG0 government-organization; 治理-01 :manner 逐步; 治理-01 :aspect process; 开始-01 :temporal 后; 后 :op1 进入-01; 进入-01 :ARG1 date-entity; date-entity :year 2000; 进入-01 :aspect performance; 开始-01 :mod 便; 便 ... (19 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 治理 :ARG1 乡村; 治理 :aspect process; 加强-01 :ARG1 建设-01; 建设-01; 建设-01 :mod 文明; 建设-01 :place 农村; and :op3 and; and :op1 带头-01; 带头-01 :ARG1 示范; 示范; and :op2 开展-01; 开展-01 :ARG0 s10a3; s10a3 ... (29 more)
  you have, the gold does not: cite-91; cite-91 :ARG1 publication; publication; publication :ARG0 government-organization; publication :mod 意见; publication :topic 工作; 工作 :mod 全面; 工作 :mod 乡村; 工作 :mod 振兴; 工作 :temporal date-entity; cite-91 :ARG2 and; 治理 :mod 乡村; 领导-01 :ARG1 体系; 加强-01 :ARG1 建设 ... (16 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; and :temporal 此前; and :op2 举办-01; 举办-01 :place 体育馆; and :op3 要求-01; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person; person; person :mod 女方 ... (6 more)
  you have, the gold does not: 发布-01 :mod 也; 也; 发布-01 :purpose 抵制-01; 抵制-01 :ARG0 政府; 抵制-01 :aspect process; 发布-01 :temporal 此前; 收取-01 :ARG0 女方; 收取-01 :aspect process; and :op4 举办-01; 举办-01 :ARG0 政府; 婚礼 :place 体育馆; and :op5 要求-01; 要求-01 :ARG1 女方; 要求-01 :ARG2 签署-01 ... (2 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: 举措 :quant 1; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 网民 :quant 大部分; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置; 本末倒置 :aspect performance; 回复-01 :place 下方 ... (10 more)
  you have, the gold does not: 举措 :quant 一; 一; and :op1 回复-03; 回复-03; 回复-03 :ARG0 网民; 网民 :mod 大部分; 回复-03 :place 下方; 留言 :part 下方; 回复-03 :aspect performance; and :op2 认为-01; 认为-01; 认为-01 :ARG0 网民; 认为-01 :ARG1 and; and ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)); (document-creation-time :before 出现-01(s6)) ... (57 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (发布-01(s1) :before 发布-01(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (禁止-01(s2) :overlap 收取-01(s2)); (要求-01(s2) :after 摒弃-01(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (present-reference :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (country(s1) :same-entity country(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (present-reference :overlap 称为-01(s4)); (称为-01(s4) :overlap exist-91(s4)); (称为-01(s4) :overlap 给予-01(s4)); (给予-01(s4) :after 作为-01(s4)); (结婚-01(s4) :overlap 给予-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 作为-01(s4)); (author :full-affirmative 结婚-01(s4)); (country(s3) :same-entity country(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (present-reference :overlap 交还-01(s5)); (交还-01(s5) :after 用于-01(s5)); (用于-01(s5) :after 购置-01(s5)); (author :full-affirmative 用于-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)) ... (77 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; country :possessor government-organization; name; 文件 :mod 一号; 一号; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 问题 :mod 彩礼; 整治-01 :mod 要 ... (10 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod country; 文件 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 文件 :temporal date-entity; 强调-01 :ARG0 文件; 任务 :mod 振兴; 振兴; 振兴 :mod 乡村; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :mod 其中 ... (7 more)
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state ... (6 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 部分; 政府 :mod 地方; 禁止-01 :ARG0 文件; 收取-01 :ARG0 政府; 收取-01 :aspect process; 禁止-01 :aspect performance; 要求-01 :ARG0 文件; 要求-01 :ARG2 摒弃-01; 摒弃-01 :aspect process; 发布-01 :temporal 此前; 发布-01 :mod 也; 也
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd"; 带-01 :mod 将 ... (4 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; 记者 :mod newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :possessor country; 带-03 :topic 专题; 专题 :mod 本期; 带-03 :aspect performance
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 习俗 :unit 种; 种; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; name; and :op2 给予-01; 给予-01 :ARG1 新娘 ... (11 more)
  you have, the gold does not: 习俗 :unit None; None; exist-91 :ARG2 习俗; exist-91; exist-91 :ARG1 民间; exist-91 :aspect state; 习俗 :topic 给予-01; 给予-01 :ARG1 None; None; None :op1 财产; 财产 :mod 部分; 部分; None :op2 首饰; 给予-01 :ARG2 新娘 ... (12 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品 ... (1 more)
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit None; None; 交还-01 :mod 通常; 通常; 交还-01 :temporal 后; 后; 后 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG0 夫妻 ... (5 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01; 一样-01 :ARG1 彩礼; 彩礼 :place 地区; 地区 :mod 不同; 不同; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件 ... (5 more)
  you have, the gold does not: and; and :op1 一样-00; 一样-00; 一样-00 :polarity -; 一样-00 :ARG1 彩礼; 彩礼 :mod 地区; 地区 :mod 不同-01; 不同-01; 不同-01 :aspect state; 一样-00 :mod 通常; 一样-00 :aspect state; and :op2 决定-01; 条件 :possessor 男方; 前 :op1 结婚-01 ... (11 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 出现-01 :place country; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country ... (9 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect habitual; 困难-01 :mod 极为; 极为; 困难-01 :aspect state; have-reason-91 :ARG2 and; 现象 :mod 萎缩-01; 萎缩-01; 萎缩-01 :ARG1 人口; 萎缩-01 :aspect state ... (6 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; monetary-quantity :mod 惊人; 惊人; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 男方 ... (18 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect performance; 达到-01 :ARG0 彩礼; 彩礼 :mod 地区; monetary-quantity :quant 140000; monetary-quantity :unit None; None; monetary-quantity :mod 惊人-01; 惊人-01; 惊人-01 :aspect state; 出现-01 :ARG1 要求-02; 要求-02 ... (24 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: 视-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "政府"; government-organization :mod country; name; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :manner 逐步; 治理-02 :aspect activity; 发布-01 :ARG0 government-organization ... (13 more)
  you have, the gold does not: 视-01 :ARG0 政府; 政府; 政府 :mod country; and :op2 治理-01; 治理-01; 治理-01 :ARG0 政府; 治理-01 :ARG1 陋习; 治理-01 :manner 逐步; 治理-01 :temporal 后; 后 :op1 进入-01; 进入-01 :ARG1 date-entity; date-entity :year 2000; 进入-01 :aspect performance; 治理-01 :aspect activity ... (19 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: and :op1 健全-01; 体系 :mod 领导-01; 领导-01; 领导-01 :ARG0 党组织; 党组织; 领导-01 :aspect state; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; and :op2 加强-01; 建设-01 :mod 文明; 建设-01 :place 农村 ... (31 more)
  you have, the gold does not: 意见 :ARG0 government-organization; 意见 :topic and; and :op1 做好-01; 工作 :temporal date-entity; 推进-01 :ARG1 工作; and :op2 健全-01; 体系 :mod 治理-01; 治理-01 :ARG1 乡村; 治理-01 :aspect activity; 健全-01 :aspect performance; and :op3 加强-01; 建设-01 :ARG1 文明; 文明 :mod 农村; 建设-01 :aspect process ... (16 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person ... (9 more)
  you have, the gold does not: 发布-01 :mod 也; 也; 发布-01 :temporal 此前; 收取-01 :ARG0 女方; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op4 举办-01; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 女方; 签署-01 :aspect process ... (3 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: 举措 :quant 1; 得到-01 :ARG1 肯定; 肯定; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 网民 :quant 大部分; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措 ... (14 more)
  you have, the gold does not: 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :ARG1 举措; 肯定-01 :aspect performance; 得到-01 :mod 并; 并; but-91 :ARG2 回复-03; 回复-03; 回复-03 :ARG0 网民; 网民 :mod 大部分; 回复-03 :ARG1 留言; 回复-03 :place 下方; 留言 :part 下方; 回复-03 :manner 认为-01 ... (18 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)); (document-creation-time :before 出现-01(s6)) ... (66 more)
  you have, the gold does not: (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (提及-01(s1) :after 整治-01(s1)); (发布-01(s1) :before 此前(s2)); (发布-01(s1) :before 发布-01(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (present-reference :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (country(s1) :same-entity country(s3)); (present-reference :overlap 称为-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-02(s4)); (country(s3) :same-entity country(s4)); (彩礼(s2) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (present-reference :overlap 交还-01(s5)); (结婚-01(s5) :after 交还-01(s5)); (author :full-affirmative 用于-01(s5)); (author :full-affirmative 结婚-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)); (present-reference :overlap 决定-01(s6)); (author :full-affirmative 结婚-01(s6)); (author :full-affirmative 不同-01(s6)); (author :full-negative 一样-00(s6)); (country(s4) :same-entity country(s6)) ... (34 more)

## Practice document 4 (zh-t0012)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 直言 重考 DSE 对 其 压力 很 大 ， 但 其 考入 香港 中文 大学 的 目标 随着 时间 的 推移 只会 愈发 坚定 。
2	阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一个 他 并 不 感兴趣 的 专业 ， 他 对此 感到 十分 痛苦 ， 最后 在 入学 一个 月 后 下定 决心 退学 重考 DSE 。
3	阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ， 他 重新 加入 了 DSE 考生 的 队伍 。
4	提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ， 但 一些 中学 时代 的 老师 听闻 此事 时 感到 错愕 和 不解 ， 对此 阿耀 表示 ： “ 人生 这场 游戏 要 有 大起大落 才 好玩 。”
5	在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊 的 情况 下 仍然 坚持 温书 ， 并 于 元旦 前 康复 。
6	同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。
7	到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE 分卷 、 2012 至 2022 年 的 所有 英文 DSE 分卷 ， 还 做 了 大量 的 模拟 试题 。
8	阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 的 小宇宙 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1e / event
            :name (s1en / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "DSE"))
        :temporal (s1d2 / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / organization :name (s1nw / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant 1
            :unit (s1w2 / 位)
            :ARG1-of (identity-91 :ARG2 (s1wk / 维基人) :aspect state)
            :ARG0-of (s1cj / 参加-01
                :ARG1 s1e
                :mod (s1er / 二度)
                :aspect performance))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1dd / 大-01
                :ARG1 (s1p / 压力 :possessor s1c)
                :degree (s1hv / 很)
                :cause (s1cq / 重考-00 :ARG0 s1c :ARG1 s1e :aspect process)
                :aspect state)
            :ARG2 (s1g / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1c
                    :mod (s1k2 / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1u / university :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :temporal (s1ts / 推移-01 :ARG0 (s1tm / 时间) :aspect activity)
                :mod (s1ol / 只)
                :mod (s1yf / 愈发)
                :aspect process))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person :name (s2an / name :op1 "阿耀"))
    :ARG2 (s2w / organization :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2d / and
        :op1 (s2f / 发挥失常-01
            :ARG0 s2a
            :ARG1 (s2ke / 科 :quant 1)
            :place (s2ex / event :name (s2exn / name :op1 "DSE"))
            :temporal (s2ny / 去年)
            :aspect performance)
        :op2 (s2rd / 入读-01
            :ARG0 s2a
            :ARG1 (s2zh / university
                :name (s2zn / name :op1 "中大")
                :ARG1-of (s2hp / 希望-01 :ARG0 s2a :aspect state))
            :polarity -
            :aspect performance)
        :op3 (s2lr / 入读-01
            :ARG0 s2a
            :ARG1 (s2zz / 专业
                :quant 1
                :unit (s2g2 / 个)
                :place (s2ch / university :name (s2chn / name :op1 "城大"))
                :ARG1-of (s2gx / 感兴趣-01 :ARG0 s2a :polarity -))
            :mod (s2ol / 只)
            :aspect performance)
        :op4 (s2gd / 感到-01
            :ARG0 s2a
            :ARG1 (s2ks / 痛苦-01
                :ARG1 s2a
                :degree (s2sc / 十分)
                :cause s2lr)
            :aspect state)
        :op5 (s2jj / 决心-01
            :ARG0 s2a
            :ARG1 (s2jd / and
                :op1 (s2tx / 退学-01 :ARG0 s2a :aspect performance)
                :op2 (s2cx / 重考-00 :ARG0 s2a :ARG1 s2ex :aspect performance))
            :temporal (s2hy / 后
                :op1 (s2ru / 入学-01
                    :ARG0 s2a
                    :duration (s2tq / temporal-quantity :quant 1 :unit (s2yu / 月))
                    :aspect performance))
            :aspect performance)))

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3a / individual-person :name (s3an / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3t / 这 :refer-number singular)
                :ARG2 (s3dc / 决定 :quant 1 :unit (s3g / 个) :ARG1-of (s3pk / 痛苦-01 :aspect state))
                :aspect state)
            :ARG2 (s3rr / 让-01
                :ARG0 (s3rd / 读-01
                    :ARG0 s3a
                    :ARG1 (s3zy / 专业 :ARG1-of (s3lk / 喜欢-01 :ARG0 s3a :polarity -))
                    :place (s3xx / 学校 :ARG1-of (s3lk2 / 喜欢-01 :ARG0 s3a :polarity -))
                    :aspect performance)
                :ARG1 s3a
                :ARG2 (s3tk / 痛苦-01 :ARG1 s3a :aspect state)
                :mod (s3ge / 更)
                :aspect performance))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3a
        :ARG1 (s3dy / 队伍 :possessor (s3kh / 考生 :mod (s3dse / event :name (s3dsn / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3d / date-entity :month 10)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4z / and
    :op1 (s4t / 表示-01
        :ARG0 (s4a / individual-person :name (s4an / name :op1 "阿耀"))
        :topic (s4tp / 提到-01
            :ARG0 s4a
            :ARG1 (s4r / 原因 :mod (s4kc / 坚持-01 :ARG0 s4a :aspect activity))
            :aspect performance)
        :ARG1 (s4bt / but-91
            :ARG1 (s4gv / 给-01
                :ARG0 (s4or / or
                    :mod (s4xd / 许多)
                    :op1 (s4tx / 同学 :place (s4cy / university :name (s4cn / name :op1 "城大")))
                    :op2 (s4fr / 朋友 :place (s4zh / university :name (s4zn / name :op1 "中大"))))
                :ARG1 (s4and / and :op1 (s4gx / 鼓励) :op2 (s4zc2 / 支持))
                :ARG2 s4a
                :mod (s4mo / 莫大)
                :aspect performance)
            :ARG2 (s4gan / 感到-01
                :ARG0 (s4ls / 老师 :mod (s4xy / 一些) :temporal (s4sd / 时代 :mod (s4zx / 中学)))
                :ARG1 (s4and2 / and :op1 (s4cr / 错愕) :op2 (s4bu2 / 不解))
                :temporal (s4sh / 时 :op1 (s4tw / 听闻-01 :ARG0 s4ls :ARG1 (s4cs / 此事) :aspect performance))
                :aspect state))
        :aspect performance)
    :op2 (s4q / 表示-01
        :ARG0 s4a
        :ARG1 (s4hw / 好玩-01
            :ARG1 (s4gm / 游戏 :mod (s4rs / 人生) :mod (s4zc / 这场))
            :condition (s4hv / have-91 :ARG1 s4gm :ARG2 (s4dd / 大起大落) :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5r / 染疫-00
        :ARG1 (s5ah / individual-person :name (s5an / name :op1 "阿耀"))
        :temporal (s5nd / 年底 :op1 (s5d / date-entity :year 2022))
        :aspect performance)
    :op2 (s5pp / 渡过-01
        :ARG0 s5ah
        :ARG1 (s5sj / 圣诞)
        :place (s5cc / building :name (s5cn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5ws / 坚持-01
        :ARG0 s5ah
        :ARG1 (s5wj / 温书-01 :ARG0 s5ah :aspect activity)
        :mod (s5qk / 情况
            :mod (s5hd / have-91
                :ARG1 s5ah
                :ARG2 (s5lh / 胶囊 :mod (s5lhn / 连花清瘟))
                :aspect state))
        :mod (s5rr / 仍然)
        :aspect performance)
    :op4 (s5kf / 康复-01
        :ARG0 s5ah
        :temporal (s5qf / 前 :op1 (s5yd / date-entity :month 1 :day 1))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6lx / 落下-03
        :ARG0 (s6h / person :refer-person 3rd :refer-number singular)
        :mod (s6zy / 作为-02
            :ARG1 s6h
            :ARG2 (s6bj / 编者 :mod (s6wk / organization :name (s6wkn / name :op1 "维基" :op2 "百科")))
            :aspect state)
        :ARG1 (s6gz / 工作 :place s6wk)
        :temporal (s6tm / 同时)
        :mod (s6zz / 也)
        :mod (s6yd / 一点)
        :polarity -
        :aspect performance)
    :op2 (s6wc / 完成-01
        :ARG0 s6h
        :ARG1 (s6pl / 计划 :mod (s6mg / 目标 :topic (s6zt / 专题 :place (s6us / country :name (s6usn / name :op1 "美国")))))
        :purpose (s6jj / 缓解-01 :ARG0 s6h :ARG1 (s6ys / 压力 :possessor s6h))
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7r / and
    :op1 (s7wc / 完成-01
        :ARG0 (s7a / individual-person :name (s7an / name :op1 "阿耀"))
        :ARG1 (s7and / and
            :op1 (s7f1 / 分卷
                :mod (s7m1 / 数学)
                :mod (s7ds / event :name (s7dn / name :op1 "DSE"))
                :mod (s7a1 / 所有)
                :temporal (s7iv1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7m2 / 化学)
                :mod s7ds
                :mod (s7a2 / 所有)
                :temporal (s7iv2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7m3 / 英文)
                :mod s7ds
                :mod (s7a3 / 所有)
                :temporal (s7iv3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7d / date-entity :month 4)
        :mod (s7yj / 已经)
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7a
        :ARG1 (s7sh / 试题 :mod (s7mn / 模拟) :mod (s7dl / 大量))
        :mod (s7hs / 还)
        :temporal s7d
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8w / organization :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8rr / have-reason-91
        :ARG1 (s8id / identity-91
            :ARG1 (s8ps / 压力)
            :ARG2 (s8bd / 坏事 :quant 1 :unit (s8j / 件))
            :polarity -
            :mod (s8bi / 并)
            :temporal (s8yt / 有时)
            :aspect state)
        :ARG2 (s8tj / 推动-01
            :ARG0 s8ps
            :ARG1 (s8rn / 人 :quant 1 :unit (s8gg / 个))
            :ARG2 (s8and / and
                :op1 (s8fh / 发挥-01
                    :ARG0 s8rn
                    :ARG1 (s8li / 力 :mod (s8sx / 所有) :possessor s8rn)
                    :aspect process)
                :op2 (s8bu / 爆发-01
                    :ARG0 s8rn
                    :ARG1 (s8xy / 小宇宙 :possessor s8rn)
                    :aspect process))
            :mod (s8zh / 只有)
            :mod (s8cj / 才)
            :aspect process))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d2)
        (s1d2 :overlap s1k)
        (s1k :overlap s1v)
        (s1v :before s1cj)
        (s1v :overlap s1z)
        (s1z :overlap s1dd)
        (s1dd :overlap s1cq)
        (s1dd :overlap s1g)
        (s1g :overlap s1ts)
        (s1g :before s1k2)
        (document-creation-time :before s2b)
        (s2b :before s2f)
        (s2f :overlap s2ny)
        (s2rd :before s2f)
        (s2rd :overlap s2lr)
        (s2rd :overlap s2hp)
        (s2lr :overlap s2gd)
        (s2lr :overlap s2gx)
        (s2gd :overlap s2ks)
        (s2jj :before s2ru)
        (s2jj :after s2tx)
        (s2tx :after s2cx)
        (document-creation-time :before s3j)
        (s3j :before s3z)
        (s3z :overlap s3id)
        (s3id :overlap s3pk)
        (s3rr :overlap s3rd)
        (s3rr :overlap s3tk)
        (s3rd :overlap s3lk)
        (s3rd :overlap s3lk2)
        (s3z :overlap s3rr)
        (s3d :overlap s3j)
        (document-creation-time :before s4t)
        (s4t :overlap s4tp)
        (s4tp :overlap s4kc)
        (s4t :before s4gv)
        (s4gv :overlap s4gan)
        (s4gan :overlap s4tw)
        (s4t :after s4q)
        (s4q :overlap s4hw)
        (s4hw :overlap s4hv)
        (document-creation-time :before s5r)
        (s5d :overlap s5r)
        (s5pp :before s5r)
        (s5pp :after s5kf)
        (s5yd :before s5kf)
        (s5ws :overlap s5pp)
        (s5wj :overlap s5ws)
        (s5ws :overlap s5hd)
        (document-creation-time :before s6wc)
        (s6wc :overlap s6lx)
        (s6wc :overlap s6jj)
        (s6zy :overlap s6wc)
        (document-creation-time :before s7d)
        (s7d :overlap s7wc)
        (s7wc :overlap s7zz)
        (document-creation-time :before s8b)
        (present-reference :overlap s8id)
        (s8tj :overlap s8id)
        (s8fh :overlap s8tj)
        (s8bu :overlap s8tj))
    :modal ((root :modal author)
        (author :full-affirmative s1k)
        (author :full-affirmative s1v)
        (author :full-affirmative s1cj)
        (author :full-affirmative s1z)
        (author :full-affirmative s1dd)
        (author :full-affirmative s1cq)
        (author :full-affirmative s1g)
        (author :full-affirmative s1k2)
        (author :full-affirmative s1ts)
        (author :full-affirmative s2b)
        (author :full-affirmative s2f)
        (author :full-negative s2rd)
        (author :full-affirmative s2lr)
        (author :full-affirmative s2gd)
        (author :full-affirmative s2ks)
        (author :full-affirmative s2jj)
        (author :full-affirmative s2tx)
        (author :full-affirmative s2cx)
        (author :full-affirmative s2ru)
        (author :full-negative s2gx)
        (author :full-affirmative s3z)
        (author :full-affirmative s3id)
        (author :full-affirmative s3rr)
        (author :full-affirmative s3rd)
        (author :full-affirmative s3tk)
        (author :full-affirmative s3pk)
        (author :full-affirmative s3j)
        (author :full-negative s3lk)
        (author :full-negative s3lk2)
        (author :full-affirmative s4t)
        (author :full-affirmative s4tp)
        (author :full-affirmative s4kc)
        (author :full-affirmative s4q)
        (author :full-affirmative s4gv)
        (author :full-affirmative s4gan)
        (author :full-affirmative s4tw)
        (author :full-affirmative s4hw)
        (author :full-affirmative s4hv)
        (author :full-affirmative s5r)
        (author :full-affirmative s5pp)
        (author :full-affirmative s5ws)
        (author :full-affirmative s5wj)
        (author :full-affirmative s5kf)
        (author :full-affirmative s5hd)
        (author :full-negative s6lx)
        (author :full-affirmative s6wc)
        (author :full-affirmative s6zy)
        (author :full-affirmative s6jj)
        (author :full-affirmative s7wc)
        (author :full-affirmative s7zz)
        (author :full-affirmative s8b)
        (author :full-negative s8id)
        (author :full-affirmative s8tj)
        (author :full-affirmative s8fh)
        (author :full-affirmative s8bu))
    :coref ((s1c :same-entity s2a)
        (s2a :same-entity s3a)
        (s3a :same-entity s4a)
        (s4a :same-entity s5ah)
        (s5ah :same-entity s6h)
        (s6h :same-entity s7a)
        (s7a :same-entity s8a)
        (s1w :same-entity s2w)
        (s2w :same-entity s8w)
        (s1u :same-entity s2zh)
        (s2zh :same-entity s4zh)
        (s2ch :same-entity s4cy)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1e / 考试
            :name (s1en / name :op1 "DSE")
            :mod (s1wp / 文凭
                :mod (s1zx / 中学)
                :mod (s1hk / 香港)))
        :temporal (s1d / date-entity :month 4 :day 21 :mod (s1j / 今日))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / publication :name (s1wn / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / person
            :quant (s1yi / 一)
            :unit (s1wei / 位)
            :mod (s1kc / 考生)
            :mod (s1wr / 维基人)
            :ARG0-of (s1cj / 参加-01
                :ARG1 s1e
                :frequency (s1ed / 二度)
                :aspect performance))
        :temporal s1d
        :aspect performance)
    :op3 (s1zy / 直言-01
        :ARG0 s1p
        :ARG1 (s1bu / but-91
            :ARG1 (s1big / 大-01
                :ARG1 (s1pr / 压力
                    :possessor s1p
                    :cause (s1r / 重考-00
                        :ARG1 s1e
                        :aspect performance))
                :aspect state)
            :ARG2 (s1jg / 坚定-01
                :ARG1 (s1g / 目标
                    :possessor s1p
                    :topic (s1ka / 考入-01
                        :ARG0 s1p
                        :ARG1 (s1uni / university
                            :name (s1un / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :manner (s1tm / 推移-01
                    :ARG0 (s1tj / 时间)
                    :aspect activity)
                :mod (s1zh / 只)
                :mod (s1yf / 愈发)
                :aspect process))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2p / individual-person :name (s2pn / name :op1 "阿耀"))
    :ARG2 (s2nw / publication :name (s2nwn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :quote s2b
        :op1 (s2fy / 发挥-01
            :ARG0 s2p
            :ARG1 (s2ks / 科 :quant (s2yi / 一))
            :manner (s2sc / 失常-01 :ARG1 s2ks :aspect state)
            :temporal (s2dse / 考试
                :name (s2dn / name :op1 "DSE")
                :mod (s2ny / 去年))
            :aspect performance)
        :op2 (s2rw / 入读-01
            :ARG0 s2p
            :ARG1 (s2zd / university
                :name (s2zdn / name :op1 "中大")
                :ARG1-of (s2hp / 希望-01 :ARG0 s2p :aspect state))
            :polarity -
            :aspect process)
        :op3 (s2ru / 入读-01
            :ARG0 s2p
            :ARG1 (s2zy / 专业
                :quant (s2yi2 / 一)
                :unit (s2ge / 个)
                :ARG1-of (s2gq / 感兴趣-01 :ARG0 s2p :polarity - :aspect state))
            :place (s2cu / university :name (s2cun / name :op1 "城大"))
            :mod (s2zn / 只能)
            :aspect performance)
        :op4 (s2gd / 感到-01
            :ARG0 s2p
            :ARG1 (s2tk / 痛苦-01
                :ARG1 s2p
                :degree (s2sh / 十分)
                :aspect state)
            :aspect state)
        :op5 (s2xh / 下定决心-01
            :ARG0 s2p
            :ARG1 (and
                :op1 (s2tp / 退学-01 :ARG0 s2p :aspect performance)
                :op2 (s2cq / 重考-00 :ARG0 s2p :ARG1 s2dse :aspect performance))
            :temporal (s2hou / 后
                :op1 (s2rx / 入学-01 :ARG0 s2p :aspect performance))
            :mod (s2zh / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3cs / consecutive
    :op1 (s3zy / 直言-01
        :ARG0 (s3p / individual-person :name (s3pn / name :op1 "阿耀"))
        :ARG1 (s3bu / but-91
            :ARG1 (s3id / identity-91
                :ARG1 (s3zh / thing)
                :ARG2 (s3jd / 决定 :mod (s3tk / 痛苦-01 :aspect state))
                :aspect state)
            :ARG2 (s3tk2 / 痛苦-01
                :ARG1 s3p
                :mod (s3gg / 更)
                :cause (s3dz / 读-01
                    :ARG0 s3p
                    :ARG1 (s3sp / 专业
                        :ARG1-of (s3xh / 喜欢-01 :ARG0 s3p :polarity - :aspect state))
                    :place (s3xs / school)
                    :aspect activity)
                :aspect state))
        :aspect performance)
    :op2 (s3jr / 加入-01
        :ARG0 s3p
        :ARG1 (s3dy / 队伍
            :mod (s3ks / 考生
                :mod (s3dse / 考试 :name (s3dsen / name :op1 "DSE"))))
        :mod (s3cx / 重新)
        :temporal (s3ym / date-entity
            :month 10
            :mod (s3tui / 退-01
                :ARG1 (s3sq / 暑气)
                :polarity -
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4t / 提到-01
        :ARG0 (s4a / individual-person :name (s4an / name :op1 "阿耀"))
        :ARG1 (s4y / 原因
            :topic (s4ci / 坚持-01 :ARG0 s4a :aspect activity))
        :aspect performance)
    :op2 (s4b / 表示-01
        :ARG0 s4a
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4pp / person :mod (s4xd / 许多))
                :ARG1 (and
                    :op1 (s4en / 鼓励 :mod (s4md / 莫大))
                    :op2 (s4zc / 支持))
                :ARG2 s4a
                :mod (s4du / 都)
                :aspect performance)
            :ARG2 (s4sh / 感到-01
                :ARG0 (s4ls / 老师
                    :mod (s4zx / 中学)
                    :mod (s4sd / 时代)
                    :mod (s4yx / 一些))
                :ARG1 (and
                    :op1 (s4ce / 错愕-01 :ARG0 s4ls :aspect state)
                    :op2 (s4bj / 不解-00 :ARG0 s4ls :aspect state))
                :temporal (s4shi / 时
                    :op1 (s4tw / 听闻-01
                        :ARG0 s4ls
                        :ARG1 (s4cs / 事 :mod (s4cc / 此))
                        :aspect performance))
                :aspect state))
        :aspect performance)
    :op3 (s4q / 表示-01
        :ARG0 s4a
        :ARG1 (s4qq / 好玩-01
            :ARG1 (s4gm / 游戏
                :mod (s4rs / 人生)
                :mod (s4zcc / 这场))
            :condition (s4hv / have-91
                :ARG1 s4gm
                :ARG2 (s4dd / 大起大落)
                :aspect state)
            :quote s4q
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5and / and
    :op1 (s5e / 染疫-00
        :ARG1 (s5a / individual-person :name (s5an / name :op1 "阿耀"))
        :temporal (s5d / date-entity :year 2022 :mod (s5nd / 年底))
        :aspect performance)
    :op2 (s5gy / 渡过-01
        :ARG0 s5a
        :ARG1 (s5sd / date-entity :month 12 :day 25)
        :place (s5ct / building
            :name (s5cn / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :aspect performance)
    :op3 (s5cz / 坚持-01
        :ARG0 s5a
        :ARG1 (s5wsh / 温书-01 :ARG0 s5a :aspect activity)
        :mod (s5rr / 仍然)
        :condition (s5qk / 情况
            :mod (s5zy / 只有)
            :topic (s5lh / 胶囊 :mod (s5lhq / 连花清瘟)))
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5a
        :temporal (s5qian / 前
            :op1 (s5yd / date-entity :month 1 :day 1))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6and / and
    :op1 (s6lx / 落下-03
        :ARG0 (s6h / person
            :ARG1-of (s6zw / 作为-02
                :ARG2 (s6ed / 编者
                    :mod (s6wk / publication
                        :name (s6wkn / name :op1 "维基" :op2 "百科")))
                :aspect state))
        :ARG1 (s6gz / 工作 :place s6wk)
        :polarity -
        :mod (s6ye / 也)
        :mod (s6yd / 一点)
        :aspect performance)
    :op2 (s6wc / 完成-01
        :ARG0 s6h
        :ARG1 (s6mb / 计划
            :mod (s6mu / 目标)
            :possessor s6h
            :mod (s6zt / 专题
                :mod (s6us / country :name (s6usn / name :op1 "美国"))))
        :temporal (s6tm / 同时)
        :purpose (s6hx / 缓解-01
            :ARG1 (s6yl / 压力 :possessor s6h)
            :aspect process)
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7and / and
    :op1 (s7wc / 完成-01
        :ARG0 (s7a / individual-person :name (s7an / name :op1 "阿耀"))
        :ARG1 (and
            :op1 (s7m1 / 分卷
                :mod (s7s1 / 所有)
                :mod (s7x1 / 数学)
                :mod (s7e1 / 考试 :name (s7n1 / name :op1 "DSE"))
                :temporal (s7y1 / date-interval
                    :op1 (s7yy1 / date-entity :year 1980)
                    :op2 (s7yy2 / date-entity :year 2022)))
            :op2 (s7m2 / 分卷
                :mod (s7s2 / 所有)
                :mod (s7x2 / 化学)
                :mod (s7e2 / 考试 :name (s7n2 / name :op1 "DSE"))
                :temporal (s7y2 / date-interval
                    :op1 (s7yy3 / date-entity :year 1984)
                    :op2 (s7yy4 / date-entity :year 2022)))
            :op3 (s7m3 / 分卷
                :mod (s7s3 / 所有)
                :mod (s7x3 / 英文)
                :mod (s7e3 / 考试 :name (s7n3 / name :op1 "DSE"))
                :temporal (s7y3 / date-interval
                    :op1 (s7yy5 / date-entity :year 2012)
                    :op2 (s7yy6 / date-entity :year 2022))))
        :temporal (s7d / date-entity :month 4 :mod (s7cu / 初))
        :mod (s7yj / 已经)
        :aspect performance)
    :op2 (s7zz / 做-01
        :ARG0 s7a
        :ARG1 (s7sx / 试题
            :mod (s7ms / 模拟)
            :mod (s7dl / 大量))
        :mod (s7hw / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person :name (s8an / name :op1 "阿耀"))
    :ARG2 (s8nw / publication :name (s8nwn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8p / 压力)
            :ARG2 (s8bd / 坏事 :quant (s8yi / 一) :unit (s8jian / 件))
            :polarity -
            :frequency (s8yo / 有时)
            :quote s8b
            :aspect state)
        :ARG2 (s8pu / 推动-01
            :ARG0 s8p
            :ARG1 (s8ren / person :quant (s8yi2 / 一) :unit (s8ge / 个))
            :ARG2 (s8fy / 发挥-01
                :ARG0 s8ren
                :ARG1 (and
                    :op1 (s8lq / 力 :mod (s8all / 所有) :possessor s8ren)
                    :op2 (s8bf / 爆发-01
                        :ARG0 s8ren
                        :ARG1 (s8xy / 小宇宙 :possessor s8ren)
                        :aspect process))
                :aspect process)
            :mod (s8zy / 只有)
            :aspect process))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1d)
        (s1d :overlap s1k)
        (s1k :overlap s1v)
        (s1v :before s1cj)
        (s1v :overlap s1zy)
        (s1zy :overlap s1big)
        (s1big :overlap s1r)
        (s1jg :overlap s1big)
        (s1ka :overlap s1jg)
        (s1jg :overlap s1tm)
        (s1v :overlap s2b)
        (document-creation-time :before s2ny)
        (s2ny :overlap s2fy)
        (s2fy :after s2rx)
        (s2rx :after s2xh)
        (s2rw :overlap s2ru)
        (s2hp :overlap s2rw)
        (s2gd :overlap s2tk)
        (s2xh :overlap s2tp)
        (s2cq :overlap s2tp)
        (s2b :overlap s3zy)
        (s3zy :after s3jr)
        (s3ym :overlap s3jr)
        (s3ym :overlap s3tui)
        (s3tk2 :overlap s3dz)
        (s3id :overlap s3tk2)
        (s3xh :overlap s3dz)
        (s2b :overlap s4b)
        (s4t :after s4b)
        (s4b :overlap s4g)
        (s4sh :overlap s4tw)
        (s4b :after s4q)
        (document-creation-time :before s5d)
        (s5d :overlap s5e)
        (s5e :after s5gy)
        (s5sd :overlap s5gy)
        (s5cz :overlap s5wsh)
        (s5yd :before s5kf)
        (s1d :before s7d)
        (s7d :before s7wc)
        (s7zz :overlap s7wc)
        (s6wc :overlap s6lx)
        (s6tm :overlap s6wc)
        (s6hx :overlap s6wc)
        (s6zw :overlap s6lx)
        (s2b :overlap s8b)
        (s8i :overlap s8b)
        (s8pu :overlap s8i)
        (s8fy :overlap s8pu)
        (s8bf :overlap s8fy))
    :modal ((root :modal author)
        (author :full-affirmative s1k)
        (author :full-affirmative s1v)
        (author :full-affirmative s1cj)
        (author :full-affirmative s1zy)
        (author :full-affirmative s1big)
        (author :full-affirmative s1r)
        (author :full-affirmative s1ka)
        (author :full-affirmative s1tm)
        (author :full-affirmative s1jg)
        (author :full-affirmative s2b)
        (author :full-affirmative s2fy)
        (author :full-affirmative s2sc)
        (author :full-negative s2rw)
        (author :full-affirmative s2ru)
        (author :full-negative s2gq)
        (author :full-affirmative s2gd)
        (author :full-affirmative s2tk)
        (author :full-affirmative s2rx)
        (author :full-affirmative s2xh)
        (author :full-affirmative s2tp)
        (author :full-affirmative s2cq)
        (author :full-affirmative s2hp)
        (author :full-affirmative s3zy)
        (author :full-affirmative s3id)
        (author :full-affirmative s3tk2)
        (author :full-affirmative s3tk)
        (author :full-affirmative s3dz)
        (author :full-negative s3xh)
        (author :full-negative s3tui)
        (author :full-affirmative s3jr)
        (author :full-affirmative s4t)
        (author :full-affirmative s4ci)
        (author :full-affirmative s4b)
        (author :full-affirmative s4g)
        (author :full-affirmative s4sh)
        (author :full-affirmative s4ce)
        (author :full-affirmative s4bj)
        (author :full-affirmative s4tw)
        (author :full-affirmative s4q)
        (author :full-affirmative s4qq)
        (author :full-affirmative s4hv)
        (author :full-affirmative s5e)
        (author :full-affirmative s5gy)
        (author :full-affirmative s5cz)
        (author :full-affirmative s5wsh)
        (author :full-affirmative s5kf)
        (author :full-negative s6lx)
        (author :full-affirmative s6zw)
        (author :full-affirmative s6wc)
        (author :full-affirmative s6hx)
        (author :full-affirmative s7wc)
        (author :full-affirmative s7zz)
        (author :full-affirmative s8b)
        (author :full-negative s8i)
        (author :full-affirmative s8pu)
        (author :full-affirmative s8fy)
        (author :full-affirmative s8bf))
    :coref ((s1p :same-entity s2p)
        (s2p :same-entity s3p)
        (s3p :same-entity s4a)
        (s4a :same-entity s5a)
        (s5a :same-entity s6h)
        (s6h :same-entity s7a)
        (s7a :same-entity s8a)
        (s1w :same-entity s2nw)
        (s2nw :same-entity s8nw)
        (s1e :same-entity s2dse)
        (s2dse :same-entity s3dse)
        (s1uni :same-entity s2zd)
        (s1r :same-event s2cq)
        (s1pr :same-entity s6yl)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and-91
    :op1 (s1x / 开考-01
        :ARG1 (s1x2 / 考试
            :name (s1n / name
                :op1 "香港"
                :op2 "中学"
                :op3 "文凭"
                :op4 "考试"
                :op5 "（DSE）"))
        :temporal (s1x22 / 今日
            :time (s1d / date-entity
                :month 4
                :day 21))
        :aspect performance)
    :op2 (s1x3 / 访问-01
        :ARG0 (s1n3 / newspaper
            :name (s1n4 / name
                :op1 "维基"
                :op2 "新闻"))
        :ARG1 (s1x6 / 人
            :ARG0-of (s1x7 / 参加-01
                :ARG1 s1x2
                :frequency 2
                :aspect performance)
            :mod (s1x12 / 维基人)
            :quant (s1x4 / 一)
            :unit (s1x5 / 位))
        :aspect performance)
    :op3 (s1x24 / 直言-01
        :ARG0 (s1x25 / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1b / but-91
            :op1 (s1x8 / 重考-01
                :ARG1 (s1t / test
                    :name (s1n2 / name
                        :op1 "DSE"))
                :cause-of (s1x9 / 压力
                    :degree (s1x10 / 大)
                    :affectee (s1x21 / 其
                        :refer-person 3rd
                        :refer-number singular))
                :aspect habitual)
            :op2 (s1x11 / 坚定-01
                :ARG1 (s1x13 / 目标
                    :temporal (s1x14 / 推移-01
                        :ARG1 (s1x15 / 时间)
                        :aspect process)
                    :mod (s1x17 / 考入-01
                        :ARG1 (s1u / university
                            :name (s1n5 / name
                                :op1 "香港"
                                :op2 "中文"
                                :op3 "大学"))
                        :aspect state)
                    :possessor s1x21)
                :aspect state
                :mod (s1x16 / 只)))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2x / 表示-01
    :ARG0 (s2p / person
        :name (s2n / name
            :op1 "阿耀")
        :mod (s2a / 化名))
    :ARG1 (s2a2 / and
        :op1 (s2x2 / 发挥-01
            :ARG0 s2p
            :manner (s2x5 / 失常)
            :aspect performance
            :place (s2t2 / test
                :name (s2n4 / name
                    :op1 "DSE")
                :temporal (s2x20 / 去年)
                :part-of (s2x3 / 科
                    :quant 1)))
        :op2 (s2x6 / 入读-01
            :op1 (s2h / have-cause-91)
            :ARG0 s2p
            :ARG2 (s2u / university
                :name (s2n5 / name
                    :op1 "中大"))
            :aspect performance
            :mod (s2x11 / 无法))
        :op3 (s2x21 / 入读-01
            :ARG1 (s2x7 / 专业
                :ARG1-of (s2x8 / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :degree (s2f / full-affirmative)
                    :aspect state)
                :part (s2u2 / university
                    :name (s2n6 / name
                        :op1 "城大"))
                :unit (s2x22 / 个)
                :quant (s2x23 / 一))
            :mod (s2x18 / 只能)
            :aspect performance)
        :op4 (s2x12 / 痛苦-01
            :ARG0 s2p
            :ARG1 (s2x9 / 此)
            :degree (s2x13 / 十分)
            :aspect state)
        :op5 (s2x14 / 退学-01
            :ARG0 s2p
            :temporal (s2x15 / 后
                :op1 (s2x16 / 入学-01
                    :ARG0 s2p
                    :temporal (s2x10 / 月
                        :quant 1
                        :unit (s2x17 / 个))
                    :aspect performance))
            :purpose (s2x19 / 重考-01
                :ARG1 (s2x4 / DSE)
                :aspect process)
            :aspect performance
            :temporal (s2x24 / 最后)
            :mod (s2x25 / 下定决心)))
    :ARG2 (s2n2 / newspaper
        :name (s2n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3b2 / but-91
        :ARG1 (s3x16 / 直言-01
            :ARG0 (s3p / person
                :name (s3n / name
                    :op1 "阿耀"))
            :ARG1 (s3i2 / identity-91
                :ARG1 (s3x20 / 这
                    :refer-number singular)
                :ARG2 (s3x21 / 决定
                    :quant (s3x23 / 一)
                    :unit (s3x24 / 个)
                    :cause-of (s3x17 / 痛苦-01)))
            :aspect performance)
        :ARG2 (s3x18 / 痛苦-01
            :ARG0 (s3x19 / 他
                :refer-person 3rd
                :refer-number singular)
            :cause (s3x22 / 读-01
                :ARG1 (s3x25 / 专业
                    :ARG1-of (s3x26 / 喜欢-01
                        :polarity -
                        :aspect state))
                :place (s3x27 / 学校
                    :ARG1-of (s3x28 / 喜欢-01
                        :polarity -
                        :aspect state))
                :aspect state)
            :aspect state
            :degree (s3x9 / 更)))
    :op2 (s3x / 加入-01
        :ARG0 s3x19
        :ARG1 (s3x3 / 队伍
            :mod (s3x4 / 考生
                :mod (s3d / DSE)))
        :ARG0-of (s3x2 / 重新-01)
        :aspect performance
        :temporal (s3m / month
            :time (s3x6 / 十月)
            :mod (s3x5 / 暑气
                :ARG1-of (s3x8 / 退-01
                    :aspect performance)))))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 表示-01
        :ARG0 (s4p / person
            :name (s4n3 / name
                :op1 "阿耀"))
        :ARG1 (s4x22 / 给-01
            :ARG0 (s4a3 / and
                :op1 (s4x28 / 同学
                    :place (s4u2 / university
                        :name (s4n2 / name
                            :op1 "城大")))
                :op2 (s4x27 / 朋友
                    :place (s4u / university
                        :name (s4n / name
                            :op1 "中大"))))
            :ARG1 (s4a2 / and
                :op1 (s4x25 / 鼓励
                    :mod (s4x26 / 莫大))
                :op2 (s4x24 / 支持))
            :ARG2 (s4x23 / 他
                :refer-number singular
                :refer-person 3rd))
        :topic (s4x2 / 原因
            :mod (s4x3 / 坚持)
            :ARG1-of (s4x4 / 提到-01
                :aspect performance))
        :aspect performance)
    :ARG2 (s4x5 / 感到-01
        :ARG0 (s4x6 / 中学老师
            :quant "一些")
        :ARG1 (s4a / and
            :op1 (s4x7 / 错愕)
            :op2 (s4x8 / 不解))
        :temporal (s4x9 / 听闻-01
            :ARG1 (s4x10 / 事
                :quant (s4x11 / 此
                    :refer-number singular))
            :aspect performance)
        :aspect performance
        :topic-of (s4x12 / 表示-01
            :ARG0 (s4x13 / 阿耀)
            :ARG1 (s4q / quote
                :content (s4x14 / 好玩-01
                    :ARG0 (s4x15 / 人生
                        :ARG1-of (s4i2 / identity-91
                            :ARG2 (s4x16 / 游戏
                                :quant (s4x17 / 这)
                                :unit (s4x18 / 场))))
                    :aspect performance
                    :condition (s4x19 / 大起大落)))
            :aspect performance)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5c / consecutive
        :op1 (s5x / 染疫-00
            :ARG0 (s5i2 / individual-person
                :name (s5n / name
                    :op1 "阿耀"))
            :year (s5x2 / 2022
                :part-of (s5x3 / 年底))
            :aspect performance)
        :op2 (s5x7 / 渡过-01
            :ARG1 (s5f / festival
                :name (s5n2 / name
                    :op1 "圣诞"))
            :place (s5g / government-organization
                :name (s5n3 / name
                    :op1 "竹篙湾"
                    :op2 "检疫"
                    :op3 "中心"))
            :aspect performance)
        :temporal (s5x4 / 震荡-01
            :ARG0 (s5x6 / 疫情
                :mod (s5c2 / covid-19))
            :mod (s5x5 / 反复)
            :aspect performance)
        :mod (s5x8 / 不得不))
    :op2 (s5a2 / and
        :op1 (s5h / have-condition-91
            :op1 (s5x9 / 温书-00
                :ARG1-of (s5x12 / 坚持-01
                    :mod (s5x13 / 仍然)
                    :aspect state)
                :aspect performance)
            :op2 (s5h2 / have-91
                :ARG2 (s5p / product
                    :name (s5n5 / name
                        :op1 "连花清瘟"
                        :op2 "胶囊"))
                :mod (s5x14 / 只)))
        :op2 (s5x10 / 康复-01
            :temporal (s5x11 / 前
                :op1 (s5f2 / festival
                    :name (s5n4 / name
                        :op1 "元旦")))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 落下-01
        :ARG0 (s6x6 / 他
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6x7 / 编者
                :mod (s6x8 / 维基百科)))
        :ARG1 (s6w2 / 工作
            :mod (s6w3 / 维基百科))
        :degree (s6x2 / 一点)
        :aspect performance)
    :op2 (s6x3 / 完成-01
        :ARG0 s6x6
        :ARG1 (s6g / 计划
            :mod (s6g2 / 目标)
            :topic (s6t / 专题
                :mod (s6c / country
                    :name (s6n / name
                        :op1 "美国"))))
        :manner (s6x4 / 成功)
        :aspect performance)
    :temporal (s6t2 / 同时)
    :purpose (s6x5 / 缓解-01
        :ARG1 (s6y / 压力)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :ARG1 (s7x / 完成-01
        :ARG0 (s7p / person
            :name (s7n / name
                :op1 "阿耀"))
        :ARG1 (s7a2 / and
            :op1 (s7x2 / 分卷
                :ARG1 (s7d3 / date-interval)
                :mod (s7x3 / 数学)
                :mod (s7x4 / DSE)
                :mod (s7x9 / 至-01
                    :ARG1 (s7x10 / 2022年)
                    :ARG2 (s7x16 / 1980年)
                    :quant (s7x17 / 所有)))
            :op2 (s7x5 / 分卷
                :mod (s7d / DSE)
                :mod (s7x6 / 化学)
                :mod (s7x18 / 至-01
                    :ARG1 (s7x19 / 2022年)
                    :ARG2 1984
                    :quant (s7x20 / 所有)))
            :op3 (s7x7 / 分卷
                :mod (s7d2 / DSE)
                :mod (s7x8 / 英文)
                :mod (s7x21 / 至-01
                    :ARG1 (s7x22 / 2022年)
                    :ARG2 (s7x23 / 2012))))
        :aspect performance)
    :ARG2 (s7x12 / 做-01
        :ARG0 s7p
        :ARG1 (s7x13 / 试题
            :mod (s7x14 / 模拟)
            :quant (s7x15 / 大量)))
    :temporal (s7m / month
        :part (s7x11 / 初)
        :quant 4))

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "阿耀"))
    :ARG2 (s8n2 / newspaper
        :name (s8n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :quote (s8i3 / identity-91
        :ARG1 (s8x18 / 压力)
        :ARG2 (s8x15 / 坏事
            :unit (s8x16 / 件)
            :quant (s8x17 / 一))
        :cause (s8h / have-condition-91
            :ARG1 (s8x2 / 推动-01
                :ARG0 (s8x3 / 压力)
                :ARG1 (s8x4 / 人
                    :quant (s8x5 / 一)
                    :unit (s8x6 / 个))
                :ARG2 (s8a / and
                    :op1 (s8x7 / 发挥-01
                        :ARG1 (s8x8 / 力
                            :mod (s8x9 / 所有)
                            :possessor-of (s8x10 / 他
                                :refer-person 3rd
                                :refer-number singular))
                        :aspect performance)
                    :op2 (s8x11 / 爆发-01
                        :ARG0 (s8x12 / 小宇宙
                            :possessor-of (s8s / s8x16))
                        :aspect performance))
                :aspect process)
            :ARG2 (s8x13 / 压力))
        :temporal (s8x14 / 有时)
        :aspect state
        :degree downtoner)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1x11)
        (document-creation-time :before s1x)
        (present-reference :depends-on s1x17)
        (s2x14 :before s2x16)
        (s2x14 :after s2x19)
        (s2x6 :after s2x12)
        (s2x12 :after s2x14)
        (document-creation-time :before s2x)
        (s2x :before s2x2)
        (document-creation-time :overlap s3x18)
        (document-creation-time :depends-on s3x16)
        (document-creation-time :overlap s3x28)
        (document-creation-time :before s3x)
        (document-creation-time :depends-on s3x8)
        (document-creation-time :depends-on s4x14)
        (s3x16 :depends-on s4x4)
        (s4x4 :depends-on s4x)
        (s4x :before s4x22)
        (s4x22 :overlap s4x5)
        (s4x5 :after s4x12)
        (document-creation-time :overlap s5x2)
        (document-creation-time :overlap s5x)
        (s5x :after s5x3)
        (s5x3 :depends-on s5x6)
        (s5x3 :after s5x8)
        (s5x3 :depends-on s6t2)
        (s6t2 :depends-on s6x)
        (s6t2 :depends-on s6x3)
        (s5x8 :after s7x)
        (s7x :overlap s7x12)
        (s2x :depends-on s8x))
    :modal ((root :modal author)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x14)
        (author :full-affirmative s1x17)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x11)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :partial-negative s2x2)
        (author :full-negative s2x6)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x12)
        (author :full-affirmative s2x16)
        (author :full-affirmative s2x19)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x12)
        (root :modal author)
        (author :full-affirmative s3x16)
        (author :full-affirmative s3x18)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x26)
        (author :full-affirmative s3x28)
        (author :full-affirmative s3x22)
        (author :full-negative s3x8)
        (author :full-negative s3x8)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x9)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x8)
        (root :modal author)
        (author :full-negative s6x)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x5)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x12)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8p)
        (author :full-negative s8i3)
        (author :full-negative s8p)
        (s8p :full-affirmative s8x))
    :coref ((s1x6 :same-entity s1x25)
        (s1x6 :same-entity s2p)
        (s1x6 :same-entity s6x6)
        (s8x4 :same-entity s8x10)))

### Differences between run 1 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG0 newspaper; newspaper ... (37 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; name :op5 "DSE"; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG0 organization; organization; organization :name name; 访问-01 :ARG1 考生 ... (35 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; and :op1 发挥-01; 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test; test :name name ... (43 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG2 organization; organization; organization :name name; and :op1 发挥失常-01; 发挥失常-01; 发挥失常-01 :ARG0 individual-person; 发挥失常-01 :ARG1 科; 发挥失常-01 :place event; event; event :name name; 发挥失常-01 :temporal 去年 ... (40 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 决定 :quant 一; 一; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular ... (20 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; 决定 :quant 1; 痛苦-01 :ARG1 决定; identity-91 :aspect state; but-91 :ARG2 让-01; 让-01; 让-01 :ARG0 读-01; 读-01 :ARG0 individual-person; 喜欢-01 :ARG0 individual-person ... (20 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 鼓励 :mod 莫大; 给-01 :ARG2 他; 他; 他 :refer-number singular; 他 :refer-person 3rd; 表示-01 :topic 原因 ... (28 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :topic 提到-01; 提到-01 :ARG0 individual-person; 原因 :mod 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect activity; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 or; or ... (35 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization ... (36 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 individual-person; 染疫-00 :temporal 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022; and :op2 渡过-01; 渡过-01 :ARG0 individual-person; 渡过-01 :ARG1 圣诞; 圣诞; 渡过-01 :place building; building; building :name name; 渡过-01 :mod 不得不 ... (22 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (7 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 落下-03 :mod 作为-02; 作为-02; 作为-02 :ARG1 person; 作为-02 :ARG2 编者; 编者 :mod organization; organization; organization :name name; name :op1 "维基" ... (18 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (24 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :mod 所有; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (36 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG2 newspaper; newspaper; newspaper :name name; 表示-01 :quote identity-91; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (13 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG2 organization; organization; organization :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; 坏事 :quant 1; identity-91 :polarity -; identity-91 :mod 并; 并; have-reason-91 :ARG2 推动-01 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)); (直言-01(s3) :depends-on 提到-01(s4)) ... (22 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (访问-01(s1) :before 参加-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (大-01(s1) :overlap 重考-00(s1)); (大-01(s1) :overlap 坚定-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (坚定-01(s1) :before 考入-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (表示-01(s2) :before 发挥失常-01(s2)); (发挥失常-01(s2) :overlap 去年(s2)); (入读-01(s2) :before 发挥失常-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (入读-01(s2) :overlap 希望-01(s2)); (入读-01(s2) :overlap 感到-01(s2)); (入读-01(s2) :overlap 感兴趣-01(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (决心-01(s2) :before 入学-01(s2)); (决心-01(s2) :after 退学-01(s2)); (退学-01(s2) :after 重考-00(s2)); (author :full-affirmative 发挥失常-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 决心-01(s2)); (author :full-affirmative 重考-00(s2)) ... (66 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; name :op2 "中学"; name :op3 "文凭"; name :op4 "考试"; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG0 newspaper; newspaper ... (36 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 考试; 考试 :mod 文凭; 文凭; 文凭 :mod 中学; 中学; 文凭 :mod 香港; 香港; 开考-00 :temporal date-entity; date-entity :mod 今日; 开考-00 :aspect performance; and :op2 访问-01 ... (36 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name ... (41 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG2 publication; publication; publication :name name; 表示-01 :ARG1 s2and; s2and; s2and :quote 表示-01; s2and :op1 发挥-01; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 科; 科 :quant 一; 发挥-01 :manner 失常-01 ... (44 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 决定 :unit 个; 个; 痛苦-01 :cause 决定 ... (23 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; 决定 :mod 痛苦-01; identity-91 :aspect state; 痛苦-01 :ARG1 individual-person; 痛苦-01 :mod 更; 读-01 :ARG0 individual-person; 喜欢-01 :ARG0 individual-person ... (18 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and; and :op1 同学; 同学; 同学 :place university; university; university :name name; name; name :op1 "城大"; and :op2 朋友 ... (46 more)
  you have, the gold does not: s4and; s4and :op1 提到-01; 提到-01 :ARG0 individual-person; individual-person; individual-person :name name; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect activity; s4and :op2 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 person ... (47 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization ... (38 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :ARG1 individual-person; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022; date-entity :mod 年底; and :op2 渡过-01; 渡过-01 :ARG0 individual-person; 渡过-01 :ARG1 date-entity; date-entity; date-entity :month 12; date-entity :day 25; 渡过-01 :place building; building ... (22 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (6 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :ARG0 person; person; 作为-02 :ARG1 person; 作为-02; 作为-02 :ARG2 编者; 编者 :mod publication; publication; publication :name name; name :op1 "维基"; name :op2 "百科"; 作为-02 :aspect state; 落下-03 :ARG1 工作 ... (15 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and; and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 完成-01 :ARG1 and; and; and :op1 分卷; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年 ... (29 more)
  you have, the gold does not: s7andx; s7andx :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 完成-01 :ARG1 None; None; None :op1 分卷; 分卷 :mod 所有; 分卷 :mod 考试; 考试; 考试 :name name; name; name :op1 "DSE" ... (50 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person :name name; 表示-01 :ARG2 newspaper; newspaper; newspaper :name name; 表示-01 :quote identity-91; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 推动-01 :ARG1 人; 人; 人 :quant 一; 人 :unit 个 ... (18 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG2 publication; publication; publication :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :frequency 有时; identity-91 :quote 表示-01; have-reason-91 :ARG2 推动-01; 推动-01 :ARG1 person ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (document-creation-time :before 表示-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)) ... (26 more)
  you have, the gold does not: (document-creation-time :overlap date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (访问-01(s1) :before 参加-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (大-01(s1) :overlap 重考-00(s1)); (坚定-01(s1) :overlap 大-01(s1)); (考入-01(s1) :overlap 坚定-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (访问-01(s1) :overlap 表示-01(s2)); (document-creation-time :before 去年(s2)); (去年(s2) :overlap 发挥-01(s2)); (发挥-01(s2) :after 入学-01(s2)); (入学-01(s2) :after 下定决心-01(s2)); (入读-01(s2) :overlap 入读-01(s2)); (希望-01(s2) :overlap 入读-01(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (下定决心-01(s2) :overlap 退学-01(s2)); (重考-00(s2) :overlap 退学-01(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 失常-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)) ... (63 more)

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
