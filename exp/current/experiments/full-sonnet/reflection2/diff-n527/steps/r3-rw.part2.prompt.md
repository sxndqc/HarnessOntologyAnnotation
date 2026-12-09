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

- These notes come from Chinese (zh) text: news (the Manchester Arena bombing, the launch of Apple Vision Pro, a Wikinews feature on 彩礼 bride prices, a Wikinews interview with a student retaking the DSE exam), wiki entries (a tabloid newspaper and its rumours, a video game with plot, gameplay, release and sales, the US 3 美元 金币 coin), biographies, TV shows and stations, a TV episode, reality-show season summaries (天桥 骄子), plot summaries, products, tech, religion, history and culture (memorial archways), disasters and weather, war (Gaza, Myanmar) and education policy. The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence, even when the sentence has two clauses or a 。 inside it. Never write `multi-sentence`, and never write a second graph. Join clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`, `have-reason-91` or `:cause`.
  - **Define every variable only once in the whole document. Check this before you finish.** A variable used twice makes the graph unreadable, and the whole sentence is lost. In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:time` outside a date-entity, `:participant`, `:goal` for numbered destinations.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital`, `城市` or invented hybrids such as `戴立克-单位` as an entity type.
    - A hospital → `facility`. A street → `road`.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`, `:time (s28h / h19m30)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values. A letter grade is a node: B 的 评分 → `(score-on-scale-91 :ARG1 (b))`.
    - Write numbers in digits: 697 万 → `6970000`; 3,499 → `3499`; 一百万 英镑 → `(monetary-quantity :quant 1000000 :unit (英镑))`.
    - Exception: when 万元 is written, it stays the unit: 14 万元 → `:quant 14 :unit (万元)`.
    - Latin letters used as a plain concept are written in lowercase: 3D 调查 → `(调查 :mod (3d))`; UNRWA → `(unrwa)`; 4K 荧幕 → `(荧幕 :mod (4k))`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(美元)`.
    - Exception: an English gloss in brackets after a term becomes a lowercase hyphenated concept through identity-91: 3 美元 金币 （ 英语 ： three-dollar piece ） → `(金币 … :ARG1-of (identity-91 :ARG2 (three-dollar-piece)))`. An English title after a book title → a second named book: 《 谁 是 博士 》 （ Who Is the Doctor ） → `(book "谁" "是" "博士" :ARG1-of (identity-91 :ARG2 (book "Who" "Is" "the" "Doctor")))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → `(牌坊 :mod (贞孝) :mod (节烈))`, but 贞孝节烈 牌坊 → `(牌坊 :mod (贞孝节烈))`.
    - 贞节 旌表 制度 → `(制度 :mod (旌表 :mod (贞节)))`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - Never glue tokens together: not 收费电视 from 收费 电视, not 文化大革命 from 文化 大革命, not 时间领主 from 时间 领主 (→ `(领主 :mod (时间))`), not 恐怖主义 from 恐怖 主义 (→ `(主义 :mod (恐怖))`), not 近年来 from 近年 来 (→ `(来 :op1 (近年))`).
      - Exceptions in the gold: 总括 而言 → `总括而言`; 袭击 案 → `袭击案`; 一行 人 → `一行人`; 名 侦探 → `名侦探`; 生命 条 → `生命条`; 岛上 → one node.
    - Never split a single token: 第一夫人, 黑帮, 常客, 关键字, 突发事件, 坏事, 婚后, 此事 are one node each. **A single-token duration stays one node: 两年 后 → `(后 :op1 (两年))`**, not a temporal-quantity.
      - Exceptions in the gold: 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 反恐 → `(反-01 :ARG1 (恐))`; 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of (掌权-01/抄袭-01))`; 所在地 → `(地 :ARG1-of (所在-01 :ARG0 X))`.
  - A named person is usually `individual-person`. The Wikinews interview and coin gold wrote `person` for a named person (阿耀, 朗埃克); both are accepted. Bare `person` is also used for 我们/我/你/您, for 他们, and for a counted, unnamed "人" in a list.
  - **Never add a year, a month or other information that is not written.** 今日 （ 4 月 21 日 ） → `(今日 :time … )` or `(date-entity :month 4 :day 21)`, with no `:year`. Only 同年 / 次年 + month get the year filled in. A holiday is a named `festival`, never a date: 圣诞 → `(festival :name (name "圣诞"))`; 元旦 前 → `(前 :op1 (festival "元旦"))`.
- **Modal triples. This is the most frequent error, in every document:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person variable first: never `(s10c :full-affirmative s10f)`. The gold has `(author :full-affirmative X)` (or `(author :full-negative X)`) for every one of them.
  - **Never use `:unspecified`.** The complements of 试图, 企图, 打算, 协助, 令, 让, 要求, 诱使, 决定, 决议, 利用 and 计划, and purposes, all take `(author :full-affirmative X)`.
  - **Every event node gets its own modal triple, not only the root or the `and` node.** Every predicate in the graph needs a triple: relative clauses (收费-01, 袭击-01 in 袭击者, 死-01 in 死者, 掌权-01 in 掌权者), purposes, complements, the event inside a `:temporal`, identity-91, have-mod-91, have-91, have-value-91, have-rel-role/org-role nodes and event nouns. Never give a modal triple to `and`, `consecutive` or `but-91`; give it to their ops. Never give a modal triple to a non-event node.
  - The gold writes `(author :full-affirmative X)` even for:
    - the content of 宣布, 指出, 称, 声称, 表明, 指, 认为, 表示, 直言, 坚持, 写道, 告知, 深信 and 报告, also when a character says it;
    - the complements of 须, 要求, 计划, 允许, 申请, 致力于, 开始, 希望, 呼吁 and 愿意, and purposes.
  - A future event: 将/将会 + verb, or a future event announced inside reported content (告诉 X 戴立克 将会 发动 袭击; 记者 将 带 您 了解 …) → `(author :partial-affirmative event)`.
  - **Rumour and second-hand reports → `(author :partial-affirmative X)` for the reported events:**
    - the content of X 引用 报导, 据传, 传, 据 X 报导, 据 照片 显示, and a dubious source's 称/声称;
    - this applies to every event inside that content;
    - the reporting verbs themselves stay `full-affirmative`.
  - The content of 怀疑 and of 可能 → `(author :neutral-affirmative X)`.
  - An event with `:polarity -` takes `(author :full-negative X)`. 不能 接受 → `neutral-negative`.
  - **不太 / 不 太 + verb → no `:polarity -` and no 太 node: `(author :partial-negative verb)`.** 不太可能 → `neutral-negative`. 无法/难以 → `partial-negative` (the interview gold also wrote 无法 入读 as `full-negative`).
  - 能/能够/可以/可/可能/似乎 → `neutral-affirmative`. Write no `:mod (可)` node. 可能 is a modal, never a predicate node: 幕后 的 操作者 可能 是 民主党 → `(identity-91 …)` with `(author :neutral-affirmative identity-91)`.
- **`:quote` (from the content to the reporting event): it depends on the genre.**
  - **News article about an incident (the Manchester document):** put `:quote <reporting verb>` on the events of the content of 声称, 表示, 称, 告诉, 宣布, 写道, 声明 and 报道 称, also inside 「 」 or “ ”.
  - In tabloid texts that retell what papers claimed, `:quote` points to the speech verb itself (报导-01, 宣称-01, 指-02, 称-02), never to 引用-01.
  - A direct quotation after 写道 or 说: `(写道-01 :ARG1 (and-but :op1 A :op2 B :quote s9x) :ARG2 (裁决-01 :mod (临时)))`.
  - **The biography, reality-show, Gaza, TV-episode, video-game, product-news and interview gold had no `:quote`.** There the content is the ARG1 of the reporting verb (阿耀 表示 ： “ … ” → `(表示-01 :ARG0 X :ARG1 content :ARG2 (newspaper "维基" "新闻"))`).
- **Coreference:**
  - **How much to link depends on the document.**
    - **Short news, encyclopedia and interview documents (about 8–12 sentences, such as the coin, Apple, 彩礼 and DSE documents): the gold had only 0–4 coref triples.** Link pronouns (他, 其, 它) to their referent, and link the main topic entity or main person at most once or twice. Do not chain every repetition of a proper name (苹果 … 苹果, 国会 … 国会) and do not chain repeated events. The guidelines focus coreference on pronouns.
    - Long documents built around one referent were linked heavily in the gold: the TV station, the archway, the biography, the season summary, the plot summary, the video game and the Manchester news. There, chain the main entity in almost every sentence (该台, 该刊, 本季, 这集, 此 游戏, 其, 他).
  - In the heavily linked documents:
    - **News about one incident:** chain the incident as `:same-event` (爆炸, 事发, 事件, 袭击, 爆炸案, 为此), and the attacker, his family, the concert, the arena, the city and the police.
    - Season summary: link the show to every later 本季, and chain the designers, the judges, recurring named people, the sponsors and the cities.
    - Plot summary: chain every character and their pronouns, the recurring places and objects, and 这集.
    - Video-game entry: chain the characters, the islands, the recurring events (惨剧, 寻找, 调查), the game (此 游戏, 其), the commands and the release. 他们 for named characters → `:subset-of 一行人`; 二人 → `:subset-of` each of the two people. 因此 → `(previous event :same-event thing)`.
  - A family member mentioned again with a wider term → `:subset-of`.
  - **Never link a node to itself and never link two nodes inside one sentence.** Inside a sentence, use the same variable instead. Never link name nodes, adverbs or modifiers, and never link an event to an entity.
- **Times and dates:**
  - Clock times go inside a date-entity: `(date-entity :time (h19m30))`. Write them on the 24-hour clock: 当晚 11 : 30 → `h23m30`.
    - A weekday goes into the same date-entity: `(date-entity :weekday (星期六) :time (h23m40))`.
    - 当晚/第二天/翌日 with a clock time → `:day`: `(date-entity :day (当晚) :time (h22m33))`. Never `:weekday` for 第二天.
    - Without a clock time: 第二天 早上 → `:temporal (第二天 :temporal (早上))`; 当晚 alone → `:temporal (当晚)`.
    - 每晚 7 : 30 → `:frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30)))`.
  - 星期五 下午 → `(date-entity :weekday (星期五) :dayperiod (下午))`.
  - 美国 西岸 时间 星期一 → `(date-entity :weekday (星期一))`, with the time zone given as the 西岸 node: `:timezone (西岸 :part-of (country "美国"))`.
  - Historical periods → `:era`: 清代 → `:era (清代)`; 封建 时代 → `:era (时代 :mod (封建))`; 民国 十三 年 → `:era (民国 :year (十三))`; 大 萧条 → `:era (大萧条)`. A named period that is an event: 文化 大革命 时期 → `(时期 :temporal-of (event "文化" "大革命"))`.
  - 当地 时间 → `:timezone (时间 :mod (当地))`.
  - **X 前/后 N 天** → `(temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))` or `… :temporal (后 :op1 X)`. Never `后 :op1 X :duration N`. 数天 后 → `(后 :op1 (temporal-quantity :quant (数) :unit (天)))`. 入学 一个 月 后 → `(后 :op1 (入学-01 …) …)` with the month as a temporal-quantity.
  - **事发 → `事发-01`, never 发生-01 and never a 时 node.** 事发 时 → `:temporal (事发-01)`; 案发 → 案发-01.
  - 此后 → `(后 :op1 (此))`. 在此 之前 → `(之前 :op1 (thing))`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 目前, 之后, 其后, 次年, 早前, 去年, 今年, 近年, 此前, 婚后, 今后, 从此, 过去.
  - X 后 → `(后 :op1 X)`; X 前/之前/以前/前夕 → `(前/之前/以前/前夕 :op1 X)`, keeping the word as written. 25 年前 → `(前 :op1 (temporal-quantity :quant 25 :unit (年)))`. 直到 X → `(直到 :op1 X)`. 截至 date → `(截至 :op1 date)`. 自 X 以来 → `:range (以来 :op1 X)`. 由 X 起 → `:range (起 :op1 X)`.
  - 年底 / 明年 初 / 四月 初: write the part with `:part-of` the date-entity or `:op1`: 2022 年 年底 → `(底 :part-of (date-entity :year 2022))`; 明年 初 → `(初 :op1 (明年))`.
  - **在 X 时 / 当 X 时 / X 时 → write X directly as `:temporal X`, with no 时 node.** 在 X 的 同时 → `(Y :temporal X)`. "X 临近 尾声 ， Y 发生" → Y is the root, with `:temporal (临近-01 :ARG0 X :ARG1 (尾声))`.
  - **A span "1854 至 1889 年 间" → `:duration (间 :op1 (date-entity :year 1854) :op2 (date-entity :year 1889))`; 在 X 至 Y 间 → `:duration (between :op1 X :op2 Y)`.** Write no 至 node.
  - 在 那个 星期 中 → `:temporal (星期 …)`. 1930 年代 → `:era 1930`. 20 世纪 30 年代 → `(date-entity :century 20 :decade 30)`.
  - **A duration written as two tokens, a number and a unit noun, is a temporal-quantity**: 数十 秒钟 → `(temporal-quantity :quant (数十) :unit (秒钟))`; 一天 的 时间 → `(时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))`.
  - Ages: 13 岁 的 于海 → `:age (temporal-quantity :quant 13 :unit (岁))`.
  - Frequency: 每天 两次 → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`. N 次 on one event, and 二度 参加 → `:frequency 2` on the event.
  - Ordinals: 第三次 袭击 → `:ord (ordinal-entity :value 3 :unit (次))`. 首次 推出 → `:ord (ordinal-entity :value 1 :unit (次))`. 首批 → `:unit (批 :ord (首))`. 首个 X → `(X :ord (ordinal-entity :value 1 :unit (个)))`. 首款 装置 → `(装置 :mod (首款))`. 名列 第 7 → `(名列-01 :ARG1 (ordinal-entity :value 7))`. 销量 第六 高 → have-degree-91 with `:ARG3 (ordinal-entity :value 6)`.
  - Seasons: 天桥 骄子 第十一季 → `(show "天桥" "骄子" :ord (ordinal-entity :value 11 :unit (季)))`. 本季 最后 一场 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.**
  - Use `-00` only when the lookup says "Not in PropBank", or when the gold list below gives `-00`. The gold list overrides the lookup.
  - Do not swap in a longer, shorter or different word:
    - 成 → 成-01 (not 成为-01); 当上 → 当上-01; 到 → 到-01; 走到 → 走到-01; 杀掉 → 杀掉-01; 意识 到 → 意识-01; 企图 → 企图-01; 首播 → 首播-01; 置于 → 置-01; 身染 → 染-02; 送 进 → 送进-01.
    - 更改 为 Y → `(更改-01 :ARG0 X :ARG1 thing :end-state Y)`.
    - News gold: 写道 → 写道-01 (ARG2 the medium); 被捕 → 被捕-01 (ARG0 the person arrested); 超过 → 超过-01; 拍 到 → 拍到-01; 献给-01; 系上-01; 推向-01.
  - Recorded senses:
    - 致力于-01, 不治身亡-01, 长达-01 (ARG0 the thing, ARG1 the length).
    - 印有-01 (ARG0 the thing printed, ARG1 the surface).
    - **刻有-01 (ARG1 the object, ARG2 what is carved).** A part of the object (正面, 背面) is `:place`: 硬币 正面 刻有 X → `(刻有-01 :ARG1 (硬币) :ARG2 X :place (正面))`.
    - 予以-01 (ARG0 the agent, ARG1 the action). 遭到-01 (ARG0 the sufferer, ARG1 the event). 受到 炸弹 袭击 → `(袭击-01 :ARG1 X :instrument (炸弹))`, with no 受到 node.
    - 用于-01 (ARG1 the thing used, ARG2 the use). 用以-01. 用作-01 (ARG1 the thing, ARG2 the use). 简称-01 (ARG1 the full name, ARG2 the short form).
    - 离-02, 运-02, 混-03.
    - 作为-02 (ARG0 the thing, ARG1 the role). 以 X 作为 Y → 作为-01 (ARG1 X, ARG2 Y).
    - 位于/地处 as a relative modifier → `(Y :ARG0-of (位于-01 :ARG1 place))`.
    - 设/设于 → 设-01 (ARG1 the thing, ARG3 the place); 设在 → 设在-01 (ARG0, ARG1, ARG2 the place).
    - 售予 → 售-01. 售出 N 套 → `(售出-01 :ARG1 (游戏 :quant N :unit (套)))`. 批予 → `(批-01 :ARG1 (予-01 …))`. 启播 → `(启-01 :ARG1 (播-01))`.
    - 放上-01, 放到-01, 调往-01. 无意 X → `(无意-01 :ARG0 agent :ARG1 X)`.
    - 搭载-01 (ARG0 the device, ARG1 what it carries). 配有-01 (ARG0 the device, ARG1 what it is fitted with); the gold also numbered them ARG1/ARG2.
    - 视 X 为 Y → 视-02 (ARG0, ARG1 X, ARG2 Y); the 彩礼 gold also wrote 视-01 with ARG2. 视 X 条件 决定 Y (depending on) → `(决定-01 … :manner (视-01 :ARG0 agent :ARG1 (条件 …)))`.
    - 开考 and 重考 are not in PropBank → 开考-00 and 重考-00 (the interview gold wrote -01; both accepted).
    - Video-game gold: 看似-01; 所谓-01; 成功 + verb → `(verb :ARG0-of (成功-01))` (the interview gold also wrote `:manner (成功)`); 经过 调查 → `:manner (调查-01 …)`; 失忆-00; 通信-00; 交替-01; 废弃-01 (patient ARG1); 含税 → `:ARG2-of (include-91 :ARG1 (税))`.
    - News gold:
      - 提供-01 (ARG0 giver, ARG1 thing, ARG2 receiver); 提供 庇护 → 提供-02 :ARG3 (庇护-01).
      - 联系-02, 疑似-01, 同情-01, 破-02, 伤-01 (ARG1 the injured), 指定-02, 投入-02, 抵-02, 需要-01, 掀翻-00, 穿透-00, 走散-00, 走失-00.
      - 据 确认 X 是 Y → `(确认-02 :ARG1 X :ARG2 Y)`. X 有 嫌疑 → `(exist-91 :ARG0 X :ARG1 (嫌疑))`.
    - TV-episode gold:
      - 指 (claim) → 指-02.
      - 吸引-02 (ARG2 the action). 阻止-02.
      - 要求 + person + action → 要求-01 or 要求-02 (ARG1 the person, ARG2 the action). 要求 + action alone → 要求-03 or 要求-01 (both occurred).
      - 赞扬-02, 表示-01/02, 认为-01/02, 合为-01, 改为-01, 被迫-01, 专用-01, 身为-01, 具-01, 异常-01, 重-02, 指示-02, 交由-01, 编剧-00, 相救-00, 舍身取命-00, 改掉-00.
      - X 与 Y 的 距离 为 N → `(距离-01 :ARG0 (and X Y) :ARG1 (distance-quantity …))`.
    - Reality-show gold: 有别-01; 分-01 (the video-game gold also wrote 分为-01); 有关 X 的 Y → `(Y :ARG0-of (有关-01 :ARG2 X))`; 价值-01; 专访-01; 点出-01; 晋身-00; 投选-00; 心爱-01.
    - Biography gold: 满-02, 认为-02, 了解-02, 摸索-02, 评价-02, 呼吁-01 (ARG2 the action), 现任-01, 聘-01, 评为-01, 喝彩-01, 必须-01, 不再-01 (ARG0 the event).
    - Tabloid gold: 指-02 and 称-02 for claims; 称-01 for naming; 要求-03; 有-06 (ability); X 与 Y 有 关系 → `(有-03 :ARG0 (and X Y) :ARG1 (关系))`; 属-02; 怀-02; 跟进-02; 言-02; 算是-01; 注销-00; 好事-00; 背书-00; 加注-00.
  - **须/要/应当 (must) is a node: `(须-01 :ARG0 subject :ARG1 event :aspect state)`.** 必须 → 必须-01. 需要 + verb → `(需要-02 :ARG0 X :ARG2 verb)` (the coin gold also wrote 需要-01 :ARG1 verb). 会 (will) gets no node. 要 meaning "about to" gets no node, and the event is `process`.
  - 转型/改组 为 Y → `:end-state Y`, `:source X`. 合成 为 Y → `:result Y`. 改造 成 Y → ARG2 Y. 击致 昏倒 → `:result`.
  - **Event nouns that have an entry are events, with an aspect:** 空袭-01, 袭击-01, 援助-01, 行动-01, 裁决-01, 调查-01, 改革-01, 广播-01, 声明-01, 同情-01, 哀悼-01, 庇护-01, 计划-01, 演出-01, 更新-01, 治理-01/02, 建设-01. Exceptions in the gold: 体检, 政审, 通知, 评价, 指令, 证词, 神隐, 授权 (获得 授权), 决定 (一个 痛苦 的 决定), 鼓励 and 支持 as objects of 给, 肯定 (得到 肯定) stayed plain nouns.
  - Light verb 进行 + an event noun → the event noun is the predicate; never a 进行-01 head. Exception: 以 X 形式 进行 → 进行-04 with `:manner (形式 …)`.
  - Progressive 正/正在 → no node; give the event `:aspect activity`.
  - **A four-character idiom is one predicate:** 不战而降-01, 行之有效-01, 脱颖而出-01, 全军覆没-01, 硕果仅存-01, 退而求其次-01, 幸免于难-01, 格格不入-01, 别具一格-01, 不敌-01. Idiom adjectives used as attributes (荒诞不经 的 内容, 不得人心 的 分币, 骇人听闻 的 袭击) → `:mod (word)`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 运回-01, 带到-01, 逃到-01, 掳走-01, 找出-01, 救出-01, 说出-01, 捡回-01.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 接触 (接触-01 also), 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 穿着, 告吹, 考查.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01; 轻触 → `(触-01 :manner (轻))`.
- **Serial verbs: a motion or means verb followed by a second verb is the head, and the second verb is its `:purpose`.** 到 山东 招生 → `(到-01 … :purpose (招生-01 …))`; 赴 国外 担任 评委; 利用 时间 练习 → `(利用-01 :ARG1 (时间) :purpose (练习-01 …))`; 前往 X 汲取 灵感 设计 Y → `(前往-01 :purpose (and …))`.
  - **Exception, an instrument: 使用/利用/用 + a tool + verb → the second verb is the head and the tool is `:instrument`.** 利用 俯视图 调查 X → `(调查-01 :ARG1 X :instrument (俯视图))`. 透过 眼球 、 手部 和 语音 控制 → `(控制-01 … :manner (and …))` (the gold wrote it with 透过 as manner).
  - **发布 文件 ， 禁止 X ， 要求 Y → `(and (发布-01 :ARG1 (文件)) (禁止-01 …) (要求-01 …))`**, not 禁止/要求 as relative clauses on 文件. But 发布 文件 强调 X → `(发布-01 … :purpose (强调-01 …))`.
  - 为 国歌 立法 → `:affectee`. 派遣 X 赶往 现场 → `(派遣-01 :ARG1 X :ARG2 (赶往-01 …))`.
- **Names:** every token of the name, and every punctuation mark inside it, is its own `:opN`. Never merge tokens (红 新月 会 → `"红" "新月" "会"`).
  - A following generic head noun is part of the name: Mac 电脑, M2 处理器, R1 处理器 → `(product "R1" "处理器")`, 哈伯 望远镜, 千禧 球场, 日暮 岛, 竹篙湾 检疫 中心. Apple Vision Pro, Quest Pro, MacBook Air → product.
  - A company name includes a following 游戏/集团 token.
  - The middle dot is its own op when it is a separate token: 詹姆斯 · 巴顿 · 朗埃克 → `"詹姆斯" "·" "巴顿" "·" "朗埃克"`. One token (海蒂·克隆) stays one op.
  - Quotation marks “ ” and 「 」 around an ordinary name are not ops. A quoted article headline after 一篇/新闻 → `publication` whose name includes every token and the 「 」.
  - Book-title marks 《 》: drop them by default; keep them in the tabloid text about newspapers, in news (《 纽约时报 》), in the title of the game the entry is about, and in lists of game or program names.
  - A title after a surname used as the name is part of it: 三井 镇长, 葛培理 牧师, 阿笠 博士.
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局), and so is an organization with its sub-body (全国 人大 常委会), or a learned society (俄罗斯 应用 飞碟学 学会 → academic-organization). An ordinal before it is `:ord`.
  - An award with an ordinal: `(award "北京" "十大" "杰出" "青年" :ord (ordinal-entity :value 4 :unit (届)))`.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`.
  - **A place inside a place nests with `:part-of`**: `(city "列治文" :part-of (local-region … :part-of (province "卑诗省")))`. 曼彻斯特 南部 → `(南部 :part-of (city "曼彻斯特"))`. 美国 西岸 → `(西岸 :part-of (country "美国"))`.
  - A game platform: 任天堂 DS 游戏 → `(游戏 :medium (product "任天堂" "DS"))`. Genre words → `:topic`.
  - A storm: 风暴 海葵 → `(natural-disaster "海葵" :ARG1-of (identity-91 :ARG2 (风暴)))`.
  - A quoted term for a command, stage or mode is not a name: 「 对话 」 指令 → `(指令 :purpose (对话-01))`.
  - An abbreviation in brackets: a Latin name (CRTC) → `:ARG1-of (identity-91 :ARG2 (organization "CRTC"))`; otherwise → `(identity-91 :ARG2 (ocha))`; with 简称 → 简称-01. An abbreviation glossing an ordinary term (虚拟 现实 VR) → `(现实 :mod (虚拟) :ARG1-of (identity-91 :ARG2 (vr)))`.
- **Entity types:**
  - Languages: 普通话, 粤语, 中文 → `(language "普通话")`. 以 普通话 广播 → `:medium (language …)`.
  - Companies (苹果, Meta, Oculus, 英特尔, 微软, Google, 城市 电视, BBC, IGN) → company. Channels and programs → broadcast-program. A news show, a series, an episode, a reality show or a concert tour → show.
  - Fictional peoples → ethnic-group. TARDIS or a ship → ship. A fictional island → island.
  - **News media are `newspaper`** (papers, news websites, 维基 新闻 → `(newspaper "维基" "新闻")`). 维基百科 → organization.
  - Teams in a competition → organization. Football clubs → sports-organization. A cup final → game. Bands → social-group.
  - 联合国 and its agencies, 世界 中央 厨房 → international-organization. Other NGOs and associations → organization; academies → academic-organization.
  - 大学/学院 → university (香港 中文 大学, 中大, 城大). A 美术馆 → museum.
  - 加沙 → local-region. 台湾, 中国 大陆 → country-region. Cities, provinces and states as usual. 欧洲 → continent; 中东 → world-region; 地球 → planet. Parks → park; 帝国大厦 → building.
  - Nationality: X 籍 → `(nationality …)`. As a modifier, a country is `:place` or `:mod (country …)`.
  - Armed forces: 哈马斯, 以色列 国防军, 解放军, 美国 空军 → armed-organization. 以军 → `(军队 :possessor-of (country "以色列"))`. Myanmar armies → military. 纳粹 → political-party.
  - A named war or operation → war. A named attack, an election or an exam (DSE, 香港 中学 文凭 考试) → event.
  - Government bodies: 国会, 联邦 国会 (→ `(government-organization "联邦" "国会")`), 政府, 铸币局 (美国 铸币局, 旧金山 铸币局), NASA, 白厅, 国务院, 中共 中央 国务院 → government-organization. 中国 政府 → `(government-organization "政府" :mod (country "中国"))` (`:possessor-of` also). A plain 当局/地方 政府 stays a word node.
  - 天主教 → religious-organization. Newspapers and magazines as above. Twitter → cultural-artifact. Devices and consoles → product. Diseases → disease. Video game → game.
  - Geographic coordinates → `(geographical-coordinate-entity :lat … :long …)`.
- **Persons, roles and pronouns:**
  - **An office or post: `(holder :ARG1-of (have-org-role-91/92 :ARG2 organization :ARG3 (title)))`; without a named holder, `(title :ARG3-of (have-org-role-92 :ARG2 org))`.** Never `:part-of`, `:place`, `:mod` or identity-91 for an office. Both -91 and -92 are accepted.
    - 美国 前 总统 柯林顿 → `(individual-person "柯林顿" :ARG1-of (have-org-role-91 :ARG2 (country "美国") :ARG3 (总统 :mod (前))))`.
    - 教宗 X → `:ARG3 (教宗)` with no ARG2. 已故 → `:ARG0-of (故-01)`.
    - A fictional power holder → identity-91 to `(者 :ARG0-of (掌权-01 …))`.
    - A list of posts in one organization shares one have-org-role node.
    - A member: `(成员 :ARG1-of (have-org-role-92 :ARG2 X))`.
    - Holding a post → `:aspect state`.
  - A professional description of a named person → `have-role-91 :ARG3`. Other appositions → identity-91 (导演 X, 超级 名模 X, 考生 兼 维基人 → identity-91 to 维基人 or `:mod (维基人)`).
  - Kinship and personal relations → have-rel-role-92 (or -91): `(X :ARG1-of (have-rel-role-92 :ARG2 Y :ARG3 (父)))`.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)` (individual-person also occurred). 他们 → plural. 我们 → 1st plural. 您 → `(person :refer-person 2nd)`. Non-human 它/之/此/其/这 → thing or a word node.
    - **A pronoun whose referent is named in the same sentence is that referent's variable.** For example: 主持人 为 海蒂·克隆 ， 她 会 …; 警方 认定 袭击者 是 阿比迪 ， 他 已 …; 遇上 七濑美雪 ， 并 决定 协助 她; 访问 一位 考生 ， 他 直言 … 其 压力.
    - 该 组织 → `(组织 :mod (该))`. 该刊 → `(刊 :mod (该))`.
  - A subject that is left out → no node, or `(implicit-argument)`; do not copy in a name from another sentence.
  - 两人/二人 → `(人 :quant 2)`. 夫妻 二 人 → `(人 :quant 2 :mod (夫妻))`.
  - X 等 人 → `(人 :example (and X (等)))` or `:ARG2-of (include-91 :ARG1 …)`.
  - A breakdown of a group (其中 27 人 为 儿童) → include-91. A plain 其中 before a noun → `:mod (其中)`. "X 之一" → `:ARG1-of (include-91 :ARG2 X)`. 其中 包括 A 、 B → `(noun :ARG0-of (包括-01 :ARG1 (and A B)))`.
  - Agent nouns: keep single tokens whole (工作者, 幸存者, 遇难者, 优胜者, 作者, 考生, 网民, 维基人). Split only two-token phrases and these compounds: 工作 人员 → `(人员 :ARG0-of (工作-01))`; 负责人 → `(人 :ARG0-of (负责-01))`; 死者, 读者, 袭击者 → `(者 :ARG0-of …)`; 受害者 → `(者 :ARG1-of (受害-01))`; 掌权者, 抄袭者 and 生还者 the same way.
- **Compounds of modifier + head:**
  - Split the usual ones: 关键词 → `(词 :mod (关键))`; 小游戏 → `(游戏 :mod (小))`; 炸弹 袭击 → `(袭击-01 :instrument (炸弹))`; 恐怖袭击 → `(袭击-01 :mod (恐怖))`.
  - Do not split: 生命条, 名侦探, 本季, 本集, 每队, 时装周, 新币, 铸造量, 坏事, 男女, 首款, 返校生, 邻国, 各地, 贞节牌坊, 时尚之都, 剧中, 黑帮, 常客, 关键字, 概念图, 俯视图, 障碍物, 女方, 男方, 婚后, 党组织, 大操大办, 重男轻女, 本末倒置, 陋习, 小宇宙.
  - 发行量 → `(量 :quant-of (发行-01 …) …)`. 销量 stays one node.
  - 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 …)))`. 每队 设计师 → `(设计师 :part (每队))`.
  - Material: 银质 硬币 → `(硬币 :material (银质))`; 铜质 分币 → `:material (铜质)`.
  - Subject-matter modifiers are often `:topic` (庆典 活动, 管乐 大赛, 柯南 结局).
  - Coordinated attributes of one noun → two `:mod`. A modifier shared by two coordinated nouns → one node.
  - Parts of a newspaper, show or game → `:part-of` the whole.
- **Stative adjectives that have an entry are events with their subject as `:ARG0`:** 奇怪-01, 真实-01, 不同-01, 特殊-01, 严重-01, 有限-01, 大-01, 低-01, 强大-01, 必要-01, 安全-01, 著名-01, 众多-01, 不足-01, 可疑-01, 顺利-01, 困难-01, 痛苦-01, 坚定-01, 薄-01, 相同-01.
  - Use have-mod-91 only for words the lookup does not find (版本 不 统一 → `(have-mod-91 :ARG1 (版本) :ARG2 (统一) :polarity -)`).
  - **Attributive adjectives before a noun are plain `:mod (word)`** (有名 的 牌坊, 统一 标准, 不同 地区 → `(地区 :mod (不同))`, 显著 区别, 惊人 的 14 万元). Exceptions: 奇怪 事件, 真实 身份, 可疑 事物, 特殊 调查 → `:ARG0-of (…-01)`.
  - Degree words (很, 非常, 十分, 极其, 极为, 相当, 莫大) → `:degree intensifier` (`:degree (word)` also occurred). Downtoners → `:degree downtoner`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`. 最后 一 X is an ordinal.
  - Emphatic 更 on a verb → `:mode expressive` or dropped.
- **Reported speech:**
  - The content of 称/表示/指出/认为/宣布/说/写道/报导/坚持/宣称/指/声称/表明/直言/告诉 is ARG1 of the reporting verb. 对/向 X 表示 → `:ARG2 X`.
  - 声称 自己 是 X 的 人 → `(individual-person :ARG0-of (声称-01 :ARG1 X))`.
  - X 引用 报导 ， content → `(引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 content))`.
  - X 报道 称 ： content → `(称-02 :ARG0 (报道-01 :ARG0 X) :ARG1 content)`.
  - 据 X 报告 , Y → `(报告-01 :ARG0 X :ARG1 Y)` as the root. 据 X 所言 → 言-02. 据 照片 显示 → 显示-01 as the root. With no verb → `:source X`.
  - 据传 → `:mod (据传)` on the event, or `(传-01 :ARG1 event)`.
  - "X 是 指 Y" → identity-91 with no 指 node. 指 (claims) → 指-02.
  - A news item described by its content → `(新闻 :ARG1-of (identity-91 :ARG2 content))`.
  - 是否 X → `(truth-value :polarity-of X)`. A choice between two clauses → `umr-choice`. 如何/为何/谁/什么 → `umr-unknown`.
  - 报称 → `(报-01 :ARG1 (称-02 …))`.
- **Discourse connectives:**
  - **因为/由于 X ，所以/于是 Y and X 致使/导致/造成 Y → `(have-cause-91 or have-reason-91 :ARG1 Y :ARG2 X)`.** The 彩礼 gold also kept 导致-01 as the root in 由于 X ， 导致 Y (`(导致-01 :ARG0 X :ARG1 Y)`). Write no 致使 or 于是 node. Keep 导致-01/造成-01 inside a relative clause.
  - 因此/因而 → have-reason-91. A sentence-initial 因此 with the cause in the previous sentence → `(Y :reason (thing …))`.
  - 原来 ， X → `(have-reason-91 :ARG1 (implicit-predicate) :ARG2 X)`.
  - 考虑 到 X / 鉴于 X → `:reason X` on the main event.
  - 因/因为/由于 X with no 所以 → `(Y :reason X)` or `(Y :cause X)`. 在 X 下 (在 疫情 反复 震荡 下) → `:cause X` or `:temporal X`.
  - but-91: the clause after 但/然而/不过/可是 is `:ARG2`.
    - A sentence-initial 但 that is kept → `(but-91 :ARG2 clause)`, with no ARG1. Within one sentence, "A ， 但 B" → `(but-91 :ARG1 A :ARG2 B)`.
    - "A ， B ， 但 C" → `(and A B (but-91 :ARG2 C))`.
    - 虽然/尽管 X ，但 Y → but-91.
    - A sentence-initial 不过/然而 with no contrast inside the sentence is usually dropped.
  - **Two parallel clauses about different subjects that contrast** (微软 、 Google 等 陆续 投入 X ， 苹果 就 没有 Y; 而 X 则 Y) → `(contrast-91 :ARG1 first :ARG2 second)`; and-contrast also occurred. Drop 则.
  - A plain clause-linking 而 → `and`.
  - **A sentence-initial "和 X 相同 ， Y" (as rumoured) → an op of its own: `(and (相同-01 :ARG1 (传闻 …)) Y …)`.**
  - 尽管 X after the main clause → `:concession`. 不是 X 而是 Y → `and-but`. 而非 X → `(but-91 :ARG2 (X :polarity -))` or `:substitute`.
  - 若/如果 X，Y and 只有 X 才 Y → `(have-condition-91 :ARG1 Y :ARG2 X)`. In a game rule, 当 X 时 → `:temporal`.
  - 随着 X → `:temporal (随着 :op1 X)`. 恰逢 X → `:temporal (恰逢 :op1 X)`.
  - Purpose: 为/为了/以便/以 X → `:purpose X`. 为 X 建/设计 (for someone) → `:affectee X`. 通过 立法 → `:medium`; 通过 谈判 → `:manner`.
  - **除了 X 外 , (还) Y → `:subtraction X` on Y, or `(subtract-91 :ARG1 Y :ARG2 X)`.**
  - A sentence-initial 如/例如 → `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)` or `(implicit-argument :example clause)`.
  - 此外/另外/同时 at the start of a sentence are often dropped, or written as `:temporal (同时)`.
  - 首先/然后 是 X 问题 ， clause → `(exist-91 :ARG1 (问题 :topic X :ARG1-of (identity-91 :ARG2 clause)))`.
  - **`consecutive` vs `and`:**
    - Use `consecutive` when the text marks a sequence (然后/随后/之后/结果/后来/于是), and in a plot summary for successive narrative actions.
    - Use `and` elsewhere: news reports, rules, encyclopedia entries, biographies and reviews. The coin gold used `consecutive` for 1889 年 停产 ， 国会 在 次年 中止 … (two dated, ordered events).
  - Between nouns: 并/且/和/及/、 → `and`; 或 → `or`. Examples after 如/等 → `:example (and … (等))`.
  - 分别 with two dates → two events, with no 分别 node.
  - "X 受 Y 影响" → `(影响-01 :ARG0 Y :ARG1 X)`.
- **Adverbs:**
  - Usually drop 并, 则, 都, 也, 亦, 还, 仍, 首先, 已/已经, 遂, 完全, 就, 便, 又, 仅 and 终于. If you write them, use `:mod (word)`. Keep 曾, 同样, 甚至, 正好, 却, 只/只能, 基本上 and 再也 as `:mod (word)`.
  - 不料 → `:manner`. 幸好 → `:mod`.
  - Time words → `:temporal (word)`: 最终, 最后, 之后, 立刻, 后来, 当时, 此前, 一直, 即将, 此时, 最近, 先.
  - Manner words → `:manner`: 亲自, 一同, 纷纷, 公开, 逐步, 陆续 (`:mod` also), 直接, 秘密, 重新, 自主, 扎实, 反复, 专门.
  - Frequency words (经常, 有时, 通常, 每天, 多次, 再次) → `:frequency` (the 彩礼 gold also wrote `:manner (通常)`).
- **Locatives:**
  - 在 X 上/中/下/内 (a physical place) → `:place (上/中/下/内 :op1 X)`. When X is an event or a process → `:temporal`. With an event noun or an abstract thing (事件, 演唱会, 宴会, 活动, 大会, 游戏) → drop 中/上: `:place (活动 …)`.
  - In a fiction: 剧中 → `:place (剧中)`. 本次 挑战 as the setting → `:place (挑战 :mod (本次))`.
  - A part of a place: 加沙 南部 的 医院 → `(医院 :part (南部 :part (local-region "加沙")))`.
  - **有 with a part of an object as its place (周围 有 花环, 头盔 的 正面 有 一 面 荧幕) → `(have-91 :ARG1 object :ARG2 thing :place (正面/周围))`**, not exist-91 with the part as ARG1. 在 中国 民间 有 一种 习俗 was also have-91 with `:place (民间 …)`.
  - "X 就 在 Y 周围" → have-location-91 or have-place-91. 所在 的 X → 所在-01 or have-location-91.
  - Moving to a place → `:goal`.
  - An ordinal with a classifier keeps the classifier as `:unit`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 并非/不是 B → identity-91 with `:polarity -`.
    - The first sentence of an entry, "X 是 一个 … 节目/游戏 ， 在 date 首播/发布" → one identity-91 root, with the second clause as a relative on B.
    - **"X 是 由 A 设计 的 Y" → the verb is the root, even when more relative clauses follow:** 3 美元 金币 是 由 … 朗埃克 设计 ， 1853 年 … 获得 授权 ， 于 … 生产 的 一种 金币 → `(设计-01 :ARG0 (朗埃克 …) :ARG1 (金币 … :ARG0-of (获得-01 …) :ARG1-of (生产-01 …)))`. Never identity-91 there.
    - "X 是 为了 Y" → `(identity-91 :ARG1 X :purpose Y)` (这种 金币 是 为了 方便 人们 购买 邮票).
  - **A price: 推出 X ， 定价 N → `(推出-01 … :ARG1 (X :ARG1-of (have-value-91 :ARG2 (monetary-quantity …))))`, with no separate 定价 clause.** 价格 为 N after a clause about the product → the same have-value-91 on the product. A stand-alone "Y 则 定价 为 N" sentence was 定价-01.
  - X 成为 Y → `(成为-01 :ARG1 X :ARG2 Y)`.
  - **有 with an owner → have-91, never exist-91** (ARG1 owner and ARG2 thing; ARG0/ARG1 also accepted). 这种 硬币 存在 多种 年份 版本 → have-91 too. Exception: 此 游戏 有 两个 结局 was exist-91.
  - "本季 有 16 位 设计师 争取 X" (有 introducing a subject) → no have/exist node.
  - exist-91: a bare place with something in it (地区 内 有 10 座 牌坊; 尸体 附近 有 炸弹), "A 和 B 没有 关系", and a feature written as 具有 … 特征.
  - 位于 as a main clause → 位于-01 or have-place-91.
  - Passive: 获 X 发放 牌照 → `(获-01 :ARG0 recipient :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 X)))`. A plain 被 X verb → the verb with X as its agent.
  - A relative clause on a noun is a predicate on that noun: `(地点 :place-of (袭击-01 …))`.
- **Quantities and classifiers:** put `:quant` and `:unit` on the counted noun; the measure word is never the head.
  - 7 名 人道 工作者 → `(工作者 :quant 7 :unit (名) :mod (人道))`. 一种 金币 → `(金币 :quant 1 :unit (种))`.
  - Coins by face value: `(金币 :quant 3 :unit (美元))`. A price or sum on its own → monetary-quantity. A sum attached to a noun → identity-91, have-value-91 or 价值-01.
  - 超过 N 枚 → `(超过-01 :ARG1 (金币 :quant 100000 :unit (枚)))` or as a quantity.
  - 约 N → `(约 :op1 N)`. N 左右 → `(左右 :op1 N)`. N 多 → `(多 :op1 N)`. 至少 N → `:mod (至少)`.
  - Distances → distance-quantity (15 吋 also: `:quant 15 :unit (吋)` on the noun). Percentages → percentage-entity. Earthquakes → seismic-quantity.
  - Scores → score-on-scale-91 or score-entity.
  - Stock prices: 跌 百分之 0.8 → `(跌-01 :ARG0 (股价 …) :ARG1 (percentage-entity :value 0.8))`.
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`. 视 X 为 Y → 视-02.
  - 开始/继续 + verb → the verb as ARG1.
  - 让/使 + person + verb → `(让-02 :ARG0 causer :ARG1 person :ARG2 verb)`.
  - 在 X 的 护送 下 → `:manner (护送-01 :ARG0 X)`.
  - 无需/难以 + verb → the verb with `:polarity -`. Negation 不/未/没 → `:polarity -`. Words with their own entries: 不同-01, 不再-01, 不足-01, 不知-01, 不错-01, 不敌-01, 不解-01.
  - Casualties: `(死亡-01 :ARG1 (人 :quant 23))`; 身亡-01 and 受伤-01 take ARG0.
  - Weather: 水浸 → `(浸-01 :ARG2 (水))`.
  - Episodes and game mechanics: identity-91 and `state`.
- **Demonstratives and possession:** 此/这/该/这种/本次 X → `(X :mod (word))`. 这种 硬币 may also be `(硬币 :mod (这) :unit (种))`. 所有/许多/大量/部分/大部分/一些 → `:quant` or `:mod`. X 的 Y → `(Y :possessor X)` (`:possessor-of` also accepted). A non-owner X 的 Y → `:mod X`. Members → `:part`. Body parts → `:part-of`.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`, including announcements (发布, 推出, 表示, 直言), 称为, 发现, 变成 and 受伤.
  - Ongoing actions → `activity`. 继续-01 → `endeavor` or `activity`.
  - States, identity, have-91/exist-91/have-value-91, 须-01/需要-02, 让-02, 认为, 满意, 喜欢, 感兴趣 and holding a post → `state`.
  - In a game description, the purpose of a command → `process`; the steps of the game's definition → `performance`.
  - Repeated or customary acts (broadcasting, a paper's routines, policies, regular work, customs such as 彩礼 being given or returned) → `habitual`.
  - Attempts and plans → `endeavor`; the attempted, planned or future event → `process`.
- **Temporal triples. `(A :before B)` means B is earlier than A; `(A :after B)` means B is later than A. The reference comes first.**
  - Every event and every date-entity needs a temporal triple. Never give one to an `and`/`consecutive` node.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` plus `(date :contained X)`.
  - Present descriptions and general facts → `(document-creation-time :overlap X)` or `(present-reference :overlap X)`.
  - **News reports, encyclopedia entries and summaries: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it**; do not chain sentence roots to each other.
  - A story's plot summary: chain the main event of each sentence to the next one, `(previous-main :after next-main)`.
  - Inside a sentence: "X 后 Y" → `(X :after Y)`. Simultaneous events → `:overlap`. A purpose → `(main :overlap sub)`. A `:temporal` event → `(X :contained main)`. Reported content → `(report :before content-event)`. An earlier relative-clause event → `(main :before rel-event)`.

The practice material is given to you in 12 parts; this is part 2. The current notes already hold what you wrote from the earlier parts.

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
    :ARG0 (s1e / 地震
        :mod (s1m / 逆冲))
    :place (s1j / 近海
        :part-of (s1c / county
            :name (s1cn / name :op1 "花莲" :op2 "县")
            :part-of (s1r / country-region
                :name (s1rn / name :op1 "台湾"))))
    :temporal (s1d / date-entity
        :year 2024
        :month 4
        :day 3
        :dayperiod (s1u / 上午)
        :time (s1t / h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2s / 显示-01
    :ARG0 (s2z / 资料
        :mod (s2g / 观测)
        :possessor (s2q / government-organization
            :name (s2qn / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2a / and
        :op1 (s2w / 位于-01
            :ARG0 (s2zd / 震中)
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
                :mod (s2e / 地震))
            :ARG1 (s2k / seismic-quantity
                :quant 7.2
                :scale (s2ml / ml))
            :aspect state)
        :op3 (s2i / identity-91
            :ARG1 (s2sd / 深度
                :mod (s2zy / 震源))
            :ARG2 (s2dq / distance-quantity
                :quant 15.5
                :unit (s2u3 / 千米))
            :aspect state)
        :op4 (s2o / 观测-01
            :ARG1 (s2n / and
                :op1 (s2e2 / 烈度
                    :quant 6
                    :mod (s2ql / 强)
                    :mod (s2zd2 / 最大)
                    :part-of (s2fj / 分级
                        :mod (s2dz / 地震)
                        :possessor s2q))
                :op2 (s2e3 / 烈度
                    :quant 8
                    :unit (s2u4 / 度)
                    :part-of (s2tb / 表
                        :mod (s2ld2 / 烈度)
                        :mod (s2d3 / 地震)
                        :mod (s2mj / 麦加利))))
            :place (s2xl / county
                :name (s2xln / name :op1 "秀林" :op2 "乡")
                :part-of (s2h / county
                    :name (s2hn / name :op1 "花莲" :op2 "县")))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG1 (s3a / 警报
        :quant 2
        :unit (s3z / 则)
        :mod (s3j / 国家级))
    :place (s3r / region
        :name (s3rn / name :op1 "全" :op2 "台"))
    :temporal (s3q / 期间
        :op1 (s3e / 地震))
    :temporal (s3o / and
        :op1 (s3d1 / date-entity
            :dayperiod (s3u / 上午)
            :time (s3t1 / h07m58s18))
        :op2 (s3d2 / date-entity
            :time (s3t2 / h07m58s24)))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4e / 地震
            :mod (s4m / 该)
            :mod (s4ci / 次))
        :ARG1 (s4b / and
            :op1 (s4l / 罹难-01
                :ARG1 (s4p1 / 人
                    :quant 17)
                :aspect performance)
            :op2 (s4s / 受伤-01
                :ARG0 (s4p2 / 人
                    :quant 1155)
                :aspect performance)
            :op3 (s4g / 留置-01
                :ARG1 (s4p3 / 人
                    :quant 37)
                :aspect state)
            :op4 (s4j / 失联-00
                :ARG0 (s4p4 / 人
                    :quant 2)
                :aspect state))
        :place (s4r / region
            :name (s4rn / name :op1 "全" :op2 "台"))
        :temporal (s4x / 截至
            :op1 (s4d / date-entity
                :year 2024
                :month 4
                :day 13
                :time (s4t / h11m45)))
        :aspect performance)
    :op2 (s4o / or
        :op1 (s4h / 倒塌-01
            :ARG0 (s4f / 房屋
                :quant (s4mu / 多)
                :unit (s4dn / 栋))
            :aspect performance)
        :op2 (s4hd / 半倒-00
            :ARG0 s4f
            :aspect performance))
    :op3 (s4k / 损毁-01
        :ARG1 (s4i / 基建
            :ARG2-of (s4in / include-91
                :ARG1 (s4l2 / and
                    :op1 (s4dl / 道路
                        :quant (s4xd / 许多))
                    :op2 (s4qd / 桥梁)
                    :op3 (s4ls / 流水线
                        :mod (s4ws / 维生))
                    :op4 (s4xx / 学校)
                    :op5 (s4dg2 / 等))))
        :extent (s4pd / 程度
            :mod (s4bt / 不同))
        :aspect performance)
    :op4 (s4dg / have-degree-91
        :ARG1 (s4z / 灾情
            :part-of (s4dc / 东部
                :part-of (s4tw / country-region
                    :name (s4tn / name :op1 "台湾"))))
        :ARG2 (s4v / 严重-01
            :ARG0 s4z
            :aspect state)
        :ARG3 (s4mx / 最为)))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5t / 停驶-00
        :ARG0 (s5a / and
            :op1 (s5r1 / railway-line
                :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5r2 / 高铁)
            :op3 (s5r3 / 系统
                :mod (s5j / 捷运)
                :mod (s5ge / 各)))
        :temporal (s5y / 一度)
        :manner (s5q / 全面)
        :reason (s5s / 适逢-01
            :ARG0 (s5f / 发生-01
                :ARG0 (s5e / 地震)
                :aspect performance)
            :ARG1 (s5h / 时段
                :mod (s5tx / 通勤)
                :mod (s5g / 高峰))
            :aspect state)
        :aspect performance)
    :op2 (s5k / 启动-01
        :ARG0 (s5ye / 业者
            :mod (s5kk / 客运)
            :quant (s5du / 多家))
        :ARG1 (s5jb / 接驳
            :mod (s5ls / 临时))
        :purpose (s5y2 / 疏运-00
            :ARG1 (s5rc / 人潮
                :mod (s5tx2 / 通勤))
            :aspect process)
        :temporal (s5ho / 后续)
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
    :reason (s6y / 影响-01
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
            :ARG0-of (s7d / 达-01
                :ARG0 (s7g / 规模)
                :ARG1 (s7h / 以上
                    :op1 7.0)
                :aspect state))
        :place (s7r / country-region
            :name (s7rn / name :op1 "台湾"))
        :duration (s7j / 间
            :op1 (s7q / temporal-quantity
                :quant 50
                :unit (s7y / 年)
                :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e2 / 地震
            :mod (s7z / 最近)
            :quant 1
            :unit (s7u2 / 次)
            :mod (s7m / 震级
                :mod (s7h2 / 以上
                    :op1 7.0)))
        :ARG2 (s7e3 / earthquake
            :name (s7n / name :op1 "恒春" :op2 "地震")
            :temporal (s7dt / date-entity
                :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 争议-00
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 贴出-01
        :ARG0 (s9p / individual-person
            :name (s9n / name :op1 "傅崐萁")
            :mod (s9nat / 籍
                :mod (s9pp / political-party
                    :name (s9pn / name :op1 "中国" :op2 "国民党")))
            :ARG1-of (s9h / have-org-role-91
                :ARG2 (s9co / county
                    :name (s9cn / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9w / 委员
                    :mod (s9li / 立法))))
        :ARG1 (s9z / 状况
            :mod (s9zz / 灾情)
            :possessor (s9zi / 自家))
        :place (s9fb / cultural-artifact
            :name (s9fn / name :op1 "Facebook"))
        :temporal (s9d / date-entity
            :year 2024
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9s / 散落-01
        :ARG1 (s9o / 物品
            :place (s9in / 中
                :op1 (s9wu / 屋)))
        :place (s9di / 地
            :quant 1)
        :aspect performance)
    :op3 (s9y / 外宿-00
        :ARG0 s9p
        :companion (s9q / individual-person
            :name (s9qn / name :op1 "徐榛蔚")
            :ARG1-of (s9r / have-rel-role-91
                :ARG2 s9p
                :ARG3 (s9qi / 妻子))
            :ARG1-of (s9o2 / have-org-role-91
                :ARG2 s9co
                :ARG3 (s9xz / 县长)))
        :manner (s9ho / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / consecutive
    :op1 (s10b / 批评-01
        :ARG0 (s10w / 网友
            :mod (s10d / 大批))
        :ARG1 (s10p / individual-person
            :name (s10pn / name :op1 "傅崐萁"))
        :ARG2 (s10c / and
            :op1 (s10sh / 收-01
                :ARG0 s10p
                :ARG1 (s10li / 礼)
                :result (s10so / 手软-00)
                :aspect state)
            :op2 (s10i / identity-91
                :ARG1 (s10th / thing)
                :ARG2 (s10mz / 民脂民膏)
                :aspect state))
        :temporal (s10af / 后
            :op1 (s10fb / 发布-01
                :ARG1 (s10v / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10y / 移除-00
        :ARG0 s10p
        :ARG1 s10v
        :temporal (s10sj / 随后)
        :aspect performance)
    :op3 (s10x / 表示-01
        :ARG0 s10p
        :ARG1 (s10h / and
            :op1 (s10hc / have-condition-91
                :ARG1 (s10xz / 息灾-00
                    :ARG0 (s10we / person
                        :refer-person 1st
                        :refer-number plural)
                    :aspect process)
                :ARG2 (s10mu / 须-01
                    :ARG0 s10we
                    :ARG1 (s10xf / 惜福-00
                        :ARG0 s10we
                        :aspect process)
                    :aspect state)
                :temporal (s10yl / 以来
                    :op1 (s10zg / 自古))
                :temporal (s10dn / 大灾大难))
            :op2 (s10hy / 祸延-00
                :ARG0 (s10ky / 口业
                    :quant (s10rh / 任何)
                    :ARG1-of (s10zo / 造-01
                        :aspect performance))
                :ARG1 (s10zs / 子孙)
                :aspect process))
        :temporal (s10jd / 接受-01
            :ARG0 s10p
            :ARG1 (s10fw / 访问-01
                :ARG0 (s10m / 媒体)
                :ARG1 s10p
                :aspect performance)
            :temporal (s10dd / date-entity
                :year 2024
                :month 4
                :day 6)
            :aspect performance)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11m / 议员
        :quant 28
        :unit (s11u / 位)
        :ARG2-of (s11in / include-91
            :ARG1 (s11a / and
                :op1 (s11p / individual-person
                    :name (s11pn / name :op1 "张维倩")
                    :ARG1-of (s11h / have-org-role-91
                        :ARG2 (s11o / political-organization
                            :name (s11on / name :op1 "新北市" :op2 "议会" :op3 "民主" :op4 "进步" :op5 "党" :op6 "党团"))
                        :ARG3 (s11z / 总召)))
                :op2 (s11e / 等))))
    :ARG1 (s11d / 捐出-01
        :ARG0 s11m
        :ARG1 (s11s / 薪资
            :ARG1-of (s11i / identity-91
                :ARG2 (s11q / monetary-quantity
                    :quant 2000
                    :unit (s11y / 元)))
            :mod (s11pe / 每人))
        :extent (s11q2 / monetary-quantity
            :quant 5.6
            :unit (s11w / 万元)
            :mod (s11g / 共))
        :aspect performance)
    :temporal (s11dt / date-entity
        :year 2024
        :month 4
        :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12d / and
        :op1 (s12c / 对比-01
            :ARG0 (s12w / individual-person
                :name (s12wn / name :op1 "王如意")
                :ARG1-of (s12hr / have-org-role-91
                    :ARG2 (s12of / 办公室
                        :mod (s12gh / 国会)
                        :possessor (s12z / individual-person
                            :name (s12zn / name :op1 "张启楷")
                            :ARG1-of (s12h2 / have-org-role-91
                                :ARG2 (s12pt / political-party
                                    :name (s12ptn / name :op1 "台湾" :op2 "民众" :op3 "党"))
                                :ARG3 (s12wy / 委员
                                    :mod (s12lf / 立法)))))
                    :ARG3 (s12zr / 主任)))
            :instrument (s12sd / 所得
                :ARG1-of (s12j / 捐-01
                    :ARG0 (s12zy / 职员
                        :mod (s12qt / 全体)
                        :part (s12cc / organization
                            :name (s12cn / name :op1 "金门县" :op2 "议会")))
                    :ARG1 (s12xz / 薪资
                        :quant 1
                        :unit (s12ri / 日))
                    :aspect performance))
            :aspect performance)
        :op2 (s12ch / 称-02
            :ARG0 s12w
            :ARG1 (s12lp / 离谱-00
                :ARG0 (s12je / 金额
                    :ARG1-of (s12i / identity-91
                        :ARG2 (s12m / monetary-quantity
                            :quant 5.6
                            :unit (s12wy2 / 万元))))
                :degree intensifier
                :aspect state)
            :aspect performance))
    :op2 (s12zk / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12id / identity-91
            :ARG1 (s12fy / 发言
                :possessor s12w)
            :ARG2 (s12ls / 勒索
                :mod (s12dd / 道德))
            :aspect state)
        :temporal (s12qh / 其后)
        :aspect performance)
    :op3 (s12yy / 引用-01
        :ARG0 (s12wm / 网民)
        :ARG1 (s12yl / 言论-01
            :ARG0 (s12kw / individual-person
                :name (s12kn / name :op1 "柯文哲")
                :ARG1-of (s12h3 / have-org-role-91
                    :ARG2 (s12pr / 党
                        :possessor s12z)
                    :ARG3 (s12zx / 主席)))
            :ARG1 (s12ct / and
                :op1 (s12ta / 讨厌-01
                    :ARG0 s12kw
                    :ARG1 (s12ju / 捐-01
                        :ARG1 (s12xs / 薪水
                            :ARG1-of (s12xi / identity-91
                                :ARG2 (s12tq / temporal-quantity
                                    :quant 1
                                    :unit (s12ym / 月))))
                        :temporal (s12yu / 遇到-01
                            :ARG1 (s12zd / 灾难
                                :ARG2-of (s12in / include-91
                                    :ARG1 (s12dzl / and
                                        :op1 (s12dz / 地震)
                                        :op2 (s12dg / 等))))
                            :aspect performance)
                        :aspect performance)
                    :degree intensifier
                    :aspect state)
                :op2 (s12qq / and
                    :op1 (s12tn / 贪污-01
                        :ARG0 s12kw
                        :polarity -
                        :aspect performance)
                    :op2 (s12hv / have-91
                        :ARG1 s12kw
                        :ARG2 (s12qn / 钱
                            :quant (s12dl / 多)
                            :mod (s12nm / 那么))
                        :manner (s12um / umr-unknown)
                        :aspect state)))
            :temporal (s12rn / 任内
                :mod (s12sc / 台北市长))
            :temporal (s12gq / 过往)
            :aspect performance)
        :purpose (s12pp / 批评-01
            :ARG0 s12wm
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13z / individual-person
        :name (s13zn / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13r / 人
                    :mod (s13m / 每个))
                :ARG1 (s13dn / umr-unknown)
                :aspect performance)
            :ARG2 (s13x / 心意
                :quant 1
                :unit (s13f / 份))
            :temporal (s13jg / 节骨眼
                :mod (s13zh / 这)
                :topic (s13jy / 救灾-01
                    :aspect activity))
            :aspect state)
        :op2 (s13e / exist-91
            :ARG2 (s13w / 问题
                :topic (s13dd / 多少))
            :polarity -
            :aspect state)
        :op3 (s13ya / have-concessive-condition-91
            :ARG1 (s13yx / 一心-00
                :ARG0 (s13t / 人
                    :mod (s13tw / country-region
                        :name (s13tn / name :op1 "台湾"))
                    :mod (s13z2 / 咱)
                    :quant (s13dj / 大家))
                :aspect state)
            :ARG2 (s13wu / and
                :op1 (s13wz / 物质)
                :op2 (s13js / 精神))))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (document-creation-time :before s2s)
               (s2s :overlap s2w)
               (s2s :overlap s2d)
               (s2s :overlap s2i)
               (s2s :overlap s2o)
               (document-creation-time :before s3f)
               (document-creation-time :before s3d1)
               (document-creation-time :before s3d2)
               (s3d1 :overlap s3f)
               (document-creation-time :before s4d)
               (s4d :overlap s4c)
               (s4c :overlap s4l)
               (s4c :overlap s4s)
               (s4c :overlap s4g)
               (s4c :overlap s4j)
               (s4c :overlap s4h)
               (s4c :overlap s4hd)
               (s4c :overlap s4k)
               (s4c :overlap s4v)
               (document-creation-time :before s5t)
               (s5t :after s5k)
               (s5t :overlap s5s)
               (s5s :overlap s5f)
               (s5k :overlap s5y2)
               (document-creation-time :before s6f)
               (s6f :before s6y)
               (document-creation-time :before s7f)
               (s7f :overlap s7d)
               (document-creation-time :before s7dt)
               (s7dt :overlap s7i)
               (document-creation-time :overlap s8a)
               (document-creation-time :before s9d)
               (s9d :overlap s9t)
               (s9t :overlap s9s)
               (s9t :after s9y)
               (document-creation-time :before s10dd)
               (s10dd :overlap s10jd)
               (document-creation-time :before s10b)
               (s10b :after s10y)
               (s10y :after s10x)
               (s10b :before s10fb)
               (s10b :overlap s10sh)
               (s10b :overlap s10i)
               (s10x :overlap s10jd)
               (s10jd :overlap s10fw)
               (s10x :overlap s10hc)
               (s10hc :overlap s10xz)
               (s10hc :overlap s10mu)
               (s10mu :overlap s10xf)
               (s10x :overlap s10hy)
               (s10hy :after s10zo)
               (document-creation-time :before s11dt)
               (s11dt :overlap s11x)
               (s11x :after s11d)
               (document-creation-time :before s12c)
               (s12c :overlap s12j)
               (s12c :overlap s12ch)
               (s12ch :overlap s12lp)
               (document-creation-time :before s12zk)
               (s12zk :overlap s12id)
               (document-creation-time :before s12yy)
               (s12yy :before s12yl)
               (s12yy :overlap s12pp)
               (s12yl :overlap s12ta)
               (s12ta :overlap s12ju)
               (s12ju :overlap s12yu)
               (s12yl :overlap s12tn)
               (s12yl :overlap s12hv)
               (document-creation-time :before s13c)
               (s13c :overlap s13i)
               (s13i :overlap s13j)
               (s13i :overlap s13jy)
               (s13c :overlap s13e)
               (s13c :overlap s13yx))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2s)
            (author :full-affirmative s2w)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2o)
            (author :full-affirmative s3f)
            (author :full-affirmative s4c)
            (author :full-affirmative s4l)
            (author :full-affirmative s4s)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4h)
            (author :full-affirmative s4hd)
            (author :full-affirmative s4k)
            (author :full-affirmative s4dg)
            (author :full-affirmative s4v)
            (author :full-affirmative s5t)
            (author :full-affirmative s5s)
            (author :full-affirmative s5f)
            (author :full-affirmative s5k)
            (author :full-affirmative s5y2)
            (author :full-affirmative s6f)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s8a)
            (author :full-affirmative s9t)
            (author :full-affirmative s9s)
            (author :full-affirmative s9y)
            (author :full-affirmative s10b)
            (author :full-affirmative s10sh)
            (author :full-affirmative s10i)
            (author :full-affirmative s10fb)
            (author :full-affirmative s10y)
            (author :full-affirmative s10x)
            (author :full-affirmative s10hc)
            (author :full-affirmative s10xz)
            (author :full-affirmative s10mu)
            (author :full-affirmative s10xf)
            (author :full-affirmative s10hy)
            (author :full-affirmative s10zo)
            (author :full-affirmative s10jd)
            (author :full-affirmative s10fw)
            (author :full-affirmative s11x)
            (author :full-affirmative s11d)
            (author :full-affirmative s12c)
            (author :full-affirmative s12j)
            (author :full-affirmative s12ch)
            (author :full-affirmative s12lp)
            (author :full-affirmative s12zk)
            (author :full-affirmative s12id)
            (author :full-affirmative s12yy)
            (author :full-affirmative s12yl)
            (author :full-affirmative s12ta)
            (author :full-affirmative s12ju)
            (author :full-affirmative s12yu)
            (author :full-negative s12tn)
            (author :full-affirmative s12hv)
            (author :full-affirmative s12pp)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-affirmative s13jy)
            (author :full-negative s13e)
            (author :full-affirmative s13yx))
    :coref ((s1e :same-event s2e)
            (s2e :same-event s3e)
            (s3e :same-event s4e)
            (s4e :same-event s5e)
            (s5e :same-event s6e)
            (s1f :same-event s5f)
            (s1c :same-entity s2h)
            (s1c :same-entity s9co)
            (s1r :same-entity s4tw)
            (s1r :same-entity s7r)
            (s7r :same-entity s13tw)
            (s3r :same-entity s4r)
            (s9p :same-entity s10p)
            (s9t :same-event s10fb)
            (s11q2 :same-entity s12m)
            (s12z :same-entity s13z)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发生-01
    :ARG0 (s1e / 地震
        :mod (s1m / 逆冲))
    :place (s1j / 近海
        :part-of (s1c / county
            :name (s1n1 / name :op1 "花莲" :op2 "县")
            :part-of (s1t / country-region
                :name (s1n2 / name :op1 "台湾"))))
    :temporal (s1d / date-entity
        :year 2024
        :month 4
        :day 3
        :dayperiod (s1u / 上午)
        :time (s1h / h07m58s09))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 显示-01
    :ARG0 (s2d0 / 资料
        :mod (s2o / 观测)
        :possessor (s2g / government-organization
            :name (s2n1 / name :op1 "中央" :op2 "气象署")))
    :ARG1 (s2and / and
        :op1 (s2a / 位于-01
            :ARG0 (s2z / 震中)
            :ARG1 (s2co / and
                :op1 (s2c1 / geographical-coordinate-entity
                    :lat 23.77)
                :op2 (s2c2 / geographical-coordinate-entity
                    :long 121.66))
            :aspect state)
        :op2 (s2b / 达到-01
            :ARG0 (s2zj / 震级
                :mod (s2l / 里氏)
                :possessor (s2e2 / 地震
                    :mod (s2q / 其)))
            :ARG1 (s2ml / 级
                :quant 7.2
                :mod (s2m / ml))
            :aspect performance)
        :op3 (s2c / identity-91
            :ARG1 (s2sd / 深度
                :possessor (s2sy / 震源))
            :ARG2 (s2dq / distance-quantity
                :quant 15.5
                :unit (s2k / 千米))
            :aspect state)
        :op4 (s2d / 观测-01
            :ARG0 (s2r / thing)
            :ARG1 (s2and2 / and
                :op1 (s2i1 / 烈度
                    :mod (s2zd / 最大)
                    :mod (s2six / 6强)
                    :place (s2fl / 分级
                        :mod (s2dz / 地震)
                        :possessor s2g))
                :op2 (s2i2 / 烈度
                    :quant 8
                    :unit (s2du / 度)
                    :place (s2tb / 表
                        :mod (s2mj / 地震)
                        :mod (s2ml2 / organization
                            :name (s2n2 / name :op1 "麦加利")))))
            :place (s2v / village
                :name (s2n3 / name :op1 "和平" :op2 "村")
                :part-of (s2w / county
                    :name (s2n4 / name :op1 "秀林" :op2 "乡")
                    :part-of (s2hl / county
                        :name (s2n5 / name :op1 "花莲" :op2 "县"))))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3f / 发布-01
    :ARG0 (s3r / region
        :name (s3n / name :op1 "全" :op2 "台"))
    :ARG1 (s3w / 警报
        :quant 2
        :unit (s3u / 则)
        :mod (s3g / 国家级)
        :ARG1-of (s3i / identity-91
            :ARG2 (s3a / and
                :op1 (s3d1 / date-entity
                    :time (s3t1 / h07m58s18))
                :op2 (s3d2 / date-entity
                    :time (s3t2 / h07m58s24)))
            :aspect state))
    :temporal (s3e / 地震)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 造成-01
        :ARG0 (s4e / 地震
            :mod (s4g / 该次))
        :ARG1 (s4b / and
            :op1 (s4r / 罹难-01
                :ARG1 (s4p1 / 人
                    :quant 17)
                :aspect performance)
            :op2 (s4i / 受伤-01
                :ARG0 (s4p2 / 人
                    :quant 1155)
                :aspect performance)
            :op3 (s4l / 留置-00
                :ARG1 (s4p3 / 人
                    :quant 37)
                :aspect performance)
            :op4 (s4m / 失联-00
                :ARG0 (s4p4 / 人
                    :quant 2)
                :aspect performance))
        :place (s4r2 / region
            :name (s4n / name :op1 "全" :op2 "台"))
        :temporal (s4j / 截至
            :op1 (s4d / date-entity
                :year 2024
                :month 4
                :day 13
                :time (s4t / h11m45)))
        :aspect performance)
    :op2 (s4o / and
        :op1 (s4t1 / 倒塌-01
            :ARG0 (s4h0 / 房屋
                :quant (s4q / 多)
                :unit (s4u / 栋))
            :aspect performance)
        :op2 (s4h / 半倒-00
            :ARG0 s4h0
            :aspect performance))
    :op3 (s4x / 损毁-01
        :ARG1 (s4k / 基建
            :example (s4y / and
                :op1 (s4y1 / 道路)
                :op2 (s4y2 / 桥梁)
                :op3 (s4y3 / 维生流水线)
                :op4 (s4y4 / 学校)
                :op5 (s4y5 / 等)))
        :manner (s4cd / 程度
            :mod (s4bt / 不同))
        :aspect performance)
    :op4 (s4s / 严重-01
        :ARG0 (s4z / 灾情
            :mod (s4zz / 其中)
            :part-of (s4dd / 东部
                :part-of (s4tw / country-region
                    :name (s4n2 / name :op1 "台湾"))))
        :ARG2-of (s4hd / have-degree-91
            :ARG3 (s4zu / 最))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 停驶-00
        :ARG1 (s5b / and
            :op1 (s5r1 / railway-line
                :name (s5n1 / name :op1 "台铁" :op2 "北回线"))
            :op2 (s5r2 / 高铁)
            :op3 (s5r3 / 系统
                :mod (s5m / 捷运)
                :mod (s5g / 各)))
        :frequency (s5y1 / 一度)
        :reason (s5c / 适逢-01
            :ARG1 (s5sd / 时段
                :mod (s5tm / 通勤)
                :mod (s5gf / 高峰))
            :temporal (s5f / 发生-01
                :ARG0 (s5e / 地震)
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op2 (s5q / 启动-01
        :ARG0 (s5k / 业者
            :quant (s5du / 多家)
            :mod (s5ky / 客运))
        :ARG1 (s5jb / 接驳
            :mod (s5ls / 临时))
        :purpose (s5y / 疏运-01
            :ARG1 (s5rc / 人潮
                :mod (s5tg / 通勤))
            :aspect process)
        :temporal (s5hx / 后续)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / 封闭-01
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
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发生-01
        :ARG0 (s7e / 地震
            :quant 7
            :unit (s7u / 次)
            :mod (s7g / 规模
                :ARG0-of (s7d / 达-01
                    :ARG1 (s7y / 以上
                        :op1 7.0)
                    :aspect state)))
        :ARG1 (s7t / country-region
            :name (s7n1 / name :op1 "台湾"))
        :temporal (s7j / 间
            :op1 (s7q / temporal-quantity
                :quant 50
                :unit (s7un / 年)
                :mod (s7gq / 过去)))
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7e2 / 地震
            :mod (s7zj / 最近)
            :quant 1
            :unit (s7ci / 次)
            :mod (s7zl / 震级
                :ARG0-of (s7d2 / 以上-01
                    :ARG1 7.0)))
        :ARG2 (s7h / earthquake
            :name (s7n2 / name :op1 "恒春" :op2 "地震")
            :temporal (s7dt / date-entity
                :year 2006))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8z / 争议)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9p / 贴出-01
        :ARG0 (s9f / individual-person
            :name (s9n1 / name :op1 "傅崐萁")
            :mod (s9nat / nationality
                :name (s9n2 / name :op1 "中国" :op2 "国民党"))
            :ARG1-of (s9h / have-org-role-92
                :ARG2 (s9co / county
                    :name (s9n3 / name :op1 "花莲" :op2 "县"))
                :ARG3 (s9lw / 立法委员)))
        :ARG1 (s9z / 状况
            :mod (s9zq / 灾情)
            :possessor (s9zj / 自家))
        :place (s9fb / company
            :name (s9n4 / name :op1 "Facebook"))
        :temporal (s9d / date-entity
            :year 2024
            :month 4
            :day 5)
        :aspect performance)
    :op2 (s9s / 散落-00
        :ARG1 (s9w / 物品
            :part (s9wz / 屋中))
        :ARG2 (s9y / 地
            :quant 1)
        :aspect state)
    :op3 (s9o / 外宿-00
        :ARG0 s9f
        :companion (s9x / individual-person
            :name (s9n5 / name :op1 "徐榛蔚")
            :ARG1-of (s9r / have-rel-role-92
                :ARG2 s9f
                :ARG3 (s9qz / 妻子))
            :ARG1-of (s9h2 / have-org-role-92
                :ARG2 s9co
                :ARG3 (s9xz / 县长)))
        :mod (s9zh / 只好)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / consecutive
    :op1 (s10p / 批评-02
        :ARG0 (s10w / 网友
            :quant (s10d1 / 大批))
        :ARG1 (s10h / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG2 (s10a / and
            :op1 (s10r / 收-01
                :ARG0 s10h
                :ARG1 (s10l / 礼)
                :result (s10u / 软-01
                    :ARG1 (s10sh / 手)
                    :aspect state)
                :aspect state)
            :op2 (s10i / identity-91
                :ARG1 (s10th / thing)
                :ARG2 (s10m2 / 民脂民膏)
                :aspect state))
        :temporal (s10hh / 后
            :op1 (s10f / 发布-01
                :ARG1 (s10v / 视频)
                :aspect performance))
        :aspect performance)
    :op2 (s10a2 / and
        :op1 (s10m / 移除-00
            :ARG0 s10h
            :ARG1 s10v
            :aspect performance)
        :op2 (s10b / 表示-01
            :ARG0 s10h
            :ARG1 (s10x1 / and
                :op1 (s10n / 须-01
                    :ARG0 (s10pr / person
                        :refer-person 1st
                        :refer-number plural)
                    :ARG1 (s10x / 惜福-00
                        :ARG0 s10pr
                        :aspect process)
                    :temporal (s10zj / 自古以来)
                    :aspect state)
                :op2 (s10y / 息灾-00
                    :condition s10x
                    :aspect process)
                :op3 (s10w2 / 祸延-00
                    :ARG0 (s10z / 造-01
                        :ARG1 (s10ky / 口业
                            :mod (s10rh / 任何))
                        :aspect process)
                    :ARG1 (s10zs / 子孙)
                    :aspect process))
            :temporal (s10aa / 接受-01
                :ARG0 s10h
                :ARG1 (s10v2 / 访问-01
                    :ARG0 (s10md / 媒体)
                    :aspect performance)
                :aspect performance)
            :aspect performance)))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11m / 议员
        :quant 28
        :unit (s11u / 位)
        :ARG2-of (s11i / include-91
            :ARG1 (s11e / and
                :op1 (s11z / individual-person
                    :name (s11n1 / name :op1 "张维倩")
                    :ARG1-of (s11h / have-org-role-92
                        :ARG2 (s11o / political-organization
                            :name (s11n2 / name :op1 "新北市" :op2 "议会" :op3 "民主" :op4 "进步" :op5 "党" :op6 "党团"))
                        :ARG3 (s11zh / 总召)))
                :op2 (s11d / 等))))
    :ARG1 (s11c / 捐出-01
        :ARG0 s11m
        :ARG1 (s11s / 薪资
            :mod (s11mr / 每人)
            :ARG1-of (s11i2 / identity-91
                :ARG2 (s11q1 / monetary-quantity
                    :quant 2000
                    :unit (s11y1 / 元)))
            :ARG1-of (s11i3 / identity-91
                :ARG2 (s11q2 / monetary-quantity
                    :quant 5.6
                    :unit (s11y2 / 万元)
                    :mod (s11g / 共))))
        :aspect performance)
    :temporal (s11t / date-entity
        :year 2024
        :month 4
        :day 5)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12c / 称-02
        :ARG0 (s12w / individual-person
            :name (s12n1 / name :op1 "王如意")
            :ARG1-of (s12h / have-org-role-92
                :ARG2 (s12of / 办公室
                    :mod (s12gh / 国会)
                    :possessor (s12k / individual-person
                        :name (s12n2 / name :op1 "张启楷")
                        :ARG1-of (s12h2 / have-org-role-92
                            :ARG2 (s12p / political-party
                                :name (s12n3 / name :op1 "台湾" :op2 "民众" :op3 "党"))
                            :ARG3 (s12lw / 立法委员))))
                :ARG3 (s12zr / 主任)))
        :ARG1 (s12l / 离谱-01
            :ARG0 (s12j / 金额
                :ARG1-of (s12i / identity-91
                    :ARG2 (s12q / monetary-quantity
                        :quant 5.6
                        :unit (s12y / 万元))))
            :degree intensifier
            :aspect state)
        :manner (s12d / 对比-01
            :ARG0 s12w
            :ARG1 s12j
            :ARG2 (s12g / 捐-01
                :ARG0 (s12m / 职员
                    :mod (s12qt / 全体)
                    :part (s12o / government-organization
                        :name (s12n4 / name :op1 "金门县" :op2 "议会")))
                :ARG1 (s12so / 所得
                    :mod (s12xz / 薪资)
                    :duration (s12tq / temporal-quantity
                        :quant 1
                        :unit (s12ri / 日)))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s12z / 质疑-01
        :ARG0 (s12gz / 公众)
        :ARG1 (s12fy / 发言-01
            :ARG0 s12w
            :aspect performance)
        :ARG2 (s12ds / 勒索
            :mod (s12dd / 道德))
        :degree intensifier
        :aspect performance)
    :op3 (s12v / 引用-01
        :ARG0 (s12nm / 网民
            :quant (s12yo / 有))
        :ARG1 (s12ly / 言论
            :ARG1-of (s12i2 / identity-91
                :ARG2 (s12cc / and
                    :op1 (s12t / 讨厌-01
                        :ARG0 (s12e / individual-person
                            :name (s12n5 / name :op1 "柯文哲")
                            :ARG1-of (s12h3 / have-org-role-92
                                :ARG2 s12p
                                :ARG3 (s12zx / 主席)))
                        :ARG1 (s12u / 捐-01
                            :ARG0 s12e
                            :ARG1 (s12xs / 薪水
                                :duration (s12tq2 / temporal-quantity
                                    :quant 1
                                    :unit (s12ge / 个月)))
                            :condition (s12r / 遇到-01
                                :ARG0 s12e
                                :ARG1 (s12nd / 灾难
                                    :example (s12ex / and
                                        :op1 (s12dz / 地震)
                                        :op2 (s12dg / 等)))
                                :aspect performance)
                            :aspect process)
                        :degree intensifier
                        :temporal (s12ti / 任-01
                            :ARG0 s12e
                            :ARG1 (s12sz / 台北市长)
                            :aspect state)
                        :aspect state)
                    :op2 (s12b / and
                        :op1 (s12tz / 贪污-01
                            :ARG0 s12e
                            :polarity -
                            :aspect state)
                        :op2 (s12hv / have-91
                            :ARG1 s12e
                            :ARG2 (s12qn / 钱
                                :quant (s12na / 那么多))
                            :mode interrogative
                            :aspect state))))
            :aspect state)
        :purpose (s12pp / 批评-01
            :ARG0 s12nm
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / 称-02
    :ARG0 (s13k / individual-person
        :name (s13n1 / name :op1 "张启楷")
        :mod (s13bn / 本人))
    :ARG1 (s13a / and
        :op1 (s13i / identity-91
            :ARG1 (s13j / 捐-01
                :ARG0 (s13r / 人
                    :mod (s13gm / 每个))
                :ARG1 (s13um / umr-unknown)
                :aspect performance)
            :ARG2 (s13x / 心意
                :quant 1
                :unit (s13f / 份))
            :temporal (s13jj / 节骨眼
                :mod (s13z / 这)
                :topic (s13jz / 救灾))
            :aspect state)
        :op2 (s13e / exist-91
            :ARG2 (s13wt / 问题
                :topic (s13um2 / umr-unknown))
            :polarity -
            :aspect state)
        :op3 (s13y / 一心-00
            :ARG0 (s13tp / 人
                :mod (s13tw / country-region
                    :name (s13n2 / name :op1 "台湾"))
                :mod (s13dj / 大家)
                :mod (s13zz / 咱))
            :concession (s13o / and
                :op1 (s13wz / 物质)
                :op2 (s13js / 精神))
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (document-creation-time :before s2x)
               (s2x :overlap s2a)
               (s2x :overlap s2b)
               (s2x :overlap s2c)
               (s2x :overlap s2d)
               (document-creation-time :before s3f)
               (s3f :overlap s3d1)
               (s3f :overlap s3d2)
               (document-creation-time :before s4c)
               (s4c :overlap s4d)
               (s4c :overlap s4r)
               (s4c :overlap s4i)
               (s4c :overlap s4l)
               (s4c :overlap s4m)
               (s4c :overlap s4t1)
               (s4c :overlap s4h)
               (s4c :overlap s4x)
               (s4c :overlap s4s)
               (document-creation-time :before s5t)
               (s5t :overlap s5c)
               (s5c :overlap s5f)
               (s5t :before s5q)
               (s5q :overlap s5y)
               (document-creation-time :before s6c)
               (s6c :after s6y)
               (document-creation-time :before s7f)
               (s7f :overlap s7d)
               (document-creation-time :before s7i)
               (s7i :overlap s7dt)
               (document-creation-time :before s9d)
               (s9d :overlap s9p)
               (s9p :overlap s9s)
               (s9p :overlap s9o)
               (document-creation-time :before s10p)
               (s10p :after s10f)
               (s10p :before s10m)
               (s10m :before s10b)
               (s10b :overlap s10n)
               (s10b :overlap s10x)
               (s10b :overlap s10y)
               (s10b :overlap s10w2)
               (s10b :overlap s10z)
               (s10b :overlap s10aa)
               (s10aa :overlap s10v2)
               (s10p :overlap s10r)
               (s10p :overlap s10u)
               (s10p :overlap s10i)
               (document-creation-time :before s11t)
               (s11t :overlap s11a)
               (s11a :before s11c)
               (document-creation-time :before s12c)
               (s12c :overlap s12d)
               (s12d :overlap s12g)
               (s12c :before s12z)
               (s12z :before s12v)
               (s12v :overlap s12pp)
               (s12v :before s12t)
               (s12t :overlap s12u)
               (s12t :overlap s12r)
               (s12t :overlap s12ti)
               (s12t :overlap s12tz)
               (s12t :overlap s12hv)
               (s12z :overlap s12fy)
               (s12z :after s12fy)
               (document-creation-time :before s13c)
               (s13c :overlap s13i)
               (s13i :overlap s13j)
               (s13c :overlap s13e)
               (s13c :overlap s13y))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s2x)
            (author :full-affirmative s2a)
            (author :full-affirmative s2b)
            (author :full-affirmative s2c)
            (author :full-affirmative s2d)
            (author :full-affirmative s3f)
            (author :full-affirmative s4c)
            (author :full-affirmative s4r)
            (author :full-affirmative s4i)
            (author :full-affirmative s4l)
            (author :full-affirmative s4m)
            (author :full-affirmative s4t1)
            (author :full-affirmative s4h)
            (author :full-affirmative s4x)
            (author :full-affirmative s4s)
            (author :full-affirmative s5t)
            (author :full-affirmative s5c)
            (author :full-affirmative s5f)
            (author :full-affirmative s5q)
            (author :full-affirmative s5y)
            (author :full-affirmative s6c)
            (author :full-affirmative s6y)
            (author :full-affirmative s7f)
            (author :full-affirmative s7d)
            (author :full-affirmative s7i)
            (author :full-affirmative s7d2)
            (author :full-affirmative s9p)
            (author :full-affirmative s9s)
            (author :full-affirmative s9o)
            (author :full-affirmative s10p)
            (author :full-affirmative s10r)
            (author :full-affirmative s10u)
            (author :full-affirmative s10i)
            (author :full-affirmative s10f)
            (author :full-affirmative s10m)
            (author :full-affirmative s10b)
            (author :full-affirmative s10n)
            (author :full-affirmative s10x)
            (author :full-affirmative s10y)
            (author :full-affirmative s10w2)
            (author :full-affirmative s10z)
            (author :full-affirmative s10aa)
            (author :full-affirmative s10v2)
            (author :full-affirmative s11a)
            (author :full-affirmative s11c)
            (author :full-affirmative s11i2)
            (author :full-affirmative s11i3)
            (author :full-affirmative s12c)
            (author :full-affirmative s12l)
            (author :full-affirmative s12d)
            (author :full-affirmative s12g)
            (author :full-affirmative s12z)
            (author :full-affirmative s12fy)
            (author :full-affirmative s12v)
            (author :full-affirmative s12i)
            (author :full-affirmative s12i2)
            (author :full-affirmative s12t)
            (author :full-affirmative s12u)
            (author :full-affirmative s12r)
            (author :full-affirmative s12ti)
            (author :full-negative s12tz)
            (author :full-affirmative s12hv)
            (author :full-affirmative s12pp)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (author :full-affirmative s13j)
            (author :full-negative s13e)
            (author :full-affirmative s13y))
    :coref ((s1e :same-event s2e2)
            (s2e2 :same-event s3e)
            (s3e :same-event s4e)
            (s4e :same-event s5e)
            (s5e :same-event s6e)
            (s1c :same-entity s2hl)
            (s1t :same-entity s7t)
            (s9f :same-entity s10h)
            (s9p :same-event s10f)
            (s12k :same-entity s13k)
            (s11a :same-event s12c)))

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
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (42 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 北纬; 北纬; 北纬 :quant 23.77; 北纬 :unit 度; and :op2 东经; 东经; 东经 :quant 121.66; 东经 :unit 度; 位于-01 :aspect state ... (32 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :ARG0 region; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: 发布-01 :place region; 发布-01 :temporal and; date-entity :dayperiod 上午; 上午; date-entity :time h07m58s18; h07m58s18; date-entity :time h07m58s24; h07m58s24
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; 受伤-01 :ARG1 人; 留置-01 :aspect performance; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; and :op1 倒塌-01; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01; 半倒-01 :ARG1 房屋; 半倒-01 :aspect performance ... (15 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该; 该; 地震 :mod 次; 次; 受伤-01 :ARG0 人; 留置-01 :aspect state; and :op4 失联-00; 失联-00; 失联-00 :ARG0 人; 失联-00 :aspect state; 造成-01 :place region; date-entity :time h11m45; h11m45 ... (34 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; and; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 停驶-01 :mod 一度; and :op2 启动-01; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance ... (13 more)
  you have, the gold does not: consecutive; consecutive :op1 停驶-00; 停驶-00; 停驶-00 :ARG0 and; 停驶-00 :temporal 一度; 停驶-00 :manner 全面; 停驶-00 :reason 适逢-01; 适逢-01 :ARG0 发生-01; 发生-01 :aspect performance; 时段 :mod 通勤; 适逢-01 :aspect state; 停驶-00 :aspect performance; consecutive :op2 启动-01; 启动-01 :ARG1 接驳 ... (7 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :cause 影响-01; 封闭-01 :mod 均; 均
  you have, the gold does not: 封闭-01 :reason 影响-01; 影响-01 :ARG1 and
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (5 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 达-01 :ARG0 地震; 达-01; 达-01 :ARG0 规模; 规模; 达-01 :ARG1 以上; 以上 :op1 7.0; 达-01 :aspect state; 发生-01 :place country-region; country-region; country-region :name name; 发生-01 :duration 间; 间 ... (12 more)
Sentence 8 (争议 ：)
  the gold has, you do not: 争议
  you have, the gold does not: 争议-00; 争议-00 :aspect state
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG2 委员; 委员 :ARG0 political-party; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; have-org-role-91 :aspect state; 贴出-01 :place platform; platform; platform :name name; 贴出-01 :time date-entity; and :op2 外宿-01; 外宿-01; 外宿-01 :ARG0 individual-person ... (11 more)
  you have, the gold does not: individual-person :mod 籍; 籍; 籍 :mod political-party; name :op1 "中国"; name :op2 "国民党"; have-org-role-91 :ARG2 county; name :op2 "县"; have-org-role-91 :ARG3 委员; 状况 :possessor 自家; 自家; 贴出-01 :place cultural-artifact; cultural-artifact; cultural-artifact :name name; 贴出-01 :temporal date-entity ... (18 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; name :op1 "其"; individual-person :refer-person 3rd; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软; 手软; 收礼-01 :aspect performance; identity-91 :mod 都; 都 ... (43 more)
  you have, the gold does not: 网友 :mod 大批; 大批; 批评-01 :ARG1 individual-person; 批评-01 :ARG2 and; and :op1 收-01; 收-01; 收-01 :ARG0 individual-person; 收-01 :ARG1 礼; 礼; 收-01 :result 手软-00; 手软-00; 收-01 :aspect state; identity-91 :ARG1 thing; thing ... (38 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party ... (12 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; name :op2 "议会"; name :op3 "民主" ... (21 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op1 "国会"; name :op2 "办公室" ... (74 more)
  you have, the gold does not: and :op1 and; and :op1 对比-01; 对比-01; 对比-01 :ARG0 individual-person; have-org-role-91 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; have-org-role-91 :ARG2 political-party; political-party; political-party :name name; have-org-role-91 :ARG3 委员; 委员 ... (86 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 捐-01 :temporal 节骨眼 ... (17 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :ARG1 umr-unknown; umr-unknown; 捐-01 :aspect performance ... (34 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (document-creation-time :before 造成-01(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)) ... (53 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (county(s1) :same-entity county(s2)); (document-creation-time :before 发布-01(s3)); (document-creation-time :before date-entity(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 发布-01(s3)); (地震(s2) :same-event 地震(s3)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 造成-01(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-01(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-00(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 半倒-00(s4)); (author :full-affirmative have-degree-91(s4)) ... (85 more)

### Differences between run 2 and the gold

Sentence 1 (2024 年 4 月 3 日 上午 7 时 58 分 09 秒 ， 台湾 花莲 县 近海 发生 逆冲 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震-01; 地震-01; 地震-01 :mod 逆冲; name :op2 "花莲"; name :op3 "县"; 发生-01 :time date-entity; date-entity :time "7h58m09s"; 发生-01 :mod 上午
  you have, the gold does not: 发生-01 :ARG0 地震; 地震; 地震 :mod 逆冲; name :op1 "花莲"; name :op2 "县"; country-region :part county; country-region; country-region :name name; name; 发生-01 :temporal date-entity; date-entity :dayperiod 上午; date-entity :time h07m58s09; h07m58s09
Sentence 2 (据 中央 气象署 的 观测 资料 显示 ， 震中 位于 北纬 23.77 度 、 东经 121.66 度 ， 其 地震 里氏 震级 达到 ML 7.2 级 ， )
  the gold has, you do not: and :op1 显示-01; 观测 :possessor government-organization; and :op1 have-place-91; have-place-91; have-place-91 :ARG1 震中; have-place-91 :ARG2 and; and :op1 location; location; location :direction 北; 北; location :unit 度; location :quant 23.77; and :op2 location; location ... (47 more)
  you have, the gold does not: 资料 :possessor government-organization; and :op1 位于-01; 位于-01; 位于-01 :ARG0 震中; 位于-01 :ARG1 and; and :op1 geographical-coordinate-entity; geographical-coordinate-entity; geographical-coordinate-entity :lat 23.77; and :op2 geographical-coordinate-entity; geographical-coordinate-entity; geographical-coordinate-entity :long 121.66; 位于-01 :aspect state; 震级 :possessor 地震; 地震 :mod 其 ... (43 more)
Sentence 3 (地震 期间 ， 全 台 共 发布 2 则 国家 级 警报 ， 分别 为 上午 7 时 58 分 18 秒 及 24 秒 。)
  the gold has, you do not: 发布-01 :temporal 期间; 期间; 期间 :op1 地震; 发布-01 :time and; date-entity :time h7m58s18; h7m58s18; date-entity :time h7m58s24; h7m58s24
  you have, the gold does not: identity-91 :ARG1 警报; identity-91; identity-91 :ARG2 and; date-entity :time h07m58s18; h07m58s18; date-entity :time h07m58s24; h07m58s24; identity-91 :aspect state; 发布-01 :temporal 地震
Sentence 4 (截至 2024 年 4 月 13 日 11 时 45 分 ， 该 次 地震 在 全 台 造成 17 人 罹难 、 1,155 人 受伤 、 37 人 留置 及 )
  the gold has, you do not: 地震 :place region; 受伤-01 :ARG1 人; and :op3 留置-01; 留置-01; 留置-01 :ARG1 人; 留置-01 :aspect performance; and :op4 失联-01; 失联-01; 失联-01 :ARG1 人; 失联-01 :aspect performance; 造成-01 :ARG2 and; 倒塌-01 :ARG1 房屋; and :op2 半倒-01; 半倒-01 ... (22 more)
  you have, the gold does not: and :op1 造成-01; 地震 :mod 该次; 该次; 受伤-01 :ARG0 人; and :op3 留置-00; 留置-00; 留置-00 :ARG1 人; 留置-00 :aspect performance; and :op4 失联-00; 失联-00; 失联-00 :ARG0 人; 失联-00 :aspect performance; 造成-01 :place region; date-entity :time h11m45 ... (34 more)
Sentence 5 (另外 ， 因 地震 发生 时 适逢 通勤 高峰 时段 ， 台铁 北回线 、 高铁 以及 各 捷运 系统 一度 全面 停驶 ， 后续 多家 客运 业者 启动 临时)
  the gold has, you do not: and :op1 停驶-01; 停驶-01; 停驶-01 :ARG1 and; 停驶-01 :aspect performance; 停驶-01 :mod 全面; 全面; 停驶-01 :mod 一度; 启动-01 :ARG1 and; and; and :op1 接驳-01; 接驳-01; 接驳-01 :ARG1 人潮; 接驳-01 :aspect performance; and :op2 疏运 ... (12 more)
  you have, the gold does not: and :op1 停驶-00; 停驶-00; 停驶-00 :ARG1 and; 停驶-00 :frequency 一度; 停驶-00 :reason 适逢-01; 时段 :mod 通勤; 适逢-01 :temporal 发生-01; 发生-01 :aspect performance; 适逢-01 :aspect state; 停驶-00 :aspect performance; 启动-01 :ARG1 接驳; 接驳; 接驳 :mod 临时; 启动-01 :purpose 疏运-01 ... (4 more)
Sentence 6 (中横公路 及 苏花公路 、 苏花改 均 受 地震 影响 而 封闭 。)
  the gold has, you do not: 封闭-01 :aspect performance; 封闭-01 :mod 均; 均
  you have, the gold does not: 影响-01 :ARG1 and; 封闭-01 :aspect state
Sentence 7 (过去 50 年 间 台湾 共 发生 7 次 规模 达 7.0 以上 的 地震 ， 最近 一次 震级 7.0 以上 的 地震 为 2006 年 恒春 地震 。)
  the gold has, you do not: 发生-01 :ARG1 地震; 地震 :mod seismic-quantity; seismic-quantity; seismic-quantity :quant 7.0; seismic-quantity :scale 以上; 发生-01 :mod frequency-quantity; frequency-quantity; frequency-quantity :unit 次; frequency-quantity :quant 7; 发生-01 :place region; region; region :name name; 发生-01 :temporal 过去50年间; 过去50年间 ... (6 more)
  you have, the gold does not: 发生-01 :ARG0 地震; 地震 :quant 7; 地震 :mod 规模; 规模; 达-01 :ARG0 规模; 达-01; 达-01 :ARG1 以上; 以上 :op1 7.0; 达-01 :aspect state; 发生-01 :ARG1 country-region; country-region; country-region :name name; 发生-01 :temporal 间; 间 ... (13 more)
Sentence 9 (中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 委员; 委员; 委员 :ARG0 political-party; political-party; political-party :name name; name :op1 "国民党"; 中国 :part political-party; 中国; 委员 :place county; 委员 :mod 立法; 立法; have-org-role-91 :aspect state ... (28 more)
  you have, the gold does not: individual-person :mod nationality; nationality; nationality :name name; name :op1 "中国"; name :op2 "国民党"; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 county; name :op2 "县"; have-org-role-92 :ARG3 立法委员; 立法委员; 状况 :possessor 自家; 自家; 贴出-01 :place company ... (29 more)
Sentence 10 (视频 发布 后 遭 大批 网友 批评 其 “ 收礼 收到 手软 ” 、“ 都 是 民脂民膏 ” 等 ， 随后 傅崐萁 将 视频 移除 ， 并 于 6 日 接受 )
  the gold has, you do not: consecutive :op1 批评-01; 批评-01; 批评-01 :ARG0 网友; 批评-01 :ARG1 and; and :op1 收礼-01; 收礼-01; 收礼-01 :ARG0 individual-person; individual-person :name name; name; name :op1 "其"; individual-person :refer-number plural; 收礼-01 :mod 收到; 收到; 收到 :mod 手软 ... (55 more)
  you have, the gold does not: consecutive :op1 批评-02; 批评-02; 批评-02 :ARG0 网友; 网友 :quant 大批; 大批; 批评-02 :ARG1 individual-person; individual-person :refer-number singular; 批评-02 :ARG2 and; and :op1 收-01; 收-01; 收-01 :ARG0 individual-person; 收-01 :ARG1 礼; 礼; 收-01 :result 软-01 ... (40 more)
Sentence 11 (新北市 议会 民主 进步 党 党团 总召 张维倩 等 28 位 议员 于 4 月 5 日 宣布 每人 捐出 薪资 2000 元 ， 共 5.6 万元 。)
  the gold has, you do not: 议员 :example person; person; person :name name; identity-91 :ARG0 person; identity-91 :ARG1 总召; 党团 :part 总召; 党团; 议员 :possessor political-party; political-party; political-party :name name; name :op1 "民主"; name :op2 "进步"; name :op3 "党"; political-organization :part political-party ... (11 more)
  you have, the gold does not: 议员 :unit 位; 位; include-91 :ARG2 议员; include-91; include-91 :ARG1 and; and; and :op1 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-organization; name :op2 "议会"; name :op3 "民主" ... (22 more)
Sentence 12 (台湾 民众 党 立法 委员 张启楷 国会 办公室 主任 王如意 则 以 金门县 议会 全体 职员 捐 一日 薪资 所得 等 进行 对比 ， 称 “ 5.6 万元)
  the gold has, you do not: 称-02 :ARG0 and; and :op1 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization; political-organization :name name; name :op4 "立法"; name :op5 "委员"; and :op2 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 political-organization; political-organization ... (77 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 办公室; 办公室; 办公室 :mod 国会; 国会; 办公室 :possessor individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 political-party; political-party; political-party :name name; have-org-role-92 :ARG3 立法委员 ... (81 more)
Sentence 13 (张启楷 本人 称 “ 在 这 救灾 节骨眼 ， 每个 人 捐 多少 ， 都 是 一份 心意 ； 没有 多少 的 问题 ， 不管 物质 、 精神 ， 咱 台湾 人)
  the gold has, you do not: 称-02 :ARG0 person; person; person :name name; person :mod 本人; and :op1 是-01; 是-01; 是-01 :ARG1 捐-01; 捐-01 :ARG0 person; person; person :mod "每个"; person :unit 个; 个; 捐-01 :ARG1 多少; 多少 ... (16 more)
  you have, the gold does not: 称-02 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 本人; and :op1 identity-91; identity-91; identity-91 :ARG1 捐-01; 捐-01 :ARG0 人; 人; 人 :mod 每个; 每个; 捐-01 :ARG1 umr-unknown; umr-unknown; 捐-01 :aspect performance ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发生-01(s1)); (author :full-affirmative 发生-01(s1)); (显示-01(s2) :before 达到-01(s2)); (显示-01(s2) :overlap 观测(s2)); (显示-01(s2) :contained 观测(s2)); (author :full-affirmative 显示-01(s2)); (author :full-affirmative 观测(s2)); (root :full-affirmative 观测(s2)); (期间(s3) :contained 发布-01(s3)); (发布-01(s3) :overlap and(s3)); (author :full-affirmative 发布-01(s3)); (截至(s4) :before 造成-01(s4)); (倒塌-01(s4) :overlap 半倒-01(s4)); (造成-01(s4) :overlap and(s4)); (罹难-01(s4) :overlap 受伤-01(s4)); (受伤-01(s4) :overlap 留置-01(s4)); (留置-01(s4) :overlap 失联-01(s4)); (失联-01(s4) :overlap 倒塌-01(s4)); (倒塌-01(s4) :overlap 损毁-01(s4)); (author :full-affirmative 留置-01(s4)); (author :full-affirmative 失联-01(s4)); (author :full-affirmative 半倒-01(s4)); (author :full-affirmative have-degree-92(s4)); (root :full-affirmative 造成-01(s4)); (适逢-01(s5) :contained 停驶-01(s5)); (停驶-01(s5) :after 启动-01(s5)); (document-creation-time :before 停驶-01(s5)); (启动-01(s5) :contained 接驳-01(s5)) ... (58 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (显示-01(s2) :overlap 位于-01(s2)); (显示-01(s2) :overlap 达到-01(s2)); (显示-01(s2) :overlap identity-91(s2)); (显示-01(s2) :overlap 观测-01(s2)); (author :full-affirmative 位于-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 观测-01(s2)); (地震(s1) :same-event 地震(s2)); (county(s1) :same-entity county(s2)); (document-creation-time :before 发布-01(s3)); (发布-01(s3) :overlap date-entity(s3)); (发布-01(s3) :overlap date-entity(s3)); (地震(s2) :same-event 地震(s3)); (造成-01(s4) :overlap date-entity(s4)); (造成-01(s4) :overlap 罹难-01(s4)); (造成-01(s4) :overlap 受伤-01(s4)); (造成-01(s4) :overlap 留置-00(s4)); (造成-01(s4) :overlap 失联-00(s4)); (造成-01(s4) :overlap 倒塌-01(s4)); (造成-01(s4) :overlap 半倒-00(s4)); (造成-01(s4) :overlap 损毁-01(s4)); (造成-01(s4) :overlap 严重-01(s4)); (author :full-affirmative 留置-00(s4)); (author :full-affirmative 失联-00(s4)); (author :full-affirmative 半倒-00(s4)); (author :full-affirmative 严重-01(s4)); (地震(s3) :same-event 地震(s4)) ... (81 more)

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
(s1a / and
    :op1 (s1p1 / 批准-01
        :ARG0 (s1f / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1r / have-org-role-92
                :ARG2 (s1o / religious-organization
                    :name (s1n2 / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)
                :aspect state))
        :ARG1 (s1b / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1c / 结合-01
                :ARG1 (s1q / 伴侣
                    :mod (s1t / 同性))
                :aspect process)
            :aspect process)
        :aspect performance)
    :op2 (s1r2 / 认为-01
        :ARG0 s1f
        :ARG1 (s1d / 受到-01
            :ARG0 (s1x / person)
            :ARG1 (s1k / 考究
                :mod (s1m / 道德))
            :polarity -
            :temporal (s1h / 获得-01
                :ARG0 s1x
                :ARG1 (s1e / and
                    :op1 (s1e1 / 恩典
                        :possessor (s1g / 上帝))
                    :op2 (s1e2 / 慈爱))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / 重申-01
    :ARG0 (s2f / individual-person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2b / and
        :op1 (s2i / identity-91
            :ARG1 (s2h / 婚姻)
            :ARG2 (s2z / 之间
                :op1 (s2c / and
                    :op1 (s2d / 男
                        :quant 1)
                    :op2 (s2e / 女
                        :quant 1)))
            :aspect state)
        :op2 (s2j / 进行-04
            :ARG0 (s2k / 仪式
                :mod (s2l / 祝福))
            :polarity -
            :temporal (s2m / 结合-01
                :mod (s2o / 民事)
                :aspect process)
            :aspect performance)
        :op3 (s2p / 出现-01
            :ARG1 (s2q / and
                :op1 (s2r / 服饰
                    :mod (s2w / 婚礼))
                :op2 (s2s / 手势
                    :mod s2w))
            :polarity -
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 宣布-01
        :ARG0 (s3f / individual-person
            :name (s3n / name :op1 "方济各")
            :ARG1-of (s3r / have-org-role-92
                :ARG3 (s3j / 教宗)
                :aspect state))
        :ARG1 (s3c / 允许-01
            :ARG1 (s3d / 神父)
            :ARG2 (s3e / 祝福-01
                :ARG0 s3d
                :ARG1 (s3g / 伴侣
                    :mod (s3h / 同性))
                :condition (s3i / 情况
                    :mod (s3k / 某些))
                :aspect process)
            :aspect performance)
        :aspect performance)
    :op2 (s3l / 具有-01
        :ARG0 (s3t / thing)
        :ARG1 (s3m / 意义
            :mod (s3o / 重要)
            :affectee (s3p / 社区
                :mod (s3q / 同性恋)
                :place (s3u / 中
                    :op1 (s3v / religious-organization
                        :name (s3w / name :op1 "罗马" :op2 "天主教会")))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 表示-01
    :ARG0 (s4v / country
        :name (s4n / name :op1 "梵蒂冈"))
    :ARG1 (s4b / and
        :op1 (s4c / 允许-01
            :ARG1 (s4d / 神父)
            :ARG2 (s4e / 祝福-01
                :ARG0 s4d
                :ARG1 (s4f / and
                    :op1 (s4g / 伴侣
                        :mod (s4h / 同性))
                    :op2 (s4i / 伴侣
                        :mod (s4j / 传统
                            :polarity -)))
                :condition (s4k / 情况
                    :mod (s4l / 某些))
                :aspect process)
            :aspect performance)
        :op2 (s4m / but-91
            :ARG2 (s4o / and
                :op1 (s4p / 成为-01
                    :ARG0 (s4t / thing)
                    :ARG1 (s4q / 一部分
                        :part-of (s4r / 仪式
                            :mod (s4s / 教堂)
                            :mod (s4u / 正式)))
                    :polarity -
                    :aspect state)
                :op2 (s4w / 联系-02
                    :ARG0 s4t
                    :ARG1 (s4x / or
                        :op1 (s4y / 结合-01
                            :mod (s4z / 民事)
                            :aspect process)
                        :op2 (s4z2 / 婚礼))
                    :polarity -
                    :aspect performance))))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 批准-01
    :ARG0 (s5f / individual-person
        :name (s5n0 / name :op1 "方济各")
        :ARG1-of (s5r / have-org-role-92
            :ARG3 (s5j0 / 教宗)
            :aspect state))
    :temporal (s5d / date-entity
        :year 2023
        :month 12
        :day 18)
    :ARG1 (s5w / 文件
        :quant 1
        :unit (s5u / 份)
        :ARG1-of (s5x / 发布-01
            :ARG0 (s5v / country
                :name (s5n1 / name :op1 "梵蒂冈"))
            :aspect performance)
        :ARG0-of (s5y / 宣布-01
            :ARG1 (s5z / 变化
                :mod (s5m / 这)
                :ARG1-of (s5i / identity-91
                    :ARG2 (s5o / or
                        :op1 (s5p / 阻止-02
                            :ARG0 (s5h / person
                                :refer-person 3rd
                                :refer-number plural)
                            :ARG1 (s5j / 教会)
                            :ARG2 (s5k / 接触-01
                                :ARG0 s5j
                                :ARG1 (s5l / 人
                                    :ARG0-of (s5n / 寻求-01
                                        :ARG1 (s5q2 / 帮助-01
                                            :ARG0 (s5s / 上帝)
                                            :aspect process)
                                        :medium (s5t / 祝福-01
                                            :mod (s5t2 / 简单)
                                            :aspect process)
                                        :condition (s5c / 情况
                                            :mod (s5e / 各种))
                                        :aspect process))
                                :aspect process)
                            :polarity -
                            :aspect process)
                        :op2 (s5q / 禁止-01
                            :ARG0 s5h
                            :ARG1 s5k
                            :polarity -
                            :aspect process))
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 表示-01
        :ARG0 (s6v / country
            :name (s6n / name :op1 "梵蒂冈"))
        :ARG1 (s6c / 成为-01
            :ARG0 (s6t / thing)
            :ARG1 (s6d / 标志
                :ARG1-of (s6e / identity-91
                    :ARG2 (s6f / and
                        :op1 (s6g / 欢迎-01
                            :ARG0 (s6h / 上帝)
                            :ARG1 (s6i / 人
                                :quant (s6j / 所有))
                            :aspect state)
                        :op2 (s6k / 接纳-01
                            :ARG0 (s6l / 天主)
                            :ARG1 (s6m / 人
                                :quant (s6n2 / 所有))
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect performance)
    :op2 (s6o / but-91
        :ARG2 (s6p / 指出-01
            :ARG0 (s6q / 文件
                :mod (s6r / 该))
            :ARG1 (s6s / 须-01
                :ARG0 (s6u / 神父)
                :ARG1 (s6w / 做出-01
                    :ARG0 s6u
                    :ARG1 (s6x / 决定)
                    :place (s6y / 上
                        :op1 (s6z / 基础
                            :mod (s6z2 / 逐案)))
                    :aspect performance)
                :aspect state)
            :aspect performance)))

# ::snt 7
# sentence level graph:
(s7a / 表示-01
    :ARG0 (s7v / country
        :name (s7n / name :op1 "梵蒂冈"))
    :ARG1 (s7b / 视-02
        :ARG0 s7v
        :ARG1 (s7c / 婚姻)
        :ARG2 (s7d / 之间
            :op1 (s7e / and
                :op1 (s7f / 男
                    :quant 1)
                :op2 (s7g / 女
                    :quant 1)))
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / individual-person
                :name (s8m / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))
            :aspect state)
        :ARG1-of (s8r / have-org-role-92
            :ARG2 (s8o / organization
                :name (s8on / name :op1 "教义" :op2 "部"))
            :ARG3 (s8b / and
                :op1 (s8c / 部长)
                :op2 (s8d / 主教
                    :mod (s8e / 总)))
            :aspect state))
    :ARG1 (s8f / 坚定-01
        :ARG0 (s8g / 声明
            :mod (s8h / 新))
        :topic (s8j / 教义
            :mod (s8k / 传统)
            :topic (s8l / 婚姻)
            :possessor (s8m2 / 教会))
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 要求-02
    :ARG1 (s9b / 人
        :mod (s9c / 那些)
        :ARG0-of (s9d / 接受-01
            :ARG1 (s9e / 祝福-01
                :aspect process)
            :aspect performance))
    :ARG2 (s9f / 达到-01
        :ARG0 s9b
        :ARG1 (s9g / and
            :op1 (s9h / 完美
                :mod (s9i / 道德))
            :op2 (s9j / 分析-01
                :mod (s9k / 彻底)
                :mod (s9l / 道德)
                :aspect process))
        :temporal (s9m / 事先)
        :aspect performance)
    :polarity -
    :source (s9n / 声明
        :mod (s9o / 这份))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 表示-01
    :ARG0 (s10v / country
        :name (s10n / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity
        :year 2021)
    :ARG1 (s10b / have-reason-91
        :ARG1 (s10c / 祝福-01
            :ARG0 (s10e / 神父)
            :ARG1 (s10f / 婚姻
                :mod (s10g / 同性))
            :polarity -
            :aspect process)
        :ARG2 (s10h / 祝福-01
            :ARG0 (s10i / 上帝)
            :ARG1 (s10j / 罪恶)
            :polarity -
            :aspect process)
        :aspect state)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / and
        :op1 (s11c / identity-91
            :ARG1 (s11d / 祝福-01
                :aspect habitual)
            :ARG2 (s11e / 仪式
                :quant 1
                :unit (s11f / 种)
                :mod (s11g / 礼拜)
                :mod (s11h / or
                    :op1 (s11i / 祈祷)
                    :op2 (s11j / 祈求)))
            :place (s11k / 天主教堂)
            :aspect state)
        :op2 (s11l / 执行-01
            :ARG0 (s11m / 神父)
            :ARG1 s11e
            :frequency (s11n / 通常)
            :aspect habitual)
        :op3 (s11o / 请求-01
            :ARG0 s11m
            :ARG1 (s11p / 上帝)
            :ARG2 (s11q / 表示-01
                :ARG0 s11p
                :ARG1 (s11r / 仁慈)
                :affectee (s11s / or
                    :op1 (s11t / 人
                        :ARG1-of (s11u / 祝福-01
                            :aspect process))
                    :op2 (s11v / 人民))
                :aspect process)
            :aspect habitual))
    :op2 (s11w / but-91
        :ARG1 (s11x / 改变-01
            :ARG0 s11k
            :ARG1 (s11y / 立场
                :mod (s11z / 基本)
                :possessor s11k)
            :polarity -
            :aspect performance)
        :ARG2 (s11a2 / 表明-01
            :ARG0 (s11t2 / thing)
            :ARG1 (s11b2 / 缓和-01
                :ARG1 (s11c2 / 立场
                    :possessor s11k
                    :topic (s11d2 / 问题
                        :mod (s11e2 / 这个)))
                :mod (s11f2 / 一定)
                :aspect performance)
            :aspect performance)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12f / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12c / 教宗)
        :temporal (s12d / date-entity
            :year 2013)
        :aspect performance)
    :op2 (s12e / 试图-01
        :ARG0 s12f
        :temporal (s12g / 一直)
        :ARG1 (s12h / 吸引-02
            :ARG0 s12f
            :ARG1 (s12i / 群体
                :mod (s12j / 少数
                    :mod (s12k / 性)))
            :ARG2 (s12l / 进入-01
                :ARG1 s12i
                :ARG2 (s12m / 教会)
                :aspect process)
            :manner (s12o / 改变-01
                :ARG0 s12f
                :ARG1 (s12p / 教义
                    :mod (s12q / 道德)
                    :mod (s12r / 某些))
                :aspect process)
            :aspect process)
        :aspect endeavor))

# ::snt 13
# sentence level graph:
(s13a / have-example-91
    :ARG1 (s13b / implicit-predicate)
    :ARG2 (s13c / and
        :op1 (s13d / 教导-01
            :ARG0 (s13e / 教会)
            :ARG2 (s13f / identity-91
                :ARG1 (s13g / and
                    :op1 (s13h / 同性恋者)
                    :op2 (s13i / 吸引-01
                        :mod (s13j / 同性)
                        :aspect state))
                :ARG2 (s13k / 罪)
                :polarity -
                :aspect state)
            :aspect habitual)
        :op2 (s13l / but-91
            :ARG2 (s13m / identity-91
                :ARG1 (s13n / 性行为
                    :mod (s13o / 同性))
                :ARG2 s13k
                :aspect state))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p1)
               (s1p1 :overlap s1r2)
               (s1p1 :before s1b)
               (s1b :overlap s1c)
               (s1r2 :overlap s1d)
               (s1d :overlap s1h)
               (document-creation-time :before s2a)
               (s2a :overlap s2i)
               (s2a :overlap s2j)
               (s2a :overlap s2p)
               (s2j :overlap s2m)
               (document-creation-time :before s3b)
               (s3b :before s3c)
               (s3c :before s3e)
               (s3b :overlap s3l)
               (document-creation-time :before s4a)
               (s4a :overlap s4c)
               (s4c :before s4e)
               (s4a :overlap s4p)
               (s4a :overlap s4w)
               (s4w :overlap s4y)
               (document-creation-time :before s5d)
               (s5d :overlap s5a)
               (s5a :before s5x)
               (s5a :overlap s5y)
               (s5y :overlap s5p)
               (s5y :overlap s5q)
               (s5p :overlap s5k)
               (s5k :overlap s5n)
               (s5n :overlap s5q2)
               (s5n :overlap s5t)
               (document-creation-time :before s6b)
               (s6b :overlap s6c)
               (s6c :overlap s6g)
               (s6c :overlap s6k)
               (document-creation-time :before s6p)
               (s6p :overlap s6s)
               (s6s :overlap s6w)
               (document-creation-time :before s7a)
               (s7a :overlap s7b)
               (document-creation-time :before s8a)
               (s8a :overlap s8f)
               (document-creation-time :before s9a)
               (s9a :overlap s9d)
               (s9d :overlap s9e)
               (s9a :before s9f)
               (s9f :overlap s9j)
               (document-creation-time :before s10d)
               (s10d :overlap s10a)
               (s10a :overlap s10b)
               (s10b :overlap s10c)
               (s10b :overlap s10h)
               (document-creation-time :overlap s11c)
               (s11c :overlap s11d)
               (s11c :overlap s11l)
               (s11c :overlap s11o)
               (s11o :overlap s11q)
               (s11q :overlap s11u)
               (document-creation-time :overlap s11x)
               (document-creation-time :overlap s11a2)
               (s11a2 :overlap s11b2)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (document-creation-time :overlap s12e)
               (s12e :overlap s12h)
               (s12h :overlap s12l)
               (s12h :overlap s12o)
               (document-creation-time :overlap s13d)
               (s13d :overlap s13f)
               (s13f :overlap s13i)
               (document-creation-time :overlap s13m))
    :modal ((root :modal author)
            (author :full-affirmative s1p1)
            (author :full-affirmative s1r2)
            (author :neutral-affirmative s1b)
            (author :neutral-affirmative s1c)
            (author :full-negative s1d)
            (author :full-affirmative s1h)
            (author :full-affirmative s2a)
            (author :neutral-affirmative s2i)
            (author :full-negative s2j)
            (author :full-affirmative s2m)
            (author :neutral-negative s2p)
            (author :full-affirmative s3b)
            (author :full-affirmative s3c)
            (author :full-affirmative s3e)
            (author :full-affirmative s3l)
            (author :full-affirmative s4a)
            (author :full-affirmative s4c)
            (author :full-affirmative s4e)
            (author :full-negative s4p)
            (author :full-negative s4w)
            (author :full-affirmative s4y)
            (author :full-affirmative s5a)
            (author :full-affirmative s5x)
            (author :full-affirmative s5y)
            (author :full-affirmative s5i)
            (author :full-negative s5p)
            (author :full-negative s5q)
            (author :full-affirmative s5k)
            (author :neutral-affirmative s5n)
            (author :full-affirmative s5q2)
            (author :full-affirmative s5t)
            (author :full-affirmative s6b)
            (author :full-affirmative s6c)
            (author :full-affirmative s6e)
            (author :full-affirmative s6g)
            (author :full-affirmative s6k)
            (author :full-affirmative s6p)
            (author :full-affirmative s6s)
            (author :full-affirmative s6w)
            (author :full-affirmative s7a)
            (author :full-affirmative s7b)
            (author :full-affirmative s8a)
            (author :full-affirmative s8f)
            (author :full-affirmative s8i)
            (author :full-affirmative s8r)
            (author :full-negative s9a)
            (author :full-affirmative s9d)
            (author :full-affirmative s9e)
            (author :neutral-affirmative s9f)
            (author :neutral-affirmative s9j)
            (author :full-affirmative s10a)
            (author :full-affirmative s10b)
            (author :neutral-negative s10c)
            (author :neutral-negative s10h)
            (author :full-affirmative s11c)
            (author :full-affirmative s11d)
            (author :full-affirmative s11l)
            (author :full-affirmative s11o)
            (author :full-affirmative s11q)
            (author :full-affirmative s11u)
            (author :full-negative s11x)
            (author :full-affirmative s11a2)
            (author :full-affirmative s11b2)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12h)
            (author :full-affirmative s12l)
            (author :full-affirmative s12o)
            (author :full-negative s13d)
            (author :full-negative s13f)
            (author :full-affirmative s13i)
            (author :full-affirmative s13m))
    :coref ((s1f :same-entity s2f)
            (s2f :same-entity s3f)
            (s3f :same-entity s5f)
            (s5f :same-entity s12f)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1q :same-entity s3g)
            (s3g :same-entity s4g)
            (s1b :same-event s3e)
            (s3e :same-event s4e)
            (s4e :same-event s9e)
            (s9e :same-event s10c)
            (s3c :same-event s4c)
            (s5w :same-entity s6q)
            (s6q :same-entity s8g)
            (s8g :same-entity s9n)
            (s1s :same-entity s3d)
            (s3d :same-entity s4d)
            (s4d :same-entity s6u)
            (s6u :same-entity s10e)
            (s10e :same-entity s11m)
            (s2h :same-entity s7c)
            (s2z :same-entity s7d)
            (s5j :same-entity s8m2)
            (s8m2 :same-entity s13e)
            (s1g :same-entity s5s)
            (s5s :same-entity s6h)
            (s6h :same-entity s10i)
            (s10i :same-entity s11p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 批准-01
        :ARG0 (s1p / individual-person
            :name (s1n / name :op1 "方济各")
            :ARG1-of (s1h / have-org-role-92
                :ARG2 (s1r / religious-organization
                    :name (s1q / name :op1 "天主教"))
                :ARG3 (s1j / 教宗)
                :aspect state))
        :ARG1 (s1c / 祝福-01
            :ARG0 (s1s / 神父)
            :ARG1 (s1t / 结合-01
                :ARG1 (s1e / 伴侣
                    :mod (s1f / 同性))
                :aspect performance)
            :aspect process)
        :aspect performance)
    :op2 (s1k / 认为-01
        :ARG0 s1p
        :ARG1 (s1d / 考究-01
            :polarity -
            :mod (s1m / 道德)
            :temporal (s1g / 获得-01
                :ARG1 (s1u / and
                    :op1 (s1v / 恩典
                        :possessor (s1w / 上帝))
                    :op2 (s1x / 慈爱
                        :possessor s1w))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2r / 重申-01
    :ARG0 (s2p / individual-person
        :name (s2n / name :op1 "方济各"))
    :ARG1 (s2a / and
        :op1 (s2i / identity-91
            :ARG1 (s2m / 婚姻)
            :ARG2 (s2b / 之间
                :op1 (s2d / and
                    :op1 (s2e / 男 :quant 1)
                    :op2 (s2f / 女 :quant 1)))
            :mod (s2o / 只)
            :aspect state)
        :op2 (s2g / 祝福-01
            :manner (s2h / 仪式)
            :polarity -
            :temporal (s2j / 结合-01
                :mod (s2k / 民事)
                :aspect performance)
            :aspect habitual)
        :op3 (s2l / 出现-01
            :ARG1 (s2s / and
                :op1 (s2q / 服饰
                    :possessor (s2t / 婚礼))
                :op2 (s2u / 手势))
            :polarity -
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3x / 宣布-01
    :ARG0 (s3p / individual-person
        :name (s3n / name :op1 "方济各")
        :ARG1-of (s3h / have-org-role-92
            :ARG2 (s3r / religious-organization
                :name (s3q / name :op1 "天主教"))
            :ARG3 (s3j / 教宗)
            :aspect state))
    :ARG1 (s3c / and
        :op1 (s3d / 允许-01
            :ARG1 (s3s / 神父)
            :ARG2 (s3e / 祝福-01
                :ARG0 s3s
                :ARG1 (s3i / 伴侣
                    :mod (s3f / 同性))
                :condition (s3o / 情况
                    :mod (s3m / 某些))
                :aspect process)
            :aspect performance)
        :op2 (s3g / 具有-01
            :ARG0 (s3t / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s3y / 意义
                :mod (s3z / 重要)
                :affectee (s3w / 社区
                    :mod (s3v / 同性恋)
                    :part (s3u / religious-organization
                        :name (s3k / name :op1 "罗马" :op2 "天主教会"))))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 表示-01
    :ARG0 (s4v / country
        :name (s4vn / name :op1 "梵蒂冈"))
    :ARG1 (s4a / and
        :op1 (s4d / 允许-01
            :ARG1 (s4s / 神父)
            :ARG2 (s4e / 祝福-01
                :ARG0 s4s
                :ARG1 (s4g / and
                    :op1 (s4i / 伴侣
                        :mod (s4f / 同性))
                    :op2 (s4j / 伴侣
                        :mod (s4k / 传统
                            :polarity -)))
                :condition (s4o / 情况
                    :mod (s4m / 某些))
                :aspect process)
            :aspect state)
        :op2 (s4b / but-91
            :ARG2 (s4c / and
                :op1 (s4y / 成为-01
                    :ARG1 (s4t / thing
                        :refer-person 3rd
                        :refer-number singular)
                    :ARG2 (s4z / 一部分
                        :part-of (s4w / 仪式
                            :mod (s4u / 正式)
                            :mod (s4l / 教堂)))
                    :polarity -
                    :aspect state)
                :op2 (s4h / 联系-02
                    :ARG0 s4t
                    :ARG1 (s4r / or
                        :op1 (s4n / 结合-01
                            :mod (s4q / 民事)
                            :aspect performance)
                        :op2 (s4p / 婚礼))
                    :polarity -
                    :aspect state))))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 批准-01
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "方济各")
            :ARG1-of (s5h / have-org-role-92
                :ARG3 (s5j / 教宗)
                :aspect state))
        :ARG1 (s5d / 文件
            :quant 1
            :unit (s5u / 份)
            :ARG1-of (s5f / 发布-01
                :ARG0 (s5v / country
                    :name (s5vn / name :op1 "梵蒂冈"))
                :aspect performance))
        :temporal (s5t / date-entity :month 12 :day 18)
        :aspect performance)
    :op2 (s5c / 宣布-01
        :ARG0 s5p
        :ARG1 (s5w / 变化
            :mod (s5z / 这)
            :ARG1-of (s5i / identity-91
                :ARG2 (s5x / and
                    :op1 (s5y / 阻止-01
                        :ARG0 (s5q / 人们)
                        :ARG1 (s5k / 接触-01
                            :ARG0 (s5g / 教会)
                            :ARG1 (s5o / 人
                                :ARG0-of (s5e / 寻求-01
                                    :ARG1 (s5l / 帮助-01
                                        :ARG0 (s5s / 上帝)
                                        :aspect process)
                                    :manner (s5r2 / 祝福-01
                                        :mod (s5w2 / 简单)
                                        :aspect process)
                                    :condition (s5c2 / 情况
                                        :mod (s5ca / 各种))
                                    :aspect process))
                            :aspect process)
                        :polarity -
                        :aspect process)
                    :op2 (s5m / 禁止-01
                        :ARG0 s5q
                        :ARG1 s5k
                        :polarity -
                        :aspect process))
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6r / and
    :op1 (s6x / 表示-01
        :ARG0 (s6v / country
            :name (s6vn / name :op1 "梵蒂冈"))
        :ARG1 (s6y / 成为-01
            :ARG1 (s6t / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG2 (s6b / 标志
                :ARG1-of (s6i / identity-91
                    :ARG2 (s6a / and
                        :op1 (s6c / 欢迎-01
                            :ARG0 (s6g / 上帝)
                            :ARG1 (s6p / 人
                                :quant (s6q / 所有))
                            :aspect state)
                        :op2 (s6d / 接纳-01
                            :ARG0 (s6h / 天主)
                            :ARG1 s6p
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect performance)
    :op2 (s6u / but-91
        :ARG2 (s6z / 指出-01
            :ARG0 (s6w / 文件
                :mod (s6m / 该))
            :ARG1 (s6n / 须-01
                :ARG0 (s6s / 神父)
                :ARG1 (s6k / 决定-01
                    :ARG0 s6s
                    :manner (s6o / 基础
                        :mod (s6j / 逐案))
                    :aspect process)
                :aspect state)
            :aspect performance)))

# ::snt 7
# sentence level graph:
(s7x / 表示-01
    :ARG0 (s7v / country
        :name (s7vn / name :op1 "梵蒂冈"))
    :ARG1 (s7y / 视-02
        :ARG0 s7v
        :ARG1 (s7m / 婚姻)
        :ARG2 (s7b / 之间
            :op1 (s7a / and
                :op1 (s7e / 男 :quant 1)
                :op2 (s7f / 女 :quant 1)))
        :temporal (s7t / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "费尔南德斯")
        :ARG1-of (s8i / identity-91
            :ARG2 (s8q / individual-person
                :name (s8m / name :op1 "Víctor" :op2 "Manuel" :op3 "Fernández"))
            :aspect state)
        :ARG1-of (s8h / have-org-role-92
            :ARG2 (s8o / organization
                :name (s8on / name :op1 "教义" :op2 "部"))
            :ARG3 (s8a / and
                :op1 (s8b / 部长)
                :op2 (s8c / 主教
                    :mod (s8d / 总)))
            :aspect state))
    :ARG1 (s8e / 坚定-01
        :ARG0 (s8f / 声明
            :mod (s8g / 新))
        :topic (s8j / 教义
            :mod (s8k / 传统)
            :topic (s8l / 婚姻)
            :possessor (s8r / 教会))
        :temporal (s8t / 仍然)
        :aspect state)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9y / 要求-02
    :ARG1 (s9p / 人
        :mod (s9m / 那些)
        :ARG0-of (s9a / 接受-01
            :ARG1 (s9b / 祝福-01
                :aspect performance)
            :aspect performance))
    :ARG2 (s9c / 达到-01
        :ARG0 s9p
        :ARG1 (s9d / and
            :op1 (s9e / 完美
                :mod (s9f / 道德))
            :op2 (s9g / 分析-01
                :mod (s9h / 彻底)
                :mod (s9i / 道德)
                :aspect performance))
        :aspect performance)
    :polarity -
    :temporal (s9t / 事先)
    :source (s9s / 声明
        :mod (s9z / 这份))
    :aspect state)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10v / country
        :name (s10vn / name :op1 "梵蒂冈"))
    :temporal (s10d / date-entity :year 2021)
    :ARG1 (s10h / have-reason-91
        :ARG1 (s10a / 祝福-01
            :ARG0 (s10s / 神父)
            :ARG1 (s10m / 婚姻
                :mod (s10f / 同性))
            :polarity -
            :aspect process)
        :ARG2 (s10b / 祝福-01
            :ARG0 (s10g / 上帝)
            :ARG1 (s10z / 罪恶)
            :polarity -
            :aspect process)
        :aspect state)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11i / identity-91
        :ARG1 (s11b / 祝福-01
            :aspect state)
        :ARG2 (s11c / 仪式
            :mod (s11d / 礼拜)
            :mod (s11e / or
                :op1 (s11f / 祈祷)
                :op2 (s11g / 祈求))
            :quant 1
            :unit (s11h / 种)
            :ARG1-of (s11j / 执行-01
                :ARG0 (s11k / 神父)
                :frequency (s11l / 通常)
                :purpose (s11m / 请求-01
                    :ARG0 s11k
                    :ARG1 (s11n / 上帝)
                    :ARG2 (s11o / 表示-01
                        :ARG0 s11n
                        :ARG1 (s11p / 仁慈)
                        :affectee (s11q / or
                            :op1 (s11r / 人
                                :ARG1-of (s11s / 祝福-01
                                    :aspect performance))
                            :op2 (s11t / 人民))
                        :aspect process)
                    :aspect process)
                :aspect habitual))
        :place (s11u / 天主教堂)
        :aspect state)
    :op2 (s11v / but-91
        :ARG1 (s11w / 改变-01
            :ARG0 (s11x / 天主教堂)
            :ARG1 (s11y / 立场
                :mod (s11z / 基本)
                :possessor s11x)
            :polarity -
            :aspect performance)
        :ARG2 (s11aa / 表明-01
            :ARG2 (s11ab / thing
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s11ac / 缓和-01
                :ARG1 (s11ad / 立场
                    :possessor s11x
                    :topic (s11ae / 问题
                        :mod (s11af / 这个)))
                :degree downtoner
                :aspect performance)
            :aspect state)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 当选-01
        :ARG0 (s12p / individual-person
            :name (s12n / name :op1 "方济各"))
        :ARG1 (s12j / 教宗)
        :temporal (s12d / date-entity :year 2013)
        :aspect performance)
    :op2 (s12c / 试图-01
        :ARG0 s12p
        :ARG1 (s12e / 吸引-02
            :ARG0 s12p
            :ARG1 (s12f / 群体
                :mod (s12g / 少数
                    :mod (s12h / 性)))
            :ARG2 (s12i / 进入-01
                :ARG0 s12f
                :ARG1 (s12k / 教会)
                :aspect process)
            :manner (s12l / 改变-01
                :ARG0 s12p
                :ARG1 (s12m / 教义
                    :mod (s12o / 道德)
                    :quant (s12q / 某些))
                :aspect process)
            :aspect process)
        :temporal (s12t / 一直)
        :aspect endeavor))

# ::snt 13
# sentence level graph:
(s13h / have-example-91
    :ARG1 (s13i / implicit-predicate)
    :ARG2 (s13a / and
        :op1 (s13b / 教导-01
            :ARG0 (s13c / 教会)
            :ARG2 (s13d / identity-91
                :ARG1 (s13e / and
                    :op1 (s13f / 同性恋者)
                    :op2 (s13g / 吸引
                        :mod (s13j / 同性)))
                :ARG2 (s13k / 罪)
                :polarity -
                :aspect state)
            :aspect habitual)
        :op2 (s13m / but-91
            :ARG2 (s13n / identity-91
                :ARG1 (s13o / 性行为
                    :mod (s13q / 同性))
                :ARG2 s13k
                :aspect state)))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1h)
               (s1b :overlap s1c)
               (s1c :overlap s1t)
               (s1b :overlap s1k)
               (s1k :overlap s1d)
               (s1d :overlap s1g)
               (document-creation-time :before s2r)
               (s2r :overlap s2i)
               (s2r :overlap s2g)
               (s2g :overlap s2j)
               (s2r :overlap s2l)
               (document-creation-time :before s3x)
               (s3x :overlap s3h)
               (s3x :after s3d)
               (s3d :overlap s3e)
               (s3x :overlap s3g)
               (document-creation-time :before s4x)
               (s4x :overlap s4d)
               (s4d :overlap s4e)
               (s4x :overlap s4y)
               (s4x :overlap s4h)
               (s4h :overlap s4n)
               (document-creation-time :before s5t)
               (s5t :overlap s5b)
               (s5b :overlap s5h)
               (s5b :overlap s5c)
               (s5b :before s5f)
               (s5c :overlap s5i)
               (s5c :overlap s5y)
               (s5y :overlap s5m)
               (s5y :overlap s5k)
               (s5k :overlap s5e)
               (s5e :overlap s5l)
               (s5e :overlap s5r2)
               (document-creation-time :before s6x)
               (s6x :overlap s6y)
               (s6y :overlap s6i)
               (s6y :overlap s6c)
               (s6y :overlap s6d)
               (document-creation-time :before s6z)
               (s6z :overlap s6n)
               (s6n :overlap s6k)
               (document-creation-time :before s7x)
               (s7x :overlap s7y)
               (document-creation-time :before s8x)
               (s8x :overlap s8h)
               (s8x :overlap s8i)
               (s8x :overlap s8e)
               (document-creation-time :overlap s9y)
               (s9y :overlap s9c)
               (s9y :overlap s9a)
               (s9a :overlap s9b)
               (s9c :overlap s9g)
               (document-creation-time :before s10d)
               (s10d :overlap s10x)
               (s10x :overlap s10h)
               (s10h :overlap s10a)
               (s10h :overlap s10b)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11b)
               (s11i :overlap s11j)
               (s11j :overlap s11m)
               (s11m :overlap s11o)
               (s11o :overlap s11s)
               (document-creation-time :overlap s11w)
               (document-creation-time :overlap s11aa)
               (s11aa :overlap s11ac)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (document-creation-time :overlap s12c)
               (s12c :overlap s12e)
               (s12e :overlap s12i)
               (s12c :overlap s12l)
               (document-creation-time :overlap s13h)
               (s13h :overlap s13b)
               (s13b :overlap s13d)
               (s13h :overlap s13n))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1h)
            (author :neutral-affirmative s1c)
            (author :full-affirmative s1t)
            (author :full-affirmative s1k)
            (author :full-negative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s2r)
            (author :full-affirmative s2i)
            (author :full-negative s2g)
            (author :full-affirmative s2j)
            (author :full-negative s2l)
            (author :full-affirmative s3x)
            (author :full-affirmative s3h)
            (author :full-affirmative s3d)
            (author :partial-affirmative s3e)
            (author :full-affirmative s3g)
            (author :full-affirmative s4x)
            (author :neutral-affirmative s4d)
            (author :neutral-affirmative s4e)
            (author :full-negative s4y)
            (author :full-negative s4h)
            (author :full-affirmative s4n)
            (author :full-affirmative s5b)
            (author :full-affirmative s5h)
            (author :full-affirmative s5f)
            (author :full-affirmative s5c)
            (author :full-affirmative s5i)
            (author :full-negative s5y)
            (author :full-negative s5m)
            (author :neutral-affirmative s5k)
            (author :neutral-affirmative s5e)
            (author :neutral-affirmative s5l)
            (author :neutral-affirmative s5r2)
            (author :full-affirmative s6x)
            (author :neutral-affirmative s6y)
            (author :full-affirmative s6i)
            (author :full-affirmative s6c)
            (author :full-affirmative s6d)
            (author :full-affirmative s6z)
            (author :full-affirmative s6n)
            (author :full-affirmative s6k)
            (author :full-affirmative s7x)
            (author :full-affirmative s7y)
            (author :full-affirmative s8x)
            (author :full-affirmative s8i)
            (author :full-affirmative s8h)
            (author :full-affirmative s8e)
            (author :full-negative s9y)
            (author :full-affirmative s9a)
            (author :full-affirmative s9b)
            (author :neutral-negative s9c)
            (author :neutral-negative s9g)
            (author :full-affirmative s10x)
            (author :full-affirmative s10h)
            (author :neutral-negative s10a)
            (author :neutral-negative s10b)
            (author :full-affirmative s11i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11j)
            (author :full-affirmative s11m)
            (author :full-affirmative s11o)
            (author :full-affirmative s11s)
            (author :full-negative s11w)
            (author :full-affirmative s11aa)
            (author :full-affirmative s11ac)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :full-affirmative s12e)
            (author :full-affirmative s12i)
            (author :full-affirmative s12l)
            (author :full-affirmative s13h)
            (author :full-affirmative s13b)
            (author :full-negative s13d)
            (author :full-affirmative s13n))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s5p)
            (s5p :same-entity s12p)
            (s4v :same-entity s5v)
            (s5v :same-entity s6v)
            (s6v :same-entity s7v)
            (s7v :same-entity s10v)
            (s1s :same-entity s3s)
            (s3s :same-entity s4s)
            (s4s :same-entity s6s)
            (s6s :same-entity s10s)
            (s1c :same-event s3e)
            (s3e :same-event s4e)
            (s1b :same-event s5b)
            (s3x :same-event s5c)
            (s1e :same-entity s3i)
            (s3i :same-entity s4i)
            (s2m :same-entity s7m)
            (s2j :same-event s4n)
            (s5d :same-entity s6w)
            (s5d :same-entity s9s)
            (s1w :same-entity s5s)
            (s5s :same-entity s6g)
            (s6g :same-entity s10g)
            (s10g :same-entity s11n)
            (s5g :same-entity s8r)
            (s8r :same-entity s13c)
            (s11u :same-entity s11x)))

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
  the gold has, you do not: 批准-01 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :aspect performance; 认为-01 :ARG0 person; 考究 :topic 道德; 上帝 :possessor 恩典; s1x16 :possessor 慈爱; s1x16
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; have-org-role-92 :aspect state; 结合-01 :aspect process; 祝福-01 :aspect process; 认为-01 :ARG0 individual-person; 受到-01 :ARG0 person; 考究 :mod 道德 ... (2 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一 ... (18 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :aspect state; and :op2 进行-04; 进行-04; 进行-04 :ARG0 仪式 ... (8 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 允许-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马; 罗马 ... (1 more)
  you have, the gold does not: and; and :op1 宣布-01; 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; have-org-role-92 :aspect state; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 祝福-01 :aspect process; 允许-01 :aspect performance; and :op2 具有-01 ... (11 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; but-91 :ARG1 成为-01; 成为-01 :ARG1 部分; 部分; 部分 :quant 1; 部分 :mod 教堂; 教堂 :mod 正式 ... (9 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :aspect process; 允许-01 :aspect performance; but-91 :ARG2 and; and; and :op1 成为-01; 成为-01 :ARG0 thing; thing; 成为-01 :ARG1 一部分; 一部分 ... (15 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and; and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; and :op2 宣布-01; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and ... (32 more)
  you have, the gold does not: 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; have-org-role-92 :aspect state; 批准-01 :temporal date-entity; date-entity :year 2023; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 宣布-01 :ARG0 文件; 宣布-01 :ARG1 变化 ... (23 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 标志 :mod and; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01; 决定-01 :ARG0 神父; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: and :op1 表示-01; name :op1 "梵蒂冈"; 成为-01 :ARG0 thing; thing; identity-91 :ARG1 标志; identity-91; identity-91 :ARG2 and; and; 欢迎-01 :aspect state; 人; 人 :quant 所有; 所有; 接纳-01 :aspect state; identity-91 :aspect state ... (16 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (3 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and :op2 总-主教; 总-主教; identity-91 :ARG1 person; identity-91 :ARG2 person; person ... (11 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; identity-91 :aspect state; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization ... (11 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德; 分析 :mod 彻底; implicit-predicate :aspect performance; 要求-02 :place 声明
  you have, the gold does not: 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect process; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析-01; 分析-01; 分析-01 :mod 彻底; 分析-01 :mod 道德; 分析-01 :aspect process; 要求-02 :source 声明
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; 祝福-01 :aspect process; have-reason-91 :ARG2 祝福-01; 祝福-01 :aspect process; have-reason-91 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; 请求-01 :ARG0 s11x8; s11x8; 表示-01 :ARG2 or; 祝福-01 :ARG1 or; 祝福-01 :ARG0 上帝 ... (20 more)
  you have, the gold does not: and :op1 and; identity-91 :ARG1 祝福-01; 祝福-01 :aspect habitual; 仪式 :quant 1; 仪式 :unit 种; 种; identity-91 :place 天主教堂; 天主教堂; 执行-01 :ARG1 仪式; 执行-01 :frequency 通常; 执行-01 :aspect habitual; 请求-01 :ARG0 神父; 表示-01 :affectee or; 祝福-01 :ARG1 人 ... (18 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性 :mod 少数; 进入-01 :ARG0 群体; 进入-01 :ARG1 教会; 进入-01 :aspect performance; 吸引-01 :manner 改变-01 ... (3 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 少数 :mod 性; 吸引-02 :ARG2 进入-01; 进入-01 :ARG1 群体; 进入-01 :ARG2 教会 ... (6 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; and :op1 者; 者; 者 :mod 同性恋; 同性恋; and :op2 吸引; 吸引; 吸引 :mod 同性; contrast-91 :ARG2 identity-91; 罪; 教导-01 :aspect state
  you have, the gold does not: have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 and; and :op1 教导-01; 教导-01 :ARG2 identity-91; and; and :op1 同性恋者; 同性恋者; and :op2 吸引-01; 吸引-01; 吸引-01 :mod 同性; 吸引-01 :aspect state; 教导-01 :aspect habitual; and :op2 but-91 ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (批准-01(s1) :before 祝福-01(s1)); (祝福-01(s1) :overlap 结合-01(s1)); (认为-01(s1) :overlap 受到-01(s1)); (受到-01(s1) :overlap 获得-01(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :neutral-affirmative 结合-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 进行-04(s2)); (重申-01(s2) :overlap 出现-01(s2)); (进行-04(s2) :overlap 结合-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :neutral-affirmative identity-91(s2)); (author :full-negative 进行-04(s2)); (author :full-affirmative 结合-01(s2)); (author :neutral-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :before 允许-01(s3)); (允许-01(s3) :before 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)); (root :modal author); (author :full-affirmative 宣布-01(s3)); (author :full-affirmative 允许-01(s3)); (author :full-affirmative 祝福-01(s3)) ... (154 more)

### Differences between run 2 and the gold

Sentence 1 (天主教 教宗 方济各 批准 神父 可以 祝福 同性 伴侣 结合 ， 认为 获得 上帝 恩典 及 慈爱 时 ， 不 应 受到 道德 考究 。)
  the gold has, you do not: 批准-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 religious-organization; name :op1 天主教; 天主教; have-org-role-91 :ARG3 教宗; 祝福-01 :aspect performance; 认为-01 :ARG0 person; 认为-01 :ARG1 受到-01; 受到-01; 受到-01 :ARG1 考究 ... (8 more)
  you have, the gold does not: 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; have-org-role-92 :aspect state; 结合-01 :aspect performance; 祝福-01 :aspect process; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 考究-01; 考究-01 ... (6 more)
Sentence 2 (不过 方济各 重申 ， 婚姻 只能 是 一 男 一 女 之间 ， 而 祝福 仪式 不 应 与 民事 结合 同时 进行 ， 亦 不可 出现 婚礼 的 服饰 及 手)
  the gold has, you do not: but-91; but-91 :ARG2 重申-01; 重申-01 :ARG0 person; person; person :name name; 重申-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一 ... (22 more)
  you have, the gold does not: 重申-01 :ARG0 individual-person; individual-person; individual-person :name name; 重申-01 :ARG1 and; and :op1 identity-91; identity-91; identity-91 :ARG1 婚姻; identity-91 :ARG2 之间; 男 :quant 1; 女 :quant 1; identity-91 :mod 只; 只; identity-91 :aspect state; and :op2 祝福-01 ... (11 more)
Sentence 3 (教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。)
  the gold has, you do not: 宣布-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 宣布-01 :ARG1 允许-01; 允许-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 具有-01 :ARG0 允许-01; 具有-01 :affectee 社区; 社区 :part 天主教会; 天主教会; 天主教会 :place 罗马 ... (2 more)
  you have, the gold does not: 宣布-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 religious-organization; religious-organization; religious-organization :name name; name; name :op1 "天主教"; have-org-role-92 :ARG3 教宗; have-org-role-92 :aspect state; 宣布-01 :ARG1 and; and ... (17 more)
Sentence 4 (梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 允许-01 :ARG1 祝福-01; 伴侣 :mod 非; 非; 非 :mod 传统; 祝福-01 :aspect habitual; 允许-01 :aspect habitual; but-91 :ARG1 成为-01; 成为-01 :ARG1 部分; 部分; 部分 :quant 1; 部分 :mod 教堂; 教堂 :mod 正式 ... (9 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 允许-01 :ARG1 神父; 允许-01 :ARG2 祝福-01; 伴侣 :mod 传统; 传统 :polarity -; 祝福-01 :aspect process; 允许-01 :aspect state; but-91 :ARG2 and; and; and :op1 成为-01; 成为-01 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular ... (17 more)
Sentence 5 (教宗 方济各 于 12 月 18 日 批准 了 梵蒂冈 发布 的 一份 文件 ， 宣布 了 这 一 变化 ， “ 人们 不 应该 阻止 或 禁止 教会 接触 在)
  the gold has, you do not: and :op1 批准-02; 批准-02; 批准-02 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG3 教宗; 批准-02 :ARG1 文件; 批准-02 :aspect performance; 批准-02 :temporal date-entity; 宣布-01 :ARG0 person; 宣布-01 :ARG1 and; and :op1 变化 ... (36 more)
  you have, the gold does not: and :op1 批准-01; 批准-01; 批准-01 :ARG0 individual-person; individual-person; individual-person :name name; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; have-org-role-92 :aspect state; 批准-01 :ARG1 文件; 发布-01 :aspect performance; 批准-01 :temporal date-entity; 批准-01 :aspect performance; 宣布-01 :ARG0 individual-person ... (26 more)
Sentence 6 (梵蒂冈 表示 ， 这 应该 成为 上帝 欢迎 所有 人 及 天主 接纳 所有 人 的 标志 ， 但 该 文件 指出 ， 神父 必须 在 逐案 的 基础 上 做出)
  the gold has, you do not: but-91 :ARG1 表示-01; name :op1 梵蒂冈; 梵蒂冈; 成为-01 :ARG0 这; 这; 成为-01 :ARG1 标志; 标志 :mod and; 表示-01 :aspect state; 指出-01 :ARG1 决定-01; 决定-01 :place 基础; 决定-01 :aspect performance; 指出-01 :aspect state; but-91 :aspect state
  you have, the gold does not: and :op1 表示-01; name :op1 "梵蒂冈"; 成为-01 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 成为-01 :ARG2 标志; identity-91 :ARG1 标志; identity-91; identity-91 :ARG2 and; and; 欢迎-01 :aspect state; 接纳-01 :aspect state; identity-91 :aspect state ... (10 more)
Sentence 7 (梵蒂冈 表示 ， 仍然 视 婚姻 为 一 男 一 女 之间 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 视-01; 视-01; 视-01 :ARG0 country; 视-01 :ARG1 婚姻; 视-01 :ARG2 exist-91; exist-91; exist-91 :ARG1 之间; 男 :quant 一; 一; 女 :quant 一; 一; 视-01 :mod 仍然 ... (2 more)
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 视-02; 视-02; 视-02 :ARG0 country; 视-02 :ARG1 婚姻; 视-02 :ARG2 之间; 男 :quant 1; 女 :quant 1; 视-02 :temporal 仍然; 视-02 :aspect state; 表示-01 :aspect performance
Sentence 8 (教义 部 部长 、 总 主教 费尔南德斯 （ Víctor Manuel Fernández ） 表示 ， 新 声明 在 教会 对 婚姻 的 传统 教义 方面 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; have-org-role-91 :ARG1 person; have-org-role-91; have-org-role-91 :ARG2 organization; name :op1 教义-部; 教义-部; have-org-role-91 :ARG3 and; and :op2 总-主教; 总-主教; identity-91 :ARG1 person; identity-91 :ARG2 person; person ... (10 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; identity-91 :ARG1 individual-person; identity-91 :ARG2 individual-person; individual-person; individual-person :name name; name :op1 "Víctor"; name :op2 "Manuel"; name :op3 "Fernández"; identity-91 :aspect state; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization ... (12 more)
Sentence 9 (根据 这份 声明 ， 那些 接受 祝福 的 人 不 应该 被 要求 事先 达到 道德 上 的 完美 及 彻底 道德 分析 。)
  the gold has, you do not: 接受-01 :ARG1 祝福; 祝福; 要求-02 :ARG2 and; and :op1 达到-01; 达到-01 :ARG1 完美; 完美 :place 道德; 达到-01 :temporal 事先; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 分析; 分析; 分析 :mod 道德; 分析 :mod 彻底; implicit-predicate :aspect performance ... (2 more)
  you have, the gold does not: 接受-01 :ARG1 祝福-01; 祝福-01; 祝福-01 :aspect performance; 要求-02 :ARG2 达到-01; 达到-01 :ARG1 and; and :op1 完美; 完美 :mod 道德; and :op2 分析-01; 分析-01; 分析-01 :mod 彻底; 分析-01 :mod 道德; 分析-01 :aspect performance; 要求-02 :temporal 事先; 要求-02 :source 声明 ... (1 more)
Sentence 10 (梵蒂冈 在 2021 年 表示 ， 神父 不能 祝福 同性 婚姻 ， 因为 上帝 不能 “ 祝福 罪恶 ” 。)
  the gold has, you do not: name :op1 梵蒂冈; 梵蒂冈; 表示-01 :ARG1 祝福-01; 祝福-01 :aspect performance; 祝福-01 :cause 祝福-01; 祝福-01 :aspect performance; 祝福-01 :quote quote; quote; quote :content "祝福罪恶"
  you have, the gold does not: name :op1 "梵蒂冈"; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 祝福-01; 祝福-01 :aspect process; have-reason-91 :ARG2 祝福-01; 祝福-01 :aspect process; have-reason-91 :aspect state; 表示-01 :aspect performance
Sentence 11 (在 天主教堂 ， 祝福 是 一种 祈祷 或 祈求 的 礼拜 仪式 ， 通常 由 神父 执行 ， 请求 上帝 对 被 祝福 的 人 或 人民 表示 仁慈 。 虽然)
  the gold has, you do not: and :snt1 and; and; identity-91 :ARG1 祝福; 祝福; 祝福 :place 教堂; 教堂; 教堂 :mod 天主; 天主; and :op2 执行-01; 执行-01 :ARG1 祝福; 执行-01 :mod 通常; and :op3 请求-01; 请求-01 :ARG0 s11x8; s11x8 ... (22 more)
  you have, the gold does not: identity-91 :ARG1 祝福-01; 祝福-01 :aspect state; 仪式 :quant 1; 仪式 :unit 种; 种; 执行-01 :ARG1 仪式; 执行-01 :frequency 通常; 执行-01 :purpose 请求-01; 请求-01 :ARG0 神父; 表示-01 :affectee or; 祝福-01 :ARG1 人; 祝福-01; 祝福-01 :aspect performance; 表示-01 :aspect process ... (19 more)
Sentence 12 (方济各 于 2013 年 当选 教宗 ， 他 一直 试图 通过 改变 某些 道德 教义 来 吸引 性 少数 群体 进入 教会 。)
  the gold has, you do not: 当选-01 :ARG0 person; person; person :name name; 当选-01 :time date-entity; 试图-01 :ARG0 person; 试图-01 :ARG1 吸引-01; 吸引-01; 吸引-01 :ARG1 群体; 群体 :mod 性; 性 :mod 少数; 进入-01 :aspect performance; 吸引-01 :manner 改变-01; 教义 :mod 某些; 改变-01 :aspect performance ... (2 more)
  you have, the gold does not: 当选-01 :ARG0 individual-person; individual-person; individual-person :name name; 当选-01 :temporal date-entity; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 吸引-02; 吸引-02; 吸引-02 :ARG0 individual-person; 吸引-02 :ARG1 群体; 群体 :mod 少数; 少数 :mod 性; 吸引-02 :ARG2 进入-01; 进入-01 :aspect process; 吸引-02 :manner 改变-01 ... (5 more)
Sentence 13 (例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。)
  the gold has, you do not: have-example-91 :ARG2 教导-01; 教导-01 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; and :op1 者; 者; 者 :mod 同性恋; 同性恋; contrast-91 :ARG2 identity-91; 罪; 教导-01 :aspect state
  you have, the gold does not: have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 and; and :op1 教导-01; 教导-01 :ARG2 identity-91; and; and :op1 同性恋者; 同性恋者; 教导-01 :aspect habitual; and :op2 but-91; but-91; but-91 :ARG2 identity-91; have-example-91 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative 祝福-01(s1)); (author :full-negative 受到-01(s1))
  you have, the gold does not: (document-creation-time :before 批准-01(s1)); (批准-01(s1) :overlap have-org-role-92(s1)); (批准-01(s1) :overlap 祝福-01(s1)); (祝福-01(s1) :overlap 结合-01(s1)); (批准-01(s1) :overlap 认为-01(s1)); (认为-01(s1) :overlap 考究-01(s1)); (考究-01(s1) :overlap 获得-01(s1)); (author :full-affirmative have-org-role-92(s1)); (author :neutral-affirmative 祝福-01(s1)); (author :full-affirmative 结合-01(s1)); (author :full-negative 考究-01(s1)); (document-creation-time :before 重申-01(s2)); (重申-01(s2) :overlap identity-91(s2)); (重申-01(s2) :overlap 祝福-01(s2)); (祝福-01(s2) :overlap 结合-01(s2)); (重申-01(s2) :overlap 出现-01(s2)); (root :modal author); (author :full-affirmative 重申-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-negative 祝福-01(s2)); (author :full-affirmative 结合-01(s2)); (author :full-negative 出现-01(s2)); (individual-person(s1) :same-entity individual-person(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap have-org-role-92(s3)); (宣布-01(s3) :after 允许-01(s3)); (允许-01(s3) :overlap 祝福-01(s3)); (宣布-01(s3) :overlap 具有-01(s3)) ... (163 more)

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
(s1a / and
    :op1 (s1b / 袭击-01
        :ARG0 (s1c / 寒潮
            :mod (s1d / 罕见)
            :ARG1-of (s1e / 带来-01
                :temporal (s1f / 当日
                    :mod (s1g / 冬至))
                :aspect performance))
        :ARG1 (s1h / province
            :name (s1i / name :op1 "广东"))
        :aspect performance)
    :op2 (s1j / 跌-01
        :ARG1 (s1k / 气温
            :part-of (s1l / city
                :name (s1m / name :op1 "广州" :op2 "市")))
        :manner (s1n / 急骤)
        :goal (s1o / temperature-quantity :quant 3.3 :unit (s1p / 度))
        :aspect performance)
    :op3 (s1q / 打破-01
        :ARG0 s1j
        :ARG1 (s1r / 纪录
            :temporal (s1s / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 引发-01
    :ARG0 (s2b / 强制-01
        :ARG0 (s2c / 学校
            :quant (s2d / 有))
        :ARG1 (s2e / 学生
            :ARG0-of (s2f / 返校-01
                :ord (s2g / ordinal-entity :value 1 :unit (s2h / 次))
                :place (s2i / 环境
                    :mod (s2p / 严寒))
                :aspect performance))
        :ARG2 (s2j / 穿-01
            :ARG0 s2e
            :ARG1 (s2k / 校服)
            :temporal (s2l / 寒潮)
            :aspect performance)
        :aspect performance)
    :ARG1 (s2m / 关注-01
        :mod (s2n / 广泛)
        :aspect state)
    :temporal (s2o / 面对-01
        :ARG0 s2c
        :ARG1 s2e
        :aspect activity)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 迎来-01
    :ARG0 (s3b / 地
        :example (s3c / and
            :op1 (s3d / city
                :name (s3e / name :op1 "广州")
                :part-of (s3f / province
                    :name (s3g / name :op1 "广东")))
            :op2 (s3h / 等)))
    :ARG1 (s3i / 温
        :mod (s3k / 最低)
        :temporal (s3m / 今年))
    :temporal (s3n / 随着
        :op1 (s3o / 寒潮
            :mod (s3p / 南方)
            :ARG1-of (s3q / 带来-01
                :ARG0 (s3r / 积雪)
                :aspect performance)))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 发出-01
        :ARG0 (s4c / 部门
            :mod (s4d / 教育)
            :place (s4e / 地
                :quant (s4f / 多)))
        :ARG1 (s4g / 提醒-01
            :ARG0 s4c
            :aspect performance)
        :aspect performance)
    :op2 (s4h / 要求-01
        :ARG0 s4c
        :ARG1 (s4i / 学校)
        :ARG2 (s4j / 强迫-01
            :polarity -
            :ARG0 s4i
            :ARG1 (s4k / 学生
                :ARG0-of (s4r / 返校-01
                    :ord (s4s / ordinal-entity :value 1 :unit (s4t / 次))
                    :place (s4u / 天气
                        :mod (s4v / 寒冷))
                    :aspect performance))
            :ARG2 (s4l / 穿-01
                :ARG0 s4k
                :ARG1 (s4m / 校服)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s4n / 重视-01
        :ARG0 s4c
        :ARG1 (s4o / 安全
            :possessor s4k)
        :aspect state)
    :temporal (s4p / 面对-01
        :ARG0 s4c
        :ARG1 s4k
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 强制-01
        :polarity -
        :ARG0 (s5c / 小学
            :quant (s5d / 部分))
        :ARG1 (s5e / 外穿-01
            :ARG1 (s5f / 校服)
            :aspect habitual)
        :aspect habitual)
    :op2 (s5h / 提供-01
        :ARG0 (s5i / 校
            :quant (s5j / 有))
        :ARG1 (s5k / 保暖服)
        :aspect habitual)
    :op3 (s5l / but-91
        :ARG2 (s5m / 投诉-01
            :ARG0 (s5n / 家长
                :mod (s5o / 中学生))
            :ARG1 (s5p / and
                :op1 (s5q / 强制-01
                    :ARG0 (s5r / 初中)
                    :ARG2 (s5s / 穿-01
                        :ARG1 (s5t / 校服
                            :mod (s5u / 外套))
                        :aspect process)
                    :aspect habitual)
                :op2 (s5v / 保暖-01
                    :polarity -
                    :aspect state))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / 表示-01
    :ARG0 (s6b / 学生
        :quant (s6c / 有))
    :medium (s6d / 视频
        :ARG1-of (s6e / 发-01
            :ARG0 s6b
            :aspect performance))
    :ARG1 (s6f / and
        :op1 (s6g / 要求-03
            :ARG0 (s6h / 学校)
            :ARG1 (s6i / 着-01
                :ARG1 (s6j / 校服)
                :place (s6k / 外
                    :op1 (s6o / 外套))
                :aspect state)
            :aspect state)
        :op2 (s6l / 酷似-01
            :ARG0 (s6m / 学生
                :quant (s6n / 许多))
            :ARG1 (s6p / 人
                :mod (s6q / 轮胎))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / identity-91
    :ARG1 (s7b / 温
        :place (s7c / city
            :name (s7n / name :op1 "广州"))
        :temporal (s7d / 冬至))
    :ARG2 (s7e / value-interval
        :op1 (s7f / temperature-quantity :quant 3.3 :unit (s7g / °C))
        :op2 (s7h / temperature-quantity :quant 12 :unit (s7i / °C)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8a / 强调-01
    :ARG0 (s8b / 教育局
        :place (s8c / city
            :name (s8d / name :op1 "广州" :op2 "市")))
    :ARG1 (s8e / 要求-01
        :polarity -
        :mode imperative
        :manner (s8k / 强制)
        :ARG1 (s8f / 学生)
        :ARG2 (s8g / 穿-01
            :ARG0 s8f
            :ARG1 (s8h / 校服)
            :manner (s8i / 统一)
            :purpose (s8j / 返校-01
                :ARG0 s8f
                :aspect process)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 回应-01
    :ARG0 (s9b / 教育局
        :place (s9c / city
            :name (s9v / name :op1 "广州" :op2 "市")))
    :ARG2 (s9d / and
        :op1 (s9e / 提醒-01
            :ARG0 s9b
            :ARG1 (s9f / 学校)
            :ARG2 (s9g / 重视-01
                :ARG0 s9f
                :ARG1 (s9h / 安全)
                :aspect state)
            :aspect performance)
        :op2 (s9i / and-but
            :op1 (s9j / 要求-01
                :polarity -
                :manner (s9k / 强制)
                :ARG0 s9b
                :ARG2 (s9l / 校服)
                :aspect state)
            :op2 (s9m / 促进-01
                :ARG0 s9b
                :ARG1 (s9n / 做好-01
                    :ARG0 (s9o / 学生)
                    :ARG1 (s9p / and
                        :op1 (s9q / 防寒)
                        :op2 (s9r / 保暖))
                    :aspect process)
                :aspect process)))
    :temporal (s9s / 面对-01
        :ARG0 s9b
        :ARG1 (s9t / 情况
            :mod (s9u / 此))
        :aspect activity)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10b / 专家
        :topic (s10c / 教育))
    :ARG1 (s10d / and
        :op1 (s10e / 壮观-01
            :ARG0 (s10f / 幅度
                :mod (s10g / 下跌-01
                    :ARG1 (s10h / 气温
                        :part-of (s10i / 地区
                            :mod (s10j / 南方)))
                    :temporal (s10k / 今年)
                    :aspect process))
            :aspect state)
        :op2 (s10l / 感冒-01
            :ARG0 (s10m / 返校生
                :unit (s10n / 批
                    :ord (s10o / 首)))
            :aspect process))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :ARG0 (s11c / 强制-01
            :ARG1 (s11d / 校服)
            :aspect state)
        :ARG1 (s11e / 安全)
        :aspect process)
    :op2 (s11f / 指引-01
        :ARG0 (s11g / 部门
            :mod (s11h / 教育))
        :ARG1 (s11i / 学校)
        :ARG2 (s11j / and
            :op1 (s11k / 至上-01
                :ARG0 (s11l / 生命)
                :aspect state)
            :op2 (s11m / 着重-01
                :ARG0 s11i
                :ARG1 (s11n / 体验-01
                    :ARG0 (s11o / 学生)
                    :ARG1 (s11p / 安全)
                    :aspect state)
                :aspect state))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 表示-01
    :ARG0 (s12b / 教育局
        :place (s12c / city
            :name (s12x / name :op1 "广州")))
    :temporal (s12d / date-entity :day 22)
    :ARG1 (s12e / 提醒-01
        :ARG0 s12b
        :ARG1 (s12f / 学校
            :mod (s12g / 各))
        :ARG2 (s12h / and
            :op1 (s12i / and-but
                :op1 (s12j / 提醒-01
                    :ARG0 s12f
                    :ARG1 (s12k / 学生)
                    :ARG2 (s12l / 注意-01
                        :ARG0 s12k
                        :ARG1 (s12m / 保暖-01
                            :aspect state)
                        :aspect process)
                    :aspect process)
                :op2 (s12n / 要求-01
                    :polarity -
                    :manner (s12o / 强制)
                    :ARG0 s12f
                    :ARG1 s12k
                    :ARG2 (s12p / 须-01
                        :ARG0 s12k
                        :ARG1 (s12q / 穿-01
                            :ARG0 s12k
                            :ARG1 (s12r / 校服)
                            :aspect process)
                        :aspect state)
                    :aspect process))
            :op2 (s12s / 提供-01
                :ARG0 s12f
                :ARG1 (s12t / 热饮)
                :ARG2 s12k
                :purpose (s12u / 避寒-01
                    :ARG0 s12k
                    :aspect process)
                :aspect process))
        :temporal (s12v / 通知-01
            :ARG0 s12f
            :ARG1 (s12w / 返校-01
                :ARG0 s12k
                :aspect process)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13a / 呼吁-01
    :ARG0 (s13b / 学校
        :quant (s13c / 多)
        :unit (s13d / 所)
        :place (s13e / city
            :name (s13f / name :op1 "宁波")))
    :ARG2 (s13g / 穿-01
        :polarity -
        :ARG0 (s13h / 学生)
        :ARG1 (s13i / 校服)
        :purpose (s13j / 上下课-00
            :ARG0 s13h
            :aspect process)
        :aspect process)
    :mod (s13k / 同样)
    :temporal (s13l / 近期)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / 指出-01
    :ARG0 (s14b / 专家)
    :ARG1 (s14c / and
        :op1 (s14d / 异常-01
            :ARG0 (s14e / 速度
                :mod (s14f / 降温-01
                    :place (s14g / 地区
                        :mod (s14h / 南方))
                    :temporal (s14i / 今年)
                    :aspect process))
            :aspect state)
        :op2 (s14j / 感冒-01
            :ARG0 (s14k / 学生
                :unit (s14l / 批
                    :ord (s14m / ordinal-entity :value 1))
                :ARG0-of (s14n / 体验-01
                    :ARG1 (s14o / 寒冬)
                    :aspect performance))
            :aspect process))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 习惯-01
    :ARG0 (s15b / 中学
        :quant (s15c / 部分))
    :ARG1 (s15d / 强制-01
        :ARG0 s15b
        :ARG1 (s15e / 校服)
        :aspect habitual)
    :temporal (s15f / 过去)
    :cause-of (s15g / 保暖-01
        :polarity -
        :ARG0 (s15h / 学生)
        :temporal (s15i / 天气
            :mod (s15j / 严寒))
        :aspect state)
    :aspect state)

# ::snt 16
# sentence level graph:
(s16a / 提醒-01
    :ARG0 (s16b / 部门
        :mod (s16c / 教育))
    :ARG1 (s16i / 学校)
    :ARG2 (s16d / 为-02
        :ARG0 (s16e / 安全
            :possessor (s16f / 学生))
        :ARG1 (s16g / 任务
            :mod (s16h / 首要))
        :manner (s16j / 安排-01
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / 教育局
            :place (s17d / city
                :name (s17e / name :op1 "泉州")))
        :ARG1 (s17f / 通知-01
            :ARG0 s17c
            :ARG1 (s17g / 禁止-01
                :ARG0 s17c
                :ARG1 (s17h / 强迫-01
                    :ARG0 (s17i / 校方)
                    :ARG1 (s17j / 学生)
                    :ARG2 (s17k / 穿-01
                        :ARG0 s17j
                        :ARG1 (s17l / 校服)
                        :aspect process)
                    :aspect process)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s17n / 保障-01
        :ARG0 s17g
        :ARG1 (s17o / 做足-01
            :ARG0 s17j
            :ARG1 (s17p / 防护)
            :manner (s17q / 及时)
            :temporal (s17r / 经历-01
                :polarity -
                :ARG0 s17j
                :ARG1 (s17s / 寒潮)
                :duration (s17t / 久)
                :aspect state)
            :aspect process)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / 建议-01
    :ARG0 (s18b / 专家)
    :ARG1 (s18c / 有利于-01
        :ARG0 (s18d / or
            :op1 (s18e / 延后-01
                :ARG0 (s18f / 学校)
                :ARG1 (s18g / 日期
                    :topic (s18h / 返校-01
                        :ARG0 (s18i / 学生)
                        :aspect process))
                :manner (s18j / 适度)
                :aspect process)
            :op2 (s18k / 安排-01
                :ARG0 s18f
                :ARG1 (s18l / 返校-01
                    :ARG0 s18i
                    :manner (s18m / 分批)
                    :aspect process)
                :aspect process))
        :ARG1 (s18n / 适应-01
            :ARG0 s18i
            :aspect process)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1e)
               (s1b :overlap s1j)
               (s1j :overlap s1q)
               (document-creation-time :before s1f)
               (s1f :overlap s1e)
               (document-creation-time :depends-on s1s)
               (document-creation-time :before s2a)
               (s2a :before s2b)
               (s2b :overlap s2j)
               (s2b :before s2f)
               (s2a :overlap s2m)
               (s2a :overlap s2o)
               (document-creation-time :before s3a)
               (s3a :overlap s3n)
               (s3n :overlap s3q)
               (document-creation-time :depends-on s3m)
               (s3m :overlap s3a)
               (document-creation-time :before s4b)
               (s4b :overlap s4g)
               (s4b :overlap s4h)
               (s4h :overlap s4j)
               (s4j :overlap s4l)
               (s4b :overlap s4n)
               (s4b :overlap s4p)
               (s4p :overlap s4r)
               (document-creation-time :before s5b)
               (s5b :overlap s5e)
               (s5b :overlap s5h)
               (s5b :overlap s5m)
               (s5m :overlap s5q)
               (s5q :overlap s5s)
               (s5m :overlap s5v)
               (document-creation-time :before s6a)
               (s6a :overlap s6e)
               (s6a :overlap s6g)
               (s6g :overlap s6i)
               (s6a :overlap s6l)
               (document-creation-time :before s7d)
               (s7d :overlap s7a)
               (document-creation-time :before s8a)
               (s8a :overlap s8e)
               (s8e :overlap s8g)
               (s8g :overlap s8j)
               (document-creation-time :before s9a)
               (s9a :overlap s9e)
               (s9e :overlap s9g)
               (s9a :overlap s9j)
               (s9a :overlap s9m)
               (s9m :overlap s9n)
               (s9a :overlap s9s)
               (document-creation-time :before s10a)
               (s10a :overlap s10e)
               (s10e :overlap s10g)
               (s10a :overlap s10l)
               (document-creation-time :depends-on s10k)
               (s10k :overlap s10g)
               (document-creation-time :before s11b)
               (s11b :overlap s11c)
               (document-creation-time :before s11f)
               (s11f :overlap s11k)
               (s11f :overlap s11m)
               (s11m :overlap s11n)
               (document-creation-time :before s12d)
               (s12d :overlap s12a)
               (s12a :overlap s12e)
               (s12e :overlap s12j)
               (s12j :overlap s12l)
               (s12e :overlap s12n)
               (s12n :overlap s12p)
               (s12p :overlap s12q)
               (s12e :overlap s12s)
               (s12s :overlap s12u)
               (s12e :overlap s12v)
               (s12v :before s12w)
               (s12l :overlap s12m)
               (document-creation-time :before s13a)
               (s13a :overlap s13g)
               (s13g :overlap s13j)
               (document-creation-time :depends-on s13l)
               (s13l :overlap s13g)
               (document-creation-time :before s14a)
               (s14a :overlap s14d)
               (s14d :overlap s14f)
               (s14a :overlap s14j)
               (s14j :after s14n)
               (document-creation-time :depends-on s14i)
               (s14i :overlap s14f)
               (document-creation-time :before s15a)
               (s15a :overlap s15d)
               (s15a :overlap s15g)
               (document-creation-time :depends-on s15f)
               (s15f :overlap s15a)
               (document-creation-time :before s16a)
               (s16a :overlap s16d)
               (s16a :overlap s16j)
               (document-creation-time :before s17b)
               (s17b :overlap s17f)
               (s17f :overlap s17g)
               (s17g :overlap s17h)
               (s17h :overlap s17k)
               (s17b :overlap s17n)
               (s17n :overlap s17o)
               (s17o :overlap s17r)
               (document-creation-time :before s18a)
               (s18a :overlap s18c)
               (s18c :overlap s18e)
               (s18c :overlap s18k)
               (s18e :overlap s18h)
               (s18k :overlap s18l)
               (s18c :overlap s18n))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s1j)
            (author :full-affirmative s1q)
            (author :full-affirmative s2a)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2m)
            (author :full-affirmative s2o)
            (author :full-affirmative s3a)
            (author :full-affirmative s3q)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4h)
            (author :neutral-negative s4j)
            (author :neutral-negative s4l)
            (author :full-affirmative s4n)
            (author :full-affirmative s4p)
            (author :full-affirmative s4r)
            (author :full-negative s5b)
            (author :neutral-negative s5e)
            (author :full-affirmative s5h)
            (author :full-affirmative s5m)
            (author :full-affirmative s5q)
            (author :full-affirmative s5s)
            (author :partial-negative s5v)
            (author :full-affirmative s6a)
            (author :full-affirmative s6e)
            (author :full-affirmative s6g)
            (author :full-affirmative s6i)
            (author :full-affirmative s6l)
            (author :full-affirmative s7a)
            (author :full-affirmative s8a)
            (author :full-negative s8e)
            (author :neutral-negative s8g)
            (author :neutral-negative s8j)
            (author :full-affirmative s9a)
            (author :full-affirmative s9e)
            (author :full-affirmative s9g)
            (author :full-negative s9j)
            (author :full-affirmative s9m)
            (author :full-affirmative s9n)
            (author :full-affirmative s9s)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10g)
            (author :partial-affirmative s10l)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11c)
            (author :full-affirmative s11f)
            (author :full-affirmative s11k)
            (author :full-affirmative s11m)
            (author :full-affirmative s11n)
            (author :full-affirmative s12a)
            (author :full-affirmative s12e)
            (author :partial-affirmative s12j)
            (author :partial-affirmative s12l)
            (author :full-affirmative s12m)
            (author :full-negative s12n)
            (author :full-affirmative s12p)
            (author :neutral-negative s12q)
            (author :neutral-affirmative s12s)
            (author :neutral-affirmative s12u)
            (author :full-affirmative s12v)
            (author :full-affirmative s12w)
            (author :full-affirmative s13a)
            (author :neutral-negative s13g)
            (author :neutral-negative s13j)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14f)
            (author :partial-affirmative s14j)
            (author :full-affirmative s14n)
            (author :full-affirmative s15a)
            (author :full-affirmative s15d)
            (author :partial-negative s15g)
            (author :full-affirmative s16a)
            (author :full-affirmative s16d)
            (author :full-affirmative s16j)
            (author :full-affirmative s17b)
            (author :full-affirmative s17f)
            (author :full-affirmative s17g)
            (author :neutral-negative s17h)
            (author :neutral-negative s17k)
            (author :partial-affirmative s17n)
            (author :partial-affirmative s17o)
            (author :full-negative s17r)
            (author :full-affirmative s18a)
            (author :full-affirmative s18c)
            (author :neutral-affirmative s18e)
            (author :neutral-affirmative s18h)
            (author :neutral-affirmative s18k)
            (author :neutral-affirmative s18l)
            (author :neutral-affirmative s18n))
    :coref ((s1l :same-entity s3d)
            (s3d :same-entity s7c)
            (s7c :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s12c)
            (s1c :same-entity s2l)
            (s2l :same-entity s3o)
            (s3o :same-entity s17s)
            (s2e :same-entity s4k)
            (s4k :same-entity s8f)
            (s8f :same-entity s9o)
            (s9o :same-entity s12k)
            (s12k :same-entity s13h)
            (s13h :same-entity s15h)
            (s15h :same-entity s17j)
            (s17j :same-entity s18i)
            (s2k :same-entity s4m)
            (s4m :same-entity s5f)
            (s5f :same-entity s8h)
            (s8h :same-entity s12r)
            (s12r :same-entity s15e)
            (s15e :same-entity s17l)
            (s8b :same-entity s9b)
            (s9b :same-entity s12b)
            (s4c :same-entity s11g)
            (s11g :same-entity s16b)
            (s4i :same-entity s9f)
            (s9f :same-entity s12f)
            (s12f :same-entity s18f)
            (s10b :same-entity s14b)
            (s14b :same-entity s18b)
            (s10l :same-event s14j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1g / 跌-01
        :ARG1 (s1q / 气温
            :place (s1c / city
                :name (s1n / name :op1 "广州" :op2 "市")))
        :manner (s1m / 急骤)
        :goal (s1t / temperature-quantity :quant 3.3 :unit (s1u / 度))
        :temporal (s1w / 随着
            :op1 (s1x / 袭击-01
                :ARG0 (s1h / 寒潮
                    :mod (s1r / 罕见)
                    :ARG1-of (s1b / 带来-01
                        :ARG0 (s1d / 当日
                            :mod (s1e / 冬至))
                        :aspect performance))
                :ARG1 (s1p / province
                    :name (s1n2 / name :op1 "广东"))
                :aspect performance))
        :aspect performance)
    :op2 (s1k / 打破-01
        :ARG0 s1q
        :ARG1 (s1j / 纪录
            :temporal (s1y / 近年))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2i / 引发-01
    :ARG0 (s2q / 强制-01
        :ARG0 (s2x / 学校
            :quant (s2y / 有)
            :ARG0-of (s2f / 面对-01
                :ARG1 (s2s / 学生
                    :ARG0-of (s2r / 返校-01
                        :ord (s2o / ordinal-entity :value 1 :unit (s2u / 次))
                        :place (s2e / 环境
                            :mod (s2d / 严寒))
                        :aspect performance))
                :aspect state))
        :ARG1 s2s
        :ARG2 (s2c / 穿-01
            :ARG0 s2s
            :ARG1 (s2j / 校服)
            :temporal (s2h / 寒潮)
            :aspect performance)
        :aspect performance)
    :ARG1 (s2g / 关注
        :mod (s2w / 广泛))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3i / 迎来-01
    :ARG0 (s3d / 地
        :example (s3a / and
            :op1 (s3p / province
                :name (s3n1 / name :op1 "广东"))
            :op2 (s3c / city
                :name (s3n2 / name :op1 "广州"))
            :op3 (s3e / 等)))
    :ARG1 (s3t / 温
        :ARG1-of (s3h / have-degree-91
            :ARG2 (s3l / 低)
            :ARG3 (s3z / 最))
        :temporal (s3y / 今年))
    :temporal (s3w / 随着
        :op1 (s3b / 带来-01
            :ARG0 (s3s / 积雪)
            :ARG1 (s3r / 寒潮
                :mod (s3m / 南方))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4f / 发出-01
        :ARG0 (s4d / 部门
            :mod (s4e / 教育)
            :mod (s4m / 多地))
        :ARG1 (s4t / 提醒-01
            :ARG0 s4d
            :aspect performance)
        :temporal (s4g / 面对-01
            :ARG0 s4d
            :ARG1 (s4s / 学生
                :ARG0-of (s4r / 返校-01
                    :ord (s4o / ordinal-entity :value 1 :unit (s4u / 次))
                    :place (s4w / 天气
                        :mod (s4c / 寒冷))
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op2 (s4y / 要求-02
        :ARG0 s4d
        :ARG1 (s4x / 学校)
        :ARG2 (s4q / 强迫-01
            :polarity -
            :ARG0 s4x
            :ARG1 s4s
            :ARG2 (s4z / 穿-01
                :ARG0 s4s
                :ARG1 (s4j / 校服)
                :aspect performance)
            :aspect process)
        :aspect performance)
    :op3 (s4k / 重视-01
        :ARG0 s4d
        :ARG1 (s4v / 安全
            :mod s4s)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 强制-01
        :polarity -
        :ARG0 (s5c / 小学
            :quant (s5d / 部分))
        :ARG2 (s5e / 外穿-00
            :ARG1 (s5f / 校服)
            :aspect performance)
        :aspect process)
    :op2 (s5g / 提供-01
        :ARG0 (s5h / 校
            :quant (s5i / 有))
        :ARG1 (s5j / 保暖服)
        :aspect habitual)
    :op3 (s5k / but-91
        :ARG2 (s5l / 投诉-01
            :ARG0 (s5m / 家长
                :mod (s5n / 中学生)
                :quant (s5o / 有))
            :ARG1 (s5p / and
                :op1 (s5q / 强制-01
                    :ARG0 (s5r / 初中)
                    :ARG2 (s5s / 须-01
                        :ARG1 (s5t / 穿-01
                            :ARG1 (s5u / 校服)
                            :manner (s5v / 外套)
                            :aspect performance)
                        :aspect state)
                    :aspect process)
                :op2 (s5w / 保暖-01
                    :polarity -
                    :ARG0 (s5x / implicit-argument)
                    :aspect state))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6b / 表示-01
    :ARG0 (s6c / 学生
        :quant (s6d / 有)
        :ARG0-of (s6e / 发-01
            :ARG1 (s6f / 视频)
            :aspect performance))
    :ARG1 (s6g / and
        :op1 (s6h / 要求-03
            :ARG0 (s6i / 学校)
            :ARG1 (s6j / 着-01
                :ARG1 (s6m / 外套
                    :mod (s6k / 校服))
                :manner (s6l / 外)
                :aspect performance)
            :aspect state)
        :op2 (s6n / 酷似-01
            :ARG0 (s6o / 学生
                :quant (s6p / 许多))
            :ARG1 (s6q / 人
                :mod (s6r / 轮胎))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7t / 温
        :place (s7c / city
            :name (s7n / name :op1 "广州"))
        :temporal (s7d / 冬至))
    :ARG2 (s7v / value-interval
        :op1 (s7a / temperature-quantity :quant 3.3 :unit (s7u / °C))
        :op2 (s7b / temperature-quantity :quant 12 :unit (s7w / °C)))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8b / 强调-01
    :ARG0 (s8c / 教育局
        :place (s8d / city
            :name (s8n / name :op1 "广州" :op2 "市")))
    :ARG1 (s8e / 要求-02
        :polarity -
        :ARG1 (s8f / 学生)
        :ARG2 (s8g / 穿-01
            :ARG0 s8f
            :ARG1 (s8h / 校服)
            :manner (s8i / 统一)
            :purpose (s8j / 返校-01
                :ARG0 s8f
                :aspect performance)
            :aspect performance)
        :manner (s8k / 强制)
        :mode imperative
        :aspect process)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9r / 回应-01
    :ARG0 (s9c / 教育局
        :place (s9d / city
            :name (s9n / name :op1 "广州" :op2 "市")))
    :ARG1 (s9q / 情况
        :mod (s9m / 此))
    :ARG2 (s9a / and
        :op1 (s9t / 提醒-01
            :ARG0 s9c
            :ARG1 (s9s / 学校)
            :ARG2 (s9z / 重视-01
                :ARG0 s9s
                :ARG1 (s9y / 安全)
                :aspect state)
            :aspect performance)
        :op2 (s9b / and-but
            :op1 (s9e / 要求-03
                :polarity -
                :ARG0 s9c
                :ARG1 (s9f / 校服)
                :manner (s9g / 强制)
                :aspect process)
            :op2 (s9h / 促进-01
                :ARG0 s9c
                :ARG1 (s9i / 做好-00
                    :ARG0 (s9j / 学生)
                    :ARG1 (s9k / and
                        :op1 (s9l / 防寒-00
                            :aspect process)
                        :op2 (s9o / 保暖-01
                            :aspect process))
                    :aspect process)
                :aspect process)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / 指出-01
    :ARG0 (s10c / 专家
        :mod (s10d / 教育))
    :ARG1 (s10e / and
        :op1 (s10f / have-mod-91
            :ARG1 (s10g / 幅度
                :mod (s10h / 下跌-01
                    :ARG1 (s10i / 气温
                        :place (s10j / 地区
                            :mod (s10k / 南方)))
                    :temporal (s10l / 今年)
                    :aspect process))
            :ARG2 (s10m / 壮观)
            :aspect state)
        :op2 (s10n / 感冒-01
            :ARG0 (s10o / 返校生
                :unit (s10p / 批
                    :ord (s10q / 首)))
            :mod (s10r / 易)
            :aspect process))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 影响-01
        :ARG0 (s11d / 强制-01
            :ARG2 (s11c / 校服)
            :aspect process)
        :ARG1 (s11e / 安全)
        :aspect process)
    :op2 (s11f / 指引-01
        :ARG0 (s11g / 部门
            :mod (s11h / 教育))
        :ARG1 (s11i / 学校)
        :ARG2 (s11j / 至上-01
            :ARG0 (s11k / 生命)
            :aspect state)
        :aspect performance)
    :op3 (s11l / 着重-01
        :ARG0 s11g
        :ARG1 (s11m / 体验-01
            :ARG0 (s11n / 学生)
            :ARG1 (s11o / 安全)
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / 表示-01
    :ARG0 (s12c / 教育局
        :place (s12d / city
            :name (s12n / name :op1 "广州")))
    :temporal (s12e / date-entity :day 22)
    :ARG1 (s12f / and
        :op1 (s12g / 提醒-01
            :ARG0 s12c
            :ARG1 (s12h / 学校
                :mod (s12i / 各))
            :ARG2 (s12j / and-but
                :op1 (s12k / 提醒-01
                    :ARG0 s12h
                    :ARG1 (s12l / 学生)
                    :ARG2 (s12m / 注意-01
                        :ARG0 s12l
                        :ARG1 (s12o / 保暖-01
                            :aspect process)
                        :aspect process)
                    :aspect performance)
                :op2 (s12p / 要求-03
                    :polarity -
                    :ARG0 s12h
                    :ARG1 (s12q / 必须-01
                        :ARG0 (s12r / 穿-01
                            :ARG0 s12l
                            :ARG1 (s12s / 校服)
                            :aspect performance)
                        :aspect state)
                    :manner (s12t / 强制)
                    :aspect process))
            :temporal (s12u / 通知-01
                :ARG0 s12h
                :ARG1 (s12v / 返校-01
                    :ARG0 s12l
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s12w / 提供-01
            :ARG0 s12h
            :ARG1 (s12x / 热饮)
            :ARG2 s12l
            :purpose (s12y / 避寒-00
                :ARG0 s12l
                :aspect process)
            :aspect performance))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / 呼吁-01
    :ARG0 (s13c / 学校
        :quant (s13d / 多所)
        :place (s13f / city
            :name (s13n / name :op1 "宁波")))
    :ARG2 (s13g / 穿-01
        :polarity -
        :ARG0 (s13h / 学生)
        :ARG1 (s13i / 校服)
        :purpose (s13j / 上下课-00
            :ARG0 s13h
            :aspect activity)
        :temporal (s13k / 近期)
        :aspect performance)
    :mod (s13l / 同样)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14b / 指出-01
    :ARG0 (s14c / 专家)
    :ARG1 (s14d / and
        :op1 (s14e / 异常-01
            :ARG0 (s14f / 速度
                :mod (s14g / 降温-01
                    :place (s14h / 地区
                        :mod (s14i / 南方))
                    :temporal (s14j / 今年)
                    :aspect process))
            :aspect state)
        :op2 (s14k / 感冒-01
            :ARG0 (s14l / 学生
                :unit (s14m / 批
                    :ord (s14n / ordinal-entity :value 1))
                :ARG0-of (s14o / 体验-01
                    :ARG1 (s14p / 寒冬)
                    :aspect performance))
            :mod (s14q / 容易)
            :aspect process))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15b / 习惯-01
    :ARG0 (s15c / 中学
        :quant (s15d / 部分))
    :ARG1 (s15e / 强制-01
        :ARG0 s15c
        :ARG2 (s15f / 校服)
        :cause-of (s15g / 保暖-01
            :polarity -
            :ARG0 (s15h / 学生)
            :place (s15i / 天气
                :mod (s15j / 严寒))
            :aspect process)
        :aspect habitual)
    :temporal (s15k / 过去)
    :aspect state)

# ::snt 16
# sentence level graph:
(s16b / 提醒-01
    :ARG0 (s16c / 部门
        :mod (s16d / 教育))
    :ARG1 (s16e / 学校)
    :ARG2 (s16f / 为-02
        :ARG0 (s16g / 安全
            :mod (s16h / 学生))
        :ARG1 (s16i / 任务
            :mod (s16j / 首要))
        :manner (s16k / 安排-01
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17b / 下达-01
        :ARG0 (s17c / 教育局
            :place (s17d / city
                :name (s17n / name :op1 "泉州")))
        :ARG1 (s17e / 通知-01
            :ARG0 s17c
            :aspect performance)
        :aspect performance)
    :op2 (s17f / 禁止-01
        :ARG0 s17c
        :ARG1 (s17g / 强迫-01
            :ARG0 (s17h / 校方)
            :ARG1 (s17i / 学生)
            :ARG2 (s17j / 穿-01
                :ARG0 s17i
                :ARG1 (s17k / 校服)
                :aspect performance)
            :aspect process)
        :aspect performance)
    :op3 (s17l / 保障-01
        :ARG0 (s17m / thing :refer-person 3rd :refer-number singular)
        :ARG1 (s17o / 做足-00
            :ARG0 s17i
            :ARG1 (s17p / 防护)
            :manner (s17q / 及时)
            :temporal (s17r / 经历-01
                :polarity -
                :ARG0 s17i
                :ARG1 (s17s / 寒潮)
                :duration (s17t / 久)
                :aspect state)
            :aspect process)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18b / 建议-01
    :ARG0 (s18c / 专家)
    :ARG1 (s18d / 有利于-01
        :ARG0 (s18e / or
            :op1 (s18f / 延后-01
                :ARG0 (s18g / 学校)
                :ARG1 (s18h / 日期
                    :mod (s18i / 返校-01
                        :aspect process))
                :manner (s18j / 适度)
                :aspect process)
            :op2 (s18k / 安排-02
                :ARG0 s18g
                :ARG2 (s18l / 返校-01
                    :manner (s18m / 分批)
                    :aspect process)
                :aspect process))
        :ARG1 (s18n / 适应-01
            :ARG0 (s18o / 学生)
            :aspect process)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1g)
               (s1g :overlap s1x)
               (s1x :overlap s1b)
               (s1g :overlap s1k)
               (document-creation-time :before s1d)
               (s1d :overlap s1b)
               (document-creation-time :before s2i)
               (s2q :after s2i)
               (s2q :overlap s2c)
               (s2q :overlap s2f)
               (s2f :overlap s2r)
               (s2c :overlap s2h)
               (document-creation-time :before s3i)
               (s3b :overlap s3i)
               (document-creation-time :before s4f)
               (s4f :overlap s4t)
               (s4f :overlap s4g)
               (s4g :overlap s4r)
               (s4f :overlap s4y)
               (s4y :overlap s4q)
               (s4q :overlap s4z)
               (s4f :overlap s4k)
               (document-creation-time :before s5b)
               (s5b :overlap s5e)
               (s5b :overlap s5g)
               (s5g :overlap s5l)
               (s5q :after s5l)
               (s5q :overlap s5s)
               (s5s :overlap s5t)
               (s5q :overlap s5w)
               (document-creation-time :before s6b)
               (s6b :overlap s6e)
               (s6b :overlap s6h)
               (s6h :overlap s6j)
               (s6h :overlap s6n)
               (document-creation-time :before s7d)
               (s7d :overlap s7i)
               (document-creation-time :before s8b)
               (s8b :overlap s8e)
               (s8e :overlap s8g)
               (s8g :overlap s8j)
               (document-creation-time :before s9r)
               (s9r :overlap s9t)
               (s9t :overlap s9z)
               (s9r :overlap s9e)
               (s9r :overlap s9h)
               (s9h :overlap s9i)
               (s9i :overlap s9l)
               (s9i :overlap s9o)
               (document-creation-time :before s10b)
               (s10b :overlap s10f)
               (s10f :overlap s10h)
               (s10b :overlap s10n)
               (document-creation-time :overlap s11b)
               (s11b :overlap s11d)
               (document-creation-time :before s11f)
               (s11f :overlap s11j)
               (document-creation-time :before s11l)
               (s11l :overlap s11m)
               (document-creation-time :before s12e)
               (s12e :overlap s12b)
               (s12b :overlap s12g)
               (s12g :overlap s12k)
               (s12k :overlap s12m)
               (s12m :overlap s12o)
               (s12g :overlap s12p)
               (s12p :overlap s12q)
               (s12q :overlap s12r)
               (s12g :overlap s12u)
               (s12u :overlap s12v)
               (s12b :overlap s12w)
               (s12w :overlap s12y)
               (document-creation-time :before s13b)
               (s13b :overlap s13g)
               (s13g :overlap s13j)
               (document-creation-time :before s14b)
               (s14b :overlap s14e)
               (s14e :overlap s14g)
               (s14b :overlap s14k)
               (s14k :overlap s14o)
               (document-creation-time :before s15b)
               (s15b :overlap s15e)
               (s15e :overlap s15g)
               (document-creation-time :before s16b)
               (s16b :overlap s16f)
               (s16f :overlap s16k)
               (document-creation-time :before s17b)
               (s17b :overlap s17e)
               (s17b :overlap s17f)
               (s17f :overlap s17g)
               (s17g :overlap s17j)
               (s17b :overlap s17l)
               (s17l :overlap s17o)
               (s17o :overlap s17r)
               (document-creation-time :before s18b)
               (s18b :overlap s18d)
               (s18d :overlap s18f)
               (s18d :overlap s18k)
               (s18k :overlap s18l)
               (s18d :overlap s18n))
    :modal ((root :modal author)
            (author :full-affirmative s1g)
            (author :full-affirmative s1x)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s2i)
            (author :full-affirmative s2q)
            (author :full-affirmative s2f)
            (author :full-affirmative s2r)
            (author :full-affirmative s2c)
            (author :full-affirmative s3i)
            (author :full-affirmative s3b)
            (author :full-affirmative s4f)
            (author :full-affirmative s4t)
            (author :full-affirmative s4g)
            (author :full-affirmative s4r)
            (author :full-affirmative s4y)
            (author :neutral-negative s4q)
            (author :full-affirmative s4z)
            (author :full-affirmative s4k)
            (author :full-negative s5b)
            (author :full-affirmative s5e)
            (author :full-affirmative s5g)
            (author :full-affirmative s5l)
            (author :full-affirmative s5q)
            (author :full-affirmative s5s)
            (author :full-affirmative s5t)
            (author :partial-negative s5w)
            (author :full-affirmative s6b)
            (author :full-affirmative s6e)
            (author :full-affirmative s6h)
            (author :full-affirmative s6j)
            (author :full-affirmative s6n)
            (author :full-affirmative s7i)
            (author :full-affirmative s8b)
            (author :full-negative s8e)
            (author :full-affirmative s8g)
            (author :full-affirmative s8j)
            (author :full-affirmative s9r)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-negative s9e)
            (author :full-affirmative s9h)
            (author :full-affirmative s9i)
            (author :full-affirmative s9l)
            (author :full-affirmative s9o)
            (author :full-affirmative s10b)
            (author :full-affirmative s10f)
            (author :full-affirmative s10h)
            (author :partial-affirmative s10n)
            (author :neutral-affirmative s11b)
            (author :full-affirmative s11d)
            (author :full-affirmative s11f)
            (author :full-affirmative s11j)
            (author :full-affirmative s11l)
            (author :full-affirmative s11m)
            (author :full-affirmative s12b)
            (author :full-affirmative s12g)
            (author :full-affirmative s12k)
            (author :full-affirmative s12m)
            (author :full-affirmative s12o)
            (author :full-negative s12p)
            (author :full-affirmative s12q)
            (author :full-affirmative s12r)
            (author :full-affirmative s12u)
            (author :full-affirmative s12v)
            (author :full-affirmative s12w)
            (author :full-affirmative s12y)
            (author :full-affirmative s13b)
            (author :neutral-negative s13g)
            (author :full-affirmative s13j)
            (author :full-affirmative s14b)
            (author :full-affirmative s14e)
            (author :full-affirmative s14g)
            (author :partial-affirmative s14k)
            (author :full-affirmative s14o)
            (author :full-affirmative s15b)
            (author :full-affirmative s15e)
            (author :partial-negative s15g)
            (author :full-affirmative s16b)
            (author :full-affirmative s16f)
            (author :full-affirmative s16k)
            (author :full-affirmative s17b)
            (author :full-affirmative s17e)
            (author :full-affirmative s17f)
            (author :full-negative s17g)
            (author :full-negative s17j)
            (author :partial-affirmative s17l)
            (author :partial-affirmative s17o)
            (author :full-negative s17r)
            (author :full-affirmative s18b)
            (author :partial-affirmative s18d)
            (author :neutral-affirmative s18f)
            (author :neutral-affirmative s18k)
            (author :neutral-affirmative s18l)
            (author :partial-affirmative s18n))
    :coref ((s2s :same-entity s4s)
            (s4s :same-entity s8f)
            (s8f :same-entity s9j)
            (s9j :same-entity s12l)
            (s12l :same-entity s13h)
            (s13h :same-entity s15h)
            (s15h :same-entity s17i)
            (s17i :same-entity s18o)
            (s2x :same-entity s4x)
            (s4x :same-entity s9s)
            (s9s :same-entity s12h)
            (s12h :same-entity s16e)
            (s16e :same-entity s18g)
            (s4d :same-entity s11g)
            (s11g :same-entity s16c)
            (s8c :same-entity s9c)
            (s9c :same-entity s12c)
            (s10c :same-entity s14c)
            (s14c :same-entity s18c)
            (s1h :same-entity s3r)
            (s2j :same-entity s4j)
            (s4j :same-entity s8h)
            (s8h :same-entity s12s)
            (s12s :same-entity s17k)
            (s1c :same-entity s3c)
            (s1c :same-entity s7c)
            (s1p :same-entity s3p)))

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
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; 气温 :place city; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 随着 ... (5 more)
  you have, the gold does not: and; and :op1 袭击-01; 袭击-01 :ARG0 寒潮; 带来-01 :temporal 当日; 当日 :mod 冬至; 袭击-01 :ARG1 province; and :op2 跌-01; 跌-01; 跌-01 :ARG1 气温; city :part 气温; name :op1 "广州"; name :op2 "市"; 跌-01 :manner 急骤; 急骤 ... (8 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严; 严; 学生 :unit 次; 次 :ord 首 ... (2 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; 环境 :mod 严寒; 严寒; 穿-01 :ARG0 学生; 穿-01 :temporal 寒潮; 穿-01 :aspect performance; 关注-01 :mod 广泛; 关注-01 :aspect state; 引发-01 :temporal 面对-01; 面对-01 :ARG0 学校 ... (1 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低; 低 :degree 最; 最; 随着 :op1 带来-01; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 city; province :part city; and :op2 等; 等; 温 :mod 最低; 最低; 随着 :op1 寒潮; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 发出-01 :ARG1 提醒; 提醒; 发出-01 :temporal 面对-01; 返校-01 :mod 天气; 返校-01 :unit 次; 次 :ord 首; 首; 返校-01 :aspect process; 发出-01 :purpose 要求-02; 要求-02; 要求-02 :ARG1 学校; 要求-02 :ARG2 and; and :op1 强迫-01 ... (5 more)
  you have, the gold does not: and :op1 发出-01; 部门 :place 地; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :aspect performance; and :op2 要求-01; 要求-01; 要求-01 :ARG0 部门; 要求-01 :ARG1 学校; 要求-01 :ARG2 强迫-01; 强迫-01 :ARG0 学校; 返校-01 :ord ordinal-entity; ordinal-entity ... (14 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91 :ARG1 and; 小学 :mod 部分; 强制-01 :ARG1 穿-01; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 家长 :quant 有; 有; 投诉-01 :ARG1 强制-01 ... (7 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG1 外穿-01; 外穿-01; 外穿-01 :ARG1 校服; 外穿-01 :aspect habitual; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect habitual; and :op3 but-91; 投诉-01 :ARG1 and; and ... (5 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01 :ARG1 外套; 外套 :mod 校服; 着-01 :manner 外; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :medium 视频; 表示-01 :ARG1 and; and; and :op1 要求-03; 要求-03; 要求-03 :ARG0 学校; 要求-03 :ARG1 着-01; 着-01 :ARG1 校服; 着-01 :place 外; 外 :op1 外套; 要求-03 :aspect state; and :op2 酷似-01; 表示-01 :aspect performance
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12
  you have, the gold does not: identity-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 穿-01 :aspect state; 要求-01 :mod 强制; 强调-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "广州市"; name :op2 "教育局"
  you have, the gold does not: 教育局 :place city; city; city :name name; name :op2 "市"; 要求-01 :polarity -; 要求-01 :mode imperative; 要求-01 :manner 强制; 要求-01 :ARG1 学生; 要求-01 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 穿-01 :aspect process; 要求-01 :aspect process
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 要求-02 :polarity -; 做好-01 :aspect habitual; 提醒-01 :mod 已; 已; 回应-01 :condition 面对-01 ... (1 more)
  you have, the gold does not: 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; and-but :op1 要求-01; 要求-01; 要求-01 :polarity -; 要求-01 :manner 强制; 要求-01 :ARG0 教育局; 要求-01 :ARG2 校服; 要求-01 :aspect state; 做好-01 :aspect process; 促进-01 :aspect process; 回应-01 :temporal 面对-01 ... (3 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 专家 :mod 教育; 指出-01 :ARG1 下跌-01; 气温 :place 地区; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 壮观; 下跌-01 :aspect performance; 感冒-01 :cause 下跌-01; 易-01 :ARG0 感冒-01; 易-01; 易-01 :aspect state; 感冒-01 :aspect state
  you have, the gold does not: 专家 :topic 教育; 指出-01 :ARG1 and; and; and :op1 壮观-01; 壮观-01; 壮观-01 :ARG0 幅度; 幅度 :mod 下跌-01; 地区 :part 气温; 地区 :mod 南方; 下跌-01 :temporal 今年; 下跌-01 :aspect process; 壮观-01 :aspect state; and :op2 感冒-01; 感冒-01 :aspect process
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :aspect habitual; or :op2 影响-01; or :mode interrogative; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual; 着重-01 :ARG0 implicit-argument; implicit-argument; 着重-01 :ARG2 安全 ... (3 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :aspect state; and :op1 至上-01; 至上-01; 至上-01 :ARG0 生命; 生命; 至上-01 :aspect state; 着重-01 :ARG0 学校; 着重-01 :ARG1 体验-01; 体验-01 :ARG1 安全; 体验-01 :aspect state; 着重-01 :aspect state
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; 表示-01 :ARG1 and; and; and :op1 提醒-01; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 注意-01 :aspect activity; 返校-01 :ARG0 implicit-argument; implicit-argument; 通知-01 :aspect activity; 提醒-01 :aspect habitual; and :op2 要求-01; 要求-01 :ARG0 教育局 ... (21 more)
  you have, the gold does not: 表示-01 :ARG1 提醒-01; 学校 :mod 各; 提醒-01 :ARG2 and; and :op1 and-but; and-but; and-but :op1 提醒-01; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01; 注意-01 :aspect process; 提醒-01 :aspect process; and-but :op2 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 学生; 要求-01 :ARG2 须-01 ... (16 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity -; 可以-01 :temporal 近期
  you have, the gold does not: 呼吁-01 :ARG2 穿-01; 穿-01 :polarity -; 穿-01 :purpose 上下课-00; 上下课-00; 上下课-00 :ARG0 学生; 上下课-00 :aspect process; 穿-01 :aspect process; 呼吁-01 :temporal 近期
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state; 容易-01 :aspect habitual; 异常-01 :temporal 年 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-01; 异常-01 :ARG0 速度; 降温-01 :place 地区; 降温-01 :temporal 今年; 今年; 降温-01 :aspect process; and :op2 感冒-01; 感冒-01 :ARG0 学生; 批 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 体验-01 :ARG0 学生 ... (3 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 保暖-01 :place 天气; 天气 :mod 寒; 寒 ... (4 more)
  you have, the gold does not: 强制-01 :ARG0 中学; 强制-01 :ARG1 校服; 保暖-01 :cause 习惯-01; 保暖-01 :ARG0 学生; 保暖-01 :temporal 天气; 天气 :mod 严寒; 严寒; 保暖-01 :aspect state; 习惯-01 :aspect state
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual ... (1 more)
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 为-02; 为-02; 为-02 :ARG0 安全; 安全; 安全 :possessor 学生; 为-02 :ARG1 任务; 任务 :mod 首要; 为-02 :manner 安排-01; 安排-01 :aspect performance; 为-02 :aspect state
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance; 下达-01 :mod 也; 也
  you have, the gold does not: and; and :op1 下达-01; 教育局 :place city; city; city :name name; name; name :op1 "泉州"; 下达-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 教育局; 通知-01 :ARG1 禁止-01; 禁止-01 :ARG0 教育局; 强迫-01 :ARG2 穿-01; 穿-01 :aspect process ... (23 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :aspect performance; and :op2 安排-01; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01; 适应-01 :beneficiary 学生; 适应-01 :aspect habitual
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :ARG0 or; or; or :op1 延后-01; 日期 :topic 返校-01; 返校-01; 返校-01 :ARG0 学生; 返校-01 :aspect process; 延后-01 :aspect process; or :op2 安排-01; 安排-01 :ARG1 返校-01; 返校-01; 返校-01 :ARG0 学生 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (强制-01(s2) :after 引发-01(s2)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-negative 强迫-01(s4)); (author :full-affirmative 要求-02(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)) ... (99 more)
  you have, the gold does not: (document-creation-time :before 袭击-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (袭击-01(s1) :overlap 跌-01(s1)); (跌-01(s1) :overlap 打破-01(s1)); (document-creation-time :before 当日(s1)); (当日(s1) :overlap 带来-01(s1)); (document-creation-time :depends-on 近年(s1)); (author :full-affirmative 跌-01(s1)); (document-creation-time :before 引发-01(s2)); (引发-01(s2) :before 强制-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (强制-01(s2) :before 返校-01(s2)); (引发-01(s2) :overlap 关注-01(s2)); (引发-01(s2) :overlap 面对-01(s2)); (寒潮(s1) :same-entity 寒潮(s2)); (document-creation-time :before 迎来-01(s3)); (迎来-01(s3) :overlap 随着(s3)); (随着(s3) :overlap 带来-01(s3)); (document-creation-time :depends-on 今年(s3)); (今年(s3) :overlap 迎来-01(s3)); (city(s1) :same-entity city(s3)); (寒潮(s2) :same-entity 寒潮(s3)); (发出-01(s4) :overlap 提醒-01(s4)); (发出-01(s4) :overlap 要求-01(s4)); (要求-01(s4) :overlap 强迫-01(s4)); (强迫-01(s4) :overlap 穿-01(s4)); (发出-01(s4) :overlap 重视-01(s4)); (面对-01(s4) :overlap 返校-01(s4)) ... (149 more)

### Differences between run 2 and the gold

Sentence 1 (随着 冬至 当日 带来 的 罕见 寒潮 袭击 广东 ， 广州 市 气温 急骤 至 3.3 度 ， 打破 近年 纪录 。)
  the gold has, you do not: 急骤-01; 急骤-01 :ARG1 气温; 至-02 :ARG1 气温; 至-02; 至-02 :ARG2 度; 度 :quant 3.3; 打破-01 :cause 度; 纪录 :mod 近年; 至-02 :aspect state; name :op1 "广州市"; 急骤-01 :aspect performance; 急骤-01 :temporal 随着; 袭击-01 :ARG1 寒潮; 带来-01 :ARG0 冬至 ... (2 more)
  you have, the gold does not: and; and :op1 跌-01; 跌-01; 跌-01 :ARG1 气温; name :op1 "广州"; name :op2 "市"; 跌-01 :manner 急骤; 急骤; 跌-01 :goal temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit 度; 跌-01 :temporal 随着; 袭击-01 :ARG0 寒潮 ... (7 more)
Sentence 2 (面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。)
  the gold has, you do not: and; and :op1 强制-01; 穿-01 :aspect state; 强制-01 :force 寒潮; and :op2 引发-01; 引发-01 :ARG1 关注-01; 关注-01; 关注-01 :extent 广泛; 关注-01 :aspect performance; and :condition 面对-01; 环境 :mod 寒; 寒; 寒 :extent 严; 严 ... (4 more)
  you have, the gold does not: 引发-01 :ARG0 强制-01; 面对-01 :ARG0 学校; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; 环境 :mod 严寒; 严寒; 面对-01 :aspect state; 穿-01 :ARG0 学生; 穿-01 :temporal 寒潮; 穿-01 :aspect performance; 引发-01 :ARG1 关注; 关注 ... (1 more)
Sentence 3 (随着 积雪 带来 的 南方 寒潮 ， 广东 广州 等 地 迎来 今年 最低 温 。)
  the gold has, you do not: 迎来-01 :ARG0 have-li-91; have-li-91; have-li-91 :op1 city; city :part province; 温 :mod 低; 低 :degree 最; 寒潮 :source 南方
  you have, the gold does not: 迎来-01 :ARG0 地; 地; 地 :example and; and; and :op1 province; and :op2 city; and :op3 等; 等; have-degree-91 :ARG1 温; have-degree-91; have-degree-91 :ARG2 低; have-degree-91 :ARG3 最; 寒潮 :mod 南方
Sentence 4 (面对 首次 在 寒冷 天气 返校 的 学生 ， 多地 教育 部门 发出 提醒 ， 要求 学校 不能 强迫 学生 穿 校服 ， 重视 学生 安全 。)
  the gold has, you do not: 部门 :unit 地; 地; 地 :quant 多; 多; 发出-01 :ARG1 提醒; 提醒; 返校-01 :mod 天气; 返校-01 :unit 次; 次 :ord 首; 首; 返校-01 :aspect process; 面对-01 :aspect activity; 发出-01 :purpose 要求-02; 要求-02 :ARG2 and ... (6 more)
  you have, the gold does not: and :op1 发出-01; 部门 :mod 多地; 多地; 发出-01 :ARG1 提醒-01; 提醒-01; 提醒-01 :ARG0 部门; 提醒-01 :aspect performance; 面对-01 :ARG0 部门; 返校-01 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 次; 返校-01 :place 天气; 返校-01 :aspect performance ... (13 more)
Sentence 5 (部分 小学 不 强制 校服 外穿 ， 有 校 提供 保暖服 ， 但 也 有 中学生 家长 投诉 ， 初中 强制 外套 要 穿 校服 ， 难 保暖 。)
  the gold has, you do not: but-91 :ARG1 and; 小学 :mod 部分; 强制-01 :ARG1 穿-01; 强制-01 :aspect habitual; 提供-01 :ARG0 学校; 学校; 学校 :quant 有; 提供-01 :ARG1 服; 服; 服 :mod 保暖; 保暖; 提供-01 :aspect process; 投诉-01 :ARG1 强制-01; 强制-01 :ARG1 穿-01 ... (7 more)
  you have, the gold does not: 小学 :quant 部分; 强制-01 :ARG2 外穿-00; 外穿-00; 外穿-00 :ARG1 校服; 外穿-00 :aspect performance; 强制-01 :aspect process; 提供-01 :ARG0 校; 校; 校 :quant 有; 提供-01 :ARG1 保暖服; 保暖服; 提供-01 :aspect habitual; and :op3 but-91; 投诉-01 :ARG1 and ... (12 more)
Sentence 6 (有 学生 发 视频 表示 ， 学校 要求 校服 外套 外 着 ， 许多 学生 酷似 “ 轮胎 人 ” 。)
  the gold has, you do not: 发-01 :purpose 表示-01; 表示-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 学校; 要求-01 :ARG1 着-01; 着-01 :aspect state; 酷似-01 :cause 要求-01; 要求-01 :aspect process; 表示-01 :aspect process
  you have, the gold does not: 表示-01 :ARG0 学生; 表示-01 :ARG1 and; and; and :op1 要求-03; 要求-03; 要求-03 :ARG0 学校; 要求-03 :ARG1 着-01; 着-01 :aspect performance; 要求-03 :aspect state; and :op2 酷似-01; 表示-01 :aspect performance
Sentence 7 (冬至 广州 温 3.3 °C 至 12 °C 。)
  the gold has, you do not: identity-91 :ARG2 range-entity; range-entity; range-entity :op1 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 3.3; range-entity :op2 degree-entity; degree-entity; degree-entity :unit "°C"; degree-entity :value 12
  you have, the gold does not: identity-91 :ARG2 value-interval; value-interval; value-interval :op1 temperature-quantity; temperature-quantity; temperature-quantity :quant 3.3; temperature-quantity :unit °C; °C; value-interval :op2 temperature-quantity; temperature-quantity; temperature-quantity :quant 12; temperature-quantity :unit °C; °C
Sentence 8 (广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。)
  the gold has, you do not: 教育局 :place 市; 市; 市 :name name; 强调-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG1 穿-01; 穿-01 :mod 统一; 返校-01 :aspect process; 穿-01 :aspect state; 要求-01 :mod 强制; 强调-01 :ARG0 government-organization; government-organization; government-organization :name name; name ... (2 more)
  you have, the gold does not: 教育局 :place city; city; city :name name; name :op2 "市"; 强调-01 :ARG1 要求-02; 要求-02; 要求-02 :polarity -; 要求-02 :ARG1 学生; 要求-02 :ARG2 穿-01; 穿-01 :manner 统一; 返校-01 :ARG0 学生; 返校-01 :aspect performance; 穿-01 :aspect performance; 要求-02 :manner 强制 ... (2 more)
Sentence 9 (面对 此 情况 ， 广州 市 教育局 回应 ， 已 提醒 学校 要 重视 安全 ， 不 强制 要求 校服 ， 而是 促进 学生 做好 防寒 保暖 。)
  the gold has, you do not: 回应-01 :ARG2 提醒-01; 提醒-01 :ARG2 and; and :op1 重视-01; 重视-01 :aspect habitual; and-but :op1 要求-02; 要求-02; 要求-02 :ARG1 校服; 要求-02 :aspect habitual; 要求-02 :manner 强制; 要求-02 :polarity -; 促进-01 :ARG1 做好-01; 做好-01; 做好-01 :ARG0 学生; 做好-01 :ARG1 and ... (11 more)
  you have, the gold does not: 回应-01 :ARG1 情况; 情况 :mod 此; 回应-01 :ARG2 and; and :op1 提醒-01; 提醒-01 :ARG2 重视-01; 重视-01 :aspect state; and-but :op1 要求-03; 要求-03; 要求-03 :polarity -; 要求-03 :ARG0 教育局; 要求-03 :ARG1 校服; 要求-03 :manner 强制; 要求-03 :aspect process; 促进-01 :ARG1 做好-00 ... (11 more)
Sentence 10 (教育 专家 指出 ， 南方 地区 今年 气温 下跌 幅度 壮观 ， 首批 返校生 易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 下跌-01; 地区 :direction 南方; 气温 :temporal 今年; 下跌-01 :ARG2 幅度; 幅度 :extent 壮观; 下跌-01 :aspect performance; 感冒-01 :cause 下跌-01; 易-01 :ARG0 感冒-01; 易-01; 易-01 :aspect state; 感冒-01 :aspect state
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 幅度; 幅度 :mod 下跌-01; 地区 :mod 南方; 下跌-01 :temporal 今年; 下跌-01 :aspect process; have-mod-91 :ARG2 壮观; have-mod-91 :aspect state; and :op2 感冒-01; 感冒-01 :mod 易; 易 ... (1 more)
Sentence 11 (强制 校服 或 影响 安全 。 教育 部门 指引 学校 以 生命 至上 ， 着重 学生 体验 安全 。)
  the gold has, you do not: and :op1 or; or; or :op1 强制-01; 强制-01 :ARG1 校服; 强制-01 :aspect habitual; or :op2 影响-01; or :mode interrogative; 指引-01 :ARG2 and; and; and :op1 have-manner-91; have-manner-91; have-manner-91 :ARG1 生命-至上; 生命-至上; have-manner-91 :aspect habitual ... (6 more)
  you have, the gold does not: and :op1 影响-01; 影响-01 :ARG0 强制-01; 强制-01 :ARG2 校服; 强制-01 :aspect process; 指引-01 :ARG2 至上-01; 至上-01; 至上-01 :ARG0 生命; 生命; 至上-01 :aspect state; and :op3 着重-01; 着重-01 :ARG0 部门; 着重-01 :ARG1 体验-01; 体验-01 :ARG1 安全; 着重-01 :aspect performance
Sentence 12 (广州 教育局 22 日 表示 ， 提醒 各 学校 在 通知 返校 时 ， 应 提醒 学生 注意 保暖 ， 而 非 强制 要求 必须 穿 校服 ， 此外 ， 也 )
  the gold has, you do not: and :op1 表示-01; and; 学校 :quant 各; 提醒-01 :ARG2 提醒-01; 提醒-01 :ARG0 教育局; 保暖-01 :aspect state; 注意-01 :aspect activity; 返校-01 :ARG0 implicit-argument; implicit-argument; 通知-01 :aspect activity; 提醒-01 :aspect habitual; and :op2 要求-01; 要求-01; 要求-01 :ARG0 教育局 ... (25 more)
  you have, the gold does not: 学校 :mod 各; 提醒-01 :ARG2 and-but; and-but; and-but :op1 提醒-01; 提醒-01 :ARG0 学校; 提醒-01 :ARG2 注意-01; 保暖-01 :aspect process; 注意-01 :aspect process; and-but :op2 要求-03; 要求-03; 要求-03 :polarity -; 要求-03 :ARG0 学校; 要求-03 :ARG1 必须-01; 必须-01 ... (18 more)
Sentence 13 (宁波 多所 学校 同样 呼吁 ， 近期 学生 可以 不 必 穿 校服 上下课 。)
  the gold has, you do not: 学校 :unit 所; 所; 学校 :quant 多; 多; 呼吁-01 :ARG1 可以-01; 可以-01; 可以-01 :ARG0 必-01; 必-01; 必-01 :ARG1 穿-01; 穿-01 :aspect habitual; 穿-01 :temporal 上下课; 上下课; 上下课 :aspect habitual; 必-01 :polarity - ... (1 more)
  you have, the gold does not: 学校 :quant 多所; 多所; 呼吁-01 :ARG2 穿-01; 穿-01 :polarity -; 穿-01 :purpose 上下课-00; 上下课-00; 上下课-00 :ARG0 学生; 上下课-00 :aspect activity; 穿-01 :temporal 近期; 穿-01 :aspect performance
Sentence 14 (专家 指出 ， 南方 地区 今年 降温 速度 异常 ， 第一 批 体验 寒冬 的 学生 容易 感冒 。)
  the gold has, you do not: 指出-01 :ARG1 异常-01; 异常-01 :ARG1 速度; 降温-01 :ARG0 地区; 降温-01 :aspect performance; 容易-01 :cause 异常-01; 容易-01; 容易-01 :ARG0 学生; 批 :ord 第一; 第一; 体验-01 :ARG1 学生; 容易-01 :ARG1 感冒-01; 感冒-01 :aspect state; 容易-01 :aspect habitual; 异常-01 :temporal 年 ... (3 more)
  you have, the gold does not: 指出-01 :ARG1 and; and; and :op1 异常-01; 异常-01 :ARG0 速度; 降温-01 :place 地区; 降温-01 :temporal 今年; 今年; 降温-01 :aspect process; and :op2 感冒-01; 感冒-01 :ARG0 学生; 批 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 体验-01 :ARG0 学生 ... (5 more)
Sentence 15 (而 部分 中学 过去 习惯 强制 校服 ， 或 令 学生 在 严寒 天气 难以 保暖 。)
  the gold has, you do not: or-91; or-91 :op1 习惯-01; 强制-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 校服; 习惯-01 :aspect habitual; or-91 :op2 令-01; 令-01; 令-01 :ARG0 中学; 令-01 :ARG1 学生; 令-01 :ARG2 保暖-01; 天气 :mod 寒; 寒; 寒 :extent 严 ... (3 more)
  you have, the gold does not: 强制-01 :ARG0 中学; 强制-01 :ARG2 校服; 保暖-01 :cause 强制-01; 保暖-01 :ARG0 学生; 天气 :mod 严寒; 严寒; 保暖-01 :aspect process; 习惯-01 :aspect state
Sentence 16 (教育 部门 提醒 ， 学校 在 安排 下 应 以 学生 安全 为 首要 任务 。)
  the gold has, you do not: 提醒-01 :ARG1 安排-01; 安排-01 :ARG0 学校; 安排-01 :mod have-manner-91; have-manner-91; have-manner-91 :op1 identity-91; identity-91; identity-91 :ARG1 安全-01; 安全-01; 学生 :ARG0 安全-01; 安全-01 :aspect state; identity-91 :ARG2 任务; 任务 :extent 首要; identity-91 :aspect state; have-manner-91 :aspect habitual ... (1 more)
  you have, the gold does not: 提醒-01 :ARG1 学校; 提醒-01 :ARG2 为-02; 为-02; 为-02 :ARG0 安全; 安全; 安全 :mod 学生; 为-02 :ARG1 任务; 任务 :mod 首要; 为-02 :manner 安排-01; 安排-01 :aspect performance; 为-02 :aspect state
Sentence 17 (泉州 教育局 也 下达 通知 ， 禁止 校方 强迫 学生 穿 校服 ， 这 将 保障 学生 在 久未 经历 寒潮 的 情况 下 ， 及时 做足 防护 。)
  the gold has, you do not: 教育局 :place 泉州; 泉州; 下达-01 :ARG1 通知; 通知; 通知 :content 禁止-01; 穿-01 :aspect state; 强迫-01 :aspect performance; 下达-01 :mod 也; 也
  you have, the gold does not: and; and :op1 下达-01; 教育局 :place city; city; city :name name; name; name :op1 "泉州"; 下达-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 教育局; 通知-01 :aspect performance; and :op2 禁止-01; 禁止-01 :ARG0 教育局; 强迫-01 :ARG2 穿-01 ... (26 more)
Sentence 18 (专家 建议 ， 学校 适度 延后 返校 日期 ， 或 安排 分批 返校 ， 均 有利于 学生 适应 。)
  the gold has, you do not: 建议-01 :ARG1 and; and; and :op1 延后-01; 日期 :mod 返校; 返校; 延后-01 :aspect performance; and :op2 安排-01; 安排-01; 安排-01 :ARG0 学校; 安排-01 :ARG1 返校; 返校; 返校 :mod 分批; 安排-01 :aspect performance; 建议-01 :purpose 适应-01 ... (2 more)
  you have, the gold does not: 建议-01 :ARG1 有利于-01; 有利于-01; 有利于-01 :ARG0 or; or; or :op1 延后-01; 日期 :mod 返校-01; 返校-01; 返校-01 :aspect process; 延后-01 :aspect process; or :op2 安排-02; 安排-02; 安排-02 :ARG0 学校; 安排-02 :ARG2 返校-01; 返校-01 ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (急骤-01(s1) :before 袭击-01(s1)); (document-creation-time :before 急骤-01(s1)); (急骤-01(s1) :overlap 打破-01(s1)); (author :full-affirmative 至-02(s1)); (author :full-affirmative 打破-01(s1)); (author :full-affirmative 急骤-01(s1)); (author :full-affirmative 急骤-01(s1)); (面对-01(s2) :depends-on 返校-01(s2)); (引发-01(s2) :depends-on 关注-01(s2)); (author :full-affirmative 关注-01(s2)); (author :full-affirmative 面对-01(s2)); (author :full-affirmative 返校-01(s2)); (急骤-01(s1) :depends-on 迎来-01(s3)); (迎来-01(s3) :overlap 带来-01(s3)); (author :full-affirmative 迎来-01(s3)); (急骤-01(s1) :same-entity 寒潮(s3)); (发出-01(s4) :after 返校-01(s4)); (要求-02(s4) :after 强迫-01(s4)); (要求-02(s4) :after 重视-01(s4)); (强迫-01(s4) :after 穿-01(s4)); (author :full-negative 强迫-01(s4)); (author :full-affirmative 学校(s4)); (and(s2) :depends-on but-91(s5)); (but-91(s5) :depends-on 强制-01(s5)); (强制-01(s5) :depends-on 穿-01(s5)); (but-91(s5) :depends-on 提供-01(s5)); (提供-01(s5) :overlap 初中(s5)); (投诉-01(s5) :before 强制-01(s5)) ... (95 more)
  you have, the gold does not: (document-creation-time :before 跌-01(s1)); (跌-01(s1) :overlap 袭击-01(s1)); (袭击-01(s1) :overlap 带来-01(s1)); (跌-01(s1) :overlap 打破-01(s1)); (document-creation-time :before 当日(s1)); (当日(s1) :overlap 带来-01(s1)); (author :full-affirmative 跌-01(s1)); (document-creation-time :before 引发-01(s2)); (强制-01(s2) :overlap 穿-01(s2)); (强制-01(s2) :overlap 面对-01(s2)); (面对-01(s2) :overlap 返校-01(s2)); (穿-01(s2) :overlap 寒潮(s2)); (document-creation-time :before 迎来-01(s3)); (带来-01(s3) :overlap 迎来-01(s3)); (寒潮(s1) :same-entity 寒潮(s3)); (city(s1) :same-entity city(s3)); (province(s1) :same-entity province(s3)); (发出-01(s4) :overlap 提醒-01(s4)); (面对-01(s4) :overlap 返校-01(s4)); (发出-01(s4) :overlap 要求-02(s4)); (要求-02(s4) :overlap 强迫-01(s4)); (强迫-01(s4) :overlap 穿-01(s4)); (发出-01(s4) :overlap 重视-01(s4)); (author :full-affirmative 提醒-01(s4)); (author :neutral-negative 强迫-01(s4)); (author :full-affirmative 穿-01(s4)); (学生(s2) :same-entity 学生(s4)); (学校(s2) :same-entity 学校(s4)) ... (129 more)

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
