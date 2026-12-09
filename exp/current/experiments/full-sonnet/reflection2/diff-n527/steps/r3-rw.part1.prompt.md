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

- These notes come from Chinese (zh) text: news (including a wiki article on the Manchester Arena bombing), wiki entries (including one about a tabloid newspaper and the rumours it spread, and a video-game entry with plot summary, gameplay, release and sales), biographies, video games, TV shows and TV stations, a TV episode (plot summary, production, reception), reality-show season summaries (天桥 骄子), plot summaries, coins and products, tech, religion, history and culture (memorial archways), disasters and weather, war (Gaza, Myanmar) and education policy. The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence, even when the sentence has two clauses or a 。 inside it. Never write `multi-sentence`, and never write a second graph. Join clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`, `have-reason-91` or `:cause`.
  - **Every variable is defined once in the whole document. Check this before you finish.** In run 1 of one document, sentence 40 used `s40u` twice. The graph could not be read, and the whole sentence was lost. In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:time` outside a date-entity, `:participant`, `:goal` for numbered destinations.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital`, `hospital-placeholder`, `城市` or invented hybrids such as `戴立克-单位` as an entity type.
    - A hospital → `facility`: 舒哈达 阿克萨 医院 → `(facility :name (name "舒哈达" "阿克萨" "医院"))`.
    - A street → `road`.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`, `:time (s28h / h19m30)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values. A letter grade is a node: B 的 评分 → `(score-on-scale-91 :ARG1 (b))`, not `:value "B"`.
    - Write numbers in digits: 697 万 → `6970000`; 24 , 470 → `24470`; 一百万 英镑 → `(monetary-quantity :quant 1000000 :unit (英镑))`.
    - Exception: when 万元 is written, it stays the unit: 5.6 万元 → `:quant 5.6 :unit (万元)`.
    - Latin letters used as a plain concept are written in lowercase: 3D 调查 → `(调查 :mod (3d))`; UNRWA → `(unrwa)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(美元)`.
    - Exception: an English gloss in brackets after a term becomes a lowercase hyphenated concept through identity-91: 去冲突 地带 （ deconflicted zone ） → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`. An English title after a book title → a second named book: 《 谁 是 博士 》 （ Who Is the Doctor ） → `(book :name (name "谁" "是" "博士") :ARG1-of (identity-91 :ARG2 (book :name (name "Who" "Is" "the" "Doctor"))))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → `(牌坊 :mod (贞孝) :mod (节烈))`, but 贞孝节烈 牌坊 → `(牌坊 :mod (贞孝节烈))`.
    - 贞节 旌表 制度 → `(制度 :mod (旌表 :mod (贞节)))`.
    - 奇闻 轶事 → two nodes `(and (奇闻) (轶事))`.
    - Never glue tokens together. Not 贞孝节烈 from 贞孝 节烈, not 收费电视 from 收费 电视, not 有线电视 from 有线 电视, not 全国政协 from 全国 政协, not 文化大革命 from 文化 大革命, not 爱国主义 from 爱国 主义, not 时间领主 from 时间 领主 (→ `(领主 :mod (时间))`), not 恐怖主义 from 恐怖 主义 (→ `(主义 :mod (恐怖))`), not 近年来 from 近年 来 (→ `(来 :op1 (近年))`).
      - Exceptions, gold: 总括 而言 → one node `总括而言`; 袭击 案 → `袭击案`; 一行 人 → `一行人`; 名 侦探 → `名侦探`; 生命 条 → `生命条`; 岛上 → one node `岛上`.
    - Never split a single token: 第一夫人, 黑帮, 常客, 关键字, 突发事件 are one node each (not 夫人 with have-degree-91 for 第一, and not 帮 :mod 黑).
      - Exception, gold: 这时 → `(时 :mod (这))`. 此时 stays one node. 多国 → `(国 :quant (多))`; 反恐 → `(反-01 :ARG1 (恐))`; 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者 → `(者 :ARG0-of (掌权-01))`; 抄袭者 → `(者 :ARG0-of (抄袭-01))`; 所在地 → `(地 :ARG1-of (所在-01 :ARG0 X))`.
  - A named person is `individual-person`. `person` is only for 我们/我/你, for 他们, and for a counted, unnamed "人" in a list (遇难者 中 1 人 … → `(person :quant 1 …)`).
- **Modal triples. This is the most frequent error, in every document:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person variable first.
    - Both runs of the TV-episode document wrote dozens of triples like `(s10c :full-affirmative s10f)`, and the runs of the Manchester news did it again (`(s7a :full-affirmative s7d)`, `(s13i :full-negative s13k)`). All of these are wrong. The gold has `(author :full-affirmative X)` (or `(author :full-negative X)`) for every one of them.
  - **Never use `:unspecified`.** The complements of 试图, 企图, 打算, 协助, 令, 让, 要求, 诱使, 决定, 决议, 利用, 计划 and the purposes all take `(author :full-affirmative X)`.
  - **Every event node gets its own modal triple, not only the root or the `and` node.** In the Manchester news, run 2 gave triples only to the sentence roots (and to `and`/`consecutive` nodes) and lost hundreds of triples. In the video-game document, run 1 again gave triples mostly to the roots. Every predicate in the graph needs a triple: relative clauses (收费-01, 播放-01, 袭击-01 in 袭击者, 死-01 in 死者, 掌权-01 in 掌权者, 废弃-01, 受害-01), purposes, complements, the event inside a `:temporal`, identity-91, have-mod-91, have-rel-role/org-role nodes and event nouns. Never give a modal triple to `and`, `consecutive` or `but-91`; give it to their ops. Never give a modal triple to a non-event node (现象, person, thing).
  - The gold writes `(author :full-affirmative X)` even for:
    - the content of 宣布, 指出, 称, 声称, 表明, 指, 认为, 表示, 坚持, 写道, 写下, 告知, 深信 and 报告, also when a character in a plot says or thinks it, and also when the author presents it as fact;
    - the complements of 须, 要求, 计划, 允许, 申请, 致力于, 开始, 希望, 呼吁, 愿意, and of purposes.
  - A future event announced inside reported content (告诉 X 戴立克 将会 发动 袭击) → `(author :partial-affirmative 发动-01)`.
  - **Rumour and second-hand reports → `(author :partial-affirmative X)` for the reported events:**
    - the content of X 引用 报导 , 据传, 传, 据 X 报导, 据 照片 显示, and a dubious source's 称/声称;
    - this applies to every event inside that content, including relative clauses and purposes;
    - the reporting verbs themselves (引用-01, 报导-01) stay `full-affirmative`.
  - The content of 怀疑 (X 怀疑 在 叙利亚 策划 袭击 …) and of 可能 → `(author :neutral-affirmative X)` for each content event; 怀疑-01 itself is full-affirmative.
  - An event with `:polarity -` takes `(author :full-negative X)`. 不能 接受 → `neutral-negative`.
  - **不太 / 不 太 + verb (他 不 太 满意 这集) → no `:polarity -` and no 太 node: `(author :partial-negative 满意-01)`.** 不太可能 → `neutral-negative`. 无法/难以 → `partial-negative`.
  - 能/可以/可/可能/似乎 → `neutral-affirmative`. Write no `:mod (可)` node: 冠军 设计师 可 得到 X → `(author :neutral-affirmative 得到-01)`, and the same for the 获得 joined to it. 指令 能 让 玩家 … → `(author :neutral-affirmative 让-02)`.
    - 可 追溯, 可 于 全国 … 接收 and 可 清楚 地 看到 are neutral-affirmative.
    - The gold once wrote 认为 可 通过 谈判 化解 as `(可-02 :ARG0 (化解-01 …))`.
    - 可能 is a modal, not a predicate node over its clause: 幕后 的 操作者 可能 是 民主党 → `(identity-91 …)` with `(author :neutral-affirmative identity-91)`. Never write 可能-01.
- **`:quote` (from the content to the reporting event): it depends on the genre.**
  - **News article about an incident (the Manchester bombing document):** the gold put `:quote <reporting verb>` on the events of the content of 声称, 表示, 称, 告诉, 宣布, 写道, 声明 and 报道 称, also inside a quotation in 「 」 or “ ”. It points to the reporting verb, even when the content is a noun phrase (称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” → `:quote` on 袭击-01).
  - Report-heavy tabloid texts that retell what papers claimed (报导, 宣称, 指, 称, 声称) are handled the same way. There `:quote` points to the speech verb itself (报导-01, 宣称-01, 指-02, 称-02), never to 引用-01.
  - A direct quotation in “ ” after 写道 or 说: 临时 裁决 中 写道 ： “ A ， 而是 B ” → `(写道-01 :ARG1 (and-but :op1 A :op2 B :quote s9x) :ARG2 (裁决-01 :mod (临时)))`.
  - **The biography, reality-show, Gaza, TV-episode and video-game gold had no `:quote` at all**, even for 称, 声称, 表明, 宣布, 表示, 认为, 指, 告诉, 直言 and 写下 “ … ”. There the content is just a numbered argument (写下 感慨 ： “ … ” → `(感慨 :ARG1-of (identity-91 :ARG2 content))`). In a story's plot and in a company's announcement about a product, write no `:quote`.
- **Coreference:**
  - Link the document's main topic entity across sentences, including 该台, 该刊, 该 周报, 该 X, 此 游戏, 本季, 这集, 其 and pronouns that refer to it. In a biography, chain every mention of the person (name, 他, implicit subjects) from sentence to sentence. The gold of the TV-station and archway documents linked the station or archway in almost every sentence, often each mention to the first one: `(s1x :same-entity s3x8)`.
    - **News about one incident:** chain every mention of the incident as `:same-event`: 爆炸, 事发, 事件, 袭击, 爆炸案, 案发, 此一 事件, 为此. Also chain the attacker (袭击者, his name, 他), his family, the concert (演唱会 = the named tour show), the arena or stadium (体育场, 竞技场), the city, the singer, the clubs and the police. The gold had about 90 coref triples for 60 sentences; the runs had 25–35.
    - Season summary: the show in sentence 1 = every later 本季; chain the 设计师 group, the 评审们, recurring named people (海蒂·克隆, 提姆·冈恩, Michelle), the magazine, the sponsors and the cities from sentence to sentence.
    - Plot summary: chain every character (博士, 琼斯, 格拉斯, the 戴立克 group and the pronouns 他们/他 for them), the recurring places and objects (帝国大厦, 胡佛 村, 接收器, 天台), and 这集 = the episode named in sentence 1.
    - **Video-game entry (about 150 gold triples for 82 sentences):** chain each character from mention to mention (柯南, 金田一, every named suspect, victim and 掌权者), the islands (夕闇岛, 日暮 岛, 「 另 一个 夕闇岛 」), the recurring events (25 年前 的 惨剧 `:same-event` from mention to mention; 寻找 … 寻找; 调查 … 调查; 侦破 案件 … 侦破), the game (此 游戏, 其) in every sentence, each gameplay command (「 对话 」 指令 …) to its first mention in the list, 「 解决 」 阶段, and the release (发布 … 发布). 他们 for a group of named characters → `(他们 :subset-of 一行人)` or `:same-entity` with the previous 他们; 二人 → `:subset-of` each of the two named people. 因此 → `(previous event :same-event thing)`.
    - Also link recurring secondary referents: the source paper (大纪元 时报) from report to report, NASA, the photo, the airplane, 柯林顿, a news item and its later 该 新闻/此 新闻, and a country named again (日本 … 日本).
  - Link repeated events: 申请 … 申请 获批 → `:same-event`; 改组 … 改组 后 → `:same-event`; 通过 (a law) … 宣布 通过 → `:same-event`; 为此 / 此 → `:same-event` with the event it refers to.
  - A family member mentioned again with a wider term → `:subset-of` (弟兄 → 弟弟; 父母 → 父亲). A general class → a specific member of it → `:subset-of`.
  - Skip incidental entities that recur only by name.
  - **Never link a node to itself and never link inside one sentence.** Runs again wrote `(s7g :same-entity s7g)`, `(s7r :same-entity s7r)` and `(s11x :same-entity s11h)`. Inside one sentence, use the same variable instead.
  - Never link name nodes, and never link adverbs or modifiers (run 2 wrote `(同样 :subset-of 本季)`). Never link an event to an entity (包括-01 to an island).
  - In a short news report with few repeated referents (Gaza), keep it to about 8 triples.
- **Times and dates:**
  - Clock times go inside a date-entity: `(date-entity :time (h19m30))`.
    - Afternoon and evening times are written on the 24-hour clock: 当晚 11 : 30 → `h23m30`; 傍晚 1 点 32 分 → `h13m32`.
    - A weekday goes into the same date-entity: 星期六 11 : 40 → `(date-entity :weekday (星期六) :time (h23m40))`. Several times → `and` of date-entities.
    - **当晚/第二天/翌日 with a clock time go into the date-entity as `:day`**: 当晚 22 点 33 分 → `(date-entity :day (当晚) :time (h22m33))`; 第二天 傍晚 1 点 32 分 → `(date-entity :day (第二天) :time (h13m32))`. **Never `:weekday` for 第二天/翌日.**
    - Without a clock time: 第二天 早上/晚上 → `:temporal (第二天 :temporal (早上))`. 当晚 alone → `:temporal (当晚)`.
    - 每晚 7 : 30 → `:frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30)))`.
  - Weekday and part of the day go into one date-entity: 星期五 下午 → `(date-entity :weekday (星期五) :dayperiod (下午))`; 4 月 1 日 晚 → `(date-entity :year 2024 :month 4 :day 1 :dayperiod (晚))`.
  - 同年 秋季 → `(date-entity :year 2001 :season (秋季))`, with the year filled in. Use the same way for 同年 + month.
  - **Historical periods → `:era`:**
    - 中国 古代 → `:era (古代 :place (country "中国"))`; 在 清代 → `:era (清代)`; 在 封建 时代 → `:era (时代 :mod (封建))`; 民国 十三 年 十一 月 → `:era (民国 :year (十三) :month (十一))`.
    - 二战 时期 → `(date-entity :era (二战时期))` or `:era (二战)`.
    - 大 萧条 的 纽约市 → `(city "纽约市" :temporal (date-entity :era (大萧条)))`. 以 大 萧条 为 时代背景 → `(为-02 :ARG1 (背景 :mod (时代)) :ARG2 (date-entity :era (大萧条)))`.
    - A named period that is an event: 文化 大革命 时期 → `(时期 :temporal-of (event :name (name "文化" "大革命")))`.
  - 当地 时间 → `:timezone (时间 :mod (当地))`.
  - **X 前/后 N 天/小时 (N days or hours before or after X)** → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`; the gold also wrote `(temporal-quantity :quant 3 :unit (天) :temporal (后 :op1 (事发-01)))`. **Never write `后 :op1 X :duration N` and never `后 :quant 3`.** Both runs did this in 事发 后 三天 and 事发 后 几小时. 数天 后 → `(后 :op1 (temporal-quantity :quant (数) :unit (天)))`.
  - **事发 → `事发-01`, never 发生-01 and never a 时 node.** 事发 时 → `:temporal (事发-01)`; 事发 后 → `:temporal (后 :op1 (事发-01))`; 案发 → 案发-01. Both runs again wrote `(时 :op1 (发生-01))` in every sentence that had 事发.
  - 此后 → `(后 :op1 (此))`. 在此 之前 → `(之前 :op1 (thing))`.
  - Keep 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 翌年, 早前, 去年, 今年, 近年, 近期, 从小, 从此, 事后 and 过去 as word nodes.
  - Before/after and limits:
    - X 后 → `(后 :op1 X)`; the gold also wrote `:temporal (X-event :mod (后))`, and a "X 之后 ， Y" at the start of a sentence as `consecutive`.
    - X 前 → `(前 :op1 X)`; X 之前/以前 → `(之前/以前 :op1 X)`: keep the word as written. 25 年前 → `(前 :op1 (temporal-quantity :quant 25 :unit (年)))`. X 前夕 → `(前夕 :op1 X)`.
    - 直到 X → `(直至/直到 :op1 X)`, as written.
    - 截至 date → `(截至 :op1 date)`. But 至 2007 年 meaning "by 2007" was a plain `:temporal (date-entity :year 2007)`.
    - 自 X 以来 最 … / 首起 → `:range (以来 :op1 X)` on the have-degree-91 or ordinal-entity.
  - 由 X 起 (from X on) → `:range (起 :op1 X)`. 在 四个月内 → `:range (内 :op1 (temporal-quantity :quant 4 :unit (月)))`.
  - **在 X 时 / 当 X 时 / X 时 / 在 X 期间 is rare as a node: write X directly as `:temporal X`, with no 时 node.** Examples: 在 发表 文章 时 → `:temporal (发表-01 …)`; 在 爆炸 时 → `:temporal (爆炸-01)`; 在 调查 时 → `:temporal (调查-01)`; 逃走 时 掳走 → `(掳走-01 :temporal (逃走-01 :aspect activity))`; 当 X 要 说出 … 时 → `:temporal (说出-01 :aspect process)`. 2000 年 总统大选 时 → `:temporal` of the election. Both runs of the video-game document again wrote `(时 :op1 …)` in every such sentence. (期间 :op1 X was accepted once.)
  - **"X 临近 尾声 ， Y 发生" → Y is the root with `:temporal (临近-01 :ARG0 X :ARG1 (尾声))`**, not an `and` of two clauses.
  - **在 X 的 同时 , Y → `(have-temporal-91 :ARG1 Y :ARG2 X)` or simply `(Y :temporal X)`** (video-game gold: 在 金田一 破解 案件 同时 → `:temporal (破解-01 … :aspect activity)`); never but-91 and never a 同时 node.
  - **A span "X 至 Y 间" → `:duration (间 :op1 X :op2 Y)`; 在 X 至 Y 间 → `:duration (between :op1 X :op2 Y)`.** Write no 至 node inside a span. 小学 三 、 四年级 时 → `:temporal (between :op1 … :op2 …)`.
  - 在 一个 星期 中 / 在 那个 星期 中 → `:temporal (星期 …)`, with no 中 node. 在 2009 年 2 月 第二个 星期 中 → `:temporal (星期 :ord (ordinal-entity :value 2) :temporal (date-entity :year 2009 :month 2))`.
  - 2022 年 年底 → `(底 :part-of (date-entity :year 2022))`. 1930 年代 → `:era 1930`. 20 世纪 30 年代 → `(date-entity :century 20 :decade 30)`.
  - **A duration written with a unit noun is a temporal-quantity**: 数十 秒钟 → `(temporal-quantity :quant (数十) :unit (秒钟))`; 一天 的 时间 → `(时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))`, never `(时间 :quant 1 :unit (天))`. 案发 数 小时 内 → `(内 :op1 (temporal-quantity :quant (数) :unit (小时)))`. 短暂 拥有 → `:duration (短暂)`. 只用 了 3 天 → `:duration (temporal-quantity :quant 3 :unit (天) :mod (只))`.
  - **Ages:** 13 岁 的 于海 → `:age (temporal-quantity :quant 13 :unit (岁))`; the news gold also wrote a bare `:age 22`. 未满 15 岁 → `(满-02 :ARG0 person :ARG1 (temporal-quantity :quant 15 :unit (岁)) :polarity -)`.
  - Frequency: 每天 两次 → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`. A plain 每天 → `:frequency (每天)`. 救 了 X 一把 → `:frequency (rate-entity-91 :ARG1 1)`.
  - **N 次 on one event (连续 3 次 空袭) → `:frequency 3` on the event**, with `:manner (连续)`.
  - Ordinals:
    - The Nth occurrence (第三次 袭击, 第 2 次 机会) → `:ord (ordinal-entity :value 3 :unit (次))`.
    - First times and batches: 首批 返校生 → `(返校生 :unit (批 :ord (首)))`. An event done 首次/初次 → `:ord (ordinal-entity :value 1 :unit (次))` (the video-game gold also wrote `:ord (ordinal-entity :value 1)`). 首名 人类 → `(人类 :ord (ordinal-entity :value 1 :unit (名)))`. 首个 X → `(X :ord (ordinal-entity :value 1 :unit (个)))`. 首任 主席 → `(主席 :mod (首任))`.
    - 名列 第 7 → `(名列-01 :ARG1 (ordinal-entity :value 7))`; 排行 第 16 → `(排行-01 :ARG0 X :ARG1 (ordinal-entity :value 16))`. 销量 第六 高 → `(销量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6)))`.
  - **Seasons and "the last one":**
    - 天桥 骄子 第十一季 → `(show :name (name "天桥" "骄子") :ord (ordinal-entity :value 11 :unit (季)))`. The ordinal is never a name op.
    - 本季 最后 一场 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`. Never `have-degree-91` with 后/最 for 最后.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.**
  - Use `-00` only when the lookup says "Not in PropBank", or when the gold list below gives `-00`.
  - **The gold list overrides the lookup.** Both runs wrote 制伏-01 and 诱使-01 although 制伏-00 and 诱使-00 are on the list, and earlier runs wrote 接触-01 although 接触-00 is on it (the news gold wrote 接触-01; both are accepted).
  - Do not swap in a longer, shorter or different word:
    - 成 → 成-01 (not 成为-01); 当上 → 当上-01 (not 成为-01).
    - 到 → 到-01 (not 来到-01); 走到 → 走到-01 (not 来到-01 with 走).
    - 杀掉 → 杀掉-01 (not 杀-01); 被 杀 → 杀-01. 更 改为 / 更改 为 Y → `(更改-01 :ARG0 X :ARG1 thing :end-state Y)` (not 改为-01).
    - 意识 到 → 意识-01; 企图 → 企图-01 (not 试图); 首播 → 首播-01 (not 播放-01 with an ordinal).
    - 置于 → 置-01; 摄得 → 摄-00; 身染 → 染-02 (ARG1 the disease); 送 进 → 送进-01.
    - News gold: 写道 → 写道-01 (not 写-01; ARG2 the medium, 于 推特上 → `:ARG2 (cultural-artifact "推特")`); 被捕 → 被捕-01 (ARG0 the person arrested; not 逮捕-01 or 捕-01); 超过 → 超过-01 (not 逾-01); 拍 到 → 拍到-01 (ARG0 the media, ARG2 the person); 回过 → 回-01; 献给 → 献给-01; 系上 → 系上-01; 推向 → 推向-01 (ARG2 the direction).
  - Recorded senses:
    - 致力于-01 (not 致力-01).
    - 不治身亡-01 (one predicate, not 身亡 plus 不治).
    - 长达-01 (ARG0 the thing, ARG1 the length).
    - 印有-01 (ARG0 the thing printed, ARG1 the surface).
    - 刻有-01 (ARG1 the object, ARG2 what is carved).
    - 予以-01 (ARG0 the agent, ARG1 the action): 予以 反击 → `(予以-01 :ARG0 X :ARG1 (反击-01))`.
    - 遭到-01 (ARG0 the sufferer, ARG1 the event): 遭到 冲击 → `(遭到-01 :ARG0 X :ARG1 (冲击-01 :ARG1 X))`, with the cause as `:cause`. But **受到 炸弹 袭击 → no 受到 node: `(袭击-01 :ARG1 X :instrument (炸弹))`** (video-game gold).
    - 用于-01 (ARG1 the thing used, ARG2 the use). 用以-01 (ARG0 the thing, ARG1 the use). 用作-01 (ARG1 the thing, ARG2 the use): 用作 拍摄 电视广告 的 礼服 → `(礼服 :ARG1-of (用作-01 :ARG2 (拍摄-01 …)))`.
    - 简称-01 (ARG1 the full name, ARG2 the short form): （ 简称 UNRWA ） → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
    - 离-02 (ARG0 the thing, ARG1 the reference point, ARG2 the distance).
    - 运-02 (ARG1 the thing, ARG2 the destination).
    - 混-03 (sneak in): `(混-03 :ARG0 person :place place)`.
    - 作为-02 (ARG0 the thing, ARG1 the role): 将 粮食 作为 武器 → `(作为-02 :ARG0 (粮食) :ARG1 (武器))`; 由 A 及 B 交替 作为 主角 → `(作为-02 :ARG0 (and A B) :ARG1 (主角) :manner (交替-01 :ARG0 (and …)))`. Use 作为-01 for 以 X 作为 Y: `(作为-01 :ARG1 X :ARG2 Y :purpose (设计-01 …))`. 捐出 X 作为 基金 → `(X :ARG1-of (作为-01 :ARG2 (基金)))`.
    - 位于 as a relative modifier → `(Y :ARG0-of (位于-01 :ARG1 place))` (位于 卡迪夫 的 布特 公园). 地处 → 地处-01 the same way.
    - **设/设于 (set up, located at) → `设-01` (ARG1 the thing, ARG3 the place)**: 总部 设于 列治文 → `(设-01 :ARG1 (总部) :ARG3 (city …))`. **设在 → `设在-01` (ARG0 the agent, ARG1 the thing, ARG2 the place)**: 把 背景 设在 酒吧 内 → `(设在-01 :ARG0 雷娜 :ARG1 (背景) :ARG2 (内 :op1 (酒吧)))`. Use 设有-01 only when 设有 is written. 不设 X 版 → 设-01 with `:polarity -`.
    - 售予 → `售-01` (ARG0 the seller, ARG1 the thing, ARG2 the buyer). 此 游戏 售出 N 套 游戏 → `(售出-01 :ARG1 (游戏 :quant N :unit (套)) …)`, with no ARG0 for the game.
    - 批予 → `(批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient))`.
    - 启播 (not in PropBank) → `(启-01 :ARG1 (播-01))`.
    - 放 上 → 放上-01. 放到 → 放到-01. 掉 往 / 调往 → 调往-01 (ARG1 the thing, ARG2 the destination).
    - 无意 X → `(无意-01 :ARG0 agent :ARG1 X)`, not X with `:polarity -`.
    - 告吹-00 and 考查-00 (gold).
    - 收费 as a modifier is an event: 收费 电视台 → `(电视台 :mod (收费-01))`. Likewise 竞赛 节目 → `(节目 :mod (竞赛-01))`, 通信 徽章 → `(徽章 :mod (通信-01))`, 推理 漫画 → `(漫画 :mod (推理-01))`.
    - 诉-00, 相隔-00, 隔-00, 穿着-00, 葬-00 (gold).
    - Video-game gold: 看似 Y 的 X → `(X :ARG0-of (看似-01 :ARG1 Y))`; 所谓 的 X → `(X :ARG1-of (所谓-01))`; 成功 + verb → `(verb :ARG0-of (成功-01))` (成功 击败 → `(击败-01 … :ARG0-of (成功-01 :aspect state))`); 经过 调查 , Y → `(Y :manner (调查-01 :ARG0 agent))`; 目睹 X 而 失忆 → `(失忆-00 :reason (目睹-01 …))`; 通信-00 (与 X 通信 → `:ARG2 X`); 失忆-00; 交替-01; 分别-01; 废弃 的 X → `(X :ARG1-of (废弃-01))` (the patient); 含税 → `:ARG2-of (include-91 :ARG1 (税))` on the price.
    - News gold:
      - 提供 X 给/向 Y → 提供-01 (ARG0 the giver, ARG1 the thing, ARG2 the receiver); 提供 庇护 was 提供-02 with `:ARG3 (庇护-01)`.
      - 联系 (有 联系) → 联系-02. 疑似-01 (ARG0 the thing, ARG1 what it is suspected to be). 同情-01 (ARG0 the sympathizer).
      - 破门 → 破-02. 伤-01 (ARG1 the injured person). 死者 → `(者 :ARG0-of (死-01 :aspect state))`.
      - 指定-02, 投入-02, 抵-02, 需要-01 (ARG1 the needed thing), 掀翻-00, 穿透-00, 走散-00, 走失-00.
      - 据 确认 X 是 Y → `(确认-02 :ARG1 X :ARG2 Y)`.
      - X 有 嫌疑 → `(exist-91 :ARG0 X :ARG1 (嫌疑 …))`.
    - TV-episode gold:
      - 指 (claim) → 指-02.
      - 吸引 X 收看 → `(吸引-02 :ARG0 show :ARG1 (人 :quant 6970000) :ARG2 (收看-01))`.
      - 阻止 X 的 阴谋 → 阻止-02.
      - 要求 演员 戴上 → 要求-01 (ARG0, ARG1 the person asked, ARG2 the action). The news gold wrote 要求-02 with the same roles (她 要求 美方 不 继续 泄露 → `(要求-02 :ARG0 她 :ARG1 (方 :mod (country "美")) :ARG2 (继续-01 :polarity - …))`).
      - 赞扬-02, 表示-02, 认为-02 (also 认为-01), 合为-01 (ARG1 the merging entities, ARG2 what they merge into), 改为-01 (ARG1 the thing changed, ARG2 the result), 被迫-01 (ARG1 the forced event), 专用-01 (烧焊 专用 的 手套 → `(手套 :ARG1-of (专用-01 :ARG2 (烧焊)))`), 身为-01 (身为 黑人 的 X → `(X :ARG0-of (身为-01 :ARG1 (黑人)))`), 具-01 (具 智慧 的 人 → `(人 :ARG0-of (具-01 :ARG1 (智慧)))`), 异常-01, 重-02 (戏份 很重 → `(戏份 :ARG0-of (重-02 :degree intensifier))`), 指示-02, 交由-01, 编剧-00, 相救-00, 舍身取命-00, 改掉-00.
      - **距离 as the predicate: X 与 Y 的 距离 为/是 N → `(距离-01 :ARG0 (and X Y) :ARG1 (distance-quantity …))`**, never identity-91 with a 距离 noun. 两者 的 距离 是 8 公里 → `(距离-01 :ARG1 (两者) :ARG2 (distance-quantity :quant 8 :unit (公里)))`.
    - Reality-show gold:
      - 有别于 → 有别-01 (ARG0 本季, ARG1 the others).
      - 分为 → 分-01 (ARG0 the divider, ARG1 the thing divided, ARG2 the parts). The video-game gold wrote 分为-01 (ARG1 the whole, ARG2 the parts).
      - 有关 X 的 Y → `(Y :ARG0-of (有关-01 :ARG2 X))`.
      - 价值 N 的 X → `(X :ARG0-of (价值-01 :ARG1 (monetary-quantity …)))`.
      - 专访 is an event: X 的 专访 → `(专访-01 :ARG0 X :ARG1 interviewee)`.
      - 点出-01.
      - 晋身-00.
      - 投选-00.
      - 心爱-01.
    - Biography gold:
      - 满-02 (age or a requirement reached).
      - 认为-02 for 认为 + content.
      - 了解-02 (know).
      - 摸索-02.
      - 评价-02.
      - 呼吁-01, with the requested action as `:ARG2`.
      - 现任-01 (one predicate, ARG1 the post).
      - 聘-01 for 聘为 (ARG1 the person, ARG2 the post).
      - 评为-01 for 获评 为 (ARG1 the person, ARG2 the title).
      - 喝彩-01.
      - 必须-01 (ARG0 the required event).
      - 不再 担任 → `(不再-01 :ARG0 (担任-01 :ARG0 X :ARG1 post))`.
    - Tabloid gold (the news gold too):
      - 指 (claim) → 指-02 (never 指-01 for a claim; 有 消息 指 … → 指-02).
      - 称 (claim) → 称-02. 称-01 is naming, and also "X 称 事件 是 Y" (`(称-01 :ARG1 事件 :ARG2 Y)`, aspect state).
      - 要求 + action → 要求-03 (ARG1 the requested action).
      - 有 能力 → 有-06.
      - X 与 Y 有 关系 → `(有-03 :ARG0 (and X Y) :ARG1 (关系))`.
      - 属 自己 的 节目 → `(节目 :ARG0-of (属-02 :ARG1 owner))`.
      - 怀 (a child) → 怀-02.
      - 跟进-02, 言-02 (据 X 所言), 算是-01, 注销-00, 好事-00, 背书-00, 加注-00.
      - 看起来 有 这么 一回事 → `(有-04 :ARG1 (事 :mod (这么) :unit (回) :quant 1) :manner (看-05))`.
  - **须/要 (must) is a node: `(须-01 :ARG0 subject :ARG1 event :aspect state)`.** Both runs dropped it in every rule sentence (每位 设计师 须 以 纽约 为 灵感 ， 设计 … → `(须-01 :ARG0 (设计师 …) :ARG1 (为-02 :ARG0 (city "纽约") :ARG1 (灵感) :purpose (设计-01 …)))`). 必须 → 必须-01. 需要 + verb → `(需要-02 :ARG0 player :ARG2 verb :aspect state)` (ARG1 also occurred). 会 (will) gets no node; 要 meaning "about to" gets no node, and the event is `process`.
  - 转型/改组 为 Y (从 X) → `转型-01`/`改组-01` with `:end-state Y` and `:source X`, as the gold writes it.
  - Result complements:
    - 合成 为 Y → `(合成-01 :ARG0 X :ARG1 thing :result Y)`.
    - 改造 成 Y → `(改造-01 :ARG1 thing :ARG2 Y)`.
    - 击致 昏倒 → `(击-01 :ARG0 (闪电) :ARG1 X :result (昏倒-01 …))`.
  - Recorded sense from an earlier document: 结合-01 for a union of a couple, with ARG1 the partners.
  - **Event nouns that have an entry are events, with an aspect:** 空袭-01, 袭击-01, 援助-01, 救援-01, 行动-01 (展开 行动 → `(展开-01 :ARG1 (行动-01 :ARG0 警方))`), 裁决-01, 分析-01, 道歉-01, 调查-01, 改革-01, 广播-01, 专访-01, 报导-01, 呼唤-01, 诅咒-01, 注意-01 (引起 X 注意 → `(引起-01 :ARG1 (注意-01 :ARG0 X))`), 声明-01 (发表 声明 → `(发表-01 :ARG1 (声明-01 :ARG0 X :ARG1 content))`), 同情-01, 慰问-01, 哀悼-01, 默哀-01, 庇护-01, 追思-01, 计划-01, 巡回-01, 演出-01, 非议-01. Do not write them as bare entity nouns.
    - Exception: the biography gold kept 体检, 政审, 通知 and 考核 as plain nouns when they are objects (通过 体检 → `:ARG1 (体检)`). The TV-episode gold also kept 评价, 袭击 (一场 袭击) and 指令 as plain nouns; the news gold wrote 宣布 事件 为 恐怖 袭击 as `(宣布-01 :ARG1 (事件) :ARG2 (袭击 :mod (恐怖)))`. The video-game gold kept 神隐 as a plain noun when it names a phenomenon (现象 「 神隐 」), 证词, 自辩 and 调查 in 俯视图 调查 (a game mode) as plain nouns.
  - Light verb 进行 + an event noun → the event noun is the predicate: 进行 改革 → `(改革-01 :ARG1 company)`; 进行 过 秘密 检查 → `(检查-01 … :manner (秘密))`. Never write a 进行-01 head. Exception: 挑战赛 以 队制 形式 进行 / 游戏 以 X 形式 进行 → `进行-04` (aspect performance) with `:manner (形式 :ARG1-of (identity-91 :ARG2 X))`.
  - Progressive 正/正在 → no node; give the event `:aspect activity`.
  - **A four-character idiom is one predicate:** 不战而降-01, 行之有效-01, 脱颖而出-01 (ARG1 the contest: 在 考核 中 脱颖而出 → `:ARG1 (考核)`), 全军覆没-01, 硕果仅存-01 (硕果仅存 的 一台 → `(台 :quant 1 :ARG0-of (硕果仅存-01))`), 退而求其次-01, 大打折扣-01, 幸免于难-01, 舍身取命-00 (written 舍身 取命), 格格不入-01, 前所未有 (as a modifier).
    - **不 敌 → 不敌-01**, never 敌-01 with `:polarity -`.
    - Idiom adjectives used as attributes (荒诞不经 的 内容, 骇人听闻 的 恐怖 袭击, 我行我素 的 官员) → `:mod (荒诞不经)`. 不约而同 → `:manner`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 运回-01, 走到-01, 带到-01, 逃到-01, 掳走-01, 带走-01, 找出-01, 救出-01, 说出-01, 捡回-01.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 接触, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失, 失忆.
  - When a compound has no entry, use its verb part: 获批 → `批-01`; 跌至 → `跌-01`; 轻触 → `(触-01 :manner (轻))`.
- **Serial verbs: a motion or means verb followed by a second verb is the head, and the second verb is its `:purpose`. Do not drop the first verb.**
  - 到 山东 招生 → `(到-01 :ARG0 X :ARG1 (province "山东") :purpose (招生-01 :ARG0 X))`.
  - 赴 国外 担任 评委 → `(赴-01 :ARG1 (国外) :purpose (担任-01 …))`.
  - 带队 在 … 演出 → `(带队-01 :purpose (演出-01 :place …))`.
  - 利用 别人 休息 的 时间 练习 X → `(利用-01 :ARG1 (时间 …) :purpose (练习-01 …))`.
  - **Exception, an instrument: 使用/利用/用 + a tool + verb → the second verb is the head and the tool is `:instrument`, with no 使用/利用 node.** 使用 捡回来 的 通信 徽章 与 柯南 通信 → `(通信-00 :ARG0 他们 :ARG2 柯南 :instrument (徽章 :ARG1-of (捡回-01 …)))`; 利用 俯视图 调查 X → `(调查-01 :ARG1 X :instrument (俯视图))`; 利用 遥控 炸药 破门 进入 房屋 → `(consecutive (破-02 :ARG0 警察 :ARG1 (门) :instrument (炸药 :mod (遥控-01))) (进入-01 …))`.
  - 运用 X 的 预算 设计 Y → `(运用-01 :ARG1 (预算 …) :purpose (设计-01 …))`.
  - 前往 X 汲取 灵感 设计 Y → `(前往-01 :purpose (and (汲取-01 …) (设计-01 …)))`.
  - 进入 白宫 引诱 布什 → `(进入-01 :ARG1 building :purpose (引诱-01 …))`.
  - 为 国歌 立法 → `(立法-01 :affectee (国歌))`.
  - 派出 X 试图 杀掉 Y → `(派出-01 :ARG1 X :ARG1 (试图-01 :ARG0 X :ARG1 (杀掉-01 …)))` in the gold; keep 试图.
  - News gold: 护送 59 人 到 医院 → `(护送-01 :ARG1 (人 :quant 59) :ARG2 (到-01 :ARG0 人 :ARG1 (医院 …)))`; 常 去 X 礼拜 → `(and (去-01 …) (礼拜-00 …))`; 派遣 X 赶往 现场 → `(派遣-01 :ARG1 X :ARG2 (赶往-01 …))`.
- **Names:** every token of the name, and every punctuation mark inside it, is its own `:opN`. Never merge tokens (红 新月 会 → `"红" "新月" "会"`, not "新月会"; 美丽 佳人 杂志 → `"美丽" "佳人" "杂志"`).
  - A company name includes a following 游戏/集团 token: 南梦宫 万代 游戏 开发 → `(company "南梦宫" "万代" "游戏")`.
  - The middle dot is its own op when it is a separate token: 何塞 · 安德烈斯 → `"何塞" "·" "安德烈斯"`. A name written as one token (海蒂·克隆) stays one op.
  - Quotation marks “ ” and 「 」 around an ordinary name are not ops (but the news gold kept “ ” in “ 危险 女人 ” 巡回 演唱会, written as `show`).
    - **Exception: a quoted article headline after 一篇/新闻 is a `publication` whose name is every token, the 「 」 included.** Do not analyse the headline's content: 一篇 「 苏联 复制 一万个 希特勒 」 → `(publication :name (name "「" "苏联" "复制" "一万个" "希特勒" "」") :quant 1 :unit (篇))`.
    - 该刊 的 一篇 新闻 「 … 」 → `(新闻 :ARG1-of (identity-91 :ARG2 (publication …)))`.
  - Book-title marks 《 》:
    - Drop them by default: TV episodes, series, books, films, review media, magazines in a game entry (《 周刊 少年 Sunday 》 → `"周刊" "少年" "Sunday"`) and newspapers in a biography (《 IGN 》 → `"IGN"`; 《 影音 俱乐部 》 → `"影音" "俱乐部"`; 《 解放军报 》 → `"解放军报"`).
    - Keep them in the tabloid-type text about newspapers (《 世界 新闻 周报 》 → `"《" "世界" "新闻" "周报" "》"`), in news (《 纽约时报 》 → `"《" "纽约时报" "》"`), in the title of the game that the entry is about (sentence 1: `(game :name (name "《" … "》"))`) and in the earlier lists of game and TV-program names.
  - A title right after a surname and used as the name is part of the name: 三井 镇长 → `"三井" "镇长"`; 葛培理 牧师 → `"葛培理" "牧师"`; 熊田 巡警, 阿笠 博士.
  - An organization preceded by its places is one name: 中华 人民 共和国 湖南省 衡阳县 文物局 → `(government-organization :name (name "中华" "人民" "共和国" "湖南省" "衡阳县" "文物局"))`. The news gold wrote 法国 内政 部长 X as `(X :ARG1-of (have-org-role-91 :ARG2 (government-organization "法国" "内政" "部") :ARG3 (部长)))`.
    - So is an organization with its sub-body: 全国 人大 常委会, 全国 人民 代表 大会 常务 委员会, 中国 音乐家 协会 管乐 学会.
    - So is a learned society: 俄罗斯 应用 飞碟学 学会 → `(academic-organization :name (name "俄罗斯" "应用" "飞碟学" "学会"))`.
    - An ordinal before it (第十二届) is `:ord` on the organization, not part of the name.
  - An award or title with an ordinal: “ 第四届 北京 十大 杰出 青年 ” → `(award :name (name "北京" "十大" "杰出" "青年") :ord (ordinal-entity :value 4 :unit (届)))`.
  - A descriptive title that is not a fixed name stays words: 2009 中国 音乐 年度 人物 → `(人物 :mod (年度) :topic (音乐) :place (country "中国") :temporal (date-entity :year 2009))`; “ 德艺双馨 的 名师 名家 ” → `(and (名师 :mod X) (名家 :mod X))`. 法国 电视台 → `(电视台 :place (country "法国"))`, not a company name.
  - **A place inside a place, each written as its own name (X省 Y 地区 的 Z), nests with `:part-of`**: `(city "列治文" :part-of (local-region "大" "温哥华" "地区" :part-of (province "卑诗省")))`; `(district "大甲区" :part-of (city "台中市"))`. 曼彻斯特 南部 → `(南部 :part-of (city "曼彻斯特"))`, never `南部 :op1`.
    - An earlier gold wrote 花莲 县 秀林 乡 as one name of type county; both are accepted.
    - The biography gold wrote 山东 日照 as `(city "日照" :place (province "山东"))`.
  - 全 台 → `(region :name (name "全" "台"))`.
  - A title used as 以 《 X 》 为题 was analysed as words in the gold: `(题 :ARG0-of (为-01 :ARG1 …))`.
  - A name followed by its generic head noun: the head noun is an op (Mac 电脑, M2 处理器, 哈伯 望远镜 → `(product :name (name "哈伯" "望远镜"))`, 百老汇 剧院 → `(theater :name (name "百老汇" "剧院"))`, 千禧 球场 → `(sports-facility "千禧" "球场")`, 西北 救护车 服务 → `(organization "西北" "救护车" "服务")`, 日暮 岛 → `(island "日暮" "岛")`). 一辆 2013年 型 Lexus GS 汽车 → `(vehicle :name (name "Lexus" "GS" "汽车") :mod (型 :temporal (date-entity :year 2013)) :quant 1 :unit (辆))`.
  - A game platform: 任天堂 DS 游戏 → `(游戏 :medium (product "任天堂" "DS"))`; NDS 游戏 → `(游戏 :medium (product "NDS"))`. A game's genre words are `:topic`: 冒险 解谜 游戏 → `(游戏 :topic (冒险) :topic (解谜))`; 足球 游戏 → `(游戏 :topic (足球))`.
  - A storm with its category noun: 风暴 海葵 → `(natural-disaster :name (name "海葵") :ARG1-of (identity-91 :ARG2 (风暴)))`.
  - A quoted term for a command, stage, mode or phenomenon is not a name: 「 对话 」 指令 → `(指令 :purpose (对话-01))`; 「 解决 」 阶段 → `(阶段 :temporal-of (解决-01))`. A quoted ordinary phrase is annotated as plain words.
  - An abbreviation in brackets after an organization:
    - Latin letters that are a name (CRTC) → `:ARG1-of (identity-91 :ARG2 (organization :name (name "CRTC")))`. Never put the brackets or the abbreviation into the main name.
    - Otherwise (OCHA) → `:ARG1-of (identity-91 :ARG2 (ocha))`.
    - With 简称, use 简称-01.
- **Entity types:**
  - **Languages are named entities: 普通话, 粤语, 国语, 中文, 韩语, 越南语 → `(language :name (name "普通话"))`.**
    - 以 普通话 广播 → `(广播-01 :medium (language …))`.
    - 中文 电视台 / 韩语 节目 → `(电视台 :medium (language "中文"))`. 中文 媒体 / 网络 媒体 / 电视 节目 → `:medium (中文/网络/电视)`.
  - TV stations and companies (城市 电视, 新 时代 集团, BBC One, IGN, BBC) → company. TV channels and programs (城市 2 高清 台, 《 在 加 学 英语 》) → `broadcast-program`. A single news show, a TV series or episode, a reality show or a concert tour was written `show`. A named performance or exhibition (展演) → `show`.
  - A genre description of a show: 英国 科幻 电视剧 《 异世 奇人 》 → `(show "异世" "奇人" :ARG1-of (identity-91 :ARG2 (电视剧 :topic (科幻) :place (country "英国"))))`.
  - Fictional peoples (戴 立克) → `ethnic-group` with name "戴" "立克". 戴 立克 人 → `(人 :mod (ethnic-group …))`. The time machine TARDIS → `ship`. A fictional island → `island`; a fictional "place" named in quotes (「 另 一个 夕闇岛 」) → `island` (the gold once wrote `event`).
  - **News media are `newspaper`: papers, and also news websites and news TV as sources (新华网, 凤凰网, 环球网, 新浪网, 新唐人 电视, 中央 电视台 网站 → one name `"中央" "电视台" "网站"`). Never company.** A described paper (娱乐 报纸 《 影音 俱乐部 》) → `(newspaper "影音" "俱乐部" :ARG1-of (identity-91 :ARG2 (报纸 :mod (娱乐))))`.
  - Teams in a competition (梦之队, 保持真我队) → `organization`, never social-group. A member: `(队员 :part-of (organization "保持真我队"))`; 梦之队 的 设计师 → `(设计师 :part (organization "梦之队"))`. Football clubs and 欧洲 足球 协会 → `sports-organization`; a cup final (欧霸杯 决赛) → `game`. Bands (酷玩 乐团) → social-group.
  - **世界 中央 厨房, 联合国 and its agencies (联合国 国际法院, UNRWA, OCHA) → `international-organization`.**
  - Other NGOs (红 新月 会, 啤令猫) and associations, societies and federations (中国 音乐家 协会, 全国 文联, 学会) → `organization`; academies and learned societies (俄罗斯 科学院) → `academic-organization`.
  - Schools: 大学/学院 (北京 大学, 中央 音乐 学院) → `university` (school also occurred). A 美术馆 → `museum`.
  - **加沙 and 加沙 地带 → `local-region`**, never `location`. 温哥华 地区, 大 温哥华 地区, 大 曼彻斯特 → local-region. 加东/加西 → country-region.
  - Cities and regions:
    - 香港, 深圳, 广州, 宁波, 拉法, 温哥华, 成都, 日照, 高密, 纽约, 纽约市, 巴格达, 卡迪夫, 曼彻斯特 → `city`.
    - A named quarter or shanty town in a city (胡佛 村, 华里区) → `city-district`, never human-settlement.
    - 台湾 and 中国 大陆 → `country-region`. 前 苏联 → `(country-region :name (name "前" "苏联"))`.
    - Provinces: 广东, 卑诗省, 湖南省, 山东 → `province`. 夏威夷, 佛罗里达 州 → `state`.
    - 欧洲, 亚洲 → `continent` (also as a modifier: 欧洲 场次 → `:place (continent "欧洲")`). 中东 → `world-region`. 地球, 火星, 月球 → `planet` (地球 人 → `(人 :mod (planet "地球"))`).
    - Parks (中央公园, 布特 公园) → `park`; 帝国大厦 → `building`; 自由 神像 → `work-of-art`.
  - **A nationality: X 籍 → `(nationality :name X)`.** 美加 籍 → `(and (nationality "美国") (nationality "加拿大"))`. The news gold wrote 英国 籍 中东 裔 移民 → `(移民 :mod (裔 :mod (world-region "中东")))` with `:mod (籍 :mod (country "英国"))`. 双重 国籍 of 美国 和 加拿大 → nationality nodes. As a modifier of a noun, a country is `:place` or `:mod (country …)`; 中国 故事 → `(故事 :topic (country "中国"))`; 利比亚 穆斯林 家庭 → `(家庭 :mod (穆斯林) :mod (country "利比亚"))`. 犹太人 → `(人 :mod (ethnic-group "犹太"))`.
  - **Armed forces:**
    - 哈马斯, 以色列 国防军, 英国 皇家 海军 陆战队 and 临时派 爱尔兰 共和军 → `armed-organization`. 以色列 国防军 → `(armed-organization :name (name "国防军") :possessor-of (country "以色列"))`.
    - **解放军, 解放军 军乐团, 中国 人民 解放军 军乐团, 美国 空军 (one name "美国" "空军"), 美军 → `armed-organization`** (never social-group or military). A department of it: 解放军 总 政治部 → `(政治部 :mod (总) :part (armed-organization "解放军"))`.
    - 以军 → `(军队 :possessor-of (country :name (name "以色列")))`, never a bare 以军 node or a name "以军".
    - Myanmar armies (缅军, 缅甸 国防军, 人民 防卫军) → `military`.
    - 纳粹 → `political-party`.
  - **A named war or operation → `war`** (以色列 — 哈马斯 战争, 1027 行动). The operation launched by one side (阿克萨 洪水 行动) was `event`, and so was a named attack (伦敦 七七 爆炸案 → `(event "伦敦" "七七" "爆炸案")`). 2000 年 总统大选 → `(event :name (name "2000" "年" "总统大选"))`.
  - Government bodies:
    - 国会, 政府, 港府, 政务司, 医管局, 铸币局, CRTC, 礼部, NASA, 国务院, 白厅, 全国 人大 常委会 and 白宫 (building) are government bodies. 全国 政协 → political-organization or government-organization (both occurred).
    - 中国 政府 → `(government-organization :name (name "政府") :mod (country "中国"))`.
    - 美国 白宫 → `(building :name (name "白宫") :place (country "美国"))`.
    - A plain 当局/政府/教育部 without a fuller name stays a word node.
  - City offices: 广州 市 教育局 → `(教育局 :place (city "广州" "市"))`.
  - Religion and publications: 梵蒂冈 → country. 天主教 → religious-organization; a named mosque (迪玆伯里 清真寺) → religious-organization. 天文台 → organization. 维基 新闻, 厦门 晚报, 解放军报 and 中国 艺术 报 → newspaper; 音乐 周报, 美丽佳人, 周刊 少年 Sunday and DVD Talk → magazine. Twitter/推特 → `cultural-artifact`.
    - An issue of a magazine: 2013 年 5 月 号 美丽佳人 美国版 的 封面 → `(封面 :part (magazine :name (name "美丽佳人" "美国版") :time (date-entity :year 2013 :month 5)))`.
  - Companies (苹果, Meta, 英特尔, 微软, Google, 惠普公司, 欧莱雅, 美国 媒体 公司, NAMCO BANDAI Games Inc .) → company. Devices and game consoles → product. Diseases (艾滋) → `disease`.
  - Video game → `game`; film or statue → `work-of-art`; ship or TARDIS → `ship`.
  - Universities → `university`; stadiums → `sports-facility`; roads → `road`; shopping centres → `building`; 台铁 北回线 → `railway-line`; railway stations → `station`; a named earthquake → `earthquake`; festivals and camps (军乐 节, 管乐 夏令营) → `festival`; DSE → `event`; a law (国歌法) → `law`.
  - **Geographic coordinates** → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)` as `:place` of the event.
- **Persons, roles and pronouns:**
  - **An office, post or membership: the role noun with `:ARG3-of (have-org-role-92 :ARG2 organization)`; with a named holder, `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`.**
    - Never link a post to its organization with `:part-of`, `:place` or `:mod`, and never use identity-91 for an office. The runs did this in every sentence of the biography, again in the tabloid (美国 前 总统 柯林顿), and in the news (女王 伊丽莎白 二世 → have-org-role-91 :ARG3 (女王), not identity-91).
    - The biography, reality-show, tabloid, TV-episode and news gold wrote the concept as `have-org-role-91`, with the same ARG2 (organization) and ARG3 (title). Earlier gold wrote -92. Either name is accepted; the structure is what counts.
    - A critic of a publication: 《 IGN 》 的 X → `(X :ARG1-of (have-org-role-91 :ARG2 (company "IGN")))`.
    - Heads of state and officials: 美国 前 总统 柯林顿 → `(individual-person "柯林顿" :ARG1-of (have-org-role-91 :ARG2 (country "美国") :ARG3 (总统 :mod (前))))`; the same for 伊拉克 前 总统 萨达姆, 美国 总统 布什, 首相 特雷莎 · 梅 and 内政 大臣 X.
    - Without a stated organization: 教宗 X → `:ARG1-of (have-org-role-91 :ARG3 (教宗))`; 已故 → `:ARG0-of (故-01)`. 创始人 X → `:ARG1-of (have-org-role-91 :ARG3 (人 :ARG0-of (创始-00)))`.
    - A fictional "power holder" in a story (掌权者 X, 矿工 领袖 X, 刑事 X) was written through identity-91: `(X :ARG1-of (identity-91 :ARG2 (者 :ARG0-of (掌权-01 :place island))))`.
    - 第一夫人 X → `:ARG1-of (have-rel-role-91 :ARG3 (第一夫人 :mod (前) :place (country "美国")))`.
    - 该刊 编辑 → `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`; 其 编辑 → `(编辑 :possessor <paper variable>)`. 情报 机构 的 官员 → `(官员 :ARG1-of (have-org-role-91 :ARG2 (机构 :mod (情报))))`.
    - A list of posts in one organization shares one node: 任 解放军 军乐团 演奏员 、 指挥 、 副 团长 → `(and (演奏员 :ARG3-of (h / have-org-role-92 :ARG2 (armed-organization …))) (指挥 :ARG3-of h) (团长 :mod (副) :ARG3-of h))`.
    - 第十一届 、 十二届 全国 政协 委员 → `(委员 :ARG3-of (have-org-role-92 :ARG2 (political-organization "全国" "政协" :ord (and (ordinal-entity :value 11 :unit (届)) (ordinal-entity :value 12 :unit (届))))))`.
    - Without a named holder: 联合国 国际法院 法官 → `(法官 :ARG3-of (have-org-role-92 :ARG2 (international-organization "联合国" "国际法院")))`. 联合国 观察员 and 美丽佳人 高级 时尚 编辑 are annotated the same way.
    - With a named holder: 天主教 教宗 方济各 → `(individual-person "方济各" :ARG1-of (have-org-role-92 :ARG2 (religious-organization "天主教") :ARG3 (教宗)))`.
    - A member: 哈马斯 武装 成员 → `(成员 :mod (武装-01) :ARG1-of (have-org-role-92 :ARG2 (哈马斯)))`. "X 是 Y 的 成员" → `(have-role-91 :ARG1 X :ARG2 (成员 :part-of Y))`.
    - 军旅 指挥家 → `(指挥家 :ARG3-of (have-org-role-92 :ARG2 (军旅)))`.
    - Holding, taking up or keeping a post (任, 担任, 现任, 出任, 连任) → `:aspect state`.
  - A professional description of a named person (著名 厨师 和 餐馆 老板 X) → `:ARG1-of (have-role-91 :ARG3 (and (厨师) (老板 :possessor (餐馆)) :mod (著名)))`.
  - Other descriptions go through identity-91:
    - 真凶 X → `(X :ARG1-of (identity-91 :ARG2 (真凶)))` or `(真凶 :ARG1-of (identity-91 :ARG2 X))`; 人道主义 组织 世界 中央 厨房 → identity-91 to `(组织 :mod (人道主义))`; 超级 名模 海蒂·克隆 → identity-91 to `(名模 :mod (超级))`; 一位 美国 天文 学家 X → identity-91; 导演 X, 富商 X, 神秘 女子 X, 美国 歌手 X, 当地 球会 X, 另 一 决赛 队伍 X → identity-91.
    - "找出/发现 真凶 为 X" → `(找出-01 :ARG1 (identity-91 :ARG1 (真凶) :ARG2 X))` was accepted; the gold also wrote `(找出-01 :ARG1 (者 … :ARG1-of (identity-91 :ARG2 X)))`.
    - A short noun before a name (寡妇 X) may also be `:mod (寡妇)`.
    - A biography's opening appositions (于海 ， 山东 日照 人 ， … 指挥家 ， …) → an `and` of identity-91.
  - Kinship and personal relations → `have-rel-role-92`: `(X :ARG1-of (have-rel-role-92 :ARG2 (Y) :ARG3 (父)))`. Also 同学, 导师, 秘书: X 的 秘书 Y → `(Y :ARG1-of (have-rel-role-91 :ARG2 X :ARG3 (秘书)))`. "A 是 B 的 姊姊/母亲 C" with 即 → `(C :ARG1-of (have-rel-role-91 :ARG2 B :ARG3 (姊姊)))` (identity-91 to 母亲 also occurred). 袭击者 的 父亲 → `(父亲 :ARG3-of (have-rel-role-91 :ARG2 (者 :ARG0-of (袭击-01))))`. A plain 他 的 弟兄 → `(弟兄 :possessor X)`. 母公司 X → `(X :ARG1-of (identity-91 :ARG2 (公司 :mod (母))))`.
  - Pronouns:
    - **他/她 for a human (in the biography, every 他 = 于海) → `(individual-person :refer-person 3rd :refer-number singular)`; the news gold wrote `(person :refer-person 3rd :refer-number singular)`.** 他们 → plural. 我们 → `(person :refer-person 1st :refer-number plural)`. Non-human 它/之/此/其/为此/这/因此 → `thing` (or `(此)`/`(这)` as a word node). 其 销量 → `(销量 :mod (thing :refer-person 3rd :refer-number singular))`.
    - 他们 4 人 → `(人 :quant 4 :ARG1-of (identity-91 :ARG2 (person :refer-person 3rd :refer-number plural)))`.
    - **A pronoun whose referent is named in the same sentence is that referent's variable. Both runs broke this again.**
      - 主持人 为 海蒂·克隆 ， 她 会 … 担任 评审 → 担任-01 `:ARG0` is the 海蒂·克隆 variable, with no new person node.
      - 警方 认定 袭击者 是 … 阿比迪 ， 他 已 引起 情报 部门 注意 → `(individual-person "…阿比迪" :ARG0-of (引起-01 :ARG1 (注意-01 :ARG0 (部门 …))))`, inside the same graph.
      - 安珀 · 路德 表示 她 … 愤怒 → 愤怒-01 `:ARG0` is the 路德 variable.
      - 格拉斯 称 … 他 感觉 到 … → 感觉-01 `:ARG0` is the 格拉斯 variable.
      - 推举 他 为 首领 → `:ARG1` is the variable of the person just named.
      - 遇上 了 七濑美雪 ， 并 决定 协助 她 → 协助-02 `:ARG1` is the 七濑美雪 variable.
      - 日冲 龙平 等人 是 … 生还者 ， 他们 以 … 报复 → 报复-01 `:ARG0` is the 人 variable.
      - 保持真我队 … ， 结果 他们 选择 了 Michelle → `:ARG0` is the team's variable.
      - In 根据 以军 的 说法 ， 他们 得到 情报, 他们 = 以军. In 工作 人员 报称 … 他们 曾 警告 过 …, 他们 = the 人员 variable.
      - 世界 新闻 周报 宣称 他们 的 报导 … ， 他们 的 标语 → the newspaper's variable; 其 内容 , 该 周报 … → the 周报 variable, not `thing`.
      - 凭借 他 的 努力 and 其 优胜 设计 → the possessor or agent is the subject's variable.
    - 该 组织/该 团体 stays `(组织 :mod (该))`. 该台 may be one node (该台). 该刊/该文/该报 → `(刊/文/报 :mod (该))`.
  - A subject that is left out → `(implicit-argument)`. Keep it implicit; do not copy in the name from another sentence. In a definition of a game mode ("X 即 控制 柯南 …"), write no implicit agent at all.
  - Numbers of people: 两人/二人 → `(人 :quant 2)`; 众人 → `(人 :quant (众))` or one node `众人`.
  - **X 等 人 → `(人 :example (and X (等)))`** (TV-episode gold). An earlier gold and the video-game gold used `(人 :ARG2-of (include-91 :ARG1 (and X (等))))`; both are accepted.
  - **"X 中 N 人 为/来自 …" (a breakdown of a group)** → `(include-91 :ARG1 (and (person :quant 1 :ARG0-of (来自-01 …)) …) :ARG2 (遇难者))`.
    - A subgroup (其中 两名 …) → `:ARG2-of (include-91 :ARG1 subgroup)`. A plain 其中 before a noun (其中 许多 内容, 其中 一幕) → `:mod (其中)`; never `:part-of (其中)` and never `:unit (其中)`.
    - 其中 27 人 为 儿童 → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童)))))`. 伤者 中 有 12 人 是 儿童 → `(identity-91 :ARG1 (人 :quant 12 :ARG1-of (include-91 :ARG2 (者 :ARG0-of (伤-01)))) :ARG2 (儿童 …))`.
    - 粤语 、 国语 和 旁遮普语 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and … (等))))`.
    - "X 之一" (被 评为 十大 假 新闻 之一, 决赛 球队 之一 的 切尔西) → `(thing/切尔西 :ARG1-of (include-91 :ARG2 X))`.
    - A list after a colon naming members (时尚之都 ： 伦敦 、 巴黎 …) → `(时尚之都 :ARG1-of (include-91 :ARG2 (and …)))`; X 当中 的 3 款 → include-91.
    - **其中 包括 A 、 B after a noun → `(noun :ARG0-of (包括-01 :ARG1 (and A B)))`, inside the same clause, not a second `and` op** (附设 不少 小游戏 ， 其中 包括 … → `(附设-01 :ARG1 (游戏 :mod (小) :ARG0-of (包括-01 :ARG1 (and …))))`; the gold also wrote `(事件 :ARG2-of (include-91 :ARG1 A :ARG2 B …))`). A clause "…， 包括 A 、 B" after a main clause with its own subject → `(and main (包括-01 :ARG0 group :ARG1 (and A B)))`.
  - 有 + noun meaning "some" → `:quant (有)` on the noun.
  - **Agent nouns:**
    - Keep a single token whole: 工作者, 幸存者, 遇难者, 援助者, 狙击手, 操作员, 观察员, 上班族, 雇员, 演奏员, 指挥家, 别人, 优胜者, 影评人, 作者, 制作人, 岛民, 居民, 真凶 (never `者 :ARG0-of 优胜-01`, 胜-01 or 写-01; never 民 :place 岛).
    - Split only these two-token phrases and compounds:
      - 工作 人员 → `(人员 :ARG0-of (工作-01))`;
      - 存活 下来 的 人员 → `(人员 :ARG0-of (存活-01))`;
      - 负责人 → `(人 :ARG0-of (负责-01))`;
      - 死者 → `(者 :ARG0-of (死-01))`; 好事者 → `(者 :ARG0-of (好事-00))`; 读者 → `(者 :ARG0-of (读-01))`; 袭击者 → `(者 :ARG0-of (袭击-01))`; 受害者 → `(者 :ARG1-of (受害-01))`; 礼拜者 → `(者 :ARG0-of (礼拜-00))`; 掌权者, 抄袭者, 生还者 the same way.
    - 人道 工作者 → `(工作者 :mod (人道))`.
    - 无人机 操作员 → `(操作员 :mod (无人机))`.
- **Compounds of modifier + head:**
  - Split usual ones: 关键词 → `(词 :mod (关键))`; 小游戏 → `(游戏 :mod (小))`; 炸弹 袭击 → `(袭击-01 :instrument (炸弹))`; 恐怖袭击 → `(袭击-01 :mod (恐怖))`; 基因工程 → `(工程 :mod (基因))`.
  - Do not split: 生命条, 名侦探, 本季, 本集, 每队, 时装周, 妻儿, 新币, 铸造量, 坏事, 男女, 首款, 返校生, 性行为, 国家级, 重灾区, 邻国, 山泥, 桌椅, 上班族, 副司长, 站内, 境内, 每小时, 黑雨, 营养不良 (→ 营养不良-01), 大饥荒, 原居国, 水电, 每一辆, 各地, 节孝祠, 定义户, 贞节牌坊, 宣传队, 视唱练耳, 德艺双馨, 会上, 各季, 时尚之都, 创业金, 生死战, 剧中, 人性化, 失败品, 黑帮, 常客, 关键字, 打从心底, 概念图, 俯视图, 障碍物.
  - **发行量 (circulation) → `(量 :quant-of (发行-01 :ARG1 paper) :ARG1-of (have-quant-91 :ARG2 1200000 :unit (份)))`** with 达到-01/跌-01 as the verb. 销量 stays one node: 此 游戏 的 销量 → `(销量 :mod (游戏 :mod (此)))`.
  - Recorded split: 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)))))`.
  - 每队 设计师 → `(设计师 :part (每队))`. 两队 设计师/球员 → `(设计师 :part (队 :quant 2))`.
  - Material: 银质 硬币 → `(硬币 :material (银质))`; 五金 素材 → `(素材 :material (五金))`; 皮制 手套 → `(手套 :material (皮制))`; 金属 容器 → `:material (金属)`.
  - Purpose of equipment: 保护 装备 → `(装备 :purpose (保护-01))`.
  - A subject-matter modifier was often `:topic`: 庆典 活动 → `(活动 :topic (庆典))`, 管乐 大赛 → `:topic (管乐)`, 乐评 界 → `(界 :topic (乐评))`, 毕业 晚会 礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`, 秋装 系列, 香水 发布会, 缝纫 助手, 时尚 编辑, 八卦 小报, 外交 政策, 经费 的 问题, 政治 专栏, 安全 因素, 柯南 结局 → `(结局 :topic (individual-person "柯南"))` (in a later 在 柯南 结局 中 the person is the same variable as the subject when the subject is 柯南).
  - Means modifiers: 俯视图 调查, 笔记 调查 → `(调查 :instrument (俯视图/笔记))`.
  - Coordinated attributes of one noun (正规 和 紧张 的 阶段; 入侵 和 杀戮 的 惯性) → two `:mod` on the noun, with no `and` node. 男 、 女 侍应 服 → two nodes `(侍应服 :mod (男))`, `(侍应服 :mod (女))`. A modifier shared by two coordinated nouns (免费 交通 和 住宿; 当地 居民 和 企业; 许多 父母 和 孩子; 一定 的 信息 或 意见 → `(and (信息) (意见) :mod (一定))`) → one modifier node, re-used on both nouns or put on the `and`.
  - Parts of a newspaper or a show (纸本, 网络版, 版面, 头版, 内容, 剧本, 初稿): `(纸本 :part-of paper)`, `(剧本 :part-of (show …))`. 此 游戏 每个 章节 → `(章节 :mod (每个) :part (游戏 :mod (此)))`; 其 故事 主线 → `(主线 :part (故事 :part game))`.
- **Stative adjectives that have an entry are events with their subject as `:ARG0`:**
  - Words, as predicates: 奇怪-01, 真实-01, 不同-01, 特殊-01, 严重-01, 有限-01, 大-01, 低-01, 突然-01, 精良-01, 强大-01, 必要-01, 安全-01, 朴实-01, 大方-01, 适度-01, 严谨-01, 荒唐-01, 荒谬-01, 可笑-01, 著名-01, 众多-01, 不足-01, 可疑-01, 顺利-01 (若 顺利 夺冠 → `(顺利-01 :ARG0 (夺冠-01 …))`). 路线 安全 → `(安全-01 :ARG0 (路线))`.
  - Use `have-mod-91` only for words the lookup does not find:
    - 版本 不 统一 → `(have-mod-91 :ARG0 (版本) :ARG1 (统一) :polarity -)`;
    - 两队 人数 不均 → `(have-mod-91 :ARG0 (人数 :part (队 :quant 2)) :ARG2 (不均))`;
    - 内容 荒诞不经 → `(have-mod-91 :ARG1 (内容) :ARG2 (荒诞不经))`;
    - 神情 憔悴 ， 眼睛 浮肿 → `(have-mod-91 :ARG1 (神情 :possessor X) :ARG2 (憔悴))`, and the same for 浮肿;
    - 态度 偏软 → `(have-mod-91 :ARG0 (态度) :ARG1 (软 :mod (偏)))`.
  - **Attributive adjectives before a noun are plain `:mod (word)`**: 富有 的 人家, 显赫 地位, 有名 的 牌坊, 统一 标准, 剩下 的 时间, 奇怪 的 新闻, 狰狞 的 脸庞, 特别 的 接收器, 强劲 的 火力, 可怕 事件, 邪恶 的 行为, **不同 (的) X → `(X :mod (不同))`** (不同 角色, 不同 地点, 不同 位置, 不同 证物; the runs wrote 不同-01 every time). Exceptions in the gold: 奇怪 事件, 真实 身份, 可疑 事物, 特殊 调查 → `:ARG0-of (奇怪-01 / 真实-01 / 可疑-01 / 特殊-01)`.
  - **Degree words → the attribute `:degree intensifier`** (很, 非常, 十分, 极其, 极为, 相当, 深 (深感), 多达, 最 深切): 极其 不利 → `(不利-01 … :degree intensifier)`; 相当 震惊 → `(震惊-01 :degree intensifier)`. `:degree (word)` or `:mod (word)` also occurred (非常 看重 → `(看重-01 :degree (非常))`). Downtoners (稍, 有点) → `:degree downtoner`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`.
    - Exception: 最后 一 X is an ordinal (see Times).
    - 最富 创意 → `(have-degree-91 :ARG2 (富-01 :ARG1 (创意)) :ARG3 (最))`.
    - 其中 最 著名 的 → `(著名-01 :ARG0 X :ARG2-of (have-degree-91 :ARG3 (最)) :mod (其中))`.
    - 最 深切 的 同情 → `(同情-01 :manner (深切 :degree intensifier))`.
  - 创下 新高 → have-degree-91 on the quantity, with no 创下 node.
  - Emphatic 更 on a verb (更 被 直接 命中) → `:mode expressive` on the verb.
- **Reported speech:**
  - The content of 称/表示/指出/认为/宣布/说/写道/报导/坚持/宣称/指/声称/表明/直言/告诉 is ARG1 of the reporting verb. In a story, 声称 and 表明 take `:aspect state`.
  - 声称 自己 是 X 的 人 → `(individual-person :ARG0-of (声称-01 :ARG1 X))`; write no identity-91 inside the claim.
  - **X 引用 报导 ， content → `(引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 content))`.** Keep the 引用-01 root, even when 形容 follows (形容 is then on 报导-01). The gold also wrote `(and (引用-01 :ARG0 X) (报导-01 :ARG0 X :ARG1 content))`.
  - X 报道 称 ： content → `(称-02 :ARG0 (报道-01 :ARG0 X) :ARG1 content)`.
  - 情报 称 X → `(情报 :ARG1-of (identity-91 :ARG2 X))`. 声称 X 的 情报 → `(情报 :ARG1-of (identity-91 :ARG2 (声称-01 :ARG2 X)))`.
  - 根据/据 X 的 说法/报告/报道:
    - With a reporting verb (据 观察员 报告 , Y): the reporting verb is the root, `(报告-01 :ARG0 X :ARG1 Y)`.
    - 据 X 所言 → `(言-02 :ARG0 X :ARG1 Y)`. 据 照片 显示 → `(显示-01 :ARG0 (照片) :ARG1 Y)` as the root.
    - With no verb: `:source X` or `:ARG1-of (have-source-91 :ARG2 X)` on the top node.
  - 据传 / 传 → `:mod (据传)` on the event, or `(传-01 :ARG1 event)` when 传 stands alone; never 据传-01 as a root.
  - "X 是 指 Y" → `(identity-91 :ARG1 X :ARG2 Y)`, with no 指 node; 指 的 是 Y after a clause → `(clause :ARG1-of (identity-91 :ARG2 Y))`. 指 meaning "claims" → 指-02.
  - A news item described by its content (看到 … 的 新闻) → `(新闻 :ARG1-of (identity-91 :ARG2 content))`. A headline as 标题 为 X → `(identity-91 :ARG1 (标题 …) :ARG2 X)`.
  - **是否 X → `(truth-value :polarity-of X)`**, never `:polarity umr-unknown`. 是否 X ， 还是 Y → `(umr-choice :op1 X :op2 Y)`. 如何/为何 → `umr-unknown` (为何 把 X 变成 Y → `(umr-unknown :reason-of (变成-01 …))` or `:reason (umr-unknown)`). 他 是 谁 → `(umr-unknown :ARG1-of (identity-91 :ARG2 他))`. 说 什么 → `(说-01 :ARG1 (umr-unknown))`.
  - 报称 → `(报-01 :ARG1 (称-02 …))`. Keep the 称-02 node; run 1 dropped it.
- **Discourse connectives:**
  - **因为/由于 X ，所以/于是 Y and X 致使/导致/造成 Y → `(have-cause-91 or have-reason-91 :ARG1 Y :ARG2 X)`.** 故/故此/于是 between two clauses → the same. 深信 X ， 于是 Y → `(have-reason-91 :ARG1 Y :ARG2 深信-01)`. 使得/令 Y after a clause → `(X :cause-of Y)` or have-reason-91. A clause "…发生爆炸 ， 致使 N 人 死亡" → `(爆炸-01 :cause-of (and (死亡-01 …) (伤-01 …)))`.
    - Write no 致使 node and no 于是 node.
    - Keep 导致-01/造成-01 only inside a relative clause (因为 … 而 导致 的 意外; 该 事件 造成 的 伤亡 → `(伤亡-01 :ARG1-of (造成-01 :ARG0 事件))`), or when 导致 is the verb after 由于 X (由于 X ， 有时 会 导致 Y → `(have-reason-91 :ARG1 (导致-01 :ARG1 Y) :ARG2 X)`).
    - In 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选, the gold wrote `(have-reason-91 :ARG1 (入选-01 :polarity -) :ARG2 (exist-91 … :reason (咳嗽-01)))`, with no 导致 node.
  - A bare 因此/因而 or 有见于 X → `(have-reason-91 :ARG1 result :ARG2 cause)`, with no 有见于 node. "X ，所以 必须 Y" inside reported content → have-reason-91 too. A sentence-initial 他们 因此 Y (the cause is in the previous sentence) → `(Y :reason (thing :refer-person 3rd :refer-number singular))`.
  - **原来 ， X (explaining what came before) → `(have-reason-91 :ARG1 (implicit-predicate) :ARG2 X)`.**
  - 考虑 到 X → `:reason (考虑-01 :ARG1 X)` on the main event.
  - 鉴于 X (的 关系) → `:reason X` on the clause it explains, or `:ARG1-of (have-reason-91 :ARG2 X)` on it. Do not make it the root over the whole sentence. A sentence-initial 但 in front of 鉴于 was dropped.
  - **因/因为/由于/基于/因应 X with no 所以 → `(Y :reason X)` or `(Y :cause X)`; not a have-reason-91 root.** 由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 … → `(称为-01 … :reason (内容 :possessor <周报> :mod (荒诞不经)))`. 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`. But "Y ， 因为 X" after the main clause, as in a long sentence of linked clauses, was a have-reason-91 in the news gold.
  - **but-91: the clause after 但/然而/不过/可是/但是 is `:ARG2`.**
    - **A sentence-initial 但/然而/可是 that is kept → `(but-91 :ARG2 clause)`, with no ARG1.** Both runs wrote `but-91 :ARG1` for 但 寺 的 礼拜者 否认 … and for 可是 ， … 矿工 便 包围 了 公馆. (The video-game gold also wrote `:ARG1` several times; ARG2 is the rule.)
    - "A ， B ， 但 (同时) C" → `(and :op1 A :op2 B :op3 (but-91 :ARG2 C))`. The runs wrapped A and B as ARG1; the gold did not.
    - 虽然/尽管 X ，但/仍 Y → `but-91` too (尽管 当局 认为 … ， 柯林顿 仍 要求 … → `(but-91 :ARG1 要求 :ARG2 认为)`).
    - With 即使 X，还是 Y inside reported content → `(but-91 :ARG1 X :ARG2 Y)`.
    - A sentence-initial 不过/然而 that only links to the previous sentence, with no contrast inside the sentence, was usually dropped: 不过 至 2007 年 … → just the clause.
  - 然而 at the start of a sentence that has 因此 inside it: the gold kept only `have-reason-91` as the root.
  - Contrasting clauses:
    - 而 … 则 between two parallel clauses (遗体 运回 …，而 雇员 则 葬 在 …) → `contrast-91`. The gold also wrote `and-contrast` (而 湖南省 则 至少 有 1 座). Use the same for two contrasting clauses joined by nothing. 另一边 厢 ， X → `(contrast-91 :ARG2 X)`.
    - **Drop 则 itself:** write no `:mod (则)`.
    - A plain clause-linking 而 (而 优胜者 会 获得 …, 而 节目组 并 …, 而 部分 人 认为 …, 而 凉子 的 真实 身份 是 …) → `and`. 却 → `:mod (却)` (often dropped; never with but-91 already present for 但 … 却).
  - 尽管 X after the main clause, with no 但 → `:concession X`. 即使 elsewhere → `:concession`.
  - 不是 X 而是 Y → `and-but`. 不但 没有 X ， 反 Y / 非但 未能 X ， 反而 Y → `(Y :substitute (X :polarity -))` or separate ops of `and`.
  - 若/如果 X，Y and 只有 X 才 Y → `(have-condition-91 :ARG1 Y :ARG2 X)`. 必须 X 才能 Y → `(Y :condition X)`. 当 X 后 / 当 X 时 (a rule of a game) → `:temporal`, not a condition.
  - 随着 X → `:temporal (随着 :op1 X)`. 恰逢 X → `:temporal (恰逢 :op1 X)`.
  - Purpose and benefit:
    - 为/为了/以便/以 X (purpose) → `:purpose X`. A sentence-initial 为了 X ， Y was written `have-purpose-91` or `have-reason-91 (:ARG1 Y :ARG2 X)` in the tabloid gold; a plain 为了 X ， (故) Y in a story → `(Y :purpose X)`. 为此 → `:purpose (此)`, `:purpose (thing)` or `:reason (thing)`.
    - 为 X 建/撰写/设计 (for someone) → `:affectee X`. 向 X 表达 同情 → `:affectee X`; 向 X 提供 → ARG2 of 提供.
    - 通过 立法 (by means of) → `:medium (立法-01)`. 通过 谈判 → `:manner (谈判-01)`. 透过 Twitter/声明/证词 → `:medium`. 透过 X ， 并 Y → `(Y :purpose-of X)` was the gold.
  - **除了 X 外 , (还) Y → `:subtraction X` on the node it is excepted from (TV-episode gold), or `(subtract-91 :ARG1 Y :ARG2 X)` as the root.** X 和 其他 Y (阿贝迪 的 名字 和 其他 … 信息) → `(Y :subtraction X)` in the news gold. In the video-game gold, "除了 能 让 玩家 A 外 ， 还 可以 让 玩家 B" was simply `(让-02 :ARG1 (and B A))`. 除此以外 ， Y → `(Y :ARG1-of (subtract-91 :ARG2 (thing :refer-person 3rd :refer-number singular)))`.
  - **Sentence-initial 如/例如/比如:**
    - The tabloid gold wrote `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)` as the root.
    - The TV-episode gold wrote `(implicit-argument :example clause)`.
    - Both are accepted; never drop it.
  - Sentence-initial 此外/另外/然后 → `(and :op1 (implicit-predicate) :op2 clause)`. The biography and news gold often dropped 此外/另外 entirely, or treated the clause after a mid-sentence 此外 as the next op of the sentence's `and`; both are accepted.
  - **首先/然后/还有 是 X 问题 ， clause (listing problems) → `(exist-91 :ARG1 (问题 :topic (X) :ARG1-of (identity-91 :ARG2 clause)))`**, not an identity-91 with an implicit subject.
  - **`consecutive` vs `and`:**
    - Use `consecutive` when the text marks a sequence (然后/随后/之后/结果/后来/于是/甚至 … 后来/随即 … ， 幸好 …). With 结果: `(consecutive :op1 A :op2 (B :mod (结果)))`.
    - **In a story's plot summary the gold also used `consecutive` for successive actions of the narrative (掳走 … ， 并 合成; 改造 … ， 并 推举; 回到 X ， 告诉 …; 派出 …， … 幸免于难; 不敌 … ， 全军覆没 ， … 决定; 遇上 X ， 并 决定 …; a list of past events 找到 … ， 杀掉 … ， 抢 … ， 并 更改 …), but `and` for simultaneous or loosely joined clauses (来到 X ， 与 Y 连手 破案; 合作 侦破 案件 ， 发现 …; 发现 … ， 而 X 则 声称 …).**
    - Use `and` elsewhere: news reports (派遣 … ， 护送 … 并 救治 …; 展开 行动 ， 并 突袭 … ， 逮捕 …; 出生 … ， 长大 … ， 住在 …; 就读 … ， 学习 … ， 后 被 开除), rules of a challenge or game, encyclopedia entries, histories, biographies, production notes and reviews (来到 纽约 ， 并 被 告知 … ， 而 节目组 … 分为 两队 → `and`; 创办 …，获 牌照 …，并 启播). The news gold used `consecutive` only where the text marks a sequence (加入 黑帮 ， 近年 来 变成 …; 称 … ， 并 在 第二天 主持 …; 发现 … ， 出动 …).
  - 并/且/和/及/、 between nouns → `and`; 或 → `or` (but 指令 或 使用 徽章 listing the options of a command → `and`). Examples after a noun: 如/例如/等 → `:example (and …)`; the gold kept a final `(等)` op inside that `and`. A list after 题材 有 … 等 → `(题材 :example (and …))` with no exist-91.
  - **分别 with two dates (父亲 和 弟弟 于 5 月 23 日 和 24 日 分别 被 逮捕) → two events: `(and (逮捕-01 :ARG1 父亲 :temporal (date-entity :month 5 :day 23)) (逮捕-01 :ARG1 弟弟 :temporal (date-entity :month 5 :day 24)))`**, with no 分别 node. 分别 是 A 和 B (listing) → `(identity-91 … :mod (分别))` (the video-game gold also wrote 分别-01).
  - A main clause "X 受(到) Y 影响" → `(影响-01 :ARG0 Y :ARG1 X)`.
- **Adverbs:**
  - The gold usually drops 并 and 则 in clause links (并 于 …, 并设, 并 担任, 并会, 新闻 并 置于 …). Never write `:mod (则)`; avoid `:mod (并)` (the runs wrote it in almost every sentence; the gold kept it only once or twice).
  - The gold often drops adverbs of this kind: 都, 也, 亦, 还, 还是, 仍, 首先, 随即, 已/已经, 遂, 同时, 完全, 更 (on a motion verb), 不仅, 就, 便, 早, 又, 仅, 其实, 终于. If you write them, write `:mod (word)`. 曾, 同样, 分别, 竟然, 甚至, 正好 and 却 were kept as `:mod (word)` or `:temporal (曾)`. Never make these a `:temporal` or `:manner` of their own. Never write `:mod (就)` in "当 X 后 ， Y 就 会 …".
  - 不料 at the start of a sentence → `:manner (不料)` on the root. 幸好 → `:mod (幸好)`.
  - Time words with content → `:temporal (word)`: 最终, 最后, 之后, 立刻, 随即, 后来, 当时, 此前, 事先, 一直, 终于, 即将, 暂时, 从 (从不), 此时, 甫, 最近.
  - Manner words → `:manner`: 亲自, 亲, 一同, 纷纷, 公开, 逐步, 逐渐, 陆续, 精确, 直接, 清楚, 误, 大肆, 轮流, 顺利, 随意, 秘密, 特意, 意外, 严格, 极力, 忽然, 明显, 不约而同, 连手, 轻. 接连 → `:manner` or `:mod` (both occurred). 连续 (N 年) → `:mod` or `:frequency`; 先后 → `:mod` or `:temporal`.
  - Frequency words (经常, 有时, 通常, 每天, 多次, 再次, 重复, 频繁) → `:frequency`.
- **Locatives:**
  - 在 X 上/中/下/内 (a physical place) → `:place (上/中/下/内 :op1 X)`. **When X is an event or a process (在 行动 中, 过程 中) → `:temporal`**: 在 行动 中 身亡 → `:temporal (行动-01)`; 过程 中 → `:temporal (中 :op1 (过程))`. **When X is an event noun or an abstract thing such as 事件, 演唱会, 宴会, 比赛, 游戏 or 星期, the gold dropped 中/上**: 在 事件 中 受伤 → `:place (事件)`; 在 演唱会 中 走散 → `:place (演唱会)`; 在 宴会 上 被 杀 → `:place (宴会)`; 在 NDS 游戏 中 合作 → `:place (游戏 …)`; 在 新闻 招待会 中 宣布 → `:place (招待会 …)`; 在 「 侦查 」 中 → `:topic (侦查-01)`; 在 组织 概念图 中 → `:temporal (组织-02 …)`; 比赛 中 → `:temporal (比赛-01)`.
  - In a fiction or episode: 在 《 背水一战 》 中 → `:place (show …)` or `:temporal (show …)`; 剧中 → `:place (剧中)`. 在 柯南 结局 中 → `:topic (结局 …)`. Never `:topic` for an episode.
  - **本次 挑战 / 在 上场 挑战 中, as the setting of a sentence → `:place (挑战 :mod (本次))` on the main event**, never `:temporal` on a participant. 本次 挑战 的 材料 / 优胜者 → `:place` on that noun.
  - A part of a place: 加沙 南部 的 医院 → `(医院 :part (南部 :part (local-region "加沙")))`. 加沙 地带 北部 港口 → `(港口 :part (北部 :part …))`. 帝国大厦 的 实验室/天台 → `(实验室 :place (building …))`. 球场 周边 → `(周边 :part-of (球场))`. 概念图 中 不同 位置 → `(位置 :mod (不同) :part (概念图))`.
  - "X 就 在 Y 周围" → `(have-location-91 :ARG0 X :ARG1 (周围 :op1 Y))` (or have-place-91 :ARG1 X :ARG2 …); not exist-91. 发现 自己 在 一个 X → `(发现-01 :ARG1 (have-location-91 :ARG1 self :ARG2 X))`; 他们 所在 的 岛屿 → `(岛屿 :ARG2-of (have-location-91 :ARG1 他们))`; 柯南 所在 的 夕闇岛 → `(island :ARG1-of (所在-01 :ARG0 柯南))`.
  - Moving into a vehicle: 移动 到 第二 辆 车 → `(移动-01 :ARG0 people :goal (车 :ord (ordinal-entity :value 2 :unit (辆))))`. 移动 至 不同 地点 → `:goal (地点 :mod (不同))`; 踢 向 标靶 上 → `:goal (上 :op1 (标靶))`.
  - **An ordinal with a classifier keeps the classifier as `:unit`**: 第二 辆 → `(ordinal-entity :value 2 :unit (辆))`; 第十二届 → `:unit (届)`; 第二十九次 会议 → `(会议 :ord (ordinal-entity :value 29 :unit (次)))`. A numbered item in brackets (1 台) → `:ord (ordinal-entity :value 1)`.
- **Non-verbal clauses:**
  - "A 是/为 B", apposition and 即 X → `identity-91`. 并非/不是 B → identity-91 with `:polarity -`. "A 是 B 、 是 C" → an `and` of two identity-91.
    - **The first sentence of an entry, "X 是 一个/一款 … 节目/游戏 ， 在/于 date 由 美国 首播 / 在 日本 发布" → one identity-91 root, with the second clause as a relative on B (or X): `(游戏 :ARG1-of (发布-01 :temporal (date-entity …) :place (country "日本")))`; `(show :ARG0-of (首播-01 :place (country "美国") :temporal date))`.** Both runs of the video-game entry wrote an `and` of two clauses; never do that.
    - "X 是 一份 … 小报 ， 以 … 而 闻名" → the same: one identity-91, with `(小报 :ARG1-of (闻名-01 :reason (报导-01 …)))` hanging on B. Never an `and` of two clauses.
    - A definition of a game mode, "X 即 (控制 柯南 …) / 即 (检查 物品 并 填写 答案)" → `(identity-91 :ARG1 X :ARG2 event)`, with the events `performance` and no implicit agent; 控制 柯南 把 足球 踢 向 标靶 上 得分 → `(控制-01 :ARG1 (柯南 :ARG0-of (踢-01 …)) :purpose (得分-00 :ARG0 柯南))`.
    - Purpose as identity: 大部分 的 报导 都 以 博君一笑 为 目的 → `(identity-91 :ARG1 (目的 :purpose-of (报导-01 …)) :ARG2 (博君一笑))`.
  - "X 是 由 A 设计 的 Y" → the verb is the root.
  - X 成为 Y → `(成为-01 :ARG1 X :ARG2 Y)` in the news gold (also ARG0/ARG1 in earlier gold).
  - **有 with an owner → `have-91`, never exist-91.**
    - This holds for a person, a group or a thing as owner: 戴立克 有 此 计划; 这集 有 太多 不合理 的 地方; 初稿 与 剧本 有 不少 出入; 出演 X 的 也 有 很重 的 戏份; 有 了 反抗 意识. All of these are have-91.
    - Role numbers: the spec numbers have-91 ARG1 owner, ARG2 thing. The TV-episode and other gold wrote `:ARG0 owner :ARG1 thing`. Either is accepted.
    - 每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 → `(have-91 :ARG1 (设计师 :part (每队)) :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1000 :unit (美元)))) (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))) :purpose (完成-01 …))`.
    - 具有 a nationality or feature → `have-91` or 具有-01. "每天 只有 N 时间" → `(have-91 :ARG0 owner :ARG1 (时间 …))`.
    - Exception: the video-game gold wrote 此 游戏 有 两个 结局 and 事件 有 两个 犯人 as exist-91 (`(exist-91 :ARG1 (游戏 …) :ARG2 (结局 :quant 2 …))`); both are accepted.
  - "本季 有 16 位 设计师 争取 X" (有 introducing the subject of a verb) → no have/exist node: `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :ARG2 (头衔 :mod (冠军)) :temporal (本季))`.
  - exist-91 cases:
    - a bare place with something in it (台金 地区 内 有 10 座 牌坊; 整个 高密 只有 8 个 名额; 国歌 中 有 X → `(exist-91 :ARG1 (中 :op1 (国歌)) :ARG2 X)`; 机身 和 机翼 上 有 标志; 尸体 附近 均 有 炸弹 → `(exist-91 :ARG1 (附近 :op1 尸体) :ARG2 (炸弹))`);
    - "A 和 B 没有 关系";
    - a feature written as "X 具有 … 特征" → `(exist-91 :ARG1 X :ARG2 (特征 …))`;
    - 是 X 的 问题 (see Discourse connectives).
  - 位于 as a main clause → `位于-01` or `have-place-91`. 第三 次 遇袭 地点 则 在 公路 旁边 → `(have-place-91 :ARG1 (地点 …) :ARG2 (旁边 …))`.
  - **Passive 获/被 + verb by an agent: 获 X 发放 牌照 → `(获-01 :ARG0 recipient :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 X)))`.**
    - Use the same for 道路 获 以色列 指定 为 Y → `(获-01 :ARG0 (道路) :ARG1 (指定-01 :ARG0 以色列 :ARG1 道路 :ARG2 Y))`.
    - A plain 被 X verb → the verb with X as its agent (被 老师 分配 → `(分配-01 :ARG0 (老师) …)`; 被 当地 政府 指定 为 Y → `(指定-02 :ARG0 (政府 …) :ARG1 X :ARG2 Y)`; 被 炸弹 杀掉 → `(杀掉-01 :ARG1 X :instrument (炸弹))`). 为 X 所 引用 → `(引用-01 :ARG0 X …)`.
  - A relative clause on a noun is a predicate on that noun: `(地点 :place-of (袭击-01 …))`; `(剧院 :place-of (工作-01 …))`; 两 大名 侦探 首次 携手 合作 的 游戏 → `(游戏 :place-of (合作-01 …))`.
- **Quantities and classifiers:** put `:quant` and `:unit` on the counted noun; the measure word is never the head.
  - 7 名 人道 工作者 → `(工作者 :quant 7 :unit (名) :mod (人道))`. 十余所 大学 → `(大学 :quant (十余) :unit (所))`. 一篇 X → `(X :quant 1 :unit (篇))`, never a 篇 head. 那个 人 → `(人 :mod (那) :unit (个))`. 另 一个 掌权者 → `(者 :mod (另) :quant 1 :unit (个))`.
  - X 的 一种 → `(X :quant 1 :unit (种))`. 三种 形式 的 特殊 调查 → `(调查 :manner (形式 :quant 3 :unit (种)) :ARG0-of (特殊-01))`.
  - Coins and stamps by face value: `(金币 :quant 3 :unit (美元))`. A price or sum of money on its own → monetary-quantity. A sum attached to a noun → identity-91 (十万美元 创业金 → `(创业金 :ARG1-of (identity-91 :ARG2 (monetary-quantity …)))`) or 价值-01 when 价值 is written. 资金 已 超过 250 万美元 → `(超过-01 :ARG0 (资金 …) :ARG1 (monetary-quantity :quant 2500000 :unit (美元)))`. 价格 为 5040 円 （ 含税 ） → `(identity-91 :ARG1 (价格 :possessor game) :ARG2 (monetary-quantity :quant 5040 :unit (円) :ARG2-of (include-91 :ARG1 (税))))`.
  - **约 N → `(约 :op1 N)`; never 左右 for 约. N 左右 → `(左右 :op1 N)` (2 公里 左右 → `(左右 :op1 (distance-quantity :quant 2 :unit (公里)))`). N 多 → `(多 :op1 N)`. 数百 → `(数 :op1 100)`. 三到 四个 → `(or :op1 3 :op2 4)`.** 多达 N → `(达-01 :ARG1 N :degree intensifier)`. 逾 N 套 → `(逾-01 :ARG1 (X :quant N :unit (套)))`.
  - 至少 N → `:quant N :mod (至少)` on the noun.
  - Distances → `distance-quantity`. Earthquake magnitudes → `seismic-quantity`. Percentages → `percentage-entity` (100% 是 虚构 的 → `:mod (percentage-entity :value 100)` on the event).
  - Scores: 10 分 为 满分 下 给 了 6.7 分 → `(score-on-scale-91 :ARG1 6.7 :ARG3 10)`; 得分 是 85 分 → `(identity-91 :ARG1 (得分-00 …) :ARG2 (score-entity :value 85 :unit (分)))`. A life bar falling to zero → `(下跌-02 :ARG0 (生命条) :ARG1 (energy-quantity :quant 0))`.
  - Vague counts stay words: 数 小时 → `(temporal-quantity :quant (数) :unit (小时))`.
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`: 以 纽约 为 灵感 → `(为-02 :ARG0 (city "纽约") :ARG1 (灵感))`, never with the designer as ARG0. 以 帝国大厦 为 背景 的 剧集 → `(剧集 … :ARG0-of (为-02 :ARG1 (背景) :ARG2 (building "帝国大厦")))`. 视 X 为 Y → `(视-02 :ARG1 X :ARG2 Y)`. 以 自己 的 摸索 为主 → `(为主-01 :ARG0 … :ARG1 (摸索-02 :ARG0 X))`. 以 重现 X 的 方式 Y → `(Y :manner (方式 :ARG1-of (identity-91 :ARG2 (重现-01 …))))`.
  - 开始/继续 + verb: `(继续-01 :ARG0 X :ARG1 verb)`, `(开始-01 :ARG1 verb)`. In 移动 到 车 继续 逃命, 继续-01 is the `:purpose`, with `:ARG1 (逃命-01)`.
  - 选择 X 加入 Y → `(选择-01 :ARG1 (X :ARG0-of (加入-01 :ARG1 Y)))`.
  - 让/使 + person + verb → `(让-02 :ARG0 causer :ARG1 person :ARG2 verb)` (the gold also wrote `:ARG1 verb` directly). 使 球 能够 通过 轨道 到达 终点 after a clause → `(clause :cause-of (consecutive (通过-02 …) (到达-01 …)))`.
  - 在 X 的 护送/合作/指令 下 → `:manner (护送-01 :ARG0 X)`; the TV-episode gold also wrote `:reason (合作-01 …)` and `:cause (指令 …)`.
  - 无需 + verb → the verb with `:polarity -`. 难/难以 + verb → the verb with `:polarity -`. 没有 必要 X → `(必要-01 :ARG0 X :polarity -)`.
  - Negation 不/未/没/未有/并未 → the word plus `:polarity -`. 达不到/达 不到 → `(达到-01/达-01 :polarity -)`. 未经 X → `(经-01 :ARG1 X)` with `(author :full-negative 经-01)`.
  - Words with their own entries: 不同-01, 不再-01, 不足-01, 不知-01 (不知 应该 说 什么 → `(不知-01 :ARG1 (说-01 :ARG1 (umr-unknown)))`), 不错-01 (销量 不错 → `(不错-01 :ARG0 (销量 …))`), 不治身亡-01, 不敌-01, 不解-01. 不足 一天 的 时间 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit (天))))`.
  - Casualties:
    - In casualty lists the persons are `:ARG1`: `(罹难-01 :ARG1 (人 :quant 17))`; `(死亡-01 :ARG1 (人 :quant 23))`, `(伤-01 :ARG1 (人 :quant 119))`.
    - 身亡-01 and 受伤-01 take `:ARG0` for the person.
    - X 全员 身亡 → `(身亡-01 :ARG0 X)`, with 全员 optional.
  - Weather: 水浸 → `(浸-01 :ARG2 (水))`; 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 五百 年 一 遇 → rate-entity-91 with `:aspect habitual`.
  - TV and games:
    - Episodes: `(集 :ord (ordinal-entity :value 5) :part-of (系列 … :part-of (show …)))`. The TV-episode gold wrote the same chain with `:part`; either is accepted.
    - Scores → `score-entity` or `score-on-scale-91`. Game mechanics → identity-91 and `state`.
    - 本集 为 第十一季 回顾 → `(identity-91 :ARG1 (本集) :ARG2 (回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季)))))`.
- **Demonstratives, quantifiers and possession:**
  - 此/这/该/这场/这次/本次 X → `(X :mod (word))`. 这张/这架 X → `(X :mod (这) :unit (张/架))`. 每个 X → `(X :mod (每个))`. 本季 的 X → `(X :mod (本季))`. 这集 → `(集 :mod (这))`. 美方 → `(方 :mod (country "美"))`.
  - 所有/许多/大量/部分/大部分/任何/一些/更多/不少/全部/均 X → `:quant` or `:mod (word)` (全部 杀掉 → `:quant (全部)` on the verb was the gold).
  - X 的 Y → `(Y :possessor X)`. The gold often wrote it inverted, as `(Y :possessor-of X)`; either form is accepted. A non-owner X 的 Y (国歌 的 速度, 国歌 的 教育 意识, 冠军 的 头衔, 他们 的 势力, 爆炸 的 冲击力, 游戏 的 销量) was `:mod X` in the gold.
  - Parts and members:
    - Members of a group are linked with `:part`: 车队 的 工作者 → `(工作者 :part (车队))`.
    - An organization's staff are linked the same way: 世界 中央 厨房 的 工作者 → `(工作者 :part (international-organization …))`; 解放军 军乐团 的 学员 → `(学员 :part (armed-organization …))`.
    - 其余 的 X → `(其余 :part X)`.
    - Body parts: 眼睛 → `(眼睛 :part-of person)`; 袭击者 身躯 → `(身躯 :part (者 …))` in the gold.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`. This includes events of a summarized episode or challenge (得到, 获得, 进行, 争取, 担任 常座 评审, 回顾), and 停刊, 称为, 引用, 发现, 继承, 讲述, 同意 (one decision), 变成, 长大, 受伤, 成为, 袭击 (a completed bombing); the runs often wrote `state` or `process` for them. 进行-04 (a game proceeds in a form) and 发展-05 were `performance` too.
  - Ongoing (正在, 正 面临, 事发 时 正在 离开, 逃走 时, 在 … 同时 破解) → `activity`. 继续-01 → `endeavor` or `activity` (never process). 住 (live somewhere), 调查 (as a background activity), 行动 → `activity`.
  - States, identity, have-91/exist-91, 须-01/必须-01/需要-02, 让-02 (a feature lets the player …), 拥有, 深信, 认为, 满意, 喜欢, 愿意, 熟知, 知道, 揭露 and 声称/表明 in a story, 称-01 (X 称 Y 是 Z), 聚集 (gathered at), 死者/伤者 inside an agent noun, 掌权-01 in 掌权者, and holding a post → `state`.
  - **In a game description, the purpose of a command or mode (对话, 移动, 调查, 检查 关键词, 拆除 炸弹 in 拆除 游戏, 解除 锁, 解决 阶段, 侦查 as a mode) → `process`.** The steps of the game's definition (控制, 拆除, 检查, 填写, 出示, 放置) → `performance`; never `activity` there.
  - Repeated or customary acts → `habitual`:
    - a station's broadcasting, 播放 of programs, 连续 十年 提出 提案, an assigned instrument to play;
    - a paper's 发行/报导/综合 and its other routines;
    - policies;
    - someone's regular work (工作 人员 → `(工作-01 :aspect habitual)`), 常 去 / 礼拜, 支援 a network;
    - in production notes, the filming (拍摄-01, 取景-01).
  - **Attempts, plans and inducements (试图, 打算, 计划, 诱使, 令 + a command, 协助) → `endeavor` (试图/企图 also `performance` or `state`; never `activity`). The attempted, planned or future event → `process`** (改造, 合成, 杀掉, 攻击, 发动 in 将会 发动, 化解, 拆走, 确定 in 试图 确定, 解决, 清洗, 寻找 in 协助 X 寻找, 协助 in 决定 协助, 说出 in 要 说出).
- **Temporal triples. `(A :before B)` means B is earlier than A; `(A :after B)` means B is later than A. The reference comes first.**
  - **Every event and every date-entity needs a temporal triple**, including events in relative clauses, purposes and `:temporal` events. Never give a temporal triple to an `and`/`consecutive` node; give it to the events. Run 1 of the video-game document gave triples only to sentence roots and lost most of them.
  - A past event → `(document-creation-time :before X)`.
  - A date → `(document-creation-time :before date)` plus `(date :overlap X)` (or `:contained`). Do not attach the event to document-creation-time directly when a date is written.
  - Present descriptions and general facts (game mechanics, what a game contains) → `(document-creation-time :overlap X)`, plus in-sentence links `(main :overlap sub)`. 目前 … 已经 停刊 → `(document-creation-time :depends-on X)`.
  - **News reports, encyclopedia entries, production notes, reviews and season summaries: anchor each sentence's main event (or its date) to `document-creation-time` with `:before`, and link the other events of the sentence to that main event** (`:overlap`, or `:before`/`:after` when the order is clear). In the Manchester news, run 2 chained sentence roots to each other (`(s7a :after s8a)`, …) instead, as for a plot summary; that was wrong. The season-summary gold had no cross-sentence temporal triples.
  - **A story's plot summary: the gold chained the main event of each sentence to the next one, `(previous-main :after next-main)`**, plus the in-sentence links; only the first plot sentence was anchored to document-creation-time (and the first sentence of each new section, e.g. each ending of a game).
  - Inside a sentence: "X 后 Y" → `(X :after Y)`. Simultaneous → chain `(e1 :overlap e2)`, `(e2 :overlap e3)`. A purpose or complement event → `(main :overlap sub)`. A `:temporal` event (X 时) → `(X :contained main)` or `(main :overlap X)`. Reported content → `(报导-01 :before content-event)`. A relative-clause event that happened earlier (死者, 袭击者, 受害者, 捡回来 的, 炸毁 的) → `(main :before rel-event)`.

The practice material is given to you in 12 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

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
        :quant 3
        :unit (s1u / 美元)
        :ARG1-of (s1i2 / identity-91
            :ARG2 (s1t / three-dollar-piece)
            :aspect state))
    :ARG2 (s1d / 金币
        :quant 1
        :unit (s1z / 种)
        :ARG1-of (s1s / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :ARG1-of (s1h / have-org-role-92
                    :ARG2 (s1g / government-organization
                        :name (s1n2 / name :op1 "美国" :op2 "铸币局")
                        :ARG1-of (s1i3 / identity-91
                            :ARG2 (s1j / 局
                                :mod (s1k / 该))
                            :aspect state))
                    :ARG3 (s1r / 雕刻师
                        :mod (s1m / 首席))
                    :aspect state))
            :aspect performance)
        :ARG1-of (s1a / 获得-01
            :ARG0 s1d
            :ARG1 (s1q / 授权-01
                :ARG1 s1d
                :aspect performance)
            :temporal (s1x / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1e / 生产-01
            :duration (s1w / between
                :op1 (s1y1 / date-entity :year 1854)
                :op2 (s1y2 / date-entity :year 1889))
            :aspect activity))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2f / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2h / 头像
            :mod (s2g / 女神
                :mod (s2z / 自由)
                :ARG0-of (s2d / 头戴-00
                    :ARG1 (s2t / 头饰
                        :mod (s2p / 公主
                            :mod (s2y / 原住民
                                :mod (s2m / 美洲))))
                    :aspect state)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2e / 中间
            :part-of (s2b / 背面
                :part-of s2c))
        :ARG2 (s2n / and
            :op1 (s2v / 面值)
            :op2 (s2r / 年份))
        :aspect state)
    :op3 (s2x / exist-91
        :ARG1 (s2o / 周围
            :part-of s2b)
        :ARG2 (s2w / 花环
            :ARG1-of (s2u / 组成-01
                :ARG0 (s2q / and
                    :op1 (s2a1 / 玉米)
                    :op2 (s2a2 / 小麦)
                    :op3 (s2a3 / 棉花)
                    :op4 (s2a4 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-02
    :ARG0 (s3g / 国会
        :mod (s3f / 联邦))
    :ARG2 (s3b / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3m / 银质)
            :quant 3
            :unit (s3u / 美分))
        :aspect process)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3n / 需要-02
        :ARG0 (s3p / 人)
        :ARG2 (s3s / 使用-01
            :ARG0 s3p
            :ARG1 (s3t / 分币
                :material (s3m2 / 铜质)
                :ARG0-of (s3h / 不得人心-00
                    :degree intensifier
                    :aspect state))
            :aspect process)
        :polarity -
        :temporal (s3j / 今后)
        :temporal (s3k / 购买-01
            :ARG0 s3p
            :ARG1 (s3y / 邮票
                :quant 3
                :unit (s3w / 美分))
            :aspect process)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / 国会)
    :ARG1 (s4l / 法案
        :ARG0-of (s4a / 授权-02
            :ARG2 (s4f / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect process)
            :aspect performance))
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4y / 年)))
    :mod (s4x / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5l / 来源
        :quant (s5b / 部分))
    :ARG1 (s5f / 方便-02
        :ARG0 (s5c / 金币
            :mod (s5z / 这种))
        :ARG1 (s5g / 购买-01
            :ARG0 (s5p / 人)
            :ARG1 (s5y / 邮票
                :quant (s5d / 大量))
            :aspect process)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-04
    :ARG0 (s6p / individual-person
        :name (s6n1 / name :op1 "朗埃克"))
    :ARG1 (s6m / 办法
        :quant (s6q / 多种))
    :purpose (s6c / 确保-01
        :ARG0 s6p
        :ARG1 (s6d / 区别-01
            :ARG0 (s6n / 新币)
            :ARG1 (s6j / 金币
                :quant 2.5
                :unit (s6u / 美元))
            :mod (s6w / 显著)
            :aspect state)
        :manner (s6a / and
            :op1 (s6b / 薄-00
                :ARG0 (s6e / 坯饼
                    :ARG1-of (s6f / 采用-01
                        :aspect performance))
                :degree intensifier
                :aspect state)
            :op2 (s6g / 别具一格-01
                :ARG0 (s6h / 图案
                    :ARG1-of (s6i / 设计-01
                        :ARG0 s6p
                        :aspect performance))
                :aspect state))
        :aspect process)
    :temporal (s6s / 设计-01
        :ARG0 s6p
        :ARG1 (s6k / 金币)
        :aspect activity)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 出产-01
        :ARG1 (s7d / 超过-01
            :ARG1 (s7e / 金币
                :quant 100000
                :unit (s7u / 枚))
            :aspect performance)
        :temporal (s7y / 年
            :ord (s7o / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG0 (s7g / 金币)
                    :aspect performance)))
        :aspect performance)
    :op2 (s7b / but-91
        :ARG2 (s7v / 有限-01
            :ARG0 (s7p / 程度
                :topic (s7l / 流通-01
                    :ARG0 s7g
                    :aspect habitual))
            :degree intensifier
            :aspect state)))

# ::snt 8
# sentence level graph:
(s8z / but-91
    :ARG1 (s8a / and
        :op1 (s8b / 接受-01
            :ARG0 (s8c / 地区
                :quant (s8d / 部分)
                :part (s8e / 西岸
                    :part (s8f / country
                        :name (s8n3 / name :op1 "美国"))))
            :ARG1 (s8g / 纸币)
            :polarity -
            :aspect state)
        :op2 (s8h / 使用-01
            :ARG0 s8c
            :ARG1 (s8i / and
                :op1 (s8j / 金币)
                :op2 (s8k / 银币))
            :mod (s8l / 只)
            :aspect state))
    :ARG2 (s8m / and
        :op1 (s8n / 不同-01
            :ARG0 (s8o / 情况
                :part (s8p / 东部))
            :degree intensifier
            :aspect state)
        :op2 (s8q / 难得一见-00
            :ARG1 (s8r / 金币
                :quant 3
                :unit (s8s / 美元))
            :place (s8t / 交易-01
                :ARG1 (s8u / 商品)
                :place s8p
                :aspect habitual)
            :temporal (s8w / 后
                :op1 (s8x / 陷入-01
                    :ARG0 (s8y / 经济)
                    :ARG1 (s8a1 / 动荡)
                    :reason (s8a2 / 爆发-01
                        :ARG1 (s8a3 / 内战)
                        :aspect performance)
                    :aspect performance))
            :mod (s8a4 / 基本上)
            :aspect state)
        :op3 (s8e2 / 出现-01
            :ARG1 (s8a5 / 流通-01
                :ARG0 s8r
                :mod (s8a6 / 大范围)
                :aspect process)
            :polarity -
            :temporal (s8a7 / 后
                :op1 (s8a8 / 此))
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / 国会)
        :ARG1 (s9s / 授权-02
            :ARG2 (s9f / 发行-01
                :ARG1 s9c
                :aspect process)
            :aspect state)
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10e / 存在-01
        :ARG0 (s10c / 硬币
            :mod (s10d / 这种))
        :ARG1 (s10v / 版本
            :quant (s10m / 多种)
            :mod (s10n / 年份))
        :aspect state)
    :op2 (s10s / 少-01
        :ARG0 (s10z / 铸造量
            :possessor (s10w / 版本
                :quant (s10x / 许多)
                :mod (s10q / 其中)))
        :degree intensifier
        :aspect state)
    :op3 (s10b / but-91
        :ARG2 (s10i / identity-91
            :ARG1 (s10p / 品种
                :ARG1-of (s10h / have-degree-91
                    :ARG2 (s10r / 罕见)
                    :ARG3 (s10t / 最)))
            :ARG2 (s10y / product
                :name (s10n2 / name :op1 "1870-S" :op2 "版")
                :ARG1-of (s10k / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10n3 / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10dt / date-entity :year 1870)
                    :aspect performance))
            :aspect state))
    :op4 (s10u / 确认-01
        :ARG1 (s10x2 / 存在-01
            :ARG1 (s10y2 / 版
                :quant 1
                :unit (s10un / 枚)
                :mod (s10o / 仅有))
            :aspect state)
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1s)
               (document-creation-time :before s1x)
               (s1x :overlap s1a)
               (s1a :overlap s1q)
               (document-creation-time :before s1y1)
               (document-creation-time :before s1y2)
               (s1y1 :overlap s1e)
               (document-creation-time :overlap s1i)
               (s1i :overlap s1i2)
               (s1i :overlap s1i3)
               (document-creation-time :overlap s2k)
               (s2k :overlap s2d)
               (s2k :overlap s2i)
               (s2i :overlap s2x)
               (s2x :overlap s2u)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :overlap s3b)
               (s3a :after s3n)
               (s3n :overlap s3s)
               (s3n :overlap s3k)
               (s3d :after s3j)
               (document-creation-time :before s4t)
               (s4t :overlap s4a)
               (s4a :overlap s4f)
               (s3a :after s4t)
               (document-creation-time :overlap s5r)
               (s5r :overlap s5f)
               (s5f :overlap s5g)
               (document-creation-time :before s6x)
               (s6x :overlap s6s)
               (s6x :overlap s6c)
               (s6c :overlap s6d)
               (s6c :overlap s6b)
               (s6c :overlap s6g)
               (s6b :overlap s6f)
               (s6g :overlap s6i)
               (document-creation-time :before s7t)
               (s7t :after s7y)
               (s7y :overlap s7c)
               (s7c :overlap s7d)
               (s7c :overlap s7v)
               (s7v :overlap s7l)
               (document-creation-time :before s8b)
               (s8b :overlap s8h)
               (s8b :overlap s8n)
               (s8n :overlap s8q)
               (s8q :overlap s8e2)
               (s8x :after s8q)
               (s8x :before s8a2)
               (s8q :overlap s8t)
               (s8q :overlap s8a5)
               (document-creation-time :before s9d)
               (s9d :overlap s9t)
               (document-creation-time :before s9y)
               (s9d :after s9y)
               (s9y :overlap s9z)
               (s9z :overlap s9s)
               (s9s :overlap s9f)
               (document-creation-time :overlap s10e)
               (s10e :overlap s10s)
               (s10e :overlap s10i)
               (document-creation-time :before s10dt)
               (s10dt :overlap s10k)
               (s10i :after s10k)
               (s10e :overlap s10u)
               (s10u :overlap s10x2))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1s)
            (author :full-affirmative s1h)
            (author :full-affirmative s1a)
            (author :full-affirmative s1q)
            (author :full-affirmative s1e)
            (author :full-affirmative s2k)
            (author :full-affirmative s2d)
            (author :full-affirmative s2i)
            (author :full-affirmative s2x)
            (author :full-affirmative s2u)
            (author :full-affirmative s3a)
            (author :full-affirmative s3b)
            (author :full-negative s3n)
            (author :full-affirmative s3s)
            (author :full-affirmative s3h)
            (author :full-affirmative s3k)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (author :full-affirmative s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s6c)
            (author :full-affirmative s6d)
            (author :full-affirmative s6b)
            (author :full-affirmative s6f)
            (author :full-affirmative s6g)
            (author :full-affirmative s6i)
            (author :full-affirmative s6s)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s7t)
            (author :full-affirmative s7v)
            (author :full-affirmative s7l)
            (author :full-negative s8b)
            (author :neutral-affirmative s8h)
            (author :full-affirmative s8n)
            (author :full-affirmative s8q)
            (author :full-affirmative s8t)
            (author :full-affirmative s8x)
            (author :full-affirmative s8a2)
            (author :full-negative s8e2)
            (author :full-affirmative s8a5)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9s)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10s)
            (author :full-affirmative s10i)
            (author :full-affirmative s10k)
            (author :full-affirmative s10u)
            (author :full-affirmative s10x2))
    :coref ((s1d :same-entity s2c)
            (s1d :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6k)
            (s6k :same-entity s7g)
            (s7g :same-entity s8r)
            (s8r :same-entity s9c)
            (s9c :same-entity s10c)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s3b :same-event s4f)
            (s4f :same-event s9f)
            (s4a :same-event s9s)
            (s1p :same-entity s6p)
            (s1s :same-event s6s)
            (s3p :same-entity s5p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :quant 3
        :unit (s1u / 美元)
        :ARG1-of (s1i2 / identity-91
            :ARG2 (s1g / three-dollar-piece)
            :aspect state))
    :ARG2 (s1c2 / 金币
        :quant 1
        :unit (s1u2 / 种)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :ARG1-of (s1h / have-org-role-92
                    :ARG2 (s1o / government-organization
                        :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1r / 雕刻师
                        :mod (s1m / 首席))
                    :aspect state))
            :aspect performance)
        :ARG0-of (s1a / 获得-01
            :ARG1 (s1a2 / 授权-01
                :aspect performance)
            :temporal (s1e1 / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1s / 生产-01
            :duration (s1b / 间
                :op1 (s1e2 / date-entity :year 1854)
                :op2 (s1e3 / date-entity :year 1889))
            :aspect activity))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2k / 刻有-01
        :ARG1 (s2z / 正面
            :part-of (s2h / 硬币))
        :ARG2 (s2t / 头像
            :part-of (s2g / 女神
                :mod (s2f0 / 自由)
                :ARG0-of (s2w0 / 头戴-00
                    :ARG1 (s2d / 头饰
                        :mod (s2gg / 公主
                            :mod (s2y / 原住民
                                :mod (s2m0 / 美洲))))
                    :aspect state)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2m / 中间
            :part-of (s2b / 背面
                :part-of s2h))
        :ARG2 (s2a2 / and
            :op1 (s2v / 面值)
            :op2 (s2n / 年份))
        :aspect state)
    :op3 (s2e / exist-91
        :ARG1 (s2w / 周围)
        :ARG2 (s2fl / 花环
            :ARG1-of (s2c / 组成-01
                :ARG2 (s2a3 / and
                    :op1 (s2c1 / 玉米)
                    :op2 (s2c2 / 小麦)
                    :op3 (s2c3 / 棉花)
                    :op4 (s2c4 / 烟草))
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3gn / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3m / 银质)
            :quant 3
            :unit (s3u / 美分))
        :aspect process)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3n / 需要-02
        :ARG0 (s3p / 人们)
        :ARG2 (s3s / 使用-01
            :ARG0 s3p
            :ARG1 (s3x / 分币
                :material (s3m2 / 铜质)
                :mod (s3b / 不得人心
                    :degree intensifier))
            :aspect process)
        :polarity -
        :temporal (s3q / 购买-01
            :ARG0 s3p
            :ARG1 (s3y / 邮票
                :quant 3
                :unit (s3u2 / 美分))
            :aspect process)
        :temporal (s3j / 今后)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4t / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4gn / name :op1 "国会"))
    :ARG1 (s4l / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4f / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect process)
            :aspect performance))
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4u2 / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :quant (s5q / 部分))
    :ARG1 (s5f / 方便-02
        :ARG0 (s5c / 金币
            :mod (s5z / 这种))
        :ARG1 (s5b / 购买-01
            :ARG0 (s5p / 人们)
            :ARG1 (s5y / 邮票)
            :mod (s5d / 大量)
            :aspect process)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-04
    :ARG0 (s6p / individual-person
        :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6m / 办法
        :quant (s6q / 多种))
    :temporal (s6d / 设计-01
        :ARG0 s6p
        :ARG1 (s6c / 金币)
        :aspect activity)
    :purpose (s6e / 确保-01
        :ARG0 s6p
        :ARG1 (s6r / 区别-01
            :ARG0 (s6nb / 新币)
            :ARG1 (s6c2 / 金币
                :quant 2.5
                :unit (s6u / 美元))
            :manner (s6xz / 显著)
            :aspect process)
        :manner (s6a / and
            :op1 (s6h / have-mod-91
                :ARG1 (s6pb / 坯饼
                    :ARG1-of (s6ad / 采用-01
                        :aspect state))
                :ARG2 (s6b / 薄
                    :degree intensifier)
                :aspect state)
            :op2 (s6j / 别具一格-01
                :ARG0 (s6t / 图案
                    :ARG1-of (s6dd / 设计-01
                        :ARG0 s6p
                        :aspect performance))
                :aspect state))
        :aspect process)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (s7c2 / 金币
            :quant 100000
            :unit (s7u / 枚)
            :mod (s7ch / 超过))
        :temporal (s7y / 年
            :ord (s7od / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 (s7c / 金币)
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7lc / 流通程度
            :possessor s7c)
        :degree intensifier
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :polarity -
            :ARG0 (s8d / 地区
                :quant (s8q / 部分)
                :part-of (s8w / 西岸
                    :part-of (s8c / country
                        :name (s8cn / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :aspect state)
        :op2 (s8k / 使用-01
            :ARG0 s8d
            :ARG1 (s8a2 / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :mod (s8ns / 只能)
            :aspect state))
    :ARG2 (s8a3 / and
        :op1 (s8n / 不同-01
            :ARG0 (s8s / 情况
                :mod (s8e / 东部))
            :degree intensifier
            :aspect state)
        :op2 (s8m / 难得一见-01
            :ARG1 (s8gc / 金币
                :quant 3
                :unit (s8u / 美元))
            :place (s8x / 交易
                :mod (s8sp / 商品)
                :place (s8e2 / 东部))
            :mod (s8jb / 基本上)
            :mod (s8tb / 特别)
            :temporal (s8h1 / 后
                :op1 (s8r / 陷入-01
                    :ARG0 (s8ec / 经济)
                    :ARG1 (s8dg / 动荡)
                    :cause (s8bf / 爆发-01
                        :ARG1 (s8nz / 内战)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :op3 (s8o / 出现-01
            :polarity -
            :ARG1 (s8l / 流通-01
                :mod (s8v / 大范围)
                :aspect state)
            :temporal (s8h2 / 后
                :op1 (s8t / 此))
            :aspect state)))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "国会"))
        :ARG1 (s9s / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9c
                :aspect process)
            :aspect performance)
        :temporal (s9n / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10e / 存在-01
            :ARG0 (s10h / 硬币
                :mod (s10z / 这种))
            :ARG1 (s10v / 版本
                :mod (s10n / 年份)
                :quant (s10q / 多种))
            :aspect state)
        :op2 (s10s / 少-01
            :ARG0 (s10c / 铸造量
                :mod (s10v2 / 版本
                    :quant (s10q2 / 许多)
                    :mod (s10w / 其中)))
            :degree intensifier
            :aspect state))
    :ARG2 (s10i / identity-91
        :ARG1 (s10p / 品种
            :ARG1-of (s10d / have-degree-91
                :ARG2 (s10r / 罕见)
                :ARG3 (s10m / 最为)))
        :ARG2 (s10x / product
            :name (s10xn / name :op1 "1870-S" :op2 "版")
            :ARG1-of (s10k / 打造-01
                :ARG0 (s10o / government-organization
                    :name (s10on / name :op1 "旧金山" :op2 "铸币局"))
                :temporal (s10dt / date-entity :year 1870)
                :aspect performance)
            :ARG1-of (s10f / 确认-01
                :ARG1 (s10y / 存在-01
                    :ARG1 (s10t / thing
                        :quant 1
                        :unit (s10u / 枚)
                        :mod (s10ov / 仅有))
                    :aspect state)
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e1)
               (s1e1 :overlap s1a)
               (s1a :overlap s1a2)
               (s1a :before s1d)
               (s1d :overlap s1h)
               (document-creation-time :before s1s)
               (s1s :overlap s1e2)
               (s1s :overlap s1e3)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2k)
               (s2k :overlap s2i)
               (s2k :overlap s2e)
               (s2e :overlap s2c)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :after s3f)
               (s3f :overlap s3n)
               (s3n :overlap s3s)
               (s3n :overlap s3q)
               (document-creation-time :depends-on s3j)
               (s3n :overlap s3j)
               (document-creation-time :before s4t)
               (s3a :before s4h)
               (s4h :overlap s4t)
               (s4t :overlap s4a)
               (s4a :after s4f)
               (document-creation-time :before s5r)
               (s5r :overlap s5f)
               (s5f :overlap s5b)
               (document-creation-time :before s6x)
               (s6x :overlap s6d)
               (s6x :overlap s6e)
               (s6e :overlap s6r)
               (s6r :overlap s6h)
               (s6r :overlap s6ad)
               (s6r :overlap s6j)
               (s6j :overlap s6dd)
               (document-creation-time :before s7o)
               (s7o :before s7t)
               (s7o :overlap s7y)
               (s7o :overlap s7l)
               (document-creation-time :before s8m)
               (s8m :after s8r)
               (s8r :after s8bf)
               (s8m :overlap s8b)
               (s8j :overlap s8k)
               (s8m :overlap s8n)
               (s8m :overlap s8o)
               (s8m :after s8t)
               (document-creation-time :before s9d)
               (s9d :overlap s9t)
               (document-creation-time :before s9z)
               (s9z :overlap s9s)
               (s9z :after s9f)
               (s9t :before s9n)
               (document-creation-time :before s10dt)
               (s10dt :overlap s10k)
               (document-creation-time :overlap s10e)
               (s10e :overlap s10s)
               (s10e :overlap s10i)
               (s10i :overlap s10d)
               (s10i :before s10k)
               (s10i :overlap s10f)
               (s10f :overlap s10y))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1d)
            (author :full-affirmative s1h)
            (author :full-affirmative s1a)
            (author :full-affirmative s1a2)
            (author :full-affirmative s1s)
            (author :full-affirmative s2k)
            (author :full-affirmative s2w0)
            (author :full-affirmative s2i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2c)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-negative s3n)
            (author :full-negative s3s)
            (author :full-affirmative s3q)
            (author :full-affirmative s4t)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (author :full-affirmative s5b)
            (author :full-affirmative s6x)
            (author :full-affirmative s6d)
            (author :full-affirmative s6e)
            (author :full-affirmative s6r)
            (author :full-affirmative s6h)
            (author :full-affirmative s6ad)
            (author :full-affirmative s6j)
            (author :full-affirmative s6dd)
            (author :full-affirmative s7o)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-negative s8j)
            (author :full-affirmative s8k)
            (author :full-affirmative s8n)
            (author :full-affirmative s8m)
            (author :full-affirmative s8r)
            (author :full-affirmative s8bf)
            (author :full-negative s8o)
            (author :full-affirmative s8l)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9s)
            (author :full-affirmative s9f)
            (author :full-affirmative s10e)
            (author :full-affirmative s10s)
            (author :full-affirmative s10i)
            (author :full-affirmative s10k)
            (author :full-affirmative s10f)
            (author :full-affirmative s10y))
    :coref ((s1c :same-entity s2h)
            (s1c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s7c)
            (s7c :same-entity s9c)
            (s9c :same-entity s10h)
            (s1p :same-entity s6p)
            (s1d :same-event s6d)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s3a :same-event s4a)
            (s4a :same-event s9s)
            (s3f :same-event s4f)
            (s4f :same-event s9f)
            (s3p :same-entity s5p)
            (s3q :same-event s5b)
            (s7l :same-event s8l)))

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
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (12 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; identity-91 :ARG1 金币; identity-91; identity-91 :ARG2 three-dollar-piece; identity-91 :aspect state; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 individual-person ... (36 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币 ... (12 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 头像 :mod 女神; 头戴-00 :ARG0 女神; 头戴-00; 头戴-00 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-00 :aspect state; identity-91 :ARG1 中间; 硬币 :part 背面; and :op1 面值; and :op2 年份 ... (9 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "联邦"; name :op2 "国会"; 授权-01 :ARG1 发行-01; 发行-01 :aspect performance; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们 ... (11 more)
  you have, the gold does not: 授权-02; 授权-02 :ARG0 国会; 国会; 国会 :mod 联邦; 联邦; 授权-02 :ARG2 发行-01; 发行-01 :aspect process; 授权-02 :temporal date-entity; 授权-02 :purpose 需要-02; 需要-02; 需要-02 :ARG0 人; 人; 需要-02 :ARG2 使用-01; 使用-01 :ARG0 人 ... (12 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01; 授权-01; 授权-01 :ARG0 法案; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 国会; 国会; 通过-01 :ARG1 法案; 授权-02 :ARG0 法案; 授权-02; 授权-02 :ARG2 发行-01; 发行-01 :aspect process; 授权-02 :aspect performance; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年 ... (4 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量 ... (1 more)
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :ARG0 金币; 金币 :mod 这种; 这种; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人; 人; 邮票 :quant 大量; 方便-02 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; and :op2 金币; exist-91 :ARG2 区别; 区别; 区别 :mod 显著 ... (20 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 想-04 :purpose 确保-01; 确保-01 :ARG0 individual-person; 确保-01 :ARG1 区别-01; 区别-01; 区别-01 :ARG0 新币; 区别-01 :ARG1 金币; 区别-01 :mod 显著 ... (19 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 出产-01 :ARG1 金币; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :ARG1 金币; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1 ... (5 more)
  you have, the gold does not: and; and :op1 出产-01; 出产-01 :ARG1 超过-01; 超过-01; 超过-01 :ARG1 金币; 金币 :quant 100000; 金币 :unit 枚; 超过-01 :aspect performance; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 投产-01 :ARG0 金币; 金币; and :op2 but-91 ... (6 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; country :part 西岸; 使用-01 :mod 只能; 只能; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部" ... (27 more)
  you have, the gold does not: but-91 :ARG1 and; 地区 :quant 部分; 地区 :part 西岸; 西岸 :part country; 接受-01 :polarity -; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :part 东部; 东部 ... (29 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 中止-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国会"; 中止-01 :ARG1 授权-01; 授权-01; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 中止-01 :ARG0 国会; 国会; 中止-01 :ARG1 授权-02; 授权-02; 授权-02 :ARG2 发行-01; 发行-01 :aspect process; 授权-02 :aspect state
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; 少-01 :ARG1 铸造量; but-91 :op2 and; and ... (16 more)
  you have, the gold does not: and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :quant 多种; 存在-01 :aspect state; 少-01 :ARG0 铸造量; 少-01 :degree intensifier; and :op3 but-91; but-91 :ARG2 identity-91; have-degree-91 :ARG1 品种; have-degree-91; have-degree-91 :ARG2 罕见 ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)) ... (41 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (获得-01(s1) :overlap 授权-01(s1)); (document-creation-time :before date-entity(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 生产-01(s1)); (document-creation-time :overlap identity-91(s1)); (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative have-org-role-92(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (刻有-01(s2) :overlap 头戴-00(s2)); (刻有-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap exist-91(s2)); (exist-91(s2) :overlap 组成-01(s2)); (author :full-affirmative 头戴-00(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-02(s3)); (授权-02(s3) :overlap 发行-01(s3)); (授权-02(s3) :after 需要-02(s3)); (需要-02(s3) :overlap 使用-01(s3)) ... (86 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (12 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; identity-91 :ARG1 金币; identity-91; identity-91 :ARG2 three-dollar-piece; identity-91 :aspect state; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 individual-person ... (27 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币 ... (12 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 女神 :part 头像; 头戴-00 :ARG0 女神; 头戴-00; 头戴-00 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; 头戴-00 :aspect state; identity-91 :ARG1 中间; 硬币 :part 背面; and :op1 面值; and :op2 年份 ... (8 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 发行-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 需要-01 :ARG1 使用-01; 使用-01 :aspect endeavor; 使用-01 :temporal 时; 时; 时 :op1 购买-01; 购买-01 :temporal 今后; 购买-01 :aspect activity
  you have, the gold does not: 发行-01 :aspect process; 授权-01 :temporal date-entity; 授权-01 :purpose 需要-02; 需要-02; 需要-02 :ARG0 人们; 需要-02 :ARG2 使用-01; 使用-01 :ARG0 人们; 不得人心 :degree intensifier; 使用-01 :aspect process; 需要-02 :polarity -; 需要-02 :temporal 购买-01; 购买-01 :aspect process; 需要-02 :temporal 今后; 需要-02 :aspect state
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :aspect performance; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 发行-01 :aspect process; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; 年; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 方便-01 :ARG1 购买-01; 方便-01 :aspect habitual
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :ARG0 金币; 金币 :mod 这种; 这种; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人们; 方便-02 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; and :op2 金币; exist-91 :ARG2 区别; 区别; 区别 :mod 显著 ... (20 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 想-04 :temporal 设计-01; 设计-01 :ARG0 individual-person; 设计-01 :aspect activity; 想-04 :purpose 确保-01; 确保-01 :ARG0 individual-person; 确保-01 :ARG1 区别-01; 区别-01 ... (21 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01; 流通-01 ... (4 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 100000; 金币 :unit 枚; 金币 :mod 超过; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 金币; but-91 :ARG2 有限-01; 有限-01 :ARG0 流通程度; 流通程度; 流通程度 :possessor 金币; 有限-01 :degree intensifier
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state; 不同 :example and; and :op1 一见 ... (24 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 地区 :quant 部分; 西岸 :part 地区; 使用-01 :ARG0 地区; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :mod 东部; 东部; 不同-01 :degree intensifier; 不同-01 :aspect state; and :op2 难得一见-01 ... (27 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: consecutive; consecutive :op1 停产-01; consecutive :op2 中止-01; 发行-01 :ARG1 授权-01
  you have, the gold does not: and; and :op1 停产-01; and :op2 中止-01; 授权-01 :ARG1 发行-01; 发行-01 :aspect process
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; and :op1 have-91; have-91; have-91 :ARG1 硬币; 硬币 :unit 种; 种; 硬币 :mod 这; 这; have-91 :ARG2 版本; 年份 :mod 多种; have-91 :aspect state; 少-01 :ARG1 铸造量; 铸造量 :possessor 版本; but-91 :op2 and ... (17 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 存在-01; 存在-01 :ARG0 硬币; 硬币 :mod 这种; 这种; 存在-01 :ARG1 版本; 版本 :quant 多种; 存在-01 :aspect state; 少-01 :ARG0 铸造量; 铸造量 :mod 版本; 少-01 :degree intensifier; but-91 :ARG2 identity-91; have-degree-91 :ARG1 品种; have-degree-91 ... (21 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (author :full-affirmative 方便-01(s5)); (root :partial-affirmative 购买-01(s5)); (document-creation-time :before 想-01(s6)) ... (35 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (获得-01(s1) :overlap 授权-01(s1)); (获得-01(s1) :before 设计-01(s1)); (设计-01(s1) :overlap have-org-role-92(s1)); (document-creation-time :before 生产-01(s1)); (生产-01(s1) :overlap date-entity(s1)); (生产-01(s1) :overlap date-entity(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative have-org-role-92(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (刻有-01(s2) :overlap identity-91(s2)); (刻有-01(s2) :overlap exist-91(s2)); (exist-91(s2) :overlap 组成-01(s2)); (author :full-affirmative 头戴-00(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (发行-01(s3) :overlap 需要-02(s3)); (需要-02(s3) :overlap 使用-01(s3)); (需要-02(s3) :overlap 购买-01(s3)); (document-creation-time :depends-on 今后(s3)); (需要-02(s3) :overlap 今后(s3)) ... (75 more)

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
(s1a / and
    :op1 (s1t / 推出-01
        :ARG0 (s1c / company
            :name (s1n / name :op1 "苹果"))
        :ARG1 (s1d / 装置
            :mod (s1m1 / 首款)
            :mod (s1m2 / 现实
                :mod (s1m3 / 增强))
            :ARG1-of (s1i / identity-91
                :ARG2 (s1p / product
                    :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))))
        :aspect performance)
    :op2 (s1k / 定价-01
        :ARG0 s1c
        :ARG1 s1d
        :ARG2 (s1q / monetary-quantity
            :quant 3499
            :unit (s1u / 美元))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2e / 活动
        :temporal (s2w / date-entity
            :weekday (s2d / 星期一)
            :timezone (s2z / 时间
                :mod (s2x / 西岸
                    :part-of (s2y / country
                        :name (s2n3 / name :op1 "美国"))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3m / 头戴))
        :ARG1 (s3c / and
            :op1 (s3s / 传感器
                :quant 5
                :unit (s3u1 / 个))
            :op2 (s3j / 镜头
                :quant 12
                :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3e / 配置-01
        :ARG0 s3d
        :ARG1 (s3h / 荧幕
            :mod (s3k / 4k)
            :quant 1
            :unit (s3u3 / 面))
        :affectee (s3y / 眼睛
            :quant 2
            :unit (s3u4 / 个))
        :aspect performance)
    :op3 (s3x / exist-91
        :ARG1 (s3f / 正面
            :part-of s3d)
        :ARG2 (s3g / 荧幕
            :quant 1
            :unit (s3u5 / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3o / 眼部
                    :part-of (s3r / 用家))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4k / 控制-01
        :ARG1 (s4h / 头盔)
        :instrument (s4i / and
            :op1 (s4e / 眼球)
            :op2 (s4s / 手部)
            :op3 (s4v / 语音))
        :manner (s4x / 相同-01
            :ARG1 (s4c / 传闻
                :mod (s4m / 早前)))
        :aspect state)
    :op2 (s4l / 连线-01
        :ARG0 s4h
        :ARG1 (s4d / 电脑
            :mod (s4g / mac)
            :possessor (s4p / company
                :name (s4n / name :op1 "苹果")))
        :aspect state)
    :op3 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 s4d
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5h / 配有-01
        :ARG0 (s5t / 头盔)
        :ARG1 (s5m / product
            :name (s5n / name :op1 "M2" :op2 "处理器")
            :possessor (s5c / company
                :name (s5n2 / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-02
        :ARG0 s5c
        :ARG1 (s5r / 减少-01
            :ARG0 (s5p / 处理器
                :mod (s5q / r1)
                :ARG1-of (s5y / 研发-01
                    :manner (s5z / 专门)
                    :mod (s5x / 新)
                    :aspect performance))
            :ARG1 (s5u / 不适
                :possessor (s5v / 用家)
                :temporal (s5o / 操作-01
                    :ARG0 s5v
                    :aspect activity))
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6a / and
        :op1 (s6l / 上市-01
            :ARG1 (s6d / 显示器
                :mod (s6m / 头戴))
            :temporal (s6y / 初
                :part-of (s6y2 / 明年))
            :place (s6u / country
                :name (s6n2 / name :op1 "美国"))
            :aspect process)
        :op2 (s6i / identity-91
            :ARG1 (s6j / 价格
                :possessor s6d)
            :ARG2 (s6q / monetary-quantity
                :quant 3499
                :unit (s6k / 美元))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7z / 主导-01
        :ARG0 (s7m / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7s / 收购-01
                :ARG1 (s7o / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7w / date-entity
                    :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7b / and
                    :op1 (s7v / 现实
                        :mod (s7x / 虚拟)
                        :ARG1-of (s7i / identity-91
                            :ARG2 (s7vr / vr)))
                    :op2 (s7r / 现实
                        :mod (s7y / 增强)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7ar / ar))))))
        :temporal (s7t / 目前)
        :aspect state)
    :op2 (s7c / consecutive
        :op1 (s7d / 售卖-01
            :ARG0 s7m
            :ARG1 (s7q / 头盔
                :mod (s7g / 级
                    :mod (s7f / 高端))
                :ARG1-of (s7i3 / identity-91
                    :ARG2 (s7p / product
                        :name (s7n3 / name :op1 "Quest" :op2 "Pro"))))
            :ARG2 (s7j / monetary-quantity
                :quant 1500
                :unit (s7u / 美元))
            :place (s7e / country
                :name (s7n4 / name :op1 "美国"))
            :temporal (s7l / 推出-01
                :ARG1 s7q
                :mod (s7ga / 刚)
                :aspect performance)
            :aspect performance)
        :op2 (s7f2 / 降价-01
            :ARG1 s7q
            :ARG2 (s7j2 / monetary-quantity
                :quant 999
                :unit (s7u2 / 美元))
            :temporal (s7h2 / 其后)
            :aspect performance))
    :op3 (s7g2 / 定价-01
        :ARG0 s7m
        :ARG1 (s7pr / 产品
            :mod (s7kk / 款
                :mod (s7zz / 最新))
            :ARG0-of (s7ze / 针对-01
                :ARG1 (s7mk / 市场
                    :mod (s7pj / 普及))
                :aspect state)
            :ARG1-of (s7i4 / identity-91
                :ARG2 (s7q3 / product
                    :name (s7n5 / name :op1 "Quest" :op2 "3"))))
        :ARG2 (s7j3 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8d / 下跌-01
        :ARG1 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :ARG1-of (s8i / identity-91
                :ARG2 (s8q / monetary-quantity
                    :quant 184
                    :unit (s8u / 美元)))
            :temporal (s8r / 当日))
        :temporal (s8t / 后
            :op1 (s8f / 推出-01
                :ARG1 (s8p / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8b / 报-01
        :ARG1 (s8m / monetary-quantity
            :quant 179.58
            :unit (s8y / 元))
        :temporal (s8w / date-entity
            :weekday (s8x / 星期一))
        :temporal (s8s / 收市-01
            :aspect performance)
        :aspect performance)
    :op3 (s8j / 跌-01
        :ARG1 s8g
        :extent (s8e / percentage-entity
            :value 0.8)
        :manner (s8k / 较
            :op1 (s8l / 前一日))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-02
        :ARG0 (s9j / 巨擎
            :mod (s9k / 科技)
            :example (s9e / and
                :op1 (s9m / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g / company
                    :name (s9n2 / name :op1 "Google"))
                :op3 (s9d / 等)))
        :ARG1 (s9c / 竞逐-01
            :ARG1 (s9p / 平台
                :mod (s9o / 对话)
                :mod (s9i / 智能
                    :mod (s9r / 人工)))
            :aspect activity)
        :manner (s9l / 陆续)
        :aspect activity)
    :op2 (s9f / 发布-01
        :polarity -
        :ARG0 (s9x / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9y / 产品
            :mod (s9z / 新)
            :mod (s9w / 相关))
        :place (s9h / 大会
            :mod (s9v / 开发商))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10t / 推出-01
        :ARG0 (s10c / company
            :name (s10n / name :op1 "苹果"))
        :ARG1 (s10v / 版本
            :mod (s10q / distance-quantity
                :quant 15
                :unit (s10u / 吋))
            :part-of (s10d / 电脑
                :mod (s10b / 笔记本)
                :mod (s10g / 个人)
                :mod (s10x / 型
                    :mod (s10y / 轻薄))
                :ARG1-of (s10i / identity-91
                    :ARG2 (s10p / product
                        :name (s10n2 / name :op1 "MacBook" :op2 "Air")))))
        :ord (s10o / ordinal-entity
            :value 1
            :unit (s10k / 次))
        :subtraction (s10e / 更新-01
            :ARG1 (s10s / 操作系统
                :mod (s10m / 平台)
                :mod (s10h / 各个))
            :mod (s10j / 年度)
            :aspect habitual)
        :aspect performance)
    :op2 (s10w / and-but
        :op1 (s10r / 研发-01
            :ARG0 s10c
            :ARG1 (s10z / 处理器
                :quant (s10qq / 全部)
                :part-of (s10pp / 产品
                    :mod (s10mm / mac)
                    :mod (s10oo / 其他)
                    :mod (s10nn / 新)
                    :ARG1-of (s10ff / 发布-01
                        :temporal (s10dd / date-entity
                            :weekday (s10ee / 星期一))
                        :aspect performance)))
            :manner (s10aa / 自主)
            :aspect performance)
        :op2 (s10f / 提供-01
            :polarity -
            :ARG0 (s10in / company
                :name (s10n3 / name :op1 "英特尔")
                :ARG1-of (s10i2 / identity-91
                    :ARG2 (s10ma / 制造商
                        :mod (s10cl / 处理器))))
            :ARG1 s10z
            :aspect performance))
    :op3 (s10l / 下挫-01
        :ARG1 (s10gj / 股价
            :possessor s10in)
        :extent (s10pe / percentage-entity
            :value 4.6)
        :temporal (s10rr / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1k)
               (document-creation-time :before s2w)
               (s2w :overlap s2f)
               (document-creation-time :overlap s3b)
               (s3b :overlap s3e)
               (s3b :overlap s3x)
               (s3x :overlap s3z)
               (document-creation-time :overlap s4k)
               (s4k :overlap s4l)
               (s4l :overlap s4o)
               (document-creation-time :overlap s5h)
               (s5h :overlap s5b)
               (s5b :overlap s5r)
               (s5r :overlap s5o)
               (s5r :after s5y)
               (document-creation-time :before s6z)
               (document-creation-time :depends-on s6y2)
               (s6y2 :contained s6l)
               (s6z :after s6l)
               (s6z :overlap s6i)
               (document-creation-time :depends-on s7t)
               (s7t :overlap s7z)
               (document-creation-time :before s7w)
               (s7w :overlap s7s)
               (document-creation-time :before s7d)
               (s7d :overlap s7l)
               (s7d :before s7f2)
               (s7z :overlap s7g2)
               (document-creation-time :before s8f)
               (s8f :before s8d)
               (document-creation-time :before s8w)
               (s8w :overlap s8b)
               (s8b :overlap s8s)
               (s8d :overlap s8j)
               (document-creation-time :overlap s9t)
               (s9t :overlap s9c)
               (document-creation-time :before s9f)
               (document-creation-time :before s10t)
               (s10t :overlap s10e)
               (document-creation-time :before s10dd)
               (s10dd :overlap s10ff)
               (s10t :before s10r)
               (s10r :overlap s10f)
               (document-creation-time :before s10l))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s1k)
            (author :full-affirmative s2f)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3x)
            (author :neutral-affirmative s3z)
            (author :neutral-affirmative s4k)
            (author :neutral-affirmative s4l)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s4x)
            (author :full-affirmative s5h)
            (author :full-affirmative s5b)
            (author :full-affirmative s5y)
            (author :neutral-affirmative s5r)
            (author :full-affirmative s5o)
            (author :full-affirmative s6z)
            (author :full-affirmative s6l)
            (author :full-affirmative s6i)
            (author :full-affirmative s7z)
            (author :full-affirmative s7s)
            (author :full-affirmative s7d)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f2)
            (author :full-affirmative s7g2)
            (author :full-affirmative s7ze)
            (author :full-affirmative s8d)
            (author :full-affirmative s8f)
            (author :full-affirmative s8b)
            (author :full-affirmative s8s)
            (author :full-affirmative s8j)
            (author :full-affirmative s9t)
            (author :full-affirmative s9c)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10e)
            (author :full-affirmative s10r)
            (author :full-affirmative s10ff)
            (author :full-negative s10f)
            (author :full-affirmative s10l))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4p)
            (s4p :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s9x)
            (s9x :same-entity s10c)
            (s1p :same-entity s2p)
            (s2p :same-entity s8p)
            (s3d :same-entity s4h)
            (s4h :same-entity s5t)
            (s5t :same-entity s6d)
            (s1t :same-event s2f)
            (s2f :same-event s8f)
            (s7m :same-entity s7m)))

Wait — correction: the last coref line above, `(s7m :same-entity s7m)`, links a node to itself, so it is invalid and should be removed. The coref list is otherwise as written.

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 推出-01
        :ARG0 (s1c / company
            :name (s1n / name :op1 "苹果"))
        :ARG1 (s1d / 装置
            :mod (s1e / 首款)
            :mod (s1f / 现实
                :mod (s1g / 增强))
            :possessor s1c
            :ARG1-of (s1h / identity-91
                :ARG2 (s1i / product
                    :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect state))
        :aspect performance)
    :op2 (s1j / 定价-01
        :ARG0 s1d
        :ARG1 (s1k / monetary-quantity
            :quant 3499
            :unit (s1l / 美元))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 发布-01
    :ARG0 (s2b / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2c / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2d / 活动
        :temporal (s2e / date-entity
            :weekday (s2f / 星期一)
            :timezone (s2g / 时间
                :mod (s2h / 西岸
                    :part-of (s2i / country
                        :name (s2n3 / name :op1 "美国"))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 搭载-01
        :ARG0 (s3c / 显示器
            :mod (s3d / 头戴))
        :ARG1 (s3e / and
            :op1 (s3f / 传感器
                :quant 5
                :unit (s3g / 个))
            :op2 (s3h / 镜头
                :quant 12
                :unit (s3i / 个)))
        :aspect state)
    :op2 (s3j / 配置-01
        :ARG0 s3c
        :ARG1 (s3k / 荧幕
            :quant 1
            :unit (s3l / 面)
            :mod (s3m / 4k))
        :ARG2 (s3n / 眼睛
            :quant 2
            :unit (s3o / 个))
        :aspect state)
    :op3 (s3p / exist-91
        :ARG1 (s3q / 正面
            :part-of s3c)
        :ARG2 (s3s / 荧幕
            :quant 1
            :unit (s3t / 面)
            :ARG0-of (s3u / 展示-01
                :ARG1 (s3v / 眼部
                    :possessor (s3w / 用家))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 控制-01
        :ARG1 (s4c / 头盔)
        :instrument (s4d / and
            :op1 (s4e / 眼球)
            :op2 (s4f / 手部)
            :op3 (s4g / 语音))
        :ARG1-of (s4h / 相同-01
            :ARG2 (s4i / 传闻
                :mod (s4j / 早前))
            :aspect state)
        :aspect state)
    :op2 (s4l / and
        :op1 (s4k / 连线-01
            :ARG0 s4c
            :companion (s4m / product
                :name (s4n / name :op1 "Mac" :op2 "电脑")
                :possessor (s4o / company
                    :name (s4n2 / name :op1 "苹果")))
            :aspect state)
        :op2 (s4p / 操作-01
            :ARG0 s4c
            :ARG1 s4m
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 配有-01
        :ARG0 (s5c / 头盔)
        :ARG1 (s5d / product
            :name (s5n / name :op1 "M2" :op2 "处理器")
            :possessor (s5e / company
                :name (s5n2 / name :op1 "苹果")))
        :aspect state)
    :op2 (s5f / 表示-01
        :ARG0 s5e
        :ARG1 (s5g / 减少-01
            :ARG0 (s5h / product
                :name (s5n3 / name :op1 "R1" :op2 "处理器")
                :ARG1-of (s5i / 研发-01
                    :ARG0 s5e
                    :mod (s5j / 专门)
                    :mod (s5k / 新)
                    :aspect performance))
            :ARG1 (s5l / 不适
                :temporal (s5m / 操作-01
                    :ARG0 (s5u / 用家)
                    :aspect process))
            :aspect process)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 指-02
    :ARG0 (s6b / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6c / and
        :op1 (s6d / 上市-01
            :ARG0 (s6e / 显示器
                :mod (s6f / 头戴))
            :temporal (s6g / 初
                :part-of (s6h / 明年))
            :place (s6i / country
                :name (s6n2 / name :op1 "美国"))
            :aspect process)
        :op2 (s6j / identity-91
            :ARG1 (s6k / 价格
                :possessor s6e)
            :ARG2 (s6l / monetary-quantity
                :quant 3499
                :unit (s6m / 美元))
            :aspect state))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7d / 收购-01
                :ARG1 (s7e / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7f / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7g / 市场
            :mod (s7h / 头盔
                :mod (s7i / and
                    :op1 (s7j / 现实
                        :mod (s7k / 虚拟)
                        :mod (s7m / vr))
                    :op2 (s7o / 现实
                        :mod (s7p / 增强)
                        :mod (s7r / ar)))))
        :temporal (s7s / 目前)
        :aspect state)
    :op2 (s7t / consecutive
        :op1 (s7u / 售卖-01
            :ARG0 s7c
            :ARG1 (s7v / 头盔
                :mod (s7w / 级
                    :mod (s7x / 高端))
                :ARG1-of (s7y / identity-91
                    :ARG2 (s7z / product
                        :name (s7zn / name :op1 "Quest" :op2 "Pro"))
                    :aspect state))
            :extent (s7aa / monetary-quantity
                :quant 1500
                :unit (s7ab / 美元))
            :place (s7ac / country
                :name (s7acn / name :op1 "美国"))
            :temporal (s7ad / 推出-01
                :ARG1 s7v
                :aspect performance)
            :aspect performance)
        :op2 (s7ae / 降价-01
            :ARG1 s7v
            :temporal (s7af / 其后)
            :extent (s7ag / monetary-quantity
                :quant 999
                :unit (s7ah / 美元))
            :aspect performance))
    :op3 (s7ai / 定价-01
        :ARG0 (s7aj / 产品
            :mod (s7ak / 款
                :mod (s7al / 最新))
            :ARG0-of (s7am / 针对-01
                :ARG1 (s7an / 市场
                    :mod (s7ao / 普及))
                :aspect state)
            :ARG1-of (s7ap / identity-91
                :ARG2 (s7aq / product
                    :name (s7aqn / name :op1 "Quest" :op2 "3"))
                :aspect state))
        :ARG1 (s7ar / monetary-quantity
            :quant 500
            :unit (s7as / 美元))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 下跌-01
        :ARG0 (s8c / 股价
            :possessor (s8d / company
                :name (s8n / name :op1 "苹果")))
        :source (s8e / 高位
            :ARG1-of (s8f / identity-91
                :ARG2 (s8g / monetary-quantity
                    :quant 184
                    :unit (s8h / 美元))
                :aspect state)
            :temporal (s8i / 当日))
        :temporal (s8j / 后
            :op1 (s8k / 推出-01
                :ARG1 (s8l / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8m / 报-01
        :ARG1 (s8o / monetary-quantity
            :quant 179.58
            :unit (s8p / 元))
        :temporal (s8q / 收市-01
            :temporal (s8r / date-entity
                :weekday (s8s / 星期一))
            :aspect performance)
        :aspect performance)
    :op3 (s8t / 跌-01
        :ARG0 s8c
        :ARG1 (s8u / percentage-entity :value 0.8)
        :ARG2 (s8v / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 投入-01
        :ARG0 (s9c / 巨擎
            :mod (s9d / 科技)
            :example (s9e / and
                :op1 (s9f / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g / company
                    :name (s9n2 / name :op1 "Google"))
                :op3 (s9h / 等)))
        :ARG2 (s9i / 竞逐-01
            :ARG0 s9c
            :ARG1 (s9j / 平台
                :mod (s9k / 对话)
                :mod (s9l / 智能
                    :mod (s9m / 人工)))
            :aspect activity)
        :manner (s9o / 陆续)
        :aspect activity)
    :op2 (s9p / 发布-01
        :polarity -
        :ARG0 (s9q / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9r / 产品
            :mod (s9s / 新)
            :mod (s9t / 相关))
        :place (s9u / 大会
            :topic (s9v / 开发商))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 推出-01
        :ARG0 (s10c / company
            :name (s10n / name :op1 "苹果"))
        :ARG1 (s10d / 版本
            :mod (s10e / distance-quantity
                :quant 15
                :unit (s10f / 吋))
            :part-of (s10g / product
                :name (s10n2 / name :op1 "MacBook" :op2 "Air")
                :ARG1-of (s10h / identity-91
                    :ARG2 (s10i / 电脑
                        :mod (s10j / 笔记本)
                        :mod (s10k / 个人)
                        :mod (s10l / 型
                            :mod (s10m / 轻薄)))
                    :aspect state)))
        :ord (s10o / ordinal-entity :value 1 :unit (s10p / 次))
        :subtraction (s10q / 更新-01
            :ARG1 (s10r / 操作系统
                :mod (s10s / 平台
                    :mod (s10t / 各个)))
            :mod (s10u / 年度)
            :aspect habitual)
        :aspect performance)
    :op2 (s10v / 研发-01
        :ARG0 s10c
        :ARG1 (s10w / 处理器
            :quant (s10x / 全部)
            :part-of (s10y / and
                :op1 (s10z / product
                    :name (s10n3 / name :op1 "MacBook" :op2 "Air")
                    :mod (s10aa / 新版))
                :op2 (s10ab / 产品
                    :mod (s10ac / product
                        :name (s10n4 / name :op1 "Mac"))
                    :mod (s10ad / 其他)
                    :ARG1-of (s10ae / 发布-01
                        :mod (s10af / 新)
                        :temporal (s10ag / date-entity
                            :weekday (s10ah / 星期一))
                        :aspect performance))))
        :manner (s10ai / 自主)
        :substitute (s10aj / 提供-01
            :polarity -
            :ARG0 (s10ak / company
                :name (s10n5 / name :op1 "英特尔")
                :ARG1-of (s10al / identity-91
                    :ARG2 (s10am / 制造商
                        :mod (s10an / 处理器))
                    :aspect state))
            :ARG1 s10w
            :aspect performance)
        :aspect performance)
    :op3 (s10ao / 下挫-01
        :ARG0 (s10ap / 股价
            :possessor s10ak)
        :ARG1 (s10aq / percentage-entity :value 4.6)
        :temporal (s10ar / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1j)
               (document-creation-time :before s2e)
               (s2e :contained s2a)
               (s2a :after s1b)
               (document-creation-time :overlap s3b)
               (s3b :overlap s3j)
               (s3j :overlap s3p)
               (s3p :overlap s3u)
               (document-creation-time :overlap s4b)
               (s4b :overlap s4h)
               (s4b :overlap s4k)
               (s4k :overlap s4p)
               (document-creation-time :overlap s5b)
               (s5b :overlap s5f)
               (s5f :after s5g)
               (s5g :overlap s5m)
               (s5g :after s5i)
               (document-creation-time :before s6a)
               (document-creation-time :depends-on s6h)
               (s6h :contained s6d)
               (s6a :before s6d)
               (s6d :overlap s6j)
               (document-creation-time :depends-on s7s)
               (s7s :overlap s7b)
               (document-creation-time :before s7f)
               (s7f :contained s7d)
               (s7b :before s7d)
               (document-creation-time :before s7u)
               (s7u :overlap s7ad)
               (s7u :after s7ae)
               (s7ae :overlap s7af)
               (document-creation-time :overlap s7ai)
               (document-creation-time :overlap s7y)
               (document-creation-time :overlap s7ap)
               (document-creation-time :before s8i)
               (s8i :overlap s8b)
               (s8b :after s8k)
               (document-creation-time :before s8r)
               (s8r :contained s8q)
               (s8q :overlap s8m)
               (s8m :overlap s8t)
               (document-creation-time :before s9b)
               (s9b :overlap s9i)
               (document-creation-time :before s9p)
               (document-creation-time :before s10b)
               (s10b :overlap s10v)
               (s10b :before s10q)
               (document-creation-time :before s10ag)
               (s10ag :contained s10ae)
               (s10v :overlap s10aj)
               (document-creation-time :before s10ar)
               (s10ar :contained s10ao))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1j)
            (author :full-affirmative s1h)
            (author :full-affirmative s2a)
            (author :full-affirmative s3b)
            (author :full-affirmative s3j)
            (author :full-affirmative s3p)
            (author :neutral-affirmative s3u)
            (author :neutral-affirmative s4b)
            (author :full-affirmative s4h)
            (author :neutral-affirmative s4k)
            (author :neutral-affirmative s4p)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :neutral-affirmative s5g)
            (author :full-affirmative s5i)
            (author :full-affirmative s5m)
            (author :full-affirmative s6a)
            (author :full-affirmative s6d)
            (author :full-affirmative s6j)
            (author :full-affirmative s7b)
            (author :full-affirmative s7d)
            (author :full-affirmative s7u)
            (author :full-affirmative s7y)
            (author :full-affirmative s7ad)
            (author :full-affirmative s7ae)
            (author :full-affirmative s7am)
            (author :full-affirmative s7ai)
            (author :full-affirmative s7ap)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s8k)
            (author :full-affirmative s8m)
            (author :full-affirmative s8q)
            (author :full-affirmative s8t)
            (author :full-affirmative s9b)
            (author :full-affirmative s9i)
            (author :full-negative s9p)
            (author :full-affirmative s10b)
            (author :full-affirmative s10h)
            (author :full-affirmative s10q)
            (author :full-affirmative s10v)
            (author :full-affirmative s10ae)
            (author :full-negative s10aj)
            (author :full-affirmative s10al)
            (author :full-affirmative s10ao))
    :coref ((s1c :same-entity s2b)
            (s2b :same-entity s4o)
            (s4o :same-entity s5e)
            (s5e :same-entity s6b)
            (s6b :same-entity s8d)
            (s8d :same-entity s9q)
            (s9q :same-entity s10c)
            (s1i :same-entity s2c)
            (s2c :same-entity s8l)
            (s1d :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6e)
            (s1b :same-event s8k)
            (s7v :same-entity s7z)
            (s7e :same-entity s7c)))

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
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :mod 现实; 现实 :mod 增强; and :op2 定价-01; 定价-01; 定价-01 :ARG0 company; 定价-01 :ARG1 装置; 定价-01 :ARG2 monetary-quantity; 定价-01 :aspect performance
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :timezone 时间; 时间; 时间 :mod 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :mod 4K; 4K; 荧幕 :affectee 眼睛; 配置-01 :aspect state; 配置-01 :mod 各; 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕 ... (3 more)
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 荧幕 :mod 4k; 4k; 配置-01 :affectee 眼睛; 配置-01 :aspect performance; and :op3 exist-91; exist-91; exist-91 :ARG1 正面; 显示器 :part 正面; exist-91 :ARG2 荧幕; 展示-01 :ARG0 荧幕; 用家 :part 眼部 ... (2 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01 :aspect state; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product; product; product :name name; name :op1 "Mac"; name :op2 "电脑" ... (6 more)
  you have, the gold does not: and :op1 控制-01; 控制-01 :instrument and; 控制-01 :manner 相同-01; and :op2 连线-01; 连线-01 :ARG0 头盔; 连线-01 :ARG1 电脑; 电脑; 电脑 :mod mac; mac; 电脑 :possessor company; and :op3 操作-01; 操作-01 :ARG0 头盔; 操作-01 :ARG1 电脑
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; company :possessor product; and :op2 表示-01; 表示-01; 表示-01 :ARG0 公司; 公司; 表示-01 :ARG1 减少-01; 减少-01 :ARG0 product; product; product :name name; name; name :op1 "R1"; name :op2 "处理器" ... (10 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 product; product :possessor company; and :op2 表示-02; 表示-02; 表示-02 :ARG0 company; 表示-02 :ARG1 减少-01; 减少-01 :ARG0 处理器; 处理器; 处理器 :mod r1; r1; 研发-01 :ARG1 处理器; 研发-01; 研发-01 :manner 专门 ... (6 more)
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; 上市-01 :ARG0 显示器; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 上市-01 :ARG1 显示器; 明年 :part 初; 上市-01 :aspect process; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; 价格 :possessor 显示器; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; name :op1 "VR"; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 头盔 :mod name; 头盔 :mod 高端; name; 售卖-01 :value money-quantity; money-quantity; money-quantity :quant 1500; money-quantity :unit "美元" ... (25 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; identity-91 :ARG2 vr; vr; identity-91 :ARG2 ar; ar; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01; 级 :mod 高端; identity-91 :ARG1 头盔; identity-91 ... (31 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :ARG0 股价; 跌-01 :ARG1 percentage-entity; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (5 more)
  you have, the gold does not: and; and :op1 下跌-01; 股价 :possessor company; 下跌-01 :source 高位; identity-91 :ARG1 高位; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 推出-01 :aspect performance; and :op2 报-01; 报-01 :ARG1 monetary-quantity; monetary-quantity ... (16 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01; 投入-01 :ARG0 巨擎; 投入-01 :ARG1 竞逐-01; 投入-01 :mod 陆续; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-02; 投入-02; 投入-02 :ARG0 巨擎; and; and :op3 等; 等; 投入-02 :ARG1 竞逐-01; 竞逐-01 :aspect activity; 投入-02 :manner 陆续; 投入-02 :aspect activity; and :op2 发布-01
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 版本 :unit 吋; 版本 :quant 15; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统 ... (32 more)
  you have, the gold does not: 推出-01 :ARG1 版本; 版本 :mod distance-quantity; distance-quantity; distance-quantity :quant 15; distance-quantity :unit 吋; 电脑 :part 版本; 电脑 :mod 个人; 电脑 :mod 型; 型; 型 :mod 轻薄; 轻薄; identity-91 :ARG1 电脑; identity-91; identity-91 :ARG2 product ... (32 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 表示-01(s5)); (author :full-affirmative 配有-01(s5)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 降价-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)) ... (23 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (author :full-affirmative 定价-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (推出-01(s1) :same-event 发布-01(s2)); (document-creation-time :overlap 搭载-01(s3)); (搭载-01(s3) :overlap exist-91(s3)); (exist-91(s3) :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (document-creation-time :overlap 控制-01(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (配有-01(s5) :overlap 表示-02(s5)); (表示-02(s5) :overlap 减少-01(s5)); (减少-01(s5) :overlap 操作-01(s5)); (减少-01(s5) :after 研发-01(s5)); (author :full-affirmative 表示-02(s5)); (author :full-affirmative 研发-01(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 操作-01(s5)); (company(s4) :same-entity company(s5)); (头盔(s4) :same-entity 头盔(s5)); (document-creation-time :depends-on 明年(s6)) ... (39 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强 :mod 现实; have-value-91 :ARG1 装置; have-value-91; have-value-91 :ARG2 monetary-quantity
  you have, the gold does not: and; and :op1 推出-01; 装置 :mod 现实; 现实 :mod 增强; 装置 :possessor company; identity-91 :aspect state; and :op2 定价-01; 定价-01; 定价-01 :ARG0 装置; 定价-01 :ARG1 monetary-quantity; 定价-01 :aspect performance
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :timezone 时间; 时间; 时间 :mod 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :mod 4K; 4K; 荧幕 :affectee 眼睛; 配置-01 :mod 各; 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕 ... (2 more)
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 荧幕 :mod 4k; 4k; 配置-01 :ARG2 眼睛; and :op3 exist-91; exist-91; exist-91 :ARG1 正面; 显示器 :part 正面; exist-91 :ARG2 荧幕; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect state ... (1 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01 :ARG1 传闻; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; 连线-01 :ARG1 product; 操作-01 :instrument s4x17; s4x17
  you have, the gold does not: and :op1 控制-01; 控制-01 :instrument and; 相同-01 :ARG1 控制-01; 相同-01 :ARG2 传闻; and :op2 and; 连线-01 :ARG0 头盔; 连线-01 :companion product; 操作-01 :ARG0 头盔
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; company :possessor product; 表示-01 :ARG0 公司; 公司; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 不适 :temporal 时; 时; 时 :op1 操作-01 ... (2 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 product; product :possessor company; 表示-01 :ARG0 company; 研发-01 :ARG1 product; 研发-01; 研发-01 :ARG0 company; 研发-01 :mod 专门; 研发-01 :mod 新; 研发-01 :aspect performance; 不适 :temporal 操作-01; 操作-01 :aspect process; 减少-01 :aspect process; 表示-01 :aspect performance
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 上市-01 :aspect performance; 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 明年 :part 初; 上市-01 :aspect process; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; 价格 :possessor 显示器; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; name :op1 "VR"; identity-91 :ARG1 现实; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 头盔 :mod name; 头盔 :mod 高端; name; 售卖-01 :value money-quantity; money-quantity ... (29 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod vr; vr; 现实 :mod ar; ar; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01; 级 :mod 高端; identity-91 :ARG1 头盔; identity-91 :aspect state ... (30 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元; 报-01 :temporal 收市 ... (4 more)
  you have, the gold does not: and; and :op1 下跌-01; 下跌-01 :ARG0 股价; 股价 :possessor company; 下跌-01 :source 高位; identity-91 :ARG1 高位; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; identity-91 :aspect state; 推出-01 :aspect performance; and :op2 报-01 ... (14 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 投入-01 :ARG1 竞逐-01; 投入-01 :mod 陆续; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 大会 :mod 开发商; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-01; and; and :op3 等; 等; 投入-01 :ARG2 竞逐-01; 竞逐-01 :ARG0 巨擎; 竞逐-01 :aspect activity; 投入-01 :manner 陆续; 投入-01 :aspect activity; and :op2 发布-01; 大会 :topic 开发商
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 版本 :unit 吋; 版本 :quant 15; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统 ... (25 more)
  you have, the gold does not: 推出-01 :ARG1 版本; 版本 :mod distance-quantity; distance-quantity; distance-quantity :quant 15; distance-quantity :unit 吋; product :part 版本; identity-91 :ARG1 product; identity-91; identity-91 :ARG2 电脑; 电脑 :mod 个人; 电脑 :mod 型; 型; 型 :mod 轻薄; 轻薄 ... (38 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)); (document-creation-time :before 收购-01(s7)) ... (20 more)
  you have, the gold does not: (推出-01(s1) :overlap 定价-01(s1)); (author :full-affirmative 定价-01(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :contained 发布-01(s2)); (发布-01(s2) :after 推出-01(s1)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (document-creation-time :overlap 搭载-01(s3)); (配置-01(s3) :overlap exist-91(s3)); (exist-91(s3) :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (装置(s1) :same-entity 显示器(s3)); (document-creation-time :overlap 控制-01(s4)); (控制-01(s4) :overlap 相同-01(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (配有-01(s5) :overlap 表示-01(s5)); (表示-01(s5) :after 减少-01(s5)); (减少-01(s5) :overlap 操作-01(s5)); (减少-01(s5) :after 研发-01(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)); (company(s4) :same-entity company(s5)) ... (51 more)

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
(s1a / 发布-01
    :ARG0 (s1b / government-organization
        :name (s1b2 / name :op1 "政府")
        :mod (s1c / country
            :name (s1c2 / name :op1 "中国")))
    :ARG1 (s1e / 文件
        :mod (s1g / 中央)
        :mod (s1h / 一号)
        :temporal (s1f / date-entity :year 2023)
        :ARG0-of (s1i / 强调-01
            :ARG1 (s1j / 任务
                :topic (s1k / 振兴-01
                    :ARG1 (s1l / 乡村))
                :aspect process)
            :aspect performance)
        :ARG0-of (s1m / 提及-01
            :ARG1 (s1n / 整治-01
                :ARG1 (s1o / 问题
                    :topic (s1p / 彩礼
                        :mod (s1q / 天价)
                        :mod (s1r / 农村)))
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / 发布-01
    :ARG0 (s2b / 政府
        :mod (s2c / 地方)
        :quant (s2d / 部分))
    :ARG1 (s2e / 文件
        :ARG0-of (s2f / 禁止-01
            :ARG1 (s2g / 收取-01
                :ARG1 (s2h / 彩礼
                    :mod (s2i / 天价))
                :aspect process)
            :aspect performance)
        :ARG0-of (s2j / 要求-03
            :ARG1 (s2k / 摒弃-01
                :ARG1 (s2l / 习俗
                    :mod (s2m / 这种)
                    :mod (s2n / 落后))
                :aspect process)
            :aspect performance))
    :temporal (s2o / 此前)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 带-03
    :ARG0 (s3b / 记者
        :ARG3-of (s3c / have-org-role-92
            :ARG2 (s3d / newspaper
                :name (s3e / name :op1 "维基" :op2 "新闻"))))
    :ARG1 (s3f / person
        :refer-person 2nd
        :refer-number singular)
    :ARG2 (s3g / 了解-01
        :ARG0 s3f
        :ARG1 (s3h / 情况
            :mod (s3i / 实际)
            :topic (s3j / 彩礼
                :place (s3k / country
                    :name (s3l / name :op1 "中国"))))
        :aspect process)
    :place (s3m / 专题
        :mod (s3n / 本期)
        :mod (s3o / 新闻))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a / exist-91
    :ARG1 (s4b / 民间
        :part-of (s4c / country
            :name (s4c2 / name :op1 "中国")))
    :ARG2 (s4d / 习俗
        :quant 1
        :unit (s4f / 种)
        :mod (s4v / 这种)
        :ARG1-of (s4g / 称为-01
            :ARG2 (s4h / 彩礼)
            :aspect performance)
        :ARG1-of (s4i / identity-91
            :ARG2 (s4j / 给予-01
                :ARG0 (s4k / 新郎)
                :ARG1 (s4l / or
                    :op1 (s4m / 财产
                        :quant (s4n / 一部分))
                    :op2 (s4o / 首饰))
                :ARG2 (s4p / 新娘)
                :temporal (s4q / 结婚-01
                    :ARG0 (s4r / 男女)
                    :aspect performance)
                :purpose (s4s / 作为-01
                    :ARG1 s4l
                    :ARG2 (s4t / 聘礼
                        :mod (s4u / 结婚-01
                            :aspect state))
                    :aspect state)
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / 交还-01
    :ARG1 (s5b / 彩礼)
    :ARG2 (s5c / 人
        :quant 2
        :mod (s5d / 夫妻))
    :temporal (s5e / 婚后)
    :frequency (s5g / 通常)
    :purpose (s5h / 用于-01
        :ARG1 s5b
        :ARG2 (s5i / 购置-01
            :ARG0 s5c
            :ARG1 (s5j / or
                :op1 (s5k / 家具)
                :op2 (s5l / 用品
                    :mod (s5m / 生活)))
            :aspect process)
        :aspect state)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 一样-01
        :ARG1 (s6c / 彩礼
            :mod (s6d / 地区
                :mod (s6e / 不同)))
        :polarity -
        :frequency (s6f / 通常)
        :aspect state)
    :op2 (s6g / 决定-01
        :ARG0 (s6h / 女方)
        :ARG1 (s6i / 金额)
        :temporal (s6j / 前
            :op1 (s6k / 结婚-01
                :aspect habitual))
        :manner (s6l / 视-02
            :ARG1 (s6m / 条件
                :mod (s6n / 男方))
            :aspect state)
        :aspect habitual)
    :op3 (s6o / 出现-01
        :ARG0 (s6p / 地区
            :quant (s6q / 大部分)
            :part-of (s6r / country
                :name (s6r2 / name :op1 "中国")))
        :ARG1 (s6s / 习俗
            :mod (s6t / 这种))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / but-91
    :ARG2 (s7b / have-cause-91
        :ARG1 (s7c / 困难-01
            :ARG0 (s7d / 结婚-01
                :place (s7e / country
                    :name (s7e2 / name :op1 "中国"))
                :aspect process)
            :degree intensifier
            :temporal (s7g / 来
                :op1 (s7h / 近年))
            :aspect state)
        :ARG2 (s7i / and
            :op1 (s7j / 出现-01
                :ARG0 s7e
                :ARG1 (s7k / 现象
                    :topic (s7l / 萎缩-01
                        :ARG1 (s7m / 人口)
                        :aspect process))
                :aspect state)
            :op2 (s7n / 均匀-01
                :ARG1 (s7o / 比例
                    :mod (s7p / 男女))
                :polarity -
                :aspect state))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 促使-01
        :ARG0 (s8c / 情况
            :mod (s8d / 这些))
        :ARG1 (s8e / 费用
            :mod (s8f / 彩礼))
        :ARG2 (s8g / 飙升-01
            :ARG0 s8e
            :aspect process)
        :aspect performance)
    :op2 (s8h / 达到-01
        :ARG0 (s8i / 彩礼
            :mod (s8j / 平均)
            :place (s8k / 地区
                :mod (s8l / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 14
            :unit (s8n / 万元)
            :mod (s8o / 惊人))
        :aspect performance)
    :op3 (s8p / 出现-01
        :ARG1 (s8q / 情况
            :ARG1-of (s8r / identity-91
                :ARG2 (s8s / and
                    :op1 (s8t / 要求-02
                        :ARG0 (s8u / 家属
                            :possessor (s8v / 女方))
                        :ARG1 (s8w / 男方)
                        :ARG2 (s8x / 给予-01
                            :ARG0 s8w
                            :ARG1 (s8y / 钱
                                :mod (s8z / 彩礼)
                                :quant 50
                                :unit (s8a1 / 万元)
                                :mod (s8b1 / 至少))
                            :aspect process)
                        :aspect performance)
                    :op2 (s8c1 / 拒绝-01
                        :ARG0 s8u
                        :ARG1 (s8d1 / 结婚-01
                            :ARG0 (s8e1 / 双方
                                :mod (s8f1 / 男女))
                            :aspect process)
                        :aspect performance))
                :aspect state))
        :mod (s8g1 / 甚至)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 视-02
        :ARG0 (s9c / government-organization
            :name (s9c2 / name :op1 "政府")
            :mod (s9d / country
                :name (s9d2 / name :op1 "中国")))
        :ARG1 (s9e / 彩礼)
        :ARG2 (s9f / 陋习)
        :aspect state)
    :op2 (s9g / 开始-01
        :ARG0 s9c
        :ARG1 (s9h / 治理-01
            :ARG0 s9c
            :ARG1 s9e
            :manner (s9i / 逐步)
            :aspect activity)
        :temporal (s9j / 后
            :op1 (s9k / 进入-01
                :ARG0 s9c
                :ARG1 (s9l / date-entity :year 2000)
                :aspect performance))
        :aspect performance)
    :op3 (s9m / 发布-01
        :ARG0 s9c
        :ARG1 (s9n / 文件
            :mod (s9o / 中央)
            :mod (s9p / 一号)
            :temporal (s9q / date-entity :year 2023)
            :ARG0-of (s9r / 提及-01
                :ARG1 (s9s / 整治-01
                    :ARG1 (s9t / 问题
                        :topic (s9u / 彩礼
                            :mod (s9v / 天价)
                            :mod (s9w / 农村)))
                    :aspect process)
                :aspect performance))
        :temporal (s9x / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10l / 健全-01
        :ARG1 (s10m / 体系
            :mod (s10n / 治理-01
                :ARG1 (s10o / 乡村)
                :aspect process)
            :ARG1-of (s10p / 领导-01
                :ARG0 (s10q / 党组织)
                :aspect state))
        :aspect process)
    :op2 (s10r / 加强-01
        :ARG1 (s10s / 建设-01
            :ARG1 (s10t / 文明
                :mod (s10u / 精神)
                :mod (s10v / 农村))
            :aspect process)
        :aspect process)
    :op3 (s10w / 示范-01
        :ARG0 (s10x / and
            :op1 (s10y / 党员)
            :op2 (s10z / 干部))
        :manner (s10a1 / 带头)
        :aspect process)
    :op4 (s10b1 / 开展-01
        :ARG1 (s10c1 / 治理-01
            :mod (s10d1 / 专项)
            :ARG1 (s10e1 / 问题
                :mod (s10f1 / 突出)
                :topic (s10g1 / 领域
                    :mod (s10h1 / 重点)
                    :example (s10i1 / and
                        :op1 (s10j1 / 彩礼
                            :mod (s10k1 / 高价))
                        :op2 (s10l1 / 大操大办)
                        :op3 (s10m1 / 等))))
            :aspect process)
        :manner (s10n1 / 扎实)
        :aspect process)
    :op5 (s10o1 / 推进-01
        :ARG1 (s10p1 / 改革-01
            :ARG1 (s10q1 / 习俗
                :mod (s10r1 / 丧葬)
                :mod (s10s1 / 农村))
            :aspect process)
        :aspect process)
    :source (s10b / 意见
        :ARG0 (s10c / government-organization
            :name (s10c2 / name :op1 "中共" :op2 "中央" :op3 "国务院"))
        :topic (s10d / 做好-01
            :ARG1 (s10e / 工作
                :mod (s10f / 重点)
                :topic (s10g / 推进-01
                    :manner (s10i / 全面)
                    :ARG1 (s10h / 振兴-01
                        :ARG1 (s10j / 乡村)
                        :aspect process)
                    :aspect process))
            :temporal (s10k / date-entity :year 2023)
            :aspect process)))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 发布-01
        :ARG0 (s11c / 政府
            :mod (s11d / 地方))
        :ARG1 (s11e / 文件)
        :temporal (s11f / 此前)
        :aspect performance)
    :op2 (s11g / 举行-01
        :ARG0 s11c
        :ARG1 (s11h / 活动
            :mod (s11i / 相关))
        :aspect performance)
    :op3 (s11j / 禁止-01
        :ARG0 s11c
        :ARG1 (s11k / 收取-01
            :ARG0 (s11l / 女方)
            :ARG1 (s11m / 彩礼
                :mod (s11n / 天价))
            :aspect process)
        :aspect performance)
    :op4 (s11o / 举办-01
        :ARG0 s11c
        :ARG1 (s11p / 婚礼
            :mod (s11q / 集体))
        :place (s11r / 体育馆)
        :aspect performance)
    :op5 (s11s / 要求-02
        :ARG0 s11c
        :ARG1 s11l
        :ARG2 (s11t / 签署-01
            :ARG0 s11l
            :ARG1 (s11u / 承诺书
                :mod (s11v / 公开))
            :purpose (s11w / 抵制-01
                :ARG1 (s11x / 彩礼
                    :mod (s11y / 天价))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG2 (s12b / and
        :op1 (s12c / 得到-01
            :ARG0 (s12d / 举措
                :mod (s12e / 这))
            :ARG1 (s12f / 肯定-01
                :aspect state)
            :polarity -
            :aspect performance)
        :op2 (s12g / 回复-01
            :ARG0 (s12h / 网民
                :quant (s12i / 大部分))
            :place (s12j / 下方
                :op1 (s12k / 留言
                    :mod (s12l / 相关)))
            :aspect habitual)
        :op3 (s12m / 认为-02
            :ARG0 s12h
            :ARG1 (s12n / and
                :op1 (s12o / identity-91
                    :ARG1 s12d
                    :ARG2 (s12p / 本末倒置)
                    :aspect state)
                :op2 (s12q / 须-01
                    :ARG1 (s12r / 管理-01
                        :ARG1 (s12s / 思想
                            :mod (s12t / 重男轻女)
                            :ARG1-of (s12u / 存在-01
                                :place (s12v / 民众)
                                :aspect state))
                        :temporal (s12w / 先)
                        :aspect process)
                    :aspect state))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1a)
               (s1a :overlap s1i)
               (s1a :overlap s1m)
               (s1m :before s1n)
               (s1i :overlap s1k)
               (document-creation-time :before s2a)
               (s1a :before s2a)
               (s2a :overlap s2o)
               (s2a :overlap s2f)
               (s2a :overlap s2j)
               (s2f :overlap s2g)
               (s2j :before s2k)
               (document-creation-time :overlap s3a)
               (s3a :overlap s3g)
               (document-creation-time :overlap s4a)
               (s4a :overlap s4g)
               (s4a :overlap s4i)
               (s4a :overlap s4j)
               (s4j :overlap s4q)
               (s4j :overlap s4s)
               (s4s :overlap s4u)
               (document-creation-time :overlap s5a)
               (document-creation-time :depends-on s5e)
               (s5e :overlap s5a)
               (s5a :before s5h)
               (s5h :overlap s5i)
               (document-creation-time :overlap s6b)
               (document-creation-time :overlap s6g)
               (document-creation-time :overlap s6o)
               (s6g :overlap s6j)
               (s6g :after s6k)
               (s6g :overlap s6l)
               (document-creation-time :overlap s7b)
               (document-creation-time :depends-on s7g)
               (s7g :overlap s7c)
               (s7c :overlap s7d)
               (s7c :before s7j)
               (s7j :overlap s7l)
               (s7j :overlap s7n)
               (document-creation-time :overlap s8b)
               (s8b :overlap s8g)
               (document-creation-time :overlap s8h)
               (document-creation-time :overlap s8p)
               (s8p :overlap s8r)
               (s8p :overlap s8t)
               (s8t :before s8x)
               (s8t :overlap s8c1)
               (s8c1 :overlap s8d1)
               (document-creation-time :overlap s9b)
               (document-creation-time :before s9x)
               (s9x :overlap s9m)
               (s9m :overlap s9r)
               (s9r :before s9s)
               (document-creation-time :before s9l)
               (s9l :overlap s9k)
               (s9j :before s9k)
               (s9j :overlap s9g)
               (s9g :overlap s9h)
               (document-creation-time :before s10k)
               (s10k :overlap s10d)
               (s10d :overlap s10g)
               (s10g :overlap s10h)
               (document-creation-time :overlap s10l)
               (s10l :overlap s10n)
               (s10l :overlap s10p)
               (document-creation-time :overlap s10r)
               (s10r :overlap s10s)
               (document-creation-time :overlap s10w)
               (document-creation-time :overlap s10b1)
               (s10b1 :overlap s10c1)
               (document-creation-time :overlap s10o1)
               (s10o1 :overlap s10p1)
               (document-creation-time :before s11b)
               (s9m :before s11b)
               (s11b :overlap s11f)
               (s11b :overlap s11g)
               (s11b :overlap s11j)
               (s11j :overlap s11k)
               (s11b :overlap s11o)
               (s11b :overlap s11s)
               (s11s :before s11t)
               (s11t :overlap s11w)
               (document-creation-time :before s12c)
               (s11b :after s12c)
               (s12c :overlap s12f)
               (s12c :overlap s12g)
               (s12g :overlap s12m)
               (s12m :overlap s12o)
               (s12m :overlap s12q)
               (s12q :overlap s12r)
               (s12r :overlap s12u))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1i)
            (author :full-affirmative s1k)
            (author :full-affirmative s1m)
            (author :full-affirmative s1n)
            (author :full-affirmative s2a)
            (author :full-affirmative s2f)
            (author :full-affirmative s2g)
            (author :full-affirmative s2j)
            (author :full-affirmative s2k)
            (author :full-affirmative s3a)
            (author :full-affirmative s3g)
            (author :full-affirmative s4a)
            (author :full-affirmative s4g)
            (author :full-affirmative s4i)
            (author :full-affirmative s4j)
            (author :full-affirmative s4q)
            (author :full-affirmative s4s)
            (author :full-affirmative s4u)
            (author :full-affirmative s5a)
            (author :full-affirmative s5h)
            (author :full-affirmative s5i)
            (author :full-negative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6k)
            (author :full-affirmative s6l)
            (author :full-affirmative s6o)
            (author :full-affirmative s7b)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s7j)
            (author :full-affirmative s7l)
            (author :full-negative s7n)
            (author :full-affirmative s8b)
            (author :full-affirmative s8g)
            (author :full-affirmative s8h)
            (author :full-affirmative s8p)
            (author :full-affirmative s8r)
            (author :full-affirmative s8t)
            (author :full-affirmative s8x)
            (author :full-affirmative s8c1)
            (author :full-affirmative s8d1)
            (author :full-affirmative s9b)
            (author :full-affirmative s9g)
            (author :full-affirmative s9h)
            (author :full-affirmative s9k)
            (author :full-affirmative s9m)
            (author :full-affirmative s9r)
            (author :full-affirmative s9s)
            (author :full-affirmative s10d)
            (author :full-affirmative s10g)
            (author :full-affirmative s10h)
            (author :full-affirmative s10l)
            (author :full-affirmative s10n)
            (author :full-affirmative s10p)
            (author :full-affirmative s10r)
            (author :full-affirmative s10s)
            (author :full-affirmative s10w)
            (author :full-affirmative s10b1)
            (author :full-affirmative s10c1)
            (author :full-affirmative s10o1)
            (author :full-affirmative s10p1)
            (author :full-affirmative s11b)
            (author :full-affirmative s11g)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k)
            (author :full-affirmative s11o)
            (author :full-affirmative s11s)
            (author :full-affirmative s11t)
            (author :full-affirmative s11w)
            (author :full-negative s12c)
            (author :full-negative s12f)
            (author :full-affirmative s12g)
            (author :full-affirmative s12m)
            (author :full-affirmative s12o)
            (author :full-affirmative s12q)
            (author :full-affirmative s12r)
            (author :full-affirmative s12u))
    :coref ((s1p :same-entity s2h)
            (s2h :same-entity s3j)
            (s3j :same-entity s4h)
            (s4h :same-entity s5b)
            (s5b :same-entity s6c)
            (s6c :same-entity s8f)
            (s8f :same-entity s9e)
            (s9e :same-entity s11m)
            (s1p :same-entity s9u)
            (s1b :same-entity s9c)
            (s1e :same-entity s9n)
            (s1a :same-event s9m)
            (s1m :same-event s9r)
            (s1n :same-event s9s)
            (s2l :same-entity s4d)
            (s4d :same-entity s6s)
            (s2a :same-event s11b)
            (s2f :same-event s11j)
            (s2g :same-event s11k)
            (s2j :same-event s11s)
            (s4q :same-event s6k)
            (s6k :same-event s7d)
            (s7d :same-event s8d1)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name :op1 "政府")
        :mod (s1c / country
            :name (s1n2 / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1z / 中央)
        :mod (s1y / 一号)
        :temporal (s1d2 / date-entity :year 2023)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :topic (s1s / 振兴-01
                    :ARG1 (s1x / 乡村)
                    :aspect process))
            :aspect performance)
        :ARG0-of (s1t / 提及-01
            :ARG1 (s1u / 整治-01
                :ARG1 (s1v / 问题
                    :mod (s1a / 农村)
                    :topic (s1b / 彩礼
                        :mod (s1e / 天价)))
                :aspect process)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2g / 政府
        :mod (s2h / 地方)
        :quant (s2i / 部分))
    :ARG1 (s2w / 文件
        :ARG0-of (s2j / 禁止-01
            :ARG1 (s2k / 收取-01
                :ARG1 (s2l / 彩礼
                    :mod (s2t / 天价))
                :aspect process)
            :aspect state)
        :ARG0-of (s2y / 要求-03
            :ARG1 (s2m / 摒弃-01
                :ARG1 (s2x / 习俗
                    :mod (s2z / 这种)
                    :mod (s2o / 落后))
                :aspect process)
            :aspect performance))
    :temporal (s2b / 此前)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3d / 带-01
    :ARG0 (s3r / 记者
        :ARG3-of (s3h / have-org-role-92
            :ARG2 (s3n / newspaper
                :name (s3m / name :op1 "维基" :op2 "新闻"))))
    :ARG1 (s3y / person :refer-person 2nd :refer-number singular)
    :purpose (s3l / 了解-01
        :ARG0 s3y
        :ARG1 (s3q / 情况
            :mod (s3s / 实际)
            :topic (s3b / 彩礼
                :place (s3c / country
                    :name (s3cn / name :op1 "中国"))))
        :aspect process)
    :place (s3z / 专题
        :mod (s3p / 本期)
        :mod (s3x / 新闻))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4e / exist-91
    :ARG1 (s4m / 民间
        :place (s4c / country
            :name (s4cn / name :op1 "中国")))
    :ARG2 (s4x / 习俗
        :quant 1
        :unit (s4k / 种)
        :ARG1-of (s4h / 称为-01
            :ARG2 (s4b / 彩礼)
            :aspect performance)
        :ARG1-of (s4i / identity-91
            :ARG2 (s4g / 给予-01
                :ARG0 (s4a / 新郎)
                :ARG1 (s4o / or
                    :op1 (s4p / 财产
                        :quant (s4q / 一部分))
                    :op2 (s4s / 首饰))
                :ARG2 (s4n / 新娘)
                :temporal (s4t / 结婚-01
                    :ARG0 (s4w / 男女)
                    :aspect process)
                :purpose (s4z / 作为-01
                    :ARG1 s4o
                    :ARG2 (s4l / 聘礼
                        :mod (s4y / 结婚-01
                            :aspect process))
                    :aspect state)
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5b / 彩礼)
    :ARG2 (s5f / 夫妻
        :quant 2
        :unit (s5n / 人))
    :frequency (s5t / 通常)
    :temporal (s5h / 婚后)
    :purpose (s5u / 用于-01
        :ARG1 s5b
        :ARG2 (s5g / 购置-01
            :ARG1 (s5o / or
                :op1 (s5k / 家具)
                :op2 (s5y / 用品
                    :mod (s5s / 生活)))
            :aspect process)
        :aspect process)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :ARG0 (s6b / 彩礼
            :place (s6d / 地区
                :mod (s6e / 不同)))
        :frequency (s6t / 通常)
        :polarity -
        :aspect state)
    :op2 (s6j / 决定-01
        :ARG0 (s6f / 方
            :mod (s6n / 女))
        :ARG1 (s6m / 金额)
        :reason (s6s / 视-01
            :ARG0 s6f
            :ARG1 (s6c / 条件
                :possessor (s6g / 方
                    :mod (s6o / 男)))
            :aspect state)
        :temporal (s6q / 前
            :op1 (s6k / 结婚-01
                :aspect process))
        :aspect performance)
    :op3 (s6x / 出现-01
        :ARG0 (s6r / 地区
            :quant (s6v / 大部分)
            :place (s6p / country
                :name (s6w / name :op1 "中国")))
        :ARG1 (s6u / 习俗
            :mod (s6z / 这种))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7r / have-reason-91
    :ARG1 (s7h / 困难-01
        :ARG1 (s7k / 结婚-01
            :place (s7c / country
                :name (s7cn / name :op1 "中国"))
            :aspect process)
        :degree intensifier
        :aspect state)
    :ARG2 (s7a / and
        :op1 (s7x / 出现-01
            :ARG0 s7c
            :ARG1 (s7p / 现象
                :topic (s7w / 萎缩-01
                    :ARG1 (s7q / 人口)
                    :aspect process))
            :aspect performance)
        :op2 (s7m / have-mod-91
            :ARG1 (s7l / 比例
                :mod (s7n / 男女))
            :ARG2 (s7j / 均匀)
            :polarity -
            :aspect state))
    :temporal (s7y / 来
        :op1 (s7z / 近年)))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8z / 这些))
        :ARG1 (s8f / 费用
            :mod (s8t / 彩礼))
        :ARG2 (s8x / 飙升-01
            :ARG0 s8f
            :aspect process)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8pm / 平均)
            :place (s8r / 地区
                :quant (s8u / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 14
            :unit (s8w / 万元)
            :mod (s8j / 惊人))
        :aspect performance)
    :op3 (s8e / 出现-01
        :ARG1 (s8i / 情况
            :ARG1-of (s8y / identity-91
                :ARG2 (s8k / and
                    :op1 (s8l / 要求-02
                        :ARG0 (s8h / 家属
                            :part (s8n / 方
                                :mod (s8o / 女)))
                        :ARG1 (s8b / 方
                            :mod (s8v / 男))
                        :ARG2 (s8s / 给予-01
                            :ARG0 s8b
                            :ARG1 (s8qq / 钱
                                :mod (s8cl / 彩礼)
                                :ARG1-of (s8mi / identity-91
                                    :ARG2 (s8mq / monetary-quantity
                                        :quant 50
                                        :unit (s8wy / 万元)
                                        :mod (s8zl / 至少))))
                            :aspect process)
                        :aspect performance)
                    :op2 (s8jj / 拒绝-01
                        :ARG0 s8h
                        :ARG1 (s8jh / 结婚-01
                            :ARG0 (s8sf / 双方
                                :mod (s8nv / 男女))
                            :aspect process)
                        :mod (s8fd / 否则)
                        :aspect performance))
                :aspect state))
        :mod (s8g / 甚至)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9s / 视-02
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "政府")
            :mod (s9c / country
                :name (s9cn / name :op1 "中国")))
        :ARG1 (s9b / 彩礼)
        :ARG2 (s9x / 陋习)
        :aspect state)
    :op2 (s9k / 开始-01
        :ARG0 s9g
        :ARG1 (s9z / 治理-02
            :ARG0 s9g
            :ARG1 s9b
            :manner (s9m / 逐步)
            :aspect process)
        :temporal (s9h / 后
            :op1 (s9j / 进入-01
                :ARG0 s9g
                :ARG1 (s9d / date-entity :year 2000)
                :aspect performance))
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9zz / 中央)
            :mod (s9y / 一号)
            :temporal (s9d2 / date-entity :year 2023)
            :ARG0-of (s9t / 提及-01
                :ARG1 (s9u / 整治-01
                    :ARG1 (s9v / 问题
                        :mod (s9a2 / 农村)
                        :topic (s9b2 / 彩礼
                            :mod (s9e / 天价)))
                    :aspect process)
                :aspect performance))
        :temporal (s9dd / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10y / 意见
    :possessor (s10o / government-organization
        :name (s10on / name :op1 "中共" :op2 "中央" :op3 "国务院"))
    :topic (s10t / 做好-01
        :ARG1 (s10w / 工作
            :mod (s10k / 重点)
            :topic (s10p / 推进-01
                :manner (s10q / 全面)
                :ARG1 (s10z / 振兴-01
                    :ARG1 (s10x / 乡村)
                    :aspect process)
                :aspect process)
            :temporal (s10d / date-entity :year 2023))
        :aspect process)
    :ARG1-of (s10i / identity-91
        :ARG2 (s10a / and
            :op1 (s10b / 健全-01
                :ARG1 (s10c / 体系
                    :topic (s10e / 治理-01
                        :ARG1 (s10f / 乡村)
                        :aspect process)
                    :ARG1-of (s10g / 领导-01
                        :ARG0 (s10h / 党组织)
                        :aspect state))
                :aspect process)
            :op2 (s10j / 加强-01
                :ARG1 (s10l / 建设-01
                    :ARG1 (s10m / 文明
                        :mod (s10n / 精神)
                        :mod (s10r / 农村))
                    :aspect process)
                :aspect process)
            :op3 (s10s / 示范-01
                :ARG0 (s10u / and
                    :op1 (s10v / 党员)
                    :op2 (s10aa / 干部))
                :manner (s10ab / 带头-01
                    :ARG0 s10u
                    :aspect process)
                :aspect process)
            :op4 (s10ac / 开展-01
                :ARG0 s10u
                :manner (s10ad / 扎实)
                :ARG1 (s10ae / 专项治理-00
                    :ARG1 (s10af / 问题
                        :mod (s10ag / 突出)
                        :place (s10ah / 领域
                            :mod (s10ai / 重点)
                            :example (s10aj / and
                                :op1 (s10ak / 彩礼
                                    :mod (s10al / 高价))
                                :op2 (s10am / 大操大办)
                                :op3 (s10an / 等))))
                    :aspect process)
                :aspect process)
            :op5 (s10ao / 推进-01
                :ARG1 (s10ap / 改革-01
                    :ARG1 (s10aq / 习俗
                        :mod (s10ar / 丧葬)
                        :mod (s10as / 农村))
                    :aspect process)
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / 政府
            :mod (s11h / 地方))
        :ARG1 (s11w / 文件)
        :aspect performance)
    :op2 (s11j / 举行-01
        :ARG0 s11g
        :ARG1 (s11y / 活动
            :mod (s11x / 相关))
        :aspect performance)
    :op3 (s11k / 禁止-01
        :ARG0 s11g
        :ARG1 (s11n / 收取-01
            :ARG0 (s11d / 方
                :mod (s11o / 女))
            :ARG1 (s11t / 彩礼
                :mod (s11e / 天价))
            :aspect process)
        :aspect state)
    :op4 (s11p / 举办-01
        :ARG0 s11g
        :ARG1 (s11q / 婚礼
            :mod (s11r / 集体))
        :place (s11s / 体育馆)
        :aspect performance)
    :op5 (s11u / 要求-02
        :ARG0 s11g
        :ARG1 s11d
        :ARG2 (s11v / 签署-01
            :ARG0 s11d
            :ARG1 (s11z / 承诺书
                :mod (s11i / 公开))
            :purpose (s11m / 抵制-01
                :ARG0 s11d
                :ARG1 s11t
                :aspect process)
            :aspect process)
        :aspect performance)
    :temporal (s11b / 此前))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG2 (s12a / and
        :op1 (s12d / 得到-01
            :ARG0 (s12j / 举措
                :mod (s12z / 这)
                :quant 1)
            :ARG1 (s12k / 肯定-01
                :ARG1 s12j
                :aspect performance)
            :polarity -
            :aspect performance)
        :op2 (s12m / 回复-03
            :ARG0 (s12w / 网民
                :quant (s12q / 大部分))
            :place (s12x / 下方
                :op1 (s12l / 留言
                    :mod (s12r / 相关)))
            :aspect activity)
        :op3 (s12v / 认为-01
            :ARG0 s12w
            :ARG1 (s12c / and
                :op1 (s12i / identity-91
                    :ARG1 s12j
                    :ARG2 (s12n / 本末倒置)
                    :aspect state)
                :op2 (s12o / 管理-01
                    :ARG1 (s12t / 思想
                        :mod (s12u / 重男轻女)
                        :ARG1-of (s12e / 存在-01
                            :ARG0 (s12p / 民众)
                            :aspect state))
                    :temporal (s12s / 先)
                    :aspect process))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :before s1d2)
               (s1d :contained s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1t)
               (s1t :overlap s1u)
               (s1q :overlap s1s)
               (document-creation-time :before s2b)
               (s2b :contained s2f)
               (s2f :overlap s2j)
               (s2j :overlap s2k)
               (s2f :overlap s2y)
               (s2y :overlap s2m)
               (document-creation-time :before s3d)
               (s3d :overlap s3l)
               (document-creation-time :overlap s4e)
               (s4e :overlap s4h)
               (s4e :overlap s4i)
               (s4i :overlap s4g)
               (s4g :overlap s4t)
               (s4g :overlap s4z)
               (s4g :overlap s4y)
               (document-creation-time :overlap s5j)
               (s5j :before s5h)
               (s5j :overlap s5u)
               (s5u :overlap s5g)
               (document-creation-time :overlap s6y)
               (document-creation-time :overlap s6j)
               (document-creation-time :overlap s6x)
               (s6j :overlap s6s)
               (s6j :after s6k)
               (document-creation-time :overlap s7y)
               (s7y :overlap s7h)
               (s7h :overlap s7k)
               (s7h :overlap s7x)
               (s7x :overlap s7w)
               (s7h :overlap s7m)
               (document-creation-time :before s8c)
               (s8c :overlap s8x)
               (document-creation-time :overlap s8d)
               (document-creation-time :overlap s8e)
               (s8e :overlap s8y)
               (s8e :overlap s8l)
               (s8l :after s8s)
               (s8e :overlap s8jj)
               (s8jj :overlap s8jh)
               (document-creation-time :overlap s9s)
               (document-creation-time :before s9d)
               (s9d :overlap s9j)
               (s9j :after s9k)
               (s9k :overlap s9z)
               (document-creation-time :before s9dd)
               (document-creation-time :before s9d2)
               (s9dd :overlap s9f)
               (s9f :overlap s9t)
               (s9t :overlap s9u)
               (document-creation-time :before s10d)
               (document-creation-time :overlap s10t)
               (s10t :overlap s10p)
               (s10p :overlap s10z)
               (document-creation-time :overlap s10i)
               (s10i :overlap s10b)
               (s10b :overlap s10e)
               (s10b :overlap s10g)
               (s10i :overlap s10j)
               (s10j :overlap s10l)
               (s10i :overlap s10s)
               (s10s :overlap s10ab)
               (s10i :overlap s10ac)
               (s10ac :overlap s10ae)
               (s10i :overlap s10ao)
               (s10ao :overlap s10ap)
               (document-creation-time :before s11b)
               (s11b :contained s11f)
               (s11f :overlap s11j)
               (s11f :overlap s11k)
               (s11k :overlap s11n)
               (s11f :overlap s11p)
               (s11f :overlap s11u)
               (s11u :after s11v)
               (s11v :overlap s11m)
               (document-creation-time :before s12d)
               (s12d :overlap s12k)
               (document-creation-time :before s12m)
               (s12m :overlap s12v)
               (s12v :overlap s12i)
               (s12v :overlap s12o)
               (s12o :overlap s12e))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1u)
            (author :full-affirmative s1s)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2k)
            (author :full-affirmative s2y)
            (author :full-affirmative s2m)
            (author :partial-affirmative s3d)
            (author :partial-affirmative s3l)
            (author :full-affirmative s4e)
            (author :full-affirmative s4h)
            (author :full-affirmative s4i)
            (author :full-affirmative s4g)
            (author :full-affirmative s4t)
            (author :full-affirmative s4z)
            (author :full-affirmative s4y)
            (author :full-affirmative s5j)
            (author :full-affirmative s5u)
            (author :full-affirmative s5g)
            (author :full-negative s6y)
            (author :full-affirmative s6j)
            (author :full-affirmative s6s)
            (author :full-affirmative s6k)
            (author :full-affirmative s6x)
            (author :full-affirmative s7h)
            (author :full-affirmative s7k)
            (author :full-affirmative s7x)
            (author :full-affirmative s7w)
            (author :full-negative s7m)
            (author :full-affirmative s8c)
            (author :full-affirmative s8x)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8y)
            (author :full-affirmative s8l)
            (author :full-affirmative s8s)
            (author :full-affirmative s8jj)
            (author :full-affirmative s8jh)
            (author :full-affirmative s9s)
            (author :full-affirmative s9k)
            (author :full-affirmative s9z)
            (author :full-affirmative s9j)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9u)
            (author :full-affirmative s10t)
            (author :full-affirmative s10p)
            (author :full-affirmative s10z)
            (author :full-affirmative s10i)
            (author :full-affirmative s10b)
            (author :full-affirmative s10e)
            (author :full-affirmative s10g)
            (author :full-affirmative s10j)
            (author :full-affirmative s10l)
            (author :full-affirmative s10s)
            (author :full-affirmative s10ab)
            (author :full-affirmative s10ac)
            (author :full-affirmative s10ae)
            (author :full-affirmative s10ao)
            (author :full-affirmative s10ap)
            (author :full-affirmative s11f)
            (author :full-affirmative s11j)
            (author :full-affirmative s11k)
            (author :full-affirmative s11n)
            (author :full-affirmative s11p)
            (author :full-affirmative s11u)
            (author :full-affirmative s11v)
            (author :full-affirmative s11m)
            (author :full-negative s12d)
            (author :full-affirmative s12k)
            (author :full-affirmative s12m)
            (author :full-affirmative s12v)
            (author :full-affirmative s12i)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e))
    :coref ((s1g :same-entity s9g)
            (s1w :same-entity s9w)
            (s1f :same-event s9f)
            (s1t :same-event s9t)
            (s1u :same-event s9u)
            (s1v :same-entity s9v)
            (s1b :same-entity s9b2)
            (s1b :same-entity s2l)
            (s2l :same-entity s4b)
            (s4b :same-entity s5b)
            (s5b :same-entity s6b)
            (s5b :same-entity s8t)
            (s2x :same-entity s4x)
            (s4x :same-entity s6u)
            (s2f :same-event s11f)
            (s2k :same-event s11n)
            (s2l :same-entity s11t)
            (s2g :same-entity s11g)
            (s2w :same-entity s11w)))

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
  the gold has, you do not: country :possessor government-organization; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 问题 :mod 彩礼; 整治-01 :mod 要; 要; 整治-01 :aspect performance; 提及-01 :aspect state; 发布-01 :time date-entity; 发布-01 :purpose 强调-01; 任务 :mod 振兴-01; 振兴-01 :aspect imperfective ... (1 more)
  you have, the gold does not: government-organization :mod country; 文件 :temporal date-entity; 强调-01 :ARG0 文件; 任务 :topic 振兴-01; 任务 :aspect process; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :topic 彩礼; 彩礼 :mod 农村; 整治-01 :aspect process; 提及-01 :aspect performance; 发布-01 :temporal date-entity
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state ... (8 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 禁止-01 :ARG0 文件; 收取-01 :aspect process; 禁止-01 :aspect performance; 要求-03 :ARG0 文件; 要求-03; 要求-03 :ARG1 摒弃-01; 摒弃-01 :aspect process; 要求-03 :aspect performance; 发布-01 :temporal 此前
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd"; 带-01 :mod 将 ... (4 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; have-org-role-92 :ARG3 记者; have-org-role-92; have-org-role-92 :ARG2 newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :place country; 带-03 :place 专题; 专题 :mod 本期 ... (1 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; and :op2 给予-01; 给予-01 :ARG1 新娘 ... (10 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 民间; country :part 民间; exist-91 :ARG2 习俗; 习俗 :mod 这种; 这种; 称为-01 :ARG2 彩礼; 称为-01 :aspect performance; identity-91 :ARG1 习俗; identity-91; identity-91 :ARG2 给予-01; 给予-01 :ARG1 or; or; or :op1 财产 ... (14 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品; 购置-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 人; 人; 人 :quant 2; 人 :mod 夫妻; 交还-01 :frequency 通常; 通常; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG0 人; 购置-01 :ARG1 or; or; or :op1 家具; or :op2 用品; 购置-01 :aspect process ... (1 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 彩礼 :place 地区; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :mod 也; 也; 决定-01 :aspect performance; 决定-01 :manner 视-01; 视-01; 视-01 :ARG0 女方 ... (8 more)
  you have, the gold does not: and; and :op1 一样-01; 彩礼 :mod 地区; 一样-01 :polarity -; 一样-01 :frequency 通常; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect habitual; 决定-01 :manner 视-02; 视-02; 视-02 :ARG1 条件; 条件 :mod 男方 ... (7 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 出现-01 :place country; 出现-01 :aspect performance; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country; country ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG2 have-cause-91; have-cause-91; have-cause-91 :ARG1 困难-01; 困难-01 :ARG0 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect process; 困难-01 :degree intensifier; 困难-01 :temporal 来; 困难-01 :aspect state; have-cause-91 :ARG2 and; 出现-01 :ARG0 country; 现象 :topic 萎缩-01 ... (6 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属 :mod 女方; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01; 给予-01 :ARG1 monetary-quantity; monetary-quantity; monetary-quantity :quant 50 ... (11 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect process; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 出现-01 :ARG1 情况; identity-91 :ARG1 情况; identity-91; identity-91 :ARG2 and; and; and :op1 要求-02; 要求-02; 要求-02 :ARG0 家属 ... (22 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :manner 逐步; 治理-02 :aspect activity; 发布-01 :ARG1 literature ... (12 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 government-organization; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG0 government-organization; 开始-01 :ARG1 治理-01; 治理-01; 治理-01 :ARG0 government-organization; 治理-01 :ARG1 彩礼; 治理-01 :manner 逐步 ... (23 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; and :op3 and; and :op1 带头-01; 带头-01; 带头-01 :ARG0 and; 带头-01 :ARG1 示范; 示范; 带头-01 :aspect process ... (29 more)
  you have, the gold does not: 体系 :mod 治理-01; 治理-01 :ARG1 乡村; 领导-01 :ARG1 体系; 建设-01 :ARG1 文明; 文明 :mod 农村; 建设-01 :aspect process; and :op3 示范-01; 示范-01; 示范-01 :ARG0 and; 示范-01 :manner 带头; 带头; 示范-01 :aspect process; and :op4 开展-01; 治理-01 ... (19 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person ... (6 more)
  you have, the gold does not: 发布-01 :temporal 此前; 收取-01 :ARG0 女方; 收取-01 :aspect process; 禁止-01 :aspect performance; and :op4 举办-01; 举办-01 :ARG0 政府; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 女方; 签署-01 :purpose 抵制-01; 抵制-01 :aspect process ... (2 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 举措 :quant 1; 得到-01 :ARG1 肯定; 肯定; and :op1 回复-01; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置 :aspect performance; 下方 :part 留言; 回复-01 :aspect performance ... (8 more)
  you have, the gold does not: and :op1 得到-01; 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :aspect state; and :op2 回复-01; 下方 :op1 留言; 回复-01 :aspect habitual; and :op3 认为-02; 认为-02; 认为-02 :ARG0 网民; 认为-02 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 举措 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)) ... (59 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (提及-01(s1) :before 整治-01(s1)); (强调-01(s1) :overlap 振兴-01(s1)); (发布-01(s1) :before 发布-01(s2)); (发布-01(s2) :overlap 此前(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (发布-01(s2) :overlap 要求-03(s2)); (禁止-01(s2) :overlap 收取-01(s2)); (要求-03(s2) :before 摒弃-01(s2)); (author :full-affirmative 要求-03(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (document-creation-time :overlap exist-91(s4)); (exist-91(s4) :overlap 称为-01(s4)); (exist-91(s4) :overlap identity-91(s4)); (exist-91(s4) :overlap 给予-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 作为-01(s4)); (作为-01(s4) :overlap 结婚-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative identity-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-01(s4)) ... (109 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: country :possessor government-organization; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 彩礼; 整治-01 :mod 要; 要; 整治-01 :aspect performance; 提及-01 :aspect state; 发布-01 :time date-entity; 发布-01 :purpose 强调-01; 任务 :mod 振兴-01; 振兴-01 :aspect imperfective; 强调-01 :aspect state
  you have, the gold does not: government-organization :mod country; 文件 :temporal date-entity; 强调-01 :ARG0 文件; 任务 :topic 振兴-01; 振兴-01 :aspect process; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :topic 彩礼; 整治-01 :aspect process; 提及-01 :aspect performance; 发布-01 :temporal date-entity
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; and :op3 要求-01 ... (7 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 禁止-01 :ARG0 文件; 收取-01 :aspect process; 要求-03 :ARG0 文件; 要求-03; 要求-03 :ARG1 摒弃-01; 摒弃-01 :aspect process; 要求-03 :aspect performance; 发布-01 :temporal 此前
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd"; 带-01 :mod 将; 将; 带-01 :topic 专题 ... (1 more)
  you have, the gold does not: have-org-role-92 :ARG3 记者; have-org-role-92; have-org-role-92 :ARG2 newspaper; name :op2 "新闻"; 带-01 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-01 :purpose 了解-01; 了解-01 :ARG0 person; 彩礼 :place country; 带-01 :place 专题; 专题 :mod 本期
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and; and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; and :op2 给予-01; 给予-01 :ARG1 新娘 ... (10 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; 称为-01 :ARG2 彩礼; 称为-01 :aspect performance; identity-91 :ARG1 习俗; identity-91; identity-91 :ARG2 给予-01; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰; 给予-01 :ARG2 新娘 ... (12 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品; 购置-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 夫妻; 夫妻 :quant 2; 夫妻 :unit 人; 人; 交还-01 :frequency 通常; 通常; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 or; or; or :op1 家具; or :op2 用品; 购置-01 :aspect process; 用于-01 :aspect process
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 决定-01 :ARG0 女方; 女方; 前 :op1 结婚; 结婚; 决定-01 :mod 也; 也; 决定-01 :manner 视-01; 视-01 :ARG0 女方 ... (8 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :ARG0 彩礼; 一样-01 :frequency 通常; 一样-01 :polarity -; 一样-01 :aspect state; and :op2 决定-01; 决定-01 :ARG0 方; 方; 方 :mod 女; 女; 决定-01 :reason 视-01; 视-01 :ARG0 方; 条件 :possessor 方 ... (12 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 出现-01 :place country; and :op2 均匀-01; 均匀-01; 均匀-01 :ARG1 比例; 均匀-01 :aspect state; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚 ... (11 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 困难-01; 困难-01 :ARG1 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect process; 困难-01 :degree intensifier; 困难-01 :aspect state; have-reason-91 :ARG2 and; 出现-01 :ARG0 country; 现象 :topic 萎缩-01; 萎缩-01; 萎缩-01 :ARG1 人口; 萎缩-01 :aspect process ... (8 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 家属 :mod 女方; 女方; 要求-01 :ARG1 男方; 男方; 要求-01 :ARG2 给予-01 ... (11 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect process; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; 出现-01 :ARG1 情况; identity-91 :ARG1 情况; identity-91; identity-91 :ARG2 and; and; and :op1 要求-02; 要求-02 ... (32 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :aspect activity; 发布-01 :ARG1 literature; literature; literature :name name ... (10 more)
  you have, the gold does not: and :op1 视-02; 视-02; 视-02 :ARG0 government-organization; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; and :op2 开始-01; 开始-01; 开始-01 :ARG0 government-organization; 开始-01 :ARG1 治理-02; 治理-02 :ARG0 government-organization; 治理-02 :ARG1 彩礼; 治理-02 :aspect process; 开始-01 :temporal 后 ... (21 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 建设-01 :mod 文明; 建设-01 :place 农村; and :op3 and; and :op1 带头-01; 带头-01 :ARG1 示范; 示范; and :op2 开展-01; 开展-01 :ARG0 s10a3; s10a3 ... (26 more)
  you have, the gold does not: 意见 :possessor government-organization; 意见 :topic 做好-01; 工作 :topic 推进-01; 推进-01 :manner 全面; 推进-01 :ARG1 振兴-01; 振兴-01; 振兴-01 :ARG1 乡村; 振兴-01 :aspect process; 工作 :temporal date-entity; identity-91 :ARG2 and; 体系 :topic 治理-01; 治理-01 :ARG1 乡村; 领导-01 :ARG1 体系; 建设-01 :ARG1 文明 ... (20 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 女方; 收取-01 :aspect performance; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person; person ... (8 more)
  you have, the gold does not: 收取-01 :ARG0 方; 方; 方 :mod 女; 女; 收取-01 :aspect process; and :op4 举办-01; 举办-01 :ARG0 政府; and :op5 要求-02; 要求-02; 要求-02 :ARG0 政府; 要求-02 :ARG1 方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 方; 签署-01 :purpose 抵制-01 ... (4 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 得到-01 :ARG1 肯定; 肯定; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措; 本末倒置 :aspect performance; 回复-01 :place 下方 ... (9 more)
  you have, the gold does not: and :op1 得到-01; 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :ARG1 举措; 肯定-01 :aspect performance; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect activity; and :op3 认为-01; 认为-01; 认为-01 :ARG0 网民 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (author :full-affirmative 了解-01(s3)); (author :full-affirmative 带-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)); (document-creation-time :before 出现-01(s6)) ... (57 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :contained 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (强调-01(s1) :overlap 振兴-01(s1)); (document-creation-time :before 此前(s2)); (此前(s2) :contained 发布-01(s2)); (发布-01(s2) :overlap 禁止-01(s2)); (禁止-01(s2) :overlap 收取-01(s2)); (发布-01(s2) :overlap 要求-03(s2)); (要求-03(s2) :overlap 摒弃-01(s2)); (author :full-affirmative 要求-03(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :before 带-01(s3)); (author :partial-affirmative 带-01(s3)); (document-creation-time :overlap exist-91(s4)); (exist-91(s4) :overlap 称为-01(s4)); (exist-91(s4) :overlap identity-91(s4)); (identity-91(s4) :overlap 给予-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (给予-01(s4) :overlap 作为-01(s4)); (给予-01(s4) :overlap 结婚-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative identity-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-01(s4)); (author :full-affirmative 结婚-01(s4)); (彩礼(s2) :same-entity 彩礼(s4)) ... (99 more)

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
            :name (s1n1 / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1e2 / event
                    :name (s1n2 / name :op1 "DSE"))
                :aspect state))
        :temporal (s1d / date-entity :year 2023 :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n3 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant 1
            :unit (s1u1 / 位)
            :ARG0-of (s1p1 / 参加-01
                :ARG1 s1e
                :frequency 2
                :aspect performance)
            :ARG1-of (s1i3 / identity-91
                :ARG2 (s1r / 维基人)
                :aspect state))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1g / 大-01
                :ARG0 (s1y / 压力
                    :topic (s1c2 / 重考-00
                        :ARG0 s1c
                        :ARG1 s1e
                        :aspect performance)
                    :possessor s1c)
                :degree intensifier
                :aspect state)
            :ARG2 (s1h / 坚定-01
                :ARG1 (s1m / 目标
                    :possessor s1c
                    :topic (s1ka / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1x / university
                            :name (s1n4 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect process))
                :degree intensifier
                :temporal (s1sui / 随着
                    :op1 (s1t / 推移-00
                        :ARG1 (s1ti / 时间)
                        :aspect process))
                :aspect process))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n1 / name :op1 "阿耀")
        :mod (s2h / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / and
        :op1 (s2f / 发挥-01
            :ARG0 s2a
            :ARG1 (s2k / 科 :quant 1)
            :manner (s2sc / 失常)
            :place (s2e / event
                :name (s2n3 / name :op1 "DSE")
                :temporal (s2q / 去年))
            :aspect performance)
        :op2 (s2r / 入读-01
            :ARG0 s2a
            :ARG1 (s2u1 / university
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2a
                    :aspect state))
            :polarity -
            :aspect process)
        :op3 (s2r2 / 入读-01
            :ARG0 s2a
            :ARG1 (s2z / 专业
                :quant 1
                :unit (s2un / 个)
                :part-of (s2u2 / university
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2g / 感兴趣-01
                    :ARG0 s2a
                    :polarity -
                    :aspect state))
            :aspect performance)
        :op4 (s2t / 感到-01
            :ARG0 s2a
            :ARG1 (s2p / 痛苦-01
                :ARG0 s2a
                :degree intensifier
                :aspect state)
            :reason (s2th / thing :refer-person 3rd :refer-number singular)
            :aspect state)
        :op5 (s2d / 下定-01
            :ARG0 s2a
            :ARG1 (s2j / 决心)
            :purpose (s2cc / consecutive
                :op1 (s2tu / 退学-01
                    :ARG0 s2a
                    :aspect process)
                :op2 (s2kk / 重考-00
                    :ARG0 s2a
                    :ARG1 (s2e2 / event
                        :name (s2n6 / name :op1 "DSE"))
                    :aspect process))
            :temporal (s2m / temporal-quantity
                :quant 1
                :unit (s2y / 月)
                :temporal (s2af / 后
                    :op1 (s2ru / 入学-01
                        :ARG0 s2a
                        :aspect performance)))
            :temporal (s2l / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3h / have-reason-91
    :ARG1 (s3j / 加入-01
        :ARG0 (s3a / individual-person
            :name (s3n1 / name :op1 "阿耀"))
        :ARG1 (s3q / 队伍
            :mod (s3k / 考生
                :mod (s3e / event
                    :name (s3n2 / name :op1 "DSE"))))
        :manner (s3cx / 重新)
        :temporal (s3d / date-entity
            :year 2022
            :month 10
            :mod (s3tu / 退-01
                :ARG1 (s3sq / 暑气)
                :polarity -
                :aspect state))
        :aspect performance)
    :ARG2 (s3z / 直言-01
        :ARG0 s3a
        :ARG1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / 这)
                :ARG2 (s3dd / 决定-01
                    :quant 1
                    :unit (s3u / 个)
                    :mod (s3pk / 痛苦)
                    :aspect performance)
                :aspect state)
            :ARG2 (s3r / 让-02
                :ARG0 (s3du / 读-01
                    :ARG0 s3a
                    :ARG1 (s3zy / 专业
                        :ARG1-of (s3x1 / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :place (s3xx / 学校
                        :ARG1-of (s3x2 / 喜欢-01
                            :ARG0 s3a
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :ARG1 s3a
                :ARG2 (s3p / 痛苦-01
                    :ARG0 s3a
                    :degree intensifier
                    :aspect state)
                :aspect state))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4c / and
    :op1 (s4b / 表示-01
        :ARG0 (s4a / individual-person
            :name (s4n1 / name :op1 "阿耀"))
        :ARG1 (s4bb / but-91
            :ARG1 (s4ga / and
                :op1 (s4g1 / 鼓励-01
                    :ARG0 (s4p / 人
                        :quant (s4m / 许多)
                        :ARG1-of (s4i / identity-91
                            :ARG2 (s4o / or
                                :op1 (s4t1 / 同学
                                    :place (s4u1 / university
                                        :name (s4n2 / name :op1 "城大")))
                                :op2 (s4py / 朋友
                                    :place (s4u2 / university
                                        :name (s4n3 / name :op1 "中大"))))
                            :aspect state))
                    :ARG1 s4a
                    :degree intensifier
                    :aspect performance)
                :op2 (s4g2 / 支持-01
                    :ARG0 s4p
                    :ARG1 s4a
                    :degree intensifier
                    :aspect performance))
            :ARG2 (s4fe / 感到-01
                :ARG0 (s4te / 老师
                    :quant (s4ym / 一些)
                    :temporal (s4sd / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4cd / and
                    :op1 (s4cu / 错愕-00
                        :ARG0 s4te
                        :aspect state)
                    :op2 (s4bj / 不解-01
                        :ARG0 s4te
                        :aspect state))
                :temporal (s4tw / 听闻-01
                    :ARG0 s4te
                    :ARG1 (s4ss / 此事)
                    :aspect performance)
                :aspect state))
        :temporal (s4tb / 提到-01
            :ARG0 s4a
            :ARG1 (s4rr / 原因
                :topic (s4jc / 坚持-01
                    :ARG0 s4a
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4a
        :reason (s4th / thing :refer-person 3rd :refer-number singular)
        :ARG1 (s4hw / 好玩-00
            :ARG0 (s4y / 游戏
                :mod (s4z / 这场)
                :mod (s4rs / 人生))
            :condition (s4hv / have-91
                :ARG1 s4y
                :ARG2 (s4dq / 大起大落)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5r / 染疫-00
        :ARG0 (s5p / individual-person
            :name (s5n1 / name :op1 "阿耀"))
        :temporal (s5d / 底
            :part-of (s5dd / date-entity :year 2022))
        :cause (s5z / 震荡-00
            :ARG1 (s5y / 疫情
                :mod (s5c / covid-19))
            :manner (s5f / 反复)
            :aspect activity)
        :aspect performance)
    :op2 (s5du / 渡过-01
        :ARG0 s5p
        :ARG1 (s5s / 圣诞)
        :place (s5k / facility
            :name (s5n2 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5p
        :ARG1 (s5w / 温书-00
            :ARG0 s5p
            :aspect activity)
        :temporal (s5ri / 仍然)
        :condition (s5h / have-91
            :ARG1 s5p
            :ARG2 (s5jn / 胶囊
                :mod (s5lh / 连花清瘟)
                :mod (s5zy / 只有))
            :aspect state)
        :aspect activity)
    :op4 (s5kf / 康复-01
        :ARG0 s5p
        :temporal (s5q / 前
            :op1 (s5y2 / date-entity :year 2023 :month 1 :day 1))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-01
        :ARG0 (s6p / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s6h / have-org-role-91
                :ARG2 (s6o / organization
                    :name (s6n1 / name :op1 "维基百科"))
                :ARG3 (s6b / 编者)
                :aspect state))
        :ARG1 (s6g / 工作
            :topic s6o)
        :polarity -
        :purpose (s6hj / 缓解-01
            :ARG0 s6p
            :ARG1 (s6y / 压力)
            :aspect process)
        :aspect performance)
    :op2 (s6w / 完成-01
        :ARG0 s6p
        :ARG0-of (s6c / 成功-01
            :aspect state)
        :ARG1 (s6j / 计划-01
            :ARG0 s6p
            :mod (s6m / 目标)
            :topic (s6z / 专题
                :mod (s6co / country
                    :name (s6n2 / name :op1 "美国")))
            :aspect process)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7w / 完成-01
        :ARG0 (s7p / individual-person
            :name (s7n1 / name :op1 "阿耀"))
        :ARG1 (s7c / and
            :op1 (s7f1 / 分卷
                :mod (s7d1 / dse)
                :topic (s7s / 数学)
                :quant (s7q1 / 所有)
                :temporal (s7b1 / between
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :mod (s7d2 / dse)
                :topic (s7h / 化学)
                :quant (s7q2 / 所有)
                :temporal (s7b2 / between
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :mod (s7d3 / dse)
                :topic (s7e / 英文)
                :quant (s7q3 / 所有)
                :temporal (s7b3 / between
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7ch / 初
            :part-of (s7mo / date-entity :year 2023 :month 4))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7p
        :ARG1 (s7t / 试题
            :mod (s7m / 模拟)
            :quant (s7da / 大量))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n1 / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 事
                :mod (s8k / 坏)
                :quant 1
                :unit (s8u / 件))
            :polarity -
            :frequency (s8yo / 有时)
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8y
            :ARG1 (s8p / 人
                :quant 1
                :unit (s8g / 个))
            :purpose (s8c / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8p
                    :ARG1 (s8l / 力
                        :quant (s8q / 所有)
                        :possessor s8p)
                    :aspect process)
                :op2 (s8bf / 爆发-01
                    :ARG0 s8p
                    :ARG1 (s8x / 小宇宙
                        :possessor s8p)
                    :aspect process))
            :aspect habitual))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1d)
               (s1d :overlap s1k)
               (document-creation-time :before s1v)
               (s1v :overlap s1z)
               (s1v :before s1p1)
               (s1z :overlap s1g)
               (s1z :overlap s1h)
               (s1g :overlap s1c2)
               (s1h :overlap s1t)
               (s1h :after s1ka)
               (s1v :overlap s1i3)
               (document-creation-time :depends-on s2q)
               (document-creation-time :before s2b)
               (s2b :before s2f)
               (s2q :contained s2f)
               (s2f :after s2r)
               (s2r :after s2r2)
               (s2r2 :after s2t)
               (s2t :overlap s2p)
               (s2r2 :overlap s2g)
               (s2r :overlap s2x)
               (s2t :after s2d)
               (s2d :after s2tu)
               (s2tu :after s2kk)
               (s2d :before s2ru)
               (document-creation-time :before s3d)
               (s3d :overlap s3j)
               (s3d :overlap s3tu)
               (document-creation-time :before s3z)
               (s3z :overlap s3i)
               (s3i :overlap s3dd)
               (s3z :overlap s3r)
               (s3r :overlap s3du)
               (s3r :overlap s3p)
               (s3du :overlap s3x1)
               (s3du :overlap s3x2)
               (document-creation-time :before s4b)
               (s4b :overlap s4tb)
               (s4tb :overlap s4jc)
               (s4b :before s4g1)
               (s4g1 :overlap s4g2)
               (s4b :before s4fe)
               (s4fe :overlap s4cu)
               (s4cu :overlap s4bj)
               (s4fe :overlap s4tw)
               (document-creation-time :before s4b2)
               (s4b2 :before s4hw)
               (s4hw :overlap s4hv)
               (document-creation-time :before s5dd)
               (s5dd :overlap s5r)
               (s5r :overlap s5z)
               (s5r :after s5du)
               (s5du :overlap s5j)
               (s5j :overlap s5w)
               (s5j :overlap s5h)
               (document-creation-time :before s5y2)
               (s5y2 :before s5kf)
               (s5j :after s5kf)
               (document-creation-time :before s6l)
               (s6l :overlap s6hj)
               (s6l :overlap s6h)
               (s6l :overlap s6w)
               (s6w :overlap s6j)
               (document-creation-time :before s7mo)
               (s7mo :contained s7w)
               (s7w :overlap s7z)
               (document-creation-time :before s7y1)
               (document-creation-time :before s7y2)
               (document-creation-time :before s7y3)
               (document-creation-time :before s7y4)
               (document-creation-time :before s7y5)
               (document-creation-time :before s7y6)
               (document-creation-time :before s8b)
               (s8b :overlap s8i)
               (s8i :overlap s8t)
               (s8t :overlap s8f)
               (s8t :overlap s8bf))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1p1)
            (author :full-affirmative s1z)
            (author :full-affirmative s1g)
            (author :full-affirmative s1c2)
            (author :full-affirmative s1h)
            (author :full-affirmative s1ka)
            (author :full-affirmative s1t)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i3)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :partial-negative s2r)
            (author :full-affirmative s2x)
            (author :full-affirmative s2r2)
            (author :full-negative s2g)
            (author :full-affirmative s2t)
            (author :full-affirmative s2p)
            (author :full-affirmative s2d)
            (author :full-affirmative s2tu)
            (author :full-affirmative s2kk)
            (author :full-affirmative s2ru)
            (author :full-affirmative s3j)
            (author :full-negative s3tu)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3dd)
            (author :full-affirmative s3r)
            (author :full-affirmative s3du)
            (author :full-negative s3x1)
            (author :full-negative s3x2)
            (author :full-affirmative s3p)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g1)
            (author :full-affirmative s4g2)
            (author :full-affirmative s4i)
            (author :full-affirmative s4fe)
            (author :full-affirmative s4cu)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4tw)
            (author :full-affirmative s4tb)
            (author :full-affirmative s4jc)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4hw)
            (author :full-affirmative s4hv)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5du)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5h)
            (author :full-affirmative s5kf)
            (author :full-negative s6l)
            (author :full-affirmative s6hj)
            (author :full-affirmative s6h)
            (author :full-affirmative s6w)
            (author :full-affirmative s6c)
            (author :full-affirmative s6j)
            (author :full-affirmative s7w)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bf))
    :coref ((s1c :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1x :same-entity s2u1)
            (s2u1 :same-entity s4u2)
            (s2u2 :same-entity s4u1)
            (s1c2 :same-event s2kk)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1e2 / event
                    :name (s1n2 / name :op1 "DSE"))
                :aspect state))
        :temporal (s1d / date-entity :year 2023 :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n3 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1p / 考生
            :quant 1
            :unit (s1u1 / 位)
            :ARG0-of (s1c / 参加-01
                :ARG1 s1e2
                :frequency 2
                :aspect performance)
            :ARG1-of (s1i2 / identity-91
                :ARG2 (s1x / 维基人)
                :aspect state))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1p
        :ARG1 (s1u / but-91
            :ARG1 (s1b / 大-01
                :ARG0 (s1y / 压力
                    :possessor s1p
                    :topic (s1r / 重考-00
                        :ARG0 s1p
                        :ARG1 s1e2
                        :aspect activity))
                :degree intensifier
                :aspect state)
            :ARG2 (s1j / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1p
                    :ARG1-of (s1i3 / identity-91
                        :ARG2 (s1g / 考入-01
                            :ARG0 s1p
                            :ARG1 (s1h / university
                                :name (s1n4 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                            :aspect process)
                        :aspect state))
                :temporal (s1s / 随着
                    :op1 (s1t / 推移-00
                        :ARG1 (s1ti / 时间)
                        :aspect process))
                :degree intensifier
                :aspect state))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2p / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2h / 化名))
    :ARG2 (s2w / newspaper
        :name (s2wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2a / and
        :op1 (s2f / 发挥-01
            :ARG0 s2p
            :ARG1 (s2s / 科 :quant 1)
            :manner (s2m / 失常)
            :place (s2d / event
                :name (s2dn / name :op1 "DSE"))
            :temporal (s2y / 去年)
            :aspect performance)
        :op2 (s2i1 / 入读-01
            :ARG0 s2p
            :ARG1 (s2u / university
                :name (s2un / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2p
                    :aspect state))
            :polarity -
            :aspect performance)
        :op3 (s2i2 / 入读-01
            :ARG0 s2p
            :ARG1 (s2z / 专业
                :quant 1
                :unit (s2u1 / 个)
                :part (s2c / university
                    :name (s2cn / name :op1 "城大"))
                :ARG1-of (s2g / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :aspect state))
            :aspect performance)
        :op4 (s2t / 感到-01
            :ARG0 s2p
            :ARG1 (s2k / 痛苦-01
                :ARG0 s2p
                :degree intensifier
                :aspect state)
            :cause (s2th / thing :refer-person 3rd :refer-number singular)
            :aspect state)
        :op5 (s2e / 下定-01
            :ARG0 s2p
            :ARG1 (s2q / 退学-01
                :ARG0 s2p
                :purpose (s2r / 重考-00
                    :ARG0 s2p
                    :ARG1 (s2d2 / event
                        :name (s2dn2 / name :op1 "DSE"))
                    :aspect process)
                :aspect process)
            :temporal (s2tq / temporal-quantity
                :quant 1
                :unit (s2mo / 月)
                :temporal (s2af / 后
                    :op1 (s2ru / 入学-01
                        :ARG0 s2p
                        :aspect performance)))
            :temporal (s2l / 最后)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3z / 直言-01
    :ARG0 (s3p / individual-person
        :name (s3n / name :op1 "阿耀"))
    :ARG1 (s3a / and
        :op1 (s3i / identity-91
            :ARG1 (s3th / thing :refer-person 3rd :refer-number singular)
            :ARG2 (s3d / 决定
                :mod (s3m / 痛苦)
                :quant 1
                :unit (s3u1 / 个))
            :aspect state)
        :op2 (s3u / but-91
            :ARG2 (s3l / 让-02
                :ARG0 (s3rd / 读-01
                    :ARG0 s3p
                    :ARG1 (s3zy / 专业
                        :ARG1-of (s3x2 / 喜欢-01
                            :ARG0 s3p
                            :polarity -
                            :aspect state))
                    :place (s3xs / 学校
                        :ARG1-of (s3x1 / 喜欢-01
                            :ARG0 s3p
                            :polarity -
                            :aspect state))
                    :aspect activity)
                :ARG1 s3p
                :ARG2 (s3k / 痛苦-01
                    :ARG0 s3p
                    :aspect state)
                :degree intensifier
                :aspect state))
        :op3 (s3j / 加入-01
            :ARG0 s3p
            :ARG1 (s3q / 队伍
                :mod (s3ks / 考生
                    :mod (s3dse / dse)))
            :manner (s3rx / 重新)
            :temporal (s3mo / date-entity :year 2022 :month 10)
            :reason s3l
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 表示-01
        :ARG0 (s4p / individual-person
            :name (s4n / name :op1 "阿耀"))
        :ARG1 (s4u / but-91
            :ARG1 (s4v / 给-01
                :ARG0 (s4r / 人
                    :quant (s4q / 许多)
                    :example (s4c / and
                        :op1 (s4tx / 同学
                            :place (s4un / university
                                :name (s4unn / name :op1 "城大")))
                        :op2 (s4py / 朋友
                            :place (s4um / university
                                :name (s4umn / name :op1 "中大")))))
                :ARG1 (s4e / and
                    :op1 (s4e1 / 鼓励-01
                        :ARG0 s4r
                        :ARG1 s4p
                        :degree intensifier
                        :aspect performance)
                    :op2 (s4e2 / 支持-01
                        :ARG0 s4r
                        :ARG1 s4p
                        :aspect performance))
                :ARG2 s4p
                :aspect performance)
            :ARG2 (s4w / 感到-01
                :ARG0 (s4l / 老师
                    :quant (s4q2 / 一些)
                    :mod (s4sc / 时代
                        :mod (s4ms / 中学)))
                :ARG1 (s4d / and
                    :op1 (s4d1 / 错愕-00
                        :ARG0 s4l
                        :aspect state)
                    :op2 (s4d2 / 不解-01
                        :ARG0 s4l
                        :aspect state))
                :temporal (s4h / 听闻-01
                    :ARG0 s4l
                    :ARG1 (s4s / 事 :mod (s4th / 此))
                    :aspect performance)
                :aspect state))
        :temporal (s4t / 提到-01
            :ARG0 s4p
            :ARG1 (s4y / 原因
                :topic (s4g / 坚持-01
                    :ARG0 s4p
                    :aspect activity))
            :aspect performance)
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4p
        :ARG1 (s4f / 好玩-00
            :ARG0 (s4y2 / 游戏
                :mod (s4z / 这场)
                :topic (s4rs / 人生))
            :condition (s4x / have-91
                :ARG1 s4y2
                :ARG2 (s4dd / 大起大落)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5r / 染疫-00
        :ARG0 (s5p / individual-person
            :name (s5n / name :op1 "阿耀"))
        :temporal (s5b / 底
            :part-of (s5d / date-entity :year 2022))
        :reason (s5z / 震荡-00
            :ARG1 (s5e / 疫情
                :mod (s5c / covid-19))
            :manner (s5f / 反复)
            :aspect process)
        :aspect performance)
    :op2 (s5v / 渡过-01
        :ARG0 s5p
        :ARG1 (s5x / 圣诞)
        :place (s5y / facility
            :name (s5n2 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :aspect performance)
    :op3 (s5k / 坚持-01
        :ARG0 s5p
        :ARG1 (s5w / 温书-00
            :ARG0 s5p
            :aspect activity)
        :manner (s5q / 情况
            :mod (s5o / 只有)
            :topic (s5j / 胶囊
                :mod (s5l / 连花清瘟)))
        :aspect activity)
    :op4 (s5h / 康复-01
        :ARG0 s5p
        :temporal (s5t / 前
            :op1 (s5y2 / date-entity :year 2023 :month 1 :day 1))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-01
        :ARG0 (s6p / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG1-of (s6r / have-org-role-92
                :ARG2 (s6w / organization
                    :name (s6wn / name :op1 "维基百科"))
                :ARG3 (s6b / 编者)
                :aspect state))
        :ARG1 (s6g / 工作
            :place s6w)
        :polarity -
        :extent (s6e / 一点)
        :purpose (s6h / 缓解-01
            :ARG0 s6p
            :ARG1 (s6y / 压力)
            :aspect process)
        :aspect performance)
    :op2 (s6c / 完成-01
        :ARG0 s6p
        :ARG1 (s6j / 计划
            :mod (s6m / 目标)
            :topic (s6z / 专题
                :mod (s6u / country
                    :name (s6un / name :op1 "美国")))
            :possessor s6p)
        :ARG0-of (s6s / 成功-01
            :aspect state)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 完成-01
        :ARG0 (s7p / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7l / and
            :op1 (s7f1 / 分卷
                :quant (s7q1 / 所有)
                :mod (s7m1 / 数学)
                :mod (s7e1 / dse)
                :duration (s7j1 / 间
                    :op1 (s7y1 / date-entity :year 1980)
                    :op2 (s7y2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7q2 / 所有)
                :mod (s7m2 / 化学)
                :mod (s7e2 / dse)
                :duration (s7j2 / 间
                    :op1 (s7y3 / date-entity :year 1984)
                    :op2 (s7y4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7q3 / 所有)
                :mod (s7m3 / 英文)
                :mod (s7e3 / dse)
                :duration (s7j3 / 间
                    :op1 (s7y5 / date-entity :year 2012)
                    :op2 (s7y6 / date-entity :year 2022))))
        :temporal (s7i / 初
            :part-of (s7d / date-entity :year 2023 :month 4))
        :aspect performance)
    :op2 (s7m / 做-01
        :ARG0 s7p
        :ARG1 (s7s / 试题
            :quant (s7q / 大量)
            :mod (s7mo / 模拟))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8p / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8wn / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8r / have-reason-91
        :ARG1 (s8i / identity-91
            :ARG1 (s8y / 压力)
            :ARG2 (s8s / 事
                :mod (s8k / 坏)
                :quant 1
                :unit (s8u / 件))
            :polarity -
            :frequency (s8f / 有时)
            :aspect state)
        :ARG2 (s8t / 推动-01
            :ARG0 s8y
            :ARG1 (s8m / 人
                :quant 1
                :unit (s8u2 / 个))
            :purpose (s8a / and
                :op1 (s8a1 / 发挥-01
                    :ARG0 s8m
                    :ARG1 (s8l / 力
                        :quant (s8q / 所有)
                        :possessor s8m)
                    :aspect process)
                :op2 (s8a2 / 爆发-01
                    :ARG0 s8m
                    :ARG1 (s8x / 小宇宙
                        :possessor s8m)
                    :aspect process))
            :aspect habitual))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1d)
               (s1d :overlap s1k)
               (document-creation-time :before s1v)
               (s1v :overlap s1z)
               (s1v :before s1c)
               (s1z :overlap s1b)
               (s1z :overlap s1j)
               (s1j :overlap s1g)
               (s1j :overlap s1t)
               (s1b :overlap s1r)
               (document-creation-time :before s2y)
               (s2y :overlap s2f)
               (document-creation-time :before s2b)
               (s2b :before s2f)
               (s2f :after s2i1)
               (s2f :after s2i2)
               (s2i1 :overlap s2x)
               (s2i2 :overlap s2g)
               (s2i2 :after s2t)
               (s2t :overlap s2k)
               (s2t :after s2ru)
               (s2ru :after s2e)
               (s2e :after s2q)
               (s2q :after s2r)
               (document-creation-time :before s3mo)
               (s3mo :overlap s3j)
               (document-creation-time :before s3z)
               (s3z :before s3j)
               (s3z :overlap s3i)
               (s3z :overlap s3l)
               (s3l :overlap s3rd)
               (s3l :overlap s3k)
               (s3rd :overlap s3x1)
               (s3rd :overlap s3x2)
               (document-creation-time :before s4b)
               (s4b :overlap s4t)
               (s4t :overlap s4g)
               (s4b :before s4v)
               (s4v :overlap s4e1)
               (s4v :overlap s4e2)
               (s4v :overlap s4w)
               (s4w :overlap s4h)
               (s4w :overlap s4d1)
               (s4w :overlap s4d2)
               (document-creation-time :before s4b2)
               (s4b2 :overlap s4f)
               (s4f :overlap s4x)
               (document-creation-time :before s5d)
               (s5d :overlap s5r)
               (s5r :overlap s5z)
               (s5r :after s5v)
               (s5v :overlap s5k)
               (s5k :overlap s5w)
               (document-creation-time :before s5y2)
               (s5y2 :before s5h)
               (document-creation-time :before s6l)
               (s6l :overlap s6h)
               (s6l :overlap s6c)
               (s6c :overlap s6s)
               (document-creation-time :before s7d)
               (s7d :overlap s7c)
               (s7c :overlap s7m)
               (document-creation-time :before s7y1)
               (document-creation-time :before s7y2)
               (document-creation-time :before s7y3)
               (document-creation-time :before s7y4)
               (document-creation-time :before s7y5)
               (document-creation-time :before s7y6)
               (document-creation-time :before s8b)
               (s8b :overlap s8i)
               (s8b :overlap s8t)
               (s8t :overlap s8a1)
               (s8t :overlap s8a2))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1c)
            (author :full-affirmative s1z)
            (author :full-affirmative s1b)
            (author :full-affirmative s1r)
            (author :full-affirmative s1j)
            (author :full-affirmative s1g)
            (author :full-affirmative s1t)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2i1)
            (author :full-affirmative s2x)
            (author :full-affirmative s2i2)
            (author :full-negative s2g)
            (author :full-affirmative s2t)
            (author :full-affirmative s2k)
            (author :full-affirmative s2e)
            (author :full-affirmative s2q)
            (author :full-affirmative s2r)
            (author :full-affirmative s2ru)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3l)
            (author :full-affirmative s3rd)
            (author :full-negative s3x1)
            (author :full-negative s3x2)
            (author :full-affirmative s3k)
            (author :full-affirmative s3j)
            (author :full-affirmative s4b)
            (author :full-affirmative s4t)
            (author :full-affirmative s4g)
            (author :full-affirmative s4v)
            (author :full-affirmative s4e1)
            (author :full-affirmative s4e2)
            (author :full-affirmative s4w)
            (author :full-affirmative s4h)
            (author :full-affirmative s4d1)
            (author :full-affirmative s4d2)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4f)
            (author :full-affirmative s4x)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5v)
            (author :full-affirmative s5k)
            (author :full-affirmative s5w)
            (author :full-affirmative s5h)
            (author :full-negative s6l)
            (author :full-affirmative s6h)
            (author :full-affirmative s6c)
            (author :full-affirmative s6s)
            (author :full-affirmative s6r)
            (author :full-affirmative s7c)
            (author :full-affirmative s7m)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8a1)
            (author :full-affirmative s8a2))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1e2 :same-entity s2d2)
            (s1r :same-event s2r)
            (s1h :same-entity s2u)
            (s2u :same-entity s4um)
            (s2c :same-entity s4un)
            (s1y :same-entity s6y)
            (s6y :same-entity s8y)
            (s2e :same-event s3j)))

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
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人 ... (35 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; identity-91 :ARG1 event; identity-91; identity-91 :ARG2 event; event; event :name name; identity-91 :aspect state; 开考-00 :temporal date-entity; date-entity :year 2023 ... (38 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG0 person; 入读-01 :ARG2 university ... (35 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 科; 发挥-01 :place event; event; event :name name; event :temporal 去年; 入读-01 :ARG0 individual-person; 入读-01 :ARG1 university; 希望-01 :ARG1 university; 希望-01 ... (47 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive; consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; 这 :refer-number singular; identity-91 :ARG2 决定; 决定; 决定 :quant 一; 一; 决定 :unit 个; 痛苦-01 :cause 决定 ... (22 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 加入-01; 加入-01 :ARG0 individual-person; individual-person; individual-person :name name; 考生 :mod event; event; event :name name; name; name :op1 "DSE"; 加入-01 :manner 重新; 重新; 加入-01 :temporal date-entity; date-entity ... (29 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01; 给-01 :ARG0 and; and :op1 同学; and :op2 朋友; 给-01 :ARG1 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; 莫大 ... (38 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 but-91; but-91 :ARG1 and; and :op1 鼓励-01; 鼓励-01; 鼓励-01 :ARG0 人; 人; 人 :quant 许多; 许多; identity-91 :ARG1 人; identity-91 :ARG2 or ... (57 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization ... (32 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal 底; 底; date-entity :part 底; date-entity; date-entity :year 2022; 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 震荡-00 :manner 反复; 震荡-00 :aspect activity; and :op2 渡过-01; 渡过-01 :ARG0 individual-person; 渡过-01 :ARG1 圣诞 ... (26 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 一点; 完成-01 :ARG0 他; 完成-01 :ARG1 计划; 计划 ... (8 more)
  you have, the gold does not: 落下-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; name :op1 "维基百科"; have-org-role-91 :ARG3 编者; have-org-role-91 :aspect state; 工作 :topic organization; 落下-01 :polarity - ... (14 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年 ... (26 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :mod dse; dse; 分卷 :topic 数学; 分卷 :quant 所有; 分卷 :temporal between; between; between :op1 date-entity; date-entity; date-entity :year 1980; between :op2 date-entity ... (35 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (17 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :mod 坏; 坏; 事 :quant 1; 事 :unit 件; identity-91 :polarity -; identity-91 :frequency 有时 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-negative 入读-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)) ... (25 more)
  you have, the gold does not: (document-creation-time :overlap date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (访问-01(s1) :before 参加-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (大-01(s1) :overlap 重考-00(s1)); (坚定-01(s1) :overlap 推移-00(s1)); (坚定-01(s1) :after 考入-01(s1)); (访问-01(s1) :overlap identity-91(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative 推移-00(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :depends-on 去年(s2)); (去年(s2) :contained 发挥-01(s2)); (发挥-01(s2) :after 入读-01(s2)); (入读-01(s2) :after 入读-01(s2)); (入读-01(s2) :after 感到-01(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (入读-01(s2) :overlap 感兴趣-01(s2)); (入读-01(s2) :overlap 希望-01(s2)); (感到-01(s2) :after 下定-01(s2)); (下定-01(s2) :after 退学-01(s2)); (退学-01(s2) :after 重考-00(s2)) ... (97 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人 ... (34 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; identity-91 :ARG1 event; identity-91; identity-91 :ARG2 event; event; event :name name; identity-91 :aspect state; 开考-00 :temporal date-entity; date-entity :year 2023 ... (40 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; 入读-01 :op1 have-cause-91; have-cause-91; 入读-01 :ARG0 person; 入读-01 :ARG2 university ... (33 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 发挥-01 :ARG0 individual-person; 发挥-01 :ARG1 科; 发挥-01 :place event; event; event :name name; 发挥-01 :temporal 去年; 入读-01 :ARG0 individual-person; 入读-01 :ARG1 university; 希望-01 :ARG1 university; 希望-01 ... (41 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: consecutive; consecutive :op1 but-91; but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01 ... (24 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 and; and; and :op1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 决定 :mod 痛苦; 痛苦; 决定 :quant 1; identity-91 :aspect state ... (24 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 鼓励; 鼓励; 鼓励 :mod 莫大; 莫大; and :op2 支持; 支持; 给-01 :ARG2 他; 他 ... (32 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 许多; 人 :example and; and :op1 鼓励-01; 鼓励-01; 鼓励-01 :ARG0 人 ... (50 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and :op1 consecutive; consecutive; consecutive :op1 染疫-00; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; consecutive :op2 渡过-01; 渡过-01 :ARG1 festival; festival; festival :name name; name :op1 "圣诞"; 渡过-01 :place government-organization; government-organization ... (34 more)
  you have, the gold does not: and :op1 染疫-00; 染疫-00 :temporal 底; 底; date-entity :part 底; date-entity; date-entity :year 2022; 染疫-00 :reason 震荡-00; 震荡-00; 震荡-00 :ARG1 疫情; 震荡-00 :manner 反复; 震荡-00 :aspect process; and :op2 渡过-01; 渡过-01 :ARG0 individual-person; 渡过-01 :ARG1 圣诞 ... (24 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 完成-01 :ARG0 他; 完成-01 :manner 成功; 成功; and :temporal 同时 ... (3 more)
  you have, the gold does not: 落下-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 organization; organization; organization :name name; name :op1 "维基百科"; have-org-role-92 :ARG3 编者; have-org-role-92 :aspect state; 工作 :place organization; 落下-01 :polarity - ... (10 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年 ... (23 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :mod dse; dse; 分卷 :duration 间; 间; 间 :op1 date-entity; date-entity; date-entity :year 1980; 间 :op2 date-entity; date-entity ... (32 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (17 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 identity-91; identity-91 :ARG2 事; 事; 事 :mod 坏; 坏; 事 :quant 1; 事 :unit 件; identity-91 :polarity -; identity-91 :frequency 有时 ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-affirmative 喜欢-01(s3)); (author :full-negative 退-01(s3)); (author :full-negative 退-01(s3)); (document-creation-time :depends-on 好玩-01(s4)) ... (23 more)
  you have, the gold does not: (document-creation-time :overlap date-entity(s1)); (date-entity(s1) :overlap 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (访问-01(s1) :before 参加-01(s1)); (直言-01(s1) :overlap 大-01(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (坚定-01(s1) :overlap 考入-01(s1)); (坚定-01(s1) :overlap 推移-00(s1)); (大-01(s1) :overlap 重考-00(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative 大-01(s1)); (author :full-affirmative 重考-00(s1)); (author :full-affirmative 推移-00(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 去年(s2)); (去年(s2) :overlap 发挥-01(s2)); (发挥-01(s2) :after 入读-01(s2)); (发挥-01(s2) :after 入读-01(s2)); (入读-01(s2) :overlap 希望-01(s2)); (入读-01(s2) :overlap 感兴趣-01(s2)); (入读-01(s2) :after 感到-01(s2)); (感到-01(s2) :overlap 痛苦-01(s2)); (感到-01(s2) :after 入学-01(s2)); (入学-01(s2) :after 下定-01(s2)); (下定-01(s2) :after 退学-01(s2)) ... (92 more)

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
