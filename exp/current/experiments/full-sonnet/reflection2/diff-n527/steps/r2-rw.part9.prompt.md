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

- These notes come from Chinese (zh) text: news, wiki entries (including one about a tabloid newspaper and the rumours it spread), biographies, video games, TV shows and TV stations, reality-show season summaries (天桥 骄子), plot summaries, coins and products, tech, religion, history and culture (memorial archways), disasters and weather, war (Gaza, Myanmar) and education policy. The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence, even when the sentence has two clauses or a 。 inside it. Never write `multi-sentence`, and never write a second graph. Join clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`, `have-reason-91` or `:cause`.
  - **Every variable is defined once in the whole document. Check this before you finish.** In run 1, sentence 40 used `s40u` twice (for 整整 and for 许多). The graph could not be read, and the whole sentence was lost. In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:time` outside a date-entity, `:participant`, `:goal` for numbered destinations.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`.
  - Never invent a role name or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital`, `hospital-placeholder` or `城市` as an entity type.
    - A hospital → `facility`: 舒哈达 阿克萨 医院 → `(facility :name (name "舒哈达" "阿克萨" "医院"))`.
    - A street → `road`.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`, `:time (s28h / h19m30)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write numbers in digits: 697 万 → `6970000`; 24 , 470 → `24470`.
    - Exception: when 万元 is written, it stays the unit: 5.6 万元 → `:quant 5.6 :unit (万元)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(美元)`.
    - Exception: an English gloss in brackets after a term becomes a lowercase hyphenated concept through identity-91: 去冲突 地带 （ deconflicted zone ） → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → `(牌坊 :mod (贞孝) :mod (节烈))`, but 贞孝节烈 牌坊 → `(牌坊 :mod (贞孝节烈))`.
    - 贞节 旌表 制度 → `(制度 :mod (旌表 :mod (贞节)))`.
    - 奇闻 轶事 → two nodes `(and (奇闻) (轶事))`.
    - Never glue tokens together. Not 贞孝节烈 from 贞孝 节烈, not 收费电视 from 收费 电视, not 有线电视 from 有线 电视, not 全国政协 from 全国 政协, not 文化大革命 from 文化 大革命, not 爱国主义 from 爱国 主义.
    - Never split a single token: 第一夫人 is one node (not 夫人 with have-degree-91 for 第一).
  - A named person is `individual-person`. `person` is only for 我们/我/你, for 他们, and for a counted, unnamed "人" in a list (遇难者 中 1 人 … → `(person :quant 1 …)`).
- **Modal triples. This is the most frequent error, in every document:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event variable first. The runs again wrote `(s12b :full-affirmative s12c)`, `(s34a :partial-affirmative s34d)` and `(s21a :full-affirmative s21r)`. Write `(author :… X)` in all of these.
  - **Never use `:unspecified`.**
  - The gold writes `(author :full-affirmative X)` even for:
    - the content of 宣布, 指出, 称, 认为, 表示, 坚持, 写道, 写下, 告知 and 报告, when the author presents it as fact;
    - the complements of 须, 要求, 计划, 允许, 申请, 致力于, 开始, 希望, 呼吁, and of purposes.
  - **Rumour and second-hand reports → `(author :partial-affirmative X)` for the reported events:**
    - the content of X 引用 报导 , 据传, 传, 据 X 报导, 据 照片 显示, and a dubious source's 称/声称;
    - this applies to every event inside that content, including relative clauses and purposes;
    - the reporting verbs themselves (引用-01, 报导-01) stay `full-affirmative`.
  - **Every event node gets a modal triple**, not only the main verbs. This includes events in relative clauses (收费-01, 播放-01, 颁发-01, 演奏-01, 提供-01, 竞赛-01, 有关-01), purposes and complements. The gold has one triple per event.
  - An event with `:polarity -` takes `(author :full-negative X)`.
  - 能/可以/可/可能/似乎 → `neutral-affirmative`. Write no `:mod (可)` node: 冠军 设计师 可 得到 X → `(author :neutral-affirmative 得到-01)`, and the same for the 获得 joined to it.
    - 可 追溯 and 可 于 全国 … 接收 are neutral-affirmative.
    - 可能 is a modal, not a predicate node over its clause: 幕后 的 操作者 可能 是 民主党 → `(identity-91 …)` with `(author :neutral-affirmative identity-91)`. Never write 可能-01.
    - 不太可能 → `neutral-negative`. 无法/难以 → `partial-negative`.
- **`:quote` (from the content to the reporting event). The gold is not consistent across documents:**
  - The biography, reality-show and Gaza gold had none, even for 表示, 写下 “ … ”, 呼吁 and 告知. There the content is just a numbered argument (写下 感慨 ： “ … ” → `(感慨 :ARG1-of (identity-91 :ARG2 content))`).
  - In the tabloid document, which mostly retells what papers claimed (报导, 宣称, 指, 称, 表示, 声称, 道), the gold put `:quote` on the content events.
    - It points to the speech verb itself (报导-01, 宣称-01, 指-02, 称-02), never to 引用-01.
  - Use it in such report-heavy texts, and for a direct quotation in “ ” after 写道 or 说: 临时 裁决 中 写道 ： “ A ， 而是 B ” → `(写道-01 :ARG1 (and-but :op1 A :op2 B :quote s9x) :ARG2 (裁决-01 :mod (临时)))`.
- **Coreference:**
  - Link the document's main topic entity across sentences, including 该台, 该刊, 该 周报, 该 X, 本季, 其 and pronouns that refer to it. In a biography, chain every mention of the person (name, 他, implicit subjects) from sentence to sentence. The gold of the TV-station and archway documents linked the station or archway in almost every sentence, often each mention to the first one: `(s1x :same-entity s3x8)`.
    - Season summary: the show in sentence 1 = every later 本季; chain the 设计师 group, the 评审们, recurring named people (海蒂·克隆, 提姆·冈恩, Michelle), the magazine, the sponsors and the cities from sentence to sentence.
    - Also link recurring secondary referents: the source paper (大纪元 时报) from report to report, NASA, the photo, the airplane, 柯林顿, a news item and its later 该 新闻/此 新闻.
  - Link repeated events: 申请 … 申请 获批 → `:same-event`; 改组 … 改组 后 → `:same-event`; 通过 (a law) … 宣布 通过 → `:same-event`.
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
    - A named period that is an event: 文化 大革命 时期 → `(时期 :temporal-of (event :name (name "文化" "大革命")))`.
  - 当晚 → `:temporal (当晚)`. 当地 时间 → `:timezone (时间 :mod (当地))`.
  - **X 前/后 N 天/小时 (N days before or after X)** → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`. Never write `前 :op1 X :duration N`. 数天 后 → `(后 :op1 (temporal-quantity :quant (数) :unit (天)))`.
  - 事发 → `事发-01`, never 发生-01 with a 事 node.
  - 此后 → `(后 :op1 (此))`.
  - Keep 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 翌年, 早前, 去年, 今年, 近年, 近年来, 近期, 从小, 从此 and 过去 as word nodes.
  - Before/after and limits:
    - X 后 → `(后 :op1 X)`; the gold also wrote `:temporal (X-event :mod (后))`, and a "X 之后 ， Y" at the start of a sentence as `consecutive`.
    - X 前 → `(前 :op1 X)`; X 之前/以前 → `(之前/以前 :op1 X)`: keep the word as written. 25 年前 → `(前 :op1 (temporal-quantity :quant 25 :unit (年)))`.
    - 直到 X → `(直至/直到 :op1 X)`, as written.
    - 截至 date → `(截至 :op1 date)`. But 至 2007 年 meaning "by 2007" was a plain `:temporal (date-entity :year 2007)`.
  - 由 X 起 (from X on) → `:range (起 :op1 X)`. 在 四个月内 → `:range (内 :op1 (temporal-quantity :quant 4 :unit (月)))`.
  - **在 X 时 / 当 X 时**: write X directly as `:temporal X` (在 发表 文章 时 → `:temporal (发表-01 …)`), with no 时 node. 2000 年 总统大选 时 → `:temporal` of the election.
  - **在 X 的 同时 , Y → `(have-temporal-91 :ARG1 Y :ARG2 X)`**, never but-91.
  - **A span "X 至 Y 间" → `:duration (间 :op1 X :op2 Y)`; 在 X 至 Y 间 → `:duration (between :op1 X :op2 Y)`.** Write no 至 node inside a span. 小学 三 、 四年级 时 → `:temporal (between :op1 … :op2 …)`.
  - 2022 年 年底 → `(底 :part-of (date-entity :year 2022))`. 1930 年代 → `:era 1930`. 20 世纪 30 年代 → `(date-entity :century 20 :decade 30)`.
  - **A duration written with a unit noun is a temporal-quantity**: 数十 秒钟 → `(temporal-quantity :quant (数十) :unit (秒钟))`; 一天 的 时间 → `(时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))`, never `(时间 :quant 1 :unit (天))`. 短暂 拥有 → `:duration (短暂)`.
  - **Ages:** 13 岁 的 于海 → `:age (temporal-quantity :quant 13 :unit (岁))`, never a bare `:age 13`. 未满 15 岁 → `(满-02 :ARG0 person :ARG1 (temporal-quantity :quant 15 :unit (岁)) :polarity -)`.
  - Frequency: 每天 两次 → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`. A plain 每天 → `:frequency (每天)`.
  - **N 次 on one event (连续 3 次 空袭) → `:frequency 3` on the event**, with `:manner (连续)`. The Nth occurrence (第三次 袭击, 第 2 次 机会) → `:ord (ordinal-entity :value 3 :unit (次))`.
  - First times and batches: 首批 返校生 → `(返校生 :unit (批 :ord (首)))`. An event done 首次 → `:ord (ordinal-entity :value 1)`. 首任 主席 → `(主席 :mod (首任))`.
  - **Seasons and "the last one":**
    - 天桥 骄子 第十一季 → `(show :name (name "天桥" "骄子") :ord (ordinal-entity :value 11 :unit (季)))`. The ordinal is never a name op.
    - 本季 最后 一场 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`. Never `have-degree-91` with 后/最 for 最后.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.**
  - Use `-00` only when the lookup says "Not in PropBank", or when the gold list below gives `-00`. The gold list overrides the lookup: the runs wrote 接触-01 although 接触-00 is on the list.
  - Do not swap in a longer word: 成 → 成-01 (not 成为-01); 置于 → 置-01; 摄得 → 摄-00; 身染 → 染-02 (ARG1 the disease); 送 进 → 送进-01.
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
    - 位于 as a relative modifier → `(Y :ARG0-of (位于-01 :ARG1 place))`.
    - **设/设于/设 在 (set up, located at) → `设-01` (ARG1 the thing, ARG3 the place)**: 总部 设于 列治文 → `(设-01 :ARG1 (总部) :ARG3 (city …))`. Use 设有-01 only when 设有 is written. 不设 X 版 → 设-01 with `:polarity -`.
    - 售予 → `售-01` (ARG0 the seller, ARG1 the thing, ARG2 the buyer).
    - 批予 → `(批-01 :ARG0 X :ARG1 (予-01 :ARG0 X :ARG1 thing :ARG2 recipient))`.
    - 启播 (not in PropBank) → `(启-01 :ARG1 (播-01))`.
    - 放 上 → 放上-01. 放到 → 放到-01. 掉 往 / 调往 → 调往-01 (ARG1 the thing, ARG2 the destination).
    - 无意 X → `(无意-01 :ARG0 agent :ARG1 X)`, not X with `:polarity -`.
    - 告吹-00 and 考查-00 (gold).
    - 收费 as a modifier is an event: 收费 电视台 → `(电视台 :mod (收费-01))`. Likewise 竞赛 节目 → `(节目 :mod (竞赛-01))`.
    - 诉-00, 相隔-00, 隔-00, 穿着-00, 葬-00 (gold).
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
  - Recorded sense from an earlier document: 结合-01 for a union of a couple, with ARG1 the partners.
  - **Event nouns that have an entry are events, with an aspect:** 空袭-01, 袭击-01, 援助-01, 救援-01, 行动-01, 裁决-01, 分析-01, 道歉-01, 调查-01, 改革-01, 广播-01, 专访-01, 报导-01, 呼唤-01, 诅咒-01. Do not write them as bare entity nouns. Exception: the biography gold kept 体检, 政审, 通知 and 考核 as plain nouns when they are objects (通过 体检 → `:ARG1 (体检)`).
  - Light verb 进行 + an event noun → the event noun is the predicate: 进行 改革 → `(改革-01 :ARG1 company)`; 进行 过 秘密 检查 → `(检查-01 … :manner (秘密))`. Never write a 进行-01 head. Exception: 挑战赛 以 队制 形式 进行 → `进行-04` (aspect performance).
  - Progressive 正/正在 → no node; give the event `:aspect activity`.
  - A four-character idiom is one predicate: 不战而降-01, 行之有效-01, 脱颖而出-01 (ARG1 the contest: 在 考核 中 脱颖而出 → `:ARG1 (考核)`). Idiom adjectives used as attributes (荒诞不经 的 内容) → `:mod (荒诞不经)`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 运回-01.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 接触, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注.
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
- **Names:** every token of the name, and every punctuation mark inside it, is its own `:opN`. Never merge tokens (红 新月 会 → `"红" "新月" "会"`, not "新月会"; 美丽 佳人 杂志 → `"美丽" "佳人" "杂志"`).
  - The middle dot is its own op when it is a separate token: 何塞 · 安德烈斯 → `"何塞" "·" "安德烈斯"`. A name written as one token (海蒂·克隆) stays one op.
  - Quotation marks “ ” and 「 」 around an ordinary name are not ops.
    - **Exception: a quoted article headline after 一篇/新闻 is a `publication` whose name is every token, the 「 」 included.** Do not analyse the headline's content: 一篇 「 苏联 复制 一万个 希特勒 」 → `(publication :name (name "「" "苏联" "复制" "一万个" "希特勒" "」") :quant 1 :unit (篇))`.
    - 该刊 的 一篇 新闻 「 … 」 → `(新闻 :ARG1-of (identity-91 :ARG2 (publication …)))`.
  - Book-title marks 《 》:
    - The tabloid gold kept 《 》 as ops in newspaper names (《 世界 新闻 周报 》 → `"《" "世界" "新闻" "周报" "》"`), and so did the earlier lists of game and TV-program names.
    - The biography gold dropped them for newspaper, magazine and law names (《 解放军报 》 → `"解放军报"`).
    - Default: keep them when the text is about publications; drop them in a biography.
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
  - A name followed by its generic head noun: the head noun is an op (Mac 电脑, M2 处理器, 哈伯 望远镜 → `(product :name (name "哈伯" "望远镜"))`). 一辆 2013年 型 Lexus GS 汽车 → `(vehicle :name (name "Lexus" "GS" "汽车") :mod (型 :temporal (date-entity :year 2013)) :quant 1 :unit (辆))`.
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
  - TV stations and companies (城市 电视, 新 时代 集团) → company. TV channels and programs (城市 2 高清 台, 《 在 加 学 英语 》) → `broadcast-program`; a single news show or a reality show was written `show`. A named performance or exhibition (展演) → `show`.
  - **News media are `newspaper`: papers, and also news websites and news TV as sources (新华网, 凤凰网, 环球网, 新浪网, 新唐人 电视, 中央 电视台 网站 → one name `"中央" "电视台" "网站"`). Never company.**
  - Teams in a competition (梦之队, 保持真我队) → `organization`, never social-group. A member: `(队员 :part-of (organization "保持真我队"))`; 梦之队 的 设计师 → `(设计师 :part (organization "梦之队"))`.
  - **世界 中央 厨房, 联合国 and its agencies (联合国 国际法院, UNRWA, OCHA) → `international-organization`.**
  - Other NGOs (红 新月 会, 啤令猫) and associations, societies and federations (中国 音乐家 协会, 全国 文联, 学会) → `organization`; academies and learned societies (俄罗斯 科学院) → `academic-organization`.
  - Schools: 大学/学院 (北京 大学, 中央 音乐 学院) → `university` (school also occurred). A 美术馆 → `museum`.
  - **加沙 and 加沙 地带 → `local-region`**, never `location`. 温哥华 地区, 大 温哥华 地区 → local-region. 加东/加西 → country-region.
  - Cities and regions:
    - 香港, 深圳, 广州, 宁波, 拉法, 温哥华, 成都, 日照, 高密, 纽约, 纽约市, 巴格达 → `city`.
    - 台湾 and 中国 大陆 → `country-region`. 前 苏联 → `(country-region :name (name "前" "苏联"))`.
    - Provinces: 广东, 卑诗省, 湖南省, 山东 → `province`. 夏威夷 → `state`.
    - 欧洲 → `continent`. 中东 → `world-region`. 地球, 火星, 月球 → `planet`.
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
  - Religion and publications: 梵蒂冈 → country. 天主教 → religious-organization. 天文台 → organization. 维基 新闻, 厦门 晚报, 解放军报 and 中国 艺术 报 → newspaper; 音乐 周报 and 美丽佳人 → magazine.
    - An issue of a magazine: 2013 年 5 月 号 美丽佳人 美国版 的 封面 → `(封面 :part (magazine :name (name "美丽佳人" "美国版") :time (date-entity :year 2013 :month 5)))`.
  - Companies (苹果, Meta, 英特尔, 微软, Google, 惠普公司, 欧莱雅, 美国 媒体 公司) → company. Devices → product. Diseases (艾滋) → `disease`.
  - Video game → `game`; film or statue → `work-of-art`; ship or TARDIS → `ship`.
  - Universities → `university`; stadiums → `sports-facility`; roads → `road`; shopping centres → `building`; 台铁 北回线 → `railway-line`; a named earthquake → `earthquake`; festivals and camps (军乐 节, 管乐 夏令营) → `festival`; DSE → `event`; a law (国歌法) → `law`.
  - **Geographic coordinates** → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)` as `:place` of the event.
- **Persons, roles and pronouns:**
  - **An office, post or membership: the role noun with `:ARG3-of (have-org-role-92 :ARG2 organization)`; with a named holder, `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`.**
    - Never link a post to its organization with `:part-of`, `:place` or `:mod`, and never use identity-91 for an office. The runs did this in every sentence of the biography, and again in the tabloid (美国 前 总统 柯林顿).
    - The biography, reality-show and tabloid gold wrote the concept as `have-org-role-91`, with the same ARG2 (organization) and ARG3 (title). Earlier gold wrote -92. Either name is accepted; the structure is what counts.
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
    - 真凶 X → `(X :ARG1-of (identity-91 :ARG2 (真凶)))`; 人道主义 组织 世界 中央 厨房 → identity-91 to `(组织 :mod (人道主义))`; 超级 名模 海蒂·克隆 → identity-91 to `(名模 :mod (超级))`; 一位 美国 天文 学家 X → identity-91.
    - A short noun before a name (寡妇 X) may also be `:mod (寡妇)`.
    - A biography's opening appositions (于海 ， 山东 日照 人 ， … 指挥家 ， …) → an `and` of identity-91.
  - Kinship and personal relations → `have-rel-role-92`: `(X :ARG1-of (have-rel-role-92 :ARG2 (Y) :ARG3 (父)))`. A plain 他 的 弟兄 → `(弟兄 :possessor X)`. 母公司 X → `(X :ARG1-of (identity-91 :ARG2 (公司 :mod (母))))`.
  - Pronouns:
    - **他/她 for a human (in the biography, every 他 = 于海) → `(individual-person :refer-person 3rd :refer-number singular)`.** 他们 → plural. 我们 → `(person :refer-person 1st :refer-number plural)`. Non-human 它/之/此/其/为此 → `thing`.
    - **A pronoun whose referent is named in the same sentence is that referent's variable. Both runs broke this again.**
      - 主持人 为 海蒂·克隆 ， 她 会 … 担任 评审 → 担任-01 `:ARG0` is the 海蒂·克隆 variable, with no new person node.
      - 保持真我队 … ， 结果 他们 选择 了 Michelle → `:ARG0` is the team's variable.
      - In 根据 以军 的 说法 ， 他们 得到 情报, 他们 = 以军.
      - 世界 新闻 周报 宣称 他们 的 报导 … ， 他们 的 标语 → the newspaper's variable; 其 内容 , 该 周报 … → the 周报 variable, not `thing`.
      - 凭借 他 的 努力 and 其 优胜 设计 → the possessor or agent is the subject's variable.
    - 该 组织/该 团体 stays `(组织 :mod (该))`. 该台 may be one node (该台). 该刊/该文/该报 → `(刊/文/报 :mod (该))`.
  - A subject that is left out → `(implicit-argument)`. Keep it implicit; do not copy in the name from another sentence.
  - Numbers of people: 两人 → `(人 :quant 2)`; 众人 → `(人 :quant (众))`. X 等人 → `(人 :ARG2-of (include-91 :ARG1 (and X (等))))`.
  - **"X 中 N 人 为/来自 …" (a breakdown of a group)** → `(include-91 :ARG1 (and (person :quant 1 :ARG0-of (来自-01 …)) …) :ARG2 (遇难者))`.
    - A subgroup (其中 两名 …) → `:ARG2-of (include-91 :ARG1 subgroup)`. A plain 其中 before a noun (其中 许多 内容) → `:mod (其中)`; never `:part-of (其中)`.
    - 其中 27 人 为 儿童 → `(人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童)))))`.
    - 粤语 、 国语 和 旁遮普语 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and … (等))))`.
    - "X 之一" (被 评为 十大 假 新闻 之一) → `(thing :ARG1-of (include-91 :ARG2 X))`.
    - A list after a colon naming members (时尚之都 ： 伦敦 、 巴黎 …) → `(时尚之都 :ARG1-of (include-91 :ARG2 (and …)))`; X 当中 的 3 款 → include-91.
  - 有 + noun meaning "some" → `:quant (有)` on the noun.
  - **Agent nouns:**
    - Keep a single token whole: 工作者, 幸存者, 遇难者, 援助者, 狙击手, 操作员, 观察员, 上班族, 雇员, 演奏员, 指挥家, 别人, 优胜者 (never `者 :ARG0-of 优胜-01` or 胜-01).
    - Split only these two-token phrases and compounds:
      - 工作 人员 → `(人员 :ARG0-of (工作-01))`;
      - 存活 下来 的 人员 → `(人员 :ARG0-of (存活-01))`;
      - 负责人 → `(人 :ARG0-of (负责-01))`;
      - 死者 → `(者 :ARG0-of (死-01))`; 好事者 → `(者 :ARG0-of (好事-00))`; 读者 → `(者 :ARG0-of (读-01))`.
    - 人道 工作者 → `(工作者 :mod (人道))`.
    - 无人机 操作员 → `(操作员 :mod (无人机))`.
- **Compounds of modifier + head:**
  - Split usual ones: 关键词 → `(词 :mod (关键))`; 小游戏 → `(游戏 :mod (小))`; 炸弹 袭击 → `(袭击-01 :instrument (炸弹))`; 恐怖袭击 → `(袭击-01 :mod (恐怖))`.
  - Do not split: 生命条, 名侦探, 本季, 本集, 每队, 时装周, 妻儿, 新币, 铸造量, 坏事, 男女, 首款, 返校生, 性行为, 国家级, 重灾区, 邻国, 山泥, 桌椅, 上班族, 副司长, 站内, 境内, 每小时, 黑雨, 营养不良 (→ 营养不良-01), 大饥荒, 原居国, 水电, 每一辆, 各地, 节孝祠, 定义户, 贞节牌坊, 宣传队, 视唱练耳, 德艺双馨, 会上, 各季, 时尚之都, 创业金, 生死战.
  - **发行量 (circulation) → `(量 :quant-of (发行-01 :ARG1 paper) :ARG1-of (have-quant-91 :ARG2 1200000 :unit (份)))`** with 达到-01/跌-01 as the verb.
  - Recorded split: 淘汰 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)))))`.
  - 每队 设计师 → `(设计师 :part (每队))`. 两队 设计师 → `(设计师 :part (队 :quant 2))`.
  - Material: 银质 硬币 → `(硬币 :material (银质))`; 五金 素材 → `(素材 :material (五金))`.
  - Purpose of equipment: 保护 装备 → `(装备 :purpose (保护-01))`.
  - A subject-matter modifier was often `:topic`: 庆典 活动 → `(活动 :topic (庆典))`, 管乐 大赛 → `:topic (管乐)`, 乐评 界 → `(界 :topic (乐评))`, 毕业 晚会 礼裙 → `(礼裙 :topic (晚会 :mod (毕业)))`, 秋装 系列, 香水 发布会, 缝纫 助手, 时尚 编辑, 八卦 小报, 外交 政策.
  - Coordinated attributes of one noun (正规 和 紧张 的 阶段) → two `:mod` on the noun, with no `and` node. 男 、 女 侍应 服 → two nodes `(侍应服 :mod (男))`, `(侍应服 :mod (女))`.
  - Parts of a newspaper (纸本, 网络版, 版面, 头版, 内容): `(纸本 :part-of paper)`.
- **Stative adjectives that have an entry are events with their subject as `:ARG0`:**
  - Words: 奇怪-01, 真实-01, 不同-01, 特殊-01, 严重-01, 有限-01, 大-01, 低-01, 突然-01, 精良-01, 强大-01, 必要-01, 安全-01, 朴实-01, 大方-01, 适度-01, 严谨-01, 荒唐-01, 荒谬-01, 可笑-01, 著名-01. 路线 安全 → `(安全-01 :ARG0 (路线))`.
  - Use `have-mod-91` only for words the lookup does not find (版本 不 统一 → `(have-mod-91 :ARG0 (版本) :ARG1 (统一) :polarity -)`; 两队 人数 不均 → `(have-mod-91 :ARG0 (人数 :part (队 :quant 2)) :ARG2 (不均))`; 内容 荒诞不经 → `(have-mod-91 :ARG1 (内容) :ARG2 (荒诞不经))`).
  - Attributive adjectives before a noun (富有 的 人家, 显赫 地位, 有名 的 牌坊, 统一 标准, 剩下 的 时间, 奇怪 的 新闻, 狰狞 的 脸庞) were plain `:mod (word)` in the gold.
  - Degree words (很, 非常, 十分, 极为, 太, 更 + adjective) → `:degree (word)`, also on verbs: 非常 看重 → `(看重-01 :degree (非常))`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`.
    - Exception: 最后 一 X is an ordinal (see Times).
    - 最富 创意 → `(have-degree-91 :ARG2 (富-01 :ARG1 (创意)) :ARG3 (最))`.
    - 其中 最 著名 的 → `(著名-01 :ARG0 X :ARG2-of (have-degree-91 :ARG3 (最)) :mod (其中))`.
  - 创下 新高 → have-degree-91 on the quantity, with no 创下 node.
  - Emphatic 更 on a verb (更 被 直接 命中) → `:mode expressive` on the verb.
- **Reported speech:**
  - The content of 称/表示/指出/认为/宣布/说/写道/报导/坚持/宣称/指/声称 is ARG1 of the reporting verb.
  - **X 引用 报导 ， content → `(引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 content))`.** Keep the 引用-01 root, even when 形容 follows (形容 is then on 报导-01). The gold also wrote `(and (引用-01 :ARG0 X) (报导-01 :ARG0 X :ARG1 content))`.
  - 情报 称 X → `(情报 :ARG1-of (identity-91 :ARG2 X))`.
  - 根据/据 X 的 说法/报告/报道:
    - With a reporting verb (据 观察员 报告 , Y): the reporting verb is the root, `(报告-01 :ARG0 X :ARG1 Y)`.
    - 据 X 所言 → `(言-02 :ARG0 X :ARG1 Y)`. 据 照片 显示 → `(显示-01 :ARG0 (照片) :ARG1 Y)` as the root.
    - With no verb: `:source X` or `:ARG1-of (have-source-91 :ARG2 X)` on the top node.
  - 据传 / 传 → `:mod (据传)` on the event, or `(传-01 :ARG1 event)` when 传 stands alone; never 据传-01 as a root.
  - "X 是 指 Y" → `(identity-91 :ARG1 X :ARG2 Y)`, with no 指 node. 指 meaning "claims" → 指-02.
  - A news item described by its content (看到 … 的 新闻) → `(新闻 :ARG1-of (identity-91 :ARG2 content))`. A headline as 标题 为 X → `(identity-91 :ARG1 (标题 …) :ARG2 X)`.
  - **是否 X → `(truth-value :polarity-of X)`**, never `:polarity umr-unknown`. 如何/为何 → `umr-unknown`.
  - 报称 → `(报-01 :ARG1 (称-02 …))`.
- **Discourse connectives:**
  - **因为/由于 X ，所以/于是 Y and X 致使/导致/造成 Y → `(have-cause-91 or have-reason-91 :ARG1 Y :ARG2 X)`.** Write no 致使 node and no 于是 node. Keep 导致-01 only inside a relative clause (因为 … 而 导致 的 意外), or when 导致 is the verb after 由于 X (由于 X ， 有时 会 导致 Y → `(have-reason-91 :ARG1 (导致-01 :ARG1 Y) :ARG2 X)`). In 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选, the gold wrote `(have-reason-91 :ARG1 (入选-01 :polarity -) :ARG2 (exist-91 … :reason (咳嗽-01)))`, with no 导致 node.
  - A bare 因此/因而 or 有见于 X → `(have-reason-91 :ARG1 result :ARG2 cause)`, with no 有见于 node. "X ，所以 必须 Y" inside reported content → have-reason-91 too.
  - 鉴于 X (的 关系) → `:reason X` on the clause it explains, or `:ARG1-of (have-reason-91 :ARG2 X)` on it. Do not make it the root over the whole sentence. A sentence-initial 但 in front of 鉴于 was dropped.
  - **因/因为/由于 X with no 所以 → `(Y :reason X)` or `(Y :cause X)`; not a have-reason-91 root.** 由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 … → `(称为-01 … :reason (内容 :possessor <周报> :mod (荒诞不经)))`. 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`.
  - 但/但是/然而/不过 → `but-91`; 虽然/尽管 X ，但/仍 Y → `but-91` too (尽管 当局 认为 … ， 柯林顿 仍 要求 … → `(but-91 :ARG1 要求 :ARG2 认为)`).
    - With 即使 X，还是 Y inside reported content → `(but-91 :ARG1 X :ARG2 Y)`.
    - A sentence-initial 不过/然而 that only links to the previous sentence, with no contrast inside the sentence, was usually dropped: 不过 至 2007 年 … → just the clause.
  - 然而 at the start of a sentence that has 因此 inside it: the gold kept only `have-reason-91` as the root.
  - Contrasting clauses:
    - 而 … 则 between two parallel clauses (遗体 运回 …，而 雇员 则 葬 在 …) → `contrast-91`. The gold also wrote `and-contrast` (而 湖南省 则 至少 有 1 座). Use the same for two contrasting clauses joined by nothing.
    - **Drop 则 itself:** write no `:mod (则)`.
    - A plain clause-linking 而 (而 优胜者 会 获得 …, 而 节目组 并 …) → `and`. 却 → `:mod (却)`.
  - 尽管 X after the main clause, with no 但 → `:concession X`. 即使 elsewhere → `:concession`.
  - 不是 X 而是 Y → `and-but`.
  - 若/如果 X，Y and 只有 X 才 Y → `(have-condition-91 :ARG1 Y :ARG2 X)`. 必须 X 才能 Y → `(Y :condition X)`.
  - 随着 X → `:temporal (随着 :op1 X)`. 恰逢 X → `:temporal (恰逢 :op1 X)`.
  - Purpose and benefit:
    - 为/为了/以便/以 X (purpose) → `:purpose X`. A sentence-initial 为了 X ， Y was written `have-purpose-91` or `have-reason-91 (:ARG1 Y :ARG2 X)` in the tabloid gold.
    - 为 X 建/撰写/设计 (for someone) → `:affectee X`.
    - 通过 立法 (by means of) → `:medium (立法-01)`. 透过 X ， 并 Y → `(Y :purpose-of X)` was the gold.
  - **除了 X 外 , Y → `(subtract-91 :ARG1 Y :ARG2 X)` as the root.**
  - **Sentence-initial 如/例如 → `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)` as the root**, never `implicit-argument :example`. Run 1 missed it again (如 全世界 在 争论 … 时 ， 它 … 刊登 …).
  - Sentence-initial 此外/另外/然后 → `(and :op1 (implicit-predicate) :op2 clause)`. The biography gold sometimes dropped 此外/另外 entirely; both are accepted.
  - **`consecutive` only when the text marks a sequence (然后/随后/之后/结果/后来/甚至 … 后来). Otherwise use `and`**, also for narrated events, plot summaries, rules of a challenge, encyclopedia entries, histories and biographies (来到 纽约 ， 并 被 告知 … ， 而 节目组 … 分为 两队 → `and`; 出生 …，成长 于 …; 创办 …，获 牌照 …，并 启播). With 结果: `(consecutive :op1 A :op2 (B :mod (结果)))`.
  - 并/且/和/及/、 between nouns → `and`; 或 → `or`. Examples after a noun: 如/例如/等 → `:example (and …)`; the gold kept a final `(等)` op inside that `and`. A list after 题材 有 … 等 → `(题材 :example (and …))` with no exist-91.
  - A main clause "X 受(到) Y 影响" → `(影响-01 :ARG0 Y :ARG1 X)`.
- **Adverbs:**
  - The gold usually drops 并 and 则 in clause links (并 于 …, 并设, 并 担任, 并会, 新闻 并 置于 …). Never write `:mod (则)`; avoid `:mod (并)` (the runs wrote it in almost every sentence; the gold kept it only once or twice).
  - The gold often drops adverbs of this kind: 都, 也, 亦, 还, 还是, 仍, 首先, 随即, 已/已经, 遂, 同时, 完全, 更 (on a motion verb), 不仅, 就, 早. If you write them, write `:mod (word)`. 曾, 同样, 分别, 竟然, 甚至 and 却 were kept as `:mod (word)` or `:temporal (曾)`. Never make these a `:temporal` or `:manner` of their own.
  - Time words with content → `:temporal (word)`: 最终, 最后, 之后, 立刻, 后来, 当时, 此前, 事先, 一直, 终于, 即将, 暂时, 从 (从不).
  - Manner words → `:manner`: 接连, 亲自, 亲, 一同, 纷纷, 公开, 逐步, 逐渐, 陆续, 精确, 直接, 清楚, 误, 大肆, 轮流, 顺利, 随意, 秘密, 特意, 意外, 严格. 连续 (N 年) → `:mod` or `:frequency`; 先后 → `:mod` or `:temporal`.
  - Frequency words (经常, 有时, 通常, 每天, 多次, 再次, 重复) → `:frequency`.
- **Locatives:**
  - 在 X 上/中/下/内 (a place) → `:place (上/中/下/内 :op1 X)`. **When X is an event or a process (在 行动 中, 过程 中) → `:temporal`**: 在 行动 中 身亡 → `:temporal (行动-01)`; 过程 中 → `:temporal (中 :op1 (过程))`.
  - **本次 挑战 / 在 上场 挑战 中, as the setting of a sentence → `:place (挑战 :mod (本次))` on the main event**, never `:temporal` on a participant. 本次 挑战 的 材料 / 优胜者 → `:place` on that noun.
  - A part of a place: 加沙 南部 的 医院 → `(医院 :part (南部 :part (local-region "加沙")))`. 加沙 地带 北部 港口 → `(港口 :part (北部 :part …))`.
  - Moving into a vehicle: 移动 到 第二 辆 车 → `(移动-01 :ARG0 people :goal (车 :ord (ordinal-entity :value 2 :unit (辆))))`.
  - **An ordinal with a classifier keeps the classifier as `:unit`**: 第二 辆 → `(ordinal-entity :value 2 :unit (辆))`; 第十二届 → `:unit (届)`; 第二十九次 会议 → `(会议 :ord (ordinal-entity :value 29 :unit (次)))`. A numbered item in brackets (1 台) → `:ord (ordinal-entity :value 1)`.
- **Non-verbal clauses:**
  - "A 是/为 B", apposition and 即 X → `identity-91`. 并非/不是 B → identity-91 with `:polarity -`. "A 是 B 、 是 C" → an `and` of two identity-91.
    - The first sentence of an entry, "X 是 一个 … 节目 ， 在 date 由 美国 首播" → one identity-91 root, with the second clause as a relative on X: `(show :ARG0-of (首播-01 :place (country "美国") :temporal date))`.
    - "X 是 一份 … 小报 ， 以 … 而 闻名" → the same: one identity-91, with `(小报 :ARG1-of (闻名-01 :reason (报导-01 …)))` hanging on B. Never an `and` of two clauses.
    - Purpose as identity: 大部分 的 报导 都 以 博君一笑 为 目的 → `(identity-91 :ARG1 (目的 :purpose-of (报导-01 …)) :ARG2 (博君一笑))`.
  - "X 是 由 A 设计 的 Y" → the verb is the root.
  - **有 with a person or group as owner → `have-91` (ARG1 owner, ARG2 thing), never exist-91.** 每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 → `(have-91 :ARG1 (设计师 :part (每队)) :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 (monetary-quantity :quant 1000 :unit (美元)))) (时间 :ARG1-of (identity-91 :ARG2 (temporal-quantity :quant 1 :unit (天))))) :purpose (完成-01 …))`. This pattern recurs in almost every sentence of a challenge summary; both runs used exist-91 every time.
    - 具有 a nationality or feature → `have-91` or 具有-01. "每天 只有 N 时间" → `(have-91 :ARG0 owner :ARG1 (时间 …))`.
  - "本季 有 16 位 设计师 争取 X" (有 introducing the subject of a verb) → no have/exist node: `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :ARG2 (头衔 :mod (冠军)) :temporal (本季))`.
  - exist-91 cases:
    - a bare place with something in it (台金 地区 内 有 10 座 牌坊; 整个 高密 只有 8 个 名额; 国歌 中 有 X → `(exist-91 :ARG1 (中 :op1 (国歌)) :ARG2 X)`; 机身 和 机翼 上 有 标志);
    - "A 和 B 没有 关系";
    - a feature written as "X 具有 … 特征" → `(exist-91 :ARG1 X :ARG2 (特征 …))`.
  - 位于 as a main clause → `位于-01` or `have-place-91`. 第三 次 遇袭 地点 则 在 公路 旁边 → `(have-place-91 :ARG1 (地点 …) :ARG2 (旁边 …))`.
  - **Passive 获/被 + verb by an agent: 获 X 发放 牌照 → `(获-01 :ARG0 recipient :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 X)))`.**
    - Use the same for 道路 获 以色列 指定 为 Y → `(获-01 :ARG0 (道路) :ARG1 (指定-01 :ARG0 以色列 :ARG1 道路 :ARG2 Y))`.
    - A plain 被 X verb → the verb with X as its agent (被 老师 分配 → `(分配-01 :ARG0 (老师) …)`). 为 X 所 引用 → `(引用-01 :ARG0 X …)`.
  - A relative clause on a noun is a predicate on that noun: `(地点 :place-of (袭击-01 …))`; `(剧院 :place-of (工作-01 …))`.
- **Quantities and classifiers:** put `:quant` and `:unit` on the counted noun; the measure word is never the head.
  - 7 名 人道 工作者 → `(工作者 :quant 7 :unit (名) :mod (人道))`. 十余所 大学 → `(大学 :quant (十余) :unit (所))`. 一篇 X → `(X :quant 1 :unit (篇))`, never a 篇 head.
  - X 的 一种 → `(X :quant 1 :unit (种))`.
  - Coins and stamps by face value: `(金币 :quant 3 :unit (美元))`. A price or sum of money on its own → monetary-quantity. A sum attached to a noun → identity-91 (十万美元 创业金 → `(创业金 :ARG1-of (identity-91 :ARG2 (monetary-quantity …)))`) or 价值-01 when 价值 is written.
  - **约 N → `(约 :op1 N)`; never 左右 for 约. N 左右 → `(左右 :op1 N)`. N 多 → `(多 :op1 N)`. 数百 → `(数 :op1 100)`. 三到 四个 → `(or :op1 3 :op2 4)`.**
  - 至少 N → `:quant N :mod (至少)` on the noun.
  - Distances → `distance-quantity`. Earthquake magnitudes → `seismic-quantity`. Percentages → `percentage-entity` (100% 是 虚构 的 → `:mod (percentage-entity :value 100)` on the event).
  - Vague counts stay words: 数 小时 → `(temporal-quantity :quant (数) :unit (小时))`.
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`: 以 纽约 为 灵感 → `(为-02 :ARG0 (city "纽约") :ARG1 (灵感))`, never with the designer as ARG0. 视 X 为 Y → `(视-02 :ARG1 X :ARG2 Y)`. 以 自己 的 摸索 为主 → `(为主-01 :ARG0 … :ARG1 (摸索-02 :ARG0 X))`.
  - 开始/继续 + verb: `(继续-01 :ARG1 verb)`, `(开始-01 :ARG1 verb)`. In 移动 到 车 继续 逃命, 继续-01 is the `:purpose`, with `:ARG1 (逃命-01)`.
  - 选择 X 加入 Y → `(选择-01 :ARG1 (X :ARG0-of (加入-01 :ARG1 Y)))`.
  - 在 X 的 护送 下 → `:manner (护送-01 :ARG0 X)`.
  - 无需 + verb → the verb with `:polarity -`. 难/难以 + verb → the verb with `:polarity -`. 没有 必要 X → `(必要-01 :ARG0 X :polarity -)`.
  - Negation 不/未/没 → the word plus `:polarity -`. 达不到/达 不到 → `(达到-01/达-01 :polarity -)`. 未经 X → `(经-01 :ARG1 X)` with `(author :full-negative 经-01)`.
  - Words with their own entries: 不同-01, 不再-01, 不足-01, 不知-01, 不错-01, 不治身亡-01. 不足 一天 的 时间 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity :quant 1 :unit (天))))`.
  - Casualties:
    - In casualty lists the persons are `:ARG1`: `(罹难-01 :ARG1 (人 :quant 17))`.
    - 身亡-01 and 死亡-01 take ARG0/ARG1 as the lookup gives them.
    - X 全员 身亡 → `(身亡-01 :ARG0 X)`, with 全员 optional.
  - Weather: 水浸 → `(浸-01 :ARG2 (水))`; 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 五百 年 一 遇 → rate-entity-91 with `:aspect habitual`.
  - TV and games: episodes → `(集 :ord (ordinal-entity :value 5) :part-of (系列 … :part-of (show …)))`; scores → `score-entity` or `score-on-scale-91`; game mechanics → identity-91 and `state`. 本集 为 第十一季 回顾 → `(identity-91 :ARG1 (本集) :ARG2 (回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季)))))`.
- **Demonstratives, quantifiers and possession:**
  - 此/这/该/这场/这次/本次 X → `(X :mod (word))`. 这张/这架 X → `(X :mod (这) :unit (张/架))`. 每个 X → `(X :mod (每个))`. 本季 的 X → `(X :mod (本季))`.
  - 所有/许多/大量/部分/任何/一些/更多 X → `:quant` or `:mod (word)`.
  - X 的 Y → `(Y :possessor X)`. The gold often wrote it inverted, as `(Y :possessor-of X)`; either form is accepted. A non-owner X 的 Y (国歌 的 速度, 国歌 的 教育 意识, 冠军 的 头衔) was `:mod X` in the gold.
  - Parts and members:
    - Members of a group are linked with `:part`: 车队 的 工作者 → `(工作者 :part (车队))`.
    - An organization's staff are linked the same way: 世界 中央 厨房 的 工作者 → `(工作者 :part (international-organization …))`; 解放军 军乐团 的 学员 → `(学员 :part (armed-organization …))`.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`. This includes events of a summarized episode or challenge (得到, 获得, 进行, 争取, 担任 常座 评审, 回顾), and 停刊, 称为, 引用, 发现; the runs often wrote `state` or `process` for them.
  - Ongoing (正在, 正 面临) → `activity`. 继续-01 → `activity`.
  - States, identity, have-91/exist-91, 须-01/必须-01, 拥有 and holding a post → `state`.
  - Repeated or customary acts → `habitual`:
    - a station's broadcasting, 播放 of programs, 连续 十年 提出 提案, an assigned instrument to play;
    - a paper's 发行/报导/综合 and its other routines;
    - policies.
  - Plans (计划) and unfinished motion or attempts → `endeavor`; the planned event → `process`.
- **Temporal triples. `(A :before B)` means B is earlier than A; `(A :after B)` means B is later than A. The reference comes first.**
  - **Every event and every date-entity needs a temporal triple**, including events in relative clauses and purposes.
  - A past event → `(document-creation-time :before X)`.
  - A date → `(document-creation-time :before date)` plus `(date :overlap X)` (or `:contained`). Do not attach the event to document-creation-time directly when a date is written.
  - Present descriptions and general facts → `(document-creation-time :overlap X)`. 目前 … 已经 停刊 → `(document-creation-time :depends-on X)`.
  - **Narratives, encyclopedia entries and season or plot summaries: anchor each sentence's main event to `document-creation-time` with `:before`, and link the other events of the sentence to it.** Do not chain sentence to sentence; the gold had no cross-sentence temporal triples in the season summary.
  - Inside a sentence: "X 后 Y" → `(X :after Y)`. Simultaneous → chain `(e1 :overlap e2)`, `(e2 :overlap e3)`. A purpose or complement event → `(main :overlap sub)`. Reported content → `(报导-01 :before content-event)`.

The practice material is given to you in 11 parts; this is part 9. The current notes already hold what you wrote from the earlier parts.

## Practice document 16 (zh-t0004)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播放 。
2	在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有 很重 的 戏份 。
3	这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， 众人 成功 阻止 戴 立克 的 阴谋 。
4	这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。
5	上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。
6	然而 ， 中央公园 出现 大量 失踪人口 。
7	在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。
8	为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。
9	他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。
10	格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ， 故 极力 提倡 将 人类 与 戴 立克 二 合为 一 。
11	为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。
12	博士 不 同意 ， 利用 协助 众人 逃走 。
13	回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。
14	不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。
15	格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮 的 惯性 。
16	博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。
17	此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的 接收器 ， 以待 耀斑 最 活跃 之 时 ， 即 十多分钟 后 ， 这些 人类 能会 变成 戴 立克 人 。
18	这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。
19	原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了 手脚 ， 使得 人类 会 直接 变成 戴 立克 。
20	同时 ， 他们 还 制伏 格拉斯 。
21	另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。
22	博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。
23	此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。
24	不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。
25	博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。
26	戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。
27	戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。
28	原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。
29	戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。
30	在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。
31	这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。
32	而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。
33	这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对手 正是 戴 立克 。
34	另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次 相遇 之 事 。
35	《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。
36	同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与 过 凡 有关 的 剧集 能够 吸引 观众 的 目光 。
37	为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 萧条 为 时代背景 。
38	这集 的 初稿 与 最终 的 剧本 有 不少 出入 。
39	比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风格 与 剧情 不 相符 ， 故雷娜 最终 将 背景 改为 胡佛 村 。
40	此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。
41	这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。
42	尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。
43	其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。
44	虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。
45	比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是 错 的 。
46	此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。
47	这集 的 拍摄 过程 遇到 一些 障碍 。
48	首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自由 神像 之下 。
49	然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。
50	为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。
51	还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。
52	《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排行榜 名列 第 7 。
53	在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。
54	《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化学 反应 、 猪 奴隶 的 化妆 以及 戴 立克 的 人性 化 ， 但 同时 直言 这集 有 「 太 多 不合理 的 地方 」 ， 令 这集 打 大 折扣 。
55	娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， 他 对 戴 立克 为何 把 人们 变成 猪 奴隶 表示 不解 ， 并 认为 1930 年代 的 纽约 种族歧视 严重 ， 故 身为 黑人 的 罗所门 不太可能 成为 胡佛 村 的 领袖 。
56	《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。
57	在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员 是 一件 有趣 的 事 ， 又 赞许 。
58	尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 深度 不足 。
59	总括 而言 ， 他 不 太 满意 这集 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1e / show
            :name (s1n / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :ARG2 (s1j / 集
            :ord (s1o / ordinal-entity :value 5)
            :part-of (s1s / 系列
                :ord (s1o2 / ordinal-entity :value 3)
                :part-of (s1d / show
                    :name (s1n2 / name :op1 "异世" :op2 "奇人")
                    :mod (s1k / 科幻)
                    :place (s1c / country
                        :name (s1n3 / name :op1 "英国")))))
        :aspect state)
    :op2 (s1b / 播放-01
        :ARG0 (s1y / company
            :name (s1n4 / name :op1 "BBC" :op2 "One"))
        :ARG1 s1e
        :temporal (s1t / date-entity :year 2007 :month 4 :day 28)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2e / exist-91
    :ARG1 (s2p / 人
        :ARG0-of (s2c / 出演-00
            :ARG1 (s2g / individual-person
                :name (s2n / name :op1 "格拉斯")
                :ARG1-of (s2i / identity-91
                    :ARG2 (s2r / 人
                        :mod (s2d / ethnic-group
                            :name (s2n2 / name :op1 "戴" :op2 "立克"))))))
        :ARG1-of (s2u / subtract-91
            :ARG2 (s2a / and
                :op1 (s2f / 饰演-01
                    :ARG0 (s2t / individual-person
                        :name (s2n3 / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
                    :ARG1 (s2b / 博士)
                    :mod (s2h / 固有)
                    :aspect state)
                :op2 (s2k / 扮演-01
                    :ARG0 (s2m / individual-person
                        :name (s2n4 / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
                    :ARG1 (s2j / individual-person
                        :name (s2n5 / name :op1 "马莎" :op2 "·" :op3 "琼斯"))
                    :aspect state))))
    :ARG2 (s2x / 戏份
        :mod (s2z / 很重))
    :mod (s2y / 也)
    :topic (s2w / 方面
        :op1 (s2v / 演员))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3j / 继承-01
        :ARG0 (s3t / 集
            :mod (s3m / 这))
        :ARG1 (s3b / show
            :name (s3n / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿"))
        :aspect state)
    :op2 (s3v / 讲述-01
        :ARG0 s3t
        :ARG1 (s3s / 试图-01
            :ARG0 (s3d / ethnic-group
                :name (s3n2 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s3g / 改造-01
                :ARG0 s3d
                :ARG1 (s3h / 人类
                    :quant (s3q / 所有))
                :ARG2 (s3y / 同类
                    :possessor s3d)
                :medium (s3e / building
                    :name (s3n3 / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect activity)
        :aspect state)
    :op3 (s3z / 阻止-01
        :ARG0 (s3r / 人
            :quant (s3w / 众))
        :ARG1 (s3p / 阴谋
            :possessor s3d)
        :mod (s3c / 成功)
        :manner (s3k / 合作-01
            :ARG0 (s3x / and
                :op1 (s3o / 博士)
                :op2 (s3u / individual-person
                    :name (s3n4 / name :op1 "琼斯")))
            :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 吸引-02
        :ARG0 (s4t / 集
            :mod (s4m / 这))
        :ARG1 (s4r / 人
            :quant 6970000)
        :ARG2 (s4w / 收看-01
            :ARG0 s4r
            :aspect performance)
        :temporal (s4z / 最终)
        :mod (s4g / 共)
        :aspect performance)
    :op2 (s4y / 为主-01
        :ARG0 (s4p / 评价-01
            :aspect state)
        :ARG1 (s4b / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 提到-01
    :ARG0 (s5t / 集
        :mod (s5m / 上))
    :ARG1 (s5c / 来到-01
        :ARG0 (s5g / and
            :op1 (s5b / 博士)
            :op2 (s5j / individual-person
                :name (s5n / name :op1 "琼斯")))
        :ARG1 (s5y / city
            :name (s5n2 / name :op1 "纽约")
            :temporal (s5d / date-entity :year 1930))
        :purpose (s5w / 见证-01
            :ARG0 s5g
            :ARG1 (s5l / 落成-01
                :ARG0 (s5e / building
                    :name (s5n3 / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG1 (s6c / 出现-01
        :ARG0 (s6p / park
            :name (s6n / name :op1 "中央公园"))
        :ARG1 (s6r / 人口
            :quant (s6q / 大量)
            :ARG0-of (s6s / 失踪-01
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7f / 发现-01
        :ARG0 (s7b / 博士)
        :ARG1 (s7y / 余下-01
            :ARG0 (s7d / ethnic-group
                :name (s7n / name :op1 "戴" :op2 "立克"))
            :ARG1 (s7r / 人
                :quant 4
                :refer-person 3rd)
            :mod (s7z / 仅)
            :temporal (s7h / 后
                :op1 (s7s / show
                    :name (s7n2 / name :op1 "背水一战")))
            :aspect state)
        :temporal (s7t / 后
            :op1 (s7c / 查明-01
                :aspect performance))
        :aspect performance)
    :op2 (s7e / 逃亡-01
        :ARG0 s7d
        :ARG1 (s7u / 时代
            :mod (s7m / 这))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8l / 掳走-01
        :ARG0 (s8t / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s8h / 人类)
        :purpose (s8w / 壮大-01
            :ARG0 s8t
            :ARG1 (s8s / 势力
                :possessor s8t)
            :aspect process)
        :aspect performance)
    :op2 (s8c / 合成-01
        :ARG0 s8t
        :ARG1 (s8r / 人
            :ARG1-of (s8y / have-91
                :ARG2 (s8z / 智慧)
                :aspect state))
        :ARG2 (s8d / 人
            :mod (s8e / ethnic-group
                :name (s8n / name :op1 "戴" :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9g / 改造-01
        :ARG0 (s9t / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s9h / 人类
            :ord (s9o / ordinal-entity :value 1)
            :unit (s9u / 名)
            :ARG1-of (s9i / identity-91
                :ARG2 (s9p / individual-person
                    :name (s9n / name :op1 "格拉斯")
                    :ARG1-of (s9j / identity-91
                        :ARG2 (s9r / 富商)
                        :aspect state))
                :aspect state))
        :ARG2 (s9d / 人
            :mod (s9e / ethnic-group
                :name (s9n2 / name :op1 "戴" :op2 "立克")))
        :mod (s9y / 已)
        :mod (s9c / 成功)
        :aspect performance)
    :op2 (s9q / 推举-01
        :ARG0 s9t
        :ARG1 s9p
        :ARG2 (s9l / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10c / 称-02
        :ARG0 (s10p / individual-person
            :name (s10n / name :op1 "格拉斯"))
        :ARG1 (s10f / 感觉-01
            :ARG0 (s10h / person
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s10t / 体验
                :ARG1-of (s10i / identity-91
                    :ARG2 (s10g / 感情)
                    :aspect state)
                :mod (s10q / 前所未有)
                :possessor (s10d / ethnic-group
                    :name (s10n2 / name :op1 "戴" :op2 "立克")))
            :temporal (s10w / 后
                :op1 (s10x / 当上-01
                    :ARG0 s10h
                    :ARG1 (s10r / 人
                        :mod s10d)
                    :aspect performance))
            :quote s10c
            :aspect state)
        :aspect performance)
    :op2 (s10m / 认为-01
        :ARG0 s10h
        :ARG1 (s10y / 拥有-01
            :ARG0 s10d
            :ARG1 s10g
            :purpose (s10j / 进步-01
                :ARG0 s10d
                :mod (s10z / 真正)
                :aspect process)
            :quote s10m
            :aspect state)
        :aspect state)
    :op3 (s10k / 提倡-01
        :ARG0 s10h
        :ARG1 (s10l / 合-01
            :ARG1 (s10u / and
                :op1 (s10v / 人类)
                :op2 s10d)
            :ARG2 (s10e / 一)
            :aspect performance)
        :manner (s10o / 极力)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / 打算-01
    :ARG0 (s11h / person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s11b / 合成-01
        :ARG0 s11h
        :ARG1 (s11r / 人
            :ARG2-of (s11i / include-91
                :ARG1 (s11x / and
                    :op1 (s11j / individual-person
                        :name (s11n / name :op1 "琼斯"))
                    :op2 (s11e / 等))))
        :ARG2 (s11d / 人
            :mod (s11g / ethnic-group
                :name (s11n2 / name :op1 "戴" :op2 "立克")))
        :aspect performance)
    :reason (s11t / thing
        :refer-person 3rd
        :refer-number singular)
    :aspect activity)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 同意-01
        :ARG0 (s12p / 博士)
        :polarity -
        :aspect state)
    :op2 (s12c / 利用-01
        :ARG0 s12p
        :ARG1 (s12d / 协助-02
            :ARG0 s12p
            :ARG1 (s12r / 人
                :quant (s12q / 众))
            :ARG2 (s12e / 逃走-01
                :ARG0 s12r
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13b / but-91
    :ARG1 (s13g / 告诉-01
        :ARG0 (s13a / and
            :op1 (s13p / 博士)
            :op2 (s13j / individual-person
                :name (s13n / name :op1 "琼斯")))
        :ARG2 (s13s / individual-person
            :name (s13n2 / name :op1 "所罗门"))
        :ARG1 (s13f / 发动-01
            :ARG0 (s13d / ethnic-group
                :name (s13n3 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s13x / 袭击
                :quant 1
                :unit (s13u / 场))
            :quote s13g
            :aspect performance)
        :temporal (s13h / 回到-01
            :ARG0 s13a
            :ARG1 (s13v / human-settlement
                :name (s13n4 / name :op1 "胡佛" :op2 "村"))
            :aspect performance)
        :aspect performance)
    :ARG2 (s13r / 认为-01
        :ARG0 s13s
        :ARG1 (s13c / 化解-01
            :ARG1 (s13k / 危机
                :mod (s13m / 这)
                :quant 1
                :unit (s13o / 场))
            :medium (s13t / 谈判-01
                :aspect process)
            :quote s13r
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14k / 杀害-01
        :ARG0 (s14d / ethnic-group
            :name (s14n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14h / person
            :refer-person 3rd
            :refer-number singular)
        :mod (s14y / 也)
        :aspect performance)
    :op2 (s14b / 带到-01
        :ARG0 (s14e / ethnic-group
            :name (s14n2 / name :op1 "戴" :op2 "立克")
            :quant (s14q / 一众))
        :ARG1 (s14p / 博士)
        :ARG2 (s14l / 实验室
            :quant 1
            :unit (s14u / 个)
            :part-of (s14g / building
                :name (s14n3 / name :op1 "帝国大厦")))
        :cause (s14z / 指令
            :possessor (s14r / individual-person
                :name (s14n4 / name :op1 "格拉斯")))
        :mod (s14t / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15c / 继续-01
        :ARG1 (s15y / 游说-01
            :ARG0 (s15g / individual-person
                :name (s15n / name :op1 "格拉斯"))
            :ARG1 (s15b / 博士)
            :ARG2 (s15p / 计划
                :topic (s15h / 合成-01
                    :aspect performance)
                :possessor s15g)
            :aspect activity)
        :aspect activity)
    :op2 (s15z / 指-01
        :ARG0 s15g
        :ARG1 (s15e / and
            :op1 (s15d / 来到-01
                :ARG0 (s15t / person
                    :refer-person 3rd
                    :refer-number plural)
                :ARG1 (s15s / 星球
                    :mod (s15m / 新)
                    :quant 1
                    :unit (s15u / 个))
                :companion (s15k / 人
                    :mod (s15l / ethnic-group
                        :name (s15n2 / name :op1 "戴" :op2 "立克")))
                :purpose (s15f / 过-01
                    :ARG0 s15t
                    :ARG1 (s15x / 新生)
                    :mod (s15w / 重)
                    :aspect activity)
                :quote s15z
                :aspect performance)
            :op2 (s15o / 改掉-01
                :ARG0 s15t
                :ARG1 (s15i / 惯性
                    :possessor (s15v / and
                        :op1 (s15q / 入侵)
                        :op2 (s15r / 杀戮)))
                :quote s15z
                :aspect performance))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 同意-01
        :ARG0 (s16p / 博士)
        :aspect state)
    :op2 (s16c / 协助-02
        :ARG0 s16p
        :ARG1 (s16g / individual-person
            :name (s16n / name :op1 "格拉斯"))
        :ARG2 (s16d / 注入-01
            :ARG0 s16g
            :ARG2 (s16r / 人
                :mod (s16e / 地球)
                :ARG1-of (s16f / 死-01
                    :aspect state)
                :mod (s16y / 已))
            :ARG1 (s16h / DNA
                :possessor (s16k / ethnic-group
                    :name (s16n2 / name :op1 "戴" :op2 "立克")))
            :aspect performance)
        :aspect performance)
    :op3 (s16l / 令-01
        :ARG1 s16r
        :ARG2 (s16m / 成为-01
            :ARG0 s16r
            :ARG1 (s16o / 人
                :mod s16k)
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17i / implicit-predicate)
    :op2 (s17j / 解释-01
        :ARG0 (s17g / individual-person
            :name (s17n / name :op1 "格拉斯"))
        :ARG1 (s17r / have-reason-91
            :ARG1 (s17b / and
                :op1 (s17c / 建立-01
                    :ARG0 (s17t / person
                        :refer-person 3rd
                        :refer-number plural)
                    :ARG1 (s17e / building
                        :name (s17n2 / name :op1 "帝国大厦"))
                    :place (s17y / city
                        :name (s17n3 / name :op1 "纽约市"))
                    :manner (s17s / 身份
                        :possessor (s17o / 业主))
                    :aspect performance)
                :op2 (s17d / 安装-01
                    :ARG0 s17t
                    :ARG1 (s17h / 接收器
                        :quant 1
                        :unit (s17u / 个)
                        :ARG0-of (s17q / 特别-01
                            :aspect state))
                    :ARG2 (s17w / 天台)
                    :aspect performance
                    :purpose (s17x / 变成-01
                        :ARG1 (s17k / 人类
                            :mod (s17m / 这))
                        :ARG2 (s17l / 人
                            :mod (s17z / ethnic-group
                                :name (s17n4 / name :op1 "戴" :op2 "立克")))
                        :temporal (s17v / 时
                            :op1 (s17f / 活跃-01
                                :ARG0 (s17p / 耀斑)
                                :ARG1-of (s17e2 / have-degree-91
                                    :ARG2 (s17f2 / 活跃-01)
                                    :ARG3 (s17ee / 最))
                                :aspect state))
                        :temporal (s17aa / 后
                            :op1 (s17ab / 分钟
                                :quant (s17ac / 十多)))
                        :aspect performance)))
            :ARG2 (s17ad / 需要-01
                :ARG0 (s17ae / 基因工程
                    :mod (s17af / 这))
                :ARG1 (s17ag / 能源
                    :quant (s17ah / 大量))
                :aspect state)
            :quote s17j)
        :mod (s17ai / 又)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 完成-01
        :ARG1 (s18g / 基因工程)
        :mod (s18y / 已)
        :temporal (s18t / 这时)
        :aspect performance)
    :op2 (s18c / 等待-01
        :ARG0 (s18r / 人
            :quant (s18q / 众))
        :ARG1 (s18d / 来临-01
            :ARG0 (s18e / 耀斑)
            :aspect performance)
        :aspect process)
    :op3 (s18f / 发现-01
        :ARG0 (s18p / individual-person
            :name (s18n / name :op1 "格拉斯"))
        :ARG1 (s18h / 出现-01
            :ARG0 (s18j / 基因)
            :ARG1 (s18k / 异常)
            :aspect performance)
        :manner (s18m / 忽然)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / have-reason-91
    :ARG1 (s19i / implicit-predicate)
    :ARG2 (s19a / and
        :op1 (s19b / 怀疑-01
            :ARG0 (s19d / ethnic-group
                :name (s19n / name :op1 "戴" :op2 "立克")
                :ARG1-of (s19o / 其余))
            :ARG1 (s19g / individual-person
                :name (s19n2 / name :op1 "格拉斯"))
            :mod (s19y / 已)
            :aspect state)
        :op2 (s19c / 认为-01
            :ARG0 s19d
            :ARG1 (s19e / and
                :op1 (s19f / 软
                    :ARG0 (s19t / 态度
                        :possessor s19g)
                    :mod (s19m / 偏))
                :op2 (s19h / 格格不入-01
                    :ARG0 s19t
                    :ARG1 (s19w / 作风
                        :possessor s19d
                        :temporal (s19x / 过去))
                    :aspect state)
                :quote s19c)
            :aspect state)
        :op3 (s19k / 动-01
            :ARG0 s19d
            :ARG1 (s19l / 手脚)
            :place (s19z / 中
                :op1 (s19p / 工程))
            :cause-of (s19q / 变成-01
                :ARG1 (s19u / 人类)
                :ARG2 (s19v / ethnic-group
                    :name (s19n3 / name :op1 "戴" :op2 "立克"))
                :manner (s19s / 直接)
                :aspect performance)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20a / 制伏-01
    :ARG0 (s20t / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s20g / individual-person
        :name (s20n / name :op1 "格拉斯"))
    :mod (s20m / 还)
    :temporal (s20s / 同时)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21b / 明白-01
        :ARG0 (s21j / individual-person
            :name (s21n / name :op1 "琼斯"))
        :ARG1 (s21z / 指示
            :possessor (s21p / 博士)
            :recipient s21j
            :temporal (s21q / 此前)
            :place (s21v / human-settlement
                :name (s21n2 / name :op1 "胡佛" :op2 "村")))
        :temporal (s21y / 终于)
        :aspect performance)
    :op2 (s21c / 来到-01
        :ARG0 (s21d / and
            :op1 s21j
            :op2 (s21t / individual-person
                :name (s21n3 / name :op1 "塔罗" :op2 "拉")))
        :ARG1 (s21e / 天台
            :part-of (s21g / building
                :name (s21n4 / name :op1 "帝国大厦")))
        :manner (s21w / 走)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22b / 赶到-01
        :ARG0 (s22p / 博士)
        :ARG1 (s22t / 天台)
        :mod (s22m / 也)
        :temporal (s22s / 这时)
        :aspect performance)
    :op2 (s22c / 试图-01
        :ARG0 s22p
        :ARG1 (s22d / 拆-01
            :ARG0 s22p
            :ARG1 (s22r / 接收器
                :mod (s22n / 那))
            :aspect performance)
        :aspect activity)
    :op3 (s22e / 昏倒-01
        :ARG0 s22p
        :reason (s22f / 击-01
            :ARG0 (s22g / 闪电)
            :ARG1 s22p
            :aspect performance)
        :substitute (s22h / 成功-01
            :ARG0 s22p
            :polarity -
            :aspect performance)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 派出-01
        :ARG0 (s23d / ethnic-group
            :name (s23n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s23s / 奴隶
            :mod (s23z / 猪))
        :ARG2 (s23c / 试图-01
            :ARG0 s23s
            :ARG1 (s23e / 杀掉-01
                :ARG0 s23s
                :ARG1 (s23p / 博士)
                :aspect performance)
            :aspect activity)
        :temporal (s23t / 此时)
        :aspect performance)
    :op2 (s23f / 幸免于难-01
        :ARG0 s23p
        :cause (s23g / 救-01
            :ARG0 (s23j / individual-person
                :name (s23n2 / name :op1 "琼斯"))
            :ARG1 s23p
            :manner (s23h / 出手)
            :aspect performance)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24b / 醒来-01
        :ARG0 (s24p / 博士)
        :temporal (s24t / 后
            :op1 (s24n / 不久))
        :aspect performance)
    :op2 (s24c / 意识-01
        :ARG0 s24p
        :ARG1 (s24d / 改造-01
            :ARG1 (s24r / 人
                :refer-number plural)
            :ARG2 (s24e / ethnic-group
                :name (s24n2 / name :op1 "戴" :op2 "立克"))
            :mod (s24y / 已)
            :aspect performance)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / consecutive
    :op1 (s25b / 深信-01
        :ARG0 (s25p / 博士)
        :ARG1 (s25c / 改造-01
            :ARG0 (s25d / ethnic-group
                :name (s25n / name :op1 "戴" :op2 "立克"))
            :ARG1 (s25h / 人类
                :quant (s25q / 更多))
            :aspect performance)
        :aspect state)
    :op2 (s25e / 诱使-01
        :ARG0 s25p
        :ARG1 s25d
        :ARG2 (s25f / 来到-01
            :ARG0 s25d
            :ARG1 (s25g / 剧院
                :place-of (s25w / 工作-01
                    :ARG0 (s25t / individual-person
                        :name (s25n2 / name :op1 "塔罗" :op2 "拉"))
                    :aspect habitual))
            :aspect performance)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 试图-01
        :ARG0 (s26d / ethnic-group
            :name (s26n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s26c / 杀死-01
            :ARG0 s26d
            :ARG1 (s26p / 博士)
            :aspect performance)
        :temporal (s26t / 后
            :op1 (s26e / 发现-01
                :ARG0 s26d
                :ARG1 (s26z / 踪影
                    :possessor s26p)
                :aspect performance))
        :aspect activity)
    :op2 (s26f / 救-01
        :ARG0 (s26g / individual-person
            :name (s26n2 / name :op1 "格拉斯"))
        :ARG1 s26p
        :manner (s26h / 舍身)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27b / but-91
    :ARG1 (s27a / 令-01
        :ARG0 (s27d / ethnic-group
            :name (s27n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s27e / ethnic-group
            :name (s27n2 / name :op1 "戴" :op2 "立克")
            :ARG1-of (s27g / 改造-01
                :temporal (s27t / 刚)
                :aspect performance))
        :ARG2 (s27c / 攻击-01
            :ARG0 s27e
            :ARG1 (s27p / 博士)
            :aspect performance)
        :aspect performance)
    :ARG2 (s27f / 开火-01
        :ARG0 s27e
        :ARG1 s27d
        :substitute (s27h / 服从-01
            :ARG0 s27e
            :ARG1 (s27z / 指令)
            :polarity -
            :aspect performance)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28r / have-reason-91
    :ARG1 (s28i / implicit-predicate)
    :ARG2 (s28a / 加入-02
        :ARG0 (s28p / 博士)
        :ARG1 (s28g / 基因
            :possessor (s28l / 领主
                :mod (s28t / 时间)))
        :temporal (s28w / 时
            :op1 (s28b / 协助-02
                :ARG0 s28p
                :ARG1 (s28j / individual-person
                    :name (s28n / name :op1 "格拉斯"))
                :ARG2 (s28c / 进入-01
                    :ARG0 s28j
                    :ARG1 (s28e / 基因工程)
                    :aspect performance)
                :aspect performance))
        :mod (s28m / 还)
        :manner (s28y / 悄悄地)
        :cause-of (s28d / have-91
            :ARG1 (s28h / ethnic-group
                :name (s28n2 / name :op1 "戴" :op2 "立克")
                :ARG1-of (s28f / 改造-01
                    :aspect performance))
            :ARG2 (s28k / 意识
                :topic (s28q / 反抗-01
                    :aspect activity))
            :aspect state)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / 敌-01
        :ARG0 (s29d / ethnic-group
            :name (s29n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s29c / 袭击-01
            :ARG0 (s29f / 火力
                :mod (s29g / 强劲))
            :aspect performance)
        :polarity -
        :aspect state)
    :op2 (s29e / 全军覆没-00
        :ARG0 s29d
        :mod (s29h / 几乎)
        :aspect performance)
    :op3 (s29i / 决定-01
        :ARG0 (s29j / ethnic-group
            :name (s29n2 / name :op1 "戴" :op2 "立克")
            :quant 1
            :unit (s29u / 台)
            :ARG0-of (s29k / 硕果仅存-00))
        :ARG1 (s29l / 逃到-01
            :ARG0 s29j
            :ARG1 (s29m / 时空
                :mod (s29o / 别)
                :quant 1
                :unit (s29p / 个))
            :aspect performance)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30a / consecutive
    :op1 (s30b / 道别-01
        :ARG0 (s30t / and
            :op1 (s30p / 博士)
            :op2 (s30j / individual-person
                :name (s30n / name :op1 "钟斯")))
        :ARG1 (s30r / 人
            :ARG2-of (s30i / include-91
                :ARG1 (s30x / and
                    :op1 (s30y / individual-person
                        :name (s30n2 / name :op1 "培" :op2 "罗拉"))
                    :op2 (s30e / 等))))
        :aspect performance)
    :op2 (s30c / 回到-01
        :ARG0 s30t
        :ARG1 (s30d / 底部
            :part-of (s30g / work-of-art
                :name (s30n3 / name :op1 "自由" :op2 "神像")))
        :aspect performance)
    :op3 (s30f / 乘坐-01
        :ARG0 s30t
        :ARG1 (s30h / ship
            :name (s30n4 / name :op1 "TARDIS"))
        :aspect performance)
    :op4 (s30k / 离开-01
        :ARG0 s30t
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i / identity-91
        :ARG1 (s31t / 集
            :mod (s31m / 这))
        :ARG2 (s31g / 改造-01
            :ARG0 (s31d / ethnic-group
                :name (s31n / name :op1 "戴" :op2 "立克"))
            :ARG1 (s31h / 人类)
            :ARG2 (s31y / 同类
                :possessor s31d)
            :ord (s31o / ordinal-entity :value 1)
            :aspect performance)
        :polarity -
        :aspect state)
    :op2 (s31b / have-91
        :ARG1 s31d
        :ARG2 (s31p / 计划
            :mod (s31q / 此))
        :topic (s31s / show
            :name (s31n2 / name :op1 "背水一战"))
        :mod (s31j / 就)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / 目睹-01
    :ARG0 (s32i / implicit-argument)
    :ARG1 (s32b / 成为-01
        :ARG0 (s32p / individual-person
            :name (s32n / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德")
            :ARG1-of (s32c / identity-91
                :ARG2 (s32w / 女子
                    :mod (s32m / 神秘))
                :aspect state))
        :ARG1 (s32d / ethnic-group
            :name (s32n2 / name :op1 "戴" :op2 "立克"))
        :aspect performance)
    :manner (s32y / 亲眼)
    :mod (s32j / 就)
    :topic (s32e / 集
        :part-of (s32s / 系列
            :ord (s32o / ordinal-entity :value 8)))
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33i / identity-91
        :ARG1 (s33t / 集
            :mod (s33m / 这))
        :ARG2 (s33j / 剧集
            :ord (s33o / ordinal-entity :value 1)
            :unit (s33u / 部)
            :topic (s33s / show
                :name (s33n / name :op1 "异世" :op2 "奇人"))
            :ARG0-of (s33z / 作为-01
                :ARG1 (s33b / building
                    :name (s33n2 / name :op1 "帝国大厦"))
                :ARG2 (s33g / 背景)
                :aspect state))
        :polarity -
        :aspect state)
    :op2 (s33c / 来到-01
        :ARG0 (s33p / implicit-argument)
        :ARG1 (s33r / 这儿)
        :temporal (s33d / date-entity :year 1966)
        :topic (s33e / show
            :name (s33n3 / name :op1 "追捕"))
        :mod (s33f / 就)
        :aspect performance)
    :op3 (s33k / identity-91
        :ARG1 (s33l / 对手
            :possessor (s33h / person
                :refer-person 3rd
                :refer-number singular))
        :ARG2 (s33q / ethnic-group
            :name (s33n4 / name :op1 "戴" :op2 "立克"))
        :mod (s33w / 正是)
        :aspect state))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34i / implicit-predicate)
    :op2 (s34b / and
        :op1 (s34c / 问-01
            :ARG0 (s34t / individual-person
                :name (s34n / name :op1 "塔罗" :op2 "拉"))
            :ARG2 (s34j / individual-person
                :name (s34n2 / name :op1 "琼斯"))
            :ARG1 (s34d / 认识-01
                :ARG0 s34j
                :ARG1 (s34p / 博士)
                :manner (s34u / umr-unknown)
                :aspect state)
            :temporal (s34w / 时
                :op1 (s34e / 闲聊-01
                    :ARG0 (s34f / and
                        :op1 s34t
                        :op2 s34j)
                    :aspect activity))
            :aspect performance)
        :op2 (s34g / 指-01
            :ARG0 s34j
            :ARG1 (s34h / 相识-01
                :ARG0 (s34r / person
                    :refer-person 3rd
                    :refer-number plural)
                :place (s34y / 医院)
                :quote s34g
                :aspect performance)
            :aspect performance)
        :op3 (s34k / 指-01
            :ARG1 (s34l / 事
                :ARG1-of (s34m / identity-91
                    :ARG2 (s34o / 相遇-01
                        :ARG0 (s34q / 人
                            :quant 2)
                        :ord (s34x / ordinal-entity :value 1)
                        :aspect performance)
                    :aspect state)
                :topic (s34z / show
                    :name (s34n3 / name :op1 "史密斯" :op2 "与" :op3 "琼斯")))
            :aspect state)))

# ::snt 35
# sentence level graph:
(s35b / but-91
    :ARG1 (s35a / 编写-01
        :ARG0 (s35p / individual-person
            :name (s35n / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35j / 剧本
            :possessor (s35s / show
                :name (s35n2 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")))
        :mod (s35y / 原本)
        :aspect performance)
    :ARG2 (s35c / and
        :op1 (s35d / 出任-01
            :ARG0 s35p
            :ARG1 (s35e / 编剧
                :possessor (s35f / show
                    :name (s35n3 / name :op1 "眨眼")))
            :temporal (s35t / 后来)
            :aspect performance)
        :op2 (s35g / 交-01
            :ARG1 (s35h / 剧本
                :possessor (s35k / 集
                    :mod (s35m / 这)))
            :ARG2 (s35q / 人
                :ARG0-of (s35r / 负责-01
                    :aspect state))
            :mod (s35w / 才)
            :aspect performance)))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36b / 安排-01
        :ARG1 (s36c / 设-01
            :ARG1 (s36d / 背景
                :possessor (s36e / 集
                    :mod (s36m / 这)))
            :ARG2 (s36f / date-entity :year 1930)
            :aspect state)
        :manner (s36g / 特意)
        :temporal (s36t / 同时)
        :aspect performance)
    :op2 (s36r / have-reason-91
        :ARG1 (s36h / 认为-01
            :ARG0 (s36p / person
                :refer-person 3rd
                :refer-number singular)
            :ARG1 (s36i / 吸引-01
                :ARG0 (s36j / 制作-01
                    :ARG1 (s36k / 剧集
                        :mod (s36l / 有关)
                        :topic (s36x / 过凡))
                    :aspect performance)
                :ARG1 (s36n / 目光
                    :possessor (s36o / 观众))
                :quote s36h
                :aspect performance)
            :aspect state)
        :ARG2 (s36q / 认为-01
            :ARG0 (s36z / individual-person
                :name (s36n2 / name :op1 "戴维斯"))
            :ARG1 (s36s / 侧重-01
                :ARG0 (s36u / 系列
                    :quant 2
                    :unit (s36v / 个)
                    :mod (s36w / 过去))
                :ARG1 (s36y / and
                    :op1 (s36aa / 当代)
                    :op2 (s36ab / 未来))
                :degree (s36ac / 过于)
                :quote s36q
                :aspect state)
            :aspect state)))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37b / 观看-01
        :ARG0 (s37p / individual-person
            :name (s37n / name :op1 "雷娜"))
        :ARG1 (s37m / 电影
            :mod (s37g / 怪兽)
            :mod (s37j / 旧时)
            :quant (s37q / 一些))
        :manner (s37t / 特意)
        :reason (s37h / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance)
    :op2 (s37c / 包括-01
        :ARG0 s37m
        :ARG1 (s37d / work-of-art
            :name (s37n2 / name :op1 "科学" :op2 "怪人")
            :ARG1-of (s37e / 上映-01
                :temporal (s37f / date-entity :year 1931)
                :aspect performance))
        :aspect state)
    :op3 (s37k / 令-01
        :ARG0 (s37l / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 s37p
        :ARG2 (s37o / 作为-01
            :ARG0 s37p
            :ARG1 (s37r / 大萧条)
            :ARG2 (s37s / 时代背景
                :part-of (s37u / 集
                    :mod (s37v / 这)))
            :temporal (s37w / 最终)
            :aspect performance)
        :mod (s37x / 也)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38e / exist-91
    :ARG1 (s38a / and
        :op1 (s38b / 稿
            :ord (s38o / ordinal-entity :value 1)
            :part-of (s38t / 集
                :mod (s38m / 这)))
        :op2 (s38c / 剧本
            :mod (s38d / 最终)))
    :ARG2 (s38f / 出入
        :quant (s38q / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39i / implicit-argument
    :example (s39b / but-91
        :ARG1 (s39a / 打算-01
            :ARG0 (s39p / individual-person
                :name (s39n / name :op1 "雷娜"))
            :ARG1 (s39c / 设-01
                :ARG0 s39p
                :ARG1 (s39d / 背景)
                :ARG2 (s39e / 内
                    :op1 (s39f / 酒吧))
                :aspect performance)
            :temporal (s39t / 起初)
            :aspect activity)
        :ARG2 (s39r / have-reason-91
            :ARG1 (s39g / 改-01
                :ARG0 s39p
                :ARG1 s39d
                :ARG2 (s39h / human-settlement
                    :name (s39n2 / name :op1 "胡佛" :op2 "村"))
                :temporal (s39u / 最终)
                :aspect performance)
            :ARG2 (s39j / 认为-01
                :ARG0 (s39k / individual-person
                    :name (s39n3 / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯")
                    :ARG1-of (s39l / identity-91
                        :ARG2 (s39m / and
                            :op1 (s39x / 人
                                :mod (s39y / 执行制作))
                            :op2 (s39z / 编剧
                                :mod (s39w / 总)))
                        :aspect state))
                :ARG1 (s39o / 相符-01
                    :ARG0 (s39q / 风格
                        :possessor (s39s / 爵士乐
                            :ARG1-of (s39v / 播出-01
                                :place s39f
                                :aspect habitual)))
                    :ARG1 (s39aa / 剧情)
                    :polarity -
                    :quote s39j
                    :aspect state)
                :aspect state))))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40i / implicit-predicate)
    :op2 (s40b / 删除-01
        :ARG1 (s40c / 情节
            :topic (s40d / 发现-01
                :ARG0 (s40p / individual-person
                    :name (s40n / name :op1 "塔罗" :op2 "拉"))
                :ARG1 (s40e / 笼子
                    :quant 1
                    :unit (s40u / 个)
                    :ARG1-of (s40f / 装满-01
                        :ARG2 (s40g / 品
                            :ARG1-of (s40h / 失败-01
                                :aspect state)
                            :topic (s40j / 实验-01
                                :ARG1 (s40k / 改造-01
                                    :ARG1 (s40l / 人
                                        :mod (s40m / ethnic-group
                                            :name (s40n2 / name :op1 "戴" :op2 "立克")))
                                    :aspect performance)
                                :aspect performance))
                        :aspect state))
                :place (s40q / building
                    :name (s40n3 / name :op1 "帝国大厦"))
                :aspect performance))
        :mod (s40y / 也)
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41b / 取景-01
        :ARG0 (s41c / 镜头
            :quant (s41q / 大部份)
            :part-of (s41t / 集
                :mod (s41m / 这)))
        :ARG1 (s41d / city
            :name (s41n / name :op1 "纽约"))
        :mod (s41y / 都)
        :aspect performance)
    :op2 (s41e / 包括-01
        :ARG0 s41d
        :ARG1 (s41f / and
            :op1 (s41g / park
                :name (s41n2 / name :op1 "中央公园"))
            :op2 (s41h / building
                :name (s41n3 / name :op1 "帝国大厦"))
            :op3 (s41j / work-of-art
                :name (s41n4 / name :op1 "自由" :op2 "神像")))
        :aspect state))

# ::snt 42
# sentence level graph:
(s42b / but-91
    :ARG1 (s42a / 众多-01
        :ARG0 (s42c / 地点
            :place-of (s42d / 拍摄-01
                :aspect performance))
        :aspect state)
    :ARG2 (s42e / 完成-01
        :ARG0 (s42p / individual-person
            :name (s42n / name :op1 "占士" :op2 "·" :op3 "史唐")
            :ARG1-of (s42f / identity-91
                :ARG2 (s42g / 导演)
                :aspect state))
        :ARG1 (s42h / 拍摄-01
            :mod (s42i / 外景)
            :quant (s42q / 所有)
            :aspect performance)
        :duration (s42t / temporal-quantity
            :quant 3
            :unit (s42u / 天))
        :mod (s42y / 只)
        :mod (s42z / 就)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43b / 取景-01
        :ARG0 (s43k / 其余
            :part (s43j / 镜头))
        :ARG1 (s43c / country
            :name (s43n / name :op1 "英国"))
        :mod (s43t / 则)
        :aspect performance)
    :op2 (s43d / 充当-01
        :ARG0 (s43e / park
            :name (s43n2 / name :op1 "布特" :op2 "公园")
            :place (s43f / city
                :name (s43n3 / name :op1 "卡迪夫")))
        :ARG2 (s43g / human-settlement
            :name (s43n4 / name :op1 "胡佛" :op2 "村"))
        :aspect state)
    :op3 (s43h / 拍摄-01
        :ARG1 (s43i / 剧院)
        :place (s43l / city
            :name (s43n5 / name :op1 "朗" :op2 "达喀尔嫩" :op3 "塔夫"))
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44b / but-91
    :ARG1 (s44a / 拍摄-01
        :ARG1 (s44t / 集
            :mod (s44m / 这))
        :place (s44c / country
            :name (s44n / name :op1 "美国"))
        :manner (s44d / 实景)
        :aspect performance)
    :ARG2 (s44e / 修改-01
        :ARG1 (s44f / 距离
            :part (s44g / 地标
                :quant (s44q / 一些)))
        :reason (s44h / 需要-01
            :ARG0 (s44i / 剧情)
            :aspect state)
        :aspect performance))

# ::snt 45
# sentence level graph:
(s45i / implicit-argument
    :example (s45r / have-reason-91
        :ARG1 (s45a / 错-01
            :ARG0 (s45s / 设定
                :mod (s45m / 这))
            :aspect state)
        :ARG2 (s45b / and
            :op1 (s45c / 看到-01
                :ARG1 (s45d / 正面
                    :part-of (s45e / building
                        :name (s45n / name :op1 "帝国大厦")))
                :place (s45f / 中
                    :op1 (s45g / 剧))
                :manner (s45h / 清楚)
                :aspect state)
            :op2 (s45j / identity-91
                :ARG1 (s45k / 距离
                    :part (s45l / and
                        :op1 (s45o / park
                            :name (s45n2 / name :op1 "中央公园"))
                        :op2 (s45p / 大厦
                            :mod (s45q / 这))))
                :ARG2 (s45t / distance-quantity
                    :quant (s45u / 左右
                        :op1 2)
                    :unit (s45v / 公里))
                :mod (s45w / 事实上)
                :aspect state))))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46i / implicit-predicate)
    :op2 (s46b / but-91
        :ARG1 (s46c / 有限-01
            :ARG0 (s46d / 距离
                :part (s46e / and
                    :op1 (s46f / work-of-art
                        :name (s46n / name :op1 "自由" :op2 "神像"))
                    :op2 (s46g / building
                        :name (s46n2 / name :op1 "帝国大厦")))
                :place (s46h / 剧))
            :degree (s46j / 相当)
            :aspect state)
        :ARG2 (s46k / identity-91
            :ARG1 (s46l / 距离
                :part (s46m / 两者))
            :ARG2 (s46o / distance-quantity
                :quant 8
                :unit (s46p / 公里))
            :mod (s46q / 事实上)
            :aspect state)))

# ::snt 47
# sentence level graph:
(s47a / 遇到-01
    :ARG0 (s47p / 过程
        :topic (s47c / 拍摄-01
            :aspect performance)
        :possessor (s47t / 集
            :mod (s47m / 这)))
    :ARG1 (s47b / 障碍
        :quant (s47q / 一些))
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48i / identity-91
        :ARG1 (s48j / implicit-argument)
        :ARG2 (s48p / 问题
            :topic (s48q / 经费))
        :mod (s48f / 首先)
        :aspect state)
    :op2 (s48b / but-91
        :ARG1 (s48c / 打算-01
            :ARG0 (s48d / individual-person
                :name (s48n / name :op1 "雷娜"))
            :ARG1 (s48e / 停泊-01
                :ARG0 (s48g / ship
                    :name (s48n2 / name :op1 "TARDIS"))
                :ARG1 (s48h / 屋顶
                    :part-of (s48k / 剧院
                        :place (s48l / 百老汇)))
                :aspect performance)
            :temporal (s48t / 原先)
            :aspect activity)
        :ARG2 (s48m / 改-01
            :ARG0 s48d
            :ARG1 (s48o / 地点)
            :ARG2 (s48r / 下
                :op1 (s48s / work-of-art
                    :name (s48n3 / name :op1 "自由" :op2 "神像")))
            :mod (s48u / 只)
            :reason (s48v / 有限-01
                :ARG0 (s48w / 资金)
                :aspect state)
            :aspect performance)))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i / implicit-predicate)
    :op2 (s49b / and
        :op1 (s49c / identity-91
            :ARG1 (s49j / implicit-argument)
            :ARG2 (s49p / 问题
                :topic (s49q / 道具))
            :aspect state)
        :op2 (s49d / 发现-01
            :ARG0 (s49e / 剧组)
            :ARG1 (s49f / 准备-01
                :ARG0 s49e
                :ARG1 (s49g / 手套
                    :possessor (s49h / individual-person
                        :name (s49n / name :op1 "格拉斯"))
                    :mod (s49k / 特制))
                :polarity -
                :aspect performance)
            :temporal (s49t / 直到
                :op1 (s49u / 前
                    :op1 (s49v / 拍摄-01
                        :aspect performance)))
            :mod (s49w / 才)
            :aspect performance)))

# ::snt 50
# sentence level graph:
(s50a / 要求-02
    :ARG0 (s50b / 剧组)
    :ARG1 (s50c / 演员)
    :ARG2 (s50d / 戴上-01
        :ARG0 s50c
        :ARG1 (s50e / 手套
            :material (s50f / 皮)
            :mod (s50g / 专用
                :topic (s50h / 烧焊)))
        :aspect performance)
    :mod (s50i / 只)
    :purpose (s50j / 解决-01
        :ARG0 s50b
        :ARG1 (s50k / 问题
            :mod (s50m / 这))
        :aspect performance)
    :aspect performance)

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51i / implicit-predicate)
    :op2 (s51b / and
        :op1 (s51c / identity-91
            :ARG1 (s51j / implicit-argument)
            :ARG2 (s51p / 难题
                :topic (s51q / 拍摄-01
                    :aspect performance))
            :mod (s51r / 还)
            :aspect state)
        :op2 (s51d / 延迟-01
            :ARG0 (s51e / 幕
                :quant 1
                :unit (s51f / 其中)
                :place (s51g / park
                    :name (s51n / name :op1 "中央公园")))
            :reason (s51h / 不足-01
                :ARG0 (s51k / 光线)
                :aspect state)
            :mod (s51l / 被迫)
            :aspect performance)))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52b / 首播-01
        :ARG0 (s52c / company
            :name (s52n / name :op1 "BBC" :op2 "One"))
        :ARG1 (s52s / show
            :name (s52n2 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :temporal (s52d / date-entity :year 2007 :month 4 :day 28)
        :aspect performance)
    :op2 (s52e / 吸引-02
        :ARG0 (s52t / 集
            :mod (s52m / 这))
        :ARG1 (s52r / 人
            :quant 6970000)
        :ARG2 (s52f / 收看-01
            :ARG0 s52r
            :aspect performance)
        :mod (s52g / 共)
        :aspect performance)
    :op3 (s52h / 名列-01
        :ARG0 s52t
        :ARG1 (s52i / 第
            :ord (s52o / ordinal-entity :value 7))
        :place (s52j / 榜
            :mod (s52k / 收视排行)
            :part-of (s52l / 星期
                :mod (s52u / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53b / identity-91
        :ARG1 (s53c / 得分-00
            :ARG0 (s53t / 集
                :mod (s53m / 这))
            :aspect state)
        :ARG2 (s53d / score-entity
            :value 85
            :unit (s53u / 分))
        :topic (s53e / 方面
            :op1 (s53f / 指数
                :topic (s53g / 欣赏-01
                    :aspect state)))
        :aspect state)
    :op2 (s53h / 满意-01
        :ARG0 (s53i / 人
            :ARG0-of (s53j / 影评-00
                :aspect habitual))
        :ARG1 s53t
        :manner (s53k / 大致)
        :aspect state))

# ::snt 54
# sentence level graph:
(s54b / but-91
    :ARG1 (s54a / and
        :op1 (s54c / 给-01
            :ARG0 (s54p / individual-person
                :name (s54n / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科")
                :ARG1-of (s54o / have-org-role-91
                    :ARG2 (s54q / magazine
                        :name (s54n2 / name :op1 "《" :op2 "IGN" :op3 "》"))))
            :ARG1 (s54t / 集
                :mod (s54m / 这))
            :ARG2 (s54r / score-on-scale-91
                :ARG1 6.7
                :ARG3 10
                :mod (s54s / 不过不失))
            :aspect performance)
        :op2 (s54d / 欣赏-01
            :ARG0 s54p
            :ARG1 (s54e / and
                :op1 (s54f / 反应
                    :mod (s54g / 化学)
                    :possessor (s54h / and
                        :op1 (s54i / individual-person
                            :name (s54n3 / name :op1 "田纳特"))
                        :op2 (s54j / individual-person
                            :name (s54n4 / name :op1 "阿吉曼"))))
                :op2 (s54k / 化妆
                    :possessor (s54l / 奴隶
                        :mod (s54u / 猪)))
                :op3 (s54v / 人性化
                    :possessor (s54w / ethnic-group
                        :name (s54n5 / name :op1 "戴" :op2 "立克"))))
            :aspect state))
    :ARG2 (s54x / and
        :op1 (s54y / 直言-01
            :ARG0 s54p
            :ARG1 (s54z / exist-91
                :ARG1 s54t
                :ARG2 (s54aa / 地方
                    :quant (s54ab / 太多)
                    :ARG1-of (s54ac / 合理-01
                        :polarity -
                        :aspect state))
                :quote s54y
                :aspect state)
            :temporal (s54ad / 同时)
            :aspect performance)
        :op2 (s54ae / 令-01
            :ARG1 s54t
            :ARG2 (s54af / 打-01
                :ARG1 (s54ag / 折扣
                    :mod (s54ah / 大))
                :aspect performance)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55b / but-91
    :ARG1 (s55a / and
        :op1 (s55c / 给-01
            :ARG0 (s55p / individual-person
                :name (s55n / name :op1 "阿拉斯" :op2 "代尔")
                :ARG1-of (s55o / have-org-role-91
                    :ARG2 (s55q / newspaper
                        :name (s55n2 / name :op1 "《" :op2 "影音" :op3 "俱乐部" :op4 "》"))))
            :ARG1 (s55t / 集
                :mod (s55m / 这))
            :ARG2 (s55r / score-entity
                :value "B")
            :aspect performance)
        :op2 (s55d / 赞扬-01
            :ARG0 s55p
            :ARG1 (s55e / and
                :op1 (s55f / 作用
                    :ARG1-of (s55g / 起到-01
                        :ARG0 (s55h / individual-person
                            :name (s55n3 / name :op1 "琼斯"))
                        :place (s55i / 剧)
                        :aspect performance))
                :op2 (s55j / 演出
                    :possessor (s55k / 配角
                        :refer-number plural)))
            :aspect performance))
    :ARG2 (s55x / and
        :op1 (s55y / 表示-01
            :ARG0 s55p
            :ARG1 (s55z / 不解-00
                :ARG0 s55p
                :ARG1 (s55aa / 变成-01
                    :ARG0 (s55ab / ethnic-group
                        :name (s55n4 / name :op1 "戴" :op2 "立克"))
                    :ARG1 (s55ac / 人
                        :refer-number plural)
                    :ARG2 (s55ad / 奴隶
                        :mod (s55ae / 猪))
                    :reason (s55af / umr-unknown)
                    :aspect performance)
                :quote s55y
                :aspect state)
            :temporal (s55ag / 同时)
            :aspect performance)
        :op2 (s55ah / 认为-01
            :ARG0 s55p
            :ARG1 (s55ai / have-reason-91
                :ARG1 (s55aj / 成为-01
                    :ARG0 (s55ak / individual-person
                        :name (s55n5 / name :op1 "罗所门")
                        :ARG1-of (s55al / identity-91
                            :ARG2 (s55am / 黑人)
                            :aspect state))
                    :ARG1 (s55an / 领袖
                        :part-of (s55ao / human-settlement
                            :name (s55n6 / name :op1 "胡佛" :op2 "村")))
                    :quote s55ah
                    :aspect performance)
                :ARG2 (s55ap / 严重-01
                    :ARG0 (s55aq / 种族歧视)
                    :place (s55ar / city
                        :name (s55n7 / name :op1 "纽约")
                        :temporal (s55as / date-entity :era 1930))
                    :quote s55ah
                    :aspect state))
            :aspect state)))

# ::snt 56
# sentence level graph:
(s56b / but-91
    :ARG1 (s56a / 喜欢-01
        :ARG0 (s56p / individual-person
            :name (s56n / name :op1 "尼克" :op2 "·" :op3 "里昂斯")
            :ARG1-of (s56o / have-org-role-91
                :ARG2 (s56q / magazine
                    :name (s56n2 / name :op1 "《" :op2 "DVD" :op3 "Talk" :op4 "》"))))
        :ARG1 (s56c / 人
            :mod (s56d / ethnic-group
                :name (s56n3 / name :op1 "戴" :op2 "立克")))
        :aspect state)
    :ARG2 (s56e / 指-01
        :ARG0 s56p
        :ARG1 (s56f / 为主-01
            :ARG0 (s56t / 集
                :mod (s56m / 这))
            :ARG1 (s56g / and
                :op1 (s56h / 杀戮)
                :op2 (s56i / 逃跑))
            :quote s56e
            :aspect state)
        :mod (s56j / 也)
        :cause-of (s56k / 令-01
            :ARG1 (s56l / 人)
            :ARG2 (s56r / 觉得-01
                :ARG0 s56l
                :ARG1 (s56s / 沉闷-01
                    :ARG0 s56t
                    :aspect state)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57b / 认为-01
        :ARG0 (s57p / 作者)
        :ARG1 (s57c / identity-91
            :ARG1 (s57d / 加入-02
                :ARG1 (s57e / 演员
                    :place (s57f / country
                        :name (s57n / name :op1 "美国"))
                    :example (s57g / and
                        :op1 (s57h / individual-person
                            :name (s57n2 / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲"))
                        :op2 (s57i / individual-person
                            :name (s57n3 / name :op1 "赖安" :op2 "·" :op3 "卡恩斯"))
                        :op3 (s57j / 等)))
                :aspect performance)
            :ARG2 (s57k / 事
                :quant 1
                :unit (s57l / 件)
                :ARG0-of (s57m / 有趣-01
                    :aspect state))
            :quote s57b
            :aspect state)
        :topic (s57o / book
            :name (s57n4 / name :op1 "谁" :op2 "是" :op3 "博士"))
        :aspect state)
    :op2 (s57q / 赞许-01
        :ARG0 s57p
        :mod (s57r / 又)
        :aspect state))

# ::snt 58
# sentence level graph:
(s58b / but-91
    :ARG1 (s58a / 欣赏-01
        :ARG0 (s58p / 作者)
        :ARG1 (s58c / and
            :op1 (s58d / 试图-01
                :ARG0 (s58e / ethnic-group
                    :name (s58n / name :op1 "戴" :op2 "立克"))
                :ARG1 (s58f / 改造-01
                    :ARG0 s58e
                    :ARG1 (s58g / 人类)
                    :aspect performance)
                :aspect activity)
            :op2 (s58h / 设-01
                :ARG1 (s58i / 背景)
                :ARG2 (s58j / city
                    :name (s58n2 / name :op1 "纽约市")
                    :mod (s58k / 大萧条))
                :aspect state))
        :mod (s58m / 还)
        :aspect state)
    :ARG2 (s58q / 认为-01
        :ARG0 (s58r / person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s58s / 发挥-01
            :ARG0 (s58t / individual-person
                :name (s58n3 / name :op1 "雷娜"))
            :ARG1 (s58u / 点
                :quant 2
                :mod (s58v / 这))
            :manner (s58w / 好好)
            :polarity -
            :quote s58q
            :cause-of (s58x / 不足-01
                :ARG0 (s58y / 深度
                    :possessor (s58z / 故事))
                :aspect state)
            :aspect performance)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59a / 满意-01
    :ARG0 (s59p / person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s59t / 集
        :mod (s59m / 这))
    :polarity -
    :degree (s59d / 太)
    :mod (s59s / 总括)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s3j)
               (document-creation-time :overlap s4y)
               (document-creation-time :before s5a)
               (s5a :after s6c)
               (s6c :after s7f)
               (s7f :after s8l)
               (s8l :after s9g)
               (s9g :after s10c)
               (s10c :after s11a)
               (s11a :after s12b)
               (s12b :after s13g)
               (s13g :after s14k)
               (s14k :after s15z)
               (s15z :after s16b)
               (s16b :after s17j)
               (s17j :after s18f)
               (s18f :after s19b)
               (s19b :after s20a)
               (s20a :after s21b)
               (s21b :after s22b)
               (s22b :after s23b)
               (s23b :after s24b)
               (s24b :after s25e)
               (s25e :after s26b)
               (s26b :after s27a)
               (s27a :after s29b)
               (s29b :after s30b)
               (s30b :after s30c)
               (s30c :after s30f)
               (s30f :after s30k)
               (s7c :before s7f)
               (s17x :after s17d)
               (s18b :overlap s18c)
               (document-creation-time :before s31g)
               (document-creation-time :overlap s31b)
               (document-creation-time :before s32b)
               (document-creation-time :before s33c)
               (document-creation-time :before s35a)
               (s35a :before s35d)
               (document-creation-time :before s36b)
               (document-creation-time :before s37b)
               (s37b :after s37k)
               (document-creation-time :before s39a)
               (document-creation-time :before s40b)
               (document-creation-time :before s41b)
               (document-creation-time :before s42e)
               (document-creation-time :before s43b)
               (document-creation-time :before s44a)
               (document-creation-time :before s45c)
               (document-creation-time :overlap s46c)
               (document-creation-time :before s47a)
               (document-creation-time :before s48c)
               (document-creation-time :before s49d)
               (document-creation-time :before s50a)
               (document-creation-time :before s51d)
               (document-creation-time :before s52b)
               (s52b :overlap s52e)
               (document-creation-time :before s53h)
               (document-creation-time :before s54c)
               (document-creation-time :before s55c)
               (document-creation-time :before s56a)
               (document-creation-time :before s57b)
               (document-creation-time :before s58a)
               (document-creation-time :overlap s59a)
               (s1t :contained s1b)
               (s52d :contained s52b))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s2k)
            (author :full-affirmative s3j)
            (author :full-affirmative s3v)
            (author :full-affirmative s3s)
            (author :full-affirmative s3g)
            (author :full-affirmative s3z)
            (author :full-affirmative s3k)
            (author :full-affirmative s4x)
            (author :full-affirmative s4w)
            (author :full-affirmative s4y)
            (author :full-affirmative s4p)
            (author :full-affirmative s5a)
            (author :full-affirmative s5c)
            (author :full-affirmative s5w)
            (author :full-affirmative s5l)
            (author :full-affirmative s6c)
            (author :full-affirmative s6s)
            (author :full-affirmative s7f)
            (author :full-affirmative s7y)
            (author :full-affirmative s7c)
            (author :full-affirmative s7e)
            (author :full-affirmative s8l)
            (author :full-affirmative s8w)
            (author :full-affirmative s8c)
            (author :full-affirmative s9g)
            (author :full-affirmative s9i)
            (author :full-affirmative s9j)
            (author :full-affirmative s9q)
            (author :full-affirmative s10c)
            (s10c :full-affirmative s10f)
            (s10c :full-affirmative s10x)
            (author :full-affirmative s10m)
            (s10m :full-affirmative s10y)
            (s10m :full-affirmative s10j)
            (author :full-affirmative s10k)
            (author :full-affirmative s10l)
            (author :full-affirmative s11a)
            (s11a :unspecified s11b)
            (author :full-negative s12b)
            (author :full-affirmative s12c)
            (s12c :unspecified s12d)
            (s12d :unspecified s12e)
            (author :full-affirmative s13g)
            (s13g :full-affirmative s13f)
            (author :full-affirmative s13h)
            (author :full-affirmative s13r)
            (s13r :full-affirmative s13c)
            (author :full-affirmative s13t)
            (author :full-affirmative s14k)
            (author :full-affirmative s14b)
            (author :full-affirmative s15c)
            (author :full-affirmative s15y)
            (author :full-affirmative s15z)
            (s15z :partial-affirmative s15d)
            (s15z :partial-affirmative s15o)
            (s15z :partial-affirmative s15f)
            (author :full-affirmative s16b)
            (author :full-affirmative s16c)
            (s16c :unspecified s16d)
            (author :full-affirmative s16l)
            (s16l :unspecified s16m)
            (author :full-affirmative s17j)
            (s17j :full-affirmative s17c)
            (s17j :full-affirmative s17d)
            (s17j :partial-affirmative s17x)
            (s17j :full-affirmative s17ad)
            (s17j :full-affirmative s17f)
            (author :full-affirmative s18b)
            (author :full-affirmative s18c)
            (author :full-affirmative s18d)
            (author :full-affirmative s18f)
            (author :full-affirmative s18h)
            (author :full-affirmative s19b)
            (author :full-affirmative s19c)
            (s19c :full-affirmative s19f)
            (s19c :full-affirmative s19h)
            (author :full-affirmative s19k)
            (author :full-affirmative s19q)
            (author :full-affirmative s20a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21c)
            (author :full-affirmative s22b)
            (author :full-affirmative s22c)
            (author :full-affirmative s22d)
            (author :full-affirmative s22e)
            (author :full-affirmative s22f)
            (author :full-negative s22h)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s23e)
            (author :full-affirmative s23f)
            (author :full-affirmative s23g)
            (author :full-affirmative s24b)
            (author :full-affirmative s24c)
            (author :full-affirmative s24d)
            (author :full-affirmative s25b)
            (author :full-affirmative s25c)
            (author :full-affirmative s25e)
            (s25e :unspecified s25f)
            (author :full-affirmative s25w)
            (author :full-affirmative s26b)
            (author :full-affirmative s26c)
            (author :full-affirmative s26e)
            (author :full-affirmative s26f)
            (author :full-affirmative s27a)
            (s27a :unspecified s27c)
            (author :full-affirmative s27f)
            (author :full-negative s27h)
            (author :full-affirmative s28a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28d)
            (author :full-affirmative s28f)
            (author :full-affirmative s28q)
            (author :full-negative s29b)
            (author :full-affirmative s29c)
            (author :full-affirmative s29e)
            (author :full-affirmative s29i)
            (s29i :unspecified s29l)
            (author :full-affirmative s30b)
            (author :full-affirmative s30c)
            (author :full-affirmative s30f)
            (author :full-affirmative s30k)
            (author :full-negative s31i)
            (author :full-affirmative s31g)
            (author :full-affirmative s31b)
            (author :full-affirmative s32a)
            (author :full-affirmative s32b)
            (author :full-affirmative s33i)
            (author :full-affirmative s33c)
            (author :full-affirmative s33k)
            (author :full-affirmative s33z)
            (author :full-affirmative s34c)
            (author :full-affirmative s34d)
            (author :full-affirmative s34e)
            (author :full-affirmative s34g)
            (s34g :full-affirmative s34h)
            (author :full-affirmative s34k)
            (author :full-affirmative s34m)
            (author :full-affirmative s34o)
            (author :full-affirmative s35a)
            (author :full-affirmative s35d)
            (author :full-affirmative s35g)
            (author :full-affirmative s35r)
            (author :full-affirmative s36b)
            (author :full-affirmative s36c)
            (author :full-affirmative s36q)
            (s36q :full-affirmative s36s)
            (author :full-affirmative s36h)
            (s36h :partial-affirmative s36i)
            (author :full-affirmative s36j)
            (author :full-affirmative s37b)
            (author :full-affirmative s37c)
            (author :full-affirmative s37e)
            (author :full-affirmative s37k)
            (author :full-affirmative s37o)
            (author :full-affirmative s38e)
            (author :full-affirmative s39a)
            (author :full-affirmative s39c)
            (author :full-affirmative s39g)
            (author :full-affirmative s39j)
            (s39j :full-affirmative s39o)
            (author :full-affirmative s39v)
            (author :full-affirmative s40b)
            (author :full-affirmative s40d)
            (author :full-affirmative s40f)
            (author :full-affirmative s40h)
            (author :full-affirmative s40j)
            (author :full-affirmative s40k)
            (author :full-affirmative s41b)
            (author :full-affirmative s41e)
            (author :full-affirmative s42a)
            (author :full-affirmative s42d)
            (author :full-affirmative s42e)
            (author :full-affirmative s42h)
            (author :full-affirmative s43b)
            (author :full-affirmative s43d)
            (author :full-affirmative s43h)
            (author :full-affirmative s44a)
            (author :full-affirmative s44e)
            (author :full-affirmative s44h)
            (author :full-affirmative s45r)
            (author :full-affirmative s45a)
            (author :full-affirmative s45c)
            (author :full-affirmative s45j)
            (author :full-affirmative s46c)
            (author :full-affirmative s46k)
            (author :full-affirmative s47a)
            (author :full-affirmative s47c)
            (author :full-affirmative s48i)
            (author :full-affirmative s48c)
            (s48c :unspecified s48e)
            (author :full-affirmative s48m)
            (author :full-affirmative s48v)
            (author :full-affirmative s49c)
            (author :full-affirmative s49d)
            (author :full-negative s49f)
            (author :full-affirmative s49v)
            (author :full-affirmative s50a)
            (s50a :unspecified s50d)
            (s50a :unspecified s50j)
            (author :full-affirmative s51c)
            (author :full-affirmative s51d)
            (author :full-affirmative s51h)
            (author :full-affirmative s51q)
            (author :full-affirmative s52b)
            (author :full-affirmative s52e)
            (author :full-affirmative s52f)
            (author :full-affirmative s52h)
            (author :full-affirmative s53b)
            (author :full-affirmative s53g)
            (author :full-affirmative s53h)
            (author :full-affirmative s54c)
            (author :full-affirmative s54d)
            (author :full-affirmative s54y)
            (s54y :full-affirmative s54z)
            (author :full-affirmative s54ae)
            (s54ae :unspecified s54af)
            (author :full-affirmative s55c)
            (author :full-affirmative s55d)
            (author :full-affirmative s55g)
            (author :full-affirmative s55y)
            (s55y :full-affirmative s55z)
            (author :full-affirmative s55ah)
            (s55ah :neutral-negative s55aj)
            (s55ah :full-affirmative s55ap)
            (author :full-affirmative s56a)
            (author :full-affirmative s56e)
            (s56e :full-affirmative s56f)
            (author :full-affirmative s56k)
            (s56k :unspecified s56r)
            (author :full-affirmative s57b)
            (s57b :full-affirmative s57c)
            (s57b :full-affirmative s57d)
            (author :full-affirmative s57q)
            (author :full-affirmative s58a)
            (author :full-affirmative s58d)
            (author :full-affirmative s58h)
            (author :full-affirmative s58q)
            (s58q :full-negative s58s)
            (author :full-affirmative s58x)
            (author :full-negative s59a))
    :coref ((s1e :same-entity s3b)
            (s1e :same-entity s35s)
            (s1e :same-entity s52s)
            (s1j :same-entity s3t)
            (s3t :same-entity s4t)
            (s4t :same-entity s31t)
            (s31t :same-entity s33t)
            (s33t :same-entity s38t)
            (s3d :same-entity s7d)
            (s7d :same-entity s8t)
            (s3o :same-entity s5b)
            (s5b :same-entity s7f)
            (s5j :same-entity s13p)
            (s9p :same-entity s10p)
            (s10p :same-entity s14r)
            (s14r :same-entity s15g)
            (s15g :same-entity s16g)
            (s16g :same-entity s17g)
            (s17g :same-entity s18p)
            (s18p :same-entity s19g)
            (s19g :same-entity s20g)
            (s20g :same-entity s26g)
            (s7c :same-event s5l)
            (s7s :same-entity s31s)
            (s13v :same-entity s21v)
            (s13v :same-entity s39h)
            (s13v :same-entity s43g)
            (s13v :same-entity s45g)
            (s3e :same-entity s14g)
            (s14g :same-entity s17e)
            (s17e :same-entity s21g)
            (s21g :same-entity s33b)
            (s33b :same-entity s40q)
            (s21t :same-entity s25t)
            (s25t :same-entity s34t)
            (s34t :same-entity s40p)
            (s23j :same-entity s30j)
            (s30j :same-entity s34j)
            (s30g :same-entity s41j)
            (s41j :same-entity s46f)
            (s30h :same-entity s48g)
            (s39p :same-entity s37p)
            (s37p :same-entity s48d)
            (s48d :same-entity s58t)
            (s6p :same-entity s41g)
            (s41g :same-entity s51g)
            (s13s :same-entity s55ak)
            (s35p :same-entity s39k)
            (s52t :same-entity s53t)
            (s53t :same-entity s54t)
            (s54t :same-entity s55t)
            (s55t :same-entity s56t)
            (s56t :same-entity s59t)
            (s54p :same-entity s54r)
            (s52r :same-entity s4r)
            (s57p :same-entity s58p)
            (s3x :subset-of s30t)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1e / show
            :name (s1n1 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :ARG2 (s1j / 集
            :ord (s1o1 / ordinal-entity :value 5)
            :part-of (s1k / 系列
                :ord (s1o2 / ordinal-entity :value 3)
                :part-of (s1s / show
                    :name (s1n2 / name :op1 "异世" :op2 "奇人")
                    :place (s1c / country
                        :name (s1n3 / name :op1 "英国"))
                    :mod (s1m / 科幻))))
        :aspect state)
    :op2 (s1p / 播放-01
        :ARG0 (s1b / company
            :name (s1n4 / name :op1 "BBC" :op2 "One"))
        :ARG1 s1e
        :temporal (s1d / date-entity :year 2007 :month 4 :day 28)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2e / exist-91
    :ARG1 (s2r / 人
        :ARG0-of (s2c / 出演-00
            :ARG1 (s2g / individual-person
                :name (s2n1 / name :op1 "格拉斯")
                :ARG1-of (s2i / identity-91
                    :ARG2 (s2h / 人
                        :mod (s2d / ethnic-group
                            :name (s2n2 / name :op1 "戴" :op2 "立克")))))
            :aspect state))
    :ARG2 (s2t / 戏份
        :mod (s2v / 重 :degree intensifier))
    :topic (s2f / 演员)
    :mod (s2a / 也)
    :ARG1-of (s2u / subtract-91
        :ARG2 (s2x / and
            :mod (s2m / 固有)
            :op1 (s2y / 饰演-01
                :ARG0 (s2p1 / individual-person
                    :name (s2n3 / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
                :ARG1 (s2w / 博士)
                :aspect state)
            :op2 (s2z / 扮演-01
                :ARG0 (s2p2 / individual-person
                    :name (s2n4 / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
                :ARG1 (s2q / individual-person
                    :name (s2n5 / name :op1 "马莎" :op2 "·" :op3 "琼斯"))
                :aspect state))
        :aspect state)
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3j / 继承-01
        :ARG0 (s3z / 集 :mod (s3m1 / 这))
        :ARG1 (s3s / show
            :name (s3n1 / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3k / 讲述-01
        :ARG0 s3z
        :ARG1 (s3t / 试图-01
            :ARG0 (s3d / ethnic-group
                :name (s3n2 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s3g / 改造-01
                :ARG0 s3d
                :ARG1 (s3r / 人类 :quant (s3u / 所有))
                :ARG2 (s3h / 同类 :possessor s3d)
                :medium (s3b / building
                    :name (s3n3 / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect state)
        :aspect state)
    :op3 (s3x / 阻止-01
        :ARG0 (s3p / 人 :quant (s3q1 / 众))
        :ARG1 (s3y / 阴谋 :possessor s3d)
        :mod (s3c / 成功)
        :manner (s3m / 合作-01
            :ARG0 (s3a2 / and
                :op1 (s3w / 博士)
                :op2 (s3q / individual-person
                    :name (s3n4 / name :op1 "琼斯")))
            :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 吸引-01
        :ARG0 (s4z / 集 :mod (s4m / 这))
        :ARG1 (s4r / 人 :quant 6970000
            :ARG0-of (s4s / 收看-01 :aspect performance))
        :temporal (s4t / 最终)
        :mod (s4g / 共)
        :aspect performance)
    :op2 (s4w / 为主-01
        :ARG0 (s4p / 评价-01 :aspect state)
        :ARG1 (s4b / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 提到-01
    :ARG0 (s5z / 集 :mod (s5m / 上))
    :ARG1 (s5c / 来到-01
        :ARG0 (s5a / and
            :op1 (s5w / 博士)
            :op2 (s5q / individual-person
                :name (s5n1 / name :op1 "琼斯")))
        :ARG1 (s5y / city
            :name (s5n2 / name :op1 "纽约")
            :temporal (s5d / date-entity :year 1930))
        :purpose (s5j / 见证-01
            :ARG0 s5a
            :ARG1 (s5l / 落成-01
                :ARG0 (s5b / building
                    :name (s5n3 / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6u / but-91
    :ARG1 (s6c / 出现-01
        :ARG0 (s6p / park
            :name (s6n1 / name :op1 "中央公园"))
        :ARG1 (s6r / 人口
            :quant (s6q / 大量)
            :ARG0-of (s6f / 失踪-01 :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7f / 发现-01
        :ARG0 (s7w / 博士)
        :ARG1 (s7y / 余下-01
            :ARG0 (s7d / ethnic-group
                :name (s7n1 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s7r / 人 :quant 4
                :mod (s7o / 只)
                :possessor (s7p / person :refer-person 3rd :refer-number plural))
            :temporal (s7h2 / 后
                :op1 (s7s / show
                    :name (s7n2 / name :op1 "背水一战")))
            :aspect state)
        :temporal (s7t / 后
            :op1 (s7c / 查明-01 :aspect performance))
        :aspect performance)
    :op2 (s7h / 逃亡-01
        :ARG0 s7p
        :ARG1 (s7e / 时代 :mod (s7m / 这))
        :mod (s7x / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8g / 掳走-01
        :ARG0 (s8p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s8r / 人类)
        :purpose (s8x / 壮大-01
            :ARG0 s8p
            :ARG1 (s8s / 势力 :possessor s8p)
            :aspect performance)
        :aspect performance)
    :op2 (s8h / 合成-01
        :ARG0 s8p
        :ARG1 (s8q / 人 :mod (s8m / 智慧))
        :ARG2 (s8t / 人
            :mod (s8d / ethnic-group
                :name (s8n1 / name :op1 "戴" :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9e / 改造-01
        :ARG0 (s9p / person :refer-person 3rd :refer-number plural)
        :ARG1 (s9r / 人类
            :ord (s9o / ordinal-entity :value 1)
            :unit (s9u / 名)
            :ARG1-of (s9i / identity-91
                :ARG2 (s9g / individual-person
                    :name (s9n1 / name :op1 "格拉斯")
                    :ARG1-of (s9i2 / identity-91
                        :ARG2 (s9f / 富商))))
            :aspect state)
        :ARG2 (s9t2 / 人
            :mod (s9d / ethnic-group
                :name (s9n2 / name :op1 "戴" :op2 "立克")))
        :mod (s9y / 已)
        :mod (s9c / 成功)
        :aspect performance)
    :op2 (s9t / 推举-01
        :ARG0 s9p
        :ARG1 (s9h / person :refer-person 3rd :refer-number singular)
        :ARG2 (s9l / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10s / 称-01
    :ARG0 (s10g / individual-person
        :name (s10n1 / name :op1 "格拉斯"))
    :ARG1 (s10a / and
        :op1 (s10f / 感觉-01
            :ARG0 (s10p / person :refer-person 3rd :refer-number singular)
            :ARG1 (s10x / 体验
                :possessor (s10d / ethnic-group
                    :name (s10n2 / name :op1 "戴" :op2 "立克"))
                :mod (s10m / 前所未有)
                :ARG1-of (s10i / identity-91
                    :ARG2 (s10e / 感情)))
            :temporal (s10h / 后
                :op1 (s10c / 成为-01
                    :ARG0 s10p
                    :ARG1 (s10r / 人
                        :mod (s10d2 / ethnic-group
                            :name (s10n3 / name :op1 "戴" :op2 "立克")))
                    :quote s10s
                    :aspect performance))
            :quote s10s
            :aspect state)
        :op2 (s10r2 / 认为-01
            :ARG0 s10p
            :ARG1 (s10h2 / have-condition-91
                :ARG1 (s10y / 拥有-01
                    :ARG0 s10d
                    :ARG1 s10e
                    :quote s10s
                    :aspect state)
                :ARG2 (s10j / 进步-01
                    :ARG0 s10d
                    :manner (s10k / 真正)
                    :quote s10s
                    :aspect process))
            :quote s10s
            :aspect state)
        :op3 (s10t / 提倡-01
            :ARG0 s10p
            :ARG1 (s10u / 结合-02
                :ARG1 (s10v / and
                    :op1 (s10q / 人类)
                    :op2 s10d)
                :ARG2 (s10w / 一)
                :quote s10s
                :aspect performance)
            :manner (s10z / 极力)
            :quote s10s
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11e / 打算-01
    :ARG0 (s11p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s11h / 合成-01
        :ARG0 s11p
        :ARG1 (s11r / 人
            :ARG2-of (s11i / include-91
                :ARG1 (s11a / and
                    :op1 (s11q / individual-person
                        :name (s11n1 / name :op1 "琼斯"))
                    :op2 (s11u / 等))))
        :ARG2 (s11t / 人
            :mod (s11d / ethnic-group
                :name (s11n2 / name :op1 "戴" :op2 "立克")))
        :aspect performance)
    :reason (s11x / thing :refer-person 3rd :refer-number singular)
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / consecutive
    :op1 (s12t / 同意-01
        :ARG0 (s12w / 博士)
        :polarity -
        :aspect state)
    :op2 (s12l / 利用-01
        :ARG0 s12w
        :ARG1 (s12x / 协助-02
            :ARG1 (s12r / 人 :quant (s12q / 众))
            :ARG2 (s12e / 逃走-01
                :ARG0 s12r
                :aspect performance)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13u / but-91
    :ARG1 (s13e / 告诉-01
        :ARG0 (s13a / and
            :op1 (s13w / 博士)
            :op2 (s13q / individual-person
                :name (s13n1 / name :op1 "琼斯")))
        :ARG1 (s13f / 发动-01
            :ARG0 (s13d / ethnic-group
                :name (s13n2 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s13y / 袭击-01 :quant 1 :unit (s13m / 场) :aspect performance)
            :quote s13e
            :aspect performance)
        :ARG2 (s13s / individual-person
            :name (s13n3 / name :op1 "所罗门"))
        :temporal (s13h / 回到-01
            :ARG0 s13a
            :ARG1 (s13o / human-settlement
                :name (s13n4 / name :op1 "胡佛" :op2 "村"))
            :aspect performance)
        :aspect performance)
    :ARG2 (s13r / 认为-01
        :ARG0 s13s
        :ARG1 (s13c / 化解-01
            :ARG1 (s13k / 危机 :mod (s13z / 这))
            :medium (s13t / 谈判-01 :aspect activity)
            :aspect performance)
        :aspect state))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14k / 杀害-01
        :ARG0 (s14d / ethnic-group
            :name (s14n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14p / person :refer-person 3rd :refer-number singular)
        :mod (s14y / 也)
        :mod (s14u / 不料)
        :aspect performance)
    :op2 (s14e / 带到-01
        :ARG0 (s14r / ethnic-group
            :quant (s14q / 一众)
            :name (s14n2 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14w / 博士)
        :ARG2 (s14l / 实验室 :quant 1 :unit (s14m / 个)
            :part-of (s14b / building
                :name (s14n3 / name :op1 "帝国大厦")))
        :cause (s14z / 指令
            :possessor (s14g / individual-person
                :name (s14n4 / name :op1 "格拉斯")))
        :mod (s14x / 则)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15j / 继续-01
        :ARG1 (s15y / 游说-01
            :ARG0 (s15g / individual-person
                :name (s15n1 / name :op1 "格拉斯"))
            :ARG1 (s15w / 博士)
            :ARG2 (s15p / 计划 :mod (s15h / 合成) :possessor s15g)
            :aspect activity)
        :aspect process)
    :op2 (s15e / 指-02
        :ARG0 s15g
        :ARG1 (s15b / and
            :op1 (s15f / 重过-01
                :ARG0 (s15t / person :refer-person 3rd :refer-number plural)
                :ARG1 (s15s / 新生)
                :place (s15x / 星球 :quant 1 :unit (s15u / 个) :mod (s15m / 新))
                :companion (s15r / 人
                    :mod (s15d / ethnic-group
                        :name (s15n2 / name :op1 "戴" :op2 "立克")))
                :quote s15e
                :aspect performance)
            :op2 (s15k / 改掉-01
                :ARG0 s15t
                :ARG1 (s15l / 惯性 :mod (s15c / and :op1 (s15i / 入侵) :op2 (s15o / 杀戮)))
                :quote s15e
                :aspect performance))
        :manner (s15z / 退而求其次)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16t / 同意-01
        :ARG0 (s16w / 博士)
        :aspect state)
    :op2 (s16x / 协助-02
        :ARG0 s16w
        :ARG1 (s16g / individual-person
            :name (s16n1 / name :op1 "格拉斯"))
        :ARG2 (s16b / and
            :op1 (s16e / 注入-01
                :ARG0 s16g
                :ARG1 (s16d / DNA
                    :possessor (s16k / ethnic-group
                        :name (s16n2 / name :op1 "戴" :op2 "立克")))
                :ARG2 (s16r / 人
                    :place (s16p / planet
                        :name (s16n3 / name :op1 "地球"))
                    :ARG0-of (s16s / 死-01 :mod (s16y / 已) :aspect state))
                :aspect performance)
            :op2 (s16l / 令-01
                :ARG1 s16r
                :ARG2 (s16c / 成为-01
                    :ARG0 s16r
                    :ARG1 (s16h / 人
                        :mod (s16d2 / ethnic-group
                            :name (s16n4 / name :op1 "戴" :op2 "立克")))
                    :aspect performance)
                :aspect performance))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17i / implicit-predicate)
    :op2 (s17j / 解释-01
        :ARG0 (s17g / individual-person
            :name (s17n1 / name :op1 "格拉斯"))
        :mod (s17y / 又)
        :ARG1 (s17h / have-reason-91
            :ARG1 (s17c / consecutive
                :op1 (s17e / 建立-01
                    :ARG0 (s17p / person :refer-person 3rd :refer-number plural)
                    :ARG1 (s17b / building
                        :name (s17n2 / name :op1 "帝国大厦"))
                    :place (s17k2 / city
                        :name (s17n3 / name :op1 "纽约市"))
                    :manner (s17m / 身份 :mod (s17o / 业主))
                    :aspect performance)
                :op2 (s17f / 安装-01
                    :ARG0 s17p
                    :ARG1 (s17r / 接收器 :quant 1 :unit (s17u / 个) :mod (s17t / 特别))
                    :place (s17w / 天台)
                    :purpose (s17k / 变成-01
                        :ARG1 (s17q / 人类 :mod (s17z / 这些))
                        :ARG2 (s17d / 人
                            :mod (s17d2 / ethnic-group
                                :name (s17n4 / name :op1 "戴" :op2 "立克")))
                        :temporal (s17x / 后
                            :op1 (s17v / temporal-quantity :quant 10 :unit (s17l / 分钟) :mod (s17s / 多)))
                        :aspect performance)
                    :aspect performance))
            :ARG2 (s17n / 需要-02
                :ARG0 (s17z2 / 基因工程 :mod (s17z3 / 这))
                :ARG2 (s17en / 能源 :quant (s17dl / 大量))
                :aspect state))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / consecutive
    :op1 (s18e / 完成-01
        :ARG1 (s18z / 基因工程)
        :mod (s18y / 已)
        :temporal (s18t / 这时)
        :aspect performance)
    :op2 (s18f / 等待-01
        :ARG0 (s18r / 人 :quant (s18q / 众))
        :ARG1 (s18l / 来临-01 :ARG0 (s18b / 耀斑) :aspect performance)
        :aspect process)
    :op3 (s18h / 发现-01
        :ARG0 (s18g / individual-person
            :name (s18n1 / name :op1 "格拉斯"))
        :ARG1 (s18j / 出现-01
            :ARG0 (s18c / 基因)
            :ARG1 (s18d / 异常)
            :aspect performance)
        :manner (s18m / 忽然)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / have-reason-91
    :ARG1 (s19i / implicit-predicate)
    :ARG2 (s19a / consecutive
        :op1 (s19e / 怀疑-01
            :ARG0 (s19d / 其余
                :part (s19c / ethnic-group
                    :name (s19n1 / name :op1 "戴" :op2 "立克")))
            :ARG1 (s19g / individual-person
                :name (s19n2 / name :op1 "格拉斯"))
            :mod (s19y / 已)
            :aspect state)
        :op2 (s19f / 认为-01
            :ARG0 s19d
            :ARG1 (s19b / and
                :op1 (s19k / have-mod-91
                    :ARG1 (s19t / 态度 :possessor s19g)
                    :ARG2 (s19s / 软 :mod (s19p / 偏))
                    :aspect state)
                :op2 (s19l / 格格不入-01
                    :ARG0 s19t
                    :ARG1 (s19z / 作风 :possessor s19d :temporal (s19o / 过去))
                    :aspect state))
            :aspect state)
        :op3 (s19h / 动-01
            :ARG0 s19d
            :ARG1 (s19w / 手脚)
            :place (s19q / 中 :op1 (s19x / 工程))
            :aspect performance)
        :op4 (s19j / 变成-01
            :ARG1 (s19m / 人类)
            :ARG2 (s19u / ethnic-group
                :name (s19n3 / name :op1 "戴" :op2 "立克"))
            :manner (s19v / 直接)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20e / 制伏-01
    :ARG0 (s20p / person :refer-person 3rd :refer-number plural)
    :ARG1 (s20g / individual-person
        :name (s20n1 / name :op1 "格拉斯"))
    :temporal (s20t / 同时)
    :mod (s20m / 还)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21e / 明白-01
        :ARG0 (s21q / individual-person
            :name (s21n1 / name :op1 "琼斯"))
        :ARG1 (s21z / 指示
            :possessor (s21w / 博士)
            :recipient s21q
            :place (s21o / human-settlement
                :name (s21n2 / name :op1 "胡佛" :op2 "村"))
            :temporal (s21c / 此前))
        :temporal (s21t / 终于)
        :place (s21y / 另一边厢)
        :aspect performance)
    :op2 (s21f / 来到-01
        :ARG0 (s21b / and
            :op1 s21q
            :op2 (s21l / individual-person
                :name (s21n3 / name :op1 "塔罗" :op2 "拉")))
        :ARG1 (s21d / 天台
            :part-of (s21g / building
                :name (s21n4 / name :op1 "帝国大厦")))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / consecutive
    :op1 (s22e / 赶到-01
        :ARG0 (s22w / 博士)
        :ARG1 (s22t / 天台)
        :temporal (s22y / 这时)
        :mod (s22m / 也)
        :aspect performance)
    :op2 (s22f / 试图-01
        :ARG0 s22w
        :ARG1 (s22h / 拆-01
            :ARG0 s22w
            :ARG1 (s22r / 接收器 :mod (s22z / 那))
            :aspect performance)
        :aspect state)
    :op3 (s22j / 昏倒-01
        :ARG0 s22w
        :cause (s22l / 闪电)
        :substitute (s22k / 成功-01
            :ARG0 s22w
            :polarity -
            :aspect performance)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23e / 派出-01
        :ARG0 (s23d / ethnic-group
            :name (s23n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s23s / 奴隶 :mod (s23p / 猪))
        :purpose (s23f / 杀掉-01
            :ARG0 s23s
            :ARG1 (s23w / 博士)
            :aspect performance)
        :temporal (s23t / 此时)
        :aspect performance)
    :op2 (s23h / 幸免于难-01
        :ARG0 s23w
        :cause (s23j / 救-01
            :ARG0 (s23q / individual-person
                :name (s23n2 / name :op1 "琼斯"))
            :ARG1 s23w
            :aspect performance)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24e / 醒来-01
        :ARG0 (s24w / 博士)
        :temporal (s24t / 后 :op1 (s24u / 不久))
        :aspect performance)
    :op2 (s24f / 意识到-01
        :ARG0 s24w
        :ARG1 (s24h / 改造-01
            :ARG1 (s24r / 人 :refer-number plural)
            :ARG2 (s24d / ethnic-group
                :name (s24n1 / name :op1 "戴" :op2 "立克"))
            :mod (s24y / 已)
            :aspect performance)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / consecutive
    :op1 (s25e / 深信-01
        :ARG0 (s25w / 博士)
        :ARG1 (s25f / 改造-01
            :ARG0 (s25d / ethnic-group
                :name (s25n1 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s25r / 人类 :quant (s25q / 更多))
            :aspect performance)
        :aspect state)
    :op2 (s25h / 诱使-00
        :ARG0 s25w
        :ARG1 s25d
        :ARG2 (s25j / 来到-01
            :ARG0 s25d
            :ARG1 (s25t / 剧院
                :place-of (s25k / 工作-01
                    :ARG0 (s25l / individual-person
                        :name (s25n2 / name :op1 "塔罗" :op2 "拉"))
                    :aspect state))
            :aspect performance)
        :aspect performance))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26e / 试图-01
        :ARG0 (s26d / ethnic-group
            :name (s26n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s26f / 杀死-01
            :ARG0 s26d
            :ARG1 (s26w / 博士)
            :aspect performance)
        :temporal (s26t / 后
            :op1 (s26h / 发现-01
                :ARG0 s26d
                :ARG1 (s26z / 踪影 :possessor s26w)
                :aspect performance))
        :aspect state)
    :op2 (s26j / 救-01
        :ARG0 (s26g / individual-person
            :name (s26n2 / name :op1 "格拉斯"))
        :ARG1 s26w
        :manner (s26m / 舍身取命)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27u / but-91
    :ARG1 (s27e / 令-01
        :ARG0 (s27d / ethnic-group
            :name (s27n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s27r / ethnic-group
            :name (s27n2 / name :op1 "戴" :op2 "立克")
            :ARG1-of (s27k / 改造-01 :temporal (s27t / 刚) :aspect performance))
        :ARG2 (s27f / 攻击-01
            :ARG0 s27r
            :ARG1 (s27w / 博士)
            :aspect performance)
        :aspect performance)
    :ARG2 (s27h / 开火-01
        :ARG0 s27r
        :ARG1 s27d
        :substitute (s27j / 服从-01
            :ARG0 s27r
            :ARG1 (s27z / 指令)
            :polarity -
            :aspect performance)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28r / have-reason-91
    :ARG1 (s28i / implicit-predicate)
    :ARG2 (s28e / 加入-02
        :ARG0 (s28w / 博士)
        :ARG1 (s28g / 基因 :possessor (s28l / 时间领主))
        :temporal (s28t / 时
            :op1 (s28f / 协助-02
                :ARG0 s28w
                :ARG1 (s28q / individual-person
                    :name (s28n1 / name :op1 "格拉斯"))
                :ARG2 (s28h / 进入-01
                    :ARG0 s28q
                    :ARG1 (s28z / 基因工程)
                    :aspect performance)
                :aspect state))
        :mod (s28m / 还)
        :manner (s28y / 悄悄地)
        :cause-of (s28j / exist-91
            :ARG1 (s28d / ethnic-group
                :name (s28n2 / name :op1 "戴" :op2 "立克")
                :ARG1-of (s28k / 改造-01 :aspect performance))
            :ARG2 (s28s / 意识 :mod (s28o / 反抗))
            :aspect state)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / consecutive
    :op1 (s29e / 不敌-01
        :ARG0 (s29d / ethnic-group
            :name (s29n1 / name :op1 "戴" :op2 "立克"))
        :ARG1 (s29r / 袭击-01
            :instrument (s29h / 火力 :mod (s29q / 强劲))
            :aspect performance)
        :aspect performance)
    :op2 (s29f / 全军覆没-01
        :ARG0 s29d
        :mod (s29m / 几乎)
        :aspect performance)
    :op3 (s29g / 决定-01
        :ARG0 (s29t / 戴立克-单位 :quant 1 :unit (s29u / 台)
            :ARG1-of (s29k / 硕果仅存-01 :aspect state))
        :ARG1 (s29j / 逃走-01
            :ARG0 s29t
            :ARG1 (s29s / 时空 :quant 1 :unit (s29v / 个) :mod (s29b / 别))
            :aspect performance)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30a / consecutive
    :op1 (s30e / 道别-01
        :ARG0 (s30b / and
            :op1 (s30w / 博士)
            :op2 (s30q / individual-person
                :name (s30n1 / name :op1 "钟斯")))
        :ARG1 (s30r / 人
            :ARG2-of (s30i / include-91
                :ARG1 (s30c / and
                    :op1 (s30l / individual-person
                        :name (s30n2 / name :op1 "培" :op2 "罗拉"))
                    :op3 (s30u / 等))))
        :aspect performance)
    :op2 (s30f / 回到-01
        :ARG0 s30b
        :ARG1 (s30d / 底部
            :part-of (s30s / work-of-art
                :name (s30n3 / name :op1 "自由" :op2 "神像")))
        :aspect performance)
    :op3 (s30h / 乘坐-01
        :ARG0 s30b
        :ARG1 (s30t / ship
            :name (s30n4 / name :op1 "TARDIS"))
        :aspect performance)
    :op4 (s30j / 离开-01
        :ARG0 s30b
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i / identity-91
        :polarity -
        :ARG1 (s31z / 集 :mod (s31m / 这))
        :ARG2 (s31e / 改造-01
            :ARG0 (s31d / ethnic-group
                :name (s31n1 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s31r / 人类)
            :ARG2 (s31h / 同类 :possessor s31d)
            :ord (s31o / ordinal-entity :value 1)
            :aspect performance)
        :aspect state)
    :op2 (s31k / exist-91
        :ARG1 s31d
        :ARG2 (s31p / 计划 :mod (s31t / 此))
        :topic (s31s / show
            :name (s31n2 / name :op1 "背水一战"))
        :mod (s31y / 就)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32e / 目睹-01
    :ARG0 (s32i / implicit-argument)
    :ARG1 (s32f / 成为-01
        :ARG0 (s32p / individual-person
            :name (s32n1 / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德")
            :ARG1-of (s32k / identity-91
                :ARG2 (s32r / 女子 :mod (s32m / 神秘))))
        :ARG1 (s32d / ethnic-group
            :name (s32n2 / name :op1 "戴" :op2 "立克"))
        :aspect performance)
    :topic (s32z / 集 :quant 1
        :part-of (s32x / 系列 :ord (s32o / ordinal-entity :value 8)))
    :manner (s32y / 亲眼)
    :mod (s32t / 就)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33i / identity-91
        :polarity -
        :ARG1 (s33z / 集 :mod (s33m / 这))
        :ARG2 (s33r / 剧集
            :ord (s33o / ordinal-entity :value 1)
            :unit (s33u / 部)
            :mod (s33s / show
                :name (s33n1 / name :op1 "异世" :op2 "奇人"))
            :ARG0-of (s33w / 为-02
                :ARG1 (s33y / 背景
                    :possessor (s33b / building
                        :name (s33n2 / name :op1 "帝国大厦")))
                :aspect state))
        :mod (s33x / 也)
        :aspect state)
    :op2 (s33e / 来到-01
        :ARG0 (s33p / implicit-argument)
        :ARG1 (s33t / 这儿)
        :topic (s33f / show
            :name (s33n3 / name :op1 "追捕"))
        :temporal (s33d / date-entity :year 1966)
        :mod (s33q / 就)
        :aspect performance)
    :op3 (s33h / identity-91
        :ARG1 (s33c / 对手
            :possessor (s33k / person :refer-person 3rd :refer-number singular))
        :ARG2 (s33l / ethnic-group
            :name (s33n4 / name :op1 "戴" :op2 "立克"))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34i / implicit-predicate)
    :op2 (s34b / and
        :op1 (s34e / 问-01
            :ARG0 (s34l / individual-person
                :name (s34n1 / name :op1 "塔罗" :op2 "拉"))
            :ARG2 (s34q / individual-person
                :name (s34n2 / name :op1 "琼斯"))
            :ARG1 (s34f / 认识-01
                :ARG0 (s34p / person :refer-person 3rd :refer-number singular)
                :ARG1 (s34w / 博士)
                :manner (s34u / umr-unknown)
                :aspect state)
            :temporal (s34t / 时
                :op1 (s34c / 闲聊-01
                    :ARG0 (s34d / and :op1 s34l :op2 s34q)
                    :aspect activity))
            :aspect performance)
        :op2 (s34h / 指-02
            :ARG0 s34q
            :ARG1 (s34j / 相识-01
                :ARG0 (s34r / person :refer-person 3rd :refer-number plural)
                :place (s34y / 医院)
                :quote s34h
                :aspect performance)
            :aspect performance)
        :op3 (s34k / 指-01
            :ARG0 (s34x / implicit-argument)
            :ARG2 (s34z / 事
                :ARG1-of (s34g / identity-91
                    :ARG2 (s34m / 相遇-01
                        :ARG0 (s34o / 人 :quant 2)
                        :ord (s34v / ordinal-entity :value 1)
                        :topic (s34s / show
                            :name (s34n3 / name :op1 "史密斯" :op2 "与" :op3 "琼斯"))
                        :aspect performance)))
            :aspect performance)))

# ::snt 35
# sentence level graph:
(s35u / but-91
    :ARG1 (s35e / 编写-01
        :ARG0 (s35p / individual-person
            :name (s35n1 / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35j / 剧本
            :possessor (s35s / show
                :name (s35n2 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")))
        :mod (s35y / 原本)
        :aspect performance)
    :ARG2 (s35a / and
        :op1 (s35f / 出任-01
            :ARG0 s35p
            :ARG1 (s35g / 编剧-00
                :ARG1 (s35t / show
                    :name (s35n3 / name :op1 "眨眼")))
            :temporal (s35h2 / 后来)
            :aspect performance)
        :op2 (s35h / 交由-01
            :ARG1 (s35k / 剧本 :possessor (s35z / 集 :mod (s35m / 这)))
            :ARG2 (s35i / implicit-argument)
            :ARG3 (s35q / 负责-01 :aspect performance)
            :mod (s35c / 才)
            :aspect performance)))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36e / 安排-01
        :ARG1 (s36f / 设-01
            :ARG1 (s36b / 背景 :possessor (s36z / 集 :mod (s36m / 这)))
            :ARG2 (s36d / date-entity :year 1930)
            :aspect performance)
        :manner (s36t / 特意)
        :temporal (s36y / 同时)
        :aspect performance)
    :op2 (s36r / have-reason-91
        :ARG1 (s36k / 认为-01
            :ARG0 (s36g / individual-person
                :name (s36n1 / name :op1 "戴维斯"))
            :ARG1 (s36m2 / 吸引-01
                :ARG0 (s36p / 制作-01
                    :ARG1 (s36x / 剧集 :topic (s36o / 过凡))
                    :aspect performance)
                :ARG1 (s36c / 目光 :possessor (s36v / 观众))
                :aspect performance)
            :aspect state)
        :ARG2 (s36h / 认为-01
            :ARG0 s36g
            :ARG1 (s36j / 侧重-01
                :ARG0 (s36q / 系列 :quant 2 :unit (s36u / 个) :mod (s36w / 过去))
                :ARG1 (s36s / and :op1 (s36n / 当代) :op2 (s36l / 未来))
                :degree (s36i / 过于)
                :aspect state)
            :aspect state)))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37e / 观看-01
        :ARG0 (s37v / individual-person
            :name (s37n1 / name :op1 "雷娜"))
        :ARG1 (s37d / 电影
            :quant (s37q / 一些)
            :mod (s37g / 怪兽)
            :mod (s37j / 旧时)
            :ARG0-of (s37f / 包括-01
                :ARG1 (s37w / work-of-art
                    :name (s37n2 / name :op1 "科学" :op2 "怪人")
                    :ARG1-of (s37h / 上映-01
                        :temporal (s37y / date-entity :year 1931)
                        :aspect performance))
                :aspect state))
        :manner (s37t / 特意)
        :reason (s37x / thing :refer-person 3rd :refer-number singular)
        :aspect performance)
    :op2 (s37j2 / 令-01
        :ARG0 (s37p / thing :refer-person 3rd :refer-number singular)
        :ARG1 s37v
        :ARG2 (s37k / 为-02
            :ARG0 s37v
            :ARG1 (s37b / 时代背景
                :possessor (s37z / 集 :mod (s37m / 这))
                :ARG1-of (s37i / identity-91
                    :ARG2 (s37s / 大萧条)))
            :temporal (s37c / 最终)
            :aspect performance)
        :mod (s37o / 也)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38e / exist-91
    :ARG1 (s38a / and
        :op1 (s38c / 稿
            :ord (s38o / ordinal-entity :value 1)
            :possessor (s38z / 集 :mod (s38m / 这)))
        :op2 (s38d / 剧本 :mod (s38f / 最终)))
    :ARG2 (s38x / 出入 :quant (s38q / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39x / implicit-argument
    :example (s39u / but-91
        :ARG1 (s39e / 打算-01
            :ARG0 (s39v / individual-person
                :name (s39n1 / name :op1 "雷娜"))
            :ARG1 (s39f / 设-01
                :ARG0 s39v
                :ARG1 (s39b / 背景)
                :ARG2 (s39c / 内 :op1 (s39d / 酒吧))
                :aspect performance)
            :temporal (s39t / 起初)
            :aspect state)
        :ARG2 (s39r / have-reason-91
            :ARG1 (s39k / 改-01
                :ARG0 s39v
                :ARG1 s39b
                :ARG2 (s39o / human-settlement
                    :name (s39n2 / name :op1 "胡佛" :op2 "村"))
                :temporal (s39y / 最终)
                :aspect performance)
            :ARG2 (s39h / 认为-01
                :ARG0 (s39p / individual-person
                    :name (s39n3 / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯")
                    :ARG1-of (s39i / identity-91
                        :ARG2 (s39a / and
                            :op1 (s39q / 人
                                :mod (s39m / 执行)
                                :ARG0-of (s39z / 制作-01 :aspect state))
                            :op2 (s39w / 编剧 :mod (s39l / 总)))))
                :ARG1 (s39j / 相符-01
                    :ARG0 (s39s / 风格
                        :possessor (s39g / 爵士乐
                            :ARG1-of (s39n / 播出-01
                                :place s39d
                                :aspect performance)))
                    :ARG1 (s39t2 / 剧情)
                    :polarity -
                    :aspect state)
                :aspect state))))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40i / implicit-predicate)
    :op2 (s40e / 删除-01
        :ARG1 (s40q / 情节
            :ARG1-of (s40g / identity-91
                :ARG2 (s40f / 发现-01
                    :ARG0 (s40l / individual-person
                        :name (s40n1 / name :op1 "塔罗" :op2 "拉"))
                    :ARG1 (s40c / 笼子 :quant 1 :unit (s40u / 个)
                        :ARG1-of (s40h / 装满-01
                            :ARG2 (s40p / 品
                                :ARG1-of (s40j / 失败-01
                                    :ARG0 (s40k / 实验
                                        :topic (s40m / 改造-01
                                            :ARG2 (s40r / 人
                                                :mod (s40d / ethnic-group
                                                    :name (s40n2 / name :op1 "戴" :op2 "立克"))))))))
                        )
                    :place (s40b / building
                        :name (s40n3 / name :op1 "帝国大厦"))
                    :aspect performance)))
        :mod (s40y / 也)
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41e / 取景-01
        :ARG0 (s41r / 镜头
            :quant (s41q / 大部份)
            :part-of (s41z / 集 :mod (s41m / 这)))
        :ARG1 (s41c / city
            :name (s41n1 / name :op1 "纽约"))
        :mod (s41y / 都)
        :aspect performance)
    :op2 (s41f / 包括-01
        :ARG0 s41c
        :ARG1 (s41h / and
            :op1 (s41p / park
                :name (s41n2 / name :op1 "中央公园"))
            :op2 (s41b / building
                :name (s41n3 / name :op1 "帝国大厦"))
            :op3 (s41s / work-of-art
                :name (s41n4 / name :op1 "自由" :op2 "神像")))
        :aspect state))

# ::snt 42
# sentence level graph:
(s42u / but-91
    :ARG1 (s42e / 众多-01
        :ARG0 (s42d / 地点
            :place-of (s42h / 拍摄-01 :aspect performance))
        :aspect state)
    :ARG2 (s42f / 完成-01
        :ARG0 (s42p / individual-person
            :name (s42n1 / name :op1 "占士" :op2 "·" :op3 "史唐")
            :ARG1-of (s42i / identity-91
                :ARG2 (s42g / 导演)))
        :ARG1 (s42k / 拍摄-01
            :ARG1 (s42j / 外景 :quant (s42q / 所有))
            :aspect performance)
        :duration (s42t / temporal-quantity :quant 3 :unit (s42v / 天))
        :mod (s42y / 只)
        :mod (s42m / 就)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43e / 取景-01
        :ARG0 (s43r / 其余 :part (s43k / 镜头))
        :ARG1 (s43c / country
            :name (s43n1 / name :op1 "英国"))
        :mod (s43x / 则)
        :aspect performance)
    :op2 (s43f / 充当-01
        :ARG0 (s43p / park
            :name (s43n2 / name :op1 "布特" :op2 "公园")
            :place (s43d / city
                :name (s43n3 / name :op1 "卡迪夫")))
        :ARG2 (s43o / human-settlement
            :name (s43n4 / name :op1 "胡佛" :op2 "村"))
        :aspect state)
    :op3 (s43h / 拍摄-01
        :ARG1 (s43t / 剧院)
        :place (s43l / city
            :name (s43n5 / name :op1 "朗" :op2 "达喀尔" :op3 "嫩" :op4 "塔夫"))
        :aspect performance))

# ::snt 44
# sentence level graph:
(s44u / but-91
    :ARG1 (s44e / 拍摄-01
        :ARG1 (s44z / 集 :mod (s44m / 这))
        :place (s44c / country
            :name (s44n1 / name :op1 "美国"))
        :manner (s44s / 实景)
        :aspect performance)
    :ARG2 (s44f / 修改-01
        :ARG1 (s44d / 距离
            :place (s44b / 之间 :op1 (s44l / 地标 :quant (s44q / 一些))))
        :reason (s44h / 考虑-01
            :ARG1 (s44j / 需要-02
                :ARG0 (s44k / 剧情)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 45
# sentence level graph:
(s45x / implicit-argument
    :example (s45r / have-reason-91
        :ARG1 (s45h / identity-91
            :ARG1 (s45s / 设定 :mod (s45m / 这))
            :ARG2 (s45w / 错)
            :aspect state)
        :ARG2 (s45a / and
            :op1 (s45e / 看到-01
                :ARG0 (s45i / implicit-argument)
                :ARG1 (s45f / 正面
                    :part-of (s45b / building
                        :name (s45n1 / name :op1 "帝国大厦")))
                :place (s45o / human-settlement
                    :name (s45n2 / name :op1 "胡佛" :op2 "村"))
                :manner (s45c / 清楚)
                :topic (s45t / 剧中)
                :aspect performance)
            :op2 (s45j / identity-91
                :ARG1 (s45d / 距离
                    :part (s45k / and
                        :op1 (s45p / park
                            :name (s45n3 / name :op1 "中央公园"))
                        :op2 (s45z / 大厦 :mod (s45y / 这))))
                :ARG2 (s45q / 左右
                    :op1 (s45u / distance-quantity :quant 2 :unit (s45v / 公里)))
                :mod (s45g / 事实上)
                :aspect state))))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46i / implicit-predicate)
    :op2 (s46u / but-91
        :ARG1 (s46e / 有限-01
            :ARG0 (s46d / 距离
                :part (s46c / and
                    :op1 (s46p / work-of-art
                        :name (s46n1 / name :op1 "自由" :op2 "神像"))
                    :op2 (s46b / building
                        :name (s46n2 / name :op1 "帝国大厦")))
                :topic (s46t / 剧中))
            :degree (s46y / 相当)
            :aspect state)
        :ARG2 (s46f / identity-91
            :ARG1 (s46g / 距离 :part (s46h / 两者))
            :ARG2 (s46q / distance-quantity :quant 8 :unit (s46v / 公里))
            :mod (s46m / 事实上)
            :aspect state)))

# ::snt 47
# sentence level graph:
(s47e / 遇到-01
    :ARG0 (s47p / 过程
        :topic (s47t / 拍摄-01 :aspect performance)
        :part-of (s47z / 集 :mod (s47m / 这)))
    :ARG1 (s47o / 障碍 :quant (s47q / 一些))
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48e / identity-91
        :ARG1 (s48i / implicit-argument)
        :ARG2 (s48p / 问题 :topic (s48j / 经费))
        :ord (s48o / 首先)
        :aspect state)
    :op2 (s48u / but-91
        :ARG1 (s48f / 打算-01
            :ARG0 (s48v / individual-person
                :name (s48n1 / name :op1 "雷娜"))
            :ARG1 (s48h / 停泊-01
                :ARG0 (s48s / ship
                    :name (s48n2 / name :op1 "TARDIS"))
                :ARG1 (s48w / 屋顶
                    :part-of (s48t / 剧院
                        :name (s48n3 / name :op1 "百老汇")))
                :aspect performance)
            :temporal (s48y / 原先)
            :aspect state)
        :ARG2 (s48j2 / 改-01
            :ARG0 s48v
            :ARG1 (s48k / 地点)
            :ARG2 (s48l / 之下 :op1 (s48z / work-of-art
                :name (s48n4 / name :op1 "自由" :op2 "神像")))
            :reason (s48m / 考虑-01
                :ARG1 (s48x / 有限-01
                    :ARG0 (s48q / 资金)
                    :aspect state)
                :aspect state)
            :mod (s48r / 只)
            :aspect performance)))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i / implicit-predicate)
    :op2 (s49e / identity-91
        :ARG1 (s49j / implicit-argument)
        :ARG2 (s49p / 问题 :topic (s49q / 道具))
        :aspect state)
    :op3 (s49f / 发现-01
        :ARG0 (s49g / 剧组)
        :ARG1 (s49h / 准备-01
            :ARG0 s49g
            :ARG1 (s49s / 手套
                :possessor (s49k / individual-person
                    :name (s49n1 / name :op1 "格拉斯"))
                :mod (s49t / 特制))
            :polarity -
            :aspect performance)
        :temporal (s49u / 直到
            :op1 (s49v / 前 :op1 (s49w / 拍摄-01 :aspect performance)))
        :mod (s49m / 才)
        :aspect performance))

# ::snt 50
# sentence level graph:
(s50e / 要求-02
    :ARG0 (s50g / 剧组)
    :ARG1 (s50r / 演员)
    :ARG2 (s50f / 戴上-01
        :ARG0 s50r
        :ARG1 (s50s / 手套
            :material (s50m / 皮)
            :purpose (s50p / 烧焊-01 :aspect activity))
        :aspect performance)
    :purpose (s50h / 解决-01
        :ARG0 s50g
        :ARG1 (s50q / 问题 :mod (s50z / 这))
        :aspect performance)
    :mod (s50y / 只)
    :aspect performance)

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51e / identity-91
        :ARG1 (s51i / implicit-argument)
        :ARG2 (s51p / 难题 :topic (s51q / 拍摄-01 :aspect performance))
        :mod (s51m / 还)
        :aspect state)
    :op2 (s51r / have-reason-91
        :ARG1 (s51f / 延迟-01
            :ARG0 (s51s / 幕 :quant 1
                :part-of (s51c / park
                    :name (s51n1 / name :op1 "中央公园")))
            :mod (s51u / 被迫)
            :mod (s51v / 就)
            :aspect performance)
        :ARG2 (s51h / 不足-01
            :ARG0 (s51l / 光线)
            :aspect state)))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52e / 播放-01
        :ARG0 (s52b / company
            :name (s52n1 / name :op1 "BBC" :op2 "One"))
        :ARG1 (s52s / show
            :name (s52n2 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :temporal (s52d / date-entity :year 2007 :month 4 :day 28)
        :ord (s52o / ordinal-entity :value 1)
        :aspect performance)
    :op2 (s52f / 吸引-01
        :ARG0 (s52z / 集 :mod (s52m / 这))
        :ARG1 (s52r / 人 :quant 6970000
            :ARG0-of (s52k / 收看-01 :aspect performance))
        :mod (s52g / 共)
        :aspect performance)
    :op3 (s52h / 名列-01
        :ARG0 s52z
        :ARG1 (s52p / 榜
            :ord (s52q / ordinal-entity :value 7)
            :mod (s52t / 收视排行)
            :part-of (s52w / 星期 :mod (s52y / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53e / identity-91
        :ARG1 (s53g / 得分-00
            :ARG0 (s53z / 集 :mod (s53m / 这))
            :topic (s53i / 指数 :mod (s53j / 欣赏))
            :aspect state)
        :ARG2 (s53s / score-entity :value 85 :unit (s53u / 分))
        :aspect state)
    :op2 (s53f / 满意-01
        :ARG0 (s53r / 人
            :ARG0-of (s53k / 评-01 :ARG1 (s53y / 影) :aspect habitual))
        :ARG1 (s53z2 / 集 :mod (s53m2 / 这))
        :mod (s53d / 大致)
        :aspect state))

# ::snt 54
# sentence level graph:
(s54u / but-91
    :ARG1 (s54a / and
        :op1 (s54e / 给-01
            :ARG0 (s54p / individual-person
                :name (s54n1 / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科")
                :ARG1-of (s54o / have-org-role-91
                    :ARG2 (s54m / magazine
                        :name (s54n2 / name :op1 "《" :op2 "IGN" :op3 "》"))))
            :ARG1 (s54z / 集 :mod (s54y / 这))
            :ARG2 (s54s / score-on-scale-91
                :ARG1 6.7
                :ARG3 10
                :mod (s54b / 不过不失))
            :aspect performance)
        :op2 (s54f / 欣赏-01
            :ARG0 s54p
            :ARG1 (s54c / and
                :op1 (s54d / 反应
                    :mod (s54g / 化学)
                    :possessor (s54h / and
                        :op1 (s54q / individual-person
                            :name (s54n3 / name :op1 "田纳特"))
                        :op2 (s54r / individual-person
                            :name (s54n4 / name :op1 "阿吉曼"))))
                :op2 (s54i / 化妆 :possessor (s54j / 奴隶 :mod (s54k / 猪)))
                :op3 (s54l / 人性化
                    :possessor (s54v / ethnic-group
                        :name (s54n5 / name :op1 "戴" :op2 "立克"))))
            :aspect state))
    :ARG2 (s54w / and
        :op1 (s54x / 直言-01
            :ARG0 s54p
            :ARG1 (s54t / exist-91
                :ARG1 s54z
                :ARG2 (s54aa / 地方 :quant (s54ab / 太多) :mod (s54ac / 不合理))
                :quote s54x
                :aspect state)
            :temporal (s54ad / 同时)
            :aspect performance)
        :op2 (s54ae / 令-01
            :ARG0 (s54af / thing :refer-person 3rd :refer-number singular)
            :ARG1 s54z
            :ARG2 (s54ag / 打-01
                :ARG1 (s54ah / 折扣 :mod (s54ai / 大))
                :aspect performance)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55u / but-91
    :ARG1 (s55a / and
        :op1 (s55e / 给-01
            :ARG0 (s55p / individual-person
                :name (s55n1 / name :op1 "阿拉斯" :op2 "代尔")
                :ARG1-of (s55o / have-org-role-91
                    :ARG2 (s55m / newspaper
                        :name (s55n2 / name :op1 "《" :op2 "影音" :op3 "俱乐部" :op4 "》")
                        :mod (s55k / 娱乐))))
            :ARG1 (s55z / 集 :mod (s55y / 这))
            :ARG2 (s55b / 评分 :mod (s55c / B))
            :aspect performance)
        :op2 (s55f / 赞扬-01
            :ARG0 s55p
            :ARG1 (s55d / and
                :op1 (s55g / 作用
                    :ARG1-of (s55h / 起到-01
                        :ARG0 (s55q / individual-person
                            :name (s55n3 / name :op1 "琼斯"))
                        :topic (s55i / 剧中)
                        :aspect performance))
                :op2 (s55j / 演出 :possessor (s55l / 配角 :refer-number plural)))
            :aspect performance))
    :ARG2 (s55v / and
        :op1 (s55w / 表示-01
            :ARG0 s55p
            :ARG1 (s55x / 不解-01
                :ARG0 s55p
                :ARG1 (s55r / 变成-01
                    :ARG0 (s55s / ethnic-group
                        :name (s55n4 / name :op1 "戴" :op2 "立克"))
                    :ARG1 (s55t / 人 :refer-number plural)
                    :ARG2 (s55aa / 奴隶 :mod (s55ab / 猪))
                    :reason (s55ac / umr-unknown)
                    :quote s55w
                    :aspect performance)
                :aspect state)
            :temporal (s55ad / 同时)
            :aspect performance)
        :op2 (s55ae / 认为-01
            :ARG0 s55p
            :ARG1 (s55af / have-reason-91
                :ARG1 (s55ag / 成为-01
                    :ARG0 (s55ah / individual-person
                        :name (s55n5 / name :op1 "罗所门")
                        :ARG1-of (s55ai / identity-91 :ARG2 (s55aj / 黑人)))
                    :ARG1 (s55ak / 领袖
                        :part-of (s55al / human-settlement
                            :name (s55n6 / name :op1 "胡佛" :op2 "村")))
                    :quote s55ae
                    :aspect performance)
                :ARG2 (s55am / 严重-01
                    :ARG0 (s55an / 种族歧视)
                    :place (s55ao / city
                        :name (s55n7 / name :op1 "纽约")
                        :temporal (s55ap / date-entity :era 1930))
                    :quote s55ae
                    :aspect state))
            :aspect state)))

# ::snt 56
# sentence level graph:
(s56u / but-91
    :ARG1 (s56e / 喜欢-01
        :ARG0 (s56p / individual-person
            :name (s56n1 / name :op1 "尼克" :op2 "·" :op3 "里昂斯")
            :ARG1-of (s56o / have-org-role-91
                :ARG2 (s56m / magazine
                    :name (s56n2 / name :op1 "《" :op2 "DVD" :op3 "Talk" :op4 "》"))))
        :ARG1 (s56d / 人
            :mod (s56c / ethnic-group
                :name (s56n3 / name :op1 "戴" :op2 "立克")))
        :aspect state)
    :ARG2 (s56a / and
        :op1 (s56f / 指-02
            :ARG0 s56p
            :ARG1 (s56h / 为主-01
                :ARG0 (s56z / 集 :mod (s56y / 这))
                :ARG1 (s56b / and :op1 (s56q / 杀戮) :op2 (s56r / 逃跑))
                :quote s56f
                :aspect state)
            :mod (s56x / 也)
            :aspect performance)
        :op2 (s56j / 令-01
            :ARG1 (s56k / 人)
            :ARG2 (s56l / 觉得-01
                :ARG0 s56k
                :ARG1 (s56n / 沉闷-01 :ARG0 s56z :aspect state)
                :aspect state)
            :aspect performance)))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57e / 认为-01
        :ARG0 (s57w / 者
            :ARG0-of (s57x / 写-01
                :ARG1 (s57b / book
                    :name (s57n1 / name :op1 "《" :op2 "谁" :op3 "是" :op4 "博士" :op5 "》" :op6 "（" :op7 "Who" :op8 "Is" :op9 "the" :op10 "Doctor"))
                :aspect performance))
        :ARG1 (s57h / identity-91
            :ARG1 (s57f / 加入-01
                :ARG0 (s57d / 演员
                    :mod (s57c / country
                        :name (s57n2 / name :op1 "美国"))
                    :example (s57g / and
                        :op1 (s57p / individual-person
                            :name (s57n3 / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲"))
                        :op2 (s57q / individual-person
                            :name (s57n4 / name :op1 "赖安" :op2 "·" :op3 "卡恩斯"))
                        :op3 (s57r / 等)))
                :quote s57e
                :aspect performance)
            :ARG2 (s57s / 事 :quant 1 :unit (s57t / 件)
                :ARG0-of (s57u / 有趣-01 :aspect state))
            :quote s57e
            :aspect state)
        :aspect state)
    :op2 (s57j / 赞许-01
        :ARG0 s57w
        :mod (s57k / 又)
        :aspect state))

# ::snt 58
# sentence level graph:
(s58u / but-91
    :ARG1 (s58e / 欣赏-01
        :ARG0 (s58w / 者)
        :ARG1 (s58a / and
            :op1 (s58f / 试图-01
                :ARG0 (s58d / ethnic-group
                    :name (s58n1 / name :op1 "戴" :op2 "立克"))
                :ARG1 (s58g / 改造-01
                    :ARG0 s58d
                    :ARG1 (s58r / 人类)
                    :aspect performance)
                :aspect state)
            :op2 (s58h / 设-01
                :ARG1 (s58b / 背景)
                :ARG2 (s58c / city
                    :name (s58n2 / name :op1 "纽约市")
                    :mod (s58s / 大萧条))
                :aspect performance))
        :mod (s58y / 还)
        :aspect state)
    :ARG2 (s58j / 认为-01
        :ARG0 (s58p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s58o / have-reason-91
            :ARG1 (s58m / 不足-01
                :ARG0 (s58q / 深度 :possessor (s58t / 故事))
                :quote s58j
                :aspect state)
            :ARG2 (s58k / 发挥-01
                :ARG0 (s58v / individual-person
                    :name (s58n3 / name :op1 "雷娜"))
                :ARG1 (s58x / 点 :quant 2 :mod (s58z / 这))
                :manner (s58aa / 好好)
                :polarity -
                :quote s58j
                :aspect performance))
        :aspect state))

# ::snt 59
# sentence level graph:
(s59e / 满意-01
    :ARG0 (s59p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s59z / 集 :mod (s59m / 这))
    :polarity -
    :degree (s59d / 太)
    :mod (s59t / 总括)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1p)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s3j)
               (s3j :overlap s3k)
               (s3k :overlap s3t)
               (s3t :overlap s3g)
               (document-creation-time :before s3x)
               (s3x :overlap s3m)
               (document-creation-time :before s4x)
               (document-creation-time :overlap s4w)
               (document-creation-time :before s5t)
               (s5t :after s5c)
               (s5c :overlap s5j)
               (s5j :overlap s5l)
               (s5d :overlap s5c)
               (document-creation-time :before s5d)
               (s5c :after s6c)
               (document-creation-time :before s6c)
               (s6c :after s7f)
               (s7f :before s7c)
               (s7f :overlap s7y)
               (s7f :after s7h)
               (document-creation-time :before s7f)
               (s7f :after s8g)
               (s8g :overlap s8x)
               (s8g :after s8h)
               (s8g :after s9e)
               (s9e :after s9t)
               (s9e :after s10s)
               (s10s :overlap s10f)
               (s10f :before s10c)
               (s10s :overlap s10r2)
               (s10s :overlap s10y)
               (s10s :overlap s10j)
               (s10s :overlap s10t)
               (s10s :overlap s10u)
               (s10s :after s11e)
               (s11e :overlap s11h)
               (s11e :after s12t)
               (s12t :after s12l)
               (s12l :overlap s12x)
               (s12x :overlap s12e)
               (s12t :after s13e)
               (s13e :overlap s13f)
               (s13e :before s13h)
               (s13e :after s13r)
               (s13r :overlap s13c)
               (s13r :after s14k)
               (s14k :after s14e)
               (s14e :after s15j)
               (s15j :overlap s15y)
               (s15j :after s15e)
               (s15e :overlap s15f)
               (s15e :overlap s15k)
               (s15e :after s16t)
               (s16t :after s16x)
               (s16x :overlap s16e)
               (s16e :overlap s16l)
               (s16l :overlap s16c)
               (s16x :after s17j)
               (s17j :overlap s17h)
               (s17h :overlap s17n)
               (s17h :overlap s17e)
               (s17e :after s17f)
               (s17f :before s17k)
               (s17j :after s18e)
               (s18e :overlap s18f)
               (s18f :after s18h)
               (s18h :overlap s18j)
               (s18h :after s19e)
               (s19e :after s19f)
               (s19f :overlap s19k)
               (s19f :overlap s19l)
               (s19f :after s19h)
               (s19h :after s19j)
               (s19e :after s20e)
               (s20e :after s21e)
               (s21e :after s21f)
               (s21f :after s22e)
               (s22e :after s22f)
               (s22f :overlap s22h)
               (s22f :after s22j)
               (s22j :after s22k)
               (s22e :after s23e)
               (s23e :overlap s23f)
               (s23e :after s23h)
               (s23h :overlap s23j)
               (s23h :after s24e)
               (s24e :after s24f)
               (s24f :overlap s24h)
               (s24f :after s25e)
               (s25e :overlap s25f)
               (s25e :after s25h)
               (s25h :overlap s25j)
               (s25j :overlap s25k)
               (s25h :after s26e)
               (s26e :overlap s26f)
               (s26h :before s26e)
               (s26e :after s26j)
               (s26j :after s27e)
               (s27e :overlap s27f)
               (s27e :after s27h)
               (s27h :overlap s27j)
               (s27k :before s27e)
               (document-creation-time :before s28e)
               (s28e :overlap s28f)
               (s28f :overlap s28h)
               (s28e :before s28j)
               (s28e :before s28k)
               (s27h :after s29e)
               (s29e :after s29f)
               (s29f :after s29g)
               (s29g :overlap s29j)
               (s29g :after s30e)
               (s30e :after s30f)
               (s30f :after s30h)
               (s30h :after s30j)
               (document-creation-time :overlap s31i)
               (s31i :overlap s31e)
               (document-creation-time :before s31e)
               (document-creation-time :overlap s31k)
               (document-creation-time :before s32e)
               (s32e :overlap s32f)
               (document-creation-time :overlap s33i)
               (document-creation-time :before s33d)
               (s33d :overlap s33e)
               (document-creation-time :overlap s33h)
               (document-creation-time :before s34e)
               (s34e :overlap s34c)
               (s34e :overlap s34f)
               (s34e :after s34h)
               (s34h :overlap s34j)
               (s34h :overlap s34k)
               (s34k :overlap s34m)
               (document-creation-time :before s35e)
               (s35e :after s35f)
               (s35f :after s35h)
               (s35h :overlap s35q)
               (document-creation-time :before s36e)
               (s36e :overlap s36f)
               (s36e :overlap s36k)
               (s36k :overlap s36h)
               (s36h :overlap s36j)
               (s36k :overlap s36m2)
               (s36m2 :overlap s36p)
               (document-creation-time :before s37e)
               (s37e :overlap s37f)
               (s37y :before s37e)
               (s37h :overlap s37y)
               (s37e :after s37j2)
               (s37j2 :overlap s37k)
               (document-creation-time :before s38e)
               (document-creation-time :before s39e)
               (s39e :overlap s39f)
               (s39e :after s39k)
               (s39k :after s39h)
               (s39h :overlap s39j)
               (s39h :overlap s39n)
               (document-creation-time :before s40e)
               (s40e :after s40f)
               (document-creation-time :before s41e)
               (s41e :overlap s41f)
               (document-creation-time :before s42f)
               (s42f :overlap s42k)
               (document-creation-time :overlap s42e)
               (s42e :overlap s42h)
               (document-creation-time :before s43e)
               (s43e :overlap s43f)
               (s43e :overlap s43h)
               (document-creation-time :before s44e)
               (s44e :overlap s44f)
               (s44f :overlap s44h)
               (s44h :overlap s44j)
               (document-creation-time :overlap s45h)
               (s45h :overlap s45e)
               (s45h :overlap s45j)
               (document-creation-time :overlap s46e)
               (s46e :overlap s46f)
               (document-creation-time :before s47e)
               (s47e :overlap s47t)
               (document-creation-time :before s48e)
               (s48e :overlap s48f)
               (s48f :overlap s48h)
               (s48f :after s48j2)
               (s48j2 :overlap s48m)
               (s48m :overlap s48x)
               (s48e :after s49e)
               (s49e :after s49f)
               (s49f :overlap s49h)
               (s49f :overlap s49w)
               (s49f :after s50e)
               (s50e :overlap s50f)
               (s50e :overlap s50h)
               (s50e :after s51e)
               (s51e :overlap s51f)
               (s51f :overlap s51h)
               (document-creation-time :before s52d)
               (s52d :overlap s52e)
               (document-creation-time :before s52f)
               (document-creation-time :overlap s52h)
               (document-creation-time :overlap s53e)
               (document-creation-time :overlap s53f)
               (document-creation-time :before s54e)
               (s54e :overlap s54f)
               (s54e :overlap s54x)
               (s54x :overlap s54t)
               (s54x :overlap s54ae)
               (s54ae :overlap s54ag)
               (document-creation-time :before s55e)
               (s55e :overlap s55f)
               (s55e :overlap s55w)
               (s55w :overlap s55x)
               (s55x :overlap s55r)
               (s55e :overlap s55ae)
               (s55ae :overlap s55ag)
               (s55ae :overlap s55am)
               (document-creation-time :before s56e)
               (s56e :overlap s56f)
               (s56f :overlap s56h)
               (s56f :overlap s56j)
               (s56j :overlap s56l)
               (s56l :overlap s56n)
               (document-creation-time :before s57e)
               (s57e :overlap s57h)
               (s57h :overlap s57f)
               (s57e :overlap s57u)
               (s57e :overlap s57j)
               (document-creation-time :before s58e)
               (s58e :overlap s58f)
               (s58f :overlap s58g)
               (s58e :overlap s58h)
               (s58e :overlap s58j)
               (s58j :overlap s58m)
               (s58j :overlap s58k)
               (document-creation-time :before s59e))
    :modal ((root :modal author)
            (author :full-affirmative s1p)
            (author :full-affirmative s1i)
            (author :full-affirmative s2e)
            (author :full-affirmative s2y)
            (author :full-affirmative s2z)
            (author :full-affirmative s2c)
            (author :full-affirmative s3j)
            (author :full-affirmative s3k)
            (author :full-affirmative s3t)
            (author :full-affirmative s3g)
            (author :full-affirmative s3x)
            (author :full-affirmative s3m)
            (author :full-affirmative s4x)
            (author :full-affirmative s4s)
            (author :full-affirmative s4w)
            (author :full-affirmative s5t)
            (author :full-affirmative s5c)
            (author :full-affirmative s5j)
            (author :full-affirmative s5l)
            (author :full-affirmative s6c)
            (author :full-affirmative s7f)
            (author :full-affirmative s7y)
            (author :full-affirmative s7h)
            (author :full-affirmative s7c)
            (author :full-affirmative s8g)
            (author :full-affirmative s8x)
            (author :full-affirmative s8h)
            (author :full-affirmative s9e)
            (author :full-affirmative s9t)
            (author :full-affirmative s10g)
            (author :full-affirmative s10s)
            (s10g :full-affirmative s10f)
            (s10g :full-affirmative s10c)
            (s10g :full-affirmative s10r2)
            (s10g :full-affirmative s10y)
            (s10g :full-affirmative s10j)
            (s10g :full-affirmative s10t)
            (s10g :full-affirmative s10u)
            (author :full-affirmative s11e)
            (s11e :unspecified s11h)
            (author :full-affirmative s12t)
            (author :full-affirmative s12l)
            (s12l :unspecified s12x)
            (s12x :unspecified s12e)
            (author :full-affirmative s13q)
            (author :full-affirmative s13e)
            (s13q :full-affirmative s13f)
            (author :full-affirmative s13h)
            (author :full-affirmative s13r)
            (author :neutral-affirmative s13c)
            (author :full-affirmative s13t)
            (author :full-affirmative s14k)
            (author :full-affirmative s14e)
            (author :full-affirmative s15j)
            (author :full-affirmative s15y)
            (author :full-affirmative s15g)
            (author :full-affirmative s15e)
            (s15g :full-affirmative s15f)
            (s15g :full-affirmative s15k)
            (author :full-affirmative s16t)
            (author :full-affirmative s16x)
            (s16x :unspecified s16e)
            (s16x :unspecified s16l)
            (s16x :unspecified s16c)
            (author :full-affirmative s16s)
            (author :full-affirmative s17g)
            (author :full-affirmative s17j)
            (s17g :full-affirmative s17e)
            (s17g :full-affirmative s17f)
            (s17g :full-affirmative s17n)
            (s17f :unspecified s17k)
            (author :full-affirmative s18e)
            (author :full-affirmative s18f)
            (author :full-affirmative s18h)
            (author :full-affirmative s18j)
            (author :full-affirmative s19e)
            (author :full-affirmative s19f)
            (author :full-affirmative s19k)
            (author :full-affirmative s19l)
            (author :full-affirmative s19h)
            (author :full-affirmative s19j)
            (author :full-affirmative s20e)
            (author :full-affirmative s21e)
            (author :full-affirmative s21f)
            (author :full-affirmative s22e)
            (author :full-affirmative s22f)
            (author :full-affirmative s22h)
            (author :full-affirmative s22j)
            (author :full-negative s22k)
            (author :full-affirmative s23e)
            (author :full-affirmative s23f)
            (author :full-affirmative s23h)
            (author :full-affirmative s23j)
            (author :full-affirmative s24e)
            (author :full-affirmative s24f)
            (author :full-affirmative s24h)
            (author :full-affirmative s25e)
            (s25e :full-affirmative s25f)
            (author :full-affirmative s25h)
            (s25h :unspecified s25j)
            (author :full-affirmative s25k)
            (author :full-affirmative s26e)
            (author :full-affirmative s26f)
            (author :full-affirmative s26h)
            (author :full-affirmative s26j)
            (author :full-affirmative s27e)
            (s27e :unspecified s27f)
            (author :full-affirmative s27k)
            (author :full-affirmative s27h)
            (author :full-negative s27j)
            (author :full-affirmative s28e)
            (author :full-affirmative s28f)
            (s28f :unspecified s28h)
            (author :full-affirmative s28j)
            (author :full-affirmative s28k)
            (author :full-affirmative s29e)
            (author :full-affirmative s29f)
            (author :full-affirmative s29g)
            (s29g :unspecified s29j)
            (author :full-affirmative s29k)
            (author :full-affirmative s30e)
            (author :full-affirmative s30f)
            (author :full-affirmative s30h)
            (author :full-affirmative s30j)
            (author :full-affirmative s31i)
            (author :full-affirmative s31e)
            (author :full-affirmative s31k)
            (author :full-affirmative s32e)
            (author :full-affirmative s32f)
            (author :full-affirmative s33i)
            (author :full-affirmative s33e)
            (author :full-affirmative s33h)
            (author :full-affirmative s33w)
            (author :full-affirmative s34e)
            (author :full-affirmative s34l)
            (author :full-affirmative s34h)
            (author :full-affirmative s34q)
            (s34l :full-affirmative s34f)
            (s34q :full-affirmative s34j)
            (author :full-affirmative s34c)
            (author :full-affirmative s34k)
            (author :full-affirmative s34m)
            (author :full-affirmative s35e)
            (author :full-affirmative s35f)
            (author :full-affirmative s35h)
            (author :full-affirmative s35q)
            (author :full-affirmative s36e)
            (author :full-affirmative s36f)
            (author :full-affirmative s36g)
            (author :full-affirmative s36k)
            (author :full-affirmative s36h)
            (s36g :full-affirmative s36m2)
            (s36g :full-affirmative s36j)
            (author :full-affirmative s36p)
            (author :full-affirmative s37e)
            (author :full-affirmative s37f)
            (author :full-affirmative s37h)
            (author :full-affirmative s37j2)
            (author :full-affirmative s37k)
            (author :full-affirmative s38e)
            (author :full-affirmative s39e)
            (s39e :unspecified s39f)
            (author :full-affirmative s39k)
            (author :full-affirmative s39p)
            (author :full-affirmative s39h)
            (s39p :full-affirmative s39j)
            (author :full-affirmative s39n)
            (author :full-affirmative s39z)
            (author :full-affirmative s40e)
            (author :full-affirmative s40f)
            (author :full-affirmative s40h)
            (author :full-affirmative s40j)
            (author :full-affirmative s40m)
            (author :full-affirmative s41e)
            (author :full-affirmative s41f)
            (author :full-affirmative s42e)
            (author :full-affirmative s42h)
            (author :full-affirmative s42f)
            (author :full-affirmative s42k)
            (author :full-affirmative s43e)
            (author :full-affirmative s43f)
            (author :full-affirmative s43h)
            (author :full-affirmative s44e)
            (author :full-affirmative s44f)
            (author :full-affirmative s44h)
            (author :full-affirmative s44j)
            (author :neutral-affirmative s45e)
            (author :full-affirmative s45h)
            (author :full-affirmative s45j)
            (author :full-affirmative s46e)
            (author :full-affirmative s46f)
            (author :full-affirmative s47e)
            (author :full-affirmative s47t)
            (author :full-affirmative s48e)
            (author :full-affirmative s48f)
            (author :full-affirmative s48h)
            (author :full-affirmative s48j2)
            (author :full-affirmative s48m)
            (author :full-affirmative s48x)
            (author :full-affirmative s49e)
            (author :full-affirmative s49f)
            (author :full-negative s49h)
            (author :full-affirmative s49w)
            (author :full-affirmative s50e)
            (s50e :unspecified s50f)
            (s50e :unspecified s50h)
            (author :full-affirmative s50p)
            (author :full-affirmative s51e)
            (author :full-affirmative s51q)
            (author :full-affirmative s51f)
            (author :full-affirmative s51h)
            (author :full-affirmative s52e)
            (author :full-affirmative s52f)
            (author :full-affirmative s52k)
            (author :full-affirmative s52h)
            (author :full-affirmative s53e)
            (author :full-affirmative s53f)
            (author :full-affirmative s53k)
            (author :full-affirmative s54e)
            (author :full-affirmative s54p)
            (author :full-affirmative s54f)
            (author :full-affirmative s54x)
            (s54p :full-affirmative s54t)
            (author :full-affirmative s54ae)
            (author :full-affirmative s54ag)
            (author :full-affirmative s55e)
            (author :full-affirmative s55f)
            (author :full-affirmative s55h)
            (author :full-affirmative s55w)
            (author :full-affirmative s55p)
            (s55p :full-affirmative s55x)
            (s55p :full-affirmative s55r)
            (author :full-affirmative s55ae)
            (s55p :full-affirmative s55am)
            (s55p :neutral-negative s55ag)
            (author :full-affirmative s56e)
            (author :full-affirmative s56f)
            (author :full-affirmative s56p)
            (s56p :full-affirmative s56h)
            (author :full-affirmative s56j)
            (author :full-affirmative s56l)
            (author :full-affirmative s56n)
            (author :full-affirmative s57e)
            (author :full-affirmative s57w)
            (s57w :full-affirmative s57h)
            (s57w :full-affirmative s57f)
            (author :full-affirmative s57x)
            (author :full-affirmative s57u)
            (author :full-affirmative s57j)
            (author :full-affirmative s58e)
            (author :full-affirmative s58f)
            (author :full-affirmative s58g)
            (author :full-affirmative s58h)
            (author :full-affirmative s58j)
            (s58p :full-affirmative s58m)
            (s58p :full-negative s58k)
            (author :full-negative s59e))
    :coref ((s1e :same-entity s3z)
            (s3z :same-entity s4z)
            (s4z :same-entity s31z)
            (s31z :same-entity s33z)
            (s33z :same-entity s35z)
            (s35z :same-entity s36z)
            (s36z :same-entity s37z)
            (s37z :same-entity s38z)
            (s38z :same-entity s41z)
            (s41z :same-entity s44z)
            (s44z :same-entity s47z)
            (s47z :same-entity s52z)
            (s52z :same-entity s53z)
            (s53z :same-entity s53z2)
            (s53z2 :same-entity s54z)
            (s54z :same-entity s55z)
            (s55z :same-entity s56z)
            (s56z :same-entity s59z)
            (s1s :same-entity s33s)
            (s2d :same-entity s3d)
            (s3d :same-entity s7d)
            (s7d :same-entity s10d)
            (s10d :same-entity s13d)
            (s13d :same-entity s14d)
            (s14d :same-entity s19c)
            (s19c :same-entity s23d)
            (s23d :same-entity s25d)
            (s25d :same-entity s26d)
            (s26d :same-entity s27d)
            (s27d :same-entity s29d)
            (s29d :same-entity s31d)
            (s2g :same-entity s9g)
            (s9g :same-entity s10g)
            (s10g :same-entity s14g)
            (s14g :same-entity s15g)
            (s15g :same-entity s16g)
            (s16g :same-entity s17g)
            (s17g :same-entity s18g)
            (s18g :same-entity s19g)
            (s19g :same-entity s20g)
            (s20g :same-entity s26g)
            (s2w :same-entity s5w)
            (s5w :same-entity s7w)
            (s7w :same-entity s12w)
            (s12w :same-entity s13w)
            (s13w :same-entity s14w)
            (s14w :same-entity s16w)
            (s16w :same-entity s22w)
            (s22w :same-entity s23w)
            (s23w :same-entity s24w)
            (s24w :same-entity s25w)
            (s25w :same-entity s26w)
            (s26w :same-entity s27w)
            (s27w :same-entity s28w)
            (s28w :same-entity s30w)
            (s2q :same-entity s5q)
            (s5q :same-entity s13q)
            (s13q :same-entity s21q)
            (s21q :same-entity s23q)
            (s23q :same-entity s30q)
            (s30q :same-entity s34q)
            (s34q :same-entity s55q)
            (s21l :same-entity s25l)
            (s25l :same-entity s34l)
            (s34l :same-entity s40l)
            (s3b :same-entity s5b)
            (s5b :same-entity s14b)
            (s14b :same-entity s17b)
            (s17b :same-entity s33b)
            (s33b :same-entity s40b)
            (s40b :same-entity s41b)
            (s41b :same-entity s45b)
            (s13o :same-entity s21o)
            (s21o :same-entity s39o)
            (s39o :same-entity s43o)
            (s43o :same-entity s45o)
            (s45o :same-entity s55al)
            (s37v :same-entity s39v)
            (s39v :same-entity s48v)
            (s48v :same-entity s58v)
            (s7s :same-entity s31s)
            (s6p :same-entity s41p)
            (s41p :same-entity s45p)
            (s45p :same-entity s51c)
            (s30s :same-entity s41s)
            (s41s :same-entity s46p)
            (s46p :same-entity s48z)
            (s1e :same-entity s35s)
            (s35s :same-entity s52s)
            (s1p :same-event s52e)
            (s4x :same-event s52f)
            (s5l :same-event s17e)
            (s3g :same-event s31e)
            (s31e :same-event s58g)
            (s47e :same-event s49f)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i4 / identity-91
        :ARG1 (s1s / show
            :name (s1n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :ARG2 (s1x2 / 集
            :part (s1x3 / 系列
                :part (s1s2 / show
                    :name (s1n3 / name
                        :op1 "异世"
                        :op2 "奇人")
                    :ARG1-of (s1i3 / identity-91
                        :ARG2 (s1x4 / 电视剧
                            :topic (s1x5 / 科幻)
                            :place (s1c / country
                                :name (s1n2 / name
                                    :op1 "英国")))
                        :aspect state))
                :ord (s1o / ordinal-entity
                    :value 3))
            :ord (s1o2 / ordinal-entity
                :value 5))
        :aspect state)
    :op2 (s1x / 播放-01
        :ARG0 (s1c2 / company
            :name (s1n4 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 s1s
        :aspect performance
        :temporal (s1d / date-entity
            :year 2007
            :month 4
            :day 28)))

# ::snt 2
# sentence level graph:
(s2h / have-91
    :ARG0 (s2i7 / individual-person
        :ARG0-of (s2x2 / 出演-00
            :ARG1 (s2i2 / individual-person
                :name (s2n5 / name
                    :op1 "格拉斯")
                :ARG1-of (s2i3 / identity-91
                    :ARG2 (s2x5 / 人
                        :mod (s2e / ethnic-group
                            :name (s2n / name
                                :op1 "戴"
                                :op2 "立克")))
                    :aspect state)
                :subtraction (s2a / and
                    :op1 (s2x8 / 博士
                        :ARG1-of (s2x9 / 饰演-01
                            :ARG0 (s2i6 / individual-person
                                :name (s2n4 / name
                                    :op1 "戴维"
                                    :op2 "·"
                                    :op3 "田纳特"))
                            :aspect performance))
                    :op2 (s2i4 / individual-person
                        :name (s2n3 / name
                            :op1 "马莎"
                            :op2 "·"
                            :op3 "琼斯")
                        :mod (s2x6 / 固有)
                        :ARG1-of (s2x7 / 扮演-01
                            :ARG0 (s2i5 / individual-person
                                :name (s2n2 / name
                                    :op1 "费马"
                                    :op2 "·"
                                    :op3 "阿吉曼"))
                            :aspect performance)))
                :ARG0-of (s2x12 / 出演-01
                    :aspect performance))
            :aspect performance))
    :ARG1 (s2x3 / 戏份
        :ARG0-of (s2x4 / 重-02
            :degree intensifier
            :aspect state))
    :mod (s2x / 也)
    :aspect state
    :topic (s2x11 / 演员))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 继承-01
        :ARG0 (s3x6 / 集
            :mod (s3x7 / 这))
        :ARG1 (s3s2 / show
            :name (s3n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "在"
                :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3x2 / 讲述-01
        :ARG0 s3x6
        :ARG1 (s3c / consecutive
            :op1 (s3x3 / 试图-01
                :ARG0 (s3e / ethnic-group
                    :name (s3n2 / name
                        :op1 "戴"
                        :op2 "立克"))
                :ARG1 (s3x4 / 改造-01
                    :ARG0 s3e
                    :ARG1 (s3x8 / 人类
                        :quant (s3x9 / 所有))
                    :ARG2 (s3x10 / 同类
                        :possessor s3e)
                    :aspect process
                    :medium (s3b / building
                        :name (s3n3 / name
                            :op1 "帝国大厦")))
                :aspect performance)
            :op2 (s3x5 / 阻止-02
                :ARG0 (s3x14 / 众人)
                :ARG1 (s3x12 / 阴谋)
                :mod (s3x11 / 成功)
                :reason (s3x13 / 合作-01
                    :ARG0 (s3a2 / and
                        :op1 (s3x15 / 博士)
                        :op2 (s3i4 / individual-person
                            :name (s3n4 / name
                                :op1 "琼斯")))
                    :aspect performance)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 吸引-02
        :ARG0 (s4x3 / 集
            :mod (s4x4 / 这))
        :ARG1 (s4x5 / 人
            :quant 6970000
            :mod (s4x7 / 共))
        :ARG2 (s4x6 / 收看-01
            :aspect performance)
        :temporal (s4x2 / 最终)
        :aspect performance)
    :op2 (s4x8 / 为主-01
        :ARG0 (s4x9 / 评价)
        :ARG1 (s4x10 / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / 提到-01
    :ARG0 (s5x5 / 集
        :mod (s5x6 / 上))
    :ARG1 (s5x2 / 到-01
        :ARG0 (s5a / and
            :op1 (s5i3 / individual-person
                :name (s5n2 / name
                    :op1 "琼斯"))
            :op2 (s5x7 / 博士))
        :ARG1 (s5c / city
            :name (s5n3 / name
                :op1 "纽约")
            :temporal (s5d / date-entity
                :year 1930))
        :purpose (s5x3 / 见证-01
            :ARG0 s5a
            :ARG1 (s5x4 / 落成-01
                :ARG0 (s5b / building
                    :name (s5n4 / name
                        :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG2 (s6x / 出现-01
        :ARG0 (s6p / park
            :name (s6n / name
                :op1 "中央公园"))
        :ARG1 (s6x2 / 人口
            :ARG0-of (s6x3 / 失踪-01
                :aspect state)
            :quant (s6x4 / 大量))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 发现-01
    :ARG0 (s7x10 / 博士)
    :ARG1 (s7a / and
        :op1 (s7x4 / 余下-01
            :ARG0 (s7e / ethnic-group
                :name (s7n2 / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s7x9 / 人
                :quant 4
                :ARG1-of (s7i4 / identity-91
                    :ARG2 (s7p / person
                        :refer-person 3rd
                        :refer-number plural)
                    :aspect state))
            :temporal (s7x6 / 后
                :op1 (s7s2 / show
                    :name (s7n3 / name
                        :op1 "背水一战")))
            :aspect performance)
        :op2 (s7x5 / 逃亡-01
            :ARG0 s7x9
            :ARG1 (s7x7 / 时代
                :mod (s7x8 / 这))
            :aspect performance))
    :temporal (s7x2 / 后
        :op1 (s7x3 / 查明-01
            :ARG0 s7x10
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x / 掳走-01
        :ARG0 (s8p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s8x2 / 人类)
        :purpose (s8x8 / 壮大-01
            :ARG1 (s8x9 / 势力
                :mod s8p)
            :aspect process)
        :aspect performance)
    :op2 (s8x3 / 合成-01
        :ARG0 s8p
        :ARG1 (s8x4 / 人
            :ARG0-of (s8x5 / 具-01
                :ARG1 (s8x6 / 智慧)
                :aspect state))
        :result (s8x7 / 人
            :mod (s8e / ethnic-group
                :name (s8n / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 改造-01
        :ARG0 (s9p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s9x2 / 人类
            :ord (s9o / ordinal-entity
                :value 1
                :unit (s9x3 / 名))
            :ARG1-of (s9i2 / identity-91
                :ARG0 (s9i3 / individual-person
                    :name (s9n / name
                        :op1 "格拉斯")
                    :ARG1-of (s9i4 / identity-91
                        :ARG0 (s9x4 / 富商)
                        :aspect state))
                :aspect state))
        :ARG2 (s9x5 / 人
            :mod (s9e / ethnic-group
                :name (s9n2 / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect performance
        :mod (s9x8 / 成功))
    :op2 (s9x6 / 推举-01
        :ARG0 s9p
        :ARG1 s9x2
        :ARG2 (s9x7 / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 称-02
        :ARG0 (s10i2 / individual-person
            :name (s10n / name
                :op1 "格拉斯"))
        :ARG1 (s10x2 / 感觉-01
            :ARG0 s10i2
            :ARG1 (s10x3 / 体验
                :mod (s10x4 / 前所未有)
                :ARG1-of (s10i4 / identity-91
                    :ARG0 (s10x5 / 感情)
                    :aspect state)
                :possessor (s10e / ethnic-group
                    :name (s10n2 / name
                        :op1 "戴"
                        :op2 "立克")))
            :aspect performance
            :temporal (s10x15 / 后
                :op1 (s10x17 / 当上-01
                    :ARG0 s10i2
                    :ARG1 (s10x16 / 人
                        :mod s10e)
                    :aspect performance)))
        :aspect performance)
    :op2 (s10h / have-reason-91
        :ARG0 (s10x6 / 认为-01
            :ARG0 s10i2
            :ARG1 (s10x7 / 拥有-01
                :ARG0 (s10i3 / individual-person)
                :ARG1 (s10x8 / 感情)
                :purpose (s10x9 / 进步-01
                    :ARG0 s10e
                    :mod (s10x10 / 真正)
                    :aspect process)
                :aspect process)
            :aspect state)
        :ARG1 (s10x11 / 提倡-01
            :ARG0 s10i2
            :ARG1 (s10x13 / 合为-01
                :ARG0 s10i2
                :ARG1 (s10s2 / species
                    :quant 2
                    :ARG0-of (s10i5 / identity-91
                        :ARG1 (s10a2 / and
                            :op1 (s10x14 / 人类)
                            :op2 s10e)
                        :aspect state))
                :ARG2 (s10s3 / species
                    :quant 1)
                :aspect process)
            :mod (s10x12 / 极力)
            :aspect performance)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11x / 打算-01
    :ARG0 (s11p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s11x2 / 合成-01
        :ARG0 s11p
        :ARG1 (s11x3 / 人
            :example (s11a / and
                :op1 (s11i2 / individual-person
                    :name (s11n / name
                        :op1 "琼斯"))
                :op2 (s11x4 / 等)))
        :result (s11x5 / 人
            :mod (s11e / ethnic-group
                :name (s11n2 / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect process)
    :purpose (s11t / thing
        :refer-person 3rd
        :refer-number singular)
    :aspect endeavor)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 同意-01
        :ARG0 (s12x2 / 博士)
        :aspect performance
        :polarity -)
    :op2 (s12x3 / 协助-02
        :ARG0 s12x2
        :ARG1 (s12x5 / 人
            :quant (s12x6 / 众))
        :ARG2 (s12x4 / 逃走-01
            :ARG0 s12x5
            :aspect performance)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 回到-01
        :ARG1 (s13c2 / city-district
            :name (s13n / name
                :op1 "胡佛"
                :op2 "村"))
        :aspect performance)
    :op2 (s13x2 / 告诉-01
        :ARG0 (s13a / and
            :op1 (s13x3 / 博士)
            :op2 (s13i3 / individual-person
                :name (s13n3 / name
                    :op1 "琼斯")))
        :ARG1 (s13x4 / 发动-01
            :ARG0 (s13e / ethnic-group
                :name (s13n4 / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s13x5 / 袭击
                :quant 1
                :unit (s13x6 / 场))
            :aspect process)
        :ARG2 (s13i2 / individual-person
            :name (s13n2 / name
                :op1 "所罗门"))
        :aspect performance)
    :op3 (s13b / but-91
        :ARG2 (s13x7 / 认为-01
            :ARG0 (s13s / s13i2)
            :ARG1 (s13x8 / 可-02
                :ARG0 (s13x9 / 化解-01
                    :ARG1 (s13x10 / 危机
                        :mod (s13x11 / 这)
                        :unit (s13x12 / 场))
                    :manner (s13x13 / 谈判-01
                        :aspect process)
                    :aspect process)
                :aspect state))))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14x / 杀害-01
        :ARG0 (s14e / ethnic-group
            :name (s14n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s14p / person
            :refer-number singular
            :refer-person 3rd)
        :aspect performance)
    :op2 (s14x3 / 带到-01
        :ARG0 s14e
        :ARG1 (s14x6 / 博士)
        :ARG2 (s14x4 / 实验室
            :quant 1
            :unit (s14x5 / 个)
            :place (s14b / building
                :name (s14n2 / name
                    :op1 "帝国大厦")))
        :cause (s14x8 / 指令
            :possessor (s14i2 / individual-person
                :name (s14n4 / name
                    :op1 "格拉斯")))
        :aspect performance)
    :manner (s14x2 / 不料))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 继续-01
        :ARG0 (s15i2 / individual-person
            :name (s15n / name
                :op1 "格拉斯"))
        :ARG1 (s15x2 / 游说-01
            :ARG0 s15i2
            :ARG1 (s15x3 / 博士)
            :ARG2 (s15x4 / 计划
                :mod (s15x5 / 合成-01
                    :aspect process)
                :possessor s15i2)
            :aspect endeavor)
        :aspect endeavor)
    :op2 (s15x6 / 退而求其次-01
        :ARG0 s15i2
        :aspect performance)
    :op3 (s15c / consecutive
        :op1 (s15x7 / 到-01
            :ARG0 (s15a2 / and
                :op1 (s15p / person
                    :refer-person 3rd
                    :refer-number plural)
                :op2 (s15e / ethnic-group
                    :name (s15n2 / name
                        :op1 "戴"
                        :op2 "立克"
                        :op3 "人")))
            :ARG1 (s15x8 / 星球
                :mod (s15x9 / 新)
                :quant 1
                :unit (s15x10 / 个))
            :aspect activity)
        :op2 (s15x11 / 过-01
            :ARG1 (s15x13 / 新生)
            :mod (s15x12 / 重)
            :aspect process))
    :op4 (s15x14 / 改掉-00
        :ARG0 s15e
        :ARG1 (s15x15 / 惯性
            :mod (s15x16 / 入侵-01
                :aspect process)
            :mod (s15x17 / 杀戮-01
                :aspect process))
        :aspect process))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 同意-01
        :ARG0 (s16x3 / 博士)
        :aspect state)
    :op2 (s16x2 / 协助-02
        :ARG0 s16x3
        :ARG1 (s16i2 / individual-person
            :name (s16n / name
                :op1 "格拉斯"))
        :ARG2 (s16x4 / 注入-01
            :ARG0 s16x3
            :ARG1 (s16d / dna
                :possessor (s16e / ethnic-group
                    :name (s16n3 / name
                        :op1 "戴"
                        :op2 "立克")))
            :ARG2 (s16x5 / 人
                :mod (s16p / planet
                    :name (s16n2 / name
                        :op1 "地球"))
                :ARG0-of (s16x6 / 死-01
                    :mod (s16x7 / 已)
                    :aspect state))
            :ARG2-of (s16x8 / 成为-01
                :ARG0 s16x5
                :ARG1 (s16x9 / 人
                    :mod s16e)
                :aspect performance)
            :aspect performance)
        :aspect endeavor))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17i2 / implicit-argument)
    :op2 (s17h / have-reason-91
        :ARG1 (s17x / 解释-01
            :ARG0 (s17i3 / individual-person
                :name (s17n / name
                    :op1 "格拉斯"))
            :ARG3 (s17x2 / 需要-03
                :ARG0 (s17x3 / 工程
                    :mod (s17x4 / 基因))
                :aspect state))
        :ARG2 (s17a2 / and
            :op1 (s17x5 / 建立-01
                :ARG0 (s17p / person
                    :refer-person 3rd
                    :refer-number plural
                    :ARG0-of (s17x23 / 以-01
                        :ARG1 (s17x24 / 身份
                            :ARG1-of (s17i4 / identity-91
                                :ARG2 (s17x25 / 业主)))
                        :aspect state))
                :ARG1 (s17b / building
                    :name (s17n3 / name
                        :op1 "帝国大厦"))
                :ARG2 (s17c / city
                    :name (s17n2 / name
                        :op1 "纽约市"))
                :aspect performance)
            :op2 (s17x6 / 安装-01
                :ARG0 s17p
                :ARG1 (s17x7 / 接收器
                    :mod (s17x8 / 特别)
                    :quant 1
                    :unit (s17x10 / 个))
                :ARG2 (s17x9 / 天台)
                :aspect performance)
            :purpose (s17x11 / 待-01
                :ARG1 (s17x12 / 时
                    :temporal-of (s17x13 / 活跃-01
                        :ARG1 (s17x14 / 耀斑)
                        :degree intensifier
                        :aspect state))
                :aspect process)
            :ARG0-of (s17x15 / 即-02
                :ARG1 (s17x16 / 变成-01
                    :ARG1 (s17x17 / 人类
                        :mod (s17x18 / 这些))
                    :ARG2 (s17x19 / 人
                        :mod (s17e / ethnic-group
                            :name (s17n4 / name
                                :op1 "戴"
                                :op2 "立克")))
                    :temporal (s17x20 / 后
                        :op1 (s17t / temporal-quantity
                            :quant (s17x21 / 十多)
                            :unit (s17x22 / 分钟)))
                    :aspect process)
                :aspect state))))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18x / 完成-01
        :ARG0 (s18x4 / 工程
            :mod (s18x5 / 基因))
        :mod (s18x6 / 已)
        :temporal (s18x7 / 时
            :mod (s18x8 / 这)))
    :op2 (s18x2 / 等待-01
        :ARG0 (s18x11 / 人
            :refer-number plural)
        :ARG1 (s18x9 / 来临-01
            :ARG0 (s18x10 / 耀斑))
        :temporal (s18x15 / 正在))
    :op3 (s18x3 / 发现-01
        :ARG0 (s18i2 / individual-person
            :name (s18n / name
                :op1 "格拉斯"))
        :ARG1 (s18x13 / 异常-01
            :ARG0 (s18x14 / 基因))
        :manner (s18x12 / 忽然)))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19i3 / implicit-predicate)
    :ARG2 (s19h2 / have-reason-91
        :ARG1 (s19x / 動手脚-00
            :ARG1 (s19x4 / 工程)
            :aspect performance
            :cause-of (s19x2 / 变成-01
                :ARG0 (s19x3 / 人类)
                :aspect process))
        :ARG2 (s19a / and
            :op1 (s19x12 / 怀疑-01
                :ARG0 (s19x13 / 其余
                    :part (s19e2 / ethnic-group
                        :name (s19n2 / name
                            :op1 "戴"
                            :op2 "立克")))
                :ARG1 (s19i2 / individual-person
                    :name (s19n / name
                        :op1 "格拉斯"))
                :aspect state)
            :op2 (s19x8 / 认为-01
                :ARG0 (s19e / ethnic-group)
                :ARG1 (s19h3 / have-mod-91
                    :ARG0 (s19x11 / 态度)
                    :ARG1 (s19x9 / 软
                        :mod (s19x10 / 偏))
                    :aspect state)
                :aspect state)
            :op3 (s19x5 / 格格不入-01
                :ARG0 (s19a2 / and
                    :op1 (s19x6 / 作风
                        :temporal (s19x7 / 过去)))
                :aspect state))))

# ::snt 20
# sentence level graph:
(s20x / 制伏-00
    :ARG0 (s20p / person
        :refer-number plural
        :refer-person 3rd)
    :ARG1 (s20i2 / individual-person
        :name (s20n / name
            :op1 "格拉斯"))
    :temporal (s20x2 / 同时)
    :mod (s20x3 / 还)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21c / contrast-91
    :ARG2 (s21c2 / consecutive
        :op1 (s21x3 / 明白-01
            :ARG0 (s21i3 / individual-person
                :name (s21n4 / name
                    :op1 "琼斯"))
            :ARG1 (s21x5 / 指示-02
                :ARG0 (s21x6 / 博士)
                :aspect performance
                :place (s21c3 / city-district
                    :name (s21n3 / name
                        :op1 "胡佛"
                        :op2 "村")))
            :aspect state
            :temporal (s21x4 / 终于))
        :op2 (s21x / 走到-01
            :ARG0 (s21a / and
                :op1 (s21i2 / individual-person
                    :name (s21n2 / name
                        :op1 "塔罗"
                        :op2 "拉")))
            :ARG1 (s21x2 / 天台
                :place (s21b / building
                    :name (s21n / name
                        :op1 "帝国大厦")))
            :aspect performance)))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 赶到-01
        :ARG0 (s22x6 / 博士)
        :ARG1 (s22x9 / 天台)
        :temporal (s22x7 / 时
            :mod (s22x14 / 这))
        :mod (s22x8 / 也)
        :aspect performance)
    :op2 (s22x2 / 试图-01
        :ARG0 s22x6
        :ARG1 (s22x10 / 拆走
            :ARG0 s22x6
            :ARG1 (s22x11 / 接收器
                :mod (s22x12 / 那))
            :aspect process)
        :aspect performance)
    :op3 (s22x3 / 成功-01
        :ARG0 s22x10
        :aspect performance
        :polarity -)
    :op4 (s22x4 / 击-01
        :ARG0 (s22x5 / 闪电)
        :ARG1 s22x6
        :result (s22x13 / 昏倒-01
            :ARG0 s22x6
            :aspect state)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23c / consecutive
    :op1 (s23x / 派出-01
        :ARG0 (s23e / ethnic-group
            :name (s23n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s23x3 / 奴隶
            :mod (s23x4 / 猪))
        :ARG1 (s23x5 / 试图-01
            :ARG0 s23x3
            :ARG1 (s23x6 / 杀掉-01
                :ARG0 s23x3
                :ARG1 (s23x7 / 博士)
                :aspect process)
            :aspect endeavor)
        :temporal (s23x8 / 此时)
        :aspect performance)
    :op2 (s23x2 / 幸免于难-01
        :ARG0 s23x7
        :reason (s23a / and
            :op1 (s23x9 / 出手-01
                :ARG0 (s23i3 / individual-person
                    :name (s23n2 / name
                        :op1 "琼斯"))
                :aspect performance)
            :op2 (s23x10 / 相救-00
                :ARG0 s23i3
                :aspect performance))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24c / consecutive
    :op1 (s24x / 醒来-01
        :ARG0 (s24x3 / 博士)
        :temporal (s24x4 / 后
            :ARG0 (s24x5 / 不久))
        :aspect state)
    :op2 (s24x2 / 意识-01
        :ARG0 s24x3
        :ARG1 (s24x6 / 改造-01
            :ARG1 (s24x7 / 人们)
            :ARG2 (s24e / ethnic-group
                :name (s24n / name
                    :op1 "戴"
                    :op2 "立克"))
            :mod (s24x8 / 已))))

# ::snt 25
# sentence level graph:
(s25h / have-reason-91
    :ARG0 (s25x / 深信-01
        :ARG0 (s25x3 / 博士)
        :ARG1 (s25x4 / 改造-01
            :ARG0 (s25e / ethnic-group
                :name (s25n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s25x5 / 人类
                :quant (s25x6 / 更多))
            :aspect process)
        :aspect state)
    :ARG1 (s25x2 / 诱使-00
        :ARG0 s25x3
        :ARG1 (s25e2 / ethnic-group
            :name (s25n2 / name
                :op1 "戴"
                :op2 "立克"))
        :ARG2 (s25x7 / 来到-01
            :ARG0 s25e2
            :ARG1 (s25x8 / 剧院
                :place-of (s25x9 / 工作-01
                    :ARG0 (s25i2 / individual-person
                        :name (s25n3 / name
                            :op1 "塔罗"
                            :op2 "拉"))
                    :aspect habitual))
            :aspect performance)
        :aspect endeavor))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 试图-01
        :ARG0 (s26e / ethnic-group
            :name (s26n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s26x3 / 杀死-01
            :ARG0 s26e
            :ARG1 (s26x4 / 博士))
        :temporal (s26x5 / 后
            :op1 (s26x6 / 发现-01
                :ARG0 s26e
                :ARG1 (s26x7 / 踪影
                    :possessor s26x4))))
    :op2 (s26x2 / 舍身取命-00
        :ARG0 (s26i2 / individual-person
            :name (s26n2 / name
                :op1 "格拉斯")))
    :op3 (s26x8 / 救-01
        :ARG0 s26i2
        :ARG1 s26x4
        :frequency (s26r / rate-entity-91
            :ARG1 1)))

# ::snt 27
# sentence level graph:
(s27b / but-91
    :ARG0 (s27c / consecutive
        :op1 (s27x / 见-01
            :ARG0 (s27e / ethnic-group
                :name (s27n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s27x2 / 此)
            :aspect state)
        :op2 (s27x3 / 令-01
            :ARG0 s27e
            :ARG1 (s27e2 / ethnic-group
                :name (s27n2 / name
                    :op1 "戴"
                    :op2 "立克")
                :ARG1-of (s27x6 / 改造-01
                    :temporal (s27x7 / 刚)
                    :aspect performance))
            :ARG2 (s27x4 / 攻击-01
                :ARG0 s27e2
                :ARG1 (s27x5 / 博士)
                :aspect process)
            :aspect endeavor))
    :ARG1 (s27x8 / 开火-01
        :ARG0 s27e2
        :ARG1 s27e
        :substitute (s27x9 / 服从-01
            :ARG0 s27e2
            :ARG1 (s27x10 / 指令)
            :aspect performance
            :polarity -)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28h / have-reason-91
    :ARG2 (s28x / 加入-02
        :ARG0 (s28x12 / 博士)
        :ARG2 (s28x9 / 基因
            :part-of (s28x10 / 领主
                :mod (s28x11 / 时间)))
        :aspect performance
        :causer (s28h2 / have-91
            :ARG0 (s28e / ethnic-group
                :name (s28n / name
                    :op1 "戴"
                    :op2 "立克")
                :ARG1-of (s28x4 / 改造-01
                    :aspect performance))
            :ARG1 (s28x2 / 意识
                :mod (s28x3 / 反抗-01
                    :aspect habitual))
            :aspect state)
        :temporal (s28x5 / 协助-02
            :ARG1 (s28i2 / individual-person
                :name (s28n2 / name
                    :op1 "格拉斯"))
            :ARG2 (s28x6 / 进入-01
                :ARG1 (s28x7 / 工程
                    :mod (s28x8 / 基因)))
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29x / 不敌-01
        :ARG0 (s29e / ethnic-group
            :name (s29n / name
                :op1 "戴"
                :op2 "立克"))
        :ARG1 (s29x4 / 袭击
            :mod (s29x5 / 火力)
            :mod (s29x6 / 强劲))
        :aspect state)
    :op2 (s29x2 / 全军覆没-01
        :mod (s29x7 / 几乎)
        :aspect state)
    :op3 (s29x3 / 决定-01
        :ARG0 (s29x12 / 台
            :quant 1
            :ARG0-of (s29x13 / 硕果仅存-01
                :aspect state))
        :ARG1 (s29x8 / 逃到-01
            :ARG1 (s29x9 / 时空
                :mod (s29x10 / 别)
                :quant 1
                :unit (s29x11 / 个))
            :aspect process)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30c / consecutive
    :op1 (s30x / 道别-01
        :ARG0 (s30a2 / and
            :op1 (s30x6 / 博士)
            :op2 (s30i3 / individual-person
                :name (s30n2 / name
                    :op1 "钟斯")))
        :ARG1 (s30x4 / 人
            :example (s30a / and
                :op1 (s30i2 / individual-person
                    :name (s30n / name
                        :op1 "培"
                        :op2 "罗拉"))
                :op2 (s30x5 / 等)))
        :aspect performance)
    :op2 (s30x2 / 回到-01
        :ARG0 s30a2
        :ARG1 (s30x7 / 底部
            :part-of (s30w / work-of-art
                :name (s30n4 / name
                    :op1 "自由"
                    :op2 "神像")))
        :aspect performance)
    :op3 (s30x3 / 乘坐-01
        :ARG0 s30a2
        :ARG1 (s30s / ship
            :name (s30n3 / name
                :op1 "TARDIS"))
        :aspect state)
    :op4 (s30x9 / 离开-01
        :ARG0 s30a2
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i2 / identity-91
        :ARG1 (s31x / 集
            :mod (s31x2 / 这))
        :ARG2 (s31x3 / 改造-01
            :ARG0 (s31e / ethnic-group
                :name (s31n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s31x4 / 人类)
            :ARG2 (s31x5 / 同类
                :possessor s31e)
            :ord (s31o / ordinal-entity
                :value 1
                :unit (s31x6 / 次))
            :aspect performance)
        :aspect state
        :polarity -)
    :op2 (s31h2 / have-91
        :ARG0 s31e
        :ARG1 (s31x7 / 计划
            :mod (s31x8 / 此))
        :mod (s31x9 / 就)
        :aspect state
        :place (s31s / show
            :name (s31n2 / name
                :op1 "背水一战"))))

# ::snt 32
# sentence level graph:
(s32x / 目睹-01
    :ARG1 (s32x2 / 成为-01
        :ARG0 (s32i2 / individual-person
            :name (s32n / name
                :op1 "克拉拉"
                :op2 "·"
                :op3 "奥"
                :op4 "斯瓦尔德")
            :ARG1-of (s32i3 / identity-91
                :ARG2 (s32x3 / 女子
                    :mod (s32x4 / 神秘))
                :aspect state))
        :ARG1 (s32e / ethnic-group
            :name (s32n2 / name
                :op1 "戴"
                :op2 "立克"))
        :aspect performance)
    :mod (s32x5 / 亲眼)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33i2 / identity-91
        :ARG1 (s33x2 / 集
            :mod (s33x3 / 这))
        :ARG2 (s33x4 / 剧集
            :part-of (s33s2 / show
                :name (s33n4 / name
                    :op1 (s33x14 / 异世)
                    :op2 (s33x13 / 奇人))
                :ord (s33o / ordinal-entity
                    :unit (s33x6 / 部)
                    :value 1)
                :ARG0-of (s33x11 / 为-02
                    :ARG1 (s33x12 / 背景)
                    :ARG2 (s33b / building
                        :name (s33n / name
                            :op1 "帝国大厦"))
                    :aspect state)))
        :aspect state
        :polarity -)
    :op2 (s33x / 到-01
        :ARG1 (s33x7 / 这儿)
        :mod (s33x8 / 就)
        :temporal (s33s / show
            :name (s33n2 / name
                :op1 "追捕")
            :temporal (s33d / date-entity
                :year 1966))
        :mod (s33x9 / 早)
        :aspect performance)
    :op3 (s33i3 / identity-91
        :ARG1 (s33x10 / 对手
            :possessor (s33p / person
                :refer-number singular
                :refer-person 3rd))
        :ARG2 (s33e / ethnic-group
            :name (s33n3 / name
                :op1 "戴"
                :op2 "立克"))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 问-01
        :ARG0 s34i2
        :ARG1 (s34x5 / 认识-01
            :ARG0 s34i3
            :ARG1 (s34x6 / 博士)
            :manner (s34u / umr-unknown)
            :aspect state)
        :ARG2 s34i3
        :temporal (s34x3 / 时
            :op1 (s34x4 / 闲聊-01
                :ARG0 (s34a / and
                    :op1 (s34i2 / individual-person
                        :name (s34n / name
                            :op1 "塔罗拉"))
                    :op2 (s34i3 / individual-person
                        :name (s34n2 / name
                            :op1 "琼斯")))
                :aspect activity))
        :aspect performance)
    :op2 (s34x2 / 指-02
        :ARG0 s34i3
        :ARG1 (s34x7 / 相识-01
            :ARG0 (s34a2 / and
                :op1 s34i3
                :op2 s34x6)
            :place (s34x8 / 医院)
            :ARG1-of (s34i4 / identity-91
                :ARG2 (s34x9 / 事
                    :ARG1-of (s34i5 / identity-91
                        :ARG2 (s34x10 / 相遇-01
                            :ARG0 (s34x11 / 人
                                :quant 2)
                            :ord (s34o / ordinal-entity
                                :value 1
                                :unit (s34x12 / 次))
                            :temporal (s34s / show
                                :name (s34n3 / name
                                    :op1 "史密斯"
                                    :op2 "与"
                                    :op3 "琼斯"))
                            :aspect state))))
            :aspect performance)
        :aspect state))

# ::snt 35
# sentence level graph:
(s35b / but-91
    :ARG1 (s35x / 编写-01
        :ARG0 (s35i2 / individual-person
            :name (s35n / name
                :op1 "史蒂芬"
                :op2 "·"
                :op3 "莫法特"))
        :ARG1 (s35x2 / 剧本
            :part-of (s35s / show
                :name (s35n2 / name
                    :op1 "戴"
                    :op2 "立克"
                    :op3 "的"
                    :op4 "进化")))
        :aspect performance
        :mod (s35x12 / 原本))
    :ARG2 (s35h / have-reason-91
        :ARG0 (s35x3 / 出任-01
            :ARG0 s35i2
            :ARG1 (s35x10 / 编剧-00
                :ARG1 (s35s2 / show
                    :name (s35n3 / name
                        :op1 "眨眼"))
                :aspect habitual)
            :temporal (s35x11 / 后来)
            :aspect state)
        :ARG1 (s35x4 / 交由-01
            :ARG2 (s35x5 / 负责-01
                :ARG1 (s35x6 / 剧本
                    :part-of (s35x7 / 集
                        :mod (s35x8 / 这)))
                :aspect state)
            :mod (s35x9 / 才)
            :aspect performance)
        :aspect state))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36x / 安排-01
        :ARG1 (s36x2 / 设在-01
            :ARG1 (s36x3 / 背景
                :possessor (s36x4 / 集
                    :mod (s36x5 / 这)))
            :ARG2 (s36d / date-entity
                :year 1930)
            :aspect state)
        :manner (s36x6 / 特意)
        :aspect performance)
    :op2 (s36h / have-reason-91
        :ARG0 (s36x7 / 认为-01
            :ARG0 (s36i2 / individual-person
                :name (s36n / name
                    :op1 "戴维斯"))
            :ARG1 (s36x8 / 侧重-01
                :ARG1 (s36x9 / 系列
                    :quant 2
                    :unit (s36x10 / 个))
                :ARG2 (s36a2 / and
                    :op1 (s36x11 / 当代)
                    :op2 (s36x12 / 未来))
                :aspect state
                :mod (s36x18 / 过于))
            :aspect state)
        :ARG1 (s36x13 / 认为-01
            :ARG0 s36i2
            :ARG1 (s36x14 / 吸引-01
                :ARG0 (s36x17 / 剧集)
                :ARG1 (s36x15 / 目光
                    :possessor (s36x16 / 观众))
                :aspect state)
            :aspect state)
        :aspect state))

# ::snt 37
# sentence level graph:
(s37x / 观看-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "雷娜"))
    :ARG1 (s37x3 / 电影
        :mod (s37x4 / 怪兽)
        :temporal (s37x5 / 旧时)
        :quant (s37x6 / 一些)
        :ARG0-of (s37x7 / 包括-01
            :ARG1 (s37w / work-of-art
                :name (s37n2 / name
                    :op1 "科学"
                    :op2 "怪人")
                :ARG1-of (s37x8 / 上映-01
                    :temporal (s37d / date-entity
                        :year 1931)
                    :aspect performance))
            :aspect state))
    :reason (s37t / thing
        :refer-person 3rd
        :refer-number singular)
    :manner (s37x2 / 特意)
    :aspect habitual
    :cause-of (s37x9 / 为-02
        :ARG0 s37i2
        :ARG1 (s37x10 / 背景
            :mod (s37x11 / 时代)
            :possessor (s37x14 / 集
                :mod (s37x15 / 这)))
        :ARG2 (s37d2 / date-entity
            :era (s37x12 / 大萧条))
        :temporal (s37x13 / 最终)
        :aspect state))

# ::snt 38
# sentence level graph:
(s38h / have-91
    :ARG0 (s38a / and
        :op1 (s38x3 / 稿
            :part-of (s38x5 / 集
                :mod (s38x6 / 这))
            :ord (s38o / ordinal-entity
                :value 1))
        :op2 (s38x7 / 剧本
            :mod (s38x8 / 最终)))
    :ARG1 (s38x / 出入
        :quant (s38x2 / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39i2 / implicit-argument
    :example (s39h / have-reason-91
        :ARG1 (s39b / but-91
            :ARG1 (s39x / 打算-01
                :ARG0 (s39i3 / individual-person
                    :name (s39n / name
                        :op1 "雷娜"))
                :ARG1 (s39x2 / 设在-01
                    :ARG0 s39i3
                    :ARG1 (s39x3 / 背景)
                    :ARG2 (s39x4 / 内
                        :op1 (s39x5 / 酒吧))
                    :aspect state)
                :aspect state)
            :ARG2 (s39x19 / 认为-01
                :ARG0 (s39i6 / individual-person
                    :name (s39n4 / name
                        :op1 "拉塞尔"
                        :op2 "·"
                        :op3 "T"
                        :op4 "·"
                        :op5 "戴维斯")
                    :ARG0-of (s39i7 / identity-91
                        :ARG1 (s39a4 / and
                            :op1 (s39x28 / 制作人
                                :place (s39x29 / 剧集)
                                :mod (s39x30 / 执行-01
                                    :aspect habitual))
                            :op2 (s39x26 / 编剧
                                :mod (s39x27 / 总)))
                        :aspect state))
                :ARG1 (s39x20 / 相符-01
                    :ARG0 (s39a3 / and
                        :op1 (s39x22 / 风格
                            :manner-of (s39x23 / 爵士乐
                                :ARG1-of (s39x24 / 播出-01
                                    :ARG0 (s39x25 / 酒吧)
                                    :aspect habitual)))
                        :op2 (s39x21 / 剧情))
                    :polarity -
                    :aspect state)
                :aspect state))
        :ARG2 (s39x6 / 改为-01
            :ARG0 s39i3
            :ARG1 s39x4
            :ARG2 (s39c / city-district
                :name (s39n2 / name
                    :op1 "胡佛"
                    :op2 "村")))
        :aspect performance))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40i4 / implicit-predicate)
    :op2 (s40x / 删除-01
        :ARG1 (s40x2 / 情节
            :ARG0-of (s40x3 / 发现-01
                :ARG0 (s40i3 / individual-person
                    :name (s40n3 / name
                        :op1 "塔罗拉"))
                :ARG1 (s40x9 / 笼子)
                :aspect performance
                :place (s40b / building
                    :name (s40n2 / name
                        :op1 "帝国大厦")
                    :ARG2-of (s40x4 / 装满-01
                        :ARG1 (s40x5 / 失败品
                            :ARG1-of (s40x6 / 实验-01
                                :aspect performance
                                :ARG0-of (s40i2 / identity-91
                                    :ARG1 (s40x7 / 改造-01
                                        :ARG2 (s40x8 / 人
                                            :mod (s40e / ethnic-group
                                                :name (s40n / name
                                                    :op1 "戴"
                                                    :op2 "立克")))
                                        :aspect performance))))
                        :aspect state))))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41x / 取景-01
        :ARG1 (s41c / city
            :name (s41n / name
                :op1 "纽约"))
        :aspect habitual)
    :op2 (s41i2 / implicit-predicate
        :ARG1 (s41x2 / 镜头
            :quant (s41x3 / 大部份)
            :part-of (s41x4 / 集
                :mod (s41x5 / 这))
            :ARG0-of (s41x6 / 包括-01
                :ARG1 (s41a2 / and
                    :op1 (s41p / park
                        :name (s41n2 / name
                            :op1 "中央公园"))
                    :op2 (s41b / building
                        :name (s41n3 / name
                            :op1 "帝国大厦"))
                    :op3 (s41w / work-of-art
                        :name (s41n4 / name
                            :op1 "自由"
                            :op2 "神像")))
                :aspect state))))

# ::snt 42
# sentence level graph:
(s42b / but-91
    :ARG0 (s42x / 众多-01
        :ARG0 (s42x2 / 地点
            :place-of (s42x3 / 拍摄-01
                :aspect habitual))
        :aspect state)
    :ARG1 (s42x4 / 完成-01
        :ARG0 (s42i2 / individual-person
            :name (s42n / name
                :op1 "占士"
                :op2 "·"
                :op3 "史唐")
            :ARG1-of (s42i3 / identity-91
                :ARG2 (s42x10 / 导演)
                :aspect state))
        :ARG1 (s42x7 / 拍摄-01
            :aspect habitual
            :quant (s42x8 / 所有)
            :place (s42x9 / 外景))
        :duration (s42t / temporal-quantity
            :mod (s42x5 / 只)
            :unit (s42x6 / 天)
            :quant 3)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43a2 / and
        :op1 (s43x / 取景-01
            :ARG1 (s43c / country
                :name (s43n / name
                    :op1 "英国"))
            :aspect habitual)
        :op2 (s43i2 / implicit-predicate
            :ARG1 (s43x8 / 其余
                :part (s43x9 / 镜头))))
    :op2 (s43x2 / 充当-01
        :ARG1 (s43p / park
            :name (s43n2 / name
                :op1 "布特"
                :op2 "公园")
            :ARG0-of (s43x3 / 位于-01
                :ARG1 (s43c3 / city
                    :name (s43n4 / name
                        :op1 "卡迪夫"))
                :aspect state))
        :ARG2 (s43c2 / city-district
            :name (s43n3 / name
                :op1 "胡佛"
                :op2 "村"))
        :aspect state)
    :op3 (s43x4 / 拍摄-01
        :ARG1 (s43x5 / 剧院)
        :place (s43c4 / city
            :name (s43n5 / name
                :op1 "朗达卡嫩塔夫"))
        :aspect habitual))

# ::snt 44
# sentence level graph:
(s44b / but-91
    :ARG1 (s44x / 拍摄-01
        :ARG1 (s44x2 / 实景
            :part-of (s44x3 / 集
                :mod (s44x4 / 这)))
        :place (s44c / country
            :name (s44n / name
                :op1 "美国"))
        :aspect habitual)
    :ARG2 (s44x5 / 修改-01
        :ARG1 (s44x6 / 距离
            :ARG0-of (s44i2 / identity-91
                :ARG1 (s44x10 / 之间
                    :op1 (s44x11 / 地标
                        :quant (s44x12 / 一些)))
                :aspect state))
        :reason (s44x7 / 考虑-01
            :ARG1 (s44x8 / 需要-01
                :ARG1 (s44x9 / 剧情)
                :aspect state)
            :aspect state)
        :aspect performance))

# ::snt 45
# sentence level graph:
(s45i2 / implicit-argument
    :example (s45a / and
        :op1 (s45h / have-reason-91
            :ARG1 (s45a2 / and
                :op1 (s45x / 看到-01
                    :ARG1 (s45x2 / 正面
                        :part-of (s45b / building
                            :name (s45n / name
                                :op1 "帝国大厦")))
                    :place (s45c / city-district
                        :name (s45n2 / name
                            :op1 "胡佛"
                            :op2 "村"))
                    :place (s45x3 / 中
                        :op1 (s45x4 / 剧))
                    :aspect state)
                :op2 (s45b2 / but-91
                    :ARG2 (s45x5 / 距离-01
                        :ARG0 (s45a3 / and
                            :op1 (s45p / park
                                :name (s45n3 / name
                                    :op1 "中央公园"))
                            :op2 s45b)
                        :ARG1 (s45x6 / 左右
                            :op1 (s45d / distance-quantity
                                :value 2
                                :unit (s45x7 / 公里)))
                        :mod (s45x11 / 事实上)
                        :aspect state)))
            :ARG2 (s45x8 / 错-01
                :ARG0 (s45x9 / 设定
                    :mod (s45x10 / 这))
                :aspect state)
            :aspect state)))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46i2 / implicit-predicate)
    :op2 (s46b / but-91
        :ARG1 (s46x / 有限-01
            :ARG1 (s46x2 / 距离-01
                :ARG0 (s46a2 / and
                    :op1 (s46w / work-of-art
                        :name (s46n / name
                            :op1 "自由"
                            :op2 "神像")
                        :place (s46x6 / 剧中))
                    :op2 (s46b2 / building
                        :name (s46n2 / name
                            :op1 "帝国大厦")))
                :aspect state)
            :aspect state
            :mod (s46x7 / 相当))
        :ARG2 (s46x3 / 距离-01
            :ARG1 (s46x5 / 两者)
            :ARG2 (s46d / distance-quantity
                :unit (s46x4 / 公里)
                :value 8)
            :aspect state
            :mod (s46x8 / 事实上))))

# ::snt 47
# sentence level graph:
(s47x / 遇到-01
    :ARG1 (s47x2 / 障碍
        :quant (s47x3 / 一些))
    :duration (s47x4 / 拍摄-01
        :ARG1 (s47x5 / 集
            :mod (s47x6 / 这))
        :aspect performance)
    :aspect state)

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48e / exist-91
        :ARG1 (s48x2 / 问题
            :ARG1-of (s48i2 / identity-91
                :ARG2 (s48b / but-91
                    :ARG1 (s48x9 / 打算-01
                        :ARG0 (s48i3 / individual-person
                            :name (s48n4 / name
                                :op1 "雷娜"))
                        :ARG1 (s48x11 / 停泊-01
                            :ARG0 (s48s / ship
                                :name (s48n3 / name
                                    :op1 "TARDIS"))
                            :ARG1 (s48x12 / 屋顶
                                :part-of (s48t / theater
                                    :name (s48n2 / name
                                        :op1 "百老汇"
                                        :op2 "剧院")))
                            :aspect process)
                        :aspect state
                        :mod (s48x10 / 原先))
                    :ARG2 (s48x3 / 改-01
                        :ARG1 (s48x8 / 地点)
                        :ARG2 (s48x7 / 下
                            :op1 (s48w / work-of-art
                                :name (s48n / name
                                    :op1 "自由"
                                    :op2 "神像")))
                        :aspect performance
                        :reason (s48x4 / 考虑-01
                            :ARG1 (s48x5 / 有限-01
                                :ARG0 (s48x6 / 资金)
                                :aspect state)
                            :aspect state)))
                :aspect state)
            :topic (s48x13 / 经费))
        :aspect state))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49i2 / implicit-predicate)
    :op2 (s49e / exist-91
        :ARG1 (s49x2 / 问题
            :ARG1-of (s49i3 / identity-91
                :ARG2 (s49x3 / 发现-01
                    :ARG0 (s49x12 / 剧组)
                    :ARG1 (s49x9 / 准备-01
                        :ARG1 (s49x10 / 手套
                            :possessor (s49i4 / individual-person
                                :name (s49n / name
                                    :op1 "格拉斯"))
                            :mod (s49x11 / 特制))
                        :aspect performance)
                    :aspect state
                    :temporal (s49x4 / 直到
                        :op1 (s49t / temporal-quantity
                            :mod (s49x5 / 前
                                :op1 (s49x6 / 拍摄-01))
                            :unit (s49x7 / 刻)
                            :value 1))
                    :mod (s49x8 / 才))
                :aspect state)
            :topic (s49x13 / 道具))
        :aspect state))

# ::snt 50
# sentence level graph:
(s50x / 要求-01
    :ARG0 (s50x2 / 剧组)
    :ARG1 (s50x3 / 演员)
    :ARG2 (s50x4 / 戴上-01
        :ARG0 s50x3
        :ARG1 (s50x5 / 手套
            :material (s50x6 / 皮制)
            :ARG1-of (s50x7 / 专用-01
                :ARG2 (s50x8 / 烧焊)
                :aspect state))
        :aspect process)
    :purpose (s50x9 / 解决-01
        :ARG1 (s50x10 / 问题
            :mod (s50x11 / 这))
        :aspect process)
    :aspect state
    :mod (s50x12 / 只能))

# ::snt 51
# sentence level graph:
(s51a / and
    :op1 (s51x / 难题
        :mod (s51x2 / 拍摄-01
            :aspect habitual)
        :ARG1-of (s51i2 / identity-91
            :ARG2 (s51x3 / 被迫-01
                :ARG1 (s51x4 / 延迟-01
                    :ARG0 (s51x5 / 拍摄-01
                        :ARG1 (s51x6 / 幕
                            :quant 1
                            :mod (s51x7 / 其中)
                            :place (s51p / park
                                :name (s51n / name
                                    :op1 "中央公园")))
                        :aspect habitual)
                    :aspect state)
                :reason (s51x8 / 不足-01
                    :ARG0 (s51x9 / 光线)
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x / 首播-01
        :ARG0 (s52c / company
            :name (s52n2 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 (s52s / show
            :name (s52n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :temporal (s52d / date-entity
            :year 2007
            :month 4
            :day 28)
        :aspect performance)
    :op2 (s52x2 / 吸引-02
        :ARG0 s52s
        :ARG1 (s52x3 / 人
            :quant 6970000)
        :ARG2 (s52x5 / 收看-01
            :aspect performance)
        :mod (s52x4 / 共)
        :aspect performance)
    :op3 (s52x6 / 名列-01
        :ARG0 s52s
        :ARG1 (s52o / ordinal-entity
            :value 7)
        :place (s52x7 / 排行榜
            :mod (s52x8 / 收视)
            :temporal (s52x9 / 星期
                :mod (s52x10 / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53i2 / identity-91
        :ARG1 (s53x6 / 得分-00
            :ARG0 (s53x7 / 集
                :mod (s53x8 / 这))
            :aspect performance)
        :ARG2 (s53s / score-entity
            :value 85
            :unit (s53x9 / 分))
        :aspect state)
    :op2 (s53x / 满意-01
        :ARG0 (s53x2 / 影评人)
        :ARG1 s53x7
        :mod (s53x5 / 大致)
        :aspect state)
    :topic (s53x3 / 指数
        :degree-of (s53x4 / 欣赏-01
            :aspect habitual)))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54x16 / 给-01
        :ARG0 (s54i5 / individual-person
            :name (s54n4 / name
                :op1 "特"
                :op2 "拉维斯"
                :op3 "·"
                :op4 "费科")
            :ARG0-of (s54h2 / have-org-role-91
                :ARG1 (s54c / company
                    :name (s54n5 / name
                        :op1 "IGN"))))
        :ARG1 (s54x18 / 集
            :mod (s54x19 / 这))
        :ARG2 (s54s / score-on-scale-91
            :ARG1 6.7
            :ARG3 10
            :ARG1-of (s54h3 / have-mod-91
                :ARG2 (s54x20 / 不过不失)
                :aspect state))
        :aspect performance)
    :op2 (s54x / 欣赏-01
        :ARG0 s54i5
        :ARG1 (s54a2 / and
            :op1 (s54x2 / 反应-01
                :ARG0 (s54x3 / 化学)
                :ARG1 (s54a3 / and
                    :op1 (s54i2 / individual-person
                        :name (s54n / name
                            :op1 "田纳特"))
                    :op2 (s54i3 / individual-person
                        :name (s54n2 / name
                            :op1 "阿吉曼")))
                :aspect performance)
            :op2 (s54x4 / 化妆-01
                :ARG1 (s54x5 / 奴隶
                    :mod (s54x6 / 猪))
                :aspect performance)
            :op3 (s54x7 / 人性化
                :mod (s54e / ethnic-group
                    :name (s54n3 / name
                        :op1 "戴"
                        :op2 "立克"))))
        :aspect state)
    :op3 (s54b / but-91
        :ARG2 (s54x8 / 直言-01
            :ARG0 s54i5
            :ARG1 (s54h / have-91
                :ARG0 s54x18
                :ARG1 (s54x12 / 地方
                    :mod (s54x13 / 合理
                        :polarity -)
                    :quant (s54x14 / 太多))
                :cause-of (s54x15 / 大打折扣-01
                    :ARG0 s54x18
                    :aspect performance)
                :aspect state)
            :temporal (s54x9 / 同时)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55x4 / 给-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "阿拉斯"
                :op2 "代尔")
            :ARG0-of (s55h / have-org-role-91
                :ARG1 (s55n2 / newspaper
                    :name (s55n3 / name
                        :op1 "影音"
                        :op2 "俱乐部")
                    :ARG1 (s55i3 / identity-91
                        :ARG2 (s55x5 / 报纸
                            :mod (s55x6 / 娱乐))
                        :aspect state))))
        :ARG1 (s55x8 / 集
            :mod (s55x9 / 这))
        :ARG2 (s55s / score-on-scale-91
            :ARG1 (s55b / b))
        :aspect performance)
    :op2 (s55x / 赞扬-02
        :ARG0 s55i2
        :ARG1 (s55a2 / and
            :op1 (s55x7 / 作用-01
                :ARG0 (s55i5 / individual-person
                    :name (s55n8 / name
                        :op1 "琼斯"))
                :place (s55x10 / 剧中)
                :aspect performance)
            :op2 (s55x2 / 演出-01
                :ARG0 (s55x3 / 配角
                    :refer-number plural)
                :aspect habitual))
        :aspect performance)
    :op3 (s55b2 / but-91
        :ARG2 (s55x11 / 表示-02
            :ARG0 s55i2
            :ARG1 (s55x12 / 不解-01
                :ARG0 s55i2
                :ARG1 (s55u / umr-unknown
                    :reason-of (s55x13 / 变成-01
                        :ARG0 (s55e / ethnic-group
                            :name (s55n4 / name
                                :op1 "戴"
                                :op2 "立克"))
                        :ARG1 (s55x14 / 人
                            :refer-number plural)
                        :ARG2 (s55x15 / 奴隶
                            :mod (s55x16 / 猪))
                        :aspect performance))
                :aspect state)
            :aspect performance))
    :op4 (s55x17 / 认为-01
        :ARG0 s55i2
        :ARG1 (s55h2 / have-reason-91
            :ARG1 (s55x18 / 严重-01
                :ARG0 (s55x19 / 歧视
                    :mod (s55x20 / 种族))
                :place (s55c / city
                    :name (s55n5 / name
                        :op1 "纽约"))
                :temporal (s55d / date-entity
                    :era 1930)
                :aspect state)
            :ARG2 (s55x21 / 成为-01
                :ARG0 (s55i4 / individual-person
                    :name (s55n7 / name
                        :op1 "罗所门")
                    :ARG0-of (s55x23 / 身为-01
                        :ARG1 (s55x24 / 黑人)
                        :aspect state))
                :ARG1 (s55x22 / 领袖
                    :place (s55c2 / city-district
                        :name (s55n6 / name
                            :op1 "胡佛"
                            :op2 "村")))
                :aspect performance)
            :aspect state)
        :aspect state))

# ::snt 56
# sentence level graph:
(s56a / and
    :op1 (s56x / 喜欢-01
        :ARG0 (s56i2 / individual-person
            :name (s56n2 / name
                :op1 "尼克"
                :op2 "·"
                :op3 "里昂斯")
            :ARG1-of (s56h / have-org-role-91
                :ARG2 (s56m / magazine
                    :name (s56n3 / name
                        :op1 "DVD"
                        :op2 "Talk"))))
        :ARG1 (s56x9 / 人
            :mod (s56e / ethnic-group
                :name (s56n / name
                    :op1 "戴"
                    :op2 "立克")))
        :aspect state)
    :op2 (s56b / but-91
        :ARG2 (s56x2 / 指-02
            :ARG0 s56i2
            :ARG1 (s56x3 / 为主-01
                :ARG0 (s56x10 / 集
                    :mod (s56x11 / 这))
                :ARG1 (s56a2 / and
                    :op1 (s56x4 / 杀戮-01
                        :aspect process)
                    :op2 (s56x5 / 逃跑-01
                        :aspect process))
                :cause-of (s56x6 / 觉得-01
                    :ARG0 (s56x7 / 人)
                    :ARG1 (s56x8 / 沉闷)
                    :aspect state)
                :aspect state)
            :aspect state)))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 认为-02
        :ARG0 (s57x3 / 作者
            :ARG0-of (s57i4 / implicit-predicate
                :ARG1 (s57b / book
                    :name (s57n4 / name
                        :op1 "谁"
                        :op2 "是"
                        :op3 "博士")
                    :ARG1-of (s57i5 / identity-91
                        :ARG2 (s57b2 / book
                            :name (s57n5 / name
                                :op1 "Who"
                                :op2 "Is"
                                :op3 "the"
                                :op4 "Doctor"))))))
        :ARG1 (s57x4 / 加入-02
            :ARG1 (s57x5 / 演员
                :mod (s57c / country
                    :name (s57n / name
                        :op1 "美国"))
                :example (s57a2 / and
                    :op1 (s57i2 / individual-person
                        :name (s57n2 / name
                            :op1 "安德鲁"
                            :op2 "·"
                            :op3 "嘉菲"))
                    :op2 (s57i3 / individual-person
                        :name (s57n3 / name
                            :op1 "赖安"
                            :op2 "·"
                            :op3 "卡恩斯"))))
            :aspect performance)
        :ARG2 (s57x6 / 事
            :value 1
            :unit (s57x7 / 件)
            :ARG0-of (s57x8 / 有趣-01))
        :aspect state)
    :op2 (s57x2 / 赞许-01
        :aspect state))

# ::snt 58
# sentence level graph:
(s58b / but-91
    :ARG1 (s58x / 欣赏-01
        :ARG0 (s58x3 / 作者)
        :ARG1 (s58a / and
            :op1 (s58x4 / 企图-01
                :ARG0 (s58e / ethnic-group
                    :name (s58n / name
                        :op1 "戴"
                        :op2 "立克"))
                :ARG1 (s58x5 / 改造-01
                    :ARG1 (s58x6 / 人类)
                    :aspect process)
                :aspect state)
            :op2 (s58x7 / 设在-01
                :ARG1 (s58x8 / 背景)
                :ARG2 (s58c / city
                    :name (s58n2 / name
                        :op1 "纽约市")
                    :temporal (s58d / date-entity
                        :era (s58x9 / 大萧条)))
                :aspect state))
        :aspect state)
    :ARG2 (s58x2 / 认为-01
        :ARG0 s58x3
        :ARG1 (s58x10 / 发挥-01
            :ARG0 (s58i2 / individual-person
                :name (s58n3 / name
                    :op1 "雷娜"))
            :ARG1 s58a
            :mod (s58x11 / 好好)
            :cause-of (s58x12 / 不足-01
                :ARG0 (s58x13 / 深度
                    :possessor (s58x14 / 故事))
                :aspect state)
            :aspect performance)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59x / 满意-01
    :ARG0 (s59p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s59x2 / 集
        :mod (s59x3 / 这))
    :mod (s59x4 / 总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
        (s1i4 :overlap s1x)
        (s1x :overlap s1d)
        (s2x2 :overlap s2x6)
        (s2x6 :overlap s2x7)
        (s2h :overlap s2x2)
        (s2x7 :overlap s2x4)
        (document-creation-time :before s2x2)
        (s3x :overlap s3x2)
        (s3x2 :overlap s3x3)
        (s3x3 :overlap s3x4)
        (s3x4 :after s3x5)
        (s3x5 :after s3x13)
        (document-creation-time :before s3x)
        (s4x :overlap s4x6)
        (s4x :overlap s4x8)
        (document-creation-time :before s4x)
        (s3x :overlap s5x2)
        (s5x2 :overlap s5x3)
        (document-creation-time :before s5x)
        (s5x2 :after s6x)
        (s6x :overlap s6x3)
        (s7x :before s7x4)
        (s7x4 :after s7x5)
        (s7x4 :overlap s7x5)
        (s7x :before s7x2)
        (s6x :after s7x)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x :after s8x3)
        (s8x3 :overlap s8x5)
        (s8x :after s9x)
        (s9x :after s9x6)
        (s9x6 :after s10x)
        (s10x :overlap s10x2)
        (s10x2 :before s10x17)
        (s10x2 :after s10x6)
        (s10x6 :overlap s10x7)
        (s10x7 :after s10x9)
        (s10x6 :overlap s10x11)
        (s10x6 :after s10x13)
        (s10x2 :after s11x)
        (s11x :overlap s11x2)
        (s11x :after s12x)
        (s12x :overlap s12x3)
        (s12x3 :overlap s12x4)
        (s12x4 :after s13x)
        (s13x :after s13x2)
        (s13x2 :overlap s13x7)
        (s13x2 :after s13x4)
        (s13x7 :overlap s13x8)
        (s13x8 :overlap s13x9)
        (s13x9 :overlap s13x13)
        (s13x7 :after s14x)
        (s14x :overlap s14x3)
        (s14x3 :after s15x)
        (s15x :overlap s15x2)
        (s15x2 :overlap s15x5)
        (s15x :overlap s15x6)
        (s15x6 :after s15x7)
        (s15x7 :overlap s15x11)
        (s15x6 :overlap s15x14)
        (s15x :after s16x)
        (s16x :overlap s16x2)
        (s16x2 :before s16x6)
        (s16x2 :overlap s16x4)
        (s16x4 :after s16x8)
        (s15x :overlap s17x)
        (s17x :overlap s17x2)
        (s17x2 :before s17x5)
        (s17x5 :overlap s17x23)
        (s17x5 :overlap s17x6)
        (s17x6 :overlap s17x11)
        (s17x11 :after s17x13)
        (s17x :overlap s17x15)
        (s17x15 :overlap s17x16)
        (s17x :after s18x)
        (s18x :overlap s18x2)
        (s18x :overlap s18x3)
        (s18x3 :overlap s18x13)
        (s18x3 :before s19x)
        (s19x :after s19x2)
        (s19x :before s19x12)
        (s19x12 :overlap s19x8)
        (s19x8 :overlap s19h3)
        (s19x8 :overlap s19x5)
        (s19x :overlap s20x)
        (document-creation-time :before s21x3)
        (s21x3 :before s21x5)
        (s21x3 :after s21x)
        (s21x :overlap s22x)
        (s22x :overlap s22x2)
        (s22x2 :overlap s22x3)
        (s22x3 :after s22x4)
        (s22x4 :overlap s22x13)
        (s22x13 :overlap s23x)
        (s23x :overlap s23x5)
        (s23x5 :overlap s23x6)
        (s22x5 :after s23x2)
        (s23x2 :before s23x9)
        (s23x9 :overlap s23x10)
        (s23x10 :after s24x)
        (s24x :after s24x2)
        (s24x2 :before s24x6)
        (s24x2 :overlap s25x)
        (s25x :after s25x4)
        (s25x :overlap s25x2)
        (s25x2 :overlap s25x7)
        (s25x9 :contained s25x7)
        (s25x2 :after s26x)
        (s26x :overlap s26x3)
        (s26x :before s26x6)
        (s26x :after s26x2)
        (s26x2 :overlap s26x8)
        (s26x8 :after s27x)
        (s27x :overlap s27x3)
        (s27x3 :before s27x6)
        (s27x3 :overlap s27x4)
        (s27x3 :after s27x8)
        (s27x8 :overlap s27x9)
        (s27x8 :before s28x)
        (s27x :overlap s28x4)
        (s27x4 :overlap s28x5)
        (s28x5 :overlap s28x6)
        (s28x :after s29x)
        (s29x :overlap s29x2)
        (s29x2 :after s29x3)
        (s29x3 :overlap s29x13)
        (s29x3 :overlap s29x8)
        (s29x8 :after s30x)
        (s30x :after s30x2)
        (s30x2 :after s30x3)
        (s30x3 :overlap s30x9)
        (document-creation-time :before s31x3)
        (s31x3 :overlap s31h2)
        (document-creation-time :before s32x)
        (s32x :overlap s32x2)
        (document-creation-time :before s33d)
        (s33x :overlap s33d)
        (document-creation-time :before s34x)
        (s34x :before s34x5)
        (s34x :overlap s34x4)
        (s34x :overlap s34x2)
        (s34x7 :overlap s34x10)
        (s34x2 :before s34x7)
        (document-creation-time :before s35x)
        (s35x :after s35x3)
        (s35x3 :after s35x4)
        (s35x4 :overlap s35x5)
        (document-creation-time :before s36x)
        (s36x :overlap s36x2)
        (s36x :overlap s36x7)
        (s36x7 :overlap s36x8)
        (s36x7 :overlap s36x13)
        (s36x13 :after s36x14)
        (document-creation-time :before s37x)
        (s37x :overlap s37x7)
        (s37x :before s37x8)
        (s36x :after s37x)
        (document-creation-time :before s38h)
        (document-creation-time :before s39x)
        (s39x :overlap s39x2)
        (s39x2 :overlap s39x19)
        (s39x19 :overlap s39x20)
        (s39x20 :overlap s39x24)
        (s39x :after s39x6)
        (document-creation-time :before s40x)
        (s40x :overlap s40x3)
        (s40x3 :overlap s40x4)
        (s40x4 :before s40x6)
        (s40x6 :overlap s40x7)
        (document-creation-time :before s41x)
        (s41x :overlap s41x6)
        (document-creation-time :before s42x)
        (s42x :overlap s42x3)
        (s42x3 :overlap s42x4)
        (s42x4 :overlap s42x7)
        (document-creation-time :before s43x)
        (s43x :overlap s43x2)
        (s43x2 :overlap s43x3)
        (s43x :overlap s43x4)
        (document-creation-time :before s44x)
        (s44x :before s44x5)
        (s44x5 :overlap s44x7)
        (s44x7 :overlap s44x8)
        (s1x :after s47x)
        (document-creation-time :before s48x9)
        (s48x9 :overlap s48x11)
        (s48x9 :after s48x3)
        (s48x3 :overlap s48x4)
        (s48x4 :overlap s48x5)
        (document-creation-time :before s49x3)
        (s49x2 :after s50x)
        (s50x :overlap s50x4)
        (s50x :overlap s50x9)
        (document-creation-time :before s51x3)
        (s51x3 :overlap s51x4)
        (s51x4 :overlap s51x5)
        (s51x3 :overlap s51x8)
        (s52d :overlap s52x)
        (document-creation-time :before s52d)
        (s52x :overlap s52x2)
        (s52x2 :overlap s52x5)
        (s52x2 :overlap s52x6)
        (document-creation-time :before s53x6)
        (s53x6 :overlap s53x)
        (document-creation-time :before s54x16)
        (s54x16 :overlap s54x)
        (s54x :overlap s54x2)
        (s54x :overlap s54x4)
        (s54x :overlap s54x8)
        (s54x8 :overlap s54h)
        (s54x8 :overlap s54x15)
        (document-creation-time :before s55x4)
        (s55x4 :overlap s55x)
        (s55x :overlap s55x7)
        (s55x :overlap s55x2)
        (s55x :overlap s55x11)
        (s55x11 :overlap s55x12)
        (s55x12 :overlap s55x13)
        (s55x11 :overlap s55x17)
        (s55x17 :overlap s55x18)
        (s55x18 :overlap s55x21)
        (s55x21 :overlap s55x23)
        (document-creation-time :before s56x)
        (s56x :overlap s56x2)
        (s56x2 :overlap s56x3)
        (s56x3 :before s56x6)
        (document-creation-time :before s57x)
        (s57x :before s57x4)
        (s57x :overlap s57x8)
        (s57x2 :overlap s58x)
        (s58x :before s58x4)
        (s58x4 :overlap s58x5)
        (s58x4 :overlap s58x7)
        (s58x :overlap s58x2)
        (s58x2 :before s58x10)
        (s58x10 :after s58x12)
        (s58x2 :overlap s59x))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x7)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2h)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x4)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x2)
        (root :modal author)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x8)
        (root :modal author)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7i4)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x3)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x3)
        (root :modal author)
        (author :full-affirmative s9i4)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (root :modal author)
        (author :full-affirmative s10i4)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x6)
        (author :full-affirmative s10i5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x17)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12x3)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :partial-affirmative s13x4)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x9)
        (author :full-affirmative s13x8)
        (author :full-affirmative s13x7)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (root :modal author)
        (author :full-affirmative s15x5)
        (author :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x6)
        (author :full-affirmative s15x7)
        (author :full-affirmative s15x11)
        (author :full-affirmative s15x16)
        (author :full-affirmative s15x17)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x8)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x2)
        (root :modal author)
        (author :full-affirmative s17x2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x23)
        (author :full-affirmative s17x5)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17x13)
        (author :full-affirmative s17x11)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x15)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19h2)
        (author :full-affirmative s19x2)
        (author :full-negative s19x7)
        (author :full-affirmative s19x12)
        (author :full-affirmative s19x10)
        (author :full-affirmative s19h3)
        (author :full-affirmative s19x8)
        (author :full-negative s19x5)
        (root :modal author)
        (author :full-affirmative s20x)
        (root :modal author)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x10)
        (author :full-affirmative s22x2)
        (author :full-negative s22x3)
        (author :full-affirmative s22x13)
        (author :full-affirmative s22x4)
        (root :modal author)
        (author :full-affirmative s23x6)
        (author :full-affirmative s23x5)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x9)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x2)
        (root :modal author)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x4)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x9)
        (author :full-affirmative s25x7)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s27x)
        (author :full-affirmative s27x6)
        (author :full-affirmative s27x4)
        (author :full-affirmative s27x3)
        (author :full-negative s27x9)
        (author :full-affirmative s27x8)
        (root :modal author)
        (author :full-affirmative s28x6)
        (author :full-affirmative s28x10)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28h)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x)
        (author :full-affirmative s29x2)
        (author :full-affirmative s29x8)
        (author :full-affirmative s29x3)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-affirmative s30x2)
        (author :full-affirmative s30x3)
        (author :full-affirmative s30x9)
        (root :modal author)
        (author :full-affirmative s31x3)
        (author :full-negative s31i2)
        (author :full-affirmative s31h2)
        (root :modal author)
        (author :full-affirmative s32i3)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-negative s33i2)
        (author :full-affirmative s33x)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33x11)
        (root :modal author)
        (author :full-affirmative s34x5)
        (author :full-affirmative s34x4)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x10)
        (author :full-affirmative s34x7)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35x10)
        (author :full-affirmative s35x3)
        (author :full-affirmative s35x5)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35h)
        (root :modal author)
        (author :full-affirmative s36x2)
        (author :full-affirmative s36x)
        (author :full-affirmative s36x8)
        (author :full-affirmative s36x7)
        (author :partial-affirmative s36x14)
        (author :neutral-affirmative s36x14)
        (author :full-affirmative s36h)
        (root :modal author)
        (author :full-affirmative s37x8)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x9)
        (root :modal author)
        (author :full-affirmative s38h)
        (root :modal author)
        (author :full-affirmative s39x2)
        (author :full-affirmative s39x)
        (author :full-affirmative s39x30)
        (author :full-affirmative s39i7)
        (author :full-affirmative s39x24)
        (author :full-negative s39x20)
        (author :full-affirmative s39x19)
        (author :full-affirmative s39h)
        (root :modal author)
        (author :full-affirmative s40x8)
        (author :full-affirmative s40x7)
        (author :full-affirmative s40x5)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x6)
        (author :full-affirmative s40x4)
        (root :modal author)
        (author :full-affirmative s41x)
        (author :full-affirmative s41x6)
        (root :modal author)
        (author :full-affirmative s42x3)
        (author :full-affirmative s42x)
        (author :full-affirmative s42i3)
        (author :full-affirmative s42x7)
        (author :full-affirmative s42x4)
        (root :modal author)
        (author :full-affirmative s43x)
        (author :full-affirmative s43x3)
        (author :full-affirmative s43x2)
        (author :full-affirmative s43x4)
        (root :modal author)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x8)
        (author :full-affirmative s44x7)
        (author :full-affirmative s44x5)
        (root :modal author)
        (author :neutral-affirmative s45x)
        (author :full-affirmative s45x5)
        (author :full-affirmative s45x8)
        (author :full-affirmative s45h)
        (root :modal author)
        (author :full-affirmative s46x2)
        (author :full-affirmative s46x)
        (author :full-affirmative s46x3)
        (root :modal author)
        (author :full-affirmative s47x4)
        (author :full-affirmative s47x)
        (root :modal author)
        (author :full-affirmative s48x5)
        (author :full-affirmative s48x4)
        (author :full-affirmative s48x12)
        (author :full-affirmative s48x11)
        (author :full-affirmative s48x8)
        (author :full-affirmative s48i3)
        (author :full-affirmative s48i2)
        (root :modal author)
        (author :full-affirmative s49x6)
        (author :full-affirmative s49x4)
        (author :full-affirmative s49i3)
        (author :full-affirmative s49i2)
        (author :full-affirmative s49x9)
        (author :full-affirmative s49x3)
        (author :full-affirmative s49e)
        (root :modal author)
        (author :full-affirmative s50x7)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50x9)
        (author :full-affirmative s50x)
        (root :modal author)
        (author :full-affirmative s51x2)
        (author :full-affirmative s51x5)
        (author :full-affirmative s51x4)
        (author :full-negative s51x8)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51i2)
        (root :modal author)
        (author :full-affirmative s52x)
        (author :full-affirmative s52x5)
        (author :full-affirmative s52x2)
        (author :full-affirmative s52x6)
        (root :modal author)
        (author :full-affirmative s53x6)
        (author :full-affirmative s53i2)
        (author :full-affirmative s53x)
        (root :modal author)
        (author :full-affirmative s54h3)
        (author :full-affirmative s54x16)
        (author :full-affirmative s54x2)
        (author :full-affirmative s54x4)
        (author :full-affirmative s54x)
        (author :full-negative s54x13)
        (author :full-affirmative s54x15)
        (author :full-affirmative s54h)
        (author :full-affirmative s54x8)
        (root :modal author)
        (author :full-affirmative s55i3)
        (author :full-affirmative s55x4)
        (author :full-affirmative s55x7)
        (author :full-affirmative s55x2)
        (author :full-affirmative s55x)
        (author :full-affirmative s55x13)
        (author :full-affirmative s55x12)
        (author :full-affirmative s55x11)
        (author :full-affirmative s55x18)
        (author :full-affirmative s55x23)
        (author :neutral-negative s55x21)
        (author :full-affirmative s55h2)
        (author :full-affirmative s55x17)
        (root :modal author)
        (author :full-affirmative s56x)
        (author :full-affirmative s56x4)
        (author :full-affirmative s56x5)
        (author :full-affirmative s56x6)
        (author :full-affirmative s56x3)
        (author :full-affirmative s56x2)
        (root :modal author)
        (author :full-affirmative s57x4)
        (author :full-affirmative s57x)
        (author :full-affirmative s57x2)
        (root :modal author)
        (author :full-affirmative s58x5)
        (author :full-affirmative s58x4)
        (author :full-affirmative s58x7)
        (author :full-affirmative s58x)
        (author :full-negative s58x10)
        (author :full-affirmative s58x12)
        (author :full-negative s58x10)
        (author :full-affirmative s58x2)
        (root :modal author)
        (author :partial-negative s59x)
        (author :partial-negative s59x))
    :coref ((s1s :same-entity s3x6)
        (s2x5 :same-entity s3x15)
        (s2i4 :same-entity s3i4)
        (s3x6 :same-entity s4x3)
        (s3s2 :same-entity s5x5)
        (s3s2 :same-entity s5x5)
        (s3x15 :same-entity s5x7)
        (s3i4 :same-entity s5i3)
        (s3b :same-entity s5b)
        (s7e :subset-of s7x9)
        (s5x7 :same-entity s7x10)
        (s3e :same-entity s7e)
        (s7x9 :same-entity s8p)
        (s7e :same-entity s8e)
        (s7x9 :same-entity s9p)
        (s8e :same-entity s9e)
        (s9i3 :same-entity s10i2)
        (s9e :same-entity s10e)
        (s10x9 :same-event s11t)
        (s10i2 :same-entity s11p)
        (s5a :same-entity s11x3)
        (s10e :same-entity s11e)
        (s11x3 :same-entity s12x5)
        (s12x2 :same-entity s13x3)
        (s11i2 :same-entity s13i3)
        (s11e :same-entity s13e)
        (s13x4 :same-event s13x10)
        (s13x3 :same-entity s14x6)
        (s10i2 :same-entity s14i2)
        (s13i2 :same-entity s14p)
        (s13e :same-entity s14e)
        (s14i2 :same-entity s15i2)
        (s14x6 :same-entity s15x3)
        (s14x3 :same-entity s15x)
        (s15x3 :same-entity s16x3)
        (s15i2 :same-entity s16i2)
        (s15e :same-entity s16e)
        (s16x :same-event s17i2)
        (s16i2 :same-entity s17i3)
        (s14b :same-entity s17b)
        (s5c :same-entity s17c)
        (s16e :same-entity s17e)
        (s17i3 :same-entity s18i2)
        (s17x14 :same-entity s18x10)
        (s18i2 :same-entity s19i2)
        (s17e :same-entity s19e)
        (s18x3 :same-event s19i3)
        (s19i2 :same-entity s20i2)
        (s19e :same-entity s20p)
        (s13i3 :same-entity s21i2)
        (s16x3 :same-entity s21x4)
        (s17b :same-entity s21b)
        (s13c2 :same-entity s21c2)
        (s21x4 :same-entity s22x6)
        (s21x5 :same-entity s22x9)
        (s17x7 :same-entity s22x11)
        (s22x6 :same-entity s23x7)
        (s21i2 :same-entity s23i3)
        (s19e :same-entity s23e)
        (s23x7 :same-entity s24x3)
        (s17x17 :same-entity s24x7)
        (s23e :same-entity s24e)
        (s24x3 :same-entity s25x3)
        (s23e :same-entity s25e)
        (s21i3 :same-entity s25i2)
        (s25e :same-entity s26e)
        (s25x3 :same-entity s26x4)
        (s19i2 :same-entity s26i2)
        (s26e :same-entity s27e)
        (s24x6 :same-event s27x6)
        (s26x4 :same-entity s27x5)
        (s26x2 :same-event s27x2)
        (s27x5 :same-entity s28x2)
        (s26i2 :same-entity s28i2)
        (s27x6 :same-event s28x10)
        (s27e2 :same-entity s28e)
        (s27e2 :same-entity s29e)
        (s28x2 :same-entity s30x6)
        (s21i3 :same-entity s30i2)
        (s23i3 :same-entity s30i3)
        (s1s :same-entity s31x)
        (s28x10 :subset-of s31x3)
        (s29e :same-entity s31e)
        (s31e :same-entity s32e)
        (s21b :same-entity s33b)
        (s1s2 :same-entity s33s2)
        (s3e :same-entity s33e)
        (s30x6 :same-entity s34x6)
        (s30i2 :same-entity s34i2)
        (s23i3 :same-entity s34i3)
        (s34x5 :same-event s34x7)
        (s34x7 :same-event s34x10)
        (s1s :same-entity s35s)
        (s35s :same-entity s36x4)
        (s36x13 :same-event s37t)
        (s36x4 :same-entity s37x14)
        (s37x14 :same-entity s38x5)
        (s37i2 :same-entity s39i3)
        (s13c2 :same-entity s39c)
        (s36i2 :same-entity s39i6)
        (s1s2 :same-entity s39x29)
        (s34i2 :same-entity s40i2)
        (s5b :same-entity s40b)
        (s33e :same-entity s40e)
        (s39h :same-event s40i4)
        (s38x5 :same-entity s41x4)
        (s6p :same-entity s41p)
        (s5b :same-entity s41b)
        (s30w :same-entity s41w)
        (s5c :same-entity s41c)
        (s39c :same-entity s43c2)
        (s1s :same-entity s44x3)
        (s40b :same-entity s45b)
        (s43c2 :same-entity s45c)
        (s41p :same-entity s45p)
        (s41w :same-entity s46w)
        (s45b :same-entity s46b2)
        (s45a :same-event s46i2)
        (s46w :same-entity s48w)
        (s28i2 :same-entity s49i4)
        (s48e :same-event s49i2)
        (s49x5 :same-entity s50x2)
        (s49x6 :same-event s50x10)
        (s45p :same-entity s51p)
        (s1s :same-entity s52s)
        (s1x :same-event s52x)
        (s52s :same-entity s53x7)
        (s53x7 :same-entity s54x18)
        (s2i7 :same-entity s54i2)
        (s2i6 :same-entity s54i3)
        (s3e :same-entity s54e)
        (s54x18 :same-entity s55x8)
        (s34i3 :same-entity s55i5)
        (s54e :same-entity s55e)
        (s54x5 :same-entity s55x15)
        (s13i2 :same-entity s55i4)
        (s45c :same-entity s55c2)
        (s55e :same-entity s56e)
        (s1s :same-entity s56x10)
        (s57x3 :same-entity s58x3)
        (s56e :same-entity s58e)
        (s5c :same-entity s58c)
        (s39i3 :same-entity s58i2)
        (s58x3 :same-entity s59p)
        (s56x10 :same-entity s59x2)))

### Differences between run 1 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: 集 :part 系列; 系列 :part show; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 电视剧; 电视剧; 电视剧 :topic 科幻; 电视剧 :place country; identity-91 :aspect state
  you have, the gold does not: 系列 :part 集; show :part 系列; show :mod 科幻; show :place country
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; identity-91 :aspect state; individual-person :subtraction and; and :op1 博士; 饰演-01 :aspect performance; and :op2 individual-person; individual-person :mod 固有; individual-person; 扮演-01 :aspect performance; 出演-01 :ARG0 individual-person; 出演-01; 出演-01 :aspect performance ... (9 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 人; 出演-00 :ARG0 人; 人; subtract-91 :ARG1 人; subtract-91; subtract-91 :ARG2 and; and :op1 饰演-01; 饰演-01 :mod 固有; 饰演-01 :aspect state; and :op2 扮演-01; 扮演-01 :aspect state; exist-91 :ARG2 戏份; 戏份 :mod 很重 ... (6 more)
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 继承-01 :aspect performance; 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 改造-01 :aspect process; 试图-01 :aspect performance; consecutive :op2 阻止-02; 阻止-02; 阻止-02 :ARG0 众人; 众人; 阻止-02 :ARG1 阴谋; 阻止-02 :mod 成功; 阻止-02 :reason 合作-01; 阻止-02 :aspect performance ... (1 more)
  you have, the gold does not: 继承-01 :aspect state; 讲述-01 :ARG1 试图-01; 改造-01 :aspect performance; 试图-01 :aspect activity; 讲述-01 :aspect state; and :op3 阻止-01; 阻止-01; 阻止-01 :ARG0 人; 人; 人 :quant 众; 众; 阻止-01 :ARG1 阴谋; 阴谋 :possessor ethnic-group; 阻止-01 :mod 成功 ... (2 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 人 :mod 共; 为主-01 :ARG0 评价; 评价
  you have, the gold does not: 收看-01 :ARG0 人; 吸引-02 :mod 共; 为主-01 :ARG0 评价-01; 评价-01; 评价-01 :aspect state
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: 提到-01 :ARG1 到-01; 到-01; 到-01 :ARG0 and; and :op1 individual-person; and :op2 博士; 到-01 :ARG1 city; 到-01 :purpose 见证-01; 到-01 :aspect performance
  you have, the gold does not: 提到-01 :ARG1 来到-01; 来到-01; 来到-01 :ARG0 and; and :op1 博士; and :op2 individual-person; 来到-01 :ARG1 city; 来到-01 :purpose 见证-01; 来到-01 :aspect performance
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91 :ARG2 出现-01
  you have, the gold does not: but-91 :ARG1 出现-01
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG1 and; and :op1 余下-01; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; person; person :refer-person 3rd; person :refer-number plural; identity-91 :aspect state; 余下-01 :aspect performance; 逃亡-01 :ARG0 人; 查明-01 :ARG0 博士
  you have, the gold does not: and :op1 发现-01; 发现-01 :ARG1 余下-01; 人 :refer-person 3rd; 余下-01 :mod 仅; 仅; 余下-01 :aspect state; 逃亡-01 :ARG0 ethnic-group
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: consecutive; consecutive :op1 掳走-01; 势力 :mod person; consecutive :op2 合成-01; 具-01 :ARG0 人; 具-01; 具-01 :ARG1 智慧; 具-01 :aspect state; 合成-01 :result 人
  you have, the gold does not: and; and :op1 掳走-01; 壮大-01 :ARG0 person; 势力 :possessor person; and :op2 合成-01; have-91 :ARG1 人; have-91; have-91 :ARG2 智慧; have-91 :aspect state; 合成-01 :ARG2 人
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: consecutive; consecutive :op1 改造-01; ordinal-entity :unit 名; identity-91 :ARG0 individual-person; identity-91 :ARG0 富商; consecutive :op2 推举-01; 推举-01 :ARG1 人类
  you have, the gold does not: and; and :op1 改造-01; 人类 :unit 名; identity-91 :ARG2 individual-person; identity-91 :ARG2 富商; 改造-01 :mod 已; 已; and :op2 推举-01; 推举-01 :ARG1 individual-person
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: 感觉-01 :ARG0 individual-person; identity-91 :ARG0 感情; 感觉-01 :aspect performance; 当上-01 :ARG0 individual-person; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG0 认为-01; 认为-01 :ARG0 individual-person; 拥有-01 :ARG0 individual-person; individual-person; 感情; 拥有-01 :aspect process; have-reason-91 :ARG1 提倡-01; 提倡-01 :ARG0 individual-person ... (16 more)
  you have, the gold does not: 感觉-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG2 感情; 当上-01 :ARG0 person; 感觉-01 :quote 称-02; 感觉-01 :aspect state; and :op2 认为-01; 认为-01 :ARG0 person; 拥有-01 :ARG0 ethnic-group; 拥有-01 :quote 认为-01; 拥有-01 :aspect state; and :op3 提倡-01 ... (8 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 人 :example and; 合成-01 :result 人; 合成-01 :aspect process; 打算-01 :purpose thing; 打算-01 :aspect endeavor
  you have, the gold does not: include-91 :ARG2 人; include-91; include-91 :ARG1 and; 合成-01 :ARG2 人; 合成-01 :aspect performance; 打算-01 :reason thing; 打算-01 :aspect activity
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: 同意-01 :aspect performance; and :op2 协助-02
  you have, the gold does not: 同意-01 :aspect state; and :op2 利用-01; 利用-01; 利用-01 :ARG0 博士; 利用-01 :ARG1 协助-02; 利用-01 :aspect performance
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; 回到-01 :ARG1 city-district; city-district; city-district :name name; consecutive :op2 告诉-01; 发动-01 :aspect process; consecutive :op3 but-91; 认为-01 :ARG0 s13i2; s13i2; 认为-01 :ARG1 可-02; 可-02; 可-02 :ARG0 化解-01; 化解-01 :manner 谈判-01 ... (2 more)
  you have, the gold does not: but-91 :ARG1 告诉-01; 发动-01 :quote 告诉-01; 发动-01 :aspect performance; 告诉-01 :temporal 回到-01; 回到-01 :ARG0 and; 回到-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 化解-01; 危机 :quant 1; 化解-01 :medium 谈判-01; 化解-01 :quote 认为-01; 化解-01 :aspect performance ... (1 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: 实验室 :place building; and :manner 不料; 不料
  you have, the gold does not: 杀害-01 :mod 也; 也; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; ethnic-group :quant 一众; 一众; building :part 实验室; name; 带到-01 :mod 则; 则
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: 继续-01 :ARG0 individual-person; 计划 :mod 合成-01; 合成-01 :aspect process; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op2 退而求其次-01; 退而求其次-01; 退而求其次-01 :ARG0 individual-person; 退而求其次-01 :aspect performance; and :op3 consecutive; consecutive; consecutive :op1 到-01; 到-01; 到-01 :ARG0 and ... (18 more)
  you have, the gold does not: 计划 :topic 合成-01; 合成-01 :aspect performance; 游说-01 :aspect activity; 继续-01 :aspect activity; and :op2 指-01; 指-01; 指-01 :ARG0 individual-person; 指-01 :ARG1 and; and :op1 来到-01; 来到-01; 来到-01 :ARG0 person; 来到-01 :ARG1 星球; 来到-01 :companion 人; 人 ... (19 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna; dna :possessor ethnic-group; 人 :mod planet; planet; planet :name name; name; name :op1 "地球"; 死-01 :ARG0 人; 死-01 :mod 已; 成为-01 :ARG2 注入-01; 协助-02 :aspect endeavor
  you have, the gold does not: 注入-01 :ARG0 individual-person; 人 :mod 地球; 地球; 死-01 :ARG1 人; 人 :mod 已; 注入-01 :ARG1 DNA; DNA; DNA :possessor ethnic-group; 协助-02 :aspect performance; and :op3 令-01; 令-01; 令-01 :ARG1 人; 令-01 :ARG2 成为-01; 令-01 :aspect performance
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程; 工程 :mod 基因; 基因; 需要-03 :aspect state; have-reason-91 :ARG2 and; 以-01 :ARG0 person; 以-01 ... (26 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 解释-01; 解释-01 :ARG1 have-reason-91; have-reason-91 :ARG1 and; 建立-01 :place city; 建立-01 :manner 身份; 身份 :possessor 业主; 特别-01 :ARG0 接收器; 特别-01; 特别-01 :aspect state; 安装-01 :purpose 变成-01; 人类 :mod 这; 这 ... (27 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :temporal 时; 时; 时 :mod 这; 这; 人 :refer-number plural; 等待-01 :temporal 正在; 正在; 发现-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG0 基因; 基因
  you have, the gold does not: 完成-01 :ARG1 基因工程; 基因工程; 完成-01 :temporal 这时; 这时; 完成-01 :aspect performance; 人 :quant 众; 众; 来临-01 :aspect performance; 等待-01 :aspect process; 发现-01 :ARG1 出现-01; 出现-01; 出现-01 :ARG0 基因; 出现-01 :ARG1 异常; 异常 ... (2 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; 变成-01 :aspect process; 怀疑-01 :ARG0 其余; 其余 :part ethnic-group; 认为-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG0 态度 ... (5 more)
  you have, the gold does not: 怀疑-01 :ARG0 ethnic-group; 其余 :ARG1 ethnic-group; 怀疑-01 :mod 已; 已; 认为-01 :ARG1 and; and :op1 软; 软 :ARG0 态度; 态度 :possessor individual-person; and :op2 格格不入-01; 格格不入-01 :ARG0 态度; 格格不入-01 :ARG1 作风; 作风 :possessor ethnic-group; and :quote 认为-01; and :op3 动-01 ... (18 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00; 制伏-00 :ARG0 person; 制伏-00 :ARG1 individual-person; 制伏-00 :temporal 同时; 制伏-00 :mod 还; 制伏-00 :aspect performance
  you have, the gold does not: 制伏-01; 制伏-01 :ARG0 person; 制伏-01 :ARG1 individual-person; 制伏-01 :mod 还; 制伏-01 :temporal 同时; 制伏-01 :aspect performance
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; 明白-01 :ARG1 指示-02; 指示-02; 指示-02 :ARG0 博士; 指示-02 :aspect performance; 指示-02 :place city-district; city-district; city-district :name name; 明白-01 :aspect state; consecutive :op2 走到-01; 走到-01; 走到-01 :ARG0 and; 走到-01 :ARG1 天台 ... (2 more)
  you have, the gold does not: 明白-01 :ARG1 指示; 指示; 指示 :possessor 博士; 指示 :recipient individual-person; 指示 :temporal 此前; 此前; 指示 :place human-settlement; human-settlement; human-settlement :name name; 明白-01 :aspect performance; consecutive :op2 来到-01; 来到-01; 来到-01 :ARG0 and; and :op2 individual-person ... (5 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: 赶到-01 :temporal 时; 时; 时 :mod 这; 这; 试图-01 :ARG1 拆走; 拆走; 拆走 :ARG0 博士; 拆走 :ARG1 接收器; 拆走 :aspect process; 试图-01 :aspect performance; and :op3 成功-01; 成功-01 :ARG0 拆走; and :op4 击-01; 击-01 :result 昏倒-01 ... (1 more)
  you have, the gold does not: 赶到-01 :temporal 这时; 这时; 试图-01 :ARG1 拆-01; 拆-01; 拆-01 :ARG0 博士; 拆-01 :ARG1 接收器; 拆-01 :aspect performance; 试图-01 :aspect activity; and :op3 昏倒-01; 昏倒-01 :reason 击-01; 昏倒-01 :substitute 成功-01; 成功-01 :ARG0 博士; 昏倒-01 :aspect performance
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: consecutive; consecutive :op1 派出-01; 派出-01 :ARG1 试图-01; 杀掉-01 :aspect process; 试图-01 :aspect endeavor; consecutive :op2 幸免于难-01; 幸免于难-01 :reason and; and :op1 出手-01; 出手-01; 出手-01 :ARG0 individual-person; 出手-01 :aspect performance; and :op2 相救-00; 相救-00; 相救-00 :ARG0 individual-person ... (2 more)
  you have, the gold does not: and :op1 派出-01; 派出-01 :ARG2 试图-01; 杀掉-01 :aspect performance; 试图-01 :aspect activity; and :op2 幸免于难-01; 幸免于难-01 :cause 救-01; 救-01; 救-01 :ARG0 individual-person; 救-01 :ARG1 博士; 救-01 :manner 出手; 出手; 救-01 :aspect performance; 幸免于难-01 :aspect performance
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: 后 :ARG0 不久; 醒来-01 :aspect state; 改造-01 :ARG1 人们; 人们
  you have, the gold does not: 后 :op1 不久; 醒来-01 :aspect performance; 改造-01 :ARG1 人; 人; 人 :refer-number plural; 改造-01 :aspect performance; 意识-01 :aspect performance
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 改造-01 :aspect process; have-reason-91 :ARG1 诱使-00; 诱使-00; 诱使-00 :ARG0 博士; 诱使-00 :ARG1 ethnic-group; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 诱使-00 :ARG2 来到-01; name; 诱使-00 :aspect endeavor
  you have, the gold does not: consecutive; consecutive :op1 深信-01; 改造-01 :aspect performance; consecutive :op2 诱使-01; 诱使-01; 诱使-01 :ARG0 博士; 诱使-01 :ARG1 ethnic-group; 诱使-01 :ARG2 来到-01; 诱使-01 :aspect performance
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; consecutive :op2 舍身取命-00; 舍身取命-00; 舍身取命-00 :ARG0 individual-person; consecutive :op3 救-01; 救-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1
  you have, the gold does not: and; and :op1 试图-01; 杀死-01 :aspect performance; 发现-01 :aspect performance; 试图-01 :aspect activity; and :op2 救-01; 救-01 :manner 舍身; 舍身; 救-01 :aspect performance
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01; 见-01 :ARG0 ethnic-group; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 攻击-01 :aspect process; 令-01 :aspect endeavor; but-91 :ARG1 开火-01
  you have, the gold does not: but-91 :ARG1 令-01; 攻击-01 :aspect performance; 令-01 :aspect performance; but-91 :ARG2 开火-01
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: 加入-02 :ARG2 基因; 领主 :part 基因; 加入-02 :causer have-91; have-91 :ARG0 ethnic-group; have-91 :ARG1 意识; 意识 :mod 反抗-01; 反抗-01 :aspect habitual; 加入-02 :temporal 协助-02; 进入-01 :ARG1 工程; 工程; 工程 :mod 基因; 基因
  you have, the gold does not: have-reason-91 :ARG1 implicit-predicate; implicit-predicate; 加入-02 :ARG1 基因; 基因 :possessor 领主; 加入-02 :temporal 时; 时; 时 :op1 协助-02; 协助-02 :ARG0 博士; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 基因工程; 基因工程; 进入-01 :aspect performance; 加入-02 :mod 还; 还 ... (7 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: consecutive; consecutive :op1 不敌-01; 不敌-01; 不敌-01 :ARG0 ethnic-group; 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 不敌-01 :aspect state; consecutive :op2 全军覆没-01; 全军覆没-01; 全军覆没-01 :mod 几乎; 全军覆没-01 :aspect state; consecutive :op3 决定-01 ... (7 more)
  you have, the gold does not: and; and :op1 敌-01; 敌-01; 敌-01 :ARG0 ethnic-group; 敌-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :ARG0 火力; 火力 :mod 强劲; 袭击-01 :aspect performance; 敌-01 :polarity -; 敌-01 :aspect state; and :op2 全军覆没-00; 全军覆没-00; 全军覆没-00 :ARG0 ethnic-group ... (16 more)
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: 人 :example and; 乘坐-01 :aspect state
  you have, the gold does not: include-91 :ARG2 人; include-91; include-91 :ARG1 and; 乘坐-01 :aspect performance
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: ordinal-entity :unit 次; 次; have-91 :ARG0 ethnic-group; have-91 :ARG1 计划; have-91 :place show
  you have, the gold does not: have-91 :ARG1 ethnic-group; have-91 :ARG2 计划; have-91 :topic show
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 目睹-01 :mod 亲眼; 目睹-01 :aspect state
  you have, the gold does not: 目睹-01 :ARG0 implicit-argument; implicit-argument; 目睹-01 :manner 亲眼; 目睹-01 :mod 就; 就; 目睹-01 :topic 集; 集; 系列 :part 集; 系列; 系列 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 8; 目睹-01 :aspect performance
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: show :part 剧集; name :op1 异世; 异世; name :op2 奇人; 奇人; show :ord ordinal-entity; ordinal-entity :unit 部; 为-02 :ARG0 show; 为-02; 为-02 :ARG1 背景; 为-02 :ARG2 building; 为-02 :aspect state; and :op2 到-01; 到-01 ... (7 more)
  you have, the gold does not: 剧集 :ord ordinal-entity; 剧集 :unit 部; 剧集 :topic show; name :op1 "异世"; name :op2 "奇人"; 作为-01 :ARG0 剧集; 作为-01; 作为-01 :ARG1 building; 作为-01 :ARG2 背景; 作为-01 :aspect state; and :op2 来到-01; 来到-01; 来到-01 :ARG0 implicit-argument; implicit-argument ... (7 more)
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; name :op1 "塔罗拉"; consecutive :op2 指-02; 指-02; 指-02 :ARG0 individual-person; 指-02 :ARG1 相识-01; 相识-01 :ARG0 and; and :op1 individual-person; and :op2 博士; identity-91 :ARG1 相识-01; identity-91 :ARG2 事; identity-91; ordinal-entity :unit 次 ... (4 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 and; and :op1 问-01; name :op1 "塔罗"; name :op2 "拉"; and; and :op2 指-01; 指-01; 指-01 :ARG0 individual-person; 指-01 :ARG1 相识-01; 相识-01 :ARG0 person; person; person :refer-person 3rd ... (10 more)
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: show :part 剧本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 出任-01 :ARG1 编剧-00; 编剧-00; 编剧-00 :ARG1 show; 编剧-00 :aspect habitual; 出任-01 :aspect state; have-reason-91 :ARG1 交由-01; 交由-01; 交由-01 :ARG2 负责-01; 负责-01 :ARG1 剧本; 集 :part 剧本 ... (3 more)
  you have, the gold does not: 剧本 :possessor show; but-91 :ARG2 and; and; and :op1 出任-01; 出任-01 :ARG1 编剧; 编剧; 编剧 :possessor show; 出任-01 :aspect performance; and :op2 交-01; 交-01; 交-01 :ARG1 剧本; 剧本 :possessor 集; 交-01 :ARG2 人; 人 ... (3 more)
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: 安排-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG1 背景; 设在-01 :ARG2 date-entity; 设在-01 :aspect state; have-reason-91 :ARG0 认为-01; 侧重-01 :ARG1 系列; 侧重-01 :ARG2 and; 侧重-01 :mod 过于; 认为-01 :ARG0 individual-person; 吸引-01 :ARG0 剧集; 吸引-01 :aspect state; have-reason-91 :aspect state
  you have, the gold does not: 安排-01 :ARG1 设-01; 设-01; 设-01 :ARG1 背景; 设-01 :ARG2 date-entity; 设-01 :aspect state; 安排-01 :temporal 同时; 同时; 认为-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 吸引-01 :ARG0 制作-01; 制作-01; 制作-01 :ARG1 剧集 ... (14 more)
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 电影 :temporal 旧时; 观看-01 :aspect habitual; 为-02 :cause 观看-01; 为-02; 为-02 :ARG0 individual-person; 为-02 :ARG1 背景; 背景; 背景 :mod 时代; 时代; 背景 :possessor 集; 为-02 :ARG2 date-entity; date-entity; date-entity :era 大萧条; 为-02 :temporal 最终 ... (1 more)
  you have, the gold does not: and; and :op1 观看-01; 电影 :mod 旧时; 观看-01 :aspect performance; and :op2 包括-01; and :op3 令-01; 令-01; 令-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 令-01 :ARG1 individual-person; 令-01 :ARG2 作为-01; 作为-01 ... (10 more)
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91; have-91 :ARG0 and; have-91 :ARG1 出入; have-91 :aspect state
  you have, the gold does not: exist-91; exist-91 :ARG1 and; exist-91 :ARG2 出入; exist-91 :aspect state
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument :example have-reason-91; have-reason-91 :ARG1 but-91; 打算-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG0 individual-person; 设在-01 :ARG1 背景; 设在-01 :ARG2 内; 设在-01 :aspect state; 打算-01 :aspect state; but-91 :ARG2 认为-01; identity-91 :ARG0 individual-person; identity-91 :ARG1 and; and :op1 制作人; 制作人 ... (20 more)
  you have, the gold does not: implicit-argument :example but-91; 打算-01 :ARG1 设-01; 设-01; 设-01 :ARG0 individual-person; 设-01 :ARG1 背景; 设-01 :ARG2 内; 设-01 :aspect performance; 打算-01 :temporal 起初; 起初; 打算-01 :aspect activity; but-91 :ARG2 have-reason-91; have-reason-91 :ARG1 改-01; 改-01; 改-01 :ARG0 individual-person ... (19 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: 发现-01 :ARG0 情节; name :op1 "塔罗拉"; 装满-01 :ARG2 building; 装满-01 :ARG1 失败品; 失败品; 实验-01 :ARG1 失败品; identity-91 :ARG0 实验-01; identity-91; identity-91 :ARG1 改造-01; 改造-01 :ARG2 人
  you have, the gold does not: 情节 :topic 发现-01; name :op1 "塔罗"; name :op2 "拉"; 笼子 :quant 1; 笼子 :unit 个; 个; 装满-01 :ARG1 笼子; 装满-01 :ARG2 品; 品; 失败-01 :ARG1 品; 失败-01; 失败-01 :aspect state; 品 :topic 实验-01; 实验-01 :ARG1 改造-01 ... (3 more)
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 包括-01 :ARG0 镜头
  you have, the gold does not: 取景-01 :ARG0 镜头; 取景-01 :mod 都; 都; 取景-01 :aspect performance; and :op2 包括-01; 包括-01 :ARG0 city
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91 :ARG0 众多-01; 拍摄-01 :aspect habitual; but-91 :ARG1 完成-01; 拍摄-01 :aspect habitual; 拍摄-01 :place 外景; temporal-quantity :mod 只
  you have, the gold does not: but-91 :ARG1 众多-01; 拍摄-01 :aspect performance; but-91 :ARG2 完成-01; 拍摄-01 :mod 外景; 拍摄-01 :aspect performance; 完成-01 :mod 只; 完成-01 :mod 就; 就
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and :op1 and; and; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 充当-01 :ARG1 park; 位于-01 :ARG0 park; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state; 充当-01 :ARG2 city-district; city-district; city-district :name name ... (2 more)
  you have, the gold does not: 取景-01 :ARG0 其余; 取景-01 :mod 则; 则; 取景-01 :aspect performance; 充当-01 :ARG0 park; park :place city; 充当-01 :ARG2 human-settlement; human-settlement; human-settlement :name name; name :op1 "朗"; name :op2 "达喀尔嫩"; name :op3 "塔夫"; 拍摄-01 :aspect performance
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: 拍摄-01 :ARG1 实景; 集 :part 实景; 拍摄-01 :aspect habitual; identity-91 :ARG0 距离; identity-91; identity-91 :ARG1 之间; 之间; 之间 :op1 地标; identity-91 :aspect state; 修改-01 :reason 考虑-01; 考虑-01; 考虑-01 :ARG1 需要-01; 需要-01 :ARG1 剧情; 考虑-01 :aspect state
  you have, the gold does not: 拍摄-01 :ARG1 集; 拍摄-01 :manner 实景; 拍摄-01 :aspect performance; 距离 :part 地标; 修改-01 :reason 需要-01; 需要-01 :ARG0 剧情
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument :example and; and :op1 have-reason-91; have-reason-91 :ARG1 and; 看到-01 :place city-district; city-district; city-district :name name; name :op1 "胡佛"; name :op2 "村"; and :op2 but-91; but-91; but-91 :ARG2 距离-01; 距离-01; 距离-01 :ARG0 and; and ... (9 more)
  you have, the gold does not: implicit-argument :example have-reason-91; have-reason-91 :ARG1 错-01; have-reason-91 :ARG2 and; 看到-01 :manner 清楚; 清楚; and :op2 identity-91; identity-91; identity-91 :ARG1 距离; 距离; 距离 :part and; and :op2 大厦; 大厦; 大厦 :mod 这; 这 ... (5 more)
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: 有限-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG0 and; work-of-art :place 剧中; 剧中; 距离-01 :aspect state; 有限-01 :mod 相当; but-91 :ARG2 距离-01; 距离-01; 距离-01 :ARG1 两者; 距离-01 :ARG2 distance-quantity; distance-quantity :value 8; 距离-01 :aspect state; 距离-01 :mod 事实上
  you have, the gold does not: 有限-01 :ARG0 距离; 距离; 距离 :part and; 距离 :place 剧; 剧; 有限-01 :degree 相当; but-91 :ARG2 identity-91; identity-91; identity-91 :ARG1 距离; 距离; 距离 :part 两者; identity-91 :ARG2 distance-quantity; distance-quantity :quant 8; identity-91 :mod 事实上 ... (1 more)
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01 :duration 拍摄-01; 拍摄-01 :ARG1 集; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :ARG0 过程; 过程; 过程 :topic 拍摄-01; 过程 :possessor 集; 遇到-01 :aspect performance
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and :op1 exist-91; exist-91; exist-91 :ARG1 问题; identity-91 :ARG1 问题; identity-91 :ARG2 but-91; theater :part 屋顶; theater; theater :name name; name :op1 "百老汇"; name :op2 "剧院"; 停泊-01 :aspect process; 打算-01 :aspect state; 打算-01 :mod 原先; name ... (5 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 implicit-argument; implicit-argument; identity-91 :ARG2 问题; identity-91 :mod 首先; 首先; and :op2 but-91; 剧院 :part 屋顶; 剧院; 剧院 :place 百老汇; 百老汇; 停泊-01 :aspect performance; 打算-01 :temporal 原先; 打算-01 :aspect activity ... (4 more)
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and :op2 exist-91; exist-91; exist-91 :ARG1 问题; identity-91 :ARG1 问题; identity-91 :ARG2 发现-01; 发现-01 :aspect state; 直到 :op1 temporal-quantity; temporal-quantity; temporal-quantity :mod 前; temporal-quantity :unit 刻; 刻; temporal-quantity :value 1; exist-91 :aspect state
  you have, the gold does not: and :op2 and; and; and :op1 identity-91; identity-91 :ARG1 implicit-argument; implicit-argument; identity-91 :ARG2 问题; and :op2 发现-01; 准备-01 :ARG0 剧组; 准备-01 :polarity -; 直到 :op1 前; 拍摄-01 :aspect performance; 发现-01 :aspect performance
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 要求-01 :ARG1 演员; 要求-01 :ARG2 戴上-01; 手套 :material 皮制; 皮制; 专用-01 :ARG1 手套; 专用-01; 专用-01 :ARG2 烧焊; 专用-01 :aspect state; 戴上-01 :aspect process; 要求-01 :purpose 解决-01; 解决-01 :aspect process; 要求-01 :aspect state ... (2 more)
  you have, the gold does not: 要求-02; 要求-02 :ARG0 剧组; 要求-02 :ARG1 演员; 要求-02 :ARG2 戴上-01; 手套 :material 皮; 皮; 手套 :mod 专用; 专用; 专用 :topic 烧焊; 戴上-01 :aspect performance; 要求-02 :mod 只; 只; 要求-02 :purpose 解决-01; 解决-01 :ARG0 剧组 ... (2 more)
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and :op1 难题; 难题 :mod 拍摄-01; 拍摄-01 :aspect habitual; identity-91 :ARG1 难题; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 幕; 幕 :mod 其中; 拍摄-01 :aspect habitual; 延迟-01 :aspect state; 被迫-01 :reason 不足-01 ... (1 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 and; and; and :op1 identity-91; identity-91 :ARG1 implicit-argument; implicit-argument; identity-91 :ARG2 难题; 难题 :topic 拍摄-01; 拍摄-01 :aspect performance; identity-91 :mod 还; 还; and :op2 延迟-01; 延迟-01 :ARG0 幕 ... (5 more)
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: 吸引-02 :ARG0 show; 名列-01 :ARG0 show; 名列-01 :ARG1 ordinal-entity; 名列-01 :place 排行榜; 排行榜; 排行榜 :mod 收视; 收视; 排行榜 :temporal 星期
  you have, the gold does not: 吸引-02 :ARG0 集; 集; 集 :mod 这; 这; 收看-01 :ARG0 人; 名列-01 :ARG0 集; 名列-01 :ARG1 第; 第; 第 :ord ordinal-entity; 名列-01 :place 榜; 榜; 榜 :mod 收视排行; 收视排行; 星期 :part 榜
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: 得分-00 :aspect performance; 满意-01 :ARG0 影评人; 影评人; 满意-01 :mod 大致; and :topic 指数; 欣赏-01 :degree 指数; 欣赏-01 :aspect habitual
  you have, the gold does not: 得分-00 :aspect state; identity-91 :topic 方面; 方面; 方面 :op1 指数; 指数 :topic 欣赏-01; 欣赏-01 :aspect state; 满意-01 :ARG0 人; 人; 影评-00 :ARG0 人; 影评-00; 影评-00 :aspect habitual; 满意-01 :manner 大致
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 company; company; company :name name; name :op1 "IGN"; have-mod-91 :ARG1 score-on-scale-91; have-mod-91; have-mod-91 :ARG2 不过不失; have-mod-91 :aspect state; and :op1 反应-01; 反应-01; 反应-01 :ARG0 化学; 反应-01 :ARG1 and; 反应-01 :aspect performance ... (19 more)
  you have, the gold does not: but-91 :ARG1 and; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 magazine; magazine; magazine :name name; name :op1 "《"; name :op2 "IGN"; name :op3 "》"; score-on-scale-91 :mod 不过不失; and :op1 反应; 反应; 反应 :mod 化学; 反应 :possessor and; and :op2 化妆 ... (27 more)
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 newspaper; name :op1 "影音"; name :op2 "俱乐部"; newspaper :ARG1 identity-91; identity-91 :ARG2 报纸; 报纸; 报纸 :mod 娱乐; 娱乐; 给-01 :ARG2 score-on-scale-91; score-on-scale-91; score-on-scale-91 :ARG1 b; b; and :op2 赞扬-02 ... (40 more)
  you have, the gold does not: but-91 :ARG1 and; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 newspaper; name :op1 "《"; name :op2 "影音"; name :op3 "俱乐部"; name :op4 "》"; 给-01 :ARG2 score-entity; score-entity; score-entity :value "B"; and :op2 赞扬-01; 赞扬-01; 赞扬-01 :ARG0 individual-person; 赞扬-01 :ARG1 and ... (39 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and :op1 喜欢-01; name :op1 "DVD"; name :op2 "Talk"; and :op2 but-91; but-91 :ARG2 指-02; 指-02; 指-02 :ARG0 individual-person; 指-02 :ARG1 为主-01; and; and :op1 杀戮-01; 杀戮-01; 杀戮-01 :aspect process; and :op2 逃跑-01; 逃跑-01 ... (5 more)
  you have, the gold does not: but-91 :ARG1 喜欢-01; name :op1 "《"; name :op2 "DVD"; name :op3 "Talk"; name :op4 "》"; but-91 :ARG2 指-01; 指-01; 指-01 :ARG0 individual-person; 指-01 :ARG1 为主-01; and :op1 杀戮; 杀戮; and :op2 逃跑; 逃跑; 为主-01 :quote 指-01 ... (12 more)
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; identity-91 :ARG1 book; identity-91 :ARG2 book; book; book :name name; name :op1 "Who"; name :op2 "Is"; name :op3 "the"; name :op4 "Doctor" ... (6 more)
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :ARG0 作者; 认为-01 :ARG1 identity-91; identity-91 :ARG1 加入-02; 演员 :place country; and :op3 等; 等; identity-91 :ARG2 事; 事 :quant 1; 有趣-01 :aspect state; identity-91 :quote 认为-01; identity-91 :aspect state; 认为-01 :topic book ... (4 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: and :op1 企图-01; 企图-01; 企图-01 :ARG0 ethnic-group; 企图-01 :ARG1 改造-01; 改造-01 :aspect process; 企图-01 :aspect state; and :op2 设在-01; 设在-01; 设在-01 :ARG1 背景; 设在-01 :ARG2 city; city :temporal date-entity; date-entity; date-entity :era 大萧条; 设在-01 :aspect state ... (3 more)
  you have, the gold does not: and :op1 试图-01; 试图-01; 试图-01 :ARG0 ethnic-group; 试图-01 :ARG1 改造-01; 改造-01 :ARG0 ethnic-group; 改造-01 :aspect performance; 试图-01 :aspect activity; and :op2 设-01; 设-01; 设-01 :ARG1 背景; 设-01 :ARG2 city; city :mod 大萧条; 设-01 :aspect state; 欣赏-01 :mod 还 ... (13 more)
Sentence 59 (总括 而言 ， 他 不 太 满意 这集 。)
  the gold has, you do not: 满意-01 :mod 总括而言; 总括而言
  you have, the gold does not: 满意-01 :polarity -; 满意-01 :degree 太; 太; 满意-01 :mod 总括; 总括
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before date-entity(s1)); (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 重-02(s2)); (author :full-affirmative have-91(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (讲述-01(s3) :overlap 试图-01(s3)); (试图-01(s3) :overlap 改造-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (author :full-affirmative 阻止-02(s3)); (show(s1) :same-entity 集(s3)); (人(s2) :same-entity 博士(s3)); (individual-person(s2) :same-entity individual-person(s3)); (吸引-02(s4) :overlap 收看-01(s4)); (吸引-02(s4) :overlap 为主-01(s4)); (document-creation-time :before 吸引-02(s4)); (继承-01(s3) :overlap 到-01(s5)); (到-01(s5) :overlap 见证-01(s5)); (author :full-affirmative 到-01(s5)) ... (449 more)
  you have, the gold does not: (document-creation-time :before 播放-01(s1)); (document-creation-time :overlap identity-91(s1)); (date-entity(s1) :contained 播放-01(s1)); (document-creation-time :overlap exist-91(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 饰演-01(s2)); (document-creation-time :overlap 继承-01(s3)); (author :full-affirmative 阻止-01(s3)); (show(s1) :same-entity show(s3)); (集(s1) :same-entity 集(s3)); (document-creation-time :overlap 为主-01(s4)); (author :full-affirmative 评价-01(s4)); (author :full-affirmative 来到-01(s5)); (author :full-affirmative 落成-01(s5)); (提到-01(s5) :after 出现-01(s6)); (查明-01(s7) :before 发现-01(s7)); (博士(s5) :same-entity 发现-01(s7)); (查明-01(s7) :same-event 落成-01(s5)); (发现-01(s7) :after 掳走-01(s8)); (ethnic-group(s7) :same-entity person(s8)); (改造-01(s9) :after 称-02(s10)); (称-02(s10) :full-affirmative 感觉-01(s10)); (称-02(s10) :full-affirmative 当上-01(s10)); (认为-01(s10) :full-affirmative 拥有-01(s10)); (认为-01(s10) :full-affirmative 进步-01(s10)); (author :full-affirmative 合-01(s10)); (称-02(s10) :after 打算-01(s11)); (打算-01(s11) :unspecified 合成-01(s11)) ... (161 more)

### Differences between run 2 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: 集 :part 系列; 系列 :part show; identity-91 :ARG1 show; identity-91; identity-91 :ARG2 电视剧; 电视剧; 电视剧 :topic 科幻; 电视剧 :place country; identity-91 :aspect state
  you have, the gold does not: 系列 :part 集; show :part 系列; show :place country; show :mod 科幻
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; identity-91 :aspect state; individual-person :subtraction and; and :op1 博士; 饰演-01 :aspect performance; and :op2 individual-person; individual-person :mod 固有; individual-person; 扮演-01 :aspect performance; 出演-01 :ARG0 individual-person; 出演-01; 出演-01 :aspect performance ... (9 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 人; 出演-00 :ARG0 人; 人; 出演-00 :aspect state; exist-91 :ARG2 戏份; 戏份 :mod 重; 重; 重 :degree intensifier; exist-91 :topic 演员; exist-91 :mod 也; subtract-91 :ARG1 exist-91; subtract-91; subtract-91 :ARG2 and ... (7 more)
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 改造-01 :aspect process; 试图-01 :aspect performance; consecutive :op2 阻止-02; 阻止-02; 阻止-02 :ARG0 众人; 众人; 阻止-02 :ARG1 阴谋; 阻止-02 :mod 成功; 阻止-02 :reason 合作-01; 阻止-02 :aspect performance; 讲述-01 :aspect performance
  you have, the gold does not: 讲述-01 :ARG1 试图-01; 改造-01 :aspect performance; 试图-01 :aspect state; 讲述-01 :aspect state; and :op3 阻止-01; 阻止-01; 阻止-01 :ARG0 人; 人; 人 :quant 众; 众; 阻止-01 :ARG1 阴谋; 阴谋 :possessor ethnic-group; 阻止-01 :mod 成功; 阻止-01 :manner 合作-01 ... (1 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: and :op1 吸引-02; 吸引-02; 吸引-02 :ARG0 集; 吸引-02 :ARG1 人; 人 :mod 共; 吸引-02 :ARG2 收看-01; 吸引-02 :temporal 最终; 吸引-02 :aspect performance; 为主-01 :ARG0 评价; 评价
  you have, the gold does not: and :op1 吸引-01; 吸引-01; 吸引-01 :ARG0 集; 吸引-01 :ARG1 人; 收看-01 :ARG0 人; 吸引-01 :temporal 最终; 吸引-01 :mod 共; 吸引-01 :aspect performance; 为主-01 :ARG0 评价-01; 评价-01; 评价-01 :aspect state
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: 提到-01 :ARG1 到-01; 到-01; 到-01 :ARG0 and; and :op1 individual-person; and :op2 博士; 到-01 :ARG1 city; 到-01 :purpose 见证-01; 到-01 :aspect performance
  you have, the gold does not: 提到-01 :ARG1 来到-01; 来到-01; 来到-01 :ARG0 and; and :op1 博士; and :op2 individual-person; 来到-01 :ARG1 city; 来到-01 :purpose 见证-01; 来到-01 :aspect performance
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: but-91 :ARG2 出现-01
  you have, the gold does not: but-91 :ARG1 出现-01
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG1 and; and; and :op1 余下-01; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person; identity-91 :aspect state; 余下-01 :aspect performance; and :op2 逃亡-01; 逃亡-01 :ARG0 人; 查明-01 :ARG0 博士
  you have, the gold does not: consecutive; consecutive :op1 发现-01; 发现-01 :ARG1 余下-01; 人 :mod 只; 只; 人 :possessor person; 余下-01 :aspect state; consecutive :op2 逃亡-01; 逃亡-01 :ARG0 person; 逃亡-01 :mod 并; 并
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 势力 :mod person; 壮大-01 :aspect process; 具-01 :ARG0 人; 具-01; 具-01 :ARG1 智慧; 具-01 :aspect state; 合成-01 :result 人
  you have, the gold does not: 壮大-01 :ARG0 person; 势力 :possessor person; 壮大-01 :aspect performance; 人 :mod 智慧; 合成-01 :ARG2 人
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: ordinal-entity :unit 名; identity-91 :ARG0 individual-person; identity-91 :ARG0 富商; identity-91 :aspect state; identity-91 :aspect state; 推举-01 :ARG1 人类
  you have, the gold does not: 人类 :unit 名; identity-91 :ARG2 individual-person; identity-91 :ARG2 富商; 人类 :aspect state; 改造-01 :mod 已; 已; 推举-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: and :op1 称-02; 称-02; 称-02 :ARG0 individual-person; 称-02 :ARG1 感觉-01; 感觉-01 :ARG0 individual-person; identity-91 :ARG0 感情; identity-91 :aspect state; 感觉-01 :aspect performance; 后 :op1 当上-01; 当上-01; 当上-01 :ARG0 individual-person; 当上-01 :ARG1 人; 当上-01 :aspect performance; 称-02 :aspect performance ... (30 more)
  you have, the gold does not: 称-01; 称-01 :ARG0 individual-person; 称-01 :ARG1 and; and :op1 感觉-01; 感觉-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; identity-91 :ARG2 感情; 后 :op1 成为-01; 成为-01; 成为-01 :ARG0 person; 成为-01 :ARG1 人; ethnic-group ... (33 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 人 :example and; 合成-01 :result 人; 合成-01 :aspect process; 打算-01 :purpose thing; 打算-01 :aspect endeavor
  you have, the gold does not: include-91 :ARG2 人; include-91; include-91 :ARG1 and; 合成-01 :ARG2 人; 合成-01 :aspect performance; 打算-01 :reason thing; 打算-01 :aspect state
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: and; and :op1 同意-01; 同意-01 :aspect performance; and :op2 协助-02; 协助-02 :ARG0 博士; 协助-02 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 同意-01; 同意-01 :aspect state; consecutive :op2 利用-01; 利用-01; 利用-01 :ARG0 博士; 利用-01 :ARG1 协助-02; 协助-02 :aspect state; 利用-01 :aspect performance
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; 回到-01 :ARG1 city-district; city-district; city-district :name name; consecutive :op2 告诉-01; 发动-01 :ARG1 袭击; 袭击; 袭击 :quant 1; 袭击 :unit 场; 发动-01 :aspect process; consecutive :op3 but-91; 认为-01 :ARG0 s13i2; s13i2 ... (9 more)
  you have, the gold does not: but-91 :ARG1 告诉-01; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :quant 1; 袭击-01 :unit 场; 袭击-01 :aspect performance; 发动-01 :quote 告诉-01; 发动-01 :aspect performance; 告诉-01 :temporal 回到-01; 回到-01 :ARG0 and; 回到-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; 认为-01 :ARG0 individual-person ... (5 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: 实验室 :place building; and :manner 不料
  you have, the gold does not: 杀害-01 :mod 也; 也; 杀害-01 :mod 不料; ethnic-group; ethnic-group :quant 一众; 一众; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; building :part 实验室; name; 带到-01 :mod 则; 则
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and :op1 继续-01; 继续-01 :ARG0 individual-person; 计划 :mod 合成-01; 合成-01; 合成-01 :aspect process; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op2 退而求其次-01; 退而求其次-01; 退而求其次-01 :ARG0 individual-person; 退而求其次-01 :aspect performance; and :op3 consecutive; consecutive :op1 到-01; 到-01 ... (23 more)
  you have, the gold does not: consecutive :op1 继续-01; 计划 :mod 合成; 合成; 游说-01 :aspect activity; 继续-01 :aspect process; consecutive :op2 指-02; 指-02; 指-02 :ARG0 individual-person; 指-02 :ARG1 and; and :op1 重过-01; 重过-01; 重过-01 :ARG0 person; 重过-01 :ARG1 新生; 重过-01 :place 星球 ... (19 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: and :op1 同意-01; and :op2 协助-02; 协助-02 :ARG2 注入-01; 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna; dna :possessor ethnic-group; 人 :mod planet; 成为-01 :ARG2 注入-01; 协助-02 :aspect endeavor
  you have, the gold does not: consecutive; consecutive :op1 同意-01; consecutive :op2 协助-02; 协助-02 :ARG2 and; and :op1 注入-01; 注入-01 :ARG0 individual-person; 注入-01 :ARG1 DNA; DNA; DNA :possessor ethnic-group; 人 :place planet; and :op2 令-01; 令-01; 令-01 :ARG1 人; 令-01 :ARG2 成为-01 ... (7 more)
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程; 工程 :mod 基因; 基因; 需要-03 :aspect state; have-reason-91 :ARG2 and; and; and :op1 建立-01 ... (28 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 解释-01; 解释-01 :mod 又; 又; 解释-01 :ARG1 have-reason-91; have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 建立-01; 建立-01 :place city; 建立-01 :manner 身份; 身份 :mod 业主; consecutive :op2 安装-01; 安装-01 :place 天台 ... (17 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: and; and :op1 完成-01; 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :temporal 时; 时; 时 :mod 这; 这; and :op2 等待-01; 人 :refer-number plural; 等待-01 :temporal 正在; 正在; and :op3 发现-01 ... (4 more)
  you have, the gold does not: consecutive; consecutive :op1 完成-01; 完成-01 :ARG1 基因工程; 基因工程; 完成-01 :temporal 这时; 这时; 完成-01 :aspect performance; consecutive :op2 等待-01; 人 :quant 众; 众; 来临-01 :aspect performance; 等待-01 :aspect process; consecutive :op3 发现-01; 发现-01 :ARG1 出现-01 ... (6 more)
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; 变成-01 :aspect process; have-reason-91 :ARG2 and; and :op1 怀疑-01; and :op2 认为-01; 认为-01 :ARG0 ethnic-group; 认为-01 :ARG1 have-mod-91 ... (6 more)
  you have, the gold does not: have-reason-91 :ARG2 consecutive; consecutive; consecutive :op1 怀疑-01; 怀疑-01 :mod 已; 已; consecutive :op2 认为-01; 认为-01 :ARG0 其余; 认为-01 :ARG1 and; and :op1 have-mod-91; have-mod-91 :ARG1 态度; 态度 :possessor individual-person; have-mod-91 :ARG2 软; and :op2 格格不入-01; 格格不入-01 :ARG0 态度 ... (21 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00; 制伏-00 :ARG0 person; 制伏-00 :ARG1 individual-person; 制伏-00 :temporal 同时; 制伏-00 :mod 还; 制伏-00 :aspect performance
  you have, the gold does not: 制伏-01; 制伏-01 :ARG0 person; 制伏-01 :ARG1 individual-person; 制伏-01 :temporal 同时; 制伏-01 :mod 还; 制伏-01 :aspect performance
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG2 consecutive; 明白-01 :ARG1 指示-02; 指示-02; 指示-02 :ARG0 博士; 指示-02 :aspect performance; 指示-02 :place city-district; city-district; city-district :name name; 明白-01 :aspect state; consecutive :op2 走到-01; 走到-01; 走到-01 :ARG0 and; 走到-01 :ARG1 天台 ... (2 more)
  you have, the gold does not: 明白-01 :ARG1 指示; 指示; 指示 :possessor 博士; 指示 :recipient individual-person; 指示 :place human-settlement; human-settlement; human-settlement :name name; 指示 :temporal 此前; 此前; 明白-01 :place 另一边厢; 另一边厢; 明白-01 :aspect performance; consecutive :op2 来到-01; 来到-01 ... (5 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: and; and :op1 赶到-01; 赶到-01 :temporal 时; 时; 时 :mod 这; 这; and :op2 试图-01; 试图-01 :ARG1 拆走; 拆走; 拆走 :ARG0 博士; 拆走 :ARG1 接收器; 拆走 :aspect process; 试图-01 :aspect performance; and :op3 成功-01 ... (8 more)
  you have, the gold does not: consecutive; consecutive :op1 赶到-01; 赶到-01 :temporal 这时; 这时; consecutive :op2 试图-01; 试图-01 :ARG1 拆-01; 拆-01; 拆-01 :ARG0 博士; 拆-01 :ARG1 接收器; 拆-01 :aspect performance; 试图-01 :aspect state; consecutive :op3 昏倒-01; 昏倒-01 :cause 闪电; 昏倒-01 :substitute 成功-01 ... (2 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: consecutive; consecutive :op1 派出-01; 派出-01 :ARG1 试图-01; 试图-01; 试图-01 :ARG0 奴隶; 试图-01 :ARG1 杀掉-01; 杀掉-01 :aspect process; 试图-01 :aspect endeavor; consecutive :op2 幸免于难-01; 幸免于难-01 :reason and; and :op1 出手-01; 出手-01; 出手-01 :ARG0 individual-person; 出手-01 :aspect performance ... (5 more)
  you have, the gold does not: and :op1 派出-01; 派出-01 :purpose 杀掉-01; 杀掉-01 :aspect performance; and :op2 幸免于难-01; 幸免于难-01 :cause 救-01; 救-01; 救-01 :ARG0 individual-person; 救-01 :ARG1 博士; 救-01 :aspect performance; 幸免于难-01 :aspect performance
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: 后 :ARG0 不久; 醒来-01 :aspect state; consecutive :op2 意识-01; 意识-01; 意识-01 :ARG0 博士; 意识-01 :ARG1 改造-01; 改造-01 :ARG1 人们; 人们
  you have, the gold does not: 后 :op1 不久; 醒来-01 :aspect performance; consecutive :op2 意识到-01; 意识到-01; 意识到-01 :ARG0 博士; 意识到-01 :ARG1 改造-01; 改造-01 :ARG1 人; 人; 人 :refer-number plural; 改造-01 :aspect performance; 意识到-01 :aspect performance
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG0 深信-01; 改造-01 :aspect process; have-reason-91 :ARG1 诱使-00; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; name; 工作-01 :aspect habitual; 诱使-00 :aspect endeavor
  you have, the gold does not: consecutive; consecutive :op1 深信-01; 改造-01 :aspect performance; consecutive :op2 诱使-00; 工作-01 :aspect state; 诱使-00 :aspect performance
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive :op2 舍身取命-00; 舍身取命-00; 舍身取命-00 :ARG0 individual-person; consecutive :op3 救-01; 救-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1
  you have, the gold does not: 杀死-01 :aspect performance; 发现-01 :aspect performance; 试图-01 :aspect state; consecutive :op2 救-01; 救-01 :manner 舍身取命; 舍身取命; 救-01 :aspect performance
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01; 见-01 :ARG0 ethnic-group; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 攻击-01 :aspect process; 令-01 :aspect endeavor; but-91 :ARG1 开火-01
  you have, the gold does not: but-91 :ARG1 令-01; 攻击-01 :aspect performance; 令-01 :aspect performance; but-91 :ARG2 开火-01
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: 加入-02 :ARG2 基因; 领主 :part 基因; 领主; 领主 :mod 时间; 时间; 加入-02 :causer have-91; have-91; have-91 :ARG0 ethnic-group; have-91 :ARG1 意识; 意识 :mod 反抗-01; 反抗-01; 反抗-01 :aspect habitual; have-91 :aspect state; 加入-02 :temporal 协助-02 ... (5 more)
  you have, the gold does not: have-reason-91 :ARG1 implicit-predicate; implicit-predicate; 加入-02 :ARG1 基因; 基因 :possessor 时间领主; 时间领主; 加入-02 :temporal 时; 时; 时 :op1 协助-02; 协助-02 :ARG0 博士; 进入-01 :ARG0 individual-person; 进入-01 :ARG1 基因工程; 基因工程; 进入-01 :aspect performance; 协助-02 :aspect state ... (11 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 不敌-01 :aspect state; 全军覆没-01 :aspect state; 决定-01 :ARG0 台; 台 :quant 1; 硕果仅存-01 :ARG0 台; 决定-01 :ARG1 逃到-01; 逃到-01; 逃到-01 :ARG1 时空; 逃到-01 :aspect process; 决定-01 :aspect state
  you have, the gold does not: 不敌-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :instrument 火力; 火力 :mod 强劲; 袭击-01 :aspect performance; 不敌-01 :aspect performance; 全军覆没-01 :ARG0 ethnic-group; 全军覆没-01 :aspect performance; 决定-01 :ARG0 戴立克-单位; 戴立克-单位; 戴立克-单位 :quant 1; 戴立克-单位 :unit 台; 硕果仅存-01 :ARG1 戴立克-单位; 决定-01 :ARG1 逃走-01 ... (5 more)
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: 人 :example and; and :op2 等; 乘坐-01 :aspect state
  you have, the gold does not: include-91 :ARG2 人; include-91; include-91 :ARG1 and; and :op3 等; 乘坐-01 :aspect performance
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: ordinal-entity :unit 次; 次; and :op2 have-91; have-91; have-91 :ARG0 ethnic-group; have-91 :ARG1 计划; have-91 :mod 就; have-91 :aspect state; have-91 :place show
  you have, the gold does not: and :op2 exist-91; exist-91; exist-91 :ARG1 ethnic-group; exist-91 :ARG2 计划; exist-91 :topic show; exist-91 :mod 就; exist-91 :aspect state
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: identity-91 :aspect state; 目睹-01 :mod 亲眼; 目睹-01 :aspect state
  you have, the gold does not: 目睹-01 :ARG0 implicit-argument; implicit-argument; 目睹-01 :topic 集; 集; 集 :quant 1; 系列 :part 集; 系列; 系列 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 8; 目睹-01 :manner 亲眼; 目睹-01 :mod 就; 就; 目睹-01 :aspect performance
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: show :part 剧集; name :op1 异世; 异世; name :op2 奇人; 奇人; show :ord ordinal-entity; ordinal-entity :unit 部; 为-02 :ARG0 show; 为-02 :ARG2 building; and :op2 到-01; 到-01; 到-01 :ARG1 这儿; 到-01 :mod 就; 到-01 :temporal show ... (4 more)
  you have, the gold does not: 剧集 :ord ordinal-entity; 剧集 :unit 部; 剧集 :mod show; name :op1 "异世"; name :op2 "奇人"; 为-02 :ARG0 剧集; 背景 :possessor building; identity-91 :mod 也; 也; and :op2 来到-01; 来到-01; 来到-01 :ARG0 implicit-argument; implicit-argument; 来到-01 :ARG1 这儿 ... (4 more)
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 认识-01 :ARG0 individual-person; name :op1 "塔罗拉"; consecutive :op2 指-02; 相识-01 :ARG0 and; and :op1 individual-person; and :op2 博士; identity-91 :ARG1 相识-01; identity-91 :ARG2 事; identity-91; ordinal-entity :unit 次; 次; 相遇-01 :temporal show ... (2 more)
  you have, the gold does not: and :op1 implicit-predicate; implicit-predicate; and :op2 and; and :op1 问-01; name :op1 "塔罗"; name :op2 "拉"; 认识-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; and; and :op2 指-02; 相识-01 :ARG0 person; person ... (12 more)
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: show :part 剧本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 编剧-00 :aspect habitual; 出任-01 :aspect state; have-reason-91 :ARG1 交由-01; 交由-01 :ARG2 负责-01; 负责-01 :ARG1 剧本; 集 :part 剧本; 负责-01 :aspect state; have-reason-91 :aspect state
  you have, the gold does not: 剧本 :possessor show; but-91 :ARG2 and; and; and :op1 出任-01; 出任-01 :aspect performance; and :op2 交由-01; 交由-01 :ARG1 剧本; 剧本 :possessor 集; 交由-01 :ARG2 implicit-argument; implicit-argument; 交由-01 :ARG3 负责-01; 负责-01 :aspect performance
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: 安排-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG1 背景; 设在-01 :ARG2 date-entity; 设在-01 :aspect state; have-reason-91 :ARG0 认为-01; 侧重-01 :ARG1 系列; 侧重-01 :ARG2 and; 侧重-01 :mod 过于; 吸引-01 :ARG0 剧集; 吸引-01 :aspect state; have-reason-91 :aspect state
  you have, the gold does not: 安排-01 :ARG1 设-01; 设-01; 设-01 :ARG1 背景; 设-01 :ARG2 date-entity; 设-01 :aspect performance; 安排-01 :temporal 同时; 同时; 吸引-01 :ARG0 制作-01; 制作-01; 制作-01 :ARG1 剧集; 剧集 :topic 过凡; 过凡; 制作-01 :aspect performance; 吸引-01 :aspect performance ... (6 more)
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 电影 :temporal 旧时; 观看-01 :aspect habitual; 为-02 :cause 观看-01; 为-02 :ARG1 背景; 背景; 背景 :mod 时代; 时代; 背景 :possessor 集; 为-02 :ARG2 date-entity; date-entity; date-entity :era 大萧条; 为-02 :aspect state
  you have, the gold does not: and; and :op1 观看-01; 电影 :mod 旧时; 观看-01 :aspect performance; and :op2 令-01; 令-01; 令-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 令-01 :ARG1 individual-person; 令-01 :ARG2 为-02; 为-02 :ARG1 时代背景; 时代背景 ... (8 more)
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91; have-91 :ARG0 and; 集 :part 稿; have-91 :ARG1 出入; have-91 :aspect state
  you have, the gold does not: exist-91; exist-91 :ARG1 and; 稿 :possessor 集; exist-91 :ARG2 出入; exist-91 :aspect state
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument :example have-reason-91; have-reason-91 :ARG1 but-91; 打算-01 :ARG1 设在-01; 设在-01; 设在-01 :ARG0 individual-person; 设在-01 :ARG1 背景; 设在-01 :ARG2 内; 设在-01 :aspect state; but-91 :ARG2 认为-01; identity-91 :ARG0 individual-person; identity-91 :ARG1 and; and :op1 制作人; 制作人; 制作人 :place 剧集 ... (21 more)
  you have, the gold does not: implicit-argument :example but-91; 打算-01 :ARG1 设-01; 设-01; 设-01 :ARG0 individual-person; 设-01 :ARG1 背景; 设-01 :ARG2 内; 设-01 :aspect performance; 打算-01 :temporal 起初; 起初; but-91 :ARG2 have-reason-91; have-reason-91 :ARG1 改-01; 改-01; 改-01 :ARG0 individual-person; 改-01 :ARG1 背景 ... (21 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: 发现-01 :ARG0 情节; name :op1 "塔罗拉"; 装满-01 :ARG2 building; 装满-01 :ARG1 失败品; 失败品; 实验-01 :ARG1 失败品; 实验-01; 实验-01 :aspect performance; identity-91 :ARG0 实验-01; identity-91 :ARG1 改造-01; 改造-01 :aspect performance; 装满-01 :aspect state
  you have, the gold does not: identity-91 :ARG1 情节; identity-91 :ARG2 发现-01; name :op1 "塔罗"; name :op2 "拉"; 笼子 :quant 1; 笼子 :unit 个; 个; 装满-01 :ARG1 笼子; 装满-01 :ARG2 品; 品; 失败-01 :ARG1 品; 失败-01; 失败-01 :ARG0 实验; 实验 ... (3 more)
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 包括-01 :ARG0 镜头
  you have, the gold does not: 取景-01 :ARG0 镜头; 取景-01 :mod 都; 都; 取景-01 :aspect performance; and :op2 包括-01; 包括-01 :ARG0 city
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91 :ARG0 众多-01; 拍摄-01 :aspect habitual; but-91 :ARG1 完成-01; identity-91 :aspect state; 拍摄-01 :aspect habitual; 拍摄-01 :quant 所有; 拍摄-01 :place 外景; temporal-quantity :mod 只
  you have, the gold does not: but-91 :ARG1 众多-01; 拍摄-01 :aspect performance; but-91 :ARG2 完成-01; 拍摄-01 :ARG1 外景; 外景 :quant 所有; 拍摄-01 :aspect performance; 完成-01 :mod 只; 完成-01 :mod 就; 就
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and :op1 and; and; 取景-01 :aspect habitual; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 充当-01 :ARG1 park; 位于-01 :ARG0 park; 位于-01; 位于-01 :ARG1 city; 位于-01 :aspect state; 充当-01 :ARG2 city-district; city-district; city-district :name name ... (2 more)
  you have, the gold does not: 取景-01 :ARG0 其余; 取景-01 :mod 则; 则; 取景-01 :aspect performance; 充当-01 :ARG0 park; park :place city; 充当-01 :ARG2 human-settlement; human-settlement; human-settlement :name name; name :op1 "朗"; name :op2 "达喀尔"; name :op3 "嫩"; name :op4 "塔夫"; 拍摄-01 :aspect performance
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: 拍摄-01 :ARG1 实景; 集 :part 实景; 拍摄-01 :aspect habitual; identity-91 :ARG0 距离; identity-91; identity-91 :ARG1 之间; identity-91 :aspect state; 考虑-01 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 剧情; 需要-01 :aspect state
  you have, the gold does not: 拍摄-01 :ARG1 集; 拍摄-01 :manner 实景; 拍摄-01 :aspect performance; 距离 :place 之间; 考虑-01 :ARG1 需要-02; 需要-02; 需要-02 :ARG0 剧情; 需要-02 :aspect state
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument :example and; and :op1 have-reason-91; have-reason-91 :ARG1 and; 看到-01 :place city-district; city-district; city-district :name name; 看到-01 :place 中; 中; 中 :op1 剧; 剧; 看到-01 :aspect state; and :op2 but-91; but-91; but-91 :ARG2 距离-01 ... (13 more)
  you have, the gold does not: implicit-argument :example have-reason-91; have-reason-91 :ARG1 identity-91; identity-91; identity-91 :ARG1 设定; identity-91 :ARG2 错; 错; identity-91 :aspect state; have-reason-91 :ARG2 and; 看到-01 :ARG0 implicit-argument; implicit-argument; 看到-01 :place human-settlement; human-settlement; human-settlement :name name; 看到-01 :manner 清楚 ... (17 more)
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: 有限-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG0 and; work-of-art :place 剧中; 距离-01 :aspect state; 有限-01 :mod 相当; but-91 :ARG2 距离-01; 距离-01; 距离-01 :ARG1 两者; 距离-01 :ARG2 distance-quantity; distance-quantity :value 8; 距离-01 :aspect state; 距离-01 :mod 事实上
  you have, the gold does not: 有限-01 :ARG0 距离; 距离; 距离 :part and; 距离 :topic 剧中; 有限-01 :degree 相当; but-91 :ARG2 identity-91; identity-91; identity-91 :ARG1 距离; 距离; 距离 :part 两者; identity-91 :ARG2 distance-quantity; distance-quantity :quant 8; identity-91 :mod 事实上; identity-91 :aspect state
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01 :duration 拍摄-01; 拍摄-01 :ARG1 集; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :ARG0 过程; 过程; 过程 :topic 拍摄-01; 集 :part 过程; 遇到-01 :aspect performance
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and :op1 exist-91; exist-91; exist-91 :ARG1 问题; identity-91 :ARG1 问题; identity-91 :ARG2 but-91; theater :part 屋顶; theater; theater :name name; name :op2 "剧院"; 停泊-01 :aspect process; 打算-01 :mod 原先; 改-01 :ARG2 下; 下; 下 :op1 work-of-art ... (1 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 implicit-argument; implicit-argument; identity-91 :ARG2 问题; identity-91 :ord 首先; 首先; and :op2 but-91; 剧院 :part 屋顶; 剧院; 剧院 :name name; 停泊-01 :aspect performance; 打算-01 :temporal 原先; 改-01 :ARG0 individual-person; 改-01 :ARG2 之下 ... (4 more)
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and :op2 exist-91; exist-91; exist-91 :ARG1 问题; identity-91 :ARG1 问题; identity-91 :ARG2 发现-01; 发现-01 :aspect state; 直到 :op1 temporal-quantity; temporal-quantity; temporal-quantity :mod 前; temporal-quantity :unit 刻; 刻; temporal-quantity :value 1; exist-91 :aspect state
  you have, the gold does not: and :op2 identity-91; identity-91 :ARG1 implicit-argument; implicit-argument; identity-91 :ARG2 问题; and :op3 发现-01; 准备-01 :ARG0 剧组; 准备-01 :polarity -; 直到 :op1 前; 拍摄-01 :aspect performance; 发现-01 :aspect performance
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01; 要求-01 :ARG0 剧组; 要求-01 :ARG1 演员; 要求-01 :ARG2 戴上-01; 手套 :material 皮制; 皮制; 专用-01 :ARG1 手套; 专用-01; 专用-01 :ARG2 烧焊; 烧焊; 专用-01 :aspect state; 戴上-01 :aspect process; 要求-01 :purpose 解决-01; 解决-01 :aspect process ... (3 more)
  you have, the gold does not: 要求-02; 要求-02 :ARG0 剧组; 要求-02 :ARG1 演员; 要求-02 :ARG2 戴上-01; 手套 :material 皮; 皮; 手套 :purpose 烧焊-01; 烧焊-01; 烧焊-01 :aspect activity; 戴上-01 :aspect performance; 要求-02 :purpose 解决-01; 解决-01 :ARG0 剧组; 解决-01 :aspect performance; 要求-02 :mod 只 ... (2 more)
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and :op1 难题; 难题 :mod 拍摄-01; 拍摄-01 :aspect habitual; identity-91 :ARG1 难题; identity-91 :ARG2 被迫-01; 被迫-01; 被迫-01 :ARG1 延迟-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 幕; 幕 :mod 其中; 其中; 幕 :place park; 拍摄-01 :aspect habitual ... (3 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 implicit-argument; implicit-argument; identity-91 :ARG2 难题; 难题 :topic 拍摄-01; 拍摄-01 :aspect performance; identity-91 :mod 还; 还; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG1 延迟-01; 延迟-01 :ARG0 幕; park :part 幕; 延迟-01 :mod 被迫 ... (5 more)
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: and :op1 首播-01; 首播-01; 首播-01 :ARG0 company; 首播-01 :ARG1 show; 首播-01 :temporal date-entity; 首播-01 :aspect performance; and :op2 吸引-02; 吸引-02; 吸引-02 :ARG0 show; 吸引-02 :ARG1 人; 吸引-02 :ARG2 收看-01; 吸引-02 :mod 共; 吸引-02 :aspect performance; 名列-01 :ARG0 show ... (6 more)
  you have, the gold does not: and :op1 播放-01; 播放-01; 播放-01 :ARG0 company; 播放-01 :ARG1 show; 播放-01 :temporal date-entity; 播放-01 :ord ordinal-entity; ordinal-entity :value 1; 播放-01 :aspect performance; and :op2 吸引-01; 吸引-01; 吸引-01 :ARG0 集; 集; 集 :mod 这; 这 ... (12 more)
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: 得分-00 :aspect performance; 满意-01 :ARG0 影评人; 影评人; and :topic 指数; 欣赏-01 :degree 指数; 欣赏-01; 欣赏-01 :aspect habitual
  you have, the gold does not: 得分-00 :topic 指数; 指数 :mod 欣赏; 欣赏; 得分-00 :aspect state; 满意-01 :ARG0 人; 人; 评-01 :ARG0 人; 评-01; 评-01 :ARG1 影; 影; 评-01 :aspect habitual; 集; 集 :mod 这; 这
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 company; company; company :name name; name :op1 "IGN"; have-mod-91 :ARG1 score-on-scale-91; have-mod-91; have-mod-91 :ARG2 不过不失; have-mod-91 :aspect state; and :op1 反应-01; 反应-01; 反应-01 :ARG0 化学; 反应-01 :ARG1 and; 反应-01 :aspect performance ... (19 more)
  you have, the gold does not: but-91 :ARG1 and; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 magazine; magazine; magazine :name name; name :op1 "《"; name :op2 "IGN"; name :op3 "》"; score-on-scale-91 :mod 不过不失; and :op1 反应; 反应; 反应 :mod 化学; 反应 :possessor and; and :op2 化妆 ... (29 more)
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 newspaper; name :op1 "影音"; name :op2 "俱乐部"; newspaper :ARG1 identity-91; identity-91 :ARG2 报纸; 报纸; 报纸 :mod 娱乐; identity-91 :aspect state; 给-01 :ARG2 score-on-scale-91; score-on-scale-91; score-on-scale-91 :ARG1 b; b; and :op2 赞扬-02 ... (36 more)
  you have, the gold does not: but-91 :ARG1 and; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 newspaper; name :op1 "《"; name :op2 "影音"; name :op3 "俱乐部"; name :op4 "》"; newspaper :mod 娱乐; 给-01 :ARG2 评分; 评分; 评分 :mod B; B; and :op2 赞扬-01; 赞扬-01 ... (37 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and :op1 喜欢-01; name :op1 "DVD"; name :op2 "Talk"; and :op2 but-91; but-91 :ARG2 指-02; and :op1 杀戮-01; 杀戮-01; 杀戮-01 :aspect process; and :op2 逃跑-01; 逃跑-01; 逃跑-01 :aspect process; 觉得-01 :cause 为主-01; 觉得-01 :ARG1 沉闷; 沉闷 ... (1 more)
  you have, the gold does not: but-91 :ARG1 喜欢-01; name :op1 "《"; name :op2 "DVD"; name :op3 "Talk"; name :op4 "》"; but-91 :ARG2 and; and :op1 指-02; and :op1 杀戮; 杀戮; and :op2 逃跑; 逃跑; 为主-01 :quote 指-02; 指-02 :mod 也; 也 ... (10 more)
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: and :op1 认为-02; 认为-02; 认为-02 :ARG0 作者; 作者; implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; name :op1 "谁"; name :op2 "是"; name :op3 "博士"; identity-91 :ARG1 book; identity-91 :ARG2 book; book; book :name name ... (12 more)
  you have, the gold does not: and :op1 认为-01; 认为-01; 认为-01 :ARG0 者; 者; 写-01 :ARG0 者; 写-01; 写-01 :ARG1 book; name :op1 "《"; name :op2 "谁"; name :op3 "是"; name :op4 "博士"; name :op5 "》"; name :op6 "（"; name :op7 "Who" ... (21 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: 欣赏-01 :ARG0 作者; 作者; and :op1 企图-01; 企图-01; 企图-01 :ARG0 ethnic-group; 企图-01 :ARG1 改造-01; 改造-01 :aspect process; 企图-01 :aspect state; and :op2 设在-01; 设在-01; 设在-01 :ARG1 背景; 设在-01 :ARG2 city; city :temporal date-entity; date-entity ... (7 more)
  you have, the gold does not: 欣赏-01 :ARG0 者; 者; and :op1 试图-01; 试图-01; 试图-01 :ARG0 ethnic-group; 试图-01 :ARG1 改造-01; 改造-01 :ARG0 ethnic-group; 改造-01 :aspect performance; 试图-01 :aspect state; and :op2 设-01; 设-01; 设-01 :ARG1 背景; 设-01 :ARG2 city; city :mod 大萧条 ... (20 more)
Sentence 59 (总括 而言 ， 他 不 太 满意 这集 。)
  the gold has, you do not: 满意-01 :mod 总括而言; 总括而言
  you have, the gold does not: 满意-01 :polarity -; 满意-01 :degree 太; 太; 满意-01 :mod 总括; 总括
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 出演-00(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 固有(s2)); (author :full-affirmative 重-02(s2)); (author :full-affirmative have-91(s2)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (author :full-affirmative 阻止-02(s3)); (人(s2) :same-entity 博士(s3)); (individual-person(s2) :same-entity individual-person(s3)); (吸引-02(s4) :overlap 收看-01(s4)); (吸引-02(s4) :overlap 为主-01(s4)); (document-creation-time :before 吸引-02(s4)); (author :full-affirmative 吸引-02(s4)); (继承-01(s3) :overlap 到-01(s5)); (到-01(s5) :overlap 见证-01(s5)); (author :full-affirmative 到-01(s5)); (show(s3) :same-entity 集(s5)); (show(s3) :same-entity 集(s5)); (博士(s3) :same-entity 博士(s5)); (individual-person(s3) :same-entity individual-person(s5)); (到-01(s5) :after 出现-01(s6)) ... (381 more)
  you have, the gold does not: (date-entity(s1) :overlap 播放-01(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap exist-91(s2)); (author :full-affirmative exist-91(s2)); (author :full-affirmative 饰演-01(s2)); (document-creation-time :overlap 继承-01(s3)); (document-creation-time :before 阻止-01(s3)); (阻止-01(s3) :overlap 合作-01(s3)); (author :full-affirmative 阻止-01(s3)); (ethnic-group(s2) :same-entity ethnic-group(s3)); (document-creation-time :before 吸引-01(s4)); (document-creation-time :overlap 为主-01(s4)); (author :full-affirmative 吸引-01(s4)); (提到-01(s5) :after 来到-01(s5)); (来到-01(s5) :overlap 见证-01(s5)); (见证-01(s5) :overlap 落成-01(s5)); (date-entity(s5) :overlap 来到-01(s5)); (document-creation-time :before date-entity(s5)); (author :full-affirmative 来到-01(s5)); (author :full-affirmative 落成-01(s5)); (博士(s2) :same-entity 博士(s5)); (individual-person(s2) :same-entity individual-person(s5)); (来到-01(s5) :after 出现-01(s6)); (document-creation-time :before 出现-01(s6)); (发现-01(s7) :before 查明-01(s7)); (发现-01(s7) :overlap 余下-01(s7)); (发现-01(s7) :after 逃亡-01(s7)); (document-creation-time :before 发现-01(s7)) ... (310 more)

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
