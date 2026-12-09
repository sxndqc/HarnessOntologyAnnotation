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

- These notes come from Chinese (zh) text. The topics so far: news (the Manchester Arena bombing, the 2024 花莲 earthquake, the Pope allowing blessings of same-sex couples, schools forcing uniforms during a cold wave, the launch of Apple Vision Pro, a Wikinews feature on 彩礼 bride prices, a Wikinews interview with a student retaking the DSE exam); wiki entries (a tabloid newspaper and its rumours, a video game, the US 3 美元 金币 coin); biographies; TV shows and stations; a TV episode; reality-show season summaries (天桥 骄子); plot summaries; products, tech, religion, history and culture; disasters and weather; war; education policy. The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure, and do not swap in a verb that is not written.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence, even when the sentence has two clauses or a 。 inside it. Never write `multi-sentence` or a second graph. Join the clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91` or `:cause`.
  - **Define every variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:time` outside a date-entity, `:participant`.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `or-91`, `range-entity`, `degree-entity`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital` or `城市` as an entity type.
    - A village (和平 村) → `human-settlement`. A hospital → `facility`. A street → `road`.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`, `:time (s28h / h19m30)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write numbers in digits: 697 万 → `6970000`; 1,155 → `1155`. Exception: when 万元 is written, it stays the unit: 5.6 万元 → `:quant 5.6 :unit (万元)`.
    - Latin letters used as a plain concept are written in lowercase: `(3d)`, `(unrwa)`, `(4k)`, `(ml)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(度)`. Copy symbols as written: `°C`.
    - Exception: an English gloss in brackets after a term → identity-91 to a lowercase hyphenated concept (three-dollar-piece), or to a second named entity for a book title or a person's name in Latin letters.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → two `:mod`. 贞孝节烈 牌坊 → one `:mod`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - Never glue tokens together: not 收费电视 from 收费 电视, not 立法委员 from 立法 委员 (→ `(委员 :mod (立法))`), not 维生流水线 from 维生 流水线, not 自古以来 from 自古 以来 (→ `(以来 :op1 (自古))`), not 近年来 from 近年 来.
      - Exceptions in the gold: 总括而言, 袭击案, 一行人, 名侦探, 生命条, 岛上.
    - Never split a single token: 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者 and 两年 后 → `(后 :op1 (两年))`.
      - Exceptions in the gold: 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 多地 → `(地 :quant (多))`; 反恐 → `(反-01 :ARG1 (恐))`; 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of …)`; 所在地 → `(地 :ARG1-of (所在-01 …))`.
  - A named person is `individual-person` or `person`; both are accepted. Bare `person` is used for 我们/我/你/您/他们.
  - **Never add a year, a month or other information that is not written.** 12 月 18 日 → `(date-entity :month 12 :day 18)`, with no `:year`. 6 日 → `:day 6` only. Only 同年/次年 + month get the year filled in. A holiday is a named `festival`.
- **Modal triples. This is the most frequent error:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person first.
  - **Never use `:unspecified`.**
  - **Every event node gets its own modal triple**: relative clauses, purposes, complements, events inside `:temporal`, identity-91, have-mod-91, have-91, have-place-91, the role nodes and event nouns. Never give one to `and`, `consecutive`, `but-91`, `contrast-91`, or to a non-event node.
  - **Default: `(author :full-affirmative X)`. If the event has `:polarity -`, `(author :full-negative X)`.** The gold uses this even for:
    - the content of reporting verbs (宣布, 指出, 称, 表示, 认为, 强调, 回应, 教导 …);
    - the complements of 要求, 允许, 批准, 计划, 试图, 呼吁, 建议, 提醒, 指引, 希望 and 决定, and purposes;
    - events under deontic or permission modals in rules and policies: 可以 祝福 → full-affirmative; 不 应 受到, 不能 强迫, 不 强制 → full-negative (not neutral-negative);
    - 易/容易 感冒, 宜 提供 and 或 影响 (may affect) → full-affirmative.
  - Future 将/将会 + verb → `partial-affirmative`.
  - Rumour and second-hand reports (据传, 传, X 引用 报导, a dubious source's 称) → `partial-affirmative` for the reported events. The reporting verbs themselves stay `full-affirmative`.
  - Epistemic 可能 (it is possible that) and the content of 怀疑 → `neutral-affirmative`. Write no 可能 node.
  - 不太 + verb → `partial-negative` with no polarity. 无法/难以 → `partial-negative` (`full-negative` also occurred).
- **`:quote` depends on the genre.**
  - Only in the Manchester incident news did the gold put `:quote <reporting verb>` on the content events.
  - In tabloid retellings, `:quote` points to the speech verb (报导-01, 称-02), never to 引用-01.
  - Elsewhere (biography, reality show, Gaza, earthquake, Pope, school uniforms, interview, video game): no `:quote`. The content is the ARG1 of the reporting verb.
- **Coreference: keep it minimal unless the document is a narrative about one referent.**
  - **News and encyclopedia documents (8–18 sentences): the gold had 0–4 coref triples.** The earthquake news had 0, the Pope news 0, the cold-wave and school-uniform news 4. Both runs wrote 15–30 chains there.
    - Link only pronouns (他, 其, 它, 他们, 二人) to their referent, and at most one or two links for the main entity.
    - Do NOT chain repeated proper names (方济各 … 方济各, 梵蒂冈 …, 广州 …), repeated common nouns (学生, 学校, 校服, 神父, 专家, 地震) or repeated events.
  - Heavy chaining only in long narrative documents built around one referent: a TV station, an archway, a biography, a season summary, a plot summary, a video game, and the Manchester news.
    - There, chain the main entity in almost every sentence (该台, 本季, 这集, 此 游戏, 其, 他).
    - Plot summary: chain the characters and their pronouns.
    - Video game: 他们 → `:subset-of 一行人`.
  - Never link a node to itself and never link two nodes inside one sentence (use the same variable). Never link name nodes or modifiers, and never link an event to an entity.
  - **A 这/此 that refers back to a clause of the same sentence is that clause's event variable, not `thing`.** 神父 将 被 允许 … 祝福 ， 这 对 X 具有 重要 意义 → `(允许-01 … :ARG0-of (具有-01 :ARG1 (意义 …) :affectee X))`.
- **Times and dates:**
  - **Clock times go inside a date-entity, on the 24-hour clock, with no leading zeros**: 7 时 58 分 09 秒 → `(date-entity :time (h7m58s9))`; 11 时 45 分 → `h11m45`; 当晚 11 : 30 → `h23m30`.
    - Weekday and day in the same date-entity: `(date-entity :weekday (星期六) :time (h23m40))`; `(date-entity :day (当晚) :time (h22m33))`.
    - Without a clock time: 当晚 alone → `:temporal (当晚)`; 第二天 早上 → `:temporal (第二天 :temporal (早上))`.
    - 上午 with a clock time → `:dayperiod (上午)`.
  - **Two times after 分别 为: N 则 警报 ， 分别 为 T1 及 T2 → `:temporal (and (date-entity …) (date-entity …))` on the event.** Not identity-91 on the noun.
  - **X 期间 → `:temporal (期间 :op1 X)`**; never drop 期间.
  - Historical periods → `:era`. 当地 时间 → `:timezone (时间 :mod (当地))`.
  - 事发 → 事发-01; 事发 时 → `:temporal (事发-01)`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 目前, 之后, 其后, 次年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 事先.
  - X 后 → `(后 :op1 X)`; X 前/之前/前夕 the same. 截至 date → `(截至 :op1 date)`. 自 X 以来 → `(以来 :op1 X)`.
  - **随着 X ， Y → Y is the root, with `:temporal (随着 :op1 X)`**; never an `and` of X and Y.
  - 在 X 时 / X 时 → `:temporal X`, with no 时 node.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`.
  - A duration written as a number token and a unit token → temporal-quantity. Ages → `:age (temporal-quantity …)`.
  - Frequency: N 次 on one event → `:frequency N`.
  - Ordinals: 第三次 → `(ordinal-entity :value 3 :unit (次))`; 首次/首个 → value 1; 首批 → `:unit (批 :ord (首))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.** Use `-00` only when the lookup says "Not in PropBank" or the gold list below gives `-00`.
  - The runs wrote 半倒-00 and 留置-00 without looking them up; both have `-01` entries (半倒-01 ARG0 the house; 留置-01 ARG1 the person).
  - **Never replace the written verb**:
    - 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`, not 跌-01.
    - 成 → 成-01; 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01.
  - Recorded senses:
    - 致力于-01, 不治身亡-01, 长达-01, 印有-01, 刻有-01 (ARG1 the object, ARG2 what is carved, `:place (正面)`), 予以-01, 遭到-01, 用于-01, 用作-01, 简称-01, 离-02, 运-02, 作为-02.
    - 位于 as a relative → `(Y :ARG0-of (位于-01 :ARG1 place))`. 位于 as a main clause → `(have-place-91 :ARG1 entity :ARG2 place)`.
    - 设-01, 设在-01, 售-01, 售出-01, 放上-01, 调往-01, 无意-01, 搭载-01, 配有-01.
    - **视 X 为 Y → 视-01 (ARG0, ARG1 X, ARG2 Y)** (two golds); 视-02 also occurred.
    - **坚定-01 :ARG1 the thing that is firm** (新 声明 … 仍然 坚定).
    - 吸引-01 (ARG1 the attracted) or 吸引-02 (ARG2 the action).
    - **允许 X 做 Y → `(允许-01 :ARG1 (Y-event :ARG0 X))`**, with the permitted action as ARG1.
    - 容易/易 + verb → `(容易-01 :ARG0 person :ARG1 (感冒-01))`. 宜 + verb → `(宜-01 :ARG1 verb)`.
    - 接驳-01; 受伤-01 (ARG0, and ARG1 also occurred); 失联-00; 停驶-00; 外宿-00.
    - 受到 + a noun with no entry stays `(受到-01 :ARG1 (考究 :topic (道德)))`. But 受到 炸弹 袭击 → `(袭击-01 :ARG1 X :instrument (炸弹))`.
    - 要求 + person + action → 要求-02 (ARG1 the person, ARG2 the action). 要求 + action alone → 要求-01 (ARG1 the action).
    - 须-01 / 必须-01 for must. 需要-02 :ARG2 verb.
    - Tabloid: 指-02/称-02 for claims; 称-01 for naming.
    - TV episode: 指-02, 阻止-02, 认为-01/02, 表示-01.
    - Biography: 满-02, 了解-02, 评价-02, 呼吁-01 (ARG2 the action), 不再-01.
    - Video game: 看似-01, 所谓-01, 废弃-01; 含税 → include-91.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 穿着, 告吹, 考查, 失联, 一心.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01.
  - **Event nouns that have an entry are events:** 空袭, 袭击, 援助, 行动, 裁决, 调查, 改革, 声明-01 (as a verb), 哀悼, 庇护, 计划.
    - These stayed plain nouns: 体检, 政审, 通知 (下达 通知), 提醒 (发出 提醒), 评价, 指令, 证词, 授权, 决定 (做出 决定), 声明 (新 声明), 考究, 关注, 发言 (其 发言), 言论.
    - **A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.**
  - Light verb 进行 + an event noun → the noun is the predicate. 做出 决定 → `(决定-01 …)`.
  - Progressive 正/正在 → no node; `:aspect activity`.
  - Four-character idioms → one predicate (不战而降-01 …). Idioms used as attributes → `:mod`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`. **有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`.**
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument`.
  - **发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`.** 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - **面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`** (`:condition` also occurred). 面对-01 gets no ARG0.
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场). A company name includes 游戏/集团.
  - Quotation marks are not ops. Book-title marks 《 》: drop them, except in the tabloid newspaper text, in news (《 纽约时报 》) and in game titles.
  - A title after a surname is part of the name (三井 镇长).
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局), and so is one with its sub-body.
  - **Places inside places nest with `:part-of`**: `(city "列治文" :part-of (province "卑诗省"))`. The earthquake gold also wrote a run of place tokens as one name ("花莲" "县" "秀林" "乡" "和平" "村"); both are accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`.
  - A quoted term for a command is not a name. An abbreviation in brackets → identity-91.
- **Entity types:**
  - Languages → language. Companies → company. Channels and programs → broadcast-program. Shows, series, episodes and tours → show.
  - News media → newspaper. Facebook/Twitter → cultural-artifact. 维基百科 → organization.
  - 联合国 agencies → international-organization. Universities → university. 美术馆 → museum.
  - 梵蒂冈 → country. 天主教 / 罗马 天主教会 → religious-organization. 台湾 → country-region. 全 台 → `(region "全" "台")`. 加沙 → local-region. 欧洲 → continent.
  - Armed forces → armed-organization or military. 纳粹 → political-party. A named war → war. A named earthquake (恒春 地震) → earthquake. Elections and exams → event.
  - Government bodies (国会, 政府, 铸币局, 教育局 with a city name, 气象署) → government-organization. A plain 当局, 教育 部门 or 教育局 stays a word node (`(教育局 :place (city "广州"))`).
  - X 籍 (party membership) → `(political-party …)` as a modifier, not `nationality`.
- **Persons, roles, pronouns:**
  - An office: `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. -91 is also accepted. 教宗 → `:ARG3 (教宗)` with no ARG2.
  - Kinship → `have-rel-role-92 :ARG2 Y :ARG3 (妻子)`. Professional apposition → `have-role-91 :ARG3`; other appositions → identity-91.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`. 他们 → plural. 我们 → 1st plural.
    - **咱/咱们 → `(person :refer-person incl :refer-number plural)`.**
    - Non-human 它/此/这 → thing, or the clause variable.
    - A pronoun whose referent is in the same sentence is that referent's variable.
  - An omitted subject → no node. 两人 → `(人 :quant 2)`. X 等 人 → `:example (and X (等))`. "X 之一" → include-91.
  - **An indefinite 多少/什么/任何 that is not a question stays a word node** (每个 人 捐 多少 → `:ARG1 (多少)`). `umr-unknown` only in real questions.
  - Agent nouns: keep single tokens whole (工作者, 考生, 网民, 返校生). Split two-token phrases (同性恋 者 → `(者 :mod (同性恋))`) and 死者, 读者, 袭击者, 受害者, 负责人.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 每队, 时装周, 坏事, 首款, 返校生, 邻国, 剧中, 黑帮, 俯视图, 婚后, 陋习.
  - Subject-field modifiers → `:mod` (教育 专家 → `(专家 :mod (教育))`). Subject matter (庆典 活动, 管乐 大赛) → `:topic`.
  - Stative adjectives with an entry are events: 奇怪-01, 不同-01, 严重-01, 大-01, 著名-01, 众多-01, 异常-01 (ARG1), 顺利-01, 困难-01.
    - Words with no entry as predicates → have-mod-91.
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 罕见 寒潮).
  - Degree words (很, 非常, 太, 真的 太) → `:degree intensifier`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`; 最低 温 → `(温 :mod (低 :degree (最)))` also occurred.
- **Reported speech:**
  - The content is the ARG1 of the reporting verb. 对/向 X 表示 → `:ARG2 X`.
  - X 引用 报导 → `(引用-01 :ARG1 (报导-01 :ARG1 content))`.
  - 据 X 报告/显示 → that verb is the root. 据/根据 X with no verb → `:source X`.
  - 是否 X → truth-value. A question word → umr-unknown.
- **Discourse connectives:**
  - 因为/由于 X ，所以 Y → `(have-cause-91 :ARG1 Y :ARG2 X)`. **因/因为 X with no 所以 → `(Y :cause X)`**, not have-reason-91. Keep 导致/造成 as verbs.
  - 因此 → have-reason-91, or `:reason (thing)` when the cause is in the previous sentence.
  - **but-91: the clause after 但/然而/不过 is `:ARG2`.**
    - **A sentence-initial 不过/但/然而 → `(but-91 :ARG2 whole-sentence)`**, with no ARG1 (the Pope gold kept it).
    - "A ， 但 B" within one sentence → `(but-91 :ARG1 A :ARG2 B)`.
    - 虽然 X ，但 Y → but-91.
  - **Two clauses about different subjects that contrast → `contrast-91`**, including inside reported content: 婚姻 只能 是 … ， 而 祝福 仪式 不 应 …; 教会 教导 A "不是 罪" ， 但 B 却 是 → `(教导-01 :ARG2 (contrast-91 :ARG1 … :ARG2 …))`. Drop 则/却.
  - A plain linking 而 → `and`. 而是/而非 → `and-but`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`.
  - Purpose 为/为了/以 X → `:purpose`.
  - 除了 X 外 → `:subtraction X`.
  - **例如/如 at the start of a sentence → `(have-example-91 :ARG2 clause)`**, with no ARG1 implicit-predicate.
  - 此外/另外/同时 at the start of a sentence → usually dropped.
  - `consecutive` only for marked sequences (随后/然后/之后/于是) and plot narration. Otherwise use `and`.
  - Between nouns: 和/及/、 → `and`; 或 → `or`. Examples after 等 → `:example (and … (等))`.
  - "X 受 Y 影响 而 Z" → `(Z :cause (影响-01 :ARG0 Y))`.
- **Adverbs:**
  - Usually drop 并, 则, 都, 也, 亦, 还, 已, 就, 便, 又, 仅, 终于. Keep 曾, 同样, 甚至, 却, 只/只能, 均, **仍然**, 一度, 全面 and 本人 as `:mod (word)`.
  - Time words → `:temporal` (最终, 后来, 当时, 一直, 随后, 后续, 近期, 事先, 过去).
  - Manner words → `:manner` (亲自, 公开, 逐步, 直接, 重新, 及时, 适度, 强制).
  - Frequency words (经常, 通常, 每天, 多次) → `:frequency` (`:mod` also occurred).
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)`. With an event noun or an abstract thing → drop the 中/上.
  - 在 X 情况 下 → `:condition (情况 …)`. A part of a place → `:part`/`:part-of`.
  - 有 with a part of an object as its place → have-91 with `:place`.
  - Moving to a place → `:goal`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是 → identity-91 with `:polarity -`.
    - "X 是 由 A 设计 的 Y" → the verb is the root.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)` on the product.
  - **有 with an owner → have-91, never exist-91.** exist-91: a bare place with something in it; "A 和 B 没有 关系".
  - 有 学校/有 学生 (some) → `(学校 :quant (有))`, with no have/exist node.
  - Passive 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)` with no 遭 node.
- **Quantities:** `:quant` and `:unit` go on the counted noun. 7 名 工作者 → `(工作者 :quant 7 :unit (名))`.
  - 约 N → `(约 :op1 N)`; N 以上 → `(以上 :op1 N)`.
  - Earthquake magnitudes → `(seismic-quantity :quant 7.2 …)`. Percentages → percentage-entity. Distances → distance-quantity. Temperatures → temperature-quantity.
  - 部分/许多/所有/多家 → `:mod` or `:quant`.
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`.
  - 开始/继续 + verb → the verb is ARG1. 让/使/令 + person + verb → `(让-02/令-01 :ARG0 :ARG1 person :ARG2 verb)`.
  - Negation 不/未/没 → `:polarity -`.
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`.
- **Demonstratives and possession:** 此/这/该/这种 X → `(X :mod (word))`. X 的 Y → `(Y :possessor X)`. Members → `:part`. Body parts → `:part-of`.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`.
  - Ongoing → `activity`.
  - States, identity, have-91/exist-91, 须-01, 认为, 教导 (as a doctrine), holding a post → `state`.
  - Customary acts, policies and rules → `habitual`.
  - Attempts → `endeavor` (or `habitual` with 一直); the attempted, planned or future event → `process` or `performance`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :contained X)`.
  - News and encyclopedias: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it. Plot summaries: chain the main events of successive sentences.
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`.
    - A `:temporal` event → `(X :contained main)`.
    - A purpose → `(main :overlap sub)`.
    - Reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 3. The current notes already hold what you wrote from the earlier parts.

## Practice document 8 (zh-t0016)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年 一 遇 ” 。
2	受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。
3	邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 。
4	香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。
5	气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。
6	政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在 暴雨 中 受伤 送院 ， 四人 情况 严重 。
7	天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。
8	一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深圳 开往 多 地 的 列车 要 停驶 。
9	8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。
10	深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。
11	港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多区 水浸 似乎 和 排洪 没有 直接 关系 。
12	港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大幅 提早 应对 。
13	政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， 可 预测 程度 很 低 ， 所以 我们 无法 如 应对 之前 的 台风 苏拉 般 大幅 提早 预告 。”
14	政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排 ， 直至 早上 七时 许 才 另发 指引 指 不 应 要求 必要 人员 外 的 雇员 返回 工作 地点 。 当局 解释 指引 是 “ 补充 资料 ” ， 又 指 机制 行之有效 ， 没有 正面 回应 为何 不 在 启动 极端 情况 时 一并 作出 要求 。
15	使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 都 知道 下 暴雨 ， 所以 没有 必要 用 紧急 短讯 系统 发信 告知 市民 如此 明显 的 情况 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 重创-01
        :ARG0 (s1c / 暴雨)
        :ARG1 (s1d / and
            :op1 (s1e / city
                :name (s1f / name :op1 "香港"))
            :op2 (s1g / city
                :name (s1h / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1i / 出现-01
        :ARG0 (s1j / 地
            :quant (s1k / 多))
        :ARG1 (s1l / and
            :op1 (s1m / 浸-01
                :ARG2 (s1n / 水)
                :aspect process)
            :op2 (s1o / 倾泻-01
                :ARG1 (s1p / 山泥)
                :aspect process))
        :aspect performance)
    :op3 (s1q / 启动-01
        :ARG0 s1e
        :ARG1 (s1r / 情况
            :mod (s1s / 极端)
            :duration (s1t / temporal-quantity :quant 16 :unit (s1u / 小时)))
        :aspect performance)
    :op4 (s1v / 形容-01
        :ARG0 (s1w / 当局)
        :ARG1 (s1x / 雨势
            :ARG1-of (s1y / 遇-01
                :frequency (s1z / rate-entity-91
                    :ARG1 1
                    :ARG2 (s1z2 / temporal-quantity :quant 500 :unit (s1z3 / 年)))
                :aspect habitual))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-01
        :ARG1 (s2c / 暴雨)
        :place (s2d / 区
            :mod (s2e / 各)
            :part-of (s2f / city
                :name (s2g / name :op1 "香港")))
        :range (s2h / 起
            :op1 (s2i / date-entity :year 2023 :month 9 :day 7))
        :manner (s2j / 普遍)
        :cause (s2k / 影响-01
            :ARG0 (s2l / 云带
                :ARG1-of (s2m / 残留-01
                    :ARG0 (s2n / natural-disaster
                        :name (s2o / name :op1 "海葵")
                        :ARG1-of (s2p / identity-91
                            :ARG2 (s2q / 风暴)
                            :aspect state))
                    :aspect state))
            :ARG1 s2d
            :aspect state)
        :aspect performance)
    :op2 (s2r / 涌入-01
        :ARG0 (s2s / 洪水)
        :ARG1 (s2t / and
            :op1 (s2u / 大堂
                :part-of (s2v / station
                    :name (s2w / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2x / 月台
                :part-of s2v))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙" :op2 "中心")
            :ARG0-of (s3e / 邻近-01
                :ARG1 (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 重灾区
            :mod (s3h / 另)
            :quant 1
            :unit (s3i / 个))
        :aspect state)
    :op2 (s3j / 淹没-01
        :ARG1 (s3k / 餐厅
            :place (s3l / 底层
                :mod (s3m / 地下)))
        :temporal (s3n / date-entity :year 2023 :month 9 :day 8)
        :aspect performance)
    :op3 (s3o / 浸泡-01
        :ARG0 (s3p / 洪水)
        :ARG1 (s3q / 电梯
            :mod (s3r / 扶手))
        :aspect activity)
    :op4 (s3s / 漂浮-01
        :ARG0 (s3t / 杂物
            :example (s3u / and
                :op1 (s3v / 桌椅)
                :op2 (s3w / 等)))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4g / 所有)
            :mod (s4h / 几乎)
            :place (s4i / city
                :name (s4j / name :op1 "香港")))
        :duration (s4k / temporal-quantity :quant (s4l / 数) :unit (s4m / 小时))
        :aspect performance)
    :op2 (s4n / 恢复-01
        :ARG0 s4c
        :temporal (s4o / 直至
            :op1 (s4p / 下午))
        :aspect performance)
    :op3 (s4q / 需要-01
        :ARG1 (s4r / 关闭-01
            :ARG1 (s4s / 站点
                :quant (s4t / 多个)
                :part (s4u / company
                    :name (s4v / name :op1 "港铁")))
            :aspect process)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / 天文台
            :ARG1-of (s5d / identity-91
                :ARG2 (s5e / 机构
                    :mod (s5f / 气象))
                :aspect state))
        :ARG1 (s5g / 信号
            :mod (s5h / 警告)
            :mod (s5i / 暴雨)
            :mod (s5j / and
                :op1 (s5k / 黄色)
                :op2 (s5l / 红色)
                :op3 (s5m / 黑色
                    :mod (s5n / 级别
                        :ARG1-of (s5o / have-degree-91
                            :ARG2 (s5p / 高)
                            :ARG3 (s5q / 最)
                            :aspect state)))))
        :temporal (s5r / 内
            :op1 (s5s / temporal-quantity :quant 2 :unit (s5t / 小时)))
        :manner (s5u / 相继)
        :aspect performance)
    :op2 (s5v / 维持-01
        :ARG1 (s5w / 黑雨)
        :duration (s5x / temporal-quantity :quant 16 :unit (s5y / 小时) :mod (s5z / 超过))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 启动-01
        :ARG0 (s6c / 政府)
        :ARG1 (s6d / 情况
            :mod (s6e / 极端))
        :ord (s6f / ordinal-entity :value 1 :unit (s6g / 次))
        :aspect performance)
    :op2 (s6h / 停课-01
        :ARG0 (s6i / 学校
            :place (s6j / region
                :name (s6k / name :op1 "全" :op2 "港")))
        :aspect performance)
    :op3 (s6l / 上班-01
        :ARG0 (s6m / 上班族
            :quant (s6n / 大部分))
        :polarity -
        :aspect state)
    :op4 (s6o / 指-02
        :ARG0 (s6p / government-organization
            :name (s6q / name :op1 "医管局")
            :ARG1-of (s6r / identity-91
                :ARG2 (s6s / 机构
                    :mod (s6t / 公立)
                    :mod (s6u / 医疗))
                :aspect state))
        :ARG1 (s6v / and
            :op1 (s6w / 受伤-01
                :ARG0 (s6x / 人 :quant 110)
                :temporal (s6y / date-entity
                    :weekday (s6z / 星期五)
                    :dayperiod (s6z2 / 下午))
                :temporal (s6z3 / 暴雨)
                :aspect performance)
            :op2 (s6z4 / 送院-00
                :ARG1 s6x
                :aspect performance)
            :op3 (s6z5 / 严重-01
                :ARG0 (s6z6 / 情况
                    :possessor (s6z7 / 人 :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 录得-01
    :ARG0 (s7b / 天文台)
    :ARG1 (s7c / 雨量
        :quant (s7d / distance-quantity :quant 158.1 :unit (s7e / 毫米))
        :frequency (s7f / 小时
            :mod (s7g / 每))
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7i / 高)
            :ARG3 (s7j / 最)
            :range (s7k / 以来
                :op1 (s7l / date-entity :year 1884))
            :aspect state))
    :temporal (s7m / between
        :op1 (s7n / date-entity
            :weekday (s7o / 星期四)
            :time (s7p / h23m00))
        :op2 (s7q / date-entity
            :dayperiod (s7r / 午夜)))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG1-of (s8f / 隔-00
                :ARG2 (s8g / 河 :quant 1)
                :aspect state))
        :mod (s8h / 同样)
        :aspect performance)
    :op2 (s8i / 遭遇-01
        :ARG0 (s8j / 出入口
            :part (s8k / station
                :name (s8l / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8m / 位于-01
                    :ARG1 (s8n / city-district
                        :name (s8o / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8p / 浸-01
            :ARG2 (s8q / 水)
            :aspect process)
        :mod (s8r / 同样)
        :aspect performance)
    :op3 (s8s / 困-01
        :ARG1 (s8t / 人
            :quant (s8u / 约 :op1 100))
        :place (s8v / 站内)
        :aspect state)
    :op4 (s8w / 停驶-00
        :ARG0 (s8x / 列车
            :ARG0-of (s8y / 开往-01
                :ARG1 (s8z / 地
                    :quant (s8z2 / 多))
                :source s8d
                :aspect habitual))
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / 录得-01
    :ARG1 (s9b / 降雨量
        :quant (s9c / distance-quantity :quant 465.5 :unit (s9d / 毫米))
        :duration (s9e / temporal-quantity :quant 12 :unit (s9f / 小时))
        :ARG1-of (s9g / have-degree-91
            :ARG2 (s9h / 高)
            :ARG3 (s9i / 最)
            :mod (s9j / 同样)
            :range (s9k / 以来
                :op1 (s9l / 纪录))
            :aspect state))
    :temporal (s9m / date-entity :year 2023 :month 9 :day 8)
    :place (s9n / 当地)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 表示-02
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10d / and
        :op1 (s10e / 开始-01
            :ARG1 (s10f / 排洪-01
                :ARG0 s10b
                :aspect process)
            :temporal (s10g / date-entity :time (s10h / h00m15))
            :aspect performance)
        :op2 (s10i / 加大-01
            :ARG0 s10b
            :ARG1 (s10j / 流量
                :mod (s10k / 排洪))
            :temporal (s10l / temporal-quantity
                :quant 3
                :unit (s10m / 小时)
                :temporal (s10n / 后
                    :op1 s10e))
            :aspect process))
    :temporal (s10o / date-entity
        :weekday (s10p / 星期五)
        :dayperiod (s10q / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-01
            :temporal (s11f / date-entity :time (s11g / h00m00))
            :aspect process)
        :temporal (s11h / date-entity :year 2023 :month 9 :day 7 :time (s11i / h23m44))
        :aspect performance)
    :op2 (s11j / 指-02
        :ARG0 (s11k / 官员)
        :ARG1 (s11l / and
            :op1 (s11m / 接获-01
                :ARG0 s11k
                :ARG1 (s11n / 通知-01
                    :ARG0 (s11o / city
                        :name (s11p / name :op1 "深圳")))
                :manner (s11q / 提早
                    :quant (s11r / temporal-quantity :quant 45 :unit (s11s / 分钟)))
                :aspect performance)
            :op2 (s11t / 联络-01
                :ARG0 s11k
                :ARG1 (s11u / 部门
                    :mod (s11v / 各))
                :purpose (s11w / 准备-01
                    :ARG0 s11u
                    :aspect process)
                :aspect performance))
        :aspect performance)
    :op3 (s11x / 表示-02
        :ARG0 s11k
        :ARG1 (s11y / 有-03
            :polarity -
            :ARG0 (s11z / and
                :op1 (s11z2 / 浸-01
                    :ARG2 (s11z3 / 水)
                    :place (s11z4 / 区
                        :quant (s11z5 / 多))
                    :aspect process)
                :op2 (s11z6 / 排洪-01
                    :aspect process))
            :ARG1 (s11z7 / 关系
                :mod (s11z8 / 直接))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-01
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / 雨势
            :possessor (s12f / city
                :name (s12g / name :op1 "香港"))
            :ARG1-of (s12h / 遇-01
                :frequency (s12i / rate-entity-91
                    :ARG1 1
                    :ARG2 (s12j / temporal-quantity :quant 500 :unit (s12k / 年)))
                :aspect habitual))
        :aspect performance)
    :op2 (s12l / identity-91
        :ARG1 (s12m / 概率
            :topic (s12n / 达到-01
                :ARG0 (s12o / 雨量
                    :mod (s12p / 记载
                        :mod (s12q / 过往)))
                :ARG1 (s12r / 雨势
                    :mod (s12s / 如此))
                :frequency (s12t / 每年)
                :aspect habitual))
        :ARG2 (s12u / percentage-entity :value 0.2)
        :aspect state)
    :op3 (s12v / 应对-01
        :ARG0 s12c
        :polarity -
        :manner (s12w / 提早-01
            :degree intensifier
            :aspect process)
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-91
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)))
    :ARG1 (s13h / and
        :op1 (s13i / 大-01
            :ARG0 (s13j / 雨势)
            :degree intensifier
            :topic (s13k / 大雨
                :mod (s13l / 这场))
            :aspect state)
        :op2 (s13m / 遇-01
            :ARG1 s13j
            :frequency (s13n / rate-entity-91
                :ARG1 1
                :ARG2 (s13o / temporal-quantity :quant 500 :unit (s13p / 年)))
            :ARG1-of (s13q / 提及-01
                :ARG0 (s13r / 同事)
                :aspect performance)
            :aspect habitual)
        :op3 (s13s / 大-01
            :ARG0 (s13t / 雨)
            :aspect state)
        :op4 (s13u / 突然-01
            :ARG0 s13t
            :aspect state)
        :op5 (s13v / have-reason-91
            :ARG1 (s13w / 预告-01
                :ARG0 (s13x / person :refer-person 1st :refer-number plural)
                :polarity -
                :manner (s13y / 提早-01
                    :degree intensifier
                    :manner (s13z / 应对-01
                        :ARG0 s13x
                        :ARG1 (s13z2 / natural-disaster
                            :name (s13z3 / name :op1 "苏拉")
                            :ARG1-of (s13z4 / identity-91
                                :ARG2 (s13z5 / 台风)
                                :aspect state)
                            :temporal (s13z6 / 之前))
                        :aspect performance)
                    :aspect process)
                :aspect process)
            :ARG2 (s13z7 / 低-01
                :ARG0 (s13z8 / 程度
                    :mod (s13z9 / 预测-01
                        :aspect state))
                :degree intensifier
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 宣布-01
        :ARG0 (s14c / 政府)
        :ARG1 (s14d / 启动-01
            :ARG0 s14c
            :ARG1 (s14e / 状况
                :mod (s14f / 极端))
            :aspect performance)
        :temporal (s14g / date-entity
            :dayperiod (s14h / 清晨)
            :time (s14i / h05m30))
        :aspect performance)
    :op2 (s14j / 要求-01
        :ARG0 s14c
        :ARG1 (s14k / 学校
            :quant (s14l / 所有))
        :ARG2 (s14m / 停课-01
            :ARG0 s14k
            :aspect process)
        :aspect performance)
    :op3 (s14n / but-91
        :ARG2 (s14o / 呼吁-01
            :ARG0 s14c
            :ARG1 (s14p / 雇主)
            :ARG2 (s14q / 参考-01
                :ARG0 s14p
                :ARG1 (s14r / 情况
                    :mod (s14s / 台风))
                :purpose (s14t / 安排-01
                    :ARG0 s14p
                    :ARG1 (s14u / 工作
                        :mod (s14v / 弹性))
                    :aspect process)
                :aspect process)
            :mod (s14w / 只)
            :temporal (s14x / 直至
                :op1 (s14y / date-entity
                    :dayperiod (s14z / 早上)
                    :time (s14zz / h07m00)))
            :aspect performance))
    :op4 (s14z3 / 另发-01
        :ARG0 s14c
        :ARG1 (s14z4 / 指引
            :ARG0-of (s14z5 / 指-02
                :ARG1 (s14z6 / 要求-01
                    :polarity -
                    :ARG0 s14c
                    :ARG1 (s14z7 / 雇员
                        :mod (s14z8 / 外
                            :op1 (s14z9 / 人员
                                :mod (s14za / 必要))))
                    :ARG2 (s14zb / 返回-01
                        :ARG0 s14z7
                        :ARG1 (s14zc / 地点
                            :mod (s14zd / 工作))
                        :aspect process)
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :op5 (s14ze / 解释-01
        :ARG0 (s14zf / 当局)
        :ARG1 (s14zg / identity-91
            :ARG1 s14z4
            :ARG2 (s14zh / 资料
                :mod (s14zi / 补充))
            :aspect state)
        :aspect performance)
    :op6 (s14zj / 指-02
        :ARG0 s14zf
        :ARG1 (s14zk / 行之有效-01
            :ARG1 (s14zl / 机制)
            :aspect state)
        :aspect performance)
    :op7 (s14zm / 回应-01
        :ARG0 s14zf
        :polarity -
        :manner (s14zn / 正面)
        :ARG1 (s14zo / 要求-01
            :polarity -
            :ARG0 s14zf
            :temporal s14d
            :reason (s14zs / umr-unknown)
            :aspect performance)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :polarity -
        :ARG1 (s15c / 系统
            :mod (s15d / 紧急)
            :mod (s15e / 短讯)
            :ARG1-of (s15f / 搭建-01
                :instrument (s15g / monetary-quantity :quant 150000000 :unit (s15h / 港元))
                :aspect performance))
        :temporal (s15i / 暴雨)
        :aspect performance)
    :op2 (s15j / 说-01
        :ARG0 (s15k / individual-person
            :name (s15l / name :op1 "卓永兴")
            :ARG1-of (s15m / have-org-role-91
                :ARG2 (s15n / government-organization
                    :name (s15o / name :op1 "政务司"))
                :ARG3 (s15p / 司长
                    :mod (s15q / 副))))
        :ARG1 (s15r / 认为-02
            :ARG0 (s15s / person :refer-person 1st :refer-number singular)
            :ARG1 (s15t / have-reason-91
                :ARG1 (s15u / 必要-01
                    :polarity -
                    :ARG0 (s15v / 告知-01
                        :ARG1 (s15w / 情况
                            :mod (s15x / 明显)
                            :mod (s15y / 如此))
                        :ARG2 (s15z / 市民)
                        :instrument s15c
                        :manner (s15za / 发信-01
                            :aspect process)
                        :aspect process)
                    :aspect state)
                :ARG2 (s15zb / 知道-01
                    :ARG0 (s15zc / 公众
                        :quant (s15zd / 所有)
                        :ARG0-of (s15ze / 清醒-01
                            :aspect state))
                    :ARG1 (s15zf / 降-03
                        :ARG1 (s15zg / 暴雨)
                        :aspect process)
                    :aspect state)
                :aspect state)
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (document-creation-time :before s1i)
               (document-creation-time :before s1m)
               (document-creation-time :before s1o)
               (document-creation-time :before s1q)
               (document-creation-time :before s1v)
               (s1v :overlap s1y)
               (document-creation-time :before s2i)
               (s2i :overlap s2b)
               (s2b :overlap s2k)
               (s2k :overlap s2m)
               (document-creation-time :before s2r)
               (document-creation-time :before s3b)
               (s3b :overlap s3e)
               (document-creation-time :before s3n)
               (s3n :overlap s3j)
               (document-creation-time :before s3o)
               (document-creation-time :before s3s)
               (document-creation-time :before s4b)
               (document-creation-time :before s4n)
               (s4n :overlap s4p)
               (document-creation-time :before s4q)
               (s4q :overlap s4r)
               (document-creation-time :before s5b)
               (s5b :overlap s5o)
               (document-creation-time :before s5v)
               (document-creation-time :before s6b)
               (document-creation-time :before s6h)
               (document-creation-time :before s6l)
               (document-creation-time :before s6o)
               (document-creation-time :before s6y)
               (s6y :overlap s6w)
               (s6o :overlap s6w)
               (s6w :after s6z4)
               (s6w :overlap s6z5)
               (document-creation-time :before s7n)
               (document-creation-time :before s7q)
               (document-creation-time :before s7l)
               (s7n :overlap s7a)
               (s7a :overlap s7h)
               (document-creation-time :before s8b)
               (document-creation-time :before s8i)
               (s8i :overlap s8m)
               (s8i :overlap s8p)
               (document-creation-time :before s8s)
               (document-creation-time :before s8w)
               (s8b :overlap s8f)
               (s8w :overlap s8y)
               (document-creation-time :before s9m)
               (s9m :overlap s9a)
               (s9a :overlap s9g)
               (document-creation-time :before s10a)
               (document-creation-time :before s10g)
               (document-creation-time :before s10o)
               (s10o :overlap s10a)
               (s10a :overlap s10e)
               (s10g :overlap s10e)
               (s10e :overlap s10f)
               (s10e :after s10i)
               (document-creation-time :before s11h)
               (document-creation-time :before s11f)
               (s11h :overlap s11b)
               (s11b :after s11e)
               (s11f :overlap s11e)
               (document-creation-time :before s11j)
               (s11j :overlap s11m)
               (s11m :after s11t)
               (s11t :overlap s11w)
               (document-creation-time :before s11x)
               (s11x :overlap s11y)
               (s11y :overlap s11z2)
               (s11y :overlap s11z6)
               (document-creation-time :before s12b)
               (s12b :overlap s12h)
               (document-creation-time :overlap s12l)
               (s12l :overlap s12n)
               (document-creation-time :before s12v)
               (s12v :overlap s12w)
               (document-creation-time :before s13a)
               (s13a :overlap s13i)
               (s13a :overlap s13m)
               (s13m :overlap s13q)
               (s13i :overlap s13s)
               (s13s :overlap s13u)
               (s13a :overlap s13v)
               (s13v :overlap s13w)
               (s13w :overlap s13y)
               (s13y :overlap s13z)
               (s13z :overlap s13z4)
               (s13v :overlap s13z7)
               (s13z7 :overlap s13z9)
               (document-creation-time :before s14g)
               (document-creation-time :before s14y)
               (s14g :overlap s14b)
               (s14b :overlap s14d)
               (document-creation-time :before s14j)
               (s14j :overlap s14m)
               (document-creation-time :before s14o)
               (s14o :overlap s14q)
               (s14q :overlap s14t)
               (document-creation-time :before s14z3)
               (s14y :overlap s14z3)
               (s14z3 :before s14b)
               (s14z3 :overlap s14z5)
               (s14z5 :overlap s14z6)
               (s14z6 :overlap s14zb)
               (document-creation-time :before s14ze)
               (s14ze :overlap s14zg)
               (document-creation-time :before s14zj)
               (s14zj :overlap s14zk)
               (document-creation-time :before s14zm)
               (s14zm :overlap s14zo)
               (s14zo :overlap s14d)
               (document-creation-time :before s15b)
               (s15b :before s15f)
               (document-creation-time :before s15j)
               (s15j :overlap s15r)
               (s15r :overlap s15t)
               (s15t :overlap s15u)
               (s15u :overlap s15v)
               (s15v :overlap s15za)
               (s15t :overlap s15zb)
               (s15zb :overlap s15zf)
               (s15zb :overlap s15ze))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1i)
            (author :full-affirmative s1m)
            (author :full-affirmative s1o)
            (author :full-affirmative s1q)
            (author :full-affirmative s1v)
            (author :full-affirmative s1y)
            (author :full-affirmative s2b)
            (author :full-affirmative s2k)
            (author :full-affirmative s2m)
            (author :full-affirmative s2p)
            (author :full-affirmative s2r)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3j)
            (author :full-affirmative s3o)
            (author :full-affirmative s3s)
            (author :full-affirmative s4b)
            (author :full-affirmative s4n)
            (author :full-affirmative s4q)
            (author :full-affirmative s4r)
            (author :full-affirmative s5b)
            (author :full-affirmative s5d)
            (author :full-affirmative s5o)
            (author :full-affirmative s5v)
            (author :full-affirmative s6b)
            (author :full-affirmative s6h)
            (author :full-negative s6l)
            (author :full-affirmative s6o)
            (author :full-affirmative s6r)
            (author :full-affirmative s6w)
            (author :full-affirmative s6z4)
            (author :full-affirmative s6z5)
            (author :full-affirmative s7a)
            (author :full-affirmative s7h)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s8i)
            (author :full-affirmative s8m)
            (author :full-affirmative s8p)
            (author :full-affirmative s8s)
            (author :full-affirmative s8w)
            (author :full-affirmative s8y)
            (author :full-affirmative s9a)
            (author :full-affirmative s9g)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10f)
            (author :full-affirmative s10i)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11j)
            (author :full-affirmative s11m)
            (author :full-affirmative s11t)
            (author :full-affirmative s11w)
            (author :full-affirmative s11x)
            (author :partial-negative s11y)
            (author :full-affirmative s11z2)
            (author :full-affirmative s11z6)
            (author :full-affirmative s12b)
            (author :full-affirmative s12h)
            (author :full-affirmative s12l)
            (author :full-affirmative s12n)
            (author :partial-negative s12v)
            (author :partial-negative s12w)
            (author :full-affirmative s13a)
            (author :full-affirmative s13i)
            (author :full-affirmative s13m)
            (author :full-affirmative s13q)
            (author :full-affirmative s13s)
            (author :full-affirmative s13u)
            (author :full-affirmative s13v)
            (author :partial-negative s13w)
            (author :partial-negative s13y)
            (author :full-affirmative s13z)
            (author :full-affirmative s13z4)
            (author :full-affirmative s13z7)
            (author :neutral-affirmative s13z9)
            (author :full-affirmative s14b)
            (author :full-affirmative s14d)
            (author :full-affirmative s14j)
            (author :full-affirmative s14m)
            (author :full-affirmative s14o)
            (author :full-affirmative s14q)
            (author :full-affirmative s14t)
            (author :full-affirmative s14z3)
            (author :full-affirmative s14z5)
            (author :full-negative s14z6)
            (author :full-negative s14zb)
            (author :full-affirmative s14ze)
            (author :full-affirmative s14zg)
            (author :full-affirmative s14zj)
            (author :full-affirmative s14zk)
            (author :full-negative s14zm)
            (author :full-negative s14zo)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15j)
            (author :full-affirmative s15r)
            (author :full-affirmative s15t)
            (author :full-negative s15u)
            (author :full-negative s15v)
            (author :full-negative s15za)
            (author :full-affirmative s15zb)
            (author :full-affirmative s15ze)
            (author :full-affirmative s15zf))
    :coref ((s1e :same-entity s2f)
            (s2f :same-entity s4i)
            (s1g :same-entity s8d)
            (s8d :same-entity s10b)
            (s10b :same-entity s11o)
            (s1c :same-entity s6z3)
            (s1c :same-entity s8c)
            (s1c :same-entity s15i)
            (s1r :same-event s6d)
            (s1q :same-event s6b)
            (s6b :same-event s14d)
            (s1w :same-entity s11c)
            (s11c :same-entity s12c)
            (s12c :same-entity s14c)
            (s1x :same-entity s12e)
            (s12e :same-entity s13j)
            (s1y :same-event s12h)
            (s12h :same-event s13m)
            (s5c :same-entity s7b)
            (s2s :same-entity s3p)
            (s10f :same-event s11e)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / 重创-01
        :ARG0 (s1c / 暴雨)
        :ARG1 (s1d / and
            :op1 (s1e / city
                :name (s1f / name :op1 "香港"))
            :op2 (s1g / city
                :name (s1h / name :op1 "深圳")))
        :aspect performance)
    :op2 (s1i / 出现-01
        :ARG0 (s1j / 地
            :quant (s1k / 多))
        :ARG1 (s1l / and
            :op1 (s1m / 浸-01
                :ARG2 (s1n / 水)
                :aspect performance)
            :op2 (s1o / 倾泻-01
                :ARG1 (s1p / 山泥)
                :aspect performance))
        :aspect performance)
    :op3 (s1q / 启动-01
        :ARG0 s1e
        :ARG1 (s1r / 情况
            :mod (s1s / 极端)
            :duration (s1t / temporal-quantity
                :quant 16
                :unit (s1u / 小时)))
        :aspect performance)
    :op4 (s1v / 形容-03
        :ARG0 (s1w / 当局)
        :ARG1 (s1x / 雨势)
        :ARG2 (s1y / rate-entity-91
            :ARG3 (s1z / temporal-quantity
                :quant 500
                :unit (s1z2 / 年))
            :aspect habitual)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 降-03
        :ARG0 (s2c / 区
            :mod (s2d / 各)
            :part-of (s2e / city
                :name (s2f / name :op1 "香港")))
        :ARG1 (s2g / 暴雨)
        :manner (s2h / 普遍)
        :temporal (s2i / 起
            :op1 (s2j / date-entity :day 7))
        :cause (s2k / 影响-01
            :ARG0 (s2l / 云带
                :ARG1-of (s2m / 残留-01
                    :ARG0 (s2n / natural-disaster
                        :name (s2o / name :op1 "海葵")
                        :ARG1-of (s2p / identity-91
                            :ARG2 (s2q / 风暴)
                            :aspect state))
                    :aspect state))
            :ARG1 s2c
            :aspect performance)
        :aspect performance)
    :op2 (s2r / 涌入-01
        :ARG0 (s2s / 洪水)
        :ARG1 (s2t / and
            :op1 (s2u / 大堂
                :part-of (s2v / station
                    :name (s2w / name :op1 "港铁" :op2 "黄大仙" :op3 "站")))
            :op2 (s2x / 月台
                :part-of s2v))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / building
            :name (s3d / name :op1 "黄大仙" :op2 "中心")
            :ARG0-of (s3e / 邻近-01
                :ARG1 (s3f / 地铁站)
                :aspect state))
        :ARG2 (s3g / 重灾区
            :mod (s3h / 另)
            :quant 1
            :unit (s3i / 个))
        :aspect state)
    :op2 (s3j / 淹没-01
        :ARG1 (s3k / 餐厅
            :place (s3l / 底层
                :mod (s3m / 地下)))
        :temporal (s3n / date-entity :day 8)
        :aspect performance)
    :op3 (s3o / 浸泡-01
        :ARG0 (s3p / 洪水)
        :ARG1 (s3q / 电梯
            :mod (s3r / 扶手))
        :aspect activity)
    :op4 (s3s / 漂浮-01
        :ARG0 (s3t / 杂物
            :example (s3u / and
                :op1 (s3v / 桌椅)
                :op2 (s3w / 等)))
        :aspect activity))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 暂停-01
        :ARG1 (s4c / 服务
            :mod (s4d / and
                :op1 (s4e / 巴士)
                :op2 (s4f / 电车))
            :quant (s4g / 所有)
            :place (s4h / city
                :name (s4i / name :op1 "香港")))
        :mod (s4j / 几乎)
        :duration (s4k / temporal-quantity
            :quant (s4l / 数)
            :unit (s4m / 小时))
        :temporal (s4n / 直至
            :op1 (s4o / 恢复-01
                :ARG1 s4c
                :temporal (s4p / 下午)
                :aspect performance))
        :aspect performance)
    :op2 (s4q / 需要-01
        :ARG1 (s4r / 关闭-01
            :ARG1 (s4s / 站点
                :quant (s4t / 多个)
                :part-of (s4u / company
                    :name (s4v / name :op1 "港铁")))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 发出-01
        :ARG0 (s5c / organization
            :name (s5d / name :op1 "天文台")
            :ARG1-of (s5e / identity-91
                :ARG2 (s5f / 机构
                    :mod (s5g / 气象))
                :aspect state))
        :ARG1 (s5h / 信号
            :mod (s5i / 警告)
            :topic (s5j / 暴雨)
            :mod (s5k / and
                :op1 (s5l / 黄色)
                :op2 (s5m / 红色)
                :op3 (s5n / 黑色
                    :mod (s5o / 级别
                        :ARG1-of (s5p / have-degree-91
                            :ARG2 (s5q / 高)
                            :ARG3 (s5r / 最)
                            :aspect state)))))
        :manner (s5s / 相继)
        :temporal (s5t / 内
            :op1 (s5u / temporal-quantity
                :quant 2
                :unit (s5v / 小时)))
        :aspect performance)
    :op2 (s5w / 维持-01
        :ARG1 (s5x / 黑雨)
        :duration (s5y / temporal-quantity
            :quant 16
            :unit (s5z / 小时)
            :mod (s5z2 / 超过))
        :mod (s5z3 / 一共)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 启动-01
        :ARG0 (s6c / 政府)
        :ARG1 (s6d / 情况
            :mod (s6e / 极端))
        :ord (s6f / ordinal-entity
            :value 1
            :unit (s6g / 次))
        :aspect performance)
    :op2 (s6h / 停课-01
        :ARG0 (s6i / 学校
            :place (s6j / region
                :name (s6k / name :op1 "全" :op2 "港")))
        :aspect performance)
    :op3 (s6l / 上班-01
        :ARG0 (s6m / 上班族
            :quant (s6n / 大部分))
        :polarity -
        :aspect state)
    :op4 (s6o / 指-02
        :ARG0 (s6p / government-organization
            :name (s6q / name :op1 "医管局")
            :ARG1-of (s6r / identity-91
                :ARG2 (s6s / 机构
                    :mod (s6t / 公立)
                    :mod (s6u / 医疗))
                :aspect state))
        :ARG1 (s6v / and
            :op1 (s6w / 受伤-01
                :ARG0 (s6x / 人
                    :quant 110)
                :temporal (s6y / date-entity
                    :weekday (s6z / 星期五)
                    :dayperiod (s6z1 / 下午))
                :place (s6z2 / 暴雨)
                :aspect performance)
            :op2 (s6z3 / 送院-00
                :ARG1 s6x
                :aspect performance)
            :op3 (s6z4 / 严重-01
                :ARG0 (s6z5 / 情况
                    :possessor (s6z6 / 人
                        :quant 4))
                :aspect state))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 录得-01
    :ARG0 (s7b / organization
        :name (s7c / name :op1 "天文台"))
    :ARG1 (s7d / 雨量
        :ARG1-of (s7e / identity-91
            :ARG2 (s7f / distance-quantity
                :quant 158.1
                :unit (s7g / 毫米))
            :aspect state)
        :frequency (s7h / rate-entity-91
            :ARG2 (s7i / temporal-quantity
                :quant 1
                :unit (s7j / 小时))
            :aspect habitual)
        :ARG1-of (s7k / have-degree-91
            :ARG2 (s7l / 最高)
            :range (s7n / 以来
                :op1 (s7o / date-entity :year 1884))
            :aspect state))
    :temporal (s7p / between
        :op1 (s7q / date-entity
            :weekday (s7r / 星期四)
            :time (s7s / h23m00))
        :op2 (s7t / 午夜))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8b / 影响-01
        :ARG0 (s8c / 暴雨)
        :ARG1 (s8d / city
            :name (s8e / name :op1 "深圳")
            :ARG1-of (s8f / 隔-00
                :ARG0 (s8g / 河
                    :quant 1)
                :aspect state))
        :mod (s8h / 同样)
        :aspect performance)
    :op2 (s8i / 遭遇-01
        :ARG0 (s8j / 出入口
            :part-of (s8k / station
                :name (s8l / name :op1 "深圳" :op2 "火车站")
                :ARG0-of (s8m / 位于-01
                    :ARG1 (s8n / city-district
                        :name (s8o / name :op1 "罗湖"))
                    :aspect state)))
        :ARG1 (s8p / 浸-01
            :ARG2 (s8q / 水)
            :aspect performance)
        :mod (s8r / 同样)
        :aspect performance)
    :op3 (s8s / 困-01
        :ARG1 (s8t / 人
            :quant (s8u / 约
                :op1 100))
        :place (s8v / 站内)
        :aspect performance)
    :op4 (s8w / 停驶-00
        :ARG1 (s8x / 列车
            :ARG0-of (s8y / 开往-01
                :ARG1 (s8z / 地
                    :quant (s8z1 / 多))
                :source s8d
                :aspect activity))
        :aspect process))

# ::snt 9
# sentence level graph:
(s9a / 录得-01
    :ARG1 (s9b / 降雨量
        :ARG1-of (s9c / identity-91
            :ARG2 (s9d / distance-quantity
                :quant 465.5
                :unit (s9e / 毫米))
            :aspect state)
        :duration (s9f / temporal-quantity
            :quant 12
            :unit (s9g / 小时))
        :ARG1-of (s9h / have-degree-91
            :ARG2 (s9i / 新高)
            :range (s9k / 以来
                :op1 (s9m / 纪录))
            :aspect state))
    :place (s9n / 当地)
    :mod (s9o / 同样)
    :temporal (s9p / date-entity :day 8)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 表示-02
    :ARG0 (s10b / city
        :name (s10c / name :op1 "深圳"))
    :ARG1 (s10d / and
        :op1 (s10e / 开始-01
            :ARG0 s10b
            :ARG1 (s10f / 排洪-00
                :ARG0 s10b
                :aspect process)
            :temporal (s10g / date-entity
                :time (s10h / h00m15))
            :aspect process)
        :op2 (s10i / 加大-01
            :ARG0 s10b
            :ARG1 (s10j / 流量
                :mod (s10k / 排洪-00
                    :ARG0 s10b
                    :aspect process))
            :temporal (s10l / 后
                :op1 (s10m / temporal-quantity
                    :quant 3
                    :unit (s10n / 小时)))
            :aspect process))
    :temporal (s10o / date-entity
        :weekday (s10p / 星期五)
        :dayperiod (s10q / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 预告-01
        :ARG0 (s11c / government-organization
            :name (s11d / name :op1 "港府"))
        :ARG1 (s11e / 排洪-00
            :temporal (s11f / date-entity
                :time (s11g / h00m00))
            :aspect process)
        :temporal (s11h / date-entity
            :day 7
            :time (s11i / h23m44))
        :aspect performance)
    :op2 (s11j / 指-02
        :ARG0 (s11k / 官员)
        :ARG1 (s11l / and
            :op1 (s11m / 接获-01
                :ARG0 s11k
                :ARG1 (s11n / 通知-01
                    :ARG0 (s11o / city
                        :name (s11p / name :op1 "深圳"))
                    :aspect performance)
                :manner (s11q / 提早
                    :op1 (s11r / temporal-quantity
                        :quant 45
                        :unit (s11s / 分钟)))
                :aspect performance)
            :op2 (s11t / 联络-01
                :ARG0 s11k
                :ARG1 (s11u / 部门
                    :mod (s11v / 各))
                :purpose (s11w / 准备-01
                    :ARG0 s11k
                    :aspect process)
                :aspect performance))
        :aspect performance)
    :op3 (s11x / 表示-02
        :ARG0 s11k
        :ARG1 (s11y / 有-03
            :ARG0 (s11z / and
                :op1 (s11z1 / 浸-01
                    :ARG2 (s11z2 / 水)
                    :place (s11z3 / 区
                        :quant (s11z4 / 多))
                    :aspect performance)
                :op2 s11e)
            :ARG1 (s11z5 / 关系
                :mod (s11z6 / 直接))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 形容-03
        :ARG0 (s12c / government-organization
            :name (s12d / name :op1 "港府"))
        :ARG1 (s12e / 雨势
            :possessor (s12f / city
                :name (s12g / name :op1 "香港")))
        :ARG2 (s12h / rate-entity-91
            :ARG3 (s12i / temporal-quantity
                :quant 500
                :unit (s12j / 年))
            :aspect habitual)
        :aspect performance)
    :op2 (s12k / identity-91
        :ARG1 (s12l / 概率
            :mod (s12m / 达到-01
                :ARG1 (s12n / 雨势
                    :mod (s12o / 如此))
                :frequency (s12p / 每年)
                :manner (s12q / 记载-01
                    :ARG1 (s12r / 雨量)
                    :temporal (s12s / 过往)
                    :aspect performance)
                :aspect performance))
        :ARG2 (s12t / percentage-entity
            :value 0.2)
        :aspect state)
    :op3 (s12u / 应对-01
        :polarity -
        :manner (s12v / 提早
            :mod (s12w / 大幅))
        :aspect process))

# ::snt 13
# sentence level graph:
(s13a / 说-01
    :ARG0 (s13b / individual-person
        :name (s13c / name :op1 "陈国基")
        :ARG1-of (s13d / have-org-role-92
            :ARG2 (s13e / government-organization
                :name (s13f / name :op1 "政务司"))
            :ARG3 (s13g / 司长)
            :aspect state))
    :ARG1 (s13h / and
        :op1 (s13i / 大-01
            :ARG0 (s13j / 雨势)
            :degree intensifier
            :place (s13k / 大雨
                :mod (s13l / 这场))
            :aspect state)
        :op2 (s13m / 提及-01
            :ARG0 (s13n / 同事)
            :ARG1 (s13o / identity-91
                :ARG1 s13j
                :ARG2 (s13p / rate-entity-91
                    :ARG3 (s13q / temporal-quantity
                        :quant 500
                        :unit (s13r / 年))
                    :aspect habitual)
                :aspect state)
            :aspect performance)
        :op3 (s13s / and
            :op1 (s13t / 大-01
                :ARG0 (s13u / 雨)
                :aspect state)
            :op2 (s13v / 突然-01
                :ARG0 s13u
                :aspect state))
        :op4 (s13w / have-reason-91
            :ARG1 (s13x / 预告-01
                :ARG0 (s13y / person
                    :refer-person 1st
                    :refer-number plural)
                :polarity -
                :manner (s13z / 提早
                    :mod (s13z1 / 大幅))
                :manner (s13z2 / 应对-01
                    :ARG0 s13y
                    :ARG1 (s13z3 / natural-disaster
                        :name (s13z4 / name :op1 "苏拉")
                        :ARG1-of (s13z5 / identity-91
                            :ARG2 (s13z6 / 台风)
                            :aspect state))
                    :temporal (s13z7 / 之前)
                    :aspect performance)
                :aspect process)
            :ARG2 (s13z8 / 低-01
                :ARG0 (s13z9 / 程度
                    :ARG1-of (s13za / 预测-01
                        :aspect process))
                :degree intensifier
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 宣布-01
        :ARG0 (s14c / 政府)
        :ARG1 (s14d / 启动-01
            :ARG0 s14c
            :ARG1 (s14e / 状况
                :mod (s14f / 极端))
            :aspect performance)
        :temporal (s14g / date-entity
            :dayperiod (s14h / 清晨)
            :time (s14i / h05m30))
        :aspect performance)
    :op2 (s14j / 要求-01
        :ARG0 s14c
        :ARG1 (s14k / 学校
            :quant (s14l / 所有))
        :ARG2 (s14m / 停课-01
            :ARG0 s14k
            :aspect process)
        :aspect performance)
    :op3 (s14n / but-91
        :ARG2 (s14o / and
            :op1 (s14p / 呼吁-01
                :ARG0 s14c
                :ARG1 (s14q / 雇主)
                :ARG2 (s14r / 参考-01
                    :ARG0 s14q
                    :ARG1 (s14s / 情况
                        :mod (s14t / 台风))
                    :purpose (s14u / 安排-01
                        :ARG1 (s14v / 工作)
                        :manner (s14w / 弹性)
                        :aspect process)
                    :aspect process)
                :mod (s14x / 只)
                :aspect performance)
            :op2 (s14y / 发-01
                :ARG0 s14c
                :ARG1 (s14z / 指引
                    :ARG0-of (s14z1 / 指-02
                        :ARG1 (s14z2 / 要求-01
                            :polarity -
                            :ARG1 (s14z3 / 雇员
                                :subtraction (s14z4 / 人员
                                    :mod (s14z5 / 必要)))
                            :ARG2 (s14z6 / 返回-01
                                :ARG0 s14z3
                                :ARG1 (s14z7 / 地点
                                    :mod (s14z8 / 工作))
                                :aspect process)
                            :aspect process)
                        :aspect performance))
                :temporal (s14z9 / 直至
                    :op1 (s14za / date-entity
                        :dayperiod (s14zb / 早上)
                        :time (s14zc / h07m00)))
                :aspect performance)))
    :op4 (s14zd / 解释-01
        :ARG0 (s14ze / 当局)
        :ARG1 (s14zf / identity-91
            :ARG1 s14z
            :ARG2 (s14zg / 资料
                :mod (s14zh / 补充))
            :aspect state)
        :aspect performance)
    :op5 (s14zi / 指-02
        :ARG0 s14ze
        :ARG1 (s14zj / 行之有效-01
            :ARG0 (s14zk / 机制)
            :aspect state)
        :aspect performance)
    :op6 (s14zl / 回应-01
        :ARG0 s14ze
        :ARG1 (s14zm / 作出-01
            :ARG0 s14ze
            :ARG1 (s14zn / 要求-01
                :aspect performance)
            :polarity -
            :reason (s14zo / umr-unknown)
            :temporal (s14zp / 启动-01
                :ARG0 s14ze
                :ARG1 (s14zq / 情况
                    :mod (s14zr / 极端))
                :aspect performance)
            :manner (s14zs / 一并)
            :aspect performance)
        :polarity -
        :manner (s14zt / 正面)
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 使用-01
        :ARG1 (s15c / 系统
            :mod (s15d / 紧急)
            :mod (s15e / 短讯)
            :ARG1-of (s15f / 搭建-01
                :instrument (s15g / monetary-quantity
                    :quant 150000000
                    :unit (s15h / 港元))
                :aspect performance))
        :polarity -
        :place (s15i / 暴雨)
        :aspect performance)
    :op2 (s15j / 说-01
        :ARG0 (s15k / individual-person
            :name (s15l / name :op1 "卓永兴")
            :ARG1-of (s15m / have-org-role-92
                :ARG2 (s15n / government-organization
                    :name (s15o / name :op1 "政务司"))
                :ARG3 (s15p / 司长
                    :mod (s15q / 副))
                :aspect state))
        :ARG1 (s15r / 认为-02
            :ARG0 s15k
            :ARG1 (s15s / have-reason-91
                :ARG1 (s15t / 必要-01
                    :ARG0 (s15u / 告知-01
                        :ARG0 s15k
                        :ARG1 (s15v / 情况
                            :mod (s15w / 明显)
                            :mod (s15x / 如此))
                        :ARG2 (s15y / 市民)
                        :manner (s15z / 发信-00
                            :instrument s15c
                            :aspect process)
                        :aspect process)
                    :polarity -
                    :aspect state)
                :ARG2 (s15za / 知道-01
                    :ARG0 (s15zb / 公众
                        :quant (s15zc / 所有)
                        :ARG0-of (s15zd / 清醒-01
                            :aspect state))
                    :ARG1 (s15ze / 降-03
                        :ARG1 (s15zf / 暴雨)
                        :aspect performance)
                    :aspect state)
                :aspect state)
            :aspect state)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1b)
               (s1b :overlap s1i)
               (s1b :overlap s1q)
               (s1b :after s1v)
               (s1i :overlap s1m)
               (s1i :overlap s1o)
               (s1v :overlap s1y)
               (document-creation-time :before s2j)
               (s2j :overlap s2b)
               (s2b :overlap s2r)
               (s2b :overlap s2k)
               (s2k :overlap s2m)
               (s2b :overlap s2p)
               (document-creation-time :before s3n)
               (s3n :overlap s3j)
               (s3j :overlap s3o)
               (s3o :overlap s3s)
               (document-creation-time :overlap s3b)
               (s3b :overlap s3e)
               (document-creation-time :before s4b)
               (s4b :after s4o)
               (s4b :overlap s4q)
               (s4q :overlap s4r)
               (document-creation-time :before s4p)
               (s4p :overlap s4o)
               (document-creation-time :before s5b)
               (s5b :overlap s5w)
               (s5b :overlap s5p)
               (document-creation-time :before s6b)
               (s6b :overlap s6h)
               (s6b :overlap s6l)
               (document-creation-time :before s6o)
               (s6o :before s6w)
               (s6w :after s6z3)
               (s6w :overlap s6z4)
               (s6o :overlap s6r)
               (document-creation-time :before s6y)
               (s6y :overlap s6w)
               (document-creation-time :before s7q)
               (s7q :contained s7a)
               (s7a :overlap s7k)
               (s7a :overlap s7e)
               (s7a :overlap s7h)
               (document-creation-time :before s7o)
               (document-creation-time :before s8b)
               (s8b :overlap s8i)
               (s8i :overlap s8s)
               (s8s :overlap s8w)
               (s8b :overlap s8f)
               (s8i :overlap s8m)
               (s8w :overlap s8y)
               (document-creation-time :before s9p)
               (s9p :overlap s9a)
               (s9a :overlap s9h)
               (s9a :overlap s9c)
               (document-creation-time :before s10o)
               (s10o :overlap s10a)
               (s10a :after s10e)
               (s10e :overlap s10f)
               (s10e :after s10i)
               (s10i :overlap s10k)
               (document-creation-time :before s10g)
               (s10g :overlap s10e)
               (document-creation-time :before s11h)
               (s11h :overlap s11b)
               (s11b :after s11e)
               (document-creation-time :before s11f)
               (s11f :overlap s11e)
               (document-creation-time :before s11j)
               (s11j :before s11m)
               (s11j :before s11t)
               (s11m :after s11t)
               (s11m :before s11n)
               (s11t :overlap s11w)
               (document-creation-time :before s11x)
               (s11x :overlap s11y)
               (s11y :overlap s11z1)
               (document-creation-time :before s12b)
               (s12b :overlap s12h)
               (document-creation-time :overlap s12k)
               (s12k :overlap s12m)
               (s12m :before s12q)
               (document-creation-time :before s12u)
               (document-creation-time :before s13a)
               (s13a :before s13i)
               (s13a :before s13m)
               (s13m :overlap s13o)
               (s13a :before s13t)
               (s13a :before s13v)
               (s13a :before s13w)
               (s13w :overlap s13x)
               (s13x :overlap s13z2)
               (s13w :overlap s13z8)
               (s13z8 :overlap s13za)
               (document-creation-time :before s14g)
               (s14g :overlap s14b)
               (s14b :overlap s14d)
               (s14b :overlap s14j)
               (s14j :overlap s14m)
               (s14j :overlap s14p)
               (s14p :overlap s14r)
               (s14r :overlap s14u)
               (document-creation-time :before s14za)
               (s14za :overlap s14y)
               (s14b :after s14y)
               (s14y :overlap s14z1)
               (s14z1 :overlap s14z2)
               (s14z2 :overlap s14z6)
               (document-creation-time :before s14zd)
               (s14zd :overlap s14zf)
               (s14zd :overlap s14zi)
               (s14zi :overlap s14zj)
               (document-creation-time :before s14zl)
               (s14zl :overlap s14zm)
               (s14zm :overlap s14zn)
               (s14zm :overlap s14zp)
               (document-creation-time :before s15b)
               (s15b :after s15f)
               (document-creation-time :before s15j)
               (s15j :before s15r)
               (s15r :overlap s15s)
               (s15s :overlap s15t)
               (s15t :overlap s15u)
               (s15u :overlap s15z)
               (s15s :overlap s15za)
               (s15za :overlap s15ze)
               (s15za :overlap s15zd))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1i)
            (author :full-affirmative s1m)
            (author :full-affirmative s1o)
            (author :full-affirmative s1q)
            (author :full-affirmative s1v)
            (author :full-affirmative s1y)
            (author :full-affirmative s2b)
            (author :full-affirmative s2k)
            (author :full-affirmative s2m)
            (author :full-affirmative s2p)
            (author :full-affirmative s2r)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3j)
            (author :full-affirmative s3o)
            (author :full-affirmative s3s)
            (author :full-affirmative s4b)
            (author :full-affirmative s4o)
            (author :full-affirmative s4q)
            (author :full-affirmative s4r)
            (author :full-affirmative s5b)
            (author :full-affirmative s5p)
            (author :full-affirmative s5w)
            (author :full-affirmative s6b)
            (author :full-affirmative s6h)
            (author :full-negative s6l)
            (author :full-affirmative s6o)
            (author :full-affirmative s6r)
            (author :full-affirmative s6w)
            (author :full-affirmative s6z3)
            (author :full-affirmative s6z4)
            (author :full-affirmative s7a)
            (author :full-affirmative s7e)
            (author :full-affirmative s7h)
            (author :full-affirmative s7k)
            (author :full-affirmative s8b)
            (author :full-affirmative s8f)
            (author :full-affirmative s8i)
            (author :full-affirmative s8m)
            (author :full-affirmative s8p)
            (author :full-affirmative s8s)
            (author :full-affirmative s8w)
            (author :full-affirmative s8y)
            (author :full-affirmative s9a)
            (author :full-affirmative s9c)
            (author :full-affirmative s9h)
            (author :full-affirmative s10a)
            (author :full-affirmative s10e)
            (author :full-affirmative s10f)
            (author :full-affirmative s10i)
            (author :full-affirmative s10k)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11j)
            (author :full-affirmative s11m)
            (author :full-affirmative s11n)
            (author :full-affirmative s11t)
            (author :full-affirmative s11w)
            (author :full-affirmative s11x)
            (author :neutral-negative s11y)
            (author :full-affirmative s11z1)
            (author :full-affirmative s12b)
            (author :full-affirmative s12h)
            (author :full-affirmative s12k)
            (author :full-affirmative s12m)
            (author :full-affirmative s12q)
            (author :partial-negative s12u)
            (author :full-affirmative s13a)
            (author :full-affirmative s13i)
            (author :full-affirmative s13m)
            (author :full-affirmative s13o)
            (author :full-affirmative s13p)
            (author :full-affirmative s13t)
            (author :full-affirmative s13v)
            (author :full-affirmative s13w)
            (author :partial-negative s13x)
            (author :full-affirmative s13z2)
            (author :full-affirmative s13z5)
            (author :full-affirmative s13z8)
            (author :neutral-affirmative s13za)
            (author :full-affirmative s14b)
            (author :full-affirmative s14d)
            (author :full-affirmative s14j)
            (author :full-affirmative s14m)
            (author :full-affirmative s14p)
            (author :full-affirmative s14r)
            (author :full-affirmative s14u)
            (author :full-affirmative s14y)
            (author :full-affirmative s14z1)
            (author :full-negative s14z2)
            (author :full-affirmative s14z6)
            (author :full-affirmative s14zd)
            (author :full-affirmative s14zf)
            (author :full-affirmative s14zi)
            (author :full-affirmative s14zj)
            (author :full-negative s14zl)
            (author :full-negative s14zm)
            (author :full-negative s14zn)
            (author :full-affirmative s14zp)
            (author :full-negative s15b)
            (author :full-affirmative s15f)
            (author :full-affirmative s15j)
            (author :full-affirmative s15r)
            (author :full-affirmative s15s)
            (author :full-negative s15t)
            (author :full-affirmative s15u)
            (author :full-affirmative s15z)
            (author :full-affirmative s15za)
            (author :full-affirmative s15zd)
            (author :full-affirmative s15ze))
    :coref ((s1c :same-event s2g)
            (s2g :same-event s5j)
            (s5j :same-event s6z2)
            (s6z2 :same-event s8c)
            (s8c :same-event s15i)
            (s1e :same-entity s2e)
            (s2e :same-entity s4h)
            (s4h :same-entity s12f)
            (s1g :same-entity s8d)
            (s8d :same-entity s10b)
            (s10b :same-entity s11o)
            (s11c :same-entity s12c)
            (s6c :same-entity s14c)
            (s14c :same-entity s14ze)
            (s1w :same-entity s14ze)
            (s5c :same-entity s7b)
            (s1y :same-event s12h)
            (s12h :same-event s13p)
            (s1r :same-entity s6d)
            (s6d :same-entity s14e)
            (s14e :same-entity s14zq)
            (s1q :same-event s6b)
            (s6b :same-event s14d)
            (s14d :same-event s14zp)
            (s1x :same-entity s12e)
            (s12e :same-entity s13j)
            (s1m :same-event s8p)
            (s8p :same-event s11z1)
            (s10f :same-event s11e)
            (s6h :same-event s14m)
            (s6i :same-entity s14k)
            (s13e :same-entity s15n))
)

### Gold annotation

# ::snt 1
# sentence level graph:
(s1m2 / and
    :snt1 (s1a / and
        :op1 (s1x15 / 重创-01
            :ARG0 (s1x16 / 暴雨)
            :ARG1 (s1a3 / and
                :op1 (s1c2 / city
                    :name (s1n2 / name
                        :op1 "香港"))
                :op2 (s1c / city
                    :name (s1n / name
                        :op1 "深圳")))
            :aspect performance)
        :op2 (s1x10 / 出现-01
            :ARG0 (s1x13 / 地
                :part s1a2
                :mod (s1x14 / 多))
            :ARG1 (s1a2 / and
                :op1 (s1x12 / 浸-01
                    :ARG2 (s1x18 / 水)
                    :aspect process)
                :op2 (s1x11 / 倾泻-01
                    :ARG1 (s1x17 / 山泥)
                    :aspect process))
            :aspect performance))
    :snt2 (s1a4 / and
        :op1 (s1x6 / 启动-01
            :ARG0 (s1s / s1c)
            :ARG1 (s1x7 / 情况
                :duration (s1t2 / temporal-quantity
                    :unit (s1x8 / 小时)
                    :quant 16)
                :mod (s1x9 / 极端))
            :aspect performance)
        :op2 (s1x / 形容-03
            :ARG0 (s1x5 / 当局)
            :ARG1 (s1x4 / 雨势)
            :ARG2 (s1x2 / 遇-01
                :aspect habitual
                :frequency (s1t / temporal-quantity
                    :unit (s1x3 / 年)
                    :quant 500))
            :aspect performance)))

# ::snt 2
# sentence level graph:
(s2a / and-91
    :op1 (s2x / 降-01
        :ARG1 (s2x2 / 暴雨)
        :place (s2x3 / 各区
            :part (s2c / city
                :name (s2n4 / name
                    :op1 "香港")))
        :manner (s2x5 / 普遍)
        :cause (s2x6 / 影响-01
            :ARG0 (s2x7 / 云带
                :ARG0-of (s2x4 / 残留-01
                    :cause (s2n2 / natural-disaster
                        :name (s2n3 / name
                            :op1 (s2x9 / 海葵))
                        :ARG1-of (s2i2 / identity-91
                            :ARG2 (s2x8 / 风暴)))))
            :aspect performance)
        :aspect state
        :temporal (s2x10 / 起
            :op1 (s2d / date-entity
                :day 7)))
    :op2 (s2x11 / 涌入-01
        :ARG0 (s2x12 / 洪水)
        :ARG1 (s2a2 / and
            :op1 (s2x13 / 大堂)
            :op2 (s2x15 / 月台)
            :part (s2s / station
                :name (s2n / name
                    :op1 "黄大仙"
                    :op2 "站")
                :part (s2x14 / 港铁)))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and-91
    :op1 (s3i2 / identity-91
        :ARG1 (s3b / building
            :name (s3n / name
                :op1 "黄大仙"
                :op2 "中心")
            :ARG0-of (s3x / 邻近-01
                :ARG1 (s3x2 / 地铁站)
                :aspect state))
        :ARG2 (s3x6 / 重灾区
            :mod (s3x7 / 另)
            :quant 1
            :unit (s3x8 / 个))
        :aspect state)
    :op2 (s3x9 / 淹没-01
        :ARG1 (s3x10 / 餐厅
            :place (s3x11 / 底层
                :mod (s3x12 / 地下)))
        :aspect performance
        :temporal (s3d / date-entity
            :day 8))
    :op3 (s3x13 / 浸泡-01
        :ARG1 (s3x14 / 电梯
            :mod (s3x15 / 扶手))
        :ARG2 (s3x16 / 洪水)
        :aspect state)
    :op4 (s3x17 / 漂浮-01
        :ARG0 (s3x18 / 杂物
            :ARG2-of (s3i3 / include-91
                :ARG1 (s3a2 / and
                    :op1 (s3x3 / 桌椅)
                    :op2 (s3x4 / 等))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and-91
    :op1 (s4x / 暂停-01
        :ARG1 (s4x2 / 服务-01
            :mod (s4a2 / and
                :op1 (s4x11 / 巴士)
                :op2 (s4x10 / 电车)
                :quant (s4x3 / 所有
                    :mod (s4x4 / 几乎))
                :place (s4c / city
                    :name (s4n / name
                        :op1 "香港"))))
        :duration (s4t / temporal-quantity
            :quant "数"
            :unit (s4u / 小时))
        :mod (s4m / 都)
        :aspect performance)
    :op2 (s4x5 / 恢复-01
        :ARG1 s4x2
        :temporal (s4x6 / 直至
            :op1 (s4t2 / 下午))
        :aspect performance)
    :op3 (s4x7 / 需要-01
        :ARG1 (s4x8 / 关闭-01
            :ARG1 (s4x9 / 站点
                :quant "多"
                :unit (s4x12 / 个)
                :part (s4x13 / 港铁))
            :aspect performance)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 发出-01
        :ARG0 (s5o / organization
            :name (s5n / name
                :op1 "天文台")
            :mod (s5x3 / 气象))
        :ARG1 (s5x5 / 信号
            :mod (s5x6 / 警告)
            :mod (s5x7 / 暴雨)
            :mod (s5a2 / and
                :op1 (s5x8 / 黄色)
                :op2 (s5x9 / 红色)
                :op3 (s5x10 / 黑色
                    :ARG1-of (s5i2 / identity-91
                        :ARG2 (s5x11 / 级别
                            :ARG1-of (s5h / have-degree-91
                                :ARG2 (s5x15 / 高)
                                :ARG3 (s5x17 / 最)))))))
        :temporal (s5x12 / 内
            :quant 2
            :unit (s5x13 / 小时))
        :aspect performance
        :manner (s5x16 / 相继))
    :op2 (s5x14 / 维持-01
        :ARG1 (s5n4 / natural-disaster
            :name (s5n5 / name
                :op1 "黑雨"))
        :duration (s5x2 / 超过-01
            :ARG1 (s5t / temporal-quantity
                :unit (s5x4 / 小时)
                :quant 16)
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 启动-01
        :ARG0 (s6g / 政府)
        :ARG1 (s6s / 情况
            :mod (s6e / 极端))
        :mod (s6a2 / 又)
        :aspect performance
        :cause-of (s6a3 / and
            :op1 (s6x2 / 停课-01
                :ARG0 (s6s2 / 学校
                    :possessor-of (s6x7 / 港
                        :mod (s6x8 / 全)))
                :aspect performance)
            :op2 (s6x3 / 上班-01
                :ARG0 (s6w / 上班族
                    :mod (s6m / 大部分))
                :polarity -
                :aspect state))
        :ord (s6o / ordinal-entity
            :unit (s6x19 / 次)
            :value 1))
    :op2 (s6x4 / 指-02
        :ARG0 (s6g3 / government-organization
            :name (s6n2 / name
                :op1 "医管局")
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x9 / 机构
                    :mod (s6x10 / 公立)
                    :mod (s6x11 / 医疗))))
        :ARG1 (s6a4 / and
            :op1 (s6c / consecutive
                :op1 (s6x5 / 受伤-01
                    :ARG0 (s6x21 / 人
                        :quant 110)
                    :aspect performance
                    :temporal (s6x13 / 暴雨))
                :op2 (s6x6 / 送院-00
                    :ARG0 (s6x14 / 人)
                    :aspect performance))
            :op2 (s6x15 / 严重-01
                :ARG0 (s6x16 / 情况
                    :possessor-of (s6x17 / 人
                        :quant 4))
                :aspect state)
            :temporal (s6d / date-entity
                :weekday (s6x12 / 星期五)
                :dayperiod (s6x20 / 下午)))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7x / 录得-01
    :ARG0 (s7o / organization
        :name (s7n / name
            :op1 "天文台"))
    :ARG1 (s7x4 / 雨量
        :quant 158.1
        :unit (s7x5 / 毫米)
        :frequency (s7x3 / 每小时)
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7x11 / 高)
            :ARG3 (s7x12 / 最)
            :range (s7x13 / 以来
                :op1 (s7x14 / 纪录
                    :ARG1-of (s7h2 / have-start-91
                        :ARG2 (s7d2 / date-entity
                            :year 1884))))))
    :aspect performance
    :duration (s7r / range-91
        :ARG1 (s7d3 / date-entity
            :time (s7x7 / 23h00m))
        :ARG2 (s7d4 / date-entity
            :dayperiod (s7x2 / 午夜))
        :temporal (s7d / date-entity
            :weekday (s7x6 / 星期四)
            :dayperiod (s7x16 / 晚))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 影响-01
        :ARG0 (s8x5 / 暴雨)
        :ARG1 (s8c / city
            :name (s8n / name
                :op1 "深圳")
            :ARG0-of (s8x3 / 隔-01
                :ARG1 (s8x16 / 河
                    :quant 1)
                :aspect state))
        :mod (s8x6 / 同样)
        :aspect performance)
    :op2 (s8x7 / 遭遇-01
        :ARG0 (s8x8 / 出入口
            :part (s8s / station
                :name (s8n2 / name
                    :op1 "深圳"
                    :op2 "火车站")
                :ARG0-of (s8x2 / 位于-01
                    :ARG1 (s8c2 / city-district
                        :name (s8n3 / name
                            :op1 "罗湖")))))
        :ARG1 (s8x11 / 浸-01
            :ARG2 (s8x19 / 水)
            :aspect process)
        :mod (s8x12 / 同样)
        :aspect performance
        :cause-of (s8a2 / and
            :op1 (s8x17 / 困-01
                :ARG1 (s8x20 / 人
                    :quant (s8x21 / 约
                        :quant 100))
                :ARG2 (s8x18 / 站内
                    :part s8s)
                :aspect state)
            :op2 (s8x4 / 停驶-00
                :ARG1 (s8x9 / 列车
                    :ARG0-of (s8x10 / 开往-01
                        :ARG1 (s8x15 / 深圳)
                        :ARG2 (s8x13 / 地
                            :mod (s8x14 / 多))))
                :aspect state))))

# ::snt 9
# sentence level graph:
(s9x / 录得-01
    :ARG1 (s9x2 / 降雨量
        :quant 465.5
        :unit (s9x3 / 毫米)
        :duration (s9x4 / 小时
            :quant 12)
        :ARG1-of (s9h / have-degree-91
            :ARG2 (s9x5 / 高)
            :ARG3 (s9x6 / 新)
            :range (s9x7 / 以来
                :op1 (s9x8 / 纪录
                    :ARG2-of (s9e / exist-91
                        :ARG1 (s9x9 / 当地))))))
    :temporal (s9d / date-entity
        :day 8)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 表示-01
    :ARG0 (s10c2 / city
        :name (s10n / name
            :op1 "深圳"))
    :ARG1 (s10a / and
        :op1 (s10x2 / 排洪-01
            :aspect activity
            :temporal (s10d2 / date-entity
                :time (s10x8 / 00h15m)))
        :op2 (s10x3 / 加大-01
            :ARG1 (s10x4 / 流量
                :mod (s10x5 / 排洪-01)
                :aspect performance)
            :aspect performance
            :temporal (s10x7 / 后
                :op1 (s10t / temporal-quantity
                    :unit (s10x9 / 小时)
                    :quant 3))))
    :temporal (s10d3 / date-entity
        :weekday (s10w / 星期五)
        :dayperiod (s10x6 / 午夜))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 预告-01
        :ARG0 (s11g / government-organization
            :name (s11n / name
                :op1 "港府"))
        :ARG1 (s11x2 / 排洪-01
            :temporal (s11d / date-entity
                :time (s11x19 / 00h00m))
            :aspect activity)
        :aspect performance
        :temporal (s11d3 / date-entity
            :day 7
            :time (s11x21 / 23h44m)))
    :op2 (s11x3 / 指-02
        :ARG0 (s11x12 / 官员)
        :ARG1 (s11a3 / and
            :op1 (s11x4 / 接获-01
                :ARG0 s11g
                :ARG1 (s11x13 / 通知
                    :source (s11c / city
                        :name (s11n2 / name
                            :op1 "深圳")))
                :temporal (s11x5 / 提早-01
                    :ARG2 (s11t / temporal-quantity
                        :unit (s11x9 / 分钟)
                        :quant 45))
                :aspect performance)
            :op2 (s11x6 / 联络-01
                :ARG0 s11g
                :ARG1 (s11x14 / 部门
                    :mod (s11x15 / 各))
                :ARG2 (s11x7 / 准备-02
                    :ARG0 (s11s / s11x15)
                    :aspect process)
                :aspect performance))
        :aspect state)
    :op3 (s11x8 / 表示-01
        :ARG0 s11g
        :ARG1 (s11e / exist-91
            :ARG1 (s11a2 / and
                :op1 (s11x10 / 浸-01
                    :ARG2 (s11x16 / 水)
                    :aspect process
                    :place (s11x17 / 区
                        :mod (s11x18 / 多)))
                :op2 s11x2)
            :ARG2 (s11x20 / 关系
                :mod (s11x11 / 直接))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12x / 形容-01
    :ARG0 (s12g / government-organization
        :name (s12n / name
            :op1 "港府"))
    :ARG1 (s12r / 雨势
        :possessor-of (s12l2 / city
            :name (s12n2 / name
                :op1 "香港")))
    :ARG2 (s12e / 遇-01
        :frequency (s12r3 / rate-entity-91
            :ARG1 1
            :ARG3 (s12t / temporal-quantity
                :quant 500
                :unit (s12x3 / 年)))
        :aspect habitual)
    :aspect state
    :ARG1-of (s12h2 / have-reason-91
        :ARG2 (s12h3 / have-value-91
            :ARG1 (s12x4 / 概率
                :mod (s12x6 / 达到-01
                    :ARG1 (s12x8 / 雨势
                        :mod (s12x9 / 如此))
                    :frequency (s12r5 / rate-entity-91
                        :ARG3 (s12t2 / temporal-quantity
                            :quant 1
                            :unit (s12x7 / 年)))))
            :ARG2 (s12r2 / rate-entity-91
                :ARG1 (s12x5 / 千分之二))
            :source (s12x10 / 雨量
                :ARG1-of (s12x11 / 记载-01
                    :aspect performance
                    :temporal (s12x12 / 过往)))
            :ARG2-of (s12h4 / have-reason-91
                :ARG1 (s12x2 / 应对-01
                    :aspect state
                    :ARG1-of (s12x13 / 提早-01
                        :ARG2 (s12x14 / 大幅))
                    :polarity -)))))

# ::snt 13
# sentence level graph:
(s13x / 说-01
    :ARG0 (s13i2 / individual-person
        :name (s13n / name
            :op1 "陈国基")
        :ARG1-of (s13h / have-org-role-91
            :ARG2 (s13g / government-organization
                :name (s13n2 / name
                    :op1 "政务司"))
            :ARG3 (s13r / 司长)))
    :ARG1 (s13a2 / and
        :op1 (s13x2 / 大-01
            :ARG0 (s13x17 / 雨势
                :possessor-of (s13x20 / 大雨
                    :mod (s13x15 / 这场))
                :ARG1-of (s13h3 / have-degree-92
                    :ARG2 (s13x14 / 非常)))
            :aspect state)
        :op2 (s13x13 / 提及-01
            :ARG0 (s13x22 / 同事
                :ARG2-of (s13h2 / have-rel-role-91
                    :ARG1 s13i2))
            :ARG1 (s13x23 / 遇-01
                :ARG1 s13x20
                :aspect habitual
                :frequency (s13r2 / rate-entity
                    :ARG1 1
                    :ARG3 (s13t / temporal-quantity
                        :quant 500
                        :unit (s13x12 / 年))))
            :aspect performance
            :mod (s13x5 / 正如))
        :op3 (s13a3 / and
            :op1 (s13x26 / 大-01
                :ARG0 s13x20
                :aspect state)
            :op2 (s13x28 / 突然-01
                :ARG0 s13x20
                :aspect state)
            :ARG2-of (s13h4 / have-reason-91
                :ARG1 (s13x3 / 低-01
                    :ARG0 (s13x16 / 程度
                        :possessor s13x20
                        :mod (s13x18 / 可预测))
                    :aspect state
                    :mod (s13x4 / 很)
                    :ARG2-of (s13h5 / have-reason-91
                        :ARG1 (s13x6 / 预告-01
                            :ARG0 (s13p / person
                                :refer-person 2nd
                                :refer-number plural)
                            :ARG1 s13x20
                            :ARG1-of (s13x7 / 提早-01
                                :ARG2 (s13x8 / 大幅))
                            :example (s13x9 / 应对-01
                                :ARG0 (s13s / s13p)
                                :ARG1 (s13n3 / natural-disaster
                                    :name (s13n4 / name
                                        :op1 "台风"
                                        :op2 "苏拉"))
                                :aspect performance)
                            :polarity -
                            :aspect performance)))))
        :quote s13x)
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14m / and
    :snt1 (s14a3 / and
        :op1 (s14x / 宣布-01
            :ARG0 (s14x9 / 政府)
            :ARG1 (s14x4 / 启动-01
                :ARG1 (s14x7 / 状况
                    :mod (s14x8 / 极端))
                :aspect performance)
            :temporal (s14d / date-entity
                :dayperiod (s14x2 / 清晨)
                :time (s14x3 / 05h30m))
            :aspect performance)
        :op2 (s14b / but-91
            :ARG1 (s14x5 / 要求-01
                :ARG0 s14x9
                :ARG1 (s14x6 / 停课-01
                    :ARG0 (s14x10 / 学校
                        :mod (s14x11 / 所有))
                    :aspect performance)
                :aspect performance)
            :ARG2 (s14x12 / 呼吁-01
                :ARG0 s14x9
                :ARG1 (s14x47 / 雇主)
                :ARG2 (s14x17 / 参考-01
                    :ARG0 (s14x16 / 雇主)
                    :ARG1 (s14x22 / 情况
                        :possessor-of (s14x23 / 台风))
                    :ARG2 (s14x18 / 作-01
                        :ARG0 s14x16
                        :ARG1 (s14x19 / 安排-01
                            :ARG1 (s14x20 / 工作-01
                                :aspect process)
                            :mod (s14x21 / 弹性)
                            :aspect process)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :op3 (s14x24 / 发-01
            :ARG0 s14x9
            :ARG1 (s14x25 / 指引
                :ARG1-of (s14i3 / identity-91
                    :ARG1 (s14x27 / 要求-02
                        :ARG1 (s14x31 / 雇员
                            :subtraction (s14x32 / 人员
                                :mod (s14x33 / 必要)))
                        :ARG2 (s14x28 / 返回-01
                            :ARG1 (s14x29 / 地点
                                :place-of (s14x26 / 工作-01
                                    :aspect habitual))
                            :aspect performance)
                        :polarity -
                        :aspect state)))
            :aspect performance
            :mod (s14x30 / 另)
            :temporal (s14x48 / 直至
                :op1 (s14d2 / date-entity
                    :time (s14x49 / 许
                        :op1 (s14x50 / 07h00m))
                    :dayperiod (s14x51 / 早上)))))
    :snt2 (s14a4 / and
        :op1 (s14x13 / 解释-01
            :ARG0 (s14x34 / 当局)
            :ARG3 (s14i2 / identity-91
                :ARG1 s14x25
                :ARG2 (s14x36 / 资料
                    :mod (s14x37 / 补充))
                :aspect state)
            :aspect state)
        :op2 (s14x14 / 指-02
            :ARG0 s14x34
            :ARG1 (s14x38 / 行之有效-01
                :ARG0 (s14x39 / 机制)
                :aspect state)
            :aspect state)
        :op3 (s14x15 / 回应-01
            :ARG0 s14x34
            :ARG2 (s14u / umr-unknown
                :ARG2-of (s14h / have-reason-91
                    :ARG1 (s14x35 / 作出-01
                        :ARG1 (s14x45 / 要求-02)
                        :aspect performance
                        :polarity -
                        :temporal (s14x41 / 启动-01
                            :ARG0 s14x34
                            :ARG1 (s14x42 / 情况
                                :mod (s14x43 / 极端))
                            :aspect performance)
                        :manner (s14x44 / 一并))))
            :manner (s14x40 / 正面)
            :polarity -
            :aspect performance)))

# ::snt 15
# sentence level graph:
(s15a2 / and
    :op1 (s15x / 使用-01
        :ARG1 (s15x6 / 系统
            :mod (s15x8 / 短讯
                :mod (s15x7 / 紧急))
            :ARG1-of (s15x2 / 搭建-01
                :aspect performance
                :manner (s15x12 / 使用-01
                    :ARG1 (s15m / monetary-quantity
                        :unit (s15x3 / 港元)
                        :quant "一亿五千万"))))
        :temporal (s15x4 / 暴雨)
        :polarity -
        :aspect performance)
    :op2 (s15x5 / 说-01
        :ARG0 (s15i3 / individual-person
            :name (s15n2 / name
                :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15g / government-organization
                    :name (s15n / name
                        :op1 "政务司"))
                :ARG3 (s15x9 / 副司长)))
        :ARG1 (s15x10 / 认为-01
            :ARG0 (s15p / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15x28 / 必要-01
                :ARG0 (s15x29 / 告知-01
                    :ARG1 (s15x18 / 情况
                        :mod (s15x19 / 明显
                            :mod (s15x20 / 如此)))
                    :ARG2 (s15x21 / 市民)
                    :instrument s15x6
                    :aspect performance)
                :polarity -
                :aspect state
                :ARG1-of (s15h2 / have-reason-91
                    :ARG2 (s15x11 / 知道-01
                        :ARG0 (s15x25 / 公众
                            :mod (s15x26 / 所有)
                            :mod (s15x27 / 清醒))
                        :ARG1 (s15x23 / 下-05
                            :ARG0 (s15x24 / 暴雨)
                            :aspect performance)
                        :aspect state))))))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x15)
        (s1x15 :overlap s1x10)
        (s1x15 :after s1x6)
        (s1x15 :after s1x)
        (s1x10 :overlap s1x12)
        (s1x10 :overlap s1x11)
        (present-reference :overlap s1x2)
        (document-creation-time :before s2x4)
        (s2x4 :overlap s2x)
        (s2x :overlap s2x11)
        (s2x :overlap s2x10)
        (s2x4 :overlap s2x6)
        (s3d :contained s3x9)
        (s3x9 :overlap s3x13)
        (s3x13 :overlap s3x17)
        (s2x11 :after s3d)
        (s4x :after s4x5)
        (document-creation-time :overlap s4x2)
        (s4x2 :overlap s4x)
        (s4x :overlap s4x7)
        (s4x7 :overlap s4x8)
        (document-creation-time :before s5x12)
        (s5x12 :contained s5x)
        (s5x12 :overlap s5x14)
        (s5x14 :overlap s5x2)
        (document-creation-time :before s6x)
        (s6x :after s6x2)
        (s6x :after s6x3)
        (document-creation-time :before s6x4)
        (s6x4 :before s6d)
        (s6d :contained s6x5)
        (s6x5 :after s6x6)
        (s6d :contained s6x6)
        (s6d :overlap s6x15)
        (document-creation-time :before s7r)
        (s7r :contained s7x)
        (s7x :before s7h2)
        (document-creation-time :before s8x)
        (s8x :overlap s8x7)
        (s8x7 :overlap s8x17)
        (s8x7 :overlap s8x10)
        (s8x7 :overlap s8x11)
        (s8x10 :overlap s8x4)
        (present-reference :overlap s8x3)
        (present-reference :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :contained s9x)
        (s9x :before s9e)
        (document-creation-time :before s10d3)
        (s10d3 :contained s10x)
        (s10d3 :after s10d2)
        (s10d2 :overlap s10x2)
        (s10d2 :after s10x7)
        (s10x7 :contained s10x3)
        (s10x2 :overlap s10x7)
        (document-creation-time :before s11d3)
        (s11d3 :after s11d)
        (s11d :overlap s11x2)
        (s11d3 :contained s11x)
        (s11x :overlap s11x3)
        (s11d3 :before s11x5)
        (s11x5 :contained s11x4)
        (s11x4 :after s11x6)
        (s11x6 :after s11x7)
        (s11x3 :after s11x8)
        (s11x8 :after s11x10)
        (s11x8 :after s11e)
        (document-creation-time :before s12x)
        (present-reference :overlap s12e)
        (present-reference :overlap s12x6)
        (s12x :overlap s12x11)
        (s12x :before s12x13)
        (s12x13 :before s12x2)
        (document-creation-time :before s13x)
        (s13x :overlap s13x2)
        (s13x :before s13x13)
        (present-reference :overlap s13x23)
        (s13x :overlap s13x26)
        (s13x :overlap s13x28)
        (s13x :overlap s13x3)
        (s13x13 :before s13x9)
        (s13x13 :before s13x7)
        (s13x7 :overlap s13x6)
        (document-creation-time :before s14d)
        (s14d :contained s14x)
        (s14x :after s14x4)
        (s14x :overlap s14x5)
        (s14x5 :after s14x6)
        (s14x5 :overlap s14x12)
        (s14x12 :after s14x17)
        (s14x17 :after s14x18)
        (s14x18 :after s14x20)
        (s14x18 :overlap s14x19)
        (s14d :after s14d2)
        (s14d2 :contained s14x24)
        (s14x24 :overlap s14x27)
        (s14x27 :overlap s14x26)
        (s14x24 :after s14x28)
        (s14x24 :after s14x13)
        (s14x13 :overlap s14x14)
        (s14x14 :overlap s14x38)
        (s14x14 :overlap s14x15)
        (s14x15 :before s14x41)
        (s14x41 :overlap s14x35)
        (s14x35 :overlap s14x45)
        (document-creation-time :before s15x12)
        (s15x12 :overlap s15x2)
        (s15x2 :after s15x4)
        (s15x4 :contained s15x)
        (s15x :after s15x5)
        (s15x5 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (s15x10 :overlap s15x28)
        (s15x28 :overlap s15x29))
    :modal ((root :modal author)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x12)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s2x6)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x11)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x9)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x17)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x8)
        (author :full-affirmative s4x7)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x14)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-negative s6x3)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x15)
        (author :full-affirmative s6x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s8x3)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x11)
        (author :full-affirmative s8x7)
        (author :full-affirmative s8x17)
        (author :full-affirmative s8x4)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s10x2)
        (author :full-affirmative s10x4)
        (author :full-affirmative s10x3)
        (author :full-affirmative s10x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x6)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x10)
        (author :neutral-affirmative s11e)
        (author :full-affirmative s11x8)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s12e)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x11)
        (author :full-negative s12x2)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x23)
        (author :full-affirmative s13x13)
        (author :full-affirmative s13x26)
        (author :full-affirmative s13x28)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x9)
        (author :full-negative s13x6)
        (author :full-affirmative s13x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s14x4)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x6)
        (author :full-affirmative s14x5)
        (author :full-affirmative s14x20)
        (author :full-affirmative s14x19)
        (author :full-affirmative s14x18)
        (author :full-affirmative s14x17)
        (author :full-affirmative s14x12)
        (author :full-affirmative s14x26)
        (author :full-affirmative s14x28)
        (author :full-negative s14x27)
        (author :full-affirmative s14x24)
        (author :full-affirmative s14i2)
        (author :full-affirmative s14x13)
        (author :full-affirmative s14x38)
        (author :full-affirmative s14x14)
        (author :full-affirmative s14x35)
        (author :full-negative s14x35)
        (author :full-affirmative s14x41)
        (author :full-negative s14x15)
        (root :modal author)
        (s15i3 :full-affirmative s15x11)
        (root :modal author)
        (author :full-affirmative s15x2)
        (author :full-negative s15x)
        (author :full-affirmative s15x29)
        (author :full-negative s15x28)
        (author :full-affirmative s15x23)
        (author :full-affirmative s15x11)
        (s15i3 :full-negative s15x28))
    :coref ((s8c :same-entity s9x9)
        (s8x5 :same-event s13x20)))

### Differences between run 1 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 地 :part and; 地 :mod 多; and; and :snt2 and; and; and :op1 启动-01; 启动-01 :ARG0 s1c; s1c; and :op2 形容-03; 形容-03; 形容-03 :ARG0 当局; 形容-03 :ARG1 雨势; 形容-03 :ARG2 遇-01 ... (2 more)
  you have, the gold does not: 地 :quant 多; and :op3 启动-01; 启动-01 :ARG0 city; and :op4 形容-01; 形容-01; 形容-01 :ARG0 当局; 形容-01 :ARG1 雨势; 遇-01 :ARG1 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; 形容-01 :aspect performance
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01 :place 各区; 各区; 各区 :part city; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; 影响-01 :aspect performance; 降-01 :aspect state; 降-01 :temporal 起; and-91 :op2 涌入-01; and :part station ... (4 more)
  you have, the gold does not: and :op1 降-01; 降-01 :place 区; 区; 区 :mod 各; 各; city :part 区; 降-01 :range 起; date-entity :year 2023; date-entity :month 9; 残留-01 :ARG1 云带; 残留-01 :ARG0 natural-disaster; name :op1 "海葵"; identity-91 :aspect state; 残留-01 :aspect state ... (10 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91; include-91 :ARG1 and; 漂浮-01 :aspect state
  you have, the gold does not: and :op1 identity-91; and :op2 淹没-01; date-entity :year 2023; date-entity :month 9; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example and; and; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; 暂停-01 :mod 都; 都; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; and-91 :op3 需要-01 ... (6 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :mod 几乎; 服务 :place city; temporal-quantity :quant 数; 数; and :op2 恢复-01; 恢复-01 :ARG0 服务; and :op3 需要-01; 站点 :quant 多个 ... (7 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: 发出-01 :ARG0 organization; organization; organization :name name; name; name :op1 "天文台"; organization :mod 气象; identity-91 :ARG1 黑色; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name; name ... (6 more)
  you have, the gold does not: 发出-01 :ARG0 天文台; 天文台; identity-91 :ARG1 天文台; identity-91 :ARG2 机构; 机构; 机构 :mod 气象; identity-91 :aspect state; 黑色 :mod 级别; have-degree-91 :aspect state; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG1 黑雨; 黑雨; 维持-01 :duration temporal-quantity ... (5 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 启动-01 :mod 又; 又; and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港; 港 :mod 全; 全; and :op2 上班-01; 上班族 :mod 大部分; and :op2 指-02; and; and :op1 consecutive; consecutive ... (7 more)
  you have, the gold does not: and :op2 停课-01; 学校 :place region; region; region :name name; name :op1 "全"; name :op2 "港"; and :op3 上班-01; 上班族 :quant 大部分; and :op4 指-02; name; identity-91 :aspect state; and :op1 受伤-01; 受伤-01 :temporal date-entity; and :op2 送院-00 ... (3 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 录得-01 :ARG0 organization; organization; organization :name name; name; name :op1 "天文台"; 雨量 :quant 158.1; 雨量 :unit 毫米; 雨量 :frequency 每小时; 每小时; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity ... (10 more)
  you have, the gold does not: 录得-01 :ARG0 天文台; 天文台; 雨量 :quant distance-quantity; distance-quantity; distance-quantity :quant 158.1; distance-quantity :unit 毫米; 雨量 :frequency 小时; 小时; 小时 :mod 每; 每; 以来 :op1 date-entity; have-degree-91 :aspect state; 录得-01 :temporal between; between ... (4 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 隔-01 :aspect state; and :cause 遭遇-01; and; and :op1 困-01; 约 :quant 100; 困-01 :ARG2 站内; 站内 :part station; and :op2 停驶-00; 停驶-00 :ARG1 列车; 开往-01 :ARG1 深圳; 深圳 ... (3 more)
  you have, the gold does not: 隔-00 :ARG1 city; 隔-00; 隔-00 :ARG2 河; 隔-00 :aspect state; 位于-01 :aspect state; and :op3 困-01; 约 :op1 100; 困-01 :place 站内; and :op4 停驶-00; 停驶-00 :ARG0 列车; 开往-01 :ARG1 地; 地 :quant 多; 开往-01 :source city; 开往-01 :aspect habitual ... (1 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :quant 465.5; 降雨量 :unit 毫米; 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG3 新; 新; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: 降雨量 :quant distance-quantity; distance-quantity; distance-quantity :quant 465.5; distance-quantity :unit 毫米; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; have-degree-91 :ARG3 最; 最; have-degree-91 :mod 同样; 同样; have-degree-91 :aspect state; date-entity :year 2023 ... (2 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 city; 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 加大-01 :aspect performance; 加大-01 :temporal 后; 后 :op1 temporal-quantity ... (2 more)
  you have, the gold does not: 表示-02; 表示-02 :ARG0 city; 表示-02 :ARG1 and; and :op1 开始-01; 开始-01; 开始-01 :ARG1 排洪-01; 排洪-01 :ARG0 city; 排洪-01 :aspect process; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :aspect performance; 加大-01 :ARG0 city; 流量 :mod 排洪 ... (7 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 提早-01; 提早-01 :ARG2 temporal-quantity; 联络-01 :ARG0 government-organization; 联络-01 :ARG2 准备-02 ... (16 more)
  you have, the gold does not: date-entity :time h00m00; h00m00; 排洪-01 :aspect process; date-entity :year 2023; date-entity :month 9; date-entity :time h23m44; h23m44; 接获-01 :ARG0 官员; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 接获-01 :manner 提早; 提早; 提早 :quant temporal-quantity ... (19 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: city :possessor 雨势; 形容-01 :ARG2 遇-01; rate-entity-91 :ARG3 temporal-quantity; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91; have-value-91 :ARG1 概率; 概率 :mod 达到-01; 达到-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG3 temporal-quantity; temporal-quantity ... (19 more)
  you have, the gold does not: and; and :op1 形容-01; 雨势 :possessor city; 遇-01 :ARG1 雨势; rate-entity-91 :ARG2 temporal-quantity; 形容-01 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 概率; 概率 :topic 达到-01; 达到-01 :ARG0 雨量; 雨量 :mod 记载; 记载; 记载 :mod 过往 ... (13 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: 大雨 :possessor 雨势; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; and :op2 提及-01; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; 遇-01 :ARG1 大雨; 遇-01 :frequency rate-entity; rate-entity; rate-entity :ARG1 1; rate-entity :ARG3 temporal-quantity ... (28 more)
  you have, the gold does not: 大-01 :degree intensifier; 大-01 :topic 大雨; and :op2 遇-01; 遇-01 :ARG1 雨势; 遇-01 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG1 1; rate-entity-91 :ARG2 temporal-quantity; and :op3 大-01; 大-01 :ARG0 雨; 雨; and :op4 突然-01; 突然-01 :ARG0 雨; and :op5 have-reason-91 ... (20 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; and; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 停课-01 :aspect performance; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01; 作-01 :ARG0 雇主 ... (60 more)
  you have, the gold does not: 启动-01 :ARG0 政府; date-entity :time h05m30; h05m30; and :op2 要求-01; 要求-01 :ARG1 学校; 学校 :quant 所有; 要求-01 :ARG2 停课-01; 停课-01 :aspect process; and :op3 but-91; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :ARG0 雇主; 安排-01 :ARG1 工作; 工作 ... (43 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01; 认为-01 :ARG0 person; 认为-01 :ARG1 必要-01; 明显 :mod 如此; 告知-01 :aspect performance; 公众 :mod 所有 ... (6 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument monetary-quantity; monetary-quantity :quant 150000000; have-org-role-91 :ARG3 司长; 司长; 司长 :mod 副; 副; 说-01 :ARG1 认为-02; 认为-02; 认为-02 :ARG0 person; 认为-02 :ARG1 have-reason-91; 情况 :mod 如此; 告知-01 :manner 发信-01; 发信-01 ... (13 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :overlap 出现-01(s1)); (重创-01(s1) :after 启动-01(s1)); (重创-01(s1) :after 形容-03(s1)); (出现-01(s1) :overlap 浸-01(s1)); (出现-01(s1) :overlap 倾泻-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 形容-03(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (淹没-01(s3) :overlap 浸泡-01(s3)); (浸泡-01(s3) :overlap 漂浮-01(s3)); (涌入-01(s2) :after date-entity(s3)); (暂停-01(s4) :after 恢复-01(s4)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (暂停-01(s4) :overlap 需要-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)) ... (107 more)
  you have, the gold does not: (document-creation-time :before 出现-01(s1)); (document-creation-time :before 浸-01(s1)); (document-creation-time :before 倾泻-01(s1)); (document-creation-time :before 启动-01(s1)); (document-creation-time :before 形容-01(s1)); (形容-01(s1) :overlap 遇-01(s1)); (author :full-affirmative 形容-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 影响-01(s2)); (影响-01(s2) :overlap 残留-01(s2)); (document-creation-time :before 涌入-01(s2)); (author :full-affirmative 残留-01(s2)); (author :full-affirmative identity-91(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 邻近-01(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (document-creation-time :before 浸泡-01(s3)); (document-creation-time :before 漂浮-01(s3)); (洪水(s2) :same-entity 洪水(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 恢复-01(s4)); (恢复-01(s4) :overlap 下午(s4)); (document-creation-time :before 需要-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)) ... (136 more)

### Differences between run 2 and the gold

Sentence 1 (香港 及 深圳 受 暴雨 重创 ， 多地 出现 水浸 和 山泥 倾泻 。 香港 启动 为期 16 小时 的 “ 极端 情况 ” ， 当局 形容 雨势 “ 五百年)
  the gold has, you do not: and :snt1 and; 地 :part and; 地 :mod 多; and; 浸-01 :aspect process; 倾泻-01 :aspect process; and :snt2 and; and; and :op1 启动-01; 启动-01 :ARG0 s1c; s1c; and :op2 形容-03; 形容-03 :ARG2 遇-01; 遇-01 ... (2 more)
  you have, the gold does not: 地 :quant 多; 浸-01 :aspect performance; 倾泻-01 :aspect performance; and :op3 启动-01; 启动-01 :ARG0 city; and :op4 形容-03; 形容-03 :ARG2 rate-entity-91; rate-entity-91; rate-entity-91 :ARG3 temporal-quantity; rate-entity-91 :aspect habitual
Sentence 2 (受 风暴 海葵 残留 云带 影响 ， 香港 各区 7 日 起 普遍 降 暴雨 ， 洪水 涌入 港铁 黄大仙 站 的 大堂 和 月台 。)
  the gold has, you do not: and-91; and-91 :op1 降-01; 降-01; 降-01 :ARG1 暴雨; 降-01 :place 各区; 各区; 各区 :part city; 降-01 :manner 普遍; 降-01 :cause 影响-01; 残留-01 :ARG0 云带; 残留-01 :cause natural-disaster; name :op1 海葵; 海葵; 降-01 :aspect state ... (7 more)
  you have, the gold does not: and :op1 降-03; 降-03; 降-03 :ARG0 区; 区; 区 :mod 各; 各; city :part 区; 降-03 :ARG1 暴雨; 降-03 :manner 普遍; 降-03 :temporal 起; 降-03 :cause 影响-01; 残留-01 :ARG1 云带; 残留-01 :ARG0 natural-disaster; name :op1 "海葵" ... (11 more)
Sentence 3 (邻近 地铁站 的 黄大仙 中心 是 另 一个 重灾区 ， 地下 底层 的 餐厅 8 日 被 淹没 ， 洪水 浸泡 著 扶手 电梯 ， 漂浮 着 桌椅 等 杂物 )
  the gold has, you do not: and-91; and-91 :op1 identity-91; and-91 :op2 淹没-01; and-91 :op3 浸泡-01; 浸泡-01 :ARG2 洪水; 浸泡-01 :aspect state; and-91 :op4 漂浮-01; include-91 :ARG2 杂物; include-91; include-91 :ARG1 and; 漂浮-01 :aspect state
  you have, the gold does not: and :op1 identity-91; and :op2 淹没-01; and :op3 浸泡-01; 浸泡-01 :ARG0 洪水; 浸泡-01 :aspect activity; and :op4 漂浮-01; 杂物 :example and; and; 漂浮-01 :aspect activity
Sentence 4 (香港 几乎 所有 巴士 和 电车 服务 都 暂停 数 小时 ， 直至 下午 恢复 ， 港铁 多个 站点 需要 关闭 。)
  the gold has, you do not: and-91; and-91 :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :mod and; and :quant 所有; 所有 :mod 几乎; and :place city; temporal-quantity :quant "数"; 暂停-01 :mod 都; 都; and-91 :op2 恢复-01; 恢复-01 :ARG1 服务-01; 恢复-01 :temporal 直至 ... (7 more)
  you have, the gold does not: and :op1 暂停-01; 暂停-01 :ARG1 服务; 服务; 服务 :mod and; and; 服务 :quant 所有; 服务 :place city; 暂停-01 :mod 几乎; temporal-quantity :quant 数; 数; 暂停-01 :temporal 直至; 直至 :op1 恢复-01; 恢复-01 :ARG1 服务; 恢复-01 :temporal 下午 ... (8 more)
Sentence 5 (气象 机构 天文台 两小时 内 相继 发出 黄色 、 红色 和 最 高 级别 的 黑色 暴雨 警告 信号 ， “ 黑雨 ” 一共 维持 超过 16 小时 。)
  the gold has, you do not: organization :mod 气象; 信号 :mod 暴雨; identity-91 :ARG1 黑色; identity-91 :ARG2 级别; 内 :quant 2; 内 :unit 小时; 维持-01 :ARG1 natural-disaster; natural-disaster; natural-disaster :name name; name; name :op1 "黑雨"; 维持-01 :duration 超过-01; 超过-01; 超过-01 :ARG1 temporal-quantity ... (2 more)
  you have, the gold does not: identity-91 :ARG1 organization; identity-91 :ARG2 机构; 机构; 机构 :mod 气象; identity-91 :aspect state; 信号 :topic 暴雨; 黑色 :mod 级别; have-degree-91 :aspect state; 内 :op1 temporal-quantity; temporal-quantity :quant 2; 维持-01 :ARG1 黑雨; 黑雨; 维持-01 :duration temporal-quantity; temporal-quantity ... (6 more)
Sentence 6 (政府 又 首次 启动 极端 情况 ， 全 港 学校 停课 ， 大部分 上班族 无需 上班 。 公立 医疗 机构 医管局 指 ， 星期五 下午 有 110 人 在)
  the gold has, you do not: 启动-01 :mod 又; 又; and :cause 启动-01; and :op1 停课-01; 港 :possessor 学校; 港; 港 :mod 全; 全; and :op2 上班-01; 上班族 :mod 大部分; and :op2 指-02; and; and :op1 consecutive; consecutive ... (8 more)
  you have, the gold does not: and :op2 停课-01; 学校 :place region; region; region :name name; name :op1 "全"; name :op2 "港"; and :op3 上班-01; 上班族 :quant 大部分; and :op4 指-02; name; identity-91 :aspect state; and :op1 受伤-01; 受伤-01 :temporal date-entity; 受伤-01 :place 暴雨 ... (4 more)
Sentence 7 (天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。)
  the gold has, you do not: 雨量 :quant 158.1; 雨量 :unit 毫米; 雨量 :frequency 每小时; 每小时; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 最; 最; 以来 :op1 纪录; 纪录; have-start-91 :ARG1 纪录; have-start-91; have-start-91 :ARG2 date-entity; 录得-01 :duration range-91 ... (11 more)
  you have, the gold does not: identity-91 :ARG1 雨量; identity-91; identity-91 :ARG2 distance-quantity; distance-quantity; distance-quantity :quant 158.1; distance-quantity :unit 毫米; identity-91 :aspect state; 雨量 :frequency rate-entity-91; rate-entity-91; rate-entity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 1; temporal-quantity :unit 小时; 小时 ... (11 more)
Sentence 8 (一 河 之 隔 的 深圳 同样 受到 暴雨 影响 ， 位于 罗湖 的 深圳 火车站 ， 出入口 同样 遭遇 水浸 ， 约 一百 人 被 困 于 站内 ， 由 深)
  the gold has, you do not: 隔-01 :ARG0 city; 隔-01; 隔-01 :ARG1 河; 隔-01 :aspect state; 出入口 :part station; 浸-01 :aspect process; and :cause 遭遇-01; and; and :op1 困-01; 约 :quant 100; 困-01 :ARG2 站内; 站内 :part station; 困-01 :aspect state; and :op2 停驶-00 ... (5 more)
  you have, the gold does not: 隔-00 :ARG1 city; 隔-00; 隔-00 :ARG0 河; 隔-00 :aspect state; station :part 出入口; 位于-01 :aspect state; 浸-01 :aspect performance; and :op3 困-01; 约 :op1 100; 困-01 :place 站内; 困-01 :aspect performance; and :op4 停驶-00; 开往-01 :ARG1 地; 地 :quant 多 ... (3 more)
Sentence 9 (8 日 录得 465.5 毫米 的 12 小时 降雨量 ， 在 是 当地 同样 创下 有 纪录 以来 的 新高 。)
  the gold has, you do not: 降雨量 :quant 465.5; 降雨量 :unit 毫米; 降雨量 :duration 小时; 小时 :quant 12; have-degree-91 :ARG2 高; 高; have-degree-91 :ARG3 新; 新; exist-91 :ARG2 纪录; exist-91; exist-91 :ARG1 当地
  you have, the gold does not: identity-91 :ARG1 降雨量; identity-91; identity-91 :ARG2 distance-quantity; distance-quantity; distance-quantity :quant 465.5; distance-quantity :unit 毫米; identity-91 :aspect state; 降雨量 :duration temporal-quantity; temporal-quantity; temporal-quantity :quant 12; temporal-quantity :unit 小时; have-degree-91 :ARG2 新高; 新高; have-degree-91 :aspect state ... (3 more)
Sentence 10 (深圳 在 星期五 午夜 表示 会 在 0 时 15 分 开始 排洪 ， 并 在 三 小时 后 加大 排洪 流量 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 city; 表示-01 :ARG1 and; and :op1 排洪-01; 排洪-01; 排洪-01 :aspect activity; 排洪-01 :temporal date-entity; date-entity :time 00h15m; 00h15m; 流量 :mod 排洪-01; 排洪-01; 流量 :aspect performance; 加大-01 :aspect performance; 表示-01 :temporal date-entity ... (1 more)
  you have, the gold does not: 表示-02; 表示-02 :ARG0 city; 表示-02 :ARG1 and; and :op1 开始-01; 开始-01; 开始-01 :ARG0 city; 开始-01 :ARG1 排洪-00; 排洪-00; 排洪-00 :ARG0 city; 排洪-00 :aspect process; 开始-01 :temporal date-entity; date-entity :time h00m15; h00m15; 开始-01 :aspect process ... (8 more)
Sentence 11 (港府 在 7 日 23 时 44 分 预告 零时 排洪 ， 官员 指 是 提早 45 分钟 接获 深圳 通知 ， 并 联络 各 部门 作 准备 ， 又 表示 多)
  the gold has, you do not: 预告-01 :ARG1 排洪-01; 排洪-01; 排洪-01 :temporal date-entity; date-entity :time 00h00m; 00h00m; 排洪-01 :aspect activity; date-entity :time 23h44m; 23h44m; 接获-01 :ARG0 government-organization; 接获-01 :ARG1 通知; 通知; 通知 :source city; 接获-01 :temporal 提早-01; 提早-01 ... (21 more)
  you have, the gold does not: 预告-01 :ARG1 排洪-00; 排洪-00; 排洪-00 :temporal date-entity; date-entity :time h00m00; h00m00; 排洪-00 :aspect process; date-entity :time h23m44; h23m44; 接获-01 :ARG0 官员; 接获-01 :ARG1 通知-01; 通知-01; 通知-01 :ARG0 city; 通知-01 :aspect performance; 接获-01 :manner 提早 ... (21 more)
Sentence 12 (港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大)
  the gold has, you do not: 形容-01; 形容-01 :ARG0 government-organization; 形容-01 :ARG1 雨势; city :possessor 雨势; 形容-01 :ARG2 遇-01; 遇-01; 遇-01 :frequency rate-entity-91; rate-entity-91 :ARG1 1; 遇-01 :aspect habitual; 形容-01 :aspect state; have-reason-91 :ARG1 形容-01; have-reason-91; have-reason-91 :ARG2 have-value-91; have-value-91 ... (20 more)
  you have, the gold does not: and; and :op1 形容-03; 形容-03; 形容-03 :ARG0 government-organization; 形容-03 :ARG1 雨势; 雨势 :possessor city; 形容-03 :ARG2 rate-entity-91; rate-entity-91 :aspect habitual; 形容-03 :aspect performance; and :op2 identity-91; identity-91; identity-91 :ARG1 概率; 达到-01 :frequency 每年; 每年 ... (11 more)
Sentence 13 (政务司 司长 陈国基 说 ， “ 对于 这场 大雨 ， 雨势 非常 非常 大 ， 正如 同事 提及 ， 它 是 五百 年 一 遇 ， 雨 又 大 又 突然 ， )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 司长; 大雨 :possessor 雨势; have-degree-92 :ARG1 雨势; have-degree-92; have-degree-92 :ARG2 非常; 非常; have-rel-role-91 :ARG2 同事; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; 提及-01 :ARG1 遇-01; 遇-01 ... (30 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; have-org-role-92 :aspect state; 大-01 :degree intensifier; 大-01 :place 大雨; 提及-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 雨势; identity-91 :ARG2 rate-entity-91; rate-entity-91; rate-entity-91 :ARG3 temporal-quantity; rate-entity-91 :aspect habitual ... (25 more)
Sentence 14 (政府 清晨 五时半 宣布 启动 “极端 状况 ” ， 要求 所有 学校 停课 ， 但 只 “ 呼吁 ” 雇主 要 “ 参考 ” 台风 情况 作 弹性 工作 安排)
  the gold has, you do not: and :snt1 and; date-entity :time 05h30m; 05h30m; and :op2 but-91; but-91 :ARG1 要求-01; 要求-01 :ARG1 停课-01; 学校 :mod 所有; 停课-01 :aspect performance; but-91 :ARG2 呼吁-01; 雇主; 台风 :possessor 情况; 参考-01 :ARG2 作-01; 作-01; 作-01 :ARG0 雇主 ... (40 more)
  you have, the gold does not: 启动-01 :ARG0 政府; date-entity :time h05m30; h05m30; and :op2 要求-01; 要求-01 :ARG1 学校; 学校 :quant 所有; 要求-01 :ARG2 停课-01; 停课-01 :aspect process; and :op3 but-91; but-91 :ARG2 and; and :op1 呼吁-01; 情况 :mod 台风; 参考-01 :purpose 安排-01; 安排-01 :ARG1 工作 ... (33 more)
Sentence 15 (使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 )
  the gold has, you do not: 短讯 :mod 紧急; 搭建-01 :manner 使用-01; 使用-01; 使用-01 :ARG1 monetary-quantity; monetary-quantity :quant "一亿五千万"; 使用-01 :temporal 暴雨; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 副司长; 副司长; 说-01 :ARG1 认为-01; 认为-01; 认为-01 :ARG0 person ... (14 more)
  you have, the gold does not: 系统 :mod 紧急; 搭建-01 :instrument monetary-quantity; monetary-quantity :quant 150000000; 使用-01 :place 暴雨; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 司长; 司长; 司长 :mod 副; 副; have-org-role-92 :aspect state; 说-01 :ARG1 认为-02; 认为-02 ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (重创-01(s1) :after 启动-01(s1)); (present-reference :overlap 遇-01(s1)); (author :full-affirmative 遇-01(s1)); (document-creation-time :before 残留-01(s2)); (残留-01(s2) :overlap 降-01(s2)); (降-01(s2) :overlap 涌入-01(s2)); (降-01(s2) :overlap 起(s2)); (残留-01(s2) :overlap 影响-01(s2)); (author :full-affirmative 降-01(s2)); (date-entity(s3) :contained 淹没-01(s3)); (涌入-01(s2) :after date-entity(s3)); (document-creation-time :overlap 服务-01(s4)); (服务-01(s4) :overlap 暂停-01(s4)); (document-creation-time :before 内(s5)); (内(s5) :contained 发出-01(s5)); (内(s5) :overlap 维持-01(s5)); (维持-01(s5) :overlap 超过-01(s5)); (author :full-affirmative 超过-01(s5)); (启动-01(s6) :after 停课-01(s6)); (启动-01(s6) :after 上班-01(s6)); (指-02(s6) :before date-entity(s6)); (date-entity(s6) :contained 受伤-01(s6)); (date-entity(s6) :contained 送院-00(s6)); (date-entity(s6) :overlap 严重-01(s6)); (document-creation-time :before range-91(s7)); (range-91(s7) :contained 录得-01(s7)); (录得-01(s7) :before have-start-91(s7)); (遭遇-01(s8) :overlap 开往-01(s8)) ... (97 more)
  you have, the gold does not: (重创-01(s1) :overlap 启动-01(s1)); (形容-03(s1) :overlap rate-entity-91(s1)); (author :full-affirmative rate-entity-91(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 降-03(s2)); (降-03(s2) :overlap 涌入-01(s2)); (降-03(s2) :overlap 影响-01(s2)); (影响-01(s2) :overlap 残留-01(s2)); (降-03(s2) :overlap identity-91(s2)); (author :full-affirmative 降-03(s2)); (author :full-affirmative 残留-01(s2)); (author :full-affirmative identity-91(s2)); (暴雨(s1) :same-event 暴雨(s2)); (city(s1) :same-entity city(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 淹没-01(s3)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 邻近-01(s3)); (document-creation-time :before 暂停-01(s4)); (document-creation-time :before 下午(s4)); (下午(s4) :overlap 恢复-01(s4)); (city(s2) :same-entity city(s4)); (document-creation-time :before 发出-01(s5)); (发出-01(s5) :overlap 维持-01(s5)); (发出-01(s5) :overlap have-degree-91(s5)); (author :full-affirmative have-degree-91(s5)); (暴雨(s2) :same-event 暴雨(s5)); (启动-01(s6) :overlap 停课-01(s6)) ... (145 more)

## Practice document 9 (zh-t0017)

The document, one sentence per line: the sentence number, a tab, its words.

1	2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 因 2021 年 军事 政变 和 随后 对 反 政变 抗议 活动 的 暴力 镇压 而 大幅 升级 。
2	截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。
3	一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。
4	截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 160 万 人 在 境内 流离失所 ， 超过 55,000 座 民用 建筑 被 摧毁 。
5	联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。
6	政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。
7	到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。
8	在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。
9	2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。
10	独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 主要 人口 中心 。
11	截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分之二 。
12	2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。
13	2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 联盟 在 该 国 西部 发动 大规模 叛军 攻势 ， 即 1027 行动 ； 在 2023 年 11 月 28 日 之前 ， 该 行动 成功 占领 了 80 个 基地 、 220 个 军政府 阵地 和 几个 城镇 。
14	2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 钦 邦 北部 重新 爆发 冲突 。
15	起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 收复 ）， 并 于 2024 年 1 月 上旬 占领 了 果敢 自治区 首府 老街 。
16	1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1w / 内战
            :mod (s1m / country
                :name (s1n / name :op1 "缅甸"))
            :temporal (s1j / 至今
                :op1 (s1d / date-entity :year 2021)))
        :ARG2 (s1v / 内战
            :quant 1
            :unit (s1u1 / 场)
            :mod (s1p / 持续)
            :ARG0-of (s1b / 伴随-01
                :ARG1 (s1l / 内乱
                    :mod (s1c1 / 长期)
                    :mod s1m)
                :aspect state))
        :aspect state)
    :op2 (s1c / 称为-01
        :ARG1 s1w
        :ARG2 (s1e / and
            :op1 (s1e1 / event
                :name (s1n1 / name :op1 "缅甸" :op2 "春季" :op3 "革命"))
            :op2 (s1e2 / event
                :name (s1n2 / name :op1 "人民" :op2 "保卫战")))
        :mod (s1x / 也)
        :aspect state)
    :op3 (s1g / 升级-01
        :ARG0 s1l
        :degree intensifier
        :reason (s1r / and
            :op1 (s1z / 政变
                :mod (s1y / 军事)
                :temporal (s1d2 / date-entity :year 2021))
            :op2 (s1k / 镇压-01
                :ARG1 (s1h / 活动
                    :mod (s1h1 / 抗议)
                    :mod (s1h2 / 反-01
                        :ARG1 (s1z2 / 政变)
                        :aspect state))
                :mod (s1o / 暴力)
                :temporal (s1sy / 随后)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 不战而降-01
    :ARG0 (s2s / 士兵
        :quant (s2q / 数千)
        :unit (s2u / 名)
        :ARG0-of (s2i / 包括-01
            :ARG1 (s2g / 将军
                :quant 6
                :unit (s2u2 / 名)
                :part (s2m / military
                    :name (s2n / name :op1 "缅甸" :op2 "国防军")
                    :ARG1-of (s2z / identity-91
                        :ARG2 (s2r / 政权
                            :mod (s2t / 该)))))
            :aspect state))
    :temporal (s2j / 截至
        :op1 (s2d / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3w / 写道-01
    :ARG0 (s3o / 观察家
        :quant 1
        :unit (s3u / 群))
    :ARG1 (s3a / and
        :op1 (s3s / 强大-01
            :ARG0 (s3j / 军队
                :possessor (s3m / military
                    :name (s3n / name :op1 "缅军")))
            :mod (s3r / 仍然)
            :aspect state)
        :op2 (s3q / 精良-01
            :ARG0 (s3e / 装备
                :possessor s3j)
            :aspect state)
        :op3 (s3h / 拥有-01
            :ARG0 s3j
            :ARG1 (s3x / and
                :op1 (s3l / 盟友
                    :mod (s3k / 外部))
                :op2 (s3z / 资源
                    :mod (s3y / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4g / 估计-01
    :ARG0 (s4u / international-organization
        :name (s4n / name :op1 "联合国")
        :ARG1-of (s4i / identity-91
            :ARG2 (s4k / international-organization
                :name (s4n2 / name :op1 "UN"))))
    :ARG1 (s4a / and
        :op1 (s4x / 需要-01
            :ARG0 (s4p / 人 :quant 17600000)
            :ARG1 (s4y / 援助-01
                :mod (s4h / 人道)
                :aspect state)
            :place (s4m / country
                :name (s4n3 / name :op1 "缅甸"))
            :temporal (s4s / 以来
                :op1 (s4c / 政变
                    :temporal (s4d2 / date-entity :year 2021 :month 2)))
            :aspect state)
        :op2 (s4l / 流离失所-01
            :ARG0 (s4p2 / 人 :quant 1600000)
            :place (s4j / 境内)
            :aspect state)
        :op3 (s4t / 摧毁-01
            :ARG1 (s4b / 建筑
                :mod (s4c2 / 民用)
                :quant 55000
                :unit (s4u2 / 座)
                :mod (s4o / 超过))
            :aspect performance))
    :temporal (s4j2 / 截至
        :op1 (s4d / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5b / 表示-01
    :ARG0 (s5u / international-organization
        :name (s5n / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
        :ARG1-of (s5i / identity-91
            :ARG2 (s5k / unocha)))
    :ARG1 (s5t / 逃往-01
        :ARG0 (s5p / 人
            :quant (s5m / 多 :op1 40000))
        :ARG1 (s5c / 邻国
            :ARG2-of (s5x / include-91
                :ARG1 (s5a / and
                    :op1 (s5c1 / country
                        :name (s5n1 / name :op1 "孟加拉"))
                    :op2 (s5c2 / country
                        :name (s5n3 / name :op1 "印度"))
                    :op3 (s5c3 / country
                        :name (s5n4 / name :op1 "泰国"))
                    :op4 (s5e / 等))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6k / 开始-01
    :ARG1 (s6a / and
        :op1 (s6l / 联合-03
            :ARG1 (s6f / 反对派)
            :place (s6z / 周围
                :op1 (s6g / government-organization
                    :name (s6n / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect process)
        :op2 (s6q / 发起-01
            :ARG0 s6f
            :ARG1 (s6j / 进攻-01
                :ARG1 (s6m / 军政府)
                :aspect performance)
            :aspect performance))
    :temporal (s6t / 几个月
        :temporal (s6h / 后
            :op1 (s6c / 政变)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7k / 控制-01
    :ARG0 (s7f / 反对派)
    :ARG1 (s7t / 领土
        :mod (s7d / 大片)
        :ARG0-of (s7x / 稀少-01
            :ARG0 (s7p / 人口)
            :aspect state))
    :temporal (s7y / date-entity :year 2022)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 袭击-01
    :ARG0 (s8j / 军政府)
    :place (s8p / and
        :op1 (s8c / 村庄
            :quant (s8q / 许多))
        :op2 (s8t / 城镇
            :quant (s8q2 / 许多)))
    :cause-of (s8d / 驱逐-01
        :ARG1 (s8r / 人
            :quant (s8s / 数万))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / 承认-01
    :ARG0 (s9p / individual-person
        :name (s9n / name :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-92
            :ARG2 (s9g / government-organization
                :name (s9n2 / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9z / 主席)
            :aspect state))
    :ARG1 (s9l / 失去-01
        :ARG0 s9p
        :ARG1 (s9k / 控制-01
            :ARG0 s9p
            :ARG1 (s9t / 镇区
                :quant (s9q / 三分之一
                    :mod (s9o / 超过)))
            :mod (s9w / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9d / date-entity :year 2023 :month 2)
    :temporal (s9y / 周年
        :quant 2
        :topic (s9c2 / 政变))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10i / 指出-01
    :ARG0 (s10o / 观察员
        :mod (s10d / 独立))
    :ARG1 (s10a / and
        :op1 (s10h / 高-01
            :ARG0 (s10s / 数字
                :mod (s10r / 实际))
            :degree intensifier
            :aspect state)
        :op2 (s10k / 控制-01
            :ARG0 (s10m / military
                :name (s10n / name :op1 "缅军"))
            :ARG1 (s10u / 镇区
                :quant 72
                :unit (s10g / 个)
                :ARG1-of (s10x / include-91
                    :ARG2 (s10w / 镇区
                        :quant 330
                        :unit (s10g2 / 个))))
            :mod (s10z / 仍)
            :concession (s10b / 包括-01
                :ARG0 s10w
                :ARG1 (s10c / 中心
                    :mod (s10p / 人口)
                    :mod (s10q / 主要)
                    :quant (s10t / 所有))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11k / 控制-01
    :ARG0 (s11m / military
        :name (s11n / name :op1 "缅军"))
    :ARG1 (s11t / 领土
        :possessor (s11g / 国
            :mod (s11z / 该))
        :quant (s11p / percentage-entity
            :value 40
            :mod (s11b / 不到)))
    :temporal (s11j / 截至
        :op1 (s11d / date-entity :year 2023 :month 10))
    :concession (s11c / 坚称-01
        :ARG0 s11m
        :ARG1 (s11l / 控制-01
            :ARG0 s11m
            :ARG1 (s11x / 乡镇
                :quant 330
                :unit (s11u / 个)
                :possessor s11g
                :ARG2-of (s11i / include-91
                    :ARG1 (s11s / 三分之二
                        :mod (s11y / 约))))
            :aspect state)
        :aspect performance)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12o / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name :op1 "钦兰" :op2 "国防军")
            :place (s12s / state
                :name (s12n2 / name :op1 "钦邦")))
        :ARG1 (s12d / 地区
            :quant (s12q / 大部分)
            :part-of s12s)
        :temporal (s12t / date-entity :year 2023 :dayperiod (s12h / 下半年))
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12p / and
            :op1 (s12c / 地区
                :mod (s12u / 城市))
            :op2 (s12l / 沿线
                :op1 (s12r / 边境
                    :mod (s12y / 印缅))))
        :ARG2 (s12f / 分子
            :mod (s12g / 顽固)
            :quant (s12j / 少数))
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 开始-01
        :ARG1 (s13f / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name :op1 "缅军"))
            :ARG1 (s13p / 问题
                :mod (s13r / 人力))
            :aspect state)
        :temporal (s13d / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13u / 普遍-01
        :ARG0 (s13q / 情况
            :topic (s13b / and
                :op1 (s13c / 开小差-00
                    :aspect habitual)
                :op2 (s13l / 低落-01
                    :ARG0 (s13s / 士气)
                    :aspect state)))
        :degree intensifier
        :temporal (s13e / 恰逢
            :op1 (s13g / 发动-01
                :ARG0 (s13h / and
                    :op1 (s13o / military
                        :name (s13n2 / name :op1 "人民" :op2 "防卫军")
                        :ARG1-of (s13i / identity-91
                            :ARG2 (s13x / organization
                                :name (s13n3 / name :op1 "PDF"))))
                    :op2 (s13y / organization
                        :name (s13n4 / name :op1 "三兄弟" :op2 "联盟")))
                :ARG1 (s13j / 攻势
                    :mod (s13z / 大规模)
                    :mod (s13v / 叛军)
                    :ARG1-of (s13w2 / identity-91
                        :ARG2 (s13w / war
                            :name (s13n5 / name :op1 "1027" :op2 "行动"))))
                :place (s13t / 西部
                    :part-of (s13c2 / 国
                        :mod (s13m2 / 该)))
                :aspect performance))
        :aspect state)
    :op3 (s13o3 / 占领-01
        :ARG0 s13w
        :ARG0-of (s13sc / 成功-01
            :aspect state)
        :ARG1 (s13b2 / and
            :op1 (s13j1 / 基地
                :quant 80
                :unit (s13u1 / 个))
            :op2 (s13j2 / 阵地
                :mod (s13m3 / 军政府)
                :quant 220
                :unit (s13u2 / 个))
            :op3 (s13j3 / 城镇
                :quant (s13q3 / 几个)))
        :temporal (s13e2 / 之前
            :op1 (s13dt / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14f / 发生-01
    :ARG1 (s14c / 反攻
        :quant (s14q / 一系列)
        :ARG0-of (s14i / 包括-01
            :ARG1 (s14a / and
                :op1 (s14w / war
                    :name (s14n / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14e / 围困-01
                        :ARG1 (s14k / city
                            :name (s14n2 / name :op1 "垒固")
                            :ARG1-of (s14y / identity-91
                                :ARG2 (s14h / 首府
                                    :mod (s14z / 州))))
                        :aspect activity))
                :op2 (s14b / 爆发-01
                    :ARG1 (s14j / 冲突-01
                        :ARG0 (s14u / 部队
                            :mod (s14x / 反-01
                                :ARG1 (s14m / 军政府)
                                :aspect state))
                        :aspect activity)
                    :mod (s14r / 重新)
                    :place (s14p / and
                        :op1 (s14s / state
                            :name (s14n3 / name :op1 "若开" :op2 "邦"))
                        :op2 (s14t / 北部
                            :part-of (s14v / state
                                :name (s14n4 / name :op1 "钦" :op2 "邦"))))
                    :aspect performance))
            :aspect state))
    :temporal (s14d / and
        :op1 (s14d1 / date-entity :year 2023 :month 10)
        :op2 (s14d2 / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15k / 夺取-01
        :ARG0 (s15u / 武装
            :mod (s15x / 反-01
                :ARG1 (s15m / 军政府)
                :aspect state))
        :ARG1 (s15g / city
            :name (s15n / name :op1 "高林")
            :ARG1-of (s15y / identity-91
                :ARG2 (s15c / 城镇
                    :mod (s15j / 县级)
                    :part-of (s15r / local-region
                        :name (s15n2 / name :op1 "实皆" :op2 "地区"))))
            :ARG1-of (s15s / 收复-01
                :ARG0 (s15b / 部队
                    :mod (s15m2 / 军政府))
                :temporal (s15h / 后)
                :aspect performance))
        :temporal (s15d / date-entity :year 2023 :month 11 :dayperiod (s15p / 上旬))
        :cause (s15o / 攻势
            :source (s15w / war
                :name (s15n3 / name :op1 "1027" :op2 "行动")))
        :aspect performance)
    :op2 (s15l / 占领-01
        :ARG0 s15u
        :ARG1 (s15q / city
            :name (s15n4 / name :op1 "老街")
            :ARG1-of (s15z / identity-91
                :ARG2 (s15t / 首府
                    :part-of (s15v / local-region
                        :name (s15n5 / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15e / date-entity :year 2024 :month 1 :dayperiod (s15f / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16k / 继续-01
        :ARG1 (s16w / war
            :name (s16n / name :op1 "1027" :op2 "行动"))
        :temporal (s16h / 后
            :op1 (s16t / 停火-01
                :ARG0 s16w
                :place (s16b / 北部
                    :part-of (s16s / state
                        :name (s16n2 / name :op1 "掸邦")))
                :aspect performance))
        :aspect activity)
    :op2 (s16l / 落入-01
        :ARG0 (s16d / 地区
            :ARG2-of (s16i / include-91
                :ARG1 (s16e / and
                    :op1 (s16c / city
                        :name (s16n3 / name :op1 "谬杭"))
                    :op2 (s16g / 等))))
        :ARG1 (s16o / 手
            :possessor (s16p / 部队
                :mod (s16m / armed-organization
                    :name (s16n4 / name :op1 "若开军"))))
        :temporal (s16y / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :overlap s1c)
               (document-creation-time :before s1g)
               (document-creation-time :before s1d2)
               (s1d2 :before s1g)
               (s1g :after s1k)
               (document-creation-time :before s2j)
               (s2j :contained s2d)
               (s2d :overlap s2b)
               (s2b :overlap s2i)
               (document-creation-time :before s3w)
               (s3w :before s3s)
               (s3s :overlap s3q)
               (s3q :overlap s3h)
               (document-creation-time :before s4j2)
               (s4j2 :contained s4d)
               (s4d :overlap s4g)
               (s4g :before s4x)
               (s4x :overlap s4l)
               (s4l :overlap s4t)
               (s4x :overlap s4y)
               (document-creation-time :before s4d2)
               (document-creation-time :before s5b)
               (s5b :before s5t)
               (document-creation-time :before s6t)
               (s6t :overlap s6k)
               (s6k :overlap s6l)
               (s6k :overlap s6q)
               (s6q :overlap s6j)
               (document-creation-time :before s7y)
               (s7y :overlap s7k)
               (s7k :overlap s7x)
               (document-creation-time :before s8a)
               (s8a :after s8d)
               (document-creation-time :before s9d)
               (document-creation-time :before s9y)
               (s9d :overlap s9c)
               (s9c :overlap s9l)
               (s9l :overlap s9k)
               (document-creation-time :before s10i)
               (s10i :before s10h)
               (s10i :overlap s10k)
               (s10k :overlap s10b)
               (document-creation-time :before s11j)
               (s11j :contained s11d)
               (s11d :overlap s11k)
               (s11k :overlap s11c)
               (s11c :overlap s11l)
               (document-creation-time :before s12t)
               (s12t :overlap s12o)
               (s12o :overlap s12e)
               (document-creation-time :before s13d)
               (s13d :overlap s13k)
               (s13k :overlap s13f)
               (s13k :overlap s13u)
               (s13u :overlap s13c)
               (s13c :overlap s13l)
               (s13u :overlap s13g)
               (document-creation-time :before s13e2)
               (s13dt :before s13o3)
               (s13e2 :contained s13dt)
               (document-creation-time :before s14d1)
               (document-creation-time :before s14d2)
               (s14d1 :overlap s14f)
               (s14d2 :overlap s14f)
               (s14f :overlap s14i)
               (s14f :overlap s14e)
               (s14f :overlap s14b)
               (s14b :overlap s14j)
               (document-creation-time :before s15d)
               (s15d :overlap s15k)
               (s15k :after s15s)
               (document-creation-time :before s15e)
               (s15e :overlap s15l)
               (document-creation-time :before s16k)
               (s16k :before s16t)
               (document-creation-time :before s16y)
               (s16y :overlap s16l))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1c)
            (author :full-affirmative s1g)
            (author :full-affirmative s1k)
            (author :full-affirmative s1h2)
            (author :full-affirmative s2b)
            (author :full-affirmative s2i)
            (author :full-affirmative s3w)
            (author :full-affirmative s3s)
            (author :full-affirmative s3q)
            (author :full-affirmative s3h)
            (author :full-affirmative s4g)
            (author :full-affirmative s4x)
            (author :full-affirmative s4y)
            (author :full-affirmative s4l)
            (author :full-affirmative s4t)
            (author :full-affirmative s5b)
            (author :full-affirmative s5t)
            (author :full-affirmative s6k)
            (author :full-affirmative s6l)
            (author :full-affirmative s6q)
            (author :full-affirmative s6j)
            (author :full-affirmative s7k)
            (author :full-affirmative s7x)
            (author :full-affirmative s8a)
            (author :full-affirmative s8d)
            (author :full-affirmative s9c)
            (author :full-affirmative s9l)
            (author :full-affirmative s9k)
            (author :full-affirmative s9h)
            (author :full-affirmative s10i)
            (author :neutral-affirmative s10h)
            (author :full-affirmative s10k)
            (author :full-affirmative s10b)
            (author :full-affirmative s11k)
            (author :full-affirmative s11c)
            (author :full-affirmative s11l)
            (author :full-affirmative s12o)
            (author :full-affirmative s12e)
            (author :full-affirmative s13k)
            (author :full-affirmative s13f)
            (author :full-affirmative s13u)
            (author :full-affirmative s13c)
            (author :full-affirmative s13l)
            (author :full-affirmative s13g)
            (author :full-affirmative s13o3)
            (author :full-affirmative s13sc)
            (author :full-affirmative s14f)
            (author :full-affirmative s14i)
            (author :full-affirmative s14e)
            (author :full-affirmative s14b)
            (author :full-affirmative s14j)
            (author :full-affirmative s14x)
            (author :full-affirmative s15k)
            (author :full-affirmative s15x)
            (author :full-affirmative s15s)
            (author :full-affirmative s15l)
            (author :full-affirmative s16k)
            (author :full-affirmative s16t)
            (author :full-affirmative s16l))
    :coref ((s1m :same-entity s4m)
            (s1z :same-event s4c)
            (s4c :same-event s6c)
            (s6c :same-event s9c2)
            (s2m :same-entity s3m)
            (s3m :same-entity s10m)
            (s10m :same-entity s11m)
            (s11m :same-entity s13m)
            (s6f :same-entity s7f)
            (s6m :same-entity s8j)
            (s8j :same-entity s15m)
            (s15m :same-entity s15m2)
            (s13w :same-event s15w)
            (s15w :same-event s16w)
            (s12s :same-entity s14v)
            (s14u :same-entity s15u)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1c / 称为-01
        :ARG1 (s1w / 内战
            :place (s1x / country
                :name (s1m / name :op1 "缅甸"))
            :temporal (s1d / date-entity :year 2021)
            :temporal (s1j / 至今))
        :ARG2 (s1b / and
            :op1 (s1e / 革命
                :mod (s1f / 春季)
                :place s1x)
            :op2 (s1g / 保卫战
                :mod (s1h / 人民)))
        :aspect performance)
    :op2 (s1k / identity-91
        :ARG1 s1w
        :ARG2 (s1l / 内战
            :mod (s1o / 持续)
            :quant 1
            :unit (s1p / 场)
            :ARG0-of (s1q / 伴随-01
                :ARG1 (s1r / 内乱
                    :mod (s1s / 长期)
                    :place s1x)
                :aspect state))
        :aspect state)
    :op3 (s1t / 升级-01
        :ARG0 s1r
        :degree intensifier
        :cause (s1y / and
            :op1 (s1z / 政变
                :mod (s1z1 / 军事)
                :temporal (s1z2 / date-entity :year 2021))
            :op2 (s1z3 / 镇压-01
                :ARG1 (s1z4 / 抗议-01
                    :ARG1 s1z
                    :aspect activity)
                :mod (s1z7 / 暴力)
                :temporal (s1z8 / 随后)
                :aspect performance))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / 不战而降-01
    :ARG0 (s2b / 士兵
        :quant (s2c / 数千)
        :unit (s2d / 名)
        :ARG0-of (s2e / 包括-01
            :ARG1 (s2f / 将军
                :quant 6
                :unit (s2g / 名)
                :part (s2h / military
                    :name (s2hn / name :op1 "缅甸" :op2 "国防军")
                    :ARG1-of (s2k / identity-91
                        :ARG2 (s2l / 政权
                            :mod (s2m / 该)))))
            :aspect state))
    :temporal (s2i / 截至
        :op1 (s2j / date-entity :year 2024 :month 2))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 写道-01
    :ARG0 (s3b / 观察家
        :quant 1
        :unit (s3c / 群))
    :ARG1 (s3d / and
        :op1 (s3e / 强大-01
            :ARG0 (s3f / 军队
                :possessor (s3g / military
                    :name (s3gn / name :op1 "缅军")))
            :aspect state)
        :op2 (s3h / 精良-01
            :ARG0 (s3i / 装备
                :part-of s3f)
            :aspect state)
        :op3 (s3j / 拥有-01
            :ARG0 s3f
            :ARG1 (s3k / and
                :op1 (s3l / 盟友
                    :mod (s3m / 外部))
                :op2 (s3n / 资源
                    :mod (s3o / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / 估计-01
    :ARG0 (s4b / international-organization
        :name (s4bn / name :op1 "联合国")
        :ARG1-of (s4c / identity-91
            :ARG2 (s4d1 / international-organization
                :name (s4cn / name :op1 "UN"))))
    :ARG1 (s4d / and
        :op1 (s4e / 需要-01
            :ARG0 (s4f / 人
                :quant 17600000)
            :ARG1 (s4g / 援助-01
                :mod (s4h / 人道)
                :aspect state)
            :place (s4i / country
                :name (s4in / name :op1 "缅甸"))
            :temporal (s4q / 以来
                :op1 (s4r / 政变
                    :temporal (s4s / date-entity :year 2021 :month 2)))
            :aspect state)
        :op2 (s4j / 流离失所-00
            :ARG0 (s4k / 人
                :quant 1600000)
            :place (s4l / 境内)
            :aspect state)
        :op3 (s4m / 摧毁-01
            :ARG1 (s4n / 建筑
                :quant 55000
                :unit (s4p / 座)
                :mod (s4t1 / 超过)
                :mod (s4o / 民用))
            :aspect performance))
    :temporal (s4t / 截至
        :op1 (s4u / date-entity :year 2023 :month 3))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / 表示-01
    :ARG0 (s5b / international-organization
        :name (s5bn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
        :ARG1-of (s5c / identity-91
            :ARG2 (s5c1 / unocha)))
    :ARG1 (s5d / 逃往-01
        :ARG0 (s5e / 人
            :quant (s5f / 多
                :op1 40000))
        :ARG1 (s5g / 邻国
            :ARG2-of (s5h / include-91
                :ARG1 (s5i / and
                    :op1 (s5j / country
                        :name (s5jn / name :op1 "孟加拉"))
                    :op2 (s5k / country
                        :name (s5kn / name :op1 "印度"))
                    :op3 (s5l / country
                        :name (s5ln / name :op1 "泰国"))
                    :op4 (s5m / 等))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / 开始-01
    :ARG0 (s6d / 反对派)
    :ARG1 (s6b / and
        :op1 (s6c / 联合-03
            :ARG1 s6d
            :place (s6e / 周围
                :op1 (s6f / government-organization
                    :name (s6fn / name :op1 "民族" :op2 "团结" :op3 "政府")))
            :aspect process)
        :op2 (s6g / 发起-01
            :ARG0 s6d
            :ARG1 (s6h / 进攻-01
                :ARG0 s6d
                :ARG1 (s6i / 军政府)
                :aspect process)
            :aspect process))
    :temporal (s6j / temporal-quantity
        :quant (s6k / 几)
        :unit (s6n / 月)
        :temporal (s6l / 后
            :op1 (s6m / 政变)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / 控制-01
    :ARG0 (s7b / 反对派)
    :ARG1 (s7c / 领土
        :mod (s7d / 大片)
        :mod (s7e / 人口稀少))
    :temporal (s7f / date-entity :year 2022)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 袭击-01
    :ARG0 (s8b / 军政府)
    :cause-of (s8c / 驱逐-01
        :ARG1 (s8d / 人
            :quant (s8e / 数万))
        :aspect performance)
    :place (s8f / and
        :op1 (s8g / 村庄)
        :op2 (s8h / 城镇)
        :mod (s8i / 许多))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 承认-01
    :ARG0 (s9b / individual-person
        :name (s9bn / name :op1 "敏昂莱")
        :ARG1-of (s9c / have-org-role-92
            :ARG2 (s9d / government-organization
                :name (s9dn / name :op1 "国家" :op2 "行政" :op3 "委员会"))
            :ARG3 (s9e / 主席)
            :aspect state))
    :ARG1 (s9f / 失去-01
        :ARG0 s9b
        :ARG1 (s9g / 控制-01
            :ARG0 s9b
            :ARG1 (s9h / 镇区
                :quant (s9i / 三分之一
                    :mod (s9j / 超过)))
            :manner (s9n / 稳定)
            :aspect state)
        :aspect performance)
    :temporal (s9k / date-entity :year 2023 :month 2)
    :temporal (s9l / 周年
        :quant 2
        :part-of (s9m / 政变))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 指出-01
    :ARG0 (s10b / 观察员
        :mod (s10c / 独立))
    :ARG1 (s10d / and
        :op1 (s10e / have-mod-91
            :ARG1 (s10f / 数字
                :mod (s10g / 实际))
            :ARG2 (s10h / 高
                :degree intensifier)
            :aspect state)
        :op2 (s10i / 控制-01
            :ARG0 (s10j / military
                :name (s10jn / name :op1 "缅军"))
            :ARG1 (s10k / 镇区
                :quant 72
                :ARG1-of (s10t / include-91
                    :ARG2 (s10l / 镇区
                        :quant 330
                        :unit (s10u / 个))))
            :concession (s10n / 包括-01
                :ARG0 s10l
                :ARG1 (s10o / 中心
                    :mod (s10p / 人口)
                    :mod (s10q / 主要)
                    :quant (s10r / 所有))
                :aspect state)
            :aspect state))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / 控制-01
    :ARG0 (s11b / military
        :name (s11bn / name :op1 "缅军"))
    :ARG1 (s11c / 领土
        :possessor (s11d / 国
            :mod (s11o / 该))
        :quant (s11e / percentage-entity
            :value 40
            :mod (s11n / 不到)))
    :concession (s11f / 坚称-01
        :ARG0 s11b
        :ARG1 (s11g / 控制-01
            :ARG0 s11b
            :ARG1 (s11h / 乡镇
                :quant 330
                :unit (s11r / 个)
                :possessor s11d
                :ARG2-of (s11i / include-91
                    :ARG1 (s11k / 乡镇
                        :quant (s11l / 约
                            :op1 (s11m / 三分之二)))))
            :aspect state)
        :aspect state)
    :temporal (s11q / 截至
        :op1 (s11p / date-entity :year 2023 :month 10))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 占领-01
        :ARG0 (s12c / military
            :name (s12cn / name :op1 "钦兰" :op2 "国防军")
            :place (s12d / province
                :name (s12dn / name :op1 "钦邦")))
        :ARG1 (s12e / 地区
            :quant (s12f / 大部分)
            :part-of s12d)
        :temporal (s12g / 下半年
            :part-of (s12h / date-entity :year 2023))
        :aspect performance)
    :op2 (s12i / exist-91
        :ARG1 (s12j / and
            :op1 (s12k / 地区
                :mod (s12l / 城市))
            :op2 (s12m / 沿线
                :part-of (s12n / 边境
                    :mod (s12o / 印缅))))
        :ARG2 (s12p / 分子
            :mod (s12q / 顽固)
            :quant (s12r / 少数))
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 开始-01
        :ARG0 (s13c / military
            :name (s13cn / name :op1 "缅军"))
        :ARG1 (s13d / 面临-01
            :ARG0 s13c
            :ARG1 (s13e / 问题
                :mod (s13f / 人力))
            :aspect state)
        :temporal (s13g / date-entity :year 2023 :month 10)
        :aspect performance)
    :op2 (s13h / have-mod-91
        :ARG1 (s13i / 情况
            :ARG1-of (s13i1 / identity-91
                :ARG2 (s13j / and
                    :op1 (s13k / 开小差-00
                        :aspect habitual)
                    :op2 (s13l / 低-01
                        :ARG0 (s13m / 士气)
                        :aspect state))))
        :ARG2 (s13n / 普遍
            :degree intensifier)
        :temporal (s13o / 恰逢
            :op1 (s13p / 发动-01
                :ARG0 (s13q / and
                    :op1 (s13r / military
                        :name (s13rn / name :op1 "人民" :op2 "防卫" :op3 "军")
                        :ARG1-of (s13r1 / identity-91
                            :ARG2 (s13r2 / military
                                :name (s13r3 / name :op1 "PDF"))))
                    :op2 (s13s / organization
                        :name (s13sn / name :op1 "三兄弟" :op2 "联盟")))
                :ARG1 (s13t / 攻势
                    :mod (s13u / 大规模)
                    :mod (s13v / 叛军)
                    :ARG1-of (s13w1 / identity-91
                        :ARG2 (s13w / event
                            :name (s13wn / name :op1 "1027" :op2 "行动"))))
                :place (s13x / 西部
                    :part-of (s13y / 国
                        :mod (s13z / 该)))
                :aspect performance))
        :aspect state)
    :op3 (s13aa / 占领-01
        :ARG0 s13w
        :ARG0-of (s13cb / 成功-01
            :aspect state)
        :ARG1 (s13ab / and
            :op1 (s13ac / 基地
                :quant 80
                :unit (s13ad / 个))
            :op2 (s13ae / 阵地
                :quant 220
                :unit (s13af / 个)
                :mod (s13ag / 军政府))
            :op3 (s13ah / 城镇
                :quant (s13ai / 几)))
        :temporal (s13aj / 之前
            :op1 (s13ak / date-entity :year 2023 :month 11 :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 发生-01
    :ARG1 (s14e / 反攻
        :quant (s14f / 一系列)
        :ARG0-of (s14g / 包括-01
            :ARG1 (s14h / and
                :op1 (s14i / event
                    :name (s14in / name :op1 "1111" :op2 "行动")
                    :ARG0-of (s14j / 围困-01
                        :ARG1 (s14k / city
                            :name (s14kn / name :op1 "垒固")
                            :ARG1-of (s14l1 / identity-91
                                :ARG2 (s14l / 首府
                                    :mod (s14m / 州))))
                        :aspect process))
                :op2 (s14n / 爆发-01
                    :ARG1 (s14o / 冲突
                        :ARG0 (s14p / 部队
                            :mod (s14q / 反
                                :op1 (s14r / 军政府)))
                        :manner (s14w / 重新))
                    :place (s14s / and
                        :op1 (s14t / province
                            :name (s14tn / name :op1 "若开邦"))
                        :op2 (s14v / 北部
                            :part-of (s14u / province
                                :name (s14un / name :op1 "钦邦"))))
                    :aspect performance))
            :aspect state))
    :temporal (s14b / and
        :op1 (s14c / date-entity :year 2023 :month 10)
        :op2 (s14d / date-entity :year 2023 :month 11))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 夺取-01
        :ARG0 (s15c / 武装
            :mod (s15d / 反
                :op1 (s15e / 军政府)))
        :ARG1 (s15h / city
            :name (s15hn / name :op1 "高林")
            :part-of (s15i / local-region
                :name (s15in / name :op1 "实皆" :op2 "地区"))
            :ARG1-of (s15j1 / identity-91
                :ARG2 (s15j / 城镇
                    :mod (s15k / 县级)))
            :ARG1-of (s15l / 收复-01
                :ARG0 (s15m / 部队
                    :mod (s15n / 军政府))
                :temporal (s15o / 后)
                :aspect performance))
        :temporal (s15f / 上旬
            :part-of (s15g / date-entity :year 2023 :month 11))
        :place (s15v / 下
            :op1 (s15w / 攻势
                :source (s15x / event
                    :name (s15xn / name :op1 "1027" :op2 "行动"))))
        :aspect performance)
    :op2 (s15p / 占领-01
        :ARG0 s15c
        :ARG1 (s15s / city
            :name (s15sn / name :op1 "老街")
            :ARG1-of (s15t1 / identity-91
                :ARG2 (s15t / 首府
                    :part-of (s15u / territory
                        :name (s15un / name :op1 "果敢" :op2 "自治区")))))
        :temporal (s15q / 上旬
            :part-of (s15r / date-entity :year 2024 :month 1))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 继续-01
        :ARG1 (s16c / event
            :name (s16cn / name :op1 "1027" :op2 "行动"))
        :temporal (s16d / 后
            :op1 (s16e / 停火-01
                :place (s16f / 北部
                    :part-of (s16g / state
                        :name (s16gn / name :op1 "掸邦")))
                :aspect performance))
        :aspect activity)
    :op2 (s16h / 落入-01
        :ARG0 (s16i / 地区
            :ARG2-of (s16j / include-91
                :ARG1 (s16k / and
                    :op1 (s16l / city
                        :name (s16ln / name :op1 "谬杭"))
                    :op2 (s16m / 等))))
        :ARG1 (s16n / 手
            :part-of (s16o / 部队
                :mod (s16p / organization
                    :name (s16pn / name :op1 "若开军"))))
        :temporal (s16q / date-entity :year 2024 :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (document-creation-time :depends-on s1j)
               (document-creation-time :before s1c)
               (s1c :overlap s1k)
               (s1k :overlap s1q)
               (s1c :overlap s1t)
               (s1t :before s1z3)
               (s1z3 :before s1z4)
               (document-creation-time :before s1z2)
               (document-creation-time :before s2j)
               (s2j :overlap s2a)
               (s2a :overlap s2e)
               (document-creation-time :before s3a)
               (s3a :before s3e)
               (s3a :before s3h)
               (s3a :before s3j)
               (document-creation-time :before s4u)
               (document-creation-time :before s4s)
               (s4u :overlap s4a)
               (s4a :overlap s4e)
               (s4a :overlap s4j)
               (s4a :overlap s4m)
               (s4e :overlap s4g)
               (document-creation-time :before s5a)
               (s5a :before s5d)
               (document-creation-time :before s6a)
               (s6a :overlap s6c)
               (s6a :overlap s6g)
               (s6g :overlap s6h)
               (document-creation-time :before s7f)
               (s7f :overlap s7a)
               (document-creation-time :before s8a)
               (s8c :before s8a)
               (document-creation-time :before s9k)
               (s9k :overlap s9a)
               (s9a :before s9f)
               (s9f :overlap s9g)
               (s9a :overlap s9c)
               (document-creation-time :before s10a)
               (s10a :before s10e)
               (s10a :before s10i)
               (s10i :overlap s10n)
               (document-creation-time :before s11p)
               (s11p :overlap s11a)
               (s11a :overlap s11f)
               (s11f :overlap s11g)
               (document-creation-time :before s12h)
               (s12h :overlap s12b)
               (s12b :overlap s12i)
               (document-creation-time :before s13g)
               (s13g :overlap s13b)
               (s13b :overlap s13d)
               (s13b :overlap s13h)
               (s13h :overlap s13k)
               (s13h :overlap s13l)
               (s13h :overlap s13p)
               (document-creation-time :before s13ak)
               (s13ak :before s13aa)
               (s13aa :overlap s13cb)
               (document-creation-time :before s14c)
               (document-creation-time :before s14d)
               (s14c :overlap s14a)
               (s14a :overlap s14g)
               (s14a :overlap s14j)
               (s14a :overlap s14n)
               (document-creation-time :before s15g)
               (document-creation-time :before s15r)
               (s15g :overlap s15b)
               (s15b :after s15l)
               (s15r :overlap s15p)
               (document-creation-time :before s16q)
               (s16q :overlap s16h)
               (s16b :before s16e)
               (s16b :overlap s16h))
    :modal ((root :modal author)
            (author :full-affirmative s1c)
            (author :full-affirmative s1k)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1z3)
            (author :full-affirmative s1z4)
            (author :full-affirmative s2a)
            (author :full-affirmative s2e)
            (author :full-affirmative s3a)
            (author :full-affirmative s3e)
            (author :full-affirmative s3h)
            (author :full-affirmative s3j)
            (author :full-affirmative s4a)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4m)
            (author :full-affirmative s5a)
            (author :full-affirmative s5d)
            (author :full-affirmative s6a)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6h)
            (author :full-affirmative s7a)
            (author :full-affirmative s8a)
            (author :full-affirmative s8c)
            (author :full-affirmative s9a)
            (author :full-affirmative s9c)
            (author :full-affirmative s9f)
            (author :full-affirmative s9g)
            (author :full-affirmative s10a)
            (author :neutral-affirmative s10e)
            (author :full-affirmative s10i)
            (author :full-affirmative s10n)
            (author :full-affirmative s11a)
            (author :full-affirmative s11f)
            (author :full-affirmative s11g)
            (author :full-affirmative s12b)
            (author :full-affirmative s12i)
            (author :full-affirmative s13b)
            (author :full-affirmative s13d)
            (author :full-affirmative s13h)
            (author :full-affirmative s13k)
            (author :full-affirmative s13l)
            (author :full-affirmative s13p)
            (author :full-affirmative s13aa)
            (author :full-affirmative s13cb)
            (author :full-affirmative s14a)
            (author :full-affirmative s14g)
            (author :full-affirmative s14j)
            (author :full-affirmative s14n)
            (author :full-affirmative s15b)
            (author :full-affirmative s15l)
            (author :full-affirmative s15p)
            (author :full-affirmative s16b)
            (author :full-affirmative s16e)
            (author :full-affirmative s16h))
    :coref ((s1z :same-event s4r)
            (s4r :same-event s6m)
            (s6m :same-event s9m)
            (s2h :same-entity s3g)
            (s3g :same-entity s10j)
            (s10j :same-entity s11b)
            (s11b :same-entity s13c)
            (s6d :same-entity s7b)
            (s6i :same-entity s8b)
            (s8b :same-entity s14r)
            (s14r :same-entity s15e)
            (s13w :same-event s15x)
            (s15x :same-event s16c)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1w / war
            :name (s1n4 / name
                :op1 "缅甸"
                :op2 "内战")
            :ARG1-of (s1x10 / 称为-01
                :ARG2 (s1a2 / and
                    :op1 (s1x19 / 缅甸春季革命)
                    :op2 (s1x4 / 人民保卫战))
                :aspect state
                :mod (s1x / 也))
            :temporal (s1x7 / 至今-01
                :op1 (s1d / date-entity
                    :year 2021)))
        :ARG2 (s1x2 / 内战
            :ARG0-of (s1x3 / 持续-01
                :aspect activity)
            :unit (s1x8 / 场)
            :quant 1
            :ARG1-of (s1x5 / 伴随-01
                :ARG0 (s1x14 / 内乱
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "缅甸"))
                    :mod (s1x17 / 长期))
                :aspect activity)))
    :ARG2 (s1h / have-cause-91
        :ARG1 (s1x24 / 升级-02
            :ARG0 (s1x18 / 内乱
                :place (s1c2 / country
                    :name (s1n2 / name
                        :op1 "缅甸")))
            :extent (s1x25 / 大幅)
            :aspect performance)
        :ARG2 (s1a5 / and
            :op1 (s1x15 / 政变-01
                :mod (s1x16 / 军事)
                :year 2021
                :aspect performance)
            :op2 (s1x11 / 镇压-01
                :ARG1 (s1x13 / 活动
                    :mod (s1x21 / 抗议)
                    :topic (s1x26 / 反政变))
                :manner (s1x12 / 暴力)
                :aspect performance
                :mod (s1x9 / 随后)))))

# ::snt 2
# sentence level graph:
(s2x / 不战而降-01
    :ARG0 (s2a / and
        :op1 (s2x2 / 士兵
            :unit (s2x3 / 名)
            :quant (s2x4 / 数千))
        :op2 (s2h / have-org-role-91
            :ARG1 (s2o / organization
                :name (s2n / name
                    :op1 "缅甸"
                    :op2 "国防军")
                :possessor-of (s2x9 / 政权
                    :mod (s2x6 / 该
                        :refer-person 3rd
                        :refer-number singular)))
            :ARG2 (s2x8 / 将军
                :quant 6
                :unit (s2x7 / 名)))
        :mod (s2x5 / 包括))
    :aspect performance
    :temporal (s2x11 / 截至
        :op1 (s2d2 / date-entity
            :year 2024
            :month 2)))

# ::snt 3
# sentence level graph:
(s3x / 写道-01
    :ARG0 (s3x2 / 观察家
        :unit (s3x3 / 群)
        :quant 1)
    :ARG1 (s3a / and
        :op1 (s3a3 / and
            :op1 (s3x13 / 强大-01
                :ARG0 (s3x5 / 军队
                    :part (s3m2 / military
                        :name (s3n2 / name
                            :op1 "缅军")))
                :aspect state)
            :op2 (s3x14 / 精良-01
                :ARG0-of (s3x15 / 装备)
                :aspect state)
            :mod (s3x4 / 仍然))
        :op2 (s3h2 / have-91
            :ARG0 s3x5
            :ARG1 (s3a2 / and
                :op1 (s3x8 / 盟友
                    :mod (s3x9 / 外部))
                :op2 (s3x10 / 资源
                    :mod (s3x11 / 经济)))
            :aspect state))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4x / 估计-01
    :ARG0 (s4i2 / international-organization
        :name (s4n / name
            :op1 "联合国"
            :op2 "UN"))
    :ARG1 (s4a / and
        :op1 (s4x2 / 需要-01
            :ARG0 (s4h / have-quant-91
                :ARG2 (s4x20 / 1760万)
                :unit (s4x21 / 人))
            :ARG1 (s4x11 / 援助
                :mod (s4x12 / 人道))
            :aspect state)
        :op2 (s4x3 / 流离失所-01
            :ARG0 (s4h2 / have-quant-91
                :ARG2 (s4x9 / 160万)
                :unit (s4x10 / 人))
            :place (s4x15 / 境内)
            :aspect state)
        :op3 (s4x4 / 摧毁-01
            :ARG1 (s4x16 / 建筑
                :mod (s4x17 / 民用)
                :unit (s4x18 / 座)
                :quant (s4x5 / 55000
                    :mod (s4x6 / 超过)))
            :aspect performance))
    :temporal (s4x7 / 自
        :time (s4d / date-entity
            :year 2021
            :month 2)
        :temporal-of (s4x8 / 政变-01))
    :temporal (s4x19 / 截至
        :time (s4d2 / date-entity
            :year 2023
            :month 3))
    :aspect performance
    :place (s4c2 / country
        :name (s4n2 / name
            :op1 "缅甸")))

# ::snt 5
# sentence level graph:
(s5x / 表示-01
    :ARG0 (s5i2 / international-organization
        :name (s5n / name
            :op1 "联合国"
            :op2 "人道"
            :op3 "事务"
            :op4 "协调"
            :op5 "厅"
            :op6 "（"
            :op7 "UNOCHA"
            :op8 "）"))
    :ARG1 (s5x2 / 逃往-01
        :ARG0 (s5h / have-quant-91
            :ARG2 (s5x4 / 4万多)
            :unit (s5x3 / 人)
            :mod (s5x6 / 已)
            :aspect performance)
        :ARG1 (s5x5 / 邻国
            :example (s5a / and
                :op1 (s5c / country
                    :name (s5n2 / name
                        :op1 "孟加拉"))
                :op2 (s5c2 / country
                    :name (s5n3 / name
                        :op1 "印度"))
                :op3 (s5c3 / country
                    :name (s5n4 / name
                        :op1 "泰国"))))
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / consecutive
    :op1 (s6x11 / 联合-01
        :ARG0 (s6x2 / 反对派)
        :place (s6g / government-organization
            :name (s6n / name
                :op1 "民族"
                :op2 "团结"
                :op3 "政府")
            :mod (s6x6 / 周围))
        :ARG1-of (s6x13 / 开始-01
            :aspect performance)
        :aspect activity)
    :op2 (s6x14 / 发起-01
        :ARG0 s6x2
        :ARG1 (s6x15 / 进攻-01
            :ARG1 (s6x16 / 军政府)
            :aspect performance)
        :aspect performance)
    :duration (s6t / temporal-quantity
        :temporal (s6x7 / 后
            :op1 (s6x8 / 政变-01))
        :mod (s6x9 / 里)
        :quant (s6x10 / 几)
        :unit (s6x12 / 个月)))

# ::snt 7
# sentence level graph:
(s7x / 控制-01
    :ARG0 (s7x2 / 反对派)
    :ARG1 (s7x3 / 领土
        :mod (s7b / but-91
            :op1 (s7x7 / 大片)
            :op2 (s7x8 / 稀少-01
                :ARG0-of (s7x9 / 人口))))
    :aspect performance
    :temporal (s7x4 / 到
        :op1 (s7d / date-entity
            :year 2022)))

# ::snt 8
# sentence level graph:
(s8x / 导致-01
    :ARG1 (s8x2 / 袭击-01
        :ARG0 (s8x9 / 军政府)
        :place (s8a / and
            :op1 (s8x4 / 村庄)
            :op2 (s8x5 / 城镇)
            :quant (s8x3 / 许多))
        :aspect performance)
    :ARG2 (s8x6 / 驱逐-01
        :ARG1 (s8h / have-quant-91
            :ARG2 (s8x10 / 数万)
            :unit (s8x11 / 人))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 承认-01
    :ARG0 (s9i / individual-person
        :name (s9n / name
            :op1 "敏昂莱")
        :ARG1-of (s9h / have-org-role-91
            :ARG2 (s9o / organization
                :name (s9n2 / name
                    :op1 "国家"
                    :op2 "行政"
                    :op3 "委员会"))
            :ARG3 (s9x2 / 主席)))
    :ARG1 (s9x6 / 失去-01
        :ARG1 (s9x3 / 控制-01
            :ARG1 (s9x7 / 镇区
                :quant (s9x11 / 三分之一
                    :mod (s9x12 / 超过)))
            :aspect performance
            :manner (s9x5 / 稳定))
        :aspect performance)
    :temporal (s9d / date-entity
        :year 2023
        :month 2
        :temporal-of (s9x8 / 政变-01
            :quant 2
            :unit (s9x13 / 周年)
            :mod (s9x4 / 际)))
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 指出-01
    :ARG0 (s10x2 / 观察员
        :mod (s10x3 / 独立))
    :ARG1 (s10a / and
        :op1 (s10x4 / 高-02
            :ARG1 (s10x5 / 数字
                :mod (s10x6 / 实际))
            :degree (s10x9 / 得多)
            :aspect state
            :mod (s10x8 / 要)
            :mod (s10x7 / 可能))
        :op2 (s10x10 / 控制-01
            :ARG0 (s10x11 / 缅军)
            :ARG1 (s10x12 / 镇区
                :quant 72
                :unit (s10x13 / 个)
                :mod (s10x16 / 只有)
                :part (s10i2 / implicit-argument
                    :quant 330
                    :unit (s10x14 / 个)))
            :concession (s10x17 / 包括-01
                :ARG1 (s10x18 / 镇区
                    :quant (s10x19 / 这些))
                :ARG2 (s10x20 / 中心
                    :quant (s10x21 / 所有)
                    :mod (s10x22 / 主要)
                    :mod (s10x23 / 人口))
                :aspect state)
            :aspect activity
            :mod (s10x15 / 仍))))

# ::snt 11
# sentence level graph:
(s11h / have-concession-91
    :ARG1 (s11x / 控制-01
        :ARG0 (s11x4 / 缅军)
        :ARG1 (s11x10 / 领土
            :quant (s11x11 / 不到-01
                :ARG0 (s11p / percentage-entity
                    :value 40))
            :possessor-of (s11x12 / 该国
                :refer-number singular))
        :aspect performance
        :temporal (s11x9 / 截至
            :op1 (s11d2 / date-entity
                :year 2023
                :month 10)))
    :ARG2 (s11x2 / 坚称-01
        :ARG0 (s11p2 / person
            :refer-person 3rd
            :refer-number plural
            :mod (s11x7 / 自己))
        :ARG1 (s11x3 / 控制-02
            :ARG1 (s11x5 / 乡镇
                :unit (s11x13 / 个)
                :possessor s11x12
                :quant (s11x6 / 三分之二
                    :ratio-of 330))
            :aspect activity)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 占领-01
        :ARG0 (s12m / military
            :name (s12n / name
                :op1 "钦兰"
                :op2 "国防军")
            :possessor-of (s12x4 / 钦邦))
        :ARG1 (s12x5 / 地区
            :quant (s12x6 / 大部分)
            :possessor-of (s12x7 / 该邦
                :refer-number singular))
        :temporal (s12x17 / 下半年
            :year 2023)
        :aspect performance)
    :op2 (s12e / exist-91
        :ARG1 (s12x14 / 分子
            :mod (s12x15 / 顽固)
            :quant (s12x16 / 少数))
        :place (s12a2 / and
            :op1 (s12x3 / 城市
                :mod (s12x8 / 地区))
            :op2 (s12x11 / 边境
                :mod (s12x13 / 沿线)
                :possessor-of (s12c2 / country-region
                    :name (s12n3 / name
                        :op1 "印缅"))))
        :aspect state
        :mod (s12x2 / 仅)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13a2 / and
        :op1 (s13x / 面临-01
            :ARG0 (s13m / military
                :name (s13n / name
                    :op1 "缅军"))
            :ARG1 (s13x2 / 问题
                :mod (s13x3 / 人力))
            :ARG1-of (s13x4 / 开始-01
                :aspect performance)
            :temporal (s13d / date-entity
                :year 2023
                :month 10)
            :aspect state)
        :op2 (s13x5 / 普遍-01
            :degree (s13x6 / 极为)
            :ARG0-of (s13x7 / 情况
                :mod (s13a3 / and
                    :op1 (s13x8 / 开小差-00)
                    :op2 (s13x9 / 低落-01
                        :ARG0 (s13x10 / 士气))))
            :aspect state)
        :temporal (s13x29 / 恰逢
            :op1 (s13x11 / 发动-01
                :ARG0 (s13a4 / and
                    :op1 (s13m3 / military
                        :name (s13n4 / name
                            :op1 "人民"
                            :op2 "防卫军"
                            :op3 "PDF"))
                    :op2 (s13m2 / military
                        :name (s13n3 / name
                            :op1 "三兄弟"
                            :op2 "联盟")))
                :ARG1 (s13x15 / 攻势
                    :mod (s13x16 / 大规模)
                    :mod (s13x30 / 叛军)
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13w / war
                            :name (s13n2 / name
                                :op1 "1027"
                                :op2 "行动"))))
                :aspect activity
                :place (s13x13 / 该国
                    :part-of (s13x14 / 西部)
                    :refer-number singular))))
    :op2 (s13x17 / 占领-01
        :ARG1 (s13a5 / and
            :op1 (s13x23 / 基地
                :quant 80
                :unit (s13x24 / 个))
            :op2 (s13x21 / 阵地
                :quant 220
                :unit (s13x22 / 个)
                :possessor-of (s13x28 / 军政府))
            :op3 (s13x25 / 城镇
                :unit (s13x26 / 个)
                :quant (s13x27 / 几)))
        :duration (s13x18 / 行动
            :mod (s13x19 / 该
                :refer-number singular))
        :manner (s13x20 / 成功)
        :temporal (s13x12 / 之前
            :op1 (s13d3 / date-entity
                :year 2023
                :month 11
                :day 28))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x / 发生-01
    :ARG1 (s14a / 反攻
        :quant (s14x4 / 一系列)
        :place (s14a3 / and
            :op1 (s14m2 / military
                :name (s14n5 / name
                    :op1 "若开"
                    :op2 "邦"))
            :op2 (s14s2 / state
                :name (s14n6 / name
                    :op1 "钦"
                    :op2 "邦")))
        :ARG1-of (s14h / have-example-91
            :ARG2 (s14a2 / and
                :op1 (s14w / war
                    :name (s14n4 / name
                        :op1 "1111"
                        :op2 "行动")
                    :place (s14c / city
                        :name (s14n2 / name
                            :op1 "垒固")
                        :mod (s14x8 / 首府)
                        :part (s14s3 / state
                            :name (s14n7 / name
                                :op1 "围困"
                                :op2 "州"))))
                :op2 (s14x2 / 爆发-01
                    :ARG0 (s14x6 / 部队
                        :mod (s14x7 / 反军政府))
                    :ARG1 (s14x5 / 冲突)
                    :aspect performance
                    :ARG0-of (s14x3 / 重新-01)))))
    :aspect performance
    :temporal (s14d / date-entity
        :year 2023
        :month (s14a4 / and
            :op1 10
            :op2 11)))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15x / 夺取-01
        :ARG0 (s15m / military
            :name (s15n4 / name
                :op1 "反"
                :op2 "军政府"
                :op3 "武装"))
        :ARG1 (s15l / 城镇
            :name (s15n / name
                :op1 "高林")
            :place (s15d / 地区
                :name (s15x4 / 实皆))
            :level (s15x3 / 县级)
            :ARG1-of (s15x5 / 收复-01
                :ARG0 (s15x7 / 部队
                    :possessor-of (s15m2 / military
                        :name (s15n2 / name
                            :op1 "军政府")))
                :temporal (s15x6 / 后)))
        :temporal (s15t / date-entity
            :year 2023
            :month 11
            :part-of (s15x8 / 上旬))
        :aspect performance
        :start (s15o / 攻势
            :mod (s15w / war
                :name (s15n5 / name
                    :op1 "1027"
                    :op2 "行动"))
            :mod (s15x9 / 起自)))
    :op2 (s15x2 / 占领-01
        :ARG1 (s15c / 首府
            :name (s15n3 / name
                :op1 "老街")
            :place (s15z / 自治区
                :name (s15x10 / 果敢)))
        :time (s15t2 / date-entity
            :year 2024
            :month 1
            :part-of (s15x11 / 上旬))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name
                :op1 "1027"
                :op2 "行动"))
        :aspect activity
        :ARG1-of (s16x3 / 继续-01)
        :temporal (s16x8 / 后
            :op1 (s16x9 / 停火-01
                :aspect performance)
            :place (s16x5 / 掸邦
                :part (s16x6 / 北部))))
    :op2 (s16x7 / 落入-01
        :ARG0 (s16x13 / 地区
            :example (s16c3 / county
                :name (s16n2 / name
                    :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name
                :op1 "若开"
                :op2 "军部队"))
        :time (s16d / date-entity
            :year 2024
            :month 2)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i2)
        (document-creation-time :before s1x15)
        (s1x15 :after s1x11)
        (document-creation-time :overlap s2x)
        (document-creation-time :before s3x)
        (document-creation-time :overlap s3x13)
        (document-creation-time :overlap s3x14)
        (document-creation-time :before s4x)
        (document-creation-time :before s4x2)
        (document-creation-time :before s4x3)
        (document-creation-time :before s4x4)
        (document-creation-time :before s5x)
        (document-creation-time :before s5x2)
        (document-creation-time :before s7x)
        (document-creation-time :before s8x)
        (document-creation-time :before s8x2)
        (document-creation-time :before s8x6)
        (s8x2 :after s8x6)
        (document-creation-time :before s9x)
        (document-creation-time :before s9x6)
        (s6x13 :before s9x8)
        (document-creation-time :before s10x)
        (document-creation-time :overlap s10x4)
        (document-creation-time :overlap s10x17)
        (document-creation-time :before s11x2)
        (document-creation-time :before s11x)
        (document-creation-time :before s12x)
        (document-creation-time :before s12x8)
        (document-creation-time :before s13x)
        (document-creation-time :before s13x5)
        (document-creation-time :before s13x11)
        (document-creation-time :before s13x17)
        (s13d :after s13x17)
        (document-creation-time :before s14x)
        (document-creation-time :before s14x2)
        (document-creation-time :before s15x)
        (document-creation-time :before s15x2)
        (s15x :after s15x2)
        (document-creation-time :before s16x2)
        (document-creation-time :before s16x7)
        (s15x2 :after s16x7))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x21)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x15)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x10)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x5)
        (root :modal author)
        (author :full-negative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x13)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x)
        (root :modal author)
        (root :modal author)
        (author :full-affirmative s7x)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :neutral-affirmative s10x4)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x10)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x3)
        (root :modal author)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x8)
        (root :modal author)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x5)
        (author :full-affirmative s13x11)
        (author :full-affirmative s13x17)
        (root :modal author)
        (author :full-affirmative s14x2)
        (author :full-affirmative s14x)
        (root :modal author)
        (author :full-affirmative s15x)
        (author :full-affirmative s15x2)
        (root :modal author)
        (author :full-affirmative s16x2)
        (author :full-affirmative s16x7)
        (author :full-affirmative s16x9))
    :coref ((s6x2 :same-entity s7x2)
        (s8x9 :same-entity s6x16)
        (s4c2 :same-entity s11x9)
        (s4c2 :same-entity s11x12)
        (s11p2 :subset-of s11x7)))

### Differences between run 1 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; war :temporal 至今-01; 至今-01; 至今-01 :op1 date-entity; 持续-01 :ARG0 内战 ... (29 more)
  you have, the gold does not: and :op1 identity-91; identity-91 :ARG1 内战; 内战 :mod country; 内战 :temporal 至今; 至今; 至今 :op1 date-entity; 内战; 内战 :mod 持续; 持续; 伴随-01 :ARG0 内战; 伴随-01 :ARG1 内乱; 内乱 :mod country; 伴随-01 :aspect state; identity-91 :aspect state ... (31 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括; 包括
  you have, the gold does not: 不战而降-01 :ARG0 士兵; 包括-01 :ARG0 士兵; 包括-01; 包括-01 :ARG1 将军; 将军 :part military; military; military :name name; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权; 包括-01 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; 装备 :ARG0 精良-01; and :mod 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 强大-01 :mod 仍然; 精良-01 :ARG0 装备; 装备 :possessor 军队; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万; 160万; have-quant-91 :unit 人 ... (9 more)
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UN"; 需要-01 :ARG0 人; 人 :quant 17600000; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 援助-01 :aspect state; 需要-01 :place country; name ... (9 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance; 邻国 :example and
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 unocha; unocha; 逃往-01 :ARG0 人; 人 :quant 多; 多; 多 :op1 40000; include-91 :ARG2 邻国; include-91; include-91 :ARG1 and; and :op4 等; 等
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; consecutive :duration temporal-quantity; temporal-quantity; temporal-quantity :temporal 后; 后 :op1 政变-01; 政变-01 ... (6 more)
  you have, the gold does not: 开始-01 :ARG1 and; and; and :op1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :aspect process; and :op2 发起-01; 开始-01 :temporal 几个月; 几个月; 几个月 :temporal 后; 后 :op1 政变; 政变
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 人口 :ARG0 稀少-01; 控制-01 :temporal 到; 到; 到 :op1 date-entity
  you have, the gold does not: 领土 :mod 大片; 稀少-01 :ARG0 领土; 稀少-01 :ARG0 人口; 稀少-01 :aspect state; 控制-01 :temporal date-entity
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人; 导致-01 :aspect performance
  you have, the gold does not: 村庄 :quant 许多; 城镇 :quant 许多; 许多; 驱逐-01 :cause 袭击-01; 驱逐-01 :ARG1 人; 人 :quant 数万
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 控制-01 :aspect performance; 控制-01 :manner 稳定; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; have-org-role-92 :aspect state; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 控制-01 :mod 稳定; 控制-01 :aspect state; 承认-01 :temporal 周年; 周年 :quant 2; 周年 :topic 政变 ... (1 more)
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有 ... (9 more)
  you have, the gold does not: and :op1 高-01; 高-01; 高-01 :ARG0 数字; 高-01 :degree intensifier; 高-01 :aspect state; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; include-91 :ARG1 镇区; include-91; include-91 :ARG2 镇区; 镇区 :quant 330 ... (5 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; have-concession-91 :ARG2 坚称-01; 坚称-01 :ARG0 person; person; person :refer-person 3rd ... (11 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 国; 国; 国 :mod 该; 该; 领土 :quant percentage-entity; percentage-entity :mod 不到; 不到; 控制-01 :concession 坚称-01; 坚称-01 :ARG0 military ... (13 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 占领-01 :temporal 下半年; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境 ... (5 more)
  you have, the gold does not: military :place state; state; state :name name; name :op1 "钦邦"; state :part 地区; 占领-01 :temporal date-entity; date-entity; date-entity :year 2023; date-entity :dayperiod 下半年; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 沿线 :op1 边境 ... (3 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :temporal date-entity; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; 情况 :mod and; and :temporal 恰逢; name :op3 "PDF"; and :op2 military; military; military :name name; 发动-01 :aspect activity; 发动-01 :place 该国 ... (16 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :temporal date-entity; 普遍-01 :ARG0 情况; 情况 :topic and; 开小差-00 :aspect habitual; 低落-01 :aspect state; 普遍-01 :degree intensifier; 普遍-01 :temporal 恰逢; identity-91 :ARG1 military; identity-91 :ARG2 organization; organization; organization :name name; name :op1 "PDF"; and :op2 organization ... (17 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 反攻 :place and; and :op1 military; military; military :name name; and :op2 state; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and; war :place city; city :mod 首府; city :part state; name; name :op1 "围困"; name :op2 "州" ... (11 more)
  you have, the gold does not: 包括-01 :ARG0 反攻; 包括-01; 包括-01 :ARG1 and; 围困-01 :ARG0 war; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 首府 :mod 州; 州; 围困-01 :aspect activity; 爆发-01 :ARG1 冲突-01; 冲突-01 ... (22 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级; 收复-01 :ARG1 城镇 ... (17 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反-01; 反-01; 反-01 :ARG1 军政府; 军政府; 反-01 :aspect state; 夺取-01 :ARG1 city; city; city :name name; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 城镇; 城镇 :mod 县级 ... (26 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county; county; county :name name ... (6 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 war; 继续-01 :temporal 后; 停火-01 :ARG0 war; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 继续-01 :aspect activity; and :op2 落入-01; include-91 :ARG2 地区; include-91 ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 驱逐-01(s8)); (author :full-affirmative 导致-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)); (document-creation-time :overlap 包括-01(s10)); (author :neutral-affirmative 高-02(s10)); (document-creation-time :before 坚称-01(s11)) ... (22 more)
  you have, the gold does not: (document-creation-time :overlap 称为-01(s1)); (document-creation-time :before 升级-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :before 升级-01(s1)); (升级-01(s1) :after 镇压-01(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 反-01(s1)); (document-creation-time :before 截至(s2)); (截至(s2) :contained date-entity(s2)); (date-entity(s2) :overlap 不战而降-01(s2)); (不战而降-01(s2) :overlap 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :before 强大-01(s3)); (强大-01(s3) :overlap 精良-01(s3)); (精良-01(s3) :overlap 拥有-01(s3)); (author :full-affirmative 拥有-01(s3)); (military(s2) :same-entity military(s3)); (document-creation-time :before 截至(s4)); (截至(s4) :contained date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (估计-01(s4) :before 需要-01(s4)); (需要-01(s4) :overlap 流离失所-01(s4)); (流离失所-01(s4) :overlap 摧毁-01(s4)); (需要-01(s4) :overlap 援助-01(s4)); (document-creation-time :before date-entity(s4)); (author :full-affirmative 援助-01(s4)); (country(s1) :same-entity country(s4)) ... (85 more)

### Differences between run 2 and the gold

Sentence 1 (2021 年 至今 的 缅甸 内战 ， 也 称为 缅甸 春季 革命 和 人民 保卫战 ， 是 伴随 缅甸 长期 内乱 的 一场 持续 的 内战 ， 缅甸 内乱 )
  the gold has, you do not: and :ARG1 identity-91; identity-91 :ARG1 war; war; war :name name; name :op2 "内战"; 称为-01 :ARG1 war; and :op1 缅甸春季革命; 缅甸春季革命; and :op2 人民保卫战; 人民保卫战; 称为-01 :aspect state; 称为-01 :mod 也; 也; war :temporal 至今-01 ... (38 more)
  you have, the gold does not: and :op1 称为-01; 称为-01 :ARG1 内战; 内战 :place country; 内战 :temporal date-entity; 内战 :temporal 至今; 至今; and :op1 革命; 革命; 革命 :mod 春季; 春季; 革命 :place country; and :op2 保卫战; 保卫战; 保卫战 :mod 人民 ... (29 more)
Sentence 2 (截至 2024 年 2 月 ， 数千 名 士兵 不 战而降 ， 包括 该 政权 缅甸 国防军 的 六 名 将军 。)
  the gold has, you do not: 不战而降-01 :ARG0 and; and; and :op1 士兵; and :op2 have-org-role-91; have-org-role-91; have-org-role-91 :ARG1 organization; organization; organization :name name; 政权 :possessor organization; 该 :refer-person 3rd; 该 :refer-number singular; have-org-role-91 :ARG2 将军; and :mod 包括; 包括
  you have, the gold does not: 不战而降-01 :ARG0 士兵; 包括-01 :ARG0 士兵; 包括-01; 包括-01 :ARG1 将军; 将军 :part military; military; military :name name; identity-91 :ARG1 military; identity-91; identity-91 :ARG2 政权; 包括-01 :aspect state
Sentence 3 (一 群 观察家 写道 ， 缅军 的 军队 仍然 “ 强大 且 装备 精良 ” ， 拥有 “ 外部 盟友 和 经济 资源 ” 。)
  the gold has, you do not: and :op1 and; 军队 :part military; 装备 :ARG0 精良-01; and :mod 仍然; 仍然; and :op2 have-91; have-91; have-91 :ARG0 军队; have-91 :ARG1 and; and; have-91 :aspect state
  you have, the gold does not: 军队 :possessor military; 精良-01 :ARG0 装备; 军队 :part 装备; and :op3 拥有-01; 拥有-01; 拥有-01 :ARG0 军队; 拥有-01 :ARG1 and; 拥有-01 :aspect state
Sentence 4 (截至 2023 年 3 月 ， 联合国 （ UN ） 估计 ， 自 2021 年 2 月 政变 以来 ， 缅甸 有 1760 万 人 需要 人道 援助 ， 16)
  the gold has, you do not: name :op2 "UN"; 需要-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 1760万; 1760万; have-quant-91 :unit 人; 需要-01 :ARG1 援助; 援助; 援助 :mod 人道; and :op2 流离失所-01; 流离失所-01; 流离失所-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 160万 ... (13 more)
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 international-organization; international-organization; international-organization :name name; name :op1 "UN"; 需要-01 :ARG0 人; 人 :quant 17600000; 需要-01 :ARG1 援助-01; 援助-01; 援助-01 :mod 人道; 援助-01 :aspect state; 需要-01 :place country; name ... (13 more)
Sentence 5 (联合国 人道 事务 协调 厅 （ UNOCHA ） 表示 ， 已 有 4 万 多 人 逃往 孟加拉 、 印度 和 泰国 等 邻国 。)
  the gold has, you do not: name :op6 "（"; name :op7 "UNOCHA"; name :op8 "）"; 逃往-01 :ARG0 have-quant-91; have-quant-91; have-quant-91 :ARG2 4万多; 4万多; have-quant-91 :unit 人; have-quant-91 :mod 已; 已; have-quant-91 :aspect performance; 邻国 :example and
  you have, the gold does not: identity-91 :ARG1 international-organization; identity-91; identity-91 :ARG2 unocha; unocha; 逃往-01 :ARG0 人; 人 :quant 多; 多; 多 :op1 40000; include-91 :ARG2 邻国; include-91; include-91 :ARG1 and; and :op4 等; 等
Sentence 6 (政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。)
  the gold has, you do not: consecutive; consecutive :op1 联合-01; 联合-01; 联合-01 :ARG0 反对派; 联合-01 :place government-organization; government-organization :mod 周围; 开始-01 :ARG1 联合-01; 联合-01 :aspect activity; consecutive :op2 发起-01; 进攻-01 :aspect performance; 发起-01 :aspect performance; consecutive :duration temporal-quantity; 后 :op1 政变-01; 政变-01 ... (4 more)
  you have, the gold does not: 开始-01 :ARG0 反对派; 开始-01 :ARG1 and; and; and :op1 联合-03; 联合-03; 联合-03 :ARG1 反对派; 联合-03 :place 周围; 周围 :op1 government-organization; 联合-03 :aspect process; and :op2 发起-01; 进攻-01 :ARG0 反对派; 进攻-01 :aspect process; 发起-01 :aspect process; 开始-01 :temporal temporal-quantity ... (4 more)
Sentence 7 (到 2022 年 ， 反对派 控制 了 大片 但 人口 稀少 的 领土 。)
  the gold has, you do not: 领土 :mod but-91; but-91; but-91 :op1 大片; but-91 :op2 稀少-01; 稀少-01; 人口 :ARG0 稀少-01; 人口; 控制-01 :temporal 到; 到; 到 :op1 date-entity
  you have, the gold does not: 领土 :mod 大片; 领土 :mod 人口稀少; 人口稀少; 控制-01 :temporal date-entity
Sentence 8 (在 许多 村庄 和 城镇 ， 军政府 的 袭击 导致 数万 人 被 驱逐 。)
  the gold has, you do not: 导致-01; 导致-01 :ARG1 袭击-01; and :quant 许多; 导致-01 :ARG2 驱逐-01; 驱逐-01 :ARG1 have-quant-91; have-quant-91; have-quant-91 :ARG2 数万; have-quant-91 :unit 人; 导致-01 :aspect performance
  you have, the gold does not: 驱逐-01 :cause 袭击-01; 驱逐-01 :ARG1 人; 人 :quant 数万; and :mod 许多
Sentence 9 (2023 年 2 月 ， 政变 两 周年 之 际 ， 国家 行政 委员会 主席 敏昂莱 承认 失去 了 对 “ 超过 三分之一 ” 镇区 的 稳定 控制 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; organization; organization :name name; have-org-role-91 :ARG3 主席; 控制-01 :aspect performance; 政变-01 :temporal date-entity; 政变-01; 政变-01 :quant 2; 政变-01 :unit 周年; 政变-01 :mod 际; 际
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-92 :ARG3 主席; have-org-role-92 :aspect state; 失去-01 :ARG0 individual-person; 控制-01 :ARG0 individual-person; 控制-01 :aspect state; 承认-01 :temporal 周年; 周年 :quant 2; 政变 :part 周年; 政变
Sentence 10 (独立 观察员 指出 ， 实际 数字 可能 要 高 得 多 ， 330 个 镇区 中 只有 72 个 仍 在 缅军 控制 之下 ， 尽管 这些 镇区 包括 所有 )
  the gold has, you do not: and :op1 高-02; 高-02; 高-02 :ARG1 数字; 高-02 :degree 得多; 得多; 高-02 :aspect state; 高-02 :mod 要; 要; 高-02 :mod 可能; 可能; 控制-01 :ARG0 缅军; 缅军; 镇区 :mod 只有; 只有 ... (12 more)
  you have, the gold does not: and :op1 have-mod-91; have-mod-91; have-mod-91 :ARG1 数字; have-mod-91 :ARG2 高; 高; 高 :degree intensifier; have-mod-91 :aspect state; 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; include-91 :ARG1 镇区; include-91 ... (6 more)
Sentence 11 (截至 2023 年 10 月 ， 缅军 控制 了 该 国 不到 40 % 的 领土 ， 尽管 他们 坚称 自己 控制 着 该 国 330 个 乡镇 的 约 三分)
  the gold has, you do not: have-concession-91; have-concession-91 :ARG1 控制-01; 控制-01 :ARG0 缅军; 缅军; 领土 :quant 不到-01; 不到-01; 不到-01 :ARG0 percentage-entity; 该国 :possessor 领土; 该国; 该国 :refer-number singular; have-concession-91 :ARG2 坚称-01; 坚称-01 :ARG0 person; person; person :refer-person 3rd ... (10 more)
  you have, the gold does not: 控制-01 :ARG0 military; military; military :name name; name; name :op1 "缅军"; 领土 :possessor 国; 国; 国 :mod 该; 该; 领土 :quant percentage-entity; percentage-entity :mod 不到; 不到; 控制-01 :concession 坚称-01; 坚称-01 :ARG0 military ... (14 more)
Sentence 12 (2023 年 下半年 ， 钦邦 的 钦兰 国防军 占领 了 该 邦 的 大部分 地区 ， 仅 在 城市 地区 和 印缅 边境 沿线 有 少数 顽固 分子 。)
  the gold has, you do not: 钦邦 :possessor military; 钦邦; 该邦 :possessor 地区; 该邦; 该邦 :refer-number singular; 下半年 :year 2023; exist-91 :ARG1 分子; exist-91 :place and; and :op1 城市; 城市 :mod 地区; and :op2 边境; 边境 :mod 沿线; country-region :possessor 边境; country-region ... (4 more)
  you have, the gold does not: military :place province; province; province :name name; name :op1 "钦邦"; province :part 地区; date-entity :part 下半年; date-entity; date-entity :year 2023; exist-91 :ARG1 and; and :op1 地区; 地区 :mod 城市; and :op2 沿线; 边境 :part 沿线; 边境 :mod 印缅 ... (2 more)
Sentence 13 (2023 年 10 月 ， 缅军 开始 面临 人力 问题 ， 开小差 和 士气 低落 的 情况 极为 普遍 ， 恰逢 人民 防卫军 （ PDF ） 和 三兄弟 )
  the gold has, you do not: and :op1 and; and :op1 面临-01; 面临-01 :temporal date-entity; and :op2 普遍-01; 普遍-01; 普遍-01 :degree 极为; 极为; 情况 :ARG0 普遍-01; 情况 :mod and; and :op2 低落-01; 低落-01; 低落-01 :ARG0 士气; 普遍-01 :aspect state; and :temporal 恰逢 ... (22 more)
  you have, the gold does not: and :op1 开始-01; 开始-01 :ARG0 military; 开始-01 :temporal date-entity; and :op2 have-mod-91; have-mod-91; have-mod-91 :ARG1 情况; identity-91 :ARG1 情况; identity-91 :ARG2 and; 开小差-00 :aspect habitual; and :op2 低-01; 低-01; 低-01 :ARG0 士气; 低-01 :aspect state; have-mod-91 :ARG2 普遍 ... (29 more)
Sentence 14 (2023 年 10 月 和 11 月 发生 了 一系列 反攻 ， 包括 围困 州 首府 垒固 的 1111 行动 ， 以及 反 军政府 部队 在 若开 邦 和 )
  the gold has, you do not: 反攻 :place and; and :op1 military; military; military :name name; name :op1 "若开"; name :op2 "邦"; and :op2 state; state; state :name name; name :op1 "钦"; name :op2 "邦"; have-example-91 :ARG1 反攻; have-example-91; have-example-91 :ARG2 and ... (20 more)
  you have, the gold does not: 包括-01 :ARG0 反攻; 包括-01; 包括-01 :ARG1 and; and :op1 event; event; event :name name; 围困-01 :ARG0 event; 围困-01; 围困-01 :ARG1 city; identity-91 :ARG1 city; identity-91; identity-91 :ARG2 首府; 首府 :mod 州; 州 ... (27 more)
Sentence 15 (起自 1027 行动 的 攻势 之下 ， 反 军政府 武装 于 2023 年 11 月 上旬 夺取 了 实皆 地区 县级 城镇 高林 （ 后 被 军政府 部队 )
  the gold has, you do not: 夺取-01 :ARG0 military; military; military :name name; name :op1 "反"; name :op2 "军政府"; name :op3 "武装"; 夺取-01 :ARG1 城镇; 城镇 :name name; 城镇 :place 地区; 地区; 地区 :name 实皆; 实皆; 城镇 :level 县级; 收复-01 :ARG1 城镇 ... (20 more)
  you have, the gold does not: 夺取-01 :ARG0 武装; 武装; 武装 :mod 反; 反; 反 :op1 军政府; 军政府; 夺取-01 :ARG1 city; city; city :name name; local-region :part city; local-region; local-region :name name; name :op1 "实皆"; name :op2 "地区" ... (30 more)
Sentence 16 (1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。)
  the gold has, you do not: consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG1 war; war; war :name name; 进行-01 :aspect activity; 继续-01 :ARG1 进行-01; 进行-01 :temporal 后; 后 :place 掸邦; 掸邦; 掸邦 :part 北部; consecutive :op2 落入-01; 地区 :example county ... (8 more)
  you have, the gold does not: and; and :op1 继续-01; 继续-01 :ARG1 event; event; event :name name; 继续-01 :temporal 后; 停火-01 :place 北部; state :part 北部; state; state :name name; name :op1 "掸邦"; 继续-01 :aspect activity; and :op2 落入-01; include-91 :ARG2 地区 ... (18 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 政变-01(s1)); (政变-01(s1) :after 镇压-01(s1)); (author :full-affirmative 也(s1)); (author :full-affirmative 抗议(s1)); (author :full-affirmative 升级-02(s1)); (author :full-affirmative 政变-01(s1)); (author :full-affirmative 持续-01(s1)); (document-creation-time :overlap 不战而降-01(s2)); (author :full-negative 不战而降-01(s2)); (document-creation-time :overlap 强大-01(s3)); (document-creation-time :overlap 精良-01(s3)); (document-creation-time :before 估计-01(s4)); (document-creation-time :before 需要-01(s4)); (document-creation-time :before 流离失所-01(s4)); (document-creation-time :before 摧毁-01(s4)); (author :full-affirmative 流离失所-01(s4)); (document-creation-time :before 逃往-01(s5)); (document-creation-time :before 控制-01(s7)); (document-creation-time :before 导致-01(s8)); (document-creation-time :before 驱逐-01(s8)); (袭击-01(s8) :after 驱逐-01(s8)); (author :full-affirmative 导致-01(s8)); (军政府(s8) :same-entity 军政府(s6)); (document-creation-time :before 承认-01(s9)); (document-creation-time :before 失去-01(s9)); (开始-01(s6) :before 政变-01(s9)); (document-creation-time :overlap 高-02(s10)) ... (26 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :depends-on 至今(s1)); (document-creation-time :before 称为-01(s1)); (称为-01(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap 伴随-01(s1)); (称为-01(s1) :overlap 升级-01(s1)); (升级-01(s1) :before 镇压-01(s1)); (镇压-01(s1) :before 抗议-01(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 升级-01(s1)); (author :full-affirmative 抗议-01(s1)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 不战而降-01(s2)); (不战而降-01(s2) :overlap 包括-01(s2)); (author :full-affirmative 包括-01(s2)); (写道-01(s3) :before 强大-01(s3)); (写道-01(s3) :before 精良-01(s3)); (写道-01(s3) :before 拥有-01(s3)); (author :full-affirmative 拥有-01(s3)); (military(s2) :same-entity military(s3)); (document-creation-time :before date-entity(s4)); (document-creation-time :before date-entity(s4)); (date-entity(s4) :overlap 估计-01(s4)); (估计-01(s4) :overlap 需要-01(s4)); (估计-01(s4) :overlap 流离失所-00(s4)); (估计-01(s4) :overlap 摧毁-01(s4)); (需要-01(s4) :overlap 援助-01(s4)) ... (78 more)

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
