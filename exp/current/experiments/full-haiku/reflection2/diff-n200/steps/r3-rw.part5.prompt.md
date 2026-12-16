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
  - NEVER write `multi-sentence`. Every time the runs used it, gold had `and`.
  - No `#` comments, `...` or `?` inside graphs. Write no prose before the first graph.
  - The first line of every graph is `(sN? / concept`.
  - EVERY `(` is followed by `variable / concept`, including small nodes inside other nodes. Each of these became a broken `None` node:
    - `(ordinal-entity :value 1 :unit (辆))`, run 2 of zh-t0018, about 30 times;
    - `(have-source-91 :ARG2 …)`, `(include-91 …)` and `(and :op1 …)`, both documents;
    - `(约 :op1 900)`, `(米)`, `(公里)`, `(名)`, `(have-org-role-92 …)`, `(种)` and `(元)`.
  - Right forms: `:ord (s16o / ordinal-entity :value 2 :unit (s16u / 辆))`, `:ARG1-of (s23h / have-source-91 …)`, `:quant (s16q / 约 :op1 900) :unit (s16m / 米)`. Check every `(` before you finish.
  - NEVER write a bare word as a value. Wrong: `:mod 守节`, `:mod 各`, `:degree intensifier`. Right: `:mod (s3x / 守节)`. Only Arabic numbers, `-`, `+` and quoted strings may be bare.
  - Never define the same variable twice in a document. A variable is `s` + sentence number + lowercase letters + optional digits, never a concept name. A repeated mention inside one sentence reuses the same variable.
  - Balance the parentheses. No spaces inside a concept. No `:modal-strength` inside a graph.
  - The document block has only `:temporal`, `:modal` and `:coref`. Never add other keys: run 1 wrote `:aspect-free-note-none`.
  - Use only the relations of the specification, plus `:end-state` and `:era`, which gold uses.
    - Never write `:poss`, `:location`, `:domain`, `:range`, `:distance`, `:consecutive`, `:conj`, `:level`, `:temporal-after`, or `:time` outside a date-entity.
  - Never point `:quote` back to the node it hangs under.
- Discourse rolesets (have-cause-91, have-reason-91, but-91, have-condition-91, …), `and`, `or` and `consecutive` get NO `:aspect`.
- Tokens: each space-separated token is ONE concept, and modifiers hang off their head with `:mod`.
  - Never split a fused token. These stay whole:
    - 这场, 这次, 该次, 每一辆, 头两次, 定义户, 另一条, 数码制式, 子公司, 首款, 头戴 (头戴-01), 不得人心, 大操大办, 国家级, 多家, 反军政府, 贞孝节烈, 节孝祠, 贞节牌坊 and 去冲突地带.
    - 遇袭-00, 事发-01, 停驶-00, 失联-01, 送院-00, 写道-01, 移除-01, 购自-01, 购入-01, 自制-01, 迁至-01, 改为-01, 回放-00, 染疫-00, 行之有效-01 and 致力于-01.
  - Two separate tokens stay two nodes: 贞孝 节烈 牌坊 → (牌坊 :mod (贞孝) :mod (节烈)).
  - Gold writes `-01` on most compounds and `-00` on some (染疫-00, 送院-00, 遇袭-00, 葬-00, 告吹-00, 回放-00, 一心-00, 开小差-00, 奏请-00).
  - Idioms count as one predicate: 不 战而降 → 不战而降-01; 不治 身亡 → 不治身亡-01.
  - Recorded splits:
    - 获批 → 批-01.
    - 批予 → (批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient)).
    - 售予 → 售-01.
    - 设于 → 设-01 with :ARG3 the place.
    - 水浸 → (浸-01 :ARG2 (水)).
    - 多地 → (地 :mod (多)).
    - 启播 → (启-01 :ARG1 (播-01)).
  - Recorded glues: 每 小时 → :frequency (每小时); 副 司长 → (副司长); 各 区 → (各区).
- Keep words in Chinese, exactly as written. Use no English concepts except the NE types and abstract concepts of the specification. Quantity units are Chinese words.
- Pronouns:
  - Human pronouns → (person :refer-person … :refer-number …). 我 → (person :refer-person 1st :refer-number singular).
  - Earlier gold kept 他, 其, 她 and 之 as word nodes with :refer-person. Never use `thing` for a human.
  - Do not reuse the antecedent's variable for a pronoun.
- Indefinite 有 + noun as the subject (有 学校 强制 …) → the noun with `:quant (sNx / 有)`.
- Light verbs:
  - 进行 + event noun → the noun is the predicate.
  - 有 + verb → the verb.
  - 作出 要求 → 作出-01 :ARG1 (要求-02).
  - 予以 反击 → gold kept (予以-01 :ARG0 X :ARG1 (反击-01)).
  - 获 指定 → (获-01 :ARG0 the thing designated :ARG1 (指定-01 …)).
- Aspectual verbs: 开始 X and 继续 X → X is the head, and the aspectual verb hangs off it. 开始 面临 问题 → (面临-01 … :ARG1-of (开始-01)). 继续 逃命 → (继续-01 :ARG1 (逃命-01)) was also seen.
- Keep the verb of every clause; do not turn it into a role:
  - 用于 → (用于-01 :ARG1 thing :ARG2 use).
  - 用以 → (用以-01 :ARG0 thing :ARG1 use). Example: 用以 存放 粮食 的 仓库 → (仓库 :ARG0-of (用以-01 :ARG1 (存放-01 …))).
  - 收入 来自 X → (来自-01 :ARG0 (收入) :ARG1 X).
- Recorded verbs and roles:
  - 遭到 X → (遭到-01 :ARG0 the sufferer :ARG1 X-event).
  - A 离 B N 米 → (离-02 :ARG0 A :ARG1 B :ARG2 (distance-quantity …)).
  - X 长达 N → (长达-01 :ARG0 X :ARG1 quantity).
  - 误 以为 → (以为-01 :manner (误)).
  - 在 X 的 护送 下 → :manner (护送-01 :ARG0 X).
  - 位于 → (位于-01 :ARG0 the thing :ARG1 the place), never ARG2.
- 无需 / 不 需 + verb → the verb with `:polarity -`.
- Cleft 是…的: X 是 由 A 设计 … 的 → the verb is the root, with no identity-91. X 是 为了 Y → (identity-91 :ARG1 X :purpose Y).
- Change of state:
  - A 从 X 转型 为 Y → (转型-01 :ARG0 A :source X :end-state Y).
  - 改组 为 Y → (改组-01 :end-state Y).
  - 将 X 从 A 改为 B → (改为-01 :ARG1 X :ARG2 B :source A).
  - 降价 至 N → (降价-01 :end-state money).
- Numbers:
  - Arabic digits are numbers: `:quant 173`. 半小时 → `:quant 0.5`.
  - Money: 925 万 加元 → :quant 9250000; 14 万元 → `:quant 14 :unit (万元)`; a Chinese-character amount → a string.
  - Counts of people with 万 → a word node (人 :quant (sNq / 1760万)).
  - A denomination naming a coin → (金币 :quant 3 :unit (美元)). Prices → monetary-quantity.
  - Vague Chinese numerals stay as words: 两天 → `:quant (s12q / 两)`; 数十 → (数十); 数 → "数". Gold also kept 一 小时 → (一).
  - Classifier counts: 两条 频道 → (频道 :quant 2 :unit (条)). Put `:quant` and `:unit` directly on the noun.
  - Approximators: 约 100 → `:quant (sNa / 约 :op1 100)`. 至少 10 座 → (牌坊 :quant 10 :mod (至少)).
  - 大部分 X → (X :mod (大部分)). 每个 人士 → (人士 :quant (每) :unit (个)).
  - Earthquakes → seismic-quantity. A count of events: 3 次 空袭 → `:frequency 3`. Temperatures: (度 :quant 3.3).
  - N 年 一 遇 → (遇-01 :aspect habitual :frequency (temporal-quantity :quant 500 :unit (年))).
- Ordinals: 第二 辆 车 → (车 :ord (sNo / ordinal-entity :value 2 :unit (sNu / 辆))). 第三次 袭击 → :ord with :unit (次). 首款 → `:mod (首款)`.
- Records:
  - 创下 最高 → no 创下 node. Write (X :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (最))).
  - 1884 年 有 纪录 以来 → (纪录 :ARG1-of (have-start-91 :ARG2 date)).
- Possession and parts:
  - X 的 Y with X the owner: earlier gold wrote (Y :possessor X).
    - zh-t0011 and zh-t0018 gold mostly wrote (Y :possessor-of X): 世界中央厨房 的 车队 → (车队 :possessor-of (org)); 女子 的 自由 → (自由 :possessor-of (女子)).
    - Prefer :possessor-of.
  - Direction or part words of a place: gold nests with `:part`.
    - 加沙 南部 的 医院 → (医院 :part (南部 :part (local-region 加沙))).
    - 中国 各地 → (各地 :part (country 中国)).
    - 车队 的 7 名 工作者 → (工作者 :part (车队)).
  - Named administrative chains use :part-of: (city-district 大甲区 :part-of (city 台中市)).
  - Parts of a station: (and :op1 大堂 :op2 月台 :part (station …)).
- Historical periods (古代, 清代, 封建 时代, 民国) → `:era (清代)` in gold zh-t0011.
- Office holders and relations:
  - Gold mixes the rolesets: have-org-role-91 in earlier documents, have-org-role-92 in zh-t0018, have-rel-role-91 in zh-t0011. Use have-org-role-91 if unsure.
  - Always give the role node a variable. ARG1 is the holder, ARG2 the org or the other person, ARG3 the role. Never attach a title with `:mod`.
  - 四川 高等 检察厅 检察长 黄绶 → (individual-person :name … :ARG1-of (sNh / have-rel-role-91 :ARG2 (organization "四川" "高等" "检察厅") :ARG3 (检察长))).
  - Kin: 章小蕙 之父 → (person :ARG1-of (have-rel-role-91 :ARG2 (person 章小蕙) :ARG3 (父))).
  - Several roles: 厨师 和 餐馆 老板 X → (X :ARG1-of (have-role-91 :ARG3 (and :op1 厨师 :op2 老板))).
- Modality (document level only): the conceiver is `author`. Write `(author :full-affirmative e)` for EVERY event, including events in relative clauses and in reported speech.
  - Negated events get `:polarity -` and `(author :full-negative e)`.
  - 可能 and 似乎 → neutral-affirmative.
  - 难以 X → :polarity - on X.
  - 应, 要, 会, 必须, 才能, 已, 仍 → `:mod` words.
  - Modal and temporal triples always name an EVENT variable.
- Temporal group. EVERY event needs a temporal parent. Run 1 of zh-t0018 linked only about 15 events, while gold linked over 150.
  - Past events → `(document-creation-time :before e)`, or link them to a neighbour in the same sentence.
  - Descriptive or generic statements still true now (what something is, what still exists, what people think) → `(document-creation-time :overlap e)`. zh-t0011 gold did this for every such clause, not present-reference.
  - Subordinate events → their neighbour: `(s1b :overlap s1x)`. For X 后 Y write `(X :after Y)`.
  - A date-entity may be linked too: `(document-creation-time :before s9d)` `(s9d :contained s9x)`.
  - Never write `root :depends-on`. For 同年 / 当年, reuse the date variable.
- Coreference:
  - In an expository document about one topic (zh-t0011: 牌坊), gold linked every later mention of the topic to the FIRST mention: `(s1x :same-entity s3x8)`, `(s1x :same-entity s4a)`, … It used :subset-of for a single member of the group.
  - In news narratives (zh-t0018, 8 links), gold linked repeated mentions of the central EVENT (空袭 / 这场袭击 / 事发 / 本次空袭). It did NOT link recurring names: 世界中央厨房, 以色列, 以军.
  - Never chain generic nouns or city/country names, and never link `name` nodes.
- Predicates: look up Chinese predicates before writing a sense.
  - Recorded senses: 贴出-01, 捐出-01, 刻有-01, 批准-01, 有限-01, 困难-01, 运-02, 离-02, 作为-02, 设-01, 讲-01, 无意-01, 有利于-01, 称-02, 表示-01, 指出-01, 指-02, 宣布-01, 称为-01, 估计-01, 承认-01, 来自-01, 居-02, 用于-01, 用以-01, 追溯-02, 处于-01, 限制-02, 落地-01, 加入-02, 发展-05, 属-02, 收费-01, 想-01, 相同-01, 一样-01, 开考-01, 发挥-01, 落下-01, 重考-01, 配有-01, 批评-01, 发出-01, 至-02, 决定-01, 吸引-01, 升级-02, 降-01, 下-05, 开往-01, 隔-01, 邻近-01, 要求-02, 准备-02, 告知-01, 遭到-01, 长达-01, 以为-01, 予以-01, 致力于-01 and 存在-01.
  - 不同 → (同-01 :polarity -) in zh-t0011 (earlier gold 不同-01).
  - Adjectives used as predicates get a PropBank sense: 大-01, 突然-01, 严重-01, ….
  - 刻有: (刻有-01 :ARG1 (硬币) :ARG2 X :place (正面)).
  - 包括-01: ARG0 the whole, ARG1 the parts.
  - 发生-01: the event is ARG1.
  - 要求 someone to do → 要求-02 (ARG0 the asker, ARG1 the askee, ARG2 the action).
  - 有 / 拥有 / 具有 "has" → have-91 (ARG1 the possessor, ARG2 the thing).
- Event nouns:
  - With `-01`: 援助-01, 救援-01, 行动-01, 裁决-01, 解放-01, 倡议-01, 政变-01, 袭击-01, 空袭-01, 进攻-01, 服务-01, 安排-01, 关注-01.
  - Bare: 申请, 争议, 计划 (a noun), 限制 (a noun), 冲突, 通知, 记载, 保证, 事件.
  - 收费 X → (X :mod (收费-01)).
- Named operations and wars: 1027 行动 → (war :name …). 阿克萨 洪水 行动 → (event :name "阿克萨" "洪水" "行动"). 以色列 — 哈马斯 战争 → (war :name …).
- Property predication: an adjective is itself the event, never have-mod-91.
  - 非常 → `:degree (sNx / 非常)` (zh-t0011). 很 → :mod (很). 最X → have-degree-91 … :ARG3 (最).
- Possession and existence:
  - 在 X 有 Y → exist-91 (ARG1 the location, ARG2 the thing).
  - 没有 新 产品 发布 → (发布-01 :polarity -).
- Subsets and lists:
  - X、Y 等 Z → (Z :example (and …)).
  - 其中 → include-91 (ARG1 the subset, ARG2 the whole).
  - 等 缘故 → (缘故 :ARG2-of (include-91 :ARG1 X)).
- Distributive coordination → one `and` op per item. Alternatives → `or`.
- Relative-like trailing clauses attach to the object they describe.
- Speech:
  - Indirect speech → (表示-01 / 指出-01 / 说-01 :ARG1 content).
  - Direct quotes → :ARG1 content.
  - 根据 X (的 说法) → (main :ARG1-of (sNh / have-source-91 :ARG2 X)).
- Instruments and media: 以 X 语言 → :medium. 以 X 技术 → :instrument. 用 无线电 → :instrument.
- Times:
  - Gregorian dates → date-entity. Never invent a year. Clock times as in `05h30m`.
  - weekday and dayperiod values are word nodes: `:dayperiod (s1w / 晚)`.
  - 事发 前 3 天 / 空袭 发生 前 一 小时 → `:temporal (sNt / temporal-quantity :quant 3 :unit (sNu / 天) :mod (sNb / 前 :op1 (事发-01)))`. Gold did this in zh-t0018 sentences 8, 12 and 13.
  - 今后, 当时, 此前, 近年, 同时, 随后, 不久, 尔后, 至今 … → `:temporal (word)`.
  - 截至 / 至 + DATE → `:temporal (sNz / 至 :op1 date)`, never a predicate.
  - X 后 → (后 :op1 X). X 时, X 内, X 期间 → the same pattern. 随着 X → (随着 :op1 X).
- Copulas and appositions:
  - 是, 为, 即 and 系 → identity-91.
  - Appositions → (X :ARG1-of (identity-91 :ARG2 Y)): 人道主义 组织 世界中央厨房 → (org :ARG1-of (identity-91 :ARG2 (组织 :mod 人道主义))).
  - An abbreviation or foreign gloss in parentheses → identity-91 or 简称-01 :ARG2.
- Discourse connectives:
  - 因为 / 由于 / 因此 / 所以 / 致使 → have-cause-91 (ARG1 the result, ARG2 the cause). zh-t0011 and zh-t0018 gold used have-cause-91, not have-reason-91.
  - Inline 因 X 而 Y → :cause on Y.
  - 导致 as a verb → 导致-01.
  - 但, 但是, 然而, 虽然…但 → but-91 (gold also wrote contrast-01 / contrast-91).
  - 即使 X , Y 还是 → (but-91 :ARG1 X :ARG2 Y), as in gold zh-t0018 sentence 20.
  - 尽管 X → :concession.
  - X，而 Y 则 Z with contrasting subjects → contrast-91 or and-contrast.
  - Parallel lists → and.
  - Narrative steps (随即, 然后, 尔后, A 后 B in a chain) → consecutive with one op per step.
  - 例如 / 如 at the start of a sentence → (have-example-91 :ARG2 the sentence).
  - 不是 X 而是 Y → and-but.
  - 除了 X 外 → subtract-91.
  - 以, 为了 → :purpose.
  - 必须 X 才能 Y → (Y :condition X).
- Named entities:
  - One `:opN` per space-separated token. Leave out punctuation.
  - A name written as ONE token stays ONE op.
  - Include the type word when it is a separate token of the name ("舒哈达" "阿克萨" "医院").
  - A place word inside a name of another entity → `:place`.
- NE type choices:
  - NGOs such as 世界 中央 厨房 and the UN agencies → international-organization.
  - Armies:
    - 以色列 国防军 → (armed-organization :name "国防军" :possessor-of (country 以色列)).
    - 以军 → (军队 :possessor-of (country 以色列)).
    - 哈马斯 → armed-organization.
    - Earlier gold used military.
  - Government bodies (港府, 铸币局, 礼部, 官方) → government-organization. 政府 as a common noun stays 政府.
  - TV stations → company. Hospitals → facility. Parks → park.
  - 加沙 / 加沙 地带 → local-region.
  - 中国 → country. 台湾 → country-region. 香港 → city. 广东 → province.
- Adverbs:
  - `:mod`: 也, 亦, 又, 都, 均, 仍, 已经, 还, 只, 仅, 曾, 原本, 重新, 再次, 一直, 主要, 分别, 最终, 全员, 更 and 其实.
  - `:manner`: 逐步, 相继, 直接, 亲, 普遍, 精确, 清楚, 连续 and 大肆.
  - `:temporal`: 立刻.
  - `:frequency`: 每天. `:extent`: 大幅.
  - 为 X (for someone) → `:affectee X`.
- Aspect:
  - `habitual`: customs, rules, regular activities.
  - `state`: identity-91, have-91, exist-91, 位于, 来自, 认为, 用于, 需要, adjectives and persisting results.
  - `performance`: single completed actions.
  - `process`: unfinished events under a plan or purpose.
  - `endeavor`: actions begun but not completed (逃命, 行驶 before being hit).
  - `activity`: ongoing processes (提供 援助, 运送, 持续).

The practice material is given to you in 5 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

## Practice document 12 (zh-t0003)

The document, one sentence per line: the sentence number, a tab, its words.

1	城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。
2	该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 地区 的 列治文山 设有 分部 。
3	该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以 有线 电视 、 宽带 电视 和 卫星 电视 接收 ， 后者 于 启播 初期 则 在 贝尔 公司 的 宽带 电视 系统 播放 。
4	与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。
5	城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。
6	该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。
7	世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 。
8	该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。
9	世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙 之父 ） 于 多伦多 创办 的 加拿大 中文 电视 有限 公司 （ 简称 「 中文 电视 」 ） 。
10	而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 中文 电视 的 牌照 上 加入 条款 ， 限制 该台 于 启播 两年 内 不能 于卑诗省 落地 ， 令 世界 电视 得以 维持 其 省内 唯一 中文 电视台 的 地位 。
11	温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 资产 ， 并 同时 以 380 万元 收购 国泰 电视 。
12	两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌照 改组 为 城市 电视 ， 而 原属 中文 电视 的 全国性 电视 牌照 则 改组 为 新 时代 电视 。
13	改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 制作 一些 本地 节目 。
14	新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。
15	罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。
16	然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。
17	有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 普通话 频道 ， 对象 由 讲 粤语 的 香港 移民 转移 为 讲 普通话 的 中国 移民 和 台湾 移民 ， 并 改为 播放 中国 大陆 和 台湾 电视台 制作 的 节目 。
18	粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。
19	城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。
20	申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。
21	该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时代坊 商场 ， 全面 采用 了 数码制式 的 摄影 用具 。
22	城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放 普通话 节目 。
23	申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。
24	新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 5 月 23 日以 「 城市 2 高清 台 」 的 名义 启播 。
25	城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。
26	为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。
27	除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。
28	城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并 于 当晚 11 : 30 （ 星期六 11 : 40 、 星期日 11 : 50 ） 回放 。
29	节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。
30	此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 种类 的 节目 ， 包括 《 在 加 学 英语 》 、 《 城市 大 视界 》 、 《 专家 来 开讲 》 、 《 枫华 博览 》 、 《 都市 有约 》 、 《 新 枫采 》 、 《 家国 纵横 》 和 《 两岸 三地 加国 情 》 。
31	城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :mod (s1sf / 收费-01
                :aspect state)
            :mod (s1k / country
                :name (s1kn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :ARG1 (s1ts / 时段
            :mod (s1d / 大部分))
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1set / 设-01
        :ARG0 s1c
        :ARG1 (s1an / and
            :op1 (s1h / 时段
                :mod (s1j / 节目)
                :medium (s1kl / language
                    :name (s1kln / name :op1 "韩语")))
            :op2 (s1h2 / 时段
                :mod (s1j2 / 节目)
                :medium (s1vl / language
                    :name (s1vln / name :op1 "越南语"))))
        :aspect performance))
# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2sh / 股东
            :mod (s2mx / 最大)
            :ARG2-of (s2h / have-org-role-91
                :ARG1 (s2t / 台
                    :mod (s2g / 该))))
        :ARG2 (s2ss / company
            :name (s2ssn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :mod (s2zi / 子)
            :part-of (s2gc / company
                :name (s2gcn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2sy / 设-01
        :ARG1 (s2hq / 总部
            :possessor s2t)
        :ARG3 (s2lz / city
            :name (s2lzn / name :op1 "列治文")
            :part-of (s2dg / local-region
                :name (s2dgn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2bc / province
                    :name (s2bcn / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2sy2 / 设有-01
        :ARG0 s2t
        :ARG1 (s2fb / 分部)
        :ARG2 (s2lz2 / city
            :name (s2lz2n / name :op1 "列治文山")
            :part-of (s2dt / local-region
                :name (s2dtn / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2ao / province
                    :name (s2aon / name :op1 "安大略省"))))
        :aspect state))
# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3sy / 设有-01
        :ARG0 (s3t / 台
            :mod (s3g / 该))
        :ARG1 (s3pd / 频道
            :quant 2
            :unit (s3tiao / 条)
            :ARG1-of (s3id / identity-91
                :ARG2 (s3an / and
                    :op1 (s3ch1 / 频道
                        :mod (s3zhu / 主)
                        :ARG0-of (s3bo / 播放-01
                            :medium (s3sd / 标清)
                            :aspect habitual)
                        :ARG1-of (s3id2 / identity-91
                            :ARG2 (s3t1 / 台
                                :ord (s3o1 / ordinal-entity
                                    :value 1))))
                    :op2 (s3ch2 / broadcast-program
                        :name (s3chn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                        :ARG0-of (s3bo2 / 播放-01
                            :medium (s3hd / 高清)
                            :aspect habitual))))
        :aspect state)
    :op2 (s3rc / 接收-01
        :ARG1 s3ch1
        :place (s3qg / 全国)
        :instrument (s3and / and
            :op1 (s3yx / 电视
                :mod (s3yxm / 有线))
            :op2 (s3kd / 电视
                :mod (s3kdm / 宽带))
            :op3 (s3wx / 电视
                :mod (s3wxm / 卫星)))
        :aspect process)
    :op3 (s3bf / 播放-01
        :ARG0 s3ch2
        :medium (s3xt / 系统
            :mod (s3kd2 / 电视
                :mod (s3kd3 / 宽带))
            :possessor (s3bell / company
                :name (s3belln / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3qc / 初期
            :mod (s3qb / 启-01
                :ARG0 s3ch2
                :ARG1 (s3qs / 播-01
                    :aspect habitual)))
        :aspect habitual))
# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4ch / 频道
            :mod (s4zh / 主)
            :possessor (s4xs / company
                :name (s4xsn / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4id / identity-91
                    :ARG2 (s4jm / 姊妹台
                        :possessor (s4c / company
                            :name (s4cn / name :op1 "城市" :op2 "电视"))))))
        :ARG2 (s4pd / 频道
            :quant 2
            :unit (s4tt / 条)
            :possessor s4c)
        :aspect state)
    :op2 (s4bo / 播放-01
        :ARG0 s4pd
        :place (s4qg / 全国)
        :mod (s4gz / 各自)
        :medium (s4xh / 讯号
            :mod (s4ty / 同一))
        :aspect habitual)
    :op3 (s4sh / 设-01
        :polarity -
        :ARG1 (s4an / and
            :op1 (s4jd / 版
                :mod (s4jdm / 加东))
            :op2 (s4jx / 版
                :mod (s4jxm / 加西)))
        :aspect performance))
# ::snt 5
# sentence level graph:
(s5z / 追溯-03
    :ARG1 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG2 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5vc / city
            :name (s5vcn / name :op1 "温哥华")))
    :aspect state)
# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6cb / 创办-01
        :ARG0 (s6pp / individual-person
            :name (s6pn / name :op1 "刘天均"))
        :ARG1 (s6t / 台
            :mod (s6g / 该))
        :aspect performance)
    :op2 (s6h / 获-01
        :ARG0 s6t
        :ARG1 (s6fa / 发放-01
            :ARG0 (s6crtc / government-organization
                :name (s6crtcn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会" :op4 "CRTC"))
            :ARG1 (s6p / 牌照
                :mod (s6dq / 地区性)
                :mod (s6tv / 电视
                    :mod (s6sf / 收费-01
                        :aspect state)))
            :ARG2 s6t)
        :temporal (s6d / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6qi / 启-01
        :ARG0 s6t
        :ARG1 (s6bo / 播-01
            :aspect habitual)
        :temporal s6d
        :aspect performance))
# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7b / 广播-01
            :ARG0 (s7w / company
                :name (s7wn / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7pr / province
            :name (s7prn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7sv / 服务-01
        :ARG0 s7w
        :ARG1 (s7sq / 社群
            :mod (s7ss / 少数)
            :mod (s7zu / 族裔)
            :place (s7nei / 内
                :op1 s7pr))
        :medium (s7yan / 语言
            :ARG2-of (s7inc / include-91
                :ARG1 (s7and / and
                    :op1 (s7yue / language
                        :name (s7yuen / name :op1 "粤语"))
                    :op2 (s7gy / language
                        :name (s7gyn / name :op1 "国语"))
                    :op3 (s7pb / language
                        :name (s7pbn / name :op1 "旁遮普语"))
                    :op4 (s7deng / 等))))
        :aspect activity)
    :op3 (s7sz / 设-01
        :ARG1 (s7zb / 总部
            :possessor s7w)
        :ARG3 (s7rd / road
            :name (s7rdn / name :op1 "甘比街")
            :place (s7ct / city
                :name (s7ctn / name :op1 "温哥华" :op2 "市")))
        :aspect state))
# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8yx / 允许-01
        :polarity -
        :ARG1 (s8t / 台
            :mod (s8g / 该))
        :ARG2 (s8bf / 播放-01
            :ARG0 s8t
            :ARG1 (s8gg / 广告)
            :aspect process)
        :temporal (s8dn / 当年)
        :aspect state)
    :op2 (s8lz / 来自-01
        :ARG0 (s8sr / 收入)
        :ARG1 (s8sf / 收费-01
            :mod (s8dfh / 定义户))
        :aspect state)
    :op3 (s8qx / 取消-01
        :ARG1 (s8xz / 限制
            :mod (s8ci / 此))
        :temporal (s8d / date-entity
            :year 1992)
        :aspect performance))
# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9sq / 申请
        :ARG0 (s9w / company
            :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lic / 牌照
            :mod (s9qg / 全国性)
            :mod (s9zw / 中文)
            :mod (s9tv / 电视
                :mod (s9sf / 收费-01
                    :aspect state)))
        :ARG2 (s9crtc / government-organization
            :name (s9crtcn / name :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9pi / 批-01
        :ARG0 (s9dj / 当局)
        :ARG1 (s9yu / 予-01
            :ARG0 s9dj
            :ARG1 s9lic
            :ARG2 (s9co / company
                :name (s9con / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cr / 创办-01
                    :ARG0 (s9zj / individual-person
                        :name (s9zjn / name :op1 "章建国")
                        :ARG1-of (s9rr / have-rel-role-92
                            :ARG2 (s9xx / individual-person
                                :name (s9xxn / name :op1 "章小蕙"))
                            :ARG3 (s9fu / 父)))
                    :place (s9to / city
                        :name (s9ton / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9jc / 简称-01
                    :ARG2 (s9zh / company
                        :name (s9zhn / name :op1 "中文" :op2 "电视"))))
            :aspect performance)
        :temporal (s9d2 / date-entity
            :year 1984)
        :aspect performance))
# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10cy / 处于-01
        :ARG1 (s10ye / 业
            :mod (s10zw / 中文)
            :mod (s10dt / 电视)
            :mod (s10gb / 广播))
        :ARG2 (s10jd / 阶段
            :mod (s10qb / 起步))
        :temporal (s10dn / 当年)
        :aspect state)
    :op2 (s10r / have-reason-91
        :ARG1 (s10an / and
            :op1 (s10jr / 加入-02
                :ARG0 (s10dj / 当局)
                :ARG1 (s10tk / 条款)
                :ARG2 (s10pz / 牌照
                    :possessor (s10zt / company
                        :name (s10ztn / name :op1 "中文" :op2 "电视")))
                :aspect performance)
            :op2 (s10wj / have-reason-91
                :ARG1 (s10wc / 维持-01
                    :ARG0 (s10sw / company
                        :name (s10swn / name :op1 "世界" :op2 "电视"))
                    :ARG1 (s10dw / 地位
                        :mod (s10wy / 唯一))
                    :aspect activity)
                :ARG2 (s10xz / 限制-02
                    :ARG0 s10dj
                    :ARG1 (s10tw / 台
                        :mod (s10g2 / 该))
                    :ARG2 (s10ld / 落地-01
                        :ARG0 s10tw
                        :polarity -
                        :place (s10pv / province
                            :name (s10pvn / name :op1 "卑诗省"))
                        :temporal (s10nb / 内
                            :op1 (s10lx / temporal-quantity
                                :quant 2
                                :unit (s10nian / 年)))
                        :aspect performance)
                    :aspect performance)))
        :ARG2 (s10rz / 认为-01
            :ARG0 s10dj
            :ARG1 (s10kn / 支持-01
                :ARG0 (s10vh / local-region
                    :name (s10vhn / name :op1 "温哥华" :op2 "地区"))
                :ARG1 (s10ds / 电视台
                    :quant 2
                    :unit (s10jd2 / 间)
                    :mod (s10xh / 相互)
                    :mod (s10zw4 / 中文)
                    :ARG1-of (s10jz / 竞争-01
                        :aspect activity))
                :aspect performance)
            :aspect state)))
# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11an / and
        :op1 (s11g / company
            :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团")
            :mod (s11qx / 旗下)
            :possessor (s11p / individual-person
                :name (s11pn / name :op1 "冯永发")
                :ARG1-of (s11id / identity-91
                    :ARG2 (s11sr / 商人
                        :mod (s11hy / 华裔)
                        :place (s11vc / city
                            :name (s11vcn / name :op1 "温哥华"))))))
        :op2 (s11tv / company
            :name (s11tvn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
    :ARG1 (s11x / and
        :op1 (s11spf / 斥资-01
            :ARG0 s11g
            :ARG1 (s11sq / 收购-01
                :ARG0 s11g
                :ARG1 (s11zc / 资产
                    :possessor (s11zw / company
                        :name (s11zwn / name :op1 "中文" :op2 "电视")))
                :aspect process)
            :ARG2 (s11mny / monetary-quantity
                :quant 9250000
                :unit (s11cur / 加元))
            :aspect process)
        :op2 (s11sh / 收购-01
            :ARG0 s11g
            :ARG1 (s11gt / company
                :name (s11gtn / name :op1 "国泰" :op2 "电视"))
            :instrument (s11m2 / monetary-quantity
                :quant 3800000
                :unit (s11yuan / 元))
            :temporal (s11tm / 同时)
            :aspect process))
    :temporal (s11d / date-entity
        :year 1992)
    :aspect performance)
# ::snt 12
# sentence level graph:
(s12c / contrast-91
    :ARG1 (s12pz / 批-01
        :ARG0 (s12crtc / government-organization
            :name (s12crtcn / name :op1 "CRTC"))
        :ARG1 (s12jy / 交易
            :quant 2
            :unit (s12xiang / 项))
        :temporal (s12an / and
            :op1 (s12d1 / date-entity
                :year 1993
                :month 10)
            :op2 (s12d2 / date-entity
                :month 12))
        :aspect performance)
    :ARG2 (s12ta / 改组-01
        :ARG0 (s12lt / 台
            :quant 2)
        :ARG1 (s12an2 / and
            :op1 (s12ca / 改组-01
                :ARG1 (s12lc / 牌照
                    :mod (s12dq / 地区性)
                    :mod (s12dv / 电视)
                    :ARG1-of (s12sh / 属-02
                        :ARG2 (s12gt / company
                            :name (s12gtn / name :op1 "国泰" :op2 "电视"))
                        :mod (s12yu / 原)
                        :aspect state))
                :end-state (s12cs / company
                    :name (s12csn / name :op1 "城市" :op2 "电视"))
                :aspect performance)
            :op2 (s12cb / 改组-01
                :ARG1 (s12lb / 牌照
                    :mod (s12qy / 全国性)
                    :mod (s12dv2 / 电视)
                    :ARG1-of (s12sh2 / 属-02
                        :ARG2 (s12zw / company
                            :name (s12zwn / name :op1 "中文" :op2 "电视"))
                        :mod (s12yu2 / 原)
                        :aspect state))
                :end-state (s12xn / company
                    :name (s12xnn / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect performance))
        :temporal (s12sh3 / 随后)
        :mod (s12y / 亦)
        :aspect performance))
# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13an / and
        :op1 (s13xs / 限于-02
            :ARG0 (s13c / company
                :name (s13cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13yn / 以内
                :op1 (s13pr / province
                    :name (s13prn / name :op1 "卑诗省")))
            :ARG2 (s13gb / 广播-01
                :ARG0 s13c
                :aspect state)
            :mod (s13jx / 继续)
            :temporal (s13hou / 后
                :op1 (s13gz / 改组-01
                    :aspect performance))
            :aspect state)
        :op2 (s13fw / identity-91
            :ARG1 (s13yy / 语言
                :medium-of (s13sv / 服务-01
                    :ARG0 s13c
                    :mod (s13zy / 主要)))
            :ARG2 (s13ww / and
                :op1 (s13yue / language
                    :name (s13yuen / name :op1 "粤语"))
                :op2 (s13pt / language
                    :name (s13ptn / name :op1 "普通话")))
            :aspect state)
        :op3 (s13kz / 开始-01
            :ARG0 s13c
            :ARG1 (s13bo / 播放-01
                :ARG0 s13c
                :ARG1 (s13jm / 节目
                    :possessor (s13yz / company
                        :name (s13yzn / name :op1 "亚洲" :op2 "电视")))
                :aspect performance)
            :aspect performance))
    :ARG2 (s13zz / 制作-01
        :ARG0 s13c
        :ARG1 (s13jm2 / 节目
            :mod (s13qy2 / 一些)
            :mod (s13bd / 本地))
        :mod (s13ye / 也)
        :aspect habitual))
# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14g / company
        :name (s14gn / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14sh / 售-01
        :ARG0 s14g
        :ARG1 (s14c / company
            :name (s14cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14lz / company
            :name (s14lzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :temporal (s14d / date-entity
        :year 1995)
    :purpose (s14fz / 发展-01
        :ARG0 s14g
        :ARG1 (s14nt / company
            :name (s14ntn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :manner (s14jz / 集中)
        :aspect process)
    :aspect endeavor)
# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15l / company
        :name (s15ln / name :op1 "罗渣士"))
    :ARG1 (s15and / and
        :op1 (s15zh / 转型-01
            :ARG0 (s15z / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15src / 台
                :mod (s15tv / 电视
                    :mod (s15yx / 有线)))
            :end-state (s15pd / 频道
                :mod (s15dm / 地面)
                :mod (s15gb / 广播))
            :aspect process)
        :op2 (s15jr / 加入-02
            :ARG0 s15l
            :ARG1 (s15ds / 电视节目
                :medium (s15yy / 语言
                    :quant 11
                    :unit (s15zhong / 种)))
            :aspect performance))
    :temporal (s15dt / 当时)
    :aspect endeavor)
# ::snt 16
# sentence level graph:
(s16r / have-reason-91
    :ARG1 (s16gx / 告吹-00
        :ARG0 (s16j / 计划))
    :ARG2 (s16and / and
        :op1 (s16gb / 改变-01
            :ARG0 (s16xs / company
                :name (s16xsn / name :op1 "新" :op2 "时代"))
            :ARG1 (s16cz / 初衷)
            :temporal (s16hl / 后来)
            :aspect performance)
        :op2 (s16bx / 表示-01
            :ARG0 s16xs
            :ARG1 (s16wy / 无意-01
                :ARG0 s16xs
                :ARG1 (s16fq / 放弃-01
                    :ARG0 s16xs
                    :ARG1 (s16pz / 牌照
                        :possessor (s16ct / company
                            :name (s16ctn / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16sz / 听证会
                :mod (s16crtc / government-organization
                    :name (s16crtcn / name :op1 "CRTC")))
            :aspect performance)))
# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17an / and
        :op1 (s17gg / 改革-01
            :ARG1 (s17c / company
                :name (s17cn0 / name :op1 "城市" :op2 "电视"))
            :mod (s17zc / 再度)
            :aspect performance)
        :op2 (s17zh / 转型-01
            :ARG0 s17c
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :end-state (s17pd / 频道
                :quant 1
                :unit (s17ge / 个)
                :mod (s17qu / 全)
                :mod (s17pt / language
                    :name (s17ptn / name :op1 "普通话")))
            :aspect performance)
        :op3 (s17zy / 转移-01
            :ARG1 (s17dx / 对象)
            :ARG2 (s17mg / 移民
                :mod (s17hk / city
                    :name (s17hkn / name :op1 "香港"))
                :ARG0-of (s17jy / 讲-01
                    :ARG1 (s17yue / language
                        :name (s17yuen / name :op1 "粤语"))
                    :aspect state))
            :ARG3 (s17and2 / and
                :op1 (s17mc / 移民
                    :mod (s17cn / country
                        :name (s17cnn / name :op1 "中国"))
                    :ARG0-of (s17jy2 / 讲-01
                        :ARG1 (s17pth / language
                            :name (s17pthn / name :op1 "普通话"))
                        :aspect state))
                :op2 (s17mt / 移民
                    :mod (s17tw / country-region
                        :name (s17twn / name :op1 "台湾"))))
            :aspect performance)
        :op4 (s17gm / 改为-01
            :ARG0 s17c
            :ARG2 (s17bf / 播放-01
                :ARG0 s17c
                :ARG1 (s17jd / 节目
                    :ARG1-of (s17zz / 制作-01
                        :ARG0 (s17any / and
                            :op1 (s17cd / country-region
                                :name (s17cdn / name :op1 "中国" :op2 "大陆"))
                            :op2 (s17tv2 / 电视台
                                :place (s17tw2 / country-region
                                    :name (s17tw2n / name :op1 "台湾")))))
                :aspect process)
            :aspect performance))
    :ARG2 (s17zx / 增加-01
        :ARG1 (s17m / 移民
            :ARG0-of (s17lk / 来自-01
                :ARG1 (s17gt2 / and
                    :op1 (s17cn2 / country
                        :name (s17cn2n / name :op1 "中国"))
                    :op2 (s17tw3 / country-region
                        :name (s17tw3n / name :op1 "台湾"))))
            :ARG0-of (s17cz / 操-01
                :ARG1 (s17pth2 / language
                    :name (s17pth2n / name :op1 "普通话"))
                :aspect state))
        :manner (s17zj / 逐渐)
        :aspect activity))
# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18dy / 顶替-01
        :ARG1 (s18sn / company
            :name (s18snn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18mk / 市场
            :mod (s18dn / 电视)
            :possessor (s18m / 移民
                :mod (s18hk / city
                    :name (s18hkn / name :op1 "香港"))
                :ARG0-of (s18jy / 讲-01
                    :ARG1 (s18yue / language
                        :name (s18yuen / name :op1 "粤语"))
                    :aspect state)))
        :aspect performance)
    :op2 (s18dd / 掉往-00
        :ARG1 (s18jm / 节目
            :quant (s18bf / 部分
                :mod (s18xs / 小))
            :possessor (s18ya / company
                :name (s18yan / name :op1 "亚洲" :op2 "电视")))
        :goal s18sn
        :mod (s18yi / 亦)
        :aspect performance)
    :op3 (s18bo / 播放-01
        :ARG0 s18sn
        :ARG1 s18jm
        :aspect process))
# ::snt 19
# sentence level graph:
(s19sq / 申请
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19gb / 改为-01
        :ARG1 (s19pl / 牌照
            :possessor s19c)
        :source (s19dq / 电视
            :mod (s19sf / 收费-01
                :aspect state)
            :mod (s19dqx / 地区性))
        :ARG2 (s19qg / 电视
            :mod (s19sf2 / 收费-01
                :aspect state)
            :mod (s19qgx / 全国性))
        :aspect process)
    :ARG2 (s19crtc / government-organization
        :name (s19crtcn / name :op1 "CRTC"))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)
# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20pz / 批-01
        :ARG1 (s20sq / 申请)
        :temporal (s20dd / date-entity
            :year 2001
            :month 5)
        :aspect performance)
    :op2 (s20kq / 开始-01
        :ARG0 (s20c / company
            :name (s20cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20bo / 播放-01
            :ARG0 s20c
            :place (s20nt / 全国)
            :aspect performance)
        :temporal (s20d / date-entity
            :year 2001
            :season (s20qj / 秋季))
        :mod (s20y / 亦)
        :aspect performance))
# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21mv / 迁至-01
        :ARG0 (s21and / and
            :op1 (s21t / 台
                :mod (s21g / 该))
            :op2 (s21xs / company
                :name (s21xsn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG1 (s21hq / 总部
            :possessor s21t
            :mod (s21jx / 加西)
            :mod (s21wh / 温哥华))
        :source (s21js / 旧址
            :place (s21bl / road
                :name (s21bln / name :op1 "百老汇" :op2 "西街")
                :place (s21cy / city
                    :name (s21cyn / name :op1 "温哥华" :op2 "市"))))
        :ARG2 (s21sc / building
            :name (s21scn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :possessor (s21g2 / company
                :name (s21g2n / name :op1 "新" :op2 "时代" :op3 "集团")))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :aspect performance)
    :op2 (s21cy2 / 采用-01
        :ARG0 s21t
        :ARG1 (s21yq / 用具
            :mod (s21sy / 摄影)
            :mod (s21sz / 数码制式))
        :mod (s21qm / 全面)
        :aspect performance))
# ::snt 22
# sentence level graph:
(s22sq / 申请
    :ARG0 (s22c / company
        :name (s22cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22cy / 创办-01
        :ARG0 s22c
        :ARG1 (s22ch / broadcast-program
            :name (s22chn / name :op1 "Talentvision" :op2 "II")
            :quant 1
            :unit (s22tiao / 条)
            :mod (s22ling / 另)
            :mod (s22qg / 全国性)
            :mod (s22sf / 收费-01
                :aspect state)
            :ARG0-of (s22bo / 播放-01
                :ARG1 (s22jm / 节目
                    :medium (s22pt / language
                        :name (s22ptn / name :op1 "普通话")))
                :mod (s22zy / 主要)
                :aspect process))
        :aspect process)
    :ARG2 (s22crtc / government-organization
        :name (s22crtcn / name :op1 "CRTC"))
    :temporal (s22d / date-entity
        :year 2008)
    :aspect performance)
# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23sq / 批-01
        :ARG1 (s23sx / 申请)
        :temporal (s23d / date-entity
            :year 2009)
        :mod (s23ceng / 曾)
        :aspect performance)
    :ARG2 (s23qi / 启-01
        :ARG0 (s23t / 台
            :mod (s23g / 该))
        :ARG1 (s23bo / 播-01
            :aspect habitual)
        :polarity -
        :mod (s23yc / 一直)
        :aspect process))
# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24sq / 申请
        :ARG0 (s24g / company
            :name (s24gn / name :op1 "新" :op2 "时代"))
        :temporal (s24d1 / date-entity
            :year 2012
            :month 6)
        :mod (s24cx / 重新)
        :ARG1 (s24cr / 创办-01
            :ARG0 s24g
            :ARG1 (s24tv / broadcast-program
                :name (s24tvn / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :aspect performance)
    :op2 (s24pz / 批-01
        :ARG1 s24sq
        :temporal (s24d2 / date-entity
            :year 2013
            :month 2)
        :mod (s24zc / 再次)
        :aspect performance)
    :op3 (s24qi / 启-01
        :ARG0 (s24ch / broadcast-program
            :name (s24chn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
            :ARG1-of (s24id / identity-91
                :ARG2 s24tv))
        :ARG1 (s24bo / 播-01
            :aspect habitual)
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :aspect performance))
# ::snt 25
# sentence level graph:
(s25b / 播放-01
    :ARG0 (s25mc / 频道
        :mod (s25zhu / 主)
        :possessor (s25c / company
            :name (s25cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s25tv / 电视剧
        :quant 3
        :unit (s25tao / 套)
        :ARG1-of (s25gm / 购自-01
            :ARG2 (s25and / and
                :op1 (s25cn2 / country-region
                    :name (s25cnn / name :op1 "中国" :op2 "大陆"))
                :op2 (s25tw / country-region
                    :name (s25twn / name :op1 "台湾")))
            :mod (s25zy / 主要)
            :aspect performance))
    :temporal (s25xs / 现时)
    :frequency (s25mt / 每天)
    :mod (s25zd / 重点)
    :aspect habitual)
# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26tv / 电视剧
        :quant 3
        :unit (s26wj / 文件)
        :mod (s26g / 该))
    :frequency (s26fq / 两次
        :mod (s26mt / 每天))
    :mod (s26y / 亦)
    :purpose (s26an / and
        :op1 (s26pe / 配合-01
            :ARG1 (s26gf / 覆盖-01
                :ARG0 (s26t / 台
                    :mod (s26g2 / 该))
                :ARG1 (s26lg / 两岸
                    :mod (s26dx / 东西))
                :medium (s26xh / 讯号
                    :mod (s26dy / 单一))
                :aspect activity)
            :aspect process)
        :op2 (s26yc / 迎合-01
            :ARG1 (s26gz / 观众
                :mod (s26sq / 时区)
                :mod (s26bt / 不同))
            :aspect process))
    :aspect habitual)
# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27zz / 自制-01
        :ARG0 (s27c / company
            :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27jm / 电视节目)
        :purpose (s27mz / 满足-01
            :ARG0 s27c
            :ARG2 (s27tk / 条款
                :ARG1-of (s27dx / 定下-01
                    :ARG0 (s27crtc / government-organization
                        :name (s27crtcn / name :op1 "CRTC")))
                :mod (s27zb / 制作-01
                    :place (s27bd / 本地))))
        :mod (s27yi / 亦)
        :aspect state)
    :ARG2 (s27gm / 购入-01
        :ARG0 s27c
        :ARG1 (s27jm2 / 电视节目)
        :source (s27hw / 海外)
        :aspect performance))
# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28bo / 播放-01
        :ARG1 (s28p / broadcast-program
            :name (s28pn / name :op1 "晚间" :op2 "新闻")
            :mod (s28xw / 新闻)
            :ARG1-of (s28zi / 自制-01
                :ARG0 (s28c / company
                    :name (s28cn / name :op1 "城市" :op2 "电视"))
                :aspect state))
        :temporal (s28xs / 现时)
        :temporal (s28rt / rate-entity-91
            :ARG2 (s28dt / date-entity
                :time (s28h / h19m30)))
        :aspect habitual)
    :op2 (s28id / identity-91
        :ARG1 (s28cz / 长度
            :duration-of (s28gy / 节目))
        :ARG2 (s28dur / temporal-quantity
            :quant (s28yi / 一)
            :unit (s28xs2 / 小时))
        :temporal (s28gr / 工作日)
        :aspect state)
    :op3 (s28id2 / identity-91
        :ARG1 (s28zm / 周末)
        :ARG2 (s28dur2 / temporal-quantity
            :quant 0.5
            :unit (s28xs3 / 小时))
        :aspect state)
    :op4 (s28hs / 回放-00
        :ARG1 s28p
        :temporal (s28d1 / date-entity
            :time (s28h2 / h23m30))
        :temporal (s28an / and
            :op1 (s28w1 / date-entity
                :weekday (s28wk / 星期六)
                :time (s28h3 / h23m40))
            :op2 (s28w2 / date-entity
                :weekday (s28wk2 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect performance))
# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29zb / 制作-01
        :ARG1 (s29n / 节目)
        :place (s29zb2 / 直播室
            :place (s29sc / building
                :name (s29scn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")))
        :aspect habitual)
    :op2 (s29dr / 担任-01
        :ARG0 (s29and / and
            :op1 (s29qr / individual-person
                :name (s29qrn / name :op1 "邱荣"))
            :op2 (s29yt / individual-person
                :name (s29ytn / name :op1 "叶一滔"))
            :op3 (s29cs / individual-person
                :name (s29csn / name :op1 "成松子")))
        :ARG1 (s29zb3 / 主播)
        :manner (s29lt / 轮流)
        :aspect performance))
# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30yr / 引入-01
        :ARG0 (s30c / company
            :name (s30cn0 / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30zy / 节目
            :mod (s30xw / 新闻)
            :possessor (s30and / and
                :op1 (s30cc / company
                    :name (s30ccn / name :op1 "中央" :op2 "电视台")
                    :place (s30cnc / country
                        :name (s30cnn / name :op1 "中国")))
                :op2 (s30tv / company
                    :name (s30tvn / name :op1 "TVBS")
                    :place (s30tw / country-region
                        :name (s30twn / name :op1 "台湾")))))
        :instrument (s30tj / 技术
            :mod (s30wx / 卫星))
        :aspect performance)
    :op2 (s30cb / 播出-01
        :ARG1 s30zy
        :temporal (s30sj / 时间
            :mod (s30xl / 下列))
        :aspect performance)
    :op3 (s30zy2 / 自制-01
        :ARG0 s30c
        :ARG1 (s30jm / 节目
            :mod (s30qt / 其它)
            :mod (s30zl2 / 种类))
        :mod (s30y / 亦)
        :aspect performance)
    :op4 (s30bq / 包括-01
        :ARG0 s30jm
        :ARG1 (s30lst / and
            :op1 (s30p1 / broadcast-program
                :name (s30n1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
            :op2 (s30p2 / broadcast-program
                :name (s30n2 / name :op1 "城市" :op2 "大" :op3 "视界"))
            :op3 (s30p3 / broadcast-program
                :name (s30n3 / name :op1 "专家" :op2 "来" :op3 "开讲"))
            :op4 (s30p4 / broadcast-program
                :name (s30n4 / name :op1 "枫华" :op2 "博览"))
            :op5 (s30p5 / broadcast-program
                :name (s30n5 / name :op1 "都市" :op2 "有约"))
            :op6 (s30p6 / broadcast-program
                :name (s30n6 / name :op1 "新" :op2 "枫采"))
            :op7 (s30p7 / broadcast-program
                :name (s30n7 / name :op1 "家国" :op2 "纵横"))
            :op8 (s30p8 / broadcast-program
                :name (s30n8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))
        :aspect performance))
# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31jx / 介乎-01
        :ARG0 (s31hk / 时段
            :mod (s31kj / 节目)
            :medium (s31kr / language
                :name (s31krn / name :op1 "韩语"))
            :possessor (s31c / company
                :name (s31cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31and / and
            :op1 (s31t1 / date-entity
                :time (s31h1 / h10m0))
            :op2 (s31t2 / date-entity
                :time (s31h2b / h12m0)))
        :aspect state)
    :op2 (s31bo / 播放-01
        :ARG1 (s31vt / 时段
            :mod (s31kj2 / 节目)
            :medium (s31vl2 / language
                :name (s31vln2 / name :op1 "越南语")))
        :aspect habitual)
    :op3 (s31gt / 介乎-01
        :ARG0 s31vt
        :ARG1 (s31and2 / and
            :op1 (s31t3 / date-entity
                :time (s31h3b / h1m30))
            :op2 (s31t4 / date-entity
                :time (s31h4b / h4m0)))
        :aspect state))
# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
        (s1i :overlap s1b)
        (s1i :overlap s1set)
        (present-reference :overlap s2i)
        (s2i :overlap s2sy)
        (s2i :overlap s2sy2)
        (document-creation-time :overlap s3sy)
        (s3sy :overlap s3rc)
        (s3sy :overlap s3bf)
        (present-reference :overlap s4d)
        (s4d :overlap s4bo)
        (s4d :overlap s4sh)
        (present-reference :overlap s5z)
        (document-creation-time :before s6cb)
        (s6cb :after s6h)
        (s6h :overlap s6qi)
        (s6d :overlap s6h)
        (present-reference :overlap s7x)
        (s7x :overlap s7sv)
        (s7x :overlap s7sz)
        (document-creation-time :before s8qx)
        (s8d :overlap s8qx)
        (s8qx :overlap s8yx)
        (s8qx :overlap s8lz)
        (document-creation-time :before s9sq)
        (s9d :overlap s9sq)
        (s9sq :after s9pi)
        (s9d2 :overlap s9pi)
        (document-creation-time :before s10cy)
        (s10cy :overlap s10jr)
        (s10cy :overlap s10rz)
        (document-creation-time :before s11a)
        (s11d :overlap s11a)
        (s11a :overlap s11spf)
        (s11a :overlap s11sh)
        (document-creation-time :before s12pz)
        (s12d1 :overlap s12pz)
        (s12pz :after s12ta)
        (s12ta :overlap s12ca)
        (s12ta :overlap s12cb)
        (present-reference :overlap s13xs)
        (s13xs :before s13gz)
        (s13xs :overlap s13fw)
        (s13xs :overlap s13kz)
        (document-creation-time :before s14p)
        (s14d :overlap s14p)
        (s14p :overlap s14sh)
        (s14p :overlap s14fz)
        (s14p :overlap s15p)
        (s15p :overlap s15zh)
        (s15p :overlap s15jr)
        (document-creation-time :before s16gx)
        (s16bx :after s16gx)
        (s16gb :overlap s16bx)
        (document-creation-time :before s17zh)
        (s17d :overlap s17zh)
        (s17zh :overlap s17gg)
        (s17zh :overlap s17zy)
        (s17zh :overlap s17gm)
        (s17zh :overlap s17zx)
        (present-reference :overlap s18dy)
        (s18dy :overlap s18dd)
        (s18dy :overlap s18bo)
        (document-creation-time :before s19sq)
        (s19d :overlap s19sq)
        (s19sq :overlap s19gb)
        (document-creation-time :before s20pz)
        (s20d :overlap s20pz)
        (s20pz :after s20kq)
        (s20kq :overlap s20bo)
        (document-creation-time :before s21mv)
        (s21d :overlap s21mv)
        (s21mv :overlap s21cy2)
        (document-creation-time :before s22sq)
        (s22d :overlap s22sq)
        (s22sq :overlap s22cy)
        (s22cy :overlap s22bo)
        (document-creation-time :before s23sq)
        (s23d :overlap s23sq)
        (s23sq :after s23qi)
        (document-creation-time :before s24sq)
        (s24d1 :overlap s24sq)
        (s24sq :after s24pz)
        (s24pz :after s24qi)
        (present-reference :overlap s25b)
        (s25b :overlap s25gm)
        (present-reference :overlap s26p)
        (s26p :overlap s26pe)
        (s26p :overlap s26yc)
        (present-reference :overlap s27zz)
        (s27zz :overlap s27gm)
        (present-reference :overlap s28bo)
        (s28bo :overlap s28id)
        (s28bo :overlap s28id2)
        (s28bo :overlap s28hs)
        (present-reference :overlap s29zb)
        (s29zb :overlap s29dr)
        (present-reference :overlap s30yr)
        (s30yr :overlap s30cb)
        (s30yr :overlap s30zy2)
        (s30zy2 :overlap s30bq)
        (present-reference :overlap s31jx)
        (s31jx :overlap s31bo)
        (s31jx :overlap s31gt))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1b)
        (author :full-affirmative s1set)
        (author :full-affirmative s2i)
        (author :full-affirmative s2sy)
        (author :full-affirmative s2sy2)
        (author :full-affirmative s3sy)
        (author :full-affirmative s3id)
        (author :full-affirmative s3id2)
        (author :full-affirmative s3bo)
        (author :full-affirmative s3bo2)
        (author :neutral-affirmative s3rc)
        (author :full-affirmative s3bf)
        (author :full-affirmative s3qb)
        (author :full-affirmative s3qs)
        (author :full-affirmative s4d)
        (author :full-affirmative s4bo)
        (author :full-negative s4sh)
        (author :neutral-affirmative s5z)
        (author :full-affirmative s6cb)
        (author :full-affirmative s6h)
        (author :full-affirmative s6fa)
        (author :full-affirmative s6qi)
        (author :full-affirmative s6bo)
        (author :full-affirmative s7x)
        (author :full-affirmative s7b)
        (author :full-affirmative s7sv)
        (author :full-affirmative s7sz)
        (author :full-negative s8yx)
        (author :full-affirmative s8bf)
        (author :full-affirmative s8lz)
        (author :full-affirmative s8qx)
        (author :full-affirmative s8sf)
        (author :full-affirmative s9sq)
        (author :full-affirmative s9pi)
        (author :full-affirmative s9yu)
        (author :full-affirmative s9cr)
        (author :full-affirmative s10cy)
        (author :full-affirmative s10jr)
        (author :full-affirmative s10wc)
        (author :full-affirmative s10xz)
        (author :full-negative s10ld)
        (author :partial-negative s10kn)
        (author :full-affirmative s10rz)
        (author :full-affirmative s10jz)
        (author :full-affirmative s11a)
        (author :full-affirmative s11sq)
        (author :full-affirmative s11spf)
        (author :full-affirmative s11sh)
        (author :full-affirmative s12pz)
        (author :full-affirmative s12ta)
        (author :full-affirmative s12ca)
        (author :full-affirmative s12cb)
        (author :full-affirmative s12sh)
        (author :full-affirmative s12sh2)
        (author :full-affirmative s13xs)
        (author :full-affirmative s13gz)
        (author :full-affirmative s13fw)
        (author :full-affirmative s13sv)
        (author :full-affirmative s13kz)
        (author :full-affirmative s13bo)
        (author :full-affirmative s13zz)
        (author :full-affirmative s13gb)
        (author :full-affirmative s14p)
        (author :full-affirmative s14sh)
        (author :full-affirmative s14fz)
        (author :full-affirmative s15p)
        (author :full-affirmative s15zh)
        (author :full-affirmative s15jr)
        (author :full-affirmative s16gx)
        (author :full-affirmative s16gb)
        (author :full-affirmative s16bx)
        (author :full-affirmative s16wy)
        (author :full-affirmative s16fq)
        (author :full-affirmative s17gg)
        (author :full-affirmative s17zh)
        (author :full-affirmative s17zy)
        (author :full-affirmative s17gm)
        (author :full-affirmative s17bf)
        (author :full-affirmative s17zx)
        (author :full-affirmative s17lk)
        (author :full-affirmative s17cz)
        (author :full-affirmative s17jy)
        (author :full-affirmative s17jy2)
        (author :full-affirmative s17zz)
        (author :full-affirmative s18dy)
        (author :full-affirmative s18dd)
        (author :full-affirmative s18bo)
        (author :full-affirmative s19sq)
        (author :full-affirmative s19gb)
        (author :full-affirmative s20pz)
        (author :full-affirmative s20kq)
        (author :full-affirmative s20bo)
        (author :full-affirmative s20sq)
        (author :full-affirmative s21mv)
        (author :full-affirmative s21cy2)
        (author :full-affirmative s22sq)
        (author :full-affirmative s22cy)
        (author :full-affirmative s22bo)
        (author :full-affirmative s23sq)
        (author :full-negative s23qi)
        (author :full-affirmative s24sq)
        (author :full-affirmative s24cr)
        (author :full-affirmative s24pz)
        (author :full-affirmative s24qi)
        (author :full-affirmative s25b)
        (author :full-affirmative s25gm)
        (author :full-affirmative s26p)
        (author :full-affirmative s26pe)
        (author :full-affirmative s26yc)
        (author :full-affirmative s26gf)
        (author :full-affirmative s27zz)
        (author :full-affirmative s27mz)
        (author :full-affirmative s27gm)
        (author :full-affirmative s28bo)
        (author :full-affirmative s28id)
        (author :full-affirmative s28id2)
        (author :full-affirmative s28hs)
        (author :full-affirmative s29zb)
        (author :full-affirmative s29dr)
        (author :full-affirmative s30yr)
        (author :full-affirmative s30cb)
        (author :full-affirmative s30zy2)
        (author :full-affirmative s30bq)
        (author :full-affirmative s31jx)
        (author :full-affirmative s31bo)
        (author :full-affirmative s31gt))
    :coref ((s1c :same-entity s2t)
        (s2t :same-entity s3t)
        (s3t :same-entity s4c)
        (s4c :same-entity s5c)
        (s5c :same-entity s6t)
        (s6t :same-entity s8t)
        (s8t :same-entity s10tw)
        (s10tw :same-entity s12cs)
        (s12cs :same-entity s13c)
        (s13c :same-entity s14c)
        (s14c :same-entity s15z)
        (s15z :same-entity s16ct)
        (s16ct :same-entity s17c)
        (s17c :same-entity s19c)
        (s19c :same-entity s20c)
        (s20c :same-entity s21t)
        (s21t :same-entity s22c)
        (s22c :same-entity s23t)
        (s23t :same-entity s25c)
        (s25c :same-entity s26t)
        (s26t :same-entity s27c)
        (s27c :same-entity s28c)
        (s28c :same-entity s30c)
        (s30c :same-entity s31c)
        (s5w :same-entity s7w)
        (s7w :same-entity s9w)
        (s9w :same-entity s10sw)
        (s2gc :same-entity s11g)
        (s11g :same-entity s14g)
        (s14g :same-entity s16xs)
        (s16xs :same-entity s21g2)
        (s21g2 :same-entity s24g)
        (s4xs :same-entity s12xn)
        (s12xn :same-entity s14nt)
        (s14nt :same-entity s18sn)
        (s14lz :same-entity s15l)
        (s11gt :same-entity s12gt)
        (s9zh :same-entity s10zt)
        (s10zt :same-entity s11zw)
        (s11zw :same-entity s12zw)
        (s6crtc :same-entity s9crtc)
        (s9crtc :same-entity s12crtc)
        (s12crtc :same-entity s16crtc)
        (s16crtc :same-entity s19crtc)
        (s19crtc :same-entity s22crtc)
        (s22crtc :same-entity s27crtc)
        (s3ch1 :same-entity s25mc)
        (s3ch2 :same-entity s24ch)
        (s22ch :same-entity s24tv)
        (s28p :same-entity s29n)
        (s25tv :same-entity s26tv)
        (s21sc :same-entity s29sc)
        (s19sq :same-event s20sq)
        (s22sq :same-event s23sx)
        (s12ta :same-event s13gz)
        (s14p :same-event s16j)
        (s24sq :same-event s24sq)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1c / company
            :name (s1n / name :op1 "城市" :op2 "电视"))
        :ARG2 (s1t / 电视台
            :quant 1
            :unit (s1u / 间)
            :mod (s1x / 收费-01
                :aspect state)
            :place (s1k / country
                :name (s1kn / name :op1 "加拿大")))
        :aspect state)
    :op2 (s1b / 广播-01
        :ARG0 s1c
        :ARG1 (s1ts / 时段
            :mod (s1dp / 大部分))
        :medium (s1l / language
            :name (s1ln / name :op1 "普通话"))
        :aspect habitual)
    :op3 (s1sh / 设-01
        :ARG0 s1c
        :ARG1 (s1and / and
            :op1 (s1h / 时段
                :mod (s1jm / 节目)
                :medium (s1hl / language
                    :name (s1hn / name :op1 "韩语")))
            :op2 (s1v / 时段
                :mod (s1jm2 / 节目)
                :medium (s1vl / language
                    :name (s1vn / name :op1 "越南语"))))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2s / 股东
            :mod (s2m / 最大)
            :ARG2-of (s2r / have-org-role-91
                :ARG1 (s2t / 台
                    :mod (s2g / 该))))
        :ARG2 (s2sub / company
            :name (s2sn / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :mod (s2z / 子)
            :part (s2par / company
                :name (s2pn / name :op1 "新" :op2 "时代" :op3 "集团")))
        :aspect state)
    :op2 (s2h / 设-01
        :ARG1 (s2hq / 总部)
        :ARG3 (s2c1 / city
            :name (s2cn1 / name :op1 "列治文")
            :part-of (s2r1 / local-region
                :name (s2rn / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2p1 / province
                    :name (s2pn1 / name :op1 "卑诗省"))))
        :aspect performance)
    :op3 (s2h2 / 设-01
        :ARG1 (s2fb / 分部)
        :ARG3 (s2c2 / location
            :name (s2cn2 / name :op1 "列治文山")
            :part-of (s2r2 / local-region
                :name (s2rn2 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2pn2 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 设-01
        :ARG0 (s3t / 台
            :mod (s3g / 该))
        :ARG1 (s3ch / 频道
            :quant 2
            :unit (s3un / 条)
            :ARG1-of (s3i / identity-91
                :ARG2 (s3and / and
                    :op1 (s3f1 / 台
                        :mod (s3zh / 主)
                        :ord (s3o1 / ordinal-entity :value 1)
                        :ARG1-of (s3p1 / 播放-01
                            :medium (s3bq / 标清)
                            :aspect performance))
                    :op2 (s3f2 / broadcast-program
                        :name (s3fn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                        :ARG1-of (s3p2 / 播放-01
                            :medium (s3gq / 高清)
                            :aspect performance)))))
        :aspect state)
    :op2 (s3j / 接收-01
        :ARG1 s3f1
        :place (s3qq / 全国)
        :medium (s3mm / and
            :op1 (s3tv1 / 电视
                :mod (s3yx / 有线))
            :op2 (s3tv2 / 电视
                :mod (s3kd / 宽带))
            :op3 (s3tv3 / 电视
                :mod (s3wx / 卫星)))
        :aspect performance)
    :op3 (s3b / 播放-01
        :ARG0 s3f2
        :place (s3xt / 系统
            :mod (s3kd2 / 电视
                :mod (s3kd3 / 宽带))
            :possessor (s3bell / company
                :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3ch2 / 初期
            :temporal-of (s3q / 启-01
                :ARG0 s3f2))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4c / 频道
            :quant 2
            :unit (s4un / 条)
            :possessor (s4cc / company
                :name (s4cn / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4x / 频道
            :mod (s4zh / 主)
            :possessor (s4xx / company
                :name (s4xn / name :op1 "新" :op2 "时代" :op3 "电视"))))
    :op2 (s4p / 播放-01
        :ARG0 s4c
        :medium (s4xs / 讯号
            :mod (s4ty / 同一))
        :place (s4qq / 全国)
        :mod (s4ge / 各自)
        :aspect habitual)
    :op3 (s4s / 设-01
        :ARG0 s4cc
        :ARG1 (s4and / and
            :op1 (s4v1 / 版
                :mod (s4jd / 加东))
            :op2 (s4v2 / 版
                :mod (s4jx / 加西)))
        :polarity -
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5t / 追溯-03
    :ARG1 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG2 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5v / city
            :name (s5vn / name :op1 "温哥华")))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6cr / 创办-01
        :ARG0 (s6l / individual-person
            :name (s6ln / name :op1 "刘天均"))
        :ARG1 (s6s / 台
            :mod (s6g / 该))
        :aspect performance)
    :op2 (s6fa / 发放-01
        :ARG0 (s6crtc / government-organization
            :name (s6cn / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
            :ARG1-of (s6id / identity-91
                :ARG2 (s6ca / organization
                    :name (s6can / name :op1 "CRTC"))))
        :ARG1 (s6lic / 牌照
            :mod (s6dz / 地区性)
            :mod (s6tv / 电视
                :mod (s6sf / 收费-01
                    :aspect state)))
        :ARG2 s6s
        :temporal (s6d / date-entity :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG0 s6s
        :ARG1 (s6pb / 播-01
            :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7b / 广播-01
            :ARG0 (s7w / company
                :name (s7wn / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7fw / 服务-01
        :ARG0 s7w
        :ARG1 (s7sq / 社群
            :mod (s7sn / 少数)
            :mod (s7zy / 族裔)
            :mod (s7sh2 / 省内))
        :medium (s7lg / 语言
            :ARG2-of (s7inc / include-91
                :ARG1 (s7and / and
                    :op1 (s7l1 / language :name (s7ln1 / name :op1 "粤语"))
                    :op2 (s7l2 / language :name (s7ln2 / name :op1 "国语"))
                    :op3 (s7l3 / language :name (s7ln3 / name :op1 "旁遮普语"))
                    :op4 (s7d / 等))))
        :aspect activity)
    :op3 (s7sh / 设-01
        :ARG0 s7w
        :ARG1 (s7zj / 总部)
        :ARG3 (s7rd / road
            :name (s7rdn / name :op1 "甘比街")
            :place (s7ct / city
                :name (s7ctn / name :op1 "温哥华" :op2 "市")))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :ARG1 (s8c / 台
            :mod (s8g / 该))
        :ARG2 (s8b / 播放-01
            :ARG0 s8c
            :ARG1 (s8ad / 广告)
            :aspect process)
        :polarity -
        :temporal (s8nt / 当年)
        :aspect performance)
    :op2 (s8l / 来自-01
        :ARG0 (s8in / 收入)
        :ARG1 (s8fee / 收费-01
            :ARG2 (s8dy / 定义户))
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8xz / 限制
            :mod (s8cc / 此))
        :temporal (s8d / date-entity :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / but-91
    :ARG1 (s9s / 申请-01
        :ARG0 (s9w / company
            :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9lic / 牌照
            :mod (s9q / 全国性)
            :mod (s9zw / 中文)
            :mod (s9el / 电视
                :mod (s9sf / 收费-01
                    :aspect state)))
        :ARG2 (s9crt / organization
            :name (s9crn / name :op1 "CRTC"))
        :temporal (s9d / date-entity :year 1983)
        :aspect performance)
    :ARG2 (s9b / 批-01
        :ARG0 (s9dg / 当局)
        :ARG1 (s9yk / 予-01
            :ARG0 s9dg
            :ARG1 s9lic
            :ARG2 (s9gs / company
                :name (s9gn / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9cb / 创办-01
                    :ARG0 (s9zj / individual-person
                        :name (s9zjn / name :op1 "章建国")
                        :ARG1-of (s9hr / have-rel-role-91
                            :ARG2 (s9zx / individual-person
                                :name (s9zxn / name :op1 "章小蕙"))
                            :ARG3 (s9f / 父)))
                    :place (s9dt / city
                        :name (s9dtn / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9jj / 简称-01
                    :ARG2 (s9jc / company
                        :name (s9jn / name :op1 "中文" :op2 "电视")))))
        :temporal (s9d2 / date-entity :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10a / and
        :op1 (s10j / 加入-02
            :ARG0 (s10dz / 当局)
            :ARG1 (s10tk / 条款)
            :ARG2 (s10lc / 牌照
                :possessor (s10zw / company
                    :name (s10zn / name :op1 "中文" :op2 "电视")))
            :aspect performance)
        :op2 (s10x / 限制-02
            :ARG0 s10dz
            :ARG1 (s10gt / 台
                :mod (s10gg / 该))
            :ARG2 (s10ls / 落地-01
                :ARG0 s10gt
                :place (s10p / province
                    :name (s10pn / name :op1 "卑诗省"))
                :polarity -
                :temporal (s10nei / 内
                    :op1 (s10tq / temporal-quantity
                        :quant 2
                        :unit (s10un / 年))))
            :aspect performance)
        :op3 (s10w / 维持-01
            :ARG0 (s10ws / company
                :name (s10wsn / name :op1 "世界" :op2 "电视"))
            :ARG1 (s10di / 地位
                :possessor s10ws
                :mod (s10uq / 唯一))
            :aspect activity))
    :ARG2 (s10c / 认为-01
        :ARG0 s10dz
        :ARG1 (s10ss / 支持-01
            :ARG0 (s10rg / local-region
                :name (s10rgn / name :op1 "温哥华" :op2 "地区"))
            :ARG1 (s10jj / 电视台
                :quant 2
                :unit (s10un2 / 间)
                :mod (s10zz / 中文)
                :mod (s10xg / 相互)
                :ARG1-of (s10jz / 竞争-01))
            :aspect state)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11d / 宣布-01
    :ARG0 (s11and / and
        :op1 (s11g / company
            :name (s11gn / name :op1 "新" :op2 "时代" :op3 "集团")
            :mod (s11qy / 旗下)
            :possessor (s11fy / individual-person
                :name (s11fyn / name :op1 "冯永发")
                :ARG1-of (s11sh / identity-91
                    :ARG2 (s11ms / 商人
                        :mod (s11hy / 华裔)
                        :place (s11cy / city
                            :name (s11cyn / name :op1 "温哥华"))))))
        :op2 (s11x / company
            :name (s11xn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
    :ARG1 (s11and2 / and
        :op1 (s11c / 斥资-01
            :ARG1 (s11g2 / 收购-01
                :ARG0 s11and
                :ARG1 (s11zc / 资产
                    :possessor (s11zz / company
                        :name (s11zzn / name :op1 "中文" :op2 "电视")))
                :aspect process)
            :ARG2 (s11mq / monetary-quantity :quant 9250000 :unit (s11yu / 加元))
            :aspect process)
        :op2 (s11g3 / 收购-01
            :ARG0 s11and
            :ARG1 (s11gtv / company
                :name (s11gtn / name :op1 "国泰" :op2 "电视"))
            :ARG2 (s11mq2 / monetary-quantity :quant 3800000 :unit (s11yu2 / 元))
            :temporal (s11tm / 同时)
            :aspect performance))
    :temporal (s11yr / date-entity :year 1992)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12b / and
    :op1 (s12p / 批-01
        :ARG0 (s12cr / organization
            :name (s12cn / name :op1 "CRTC"))
        :ARG1 (s12jy / 交易
            :quant 2
            :unit (s12un / 项))
        :temporal (s12dt / and
            :op1 (s12d1 / date-entity :year 1993 :month 10)
            :op2 (s12d2 / date-entity :year 1993 :month 12))
        :aspect performance)
    :op2 (s12c / 改组-01
        :ARG0 (s12tw / 台
            :quant 2)
        :mod (s12yi / 亦)
        :temporal (s12hd / 随后)
        :ARG1 (s12ct / contrast-91
            :ARG1 (s12g1 / 改组-01
                :ARG1 (s12lic1 / 牌照
                    :mod (s12y1 / 原)
                    :mod (s12dz / 地区性)
                    :mod (s12el / 电视)
                    :possessor (s12gc / company
                        :name (s12gcn / name :op1 "国泰" :op2 "电视")))
                :end-state (s12cy / company
                    :name (s12cyn2 / name :op1 "城市" :op2 "电视"))
                :aspect performance)
            :ARG2 (s12g2 / 改组-01
                :ARG1 (s12lic2 / 牌照
                    :mod (s12y2 / 原)
                    :mod (s12qg / 全国性)
                    :mod (s12el2 / 电视)
                    :possessor (s12zw / company
                        :name (s12zwn / name :op1 "中文" :op2 "电视")))
                :end-state (s12xs / company
                    :name (s12xsn / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect performance)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13and / and
        :op1 (s13lim / 限于-02
            :ARG0 (s13c / company
                :name (s13cn / name :op1 "城市" :op2 "电视"))
            :ARG1 (s13yi / 以内
                :op1 (s13pv / province
                    :name (s13pvn / name :op1 "卑诗省")))
            :ARG2 (s13gb / 广播-01
                :ARG0 s13c)
            :temporal (s13h / 后
                :op1 (s13g / 改组-01
                    :ARG1 s13c))
            :aspect state)
        :op2 (s13id / identity-91
            :ARG1 (s13yy / 语言
                :medium-of (s13fw / 服务-01
                    :ARG0 s13c
                    :mod (s13zy / 主要)))
            :ARG2 (s13lang / and
                :op1 (s13l1 / language :name (s13l1n / name :op1 "粤语"))
                :op2 (s13l2 / language :name (s13l2n / name :op1 "普通话")))
            :aspect state)
        :op3 (s13kz / 开始-01
            :ARG1 (s13bf / 播放-01
                :ARG0 s13c
                :ARG1 (s13js / 节目
                    :possessor (s13yd / company
                        :name (s13ydn / name :op1 "亚洲" :op2 "电视")))
                :aspect performance)
            :aspect performance))
    :ARG2 (s13zz / 制作-01
        :ARG0 s13c
        :ARG1 (s13jj / 节目
            :mod (s13bd / 本地)
            :mod (s13yx / 一些))
        :aspect habitual))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14ng / company
        :name (s14ngn / name :op1 "新" :op2 "时代" :op3 "集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14ng
        :ARG1 (s14zh / company
            :name (s14zhn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14lz / company
            :name (s14lzn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :aspect process)
    :temporal (s14yr / date-entity :year 1995)
    :purpose (s14f / 发展-05
        :ARG0 s14ng
        :ARG1 (s14nt / company
            :name (s14ntn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :manner (s14jz / 集中))
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15p / 计划-01
        :ARG0 (s15lz / company
            :name (s15lzn / name :op1 "罗渣士"))
        :ARG1 (s15zh / 转型-01
            :ARG0 (s15t / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15tv / 台
                :mod (s15tvd / 电视
                    :mod (s15yx / 有线)))
            :end-state (s15dm / 频道
                :mod (s15dm2 / 地面)
                :mod (s15gb / 广播))
            :aspect performance)
        :temporal (s15dd / 当时)
        :aspect endeavor)
    :op2 (s15j / 加入-02
        :ARG0 s15lz
        :ARG1 (s15jm / 节目
            :mod (s15ly / 语言
                :quant 11
                :unit (s15un / 种))
            :mod (s15dv / 电视))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16r / have-reason-91
    :ARG1 (s16k / 告吹-00
        :ARG0 (s16j / 计划)
        :aspect performance)
    :ARG2 (s16a / and
        :op1 (s16g / 改变-01
            :ARG0 (s16x / company
                :name (s16xn / name :op1 "新" :op2 "时代"))
            :ARG1 (s16cz / 初衷)
            :temporal (s16lh / 后来)
            :aspect performance)
        :op2 (s16b / 表示-01
            :ARG0 s16x
            :ARG1 (s16wy / 无意-01
                :ARG0 s16x
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16x
                    :ARG1 (s16pl / 牌照
                        :possessor (s16cc / company
                            :name (s16ccn / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16hz / 听证会
                :mod (s16cr / organization
                    :name (s16crn / name :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17r / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17h / 改革-01
            :ARG1 (s17cy / company
                :name (s17cyn / name :op1 "城市" :op2 "电视"))
            :mod (s17zd / 再度)
            :aspect performance)
        :op2 (s17z / 转型-01
            :ARG0 s17cy
            :end-state (s17pd / 频道
                :quant 1
                :unit (s17un / 个)
                :mod (s17qz / 全)
                :mod (s17pt / 普通话))
            :temporal (s17dt / date-entity :year 1998 :month 6 :day 1)
            :aspect performance)
        :op3 (s17x / 转移-01
            :ARG1 (s17dx / 对象)
            :ARG2 (s17hm / 移民
                :mod (s17xg / 香港)
                :ARG0-of (s17jg / 讲-01
                    :ARG1 (s17gy / language
                        :name (s17gyn / name :op1 "粤语"))
                    :aspect state))
            :ARG3 (s17and / and
                :op1 (s17mb / 移民
                    :mod (s17zg / 中国)
                    :ARG0-of (s17jp / 讲-01
                        :ARG1 (s17pt2 / language
                            :name (s17ptn / name :op1 "普通话"))
                        :aspect state))
                :op2 (s17tw / 移民
                    :mod (s17tw2 / country-region
                        :name (s17twn / name :op1 "台湾"))))
            :aspect performance)
        :op4 (s17gk / 改为-01
            :ARG0 s17cy
            :ARG2 (s17bf / 播放-01
                :ARG0 s17cy
                :ARG1 (s17jm / 节目
                    :ARG1-of (s17zz / 制作-01
                        :ARG0 (s17dl / and
                            :op1 (s17td / 电视台
                                :place (s17tc / country-region
                                    :name (s17tcn / name :op1 "中国" :op2 "大陆")))
                            :op2 (s17tt / 电视台
                                :place (s17tt2 / country-region
                                    :name (s17ttn / name :op1 "台湾"))))))
                :aspect performance)
            :aspect performance))
    :ARG2 (s17zc / 增加-01
        :ARG1 (s17mz / 移民
            :ARG0-of (s17ly / 来自-01
                :ARG1 (s17ct / and
                    :op1 (s17cn / country :name (s17cnn / name :op1 "中国"))
                    :op2 (s17tw3 / country-region :name (s17tw3n / name :op1 "台湾"))))
            :ARG0-of (s17cb / 操-01
                :ARG1 (s17pu / language
                    :name (s17pun / name :op1 "普通话"))))
        :mod (s17lz / 逐渐)
        :aspect activity))

# ::snt 18
# sentence level graph:
(s18a / contrast-91
    :ARG1 (s18d / 顶替-01
        :ARG1 (s18sx / company
            :name (s18sxn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18sc / 市场
            :mod (s18dn / 电视)
            :possessor (s18ym / 移民
                :mod (s18hx / 香港)
                :ARG0-of (s18jy / 讲-01
                    :ARG1 (s18gu / language
                        :name (s18gun / name :op1 "粤语"))
                    :aspect state)))
        :aspect performance)
    :ARG2 (s18o / 掉-01
        :ARG1 (s18jm / 节目
            :quant (s18bu / 部分
                :mod (s18xs / 小))
            :possessor (s18yd / company
                :name (s18ydn / name :op1 "亚洲" :op2 "电视")))
        :goal s18sx
        :mod (s18yi / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 申请-01
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19ln / 牌照
            :possessor s19c)
        :source (s19sr / 电视
            :mod (s19dz / 地区性)
            :mod (s19sf / 收费-01
                :aspect state))
        :ARG2 (s19dy / 电视
            :mod (s19qg / 全国性)
            :mod (s19sf2 / 收费-01
                :aspect state))
        :aspect process)
    :ARG2 (s19crt / organization
        :name (s19crn / name :op1 "CRTC"))
    :temporal (s19d / date-entity :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / and
    :op1 (s20p / 批-01
        :ARG1 (s20a / 申请)
        :temporal (s20dd / date-entity :year 2001 :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG1 (s20pb / 播放-01
            :ARG0 (s20c / company
                :name (s20cn / name :op1 "城市" :op2 "电视"))
            :place (s20qq / 全国)
            :mod (s20yi / 亦)
            :aspect performance)
        :temporal (s20ds / date-entity :year 2001 :season (s20sw / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21q / 迁至-01
        :ARG0 (s21and / and
            :op1 (s21hq / 总部
                :mod (s21jx / 加西)
                :mod (s21wh / 温哥华)
                :possessor (s21tv / 台
                    :mod (s21gx / 该)))
            :op2 (s21xw / company
                :name (s21xwn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG1 s21hq
        :ARG2 (s21bl / building
            :name (s21bn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG1-of (s21sb / 属-02
                :ARG2 (s21xs / company
                    :name (s21xsn / name :op1 "新" :op2 "时代" :op3 "集团"))
                :aspect state))
        :source (s21old / 旧址
            :place (s21road / road
                :name (s21rdn / name :op1 "百老汇" :op2 "西街")
                :place (s21cy / city
                    :name (s21cyn / name :op1 "温哥华" :op2 "市"))))
        :temporal (s21dt / date-entity :year 2006 :month 2)
        :aspect performance)
    :op2 (s21c / 采用-01
        :ARG0 s21hq
        :ARG1 (s21yt / 用具
            :mod (s21mz / 摄影)
            :mod (s21sd / 数码制式))
        :mod (s21qm2 / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22s / 申请-01
    :ARG0 (s22c / company
        :name (s22cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22cr / 创办-01
        :ARG0 s22c
        :ARG1 (s22ch / 频道
            :quant 1
            :unit (s22un / 条)
            :mod (s22m / 另)
            :mod (s22q / 全国性)
            :mod (s22sf / 收费-01
                :aspect state)
            :ARG0-of (s22pb / 播放-01
                :ARG1 (s22jm / 节目
                    :medium (s22pt / language
                        :name (s22pn / name :op1 "普通话")))
                :mod (s22zy / 主要)
                :aspect process))
        :aspect process)
    :ARG2 (s22crt / organization
        :name (s22crn / name :op1 "CRTC"))
    :mod (s22tv / broadcast-program
        :name (s22tvn / name :op1 "Talentvision" :op2 "II"))
    :temporal (s22d / date-entity :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23a / 申请)
        :temporal (s23d / date-entity :year 2009)
        :mod (s23z / 曾)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :ARG0 (s23tk / 台
            :mod (s23ge / 该))
        :polarity -
        :mod (s23yz / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24s / 申请-01
        :ARG0 (s24x / company
            :name (s24xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24cr / 创办-01
            :ARG0 s24x
            :ARG1 (s24tv / broadcast-program
                :name (s24tvn / name :op1 "Talentvision" :op2 "II")))
        :mod (s24zc / 重新)
        :mod (s24sui / 遂)
        :temporal (s24d / date-entity :year 2012 :month 6)
        :aspect process)
    :op2 (s24b / 批-01
        :ARG1 s24s
        :mod (s24zz / 再次)
        :temporal (s24d2 / date-entity :year 2013 :month 2)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG0 s24x
        :ARG1 (s24tv2 / broadcast-program
            :name (s24tvn2 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))
        :temporal (s24d3 / date-entity :year 2013 :month 5 :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25p / 播放-01
    :ARG0 (s25c / 频道
        :mod (s25zh / 主)
        :possessor (s25cc / company
            :name (s25cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s25tv / 电视剧
        :quant 3
        :unit (s25un / 套)
        :ARG1-of (s25g / 购自-01
            :ARG2 (s25and / and
                :op1 (s25pc / country-region
                    :name (s25pcn / name :op1 "中国" :op2 "大陆"))
                :op2 (s25tw / country-region
                    :name (s25twn / name :op1 "台湾")))
            :mod (s25zy / 主要)
            :aspect performance))
    :mod (s25zd / 重点)
    :frequency (s25mt / 每天)
    :temporal (s25xs / 现时)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26e / 电视剧
        :mod (s26g / 该)
        :quant 3
        :unit (s26un / 文件))
    :mod (s26yi / 亦)
    :frequency (rate-entity-91
        :ARG1 2
        :ARG2 (s26d / 天))
    :purpose (s26pp / and
        :op1 (s26c / 配合-01
            :ARG0 (s26t / 台
                :mod (s26g2 / 该))
            :ARG1 (s26y / 覆盖-01
                :ARG0 s26t
                :ARG1 (s26dx / 两岸
                    :mod (s26dd / 东西))
                :medium (s26xs / 讯号
                    :mod (s26dn / 单一))))
        :op2 (s26m / 迎合-01
            :ARG0 s26e
            :ARG1 (s26gg / 观众
                :mod (s26bd / 不同)
                :mod (s26sz / 时区))))
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27z / 自制-01
        :ARG0 (s27c / company
            :name (s27cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s27jm / 节目
            :mod (s27dz / 电视))
        :purpose (s27m / 满足-01
            :ARG2 (s27tk / 条款
                :ARG1-of (s27dd / 定-01
                    :ARG0 (s27crt / organization
                        :name (s27crn / name :op1 "CRTC")))
                :mod (s27zl / 制作-01
                    :place (s27bd / 本地)))
            :aspect process)
        :mod (s27y / 亦)
        :aspect performance)
    :ARG2 (s27g / 购入-01
        :ARG1 (s27jm2 / 节目
            :mod (s27dz2 / 电视))
        :source (s27hw / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28sh / show
            :name (s28sn / name :op1 "晚间" :op2 "新闻")
            :mod (s28xw / 新闻)
            :ARG1-of (s28zz / 自制-01
                :ARG0 (s28cc / company
                    :name (s28ccn / name :op1 "城市" :op2 "电视"))))
        :temporal (s28rt / rate-entity-91
            :ARG2 (s28dt / date-entity
                :time (s28tm / h19m30)))
        :aspect habitual)
    :op2 (s28ma / identity-91
        :ARG1 (s28len / 长度
            :duration-of (s28pg / 节目
                :mod (s28wd / 工作日)))
        :ARG2 (s28tq / temporal-quantity
            :quant 1
            :unit (s28u / 小时))
        :temporal (s28wd2 / 工作日)
        :aspect state)
    :op3 (s28we / identity-91
        :ARG1 (s28len2 / 长度
            :duration-of (s28pg2 / 节目
                :mod (s28wk / 周末)))
        :ARG2 (s28tq2 / temporal-quantity
            :quant 0.5
            :unit (s28u2 / 小时))
        :aspect state)
    :op4 (s28hy / 回放-00
        :ARG1 s28sh
        :temporal (s28dd / and
            :op1 (s28d4 / date-entity :time (s28tm2 / h23m30))
            :op2 (s28d5 / date-entity
                :weekday (s28wk1 / 星期六)
                :time (s28tm3 / h23m40))
            :op3 (s28d6 / date-entity
                :weekday (s28wk2 / 星期日)
                :time (s28tm4 / h23m50)))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29z / 制作-01
        :ARG1 (s29jm / 节目)
        :place (s29zb / 直播室
            :place (s29bd / building
                :name (s29bn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29and / and
            :op1 (s29q / individual-person
                :name (s29qn / name :op1 "邱荣"))
            :op2 (s29ye / individual-person
                :name (s29yn / name :op1 "叶一滔"))
            :op3 (s29sz / individual-person
                :name (s29szn / name :op1 "成松子")))
        :ARG1 (s29zb2 / 主播)
        :manner (s29lt / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30y / 引入-01
        :ARG0 (s30c / company
            :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30and / and
            :op1 (s30nw / 节目
                :mod (s30xw / 新闻)
                :possessor (s30zh / company
                    :name (s30zhn / name :op1 "中央" :op2 "电视台")
                    :place (s30cy / country
                        :name (s30cyn / name :op1 "中国"))))
            :op2 (s30tb / 节目
                :mod (s30xw2 / 新闻)
                :possessor (s30tbv / company
                    :name (s30tbn / name :op1 "TVBS"))))
        :instrument (s30jt / 技术
            :mod (s30wx2 / 卫星))
        :aspect performance)
    :op2 (s30bc / 播出-01
        :ARG0 s30c
        :ARG1 s30and
        :temporal (s30sj / 时间
            :mod (s30xl / 下列))
        :aspect performance)
    :op3 (s30b2 / 包括-01
        :ARG0 (s30t / 节目
            :mod (s30qt / 其它)
            :mod (s30zl2 / 种类)
            :ARG1-of (s30zy / 自制-01
                :ARG0 s30c))
        :ARG1 (s30and2 / and
            :op1 (s30p1 / show
                :name (s30pn1 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
            :op2 (s30p2 / show
                :name (s30pn2 / name :op1 "城市" :op2 "大" :op3 "视界"))
            :op3 (s30p3 / show
                :name (s30pn3 / name :op1 "专家" :op2 "来" :op3 "开讲"))
            :op4 (s30p4 / show
                :name (s30pn4 / name :op1 "枫华" :op2 "博览"))
            :op5 (s30p5 / show
                :name (s30pn5 / name :op1 "都市" :op2 "有约"))
            :op6 (s30p6 / show
                :name (s30pn6 / name :op1 "新" :op2 "枫采"))
            :op7 (s30p7 / show
                :name (s30pn7 / name :op1 "家国" :op2 "纵横"))
            :op8 (s30p8 / show
                :name (s30pn8 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31j / 介乎-01
        :ARG0 (s31sh / 时段
            :mod (s31yh / 节目)
            :medium (s31hl / language
                :name (s31hn / name :op1 "韩语"))
            :possessor (s31cc / company
                :name (s31cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31and / and
            :op1 (s31t1 / date-entity :time (s31h1 / h10m0))
            :op2 (s31t2 / date-entity :time (s31h2 / h12m0)))
        :aspect state)
    :op2 (s31p / 播放-01
        :ARG1 (s31vs / 时段
            :mod (s31vn / 节目)
            :medium (s31vl / language
                :name (s31vn2 / name :op1 "越南语")))
        :temporal (s31j2 / 介乎-01
            :ARG0 s31vs
            :ARG1 (s31and2 / and
                :op1 (s31t3 / date-entity :time (s31h3 / h1m30))
                :op2 (s31t4 / date-entity :time (s31h4 / h4m0)))
            :aspect state)
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((present-reference :overlap s1i)
        (s1i :overlap s1b)
        (s1i :overlap s1sh)
        (present-reference :overlap s2i)
        (s2i :overlap s2h)
        (s2h :overlap s2h2)
        (present-reference :overlap s3s)
        (s3s :overlap s3j)
        (s3b :before s3s)
        (present-reference :overlap s4d)
        (s4d :overlap s4p)
        (present-reference :overlap s5t)
        (document-creation-time :before s6cr)
        (s6d :overlap s6fa)
        (s6fa :overlap s6q)
        (present-reference :overlap s7l)
        (s7l :overlap s7fw)
        (document-creation-time :before s8q)
        (s8y :before s8q)
        (document-creation-time :before s9s)
        (s9d :overlap s9s)
        (s9d2 :overlap s9b)
        (document-creation-time :before s10c)
        (s10c :before s10j)
        (document-creation-time :before s11d)
        (document-creation-time :before s12p)
        (present-reference :overlap s13lim)
        (document-creation-time :before s14p)
        (document-creation-time :before s15p)
        (document-creation-time :before s16g)
        (document-creation-time :before s17z)
        (document-creation-time :before s18o)
        (document-creation-time :before s19a)
        (document-creation-time :before s20p)
        (document-creation-time :before s21q)
        (document-creation-time :before s22s)
        (document-creation-time :before s23p)
        (document-creation-time :before s24s)
        (present-reference :overlap s25p)
        (present-reference :overlap s26p)
        (present-reference :overlap s27z)
        (present-reference :overlap s28p)
        (present-reference :overlap s29z)
        (present-reference :overlap s30y)
        (present-reference :overlap s31j))
    :modal ((root :modal author)
        (author :full-affirmative s1i)
        (author :full-affirmative s1b)
        (author :full-affirmative s1sh)
        (author :full-affirmative s2i)
        (author :full-affirmative s2h)
        (author :full-affirmative s2h2)
        (author :full-affirmative s3s)
        (author :neutral-affirmative s3j)
        (author :full-affirmative s3b)
        (author :full-affirmative s4d)
        (author :full-affirmative s4p)
        (author :full-negative s4s)
        (author :neutral-affirmative s5t)
        (author :full-affirmative s6cr)
        (author :full-affirmative s6fa)
        (author :full-affirmative s6q)
        (author :full-affirmative s7l)
        (author :full-affirmative s7fw)
        (author :full-affirmative s7sh)
        (author :full-negative s8y)
        (author :full-affirmative s8l)
        (author :full-affirmative s8q)
        (author :full-affirmative s9s)
        (author :full-affirmative s9b)
        (author :full-affirmative s10c)
        (author :full-affirmative s10j)
        (author :full-affirmative s10x)
        (author :full-negative s10ls)
        (author :partial-negative s10ss)
        (author :full-affirmative s10w)
        (author :full-affirmative s11d)
        (author :full-affirmative s11c)
        (author :full-affirmative s11g2)
        (author :full-affirmative s11g3)
        (author :full-affirmative s12p)
        (author :full-affirmative s12c)
        (author :full-affirmative s13lim)
        (author :full-affirmative s13id)
        (author :full-affirmative s13kz)
        (author :full-affirmative s14p)
        (author :full-affirmative s14s)
        (author :full-affirmative s15p)
        (author :full-affirmative s15zh)
        (author :full-affirmative s15j)
        (author :full-affirmative s16k)
        (author :full-affirmative s16g)
        (author :full-affirmative s16b)
        (author :full-affirmative s16wy)
        (author :full-affirmative s16f)
        (author :full-affirmative s17h)
        (author :full-affirmative s17z)
        (author :full-affirmative s17x)
        (author :full-affirmative s17gk)
        (author :full-affirmative s17zc)
        (author :full-affirmative s18d)
        (author :full-affirmative s18o)
        (author :full-affirmative s19a)
        (author :full-affirmative s19g)
        (author :full-affirmative s20p)
        (author :full-affirmative s20k)
        (author :full-affirmative s20pb)
        (author :full-affirmative s21q)
        (author :full-affirmative s21c)
        (author :full-affirmative s22s)
        (author :full-affirmative s22cr)
        (author :full-affirmative s22pb)
        (author :full-affirmative s23p)
        (author :full-negative s23q)
        (author :full-affirmative s24s)
        (author :full-affirmative s24b)
        (author :full-affirmative s24q)
        (author :full-affirmative s25p)
        (author :full-affirmative s25g)
        (author :full-affirmative s26p)
        (author :full-affirmative s26c)
        (author :full-affirmative s26y)
        (author :full-affirmative s26m)
        (author :full-affirmative s27s)
        (author :full-affirmative s27z)
        (author :full-affirmative s27g)
        (author :full-affirmative s27m)
        (author :full-affirmative s28p)
        (author :full-affirmative s28we)
        (author :full-affirmative s28ma)
        (author :full-affirmative s28hy)
        (author :full-affirmative s29z)
        (author :full-affirmative s29d)
        (author :full-affirmative s30y)
        (author :full-affirmative s30bc)
        (author :full-affirmative s30b2)
        (author :full-affirmative s31j)
        (author :full-affirmative s31p)
        (author :full-affirmative s31j2))
    :coref ((s1c :same-entity s2t)
        (s2t :same-entity s3t)
        (s3t :same-entity s4cc)
        (s4cc :same-entity s5c)
        (s5c :same-entity s6s)
        (s6s :same-entity s8c)
        (s8c :same-entity s10gt)
        (s10gt :same-entity s13c)
        (s13c :same-entity s14zh)
        (s14zh :same-entity s15t)
        (s15t :same-entity s16cc)
        (s16cc :same-entity s17cy)
        (s17cy :same-entity s19c)
        (s19c :same-entity s20c)
        (s20c :same-entity s21tv)
        (s21tv :same-entity s22c)
        (s22c :same-entity s23tk)
        (s23tk :same-entity s25cc)
        (s25cc :same-entity s26t)
        (s26t :same-entity s27c)
        (s27c :same-entity s28cc)
        (s28cc :same-entity s30c)
        (s30c :same-entity s31cc)
        (s5w :same-entity s7w)
        (s7w :same-entity s9w)
        (s9w :same-entity s10ws)
        (s6crtc :same-entity s9crt)
        (s9crt :same-entity s12cr)
        (s12cr :same-entity s19crt)
        (s19crt :same-entity s22crt)
        (s11g :same-entity s14ng)
        (s14ng :same-entity s16x)
        (s19a :same-event s20a)
        (s20a :same-event s22s)
        (s22s :same-event s23a)
        (s23a :same-event s24s))
)

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i2 / identity-91
        :ARG1 (s1c / company
            :name (s1n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s1x / 电视台
            :mod (s1x2 / 收费-01
                :aspect state)
            :quant 1
            :unit (s1x3 / 间)
            :place (s1c2 / country
                :name (s1n2 / name
                    :op1 "加拿大")))
        :aspect state)
    :op2 (s1x4 / 广播-01
        :ARG0 s1c
        :medium (s1l / language
            :name (s1n3 / name
                :op1 "普通话"))
        :temporal (s1x10 / 时段
            :mod (s1x11 / 大部分))
        :aspect habitual)
    :op3 (s1x5 / 设-01
        :ARG1 (s1a2 / and
            :op1 (s1x6 / 时段
                :mod (s1x7 / 节目)
                :medium (s1l2 / language
                    :name (s1n4 / name
                        :op1 "韩语")))
            :op2 (s1x8 / 时段
                :mod (s1x9 / 节目)
                :medium (s1l3 / language
                    :name (s1n5 / name
                        :op1 "越南语"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i2 / identity-91
        :ARG1 (s2x / 股东
            :ARG2-of (s2h2 / have-org-role-91
                :ARG1 (s2x3 / 台
                    :mod (s2x4 / 该)))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2x2 / 大)
                :ARG3 (s2x9 / 最)))
        :ARG2 (s2c / company
            :name (s2n / name
                :op1 "新"
                :op2 "时代"
                :op3 "传媒"
                :op4 "集团")
            :ARG1-of (s2i3 / identity-91
                :ARG2 (s2x10 / 公司
                    :mod (s2x11 / 子)
                    :part (s2c5 / company
                        :name (s2n9 / name
                            :op1 "新"
                            :op2 "时代"
                            :op3 "集团")))))
        :aspect state)
    :op2 (s2x5 / 设-01
        :ARG1 (s2x6 / 总部)
        :ARG3 (s2c3 / city
            :name (s2n3 / name
                :op1 "列治文")
            :part-of (s2l / local-region
                :name (s2n4 / name
                    :op1 "大"
                    :op2 "温哥华"
                    :op3 "地区")
                :part-of (s2p / province
                    :name (s2n7 / name
                        :op1 "卑诗省"))))
        :aspect performance)
    :op3 (s2x7 / 设-01
        :ARG1 (s2x8 / 分部)
        :ARG3 (s2c4 / city
            :name (s2n5 / name
                :op1 "列治文山")
            :part-of (s2l2 / local-region
                :name (s2n6 / name
                    :op1 "大"
                    :op2 "多伦多"
                    :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2n8 / name
                        :op1 "安大略省"))))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 设有-01
        :ARG0 (s3x3 / 台
            :mod (s3x4 / 该))
        :ARG1 (s3x5 / 频道
            :quant 2
            :unit (s3x6 / 条)
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3a2 / and
                    :op1 (s3x12 / 频道
                        :mod (s3x13 / 主)
                        :ARG1-of (s3i5 / identity-91
                            :ARG2 (s3x11 / 台
                                :ord (s3o2 / ordinal-entity
                                    :value 1)))
                        :ARG0-of (s3x9 / 播放-01
                            :manner (s3x10 / 标清)
                            :aspect habitual))
                    :op2 (s3b2 / broadcast-program
                        :name (s3n / name
                            :op1 "城市"
                            :op2 "2"
                            :op3 "高清"
                            :op4 "台")
                        :ARG0-of (s3x7 / 播放-01
                            :aspect habitual
                            :manner (s3x8 / 高清))))
                :aspect state))
        :temporal (s3x2 / 现时)
        :aspect state)
    :op2 (s3x14 / 接收-01
        :ARG1 s3x12
        :place (s3x15 / 全国)
        :medium (s3o / or
            :op1 (s3x16 / 电视
                :mod (s3x17 / 有线))
            :op2 (s3x18 / 电视
                :mod (s3x19 / 宽带))
            :op3 (s3x20 / 电视
                :mod (s3x21 / 卫星)))
        :aspect habitual)
    :op3 (s3x22 / 播放-01
        :ARG1 s3b2
        :temporal (s3x23 / 初期
            :op1 (s3x24 / 启-01
                :ARG1 (s3x29 / 播-01
                    :aspect habitual)
                :aspect performance))
        :medium (s3x25 / 系统
            :mod (s3x26 / 电视
                :mod (s3x27 / 宽带))
            :possessor (s3x28 / 公司
                :name (s3n2 / name
                    :op1 "贝尔")))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 不同-01
        :ARG0 (s4a2 / and
            :op1 (s4x5 / 频道
                :part (s4c / company
                    :name (s4n / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "电视"))
                :mod (s4x6 / 主)
                :ARG1-of (s4i3 / identity-91
                    :ARG2 (s4x4 / 姊妹台
                        :possessor s4c2)))
            :op2 (s4x7 / 频道
                :quant 2
                :unit (s4x8 / 条)
                :part-of (s4c2 / company
                    :name (s4n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :aspect state)
    :op2 (s4x2 / 播放-01
        :ARG0 s4x7
        :place (s4x9 / 全国)
        :medium (s4x10 / 讯号
            :mod (s4x11 / 同一))
        :aspect habitual)
    :op3 (s4x3 / 设-01
        :ARG0 s4x7
        :ARG1 (s4a3 / and
            :op1 (s4x12 / 版
                :mod (s4c3 / country-region
                    :name (s4n3 / name
                        :op1 "加东")))
            :op2 (s4x13 / 版
                :mod (s4c4 / country-region
                    :name (s4n4 / name
                        :op1 "加西"))))
        :aspect state
        :polarity -))

# ::snt 5
# sentence level graph:
(s5x / 追溯-02
    :ARG0 (s5x2 / 历史
        :mod (s5c / company
            :name (s5n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s5c2 / company
        :name (s5n3 / name
            :op1 "世界"
            :op2 "电视")
        :mod (s5c3 / city
            :name (s5n2 / name
                :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 创办-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "刘天均"))
        :ARG1 (s6x2 / 台
            :mod (s6x3 / 该))
        :aspect performance)
    :op2 (s6x4 / 获-01
        :ARG0 s6x2
        :ARG1 (s6x5 / 牌照
            :mod (s6x6 / 电视
                :mod (s6x7 / 收费))
            :mod (s6x8 / 地区性)
            :ARG1-of (s6x9 / 发放-01
                :ARG0 (s6g / government-organization
                    :name (s6n2 / name
                        :op1 "加拿大"
                        :op2 "视讯"
                        :op3 "委员会")
                    :ARG1-of (s6i3 / identity-91
                        :ARG2 (s6o2 / organization
                            :name (s6n3 / name
                                :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6d / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6x10 / 启-02
        :ARG0 s6x2
        :ARG1 (s6x11 / 播-01
            :aspect habitual)
        :temporal s6d
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 限于-01
        :ARG0 (s7x4 / 广播-01
            :ARG0 (s7c / company
                :name (s7n / name
                    :op1 "世界"
                    :op2 "电视"))
            :aspect habitual)
        :ARG1 (s7p / province
            :name (s7n2 / name
                :op1 "卑诗省"))
        :aspect state)
    :op2 (s7x2 / 服务-01
        :ARG0 s7c
        :ARG1 (s7x5 / 社群
            :part (s7x6 / 族裔
                :mod (s7x7 / 少数))
            :place (s7x8 / 省内))
        :medium (s7x9 / 语言
            :ARG2-of (s7i2 / include-91
                :ARG1 (s7a2 / and
                    :op1 (s7l / language
                        :name (s7n3 / name
                            :op1 "粤语"))
                    :op2 (s7l2 / language
                        :name (s7n4 / name
                            :op1 "国语"))
                    :op3 (s7l3 / language
                        :name (s7n5 / name
                            :op1 "旁遮普语"))
                    :op4 (s7x10 / 等))))
        :aspect habitual)
    :op3 (s7x3 / 设-01
        :ARG1 (s7x11 / 总部)
        :ARG3 (s7r / road
            :name (s7n6 / name
                :op1 "甘比街")
            :place (s7c2 / city
                :name (s7n7 / name
                    :op1 "温哥华"
                    :op2 "市")))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 允许-01
        :ARG1 (s8x2 / 台
            :mod (s8x3 / 该))
        :ARG2 (s8x4 / 播放-01
            :ARG0 s8x2
            :ARG1 (s8x5 / 广告)
            :aspect process)
        :polarity -
        :temporal (s8x6 / 当年)
        :aspect state)
    :op2 (s8x7 / 来自-01
        :ARG0 (s8x8 / 收入)
        :ARG1 (s8x9 / 收费-01
            :ARG3 (s8x10 / 定义户))
        :aspect state)
    :op3 (s8x11 / 取消-01
        :ARG1 (s8x12 / 限制
            :mod (s8x13 / 此))
        :temporal (s8d / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 申请-01
        :ARG0 (s9c / company
            :name (s9n / name
                :op1 "世界"
                :op2 "电视"))
        :ARG1 (s9x2 / 牌照
            :mod (s9x3 / 电视
                :medium (s9l2 / language
                    :name (s9n2 / name
                        :op1 "中文"))
                :ARG0-of (s9x16 / 收费-01))
            :mod (s9x8 / 全国性))
        :ARG2 (s9g / government-organization
            :name (s9n3 / name
                :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9x6 / 批-01
        :ARG0 (s9x7 / 当局)
        :ARG1 (s9x4 / 予-01
            :ARG0 s9x7
            :ARG1 (s9x5 / 牌照
                :mod (s9x9 / 此))
            :ARG2 (s9c2 / company
                :name (s9n4 / name
                    :op1 "加拿大"
                    :op2 "中文"
                    :op3 "电视"
                    :op4 "有限"
                    :op5 "公司")
                :ARG1-of (s9x10 / 创办-01
                    :ARG0 (s9i2 / individual-person
                        :name (s9n6 / name
                            :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-91
                            :ARG2 (s9i3 / individual-person
                                :name (s9n7 / name
                                    :op1 "章小蕙"))
                            :ARG3 (s9x11 / 父)))
                    :place (s9p / province
                        :name (s9n5 / name
                            :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9x13 / 简称-01
                    :ARG2 (s9n8 / name
                        :op1 (s9x14 / 中文)
                        :op2 (s9x15 / 电视))
                    :aspect state))
            :temporal (s9d2 / date-entity
                :year (s9x12 / 1984))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10a2 / and
        :op1 (s10x13 / 加入-02
            :ARG0 s10x12
            :ARG1 (s10x14 / 条款)
            :ARG2 (s10x15 / 牌照
                :mod (s10x16 / 电视
                    :medium (s10l4 / language
                        :name (s10n5 / name
                            :op1 "中文"))))
            :aspect performance)
        :op2 (s10x18 / 限制-02
            :ARG0 s10x12
            :ARG1 s10c
            :ARG2 (s10x20 / 落地-01
                :ARG0 s10c
                :place (s10p / province
                    :name (s10n6 / name
                        :op1 "卑诗省"))
                :aspect performance
                :range (s10x24 / 内
                    :op1 (s10t / temporal-quantity
                        :quant 2
                        :unit (s10x25 / 年))))
            :aspect state)
        :ARG2-of (s10h2 / have-reason-91
            :ARG1 (s10x7 / 维持-01
                :ARG1 (s10c2 / company
                    :name (s10n7 / name
                        :op1 "世界"
                        :op2 "电视"))
                :ARG2 (s10x10 / 地位
                    :mod (s10x11 / 电视台
                        :medium (s10l3 / language
                            :name (s10n4 / name
                                :op1 "中文"))
                        :mod (s10x17 / 唯一)
                        :place (s10x21 / 省内))
                    :possessor s10c)
                :aspect activity)))
    :ARG2 (s10a / and
        :op1 (s10x8 / 见-01
            :ARG0 (s10x12 / 当局)
            :ARG1 (s10x9 / 处于-01
                :ARG0 (s10c / company
                    :name (s10n3 / name
                        :op1 "加拿大"
                        :op2 "中文"
                        :op3 "电视"
                        :op4 "广播"))
                :ARG1 (s10x22 / 阶段
                    :temporal-of (s10x23 / 起步-01
                        :ARG0 s10c
                        :aspect state))
                :aspect state)
            :aspect state)
        :op2 (s10x / 认为-01
            :ARG0 s10x12
            :ARG1 (s10x2 / 支持-01
                :ARG0 (s10l / local-region
                    :name (s10n2 / name
                        :op1 "温哥华"
                        :op2 "地区"))
                :ARG1 (s10x3 / 电视台
                    :ARG0-of (s10x4 / 竞争-01
                        :mod (s10x5 / 相互)
                        :aspect endeavor)
                    :unit (s10x6 / 间)
                    :quant 2
                    :medium (s10l2 / language
                        :name (s10n / name
                            :op1 "中文")))
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11a2 / and
        :op1 (s11c / company
            :name (s11n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "集团")
            :mod (s11x2 / 旗下)
            :possessor (s11i2 / individual-person
                :name (s11n2 / name
                    :op1 "冯永发")
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11x3 / 商人
                        :mod (s11x4 / 华裔)
                        :place (s11c2 / city
                            :name (s11n / name
                                :op1 "温哥华"))))))
        :op2 (s11c5 / company
            :name (s11n6 / name
                :op1 "电视"
                :op2 "广播"
                :op3 "国际"
                :op4 "有限"
                :op5 "公司")))
    :ARG1 (s11a / and
        :op1 (s11x5 / 斥资-01
            :ARG1 (s11x7 / 收购-01
                :ARG1 (s11x8 / 资产
                    :possessor (s11c3 / company
                        :name (s11n4 / name
                            :op1 "中文"
                            :op2 "电视")))
                :aspect process)
            :ARG2 (s11m / monetary-quantity
                :unit (s11x6 / 加元)
                :quant 9250000)
            :aspect performance)
        :op2 (s11x9 / 收购-01
            :ARG1 (s11c4 / company
                :name (s11n5 / name
                    :op1 "国泰"
                    :op2 "电视"))
            :aspect performance
            :temporal (s11x10 / 同时)
            :instrument (s11m2 / monetary-quantity
                :quant 3800000)))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x5 / 批准-01
        :ARG0 (s12g / government-organization
            :name (s12n / name
                :op1 "CRTC"))
        :ARG1 (s12x2 / 交易
            :unit (s12x3 / 项)
            :quant 2)
        :mod (s12x4 / 分别)
        :temporal (s12a2 / and
            :op1 (s12d2 / date-entity
                :month 10
                :year 1993)
            :op2 (s12d / date-entity
                :month 12
                :year 1993))
        :aspect performance)
    :op2 (s12x6 / 改组-01
        :ARG0 (s12x9 / 台
            :quant 2)
        :temporal (s12x7 / 随后)
        :mod (s12x8 / 亦)
        :aspect performance)
    :op3 (s12x10 / 改组-01
        :ARG1 (s12x11 / 牌照
            :mod (s12x12 / 电视)
            :mod (s12x13 / 地区性)
            :ARG0-of (s12x14 / 属-02
                :ARG1 (s12c / company
                    :name (s12n2 / name
                        :op1 "国泰"
                        :op2 "电视"))
                :mod (s12x15 / 原)
                :aspect state))
        :aspect performance
        :end-state (s12c3 / company
            :name (s12n4 / name
                :op1 "城市"
                :op2 "电视")))
    :op4 (s12x16 / 改组-01
        :ARG1 (s12x17 / 牌照
            :mod (s12x18 / 电视)
            :mod (s12x19 / 全国性)
            :ARG0-of (s12x20 / 属-02
                :ARG1 (s12c2 / company
                    :name (s12n3 / name
                        :op1 "中文"
                        :op2 "电视"))
                :mod (s12x21 / 原)
                :aspect state))
        :end-state (s12c4 / company
            :name (s12n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x19 / 继续-01
        :ARG1 (s13x20 / 限于-02
            :ARG0 (s13c3 / company
                :name (s13n5 / name
                    :op1 "城市"
                    :op2 "电视"))
            :ARG1 (s13x5 / 以内
                :op1 (s13p / province
                    :name (s13n2 / name
                        :op1 "卑诗省")))
            :ARG2 (s13x21 / 广播-01
                :ARG0 s13c3
                :aspect habitual)
            :aspect state)
        :aspect state
        :temporal (s13x17 / 后
            :op1 (s13x18 / 改组-01
                :aspect performance)))
    :op2 (s13i2 / identity-91
        :ARG1 (s13x2 / 语言
            :medium-of (s13x6 / 服务-01
                :aspect habitual)
            :mod (s13x7 / 主要))
        :ARG2 (s13a2 / and
            :op1 (s13l / language
                :name (s13n3 / name
                    :op1 "粤语"))
            :op2 (s13l2 / language
                :name (s13n / name
                    :op1 "普通话")))
        :aspect state)
    :op3 (s13x9 / 开始-01
        :ARG0 (s13c / company)
        :ARG1 (s13x10 / 播放-01
            :ARG0 s13c
            :ARG1 (s13x11 / 节目
                :possessor (s13c2 / company
                    :name (s13n4 / name
                        :op1 "亚洲"
                        :op2 "电视")))
            :aspect habitual)
        :aspect state)
    :op4 (s13b / but-91
        :ARG1 (s13x12 / 制作-01
            :ARG0 s13c
            :ARG1 (s13x14 / 节目
                :place (s13x15 / 本地)
                :quant (s13x16 / 一些))
            :mod (s13x13 / 也)
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 计划-01
    :ARG0 (s14c3 / company
        :name (s14n3 / name
            :op1 "新"
            :op2 "时代集团"))
    :ARG1 (s14x2 / 售-01
        :ARG0 s14c3
        :ARG1 (s14c / company
            :name (s14n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG2 (s14c2 / company
            :name (s14n2 / name
                :op1 "罗渣士"
                :op2 "通讯"
                :op3 "集团"))
        :aspect process)
    :temporal (s14d / date-entity
        :year 1995)
    :aspect endeavor
    :purpose (s14x5 / 发展-05
        :ARG0 s14c3
        :ARG1 (s14c4 / company
            :name (s14n4 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :aspect process
        :manner (s14x4 / 集中)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 计划-01
        :ARG0 (s15c / company
            :name (s15n / name
                :op1 "罗渣士"))
        :ARG1 (s15a2 / and
            :op1 (s15x7 / 转型-01
                :ARG0 (s15t / thing
                    :refer-person 3rd
                    :refer-number singular)
                :source (s15x11 / 电视台
                    :mod (s15x12 / 有线))
                :end-state (s15x8 / 频道
                    :mod (s15x9 / 广播
                        :mod (s15x10 / 地面)))
                :aspect process)
            :op2 (s15x2 / 加入-02
                :ARG0 s15c
                :ARG2 (s15x3 / 节目
                    :medium (s15x4 / 语言
                        :unit (s15x5 / 种)
                        :quant 11)
                    :mod (s15x6 / 电视))
                :aspect process))
        :aspect endeavor
        :temporal (s15x13 / 当时)))

# ::snt 16
# sentence level graph:
(s16h / have-reason-91
    :ARG1 (s16x9 / 告吹-00
        :ARG0 (s16x10 / 计划)
        :aspect state)
    :ARG2 (s16a / and
        :op1 (s16x / 改变-01
            :ARG0 (s16c / company
                :name (s16n / name
                    :op1 "新"
                    :op2 "时代"))
            :ARG1 (s16x2 / 初衷)
            :temporal (s16x3 / 后来)
            :aspect performance)
        :op2 (s16x4 / 表示-01
            :ARG0 s16c
            :ARG1 (s16x5 / 无意-01
                :ARG0 s16c
                :ARG1 (s16x6 / 放弃-01
                    :ARG0 s16c
                    :ARG1 (s16x7 / 牌照
                        :possessor (s16c2 / company
                            :name (s16n2 / name
                                :op1 "城市"
                                :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16x8 / 听证会
                :place (s16g / government-organization
                    :name (s16n3 / name
                        :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17x6 / 改革-01
            :ARG1 (s17c3 / company
                :name (s17n4 / name
                    :op1 "城市"
                    :op2 "电视"))
            :mod (s17x10 / 再度)
            :aspect performance)
        :op2 (s17x7 / 转型-01
            :ARG0 s17c3
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :end-state (s17x11 / 频道
                :quant 1
                :unit (s17x12 / 个)
                :mod (s17x13 / 全)
                :medium (s17l2 / language
                    :name (s17n5 / name
                        :op1 "普通话")))
            :aspect performance)
        :op3 (s17x8 / 转移-01
            :ARG1 (s17x14 / 对象)
            :ARG2 (s17x15 / 移民
                :mod (s17c4 / country-region
                    :name (s17n6 / name
                        :op1 "香港"))
                :ARG0-of (s17x16 / 讲-01
                    :ARG1 (s17l3 / language
                        :name (s17n7 / name
                            :op1 "粤语"))
                    :aspect state))
            :ARG3 (s17a4 / and
                :op1 (s17x17 / 移民
                    :mod (s17c5 / country
                        :name (s17n8 / name
                            :op1 "中国")))
                :op2 (s17x18 / 移民
                    :mod (s17c6 / country-region
                        :name (s17n9 / name
                            :op1 "台湾")))
                :ARG0-of (s17x19 / 讲-01
                    :ARG1 (s17l4 / language
                        :name (s17n10 / name
                            :op1 "普通话"))
                    :aspect state))
            :aspect performance)
        :op4 (s17x9 / 改为-01
            :ARG2 (s17x20 / 播放-01
                :ARG1 (s17x21 / 节目
                    :ARG1-of (s17x22 / 制作-01
                        :ARG0 (s17a5 / and
                            :op1 (s17x23 / 电视台
                                :place (s17c7 / country-region
                                    :name (s17n11 / name
                                        :op1 "中国"
                                        :op2 "大陆")))
                            :op2 (s17x24 / 电视台
                                :place (s17c8 / country-region
                                    :name (s17n12 / name
                                        :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17x / 增加-01
        :ARG1 (s17x3 / 移民
            :ARG0-of (s17a2 / and)
            :ARG0-of (s17x5 / 操-01
                :ARG1 (s17l / language
                    :name (s17n / name
                        :op1 "普通话"))
                :reason (s17x4 / 来自-01
                    :ARG0 s17x3
                    :ARG1 (s17a3 / and
                        :op1 (s17c / country
                            :name (s17n2 / name
                                :op1 "中国"))
                        :op2 (s17c2 / country-region
                            :name (s17n3 / name
                                :op1 "台湾")))
                    :aspect state)
                :aspect state))
        :manner (s17x2 / 逐渐)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 顶替-01
        :ARG1 (s18c / company
            :name (s18n / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视"))
        :ARG2 (s18x3 / 市场
            :mod (s18x4 / 电视)
            :mod (s18x5 / 移民
                :mod (s18c2 / city
                    :name (s18n2 / name
                        :op1 "香港"))
                :medium (s18l / language
                    :name (s18n3 / name
                        :op1 "粤语"))))
        :aspect performance)
    :op2 (s18x2 / 调往-01
        :ARG1 (s18x6 / 节目
            :quant (s18x7 / 部分
                :mod (s18x8 / 小))
            :possessor (s18c3 / company
                :name (s18n4 / name
                    :op1 "香港"
                    :op2 "亚洲"
                    :op3 "电视")))
        :ARG2 (s18c4 / company
            :name (s18n5 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG0-of (s18x10 / 播放-01
                :ARG1 s18x6
                :aspect habitual))
        :mod (s18x9 / 亦)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19x / 申请-01
    :ARG0 (s19c / company
        :name (s19n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s19x2 / 改为-01
        :ARG1 (s19x9 / 牌照
            :possessor s19c)
        :ARG2 (s19x4 / 牌照
            :mod (s19x5 / 电视
                :place (s19x6 / 全国性)
                :mod (s19x7 / 收费)))
        :aspect process
        :source (s19x8 / 电视
            :place (s19x10 / 地区性)
            :mod (s19x11 / 收费)))
    :ARG2 (s19g / government-organization
        :name (s19n2 / name
            :op1 "CRTC")
        :ARG2 (s19x3 / 牌照))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x2 / 批-01
        :ARG1 (s20x3 / 申请)
        :aspect performance
        :temporal (s20d / date-entity
            :month 5
            :year 2001))
    :op2 (s20x4 / 开始-01
        :ARG0 (s20c / company
            :name (s20n / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s20x5 / 播放-01
            :ARG0 s20c
            :place (s20x6 / 全国)
            :aspect habitual)
        :mod (s20x7 / 亦)
        :temporal (s20d2 / date-entity
            :year 2001
            :season (s20x8 / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 迁至-01
        :ARG1 (s21x2 / 总部
            :place (s21c / city
                :name (s21n / name
                    :op1 "温哥华")
                :place (s21c2 / country-region
                    :name (s21n2 / name
                        :op1 "加西")))
            :possessor (s21x3 / 该台))
        :ARG2 (s21b / building
            :name (s21n4 / name
                :op1 "列治文"
                :op2 "时代坊"
                :op3 "商场"))
        :companion (s21c3 / company
            :name (s21n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG1-of (s21x4 / 属-02
                :ARG0 (s21c4 / company
                    :name (s21n5 / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "集团"))
                :aspect state
                :mod (s21x5 / 同)))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :source (s21x6 / 旧址
            :place (s21r / road
                :name (s21n6 / name
                    :op1 "百老汇"
                    :op2 "西街")
                :place (s21c5 / city
                    :name (s21n7 / name
                        :op1 "温哥华"
                        :op2 "市"))))
        :aspect performance)
    :op2 (s21x7 / 采用-01
        :ARG1 (s21x8 / 用具
            :instrument-of (s21x9 / 摄影)
            :mod (s21x10 / 数码制式))
        :mod (s21x11 / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 申请-01
    :ARG0 (s22c / company
        :name (s22n3 / name
            :op1 "城市"
            :op2 "电视"))
    :ARG1 (s22x4 / 创办-01
        :ARG1 (s22x5 / 频道
            :mod (s22x6 / 电视
                :mod (s22x7 / 收费))
            :mod (s22x8 / 全国性)
            :mod (s22x9 / 另一条)
            :ARG0-of (s22x2 / 播放-01
                :ARG1 (s22x11 / 节目
                    :medium (s22l / language
                        :name (s22n4 / name
                            :op1 "普通话")))
                :aspect habitual
                :mod (s22x10 / 主要)))
        :aspect process)
    :ARG2 (s22g / government-organization
        :name (s22n2 / name
            :op1 "CRTC"))
    :aspect performance
    :mod (s22x3 / 名义
        :name (s22n / name
            :op1 (s22t / talentvision-ii)))
    :temporal (s22d / date-entity
        :year 2008))

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23x2 / 批-01
        :ARG1 (s23x3 / 申请)
        :aspect performance
        :temporal (s23d / date-entity
            :year 2009)
        :mod (s23x / 曾))
    :ARG2 (s23x4 / 启-01
        :ARG0 (s23x6 / 该台)
        :ARG1 (s23x5 / 播-01
            :aspect process)
        :mod (s23x7 / 一直)
        :aspect performance
        :polarity -))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 申请-01
        :ARG0 (s24c / company
            :name (s24n2 / name
                :op1 "新"
                :op2 "时代"))
        :ARG1 (s24x2 / 创办-01
            :ARG0 s24c
            :ARG1 (s24b / broadcast-program
                :name (s24n / name
                    :op1 "Talentvision"
                    :op2 "II"))
            :aspect process)
        :temporal (s24d / date-entity
            :year 2012
            :month 6)
        :mod (s24x3 / 重新)
        :aspect performance
        :mod (s24x12 / 遂))
    :op2 (s24x13 / 批-01
        :aspect performance
        :mod (s24x6 / 再次)
        :temporal (s24d2 / date-entity
            :month 2
            :year 2013))
    :op3 (s24x7 / 启-01
        :ARG1 (s24x8 / 播-01
            :aspect habitual)
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :mod (s24x9 / 名义
            :name (s24n3 / name
                :op1 (s24x10 / 城市2)
                :op2 (s24x11 / 高清台)))
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 播放-01
    :ARG0 (s25x2 / 频道
        :mod (s25x3 / 主)
        :possessor (s25c / company
            :name (s25n / name
                :op1 "城市"
                :op2 "电视")))
    :ARG1 (s25x6 / 电视剧
        :quant 3
        :unit (s25x7 / 套)
        :ARG1-of (s25x9 / 购自-01
            :ARG2 (s25a / and
                :op1 (s25c3 / country-region
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "大陆"))
                :op2 (s25c2 / country-region
                    :name (s25n2 / name
                        :op1 "台湾")))
            :aspect performance
            :mod (s25x10 / 主要)))
    :temporal (s25x4 / 现时)
    :frequency (s25x5 / 每天)
    :mod (s25x8 / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26x / 播放-01
    :ARG2 (s26x11 / 电视剧
        :quant 3
        :unit (s26x12 / 件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26x2 / 天)))
    :purpose (s26x3 / 配合-01
        :ARG1 (s26x4 / 该台
            :ARG0-of (s26x5 / 覆盖-01
                :ARG1 (s26x6 / 岸
                    :quant 2
                    :example (s26a / and
                        :op1 (s26x7 / 东)
                        :op2 (s26x8 / 西)))
                :medium (s26x9 / 讯号
                    :mod (s26x10 / 单一))
                :aspect state))
        :aspect performance)
    :mod (s26x13 / 亦)
    :purpose (s26x14 / 迎合-01
        :ARG1 (s26x15 / 观众
            :place (s26x16 / 时区
                :mod (s26x17 / 不同)))
        :aspect performance)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27s / subtract-91
    :ARG1 (s27x / 自制-01
        :ARG0 (s27c / company
            :name (s27n2 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s27x8 / 节目
            :mod (s27x9 / 电视))
        :purpose (s27x2 / 满足-01
            :ARG2 (s27x3 / 条款
                :ARG1-of (s27x4 / 定下-01
                    :ARG0 (s27g / government-organization
                        :name (s27n / name
                            :op1 "CRTC"))
                    :aspect performance)
                :mod (s27x5 / 制作-01
                    :place (s27x6 / 本地)
                    :aspect performance))
            :aspect performance)
        :mod (s27x7 / 亦)
        :aspect performance)
    :ARG2 (s27x10 / 购入-01
        :ARG1 (s27x12 / 节目
            :mod (s27x13 / 电视))
        :place (s27x11 / 海外)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 播放-01
        :ARG1 (s28s / show
            :name (s28n / name
                :op1 "晚间"
                :op2 "新闻")
            :ARG1-of (s28i4 / identity-91
                :ARG2 (s28x3 / 节目
                    :mod (s28x4 / 新闻)
                    :ARG1-of (s28x5 / 自制-01
                        :ARG0 (s28c / company
                            :name (s28n2 / name
                                :op1 "城市"
                                :op2 "电视"))
                        :aspect performance))))
        :temporal (s28x6 / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28d / date-entity
                :time (s28h / h19m30)))
        :aspect habitual)
    :op2 (s28i2 / identity-91
        :ARG1 (s28x7 / 长度
            :duration-of (s28x8 / 节目))
        :ARG2 (s28t / temporal-quantity
            :quant 1
            :unit (s28x10 / 小时))
        :temporal (s28x9 / 工作日)
        :aspect state)
    :op3 (s28i3 / identity-91
        :ARG1 s28x7
        :ARG2 (s28t2 / temporal-quantity
            :quant 0.5
            :unit (s28x11 / 小时))
        :temporal (s28x12 / 周末)
        :aspect state)
    :op4 (s28x2 / 回放-00
        :ARG1 s28s
        :temporal (s28a2 / and
            :op1 (s28d2 / date-entity
                :time (s28h2 / h23m30))
            :op2 (s28d3 / date-entity
                :weekday (s28x13 / 星期六)
                :time (s28h3 / h23m40))
            :op3 (s28d4 / date-entity
                :weekday (s28x14 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29x / 制作-01
        :ARG0 (s29x2 / 直播室
            :place (s29b / building
                :name (s29n / name
                    :op1 "时代坊")
                :place (s29c / city
                    :name (s29n2 / name
                        :op1 "列治文"))))
        :ARG1 (s29x3 / 节目)
        :aspect performance)
    :op2 (s29x4 / 担任-01
        :ARG0 (s29a2 / and
            :op1 (s29i2 / individual-person
                :name (s29n3 / name
                    :op1 "邱荣"))
            :op2 (s29i3 / individual-person
                :name (s29n4 / name
                    :op1 "叶一滔"))
            :op3 (s29i4 / individual-person
                :name (s29n5 / name
                    :op1 "成松子")))
        :ARG1 (s29x6 / 主播)
        :manner (s29x5 / 轮流)
        :aspect habitual))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30x / 引入-01
        :ARG0 (s30c5 / company
            :name (s30n5 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s30a2 / and
            :op1 (s30x2 / 节目
                :mod (s30x3 / 新闻)
                :possessor (s30c / company
                    :name (s30n / name
                        :op1 "中央"
                        :op2 "电视台")
                    :place (s30c2 / country
                        :name (s30n2 / name
                            :op1 "中国"))))
            :op2 (s30x4 / 节目
                :mod (s30x5 / 新闻)
                :possessor (s30c3 / company
                    :name (s30n3 / name
                        :op1 "TVBS")
                    :place (s30c4 / country-region
                        :name (s30n4 / name
                            :op1 "台湾")))))
        :instrument (s30x6 / 技术
            :mod (s30x7 / 卫星))
        :mod (s30x8 / 亦)
        :aspect performance)
    :op2 (s30x9 / 自制-01
        :ARG0 s30c5
        :ARG1 (s30x10 / 节目
            :mod (s30x11 / 种类
                :mod (s30x12 / 其它))
            :ARG0-of (s30x14 / 包括-01
                :ARG1 (s30a3 / and
                    :op1 (s30b8 / broadcast-program
                        :name (s30n13 / name
                            :op1 "《"
                            :op2 "在"
                            :op3 "加"
                            :op4 "学"
                            :op5 "英语"
                            :op6 "》"))
                    :op2 (s30b7 / broadcast-program
                        :name (s30n12 / name
                            :op1 "《"
                            :op2 "城市"
                            :op3 "大"
                            :op4 "视界"
                            :op5 "》"))
                    :op3 (s30b6 / broadcast-program
                        :name (s30n11 / name
                            :op1 "《"
                            :op2 "专家"
                            :op3 "来"
                            :op4 "开讲"
                            :op5 "》"))
                    :op4 (s30b5 / broadcast-program
                        :name (s30n10 / name
                            :op1 "《"
                            :op2 "枫华"
                            :op3 "博览"
                            :op4 "》"))
                    :op5 (s30b4 / broadcast-program
                        :name (s30n9 / name
                            :op1 "《"
                            :op2 "都市"
                            :op3 "有约"
                            :op4 "》"))
                    :op6 (s30b3 / broadcast-program
                        :name (s30n8 / name
                            :op1 "《"
                            :op2 "新"
                            :op3 "枫采"
                            :op4 "》"))
                    :op7 (s30b2 / broadcast-program
                        :name (s30n7 / name
                            :op1 "《"
                            :op2 "家国"
                            :op3 "纵横"
                            :op4 "》"))
                    :op8 (s30b / broadcast-program
                        :name (s30n6 / name
                            :op1 "《"
                            :op2 "两岸"
                            :op3 "三地"
                            :op4 "加国"
                            :op5 "情"
                            :op6 "》")))
                :aspect state))
        :mod (s30x13 / 亦)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 介乎-01
        :ARG0 (s31x2 / 时段
            :temporal-of (s31x3 / 节目
                :medium (s31l / language
                    :name (s31n / name
                        :op1 "韩语"))
                :possessor (s31c / company
                    :name (s31n2 / name
                        :op1 "城市"
                        :op2 "电视"))))
        :ARG1 (s31r / range
            :op1 (s31d / date-entity
                :time (s31h / h10m00))
            :op2 (s31d2 / date-entity
                :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31x4 / 介乎-01
        :ARG0 (s31x5 / 节目
            :ARG1-of (s31x6 / 播放-01
                :aspect habitual)
            :medium (s31l2 / language
                :name (s31n3 / name
                    :op1 "越南语")))
        :ARG1 (s31r2 / range
            :op1 (s31d4 / date-entity
                :time (s31h3 / h01m30))
            :op2 (s31d3 / date-entity
                :time (s31h4 / h04m00))))
    :aspect state)

# document level relations:
(d / document
    :temporal ((s1i2 :overlap s1x2)
        (s1x2 :overlap s1x4)
        (s1x4 :overlap s1x5)
        (document-creation-time :overlap s1i2)
        (s1i2 :overlap s2i2)
        (s2i2 :overlap s2x5)
        (s2x5 :overlap s2x7)
        (document-creation-time :overlap s2i2)
        (document-creation-time :before s3x)
        (s3x :overlap s3x9)
        (s3x :overlap s3x7)
        (s3x :overlap s3x14)
        (s3x14 :before s3x22)
        (s3x22 :overlap s3x24)
        (s3x24 :overlap s3x29)
        (document-creation-time :overlap s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x3)
        (document-creation-time :overlap s5x)
        (document-creation-time :before s6x)
        (s6x :after s6x4)
        (s6d :overlap s6x4)
        (s6x4 :overlap s6x10)
        (s6d :overlap s6x10)
        (s6x10 :overlap s6x11)
        (document-creation-time :overlap s6d)
        (document-creation-time :before s7x)
        (s7x :overlap s7x4)
        (s7x :overlap s7x2)
        (s7x2 :overlap s7x3)
        (s8x6 :after s8d)
        (s6d :overlap s8x6)
        (document-creation-time :before s8x6)
        (s8x6 :overlap s8x)
        (s8x :overlap s8x4)
        (s8x :overlap s8x7)
        (s8d :overlap s8x11)
        (document-creation-time :before s8d)
        (s9d :overlap s9x)
        (s9d2 :overlap s9x6)
        (s9x6 :overlap s9x4)
        (s9x4 :before s9x10)
        (s9x4 :overlap s9x13)
        (document-creation-time :before s9d)
        (document-creation-time :before s10x13)
        (s10x13 :overlap s10x18)
        (s10x18 :overlap s10x20)
        (s10x20 :overlap s10x7)
        (s10x13 :before s10x8)
        (s10x8 :overlap s10x9)
        (s10x9 :overlap s10x23)
        (s10x8 :overlap s10x)
        (s10x :overlap s10x2)
        (s10x2 :overlap s10x4)
        (s11x :overlap s11x5)
        (s11x5 :overlap s11x7)
        (s11x :overlap s11x9)
        (s12a2 :overlap s12x5)
        (s12x5 :after s12x6)
        (s12x6 :overlap s12x10)
        (s12x6 :overlap s12x16)
        (document-creation-time :before s12d)
        (document-creation-time :before s12d2)
        (s13x19 :overlap s13x20)
        (s13x19 :before s13x18)
        (s13x19 :overlap s13i2)
        (s13i2 :overlap s13x6)
        (s13i2 :overlap s13x9)
        (s13x9 :overlap s13x10)
        (s13x9 :overlap s13x12)
        (s14d :overlap s14x)
        (s14x :overlap s14x2)
        (s14x2 :overlap s14x5)
        (document-creation-time :before s14d)
        (s14x :overlap s15x)
        (s15x :overlap s15x7)
        (s15x :overlap s15x2)
        (s14d :overlap s15x13)
        (s15x :after s16x9)
        (s16x9 :before s16x)
        (s16x :overlap s16x4)
        (s16x4 :overlap s16x5)
        (s16x5 :overlap s16x6)
        (document-creation-time :before s17d)
        (s17x6 :overlap s17x7)
        (s17x7 :overlap s17d)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x16)
        (s17x8 :overlap s17x19)
        (s17x8 :overlap s17x9)
        (s17x9 :overlap s17x20)
        (s17x20 :before s17x22)
        (s17x9 :before s17x)
        (s17x :overlap s17x5)
        (s17x :overlap s17x4)
        (s18x :overlap s18x2)
        (s18x2 :overlap s18x10)
        (s19d :overlap s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s19d)
        (s20d :overlap s20x2)
        (s20d2 :overlap s20x4)
        (s20x4 :overlap s20x5)
        (document-creation-time :before s20d)
        (s21d :overlap s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (document-creation-time :before s21d)
        (s22d :overlap s22x)
        (s22x :overlap s22x2)
        (document-creation-time :overlap s22d)
        (s23d :overlap s23x2)
        (s23x2 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (document-creation-time :overlap s23d)
        (s24d :overlap s24x)
        (s24x :overlap s24x2)
        (s24d2 :overlap s24x13)
        (s24d3 :overlap s24x7)
        (s24x7 :overlap s24x8)
        (document-creation-time :overlap s24d)
        (document-creation-time :depends-on s25x4)
        (s25x5 :overlap s25x)
        (s25x :before s25x9)
        (s25x :overlap s26x)
        (s26x :overlap s26x3)
        (s26x3 :overlap s26x5)
        (s26x :overlap s26x14)
        (document-creation-time :before s27x)
        (s27x :overlap s27x2)
        (s27x :overlap s27x5)
        (s27x :overlap s27x10)
        (document-creation-time :before s28x)
        (s28x :before s28x5)
        (s28x :overlap s28i2)
        (s28x :overlap s28i3)
        (s28x :overlap s28x2)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x9)
        (s30x9 :overlap s30x14)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2h)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2i2)
        (root :modal author)
        (author :full-affirmative s3x10)
        (author :full-affirmative s3x12)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x14)
        (author :full-affirmative s3x29)
        (author :full-affirmative s3x24)
        (author :full-affirmative s3x22)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x7)
        (author :full-affirmative s3i4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x2)
        (author :full-negative s4x3)
        (root :modal author)
        (author :neutral-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x10)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x11)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x2)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-negative s8x)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x11)
        (s8x2 :full-affirmative s8x)
        (s8x :unspecified s8x4)
        (author :full-negative s8x2)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x8)
        (author :full-affirmative s10x4)
        (author :partial-negative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x13)
        (author :full-negative s10x20)
        (author :partial-negative s10x7)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x9)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x5)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x16)
        (root :modal author)
        (author :full-affirmative s13x21)
        (author :full-affirmative s13x20)
        (author :full-affirmative s13x19)
        (author :full-affirmative s13x18)
        (author :full-affirmative s13x6)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x10)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x12)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x5)
        (root :modal author)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x5)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (s16x10 :full-affirmative s16x5)
        (s16x5 :unspecified s16x6)
        (author :full-affirmative s16x10)
        (author :full-affirmative s16x10)
        (root :modal author)
        (author :full-affirmative s17c3)
        (s17c3 :full-affirmative s17x9)
        (s17x9 :unspecified s17x20)
        (author :full-affirmative s17c3)
        (root :modal author)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x10)
        (author :full-affirmative s18x2)
        (root :modal author)
        (author :full-affirmative s19x2)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x4)
        (root :modal author)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x7)
        (root :modal author)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x6)
        (s23x6 :full-affirmative s23x4)
        (s23x4 :unspecified s23x5)
        (author :full-negative s23x6)
        (root :modal author)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (author :full-affirmative s24c)
        (s24c :full-affirmative s24x7)
        (s24x7 :unspecified s24x8)
        (author :full-affirmative s24c)
        (root :modal author)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x)
        (root :modal author)
        (author :full-affirmative s26x5)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x5)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x10)
        (root :modal author)
        (author :full-affirmative s28x5)
        (author :full-affirmative s28x)
        (author :full-affirmative s28i2)
        (author :full-affirmative s28i3)
        (author :full-affirmative s28x2)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x14)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x6)
        (author :full-affirmative s31a))
    :coref ((s1c :same-entity s2x3)
        (s2x3 :same-entity s3x3)
        (s3x3 :same-entity s4c2)
        (s4c2 :same-entity s5c)
        (s5c :same-entity s6x2)
        (s6x2 :same-entity s7c)
        (s2p :same-entity s7p)
        (s5c3 :same-entity s7c2)
        (s8x :same-event s8x12)
        (s7c :same-entity s8x2)
        (s5c2 :same-entity s9c)
        (s9x2 :same-entity s9x5)
        (s6o2 :same-entity s9g)
        (s9g :same-entity s9x7)
        (s9c2 :same-entity s10c)
        (s9c :same-entity s10c2)
        (s9g :same-entity s10x12)
        (s5c3 :same-entity s11c2)
        (s10c :same-entity s11c3)
        (s11x4 :subset-of s12x2)
        (s11x9 :subset-of s12x2)
        (s11c2 :subset-of s12x9)
        (s11c4 :subset-of s12x9)
        (s6o2 :same-entity s12g)
        (s12x10 :same-event s13x18)
        (s12c3 :same-entity s13c3)
        (s10p :same-entity s13p)
        (s12c4 :same-entity s14c4)
        (s11c :same-entity s14c3)
        (s12c3 :same-entity s14c)
        (s14c2 :same-entity s15c)
        (s14c :same-entity s15t)
        (s14c3 :same-entity s16c)
        (s15t :same-entity s16c2)
        (s9g :same-entity s16g)
        (s16c2 :same-entity s17c3)
        (s12c4 :same-entity s18c)
        (s18c :same-entity s18c4)
        (s13c2 :same-entity s18c3)
        (s16g :same-entity s19g)
        (s16c2 :same-entity s19c)
        (s19x :same-event s20x3)
        (s19c :same-entity s20c)
        (s20c :same-entity s21x3)
        (s16c :same-entity s21c4)
        (s18c4 :same-entity s21c3)
        (s21x3 :same-entity s22c)
        (s19g :same-entity s22g)
        (s22x :same-event s23x3)
        (s22c :same-entity s23x6)
        (s21c4 :same-entity s24c)
        (s23x6 :same-entity s25c)
        (s25c :same-entity s26x4)
        (s26x4 :same-entity s27c)
        (s19g :same-entity s27g)
        (s27c :same-entity s28c)
        (s27c :same-entity s30c5)
        (s30c5 :same-entity s31c)))

### Differences between run 1 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 电视台 :place country; 广播-01 :temporal 时段; 设-01 :aspect state
  you have, the gold does not: 电视台 :mod country; 广播-01 :ARG1 时段; 设-01 :ARG0 company; 设-01 :aspect performance
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01 ... (4 more)
  you have, the gold does not: 股东 :mod 最大; 最大; company :mod 子; company :part company; 总部 :possessor 台; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 分部; 设有-01 :ARG2 city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 播放-01 :manner 标清; 播放-01 :manner 高清; identity-91 :aspect state; 设有-01 :temporal 现时; 现时; 设有-01 :aspect state; and :op2 接收-01; 接收-01 :medium or; or; or :op1 电视; or :op2 电视; or :op3 电视; 接收-01 :aspect habitual; and :op3 播放-01 ... (6 more)
  you have, the gold does not: 播放-01 :medium 标清; 播放-01 :medium 高清; 频道 :aspect state; 设有-01 :op2 接收-01; 接收-01 :instrument and; and; and :op1 电视; and :op2 电视; and :op3 电视; 接收-01 :aspect process; 设有-01 :op3 播放-01; 播放-01 :ARG0 broadcast-program; 系统 :possessor company; company ... (4 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; and :op2 频道; company :part 频道; 设-01 :ARG0 频道; and; 版 :mod country-region; country-region; country-region :name name; name; name :op1 "加东"; 版 :mod country-region ... (5 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 频道 :possessor company; identity-91 :ARG1 company; 不同-01 :ARG2 频道; 频道 :possessor company; 播放-01 :mod 各自; 各自; 版 :mod 加东; 加东; 版 :mod 加西; 加西; 设-01 :aspect performance
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 追溯-02; 追溯-02 :ARG0 历史; 历史 :mod company; 追溯-02 :ARG1 company; company :mod city; 追溯-02 :aspect state
  you have, the gold does not: 追溯-03; 追溯-03 :ARG1 历史; 历史 :possessor company; 追溯-03 :ARG2 company; company :place city; 追溯-03 :aspect state
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 获-01 :ARG1 牌照; 电视 :mod 收费; 收费; identity-91 :ARG1 government-organization; identity-91; identity-91 :ARG2 organization; organization; organization :name name; name; name :op1 "CRTC"; 发放-01 :aspect performance; and :op3 启-02; 启-02; 启-02 :ARG0 台 ... (3 more)
  you have, the gold does not: 获-01 :ARG1 发放-01; name :op4 "CRTC"; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 发放-01 :ARG2 台; and :op3 启-01; 启-01; 启-01 :ARG0 台; 启-01 :ARG1 播-01; 启-01 :temporal date-entity; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 广播-01 :aspect habitual; 社群 :part 族裔; 族裔 :mod 少数; 社群 :place 省内; 省内; 服务-01 :aspect habitual
  you have, the gold does not: 社群 :mod 少数; 社群 :mod 族裔; 社群 :place 内; 内; 内 :op1 province; 服务-01 :aspect activity; 总部 :possessor company
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 收费-01 :ARG3 定义户
  you have, the gold does not: 收费-01 :mod 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: but-91 :ARG1 申请-01; 申请-01; 申请-01 :ARG0 company; 申请-01 :ARG1 牌照; 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 申请-01 :ARG2 government-organization; 申请-01 :temporal date-entity; 申请-01 :aspect performance; 牌照; 牌照 :mod 此; 此 ... (15 more)
  you have, the gold does not: but-91 :ARG1 申请; 申请; 申请 :ARG0 company; 申请 :ARG1 牌照; 牌照 :mod 中文; 电视 :mod 收费-01; 收费-01 :aspect state; 申请 :ARG2 government-organization; 申请 :temporal date-entity; 申请 :aspect performance; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父 ... (8 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: 牌照 :mod 电视; 电视 :medium language; language; language :name name; and :op2 限制-02; 限制-02 :ARG1 company; 落地-01 :ARG0 company; 落地-01 :range 内; 限制-02 :aspect state; have-reason-91 :ARG2 and; 维持-01 :ARG1 company; 维持-01 :ARG2 地位; 地位 :mod 电视台; 电视台 :medium language ... (36 more)
  you have, the gold does not: and :op1 处于-01; 处于-01 :ARG1 业; 业; 业 :mod 中文; 中文; 业 :mod 电视; 业 :mod 广播; 广播; 处于-01 :ARG2 阶段; 阶段 :mod 起步; 起步; 处于-01 :temporal 当年; 当年; and :op2 have-reason-91 ... (22 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 斥资-01 :aspect performance; 收购-01 :aspect performance
  you have, the gold does not: 斥资-01 :ARG0 company; 收购-01 :ARG0 company; 斥资-01 :aspect process; 收购-01 :ARG0 company; monetary-quantity :unit 元; 元; 收购-01 :aspect process; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 government-organization; 批准-01 :ARG1 交易; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; date-entity :year 1993; 批准-01 :aspect performance; and :op3 改组-01; 属-02 :ARG0 牌照; 属-02 :ARG1 company; and :op4 改组-01; 属-02 :ARG0 牌照 ... (1 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 批-01; 批-01; 批-01 :ARG0 government-organization; 批-01 :ARG1 交易; 批-01 :temporal and; 批-01 :aspect performance; contrast-91 :ARG2 改组-01; 改组-01 :ARG1 and; and :op1 改组-01; 属-02 :ARG1 牌照; 属-02 :ARG2 company; 属-02 :ARG1 牌照; 属-02 :ARG2 company
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 广播-01 :aspect habitual; 继续-01 :aspect state; 继续-01 :temporal 后; 服务-01 :aspect habitual; 语言 :mod 主要; company; 播放-01 :aspect habitual; 开始-01 :aspect state; and :op4 but-91; but-91 :ARG1 制作-01; 节目 :place 本地 ... (2 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-02; 广播-01 :aspect state; 限于-02 :mod 继续; 继续; 限于-02 :temporal 后; 服务-01 :ARG0 company; 服务-01 :mod 主要; 播放-01 :aspect performance; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 一些; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中
  you have, the gold does not: name :op3 "集团"; 计划-01 :purpose 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 company; name :op2 "时代"; 发展-01 :manner 集中; 发展-01 :aspect process
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 广播 :mod 地面; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 加入-02 :aspect process
  you have, the gold does not: 转型-01 :source 台; 台; 台 :mod 电视; 电视 :mod 有线; 频道 :mod 地面; 加入-02 :ARG1 电视节目; 电视节目; 电视节目 :medium 语言; 加入-02 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :aspect state; 听证会 :place government-organization
  you have, the gold does not: 听证会 :mod government-organization
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 频道 :medium language; 移民 :mod country-region; 讲-01 :ARG0 and; and :op1 电视台; 电视台; 电视台 :place country-region; 制作-01 :aspect performance; 播放-01 :aspect habitual; 改为-01 :aspect performance; have-reason-91 :ARG2 增加-01; and :ARG0 移民; 操-01 :reason 来自-01; and; country-region ... (3 more)
  you have, the gold does not: 频道 :mod language; 移民 :mod city; city; city :name name; 讲-01 :ARG0 移民; 改为-01 :ARG0 company; 播放-01 :ARG0 company; and :op1 country-region; 节目 :aspect process; 播放-01 :aspect performance; and :ARG2 增加-01; 增加-01 :aspect activity
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :medium language; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; name :op1 "香港"; name :op2 "亚洲"; name :op3 "电视"; 调往-01 :ARG2 company; company; company :name name; name; name :op1 "新"; name :op2 "时代" ... (4 more)
  you have, the gold does not: 市场 :possessor 移民; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 讲-01 :aspect state; and :op2 掉往-00; 掉往-00; 掉往-00 :ARG1 节目; name :op1 "亚洲"; name :op2 "电视"; 掉往-00 :goal company; 掉往-00 :mod 亦; 掉往-00 :aspect performance; and :op3 播放-01 ... (1 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 申请-01; 申请-01 :ARG0 company; 申请-01 :ARG1 改为-01; 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :mod 收费; 收费; 电视 :place 地区性; 电视 :mod 收费; 收费; 申请-01 :ARG2 government-organization; government-organization :ARG2 牌照 ... (3 more)
  you have, the gold does not: 申请; 申请 :ARG0 company; 申请 :ARG1 改为-01; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视 :mod 地区性; 改为-01 :ARG2 电视; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 电视 :mod 全国性; 申请 :ARG2 government-organization; 申请 :temporal date-entity ... (1 more)
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 播放-01 :aspect habitual
  you have, the gold does not: 播放-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :companion company; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同; 同 ... (6 more)
  you have, the gold does not: 迁至-01 :ARG0 and; and; and :op1 台; 台; 台 :mod 该; 该; and :op2 company; 总部 :possessor 台; 总部 :mod 加西; 加西; 总部 :mod 温哥华; 温哥华; building :possessor company; 采用-01 :ARG0 台 ... (1 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 申请-01; 申请-01 :ARG0 company; 申请-01 :ARG1 创办-01; 创办-01 :ARG1 频道; 频道; 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 全国性; 频道 :mod 另一条; 另一条; 播放-01 :ARG0 频道; 播放-01 :aspect habitual ... (8 more)
  you have, the gold does not: 申请; 申请 :ARG0 company; 申请 :ARG1 创办-01; 创办-01 :ARG0 company; 创办-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "Talentvision"; name :op2 "II"; broadcast-program :quant 1; broadcast-program :unit 条; 条; broadcast-program :mod 另; 另 ... (9 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 启-01 :ARG0 该台; 该台; 播-01 :aspect process; 启-01 :aspect performance
  you have, the gold does not: 启-01 :ARG0 台; 台; 台 :mod 该; 该; 播-01 :aspect habitual; 启-01 :aspect process
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and :op1 申请-01; 申请-01; 申请-01 :ARG0 company; 申请-01 :ARG1 创办-01; 申请-01 :temporal date-entity; 申请-01 :mod 重新; 申请-01 :aspect performance; 申请-01 :mod 遂; 遂; 启-01 :mod 名义; 名义; 名义 :name name; name :op1 城市2; 城市2 ... (2 more)
  you have, the gold does not: and :op1 申请; 申请; 申请 :ARG0 company; 申请 :temporal date-entity; 申请 :mod 重新; 申请 :ARG1 创办-01; 申请 :aspect performance; 批-01 :ARG1 申请; 启-01 :ARG0 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清" ... (4 more)
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 天; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台 ... (15 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :unit 文件; 文件; 电视剧 :mod 该; 该; 播放-01 :frequency 两次; 两次; 两次 :mod 每天; 每天; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台 ... (12 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 自制-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 定下-01 :aspect performance; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :aspect performance; 购入-01 :ARG1 节目; 节目; 节目 :mod 电视; 电视; 购入-01 :place 海外
  you have, the gold does not: 自制-01 :ARG1 电视节目; 电视节目; 满足-01 :ARG0 company; 自制-01 :aspect state; 购入-01 :ARG0 company; 购入-01 :ARG1 电视节目; 电视节目; 购入-01 :source 海外
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; show; show :name name; identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 自制-01 :ARG1 节目; 自制-01 :aspect performance; 播放-01 :frequency rate-entity-91; 节目; temporal-quantity :quant 1; identity-91; identity-91 :ARG1 长度; identity-91 :temporal 周末 ... (3 more)
  you have, the gold does not: 播放-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; broadcast-program :mod 新闻; 自制-01 :ARG1 broadcast-program; 自制-01 :aspect state; 播放-01 :temporal rate-entity-91; temporal-quantity :quant 一; 一; identity-91 :ARG1 周末; 回放-00 :ARG1 broadcast-program; 回放-00 :temporal date-entity; 回放-00 :aspect performance
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name; 担任-01 :aspect habitual
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; name :op3 "商场"; 制作-01 :aspect habitual; 担任-01 :aspect performance
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :possessor company; and :op2 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; 引入-01 :mod 亦; and :op2 自制-01; 节目; 种类 :mod 其它; name :op1 "《"; name :op2 "在"; name :op3 "加" ... (37 more)
  you have, the gold does not: 引入-01 :ARG1 节目; 节目 :possessor and; and :op1 company; and :op2 company; and :op2 播出-01; 播出-01; 播出-01 :ARG1 节目; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列; 播出-01 :aspect performance; and :op3 自制-01; 节目 :mod 其它 ... (24 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; and :op2 介乎-01; 介乎-01 :ARG0 节目; 播放-01 :ARG1 节目 ... (10 more)
  you have, the gold does not: 时段 :mod 节目; 时段 :medium language; 时段 :possessor company; 介乎-01 :ARG1 and; and; and :op1 date-entity; date-entity :time h10m0; h10m0; and :op2 date-entity; date-entity :time h12m0; h12m0; and :op2 播放-01; 播放-01 :ARG1 时段; 时段 ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (document-creation-time :overlap 不同-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (document-creation-time :overlap 追溯-02(s5)); (author :neutral-affirmative 追溯-02(s5)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)); (document-creation-time :before 限于-01(s7)); (限于-01(s7) :overlap 广播-01(s7)) ... (165 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (present-reference :overlap identity-91(s2)); (identity-91(s2) :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (author :full-affirmative identity-91(s3)); (present-reference :overlap 不同-01(s4)); (不同-01(s4) :overlap 设-01(s4)); (present-reference :overlap 追溯-03(s5)); (author :neutral-affirmative 追溯-03(s5)); (获-01(s6) :overlap 启-01(s6)); (author :full-affirmative 启-01(s6)); (present-reference :overlap 限于-01(s7)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 取消-01(s8)); (取消-01(s8) :overlap 允许-01(s8)); (取消-01(s8) :overlap 来自-01(s8)); (author :full-affirmative 收费-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请(s9)); (date-entity(s9) :overlap 申请(s9)); (申请(s9) :after 批-01(s9)); (author :full-affirmative 申请(s9)); (company(s7) :same-entity company(s9)); (government-organization(s6) :same-entity government-organization(s9)) ... (106 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: 广播-01 :temporal 时段; 设-01 :aspect state
  you have, the gold does not: 广播-01 :ARG1 时段; 设-01 :ARG0 company; 设-01 :aspect performance
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-degree-91 :ARG1 股东; have-degree-91; have-degree-91 :ARG2 大; 大; have-degree-91 :ARG3 最; 最; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 公司 :part company; 设-01 :ARG3 city; city ... (3 more)
  you have, the gold does not: 股东 :mod 最大; 最大; company :mod 子; company :part company; 设-01 :ARG3 location; location; location :name name; local-region :part location; 设-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: and :op1 设有-01; 设有-01; 设有-01 :ARG0 台; 设有-01 :ARG1 频道; and :op1 频道; 频道; 频道 :mod 主; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 播放-01 :ARG0 频道; 播放-01 :manner 标清; 播放-01 :aspect habitual; 播放-01 :aspect habitual ... (22 more)
  you have, the gold does not: and :op1 设-01; 设-01; 设-01 :ARG0 台; 设-01 :ARG1 频道; and :op1 台; 台 :mod 主; 播放-01 :ARG1 台; 播放-01 :medium 标清; 播放-01 :aspect performance; 播放-01 :medium 高清; 播放-01 :aspect performance; 设-01 :aspect state; 接收-01 :ARG1 台; 接收-01 :medium and ... (13 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台; 姊妹台 :possessor company; and :op2 频道; company :part 频道; 不同-01 :aspect state; 设-01 :ARG0 频道; and; 版 :mod country-region ... (10 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :possessor company; 播放-01 :mod 各自; 各自; 设-01 :ARG0 company; 版 :mod 加东; 加东; 版 :mod 加西; 加西; 设-01 :aspect performance
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 追溯-02; 追溯-02 :ARG0 历史; 历史 :mod company; 追溯-02 :ARG1 company; company :mod city; 追溯-02 :aspect state
  you have, the gold does not: 追溯-03; 追溯-03 :ARG1 历史; 历史 :possessor company; 追溯-03 :ARG2 company; company :place city; 追溯-03 :aspect performance
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: and :op2 获-01; 获-01; 获-01 :ARG0 台; 获-01 :ARG1 牌照; 电视 :mod 收费; 收费; 获-01 :temporal date-entity; 获-01 :aspect performance; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: and :op2 发放-01; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 发放-01 :ARG2 台; 发放-01 :temporal date-entity; and :op3 启-01; 启-01; 启-01 :ARG0 台; 启-01 :ARG1 播-01; 启-01 :temporal date-entity; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 广播-01 :aspect habitual; 社群 :part 族裔; 族裔 :mod 少数; 社群 :place 省内; 服务-01 :aspect habitual; 设-01 :aspect state
  you have, the gold does not: 社群 :mod 少数; 社群 :mod 族裔; 社群 :mod 省内; 服务-01 :aspect activity; 设-01 :ARG0 company; 设-01 :aspect performance
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :aspect state; 收费-01 :ARG3 定义户
  you have, the gold does not: 允许-01 :aspect performance; 收费-01 :ARG2 定义户
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 电视 :medium language; language; language :name name; 收费-01 :ARG0 电视; 申请-01 :ARG2 government-organization; government-organization; government-organization :name name; 牌照; 牌照 :mod 此; 此; 创办-01 :place province; province; province :name name; 简称-01 :ARG2 name ... (8 more)
  you have, the gold does not: 牌照 :mod 中文; 电视 :mod 收费-01; 收费-01 :aspect state; 申请-01 :ARG2 organization; organization; organization :name name; 创办-01 :place city; city; city :name name; 简称-01 :ARG2 company; company; company :name name; name :op2 "电视"; 批-01 :temporal date-entity
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: 牌照 :mod 电视; 电视; 电视 :medium language; language; language :name name; 限制-02 :ARG1 company; 落地-01 :ARG0 company; 落地-01 :aspect performance; 落地-01 :range 内; 限制-02 :aspect state; have-reason-91 :ARG2 and; have-reason-91; have-reason-91 :ARG1 维持-01; 维持-01 :ARG1 company ... (41 more)
  you have, the gold does not: 牌照 :possessor company; 限制-02 :ARG1 台; 台; 台 :mod 该; 该; 落地-01 :ARG0 台; 落地-01 :polarity -; 落地-01 :temporal 内; 限制-02 :aspect performance; and :op3 维持-01; 维持-01 :ARG0 company; name :op2 "电视"; 维持-01 :ARG1 地位; 地位 :mod 唯一 ... (5 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 斥资-01 :aspect performance; 收购-01 :instrument monetary-quantity
  you have, the gold does not: 收购-01 :ARG0 and; 斥资-01 :aspect process; 收购-01 :ARG0 and; 收购-01 :ARG2 monetary-quantity; monetary-quantity :unit 元; 元; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 government-organization; government-organization; government-organization :name name; 批准-01 :ARG1 交易; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; 批准-01 :aspect performance; and :op3 改组-01; 属-02 :ARG0 牌照; 属-02; 属-02 :ARG1 company ... (9 more)
  you have, the gold does not: and :op1 批-01; 批-01; 批-01 :ARG0 organization; organization; organization :name name; 批-01 :ARG1 交易; 批-01 :temporal and; 批-01 :aspect performance; 改组-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 改组-01; 牌照 :mod 原; 牌照 :possessor company; contrast-91 :ARG2 改组-01 ... (3 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG1 限于-02; 广播-01 :aspect habitual; 继续-01 :aspect state; 继续-01 :temporal 后; 改组-01 :aspect performance; 服务-01 :aspect habitual; 语言 :mod 主要; 开始-01 :ARG0 company; company; 播放-01 :aspect habitual; 开始-01 :aspect state; and :op4 but-91 ... (6 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 限于-02; 限于-02 :temporal 后; 改组-01 :ARG1 company; 服务-01 :ARG0 company; 服务-01 :mod 主要; 播放-01 :aspect performance; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 节目 :mod 一些; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: name :op2 "时代集团"; 发展-05 :aspect process
  you have, the gold does not: name :op3 "集团"; name :op2 "时代"
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: 计划-01 :ARG1 and; and; and :op1 转型-01; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; 广播 :mod 地面; 转型-01 :aspect process; 加入-02 :ARG2 节目; 节目 :medium 语言; 加入-02 :aspect process
  you have, the gold does not: 计划-01 :ARG1 转型-01; 转型-01 :source 台; 台; 台 :mod 电视; 电视 :mod 有线; 频道 :mod 地面; 转型-01 :aspect performance; 加入-02 :ARG1 节目; 节目 :mod 语言; 电视; 加入-02 :aspect performance
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :aspect state; 听证会 :place government-organization; government-organization; government-organization :name name
  you have, the gold does not: 告吹-00 :aspect performance; 听证会 :mod organization; organization; organization :name name
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 频道 :medium language; name :op1 "香港"; 移民 :mod country; 移民 :mod country-region; 讲-01 :ARG0 and; 制作-01 :aspect performance; 播放-01 :aspect habitual; and :ARG0 移民; language; language :name name; name; name :op1 "普通话"; 操-01 :reason 来自-01; and ... (11 more)
  you have, the gold does not: 频道 :mod 普通话; 普通话; 移民 :mod 香港; 香港; 移民 :mod 中国; 中国; 讲-01 :ARG0 移民; 改为-01 :ARG0 company; 播放-01 :ARG0 company; 播放-01 :aspect performance; 增加-01 :mod 逐渐; 增加-01 :aspect activity
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: and; and :op1 顶替-01; 市场 :mod 移民; 移民 :mod city; city; city :name name; name :op1 "香港"; 移民 :medium language; and :op2 调往-01; 调往-01; 调往-01 :ARG1 节目; name; name :op1 "香港"; name :op2 "亚洲" ... (14 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 顶替-01; 市场 :possessor 移民; 移民 :mod 香港; 香港; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 language; 讲-01 :aspect state; contrast-91 :ARG2 掉-01; 掉-01; 掉-01 :ARG1 节目; name :op1 "亚洲"; name :op2 "电视" ... (3 more)
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :mod 收费; 收费; 电视 :place 地区性; 电视 :mod 收费; 收费; 申请-01 :ARG2 government-organization; government-organization; government-organization :name name; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect state; 申请-01 :ARG2 organization; organization; organization :name name
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 开始-01 :ARG0 company; 播放-01 :aspect habitual; 开始-01 :mod 亦
  you have, the gold does not: 播放-01 :mod 亦; 播放-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 总部 :place city; city :place country-region; country-region; country-region :name name; name :op1 "加西"; 总部 :possessor 该台; 该台; 迁至-01 :companion company; 属-02 :ARG1 company; 属-02 :ARG0 company; 属-02 :mod 同; 同; name; city ... (4 more)
  you have, the gold does not: 迁至-01 :ARG0 and; and; and :op1 总部; 总部 :mod 加西; 加西; 总部 :mod 温哥华; 温哥华; 总部 :possessor 台; 台; 台 :mod 该; 该; and :op2 company; 属-02 :ARG1 building; 属-02 :ARG2 company ... (2 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 电视; 电视; 电视 :mod 收费; 收费; 频道 :mod 另一条; 另一条; 播放-01 :aspect habitual; 申请-01 :ARG2 government-organization; government-organization; government-organization :name name; 申请-01 :mod 名义; 名义; 名义 :name name; name :op1 talentvision-ii ... (1 more)
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :quant 1; 频道 :unit 条; 条; 频道 :mod 另; 另; 频道 :mod 收费-01; 收费-01; 收费-01 :aspect state; 播放-01 :aspect process; 申请-01 :ARG2 organization; organization; organization :name name; 申请-01 :mod broadcast-program ... (4 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 启-01 :ARG0 该台; 该台; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect process
  you have, the gold does not: 启-01 :ARG0 台; 台; 台 :mod 该; 该
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: 创办-01 :aspect process; 申请-01 :aspect performance; 启-01 :ARG1 播-01; 播-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台; 高清台
  you have, the gold does not: 申请-01 :aspect process; 批-01 :ARG1 申请-01; 启-01 :ARG0 company; 启-01 :ARG1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "城市"; name :op2 "2"; name :op3 "高清"; name :op4 "台"
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 播放-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 2; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 天; 播放-01 :purpose 配合-01; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台 ... (14 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 播放-01 :frequency None; None; None :ARG1 2; None :ARG2 天; 播放-01 :purpose and; and :op1 配合-01; 配合-01 :ARG0 台; 台; 台 :mod 该 ... (11 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: 定下-01 :ARG1 条款; 定下-01; 定下-01 :ARG0 government-organization; government-organization; government-organization :name name; 定下-01 :aspect performance; 制作-01 :aspect performance; 满足-01 :aspect performance; 购入-01 :place 海外
  you have, the gold does not: 定-01 :ARG1 条款; 定-01; 定-01 :ARG0 organization; organization; organization :name name; 满足-01 :aspect process; 购入-01 :source 海外
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: identity-91 :ARG1 show; identity-91 :ARG2 节目; 节目 :mod 新闻; 自制-01 :ARG1 节目; 自制-01 :aspect performance; 播放-01 :temporal 现时; 现时; 播放-01 :frequency rate-entity-91; identity-91; identity-91 :temporal 周末; 回放-00 :aspect habitual
  you have, the gold does not: show :mod 新闻; 自制-01 :ARG1 show; 播放-01 :temporal rate-entity-91; 节目 :mod 工作日; 工作日; 长度; 节目 :duration 长度; 节目 :mod 周末; 回放-00 :aspect performance
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; name :op3 "商场"; 制作-01 :aspect habitual
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: company :place country-region; country-region; country-region :name name; name :op1 "台湾"; 引入-01 :mod 亦; 亦; and :op2 自制-01; 种类 :mod 其它; and :op1 broadcast-program; broadcast-program; broadcast-program :name name; name :op1 "《"; name :op2 "在"; name :op3 "加" ... (60 more)
  you have, the gold does not: and :op2 播出-01; 播出-01; 播出-01 :ARG0 company; 播出-01 :ARG1 and; 播出-01 :temporal 时间; 时间; 时间 :mod 下列; 下列; 播出-01 :aspect performance; and :op3 包括-01; 节目 :mod 其它; and :op1 show; show; show :name name ... (43 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: 节目 :temporal 时段; 节目 :medium language; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; date-entity :time h10m00; h10m00; range :op2 date-entity; date-entity :time h12m00; h12m00; and :op2 介乎-01; 介乎-01 :ARG0 节目; 播放-01 :ARG1 节目 ... (10 more)
  you have, the gold does not: 时段 :mod 节目; 时段 :medium language; 时段 :possessor company; 介乎-01 :ARG1 and; and; and :op1 date-entity; date-entity :time h10m0; h10m0; and :op2 date-entity; date-entity :time h12m0; h12m0; and :op2 播放-01; 播放-01 :ARG1 时段; 时段 ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 收费-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (document-creation-time :overlap identity-91(s2)); (author :full-affirmative have-degree-91(s2)); (document-creation-time :before 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (设有-01(s3) :overlap 接收-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (启-01(s3) :overlap 播-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (author :full-affirmative 设有-01(s3)); (author :full-affirmative 播-01(s3)); (author :full-affirmative 启-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative 播放-01(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :overlap 不同-01(s4)); (播放-01(s4) :overlap 设-01(s4)); (document-creation-time :overlap 追溯-02(s5)); (author :neutral-affirmative 追溯-02(s5)); (创办-01(s6) :after 获-01(s6)) ... (223 more)
  you have, the gold does not: (present-reference :overlap identity-91(s1)); (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 设-01(s3)); (设-01(s3) :overlap 接收-01(s3)); (播放-01(s3) :before 设-01(s3)); (author :full-affirmative 设-01(s3)); (present-reference :overlap 不同-01(s4)); (present-reference :overlap 追溯-03(s5)); (author :neutral-affirmative 追溯-03(s5)); (date-entity(s6) :overlap 发放-01(s6)); (发放-01(s6) :overlap 启-01(s6)); (author :full-affirmative 启-01(s6)); (present-reference :overlap 限于-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 取消-01(s8)); (允许-01(s8) :before 取消-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before 申请-01(s9)); (company(s7) :same-entity company(s9)); (government-organization(s6) :same-entity organization(s9)); (document-creation-time :before 认为-01(s10)); (认为-01(s10) :before 加入-02(s10)); (author :full-affirmative 限制-02(s10)); (author :full-affirmative 维持-01(s10)); (台(s8) :same-entity 台(s10)); (document-creation-time :before 宣布-01(s11)) ... (50 more)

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
