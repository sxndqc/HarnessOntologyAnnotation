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

- These notes come from Chinese (zh) text: news, wiki entries (including one about a tabloid newspaper and the rumours it spread), biographies, video games, TV shows and TV stations, a TV episode (plot summary, production, reception), reality-show season summaries (天桥 骄子), plot summaries, coins and products, tech, religion, history and culture (memorial archways), disasters and weather, war (Gaza, Myanmar) and education policy. The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure.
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
    - Write numbers in digits: 697 万 → `6970000`; 24 , 470 → `24470`.
    - Exception: when 万元 is written, it stays the unit: 5.6 万元 → `:quant 5.6 :unit (万元)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(美元)`.
    - Exception: an English gloss in brackets after a term becomes a lowercase hyphenated concept through identity-91: 去冲突 地带 （ deconflicted zone ） → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`. An English title after a book title → a second named book: 《 谁 是 博士 》 （ Who Is the Doctor ） → `(book :name (name "谁" "是" "博士") :ARG1-of (identity-91 :ARG2 (book :name (name "Who" "Is" "the" "Doctor"))))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → `(牌坊 :mod (贞孝) :mod (节烈))`, but 贞孝节烈 牌坊 → `(牌坊 :mod (贞孝节烈))`.
    - 贞节 旌表 制度 → `(制度 :mod (旌表 :mod (贞节)))`.
    - 奇闻 轶事 → two nodes `(and (奇闻) (轶事))`.
    - Never glue tokens together. Not 贞孝节烈 from 贞孝 节烈, not 收费电视 from 收费 电视, not 有线电视 from 有线 电视, not 全国政协 from 全国 政协, not 文化大革命 from 文化 大革命, not 爱国主义 from 爱国 主义, not 时间领主 from 时间 领主 (→ `(领主 :mod (时间))`).
      - Exception, gold: 总括 而言 → one node `总括而言`.
    - Never split a single token: 第一夫人 is one node (not 夫人 with have-degree-91 for 第一).
      - Exception, gold: 这时 → `(时 :mod (这))`. 此时 stays one node.
  - A named person is `individual-person`. `person` is only for 我们/我/你, for 他们, and for a counted, unnamed "人" in a list (遇难者 中 1 人 … → `(person :quant 1 …)`).
- **Modal triples. This is the most frequent error, in every document:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person variable first.
    - In the TV-episode document, both runs wrote dozens of triples like `(s10c :full-affirmative s10f)`, `(s11a :unspecified s11b)`, `(s10g :full-affirmative s10f)` and `(s54p :full-affirmative s54t)`. All of these are wrong. The gold has `(author :full-affirmative X)` for every one of them.
  - **Never use `:unspecified`.** The complements of 试图, 企图, 打算, 协助, 令, 要求, 诱使, 决定, 利用, 计划 and the purposes all take `(author :full-affirmative X)`.
  - The gold writes `(author :full-affirmative X)` even for:
    - the content of 宣布, 指出, 称, 指, 认为, 表示, 坚持, 写道, 写下, 告知, 深信 and 报告, also when a character in a plot says or thinks it, and also when the author presents it as fact;
    - the complements of 须, 要求, 计划, 允许, 申请, 致力于, 开始, 希望, 呼吁, and of purposes.
  - A future event announced inside reported content (告诉 X 戴立克 将会 发动 袭击) → `(author :partial-affirmative 发动-01)`.
  - **Rumour and second-hand reports → `(author :partial-affirmative X)` for the reported events:**
    - the content of X 引用 报导 , 据传, 传, 据 X 报导, 据 照片 显示, and a dubious source's 称/声称;
    - this applies to every event inside that content, including relative clauses and purposes;
    - the reporting verbs themselves (引用-01, 报导-01) stay `full-affirmative`.
  - **Every event node gets a modal triple**, not only the main verbs. This includes events in relative clauses (收费-01, 播放-01, 颁发-01, 演奏-01, 提供-01, 竞赛-01, 有关-01), purposes and complements. The gold has one triple per event.
  - An event with `:polarity -` takes `(author :full-negative X)`.
  - **不太 / 不 太 + verb (他 不 太 满意 这集) → no `:polarity -` and no 太 node: `(author :partial-negative 满意-01)`.** 不太可能 → `neutral-negative`. 无法/难以 → `partial-negative`.
  - 能/可以/可/可能/似乎 → `neutral-affirmative`. Write no `:mod (可)` node: 冠军 设计师 可 得到 X → `(author :neutral-affirmative 得到-01)`, and the same for the 获得 joined to it.
    - 可 追溯, 可 于 全国 … 接收 and 可 清楚 地 看到 are neutral-affirmative.
    - The gold once wrote 认为 可 通过 谈判 化解 as `(可-02 :ARG0 (化解-01 …))`.
    - 可能 is a modal, not a predicate node over its clause: 幕后 的 操作者 可能 是 民主党 → `(identity-91 …)` with `(author :neutral-affirmative identity-91)`. Never write 可能-01.
- **`:quote` (from the content to the reporting event): default to none.**
  - Use it only in report-heavy texts that retell what papers claimed (the tabloid document: 报导, 宣称, 指, 称, 声称). There it points to the speech verb itself (报导-01, 宣称-01, 指-02, 称-02), never to 引用-01.
  - Also use it for a direct quotation in “ ” after 写道 or 说: 临时 裁决 中 写道 ： “ A ， 而是 B ” → `(写道-01 :ARG1 (and-but :op1 A :op2 B :quote s9x) :ARG2 (裁决-01 :mod (临时)))`.
  - The biography, reality-show, Gaza and TV-episode gold had no `:quote` at all, even for 称, 认为, 指, 表示, 告诉, 直言 and 写下 “ … ”. Both runs added `:quote` in the TV-episode document; it was all wrong. There the content is just a numbered argument (写下 感慨 ： “ … ” → `(感慨 :ARG1-of (identity-91 :ARG2 content))`).
- **Coreference:**
  - Link the document's main topic entity across sentences, including 该台, 该刊, 该 周报, 该 X, 本季, 这集, 其 and pronouns that refer to it. In a biography, chain every mention of the person (name, 他, implicit subjects) from sentence to sentence. The gold of the TV-station and archway documents linked the station or archway in almost every sentence, often each mention to the first one: `(s1x :same-entity s3x8)`.
    - Season summary: the show in sentence 1 = every later 本季; chain the 设计师 group, the 评审们, recurring named people (海蒂·克隆, 提姆·冈恩, Michelle), the magazine, the sponsors and the cities from sentence to sentence.
    - Plot summary: chain every character (博士, 琼斯, 格拉斯, the 戴立克 group and the pronouns 他们/他 for them), the recurring places and objects (帝国大厦, 胡佛 村, 接收器, 天台), and 这集 = the episode named in sentence 1.
    - Also link recurring secondary referents: the source paper (大纪元 时报) from report to report, NASA, the photo, the airplane, 柯林顿, a news item and its later 该 新闻/此 新闻.
  - Link repeated events: 申请 … 申请 获批 → `:same-event`; 改组 … 改组 后 → `:same-event`; 通过 (a law) … 宣布 通过 → `:same-event`; 为此 / 此 → `:same-event` with the event it refers to.
  - Skip incidental entities that recur only by name. A general class → a specific member of it → `:subset-of`.
  - **Never link a node to itself and never link inside one sentence.** Run 2 again wrote `(s7g :same-entity s7g)` and `(s39p :same-entity s39p)`.
  - Never link name nodes, and never link adverbs or modifiers (run 2 wrote `(同样 :subset-of 本季)`).
  - In a short news report with few repeated referents (Gaza), keep it to about 8 triples.
- **Times and dates:**
  - Clock times go inside a date-entity: `(date-entity :time (h19m30))`.
    - An evening time is written on the 24-hour clock: 当晚 11 : 30 → `h23m30`.
    - A weekday goes into the same date-entity: 星期六 11 : 40 → `(date-entity :weekday (星期六) :time (h23m40))`. Several times → `and` of date-entities.
    - 每晚 7 : 30 → `:frequency (rate-entity-91 :ARG2 (date-entity :time (h19m30)))`.
  - Weekday and part of the day go into one date-entity: 星期五 下午 → `(date-entity :weekday (星期五) :dayperiod (下午))`; 4 月 1 日 晚 → `(date-entity :year 2024 :month 4 :day 1 :dayperiod (晚))`.
  - 同年 秋季 → `(date-entity :year 2001 :season (秋季))`, with the year filled in. Use the same way for 同年 + month.
  - **Historical periods → `:era`:**
    - 中国 古代 → `:era (古代 :place (country "中国"))`; 在 清代 → `:era (清代)`; 在 封建 时代 → `:era (时代 :mod (封建))`; 民国 十三 年 十一 月 → `:era (民国 :year (十三) :month (十一))`.
    - 二战 时期 → `(date-entity :era (二战时期))` or `:era (二战)`.
    - 大 萧条 的 纽约市 → `(city "纽约市" :temporal (date-entity :era (大萧条)))`. 以 大 萧条 为 时代背景 → `(为-02 :ARG1 (背景 :mod (时代)) :ARG2 (date-entity :era (大萧条)))`.
    - A named period that is an event: 文化 大革命 时期 → `(时期 :temporal-of (event :name (name "文化" "大革命")))`.
  - 当晚 → `:temporal (当晚)`. 当地 时间 → `:timezone (时间 :mod (当地))`.
  - **X 前/后 N 天/小时 (N days before or after X)** → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`. Never write `前 :op1 X :duration N`. 数天 后 → `(后 :op1 (temporal-quantity :quant (数) :unit (天)))`. 十多分钟 后 → `(后 :op1 (temporal-quantity :quant (十多) :unit (分钟)))`.
  - 事发 → `事发-01`, never 发生-01 with a 事 node.
  - 此后 → `(后 :op1 (此))`.
  - Keep 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 翌年, 早前, 去年, 今年, 近年, 近年来, 近期, 从小, 从此 and 过去 as word nodes.
  - Before/after and limits:
    - X 后 → `(后 :op1 X)`; the gold also wrote `:temporal (X-event :mod (后))`, and a "X 之后 ， Y" at the start of a sentence as `consecutive`.
    - X 前 → `(前 :op1 X)`; X 之前/以前 → `(之前/以前 :op1 X)`: keep the word as written. 25 年前 → `(前 :op1 (temporal-quantity :quant 25 :unit (年)))`.
    - 直到 X → `(直至/直到 :op1 X)`, as written.
    - 截至 date → `(截至 :op1 date)`. But 至 2007 年 meaning "by 2007" was a plain `:temporal (date-entity :year 2007)`.
  - 由 X 起 (from X on) → `:range (起 :op1 X)`. 在 四个月内 → `:range (内 :op1 (temporal-quantity :quant 4 :unit (月)))`.
  - **在 X 时 / 当 X 时**: write X directly as `:temporal X` (在 发表 文章 时 → `:temporal (发表-01 …)`; 在 协助 格拉斯 … 时 → `:temporal (协助-02 …)`), with no 时 node. 2000 年 总统大选 时 → `:temporal` of the election.
  - **在 X 的 同时 , Y → `(have-temporal-91 :ARG1 Y :ARG2 X)`**, never but-91.
  - **A span "X 至 Y 间" → `:duration (间 :op1 X :op2 Y)`; 在 X 至 Y 间 → `:duration (between :op1 X :op2 Y)`.** Write no 至 node inside a span. 小学 三 、 四年级 时 → `:temporal (between :op1 … :op2 …)`.
  - 2022 年 年底 → `(底 :part-of (date-entity :year 2022))`. 1930 年代 → `:era 1930`. 20 世纪 30 年代 → `(date-entity :century 20 :decade 30)`.
  - **A duration written with a unit noun is a temporal-quantity**: 数十 秒钟 → `(temporal-quantity :quant (数十) :unit (秒钟))`; 一天 的 时间 → `(时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))`, never `(时间 :quant 1 :unit (天))`. 短暂 拥有 → `:duration (短暂)`. 只用 了 3 天 → `:duration (temporal-quantity :quant 3 :unit (天) :mod (只))`.
  - **Ages:** 13 岁 的 于海 → `:age (temporal-quantity :quant 13 :unit (岁))`, never a bare `:age 13`. 未满 15 岁 → `(满-02 :ARG0 person :ARG1 (temporal-quantity :quant 15 :unit (岁)) :polarity -)`.
  - Frequency: 每天 两次 → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`. A plain 每天 → `:frequency (每天)`. 救 了 X 一把 → `:frequency (rate-entity-91 :ARG1 1)`.
  - **N 次 on one event (连续 3 次 空袭) → `:frequency 3` on the event**, with `:manner (连续)`.
  - Ordinals:
    - The Nth occurrence (第三次 袭击, 第 2 次 机会) → `:ord (ordinal-entity :value 3 :unit (次))`.
    - First times and batches: 首批 返校生 → `(返校生 :unit (批 :ord (首)))`. An event done 首次/初次 → `:ord (ordinal-entity :value 1 :unit (次))`. 首名 人类 → `(人类 :ord (ordinal-entity :value 1 :unit (名)))`. 首任 主席 → `(主席 :mod (首任))`.
    - 名列 第 7 → `(名列-01 :ARG1 (ordinal-entity :value 7))`.
  - **Seasons and "the last one":**
    - 天桥 骄子 第十一季 → `(show :name (name "天桥" "骄子") :ord (ordinal-entity :value 11 :unit (季)))`. The ordinal is never a name op.
    - 本季 最后 一场 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`. Never `have-degree-91` with 后/最 for 最后.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.**
  - Use `-00` only when the lookup says "Not in PropBank", or when the gold list below gives `-00`.
  - **The gold list overrides the lookup.** Both runs wrote 制伏-01 and 诱使-01 although 制伏-00 and 诱使-00 are on the list, and earlier runs wrote 接触-01 although 接触-00 is on it.
  - Do not swap in a longer, shorter or different word:
    - 成 → 成-01 (not 成为-01); 当上 → 当上-01 (not 成为-01).
    - 到 → 到-01 (not 来到-01); 走到 → 走到-01 (not 来到-01 with 走).
    - 意识 到 → 意识-01; 企图 → 企图-01 (not 试图); 首播 → 首播-01 (not 播放-01 with an ordinal).
    - 置于 → 置-01; 摄得 → 摄-00; 身染 → 染-02 (ARG1 the disease); 送 进 → 送进-01.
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
    - 作为-02 (ARG0 the thing, ARG1 the role): 将 粮食 作为 武器 → `(作为-02 :ARG0 (粮食) :ARG1 (武器))`. Use 作为-01 for 以 X 作为 Y: `(作为-01 :ARG1 X :ARG2 Y :purpose (设计-01 …))`.
    - 位于 as a relative modifier → `(Y :ARG0-of (位于-01 :ARG1 place))` (位于 卡迪夫 的 布特 公园).
    - **设/设于 (set up, located at) → `设-01` (ARG1 the thing, ARG3 the place)**: 总部 设于 列治文 → `(设-01 :ARG1 (总部) :ARG3 (city …))`. **设在 → `设在-01` (ARG0 the agent, ARG1 the thing, ARG2 the place)**: 把 背景 设在 酒吧 内 → `(设在-01 :ARG0 雷娜 :ARG1 (背景) :ARG2 (内 :op1 (酒吧)))`. Use 设有-01 only when 设有 is written. 不设 X 版 → 设-01 with `:polarity -`.
    - 售予 → `售-01` (ARG0 the seller, ARG1 the thing, ARG2 the buyer).
    - 批予 → `(批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient))`.
    - 启播 (not in PropBank) → `(启-01 :ARG1 (播-01))`.
    - 放 上 → 放上-01. 放到 → 放到-01. 掉 往 / 调往 → 调往-01 (ARG1 the thing, ARG2 the destination).
    - 无意 X → `(无意-01 :ARG0 agent :ARG1 X)`, not X with `:polarity -`.
    - 告吹-00 and 考查-00 (gold).
    - 收费 as a modifier is an event: 收费 电视台 → `(电视台 :mod (收费-01))`. Likewise 竞赛 节目 → `(节目 :mod (竞赛-01))`.
    - 诉-00, 相隔-00, 隔-00, 穿着-00, 葬-00 (gold).
    - TV-episode gold:
      - 指 (claim) → 指-02.
      - 吸引 X 收看 → `(吸引-02 :ARG0 show :ARG1 (人 :quant 6970000) :ARG2 (收看-01))`.
      - 阻止 X 的 阴谋 → 阻止-02.
      - 要求 演员 戴上 → 要求-01 (ARG0, ARG1 the person asked, ARG2 the action); never 要求-02.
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
    - Tabloid gold:
      - 指 (claim) → 指-02 (never 指-01 for a claim).
      - 称 (claim) → 称-02 (称-01 is naming).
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
  - **Event nouns that have an entry are events, with an aspect:** 空袭-01, 袭击-01, 援助-01, 救援-01, 行动-01, 裁决-01, 分析-01, 道歉-01, 调查-01, 改革-01, 广播-01, 专访-01, 报导-01, 呼唤-01, 诅咒-01. Do not write them as bare entity nouns.
    - Exception: the biography gold kept 体检, 政审, 通知 and 考核 as plain nouns when they are objects (通过 体检 → `:ARG1 (体检)`). The TV-episode gold also kept 评价, 袭击 (一场 袭击) and 指令 as plain nouns.
  - Light verb 进行 + an event noun → the event noun is the predicate: 进行 改革 → `(改革-01 :ARG1 company)`; 进行 过 秘密 检查 → `(检查-01 … :manner (秘密))`. Never write a 进行-01 head. Exception: 挑战赛 以 队制 形式 进行 → `进行-04` (aspect performance).
  - Progressive 正/正在 → no node; give the event `:aspect activity`.
  - **A four-character idiom is one predicate:** 不战而降-01, 行之有效-01, 脱颖而出-01 (ARG1 the contest: 在 考核 中 脱颖而出 → `:ARG1 (考核)`), 全军覆没-01, 硕果仅存-01 (硕果仅存 的 一台 → `(台 :quant 1 :ARG0-of (硕果仅存-01))`), 退而求其次-01, 大打折扣-01, 幸免于难-01, 舍身取命-00 (written 舍身 取命), 格格不入-01, 前所未有 (as a modifier).
    - **不 敌 → 不敌-01**, never 敌-01 with `:polarity -`.
    - Idiom adjectives used as attributes (荒诞不经 的 内容) → `:mod (荒诞不经)`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 运回-01, 走到-01, 带到-01, 逃到-01, 掳走-01.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 接触, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉.
  - When a compound has no entry, use its verb part: 获批 → `批-01`; 跌至 → `跌-01`; 轻触 → `(触-01 :manner (轻))`.
- **Serial verbs: a motion or means verb followed by a second verb is the head, and the second verb is its `:purpose`. Do not drop the first verb.**
  - 到 山东 招生 → `(到-01 :ARG0 X :ARG1 (province "山东") :purpose (招生-01 :ARG0 X))`.
  - 赴 国外 担任 评委 → `(赴-01 :ARG1 (国外) :purpose (担任-01 …))`.
  - 带队 在 … 演出 → `(带队-01 :purpose (演出-01 :place …))`.
  - 利用 别人 休息 的 时间 练习 X → `(利用-01 :ARG1 (时间 …) :purpose (练习-01 …))`.
  - 运用 X 的 预算 设计 Y → `(运用-01 :ARG1 (预算 …) :purpose (设计-01 …))`.
  - 前往 X 汲取 灵感 设计 Y → `(前往-01 :purpose (and (汲取-01 …) (设计-01 …)))`.
  - 进入 白宫 引诱 布什 → `(进入-01 :ARG1 building :purpose (引诱-01 …))`.
  - 为 国歌 立法 → `(立法-01 :affectee (国歌))`.
  - 派出 X 试图 杀掉 Y → `(派出-01 :ARG1 X :ARG1 (试图-01 :ARG0 X :ARG1 (杀掉-01 …)))` in the gold; keep 试图.
- **Names:** every token of the name, and every punctuation mark inside it, is its own `:opN`. Never merge tokens (红 新月 会 → `"红" "新月" "会"`, not "新月会"; 美丽 佳人 杂志 → `"美丽" "佳人" "杂志"`).
  - The middle dot is its own op when it is a separate token: 何塞 · 安德烈斯 → `"何塞" "·" "安德烈斯"`. A name written as one token (海蒂·克隆) stays one op.
  - Quotation marks “ ” and 「 」 around an ordinary name are not ops.
    - **Exception: a quoted article headline after 一篇/新闻 is a `publication` whose name is every token, the 「 」 included.** Do not analyse the headline's content: 一篇 「 苏联 复制 一万个 希特勒 」 → `(publication :name (name "「" "苏联" "复制" "一万个" "希特勒" "」") :quant 1 :unit (篇))`.
    - 该刊 的 一篇 新闻 「 … 」 → `(新闻 :ARG1-of (identity-91 :ARG2 (publication …)))`.
  - Book-title marks 《 》:
    - Drop them by default: TV episodes, series, books, films, review media and newspapers in a biography (《 IGN 》 → `"IGN"`; 《 影音 俱乐部 》 → `"影音" "俱乐部"`; 《 解放军报 》 → `"解放军报"`).
    - Keep them only in the tabloid-type text about newspapers (《 世界 新闻 周报 》 → `"《" "世界" "新闻" "周报" "》"`) and in the earlier lists of game and TV-program names.
  - A title right after a surname and used as the name is part of the name: 三井 镇长 → `"三井" "镇长"`; 葛培理 牧师 → `"葛培理" "牧师"`.
  - An organization preceded by its places is one name: 中华 人民 共和国 湖南省 衡阳县 文物局 → `(government-organization :name (name "中华" "人民" "共和国" "湖南省" "衡阳县" "文物局"))`.
    - So is an organization with its sub-body: 全国 人大 常委会, 全国 人民 代表 大会 常务 委员会, 中国 音乐家 协会 管乐 学会.
    - So is a learned society: 俄罗斯 应用 飞碟学 学会 → `(academic-organization :name (name "俄罗斯" "应用" "飞碟学" "学会"))`.
    - An ordinal before it (第十二届) is `:ord` on the organization, not part of the name.
  - An award or title with an ordinal: “ 第四届 北京 十大 杰出 青年 ” → `(award :name (name "北京" "十大" "杰出" "青年") :ord (ordinal-entity :value 4 :unit (届)))`.
  - A descriptive title that is not a fixed name stays words: 2009 中国 音乐 年度 人物 → `(人物 :mod (年度) :topic (音乐) :place (country "中国") :temporal (date-entity :year 2009))`; “ 德艺双馨 的 名师 名家 ” → `(and (名师 :mod X) (名家 :mod X))`.
  - **A place inside a place, each written as its own name (X省 Y 地区 的 Z), nests with `:part-of`**: `(city "列治文" :part-of (local-region "大" "温哥华" "地区" :part-of (province "卑诗省")))`; `(district "大甲区" :part-of (city "台中市"))`.
    - An earlier gold wrote 花莲 县 秀林 乡 as one name of type county; both are accepted.
    - The biography gold wrote 山东 日照 as `(city "日照" :place (province "山东"))`.
  - 全 台 → `(region :name (name "全" "台"))`.
  - A title used as 以 《 X 》 为题 was analysed as words in the gold: `(题 :ARG0-of (为-01 :ARG1 …))`.
  - A name followed by its generic head noun: the head noun is an op (Mac 电脑, M2 处理器, 哈伯 望远镜 → `(product :name (name "哈伯" "望远镜"))`, 百老汇 剧院 → `(theater :name (name "百老汇" "剧院"))`). 一辆 2013年 型 Lexus GS 汽车 → `(vehicle :name (name "Lexus" "GS" "汽车") :mod (型 :temporal (date-entity :year 2013)) :quant 1 :unit (辆))`.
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
  - TV stations and companies (城市 电视, 新 时代 集团, BBC One, IGN) → company. TV channels and programs (城市 2 高清 台, 《 在 加 学 英语 》) → `broadcast-program`; a single news show, a TV series or episode, or a reality show was written `show`. A named performance or exhibition (展演) → `show`.
  - A genre description of a show: 英国 科幻 电视剧 《 异世 奇人 》 → `(show "异世" "奇人" :ARG1-of (identity-91 :ARG2 (电视剧 :topic (科幻) :place (country "英国"))))`.
  - Fictional peoples (戴 立克) → `ethnic-group` with name "戴" "立克". 戴 立克 人 → `(人 :mod (ethnic-group …))`. The time machine TARDIS → `ship`.
  - **News media are `newspaper`: papers, and also news websites and news TV as sources (新华网, 凤凰网, 环球网, 新浪网, 新唐人 电视, 中央 电视台 网站 → one name `"中央" "电视台" "网站"`). Never company.** A described paper (娱乐 报纸 《 影音 俱乐部 》) → `(newspaper "影音" "俱乐部" :ARG1-of (identity-91 :ARG2 (报纸 :mod (娱乐))))`.
  - Teams in a competition (梦之队, 保持真我队) → `organization`, never social-group. A member: `(队员 :part-of (organization "保持真我队"))`; 梦之队 的 设计师 → `(设计师 :part (organization "梦之队"))`.
  - **世界 中央 厨房, 联合国 and its agencies (联合国 国际法院, UNRWA, OCHA) → `international-organization`.**
  - Other NGOs (红 新月 会, 啤令猫) and associations, societies and federations (中国 音乐家 协会, 全国 文联, 学会) → `organization`; academies and learned societies (俄罗斯 科学院) → `academic-organization`.
  - Schools: 大学/学院 (北京 大学, 中央 音乐 学院) → `university` (school also occurred). A 美术馆 → `museum`.
  - **加沙 and 加沙 地带 → `local-region`**, never `location`. 温哥华 地区, 大 温哥华 地区 → local-region. 加东/加西 → country-region.
  - Cities and regions:
    - 香港, 深圳, 广州, 宁波, 拉法, 温哥华, 成都, 日照, 高密, 纽约, 纽约市, 巴格达, 卡迪夫 → `city`.
    - A named quarter or shanty town in a city (胡佛 村) → `city-district`, never human-settlement.
    - 台湾 and 中国 大陆 → `country-region`. 前 苏联 → `(country-region :name (name "前" "苏联"))`.
    - Provinces: 广东, 卑诗省, 湖南省, 山东 → `province`. 夏威夷 → `state`.
    - 欧洲 → `continent`. 中东 → `world-region`. 地球, 火星, 月球 → `planet` (地球 人 → `(人 :mod (planet "地球"))`).
    - Parks (中央公园, 布特 公园) → `park`; 帝国大厦 → `building`; 自由 神像 → `work-of-art`.
  - **A nationality: X 籍 → `(nationality :name X)`.** 美加 籍 → `(and (nationality "美国") (nationality "加拿大"))`. 双重 国籍 of 美国 和 加拿大 → nationality nodes. As a modifier of a noun, a country is `:place` or `:mod (country …)`; 中国 故事 → `(故事 :topic (country "中国"))`. 犹太人 → `(人 :mod (ethnic-group "犹太"))`.
  - **Armed forces:**
    - 哈马斯, 以色列 国防军 and 英国 皇家 海军 陆战队 → `armed-organization`. 以色列 国防军 → `(armed-organization :name (name "国防军") :possessor-of (country "以色列"))`.
    - **解放军, 解放军 军乐团, 中国 人民 解放军 军乐团, 美国 空军 (one name "美国" "空军"), 美军 → `armed-organization`** (never social-group or military). A department of it: 解放军 总 政治部 → `(政治部 :mod (总) :part (armed-organization "解放军"))`.
    - 以军 → `(军队 :possessor-of (country :name (name "以色列")))`, never a bare 以军 node or a name "以军".
    - Myanmar armies (缅军, 缅甸 国防军, 人民 防卫军) → `military`.
    - 纳粹 → `political-party`.
  - **A named war or operation → `war`** (以色列 — 哈马斯 战争, 1027 行动). The operation launched by one side (阿克萨 洪水 行动) was `event`. 2000 年 总统大选 → `(event :name (name "2000" "年" "总统大选"))`.
  - Government bodies:
    - 国会, 政府, 港府, 政务司, 医管局, 铸币局, CRTC, 礼部, NASA, 国务院, 全国 人大 常委会 and 白宫 (building) are government bodies. 全国 政协 → political-organization or government-organization (both occurred).
    - 中国 政府 → `(government-organization :name (name "政府") :mod (country "中国"))`.
    - 美国 白宫 → `(building :name (name "白宫") :place (country "美国"))`.
    - A plain 当局/政府/教育部 without a fuller name stays a word node.
  - City offices: 广州 市 教育局 → `(教育局 :place (city "广州" "市"))`.
  - Religion and publications: 梵蒂冈 → country. 天主教 → religious-organization. 天文台 → organization. 维基 新闻, 厦门 晚报, 解放军报 and 中国 艺术 报 → newspaper; 音乐 周报, 美丽佳人 and DVD Talk → magazine.
    - An issue of a magazine: 2013 年 5 月 号 美丽佳人 美国版 的 封面 → `(封面 :part (magazine :name (name "美丽佳人" "美国版") :time (date-entity :year 2013 :month 5)))`.
  - Companies (苹果, Meta, 英特尔, 微软, Google, 惠普公司, 欧莱雅, 美国 媒体 公司) → company. Devices → product. Diseases (艾滋) → `disease`.
  - Video game → `game`; film or statue → `work-of-art`; ship or TARDIS → `ship`.
  - Universities → `university`; stadiums → `sports-facility`; roads → `road`; shopping centres → `building`; 台铁 北回线 → `railway-line`; a named earthquake → `earthquake`; festivals and camps (军乐 节, 管乐 夏令营) → `festival`; DSE → `event`; a law (国歌法) → `law`.
  - **Geographic coordinates** → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)` as `:place` of the event.
- **Persons, roles and pronouns:**
  - **An office, post or membership: the role noun with `:ARG3-of (have-org-role-92 :ARG2 organization)`; with a named holder, `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`.**
    - Never link a post to its organization with `:part-of`, `:place` or `:mod`, and never use identity-91 for an office. The runs did this in every sentence of the biography, and again in the tabloid (美国 前 总统 柯林顿).
    - The biography, reality-show, tabloid and TV-episode gold wrote the concept as `have-org-role-91`, with the same ARG2 (organization) and ARG3 (title). Earlier gold wrote -92. Either name is accepted; the structure is what counts.
    - A critic of a publication: 《 IGN 》 的 X → `(X :ARG1-of (have-org-role-91 :ARG2 (company "IGN")))`.
    - Heads of state and officials: 美国 前 总统 柯林顿 → `(individual-person "柯林顿" :ARG1-of (have-org-role-91 :ARG2 (country "美国") :ARG3 (总统 :mod (前))))`; the same for 伊拉克 前 总统 萨达姆 and 美国 总统 布什.
    - Without a stated organization: 教宗 X → `:ARG1-of (have-org-role-91 :ARG3 (教宗))`; 已故 → `:ARG0-of (故-01)`. 创始人 X → `:ARG1-of (have-org-role-91 :ARG3 (人 :ARG0-of (创始-00)))`.
    - 第一夫人 X → `:ARG1-of (have-rel-role-91 :ARG3 (第一夫人 :mod (前) :place (country "美国")))`.
    - 该刊 编辑 → `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`; 其 编辑 → `(编辑 :possessor <paper variable>)`.
    - A list of posts in one organization shares one node: 任 解放军 军乐团 演奏员 、 指挥 、 副 团长 → `(and (演奏员 :ARG3-of (h / have-org-role-92 :ARG2 (armed-organization …))) (指挥 :ARG3-of h) (团长 :mod (副) :ARG3-of h))`.
    - 第十一届 、 十二届 全国 政协 委员 → `(委员 :ARG3-of (have-org-role-92 :ARG2 (political-organization "全国" "政协" :ord (and (ordinal-entity :value 11 :unit (届)) (ordinal-entity :value 12 :unit (届))))))`.
    - Without a named holder: 联合国 国际法院 法官 → `(法官 :ARG3-of (have-org-role-92 :ARG2 (international-organization "联合国" "国际法院")))`. 联合国 观察员 and 美丽佳人 高级 时尚 编辑 are annotated the same way.
    - With a named holder: 天主教 教宗 方济各 → `(individual-person "方济各" :ARG1-of (have-org-role-92 :ARG2 (religious-organization "天主教") :ARG3 (教宗)))`.
    - A member: 哈马斯 武装 成员 → `(成员 :mod (武装-01) :ARG1-of (have-org-role-92 :ARG2 (哈马斯)))`.
    - 军旅 指挥家 → `(指挥家 :ARG3-of (have-org-role-92 :ARG2 (军旅)))`.
    - Holding, taking up or keeping a post (任, 担任, 现任, 出任, 连任) → `:aspect state`.
  - A professional description of a named person (著名 厨师 和 餐馆 老板 X) → `:ARG1-of (have-role-91 :ARG3 (and (厨师) (老板 :possessor (餐馆)) :mod (著名)))`.
  - Other descriptions go through identity-91:
    - 真凶 X → `(X :ARG1-of (identity-91 :ARG2 (真凶)))`; 人道主义 组织 世界 中央 厨房 → identity-91 to `(组织 :mod (人道主义))`; 超级 名模 海蒂·克隆 → identity-91 to `(名模 :mod (超级))`; 一位 美国 天文 学家 X → identity-91; 导演 X, 富商 X, 神秘 女子 X → identity-91.
    - A short noun before a name (寡妇 X) may also be `:mod (寡妇)`.
    - A biography's opening appositions (于海 ， 山东 日照 人 ， … 指挥家 ， …) → an `and` of identity-91.
  - Kinship and personal relations → `have-rel-role-92`: `(X :ARG1-of (have-rel-role-92 :ARG2 (Y) :ARG3 (父)))`. A plain 他 的 弟兄 → `(弟兄 :possessor X)`. 母公司 X → `(X :ARG1-of (identity-91 :ARG2 (公司 :mod (母))))`.
  - Pronouns:
    - **他/她 for a human (in the biography, every 他 = 于海) → `(individual-person :refer-person 3rd :refer-number singular)`.** 他们 → plural. 我们 → `(person :refer-person 1st :refer-number plural)`. Non-human 它/之/此/其/为此 → `thing`.
    - 他们 4 人 → `(人 :quant 4 :ARG1-of (identity-91 :ARG2 (person :refer-person 3rd :refer-number plural)))`.
    - **A pronoun whose referent is named in the same sentence is that referent's variable. Both runs broke this again.**
      - 主持人 为 海蒂·克隆 ， 她 会 … 担任 评审 → 担任-01 `:ARG0` is the 海蒂·克隆 variable, with no new person node.
      - 格拉斯 称 … 他 感觉 到 … → 感觉-01 `:ARG0` is the 格拉斯 variable.
      - 推举 他 为 首领 → `:ARG1` is the variable of the person just named.
      - 保持真我队 … ， 结果 他们 选择 了 Michelle → `:ARG0` is the team's variable.
      - In 根据 以军 的 说法 ， 他们 得到 情报, 他们 = 以军.
      - 世界 新闻 周报 宣称 他们 的 报导 … ， 他们 的 标语 → the newspaper's variable; 其 内容 , 该 周报 … → the 周报 variable, not `thing`.
      - 凭借 他 的 努力 and 其 优胜 设计 → the possessor or agent is the subject's variable.
    - 该 组织/该 团体 stays `(组织 :mod (该))`. 该台 may be one node (该台). 该刊/该文/该报 → `(刊/文/报 :mod (该))`.
  - A subject that is left out → `(implicit-argument)`. Keep it implicit; do not copy in the name from another sentence.
  - Numbers of people: 两人 → `(人 :quant 2)`; 众人 → `(人 :quant (众))` or one node `众人`.
  - **X 等 人 → `(人 :example (and X (等)))`** (TV-episode gold). An earlier gold used `(人 :ARG2-of (include-91 :ARG1 (and X (等))))`; both are accepted.
  - **"X 中 N 人 为/来自 …" (a breakdown of a group)** → `(include-91 :ARG1 (and (person :quant 1 :ARG0-of (来自-01 …)) …) :ARG2 (遇难者))`.
    - A subgroup (其中 两名 …) → `:ARG2-of (include-91 :ARG1 subgroup)`. A plain 其中 before a noun (其中 许多 内容, 其中 一幕) → `:mod (其中)`; never `:part-of (其中)` and never `:unit (其中)`.
    - 其中 27 人 为 儿童 → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童)))))`.
    - 粤语 、 国语 和 旁遮普语 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and … (等))))`.
    - "X 之一" (被 评为 十大 假 新闻 之一) → `(thing :ARG1-of (include-91 :ARG2 X))`.
    - A list after a colon naming members (时尚之都 ： 伦敦 、 巴黎 …) → `(时尚之都 :ARG1-of (include-91 :ARG2 (and …)))`; X 当中 的 3 款 → include-91.
    - 其中 包括 A 、 B after a noun → `(noun :ARG0-of (包括-01 :ARG1 (and A B)))`.
  - 有 + noun meaning "some" → `:quant (有)` on the noun.
  - **Agent nouns:**
    - Keep a single token whole: 工作者, 幸存者, 遇难者, 援助者, 狙击手, 操作员, 观察员, 上班族, 雇员, 演奏员, 指挥家, 别人, 优胜者, 影评人, 作者, 制作人 (never `者 :ARG0-of 优胜-01`, 胜-01 or 写-01).
    - Split only these two-token phrases and compounds:
      - 工作 人员 → `(人员 :ARG0-of (工作-01))`;
      - 存活 下来 的 人员 → `(人员 :ARG0-of (存活-01))`;
      - 负责人 → `(人 :ARG0-of (负责-01))`;
      - 死者 → `(者 :ARG0-of (死-01))`; 好事者 → `(者 :ARG0-of (好事-00))`; 读者 → `(者 :ARG0-of (读-01))`.
    - 人道 工作者 → `(工作者 :mod (人道))`.
    - 无人机 操作员 → `(操作员 :mod (无人机))`.
- **Compounds of modifier + head:**
  - Split usual ones: 关键词 → `(词 :mod (关键))`; 小游戏 → `(游戏 :mod (小))`; 炸弹 袭击 → `(袭击-01 :instrument (炸弹))`; 恐怖袭击 → `(袭击-01 :mod (恐怖))`; 基因工程 → `(工程 :mod (基因))`.
  - Do not split: 生命条, 名侦探, 本季, 本集, 每队, 时装周, 妻儿, 新币, 铸造量, 坏事, 男女, 首款, 返校生, 性行为, 国家级, 重灾区, 邻国, 山泥, 桌椅, 上班族, 副司长, 站内, 境内, 每小时, 黑雨, 营养不良 (→ 营养不良-01), 大饥荒, 原居国, 水电, 每一辆, 各地, 节孝祠, 定义户, 贞节牌坊, 宣传队, 视唱练耳, 德艺双馨, 会上, 各季, 时尚之都, 创业金, 生死战, 剧中, 人性化, 失败品.
  - **发行量 (circulation) → `(量 :quant-of (发行-01 :ARG1 paper) :ARG1-of (have-quant-91 :ARG2 1200000 :unit (份)))`** with 达到-01/跌-01 as the verb.
  - Recorded split: 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)))))`.
  - 每队 设计师 → `(设计师 :part (每队))`. 两队 设计师 → `(设计师 :part (队 :quant 2))`.
  - Material: 银质 硬币 → `(硬币 :material (银质))`; 五金 素材 → `(素材 :material (五金))`; 皮制 手套 → `(手套 :material (皮制))`.
  - Purpose of equipment: 保护 装备 → `(装备 :purpose (保护-01))`.
  - A subject-matter modifier was often `:topic`: 庆典 活动 → `(活动 :topic (庆典))`, 管乐 大赛 → `:topic (管乐)`, 乐评 界 → `(界 :topic (乐评))`, 毕业 晚会 礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`, 秋装 系列, 香水 发布会, 缝纫 助手, 时尚 编辑, 八卦 小报, 外交 政策, 经费 的 问题.
  - Coordinated attributes of one noun (正规 和 紧张 的 阶段; 入侵 和 杀戮 的 惯性) → two `:mod` on the noun, with no `and` node. 男 、 女 侍应 服 → two nodes `(侍应服 :mod (男))`, `(侍应服 :mod (女))`.
  - Parts of a newspaper or a show (纸本, 网络版, 版面, 头版, 内容, 剧本, 初稿): `(纸本 :part-of paper)`, `(剧本 :part-of (show …))`.
- **Stative adjectives that have an entry are events with their subject as `:ARG0`:**
  - Words: 奇怪-01, 真实-01, 不同-01, 特殊-01, 严重-01, 有限-01, 大-01, 低-01, 突然-01, 精良-01, 强大-01, 必要-01, 安全-01, 朴实-01, 大方-01, 适度-01, 严谨-01, 荒唐-01, 荒谬-01, 可笑-01, 著名-01, 众多-01, 不足-01. 路线 安全 → `(安全-01 :ARG0 (路线))`.
  - Use `have-mod-91` only for words the lookup does not find:
    - 版本 不 统一 → `(have-mod-91 :ARG0 (版本) :ARG1 (统一) :polarity -)`;
    - 两队 人数 不均 → `(have-mod-91 :ARG0 (人数 :part (队 :quant 2)) :ARG2 (不均))`;
    - 内容 荒诞不经 → `(have-mod-91 :ARG1 (内容) :ARG2 (荒诞不经))`;
    - 态度 偏软 → `(have-mod-91 :ARG0 (态度) :ARG1 (软 :mod (偏)))`.
  - Attributive adjectives before a noun (富有 的 人家, 显赫 地位, 有名 的 牌坊, 统一 标准, 剩下 的 时间, 奇怪 的 新闻, 狰狞 的 脸庞, 特别 的 接收器, 强劲 的 火力) were plain `:mod (word)` in the gold.
  - Degree words (很, 非常, 十分, 极为, 太, 更, 相当, 过于 + adjective) → `:degree (word)` or `:mod (word)`, also on verbs: 非常 看重 → `(看重-01 :degree (非常))`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`.
    - Exception: 最后 一 X is an ordinal (see Times).
    - 最富 创意 → `(have-degree-91 :ARG2 (富-01 :ARG1 (创意)) :ARG3 (最))`.
    - 其中 最 著名 的 → `(著名-01 :ARG0 X :ARG2-of (have-degree-91 :ARG3 (最)) :mod (其中))`.
  - 创下 新高 → have-degree-91 on the quantity, with no 创下 node.
  - Emphatic 更 on a verb (更 被 直接 命中) → `:mode expressive` on the verb.
- **Reported speech:**
  - The content of 称/表示/指出/认为/宣布/说/写道/报导/坚持/宣称/指/声称/直言/告诉 is ARG1 of the reporting verb.
  - **X 引用 报导 ， content → `(引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 content))`.** Keep the 引用-01 root, even when 形容 follows (形容 is then on 报导-01). The gold also wrote `(and (引用-01 :ARG0 X) (报导-01 :ARG0 X :ARG1 content))`.
  - 情报 称 X → `(情报 :ARG1-of (identity-91 :ARG2 X))`.
  - 根据/据 X 的 说法/报告/报道:
    - With a reporting verb (据 观察员 报告 , Y): the reporting verb is the root, `(报告-01 :ARG0 X :ARG1 Y)`.
    - 据 X 所言 → `(言-02 :ARG0 X :ARG1 Y)`. 据 照片 显示 → `(显示-01 :ARG0 (照片) :ARG1 Y)` as the root.
    - With no verb: `:source X` or `:ARG1-of (have-source-91 :ARG2 X)` on the top node.
  - 据传 / 传 → `:mod (据传)` on the event, or `(传-01 :ARG1 event)` when 传 stands alone; never 据传-01 as a root.
  - "X 是 指 Y" → `(identity-91 :ARG1 X :ARG2 Y)`, with no 指 node; 指 的 是 Y after a clause → `(clause :ARG1-of (identity-91 :ARG2 Y))`. 指 meaning "claims" → 指-02.
  - A news item described by its content (看到 … 的 新闻) → `(新闻 :ARG1-of (identity-91 :ARG2 content))`. A headline as 标题 为 X → `(identity-91 :ARG1 (标题 …) :ARG2 X)`.
  - **是否 X → `(truth-value :polarity-of X)`**, never `:polarity umr-unknown`. 如何/为何 → `umr-unknown` (为何 把 X 变成 Y → `(umr-unknown :reason-of (变成-01 …))` or `:reason (umr-unknown)`).
  - 报称 → `(报-01 :ARG1 (称-02 …))`.
- **Discourse connectives:**
  - **因为/由于 X ，所以/于是 Y and X 致使/导致/造成 Y → `(have-cause-91 or have-reason-91 :ARG1 Y :ARG2 X)`.** 故/故此/于是 between two clauses → the same. 深信 X ， 于是 Y → `(have-reason-91 :ARG1 Y :ARG2 深信-01)`. 使得/令 Y after a clause → `(X :cause-of Y)` or have-reason-91.
    - Write no 致使 node and no 于是 node.
    - Keep 导致-01 only inside a relative clause (因为 … 而 导致 的 意外), or when 导致 is the verb after 由于 X (由于 X ， 有时 会 导致 Y → `(have-reason-91 :ARG1 (导致-01 :ARG1 Y) :ARG2 X)`).
    - In 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选, the gold wrote `(have-reason-91 :ARG1 (入选-01 :polarity -) :ARG2 (exist-91 … :reason (咳嗽-01)))`, with no 导致 node.
  - A bare 因此/因而 or 有见于 X → `(have-reason-91 :ARG1 result :ARG2 cause)`, with no 有见于 node. "X ，所以 必须 Y" inside reported content → have-reason-91 too.
  - **原来 ， X (explaining what came before) → `(have-reason-91 :ARG1 (implicit-predicate) :ARG2 X)`.**
  - 考虑 到 X → `:reason (考虑-01 :ARG1 X)` on the main event.
  - 鉴于 X (的 关系) → `:reason X` on the clause it explains, or `:ARG1-of (have-reason-91 :ARG2 X)` on it. Do not make it the root over the whole sentence. A sentence-initial 但 in front of 鉴于 was dropped.
  - **因/因为/由于 X with no 所以 → `(Y :reason X)` or `(Y :cause X)`; not a have-reason-91 root.** 由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 … → `(称为-01 … :reason (内容 :possessor <周报> :mod (荒诞不经)))`. 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`.
  - **but-91: the clause after 但/然而/不过 is `:ARG2`.**
    - A sentence-initial 然而 that is kept → `(but-91 :ARG2 clause)`.
    - "A ， B ， 但 (同时) C" → `(and :op1 A :op2 B :op3 (but-91 :ARG2 C))`. The runs wrapped A and B as ARG1; the gold did not.
    - 虽然/尽管 X ，但/仍 Y → `but-91` too (尽管 当局 认为 … ， 柯林顿 仍 要求 … → `(but-91 :ARG1 要求 :ARG2 认为)`).
    - With 即使 X，还是 Y inside reported content → `(but-91 :ARG1 X :ARG2 Y)`.
    - A sentence-initial 不过/然而 that only links to the previous sentence, with no contrast inside the sentence, was usually dropped: 不过 至 2007 年 … → just the clause.
  - 然而 at the start of a sentence that has 因此 inside it: the gold kept only `have-reason-91` as the root.
  - Contrasting clauses:
    - 而 … 则 between two parallel clauses (遗体 运回 …，而 雇员 则 葬 在 …) → `contrast-91`. The gold also wrote `and-contrast` (而 湖南省 则 至少 有 1 座). Use the same for two contrasting clauses joined by nothing. 另一边 厢 ， X → `(contrast-91 :ARG2 X)`.
    - **Drop 则 itself:** write no `:mod (则)`.
    - A plain clause-linking 而 (而 优胜者 会 获得 …, 而 节目组 并 …) → `and`. 却 → `:mod (却)`.
  - 尽管 X after the main clause, with no 但 → `:concession X`. 即使 elsewhere → `:concession`.
  - 不是 X 而是 Y → `and-but`. 不但 没有 X ， 反 Y / 非但 未能 X ， 反而 Y → `(Y :substitute (X :polarity -))` or separate ops of `and`.
  - 若/如果 X，Y and 只有 X 才 Y → `(have-condition-91 :ARG1 Y :ARG2 X)`. 必须 X 才能 Y → `(Y :condition X)`.
  - 随着 X → `:temporal (随着 :op1 X)`. 恰逢 X → `:temporal (恰逢 :op1 X)`.
  - Purpose and benefit:
    - 为/为了/以便/以 X (purpose) → `:purpose X`. A sentence-initial 为了 X ， Y was written `have-purpose-91` or `have-reason-91 (:ARG1 Y :ARG2 X)` in the tabloid gold. 为此 → `:purpose (thing)` or `:reason (thing)`.
    - 为 X 建/撰写/设计 (for someone) → `:affectee X`.
    - 通过 立法 (by means of) → `:medium (立法-01)`. 通过 谈判 → `:manner (谈判-01)`. 透过 X ， 并 Y → `(Y :purpose-of X)` was the gold.
  - **除了 X 外 , Y → `:subtraction X` on the node it is excepted from (TV-episode gold), or `(subtract-91 :ARG1 Y :ARG2 X)` as the root.**
  - **Sentence-initial 如/例如/比如:**
    - The tabloid gold wrote `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)` as the root.
    - The TV-episode gold wrote `(implicit-argument :example clause)`.
    - Both are accepted; never drop it.
  - Sentence-initial 此外/另外/然后 → `(and :op1 (implicit-predicate) :op2 clause)`. The biography gold sometimes dropped 此外/另外 entirely; both are accepted.
  - **首先/然后/还有 是 X 问题 ， clause (listing problems) → `(exist-91 :ARG1 (问题 :topic (X) :ARG1-of (identity-91 :ARG2 clause)))`**, not an identity-91 with an implicit subject.
  - **`consecutive` vs `and`:**
    - Use `consecutive` when the text marks a sequence (然后/随后/之后/结果/后来/于是/甚至 … 后来). With 结果: `(consecutive :op1 A :op2 (B :mod (结果)))`.
    - **In a story's plot summary the gold also used `consecutive` for successive actions of the narrative (掳走 … ， 并 合成; 改造 … ， 并 推举; 回到 X ， 告诉 …; 派出 …， … 幸免于难; 不敌 … ， 全军覆没 ， … 决定), but `and` for simultaneous or loosely joined clauses.**
    - Use `and` elsewhere: rules of a challenge, encyclopedia entries, histories, biographies, production notes and reviews (来到 纽约 ， 并 被 告知 … ， 而 节目组 … 分为 两队 → `and`; 出生 …，成长 于 …; 创办 …，获 牌照 …，并 启播).
  - 并/且/和/及/、 between nouns → `and`; 或 → `or`. Examples after a noun: 如/例如/等 → `:example (and …)`; the gold kept a final `(等)` op inside that `and`. A list after 题材 有 … 等 → `(题材 :example (and …))` with no exist-91.
  - A main clause "X 受(到) Y 影响" → `(影响-01 :ARG0 Y :ARG1 X)`.
- **Adverbs:**
  - The gold usually drops 并 and 则 in clause links (并 于 …, 并设, 并 担任, 并会, 新闻 并 置于 …). Never write `:mod (则)`; avoid `:mod (并)` (the runs wrote it in almost every sentence; the gold kept it only once or twice).
  - The gold often drops adverbs of this kind: 都, 也, 亦, 还, 还是, 仍, 首先, 随即, 已/已经, 遂, 同时, 完全, 更 (on a motion verb), 不仅, 就, 早, 又, 仅. If you write them, write `:mod (word)`. 曾, 同样, 分别, 竟然, 甚至 and 却 were kept as `:mod (word)` or `:temporal (曾)`. Never make these a `:temporal` or `:manner` of their own.
  - 不料 at the start of a sentence → `:manner (不料)` on the root.
  - Time words with content → `:temporal (word)`: 最终, 最后, 之后, 立刻, 后来, 当时, 此前, 事先, 一直, 终于, 即将, 暂时, 从 (从不), 此时.
  - Manner words → `:manner`: 接连, 亲自, 亲, 一同, 纷纷, 公开, 逐步, 逐渐, 陆续, 精确, 直接, 清楚, 误, 大肆, 轮流, 顺利, 随意, 秘密, 特意, 意外, 严格, 极力, 忽然. 连续 (N 年) → `:mod` or `:frequency`; 先后 → `:mod` or `:temporal`.
  - Frequency words (经常, 有时, 通常, 每天, 多次, 再次, 重复) → `:frequency`.
- **Locatives:**
  - 在 X 上/中/下/内 (a place) → `:place (上/中/下/内 :op1 X)`. **When X is an event or a process (在 行动 中, 过程 中) → `:temporal`**: 在 行动 中 身亡 → `:temporal (行动-01)`; 过程 中 → `:temporal (中 :op1 (过程))`.
  - In a fiction or episode: 在 《 背水一战 》 中 → `:place (show …)` or `:temporal (show …)`; 剧中 → `:place (剧中)`. Never `:topic`.
  - **本次 挑战 / 在 上场 挑战 中, as the setting of a sentence → `:place (挑战 :mod (本次))` on the main event**, never `:temporal` on a participant. 本次 挑战 的 材料 / 优胜者 → `:place` on that noun.
  - A part of a place: 加沙 南部 的 医院 → `(医院 :part (南部 :part (local-region "加沙")))`. 加沙 地带 北部 港口 → `(港口 :part (北部 :part …))`. 帝国大厦 的 实验室/天台 → `(实验室 :place (building …))`.
  - Moving into a vehicle: 移动 到 第二 辆 车 → `(移动-01 :ARG0 people :goal (车 :ord (ordinal-entity :value 2 :unit (辆))))`.
  - **An ordinal with a classifier keeps the classifier as `:unit`**: 第二 辆 → `(ordinal-entity :value 2 :unit (辆))`; 第十二届 → `:unit (届)`; 第二十九次 会议 → `(会议 :ord (ordinal-entity :value 29 :unit (次)))`. A numbered item in brackets (1 台) → `:ord (ordinal-entity :value 1)`.
- **Non-verbal clauses:**
  - "A 是/为 B", apposition and 即 X → `identity-91`. 并非/不是 B → identity-91 with `:polarity -`. "A 是 B 、 是 C" → an `and` of two identity-91.
    - The first sentence of an entry, "X 是 一个 … 节目 ， 在 date 由 美国 首播" → one identity-91 root, with the second clause as a relative on X: `(show :ARG0-of (首播-01 :place (country "美国") :temporal date))`.
    - "X 是 一份 … 小报 ， 以 … 而 闻名" → the same: one identity-91, with `(小报 :ARG1-of (闻名-01 :reason (报导-01 …)))` hanging on B. Never an `and` of two clauses.
    - Purpose as identity: 大部分 的 报导 都 以 博君一笑 为 目的 → `(identity-91 :ARG1 (目的 :purpose-of (报导-01 …)) :ARG2 (博君一笑))`.
  - "X 是 由 A 设计 的 Y" → the verb is the root.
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
    - A plain 被 X verb → the verb with X as its agent (被 老师 分配 → `(分配-01 :ARG0 (老师) …)`). 为 X 所 引用 → `(引用-01 :ARG0 X …)`.
  - A relative clause on a noun is a predicate on that noun: `(地点 :place-of (袭击-01 …))`; `(剧院 :place-of (工作-01 …))`.
- **Quantities and classifiers:** put `:quant` and `:unit` on the counted noun; the measure word is never the head.
  - 7 名 人道 工作者 → `(工作者 :quant 7 :unit (名) :mod (人道))`. 十余所 大学 → `(大学 :quant (十余) :unit (所))`. 一篇 X → `(X :quant 1 :unit (篇))`, never a 篇 head.
  - X 的 一种 → `(X :quant 1 :unit (种))`.
  - Coins and stamps by face value: `(金币 :quant 3 :unit (美元))`. A price or sum of money on its own → monetary-quantity. A sum attached to a noun → identity-91 (十万美元 创业金 → `(创业金 :ARG1-of (identity-91 :ARG2 (monetary-quantity …)))`) or 价值-01 when 价值 is written.
  - **约 N → `(约 :op1 N)`; never 左右 for 约. N 左右 → `(左右 :op1 N)` (2 公里 左右 → `(左右 :op1 (distance-quantity :quant 2 :unit (公里)))`). N 多 → `(多 :op1 N)`. 数百 → `(数 :op1 100)`. 三到 四个 → `(or :op1 3 :op2 4)`.**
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
  - Negation 不/未/没/未有 → the word plus `:polarity -`. 达不到/达 不到 → `(达到-01/达-01 :polarity -)`. 未经 X → `(经-01 :ARG1 X)` with `(author :full-negative 经-01)`.
  - Words with their own entries: 不同-01, 不再-01, 不足-01, 不知-01, 不错-01, 不治身亡-01, 不敌-01, 不解-01. 不足 一天 的 时间 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit (天))))`.
  - Casualties:
    - In casualty lists the persons are `:ARG1`: `(罹难-01 :ARG1 (人 :quant 17))`.
    - 身亡-01 and 死亡-01 take ARG0/ARG1 as the lookup gives them.
    - X 全员 身亡 → `(身亡-01 :ARG0 X)`, with 全员 optional.
  - Weather: 水浸 → `(浸-01 :ARG2 (水))`; 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 五百 年 一 遇 → rate-entity-91 with `:aspect habitual`.
  - TV and games:
    - Episodes: `(集 :ord (ordinal-entity :value 5) :part-of (系列 … :part-of (show …)))`. The TV-episode gold wrote the same chain with `:part`; either is accepted.
    - Scores → `score-entity` or `score-on-scale-91`. Game mechanics → identity-91 and `state`.
    - 本集 为 第十一季 回顾 → `(identity-91 :ARG1 (本集) :ARG2 (回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季)))))`.
- **Demonstratives, quantifiers and possession:**
  - 此/这/该/这场/这次/本次 X → `(X :mod (word))`. 这张/这架 X → `(X :mod (这) :unit (张/架))`. 每个 X → `(X :mod (每个))`. 本季 的 X → `(X :mod (本季))`. 这集 → `(集 :mod (这))`.
  - 所有/许多/大量/部分/任何/一些/更多 X → `:quant` or `:mod (word)`.
  - X 的 Y → `(Y :possessor X)`. The gold often wrote it inverted, as `(Y :possessor-of X)`; either form is accepted. A non-owner X 的 Y (国歌 的 速度, 国歌 的 教育 意识, 冠军 的 头衔, 他们 的 势力) was `:mod X` in the gold.
  - Parts and members:
    - Members of a group are linked with `:part`: 车队 的 工作者 → `(工作者 :part (车队))`.
    - An organization's staff are linked the same way: 世界 中央 厨房 的 工作者 → `(工作者 :part (international-organization …))`; 解放军 军乐团 的 学员 → `(学员 :part (armed-organization …))`.
    - 其余 的 X → `(其余 :part X)`.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`. This includes events of a summarized episode or challenge (得到, 获得, 进行, 争取, 担任 常座 评审, 回顾), and 停刊, 称为, 引用, 发现, 继承, 讲述, 同意 (one decision); the runs often wrote `state` or `process` for them.
  - Ongoing (正在, 正 面临) → `activity`. 继续-01 → `endeavor` or `activity`.
  - States, identity, have-91/exist-91, 须-01/必须-01, 拥有, 深信, 认为, 满意, 喜欢 and holding a post → `state`.
  - Repeated or customary acts → `habitual`:
    - a station's broadcasting, 播放 of programs, 连续 十年 提出 提案, an assigned instrument to play;
    - a paper's 发行/报导/综合 and its other routines;
    - policies;
    - in production notes, the filming (拍摄-01, 取景-01) and someone's regular work (工作-01).
  - **Attempts, plans and inducements (试图, 打算, 计划, 诱使, 令 + a command, 协助) → `endeavor` (试图/企图 also `performance` or `state`; never `activity`). The attempted, planned or future event → `process`** (改造, 合成, 杀掉, 攻击, 发动 in 将会 发动, 化解, 拆走).
- **Temporal triples. `(A :before B)` means B is earlier than A; `(A :after B)` means B is later than A. The reference comes first.**
  - **Every event and every date-entity needs a temporal triple**, including events in relative clauses and purposes.
  - A past event → `(document-creation-time :before X)`.
  - A date → `(document-creation-time :before date)` plus `(date :overlap X)` (or `:contained`). Do not attach the event to document-creation-time directly when a date is written.
  - Present descriptions and general facts → `(document-creation-time :overlap X)`. 目前 … 已经 停刊 → `(document-creation-time :depends-on X)`.
  - Encyclopedia entries, production notes, reviews and season summaries: anchor each sentence's main event to `document-creation-time` with `:before`, and link the other events of the sentence to it. The season-summary gold had no cross-sentence temporal triples.
  - **A story's plot summary: the gold chained the main event of each sentence to the next one, `(previous-main :after next-main)`**, plus the in-sentence links; only the first plot sentence was anchored to document-creation-time.
  - Inside a sentence: "X 后 Y" → `(X :after Y)`. Simultaneous → chain `(e1 :overlap e2)`, `(e2 :overlap e3)`. A purpose or complement event → `(main :overlap sub)`. Reported content → `(报导-01 :before content-event)`.

The practice material is given to you in 11 parts; this is part 10. The current notes already hold what you wrote from the earlier parts.

## Practice document 17 (zh-t0002)

The document, one sentence per line: the sentence number, a tab, its words.

1	2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；
2	演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。
3	当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。
4	现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。
5	大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。
6	这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 的 首起 恐怖 袭击 。
7	警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。
8	死者 包括 袭击者 。
9	西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 岁 以下 的 儿童 。
10	歌手 格兰德 并未 在 事件 中 受伤 。
11	警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。
12	1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪玆伯里 清真寺 礼拜 ， 有 消息 指 他们 的 保安 父亲 是 该 清真寺 的 常客 。
13	但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”
14	阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。
15	2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ 仇恨 面目 ” 。
16	2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。
17	父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。
18	阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。
19	阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。
20	警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 ” 的 人士 。
21	一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。
22	声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。
23	法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。
24	袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。
25	弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。
26	《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。
27	事发 时 大多数 受害者 就 在 袭击者 周围 。
28	袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 。
29	疑似 手动 引爆器 的 小型 装置 也 被 发现 。
30	内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 泄露 表示 愤怒 ， 这 妨碍 了 调查 工作 ， 调查 人员 需要 避免 引起 袭击者 共犯 的 警觉 。
31	她 要求 美方 不 继续 泄露 信息 。
32	情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正 不断 扩大 。
33	BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 无形中 摧毁 了 他们 的 调查 行动 及 受害者 目击者 的 自信 。 白厅 消息 人士 补充 道 ： ‘ 我们 深感 愤怒 ， 这种 行为 绝对 不能 接受 。 ’
34	第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。
35	后来 据 确认 物品 是 遗留 在 现场 的 衣物 。
36	曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。
37	事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。
38	附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。
39	部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。
40	首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。
41	安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。
42	后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。
43	各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。
44	女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。
45	政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林 群体 发动 种族 清洗 的 嫌疑 ， 惹来 非议 。
46	当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 ， 并 在 球场 周边 加强 安全 防护 措施 ， 且 比赛 中 ， 两队 球员 不约而同 地 系上 黑丝带 ， 表达 对此 事件 罹难者 的 哀悼 ；
47	在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 出席 开幕 演出 ， 并 透过 声明 表示 ： 「 对 我们 而言 ， 这 不是 演出 的 时机 。 」
48	而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万 英镑 作为 救助 基金 ， 其 关键字 「 ACITYUNITED 」 （ 团结 之 城 ） 与 相关 图文 衍伸 作品 ， 在 社交 网络 成为 大 话题 。
49	曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 演唱会 ， 虽然 事后 得知 妻儿 安然无恙 ， 不过 因为 该 事件 造成 的 伤亡 ， 球团 对于 有关 家庭 的 相关 问题 并未 表态 后续 的 意见 ， 但 在 事发 当晚 ， 主球场 阿提哈德 球场 就 被 当地 政府 指定 为 紧急 救难 中心 ， 协助 安顿 事件 中 的 伤员 者 。
50	英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 原本 预定 要 进行 的 夺冠 游街 庆祝 活动 取消 ， 并 将 原本 预定 作为 庆祝 的 资源 ， 投入 救助 与 赈灾 行列 ；
51	另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。
52	2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球比赛 。
53	亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」
54	唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。
55	翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。
56	事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。
57	唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。
58	亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。
59	5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 酷玩 乐团 、 小 贾斯汀 、 亚瑟小子 、 奈尔 · 霍兰 、 菲瑞 · 威廉斯 、 黑眼 豆豆 以及 接招 合唱团 ， 所 募得 资金 已 超过 250 万美元 。
60	多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙利 、 印度 、 伊朗 、 以色列 、 日本 、 肯亚 、 马来西亚 、 荷兰 、 挪威 、 巴勒斯坦 、 菲律宾 、 俄罗斯 、 新加坡 、 西班牙 、 瑞典 和 美国 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / 举行-01
    :ARG0 (s1b / individual-person
        :name (s1c / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1d / identity-91
            :ARG2 (s1e / 歌手
                :place (s1f / country
                    :name (s1g / name :op1 "美国")))
            :aspect state))
    :ARG1 (s1h / 演唱会)
    :place (s1i / sports-facility
        :name (s1j / name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))
    :temporal (s1k / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 临近-01
        :ARG0 (s2c / 演唱会)
        :ARG1 (s2d / 尾声)
        :aspect state)
    :op2 (s2e / 爆炸-01
        :temporal (s2f / date-entity
            :time (s2g / h22m33)
            :timezone (s2h / 时间 :mod (s2i / 当地)))
        :cause-of (s2j / and
            :op1 (s2k / 死亡-01
                :ARG1 (s2l / 人 :quant 23)
                :aspect performance)
            :op2 (s2m / 伤-01
                :ARG0 (s2n / 人 :quant 119)
                :aspect performance))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 临近-01
        :ARG0 (s3c / event
            :name (s3d / name :op1 "“" :op2 "危险" :op3 "女人" :op4 "”" :op5 "巡回" :op6 "演唱会")
            :possessor (s3e / individual-person
                :name (s3f / name :op1 "格兰德")))
        :ARG1 (s3g / 尾声)
        :temporal (s3h / 当晚)
        :aspect state)
    :op2 (s3i / 爆炸-01
        :place (s3j / 区域 :mod (s3k / 体育场))
        :temporal (s3l / date-entity :time (s3m / h22m33))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 达-01
        :ARG0 (s4c / 观众 :mod (s4d / 现场))
        :ARG1 (s4e / 人 :quant 21000)
        :aspect state)
    :op2 (s4f / 离开-01
        :ARG0 (s4g / 人士 :quant (s4h / 大批))
        :ARG1 (s4i / 体育场)
        :temporal (s4j / 时
            :op1 (s4k / 发生-01 :aspect performance))
        :aspect process)
    :op3 (s4l / 聚集-01
        :ARG0 s4g
        :place (s4m / 大堂)
        :purpose (s4n / 购买-01
            :ARG0 s4g
            :ARG1 (s4o / 纪念品)
            :aspect activity)
        :aspect process))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 宣布-01
        :ARG0 (s5c / 警察
            :place (s5d / local-region
                :name (s5e / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5f / identity-91
            :ARG1 (s5g / 事件)
            :ARG2 (s5h / 袭击-01
                :mod (s5i / 恐怖)
                :aspect performance)
            :aspect state)
        :aspect performance)
    :op2 (s5j / 认定-02
        :ARG0 s5c
        :ARG1 s5g
        :ARG2 (s5l / 攻击-01
            :mod (s5m / 自杀)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / identity-91
        :ARG1 (s6c / thing :refer-person 3rd :refer-number singular)
        :ARG2 (s6d / 袭击-01
            :mod (s6e / 恐怖)
            :ARG1-of (s6f / have-degree-91
                :ARG2 (s6g / 惨重)
                :ARG3 (s6h / 最))
            :place (s6i / country
                :name (s6j / name :op1 "英国"))
            :temporal (s6k / 以来
                :op1 (s6l / 爆炸案
                    :mod (s6m / 七七)
                    :place (s6n / city
                        :name (s6o / name :op1 "伦敦"))))
            :aspect performance)
        :aspect state)
    :op2 (s6p / identity-91
        :ARG1 s6c
        :ARG2 (s6q / 袭击-01
            :mod (s6r / 恐怖)
            :ord (s6s / ordinal-entity :value 1)
            :unit (s6t / 起)
            :place (s6u / city
                :name (s6v / name :op1 "曼彻斯特"))
            :temporal (s6w / 以来
                :op1 (s6x / 策动-01
                    :ARG0 (s6y / armed-organization
                        :name (s6z / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                    :ARG1 (s6aa / 爆炸案)
                    :temporal (s6ab / date-entity :year 1996)
                    :aspect performance))
            :aspect performance)
        :mod (s6ac / 也)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / 声称-01
    :ARG0 (s7b / 警方)
    :ARG1 (s7c / and
        :op1 (s7d / 身亡-01
            :ARG0 (s7e / 人 :quant 23)
            :reason (s7f / 爆炸-01
                :quote s7a
                :aspect performance)
            :quote s7a
            :aspect performance)
        :op2 (s7g / 受伤-01
            :ARG0 (s7h / 人
                :quant 59
                :ARG0-of (s7i / 包括-01
                    :ARG1 (s7j / 儿童)
                    :aspect state))
            :mod (s7k / 另)
            :quote s7a
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 包括-01
    :ARG0 (s8b / 者
        :ARG0-of (s8c / 死-01 :aspect performance))
    :ARG1 (s8d / 者
        :ARG0-of (s8e / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / consecutive
        :op1 (s9c / 派遣-01
            :ARG0 (s9d / 服务
                :mod (s9e / 救护车)
                :place (s9f / 西北))
            :ARG1 (s9g / 救护车 :quant 60 :unit (s9h / 辆))
            :ARG2 (s9i / 赶往-01
                :ARG0 s9g
                :ARG1 (s9j / 现场)
                :aspect performance)
            :aspect performance)
        :op2 (s9k / 护送-01
            :ARG0 s9d
            :ARG1 (s9l / 人 :quant 59)
            :ARG2 (s9m / 医院 :mod (s9n / 当地))
            :aspect performance)
        :op3 (s9o / 救治-01
            :ARG0 s9d
            :ARG1 (s9p / 者
                :ARG0-of (s9q / 伤-01 :manner (s9r / 轻)))
            :place s9j
            :aspect performance))
    :op2 (s9s / identity-91
        :ARG1 (s9t / 人
            :quant 12
            :ARG1-of (s9u / include-91
                :ARG2 (s9v / 者
                    :ARG0-of (s9w / 伤-01 :aspect performance))))
        :ARG2 (s9x / 儿童
            :age (s9y / 以下 :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10a / 受伤-01
    :polarity -
    :ARG0 (s10b / individual-person
        :name (s10c / name :op1 "格兰德")
        :ARG1-of (s10d / identity-91
            :ARG2 (s10e / 歌手)
            :aspect state))
    :place (s10f / 中 :op1 (s10g / 事件))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 认定-02
        :ARG0 (s11c / 警方)
        :ARG1 (s11d / 者
            :ARG0-of (s11e / 袭击-01 :aspect performance))
        :ARG2 (s11f / individual-person
            :name (s11g / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
            :age 22
            :ARG1-of (s11h / identity-91
                :ARG2 (s11i / 移民
                    :place (s11j / country
                        :name (s11k / name :op1 "英国"))
                    :source (s11l / world-region
                        :name (s11m / name :op1 "中东")))
                :aspect state))
        :aspect performance)
    :op2 (s11n / 引起-01
        :ARG0 (s11o / person :refer-person 3rd :refer-number singular)
        :ARG1 (s11p / 注意
            :possessor (s11q / 部门 :mod (s11r / 情报)))
        :mod (s11s / 已)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12b / 出生-01
        :ARG0 (s12c / person :refer-person 3rd :refer-number singular)
        :temporal (s12d / date-entity :year 1994)
        :place (s12e / 家庭
            :quant 1
            :unit (s12f / 个)
            :mod (s12g / 穆斯林
                :place (s12h / country
                    :name (s12i / name :op1 "利比亚")))
            :place (s12j / 南部
                :op1 (s12k / city
                    :name (s12l / name :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12m / 长大-01
        :ARG0 s12c
        :place (s12n / city-district
            :name (s12o / name :op1 "华里区"))
        :aspect process)
    :op3 (s12p / 住-01
        :ARG0 s12c
        :ARG1 (s12q / city-district
            :name (s12r / name :op1 "法尔洛菲德"))
        :aspect state)
    :op4 (s12s / 去-01
        :ARG0 (s12t / and
            :op1 (s12u / individual-person
                :name (s12v / name :op1 "萨尔曼"))
            :op2 (s12w / 弟兄 :possessor s12c))
        :ARG1 (s12x / religious-organization
            :name (s12y / name :op1 "迪玆伯里" :op2 "清真寺"))
        :purpose (s12z / 礼拜-00
            :ARG0 s12t
            :aspect habitual)
        :frequency (s12aa / 常)
        :aspect habitual)
    :op5 (s12ab / 指-01
        :ARG0 (s12ac / 消息)
        :ARG1 (s12ad / identity-91
            :ARG1 (s12ae / 父亲
                :mod (s12af / 保安)
                :ARG3-of (s12ag / have-rel-role-91
                    :ARG2 (s12ah / person :refer-person 3rd :refer-number plural)))
            :ARG2 (s12ai / 客
                :mod (s12aj / 常)
                :possessor (s12ak / 清真寺 :mod (s12al / 该)))
            :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13c / 否认-01
            :ARG0 (s13d / 者
                :ARG0-of (s13e / 礼拜-00 :aspect habitual)
                :part-of (s13f / 寺))
            :ARG1 (s13g / 说法 :mod (s13h / 这) :quant 1)
            :aspect performance)
        :op2 (s13i / 表示-01
            :ARG0 s13d
            :ARG1 (s13j / and
                :op1 (s13k / 知道-01
                    :polarity -
                    :ARG0 (s13l / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13m / identity-91
                        :ARG1 (s13n / person :refer-person 3rd :refer-number singular)
                        :ARG2 (s13o / umr-unknown)
                        :quote s13i
                        :aspect state)
                    :quote s13i
                    :aspect state)
                :op2 (s13p / 见-01
                    :polarity -
                    :ARG0 s13l
                    :ARG1 s13n
                    :mod (s13q / 都)
                    :quote s13i
                    :aspect performance))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14a / consecutive
    :op1 (s14b / 加入-01
        :ARG0 (s14c / individual-person
            :name (s14d / name :op1 "阿比迪"))
        :ARG1 (s14e / 帮 :mod (s14f / 黑))
        :aspect performance)
    :op2 (s14g / 变成-01
        :ARG1 s14c
        :ARG2 (s14h / 分子 :mod (s14i / 激进))
        :temporal (s14j / 来
            :op1 (s14k / 年 :mod (s14l / 近)))
        :aspect process))

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / 布告-00
        :ARG0 (s15c / 清真寺)
        :topic (s15d / 支持-01
            :ARG1 (s15e / and
                :op1 (s15f / 反-01 :ARG1 (s15g / 恐))
                :op2 (s15h / 尊严 :topic (s15i / 生命)))
            :aspect state)
        :mod (s15j / 曾)
        :temporal (s15k / date-entity :year 2015)
        :aspect performance)
    :op2 (s15l / 震惊-01
        :ARG0 (s15m / 抱怨-01
            :ARG0 (s15n / individual-person
                :name (s15o / name :op1 "阿比迪"))
            :temporal (s15p / 当时)
            :aspect performance)
        :ARG1 (s15q / 人
            :ARG0-of (s15r / 负责-01 :aspect state))
        :aspect performance)
    :op3 (s15s / 继续-01
        :ARG0 s15n
        :ARG1 (s15t / 展现-01
            :ARG0 s15n
            :ARG1 (s15u / 面目 :mod (s15v / 仇恨))
            :aspect process)
        :temporal (s15w / 后 :op1 s15b)
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 就读-01
        :ARG0 (s16c / individual-person
            :name (s16d / name :op1 "阿比迪"))
        :ARG1 (s16e / school
            :name (s16f / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16g / date-entity :year 2014)
        :aspect process)
    :op2 (s16h / 学习-01
        :ARG0 s16c
        :ARG1 (s16i / 管理 :mod (s16j / 工商))
        :aspect process)
    :op3 (s16k / 开除-01
        :ARG1 s16c
        :temporal (s16l / 后)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / 回到-01
    :ARG0 (s17b / 父母)
    :ARG1 (s17c / country
        :name (s17d / name :op1 "利比亚"))
    :temporal (s17e / 后
        :op1 (s17f / 下台-01
            :ARG0 (s17g / individual-person
                :name (s17h / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18b / 成为-01
        :ARG0 (s18c / 住处
            :possessor (s18d / individual-person
                :name (s18e / name :op1 "阿贝迪"))
            :place (s18f / city-district
                :name (s18g / name :op1 "法尔洛菲德")))
        :ARG1 (s18h / 重点
            :topic (s18i / 调查-01
                :ARG0 (s18j / 警察)
                :aspect process))
        :aspect state)
    :op2 (s18k / 进入-01
        :ARG0 (s18l / 警察 :mod (s18m / 武装))
        :ARG1 (s18n / 房屋)
        :manner (s18o / 破-01
            :ARG0 s18l
            :ARG1 (s18p / 门)
            :instrument (s18q / 炸药 :mod (s18r / 遥控))
            :aspect performance)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 逮捕-01
        :ARG1 (s19c / individual-person
            :name (s19d / name :op1 "伊斯梅尔")
            :age 23
            :ARG1-of (s19e / have-rel-role-91
                :ARG2 (s19f / individual-person
                    :name (s19g / name :op1 "阿贝迪"))
                :ARG3 (s19h / 哥哥)))
        :place (s19i / 南部
            :op1 (s19j / city
                :name (s19k / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19l / 关联-01
        :ARG0 (s19m / person :refer-person 3rd :refer-number singular)
        :ARG1 (s19n / 案 :mod (s19o / 袭击))
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20b / 展开-01
        :ARG0 (s20c / 警方)
        :ARG1 (s20d / 行动)
        :place (s20e / 地点
            :quant 2
            :unit (s20f / 个)
            :mod (s20g / 另外)
            :place (s20h / 南部
                :op1 (s20i / city
                    :name (s20j / name :op1 "曼彻斯特"))))
        :mod (s20k / 还)
        :aspect performance)
    :op2 (s20l / 突袭-01
        :ARG0 s20c
        :ARG1 (s20m / 住址
            :quant 1
            :unit (s20n / 个)
            :place (s20o / city-district
                :name (s20p / name :op1 "华里区")))
        :aspect performance)
    :op3 (s20q / 逮捕-01
        :ARG0 s20c
        :ARG1 (s20r / 人士
            :quant 3
            :unit (s20s / 名)
            :ARG0-of (s20t / 支援-01
                :ARG1 (s20u / 网络
                    :possessor (s20v / 者
                        :ARG0-of (s20w / 袭击-01)))
                :aspect state))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / 报-01
    :ARG0 (s21b / 人员
        :quant 1
        :unit (s21c / 位)
        :ARG0-of (s21d / 工作-01
            :place (s21e / 社区 :mod (s21f / 穆斯林))
            :aspect state))
    :ARG1 (s21g / and
        :op1 (s21h / 警告-01
            :ARG0 (s21i / person :refer-person 3rd :refer-number plural)
            :ARG1 (s21j / 人
                :refer-number plural
                :place (s21k / country
                    :name (s21l / name :op1 "英国")))
            :mod (s21m / 曾)
            :temporal (s21n / 前
                :op1 (s21o / temporal-quantity :quant 5 :unit (s21p / 年)))
            :quote s21a
            :aspect performance)
        :op2 (s21q / 发表-01
            :ARG0 (s21r / individual-person
                :name (s21s / name :op1 "萨尔曼"))
            :ARG1 (s21t / 言论
                :ARG0-of (s21u / 声援-01
                    :ARG1 (s21v / 分子 :mod (s21w / 恐怖))))
            :mod (s21x / 曾)
            :quote s21a
            :aspect performance))
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22a / 试图-01
    :ARG0 (s22b / 机关 :mod (s22c / 情报))
    :ARG1 (s22d / 确定-01
        :ARG0 s22b
        :ARG1 (s22e / umr-choice
            :op1 (s22f / 行事-01
                :ARG0 (s22g / 者
                    :ARG0-of (s22h / 袭击-01))
                :manner (s22i / 单独)
                :aspect performance)
            :op2 (s22j / identity-91
                :ARG1 s22g
                :ARG2 (s22k / 成员
                    :part-of (s22l / 网络 :mod (s22m / 恐怖主义)))
                :aspect state))
        :aspect performance)
    :temporal (s22n / 后
        :op1 (s22o / 浮现-01
            :ARG1 (s22p / 情报
                :ARG1-of (s22q / 声称-01
                    :ARG1 (s22r / 回到-01
                        :ARG0 (s22s / person :refer-person 3rd :refer-number singular)
                        :ARG1 (s22t / country
                            :name (s22u / name :op1 "叙利亚"))
                        :temporal (s22v / 最近)
                        :quote s22q
                        :aspect performance)))
            :aspect performance))
    :aspect process)

# ::snt 23
# sentence level graph:
(s23a / 告诉-01
    :ARG0 (s23b / individual-person
        :name (s23c / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23d / have-org-role-91
            :ARG2 (s23e / country
                :name (s23f / name :op1 "法国"))
            :ARG3 (s23g / 部长 :mod (s23h / 内政))))
    :ARG2 (s23i / company
        :name (s23j / name :op1 "法国" :op2 "电视台"))
    :ARG1 (s23k / and
        :op1 (s23l / 回来-01
            :ARG0 (s23m / individual-person
                :name (s23n / name :op1 "萨尔曼"))
            :source (s23o / country
                :name (s23p / name :op1 "叙利亚"))
            :quote s23a
            :aspect performance)
        :op2 (s23q / 联系-01
            :ARG0 s23m
            :ARG1 (s23r / country
                :name (s23s / name :op1 "伊斯兰国"))
            :ARG1-of (s23t / 证实-01 :aspect performance)
            :quote s23a
            :aspect state))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / 逮捕-01
    :ARG0 (s24b / 当局
        :place (s24c / country
            :name (s24d / name :op1 "叙利亚")))
    :ARG1 (s24e / and
        :op1 (s24f / 父亲
            :ARG3-of (s24g / have-rel-role-91
                :ARG2 (s24h / 者
                    :ARG0-of (s24i / 袭击-01))))
        :op2 (s24j / 弟弟 :possessor s24h))
    :temporal (s24k / and
        :op1 (s24l / date-entity :month 5 :day 23)
        :op2 (s24m / date-entity :month 5 :day 24))
    :mod (s24n / 分别)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 怀疑-01
        :ARG1 (s25c / 策划-01
            :ARG0 (s25d / 弟弟)
            :ARG1 (s25e / 袭击)
            :place (s25f / country
                :name (s25g / name :op1 "叙利亚"))
            :aspect activity)
        :aspect state)
    :op2 (s25h / 接触-01
        :ARG0 (s25i / and
            :op1 s25d
            :op2 (s25j / individual-person
                :name (s25k / name :op1 "萨尔曼")))
        :frequency (s25l / 频繁)
        :aspect habitual)
    :op3 (s25m / 熟知-01
        :ARG0 s25d
        :ARG1 (s25n / 计划
            :topic (s25o / 爆炸案
                :place (s25p / sports-facility
                    :name (s25q / name :op1 "曼彻斯特" :op2 "竞技场"))))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / 显示-01
    :ARG0 (s26b / 图片
        :topic (s26c / 残片
            :part-of (s26d / 装置
                :mod (s26e / 简易)
                :ARG0-of (s26f / 爆炸-01 :aspect performance)))
        :ARG1-of (s26g / 发表-01
            :ARG0 (s26h / newspaper
                :name (s26i / name :op1 "《" :op2 "纽约时报" :op3 "》"))
            :aspect performance))
    :ARG1 (s26j / and
        :op1 (s26k / 藏-01
            :ARG1 (s26l / 炸药 :part-of (s26m / 炸弹))
            :place (s26n / 中
                :op1 (s26o / 容器
                    :mod (s26p / 轻量级)
                    :material (s26q / 金属)))
            :aspect state)
        :op2 (s26r / 藏-01
            :ARG1 s26l
            :place (s26s / 中
                :op1 (s26t / or
                    :op1 (s26u / 夹克衫 :mod (s26v / 黑色))
                    :op2 (s26w / 背包 :mod (s26x / 蓝色))))
            :aspect state))
    :aspect state)

# ::snt 27
# sentence level graph:
(s27a / have-place-91
    :ARG1 (s27b / 者
        :ARG1-of (s27c / 受害-01 :aspect state)
        :quant (s27d / 大多数))
    :ARG2 (s27e / 周围
        :op1 (s27f / 者
            :ARG0-of (s27g / 袭击-01)))
    :mod (s27h / 就)
    :temporal (s27i / 时
        :op1 (s27j / 发生-01 :aspect performance))
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / consecutive
    :op1 (s28b / 掀翻-01
        :ARG0 (s28c / 冲击力
            :possessor (s28d / 爆炸-01 :aspect performance))
        :ARG1 (s28e / 身躯
            :part-of (s28f / 者
                :ARG0-of (s28g / 袭击-01)))
        :aspect performance)
    :op2 (s28h / 穿透-01
        :ARG0 s28e
        :ARG1 (s28i / 门
            :ARG1-of (s28j / 进入-01
                :ARG1 (s28k / 竞技场)))
        :aspect performance)
    :op3 (s28l / 暗示-01
        :ARG0 s28h
        :ARG1 (s28m / 藏-01
            :ARG1 (s28n / 装置 :mod (s28o / 爆炸))
            :place (s28p / 中 :op1 (s28q / 背包))
            :aspect state)
        :aspect state)
    :op4 (s28r / 推-01
        :ARG1 (s28s / person :refer-person 3rd :refer-number singular)
        :direction (s28t / 前)
        :temporal (s28u / 时
            :op1 (s28v / 爆炸-01 :aspect performance))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / 发现-01
    :ARG1 (s29b / 装置
        :mod (s29c / 小型)
        :ARG1-of (s29d / 疑似-01
            :ARG2 (s29e / 引爆器 :mod (s29f / 手动))
            :aspect state))
    :mod (s29g / 也)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 表示-01
        :ARG0 (s30c / individual-person
            :name (s30d / name :op1 "安珀" :op2 "·" :op3 "路德")
            :ARG1-of (s30e / have-org-role-91
                :ARG3 (s30f / 大臣 :mod (s30g / 内政))))
        :ARG1 (s30h / 愤怒-01
            :ARG0 (s30i / person :refer-person 3rd :refer-number singular)
            :ARG1 (s30j / 泄露-01
                :ARG1 (s30k / and
                    :op1 (s30l / 名字
                        :possessor (s30m / individual-person
                            :name (s30n / name :op1 "阿贝迪")))
                    :op2 (s30o / 信息
                        :mod (s30p / 其他)
                        :mod (s30q / 绝密)
                        :ARG1-of (s30r / 交给-01
                            :ARG2 (s30s / 部门
                                :mod (s30t / 情报)
                                :possessor (s30u / and
                                    :op1 (s30v / country
                                        :name (s30w / name :op1 "美国"))
                                    :op2 (s30x / country
                                        :name (s30y / name :op1 "法国")))))))
                :place (s30z / 中 :op1 (s30aa / 媒体 :mod (s30ab / 新闻)))
                :temporal (s30ac / 内
                    :op1 (s30ad / 小时 :quant (s30ae / 数)))
                :quote s30b
                :aspect performance)
            :quote s30b
            :aspect state)
        :aspect performance)
    :op2 (s30af / 妨碍-01
        :ARG0 (s30ag / thing :refer-person 3rd :refer-number singular)
        :ARG1 (s30ah / 工作 :topic (s30ai / 调查-01))
        :aspect performance)
    :op3 (s30aj / 需要-02
        :ARG0 (s30ak / 人员
            :ARG0-of (s30al / 调查-01))
        :ARG2 (s30am / 避免-01
            :ARG0 s30ak
            :ARG1 (s30an / 引起-01
                :ARG1 (s30ao / 警觉
                    :possessor (s30ap / 共犯
                        :ARG3-of (s30aq / have-rel-role-91
                            :ARG2 (s30ar / 者
                                :ARG0-of (s30as / 袭击-01))))))
            :aspect performance)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / 要求-02
    :ARG0 (s31b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31c / 方 :mod (s31d / 美))
    :ARG2 (s31e / 继续-01
        :polarity -
        :ARG1 (s31f / 泄露-01
            :ARG0 s31c
            :ARG1 (s31g / 信息)
            :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 认为-02
        :ARG1 (s32c / 行为
            :mod (s32d / 这种)
            :mod (s32e / 背叛)
            :possessor (s32f / 官员
                :ARG0-of (s32g / 我行我素-01
                    :place (s32h / 机构 :mod (s32i / 情报))
                    :aspect habitual)))
        :ARG2 (s32j / 不利-01
            :ARG0 s32c
            :ARG1 (s32k / 取得-01
                :ARG0 (s32l / 行动 :mod (s32m / 调查) :mod (s32n / 国际))
                :ARG1 (s32o / 成功)
                :aspect performance)
            :degree (s32p / 极其)
            :aspect state)
        :aspect state)
    :op2 (s32q / 表明-01
        :ARG0 s32c
        :ARG1 (s32r / 扩大-01
            :ARG1 (s32s / 漏洞
                :part-of (s32t / 安全
                    :part-of (s32u / 行动
                        :possessor (s32v / and
                            :op1 (s32w / country
                                :name (s32x / name :op1 "美国"))
                            :op2 (s32y / country
                                :name (s32z / name :op1 "法国"))))))
            :manner (s32aa / 不断)
            :mod (s32ab / 正)
            :aspect process)
        :aspect state))

# ::snt 33
# sentence level graph:
(s33a / 报道-01
    :ARG0 (s33b / company
        :name (s33c / name :op1 "BBC"))
    :ARG1 (s33d / and
        :op1 (s33e / 表示-01
            :ARG0 (s33f / and
                :op1 (s33g / 政府
                    :place (s33h / country
                        :name (s33i / name :op1 "英国")))
                :op2 (s33j / 警察 :place s33h))
            :ARG1 (s33k / 愤怒-01
                :ARG0 s33f
                :temporal (s33l / 后
                    :op1 (s33m / 展示-01
                        :ARG0 (s33n / 报纸
                            :place (s33o / country
                                :name (s33p / name :op1 "美国")))
                        :ARG1 (s33q / 照片
                            :topic (s33r / 现场
                                :part-of (s33s / 爆炸案
                                    :place (s33t / city
                                        :name (s33u / name :op1 "曼彻斯特")))))
                        :manner (s33v / 明显)
                        :quote s33a
                        :aspect performance))
                :quote s33a
                :aspect state)
            :quote s33a
            :aspect performance)
        :op2 (s33w / 表示-01
            :ARG0 (s33x / 主任 :mod (s33y / 警察) :mod (s33z / 反恐))
            :ARG1 (s33aa / 摧毁-01
                :ARG0 (s33ab / 泄露-01 :quote s33a :aspect performance)
                :ARG1 (s33ac / and
                    :op1 (s33ad / 行动
                        :mod (s33ae / 调查)
                        :possessor (s33af / person :refer-person 3rd :refer-number plural))
                    :op2 (s33ag / 自信
                        :possessor (s33ah / and
                            :op1 (s33ai / 者 :ARG1-of (s33aj / 受害-01))
                            :op2 (s33ak / 者 :ARG0-of (s33al / 目击-01)))))
                :manner (s33am / 无形中)
                :quote s33a
                :aspect performance)
            :quote s33a
            :aspect performance)
        :op3 (s33an / 道-01
            :ARG0 (s33ao / 人士
                :mod (s33ap / 消息)
                :possessor (s33aq / government-organization
                    :name (s33ar / name :op1 "白厅")))
            :mod (s33as / 补充-01)
            :ARG1 (s33at / and
                :op1 (s33au / 愤怒-01
                    :ARG0 (s33av / person :refer-person 1st :refer-number plural)
                    :degree (s33aw / 深)
                    :quote s33an
                    :aspect state)
                :op2 (s33ax / 接受-01
                    :polarity -
                    :ARG1 (s33ay / 行为 :mod (s33az / 这种))
                    :mod (s33ba / 绝对)
                    :quote s33an
                    :aspect state))
            :quote s33a
            :aspect performance))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34a / consecutive
    :op1 (s34b / 发现-01
        :ARG0 (s34c / 警方)
        :ARG1 (s34d / 物品
            :ARG0-of (s34e / 可疑-01 :aspect state))
        :place (s34f / park
            :name (s34g / name :op1 "座堂" :op2 "花园"))
        :temporal (s34h / date-entity
            :time (s34i / h1m32)
            :dayperiod (s34j / 傍晚))
        :temporal (s34k / 第二天)
        :aspect performance)
    :op2 (s34l / 出动-01
        :ARG0 s34c
        :ARG1 (s34m / 小组
            :ARG0-of (s34n / 控制-01
                :ARG1 (s34o / 爆炸)))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / identity-91
    :ARG1 (s35b / 物品)
    :ARG2 (s35c / 衣物
        :ARG1-of (s35d / 遗留-01
            :place (s35e / 现场)
            :aspect state))
    :source (s35f / 确认-02 :aspect performance)
    :temporal (s35g / 后来)
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / 提供-02
    :ARG0 (s36b / and
        :op1 (s36c / 居民
            :place (s36d / city
                :name (s36e / name :op1 "曼彻斯特")))
        :op2 (s36f / 公司 :mod (s36g / 出租车)))
    :ARG2 (s36h / 民众
        :ARG1-of (s36i / 滞留-01
            :place (s36j / 演唱会)
            :aspect state))
    :ARG3 (s36k / and
        :op1 (s36l / 交通 :mod (s36m / 免费))
        :op2 (s36n / 住宿))
    :medium (s36o / cultural-artifact
        :name (s36p / name :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 走散-01
    :ARG0 (s37b / and
        :op1 (s37c / 父母 :quant (s37d / 许多))
        :op2 (s37e / 孩子))
    :place (s37f / 中 :op1 (s37g / 演唱会))
    :temporal (s37h / 后
        :op1 (s37i / 发生-01 :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 提供-02
        :ARG0 (s38c / 酒店
            :quant 1
            :unit (s38d / 家)
            :place (s38e / 附近))
        :ARG2 (s38f / 儿童
            :ARG1-of (s38g / 走失-01 :aspect performance))
        :ARG3 (s38h / 庇护)
        :aspect performance)
    :op2 (s38i / 带到-01
        :ARG0 (s38j / 警方)
        :ARG1 (s38k / 父母 :refer-number plural)
        :ARG2 s38c
        :purpose (s38l / 认领-00
            :ARG0 s38k
            :ARG1 (s38m / 小孩)
            :aspect performance)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39b / 暂停-01
        :ARG0 (s39c / station
            :name (s39d / name :op1 "曼彻斯特" :op2 "维多利亚站")
            :quant (s39e / 部分)
            :place (s39f / 下方 :op1 (s39g / 竞技场)))
        :ARG1 (s39h / 服务)
        :aspect performance)
    :op2 (s39i / 疏散-01
        :ARG1 (s39j / 乘客)
        :aspect performance)
    :op3 (s39k / 继续-01
        :ARG1 (s39l / 关闭-01
            :ARG1 s39c
            :aspect state)
        :temporal (s39m / 第二天)
        :aspect process))

# ::snt 40
# sentence level graph:
(s40a / consecutive
    :op1 (s40b / 称-01
        :ARG0 (s40c / individual-person
            :name (s40d / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40e / have-org-role-91
                :ARG3 (s40f / 首相)))
        :ARG1 (s40g / 事件)
        :ARG2 (s40h / 袭击-01
            :mod (s40i / 恐怖)
            :mod (s40j / 骇人听闻)
            :aspect performance)
        :aspect performance)
    :op2 (s40k / 主持-01
        :ARG0 s40c
        :ARG1 (s40l / 委员会
            :topic (s40m / 情况 :mod (s40n / 民事) :mod (s40o / 紧急)))
        :temporal (s40p / 早上 :mod (s40q / 第二天))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41b / 称-01
        :ARG0 (s41c / individual-person
            :name (s41d / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41e / 事件)
        :ARG2 (s41f / 行为 :mod (s41g / 邪恶))
        :aspect performance)
    :op2 (s41h / 致敬-01
        :ARG0 s41c
        :ARG2 (s41i / and
            :ARG0-of (s41j / 帮助-01
                :ARG1 (s41k / 者
                    :ARG1-of (s41l / 受害-01))
                :aspect performance)
            :op1 (s41m / 居民 :mod (s41n / 当地))
            :op2 (s41o / 企业))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42a / 宣布-01
    :ARG0 (s42b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42c / 举行-01
        :ARG1 (s42d / 仪式 :mod (s42e / 守夜))
        :place (s42f / park
            :name (s42g / name :op1 "阿尔伯特" :op2 "广场"))
        :temporal (s42h / 晚上 :mod (s42i / 第二天))
        :aspect performance)
    :temporal (s42j / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / 宣布-01
    :ARG0 (s43b / 党派 :mod (s43c / 各大))
    :ARG1 (s43d / 暂停-01
        :ARG1 (s43e / 活动
            :mod (s43f / 竞选)
            :topic (s43g / 大选
                :place (s43h / country
                    :name (s43i / name :op1 "英国"))
                :temporal (s43j / date-entity :year 2017)))
        :aspect performance)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 表达-01
    :ARG0 (s44b / individual-person
        :name (s44c / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44d / identity-91
            :ARG2 (s44e / 女王)
            :aspect state))
    :ARG1 (s44f / 同情
        :possessor s44b
        :ARG1-of (s44g / have-degree-91
            :ARG2 (s44h / 深切)
            :ARG3 (s44i / 最)))
    :ARG2 (s44j / 人
        :refer-number plural
        :ARG1-of (s44k / 影响-01
            :ARG0 (s44l / 事件
                :mod (s44m / 这)
                :mod (s44n / 可怕)
                :quant 1
                :unit (s44o / 起))
            :aspect state))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01
        :ARG0 (s45c / 作家
            :mod (s45d / 专栏)
            :mod (s45e / 政治))
        :ARG1 (s45f / 推特)
        :temporal (s45g / 后
            :op1 (s45h / 发生-01 :aspect performance))
        :aspect performance)
    :op2 (s45i / 称-01
        :ARG0 s45c
        :ARG1 (s45j / 需要-02
            :ARG2 (s45k / 寻找-01
                :ARG1 (s45l / 方案 :mod (s45m / 最终) :mod (s45n / 解决))
                :quote s45i
                :aspect performance)
            :quote s45i
            :aspect state)
        :aspect performance)
    :op3 (s45o / 认为-02
        :ARG0 (s45p / 人 :quant (s45q / 部分))
        :ARG1 s45f
        :ARG2 (s45r / 嫌疑
            :topic (s45s / 煽动-01
                :ARG1 (s45t / 发动-01
                    :ARG1 (s45u / 清洗 :mod (s45v / 种族))
                    :ARG2 (s45w / 群体
                        :mod (s45x / 穆斯林)
                        :place (s45y / country
                            :name (s45z / name :op1 "英国"))))))
        :aspect state)
    :op4 (s45aa / 惹来-01
        :ARG0 s45f
        :ARG1 (s45ab / 非议)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 举办-01
        :ARG0 (s46c / association
            :name (s46d / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46e / 仪式 :mod (s46f / 默哀))
        :temporal (s46g / 前
            :op1 (s46h / 开赛-01
                :ARG0 (s46i / and
                    :op1 (s46j / sports-organization
                        :name (s46k / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部")
                        :mod (s46l / 当地))
                    :op2 (s46m / sports-organization
                        :name (s46n / name :op1 "阿贾克斯")
                        :place (s46o / country
                            :name (s46p / name :op1 "荷兰"))))
                :ARG1 (s46q / game
                    :name (s46r / name :op1 "2017" :op2 "年" :op3 "欧霸杯" :op4 "决赛"))
                :place (s46s / country
                    :name (s46t / name :op1 "瑞典"))
                :aspect performance))
        :reason (s46u / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s46v / 加强-01
        :ARG0 s46c
        :ARG1 (s46w / 措施 :mod (s46x / 防护) :mod (s46y / 安全))
        :place (s46z / 周边 :op1 (s46aa / 球场))
        :aspect performance)
    :op3 (s46ab / 系-01
        :ARG0 (s46ac / 球员 :mod (s46ad / 两队))
        :ARG1 (s46ae / 丝带 :mod (s46af / 黑))
        :manner (s46ag / 不约而同)
        :temporal (s46ah / 中 :op1 (s46ai / 比赛))
        :purpose (s46aj / 表达-01
            :ARG0 s46ac
            :ARG1 (s46ak / 哀悼
                :topic (s46al / 者
                    :ARG0-of (s46am / 罹难-01)))
            :aspect performance)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01
        :ARG0 (s47c / sports-organization
            :name (s47d / name :op1 "曼联"))
        :ARG1 (s47e / have-condition-91
            :ARG1 (s47f / 举办-01
                :polarity -
                :ARG0 s47c
                :ARG1 (s47g / 仪式 :mod (s47h / 游行) :mod (s47i / 庆祝))
                :quote s47b
                :aspect performance)
            :ARG2 (s47j / 夺冠-01
                :ARG0 s47c
                :manner (s47k / 顺利)
                :quote s47b
                :aspect performance))
        :mod (s47l / 也)
        :aspect performance)
    :op2 (s47m / 决议-01
        :ARG0 (s47n / 乐团
            :mod (s47o / 当地)
            :place (s47p / country
                :name (s47q / name :op1 "瑞典")))
        :ARG1 (s47r / 取消-01
            :ARG0 s47n
            :ARG1 (s47s / 出席-01
                :ARG0 s47n
                :ARG1 (s47t / 演出 :mod (s47u / 开幕)))
            :aspect performance)
        :temporal (s47v / 后
            :op1 (s47w / 获知-01
                :ARG0 s47n
                :ARG1 (s47x / 事件 :mod (s47y / 爆炸))
                :aspect performance))
        :aspect performance)
    :op3 (s47z / 表示-01
        :ARG0 s47n
        :ARG1 (s47aa / identity-91
            :polarity -
            :ARG1 (s47ab / thing :refer-person 3rd :refer-number singular)
            :ARG2 (s47ac / 时机 :topic (s47ad / 演出))
            :affectee (s47ae / person :refer-person 1st :refer-number plural)
            :quote s47z
            :aspect state)
        :medium (s47af / 声明)
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献给-01
        :ARG0 (s48c / 球会)
        :ARG1 (s48d / 奖杯)
        :ARG2 (s48e / city
            :name (s48f / name :op1 "曼彻斯特市"))
        :temporal (s48g / 后
            :op1 (s48h / 夺冠-01
                :ARG0 (s48i / sports-organization
                    :name (s48j / name :op1 "曼联"))
                :place (s48k / game
                    :name (s48l / name :op1 "欧霸杯"))
                :aspect performance))
        :aspect performance)
    :op2 (s48m / 捐出-01
        :ARG0 (s48n / sports-organization
            :name (s48o / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部"))
        :ARG1 (s48p / monetary-quantity :quant 1000000 :unit (s48q / 英镑))
        :purpose (s48r / 作为-01
            :ARG1 s48p
            :ARG2 (s48s / 基金 :mod (s48t / 救助)))
        :mod (s48u / 亦)
        :manner (s48v / 联手)
        :aspect performance)
    :op3 (s48w / 成为-01
        :ARG0 (s48x / and
            :op1 (s48y / 关键字
                :ARG1-of (s48z / identity-91
                    :ARG2 (s48aa / string-entity :value "ACITYUNITED")))
            :op2 (s48ab / 作品 :mod (s48ac / 图文) :mod (s48ad / 相关)))
        :ARG1 (s48ae / 话题 :mod (s48af / 大))
        :place (s48ag / 中
            :op1 (s48ah / 网络 :mod (s48ai / 社交)))
        :aspect process))

# ::snt 49
# sentence level graph:
(s49a / but-91
    :ARG1 (s49b / have-reason-91
        :ARG1 (s49c / 震惊-01
            :ARG1 (s49d / individual-person
                :name (s49e / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")
                :ARG1-of (s49f / have-org-role-91
                    :ARG2 (s49g / sports-organization
                        :name (s49h / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部队"))
                    :ARG3 (s49i / 教练 :mod (s49j / 总))))
            :degree (s49k / 相当)
            :temporal (s49l / 后
                :op1 (s49m / 听闻-01
                    :ARG0 s49d
                    :ARG1 (s49n / 事件 :mod (s49o / 爆炸案))
                    :aspect performance))
            :aspect performance)
        :ARG2 (s49p / 参与-01
            :ARG0 (s49q / 妻儿 :possessor s49d)
            :ARG1 (s49r / 演唱会
                :possessor (s49s / individual-person
                    :name (s49t / name :op1 "亚莉安娜"))
                :temporal (s49u / 当晚))
            :mod (s49v / 也)
            :mod (s49w / 正好)
            :aspect performance))
    :ARG2 (s49x / and
        :op1 (s49y / 表态-00
            :polarity -
            :ARG0 (s49z / 球团)
            :ARG1 (s49aa / 意见
                :mod (s49ab / 后续)
                :topic (s49ac / 问题
                    :mod (s49ad / 相关)
                    :topic (s49ae / 家庭 :mod (s49af / 有关))))
            :reason (s49ag / 事件 :mod (s49ah / 该))
            :aspect performance)
        :op2 (s49ai / 指定-01
            :ARG0 (s49aj / 政府 :mod (s49ak / 当地))
            :ARG1 (s49al / sports-facility
                :name (s49am / name :op1 "阿提哈德" :op2 "球场")
                :mod (s49an / 主))
            :ARG2 (s49ao / 中心
                :mod (s49ap / 救难)
                :mod (s49aq / 紧急)
                :ARG0-of (s49ar / 协助-02
                    :ARG1 (s49as / 者
                        :ARG0-of (s49at / 伤-01))
                    :ARG2 (s49au / 安顿-01
                        :ARG1 s49as
                        :aspect performance)
                    :aspect state))
            :temporal (s49av / 当晚)
            :aspect performance)))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 取消-01
        :ARG0 (s50c / sports-organization
            :name (s50d / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部")
            :ARG0-of (s50e / 拿下-01
                :ARG1 (s50f / 总冠军
                    :mod (s50g / league
                        :name (s50h / name :op1 "英格兰" :op2 "超级" :op3 "联赛")))
                :mod (s50i / 甫)
                :aspect performance))
        :ARG1 (s50j / 活动
            :mod (s50k / 庆祝)
            :mod (s50l / 游街)
            :mod (s50m / 夺冠)
            :ARG1-of (s50n / 预定-01
                :mod (s50o / 原本)))
        :reason (s50p / 事件 :mod (s50q / 此一) :mod (s50r / 突发))
        :temporal (s50s / 前夕
            :op1 (s50t / 开赛-01
                :ARG1 (s50u / game
                    :name (s50v / name :op1 "英格兰" :op2 "足总杯" :op3 "总决赛"))
                :aspect performance))
        :aspect performance)
    :op2 (s50w / 投入-01
        :ARG0 s50c
        :ARG1 (s50x / 资源
            :ARG1-of (s50y / 预定-01
                :mod (s50z / 原本)
                :purpose (s50aa / 庆祝)))
        :ARG2 (s50ab / 行列
            :mod (s50ac / and
                :op1 (s50ad / 救助)
                :op2 (s50ae / 赈灾)))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 取消-01
    :ARG0 (s51b / sports-organization
        :name (s51c / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部")
        :ARG1-of (s51d / identity-91
            :ARG2 (s51e / 队伍 :mod (s51f / 另) :mod (s51g / 决赛))
            :aspect state))
    :ARG1 (s51h / 活动
        :mod (s51i / 直播)
        :ARG1-of (s51j / 订-01
            :mod (s51k / 原)
            :place (s51l / sports-facility
                :name (s51m / name :op1 "酋长" :op2 "球场")
                :possessor (s51n / 自家))))
    :reason (s51o / 因素 :mod (s51p / 安全))
    :mod (s51q / 也)
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / 成为-01
    :ARG0 (s52b / 场地
        :mod (s52c / 决赛)
        :possessor (s52d / game
            :name (s52e / name :op1 "2017" :op2 "年" :op3 "欧洲" :op4 "冠军" :op5 "联赛" :op6 "决赛"))
        :ARG1-of (s52f / identity-91
            :ARG2 (s52g / sports-facility
                :name (s52h / name :op1 "千禧" :op2 "球场"))
            :aspect state))
    :ARG1 (s52i / 足球比赛
        :ord (s52j / ordinal-entity :value 1)
        :unit (s52k / 个)
        :ARG1-of (s52l / 封闭-01
            :ARG1 (s52m / 顶棚)
            :reason (s52n / and
                :polarity -
                :op1 (s52o / 音乐会)
                :op2 (s52p / 橄榄球赛))
            :aspect performance))
    :reason (s52q / 事件 :mod (s52r / 此一))
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53a / 写-01
    :ARG0 (s53b / individual-person
        :name (s53c / name :op1 "亚莉安娜")
        :mod (s53d / 本人))
    :ARG1 (s53e / and
        :op1 (s53f / 碎-01
            :ARG1 (s53g / 心)
            :mod (s53h / 都)
            :quote s53a
            :aspect state)
        :op2 (s53i / 觉得-01
            :ARG0 s53b
            :ARG1 (s53j / 抱歉)
            :quote s53a
            :aspect state)
        :op3 (s53k / 知-01
            :polarity -
            :ARG0 s53b
            :ARG1 (s53l / 说-01
                :ARG0 s53b
                :ARG1 (s53m / umr-unknown)
                :quote s53a
                :aspect performance)
            :mod (s53n / 也)
            :quote s53a
            :aspect state))
    :medium (s53o / 推特)
    :temporal (s53p / 后
        :op1 (s53q / 发生-01 :aspect performance)
        :duration (s53r / 小时 :quant (s53s / 几)))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54b / 确定-01
        :ARG0 (s54c / 公司 :mod (s54d / 唱片))
        :ARG1 (s54e / 取消-01
            :ARG0 s54c
            :ARG1 (s54f / 场次
                :mod (s54g / 演出)
                :mod (s54h / 欧洲)
                :part-of (s54i / event
                    :name (s54j / name :op1 "危险" :op2 "尤物" :op3 "世界" :op4 "巡回")))
            :aspect performance)
        :temporal (s54k / 其后)
        :aspect performance)
    :op2 (s54l / 让-02
        :ARG0 s54c
        :ARG1 (s54m / individual-person
            :name (s54n / name :op1 "亚莉安娜"))
        :ARG2 (s54o / 返回-01
            :ARG0 s54m
            :ARG1 (s54p / 家
                :place (s54q / state
                    :name (s54r / name :op1 "佛罗里达" :op2 "州")
                    :place (s54s / country
                        :name (s54t / name :op1 "美国"))))
            :purpose (s54u / 休息-01
                :ARG0 s54m
                :aspect activity)
            :mod (s54v / 先)
            :aspect performance)
        :aspect state))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55b / 拍-01
        :ARG0 (s55c / 媒体)
        :ARG1 (s55d / individual-person
            :name (s55e / name :op1 "亚莉安娜")
            :ARG0-of (s55f / 抵-01
                :ARG1 (s55g / state
                    :name (s55h / name :op1 "佛州"))
                :manner (s55i / 搭乘-01
                    :ARG1 (s55j / 飞机 :mod (s55k / 私人))
                    :aspect performance)
                :temporal (s55l / 下午 :mod (s55m / 翌日))
                :aspect performance))
        :aspect performance)
    :op2 (s55n / and
        :op1 (s55o / 憔悴-01
            :ARG0 (s55p / 神情 :possessor s55d)
            :aspect state)
        :op2 (s55q / 浮肿-01
            :ARG0 (s55r / 眼睛 :possessor s55d)
            :aspect state)))

# ::snt 56
# sentence level graph:
(s56a / 发表-01
    :ARG0 (s56b / individual-person
        :name (s56c / name :op1 "亚莉安娜"))
    :ARG1 (s56d / 声明
        :topic (s56e / 愿意-01
            :ARG0 s56b
            :ARG1 (s56f / and
                :op1 (s56g / 支付-01
                    :ARG0 s56b
                    :ARG1 (s56h / 费用
                        :mod (s56i / 丧葬)
                        :possessor (s56j / 粉丝
                            :quant (s56k / 所有)
                            :ARG0-of (s56l / 遇难-01)))
                    :aspect performance)
                :op2 (s56m / 举办-01
                    :ARG0 s56b
                    :ARG1 (s56n / 追思)
                    :aspect performance))
            :aspect state))
    :temporal (s56o / 后
        :op1 (s56p / 发生-01 :aspect performance)
        :quant 3
        :unit (s56q / 天))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57a / 宣布-01
    :ARG0 (s57b / 公司 :mod (s57c / 唱片))
    :ARG1 (s57d / 照常-01
        :ARG0 (s57e / and
            :op1 (s57f / 举行-01
                :ARG1 (s57g / 演唱会
                    :place (s57h / 国家 :quant (s57i / 部分) :mod (s57j / 欧洲)))
                :aspect performance)
            :op2 (s57k / 举行-01
                :ARG1 (s57l / 巡回 :place (s57m / 亚洲))
                :aspect performance))
        :aspect state)
    :mod (s57n / 也)
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58a / 宣布-01
    :ARG0 (s58b / individual-person
        :name (s58c / name :op1 "亚莉安娜"))
    :ARG1 (s58d / 重返-01
        :ARG0 s58b
        :ARG1 (s58e / 地
            :place-of (s58f / 发生-01
                :ARG1 (s58g / 事故)
                :aspect performance)
            :ARG1-of (s58h / identity-91
                :ARG2 (s58i / city
                    :name (s58j / name :op1 "曼彻斯特")
                    :place (s58k / country
                        :name (s58l / name :op1 "英国")))
                :aspect state))
        :purpose (s58m / 举行-01
            :ARG0 s58b
            :ARG1 (s58n / event
                :name (s58o / name :op1 "One" :op2 "Love" :op3 "Manchester")
                :mod (s58p / 公益))
            :aspect performance)
        :aspect performance)
    :temporal (s58q / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59b / 宣布-01
        :ARG0 (s59c / implicit-argument)
        :ARG1 (s59d / 举行-01
            :ARG1 (s59e / 演唱会
                :mod (s59f / 公益)
                :ARG1-of (s59g / 演出-00
                    :mod (s59h / 共同)
                    :ARG0 (s59i / 艺人
                        :example (s59j / and
                            :op1 (s59k / individual-person
                                :name (s59l / name :op1 "凯蒂" :op2 "·" :op3 "佩芮"))
                            :op2 (s59m / individual-person
                                :name (s59n / name :op1 "麦莉" :op2 "·" :op3 "希拉"))
                            :op3 (s59o / social-group
                                :name (s59p / name :op1 "酷玩" :op2 "乐团"))
                            :op4 (s59q / individual-person
                                :name (s59r / name :op1 "小" :op2 "贾斯汀"))
                            :op5 (s59s / social-group
                                :name (s59t / name :op1 "亚瑟小子"))
                            :op6 (s59u / individual-person
                                :name (s59v / name :op1 "奈尔" :op2 "·" :op3 "霍兰"))
                            :op7 (s59w / individual-person
                                :name (s59x / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯"))
                            :op8 (s59y / social-group
                                :name (s59z / name :op1 "黑眼" :op2 "豆豆"))
                            :op9 (s59aa / social-group
                                :name (s59ab / name :op1 "接招" :op2 "合唱团"))))
                    :aspect activity))
            :place (s59ac / sports-facility
                :name (s59ad / name :op1 "老" :op2 "特拉福德板" :op3 "球场"))
            :temporal (s59ae / date-entity :month 6 :day 4)
            :aspect performance)
        :temporal (s59af / date-entity :month 5 :day 30)
        :aspect performance)
    :op2 (s59ag / 逾-01
        :ARG1 (s59ah / 资金
            :ARG1-of (s59ai / 募-01 :aspect performance)
            :quant 2500000
            :unit (s59aj / 美元))
        :mod (s59ak / 已)
        :aspect state))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60b / 表达-01
        :ARG0 (s60c / and
            :op1 (s60d / 领导人 :mod (s60e / 多国))
            :op2 (s60f / 政府))
        :ARG1 (s60g / 慰问)
        :aspect performance)
    :op2 (s60h / 包括-01
        :ARG0 s60c
        :ARG1 (s60i / and
            :op1 (s60x1 / country :name (s60y1 / name :op1 "亚美尼亚"))
            :op2 (s60x2 / country :name (s60y2 / name :op1 "澳大利亚"))
            :op3 (s60x3 / country :name (s60y3 / name :op1 "亚塞拜然"))
            :op4 (s60x4 / country :name (s60y4 / name :op1 "比利时"))
            :op5 (s60x5 / country :name (s60y5 / name :op1 "加拿大"))
            :op6 (s60x6 / country :name (s60y6 / name :op1 "中国"))
            :op7 (s60x7 / country :name (s60y7 / name :op1 "法国"))
            :op8 (s60x8 / country :name (s60y8 / name :op1 "德国"))
            :op9 (s60x9 / country :name (s60y9 / name :op1 "希腊"))
            :op10 (s60x10 / country :name (s60y10 / name :op1 "匈牙利"))
            :op11 (s60x11 / country :name (s60y11 / name :op1 "印度"))
            :op12 (s60x12 / country :name (s60y12 / name :op1 "伊朗"))
            :op13 (s60x13 / country :name (s60y13 / name :op1 "以色列"))
            :op14 (s60x14 / country :name (s60y14 / name :op1 "日本"))
            :op15 (s60x15 / country :name (s60y15 / name :op1 "肯亚"))
            :op16 (s60x16 / country :name (s60y16 / name :op1 "马来西亚"))
            :op17 (s60x17 / country :name (s60y17 / name :op1 "荷兰"))
            :op18 (s60x18 / country :name (s60y18 / name :op1 "挪威"))
            :op19 (s60x19 / country :name (s60y19 / name :op1 "巴勒斯坦"))
            :op20 (s60x20 / country :name (s60y20 / name :op1 "菲律宾"))
            :op21 (s60x21 / country :name (s60y21 / name :op1 "俄罗斯"))
            :op22 (s60x22 / country :name (s60y22 / name :op1 "新加坡"))
            :op23 (s60x23 / country :name (s60y23 / name :op1 "西班牙"))
            :op24 (s60x24 / country :name (s60y24 / name :op1 "瑞典"))
            :op25 (s60x25 / country :name (s60y25 / name :op1 "美国")))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1a)
               (s1k :overlap s1a)
               (document-creation-time :before s2e)
               (s1a :overlap s2b)
               (s2e :after s3i)
               (document-creation-time :before s4f)
               (s4f :overlap s4l)
               (document-creation-time :before s5b)
               (s5b :before s5j)
               (document-creation-time :overlap s6b)
               (document-creation-time :before s7a)
               (s7a :overlap s7d)
               (document-creation-time :before s8a)
               (document-creation-time :before s9c)
               (s9c :after s9k)
               (s9k :after s9o)
               (document-creation-time :before s10a)
               (document-creation-time :before s11b)
               (document-creation-time :before s12b)
               (s12b :after s12m)
               (s12m :after s12p)
               (s12p :after s12s)
               (document-creation-time :before s13c)
               (document-creation-time :before s14b)
               (s14b :after s14g)
               (document-creation-time :before s15b)
               (s15b :after s15l)
               (s15l :after s15s)
               (document-creation-time :before s16b)
               (s16b :after s16h)
               (s16h :after s16k)
               (document-creation-time :before s17a)
               (s17f :before s17a)
               (document-creation-time :before s18b)
               (s18b :after s18k)
               (document-creation-time :before s19b)
               (document-creation-time :before s20b)
               (s20b :after s20l)
               (s20l :after s20q)
               (document-creation-time :before s21a)
               (s21n :before s21h)
               (document-creation-time :before s22a)
               (document-creation-time :before s23a)
               (document-creation-time :before s24a)
               (document-creation-time :before s25b)
               (document-creation-time :before s26a)
               (document-creation-time :before s27a)
               (document-creation-time :before s28b)
               (s28b :after s28h)
               (s28h :after s28r)
               (document-creation-time :before s29a)
               (document-creation-time :before s30b)
               (document-creation-time :before s31a)
               (document-creation-time :before s32b)
               (document-creation-time :before s33a)
               (document-creation-time :before s34b)
               (s34b :after s34l)
               (document-creation-time :before s35a)
               (document-creation-time :before s36a)
               (document-creation-time :before s37a)
               (document-creation-time :before s38b)
               (s38b :after s38i)
               (document-creation-time :before s39b)
               (s39b :after s39i)
               (document-creation-time :before s40b)
               (s40b :after s40k)
               (document-creation-time :before s41b)
               (s41b :after s41h)
               (document-creation-time :before s42a)
               (s42a :after s42c)
               (document-creation-time :before s43a)
               (document-creation-time :before s44a)
               (document-creation-time :before s45b)
               (s45b :after s45i)
               (document-creation-time :before s46b)
               (s46b :after s46v)
               (document-creation-time :before s47b)
               (document-creation-time :before s48b)
               (s48h :before s48b)
               (document-creation-time :before s49c)
               (document-creation-time :before s50b)
               (document-creation-time :before s51a)
               (document-creation-time :before s52a)
               (document-creation-time :before s53a)
               (document-creation-time :before s54b)
               (s54b :after s54l)
               (document-creation-time :before s55b)
               (document-creation-time :before s56a)
               (document-creation-time :before s57a)
               (document-creation-time :before s58a)
               (s58q :overlap s58a)
               (document-creation-time :before s59b)
               (s59af :overlap s59b)
               (document-creation-time :before s60b))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s2b)
            (author :full-affirmative s2e)
            (author :full-affirmative s2k)
            (author :full-affirmative s2m)
            (author :full-affirmative s3b)
            (author :full-affirmative s3i)
            (author :full-affirmative s4b)
            (author :full-affirmative s4f)
            (author :full-affirmative s4l)
            (author :full-affirmative s5b)
            (author :full-affirmative s5j)
            (author :full-affirmative s6b)
            (author :full-affirmative s6p)
            (author :full-affirmative s7a)
            (s7a :full-affirmative s7d)
            (s7a :full-affirmative s7g)
            (author :full-affirmative s8a)
            (author :full-affirmative s9c)
            (author :full-affirmative s9k)
            (author :full-affirmative s9o)
            (author :full-affirmative s9s)
            (author :full-negative s10a)
            (author :full-affirmative s11b)
            (author :full-affirmative s11n)
            (author :full-affirmative s12b)
            (author :full-affirmative s12m)
            (author :full-affirmative s12p)
            (author :full-affirmative s12s)
            (author :full-affirmative s12ab)
            (author :full-affirmative s13c)
            (author :full-affirmative s13i)
            (s13i :full-negative s13k)
            (s13i :full-negative s13p)
            (author :full-affirmative s14b)
            (author :full-affirmative s14g)
            (author :full-affirmative s15b)
            (author :full-affirmative s15l)
            (author :full-affirmative s15s)
            (author :full-affirmative s16b)
            (author :full-affirmative s16h)
            (author :full-affirmative s16k)
            (author :full-affirmative s17a)
            (author :full-affirmative s18b)
            (author :full-affirmative s18k)
            (author :full-affirmative s19b)
            (author :full-affirmative s19l)
            (author :full-affirmative s20b)
            (author :full-affirmative s20l)
            (author :full-affirmative s20q)
            (author :neutral-affirmative s20t)
            (author :full-affirmative s21a)
            (s21a :full-affirmative s21h)
            (s21a :full-affirmative s21q)
            (author :full-affirmative s22a)
            (s22a :unspecified s22d)
            (author :full-affirmative s22q)
            (s22q :neutral-affirmative s22r)
            (author :full-affirmative s23a)
            (s23a :full-affirmative s23l)
            (s23a :full-affirmative s23q)
            (author :full-affirmative s24a)
            (author :full-affirmative s25b)
            (author :full-affirmative s25h)
            (author :full-affirmative s25m)
            (author :full-affirmative s26a)
            (author :full-affirmative s27a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28h)
            (author :full-affirmative s28l)
            (author :neutral-affirmative s28m)
            (author :full-affirmative s28r)
            (author :full-affirmative s29a)
            (author :full-affirmative s30b)
            (s30b :full-affirmative s30h)
            (author :full-affirmative s30af)
            (author :full-affirmative s30aj)
            (s30aj :unspecified s30am)
            (author :full-affirmative s31a)
            (s31a :unspecified s31e)
            (author :full-affirmative s32b)
            (author :full-affirmative s32q)
            (author :full-affirmative s33a)
            (s33a :full-affirmative s33e)
            (s33a :full-affirmative s33w)
            (s33a :full-affirmative s33an)
            (author :full-affirmative s34b)
            (author :full-affirmative s34l)
            (author :full-affirmative s35a)
            (author :full-affirmative s36a)
            (author :full-affirmative s37a)
            (author :full-affirmative s38b)
            (author :full-affirmative s38i)
            (author :full-affirmative s39b)
            (author :full-affirmative s39i)
            (author :full-affirmative s39k)
            (author :full-affirmative s40b)
            (author :full-affirmative s40k)
            (author :full-affirmative s41b)
            (author :full-affirmative s41h)
            (author :full-affirmative s42a)
            (s42a :full-affirmative s42c)
            (author :full-affirmative s43a)
            (s43a :full-affirmative s43d)
            (author :full-affirmative s44a)
            (author :full-affirmative s45b)
            (author :full-affirmative s45i)
            (s45i :unspecified s45j)
            (author :full-affirmative s45o)
            (author :full-affirmative s45aa)
            (author :full-affirmative s46b)
            (author :full-affirmative s46v)
            (author :full-affirmative s46ab)
            (author :full-affirmative s47b)
            (s47b :unspecified s47e)
            (author :full-affirmative s47m)
            (s47m :unspecified s47r)
            (author :full-affirmative s47z)
            (author :full-affirmative s48b)
            (author :full-affirmative s48m)
            (author :full-affirmative s48w)
            (author :full-affirmative s49c)
            (author :full-affirmative s49p)
            (author :full-negative s49y)
            (author :full-affirmative s49ai)
            (author :full-affirmative s49ar)
            (s49ar :unspecified s49au)
            (author :full-affirmative s50b)
            (author :full-affirmative s50w)
            (author :full-affirmative s51a)
            (author :full-affirmative s52a)
            (author :full-affirmative s53a)
            (s53a :full-affirmative s53f)
            (s53a :full-affirmative s53i)
            (s53a :full-negative s53k)
            (author :full-affirmative s54b)
            (author :full-affirmative s54l)
            (s54l :unspecified s54o)
            (author :full-affirmative s55b)
            (author :full-affirmative s55o)
            (author :full-affirmative s55q)
            (author :full-affirmative s56a)
            (author :full-affirmative s56e)
            (author :full-affirmative s57a)
            (author :full-affirmative s57d)
            (author :full-affirmative s58a)
            (author :full-affirmative s58d)
            (author :full-affirmative s59b)
            (author :full-affirmative s59d)
            (author :full-affirmative s59ag)
            (author :full-affirmative s60b)
            (author :full-affirmative s60h))
    :coref ((s1b :same-entity s3e)
            (s3e :same-entity s10b)
            (s1h :same-entity s2c)
            (s2e :same-event s3i)
            (s3i :same-event s7f)
            (s5g :same-entity s40g)
            (s40g :same-entity s41e)
            (s8d :same-entity s11d)
            (s11d :same-entity s22g)
            (s22g :same-entity s24h)
            (s24h :same-entity s27f)
            (s27f :same-entity s28f)
            (s28f :same-entity s30ar)
            (s11f :same-entity s12u)
            (s12u :same-entity s21r)
            (s21r :same-entity s23m)
            (s23m :same-entity s25j)
            (s14c :same-entity s15n)
            (s15n :same-entity s16c)
            (s16c :same-entity s18d)
            (s18d :same-entity s19f)
            (s19f :same-entity s30m)
            (s25d :same-entity s24j)
            (s49s :same-entity s53b)
            (s53b :same-entity s54m)
            (s54m :same-entity s55d)
            (s55d :same-entity s56b)
            (s56b :same-entity s58b)
            (s48i :same-entity s47c)
            (s46j :same-entity s47c)
            (s50d :same-entity s51c)
            (s54c :same-entity s57b)
            (s58n :same-entity s59e)
            (s39c :same-entity s39l))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 举行-01
    :ARG0 (s1p / individual-person
        :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1i / identity-91
            :ARG2 (s1g / 歌手
                :place (s1c / country :name (s1m / name :op1 "美国")))))
    :ARG1 (s1y / 演唱会)
    :place (s1f / sports-facility :name (s1k / name :op1 "英国" :op2 "曼彻斯特" :op3 "竞技场"))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 临近-01
        :ARG0 (s2y / 演唱会)
        :ARG1 (s2w / 尾声)
        :aspect state)
    :op2 (s2c / 爆炸-01
        :temporal (s2d / date-entity
            :time (s2h / h22m33)
            :timezone (s2t / 时间 :mod (s2l / 当地)))
        :cause-of (s2e / and
            :op1 (s2f / 死亡-01
                :ARG1 (s2r / 人 :quant 23)
                :aspect performance)
            :op2 (s2g / 伤-01
                :ARG0 (s2s / 人 :quant 119)
                :aspect performance))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 临近-01
        :ARG0 (s3e / event
            :name (s3n / name :op1 "“" :op2 "危险" :op3 "女人" :op4 "”" :op5 "巡回" :op6 "演唱会")
            :possessor (s3g / individual-person :name (s3m / name :op1 "格兰德")))
        :ARG1 (s3w / 尾声)
        :temporal (s3t / 当晚)
        :aspect state)
    :op2 (s3c / 爆炸-01
        :place (s3q / 区域 :mod (s3u / 体育场))
        :temporal (s3d / date-entity :time (s3h / h22m33))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 达-01
        :ARG0 (s4o / 观众 :place (s4x / 现场))
        :ARG1 (s4r / 人 :quant 21000)
        :aspect state)
    :op2 (s4c / 离开-01
        :ARG0 (s4p / 人士 :quant (s4q / 大批))
        :ARG1 (s4s / 体育场)
        :temporal (s4t / 时 :op1 (s4e / 发生-01 :aspect performance))
        :aspect process)
    :op3 (s4d / 聚集-01
        :ARG0 s4p
        :place (s4h / 大堂)
        :purpose (s4f / 购买-01
            :ARG0 s4p
            :ARG1 (s4g / 纪念品)
            :aspect activity)
        :aspect process))

# ::snt 5
# sentence level graph:
(s5a / consecutive
    :op1 (s5b / 宣布-01
        :ARG0 (s5p / 警察
            :mod (s5l / local-region :name (s5n / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5i / identity-91
            :ARG1 (s5e / 事件)
            :ARG2 (s5r / 袭击-01 :mod (s5k / 恐怖))
            :quote s5b
            :aspect state)
        :aspect performance)
    :op2 (s5c / 认定-02
        :ARG0 s5p
        :ARG1 (s5t / thing :refer-person 3rd :refer-number singular)
        :ARG2 (s5g / 攻击-01 :mod (s5z / 自杀))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / identity-91
        :ARG1 (s6t / thing :refer-person 3rd :refer-number singular :mod (s6m / 这))
        :ARG2 (s6r / 袭击-01
            :mod (s6k / 恐怖)
            :ARG1-of (s6d / have-degree-91 :ARG2 (s6c / 惨重) :ARG3 (s6z / 最))
            :place (s6y / country :name (s6n / name :op1 "英国"))
            :temporal (s6w / 以来 :op1 (s6x / 爆炸案 :place (s6l / city :name (s6o / name :op1 "伦敦")) :mod (s6q / 七七))))
        :aspect state)
    :op2 (s6e / identity-91
        :ARG1 s6t
        :ARG2 (s6f / 袭击-01
            :mod (s6g / 恐怖)
            :ord (s6h / ordinal-entity :value 1)
            :place (s6i / city :name (s6j / name :op1 "曼彻斯特"))
            :temporal (s6u / 以来 :op1 (s6v / 策动-01
                :ARG0 (s6p / armed-organization :name (s6s / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                :ARG1 (s6aa / 爆炸案)
                :temporal (s6ab / date-entity :year 1996)
                :aspect performance)))
        :mod (s6ac / 也)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / 声称-01
    :ARG0 (s7p / 警方)
    :ARG1 (s7b / and
        :op1 (s7c / 身亡-01
            :ARG0 (s7r / 人 :quant 23)
            :reason (s7e / 爆炸-01 :aspect performance)
            :quote s7a
            :aspect performance)
        :op2 (s7d / 受伤-01
            :ARG0 (s7s / 人 :quant 59
                :ARG0-of (s7f / 包括-01 :ARG1 (s7g / 儿童)))
            :quote s7a
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 包括-01
    :ARG0 (s8d / 者 :ARG0-of (s8b / 死-01 :aspect performance))
    :ARG1 (s8r / 者 :ARG0-of (s8c / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9b / 派遣-01
        :ARG0 (s9o / organization :name (s9n / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9v / 救护车 :quant 60 :unit (s9u / 辆))
        :ARG2 (s9c / 赶往-01
            :ARG0 s9v
            :ARG1 (s9x / 现场)
            :aspect performance)
        :aspect performance)
    :op2 (s9d / 护送-01
        :ARG0 s9o
        :ARG1 (s9r / 人 :quant 59)
        :ARG2 (s9h / 医院 :mod (s9l / 当地))
        :aspect performance)
    :op3 (s9e / 救治-01
        :ARG0 s9o
        :ARG1 (s9z / 者 :ARG0-of (s9f / 伤-01 :mod (s9q / 轻) :aspect state))
        :place (s9y / 现场)
        :aspect performance)
    :op4 (s9g / identity-91
        :ARG1 (s9s / 人 :quant 12
            :ARG1-of (s9i / include-91 :ARG2 (s9j / 者 :ARG0-of (s9k / 伤-01 :aspect state))))
        :ARG2 (s9m / 儿童 :age (s9w / 以下 :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10a / 受伤-01
    :polarity -
    :ARG0 (s10g / individual-person
        :name (s10n / name :op1 "格兰德")
        :ARG1-of (s10i / identity-91 :ARG2 (s10s / 歌手)))
    :place (s10p / 中 :op1 (s10e / 事件))
    :aspect state)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 认定-02
        :ARG0 (s11p / 警方)
        :ARG1 (s11r / 者 :ARG0-of (s11c / 袭击-01 :aspect performance))
        :ARG2 (s11x / individual-person
            :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
            :age 22
            :ARG1-of (s11i / identity-91
                :ARG2 (s11m / 移民
                    :place (s11y / country :name (s11z / name :op1 "英国"))
                    :mod (s11w / 中东裔))))
        :aspect performance)
    :op2 (s11d / 引起-01
        :ARG0 (s11h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s11e / 注意-01
            :ARG0 (s11q / 部门 :mod (s11k / 情报))
            :aspect performance)
        :mod (s11t / 已)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12b / 出生-01
        :ARG0 (s12h / person :refer-person 3rd :refer-number singular)
        :temporal (s12d / date-entity :year 1994)
        :place (s12f / 家庭
            :mod (s12g / ethnic-group :name (s12n / name :op1 "利比亚"))
            :mod (s12i / 穆斯林)
            :place (s12j / 南部 :part-of (s12k / city :name (s12m / name :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12c / 长大-01
        :ARG0 s12h
        :place (s12l / city-district :name (s12o / name :op1 "华里区"))
        :aspect performance)
    :op3 (s12e / 住在-01
        :ARG0 s12h
        :ARG1 (s12p / city-district :name (s12q / name :op1 "法尔洛菲德"))
        :aspect state)
    :op4 (s12r / 去-01
        :ARG0 (s12s / and
            :op1 (s12t / individual-person :name (s12u / name :op1 "萨尔曼"))
            :op2 (s12v / 弟兄 :possessor s12h))
        :ARG1 (s12w / religious-organization :name (s12x / name :op1 "迪玆伯里" :op2 "清真寺"))
        :purpose (s12y / 礼拜-00 :aspect habitual)
        :frequency (s12z / 常)
        :aspect habitual)
    :op5 (s12aa / 指-01
        :ARG0 (s12ab / 消息)
        :ARG1 (s12ac / identity-91
            :ARG1 (s12ad / 父亲
                :ARG3-of (s12ae / have-rel-role-91 :ARG2 (s12af / person :refer-person 3rd :refer-number plural))
                :mod (s12ag / 保安))
            :ARG2 (s12ah / 常客 :part-of (s12ai / 清真寺 :mod (s12aj / 该)))
            :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG1 (s13b / and
        :op1 (s13c / 否认-01
            :ARG0 (s13p / 者 :ARG0-of (s13d / 礼拜-00 :place (s13q / 寺) :aspect habitual))
            :ARG1 (s13e / 说法 :mod (s13m / 这) :quant 1)
            :aspect performance)
        :op2 (s13f / 表示-01
            :ARG0 s13p
            :ARG1 (s13g / and
                :op1 (s13h / 知道-01
                    :polarity -
                    :ARG0 (s13w / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13i / identity-91
                        :ARG1 (s13x / person :refer-person 3rd :refer-number singular)
                        :ARG2 (s13u / umr-unknown)
                        :aspect state)
                    :quote s13f
                    :aspect state)
                :op2 (s13j / 见-01
                    :polarity -
                    :ARG0 s13w
                    :ARG1 s13x
                    :mod (s13k / 都)
                    :quote s13f
                    :aspect performance))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14a / consecutive
    :op1 (s14b / 加入-01
        :ARG0 (s14p / individual-person :name (s14n / name :op1 "阿比迪"))
        :ARG1 (s14c / 黑帮)
        :aspect performance)
    :op2 (s14d / 变成-01
        :ARG1 s14p
        :ARG2 (s14e / 分子 :mod (s14f / 激进))
        :temporal (s14g / 近年来)
        :aspect process))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 布告-00
        :ARG0 (s15c / 清真寺)
        :topic (s15d / 支持-01
            :ARG1 (s15e / and
                :op1 (s15f / 反-01 :ARG1 (s15g / 恐))
                :op2 (s15h / 尊严 :possessor (s15i / 生命)))
            :aspect state)
        :temporal (s15y / date-entity :year 2015)
        :mod (s15j / 曾)
        :aspect performance)
    :op2 (s15k / 震惊-01
        :ARG0 (s15l / 抱怨-01
            :ARG0 (s15p / individual-person :name (s15n / name :op1 "阿比迪"))
            :temporal (s15m / 当时)
            :aspect performance)
        :ARG1 (s15o / 人 :ARG0-of (s15q / 负责-01 :aspect state))
        :aspect performance)
    :op3 (s15r / 继续-01
        :ARG0 s15p
        :ARG1 (s15s / 展现-01
            :ARG0 s15p
            :ARG1 (s15t / 面目 :mod (s15u / 仇恨))
            :aspect activity)
        :temporal (s15v / 后 :op1 (s15w / 布告-00))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 就读-01
        :ARG0 (s16p / individual-person :name (s16n / name :op1 "阿比迪"))
        :ARG1 (s16c / school :name (s16m / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16y / date-entity :year 2014)
        :aspect activity)
    :op2 (s16d / 学习-01
        :ARG0 s16p
        :ARG1 (s16e / 管理-01 :ARG1 (s16f / 工商))
        :aspect activity)
    :op3 (s16g / 开除-01
        :ARG1 s16p
        :temporal (s16h / 后)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / 回到-01
    :ARG0 (s17p / 父母 :ARG3-of (s17h / have-rel-role-91 :ARG2 (s17i / implicit-argument)))
    :ARG1 (s17c / country :name (s17n / name :op1 "利比亚"))
    :temporal (s17t / 后 :op1 (s17d / 下台-01
        :ARG0 (s17e / individual-person :name (s17m / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))
        :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 成为-01
        :ARG0 (s18c / 住处
            :possessor (s18p / individual-person :name (s18n / name :op1 "阿贝迪"))
            :place (s18d / city-district :name (s18m / name :op1 "法尔洛菲德")))
        :ARG1 (s18e / 重点 :ARG1-of (s18f / 调查-01 :ARG0 (s18g / 警察) :aspect activity))
        :aspect state)
    :op2 (s18h / 利用-01
        :ARG0 (s18i / 警察 :mod (s18j / 武装))
        :ARG1 (s18k / 炸药 :mod (s18l / 遥控))
        :purpose (s18o / consecutive
            :op1 (s18q / 破-01 :ARG1 (s18r / 门) :aspect performance)
            :op2 (s18s / 进入-01 :ARG0 s18i :ARG1 (s18t / 房屋) :aspect performance))
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 捕-01
        :ARG1 (s19p / individual-person
            :name (s19n / name :op1 "伊斯梅尔")
            :age 23
            :ARG1-of (s19r / have-rel-role-91
                :ARG2 (s19q / individual-person :name (s19m / name :op1 "阿贝迪"))
                :ARG3 (s19c / 哥哥)))
        :place (s19d / 南部 :part-of (s19e / city :name (s19f / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19g / 关联-01
        :ARG0 (s19h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s19i / 案 :ARG1-of (s19j / 袭击-01 :aspect performance))
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / consecutive
    :op1 (s20b / 展开-01
        :ARG0 (s20p / 警方)
        :ARG1 (s20c / 行动)
        :place (s20d / 地点 :quant 2 :mod (s20e / 另外)
            :place (s20f / 南部 :part-of (s20g / city :name (s20h / name :op1 "曼彻斯特"))))
        :mod (s20i / 还)
        :aspect performance)
    :op2 (s20j / 突袭-01
        :ARG0 s20p
        :ARG1 (s20k / 住址 :quant 1 :unit (s20l / 个)
            :place (s20m / city-district :name (s20n / name :op1 "华里区")))
        :aspect performance)
    :op3 (s20o / 逮捕-01
        :ARG0 s20p
        :ARG1 (s20q / 人士 :quant 3 :unit (s20r / 名)
            :ARG1-of (s20s / identity-91
                :ARG2 (s20t / 网络 :ARG0-of (s20u / 支援-01
                    :ARG1 (s20v / 者 :ARG0-of (s20w / 袭击-01 :aspect performance))
                    :aspect activity))
                :aspect state))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / 报-01
    :ARG0 (s21p / 人员 :quant 1 :unit (s21u / 位)
        :ARG0-of (s21w / 工作-01 :place (s21x / 社区 :mod (s21y / 穆斯林)) :aspect state))
    :ARG1 (s21b / 称-02
        :ARG1 (s21c / and
            :op1 (s21d / 警告-01
                :ARG0 (s21e / person :refer-person 3rd :refer-number plural)
                :ARG1 (s21f / 人 :place (s21g / country :name (s21h / name :op1 "英国")))
                :temporal (s21i / 前 :op1 (s21j / temporal-quantity :quant 5 :unit (s21k / 年)))
                :mod (s21l / 曾)
                :quote s21a
                :aspect performance)
            :op2 (s21m / 发表-01
                :ARG0 (s21n / individual-person :name (s21o / name :op1 "萨尔曼"))
                :ARG1 (s21q / 言论 :ARG1-of (s21r / 声援-01 :ARG1 (s21s / 分子 :mod (s21t / 恐怖))))
                :mod (s21v / 曾)
                :quote s21a
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22a / 试图-01
    :ARG0 (s22b / 机关 :mod (s22c / 情报))
    :ARG1 (s22d / 确定-01
        :ARG0 s22b
        :ARG1 (s22e / or
            :op1 (s22f / 行事-01 :ARG0 (s22g / 者 :ARG0-of (s22h / 袭击-01 :aspect performance)) :manner (s22i / 单独) :aspect process)
            :op2 (s22j / identity-91
                :ARG1 s22g
                :ARG2 (s22k / 成员 :part-of (s22l / 网络 :mod (s22m / 恐怖主义)))
                :aspect state))
        :aspect performance)
    :temporal (s22n / 后 :op1 (s22o / 浮现-01
        :ARG1 (s22p / 情报 :ARG1-of (s22q / 声称-01
            :ARG1 (s22r / 回到-01
                :ARG0 (s22s / person :refer-person 3rd :refer-number singular)
                :ARG1 (s22t / country :name (s22u / name :op1 "叙利亚"))
                :temporal (s22v / 最近)
                :aspect performance)
            :aspect performance))
        :aspect performance))
    :aspect activity)

# ::snt 23
# sentence level graph:
(s23a / 告诉-01
    :ARG0 (s23p / individual-person
        :name (s23n / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23o / have-org-role-91
            :ARG2 (s23c / country :name (s23m / name :op1 "法国"))
            :ARG3 (s23d / 部长 :mod (s23e / 内政))))
    :ARG2 (s23f / company :name (s23g / name :op1 "法国" :op2 "电视台"))
    :ARG1 (s23h / and
        :op1 (s23i / 回来-01
            :ARG0 (s23q / individual-person :name (s23r / name :op1 "萨尔曼"))
            :source (s23s / country :name (s23t / name :op1 "叙利亚"))
            :quote s23a
            :aspect performance)
        :op2 (s23u / 联系-01
            :ARG0 s23q
            :ARG1 (s23v / country :name (s23w / name :op1 "伊斯兰国"))
            :ARG1-of (s23x / 证实-01 :aspect performance)
            :quote s23a
            :aspect state))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / 逮捕-01
    :ARG0 (s24b / 当局 :place (s24c / country :name (s24d / name :op1 "叙利亚")))
    :ARG1 (s24e / and
        :op1 (s24f / 父亲 :ARG3-of (s24g / have-rel-role-91 :ARG2 (s24h / 者 :ARG0-of (s24i / 袭击-01 :aspect performance))))
        :op2 (s24j / 弟弟 :possessor (s24k / person :refer-person 3rd :refer-number singular)))
    :temporal (s24l / and
        :op1 (s24m / date-entity :month 5 :day 23)
        :op2 (s24n / date-entity :month 5 :day 24))
    :mod (s24o / 分别)
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25a / 怀疑-01
    :ARG1 (s25b / and
        :op1 (s25c / 策划-01
            :ARG0 (s25p / 弟弟)
            :ARG1 (s25d / 袭击-01)
            :place (s25e / country :name (s25f / name :op1 "叙利亚"))
            :aspect activity)
        :op2 (s25g / 接触-00
            :ARG0 s25p
            :ARG1 (s25h / individual-person :name (s25i / name :op1 "萨尔曼"))
            :manner (s25j / 频繁)
            :aspect habitual)
        :op3 (s25k / 熟知-01
            :ARG0 s25p
            :ARG1 (s25l / 计划
                :topic (s25m / 爆炸案 :place (s25n / sports-facility :name (s25o / name :op1 "曼彻斯特" :op2 "竞技场"))))
            :aspect state))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26a / 显示-01
    :ARG0 (s26b / 图片
        :ARG1-of (s26c / 发表-01
            :ARG0 (s26d / newspaper :name (s26e / name :op1 "《" :op2 "纽约时报" :op3 "》"))
            :aspect performance)
        :topic (s26f / 残片
            :part-of (s26g / 装置 :mod (s26h / 简易) :purpose (s26i / 爆炸-01))))
    :ARG1 (s26j / and
        :op1 (s26k / 藏-01
            :ARG1 (s26l / 炸药 :part-of (s26m / 炸弹))
            :place (s26n / 中 :op1 (s26o / 容器 :mod (s26p / 轻量级) :mod (s26q / 金属)))
            :aspect state)
        :op2 (s26r / 藏-01
            :ARG1 s26l
            :place (s26s / 中 :op1 (s26t / or
                :op1 (s26u / 夹克衫 :mod (s26v / 黑色))
                :op2 (s26w / 背包 :mod (s26x / 蓝色))))
            :aspect state))
    :aspect state)

# ::snt 27
# sentence level graph:
(s27a / exist-91
    :ARG1 (s27b / 周围 :op1 (s27c / 者 :ARG0-of (s27d / 袭击-01 :aspect performance)))
    :ARG2 (s27e / 者 :ARG1-of (s27f / 受害-01 :aspect state) :quant (s27g / 大多数))
    :temporal (s27h / 时 :op1 (s27i / 发生-01 :aspect performance))
    :mod (s27j / 就)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / consecutive
    :op1 (s28b / 掀翻-01
        :ARG0 (s28c / 冲击力 :possessor (s28d / 爆炸-01 :aspect performance))
        :ARG1 (s28e / 身躯 :part-of (s28f / 者 :ARG0-of (s28g / 袭击-01 :aspect performance)))
        :aspect performance)
    :op2 (s28h / 穿透-01
        :ARG0 s28e
        :ARG1 (s28i / 大门 :ARG0-of (s28j / 进入-01 :ARG1 (s28k / 竞技场) :aspect state))
        :aspect performance)
    :op3 (s28l / 暗示-01
        :ARG0 (s28m / implicit-argument)
        :ARG1 (s28n / 藏-01
            :ARG1 (s28o / 装置 :mod (s28p / 爆炸-01))
            :place (s28q / 中 :op1 (s28r / 背包))
            :aspect state)
        :aspect state)
    :op4 (s28s / 推-01
        :ARG0 s28o
        :ARG1 (s28t / person :refer-person 3rd :refer-number singular)
        :direction (s28u / 前)
        :temporal (s28v / 时 :op1 (s28w / 爆炸-01))
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / 发现-01
    :ARG1 (s29b / 装置 :mod (s29c / 小型)
        :ARG1-of (s29d / 疑似-01 :ARG2 (s29e / 引爆器 :mod (s29f / 手动)) :aspect state))
    :mod (s29g / 也)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 表示-01
        :ARG0 (s30p / individual-person
            :name (s30n / name :op1 "安珀" :op2 "·" :op3 "路德")
            :ARG1-of (s30o / have-org-role-91 :ARG3 (s30q / 大臣 :mod (s30r / 内政))))
        :ARG1 (s30c / 愤怒-01
            :ARG0 (s30d / person :refer-person 3rd :refer-number singular)
            :ARG1 (s30e / 泄露-01
                :ARG1 (s30f / and
                    :op1 (s30g / 名字 :possessor (s30h / individual-person :name (s30i / name :op1 "阿贝迪")))
                    :op2 (s30j / 信息 :mod (s30k / 绝密)
                        :ARG1-of (s30l / 交给-01
                            :ARG2 (s30m / and
                                :op1 (s30s / 部门 :mod (s30t / 情报) :place (s30u / country :name (s30v / name :op1 "美国")))
                                :op2 (s30w / 部门 :mod (s30x / 情报) :place (s30y / country :name (s30z / name :op1 "法国")))))))
                :place (s30aa / 中 :op1 (s30ab / 媒体 :mod (s30ac / 新闻)))
                :temporal (s30ad / 内 :op1 (s30ae / temporal-quantity :quant (s30af / 数) :unit (s30ag / 小时)))
                :aspect performance)
            :quote s30b
            :aspect state)
        :aspect performance)
    :op2 (s30ah / 妨碍-01
        :ARG0 (s30ai / thing :refer-person 3rd :refer-number singular)
        :ARG1 (s30aj / 工作 :mod (s30ak / 调查))
        :aspect performance)
    :op3 (s30al / 需要-02
        :ARG0 (s30am / 人员 :ARG0-of (s30an / 调查-01 :aspect activity))
        :ARG2 (s30ao / 避免-01
            :ARG1 (s30ap / 引起-01
                :ARG1 (s30aq / 警觉 :possessor (s30ar / 共犯 :ARG3-of (s30as / have-rel-role-91 :ARG2 (s30at / 者 :ARG0-of (s30au / 袭击-01)))))
                :aspect performance)
            :aspect performance)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / 要求-02
    :ARG0 (s31p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31b / 美方)
    :ARG2 (s31c / 继续-01
        :polarity -
        :ARG1 (s31d / 泄露-01 :ARG1 (s31e / 信息) :aspect process)
        :aspect process)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 认为-02
        :ARG1 (s32c / 行为 :mod (s32d / 这种)
            :ARG0-of (s32e / 背叛-01 :aspect performance)
            :possessor (s32f / 官员 :ARG0-of (s32g / 我行我素-01 :aspect state)
                :ARG1-of (s32h / have-org-role-91 :ARG2 (s32i / 机构 :mod (s32j / 情报)))))
        :ARG2 (s32k / 不利-01
            :ARG0 s32c
            :ARG1 (s32l / 取得-01
                :ARG0 (s32m / 行动 :mod (s32n / 国际) :mod (s32o / 调查-01))
                :ARG1 (s32p / 成功)
                :aspect performance)
            :degree (s32q / 极其)
            :aspect state)
        :aspect state)
    :op2 (s32r / 表明-01
        :ARG0 s32c
        :ARG1 (s32s / 扩大-01
            :ARG1 (s32t / 漏洞 :part-of (s32u / 安全
                :part-of (s32v / 行动 :possessor (s32w / and
                    :op1 (s32x / country :name (s32y / name :op1 "美国"))
                    :op2 (s32z / country :name (s32aa / name :op1 "法国"))))))
            :mod (s32ab / 正)
            :manner (s32ac / 不断)
            :aspect process)
        :aspect state))

# ::snt 33
# sentence level graph:
(s33a / 报道-01
    :ARG0 (s33b / company :name (s33c / name :op1 "BBC"))
    :ARG1 (s33d / 称-01
        :ARG0 s33b
        :ARG1 (s33e / and
            :op1 (s33f / 表示-01
                :ARG0 (s33g / and
                    :op1 (s33h / 政府 :place (s33i / country :name (s33j / name :op1 "英国")))
                    :op2 (s33k / 警察))
                :ARG1 (s33l / 愤怒-01
                    :ARG0 s33g
                    :temporal (s33m / 后 :op1 (s33n / 展示-01
                        :ARG0 (s33o / 报纸 :place (s33p / country :name (s33q / name :op1 "美国")))
                        :ARG1 (s33r / 照片 :topic (s33s / 现场 :part-of (s33t / 爆炸案 :place (s33u / city :name (s33v / name :op1 "曼彻斯特")))))
                        :manner (s33w / 明显)
                        :aspect performance))
                    :quote s33d
                    :aspect state)
                :quote s33d
                :aspect performance)
            :op2 (s33x / 表示-01
                :ARG0 (s33y / 主任 :mod (s33z / 警察 :mod (s33aa / 反恐)))
                :ARG1 (s33ab / 摧毁-01
                    :ARG0 (s33ac / 泄露-01 :aspect performance)
                    :ARG1 (s33ad / and
                        :op1 (s33ae / 行动 :mod (s33af / 调查) :possessor (s33ag / person :refer-person 3rd :refer-number plural))
                        :op2 (s33ah / 自信 :possessor (s33ai / 者 :ARG0-of (s33aj / 目击-01) :mod (s33ak / 受害者))))
                    :manner (s33al / 无形中)
                    :quote s33d
                    :aspect performance)
                :quote s33d
                :aspect performance)
            :op3 (s33am / 道-01
                :mod (s33an / 补充-01)
                :ARG0 (s33ao / 人士 :mod (s33ap / 消息) :place (s33aq / building :name (s33ar / name :op1 "白厅")))
                :ARG1 (s33as / and
                    :op1 (s33at / 愤怒-01
                        :ARG0 (s33au / person :refer-person 1st :refer-number plural)
                        :degree (s33av / 深)
                        :quote s33am
                        :aspect state)
                    :op2 (s33aw / 接受-01
                        :polarity -
                        :ARG1 (s33ax / 行为 :mod (s33ay / 这种))
                        :mod (s33az / 绝对)
                        :quote s33am
                        :aspect state))
                :quote s33d
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34a / consecutive
    :op1 (s34b / 发现-01
        :ARG0 (s34c / 警方)
        :ARG1 (s34d / 物品 :ARG0-of (s34e / 可疑-01 :aspect state))
        :place (s34f / park :name (s34g / name :op1 "座堂" :op2 "花园"))
        :temporal (s34h / date-entity :dayperiod (s34i / 傍晚) :time (s34j / h1m32))
        :aspect performance)
    :op2 (s34k / 出动-01
        :ARG0 s34c
        :ARG1 (s34l / 小组 :purpose (s34m / 控制-01 :ARG1 (s34n / 爆炸) :aspect activity))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 确认-02
    :ARG1 (s35b / identity-91
        :ARG1 (s35c / 物品)
        :ARG2 (s35d / 衣物 :ARG1-of (s35e / 遗留-01 :place (s35f / 现场) :aspect performance))
        :aspect state)
    :temporal (s35g / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / 提供-02
    :ARG0 (s36b / and
        :op1 (s36c / 居民 :place (s36d / city :name (s36e / name :op1 "曼彻斯特")))
        :op2 (s36f / 公司 :mod (s36g / 出租车)))
    :ARG2 (s36h / 民众 :ARG0-of (s36i / 滞留-01 :place (s36j / 演唱会) :aspect state))
    :ARG3 (s36k / and
        :op1 (s36l / 交通 :mod (s36m / 免费))
        :op2 (s36n / 住宿 :mod (s36o / 免费)))
    :medium (s36p / cultural-artifact :name (s36q / name :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 走散-01
    :ARG0 (s37b / and
        :op1 (s37c / 父母 :quant (s37d / 许多))
        :op2 (s37e / 孩子))
    :place (s37f / 中 :op1 (s37g / 演唱会))
    :temporal (s37h / 后 :op1 (s37i / 发生-01 :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 提供-02
        :ARG0 (s38c / 酒店 :quant 1 :unit (s38d / 家) :place (s38e / 附近))
        :ARG2 (s38f / 儿童 :ARG1-of (s38g / 走失-01 :aspect performance))
        :ARG3 (s38h / 庇护)
        :aspect performance)
    :op2 (s38i / 带到-01
        :ARG0 (s38j / 警方)
        :ARG1 (s38k / 父母 :refer-number plural)
        :ARG2 s38c
        :purpose (s38l / 认领-00 :ARG0 s38k :ARG1 (s38m / 小孩) :aspect performance)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / consecutive
    :op1 (s39b / 暂停-01
        :ARG0 (s39c / station
            :name (s39d / name :op1 "曼彻斯特" :op2 "维多利亚站")
            :quant (s39e / 部分)
            :place (s39f / 下方 :op1 (s39g / 竞技场)))
        :ARG1 (s39h / 服务)
        :aspect performance)
    :op2 (s39i / 疏散-01
        :ARG1 (s39j / 乘客)
        :aspect performance)
    :op3 (s39k / 继续-01
        :ARG1 (s39l / 关闭-01 :ARG1 (s39m / 车站) :aspect state)
        :temporal (s39n / 第二天)
        :aspect process))

# ::snt 40
# sentence level graph:
(s40a / consecutive
    :op1 (s40b / 称-01
        :ARG0 (s40c / individual-person
            :name (s40d / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40e / have-org-role-91 :ARG3 (s40f / 首相)))
        :ARG1 (s40g / 事件)
        :ARG2 (s40h / 袭击-01
            :mod (s40i / 恐怖)
            :ARG0-of (s40j / 骇人听闻-01 :aspect state))
        :aspect performance)
    :op2 (s40k / 主持-01
        :ARG0 s40c
        :ARG1 (s40l / 委员会 :topic (s40m / 情况 :mod (s40n / 民事) :mod (s40o / 紧急)))
        :temporal (s40p / date-entity :dayperiod (s40q / 早上) :weekday (s40r / 第二天))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / consecutive
    :op1 (s41b / 称-01
        :ARG0 (s41c / individual-person :name (s41d / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41e / 事件)
        :ARG2 (s41f / 行为 :mod (s41g / 邪恶))
        :aspect performance)
    :op2 (s41h / 致敬-01
        :ARG0 s41c
        :ARG1 (s41i / and
            :op1 (s41j / 居民 :mod (s41k / 当地))
            :op2 (s41l / 企业 :mod (s41m / 当地))
            :ARG0-of (s41n / 帮助-01 :ARG1 (s41o / 者 :ARG1-of (s41p / 受害-01)) :aspect performance))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42a / 宣布-01
    :ARG0 (s42b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42c / 举行-01
        :ARG1 (s42d / 仪式 :mod (s42e / 守夜))
        :place (s42f / park :name (s42g / name :op1 "阿尔伯特" :op2 "广场"))
        :temporal (s42h / date-entity :weekday (s42i / 第二天) :dayperiod (s42j / 晚上))
        :quote s42a
        :aspect performance)
    :temporal (s42k / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / 宣布-01
    :ARG0 (s43b / 党派 :mod (s43c / 各大))
    :ARG1 (s43d / 暂停-01
        :ARG1 (s43e / 活动 :mod (s43f / 竞选)
            :topic (s43g / 大选 :place (s43h / country :name (s43i / name :op1 "英国"))
                :temporal (s43j / date-entity :year 2017)))
        :quote s43a
        :aspect performance)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 表达-01
    :ARG0 (s44b / individual-person
        :name (s44c / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44d / identity-91 :ARG2 (s44e / 女王)))
    :ARG2 (s44f / 人 :refer-number plural
        :ARG1-of (s44g / 影响-01
            :ARG0 (s44h / 事件 :mod (s44i / 这起) :ARG0-of (s44j / 可怕-01 :aspect state))
            :aspect performance))
    :ARG1 (s44k / 同情
        :ARG1-of (s44l / have-degree-91 :ARG2 (s44m / 深切) :ARG3 (s44n / 最))
        :possessor (s44o / person :refer-person 3rd :refer-number singular))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01
        :ARG0 (s45c / 作家 :mod (s45d / 专栏 :mod (s45e / 政治)))
        :ARG1 (s45f / 推特)
        :temporal (s45g / 后 :op1 (s45h / 发生-01 :aspect performance))
        :aspect performance)
    :op2 (s45i / 称-01
        :ARG0 s45c
        :ARG1 (s45j / 需要-02
            :ARG2 (s45k / 寻找-01
                :ARG1 (s45l / 方案 :mod (s45m / 解决) :mod (s45n / 最终))
                :quote s45i
                :aspect activity)
            :quote s45i
            :aspect state)
        :aspect performance)
    :op3 (s45o / 认为-02
        :ARG0 (s45p / 人 :quant (s45q / 部分))
        :ARG1 s45f
        :ARG2 (s45r / 嫌疑
            :ARG1-of (s45s / 煽动-01
                :ARG1 (s45t / 发动-01
                    :ARG1 (s45u / 清洗 :mod (s45v / 种族))
                    :ARG2 (s45w / 群体 :mod (s45x / 穆斯林) :place (s45y / country :name (s45z / name :op1 "英国")))
                    :aspect performance)
                :aspect performance))
        :aspect state)
    :op4 (s45aa / 惹来-01
        :ARG0 s45f
        :ARG1 (s45ab / 非议)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 举办-01
        :ARG0 (s46c / association :name (s46d / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46e / 仪式 :mod (s46f / 默哀))
        :temporal (s46g / 前 :op1 (s46h / 开赛-01
            :ARG1 (s46i / game :name (s46j / name :op1 "欧霸杯" :op2 "决赛")
                :temporal (s46k / date-entity :year 2017)
                :place (s46l / country :name (s46m / name :op1 "瑞典")))
            :ARG0 (s46n / and
                :op1 (s46o / sports-organization :name (s46p / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部") :mod (s46q / 当地))
                :op2 (s46r / sports-organization :name (s46s / name :op1 "阿贾克斯") :place (s46t / country :name (s46u / name :op1 "荷兰"))))
            :aspect performance))
        :aspect performance)
    :op2 (s46v / 加强-01
        :ARG0 s46c
        :ARG1 (s46w / 措施 :mod (s46x / 防护) :mod (s46y / 安全))
        :place (s46z / 周边 :op1 (s46aa / 球场))
        :aspect performance)
    :op3 (s46ab / 系-01
        :ARG0 (s46ac / 球员 :part-of (s46ad / 队 :quant 2))
        :ARG1 (s46ae / 丝带 :mod (s46af / 黑))
        :manner (s46ag / 不约而同)
        :temporal (s46ah / 中 :op1 (s46ai / 比赛))
        :purpose (s46aj / 表达-01
            :ARG0 s46ac
            :ARG1 (s46ak / 哀悼 :topic (s46al / 者 :ARG0-of (s46am / 罹难-01)))
            :aspect performance)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01
        :ARG0 (s47c / sports-organization :name (s47d / name :op1 "曼联"))
        :ARG1 (s47e / have-condition-91
            :ARG1 (s47f / 举办-01
                :polarity -
                :ARG0 s47c
                :ARG1 (s47g / 仪式 :mod (s47h / 游行) :mod (s47i / 庆祝))
                :quote s47b
                :aspect performance)
            :ARG2 (s47j / 夺冠-01 :ARG0 s47c :manner (s47k / 顺利) :quote s47b :aspect performance)
            :quote s47b)
        :temporal (s47l / 在此之前)
        :mod (s47m / 也)
        :aspect performance)
    :op2 (s47n / and
        :op1 (s47o / implicit-predicate)
        :op2 (s47p / consecutive
            :op1 (s47q / 决议-01
                :ARG0 (s47r / 乐团 :mod (s47s / 当地) :place (s47t / country :name (s47u / name :op1 "瑞典")))
                :ARG1 (s47v / 取消-01
                    :ARG1 (s47w / 出席-01 :ARG1 (s47x / 演出 :mod (s47y / 开幕)) :aspect performance)
                    :aspect performance)
                :temporal (s47z / 后 :op1 (s47aa / 获知-01 :ARG1 (s47ab / 事件 :mod (s47ac / 爆炸)) :aspect performance))
                :aspect performance)
            :op2 (s47ad / 表示-01
                :ARG0 s47r
                :medium (s47ae / 声明)
                :ARG1 (s47af / identity-91
                    :polarity -
                    :ARG1 (s47ag / thing :refer-person 3rd :refer-number singular)
                    :ARG2 (s47ah / 时机 :mod (s47ai / 演出))
                    :quote s47ad
                    :aspect state)
                :aspect performance))))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献-01
        :ARG0 (s48c / 球会)
        :ARG1 (s48d / 奖杯)
        :ARG2 (s48e / city :name (s48f / name :op1 "曼彻斯特市"))
        :temporal (s48g / 后 :op1 (s48h / 夺冠-01
            :ARG0 (s48i / sports-organization :name (s48j / name :op1 "曼联"))
            :place (s48k / game :name (s48l / name :op1 "欧霸杯"))
            :aspect performance))
        :aspect performance)
    :op2 (s48m / 捐出-01
        :ARG0 (s48n / sports-organization
            :name (s48o / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部")
            :mod (s48p / 劲旅 :mod (s48q / 同城)))
        :ARG1 (s48r / monetary-quantity :quant 1000000 :unit (s48s / 英镑))
        :manner (s48t / 联手 :op1 s48i)
        :purpose (s48u / 作为-01 :ARG1 s48r :ARG2 (s48v / 基金 :mod (s48w / 救助)))
        :mod (s48x / 亦)
        :aspect performance)
    :op3 (s48y / 成为-01
        :ARG0 (s48z / and
            :op1 (s48aa / 字 :mod (s48ab / 关键) :ARG1-of (s48ac / identity-91 :ARG2 (s48ad / string-entity :value "ACITYUNITED")))
            :op2 (s48ae / 作品 :mod (s48af / 图文) :mod (s48ag / 相关) :ARG1-of (s48ah / 衍伸-01)))
        :ARG1 (s48ai / 话题 :mod (s48aj / 大))
        :place (s48ak / 网络 :mod (s48al / 社交))
        :aspect process))

# ::snt 49
# sentence level graph:
(s49a / but-91
    :ARG1 (s49b / and
        :op1 (s49c / have-reason-91
            :ARG1 (s49d / 震惊-01
                :ARG0 (s49e / individual-person
                    :name (s49f / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")
                    :ARG1-of (s49g / have-org-role-91
                        :ARG2 (s49h / sports-organization :name (s49i / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部"))
                        :ARG3 (s49j / 教练 :mod (s49k / 总))))
                :temporal (s49l / 后 :op1 (s49m / 听闻-01 :ARG0 s49e :ARG1 (s49n / 爆炸案) :aspect performance))
                :degree (s49o / 相当)
                :aspect state)
            :ARG2 (s49p / 参与-01
                :ARG0 (s49q / 妻儿 :possessor s49e)
                :ARG1 (s49r / 演唱会 :possessor (s49s / individual-person :name (s49t / name :op1 "亚莉安娜")) :temporal (s49u / 当晚))
                :mod (s49v / 也)
                :mod (s49w / 正好)
                :aspect performance))
        :op2 (s49x / 得知-01
            :ARG0 s49e
            :ARG1 (s49y / 安然无恙-01 :ARG0 s49q :aspect state)
            :temporal (s49z / 事后)
            :aspect performance)
        :op3 (s49aa / have-reason-91
            :ARG1 (s49ab / 表态-01
                :polarity -
                :ARG0 (s49ac / 球团)
                :ARG1 (s49ad / 意见 :mod (s49ae / 后续) :topic (s49af / 问题 :mod (s49ag / 相关) :topic (s49ah / 家庭 :mod (s49ai / 有关))))
                :aspect performance)
            :ARG2 (s49aj / 造成-01
                :ARG0 (s49ak / 事件 :mod (s49al / 该))
                :ARG1 (s49am / 伤亡)
                :aspect performance)))
    :ARG2 (s49an / 指定-01
        :ARG0 (s49ao / 政府 :mod (s49ap / 当地))
        :ARG1 (s49aq / sports-facility
            :name (s49ar / name :op1 "阿提哈德" :op2 "球场")
            :ARG1-of (s49as / identity-91 :ARG2 (s49at / 球场 :mod (s49au / 主))))
        :ARG2 (s49av / 中心 :mod (s49aw / 救难) :mod (s49ax / 紧急))
        :temporal (s49ay / 当晚 :op1 (s49az / 发生-01 :aspect performance))
        :purpose (s49ba / 协助-02
            :ARG1 (s49bb / implicit-argument)
            :ARG2 (s49bc / 安顿-01
                :ARG1 (s49bd / 员 :ARG0-of (s49be / 伤-01 :aspect state))
                :aspect performance)
            :aspect state)
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 取消-01
        :ARG0 (s50c / sports-organization
            :name (s50d / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部")
            :ARG1-of (s50e / include-91 :ARG2 (s50f / 球队 :mod (s50g / 决赛))))
        :ARG1 (s50h / 活动 :mod (s50i / 庆祝) :mod (s50j / 游街) :mod (s50k / 夺冠)
            :ARG1-of (s50l / 预定-01 :mod (s50m / 原本) :aspect state))
        :reason (s50n / 突发事件 :mod (s50o / 此一))
        :temporal (s50p / 前夕 :op1 (s50q / 开赛-01
            :ARG1 (s50r / game :name (s50s / name :op1 "英格兰" :op2 "足总杯" :op3 "总决赛"))
            :aspect performance))
        :aspect performance)
    :op2 (s50t / 投入-01
        :ARG0 s50c
        :ARG1 (s50u / 资源 :ARG1-of (s50v / 预定-01 :mod (s50w / 原本) :purpose (s50x / 庆祝-01 :aspect performance)))
        :ARG2 (s50y / 行列 :mod (s50z / and :op1 (s50aa / 救助) :op2 (s50ab / 赈灾)))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 取消-01
    :ARG0 (s51b / sports-organization
        :name (s51c / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部")
        :ARG1-of (s51d / include-91 :ARG2 (s51e / 队伍 :mod (s51f / 决赛))))
    :ARG1 (s51g / 活动 :mod (s51h / 直播)
        :ARG1-of (s51i / 订-01 :mod (s51j / 原) :aspect state)
        :place (s51k / sports-facility :name (s51l / name :op1 "酋长" :op2 "球场")))
    :reason (s51m / 因素 :mod (s51n / 安全))
    :mod (s51o / 也)
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / 成为-01
    :ARG0 (s52b / sports-facility
        :name (s52c / name :op1 "千禧" :op2 "球场")
        :ARG1-of (s52d / identity-91 :ARG2 (s52e / 场地 :mod (s52f / 决赛) :topic (s52g / game :name (s52h / name :op1 "欧洲" :op2 "冠军" :op3 "联赛" :op4 "决赛") :temporal (s52i / date-entity :year 2017)))))
    :ARG1 (s52j / 足球比赛
        :ord (s52k / ordinal-entity :value 1)
        :ARG1-of (s52l / 封闭-01
            :ARG1 (s52m / 顶棚)
            :reason (s52n / and :op1 (s52o / 音乐会) :op2 (s52p / 球赛 :mod (s52q / 橄榄)) :polarity -)
            :aspect performance))
    :reason (s52r / 事件 :mod (s52s / 此一))
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53a / 写-01
    :ARG0 (s53b / individual-person :name (s53c / name :op1 "亚莉安娜") :mod (s53d / 本人))
    :ARG1 (s53e / and
        :op1 (s53f / 碎-01 :ARG1 (s53g / 心) :mod (s53h / 都) :quote s53a :aspect state)
        :op2 (s53i / 觉得-01 :ARG0 s53b :ARG1 (s53j / 抱歉) :manner (s53k / 打从心底) :quote s53a :aspect state)
        :op3 (s53l / 不知-01
            :ARG0 s53b
            :ARG1 (s53m / 说-01 :ARG0 s53b :ARG1 (s53n / umr-unknown) :quote s53a :aspect performance)
            :mod (s53o / 也)
            :quote s53a
            :aspect state))
    :place (s53p / 上 :op1 (s53q / cultural-artifact :name (s53r / name :op1 "推特")))
    :temporal (s53s / 后 :op1 (s53t / 发生-01 :aspect performance)
        :duration (s53u / temporal-quantity :quant (s53v / 几) :unit (s53w / 小时)))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / consecutive
    :op1 (s54b / 确定-01
        :ARG0 (s54c / 公司 :mod (s54d / 唱片))
        :ARG1 (s54e / 取消-01
            :ARG1 (s54f / 演出 :mod (s54g / 场次) :place (s54h / continent :name (s54i / name :op1 "欧洲"))
                :part-of (s54j / event :name (s54k / name :op1 "危险" :op2 "尤物" :op3 "世界" :op4 "巡回")))
            :aspect performance)
        :temporal (s54l / 其后)
        :aspect performance)
    :op2 (s54m / 让-02
        :ARG0 s54c
        :ARG1 (s54n / individual-person :name (s54o / name :op1 "亚莉安娜"))
        :ARG2 (s54p / 返回-01
            :ARG0 s54n
            :ARG1 (s54q / 家 :place (s54r / state :name (s54s / name :op1 "佛罗里达" :op2 "州") :place (s54t / country :name (s54u / name :op1 "美国"))))
            :purpose (s54v / 休息-01 :aspect activity)
            :mod (s54w / 先)
            :aspect performance)
        :aspect state))

# ::snt 55
# sentence level graph:
(s55a / 拍-01
    :ARG0 (s55b / 媒体)
    :ARG1 (s55c / individual-person
        :name (s55d / name :op1 "亚莉安娜")
        :ARG0-of (s55e / 搭乘-01
            :ARG1 (s55f / 飞机 :mod (s55g / 私人))
            :temporal (s55h / date-entity :weekday (s55i / 翌日) :dayperiod (s55j / 下午))
            :aspect performance)
        :ARG0-of (s55k / 抵-01 :ARG1 (s55l / state :name (s55m / name :op1 "佛州")) :aspect performance))
    :ARG2 (s55n / and
        :op1 (s55o / 憔悴-01 :ARG0 (s55p / 神情) :aspect state)
        :op2 (s55q / 浮肿-01 :ARG0 (s55r / 眼睛) :aspect state))
    :aspect performance)

# ::snt 56
# sentence level graph:
(s56a / 发表-01
    :ARG0 (s56b / individual-person :name (s56c / name :op1 "亚莉安娜"))
    :ARG1 (s56d / 声明
        :ARG1-of (s56e / 愿意-01
            :ARG0 s56b
            :ARG1 (s56f / and
                :op1 (s56g / 支付-01
                    :ARG0 s56b
                    :ARG1 (s56h / 费用 :mod (s56i / 丧葬) :possessor (s56j / 粉丝 :mod (s56k / 所有) :ARG1-of (s56l / 遇难-01)))
                    :aspect performance)
                :op2 (s56m / 举办-01 :ARG0 s56b :ARG1 (s56n / 追思) :aspect performance))
            :aspect state))
    :temporal (s56o / 后 :op1 (s56p / 发生-01 :aspect performance)
        :duration (s56q / temporal-quantity :quant 3 :unit (s56r / 天)))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57a / 宣布-01
    :ARG0 (s57b / 公司 :mod (s57c / 唱片))
    :ARG1 (s57d / 照常-01
        :ARG0 (s57e / 举行-01
            :ARG1 (s57f / and
                :op1 (s57g / 演唱会 :place (s57h / country :quant (s57i / 部分) :mod (s57j / 欧洲)))
                :op2 (s57k / 巡回 :place (s57l / continent :name (s57m / name :op1 "亚洲"))))
            :aspect performance)
        :quote s57a
        :aspect state)
    :mod (s57n / 也)
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58a / 宣布-01
    :ARG0 (s58b / individual-person :name (s58c / name :op1 "亚莉安娜"))
    :ARG1 (s58d / 重返-01
        :ARG0 s58b
        :ARG1 (s58e / city
            :name (s58f / name :op1 "曼彻斯特")
            :place (s58g / country :name (s58h / name :op1 "英国"))
            :ARG1-of (s58i / identity-91 :ARG2 (s58j / 地 :place-of (s58k / 发生-01 :ARG1 (s58l / 事故)))))
        :purpose (s58m / 举行-01
            :ARG0 s58b
            :ARG1 (s58n / event
                :name (s58o / name :op1 "One" :op2 "Love" :op3 "Manchester")
                :ARG1-of (s58p / identity-91 :ARG2 (s58q / 演唱会 :mod (s58r / 公益))))
            :quote s58a
            :aspect performance)
        :quote s58a
        :aspect performance)
    :temporal (s58s / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59b / 宣布-01
        :ARG0 (s59c / implicit-argument)
        :ARG1 (s59d / 举行-01
            :ARG1 (s59e / 演唱会 :mod (s59f / 公益))
            :place (s59g / sports-facility :name (s59h / name :op1 "老" :op2 "特拉福德" :op3 "板球场"))
            :temporal (s59i / date-entity :month 6 :day 4)
            :quote s59b
            :aspect performance)
        :temporal (s59j / date-entity :month 5 :day 30)
        :aspect performance)
    :op2 (s59k / 包括-01
        :ARG0 (s59l / 艺人 :ARG0-of (s59m / 演出-00 :mod (s59n / 共同) :aspect performance))
        :ARG1 (s59o / and
            :op1 (s59p / individual-person :name (s59q / name :op1 "凯蒂" :op2 "·" :op3 "佩芮"))
            :op2 (s59r / individual-person :name (s59s / name :op1 "麦莉" :op2 "·" :op3 "希拉"))
            :op3 (s59t / social-group :name (s59u / name :op1 "酷玩" :op2 "乐团"))
            :op4 (s59v / individual-person :name (s59w / name :op1 "小" :op2 "贾斯汀"))
            :op5 (s59x / social-group :name (s59y / name :op1 "亚瑟小子"))
            :op6 (s59z / individual-person :name (s59aa / name :op1 "奈尔" :op2 "·" :op3 "霍兰"))
            :op7 (s59ab / individual-person :name (s59ac / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯"))
            :op8 (s59ad / social-group :name (s59ae / name :op1 "黑眼" :op2 "豆豆"))
            :op9 (s59af / social-group :name (s59ag / name :op1 "接招" :op2 "合唱团")))
        :aspect state)
    :op3 (s59ah / 逾-01
        :ARG1 (s59ai / 资金 :ARG1-of (s59aj / 募得-01 :aspect performance)
            :quant 2500000 :unit (s59ak / 美元))
        :mod (s59al / 已)
        :aspect state))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60b / 表达-01
        :ARG0 (s60c / and
            :op1 (s60d / 领导人 :mod (s60e / 多国))
            :op2 (s60f / 政府))
        :ARG1 (s60g / 慰问)
        :aspect performance)
    :op2 (s60h / 包括-01
        :ARG0 s60c
        :ARG1 (s60i / and
            :op1 (s60j / country :name (s60k / name :op1 "亚美尼亚"))
            :op2 (s60l / country :name (s60m / name :op1 "澳大利亚"))
            :op3 (s60n / country :name (s60o / name :op1 "亚塞拜然"))
            :op4 (s60p / country :name (s60q / name :op1 "比利时"))
            :op5 (s60r / country :name (s60s / name :op1 "加拿大"))
            :op6 (s60t / country :name (s60u / name :op1 "中国"))
            :op7 (s60v / country :name (s60w / name :op1 "法国"))
            :op8 (s60x / country :name (s60y / name :op1 "德国"))
            :op9 (s60z / country :name (s60aa / name :op1 "希腊"))
            :op10 (s60ab / country :name (s60ac / name :op1 "匈牙利"))
            :op11 (s60ad / country :name (s60ae / name :op1 "印度"))
            :op12 (s60af / country :name (s60ag / name :op1 "伊朗"))
            :op13 (s60ah / country :name (s60ai / name :op1 "以色列"))
            :op14 (s60aj / country :name (s60ak / name :op1 "日本"))
            :op15 (s60al / country :name (s60am / name :op1 "肯亚"))
            :op16 (s60an / country :name (s60ao / name :op1 "马来西亚"))
            :op17 (s60ap / country :name (s60aq / name :op1 "荷兰"))
            :op18 (s60ar / country :name (s60as / name :op1 "挪威"))
            :op19 (s60at / country :name (s60au / name :op1 "巴勒斯坦"))
            :op20 (s60av / country :name (s60aw / name :op1 "菲律宾"))
            :op21 (s60ax / country :name (s60ay / name :op1 "俄罗斯"))
            :op22 (s60az / country :name (s60ba / name :op1 "新加坡"))
            :op23 (s60bb / country :name (s60bc / name :op1 "西班牙"))
            :op24 (s60bd / country :name (s60be / name :op1 "瑞典"))
            :op25 (s60bf / country :name (s60bg / name :op1 "美国")))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1a)
               (document-creation-time :before s2a)
               (s1a :overlap s2c)
               (s2c :overlap s3c)
               (s3c :after s4a)
               (s4a :after s5a)
               (s5a :after s6a)
               (s7a :before s2c)
               (s7a :after s8a)
               (s8a :after s9a)
               (s9a :after s10a)
               (s10a :after s11a)
               (s11a :after s12a)
               (s12a :after s13a)
               (s13a :after s14a)
               (s14a :after s15a)
               (s15a :after s16a)
               (s16a :after s17a)
               (s18a :after s19a)
               (s19a :after s20a)
               (s20a :after s21a)
               (s21a :after s22a)
               (s22a :after s23a)
               (s23a :after s24a)
               (s24a :after s25a)
               (s25a :after s26a)
               (s26a :after s27a)
               (s28a :after s29a)
               (s29a :after s30a)
               (s30a :after s31a)
               (s31a :after s32a)
               (s32a :after s33a)
               (s33a :after s34a)
               (s34a :after s35a)
               (s35a :after s36a)
               (s36a :after s37a)
               (s37a :after s38a)
               (s38a :after s39a)
               (s39a :after s40a)
               (s40a :after s41a)
               (s41a :after s42a)
               (s42a :after s43a)
               (s43a :after s44a)
               (s44a :after s45a)
               (s45a :after s46a)
               (s46a :after s47a)
               (s47a :after s48a)
               (s48a :after s49a)
               (s49a :after s50a)
               (s50a :after s51a)
               (s51a :after s52a)
               (s52a :after s53a)
               (s53a :after s54a)
               (s54a :after s55a)
               (s55a :after s56a)
               (s56a :after s57a)
               (s57a :after s58a)
               (s58d :after s59d)
               (s58s :overlap s58a)
               (s59j :overlap s59b)
               (s59i :overlap s59d)
               (document-creation-time :before s59j)
               (document-creation-time :before s58s))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s2a)
            (author :full-affirmative s3a)
            (author :full-affirmative s4a)
            (author :full-affirmative s5a)
            (author :full-affirmative s6a)
            (author :full-affirmative s7a)
            (s7a :full-affirmative s7b)
            (author :full-affirmative s8a)
            (author :full-affirmative s9a)
            (author :full-negative s10a)
            (author :full-affirmative s11a)
            (author :full-affirmative s12a)
            (author :full-affirmative s13a)
            (s13f :full-affirmative s13g)
            (author :full-affirmative s14a)
            (author :full-affirmative s15a)
            (author :full-affirmative s16a)
            (author :full-affirmative s17a)
            (author :full-affirmative s18a)
            (author :full-affirmative s19a)
            (author :full-affirmative s20a)
            (author :full-affirmative s21a)
            (s21a :full-affirmative s21c)
            (author :full-affirmative s22a)
            (author :full-affirmative s23a)
            (s23a :full-affirmative s23h)
            (author :full-affirmative s24a)
            (author :partial-affirmative s25a)
            (author :full-affirmative s26a)
            (author :full-affirmative s27a)
            (author :full-affirmative s28a)
            (author :full-affirmative s29a)
            (author :full-affirmative s30a)
            (author :full-affirmative s31a)
            (author :full-affirmative s32a)
            (author :full-affirmative s33a)
            (s33a :full-affirmative s33d)
            (author :full-affirmative s34a)
            (author :full-affirmative s35a)
            (author :full-affirmative s36a)
            (author :full-affirmative s37a)
            (author :full-affirmative s38a)
            (author :full-affirmative s39a)
            (author :full-affirmative s40a)
            (author :full-affirmative s41a)
            (author :full-affirmative s42a)
            (s42a :full-affirmative s42c)
            (author :full-affirmative s43a)
            (s43a :full-affirmative s43d)
            (author :full-affirmative s44a)
            (author :full-affirmative s45a)
            (author :full-affirmative s46a)
            (author :full-affirmative s47a)
            (s47b :full-affirmative s47e)
            (author :full-affirmative s48a)
            (author :full-affirmative s49a)
            (s49an :unspecified s49ba)
            (author :full-affirmative s50a)
            (author :full-affirmative s51a)
            (author :full-affirmative s52a)
            (author :full-affirmative s53a)
            (s53a :full-affirmative s53e)
            (author :full-affirmative s54a)
            (s54m :unspecified s54p)
            (author :full-affirmative s55a)
            (author :full-affirmative s56a)
            (author :full-affirmative s57a)
            (s57a :full-affirmative s57d)
            (author :full-affirmative s58a)
            (s58a :full-affirmative s58d)
            (author :full-affirmative s59a)
            (author :full-affirmative s60a))
    :coref ((s1p :same-entity s3g)
            (s3g :same-entity s10g)
            (s1y :same-entity s2y)
            (s2y :same-entity s3e)
            (s2c :same-event s3c)
            (s8r :same-entity s11r)
            (s11x :same-entity s11h)
            (s11x :same-entity s14p)
            (s14p :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s18p)
            (s18p :same-entity s19q)
            (s11r :same-entity s22g)
            (s22g :same-entity s24h)
            (s12t :same-entity s21n)
            (s21n :same-entity s23q)
            (s23q :same-entity s25h)
            (s10g :same-entity s49s)
            (s49s :same-entity s53b)
            (s53b :same-entity s54n)
            (s54n :same-entity s55c)
            (s55c :same-entity s56b)
            (s56b :same-entity s58b)
            (s48i :same-entity s47c)
            (s48n :same-entity s49h)
            (s34n :same-event s35c)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 举行-01
    :ARG0 (s1i2 / individual-person
        :name (s1n / name
            :op1 "亚莉安娜"
            :op2 "·"
            :op3 "格兰德")
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x3 / 歌手
                :place (s1c / country
                    :name (s1n3 / name
                        :op1 "美国")))
            :aspect state))
    :ARG1 (s1x2 / 演唱会)
    :temporal (s1d / date-entity
        :year 2017
        :month 5
        :day 22)
    :place (s1s / sports-facility
        :name (s1n2 / name
            :op1 "英国"
            :op2 "曼彻斯特"
            :op3 "竞技场"))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 爆炸-01
    :temporal (s2x2 / 临近-01
        :ARG0 (s2x3 / 演唱会)
        :ARG1 (s2x4 / 尾声)
        :aspect state)
    :temporal (s2d / date-entity
        :time (s2h / h22m33)
        :timezone (s2x11 / 时间
            :mod (s2x12 / 当地)))
    :cause-of (s2a / and
        :op1 (s2x5 / 死亡-01
            :ARG1 (s2x9 / 人
                :quant 23)
            :aspect performance)
        :op2 (s2x8 / 伤-01
            :ARG1 (s2x10 / 人
                :quant 119)
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3x / 爆炸-01
    :place (s3x2 / 区域
        :mod (s3x3 / 体育场))
    :temporal (s3x4 / 临近-01
        :ARG0 (s3s / show
            :name (s3n / name
                :op1 "“"
                :op2 "危险"
                :op3 "女人"
                :op4 "”"
                :op5 "巡回"
                :op6 "演唱会")
            :ARG1-of (s3i2 / implicit-predicate
                :ARG0 (s3i3 / individual-person
                    :name (s3n2 / name
                        :op1 "格兰德"))))
        :ARG1 (s3x5 / 尾声)
        :aspect state)
    :temporal (s3d / date-entity
        :day (s3x6 / 当晚)
        :time (s3h / h22m33))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 达-01
        :ARG0 (s4x5 / 观众
            :place (s4x6 / 现场))
        :ARG1 (s4x7 / 人
            :quant 21000)
        :degree intensifier
        :aspect state)
    :op2 (s4x2 / 离开-01
        :ARG0 (s4x8 / 人士
            :quant (s4x9 / 大批))
        :ARG1 (s4x11 / 体育场)
        :temporal (s4x10 / 事发-01
            :ARG0 (s4i2 / implicit-argument)
            :aspect performance)
        :aspect activity)
    :op3 (s4x3 / 聚集-01
        :ARG0 s4x8
        :ARG1 (s4x12 / 大堂)
        :aspect state
        :purpose (s4x14 / 购买-01
            :ARG1 (s4x15 / 纪念品)
            :aspect activity)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 宣布-01
        :ARG0 (s5x3 / 警察
            :place (s5l / local-region
                :name (s5n / name
                    :op1 "大"
                    :op2 "曼彻斯特")))
        :ARG1 (s5x4 / 事件)
        :ARG2 (s5x5 / 袭击
            :mod (s5x6 / 恐怖))
        :aspect performance)
    :op2 (s5x2 / 认定-02
        :ARG0 s5x3
        :ARG1 s5x4
        :ARG2 (s5x7 / 攻击-01
            :manner (s5x8 / 自杀-01
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6i2 / identity-91
        :ARG1 (s6t / thing
            :refer-number singular)
        :ARG2 (s6x / 袭击-01
            :mod (s6x2 / 恐怖)
            :place-of (s6a2 / and
                :op1 (s6x3 / 死-01
                    :aspect state)
                :op2 (s6x4 / 伤-01
                    :aspect state)
                :ARG1-of (s6h / have-degree-91
                    :ARG2 (s6x5 / 惨重-01)
                    :ARG3 (s6x6 / 最)
                    :aspect state
                    :range (s6x12 / 以来
                        :op1 (s6e / event
                            :name (s6n4 / name
                                :op1 "伦敦"
                                :op2 "七七"
                                :op3 "爆炸案")))))
            :place (s6c / country
                :name (s6n / name
                    :op1 "英国"))
            :aspect performance)
        :aspect state)
    :op2 (s6i3 / identity-91
        :ARG1 s6t
        :ARG2 (s6x7 / 袭击-01
            :mod (s6x8 / 恐怖)
            :ord (s6o / ordinal-entity
                :value 1
                :range (s6x9 / 以来
                    :op1 (s6x10 / 爆炸案
                        :ARG1-of (s6x11 / 策动-01
                            :ARG0 (s6a3 / armed-organization
                                :name (s6n2 / name
                                    :op1 "临时派"
                                    :op2 "爱尔兰"
                                    :op3 "共和军"))
                            :temporal (s6d / date-entity
                                :year 1996)
                            :aspect performance))))
            :place (s6c2 / city
                :name (s6n3 / name
                    :op1 "曼彻斯特"))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7x / 声称-01
    :ARG0 (s7x2 / 警方)
    :ARG1 (s7a / and
        :op1 (s7x3 / 身亡-01
            :ARG0 (s7x4 / 人
                :quant 23)
            :reason (s7x5 / 爆炸-01)
            :aspect performance)
        :op2 (s7x6 / 受伤-01
            :ARG0 (s7x7 / 人
                :quant 59
                :ARG0-of (s7x8 / 包括-01
                    :ARG1 (s7x9 / 儿童)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x / 包括-01
    :ARG0 (s8x2 / 者
        :ARG0-of (s8x5 / 死-01
            :aspect state))
    :ARG1 (s8x3 / 者
        :ARG0-of (s8x4 / 袭击-01
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 派遣-01
        :ARG0 (s9o / organization
            :name (s9n / name
                :op1 "西北"
                :op2 "救护车"
                :op3 "服务"))
        :ARG1 (s9x4 / 救护车
            :unit (s9x5 / 辆)
            :quant 60)
        :ARG2 (s9x6 / 赶往-01
            :ARG0 (s9s / s9x4)
            :ARG1 (s9x7 / 现场)
            :aspect performance)
        :aspect performance)
    :op2 (s9x8 / 护送-01
        :ARG0 s9x4
        :ARG1 (s9x9 / 人
            :quant 59)
        :ARG2 (s9x10 / 到-01
            :ARG0 s9x9
            :ARG1 (s9x11 / 医院
                :place (s9x12 / 当地))
            :aspect performance)
        :aspect performance)
    :op3 (s9x13 / 救治-01
        :ARG0 s9x4
        :ARG1 (s9x14 / 者
            :ARG0-of (s9x15 / 轻伤-01
                :aspect state))
        :place (s9x16 / 现场)
        :aspect endeavor)
    :op4 (s9i2 / identity-91
        :ARG1 (s9x17 / 人
            :quant 12
            :ARG1-of (s9i3 / include-91
                :ARG2 (s9x2 / 者
                    :ARG0-of (s9x3 / 伤-01
                        :aspect performance)
                    :refer-number plural)))
        :ARG2 (s9x19 / 儿童
            :age (s9x20 / 以下
                :op1 16))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10x / 受伤-01
    :ARG0 (s10i2 / individual-person
        :name (s10n / name
            :op1 "格兰德")
        :ARG1-of (s10i3 / identity-91
            :ARG2 (s10x2 / 歌手)))
    :place (s10x3 / 事件)
    :aspect performance
    :polarity -)

# ::snt 11
# sentence level graph:
(s11x / 认定-02
    :ARG0 (s11x2 / 警方)
    :ARG1 (s11x3 / 者
        :ARG0-of (s11x4 / 袭击-01
            :aspect performance))
    :ARG2 (s11i2 / individual-person
        :name (s11n / name
            :op1 "萨尔曼"
            :op2 "·"
            :op3 "拉马丹"
            :op4 "·"
            :op5 "阿比迪")
        :ARG1-of (s11i3 / identity-91
            :ARG2 (s11x5 / 移民
                :age 22
                :mod (s11x6 / 裔
                    :mod (s11w / world-region
                        :name (s11n2 / name
                            :op1 "中东"))))
            :mod (s11x7 / 籍
                :mod (s11c / country
                    :name (s11n3 / name
                        :op1 "英国")))
            :aspect state)
        :ARG0-of (s11x8 / 引起-01
            :ARG1 (s11x10 / 注意-01
                :ARG0 (s11x11 / 部门
                    :mod (s11x12 / 情报))
                :aspect state)
            :mod (s11x9 / 已)
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 出生-01
        :ARG0 (s12p / person
            :refer-person 3rd
            :refer-number singular)
        :temporal (s12d / date-entity
            :year 1994)
        :place (s12x5 / 家庭
            :mod (s12x6 / 穆斯林)
            :mod (s12c / country
                :name (s12n / name
                    :op1 "利比亚"))
            :quant 1
            :unit (s12x7 / 个)
            :place (s12x8 / 南部
                :part-of (s12c2 / city
                    :name (s12n2 / name
                        :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12x2 / 长大-01
        :ARG0 s12p
        :place (s12c3 / city-district
            :name (s12n3 / name
                :op1 "华里区"))
        :aspect performance)
    :op3 (s12x3 / 住-01
        :ARG0 s12p
        :ARG1 (s12c4 / city-district
            :name (s12n4 / name
                :op1 "法尔洛菲德"))
        :aspect activity)
    :op4 (s12a2 / and
        :op1 (s12x9 / 去-01
            :ARG0 (s12a3 / and
                :op1 (s12i2 / individual-person
                    :name (s12n5 / name
                        :op1 "萨尔曼"))
                :op2 (s12x11 / 弟兄
                    :possessor s12i2))
            :ARG1 (s12r / religious-organization
                :name (s12n6 / name
                    :op1 "迪玆伯里"
                    :op2 "清真寺"))
            :aspect habitual)
        :op2 (s12x10 / 礼拜-00
            :ARG0 s12a3
            :aspect habitual))
    :op5 (s12x4 / 指-02
        :ARG0 (s12x12 / 消息)
        :ARG1 (s12i3 / identity-91
            :ARG1 (s12x13 / 父亲
                :possessor s12a3
                :ARG1-of (s12i4 / identity-91
                    :ARG2 (s12x14 / 保安)
                    :aspect state))
            :ARG2 (s12x15 / 常客
                :ARG0-of (s12i5 / implicit-predicate
                    :ARG1 s12r))
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG2 (s13a / and
        :op1 (s13x / 否认-01
            :ARG0 (s13x3 / 者
                :ARG0-of (s13x4 / 礼拜-00
                    :place (s13x5 / 寺)
                    :aspect habitual))
            :ARG1 (s13x6 / 说法
                :mod (s13x7 / 这)
                :quant 1)
            :aspect performance)
        :op2 (s13x2 / 表示-01
            :ARG0 s13x3
            :ARG1 (s13a2 / and
                :op1 (s13x8 / 知道-01
                    :ARG0 (s13p / person
                        :refer-person 1st
                        :refer-number plural)
                    :ARG1 (s13u / umr-unknown
                        :ARG1-of (s13i2 / identity-91
                            :ARG2 (s13p2 / person
                                :refer-number singular
                                :refer-person 3rd)
                            :aspect state))
                    :quote s13x2
                    :aspect state
                    :polarity -)
                :op2 (s13x9 / 见-01
                    :ARG0 s13p
                    :ARG1 s13p2
                    :mod (s13x11 / 都)
                    :quote s13x2
                    :aspect performance
                    :polarity -))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 加入-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "阿比迪"))
        :ARG1 (s14x5 / 黑帮)
        :aspect performance)
    :op2 (s14x2 / 变成-01
        :ARG0 s14i2
        :ARG2 (s14x3 / 分子
            :mod (s14x4 / 激进
                :aspect state))
        :temporal (s14x6 / 来
            :op1 (s14x7 / 近年))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15x / 布告-00
        :ARG0 (s15x2 / 清真寺)
        :temporal (s15d / date-entity
            :year 2015)
        :mod (s15x3 / 曾)
        :aspect performance
        :topic (s15a / and
            :op1 (s15x15 / 支持-01
                :ARG1 (s15x17 / 反-01
                    :ARG1 (s15x18 / 恐)))
            :op2 (s15x16 / 尊严
                :mod (s15x19 / 生命))))
    :op2 (s15x4 / 震惊-01
        :ARG0 (s15x5 / 抱怨-01
            :ARG0 (s15i2 / individual-person
                :name (s15n / name
                    :op1 "阿比迪"))
            :temporal (s15x6 / 当时)
            :aspect performance)
        :ARG1 (s15x7 / 人
            :ARG0-of (s15x8 / 负责-01))
        :aspect performance)
    :op3 (s15x9 / 继续-01
        :ARG0 s15i2
        :ARG1 (s15x10 / 展现-01
            :ARG0 s15i2
            :ARG1 (s15x11 / 面目
                :mod (s15x12 / 仇恨))
            :aspect performance)
        :temporal (s15x13 / 后
            :op1 (s15x14 / 布告-00
                :aspect performance))
        :aspect activity))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 就读-01
        :ARG0 (s16i2 / individual-person
            :name (s16n / name
                :op1 "阿比迪"))
        :ARG1 (s16s / school
            :name (s16n2 / name
                :op1 "索尔福德"
                :op2 "大学"))
        :temporal (s16d / date-entity
            :year 2014))
    :op2 (s16x2 / 学习-01
        :ARG0 s16i2
        :ARG1 (s16x4 / 管理
            :mod (s16x5 / 工商))
        :temporal s16d)
    :op3 (s16x3 / 开除-01
        :ARG0 s16s
        :ARG1 s16i2
        :temporal (s16x6 / 后)))

# ::snt 17
# sentence level graph:
(s17x / 回到-01
    :ARG0 (s17x2 / 父母)
    :ARG1 (s17c / country
        :name (s17n / name
            :op1 "利比亚"))
    :temporal (s17x3 / 后
        :op1 (s17x4 / 下台-01
            :ARG0 (s17i2 / individual-person
                :name (s17n2 / name
                    :op1 "穆阿迈尔"
                    :op2 "·"
                    :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 成为-01
        :ARG0 (s18x4 / 住处
            :place (s18c / city-district
                :name (s18n2 / name
                    :op1 "法尔洛菲德"))
            :possessor (s18i2 / individual-person
                :name (s18n / name
                    :op1 "阿贝迪")))
        :ARG1 (s18x5 / 重点
            :topic-of (s18x6 / 调查-01
                :ARG0 (s18x7 / 警察)
                :aspect activity))
        :aspect performance)
    :op2 (s18c2 / consecutive
        :op1 (s18x2 / 破-02
            :ARG0 (s18x8 / 警察
                :mod (s18x12 / 武装))
            :ARG1 (s18x9 / 门)
            :instrument (s18x10 / 炸药
                :mod (s18x11 / 遥控-01))
            :aspect performance)
        :op2 (s18x3 / 进入-01
            :ARG0 s18x8
            :ARG1 (s18x13 / 房屋)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19x4 / 被捕-01
        :ARG0 (s19i5 / individual-person
            :name (s19n6 / name
                :op1 "伊斯梅尔")
            :ARG1-of (s19i6 / identity-91
                :ARG2 (s19x6 / 哥哥
                    :age 23
                    :ARG4-of (s19h2 / have-rel-role-91
                        :ARG1 (s19i7 / individual-person
                            :name (s19n5 / name
                                :op1 "阿贝迪"))))
                :aspect state))
        :place (s19x5 / 南部
            :part-of (s19c2 / city
                :name (s19n4 / name
                    :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19x / 关联-01
        :ARG1 (s19x7 / 袭击案)
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 展开-01
        :ARG0 (s20x4 / 警方)
        :ARG1 (s20x5 / 行动-01
            :ARG0 s20x4
            :aspect activity)
        :place (s20x6 / 地点
            :mod (s20x7 / 另外)
            :quant 2
            :unit (s20x8 / 个)
            :place (s20x9 / 南部
                :part-of (s20c / city
                    :name (s20n / name
                        :op1 "曼彻斯特"))))
        :aspect performance
        :mod (s20x19 / 还))
    :op2 (s20x2 / 突袭-01
        :ARG0 s20x4
        :ARG1 (s20x10 / 住址
            :quant 1
            :unit (s20x11 / 个)
            :place (s20c2 / city-district
                :name (s20n2 / name
                    :op1 "华里区")))
        :aspect performance)
    :op3 (s20x3 / 逮捕-01
        :ARG0 s20x4
        :ARG1 (s20x12 / 人士
            :quant 3
            :unit (s20x13 / 名)
            :ARG0-of (s20x14 / 支援-01
                :ARG1 (s20x15 / 网络
                    :part-of (s20x16 / 者
                        :ARG0-of (s20x17 / 袭击-01
                            :aspect performance)))
                :aspect habitual))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21x / 报-01
    :ARG0 (s21x2 / 人员
        :unit (s21x3 / 位)
        :quant 1
        :ARG0-of (s21x4 / 工作-01
            :aspect habitual
            :place (s21x5 / 社区
                :mod (s21x6 / 穆斯林))))
    :ARG1 (s21x7 / 称-02
        :ARG0 s21x2
        :ARG1 (s21x8 / 警告-01
            :ARG0 s21x2
            :ARG1 (s21x9 / 人
                :refer-number plural
                :place (s21c / country
                    :name (s21n / name
                        :op1 "英国")))
            :aspect performance
            :mod (s21x17 / 曾)
            :temporal (s21x18 / 前
                :op1 (s21t / temporal-quantity
                    :quant 5
                    :unit (s21x19 / 年))))
        :ARG2 (s21x10 / 发表-01
            :ARG0 (s21i2 / individual-person
                :name (s21n2 / name
                    :op1 "萨尔曼"))
            :ARG1 (s21x12 / 言论)
            :ARG3 (s21x13 / 声援-01
                :ARG1 (s21x14 / 分子
                    :mod (s21x15 / 恐怖)))
            :mod (s21x16 / 曾)
            :aspect performance))
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22x / 试图-01
    :ARG0 (s22x2 / 机关
        :mod (s22x3 / 情报))
    :ARG1 (s22x11 / 确定-01
        :ARG0 s22x2
        :ARG1 (s22u / umr-choice
            :op1 (s22x12 / 行事-01
                :ARG0 (s22x13 / 者
                    :ARG0-of (s22x14 / 袭击-01
                        :aspect performance))
                :mod (s22x15 / 单独)
                :aspect performance)
            :op2 (s22h / have-role-91
                :ARG1 s22x13
                :ARG2 (s22x16 / 成员
                    :part-of (s22x17 / 网络
                        :mod (s22x18 / 主义
                            :mod (s22x19 / 恐怖))))))
        :aspect process)
    :temporal (s22x4 / 后
        :op1 (s22x5 / 浮现-01
            :ARG0 (s22x6 / 情报
                :ARG1-of (s22i2 / identity-91
                    :ARG2 (s22x7 / 声称-01
                        :ARG2 (s22x8 / 回-01
                            :ARG0 (s22p / person
                                :refer-number singular
                                :refer-person 3rd)
                            :ARG1 (s22c / country
                                :name (s22n / name
                                    :op1 "叙利亚"))
                            :temporal (s22x9 / 最近)
                            :aspect performance
                            :quote s22x7)
                        :aspect performance)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23x / 告诉-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "热拉德"
            :op2 "·"
            :op3 "科隆博")
        :ARG1-of (s23h / have-org-role-91
            :ARG2 (s23g / government-organization
                :name (s23n2 / name
                    :op1 "法国"
                    :op2 "内政"
                    :op3 "部"))
            :ARG3 (s23x2 / 部长)))
    :ARG1 (s23a2 / and
        :op1 (s23x9 / 回来-01
            :ARG1 (s23c5 / country
                :name (s23n9 / name
                    :op1 "叙利亚"))
            :aspect performance
            :quote s23x)
        :op2 (s23x4 / 联系-02
            :ARG1 (s23c2 / country
                :name (s23n4 / name
                    :op1 "伊斯兰国"))
            :aspect state
            :ARG1-of (s23x5 / 证实-01
                :aspect performance
                :quote s23x)
            :ARG1 (s23i3 / individual-person
                :name (s23n5 / name
                    :op1 "萨尔曼"))
            :quote s23x))
    :ARG2 (s23x3 / 电视台
        :place (s23c / country
            :name (s23n3 / name
                :op1 "法国")))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 逮捕-01
        :ARG0 (s24x6 / 当局
            :place (s24c / country
                :name (s24n / name
                    :op1 "叙利亚")))
        :ARG1 (s24x3 / 父亲
            :ARG3-of (s24h / have-rel-role-91
                :ARG2 (s24x4 / 者
                    :ARG0-of (s24x5 / 袭击-01
                        :aspect performance))))
        :temporal (s24d / date-entity
            :day 23
            :month 5)
        :aspect performance)
    :op2 (s24x2 / 逮捕-01
        :ARG0 s24x6
        :ARG1 (s24x7 / 弟弟
            :ARG3-of (s24h2 / have-rel-role-91
                :ARG2 s24x4))
        :temporal (s24d2 / date-entity
            :day 24
            :month 5)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 怀疑-01
    :ARG1 (s25a / and
        :op1 (s25x2 / 策划-01
            :ARG0 (s25x5 / 弟弟)
            :ARG1 (s25x6 / 袭击-01
                :aspect performance)
            :place (s25c / country
                :name (s25n / name
                    :op1 "叙利亚"))
            :aspect performance)
        :op2 (s25x3 / 接触-01
            :ARG0 s25x5
            :ARG1 (s25i2 / individual-person
                :name (s25n2 / name
                    :op1 "萨尔曼"))
            :frequency (s25x7 / 频繁)
            :aspect performance)
        :op3 (s25x4 / 熟知-01
            :ARG0 s25x5
            :ARG1 (s25x8 / 计划-01
                :ARG2 (s25x9 / 案
                    :mod (s25x10 / 爆炸-01
                        :aspect performance)
                    :place (s25s / sports-facility
                        :name (s25n3 / name
                            :op1 "曼彻斯特"
                            :op2 "竞技场")))
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26x / 显示-01
    :ARG0 (s26x2 / 图片
        :ARG1-of (s26x4 / 发表-01
            :ARG0 (s26n / newspaper
                :name (s26n2 / name
                    :op1 "《"
                    :op2 "纽约时报"
                    :op3 "》"))
            :aspect performance)
        :mod (s26x5 / 残片
            :part (s26x6 / 装置
                :ARG0-of (s26x7 / 爆炸-01
                    :aspect process)
                :mod (s26x8 / 简易))))
    :ARG1 (s26x3 / 藏-01
        :ARG1 (s26x9 / 炸药
            :part-of (s26x10 / 炸弹))
        :aspect state
        :place (s26x21 / 中
            :op1 (s26x11 / 容器
                :ARG1-of (s26x12 / 藏-01
                    :aspect performance
                    :place (s26o / or
                        :op1 (s26x16 / 中
                            :op1 (s26x17 / 夹克衫
                                :mod (s26x18 / 黑色)))
                        :op2 (s26x13 / 中
                            :op1 (s26x14 / 背包
                                :mod (s26x15 / 蓝色)))))
                :mod (s26x19 / 轻量级)
                :material (s26x20 / 金属))))
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27h / have-location-91
    :ARG0 (s27x / 者
        :ARG1-of (s27x2 / 受害-01
            :aspect performance)
        :quant (s27x3 / 大多数))
    :ARG1 (s27x4 / 周围
        :op1 (s27x5 / 者
            :ARG0-of (s27x6 / 袭击-01
                :aspect performance)))
    :temporal (s27x7 / 事发-01
        :ARG0 (s27i2 / implicit-argument)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28x / 掀翻-00
        :ARG0 (s28x4 / 冲击力
            :mod (s28x5 / 爆炸))
        :ARG1 (s28x6 / 身躯
            :part (s28x7 / 者
                :ARG0-of (s28x8 / 袭击-01
                    :aspect performance)))
        :aspect performance)
    :op2 (s28x2 / 穿透-00
        :ARG0 s28x6
        :ARG1 (s28x10 / 大门
            :medium-of (s28x9 / 进入-01
                :ARG1 (s28x11 / 竞技场)
                :aspect process))
        :aspect performance)
    :ARG0-of (s28x3 / 暗示-01
        :ARG1 (s28a2 / and
            :op1 (s28x16 / 藏-01
                :ARG1 (s28x19 / 装置
                    :ARG0-of (s28x20 / 爆炸-01
                        :aspect process))
                :place (s28x17 / 中
                    :op1 (s28x18 / 背包))
                :aspect performance)
            :op2 (s28x12 / 推向-01
                :ARG0 s28x19
                :ARG1 s28x7
                :ARG2 (s28x14 / 前)
                :aspect performance
                :temporal (s28x13 / 爆炸-01
                    :aspect performance)))
        :aspect state))

# ::snt 29
# sentence level graph:
(s29x / 发现-01
    :ARG1 (s29x2 / 装置
        :mod (s29x3 / 小型)
        :ARG0-of (s29x4 / 疑似-01
            :ARG1 (s29x5 / 引爆器
                :mod (s29x6 / 手动))
            :aspect state))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30x / 表示-01
    :ARG0 (s30i2 / individual-person
        :name (s30n / name
            :op1 "安珀"
            :op2 "·"
            :op3 "路德")
        :ARG1-of (s30h / have-org-role-91
            :ARG3 (s30x2 / 大臣
                :mod (s30x3 / 内政))))
    :ARG1 (s30a / and
        :op1 (s30x4 / 表示-01
            :ARG0 s30i2
            :ARG1 (s30x5 / 愤怒-01
                :ARG0 s30i2
                :aspect state
                :quote s30x)
            :ARG3 (s30x6 / 泄露-01
                :ARG0 (s30x7 / 媒体
                    :mod (s30x8 / 新闻))
                :ARG1 (s30a2 / and
                    :op1 (s30x9 / 名字
                        :possessor (s30i3 / individual-person
                            :name (s30n2 / name
                                :op1 "阿贝迪")))
                    :op2 (s30x10 / 信息
                        :mod (s30x11 / 绝密)
                        :subtraction s30x9)
                    :ARG1-of (s30x12 / 交给-01
                        :ARG2 (s30a3 / and
                            :op1 (s30x13 / 部门
                                :mod (s30x14 / 情报)
                                :place (s30c / country
                                    :name (s30n3 / name
                                        :op1 "美国")))
                            :op2 (s30x15 / 部门
                                :mod (s30x16 / 情报)
                                :place (s30c2 / country
                                    :name (s30n4 / name
                                        :op1 "法国"))))
                        :aspect performance
                        :quote s30x))
                :ARG0-of (s30x17 / 妨碍-01
                    :ARG1 (s30x18 / 工作
                        :mod (s30x19 / 调查-01
                            :aspect activity))
                    :aspect performance
                    :quote s30x)
                :aspect performance
                :quote s30x
                :temporal (s30x29 / 内
                    :op1 (s30t / temporal-quantity
                        :quant (s30x30 / 数)
                        :unit (s30x31 / 小时)
                        :temporal (s30i4 / implicit-argument
                            :op1 (s30x32 / 案发-01
                                :aspect performance)))))
            :quote s30x
            :aspect performance)
        :op2 (s30x20 / 需要-02
            :ARG1 (s30x21 / 人员
                :ARG0-of (s30x22 / 调查-01
                    :aspect activity
                    :quote s30x))
            :ARG2 (s30x23 / 避免-01
                :ARG0 s30x21
                :ARG1 (s30x24 / 引起-01
                    :ARG1 (s30x25 / 警觉-01
                        :ARG0 (s30x26 / 共犯
                            :ARG3-of (s30h2 / have-rel-role-91
                                :ARG2 (s30x27 / 者
                                    :ARG0-of (s30x28 / 袭击-01
                                        :aspect performance))))
                        :aspect state
                        :quote s30x)
                    :aspect performance
                    :quote s30x)
                :quote s30x
                :aspect performance)
            :aspect state
            :quote s30x))
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31x / 要求-02
    :ARG0 (s31p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s31x2 / 方
        :mod (s31c / country
            :name (s31n / name
                :op1 "美")))
    :ARG2 (s31x3 / 继续-01
        :ARG0 s31x2
        :ARG1 (s31x4 / 泄露-01
            :ARG0 s31x2
            :ARG1 (s31x5 / 信息)
            :aspect process)
        :polarity -
        :aspect activity)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 认为-02
        :ARG1 (s32x3 / 行为
            :mod (s32x4 / 背叛-01
                :ARG0 (s32x6 / 官员
                    :mod (s32x7 / 我行我素)
                    :ARG1-of (s32h / have-org-role-91
                        :ARG2 (s32x8 / 机构
                            :mod (s32x9 / 情报))))
                :aspect performance
                :quote (s32s / s32i2))
            :mod (s32x5 / 这种))
        :ARG2 (s32x10 / 不利-01
            :ARG1 (s32x11 / 成功-01
                :ARG0 (s32x12 / 行动-01
                    :mod (s32x13 / 调查-01
                        :mod (s32x14 / 国际)
                        :aspect activity
                        :quote s32i2)
                    :aspect activity
                    :quote s32i2)
                :aspect process)
            :degree intensifier
            :aspect state
            :quote s32i2)
        :aspect state
        :quote (s32i2 / implicit-predicate))
    :op2 (s32x2 / 表明-01
        :ARG0 s32x3
        :ARG1 (s32x15 / 不断-01
            :ARG0 (s32x16 / 扩大-01
                :ARG1 (s32x17 / 漏洞
                    :mod (s32x18 / 安全))
                :aspect state
                :quote s32i2)
            :aspect state
            :quote s32i2
            :temporal (s32x19 / 正))
        :aspect performance
        :quote s32i2))

# ::snt 33
# sentence level graph:
(s33x / 称-02
    :ARG0 (s33x2 / 报道-01
        :ARG0 (s33c / company
            :name (s33n / name
                :op1 "BBC"))
        :aspect performance)
    :ARG1 (s33a / and
        :op1 (s33x3 / 表示-01
            :ARG0 (s33a2 / and
                :op1 (s33x4 / 政府
                    :place (s33c2 / country
                        :name (s33n2 / name
                            :op1 "英国")))
                :op2 (s33x5 / 警察
                    :place s33c2))
            :ARG1 (s33x6 / 愤怒-01
                :ARG0 s33a2
                :aspect state
                :quote s33x2)
            :temporal (s33x7 / 后
                :op1 (s33x8 / 展示-01
                    :ARG0 (s33x10 / 报纸
                        :place (s33c3 / country
                            :name (s33n3 / name
                                :op1 "美国")))
                    :ARG1 (s33x9 / 照片
                        :topic (s33x11 / 爆炸案
                            :place (s33c4 / city
                                :name (s33n4 / name
                                    :op1 "曼彻斯特")))
                        :mod (s33x12 / 现场))
                    :manner (s33x13 / 明显)
                    :aspect performance
                    :quote s33x2))
            :aspect performance
            :quote s33x2)
        :op2 (s33x14 / 表示-01
            :ARG0 (s33x16 / 主任
                :mod (s33x17 / 警察
                    :ARG0-of (s33x18 / 反-01
                        :ARG1 (s33x19 / 恐))))
            :ARG1 (s33x20 / 摧毁-01
                :ARG0 (s33x21 / 泄露-02
                    :aspect performance)
                :ARG1 (s33a3 / and
                    :op1 (s33x23 / 行动-01
                        :ARG1 (s33x24 / 调查-01
                            :ARG0 s33x17
                            :aspect activity)
                        :aspect activity)
                    :op2 (s33x25 / 自信-01
                        :ARG0 (s33x27 / 者
                            :ARG0-of (s33x28 / 受害-01
                                :aspect performance)))
                    :op3 (s33x26 / 自信-01
                        :ARG0 (s33x29 / 者
                            :ARG0-of (s33x30 / 目击-01
                                :aspect performance))))
                :mod (s33x22 / 无形中)
                :quote s33x2)
            :aspect performance
            :quote s33x2)
        :op3 (s33x15 / 道-01
            :ARG0 (s33x31 / 人士
                :mod (s33x32 / 消息)
                :place (s33g / government-organization
                    :name (s33n5 / name
                        :op1 "白厅")))
            :ARG1 (s33a4 / and
                :op1 (s33x34 / 愤怒-01
                    :ARG0 (s33p / person
                        :refer-person 1st
                        :refer-number plural)
                    :degree intensifier
                    :aspect state
                    :quote s33x15)
                :ARG0 (s33x36 / 接受-01
                    :ARG1 (s33x37 / 行为
                        :mod (s33x38 / 这种))
                    :mod (s33x39 / 绝对)
                    :aspect performance))
            :mod (s33x33 / 补充-01)
            :aspect performance
            :quote s33x2))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 发现-01
        :ARG0 (s34x6 / 警方)
        :ARG1 (s34x7 / 物品
            :ARG0-of (s34x8 / 可疑-01
                :aspect state)
            :place (s34p / park
                :name (s34n / name
                    :op1 "座堂"
                    :op2 "花园")))
        :temporal (s34d / date-entity
            :day (s34x9 / 第二天)
            :time (s34h / h13m32))
        :aspect performance)
    :op2 (s34x2 / 出动-01
        :ARG0 s34x6
        :ARG1 (s34x3 / 小组
            :ARG0-of (s34x4 / 控制-01
                :ARG1 (s34x5 / 爆炸-01
                    :aspect process)
                :aspect activity))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35x / 确认-02
    :ARG1 (s35x2 / 物品)
    :ARG2 (s35x3 / 衣物
        :ARG1-of (s35x4 / 遗留-01
            :ARG2 (s35x5 / 现场)
            :aspect performance))
    :temporal (s35x6 / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36x / 提供-01
    :ARG0 (s36a / and
        :op1 (s36x2 / 居民
            :place (s36c / city
                :name (s36n / name
                    :op1 "曼彻斯特")))
        :op2 (s36x3 / 公司
            :mod (s36x4 / 出租车)))
    :ARG1 (s36a2 / and
        :op1 (s36x5 / 交通
            :mod (s36x7 / 免费))
        :op2 (s36x6 / 住宿
            :mod s36x7))
    :ARG2 (s36x8 / 民众
        :ARG0-of (s36x9 / 滞留-01
            :ARG1 (s36x10 / 演唱会)
            :aspect state))
    :medium (s36c2 / cultural-artifact
        :name (s36n2 / name
            :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 走散-00
    :ARG0 (s37a / and
        :op1 (s37x2 / 父母
            :quant (s37x4 / 许多))
        :op2 (s37x3 / 孩子
            :quant s37x4))
    :place (s37x5 / 演唱会)
    :temporal (s37x6 / 后
        :op1 (s37x7 / 事发-01
            :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x / 提供-02
        :ARG0 (s38x2 / 酒店
            :place (s38x3 / 附近)
            :quant 1
            :unit (s38x4 / 家))
        :ARG2 (s38x5 / 儿童
            :ARG0-of (s38x6 / 走失-00
                :aspect state))
        :ARG3 (s38x12 / 庇护-01
            :ARG0 s38x2
            :ARG1 s38x5
            :aspect performance)
        :aspect performance)
    :op2 (s38x7 / 带到-01
        :ARG0 (s38x13 / 警方)
        :ARG1 (s38x9 / 父母
            :refer-number plural)
        :ARG2 s38x2
        :aspect performance
        :purpose (s38x8 / 认领-00
            :ARG0 s38x9
            :ARG1 (s38x10 / 小孩)
            :aspect performance)))

# ::snt 39
# sentence level graph:
(s39c / consecutive
    :op1 (s39x / 暂停-01
        :ARG1 (s39x6 / 服务-01
            :ARG0 (s39s / station
                :name (s39n / name
                    :op1 "维多利亚站")
                :place (s39c2 / city
                    :name (s39n2 / name
                        :op1 "曼彻斯特"))
                :ARG0-of (s39x7 / 地处-01
                    :ARG1 (s39x11 / 下方
                        :op1 (s39x8 / 竞技场))
                    :mod (s39x9 / 部分)
                    :aspect state))
            :aspect process)
        :aspect state)
    :op2 (s39x2 / 疏散-01
        :ARG1 (s39x10 / 乘客)
        :aspect performance)
    :op3 (s39x3 / 继续-01
        :ARG1 (s39x4 / 关闭-01
            :ARG1 (s39x5 / 车站)
            :aspect state)
        :aspect state))

# ::snt 40
# sentence level graph:
(s40c / consecutive
    :op1 (s40x / 称-01
        :ARG0 (s40i3 / individual-person
            :name (s40n / name
                :op1 "特雷莎"
                :op2 "·"
                :op3 "梅")
            :ARG1-of (s40h / have-org-role-91
                :ARG3 (s40x3 / 首相)))
        :ARG1 (s40x4 / 事件)
        :ARG2 (s40x5 / 袭击-01
            :mod (s40x6 / 恐怖)
            :mod (s40x7 / 骇人听闻)
            :quote s40x
            :aspect performance)
        :aspect state)
    :op2 (s40x2 / 主持-01
        :ARG0 s40i3
        :ARG1 (s40x8 / 委员会
            :topic (s40x9 / 情况
                :manner (s40x10 / 紧急)
                :mod (s40x11 / 民事)))
        :temporal (s40x13 / 第二天
            :temporal (s40x14 / 早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41c / consecutive
    :op1 (s41x / 称-01
        :ARG0 (s41i3 / individual-person
            :name (s41n / name
                :op1 "安迪"
                :op2 "·"
                :op3 "伯纳姆"))
        :ARG1 (s41x3 / 事件)
        :ARG2 (s41x4 / 行为
            :mod (s41x5 / 邪恶)
            :quote s41x)
        :aspect state)
    :op2 (s41x2 / 致敬-01
        :ARG0 s41i3
        :ARG1 (s41a / and
            :op1 (s41x6 / 居民
                :mod (s41x8 / 当地))
            :op2 (s41x7 / 企业
                :mod s41x8)
            :ARG0-of (s41x9 / 帮助-01
                :ARG1 (s41x10 / 者
                    :ARG1-of (s41x11 / 受害-01
                        :aspect performance))
                :aspect performance))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42x / 宣布-01
    :ARG0 (s42p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s42x2 / 举行-01
        :ARG1 (s42x3 / 仪式
            :mod (s42x4 / 守夜))
        :place (s42p2 / park
            :name (s42n / name
                :op1 "阿尔伯特"
                :op2 "广场"))
        :aspect performance
        :temporal (s42x7 / 第二天
            :temporal (s42x8 / 晚上))
        :quote s42x)
    :aspect performance
    :temporal (s42x6 / 后来))

# ::snt 43
# sentence level graph:
(s43x / 宣布-01
    :ARG0 (s43x6 / 党派
        :mod (s43x7 / 各大))
    :ARG1 (s43x2 / 暂停-01
        :ARG0 (s43x3 / 活动
            :ARG1-of (s43i2 / identity-91
                :ARG2 (s43x4 / 竞选
                    :temporal (s43d / date-entity
                        :year 2017)
                    :place (s43c / country
                        :name (s43n / name
                            :op1 "英国"))
                    :mod (s43x5 / 大选))
                :aspect state))
        :aspect state
        :quote s43x)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44x / 表达-01
    :ARG0 (s44i2 / individual-person
        :name (s44n / name
            :op1 "伊丽莎白"
            :op2 "二世")
        :ARG1 (s44h / have-org-role-91
            :ARG3 (s44x9 / 女王)))
    :ARG1 (s44x2 / 同情-01
        :ARG0 s44i2
        :manner (s44x3 / 深切
            :degree intensifier)
        :aspect state
        :quote s44x)
    :affectee (s44x4 / 人
        :refer-number plural
        :ARG1-of (s44x5 / 影响-01
            :ARG0 (s44x6 / 事件
                :mod (s44x7 / 可怕)
                :mod (s44x8 / 这起))
            :aspect performance
            :quote s44x))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45x / 发表-01
        :ARG0 (s45x5 / 作家
            :mod (s45x6 / 专栏
                :topic (s45x7 / 政治)))
        :ARG1 (s45x8 / 推特)
        :temporal (s45x14 / 后
            :op1 (s45x15 / 事发-01
                :ARG0 (s45i2 / implicit-argument)
                :aspect performance))
        :aspect performance)
    :op2 (s45x2 / 称-02
        :ARG0 s45x5
        :ARG1 (s45x9 / 需要-01
            :ARG1 (s45x10 / 寻找-01
                :ARG1 (s45x11 / 方案
                    :ARG0-of (s45x12 / 解决-01
                        :aspect process
                        :quote s45x)
                    :mod (s45x13 / 最终))
                :aspect activity
                :quote s45x)
            :aspect state
            :quote s45x)
        :aspect performance
        :quote s45x)
    :op3 (s45x3 / 认为-02
        :ARG0 (s45x16 / 人
            :mod (s45x17 / 部分))
        :ARG1 (s45x18 / 推特
            :mod (s45x19 / 这)
            :unit (s45x20 / 条)
            :ARG1-of (s45i3 / implicit-argument
                :ARG0 s45x5))
        :ARG2 (s45e / exist-91
            :ARG0 s45x18
            :ARG1 (s45x21 / 嫌疑
                :mod (s45x22 / 煽动-01
                    :ARG0 s45x18
                    :ARG2 (s45x23 / 发动-02
                        :ARG1 (s45x24 / 群体
                            :mod (s45x25 / 穆斯林)
                            :place (s45c / country
                                :name (s45n / name
                                    :op1 "英国")))
                        :ARG2 (s45x26 / 清洗-01
                            :mod (s45x27 / 种族)
                            :aspect process)
                        :aspect process)
                    :aspect activity))
            :aspect state)
        :aspect state)
    :op4 (s45x4 / 惹来-01
        :ARG0 s45x18
        :ARG1 (s45x28 / 非议-01
            :aspect performance)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46x / 举办-01
        :ARG0 (s46s / sports-organization
            :name (s46n / name
                :op1 "欧洲"
                :op2 "足球"
                :op3 "协会"))
        :ARG1 (s46x5 / 仪式
            :manner (s46x6 / 默哀-01
                :aspect performance))
        :purpose (s46x7 / 此)
        :temporal (s46x8 / 前
            :op1 (s46x9 / 开赛-01
                :ARG0 (s46g / game
                    :name (s46n2 / name
                        :op1 "欧霸杯"
                        :op2 "决赛")
                    :temporal (s46d / date-entity
                        :year 2017)
                    :place (s46c / country
                        :name (s46n3 / name
                            :op1 "瑞典"))
                    :ARG1-of (s46i5 / implicit-predicate
                        :ARG0 (s46a3 / and
                            :op1 (s46s5 / sports-organization
                                :name (s46n7 / name
                                    :op1 "曼彻斯特联"
                                    :op2 "足球"
                                    :op3 "俱乐部")
                                :ARG1-of (s46i6 / identity-91
                                    :ARG2 (s46x28 / 球会
                                        :place (s46x29 / 当地))
                                    :aspect state))
                            :op2 (s46s4 / sports-organization
                                :name (s46n6 / name
                                    :op1 "荷兰"
                                    :op2 "阿贾克斯")))))
                :aspect performance))
        :aspect performance)
    :op2 (s46x2 / 加强-01
        :ARG0 s46s
        :ARG1 (s46x10 / 措施
            :place (s46x13 / 周边
                :part-of (s46x14 / 球场))
            :ARG1-of (s46i4 / identity-91
                :ARG2 (s46x11 / 防护-01
                    :aspect performance
                    :mod (s46x12 / 安全))))
        :aspect performance)
    :op3 (s46x3 / 系上-01
        :ARG0 (s46x19 / 球员
            :part-of (s46x20 / 队
                :quant 2
                :ARG1-of (s46i2 / identity-91
                    :ARG2 (s46a2 / and
                        :op1 (s46s2 / sports-organization
                            :name (s46n4 / name
                                :op1 "曼彻斯特联"
                                :op2 "足球"
                                :op3 "俱乐部")
                            :ARG1-of (s46i3 / identity-91
                                :ARG2 (s46x26 / 球会
                                    :place (s46x27 / 当地))
                                :aspect state))
                        :op2 (s46s3 / sports-organization
                            :name (s46n5 / name
                                :op1 "荷兰"
                                :op2 "阿贾克斯")))
                    :aspect state)))
        :ARG1 (s46x17 / 丝带
            :mod (s46x18 / 黑))
        :temporal (s46x15 / 比赛-01
            :aspect performance)
        :manner (s46x16 / 不约而同)
        :aspect performance
        :purpose (s46x4 / 表达-01
            :ARG0 s46x19
            :ARG1 (s46x21 / 哀悼-01
                :ARG1 (s46x22 / 者
                    :ARG0-of (s46x23 / 罹难-01
                        :quote s46x4
                        :aspect performance
                        :cause (s46x24 / 事件
                            :mod (s46x25 / 此))))
                :quote s46x4
                :aspect performance)
            :aspect performance)))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47x / 声明-01
        :ARG0 (s47s / sports-organization
            :name (s47n / name
                :op1 "曼联"))
        :ARG1 (s47h / have-condition-91
            :ARG1 (s47x6 / 举办-01
                :ARG0 s47s
                :ARG1 (s47x7 / 仪式
                    :mod (s47x8 / 游行-01
                        :purpose (s47x9 / 庆祝-01
                            :aspect process)
                        :aspect process))
                :aspect performance
                :polarity -)
            :ARG2 (s47x4 / 顺利-01
                :ARG0 (s47x5 / 夺冠-01
                    :ARG0 s47s
                    :aspect performance)
                :ARG0 s47s
                :aspect state))
        :aspect performance
        :temporal (s47x19 / 之前
            :op1 (s47t / thing
                :refer-number singular
                :refer-person 3rd))
        :mod (s47x23 / 也))
    :op2 (s47x2 / 决议-01
        :ARG0 (s47x12 / 乐团
            :place (s47x13 / 当地
                :op1 (s47c / country
                    :name (s47n2 / name
                        :op1 "瑞典"))))
        :ARG1 (s47x14 / 取消-01
            :ARG0 s47x12
            :ARG1 (s47x300 / 出席-01
                :ARG0 s47x12
                :ARG1 (s47x302 / 演出-01
                    :ARG0 s47x12
                    :mod (s47x303 / 开幕-01
                        :aspect process)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :temporal (s47x10 / 后
            :op1 (s47x11 / 获知-01
                :ARG0 s47x12
                :ARG1 (s47x21 / 事件
                    :ARG1-of (s47i3 / identity-91
                        :ARG2 (s47x22 / 爆炸-01
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op3 (s47x3 / 表示-01
        :ARG1 (s47x20 / 言-01
            :ARG0 (s47i2 / identity-91
                :ARG1 (s47x18 / 这)
                :ARG2 (s47x16 / 时机
                    :temporal-of (s47x17 / 演出-01
                        :aspect process))
                :polarity -
                :aspect state
                :quote s47x3)
            :ARG1 (s47p / person
                :refer-number plural
                :refer-person 1st)
            :aspect state)
        :medium (s47x15 / 声明-01
            :ARG0 s47x12
            :aspect performance)
        :quote s47x12
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48x / 献给-01
        :ARG0 (s48x4 / 球会)
        :ARG1 (s48x5 / 奖杯)
        :ARG2 (s48c / city
            :name (s48n / name
                :op1 "曼彻斯特市"))
        :temporal (s48x6 / 后
            :op1 (s48x7 / 夺冠-01
                :ARG0 (s48s / sports-organization
                    :name (s48n2 / name
                        :op1 "曼联"))
                :place (s48g / game
                    :name (s48n3 / name
                        :op1 "欧霸杯"))
                :aspect performance))
        :aspect performance)
    :op2 (s48x2 / 捐出-01
        :ARG0 (s48a2 / and
            :op1 (s48s2 / sports-organization
                :name (s48n4 / name
                    :op1 "同城"
                    :op2 "劲旅"
                    :op3 "曼彻斯特城"
                    :op4 "足球"
                    :op5 "俱乐部"))
            :op2 s48s)
        :ARG1 (s48m / monetary-quantity
            :quant 1000000
            :unit (s48x10 / 英镑)
            :ARG1-of (s48x11 / 作为-01
                :ARG2 (s48x12 / 基金
                    :mod (s48x13 / 救助-01))
                :aspect state))
        :mod (s48x8 / 亦)
        :manner (s48x9 / 联手-01)
        :aspect performance)
    :op3 (s48x3 / 成为-01
        :ARG0 (s48a3 / and
            :op1 (s48x14 / 关键字
                :ARG1-of (s48i2 / identity-91
                    :ARG2 "ACITYUNITED"
                    :ARG1-of (s48i3 / identity-91
                        :ARG2 (s48x20 / 团结之城)))
                :possessor s48x12)
            :op2 (s48x15 / 作品
                :mod (s48x16 / 相关-01)
                :mod (s48x17 / 图文)
                :ARG1-of (s48x18 / 衍伸-01)))
        :ARG1 (s48x19 / 话题
            :mod (s48x21 / 大))
        :place (s48x22 / 网络
            :mod (s48x23 / 社交))
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / but-91
        :ARG1 (s49h / have-reason-91
            :ARG1 (s49x / 震惊-01
                :ARG0 (s49i2 / individual-person
                    :name (s49n / name
                        :op1 "佩普"
                        :op2 "·"
                        :op3 "瓜迪奥拉")
                    :ARG1-of (s49h2 / have-org-role-91
                        :ARG2 (s49s / sports-organization
                            :name (s49n2 / name
                                :op1 "曼彻斯特城"
                                :op2 "足球"
                                :op3 "俱乐部队"))
                        :ARG3 (s49x4 / 教练
                            :mod (s49x5 / 总))))
                :temporal (s49x6 / 后
                    :op1 (s49x7 / 听闻-01
                        :ARG0 s49i2
                        :ARG1 (s49x8 / 事件
                            :ARG1-of (s49i3 / identity-91
                                :ARG2 (s49x9 / 爆炸案)
                                :aspect state))
                        :aspect performance))
                :degree intensifier
                :aspect state
                :mod (s49x38 / 相当))
            :ARG2 (s49x2 / 参与-01
                :ARG0 (s49p / person
                    :refer-number plural
                    :ARG1-of (s49h3 / have-rel-role-91
                        :ARG2 s49i2
                        :ARG3 (s49x10 / 妻儿)))
                :ARG1 (s49x13 / 演唱会
                    :temporal (s49x14 / 当晚)
                    :ARG1-of (s49i6 / implicit-argument
                        :ARG0 (s49i4 / individual-person
                            :name (s49n3 / name
                                :op1 "亚莉安娜"))
                        :aspect performance))
                :mod (s49x11 / 正好)
                :mod (s49x12 / 也)
                :aspect performance))
        :ARG2 (s49x3 / 得知-01
            :ARG0 s49i2
            :ARG2 (s49x15 / 安然无恙
                :ARG2-of (s49h4 / have-mod-91
                    :ARG1 s49p
                    :aspect state))
            :aspect state))
    :op2 (s49b3 / but-91
        :ARG1 (s49x16 / 表态-01
            :ARG0 s49s
            :ARG1 (s49x17 / 意见
                :mod (s49x18 / 后续)
                :topic (s49x19 / 问题
                    :ARG1-of (s49x20 / 相关-01
                        :ARG2 (s49x21 / 家庭))))
            :aspect performance
            :reason (s49x22 / 伤亡-01
                :ARG1-of (s49x23 / 造成-01
                    :ARG0 s49x9))))
    :op3 (s49b2 / but-91
        :ARG1 (s49x24 / 指定-02
            :ARG0 (s49x25 / 政府
                :place (s49x27 / 当地))
            :ARG1 (s49s2 / sports-facility
                :name (s49n4 / name
                    :op1 "阿提哈德"
                    :op2 "球场")
                :ARG1-of (s49i5 / identity-91
                    :ARG2 (s49x28 / 球场
                        :mod (s49x29 / 主))))
            :ARG2 (s49x26 / 中心
                :mod (s49x30 / 救难
                    :mod (s49x31 / 紧急)))
            :aspect state
            :purpose (s49x32 / 协助-02
                :ARG2 (s49x33 / 安顿-01
                    :ARG1 (s49x34 / 员
                        :ARG0-of (s49x35 / 伤-01
                            :reason s49x9))
                    :aspect performance)
                :aspect process)
            :temporal (s49x36 / 当晚
                :op1 (s49x37 / 事发-01
                    :aspect performance)))))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50x / 取消-01
        :ARG0 (s50s / sports-organization
            :name (s50n / name
                :op1 "切尔西"
                :op2 "足球"
                :op3 "俱乐部")
            :ARG0-of (s50x6 / 拿下-01
                :ARG1 (s50x7 / 冠军
                    :mod (s50x8 / 总))
                :place (s50g / game
                    :name (s50n2 / name
                        :op1 "英格兰"
                        :op2 "超级"
                        :op3 "联赛"))
                :aspect performance
                :temporal (s50x26 / 甫))
            :ARG1-of (s50i2 / include-91
                :ARG2 (s50x9 / 球队
                    :part-of (s50x10 / 决赛)
                    :refer-number plural)))
        :ARG1 (s50x13 / 活动
            :mod (s50x14 / 庆祝-01
                :ARG1 (s50x16 / 夺冠-01))
            :manner (s50x15 / 游街-01)
            :ARG1-of (s50x17 / 预定-01
                :mod (s50x18 / 原本)
                :aspect performance))
        :reason (s50x3 / 事件
            :mod (s50x4 / 突发)
            :unit 1
            :mod (s50x5 / 此))
        :temporal (s50x11 / 前夕
            :op1 (s50x12 / 开赛-01
                :ARG0 (s50g2 / game
                    :name (s50n3 / name
                        :op1 "英格兰"
                        :op2 "足总杯"
                        :op3 "总决赛"))
                :aspect process))
        :aspect performance)
    :op2 (s50x2 / 投入-02
        :ARG0 s50s
        :ARG1 (s50x19 / 资源
            :ARG1-of (s50x24 / 预定-01
                :purpose (s50x23 / 庆祝-01
                    :aspect process)
                :mod (s50x25 / 原本)
                :aspect state))
        :ARG2 (s50x20 / 行列
            :part (s50x21 / 救助-01
                :aspect process)
            :part (s50x22 / 赈灾-01
                :aspect process))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 取消-01
    :ARG0 (s51s / sports-organization
        :name (s51n / name
            :op1 "阿森纳"
            :op2 "足球"
            :op3 "俱乐部")
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x4 / 队伍
                :mod (s51x5 / 决赛)
                :mod (s51x6 / 另)
                :quant 1)))
    :ARG1 (s51x2 / 活动
        :manner (s51x3 / 直播-01
            :aspect process)
        :ARG1-of (s51x7 / 举办-01
            :place (s51s2 / sports-facility
                :name (s51n2 / name
                    :op1 "酋长"
                    :op2 "球场")
                :ARG1-of (s51i3 / identity-91
                    :ARG2 (s51x8 / 主场
                        :possessor s51s)))
            :ARG1-of (s51x9 / 原订-01
                :aspect state)
            :aspect process))
    :reason (s51x10 / 因素
        :topic (s51x11 / 安全))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52x / 成为-01
    :ARG1 (s52s / sports-facility
        :name (s52n / name
            :op1 "千禧"
            :op2 "球场")
        :ARG1-of (s52i2 / identity-91
            :ARG2 (s52x2 / 场地
                :mod (s52x3 / 决赛)
                :place-of (s52e / event
                    :name (s52n2 / name
                        :op1 "2017"
                        :op2 "年"
                        :op3 "欧洲"
                        :op4 "冠军"
                        :op5 "联赛"
                        :op6 "决赛")))))
    :ARG2 (s52x4 / 比赛
        :mod (s52x5 / 足球)
        :ord (s52o / ordinal-entity
            :value 1
            :unit (s52x6 / 个))
        :ARG0-of (s52x7 / 封闭-01
            :ARG1 (s52x8 / 顶棚)
            :ARG1-of (s52h / have-reason-91
                :ARG2 (s52a / and
                    :op1 (s52x9 / 音乐会)
                    :op2 (s52x10 / 球赛
                        :mod (s52x11 / 橄榄)))
                :polarity -)
            :aspect performance))
    :aspect performance
    :reason (s52x12 / 事件
        :mod (s52x13 / 此)
        :quant 1))

# ::snt 53
# sentence level graph:
(s53x / 写道-01
    :ARG0 (s53i2 / individual-person
        :name (s53n / name
            :op1 "亚莉安娜"))
    :ARG1 (s53a / and
        :op1 (s53x2 / 碎-01
            :ARG0 (s53x3 / 心)
            :aspect state
            :quote s53x)
        :op2 (s53x4 / 觉得-01
            :ARG1 (s53x5 / 抱歉-01
                :quote s53x
                :aspect state)
            :manner (s53x6 / 打从心底)
            :aspect state)
        :op3 (s53x7 / 不知-01
            :ARG1 (s53x8 / 说-01
                :ARG1 (s53u / umr-unknown)
                :quote s53x
                :aspect process)
            :aspect state))
    :ARG2 (s53c / cultural-artifact
        :name (s53n2 / name
            :op1 "推特"))
    :temporal (s53i / implicit-argument
        :op1 (s53t / temporal-quantity
            :quant (s53x9 / 几)
            :unit (s53x10 / 小时)
            :temporal (s53x11 / 后
                :op1 (s53x12 / 事发-01
                    :ARG0 (s53i3 / implicit-argument)
                    :aspect performance
                    :modal-strength full-affirmative))))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54x / 确定-01
        :ARG1 (s54x2 / 公司
            :mod (s54x3 / 唱片))
        :ARG2 (s54x4 / 取消-01
            :ARG1 (s54x5 / 演出-01
                :ARG1 (s54x6 / 场次
                    :part (s54e / event
                        :name (s54n / name
                            :op1 "危险"
                            :op2 "尤物"
                            :op3 "世界"
                            :op4 "巡回"))
                    :place (s54c / continent
                        :name (s54n2 / name
                            :op1 "欧洲")))
                :aspect process)
            :aspect performance)
        :aspect state
        :temporal (s54x11 / 其后))
    :op2 (s54x7 / 让-02
        :ARG0 s54x2
        :ARG1 (s54i2 / individual-person
            :name (s54n3 / name
                :op1 "亚莉安娜"))
        :ARG2 (s54a2 / and
            :op1 (s54x8 / 返回-01
                :ARG0 s54i2
                :ARG1 (s54x10 / 家
                    :place (s54s / state
                        :name (s54n4 / name
                            :op1 "佛罗里达"
                            :op2 "州")
                        :place (s54c2 / country
                            :name (s54n5 / name
                                :op1 "美国"))))
                :aspect performance)
            :op2 (s54x9 / 休息-01
                :ARG0 s54i2
                :aspect performance))
        :aspect performance
        :mod (s54x12 / 先)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55x / 搭乘-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "亚莉安娜")
            :ARG2-of (s55x3 / 拍到-01
                :ARG0 (s55x4 / 媒体)
                :aspect performance))
        :ARG1 (s55x5 / 飞机
            :mod (s55x6 / 私人))
        :temporal (s55d / date-entity
            :timezone (s55x7 / 下午)
            :day (s55x8 / 翌日))
        :aspect performance)
    :op2 (s55x2 / 抵-02
        :ARG0 s55i2
        :ARG1 (s55s / state
            :name (s55n2 / name
                :op1 "佛州"))
        :aspect performance)
    :op3 (s55h / have-mod-91
        :ARG1 (s55x9 / 神情
            :possessor s55i2)
        :ARG2 (s55x10 / 憔悴)
        :aspect state)
    :op4 (s55h2 / have-mod-91
        :ARG1 (s55x11 / 眼睛
            :part-of s55i2)
        :ARG2 (s55x12 / 浮肿)
        :aspect state))

# ::snt 56
# sentence level graph:
(s56x / 发表-01
    :ARG0 (s56i2 / individual-person
        :name (s56n / name
            :op1 "亚莉安娜"))
    :ARG1 (s56x2 / 声明-01
        :ARG0 s56i2
        :ARG1 (s56a / and
            :op1 (s56x3 / 愿意-01
                :ARG0 s56i2
                :ARG1 (s56x5 / 支付-01
                    :ARG1 (s56x6 / 费用
                        :mod (s56x7 / 丧葬
                            :mod (s56x8 / 粉丝
                                :ARG0-of (s56x9 / 遇难-01
                                    :aspect state
                                    :quote s56x2)
                                :mod (s56x10 / 所有))))
                    :aspect process
                    :quote s56x2)
                :aspect state
                :quote s56x2)
            :op2 (s56x4 / 举办-01
                :ARG1 (s56x11 / 追思-01
                    :ARG1 s56x8
                    :aspect performance
                    :quote s56x2)
                :aspect performance
                :quote s56x2))
        :aspect performance)
    :aspect performance
    :temporal (s56i3 / implicit-predicate
        :op1 (s56t / temporal-quantity
            :quant 3
            :unit (s56x12 / 天)
            :temporal-of (s56x13 / 后
                :op1 (s56x14 / 事发-01
                    :aspect performance)))))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 宣布-01
        :ARG0 (s57x2 / 公司
            :mod (s57x3 / 唱片))
        :ARG1 (s57x4 / 照常-01
            :ARG0 (s57x5 / 举行-01
                :ARG1 (s57a2 / and
                    :op1 (s57x6 / 演唱会
                        :place (s57x7 / 国家
                            :mod (s57c / continent
                                :name (s57n / name
                                    :op1 "欧洲")))
                        :mod (s57x8 / 部分))
                    :op2 (s57x9 / 巡回-01
                        :ARG1 (s57c2 / continent
                            :name (s57n2 / name
                                :op1 "亚洲"))
                        :aspect process
                        :quote s57x))
                :aspect process
                :quote s57x)
            :aspect state
            :quote s57x)
        :aspect performance))

# ::snt 58
# sentence level graph:
(s58x / 宣布-01
    :ARG0 (s58i2 / individual-person
        :name (s58n / name
            :op1 "亚莉安娜"))
    :ARG1 (s58a / and
        :op1 (s58x2 / 重返-01
            :ARG0 s58i2
            :ARG1 (s58x4 / 地
                :place-of (s58x5 / 发生-01
                    :ARG0 (s58x6 / 事故)
                    :aspect performance
                    :quote s58x)
                :ARG1-of (s58i3 / identity-91
                    :ARG2 (s58c / city
                        :name (s58n2 / name
                            :op1 "曼彻斯特")
                        :mod (s58c2 / country
                            :name (s58n3 / name
                                :op1 "英国")))))
            :aspect performance
            :quote s58x)
        :op2 (s58x3 / 举行-01
            :ARG0 s58i2
            :ARG1 (s58e / event
                :name (s58n4 / name
                    :op1 "公益"
                    :op2 "演唱会"
                    :op3 "One"
                    :op4 "Love"
                    :op5 "Manchester"))
            :aspect performance
            :quote s58x))
    :temporal (s58d / date-entity
        :month 5
        :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59x / 宣布-01
        :ARG1 (s59x2 / 举行-01
            :ARG1 (s59x5 / 演唱会
                :mod (s59x6 / 公益))
            :temporal (s59d2 / date-entity
                :month 6
                :day 4)
            :place (s59s / sports-facility
                :name (s59n / name
                    :op1 "老"
                    :op2 "特拉福德"
                    :op3 "板球场"))
            :aspect performance
            :quote s59x)
        :temporal (s59d / date-entity
            :month 5
            :day 30)
        :aspect performance)
    :op2 (s59x3 / 包括-01
        :ARG0 (s59x7 / 艺人
            :ARG0-of (s59x8 / 演出-01
                :ARG0-of (s59x9 / 共同-01
                    :aspect state
                    :quote s59x)
                :aspect performance
                :quote s59x))
        :ARG1 (s59a2 / and
            :op1 (s59i2 / individual-person
                :name (s59n2 / name
                    :op1 "凯蒂"
                    :op2 "·"
                    :op3 "佩芮"))
            :op2 (s59i4 / individual-person
                :name (s59n4 / name
                    :op1 "麦莉"
                    :op2 "·"
                    :op3 "希拉"))
            :op3 (s59s2 / social-group
                :name (s59n5 / name
                    :op1 "酷玩"
                    :op2 "乐团"))
            :op4 (s59i3 / individual-person
                :name (s59n3 / name
                    :op1 "小"
                    :op2 "贾斯汀"))
            :op5 (s59i5 / individual-person
                :name (s59n6 / name
                    :op1 "亚瑟小子"))
            :op6 (s59i6 / individual-person
                :name (s59n8 / name
                    :op1 "奈尔"
                    :op2 "·"
                    :op3 "霍兰"))
            :op7 (s59i7 / individual-person
                :name (s59n9 / name
                    :op1 "菲瑞"
                    :op2 "·"
                    :op3 "威廉斯"))
            :op8 (s59s3 / social-group
                :name (s59n7 / name
                    :op1 "黑眼"
                    :op2 "豆豆"))
            :op9 (s59s4 / social-group
                :name (s59n10 / name
                    :op1 "接招"
                    :op2 "合唱团")))
        :aspect state
        :quote s59x)
    :op3 (s59x4 / 超过-01
        :ARG0 (s59x10 / 资金
            :ARG1-of (s59x11 / 募得-01
                :aspect performance
                :quote s59x))
        :ARG1 (s59m / monetary-quantity
            :value 2500000
            :unit (s59x12 / 美元))
        :aspect state
        :quote s59x))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60x / 表达-01
        :ARG0 (s60a2 / and
            :op1 (s60x9 / 领导人
                :mod (s60x7 / 国
                    :quant (s60x10 / 多)))
            :op2 (s60x8 / 政府
                :mod s60x7))
        :ARG1 (s60x3 / 慰问-01
            :aspect performance)
        :aspect performance)
    :op2 (s60x2 / 包括-01
        :ARG1 (s60a3 / and
            :op1 (s60c / country
                :name (s60n / name
                    :op1 "亚美尼亚"))
            :op2 (s60c2 / country
                :name (s60n2 / name
                    :op1 "澳大利亚"))
            :op3 (s60c3 / country
                :name (s60n3 / name
                    :op1 "亚塞拜然"))
            :op4 (s60c4 / country
                :name (s60n4 / name
                    :op1 "比利时"))
            :op5 (s60c5 / country
                :name (s60n5 / name
                    :op1 "加拿大"))
            :op6 (s60c6 / country
                :name (s60n6 / name
                    :op1 "中国"))
            :op7 (s60c7 / country
                :name (s60n7 / name
                    :op1 "法国"))
            :op8 (s60c8 / country
                :name (s60n8 / name
                    :op1 "德国"))
            :op9 (s60c9 / country
                :name (s60n9 / name
                    :op1 "希腊"))
            :op10 (s60c10 / country
                :name (s60n10 / name
                    :op1 "匈牙利"))
            :op11 (s60c11 / country
                :name (s60n11 / name
                    :op1 "印度"))
            :op12 (s60c12 / country
                :name (s60n12 / name
                    :op1 "伊朗"))
            :op13 (s60c13 / country
                :name (s60n13 / name
                    :op1 "以色列"))
            :op14 (s60c14 / country
                :name (s60n14 / name
                    :op1 "日本"))
            :op15 (s60c15 / country
                :name (s60n15 / name
                    :op1 "肯亚"))
            :op16 (s60c16 / country
                :name (s60n16 / name
                    :op1 "马来西亚"))
            :op17 (s60c17 / country
                :name (s60n17 / name
                    :op1 "荷兰"))
            :op18 (s60c18 / country
                :name (s60n18 / name
                    :op1 "挪威"))
            :op19 (s60c19 / country
                :name (s60n19 / name
                    :op1 "巴勒斯坦"))
            :op20 (s60c20 / country
                :name (s60n20 / name
                    :op1 "菲律宾"))
            :op21 (s60c21 / country
                :name (s60n21 / name
                    :op1 "俄罗斯"))
            :op22 (s60c22 / country
                :name (s60n22 / name
                    :op1 "新加坡"))
            :op23 (s60c23 / country
                :name (s60n23 / name
                    :op1 "西班牙"))
            :op24 (s60c24 / country
                :name (s60n24 / name
                    :op1 "瑞典"))
            :op25 (s60c25 / country
                :name (s60n25 / name
                    :op1 "美国")))
        :aspect state))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :before s1d)
        (s2x :overlap s2x2)
        (s2x :after s2x5)
        (s2x :after s2x8)
        (s1x :after s2x)
        (s2d :overlap s2x)
        (document-creation-time :before s2d)
        (s3d :overlap s3x)
        (s3d :overlap s3x4)
        (s3d :overlap s3x)
        (document-creation-time :before s3d)
        (document-creation-time :before s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x10)
        (s4x2 :overlap s4x3)
        (s4x3 :overlap s4x14)
        (s4x10 :after s5x)
        (s5x :overlap s5x2)
        (s5x2 :before s5x7)
        (s5x7 :overlap s5x8)
        (document-creation-time :after s6i2)
        (s6i2 :overlap s6x)
        (s6x :after s6x3)
        (s6x :after s6x4)
        (s6x :after s6h)
        (s6i2 :overlap s6i3)
        (s6i3 :overlap s6x7)
        (s6x7 :before s6x11)
        (document-creation-time :before s6d)
        (s7x :before s7x3)
        (s7x3 :before s7x5)
        (s7x :before s7x6)
        (s7x6 :overlap s7x8)
        (s6x7 :after s7x)
        (s8x5 :before s8x4)
        (document-creation-time :overlap s8x)
        (s6x7 :after s9x)
        (s9x :overlap s9x6)
        (s9x6 :after s9x8)
        (s9x8 :overlap s9x10)
        (s9x8 :overlap s9x13)
        (s9x13 :before s9x15)
        (s9x13 :overlap s9i2)
        (s9i2 :overlap s9i3)
        (s9i3 :before s9x3)
        (document-creation-time :before s10x)
        (document-creation-time :before s11x)
        (s11x :before s11x4)
        (s11x :overlap s11i3)
        (s11x :before s11x8)
        (s11x8 :overlap s11x10)
        (document-creation-time :before s12x)
        (s12x :after s12x2)
        (s12x2 :overlap s12x9)
        (s12x9 :overlap s12x10)
        (document-creation-time :before s12x4)
        (s12x4 :overlap s12i3)
        (s12i3 :overlap s12i4)
        (document-creation-time :before s12d)
        (s12x4 :after s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x2)
        (s13x2 :overlap s13x8)
        (s13x8 :overlap s13x9)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s15d :overlap s15x)
        (document-creation-time :before s15d)
        (s15x :after s15x4)
        (s15x4 :before s15x5)
        (s15x5 :overlap s15x8)
        (s15x4 :after s15x9)
        (s15x9 :overlap s15x10)
        (s15x10 :before s15x14)
        (s16d :overlap s16x)
        (document-creation-time :before s16d)
        (s16x :overlap s16x2)
        (s16x2 :after s16x3)
        (document-creation-time :before s17x)
        (s17x :before s17x4)
        (document-creation-time :before s18x)
        (s18x :overlap s18x6)
        (s18x6 :overlap s18x2)
        (s18x2 :overlap s18x3)
        (document-creation-time :before s19x4)
        (s19x4 :overlap s19x)
        (document-creation-time :before s20x)
        (s20x :overlap s20x5)
        (s20x5 :overlap s20x2)
        (s20x2 :overlap s20x3)
        (s20x3 :before s20x14)
        (s20x14 :overlap s20x17)
        (document-creation-time :before s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (s21x7 :before s21x8)
        (s21x8 :before s21x10)
        (s21x10 :overlap s21x13)
        (document-creation-time :before s22x)
        (s22x :overlap s22x11)
        (s22x11 :before s22x12)
        (s22x12 :overlap s22x14)
        (s22x12 :overlap s22h)
        (s22x11 :before s22x5)
        (s22x5 :overlap s22x7)
        (s22x7 :before s22x8)
        (document-creation-time :before s23x)
        (s23x :after s23x9)
        (s23x9 :overlap s23x4)
        (s23x4 :overlap s23x5)
        (s24d :overlap s24x)
        (s24d2 :overlap s24x2)
        (document-creation-time :before s24d)
        (document-creation-time :before s24d2)
        (s24x :after s24x2)
        (document-creation-time :before s25x)
        (s25x :before s25x2)
        (s25x2 :after s25x6)
        (s25x2 :overlap s25x3)
        (s25x3 :overlap s25x4)
        (s25x4 :overlap s25x8)
        (s25x8 :after s25x10)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (s26x4 :before s26x7)
        (s26x :before s26x3)
        (s26x3 :overlap s26x12)
        (document-creation-time :before s27h)
        (s27h :overlap s27x2)
        (s27x2 :before s27x6)
        (s27x6 :overlap s27x7)
        (s28x :before s28x8)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x3)
        (s28x3 :before s28x16)
        (s28x3 :before s28x12)
        (s28x12 :overlap s28x13)
        (document-creation-time :before s29x)
        (s29x :overlap s29x4)
        (document-creation-time :before s30x)
        (s30x :overlap s30x4)
        (s30x4 :overlap s30x5)
        (s30x5 :before s30x6)
        (s30x6 :before s30x12)
        (s30x6 :after s30x17)
        (s30x6 :before s30x32)
        (s30x :overlap s30x20)
        (s30x20 :overlap s30x22)
        (s30x20 :overlap s30x23)
        (s30x23 :overlap s30x24)
        (s30x24 :overlap s30x25)
        (s30x25 :before s30x28)
        (s30x :overlap s31x)
        (s31x :overlap s31x3)
        (s31x :before s31x4)
        (s32x :before s32x4)
        (s32x :overlap s32x10)
        (s32x10 :overlap s32x11)
        (s32x11 :overlap s32x12)
        (s32x12 :overlap s32x13)
        (s32x :overlap s32x2)
        (s32x2 :overlap s32x15)
        (s32x15 :overlap s32x16)
        (document-creation-time :before s33x)
        (s33x :overlap s33x2)
        (s33x :overlap s33x3)
        (s33x3 :overlap s33x6)
        (s33x6 :before s33x8)
        (s33x :before s33x14)
        (s33x14 :before s33x20)
        (s33x20 :before s33x21)
        (s33x20 :overlap s33x23)
        (s33x23 :overlap s33x24)
        (s33x20 :before s33x28)
        (s33x20 :before s33x30)
        (s34d :overlap s34x)
        (document-creation-time :before s34d)
        (s34x :overlap s34x8)
        (s34x :after s34x2)
        (s34x2 :overlap s34x4)
        (s34x :after s35x)
        (s35x :before s35x4)
        (document-creation-time :before s36x)
        (s36x :overlap s36x9)
        (document-creation-time :before s37x)
        (s37x :before s37x7)
        (s37x :after s38x)
        (s38x :before s38x6)
        (s38x :overlap s38x12)
        (s38x :after s38x7)
        (s38x7 :after s38x8)
        (s37x7 :before s39x)
        (s39x :overlap s39x6)
        (s39x :before s39x2)
        (s39x2 :before s39x3)
        (s39x3 :overlap s39x4)
        (document-creation-time :before s40x)
        (s40x :after s40x2)
        (document-creation-time :before s41x)
        (s41x :overlap s41x2)
        (s41x2 :before s41x9)
        (s41x9 :before s41x11)
        (s41x2 :after s42x)
        (s42x :after s42x2)
        (s42x7 :overlap s42x)
        (document-creation-time :before s43x)
        (document-creation-time :before s43d)
        (s43x :overlap s43x2)
        (document-creation-time :before s44x)
        (s44x :overlap s44x2)
        (s44x2 :before s44x5)
        (document-creation-time :before s45x)
        (s45x :before s45x15)
        (s45x :overlap s45x2)
        (s45x2 :overlap s45x9)
        (s45x9 :overlap s45x10)
        (s45x10 :overlap s45x12)
        (s45x2 :after s45x3)
        (s45x3 :overlap s45e)
        (s45e :overlap s45x22)
        (s45x22 :overlap s45x23)
        (s45x23 :overlap s45x26)
        (s45x3 :overlap s45x4)
        (s45x4 :overlap s45x28)
        (document-creation-time :before s46x)
        (s46x :overlap s46x6)
        (s46x :before s46x9)
        (s46x :overlap s46x2)
        (s46x2 :overlap s46x11)
        (s46x2 :overlap s46x3)
        (s46x3 :overlap s46x15)
        (s46x15 :overlap s46x4)
        (s46x4 :overlap s46x21)
        (s46x21 :before s46x23)
        (document-creation-time :before s46d)
        (s46x9 :before s47x)
        (s47x :after s47x6)
        (s47x6 :overlap s47x9)
        (s47x :after s47x4)
        (s47x4 :overlap s47x5)
        (document-creation-time :before s47x2)
        (s47x2 :overlap s47x14)
        (s47x14 :overlap s3x2)
        (s3x2 :overlap s47x303)
        (s47x2 :before s47x11)
        (s47x11 :before s47x22)
        (s47x2 :overlap s47x3)
        (s47x3 :overlap s47x18)
        (s47x3 :overlap s47x15)
        (s48x :after s48x7)
        (s48x :overlap s48x2)
        (s48x2 :overlap s48x11)
        (s48x11 :overlap s48x13)
        (document-creation-time :before s48x3)
        (s48x3 :overlap s48x16)
        (s48x16 :overlap s48x18)
        (document-creation-time :before s49x)
        (s49x :before s49x7)
        (s49x :before s49x2)
        (s49x2 :after s49x3)
        (s49x2 :after s49x3)
        (s49x3 :overlap s49h4)
        (s49x3 :after s49x16)
        (s49x16 :overlap s49x20)
        (s49x16 :before s49x22)
        (s49x22 :overlap s49x23)
        (document-creation-time :before s49x24)
        (s49x24 :after s49x32)
        (s49x32 :overlap s49x33)
        (s49x33 :before s49x35)
        (s49x24 :before s49x37)
        (document-creation-time :before s50x)
        (s50x :before s50x6)
        (s50x :overlap s50x14)
        (s50x14 :before s50x16)
        (s50x14 :overlap s50x15)
        (s50x15 :before s50x17)
        (s50x :after s50x12)
        (s50x :overlap s50x2)
        (s50x2 :before s50x24)
        (s50x24 :after s50x23)
        (s50x2 :overlap s50x21)
        (s50x21 :overlap s50x22)
        (document-creation-time :before s51x)
        (s51x :overlap s51x3)
        (s51x3 :overlap s51x7)
        (s51x7 :before s51x9)
        (document-creation-time :before s52x)
        (s52x :overlap s52x7)
        (document-creation-time :before s53x)
        (s53x :overlap s53x2)
        (s53x2 :overlap s53x4)
        (s53x4 :overlap s53x7)
        (s53x :before s53x12)
        (document-creation-time :before s54x)
        (s54x :overlap s54x4)
        (s54x4 :after s54x5)
        (s54x :overlap s54x7)
        (s54x7 :overlap s54x8)
        (s54x8 :overlap s54x9)
        (document-creation-time :before s55x)
        (s55x :overlap s55x3)
        (s55x :after s55x2)
        (s55x2 :overlap s55h)
        (s55h :overlap s55h2)
        (document-creation-time :before s55d)
        (document-creation-time :before s57x)
        (s57x :after s57x4)
        (s57x4 :overlap s57x5)
        (s57x5 :overlap s57x9)
        (document-creation-time :before s58d)
        (s58d :overlap s58x)
        (s58x :after s58x2)
        (s58x2 :before s58x5)
        (s58x :overlap s58x3)
        (s59d :overlap s59x)
        (s59d2 :overlap s59x2)
        (s59d2 :before s59d)
        (s59x2 :overlap s59x3)
        (s59x3 :overlap s59x8)
        (s59x8 :overlap s59x9)
        (document-creation-time :before s59x4)
        (document-creation-time :before s59d)
        (s59x4 :overlap s59x11)
        (document-creation-time :before s60x)
        (s60x :overlap s60x2))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x4)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x10)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x7)
        (author :full-affirmative s5x2)
        (root :modal author)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x4)
        (author :full-affirmative s6h)
        (author :full-affirmative s6x)
        (author :full-affirmative s6i2)
        (author :full-affirmative s6x11)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6i3)
        (root :modal author)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x8)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x10)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x15)
        (author :full-affirmative s9x13)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9x3)
        (root :modal author)
        (author :full-negative s10x)
        (root :modal author)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11i3)
        (author :full-affirmative s11x10)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x2)
        (author :full-affirmative s12x3)
        (author :full-affirmative s12x9)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12i4)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x4)
        (root :modal author)
        (s13x3 :full-affirmative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13i2)
        (author :full-affirmative s13x3)
        (s13x3 :full-negative s13x8)
        (s13x3 :full-negative s13x9)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x3)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x5)
        (author :full-affirmative s15x4)
        (author :full-affirmative s15x10)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x9)
        (root :modal author)
        (author :full-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18x)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x3)
        (root :modal author)
        (author :full-affirmative s19i6)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x7)
        (author :full-affirmative s19x)
        (root :modal author)
        (author :full-affirmative s20x5)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x2)
        (author :full-affirmative s20x17)
        (author :full-affirmative s20x14)
        (author :full-affirmative s20x3)
        (author :neutral-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x7)
        (author :full-affirmative s21x15)
        (author :full-affirmative s21x6)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x8)
        (author :full-affirmative s21x9)
        (s21x9 :full-affirmative s21x4)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x19)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x9)
        (author :full-affirmative s21x2)
        (s21x2 :full-affirmative s21x7)
        (s21x7 :unspecified s21x8)
        (s21x2 :full-affirmative s21x7)
        (s21x7 :unspecified s21x10)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x14)
        (author :full-affirmative s22x12)
        (author :neutral-affirmative s22x11)
        (author :neutral-affirmative s22x8)
        (author :full-affirmative s22x7)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (s22x2 :full-affirmative s22x)
        (s22x :unspecified s22x11)
        (author :neutral-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x2)
        (root :modal author)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (author :full-affirmative s23x4)
        (root :modal author)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (root :modal author)
        (author :full-affirmative s25x6)
        (author :neutral-affirmative s25x2)
        (author :neutral-affirmative s25x3)
        (author :full-affirmative s25x10)
        (author :neutral-affirmative s25x4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x8)
        (root :modal author)
        (author :full-affirmative s26x4)
        (author :full-affirmative s26x7)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x3)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x12)
        (root :modal author)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27x7)
        (root :modal author)
        (author :full-affirmative s28x8)
        (author :full-affirmative s28x)
        (author :full-affirmative s28x17)
        (author :neutral-affirmative s28x12)
        (author :full-affirmative s28x20)
        (author :full-affirmative s28x18)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x9)
        (author :full-affirmative s28x2)
        (author :neutral-affirmative s28x16)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (root :modal author)
        (author :neutral-affirmative s29x4)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x4)
        (root :modal author)
        (s30i2 :full-affirmative s30x5)
        (author :full-affirmative s30x12)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x19)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x17)
        (author :full-affirmative s30i2)
        (s30i2 :full-affirmative s30x6)
        (author :full-affirmative s30x32)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x4)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x22)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x28)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x25)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x24)
        (author :full-affirmative s30i2)
        (s30i2 :full-affirmative s30x23)
        (author :full-affirmative s30x20)
        (author :full-affirmative s30i2)
        (author :full-affirmative s30x)
        (author :full-affirmative s30i2)
        (root :modal author)
        (s31p :full-affirmative s31x4)
        (author :full-negative s31x3)
        (author :full-negative s31p)
        (author :full-affirmative s31x)
        (author :full-affirmative s31p)
        (root :modal author)
        (s32x6 :full-affirmative s32x4)
        (author :full-affirmative s32x13)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x12)
        (author :full-affirmative s32x6)
        (s32x6 :full-affirmative s32x11)
        (author :full-affirmative s32x10)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x6)
        (s32x6 :full-affirmative s32x16)
        (author :full-affirmative s32x15)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x6)
        (root :modal author)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x2)
        (s33x2 :full-affirmative s33x6)
        (author :full-affirmative s33x8)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x3)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x21)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x23)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x28)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x30)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x14)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x34)
        (author :full-affirmative s33x2)
        (author :neutral-negative s33x36)
        (author :neutral-negative s33x2)
        (author :full-affirmative s33x15)
        (author :full-affirmative s33x2)
        (author :full-affirmative s33x)
        (author :full-affirmative s33x2)
        (root :modal author)
        (author :neutral-affirmative s34x8)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x5)
        (author :full-affirmative s34x4)
        (author :full-affirmative s34x2)
        (author :full-affirmative s34x8)
        (root :modal author)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36x7)
        (author :full-affirmative s36x9)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x6)
        (author :full-affirmative s38x12)
        (author :full-affirmative s38x)
        (author :full-affirmative s38x7)
        (author :full-affirmative s38x8)
        (root :modal author)
        (author :full-affirmative s39x7)
        (author :full-affirmative s39x6)
        (author :full-affirmative s39x)
        (author :full-affirmative s39x2)
        (author :full-affirmative s39x4)
        (author :full-affirmative s39x3)
        (author :full-affirmative s39s)
        (s39s :full-affirmative s39x)
        (s39x :unspecified s39x6)
        (author :full-affirmative s39s)
        (author :full-affirmative s39s)
        (s39s :full-affirmative s39x3)
        (s39x3 :unspecified s39x4)
        (author :full-affirmative s39s)
        (root :modal author)
        (author :full-affirmative s40h)
        (author :full-affirmative s40i3)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x)
        (root :modal author)
        (s41i3 :full-affirmative s41x5)
        (author :full-affirmative s41x11)
        (author :full-affirmative s41x9)
        (author :full-affirmative s41x2)
        (author :full-affirmative s41i3)
        (author :full-affirmative s41x)
        (root :modal author)
        (author :full-affirmative s42x2)
        (author :full-affirmative s42x)
        (s42p :full-affirmative s42x2)
        (author :full-affirmative s42p)
        (root :modal author)
        (author :neutral-affirmative s43x4)
        (author :neutral-affirmative s43x6)
        (s43x6 :full-affirmative s43x2)
        (author :full-affirmative s43x)
        (author :full-affirmative s43x6)
        (author :full-affirmative s43i2)
        (root :modal author)
        (s44i2 :full-affirmative s44x2)
        (author :full-affirmative s44x5)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2)
        (root :modal author)
        (author :full-affirmative s45x15)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x)
        (author :full-affirmative s45x5)
        (s45x5 :full-affirmative s45x12)
        (author :full-affirmative s45x10)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x9)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x2)
        (author :full-affirmative s45x5)
        (author :neutral-affirmative s45x26)
        (author :neutral-affirmative s45x5)
        (s45x5 :neutral-affirmative s45x23)
        (author :neutral-affirmative s45x22)
        (author :neutral-affirmative s45x5)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x3)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x28)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x4)
        (author :full-affirmative s45x5)
        (root :modal author)
        (author :full-affirmative s46x6)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x9)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x11)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x2)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x15)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x3)
        (author :full-affirmative s46s)
        (s46s :full-affirmative s46x23)
        (author :full-affirmative s46x21)
        (author :full-affirmative s46s)
        (author :full-affirmative s46x4)
        (author :full-affirmative s46s)
        (author :full-affirmative s46i6)
        (author :full-affirmative s46i3)
        (author :full-affirmative s46i2)
        (root :modal author)
        (author :full-affirmative s47x9)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x8)
        (author :full-affirmative s47s)
        (author :full-negative s47x6)
        (author :full-negative s47s)
        (author :neutral-affirmative s47x5)
        (author :neutral-affirmative s47s)
        (author :neutral-affirmative s47x4)
        (author :neutral-affirmative s47s)
        (author :full-affirmative s47x)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x303)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x302)
        (author :full-affirmative s47s)
        (author :full-negative s47x300)
        (author :full-negative s47s)
        (s47s :full-affirmative s47x14)
        (author :full-affirmative s47x11)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x2)
        (author :full-affirmative s47s)
        (author :full-negative s47x18)
        (author :full-negative s47s)
        (s47s :full-negative s47i2)
        (s47s :full-affirmative s47x15)
        (author :full-affirmative s47x3)
        (author :full-affirmative s47s)
        (author :full-affirmative s47x22)
        (author :full-affirmative s47i3)
        (root :modal author)
        (author :full-affirmative s48x7)
        (author :full-affirmative s48x)
        (author :full-affirmative s48x11)
        (author :full-affirmative s48x2)
        (author :full-affirmative s48x3)
        (root :modal author)
        (author :full-affirmative s49i3)
        (author :full-affirmative s49x7)
        (author :full-affirmative s49x)
        (author :full-affirmative s49i6)
        (author :full-affirmative s49x2)
        (author :full-affirmative s49h4)
        (author :full-affirmative s49x3)
        (author :full-negative s49x16)
        (author :full-affirmative s49x24)
        (author :full-affirmative s49x33)
        (author :full-affirmative s49x32)
        (author :full-affirmative s49x37)
        (root :modal author)
        (author :full-affirmative s50x6)
        (author :full-affirmative s50x17)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50x12)
        (author :full-affirmative s50x)
        (author :full-affirmative s50x23)
        (author :full-affirmative s50x24)
        (author :full-affirmative s50x21)
        (author :full-affirmative s50x22)
        (author :full-affirmative s50x2)
        (root :modal author)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51x9)
        (author :full-affirmative s51x7)
        (author :full-affirmative s51x)
        (root :modal author)
        (author :full-affirmative s52x7)
        (author :full-affirmative s52x)
        (root :modal author)
        (s53i2 :full-affirmative s53x2)
        (author :full-affirmative s53x5)
        (author :full-affirmative s53i2)
        (s53i2 :full-affirmative s53x4)
        (author :full-affirmative s53x8)
        (author :full-affirmative s53i2)
        (s53i2 :full-affirmative s53x7)
        (author :full-affirmative s53x)
        (author :full-affirmative s53i2)
        (root :modal author)
        (author :full-affirmative s54x5)
        (author :full-affirmative s54x4)
        (author :full-affirmative s54x)
        (author :full-affirmative s54x8)
        (author :full-affirmative s54x9)
        (author :full-affirmative s54x7)
        (root :modal author)
        (author :full-affirmative s55x3)
        (author :full-affirmative s55x)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55h)
        (author :full-affirmative s55h2)
        (root :modal author)
        (s56i2 :full-affirmative s56x9)
        (author :full-affirmative s56x5)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x3)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x11)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x4)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x2)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x)
        (author :full-affirmative s56i2)
        (author :full-affirmative s56x14)
        (root :modal author)
        (s57x2 :full-affirmative s57x9)
        (author :full-affirmative s57x5)
        (author :full-affirmative s57x2)
        (author :full-affirmative s57x4)
        (author :full-affirmative s57x2)
        (author :full-affirmative s57x)
        (author :full-affirmative s57x2)
        (root :modal author)
        (s58i2 :full-affirmative s58x5)
        (author :full-affirmative s58x2)
        (author :full-affirmative s58i2)
        (author :full-affirmative s58x3)
        (author :full-affirmative s58i2)
        (author :full-affirmative s58x)
        (author :full-affirmative s58i2)
        (root :modal author)
        (s59x7 :full-affirmative s59x2)
        (author :full-affirmative s59x)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x9)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x8)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x3)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x11)
        (author :full-affirmative s59x7)
        (author :full-affirmative s59x4)
        (author :full-affirmative s59x7)
        (root :modal author)
        (author :full-affirmative s60x3)
        (author :full-affirmative s60x)
        (author :full-affirmative s60x2))
    :coref ((s1x2 :same-entity s2x3)
        (s2x :same-event s3x)
        (s1i2 :same-entity s3i3)
        (s2x3 :same-entity s3s)
        (s3x3 :same-entity s4x11)
        (s3x :same-event s4x10)
        (s4x10 :same-event s5x4)
        (s4x10 :same-event s5x7)
        (s5x4 :same-event s6x)
        (s5x4 :same-event s6x7)
        (s6x7 :same-event s7x5)
        (s6x3 :same-event s7x3)
        (s7x3 :same-event s8x5)
        (s6x7 :same-event s8x4)
        (s3i3 :same-entity s10i2)
        (s3x :same-event s10x3)
        (s8x3 :same-entity s11x3)
        (s11i2 :same-entity s12p)
        (s11i2 :same-entity s13p)
        (s13p2 :same-entity s14i2)
        (s14i2 :same-entity s15i2)
        (s15i2 :same-entity s16i2)
        (s12c4 :same-entity s18c)
        (s12x11 :subset-of s19x6)
        (s19i7 :same-entity s20x16)
        (s20x16 :same-entity s21i2)
        (s21i2 :same-entity s22p)
        (s5x7 :same-event s22x14)
        (s21i2 :same-entity s22x13)
        (s22c :same-entity s23c5)
        (s17x2 :subset-of s24x3)
        (s12x11 :subset-of s24x7)
        (s22x14 :same-event s24x5)
        (s24x7 :same-entity s25x5)
        (s24x4 :same-entity s25i2)
        (s4x11 :same-entity s25s)
        (s3x :same-event s25x10)
        (s25x6 :same-event s25x10)
        (s24c :same-entity s25c)
        (s3x :same-event s26x7)
        (s26x7 :same-event s27x7)
        (s25i2 :same-entity s27x5)
        (s27x6 :same-event s28x8)
        (s27x5 :same-entity s28x7)
        (s27x7 :same-event s28x13)
        (s25s :same-entity s28x11)
        (s28x7 :same-entity s30x27)
        (s28x7 :same-entity s30i3)
        (s30x :same-event s32i2)
        (s26x4 :same-event s33x8)
        (s25x9 :same-event s33x11)
        (s26x2 :same-entity s33x9)
        (s20c :same-entity s33c4)
        (s3s :same-event s36x10)
        (s33c4 :same-entity s36c)
        (s30x32 :same-event s37x7)
        (s36x10 :same-event s37x5)
        (s37x3 :same-entity s38x5)
        (s37x2 :same-entity s38x9)
        (s28x11 :same-entity s39x8)
        (s39s :same-entity s39x5)
        (s33x11 :same-event s40x4)
        (s3x :same-event s41x3)
        (s33x27 :same-entity s41x10)
        (s33x28 :same-event s41x11)
        (s3x :same-event s44x6)
        (s44x6 :same-event s45x15)
        (s45x2 :same-event s45x18)
        (s44x6 :same-event s45i2)
        (s7x3 :same-event s46x23)
        (s46s2 :same-entity s47s)
        (s46x9 :same-event s47x20)
        (s46x24 :same-event s47x21)
        (s36c :same-entity s48c)
        (s47s :same-entity s48s)
        (s46g :same-event s48g)
        (s48s :same-entity s49s)
        (s47x21 :same-event s49x8)
        (s37x5 :same-event s49x13)
        (s10i2 :same-entity s49i4)
        (s47x22 :same-event s49x37)
        (s49x9 :same-event s50x3)
        (s49x8 :same-event s50x3)
        (s50x3 :same-event s52x12)
        (s1i2 :same-entity s53i2)
        (s52x12 :same-event s53i3)
        (s53i2 :same-entity s54i2)
        (s54i2 :same-entity s55i2)
        (s55i2 :same-entity s56i2)
        (s49x37 :same-event s56x14)
        (s54x2 :same-entity s57x2)
        (s56i2 :same-entity s58i2)
        (s20c :same-entity s58c)))

### Differences between run 1 and the gold

Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: 爆炸-01 :temporal 临近-01; 伤-01 :ARG1 人
  you have, the gold does not: and :op1 临近-01; and :op2 爆炸-01; and; 伤-01 :ARG0 人
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 爆炸-01 :temporal 临近-01; 临近-01 :ARG0 show; show; show :name name; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person; date-entity :day 当晚
  you have, the gold does not: and; and :op1 临近-01; 临近-01 :ARG0 event; event; event :name name; event :possessor individual-person; 临近-01 :temporal 当晚; and :op2 爆炸-01
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 观众 :place 现场; 达-01 :degree intensifier; 离开-01 :temporal 事发-01; 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance; 离开-01 :aspect activity; 聚集-01 :ARG1 大堂; 聚集-01 :aspect state
  you have, the gold does not: 观众 :mod 现场; 离开-01 :temporal 时; 时; 时 :op1 发生-01; 发生-01; 发生-01 :aspect performance; 离开-01 :aspect process; 聚集-01 :place 大堂; 购买-01 :ARG0 人士; 聚集-01 :aspect process
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 宣布-01 :ARG1 事件; 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 攻击-01 :manner 自杀-01; 自杀-01; 自杀-01 :aspect performance
  you have, the gold does not: 宣布-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 恐怖; 袭击-01 :aspect performance; identity-91 :aspect state; 攻击-01 :mod 自杀; 自杀
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91 :ARG2 惨重-01; 惨重-01; have-degree-91 :aspect state; have-degree-91 :range 以来; 以来 :op1 event ... (5 more)
  you have, the gold does not: thing :refer-person 3rd; have-degree-91 :ARG1 袭击-01; have-degree-91 :ARG2 惨重; 惨重; 袭击-01 :temporal 以来; 爆炸案 :mod 七七; 七七; 爆炸案 :place city; 袭击-01 :unit 起; 起; city; city :name name; 袭击-01 :temporal 以来; 以来 :op1 策动-01 ... (3 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  you have, the gold does not: 爆炸-01 :quote 声称-01; 爆炸-01 :aspect performance; 身亡-01 :quote 声称-01; 受伤-01 :mod 另; 另; 受伤-01 :quote 声称-01
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: and :op1 派遣-01; 派遣-01 :ARG0 organization; organization; organization :name name; name; name :op1 "西北"; name :op2 "救护车"; name :op3 "服务"; 赶往-01 :ARG0 s9x4; s9x4; and :op2 护送-01; 护送-01 :ARG0 救护车; 护送-01 :ARG2 到-01; 到-01 ... (13 more)
  you have, the gold does not: and :op1 consecutive; consecutive; consecutive :op1 派遣-01; 派遣-01 :ARG0 服务; 服务; 服务 :mod 救护车; 服务 :place 西北; 西北; 救护车; 赶往-01 :ARG0 救护车; consecutive :op2 护送-01; 护送-01 :ARG0 服务; 护送-01 :ARG2 医院; 医院 :mod 当地 ... (8 more)
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: 受伤-01 :place 事件
  you have, the gold does not: identity-91 :aspect state; 受伤-01 :place 中; 中; 中 :op1 事件
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 移民 :age 22; 移民 :mod 裔; 裔; 裔 :mod world-region; identity-91 :mod 籍; 籍; 籍 :mod country; 引起-01 :ARG0 individual-person; 引起-01 :ARG1 注意-01; 注意-01; 注意-01 :ARG0 部门; 注意-01 :aspect state
  you have, the gold does not: and; and :op1 认定-02; individual-person :age 22; 移民 :place country; 移民 :source world-region; and :op2 引起-01; 引起-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 引起-01 :ARG1 注意; 注意; 注意 :possessor 部门
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: and :op1 出生-01; 家庭 :mod country; city :part 南部; and :op2 长大-01; 长大-01 :aspect performance; and :op3 住-01; 住-01 :aspect activity; and :op4 and; and; and :op1 去-01; and; 弟兄 :possessor individual-person; and :op2 礼拜-00; and :op5 指-02 ... (14 more)
  you have, the gold does not: consecutive; consecutive :op1 出生-01; 穆斯林 :place country; 南部 :op1 city; consecutive :op2 长大-01; 长大-01 :aspect process; consecutive :op3 住-01; 住-01 :aspect state; consecutive :op4 去-01; 弟兄 :possessor person; 去-01 :purpose 礼拜-00; 去-01 :frequency 常; 常; consecutive :op5 指-01 ... (19 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91 :ARG2 and; 礼拜-00 :place 寺; 知道-01 :ARG1 umr-unknown; identity-91 :ARG1 umr-unknown; identity-91 :ARG2 person
  you have, the gold does not: but-91 :ARG1 and; 寺 :part 者; 知道-01 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 umr-unknown; identity-91 :quote 表示-01
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: 加入-01 :ARG1 黑帮; 黑帮; 变成-01 :ARG0 individual-person; 激进 :aspect state; 来 :op1 近年; 近年; 变成-01 :aspect performance
  you have, the gold does not: 加入-01 :ARG1 帮; 帮; 帮 :mod 黑; 黑; 变成-01 :ARG1 individual-person; 来 :op1 年; 年; 年 :mod 近; 近; 变成-01 :aspect process
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: 布告-00 :topic and; and :op1 支持-01; 支持-01 :ARG1 反-01; 尊严 :mod 生命; 展现-01 :aspect performance; 布告-00; 布告-00 :aspect performance; 继续-01 :aspect activity
  you have, the gold does not: 布告-00 :topic 支持-01; 支持-01 :ARG1 and; and :op1 反-01; 尊严 :topic 生命; 支持-01 :aspect state; 负责-01 :aspect state; 展现-01 :aspect process; 继续-01 :aspect process
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: and; and :op1 就读-01; and :op2 学习-01; 学习-01 :temporal date-entity; and :op3 开除-01; 开除-01 :ARG0 school
  you have, the gold does not: consecutive; consecutive :op1 就读-01; 就读-01 :aspect process; consecutive :op2 学习-01; 学习-01 :aspect process; consecutive :op3 开除-01; 开除-01 :aspect performance
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: and; and :op1 成为-01; 调查-01 :topic 重点; 调查-01 :aspect activity; 成为-01 :aspect performance; and :op2 consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察; 破-02 :ARG1 门; 破-02 :instrument 炸药; 炸药 :mod 遥控-01; 遥控-01; 破-02 :aspect performance
  you have, the gold does not: consecutive :op1 成为-01; 重点 :topic 调查-01; 调查-01 :aspect process; 成为-01 :aspect state; 进入-01 :manner 破-01; 破-01; 破-01 :ARG0 警察; 破-01 :ARG1 门; 破-01 :instrument 炸药; 炸药 :mod 遥控; 遥控; 破-01 :aspect performance
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: and :op1 被捕-01; 被捕-01; 被捕-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; identity-91 :aspect state; 被捕-01 :place 南部; city :part 南部; 被捕-01 :aspect performance; 关联-01 :ARG1 袭击案; 袭击案
  you have, the gold does not: and :op1 逮捕-01; 逮捕-01; 逮捕-01 :ARG1 individual-person; individual-person :age 23; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 哥哥; 逮捕-01 :place 南部; 南部 :op1 city; 逮捕-01 :aspect performance; 关联-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 关联-01 :ARG1 案 ... (3 more)
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: and; and :op1 展开-01; 展开-01 :ARG1 行动-01; 行动-01; 行动-01 :ARG0 警方; 行动-01 :aspect activity; city :part 南部; and :op2 突袭-01; and :op3 逮捕-01; 者 :part 网络; 袭击-01 :aspect performance; 支援-01 :aspect habitual
  you have, the gold does not: consecutive; consecutive :op1 展开-01; 展开-01 :ARG1 行动; 行动; 南部 :op1 city; consecutive :op2 突袭-01; consecutive :op3 逮捕-01; 网络 :possessor 者; 支援-01 :aspect state
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 工作-01 :aspect habitual; 报-01 :ARG1 称-02; 称-02; 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG0 人员; 称-02 :ARG2 发表-01; 发表-01 :ARG3 声援-01
  you have, the gold does not: 工作-01 :aspect state; 报-01 :ARG1 and; and; and :op1 警告-01; 警告-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 警告-01 :quote 报-01; and :op2 发表-01; 声援-01 :ARG0 言论; 发表-01 :quote 报-01
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 袭击-01 :aspect performance; 行事-01 :mod 单独; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :mod 主义; 主义; 主义 :mod 恐怖; 恐怖; 确定-01 :aspect process; 浮现-01 :ARG0 情报; identity-91 :ARG1 情报; identity-91 :ARG2 声称-01 ... (9 more)
  you have, the gold does not: 行事-01 :manner 单独; umr-choice :op2 identity-91; identity-91 :ARG1 者; identity-91 :ARG2 成员; 网络 :mod 恐怖主义; 恐怖主义; 确定-01 :aspect performance; 浮现-01 :ARG1 情报; 声称-01 :ARG1 情报; 声称-01 :ARG1 回到-01; 回到-01; 回到-01 :ARG0 person; 回到-01 :ARG1 country; 回到-01 :temporal 最近 ... (3 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "内政"; name :op3 "部"; 回来-01 :ARG1 country; and :op2 联系-02; 联系-02; 联系-02 :ARG1 country; 联系-02 :aspect state; 证实-01 :ARG1 联系-02; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; 联系-02 :quote 告诉-01 ... (3 more)
  you have, the gold does not: have-org-role-91 :ARG2 country; 部长 :mod 内政; 内政; 告诉-01 :ARG2 company; company; company :name name; name :op2 "电视台"; 回来-01 :ARG0 individual-person; 回来-01 :source country; and :op2 联系-01; 联系-01; 联系-01 :ARG0 individual-person; 联系-01 :ARG1 country; 证实-01 :ARG1 联系-01 ... (2 more)
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: and :op1 逮捕-01; 逮捕-01 :ARG1 父亲; 袭击-01 :aspect performance; 逮捕-01 :temporal date-entity; and :op2 逮捕-01; 逮捕-01; 逮捕-01 :ARG0 当局; 逮捕-01 :ARG1 弟弟; have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 者; 逮捕-01 :temporal date-entity; 逮捕-01 :aspect performance
  you have, the gold does not: 逮捕-01 :ARG1 and; and :op1 父亲; and :op2 弟弟; 弟弟 :possessor 者; 逮捕-01 :temporal and; and; and :op1 date-entity; and :op2 date-entity; 逮捕-01 :mod 分别; 分别
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 怀疑-01 :ARG1 and; and :op1 策划-01; 策划-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :aspect performance; 策划-01 :aspect performance; 接触-01 :ARG0 弟弟; 接触-01 :ARG1 individual-person; 接触-01 :aspect performance; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01 ... (4 more)
  you have, the gold does not: and :op1 怀疑-01; 怀疑-01 :ARG1 策划-01; 策划-01 :ARG1 袭击; 袭击; 策划-01 :aspect activity; 接触-01 :ARG0 and; and; and :op1 弟弟; and :op2 individual-person; 接触-01 :aspect habitual; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸案; 爆炸案 ... (1 more)
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 图片 :mod 残片; 残片 :part 装置; 爆炸-01 :aspect process; 显示-01 :ARG1 藏-01; 藏-01 :ARG1 容器; 藏-01 :aspect performance; 藏-01 :place or; or :op1 中; 中 :op1 夹克衫; or :op2 中; 中; 中 :op1 背包; 显示-01 :aspect performance
  you have, the gold does not: 图片 :topic 残片; 装置 :part 残片; 爆炸-01 :aspect performance; 显示-01 :ARG1 and; and; and :op1 藏-01; and :op2 藏-01; 藏-01 :ARG1 炸药; 藏-01 :place 中; 中 :op1 or; or :op1 夹克衫; or :op2 背包; 藏-01 :aspect state; 显示-01 :aspect state
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; 受害-01 :aspect performance; have-location-91 :ARG1 周围; 袭击-01 :aspect performance; have-location-91 :temporal 事发-01; 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance
  you have, the gold does not: have-place-91; have-place-91 :ARG1 者; 受害-01 :aspect state; have-place-91 :ARG2 周围; have-place-91 :mod 就; 就; have-place-91 :temporal 时; 时; 时 :op1 发生-01; 发生-01; 发生-01 :aspect performance; have-place-91 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: and; and :op1 掀翻-00; 掀翻-00; 掀翻-00 :ARG0 冲击力; 冲击力 :mod 爆炸; 掀翻-00 :ARG1 身躯; 身躯 :part 者; 袭击-01 :aspect performance; 掀翻-00 :aspect performance; and :op2 穿透-00; 穿透-00; 穿透-00 :ARG0 身躯; 穿透-00 :ARG1 大门; 大门 ... (17 more)
  you have, the gold does not: consecutive; consecutive :op1 掀翻-01; 掀翻-01; 掀翻-01 :ARG0 冲击力; 冲击力 :possessor 爆炸-01; 掀翻-01 :ARG1 身躯; 者 :part 身躯; 掀翻-01 :aspect performance; consecutive :op2 穿透-01; 穿透-01; 穿透-01 :ARG0 身躯; 穿透-01 :ARG1 门; 门; 进入-01 :ARG1 门 ... (18 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 疑似-01 :ARG0 装置; 疑似-01 :ARG1 引爆器
  you have, the gold does not: 疑似-01 :ARG1 装置; 疑似-01 :ARG2 引爆器; 发现-01 :mod 也; 也
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 愤怒-01 :ARG0 individual-person; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 信息 :subtraction 名字; 交给-01 :ARG1 and; 交给-01 :ARG2 and; and :op1 部门; 部门 :place country; and :op2 部门; 部门; 部门 :mod 情报 ... (33 more)
  you have, the gold does not: 愤怒-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 愤怒-01 :ARG1 泄露-01; 信息 :mod 其他; 其他; 交给-01 :ARG1 信息; 交给-01 :ARG2 部门; 部门 :possessor and; and :op1 country; and :op2 country; 泄露-01 :place 中; 中 ... (14 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 方 :mod country; country; country :name name; name; name :op1 "美"; 继续-01 :ARG0 方; 继续-01 :aspect activity
  you have, the gold does not: 方 :mod 美; 美; 继续-01 :aspect process
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 行为 :mod 背叛-01; 背叛-01; 背叛-01 :ARG0 官员; 官员 :mod 我行我素; 我行我素; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 机构; 背叛-01 :aspect performance; 背叛-01 :quote s32i2; s32i2; 不利-01 :ARG1 成功-01; 成功-01; 成功-01 :ARG0 行动-01 ... (24 more)
  you have, the gold does not: 行为 :mod 背叛; 背叛; 行为 :possessor 官员; 我行我素-01 :ARG0 官员; 我行我素-01; 我行我素-01 :place 机构; 我行我素-01 :aspect habitual; 不利-01 :ARG0 行为; 不利-01 :ARG1 取得-01; 取得-01; 取得-01 :ARG0 行动; 行动; 行动 :mod 调查; 调查 ... (27 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 称-02 :ARG1 and; 表示-01 :temporal 后; 照片 :topic 爆炸案; 照片 :mod 现场; 反-01 :ARG0 警察; 反-01; 反-01 :ARG1 恐; 恐; 摧毁-01 :ARG0 泄露-02; 泄露-02; 泄露-02 :aspect performance; and :op1 行动-01 ... (21 more)
  you have, the gold does not: 报道-01 :ARG1 and; 愤怒-01 :temporal 后; 照片 :topic 现场; 爆炸案 :part 现场; 主任 :mod 反恐; 反恐; 摧毁-01 :ARG0 泄露-01; 泄露-01; 泄露-01 :quote 报道-01; 泄露-01 :aspect performance; and :op1 行动; 行动; 行动 :mod 调查; 调查 ... (20 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: 物品 :place park; date-entity :day 第二天; date-entity :time h13m32; h13m32; 控制-01 :ARG1 爆炸-01; 爆炸-01; 爆炸-01 :aspect process; 控制-01 :aspect activity
  you have, the gold does not: 发现-01 :place park; date-entity :time h1m32; h1m32; date-entity :dayperiod 傍晚; 傍晚; 发现-01 :temporal 第二天; 控制-01 :ARG1 爆炸; 爆炸
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 确认-02 :ARG1 物品; 确认-02 :ARG2 衣物; 遗留-01 :ARG2 现场; 遗留-01 :aspect performance; 确认-02 :temporal 后来
  you have, the gold does not: identity-91; identity-91 :ARG1 物品; identity-91 :ARG2 衣物; 遗留-01 :place 现场; 遗留-01 :aspect state; identity-91 :source 确认-02; identity-91 :temporal 后来; identity-91 :aspect state
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 提供-01; 提供-01 :ARG0 and; 提供-01 :ARG1 and; 住宿 :mod 免费; 提供-01 :ARG2 民众; 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会; 提供-01 :medium cultural-artifact; 提供-01 :aspect performance
  you have, the gold does not: 提供-02; 提供-02 :ARG0 and; 提供-02 :ARG2 民众; 滞留-01 :ARG1 民众; 滞留-01 :place 演唱会; 提供-02 :ARG3 and; 提供-02 :medium cultural-artifact; 提供-02 :aspect performance
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 走散-00; 走散-00 :ARG0 and; 孩子 :quant 许多; 走散-00 :place 演唱会; 走散-00 :temporal 后; 后 :op1 事发-01; 事发-01; 事发-01 :aspect performance; 走散-00 :aspect performance
  you have, the gold does not: 走散-01; 走散-01 :ARG0 and; 走散-01 :place 中; 中; 中 :op1 演唱会; 走散-01 :temporal 后; 后 :op1 发生-01; 发生-01; 发生-01 :aspect performance; 走散-01 :aspect performance
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: 走失-00 :ARG0 儿童; 走失-00; 走失-00 :aspect state; 提供-02 :ARG3 庇护-01; 庇护-01; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 庇护-01 :aspect performance
  you have, the gold does not: 走失-01 :ARG1 儿童; 走失-01; 走失-01 :aspect performance; 提供-02 :ARG3 庇护; 庇护
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name; 地处-01 :ARG0 station; 地处-01; 地处-01 :ARG1 下方; 地处-01 :mod 部分 ... (8 more)
  you have, the gold does not: and; and :op1 暂停-01; 暂停-01 :ARG0 station; name :op2 "维多利亚站"; station :quant 部分; station :place 下方; 暂停-01 :ARG1 服务; 服务; 暂停-01 :aspect performance; and :op2 疏散-01; and :op3 继续-01; 关闭-01 :ARG1 station; 继续-01 :temporal 第二天; 第二天 ... (1 more)
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: 袭击-01 :quote 称-01; 称-01 :aspect state; 情况 :manner 紧急; 主持-01 :temporal 第二天; 第二天 :temporal 早上
  you have, the gold does not: 称-01 :aspect performance; 情况 :mod 紧急; 主持-01 :temporal 早上; 早上 :mod 第二天
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 行为 :quote 称-01; 称-01 :aspect state; consecutive :op2 致敬-01; 致敬-01 :ARG1 and; 企业 :mod 当地; 受害-01 :aspect performance
  you have, the gold does not: and :op1 称-01; 称-01 :aspect performance; and :op2 致敬-01; 致敬-01 :ARG2 and; and
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 举行-01 :temporal 第二天; 第二天 :temporal 晚上; 举行-01 :quote 宣布-01
  you have, the gold does not: 举行-01 :temporal 晚上; 晚上 :mod 第二天
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state; 暂停-01 :quote 宣布-01
  you have, the gold does not: 暂停-01 :ARG1 活动; 活动 :mod 竞选; 活动 :topic 大选; 大选 :place country; 大选 :temporal date-entity; 暂停-01 :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG3 女王; 表达-01 :ARG1 同情-01; 同情-01; 同情-01 :ARG0 individual-person; 同情-01 :manner 深切; 深切 :degree intensifier; 同情-01 :aspect state; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 事件 :mod 这起; 这起; 影响-01 :aspect performance ... (1 more)
  you have, the gold does not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 女王; identity-91 :aspect state; 表达-01 :ARG1 同情; 同情; 同情 :possessor individual-person; have-degree-91 :ARG1 同情; have-degree-91; have-degree-91 :ARG2 深切; have-degree-91 :ARG3 最; 最; 表达-01 :ARG2 人; 事件 :mod 这 ... (5 more)
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 专栏 :topic 政治; 后 :op1 事发-01; 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance; and :op2 称-02; 称-02; 称-02 :ARG0 作家; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案; 解决-01 ... (36 more)
  you have, the gold does not: 作家 :mod 政治; 后 :op1 发生-01; 发生-01; 发生-01 :aspect performance; and :op2 称-01; 称-01; 称-01 :ARG0 作家; 称-01 :ARG1 需要-02; 需要-02; 需要-02 :ARG2 寻找-01; 方案 :mod 解决; 解决; 寻找-01 :quote 称-01; 寻找-01 :aspect performance ... (14 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: 举办-01 :ARG0 sports-organization; 仪式 :manner 默哀-01; 默哀-01; 默哀-01 :aspect performance; 举办-01 :purpose 此; 此; 开赛-01 :ARG0 game; name :op1 "欧霸杯"; name :op2 "决赛"; game :temporal date-entity; date-entity; date-entity :year 2017; game :place country; implicit-predicate :ARG1 game ... (68 more)
  you have, the gold does not: 举办-01 :ARG0 association; association; association :name name; 仪式 :mod 默哀; 默哀; 开赛-01 :ARG0 and; sports-organization :mod 当地; name :op1 "阿贾克斯"; sports-organization :place country; 开赛-01 :ARG1 game; name :op1 "2017"; name :op2 "年"; name :op3 "欧霸杯"; name :op4 "决赛" ... (29 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 庆祝-01; 庆祝-01 :aspect process; 游行-01 :aspect process; have-condition-91 :ARG2 顺利-01; 顺利-01; 顺利-01 :ARG0 夺冠-01; 顺利-01 :ARG0 sports-organization; 顺利-01 :aspect state; 声明-01 :temporal 之前; 之前; 之前 :op1 thing ... (31 more)
  you have, the gold does not: 仪式 :mod 游行; 游行; 仪式 :mod 庆祝; 庆祝; 举办-01 :quote 声明-01; have-condition-91 :ARG2 夺冠-01; 夺冠-01 :manner 顺利; 顺利; 夺冠-01 :quote 声明-01; 乐团 :mod 当地; 乐团 :place country; 出席-01 :ARG1 演出; 演出; 演出 :mod 开幕 ... (11 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: 捐出-01 :ARG0 and; and :op1 sports-organization; name :op1 "同城"; name :op2 "劲旅"; name :op3 "曼彻斯特城"; name :op4 "足球"; name :op5 "俱乐部"; and :op2 sports-organization; 基金 :mod 救助-01; 救助-01; 作为-01 :aspect state; 捐出-01 :manner 联手-01; 联手-01; and ... (12 more)
  you have, the gold does not: 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; 捐出-01 :purpose 作为-01; 基金 :mod 救助; 救助; 捐出-01 :manner 联手; 联手; identity-91 :ARG2 string-entity; string-entity; string-entity :value "ACITYUNITED"; 作品 :mod 相关; 相关 ... (4 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; 震惊-01 :ARG0 individual-person; identity-91 :ARG1 事件; identity-91; identity-91 :ARG2 爆炸案; identity-91 :aspect state; 震惊-01 :degree intensifier; 震惊-01 :aspect state; 震惊-01 :mod 相当; 参与-01 :ARG0 person; person; person :refer-number plural; have-rel-role-91 :ARG1 person; have-rel-role-91 ... (56 more)
  you have, the gold does not: 震惊-01 :ARG1 individual-person; 震惊-01 :degree 相当; 事件 :mod 爆炸案; 震惊-01 :aspect performance; 参与-01 :ARG0 妻儿; 妻儿 :possessor individual-person; 演唱会 :possessor individual-person; but-91 :ARG2 and; and :op1 表态-00; 表态-00; 表态-00 :polarity -; 表态-00 :ARG0 球团; 球团; 表态-00 :ARG1 意见 ... (26 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: 拿下-01 :ARG1 冠军; 冠军; 冠军 :mod 总; 总; 拿下-01 :place game; 拿下-01 :temporal 甫; include-91 :ARG1 sports-organization; include-91; include-91 :ARG2 球队; 球队; 决赛 :part 球队; 决赛; 球队 :refer-number plural; 活动 :mod 庆祝-01 ... (29 more)
  you have, the gold does not: 拿下-01 :ARG1 总冠军; 总冠军; 总冠军 :mod league; league; league :name name; 拿下-01 :mod 甫; 活动 :mod 庆祝; 庆祝; 活动 :mod 游街; 游街; 活动 :mod 夺冠; 夺冠; 事件 :mod 此一; 此一 ... (16 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: 队伍 :quant 1; 活动 :manner 直播-01; 直播-01; 直播-01 :aspect process; 举办-01 :ARG1 活动; 举办-01; 举办-01 :place sports-facility; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 主场; 主场; 主场 :possessor sports-organization; 原订-01 :ARG1 举办-01; 原订-01 ... (3 more)
  you have, the gold does not: identity-91 :aspect state; 活动 :mod 直播; 直播; 订-01 :ARG1 活动; 订-01; 订-01 :mod 原; 原; 订-01 :place sports-facility; sports-facility :possessor 自家; 自家; 因素 :mod 安全; 取消-01 :mod 也; 也
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01 :ARG1 sports-facility; identity-91 :ARG1 sports-facility; identity-91 :ARG2 场地; event :place 场地; event; event :name name; 成为-01 :ARG2 比赛; 比赛; 比赛 :mod 足球; 足球; 比赛 :ord ordinal-entity; ordinal-entity :unit 个; 封闭-01 :ARG0 比赛; have-reason-91 :ARG1 封闭-01 ... (10 more)
  you have, the gold does not: 成为-01 :ARG0 场地; 场地 :possessor game; game; game :name name; identity-91 :ARG1 场地; identity-91 :ARG2 sports-facility; identity-91 :aspect state; 成为-01 :ARG1 足球比赛; 足球比赛; 足球比赛 :ord ordinal-entity; 足球比赛 :unit 个; 封闭-01 :ARG1 足球比赛; 封闭-01 :reason and; and :polarity - ... (4 more)
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 写道-01; 写道-01 :ARG0 individual-person; 写道-01 :ARG1 and; 碎-01 :ARG0 心; 碎-01 :quote 写道-01; 觉得-01 :ARG1 抱歉-01; 抱歉-01; 抱歉-01 :quote 写道-01; 抱歉-01 :aspect state; 觉得-01 :manner 打从心底; 打从心底; and :op3 不知-01; 不知-01; 不知-01 :ARG1 说-01 ... (22 more)
  you have, the gold does not: 写-01; 写-01 :ARG0 individual-person; individual-person :mod 本人; 本人; 写-01 :ARG1 and; 碎-01 :ARG1 心; 碎-01 :mod 都; 都; 碎-01 :quote 写-01; 觉得-01 :ARG0 individual-person; 觉得-01 :ARG1 抱歉; 抱歉; 觉得-01 :quote 写-01; and :op3 知-01 ... (20 more)
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: 确定-01 :ARG1 公司; 确定-01 :ARG2 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次 :part event; 场次 :place continent; continent; continent :name name; name :op1 "欧洲"; 演出-01 :aspect process; 确定-01 :aspect state; 让-02 :ARG2 and; and ... (6 more)
  you have, the gold does not: 确定-01 :ARG0 公司; 确定-01 :ARG1 取消-01; 取消-01 :ARG0 公司; 取消-01 :ARG1 场次; 场次 :mod 演出; 演出; 场次 :mod 欧洲; 欧洲; event :part 场次; 确定-01 :aspect performance; 让-02 :ARG2 返回-01; 返回-01 :purpose 休息-01; 休息-01 :aspect activity; 返回-01 :mod 先 ... (1 more)
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 搭乘-01 :ARG0 individual-person; 拍到-01 :ARG2 individual-person; 拍到-01; 拍到-01 :ARG0 媒体; 拍到-01 :aspect performance; 搭乘-01 :temporal date-entity; date-entity; date-entity :timezone 下午; date-entity :day 翌日; and :op2 抵-02; 抵-02; 抵-02 :ARG0 individual-person; 抵-02 :ARG1 state ... (14 more)
  you have, the gold does not: and :op1 拍-01; 拍-01; 拍-01 :ARG0 媒体; 拍-01 :ARG1 individual-person; 抵-01 :ARG0 individual-person; 抵-01; 抵-01 :ARG1 state; 抵-01 :manner 搭乘-01; 抵-01 :temporal 下午; 下午 :mod 翌日; 抵-01 :aspect performance; 拍-01 :aspect performance; and :op2 and; and ... (9 more)
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01 :ARG1 声明-01; 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and :op1 愿意-01; 愿意-01 :ARG1 支付-01; 丧葬 :mod 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01; 粉丝 :mod 所有; 支付-01 :aspect process; 支付-01 :quote 声明-01; 愿意-01 :quote 声明-01; 举办-01 :ARG1 追思-01 ... (16 more)
  you have, the gold does not: 发表-01 :ARG1 声明; 声明; 声明 :topic 愿意-01; 愿意-01 :ARG1 and; and :op1 支付-01; 支付-01 :ARG0 individual-person; 费用 :possessor 粉丝; 粉丝 :quant 所有; 支付-01 :aspect performance; 举办-01 :ARG0 individual-person; 举办-01 :ARG1 追思; 追思; 发表-01 :temporal 后; 后 :op1 发生-01 ... (4 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 照常-01 :ARG0 举行-01; 举行-01 :ARG1 and; and; and :op1 演唱会; 国家 :mod continent; continent; continent :name name; name; name :op1 "欧洲"; 演唱会 :mod 部分; and :op2 巡回-01; 巡回-01; 巡回-01 :ARG1 continent ... (9 more)
  you have, the gold does not: 照常-01 :ARG0 and; and :op1 举行-01; 举行-01 :ARG1 演唱会; 国家 :quant 部分; 国家 :mod 欧洲; 欧洲; 举行-01 :aspect performance; and :op2 举行-01; 举行-01; 举行-01 :ARG1 巡回; 巡回; 巡回 :place 亚洲; 亚洲; 举行-01 :aspect performance ... (2 more)
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 发生-01 :ARG0 事故; 发生-01 :quote 宣布-01; city :mod country; 重返-01 :quote 宣布-01; and :op2 举行-01; name :op1 "公益"; name :op2 "演唱会"; name :op3 "One"; name :op4 "Love"; name :op5 "Manchester"; 举行-01 :quote 宣布-01
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 发生-01 :ARG1 事故; city :place country; identity-91 :aspect state; 重返-01 :purpose 举行-01; name :op1 "One"; name :op2 "Love"; name :op3 "Manchester"; event :mod 公益; 公益
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: name :op2 "特拉福德"; name :op3 "板球场"; 举行-01 :quote 宣布-01; and :op2 包括-01; 包括-01; 包括-01 :ARG0 艺人; 演出-01 :ARG0 艺人; 演出-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :aspect performance; 演出-01 :quote 宣布-01 ... (19 more)
  you have, the gold does not: 宣布-01 :ARG0 implicit-argument; implicit-argument; 演出-00 :ARG1 演唱会; 演出-00; 演出-00 :mod 共同; 共同; 演出-00 :ARG0 艺人; 艺人 :example and; and :op5 social-group; social-group; social-group :name name; 演出-00 :aspect activity; name :op2 "特拉福德板"; name :op3 "球场" ... (11 more)
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: 领导人 :mod 国; 国; 国 :quant 多; 多; 政府 :mod 国; 表达-01 :ARG1 慰问-01; 慰问-01; 慰问-01 :aspect performance
  you have, the gold does not: 领导人 :mod 多国; 多国; 表达-01 :ARG1 慰问; 慰问; 包括-01 :ARG0 and
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (author :full-affirmative 事发-01(s4)); (author :full-affirmative 购买-01(s4)); (体育场(s3) :same-entity 体育场(s4)); (爆炸-01(s3) :same-event 事发-01(s4)); (事发-01(s4) :after 宣布-01(s5)); (宣布-01(s5) :overlap 认定-02(s5)); (认定-02(s5) :before 攻击-01(s5)); (攻击-01(s5) :overlap 自杀-01(s5)); (author :full-affirmative 自杀-01(s5)); (author :full-affirmative 攻击-01(s5)); (事发-01(s4) :same-event 事件(s5)) ... (702 more)
  you have, the gold does not: (document-creation-time :before 举行-01(s1)); (document-creation-time :before 爆炸-01(s2)); (举行-01(s1) :overlap 临近-01(s2)); (爆炸-01(s2) :after 爆炸-01(s3)); (author :full-affirmative 爆炸-01(s3)); (document-creation-time :before 离开-01(s4)); (document-creation-time :before 宣布-01(s5)); (宣布-01(s5) :before 认定-02(s5)); (document-creation-time :overlap identity-91(s6)); (document-creation-time :before 声称-01(s7)); (声称-01(s7) :overlap 身亡-01(s7)); (声称-01(s7) :full-affirmative 身亡-01(s7)); (声称-01(s7) :full-affirmative 受伤-01(s7)); (爆炸-01(s3) :same-event 爆炸-01(s7)); (document-creation-time :before 包括-01(s8)); (document-creation-time :before 派遣-01(s9)); (派遣-01(s9) :after 护送-01(s9)); (护送-01(s9) :after 救治-01(s9)); (长大-01(s12) :after 住-01(s12)); (住-01(s12) :after 去-01(s12)); (author :full-affirmative 指-01(s12)); (individual-person(s11) :same-entity individual-person(s12)); (document-creation-time :before 否认-01(s13)); (表示-01(s13) :full-negative 知道-01(s13)); (表示-01(s13) :full-negative 见-01(s13)); (document-creation-time :before 布告-00(s15)); (document-creation-time :before 就读-01(s16)); (就读-01(s16) :after 学习-01(s16)) ... (97 more)

### Differences between run 2 and the gold

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: identity-91 :aspect state
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: 爆炸-01 :temporal 临近-01; 伤-01 :ARG1 人
  you have, the gold does not: and :op1 临近-01; and :op2 爆炸-01; and; 伤-01 :ARG0 人
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 爆炸-01 :temporal 临近-01; 临近-01 :ARG0 show; show; show :name name; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person; date-entity :day 当晚
  you have, the gold does not: and; and :op1 临近-01; 临近-01 :ARG0 event; event; event :name name; event :possessor individual-person; 临近-01 :temporal 当晚; and :op2 爆炸-01
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 达-01 :degree intensifier; 离开-01 :temporal 事发-01; 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance; 离开-01 :aspect activity; 聚集-01 :ARG1 大堂; 聚集-01 :aspect state
  you have, the gold does not: 离开-01 :temporal 时; 时; 时 :op1 发生-01; 发生-01; 发生-01 :aspect performance; 离开-01 :aspect process; 聚集-01 :place 大堂; 购买-01 :ARG0 人士; 聚集-01 :aspect process
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: and; and :op1 宣布-01; 警察 :place local-region; 宣布-01 :ARG1 事件; 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; and :op2 认定-02; 认定-02 :ARG1 事件; 攻击-01 :manner 自杀-01; 自杀-01; 自杀-01 :aspect performance; 攻击-01 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 宣布-01; 警察 :mod local-region; 宣布-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 事件; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 恐怖; identity-91 :quote 宣布-01; identity-91 :aspect state; consecutive :op2 认定-02; 认定-02 :ARG1 thing; thing ... (4 more)
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91 :ARG2 惨重-01; 惨重-01; have-degree-91 :aspect state; have-degree-91 :range 以来; 以来 :op1 event ... (7 more)
  you have, the gold does not: thing :refer-person 3rd; thing :mod 这; 这; have-degree-91 :ARG1 袭击-01; have-degree-91 :ARG2 惨重; 惨重; 袭击-01 :temporal 以来; 爆炸案 :place city; 爆炸案 :mod 七七; 七七; city; city :name name; 袭击-01 :temporal 以来; 以来 :op1 策动-01 ... (3 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 包括-01 :aspect state
  you have, the gold does not: 爆炸-01 :aspect performance; 身亡-01 :quote 声称-01; 受伤-01 :quote 声称-01
Sentence 8 (死者 包括 袭击者 。)
  the gold has, you do not: 死-01 :aspect state
  you have, the gold does not: 死-01 :aspect performance
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: and; and :op1 派遣-01; 赶往-01 :ARG0 s9x4; s9x4; and :op2 护送-01; 护送-01 :ARG0 救护车; 护送-01 :ARG2 到-01; 到-01; 到-01 :ARG0 人; 到-01 :ARG1 医院; 医院 :place 当地; 到-01 :aspect performance; and :op3 救治-01; 救治-01 :ARG0 救护车 ... (7 more)
  you have, the gold does not: consecutive; consecutive :op1 派遣-01; 赶往-01 :ARG0 救护车; consecutive :op2 护送-01; 护送-01 :ARG0 organization; 护送-01 :ARG2 医院; 医院 :mod 当地; consecutive :op3 救治-01; 救治-01 :ARG0 organization; 伤-01 :mod 轻; 轻; 伤-01 :aspect state; 救治-01 :aspect performance; consecutive :op4 identity-91 ... (3 more)
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  the gold has, you do not: 受伤-01 :place 事件; 受伤-01 :aspect performance
  you have, the gold does not: 受伤-01 :place 中; 中; 中 :op1 事件; 受伤-01 :aspect state
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 移民 :age 22; 移民 :mod 裔; 裔; 裔 :mod world-region; world-region; world-region :name name; name :op1 "中东"; identity-91 :mod 籍; 籍; 籍 :mod country; name; identity-91 :aspect state; 引起-01 :ARG0 individual-person; 注意-01 :aspect state
  you have, the gold does not: and; and :op1 认定-02; individual-person :age 22; 移民 :place country; 移民 :mod 中东裔; 中东裔; and :op2 引起-01; 引起-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 注意-01 :aspect performance
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: and :op1 出生-01; 家庭 :mod country; country; country :name name; 家庭 :quant 1; 家庭 :unit 个; 个; and :op2 长大-01; and :op3 住-01; 住-01; 住-01 :ARG0 person; 住-01 :ARG1 city-district; 住-01 :aspect activity; and :op4 and ... (19 more)
  you have, the gold does not: consecutive; consecutive :op1 出生-01; 家庭 :mod ethnic-group; ethnic-group; ethnic-group :name name; consecutive :op2 长大-01; consecutive :op3 住在-01; 住在-01; 住在-01 :ARG0 person; 住在-01 :ARG1 city-district; 住在-01 :aspect state; consecutive :op4 去-01; 弟兄 :possessor person; 去-01 :purpose 礼拜-00 ... (18 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: but-91 :ARG2 and; 知道-01 :ARG1 umr-unknown; identity-91 :ARG1 umr-unknown; identity-91 :ARG2 person
  you have, the gold does not: but-91 :ARG1 and; 知道-01 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 umr-unknown
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: 变成-01 :ARG0 individual-person; 激进 :aspect state; 变成-01 :temporal 来; 来; 来 :op1 近年; 近年; 变成-01 :aspect performance
  you have, the gold does not: 变成-01 :ARG1 individual-person; 变成-01 :temporal 近年来; 近年来; 变成-01 :aspect process
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00 :topic and; and :op1 支持-01; 支持-01 :ARG1 反-01; 尊严 :mod 生命; consecutive :op2 震惊-01; consecutive :op3 继续-01; 展现-01 :aspect performance; 布告-00 :aspect performance; 继续-01 :aspect activity
  you have, the gold does not: and :op1 布告-00; 布告-00 :topic 支持-01; 支持-01 :ARG1 and; and; and :op1 反-01; 尊严 :possessor 生命; 支持-01 :aspect state; and :op2 震惊-01; 负责-01 :aspect state; and :op3 继续-01; 展现-01 :aspect activity; 继续-01 :aspect process
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: and; and :op1 就读-01; and :op2 学习-01; 学习-01 :ARG1 管理; 管理; 管理 :mod 工商; 学习-01 :temporal date-entity; and :op3 开除-01; 开除-01 :ARG0 school
  you have, the gold does not: consecutive; consecutive :op1 就读-01; 就读-01 :aspect activity; consecutive :op2 学习-01; 学习-01 :ARG1 管理-01; 管理-01; 管理-01 :ARG1 工商; 学习-01 :aspect activity; consecutive :op3 开除-01; 开除-01 :aspect performance
Sentence 17 (父母 于 穆阿迈尔 · 卡扎菲 下台 后 回到 利比亚 。)
  you have, the gold does not: have-rel-role-91 :ARG3 父母; have-rel-role-91; have-rel-role-91 :ARG2 implicit-argument; implicit-argument
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 调查-01 :topic 重点; 成为-01 :aspect performance; and :op2 consecutive; consecutive :op1 破-02; 破-02; 破-02 :ARG0 警察; 破-02 :ARG1 门; 破-02 :instrument 炸药; 炸药 :mod 遥控-01; 遥控-01; 破-02 :aspect performance
  you have, the gold does not: 调查-01 :ARG1 重点; 成为-01 :aspect state; and :op2 利用-01; 利用-01; 利用-01 :ARG0 警察; 利用-01 :ARG1 炸药; 炸药 :mod 遥控; 遥控; 利用-01 :purpose consecutive; consecutive :op1 破-01; 破-01; 破-01 :ARG1 门; 破-01 :aspect performance; 利用-01 :aspect performance
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: and :op1 被捕-01; 被捕-01; 被捕-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; identity-91 :aspect state; 被捕-01 :place 南部; 被捕-01 :aspect performance; 关联-01 :ARG1 袭击案; 袭击案
  you have, the gold does not: and :op1 捕-01; 捕-01; 捕-01 :ARG1 individual-person; individual-person :age 23; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 哥哥; 捕-01 :place 南部; 捕-01 :aspect performance; 关联-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 关联-01 :ARG1 案; 案 ... (3 more)
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: and; and :op1 展开-01; 展开-01 :ARG1 行动-01; 行动-01; 行动-01 :ARG0 警方; 行动-01 :aspect activity; 地点 :unit 个; and :op2 突袭-01; 个; and :op3 逮捕-01; 支援-01 :ARG0 人士; 支援-01 :ARG1 网络; 者 :part 网络; 支援-01 :aspect habitual
  you have, the gold does not: consecutive; consecutive :op1 展开-01; 展开-01 :ARG1 行动; 行动; consecutive :op2 突袭-01; consecutive :op3 逮捕-01; identity-91 :ARG1 人士; identity-91; identity-91 :ARG2 网络; 支援-01 :ARG0 网络; 支援-01 :ARG1 者; 支援-01 :aspect activity; identity-91 :aspect state
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 工作-01 :aspect habitual; 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG0 人员; 人 :refer-number plural; 称-02 :ARG2 发表-01; 发表-01 :ARG3 声援-01
  you have, the gold does not: 工作-01 :aspect state; 称-02 :ARG1 and; and; and :op1 警告-01; 警告-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 警告-01 :quote 报-01; and :op2 发表-01; 声援-01 :ARG1 言论; 发表-01 :quote 报-01; 称-02 :aspect performance
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 确定-01 :ARG1 umr-choice; umr-choice; umr-choice :op1 行事-01; 行事-01 :mod 单独; 行事-01 :aspect performance; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :mod 主义; 主义; 主义 :mod 恐怖; 恐怖; 确定-01 :aspect process ... (11 more)
  you have, the gold does not: 确定-01 :ARG1 or; or; or :op1 行事-01; 行事-01 :manner 单独; 行事-01 :aspect process; or :op2 identity-91; identity-91 :ARG1 者; identity-91 :ARG2 成员; 网络 :mod 恐怖主义; 恐怖主义; 确定-01 :aspect performance; 浮现-01 :ARG1 情报; 声称-01 :ARG1 情报; 声称-01 :ARG1 回到-01 ... (6 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; name :op2 "内政"; name :op3 "部"; 回来-01 :ARG1 country; and :op2 联系-02; 联系-02; 联系-02 :ARG1 country; 联系-02 :aspect state; 证实-01 :ARG1 联系-02; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; 联系-02 :quote 告诉-01 ... (3 more)
  you have, the gold does not: have-org-role-91 :ARG2 country; 部长 :mod 内政; 内政; 告诉-01 :ARG2 company; company; company :name name; name :op2 "电视台"; 回来-01 :ARG0 individual-person; 回来-01 :source country; and :op2 联系-01; 联系-01; 联系-01 :ARG0 individual-person; 联系-01 :ARG1 country; 证实-01 :ARG1 联系-01 ... (2 more)
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: and :op1 逮捕-01; 逮捕-01 :ARG1 父亲; 逮捕-01 :temporal date-entity; and :op2 逮捕-01; 逮捕-01; 逮捕-01 :ARG0 当局; 逮捕-01 :ARG1 弟弟; have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 者; 逮捕-01 :temporal date-entity; 逮捕-01 :aspect performance
  you have, the gold does not: 逮捕-01 :ARG1 and; and :op1 父亲; and :op2 弟弟; 弟弟 :possessor person; person; person :refer-person 3rd; person :refer-number singular; 逮捕-01 :temporal and; and; and :op1 date-entity; and :op2 date-entity; 逮捕-01 :mod 分别; 分别
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 袭击-01 :aspect performance; 策划-01 :aspect performance; and :op2 接触-01; 接触-01; 接触-01 :ARG0 弟弟; 接触-01 :ARG1 individual-person; 接触-01 :frequency 频繁; 接触-01 :aspect performance; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 爆炸-01 ... (3 more)
  you have, the gold does not: 策划-01 :aspect activity; and :op2 接触-00; 接触-00; 接触-00 :ARG0 弟弟; 接触-00 :ARG1 individual-person; 接触-00 :manner 频繁; 接触-00 :aspect habitual; 熟知-01 :ARG1 计划; 计划; 计划 :topic 爆炸案; 爆炸案; 爆炸案 :place sports-facility
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 图片 :mod 残片; 残片 :part 装置; 爆炸-01 :ARG0 装置; 爆炸-01 :aspect process; 显示-01 :ARG1 藏-01; 藏-01 :ARG1 容器; 藏-01 :aspect performance; 藏-01 :place or; or :op1 中; 中 :op1 夹克衫; or :op2 中; 中; 中 :op1 背包; 容器 :material 金属 ... (1 more)
  you have, the gold does not: 图片 :topic 残片; 装置 :part 残片; 装置 :purpose 爆炸-01; 显示-01 :ARG1 and; and; and :op1 藏-01; 容器 :mod 金属; and :op2 藏-01; 藏-01 :ARG1 炸药; 藏-01 :place 中; 中 :op1 or; or :op1 夹克衫; or :op2 背包; 藏-01 :aspect state ... (1 more)
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; 受害-01 :aspect performance; have-location-91 :ARG1 周围; have-location-91 :temporal 事发-01; 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance
  you have, the gold does not: exist-91; exist-91 :ARG1 周围; exist-91 :ARG2 者; 受害-01 :aspect state; exist-91 :temporal 时; 时; 时 :op1 发生-01; 发生-01; 发生-01 :aspect performance; exist-91 :mod 就; 就; exist-91 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: and; and :op1 掀翻-00; 掀翻-00; 掀翻-00 :ARG0 冲击力; 冲击力 :mod 爆炸; 爆炸; 掀翻-00 :ARG1 身躯; 身躯 :part 者; 掀翻-00 :aspect performance; and :op2 穿透-00; 穿透-00; 穿透-00 :ARG0 身躯; 穿透-00 :ARG1 大门; 进入-01 :medium 大门 ... (16 more)
  you have, the gold does not: consecutive; consecutive :op1 掀翻-01; 掀翻-01; 掀翻-01 :ARG0 冲击力; 冲击力 :possessor 爆炸-01; 掀翻-01 :ARG1 身躯; 者 :part 身躯; 掀翻-01 :aspect performance; consecutive :op2 穿透-01; 穿透-01; 穿透-01 :ARG0 身躯; 穿透-01 :ARG1 大门; 进入-01 :ARG0 大门; 进入-01 :aspect state ... (20 more)
Sentence 29 (疑似 手动 引爆器 的 小型 装置 也 被 发现 。)
  the gold has, you do not: 疑似-01 :ARG0 装置; 疑似-01 :ARG1 引爆器
  you have, the gold does not: 疑似-01 :ARG1 装置; 疑似-01 :ARG2 引爆器; 发现-01 :mod 也; 也
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 愤怒-01 :ARG0 individual-person; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 信息 :subtraction 名字; 交给-01 :ARG1 and; 交给-01 :aspect performance; 交给-01 :quote 表示-01; 妨碍-01 :ARG0 泄露-01; 工作 :mod 调查-01; 妨碍-01 :quote 表示-01; 泄露-01 :quote 表示-01 ... (22 more)
  you have, the gold does not: 愤怒-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 愤怒-01 :ARG1 泄露-01; 交给-01 :ARG1 信息; 泄露-01 :place 中; 中; 中 :op1 媒体; and :op2 妨碍-01; 妨碍-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular ... (7 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 要求-02 :ARG1 方; 方; 方 :mod country; country; country :name name; name; name :op1 "美"; 继续-01 :ARG0 方; 泄露-01 :ARG0 方; 继续-01 :aspect activity
  you have, the gold does not: 要求-02 :ARG1 美方; 美方; 继续-01 :aspect process
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 行为 :mod 背叛-01; 背叛-01 :ARG0 官员; 官员 :mod 我行我素; 我行我素; 背叛-01 :quote s32i2; s32i2; 不利-01 :ARG1 成功-01; 成功-01; 成功-01 :ARG0 行动-01; 行动-01; 行动-01 :mod 调查-01; 调查-01 :mod 国际; 调查-01 :aspect activity; 调查-01 :quote implicit-predicate ... (18 more)
  you have, the gold does not: 背叛-01 :ARG0 行为; 行为 :possessor 官员; 我行我素-01 :ARG0 官员; 我行我素-01; 我行我素-01 :aspect state; 不利-01 :ARG0 行为; 不利-01 :ARG1 取得-01; 取得-01; 取得-01 :ARG0 行动; 行动; 行动 :mod 国际; 行动 :mod 调查-01; 取得-01 :ARG1 成功; 成功 ... (24 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: 称-02; 称-02 :ARG0 报道-01; 称-02 :ARG1 and; 警察 :place country; 愤怒-01 :quote 报道-01; 表示-01 :temporal 后; 照片 :topic 爆炸案; 照片 :mod 现场; 展示-01 :quote 报道-01; 表示-01 :quote 报道-01; 反-01 :ARG0 警察; 反-01; 反-01 :ARG1 恐; 恐 ... (32 more)
  you have, the gold does not: 报道-01 :ARG1 称-01; 称-01; 称-01 :ARG0 company; 称-01 :ARG1 and; 愤怒-01 :temporal 后; 照片 :topic 现场; 爆炸案 :part 现场; 愤怒-01 :quote 称-01; 表示-01 :quote 称-01; 警察 :mod 反恐; 反恐; 摧毁-01 :ARG0 泄露-01; 泄露-01; 泄露-01 :aspect performance ... (28 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: 物品 :place park; date-entity :day 第二天; 第二天; date-entity :time h13m32; h13m32; 控制-01 :ARG0 小组; 控制-01 :ARG1 爆炸-01; 爆炸-01; 爆炸-01 :aspect process
  you have, the gold does not: 发现-01 :place park; date-entity :dayperiod 傍晚; 傍晚; date-entity :time h1m32; h1m32; 小组 :purpose 控制-01; 控制-01 :ARG1 爆炸; 爆炸
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 确认-02 :ARG1 物品; 确认-02 :ARG2 衣物; 遗留-01 :ARG2 现场
  you have, the gold does not: 确认-02 :ARG1 identity-91; identity-91; identity-91 :ARG1 物品; identity-91 :ARG2 衣物; 遗留-01 :place 现场; identity-91 :aspect state
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 提供-01; 提供-01 :ARG0 and; 提供-01 :ARG1 and; 提供-01 :ARG2 民众; 滞留-01 :ARG1 演唱会; 提供-01 :medium cultural-artifact; 提供-01 :aspect performance
  you have, the gold does not: 提供-02; 提供-02 :ARG0 and; 提供-02 :ARG2 民众; 滞留-01 :place 演唱会; 提供-02 :ARG3 and; 免费; 提供-02 :medium cultural-artifact; 提供-02 :aspect performance
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 走散-00; 走散-00 :ARG0 and; 孩子 :quant 许多; 走散-00 :place 演唱会; 走散-00 :temporal 后; 后 :op1 事发-01; 事发-01; 事发-01 :aspect performance; 走散-00 :aspect performance
  you have, the gold does not: 走散-01; 走散-01 :ARG0 and; 走散-01 :place 中; 中; 中 :op1 演唱会; 走散-01 :temporal 后; 后 :op1 发生-01; 发生-01; 发生-01 :aspect performance; 走散-01 :aspect performance
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: 走失-00 :ARG0 儿童; 走失-00; 走失-00 :aspect state; 提供-02 :ARG3 庇护-01; 庇护-01; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 庇护-01 :aspect performance
  you have, the gold does not: 走失-01 :ARG1 儿童; 走失-01; 走失-01 :aspect performance; 提供-02 :ARG3 庇护; 庇护
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name; 地处-01 :ARG0 station; 地处-01; 地处-01 :ARG1 下方; 地处-01 :mod 部分; 地处-01 :aspect state; 服务-01 :aspect process ... (2 more)
  you have, the gold does not: 暂停-01 :ARG0 station; name :op2 "维多利亚站"; station :quant 部分; station :place 下方; 暂停-01 :ARG1 服务; 服务; 暂停-01 :aspect performance; 继续-01 :temporal 第二天; 第二天; 继续-01 :aspect process
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: 袭击-01 :mod 骇人听闻; 骇人听闻; 袭击-01 :quote 称-01; 袭击-01 :aspect performance; 称-01 :aspect state; 情况 :manner 紧急; 主持-01 :temporal 第二天; 第二天 :temporal 早上
  you have, the gold does not: 骇人听闻-01 :ARG0 袭击-01; 骇人听闻-01; 骇人听闻-01 :aspect state; 称-01 :aspect performance; 情况 :mod 紧急; 主持-01 :temporal date-entity; date-entity; date-entity :dayperiod 早上; date-entity :weekday 第二天
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: 行为 :quote 称-01; 称-01 :aspect state; 受害-01 :aspect performance
  you have, the gold does not: 称-01 :aspect performance; 当地
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 举行-01 :temporal 第二天; 第二天 :temporal 晚上
  you have, the gold does not: 举行-01 :temporal date-entity; date-entity; date-entity :weekday 第二天; date-entity :dayperiod 晚上
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state
  you have, the gold does not: 暂停-01 :ARG1 活动; 活动 :mod 竞选; 活动 :topic 大选; 大选 :place country; 大选 :temporal date-entity; 暂停-01 :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; have-org-role-91; have-org-role-91 :ARG3 女王; 表达-01 :ARG1 同情-01; 同情-01; 同情-01 :ARG0 individual-person; 同情-01 :manner 深切; 深切 :degree intensifier; 同情-01 :aspect state; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 事件 :mod 可怕; 可怕; 影响-01 :quote 表达-01
  you have, the gold does not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 女王; 表达-01 :ARG2 人; 可怕-01 :ARG0 事件; 可怕-01; 可怕-01 :aspect state; 表达-01 :ARG1 同情; 同情; have-degree-91 :ARG1 同情; have-degree-91; have-degree-91 :ARG2 深切; have-degree-91 :ARG3 最; 最 ... (4 more)
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 专栏 :topic 政治; 后 :op1 事发-01; 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :aspect performance; and :op2 称-02; 称-02; 称-02 :ARG0 作家; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案; 解决-01 ... (35 more)
  you have, the gold does not: 专栏 :mod 政治; 后 :op1 发生-01; 发生-01; 发生-01 :aspect performance; and :op2 称-01; 称-01; 称-01 :ARG0 作家; 称-01 :ARG1 需要-02; 需要-02; 需要-02 :ARG2 寻找-01; 方案 :mod 解决; 解决; 寻找-01 :quote 称-01; 需要-02 :quote 称-01 ... (15 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: 举办-01 :ARG0 sports-organization; 仪式 :manner 默哀-01; 默哀-01; 默哀-01 :aspect performance; 举办-01 :purpose 此; 此; 开赛-01 :ARG0 game; implicit-predicate :ARG1 game; implicit-predicate; implicit-predicate :ARG0 and; identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 球会; 球会 ... (59 more)
  you have, the gold does not: 举办-01 :ARG0 association; association; association :name name; 仪式 :mod 默哀; 默哀; 开赛-01 :ARG1 game; 开赛-01 :ARG0 and; sports-organization :mod 当地; name :op1 "阿贾克斯"; sports-organization :place country; country; country :name name; 加强-01 :ARG0 association; 措施 :mod 防护 ... (18 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 庆祝-01; 庆祝-01 :aspect process; 游行-01 :aspect process; have-condition-91 :ARG2 顺利-01; 顺利-01; 顺利-01 :ARG0 夺冠-01; 顺利-01 :ARG0 sports-organization; 顺利-01 :aspect state; 声明-01 :temporal 之前; 之前; 之前 :op1 thing ... (38 more)
  you have, the gold does not: 仪式 :mod 游行; 游行; 仪式 :mod 庆祝; 庆祝; 举办-01 :quote 声明-01; have-condition-91 :ARG2 夺冠-01; 夺冠-01 :manner 顺利; 顺利; 夺冠-01 :quote 声明-01; have-condition-91 :quote 声明-01; 声明-01 :temporal 在此之前; 在此之前; and :op2 and; and ... (21 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: and :op1 献给-01; 献给-01; 献给-01 :ARG0 球会; 献给-01 :ARG1 奖杯; 献给-01 :ARG2 city; 献给-01 :temporal 后; 献给-01 :aspect performance; 捐出-01 :ARG0 and; and :op1 sports-organization; name :op1 "同城"; name :op2 "劲旅"; name :op3 "曼彻斯特城"; name :op4 "足球"; name :op5 "俱乐部" ... (19 more)
  you have, the gold does not: and :op1 献-01; 献-01; 献-01 :ARG0 球会; 献-01 :ARG1 奖杯; 献-01 :ARG2 city; 献-01 :temporal 后; 献-01 :aspect performance; 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; sports-organization :mod 劲旅; 劲旅; 劲旅 :mod 同城 ... (18 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; but-91 :ARG1 have-reason-91; name :op3 "俱乐部队"; 听闻-01 :ARG1 事件; identity-91 :ARG1 事件; identity-91 :ARG2 爆炸案; identity-91 :aspect state; 震惊-01 :degree intensifier; 震惊-01 :mod 相当; 参与-01 :ARG0 person; person; person :refer-number plural; have-rel-role-91 :ARG1 person; have-rel-role-91 ... (42 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 have-reason-91; name :op3 "俱乐部"; 听闻-01 :ARG1 爆炸案; 震惊-01 :degree 相当; 参与-01 :ARG0 妻儿; 妻儿 :possessor individual-person; 演唱会 :possessor individual-person; and :op2 得知-01; 得知-01 :ARG1 安然无恙-01; 安然无恙-01; 安然无恙-01 :ARG0 妻儿; 安然无恙-01 :aspect state; 得知-01 :temporal 事后 ... (36 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: 拿下-01 :ARG0 sports-organization; 拿下-01; 拿下-01 :ARG1 冠军; 冠军; 冠军 :mod 总; 总; 拿下-01 :place game; name :op2 "超级"; name :op3 "联赛"; 拿下-01 :aspect performance; 拿下-01 :temporal 甫; 甫; 决赛 :part 球队; 球队 :refer-number plural ... (33 more)
  you have, the gold does not: 球队 :mod 决赛; 活动 :mod 庆祝; 庆祝; 活动 :mod 游街; 游街; 活动 :mod 夺冠; 夺冠; 取消-01 :reason 突发事件; 突发事件; 突发事件 :mod 此一; 此一; 开赛-01 :ARG1 game; 开赛-01 :aspect performance; and :op2 投入-01 ... (12 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: identity-91 :ARG1 sports-organization; identity-91; identity-91 :ARG2 队伍; 队伍 :mod 另; 另; 队伍 :quant 1; 活动 :manner 直播-01; 直播-01; 直播-01 :aspect process; 举办-01 :ARG1 活动; 举办-01; 举办-01 :place sports-facility; identity-91 :ARG1 sports-facility; identity-91 ... (8 more)
  you have, the gold does not: include-91 :ARG1 sports-organization; include-91; include-91 :ARG2 队伍; 活动 :mod 直播; 直播; 订-01 :ARG1 活动; 订-01; 订-01 :mod 原; 原; 订-01 :aspect state; 活动 :place sports-facility; 因素 :mod 安全; 取消-01 :mod 也; 也
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: 成为-01 :ARG1 sports-facility; event :place 场地; event; event :name name; name :op1 "2017"; name :op2 "年"; name :op3 "欧洲"; name :op4 "冠军"; name :op5 "联赛"; name :op6 "决赛"; 成为-01 :ARG2 比赛; 比赛; 比赛 :mod 足球; 足球 ... (11 more)
  you have, the gold does not: 成为-01 :ARG0 sports-facility; 场地 :topic game; game; game :name name; name :op1 "欧洲"; name :op2 "冠军"; name :op3 "联赛"; name :op4 "决赛"; game :temporal date-entity; date-entity; date-entity :year 2017; 成为-01 :ARG1 足球比赛; 足球比赛; 足球比赛 :ord ordinal-entity ... (5 more)
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 写道-01; 写道-01 :ARG0 individual-person; 写道-01 :ARG1 and; 碎-01 :ARG0 心; 碎-01 :quote 写道-01; 觉得-01 :ARG1 抱歉-01; 抱歉-01; 抱歉-01 :quote 写道-01; 抱歉-01 :aspect state; 说-01 :quote 写道-01; 说-01 :aspect process; 写道-01 :ARG2 cultural-artifact; 写道-01 :temporal implicit-argument; implicit-argument ... (9 more)
  you have, the gold does not: 写-01; 写-01 :ARG0 individual-person; individual-person :mod 本人; 本人; 写-01 :ARG1 and; 碎-01 :ARG1 心; 碎-01 :mod 都; 都; 碎-01 :quote 写-01; 觉得-01 :ARG0 individual-person; 觉得-01 :ARG1 抱歉; 抱歉; 觉得-01 :quote 写-01; 不知-01 :ARG0 individual-person ... (15 more)
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: and; and :op1 确定-01; 确定-01 :ARG1 公司; 确定-01 :ARG2 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次 :part event; 场次 :place continent; 演出-01 :aspect process; 确定-01 :aspect state; and :op2 让-02; 让-02 :ARG2 and; and ... (6 more)
  you have, the gold does not: consecutive; consecutive :op1 确定-01; 确定-01 :ARG0 公司; 确定-01 :ARG1 取消-01; 取消-01 :ARG1 演出; 演出; 演出 :mod 场次; 演出 :place continent; event :part 演出; 确定-01 :aspect performance; consecutive :op2 让-02; 让-02 :ARG2 返回-01; 返回-01 :purpose 休息-01; 休息-01 :aspect activity ... (2 more)
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 拍到-01 :ARG2 individual-person; 拍到-01; 拍到-01 :ARG0 媒体; 拍到-01 :aspect performance; date-entity :timezone 下午; date-entity :day 翌日; and :op2 抵-02; 抵-02; 抵-02 :ARG0 individual-person; 抵-02 :ARG1 state; 抵-02 :aspect performance; and :op3 have-mod-91; have-mod-91 ... (12 more)
  you have, the gold does not: 拍-01; 拍-01 :ARG0 媒体; 拍-01 :ARG1 individual-person; date-entity :weekday 翌日; date-entity :dayperiod 下午; 抵-01 :ARG0 individual-person; 抵-01; 抵-01 :ARG1 state; 抵-01 :aspect performance; 拍-01 :ARG2 and; and :op1 憔悴-01; 憔悴-01; 憔悴-01 :ARG0 神情; 憔悴-01 :aspect state ... (5 more)
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 发表-01 :ARG1 声明-01; 声明-01; 声明-01 :ARG0 individual-person; 声明-01 :ARG1 and; and :op1 愿意-01; 愿意-01 :ARG1 支付-01; 丧葬 :mod 粉丝; 遇难-01 :ARG0 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01; 支付-01 :aspect process; 支付-01 :quote 声明-01; 愿意-01 :quote 声明-01; 举办-01 :ARG1 追思-01 ... (13 more)
  you have, the gold does not: 发表-01 :ARG1 声明; 声明; 愿意-01 :ARG1 声明; 愿意-01 :ARG1 and; and :op1 支付-01; 支付-01 :ARG0 individual-person; 费用 :possessor 粉丝; 遇难-01 :ARG1 粉丝; 支付-01 :aspect performance; 举办-01 :ARG0 individual-person; 举办-01 :ARG1 追思; 追思; 发表-01 :temporal 后; 后 :op1 发生-01 ... (3 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; and; 演唱会 :place 国家; 国家; 国家 :mod continent; name :op1 "欧洲"; 演唱会 :mod 部分; and :op2 巡回-01; 巡回-01; 巡回-01 :ARG1 continent; continent; continent :name name; name; 巡回-01 :aspect process ... (3 more)
  you have, the gold does not: 演唱会 :place country; country; country :quant 部分; country :mod 欧洲; 欧洲; and :op2 巡回; 巡回; 巡回 :place continent; 举行-01 :aspect performance; 宣布-01 :mod 也; 也
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01 :ARG1 地; 发生-01 :ARG0 事故; 发生-01 :aspect performance; 发生-01 :quote 宣布-01; identity-91 :ARG1 地; identity-91 :ARG2 city; city :mod country; and :op2 举行-01; name :op1 "公益"; name :op2 "演唱会"; name :op3 "One" ... (2 more)
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 重返-01 :ARG1 city; city :place country; identity-91 :ARG1 city; identity-91 :ARG2 地; 发生-01 :ARG1 事故; 重返-01 :purpose 举行-01; name :op1 "One"; name :op2 "Love"; name :op3 "Manchester"; identity-91 :ARG1 event; identity-91; identity-91 :ARG2 演唱会; 演唱会 ... (2 more)
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: 演出-01 :ARG0 艺人; 演出-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :aspect performance; 演出-01 :quote 宣布-01; and :op5 individual-person; individual-person; individual-person :name name; 包括-01 :quote 宣布-01; and :op3 超过-01; 超过-01 ... (8 more)
  you have, the gold does not: 宣布-01 :ARG0 implicit-argument; implicit-argument; 演出-00 :ARG0 艺人; 演出-00; 演出-00 :mod 共同; 共同; 演出-00 :aspect performance; and :op5 social-group; social-group; social-group :name name; and :op3 逾-01; 逾-01; 逾-01 :ARG1 资金; 资金 :quant 2500000 ... (4 more)
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: 领导人 :mod 国; 国; 国 :quant 多; 多; 政府 :mod 国; 表达-01 :ARG1 慰问-01; 慰问-01; 慰问-01 :aspect performance
  you have, the gold does not: 领导人 :mod 多国; 多国; 表达-01 :ARG1 慰问; 慰问; 包括-01 :ARG0 and
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (author :full-affirmative identity-91(s1)); (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (document-creation-time :before date-entity(s2)); (author :full-affirmative 临近-01(s2)); (author :full-affirmative 死亡-01(s2)); (author :full-affirmative 伤-01(s2)); (author :full-affirmative 爆炸-01(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (document-creation-time :before date-entity(s3)); (author :full-affirmative 临近-01(s3)); (演唱会(s2) :same-entity show(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (离开-01(s4) :overlap 事发-01(s4)); (离开-01(s4) :overlap 聚集-01(s4)); (聚集-01(s4) :overlap 购买-01(s4)); (author :full-affirmative 达-01(s4)); (author :full-affirmative 事发-01(s4)); (author :full-affirmative 离开-01(s4)); (author :full-affirmative 聚集-01(s4)); (author :full-affirmative 购买-01(s4)); (体育场(s3) :same-entity 体育场(s4)) ... (816 more)
  you have, the gold does not: (document-creation-time :before and(s2)); (举行-01(s1) :overlap 爆炸-01(s2)); (author :full-affirmative and(s2)); (爆炸-01(s2) :overlap 爆炸-01(s3)); (author :full-affirmative and(s3)); (演唱会(s2) :same-entity event(s3)); (爆炸-01(s3) :after and(s4)); (author :full-affirmative and(s4)); (and(s4) :after consecutive(s5)); (author :full-affirmative consecutive(s5)); (consecutive(s5) :after and(s6)); (author :full-affirmative and(s6)); (声称-01(s7) :before 爆炸-01(s2)); (声称-01(s7) :full-affirmative and(s7)); (声称-01(s7) :after 包括-01(s8)); (包括-01(s8) :after consecutive(s9)); (author :full-affirmative consecutive(s9)); (consecutive(s9) :after 受伤-01(s10)); (受伤-01(s10) :after and(s11)); (author :full-affirmative and(s11)); (individual-person(s11) :same-entity person(s11)); (and(s11) :after consecutive(s12)); (author :full-affirmative consecutive(s12)); (consecutive(s12) :after but-91(s13)); (author :full-affirmative but-91(s13)); (表示-01(s13) :full-affirmative and(s13)); (but-91(s13) :after consecutive(s14)); (author :full-affirmative consecutive(s14)) ... (94 more)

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
