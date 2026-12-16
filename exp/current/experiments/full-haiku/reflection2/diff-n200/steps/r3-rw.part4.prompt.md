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

- HARD FORMAT RULES. Breaking any of them costs whole sentences, which is worse than all content errors put together.
  - Write ONE graph per `# ::snt N` line. If a line holds two or more sentences, the root is `(sNa / and :op1 … :op2 …)`.
  - NEVER write `multi-sentence`. Both runs used it in zh-t0014, zh-t0015 and zh-t0016 (sentences 1, 6 and 14), and every time gold had `and`. Before you finish a graph, check that its root is not multi-sentence.
  - No `#` comments, `...` or `?` inside graphs. Write no prose before the first graph.
  - The first line of every graph is `(sN? / concept`.
  - EVERY `(` is followed by `variable / concept`. Each of these became a broken `None` node: `(have-org-role-92 :ARG2 …)` (zh-t0013 and zh-t0016 sentences 13 and 15, run 1), `(have-rel-role-92 …)`, `(identity-91 :ARG2 …)`, `(ordinal-entity …)`, `(and :op1 …)`, `(种)`, `(元)`. Write `:ARG1-of (s9h / have-org-role-91 …)` and `:unit (s4u / 种)`. Check every `(` before you finish.
  - NEVER write a bare word as a value. Wrong: `:mod 各`, `:mod 普遍`, `:mod 海葵`, `:mod 同样`, `:mod 所有`, `:mod 贞孝`, `:degree intensifier` (run 2 of zh-t0016 did this dozens of times). Right: `:mod (s2g / 各)`. Only Arabic numbers, `-`, `+` and quoted strings may be bare.
  - Never define the same variable twice in a document. A variable is `s` + sentence number + lowercase letters + optional digits, never a concept name. A repeated mention inside one sentence reuses the same variable.
  - Balance the parentheses. No spaces inside a concept. No `:modal-strength` inside a graph.
  - Use only the relations of the specification, plus `:end-state`, which gold uses. Never write `:poss`, `:location`, `:domain`, `:range`, `:distance`, `:consecutive`, `:conj`, `:level`, or `:time` outside a date-entity.
  - Never point `:quote` back to the node it hangs under.
- Discourse rolesets (have-cause-91, have-reason-91, but-91, have-condition-91, …), `and`, `or` and `consecutive` get NO `:aspect`.
- Tokens: each space-separated token is ONE concept, and modifiers hang off their head with `:mod`.
  - Never split a fused token. These stay whole: 这场, 这次, 该次, 每一辆, 头两次, 定义户, 另一条, 数码制式, 子公司, 首款, 头戴 (头戴-01), 不得人心, 大操大办, 国家级, 多家 and 反军政府. So do 遇袭-00, 事发-01, 停驶-00, 失联-01, 送院-00, 写道-01, 移除-01, 购自-01, 购入-01, 自制-01, 迁至-01, 改为-01, 回放-00, 染疫-00 and 行之有效-01.
  - Gold writes `-01` on most compounds and `-00` on some (染疫-00, 送院-00, 遇袭-00, 葬-00, 告吹-00, 回放-00, 一心-00, 开小差-00). It wrote 罹难-01, 半倒-01, 适逢-01, 外宿-01, 收礼-01, 着-01 and 不战而降-01.
  - Idioms count as one predicate: 不 战而降 → 不战而降-01; 不治 身亡 → 不治身亡-01.
  - Recorded splits:
    - 获批 → 批-01 (no ARG1 needed).
    - 批予 → (批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient)).
    - 售予 → 售-01.
    - 设于 → 设-01 with :ARG3 the place. 于 X 设有 Y → (设-01 :ARG1 Y :ARG3 X).
    - 水浸 → (浸-01 :ARG2 (水) :aspect process).
    - 多地 → (地 :mod (多)).
    - 不同 → 不同-01.
  - 启播 → (启-01 :ARG0 station :ARG1 (播-01 :aspect habitual)).
  - Recorded glues: 每 小时 → :frequency (每小时); 副 司长 → (副司长); 各 区 → (各区).
- Keep words in Chinese, exactly as written. Use no English concepts except the NE types and abstract concepts of the specification. Quantity units are Chinese words.
- Pronouns:
  - In zh-t0015, zh-t0016 and zh-t0017 gold wrote first-person and plural pronouns as `person`: 我 → (sNp / person :refer-person 1st :refer-number singular); 他们 → (person :refer-person 3rd :refer-number plural). Never use `thing` for a human pronoun.
  - In earlier documents gold kept 他, 其, 她 and 之 as word nodes with :refer-person and :refer-number.
  - Do not reuse the antecedent's variable for a pronoun.
- Indefinite 有 + noun as the subject (有 学校 强制 …, 有 学生 发 视频) → the noun with `:quant (sNx / 有)`. 有 is not a predicate here.
- Light verbs:
  - 进行 + event noun → the noun is the predicate and 进行 is dropped. 进行 改组 → (改组-01 :ARG0 X).
  - 有 + verb (有 自制 节目) → the verb (自制-01).
  - 作出 / 做出 要求 → in gold zh-t0016 作出-01 was kept, with :ARG1 (要求-02).
- Aspectual verbs: 开始 X and 继续 X → X is the head, and the aspectual verb hangs off it. 开始 面临 问题 → (面临-01 :ARG0 … :ARG1-of (开始-01 :aspect performance)). 继续 进行 → (进行-01 :ARG1-of (继续-01)). Gold did this in zh-t0017 sentences 6, 13 and 16.
- Keep the verb of every clause. 收入 来自 X → (来自-01 :ARG0 (收入) :ARG1 X).
- 无需 / 不 需 + verb → the verb with `:polarity -`, and no 需要 node: 无需 上班 → (上班-01 :ARG0 上班族 :polarity -).
- Cleft 是…的: X 是 由 A 设计 … 的 一种 金币 → no identity-91. The verb is the root: (设计-01 :ARG0 A :ARG1 X …). X 是 为了 Y → (identity-91 :ARG1 X :purpose Y).
- Change of state:
  - A 从 X 转型 为 Y → (转型-01 :ARG0 A :source X :end-state Y).
  - 改组 为 Y → (改组-01 :ARG1 thing :end-state Y).
  - 将 X 从 A 改为 B → (改为-01 :ARG1 X :ARG2 B :source A).
  - 对象 由 A 转移 为 B → (转移-01 :ARG1 对象 :ARG2 A :ARG3 B).
  - 降价 至 N → (降价-01 :ARG1 X :end-state money).
- Numbers:
  - Arabic digits are numbers: `:quant 173`. 半小时 → `:quant 0.5 :unit (小时)`.
  - Money: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)). Gold wrote 14 万元 as `:quant 14 :unit (万元)`. A Chinese-character amount stays a string: 一亿五千万 港元 → (monetary-quantity :quant "一亿五千万" :unit (港元)).
  - Counts of people with 万 (1760 万 人, 4 万 多 人) → keep the number as one word node: (人 :quant (sNq / 1760万)).
  - A denomination that names a kind of coin or stamp is not a monetary-quantity: 3 美元 金币 → (金币 :quant 3 :unit (s1u / 美元)).
  - Prices are monetary-quantity: 定价 3,499 美元 → (装置 :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元)))).
  - Chinese numerals: vague ones stay as words or strings: 两天 → `:quant (s12q / 两)`; 数 小时 → `:quant "数"`; 几 → (几). In zh-t0016 gold turned plain 五百 and 三 into digits: 五百 年 → `:quant 500`.
  - Classifier counts on nouns are digits: 两条 频道 → (频道 :quant 2 :unit (条)); 一 场 内战 → (内战 :quant 1 :unit (场)). 二度 参加 → `:frequency 2`.
  - Approximators stay as words: 约 100 → `:quant (约 :op1 100)`.
  - 大部分 X, 一些 X → (X :mod (大部分)). 小 部分 X → (X :quant (部分 :mod (小))). 所有 / 许多 → :quant or :mod (所有).
  - Put `:quant` and `:unit` directly on the noun: 一间 电视台 → (电视台 :quant 1 :unit (间)).
  - Earthquake magnitudes → seismic-quantity: 震级 达到 ML 7.2 级 → (达到-01 :ARG0 (震级) :ARG1 (seismic-quantity :quant 7.2 :unit (级))).
  - A count of events: 发生 7 次 地震 → (发生-01 :mod (frequency-quantity :quant 7 :unit (次))).
  - Temperatures: 3.3 度 → (度 :quant 3.3).
  - N 年 一 遇 (a once-in-N-years event) → (遇-01 :aspect habitual :frequency (temporal-quantity :quant 500 :unit (年))). Do not make 五百年一遇 a single node.
- Ordinals: 第二 辆 车 → (车 :ord (sNo / ordinal-entity :value 2 :unit (辆))). 首次 启动 → `:ord (sNo / ordinal-entity :value 1 :unit (次))` in zh-t0016. Fused 首款 → `:mod (首款)`.
- Records:
  - 创下 最高 / 创下 新高 → no 创下 node. The measured quantity gets (X :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最 or 新))). Gold did this in zh-t0016 sentences 7 and 9.
  - 1884 年 有 纪录 以来 → (纪录 :ARG1-of (have-start-91 :ARG2 (date-entity :year 1884))).
- Materials: 银质 硬币 → (硬币 :material (银质)).
- Possession and parts:
  - X 的 Y, with X the owner → (Y :possessor X).
  - Part and whole: nest the locations as a chain. 卑诗省 大 温哥华 地区 的 列治文 → (city 列治文 :part-of (local-region … :part-of (province 卑诗省))). In zh-t0013 gold put a whole administrative chain in one name: (county :name (name :op1 "花莲" :op2 "县" :op3 "秀林" …)).
  - Parts of a station: 黄大仙 站 的 大堂 和 月台 → (and :op1 大堂 :op2 月台 :part (station …)).
  - X 子公司 → (公司 :mod (子) :part X). 以军 → (军队 :possessor (country "以色列")).
- Office holders and relations: write `have-org-role-91` and `have-rel-role-91`, NOT the -92 of the specification. Gold used -91 in every document. Always give them a variable. ARG1 is the holder, ARG2 the org or the other person, ARG3 the role.
  - 政务司 司长 陈国基 → (individual-person :name … :ARG1-of (s13h / have-org-role-91 :ARG2 (government-organization "政务司") :ARG3 (s13r / 司长))). Do not attach the title with `:mod`.
  - 章建国 （ 即 章小蕙 之父 ） → (person :ARG1-of (have-rel-role-91 :ARG2 (person 章小蕙) :ARG3 (父))).
  - 同事 of the speaker → (同事 :ARG2-of (have-rel-role-91 :ARG1 speaker)).
  - 维基 新闻 记者 → (记者 :ARG1-of (have-rel-role-91 :ARG2 (newspaper "维基" "新闻"))).
- Modality (document level only): the conceiver is `author`. Write `(author :full-affirmative e)` for EVERY event, including events inside relative clauses and reported speech.
  - Negated events (不, 没, 没有, 未, 无法, 非, 不应, 不能, 不要, 无需) get `:polarity -` and `(author :full-negative e)`.
  - 无意 X → 无意-01 is itself the predicate.
  - 可能 and 似乎 → `(author :neutral-affirmative e)`; gold also kept `:mod (可能)`. 可以 (permission) → full-affirmative.
  - 难以 / 难 X → :polarity - on X and full-negative (gold zh-t0016: 难 以 大幅 提早 应对 → (应对-01 :polarity -)).
  - 应, 要, 会, 只能, 必须, 已, 仍 and 才能 stay as `:mod` words, or are dropped.
  - Modal and temporal triples always name an EVENT variable.
- Temporal group. Every event needs a temporal parent.
  - Link each main event, and each op of a root `and`, directly to `document-creation-time`: :before for past events, :overlap for states still true now. Gold zh-t0017 did this for nearly every clause.
  - Link subordinate events to their neighbour: `(s1b :overlap s1x)`. For X 后 Y write `(X :after Y)`.
  - Generic or habitual statements (五百年一遇, 位于, 邻近) → `(present-reference :overlap e)`.
  - A date-entity may also be linked, as in zh-t0016: `(document-creation-time :before s9d)` `(s9d :contained s9x)`. Either way the event must get a parent.
  - Never write `root :depends-on`.
  - 同年, 当年 or 同时 referring to a date already in the sentence → reuse that date variable.
- Coreference: gold is very sparse: zh-t0014 had 0 links, zh-t0016 2 and zh-t0017 5. Write at most about five links per document, only for clearly identical central participants.
  - Do NOT chain recurring generic nouns (学生, 学校, 政府, 当局, 暴雨, 雨势, 军政府) or recurring city names, and do not link repeated events.
  - Link each mention to the previous one. Never link different entities, `name` nodes, or a node to itself.
- Predicates: look up Chinese predicates before writing a sense.
  - Recorded senses: 贴出-01, 捐出-01, 刻有-01, 批准-01, 有限-01, 困难-01, 运-02, 离-02, 作为-02, 设-01, 讲-01, 无意-01, 有利于-01, 称-02, 表示-01, 指出-01, 指-02 (reported speech), 宣布-01, 称为-01, 估计-01, 承认-01, 来自-01, 居-02, 用于-01, 追溯-02, 处于-01, 限制-02, 落地-01, 加入-02, 发展-05, 属-02 (state), 收费-01, 想-01, 相同-01, 一样-01, 开考-01, 发挥-01, 落下-01, 重考-01, 配有-01, 批评-01, 发出-01, 至-02, 决定-01, 吸引-01, 升级-02, 降-01 (降 暴雨), 下-05 (下 暴雨, ARG0 the rain), 开往-01 (ARG0 the vehicle, ARG1 the source, ARG2 the goal), 隔-01 (一 河 之 隔 → 隔-01 :ARG1 (河 :quant 1)), 邻近-01 (ARG0 the thing near, ARG1 the landmark), 要求-02, 准备-02 and 告知-01.
  - 形容 with a "described as" phrase → 形容-03 (ARG2 the description). Gold also wrote 形容-01 once.
  - Adjectives used as predicates get a PropBank sense, never `-00` or bare: 大-01, 突然-01, 低-01, 严重-01, 强大-01, 精良-01, 稀少-01, 普遍-01, 低落-01, 高-02. Look them up.
  - 刻有: 硬币 正面 刻有 X → (刻有-01 :ARG1 (硬币) :ARG2 X :place (正面) :aspect state).
  - 限于: X 限于 Y → (限于-01 :ARG0 X :ARG1 Y).
  - 满足 条款 → (满足-01 :ARG2 条款). 告吹 → (告吹-00 :ARG0 计划).
  - 包括-01: ARG0 the whole, ARG1 the parts.
  - 需要 + verb → (需要-01 :ARG1 verb). 发生-01: the event is ARG1. 视 X 为 Y → 视-01 (ARG1 X, ARG2 Y).
  - 允许-01: ARG1 the action allowed.
  - 要求 someone to do something → 要求-02 (ARG0 the asker, ARG1 the askee, ARG2 the action).
  - 提醒 and 通知: as verbs → 提醒-01 and 通知-01; as nouns → bare 提醒 and 通知.
  - X 位于 Y → have-place-91 in zh-t0013; 位于-01 (ARG0 X, ARG1 Y) in zh-t0016.
  - 有 / 拥有 / 具有 meaning "has" → have-91 (ARG1 the possessor, ARG2 the thing). Never 有-03 or 拥有-01.
- Event nouns:
  - These get `-01`: 援助-01, 救援-01, 行动-01, 裁决-01, 解放-01, 倡议-01, 政变-01, 袭击-01, 进攻-01, 服务-01, 安排-01, 关注-01 and 授权-01 (as a verb).
  - These stay bare: 授权 (a noun), 申请, 争议, 计划 (a noun), 限制 (a noun), 考究, 反攻, 冲突 and 通知.
  - 收费 X → (X :mod (收费-01 :aspect state)). 起步 阶段 → (阶段 :temporal-of (起步-01)).
- Named operations and wars: 1027 行动, 1111 行动 → (war :name (name :op1 "1027" :op2 "行动")). Never (行动-01 :name …). 缅甸 内战 → (war :name "缅甸" "内战").
- Property predication: an adjective is itself the event, never have-mod-91.
  - Degree words: 很 / 极为 → `:degree (极为)` or `:mod (很)`. 非常 → (… :ARG1-of (have-degree-92 :ARG2 (非常))). 最X → (have-degree-91 :ARG1 thing :ARG2 (X) :ARG3 (最)).
- Possession and existence:
  - 在 X 有 Y, with X a location → exist-91 (ARG1 the location, ARG2 the thing) or have-91 with :place X.
  - 缅甸 有 N 人 需要 援助 → drop 有; the country goes on :place of the main event.
  - 没有 新 产品 发布 → (发布-01 :polarity -).
- Subsets and lists:
  - X、Y 等 Z → (Z :example (and :op1 X :op2 Y)), with no node for 等.
  - 其中 / 中, picking a subset → include-91 (ARG1 the subset, ARG2 the whole). 特别 是 X → :example X.
- Distributive coordination: 韩语 及 越南语 节目 时段 → (and :op1 (时段 … :medium 韩语) :op2 (时段 … :medium 越南语)). Alternatives → `or`.
- Relative-like trailing clauses attach to the object they describe, not to a new `and` op. 播放 三套 电视剧 ， 主要 购自 X → (电视剧 :ARG1-of (购自-01 :ARG2 X)).
- Coordinated subjects: X 联同 Y 宣布 → (宣布-01 :ARG0 (and X Y)). 斥资 X 收购 Y → (斥资-01 :ARG1 (收购-01) :ARG2 money).
- Speech:
  - Indirect speech → (表示-01 / 指-02 / 说-01 :ARG1 content).
  - A direct quotation in “ ” → :ARG1 content too. All the clauses of the quote go under that ARG1.
- Sources: 根据 X → (main :ARG1-of (have-source-91 :ARG2 X)). 据 X 显示 → (显示-01 :ARG0 X).
- Instruments and media: 以 X 语言 广播 → :medium language. 以 X 技术 → :instrument. 以 N 元 收购 → :instrument money. 使用 N 元 搭建 → (搭建-01 :manner (使用-01 :ARG1 money)).
- Times:
  - Gregorian dates → date-entity. Never invent a year.
  - Clock times: in zh-t0016 gold wrote `05h30m`, `23h44m`, `00h15m`, `00h00m`; earlier gold wrote `h7m58s18`. Keep the seconds when given.
  - weekday and dayperiod values are word nodes with variables, not quoted strings: (date-entity :weekday (s6w / 星期五) :dayperiod (s6p / 下午)).
  - 每晚 7 : 30 → (rate-entity-91 :ARG2 (date-entity :time …)).
  - 今后, 当时, 当年, 现时, 此前, 近年, 同时, 随后, 后来, 今年, 今日, 次年, 近期, 过去, 不久 and 至今 → `:temporal (word)`.
  - 截至, 到, 直至 + DATE → `:temporal (截至 :op1 date)`. NEVER make 截至 a predicate or the root (run 1 of zh-t0017 did this three times).
  - X 后 → (后 :op1 X). X 时 → (时 :op1 X). X 内 → (内 :op1 X). X 期间 → (期间 :op1 X). 随着 X → :temporal (随着 :op1 X). 2023 年 11 月 上旬 → (date-entity :year 2023 :month 11) with 上旬 on it.
  - 在 暴雨 中 → `:temporal (暴雨)`.
- Copulas and appositions:
  - 是, 为, 即 and 系 → identity-91 (ARG1 X, ARG2 Y).
  - Appositions → (X :ARG1-of (identity-91 :ARG2 Y)), including descriptive titles: 公立 医疗 机构 医管局 → (government-organization "医管局" :ARG1-of (identity-91 :ARG2 (机构 :mod 公立 :mod 医疗))).
  - A foreign name in parentheses → a second person node in an apposition.
  - 节目 《X》 → (show :name … :ARG1-of (identity-91 :ARG2 (节目))). 简称 X → (org :ARG1-of (简称-01 :ARG2 (X))).
- Discourse connectives:
  - Inline 因, 因为 and 受 X 影响 (而 Y) → `:cause` on the main event: (降-01 … :cause (影响-01 :ARG0 X)).
  - 所以, 因此, 有见于 and 令 X 得以 → have-reason-91 (ARG1 the result, ARG2 the cause); nest the chains of 所以. 导致 written as a verb → keep 导致-01 (ARG0 the cause, ARG1 the result).
  - When a sentence ends with "… 因此 Y", have-reason-91 is the ROOT, with ARG1 Y and ARG2 (and …) of the preceding clauses.
  - 但, 但是, 然而 and 虽然…但 → but-91 (ARG1 the first clause, ARG2 the contrast). A sentence that BEGINS with 不过 or 但 → (but-91 :ARG2 the whole sentence).
  - 尽管 X → `:concession` on the main event, or have-concession-91 when it joins two whole clauses.
  - A sentence that begins with 例如 → (have-example-91 :ARG2 the whole sentence).
  - X，而 Y 则 Z with contrasting subjects → contrast-91. Parallel 并, 又, 另外 and lists → `and`.
  - 不是 X 而是 Y → and-but. 除了 X 外, 还 Y → (subtract-91 :ARG1 Y :ARG2 X).
  - 于是, 然后, 随即 and 随后 linking a sequence of separate actions → consecutive. Gold zh-t0017 also used consecutive for "A 联合 起来 ， 向 B 发起 进攻" and "行动 继续 进行 ， X 落入 Y 之 手".
  - 以, 以便 and 为了 → `:purpose`.
  - 通过 X 来 Y → (Y :manner X). 必须 X 才能 Y → (Y :condition X).
  - 恰逢 X → `:temporal (恰逢 :op1 X)`.
- Named entities:
  - Include the type word that is part of the name, with one `:opN` per space-separated token: "黄大仙" "中心"; "深圳" "火车站".
  - A name written as ONE token stays ONE op: 中横公路 → :op1 "中横公路".
  - Leave out punctuation tokens.
  - A brand plus its generic noun forms one product name: M2 处理器 → "M2" "处理器".
  - A place word inside a name that belongs to another entity → `:place`. 广州 市 教育局 → (教育局 :place (city "广州")).
  - An abbreviation in parentheses → one name with an extra op ("联合国" "UN"), or an apposition.
  - Do not invent a country or province.
- NE type choices:
  - Persons → `person` or `individual-person` (gold used both).
  - Armies and armed groups (国防军, 缅军, 防卫军, 联盟, 若开 军部队) → military.
  - 政府 used as a common noun stays the word 政府. 港府 → (government-organization :name "港府"). 铸币局 → government-organization. 天文台 and 国家 行政 委员会 → organization.
  - The UN and its organs → international-organization. TV stations and companies → company. Programmes → broadcast-program. 圣诞 → festival. Languages → language (by :medium). Named earthquakes and storms (海葵, 黑雨) → earthquake / natural-disaster. Railway lines → railway-line, stations → station, roads → road.
  - 中国 → country. 台湾 → country-region or region. 香港 and 深圳 → city. 罗湖 → city-district. 广东 → province. 梵蒂冈 → country.
- Adverbs:
  - `:mod` words: 也, 亦, 又, 都, 均, 仍, 仍然, 已经, 还, 只, 仅, 曾, 原, 重新, 再次, 遂, 一直, 主要, 分别, 全面, 一度, 旗下, 陆续, 最后, 同样, 通常, 正如 and 随后.
  - `:manner`: 逐步, 逐渐, 相继, 轮流, 集中, 直接, 亲, 适度, 普遍, 暴力, 稳定, 一并 and 正面.
  - `:frequency`: 每天, 每年. `:extent`: 大幅, 广泛.
  - 为 X (for someone) → `:affectee X`.
- Aspect:
  - `habitual`: customs, rules, policies, regular broadcasting, and N年一遇.
  - `state`: identity-91, have-91, exist-91, have-place-91, 来自, 认为, 知道, 限于, 属, 讲 / 操 a language, 设有, 刻有, 位于, 邻近, 需要, 必要, descriptions of what an object carries, adjectives (大, 严重, 普遍, 强大), and results that persist (被 困, 浸泡, 漂浮, 停驶 in gold zh-t0016).
  - `performance`: single completed past actions (发布, 宣布, 启动, 暂停, 恢复, 占领, 夺取, 承认).
  - `process`: unfinished events under a plan or purpose, and ongoing changes (水浸, 倾泻, 准备).
  - `endeavor`: 计划 itself, and actions begun but not completed.
  - `activity`: ongoing processes (持续, 行驶, 维持, 排洪, 进行, 控制 as an ongoing hold, 伴随).

The practice material is given to you in 5 parts; this is part 4. The current notes already hold what you wrote from the earlier parts.

## Practice document 10 (zh-t0018)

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

I've run the PropBank lookups and checked the guidelines for discourse relations and coreference. The annotation follows, with the document-level relations at the end.

# ::snt 1
# sentence level graph:
(s1and / and
    :op1 (s1i / identity-91
        :ARG1 (s1a / 案
            :mod (s1y / 遇袭-00
                :ARG1 (s1c / 车队
                    :mod (s1o / organization
                        :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
                    :mod (s1l / local-region
                        :name (s1n2 / name :op1 "加沙")))
                :aspect performance))
        :ARG2 (s1e / 指-01
            :ARG2 (s1ev / 事件
                :mod (s1k / 空袭-01
                    :ARG0 (s1m / military
                        :name (s1n3 / name :op1 "以色列" :op2 "国防军"))
                    :ARG1 s1c
                    :quant 3
                    :unit (s1u / 次)
                    :instrument (s1dr / 无人机)
                    :mod (s1lx / 连续)
                    :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod "晚")
                    :aspect performance)))
        :aspect state)
    :op2 (s1pv / 提供-01
        :ARG0 s1c
        :ARG1 (s1h / 援助-01
            :ARG1 (s1f / 粮食
                :mod (s1rd / 人道)))
        :mod (s1zz / 正在)
        :temporal (s1dt / 当时)
        :place (s1cy / city
            :name (s1nc / name :op1 "代尔拜莱赫"))
        :aspect activity))

# ::snt 2
# sentence level graph:
(s2d / 导致-01
    :ARG0 (s2a / 袭击-01
        :mod (s2z / 这场)
        :aspect performance)
    :ARG1 (s2b / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2h / 人道)
            :possessor (s2t / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3and / and
    :op1 (s3p / 宣布-01
        :ARG0 (s3o / organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3s / 暂停-01
            :ARG0 s3o
            :ARG1 (s3x / 行动-01
                :mod (s3h / 人道)
                :ARG1 (s3ye / 援助-01
                    :place (s3g / local-region
                        :name (s3n2 / name :op1 "加沙")))
                :aspect performance)
            :aspect performance)
        :temporal (s3af / 后
            :op1 (s3e / 发生-01
                :ARG1 (s3ev / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3q / 指出-01
        :ARG0 s3o
        :ARG1 (s3k / 饶恕-01
            :polarity -
            :ARG1 (s3ac / 行为
                :mod (s3ad / and
                    :op1 (s3ga / 作为-02
                        :ARG1 (s3ll / 粮食)
                        :ARG2 (s3wp / 武器
                            :mod (s3wa / 战争)))
                    :op2 (s3gb / 袭击-01
                        :ARG1 (s3pe / 援助者
                            :mod (s3rd / 人道))))))
        :aspect state)
    :op3 (s3r / 表示-01
        :ARG0 (s3w / 领袖
            :mod (s3wo / 世界)
            :mod (s3wc / 各国))
        :ARG1 (s3t / 震惊-01
            :ARG0 s3w
            :aspect state)
        :aspect performance)
    :op4 (s3ct / 谴责-01
        :ARG0 s3w
        :ARG1 (s3kk / 事件
            :mod (s3ka / 空袭-01
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4and / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country
                :name (s4n / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :mod (s4lt / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4j / 坚持-01
        :ARG0 s4i
        :ARG1 (s4ei / identity-91
            :ARG1 (s4a / 空袭-01
                :mod (s4th / 这次)
                :aspect performance)
            :ARG2 (s4ii / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4q / have-reason-91
                    :ARG2 (s4w / 误以为-00
                        :ARG0 s4i
                        :ARG1 (s4y / 混入-01
                            :ARG1 (s4hm / 成员
                                :mod (s4wu / 武装)
                                :mod (s4hm2 / 哈马斯))
                            :ARG2 (s4cc / 车队)
                            :aspect performance)
                        :aspect performance))))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / and
    :op1 (s5f / 发动-01
        :ARG0 (s5h / organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5x / 行动-01
            :mod (s5nm / 阿克萨洪水))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5r / 反击-01
        :ARG0 (s5i / country
            :name (s5in / name :op1 "以色列"))
        :ARG1 s5h
        :mod (s5sj / 随即)
        :aspect performance)
    :op3 (s5y / 宣战-01
        :ARG0 s5i
        :ARG1 s5h
        :aspect performance)
    :op4 (s5z / 爆发-01
        :ARG1 (s5w / 战争
            :mod s5i
            :mod s5h)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / have-reason-91
    :ARG1 (s6m / 面临-01
        :ARG0 (s6g / local-region
            :name (s6gn / name :op1 "加沙" :op2 "地带"))
        :ARG1 (s6f / 饥荒
            :mod (s6dm / 人为)
            :mod (s6d / 大))
        :temporal (s6h / 此后)
        :aspect state)
    :ARG2 (s6b / 封锁-01
        :ARG0 (s6i / country
            :name (s6in / name :op1 "以色列"))
        :ARG1 s6g
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7d2 / 身亡-01
    :ARG0 (s7w / 人员
        :quant 173
        :unit (s7u / 名)
        :mod (s7g / 工作)
        :possessor (s7org / international-organization
            :name (s7nn / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (s7id / identity-91
                :ARG2 (s7ab / organization
                    :name (s7an / name :op1 "UNRWA")))
            :ARG0-of (s7pv / 提供-01
                :ARG1 (s7yy / 援助-01
                    :mod (s7hr / 人道主义))
                :affectee (s7p / 平民
                    :mod (s7lc / 加沙))
                :aspect performance)))
    :place (s7bg / 行动)
    :temporal (s7d / date-entity :year 2024 :month 4 :day 2)
    :mod (s7yi / 已)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8and / and
    :op1 (s8t / 通过-01
        :ARG0 (s8j / 法官
            :possessor (s8ia / international-organization
                :name (s8ian / name :op1 "联合国" :op2 "国际法院"))
            :ARG0-of (s8sh / 审理-01
                :ARG1 (s8cs / 案
                    :mod (s8sa / 南非))
                :aspect performance))
        :ARG1 (s8rr / 裁决-01
            :mod (s8lp / 临时))
        :mod (s8yi / 一致)
        :temporal (s8f / 前
            :op1 (s8sf / 事发-01
                :aspect performance)
            :quant (s8q / 3)
            :unit (s8v / 天))
        :aspect performance)
    :op2 (s8yq / 要求-01
        :ARG0 s8rr
        :ARG1 (s8is / country
            :name (s8isn / name :op1 "以色列"))
        :ARG2 (s8ad / and
            :op1 (s8bz / 保证-01
                :ARG1 (s8jn / 进入-01
                    :ARG0 (s8wz / 物资
                        :mod (s8jy / 救援))
                    :ARG1 (s8gz / local-region
                        :name (s8gzn / name :op1 "加沙"))
                    :manner (s8bh / 阻碍-01
                        :polarity -)
                    :aspect performance)
                :aspect state)
            :op2 (s8bz2 / 保证-01
                :ARG1 (s8sy / 供应-01
                    :ARG1 (s8sw / 水电)
                    :aspect state)
                :aspect state)
            :op3 (s8zs / 展开-01
                :ARG1 (s8rh / 救援
                    :mod (s8rr2 / 人道主义))
                :aspect performance))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9r / 裁决
        :mod (s9lp / 临时))
    :ARG1 (s9ab / and-but
        :op1 (s9ic / identity-91
            :polarity -
            :ARG1 (s9g / local-region
                :name (s9gn / name :op1 "加沙"))
            :ARG2 (s9cr / 危机
                :ARG1-of (s9mf / 面临-01
                    :ARG0 s9g
                    :ARG1 (s9ff / 饥荒
                        :mod (s9dd / 大))
                    :mod (s9zz / 正)
                    :aspect state)))
        :op2 (s9fa / 发生-01
            :ARG1 (s9fg / 饥荒
                :mod (s9dx / 大))
            :mod (s9zy / 正在)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :ARG0 (s10o / 观察员
        :possessor (s10in / international-organization
            :name (s10n / name :op1 "联合国")))
    :ARG1 (s10and / and
        :op1 (s10hr / have-reason-91
            :ARG1 (s10d / 死亡-01
                :ARG1 (s10p / 人
                    :quant 31)
                :place (s10g / local-region
                    :name (s10gn / name :op1 "加沙"))
                :mod (s10jj / 已经)
                :aspect performance)
            :ARG2 (s10or / or
                :op1 (s10nu / 营养不良-00
                    :aspect state)
                :op2 (s10tu / 脱水-00
                    :aspect performance)))
        :op2 (s10in2 / include-91
            :ARG1 (s10c / 人
                :quant 27
                :mod (s10ch / 儿童))
            :ARG2 s10p))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11and / and
    :op1 (s11id / identity-91
        :ARG1 (s11o / organization
            :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG2 (s11g / 组织
            :mod (s11hr / 人道主义)
            :ARG1-of (s11cb / 创办-01
                :ARG0 (s11p / individual-person
                    :name (s11pn / name :op1 "何塞" :op2 "安德烈斯")
                    :mod (s11ch / 厨师
                        :mod (s11fa / 著名))
                    :mod (s11rs / 餐馆老板))
                :aspect performance))
        :aspect state)
    :op2 (s11zl / 致力-01
        :ARG0 s11o
        :ARG1 (s11tg / 提供-01
            :ARG0 s11o
            :ARG1 (s11sy / 援助-01
                :mod (s11sh / 食品))
            :affectee (s11ax / and
                :op1 (s11d / 灾民
                    :ARG1-of (s11sv / 受到-01
                        :ARG1 (s11or / or
                            :op1 (s11zr / 自然灾害)
                            :op2 (s11wj / 武装冲突))))
                :op2 (s11r / 难民))
            :aspect performance)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12and / and
    :op1 (s12kh / 开火-01
        :ARG0 (s12sn / 狙击手
            :possessor (s12m / military
                :name (s12mn / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12c / 汽车
            :possessor (s12o / organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12f / 前
            :op1 (s12sf / 事发-01
                :aspect performance)
            :quant (s12q / 两)
            :unit (s12u / 天))
        :mod (s12zc / 曾)
        :aspect performance)
    :op2 (s12tc / 投诉-01
        :ARG0 s12o
        :ARG2 (s12is / country
            :name (s12in / name :op1 "以色列"))
        :mod (s12lk / 立刻)
        :aspect performance)
    :op3 (s12yq / 要求-01
        :ARG0 s12o
        :ARG1 (s12bz / 保障-01
            :ARG1 (s12an / 安全
                :possessor (s12rg / 人员
                    :mod (s12rh / 人道)
                    :mod (s12gz / 工作)))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13k / 卸下-01
    :ARG0 (s13o / organization
        :name (s13n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13fd / 粮食
        :quant (s13ap / 约
            :op1 100)
        :unit (s13ut / 公吨)
        :purpose (s13jy / 救援-01
            :mod (s13rh / 人道主义)))
    :source (s13sh / ship
        :mod (s13pt / 港口
            :mod (s13bu / 北部)
            :place (s13g / local-region
                :name (s13gn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13qf / 前
        :op1 (s13fa / 发生-01
            :ARG1 (s13k2 / 空袭-01
                :aspect performance))
        :quant (s13q / 一)
        :unit (s13u / 小时))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14w / 前往-01
    :ARG0 (s14ch / 货车
        :quant 1
        :unit (s14un / 辆)
        :possessor (s14o / organization
            :mod (s14g / 该)
            :mod (s14zu / 组织))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14wu / 物资
                :mod (s14ld / 救援-01))
            :aspect performance))
    :ARG1 (s14c / 仓库
        :ARG1-of (s14wz / 位于-01
            :ARG2 (s14cy / city
                :name (s14cn / name :op1 "代尔拜莱赫"))
            :aspect state)
        :purpose (s14cp / 存放-01
            :ARG1 (s14fd / 粮食
                :mod (s14jy / 救援-01))
            :aspect performance))
    :companion (s14e / 车队
        :ARG1-of (s14zt / 组成-01
            :ARG2 (s14cb / 汽车
                :quant 3
                :unit (s14ub / 辆))))
    :temporal (s14er / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15and / and
    :op1 (s15hit / 命中-01
        :ARG0 (s15mi / military
            :name (s15n / name :op1 "以军"))
        :ARG1 (s15cr / 汽车
            :ord (s15o1 / ordinal-entity :value 1 :unit (s15uu / 辆)))
        :instrument (s15dd / 导弹
            :mod (s15s / 小型)
            :mod (s15j / 精确制导)
            :mod (s15w / 无人机))
        :temporal (s15h / 后
            :op1 (s15ad / and
                :op1 (s15ut / 卸下-01
                    :ARG0 (s15cz / 车队)
                    :ARG1 (s15fd / 粮食))
                :op2 (s15lv / 离开-01
                    :ARG0 s15cz
                    :ARG1 (s15wh / 仓库))))
        :mod (s15zz / 首先)
        :aspect performance)
    :op2 (s15mv / 移动-01
        :ARG1 (s15ps / 人员
            :ARG1-of (s15cs / 存活-01
                :ARG0 s15ps
                :aspect state))
        :goal (s15c2 / 车
            :ord (s15o2 / ordinal-entity :value 2 :unit (s15uv / 辆)))
        :aspect performance)
    :op3 (s15tf / 逃跑-01
        :ARG0 s15ps
        :aspect performance)
    :op4 (s15hj / 呼救-01
        :ARG0 s15ps
        :ARG1 (s15sh / 上级)
        :instrument (s15wr / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16and / and
    :op1 (s16hit / 命中-01
        :ARG0 (s16mis / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity :value 2 :unit (s16un / 辆)))
        :temporal (s16h / 后
            :op1 (s16xw / 行驶-01
                :ARG0 s16c
                :duration (s16t / temporal-quantity
                    :quant (s16sh / 数十)
                    :unit (s16ut / 秒钟))
                :aspect activity))
        :mod (s16yy / 也)
        :aspect performance)
    :op2 (s16ds / distance-quantity
        :quant (s16ap / 约
            :op1 900)
        :unit (s16um / 米)
        :mod (s16jw / 仅有)
        :ARG1-of (s16lk / 离-02
            :ARG2 (s16hg / 击毁-01
                :ARG1 (s16ca / 汽车
                    :ord (s16o3 / ordinal-entity :value 1 :unit (s16u3 / 辆)))
                :aspect performance))))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17mv / 移动-01
        :ARG1 (s17s / 幸存者)
        :goal (s17c / 汽车
            :ord (s17o / ordinal-entity :value 3 :unit (s17u / 辆)))
        :purpose (s17k / 逃命-01
            :ARG0 s17s
            :aspect activity)
        :aspect performance)
    :ARG2 (s17and / and
        :op1 (s17bj / 遭到-01
            :ARG0 s17s
            :ARG1 (s17at / 袭击-01
                :ARG0 (s17wd / 无人机)
                :ord (s17o2 / ordinal-entity :value 3)
                :temporal (s17h / 后
                    :op1 (s17dl / 驶离-01
                        :ARG1 (s17c2 / 车
                            :ord (s17o4 / ordinal-entity :value 2))
                        :extent (s17dq / distance-quantity
                            :quant (s17ap / 约
                                :op1 1.6)
                            :unit (s17um / 公里))
                        :aspect performance)))
            :aspect performance)
        :op2 (s17sv / 身亡-01
            :ARG0 (s17w / 工作者
                :quant 7
                :unit (s17nm / 名)
                :mod (s17hm / 人道)
                :possessor (s17tc / 车队))
            :mod (s17qy / 全员)
            :aspect performance)))

# ::snt 18
# sentence level graph:
(s18and / and
    :op1 (s18l / 长-01
        :ARG1 (s18dz / 距离
            :mod (s18lf / 整个)
            :quant 2.43
            :unit (s18um / 公里))
        :aspect state)
    :op2 (s18mg / 命中-01
        :ARG1 (s18c / 车
            :mod (s18mi / 每一辆))
        :manner (s18zj / 精确)
        :aspect performance)
    :op3 (s18im / 命中-01
        :ARG1 (s18c2 / 车
            :ord (s18o / ordinal-entity :value 2))
        :mod (s18gg / 更)
        :manner (s18zi / 直接)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19but / but-91
    :ARG1 (s19gt / 得到-01
        :ARG0 (s19mil / military
            :name (s19mn / name :op1 "以军"))
        :ARG1 (s19qb / 情报
            :ARG1-of (s19cc / 称-02
                :ARG2 (s19fd / 发现-01
                    :ARG0 s19mil
                    :ARG1 (s19ar / 武装人员
                        :quant 1
                        :ARG0-of (s19hv / have-91
                            :ARG2 (s19qx / 枪械))
                        :location (s19gc / 货车
                            :mod (s19gb / 该)))
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s19xd / 下达-01
        :ARG0 (s19bm / 部门
            :ARG0-of (s19du / 负责-01
                :ARG1 (s19ss / 安全
                    :mod (s19rt / 路线))))
        :ARG1 (s19cm / 命令
            :purpose (s19ak / 攻击-01
                :ARG0 (s19op / 操作员
                    :mod (s19ud / 无人机))))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20zh / 指出-01
    :ARG0 (s20o / organization
        :name (s20n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20c / have-concession-91
        :ARG1 (s20f / 发动-01
            :ARG0 (s20mil / military
                :name (s20mn / name :op1 "以军"))
            :ARG1 (s20as / 袭击-01
                :ARG1 (s20cv / 车队))
            :place (s20dz / 地带
                :mod (s20dz2 / 去冲突))
            :aspect performance)
        :ARG2 (s20pb / 印有-01
            :ARG0 (s20sg / 标志
                :possessor (s20gr / 团体))
            :ARG1 (s20rf / 车顶)
            :mod (s20qc / 清楚)
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21and / and
    :op1 (s21fx / 分析-01
        :ARG0 (s21org / organization
            :mod (s21dy / 调查)
            :mod (s21bb / 报导)
            :name (s21nn / name :op1 "啤令猫"))
        :ARG1 (s21yx / 影像)
        :aspect performance)
    :op2 (s21bd / 报导-01
        :ARG0 s21org
        :ARG1 (s21ha / have-91
            :ARG1 (s21sp / 空袭
                :mod (s21th / 这次))
            :ARG2 (s21ft / 特征
                :mod (s21zk / 精准空袭
                    :possessor (s21il / country
                        :name (s21iln / name :op1 "以色列"))))
            :aspect state)
        :aspect performance)
    :op3 (s21c1 / identity-91
        :ARG1 (s21x1 / 坐标
            :possessor (s21v1 / 空袭
                :ord (s21o1 / ordinal-entity :value 1)))
        :ARG2 (s21q1 / string-entity :value "北纬31.4118°东经34.3231°")
        :aspect state)
    :op4 (s21c2 / identity-91
        :ARG1 (s21x2 / 坐标
            :possessor (s21v2 / 空袭
                :ord (s21o2 / ordinal-entity :value 2)))
        :ARG2 (s21q2 / string-entity :value "北纬31.4168°东经34.3290°")
        :aspect state)
    :op5 (s21c3 / identity-91
        :ARG1 (s21x3 / 坐标
            :possessor (s21v3 / 空袭
                :ord (s21o3 / ordinal-entity :value 3)))
        :ARG2 (s21q3 / string-entity :value "北纬31.4005°东经34.3115°")
        :aspect state))

# ::snt 22
# sentence level graph:
(s22and / and
    :op1 (s22xy / 相隔-01
        :ARG0 (s22p2 / 位置
            :possessor (s22a2 / 空袭
                :ord (s22o2 / ordinal-entity :value 2)))
        :ARG1 (s22y / 空袭
            :ord (s22o1 / ordinal-entity :value 1))
        :extent (s22e / distance-quantity :quant 800 :unit (s22um / 米))
        :aspect state)
    :op2 (s22z / 相隔-01
        :ARG0 (s22p3 / 空袭
            :ord (s22o3 / ordinal-entity :value 3))
        :ARG1 (s22w / 位置
            :possessor (s22a3 / 空袭
                :ord (s22o4 / ordinal-entity :value 2)))
        :extent (s22f / distance-quantity :quant 1.6 :unit (s22uk / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23and / and
    :op1 (s23ex / 指定-01
        :ARG0 (s23il / country
            :name (s23iln / name :op1 "以色列"))
        :ARG1 (s23rd / 道路
            :mod (s23yx / 遇袭-00
                :aspect performance))
        :ARG2 (s23ac / 道路
            :mod (s23hu / 人道主义援助)
            :mod (s23kx / 可用))
        :ARG1-of (s23hs / have-source-91
            :ARG2 (s23ochr / international-organization
                :name (s23ocn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")))
        :aspect performance)
    :op2 (s23ww / 位于-01
        :ARG1 (s23th / 遇袭-00
            :ord (s23o5 / ordinal-entity :value 3)
            :aspect performance)
        :ARG2 (s23gl / 公路
            :mod (s23zg / 这条))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24but / but-91
    :ARG1 (s24mv / 移送-01
        :ARG0 (s24rc / organization
            :name (s24rn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :possessor (s24o / organization
                :name (s24on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :mod (s24rh / 人道)
            :ARG0-of (s24cy / 穿着-01
                :ARG1 (s24bz / 装备
                    :mod (s24bh / 保护))))
        :goal (s24h / 医院
            :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨")
            :place (s24cy2 / city
                :name (s24cn / name :op1 "代尔" :op2 "拜莱赫")))
        :purpose (s24jz / 抢救-01
            :ARG1 s24w)
        :aspect performance)
    :ARG2 (s24bw / 不治身亡-01
        :ARG0 s24w
        :mod (s24zz / 全员)
        :temporal (s24zn / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25yb / 遗体)
    :goal (s25h / 医院
        :place (s25g / local-region
            :name (s25gn / name :op1 "加沙")
            :mod (s25nb / 南部)))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26yy / 运回-01
        :ARG1 (s26ps / 遗体
            :possessor (s26ws / 人员
                :quant 6
                :unit (s26un / 名)
                :mod (s26gw / 外籍)
                :mod (s26gg / 工作)))
        :path (s26eg / country
            :name (s26en / name :op1 "埃及"))
        :goal (s26yj / 国家
            :mod (s26yk / 原居))
        :temporal (s26d / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26zz / 葬-00
        :ARG1 (s26bg / 雇员
            :mod (s26pl / 巴勒斯坦))
        :place (s26lc / local-region
            :name (s26ln / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27and / and
    :op1 (s27y / include-91
        :ARG1 (s27p / person
            :quant 1
            :mod (s27pl / 巴勒斯坦)
            :ARG1-of (s27ld / 原居-01
                :place (s27cc / city
                    :name (s27cn / name :op1 "拉法")
                    :part-of (s27lg / local-region
                        :name (s27lgn / name :op1 "加沙" :op2 "南部")))
                :aspect state))
        :ARG2 (s27sv / 遇难者))
    :op2 (s27ry / 来自-01
        :ARG1 (s27pb / person :quant 1)
        :ARG2 (s27pl2 / country
            :name (s27pln / name :op1 "波兰"))
        :aspect state)
    :op3 (s27fr / 来自-01
        :ARG1 (s27pc / person :quant 1)
        :ARG2 (s27au / country
            :name (s27aun / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27hv / have-91
        :ARG1 (s27pd / person :quant 1)
        :ARG2 (s27gj / 国籍
            :mod (s27sw / 双重)
            :mod (s27us / and
                :op1 (s27ud / country
                    :name (s27udn / name :op1 "美国"))
                :op2 (s27ca / country
                    :name (s27can / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27rb / 来自-01
        :ARG1 (s27pe / person :quant 3)
        :ARG2 (s27ek / country
            :name (s27ekn / name :op1 "英国"))
        :mod (s27ls / 另外)
        :aspect state)
    :op6 (s27rf / 服役-01
        :ARG1 (s27tk / person
            :quant 2
            :mod (s27ug / 英国)
            :mod (s27jd / 人道))
        :place (s27mr / military
            :name (s27mrn / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27mm / 曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28c / contrast-91
    :ARG1 (s28yq / 要求-01
        :ARG0 (s28fm / 家属
            :possessor (s28aw / 工作者
                :mod (s28ao / 人道)
                :mod (s28ab / 澳大利亚)))
        :ARG1 (s28dq / 调查-01
            :ARG1 (s28sh / 事件
                :ARG1-of (s28wj / 涉及-01
                    :ARG2 (s28wg / 罪行
                        :mod (s28zz / 战争))))
            :aspect performance)
        :aspect performance)
    :ARG2 (s28ju / and
        :op1 (s28jt / 拒绝-01
            :ARG0 (s28ln / 家属
                :possessor (s28jy / 工作者
                    :mod (s28mj / 人道)
                    :mod (s28mk / 美加)))
            :ARG1 (s28qq / 接受-01
                :ARG1 (s28bq / 道歉
                    :ARG0 (s28ky / country
                        :name (s28kn / name :op1 "以色列"))))
            :aspect performance)
        :op2 (s28sy / 要求-01
            :ARG0 s28ln
            :ARG1 (s28ts / 停止-01
                :ARG0 (s28us / country
                    :name (s28un / name :op1 "美国"))
                :ARG1 (s28pv / 提供-01
                    :ARG0 s28us
                    :ARG1 (s28wp / 武器)
                    :affectee (s28ky2 / country
                        :name (s28kn2 / name :op1 "以色列"))
                    :aspect activity)
                :aspect performance)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29but / but-91
    :ARG1 (s29pl / 计划-01
        :ARG0 (s29o / organization
            :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29xt / 协调-01
            :ARG0 s29o
            :ARG1 (s29sp / 供应-01
                :ARG1 (s29fd / 粮食
                    :quant 340
                    :unit (s29un / 公吨))
                :affectee (s29pb / 平民
                    :mod (s29jg / 加沙))
                :aspect process)
            :aspect process)
        :aspect endeavor)
    :ARG2 (s29zh / 折返-01
        :ARG1 (s29qd / 船队
            :ord (s29od / ordinal-entity :value 2 :unit (s29ud / 队))
            :ARG0-of (s29yj / 运送-01
                :ARG1 (s29fh / 粮食
                    :mod (s29jh / 救援-01))
                :aspect performance))
        :goal (s29cy / country
            :name (s29cyn / name :op1 "塞浦路斯"))
        :temporal (s29dt / date-entity :month 4 :day 3)
        :temporal (s29af / 后
            :op1 (s29pw / 宣布-01
                :ARG0 s29o
                :ARG1 (s29zk / 暂停-01
                    :ARG0 s29o
                    :aspect performance)
                :aspect performance))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s3p)
               (document-creation-time :before s5f)
               (document-creation-time :before s7d2)
               (document-creation-time :before s8t)
               (document-creation-time :before s12kh)
               (document-creation-time :before s13k)
               (document-creation-time :before s15hit)
               (document-creation-time :before s16hit)
               (document-creation-time :before s17mv)
               (document-creation-time :before s24mv)
               (document-creation-time :before s26d)
               (document-creation-time :before s29zh)
               (present-reference :overlap s6m)
               (present-reference :overlap s9zz))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1pv)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3p)
            (author :full-affirmative s3q)
            (author :full-affirmative s3r)
            (author :full-affirmative s3ct)
            (author :full-negative s3k)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4j)
            (author :full-affirmative s5f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s5z)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s7d2)
            (author :full-affirmative s8t)
            (author :full-affirmative s8yq)
            (author :full-negative s9ic)
            (author :full-affirmative s9fa)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s11zl)
            (author :full-affirmative s12kh)
            (author :full-affirmative s12tc)
            (author :full-affirmative s12yq)
            (author :full-affirmative s13k)
            (author :full-affirmative s14w)
            (author :full-affirmative s15hit)
            (author :full-affirmative s15mv)
            (author :full-affirmative s16hit)
            (author :full-affirmative s17mv)
            (author :full-affirmative s17bj)
            (author :full-affirmative s17sv)
            (author :full-affirmative s18mg)
            (author :full-affirmative s18im)
            (author :full-affirmative s19gt)
            (author :full-affirmative s19xd)
            (author :full-affirmative s20zh)
            (author :full-affirmative s20f)
            (author :full-affirmative s21fx)
            (author :full-affirmative s21bd)
            (author :full-affirmative s22xy)
            (author :full-affirmative s22z)
            (author :full-affirmative s23ex)
            (author :full-affirmative s24mv)
            (author :full-affirmative s24bw)
            (author :full-affirmative s25y)
            (author :full-affirmative s26yy)
            (author :full-affirmative s26zz)
            (author :full-affirmative s27rf)
            (author :full-affirmative s28yq)
            (author :full-affirmative s29pl)
            (author :full-affirmative s29zh))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s20o)
            (s20o :same-entity s24o)
            (s24o :same-entity s29o)
            (s4i :same-entity s5i)
            (s5i :same-entity s6i)
            (s1k :same-event s3ka)
            (s3ka :same-event s13k2))
    :aspect-free-note-none)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / 案
        :mod (s1e / 遇袭-00
            :ARG1 (s1f / 车队
                :possessor (s1o / organization
                    :name (s1on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
                :ARG0-of (s1p / 提供-01
                    :ARG1 (s1ya / 援助-01
                        :ARG1 (s1fo / 粮食
                            :mod (s1rd / 人道)))
                    :place (s1dl / city :name (s1dln / name :op1 "代尔拜莱赫"))
                    :temporal (s1dd / 当时)
                    :aspect activity))
            :place (s1g / local-region :name (s1gn / name :op1 "加沙" :op2 "地带"))
            :temporal (s1t / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1w / 晚))
            :aspect performance))
    :ARG2 (s1x / 空袭-01
        :ARG0 (s1m / military :name (s1mn / name :op1 "以色列" :op2 "国防军"))
        :ARG1 s1f
        :quant 3
        :unit (s1u / 次)
        :instrument (s1d / 无人机)
        :mod (s1lx / 连续)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-reason-91
    :ARG1 (s2d / 身亡-01
        :ARG1 (s2w / 工作者
            :quant 7
            :unit (s2n / 名)
            :mod (s2r / 人道)
            :possessor (s2t / 车队))
        :mod (s2q / 全员)
        :aspect performance)
    :ARG2 (s2a / 袭击-01
        :mod (s2z / 这场)
        :ARG1 s2t
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3and / and
    :op1 (s3a / 宣布-01
        :ARG0 (s3o / organization :name (s3on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3ad / and
            :op1 (s3p / 暂停-01
                :ARG0 s3o
                :ARG1 (s3ac / 援助-01
                    :possessor s3o
                    :mod (s3hu / 人道)
                    :place (s3g / local-region :name (s3gn / name :op1 "加沙" :op2 "地带"))
                    :aspect performance)
                :aspect performance)
            :op2 (s3i / 指出-01
                :ARG0 s3o
                :ARG1 (s3r / identity-91
                    :ARG1 (s3b / 行为
                        :mod (s3ad2 / and
                            :op1 (s3w / 作为-02
                                :ARG1 (s3f2 / 粮食)
                                :ARG2 (s3wp / 武器 :mod (s3zh / 战争))
                                :aspect state)
                            :op2 (s3x / 袭击-01
                                :ARG1 (s3y / 援助者 :mod (s3hu2 / 人道))
                                :aspect performance)))
                    :ARG2 (s3fg / 饶恕-01 :polarity - :aspect state)
                    :aspect state)
                :aspect performance))
        :temporal (s3h / 后
            :op1 (s3f / 发生-01
                :ARG1 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3t / 表示-01
        :ARG0 (s3l / 领袖 :mod (s3ge / 世界) :mod (s3gu / 各国))
        :ARG1 (s3ta / and
            :op1 (s3sh / 震惊-00 :ARG1 s3l :aspect state)
            :op2 (s3n / 谴责-01 :ARG0 s3l :ARG1 s3e :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4ad / and
        :op1 (s4ac / 承认-01
            :ARG0 (s4c / country :name (s4cn / name :op1 "以色列"))
            :ARG1 (s4zr / 责任)
            :mod (s4li / 立刻)
            :aspect performance)
        :op2 (s4dy / 道歉-01
            :ARG0 s4c
            :aspect performance))
    :ARG2 (s4kp / 坚持-01
        :ARG0 s4c
        :ARG1 (s4id / identity-91
            :ARG1 (s4kz / 空袭-01
                :mod (s4zh / 这次)
                :aspect performance)
            :ARG2 (s4yi / 意外
                :mod (s4bx / 不幸)
                :ARG1-of (s4dh / have-reason-91
                    :ARG2 (s4wr / 误以为-00
                        :ARG0 s4c
                        :ARG1 (s4hc / 混入-01
                            :ARG0 (s4mm / 成员
                                :mod (s4wa / 武装)
                                :mod (s4h / organization :name (s4hn / name :op1 "哈马斯")))
                            :ARG1 (s4cc / 车队)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / 爆发-01
    :ARG1 (s5wa / 战争
        :ARG1 (s5ii / and
            :op1 (s5c / country :name (s5cn / name :op1 "以色列"))
            :op2 (s5h / organization :name (s5hn / name :op1 "哈马斯")))
        :aspect performance)
    :cause (s5k / consecutive
        :op1 (s5a / 发动-01
            :ARG0 s5h
            :ARG1 (s5ao / 行动-01
                :mod (s5nm / event :name (s5nn / name :op1 "阿克萨" :op2 "洪水"))
                :aspect performance)
            :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
            :aspect performance)
        :op2 (s5and / and
            :op1 (s5r / 反击-01 :ARG0 s5c :ARG1 s5ao :aspect performance)
            :op2 (s5y / 宣战-01 :ARG0 s5c :ARG1 s5h :aspect performance)))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6r / have-reason-91
    :ARG1 (s6f / 面临-01
        :ARG0 (s6g / local-region :name (s6gn / name :op1 "加沙" :op2 "地带"))
        :ARG1 (s6fa / 饥荒 :mod (s6rn / 人为) :mod (s6da / 大))
        :temporal (s6h / 此后)
        :mod (s6zz / 正)
        :aspect activity)
    :ARG2 (s6bl / 封锁-01
        :ARG0 (s6c / country :name (s6cn / name :op1 "以色列"))
        :ARG1 s6g
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7h / have-91
    :ARG1 (s7ua / international-organization
        :name (s7un / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
        :ARG0-of (s7p / 提供-01
            :ARG1 (s7aid / 援助-01
                :mod (s7rh / 人道主义)
                :affectee (s7pl / 平民 :mod (s7jz / 加沙))
                :aspect activity)
            :aspect activity)
        :ARG1-of (s7jc / 简称-01
            :ARG2 (s7ab / organization :name (s7abn / name :op1 "UNRWA"))))
    :ARG2 (s7w / 人员
        :mod (s7g / 工作)
        :quant 173
        :unit (s7m / 名)
        :ARG1-of (s7sd / 身亡-01
            :place (s7xing / 行动)
            :aspect performance))
    :temporal (s7dt / date-entity :year 2024 :month 4 :day 2)
    :mod (s7yi / 已)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8p / 通过-01
    :ARG0 (s8j / 法官
        :mod (s8ic / international-organization :name (s8icn / name :op1 "联合国" :op2 "国际法院")))
    :ARG1 (s8rd / 裁决
        :mod (s8lw / 临时)
        :ARG1 (s8yq / 要求-01
            :ARG0 s8j
            :ARG1 (s8is / country :name (s8isn / name :op1 "以色列"))
            :ARG2 (s8ac / and
                :op1 (s8bz / 保证-01
                    :ARG0 s8is
                    :ARG1 (s8jy / 进入-01
                        :ARG0 (s8wz / 物资 :mod (s8jy2 / 救援))
                        :ARG1 (s8gz / local-region :name (s8gzn / name :op1 "加沙"))
                        :mod (s8nb / 能够)
                        :manner (s8bh / 不受阻碍)
                        :aspect process)
                    :aspect performance)
                :op2 (s8bz2 / 保证-01
                    :ARG0 s8is
                    :ARG1 (s8ps / 供应-01
                        :ARG1 (s8sd / 水电)
                        :mod (s8ll / 基本)
                        :aspect activity)
                    :aspect performance)
                :op3 (s8zk / 展开-01
                    :ARG0 s8is
                    :ARG1 (s8jz / 救援 :mod (s8rh / 人道主义))
                    :aspect performance))
            :aspect performance)
        :aspect performance)
    :temporal (s8bf / 前 :op1 (s8tq / temporal-quantity :quant 3 :unit (s8dd / 天)))
    :manner (s8yy / 一致)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG0 (s9r / 裁决 :mod (s9lw / 临时))
    :ARG1 (s9ab / and-but
        :op1 (s9i / identity-91
            :ARG1 (s9g / local-region :name (s9gn / name :op1 "加沙"))
            :ARG2 (s9j / 危机 :mod (s9dy / 大饥荒))
            :polarity -
            :aspect state)
        :op2 (s9e / 发生-01
            :ARG1 (s9h / 饥荒 :mod (s9dy2 / 大))
            :mod (s9zz / 正在)
            :aspect activity))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :ARG0 (s10o / 观察员
        :mod (s10un / international-organization :name (s10unn / name :op1 "联合国")))
    :ARG1 (s10x / and
        :op1 (s10d / 死亡-01
            :ARG1 (s10p / 人 :quant 31)
            :place (s10gz / local-region :name (s10gzn / name :op1 "加沙"))
            :mod (s10yj / 已经)
            :ARG1-of (s10rs / have-reason-91
                :ARG2 (s10or / or
                    :op1 (s10yy / 营养不良-00 :aspect state)
                    :op2 (s10tl / 脱水-00 :aspect performance)))
            :aspect performance)
        :op2 (s10c / include-91
            :ARG1 (s10ch / 儿童 :quant 27)
            :ARG2 s10p))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11i / identity-91
    :ARG1 (s11o / organization :name (s11on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11z / 组织
        :mod (s11hm / 人道主义)
        :ARG1-of (s11cr / 创办-01
            :ARG0 (s11p / individual-person
                :name (s11pn / name :op1 "何塞" :op2 "安德烈斯")
                :mod (s11c / 厨师 :mod (s11ch / 著名))
                :mod (s11ll / 老板 :mod (s11lc / 餐馆)))
            :aspect performance)
        :ARG0-of (s11zh / 致力-01
            :ARG1 (s11tg / 提供-01
                :ARG0 s11o
                :ARG1 (s11ss / 援助-01
                    :ARG1 (s11fd / 食品)
                    :affectee (s11zm / and
                        :op1 (s11hm2 / 灾民
                            :ARG1-of (s11ys / 影响-01
                                :ARG0 (s11or / or
                                    :op1 (s11zh3 / 灾害 :mod (s11zh5 / 自然))
                                    :op2 (s11zh4 / 冲突 :mod (s11zh6 / 武装)))
                                :aspect performance))
                        :op2 (s11ny / 难民))
                    :aspect activity)
                :aspect activity)
            :aspect activity)))

# ::snt 12
# sentence level graph:
(s12and / and
    :op1 (s12f / 开火-01
        :ARG0 (s12q / 狙击手
            :possessor (s12m / military :name (s12mn / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12car / 汽车
            :possessor (s12o / organization :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12bf / 前 :op1 (s12tq / temporal-quantity :quant (s12n / 两) :unit (s12d / 天)))
        :mod (s12z / 曾)
        :aspect performance)
    :op2 (s12c2 / 投诉-01
        :ARG0 s12o
        :ARG2 (s12isr / country :name (s12isn / name :op1 "以色列"))
        :mod (s12l / 立刻)
        :aspect performance)
    :op3 (s12yq / 要求-01
        :ARG0 s12o
        :ARG1 s12isr
        :ARG2 (s12bz / 保障-01
            :ARG1 (s12an / 安全
                :possessor (s12gj / 人员 :mod (s12ko / 人道) :mod (s12gg / 工作)))
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13xi / 卸下-01
    :ARG0 (s13o / organization :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13lf / 粮食
        :quant (s13ap / 约 :op1 100)
        :unit (s13gt / 公吨)
        :purpose (s13jy / 救援-01 :mod (s13hm / 人道主义) :aspect activity))
    :source (s13bo / 货船
        :mod (s13p / 港口
            :mod (s13n / 北部)
            :place (s13g / local-region :name (s13gn / name :op1 "加沙" :op2 "地带"))))
    :temporal (s13bf / 前
        :op1 (s13tq / temporal-quantity :quant (s13y / 一) :unit (s13xs / 小时))
        :op2 (s13fa / 发生-01
            :ARG1 (s13x / 空袭-01 :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14t / 货车
        :quant 1
        :unit (s14ya / 辆)
        :possessor (s14o / 组织 :mod (s14gx / 该))
        :ARG0-of (s14yx / 运送-01
            :ARG1 (s14wz / 物资 :mod (s14jy / 救援))
            :aspect performance)
        :ARG1-of (s14hs / 护送-01
            :ARG0 (s14cd / 车队
                :ARG1-of (s14zs / 组成-01
                    :ARG2 (s14ct / 汽车 :quant 3 :unit (s14ct2 / 辆))
                    :aspect state))
            :aspect performance))
    :ARG1 (s14cc / 仓库
        :ARG0-of (s14wy / 位于-01
            :ARG1 (s14dl / city :name (s14dln / name :op1 "代尔拜莱赫"))
            :aspect state)
        :purpose (s14cp / 存放-01
            :ARG1 (s14gr / 粮食 :mod (s14jy2 / 救援))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15and / and
    :op1 (s15h / 命中-01
        :ARG0 (s15d / 无人机
            :possessor (s15m / military :mod (s15c2 / country :name (s15cn / name :op1 "以色列"))))
        :ARG1 (s15c / 汽车 :ord (ordinal-entity :value 1 :unit (辆)))
        :instrument (s15dm / 导弹 :mod (s15jx / 小型) :mod (s15zd / 精确制导))
        :mod (s15sw / 首先)
        :temporal (s15hou / 后
            :op1 (s15ab / and
                :op1 (s15xi / 卸下-01
                    :ARG0 (s15ch / 车队)
                    :ARG1 (s15lf / 粮食)
                    :aspect performance)
                :op2 (s15lk / 离开-01
                    :ARG0 s15ch
                    :ARG1 (s15cw / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15m2 / 移动-01
        :ARG1 (s15p / 人员
            :ARG0-of (s15cs / 存活-01 :aspect performance))
        :goal (s15c2b / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :aspect performance)
    :op3 (s15tp / 逃跑-01 :ARG0 s15p :aspect performance)
    :op4 (s15hj / 呼救-01
        :ARG0 s15p
        :ARG1 (s15sup / 上级)
        :instrument (s15wx / 无线电)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16h / 命中-01
    :ARG0 (s16m / 导弹)
    :ARG1 (s16c2 / 车 :ord (ordinal-entity :value 2 :unit (辆)))
    :temporal (s16hh / 后
        :op1 (s16xs / 行驶-01
            :ARG0 s16c2
            :duration (s16sq / temporal-quantity :quant (s16sh / 数十) :unit (s16sc / 秒钟))
            :aspect activity))
    :mod (s16y / 也)
    :mod (s16ex / 离-02
        :ARG0 s16c2
        :ARG1 (s16pos / 位置
            :place-of (s16kd / 击毁-01
                :ARG1 (s16c1 / 汽车 :ord (ordinal-entity :value 1 :unit (辆)))
                :aspect performance))
        :extent (s16dq / distance-quantity :quant (约 :op1 900) :unit (米))
        :mod (s16jj / 仅)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17mv / 移动-01
        :ARG1 (s17sv / 幸存者)
        :goal (s17c3 / 车 :ord (ordinal-entity :value 3 :unit (辆)))
        :aspect performance)
    :ARG2 (s17sd / 身亡-01
        :ARG1 (s17w / 工作者
            :quant 7
            :unit (s17u / 名)
            :mod (s17r / 人道)
            :possessor (s17t / 车队))
        :mod (s17qy / 全员)
        :cause (s17yu / 遭到-01
            :ARG0 s17t
            :ARG1 (s17xx / 袭击-01
                :ARG0 (s17wr / 无人机)
                :ARG1 s17t
                :ord (ordinal-entity :value 3 :unit (次))
                :temporal (s17hz / 后
                    :op1 (s17lz / 驶离-01
                        :ARG1 (s17c2 / 车 :ord (ordinal-entity :value 2 :unit (辆)))
                        :extent (s17dq / distance-quantity :quant 1.6 :unit (公里))
                        :aspect performance))
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18and / and
    :op1 (s18ex / 长达-00
        :ARG1 (s18dist / 距离
            :mod (s18q / 整个)
            :mod (s18tz / 追杀))
        :ARG2 (s18dq / distance-quantity :quant 2.43 :unit (公里))
        :aspect state)
    :op2 (s18hit / 命中-01
        :ARG1 (s18allc / 车 :mod (s18y / 每一辆))
        :mod (s18j / 精确)
        :aspect performance)
    :op3 (s18hit2 / 命中-01
        :ARG1 (s18c2 / 车 :ord (ordinal-entity :value 2 :unit (辆)))
        :mod (s18g / 更)
        :manner (s18zd / 直接)
        :aspect performance)
    :op4 (s18inc / include-91
        :ARG1 s18c2
        :ARG2 s18allc
        :aspect state))

# ::snt 19
# sentence level graph:
(s19b / but-91
    :ARG1 (s19and / and
        :op1 (s19c / 称-02
            :ARG0 (s19mil / military :mod (s19ch / country :name (s19chn / name :op1 "以色列")))
            :ARG1 (s19f / 发现-01
                :ARG0 s19mil
                :ARG1 (s19pp / 人员
                    :quant 1
                    :unit (s19nm / 名)
                    :mod (s19gf / 武装)
                    :ARG0-of (s19gc / 持有-01 :ARG1 (s19qq / 枪械) :aspect state))
                :aspect performance)
            :aspect performance)
        :op2 (s19lk / 离开-01
            :ARG0 (s19wk2 / 车队
                :possessor (s19zz / organization :name (s19zzn / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 (s19cw / 仓库)
            :manner (s19rt / 路线
                :ARG1-of (s19pz / 批准-01 :ARG0 s19mil :aspect performance))
            :aspect performance))
    :ARG2 (s19xd / 下达-01
        :ARG0 (s19bm / 部门
            :ARG0-of (s19fz / 负责-01
                :ARG1 (s19ss / 确保-01
                    :ARG1 (s19rt2 / 安全 :mod (s19lx / 路线)))))
        :ARG1 (s19cm / 命令
            :mod (s19atk / 攻击-01
                :ARG1 s19wk2
                :aspect performance))
        :ARG2 (s19op / 操作员 :mod (s19ud / 无人机))
        :mod (s19hs / 还是)
        :aspect performance)
    :ARG1-of (have-source-91
        :ARG2 (s19sh / 说法 :possessor s19mil)))

# ::snt 20
# sentence level graph:
(s20x1 / 指出-01
    :ARG0 (s20o / organization :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20c / have-concession-91
        :ARG1 (s20a / 发动-01
            :ARG0 (s20mil / military :mod (s20ch / country :name (s20chn / name :op1 "以色列")))
            :ARG1 (s20x / 袭击-01
                :ARG1 (s20wk / 车队)
                :place (s20z / 地带
                    :mod (s20q / 去冲突)
                    :ARG1-of (s20ctl / 控制-01
                        :ARG0 s20mil
                        :aspect performance))
                :aspect performance)
            :aspect performance)
        :ARG2 (s20b / 印有-01
            :ARG0 (s20lg / 标志
                :possessor (s20gr / 团体 :mod (s20gx / 该)))
            :ARG1 (s20tp / and
                :op1 (s20ct / 车顶 :part-of s20wk)
                :op2 (s20cm / 侧面 :part-of s20wk))
            :mod (s20cl / 清楚)
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21an / 分析-01
        :ARG0 (s21o / organization :name (s21on / name :op1 "啤令猫") :mod (s21dc / 调查))
        :ARG1 (s21img / 影像)
        :aspect performance)
    :op2 (s21rp / 报导-01
        :ARG0 s21o
        :ARG1 (s21b / 具有-01
            :ARG0 (s21ka / 空袭-01 :mod (s21zh / 这次) :aspect performance)
            :ARG1 (s21tz / 特征
                :mod (s21zj / 精准)
                :possessor (s21ist / country :name (s21isn / name :op1 "以色列")))
            :aspect state)
        :aspect performance)
    :op3 (s21i1 / identity-91
        :ARG1 (s21cc1 / 坐标
            :mod (s21gp1 / 全球定位)
            :possessor (s21x1 / 空袭-01 :ord (ordinal-entity :value 1 :unit (次)) :aspect performance))
        :ARG2 (s21cs1 / string-entity :value "北纬31.4118°东经34.3231°")
        :aspect state)
    :op4 (s21i2 / identity-91
        :ARG1 (s21cc2 / 坐标
            :mod (s21gp2 / 全球定位)
            :possessor (s21x2 / 空袭-01 :ord (ordinal-entity :value 2 :unit (次)) :aspect performance))
        :ARG2 (s21cs2 / string-entity :value "北纬31.4168°东经34.3290°")
        :aspect state)
    :op5 (s21i3 / identity-91
        :ARG1 (s21cc3 / 坐标
            :mod (s21gp3 / 全球定位)
            :possessor (s21x3 / 空袭-01 :ord (ordinal-entity :value 3 :unit (次)) :aspect performance))
        :ARG2 (s21cs3 / string-entity :value "北纬31.4005°东经34.3115°")
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 相隔-01
        :ARG0 (s22p1 / 位置
            :place-of (s22e1 / 空袭-01 :ord (ordinal-entity :value 2 :unit (次)) :aspect performance))
        :ARG1 (s22q1 / distance-quantity :quant 800 :unit (米))
        :aspect state)
    :op2 (s22c / 相隔-01
        :ARG0 (s22p2 / 空袭-01 :ord (ordinal-entity :value 3 :unit (次)) :aspect performance)
        :ARG1 (s22q2 / distance-quantity :quant 1.6 :unit (公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23d / 指定-01
        :ARG0 (s23i / country :name (s23in / name :op1 "以色列"))
        :ARG1 (s23r / 道路
            :place-of (s23ev / 遇袭-00
                :mod (s23tw / 头两次)
                :aspect performance))
        :ARG2 (s23ac / 道路
            :mod (s23ke / 可用)
            :mod (s23hm / 人道主义援助))
        :ARG1-of (have-source-91
            :ARG2 (s23og / international-organization
                :name (s23ogn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23jc / 简称-01
                    :ARG2 (s23oc / organization :name (s23ocn / name :op1 "OCHA")))))
        :aspect performance)
    :op2 (s23pb / 位于-01
        :ARG0 (s23t3 / 地点 :ord (ordinal-entity :value 3 :unit (次)))
        :ARG1 (s23bs / 旁边
            :part-of (s23gs / 公路 :mod (s23zt / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24m / 移送-01
        :ARG0 (s24rc / organization :name (s24rcn / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :possessor (s24o / organization :name (s24on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :mod (s24r / 人道)
            :ARG0-of (s24ch / 穿着-01
                :ARG1 (s24eq / 装备 :mod (s24bh / 保护))
                :aspect state))
        :ARG2 (s24hz / building
            :name (s24hzn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :place (s24dl / city :name (s24dln / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24jz / 抢救-01
            :ARG1 s24w
            :aspect activity)
        :aspect performance)
    :ARG2 (s24bs / 不治身亡-01
        :ARG1 s24w
        :mod (s24q / 全员)
        :mod (s24zz / 最终)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25t / 运-02
    :ARG1 (s25b / 遗体)
    :goal (s25h / building
        :mod (s25yy / 医院)
        :mod (s25n / 南部)
        :place (s25g / local-region :name (s25gn / name :op1 "加沙")))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-01
    :ARG1 (s26u / 运回-01
        :ARG1 (s26b / 遗体
            :possessor (s26w / 人员 :quant 6 :unit (名) :mod (s26wq / 外籍) :mod (s26gg / 工作)))
        :path (s26eg / country :name (s26egn / name :op1 "埃及"))
        :goal (s26og / country :mod (s26yj / 原居))
        :temporal (s26dt / date-entity :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26zz / 葬-00
        :ARG1 (s26ee / 雇员 :mod (s26pa / country :name (s26pan / name :op1 "巴勒斯坦")))
        :place (s26gz / local-region :name (s26gzn / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27inc / include-91
        :ARG1 (s27p / person :quant 1 :mod (s27pn / nationality :name (s27pnn / name :op1 "巴勒斯坦")))
        :ARG2 (s27yg / 遇难者))
    :op2 (s27f / 来自-01
        :ARG0 (s27p2 / person :quant 1)
        :ARG1 (s27pl / country :name (s27pln / name :op1 "波兰"))
        :aspect state)
    :op3 (s27g / 来自-01
        :ARG0 (s27p3 / person :quant 1)
        :ARG1 (s27au / country :name (s27aun / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27h / have-91
        :ARG1 (s27p4 / person :quant 1)
        :ARG2 (s27gj / 国籍
            :mod (s27sh / 双重)
            :mod (s27usca / and
                :op1 (s27us / country :name (s27usn / name :op1 "美国"))
                :op2 (s27ca / country :name (s27can / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27j / 来自-01
        :ARG0 (s27p5 / person :quant 3)
        :ARG1 (s27uk / country :name (s27ukn / name :op1 "英国"))
        :mod (s27ot / 另外)
        :aspect state)
    :op6 (s27s / 服役-01
        :ARG0 (s27e / 工作者
            :quant (s27lm / 两)
            :unit (s27mm / 名)
            :mod (s27uk2 / country :name (s27uk2n / name :op1 "英国"))
            :mod (s27rh / 人道)
            :mod (s27yg2 / 遇难))
        :location (s27mil / military :name (s27mn / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27zc / 曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28c / contrast-01
    :ARG1 (s28q1 / 要求-01
        :ARG0 (s28f1 / 家属
            :possessor (s28wa / 工作者
                :mod (s28ko / 人道)
                :mod (s28aus / nationality :name (s28ausn / name :op1 "澳大利亚"))))
        :ARG1 (s28dy / 调查-01
            :ARG1 (s28ev / 涉及-01
                :ARG0 (s28e / 事件)
                :ARG1 (s28z / 罪行 :mod (s28zh / 战争))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :ARG2 (s28and / and
        :op1 (s28ref / 拒绝-01
            :ARG0 (s28f2 / 家属
                :possessor (s28wb / 工作者
                    :mod (s28ko2 / 人道)
                    :mod (s28mj / nationality :name (s28mjn / name :op1 "美国" :op2 "加拿大"))))
            :ARG1 (s28jsz / 接受-01
                :ARG0 s28f2
                :ARG1 (s28dh / 道歉-01
                    :ARG0 (s28isr / country :name (s28isrn / name :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28q2 / 要求-01
            :ARG0 s28f2
            :ARG1 (s28dy2 / 调查-01
                :mod (s28dl / 独立)
                :aspect performance)
            :ARG2 (s28ss / 停止-01
                :ARG0 (s28usa / country :name (s28usan / name :op1 "美国"))
                :ARG1 (s28wp / 提供-01
                    :ARG0 s28usa
                    :ARG1 (s28wq / 武器)
                    :affectee s28isr
                    :aspect activity)
                :aspect performance)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29and / and
    :op1 (s29b / but-91
        :ARG1 (s29pl / 计划-01
            :ARG0 (s29o / organization :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1 (s29xt / 协调-01
                :ARG1 (s29gy / 供应-01
                    :ARG0 s29o
                    :ARG1 (s29fl / 粮食 :quant 340 :unit (s29gt / 公吨))
                    :ARG2 (s29pm / 平民 :mod (s29jz / 加沙))
                    :aspect activity)
                :aspect activity)
            :aspect endeavor)
        :ARG2 (s29zf / 折返-01
            :ARG0 (s29cd / 船队
                :mod (s29hb / 货船)
                :ord (ordinal-entity :value 2 :unit (队))
                :ARG0-of (s29qw / 前往-01
                    :ARG1 (s29jy / 加沙)
                    :purpose (s29yn / 运送-01
                        :ARG1 (s29lt / 粮食 :mod (s29rj / 救援))
                        :aspect process)
                    :aspect process))
            :ARG1 (s29ht / country :name (s29htn / name :op1 "塞浦路斯"))
            :temporal (s29dt / date-entity :month 4 :day 3)
            :temporal-after (s29h / 后)
            :aspect performance))
    :op2 (s29id1 / identity-91
        :ARG1 (s29yz / 运载-01
            :ARG0 s29cd
            :ARG1 (s29lt2 / 粮食 :quant (约 :op1 240) :unit (公吨))
            :aspect state)
        :ARG2 (s29pc / 批
            :ord (ordinal-entity :value 2)
            :part-of (s29yl / 粮食 :mod (s29hi / 援助)))
        :aspect state)
    :op3 (s29id2 / identity-91
        :ARG1 (s29pc1 / 批次
            :quant 100
            :unit (s29ut / 公吨)
            :ord (ordinal-entity :value 1))
        :ARG2 (s29pb / 批
            :ARG1-of (s29xi / 卸下-01
                :ARG0 s29o
                :source (s29pt / 港口 :mod (s29pn2 / 北部))
                :temporal (s29qq / 前 :op1 (s29kq / 空袭-01 :mod (s29bc / 本次) :aspect performance))
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1e)
               (s1e :overlap s1x)
               (s1e :overlap s1p)
               (s1p :overlap s1ya)
               (s1e :overlap s1i)
               (s1x :overlap s2a)
               (s2a :after s2d)
               (s2a :overlap s3e)
               (s3e :after s3a)
               (s3a :overlap s3p)
               (s3a :overlap s3t)
               (s3a :before s3f)
               (s3p :overlap s3ac)
               (s3p :overlap s3i)
               (s3i :overlap s3r)
               (s3r :overlap s3w)
               (s3r :overlap s3x)
               (s3r :overlap s3fg)
               (s3t :overlap s3sh)
               (s3t :overlap s3n)
               (s3a :after s4kp)
               (s4kp :overlap s4ac)
               (s4kp :overlap s4dy)
               (s4kp :overlap s4id)
               (s4id :overlap s4kz)
               (s4kp :overlap s4wr)
               (s4wr :overlap s4hc)
               (document-creation-time :before s5d)
               (s5d :overlap s5a)
               (s5a :overlap s5ao)
               (s5b :overlap s5a)
               (s5b :overlap s5r)
               (s5b :overlap s5y)
               (s5b :after s6f)
               (s6f :before s6bl)
               (document-creation-time :before s7dt)
               (s7dt :overlap s7h)
               (s7h :overlap s7sd)
               (s7h :overlap s7p)
               (s7p :overlap s7aid)
               (s8p :overlap s8yq)
               (s8yq :overlap s8bz)
               (s8yq :overlap s8bz2)
               (s8yq :overlap s8zk)
               (s8bz :overlap s8jy)
               (s8bz2 :overlap s8ps)
               (s9w :overlap s9i)
               (s9w :overlap s9e)
               (s9i :overlap s9e)
               (s10r :overlap s10d)
               (s10d :overlap s10yy)
               (s10d :overlap s10tl)
               (s11i :overlap s11cr)
               (s11i :overlap s11zh)
               (s11zh :overlap s11tg)
               (s11tg :overlap s11ss)
               (s11i :overlap s11ys)
               (s12f :overlap s12c2)
               (s12c2 :overlap s12yq)
               (s12yq :overlap s12bz)
               (s13xi :overlap s13fa)
               (s13fa :overlap s13x)
               (s13xi :overlap s13jy)
               (s14q :overlap s14yx)
               (s14q :overlap s14hs)
               (s14hs :overlap s14zs)
               (s14q :overlap s14cp)
               (s14q :overlap s14wy)
               (s15h :overlap s15xi)
               (s15xi :overlap s15lk)
               (s15h :overlap s15cs)
               (s15h :overlap s15m2)
               (s15m2 :overlap s15tp)
               (s15m2 :overlap s15hj)
               (s16h :overlap s16xs)
               (s16h :overlap s16ex)
               (s17mv :overlap s17sd)
               (s17sd :overlap s17yu)
               (s17yu :overlap s17xx)
               (s17xx :overlap s17lz)
               (s18hit :overlap s18ex)
               (s18hit :overlap s18hit2)
               (s19c :overlap s19f)
               (s19f :overlap s19gc)
               (s19c :overlap s19lk)
               (s19xd :overlap s19atk)
               (s19c :overlap s19xd)
               (s20x1 :overlap s20a)
               (s20a :overlap s20x)
               (s20x1 :overlap s20b)
               (s20b :overlap s20ctl)
               (s21an :overlap s21rp)
               (s21rp :overlap s21b)
               (s21b :overlap s21ka)
               (s22b :overlap s22c)
               (s22b :overlap s22e1)
               (s22c :overlap s22p2)
               (s23d :overlap s23ev)
               (s23d :overlap s23pb)
               (document-creation-time :before s24m)
               (s24m :overlap s24jz)
               (s24m :overlap s24bs)
               (document-creation-time :before s25t)
               (document-creation-time :before s26dt)
               (s26dt :overlap s26u)
               (s26u :overlap s26zz)
               (s27s :overlap s27f)
               (s27s :overlap s27g)
               (s27s :overlap s27h)
               (s27s :overlap s27j)
               (s28q1 :overlap s28dy)
               (s28dy :overlap s28ev)
               (s28q1 :overlap s28ref)
               (s28ref :overlap s28jsz)
               (s28jsz :overlap s28dh)
               (s28q1 :overlap s28q2)
               (s28q2 :overlap s28dy2)
               (s28q2 :overlap s28ss)
               (s28ss :overlap s28wp)
               (document-creation-time :before s29dt)
               (s29pl :overlap s29xt)
               (s29xt :overlap s29gy)
               (s29pl :overlap s29zf)
               (s29zf :overlap s29qw)
               (s29qw :overlap s29yn)
               (s29zf :overlap s29yz))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1e)
            (author :full-affirmative s1x)
            (author :full-affirmative s1p)
            (author :full-affirmative s1ya)
            (author :full-affirmative s2d)
            (author :full-affirmative s2a)
            (author :full-affirmative s3a)
            (author :full-affirmative s3p)
            (author :full-affirmative s3ac)
            (author :full-affirmative s3i)
            (author :full-affirmative s3r)
            (author :full-affirmative s3w)
            (author :full-affirmative s3x)
            (author :full-affirmative s3sh)
            (author :full-affirmative s3n)
            (author :full-affirmative s3t)
            (author :full-affirmative s3f)
            (author :full-negative s3fg)
            (author :full-affirmative s4ac)
            (author :full-affirmative s4dy)
            (author :full-affirmative s4kp)
            (author :full-affirmative s4id)
            (author :full-affirmative s4kz)
            (author :full-affirmative s4wr)
            (author :full-affirmative s4hc)
            (author :full-affirmative s5b)
            (author :full-affirmative s5a)
            (author :full-affirmative s5r)
            (author :full-affirmative s5y)
            (author :full-affirmative s5ao)
            (author :full-affirmative s6f)
            (author :full-affirmative s6bl)
            (author :full-affirmative s7h)
            (author :full-affirmative s7sd)
            (author :full-affirmative s7p)
            (author :full-affirmative s7aid)
            (author :full-affirmative s8p)
            (author :full-affirmative s8yq)
            (author :full-affirmative s8bz)
            (author :neutral-affirmative s8jy)
            (author :full-affirmative s8bz2)
            (author :full-affirmative s8zk)
            (author :full-affirmative s8ps)
            (author :full-affirmative s9w)
            (author :full-negative s9i)
            (author :full-affirmative s9e)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-affirmative s10yy)
            (author :full-affirmative s10tl)
            (author :full-affirmative s11i)
            (author :full-affirmative s11cr)
            (author :full-affirmative s11zh)
            (author :full-affirmative s11tg)
            (author :full-affirmative s11ss)
            (author :full-affirmative s11ys)
            (author :full-affirmative s12f)
            (author :full-affirmative s12c2)
            (author :full-affirmative s12yq)
            (author :full-affirmative s12bz)
            (author :full-affirmative s13xi)
            (author :full-affirmative s13jy)
            (author :full-affirmative s13fa)
            (author :full-affirmative s13x)
            (author :full-affirmative s14q)
            (author :full-affirmative s14yx)
            (author :full-affirmative s14hs)
            (author :full-affirmative s14zs)
            (author :full-affirmative s14cp)
            (author :full-affirmative s14wy)
            (author :full-affirmative s15h)
            (author :full-affirmative s15xi)
            (author :full-affirmative s15lk)
            (author :full-affirmative s15cs)
            (author :full-affirmative s15m2)
            (author :full-affirmative s15tp)
            (author :full-affirmative s15hj)
            (author :full-affirmative s16h)
            (author :full-affirmative s16xs)
            (author :full-affirmative s16ex)
            (author :full-affirmative s17mv)
            (author :full-affirmative s17sd)
            (author :full-affirmative s17yu)
            (author :full-affirmative s17xx)
            (author :full-affirmative s17lz)
            (author :full-affirmative s18ex)
            (author :full-affirmative s18hit)
            (author :full-affirmative s18hit2)
            (author :full-affirmative s19c)
            (author :full-affirmative s19f)
            (author :full-affirmative s19gc)
            (author :full-affirmative s19lk)
            (author :full-affirmative s19atk)
            (author :full-affirmative s19xd)
            (author :full-affirmative s20x1)
            (author :full-affirmative s20a)
            (author :full-affirmative s20x)
            (author :full-affirmative s20b)
            (author :full-affirmative s20ctl)
            (author :full-affirmative s21an)
            (author :full-affirmative s21rp)
            (author :full-affirmative s21b)
            (author :full-affirmative s21ka)
            (author :full-affirmative s22b)
            (author :full-affirmative s22c)
            (author :full-affirmative s22e1)
            (author :full-affirmative s22p2)
            (author :full-affirmative s23d)
            (author :full-affirmative s23ev)
            (author :full-affirmative s23pb)
            (author :full-affirmative s24m)
            (author :full-affirmative s24bs)
            (author :full-affirmative s24jz)
            (author :full-affirmative s25t)
            (author :full-affirmative s26u)
            (author :full-affirmative s26zz)
            (author :full-affirmative s27s)
            (author :full-affirmative s27f)
            (author :full-affirmative s27g)
            (author :full-affirmative s27h)
            (author :full-affirmative s27j)
            (author :full-affirmative s28q1)
            (author :full-affirmative s28dy)
            (author :full-affirmative s28ev)
            (author :full-negative s28ref)
            (author :full-affirmative s28jsz)
            (author :full-affirmative s28dh)
            (author :full-affirmative s28q2)
            (author :full-affirmative s28dy2)
            (author :full-affirmative s28ss)
            (author :full-affirmative s28wp)
            (author :full-affirmative s29pl)
            (author :full-affirmative s29xt)
            (author :full-affirmative s29gy)
            (author :full-affirmative s29zf)
            (author :full-affirmative s29qw)
            (author :full-affirmative s29yn)
            (author :full-affirmative s29yz))
    :coref ((s1o :same-entity s3o)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s19zz)
            (s19zz :same-entity s20o)
            (s20o :same-entity s24o)
            (s24o :same-entity s29o)
            (s1f :same-entity s2t)
            (s2t :same-entity s4cc)
            (s4cc :same-entity s15ch)
            (s15ch :same-entity s17t)
            (s17t :same-entity s19wk2)
            (s19wk2 :same-entity s20wk)
            (s2w :same-entity s17w)
            (s17w :same-entity s24w)
            (s1m :same-entity s12m)
            (s12m :same-entity s15m)
            (s15m :same-entity s19mil)
            (s19mil :same-entity s20mil)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8is)
            (s8is :same-entity s12isr)
            (s12isr :same-entity s23i)
            (s23i :same-entity s28isr)
            (s4h :same-entity s5h)
            (s1x :same-event s2a)
            (s2a :same-event s3e)
            (s3e :same-event s4kz)
            (s4kz :same-event s13x)
            (s13x :same-event s21ka))))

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; international-organization; international-organization :name name; 遇袭-00 :place local-region; identity-91 :ARG2 事件; 空袭-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; country :possessor armed-organization ... (38 more)
  you have, the gold does not: and; and :op1 identity-91; 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :mod organization; organization; organization :name name; 车队 :mod local-region; identity-91 :ARG2 指-01; 指-01; 指-01 :ARG2 事件; 空袭-01 :ARG0 military; military; military :name name ... (16 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: 导致-01; 导致-01 :ARG0 袭击-01; 导致-01 :ARG1 身亡-01; 工作者 :unit 名; 名; 工作者 :possessor 车队; 身亡-01 :mod 全员; 全员; 导致-01 :aspect performance
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 行动-01 :mod 援助-01; 行动-01 :place local-region; name :op2 "地带"; 行动-01 :possessor international-organization; 指出-01 :ARG0 international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :ARG0 粮食; 作为-02 :ARG1 武器 ... (18 more)
  you have, the gold does not: 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 行动-01 :ARG1 援助-01; 援助-01 :place local-region; 行动-01 :aspect performance; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 指出-01 :ARG0 organization; 行为 :mod and; 作为-02 :ARG1 粮食; 作为-02 :ARG2 武器; 指出-01 :aspect state ... (11 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 导致-01 :ARG1 意外; 导致-01; 导致-01 :ARG0 以为-01; 以为-01; 以为-01 :ARG0 country; 以为-01 :ARG1 混入-01; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :mod 立刻; but-91 :ARG2 坚持-01; have-reason-91 :ARG1 意外; have-reason-91; have-reason-91 :ARG2 误以为-00; 误以为-00; 误以为-00 :ARG0 country; 误以为-00 :ARG1 混入-01; 混入-01 :ARG1 成员; 成员 :mod 武装; 武装; 成员 :mod 哈马斯 ... (2 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 发动-01 :ARG1 event; event; event :name name; name :op1 "阿克萨"; name :op2 "洪水"; name :op3 "行动"; consecutive :op2 and; and :op1 予以-01; 予以-01 ... (15 more)
  you have, the gold does not: and :op1 发动-01; 发动-01 :ARG0 organization; organization; organization :name name; 发动-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 阿克萨洪水; 阿克萨洪水; and :op2 反击-01; 反击-01 :ARG0 country; 反击-01 :ARG1 organization; 反击-01 :mod 随即; 随即; and :op3 宣战-01 ... (6 more)
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 面临-01; 面临-01 :temporal 此后; 此后; have-reason-91 :ARG2 封锁-01
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG2 平民; 平民 :place local-region; local-region; local-region :name name; name :op1 "加沙" ... (7 more)
  you have, the gold does not: 人员 :mod 工作; 工作; 人员 :possessor international-organization; identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name :op1 "UNRWA"; 提供-01 :affectee 平民; 平民 :mod 加沙; 加沙; 提供-01 :aspect performance; 身亡-01 :place 行动 ... (2 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; name :op1 "南非"; 诉-00 :ARG1 country; country; country :name name; 诉-00 :ARG2 犯下-01 ... (46 more)
  you have, the gold does not: 法官 :possessor international-organization; 审理-01 :ARG0 法官; 审理-01 :ARG1 案; 案; 案 :mod 南非; 南非; 裁决-01 :mod 临时; 临时; 通过-01 :temporal 前; 事发-01 :aspect performance; 前 :quant 3; 3; 前 :unit 天; and :op2 要求-01 ... (13 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: and-but :op1 面临-01; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时; 裁决-01 :aspect performance; 写道-01 :aspect state
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; and-but :op1 identity-91; identity-91 :polarity -; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 面临-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 面临-01 :mod 正; 正; 面临-01 :aspect state ... (7 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 儿童; identity-91 :aspect state
  you have, the gold does not: 观察员 :possessor international-organization; 报告-01 :ARG1 and; and; and :op1 have-reason-91; have-reason-91; have-reason-91 :ARG1 死亡-01; 死亡-01 :mod 已经; 已经; have-reason-91 :ARG2 or; or :op1 营养不良-00; 营养不良-00; 营养不良-00 :aspect state; or :op2 脱水-00; 脱水-00 ... (3 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: identity-91 :ARG1 international-organization; international-organization; international-organization :name name; 创办-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "安德烈斯"; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and :op1 厨师; and :op2 老板; 老板 ... (31 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "安德烈斯"; individual-person :mod 厨师; 厨师 :mod 著名; individual-person :mod 餐馆老板; 餐馆老板; and :op2 致力-01; 致力-01; 致力-01 :ARG0 organization ... (15 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; 开火-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :mod 前; temporal-quantity :unit 天; temporal-quantity :quant 两; and :op2 and ... (15 more)
  you have, the gold does not: 狙击手 :possessor military; military; military :name name; name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; 开火-01 :temporal 前; 前 :quant 两; 前 :unit 天; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :ARG0 organization ... (9 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 卸下-01 :source 货船; 货船 ... (12 more)
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 卸下-01 :source ship; ship; ship :mod 港口; 港口 :mod 北部; 港口 :place local-region; local-region; local-region :name name; 卸下-01 :temporal 前 ... (3 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 组织 :mod 该; 救援-01 :aspect process; 运送-01 :aspect activity; 位于-01 :ARG0 仓库; 位于-01 :ARG1 city; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01; 救援-01 :aspect process; 存放-01 :aspect activity; 用以-01 :aspect state ... (11 more)
  you have, the gold does not: 货车 :possessor organization; organization; organization :mod 该; organization :mod 组织; 运送-01 :aspect performance; 位于-01 :ARG1 仓库; 位于-01 :ARG2 city; 仓库 :purpose 存放-01; 存放-01 :aspect performance; 前往-01 :companion 车队; 组成-01 :ARG1 车队; 组成-01 :ARG2 汽车; 前往-01 :temporal 尔后; 尔后 ... (1 more)
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; 卸下-01 :aspect performance; 离开-01 :aspect performance; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 制导; 制导; 制导 :mod 精确; 精确; 军队 :possessor 导弹; 军队; country :possessor 军队; country ... (10 more)
  you have, the gold does not: and :op1 命中-01; 命中-01 :ARG0 military; military; military :name name; name :op1 "以军"; 命中-01 :instrument 导弹; 导弹 :mod 精确制导; 精确制导; 命中-01 :temporal 后; 后; 后 :op1 and; 命中-01 :mod 首先; 首先; and :op2 移动-01 ... (6 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor; and :op2 离-02; 离-02 :ARG0 车; 离-02 :ARG1 位置; 位置; 击毁-01 :place 位置; 离-02 :ARG2 distance-quantity; 离-02 :aspect state
  you have, the gold does not: 行驶-01 :ARG0 车; 行驶-01 :aspect activity; 命中-01 :mod 也; 也; and :op2 distance-quantity; distance-quantity :mod 仅有; 仅有; 离-02 :ARG1 distance-quantity; 离-02 :ARG2 击毁-01
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 :aspect endeavor; 继续-01 :aspect activity; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; ordinal-entity :unit 次 ... (13 more)
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :goal 汽车; 移动-01 :purpose 逃命-01; 逃命-01 :ARG0 幸存者; 逃命-01 :aspect activity; but-91 :ARG2 and; and; and :op1 遭到-01; 遭到-01 :ARG0 幸存者; 袭击-01 :temporal 后; 驶离-01 :ARG1 车; and :op2 身亡-01 ... (3 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; distance-quantity; distance-quantity :quant 2.43; distance-quantity :unit 公里; 长达-01 :aspect state ... (9 more)
  you have, the gold does not: and :op1 长-01; 长-01; 长-01 :ARG1 距离; 距离 :quant 2.43; 距离 :unit 公里; 长-01 :aspect state; 命中-01 :mod 更; 更
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; country; country :name name; name :op1 "以色列"; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and; and :op1 混-03 ... (88 more)
  you have, the gold does not: but-91 :ARG1 得到-01; 得到-01 :ARG0 military; military; military :name name; name :op1 "以军"; 称-02 :ARG1 情报; 称-02; 称-02 :ARG2 发现-01; 发现-01 :ARG0 military; 发现-01 :ARG1 武装人员; 武装人员; 武装人员 :quant 1; have-91 :ARG0 武装人员; have-91 ... (8 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 团体 :mod 该; 该; 印有-01 :ARG1 and; and; and :op1 车顶; and :op2 侧面; 侧面 ... (23 more)
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; 指出-01 :ARG1 have-concession-91; have-concession-91; have-concession-91 :ARG1 发动-01; 发动-01 :ARG0 military; military; military :name name; name :op1 "以军"; 发动-01 :place 地带; 地带; 地带 :mod 去冲突; 去冲突 ... (4 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01 ... (39 more)
  you have, the gold does not: organization :mod 调查; 调查; organization :mod 报导; 报导; 报导-01 :ARG1 have-91; have-91; have-91 :ARG1 空袭; 空袭; 空袭 :mod 这次; have-91 :ARG2 特征; 特征 :mod 精准空袭; 精准空袭; 精准空袭 :possessor country; have-91 :aspect state ... (31 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 空袭-01; 空袭-01 :aspect performance; 空袭-01 :ord ordinal-entity; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state; and :op2 隔-00 ... (10 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 位置 :possessor 空袭; 空袭; 空袭 :ord ordinal-entity; 相隔-01 :ARG1 空袭; 空袭; 空袭 :ord ordinal-entity; 相隔-01 :extent distance-quantity; distance-quantity :unit 米; 米; 相隔-01 :aspect state; and :op2 相隔-01 ... (13 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 地点; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; identity-91 :ARG1 道路 ... (28 more)
  you have, the gold does not: and :op1 指定-01; 道路 :mod 遇袭-00; 道路 :mod 人道主义援助; 人道主义援助; 道路 :mod 可用; 可用; have-source-91 :ARG1 指定-01; and :op2 位于-01; 位于-01; 位于-01 :ARG1 遇袭-00; 位于-01 :ARG2 公路; 公路; 公路 :mod 这条; 这条 ... (1 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; international-organization; international-organization :name name; 移送-01 :ARG2 facility; facility; facility :name name ... (6 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 工作者 :possessor organization; organization; organization :name name; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 移送-01 :goal 医院; 医院; 医院 :name name; 医院 :place city; name :op1 "代尔" ... (4 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 运-02 :goal 医院; 医院 :place local-region; local-region :mod 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员; 雇员 :mod country; country; country :name name; name :op1 "巴勒斯坦" ... (1 more)
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 人员 :mod 工作; 工作; 运回-01 :goal 国家; 国家; 国家 :mod 原居; 原居; 运回-01 :temporal date-entity; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 雇员; 雇员 :mod 巴勒斯坦; 巴勒斯坦
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person :mod country; name :op1 "巴勒斯坦"; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部; 南部 :part local-region; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person ... (30 more)
  you have, the gold does not: and :op1 include-91; include-91 :ARG1 person; person :mod 巴勒斯坦; 巴勒斯坦; 原居-01 :ARG1 person; 原居-01; 原居-01 :place city; local-region :part city; name :op2 "南部"; 原居-01 :aspect state; and :op2 来自-01; 来自-01 :ARG1 person; 来自-01 :ARG2 country; and :op3 来自-01 ... (24 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; 工作者 :mod nationality; nationality; nationality :name name; name :op1 "澳大利亚"; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01 :ARG0 事件; 涉及-01 :ARG1 罪行; 涉及-01 :aspect state; and :op2 and; and ... (40 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-01; 家属 :possessor 工作者; 工作者 :mod 澳大利亚; 澳大利亚; 调查-01 :ARG1 事件; 涉及-01 :ARG1 事件; 涉及-01 :ARG2 罪行; contrast-91 :ARG2 and; 家属 :possessor 工作者; 工作者 :mod 美加; 美加; 接受-01 :ARG1 道歉; 道歉 ... (9 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and; and :op1 but-91; 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; 供应-01 :ARG2 平民; exist-91 :ARG2 平民; exist-91 ... (90 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 供应-01; 粮食 :unit 公吨; 供应-01 :affectee 平民; 平民 :mod 加沙; 加沙; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect endeavor; 折返-01 :ARG1 船队 ... (7 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 空袭-01(s1)); (author :full-affirmative 遇袭-00(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (空袭-01(s1) :same-event 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 暂停-01(s3)); (author :full-affirmative 作为-02(s3)); (author :full-affirmative 袭击-01(s3)) ... (345 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (author :full-affirmative 导致-01(s2)); (document-creation-time :before 宣布-01(s3)); (organization(s1) :same-entity organization(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (document-creation-time :before 发动-01(s5)); (country(s4) :same-entity country(s5)); (present-reference :overlap 面临-01(s6)); (country(s5) :same-entity country(s6)); (document-creation-time :before 身亡-01(s7)); (document-creation-time :before 通过-01(s8)); (author :full-affirmative 要求-01(s8)); (present-reference :overlap 正(s9)); (author :full-negative identity-91(s9)); (author :full-affirmative 致力-01(s11)); (organization(s3) :same-entity organization(s11)); (document-creation-time :before 开火-01(s12)); (organization(s11) :same-entity organization(s12)); (document-creation-time :before 卸下-01(s13)); (organization(s12) :same-entity organization(s13)); (空袭-01(s3) :same-event 空袭-01(s13)); (organization(s13) :same-entity organization(s14)); (document-creation-time :before 命中-01(s15)); (document-creation-time :before 命中-01(s16)); (document-creation-time :before 移动-01(s17)); (organization(s14) :same-entity organization(s20)); (author :full-affirmative 相隔-01(s22)); (author :full-affirmative 相隔-01(s22)) ... (4 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; identity-91; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; international-organization; international-organization :name name; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 空袭-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军" ... (37 more)
  you have, the gold does not: 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor organization; organization; organization :name name; 提供-01 :ARG0 车队; 粮食 :mod 人道; 提供-01 :temporal 当时; 当时; 遇袭-00 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1 ... (8 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 身亡-01 :ARG0 工作者; 工作者 :unit "名"; 工作者 :part 车队; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 身亡-01; 身亡-01 :ARG1 工作者; 工作者 :unit 名; 名; 工作者 :possessor 车队; 身亡-01 :mod 全员; 全员; have-reason-91 :ARG2 袭击-01; 袭击-01 :ARG1 车队
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 宣布-01 :ARG1 暂停-01; 暂停-01 :ARG1 行动-01; 行动-01; 行动-01 :mod 人道; 行动-01 :mod 援助-01; 行动-01 :place local-region; 行动-01 :possessor international-organization; 指出-01 :ARG0 international-organization; 指出-01 :ARG1 饶恕-01; 饶恕-01 :ARG1 行为 ... (17 more)
  you have, the gold does not: 宣布-01 :ARG0 organization; organization; organization :name name; 宣布-01 :ARG1 and; and :op1 暂停-01; 暂停-01 :ARG0 organization; 暂停-01 :ARG1 援助-01; 援助-01 :possessor organization; 援助-01 :mod 人道; 援助-01 :place local-region; 援助-01 :aspect performance; 指出-01 :ARG0 organization; 指出-01 :ARG1 identity-91; 行为 :mod and ... (16 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; 承认-01 :temporal 立刻; contrast-01 :op2 坚持-01; 导致-01 :ARG1 意外; 导致-01; 导致-01 :ARG0 以为-01; 以为-01; 以为-01 :ARG0 country; 以为-01 :ARG1 混入-01; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG1 成员 ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; 承认-01 :mod 立刻; but-91 :ARG2 坚持-01; have-reason-91 :ARG1 意外; have-reason-91; have-reason-91 :ARG2 误以为-00; 误以为-00; 误以为-00 :ARG0 country; 误以为-00 :ARG1 混入-01; 成员 :mod 武装; 武装; 成员 :mod organization; organization ... (5 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: 发动-01 :ARG0 armed-organization; armed-organization; armed-organization :name name; 发动-01 :ARG1 event; name :op3 "行动"; and :op1 予以-01; 予以-01; 予以-01 :ARG0 country; 予以-01 :ARG1 反击-01; 予以-01 :aspect performance; 宣战-01 :ARG1 and; consecutive :op3 爆发-01; 爆发-01 :ARG1 war; war ... (6 more)
  you have, the gold does not: 爆发-01 :ARG1 战争; 战争; 战争 :ARG1 and; and :op1 country; and :op2 organization; organization; organization :name name; 战争 :aspect performance; 爆发-01 :cause consecutive; 发动-01 :ARG0 organization; 发动-01 :ARG1 行动-01; 行动-01; 行动-01 :mod event; 行动-01 :aspect performance ... (5 more)
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; 面临-01 :cause 缘故; 缘故; include-91 :ARG2 缘故; include-91; include-91 :ARG1 封锁-01; 面临-01 :temporal 后; 后; 后 :op1 此; 此
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 面临-01; 面临-01 :temporal 此后; 此后; 面临-01 :mod 正; 正; 面临-01 :aspect activity; have-reason-91 :ARG2 封锁-01
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 身亡-01 :ARG0 人员; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect habitual; 工作-01 :place international-organization; 简称-01 :ARG2 unrwa; unrwa; 简称-01 :aspect state; 提供-01 :ARG2 平民; 平民 :place local-region; local-region; local-region :name name; name :op1 "加沙"; 身亡-01 :mod 已 ... (6 more)
  you have, the gold does not: have-91; have-91 :ARG1 international-organization; 援助-01 :affectee 平民; 平民 :mod 加沙; 加沙; 援助-01 :aspect activity; 简称-01 :ARG2 organization; organization; organization :name name; name :op1 "UNRWA"; have-91 :ARG2 人员; 人员 :mod 工作; 工作; 身亡-01 :ARG1 人员 ... (5 more)
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; have-org-role-92 :ARG3 法官; have-org-role-92; have-org-role-92 :ARG2 international-organization; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 审理-01; 审理-01 :ARG1 诉-00; 诉-00; 诉-00 :ARG0 country; name :op1 "南非"; 诉-00 :ARG1 country; country ... (55 more)
  you have, the gold does not: 法官 :mod international-organization; 通过-01 :ARG1 裁决; 裁决; 裁决 :mod 临时; 临时; 裁决 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 法官; 要求-01 :ARG1 country; 要求-01 :ARG2 and; 保证-01 :ARG0 country; 物资 :mod 救援; 救援; 进入-01 :mod 能够 ... (18 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: and-but :op1 面临-01; 面临-01; 面临-01 :ARG0 local-region; 面临-01 :ARG1 危机; identity-91 :ARG1 危机; identity-91 :ARG2 大饥荒; 面临-01 :aspect activity; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; and-but :quote 写道-01; 写道-01 :ARG2 裁决-01; 裁决-01; 裁决-01 :mod 临时 ... (2 more)
  you have, the gold does not: 写道-01 :ARG0 裁决; 裁决; 裁决 :mod 临时; and-but :op1 identity-91; identity-91 :ARG1 local-region; identity-91 :ARG2 危机; 危机 :mod 大饥荒; identity-91 :polarity -; identity-91 :aspect state; 发生-01 :ARG1 饥荒; 饥荒; 饥荒 :mod 大; 大; 发生-01 :mod 正在 ... (2 more)
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: have-org-role-92 :ARG3 观察员; have-org-role-92; have-org-role-92 :ARG2 international-organization; 报告-01 :ARG1 死亡-01; 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01; or :op2 脱水-01; 脱水-01; include-91 :ARG1 人; 人; 人 :quant 27; identity-91 :ARG1 人; identity-91 ... (2 more)
  you have, the gold does not: 观察员 :mod international-organization; 报告-01 :ARG1 and; and; and :op1 死亡-01; 死亡-01 :mod 已经; 已经; have-reason-91 :ARG1 死亡-01; have-reason-91; have-reason-91 :ARG2 or; or :op1 营养不良-00; 营养不良-00; 营养不良-00 :aspect state; or :op2 脱水-00; 脱水-00 ... (4 more)
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; identity-91 :ARG1 international-organization; international-organization; international-organization :name name; 创办-01 :ARG0 person; person; person :name name; name :op2 "·"; name :op3 "安德烈斯"; have-role-91 :ARG1 person; have-role-91; have-role-91 :ARG3 and; and; and :op1 厨师 ... (25 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "安德烈斯"; individual-person :mod 厨师; 厨师 :mod 著名; individual-person :mod 老板; 老板 :mod 餐馆; 致力-01 :ARG0 组织; 致力-01; 致力-01 :ARG1 提供-01 ... (13 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: 狙击手 :part armed-organization; armed-organization; armed-organization :name name; name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; 开火-01 :temporal temporal-quantity; temporal-quantity :mod 前; 前 :op1 事发-01; 事发-01; 事发-01 :aspect performance; and :op2 and ... (14 more)
  you have, the gold does not: 狙击手 :possessor military; military; military :name name; name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; 开火-01 :temporal 前; 前 :op1 temporal-quantity; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :ARG0 organization; 投诉-01 :mod 立刻 ... (8 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 用于-01 :ARG1 粮食; 用于-01; 用于-01 :ARG2 救援-01; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 用于-01 :aspect state; 货船 :place 港口; 港口 :part 北部 ... (7 more)
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 粮食 :purpose 救援-01; 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect activity; 货船 :mod 港口; 港口 :mod 北部; 港口 :place local-region; local-region; local-region :name name; 卸下-01 :temporal 前; 前 :op1 temporal-quantity ... (2 more)
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 运送-01 :aspect activity; 用以-01 :ARG0 仓库; 用以-01; 用以-01 :ARG1 存放-01; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity ... (8 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 运送-01 :aspect performance; 护送-01 :ARG1 货车; 组成-01 :ARG1 车队; 组成-01 :ARG2 汽车; 仓库 :purpose 存放-01; 粮食 :mod 救援; 救援; 存放-01 :aspect performance; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive; consecutive :op1 and; consecutive :op2 命中-01; 命中-01 :ARG0 导弹; 导弹 :mod 无人机; 导弹 :mod 制导; 制导; 制导 :mod 精确; 精确; 军队 :possessor 导弹; 军队; country :possessor 军队; 汽车 :ord ordinal-entity; ordinal-entity ... (17 more)
  you have, the gold does not: and :op1 命中-01; 命中-01 :ARG0 无人机; 无人机 :possessor military; military; military :mod country; 汽车 :ord None; None; None :value 1; None :unit None; None; None :value 2; None :unit None; 命中-01 :instrument 导弹; 导弹 :mod 精确制导 ... (14 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: and; and :op1 命中-01; 车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 2; 行驶-01 :aspect endeavor; and :op2 离-02; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :unit 辆; 辆; ordinal-entity :value 1 ... (6 more)
  you have, the gold does not: 车 :ord None; None; None :value 2; None :unit None; None; None :value 1; None :unit None; 行驶-01 :ARG0 车; 行驶-01 :aspect activity; 命中-01 :mod 也; 也; 命中-01 :mod 离-02; 汽车 :ord None; 离-02 :extent distance-quantity ... (7 more)
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG0 幸存者; 移动-01 :ARG2 汽车; 汽车; 汽车 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; ordinal-entity :unit 辆; 辆; 移动-01 :purpose 继续-01; 继续-01; 继续-01 :ARG1 逃命-01; 逃命-01 ... (31 more)
  you have, the gold does not: but-91; but-91 :ARG1 移动-01; 移动-01 :ARG1 幸存者; 移动-01 :goal 车; 车 :ord None; None; None :value 3; None :unit None; None; None :value 3; None :unit None; None; None :value 2; None :unit None ... (16 more)
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: and :op1 长达-01; 长达-01; 长达-01 :ARG0 距离; 逃离-01 :extent 距离; 逃离-01; 逃离-01 :ARG1 追杀-01; 追杀-01; 追杀-01 :aspect activity; 逃离-01 :aspect performance; 长达-01 :ARG1 distance-quantity; distance-quantity :unit 公里; 公里; 长达-01 :aspect state; 每一辆 :mod 几乎 ... (12 more)
  you have, the gold does not: and :op1 长达-00; 长达-00; 长达-00 :ARG1 距离; 距离 :mod 追杀; 追杀; 长达-00 :ARG2 distance-quantity; distance-quantity :unit None; None; 长达-00 :aspect state; 命中-01 :mod 精确; 车 :ord None; None; None :value 2; None :unit None ... (8 more)
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; 得到-01; 得到-01 :ARG0 军队; 军队; country :possessor 军队; 得到-01 :ARG1 情报; 情报; identity-91 :ARG1 情报; identity-91; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 混-03 ... (64 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 称-02; 称-02; 称-02 :ARG0 military; military; military :mod country; 称-02 :ARG1 发现-01; 发现-01 :ARG0 military; 发现-01 :ARG1 人员; 人员 :mod 武装; 武装; 称-02 :aspect performance; and :op2 离开-01; 车队 :possessor organization ... (16 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 汽车 :possessor and; 汽车; 车队 :part 汽车; 印有-01 :manner 清楚; but-91 :ARG2 发动-01; 发动-01 :ARG0 军队; 军队 ... (11 more)
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; 指出-01 :ARG1 have-concession-91; have-concession-91; have-concession-91 :ARG1 发动-01; 发动-01 :ARG0 military; military; military :mod country; 袭击-01 :place 地带; 地带; 地带 :mod 去冲突; 去冲突; 控制-01 :ARG1 地带 ... (8 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: identity-91 :ARG1 organization; identity-91 :ARG2 组织; 组织; 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01 ... (38 more)
  you have, the gold does not: organization :mod 调查; 调查; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :mod 精准; 特征 :possessor country; 具有-01 :aspect state; and :op3 identity-91; identity-91 :ARG1 坐标; 坐标; 坐标 :mod 全球定位; 全球定位 ... (40 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: and :op1 相隔-00; 相隔-00; 相隔-00 :ARG0 位置; 空袭-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 2; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 相隔-00 :aspect state ... (13 more)
  you have, the gold does not: and :op1 相隔-01; 相隔-01; 相隔-01 :ARG0 位置; 空袭-01 :ord None; None; None :value 2; None :unit None; None; None :value 3; None :unit None; 相隔-01 :ARG1 distance-quantity; distance-quantity :unit None; None; 相隔-01 :aspect state ... (8 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and :op1 获-01; 获-01; 获-01 :ARG0 道路; 地点 :place 道路; 遇袭-00 :place 地点; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 获-01 :ARG1 指定-01; 道路; identity-91 :ARG1 道路 ... (33 more)
  you have, the gold does not: and :op1 指定-01; 遇袭-00 :place 道路; 遇袭-00 :mod 头两次; 头两次; 道路 :mod 可用; 可用; 道路 :mod 人道主义援助; 人道主义援助; None :ARG1 指定-01; None; None :ARG2 international-organization; 简称-01 :ARG1 international-organization; 简称-01; 简称-01 :ARG2 organization ... (18 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 穿着-00 :ARG0 工作者; 穿着-00; 穿着-00 :ARG1 装备; 装备 :purpose 保护-01; 保护-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; international-organization; international-organization :name name; 移送-01 :ARG2 facility; facility; facility :name name ... (5 more)
  you have, the gold does not: but-91 :ARG1 移送-01; 工作者 :possessor organization; organization; organization :name name; 穿着-01 :ARG0 工作者; 穿着-01; 穿着-01 :ARG1 装备; 装备 :mod 保护; 保护; 穿着-01 :aspect state; 移送-01 :ARG2 building; building; building :name name; building :place city ... (7 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 运-02 :ARG2 医院; 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 运-02 :goal building; building; building :mod 医院; building :mod 南部; building :place local-region
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91; contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :ARG0 人员; 工作-01; 工作-01 :aspect performance; 人员 :unit 名; 名; 运回-01 :ARG2 原居国; 原居国; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员
  you have, the gold does not: contrast-01; contrast-01 :ARG1 运回-01; 遗体 :possessor 人员; 人员 :unit None; None; 人员 :mod 工作; 工作; 运回-01 :goal country; country :mod 原居; 原居; 运回-01 :temporal date-entity; contrast-01 :ARG2 葬-00; 葬-00 :ARG1 雇员; country
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person :mod country; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city; city :name name; name :op1 "拉法"; city :part 南部; 南部; 南部 :part local-region; local-region; local-region :name name ... (24 more)
  you have, the gold does not: and :op1 include-91; include-91 :ARG1 person; person :mod nationality; and :op2 来自-01; and :op3 来自-01; and :op4 have-91; 国籍 :mod and; and :op1 country; and :op2 country; and :op5 来自-01; country; country :name name; 来自-01 :mod 另外; and :op6 服役-01 ... (15 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 工作者 :possessor 家属; 调查-01 :ARG1 truth-value; truth-value; 涉及-01 :polarity truth-value; 涉及-01 :aspect state; and :op2 and; and; 工作者 :possessor 家属; 工作者 :mod and; and; and :op1 nationality; and :op2 nationality; nationality ... (26 more)
  you have, the gold does not: contrast-01; contrast-01 :ARG1 要求-01; 家属 :possessor 工作者; 调查-01 :ARG1 涉及-01; 涉及-01 :aspect performance; contrast-01 :ARG2 and; 家属 :possessor 工作者; 工作者 :mod nationality; name :op2 "加拿大"; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op2 要求-01; 要求-01; 要求-01 :ARG0 家属 ... (7 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; local-region; local-region :name name ... (76 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 organization; 粮食 :unit s29x公吨; s29x公吨; 平民 :mod 加沙; 加沙; 供应-01 :aspect activity; 协调-01 :aspect activity; 计划-01 :aspect endeavor; 船队 :ord None ... (43 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (空袭-01(s1) :overlap 提供-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 袭击-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (暂停-01(s3) :overlap 行动-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (author :full-negative international-organization(s3)); (author :full-affirmative 空袭-01(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)); (承认-01(s4) :overlap 道歉-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 以为-01(s4)) ... (261 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 遇袭-00(s1)); (遇袭-00(s1) :overlap 提供-01(s1)); (遇袭-00(s1) :overlap identity-91(s1)); (空袭-01(s1) :overlap 袭击-01(s2)); (车队(s1) :same-entity 车队(s2)); (袭击-01(s2) :overlap 事件(s3)); (事件(s3) :after 宣布-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (暂停-01(s3) :overlap 援助-01(s3)); (暂停-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 作为-02(s3)); (identity-91(s3) :overlap 袭击-01(s3)); (identity-91(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 震惊-00(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 震惊-00(s3)); (organization(s1) :same-entity organization(s3)); (袭击-01(s2) :same-event 事件(s3)); (宣布-01(s3) :after 坚持-01(s4)); (坚持-01(s4) :overlap 承认-01(s4)); (坚持-01(s4) :overlap 道歉-01(s4)); (坚持-01(s4) :overlap identity-91(s4)); (identity-91(s4) :overlap 空袭-01(s4)) ... (135 more)

## Practice document 11 (zh-t0011)

The document, one sentence per line: the sentence number, a tab, its words.

1	贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。
2	贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。
3	由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。
4	因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊 。
5	虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代 年间 得到 法制 保证 。
6	贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。
7	在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。
8	清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。
9	中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。
10	但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。
11	国民政府 执政 后 ， 废除 贞节 旌表 。
12	2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。
13	这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。
14	牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。
15	建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。
16	上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。
17	贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。
18	建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。
19	北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。
20	如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。
21	台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。
22	其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。
23	根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。
24	现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。
25	有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊 :mod (s1m1 / 贞孝) :mod (s1m2 / 节烈))
        :ARG2 (s1k / 种 :quant (s1y / 一) :part-of (s1b / 牌坊))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物 :mod (s1m3 / 文化) :mod (s1m4 / 古代) :place (s1co / country :name (s1cn / name :op1 "中国")))
        :aspect state))
# ::snt 2
# sentence level graph:
(s2r / have-reason-91
    :ARG1 (s2i / identity-91
        :ARG1 (s2p / 牌坊 :mod (s2m1 / 贞孝) :mod (s2m5 / 节烈))
        :ARG2 (s2c / 产物)
        :aspect state)
    :ARG2 (s2d / 衍生-01
        :ARG0 (s2z / 制度 :mod (s2m2 / 旌表) :mod (s2m3 / 贞节) :possessor (s2so / 社会 :mod (s2m4 / 封建) :place (s2co / country :name (s2cn / name :op1 "中国"))))
        :ARG1 s2c
        :aspect performance))
# ::snt 3
# sentence level graph:
(s3r / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊 :mod (s3m1 / 贞孝) :mod (s3m2 / 节烈))
        :ARG2 (s3o / 奖励 :ARG1-of (s3u / 用于-01 :ARG2 (s3x / 表扬-01 :ARG1 (s3y / 行为 :mod (s3g / 守节-00 :ARG0 (s3w / 女性)) :mod (s3h / 守孝-00 :ARG0 s3w)))))
        :aspect state)
    :ARG2 (s3c / 看重-01
        :ARG0 (s3s / 社会 :place (s3co / country :name (s3cn / name :op1 "中国")) :temporal (s3t / 时代 :mod (s3m3 / 封建)))
        :ARG1 (and :op1 (s3z / 贞操 :possessor (s3f / 妇女)) :op2 (s3q / 孝义))
        :mod (s3m4 / 非常)
        :aspect state))
# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4q / 区分-01
        :ARG1 (s4w / 牌坊 :mod (s4m1 / 贞孝节烈))
        :ARG2 (and :op1 (s4a / 贞节) :op2 (s4b / 贞寿) :op3 (s4c / 贞烈) :op4 (s4d / 节孝) :op5 (s4e / 节烈) :op6 (s4f / 等))
        :mod (s4m2 / 亦)
        :aspect performance)
    :ARG2 (s4u / 不同-01
        :ARG1 (s4g / 事迹 :mod (s4m3 / 生平) :possessor (s4p / 人士 :ARG1-of (s4r / 表扬-01)))
        :mod (s4m4 / 均)
        :aspect state))
# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5e / exist-91
        :ARG2 (s5z / 制度 :mod (s5m1 / 旌表) :mod (s5m2 / 贞节))
        :temporal (s5q / 秦代)
        :mod (s5m3 / 已经)
        :aspect state)
    :ARG2 (s5and / and
        :op1 (s5t / 追溯-02
            :ARG0 (s5j / 记载-01 :ARG1 (s5p / 牌坊 :mod (s5m4 / 贞孝) :mod (s5m5 / 节烈)) :mod (s5m6 / 最) :mod (s5m7 / 早) :aspect process)
            :ARG1 (s5mg / 明代)
            :aspect performance)
        :op2 (s5o / 得到-01
            :ARG0 s5p
            :ARG1 (s5g / 保证 :mod (s5m8 / 法制))
            :mod (s5m9 / 亦)
            :temporal (s5nian / 年间 :mod s5mg)
            :aspect performance)))
# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊 :mod (s6m1 / 贞孝节烈))
    :temporal (s6yr / 代 :mod (s6m2 / 明清) :quant (s6er / 二))
    :place (s6co / country :name (s6cn / name :op1 "中国"))
    :mod (s6m3 / 大肆)
    :aspect performance)
# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局 :mod (s7m1 / 政府))
        :ARG1 (s7yl / 银两)
        :purpose (s7bj / 兴建-01 :ARG0 s7g :ARG1 (s7p / 牌坊 :mod (s7m2 / 贞孝) :mod (s7m3 / 节烈)))
        :temporal (s7qd / 清代)
        :aspect performance)
    :ARG2 (s7k / 种 :quant (s7y / 一) :ARG1-of (include-91 :ARG2 (s7mf / 方法 :quant 3 :unit (s7u / 种) :purpose (s7bp / 表扬-01 :ARG0 (s7cg / 朝廷) :ARG1 (s7bb / 旌表 :mod (s7m4 / 贞节))))))
    :aspect state)
# ::snt 8
# sentence level graph:
(s8r / have-reason-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8g / 当局 :mod (s8m1 / 清代) :mod (s8m2 / 最后))
        :ARG1 (s8j / 祠 :mod (s8m3 / 节孝))
        :place (s8co / country :name (s8cn / name :op1 "中国"))
        :aspect performance)
    :ARG2 (and
        :op1 (s8c / 有限-01 :ARG0 (s8n / 数目 :possessor (s8y / 银两 :purpose (s8jb / 建-01 :ARG1 (s8pp / 牌坊)))))
        :op2 (s8d / 达到-01 :polarity - :ARG1 (s8e / 效果 :mod (s8f / 彰显-01 :ARG1 (s8gg / 守节-00))))))
# ::snt 9
# sentence level graph:
(s9a / 实行-01
    :ARG0 (s9g / 政府 :mod (s9m1 / 北洋))
    :ARG1 (s9z / 旌表 :mod (s9m2 / 贞节))
    :temporal (s9h / 后 :op1 (s9j / 建立-01 :ARG1 (s9c / country :name (s9cn / name :op1 "中华民国"))))
    :mod (s9m3 / 仍)
    :aspect performance)
# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10g / 遭到-01
        :ARG0 (s10f / 习惯 :mod (s10m1 / 风俗) :topic (s10q / 贞节))
        :ARG1 (s10c / 冲击)
        :temporal (s10bj / 不久)
        :aspect performance)
    :ARG2 (s10i / 引发-01
        :ARG0 (s10n / 运动 :mod (s10m2 / 新文化))
        :ARG1 (and :op1 (s10j / 解放-01 :ARG1 (s10l / 女性)) :op2 (s10k / 倡议-01 :ARG1 (s10m / 平等 :mod (s10m3 / 男女))))
        :aspect performance))
# ::snt 11
# sentence level graph:
(s11a / 废除-01
    :ARG0 (s11g / 政府 :mod (s11m1 / 国民))
    :ARG1 (s11z / 旌表 :mod (s11m2 / 贞节))
    :temporal (s11h / 后 :op1 (s11e / 执政-01 :ARG0 s11g))
    :aspect performance)
# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12g / 文物局 :place (s12cy / county :name (s12n / name :op1 "衡阳县") :part-of (s12pv / province :name (s12n2 / name :op1 "湖南省") :part-of (s12co / country :name (s12n3 / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
    :ARG1 (s12p / 牌坊 :quant 1 :unit (s12u / 座) :mod (s12m1 / 最后) :mod (s12m2 / 贞孝) :mod (s12m3 / 节烈) :place (s12cc / country :name (s12n4 / name :op1 "中国")) :mod (s12m4 / 现存) :ARG1-of (s12kz / 考证-01 :ARG1 (s12tm / 时间)))
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)
# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13p / 位于-01
        :ARG0 (s13b / 牌坊 :mod (s13m1 / 这座))
        :ARG1 (s13v / 村 :mod (s13m2 / 柳树) :part-of (s13t / 镇 :mod (s13m3 / 台源) :part-of (s13x / 县 :mod (s13m4 / 该))))
        :aspect state)
    :op2 (s13q / 建-01
        :ARG0 (s13m / 村民 :mod (s13m5 / 当地))
        :ARG1 s13b
        :affectee (s13w / individual-person :name (s13n / name :op1 "廖黄氏") :mod (s13m6 / 寡妇) :mod (s13m7 / 守节))
        :temporal (s13y / date-entity :year 1921)
        :aspect performance))
# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14p / 放-01 :ARG1 (s14sb / 石匾) :ARG2 (s14b / 牌坊) :aspect performance)
    :op2 (s14k / 刻有-01
        :ARG1 (s14fw / string-entity :value "节励松筠" :quant 4 :unit (s14u / 字) :ARG1-of (s14q / 题写-01 :ARG0 (s14h / person :name (s14n / name :op1 "徐世昌") :ARG1-of (have-org-role-92 :ARG2 (s14c / country :name (s14cn / name :op1 "中华民国")) :ARG3 (s14ts / 总统 :mod (s14m1 / 大) :ord (s14o / ordinal-entity :value 2 :unit (s14ut / 任)))))))
        :ARG2 s14sb
        :aspect state))
# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 不同-01
        :ARG1 (s15f / 形式 :mod (s15m1 / 建筑))
        :mod (s15m2 / 略)
        :reason (s15g / 因应-00 :ARG1 (s15h / 地区 :mod (s15m3 / 各)))
        :aspect state)
    :ARG2 (and
        :op1 (s15i / identity-91 :ARG1 s15f :ARG2 (s15m / 形式 :mod (s15m4 / 牌楼)) :mod (s15m5 / 一般) :aspect state)
        :op2 (s15n / identity-91 :ARG1 (s15q / 形式 :mod (s15m6 / 少数)) :ARG2 (s15r / 形式 :mod (s15m7 / 墓碑)) :aspect state)))
# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16w / 字 :quant 4 :mod (s16m1 / 大) :mod (s16m2 / 常用) :place (s16sp / 上面))
        :ARG2 (s16sr / string-entity :value "钦旌节孝")
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01 :ARG1 (s16z / 资料 :mod (s16m3 / 相) :mod (s16m4 / 节妇) :mod (s16m5 / 事迹)) :place (s16b / 其下) :aspect performance)
        :op2 (s16x / 附-01 :ARG1 (s16y / 对联 :mod (s16m6 / 相关) :mod (s16m7 / 诗句)) :place (s16e / 两侧) :aspect performance)))
# ::snt 17
# sentence level graph:
(s17y / 兴建-01
    :ARG1 (s17p / 牌坊 :mod (s17m1 / 贞孝节烈))
    :condition (s17g / 得到-01
        :ARG0 s17p
        :ARG1 (s17k / 准许-01 :ARG0 (s17o / 官方) :aspect process)
        :aspect process)
    :aspect process)
# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18k / 掌控-01 :ARG0 (s18g / 官 :mod (s18m1 / 地方)) :ARG1 (s18pg / 程序 :mod (s18m2 / 建造)) :aspect process)
    :op2 (s18r / 报告-01 :ARG0 s18g :ARG2 (s18d / 督抚 :mod (s18m3 / 直省)) :temporal (s18h / 后 :op1 (s18q / 查访-01 :ARG0 s18g)) :aspect performance)
    :op3 (s18u / 上报-01 :ARG0 s18g :ARG2 (s18m / 礼部) :ARG1 (s18x / 奏请-00 :ARG0 s18g :ARG1 (s18t / 旌表)) :aspect performance))
# ::snt 19
# sentence level graph:
(s19r / and
    :op1 (s19a / 允许-01
        :ARG0 (s19g / 政府 :mod (s19m1 / 北洋))
        :ARG1 (and :op1 (s19p / 人 :ARG1-of (s19q / 褒扬-01)) :op2 (s19f / 家属))
        :ARG2 (s19b / 建-01 :ARG0 (s19l / 同乡) :ARG1 (and :op1 (s19c / 坊) :op2 (s19d / 碑)))
        :temporal (s19t / 时期 :mod (s19m2 / 北洋))
        :aspect performance)
    :op2 (s19e / 撰写-01 :ARG0 (s19o / 官员 :mod (s19m3 / 地方)) :ARG1 (s19mn / 碑文) :mod (s19m4 / 亦) :manner (s19m5 / 亲) :aspect performance))
# ::snt 20
# sentence level graph:
(s20w / 撰写-01
    :ARG0 (s20h / person :name (s20hn / name :op1 "黄绶") :ARG1-of (have-org-role-92 :ARG2 (s20og / government-organization :name (s20ogn / name :op1 "四川" :op2 "高等" :op3 "检察厅")) :ARG3 (s20z / 检察长)))
    :ARG1 (s20ba / 碑文)
    :affectee (s20wf / individual-person :name (s20wn / name :op1 "牛萧福贞") :mod (s20m1 / 寡妇) :ARG1-of (s20ds / 惨死-01 :place (s20c / city :name (s20cn / name :op1 "成都"))))
    :temporal (s20d / date-entity :era (s20e / 民国) :year 13 :month 11)
    :aspect performance)
# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21l / 地区 :mod (s21m1 / 台金))
        :ARG2 (s21b / 牌坊 :quant (s21q / at-least :op1 10) :unit (s21u / 座) :mod (s21m2 / 贞孝) :mod (s21m3 / 节烈) :ARG2-of (s21i / include-91 :ARG1 (s21c / 节孝坊 :possessor (s21qq / individual-person :name (s21qn / name :op1 "邱良功")) :ARG0-of (s21po / 位于-01 :ARG1 (s21ky / county :name (s21kn / name :op1 "金门县"))))))
    :op2 (s21x / 列为-01 :ARG1 s21c :ARG2 (s21g / 古迹 :mod (s21m4 / 国定)) :mod (s21m5 / 更) :aspect performance))
# ::snt 22
# sentence level graph:
(s22i / 包括-01
    :ARG0 (s22m / 牌坊 :mod (s22m1 / 其他) :mod (s22m2 / 有名) :mod (s22m3 / 贞孝) :mod (s22m4 / 节烈))
    :ARG1 (and
        :op1 (s22a / 坊 :mod (s22m5 / 贞孝) :possessor (s22f / family :name (s22fn / name :op1 "林氏")) :place (s22d / city-district :name (s22dn / name :op1 "大甲区") :part-of (s22c / city :name (s22cn / name :op1 "台中市"))))
        :op2 (s22b / 坊 :mod (s22m6 / 节孝) :possessor (s22g / family :name (s22gn / name :op1 "黄氏")) :place (s22pk / park :name (s22pn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园") :part-of (s22tp / city :name (s22tpn / name :op1 "台北市")))))
# ::snt 23
# sentence level graph:
(s23c / contrast-91
    :ARG1 (s23e / exist-91
        :ARG1 (s23ct / city :name (s23cn / name :op1 "厦门市") :part-of (s23pv / province :name (s23pn / name :op1 "福建省")))
        :ARG2 (s23b / 牌坊 :quant 11 :unit (s23u / 座) :mod (s23m1 / 贞孝) :mod (s23m2 / 节烈) :mod (s23m3 / 总共))
        :temporal (s23now / 现在)
        :mod (s23m4 / 还)
        :aspect state
        :ARG1-of (have-source-91 :ARG2 (s23r / 报道-01 :ARG0 (s23np / newspaper :name (s23npn / name :op1 "厦门" :op2 "晚报")) :temporal (s23yr / date-entity :year 2013))))
    :ARG2 (s23x / exist-91
        :ARG1 (s23hn / province :name (s23hnn / name :op1 "湖南省"))
        :ARG2 (s23b2 / 牌坊 :quant (s23q2 / at-least :op1 1) :unit (s23u2 / 座))
        :aspect state))
# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24sc / 社会 :mod (s24m1 / 现代))
    :mod (s24m2 / 普遍)
    :ARG1 (s24i / identity-91
        :ARG1 (s24b / 束缚-01 :ARG0 (s24p / 牌坊 :mod (s24m3 / 贞节)) :ARG1 (s24f / 自由 :possessor (s24w / 女子)) :aspect state)
        :ARG2 (s24z / 糟粕 :possessor (s24so / 社会 :mod (s24m4 / 封建)))
        :aspect state)
    :aspect state)
# ::snt 25
# sentence level graph:
(s25a / 认为-01
    :ARG0 (s25x / 学者 :mod (s25m1 / 现代))
    :mod (s25m2 / 亦)
    :ARG1 (s25b / and
        :op1 (s25i / identity-91 :ARG1 (s25p / 牌坊 :mod (s25m3 / 贞节)) :ARG2 (s25t / 工具 :purpose (s25f / 炫耀-01 :ARG0 (s25h / 人家 :mod (s25m4 / 大户) :mod (s25m5 / 富有)) :ARG1 (s25st / 地位 :mod (s25m6 / 显赫) :possessor s25h))) :aspect state)
        :op2 (s25n / 关怀-01 :polarity - :ARG0 s25h :ARG1 (s25w / 妇女 :mod (s25m7 / 守节)) :mod (s25m8 / 真正) :aspect process))
    :aspect state)
# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
               (s1j :overlap s1i)
               (present-reference :overlap s2i)
               (s2d :overlap s2i)
               (present-reference :overlap s3i)
               (s3c :overlap s3i)
               (s3u :overlap s3i)
               (s3x :overlap s3u)
               (s3g :overlap s3x)
               (s3h :overlap s3g)
               (present-reference :overlap s4q)
               (s4u :overlap s4q)
               (s4r :overlap s4u)
               (document-creation-time :before s5t)
               (s5t :before s5e)
               (s5o :overlap s5t)
               (s5j :overlap s5t)
               (document-creation-time :before s6b)
               (document-creation-time :before s7b)
               (s7i :overlap s7b)
               (s7bj :overlap s7b)
               (s7bp :overlap s7b)
               (document-creation-time :before s8s)
               (s8c :overlap s8s)
               (s8d :overlap s8c)
               (document-creation-time :before s9a)
               (s9a :before s9j)
               (document-creation-time :before s10g)
               (s10g :before s10i)
               (s10k :overlap s10i)
               (s10j :overlap s10i)
               (document-creation-time :before s11a)
               (s11a :before s11e)
               (document-creation-time :before s12d)
               (s12d :overlap s12f)
               (s12kz :overlap s12f)
               (document-creation-time :before s13q)
               (s13p :overlap s13q)
               (s13y :overlap s13q)
               (present-reference :overlap s14k)
               (s14p :overlap s14k)
               (s14q :overlap s14k)
               (present-reference :overlap s15d)
               (s15g :overlap s15d)
               (s15i :overlap s15d)
               (s15n :overlap s15d)
               (present-reference :overlap s16r)
               (s16x :overlap s16r)
               (s16i :overlap s16r)
               (present-reference :overlap s17y)
               (s17y :before s17g)
               (s17k :overlap s17g)
               (present-reference :overlap s18k)
               (s18q :after s18r)
               (s18r :after s18u)
               (document-creation-time :before s19a)
               (s19e :overlap s19a)
               (document-creation-time :before s20w)
               (s20d :overlap s20w)
               (present-reference :overlap s21e)
               (s21x :overlap s21e)
               (present-reference :overlap s22i)
               (present-reference :overlap s23e)
               (s23x :overlap s23e)
               (document-creation-time :before s23r)
               (present-reference :overlap s24a)
               (s24b :overlap s24a)
               (present-reference :overlap s25a)
               (s25i :overlap s25a)
               (s25n :overlap s25a)
               (s25f :overlap s25i))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3c)
            (author :full-affirmative s3u)
            (author :full-affirmative s3x)
            (author :full-affirmative s3g)
            (author :full-affirmative s3h)
            (author :full-affirmative s4q)
            (author :full-affirmative s4u)
            (author :full-affirmative s4r)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5j)
            (author :full-affirmative s5o)
            (author :full-affirmative s6b)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7bj)
            (author :full-affirmative s7bp)
            (author :full-affirmative s8s)
            (author :full-affirmative s8c)
            (author :full-negative s8d)
            (author :full-affirmative s8gg)
            (author :full-affirmative s9a)
            (author :full-affirmative s9j)
            (author :full-affirmative s10g)
            (author :full-affirmative s10i)
            (author :full-affirmative s10j)
            (author :full-affirmative s10k)
            (author :full-affirmative s11a)
            (author :full-affirmative s11e)
            (author :full-affirmative s12f)
            (author :neutral-affirmative s12kz)
            (author :full-affirmative s13p)
            (author :full-affirmative s13q)
            (author :full-affirmative s14p)
            (author :full-affirmative s14k)
            (author :full-affirmative s14q)
            (author :full-affirmative s15d)
            (author :full-affirmative s15g)
            (author :full-affirmative s15i)
            (author :full-affirmative s15n)
            (author :neutral-affirmative s16r)
            (author :full-affirmative s16x)
            (author :full-affirmative s16i)
            (author :full-affirmative s17y)
            (author :full-affirmative s17g)
            (author :full-affirmative s17k)
            (author :full-affirmative s18k)
            (author :full-affirmative s18q)
            (author :full-affirmative s18r)
            (author :full-affirmative s18u)
            (author :full-affirmative s18x)
            (author :full-affirmative s19a)
            (author :full-affirmative s19e)
            (author :full-affirmative s19q)
            (author :full-affirmative s20w)
            (author :full-affirmative s20ds)
            (author :full-affirmative s21e)
            (author :full-affirmative s21x)
            (author :full-affirmative s22i)
            (author :full-affirmative s23e)
            (author :full-affirmative s23x)
            (author :full-affirmative s23r)
            (author :full-affirmative s24a)
            (author :full-affirmative s24b)
            (author :full-affirmative s25a)
            (author :full-affirmative s25i)
            (author :full-negative s25n)
            (author :full-affirmative s25f))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4w)
            (s4w :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8pp)
            (s8pp :same-entity s12p)
            (s12p :same-entity s13b)
            (s13b :same-entity s14b)
            (s14b :same-entity s17p)
            (s24p :same-entity s25p)
            (s1co :same-entity s2co)
            (s2co :same-entity s3co)
            (s3co :same-entity s6co)
            (s6co :same-entity s8co)
            (s9g :same-entity s19g)
            (s9c :same-entity s14c)
            (s18g :same-entity s19o)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1b / 贞孝)
            :mod (s1c / 节烈))
        :ARG2 (s1k / 种
            :quant (s1o / 一)
            :part-of (s1q / 牌坊))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1p
        :ARG2 (s1pr / 产物
            :mod (s1w / 文化
                :mod (s1g / 古代
                    :mod (s1cn / country
                        :name (s1nn / name :op1 "中国")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / have-reason-91
    :ARG1 (s2i / identity-91
        :ARG1 (s2p / 牌坊
            :mod (s2b / 贞孝)
            :mod (s2c / 节烈))
        :ARG2 (s2pr / 产物)
        :aspect state)
    :ARG2 (s2d / 衍生-01
        :ARG0 (s2z / 制度
            :mod (s2j / 旌表)
            :mod (s2e / 贞节)
            :mod (s2soc / 社会
                :mod (s2f / 封建)
                :mod (s2cn / country
                    :name (s2nn / name :op1 "中国"))))
        :ARG1 s2pr
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / have-reason-91
    :ARG1 (s3id / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3b / 贞孝)
            :mod (s3c / 节烈))
        :ARG2 (s3r / 奖励
            :ARG1-of (s3yy / 用于-01
                :ARG2 (s3bb / 表扬-01
                    :ARG1 (s3xf / 行为
                        :possessor (s3nv / 女性)
                        :mod 守节
                        :mod 守孝)
                    :aspect performance)
                :aspect performance))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :mod (s3cn / country
                :name (s3nn / name :op1 "中国")))
        :ARG1 (s3and / and
            :op1 (s3ch / 贞操
                :possessor (s3w / 妇女))
            :op2 (s3xy / 孝义
                :possessor s3w))
        :temporal (s3e / 时代
            :mod (s3f / 封建))
        :mod (s3v / 非常)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / have-reason-91
    :ARG1 (s4q / 区分-01
        :ARG1 (s4p / 牌坊
            :mod (s4bf / 贞孝节烈))
        :ARG2 (s4and / and
            :op1 (s4t1 / 贞节)
            :op2 (s4t2 / 贞寿)
            :op3 (s4t3 / 贞烈)
            :op4 (s4t4 / 节孝)
            :op5 (s4t5 / 节烈)
            :mod (s4dz / 等))
        :mod (s4y / 亦)
        :aspect performance)
    :ARG2 (s4d / 不同-01
        :ARG1 (s4j / 事迹
            :mod (s4sh / 生平)
            :possessor (s4r / 人士
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)
                :mod (s4m / 每个)))
        :mod (s4jun / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / but-91
    :ARG1 (s5e / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5zh / 旌表)
            :mod (s5zb / 贞节))
        :temporal (s5ea / 早于-01
            :ARG1 (s5qd / 秦代)
            :aspect state)
        :mod (s5j / 已经)
        :aspect state)
    :ARG2 (s5and / and
        :op1 (s5tr / 追溯-02
            :ARG0 (s5rec / 记载
                :mod (s5zuiz / 最早)
                :topic (s5pp / 牌坊
                    :mod (s5sj / 贞孝)
                    :mod (s5sj2 / 节烈)))
            :ARG1 (s5ming / 明代)
            :aspect performance)
        :op2 (s5de / 得到-01
            :ARG0 s5pp
            :ARG1 (s5bz / 保证
                :mod (s5fz / 法制))
            :temporal (s5nj / 年间
                :mod (s5mingd2 / 明代))
            :mod (s5yi / 亦)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6v / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6b / 贞孝)
        :mod (s6n / 节烈))
    :place (s6dd / 地方
        :mod (s6c / 各)
        :part-of (s6cn / country
            :name (s6nn / name :op1 "中国")))
    :temporal (s6t / 代
        :quant 2
        :mod (s6ms / 明清))
    :mod (s6x / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7bf / 拨发-01
        :ARG0 (s7gov / 当局
            :mod (s7zf / 政府))
        :ARG1 (s7yl / 银两)
        :purpose (s7xj / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7b / 贞孝)
                :mod (s7n / 节烈))
            :aspect process)
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7inc / include-91
        :ARG1 (s7yz / 种
            :quant (s7yi / 一))
        :ARG2 (s7fz / 方法
            :quant 3
            :unit (s7zh / 种)
            :purpose (s7bj / 表扬-01
                :ARG0 (s7cc / 朝廷)
                :ARG1 (s7zj / 旌表
                    :mod (s7zz / 贞节))
                :aspect performance))
        :aspect state)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / have-reason-91
    :ARG1 (s8sl / 设立-01
        :ARG0 (s8gov / 当局
            :mod (s8qing / 清代))
        :ARG1 (s8jd / 节孝祠)
        :place (s8zg / 地方
            :mod (s8gg / 各)
            :part-of (s8cn / country
                :name (s8cnn / name :op1 "中国")))
        :mod (s8zj / 最后)
        :aspect performance)
    :ARG2 (s8b / have-reason-91
        :ARG1 (s8d / 达到-01
            :polarity -
            :ARG1 (s8xz / 效果
                :mod (s8zx / 彰显-00
                    :ARG1 (s8sj / 守节)
                    :aspect performance))
            :aspect performance)
        :ARG2 (s8f / 有限-01
            :ARG1 (s8ynn / 数目
                :mod (s8yl / 银两
                    :ARG1-of (s8bf / 拨发-01
                        :purpose (s8jz / 建-01
                            :ARG1 (s8pp / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9c / 实行-01
    :ARG0 (s9gv / government-organization
        :name (s9nb / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9z / 旌表
        :mod (s9zj / 贞节))
    :mod (s9rr / 仍)
    :temporal (s9hou / 后
        :op1 (s9b / 建立-01
            :ARG1 (s9g / country
                :name (s9n / name :op1 "中华民国"))
            :aspect performance))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10z / 遭到-01
        :ARG0 (s10f / 风俗习惯
            :ARG1-of (s10q / 要求-01
                :ARG1 (s10nv / 女性)
                :ARG2 (s10k / 恪守-00
                    :ARG0 s10nv
                    :ARG1 (s10zj / 贞节)
                    :aspect state)
                :aspect performance))
        :ARG1 (s10ch / 冲击-01
            :ARG1 s10f
            :aspect performance)
        :temporal (s10bu / 不久)
        :aspect performance)
    :ARG2 (s10y / 引发-01
        :ARG0 (s10yd / 运动
            :mod (s10xw / 新文化))
        :ARG1 (s10ja / and
            :op1 (s10jf / 解放-01
                :ARG1 (s10fn / 女性)
                :aspect performance)
            :op2 (s10cy / 倡议-01
                :ARG1 (s10pd / 平等
                    :mod (s10nn / 男女))
                :aspect performance))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11nn / name :op1 "国民政府"))
    :ARG1 (s11z / 旌表
        :mod (s11zj / 贞节))
    :temporal (s11hou / 后
        :op1 (s11c / 执政-01
            :ARG0 s11g
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12f / 考查-01
    :ARG0 (s12o / 文物局
        :mod (s12x / county
            :name (s12xn / name :op1 "衡阳县")
            :part-of (s12p / province
                :name (s12pn / name :op1 "湖南省")
                :part-of (s12c / country
                    :name (s12cn / name :op1 "中华人民共和国")))))
    :ARG1 (s12fa / 发现-01
        :ARG0 s12o
        :ARG1 (s12zw / 牌坊
            :mod (s12bz / 贞孝)
            :mod (s12jl / 节烈)
            :mod (s12zz / 最后)
            :quant 1
            :unit (s12z / 座)
            :ARG1-of (s12cx / 现存-00
                :place (s12cc / country
                    :name (s12cc2 / name :op1 "中国"))
                :aspect state)
            :ARG1-of (s12kz / 考证-00
                :ARG1 (s12sj / 时间)
                :aspect state))
        :aspect performance)
    :temporal (s12d / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13wz / 位于-01
        :ARG0 (s13b / 牌坊
            :mod (s13zz / 这座))
        :ARG1 (s13vi / 村
            :mod (s13lsc / 柳树)
            :part-of (s13tn / 镇
                :mod (s13ty / 台源)
                :part-of (s13co / 县
                    :mod (s13gg / 该))))
        :aspect state)
    :op2 (s13i / identity-91
        :ARG1 s13b
        :ARG2 (s13j / 建-01
            :ARG0 (s13v / 村民
                :mod (s13dd / 当地))
            :ARG1 s13b
            :affectee (s13w / individual-person
                :name (s13n / name :op1 "廖黄氏")
                :mod (s13g / 寡妇
                    :mod (s13sj / 守节)))
            :temporal (s13y / date-entity :year 1921)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :place (s14pa / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻有-01
        :ARG0 s14s
        :ARG1 (s14zi / 字
            :quant 4
            :ARG1-of (s14z / 题写-01
                :ARG0 (s14xu / individual-person
                    :name (s14xn / name :op1 "徐世昌")
                    :mod (s14zz / 总统
                        :ord (s14o / ordinal-entity :value 2 :unit (s14ren / 任))
                        :mod (s14cc / country
                            :name (s14cn / name :op1 "中华民国"))
                        :mod (s14da / 大)))
                :ARG1 (s14qs / string-entity :value "节励松筠")
                :aspect performance))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / but-91
    :ARG1 (s15d / 不同-01
        :ARG1 (s15f / 形式
            :mod (s15j / 建筑))
        :mod (s15l / 略有)
        :cause (s15y / 因应-01
            :ARG0 s15f
            :ARG1 (s15dq / 地区
                :mod (s15g / 各))
            :aspect state)
        :aspect state)
    :ARG2 (s15e / and
        :op1 (s15ee / identity-91
            :ARG1 (s15gen / 形式
                :mod (s15yb / 一般))
            :ARG2 (s15pl / 形式
                :mod (s15pl2 / 牌楼))
            :aspect state)
        :op2 (s15ff / identity-91
            :ARG1 (s15sh / 形式
                :mod (s15ss / 少数))
            :ARG2 (s15mb / 形式
                :mod (s15mb2 / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :mod (s16cy / 常用))
        :ARG2 (s16q / string-entity :value "钦旌节孝")
        :aspect state)
    :op2 (s16o / or
        :op1 (s16rec / 记载-01
            :ARG1 (s16sj / 事迹
                :mod (s16zl / 资料
                    :mod (s16jf / 节妇)))
            :place (s16xia / 下
                :mod (s16qi / thing :refer-person 3rd :refer-number singular))
            :aspect performance)
        :op2 (s16fu / 附-01
            :ARG1 (s16dy / 诗句
                :mod (s16dl / 对联)
                :mod (s16xg / 相关))
            :place (s16lc / 两侧)
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17j / 兴建-01
    :ARG1 (s17p / 牌坊
        :mod (s17b / 贞孝)
        :mod (s17n / 节烈))
    :condition (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17zx / 准许
            :mod (s17gf / 官方))
        :aspect performance)
    :aspect process)

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18m / 掌控-01
        :ARG0 (s18gg / 官
            :mod (s18df / 地方))
        :ARG1 (s18cc / 程序
            :mod (s18jz / 建造))
        :aspect state)
    :op2 (s18bg / 报告-01
        :ARG0 s18gg
        :ARG2 (s18zd / 督抚
            :mod (s18zh / 直省))
        :temporal (s18h / 后
            :op1 (s18cq / 查访-00
                :ARG0 s18gg
                :aspect performance))
        :aspect performance)
    :op3 (s18sh / 奏请-00
        :ARG1 (s18jb / 旌表)
        :ARG2 (s18bu / 礼部)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19gv / 政府)
        :ARG1 (s19and / and
            :op1 (s19p1 / person
                :ARG1-of (s19bz / 褒扬-00
                    :aspect state))
            :op2 (s19fm / 家属)
            :op3 (s19tx / 同乡))
        :ARG2 (s19j / 建-01
            :ARG0 s19tx
            :ARG1 (s19bf / 坊)
            :affectee s19p1
            :aspect process)
        :temporal (s19t / 时期
            :mod (s19gn / government-organization
                :name (s19nb / name :op1 "北洋" :op2 "政府")))
        :aspect state)
    :op2 (s19zx / 撰写-01
        :ARG0 (s19gg / 官员
            :mod (s19dy / 地方))
        :ARG1 (s19by / 碑文)
        :mod (s19yy / 亦)
        :manner (s19q / 亲)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20z / 撰写-01
    :ARG0 (s20h / individual-person
        :name (s20hn / name :op1 "黄绶")
        :mod (s20j / 检察长
            :mod (s20d1 / 检察厅
                :mod (s20gd / 高等)
                :mod (s20sc / province
                    :name (s20sc2 / name :op1 "四川")))))
    :ARG1 (s20by / 碑文)
    :affectee (s20nw / individual-person
        :name (s20nn / name :op1 "牛萧福贞")
        :mod (s20gw / 寡妇)
        :ARG1-of (s20cs / 惨死-01
            :place (s20cd / city
                :name (s20cdn / name :op1 "成都"))
            :aspect performance))
    :temporal (s20dt / date-entity :era (s20e / 民国) :year 13 :month 11)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21e / exist-91
        :ARG1 (s21d / 地区
            :mod (s21tj / 台金))
        :ARG2 (s21b / 牌坊
            :mod (s21gx / 贞孝)
            :mod (s21jl / 节烈)
            :quant (s21at / 至少
                :op1 10)
            :unit (s21z / 座))
        :aspect state)
    :op2 (s21ig / include-91
        :ARG1 (s21jx / 节孝坊
            :possessor (s21qz / individual-person
                :name (s21qn / name :op1 "邱良功")
                :mod (s21mu / 母))
            :place (s21mx / 县
                :mod (s21jm / 金门)))
        :ARG2 s21b
        :aspect state)
    :op3 (s21ll / 列为-00
        :ARG1 s21jx
        :ARG2 (s21gd / 古迹
            :mod (s21gdn / 国定))
        :mod (s21gg / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22t / 牌坊
        :mod (s22qt / 其他)
        :mod (s22bz / 贞孝)
        :mod (s22jl / 节烈)
        :ARG1-of (s22yo / 有名-01
            :aspect state))
    :ARG1 (s22and / and
        :op1 (s22l / building
            :name (s22ln / name :op1 "林氏" :op2 "贞孝坊")
            :place (s22city / city-district
                :name (s22cdn / name :op1 "大甲区")
                :part-of (s22c / city
                    :name (s22cn / name :op1 "台中市"))))
        :op2 (s22l2 / building
            :name (s22ln2 / name :op1 "黄氏" :op2 "节孝坊")
            :place (s22park / park
                :name (s22pn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                :part-of (s22c2 / city
                    :name (s22cn2 / name :op1 "台北市")))))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23c / contrast-91
    :ARG1 (s23ea / exist-91
        :ARG1 (s23fj / city
            :name (s23fjn / name :op1 "厦门市")
            :part-of (s23fjp / province
                :name (s23fjpn / name :op1 "福建省")))
        :ARG2 (s23bz / 牌坊
            :mod (s23bzg / 贞孝)
            :mod (s23jl / 节烈)
            :quant 11
            :unit (s23z / 座))
        :mod (s23xz / 现在)
        :mod (s23h / 还)
        :aspect state)
    :ARG2 (s23eb / exist-91
        :ARG1 (s23hn / province
            :name (s23hnn / name :op1 "湖南省"))
        :ARG2 (s23bz2 / 牌坊
            :quant (s23at2 / 至少
                :op1 1)
            :unit (s23zz / 座)
            :mod (s23bzg2 / 贞孝)
            :mod (s23jl2 / 节烈))
        :aspect state)
    :ARG1-of (have-source-91
        :ARG2 (s23bd / 报道-01
            :ARG0 (s23np / newspaper
                :name (s23npn / name :op1 "厦门" :op2 "晚报"))
            :temporal (s23d / date-entity :year 2013)
            :aspect performance)))

# ::snt 24
# sentence level graph:
(s24a / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24xd / 现代))
    :ARG1 (s24i / identity-91
        :ARG1 (s24sh / 束缚-01
            :ARG0 (s24pp / 贞节牌坊)
            :ARG1 (s24zy / 自由
                :possessor (s24nv / 女子))
            :aspect state)
        :ARG2 (s24zb / 糟粕
            :possessor (s24fs / 社会
                :mod (s24fe / 封建)))
        :aspect state)
    :mod (s24pu / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25rn / 认为-01
        :ARG0 (s25sc / 学者
            :mod (s25xd / 现代))
        :ARG1 (s25id / identity-91
            :ARG1 (s25pb / 贞节牌坊)
            :ARG2 (s25gj / 工具
                :purpose (s25xy / 炫耀-01
                    :ARG0 (s25jj / 人家
                        :mod (s25dh / 大户
                            :ARG1-of (s25fy / 富有-01
                                :aspect state)))
                    :ARG1 (s25dz / 地位
                        :mod (s25xr / 显赫)
                        :possessor s25jj)
                    :aspect performance))
            :mod (s25qs / 其实)
            :aspect state)
        :mod (s25yi / 亦)
        :aspect state)
    :op2 (s25gx / 关怀-01
        :polarity -
        :ARG1 (s25ss / 妇女
            :mod (s25sh / 守节))
        :mod (s25zz / 真正)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
               (present-reference :overlap s1i2)
               (present-reference :overlap s2i)
               (s2i :overlap s2d)
               (present-reference :overlap s3id)
               (s3id :before s3k)
               (s3e :overlap s3k)
               (s3yy :overlap s3id)
               (s3bb :overlap s3yy)
               (present-reference :overlap s4q)
               (s4d :overlap s4q)
               (s4b :overlap s4q)
               (present-reference :overlap s5e)
               (s5ea :overlap s5e)
               (s5qd :overlap s5ea)
               (document-creation-time :before s5tr)
               (s5tr :overlap s5de)
               (s5ming :overlap s5tr)
               (s5nj :overlap s5de)
               (s5mingd2 :overlap s5nj)
               (document-creation-time :before s6v)
               (s6t :overlap s6v)
               (document-creation-time :before s7bf)
               (s7q :overlap s7bf)
               (s7bf :after s7xj)
               (s7i :overlap s7bf)
               (s7inc :overlap s7i)
               (s7bj :overlap s7inc)
               (document-creation-time :before s8sl)
               (s8qing :overlap s8sl)
               (s8d :overlap s8sl)
               (s8zx :overlap s8d)
               (s8f :before s8bf)
               (s8bf :overlap s8jz)
               (document-creation-time :before s9c)
               (s9b :after s9c)
               (document-creation-time :before s10z)
               (s10z :before s10y)
               (s10bu :overlap s10z)
               (s10ch :overlap s10z)
               (present-reference :overlap s10q)
               (s10k :overlap s10q)
               (s10jf :overlap s10y)
               (s10cy :overlap s10y)
               (document-creation-time :before s11f)
               (s11c :after s11f)
               (document-creation-time :before s12f)
               (s12d :overlap s12f)
               (s12fa :overlap s12f)
               (s12cx :overlap s12fa)
               (s12kz :overlap s12fa)
               (document-creation-time :before s13j)
               (s13y :overlap s13j)
               (s13wz :overlap s13j)
               (s13i :overlap s13j)
               (present-reference :overlap s14f)
               (s14k :overlap s14f)
               (s14z :overlap s14k)
               (present-reference :overlap s15d)
               (s15y :overlap s15d)
               (s15ee :overlap s15d)
               (s15ff :overlap s15d)
               (present-reference :overlap s16i)
               (s16rec :overlap s16i)
               (s16fu :overlap s16i)
               (present-reference :overlap s17j)
               (s17j :before s17d)
               (present-reference :overlap s18m)
               (s18m :overlap s18bg)
               (s18bg :after s18sh)
               (s18cq :after s18bg)
               (document-creation-time :before s19y)
               (s19t :overlap s19y)
               (s19j :overlap s19y)
               (s19bz :overlap s19y)
               (s19zx :overlap s19y)
               (document-creation-time :before s20z)
               (s20dt :overlap s20z)
               (s20z :before s20cs)
               (present-reference :overlap s21e)
               (s21ig :overlap s21e)
               (s21ll :overlap s21e)
               (present-reference :overlap s22b)
               (s22yo :overlap s22b)
               (present-reference :overlap s23ea)
               (s23eb :overlap s23ea)
               (document-creation-time :before s23bd)
               (s23d :overlap s23bd)
               (present-reference :overlap s24a)
               (s24i :overlap s24a)
               (s24sh :overlap s24i)
               (present-reference :overlap s25rn)
               (s25id :overlap s25rn)
               (s25xy :overlap s25id)
               (s25fy :overlap s25xy)
               (s25gx :overlap s25rn))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3id)
            (author :full-affirmative s3k)
            (author :full-affirmative s3yy)
            (author :full-affirmative s3bb)
            (author :full-affirmative s4q)
            (author :full-affirmative s4d)
            (author :full-affirmative s4b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5ea)
            (author :full-affirmative s5tr)
            (author :full-affirmative s5de)
            (author :full-affirmative s6v)
            (author :full-affirmative s7i)
            (author :full-affirmative s7bf)
            (author :full-affirmative s7xj)
            (author :full-affirmative s7inc)
            (author :full-affirmative s7bj)
            (author :full-affirmative s8sl)
            (author :full-negative s8d)
            (author :full-affirmative s8zx)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bf)
            (author :full-affirmative s8jz)
            (author :full-affirmative s9c)
            (author :full-affirmative s9b)
            (author :full-affirmative s10z)
            (author :full-affirmative s10ch)
            (author :full-affirmative s10y)
            (author :full-affirmative s10q)
            (author :full-affirmative s10k)
            (author :full-affirmative s10jf)
            (author :full-affirmative s10cy)
            (author :full-affirmative s11f)
            (author :full-affirmative s11c)
            (author :full-affirmative s12f)
            (author :full-affirmative s12fa)
            (author :full-affirmative s12cx)
            (author :neutral-affirmative s12kz)
            (author :full-affirmative s13wz)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14z)
            (author :full-affirmative s15d)
            (author :full-affirmative s15y)
            (author :full-affirmative s15ee)
            (author :full-affirmative s15ff)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16rec)
            (author :full-affirmative s16fu)
            (author :full-affirmative s17j)
            (author :full-affirmative s17d)
            (author :full-affirmative s18m)
            (author :full-affirmative s18bg)
            (author :full-affirmative s18cq)
            (author :full-affirmative s18sh)
            (author :full-affirmative s19y)
            (author :full-affirmative s19j)
            (author :full-affirmative s19bz)
            (author :full-affirmative s19zx)
            (author :full-affirmative s20z)
            (author :full-affirmative s20cs)
            (author :full-affirmative s21e)
            (author :full-affirmative s21ig)
            (author :full-affirmative s21ll)
            (author :full-affirmative s22b)
            (author :full-affirmative s22yo)
            (author :full-affirmative s23ea)
            (author :full-affirmative s23eb)
            (author :full-affirmative s23bd)
            (author :full-affirmative s24a)
            (author :full-affirmative s24i)
            (author :full-affirmative s24sh)
            (author :full-affirmative s25rn)
            (author :full-affirmative s25id)
            (author :full-affirmative s25xy)
            (author :full-affirmative s25fy)
            (author :full-negative s25gx))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5pp)
            (s5pp :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s17p)
            (s12zw :same-entity s13b)
            (s13b :same-entity s14pa)
            (s24pp :same-entity s25pb)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1x / 牌坊
            :mod (s1x4 / 贞孝)
            :mod (s1x8 / 节烈))
        :ARG2 (s1x5 / 牌坊
            :quant (s1x6 / 一)
            :unit (s1x7 / 种)))
    :ARG2 (s1x2 / 产物
        :mod (s1x3 / 文化)
        :era (s1x9 / 古代
            :place (s1c / country
                :name (s1n / name
                    :op1 "中国")))))

# ::snt 2
# sentence level graph:
(s2i2 / identity-91
    :ARG1 (s2x / 牌坊
        :mod (s2x11 / 贞孝)
        :mod (s2x12 / 节烈))
    :ARG2 (s2x5 / 产物)
    :cause (s2x6 / 制度
        :mod (s2x2 / 旌表
            :mod (s2x8 / 贞节))
        :place (s2x9 / 社会
            :mod (s2x10 / 封建)
            :place (s2c / country
                :name (s2n2 / name
                    :op1 "中国")))))

# ::snt 3
# sentence level graph:
(s3h3 / have-cause-91
    :ARG1 (s3x / 看重-01
        :ARG0 (s3x2 / 社会
            :place (s3c2 / country
                :name (s3n / name
                    :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3x3 / 贞操)
            :op2 (s3x5 / 孝义)
            :possessor-of (s3x6 / 妇女))
        :degree (s3x7 / 非常)
        :aspect state
        :era (s3x17 / 时代
            :mod (s3x16 / 封建)))
    :ARG2 (s3i / identity-91
        :ARG1 (s3x8 / 牌坊
            :mod (s3x9 / 贞孝节烈))
        :ARG2 (s3x10 / 奖励
            :purpose (s3x11 / 表扬-01
                :ARG1 (s3x12 / 行为
                    :mod (s3a2 / and
                        :op1 (s3x13 / 守节)
                        :op2 (s3x14 / 守孝)))
                :ARG2 (s3x15 / 女性)
                :aspect performance))))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-01
        :ARG0 (s4a / 牌坊
            :mod (s4x9 / 贞孝节烈))
        :ARG1 (s4x7 / 牌坊
            :mod (s4a2 / and
                :op1 (s4x10 / 贞节)
                :op2 (s4x / 贞寿)
                :op3 (s4x11 / 贞烈)
                :op4 (s4x12 / 节孝)
                :op5 (s4x13 / 节烈)))
        :mod (s4i / 亦)
        :aspect performance)
    :ARG2 (s4x2 / 同-00
        :ARG0 (s4j / 事迹
            :possessor-of (s4p / 人士
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)
                :quant (s4x4 / 每)
                :unit (s4x3 / 个))
            :mod (s4x6 / 生平))
        :polarity -
        :mod (s4x5 / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :op1 (s5x / 存在-01
        :ARG0 (s5x2 / 制度
            :mod (s5x10 / 贞节
                :mod (s5x18 / 旌表)))
        :temporal (s5x4 / 秦代)
        :aspect state
        :mod (s5x5 / 已经)
        :mod (s5x13 / 早))
    :op2 (s5c / consecutive
        :ARG1 (s5x6 / 追溯-02
            :ARG1 (s5x7 / 记载
                :topic (s5x8 / 牌坊
                    :mod (s5x9 / 贞孝节烈))
                :mod (s5x14 / 早
                    :degree-of (s5x15 / 最)))
            :ARG2 (s5x3 / 明代)
            :aspect performance)
        :ARG2 (s5x11 / 得到-01
            :ARG0 s5x8
            :ARG1 (s5x12 / 保证
                :mod (s5x17 / 法制))
            :aspect performance
            :temporal (s5x20 / 年間
                :op1 (s5x16 / 明代)))))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6x2 / 牌坊
        :mod (s6x3 / 贞孝节烈))
    :temporal (s6x4 / 明清
        :quant (s6x7 / 二)
        :unit (s6x8 / 代))
    :place (s6x5 / 各地
        :part (s6c / country
            :name (s6n / name
                :op1 "中国")))
    :manner (s6x6 / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i2 / identity-91
    :ARG1 (s7x2 / 拨发-01
        :ARG0 (s7g / government-organization
            :name (s7n / name
                :op1 "政府")
            :mod (s7x4 / 当局))
        :ARG1 (s7x5 / 银两)
        :purpose (s7x6 / 兴建-01
            :ARG1 (s7x7 / 牌坊
                :mod (s7x8 / 贞孝节烈))
            :aspect performance))
    :ARG2 (s7x9 / 一种
        :mod (s7x10 / 其中
            :refer-number non-singular)
        :domain (s7x11 / 方法
            :quant "三"
            :purpose (s7x12 / 表扬-01
                :ARG0 (s7x13 / 朝廷)
                :ARG1 (s7x3 / 旌表
                    :mod (s7x14 / 贞节))
                :aspect performance)))
    :era (s7x / 清代))

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8x / 设立-01
        :ARG0 (s8x11 / 当局
            :era (s8x12 / 清代))
        :ARG1 (s8x9 / 节孝祠)
        :place (s8c2 / country
            :name (s8n / name
                :op1 "中国")
            :quant (s8x19 / 各)
            :unit (s8x20 / 地))
        :aspect performance)
    :ARG2 (s8c / consecutive
        :ARG1 (s8x13 / 有限-01
            :ARG0 (s8x18 / 数目
                :mod (s8x5 / 银两
                    :ARG1-of (s8x2 / 拨发-01
                        :purpose (s8x3 / 建-01
                            :ARG1 (s8x4 / 牌坊)
                            :aspect process)
                        :aspect performance)))
            :temporal (s8x6 / 最后)
            :aspect state)
        :ARG2 (s8x14 / 达到-01
            :ARG1 (s8x17 / 效果)
            :polarity -
            :mod (s8x8 / 彰显-01
                :ARG1 (s8a / and
                    :op1 (s8x15 / 守节)
                    :op2 (s8x16 / 守孝))
                :aspect performance)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9x / 实行-01
    :ARG0 (s9x2 / government
        :mod (s9x3 / 北洋))
    :ARG1 (s9x4 / 旌表
        :mod (s9x5 / 贞节))
    :mod (s9x6 / 仍)
    :temporal (s9x7 / 建立-01
        :ARG0 (s9c / country
            :name (s9n / name
                :op1 "中华民国"))
        :aspect performance
        :mod (s9x8 / 后))
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10x17 / 遭到-01
        :ARG0 (s10x32 / 习惯
            :mod (s10x / 风俗)
            :mod (s10x2 / 要求-02
                :ARG1 (s10x4 / 女性)
                :ARG2 (s10x5 / 恪守-01
                    :ARG1 (s10x3 / 贞节)
                    :aspect state)
                :aspect performance))
        :ARG1 (s10x27 / 冲击-01
            :ARG1 s10x32
            :aspect performance)
        :cause (s10a3 / and
            :op1 (s10x22 / 解放-01
                :ARG1 (s10x26 / 女性)
                :ARG1-of (s10x23 / 引发-01
                    :ARG0 (s10x6 / 运动
                        :mod (s10x25 / 新文化))
                    :aspect performance)
                :aspect performance)
            :op2 (s10x19 / 倡议-01
                :ARG1 (s10a4 / and
                    :op1 (s10x20 / 平等-01
                        :ARG1 (s10x21 / 男女)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :temporal (s10x18 / 不久))

# ::snt 11
# sentence level graph:
(s11x / 废除-01
    :ARG1 (s11x4 / 旌表
        :mod (s11x5 / 贞节))
    :temporal (s11x2 / 执政-01
        :ARG0 (s11x3 / 国民政府)
        :aspect performance
        :mod (s11x6 / 后))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 考查-00
        :ARG0 (s12g / government-organization
            :name (s12n / name
                :op1 "中华"
                :op2 "人民"
                :op3 "共和国"
                :op4 "湖南省"
                :op5 "衡阳县"
                :op6 "文物局")))
    :op2 (s12x2 / 发现-01
        :ARG0 s12g
        :ARG1 (s12x3 / 牌坊
            :mod (s12x4 / 贞孝节烈)
            :quant (s12x5 / 一)
            :unit (s12x6 / 座)
            :mod (s12x7 / 最后)
            :mod (s12a2 / and
                :op1 (s12x8 / 现存-01
                    :place (s12x10 / 中国)
                    :aspect state)
                :op2 (s12x9 / 考证-01
                    :ARG1 (s12x11 / 时间)
                    :mod (s12x12 / 可)
                    :aspect process))))
    :year 2015)

# ::snt 13
# sentence level graph:
(s13a / and
    :ARG1 (s13x / 位于-01
        :ARG0 (s13x13 / 牌坊
            :quant (s13x14 / 这)
            :unit (s13x15 / 座))
        :ARG1 (s13x7 / 村
            :name (s13x16 / 柳树)
            :part-of (s13x17 / 镇
                :name (s13x18 / 台源)
                :part-of (s13c / county
                    :name (s13n2 / name
                        :op1 "县")
                    :quant (s13x19 / 该))))
        :aspect state)
    :ARG2 (s13x2 / 建-01
        :ARG0 (s13x3 / 村民
            :mod (s13x4 / 当地))
        :aspect performance
        :degree intensifier
        :affectee (s13i2 / individual-person
            :name (s13n3 / name
                :op1 "廖黄氏")
            :mod (s13x8 / 寡妇
                :mod (s13x9 / 守节)))
        :year 1921))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14x / 放上-01
        :ARG1 (s14x3 / 石匾)
        :aspect performance
        :place (s14x2 / 牌坊
            :direction (s14x6 / 上)))
    :op2 (s14x4 / 刻-01
        :ARG0 (s14i / individual-person
            :name (s14n / name
                :op1 "徐世昌")
            :ARG1-of (s14h / have-rel-role-91
                :ARG2 (s14x10 / 总统)
                :ARG3 (s14c / country
                    :name (s14n3 / name
                        :op1 "中华民国"))
                :unit (s14u / 任)
                :quant (s14x8 / 第二)
                :aspect state))
        :ARG1 (s14x5 / 四字
            :mod "节励松筠"
            :ARG1-of (s14x9 / 题写-01
                :ARG0 s14i
                :aspect performance))
        :aspect performance
        :place (s14x7 / 石匾)))

# ::snt 15
# sentence level graph:
(s15c / contrast-01
    :ARG1 (s15x / 同-01
        :ARG0 (s15x2 / 形式
            :mod (s15x3 / 建筑))
        :reason (s15x4 / 因应-01
            :ARG1 (s15x5 / 地区
                :quant (s15x6 / 各))
            :aspect state)
        :aspect state
        :polarity -
        :mod (s15x15 / 略有))
    :ARG2 (s15a / and-contrast
        :ARG1 (s15i2 / identity-91
            :ARG1 (s15x16 / 一般
                :mod-of s15x2)
            :ARG2 (s15x8 / 形式
                :mod (s15x9 / 牌楼))
            :aspect state)
        :ARG2 (s15i3 / identity-91
            :ARG1 (s15x17 / 少数
                :mod-of s15x2)
            :ARG2 (s15x12 / 形式
                :mod (s15x13 / 墓碑))
            :aspect state))
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / and
    :ARG1 (s16i2 / identity-91
        :ARG1 (s16x11 / 字
            :mod (s16x12 / 大)
            :quant (s16x13 / 四)
            :ARG1-of (s16x8 / 常用-01
                :aspect habitual))
        :ARG2 (s16h / have-example-91
            :ARG1 s16x11
            :ARG2 (s16x16 / 钦旌节孝))
        :place (s16i4 / implicit-argument
            :part (s16x15 / 上面))
        :aspect state)
    :ARG2 (s16o / or
        :ARG1 (s16x6 / 记载-01
            :ARG1 (s16a2 / and
                :op1 (s16x18 / 事迹)
                :op2 (s16x19 / 资料
                    :topic (s16x9 / 节妇)))
            :aspect performance
            :place (s16i3 / implicit-argument
                :part (s16x7 / 其下)))
        :ARG2 (s16x / 附-01
            :ARG1 (s16x3 / 诗句
                :mod (s16x4 / 对联))
            :aspect performance
            :ARG0-of (s16x5 / 相关-01
                :aspect state)
            :place (s16i5 / implicit-argument
                :part (s16x2 / 两侧)))))

# ::snt 17
# sentence level graph:
(s17x / 兴建-01
    :ARG1 (s17x2 / 牌坊
        :mod (s17x3 / 贞孝节烈))
    :condition (s17x4 / 准许-01
        :ARG0 (s17g / government-organization
            :name (s17n / name
                :op1 "官方"))
        :ARG1-of (s17x6 / 得到-01
            :aspect performance
            :mod (s17x7 / 必须))
        :aspect performance)
    :mod (s17x8 / 才能)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x / 掌控-01
    :ARG0 (s18x2 / 官
        :mod (s18x3 / 地方))
    :ARG1 (s18x4 / 程序
        :mod (s18x5 / 建造))
    :aspect state
    :consecutive (s18c / consecutive
        :ARG1 (s18x6 / 报告-01
            :ARG0 s18x2
            :ARG2 (s18x7 / 督抚
                :mod (s18x8 / 直省)
                :ARG1-of (s18h / have-rel-role-91))
            :temporal (s18x9 / 查访-01
                :ARG0 s18x2
                :ARG1 s18x4
                :mod (s18x13 / 后)
                :aspect performance)
            :aspect performance)
        :ARG2 (s18x14 / 上报-01
            :ARG2 (s18g / government-organization
                :name (s18n / name
                    :op1 "礼部"))
            :purpose (s18x10 / 奏请-00
                :ARG1 (s18x15 / 旌表)
                :aspect performance)
            :aspect performance
            :mod (s18x11 / 在))))

# ::snt 19
# sentence level graph:
(s19x / 允许-01
    :ARG0 (s19x2 / 政府)
    :ARG1 (s19a / and
        :ARG1 (s19a2 / and
            :ARG1 (s19x3 / 建坊-00
                :ARG0 (s19a3 / and
                    :op1 (s19x13 / 人
                        :ARG1-of (s19x16 / 褒扬-01
                            :source (s19x17 / 旌表
                                :mod (s19x18 / 贞节))
                            :aspect performance))
                    :op2 (s19x14 / 家属
                        :ARG4-of (s19h2 / have-rel-role-91
                            :ARG1 s19x13
                            :aspect state))
                    :op3 (s19x15 / 同乡
                        :ARG4-of (s19h3 / have-rel-role-91
                            :ARG1 s19x13)))
                :ARG2 (s19x4 / 立-01)
                :affectee s19x13
                :aspect performance))
        :ARG2 (s19x7 / 撰-00
            :ARG0 (s19x9 / 官员
                :mod (s19x10 / 地方)
                :ARG1-of (s19h / have-rel-role-91
                    :aspect state))
            :ARG2 (s19x19 / 碑文)
            :manner (s19x8 / 亲)
            :mod (s19x20 / 亦)
            :aspect performance))
    :temporal (s19g / government-organization
        :name (s19n / name
            :op1 "北洋"
            :op2 "政府"
            :op3 "时期"))
    :aspect state)

# ::snt 20
# sentence level graph:
(s20h / have-example-91
    :ARG1 (s20i2 / implicit-predicate)
    :ARG2 (s20x / 撰写-01
        :ARG0 (s20i4 / individual-person
            :name (s20n4 / name
                :op1 "黄绶")
            :ARG1-of (s20h2 / have-rel-role-91
                :ARG2 (s20o / organization
                    :name (s20n3 / name
                        :op1 "四川"
                        :op2 "高等"
                        :op3 "检察厅"))
                :ARG3 (s20x6 / 检察长)
                :aspect state))
        :ARG1 (s20x5 / 碑文)
        :affectee (s20i3 / individual-person
            :name (s20n2 / name
                :op1 "牛萧福贞"
                :ARG0-of (s20x3 / 惨死-01))
            :mod (s20x4 / 寡妇)
            :place (s20c / city
                :name (s20n5 / name
                    :op1 "成都")))
        :aspect performance)
    :aspect state
    :era (s20x7 / 民国
        :year (s20x8 / 十三)
        :month (s20x9 / 十一)))

# ::snt 21
# sentence level graph:
(s21a / and
    :ARG1 (s21e / exist-91
        :ARG0 (s21x24 / 地区
            :direction (s21x25 / 内)
            :mod (s21x26 / 台金))
        :ARG1 (s21x19 / 牌坊
            :mod (s21x20 / 至少)
            :mod (s21x21 / 节烈)
            :mod (s21x22 / 贞孝)
            :unit (s21x23 / 座)
            :quant 10)
        :aspect state)
    :ARG2 (s21x / 列为-01
        :ARG1 (s21x2 / 牌坊
            :name (s21n / name
                :op1 "邱良功"
                :op2 "母"
                :op3 "节孝坊")
            :ARG0-of (s21x5 / 位于-01
                :ARG1 (s21c / county
                    :name (s21n2 / name
                        :op1 "金门"))
                :aspect state))
        :ARG2 (s21x3 / 古迹
            :mod (s21x4 / 国定))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22h / have-example-91
    :ARG1 (s22i2 / implicit-predicate)
    :ARG2 (s22x / 包括-01
        :ARG0 (s22x5 / 牌坊
            :mod (s22x6 / 其他)
            :mod (s22x7 / 有名)
            :mod (s22x8 / 节烈)
            :mod (s22x9 / 贞孝))
        :ARG1 (s22a / and
            :op1 (s22x4 / 贞孝坊
                :mod (s22i3 / individual-person
                    :name (s22n5 / name
                        :op1 "林氏"))
                :place (s22d / district
                    :name (s22n4 / name
                        :op1 "大甲区")
                    :part-of (s22c2 / city
                        :name (s22n3 / name
                            :op1 "台中市"))))
            :op2 (s22x2 / 节孝坊
                :mod (s22i4 / individual-person
                    :name (s22n6 / name
                        :op1 "黄氏"))
                :place (s22p / park
                    :name (s22n2 / name
                        :op1 "二二八和平纪念公园")
                    :direction (s22x3 / 内)
                    :part-of (s22c / city
                        :name (s22n / name
                            :op1 "台北市")))))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and-contrast
    :op1 (s23x / 有-03
        :ARG1 (s23p2 / place
            :name (s23n / name
                :op1 (s23p / province
                    :name (s23n4 / name
                        :op1 "福建省"))
                :op2 (s23c / city
                    :name (s23n5 / name
                        :op1 "厦门市"))))
        :ARG2 (s23x2 / 牌坊
            :mod (s23x3 / 贞孝)
            :mod (s23x4 / 节烈)
            :quant 11
            :unit (s23x5 / 座)
            :mod (s23x6 / 总共))
        :temporal (s23x7 / 现在)
        :mod (s23x8 / 还)
        :aspect state)
    :op2 (s23x9 / 有-03
        :ARG1 (s23p3 / province
            :name (s23n6 / name
                :op1 "湖南省"))
        :ARG2 (s23x10 / 牌坊
            :quant 1
            :unit (s23x11 / 座)
            :mod (s23x12 / 至少))
        :aspect state)
    :source (s23x13 / 报道
        :source (s23n2 / newspaper
            :name (s23n7 / name
                :op1 "厦门"
                :op2 "晚报")))
    :year 2013)

# ::snt 24
# sentence level graph:
(s24x / 认为-01
    :ARG0 (s24x2 / 社会
        :mod (s24x3 / 现代))
    :ARG1 (s24a / and
        :ARG1 (s24a2 / and
            :ARG1 (s24x5 / 束缚-01
                :ARG0 (s24x15 / 牌坊
                    :mod (s24x16 / 贞节))
                :ARG1 (s24x13 / 自由
                    :possessor-of (s24x14 / 女子))
                :aspect performance))
        :ARG2 (s24i2 / identity-91
            :ARG1 s24x15
            :ARG2 (s24x10 / 糟粕
                :mod (s24x11 / 社会
                    :era (s24x12 / 封建)))
            :aspect state))
    :mod (s24x17 / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25x / 认为-01
    :ARG0 (s25x2 / 学者
        :mod (s25x3 / 现代))
    :ARG1 (s25a / and-contrast
        :ARG1 (s25i2 / identity-91
            :ARG1 s25x20
            :ARG2 (s25x10 / 工具
                :instrument-of (s25x17 / 炫耀-01
                    :ARG0 (s25x21 / 人家
                        :mod (s25x22 / 大户)
                        :mod (s25x23 / 富有))
                    :ARG1 (s25x24 / 地位
                        :mod (s25x16 / 显赫))
                    :aspect performance))
            :mod (s25x19 / 其实))
        :ARG2 (s25x9 / 关怀-01
            :ARG1 (s25x6 / 妇女
                :mod (s25x7 / 守节))
            :mod (s25x18 / 并未)
            :mod (s25x8 / 真正)
            :ARG1-of (s25x11 / 进行-01)
            :aspect process
            :polarity -)
        :topic (s25x20 / 贞节牌坊))
    :mod (s25x4 / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
        (document-creation-time :overlap s1i2)
        (document-creation-time :overlap s2i2)
        (document-creation-time :before s3x)
        (document-creation-time :before s3i)
        (past-reference :depends-on s3x11)
        (document-creation-time :overlap s4q)
        (document-creation-time :overlap s4x2)
        (document-creation-time :before s4b)
        (document-creation-time :overlap s5x)
        (document-creation-time :overlap s5x6)
        (document-creation-time :before s5x11)
        (document-creation-time :before s6x)
        (document-creation-time :overlap s7i2)
        (document-creation-time :before s7x2)
        (s7x2 :after s7x6)
        (document-creation-time :before s7x6)
        (document-creation-time :before s7x3)
        (document-creation-time :before s7x12)
        (document-creation-time :before s8x2)
        (s8x2 :after s8x13)
        (s8x2 :after s8x3)
        (s8x2 :after s8x14)
        (s8x14 :depends-on s8x8)
        (s8x13 :after s8x)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x4)
        (s9x7 :after s9x)
        (document-creation-time :before s10x27)
        (document-creation-time :before s10x22)
        (document-creation-time :before s10x23)
        (document-creation-time :before s10x19)
        (document-creation-time :before s10x20)
        (s10x22 :after s10x23)
        (s10x19 :after s10x20)
        (s10x22 :overlap s10x19)
        (s10x2 :depends-on s10x5)
        (s11x :after s10b)
        (document-creation-time :before s11x)
        (document-creation-time :before s11x2)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x2)
        (document-creation-time :overlap s13x)
        (document-creation-time :before s13x2)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x4)
        (document-creation-time :before s14x9)
        (s14x9 :before s14x4)
        (s14x4 :before s14x)
        (document-creation-time :overlap s15x)
        (document-creation-time :overlap s15i2)
        (document-creation-time :overlap s15i3)
        (past-reference :depends-on s15x4)
        (document-creation-time :before s16x8)
        (document-creation-time :overlap s16x6)
        (document-creation-time :overlap s16x)
        (document-creation-time :overlap s16x5)
        (document-creation-time :before s17x)
        (s17x :before s17x6)
        (document-creation-time :before s17x6)
        (document-creation-time :depends-on s17x4)
        (past-reference :depends-on s19h3)
        (s19x :after s19x4)
        (s19x3 :overlap s19x16)
        (s19a2 :overlap s19x7)
        (document-creation-time :before s19x)
        (document-creation-time :before s19x3)
        (document-creation-time :before s19x16)
        (document-creation-time :before s19x7)
        (document-creation-time :before s20x)
        (document-creation-time :before s20x3)
        (s20x :before s20x3)
        (past-reference :depends-on s20h)
        (document-creation-time :overlap s21x)
        (document-creation-time :overlap s21x5)
        (document-creation-time :overlap s22x)
        (document-creation-time :overlap s23x)
        (document-creation-time :overlap s23x9)
        (document-creation-time :overlap s24x)
        (document-creation-time :overlap s24x5)
        (document-creation-time :overlap s24i2)
        (document-creation-time :overlap s25x)
        (document-creation-time :overlap s25i2)
        (document-creation-time :before s25i2)
        (document-creation-time :before s25x9))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1i)
        (root :modal author)
        (author :full-affirmative s2i2)
        (author :full-affirmative s2x2)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x11)
        (root :modal author)
        (author :full-affirmative s4q)
        (author :full-affirmative s4x2)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x11)
        (root :modal author)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x13)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x14)
        (root :modal author)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s10x27)
        (author :full-affirmative s10x23)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x20)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x7)
        (author :full-affirmative s12x8)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x2)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x2)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14h)
        (author :full-affirmative s14x9)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x4)
        (root :modal author)
        (author :partial-affirmative s15x)
        (author :full-affirmative s15i2)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15i3)
        (author :full-affirmative s15c)
        (author :full-affirmative s15i3)
        (root :modal author)
        (author :full-affirmative s16x8)
        (author :full-affirmative s16i2)
        (author :neutral-affirmative s16x6)
        (author :neutral-affirmative s16x)
        (author :full-affirmative s16x5)
        (root :modal author)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x9)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x10)
        (author :full-affirmative s18x14)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19h2)
        (author :full-affirmative s19h3)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20h2)
        (author :full-affirmative s20x)
        (author :full-affirmative s20h)
        (author :full-affirmative s20h)
        (root :modal author)
        (author :full-affirmative s21x)
        (root :modal author)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x17)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x))
    :coref ((s1x2 :subset-of s1i2)
        (s1x :same-entity s2x)
        (s1x :same-entity s3x8)
        (s1x :same-entity s4a)
        (s2x6 :same-entity s5x2)
        (s1x :same-entity s5x8)
        (s1x :same-entity s6x2)
        (s1x :same-entity s7x7)
        (s2x6 :same-entity s9x4)
        (s1x :subset-of s12x4)
        (s12x4 :same-entity s13x13)
        (s13x7 :same-entity s13x4)
        (s13x13 :same-entity s14x2)
        (s15x2 :subset-of s15x8)
        (s14x2 :same-entity s16i4)
        (s14x2 :same-entity s16i3)
        (s14x2 :same-entity s16i5)
        (s1x :same-entity s17x2)
        (s19x7 :same-event s20i2)
        (s1x :same-entity s21x19)
        (s21x19 :same-entity s22i2)
        (s22x5 :subset-of s22x4)
        (s22x5 :subset-of s22x2)
        (s1x :subset-of s23x2)
        (s1x :subset-of s23x10)
        (s1x :same-entity s24x15)))

### Differences between run 1 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 一; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :mod 古代; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :aspect state; have-reason-91 :ARG2 衍生-01; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 制度 :possessor 社会; 衍生-01 :ARG1 产物; 衍生-01 :aspect performance
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 看重-01 :ARG1 and; and; and :op1 贞操; and :op2 孝义; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and ... (7 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 守节-00; 守节-00; 守节-00 :ARG0 女性; 行为 :mod 守孝-00; 守孝-00 ... (10 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01 :ARG0 牌坊; 牌坊; 牌坊 :mod and; and; and :op1 贞节; and :op2 贞寿; and :op3 贞烈; and :op4 节孝; and :op5 节烈; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹 ... (9 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-01; 区分-01 :ARG2 None; None; None :op1 贞节; None :op2 贞寿; None :op3 贞烈; None :op4 节孝; None :op5 节烈; None :op6 等; 等; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG1 事迹 ... (3 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :aspect state; 存在-01 :mod 已经; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊 ... (11 more)
  you have, the gold does not: but-91 :ARG1 exist-91; exist-91; exist-91 :ARG2 制度; 制度 :mod 旌表; exist-91 :temporal 秦代; exist-91 :mod 已经; exist-91 :aspect state; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊; 牌坊 :mod 贞孝 ... (13 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆
  you have, the gold does not: 兴建-01 :temporal 代; 代 :mod 明清; 代 :quant 二; 兴建-01 :place country; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (4 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 兴建-01 :ARG0 当局; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 种; 种; 种 :quant 一; 一 ... (7 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :ARG1 节孝祠; 节孝祠; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 拨发-01 :ARG1 银两 ... (16 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 当局 :mod 最后; 设立-01 :ARG1 祠; 祠; 祠 :mod 节孝; 节孝; have-reason-91 :ARG2 None; None; None :op1 有限-01; 数目 :possessor 银两; 银两 :purpose 建-01; None :op2 达到-01 ... (3 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :aspect performance; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01; 恪守-01 :ARG1 贞节; 恪守-01 :aspect state; 要求-02 :aspect performance; 遭到-01 :ARG1 冲击-01; 冲击-01; 冲击-01 :ARG1 习惯; 冲击-01 :aspect performance ... (15 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 遭到-01; 习惯 :topic 贞节; 遭到-01 :ARG1 冲击; 冲击; 遭到-01 :temporal 不久; have-reason-91 :ARG2 引发-01; 引发-01 :ARG1 None; None; None :op1 解放-01; None :op2 倡议-01; 倡议-01 :ARG1 平等; 平等; 平等 :mod 男女
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 政府; 政府; 政府 :mod 国民; 国民; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 政府
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一 ... (13 more)
  you have, the gold does not: 发现-01 :ARG0 文物局; 文物局; 文物局 :place county; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country; country :name name ... (18 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier ... (3 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这座; 这座; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 建-01; 建-01 :ARG1 牌坊; individual-person :mod 守节; 建-01 :temporal date-entity; date-entity; date-entity :year 1921
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; individual-person; individual-person :name name; have-rel-role-91 :ARG1 individual-person; have-rel-role-91 ... (15 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; and :op2 刻有-01; 刻有-01; 刻有-01 :ARG1 string-entity; string-entity; string-entity :value "节励松筠"; string-entity :quant 4; string-entity :unit 字; 字; 题写-01 :ARG1 string-entity ... (15 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (7 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG1 形式; 不同-01 :mod 略; 略; 不同-01 :reason 因应-00; 因应-00; 因应-00 :ARG1 地区; 地区 :mod 各; 不同-01 :aspect state; but-91 :ARG2 None; None; None :op1 identity-91 ... (5 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (19 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; 字 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 资料; 资料 :mod 相; 相; 资料 :mod 节妇 ... (8 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :aspect performance; 得到-01 :mod 必须; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :condition 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :aspect process; 得到-01 :aspect process; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; name ... (5 more)
  you have, the gold does not: consecutive :op1 掌控-01; 掌控-01 :aspect process; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; consecutive :op3 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG2 礼部; 礼部; 上报-01 :ARG1 奏请-00; 奏请-00 :ARG0 官
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; and :op1 人; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; 褒扬-01 :aspect performance ... (31 more)
  you have, the gold does not: s19and; s19and :op1 允许-01; 政府 :mod 北洋; 北洋; 允许-01 :ARG1 None; None; None :op1 人; None :op2 家属; None :op1 坊; 坊; None :op2 碑; 碑; 允许-01 :ARG2 建-01; 建-01 ... (14 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; 撰写-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; individual-person; individual-person :name name ... (8 more)
  you have, the gold does not: 撰写-01 :ARG0 person; person; person :name name; None :ARG1 person; None; None :ARG2 government-organization; government-organization; government-organization :name name; None :ARG3 检察长; 惨死-01 :ARG1 individual-person; 惨死-01 :place city; 撰写-01 :temporal date-entity; date-entity; date-entity :era 民国 ... (2 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 至少; 牌坊 :quant 10; exist-91 :aspect state; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母" ... (4 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant at-least; at-least; at-least :op1 10; include-91 :ARG2 牌坊; include-91; include-91 :ARG1 节孝坊; 节孝坊; 节孝坊 :possessor individual-person; individual-person; individual-person :name name; 位于-01 :ARG0 节孝坊 ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 包括-01 :ARG1 and; and; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name ... (11 more)
  you have, the gold does not: 包括-01 :ARG1 None; None; None :op1 坊; 坊; 坊 :mod 贞孝; 贞孝; 坊 :possessor family; family; family :name name; 坊 :place city-district; city-district; city-district :name name; city :part city-district; None :op2 坊 ... (11 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state; and-contrast :op2 有-03; 有-03 ... (11 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :mod 还; exist-91 :aspect state; None :ARG1 exist-91; None; None :ARG2 报道-01; 报道-01; 报道-01 :ARG0 newspaper ... (11 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 贞节牌坊; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; identity-91 :mod 其实; 其实; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; and-contrast :topic 贞节牌坊 ... (1 more)
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 工具 :purpose 炫耀-01; 地位 :possessor 人家; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (author :full-affirmative 存在-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)) ... (118 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (present-reference :overlap identity-91(s2)); (衍生-01(s2) :overlap identity-91(s2)); (author :full-affirmative 衍生-01(s2)); (country(s1) :same-entity country(s2)); (present-reference :overlap identity-91(s3)); (看重-01(s3) :overlap identity-91(s3)); (用于-01(s3) :overlap identity-91(s3)); (表扬-01(s3) :overlap 用于-01(s3)); (守节-00(s3) :overlap 表扬-01(s3)); (守孝-00(s3) :overlap 守节-00(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (author :full-affirmative 守节-00(s3)); (author :full-affirmative 守孝-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (country(s2) :same-entity country(s3)); (present-reference :overlap 区分-01(s4)); (不同-01(s4) :overlap 区分-01(s4)); (表扬-01(s4) :overlap 不同-01(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 追溯-02(s5)); (追溯-02(s5) :before exist-91(s5)); (得到-01(s5) :overlap 追溯-02(s5)) ... (79 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; identity-91 :ARG2 牌坊; 牌坊 :quant 一; 牌坊 :unit 种; 产物 :era 古代; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :ARG2 种; 种 :quant 一; 牌坊 :part 种; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 文化 :mod 古代; 古代 :mod country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :place country
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :aspect state; have-reason-91 :ARG2 衍生-01; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 制度 :mod 社会; 社会 :mod country; 衍生-01 :ARG1 产物; 衍生-01 :aspect performance
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :degree 非常; 看重-01 :aspect state; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节 ... (4 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :possessor 女性; 行为 :mod 守节; 行为 :mod 守孝; 用于-01 :aspect performance; identity-91 :aspect state ... (7 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01 :ARG0 牌坊; 牌坊; 牌坊 :mod and; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每; 人士 :unit 个; 个; 同-00 :polarity - ... (2 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-01; 区分-01 :ARG2 and; and :mod 等; 等; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG1 事迹; 事迹 :possessor 人士; 人士 :mod 每个; 每个; 不同-01 :mod 均; 不同-01 :aspect state
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早; 早 ... (7 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于-01; 早于-01; 早于-01 :ARG1 秦代; 早于-01 :aspect state; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; 记载 :mod 最早; 最早; 牌坊 :mod 贞孝 ... (10 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 兴建-01 :place 各地; 各地; 各地 :part country; 兴建-01 :manner 大肆
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :place 地方; 地方; 地方 :mod 各; 各; country :part 地方; 兴建-01 :temporal 代; 代 :quant 2; 代 :mod 明清; 兴建-01 :mod 大肆
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 include-91; include-91; include-91 :ARG1 种; 种 ... (8 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :place country; country :quant 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 有限-01 :ARG0 数目; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01 ... (8 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 设立-01 :place 地方; 地方; 地方 :mod 各; country :part 地方; 设立-01 :mod 最后; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 达到-01; 效果 :mod 彰显-00; 彰显-00; 彰显-00 :ARG1 守节 ... (4 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect performance
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: but-91; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 习惯; 习惯; 习惯 :mod 风俗; 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01; 恪守-01 :ARG1 贞节; 恪守-01 :aspect state; 要求-02 :aspect performance ... (10 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 遭到-01; 遭到-01 :ARG0 风俗习惯; 风俗习惯; 要求-01 :ARG1 风俗习惯; 要求-01; 要求-01 :ARG1 女性; 要求-01 :ARG2 恪守-00; 恪守-00; 恪守-00 :ARG0 女性; 恪守-00 :ARG1 贞节; 恪守-00 :aspect state; 要求-01 :aspect performance; 冲击-01 :ARG1 风俗习惯 ... (6 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "中华"; name :op2 "人民"; name :op3 "共和国"; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; and :op2 发现-01; 发现-01 :ARG0 government-organization ... (18 more)
  you have, the gold does not: 考查-01; 考查-01 :ARG0 文物局; 文物局; 文物局 :mod county; county; county :name name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省"; country :part province; country ... (27 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 村 :name 柳树; 镇 :name 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该; and :ARG2 建-01; 建-01 :degree intensifier ... (2 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这座; 这座; 村 :mod 柳树; 镇 :mod 台源; 县 :part 镇; 县; 县 :mod 该; and :op2 identity-91; identity-91; identity-91 :ARG1 牌坊; identity-91 :ARG2 建-01; 建-01 :ARG1 牌坊; 建-01 :temporal date-entity ... (3 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (11 more)
  you have, the gold does not: and :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :place 牌坊; 放-01 :aspect performance; and :op2 刻有-01; 刻有-01; 刻有-01 :ARG0 石匾; 刻有-01 :ARG1 字; 字; 字 :quant 4; 题写-01 :ARG1 字; individual-person :mod 总统; 总统 :ord ordinal-entity ... (10 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 地区 :quant 各; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; contrast-01 :ARG2 and-contrast; and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; and-contrast :ARG2 identity-91 ... (2 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG1 形式; 不同-01 :mod 略有; 不同-01 :cause 因应-01; 因应-01 :ARG0 形式; 地区 :mod 各; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; and :op2 identity-91 ... (3 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (19 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 资料; 资料 :mod 节妇; 记载-01 :place 下; 下 ... (8 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :condition 准许-01; 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 得到-01 :mod 必须; 必须; 准许-01 :aspect performance; 兴建-01 :mod 才能 ... (2 more)
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :condition 得到-01; 得到-01 :ARG0 牌坊; 得到-01 :ARG1 准许; 准许; 准许 :mod 官方; 官方; 兴建-01 :aspect process
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01; 上报-01 :ARG2 government-organization; government-organization ... (7 more)
  you have, the gold does not: consecutive :op1 掌控-01; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-00; 查访-00; 查访-00 :ARG0 官; 查访-00 :aspect performance; consecutive :op3 奏请-00; 奏请-00 :ARG2 礼部; 礼部
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; and; and :op1 人; 人; 褒扬-01 :ARG1 人; 褒扬-01; 褒扬-01 :source 旌表; 旌表; 旌表 :mod 贞节; 贞节; 褒扬-01 :aspect performance ... (23 more)
  you have, the gold does not: and :op1 允许-01; and :op1 person; person; 褒扬-00 :ARG1 person; 褒扬-00; 褒扬-00 :aspect state; 允许-01 :ARG2 建-01; 建-01; 建-01 :ARG0 同乡; 建-01 :ARG1 坊; 坊; 建-01 :affectee person; 建-01 :aspect process; 允许-01 :temporal 时期 ... (9 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 撰写-01; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op2 "高等"; name :op3 "检察厅"; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name ... (7 more)
  you have, the gold does not: individual-person :mod 检察长; 检察长 :mod 检察厅; 检察厅; 检察厅 :mod 高等; 高等; 检察厅 :mod province; province; province :name name; 惨死-01 :ARG1 individual-person; 惨死-01 :place city; 惨死-01 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :era 民国 ... (2 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; 牌坊 :mod 至少; 牌坊 :quant 10; and :ARG2 列为-01; 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊" ... (10 more)
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 地区; exist-91 :ARG2 牌坊; 牌坊 :quant 至少; 至少 :op1 10; and :op2 include-91; include-91; include-91 :ARG1 节孝坊; 节孝坊; 节孝坊 :possessor individual-person; individual-person; individual-person :name name; individual-person :mod 母; 母 ... (13 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 有名; 有名; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name ... (10 more)
  you have, the gold does not: 有名-01 :ARG1 牌坊; 有名-01; 有名-01 :aspect state; and :op1 building; building; building :name name; name :op2 "贞孝坊"; building :place city-district; city-district; city-district :name name; city :part city-district; and :op2 building; building; building :name name ... (6 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 牌坊 :mod 总共; 总共; 有-03 :temporal 现在; 有-03 :mod 还; 有-03 :aspect state ... (12 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :mod 现在; exist-91 :mod 还; exist-91 :aspect state; contrast-91 :ARG2 exist-91; exist-91; exist-91 :ARG1 province; exist-91 :ARG2 牌坊; 牌坊 :quant 至少 ... (15 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01 :ARG1 and; and; and :ARG1 and; and; and :ARG1 束缚-01; 束缚-01 :ARG0 牌坊; 牌坊; 牌坊 :mod 贞节; 贞节; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; identity-91 :ARG1 牌坊; 糟粕 :mod 社会 ... (1 more)
  you have, the gold does not: 认为-01 :ARG1 identity-91; identity-91 :ARG1 束缚-01; 束缚-01 :ARG0 贞节牌坊; 贞节牌坊; 自由 :possessor 女子; 束缚-01 :aspect state; 糟粕 :possessor 社会; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 人家 :mod 富有; 富有; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: and; and :op1 认为-01; 认为-01 :ARG1 identity-91; 工具 :purpose 炫耀-01; 富有-01 :ARG1 大户; 富有-01; 富有-01 :aspect state; 地位 :possessor 人家; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :aspect performance
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)) ... (116 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (present-reference :overlap identity-91(s2)); (identity-91(s2) :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (present-reference :overlap identity-91(s3)); (identity-91(s3) :before 看重-01(s3)); (时代(s3) :overlap 看重-01(s3)); (用于-01(s3) :overlap identity-91(s3)); (表扬-01(s3) :overlap 用于-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (present-reference :overlap 区分-01(s4)); (不同-01(s4) :overlap 区分-01(s4)); (表扬-01(s4) :overlap 区分-01(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (present-reference :overlap 存在-01(s5)); (早于-01(s5) :overlap 存在-01(s5)); (秦代(s5) :overlap 早于-01(s5)); (document-creation-time :before 追溯-02(s5)); (追溯-02(s5) :overlap 得到-01(s5)); (明代(s5) :overlap 追溯-02(s5)); (年间(s5) :overlap 得到-01(s5)); (明代(s5) :overlap 年间(s5)) ... (103 more)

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
