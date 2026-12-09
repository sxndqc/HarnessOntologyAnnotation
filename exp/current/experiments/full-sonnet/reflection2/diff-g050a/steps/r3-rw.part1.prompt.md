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

- Look up every predicate in PropBank (zh) before you choose a sense, and do not invent `-00` when a frame exists. Frames that exist include: 废除-01, 执政-01, 同-01, 恪守-01, 达到-01, 引发-01, 考证-01, 查访-01, 上报-01 (ARG2 = the one reported to), 褒扬-01, 关怀-01, 炫耀-01, 附-01, 常用-01, 搭建-01, 推移-01 (ARG0 = 时间), 准备-01/-02, 温书-01, 考查-01, 立-01, 浸-01, 遭到-01, 超过-01, 落下-01, 隔-01, 倾泻-01 (ARG1 = what pours, e.g. 山泥), 邻近-01 (ARG0 = the thing that is near, ARG1 = what it is near to) and 位于-01 (ARG0 = the entity, ARG1 = the location). 开考, 重考, 奏请 and 撰 have no frame, so use `-00` with them.
- When a predicate has a frame, use its numbered `:ARGn` roles. Never put `:actor`, `:theme` or `:undergoer` on it. Use participant roles only for `-00` words and for circumstances (`:temporal`, `:place`, `:manner`, `:cause`, ...). If nothing decides between senses, prefer `-01`.
- Stative adjectives used as the predicate of a clause take their PropBank frame, with ARG0 = the thing described. Do not use `have-mod-91` for them. Examples: 雨势很大 = `大-01 :ARG0 雨势`; 程度很低 = `低-01`; 情况严重 = `严重-01`; 数目有限 = `有限-01 :ARG0 数目`; 突然 = `突然-01`; 相关 = `相关-01`.
- Recorded senses and roles:
  - 不同 / 有不同 = `同-01 :polarity -`, with the entity described as ARG0 (not ARG1).
  - "X 区分为 A、B…" = `区分-01 :ARG0 X :ARG1 (牌坊 :mod (and :op1 A :op2 B …))`.
  - 包括 = `包括-01 :ARG0 whole :ARG1 parts`.
  - 要求 X 做 Y = `要求-02 :ARG1 X :ARG2 Y`.
  - 水浸 = `浸-01 :ARG2 (水)`; 下暴雨 = `下-05 :ARG0 暴雨`; 降暴雨 = `降-01 :ARG1 暴雨`.
  - "X 遭到冲击" = `遭到-01 :ARG0 X :ARG1 (冲击-01 :ARG1 X)`. The reason (因 …而) goes in `:cause` on 遭到-01.
- Concepts follow the token boundaries of the input. One spaced token is one concept: 贞孝 and 节烈 are two `:mod` nodes, 极端 is a `:mod` of 情况, 扶手 is a `:mod` of 电梯. Do not glue tokens together (no 极端情况, 五百年一遇, 几乎所有). A token already written as one word stays one concept (贞孝节烈, 节孝祠, 下定决心, 每小时).
- Every lexical modifier is its own node with a variable. Never write a bare Chinese word as an attribute value (`:degree 非常` and `:mod 仍` are wrong).
  - Degree words (非常, 很, 十分, 更) become `:degree (x / 非常)`.
  - Superlatives use `have-degree-91`: 最高 = `:ARG1-of (h / have-degree-91 :ARG2 (高) :ARG3 (最))`.
- Keep the adverbs and modal words of the sentence as `:mod` nodes: 亦, 仍, 又, 也, 还, 都, 均, 同样, 已经, 只, 相继, 其实, 必须, 才能, 无法, 只能, 不得不, 可, 至少. 必须 and 无法 are not turned into modal strength.
- 后 / 前 and 直至:
  - "Event 后" (执政后, 建立后) is `:temporal (event :mod (后))`.
  - "Time/noun 前/后" is `(前 :op1 X)`: 元旦前 = `(前 :op1 (festival 元旦))`; 三小时后 = `(后 :op1 (temporal-quantity :quant 3 :unit (小时)))`.
  - "直至 X" is `(直至 :op1 X)`.
- Numbers:
  - Numeral + classifier on a noun: write the numeral word as `:quant` and the classifier as `:unit`. Examples: 一种 = `:quant (一) :unit (种)`; 这座 = `:quant (这) :unit (座)`; 每个 = `:quant (每) :unit (个)`.
  - Counts of people, hours and years are written in digits: 四人 = `人 :quant 4`; 两小时 = `:quant 2 :unit (小时)`; 三小时 = `:quant 3`.
  - 约一百人 = `人 :quant (约 :quant 100)`.
  - 至少 10 座 = `:quant 10 :unit (座) :mod (至少)`. Do not use `at-least`.
  - 为期16小时 = `:duration (temporal-quantity :quant 16 :unit (小时))`.
- Frequency:
  - 二度参加 = `:frequency 2`.
  - "五百年一遇" = `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`.
- Copulas:
  - 是 / 为 between two nominals is `identity-91`. This includes "X 为 Y 的一种" and "…是…其中一种". Do not use `include-91` for these.
  - "如 …" (for example) is `(have-example-91 :ARG1 (implicit-predicate) :ARG2 <event>)`.
- Cause:
  - 因为/由于 X，所以 Y (also "由于 X 而 Y") is `(have-cause-91 :ARG1 Y :ARG2 X)` at the top.
  - A causal noun phrase in a copula sentence ("因为…制度而衍生的产物") becomes `identity-91 :cause (制度 …)`.
  - Causative 让/使 X 痛苦: drop 让. Write `痛苦-01 :ARG0 X :cause (the causing event)`.
- Contrast:
  - 但 / 但是 / 虽然…但 is `but-91` (`:ARG1` main, `:ARG2` contrastive clause), not `and-but`. A sentence-initial 但 that links back to the previous sentence gives `(but-91 :ARG2 <this clause>)` alone.
  - 而 / 则 contrasting two parallel clauses is `and-contrast`.
  - 然后 / 于是 sequences are `consecutive`.
- A line with two sentences (two 。) gets top `and` with `:snt1` / `:snt2` children, not `multi-sentence`.
- "根据 X 的报道，…" is not a 报道-01 root. Annotate the reported clause as the root and add `:source (报道 :source (newspaper …))`.
- "X 兼 Y" (one person who is both) is one node: `(人 :mod (维基人) …)`, not `and`.
- Negated predicates:
  - 无需上班 = `上班-01 :polarity -`.
  - 没有/并未 + V = V `:polarity -`.
  - In the modal list, a negated event gets `full-negative`.
- Named entities:
  - A named human is `individual-person` (廖黄氏, 徐世昌, 黄绶, 陈国基, 卓永兴, 阿耀).
  - 维基新闻 and 厦门晚报 are `newspaper`.
  - 港府 and 政务司 are `government-organization`; 天文台 is `organization`.
  - Typhoons and storms (苏拉, 海葵) are `natural-disaster`; 圣诞 and 元旦 are `festival`.
  - Office: `:ARG1-of (have-org-role-92 :ARG2 org :ARG3 title)`. The holder is ARG1, never ARG0.
  - A chain of place names is one named entity per place, nested with `:part-of`: 台中市大甲区 = `(city-district :name (name :op1 "大甲区") :part-of (city :name (name :op1 "台中市")))`; 福建省厦门市 is written the same way.
- Place modifiers:
  - 中国社会 = `社会 :place (country 中国)`, not `:mod`.
  - 中国各地 = `(各地 :part (country 中国))`.
- Pronouns (他, 其, 我们, 它) stay as their own nodes, e.g. `(x / 他 :refer-person 3rd :refer-number singular)`, or `person` with `:refer-person` for 我 / 我们. Do not replace them with a re-entrancy to the named antecedent.
- Possession: use `:possessor`, never `:poss`. The gold writes the possessor under the possessed noun as `:possessor-of`, e.g. 女子的自由 = `(自由 :possessor-of (女子))`.
- Historical periods modifying a noun or event (古代, 封建, 清代, 封建时代) are written `:era`: 产物 `:era` 古代; 看重-01 `:era (时代 :mod (封建))`.
- Date entities:
  - Times go in the form `:time 23h44m`, `05h30m`, `00h15m`. Never write `23:44` or `0:15`: the colon breaks the graph.
  - Weekday and day period stay in Chinese: `:weekday 星期五 :dayperiod 下午`.
  - Write a Republican-era year as given: `民国` with `:year 十三 :month 十一`.
- Aspect:
  - Completed bounded events are `performance`, not `activity`.
  - 是 / identity and lasting properties are `state`.
  - Habits (常用, 五百年一遇) are `habitual`.
- Document-level temporal triples:
  - A past event is `(document-creation-time :before X)`. Never use `:after` for the past: it puts X in the future.
  - Generic present facts are `(document-creation-time :overlap X)`.
  - Give every event a temporal parent, preferring DCT for main events. Relate subordinate events to their main event.
- Document-level modal triples:
  - Hang events in reported speech directly under `author :full-affirmative` (or `:full-negative`), not under the speech verb.
  - For direct quotes (“…”) after 说 / 表示, the content node carries `:quote` back to the speech verb.
- Coreference:
  - Coreference goes only in the document-level `:coref` list. Never write `:subset-of` or `:same-entity` inside a sentence graph.
  - Link a repeated entity (牌坊, 制度, 暴雨, a person) to its first mention.
  - Never link a node to itself, and never link two different kinds of thing (a city with 雨势, 云带 with a storm).

The practice material is given to you in 2 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0011)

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
        :ARG1 (s1p / 牌坊
            :mod (s1m / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1p2 / 牌坊
            :quant (s1q / 一)
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :era (s1e / 古代
                :place (s1g / country
                    :name (s1n / name :op1 "中国"))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :ARG0 (s2z / 制度
                :mod (s2a / 贞节)
                :mod (s2b / 旌表)
                :place (s2s / 社会
                    :mod (s2f / 封建)
                    :place (s2g / country
                        :name (s2n / name :op1 "中国"))))
            :aspect state))
    :cause s2z
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :theme-of (s3y / 用于-00
                :purpose (s3b / 表扬-01
                    :ARG1 (s3x / 行为
                        :actor (s3w / 女性)
                        :mod (s3o / 守节)
                        :mod (s3o2 / 守孝))
                    :aspect state)
                :aspect state))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :place (s3g / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3c / 贞操
                :possessor-of (s3f / 妇女))
            :op2 (s3d / 孝义))
        :temporal (s3e / 时代
            :mod (s3t / 封建))
        :degree (s3dg / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-cause-91
    :ARG1 (s4q / 区分-01
        :ARG0 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG1 (s4p2 / 牌坊
            :mod (s4a / and
                :op1 (s4b / 贞节)
                :op2 (s4c / 贞寿)
                :op3 (s4d / 贞烈)
                :op4 (s4e / 节孝)
                :op5 (s4f / 节烈)
                :op6 (s4g / 等)))
        :mod (s4y / 亦)
        :mod (s4z / 会)
        :aspect state)
    :ARG2 (s4t / 同-01
        :polarity -
        :ARG0 (s4s / 事迹
            :mod (s4l / 生平)
            :possessor-of (s4r / 人士
                :quant (s4k / 每)
                :unit (s4u / 个)
                :ARG1-of (s4v / 表扬-01
                    :aspect performance)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5x / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5a / 旌表)
            :mod (s5c / 贞节))
        :temporal (s5e / 早于
            :op1 (s5q / 秦代))
        :mod (s5j / 就)
        :mod (s5k / 已经)
        :aspect state)
    :ARG2 (s5d / and-contrast
        :op1 (s5r / 追溯-02
            :ARG0 (s5m / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5n / 贞孝)
                    :mod (s5o / 节烈))
                :ARG1-of (s5h / have-degree-91
                    :ARG2 (s5i / 早)
                    :ARG3 (s5u / 最))
                :mod (s5y / 有关)
                :aspect performance)
            :ARG1 (s5t / 明代)
            :mod (s5w / 则)
            :aspect state)
        :op2 (s5g / 得到-01
            :ARG0 s5p
            :ARG1 (s5f / 保证-01
                :ARG0 (s5l / 法制)
                :ARG1 s5p
                :aspect performance)
            :temporal (s5v / 年间
                :mod (s5s / 明代))
            :mod (s5a2 / 亦)
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6t / 明清
        :quant (s6q / 二)
        :unit (s6u / 代))
    :place (s6d / 各地
        :part (s6g / country
            :name (s6n / name :op1 "中国")))
    :manner (s6z / 大肆)
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7d / 当局
            :mod (s7g / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect performance)
        :temporal (s7q / 清代)
        :aspect performance)
    :ARG2 (s7f / 方法
        :quant (s7s / 三)
        :unit (s7u / 种)
        :mod (s7w / 其中一种)
        :instrument-of (s7e / 表扬-01
            :ARG0 (s7c / 朝廷)
            :ARG1 (s7z / 旌表
                :mod (s7a / 贞节))
            :aspect state))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8d / 当局
            :mod (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8g / 各地
            :part (s8c / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8a / 达到-01
        :polarity -
        :ARG0 s8d
        :ARG1 (s8e / 效果
            :mod (s8z / 彰显-00
                :undergoer (s8k / and
                    :op1 (s8k1 / 守节)
                    :op2 (s8k2 / 守孝))
                :aspect state))
        :cause (s8y / 有限-01
            :ARG0 (s8r / 数目
                :mod (s8b / 银两
                    :ARG1-of (s8f / 拨发-01
                        :purpose (s8t / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :mod (s8m / 最后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9x / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9b / 北洋))
    :ARG1 (s9z / 旌表
        :mod (s9a / 贞节))
    :mod (s9r / 仍)
    :temporal (s9j / 建立-01
        :ARG1 (s9c / country
            :name (s9n / name :op1 "中华民国"))
        :mod (s9h / 后)
        :aspect performance)
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10z / 遭到-01
        :ARG0 (s10x / 习惯
            :mod (s10f / 风俗)
            :ARG0-of (s10y / 要求-02
                :ARG1 (s10w / 女性)
                :ARG2 (s10k / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10c / 贞节)
                    :aspect state)
                :aspect state))
        :ARG1 (s10d / 冲击-01
            :ARG1 s10x
            :aspect performance)
        :cause (s10q / 倡议
            :mod (s10a / and
                :op1 (s10e / 解放
                    :mod (s10g / 女性))
                :op2 (s10h / 平等
                    :mod (s10i / 男女)))
            :ARG1-of (s10v / 引发-01
                :ARG0 (s10u / 运动
                    :mod (s10t / 新文化))
                :aspect performance))
        :mod (s10m / 即)
        :temporal (s10n / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11z / 旌表
        :mod (s11a / 贞节))
    :temporal (s11e / 执政-01
        :ARG0 s11g
        :mod (s11h / 后)
        :aspect performance)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 考查-01
        :ARG0 (s12o / organization
            :name (s12n / name :op1 "文物局")
            :part-of (s12c / county
                :name (s12n2 / name :op1 "衡阳县")
                :part-of (s12p / province
                    :name (s12n3 / name :op1 "湖南省")
                    :part-of (s12g / country
                        :name (s12n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
        :ARG1 (s12b / 牌坊
            :mod (s12m / 贞孝)
            :mod (s12m2 / 节烈)
            :quant (s12q / 一)
            :unit (s12u / 座)
            :mod (s12l / 最后)
            :place (s12r / country
                :name (s12n5 / name :op1 "中国"))
            :theme-of (s12x / 现存-00
                :aspect state)
            :mod (s12v / 考证-01
                :ARG1 (s12t / 时间
                    :possessor-of s12b)
                :mod (s12k2 / 可)
                :aspect state))
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 s12b
        :aspect performance)
    :temporal (s12d / date-entity :year 2015))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13v / human-settlement
            :name (s13n / name :op1 "柳树" :op2 "村")
            :part-of (s13t / human-settlement
                :name (s13n2 / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (s13h / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13c / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13f / individual-person
            :name (s13n3 / name :op1 "廖黄氏")
            :mod (s13g / 寡妇
                :mod (s13k / 守节)))
        :temporal (s13y / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and-contrast
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 字
            :quant 4
            :mod (s14e / string-entity :value "节励 松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14n / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14n2 / name :op1 "中华民国"))
                        :ARG3 (s14d / 总统
                            :mod (s14g / 大)
                            :quant (s14q / 第二)
                            :unit (s14u / 任))))
                :aspect performance))
        :ARG2 s14s
        :mod (s14m / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15t / 同-01
        :polarity -
        :ARG0 (s15f / 形式
            :mod (s15j / 建筑))
        :cause (s15y / 因应-00
            :undergoer (s15d / 地区
                :quant (s15g / 各)))
        :mod (s15l / 略有)
        :aspect state)
    :ARG2 (s15a / and-contrast
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15x / 形式
                :mod (s15p / 牌楼))
            :mod (s15m / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15s / 少数)
            :ARG2 (s15z / 形式
                :mod (s15h / 墓碑))
            :mod (s15w / 则)
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :ARG1-of (s16c / 常用-01
                :place (s16u / 上面)
                :aspect habitual))
        :ARG2 (s16e / string-entity
            :value "钦 旌 节 孝"
            :mod (s16g / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16s / 事迹
                :mod (s16r / 资料)
                :mod (s16x / 相)
                :possessor-of (s16f / 节妇))
            :place (s16q / 其下)
            :mod (s16k / 可能)
            :aspect state)
        :op2 (s16t / 附-01
            :ARG1 (s16h / and
                :op1 (s16w / 对联)
                :op2 (s16y / 诗句)
                :ARG0-of (s16m / 相关-01
                    :aspect state))
            :place (s16l / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17h / have-condition-91
    :ARG1 (s17x / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17m / 贞孝节烈))
        :mod (s17b / 必须)
        :mod (s17c / 才能)
        :aspect performance)
    :ARG2 (s17d / 得到-01
        :ARG0 s17p
        :ARG1 (s17z / 准许-01
            :ARG0 (s17g / 官方)
            :ARG1 s17p
            :aspect performance)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18c / consecutive
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18d / 地方))
        :ARG1 (s18p / 程序
            :mod (s18j / 建造))
        :aspect state)
    :op2 (s18b / 报告-01
        :ARG0 s18g
        :ARG2 (s18t / 督抚
            :mod (s18z / 直省))
        :temporal (s18q / 查访-01
            :mod (s18h / 后)
            :aspect performance)
        :aspect performance)
    :op3 (s18x / 奏请-00
        :actor s18g
        :undergoer (s18y / 旌表)
        :temporal (s18s / 上报-01
            :ARG0 s18g
            :ARG2 (s18l / 礼部)
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19x / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19o / and
            :op1 (s19r / 人
                :ARG1-of (s19b / 褒扬-01
                    :aspect performance)
                :mod (s19z / 旌表
                    :mod (s19y / 贞节)))
            :op2 (s19f / 家属)
            :op3 (s19t / 同乡))
        :ARG2 (s19c / and
            :op1 (s19j / 建-01
                :ARG0 s19o
                :ARG1 (s19k / 坊)
                :affectee (s19q / 其
                    :refer-person 3rd
                    :refer-number singular)
                :aspect performance)
            :op2 (s19l / 立-01
                :ARG0 s19o
                :ARG1 (s19m / 碑)
                :aspect performance))
        :temporal (s19e / 时期
            :mod (s19h / 政府
                :mod (s19i / 北洋)))
        :aspect performance)
    :op2 (s19n / 撰-00
        :actor (s19p / 官员
            :mod (s19s / 地方))
        :undergoer (s19u / 碑文)
        :mod (s19v / 亦)
        :mod (s19w / 会)
        :mod (s19d / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20h / have-example-91
    :ARG1 (s20i / implicit-predicate)
    :ARG2 (s20x / 撰写-01
        :ARG0 (s20p / individual-person
            :name (s20n / name :op1 "黄绶")
            :ARG1-of (s20r / have-org-role-92
                :ARG2 (s20o / organization
                    :name (s20n2 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20j / 检察长)))
        :ARG1 (s20b / 碑文)
        :affectee (s20w / individual-person
            :name (s20n3 / name :op1 "牛萧福贞")
            :mod (s20k / 寡妇
                :actor-of (s20d / 惨死-00
                    :place (s20c / city
                        :name (s20n4 / name :op1 "成都"))
                    :aspect performance)))
        :temporal (s20e / date-entity :era 民国 :year 十三 :month 十一)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21y / 有-03
        :ARG0 (s21d / 地区
            :mod (s21t / 台金))
        :ARG1 (s21p / 牌坊
            :mod (s21m / 贞孝)
            :mod (s21m2 / 节烈)
            :quant 10
            :unit (s21u / 座)
            :mod (s21l / 至少))
        :aspect state)
    :op2 (s21z / 列为-01
        :ARG1 (s21k / 节孝坊
            :mod (s21q / 其中)
            :mod (s21r / 母
                :mod (s21g / individual-person
                    :name (s21n / name :op1 "邱良功")))
            :ARG0-of (s21w / 位于-01
                :ARG1 (s21c / county
                    :name (s21n2 / name :op1 "金门县"))
                :aspect state))
        :ARG2 (s21j / 古迹
            :mod (s21i / 国定))
        :mod (s21e / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22m / 贞孝)
        :mod (s22m2 / 节烈)
        :mod (s22o / 其他)
        :ARG0-of (s22y / 有名-01
            :aspect state))
    :ARG1 (s22a / and
        :op1 (s22f / 贞孝坊
            :mod (s22l / 林氏)
            :ARG0-of (s22w / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22n / name :op1 "大甲区")
                    :part-of (s22c / city
                        :name (s22n2 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22g / 节孝坊
            :mod (s22h / 黄氏)
            :ARG0-of (s22x / 位于-01
                :ARG1 (s22k / park
                    :name (s22n3 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22e / city
                        :name (s22n4 / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and-contrast
    :op1 (s23x / 有-03
        :ARG0 (s23c / city
            :name (s23n / name :op1 "厦门市")
            :part-of (s23p / province
                :name (s23n2 / name :op1 "福建省")))
        :ARG1 (s23b / 牌坊
            :mod (s23m / 贞孝)
            :mod (s23m2 / 节烈)
            :quant 11
            :unit (s23u / 座)
            :mod (s23t / 总共))
        :temporal (s23w / 现在)
        :mod (s23h / 还)
        :aspect state)
    :op2 (s23y / 有-03
        :ARG0 (s23q / province
            :name (s23n3 / name :op1 "湖南省"))
        :ARG1 (s23z / 牌坊
            :quant 1
            :unit (s23v / 座)
            :mod (s23l / 至少))
        :mod (s23k / 则)
        :aspect state)
    :source (s23r / 报道-01
        :ARG0 (s23j / newspaper
            :name (s23n4 / name :op1 "厦门" :op2 "晚报"))
        :temporal (s23d / date-entity :year 2013)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24m / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24j / 贞节))
            :ARG1 (s24f / 自由
                :possessor-of (s24w / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24z / 糟粕
                :possessor-of (s24k / 社会
                    :mod (s24l / 封建)))
            :aspect state))
    :mod (s24u / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25m / 现代))
    :mod (s25y / 亦)
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25g / 工具
                :instrument-of (s25h / 炫耀-01
                    :ARG0 (s25f / 人家
                        :mod (s25d / 大户)
                        :mod (s25e / 富有))
                    :ARG1 (s25t / 地位
                        :mod (s25v / 显赫)
                        :possessor-of (s25q / 其
                            :refer-person 3rd
                            :refer-number singular))
                    :aspect activity))
            :mod (s25s / 其实)
            :aspect state)
        :op2 (s25k / 关怀-01
            :polarity -
            :ARG0 s25f
            :ARG1 (s25w / 妇女
                :mod (s25n / 守节))
            :mod (s25z / 真正)
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2d)
               (document-creation-time :overlap s3i)
               (document-creation-time :overlap s3k)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3y)
               (document-creation-time :overlap s4q)
               (document-creation-time :overlap s4t)
               (document-creation-time :before s5x)
               (document-creation-time :before s5r)
               (document-creation-time :before s5m)
               (document-creation-time :before s5g)
               (document-creation-time :before s5f)
               (document-creation-time :before s6x)
               (document-creation-time :before s7i)
               (document-creation-time :before s7b)
               (document-creation-time :before s7x)
               (document-creation-time :before s7e)
               (document-creation-time :before s8s)
               (document-creation-time :before s8a)
               (document-creation-time :before s8y)
               (document-creation-time :before s8f)
               (document-creation-time :before s8t)
               (document-creation-time :before s9x)
               (s9x :before s9j)
               (document-creation-time :before s10z)
               (document-creation-time :before s10d)
               (document-creation-time :before s11x)
               (s11x :before s11e)
               (document-creation-time :before s12d)
               (s12d :contained s12k)
               (s12d :contained s12f)
               (document-creation-time :before s13y)
               (s13y :contained s13j)
               (document-creation-time :overlap s13w)
               (document-creation-time :before s14f)
               (document-creation-time :before s14k)
               (document-creation-time :before s14t)
               (document-creation-time :overlap s15t)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15i2)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16c)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16t)
               (document-creation-time :overlap s17x)
               (document-creation-time :overlap s17d)
               (document-creation-time :overlap s17z)
               (document-creation-time :before s18k)
               (document-creation-time :before s18b)
               (s18b :before s18q)
               (document-creation-time :before s18x)
               (s18x :before s18s)
               (s18k :before s18b)
               (s18b :before s18x)
               (document-creation-time :before s19x)
               (document-creation-time :before s19j)
               (document-creation-time :before s19l)
               (document-creation-time :before s19n)
               (document-creation-time :before s20d)
               (document-creation-time :before s20e)
               (s20e :contained s20x)
               (document-creation-time :overlap s21y)
               (document-creation-time :overlap s21z)
               (document-creation-time :overlap s21w)
               (document-creation-time :overlap s22b)
               (document-creation-time :overlap s22w)
               (document-creation-time :overlap s22x)
               (document-creation-time :overlap s22y)
               (document-creation-time :overlap s23x)
               (document-creation-time :overlap s23y)
               (document-creation-time :before s23d)
               (s23d :contained s23r)
               (document-creation-time :overlap s24r)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s24i)
               (document-creation-time :overlap s25r)
               (document-creation-time :overlap s25i)
               (document-creation-time :overlap s25k)
               (document-creation-time :overlap s25h))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3b)
            (author :full-affirmative s3y)
            (author :full-affirmative s4q)
            (author :full-negative s4t)
            (author :full-affirmative s5x)
            (author :full-affirmative s5r)
            (author :full-affirmative s5m)
            (author :full-affirmative s5g)
            (author :full-affirmative s5f)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7e)
            (author :full-affirmative s8s)
            (author :full-negative s8a)
            (author :full-affirmative s8y)
            (author :full-affirmative s8f)
            (author :full-affirmative s8t)
            (author :full-affirmative s9x)
            (author :full-affirmative s9j)
            (author :full-affirmative s10z)
            (author :full-affirmative s10d)
            (author :full-affirmative s10y)
            (author :full-affirmative s11x)
            (author :full-affirmative s11e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-negative s15t)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :full-affirmative s16c)
            (author :neutral-affirmative s16j)
            (author :full-affirmative s16t)
            (author :full-affirmative s17x)
            (author :full-affirmative s17d)
            (author :full-affirmative s17z)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18q)
            (author :full-affirmative s18x)
            (author :full-affirmative s18s)
            (author :full-affirmative s19x)
            (author :full-affirmative s19j)
            (author :full-affirmative s19l)
            (author :full-affirmative s19n)
            (author :full-affirmative s20x)
            (author :full-affirmative s20d)
            (author :full-affirmative s21y)
            (author :full-affirmative s21z)
            (author :full-affirmative s21w)
            (author :full-affirmative s22b)
            (author :full-affirmative s22w)
            (author :full-affirmative s22x)
            (author :full-affirmative s22y)
            (author :full-affirmative s23x)
            (author :full-affirmative s23y)
            (author :full-affirmative s23r)
            (author :full-affirmative s24r)
            (author :full-affirmative s24b)
            (author :full-affirmative s24i)
            (author :full-affirmative s25r)
            (author :full-affirmative s25i)
            (author :full-affirmative s25h)
            (author :full-negative s25k))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s12b :same-entity s13p)
            (s13p :same-entity s14p)
            (s2z :same-entity s5z)
            (s7d :same-entity s8d)
            (s9z :same-entity s11z)
            (s21k :subset-of s21p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1m1 / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1q / 牌坊
            :quant (s1q1 / 一)
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :era (s1e / 古代)
            :mod (s1w / 文化)
            :place (s1k / country
                :name (s1n / name :op1 "中国")))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m1 / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :aspect state))
    :cause (s2z / 制度
        :mod (s2g / 贞节)
        :mod (s2j / 旌表)
        :place (s2s / 社会
            :mod (s2f / 封建)
            :place (s2k / country
                :name (s2n / name :op1 "中国"))))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3x / have-cause-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m1 / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :ARG1-of (s3u / 用于-01
                :ARG2 (s3b / 表扬-01
                    :ARG1 (s3a / 行为
                        :actor (s3f / 女性)
                        :mod (s3an / and
                            :op1 (s3s1 / 守节)
                            :op2 (s3s2 / 守孝)))
                    :aspect state)
                :aspect state))
        :mod (s3z / 则)
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3o / 社会
            :place (s3c / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3w / and
            :op1 (s3g / 贞操
                :mod (s3f2 / 妇女))
            :op2 (s3h / 孝义))
        :era (s3e / 时代
            :mod (s3ff / 封建))
        :degree (s3d / 非常)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4x / have-cause-91
    :ARG1 (s4q / 区分-01
        :ARG0 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG1 (s4t / 牌坊
            :mod (s4a / and
                :op1 (s4a1 / 贞节)
                :op2 (s4a2 / 贞寿)
                :op3 (s4a3 / 贞烈)
                :op4 (s4a4 / 节孝)
                :op5 (s4a5 / 节烈)
                :mod (s4dg / 等)))
        :mod (s4y / 亦)
        :mod (s4h / 会)
        :aspect state)
    :ARG2 (s4d / 同-01
        :polarity -
        :ARG0 (s4s / 事迹
            :mod (s4l / 生平)
            :possessor-of (s4r / 人士
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)
                :quant (s4k / 每)
                :unit (s4u / 个)))
        :mod (s4j / 均)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and-contrast
    :op1 (s5b / but-91
        :ARG1 (s5e / 存在-01
            :ARG1 (s5z / 制度
                :mod (s5j / 旌表)
                :mod (s5g / 贞节))
            :temporal (s5q / 早于
                :op1 (s5qin / 秦代))
            :mod (s5y / 就)
            :mod (s5ya / 已经)
            :aspect state)
        :ARG2 (s5t / 追溯-02
            :ARG0 (s5r / 记载-01
                :ARG1 (s5p / 牌坊
                    :mod (s5m1 / 贞孝)
                    :mod (s5m2 / 节烈))
                :ARG1-of (s5d / have-degree-91
                    :ARG2 (s5zao / 早)
                    :ARG3 (s5zui / 最))
                :mod (s5v / 有关)
                :aspect performance)
            :ARG1 (s5ming / 明代)
            :mod (s5ze / 则)
            :aspect performance))
    :op2 (s5w / 保证-01
        :ARG0 (s5fa / 法制)
        :ARG1 (s5p2 / 牌坊
            :mod (s5m3 / 贞孝)
            :mod (s5m4 / 节烈))
        :temporal (s5nj / 年间
            :mod (s5mm / 明代))
        :mod (s5yi / 亦)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :temporal (s6t / 二代
        :mod (s6mq / 明清))
    :place (s6ge / 各地
        :part (s6c / country
            :name (s6n / name :op1 "中国")))
    :manner (s6d / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局
            :mod (s7gv / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7x / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m1 / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect performance)
        :temporal (s7e / 清代)
        :aspect performance)
    :ARG2 (s7o / 一种
        :mod (s7w / 其中)
        :mod (s7f / 方法
            :quant (s7q / 三)
            :unit (s7u / 种)
            :ARG1-of (s7bi / 表扬-01
                :ARG0 (s7ch / 朝廷)
                :ARG1 (s7j / 旌表
                    :mod (s7ze / 贞节))
                :aspect state)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / have-cause-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8g / 当局
            :mod (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8ge / 各地
            :part (s8c / country
                :name (s8cn / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8d / 达不到-00
        :actor s8g
        :undergoer (s8y / 效果
            :mod (s8z / 彰显-01
                :ARG1 (s8a / and
                    :op1 (s8a1 / 守节)
                    :op2 (s8a2 / 守孝))
                :aspect state))
        :cause (s8l / 有限-01
            :ARG0 (s8n / 数目
                :mod (s8yl / 银两
                    :ARG1-of (s8b / 拨发-01
                        :purpose (s8bu / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect performance)
                        :aspect performance)))
            :aspect state)
        :mod (s8zh / 最后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9s / 实行-01
    :ARG0 (s9g / 政府
        :mod (s9b / 北洋))
    :ARG1 (s9j / 旌表
        :mod (s9z / 贞节))
    :mod (s9r / 仍)
    :temporal (s9e / 建立-01
        :ARG1 (s9c / country
            :name (s9n / name :op1 "中华民国"))
        :mod (s9h / 后)
        :aspect performance)
    :aspect activity)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10z / 遭到-01
        :ARG0 (s10x / 习惯
            :mod (s10f / 风俗)
            :ARG0-of (s10y / 要求-02
                :ARG1 (s10w / 女性)
                :ARG2 (s10h / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10zj / 贞节)
                    :aspect state)
                :aspect state))
        :ARG1 (s10ch / 冲击-01
            :ARG1 s10x
            :aspect performance)
        :cause (s10la / 倡议
            :ARG1-of (s10in / 引发-01
                :ARG0 (s10m / 运动
                    :mod (s10xw / 新文化))
                :aspect performance)
            :mod (s10a / and
                :op1 (s10j / 解放
                    :mod (s10nv / 女性))
                :op2 (s10p / 平等
                    :mod (s10nn / 男女))))
        :temporal (s10bj / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11f / 废除-01
    :ARG1 (s11z / 旌表
        :mod (s11g / 贞节))
    :temporal (s11e / 执政-01
        :ARG0 (s11o / government-organization
            :name (s11n / name :op1 "国民政府"))
        :mod (s11h / 后)
        :aspect state)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 考查-01
        :ARG0 (s12o / government-organization
            :name (s12n / name :op1 "文物局")
            :part-of (s12x / county
                :name (s12xn / name :op1 "衡阳县")
                :part-of (s12pv / province
                    :name (s12pn / name :op1 "湖南省")
                    :part-of (s12cc / country
                        :name (s12cn / name :op1 "中华" :op2 "人民" :op3 "共和国")))))
        :ARG1 (s12p / 牌坊
            :mod (s12m1 / 贞孝)
            :mod (s12m2 / 节烈)
            :mod (s12ls / 最后)
            :quant (s12q / 一)
            :unit (s12u / 座)
            :mod (s12ex / 现存)
            :mod (s12kz / 考证-01
                :ARG1 (s12t / 时间)
                :mod (s12ke / 可)
                :aspect state)
            :place (s12ch / country
                :name (s12chn / name :op1 "中国")))
        :temporal (s12d / date-entity
            :year 2015)
        :aspect performance)
    :op2 (s12f / 发现-01
        :ARG0 s12o
        :ARG1 s12p
        :temporal s12d
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13w / 位于-01
        :ARG0 (s13p / 牌坊
            :quant (s13q / 这)
            :unit (s13u / 座))
        :ARG1 (s13c / human-settlement
            :name (s13cn / name :op1 "柳树" :op2 "村")
            :part-of (s13z / human-settlement
                :name (s13zn / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (s13g / 该))))
        :aspect state)
    :op2 (s13j / 建-01
        :ARG0 (s13v / 村民
            :mod (s13d1 / 当地))
        :ARG1 s13p
        :affectee (s13l / individual-person
            :name (s13ln / name :op1 "廖黄氏")
            :mod (s13h / 寡妇)
            :mod (s13s / 守节))
        :temporal (s13d / date-entity
            :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and-contrast
    :op1 (s14f / 放-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14p / 牌坊)
        :aspect performance)
    :op2 (s14k / 刻-01
        :ARG1 (s14z / 四字
            :mod (s14e / string-entity :value "节励松筠")
            :ARG1-of (s14t / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14xn / name :op1 "徐世昌")
                    :ARG1-of (s14r / have-org-role-92
                        :ARG2 (s14c / country
                            :name (s14cn / name :op1 "中华民国"))
                        :ARG3 (s14zt / 总统
                            :mod (s14da / 大)
                            :quant (s14o / 第二)
                            :unit (s14ren / 任))))
                :aspect performance))
        :ARG2 s14s
        :mod (s14ze / 则)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15b / but-91
    :ARG1 (s15d / 同-01
        :polarity -
        :ARG0 (s15f / 形式
            :mod (s15j / 建筑))
        :cause (s15g / 地区
            :mod (s15ge / 各))
        :degree (s15l / 略)
        :aspect state)
    :ARG2 (s15a / and-contrast
        :op1 (s15i / identity-91
            :ARG1 s15f
            :ARG2 (s15x / 形式
                :mod (s15p / 牌楼))
            :mod (s15y / 一般)
            :aspect state)
        :op2 (s15i2 / identity-91
            :ARG1 (s15s / thing
                :quant (s15sh / 少数))
            :ARG2 (s15x2 / 形式
                :mod (s15m / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant (s16q / 四)
            :mod (s16d / 大)
            :ARG1-of (s16c / 常用-01
                :place (s16sh / 上面)
                :aspect habitual))
        :ARG2 (s16e / string-entity
            :value "钦旌节孝"
            :mod (s16dg / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16j / 记载-01
            :ARG1 (s16s / 事迹
                :mod (s16f / 节妇)
                :mod (s16x / 相)
                :mod (s16zl / 资料))
            :place (s16qx / 其下)
            :mod (s16k / 可能)
            :aspect state)
        :op2 (s16fu / 附-01
            :ARG1 (s16sj / 诗句
                :mod (s16dl / 对联)
                :mod (s16xg / 相关))
            :place (s16lc / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17c / have-condition-91
    :ARG1 (s17x / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17m / 贞孝节烈))
        :mod (s17b / 必须)
        :mod (s17n / 才能)
        :aspect performance)
    :ARG2 (s17z / 准许-01
        :ARG0 (s17g / 官方)
        :ARG1 s17p
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18k / 掌控-01
        :ARG0 (s18g / 官
            :mod (s18d / 地方))
        :ARG1 (s18c / 程序
            :mod (s18j / 建造))
        :aspect state)
    :op2 (s18s / consecutive
        :op1 (s18b / 报告-01
            :ARG0 s18g
            :ARG2 (s18t / 督抚
                :mod (s18z / 直省))
            :temporal (s18f / 查访-01
                :ARG0 s18g
                :mod (s18h / 后)
                :aspect performance)
            :aspect performance)
        :op2 (s18q / 奏请-00
            :actor s18g
            :undergoer (s18x / 旌表)
            :temporal (s18r / 上报-01
                :ARG0 s18g
                :ARG2 (s18l / organization
                    :name (s18ln / name :op1 "礼部"))
                :aspect performance)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19y / 允许-01
        :ARG0 (s19g / 政府)
        :ARG1 (s19r / and
            :op1 (s19p / 人
                :ARG1-of (s19b / 褒扬-01
                    :aspect performance)
                :mod (s19x / 旌表)
                :mod (s19z / 贞节))
            :op2 (s19j / 家属)
            :op3 (s19t / 同乡))
        :ARG2 (s19u / and
            :op1 (s19k / 建-01
                :ARG0 s19r
                :ARG1 (s19f / 坊)
                :affectee (s19q / 他
                    :refer-person 3rd
                    :refer-number singular)
                :aspect performance)
            :op2 (s19l / 立-01
                :ARG0 s19r
                :ARG1 (s19bei / 碑)
                :aspect performance))
        :temporal (s19s / 时期
            :mod (s19gv / 政府
                :mod (s19bf / 北洋)))
        :aspect state)
    :op2 (s19c / 撰-00
        :actor (s19o / 官员
            :mod (s19d / 地方))
        :undergoer (s19w / 碑文)
        :mod (s19yi / 亦)
        :mod (s19h / 会)
        :mod (s19qin / 亲)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20h / have-example-91
    :ARG1 (s20ip / implicit-predicate)
    :ARG2 (s20x / 撰写-01
        :ARG0 (s20b / individual-person
            :name (s20bn / name :op1 "黄绶")
            :ARG1-of (s20r / have-org-role-92
                :ARG2 (s20o / 检察厅
                    :mod (s20sc / 四川)
                    :mod (s20g / 高等))
                :ARG3 (s20z / 检察长)))
        :ARG1 (s20w / 碑文)
        :affectee (s20n / individual-person
            :name (s20nn / name :op1 "牛萧福贞")
            :mod (s20k / 寡妇)
            :actor-of (s20s / 惨死-00
                :place (s20c / city
                    :name (s20cn / name :op1 "成都"))
                :aspect performance))
        :temporal (s20d / date-entity
            :calendar 民国
            :year 十三
            :month 十一)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21y / 有-03
        :ARG0 (s21d / 地区
            :mod (s21t / 台金))
        :ARG1 (s21p / 牌坊
            :mod (s21m1 / 贞孝)
            :mod (s21m2 / 节烈)
            :quant 10
            :unit (s21u / 座)
            :mod (s21z / 至少))
        :aspect state)
    :op2 (s21l / 列为-01
        :ARG1 (s21b / building
            :name (s21bn / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :ARG1-of (s21w / 位于-01
                :ARG1 (s21x / county
                    :name (s21xn / name :op1 "金门县"))
                :aspect state)
            :mod (s21q / 其中))
        :ARG2 (s21g / 古迹
            :mod (s21gd / 国定))
        :mod (s21e / 更)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22q / 其他)
        :mod (s22y / 有名)
        :mod (s22m1 / 贞孝)
        :mod (s22m2 / 节烈))
    :ARG1 (s22a / and
        :op1 (s22l / building
            :name (s22ln / name :op1 "林氏" :op2 "贞孝坊")
            :ARG1-of (s22w / 位于-01
                :ARG1 (s22d / city-district
                    :name (s22dn / name :op1 "大甲区")
                    :part-of (s22c / city
                        :name (s22cn / name :op1 "台中市")))
                :aspect state))
        :op2 (s22h / building
            :name (s22hn / name :op1 "黄氏" :op2 "节孝坊")
            :ARG1-of (s22w2 / 位于-01
                :ARG1 (s22k / park
                    :name (s22kn / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                    :part-of (s22t / city
                        :name (s22tn / name :op1 "台北市")))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / and-contrast
    :op1 (s23y / 有-03
        :ARG0 (s23c / city
            :name (s23cn / name :op1 "厦门市")
            :part-of (s23pv / province
                :name (s23pn / name :op1 "福建省")))
        :ARG1 (s23p / 牌坊
            :mod (s23m1 / 贞孝)
            :mod (s23m2 / 节烈)
            :quant 11
            :unit (s23u / 座)
            :mod (s23z / 总共))
        :temporal (s23x / 现在)
        :mod (s23h / 还)
        :aspect state)
    :op2 (s23y2 / 有-03
        :ARG0 (s23hn / province
            :name (s23hnn / name :op1 "湖南省"))
        :ARG1 (s23p2 / 牌坊
            :quant 1
            :unit (s23u2 / 座)
            :mod (s23z2 / 至少))
        :mod (s23ze / 则)
        :aspect state)
    :source (s23r / 报道
        :temporal (s23d / date-entity
            :year 2013)
        :source (s23n / newspaper
            :name (s23nn / name :op1 "厦门" :op2 "晚报"))))

# ::snt 24
# sentence level graph:
(s24r / 认为-01
    :ARG0 (s24s / 社会
        :mod (s24x / 现代))
    :ARG1 (s24a / and
        :op1 (s24b / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24j / 贞节))
            :ARG1 (s24z / 自由
                :possessor-of (s24f / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24c / 糟粕
                :possessor-of (s24sc / 社会
                    :mod (s24fj / 封建)))
            :aspect state))
    :mod (s24pb / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25r / 认为-01
    :ARG0 (s25x / 学者
        :mod (s25xd / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25g / 工具
                :purpose (s25y / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25d / 大户)
                        :mod (s25f / 富有))
                    :ARG1 (s25z / 地位
                        :possessor-of (s25q / 其
                            :refer-person 3rd)
                        :mod (s25xh / 显赫))
                    :aspect activity))
            :mod (s25qs / 其实)
            :aspect state)
        :op2 (s25k / 关怀-01
            :polarity -
            :ARG0 s25h
            :ARG1 (s25w / 妇女
                :mod (s25s / 守节))
            :mod (s25zz / 真正)
            :aspect state))
    :mod (s25yi / 亦)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2d)
               (document-creation-time :overlap s3i)
               (document-creation-time :before s3k)
               (document-creation-time :overlap s3u)
               (s3u :overlap s3b)
               (document-creation-time :overlap s4q)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4b)
               (document-creation-time :before s5e)
               (document-creation-time :before s5t)
               (document-creation-time :before s5r)
               (document-creation-time :before s5w)
               (document-creation-time :before s6x)
               (document-creation-time :before s7b)
               (s7b :after s7x)
               (document-creation-time :before s7i)
               (document-creation-time :before s7bi)
               (document-creation-time :before s8s)
               (document-creation-time :before s8d)
               (s8d :overlap s8l)
               (s8d :overlap s8z)
               (s8l :overlap s8b)
               (s8b :after s8bu)
               (document-creation-time :before s9s)
               (s9s :before s9e)
               (document-creation-time :before s10z)
               (s10z :overlap s10ch)
               (s10z :before s10in)
               (s10z :overlap s10y)
               (s10y :overlap s10h)
               (document-creation-time :before s11f)
               (s11f :before s11e)
               (document-creation-time :before s12d)
               (s12d :contained s12k)
               (s12d :contained s12f)
               (s12k :before s12f)
               (document-creation-time :overlap s12kz)
               (document-creation-time :overlap s13w)
               (document-creation-time :before s13d)
               (s13d :contained s13j)
               (document-creation-time :before s14f)
               (s14f :overlap s14k)
               (s14k :after s14t)
               (document-creation-time :overlap s15d)
               (document-creation-time :overlap s15i)
               (document-creation-time :overlap s15i2)
               (document-creation-time :overlap s16i)
               (document-creation-time :overlap s16c)
               (document-creation-time :overlap s16j)
               (document-creation-time :overlap s16fu)
               (document-creation-time :overlap s17x)
               (s17x :after s17z)
               (document-creation-time :before s18k)
               (document-creation-time :before s18b)
               (s18b :after s18f)
               (document-creation-time :before s18q)
               (s18q :after s18r)
               (s18b :before s18q)
               (document-creation-time :before s19y)
               (s19y :before s19k)
               (s19y :before s19l)
               (document-creation-time :before s19b)
               (document-creation-time :before s19c)
               (document-creation-time :before s20d)
               (s20d :contained s20x)
               (document-creation-time :before s20x)
               (s20x :after s20s)
               (document-creation-time :overlap s21y)
               (document-creation-time :overlap s21l)
               (document-creation-time :overlap s21w)
               (document-creation-time :overlap s22b)
               (document-creation-time :overlap s22w)
               (document-creation-time :overlap s22w2)
               (document-creation-time :before s23d)
               (s23d :contained s23r)
               (document-creation-time :overlap s23x)
               (s23x :overlap s23y)
               (s23x :overlap s23y2)
               (document-creation-time :overlap s24r)
               (s24r :overlap s24b)
               (s24r :overlap s24i)
               (document-creation-time :overlap s25r)
               (s25r :overlap s25i)
               (s25r :overlap s25y)
               (s25r :overlap s25k))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3i)
            (author :full-affirmative s3k)
            (author :full-affirmative s3u)
            (author :full-affirmative s3b)
            (author :full-affirmative s4q)
            (author :full-affirmative s4d)
            (author :full-affirmative s4b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s6x)
            (author :full-affirmative s7i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7x)
            (author :full-affirmative s7bi)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8l)
            (author :full-affirmative s8z)
            (author :full-affirmative s8b)
            (author :full-affirmative s8bu)
            (author :full-affirmative s9s)
            (author :full-affirmative s9e)
            (author :full-affirmative s10z)
            (author :full-affirmative s10ch)
            (author :full-affirmative s10in)
            (author :full-affirmative s10y)
            (author :full-affirmative s10h)
            (author :full-affirmative s11f)
            (author :full-affirmative s11e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12f)
            (author :full-affirmative s12kz)
            (author :full-affirmative s13w)
            (author :full-affirmative s13j)
            (author :full-affirmative s14f)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s15d)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s16i)
            (author :full-affirmative s16c)
            (author :partial-affirmative s16j)
            (author :full-affirmative s16fu)
            (author :full-affirmative s17x)
            (author :full-affirmative s17z)
            (author :full-affirmative s18k)
            (author :full-affirmative s18b)
            (author :full-affirmative s18f)
            (author :full-affirmative s18q)
            (author :full-affirmative s18r)
            (author :full-affirmative s19y)
            (author :full-affirmative s19b)
            (author :full-affirmative s19k)
            (author :full-affirmative s19l)
            (author :full-affirmative s19c)
            (author :full-affirmative s20x)
            (author :full-affirmative s20s)
            (author :full-affirmative s21y)
            (author :full-affirmative s21l)
            (author :full-affirmative s21w)
            (author :full-affirmative s22b)
            (author :full-affirmative s22w)
            (author :full-affirmative s22w2)
            (author :full-affirmative s23y)
            (author :full-affirmative s23y2)
            (author :full-affirmative s23r)
            (author :full-affirmative s24r)
            (s24r :full-affirmative s24b)
            (s24r :full-affirmative s24i)
            (author :full-affirmative s25r)
            (s25r :full-affirmative s25i)
            (s25r :full-affirmative s25y)
            (s25r :full-negative s25k))
    :coref ((s1p :same-entity s2p)
            (s1p :same-entity s3p)
            (s1p :same-entity s4p)
            (s1p :same-entity s5p)
            (s1p :same-entity s5p2)
            (s1p :same-entity s6p)
            (s1p :same-entity s7p)
            (s2z :same-entity s5z)
            (s2s :same-entity s3o)
            (s2s :same-entity s24sc)
            (s9j :same-entity s11z)
            (s12p :same-entity s13p)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 旌表 :mod 贞节
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :ARG0 制度; 制度 :mod 贞节; 衍生-01 :aspect state; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节; and :op2 守孝; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-00 :theme 奖励; 用于-00; 用于-00 :purpose 表扬-01; 行为 :actor 女性; 行为 :mod 守节; 行为 :mod 守孝; 表扬-01 :aspect state; 用于-00 :aspect state; identity-91 :mod 则 ... (5 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: and :op6 等; 等; 区分-01 :mod 会; 会; 区分-01 :aspect state; have-cause-91 :ARG2 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG0 事迹; 同-01 :mod 均; 同-01 :aspect state
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (11 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 and-contrast; and-contrast; and-contrast :op1 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊 ... (26 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :aspect performance
  you have, the gold does not: 兴建-01 :aspect activity
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular; 一种 :domain 方法 ... (4 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; identity-91 :ARG2 方法; 方法 :quant 三; 三; 方法 :unit 种; 种 ... (5 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01 :mod 彰显-01; 彰显-01 ... (3 more)
  you have, the gold does not: 当局 :mod 清代; 设立-01 :place 各地; 各地; 各地 :part country; have-cause-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 效果 :mod 彰显-00; 彰显-00; 彰显-00 :undergoer and; 彰显-00 :aspect state; 达到-01 :cause 有限-01; 建-01 :aspect performance; 达到-01 :mod 最后; 达到-01 :aspect state
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 建立-01 :ARG0 country
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 建立-01 :ARG1 country
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 要求-02 :aspect performance; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and; and; and :op1 平等-01; 平等-01 ... (4 more)
  you have, the gold does not: 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 要求-02 :aspect state; 遭到-01 :cause 倡议; 倡议; 倡议 :mod and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; 引发-01 :ARG1 倡议; 遭到-01 :mod 即 ... (2 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 执政-01 :ARG0 国民政府; 国民政府
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 执政-01 :ARG0 government-organization
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; government-organization; government-organization :name name; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; 发现-01 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod and; and; and :op1 现存-01 ... (7 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 organization; organization; organization :name name; name :op1 "文物局"; county :part organization; county; county :name name; name; name :op1 "衡阳县"; province :part county; province; province :name name ... (28 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (3 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement; 县; 县 :mod 该 ... (6 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (9 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; and-contrast :op2 刻-01; 刻-01 :ARG1 字; 字; 字 :quant 4; 字 :mod string-entity; string-entity; string-entity :value "节励 松筠"; 题写-01 :ARG1 字 ... (11 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 因应-01 :aspect state; contrast-01 :ARG2 and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91; 形式 :mod 少数; contrast-01 :aspect state
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 同-01 :cause 因应-00; 因应-00; 因应-00 :undergoer 地区; but-91 :ARG2 and-contrast; and-contrast :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and-contrast :op2 identity-91; identity-91 :mod 则; 则
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01; 记载-01 :ARG1 and ... (15 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 常用-01 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦 旌 节 孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 资料; 事迹 :mod 相; 相 ... (12 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; 兴建-01 :mod 必须; have-condition-91 :ARG2 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 查访-01 :ARG0 官; 查访-01 :ARG1 程序; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; name; name :op1 "礼部"; 上报-01 :purpose 奏请-00; 奏请-00 :ARG1 旌表 ... (2 more)
  you have, the gold does not: consecutive :op1 掌控-01; consecutive :op2 报告-01; consecutive :op3 奏请-00; 奏请-00 :actor 官; 奏请-00 :undergoer 旌表; 奏请-00 :temporal 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG2 礼部; 礼部
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01; 建坊-00 :affectee 人 ... (17 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 旌表; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :affectee 其; 其; 其 :refer-person 3rd; 其 :refer-number singular; 建-01 :aspect performance; and :op2 立-01 ... (18 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国; 民国; 民国 :year 十三; 十三; 民国 :month 十一 ... (1 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization; have-org-role-92 :ARG3 检察长; 惨死-00 :actor 寡妇; 惨死-00; 惨死-00 :place city; 惨死-00 :aspect performance; 撰写-01 :temporal date-entity; date-entity; date-entity :era 民国; date-entity :year 十三; date-entity :month 十一
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; exist-91 :aspect state; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :ARG0 牌坊 ... (1 more)
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG0 地区; 有-03 :ARG1 牌坊; 有-03 :aspect state; and :op2 列为-01; 列为-01 :ARG1 节孝坊; 节孝坊; 节孝坊 :mod 其中; 其中; 节孝坊 :mod 母; 母; 母 :mod individual-person; individual-person ... (5 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 牌坊 :mod 有名; 有名; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏"; 贞孝坊 :place district; district; district :name name; city :part district ... (10 more)
  you have, the gold does not: 有名-01 :ARG0 牌坊; 有名-01; 有名-01 :aspect state; 贞孝坊 :mod 林氏; 林氏; 位于-01 :ARG0 贞孝坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; 节孝坊 :mod 黄氏; 黄氏 ... (8 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :ARG1 province; 有-03 :ARG2 牌坊; and-contrast :source 报道; 报道; 报道 :source newspaper; name; and-contrast :year 2013
  you have, the gold does not: 有-03 :ARG0 city; province :part city; 有-03 :ARG1 牌坊; 有-03 :ARG0 province; 有-03 :ARG1 牌坊; 有-03 :mod 则; 则; and-contrast :source 报道-01; 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013; 报道-01 :aspect performance
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 束缚-01 :aspect state; and :op2 identity-91; 社会 :possessor 糟粕; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 其 :possessor 地位; 其; 其 :refer-person 3rd; 其 :refer-number singular; 炫耀-01 :aspect activity; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 建-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)); (有限-01(s8) :after 设立-01(s8)); (author :full-affirmative 设立-01(s8)); (author :full-affirmative 彰显-01(s8)) ... (87 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 看重-01(s3)); (document-creation-time :overlap 表扬-01(s3)); (document-creation-time :overlap 用于-00(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-00(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 同-01(s4)); (author :full-negative 同-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (document-creation-time :before 记载-01(s5)); (document-creation-time :before 保证-01(s5)); (author :full-affirmative 记载-01(s5)); (author :full-affirmative 保证-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)); (document-creation-time :before identity-91(s7)); (author :full-affirmative 兴建-01(s7)); (牌坊(s6) :same-entity 牌坊(s7)); (document-creation-time :before 设立-01(s8)); (document-creation-time :before 达到-01(s8)); (document-creation-time :before 有限-01(s8)); (document-creation-time :before 建-01(s8)) ... (57 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 古代 :place country
  you have, the gold does not: and; and :op1 identity-91; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :place country; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: 旌表 :mod 贞节
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :aspect state; 制度 :mod 贞节; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91 :ARG1 看重-01; 妇女 :possessor and; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 表扬-01 :ARG2 女性; 表扬-01 :aspect performance
  you have, the gold does not: have-cause-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :actor 女性; 表扬-01 :aspect state; 用于-01 :aspect state; identity-91 :mod 则; 则; identity-91 :aspect state ... (2 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 同-00 :polarity -; 同-00 :mod 均; 同-00 :aspect state
  you have, the gold does not: and :mod 等; 等; 区分-01 :mod 会; 会; 区分-01 :aspect state; have-cause-91 :ARG2 同-01; 同-01; 同-01 :polarity -; 同-01 :ARG0 事迹; 同-01 :mod 均; 同-01 :aspect state
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈; 记载 :mod 早 ... (13 more)
  you have, the gold does not: and-contrast; and-contrast :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 秦代; 存在-01 :mod 就; 就; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载-01; 记载-01; 记载-01 :ARG1 牌坊 ... (29 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代
  you have, the gold does not: 兴建-01 :temporal 二代; 二代; 二代 :mod 明清
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 其中 :refer-number non-singular; 一种 :domain 方法; 方法 :quant "三"; 方法 :purpose 表扬-01; 表扬-01 :aspect performance; identity-91 :era 清代
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 拨发-01 :temporal 清代; 拨发-01 :aspect performance; 一种 :mod 方法; 方法 :quant 三; 三; 方法 :unit 种; 种 ... (3 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 建-01 :aspect process; 有限-01 :temporal 最后; consecutive :ARG2 达到-01; 达到-01; 达到-01 :ARG1 效果 ... (4 more)
  you have, the gold does not: 当局 :mod 清代; 设立-01 :place 各地; 各地; 各地 :part country; have-cause-91 :ARG2 达不到-00; 达不到-00; 达不到-00 :actor 当局; 达不到-00 :undergoer 效果; 效果 :mod 彰显-01; 彰显-01 :aspect state; 达不到-00 :cause 有限-01; 建-01 :aspect performance; 达不到-00 :mod 最后; 达不到-00 :aspect state
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 建立-01 :ARG0 country
  you have, the gold does not: 实行-01 :ARG0 政府; 政府; 政府 :mod 北洋; 建立-01 :ARG1 country
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 要求-02 :aspect performance; 遭到-01 :cause and; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and; and; and :op1 平等-01; 平等-01 ... (4 more)
  you have, the gold does not: 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 要求-02 :aspect state; 遭到-01 :cause 倡议; 倡议; 引发-01 :ARG1 倡议; 倡议 :mod and; and :op1 解放; 解放; 解放 :mod 女性; and :op2 平等; 平等; 平等 :mod 男女; 遭到-01 :temporal 不久
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance
  you have, the gold does not: 执政-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; name :op4 "湖南省"; name :op5 "衡阳县"; name :op6 "文物局"; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国; 中国 ... (4 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; name :op1 "文物局"; county :part government-organization; county; county :name name; name; name :op1 "衡阳县"; province :part county; province; province :name name; name; name :op1 "湖南省" ... (24 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县"; county :quant 该 ... (4 more)
  you have, the gold does not: and :op1 位于-01; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement; 县; 县 :mod 该 ... (7 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: and; and :op1 放上-01; 放上-01; 放上-01 :ARG1 石匾; 放上-01 :aspect performance; 放上-01 :place 牌坊; 牌坊 :direction 上; 上; and :op2 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country ... (7 more)
  you have, the gold does not: and-contrast; and-contrast :op1 放-01; 放-01; 放-01 :ARG1 石匾; 放-01 :ARG2 牌坊; 放-01 :aspect performance; and-contrast :op2 刻-01; 四字 :mod string-entity; string-entity; string-entity :value "节励松筠"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 country; have-org-role-92 :ARG3 总统 ... (8 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast; and-contrast :ARG1 identity-91; identity-91 :ARG1 一般; 形式 :mod 一般; and-contrast :ARG2 identity-91 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 同-01; 同-01 :cause 地区; 地区 :mod 各; 同-01 :degree 略; 略; but-91 :ARG2 and-contrast; and-contrast :op1 identity-91; identity-91 :ARG1 形式; identity-91 :mod 一般; and-contrast :op2 identity-91; identity-91 :ARG1 thing; thing; thing :quant 少数
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面; and :ARG2 or; or :ARG1 记载-01; 记载-01 :ARG1 and; and; and :op1 事迹 ... (14 more)
  you have, the gold does not: and :op1 identity-91; 常用-01 :place 上面; identity-91 :ARG2 string-entity; string-entity; string-entity :value "钦旌节孝"; string-entity :mod 等; 等; and :op2 or; or :op1 记载-01; 记载-01 :ARG1 事迹; 事迹 :mod 节妇; 事迹 :mod 相; 相; 事迹 :mod 资料 ... (9 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :ARG1 准许-01; 得到-01; 得到-01 :aspect performance; 得到-01 :mod 必须
  you have, the gold does not: have-condition-91; have-condition-91 :ARG1 兴建-01; 兴建-01 :mod 必须; have-condition-91 :ARG2 准许-01; 准许-01 :ARG0 官方; 官方; 准许-01 :ARG1 牌坊
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 查访-01 :ARG1 程序; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization; government-organization; government-organization :name name; 上报-01 :purpose 奏请-00; 奏请-00 :ARG1 旌表; 上报-01 :mod 在; 在
  you have, the gold does not: and; and :op1 掌控-01; and :op2 consecutive; consecutive :op1 报告-01; consecutive :op2 奏请-00; 奏请-00 :actor 官; 奏请-00 :undergoer 旌表; 奏请-00 :temporal 上报-01; 上报-01 :ARG0 官; 上报-01 :ARG2 organization; organization; organization :name name
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表 :mod 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01 ... (16 more)
  you have, the gold does not: and :op1 允许-01; 人 :mod 旌表; 人 :mod 贞节; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :affectee 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 建-01 :aspect performance ... (17 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; name :op1 "四川"; name :op2 "高等"; name :op3 "检察厅"; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :place city; name ... (7 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 检察厅; 检察厅; 检察厅 :mod 四川; 四川; 检察厅 :mod 高等; 高等; have-org-role-92 :ARG3 检察长; 惨死-00 :actor individual-person; 惨死-00; 惨死-00 :place city; 惨死-00 :aspect performance; 撰写-01 :temporal date-entity ... (4 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91; exist-91 :ARG0 地区; 地区 :direction 内; 内; exist-91 :ARG1 牌坊; exist-91 :aspect state; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊; name :op1 "金门"
  you have, the gold does not: and :op1 有-03; 有-03; 有-03 :ARG0 地区; 有-03 :ARG1 牌坊; 有-03 :aspect state; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; 位于-01 :ARG1 building; name :op1 "金门县"; building :mod 其中; 其中; 列为-01 :mod 更 ... (1 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (8 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG1 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (9 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :ARG1 province; 有-03 :ARG2 牌坊; name; and-contrast :year 2013
  you have, the gold does not: 有-03 :ARG0 city; province :part city; 有-03 :ARG1 牌坊; 有-03 :ARG0 province; 有-03 :ARG1 牌坊; 有-03 :mod 则; 则; 报道 :temporal date-entity; date-entity; date-entity :year 2013
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: and :ARG1 and; and; and :ARG1 束缚-01; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建
  you have, the gold does not: and :op1 束缚-01; 束缚-01 :aspect state; and :op2 identity-91; 社会 :possessor 糟粕; 社会 :mod 封建
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; and-contrast :ARG2 关怀-01; 关怀-01 :mod 并未; 并未; 进行-01 :ARG1 关怀-01; 进行-01; 关怀-01 :aspect process; and-contrast :topic 贞节牌坊
  you have, the gold does not: 认为-01 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 其 :possessor 地位; 其; 其 :refer-person 3rd; 炫耀-01 :aspect activity; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 关怀-01 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 同-00(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (author :full-affirmative 得到-01(s5)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (author :full-affirmative 银两(s7)); (document-creation-time :before 拨发-01(s8)); (拨发-01(s8) :after 有限-01(s8)); (拨发-01(s8) :after 达到-01(s8)); (达到-01(s8) :depends-on 彰显-01(s8)); (有限-01(s8) :after 设立-01(s8)); (author :full-affirmative 设立-01(s8)); (author :full-affirmative 达到-01(s8)); (document-creation-time :before 旌表(s9)); (建立-01(s9) :after 实行-01(s9)); (制度(s2) :same-entity 旌表(s9)); (document-creation-time :before 冲击-01(s10)) ... (90 more)
  you have, the gold does not: (author :full-affirmative identity-91(s1)); (document-creation-time :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (document-creation-time :overlap 用于-01(s3)); (用于-01(s3) :overlap 表扬-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (社会(s2) :same-entity 社会(s3)); (document-creation-time :overlap 同-01(s4)); (同-01(s4) :overlap 表扬-01(s4)); (author :full-affirmative 同-01(s4)); (author :full-affirmative 表扬-01(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before 追溯-02(s5)); (document-creation-time :before 记载-01(s5)); (document-creation-time :before 保证-01(s5)); (author :full-affirmative 记载-01(s5)); (author :full-affirmative 保证-01(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (document-creation-time :before identity-91(s7)); (author :full-affirmative 兴建-01(s7)); (document-creation-time :before 设立-01(s8)); (document-creation-time :before 达不到-00(s8)); (达不到-00(s8) :overlap 有限-01(s8)); (达不到-00(s8) :overlap 彰显-01(s8)); (有限-01(s8) :overlap 拨发-01(s8)); (author :full-affirmative 达不到-00(s8)) ... (68 more)

## Practice document 2 (zh-t0012)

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
        :theme (s1d / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "DSE"))
        :temporal (s1j / 今日)
        :temporal (s1de / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / 考生
            :quant (s1q / 一)
            :unit (s1u / 位)
            :refer-number singular
            :mod (s1wk / 维基人)
            :ARG0-of (s1c / 参加-01
                :ARG1 (s1d2 / event
                    :name (s1n3 / name :op1 "DSE"))
                :frequency 2
                :aspect state))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 (s1h / 他 :refer-person 3rd :refer-number singular)
        :ARG1 (s1b / but-91
            :ARG1 (s1g / 大-01
                :ARG0 (s1y / 压力
                    :cause (s1r / 重考-00
                        :actor s1h
                        :theme (s1d3 / event
                            :name (s1n4 / name :op1 "DSE"))
                        :aspect activity))
                :affectee (s1h2 / 其 :refer-person 3rd :refer-number singular)
                :degree (s1dg / 很)
                :aspect state)
            :ARG2 (s1j2 / 坚定-01
                :ARG1 (s1m / 目标
                    :possessor-of (s1h3 / 其 :refer-person 3rd :refer-number singular)
                    :topic (s1e / 考入-00
                        :actor s1h3
                        :goal (s1u2 / university
                            :name (s1n5 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :degree (s1dd / 愈发)
                :mod (s1o / 只)
                :temporal (s1i / 推移-01
                    :ARG0 (s1sj / 时间)
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2e / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2hm / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2b / and
        :op1 (s2f / 发挥-01
            :ARG0 (s2h / 他 :refer-person 3rd :refer-number singular)
            :ARG1 (s2k / 科 :quant (s2o / 一))
            :manner (s2sc / 失常)
            :place (s2d / event
                :name (s2n3 / name :op1 "DSE")
                :temporal (s2l / 去年))
            :aspect performance)
        :op2 (s2r / 入读-01
            :ARG0 s2h
            :ARG1 (s2u / university
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2h
                    :aspect state))
            :mod (s2wf / 无法)
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2h
            :ARG1 (s2z / 专业
                :quant (s2q1 / 一)
                :unit (s2un / 个)
                :part-of (s2u2 / university
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2g / 感兴趣-01
                    :ARG0 s2h
                    :polarity -
                    :mod (s2gb / 并)
                    :aspect state))
            :mod (s2nn / 只能)
            :aspect performance)
        :op4 (s2t / 感到-01
            :ARG0 s2h
            :ARG1 (s2pk / 痛苦-01
                :ARG0 s2h
                :ARG1 (s2c / 此)
                :degree (s2dg / 十分)
                :aspect state)
            :aspect state)
        :op5 (s2xd / 下定-01
            :ARG0 s2h
            :ARG1 (s2j / 决心
                :topic (s2a2 / and
                    :op1 (s2q2 / 退学-01
                        :ARG0 s2h
                        :aspect performance)
                    :op2 (s2cx / 重考-00
                        :actor s2h
                        :theme (s2d2 / event
                            :name (s2n6 / name :op1 "DSE"))
                        :aspect activity)))
            :mod (s2zh / 最后)
            :temporal (s2af / 后
                :op1 (s2tq / temporal-quantity
                    :quant 1
                    :unit (s2m / 月)
                    :temporal (s2ru / 入学-00
                        :actor s2h
                        :aspect performance)))
            :aspect performance)
    :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / consecutive
    :op1 (s3z / 直言-01
        :ARG0 (s3p / individual-person
            :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / 这)
                :ARG2 (s3d / 决定-01
                    :quant (s3q / 一)
                    :unit (s3u / 个)
                    :mod (s3pk / 痛苦-01 :aspect state))
                :aspect state)
            :ARG2 (s3k / 痛苦-01
                :ARG0 (s3h / 他 :refer-person 3rd :refer-number singular)
                :degree (s3dg / 更)
                :cause (s3r / 读-01
                    :ARG0 s3h
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3l / 喜欢-01
                            :ARG0 s3h
                            :polarity -
                            :aspect state))
                    :place (s3s / 学校
                        :ARG1-of (s3l2 / 喜欢-01
                            :ARG0 s3h
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3h
        :ARG1 (s3d2 / 队伍
            :mod (s3ks / 考生
                :mod (s3ds / DSE)))
        :mod (s3cx / 重新)
        :temporal (s3t2 / date-entity :month 10)
        :temporal (s3w / 退-01
            :ARG1 (s3sq / 暑气)
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a0 / and
    :op1 (s4e / 表示-01
        :ARG0 (s4a / individual-person
            :name (s4n / name :op1 "阿耀"))
        :temporal (s4t / 提到-01
            :ARG0 s4a
            :ARG1 (s4r / 原因
                :topic (s4c / 坚持-01
                    :ARG0 s4a
                    :aspect activity))
            :aspect performance)
        :ARG1 (s4b / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4p / 人
                    :quant (s4ql / 许多)
                    :mod (s4o / or
                        :op1 (s4tx / 同学
                            :temporal (s4sh / 时
                                :op1 (s4cd / university
                                    :name (s4n2 / name :op1 "城大"))))
                        :op2 (s4py / 朋友
                            :place (s4zd / university
                                :name (s4n3 / name :op1 "中大")))))
                :ARG1 (s4an2 / and
                    :op1 (s4en / 鼓励-01
                        :mod (s4md / 莫大)
                        :aspect performance)
                    :op2 (s4su / 支持-01
                        :aspect performance))
                :ARG2 (s4h / 他 :refer-person 3rd :refer-number singular)
                :mod (s4du / 都)
                :aspect performance)
            :ARG2 (s4fe / 感到-01
                :ARG0 (s4tc / 老师
                    :quant (s4yx / 一些)
                    :era (s4er / 时代 :mod (s4zx / 中学)))
                :ARG1 (s4an / and
                    :op1 (s4cu / 错愕-01
                        :ARG0 s4tc
                        :aspect state)
                    :op2 (s4bj / 不解-01
                        :ARG0 s4tc
                        :aspect state))
                :temporal (s4ho / 听闻-01
                    :ARG0 s4tc
                    :ARG1 (s4s / 此事)
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op2 (s4e2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4hw / 好玩-01
            :ARG0 (s4y / 游戏
                :mod (s4rs / 人生)
                :quant (s4zh / 这)
                :unit (s4ch / 场))
            :mod (s4cai / 才)
            :condition (s4hv / have-91
                :ARG1 s4y
                :ARG2 (s4dq / 大起大落)
                :mod (s4yao / 要)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a0 / and
    :op1 (s5i / 染疫-00
        :actor (s5a / individual-person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5y / 年底
            :op1 (s5de / date-entity :year 2022))
        :cause (s5z / 震荡-00
            :actor (s5ep / 疫情 :mod (s5cv / COVID-19))
            :manner (s5fa / 反复)
            :aspect activity)
        :aspect performance)
    :op2 (s5d / 渡过-01
        :ARG0 s5a
        :ARG1 (s5x / festival
            :name (s5n2 / name :op1 "圣诞"))
        :place (s5c / 中心
            :mod (s5jy / 检疫)
            :place (s5pl / local-region
                :name (s5n3 / name :op1 "竹篙湾")))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5a
        :ARG1 (s5w / 温书-01
            :ARG0 s5a
            :aspect activity)
        :mod (s5rr / 仍然)
        :condition (s5q / 情况
            :mod (s5o / 只有
                :op1 (s5k / 胶囊 :mod (s5l / 连花清瘟))))
        :aspect activity)
    :op4 (s5r / 康复-01
        :ARG0 s5a
        :temporal (s5b / 前
            :op1 (s5y2 / festival
                :name (s5n4 / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a0 / and
    :op1 (s6l / 落下-01
        :polarity -
        :ARG0 (s6w / 工作
            :place (s6wp / organization
                :name (s6n / name :op1 "维基百科"))
            :possessor-of (s6h / 他
                :refer-person 3rd
                :refer-number singular
                :ARG1-of (s6hr / have-role-91
                    :ARG2 (s6bj / 编者 :mod (s6wk / organization
                        :name (s6n2 / name :op1 "维基百科"))))))
        :mod (s6ye / 也)
        :degree (s6yd / 一点)
        :mod (s6tg / 同时)
        :purpose (s6j / 缓解-01
            :ARG0 s6h
            :ARG1 (s6y / 压力)
            :aspect performance)
        :aspect performance)
    :op2 (s6c / 完成-01
        :ARG0 s6h
        :ARG1 (s6p / 计划
            :mod (s6m / 目标)
            :place (s6t / 专题
                :mod (s6us / country
                    :name (s6n3 / name :op1 "美国")))
            :possessor-of s6h)
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a0 / and
    :op1 (s7c / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7an / and
            :op1 (s7f1 / 分卷
                :mod (s7s1 / 所有)
                :mod (s7m1 / 数学)
                :mod (s7d1 / DSE)
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7s2 / 所有)
                :mod (s7m2 / 化学)
                :mod (s7d2 / DSE)
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7s3 / 所有)
                :mod (s7m3 / 英文)
                :mod (s7d3 / DSE)
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :mod (s7yj / 已经)
        :temporal (s7e / 初
            :op1 (s7mo / date-entity :month 4))
        :aspect performance)
    :op2 (s7d / 做-01
        :ARG0 s7a
        :ARG1 (s7t / 试题
            :mod (s7ms / 模拟)
            :quant (s7dl / 大量))
        :mod (s7hh / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8e / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :polarity -
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 事
                :quant (s8q / 一)
                :unit (s8u / 件)
                :mod (s8b / 坏))
            :temporal (s8x / 有时)
            :mod (s8bg / 并)
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8y
            :ARG1 (s8p / 人
                :quant (s8q2 / 一)
                :unit (s8u2 / 个))
            :ARG2 (s8an / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8p
                    :ARG1 (s8l / 力
                        :mod (s8sy / 所有)
                        :possessor-of (s8h / 他 :refer-person 3rd :refer-number singular))
                    :aspect activity)
                :op2 (s8bf / 爆发-01
                    :ARG0 s8p
                    :ARG1 (s8xy / 小宇宙 :possessor-of s8h)
                    :aspect activity))
            :mod (s8zy / 只有)
            :mod (s8cai / 才)
            :mod (s8hui / 会)
            :aspect activity))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1j)
               (s1j :overlap s1de)
               (s1j :overlap s1k)
               (document-creation-time :before s1v)
               (document-creation-time :before s1c)
               (document-creation-time :before s1z)
               (s1z :overlap s1g)
               (s1z :overlap s1r)
               (s1z :overlap s1j2)
               (s1j2 :overlap s1i)
               (document-creation-time :after s1e)
               (document-creation-time :before s2e)
               (document-creation-time :before s2l)
               (document-creation-time :before s2f)
               (s2l :overlap s2f)
               (document-creation-time :before s2r)
               (document-creation-time :before s2r2)
               (document-creation-time :before s2x)
               (document-creation-time :before s2t)
               (document-creation-time :before s2g)
               (document-creation-time :before s2xd)
               (s2xd :contained s2q2)
               (s2xd :contained s2cx)
               (s2ru :before s2xd)
               (s2f :before s2xd)
               (document-creation-time :before s3z)
               (s3z :overlap s3i)
               (s3z :overlap s3k)
               (s3k :overlap s3r)
               (s3k :overlap s3l)
               (s3k :overlap s3l2)
               (document-creation-time :before s3j)
               (s3t2 :overlap s3j)
               (s3w :overlap s3j)
               (s3z :before s3j)
               (document-creation-time :before s3t2)
               (document-creation-time :before s4e)
               (s4e :overlap s4t)
               (document-creation-time :before s4c)
               (document-creation-time :before s4g)
               (document-creation-time :before s4en)
               (document-creation-time :before s4su)
               (document-creation-time :before s4fe)
               (document-creation-time :before s4cu)
               (document-creation-time :before s4bj)
               (document-creation-time :before s4ho)
               (document-creation-time :before s4e2)
               (document-creation-time :overlap s4hw)
               (document-creation-time :overlap s4hv)
               (document-creation-time :before s5i)
               (document-creation-time :before s5y)
               (s5y :contained s5i)
               (s5i :overlap s5z)
               (s5i :before s5d)
               (document-creation-time :before s5d)
               (document-creation-time :before s5j)
               (s5j :overlap s5w)
               (s5j :overlap s5q)
               (document-creation-time :before s5r)
               (document-creation-time :before s5y2)
               (s5y2 :after s5r)
               (document-creation-time :before s6l)
               (document-creation-time :before s6j)
               (s6l :overlap s6j)
               (document-creation-time :before s6c)
               (document-creation-time :before s7c)
               (document-creation-time :before s7mo)
               (s7mo :before s7c)
               (document-creation-time :before s7d)
               (s7c :overlap s7d)
               (document-creation-time :before s8e)
               (document-creation-time :overlap s8i)
               (document-creation-time :overlap s8t)
               (document-creation-time :overlap s8f)
               (document-creation-time :overlap s8bf)
               (document-creation-time :overlap s8x))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c)
            (author :full-affirmative s1z)
            (author :full-affirmative s1g)
            (author :full-affirmative s1r)
            (author :full-affirmative s1j2)
            (author :partial-affirmative s1e)
            (author :full-affirmative s1i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-negative s2r)
            (author :full-affirmative s2x)
            (author :full-affirmative s2r2)
            (author :full-negative s2g)
            (author :full-affirmative s2t)
            (author :full-affirmative s2xd)
            (author :full-affirmative s2q2)
            (author :full-affirmative s2cx)
            (author :full-affirmative s2ru)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3d)
            (author :full-affirmative s3k)
            (author :full-affirmative s3r)
            (author :full-negative s3l)
            (author :full-negative s3l2)
            (author :full-affirmative s3j)
            (author :full-negative s3w)
            (author :full-affirmative s4e)
            (author :full-affirmative s4t)
            (author :full-affirmative s4c)
            (author :full-affirmative s4g)
            (author :full-affirmative s4en)
            (author :full-affirmative s4su)
            (author :full-affirmative s4fe)
            (author :full-affirmative s4cu)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4ho)
            (author :full-affirmative s4e2)
            (author :full-affirmative s4hw)
            (s4hw :quote s4e2)
            (author :partial-affirmative s4hv)
            (author :full-affirmative s5i)
            (author :full-affirmative s5z)
            (author :full-affirmative s5d)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5r)
            (author :full-negative s6l)
            (author :full-affirmative s6j)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s8e)
            (author :full-negative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bf)
            (s8t :quote s8e))
    :coref ((s1d :same-entity s1d2)
            (s1d2 :same-entity s1d3)
            (s1d3 :same-entity s2d2)
            (s1r :same-event s2cx)
            (s1h :same-entity s1h2)
            (s1h :same-entity s1h3)
            (s1p :same-entity s1h)
            (s1h :same-entity s2a)
            (s2a :same-entity s2h)
            (s2a :same-entity s3p)
            (s3p :same-entity s3h)
            (s3p :same-entity s4a)
            (s4a :same-entity s4h)
            (s4a :same-entity s5a)
            (s5a :same-entity s6h)
            (s6h :same-entity s7a)
            (s7a :same-entity s8a)
            (s8a :same-entity s8h)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1u2 :same-entity s2u)
            (s2u :same-entity s4zd)
            (s2u2 :same-entity s4cd)
            (s1y :same-entity s6y)
            (s3ds :same-entity s1d)
            (s7d1 :same-entity s3ds)
            (s6wp :same-entity s6wk)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试" :op5 "DSE"))
        :temporal (s1j / date-entity :month 4 :day 21
            :mod (s1j2 / 今日))
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant (s1q / 一)
            :unit (s1u / 位)
            :mod (s1wk / 维基人)
            :ARG0-of (s1c2 / 参加-01
                :ARG1 (s1e2 / event
                    :name (s1n3 / name :op1 "DSE"))
                :frequency 2
                :aspect performance))
        :aspect performance)
    :op3 (s1s / 直言-01
        :ARG0 (s1h / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1b / but-91
            :ARG1 (s1d / 大-01
                :ARG0 (s1p / 压力
                    :cause (s1r / 重考-00
                        :actor s1h
                        :undergoer s1e2
                        :aspect activity)
                    :possessor (s1h2 / 其
                        :refer-person 3rd
                        :refer-number singular))
                :degree (s1d2 / 很)
                :aspect state)
            :ARG2 (s1g / 坚定-01
                :ARG1 (s1m / 目标
                    :topic (s1x / 考入-01
                        :ARG0 s1h2
                        :ARG1 (s1y / university
                            :name (s1n4 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :temporal (s1z / 推移-01
                    :ARG0 (s1t / 时间)
                    :aspect process)
                :degree (s1d3 / 愈发)
                :mod (s1o / 只)
                :mod (s1o2 / 会)
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2h0 / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2d / 发挥-01
            :ARG0 (s2h / 他
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s2k / thing
                :quant (s2q / 一)
                :unit (s2u / 科))
            :manner (s2f / 失常-00)
            :temporal (s2e / event
                :name (s2n3 / name :op1 "DSE")
                :temporal (s2y / 去年))
            :aspect performance)
        :op2 (s2r / 入读-01
            :ARG0 s2h
            :ARG1 (s2z / 中大
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2h
                    :aspect state))
            :mod (s2wf / 无法)
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2h
            :ARG1 (s2m / 专业
                :quant (s2q2 / 一)
                :unit (s2u2 / 个)
                :ARG1-of (s2i / 感兴趣-01
                    :ARG0 s2h
                    :ARG1 s2m
                    :polarity -
                    :mod (s2o / 并)
                    :aspect state))
            :place (s2cd / 城大)
            :mod (s2zn / 只能)
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2h
            :ARG1 (s2p / 痛苦-01
                :ARG0 s2h
                :cause (s2t / 此)
                :degree (s2d2 / 十分)
                :aspect state)
            :aspect state)
        :op5 (s2j / 下定决心-01
            :ARG0 s2h
            :ARG1 (s2v / and
                :op1 (s2tx / 退学-01
                    :ARG0 s2h
                    :aspect performance)
                :op2 (s2cx / 重考-00
                    :actor s2h
                    :undergoer s2e
                    :aspect performance))
            :temporal (s2ru / 入学-00
                :temporal (s2hou / 后
                    :op1 (s2tq / temporal-quantity :quant 1
                        :unit (s2mo / 月))))
            :mod (s2zh / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3s / 直言-01
        :ARG0 (s3a / individual-person
            :name (s3n / name :op1 "阿耀"))
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / 这)
                :ARG2 (s3d / 决定-01
                    :quant (s3q / 一)
                    :unit (s3u / 个)
                    :mod (s3p / 痛苦))
                :aspect state)
            :ARG2 (s3p2 / 痛苦-01
                :ARG0 (s3h / 他
                    :refer-person 3rd
                    :refer-number singular)
                :cause (s3r / 读-01
                    :ARG0 s3h
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3l2 / 喜欢-01
                            :ARG0 s3h
                            :polarity -
                            :aspect state))
                    :place (s3x / 学校
                        :ARG1-of (s3l / 喜欢-01
                            :ARG0 s3h
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :degree (s3g / 更)
                :aspect state))
        :aspect performance)
    :op2 (s3j / 加入-01
        :ARG0 s3h
        :ARG1 (s3d2 / 队伍
            :possessor (s3k / 考生
                :mod (s3e / event
                    :name (s3n2 / name :op1 "DSE"))))
        :temporal (s3o / date-entity :month 10
            :ARG1-of (s3t2 / 退-01
                :ARG0 (s3sq / 暑气)
                :polarity -
                :aspect state))
        :mod (s3z / 重新)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 表示-01
        :ARG0 (s4p / individual-person
            :name (s4n / name :op1 "阿耀"))
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4r / 人
                    :mod (s4xu / 许多)
                    :mod (s4o / or
                        :op1 (s4tg / 同学
                            :place (s4cd / 城大))
                        :op2 (s4py / 朋友
                            :place (s4zd / 中大))))
                :ARG1 (s4e / and
                    :op1 (s4gl / 鼓励-01
                        :ARG0 s4r
                        :aspect performance)
                    :op2 (s4zc / 支持-01
                        :ARG0 s4r
                        :aspect performance)
                    :mod (s4md / 莫大))
                :ARG2 (s4h / 他
                    :refer-person 3rd
                    :refer-number singular)
                :mod (s4dou / 都)
                :aspect performance)
            :ARG2 (s4f / 感到-01
                :ARG0 (s4l / 老师
                    :quant (s4yx / 一些)
                    :era (s4sd / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4d / and
                    :op1 (s4cu / 错愕-01
                        :ARG0 s4l
                        :aspect state)
                    :op2 (s4bj / 不解-01
                        :ARG0 s4l
                        :aspect state))
                :temporal (s4ti / 听闻-01
                    :ARG0 s4l
                    :ARG1 (s4sh / 事
                        :mod (s4ci / 此))
                    :aspect performance)
                :aspect state))
        :temporal (s4t / 提到-01
            :ARG1 (s4y / 原因
                :topic (s4j / 坚持-01
                    :aspect activity))
            :aspect performance)
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4p
        :ARG1 (s4w / 好玩-01
            :ARG0 (s4yo / 游戏
                :mod (s4rs / 人生)
                :quant (s4zh / 这)
                :unit (s4cg / 场))
            :condition (s4yu / 有-01
                :ARG0 s4yo
                :ARG1 (s4dq / 大起大落)
                :mod (s4yao / 要)
                :aspect state)
            :mod (s4ca / 才)
            :aspect state)
        :cause (s4dc / 此)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5r / 染疫-00
        :actor (s5p / individual-person
            :name (s5n / name :op1 "阿耀"))
        :cause (s5z / 震荡-00
            :actor (s5y / 疫情
                :mod (s5c / disease
                    :name (s5n2 / name :op1 "COVID-19")))
            :manner (s5f / 反复)
            :aspect process)
        :temporal (s5d / date-entity :year 2022
            :mod (s5nd / 年底))
        :aspect performance)
    :op2 (s5d2 / 渡过-01
        :ARG0 s5p
        :ARG1 (s5s / festival
            :name (s5n3 / name :op1 "圣诞"))
        :place (s5j / facility
            :name (s5n4 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5k / 坚持-01
        :ARG0 s5p
        :ARG1 (s5w / 温书-01
            :ARG0 s5p
            :aspect activity)
        :other-role (s5q / 情况
            :mod (s5h / 有-01
                :ARG1 (s5jc / 胶囊
                    :mod (s5l / 连花清瘟))
                :mod (s5zy / 只)
                :aspect state))
        :mod (s5rn / 仍然)
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5p
        :temporal (s5qa / 前
            :op1 (s5yd / festival
                :name (s5n5 / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-01
        :ARG0 (s6g / 工作
            :place (s6w / product
                :name (s6n / name :op1 "维基百科"))
            :quant (s6yd / 一点)
            :possessor (s6h / 他
                :refer-person 3rd
                :refer-number singular
                :mod (s6bz / 编者
                    :mod (s6wk / 维基百科))))
        :polarity -
        :purpose (s6hj / 缓解-01
            :ARG0 s6h
            :ARG1 (s6y / 压力)
            :aspect process)
        :mod (s6ye / 也)
        :mod (s6tsh / 同时)
        :aspect performance)
    :op2 (s6c / 完成-01
        :ARG0 s6h
        :ARG1 (s6j / 计划
            :mod (s6m / 目标
                :possessor s6h)
            :topic (s6z / 专题
                :place (s6mg / country
                    :name (s6n2 / name :op1 "美国"))))
        :mod (s6cg / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7w / 完成-01
        :ARG0 (s7p / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7e / and
            :op1 (s7f1 / 分卷
                :quant (s7s1 / 所有)
                :mod (s7m1 / 数学)
                :mod (s7d1 / event
                    :name (s7n1 / name :op1 "DSE"))
                :temporal (s7i1 / date-interval
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7s2 / 所有)
                :mod (s7m2 / 化学)
                :mod (s7d2 / event
                    :name (s7n2 / name :op1 "DSE"))
                :temporal (s7i2 / date-interval
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7s3 / 所有)
                :mod (s7m3 / 英文)
                :mod (s7d3 / event
                    :name (s7n3 / name :op1 "DSE"))
                :temporal (s7i3 / date-interval
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7t / date-entity :month 4
            :mod (s7c / 初))
        :mod (s7yj / 已经)
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7p
        :ARG1 (s7sj / 试题
            :mod (s7mn / 模拟)
            :quant (s7dl / 大量))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8c / have-cause-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 事
                :quant (s8q / 一)
                :unit (s8u / 件)
                :mod (s8h / 坏))
            :polarity -
            :temporal (s8yo / 有时)
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8y
            :ARG1 (s8r / 人
                :quant (s8q2 / 一)
                :unit (s8u2 / 个))
            :ARG2 (s8e / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8r
                    :ARG1 (s8l / 力
                        :quant (s8sy / 所有)
                        :possessor (s8ta / 他
                            :refer-person 3rd
                            :refer-number singular))
                    :aspect activity)
                :op2 (s8bf / 爆发-01
                    :ARG1 (s8xz / 小宇宙
                        :possessor s8ta)
                    :aspect activity))
            :mod (s8zy / 只有)
            :mod (s8cai / 才)
            :mod (s8hui / 会)
            :aspect activity))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1k)
               (document-creation-time :overlap s1j)
               (document-creation-time :overlap s1v)
               (document-creation-time :before s1s)
               (s1s :overlap s1d)
               (s1s :overlap s1g)
               (document-creation-time :before s1r)
               (document-creation-time :before s2b)
               (s2b :before s2d)
               (s2d :before s2r)
               (s2r :before s2r2)
               (s2r2 :before s2g)
               (s2g :before s2ru)
               (s2ru :before s2j)
               (s2j :before s2tx)
               (s2j :before s2cx)
               (document-creation-time :before s3s)
               (s3s :overlap s3i)
               (s3s :overlap s3p2)
               (s3s :before s3j)
               (document-creation-time :before s3j)
               (document-creation-time :before s4b)
               (s4b :overlap s4t)
               (s4b :after s4g)
               (document-creation-time :before s4b2)
               (document-creation-time :before s4g)
               (document-creation-time :before s4f)
               (s4f :after s4ti)
               (document-creation-time :before s5r)
               (document-creation-time :before s5d2)
               (document-creation-time :before s5k)
               (document-creation-time :before s5kf)
               (s5r :before s5d2)
               (s5d2 :overlap s5k)
               (s5kf :after s5k)
               (document-creation-time :before s6l)
               (document-creation-time :before s6c)
               (s6l :overlap s6hj)
               (document-creation-time :before s7w)
               (document-creation-time :before s7z)
               (s7t :contained s7w)
               (document-creation-time :overlap s8b)
               (document-creation-time :overlap s8i)
               (document-creation-time :overlap s8t)
               (s8t :overlap s8f)
               (s8t :overlap s8bf))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c2)
            (author :full-affirmative s1s)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s1r)
            (author :full-affirmative s1x)
            (author :full-affirmative s2b)
            (author :full-affirmative s2d)
            (author :full-affirmative s2r)
            (author :full-affirmative s2r2)
            (author :full-affirmative s2g)
            (author :full-affirmative s2p)
            (author :full-affirmative s2j)
            (author :full-affirmative s2tx)
            (author :full-affirmative s2cx)
            (author :full-affirmative s2ru)
            (author :full-affirmative s2x)
            (author :full-negative s2i)
            (author :full-affirmative s3s)
            (author :full-affirmative s3i)
            (author :full-affirmative s3p2)
            (author :full-affirmative s3r)
            (author :full-negative s3l)
            (author :full-negative s3l2)
            (author :full-negative s3t2)
            (author :full-affirmative s3j)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4gl)
            (author :full-affirmative s4zc)
            (author :full-affirmative s4f)
            (author :full-affirmative s4cu)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4ti)
            (author :full-affirmative s4t)
            (author :full-affirmative s4j)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4w)
            (author :full-affirmative s4yu)
            (s4w :quote s4b2)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5d2)
            (author :full-affirmative s5k)
            (author :full-affirmative s5w)
            (author :full-affirmative s5h)
            (author :full-affirmative s5kf)
            (author :full-negative s6l)
            (author :full-affirmative s6hj)
            (author :full-affirmative s6c)
            (author :full-affirmative s7w)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (author :full-affirmative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bf)
            (s8i :quote s8b))
    :coref ((s2a :same-entity s1c)
            (s2a :same-entity s3a)
            (s3a :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s7p)
            (s7p :same-entity s8a)
            (s1h :same-entity s2a)
            (s1e2 :same-entity s2e)
            (s2e :same-entity s3e)
            (s3e :same-entity s7d1)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s2h :same-entity s3h)
            (s1r :same-event s2cx)
            (s1p :same-entity s6y)
            (s6y :same-entity s8y)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (24 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :theme event; event; event :name name; name :op5 "DSE"; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 一 ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG0 person ... (27 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 发挥-01 :ARG1 科; 科 :quant 一; 发挥-01 :place event; event; event :name name; event :temporal 去年 ... (48 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 决定 :unit 个; 痛苦-01 :cause 决定; 读-01 :aspect state; 重新-01 :ARG0 加入-01 ... (7 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 一; 决定-01 :unit 个; 决定-01 :mod 痛苦-01; identity-91 :aspect state; 读-01 :ARG0 他; 喜欢-01 :ARG0 他 ... (11 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; and :op2 朋友; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; and :op2 支持; 支持 ... (28 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :temporal 提到-01; 提到-01 :ARG0 individual-person; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect activity; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人 ... (54 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; name :op2 "检疫"; name :op3 "中心"; consecutive :temporal 震荡-01 ... (27 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :actor individual-person; 染疫-00 :temporal 年底; 年底 :op1 date-entity; date-entity; date-entity :year 2022; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :actor 疫情; 疫情 :mod COVID-19; COVID-19; 震荡-00 :manner 反复; 震荡-00 :aspect activity; and :op2 渡过-01 ... (26 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 落下-01 :ARG0 他; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 计划 :topic 专题; 完成-01 :manner 成功; and :temporal 同时; and :purpose 缓解-01
  you have, the gold does not: 落下-01 :polarity -; 落下-01 :ARG0 工作; 工作 :place organization; organization; organization :name name; name :op1 "维基百科"; 他 :possessor 工作; have-role-91 :ARG1 他; have-role-91; have-role-91 :ARG2 编者; 编者 :mod organization; organization; organization :name name; name ... (10 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod 至-01; 至-01 ... (16 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod 所有; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980; date-interval :op2 date-entity; date-entity; date-entity :year 2022; 分卷 :mod 所有; 分卷 :temporal date-interval ... (28 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 发挥-01 :aspect performance; 爆发-01 :ARG0 小宇宙 ... (7 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :mod 并 ... (15 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 痛苦-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)) ... (25 more)
  you have, the gold does not: (document-creation-time :overlap 今日(s1)); (今日(s1) :overlap date-entity(s1)); (今日(s1) :overlap 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :before 参加-01(s1)); (document-creation-time :before 直言-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 重考-00(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (坚定-01(s1) :overlap 推移-01(s1)); (document-creation-time :after 考入-00(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (author :partial-affirmative 考入-00(s1)); (event(s1) :same-entity event(s1)); (event(s1) :same-entity event(s1)); (他(s1) :same-entity 其(s1)); (他(s1) :same-entity 其(s1)); (考生(s1) :same-entity 他(s1)); (document-creation-time :before 去年(s2)); (document-creation-time :before 发挥-01(s2)); (去年(s2) :overlap 发挥-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 入读-01(s2)); (document-creation-time :before 希望-01(s2)); (document-creation-time :before 感到-01(s2)); (document-creation-time :before 感兴趣-01(s2)) ... (104 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (21 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; name :op5 "DSE"; 开考-00 :temporal date-entity; date-entity :mod 今日; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 一 ... (29 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 科 :quant 1; 入读-01 :op1 have-cause-91 ... (38 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 发挥-01 :ARG1 thing; thing; thing :quant 一; thing :unit 科; 发挥-01 :manner 失常-00; 失常-00 ... (48 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 决定 :unit 个; 痛苦-01 :cause 决定; 痛苦-01; 读-01 :aspect state ... (12 more)
  you have, the gold does not: consecutive :op1 直言-01; 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 but-91; but-91 :ARG1 identity-91; identity-91 :ARG2 决定-01; 决定-01; 决定-01 :quant 一; 决定-01 :unit 个; 决定-01 :mod 痛苦; 痛苦; identity-91 :aspect state; 读-01 :ARG0 他 ... (18 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; university; university :name name; name; name :op1 "城大"; and :op2 朋友; 朋友 :place university ... (34 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :mod 许多; 许多; 人 :mod or; or; or :op1 同学; 同学 :place 城大 ... (56 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :ARG0 individual-person; 染疫-00 :year 2022; 2022; 年底 :part 2022; consecutive :op2 渡过-01; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情 ... (23 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :actor individual-person; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :actor 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :manner 反复; 震荡-00 :aspect process; 染疫-00 :temporal date-entity; date-entity; date-entity :year 2022 ... (26 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 落下-01 :ARG0 他; 编者 :ARG0 他; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 专题 :mod country; 完成-01 :manner 成功; and :temporal 同时; and :purpose 缓解-01; 缓解-01 :aspect performance
  you have, the gold does not: 落下-01 :ARG0 工作; 工作 :place product; product; product :name name; name :op1 "维基百科"; 工作 :quant 一点; 工作 :possessor 他; 他 :mod 编者; 落下-01 :polarity -; 落下-01 :purpose 缓解-01; 缓解-01 :ARG0 他; 缓解-01 :aspect process; 落下-01 :mod 也; 也 ... (5 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有 ... (22 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal date-interval; date-interval :op1 date-entity; date-entity; date-entity :year 1980 ... (43 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 力 :mod 所有; 他 :possessor 力 ... (9 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :quant 一; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :polarity -; have-cause-91 :ARG2 推动-01 ... (14 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)) ... (26 more)
  you have, the gold does not: (document-creation-time :overlap 开考-00(s1)); (document-creation-time :overlap date-entity(s1)); (document-creation-time :overlap 访问-01(s1)); (document-creation-time :before 直言-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (document-creation-time :before 重考-00(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (发挥-01(s2) :before 入读-01(s2)); (入读-01(s2) :before 入读-01(s2)); (入读-01(s2) :before 感到-01(s2)); (感到-01(s2) :before 入学-00(s2)); (入学-00(s2) :before 下定决心-01(s2)); (下定决心-01(s2) :before 退学-01(s2)); (下定决心-01(s2) :before 重考-00(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 入读-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定决心-01(s2)); (author :full-affirmative 重考-00(s2)); (author :full-affirmative 入学-00(s2)); (author :full-affirmative 希望-01(s2)); (author :full-negative 感兴趣-01(s2)); (individual-person(s2) :same-entity 考生(s1)); (他(s1) :same-entity individual-person(s2)); (event(s1) :same-entity event(s2)) ... (64 more)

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
