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

- These notes come from Chinese (zh) text: news (including a wiki article on the Manchester Arena bombing), wiki entries (including one about a tabloid newspaper and the rumours it spread), biographies, video games, TV shows and TV stations, a TV episode (plot summary, production, reception), reality-show season summaries (天桥 骄子), plot summaries, coins and products, tech, religion, history and culture (memorial archways), disasters and weather, war (Gaza, Myanmar) and education policy. The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure.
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
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(美元)`.
    - Exception: an English gloss in brackets after a term becomes a lowercase hyphenated concept through identity-91: 去冲突 地带 （ deconflicted zone ） → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`. An English title after a book title → a second named book: 《 谁 是 博士 》 （ Who Is the Doctor ） → `(book :name (name "谁" "是" "博士") :ARG1-of (identity-91 :ARG2 (book :name (name "Who" "Is" "the" "Doctor"))))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → `(牌坊 :mod (贞孝) :mod (节烈))`, but 贞孝节烈 牌坊 → `(牌坊 :mod (贞孝节烈))`.
    - 贞节 旌表 制度 → `(制度 :mod (旌表 :mod (贞节)))`.
    - 奇闻 轶事 → two nodes `(and (奇闻) (轶事))`.
    - Never glue tokens together. Not 贞孝节烈 from 贞孝 节烈, not 收费电视 from 收费 电视, not 有线电视 from 有线 电视, not 全国政协 from 全国 政协, not 文化大革命 from 文化 大革命, not 爱国主义 from 爱国 主义, not 时间领主 from 时间 领主 (→ `(领主 :mod (时间))`), not 恐怖主义 from 恐怖 主义 (→ `(主义 :mod (恐怖))`), not 近年来 from 近年 来 (→ `(来 :op1 (近年))`).
      - Exceptions, gold: 总括 而言 → one node `总括而言`; 袭击 案 → `袭击案`.
    - Never split a single token: 第一夫人, 黑帮, 常客, 关键字, 突发事件 are one node each (not 夫人 with have-degree-91 for 第一, and not 帮 :mod 黑).
      - Exception, gold: 这时 → `(时 :mod (这))`. 此时 stays one node. 多国 → `(国 :quant (多))`; 反恐 → `(反-01 :ARG1 (恐))`; 轻伤 者 → `(者 :ARG0-of (轻伤-01))`.
  - A named person is `individual-person`. `person` is only for 我们/我/你, for 他们, and for a counted, unnamed "人" in a list (遇难者 中 1 人 … → `(person :quant 1 …)`).
- **Modal triples. This is the most frequent error, in every document:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person variable first.
    - Both runs of the TV-episode document wrote dozens of triples like `(s10c :full-affirmative s10f)`, and the runs of the Manchester news did it again (`(s7a :full-affirmative s7d)`, `(s13i :full-negative s13k)`). All of these are wrong. The gold has `(author :full-affirmative X)` (or `(author :full-negative X)`) for every one of them.
  - **Never use `:unspecified`.** The complements of 试图, 企图, 打算, 协助, 令, 让, 要求, 诱使, 决定, 决议, 利用, 计划 and the purposes all take `(author :full-affirmative X)`.
  - **Every event node gets its own modal triple, not only the root or the `and` node.** In the Manchester news, run 2 gave triples only to the sentence roots (and to `and`/`consecutive` nodes) and lost hundreds of triples. Every predicate in the graph needs a triple: relative clauses (收费-01, 播放-01, 袭击-01 in 袭击者, 死-01 in 死者, 受害-01), purposes, complements, identity-91, have-mod-91, have-rel-role/org-role nodes and event nouns. Never give a modal triple to `and`, `consecutive` or `but-91`; give it to their ops.
  - The gold writes `(author :full-affirmative X)` even for:
    - the content of 宣布, 指出, 称, 指, 认为, 表示, 坚持, 写道, 写下, 告知, 深信 and 报告, also when a character in a plot says or thinks it, and also when the author presents it as fact;
    - the complements of 须, 要求, 计划, 允许, 申请, 致力于, 开始, 希望, 呼吁, 愿意, and of purposes.
  - A future event announced inside reported content (告诉 X 戴立克 将会 发动 袭击) → `(author :partial-affirmative 发动-01)`.
  - **Rumour and second-hand reports → `(author :partial-affirmative X)` for the reported events:**
    - the content of X 引用 报导 , 据传, 传, 据 X 报导, 据 照片 显示, and a dubious source's 称/声称;
    - this applies to every event inside that content, including relative clauses and purposes;
    - the reporting verbs themselves (引用-01, 报导-01) stay `full-affirmative`.
  - The content of 怀疑 (X 怀疑 在 叙利亚 策划 袭击 …) and of 可能 → `(author :neutral-affirmative X)` for each content event; 怀疑-01 itself is full-affirmative.
  - An event with `:polarity -` takes `(author :full-negative X)`. 不能 接受 → `neutral-negative`.
  - **不太 / 不 太 + verb (他 不 太 满意 这集) → no `:polarity -` and no 太 node: `(author :partial-negative 满意-01)`.** 不太可能 → `neutral-negative`. 无法/难以 → `partial-negative`.
  - 能/可以/可/可能/似乎 → `neutral-affirmative`. Write no `:mod (可)` node: 冠军 设计师 可 得到 X → `(author :neutral-affirmative 得到-01)`, and the same for the 获得 joined to it.
    - 可 追溯, 可 于 全国 … 接收 and 可 清楚 地 看到 are neutral-affirmative.
    - The gold once wrote 认为 可 通过 谈判 化解 as `(可-02 :ARG0 (化解-01 …))`.
    - 可能 is a modal, not a predicate node over its clause: 幕后 的 操作者 可能 是 民主党 → `(identity-91 …)` with `(author :neutral-affirmative identity-91)`. Never write 可能-01.
- **`:quote` (from the content to the reporting event): it depends on the genre.**
  - **News article about an incident (the Manchester bombing document):** the gold put `:quote <reporting verb>` on the events of the content of 声称, 表示, 称, 告诉, 宣布, 写道, 声明 and 报道 称, also inside a quotation in 「 」 or “ ”. It points to the reporting verb, even when the content is a noun phrase (称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” → `:quote` on 袭击-01).
  - Report-heavy tabloid texts that retell what papers claimed (报导, 宣称, 指, 称, 声称) are handled the same way. There `:quote` points to the speech verb itself (报导-01, 宣称-01, 指-02, 称-02), never to 引用-01.
  - A direct quotation in “ ” after 写道 or 说: 临时 裁决 中 写道 ： “ A ， 而是 B ” → `(写道-01 :ARG1 (and-but :op1 A :op2 B :quote s9x) :ARG2 (裁决-01 :mod (临时)))`.
  - The biography, reality-show, Gaza and TV-episode gold had no `:quote` at all, even for 称, 认为, 指, 表示, 告诉, 直言 and 写下 “ … ”. There the content is just a numbered argument (写下 感慨 ： “ … ” → `(感慨 :ARG1-of (identity-91 :ARG2 content))`).
- **Coreference:**
  - Link the document's main topic entity across sentences, including 该台, 该刊, 该 周报, 该 X, 本季, 这集, 其 and pronouns that refer to it. In a biography, chain every mention of the person (name, 他, implicit subjects) from sentence to sentence. The gold of the TV-station and archway documents linked the station or archway in almost every sentence, often each mention to the first one: `(s1x :same-entity s3x8)`.
    - **News about one incident:** chain every mention of the incident as `:same-event`: 爆炸, 事发, 事件, 袭击, 爆炸案, 案发, 此一 事件, 为此. Also chain the attacker (袭击者, his name, 他), his family, the concert (演唱会 = the named tour show), the arena or stadium (体育场, 竞技场), the city, the singer, the clubs and the police. The gold had about 90 coref triples for 60 sentences; the runs had 25–35.
    - Season summary: the show in sentence 1 = every later 本季; chain the 设计师 group, the 评审们, recurring named people (海蒂·克隆, 提姆·冈恩, Michelle), the magazine, the sponsors and the cities from sentence to sentence.
    - Plot summary: chain every character (博士, 琼斯, 格拉斯, the 戴立克 group and the pronouns 他们/他 for them), the recurring places and objects (帝国大厦, 胡佛 村, 接收器, 天台), and 这集 = the episode named in sentence 1.
    - Also link recurring secondary referents: the source paper (大纪元 时报) from report to report, NASA, the photo, the airplane, 柯林顿, a news item and its later 该 新闻/此 新闻.
  - Link repeated events: 申请 … 申请 获批 → `:same-event`; 改组 … 改组 后 → `:same-event`; 通过 (a law) … 宣布 通过 → `:same-event`; 为此 / 此 → `:same-event` with the event it refers to.
  - A family member mentioned again with a wider term → `:subset-of` (弟兄 → 弟弟; 父母 → 父亲). A general class → a specific member of it → `:subset-of`.
  - Skip incidental entities that recur only by name.
  - **Never link a node to itself and never link inside one sentence.** Run 2 again wrote `(s7g :same-entity s7g)` and `(s11x :same-entity s11h)`. Inside one sentence, use the same variable instead.
  - Never link name nodes, and never link adverbs or modifiers (run 2 wrote `(同样 :subset-of 本季)`).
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
  - **在 X 时 / 当 X 时**: write X directly as `:temporal X` (在 发表 文章 时 → `:temporal (发表-01 …)`; 在 爆炸 时 → `:temporal (爆炸-01)`), with no 时 node. 2000 年 总统大选 时 → `:temporal` of the election.
  - **"X 临近 尾声 ， Y 发生" → Y is the root with `:temporal (临近-01 :ARG0 X :ARG1 (尾声))`**, not an `and` of two clauses.
  - **在 X 的 同时 , Y → `(have-temporal-91 :ARG1 Y :ARG2 X)`**, never but-91.
  - **A span "X 至 Y 间" → `:duration (间 :op1 X :op2 Y)`; 在 X 至 Y 间 → `:duration (between :op1 X :op2 Y)`.** Write no 至 node inside a span. 小学 三 、 四年级 时 → `:temporal (between :op1 … :op2 …)`.
  - 2022 年 年底 → `(底 :part-of (date-entity :year 2022))`. 1930 年代 → `:era 1930`. 20 世纪 30 年代 → `(date-entity :century 20 :decade 30)`.
  - **A duration written with a unit noun is a temporal-quantity**: 数十 秒钟 → `(temporal-quantity :quant (数十) :unit (秒钟))`; 一天 的 时间 → `(时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))`, never `(时间 :quant 1 :unit (天))`. 案发 数 小时 内 → `(内 :op1 (temporal-quantity :quant (数) :unit (小时)))`. 短暂 拥有 → `:duration (短暂)`. 只用 了 3 天 → `:duration (temporal-quantity :quant 3 :unit (天) :mod (只))`.
  - **Ages:** 13 岁 的 于海 → `:age (temporal-quantity :quant 13 :unit (岁))`; the news gold also wrote a bare `:age 22`. 未满 15 岁 → `(满-02 :ARG0 person :ARG1 (temporal-quantity :quant 15 :unit (岁)) :polarity -)`.
  - Frequency: 每天 两次 → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`. A plain 每天 → `:frequency (每天)`. 救 了 X 一把 → `:frequency (rate-entity-91 :ARG1 1)`.
  - **N 次 on one event (连续 3 次 空袭) → `:frequency 3` on the event**, with `:manner (连续)`.
  - Ordinals:
    - The Nth occurrence (第三次 袭击, 第 2 次 机会) → `:ord (ordinal-entity :value 3 :unit (次))`.
    - First times and batches: 首批 返校生 → `(返校生 :unit (批 :ord (首)))`. An event done 首次/初次 → `:ord (ordinal-entity :value 1 :unit (次))`. 首名 人类 → `(人类 :ord (ordinal-entity :value 1 :unit (名)))`. 首个 X → `(X :ord (ordinal-entity :value 1 :unit (个)))`. 首任 主席 → `(主席 :mod (首任))`.
    - 名列 第 7 → `(名列-01 :ARG1 (ordinal-entity :value 7))`.
  - **Seasons and "the last one":**
    - 天桥 骄子 第十一季 → `(show :name (name "天桥" "骄子") :ord (ordinal-entity :value 11 :unit (季)))`. The ordinal is never a name op.
    - 本季 最后 一场 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`. Never `have-degree-91` with 后/最 for 最后.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.**
  - Use `-00` only when the lookup says "Not in PropBank", or when the gold list below gives `-00`.
  - **The gold list overrides the lookup.** Both runs wrote 制伏-01 and 诱使-01 although 制伏-00 and 诱使-00 are on the list, and earlier runs wrote 接触-01 although 接触-00 is on it (the news gold wrote 接触-01; both are accepted).
  - Do not swap in a longer, shorter or different word:
    - 成 → 成-01 (not 成为-01); 当上 → 当上-01 (not 成为-01).
    - 到 → 到-01 (not 来到-01); 走到 → 走到-01 (not 来到-01 with 走).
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
    - 遭到-01 (ARG0 the sufferer, ARG1 the event): 遭到 冲击 → `(遭到-01 :ARG0 X :ARG1 (冲击-01 :ARG1 X))`, with the cause as `:cause`.
    - 用于-01 (ARG1 the thing used, ARG2 the use). 用以-01 (ARG0 the thing, ARG1 the use). 用作-01 (ARG1 the thing, ARG2 the use): 用作 拍摄 电视广告 的 礼服 → `(礼服 :ARG1-of (用作-01 :ARG2 (拍摄-01 …)))`.
    - 简称-01 (ARG1 the full name, ARG2 the short form): （ 简称 UNRWA ） → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
    - 离-02 (ARG0 the thing, ARG1 the reference point, ARG2 the distance).
    - 运-02 (ARG1 the thing, ARG2 the destination).
    - 混-03 (sneak in): `(混-03 :ARG0 person :place place)`.
    - 作为-02 (ARG0 the thing, ARG1 the role): 将 粮食 作为 武器 → `(作为-02 :ARG0 (粮食) :ARG1 (武器))`. Use 作为-01 for 以 X 作为 Y: `(作为-01 :ARG1 X :ARG2 Y :purpose (设计-01 …))`. 捐出 X 作为 基金 → `(X :ARG1-of (作为-01 :ARG2 (基金)))`.
    - 位于 as a relative modifier → `(Y :ARG0-of (位于-01 :ARG1 place))` (位于 卡迪夫 的 布特 公园). 地处 → 地处-01 the same way.
    - **设/设于 (set up, located at) → `设-01` (ARG1 the thing, ARG3 the place)**: 总部 设于 列治文 → `(设-01 :ARG1 (总部) :ARG3 (city …))`. **设在 → `设在-01` (ARG0 the agent, ARG1 the thing, ARG2 the place)**: 把 背景 设在 酒吧 内 → `(设在-01 :ARG0 雷娜 :ARG1 (背景) :ARG2 (内 :op1 (酒吧)))`. Use 设有-01 only when 设有 is written. 不设 X 版 → 设-01 with `:polarity -`.
    - 售予 → `售-01` (ARG0 the seller, ARG1 the thing, ARG2 the buyer).
    - 批予 → `(批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient))`.
    - 启播 (not in PropBank) → `(启-01 :ARG1 (播-01))`.
    - 放 上 → 放上-01. 放到 → 放到-01. 掉 往 / 调往 → 调往-01 (ARG1 the thing, ARG2 the destination).
    - 无意 X → `(无意-01 :ARG0 agent :ARG1 X)`, not X with `:polarity -`.
    - 告吹-00 and 考查-00 (gold).
    - 收费 as a modifier is an event: 收费 电视台 → `(电视台 :mod (收费-01))`. Likewise 竞赛 节目 → `(节目 :mod (竞赛-01))`.
    - 诉-00, 相隔-00, 隔-00, 穿着-00, 葬-00 (gold).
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
      - 分为 → 分-01 (ARG0 the divider, ARG1 the thing divided, ARG2 the parts).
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
  - **须/要 (must) is a node: `(须-01 :ARG0 subject :ARG1 event :aspect state)`.** Both runs dropped it in every rule sentence (每位 设计师 须 以 纽约 为 灵感 ， 设计 … → `(须-01 :ARG0 (设计师 …) :ARG1 (为-02 :ARG0 (city "纽约") :ARG1 (灵感) :purpose (设计-01 …)))`). 必须 → 必须-01. 会 (will) gets no node.
  - 转型/改组 为 Y (从 X) → `转型-01`/`改组-01` with `:end-state Y` and `:source X`, as the gold writes it.
  - Result complements:
    - 合成 为 Y → `(合成-01 :ARG0 X :ARG1 thing :result Y)`.
    - 改造 成 Y → `(改造-01 :ARG1 thing :ARG2 Y)`.
    - 击致 昏倒 → `(击-01 :ARG0 (闪电) :ARG1 X :result (昏倒-01 …))`.
  - Recorded sense from an earlier document: 结合-01 for a union of a couple, with ARG1 the partners.
  - **Event nouns that have an entry are events, with an aspect:** 空袭-01, 袭击-01, 援助-01, 救援-01, 行动-01 (展开 行动 → `(展开-01 :ARG1 (行动-01 :ARG0 警方))`), 裁决-01, 分析-01, 道歉-01, 调查-01, 改革-01, 广播-01, 专访-01, 报导-01, 呼唤-01, 诅咒-01, 注意-01 (引起 X 注意 → `(引起-01 :ARG1 (注意-01 :ARG0 X))`), 声明-01 (发表 声明 → `(发表-01 :ARG1 (声明-01 :ARG0 X :ARG1 content))`), 同情-01, 慰问-01, 哀悼-01, 默哀-01, 庇护-01, 追思-01, 计划-01, 巡回-01, 演出-01, 非议-01. Do not write them as bare entity nouns.
    - Exception: the biography gold kept 体检, 政审, 通知 and 考核 as plain nouns when they are objects (通过 体检 → `:ARG1 (体检)`). The TV-episode gold also kept 评价, 袭击 (一场 袭击) and 指令 as plain nouns; the news gold wrote 宣布 事件 为 恐怖 袭击 as `(宣布-01 :ARG1 (事件) :ARG2 (袭击 :mod (恐怖)))`.
  - Light verb 进行 + an event noun → the event noun is the predicate: 进行 改革 → `(改革-01 :ARG1 company)`; 进行 过 秘密 检查 → `(检查-01 … :manner (秘密))`. Never write a 进行-01 head. Exception: 挑战赛 以 队制 形式 进行 → `进行-04` (aspect performance).
  - Progressive 正/正在 → no node; give the event `:aspect activity`.
  - **A four-character idiom is one predicate:** 不战而降-01, 行之有效-01, 脱颖而出-01 (ARG1 the contest: 在 考核 中 脱颖而出 → `:ARG1 (考核)`), 全军覆没-01, 硕果仅存-01 (硕果仅存 的 一台 → `(台 :quant 1 :ARG0-of (硕果仅存-01))`), 退而求其次-01, 大打折扣-01, 幸免于难-01, 舍身取命-00 (written 舍身 取命), 格格不入-01, 前所未有 (as a modifier).
    - **不 敌 → 不敌-01**, never 敌-01 with `:polarity -`.
    - Idiom adjectives used as attributes (荒诞不经 的 内容, 骇人听闻 的 恐怖 袭击, 我行我素 的 官员) → `:mod (荒诞不经)`. 不约而同 → `:manner`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 运回-01, 走到-01, 带到-01, 逃到-01, 掳走-01.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 接触, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失.
  - When a compound has no entry, use its verb part: 获批 → `批-01`; 跌至 → `跌-01`; 轻触 → `(触-01 :manner (轻))`.
- **Serial verbs: a motion or means verb followed by a second verb is the head, and the second verb is its `:purpose`. Do not drop the first verb.**
  - 到 山东 招生 → `(到-01 :ARG0 X :ARG1 (province "山东") :purpose (招生-01 :ARG0 X))`.
  - 赴 国外 担任 评委 → `(赴-01 :ARG1 (国外) :purpose (担任-01 …))`.
  - 带队 在 … 演出 → `(带队-01 :purpose (演出-01 :place …))`.
  - 利用 别人 休息 的 时间 练习 X → `(利用-01 :ARG1 (时间 …) :purpose (练习-01 …))`. But 利用 遥控 炸药 破门 进入 房屋 → `(consecutive (破-02 :ARG0 警察 :ARG1 (门) :instrument (炸药 :mod (遥控-01))) (进入-01 …))`, with no 利用 node.
  - 运用 X 的 预算 设计 Y → `(运用-01 :ARG1 (预算 …) :purpose (设计-01 …))`.
  - 前往 X 汲取 灵感 设计 Y → `(前往-01 :purpose (and (汲取-01 …) (设计-01 …)))`.
  - 进入 白宫 引诱 布什 → `(进入-01 :ARG1 building :purpose (引诱-01 …))`.
  - 为 国歌 立法 → `(立法-01 :affectee (国歌))`.
  - 派出 X 试图 杀掉 Y → `(派出-01 :ARG1 X :ARG1 (试图-01 :ARG0 X :ARG1 (杀掉-01 …)))` in the gold; keep 试图.
  - News gold: 护送 59 人 到 医院 → `(护送-01 :ARG1 (人 :quant 59) :ARG2 (到-01 :ARG0 人 :ARG1 (医院 …)))`; 常 去 X 礼拜 → `(and (去-01 …) (礼拜-00 …))`; 派遣 X 赶往 现场 → `(派遣-01 :ARG1 X :ARG2 (赶往-01 …))`.
- **Names:** every token of the name, and every punctuation mark inside it, is its own `:opN`. Never merge tokens (红 新月 会 → `"红" "新月" "会"`, not "新月会"; 美丽 佳人 杂志 → `"美丽" "佳人" "杂志"`).
  - The middle dot is its own op when it is a separate token: 何塞 · 安德烈斯 → `"何塞" "·" "安德烈斯"`. A name written as one token (海蒂·克隆) stays one op.
  - Quotation marks “ ” and 「 」 around an ordinary name are not ops (but the news gold kept “ ” in “ 危险 女人 ” 巡回 演唱会, written as `show`).
    - **Exception: a quoted article headline after 一篇/新闻 is a `publication` whose name is every token, the 「 」 included.** Do not analyse the headline's content: 一篇 「 苏联 复制 一万个 希特勒 」 → `(publication :name (name "「" "苏联" "复制" "一万个" "希特勒" "」") :quant 1 :unit (篇))`.
    - 该刊 的 一篇 新闻 「 … 」 → `(新闻 :ARG1-of (identity-91 :ARG2 (publication …)))`.
  - Book-title marks 《 》:
    - Drop them by default: TV episodes, series, books, films, review media and newspapers in a biography (《 IGN 》 → `"IGN"`; 《 影音 俱乐部 》 → `"影音" "俱乐部"`; 《 解放军报 》 → `"解放军报"`).
    - Keep them in the tabloid-type text about newspapers (《 世界 新闻 周报 》 → `"《" "世界" "新闻" "周报" "》"`), in news (《 纽约时报 》 → `"《" "纽约时报" "》"`) and in the earlier lists of game and TV-program names.
  - A title right after a surname and used as the name is part of the name: 三井 镇长 → `"三井" "镇长"`; 葛培理 牧师 → `"葛培理" "牧师"`.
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
  - A name followed by its generic head noun: the head noun is an op (Mac 电脑, M2 处理器, 哈伯 望远镜 → `(product :name (name "哈伯" "望远镜"))`, 百老汇 剧院 → `(theater :name (name "百老汇" "剧院"))`, 千禧 球场 → `(sports-facility "千禧" "球场")`, 西北 救护车 服务 → `(organization "西北" "救护车" "服务")`). 一辆 2013年 型 Lexus GS 汽车 → `(vehicle :name (name "Lexus" "GS" "汽车") :mod (型 :temporal (date-entity :year 2013)) :quant 1 :unit (辆))`.
  - A storm with its category noun: 风暴 海葵 → `(natural-disaster :name (name "海葵") :ARG1-of (identity-91 :ARG2 (风暴)))`.
  - A quoted term for a command, stage, mode or phenomenon is not a name: 「 对话 」 指令 → `(指令 :purpose (对话-01))`. A quoted ordinary phrase is annotated as plain words.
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
  - Fictional peoples (戴 立克) → `ethnic-group` with name "戴" "立克". 戴 立克 人 → `(人 :mod (ethnic-group …))`. The time machine TARDIS → `ship`.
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
  - Religion and publications: 梵蒂冈 → country. 天主教 → religious-organization; a named mosque (迪玆伯里 清真寺) → religious-organization. 天文台 → organization. 维基 新闻, 厦门 晚报, 解放军报 and 中国 艺术 报 → newspaper; 音乐 周报, 美丽佳人 and DVD Talk → magazine. Twitter/推特 → `cultural-artifact`.
    - An issue of a magazine: 2013 年 5 月 号 美丽佳人 美国版 的 封面 → `(封面 :part (magazine :name (name "美丽佳人" "美国版") :time (date-entity :year 2013 :month 5)))`.
  - Companies (苹果, Meta, 英特尔, 微软, Google, 惠普公司, 欧莱雅, 美国 媒体 公司) → company. Devices → product. Diseases (艾滋) → `disease`.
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
    - 真凶 X → `(X :ARG1-of (identity-91 :ARG2 (真凶)))`; 人道主义 组织 世界 中央 厨房 → identity-91 to `(组织 :mod (人道主义))`; 超级 名模 海蒂·克隆 → identity-91 to `(名模 :mod (超级))`; 一位 美国 天文 学家 X → identity-91; 导演 X, 富商 X, 神秘 女子 X, 美国 歌手 X, 当地 球会 X, 另 一 决赛 队伍 X → identity-91.
    - A short noun before a name (寡妇 X) may also be `:mod (寡妇)`.
    - A biography's opening appositions (于海 ， 山东 日照 人 ， … 指挥家 ， …) → an `and` of identity-91.
  - Kinship and personal relations → `have-rel-role-92`: `(X :ARG1-of (have-rel-role-92 :ARG2 (Y) :ARG3 (父)))`. 袭击者 的 父亲 → `(父亲 :ARG3-of (have-rel-role-91 :ARG2 (者 :ARG0-of (袭击-01))))`. A plain 他 的 弟兄 → `(弟兄 :possessor X)`. 母公司 X → `(X :ARG1-of (identity-91 :ARG2 (公司 :mod (母))))`.
  - Pronouns:
    - **他/她 for a human (in the biography, every 他 = 于海) → `(individual-person :refer-person 3rd :refer-number singular)`; the news gold wrote `(person :refer-person 3rd :refer-number singular)`.** 他们 → plural. 我们 → `(person :refer-person 1st :refer-number plural)`. Non-human 它/之/此/其/为此/这 → `thing` (or `(此)`/`(这)` as a word node).
    - 他们 4 人 → `(人 :quant 4 :ARG1-of (identity-91 :ARG2 (person :refer-person 3rd :refer-number plural)))`.
    - **A pronoun whose referent is named in the same sentence is that referent's variable. Both runs broke this again.**
      - 主持人 为 海蒂·克隆 ， 她 会 … 担任 评审 → 担任-01 `:ARG0` is the 海蒂·克隆 variable, with no new person node.
      - 警方 认定 袭击者 是 … 阿比迪 ， 他 已 引起 情报 部门 注意 → `(individual-person "…阿比迪" :ARG0-of (引起-01 :ARG1 (注意-01 :ARG0 (部门 …))))`, inside the same graph.
      - 安珀 · 路德 表示 她 … 愤怒 → 愤怒-01 `:ARG0` is the 路德 variable.
      - 格拉斯 称 … 他 感觉 到 … → 感觉-01 `:ARG0` is the 格拉斯 variable.
      - 推举 他 为 首领 → `:ARG1` is the variable of the person just named.
      - 保持真我队 … ， 结果 他们 选择 了 Michelle → `:ARG0` is the team's variable.
      - In 根据 以军 的 说法 ， 他们 得到 情报, 他们 = 以军. In 工作 人员 报称 … 他们 曾 警告 过 …, 他们 = the 人员 variable.
      - 世界 新闻 周报 宣称 他们 的 报导 … ， 他们 的 标语 → the newspaper's variable; 其 内容 , 该 周报 … → the 周报 variable, not `thing`.
      - 凭借 他 的 努力 and 其 优胜 设计 → the possessor or agent is the subject's variable.
    - 该 组织/该 团体 stays `(组织 :mod (该))`. 该台 may be one node (该台). 该刊/该文/该报 → `(刊/文/报 :mod (该))`.
  - A subject that is left out → `(implicit-argument)`. Keep it implicit; do not copy in the name from another sentence.
  - Numbers of people: 两人 → `(人 :quant 2)`; 众人 → `(人 :quant (众))` or one node `众人`.
  - **X 等 人 → `(人 :example (and X (等)))`** (TV-episode gold). An earlier gold used `(人 :ARG2-of (include-91 :ARG1 (and X (等))))`; both are accepted.
  - **"X 中 N 人 为/来自 …" (a breakdown of a group)** → `(include-91 :ARG1 (and (person :quant 1 :ARG0-of (来自-01 …)) …) :ARG2 (遇难者))`.
    - A subgroup (其中 两名 …) → `:ARG2-of (include-91 :ARG1 subgroup)`. A plain 其中 before a noun (其中 许多 内容, 其中 一幕) → `:mod (其中)`; never `:part-of (其中)` and never `:unit (其中)`.
    - 其中 27 人 为 儿童 → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童)))))`. 伤者 中 有 12 人 是 儿童 → `(identity-91 :ARG1 (人 :quant 12 :ARG1-of (include-91 :ARG2 (者 :ARG0-of (伤-01)))) :ARG2 (儿童 …))`.
    - 粤语 、 国语 和 旁遮普语 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and … (等))))`.
    - "X 之一" (被 评为 十大 假 新闻 之一, 决赛 球队 之一 的 切尔西) → `(thing/切尔西 :ARG1-of (include-91 :ARG2 X))`.
    - A list after a colon naming members (时尚之都 ： 伦敦 、 巴黎 …) → `(时尚之都 :ARG1-of (include-91 :ARG2 (and …)))`; X 当中 的 3 款 → include-91.
    - 其中 包括 A 、 B after a noun → `(noun :ARG0-of (包括-01 :ARG1 (and A B)))`. A clause "…， 包括 A 、 B" after a main clause → `(and main (包括-01 :ARG0 group :ARG1 (and A B)))`.
  - 有 + noun meaning "some" → `:quant (有)` on the noun.
  - **Agent nouns:**
    - Keep a single token whole: 工作者, 幸存者, 遇难者, 援助者, 狙击手, 操作员, 观察员, 上班族, 雇员, 演奏员, 指挥家, 别人, 优胜者, 影评人, 作者, 制作人 (never `者 :ARG0-of 优胜-01`, 胜-01 or 写-01).
    - Split only these two-token phrases and compounds:
      - 工作 人员 → `(人员 :ARG0-of (工作-01))`;
      - 存活 下来 的 人员 → `(人员 :ARG0-of (存活-01))`;
      - 负责人 → `(人 :ARG0-of (负责-01))`;
      - 死者 → `(者 :ARG0-of (死-01))`; 好事者 → `(者 :ARG0-of (好事-00))`; 读者 → `(者 :ARG0-of (读-01))`; 袭击者 → `(者 :ARG0-of (袭击-01))`; 受害者 → `(者 :ARG1-of (受害-01))`; 礼拜者 → `(者 :ARG0-of (礼拜-00))`.
    - 人道 工作者 → `(工作者 :mod (人道))`.
    - 无人机 操作员 → `(操作员 :mod (无人机))`.
- **Compounds of modifier + head:**
  - Split usual ones: 关键词 → `(词 :mod (关键))`; 小游戏 → `(游戏 :mod (小))`; 炸弹 袭击 → `(袭击-01 :instrument (炸弹))`; 恐怖袭击 → `(袭击-01 :mod (恐怖))`; 基因工程 → `(工程 :mod (基因))`.
  - Do not split: 生命条, 名侦探, 本季, 本集, 每队, 时装周, 妻儿, 新币, 铸造量, 坏事, 男女, 首款, 返校生, 性行为, 国家级, 重灾区, 邻国, 山泥, 桌椅, 上班族, 副司长, 站内, 境内, 每小时, 黑雨, 营养不良 (→ 营养不良-01), 大饥荒, 原居国, 水电, 每一辆, 各地, 节孝祠, 定义户, 贞节牌坊, 宣传队, 视唱练耳, 德艺双馨, 会上, 各季, 时尚之都, 创业金, 生死战, 剧中, 人性化, 失败品, 黑帮, 常客, 关键字, 打从心底.
  - **发行量 (circulation) → `(量 :quant-of (发行-01 :ARG1 paper) :ARG1-of (have-quant-91 :ARG2 1200000 :unit (份)))`** with 达到-01/跌-01 as the verb.
  - Recorded split: 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)))))`.
  - 每队 设计师 → `(设计师 :part (每队))`. 两队 设计师/球员 → `(设计师 :part (队 :quant 2))`.
  - Material: 银质 硬币 → `(硬币 :material (银质))`; 五金 素材 → `(素材 :material (五金))`; 皮制 手套 → `(手套 :material (皮制))`; 金属 容器 → `:material (金属)`.
  - Purpose of equipment: 保护 装备 → `(装备 :purpose (保护-01))`.
  - A subject-matter modifier was often `:topic`: 庆典 活动 → `(活动 :topic (庆典))`, 管乐 大赛 → `:topic (管乐)`, 乐评 界 → `(界 :topic (乐评))`, 毕业 晚会 礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`, 秋装 系列, 香水 发布会, 缝纫 助手, 时尚 编辑, 八卦 小报, 外交 政策, 经费 的 问题, 政治 专栏, 安全 因素.
  - Coordinated attributes of one noun (正规 和 紧张 的 阶段; 入侵 和 杀戮 的 惯性) → two `:mod` on the noun, with no `and` node. 男 、 女 侍应 服 → two nodes `(侍应服 :mod (男))`, `(侍应服 :mod (女))`. A modifier shared by two coordinated nouns (免费 交通 和 住宿; 当地 居民 和 企业; 许多 父母 和 孩子) → one modifier node, re-used on both nouns.
  - Parts of a newspaper or a show (纸本, 网络版, 版面, 头版, 内容, 剧本, 初稿): `(纸本 :part-of paper)`, `(剧本 :part-of (show …))`.
- **Stative adjectives that have an entry are events with their subject as `:ARG0`:**
  - Words: 奇怪-01, 真实-01, 不同-01, 特殊-01, 严重-01, 有限-01, 大-01, 低-01, 突然-01, 精良-01, 强大-01, 必要-01, 安全-01, 朴实-01, 大方-01, 适度-01, 严谨-01, 荒唐-01, 荒谬-01, 可笑-01, 著名-01, 众多-01, 不足-01, 可疑-01, 顺利-01 (若 顺利 夺冠 → `(顺利-01 :ARG0 (夺冠-01 …))`). 路线 安全 → `(安全-01 :ARG0 (路线))`.
  - Use `have-mod-91` only for words the lookup does not find:
    - 版本 不 统一 → `(have-mod-91 :ARG0 (版本) :ARG1 (统一) :polarity -)`;
    - 两队 人数 不均 → `(have-mod-91 :ARG0 (人数 :part (队 :quant 2)) :ARG2 (不均))`;
    - 内容 荒诞不经 → `(have-mod-91 :ARG1 (内容) :ARG2 (荒诞不经))`;
    - 神情 憔悴 ， 眼睛 浮肿 → `(have-mod-91 :ARG1 (神情 :possessor X) :ARG2 (憔悴))`, and the same for 浮肿;
    - 态度 偏软 → `(have-mod-91 :ARG0 (态度) :ARG1 (软 :mod (偏)))`.
  - Attributive adjectives before a noun (富有 的 人家, 显赫 地位, 有名 的 牌坊, 统一 标准, 剩下 的 时间, 奇怪 的 新闻, 狰狞 的 脸庞, 特别 的 接收器, 强劲 的 火力, 可怕 事件, 邪恶 的 行为) were plain `:mod (word)` in the gold.
  - **Degree words → the attribute `:degree intensifier`** (很, 非常, 十分, 极其, 极为, 相当, 深 (深感), 多达, 最 深切): 极其 不利 → `(不利-01 … :degree intensifier)`; 相当 震惊 → `(震惊-01 :degree intensifier)`. `:degree (word)` or `:mod (word)` also occurred (非常 看重 → `(看重-01 :degree (非常))`). Downtoners (稍, 有点) → `:degree downtoner`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`.
    - Exception: 最后 一 X is an ordinal (see Times).
    - 最富 创意 → `(have-degree-91 :ARG2 (富-01 :ARG1 (创意)) :ARG3 (最))`.
    - 其中 最 著名 的 → `(著名-01 :ARG0 X :ARG2-of (have-degree-91 :ARG3 (最)) :mod (其中))`.
    - 最 深切 的 同情 → `(同情-01 :manner (深切 :degree intensifier))`.
  - 创下 新高 → have-degree-91 on the quantity, with no 创下 node.
  - Emphatic 更 on a verb (更 被 直接 命中) → `:mode expressive` on the verb.
- **Reported speech:**
  - The content of 称/表示/指出/认为/宣布/说/写道/报导/坚持/宣称/指/声称/直言/告诉 is ARG1 of the reporting verb.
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
  - A bare 因此/因而 or 有见于 X → `(have-reason-91 :ARG1 result :ARG2 cause)`, with no 有见于 node. "X ，所以 必须 Y" inside reported content → have-reason-91 too.
  - **原来 ， X (explaining what came before) → `(have-reason-91 :ARG1 (implicit-predicate) :ARG2 X)`.**
  - 考虑 到 X → `:reason (考虑-01 :ARG1 X)` on the main event.
  - 鉴于 X (的 关系) → `:reason X` on the clause it explains, or `:ARG1-of (have-reason-91 :ARG2 X)` on it. Do not make it the root over the whole sentence. A sentence-initial 但 in front of 鉴于 was dropped.
  - **因/因为/由于/基于/因应 X with no 所以 → `(Y :reason X)` or `(Y :cause X)`; not a have-reason-91 root.** 由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 … → `(称为-01 … :reason (内容 :possessor <周报> :mod (荒诞不经)))`. 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`. But "Y ， 因为 X" after the main clause, as in a long sentence of linked clauses, was a have-reason-91 in the news gold.
  - **but-91: the clause after 但/然而/不过 is `:ARG2`.**
    - **A sentence-initial 但/然而 that is kept → `(but-91 :ARG2 clause)`, with no ARG1.** Both runs wrote `but-91 :ARG1` for 但 寺 的 礼拜者 否认 … .
    - "A ， B ， 但 (同时) C" → `(and :op1 A :op2 B :op3 (but-91 :ARG2 C))`. The runs wrapped A and B as ARG1; the gold did not.
    - 虽然/尽管 X ，但/仍 Y → `but-91` too (尽管 当局 认为 … ， 柯林顿 仍 要求 … → `(but-91 :ARG1 要求 :ARG2 认为)`).
    - With 即使 X，还是 Y inside reported content → `(but-91 :ARG1 X :ARG2 Y)`.
    - A sentence-initial 不过/然而 that only links to the previous sentence, with no contrast inside the sentence, was usually dropped: 不过 至 2007 年 … → just the clause.
  - 然而 at the start of a sentence that has 因此 inside it: the gold kept only `have-reason-91` as the root.
  - Contrasting clauses:
    - 而 … 则 between two parallel clauses (遗体 运回 …，而 雇员 则 葬 在 …) → `contrast-91`. The gold also wrote `and-contrast` (而 湖南省 则 至少 有 1 座). Use the same for two contrasting clauses joined by nothing. 另一边 厢 ， X → `(contrast-91 :ARG2 X)`.
    - **Drop 则 itself:** write no `:mod (则)`.
    - A plain clause-linking 而 (而 优胜者 会 获得 …, 而 节目组 并 …, 而 部分 人 认为 …) → `and`. 却 → `:mod (却)`.
  - 尽管 X after the main clause, with no 但 → `:concession X`. 即使 elsewhere → `:concession`.
  - 不是 X 而是 Y → `and-but`. 不但 没有 X ， 反 Y / 非但 未能 X ， 反而 Y → `(Y :substitute (X :polarity -))` or separate ops of `and`.
  - 若/如果 X，Y and 只有 X 才 Y → `(have-condition-91 :ARG1 Y :ARG2 X)`. 必须 X 才能 Y → `(Y :condition X)`.
  - 随着 X → `:temporal (随着 :op1 X)`. 恰逢 X → `:temporal (恰逢 :op1 X)`.
  - Purpose and benefit:
    - 为/为了/以便/以 X (purpose) → `:purpose X`. A sentence-initial 为了 X ， Y was written `have-purpose-91` or `have-reason-91 (:ARG1 Y :ARG2 X)` in the tabloid gold. 为此 → `:purpose (此)`, `:purpose (thing)` or `:reason (thing)`.
    - 为 X 建/撰写/设计 (for someone) → `:affectee X`. 向 X 表达 同情 → `:affectee X`; 向 X 提供 → ARG2 of 提供.
    - 通过 立法 (by means of) → `:medium (立法-01)`. 通过 谈判 → `:manner (谈判-01)`. 透过 Twitter/声明 → `:medium`. 透过 X ， 并 Y → `(Y :purpose-of X)` was the gold.
  - **除了 X 外 , Y → `:subtraction X` on the node it is excepted from (TV-episode gold), or `(subtract-91 :ARG1 Y :ARG2 X)` as the root.** X 和 其他 Y (阿贝迪 的 名字 和 其他 … 信息) → `(Y :subtraction X)` in the news gold.
  - **Sentence-initial 如/例如/比如:**
    - The tabloid gold wrote `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)` as the root.
    - The TV-episode gold wrote `(implicit-argument :example clause)`.
    - Both are accepted; never drop it.
  - Sentence-initial 此外/另外/然后 → `(and :op1 (implicit-predicate) :op2 clause)`. The biography and news gold often dropped 此外/另外 entirely, or treated the clause after a mid-sentence 此外 as the next op of the sentence's `and`; both are accepted.
  - **首先/然后/还有 是 X 问题 ， clause (listing problems) → `(exist-91 :ARG1 (问题 :topic (X) :ARG1-of (identity-91 :ARG2 clause)))`**, not an identity-91 with an implicit subject.
  - **`consecutive` vs `and`:**
    - Use `consecutive` when the text marks a sequence (然后/随后/之后/结果/后来/于是/甚至 … 后来). With 结果: `(consecutive :op1 A :op2 (B :mod (结果)))`.
    - **In a story's plot summary the gold also used `consecutive` for successive actions of the narrative (掳走 … ， 并 合成; 改造 … ， 并 推举; 回到 X ， 告诉 …; 派出 …， … 幸免于难; 不敌 … ， 全军覆没 ， … 决定), but `and` for simultaneous or loosely joined clauses.**
    - Use `and` elsewhere: news reports (派遣 … ， 护送 … 并 救治 …; 展开 行动 ， 并 突袭 … ， 逮捕 …; 出生 … ， 长大 … ， 住在 …; 就读 … ， 学习 … ， 后 被 开除), rules of a challenge, encyclopedia entries, histories, biographies, production notes and reviews (来到 纽约 ， 并 被 告知 … ， 而 节目组 … 分为 两队 → `and`; 创办 …，获 牌照 …，并 启播). The news gold used `consecutive` only where the text marks a sequence (加入 黑帮 ， 近年 来 变成 …; 称 … ， 并 在 第二天 主持 …; 发现 … ， 出动 …).
  - 并/且/和/及/、 between nouns → `and`; 或 → `or`. Examples after a noun: 如/例如/等 → `:example (and …)`; the gold kept a final `(等)` op inside that `and`. A list after 题材 有 … 等 → `(题材 :example (and …))` with no exist-91.
  - **分别 with two dates (父亲 和 弟弟 于 5 月 23 日 和 24 日 分别 被 逮捕) → two events: `(and (逮捕-01 :ARG1 父亲 :temporal (date-entity :month 5 :day 23)) (逮捕-01 :ARG1 弟弟 :temporal (date-entity :month 5 :day 24)))`**, with no 分别 node.
  - A main clause "X 受(到) Y 影响" → `(影响-01 :ARG0 Y :ARG1 X)`.
- **Adverbs:**
  - The gold usually drops 并 and 则 in clause links (并 于 …, 并设, 并 担任, 并会, 新闻 并 置于 …). Never write `:mod (则)`; avoid `:mod (并)` (the runs wrote it in almost every sentence; the gold kept it only once or twice).
  - The gold often drops adverbs of this kind: 都, 也, 亦, 还, 还是, 仍, 首先, 随即, 已/已经, 遂, 同时, 完全, 更 (on a motion verb), 不仅, 就, 早, 又, 仅. If you write them, write `:mod (word)`. 曾, 同样, 分别, 竟然, 甚至, 正好 and 却 were kept as `:mod (word)` or `:temporal (曾)`. Never make these a `:temporal` or `:manner` of their own.
  - 不料 at the start of a sentence → `:manner (不料)` on the root.
  - Time words with content → `:temporal (word)`: 最终, 最后, 之后, 立刻, 后来, 当时, 此前, 事先, 一直, 终于, 即将, 暂时, 从 (从不), 此时, 甫, 最近.
  - Manner words → `:manner`: 接连, 亲自, 亲, 一同, 纷纷, 公开, 逐步, 逐渐, 陆续, 精确, 直接, 清楚, 误, 大肆, 轮流, 顺利, 随意, 秘密, 特意, 意外, 严格, 极力, 忽然, 明显, 不约而同. 连续 (N 年) → `:mod` or `:frequency`; 先后 → `:mod` or `:temporal`.
  - Frequency words (经常, 有时, 通常, 每天, 多次, 再次, 重复, 频繁) → `:frequency`.
- **Locatives:**
  - 在 X 上/中/下/内 (a place) → `:place (上/中/下/内 :op1 X)`. **When X is an event or a process (在 行动 中, 过程 中) → `:temporal`**: 在 行动 中 身亡 → `:temporal (行动-01)`; 过程 中 → `:temporal (中 :op1 (过程))`. **When X is an event noun such as 事件, 演唱会 or 比赛, the news gold dropped 中**: 在 事件 中 受伤 → `:place (事件)`; 在 演唱会 中 走散 → `:place (演唱会)`; 比赛 中 → `:temporal (比赛-01)`.
  - In a fiction or episode: 在 《 背水一战 》 中 → `:place (show …)` or `:temporal (show …)`; 剧中 → `:place (剧中)`. Never `:topic`.
  - **本次 挑战 / 在 上场 挑战 中, as the setting of a sentence → `:place (挑战 :mod (本次))` on the main event**, never `:temporal` on a participant. 本次 挑战 的 材料 / 优胜者 → `:place` on that noun.
  - A part of a place: 加沙 南部 的 医院 → `(医院 :part (南部 :part (local-region "加沙")))`. 加沙 地带 北部 港口 → `(港口 :part (北部 :part …))`. 帝国大厦 的 实验室/天台 → `(实验室 :place (building …))`. 球场 周边 → `(周边 :part-of (球场))`.
  - "X 就 在 Y 周围" → `(have-location-91 :ARG0 X :ARG1 (周围 :op1 Y))` (or have-place-91 :ARG1 X :ARG2 …); not exist-91.
  - Moving into a vehicle: 移动 到 第二 辆 车 → `(移动-01 :ARG0 people :goal (车 :ord (ordinal-entity :value 2 :unit (辆))))`.
  - **An ordinal with a classifier keeps the classifier as `:unit`**: 第二 辆 → `(ordinal-entity :value 2 :unit (辆))`; 第十二届 → `:unit (届)`; 第二十九次 会议 → `(会议 :ord (ordinal-entity :value 29 :unit (次)))`. A numbered item in brackets (1 台) → `:ord (ordinal-entity :value 1)`.
- **Non-verbal clauses:**
  - "A 是/为 B", apposition and 即 X → `identity-91`. 并非/不是 B → identity-91 with `:polarity -`. "A 是 B 、 是 C" → an `and` of two identity-91.
    - The first sentence of an entry, "X 是 一个 … 节目 ， 在 date 由 美国 首播" → one identity-91 root, with the second clause as a relative on X: `(show :ARG0-of (首播-01 :place (country "美国") :temporal date))`.
    - "X 是 一份 … 小报 ， 以 … 而 闻名" → the same: one identity-91, with `(小报 :ARG1-of (闻名-01 :reason (报导-01 …)))` hanging on B. Never an `and` of two clauses.
    - Purpose as identity: 大部分 的 报导 都 以 博君一笑 为 目的 → `(identity-91 :ARG1 (目的 :purpose-of (报导-01 …)) :ARG2 (博君一笑))`.
  - "X 是 由 A 设计 的 Y" → the verb is the root.
  - X 成为 Y → `(成为-01 :ARG1 X :ARG2 Y)` in the news gold (also ARG0/ARG1 in earlier gold).
  - **有 with an owner → `have-91`, never exist-91.**
    - This holds for a person, a group or a thing as owner: 戴立克 有 此 计划; 这集 有 太多 不合理 的 地方; 初稿 与 剧本 有 不少 出入; 出演 X 的 也 有 很重 的 戏份; 有 了 反抗 意识. All of these are have-91.
    - Role numbers: the spec numbers have-91 ARG1 owner, ARG2 thing. The TV-episode and other gold wrote `:ARG0 owner :ARG1 thing`. Either is accepted.
    - 每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 → `(have-91 :ARG1 (设计师 :part (每队)) :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1000 :unit (美元)))) (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))) :purpose (完成-01 …))`.
    - 具有 a nationality or feature → `have-91` or 具有-01. "每天 只有 N 时间" → `(have-91 :ARG0 owner :ARG1 (时间 …))`.
  - "本季 有 16 位 设计师 争取 X" (有 introducing the subject of a verb) → no have/exist node: `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :ARG2 (头衔 :mod (冠军)) :temporal (本季))`.
  - exist-91 cases:
    - a bare place with something in it (台金 地区 内 有 10 座 牌坊; 整个 高密 只有 8 个 名额; 国歌 中 有 X → `(exist-91 :ARG1 (中 :op1 (国歌)) :ARG2 X)`; 机身 和 机翼 上 有 标志);
    - "A 和 B 没有 关系";
    - a feature written as "X 具有 … 特征" → `(exist-91 :ARG1 X :ARG2 (特征 …))`;
    - 是 X 的 问题 (see Discourse connectives).
  - 位于 as a main clause → `位于-01` or `have-place-91`. 第三 次 遇袭 地点 则 在 公路 旁边 → `(have-place-91 :ARG1 (地点 …) :ARG2 (旁边 …))`.
  - **Passive 获/被 + verb by an agent: 获 X 发放 牌照 → `(获-01 :ARG0 recipient :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 X)))`.**
    - Use the same for 道路 获 以色列 指定 为 Y → `(获-01 :ARG0 (道路) :ARG1 (指定-01 :ARG0 以色列 :ARG1 道路 :ARG2 Y))`.
    - A plain 被 X verb → the verb with X as its agent (被 老师 分配 → `(分配-01 :ARG0 (老师) …)`; 被 当地 政府 指定 为 Y → `(指定-02 :ARG0 (政府 …) :ARG1 X :ARG2 Y)`). 为 X 所 引用 → `(引用-01 :ARG0 X …)`.
  - A relative clause on a noun is a predicate on that noun: `(地点 :place-of (袭击-01 …))`; `(剧院 :place-of (工作-01 …))`.
- **Quantities and classifiers:** put `:quant` and `:unit` on the counted noun; the measure word is never the head.
  - 7 名 人道 工作者 → `(工作者 :quant 7 :unit (名) :mod (人道))`. 十余所 大学 → `(大学 :quant (十余) :unit (所))`. 一篇 X → `(X :quant 1 :unit (篇))`, never a 篇 head.
  - X 的 一种 → `(X :quant 1 :unit (种))`.
  - Coins and stamps by face value: `(金币 :quant 3 :unit (美元))`. A price or sum of money on its own → monetary-quantity. A sum attached to a noun → identity-91 (十万美元 创业金 → `(创业金 :ARG1-of (identity-91 :ARG2 (monetary-quantity …)))`) or 价值-01 when 价值 is written. 资金 已 超过 250 万美元 → `(超过-01 :ARG0 (资金 …) :ARG1 (monetary-quantity :quant 2500000 :unit (美元)))`.
  - **约 N → `(约 :op1 N)`; never 左右 for 约. N 左右 → `(左右 :op1 N)` (2 公里 左右 → `(左右 :op1 (distance-quantity :quant 2 :unit (公里)))`). N 多 → `(多 :op1 N)`. 数百 → `(数 :op1 100)`. 三到 四个 → `(or :op1 3 :op2 4)`.** 多达 N → `(达-01 :ARG1 N :degree intensifier)`.
  - 至少 N → `:quant N :mod (至少)` on the noun.
  - Distances → `distance-quantity`. Earthquake magnitudes → `seismic-quantity`. Percentages → `percentage-entity` (100% 是 虚构 的 → `:mod (percentage-entity :value 100)` on the event).
  - Scores: 10 分 为 满分 下 给 了 6.7 分 → `(score-on-scale-91 :ARG1 6.7 :ARG3 10)`; 得分 是 85 分 → `(identity-91 :ARG1 (得分-00 …) :ARG2 (score-entity :value 85 :unit (分)))`.
  - Vague counts stay words: 数 小时 → `(temporal-quantity :quant (数) :unit (小时))`.
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`: 以 纽约 为 灵感 → `(为-02 :ARG0 (city "纽约") :ARG1 (灵感))`, never with the designer as ARG0. 以 帝国大厦 为 背景 的 剧集 → `(剧集 … :ARG0-of (为-02 :ARG1 (背景) :ARG2 (building "帝国大厦")))`. 视 X 为 Y → `(视-02 :ARG1 X :ARG2 Y)`. 以 自己 的 摸索 为主 → `(为主-01 :ARG0 … :ARG1 (摸索-02 :ARG0 X))`.
  - 开始/继续 + verb: `(继续-01 :ARG0 X :ARG1 verb)`, `(开始-01 :ARG1 verb)`. In 移动 到 车 继续 逃命, 继续-01 is the `:purpose`, with `:ARG1 (逃命-01)`.
  - 选择 X 加入 Y → `(选择-01 :ARG1 (X :ARG0-of (加入-01 :ARG1 Y)))`.
  - 在 X 的 护送/合作/指令 下 → `:manner (护送-01 :ARG0 X)`; the TV-episode gold also wrote `:reason (合作-01 …)` and `:cause (指令 …)`.
  - 无需 + verb → the verb with `:polarity -`. 难/难以 + verb → the verb with `:polarity -`. 没有 必要 X → `(必要-01 :ARG0 X :polarity -)`.
  - Negation 不/未/没/未有/并未 → the word plus `:polarity -`. 达不到/达 不到 → `(达到-01/达-01 :polarity -)`. 未经 X → `(经-01 :ARG1 X)` with `(author :full-negative 经-01)`.
  - Words with their own entries: 不同-01, 不再-01, 不足-01, 不知-01 (不知 应该 说 什么 → `(不知-01 :ARG1 (说-01 :ARG1 (umr-unknown)))`), 不错-01, 不治身亡-01, 不敌-01, 不解-01. 不足 一天 的 时间 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit (天))))`.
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
  - 所有/许多/大量/部分/任何/一些/更多 X → `:quant` or `:mod (word)`.
  - X 的 Y → `(Y :possessor X)`. The gold often wrote it inverted, as `(Y :possessor-of X)`; either form is accepted. A non-owner X 的 Y (国歌 的 速度, 国歌 的 教育 意识, 冠军 的 头衔, 他们 的 势力, 爆炸 的 冲击力) was `:mod X` in the gold.
  - Parts and members:
    - Members of a group are linked with `:part`: 车队 的 工作者 → `(工作者 :part (车队))`.
    - An organization's staff are linked the same way: 世界 中央 厨房 的 工作者 → `(工作者 :part (international-organization …))`; 解放军 军乐团 的 学员 → `(学员 :part (armed-organization …))`.
    - 其余 的 X → `(其余 :part X)`.
    - Body parts: 眼睛 → `(眼睛 :part-of person)`; 袭击者 身躯 → `(身躯 :part (者 …))` in the gold.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`. This includes events of a summarized episode or challenge (得到, 获得, 进行, 争取, 担任 常座 评审, 回顾), and 停刊, 称为, 引用, 发现, 继承, 讲述, 同意 (one decision), 变成, 长大, 受伤, 成为; the runs often wrote `state` or `process` for them.
  - Ongoing (正在, 正 面临, 事发 时 正在 离开) → `activity`. 继续-01 → `endeavor` or `activity` (never process). 住 (live somewhere), 调查, 行动 → `activity`.
  - States, identity, have-91/exist-91, 须-01/必须-01, 拥有, 深信, 认为, 满意, 喜欢, 愿意, 熟知, 称-01 (X 称 Y 是 Z), 聚集 (gathered at), 死者/伤者 inside an agent noun, and holding a post → `state`.
  - Repeated or customary acts → `habitual`:
    - a station's broadcasting, 播放 of programs, 连续 十年 提出 提案, an assigned instrument to play;
    - a paper's 发行/报导/综合 and its other routines;
    - policies;
    - someone's regular work (工作 人员 → `(工作-01 :aspect habitual)`), 常 去 / 礼拜, 支援 a network;
    - in production notes, the filming (拍摄-01, 取景-01).
  - **Attempts, plans and inducements (试图, 打算, 计划, 诱使, 令 + a command, 协助) → `endeavor` (试图/企图 also `performance` or `state`; never `activity`). The attempted, planned or future event → `process`** (改造, 合成, 杀掉, 攻击, 发动 in 将会 发动, 化解, 拆走, 确定 in 试图 确定, 解决, 清洗).
- **Temporal triples. `(A :before B)` means B is earlier than A; `(A :after B)` means B is later than A. The reference comes first.**
  - **Every event and every date-entity needs a temporal triple**, including events in relative clauses and purposes. Never give a temporal triple to an `and`/`consecutive` node; give it to the events.
  - A past event → `(document-creation-time :before X)`.
  - A date → `(document-creation-time :before date)` plus `(date :overlap X)` (or `:contained`). Do not attach the event to document-creation-time directly when a date is written.
  - Present descriptions and general facts → `(document-creation-time :overlap X)`. 目前 … 已经 停刊 → `(document-creation-time :depends-on X)`.
  - **News reports, encyclopedia entries, production notes, reviews and season summaries: anchor each sentence's main event (or its date) to `document-creation-time` with `:before`, and link the other events of the sentence to that main event** (`:overlap`, or `:before`/`:after` when the order is clear). In the Manchester news, run 2 chained sentence roots to each other (`(s7a :after s8a)`, …) instead, as for a plot summary; that was wrong. The season-summary gold had no cross-sentence temporal triples.
  - **A story's plot summary: the gold chained the main event of each sentence to the next one, `(previous-main :after next-main)`**, plus the in-sentence links; only the first plot sentence was anchored to document-creation-time.
  - Inside a sentence: "X 后 Y" → `(X :after Y)`. Simultaneous → chain `(e1 :overlap e2)`, `(e2 :overlap e3)`. A purpose or complement event → `(main :overlap sub)`. Reported content → `(报导-01 :before content-event)`. A relative-clause event that happened earlier (死者, 袭击者, 受害者) → `(main :before rel-event)`.

The practice material is given to you in 11 parts; this is part 11. The current notes already hold what you wrote from the earlier parts.

## Practice document 18 (zh-t0007)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年 2 月 5 日 在 日本 发布 。
2	此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。
3	江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。
4	他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。
5	可是 ， 寻找 金田一 期间 ， 金田一 的 中学 同学 鸟羽 美佐 被 杀 。
6	他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事件 等 。
7	柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。
8	金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。
9	但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。
10	他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。
11	之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。
12	经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。
13	但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。
14	在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。
15	轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。
16	在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。
17	而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。
18	之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。
19	柯南 更 发现 炸弹 袭击 事件 有 两个 犯人 ： 真凶 和 抄袭者 。
20	柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。
21	金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的 死者 是 另 一个 掌权者 双叶 要 。
22	透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。
23	柯南 为了 调查 25 年前 的 惨剧 ， 故 参加 由 夕闇岛 掌权者 举办 的 宴会 。
24	在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。
25	柯南 最终 发现 真凶 为 土田 文子 女儿 土田 明美 ， 但 其 指 使者 却是 炸弹 袭击 真凶 浅见 京太郎 。
26	浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。
27	金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。
28	可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。
29	金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。
30	他们 亦 发现 了 土田 文子 。
31	金田一 最后 揭露 真凶 为 日冲 龙平 。
32	日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。
33	鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。
34	此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。
35	在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。
36	他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。
37	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。
38	他们 还 在 地下 矿坑 发现 大量 炸弹 。
39	二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
40	柯南 之后 亦 击败 浅见 京太郎 。
41	在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。
42	他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。
43	但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。
44	他们 还 遇到 鸟羽 美悠 。
45	二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。
46	但 日冲 龙平 却 带走 了 日冲 龙一 。
47	金田一 最终 成功 击败 日冲 龙平 。
48	二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿 抢 到手 ， 并 把 岛屿 名称 更 改为 夕闇岛 。
49	而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。
50	此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。
51	大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。
52	在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。
53	「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。
54	「 移动 」 指令 能 让玩家 移动 至 不同 地点 。
55	「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。
56	「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。
57	而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。
58	此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 的 关键词 。
59	除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。
60	俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。
61	3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。
62	笔记 调查 即 检查 物品 并 填写 答案 。
63	当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。
64	「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。
65	在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。
66	在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。
67	当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。
68	若 生命 条 下跌 至 零 ， 游戏 将会 结束 。
69	此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。
70	足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。
71	滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。
72	定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。
73	锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。
74	于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒险 解谜 任天堂 DS 游戏 ， 并且 表示 此 游戏 将会于 2009 年 2 月 5 日 发布 ， 其 价格 为 5040 円 （ 含税 ） 。
75	此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。
76	此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。
77	此 游戏 的 销量 不错 。
78	在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
79	在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。
80	在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。
81	截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。
82	截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1g / game :name (s1n / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》"))
        :ARG2 (s1y / 游戏 :quant 1 :unit (s1u / 款)
            :medium (s1p / product :name (s1pn / name :op1 "任天堂" :op2 "DS"))
            :ARG1-of (s1d / 开发-01
                :ARG0 (s1c / company :name (s1cn / name :op1 "南梦宫" :op2 "万代"))
                :aspect performance))
        :aspect state)
    :op2 (s1r / 发布-01
        :ARG1 s1g
        :temporal (s1t / date-entity :year 2009 :month 2 :day 5)
        :place (s1j / country :name (s1jn / name :op1 "日本"))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2z / 作为-02
    :ARG0 (s2a / and
        :op1 (s2k / individual-person :name (s2kn / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2j / individual-person :name (s2jn / name :op1 "金田一一")))
    :ARG1 (s2r / 主角)
    :ARG2 (s2c / 章节 :mod (s2m / 每个)
        :part-of (s2g / 游戏 :mod (s2t / 此)))
    :manner (s2x / 交替)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / 来到-01
    :ARG0 (s3g / 一行人
        :ARG2-of (s3n / include-91
            :ARG1 (s3a / and
                :op1 (s3k / individual-person :name (s3kn / name :op1 "江户川" :op2 "柯南"))
                :op2 (s3l / individual-person :name (s3ln / name :op1 "毛利" :op2 "兰"))
                :op3 (s3x / individual-person :name (s3xn / name :op1 "毛利" :op2 "小五郎"))
                :op4 (s3h / individual-person :name (s3hn / name :op1 "阿笠" :op2 "博士"))
                :op5 (s3e / 等))))
    :ARG1 (s3i / island :name (s3in / name :op1 "夕闇岛")
        :ARG1-of (s3q / identity-91
            :ARG2 (s3s2 / 胜地 :place-of (s3v / 旅游-01 :aspect activity))
            :aspect state))
    :purpose (s3d / 调查-01
        :ARG0 s3g
        :ARG1 (s3s / 神隐-00
            :ARG1-of (s3y / identity-91
                :ARG2 (s3p / 现象 :mod (s3m / 不可思义))
                :aspect state)
            :aspect state)
        :aspect activity)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4y / 遇上-01
        :ARG0 (s4p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s4m / individual-person :name (s4mn / name :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4d / 决定-01
        :ARG0 s4p
        :ARG1 (s4h / 协助-02
            :ARG0 s4p
            :ARG1 (s4q / person :refer-person 3rd :refer-number singular)
            :ARG2 (s4x / 寻找-01
                :ARG0 s4q
                :ARG1 (s4a / and
                    :op1 (s4j / individual-person :name (s4jn / name :op1 "金田一一"))
                    :op2 (s4v / individual-person :name (s4vn / name :op1 "剑持勇")
                        :ARG1-of (s4i / identity-91 :ARG2 (s4r / 刑事) :aspect state))
                    :ARG0-of (s4s / 神隐-00 :aspect performance))
                :aspect activity)
            :aspect process)
        :mod (s4b / 并)
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5k / 杀-01
        :ARG1 (s5m / individual-person :name (s5mn / name :op1 "鸟羽" :op2 "美佐")
            :ARG1-of (s5r / have-rel-role-91
                :ARG2 (s5j / individual-person :name (s5jn / name :op1 "金田一"))
                :ARG3 (s5t / 同学 :temporal (s5z / 中学))))
        :temporal (s5q / 期间 :op1 (s5x / 寻找-01 :ARG1 s5j :aspect activity))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6f / 发现-01
        :ARG0 (s6p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s6e / 事件 :quant (s6q / 很多) :ARG0-of (s6g / 奇怪-01 :aspect state))
        :temporal (s6s / 时 :op1 (s6d / 调查-01 :ARG0 s6p :aspect activity))
        :aspect performance)
    :op2 (s6i / 包括-01
        :ARG0 s6e
        :ARG1 (s6l / and
            :op1 (s6o / island :name (s6on / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
                :ARG1-of (s6m / 描述-01 :ARG0 (s6j / individual-person :name (s6jn / name :op1 "金田一")) :aspect performance))
            :op2 (s6c / 惨剧 :temporal (s6b / 前 :op1 (s6t / temporal-quantity :quant 25 :unit (s6u / 年))))
            :op3 (s6v / 事件 :ARG1-of (s6w / identity-91
                :ARG2 (s6z / 自杀-01 :ARG0 (s6k / individual-person :name (s6kn / name :op1 "一之濑" :op2 "惠一")) :aspect performance)
                :aspect state))
            :op4 (s6h / 等))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 找出-01
        :ARG0 (s7k / individual-person :name (s7kn / name :op1 "柯南"))
        :ARG1 (s7z0 / 真凶 :ARG1-of (s7y / identity-91
            :ARG2 (s7r / individual-person :name (s7rn / name :op1 "滨田" :op2 "凉子"))
            :aspect state))
        :temporal (s7t / 最终)
        :mod (s7c / 成功)
        :aspect performance)
    :op2 (s7i / identity-91
        :ARG1 (s7s / 身份 :ARG0-of (s7g / 真实-01 :aspect state) :possessor s7r)
        :ARG2 (s7z / individual-person :name (s7zn / name :op1 "一之濑" :op2 "惠子")
            :ARG1-of (s7h / have-rel-role-91
                :ARG2 (s7e / individual-person :name (s7en / name :op1 "惠一"))
                :ARG3 (s7d / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8c / 来到-01
    :ARG0 (s8j / individual-person :name (s8jn / name :op1 "金田一"))
    :ARG1 (s8i / island :name (s8in / name :op1 "夕闇岛"))
    :reason (s8y / 邀请-01
        :ARG0 (s8m / individual-person :name (s8mn / name :op1 "鸟羽" :op2 "美佐"))
        :ARG1 s8j
        :aspect performance)
    :mod (s8z / 则)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9f / 发现-01
        :ARG0 (s9a / and
            :op1 (s9j / individual-person :name (s9jn / name :op1 "金田一一"))
            :op2 (s9v / individual-person :name (s9vn / name :op1 "剑持"))
            :ARG0-of (s9s / 神隐-00 :aspect performance))
        :ARG1 (s9h / have-place-91
            :ARG1 s9a
            :ARG2 (s9d / 岛屿 :quant 1 :unit (s9u / 个)
                :mod (s9k / 看似 :ARG1 (s9i / island :name (s9in / name :op1 "夕闇岛")
                    :temporal (s9q / 前 :op1 (s9t / temporal-quantity :quant 25 :unit (s9y / 年)))))
                :ARG1-of (s9e / identity-91
                    :ARG2 (s9o / island :name (s9on / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))
                    :aspect state))
            :aspect state)
        :mod (s9z / 却)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10u / 使用-01
    :ARG0 (s10p / person :refer-person 3rd :refer-number plural)
    :ARG1 (s10b / 徽章 :mod (s10d / 侦探) :mod (s10t / 通信-01)
        :ARG1-of (s10c / 捡回-01 :ARG0 s10p :aspect performance))
    :purpose (s10x / 通信-01
        :ARG0 (s10a / and :op1 s10p :op2 (s10k / individual-person :name (s10kn / name :op1 "柯南")))
        :aspect activity)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / consecutive
    :op1 (s11k / 杀-01
        :ARG1 (s11m / 男子 :quant 1 :unit (s11u / 名))
        :place (s11l / 图书馆)
        :temporal (s11t / 之后)
        :aspect performance)
    :op2 (s11c / 声称-01
        :ARG0 (s11r / 人 :place (s11s / 上 :op1 (s11d / 岛)))
        :ARG1 (s11i / identity-91
            :ARG1 (s11n / 人 :mod (s11o / 那个))
            :ARG2 (s11e / individual-person :name (s11en / name :op1 "一之濑" :op2 "惠一")
                :ARG1-of (s11y / identity-91
                    :ARG2 (s11z / 者 :ARG0-of (s11g / 掌权-01 :place (s11h / 上 :op1 s11d) :aspect state))
                    :aspect state))
            :quote s11c
            :aspect state)
        :mod (s11w / 都)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12f / 发现-01
    :ARG0 (s12j / individual-person :name (s12jn / name :op1 "金田一"))
    :ARG1 (s12i / identity-91
        :ARG1 (s12z / 真凶
            :ARG0-of (s12c / 声称-01
                :ARG1 (s12q / identity-91
                    :ARG1 s12z
                    :ARG2 (s12m / individual-person :name (s12mn / name :op1 "鸟羽" :op2 "美鹤")
                        :ARG1-of (s12y / identity-91
                            :ARG2 (s12r / 母亲 :ARG3-of (s12h / have-rel-role-91
                                :ARG2 (s12s / individual-person :name (s12sn / name :op1 "鸟羽" :op2 "美佐"))))
                            :aspect state))
                    :quote s12c
                    :aspect state)
                :aspect performance))
        :ARG2 s12m
        :aspect state)
    :temporal (s12t / 终于)
    :temporal (s12b / 后 :op1 (s12d / 调查-01 :aspect activity))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13d / 带走-01
        :ARG0 (s13r / individual-person :name (s13rn / name :op1 "日冲龙平")
            :ARG1-of (s13y / identity-91
                :ARG2 (s13l / 领袖 :mod (s13k / 矿工))
                :aspect state))
        :ARG1 (s13m / individual-person :name (s13mn / name :op1 "美鹤"))
        :temporal (s13t / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 袭击-01
    :ARG1 (s14i / island :name (s14in / name :op1 "夕闇岛")
        :ARG1-of (s14s / 所在-01 :ARG0 (s14k / individual-person :name (s14kn / name :op1 "柯南")) :aspect state))
    :instrument (s14b / 炸弹)
    :manner (s14m / 接连)
    :temporal (s14t / 同时 :op1 (s14j / 解破-00
        :ARG0 (s14g / individual-person :name (s14gn / name :op1 "金田一"))
        :ARG1 (s14c / 案件)
        :aspect process))
    :aspect process)

# ::snt 15
# sentence level graph:
(s15z / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15b / 轮船)
        :op2 (s15c / 餐厅 :place (s15d / 海上))
        :op3 (s15e / 馆 :topic (s15f / 数据 :mod (s15g / 乡土))))
    :mod (s15m / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 发现-01
    :ARG0 (s16k / individual-person :name (s16kn / name :op1 "柯南"))
    :ARG1 (s16m / 矿坑 :quant 1 :unit (s16u / 个) :ARG0-of (s16w / 废弃-01 :aspect state))
    :place (s16x / 下 :op1 (s16z / 馆 :topic (s16d / 资料 :mod (s16e / 乡土))
        :ARG1-of (s16y / 炸毁-01 :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17s / 神隐-00
    :ARG0 (s17t / 团 :mod (s17d / 侦探) :mod (s17s2 / 少年))
    :temporal (s17w / 当晚)
    :temporal (s17x / 时 :op1 (s17c / 调查-01
        :ARG0 s17t
        :ARG1 (s17m / 矿坑 :ARG0-of (s17f / 废弃-01 :aspect state))
        :aspect activity))
    :mod (s17y / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18f / 发现-01
        :ARG0 (s18k / individual-person :name (s18kn / name :op1 "柯南"))
        :ARG1 (s18t / 尸体 :possessor (s18b / and
            :op1 (s18j / individual-person :name (s18jn / name :op1 "箍" :op2 "山彻")
                :ARG1-of (s18i / identity-91
                    :ARG2 (s18r / 记者 :ARG0-of (s18d / 调查-01
                        :ARG1 (s18c / 惨剧 :temporal (s18q / 前 :op1 (s18u / temporal-quantity :quant 25 :unit (s18y / 年))))
                        :aspect activity))
                    :aspect state))
            :op2 (s18m / individual-person :name (s18mn / name :op1 "宫濑")
                :ARG1-of (s18h / have-rel-role-91 :ARG2 s18j :ARG3 (s18l / 导师)))))
        :temporal (s18z / 之后)
        :manner (s18x / 接连)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18p / 附近 :op1 s18t)
        :ARG2 (s18o / 炸弹)
        :mod (s18v / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19f / 发现-01
    :ARG0 (s19k / individual-person :name (s19kn / name :op1 "柯南"))
    :ARG1 (s19e / exist-91
        :ARG1 (s19s / 事件 :ARG1-of (s19i / identity-91
            :ARG2 (s19a / 袭击-01 :instrument (s19b / 炸弹) :aspect performance)
            :aspect state))
        :ARG2 (s19n / 犯人 :quant 2 :unit (s19u / 个)
            :ARG1-of (s19y / identity-91
                :ARG2 (s19c / and
                    :op1 (s19z / 真凶)
                    :op2 (s19d / 者 :ARG0-of (s19g / 抄袭-01 :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19m / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20f / 找出-01
        :ARG0 (s20k / individual-person :name (s20kn / name :op1 "柯南"))
        :ARG1 (s20i / identity-91
            :ARG1 (s20z / 者 :ARG0-of (s20g / 抄袭-01 :aspect performance))
            :ARG2 (s20c / individual-person :name (s20cn / name :op1 "仓本" :op2 "高史")
                :ARG1-of (s20r / have-rel-role-91
                    :ARG2 (s20m / individual-person :name (s20mn / name :op1 "木本" :op2 "阳司")
                        :ARG1-of (s20y / identity-91
                            :ARG2 (s20h / 者 :ARG0-of (s20q / 掌权-01 :place (s20d / 上 :op1 (s20e / 岛屿)) :aspect state))
                            :aspect state))
                    :ARG3 (s20s / 秘书)))
            :aspect state)
        :temporal (s20t / 最终)
        :aspect performance)
    :ARG2 (s20x / 掳走-01
        :ARG0 (s20w / 真凶 :mod (s20a / 袭击-01 :instrument (s20p / 炸弹) :aspect performance))
        :ARG1 s20m
        :temporal (s20u / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 发现-01
        :ARG0 (s21j / individual-person :name (s21jn / name :op1 "金田一"))
        :ARG1 (s21g / 女孩 :quant 1 :unit (s21u / 个)
            :ARG0-of (s21m / 目击-01
                :ARG1 (s21s / 事件 :ARG1-of (s21i / identity-91 :ARG2 (s21h / 杀人-01 :aspect performance) :aspect state))
                :aspect performance)
            :ARG0-of (s21l / 失忆-00 :aspect state))
        :place (s21p / 上 :op1 (s21b / 海滩))
        :temporal (s21t / 后 :op1 (s21c0 / 解决-01
            :ARG0 s21j
            :ARG1 (s21e / 事件 :ARG1-of (s21k / 杀-01
                :ARG1 (s21z / individual-person :name (s21zn / name :op1 "一之濑" :op2 "惠一"))
                :aspect performance))
            :aspect performance))
        :aspect performance)
    :op2 (s21c / 声称-01
        :ARG0 (s21d / 民 :place (s21q / 岛))
        :ARG1 (s21y / identity-91
            :ARG1 (s21w / 者 :ARG0-of (s21x / 死-01 :quote s21c :aspect performance) :possessor s21s)
            :ARG2 (s21v / individual-person :name (s21vn / name :op1 "双叶" :op2 "要")
                :ARG1-of (s21r / identity-91
                    :ARG2 (s21o / 者 :ARG0-of (s21n / 掌权-01 :aspect state) :mod (s21y2 / 另一个))
                    :aspect state))
            :quote s21c
            :aspect state)
        :mod (s21aa / 都)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22f / 找出-01
        :ARG0 (s22j / individual-person :name (s22jn / name :op1 "金田一"))
        :ARG1 (s22i / identity-91
            :ARG1 (s22z / 真凶)
            :ARG2 (s22h / individual-person :name (s22hn / name :op1 "须永" :op2 "秀雄"))
            :aspect state)
        :medium (s22c / 证词 :possessor (s22g / 女孩 :ARG0-of (s22l / 失忆-00 :aspect state)))
        :aspect performance)
    :ARG2 (s22t / 逃走-01 :ARG0 s22h :aspect performance))

# ::snt 23
# sentence level graph:
(s23c / 参加-01
    :ARG0 (s23k / individual-person :name (s23kn / name :op1 "柯南"))
    :ARG1 (s23b / 宴会 :ARG1-of (s23j / 举办-01
        :ARG0 (s23z / 者 :ARG0-of (s23q / 掌权-01 :place (s23i / island :name (s23in / name :op1 "夕闇岛")) :aspect state))
        :aspect performance))
    :purpose (s23d / 调查-01
        :ARG0 s23k
        :ARG1 (s23e / 惨剧 :temporal (s23f / 前 :op1 (s23t / temporal-quantity :quant 25 :unit (s23u / 年))))
        :aspect activity)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24k / 杀-01
    :ARG1 (s24a / and
        :op1 (s24m / individual-person :name (s24mn / name :op1 "土田" :op2 "幸惠")
            :ARG1-of (s24r / have-rel-role-91
                :ARG2 (s24f / individual-person :name (s24fn / name :op1 "土田" :op2 "文子")
                    :ARG1-of (s24y / identity-91 :ARG2 (s24z / 者 :ARG0-of (s24q / 掌权-01 :aspect state)) :aspect state))
                :ARG3 (s24d / 女儿)))
        :op2 (s24n / individual-person :name (s24nn / name :op1 "水川" :op2 "英二")
            :ARG1-of (s24s / have-rel-role-91
                :ARG2 (s24h / individual-person :name (s24hn / name :op1 "水川" :op2 "助吉")
                    :ARG1-of (s24w / identity-91 :ARG2 (s24x / 者 :ARG0-of (s24v / 掌权-01 :aspect state)) :aspect state))
                :ARG3 (s24e / 儿子))))
    :place (s24p / 上 :op1 (s24b / 宴会))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25f / 发现-01
        :ARG0 (s25k / individual-person :name (s25kn / name :op1 "柯南"))
        :ARG1 (s25i / identity-91
            :ARG1 (s25z / 真凶)
            :ARG2 (s25m / individual-person :name (s25mn / name :op1 "土田" :op2 "明美")
                :ARG1-of (s25r / have-rel-role-91
                    :ARG2 (s25w / individual-person :name (s25wn / name :op1 "土田" :op2 "文子"))
                    :ARG3 (s25d / 女儿)))
            :aspect state)
        :temporal (s25t / 最终)
        :aspect performance)
    :ARG2 (s25j / identity-91
        :ARG1 (s25s / 者 :ARG0-of (s25g / 指使-01 :ARG1 s25m :aspect performance))
        :ARG2 (s25q / individual-person :name (s25qn / name :op1 "浅见" :op2 "京太郎")
            :ARG1-of (s25y / identity-91
                :ARG2 (s25h / 真凶 :mod (s25a / 袭击-01 :instrument (s25o / 炸弹) :aspect performance))
                :aspect state))
        :mod (s25c / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26g / 掳走-01
    :ARG0 (s26k / individual-person :name (s26kn / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26f / individual-person :name (s26fn / name :op1 "土田" :op2 "文子"))
        :op2 (s26h / individual-person :name (s26hn / name :op1 "水川" :op2 "助吉")))
    :temporal (s26t / 时 :op1 (s26z / 逃走-01 :ARG0 s26k :aspect performance))
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27d / 带到-01
    :ARG0 (s27r / individual-person :name (s27rn / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s27j / individual-person :name (s27jn / name :op1 "金田一"))
    :ARG2 (s27g / 公馆 :possessor (s27m / individual-person :name (s27mn / name :op1 "三井" :op2 "镇长")))
    :mod (s27b / 便)
    :temporal (s27t / 后 :op1 (s27p / 侦破-01 :ARG0 s27j :ARG1 (s27c / 案件) :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG1 (s28g / 包围-01
        :ARG0 (s28k / 矿工)
        :ARG1 (s28c / 公馆)
        :mod (s28m / 便)
        :temporal (s28t / 后 :op1 (s28i / 进入-01
            :ARG0 (s28j / individual-person :name (s28jn / name :op1 "金田一"))
            :ARG1 s28c
            :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / consecutive
    :op1 (s29f / 发现-01
        :ARG0 (s29j / individual-person :name (s29jn / name :op1 "金田一"))
        :ARG1 (s29t / 尸体 :quant 1 :unit (s29u / 具))
        :mod (s29m / 还)
        :aspect performance)
    :op2 (s29c / 声称-01
        :ARG0 (s29g / 人 :ARG2-of (s29n / include-91
            :ARG1 (s29b / and
                :op1 (s29r / individual-person :name (s29rn / name :op1 "日冲" :op2 "龙平"))
                :op2 (s29e / 等))))
        :ARG1 (s29i / identity-91
            :ARG1 (s29z / 者 :ARG0-of (s29d / 死-01 :quote s29c :aspect performance))
            :ARG2 (s29s / individual-person :name (s29sn / name :op1 "三井" :op2 "镇长"))
            :quote s29c
            :aspect state)
        :mod (s29o / 则)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30f / 发现-01
    :ARG0 (s30p / person :refer-person 3rd :refer-number plural)
    :ARG1 (s30t / individual-person :name (s30tn / name :op1 "土田" :op2 "文子"))
    :mod (s30y / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31f / 揭露-01
    :ARG0 (s31j / individual-person :name (s31jn / name :op1 "金田一"))
    :ARG1 (s31i / identity-91
        :ARG1 (s31z / 真凶)
        :ARG2 (s31r / individual-person :name (s31rn / name :op1 "日冲" :op2 "龙平"))
        :aspect state)
    :temporal (s31t / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32c / consecutive
    :op1 (s32k / 困-01
        :ARG0 (s32r / individual-person :name (s32rn / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s32g / 人 :ARG2-of (s32n / include-91
            :ARG1 (s32a / and
                :op1 (s32j / individual-person :name (s32jn / name :op1 "金田一"))
                :op2 (s32e / 等))))
        :ARG2 (s32z / 中 :op1 (s32x / 小屋 :mod (s32b / 炸弹)))
        :temporal (s32t / 随即)
        :aspect performance)
    :op2 (s32s / 救出-01
        :ARG0 (s32m / individual-person :name (s32mn / name :op1 "鸟羽" :op2 "美鹤"))
        :ARG1 s32g
        :mod (s32h / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33b / 表明-01
    :ARG0 (s33m / individual-person :name (s33mn / name :op1 "鸟羽" :op2 "美鹤"))
    :ARG1 (s33i / identity-91
        :ARG1 s33m
        :ARG2 (s33y / individual-person :name (s33yn / name :op1 "鸟羽" :op2 "美悠")
            :ARG1-of (s33r / have-rel-role-91
                :ARG2 (s33s / individual-person :name (s33sn / name :op1 "鸟羽" :op2 "美佐"))
                :ARG3 (s33j / 姊姊)))
        :mod (s33q / 其实)
        :aspect state)
    :temporal (s33t / 之后)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34g / 游戏 :mod (s34t / 此))
    :ARG2 (s34j / 结局 :quant 2 :unit (s34u / 个)
        :ARG1-of (s34i / identity-91
            :ARG2 (s34a / and
                :op1 (s34c / 结局 :mod (s34k / individual-person :name (s34kn / name :op1 "柯南")))
                :op2 (s34d / 结局 :mod (s34m / individual-person :name (s34mn / name :op1 "金田一"))))
            :mod (s34f / 分别)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35z / 知道-01
    :ARG0 (s35k / individual-person :name (s35kn / name :op1 "柯南"))
    :ARG1 (s35i / identity-91
        :ARG1 (s35o / island :name (s35on / name :op1 "另" :op2 "一个" :op3 "夕闇岛") :mod (s35s / 所谓))
        :ARG2 (s35h / island :name (s35hn / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s35j / 结局 :mod (s35m / individual-person :name (s35mn / name :op1 "柯南")))
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36c / 来到-01
        :ARG0 (s36p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s36h / island :name (s36hn / name :op1 "日暮" :op2 "岛"))
        :reason (s36t / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s36b / 破案-01
        :ARG0 (s36d / and :op1 s36p :op2 (s36j / individual-person :name (s36jn / name :op1 "金田一")))
        :manner (s36m / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37k / 杀-01
        :ARG1 (s37x / individual-person :name (s37xn / name :op1 "熊田" :op2 "巡警"))
        :instrument (s37z / 炸弹)
        :mod (s37q / 却)
        :temporal (s37t / 时 :op1 (s37s / 说出-01
            :ARG0 s37x
            :ARG1 (s37c / 惨剧 :temporal (s37f / 前 :op1 (s37u / temporal-quantity :quant 25 :unit (s37y / 年))))
            :aspect performance))
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38f / 发现-01
    :ARG0 (s38p / person :refer-person 3rd :refer-number plural)
    :ARG1 (s38b / 炸弹 :quant (s38q / 大量))
    :place (s38m / 矿坑 :place (s38d / 地下))
    :mod (s38h / 还)
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39c / 合作-01
        :ARG0 (s39p / 人 :quant 2)
        :ARG1 (s39d / 侦破-01 :ARG0 s39p :ARG1 (s39e / 案件) :aspect performance)
        :aspect performance)
    :op2 (s39f / 发现-01
        :ARG0 s39p
        :ARG1 (s39i / identity-91
            :ARG1 (s39z / 真凶)
            :ARG2 (s39k / individual-person :name (s39kn / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39j / identity-91
        :ARG1 s39k
        :ARG2 (s39r / individual-person :name (s39rn / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s39y / identity-91
                :ARG2 (s39g / 者 :ARG0-of (s39q / 掌权-01 :place (s39o / island :name (s39on / name :op1 "夕闇岛")) :aspect state)
                    :ARG1-of (s39h / have-degree-91 :ARG2 (s39v / 高) :ARG3 (s39m / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40d / 击败-01
    :ARG0 (s40k / individual-person :name (s40kn / name :op1 "柯南"))
    :ARG1 (s40j / individual-person :name (s40jn / name :op1 "浅见" :op2 "京太郎"))
    :temporal (s40t / 之后)
    :mod (s40y / 亦)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41z / 知道-01
    :ARG0 (s41j / individual-person :name (s41jn / name :op1 "金田一"))
    :ARG1 (s41i / identity-91
        :ARG1 (s41d / 岛屿 :ARG1-of (s41s / 所在-01 :ARG0 (s41p / person :refer-person 3rd :refer-number plural) :aspect state))
        :ARG2 (s41h / island :name (s41hn / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s41g / 结局 :mod (s41m / individual-person :name (s41mn / name :op1 "金田一")))
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42c / 回到-01
        :ARG0 (s42p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s42i / island :name (s42in / name :op1 "夕闇岛"))
        :reason (s42t / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s42b / 破案-01
        :ARG0 (s42d / and :op1 s42p :op2 (s42k / individual-person :name (s42kn / name :op1 "柯南")))
        :manner (s42m / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43k / 杀-01
        :ARG1 (s43x / individual-person :name (s43xn / name :op1 "熊田" :op2 "巡警"))
        :mod (s43q / 却)
        :temporal (s43t / 时 :op1 (s43s / 说出-01
            :ARG0 s43x
            :ARG1 (s43c / 惨剧 :temporal (s43f / 前 :op1 (s43u / temporal-quantity :quant 25 :unit (s43y / 年))))
            :aspect performance))
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44f / 遇到-01
    :ARG0 (s44p / person :refer-person 3rd :refer-number plural)
    :ARG1 (s44m / individual-person :name (s44mn / name :op1 "鸟羽" :op2 "美悠"))
    :mod (s44h / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45c / 合作-01
        :ARG0 (s45p / 人 :quant 2)
        :ARG1 (s45d / 侦破-01 :ARG0 s45p :ARG1 (s45e / 案件) :aspect performance)
        :aspect performance)
    :op2 (s45f / 发现-01
        :ARG0 s45p
        :ARG1 (s45i / identity-91
            :ARG1 (s45z / 真凶)
            :ARG2 (s45k / individual-person :name (s45kn / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45j / identity-91
        :ARG1 s45k
        :ARG2 (s45r / individual-person :name (s45rn / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s45y / identity-91
                :ARG2 (s45g / 者 :ARG0-of (s45q / 掌权-01 :place (s45o / island :name (s45on / name :op1 "夕闇岛")) :aspect state)
                    :ARG1-of (s45h / have-degree-91 :ARG2 (s45v / 高) :ARG3 (s45m / 最)))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46d / 带走-01
        :ARG0 (s46r / individual-person :name (s46rn / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46y / individual-person :name (s46yn / name :op1 "日冲" :op2 "龙一"))
        :mod (s46q / 却)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47d / 击败-01
    :ARG0 (s47j / individual-person :name (s47jn / name :op1 "金田一"))
    :ARG1 (s47r / individual-person :name (s47rn / name :op1 "日冲" :op2 "龙平"))
    :temporal (s47t / 最终)
    :mod (s47c / 成功)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48z / 知道-01
    :ARG0 (s48p / 人 :quant 2)
    :ARG1 (s48i / identity-91
        :ARG1 (s48c / 惨剧 :temporal (s48f / 前 :op1 (s48t / temporal-quantity :quant 25 :unit (s48u / 年))))
        :ARG2 (s48a / and
            :op1 (s48d / 找到-01
                :ARG0 (s48x / island :name (s48xn / name :op1 "夕闇岛"))
                :ARG1 (s48g / 金矿)
                :aspect performance)
            :op2 (s48k / 杀-01
                :ARG0 (s48h / island :name (s48hn / name :op1 "日暮" :op2 "岛")
                    :ARG1-of (s48l / 领导-01 :ARG0 (s48r / individual-person :name (s48rn / name :op1 "日冲" :op2 "龙一")) :aspect state))
                :ARG1 (s48b / and
                    :op1 (s48e / 者 :ARG0-of (s48q / 掌权-01 :place s48x :aspect state))
                    :op2 (s48m / 居民))
                :mod (s48v / 全部)
                :aspect performance)
            :op3 (s48w / 抢-04
                :ARG0 s48h
                :ARG2 s48g
                :aspect performance)
            :op4 (s48y / 改为-01
                :ARG0 s48h
                :ARG1 (s48n / 名称 :possessor (s48o / 岛屿))
                :ARG2 (s48s / island :name (s48sn / name :op1 "夕闇岛"))
                :mod (s48j / 更)
                :aspect performance))
        :aspect state)
    :temporal (s48t2 / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i / identity-91
        :ARG1 (s49g / 人 :ARG2-of (s49n / include-91
            :ARG1 (s49b / and
                :op1 (s49r / individual-person :name (s49rn / name :op1 "日冲" :op2 "龙平"))
                :op2 (s49e / 等))))
        :ARG2 (s49z / 者 :ARG0-of (s49y / 生还-01 :place (s49x / island :name (s49xn / name :op1 "夕闇岛")) :aspect performance))
        :aspect state)
    :op2 (s49c / 报复-01
        :ARG0 (s49p / person :refer-person 3rd :refer-number plural)
        :ARG2 (s49h / 者 :ARG0-of (s49q / 掌权-01 :place (s49o / island :name (s49on / name :op1 "日暮" :op2 "岛")) :aspect state)
            :example (s49d / and
                :op1 (s49k / individual-person :name (s49kn / name :op1 "日冲" :op2 "龙一"))
                :op2 (s49f / 等)))
        :manner (s49m / 方式 :ARG1-of (s49t / identity-91
            :ARG2 (s49u / 重现-01
                :ARG1 (s49v / 惨剧 :temporal (s49w / 前 :op1 (s49j / temporal-quantity :quant 25 :unit (s49l / 年))))
                :aspect performance)
            :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50b / have-reason-91
    :ARG1 (s50f / 发展-05
        :ARG0 (s50j / 主线 :mod (s50s / 故事) :possessor s50g)
        :manner (s50x / 形式 :mod (s50d / 单线))
        :aspect process)
    :ARG2 (s50c / 进行-04
        :ARG0 (s50g / 游戏 :mod (s50t / 此))
        :manner (s50h / 形式 :ARG1-of (s50i / identity-91
            :ARG2 (s50k / 小说 :mod (s50m / 视觉))
            :aspect state))
        :aspect process))

# ::snt 51
# sentence level graph:
(s51c / 进行-04
    :ARG0 (s51g / 游戏 :quant (s51q / 大部分))
    :manner (s51h / 形式 :ARG1-of (s51i / identity-91 :ARG2 (s51k / 侦查-01 :aspect activity) :aspect state))
    :mod (s51d / 都)
    :aspect process)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52n / 需要-02
        :ARG0 (s52p / 玩家)
        :ARG2 (s52t / 触-01
            :ARG0 s52p
            :ARG1 (s52r / 荧幕)
            :manner (s52q / 轻)
            :purpose (s52s / 选择-01 :ARG0 s52p :ARG1 (s52z / 指令) :aspect performance)
            :aspect performance)
        :topic (s52k / 侦查-01 :aspect activity)
        :aspect state)
    :op2 (s52i / identity-91
        :ARG1 s52z
        :ARG2 (s52b / and
            :op1 (s52c / 指令 :purpose (s52d / 对话-01 :aspect activity))
            :op2 (s52e / 指令 :purpose (s52f / 移动-01 :aspect activity))
            :op3 (s52g / 指令 :purpose (s52h / 调查-01 :aspect activity))
            :op4 (s52j / 指令 :purpose (s52l / 检查-01 :ARG1 (s52m / 词 :mod (s52o / 关键)) :aspect activity))
            :op5 (s52u / 指令 :mod (s52v / 特别)))
        :mod (s52w / 分别)
        :aspect state))

# ::snt 53
# sentence level graph:
(s53z / 让-02
    :ARG0 (s53g / 指令 :purpose (s53d / 对话-01 :aspect activity))
    :ARG1 (s53p / 玩家)
    :ARG2 (s53a / and
        :op1 (s53c / 沟通-01
            :ARG0 s53p
            :ARG1 (s53j / 角色 :ARG0-of (s53k / 不同-01 :aspect state))
            :aspect performance)
        :op2 (s53h / 获取-01
            :ARG0 s53p
            :ARG1 (s53o / or
                :op1 (s53i / 信息 :mod (s53m / 一定))
                :op2 (s53y / 意见))
            :mod (s53b / 并)
            :aspect performance))
    :aspect state)

# ::snt 54
# sentence level graph:
(s54z / 让-02
    :ARG0 (s54g / 指令 :purpose (s54d / 移动-01 :aspect activity))
    :ARG1 (s54p / 玩家)
    :ARG2 (s54m / 移动-01
        :ARG0 s54p
        :direction (s54c / 地点 :ARG0-of (s54k / 不同-01 :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55z / 让-02
    :ARG0 (s55g / 指令 :purpose (s55d / 调查-01 :aspect activity))
    :ARG1 (s55p / 玩家)
    :ARG2 (s55m / 调查-01
        :ARG0 s55p
        :ARG1 (s55c / 事物 :ARG0-of (s55k / 可疑-01 :aspect state)
            :part-of (s55s / 所在地 :possessor s55p))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56z / 让-02
    :ARG0 (s56g / 指令 :purpose (s56d / 检查-01 :ARG1 (s56e / 词 :mod (s56f / 关键)) :aspect activity))
    :ARG1 (s56p / 玩家)
    :ARG2 (s56m / 检查-01
        :ARG0 s56p
        :ARG1 (s56c / 词 :mod (s56h / 关键)
            :ARG1-of (s56k / 得-01 :ARG0 s56p :aspect performance)
            :ARG1-of (s56i / identity-91
                :ARG2 (s56a / and :op1 (s56x / 证据) :op2 (s56y / 证言) :op3 (s56w / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i / identity-91
    :ARG1 (s57z / 指令 :mod (s57t / 特别))
    :ARG2 (s57o / or
        :op1 (s57g / 指令 :purpose (s57q / 启动-01
            :ARG1 (s57d / 对决-01 :ARG0 (s57a / and :op1 (s57r / 主角) :op2 (s57f / 真凶)) :aspect performance)
            :aspect performance))
        :op2 (s57u / 使用-01 :ARG1 (s57b / 徽章 :mod (s57c / 通信-01)) :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58a / and
    :op1 (s58u / 使用-01
        :ARG0 (s58g / 游戏 :mod (s58t / 此))
        :ARG1 (s58s / 系统 :part (s58w / 词 :mod (s58v / 关键)))
        :aspect state)
    :op2 (s58y / 让-02
        :ARG0 s58s
        :ARG1 (s58p / 玩家)
        :ARG2 (s58c / 结合-02
            :ARG0 s58p
            :ARG1 (s58k / 词 :mod (s58m / 相关) :mod (s58n / 关键))
            :purpose (s58d / 得出-01
                :ARG0 s58p
                :ARG1 (s58e / 词 :quant 1 :unit (s58f / 个) :mod (s58h / 新) :mod (s58i / 关键))
                :aspect performance)
            :aspect performance)
        :ARG1-of (s58x / subtract-91
            :ARG2 (s58j / 让-02
                :ARG1 s58p
                :ARG2 (s58l / 检查-01
                    :ARG0 s58p
                    :ARG1 (s58o / 词 :mod (s58q / 关键) :ARG1-of (s58r / 得-01 :ARG0 s58p :aspect performance))
                    :aspect performance)
                :aspect state))
        :mod (s58z / 还)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59c / 包含-01
    :ARG0 (s59g / 游戏 :mod (s59t / 此))
    :ARG1 (s59d / 调查 :quant 3 :unit (s59u / 种) :ARG0-of (s59e / 特殊-01 :aspect state)
        :ARG1-of (s59i / identity-91
            :ARG2 (s59a / and
                :op1 (s59f / 调查 :instrument (s59h / 俯视图))
                :op2 (s59j / 调查 :mod (s59k / 3D))
                :op3 (s59l / 调查 :mod (s59m / 笔记)))
            :mod (s59n / 分别)
            :aspect state))
    :ARG1-of (s59s / subtract-91 :ARG2 (s59o / thing) :aspect state)
    :mod (s59p / 还)
    :aspect state)

# ::snt 60
# sentence level graph:
(s60i / identity-91
    :ARG1 (s60d / 调查 :instrument (s60h / 俯视图))
    :ARG2 (s60c / 调查-01
        :ARG0 (s60x / implicit-argument)
        :ARG1 (s60s / 所在地
            :possessor (s60a / and :op1 (s60r / 人) :op2 (s60w / 物)
                :ARG0-of (s60k / 不同-01 :aspect state))
            :temporal (s60t / 时 :op1 (s60f / 发生-01 :ARG1 (s60n / 凶案) :aspect performance)))
        :instrument (s60b / 俯视图 :ARG1-of (s60u / 利用-01 :aspect performance))
        :aspect activity)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61i / identity-91
    :ARG1 (s61d / 调查 :mod (s61h / 3D))
    :ARG2 (s61r / have-reason-91
        :ARG1 (s61z / 让-02
            :ARG1 (s61p / 玩家)
            :ARG2 (s61c / 检查-01
                :ARG0 s61p
                :ARG1 (s61b / 部分 :mod (s61m / 每个) :part (s61e / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61s / 显示-02
            :ARG1 s61e
            :manner (s61x / 形式 :mod (s61y / 立体))
            :aspect performance))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62i / identity-91
    :ARG1 (s62d / 调查 :mod (s62h / 笔记))
    :ARG2 (s62a / and
        :op1 (s62c / 检查-01 :ARG1 (s62w / 物品) :aspect performance)
        :op2 (s62f / 填写-01 :ARG1 (s62e / 答案) :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63j / 进入-01
    :ARG0 (s63g / 游戏)
    :ARG1 (s63s / 阶段 :temporal-of (s63r / 解决-01 :aspect activity))
    :mod (s63m / 就)
    :temporal (s63t / 后 :op1 (s63u / 使用-01
        :ARG0 (s63p / 玩家)
        :ARG1 (s63z / 指令 :mod (s63y / 特别))
        :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64f / 分为-01
    :ARG1 (s64s / 阶段 :temporal-of (s64r / 解决-01 :aspect activity))
    :ARG2 (s64p / 部分 :quant 2
        :ARG1-of (s64i / identity-91
            :ARG2 (s64a / and
                :op1 (s64c / 组织-02 :ARG1 (s64g / 概念图) :aspect activity)
                :op2 (s64d / 对峙-01 :ARG0 (s64h / 犯人) :aspect activity))
            :aspect state))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65n / 需要-02
    :ARG0 (s65p / 玩家)
    :ARG2 (s65f / 放置-01
        :ARG0 s65p
        :ARG1 (s65c / 词 :mod (s65m / 关键) :ARG0-of (s65k / 不同-01 :aspect state))
        :ARG2 (s65w / 位置 :ARG0-of (s65x / 不同-01 :aspect state) :part (s65g / 概念图))
        :aspect performance)
    :topic (s65z / 组织-02 :ARG1 s65g :aspect activity)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66n / 需要-02
    :ARG0 (s66p / 玩家)
    :ARG2 (s66f / 出示-01
        :ARG0 s66p
        :ARG1 (s66c / 证物 :ARG0-of (s66k / 不同-01 :aspect state))
        :purpose (s66r / 反驳-01
            :ARG0 s66p
            :ARG2 (s66z / 自辩-00 :possessor (s66h / 犯人))
            :aspect performance)
        :aspect performance)
    :topic (s66d / 对峙-01 :ARG0 s66h :aspect activity)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67k / 扣减-00
    :ARG1 (s67s / 生命条 :possessor (s67p / 玩家))
    :mod (s67m / 就)
    :temporal (s67t / 时 :op1 (s67c / 出示-01
        :ARG0 s67p
        :ARG1 (s67w / 词 :mod (s67v / 关键) :mod (s67e / 错误))
        :aspect performance))
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68c / have-condition-91
    :ARG1 (s68e / 结束-01 :ARG1 (s68g / 游戏) :aspect performance)
    :ARG2 (s68d / 下跌-02
        :ARG0 (s68s / 生命条)
        :ARG1 (s68q / energy-quantity :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69a / and
    :op1 (s69f / 附设-01
        :ARG0 (s69g / 游戏 :mod (s69t / 此))
        :ARG1 (s69s / 游戏 :mod (s69m / 小) :quant (s69q / 不少))
        :mod (s69y / 亦)
        :aspect state)
    :op2 (s69i / 包括-01
        :ARG0 s69s
        :ARG1 (s69b / and
            :op1 (s69c / 游戏 :topic (s69d / 足球))
            :op2 (s69e / 游戏 :topic (s69h / 滑板))
            :op3 (s69j / 游戏 :topic (s69k / 拆除-01 :ARG1 (s69l / 炸弹 :mod (s69n / 定时)) :aspect activity))
            :op4 (s69o / 游戏 :topic (s69p / 解除-01 :ARG1 (s69r / 锁) :aspect activity)))
        :aspect state))

# ::snt 70
# sentence level graph:
(s70i / identity-91
    :ARG1 (s70g / 游戏 :topic (s70f / 足球))
    :ARG2 (s70c / 控制-01
        :ARG0 (s70x / implicit-argument)
        :ARG1 (s70k / individual-person :name (s70kn / name :op1 "柯南")
            :ARG0-of (s70t / 踢-01
                :ARG1 (s70b / 足球)
                :direction (s70d / 上 :op1 (s70e / 标靶))
                :purpose (s70s / 得分-01 :ARG0 s70k :aspect performance)
                :aspect performance))
        :temporal (s70n / 内 :op1 (s70m / 时间 :mod (s70q / 一定)))
        :aspect activity)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i / identity-91
    :ARG1 (s71g / 游戏 :topic (s71f / 滑板))
    :ARG2 (s71c / 控制-01
        :ARG0 (s71x / implicit-argument)
        :ARG1 (s71k / individual-person :name (s71kn / name :op1 "柯南")
            :ARG0-of (s71a / consecutive
                :op1 (s71b / 避过-01 :ARG1 (s71o / 障碍物) :aspect performance)
                :op2 (s71d / 到达-01 :ARG1 (s71e / 终点) :temporal (s71t / 尽快) :aspect performance)))
        :aspect activity)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i / identity-91
    :ARG1 (s72g / 游戏 :topic (s72f / 拆除-01 :ARG1 (s72b / 炸弹 :mod (s72d / 定时)) :aspect activity))
    :ARG2 (s72c / 拆除-01
        :ARG0 (s72x / implicit-argument)
        :ARG1 (s72e / 炸弹)
        :temporal (s72n / 内 :op1 (s72m / 时间 :mod (s72q / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i / identity-91
    :ARG1 (s73g / 游戏 :topic (s73f / 解除-01 :ARG1 (s73l / 锁) :aspect activity))
    :ARG2 (s73c / 重组-01
        :ARG1 (s73t / 轨道)
        :cause-of (s73a / consecutive
            :op1 (s73p / 通过-02 :ARG0 (s73b / 球) :ARG1 s73t :aspect performance)
            :op2 (s73d / 到达-01 :ARG0 s73b :ARG1 (s73e / 终点) :aspect performance))
        :purpose (s73h / 解除-01 :ARG1 (s73k / 锁) :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74d / 宣布-01
        :ARG0 (s74c / company :name (s74cn / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
        :ARG1 (s74i / identity-91
            :ARG1 (s74g / 游戏 :mod (s74t / 此))
            :ARG2 (s74y / 游戏 :quant 1 :unit (s74u / 个) :mod (s74m / 冒险) :mod (s74n / 解谜)
                :medium (s74p / product :name (s74pn / name :op1 "任天堂" :op2 "DS")))
            :quote s74d
            :aspect state)
        :place (s74h / 中 :op1 (s74z / 招待会 :mod (s74w / 新闻 :mod (s74x / 游戏))))
        :temporal (s74r / date-entity :year 2008 :month 11 :day 28)
        :aspect performance)
    :op2 (s74e / 表示-01
        :ARG0 s74c
        :ARG1 (s74b / and
            :op1 (s74f / 发布-01
                :ARG1 s74g
                :temporal (s74s / date-entity :year 2009 :month 2 :day 5)
                :quote s74e
                :aspect performance)
            :op2 (s74j / identity-91
                :ARG1 (s74k / 价格 :possessor s74g)
                :ARG2 (s74q / monetary-quantity :quant 5040 :unit (s74o / 円) :mod (s74v / 含税))
                :quote s74e
                :aspect state))
        :aspect performance))

# ::snt 75
# sentence level graph:
(s75i / identity-91
    :ARG1 (s75g / 游戏 :mod (s75t / 此))
    :ARG2 (s75y / 游戏 :place-of (s75c / 合作-01
        :ARG0 (s75a / and
            :op1 (s75k / individual-person :name (s75kn / name :op1 "江户川" :op2 "柯南"))
            :op2 (s75j / individual-person :name (s75jn / name :op1 "金田一一"))
            :ARG1-of (s75e / identity-91
                :ARG2 (s75d / 侦探 :quant 2 :mod (s75m / 名) :place (s75q / 界 :mod (s75r / 漫画 :mod (s75s / 推理))))
                :aspect state))
        :ord (s75o / ordinal-entity :value 1)
        :manner (s75h / 携手)
        :place (s75p / 中 :op1 (s75z / 游戏 :medium (s75n / product :name (s75nn / name :op1 "NDS"))))
        :aspect performance))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i / identity-91
    :ARG1 (s76g / 游戏 :mod (s76t / 此))
    :ARG2 (s76y / 游戏 :ARG0-of (s76k / 纪念-01
        :ARG1 (s76c / 创刊-01
            :ARG0 (s76a / and
                :op1 (s76m / magazine :name (s76mn / name :op1 "《" :op2 "周刊" :op3 "少年" :op4 "Sunday" :op5 "》"))
                :op2 (s76p / magazine :name (s76pn / name :op1 "《" :op2 "周刊" :op3 "少年" :op4 "Magazine" :op5 "》")))
            :temporal (s76q / temporal-quantity :quant 50 :unit (s76u / 周年))
            :aspect performance)
        :aspect state))
    :mod (s76h / 亦)
    :aspect state)

# ::snt 77
# sentence level graph:
(s77b / 不错-01
    :ARG0 (s77s / 销量 :possessor (s77g / 游戏 :mod (s77t / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78s / 售出-01
        :ARG1 (s78g / 游戏 :mod (s78t / 此))
        :ARG1 (s78q / 游戏 :quant 24470 :unit (s78u / 套))
        :mod (s78m / 共)
        :temporal (s78w / 中 :op1 (s78x / 星期 :quant 1 :unit (s78y / 个)
            :duration-of (s78z / 后 :op1 (s78f / 发布-01 :ARG1 s78g :aspect performance))))
        :aspect performance)
    :op2 (s78i / identity-91
        :ARG1 s78q
        :ARG2 (s78d / 游戏 :mod (s78k / 销量
            :ARG1-of (s78h / have-degree-91 :ARG2 (s78v / 高) :ARG3 (s78o / ordinal-entity :value 6))))
        :temporal (s78r / 中 :op1 (s78n / 星期 :mod (s78p / 那个)))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79d / 下降-02
        :ARG0 (s79s / 销量 :possessor (s79g / 游戏))
        :ARG1 (s79q / 游戏 :quant 13753 :unit (s79u / 套))
        :temporal (s79w / 中 :op1 (s79x / 星期 :quant 1 :unit (s79y / 个) :ARG0-of (s79z / 接着-01 :aspect state)))
        :aspect performance)
    :op2 (s79r / 排行-01
        :ARG0 s79s
        :ARG1 (s79o / ordinal-entity :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80s / 售出-01
        :ARG1 (s80g / 游戏 :mod (s80t / 此) :quant 19973 :unit (s80u / 套))
        :mod (s80m / 共)
        :temporal (s80w / 中 :op1 (s80x / 星期 :ord (s80o / ordinal-entity :value 2)
            :temporal (s80d / date-entity :year 2009 :month 2)))
        :aspect performance)
    :op2 (s80i / identity-91
        :ARG1 s80g
        :ARG2 (s80y / 游戏 :mod (s80k / 销量
            :ARG1-of (s80h / have-degree-91 :ARG2 (s80v / 高) :ARG3 (s80p / ordinal-entity :value 6))))
        :temporal (s80r / 中 :op1 (s80n / 星期 :mod (s80q / 那个)))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81s / 售出-01
    :ARG1 (s81g / 游戏 :mod (s81t / 此) :quant 73929 :unit (s81u / 套))
    :place (s81j / country :name (s81jn / name :op1 "日本"))
    :temporal (s81c / 截至 :op1 (s81d / date-entity :year 2009 :month 12 :day 21))
    :mod (s81y / 已)
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82s / 售出-01
    :ARG1 (s82i / 逾-01
        :ARG1 (s82g / 游戏 :mod (s82t / 此) :quant 80000 :unit (s82u / 套))
        :aspect state)
    :place (s82j / country :name (s82jn / name :op1 "日本"))
    :temporal (s82c / 截至 :op1 (s82d / date-entity :year 2013 :month 7 :day 6))
    :mod (s82y / 已)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1r)
               (document-creation-time :overlap s2z)
               (document-creation-time :before s3c)
               (s3c :after s4y)
               (s4y :after s4d)
               (s4d :after s5k)
               (s5k :after s6f)
               (s6f :after s7f)
               (s7f :after s8c)
               (s8c :after s9f)
               (s9f :after s10u)
               (s10u :after s11k)
               (s11k :after s11c)
               (s11c :after s12f)
               (s12f :after s13d)
               (s13d :after s14a)
               (s14a :after s15z)
               (s15z :after s16f)
               (s16f :after s17s)
               (s17s :after s18f)
               (s18f :after s19f)
               (s19f :after s20f)
               (s20f :after s20x)
               (s20x :after s21f)
               (s21f :after s22f)
               (s22f :after s23c)
               (s23c :after s24k)
               (s24k :after s25f)
               (s25f :after s26g)
               (s26g :after s27d)
               (s27d :after s28g)
               (s28g :after s29f)
               (s29f :after s30f)
               (s30f :after s31f)
               (s31f :after s32k)
               (s32k :after s32s)
               (s32s :after s33b)
               (s13d :overlap s14a)
               (document-creation-time :overlap s34e)
               (document-creation-time :overlap s35z)
               (s35z :after s36c)
               (s36c :after s37k)
               (s37k :after s38f)
               (s38f :after s39f)
               (s39f :after s40d)
               (document-creation-time :overlap s41z)
               (s41z :after s42c)
               (s42c :after s43k)
               (s43k :after s44f)
               (s44f :after s45f)
               (s45f :after s46d)
               (s46d :after s47d)
               (s47d :after s48z)
               (s48z :after s49c)
               (document-creation-time :overlap s50c)
               (document-creation-time :overlap s51c)
               (document-creation-time :overlap s52n)
               (document-creation-time :overlap s53z)
               (document-creation-time :overlap s54z)
               (document-creation-time :overlap s55z)
               (document-creation-time :overlap s56z)
               (document-creation-time :overlap s57i)
               (document-creation-time :overlap s58y)
               (document-creation-time :overlap s59c)
               (document-creation-time :overlap s60i)
               (document-creation-time :overlap s61i)
               (document-creation-time :overlap s62i)
               (document-creation-time :overlap s63j)
               (document-creation-time :overlap s64f)
               (document-creation-time :overlap s65n)
               (document-creation-time :overlap s66n)
               (document-creation-time :overlap s67k)
               (document-creation-time :overlap s68c)
               (document-creation-time :overlap s69f)
               (document-creation-time :overlap s70i)
               (document-creation-time :overlap s71i)
               (document-creation-time :overlap s72i)
               (document-creation-time :overlap s73i)
               (document-creation-time :before s74r)
               (s74r :overlap s74d)
               (s74d :after s74e)
               (document-creation-time :overlap s75i)
               (document-creation-time :overlap s76i)
               (document-creation-time :overlap s77b)
               (document-creation-time :before s78s)
               (s78s :after s79d)
               (s79d :after s80s)
               (document-creation-time :before s81c)
               (s81c :overlap s81s)
               (document-creation-time :before s82c)
               (s82c :overlap s82s))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1r)
            (author :full-affirmative s2z)
            (author :full-affirmative s3p)
            (s3g :full-affirmative s3c)
            (s3c :unspecified s3d)
            (author :full-affirmative s4p)
            (s4p :full-affirmative s4y)
            (s4p :full-affirmative s4d)
            (s4d :unspecified s4h)
            (s4h :unspecified s4x)
            (author :full-affirmative s5k)
            (author :full-affirmative s6f)
            (author :full-affirmative s6i)
            (author :full-affirmative s7f)
            (author :full-affirmative s7i)
            (author :full-affirmative s8c)
            (author :full-affirmative s9f)
            (author :full-affirmative s10u)
            (author :full-affirmative s11k)
            (author :full-affirmative s11c)
            (s11c :full-affirmative s11i)
            (author :full-affirmative s12f)
            (author :full-affirmative s12c)
            (s12c :full-affirmative s12q)
            (author :full-affirmative s13d)
            (author :full-affirmative s14a)
            (author :full-affirmative s15z)
            (author :full-affirmative s16f)
            (author :full-affirmative s17s)
            (author :full-affirmative s18f)
            (author :full-affirmative s18e)
            (author :full-affirmative s19f)
            (author :full-affirmative s20f)
            (author :full-affirmative s20x)
            (author :full-affirmative s21f)
            (author :full-affirmative s21c)
            (s21c :full-affirmative s21y)
            (author :full-affirmative s22f)
            (author :full-affirmative s22t)
            (author :full-affirmative s23c)
            (s23c :unspecified s23d)
            (author :full-affirmative s24k)
            (author :full-affirmative s25f)
            (author :full-affirmative s25j)
            (author :full-affirmative s26g)
            (author :full-affirmative s27d)
            (author :full-affirmative s28g)
            (author :full-affirmative s29f)
            (author :full-affirmative s29c)
            (s29c :full-affirmative s29i)
            (author :full-affirmative s30f)
            (author :full-affirmative s31f)
            (author :full-affirmative s32k)
            (author :full-affirmative s32s)
            (author :full-affirmative s33b)
            (author :full-affirmative s34e)
            (author :full-affirmative s35z)
            (author :full-affirmative s36c)
            (author :full-affirmative s36b)
            (author :full-affirmative s37k)
            (author :full-affirmative s38f)
            (author :full-affirmative s39c)
            (author :full-affirmative s39f)
            (author :full-affirmative s39j)
            (author :full-affirmative s40d)
            (author :full-affirmative s41z)
            (author :full-affirmative s42c)
            (author :full-affirmative s42b)
            (author :full-affirmative s43k)
            (author :full-affirmative s44f)
            (author :full-affirmative s45c)
            (author :full-affirmative s45f)
            (author :full-affirmative s45j)
            (author :full-affirmative s46d)
            (author :full-affirmative s47d)
            (author :full-affirmative s48z)
            (author :full-affirmative s49i)
            (author :full-affirmative s49c)
            (author :full-affirmative s50f)
            (author :full-affirmative s50c)
            (author :full-affirmative s51c)
            (author :full-affirmative s52n)
            (s52n :unspecified s52t)
            (author :full-affirmative s52i)
            (author :neutral-affirmative s53z)
            (s53z :unspecified s53a)
            (author :neutral-affirmative s54z)
            (s54z :unspecified s54m)
            (author :neutral-affirmative s55z)
            (s55z :unspecified s55m)
            (author :neutral-affirmative s56z)
            (s56z :unspecified s56m)
            (author :full-affirmative s57i)
            (author :full-affirmative s58u)
            (author :neutral-affirmative s58y)
            (s58y :unspecified s58c)
            (author :full-affirmative s59c)
            (author :full-affirmative s60i)
            (author :full-affirmative s61i)
            (author :full-affirmative s62i)
            (author :full-affirmative s63j)
            (author :full-affirmative s64f)
            (author :full-affirmative s65n)
            (s65n :unspecified s65f)
            (author :full-affirmative s66n)
            (s66n :unspecified s66f)
            (author :full-affirmative s67k)
            (author :full-affirmative s68e)
            (author :full-affirmative s68d)
            (author :full-affirmative s69f)
            (author :full-affirmative s69i)
            (author :full-affirmative s70i)
            (author :full-affirmative s71i)
            (author :full-affirmative s72i)
            (author :full-affirmative s73i)
            (author :full-affirmative s74d)
            (s74d :full-affirmative s74i)
            (author :full-affirmative s74e)
            (s74e :full-affirmative s74f)
            (s74e :full-affirmative s74j)
            (author :full-affirmative s75i)
            (author :full-affirmative s76i)
            (author :full-affirmative s77b)
            (author :full-affirmative s78s)
            (author :full-affirmative s78i)
            (author :full-affirmative s79d)
            (author :full-affirmative s79r)
            (author :full-affirmative s80s)
            (author :full-affirmative s80i)
            (author :full-affirmative s81s)
            (author :full-affirmative s82s))
    :coref ((s1g :same-entity s2g)
            (s2g :same-entity s34g)
            (s34g :same-entity s50g)
            (s2k :same-entity s3k)
            (s3k :same-entity s7k)
            (s7k :same-entity s14k)
            (s3i :same-entity s6i)
            (s6i :same-entity s8i)
            (s8i :same-entity s14i)
            (s4j :same-entity s5j)
            (s5j :same-entity s8j)
            (s8j :same-entity s12j)
            (s5m :same-entity s8m)
            (s8m :same-entity s12s)
            (s7r :same-entity s7r)
            (s12m :same-entity s13m)
            (s13m :same-entity s32m)
            (s32m :same-entity s33m)
            (s11e :same-entity s21z)
            (s13r :same-entity s27r)
            (s27r :same-entity s29r)
            (s29r :same-entity s31r)
            (s31r :same-entity s32r)
            (s20f :same-event s25f)
            (s26k :same-entity s25q)
            (s35h :same-entity s36h)
            (s37x :same-entity s43x)
            (s39k :same-entity s45k)
            (s39r :same-entity s45r)
            (s37c :same-event s43c)
            (s39d :same-event s45d)
            (s36p :subset-of s2g)
            (s52z :same-entity s53g)
            (s64s :same-entity s63s))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1g / game
            :name (s1n / name :op1 "《" :op2 "名" :op3 "侦探" :op4 "柯南" :op5 "&" :op6 "金田一" :op7 "少年" :op8 "之" :op9 "事件簿" :op10 "两" :op11 "大名" :op12 "侦探" :op13 "的" :op14 "相逢" :op15 "》"))
        :ARG2 (s1g2 / 游戏
            :quant 1
            :unit (s1u / 款)
            :medium (s1p / product :name (s1n2 / name :op1 "任天堂" :op2 "DS"))
            :ARG1-of (s1d / 开发-01
                :ARG0 (s1c / company :name (s1n3 / name :op1 "南梦宫" :op2 "万代"))
                :aspect performance))
        :aspect state)
    :op2 (s1r / 发布-01
        :ARG1 s1g
        :temporal (s1t / date-entity :year 2009 :month 2 :day 5)
        :place (s1y / country :name (s1n4 / name :op1 "日本"))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 作为-02
    :ARG0 (s2x / and
        :op1 (s2k / individual-person :name (s2n / name :op1 "江户川" :op2 "柯南"))
        :op2 (s2j / individual-person :name (s2n2 / name :op1 "金田一一")))
    :ARG1 (s2z / 主角)
    :ARG2 (s2c / 章节
        :mod (s2m / 每个)
        :part-of (s2g / 游戏 :mod (s2t / 此)))
    :manner (s2h / 交替)
    :aspect habitual)

# ::snt 3
# sentence level graph:
(s3a / 来到-01
    :ARG0 (s3g / 一行人
        :ARG2-of (s3i / include-91
            :ARG1 (s3d / and
                :op1 (s3k / individual-person :name (s3n / name :op1 "江户川" :op2 "柯南"))
                :op2 (s3l / individual-person :name (s3n2 / name :op1 "毛利" :op2 "兰"))
                :op3 (s3o / individual-person :name (s3n3 / name :op1 "毛利" :op2 "小五郎"))
                :op4 (s3b / individual-person :name (s3n4 / name :op1 "阿笠" :op2 "博士"))
                :op5 (s3e / 等))))
    :ARG1 (s3p / 胜地
        :place-of (s3t / 旅游-01 :aspect state)
        :ARG1-of (s3q / identity-91
            :ARG2 (s3r / island :name (s3n5 / name :op1 "夕闇岛"))
            :aspect state))
    :purpose (s3c / 调查-01
        :ARG0 s3g
        :ARG1 (s3x / 神隐-00
            :ARG1-of (s3y / identity-91
                :ARG2 (s3f / 现象 :mod (s3m / 不可思义))
                :aspect state)
            :aspect performance)
        :aspect activity)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4a / 遇上-01
        :ARG0 (s4t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s4m / individual-person :name (s4n / name :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4d / 决定-01
        :ARG0 s4t
        :ARG1 (s4e / 协助-02
            :ARG0 s4t
            :ARG1 s4m
            :ARG2 (s4f / 寻找-01
                :ARG0 s4t
                :ARG1 (s4g / and
                    :op1 (s4k / individual-person
                        :name (s4n2 / name :op1 "金田一一")
                        :ARG0-of (s4s / 神隐-00 :aspect performance))
                    :op2 (s4j / individual-person
                        :name (s4n3 / name :op1 "剑持勇")
                        :ARG1-of (s4i / identity-91 :ARG2 (s4x / 刑事) :aspect state)))
                :aspect activity)
            :aspect state)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5a / 杀-01
        :ARG1 (s5m / individual-person
            :name (s5n / name :op1 "鸟羽" :op2 "美佐")
            :ARG1-of (s5r / have-rel-role-91
                :ARG2 (s5k / individual-person :name (s5n2 / name :op1 "金田一"))
                :ARG3 (s5t / 同学 :temporal (s5z / 中学))))
        :temporal (s5q / 期间
            :op1 (s5f / 寻找-01 :ARG1 s5k :aspect activity))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6f / 发现-01
        :ARG0 (s6t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s6e / 事件
            :quant (s6q / 很多)
            :ARG0-of (s6o / 奇怪-01 :aspect state))
        :temporal (s6s / 时 :op1 (s6c / 调查-01 :ARG0 s6t :aspect activity))
        :aspect performance)
    :op2 (s6i / 包括-01
        :ARG0 s6e
        :ARG1 (s6d / and
            :op1 (s6x / island
                :name (s6n / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
                :ARG1-of (s6m / 描述-01
                    :ARG0 (s6k / individual-person :name (s6n2 / name :op1 "金田一"))
                    :aspect performance))
            :op2 (s6y / 惨剧
                :temporal (s6b / 前 :op1 (s6u / temporal-quantity :quant 25 :unit (s6w / 年))))
            :op3 (s6z / 事件
                :ARG1-of (s6j / identity-91
                    :ARG2 (s6r / 自杀-01
                        :ARG0 (s6h / individual-person :name (s6n3 / name :op1 "一之濑" :op2 "惠一"))
                        :aspect performance)
                    :aspect state))
            :op4 (s6v / 等))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 找出-01
        :ARG0 (s7k / individual-person :name (s7n / name :op1 "柯南"))
        :ARG1 (s7z / 真凶
            :ARG1-of (s7i / identity-91
                :ARG2 (s7r / individual-person :name (s7n2 / name :op1 "滨田" :op2 "凉子"))
                :aspect state))
        :temporal (s7t / 最终)
        :mod (s7c / 成功)
        :aspect performance)
    :op2 (s7j / identity-91
        :ARG1 (s7s / 身份
            :possessor s7r
            :ARG0-of (s7m / 真实-01 :aspect state))
        :ARG2 (s7e / individual-person
            :name (s7n3 / name :op1 "一之濑" :op2 "惠子")
            :ARG1-of (s7h / have-rel-role-91
                :ARG2 (s7g / individual-person :name (s7n4 / name :op1 "惠一"))
                :ARG3 (s7d / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / 来到-01
    :ARG0 (s8k / individual-person :name (s8n / name :op1 "金田一"))
    :ARG1 (s8i / island :name (s8n2 / name :op1 "夕闇岛"))
    :reason (s8e / 邀请-01
        :ARG0 (s8m / individual-person :name (s8n3 / name :op1 "鸟羽" :op2 "美佐"))
        :ARG1 s8k
        :aspect performance)
    :mod (s8z / 则)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9a / 发现-01
        :ARG0 (s9g / and
            :op1 (s9k / individual-person
                :name (s9n / name :op1 "金田一")
                :ARG0-of (s9s / 神隐-00 :aspect performance))
            :op2 (s9j / individual-person :name (s9n2 / name :op1 "剑持")))
        :ARG1 (s9h / have-place-91
            :ARG1 s9g
            :ARG2 (s9i / 岛屿
                :quant 1
                :unit (s9u / 个)
                :mod (s9y / 看似)
                :mod (s9d / island
                    :name (s9n3 / name :op1 "夕闇岛")
                    :temporal (s9t / 前 :op1 (s9q / temporal-quantity :quant 25 :unit (s9w / 年))))
                :ARG1-of (s9r / identity-91
                    :ARG2 (s9x / island :name (s9n4 / name :op1 "另" :op2 "一个" :op3 "夕闇岛"))
                    :aspect state))
            :aspect state)
        :mod (s9c / 却)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / 使用-01
    :ARG0 (s10t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s10b / 徽章
        :mod (s10d / 侦探)
        :mod (s10m / 通信)
        :ARG1-of (s10c / 捡回-01 :ARG0 s10t :aspect performance))
    :purpose (s10e / 通信-00
        :ARG0 (s10g / and
            :op1 s10t
            :op2 (s10k / individual-person :name (s10n / name :op1 "柯南")))
        :aspect activity)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11a / 杀-01
        :ARG1 (s11m / 男子 :quant 1 :unit (s11u / 名))
        :place (s11l / 图书馆)
        :temporal (s11t / 之后)
        :aspect performance)
    :op2 (s11s / 声称-01
        :ARG0 (s11p / 人
            :place (s11d / 岛))
        :ARG1 (s11i / identity-91
            :ARG1 (s11q / 人 :mod (s11z / 那个))
            :ARG2 (s11h / 者
                :ARG0-of (s11g / 掌权-01 :place (s11e / 岛) :aspect state)
                :ARG1-of (s11j / identity-91
                    :ARG2 (s11k / individual-person :name (s11n / name :op1 "一之濑" :op2 "惠一"))
                    :aspect state))
            :quote s11s
            :aspect state)
        :mod (s11y / 都)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / 发现-01
    :ARG0 (s12k / individual-person :name (s12n / name :op1 "金田一"))
    :ARG1 (s12i / identity-91
        :ARG1 (s12z / 真凶
            :ARG0-of (s12s / 声称-01
                :ARG1 (s12m / individual-person
                    :name (s12n2 / name :op1 "鸟羽" :op2 "美鹤")
                    :ARG1-of (s12j / identity-91
                        :ARG2 (s12f / 母亲
                            :ARG3-of (s12r / have-rel-role-91
                                :ARG2 (s12p / individual-person :name (s12n3 / name :op1 "鸟羽" :op2 "美佐"))))
                        :aspect state))
                :aspect performance))
        :ARG2 s12m
        :aspect state)
    :temporal (s12t / 终于)
    :temporal (s12q / 经过 :op1 (s12d / 调查-01 :aspect activity))
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13a / 带走-01
        :ARG0 (s13r / individual-person
            :name (s13n / name :op1 "日冲龙平")
            :ARG1-of (s13i / identity-91
                :ARG2 (s13l / 领袖 :mod (s13m / 矿工))
                :aspect state))
        :ARG1 (s13k / individual-person :name (s13n2 / name :op1 "美鹤"))
        :temporal (s13t / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 受到-01
    :ARG0 (s14i / island
        :name (s14n / name :op1 "夕闇岛")
        :ARG1-of (s14s / 所在-01
            :ARG0 (s14k / individual-person :name (s14n2 / name :op1 "柯南"))
            :aspect state))
    :ARG1 (s14b / 袭击-01
        :instrument (s14z / 炸弹)
        :aspect performance)
    :manner (s14m / 接连)
    :temporal (s14t / 同时
        :op1 (s14c / 解破-00
            :ARG0 (s14j / individual-person :name (s14n3 / name :op1 "金田一"))
            :ARG1 (s14d / 案件)
            :aspect process))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / 炸毁-01
    :ARG1 (s15g / and
        :op1 (s15b / 轮船)
        :op2 (s15c / 餐厅 :place (s15h / 海上))
        :op3 (s15d / 馆 :topic (s15e / 数据 :mod (s15f / 乡土))))
    :mod (s15m / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / 发现-01
    :ARG0 (s16k / individual-person :name (s16n / name :op1 "柯南"))
    :ARG1 (s16m / 矿坑
        :quant 1
        :unit (s16u / 个)
        :ARG0-of (s16f / 废弃-01 :aspect state))
    :place (s16x / 下
        :op1 (s16g / 馆
            :topic (s16t / 资料 :mod (s16y / 乡土))
            :ARG1-of (s16z / 炸毁-01 :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / 神隐-00
    :ARG0 (s17g / 侦探团 :mod (s17s / 少年))
    :temporal (s17t / 当晚)
    :temporal (s17w / 时
        :op1 (s17c / 调查-01
            :ARG0 s17g
            :ARG1 (s17m / 矿坑 :ARG0-of (s17f / 废弃-01 :aspect state))
            :aspect activity))
    :mod (s17y / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18f / 发现-01
        :ARG0 (s18k / individual-person :name (s18n / name :op1 "柯南"))
        :ARG1 (s18c / 尸体
            :possessor (s18g / and
                :op1 (s18j / individual-person
                    :name (s18n2 / name :op1 "箍" :op2 "山彻")
                    :ARG1-of (s18i / identity-91
                        :ARG2 (s18r / 记者
                            :ARG0-of (s18d / 调查-01
                                :ARG1 (s18z / 惨剧
                                    :temporal (s18b / 前 :op1 (s18q / temporal-quantity :quant 25 :unit (s18u / 年))))
                                :aspect activity))
                        :aspect state))
                :op2 (s18m / individual-person
                    :name (s18n3 / name :op1 "宫濑")
                    :ARG1-of (s18h / have-rel-role-91 :ARG2 s18j :ARG3 (s18t / 导师)))))
        :manner (s18y / 接连)
        :temporal (s18x / 之后)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18p / 附近 :op1 s18c)
        :ARG2 (s18o / 炸弹)
        :mod (s18w / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19a / 发现-01
    :ARG0 (s19k / individual-person :name (s19n / name :op1 "柯南"))
    :ARG1 (s19e / exist-91
        :ARG1 (s19s / 事件
            :ARG1-of (s19i / identity-91
                :ARG2 (s19b / 袭击-01 :instrument (s19z / 炸弹) :aspect performance)
                :aspect state))
        :ARG2 (s19f / 犯人
            :quant 2
            :unit (s19u / 个)
            :ARG1-of (s19j / identity-91
                :ARG2 (s19g / and
                    :op1 (s19c / 真凶)
                    :op2 (s19d / 者 :ARG0-of (s19h / 抄袭-01 :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19m / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20a / 找出-01
        :ARG0 (s20k / individual-person :name (s20n / name :op1 "柯南"))
        :ARG1 (s20i / identity-91
            :ARG1 (s20z / 者 :ARG0-of (s20c / 抄袭-01 :aspect performance))
            :ARG2 (s20q / individual-person
                :name (s20n2 / name :op1 "仓本" :op2 "高史")
                :ARG1-of (s20r / have-rel-role-91
                    :ARG2 (s20m / individual-person
                        :name (s20n3 / name :op1 "木本" :op2 "阳司")
                        :ARG1-of (s20j / identity-91
                            :ARG2 (s20h / 者
                                :ARG0-of (s20g / 掌权-01 :place (s20d / 岛屿) :aspect state))
                            :aspect state))
                    :ARG3 (s20s / 秘书)))
            :aspect state)
        :temporal (s20t / 最终)
        :aspect performance)
    :ARG2 (s20e / 掳走-01
        :ARG0 (s20f / 真凶 :mod (s20x / 袭击-01 :instrument (s20y / 炸弹) :aspect performance))
        :ARG1 s20m
        :temporal (s20w / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 发现-01
        :ARG0 (s21k / individual-person :name (s21n / name :op1 "金田一"))
        :ARG1 (s21g / 女孩
            :quant 1
            :unit (s21u / 个)
            :ARG0-of (s21m / 目睹-01
                :ARG1 (s21e / 事件 :ARG1-of (s21i / identity-91 :ARG2 (s21h / 杀人-01 :aspect performance) :aspect state))
                :aspect performance)
            :ARG0-of (s21l / 失忆-01 :aspect state))
        :place (s21p / 上 :op1 (s21b / 海滩))
        :temporal (s21t / 后
            :op1 (s21d / 解决-01
                :ARG0 s21k
                :ARG1 (s21j / 事件
                    :ARG1-of (s21o / identity-91
                        :ARG2 (s21c / 杀-01
                            :ARG1 (s21r / individual-person :name (s21n2 / name :op1 "一之濑" :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op2 (s21s / 声称-01
        :ARG0 (s21q / 民 :place (s21w / 岛))
        :ARG1 (s21y / identity-91
            :ARG1 (s21z / 者
                :ARG0-of (s21x / 死-01 :aspect performance)
                :part-of (s21v / 事件 :mod (s21mm / 该) :ARG1-of (s21ii / identity-91 :ARG2 (s21hh / 杀人-01 :aspect performance) :aspect state)))
            :ARG2 (s21aa / individual-person
                :name (s21n3 / name :op1 "双叶" :op2 "要")
                :ARG1-of (s21bb / identity-91
                    :ARG2 (s21cc / 者 :mod (s21dd / 另) :ARG0-of (s21ee / 掌权-01 :aspect state))
                    :aspect state))
            :quote s21s
            :aspect state)
        :mod (s21ff / 都)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22a / 找出-01
        :ARG0 (s22k / individual-person :name (s22n / name :op1 "金田一"))
        :ARG1 (s22z / 真凶
            :ARG1-of (s22i / identity-91
                :ARG2 (s22h / individual-person :name (s22n2 / name :op1 "须永" :op2 "秀雄"))
                :aspect state))
        :medium (s22m / 证词
            :possessor (s22g / 女孩 :ARG0-of (s22l / 失忆-01 :aspect state)))
        :aspect performance)
    :ARG2 (s22e / 逃走-01
        :ARG0 s22h
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23a / 参加-01
    :ARG0 (s23k / individual-person :name (s23n / name :op1 "柯南"))
    :ARG1 (s23y / 宴会
        :ARG1-of (s23j / 举办-01
            :ARG0 (s23z / 者
                :ARG0-of (s23g / 掌权-01
                    :place (s23i / island :name (s23n2 / name :op1 "夕闇岛"))
                    :aspect state))
            :aspect performance))
    :purpose (s23c / 调查-01
        :ARG0 s23k
        :ARG1 (s23d / 惨剧 :temporal (s23b / 前 :op1 (s23q / temporal-quantity :quant 25 :unit (s23u / 年))))
        :aspect activity)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / 杀-01
    :ARG1 (s24g / and
        :op1 (s24k / individual-person
            :name (s24n / name :op1 "土田" :op2 "幸惠")
            :ARG1-of (s24r / have-rel-role-91
                :ARG2 (s24m / individual-person
                    :name (s24n2 / name :op1 "土田" :op2 "文子")
                    :ARG1-of (s24i / identity-91
                        :ARG2 (s24z / 者 :ARG0-of (s24c / 掌权-01 :aspect state))
                        :aspect state))
                :ARG3 (s24d / 女儿)))
        :op2 (s24j / individual-person
            :name (s24n3 / name :op1 "水川" :op2 "英二")
            :ARG1-of (s24s / have-rel-role-91
                :ARG2 (s24h / individual-person
                    :name (s24n4 / name :op1 "水川" :op2 "助吉")
                    :ARG1-of (s24q / identity-91
                        :ARG2 (s24y / 者 :ARG0-of (s24e / 掌权-01 :aspect state))
                        :aspect state))
                :ARG3 (s24f / 儿子))))
    :place (s24p / 上 :op1 (s24x / 宴会))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25a / 发现-01
        :ARG0 (s25k / individual-person :name (s25n / name :op1 "柯南"))
        :ARG1 (s25i / identity-91
            :ARG1 (s25z / 真凶)
            :ARG2 (s25m / individual-person
                :name (s25n2 / name :op1 "土田" :op2 "明美")
                :ARG1-of (s25r / have-rel-role-91
                    :ARG2 (s25j / individual-person :name (s25n3 / name :op1 "土田" :op2 "文子"))
                    :ARG3 (s25d / 女儿)))
            :aspect state)
        :temporal (s25t / 最终)
        :aspect performance)
    :ARG2 (s25e / identity-91
        :ARG1 (s25h / 者
            :ARG0-of (s25g / 指使-01 :ARG1 s25m :aspect performance))
        :ARG2 (s25q / individual-person
            :name (s25n4 / name :op1 "浅见" :op2 "京太郎")
            :ARG1-of (s25f / identity-91
                :ARG2 (s25y / 真凶 :mod (s25x / 袭击-01 :instrument (s25w / 炸弹) :aspect performance))
                :aspect state))
        :mod (s25c / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / 掳走-01
    :ARG0 (s26k / individual-person :name (s26n / name :op1 "浅见" :op2 "京太郎"))
    :ARG1 (s26g / and
        :op1 (s26j / individual-person :name (s26n2 / name :op1 "土田" :op2 "文子"))
        :op2 (s26m / individual-person :name (s26n3 / name :op1 "水川" :op2 "助吉")))
    :temporal (s26t / 时 :op1 (s26e / 逃走-01 :ARG0 s26k :aspect performance))
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27a / 带到-01
    :ARG0 (s27r / individual-person :name (s27n / name :op1 "日冲" :op2 "龙平"))
    :ARG1 (s27k / individual-person :name (s27n2 / name :op1 "金田一"))
    :ARG2 (s27g / 公馆
        :possessor (s27m / individual-person :name (s27n3 / name :op1 "三井" :op2 "镇长")))
    :mod (s27b / 便)
    :temporal (s27t / 后 :op1 (s27c / 侦破-01 :ARG0 s27k :ARG1 (s27d / 案件) :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG1 (s28a / 包围-01
        :ARG0 (s28m / 矿工)
        :ARG1 (s28g / 公馆)
        :mod (s28y / 便)
        :temporal (s28t / 后
            :op1 (s28c / 进入-01
                :ARG0 (s28k / individual-person :name (s28n / name :op1 "金田一"))
                :ARG1 s28g
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29a / 发现-01
        :ARG0 (s29k / individual-person :name (s29n / name :op1 "金田一"))
        :ARG1 (s29b / 尸体 :quant 1 :unit (s29u / 具))
        :mod (s29m / 还)
        :aspect performance)
    :op2 (s29s / 声称-01
        :ARG0 (s29g / 人
            :ARG2-of (s29i / include-91
                :ARG1 (s29d / and
                    :op1 (s29r / individual-person :name (s29n2 / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s29e / 等))))
        :ARG1 (s29j / identity-91
            :ARG1 (s29z / 者 :ARG0-of (s29h / 死-01 :aspect performance))
            :ARG2 (s29q / individual-person :name (s29n3 / name :op1 "三井" :op2 "镇长"))
            :quote s29s
            :aspect state)
        :mod (s29y / 则)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30a / 发现-01
    :ARG0 (s30t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s30k / individual-person :name (s30n / name :op1 "土田" :op2 "文子"))
    :mod (s30m / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31a / 揭露-01
    :ARG0 (s31k / individual-person :name (s31n / name :op1 "金田一"))
    :ARG1 (s31i / identity-91
        :ARG1 (s31z / 真凶)
        :ARG2 (s31r / individual-person :name (s31n2 / name :op1 "日冲" :op2 "龙平"))
        :aspect state)
    :temporal (s31t / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32c / consecutive
    :op1 (s32a / 困-01
        :ARG0 (s32r / individual-person :name (s32n / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s32g / 人
            :ARG2-of (s32i / include-91
                :ARG1 (s32d / and
                    :op1 (s32k / individual-person :name (s32n2 / name :op1 "金田一"))
                    :op2 (s32e / 等))))
        :ARG2 (s32p / 中 :op1 (s32h / 小屋 :mod (s32b / 炸弹)))
        :temporal (s32t / 随即)
        :aspect performance)
    :op2 (s32s / 救出-01
        :ARG0 (s32m / individual-person :name (s32n3 / name :op1 "鸟羽" :op2 "美鹤"))
        :ARG1 s32g
        :mod (s32y / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33a / 表明-01
    :ARG0 (s33m / individual-person :name (s33n / name :op1 "鸟羽" :op2 "美鹤"))
    :ARG1 (s33i / identity-91
        :ARG1 s33m
        :ARG2 (s33y / individual-person
            :name (s33n2 / name :op1 "鸟羽" :op2 "美悠")
            :ARG1-of (s33j / identity-91
                :ARG2 (s33z / 姊姊
                    :ARG3-of (s33r / have-rel-role-91
                        :ARG2 (s33k / individual-person :name (s33n3 / name :op1 "鸟羽" :op2 "美佐"))))
                :aspect state))
        :mod (s33q / 其实)
        :quote s33a
        :aspect state)
    :temporal (s33t / 之后)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34a / exist-91
    :ARG1 (s34g / 游戏 :mod (s34t / 此))
    :ARG2 (s34e / 结局
        :quant 2
        :unit (s34u / 个)
        :ARG1-of (s34i / identity-91
            :ARG2 (s34d / and
                :op1 (s34b / 结局 :mod (s34k / individual-person :name (s34n / name :op1 "柯南")))
                :op2 (s34c / 结局 :mod (s34j / individual-person :name (s34n2 / name :op1 "金田一"))))
            :mod (s34m / 分别)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35a / 知道-01
    :ARG0 (s35k / individual-person :name (s35n / name :op1 "柯南"))
    :ARG1 (s35i / identity-91
        :ARG1 (s35x / island
            :name (s35n2 / name :op1 "另" :op2 "一个" :op3 "夕闇岛")
            :mod (s35s / 所谓))
        :ARG2 (s35y / island :name (s35n3 / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s35e / 结局 :mod (s35j / individual-person :name (s35n4 / name :op1 "柯南")))
    :aspect state)

# ::snt 36
# sentence level graph:
(s36c / consecutive
    :op1 (s36a / 来到-01
        :ARG0 (s36t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s36i / island :name (s36n / name :op1 "日暮" :op2 "岛"))
        :reason (s36r / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s36b / 破案-01
        :ARG0 (s36g / and
            :op1 s36t
            :op2 (s36k / individual-person :name (s36n2 / name :op1 "金田一")))
        :manner (s36m / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37a / 杀掉-01
        :ARG1 (s37k / individual-person :name (s37n / name :op1 "熊田" :op2 "巡警"))
        :instrument (s37z / 炸弹)
        :mod (s37m / 却)
        :temporal (s37t / 时
            :op1 (s37s / 说出-01
                :ARG0 s37k
                :ARG1 (s37e / 惨剧 :temporal (s37f / 前 :op1 (s37q / temporal-quantity :quant 25 :unit (s37u / 年))))
                :aspect performance))
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / 发现-01
    :ARG0 (s38t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s38b / 炸弹 :quant (s38q / 大量))
    :place (s38k / 矿坑 :place (s38d / 地下))
    :mod (s38m / 还)
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39h / 合作-01
        :ARG0 (s39p / 人 :quant 2)
        :ARG1 (s39c / 侦破-01 :ARG0 s39p :ARG1 (s39d / 案件) :aspect performance)
        :aspect performance)
    :op2 (s39f / 发现-01
        :ARG0 s39p
        :ARG1 (s39i / identity-91
            :ARG1 (s39z / 真凶)
            :ARG2 (s39k / individual-person :name (s39n / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39j / identity-91
        :ARG1 s39k
        :ARG2 (s39r / individual-person
            :name (s39n2 / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s39g / identity-91
                :ARG2 (s39q / 者
                    :ARG0-of (s39m / 掌权-01
                        :place (s39y / island :name (s39n3 / name :op1 "夕闇岛"))
                        :aspect state)
                    :ARG1-of (s39e / have-degree-91 :ARG2 (s39x / 高) :ARG3 (s39w / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40a / 击败-01
    :ARG0 (s40k / individual-person :name (s40n / name :op1 "柯南"))
    :ARG1 (s40j / individual-person :name (s40n2 / name :op1 "浅见" :op2 "京太郎"))
    :temporal (s40t / 之后)
    :mod (s40m / 亦)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41a / 知道-01
    :ARG0 (s41k / individual-person :name (s41n / name :op1 "金田一"))
    :ARG1 (s41i / identity-91
        :ARG1 (s41g / 岛屿
            :ARG2-of (s41h / have-location-91
                :ARG1 (s41t / person :refer-person 3rd :refer-number plural)
                :aspect state))
        :ARG2 (s41y / island :name (s41n2 / name :op1 "日暮" :op2 "岛"))
        :aspect state)
    :topic (s41e / 结局 :mod (s41j / individual-person :name (s41n3 / name :op1 "金田一")))
    :aspect state)

# ::snt 42
# sentence level graph:
(s42c / consecutive
    :op1 (s42a / 回到-01
        :ARG0 (s42t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s42i / island :name (s42n / name :op1 "夕闇岛"))
        :reason (s42r / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s42b / 破案-01
        :ARG0 (s42g / and
            :op1 s42t
            :op2 (s42k / individual-person :name (s42n2 / name :op1 "柯南")))
        :manner (s42m / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43a / 杀掉-01
        :ARG1 (s43k / individual-person :name (s43n / name :op1 "熊田" :op2 "巡警"))
        :mod (s43m / 却)
        :temporal (s43t / 时
            :op1 (s43s / 说出-01
                :ARG0 s43k
                :ARG1 (s43e / 惨剧 :temporal (s43f / 前 :op1 (s43q / temporal-quantity :quant 25 :unit (s43u / 年))))
                :aspect performance))
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44a / 遇到-01
    :ARG0 (s44t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s44k / individual-person :name (s44n / name :op1 "鸟羽" :op2 "美悠"))
    :mod (s44m / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45h / 合作-01
        :ARG0 (s45p / 人 :quant 2)
        :ARG1 (s45c / 侦破-01 :ARG0 s45p :ARG1 (s45d / 案件) :aspect performance)
        :aspect performance)
    :op2 (s45f / 发现-01
        :ARG0 s45p
        :ARG1 (s45i / identity-91
            :ARG1 (s45z / 真凶)
            :ARG2 (s45k / individual-person :name (s45n / name :op1 "久保" :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45j / identity-91
        :ARG1 s45k
        :ARG2 (s45r / individual-person
            :name (s45n2 / name :op1 "日冲" :op2 "龙一")
            :ARG1-of (s45g / identity-91
                :ARG2 (s45q / 者
                    :ARG0-of (s45m / 掌权-01
                        :place (s45y / island :name (s45n3 / name :op1 "夕闇岛"))
                        :aspect state)
                    :ARG1-of (s45e / have-degree-91 :ARG2 (s45x / 高) :ARG3 (s45w / 最)))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46a / 带走-01
        :ARG0 (s46r / individual-person :name (s46n / name :op1 "日冲" :op2 "龙平"))
        :ARG1 (s46k / individual-person :name (s46n2 / name :op1 "日冲" :op2 "龙一"))
        :mod (s46m / 却)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / 击败-01
    :ARG0 (s47k / individual-person :name (s47n / name :op1 "金田一"))
    :ARG1 (s47r / individual-person :name (s47n2 / name :op1 "日冲" :op2 "龙平"))
    :temporal (s47t / 最终)
    :mod (s47m / 成功)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48a / 知道-01
    :ARG0 (s48p / 人 :quant 2)
    :ARG1 (s48i / identity-91
        :ARG1 (s48e / 惨剧 :temporal (s48f / 前 :op1 (s48q / temporal-quantity :quant 25 :unit (s48u / 年))))
        :ARG2 (s48c / consecutive
            :op1 (s48b / 找到-01
                :ARG0 (s48x / island :name (s48n / name :op1 "夕闇岛"))
                :ARG1 (s48g / 金矿)
                :aspect performance)
            :op2 (s48d / 杀掉-01
                :ARG0 (s48y / island
                    :name (s48n2 / name :op1 "日暮" :op2 "岛")
                    :ARG1-of (s48l / 领导-01
                        :ARG0 (s48k / individual-person :name (s48n3 / name :op1 "日冲" :op2 "龙一"))
                        :aspect state))
                :ARG1 (s48h / and
                    :op1 (s48z / 者 :ARG0-of (s48m / 掌权-01 :place s48x :aspect state))
                    :op2 (s48j / 居民))
                :mod (s48w / 全部)
                :aspect performance)
            :op3 (s48r / 抢-04
                :ARG0 s48y
                :ARG2 s48g
                :aspect performance)
            :op4 (s48s / 更改-01
                :ARG0 s48y
                :ARG1 (s48t / 名称 :possessor (s48v / 岛屿))
                :ARG2 s48x
                :aspect performance))
        :aspect state)
    :temporal (s48o / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i / identity-91
        :ARG1 (s49g / 人
            :ARG2-of (s49h / include-91
                :ARG1 (s49d / and
                    :op1 (s49r / individual-person :name (s49n / name :op1 "日冲" :op2 "龙平"))
                    :op2 (s49e / 等))))
        :ARG2 (s49z / 者
            :ARG0-of (s49s / 生还-01
                :place (s49k / island :name (s49n2 / name :op1 "夕闇岛"))
                :aspect performance))
        :aspect state)
    :op2 (s49b / 报复-01
        :ARG0 (s49t / person :refer-person 3rd :refer-number plural)
        :ARG2 (s49y / 者
            :ARG0-of (s49m / 掌权-01
                :place (s49l / island :name (s49n3 / name :op1 "日暮" :op2 "岛"))
                :aspect state)
            :example (s49c / and
                :op1 (s49j / individual-person :name (s49n4 / name :op1 "日冲" :op2 "龙一"))
                :op2 (s49f / 等)))
        :manner (s49w / 方式
            :ARG1-of (s49x / identity-91
                :ARG2 (s49v / 重现-01
                    :ARG1 (s49q / 惨剧 :temporal (s49o / 前 :op1 (s49p / temporal-quantity :quant 25 :unit (s49u / 年))))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50h / have-reason-91
    :ARG1 (s50d / 发展-05
        :ARG0 (s50l / 主线
            :mod (s50s / 故事)
            :possessor (s50g2 / 游戏 :mod (s50t2 / 其)))
        :manner (s50f / 形式 :mod (s50x / 单线))
        :aspect process)
    :ARG2 (s50a / 进行-04
        :ARG0 (s50g / 游戏 :mod (s50t / 此))
        :manner (s50m / 形式 :mod (s50n / 小说 :mod (s50v / 视觉)))
        :aspect process))

# ::snt 51
# sentence level graph:
(s51a / 进行-04
    :ARG0 (s51g / 游戏 :quant (s51q / 大部分))
    :mod (s51d / 都)
    :manner (s51m / 形式
        :ARG1-of (s51i / identity-91 :ARG2 (s51s / 侦查-01 :aspect activity) :aspect state))
    :aspect process)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52n / 需要-02
        :ARG0 (s52p / 玩家)
        :ARG2 (s52c / consecutive
            :op1 (s52t / 触-01 :ARG0 s52p :ARG1 (s52r / 荧幕) :manner (s52q / 轻) :aspect performance)
            :op2 (s52s / 选择-01 :ARG0 s52p :ARG1 (s52z / 指令) :aspect performance))
        :topic (s52i / 侦查-01 :aspect activity)
        :aspect state)
    :op2 (s52e / identity-91
        :ARG1 s52z
        :ARG2 (s52g / and
            :op1 (s52h / 指令 :purpose (s52j / 对话-01 :aspect activity))
            :op2 (s52k / 指令 :purpose (s52l / 移动-01 :aspect performance))
            :op3 (s52m / 指令 :purpose (s52o / 调查-01 :aspect activity))
            :op4 (s52u / 指令 :purpose (s52v / 检查-01 :ARG1 (s52w / 词 :mod (s52x / 关键)) :aspect performance))
            :op5 (s52y / 指令 :mod (s52b / 特别)))
        :mod (s52d / 分别)
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / 让-02
    :ARG0 (s53z / 指令 :purpose (s53d / 对话-01 :aspect activity))
    :ARG1 (s53p / 玩家)
    :ARG2 (s53g / and
        :op1 (s53c / 沟通-01
            :ARG0 s53p
            :companion (s53r / 角色 :ARG0-of (s53b / 不同-01 :aspect state))
            :aspect activity)
        :op2 (s53h / 获取-01
            :ARG0 s53p
            :ARG1 (s53o / or
                :op1 (s53i / 信息 :mod (s53m / 一定))
                :op2 (s53j / 意见))
            :aspect performance))
    :aspect state)

# ::snt 54
# sentence level graph:
(s54a / 让-02
    :ARG0 (s54z / 指令 :purpose (s54d / 移动-01 :aspect performance))
    :ARG1 (s54p / 玩家)
    :ARG2 (s54c / 移动-01
        :ARG0 s54p
        :goal (s54g / 地点 :ARG0-of (s54b / 不同-01 :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55a / 让-02
    :ARG0 (s55z / 指令 :purpose (s55d / 调查-01 :aspect activity))
    :ARG1 (s55p / 玩家)
    :ARG2 (s55c / 调查-01
        :ARG0 s55p
        :ARG1 (s55g / 事物
            :ARG0-of (s55b / 可疑-01 :aspect state)
            :place (s55s / 所在地 :possessor (s55t / thing :refer-person 3rd :refer-number singular)))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56a / 让-02
    :ARG0 (s56z / 指令 :purpose (s56d / 检查-01 :ARG1 (s56w / 词 :mod (s56x / 关键)) :aspect performance))
    :ARG1 (s56p / 玩家)
    :ARG2 (s56c / 检查-01
        :ARG0 s56p
        :ARG1 (s56g / 词
            :mod (s56m / 关键)
            :ARG1-of (s56e / 得-01 :ARG0 s56p :aspect performance)
            :ARG1-of (s56i / identity-91
                :ARG2 (s56h / and :op1 (s56j / 证据) :op2 (s56k / 证言) :op3 (s56l / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57a / identity-91
    :ARG1 (s57z / 指令 :mod (s57t / 特别))
    :ARG2 (s57o / or
        :op1 (s57b / 启动-01
            :ARG1 (s57c / 对决-01
                :ARG0 (s57g / and :op1 (s57h / 主角) :op2 (s57i / 真凶))
                :aspect performance)
            :aspect performance)
        :op2 (s57d / 使用-01
            :ARG1 (s57e / 徽章 :mod (s57f / 通信))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58a / and
    :op1 (s58b / 使用-01
        :ARG0 (s58g / 游戏 :mod (s58t / 此))
        :ARG1 (s58s / 系统 :part (s58w / 词 :mod (s58x / 关键)))
        :aspect state)
    :op2 (s58c / 让-02
        :ARG0 s58s
        :ARG1 (s58p / 玩家)
        :ARG2 (s58d / 结合-02
            :ARG0 s58p
            :ARG1 (s58e / 词 :mod (s58m / 相关))
            :purpose (s58f / 得出-01
                :ARG0 s58p
                :ARG1 (s58h / 词 :quant 1 :unit (s58u / 个) :mod (s58n / 新))
                :aspect performance)
            :aspect performance)
        :mod (s58y / 还)
        :ARG1-of (s58r / subtract-91
            :ARG2 (s58i / 让-02
                :ARG0 s58s
                :ARG1 s58p
                :ARG2 (s58j / 检查-01
                    :ARG0 s58p
                    :ARG1 (s58k / 词 :mod (s58l / 关键) :ARG1-of (s58o / 得-01 :ARG0 s58p :aspect performance))
                    :aspect performance)
                :aspect state))
        :aspect state))

# ::snt 59
# sentence level graph:
(s59a / 包含-01
    :ARG0 (s59g / 游戏 :mod (s59t / 此))
    :ARG1 (s59d / 调查
        :ARG0-of (s59s / 特殊-01 :aspect state)
        :mod (s59f / 形式 :quant 3 :unit (s59u / 种))
        :ARG1-of (s59i / identity-91
            :ARG2 (s59h / and
                :op1 (s59j / 调查 :instrument (s59k / 俯视图))
                :op2 (s59l / 调查 :mod (s59m / 3D))
                :op3 (s59n / 调查 :mod (s59o / 笔记)))
            :mod (s59p / 分别)
            :aspect state))
    :mod (s59y / 还)
    :ARG1-of (s59r / subtract-91 :ARG2 (s59x / thing :refer-person 3rd :refer-number singular))
    :aspect state)

# ::snt 60
# sentence level graph:
(s60a / identity-91
    :ARG1 (s60d / 调查 :instrument (s60k / 俯视图))
    :ARG2 (s60c / 调查-01
        :instrument (s60e / 俯视图)
        :ARG1 (s60g / 所在地
            :possessor (s60h / and
                :op1 (s60i / 人)
                :op2 (s60j / 物)
                :ARG0-of (s60b / 不同-01 :aspect state))
            :temporal (s60t / 时 :op1 (s60f / 发生-01 :ARG1 (s60z / 凶案) :aspect performance)))
        :aspect activity)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61a / identity-91
    :ARG1 (s61d / 调查 :mod (s61m / 3D))
    :ARG2 (s61h / have-reason-91
        :ARG1 (s61c / 让-02
            :ARG1 (s61p / 玩家)
            :ARG2 (s61e / 检查-01
                :ARG0 s61p
                :ARG1 (s61g / 部分 :mod (s61k / 每个) :part (s61z / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61b / 显示-01
            :ARG1 s61z
            :manner (s61f / 形式 :mod (s61l / 立体))
            :aspect performance))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62a / identity-91
    :ARG1 (s62d / 调查 :mod (s62m / 笔记))
    :ARG2 (s62g / and
        :op1 (s62b / 检查-01 :ARG1 (s62h / 物品) :aspect performance)
        :op2 (s62c / 填写-01 :ARG1 (s62i / 答案) :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63a / 进入-01
    :ARG0 (s63g / 游戏)
    :ARG1 (s63j / 阶段 :temporal-of (s63k / 解决-01 :aspect performance))
    :mod (s63m / 就)
    :temporal (s63t / 后
        :op1 (s63b / 使用-01
            :ARG0 (s63p / 玩家)
            :ARG1 (s63z / 指令 :mod (s63y / 特别))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64a / 分为-01
    :ARG1 (s64j / 阶段 :temporal-of (s64k / 解决-01 :aspect performance))
    :ARG2 (s64d / 部分
        :quant 2
        :ARG1-of (s64i / identity-91
            :ARG2 (s64g / and
                :op1 (s64b / 组织-02 :ARG1 (s64z / 概念图) :aspect activity)
                :op2 (s64c / 对峙-01 :companion (s64f / 犯人) :aspect activity))
            :aspect state))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65a / 需要-02
    :ARG0 (s65p / 玩家)
    :ARG2 (s65b / 放置-01
        :ARG0 s65p
        :ARG1 (s65k / 词 :mod (s65m / 关键) :ARG0-of (s65d / 不同-01 :aspect state))
        :ARG2 (s65l / 位置
            :ARG0-of (s65e / 不同-01 :aspect state)
            :part-of (s65z / 概念图))
        :aspect performance)
    :topic (s65c / 组织-02 :ARG1 s65z :aspect activity)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66a / 需要-02
    :ARG0 (s66p / 玩家)
    :ARG2 (s66b / 出示-01
        :ARG0 s66p
        :ARG1 (s66k / 证物 :ARG0-of (s66d / 不同-01 :aspect state))
        :purpose (s66c / 反驳-01
            :ARG0 s66p
            :ARG1 (s66l / 自辩 :possessor (s66f / 犯人))
            :aspect performance)
        :aspect performance)
    :topic (s66e / 对峙-01 :companion s66f :aspect activity)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67a / 扣减-00
    :ARG1 (s67l / 生命条 :possessor (s67p / 玩家))
    :mod (s67m / 就)
    :temporal (s67t / 时
        :op1 (s67b / 出示-01
            :ARG0 s67p
            :ARG1 (s67k / 词 :mod (s67j / 关键) :mod (s67e / 错误))
            :aspect performance))
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68h / have-condition-91
    :ARG1 (s68b / 结束-01
        :ARG1 (s68g / 游戏)
        :aspect performance)
    :ARG2 (s68a / 下跌-02
        :ARG0 (s68l / 生命条)
        :ARG1 (s68z / energy-quantity :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69a / and
    :op1 (s69b / 附设-01
        :ARG0 (s69g / 游戏 :mod (s69t / 此))
        :ARG1 (s69s / 游戏 :mod (s69m / 小) :quant (s69q / 不少))
        :mod (s69y / 亦)
        :aspect state)
    :op2 (s69c / 包括-01
        :ARG0 s69s
        :ARG1 (s69d / and
            :op1 (s69e / 游戏 :topic (s69f / 足球))
            :op2 (s69h / 游戏 :topic (s69i / 滑板))
            :op3 (s69j / 游戏 :topic (s69k / 拆除-01 :ARG1 (s69l / 炸弹 :mod (s69n / 定时)) :aspect performance))
            :op4 (s69o / 游戏 :topic (s69p / 解除-01 :ARG1 (s69r / 锁) :aspect performance)))
        :aspect state))

# ::snt 70
# sentence level graph:
(s70a / identity-91
    :ARG1 (s70g / 游戏 :topic (s70f / 足球))
    :ARG2 (s70c / 控制-01
        :ARG1 (s70k / individual-person
            :name (s70n / name :op1 "柯南")
            :ARG0-of (s70d / 踢-01
                :ARG1 (s70b / 足球)
                :goal (s70t / 标靶)
                :purpose (s70e / 得分-00 :place (s70p / 上 :op1 s70t) :aspect performance)
                :aspect performance))
        :temporal (s70i / 内 :op1 (s70h / 时间 :mod (s70m / 一定)))
        :aspect activity)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71a / identity-91
    :ARG1 (s71g / 游戏 :topic (s71f / 滑板))
    :ARG2 (s71c / 控制-01
        :ARG1 (s71k / individual-person
            :name (s71n / name :op1 "柯南")
            :ARG0-of (s71d / 避过-01 :ARG1 (s71b / 障碍物) :aspect performance)
            :ARG0-of (s71e / 到达-01
                :ARG1 (s71h / 终点)
                :temporal (s71t / 尽快)
                :aspect performance))
        :aspect activity)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72a / identity-91
    :ARG1 (s72g / 游戏 :topic (s72f / 拆除-01 :ARG1 (s72b / 炸弹 :mod (s72m / 定时)) :aspect performance))
    :ARG2 (s72c / 拆除-01
        :ARG1 s72b
        :temporal (s72i / 内 :op1 (s72h / 时间 :mod (s72n / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73a / identity-91
    :ARG1 (s73g / 游戏 :topic (s73f / 解除-01 :ARG1 (s73l / 锁) :aspect performance))
    :ARG2 (s73c / 重组-01
        :ARG1 (s73r / 轨道)
        :cause-of (s73d / consecutive
            :op1 (s73e / 通过-02 :ARG0 (s73b / 球) :ARG1 s73r :aspect performance)
            :op2 (s73h / 到达-01 :ARG0 s73b :ARG1 (s73z / 终点) :aspect performance))
        :purpose (s73i / 解除-01 :ARG1 s73l :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74b / 宣布-01
        :ARG0 (s74c / company :name (s74n / name :op1 "NAMCO" :op2 "BANDAI" :op3 "Games" :op4 "Inc" :op5 "."))
        :ARG1 (s74i / identity-91
            :ARG1 (s74g / 游戏 :mod (s74t / 此))
            :ARG2 (s74h / 游戏
                :quant 1
                :unit (s74u / 个)
                :mod (s74m / 冒险)
                :topic (s74j / 解谜-01 :aspect activity)
                :medium (s74p / product :name (s74n2 / name :op1 "任天堂" :op2 "DS")))
            :quote s74b
            :aspect state)
        :temporal (s74d / date-entity :year 2008 :month 11 :day 28)
        :place (s74x / 中 :op1 (s74y / 招待会 :mod (s74z / 新闻 :mod (s74w / 游戏))))
        :aspect performance)
    :op2 (s74e / 表示-01
        :ARG0 s74c
        :ARG1 (s74k / and
            :op1 (s74l / 发布-01
                :ARG1 s74g
                :temporal (s74q / date-entity :year 2009 :month 2 :day 5)
                :quote s74e
                :aspect performance)
            :op2 (s74r / identity-91
                :ARG1 (s74s / 价格 :possessor s74g)
                :ARG2 (s74o / monetary-quantity :quant 5040 :unit (s74v / 円) :mod (s74aa / 含税))
                :quote s74e
                :aspect state))
        :aspect performance))

# ::snt 75
# sentence level graph:
(s75a / identity-91
    :ARG1 (s75g / 游戏 :mod (s75t / 此))
    :ARG2 (s75h / 游戏
        :place-of (s75c / 合作-01
            :ARG0 (s75d / and
                :op1 (s75k / individual-person :name (s75n / name :op1 "江户川" :op2 "柯南"))
                :op2 (s75j / individual-person :name (s75n2 / name :op1 "金田一一"))
                :ARG1-of (s75i / identity-91
                    :ARG2 (s75e / 侦探
                        :quant 2
                        :mod (s75m / 大名)
                        :place (s75f / 界 :mod (s75l / 漫画 :mod (s75o / 推理))))
                    :aspect state))
            :ord (s75r / ordinal-entity :value 1)
            :manner (s75s / 携手)
            :place (s75p / 中 :op1 (s75q / 游戏 :medium (s75x / product :name (s75n3 / name :op1 "NDS"))))
            :aspect performance))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76a / identity-91
    :ARG1 (s76g / 游戏 :mod (s76t / 此))
    :ARG2 (s76h / 游戏
        :ARG0-of (s76c / 纪念-01
            :ARG1 (s76d / 创刊-01
                :ARG0 (s76e / and
                    :op1 (s76m / magazine :name (s76n / name :op1 "《" :op2 "周刊" :op3 "少年" :op4 "Sunday" :op5 "》"))
                    :op2 (s76k / magazine :name (s76n2 / name :op1 "《" :op2 "周刊" :op3 "少年" :op4 "Magazine" :op5 "》")))
                :aspect performance)
            :duration (s76q / temporal-quantity :quant 50 :unit (s76u / 周年))
            :aspect performance))
    :mod (s76y / 亦)
    :aspect state)

# ::snt 77
# sentence level graph:
(s77a / 不错-01
    :ARG0 (s77s / 销量 :mod (s77g / 游戏 :mod (s77t / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78b / 售出-01
        :ARG0 (s78g / 游戏 :mod (s78t / 此))
        :ARG1 (s78h / 游戏 :quant 24470 :unit (s78u / 套))
        :mod (s78m / 共)
        :temporal (s78p / 中
            :op1 (s78x / 星期
                :quant 1
                :unit (s78v / 个)
                :duration-of (s78q / 后 :op1 (s78r / 发布-01 :aspect performance))))
        :aspect performance)
    :op2 (s78i / identity-91
        :ARG1 s78g
        :ARG2 (s78j / 游戏
            :mod (s78k / 销量
                :ARG1-of (s78l / have-degree-91 :ARG2 (s78y / 高) :ARG3 (s78o / ordinal-entity :value 6)))
            :temporal (s78z / 中 :op1 (s78w / 星期 :mod (s78n / 那个))))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79b / 下降-02
        :ARG0 (s79s / 销量 :mod (s79g / 游戏 :mod (s79t / 其)))
        :ARG1 (s79h / 游戏 :quant 13753 :unit (s79u / 套))
        :temporal (s79p / 中
            :op1 (s79x / 星期
                :quant 1
                :unit (s79v / 个)
                :ARG0-of (s79q / 接着-01 :aspect state)))
        :aspect performance)
    :op2 (s79c / 排行-01
        :ARG0 s79s
        :ARG1 (s79o / ordinal-entity :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80b / 售出-01
        :ARG0 (s80g / 游戏 :mod (s80t / 此))
        :ARG1 (s80h / 游戏 :quant 19973 :unit (s80u / 套))
        :mod (s80m / 共)
        :temporal (s80p / 中
            :op1 (s80x / 星期
                :ord (s80o / ordinal-entity :value 2)
                :temporal (s80d / date-entity :year 2009 :month 2)))
        :aspect performance)
    :op2 (s80i / identity-91
        :ARG1 s80g
        :ARG2 (s80j / 游戏
            :mod (s80k / 销量
                :ARG1-of (s80l / have-degree-91 :ARG2 (s80y / 高) :ARG3 (s80q / ordinal-entity :value 6)))
            :temporal (s80z / 中 :op1 (s80w / 星期 :mod (s80n / 那个))))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81a / 售出-01
    :ARG0 (s81g / 游戏 :mod (s81t / 此))
    :ARG1 (s81h / 游戏 :quant 73929 :unit (s81u / 套))
    :place (s81y / country :name (s81n / name :op1 "日本"))
    :mod (s81m / 已)
    :temporal (s81p / 截至 :op1 (s81d / date-entity :year 2009 :month 12 :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82a / 售出-01
    :ARG0 (s82g / 游戏 :mod (s82t / 此))
    :ARG1 (s82o / 逾-01
        :ARG1 (s82h / 游戏 :quant 80000 :unit (s82u / 套))
        :aspect state)
    :place (s82y / country :name (s82n / name :op1 "日本"))
    :mod (s82m / 已)
    :temporal (s82p / 截至 :op1 (s82d / date-entity :year 2013 :month 7 :day 6))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1r)
               (s1t :overlap s1r)
               (document-creation-time :overlap s2a)
               (document-creation-time :before s3a)
               (s3a :after s4c)
               (s4c :after s5a)
               (s5a :after s6f)
               (s6f :after s7f)
               (s7f :after s8a)
               (s8a :after s9a)
               (s9a :after s10a)
               (s10a :after s11a)
               (s11a :after s11s)
               (s11s :after s12a)
               (s12a :after s13a)
               (s13a :after s14a)
               (s14a :after s15a)
               (s15a :after s16a)
               (s16a :after s17a)
               (s17a :after s18f)
               (s18f :after s19a)
               (s19a :after s20a)
               (s20a :after s20e)
               (s20e :after s21f)
               (s21f :after s22a)
               (s22a :after s23a)
               (s23a :after s24a)
               (s24a :after s25a)
               (s25a :after s26a)
               (s26a :after s27a)
               (s27a :after s28a)
               (s28a :after s29a)
               (s29a :after s30a)
               (s30a :after s31a)
               (s31a :after s32a)
               (s32a :after s32s)
               (s32s :after s33a)
               (s5a :overlap s5f)
               (s6f :overlap s6c)
               (s27a :before s27c)
               (s28a :before s28c)
               (s21f :before s21d)
               (s26a :overlap s26e)
               (s35a :after s36a)
               (s36a :after s36b)
               (s36b :after s37a)
               (s37a :after s38a)
               (s38a :after s39f)
               (s39f :after s40a)
               (s41a :after s42a)
               (s42a :after s42b)
               (s42b :after s43a)
               (s43a :after s44a)
               (s44a :after s45f)
               (s45f :after s46a)
               (s46a :after s47a)
               (s47a :after s48a)
               (s48a :after s49b)
               (document-creation-time :overlap s34a)
               (document-creation-time :overlap s35a)
               (document-creation-time :overlap s41a)
               (document-creation-time :overlap s50a)
               (document-creation-time :overlap s51a)
               (document-creation-time :overlap s52n)
               (document-creation-time :overlap s53a)
               (document-creation-time :overlap s54a)
               (document-creation-time :overlap s55a)
               (document-creation-time :overlap s56a)
               (document-creation-time :overlap s57a)
               (document-creation-time :overlap s58b)
               (document-creation-time :overlap s59a)
               (document-creation-time :overlap s60a)
               (document-creation-time :overlap s61a)
               (document-creation-time :overlap s62a)
               (document-creation-time :overlap s63a)
               (document-creation-time :overlap s64a)
               (document-creation-time :overlap s65a)
               (document-creation-time :overlap s66a)
               (document-creation-time :overlap s67a)
               (document-creation-time :overlap s68h)
               (document-creation-time :overlap s69b)
               (document-creation-time :overlap s70a)
               (document-creation-time :overlap s71a)
               (document-creation-time :overlap s72a)
               (document-creation-time :overlap s73a)
               (document-creation-time :before s74b)
               (s74d :overlap s74b)
               (s74b :before s74l)
               (document-creation-time :before s74e)
               (document-creation-time :overlap s75a)
               (document-creation-time :overlap s76a)
               (document-creation-time :overlap s77a)
               (document-creation-time :before s78b)
               (s78q :before s78r)
               (document-creation-time :before s79b)
               (s78b :after s79b)
               (document-creation-time :before s80b)
               (s80d :overlap s80b)
               (document-creation-time :before s81a)
               (s81d :overlap s81a)
               (document-creation-time :before s82a)
               (s82d :overlap s82a))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1r)
            (author :full-affirmative s2a)
            (author :full-affirmative s3a)
            (author :full-affirmative s3c)
            (author :full-affirmative s4a)
            (author :full-affirmative s4t)
            (s4t :full-affirmative s4d)
            (s4d :unspecified s4e)
            (s4e :unspecified s4f)
            (author :full-affirmative s5a)
            (author :full-affirmative s6f)
            (author :full-affirmative s6i)
            (author :full-affirmative s7f)
            (author :full-affirmative s7j)
            (author :full-affirmative s8a)
            (author :full-affirmative s9a)
            (author :full-affirmative s10a)
            (author :full-affirmative s11a)
            (author :full-affirmative s11s)
            (s11s :full-affirmative s11i)
            (author :full-affirmative s12a)
            (author :full-affirmative s12s)
            (author :full-affirmative s13a)
            (author :full-affirmative s14a)
            (author :full-affirmative s15a)
            (author :full-affirmative s16a)
            (author :full-affirmative s17a)
            (author :full-affirmative s18f)
            (author :full-affirmative s18e)
            (author :full-affirmative s19a)
            (author :full-affirmative s20a)
            (author :full-affirmative s20e)
            (author :full-affirmative s21f)
            (author :full-affirmative s21s)
            (s21s :full-affirmative s21y)
            (author :full-affirmative s22a)
            (author :full-affirmative s22e)
            (author :full-affirmative s23a)
            (author :full-affirmative s24a)
            (author :full-affirmative s25a)
            (author :full-affirmative s25e)
            (author :full-affirmative s26a)
            (author :full-affirmative s27a)
            (author :full-affirmative s28a)
            (author :full-affirmative s29a)
            (author :full-affirmative s29s)
            (s29s :full-affirmative s29j)
            (author :full-affirmative s30a)
            (author :full-affirmative s31a)
            (author :full-affirmative s32a)
            (author :full-affirmative s32s)
            (author :full-affirmative s33a)
            (author :full-affirmative s34a)
            (author :full-affirmative s35a)
            (author :full-affirmative s36a)
            (author :full-affirmative s36b)
            (author :full-affirmative s37a)
            (author :full-affirmative s38a)
            (author :full-affirmative s39h)
            (author :full-affirmative s39f)
            (author :full-affirmative s39j)
            (author :full-affirmative s40a)
            (author :full-affirmative s41a)
            (author :full-affirmative s42a)
            (author :full-affirmative s42b)
            (author :full-affirmative s43a)
            (author :full-affirmative s44a)
            (author :full-affirmative s45h)
            (author :full-affirmative s45f)
            (author :full-affirmative s45j)
            (author :full-affirmative s46a)
            (author :full-affirmative s47a)
            (author :full-affirmative s48a)
            (author :full-affirmative s49i)
            (author :full-affirmative s49b)
            (author :full-affirmative s50a)
            (author :full-affirmative s50d)
            (author :full-affirmative s51a)
            (author :full-affirmative s52n)
            (author :full-affirmative s52e)
            (author :full-affirmative s53a)
            (author :full-affirmative s54a)
            (author :full-affirmative s55a)
            (author :full-affirmative s56a)
            (author :full-affirmative s57a)
            (author :full-affirmative s58b)
            (author :full-affirmative s58c)
            (author :full-affirmative s59a)
            (author :full-affirmative s60a)
            (author :full-affirmative s61a)
            (author :full-affirmative s62a)
            (author :full-affirmative s63a)
            (author :full-affirmative s64a)
            (author :full-affirmative s65a)
            (author :full-affirmative s66a)
            (author :full-affirmative s67a)
            (author :full-affirmative s68b)
            (author :full-affirmative s69b)
            (author :full-affirmative s69c)
            (author :full-affirmative s70a)
            (author :full-affirmative s71a)
            (author :full-affirmative s72a)
            (author :full-affirmative s73a)
            (author :full-affirmative s74b)
            (s74b :full-affirmative s74i)
            (author :full-affirmative s74e)
            (s74e :full-affirmative s74l)
            (s74e :full-affirmative s74r)
            (author :full-affirmative s75a)
            (author :full-affirmative s76a)
            (author :full-affirmative s77a)
            (author :full-affirmative s78b)
            (author :full-affirmative s78i)
            (author :full-affirmative s79b)
            (author :full-affirmative s79c)
            (author :full-affirmative s80b)
            (author :full-affirmative s80i)
            (author :full-affirmative s81a)
            (author :full-affirmative s82a))
    :coref ((s1g :same-entity s2g)
            (s2g :same-entity s34g)
            (s34g :same-entity s50g)
            (s50g :same-entity s58g)
            (s58g :same-entity s59g)
            (s59g :same-entity s74g)
            (s74g :same-entity s75g)
            (s75g :same-entity s76g)
            (s76g :same-entity s77g)
            (s77g :same-entity s78g)
            (s78g :same-entity s80g)
            (s80g :same-entity s81g)
            (s81g :same-entity s82g)
            (s2k :same-entity s3k)
            (s3k :same-entity s7k)
            (s7k :same-entity s14k)
            (s14k :same-entity s16k)
            (s16k :same-entity s18k)
            (s18k :same-entity s19k)
            (s19k :same-entity s20k)
            (s20k :same-entity s23k)
            (s23k :same-entity s25k)
            (s25k :same-entity s35k)
            (s35k :same-entity s40k)
            (s40k :same-entity s70k)
            (s2j :same-entity s4k)
            (s4k :same-entity s5k)
            (s5k :same-entity s8k)
            (s8k :same-entity s9k)
            (s9k :same-entity s12k)
            (s12k :same-entity s14j)
            (s14j :same-entity s21k)
            (s21k :same-entity s22k)
            (s22k :same-entity s27k)
            (s27k :same-entity s28k)
            (s28k :same-entity s29k)
            (s29k :same-entity s31k)
            (s31k :same-entity s32k)
            (s32k :same-entity s41k)
            (s41k :same-entity s47k)
            (s3r :same-entity s6x)
            (s3r :same-entity s8i)
            (s8i :same-entity s14i)
            (s4m :same-entity s8m)
            (s8m :same-entity s12p)
            (s12m :same-entity s13k)
            (s13k :same-entity s32m)
            (s32m :same-entity s33m)
            (s9x :same-entity s6x)
            (s6h :same-entity s11k)
            (s13r :same-entity s27r)
            (s27r :same-entity s29r)
            (s29r :same-entity s32r)
            (s32r :same-entity s46r)
            (s46r :same-entity s47r)
            (s47r :same-entity s49r)
            (s39r :same-entity s45r)
            (s45r :same-entity s46k)
            (s46k :same-entity s49j)
            (s39k :same-entity s45k)
            (s37k :same-entity s43k)
            (s35y :same-entity s36i)
            (s35y :same-entity s41y)
            (s26j :same-entity s30k)
            (s25j :same-entity s26j)
            (s20q :same-entity s25q)
            (s25q :same-entity s26k)
            (s26k :same-entity s40j)
            (s6y :same-entity s18z)
            (s18z :same-entity s23d)
            (s23d :same-entity s37e)
            (s37e :same-entity s43e)
            (s43e :same-entity s48e)
            (s48e :same-entity s49q)
            (s16m :same-entity s17m)
            (s17g :subset-of s3g)
            (s4t :subset-of s3g)
            (s6t :same-entity s4t)
            (s10t :same-entity s6t)
            (s30t :same-entity s10t)
            (s36t :same-entity s30t)
            (s38t :same-entity s36t)
            (s42t :same-entity s41t)
            (s44t :same-entity s42t)
            (s39p :same-entity s45p)
            (s45p :same-entity s48p)
            (s52p :same-entity s53p)
            (s53p :same-entity s54p)
            (s54p :same-entity s55p)
            (s55p :same-entity s56p)
            (s56p :same-entity s58p)
            (s61p :same-entity s63p)
            (s63p :same-entity s65p)
            (s65p :same-entity s66p)
            (s66p :same-entity s67p)
            (s52z :same-entity s56g)
            (s63k :same-entity s64k)
            (s63j :same-entity s64j)
            (s65z :same-entity s64z)
            (s66f :same-entity s64f)
            (s74a :same-event s1r)
            (s1r :same-event s74l)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1g / game
        :name (s1n / name
            :op1 "《"
            :op2 "名"
            :op3 "侦探"
            :op4 "柯南"
            :op5 "&"
            :op6 "金田一"
            :op7 "少年"
            :op8 "之"
            :op9 "事件簿"
            :op10 "两"
            :op11 "大名"
            :op12 "侦探"
            :op13 "的"
            :op14 "相逢"
            :op15 "》"))
    :ARG2 (s1x / 游戏
        :quant 1
        :unit (s1x2 / 款)
        :ARG1-of (s1x3 / 开发-01
            :ARG0 (s1c2 / company
                :name (s1n3 / name
                    :op1 "南梦宫"
                    :op2 "万代"
                    :op3 "游戏"))
            :aspect performance)
        :ARG1-of (s1x4 / 发布-01
            :temporal (s1d2 / date-entity
                :year 2009
                :month 2
                :day 5)
            :place (s1c3 / country
                :name (s1n4 / name
                    :op1 "日本"))
            :aspect performance)
        :medium (s1p / product
            :name (s1n2 / name
                :op1 "任天堂"
                :op2 "DS")))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2x / 作为-02
    :ARG0 (s2a / and
        :op1 (s2i2 / individual-person
            :name (s2n / name
                :op1 "江户川"
                :op2 "柯南"))
        :op2 (s2i3 / individual-person
            :name (s2n2 / name
                :op1 "金田一")))
    :ARG1 (s2x2 / 主角)
    :ARG2 (s2x3 / 章节
        :mod (s2x4 / 每个)
        :part (s2x5 / 游戏
            :mod (s2x6 / 此)))
    :manner (s2x7 / 交替-01
        :ARG0 s2a
        :aspect performance)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3x / 来到-01
    :ARG0 (s3x8 / 一行人
        :ARG2-of (s3i5 / include-91
            :ARG1 (s3a / and
                :op1 (s3i6 / individual-person
                    :name (s3n2 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s3i7 / individual-person
                    :name (s3n3 / name
                        :op1 "毛利"
                        :op2 "兰"))
                :op3 (s3i8 / individual-person
                    :name (s3n4 / name
                        :op1 "毛利"
                        :op2 "小五郎"))
                :op4 (s3i9 / individual-person
                    :name (s3n5 / name
                        :op1 "阿笠"
                        :op2 "博士"))
                :op5 (s3x9 / 等))
            :aspect state))
    :ARG1 (s3i2 / island
        :name (s3n / name
            :op1 "夕闇岛")
        :ARG1-of (s3i3 / identity-91
            :ARG2 (s3x3 / 胜地
                :place-of (s3x4 / 旅游-01
                    :aspect process))
            :aspect state))
    :purpose (s3x2 / 调查-01
        :ARG0 s3x8
        :ARG1 (s3x5 / 神隐
            :ARG1-of (s3i4 / identity-91
                :ARG2 (s3x6 / 现象
                    :mod (s3x7 / 不可思义))))
        :aspect performance)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4x / 遇上-01
        :ARG0 (s4p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s4i5 / individual-person
            :name (s4n3 / name
                :op1 "七濑美雪"))
        :aspect performance)
    :op2 (s4x2 / 决定-01
        :ARG0 s4p
        :ARG1 (s4x3 / 协助-02
            :ARG0 s4p
            :ARG1 s4i5
            :ARG2 (s4x4 / 寻找-01
                :ARG1 (s4a / and
                    :op1 (s4i2 / individual-person
                        :name (s4n / name
                            :op1 "金田一"))
                    :op2 (s4i3 / individual-person
                        :name (s4n2 / name
                            :op1 "剑持勇")
                        :ARG1-of (s4i4 / identity-91
                            :ARG2 (s4x5 / 刑事)))
                    :ARG0-of (s4x6 / 神隐-00
                        :aspect performance))
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5x / 杀-01
        :ARG1 (s5i2 / individual-person
            :name (s5n / name
                :op1 "鸟羽"
                :op2 "美佐")
            :ARG1-of (s5h / have-rel-role-91
                :ARG2 (s5i5 / individual-person
                    :name (s5n2 / name
                        :op1 "金田一"))
                :ARG3 (s5x2 / 同学
                    :temporal (s5x3 / 中学))))
        :temporal (s5x4 / 期间
            :op1 (s5x5 / 寻找-01
                :ARG1 s5i5
                :aspect activity))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 发现-01
    :ARG0 (s6p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s6x2 / 事件
        :quant (s6x4 / 很多)
        :ARG0-of (s6x5 / 奇怪-01
            :aspect state)
        :ARG2-of (s6i2 / include-91
            :ARG1 (s6e / event
                :name (s6n / name
                    :op1 "另"
                    :op2 "一个"
                    :op3 "夕闇岛")
                :ARG1-of (s6x9 / 描述-01
                    :ARG0 (s6i3 / individual-person
                        :name (s6n2 / name
                            :op1 "金田一"))
                    :aspect state))
            :ARG2 (s6x6 / 惨剧
                :temporal (s6x10 / 前
                    :op1 (s6t / temporal-quantity
                        :quant 25
                        :unit (s6x11 / 年))))
            :ARG3 (s6x7 / 事件
                :ARG1-of (s6i4 / identity-91
                    :ARG2 (s6x12 / 自杀-01
                        :ARG0 (s6i5 / individual-person
                            :name (s6n3 / name
                                :op1 "一之濑"
                                :op2 "惠一"))
                        :aspect performance)))
            :ARG4 (s6x8 / 等)
            :aspect state))
    :temporal (s6x3 / 调查-01
        :ARG0 s6p
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 找出-01
        :ARG0 (s7i3 / individual-person
            :name (s7n / name
                :op1 "柯南"))
        :ARG1 (s7x2 / 真凶
            :ARG1-of (s7i4 / identity-91
                :ARG2 (s7i5 / individual-person
                    :name (s7n2 / name
                        :op1 "滨田"
                        :op2 "凉子"))
                :aspect state))
        :temporal (s7x3 / 最终)
        :mod (s7x4 / 成功)
        :aspect performance)
    :op2 (s7i2 / identity-91
        :ARG1 (s7x5 / 身份
            :possessor s7i4
            :ARG0-of (s7x6 / 真实-01
                :aspect state))
        :ARG2 (s7i6 / individual-person
            :name (s7n3 / name
                :op1 "一之濑"
                :op2 "惠子")
            :ARG1-of (s7h / have-rel-role-91
                :ARG2 (s7i7 / individual-person
                    :name (s7n4 / name
                        :op1 "惠一"))
                :ARG3 (s7x7 / 女儿)))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8x / 来到-01
    :ARG0 (s8i2 / individual-person
        :name (s8n / name
            :op1 "金田一"))
    :ARG1 (s8i3 / island
        :name (s8n2 / name
            :op1 "夕闇岛"))
    :reason (s8x2 / 邀请-01
        :ARG0 (s8i4 / individual-person
            :name (s8n3 / name
                :op1 "鸟羽"
                :op2 "美佐"))
        :ARG1 s8i2
        :ARG2 (s8x3 / 来-01
            :ARG0 s8i2
            :ARG1 s8i3
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9b / but-91
    :ARG1 (s9x / 发现-01
        :ARG0 (s9a / and
            :op1 (s9i2 / individual-person
                :name (s9n / name
                    :op1 "金田一"))
            :op2 (s9i3 / individual-person
                :name (s9n2 / name
                    :op1 "剑持"))
            :ARG0-of (s9x8 / 神隐-00
                :aspect performance))
        :ARG1 (s9h / have-location-91
            :ARG1 s9a
            :ARG2 (s9x2 / 岛屿
                :quant 1
                :unit (s9x3 / 个)
                :ARG0-of (s9x4 / 看似-01
                    :ARG1 (s9i4 / island
                        :name (s9n3 / name
                            :op1 "夕闇岛")
                        :temporal (s9x5 / 前
                            :op1 (s9t / temporal-quantity
                                :quant 25
                                :unit (s9x6 / 年)))
                        :ARG0-of (s9x7 / 即-02
                            :ARG2 (s9i6 / island
                                :name (s9n5 / name
                                    :op1 "另"
                                    :op2 "一个"
                                    :op3 "夕闇岛"))
                            :aspect state))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s9x9 / 却)))

# ::snt 10
# sentence level graph:
(s10x / 通信-00
    :ARG0 (s10p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG2 (s10i2 / individual-person
        :name (s10n / name
            :op1 "柯南"))
    :instrument (s10x4 / 徽章
        :mod (s10x5 / 通信-01
            :aspect process)
        :mod (s10x6 / 侦探)
        :ARG1-of (s10x7 / 捡回-01
            :ARG0 s10p
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11c / consecutive
    :op1 (s11x / 杀-01
        :ARG1 (s11x3 / 男子
            :quant 1
            :unit (s11x4 / 名))
        :place (s11x5 / 图书馆)
        :temporal (s11x6 / 之后)
        :aspect performance)
    :op2 (s11x2 / 声称-01
        :ARG0 (s11x7 / 人
            :place (s11x8 / 岛上))
        :ARG1 (s11i2 / identity-91
            :ARG1 (s11x10 / 人
                :mod (s11x11 / 那)
                :unit (s11x12 / 个))
            :ARG2 (s11i3 / individual-person
                :name (s11n / name
                    :op1 "一之濑"
                    :op2 "惠一")
                :ARG1-of (s11i4 / identity-91
                    :ARG2 (s11x13 / 者
                        :ARG0-of (s11x14 / 掌权-01
                            :place (s11x15 / 岛上)
                            :aspect state))
                    :aspect state))
            :aspect state)
        :mod (s11x9 / 都)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12x / 发现-01
    :ARG0 (s12i2 / individual-person
        :name (s12n / name
            :op1 "金田一"))
    :ARG1 (s12i3 / identity-91
        :ARG1 (s12x2 / 真凶)
        :ARG2 (s12i4 / individual-person
            :ARG0-of (s12x3 / 声称-01
                :ARG1 (s12i5 / individual-person
                    :name (s12n2 / name
                        :op1 "鸟羽"
                        :op2 "美鹤")
                    :ARG1-of (s12i6 / identity-91
                        :ARG2 (s12x4 / 母亲
                            :ARG3-of (s12h / have-rel-role-91
                                :ARG2 (s12i7 / individual-person
                                    :name (s12n3 / name
                                        :op1 "鸟羽"
                                        :op2 "美佐"))))
                        :aspect state))
                :aspect state))
        :aspect state)
    :manner (s12x5 / 调查-01
        :ARG0 s12i2
        :aspect performance)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13x / 带走-01
        :ARG0 (s13i2 / individual-person
            :name (s13n / name
                :op1 "日冲龙平")
            :ARG1-of (s13i4 / identity-91
                :ARG2 (s13x3 / 领袖
                    :mod (s13x4 / 矿工))
                :aspect state))
        :ARG1 (s13i3 / individual-person
            :name (s13n2 / name
                :op1 "美鹤"))
        :temporal (s13x2 / 随即)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 袭击-01
    :ARG1 (s14i2 / island
        :name (s14n / name
            :op1 "夕闇岛")
        :ARG1-of (s14x6 / 所在-01
            :ARG0 (s14i4 / individual-person
                :name (s14n3 / name
                    :op1 "柯南"))
            :aspect state))
    :instrument (s14x2 / 炸弹)
    :manner (s14x3 / 接连-01)
    :temporal (s14x5 / 破解-01
        :ARG0 (s14i3 / individual-person
            :name (s14n2 / name
                :op1 "金田一"))
        :ARG1 (s14x4 / 案件)
        :aspect activity)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15x / 炸毁-01
    :ARG1 (s15a / and
        :op1 (s15x2 / 轮船)
        :op2 (s15x3 / 餐厅
            :place (s15x5 / 海上))
        :op3 (s15x4 / 馆
            :topic (s15x7 / 数据
                :mod (s15x8 / 乡土))))
    :quant (s15x9 / 均)
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16x / 发现-01
    :ARG0 (s16i2 / individual-person
        :name (s16n / name
            :op1 "柯南"))
    :ARG1 (s16x2 / 矿坑
        :quant 1
        :unit (s16x3 / 个)
        :ARG1-of (s16x4 / 废弃-01
            :aspect state))
    :place (s16x5 / 下
        :op1 (s16x6 / 馆
            :topic (s16x7 / 资料
                :mod (s16x8 / 乡土))
            :ARG1-of (s16x9 / 炸毁-01
                :aspect performance)))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17x / 神隐-00
    :ARG0 (s17x2 / 团
        :part (s17x3 / 侦探
            :mod (s17x4 / 少年)))
    :temporal (s17x5 / 当晚)
    :temporal (s17x6 / 调查-01
        :ARG0 s17x2
        :ARG1 (s17x8 / 矿坑
            :ARG1-of (s17x9 / 废弃-01
                :aspect performance))
        :aspect activity)
    :mod (s17x7 / 亦)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "柯南"))
        :ARG1 (s18x4 / 尸体
            :possessor (s18a2 / and
                :op1 (s18i3 / individual-person
                    :name (s18n2 / name
                        :op1 "箍"
                        :op2 "山彻")
                    :ARG1-of (s18i5 / identity-91
                        :ARG2 (s18x5 / 记者
                            :ARG0-of (s18x6 / 调查-01
                                :ARG1 (s18x7 / 惨剧
                                    :temporal (s18x8 / 前
                                        :op1 (s18t / temporal-quantity
                                            :unit (s18x9 / 年)
                                            :quant 25)))
                                :aspect activity))))
                :op2 (s18i4 / individual-person
                    :name (s18n3 / name
                        :op1 "宫濑")
                    :ARG1-of (s18h / have-rel-role-91
                        :ARG2 s18i3
                        :ARG3 (s18x10 / 导师)))))
        :mod (s18x2 / 接连)
        :temporal (s18x3 / 之后)
        :aspect performance)
    :op2 (s18e / exist-91
        :ARG1 (s18x11 / 附近
            :op1 s18x4)
        :ARG2 (s18x12 / 炸弹)
        :mod (s18x13 / 均)
        :aspect state))

# ::snt 19
# sentence level graph:
(s19x / 发现-01
    :ARG0 (s19i2 / individual-person
        :name (s19n / name
            :op1 "柯南"))
    :ARG1 (s19e / exist-91
        :ARG1 (s19x4 / 事件
            :ARG1-of (s19i3 / identity-91
                :ARG2 (s19x6 / 袭击-01
                    :instrument (s19x7 / 炸弹)
                    :aspect performance)
                :aspect state))
        :ARG2 (s19x5 / 犯人
            :quant 2
            :unit (s19x8 / 个)
            :ARG1-of (s19i4 / identity-91
                :ARG2 (s19a / and
                    :op1 (s19x9 / 真凶)
                    :op2 (s19x10 / 者
                        :ARG0-of (s19x11 / 抄袭-01
                            :aspect performance)))
                :aspect state))
        :aspect state)
    :mod (s19x2 / 更)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20b / but-91
    :ARG1 (s20x / 找出-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "柯南"))
        :ARG1 (s20x4 / 者
            :ARG0-of (s20x5 / 抄袭-01
                :aspect performance)
            :ARG1-of (s20i3 / identity-91
                :ARG2 (s20i4 / individual-person
                    :name (s20n2 / name
                        :op1 "仓本"
                        :op2 "高史")
                    :ARG1-of (s20h2 / have-rel-role-91
                        :ARG2 (s20i7 / individual-person
                            :name (s20n3 / name
                                :op1 "木本"
                                :op2 "阳司")
                            :ARG1-of (s20x7 / 者
                                :ARG0-of (s20x8 / 掌权-01
                                    :aspect state
                                    :place (s20x9 / 上
                                        :op1 (s20x10 / 岛屿)))))
                        :ARG3 (s20x6 / 秘书)))
                :aspect state))
        :temporal (s20x3 / 最终)
        :aspect performance)
    :ARG2 (s20x2 / 掳走-01
        :ARG0 (s20x12 / 真凶
            :mod (s20x13 / 袭击-01
                :instrument (s20x14 / 炸弹)
                :aspect performance))
        :ARG1 s20i7
        :temporal (s20x11 / 随即)
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 发现-01
        :ARG0 (s21i2 / individual-person
            :name (s21n / name
                :op1 "金田一"))
        :ARG1 (s21x3 / 女孩
            :ARG0-of (s21x4 / 失忆-00
                :reason (s21x5 / 目睹-01
                    :ARG0 s21x3
                    :ARG1 (s21x9 / 事件
                        :ARG1-of (s21i3 / identity-91
                            :ARG2 (s21x10 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect state)
                :aspect state)
            :quant 1
            :unit (s21x6 / 个))
        :place (s21x7 / 上
            :op1 (s21x8 / 海滩))
        :temporal (s21x11 / 后
            :op1 (s21x12 / 解决-01
                :ARG0 s21i2
                :ARG1 (s21x13 / 事件
                    :ARG1-of (s21i4 / identity-91
                        :ARG2 (s21x14 / 杀-01
                            :ARG1 (s21i5 / individual-person
                                :name (s21n2 / name
                                    :op1 "一之濑"
                                    :op2 "惠一"))
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op2 (s21x2 / 声称-01
        :ARG0 (s21x15 / 岛民)
        :ARG1 (s21i6 / identity-91
            :ARG1 (s21x16 / 者
                :ARG0-of (s21x17 / 死-01
                    :place (s21x18 / 事件
                        :mod (s21x19 / 该)
                        :ARG1-of (s21i7 / identity-91
                            :ARG2 (s21x20 / 杀人-01
                                :aspect performance)
                            :aspect state))
                    :aspect performance))
            :ARG2 (s21x21 / 者
                :ARG0-of (s21x22 / 掌权-01
                    :aspect state)
                :mod (s21x23 / 另)
                :quant 1
                :unit (s21x24 / 个)
                :ARG1-of (s21i8 / identity-91
                    :ARG2 (s21i9 / individual-person
                        :name (s21n3 / name
                            :op1 "双叶"
                            :op2 "要"))
                    :aspect state))
            :aspect state)
        :aspect state
        :mod (s21x25 / 都)))

# ::snt 22
# sentence level graph:
(s22b / but-91
    :ARG1 (s22x / 找出-01
        :ARG0 (s22i2 / individual-person
            :name (s22n / name
                :op1 "金田一"))
        :ARG1 (s22i3 / individual-person
            :name (s22n2 / name
                :op1 "须永"
                :op2 "秀雄")
            :ARG1-of (s22i5 / identity-91
                :ARG2 (s22x6 / 真凶)
                :aspect state))
        :medium (s22x3 / 证词
            :ARG1 (s22i4 / implicit-predicate
                :ARG0 (s22x4 / 女孩
                    :ARG0-of (s22x5 / 失忆-00
                        :aspect state))))
        :aspect performance)
    :ARG2 (s22x2 / 逃走-01
        :ARG0 s22i3
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 参加-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "柯南"))
    :ARG1 (s23x2 / 宴会
        :ARG1-of (s23x3 / 举办-01
            :ARG0 (s23x4 / 者
                :ARG0-of (s23x5 / 掌权-01
                    :aspect state
                    :place (s23i3 / island
                        :name (s23n2 / name
                            :op1 "夕闇岛"))))
            :aspect performance))
    :purpose (s23x6 / 调查-01
        :ARG0 s23i2
        :ARG1 (s23x7 / 惨剧
            :temporal (s23x8 / 前
                :op1 (s23t / temporal-quantity
                    :quant 25
                    :unit (s23x9 / 年))))
        :aspect activity)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 杀-01
    :ARG1 (s24a / and
        :op1 (s24i2 / individual-person
            :name (s24n / name
                :op1 "土田"
                :op2 "幸惠")
            :ARG1-of (s24h / have-rel-role-91
                :ARG2 (s24i4 / individual-person
                    :name (s24n3 / name
                        :op1 "土田"
                        :op2 "文子")
                    :ARG1-of (s24i5 / identity-91
                        :ARG2 (s24x4 / 者
                            :ARG0-of (s24x5 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x3 / 女儿)
                :aspect state))
        :op2 (s24i3 / individual-person
            :name (s24n2 / name
                :op1 "水川"
                :op2 "英二")
            :ARG1-of (s24h2 / have-rel-role-91
                :ARG2 (s24i6 / individual-person
                    :name (s24n4 / name
                        :op1 "水川"
                        :op2 "助吉")
                    :ARG1-of (s24i7 / identity-91
                        :ARG2 (s24x7 / 者
                            :ARG0-of (s24x8 / 掌权-01
                                :aspect state))
                        :aspect state))
                :ARG3 (s24x6 / 儿子)
                :aspect state)))
    :place (s24x2 / 宴会)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25b / but-91
    :ARG1 (s25x / 发现-01
        :ARG0 (s25i3 / individual-person
            :name (s25n / name
                :op1 "柯南"))
        :ARG1 (s25i4 / identity-91
            :ARG1 (s25x2 / 真凶)
            :ARG2 (s25i5 / individual-person
                :name (s25n2 / name
                    :op1 "土田"
                    :op2 "明美")
                :ARG1-of (s25h / have-rel-role-91
                    :ARG2 (s25i6 / individual-person
                        :name (s25n3 / name
                            :op1 "土田"
                            :op2 "文子"))
                    :ARG3 (s25x3 / 女儿)))
            :aspect state)
        :temporal (s25x4 / 最终)
        :aspect performance)
    :ARG2 (s25i2 / identity-91
        :ARG1 (s25x5 / 者
            :ARG0-of (s25x6 / 指使-01
                :ARG1 s25i5
                :aspect performance))
        :ARG2 (s25i7 / individual-person
            :name (s25n4 / name
                :op1 "浅见"
                :op2 "京太郎")
            :ARG1-of (s25i8 / identity-91
                :ARG2 (s25x8 / 真凶
                    :mod (s25x9 / 袭击-01
                        :instrument (s25x10 / 炸弹)
                        :aspect performance))
                :aspect state))
        :mod (s25x7 / 却)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26x / 掳走-01
    :ARG0 (s26i2 / individual-person
        :name (s26n / name
            :op1 "浅见"
            :op2 "京太郎"))
    :ARG1 (s26a / and
        :op1 (s26i3 / individual-person
            :name (s26n2 / name
                :op1 "土田"
                :op2 "文子"))
        :op2 (s26i4 / individual-person
            :name (s26n3 / name
                :op1 "水川"
                :op2 "助吉")))
    :temporal (s26x2 / 逃走-01
        :ARG0 s26i2
        :aspect activity)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27x / 带到-01
    :ARG0 (s27i2 / individual-person
        :name (s27n / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG1 (s27i3 / individual-person
        :name (s27n2 / name
            :op1 "金田一"))
    :ARG2 (s27x2 / 公馆
        :possessor (s27i4 / individual-person
            :name (s27n3 / name
                :op1 "三井"
                :op2 "镇长")))
    :temporal (s27x3 / 后
        :op1 (s27x4 / 侦破-01
            :ARG0 s27i3
            :ARG1 (s27x5 / 案件)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG2 (s28x / 包围-01
        :ARG0 (s28x2 / 矿工)
        :ARG1 (s28x3 / 公馆)
        :mod (s28x4 / 便)
        :temporal (s28x5 / 后
            :op1 (s28x6 / 进入-01
                :ARG0 (s28i2 / individual-person
                    :name (s28n / name
                        :op1 "金田一"))
                :ARG1 s28x3
                :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 发现-01
        :ARG0 (s29i2 / individual-person
            :name (s29n / name
                :op1 "金田一"))
        :ARG1 (s29x4 / 尸体
            :quant 1
            :unit (s29x5 / 具))
        :mod (s29x3 / 还)
        :aspect performance)
    :op2 (s29x2 / 声称-01
        :ARG0 (s29x6 / 人
            :ARG2-of (s29i6 / include-91
                :ARG1 (s29a / and
                    :op1 (s29i3 / individual-person
                        :name (s29n2 / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s29x7 / 等))))
        :ARG1 (s29i4 / identity-91
            :ARG1 (s29x8 / 者
                :ARG0-of (s29x9 / 死-01
                    :aspect performance))
            :ARG2 (s29i5 / individual-person
                :name (s29n3 / name
                    :op1 "三井"
                    :op2 "镇长")))
        :mod (s29x10 / 则)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30x / 发现-01
    :ARG0 (s30p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s30i2 / individual-person
        :name (s30n / name
            :op1 "土田"
            :op2 "文子"))
    :mod (s30x2 / 亦)
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 揭露-01
    :ARG0 (s31i2 / individual-person
        :name (s31n / name
            :op1 "金田一"))
    :ARG1 (s31i3 / identity-91
        :ARG1 (s31x3 / 真凶)
        :ARG2 (s31i4 / individual-person
            :name (s31n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :aspect state)
    :temporal (s31x2 / 最后)
    :aspect state)

# ::snt 32
# sentence level graph:
(s32c / consecutive
    :op1 (s32x / 困-01
        :ARG0 (s32i3 / individual-person
            :name (s32n2 / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s32x4 / 人
            :ARG2-of (s32i5 / include-91
                :ARG1 (s32a / and
                    :op1 (s32i4 / individual-person
                        :name (s32n3 / name
                            :op1 "金田一"))
                    :op2 (s32x5 / 等))))
        :ARG2 (s32x6 / 中
            :op1 (s32x7 / 小屋
                :mod (s32x8 / 炸弹)))
        :aspect state
        :temporal (s32x9 / 随即))
    :op2 (s32x2 / 救出-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "鸟羽"
                :op2 "美鹤"))
        :ARG1 s32x4
        :mod (s32x3 / 幸好)
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 表明-01
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "鸟羽"
            :op2 "美鹤"))
    :ARG1 (s33i3 / identity-91
        :ARG1 s33i2
        :ARG2 (s33i4 / individual-person
            :name (s33n2 / name
                :op1 "鸟羽"
                :op2 "美悠")
            :ARG1-of (s33h / have-rel-role-91
                :ARG2 (s33i5 / individual-person
                    :name (s33n3 / name
                        :op1 "鸟羽"
                        :op2 "美佐"))
                :ARG3 (s33x3 / 姊姊)))
        :aspect state)
    :temporal (s33x2 / 之后)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34e / exist-91
    :ARG1 (s34x2 / 游戏
        :mod (s34x4 / 此))
    :ARG2 (s34x3 / 结局
        :quant 2
        :unit (s34x5 / 个)
        :ARG1-of (s34i2 / identity-91
            :ARG2 (s34a / and
                :op1 (s34x6 / 结局
                    :topic (s34i3 / individual-person
                        :name (s34n / name
                            :op1 "柯南")))
                :op2 (s34x7 / 结局
                    :topic (s34i4 / individual-person
                        :name (s34n2 / name
                            :op1 "金田一"))))
            :mod (s34x8 / 分别-01)
            :aspect state))
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 知道-01
    :ARG0 (s35i2 / individual-person
        :name (s35n / name
            :op1 "柯南"))
    :ARG1 (s35i3 / identity-91
        :ARG1 (s35i6 / island
            :name (s35n4 / name
                :op1 "另"
                :op2 "一个"
                :op3 "夕闇岛")
            :ARG1-of (s35x5 / 所谓-01
                :aspect state))
        :ARG2 (s35i5 / island
            :name (s35n3 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s35x2 / 结局
        :topic s35i2)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 来到-01
        :ARG0 (s36p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s36i2 / island
            :name (s36n / name
                :op1 "日暮"
                :op2 "岛"))
        :reason (s36t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s36x2 / 破案-01
        :ARG0 (s36a2 / and
            :op1 s36p
            :op2 (s36i3 / individual-person
                :name (s36n2 / name
                    :op1 "金田一")))
        :manner (s36x3 / 连手)
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37b / but-91
    :ARG1 (s37x / 杀掉-01
        :ARG1 (s37i2 / individual-person
            :name (s37n / name
                :op1 "熊田"
                :op2 "巡警"))
        :instrument (s37x2 / 炸弹)
        :temporal (s37x3 / 说出-01
            :ARG0 s37i2
            :ARG1 (s37x4 / 惨剧
                :temporal (s37x5 / 前
                    :op1 (s37t / temporal-quantity
                        :quant 25
                        :unit (s37x6 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38x / 发现-01
    :ARG0 (s38p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s38x2 / 炸弹
        :quant (s38x6 / 大量))
    :mod (s38x3 / 还)
    :place (s38x4 / 矿坑
        :place (s38x5 / 地下))
    :aspect performance)

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39x / 合作-01
        :ARG0 (s39x2 / 人
            :quant 2)
        :ARG1 (s39x3 / 侦破-01
            :ARG0 s39x2
            :ARG1 (s39x4 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s39x5 / 发现-01
        :ARG0 s39x2
        :ARG1 (s39i3 / identity-91
            :ARG1 (s39x6 / 真凶)
            :ARG2 (s39i4 / individual-person
                :name (s39n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s39i2 / identity-91
        :ARG1 s39i4
        :ARG2 (s39i5 / individual-person
            :name (s39n2 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s39i6 / identity-91
                :ARG2 (s39x7 / 者
                    :ARG0-of (s39x8 / 掌权-01
                        :aspect state
                        :place (s39i7 / island
                            :name (s39n3 / name
                                :op1 "夕闇岛")))
                    :ARG1-of (s39h / have-degree-91
                        :ARG2 (s39x9 / 高)
                        :ARG3 (s39x10 / 最)))
                :aspect state))
        :aspect state))

# ::snt 40
# sentence level graph:
(s40x / 击败-01
    :ARG0 (s40i2 / individual-person
        :name (s40n / name
            :op1 "柯南"))
    :ARG1 (s40i3 / individual-person
        :name (s40n2 / name
            :op1 "浅见"
            :op2 "京太郎"))
    :mod (s40x2 / 亦)
    :temporal (s40x3 / 之后)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41x / 知道-01
    :ARG0 (s41i2 / individual-person
        :name (s41n / name
            :op1 "金田一"))
    :ARG1 (s41i3 / identity-91
        :ARG1 (s41x3 / 岛屿
            :ARG2-of (s41h / have-location-91
                :ARG1 (s41p / person
                    :refer-person 3rd
                    :refer-number plural)))
        :ARG2 (s41i4 / island
            :name (s41n2 / name
                :op1 "日暮"
                :op2 "岛"))
        :aspect state)
    :topic (s41x2 / 结局
        :topic s41i2)
    :aspect state)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42x / 回到-01
        :ARG0 (s42p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s42i2 / island
            :name (s42n / name
                :op1 "夕闇岛"))
        :reason (s42t / thing
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s42x2 / 破案-01
        :ARG0 (s42a2 / and
            :op1 s42p
            :op2 (s42i3 / individual-person
                :name (s42n2 / name
                    :op1 "柯南")))
        :manner (s42x3 / 连手)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43b / but-91
    :ARG1 (s43x / 杀掉-01
        :ARG1 (s43i2 / individual-person
            :name (s43n / name
                :op1 "熊田"
                :op2 "巡警"))
        :temporal (s43x2 / 说出-01
            :ARG0 s43i2
            :ARG1 (s43x3 / 惨剧
                :temporal (s43x4 / 前
                    :op1 (s43t / temporal-quantity
                        :quant 25
                        :unit (s43x5 / 年))))
            :aspect process)
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44x / 遇到-01
    :ARG0 (s44p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s44i2 / individual-person
        :name (s44n / name
            :op1 "鸟羽"
            :op2 "美悠"))
    :mod (s44x2 / 还)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 合作-01
        :ARG0 (s45x4 / 人
            :quant 2)
        :ARG1 (s45x2 / 侦破-01
            :ARG0 s45x4
            :ARG1 (s45x3 / 案件)
            :aspect performance)
        :aspect state)
    :op2 (s45x5 / 发现-01
        :ARG0 s45x4
        :ARG1 (s45i2 / identity-91
            :ARG1 (s45x6 / 真凶)
            :ARG2 (s45i3 / individual-person
                :name (s45n / name
                    :op1 "久保"
                    :op2 "哲也"))
            :aspect state)
        :aspect performance)
    :op3 (s45i4 / identity-91
        :ARG1 s45i3
        :ARG2 (s45i5 / individual-person
            :name (s45n3 / name
                :op1 "日冲"
                :op2 "龙一")
            :ARG1-of (s45i6 / identity-91
                :ARG2 (s45x7 / 者
                    :ARG1-of (s45h / have-degree-91
                        :ARG2 (s45x9 / 高)
                        :ARG3 (s45x8 / 最))
                    :ARG0-of (s45x10 / 掌权-01
                        :aspect state
                        :place (s45i7 / island
                            :name (s45n2 / name
                                :op1 "夕闇岛"))))
                :aspect state))
        :aspect state))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46x / 带走-01
        :ARG0 (s46i2 / individual-person
            :name (s46n / name
                :op1 "日冲"
                :op2 "龙平"))
        :ARG1 (s46i3 / individual-person
            :name (s46n2 / name
                :op1 "日冲"
                :op2 "龙一"))
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47x / 击败-01
    :ARG0 (s47i2 / individual-person
        :name (s47n / name
            :op1 "金田一"))
    :ARG1 (s47i3 / individual-person
        :name (s47n2 / name
            :op1 "日冲"
            :op2 "龙平"))
    :ARG0-of (s47x2 / 成功-01
        :aspect state)
    :temporal (s47x3 / 最终)
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48x / 知道-01
    :ARG0 (s48x2 / 人
        :quant 2)
    :ARG1 (s48i2 / identity-91
        :ARG1 (s48x8 / 惨剧
            :temporal (s48x9 / 前
                :op1 (s48t / temporal-quantity
                    :quant 25
                    :unit (s48x10 / 年))))
        :ARG2 (s48c / consecutive
            :op1 (s48x7 / 找到-01
                :ARG1 (s48x11 / 金矿)
                :place (s48i3 / island
                    :name (s48n / name
                        :op1 "夕闇岛"))
                :aspect performance)
            :op2 (s48x5 / 杀掉-01
                :ARG0 (s48i4 / island
                    :name (s48n2 / name
                        :op1 "日暮"
                        :op2 "岛")
                    :ARG1-of (s48x16 / 领导-01
                        :ARG0 (s48i7 / individual-person
                            :name (s48n4 / name
                                :op1 "日冲"
                                :op2 "龙一"))
                        :aspect state))
                :ARG1 (s48a2 / and
                    :op1 (s48x13 / 者
                        :ARG0-of (s48x15 / 掌权-01
                            :aspect state
                            :place s48i3))
                    :op2 (s48x14 / 居民
                        :ARG0-of (s48i6 / implicit-predicate
                            :ARG1 s48i3)))
                :quant (s48x12 / 全部)
                :aspect performance)
            :op3 (s48x4 / 抢-04
                :ARG0 s48i4
                :ARG1 s48x11
                :aspect performance)
            :op4 (s48x19 / 更改-01
                :ARG0 s48i4
                :ARG1 (s48x17 / 名称
                    :possessor s48n2)
                :aspect performance
                :end-state (s48i9 / island
                    :name (s48n5 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :temporal (s48x6 / 最终)
    :aspect state)

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / identity-91
        :ARG1 (s49x2 / 人
            :ARG2-of (s49i8 / include-91
                :ARG1 (s49a2 / and
                    :op1 (s49i3 / individual-person
                        :name (s49n / name
                            :op1 "日冲"
                            :op2 "龙平"))
                    :op2 (s49x3 / 等))))
        :ARG2 (s49x4 / 者
            :ARG0-of (s49x5 / 生还-01
                :aspect performance
                :place (s49i4 / island
                    :name (s49n2 / name
                        :op1 "夕闇岛"))))
        :aspect state)
    :op2 (s49x / 报复-01
        :ARG0 s49x2
        :ARG2 (s49x6 / 者
            :ARG0-of (s49x7 / 掌权-01
                :aspect state
                :place (s49i5 / island
                    :name (s49n3 / name
                        :op1 "日暮"
                        :op2 "岛")))
            :example (s49a3 / and
                :op1 (s49i6 / individual-person
                    :name (s49n4 / name
                        :op1 "日冲"
                        :op2 "龙一"))
                :op2 (s49x8 / 等)))
        :manner (s49x9 / 方式
            :ARG1-of (s49i7 / identity-91
                :ARG2 (s49x10 / 重现-01
                    :ARG1 (s49x11 / 惨剧
                        :temporal (s49x12 / 前
                            :op1 (s49t / temporal-quantity
                                :quant 25
                                :unit (s49x13 / 年))))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50h / have-reason-91
    :ARG1 (s50x / 发展-05
        :ARG0 (s50x9 / 主线
            :part (s50x8 / 故事
                :part s50x3))
        :manner (s50x10 / 形式
            :mod (s50x11 / 单线))
        :aspect performance)
    :ARG2 (s50x2 / 进行-04
        :ARG0 (s50x3 / 游戏
            :mod (s50x4 / 此))
        :manner (s50x5 / 形式
            :ARG1-of (s50i2 / identity-91
                :ARG2 (s50x6 / 小说
                    :mod (s50x7 / 视觉))
                :aspect state))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 进行-04
    :ARG0 (s51x2 / 游戏
        :quant (s51x3 / 大部分))
    :manner (s51x4 / 形式
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x5 / 侦查-01
                :aspect process)))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x4 / 选择-01
        :ARG0 (s52x2 / 玩家)
        :ARG1 (s52x22 / 指令)
        :aspect performance
        :manner (s52x / 需要-02
            :ARG0 s52x2
            :ARG2 (s52x3 / 触-01
                :ARG0 s52x2
                :ARG1 (s52x5 / 荧幕)
                :manner (s52x6 / 轻)
                :aspect performance)
            :aspect state))
    :op2 (s52i2 / identity-91
        :ARG1 (s52x7 / 指令)
        :ARG2 (s52a3 / and
            :op1 (s52x8 / 指令
                :purpose (s52x9 / 对话-01
                    :aspect process))
            :op2 (s52x10 / 指令
                :purpose (s52x14 / 移动-01
                    :aspect process))
            :op3 (s52x11 / 指令
                :purpose (s52x15 / 调查-01
                    :aspect process))
            :op4 (s52x12 / 指令
                :purpose (s52x16 / 检查-01
                    :ARG1 (s52x18 / 词
                        :mod (s52x19 / 关键))
                    :aspect process))
            :op5 (s52x13 / 指令
                :mod (s52x17 / 特别)))
        :aspect state
        :mod (s52x21 / 分别))
    :topic (s52x20 / 侦查-01
        :aspect performance))

# ::snt 53
# sentence level graph:
(s53x / 让-02
    :ARG0 (s53x2 / 指令
        :purpose (s53x3 / 对话-01
            :aspect process))
    :ARG1 (s53x4 / 玩家)
    :ARG2 (s53a / and
        :op1 (s53x5 / 沟通-01
            :ARG0 s53x4
            :ARG1 (s53x7 / 角色
                :mod (s53x8 / 不同)
                :refer-number plural)
            :aspect performance)
        :op2 (s53x6 / 获取-01
            :ARG0 s53x4
            :ARG1 (s53a2 / and
                :op1 (s53x9 / 信息)
                :op2 (s53x10 / 意见)
                :mod (s53x12 / 一定))
            :aspect performance))
    :aspect state)

# ::snt 54
# sentence level graph:
(s54x / 让-02
    :ARG0 (s54x2 / 指令
        :purpose (s54x3 / 移动-01
            :aspect process))
    :ARG1 (s54x4 / 玩家)
    :ARG2 (s54x5 / 移动-01
        :ARG0 s54x4
        :goal (s54x6 / 地点
            :mod (s54x7 / 不同))
        :aspect performance)
    :aspect state)

# ::snt 55
# sentence level graph:
(s55x / 让-02
    :ARG0 (s55x2 / 指令
        :purpose (s55x5 / 调查-01
            :aspect process))
    :ARG1 (s55x3 / 玩家)
    :ARG2 (s55x4 / 调查-01
        :ARG0 s55x3
        :ARG1 (s55x6 / 事物
            :ARG0-of (s55x7 / 可疑-01
                :aspect state)
            :place (s55x8 / 地
                :ARG1-of (s55x9 / 所在-01
                    :ARG0 s55x3
                    :aspect state)))
        :aspect performance)
    :aspect state)

# ::snt 56
# sentence level graph:
(s56x / 让-02
    :ARG0 (s56x2 / 指令
        :purpose (s56x5 / 检查-01
            :ARG1 (s56x6 / 词
                :mod (s56x7 / 关键))
            :aspect process))
    :ARG1 (s56x3 / 玩家)
    :ARG2 (s56x4 / 检查-01
        :ARG1 (s56x8 / 词
            :mod (s56x9 / 关键)
            :ARG1-of (s56x10 / 得-01
                :ARG0 s56x3
                :aspect performance)
            :ARG1-of (s56i2 / identity-91
                :ARG2 (s56a / and
                    :op1 (s56x11 / 证据)
                    :op2 (s56x12 / 证言)
                    :op3 (s56x13 / 证人))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 57
# sentence level graph:
(s57i2 / identity-91
    :ARG1 (s57x / 指令
        :mod (s57x2 / 特别))
    :ARG2 (s57a / and
        :op1 (s57x3 / 指令
            :ARG0-of (s57x5 / 启动-01
                :ARG1 (s57x6 / 对决-01
                    :ARG0 (s57a2 / and
                        :op1 (s57x7 / 主角)
                        :op2 (s57x8 / 真凶))
                    :aspect performance)
                :aspect performance))
        :op2 (s57x4 / 使用-01
            :ARG1 (s57x9 / 徽章
                :purpose (s57x10 / 通信-00
                    :aspect process))
            :aspect performance))
    :aspect state)

# ::snt 58
# sentence level graph:
(s58x / 让-02
    :ARG0 (s58x2 / 系统
        :part (s58x3 / 词
            :mod (s58x4 / 关键))
        :ARG1-of (s58x5 / 使用-01
            :ARG0 (s58x6 / 游戏
                :mod (s58x7 / 此))
            :aspect state))
    :ARG1 (s58a / and
        :op1 (s58x8 / 结合-02
            :ARG0 (s58x12 / 玩家)
            :ARG1 (s58x9 / 词
                :mod (s58x10 / 关键)
                :mod (s58x11 / 相关))
            :ARG2 (s58x13 / 词
                :mod (s58x14 / 关键)
                :mod (s58x15 / 新)
                :quant 1
                :unit (s58x16 / 个))
            :aspect performance
            :modal-predicate s58x)
        :op2 (s58x18 / 检查-01
            :ARG0 s58x12
            :ARG1 (s58x19 / 词
                :mod (s58x20 / 关键)
                :ARG1-of (s58x22 / 得-01
                    :ARG0 s58x12
                    :aspect performance))
            :aspect performance))
    :aspect state)

# ::snt 59
# sentence level graph:
(s59x / 包含-01
    :ARG0 (s59x15 / 游戏
        :mod (s59x16 / 此))
    :ARG1 (s59x4 / 调查
        :ARG1-of (s59i2 / identity-91
            :ARG2 (s59a2 / and
                :op1 (s59x5 / 调查
                    :instrument (s59x6 / 俯视图))
                :op2 (s59x7 / 调查
                    :mod (s59x8 / 3d))
                :op3 (s59x9 / 调查
                    :instrument (s59x10 / 笔记)))
            :mod (s59x11 / 分别)
            :aspect state)
        :manner (s59x12 / 形式
            :unit (s59x13 / 种)
            :quant 3)
        :ARG0-of (s59x14 / 特殊-01
            :aspect state))
    :aspect state
    :mod (s59x3 / 还)
    :ARG1-of (s59s / subtract-91
        :ARG2 (s59t / thing
            :refer-number singular
            :refer-person 3rd)))

# ::snt 60
# sentence level graph:
(s60i2 / identity-91
    :ARG1 (s60x / 调查
        :instrument (s60x2 / 俯视图))
    :ARG2 (s60x3 / 调查-01
        :ARG1 (s60x5 / 地
            :ARG1-of (s60x6 / 所在-01
                :ARG0 (s60a / and
                    :op1 (s60x7 / 人
                        :ARG0-of (s60x9 / 不同-01
                            :aspect state))
                    :op2 (s60x8 / 物
                        :ARG0-of s60x9))
                :temporal (s60x10 / 发生-01
                    :ARG0 (s60x11 / 凶案)
                    :aspect performance)
                :aspect state))
        :instrument (s60x4 / 俯视图)
        :aspect endeavor)
    :aspect state)

# ::snt 61
# sentence level graph:
(s61i2 / identity-91
    :ARG1 (s61x / 调查
        :mod (s61x2 / 3d))
    :ARG2 (s61h / have-reason-91
        :ARG1 (s61x3 / 让-02
            :ARG1 (s61x8 / 检查-01
                :ARG0 (s61x9 / 玩家)
                :ARG1 (s61x10 / 部分
                    :mod (s61x11 / 每个)
                    :part (s61x12 / 证物))
                :aspect performance)
            :aspect state)
        :ARG2 (s61x4 / 显示-01
            :ARG1 (s61x7 / 证物)
            :manner (s61x5 / 形式
                :mod (s61x6 / 立体))
            :aspect performance))
    :aspect state)

# ::snt 62
# sentence level graph:
(s62i2 / identity-91
    :ARG1 (s62x / 调查
        :instrument (s62x2 / 笔记))
    :ARG2 (s62a / and
        :op1 (s62x3 / 检查-01
            :ARG1 (s62x5 / 物品)
            :aspect performance)
        :op2 (s62x4 / 填写-01
            :ARG1 (s62x6 / 答案)
            :aspect performance))
    :aspect state)

# ::snt 63
# sentence level graph:
(s63x / 进入-01
    :ARG0 (s63x2 / 游戏)
    :ARG1 (s63x3 / 阶段
        :temporal-of (s63x4 / 解决-01
            :aspect process))
    :temporal (s63x5 / 后
        :op1 (s63x6 / 使用-01
            :ARG0 (s63x7 / 玩家)
            :ARG1 (s63x8 / 指令
                :ARG0-of (s63x9 / 特别-01
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 64
# sentence level graph:
(s64x / 分为-01
    :ARG1 (s64x2 / 阶段
        :temporal-of (s64x4 / 解决-01
            :aspect process))
    :ARG2 (s64x3 / 部分
        :quant 2
        :ARG1-of (s64i2 / identity-91
            :ARG2 (s64a / and
                :op1 (s64x9 / 组织-01
                    :ARG1 (s64x10 / 概念图)
                    :aspect performance)
                :op2 (s64x6 / 对峙-01
                    :ARG0 (s64a2 / and
                        :op1 (s64i3 / implicit-argument)
                        :op2 (s64x5 / 犯人))
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 65
# sentence level graph:
(s65x / 需要-02
    :ARG0 (s65x2 / 玩家)
    :ARG1 (s65x3 / 放置-01
        :ARG1 (s65x6 / 词
            :mod (s65x7 / 关键)
            :mod (s65x8 / 不同))
        :place (s65x9 / 位置
            :mod (s65x10 / 不同)
            :part (s65x11 / 概念图))
        :aspect performance)
    :temporal (s65x4 / 组织-02
        :ARG0 s65x2
        :ARG1 (s65x5 / 概念图)
        :aspect performance)
    :aspect state)

# ::snt 66
# sentence level graph:
(s66x / 需要-02
    :ARG0 (s66x2 / 玩家)
    :ARG2 (s66x3 / 出示-01
        :ARG0 s66x2
        :ARG1 (s66x6 / 证物
            :mod (s66x7 / 不同))
        :purpose (s66x8 / 反驳-01
            :ARG0 s66x2
            :ARG1 (s66x9 / 自辩
                :ARG1-of (s66i2 / implicit-argument))
            :aspect performance)
        :aspect performance)
    :topic (s66x4 / 对峙-01
        :ARG0 (s66a / and
            :op1 s66x2
            :op2 (s66x10 / 玩家))
        :aspect performance)
    :aspect state)

# ::snt 67
# sentence level graph:
(s67x / 扣减-00
    :ARG1 (s67x2 / 生命条
        :possessor s67x4)
    :temporal (s67x3 / 出示-01
        :ARG0 (s67x4 / 玩家)
        :ARG1 (s67x5 / 关键词
            :mod (s67x6 / 错误))
        :aspect performance)
    :aspect performance)

# ::snt 68
# sentence level graph:
(s68h / have-condition-91
    :ARG1 (s68x / 结束-01
        :ARG1 (s68x2 / 游戏)
        :aspect performance)
    :ARG2 (s68x3 / 下跌-02
        :ARG0 (s68x4 / 生命条)
        :ARG1 (s68e / energy-quantity
            :quant 0)
        :aspect performance))

# ::snt 69
# sentence level graph:
(s69x / 附设-01
    :ARG0 (s69x2 / 游戏
        :mod (s69x4 / 此))
    :ARG1 (s69x3 / 游戏
        :quant (s69x6 / 不少)
        :mod (s69x7 / 小)
        :ARG0-of (s69x8 / 包括-01
            :ARG1 (s69a / and
                :op1 (s69x9 / 游戏
                    :topic (s69x13 / 足球))
                :op2 (s69x10 / 游戏
                    :topic (s69x14 / 滑板))
                :op3 (s69x11 / 游戏
                    :topic (s69x15 / 拆除-01
                        :ARG1 (s69x16 / 炸弹
                            :mod (s69x17 / 定时))
                        :aspect process))
                :op4 (s69x12 / 游戏
                    :topic (s69x18 / 解除-01
                        :ARG1 (s69x19 / 锁)
                        :aspect process)))
            :aspect state))
    :mod (s69x5 / 亦)
    :aspect state)

# ::snt 70
# sentence level graph:
(s70i2 / identity-91
    :ARG1 (s70x / 游戏
        :topic (s70x3 / 足球))
    :ARG2 (s70x2 / 控制-01
        :ARG1 (s70i3 / individual-person
            :name (s70n / name
                :op1 "柯南")
            :ARG0-of (s70x4 / 踢-01
                :ARG1 (s70x5 / 足球)
                :goal (s70x6 / 上
                    :op1 (s70x7 / 标靶))
                :aspect performance))
        :purpose (s70x8 / 得分-00
            :ARG0 s70i3
            :aspect performance)
        :temporal (s70x9 / 内
            :op1 (s70x10 / 时间
                :mod (s70x11 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 71
# sentence level graph:
(s71i2 / identity-91
    :ARG1 (s71x / 游戏
        :topic (s71x2 / 滑板))
    :ARG2 (s71x3 / 控制-01
        :ARG1 (s71i3 / individual-person
            :name (s71n / name
                :op1 "柯南")
            :ARG0-of (s71x4 / 避过-01
                :ARG1 (s71x6 / 障碍物)
                :aspect performance)
            :ARG0-of (s71x5 / 到达-01
                :ARG0 s71i3
                :ARG1 (s71x8 / 终点)
                :temporal (s71x7 / 尽快)
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 72
# sentence level graph:
(s72i2 / identity-91
    :ARG1 (s72x6 / 游戏
        :topic (s72x7 / 拆除-01
            :ARG1 (s72x8 / 炸弹
                :mod (s72x9 / 定时))
            :aspect process))
    :ARG2 (s72x / 拆除-01
        :ARG1 (s72x2 / 炸弹)
        :temporal (s72x3 / 内
            :op1 (s72x4 / 时间
                :mod (s72x5 / 一定)))
        :aspect performance)
    :aspect state)

# ::snt 73
# sentence level graph:
(s73i2 / identity-91
    :ARG1 (s73x / 游戏
        :topic (s73x2 / 解除-01
            :ARG1 (s73x3 / 锁)
            :aspect process))
    :ARG2 (s73x4 / 重组-01
        :ARG1 (s73x9 / 轨道)
        :cause-of (s73c / consecutive
            :op1 (s73x5 / 通过-02
                :ARG0 (s73x10 / 球)
                :ARG1 (s73x11 / 轨道)
                :aspect performance)
            :op2 (s73x6 / 到达-01
                :ARG0 s73x10
                :ARG1 (s73x12 / 终点)
                :aspect performance))
        :purpose (s73x7 / 解除-01
            :ARG1 (s73x8 / 锁)
            :aspect performance)
        :aspect performance)
    :aspect state)

# ::snt 74
# sentence level graph:
(s74a / and
    :op1 (s74x / 宣布-01
        :ARG0 (s74c / company
            :name (s74n / name
                :op1 "NAMCO"
                :op2 "BANDAI"
                :op3 "Games"
                :op4 "Inc"
                :op5 "."))
        :ARG1 (s74i2 / identity-91
            :ARG1 (s74x7 / 游戏
                :mod (s74x8 / 此))
            :ARG2 (s74x9 / 游戏
                :topic (s74x10 / 解谜)
                :topic (s74x11 / 冒险)
                :quant 1
                :unit (s74x12 / 个)
                :medium (s74p / product
                    :name (s74n3 / name
                        :op1 "任天堂"
                        :op2 "DS")))
            :aspect state)
        :aspect performance
        :temporal (s74d / date-entity
            :year 2008
            :month 11
            :day 28))
    :op2 (s74x2 / 表示-01
        :ARG0 s74c
        :ARG1 (s74a2 / and
            :op1 (s74x13 / 发布-01
                :ARG1 (s74s / s74i2)
                :temporal (s74d2 / date-entity
                    :year 2009
                    :month 2
                    :day 5)
                :aspect performance)
            :op2 (s74i3 / identity-91
                :ARG1 (s74x14 / 价格
                    :possessor s74s)
                :ARG2 (s74m / monetary-quantity
                    :value 5040
                    :unit (s74x15 / 円)
                    :ARG2-of (s74i4 / include-91
                        :ARG1 (s74x16 / 税)))
                :aspect state))
        :aspect performance)
    :place (s74x3 / 招待会
        :unit (s74x4 / 个)
        :quant 1
        :mod (s74x5 / 新闻
            :mod (s74x6 / 游戏))))

# ::snt 75
# sentence level graph:
(s75i2 / identity-91
    :ARG1 (s75x / 游戏
        :mod (s75x3 / 此))
    :ARG2 (s75x2 / 游戏
        :place-of (s75x4 / 合作-01
            :ARG0 (s75a / and
                :op1 (s75i6 / individual-person
                    :name (s75n3 / name
                        :op1 "江户川"
                        :op2 "柯南"))
                :op2 (s75i5 / individual-person
                    :name (s75n2 / name
                        :op1 "金田一"))
                :ARG1-of (s75i4 / identity-91
                    :ARG2 (s75x6 / 名侦探
                        :part (s75x7 / 界
                            :mod (s75x8 / 漫画
                                :mod (s75x9 / 推理-01
                                    :aspect process)))
                        :mod (s75x10 / 大)
                        :quant 2)
                    :aspect state))
            :aspect performance
            :ord (s75o / ordinal-entity
                :value 1)
            :place (s75x5 / 游戏
                :medium (s75p / product
                    :name (s75n / name
                        :op1 "NDS")))))
    :aspect state)

# ::snt 76
# sentence level graph:
(s76i2 / identity-91
    :ARG1 (s76x / 游戏
        :mod (s76x2 / 此))
    :ARG2 (s76x3 / 游戏
        :mod (s76x4 / 纪念-01
            :ARG1 (s76x5 / 周年
                :age 50
                :duration-of (s76b / before
                    :op1 (s76x6 / 创刊-01
                        :ARG0 (s76a / and
                            :op1 (s76m / magazine
                                :name (s76n / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Sunday"))
                            :op2 (s76m2 / magazine
                                :name (s76n2 / name
                                    :op1 "周刊"
                                    :op2 "少年"
                                    :op3 "Magazine")))
                        :aspect performance)))
            :aspect process))
    :aspect state
    :mod (s76x7 / 亦))

# ::snt 77
# sentence level graph:
(s77x / 不错-01
    :ARG0 (s77x2 / 销量
        :mod (s77x3 / 游戏
            :mod (s77x4 / 此)))
    :aspect state)

# ::snt 78
# sentence level graph:
(s78a / and
    :op1 (s78x / 售出-01
        :ARG1 (s78x2 / 游戏
            :unit (s78x3 / 套)
            :quant 24470)
        :mod (s78x4 / 共)
        :temporal (s78x12 / 星期
            :quant 1
            :unit (s78x13 / 个)
            :duration-of (s78x14 / 后
                :op1 (s78x15 / 发布-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s78i2 / identity-91
        :ARG1 (s78x5 / 游戏
            :mod (s78x6 / 此))
        :ARG2 (s78x7 / 游戏
            :mod-of (s78x8 / 销量
                :ARG1-of (s78h2 / have-degree-91
                    :ARG2 (s78x9 / 高)
                    :ARG3 (s78o / ordinal-entity
                        :value 6))
                :temporal s78x12))
        :aspect state))

# ::snt 79
# sentence level graph:
(s79a / and
    :op1 (s79x / 下降-02
        :ARG0 (s79x2 / 销量
            :mod (s79t / thing
                :refer-number singular
                :refer-person 3rd))
        :ARG1 (s79x3 / 游戏
            :quant 13753
            :unit (s79x4 / 套))
        :temporal (s79x6 / 星期
            :quant 1
            :unit (s79x7 / 个)
            :ARG1-of (s79x8 / 接着-01
                :aspect state))
        :aspect state)
    :op2 (s79x5 / 排行-01
        :ARG0 s79x2
        :ARG1 (s79o / ordinal-entity
            :value 16)
        :aspect state))

# ::snt 80
# sentence level graph:
(s80a / and
    :op1 (s80x / 售出-01
        :ARG1 (s80x2 / 游戏
            :quant 19973
            :unit (s80x3 / 套))
        :mod (s80x4 / 共)
        :temporal (s80x8 / 星期
            :ord (s80o2 / ordinal-entity
                :value 2)
            :temporal (s80d / date-entity
                :year 2009
                :month 2))
        :aspect performance)
    :op2 (s80i2 / identity-91
        :ARG1 (s80x5 / 游戏
            :mod (s80x6 / 此))
        :ARG2 (s80x7 / 游戏
            :mod-of (s80x9 / 销量
                :ARG1-of (s80h / have-degree-91
                    :ARG2 (s80x10 / 高)
                    :ARG3 (s80o / ordinal-entity
                        :value 6))))
        :aspect state))

# ::snt 81
# sentence level graph:
(s81x / 售出-01
    :ARG1 (s81x2 / 游戏
        :quant 73939
        :unit (s81x3 / 套))
    :place (s81c / country
        :name (s81n / name
            :op1 "日本"))
    :mod (s81x4 / 已)
    :temporal (s81x5 / 截至
        :op1 (s81d / date-entity
            :year 2009
            :month 12
            :day 21))
    :aspect performance)

# ::snt 82
# sentence level graph:
(s82x / 售出-01
    :ARG1 (s82x2 / 逾-01
        :ARG1 (s82x3 / 游戏
            :quant 80000
            :unit (s82x4 / 套))
        :aspect state)
    :place (s82c / country
        :name (s82n / name
            :op1 "日本"))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((s1d2 :overlap s1x4)
        (s1x4 :overlap s1i2)
        (s1x4 :before s1x3)
        (document-creation-time :before s1d2)
        (document-creation-time :overlap s2x)
        (s2x :overlap s2x7)
        (document-creation-time :before s3x)
        (s3x :overlap s3x2)
        (s3x :after s4x)
        (s4x :after s4x2)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x4)
        (s4x4 :before s4x6)
        (s4x4 :overlap s5x5)
        (s5x5 :contained s5x)
        (s3x2 :overlap s6x3)
        (s6x3 :contained s6x)
        (s6x :overlap s6x5)
        (s6x5 :overlap s6i2)
        (s6i2 :overlap s6x9)
        (s6i2 :before s6x12)
        (s6x :after s7x)
        (s7x :overlap s7i2)
        (s7i2 :overlap s7x6)
        (document-creation-time :before s8x)
        (s8x :before s8x2)
        (s8x :overlap s8x3)
        (s8x :after s9x)
        (s9x :overlap s9h)
        (s9h :overlap s9x4)
        (s9x4 :overlap s9x7)
        (s9x :overlap s9x8)
        (s9x :after s10x)
        (s10x :before s10x7)
        (s10x :after s11x)
        (s11x :after s11x2)
        (s11x2 :overlap s11i2)
        (s11x2 :after s12x)
        (s12x :overlap s12i3)
        (s12i3 :overlap s12x3)
        (s12x :before s12x5)
        (s12x :after s13x)
        (s12x :overlap s14x5)
        (s14x :overlap s14x5)
        (s14x :overlap s14x6)
        (s14x :after s15x)
        (s15x :after s16x)
        (s16x :after s16x4)
        (s16x :before s16x9)
        (s16x :after s17x)
        (s17x6 :contained s17x)
        (s17x6 :overlap s17x9)
        (s17x :after s18x)
        (s18x :overlap s18e)
        (s18x :before s18x6)
        (s18x :after s19x)
        (s19x :overlap s19e)
        (s19e :overlap s19i3)
        (s19i3 :before s19x6)
        (s19i3 :overlap s19i4)
        (s19i4 :before s19x11)
        (s19x :after s20x)
        (s20x :before s20x5)
        (s20x :overlap s20i3)
        (s20i3 :overlap s20x8)
        (s20x :after s20x2)
        (s20x2 :before s20x13)
        (s14x5 :overlap s21x12)
        (s21x :overlap s21x4)
        (s21x4 :overlap s21x5)
        (s21x5 :before s21x10)
        (s21x :before s21x12)
        (s21x :overlap s21x2)
        (s21x2 :before s21x17)
        (s21x17 :overlap s21x20)
        (s21x2 :overlap s21x22)
        (s21x2 :after s22x)
        (s22x :overlap s22i5)
        (s22x :overlap s22x5)
        (s22x :after s22x2)
        (document-creation-time :before s23x)
        (s23x :overlap s23x3)
        (s23x3 :overlap s23x5)
        (s23x :overlap s23x6)
        (s23x :after s24x)
        (s24x :overlap s24x5)
        (s24x :overlap s24x8)
        (s24x :after s25x)
        (s25x :overlap s25i4)
        (s25x :overlap s25i2)
        (s25i2 :before s25x6)
        (s25i2 :before s25x9)
        (s25x :after s26x)
        (s26x :overlap s26x2)
        (s22x :after s27x)
        (s27x :before s27x4)
        (s27x :after s28x)
        (s28x :before s28x6)
        (s28x6 :after s29x)
        (s29x :after s29x2)
        (s29x2 :before s29x9)
        (s29x :after s30x)
        (s30x :after s31x)
        (s31x :after s32x)
        (s32x :after s32x2)
        (s32x2 :after s33x)
        (document-creation-time :overlap s34e)
        (document-creation-time :before s35x)
        (s35x :overlap s35i3)
        (s35x :overlap s35x5)
        (s35x :after s36x)
        (s36x :after s36x2)
        (s36x :after s37x)
        (s37x :before s37x3)
        (s37x :after s38x)
        (s38x :overlap s39x)
        (s39x :overlap s39x3)
        (s39x :overlap s39x5)
        (s39x5 :overlap s39i3)
        (s39x5 :overlap s39i2)
        (s39x5 :overlap s39x8)
        (s39x5 :after s40x)
        (document-creation-time :before s41x)
        (s41x :overlap s41i3)
        (s41x :after s42x)
        (s42x :after s42x2)
        (s42x :after s43x)
        (s43x :before s43x2)
        (s43x :after s44x)
        (s44x :overlap s45x)
        (s45x :overlap s45x2)
        (s45x :overlap s45x5)
        (s45x5 :overlap s45i2)
        (s45x5 :overlap s45i4)
        (s45i4 :overlap s45x10)
        (s45x5 :after s46x)
        (s46x :after s47x)
        (s47x :overlap s47x2)
        (document-creation-time :before s48x)
        (s48x :before s48x7)
        (s48x7 :after s48x5)
        (s48x5 :overlap s48x16)
        (s48x5 :overlap s48x15)
        (s48x5 :after s48x4)
        (s48x4 :after s48x19)
        (document-creation-time :before s49x5)
        (s49x5 :after s49x)
        (s49x :overlap s49x7)
        (s49x :overlap s49x10)
        (document-creation-time :overlap s50x)
        (s50x :overlap s50x2)
        (s50x2 :overlap s51x)
        (document-creation-time :overlap s52x)
        (s52x :overlap s52x3)
        (s52x :overlap s52x4)
        (s52x :overlap s52x20)
        (document-creation-time :overlap s53x)
        (s53x :overlap s53x5)
        (s53x :overlap s53x6)
        (document-creation-time :overlap s54x)
        (s54x :overlap s54x5)
        (document-creation-time :overlap s55x)
        (s55x :overlap s55x4)
        (s55x4 :overlap s55x7)
        (s55x4 :overlap s55x9)
        (document-creation-time :overlap s56x)
        (s56x :overlap s56x4)
        (s56x4 :before s56x10)
        (s57i2 :overlap s57x5)
        (s57x5 :overlap s57x7)
        (s57i2 :overlap s57x4)
        (s57x4 :overlap s57x10)
        (document-creation-time :overlap s57i2)
        (document-creation-time :overlap s58x)
        (s58x :overlap s58x5)
        (s58x :overlap s58x8)
        (s58x18 :before s58x22)
        (document-creation-time :overlap s59x)
        (s59x :overlap s59x14)
        (document-creation-time :overlap s60x3)
        (s60x3 :overlap s60x6)
        (s60x6 :overlap s60x9)
        (s60x3 :before s60x10)
        (document-creation-time :overlap s61x3)
        (s61x8 :overlap s61x4)
        (document-creation-time :overlap s62x3)
        (s62x3 :overlap s62x4)
        (document-creation-time :overlap s63x)
        (s63x :before s63x6)
        (s63x6 :overlap s63x9)
        (document-creation-time :overlap s64x)
        (s64x :overlap s64x9)
        (s64x :overlap s64x6)
        (document-creation-time :overlap s65x)
        (s65x :overlap s65x3)
        (s65x :overlap s65x4)
        (document-creation-time :overlap s66x)
        (s66x :overlap s66x3)
        (s66x3 :overlap s66x8)
        (s66x :overlap s66x4)
        (document-creation-time :overlap s67x)
        (s67x :before s67x3)
        (document-creation-time :overlap s68x3)
        (s68x :before s68x3)
        (document-creation-time :overlap s69x)
        (s69x :overlap s69x8)
        (document-creation-time :overlap s70i2)
        (s70i2 :overlap s70x4)
        (s70x4 :after s70x8)
        (document-creation-time :overlap s71i2)
        (s71i2 :overlap s71x3)
        (s71x3 :overlap s71x4)
        (s71x4 :overlap s71x5)
        (document-creation-time :overlap s72i2)
        (s72i2 :overlap s72x)
        (document-creation-time :overlap s73i2)
        (s73i2 :overlap s73x4)
        (s73x4 :overlap s73x5)
        (s73x4 :overlap s73x6)
        (s73x4 :after s73x7)
        (s74d :overlap s74x)
        (s74x2 :overlap s74x)
        (s74d2 :overlap s74x13)
        (s74x13 :overlap s74i3)
        (document-creation-time :before s74d)
        (document-creation-time :before s74d2)
        (document-creation-time :overlap s75i2)
        (s75i2 :overlap s75x4)
        (document-creation-time :overlap s76i2)
        (s76i2 :overlap s76x4)
        (s76x4 :before s76x6)
        (document-creation-time :overlap s77x)
        (s74x13 :after s78x)
        (s78x :before s78x15)
        (s78x :overlap s78i2)
        (s79x :before s78x15)
        (s79x :overlap s79x8)
        (s79x :overlap s79x5)
        (s80x8 :overlap s80x)
        (s80x :overlap s80i2)
        (s81x :overlap s81x5))
    :modal ((root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3x8)
        (s3x8 :full-affirmative s3x)
        (s3x :unspecified s3x2)
        (author :full-affirmative s3x8)
        (root :modal author)
        (author :full-affirmative s4p)
        (author :full-affirmative s4p)
        (s4p :full-affirmative s4x3)
        (s4x3 :unspecified s4x4)
        (s4p :full-affirmative s4x2)
        (s4x2 :unspecified s4x3)
        (author :full-affirmative s4p)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x9)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7i2)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x7)
        (author :full-affirmative s9x4)
        (author :full-affirmative s9h)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x8)
        (root :modal author)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x14)
        (author :full-affirmative s11i4)
        (author :full-affirmative s11i2)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12i6)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x)
        (root :modal author)
        (author :full-affirmative s13i4)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (root :modal author)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x9)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x9)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18e)
        (root :modal author)
        (author :full-affirmative s19x6)
        (author :full-affirmative s19i3)
        (author :full-affirmative s19x11)
        (author :full-affirmative s19i4)
        (author :full-affirmative s19x)
        (author :full-affirmative s19e)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x8)
        (author :full-affirmative s20i3)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x13)
        (author :full-affirmative s20x2)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21i3)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x14)
        (author :full-affirmative s21i4)
        (author :full-affirmative s21x12)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x20)
        (author :full-affirmative s21i7)
        (author :full-affirmative s21x17)
        (author :full-affirmative s21x22)
        (author :full-affirmative s21i8)
        (author :full-affirmative s21i6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22i5)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24i5)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24i7)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25i4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x6)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25i8)
        (author :full-affirmative s25i2)
        (root :modal author)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (root :modal author)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x2)
        (root :modal author)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31i3)
        (author :full-affirmative s31x)
        (root :modal author)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34i2)
        (author :full-affirmative s34e)
        (root :modal author)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35i3)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x2)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x)
        (root :modal author)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39x)
        (author :full-affirmative s39i3)
        (author :full-affirmative s39x5)
        (author :full-affirmative s39x8)
        (author :full-affirmative s39i6)
        (author :full-affirmative s39i2)
        (root :modal author)
        (author :full-affirmative s40x)
        (root :modal author)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x)
        (author :full-affirmative s42x2)
        (root :modal author)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (root :modal author)
        (author :full-affirmative s44x)
        (root :modal author)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x)
        (author :full-affirmative s45i2)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45i6)
        (author :full-affirmative s45i4)
        (root :modal author)
        (author :full-affirmative s46x)
        (root :modal author)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x16)
        (author :full-affirmative s48x15)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x19)
        (author :full-affirmative s48i2)
        (author :full-affirmative s48x)
        (root :modal author)
        (author :full-affirmative s49x5)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x10)
        (author :full-affirmative s49i7)
        (author :full-affirmative s49x)
        (root :modal author)
        (author :full-affirmative s50x)
        (author :full-affirmative s50i2)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x)
        (root :modal author)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x3)
        (s52x2 :full-affirmative s52x)
        (s52x :unspecified s52x4)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x2)
        (root :modal author)
        (author :full-affirmative s53x2)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x5)
        (s53x2 :full-affirmative s53x)
        (s53x :unspecified s53x6)
        (author :neutral-affirmative s53x2)
        (root :modal author)
        (author :full-affirmative s54x2)
        (s54x2 :full-affirmative s54x)
        (s54x :unspecified s54x5)
        (author :neutral-affirmative s54x2)
        (root :modal author)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x2)
        (s55x2 :full-affirmative s55x)
        (s55x :unspecified s55x4)
        (author :neutral-affirmative s55x2)
        (root :modal author)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56x2)
        (s56x2 :full-affirmative s56x)
        (s56x :unspecified s56x4)
        (author :neutral-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57a2)
        (s57a2 :full-affirmative s57x5)
        (s57x5 :unspecified s57x6)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (author :full-affirmative s57a2)
        (root :modal author)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58x2)
        (author :neutral-affirmative s58x2)
        (s58x2 :full-affirmative s58x)
        (s58x :unspecified s58x8)
        (author :neutral-affirmative s58x2)
        (root :modal author)
        (author :full-affirmative s59i2)
        (author :full-affirmative s59x12)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x14)
        (root :modal author)
        (author :full-affirmative s60x9)
        (author :full-affirmative s60x10)
        (author :full-affirmative s60x6)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60i2)
        (root :modal author)
        (s61x9 :full-affirmative s61x3)
        (s61x3 :unspecified s61x8)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (author :full-affirmative s61x9)
        (root :modal author)
        (author :full-affirmative s62x3)
        (author :full-affirmative s62x4)
        (author :full-affirmative s62i2)
        (root :modal author)
        (author :full-affirmative s63x4)
        (author :full-affirmative s63x9)
        (author :full-affirmative s63x6)
        (author :full-affirmative s63x)
        (root :modal author)
        (author :full-affirmative s64x4)
        (author :full-affirmative s64x9)
        (author :full-affirmative s64x6)
        (author :full-affirmative s64i2)
        (author :full-affirmative s64x)
        (root :modal author)
        (s65x2 :full-affirmative s65x)
        (s65x :unspecified s65x3)
        (author :full-affirmative s65x2)
        (author :full-affirmative s65x2)
        (root :modal author)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x8)
        (s66x2 :full-affirmative s66x)
        (s66x :unspecified s66x3)
        (author :full-affirmative s66x2)
        (author :full-affirmative s66x2)
        (root :modal author)
        (author :full-affirmative s67x3)
        (author :full-affirmative s67x)
        (root :modal author)
        (s68x4 :full-affirmative s68h)
        (s68h :unspecified s68x)
        (author :full-affirmative s68x4)
        (root :modal author)
        (author :full-affirmative s69x15)
        (author :full-affirmative s69x18)
        (author :full-affirmative s69x8)
        (author :full-affirmative s69x)
        (root :modal author)
        (s70i3 :full-affirmative s70x2)
        (s70x2 :unspecified s70x4)
        (s70i3 :full-affirmative s70x4)
        (s70x4 :unspecified s70x8)
        (author :full-affirmative s70i3)
        (author :full-affirmative s70i3)
        (root :modal author)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x4)
        (s71i3 :full-affirmative s71x3)
        (s71x3 :unspecified s71x5)
        (author :full-affirmative s71i3)
        (author :full-affirmative s71i3)
        (root :modal author)
        (author :full-affirmative s72x7)
        (author :full-affirmative s72x)
        (author :full-affirmative s72i2)
        (root :modal author)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (s73x10 :full-affirmative s73x4)
        (s73x4 :unspecified s73x7)
        (author :full-affirmative s73x10)
        (author :full-affirmative s73x10)
        (root :modal author)
        (author :full-affirmative s74i2)
        (author :full-affirmative s74x)
        (author :full-affirmative s74x13)
        (author :full-affirmative s74i3)
        (author :full-affirmative s74x2)
        (root :modal author)
        (author :full-affirmative s75x9)
        (author :full-affirmative s75i6)
        (author :full-affirmative s75x4)
        (author :full-affirmative s75i2)
        (root :modal author)
        (author :full-affirmative s76x6)
        (author :full-affirmative s76x4)
        (author :full-affirmative s76i2)
        (root :modal author)
        (author :full-affirmative s77x)
        (root :modal author)
        (author :full-affirmative s78x15)
        (author :full-affirmative s78x)
        (author :full-affirmative s78i2)
        (root :modal author)
        (author :full-affirmative s79x8)
        (author :full-affirmative s79x)
        (author :full-affirmative s79x5)
        (root :modal author)
        (author :full-affirmative s80x)
        (author :full-affirmative s80i2)
        (root :modal author)
        (author :full-affirmative s81x)
        (root :modal author)
        (author :full-affirmative s82x2)
        (author :full-affirmative s82x))
    :coref ((s1g :same-entity s2x5)
        (s2i2 :same-entity s3i6)
        (s3x8 :same-entity s4p)
        (s2i3 :same-entity s4i2)
        (s4i2 :same-entity s5i5)
        (s4x4 :same-event s5x5)
        (s5i5 :same-entity s6i3)
        (s4p :same-entity s6p)
        (s3x2 :same-event s6x3)
        (s3i6 :same-entity s7i3)
        (s6i5 :same-entity s7i7)
        (s6i3 :same-entity s8i2)
        (s3i2 :same-entity s8i3)
        (s5i2 :same-entity s8i4)
        (s8x :same-event s8x3)
        (s8i2 :same-entity s9i2)
        (s8i3 :same-entity s9i4)
        (s4i3 :same-entity s9i3)
        (s9a :same-entity s10p)
        (s7i3 :same-entity s10i2)
        (s7i7 :same-entity s11i3)
        (s9i2 :same-entity s12i2)
        (s8i4 :same-entity s12i7)
        (s12i5 :same-entity s13i3)
        (s9i6 :same-entity s14i2)
        (s10i2 :same-entity s14i4)
        (s12i2 :same-entity s14i3)
        (s14i4 :same-entity s16i2)
        (s16x2 :same-entity s17x8)
        (s16i2 :same-entity s18i2)
        (s18i2 :same-entity s19i2)
        (s14x :same-event s19x6)
        (s19i2 :same-entity s20i2)
        (s19x10 :same-entity s20x4)
        (s19x9 :same-entity s20x12)
        (s14i3 :same-entity s21i2)
        (s11i3 :same-entity s21i5)
        (s14x5 :same-event s21x12)
        (s21x3 :same-entity s22x4)
        (s21i2 :same-entity s22i2)
        (s20i2 :same-entity s23i2)
        (s14i2 :same-entity s23i3)
        (s18x7 :same-event s23x7)
        (s23i2 :same-entity s25i3)
        (s24i4 :same-entity s25i6)
        (s25i7 :same-entity s26i2)
        (s25i6 :same-entity s26i3)
        (s24i6 :same-entity s26i4)
        (s22i2 :same-entity s27i3)
        (s13i2 :same-entity s27i2)
        (s22x :same-event s27x4)
        (s27i3 :same-entity s28i2)
        (s27x2 :same-entity s28x3)
        (s28i2 :same-entity s29i2)
        (s27i2 :same-entity s29i3)
        (s27i4 :same-entity s29i5)
        (s30p :subset-of s29x6)
        (s30p :subset-of s29i2)
        (s26i3 :same-entity s30i2)
        (s29i2 :same-entity s31i2)
        (s29i3 :same-entity s31i4)
        (s31i4 :same-entity s32i3)
        (s31i2 :same-entity s32i4)
        (s13i3 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s12i7 :same-entity s33i5)
        (s2x5 :same-entity s34x2)
        (s25i3 :same-entity s34i3)
        (s32i4 :same-entity s34i4)
        (s34x6 :same-entity s35x2)
        (s34i3 :same-entity s35i2)
        (s9i6 :same-entity s35i6)
        (s36p :subset-of s35i2)
        (s35i5 :same-entity s36i2)
        (s35x :same-event s36t)
        (s34i4 :same-entity s36i3)
        (s23x7 :same-entity s37x4)
        (s36p :same-entity s38p)
        (s39x2 :subset-of s36i3)
        (s39x2 :subset-of s35i2)
        (s32i3 :same-entity s39i5)
        (s35i2 :same-entity s40i2)
        (s26i2 :same-entity s40i3)
        (s36i3 :same-entity s41i2)
        (s34x7 :same-entity s41x2)
        (s36i2 :same-entity s41i4)
        (s41p :subset-of s41i2)
        (s41p :same-entity s42p)
        (s40i2 :same-entity s42i3)
        (s41x :same-event s42t)
        (s37i2 :same-entity s43i2)
        (s37x4 :same-event s43x3)
        (s42p :same-entity s44p)
        (s33i4 :same-entity s44i2)
        (s45x4 :subset-of s42i3)
        (s45x4 :subset-of s41i2)
        (s39i4 :same-entity s45i3)
        (s39i5 :same-entity s45i5)
        (s42i2 :same-entity s45i7)
        (s45i5 :same-entity s46i3)
        (s32i3 :same-entity s46i2)
        (s41i2 :same-entity s47i2)
        (s46i2 :same-entity s47i3)
        (s45x4 :same-entity s48x2)
        (s43x3 :same-event s48x8)
        (s45i7 :same-entity s48i3)
        (s36i2 :same-entity s48i4)
        (s46i3 :same-entity s48i7)
        (s47i3 :same-entity s49i3)
        (s48i3 :same-entity s49i4)
        (s48i7 :same-entity s49i6)
        (s48i4 :same-entity s49i5)
        (s48x8 :same-event s49x11)
        (s34x2 :same-entity s50x3)
        (s52x8 :same-entity s53x2)
        (s52x10 :same-entity s54x2)
        (s52x11 :same-entity s55x2)
        (s52x12 :same-entity s56x2)
        (s52x13 :same-entity s57x)
        (s50x3 :same-entity s58x6)
        (s58x6 :same-entity s59x15)
        (s58x2 :same-entity s59t)
        (s59x5 :same-entity s60x)
        (s59x7 :same-entity s61x)
        (s59x9 :same-entity s62x)
        (s57x :same-entity s63x8)
        (s63x3 :same-entity s64x2)
        (s64x9 :same-event s65x4)
        (s64x6 :same-event s66x4)
        (s59x15 :same-entity s69x2)
        (s69x9 :same-entity s70x)
        (s42i3 :same-entity s70i3)
        (s69x10 :same-entity s71x)
        (s70i3 :same-entity s71i3)
        (s69x11 :same-entity s72x6)
        (s69x12 :same-entity s73x)
        (s69x2 :same-entity s74x7)
        (s74x7 :same-entity s75x)
        (s71i3 :same-entity s75i4)
        (s47i2 :same-entity s75i5)
        (s75x :same-entity s76x)
        (s76x :same-entity s77x3)
        (s74x13 :same-event s78x15)
        (s76x :same-entity s78x5)
        (s78x5 :same-entity s79t)
        (s78x5 :same-entity s80x5)
        (s1c3 :same-entity s81c)
        (s81c :same-entity s82c)))

### Differences between run 1 and the gold

Sentence 1 (《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年)
  the gold has, you do not: name :op3 "游戏"; 发布-01 :ARG1 游戏
  you have, the gold does not: and; and :op1 identity-91; and :op2 发布-01; 发布-01 :ARG1 game
Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: name :op1 "金田一"; 章节 :part 游戏; 作为-02 :manner 交替-01; 交替-01; 交替-01 :ARG0 and; 交替-01 :aspect performance
  you have, the gold does not: name :op1 "金田一一"; 游戏 :part 章节; 作为-02 :manner 交替; 交替
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: include-91 :aspect state; 旅游-01 :aspect process; 调查-01 :ARG1 神隐; 神隐; identity-91 :ARG1 神隐; 调查-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: 旅游-01 :aspect activity; 调查-01 :ARG1 神隐-00; 神隐-00; identity-91 :ARG1 神隐-00; identity-91 :aspect state; 神隐-00 :aspect state; 调查-01 :aspect activity; 来到-01 :aspect performance
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: 协助-02 :ARG1 individual-person; name :op1 "金田一"; 寻找-01 :aspect process
  you have, the gold does not: 协助-02 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 寻找-01 :ARG0 person; name :op1 "金田一一"; identity-91 :aspect state; 寻找-01 :aspect activity; 决定-01 :mod 并; 并; consecutive :aspect performance
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :aspect state; include-91 :ARG2 惨剧; include-91 :ARG3 事件; include-91 :ARG4 等; include-91 :aspect state; 发现-01 :temporal 调查-01; 调查-01 :aspect performance
  you have, the gold does not: and; and :op1 发现-01; 发现-01 :temporal 时; 时; 时 :op1 调查-01; 调查-01 :aspect activity; and :op2 包括-01; 包括-01; 包括-01 :ARG0 事件; 包括-01 :ARG1 and; and; and :op1 island; island; island :name name ... (7 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 身份 :possessor identity-91
  you have, the gold does not: 身份 :possessor individual-person
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 邀请-01 :ARG2 来-01; 来-01; 来-01 :ARG0 individual-person; 来-01 :ARG1 island; 来-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: 来到-01 :mod 则; 则; 来到-01 :aspect performance
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: name :op1 "金田一"; 发现-01 :ARG1 have-location-91; have-location-91; have-location-91 :ARG1 and; have-location-91 :ARG2 岛屿; 看似-01 :ARG0 岛屿; 看似-01; 看似-01 :ARG1 island; 即-02 :ARG0 island; 即-02; 即-02 :ARG2 island; 即-02 :aspect state; 看似-01 :aspect state; have-location-91 :aspect state ... (1 more)
  you have, the gold does not: name :op1 "金田一一"; 发现-01 :ARG1 have-place-91; have-place-91; have-place-91 :ARG1 and; have-place-91 :ARG2 岛屿; 岛屿 :mod 看似; 看似; 看似 :ARG1 island; identity-91 :ARG1 岛屿; identity-91; identity-91 :ARG2 island; identity-91 :aspect state; have-place-91 :aspect state; 发现-01 :aspect performance
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 通信-00; 通信-00 :ARG0 person; 通信-00 :ARG2 individual-person; 通信-00 :instrument 徽章; 通信-01 :aspect process; 通信-00 :aspect performance
  you have, the gold does not: 使用-01; 使用-01 :ARG0 person; 使用-01 :ARG1 徽章; 使用-01 :purpose 通信-01; 通信-01; 通信-01 :ARG0 and; and; and :op1 person; and :op2 individual-person; 通信-01 :aspect activity; 使用-01 :aspect performance
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: 人 :place 岛上; 岛上; 人 :mod 那; 那; 人 :unit 个; 个; 掌权-01 :place 岛上; 岛上; 声称-01 :aspect state
  you have, the gold does not: 人 :place 上; 上; 上 :op1 岛; 岛; 人 :mod 那个; 那个; 掌权-01 :place 上; 上; 上 :op1 岛; identity-91 :quote 声称-01; 声称-01 :aspect performance
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: 声称-01 :ARG0 individual-person; 声称-01 :ARG1 individual-person; individual-person; 声称-01 :aspect state; 发现-01 :manner 调查-01; 调查-01 :ARG0 individual-person; 调查-01 :aspect performance
  you have, the gold does not: 声称-01 :ARG0 真凶; 声称-01 :ARG1 identity-91; identity-91 :ARG1 真凶; identity-91; identity-91 :quote 声称-01; 声称-01 :aspect performance; identity-91 :ARG2 individual-person; identity-91 :aspect state; 发现-01 :temporal 终于; 终于; 发现-01 :temporal 后; 后; 后 :op1 调查-01; 调查-01 :aspect activity
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 袭击-01 :manner 接连-01; 接连-01; 袭击-01 :temporal 破解-01; 破解-01; 破解-01 :ARG0 individual-person; 破解-01 :ARG1 案件; 破解-01 :aspect activity; 袭击-01 :aspect performance
  you have, the gold does not: 袭击-01 :manner 接连; 接连; 袭击-01 :temporal 同时; 同时; 同时 :op1 解破-00; 解破-00; 解破-00 :ARG0 individual-person; 解破-00 :ARG1 案件; 解破-00 :aspect process; 袭击-01 :aspect process
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 炸毁-01 :quant 均
  you have, the gold does not: 炸毁-01 :mod 均
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 废弃-01 :ARG1 矿坑
  you have, the gold does not: 废弃-01 :ARG0 矿坑
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 团 :part 侦探; 侦探 :mod 少年; 神隐-00 :temporal 调查-01; 废弃-01 :ARG1 矿坑; 废弃-01 :aspect performance
  you have, the gold does not: 团 :mod 侦探; 团 :mod 少年; 神隐-00 :temporal 时; 时; 时 :op1 调查-01; 废弃-01 :ARG0 矿坑; 废弃-01 :aspect state
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: 发现-01 :mod 接连
  you have, the gold does not: identity-91 :aspect state; 发现-01 :manner 接连
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: 找出-01 :ARG1 者; 者 :ARG1 individual-person
  you have, the gold does not: 找出-01 :ARG1 identity-91; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; identity-91 :aspect state
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: 失忆-00 :reason 目睹-01; 目睹-01; 目睹-01 :ARG0 女孩; 目睹-01 :ARG1 事件; 目睹-01 :aspect state; identity-91 :ARG1 事件; identity-91 :ARG2 杀-01; 声称-01 :ARG0 岛民; 岛民; 死-01 :place 事件; 事件; 事件 :mod 该; 该; identity-91 :ARG1 事件 ... (14 more)
  you have, the gold does not: 目击-01 :ARG0 女孩; 目击-01; 目击-01 :ARG1 事件; 目击-01 :aspect performance; 杀-01 :ARG1 事件; 声称-01 :ARG0 民; 民; 民 :place 岛; 岛; 死-01 :quote 声称-01; 者 :possessor 事件; identity-91 :ARG1 individual-person; 者 :mod 另一个; 另一个 ... (2 more)
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: 找出-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 真凶; 证词 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 女孩
  you have, the gold does not: 找出-01 :ARG1 identity-91; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; 证词 :possessor 女孩
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: have-rel-role-91 :aspect state; have-rel-role-91 :aspect state; 杀-01 :place 宴会
  you have, the gold does not: 杀-01 :place 上; 上; 上 :op1 宴会
Sentence 26 (浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。)
  the gold has, you do not: 掳走-01 :temporal 逃走-01; 逃走-01 :aspect activity
  you have, the gold does not: 掳走-01 :temporal 时; 时; 时 :op1 逃走-01; 逃走-01 :aspect performance
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  you have, the gold does not: 带到-01 :mod 便; 便
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: but-91 :ARG2 包围-01
  you have, the gold does not: but-91 :ARG1 包围-01
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: 声称-01 :aspect state
  you have, the gold does not: 死-01 :quote 声称-01; identity-91 :quote 声称-01; identity-91 :aspect state; 声称-01 :aspect performance
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: 困-01 :aspect state
  you have, the gold does not: 困-01 :aspect performance
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: 表明-01 :aspect state
  you have, the gold does not: identity-91 :mod 其实; 其实; 表明-01 :aspect performance
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: 结局 :topic individual-person; 结局 :topic individual-person; identity-91 :mod 分别-01; 分别-01
  you have, the gold does not: 结局 :mod individual-person; 结局 :mod individual-person; identity-91 :mod 分别; 分别
Sentence 35 (在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。)
  the gold has, you do not: 所谓-01 :ARG1 island; 所谓-01; 所谓-01 :aspect state; 结局 :topic individual-person
  you have, the gold does not: island :mod 所谓; 所谓; 结局 :mod individual-person; individual-person; individual-person :name name; name; name :op1 "柯南"
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: but-91 :ARG1 杀掉-01; 杀掉-01; 杀掉-01 :ARG1 individual-person; 杀掉-01 :instrument 炸弹; 杀掉-01 :temporal 说出-01; 说出-01 :aspect process; 杀掉-01 :aspect performance
  you have, the gold does not: but-91 :ARG1 杀-01; 杀-01; 杀-01 :ARG1 individual-person; 杀-01 :instrument 炸弹; 杀-01 :mod 却; 却; 杀-01 :temporal 时; 时; 时 :op1 说出-01; 说出-01 :aspect performance; 杀-01 :aspect performance
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: 合作-01 :aspect state
  you have, the gold does not: 合作-01 :aspect performance
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  the gold has, you do not: have-location-91 :ARG2 岛屿; have-location-91; have-location-91 :ARG1 person; 结局 :topic individual-person
  you have, the gold does not: 所在-01 :ARG1 岛屿; 所在-01; 所在-01 :ARG0 person; 所在-01 :aspect state; 结局 :mod individual-person; individual-person; individual-person :name name; name; name :op1 "金田一"
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: but-91 :ARG1 杀掉-01; 杀掉-01; 杀掉-01 :ARG1 individual-person; 杀掉-01 :temporal 说出-01; 说出-01 :aspect process; 杀掉-01 :aspect performance
  you have, the gold does not: but-91 :ARG1 杀-01; 杀-01; 杀-01 :ARG1 individual-person; 杀-01 :mod 却; 却; 杀-01 :temporal 时; 时; 时 :op1 说出-01; 说出-01 :aspect performance; 杀-01 :aspect performance
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: 合作-01 :aspect state
  you have, the gold does not: 合作-01 :aspect performance
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  you have, the gold does not: 带走-01 :mod 却; 却
Sentence 47 (金田一 最终 成功 击败 日冲 龙平 。)
  the gold has, you do not: 成功-01 :ARG0 击败-01; 成功-01; 成功-01 :aspect state
  you have, the gold does not: 击败-01 :mod 成功; 成功
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: identity-91 :ARG2 consecutive; consecutive; consecutive :op1 找到-01; 找到-01 :place island; consecutive :op2 杀掉-01; 杀掉-01; 杀掉-01 :ARG0 island; 杀掉-01 :ARG1 and; implicit-predicate :ARG0 居民; implicit-predicate; implicit-predicate :ARG1 island; 杀掉-01 :quant 全部; 杀掉-01 :aspect performance; consecutive :op3 抢-04 ... (8 more)
  you have, the gold does not: identity-91 :ARG2 and; and :op1 找到-01; 找到-01 :ARG0 island; and :op2 杀-01; 杀-01; 杀-01 :ARG0 island; 杀-01 :ARG1 and; and; 杀-01 :mod 全部; 杀-01 :aspect performance; and :op3 抢-04; 抢-04 :ARG2 金矿; and :op4 改为-01; 改为-01 ... (8 more)
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: 报复-01 :ARG0 人
  you have, the gold does not: 报复-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: 主线 :part 故事; 故事 :part 游戏; 发展-05 :aspect performance; 进行-04 :aspect performance
  you have, the gold does not: 主线 :mod 故事; 主线 :possessor 游戏; 发展-05 :aspect process; 进行-04 :aspect process
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  the gold has, you do not: 侦查-01 :aspect process; 进行-04 :aspect performance
  you have, the gold does not: 侦查-01 :aspect activity; identity-91 :aspect state; 进行-04 :mod 都; 都; 进行-04 :aspect process
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and :op1 选择-01; 选择-01 :manner 需要-02; 对话-01 :aspect process; 移动-01 :aspect process; 调查-01 :aspect process; 检查-01 :aspect process; 指令; and :topic 侦查-01; 侦查-01 :aspect performance
  you have, the gold does not: and :op1 需要-02; 触-01 :purpose 选择-01; 需要-02 :topic 侦查-01; 侦查-01 :aspect activity; 对话-01 :aspect activity; 移动-01 :aspect activity; 调查-01 :aspect activity; 检查-01 :aspect activity
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 对话-01 :aspect process; 角色 :mod 不同; 不同; 角色 :refer-number plural; 获取-01 :ARG1 and; and; and :op1 信息; and :op2 意见; and :mod 一定
  you have, the gold does not: 对话-01 :aspect activity; 不同-01 :ARG0 角色; 不同-01; 不同-01 :aspect state; 获取-01 :ARG1 or; or; or :op1 信息; 信息 :mod 一定; or :op2 意见; 获取-01 :mod 并; 并
Sentence 54 (「 移动 」 指令 能 让玩家 移动 至 不同 地点 。)
  the gold has, you do not: 移动-01 :aspect process; 移动-01 :goal 地点; 地点 :mod 不同; 不同
  you have, the gold does not: 移动-01 :aspect activity; 移动-01 :direction 地点; 不同-01 :ARG0 地点; 不同-01; 不同-01 :aspect state
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 调查-01 :aspect process; 事物 :place 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 玩家; 所在-01 :aspect state
  you have, the gold does not: 调查-01 :aspect activity; 所在地 :part 事物; 所在地; 所在地 :possessor 玩家
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  the gold has, you do not: 检查-01 :aspect process
  you have, the gold does not: 检查-01 :aspect activity; 检查-01 :ARG0 玩家
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91 :ARG2 and; and :op1 指令; 启动-01 :ARG0 指令; and; and :op2 使用-01; 徽章 :purpose 通信-00; 通信-00; 通信-00 :aspect process
  you have, the gold does not: identity-91 :ARG2 or; or; or :op1 指令; 指令 :purpose 启动-01; or :op2 使用-01; 徽章 :mod 通信-01; 通信-01
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02 :ARG1 and; and :op1 结合-02; 结合-02 :ARG2 词; 结合-02 :modal-predicate 让-02; and :op2 检查-01
  you have, the gold does not: and :op1 使用-01; and :op2 让-02; 让-02 :ARG1 玩家; 让-02 :ARG2 结合-02; 结合-02 :purpose 得出-01; 得出-01; 得出-01 :ARG0 玩家; 得出-01 :ARG1 词; 得出-01 :aspect performance; subtract-91 :ARG1 让-02; subtract-91; subtract-91 :ARG2 让-02; 让-02; 让-02 :ARG1 玩家 ... (4 more)
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: 调查 :mod 3d; 3d; 调查 :instrument 笔记; 调查 :manner 形式; 形式; 形式 :unit 种; 形式 :quant 3; thing :refer-number singular; thing :refer-person 3rd
  you have, the gold does not: 调查 :quant 3; 调查 :unit 种; 调查 :mod 3D; 3D; 调查 :mod 笔记; subtract-91 :aspect state
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: 调查-01 :ARG1 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 and; 不同-01 :ARG0 人; 不同-01 :ARG0 物; 所在-01 :temporal 发生-01; 发生-01 :ARG0 凶案; 所在-01 :aspect state; 调查-01 :aspect endeavor
  you have, the gold does not: 调查-01 :ARG0 implicit-argument; implicit-argument; 调查-01 :ARG1 所在地; 所在地; 所在地 :possessor and; 不同-01 :ARG0 and; 所在地 :temporal 时; 时; 时 :op1 发生-01; 发生-01 :ARG1 凶案; 利用-01 :ARG1 俯视图; 利用-01; 利用-01 :aspect performance; 调查-01 :aspect activity
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: 调查 :mod 3d; 3d; 让-02 :ARG1 检查-01; have-reason-91 :ARG2 显示-01; 显示-01; 显示-01 :ARG1 证物; 证物; 显示-01 :manner 形式; 显示-01 :aspect performance
  you have, the gold does not: 调查 :mod 3D; 3D; 让-02 :ARG1 玩家; 让-02 :ARG2 检查-01; have-reason-91 :ARG2 显示-02; 显示-02; 显示-02 :ARG1 证物; 显示-02 :manner 形式; 显示-02 :aspect performance
Sentence 62 (笔记 调查 即 检查 物品 并 填写 答案 。)
  the gold has, you do not: 调查 :instrument 笔记
  you have, the gold does not: 调查 :mod 笔记
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 解决-01 :aspect process; 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state
  you have, the gold does not: 解决-01 :aspect activity; 进入-01 :mod 就; 就; 指令 :mod 特别; 特别
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: 解决-01 :aspect process; and :op1 组织-01; 组织-01; 组织-01 :ARG1 概念图; 组织-01 :aspect performance; 对峙-01 :ARG0 and; and; and :op1 implicit-argument; implicit-argument; and :op2 犯人; 对峙-01 :aspect performance
  you have, the gold does not: 解决-01 :aspect activity; and :op1 组织-02; 组织-02; 组织-02 :ARG1 概念图; 组织-02 :aspect activity; 对峙-01 :ARG0 犯人; 对峙-01 :aspect activity
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02 :ARG1 放置-01; 词 :mod 不同; 不同; 放置-01 :place 位置; 位置 :mod 不同; 不同; 需要-02 :temporal 组织-02; 组织-02 :ARG0 玩家; 概念图; 组织-02 :aspect performance
  you have, the gold does not: 需要-02 :ARG2 放置-01; 放置-01 :ARG0 玩家; 不同-01 :ARG0 词; 不同-01; 不同-01 :aspect state; 放置-01 :ARG2 位置; 不同-01 :ARG0 位置; 不同-01; 不同-01 :aspect state; 需要-02 :topic 组织-02; 组织-02 :aspect activity
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: 证物 :mod 不同; 不同; 反驳-01 :ARG1 自辩; 自辩; implicit-argument :ARG1 自辩; implicit-argument; 对峙-01 :ARG0 and; and; and :op1 玩家; and :op2 玩家; 玩家; 对峙-01 :aspect performance
  you have, the gold does not: 不同-01 :ARG0 证物; 不同-01; 不同-01 :aspect state; 反驳-01 :ARG2 自辩-00; 自辩-00; 自辩-00 :possessor 犯人; 犯人; 对峙-01 :ARG0 犯人; 对峙-01 :aspect activity
Sentence 67 (当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。)
  the gold has, you do not: 扣减-00 :temporal 出示-01; 出示-01 :ARG1 关键词; 关键词; 关键词 :mod 错误
  you have, the gold does not: 扣减-00 :mod 就; 就; 扣减-00 :temporal 时; 时; 时 :op1 出示-01; 出示-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 错误
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  the gold has, you do not: 拆除-01 :aspect process; 解除-01 :aspect process
  you have, the gold does not: and :op1 附设-01; and :op2 包括-01; and; 拆除-01 :aspect activity; 解除-01 :aspect activity
Sentence 70 (足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。)
  the gold has, you do not: 踢-01 :goal 上; 控制-01 :purpose 得分-00; 得分-00; 得分-00 :ARG0 individual-person; 得分-00 :aspect performance; 控制-01 :aspect performance
  you have, the gold does not: 控制-01 :ARG0 implicit-argument; implicit-argument; 踢-01 :direction 上; 踢-01 :purpose 得分-01; 得分-01; 得分-01 :ARG0 individual-person; 得分-01 :aspect performance; 控制-01 :aspect activity
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: 避过-01 :ARG0 individual-person; 到达-01 :ARG0 individual-person; 到达-01 :ARG0 individual-person; 控制-01 :aspect performance
  you have, the gold does not: 控制-01 :ARG0 implicit-argument; implicit-argument; consecutive :ARG0 individual-person; consecutive; consecutive :op1 避过-01; consecutive :op2 到达-01; 控制-01 :aspect activity
Sentence 72 (定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。)
  the gold has, you do not: 拆除-01 :aspect process
  you have, the gold does not: 拆除-01 :aspect activity; 拆除-01 :ARG0 implicit-argument; implicit-argument
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: 解除-01 :aspect process; 轨道
  you have, the gold does not: 解除-01 :aspect activity
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: 游戏 :topic 解谜; 游戏 :topic 冒险; 发布-01 :ARG1 s74i2; s74i2; 价格 :possessor s74i2; monetary-quantity :value 5040; include-91 :ARG2 monetary-quantity; include-91; include-91 :ARG1 税; 税; and :place 招待会; 招待会 :unit 个; 个; 招待会 :quant 1
  you have, the gold does not: 游戏 :mod 冒险; 游戏 :mod 解谜; identity-91 :quote 宣布-01; 宣布-01 :place 中; 中; 中 :op1 招待会; 发布-01 :ARG1 游戏; 发布-01 :quote 表示-01; 价格 :possessor 游戏; monetary-quantity :quant 5040; monetary-quantity :mod 含税; 含税; identity-91 :quote 表示-01
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: name :op1 "金田一"; identity-91 :ARG2 名侦探; 名侦探; 名侦探 :part 界; 漫画 :mod 推理-01; 推理-01; 推理-01 :aspect process; 名侦探 :mod 大; 大; 名侦探 :quant 2; 合作-01 :place 游戏
  you have, the gold does not: name :op1 "金田一一"; identity-91 :ARG2 侦探; 侦探; 侦探 :quant 2; 侦探 :mod 名; 名; 侦探 :place 界; 漫画 :mod 推理; 推理; 合作-01 :manner 携手; 携手; 合作-01 :place 中; 中; 中 :op1 游戏
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: 游戏 :mod 纪念-01; 纪念-01 :ARG1 周年; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; name :op1 "周刊"; name :op2 "少年"; name :op3 "Sunday"; name :op1 "周刊"; name :op2 "少年"; name :op3 "Magazine"; 纪念-01 :aspect process
  you have, the gold does not: 纪念-01 :ARG0 游戏; 纪念-01 :ARG1 创刊-01; name :op1 "《"; name :op2 "周刊"; name :op3 "少年"; name :op4 "Sunday"; name :op5 "》"; name :op1 "《"; name :op2 "周刊"; name :op3 "少年"; name :op4 "Magazine"; name :op5 "》"; 创刊-01 :temporal temporal-quantity; temporal-quantity ... (3 more)
Sentence 77 (此 游戏 的 销量 不错 。)
  the gold has, you do not: 销量 :mod 游戏
  you have, the gold does not: 销量 :possessor 游戏
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 售出-01 :temporal 星期; 销量 :mod 游戏; 销量 :temporal 星期
  you have, the gold does not: 售出-01 :ARG1 游戏; 售出-01 :temporal 中; 中; 中 :op1 星期; 发布-01 :ARG1 游戏; 游戏 :mod 销量; identity-91 :temporal 中; 中; 中 :op1 星期; 星期; 星期 :mod 那个; 那个
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 下降-02 :temporal 星期; 接着-01 :ARG1 星期; 下降-02 :aspect state
  you have, the gold does not: 销量 :possessor 游戏; 游戏; 下降-02 :temporal 中; 中; 中 :op1 星期; 接着-01 :ARG0 星期; 下降-02 :aspect performance
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 售出-01 :temporal 星期; 游戏; 销量 :mod 游戏
  you have, the gold does not: 售出-01 :temporal 中; 中; 中 :op1 星期; 游戏 :mod 销量; identity-91 :temporal 中; 中; 中 :op1 星期; 星期; 星期 :mod 那个; 那个
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 游戏 :quant 73939
  you have, the gold does not: 游戏 :mod 此; 此; 游戏 :quant 73929
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  you have, the gold does not: 游戏 :mod 此; 此; 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity; date-entity; date-entity :year 2013; date-entity :month 7; date-entity :day 6; 售出-01 :mod 已; 已
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :overlap identity-91(s1)); (发布-01(s1) :before 开发-01(s1)); (author :full-affirmative 开发-01(s1)); (作为-02(s2) :overlap 交替-01(s2)); (author :full-affirmative 交替-01(s2)); (来到-01(s3) :overlap 调查-01(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (决定-01(s4) :overlap 协助-02(s4)); (协助-02(s4) :overlap 寻找-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (author :full-affirmative person(s4)); (一行人(s3) :same-entity person(s4)); (individual-person(s2) :same-entity individual-person(s4)); (寻找-01(s4) :overlap 寻找-01(s5)); (寻找-01(s5) :contained 杀-01(s5)); (author :full-affirmative 寻找-01(s5)); (寻找-01(s4) :same-event 寻找-01(s5)); (调查-01(s3) :overlap 调查-01(s6)); (调查-01(s6) :contained 发现-01(s6)); (发现-01(s6) :overlap 奇怪-01(s6)); (奇怪-01(s6) :overlap include-91(s6)); (include-91(s6) :overlap 描述-01(s6)); (include-91(s6) :before 自杀-01(s6)) ... (504 more)
  you have, the gold does not: (author :full-affirmative 现象(s3)); (person(s4) :full-affirmative 遇上-01(s4)); (决定-01(s4) :after 杀-01(s5)); (杀-01(s5) :after 发现-01(s6)); (author :full-affirmative 包括-01(s6)); (island(s3) :same-entity 包括-01(s6)); (individual-person(s7) :same-entity individual-person(s7)); (找出-01(s7) :after 来到-01(s8)); (包括-01(s6) :same-entity island(s8)); (individual-person(s5) :same-entity individual-person(s8)); (发现-01(s9) :after 使用-01(s10)); (author :full-affirmative 使用-01(s10)); (使用-01(s10) :after 杀-01(s11)); (声称-01(s11) :full-affirmative identity-91(s11)); (声称-01(s12) :full-affirmative identity-91(s12)); (individual-person(s8) :same-entity individual-person(s12)); (带走-01(s13) :after 袭击-01(s14)); (带走-01(s13) :overlap 袭击-01(s14)); (individual-person(s7) :same-entity individual-person(s14)); (island(s8) :same-entity island(s14)); (掳走-01(s20) :after 发现-01(s21)); (声称-01(s21) :full-affirmative identity-91(s21)); (发现-01(s21) :after 找出-01(s22)); (找出-01(s22) :after 参加-01(s23)); (参加-01(s23) :unspecified 调查-01(s23)); (找出-01(s20) :same-event 发现-01(s25)); (individual-person(s26) :same-entity individual-person(s25)); (掳走-01(s26) :after 带到-01(s27)) ... (52 more)

### Differences between run 2 and the gold

Sentence 1 (《 名 侦探 柯南 & 金田一 少年 之 事件簿 两 大名 侦探 的 相逢 》 是 南梦宫 万代 游戏 开发 的 一款 任天堂 DS 游戏 ， 于 2009 年)
  the gold has, you do not: name :op3 "游戏"; 发布-01 :ARG1 游戏
  you have, the gold does not: and; and :op1 identity-91; and :op2 发布-01; 发布-01 :ARG1 game
Sentence 2 (此 游戏 每个 章节 由 江户川 柯南 及 金田一一 交替 作为 主角 。)
  the gold has, you do not: name :op1 "金田一"; 章节 :part 游戏; 作为-02 :manner 交替-01; 交替-01; 交替-01 :ARG0 and; 交替-01 :aspect performance; 作为-02 :aspect state
  you have, the gold does not: name :op1 "金田一一"; 游戏 :part 章节; 作为-02 :manner 交替; 交替; 作为-02 :aspect habitual
Sentence 3 (江户川 柯南 和 毛利 兰 、 毛利 小五郎 、 阿笠 博士 等 一行 人 为了 调查 不可 思义 现象 「 神隐 」 ， 来到 旅游胜地 夕闇岛 。)
  the gold has, you do not: include-91 :aspect state; 来到-01 :ARG1 island; identity-91 :ARG1 island; identity-91 :ARG2 胜地; 旅游-01 :aspect process; 调查-01 :ARG1 神隐; 神隐; identity-91 :ARG1 神隐; 调查-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: 来到-01 :ARG1 胜地; 旅游-01 :aspect state; identity-91 :ARG1 胜地; identity-91 :ARG2 island; 调查-01 :ARG1 神隐-00; 神隐-00; identity-91 :ARG1 神隐-00; identity-91 :aspect state; 神隐-00 :aspect performance; 调查-01 :aspect activity; 来到-01 :aspect performance
Sentence 4 (他们 遇上 了 七濑美雪 ， 并 决定 协助 她 寻找 被 「 神隐 」 的 金田一一 和 刑事 剑持勇 。)
  the gold has, you do not: name :op1 "金田一"; 神隐-00 :ARG0 and; 寻找-01 :aspect process; 协助-02 :aspect process
  you have, the gold does not: 寻找-01 :ARG0 person; name :op1 "金田一一"; 神隐-00 :ARG0 individual-person; identity-91 :aspect state; 寻找-01 :aspect activity; 协助-02 :aspect state
Sentence 6 (他们 在 调查 时 发现 了 很多 奇怪 事件 ， 其中 包括 金田一 描述 的 「 另 一个 夕闇岛 」 、 25 年前 的 惨剧 、 一之濑 惠一 自杀 事)
  the gold has, you do not: include-91 :ARG2 事件; include-91; include-91 :ARG1 event; event; event :name name; 描述-01 :ARG1 event; 描述-01 :aspect state; include-91 :ARG2 惨剧; include-91 :ARG3 事件; include-91 :ARG4 等; include-91 :aspect state; 发现-01 :temporal 调查-01; 调查-01 :aspect performance
  you have, the gold does not: and; and :op1 发现-01; 发现-01 :temporal 时; 时; 时 :op1 调查-01; 调查-01 :aspect activity; and :op2 包括-01; 包括-01; 包括-01 :ARG0 事件; 包括-01 :ARG1 and; and; and :op1 island; island; island :name name ... (7 more)
Sentence 7 (柯南 最终 成功 找出 真凶 滨田 凉子 ， 而 凉子 的 真实 身份 是 惠一 的 女儿 一之濑 惠子 。)
  the gold has, you do not: 身份 :possessor identity-91
  you have, the gold does not: 身份 :possessor individual-person
Sentence 8 (金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。)
  the gold has, you do not: 邀请-01 :ARG2 来-01; 来-01; 来-01 :ARG0 individual-person; 来-01 :ARG1 island; 来-01 :aspect performance; 来到-01 :aspect state
  you have, the gold does not: 来到-01 :mod 则; 则; 来到-01 :aspect performance
Sentence 9 (但是 ， 被 「 神隐 」 的 金田一 和 剑持 却 发现自己 在 一个 看似 25 年前 的 夕闇岛 的 岛屿 ， 即 「 另 一个 夕闇岛 」 。)
  the gold has, you do not: 神隐-00 :ARG0 and; 发现-01 :ARG1 have-location-91; have-location-91; have-location-91 :ARG1 and; have-location-91 :ARG2 岛屿; 看似-01 :ARG0 岛屿; 看似-01; 看似-01 :ARG1 island; 即-02 :ARG0 island; 即-02; 即-02 :ARG2 island; 即-02 :aspect state; 看似-01 :aspect state; have-location-91 :aspect state ... (1 more)
  you have, the gold does not: 神隐-00 :ARG0 individual-person; 发现-01 :ARG1 have-place-91; have-place-91; have-place-91 :ARG1 and; have-place-91 :ARG2 岛屿; 岛屿 :mod 看似; 看似; 岛屿 :mod island; identity-91 :ARG1 岛屿; identity-91; identity-91 :ARG2 island; identity-91 :aspect state; have-place-91 :aspect state; 发现-01 :aspect performance
Sentence 10 (他们 使用 捡回来 的 侦探 通信 徽章 与 柯南 通信 。)
  the gold has, you do not: 通信-00 :ARG0 person; 通信-00 :ARG2 individual-person; 通信-00 :instrument 徽章; 徽章 :mod 通信-01; 通信-01; 通信-01 :aspect process; 通信-00 :aspect performance
  you have, the gold does not: 使用-01; 使用-01 :ARG0 person; 使用-01 :ARG1 徽章; 徽章 :mod 通信; 通信; 使用-01 :purpose 通信-00; 通信-00 :ARG0 and; and; and :op1 person; and :op2 individual-person; 通信-00 :aspect activity; 使用-01 :aspect performance
Sentence 11 (之后 ， 一名 男子 在 图书馆 被 杀 ， 岛上 的 人 都 声称 那个 人 是 岛上 的 掌权者 一之濑 惠一 。)
  the gold has, you do not: 人 :place 岛上; 岛上; 人 :mod 那; 那; 人 :unit 个; 个; identity-91 :ARG1 individual-person; 掌权-01 :place 岛上; 岛上; 声称-01 :aspect state
  you have, the gold does not: 人 :place 岛; 岛; 人 :mod 那个; 那个; 掌权-01 :place 岛; 岛; identity-91 :ARG1 者; identity-91 :quote 声称-01; 声称-01 :aspect performance
Sentence 12 (经过 调查 ， 金田一 终于 发现 真凶 为 声称 自己 是 鸟羽 美鹤 ， 即 鸟羽 美佐 的 母亲 。)
  the gold has, you do not: 声称-01 :ARG0 individual-person; individual-person; 声称-01 :aspect state; 发现-01 :manner 调查-01; 调查-01 :ARG0 individual-person; 调查-01 :aspect performance
  you have, the gold does not: 声称-01 :ARG0 真凶; 声称-01 :aspect performance; 发现-01 :temporal 终于; 终于; 发现-01 :temporal 经过; 经过; 经过 :op1 调查-01; 调查-01 :aspect activity
Sentence 14 (在 金田一 解破 案件 同时 ， 柯南 所在 的 夕闇岛 接连 受到 炸弹 袭击 。)
  the gold has, you do not: 袭击-01 :ARG1 island; 袭击-01 :manner 接连-01; 接连-01; 袭击-01 :temporal 破解-01; 破解-01; 破解-01 :ARG0 individual-person; 破解-01 :ARG1 案件; 破解-01 :aspect activity
  you have, the gold does not: 受到-01; 受到-01 :ARG0 island; 受到-01 :ARG1 袭击-01; 受到-01 :manner 接连; 接连; 受到-01 :temporal 同时; 同时; 同时 :op1 解破-00; 解破-00; 解破-00 :ARG0 individual-person; 解破-00 :ARG1 案件; 解破-00 :aspect process; 受到-01 :aspect performance
Sentence 15 (轮船 、 海上 餐厅 和 乡土 数据 馆 均 被 炸毁 。)
  the gold has, you do not: 炸毁-01 :quant 均
  you have, the gold does not: 炸毁-01 :mod 均
Sentence 16 (在 炸毁 的 乡土 资料馆 下 ， 柯南 发现 了 一个 废弃 矿坑 。)
  the gold has, you do not: 废弃-01 :ARG1 矿坑
  you have, the gold does not: 废弃-01 :ARG0 矿坑
Sentence 17 (而 当晚 少年 侦探团 在 调查 废弃 矿坑 时 亦 被 「 神隐 」 掉 。)
  the gold has, you do not: 神隐-00 :ARG0 团; 团; 团 :part 侦探; 侦探; 侦探 :mod 少年; 神隐-00 :temporal 调查-01; 调查-01 :ARG0 团; 废弃-01 :ARG1 矿坑; 废弃-01 :aspect performance
  you have, the gold does not: 神隐-00 :ARG0 侦探团; 侦探团; 侦探团 :mod 少年; 神隐-00 :temporal 时; 时; 时 :op1 调查-01; 调查-01 :ARG0 侦探团; 废弃-01 :ARG0 矿坑; 废弃-01 :aspect state
Sentence 18 (之后 ， 柯南 接连 发现 了 调查 25 年前 惨剧 的 记者 箍 山彻 和 其 导师 宫濑 的 尸体 ， 且 尸体 附近 均 有 炸弹 。)
  the gold has, you do not: 发现-01 :mod 接连
  you have, the gold does not: identity-91 :aspect state; 发现-01 :manner 接连
Sentence 20 (柯南 最终 找出 抄袭者 为 岛屿 上 的 掌权者 木本 阳司 的 秘书 仓本 高史 ， 但 木本 阳司 随即 被 炸弹 袭击 真凶 掳走 。)
  the gold has, you do not: 找出-01 :ARG1 者; 者 :ARG1 individual-person; 掌权-01 :place 上; 上; 上 :op1 岛屿
  you have, the gold does not: 找出-01 :ARG1 identity-91; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 掌权-01 :place 岛屿; identity-91 :aspect state
Sentence 21 (金田一 在 解决 一之濑 惠一 被 杀 事件 后 ， 在 海滩 上 发现 一个 目睹 杀人 事件 而 失忆 的 女孩 ， 而 岛民 都 声称 该 杀人 事件 的)
  the gold has, you do not: 失忆-00 :ARG0 女孩; 失忆-00; 失忆-00 :reason 目睹-01; 目睹-01 :aspect state; 失忆-00 :aspect state; 声称-01 :ARG0 岛民; 岛民; 死-01 :place 事件; 者 :quant 1; 者 :unit 个; 个; identity-91 :ARG1 者; 声称-01 :aspect state
  you have, the gold does not: 目睹-01 :aspect performance; 失忆-01 :ARG0 女孩; 失忆-01; 失忆-01 :aspect state; 声称-01 :ARG0 民; 民; 民 :place 岛; 岛; 事件 :part 者; identity-91 :ARG1 individual-person; identity-91 :quote 声称-01; 声称-01 :aspect performance
Sentence 22 (透过 失忆 女孩 的 证词 ， 金田一 找出 真凶 须永 秀雄 ， 但 秀雄 逃走 了 。)
  the gold has, you do not: 找出-01 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91 :ARG2 真凶; 证词 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 女孩; 失忆-00 :ARG0 女孩; 失忆-00; 失忆-00 :aspect state
  you have, the gold does not: 找出-01 :ARG1 真凶; identity-91 :ARG1 真凶; identity-91 :ARG2 individual-person; 证词 :possessor 女孩; 失忆-01 :ARG0 女孩; 失忆-01; 失忆-01 :aspect state
Sentence 24 (在 宴会 上 ， 掌权者 土田 文子 女儿 土田 幸惠 和 掌权者 水川 助吉 儿子 水川 英二 被 杀 。)
  the gold has, you do not: have-rel-role-91 :aspect state; have-rel-role-91 :aspect state; 杀-01 :place 宴会
  you have, the gold does not: 杀-01 :place 上; 上; 上 :op1 宴会
Sentence 26 (浅见 京太郎 逃走 时 掳走 了 土田 文子 和 水川 助吉 。)
  the gold has, you do not: 掳走-01 :temporal 逃走-01; 逃走-01 :aspect activity
  you have, the gold does not: 掳走-01 :temporal 时; 时; 时 :op1 逃走-01; 逃走-01 :aspect performance
Sentence 27 (金田一 侦破案件 后 ， 日冲 龙平 便 把 他 带到 三井 镇长 公馆 。)
  you have, the gold does not: 带到-01 :mod 便; 便
Sentence 28 (可是 ， 在 金田一 进入 公馆 后 ， 矿工 便 包围 了 公馆 。)
  the gold has, you do not: but-91 :ARG2 包围-01
  you have, the gold does not: but-91 :ARG1 包围-01
Sentence 29 (金田一 还 发现 了 一具 尸体 ， 而 日冲 龙平 等人 则 声称 死者 是 三井 镇长 。)
  the gold has, you do not: 声称-01 :aspect state
  you have, the gold does not: identity-91 :quote 声称-01; identity-91 :aspect state; 声称-01 :aspect performance
Sentence 32 (日冲 龙平 随即 把 金田一 等人 困 在 炸弹 小屋 中 ， 幸好 鸟羽 美鹤 把 他们 救出 。)
  the gold has, you do not: 困-01 :aspect state
  you have, the gold does not: 困-01 :aspect performance
Sentence 33 (鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; 表明-01 :aspect state
  you have, the gold does not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 姊姊; identity-91 :mod 其实; 其实; identity-91 :quote 表明-01; identity-91 :aspect state; 表明-01 :aspect performance
Sentence 34 (此 游戏 有 两个 结局 ， 分别 是 柯南 结局 和 金田一 结局 。)
  the gold has, you do not: 结局 :topic individual-person; 结局 :topic individual-person; identity-91 :mod 分别-01; 分别-01
  you have, the gold does not: 结局 :mod individual-person; 结局 :mod individual-person; identity-91 :mod 分别; 分别
Sentence 35 (在 柯南 结局 中 ， 柯南 知道 了 所谓 的 「 另 一个 夕闇岛 」 就是 日暮 岛 。)
  the gold has, you do not: 所谓-01 :ARG1 island; 所谓-01; 所谓-01 :aspect state; 结局 :topic individual-person
  you have, the gold does not: island :mod 所谓; 所谓; 结局 :mod individual-person; individual-person; individual-person :name name; name; name :op1 "柯南"
Sentence 36 (他们 因此 来到 日暮 岛 ， 与 金田一 连手 破案 。)
  the gold has, you do not: and :op1 来到-01; and :op2 破案-01; and
  you have, the gold does not: consecutive; consecutive :op1 来到-01; consecutive :op2 破案-01
Sentence 37 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 炸弹 杀掉 了 。)
  the gold has, you do not: 杀掉-01 :temporal 说出-01; 说出-01 :aspect process
  you have, the gold does not: 杀掉-01 :mod 却; 却; 杀掉-01 :temporal 时; 时; 时 :op1 说出-01; 说出-01 :aspect performance
Sentence 39 (二人 合作 侦破案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: 合作-01 :aspect state
  you have, the gold does not: 合作-01 :aspect performance
Sentence 41 (在 金田一 结局 中 ， 金田一 知道 了 他们 所在 的 岛屿 就是 日暮 岛 。)
  the gold has, you do not: 结局 :topic individual-person
  you have, the gold does not: have-location-91 :aspect state; 结局 :mod individual-person; individual-person; individual-person :name name; name; name :op1 "金田一"
Sentence 42 (他们 因此 回到 夕闇岛 ， 与 柯南 连手 破案 。)
  the gold has, you do not: and :op1 回到-01; and :op2 破案-01; and
  you have, the gold does not: consecutive; consecutive :op1 回到-01; consecutive :op2 破案-01
Sentence 43 (但是 ， 当 熊田 巡警 要 说出 25 年前 的 惨剧 时 ， 却 被 杀掉 了 。)
  the gold has, you do not: 杀掉-01 :temporal 说出-01; 说出-01 :aspect process
  you have, the gold does not: 杀掉-01 :mod 却; 却; 杀掉-01 :temporal 时; 时; 时 :op1 说出-01; 说出-01 :aspect performance
Sentence 45 (二人 合作 侦破 案件 ， 发现 真凶 是 久保 哲也 ， 而 他 就是 夕闇岛 最高 掌权者 日冲 龙一 。)
  the gold has, you do not: 合作-01 :aspect state
  you have, the gold does not: 合作-01 :aspect performance
Sentence 46 (但 日冲 龙平 却 带走 了 日冲 龙一 。)
  you have, the gold does not: 带走-01 :mod 却; 却
Sentence 47 (金田一 最终 成功 击败 日冲 龙平 。)
  the gold has, you do not: 成功-01 :ARG0 击败-01; 成功-01; 成功-01 :aspect state
  you have, the gold does not: 击败-01 :mod 成功; 成功
Sentence 48 (二人 最终 知道 25 年前 的 惨剧 就是 夕闇岛 找到 金矿 ， 而 日冲 龙一 领导 的 日暮 岛 把 夕闇岛 掌权者 和 居民 全部 杀掉 ， 把 金矿)
  the gold has, you do not: 找到-01 :place island; implicit-predicate :ARG0 居民; implicit-predicate; implicit-predicate :ARG1 island; 杀掉-01 :quant 全部; 抢-04 :ARG1 金矿; 名称 :possessor name; 更改-01 :end-state island; island; island :name name; name; name :op1 "夕闇岛"
  you have, the gold does not: 找到-01 :ARG0 island; 杀掉-01 :mod 全部; 抢-04 :ARG2 金矿; 名称 :possessor 岛屿; 岛屿; 更改-01 :ARG2 island
Sentence 49 (而 日冲 龙平 等人 是 夕闇岛 生还者 ， 他们 以 重现 25 年前 惨剧 的 方式 报复 日冲 龙一等 人 日暮 岛 掌权者 。)
  the gold has, you do not: 报复-01 :ARG0 人
  you have, the gold does not: 报复-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural
Sentence 50 (此 游戏 是 以 视觉 小说 形式 进行 ， 因此 其 故事 主线 是 以 单线 形式 发展 。)
  the gold has, you do not: 主线 :part 故事; 故事 :part 游戏; 发展-05 :aspect performance; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 小说; identity-91 :aspect state; 进行-04 :aspect performance
  you have, the gold does not: 主线 :mod 故事; 主线 :possessor 游戏; 游戏 :mod 其; 其; 发展-05 :aspect process; 游戏; 形式 :mod 小说; 进行-04 :aspect process
Sentence 51 (大部分 游戏 都 是 以 「 侦查 」 的 形式 进行 。)
  the gold has, you do not: 侦查-01 :aspect process; 进行-04 :aspect performance
  you have, the gold does not: 进行-04 :mod 都; 都; 侦查-01 :aspect activity; identity-91 :aspect state; 进行-04 :aspect process
Sentence 52 (在 「 侦查 」 中 ， 玩家 需要 轻触 荧幕 选择 指令 ， 而 指令 分别 为 对话 、 移动 、 调查 、 检查 关键词 和 特别 指令 。)
  the gold has, you do not: and :op1 选择-01; 选择-01 :manner 需要-02; 需要-02 :ARG2 触-01; 对话-01 :aspect process; 移动-01 :aspect process; 调查-01 :aspect process; 检查-01 :aspect process; 指令; and :topic 侦查-01; 侦查-01 :aspect performance
  you have, the gold does not: and :op1 需要-02; 需要-02 :ARG2 consecutive; consecutive; consecutive :op1 触-01; consecutive :op2 选择-01; 需要-02 :topic 侦查-01; 侦查-01 :aspect activity; 对话-01 :aspect activity; 移动-01 :aspect performance; 调查-01 :aspect activity; 检查-01 :aspect performance
Sentence 53 (「 对话 」 指令 能 让玩家 与 不同 角色 沟通 ， 并 能 获取 一定 的 信息 或 意见 。)
  the gold has, you do not: 对话-01 :aspect process; 沟通-01 :ARG1 角色; 角色 :mod 不同; 不同; 角色 :refer-number plural; 沟通-01 :aspect performance; 获取-01 :ARG1 and; and; and :op1 信息; and :op2 意见; and :mod 一定
  you have, the gold does not: 对话-01 :aspect activity; 沟通-01 :companion 角色; 不同-01 :ARG0 角色; 不同-01; 不同-01 :aspect state; 沟通-01 :aspect activity; 获取-01 :ARG1 or; or; or :op1 信息; 信息 :mod 一定; or :op2 意见
Sentence 54 (「 移动 」 指令 能 让玩家 移动 至 不同 地点 。)
  the gold has, you do not: 移动-01 :aspect process; 地点 :mod 不同; 不同
  you have, the gold does not: 不同-01 :ARG0 地点; 不同-01; 不同-01 :aspect state; 移动-01 :aspect performance
Sentence 55 (「 调查 」 指令 能 让玩家 调查 其 所在地 的 可疑 事物 。)
  the gold has, you do not: 调查-01 :aspect process; 事物 :place 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 玩家; 所在-01 :aspect state
  you have, the gold does not: 调查-01 :aspect activity; 事物 :place 所在地; 所在地; 所在地 :possessor thing; thing; thing :refer-person 3rd; thing :refer-number singular
Sentence 56 (「 检查 关键词 」 指令 能 让玩家 检查 所得 的 关键词 ， 即 证据 、 证言 和 证人 。)
  the gold has, you do not: 检查-01 :aspect process
  you have, the gold does not: 检查-01 :ARG0 玩家; 检查-01 :aspect performance
Sentence 57 (而 「 特别 指令 」 就是 启动 主角 与 真凶 对决 的 指令 或 使用 通信 徽章 。)
  the gold has, you do not: identity-91 :ARG2 and; and :op1 指令; 指令; 启动-01 :ARG0 指令; and; and :op2 使用-01; 徽章 :purpose 通信-00; 通信-00; 通信-00 :aspect process
  you have, the gold does not: identity-91 :ARG2 or; or; or :op1 启动-01; or :op2 使用-01; 徽章 :mod 通信; 通信
Sentence 58 (此 游戏 使用 「 关键词 系统 」 ， 除了 能 让玩家 检查 所得 的 关键词 外 ， 还 可以 让 玩家 结合 相关 的 关键词 ， 以 得出 一个 新 )
  the gold has, you do not: 让-02 :ARG1 and; and :op1 结合-02; 结合-02 :ARG2 词; 词 :mod 关键; 关键; 结合-02 :modal-predicate 让-02; and :op2 检查-01; 词 :mod 关键; 关键
  you have, the gold does not: and :op1 使用-01; and :op2 让-02; 让-02 :ARG1 玩家; 让-02 :ARG2 结合-02; 结合-02 :purpose 得出-01; 得出-01; 得出-01 :ARG0 玩家; 得出-01 :ARG1 词; 得出-01 :aspect performance; 让-02 :mod 还; 还; subtract-91 :ARG1 让-02; subtract-91; subtract-91 :ARG2 让-02 ... (5 more)
Sentence 59 (除此以外 ， 此 游戏 还 包含 了 三种 形式 的 特殊 调查 ， 分别 是 俯视图 调查 、 3D 调查 和 笔记 调查 。)
  the gold has, you do not: 调查 :mod 3d; 3d; 调查 :instrument 笔记; 调查 :manner 形式
  you have, the gold does not: 调查 :mod 形式; 调查 :mod 3D; 3D; 调查 :mod 笔记
Sentence 60 (俯视图 调查 即 利用 俯视图 调查 凶案 发生 时 不同 的 人和物 的 所在地 。)
  the gold has, you do not: 调查-01 :ARG1 地; 地; 所在-01 :ARG1 地; 所在-01; 所在-01 :ARG0 and; 不同-01 :ARG0 人; 不同-01 :ARG0 物; 所在-01 :temporal 发生-01; 发生-01 :ARG0 凶案; 所在-01 :aspect state; 调查-01 :aspect endeavor
  you have, the gold does not: 调查-01 :ARG1 所在地; 所在地; 所在地 :possessor and; 不同-01 :ARG0 and; 所在地 :temporal 时; 时; 时 :op1 发生-01; 发生-01 :ARG1 凶案; 调查-01 :aspect activity
Sentence 61 (3D 调查 即以 立体 形式 显示 证物 ， 让玩家 检查 证物 的 每个 部分 。)
  the gold has, you do not: 调查 :mod 3d; 3d; 让-02 :ARG1 检查-01; 证物
  you have, the gold does not: 调查 :mod 3D; 3D; 让-02 :ARG1 玩家; 让-02 :ARG2 检查-01
Sentence 62 (笔记 调查 即 检查 物品 并 填写 答案 。)
  the gold has, you do not: 调查 :instrument 笔记
  you have, the gold does not: 调查 :mod 笔记
Sentence 63 (当 玩家 使用 「 特别 指令 」 后 ， 游戏 就 会 进入 「 解决 」 阶段 。)
  the gold has, you do not: 解决-01 :aspect process; 特别-01 :ARG0 指令; 特别-01; 特别-01 :aspect state
  you have, the gold does not: 解决-01 :aspect performance; 进入-01 :mod 就; 就; 指令 :mod 特别; 特别
Sentence 64 (「 解决 」 阶段 分为 两 部分 ： 组织 概念图 和 与 犯人 对峙 。)
  the gold has, you do not: 解决-01 :aspect process; and :op1 组织-01; 组织-01; 组织-01 :ARG1 概念图; 组织-01 :aspect performance; 对峙-01 :ARG0 and; and; and :op1 implicit-argument; implicit-argument; and :op2 犯人; 对峙-01 :aspect performance
  you have, the gold does not: 解决-01 :aspect performance; and :op1 组织-02; 组织-02; 组织-02 :ARG1 概念图; 组织-02 :aspect activity; 对峙-01 :companion 犯人; 对峙-01 :aspect activity
Sentence 65 (在 组织 概念图 中 ， 玩家 需要 在 概念图 中 不同 位置 放置 不同 「 关键词 」 。)
  the gold has, you do not: 需要-02 :ARG1 放置-01; 词 :mod 不同; 不同; 放置-01 :place 位置; 位置 :mod 不同; 不同; 位置 :part 概念图; 需要-02 :temporal 组织-02; 组织-02 :ARG0 玩家; 概念图; 组织-02 :aspect performance
  you have, the gold does not: 需要-02 :ARG2 放置-01; 放置-01 :ARG0 玩家; 不同-01 :ARG0 词; 不同-01; 不同-01 :aspect state; 放置-01 :ARG2 位置; 不同-01 :ARG0 位置; 不同-01; 不同-01 :aspect state; 概念图 :part 位置; 需要-02 :topic 组织-02; 组织-02 :aspect activity
Sentence 66 (在 与 犯人 对峙 中 ， 玩家 需要 出示 不同 的 证物 反驳 犯人 的 自辩 。)
  the gold has, you do not: 证物 :mod 不同; 不同; implicit-argument :ARG1 自辩; implicit-argument; 对峙-01 :ARG0 and; and; and :op1 玩家; and :op2 玩家; 玩家; 对峙-01 :aspect performance
  you have, the gold does not: 不同-01 :ARG0 证物; 不同-01; 不同-01 :aspect state; 自辩 :possessor 犯人; 犯人; 对峙-01 :companion 犯人; 对峙-01 :aspect activity
Sentence 67 (当 玩家 出示 错误 的 关键词 时 ， 其 生命 条 就 会 扣减 。)
  the gold has, you do not: 扣减-00 :temporal 出示-01; 出示-01 :ARG1 关键词; 关键词; 关键词 :mod 错误
  you have, the gold does not: 扣减-00 :mod 就; 就; 扣减-00 :temporal 时; 时; 时 :op1 出示-01; 出示-01 :ARG1 词; 词; 词 :mod 关键; 关键; 词 :mod 错误
Sentence 69 (此 游戏 亦 附设 不少 小游戏 ， 其中 包括 足球 游戏 、 滑板 游戏 、 定时炸弹 拆除 游戏 和 锁 解除 游戏 。)
  the gold has, you do not: 拆除-01 :aspect process; 解除-01 :aspect process
  you have, the gold does not: and :op1 附设-01; and :op2 包括-01; and; 拆除-01 :aspect performance; 解除-01 :aspect performance
Sentence 70 (足球 游戏 即 在 一定 时间 内 控制 柯南 把 足球 踢 向 标靶 上 得分 。)
  the gold has, you do not: 踢-01 :goal 上; 控制-01 :purpose 得分-00; 得分-00 :ARG0 individual-person; 控制-01 :aspect performance
  you have, the gold does not: 踢-01 :goal 标靶; 踢-01 :purpose 得分-00; 得分-00 :place 上; 控制-01 :aspect activity
Sentence 71 (滑板 游戏 即 控制 柯南 避过 障碍物 尽快 到达 终点 。)
  the gold has, you do not: 到达-01 :ARG0 individual-person; 控制-01 :aspect performance
  you have, the gold does not: 控制-01 :aspect activity
Sentence 72 (定时炸弹 拆除 游戏 即 在 一定 时间 内 拆除 炸弹 。)
  the gold has, you do not: 拆除-01 :aspect process; 炸弹
  you have, the gold does not: 拆除-01 :aspect performance
Sentence 73 (锁 解除 游戏 即 重组 轨道 ， 使球 能够 通过 轨道 到达 终点 以 解除 锁 。)
  the gold has, you do not: 解除-01 :aspect process; 轨道; 锁
  you have, the gold does not: 解除-01 :aspect performance
Sentence 74 (于 2008 年 11 月 28 日 ， NAMCO BANDAI Games Inc . 在 一个 游戏 新闻 招待会 中 宣布 此 游戏 将会 是 一个 冒)
  the gold has, you do not: 游戏 :topic 解谜; 解谜; 游戏 :topic 冒险; 发布-01 :ARG1 s74i2; s74i2; 价格 :possessor s74i2; monetary-quantity :value 5040; include-91 :ARG2 monetary-quantity; include-91; include-91 :ARG1 税; 税; and :place 招待会; 招待会 :unit 个; 个 ... (1 more)
  you have, the gold does not: 游戏 :mod 冒险; 游戏 :topic 解谜-01; 解谜-01; 解谜-01 :aspect activity; identity-91 :quote 宣布-01; 宣布-01 :place 中; 中; 中 :op1 招待会; 发布-01 :ARG1 游戏; 发布-01 :quote 表示-01; 价格 :possessor 游戏; monetary-quantity :quant 5040; monetary-quantity :mod 含税; 含税 ... (1 more)
Sentence 75 (此 游戏 是 推理 漫画 界 的 两大 名 侦探 — — 江户川 柯南 和 金田一一 首次 在 NDS 游戏 中 携手 合作 的 游戏 。)
  the gold has, you do not: name :op1 "金田一"; identity-91 :ARG2 名侦探; 名侦探; 名侦探 :part 界; 漫画 :mod 推理-01; 推理-01; 推理-01 :aspect process; 名侦探 :mod 大; 大; 名侦探 :quant 2; 合作-01 :place 游戏
  you have, the gold does not: name :op1 "金田一一"; identity-91 :ARG2 侦探; 侦探; 侦探 :quant 2; 侦探 :mod 大名; 大名; 侦探 :place 界; 漫画 :mod 推理; 推理; 合作-01 :manner 携手; 携手; 合作-01 :place 中; 中; 中 :op1 游戏
Sentence 76 (此 游戏 亦 是 《 周刊 少年 Sunday 》 与 《 周刊 少年 Magazine 》 创刊 50 周年纪念 游戏 。)
  the gold has, you do not: 游戏 :mod 纪念-01; 纪念-01 :ARG1 周年; 周年 :age 50; before :duration 周年; before; before :op1 创刊-01; name :op1 "周刊"; name :op2 "少年"; name :op3 "Sunday"; name :op1 "周刊"; name :op2 "少年"; name :op3 "Magazine"; 纪念-01 :aspect process
  you have, the gold does not: 纪念-01 :ARG0 游戏; 纪念-01 :ARG1 创刊-01; name :op1 "《"; name :op2 "周刊"; name :op3 "少年"; name :op4 "Sunday"; name :op5 "》"; name :op1 "《"; name :op2 "周刊"; name :op3 "少年"; name :op4 "Magazine"; name :op5 "》"; 纪念-01 :duration temporal-quantity; temporal-quantity ... (3 more)
Sentence 78 (在 发布 后 的 一个 星期 中 ， 此 游戏 共 售出 了 24 , 470 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 售出-01 :temporal 星期; 销量 :mod 游戏; 销量 :temporal 星期
  you have, the gold does not: 售出-01 :ARG0 游戏; 售出-01 :temporal 中; 中; 中 :op1 星期; 游戏 :mod 销量; 游戏 :temporal 中; 中; 中 :op1 星期; 星期; 星期 :mod 那个; 那个
Sentence 79 (在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。)
  the gold has, you do not: 销量 :mod thing; thing; thing :refer-number singular; thing :refer-person 3rd; 下降-02 :temporal 星期; 接着-01 :ARG1 星期; 下降-02 :aspect state
  you have, the gold does not: 销量 :mod 游戏; 游戏 :mod 其; 其; 游戏; 下降-02 :temporal 中; 中; 中 :op1 星期; 接着-01 :ARG0 星期; 下降-02 :aspect performance
Sentence 80 (在 2009 年 2 月 第二个 星期 中 ， 此 游戏 共 售出 了 19 , 973 套 游戏 ， 是 那个 星期 中 销量 第六 高 的 游戏 。)
  the gold has, you do not: 售出-01 :temporal 星期; 销量 :mod 游戏
  you have, the gold does not: 售出-01 :ARG0 游戏; 售出-01 :temporal 中; 中; 中 :op1 星期; 游戏 :mod 销量; 游戏 :temporal 中; 中; 中 :op1 星期; 星期; 星期 :mod 那个; 那个
Sentence 81 (截至 2009 年 12 月 21 日 ， 此 游戏 已 于 日本 售出 了 73 , 929 套 游戏 。)
  the gold has, you do not: 游戏 :quant 73939
  you have, the gold does not: 售出-01 :ARG0 游戏; 游戏 :mod 此; 此; 游戏; 游戏 :quant 73929
Sentence 82 (截至 2013 年 7 月 6 日 ， 此 游戏 已 于 日本 售出 了 逾 80 , 000 套 游戏 。)
  you have, the gold does not: 售出-01 :ARG0 游戏; 游戏 :mod 此; 此; 游戏; 售出-01 :mod 已; 已; 售出-01 :temporal 截至; 截至; 截至 :op1 date-entity; date-entity; date-entity :year 2013; date-entity :month 7; date-entity :day 6
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (发布-01(s1) :overlap identity-91(s1)); (发布-01(s1) :before 开发-01(s1)); (document-creation-time :before date-entity(s1)); (作为-02(s2) :overlap 交替-01(s2)); (author :full-affirmative 交替-01(s2)); (来到-01(s3) :overlap 调查-01(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (author :full-affirmative 一行人(s3)); (一行人(s3) :full-affirmative 来到-01(s3)); (来到-01(s3) :unspecified 调查-01(s3)); (author :full-affirmative 一行人(s3)); (来到-01(s3) :after 遇上-01(s4)); (遇上-01(s4) :after 决定-01(s4)); (决定-01(s4) :overlap 协助-02(s4)); (协助-02(s4) :overlap 寻找-01(s4)); (寻找-01(s4) :before 神隐-00(s4)); (author :full-affirmative person(s4)); (person(s4) :full-affirmative 协助-02(s4)); (author :full-affirmative person(s4)); (一行人(s3) :same-entity person(s4)); (寻找-01(s4) :overlap 寻找-01(s5)); (寻找-01(s5) :contained 杀-01(s5)); (author :full-affirmative 寻找-01(s5)); (寻找-01(s4) :same-event 寻找-01(s5)); (调查-01(s3) :overlap 调查-01(s6)); (调查-01(s6) :contained 发现-01(s6)); (发现-01(s6) :overlap 奇怪-01(s6)) ... (476 more)
  you have, the gold does not: (document-creation-time :before 发布-01(s1)); (author :full-affirmative 来到-01(s3)); (author :full-affirmative 调查-01(s3)); (来到-01(s3) :after consecutive(s4)); (author :full-affirmative 遇上-01(s4)); (person(s4) :subset-of 一行人(s3)); (consecutive(s4) :after 杀-01(s5)); (杀-01(s5) :overlap 寻找-01(s5)); (杀-01(s5) :after 发现-01(s6)); (发现-01(s6) :overlap 调查-01(s6)); (author :full-affirmative 包括-01(s6)); (island(s3) :same-entity island(s6)); (person(s6) :same-entity person(s4)); (找出-01(s7) :after 来到-01(s8)); (individual-person(s4) :same-entity individual-person(s8)); (island(s9) :same-entity island(s6)); (发现-01(s9) :after 使用-01(s10)); (author :full-affirmative 使用-01(s10)); (person(s10) :same-entity person(s6)); (使用-01(s10) :after 杀-01(s11)); (声称-01(s11) :full-affirmative identity-91(s11)); (individual-person(s6) :same-entity individual-person(s11)); (带走-01(s13) :after 受到-01(s14)); (author :full-affirmative 受到-01(s14)); (individual-person(s7) :same-entity individual-person(s14)); (island(s8) :same-entity island(s14)); (受到-01(s14) :after 炸毁-01(s15)); (侦探团(s17) :subset-of 一行人(s3)) ... (91 more)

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
