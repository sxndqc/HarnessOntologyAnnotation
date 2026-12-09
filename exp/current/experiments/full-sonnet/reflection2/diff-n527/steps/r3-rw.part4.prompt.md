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

- These notes come from Chinese (zh) text. The topics so far:
  - news: the Manchester Arena bombing, the 2024 花莲 earthquake, the Pope allowing blessings of same-sex couples, schools forcing uniforms during a cold wave, the launch of Apple Vision Pro, the 香港/深圳 rainstorm (黑雨, 极端情况), a Wikinews feature on 彩礼 bride prices, a Wikinews interview with a student retaking the DSE exam;
  - wiki entries: a tabloid newspaper and its rumours, a video game, the US 3 美元 金币 coin, the 缅甸 civil war;
  - biographies, TV shows and stations, a TV episode, reality-show season summaries (天桥 骄子), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure, and do not swap in a verb that is not written.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence. Never write `multi-sentence` or a second graph.
    - Join the clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91` or `:cause`.
    - When a line has a 。 inside it, group the clauses by part: the top `and` gets one child per part, and each part with several clauses is its own `and`. Do not write a flat `and` with op1…op6. The gold wrote the top children as `:snt1`/`:snt2` (twice) or `:op1`/`:op2`.
  - **Define every variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:range` outside an ordinal-entity, `:time` outside a date-entity, `:participant`.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `or-91`, `range-entity`, `degree-entity`, `有-03`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital` or `城市` as an entity type.
    - A village (和平 村) → `human-settlement`. A hospital → `facility`. A street → `road`.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write numbers in digits: 697 万 → `6970000`; 1,155 → `1155`. Exception: when 万元 is written, it stays the unit: 5.6 万元 → `:quant 5.6 :unit (万元)`.
    - Fractions written in words stay word nodes: `(千分之二)`, `(三分之一 :mod (超过))`. Never turn them into a percentage-entity.
    - Latin letters used as a plain concept are written in lowercase: `(3d)`, `(unrwa)`, `(4k)`, `(ml)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(度)`. Copy symbols as written: `°C`.
    - Exception: an English gloss in brackets after a term → identity-91 to a lowercase hyphenated concept (three-dollar-piece), or to a second named entity for a book title or a person's name in Latin letters.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → two `:mod`. 贞孝节烈 牌坊 → one `:mod`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - Never glue tokens together: not 收费电视 from 收费 电视, not 立法委员 from 立法 委员 (→ `(委员 :mod (立法))`), not 维生流水线 from 维生 流水线, not 自古以来 from 自古 以来 (→ `(以来 :op1 (自古))`), not 近年来 from 近年 来.
      - Exceptions in the gold: 总括而言, 袭击案, 一行人, 名侦探, 生命条, 岛上, 每小时 (from 每 小时), 副司长.
    - Never split a single token: 各区, 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者 and 两年 后 → `(后 :op1 (两年))`.
      - Exceptions in the gold: 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 多地 → `(地 :mod (多))`; 反恐 → `(反-01 :ARG1 (恐))`; 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of …)`; 所在地 → `(地 :ARG1-of (所在-01 …))`.
  - A named person is `individual-person` or `person`; both are accepted. Bare `person` is used for 我们/我/你/您/他们.
  - **Never add a year, a month or other information that is not written, even when the year of the article is obvious.** A run added `:year 2023 :month 9` to 7 日 again.
    - 12 月 18 日 → `(date-entity :month 12 :day 18)`, with no `:year`. 7 日 → `:day 7` only.
    - Only 同年/次年 + month get the year filled in.
    - A holiday is a named `festival`.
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
  - `neutral-affirmative`, with no 可能 node:
    - epistemic 可能 (it is possible that);
    - 似乎 (多区 水浸 似乎 和 排洪 没有 直接 关系 → neutral-affirmative on the exist-91);
    - the content of 怀疑.
  - 不太 + verb → `partial-negative` with no polarity.
  - **无法/难以 + verb → `:polarity -` on the verb and `full-negative`** (two golds).
- **`:quote` depends on the genre.**
  - Only in the Manchester incident news did the gold put `:quote <reporting verb>` on the content events.
  - In tabloid retellings, `:quote` points to the speech verb (报导-01, 称-02), never to 引用-01.
  - Elsewhere: no `:quote`. The content is the ARG1 of the reporting verb.
- **Coreference: keep it minimal unless the document is a narrative about one referent. The runs keep over-chaining.**
  - News and encyclopedia documents had 0–5 coref triples in the gold, against 13–32 in the runs: the HK rain news had 2, the Myanmar wiki 5, the earthquake news 0, the Pope news 0, the school-uniform news 4.
    - Link only pronouns and anaphors (他, 其, 它, 他们, 自己, 当地, 该国, 二人) to their referent, plus at most one or two other links.
    - Do NOT chain:
      - repeated proper names (香港 … 香港, 深圳 …, 缅军 …, 1027 行动 …, 方济各 …, 梵蒂冈 …);
      - repeated common nouns (暴雨, 政府, 政变, 军政府, 学生, 学校, 校服);
      - repeated events (启动 极端情况 …, 排洪 …).
  - Heavy chaining only in long narrative documents built around one referent: a TV station, an archway, a biography, a season summary, a plot summary, a video game, and the Manchester news.
    - There, chain the main entity in almost every sentence (该台, 本季, 这集, 此 游戏, 其, 他).
    - Plot summary: chain the characters and their pronouns.
    - Video game: 他们 → `:subset-of 一行人`.
  - Never link a node to itself and never link two nodes inside one sentence (use the same variable). Never link name nodes or modifiers, and never link an event to an entity.
  - **A 这/此 that refers back to a clause of the same sentence is that clause's event variable, not `thing`.** 神父 将 被 允许 … 祝福 ， 这 对 X 具有 重要 意义 → `(允许-01 … :ARG0-of (具有-01 :ARG1 (意义 …) :affectee X))`.
- **Times and dates:**
  - **Clock times go inside a date-entity, on the 24-hour clock.** The gold wrote two forms:
    - `h7m58s9`, `h11m45`, `h23m30` (earlier news);
    - `23h44m`, `00h15m`, `05h30m`, `23h00m` (the HK rain news).
    - 当晚 11 : 30 → 23:30.
    - Weekday and day in the same date-entity: `(date-entity :weekday (星期六) :time …)`; `(date-entity :day (当晚) :time …)`.
    - Without a clock time: 当晚 alone → `:temporal (当晚)`; 第二天 早上 → `:temporal (第二天 :temporal (早上))`.
    - 上午/清晨/早上 with a clock time → `:dayperiod`. 七时 许 → `:time (许 :op1 07h00m)`.
  - **Two times after 分别 为: N 则 警报 ， 分别 为 T1 及 T2 → `:temporal (and (date-entity …) (date-entity …))` on the event.** Not identity-91 on the noun.
  - **X 期间 → `:temporal (期间 :op1 X)`**; never drop 期间.
  - Historical periods → `:era`. 当地 时间 → `:timezone (时间 :mod (当地))`.
  - 事发 → 事发-01; 事发 时 → `:temporal (事发-01)`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 目前, 之后, 其后, 次年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 事先.
  - X 后 → `(后 :op1 X)`; X 前/之前/前夕 the same. 截至 date → `(截至 :op1 date)`. 自 X 以来 → `(以来 :op1 X)`. 到 2022 年 → `(到 :op1 date)`.
  - **随着 X ， Y → Y is the root, with `:temporal (随着 :op1 X)`**; never an `and` of X and Y.
  - 在 X 时 / X 时 → `:temporal X`, with no 时 node. 在 暴雨 中 → `:temporal (暴雨)`, not `:place`.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`. Never write `between` for a clock span.
  - A duration written as a number token and a unit token → temporal-quantity. Ages → `:age (temporal-quantity …)`.
  - Frequency: N 次 on one event → `:frequency N`.
  - **N 年 一 遇 (once in N years) → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`.** The interval is ARG3, never ARG2. 每年 → `:frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年)))`.
  - Ordinals: 第三次 → `(ordinal-entity :value 3 :unit (次))`; 首次/首个 → value 1; 首批 → `:unit (批 :ord (首))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.** Use `-00` only when the lookup says "Not in PropBank" or the gold list below gives `-00`.
  - The runs wrote 半倒-00, 留置-00 and 排洪-00 without looking them up. All three have `-01` entries.
  - **Never replace the written verb**:
    - 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`, not 跌-01.
    - 成 → 成-01; 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01.
  - Recorded senses:
    - **表示 (says) → 表示-01** (ARG2 the hearer). 表示-02 means "X shows/means Y"; never use it for speech.
    - **认为 + clause → 认为-01.** 认为-02 only for "regard X as Y".
    - **形容 X (为/是) Y → 形容-03 (ARG1 X, ARG2 Y)**; 形容-01 with ARG2 also occurred.
    - Rain and water:
      - 降 暴雨 → `(降-01 :ARG1 (暴雨) :aspect state)`; 下 暴雨 → `(下-05 :ARG0 (暴雨))`.
      - 排洪-01.
      - 浸泡-01: ARG1 the thing soaked, ARG2 the liquid (洪水 浸泡 著 电梯 → ARG1 电梯, ARG2 洪水).
      - 水浸 → `(浸-01 :ARG2 (水) :aspect process)`.
    - 提早 N → `(提早-01 :ARG2 N)`. 联络 X 作 准备 → `(联络-01 :ARG2 (准备-02))`.
    - 致力于-01, 不治身亡-01, 长达-01, 印有-01, 刻有-01 (ARG1 the object, ARG2 what is carved, `:place (正面)`), 予以-01, 遭到-01, 用于-01, 用作-01, 简称-01, 离-02, 运-02, 作为-02.
    - 位于 as a relative → `(Y :ARG0-of (位于-01 :ARG1 place))`. 位于 as a main clause → `(have-place-91 :ARG1 entity :ARG2 place)`.
    - 设-01, 设在-01, 售-01, 售出-01, 放上-01, 调往-01, 无意-01, 搭载-01, 配有-01, 隔-01 (一 河 之 隔 的 深圳 → `(深圳 :ARG0-of (隔-01 :ARG1 (河 :quant 1)))`), 高-02 (ARG1), 联合-01 (ARG0), 升级-02.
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
  - **Event nouns that have an entry are events:** 政变-01, 服务-01, 空袭, 袭击, 行动, 裁决, 调查, 改革, 声明-01 (as a verb), 哀悼, 庇护, 计划.
    - These stayed plain nouns: 人道 援助, 体检, 政审, 通知 (下达 通知, 接获 X 通知 → `(通知 :source X)`), 提醒 (发出 提醒), 评价, 指令, 指引, 证词, 授权, 决定 (做出 决定), 声明 (新 声明), 考究, 关注, 发言 (其 发言), 言论, 冲突 (爆发 冲突), 反攻, 攻势.
    - **A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.**
  - Light verb 进行 + an event noun → the noun is the predicate. 做出 决定 → `(决定-01 …)`. But in the HK gold, 作 and 作出 stayed verbs: 作 弹性 工作 安排 → `(作-01 :ARG1 (安排-01 …))`; 作出 要求 → `(作出-01 :ARG1 (要求-02))`.
  - Progressive 正/正在 → no node; `:aspect activity`.
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01 …). Idioms used as attributes → `:mod`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01.
- **开始/继续 + verb → the verb is the head and the aspectual verb hangs under it**: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))` (three golds). In one gold 开始 排洪 was just `(排洪-01 :aspect activity)`.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`. **有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`.**
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument`. 使用 N 港元 搭建 → `(搭建-01 :manner (使用-01 :ARG1 (monetary-quantity …)))`.
  - **发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`.** 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - **面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`** (`:condition` also occurred). 面对-01 gets no ARG0.
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站). A company name includes 游戏/集团. A named war or operation → war: `(war :name "缅甸" "内战")`, `(war :name "1027" "行动")`.
  - **An abbreviation in brackets goes into the same name, not into identity-91**:
    - 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`;
    - UNOCHA → ops "…" "厅" "（" "UNOCHA" "）";
    - 人民 防卫军 （ PDF ） → ops "人民" "防卫军" "PDF".
  - Quotation marks are not ops. Book-title marks 《 》: drop them, except in the tabloid newspaper text, in news (《 纽约时报 》) and in game titles.
  - A title after a surname is part of the name (三井 镇长).
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局), and so is one with its sub-body.
  - **Places inside places nest with `:part-of`**: `(city "列治文" :part-of (province "卑诗省"))`. The earthquake gold also wrote a run of place tokens as one name ("花莲" "县" "秀林" "乡" "和平" "村"); both are accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`.
  - A quoted term for a command is not a name.
- **Entity types:**
  - Languages → language. Companies → company. Channels and programs → broadcast-program. Shows, series, episodes and tours → show.
  - News media → newspaper. Facebook/Twitter → cultural-artifact. 维基百科 → organization. 天文台 → `(organization :name "天文台")`.
  - 联合国 agencies → international-organization. Universities → university. 美术馆 → museum.
  - 梵蒂冈 → country. 天主教 / 罗马 天主教会 → religious-organization. 台湾 → country-region. 全 台 → `(region "全" "台")`. 加沙 → local-region. 欧洲 → continent.
  - Armed forces (缅军, 国防军, 若开军) → military or armed-organization. 纳粹 → political-party. A named war → war. A named earthquake (恒春 地震) → earthquake. Elections and exams → event.
  - Government bodies (国会, 政府, 铸币局, 教育局 with a city name, 气象署, 港府) → government-organization. A plain 当局, 政府, 教育 部门 or 教育局 stays a word node (`(教育局 :place (city "广州"))`).
  - X 籍 (party membership) → `(political-party …)` as a modifier, not `nationality`.
- **Persons, roles, pronouns:**
  - An office: `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. -91 is also accepted (the last two golds used it). 教宗 → `:ARG3 (教宗)` with no ARG2.
  - Kinship → `have-rel-role-92 :ARG2 Y :ARG3 (妻子)`. Professional apposition → `have-role-91 :ARG3`; other appositions → identity-91.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`. 他们 → plural. 我们 → 1st plural.
    - **咱/咱们 → `(person :refer-person incl :refer-number plural)`.**
    - Non-human 它/此/这 → thing, or the clause variable.
    - A pronoun whose referent is in the same sentence is that referent's variable.
  - An omitted subject → no node. 两人 → `(人 :quant 2)`. X 等 人 → `:example (and X (等))`. "X 之一" → include-91.
  - **An indefinite 多少/什么/任何 that is not a question stays a word node** (每个 人 捐 多少 → `:ARG1 (多少)`). `umr-unknown` only in real questions; 为何 → `(umr-unknown :ARG2-of (have-reason-91 :ARG1 event))`.
  - Agent nouns: keep single tokens whole (工作者, 考生, 网民, 返校生). Split two-token phrases (同性恋 者 → `(者 :mod (同性恋))`) and 死者, 读者, 袭击者, 受害者, 负责人.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 每队, 时装周, 坏事, 首款, 返校生, 邻国, 剧中, 黑帮, 俯视图, 婚后, 陋习.
  - Subject-field modifiers → `:mod` (教育 专家 → `(专家 :mod (教育))`). Subject matter (庆典 活动, 管乐 大赛) → `:topic`.
  - Stative adjectives with an entry are events: 奇怪-01, 不同-01, 严重-01, 大-01, 著名-01, 众多-01, 异常-01 (ARG1), 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01.
    - Words with no entry as predicates → have-mod-91.
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 罕见 寒潮).
  - **Degree words: write the word as a node.** 极为 普遍 → `(普遍-01 :degree (极为))`; 高 得 多 → `:degree (得多)`; 非常 非常 大 → `(雨势 :ARG1-of (have-degree-92 :ARG2 (非常)))`; 很 低 → `:mod (很)`. `:degree intensifier` occurred in earlier golds, but the last two golds wrote the word.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`; 新高 → `:ARG2 (高) :ARG3 (新)`. 最低 温 → `(温 :mod (低 :degree (最)))` also occurred.
  - 超过/不到 + a quantity: the gold wrote `(超过-01 :ARG1 (temporal-quantity …))` and `(不到-01 :ARG0 (percentage-entity …))` as the duration or quant. `:mod (超过)` on the number also occurred.
- **Reported speech:**
  - The content is the ARG1 of the reporting verb. 对/向 X 表示 → `:ARG2 X`.
  - X 引用 报导 → `(引用-01 :ARG1 (报导-01 :ARG1 content))`.
  - 据 X 报告/显示 → that verb is the root. 据/根据 X with no verb → `:source X`.
  - 是否 X → truth-value. A question word → umr-unknown.
- **Discourse connectives:**
  - 因为/由于 X ，所以 Y → `(have-cause-91 :ARG1 Y :ARG2 X)`, and so does **因 X 而 Y**.
  - **因/因为 X with no 所以 or 而 → `(Y :cause X)`**, not have-reason-91. A clause-final 所以 Y after reasons → `have-reason-91`.
  - **Keep 导致/造成 as the root verb**: A 导致 B → `(导致-01 cause result)`, never `:cause-of`. The gold numbered them ARG1 = cause and ARG2 = result.
  - 受 X 影响 → `:cause (影响-01 :ARG0 X)`. "X 受 Y 影响 而 Z" → `(Z :cause (影响-01 :ARG0 Y))`.
  - Consequences listed right after an event (启动 极端情况 ， 学校 停课 ， 上班族 无需 上班; 遭遇 水浸 ， 人 被 困 ， 列车 停驶) → `(event :cause-of (and …))` (two cases in one gold).
  - 因此 → have-reason-91, or `:reason (thing)` when the cause is in the previous sentence.
  - **but-91: the clause after 但/然而/不过 is `:ARG2`.**
    - **A sentence-initial 不过/但/然而 → `(but-91 :ARG2 whole-sentence)`**, with no ARG1 (the Pope gold kept it).
    - **"A ， 但 B" inside one sentence → `(but-91 :ARG1 A :ARG2 B)`. Never leave out ARG1 there**; both runs did.
    - 虽然 X ，但 Y → but-91.
    - 大片 但 人口 稀少 的 领土 → `(领土 :mod (but-91 :op1 (大片) :op2 (稀少-01 …)))`.
  - 尽管 X (after the main clause) → `(have-concession-91 :ARG1 main :ARG2 X)` or `:concession X`.
  - **Two clauses about different subjects that contrast → `contrast-91`**, including inside reported content: 婚姻 只能 是 … ， 而 祝福 仪式 不 应 …; 教会 教导 A "不是 罪" ， 但 B 却 是 → `(教导-01 :ARG2 (contrast-91 :ARG1 … :ARG2 …))`. Drop 则/却.
  - A plain linking 而 → `and`. 而是/而非 → `and-but`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`.
  - Purpose 为/为了/以 X → `:purpose`.
  - 除了 X 外 / X 外 的 Y → `:subtraction X`.
  - **例如/如 at the start of a sentence → `(have-example-91 :ARG2 clause)`**, with no ARG1 implicit-predicate.
  - **…，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))`** or `(whole :example …)`. Not 包括-01 and not include-91.
    - X 等 Y → `(Y :example X)`; `:example (and … (等))` and include-91 also occurred.
  - 此外/另外/同时 at the start of a sentence → usually dropped.
  - `consecutive` only for marked sequences (随后/然后/之后/于是), plot narration, and obvious sequences (受伤 送院; 联合 … 发起 进攻). Otherwise use `and`.
  - Between nouns: 和/及/、 → `and`; 或 → `or`.
- **Adverbs:**
  - Usually drop 并, 则, 也, 亦, 还, 就, 便, 终于. 都, 又 and 已 were kept as `:mod` in the last two golds.
  - Keep 曾, 同样, 甚至, 却, 只/只能/只有/仅, 均, **仍然/仍**, 一度, 全面 and 本人 as `:mod (word)`.
  - Time words → `:temporal` (最终, 后来, 当时, 一直, 随后, 后续, 近期, 事先, 过去).
  - Manner words → `:manner` (亲自, 公开, 逐步, 直接, 重新, 及时, 适度, 强制, 一并, 正面, 稳定).
  - Frequency words (经常, 通常, 每天, 多次) → `:frequency` (`:mod` also occurred).
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)`. With an event noun or an abstract thing → drop the 中/上.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A part of a place or object (香港 各区, 黄大仙 站 的 大堂, 港铁 站点, 火车站 出入口, 缅军 的 军队) → the gold mostly wrote `(part :part whole)`, e.g. `(各区 :part (city "香港"))`. 掸邦 北部 → `(掸邦 :part (北部))` also occurred.
  - 有 with a part of an object as its place → have-91 with `:place`.
  - Moving to a place → `:goal`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是 → identity-91 with `:polarity -`.
    - "X 是 由 A 设计 的 Y" → the verb is the root.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)` on the product.
  - **有/拥有 with an owner → have-91 (ARG0/ARG1 as in the gold: `(have-91 :ARG0 军队 :ARG1 (and 盟友 资源))`), never exist-91 and never 有-03 or 拥有-01.**
  - exist-91 for:
    - a bare place with something in it: 在 X 有 少数 分子 → `(exist-91 :ARG1 (分子 …) :place X)`;
    - **"A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`**.
  - 有 学校/有 学生 (some) → `(学校 :quant (有))`, with no have/exist node.
  - Passive 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)` with no 遭 node.
- **Quantities:** `:quant` and `:unit` go on the counted noun. 7 名 工作者 → `(工作者 :quant 7 :unit (名))`; 158.1 毫米 的 雨量 → `(雨量 :quant 158.1 :unit (毫米))`.
  - 约 N → `(约 :op1 N)`; N 以上 → `(以上 :op1 N)`.
  - Earthquake magnitudes → `(seismic-quantity :quant 7.2 …)`. Percentages → percentage-entity. Temperatures → temperature-quantity.
  - 部分/许多/所有/多家/大部分 → `:mod` or `:quant`. 许多 村庄 和 城镇 → one `:quant (许多)` on the `and`.
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`.
  - 让/使/令 + person + verb → `(让-02/令-01 :ARG0 :ARG1 person :ARG2 verb)`.
  - Negation 不/未/没/无需 → `:polarity -`.
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`.
- **Demonstratives and possession:**
  - 此/这/该/这种 X → `(X :mod (word))`.
  - X 的 Y → `(Y :possessor X)`. The HK and Myanmar golds wrote it inverted, `(Y :possessor-of X)` (香港 的 雨势, 该 国 的 领土, 军政府 阵地).
  - Members → `:part`. Body parts → `:part-of`.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`.
  - Ongoing → `activity`.
  - States, identity, have-91/exist-91, 须-01, 认为, 教导 (as a doctrine), holding a post → `state`.
    - Scene descriptions with 着/著 (洪水 浸泡 著 电梯, 漂浮 着 杂物), 降 暴雨, 维持, 被 困, and statements of results (停驶) are also `state`.
  - Customary acts, policies and rules → `habitual`.
  - Attempts → `endeavor` (or `habitual` with 一直); the attempted, planned or future event → `process` or `performance`.
  - 水浸, 倾泻 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :contained X)`.
  - Generic or permanent states (五百年 一 遇, 位于, 一 河 之 隔) → `(present-reference :overlap X)`. States still true now (军队 仍然 强大, 实际 数字 更 高) → `(document-creation-time :overlap X)`.
  - News and encyclopedias: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it. In the war wiki the gold simply put almost every event under `(document-creation-time :before X)`. Plot summaries: chain the main events of successive sentences.
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`.
    - A `:temporal` event → `(X :contained main)`.
    - A purpose → `(main :overlap sub)`.
    - Reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 4. The current notes already hold what you wrote from the earlier parts.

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

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / 案
        :mod (s1y / 遇袭-00
            :ARG1 (s1c / 车队
                :possessor (s1o / organization
                    :name (s1n / name :op1 "世界" :op2 "中央" :op3 "厨房")
                    :ARG1-of (s1j / identity-91
                        :ARG2 (s1k / 组织
                            :mod (s1m / 人道主义))
                        :aspect state)))
            :place (s1g / local-region
                :name (s1gn / name :op1 "加沙"))
            :aspect performance))
    :ARG2 (s1e / 空袭-01
        :ARG0 (s1f / armed-organization
            :name (s1fn / name :op1 "以色列" :op2 "国防军"))
        :ARG1 s1c
        :frequency 3
        :manner (s1q / 连续)
        :instrument (s1w / 无人机)
        :temporal (s1d / date-entity :year 2024 :month 4 :day 1 :dayperiod (s1dp / 晚))
        :temporal (s1p / 提供-01
            :ARG0 s1c
            :ARG1 (s1h / 援助-01
                :mod (s1r / 人道)
                :ARG1 (s1l / 粮食))
            :place (s1cy / city
                :name (s1cn / name :op1 "代尔拜莱赫")
                :part-of (s1z / 中部
                    :part-of (s1g2 / local-region
                        :name (s1g2n / name :op1 "加沙" :op2 "地带"))))
            :aspect activity)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2r / 袭击-01
    :mod (s2t / 这场)
    :cause-of (s2s / 身亡-01
        :ARG0 (s2w / 工作者
            :quant 7
            :unit (s2u / 名)
            :mod (s2m / 人道)
            :part (s2c / 车队))
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 宣布-01
        :ARG0 (s3o / organization
            :name (s3n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3p / 暂停-01
            :ARG0 s3o
            :ARG1 (s3h / 行动-01
                :ARG0 s3o
                :mod (s3m / 人道)
                :topic (s3a1 / 援助-01)
                :place (s3g / local-region
                    :name (s3gn / name :op1 "加沙" :op2 "地带"))
                :aspect activity)
            :quote s3x
            :aspect performance)
        :temporal (s3b / 后
            :op1 (s3f / 发生-01
                :ARG1 (s3e / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3z / 指出-01
        :ARG0 s3o
        :ARG1 (s3q / 饶恕-01
            :ARG1 (s3v / 行为
                :mod (s3d / and
                    :op1 (s3w / 作为-02
                        :ARG0 (s3l1 / 粮食)
                        :ARG1 (s3l2 / 武器
                            :mod (s3l3 / 战争))
                        :aspect performance)
                    :op2 (s3r / 袭击-01
                        :ARG1 (s3y / 援助者
                            :mod (s3y2 / 人道))
                        :aspect performance)))
            :polarity -
            :quote s3z
            :aspect state)
        :aspect performance)
    :op3 (s3t / 表示-02
        :ARG0 (s3l / 领袖
            :part (s3k0 / 国
                :mod (s3w0 / 世界)
                :mod (s3c0 / 各)))
        :ARG1 (s3k / 震惊-01
            :ARG0 s3l
            :aspect state)
        :aspect performance)
    :op4 (s3c / 谴责-01
        :ARG0 s3l
        :ARG1 (s3e2 / 空袭-01
            :aspect performance)
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4a / and
        :op1 (s4c / 承认-01
            :ARG0 (s4i / country
                :name (s4in / name :op1 "以色列"))
            :ARG1 (s4r / 责任)
            :temporal (s4l / 立刻)
            :aspect performance)
        :op2 (s4d / 道歉-01
            :ARG0 s4i
            :aspect performance))
    :ARG2 (s4k / 坚持-01
        :ARG0 s4i
        :ARG1 (s4s / identity-91
            :ARG1 (s4e / 空袭-01
                :mod (s4t / 这次)
                :aspect performance)
            :ARG2 (s4y / 意外
                :mod (s4u / 不幸))
            :reason (s4o / 以为-01
                :ARG0 s4i
                :manner (s4w / 误)
                :ARG1 (s4m / 混-03
                    :ARG0 (s4p / 成员
                        :mod (s4q / 武装)
                        :ARG1-of (s4z / have-org-role-92
                            :ARG2 (s4h / armed-organization
                                :name (s4hn / name :op1 "哈马斯"))))
                    :place (s4v / 车队)
                    :aspect performance)
                :aspect state)
            :aspect state)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5f / 发动-01
        :ARG0 (s5h / armed-organization
            :name (s5hn / name :op1 "哈马斯"))
        :ARG1 (s5o / event
            :name (s5on / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5d / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5y / 予以-01
        :ARG0 (s5i / 方面
            :mod (s5j / country
                :name (s5jn / name :op1 "以色列")))
        :ARG1 (s5r / 反击-01
            :ARG0 s5i
            :ARG1 s5f
            :aspect performance)
        :aspect performance)
    :op3 (s5w / 宣战-01
        :ARG0 s5i
        :ARG1 s5h
        :aspect performance)
    :op4 (s5b / 爆发-01
        :ARG1 (s5z / war
            :name (s5zn / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6m / 面临-01
    :ARG0 (s6g / local-region
        :name (s6gn / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6f / 饥荒
        :mod (s6a / 大)
        :mod (s6r / 人为))
    :temporal (s6t / 后
        :op1 (s6c / 此))
    :cause (s6u / 缘故
        :ARG2-of (s6i / include-91
            :ARG1 (s6e / and
                :op1 (s6b / 封锁-01
                    :ARG0 (s6j / country
                        :name (s6jn / name :op1 "以色列"))
                    :ARG1 s6g
                    :aspect activity)
                :op2 (s6d / 等))
            :aspect state))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7y / 身亡-01
    :ARG0 (s7p / 人员
        :quant 173
        :unit (s7u / 名)
        :ARG0-of (s7w / 工作-01
            :aspect habitual)
        :part (s7o / international-organization
            :name (s7n / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG1-of (s7s / 简称-01
                :ARG2 (s7a / unrwa)
                :aspect state)
            :ARG0-of (s7t / 提供-01
                :ARG1 (s7h / 援助-01
                    :mod (s7m / 人道主义))
                :ARG2 (s7q / 平民
                    :place (s7g / local-region
                        :name (s7gn / name :op1 "加沙")))
                :aspect habitual)))
    :temporal (s7x / 行动-01
        :aspect activity)
    :temporal (s7d / date-entity :year 2024 :month 4 :day 2)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8t / 通过-01
    :ARG0 (s8j / 法官
        :ARG3-of (s8h / have-org-role-92
            :ARG2 (s8o / international-organization
                :name (s8on / name :op1 "联合国" :op2 "国际法院")))
        :ARG0-of (s8s / 审理-01
            :ARG1 (s8z / 诉-00
                :ARG0 (s8a / country
                    :name (s8an / name :op1 "南非"))
                :ARG1 (s8i / country
                    :name (s8in / name :op1 "以色列"))
                :ARG2 (s8f / 犯下-01
                    :ARG0 s8i
                    :ARG1 (s8k / 罪
                        :mod (s8l / 灭绝
                            :mod (s8m / 种族)))
                    :aspect performance)
                :aspect performance)
            :aspect performance))
    :manner (s8y / 一致)
    :ARG1 (s8r / 裁决-01
        :mod (s8p / 临时)
        :ARG0 s8j
        :ARG0-of (s8q / 要求-01
            :ARG1 s8i
            :ARG2 (s8c / and
                :op1 (s8g1 / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8n / 进入-01
                        :ARG1 (s8w / 物资
                            :mod (s8v / 救援))
                        :ARG2 (s8g / local-region
                            :name (s8gn / name :op1 "加沙"))
                        :manner (s8x / 阻碍-01
                            :polarity -
                            :ARG2 s8w
                            :mod (s8aa / 任何)
                            :aspect process)
                        :aspect process)
                    :aspect performance)
                :op2 (s8g2 / 保证-01
                    :ARG0 s8i
                    :ARG1 (s8gg / 供应-01
                        :ARG1 (s8sw / 水电
                            :mod (s8sx / 所需
                                :mod (s8sy / 生活
                                    :mod (s8sz / 基本))))
                        :place (s8gz / local-region
                            :name (s8gzn / name :op1 "加沙" :op2 "地带"))
                        :aspect process)
                    :aspect performance)
                :op3 (s8h2 / 展开-01
                    :ARG0 s8i
                    :ARG1 (s8jy / 救援-01
                        :mod (s8jm / 人道主义)
                        :aspect process)
                    :aspect process))
            :aspect performance)
        :aspect performance)
    :temporal (s8d / temporal-quantity
        :quant 3
        :unit (s8u / 天)
        :mod (s8b / 前
            :op1 (s8e / 事发-01
                :aspect performance)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9w / 写道-01
    :ARG1 (s9b / and-but
        :op1 (s9m / 面临-01
            :polarity -
            :ARG0 (s9g / local-region
                :name (s9gn / name :op1 "加沙"))
            :ARG1 (s9c / 危机
                :topic (s9d / 大饥荒))
            :aspect activity)
        :op2 (s9f / 发生-01
            :ARG1 (s9e / 大饥荒)
            :aspect activity)
        :quote s9w)
    :ARG2 (s9r / 裁决-01
        :mod (s9l / 临时)
        :aspect performance)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10r / 报告-01
    :ARG0 (s10v / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10o / international-organization
                :name (s10n / name :op1 "联合国"))))
    :ARG1 (s10d / 死亡-01
        :ARG1 (s10p / 人
            :quant 31
            :ARG2-of (s10i / include-91
                :ARG1 (s10q / 人
                    :quant 27
                    :ARG1-of (s10k / identity-91
                        :ARG2 (s10e / 儿童)
                        :aspect state))
                :aspect state))
        :place (s10g / local-region
            :name (s10gn / name :op1 "加沙"))
        :cause (s10c / or
            :op1 (s10y / 良-01
                :polarity -
                :ARG1 (s10z / 营养)
                :aspect state)
            :op2 (s10t / 脱水-01
                :aspect state))
        :quote s10r
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11i / identity-91
    :ARG1 (s11o / organization
        :name (s11n / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11z / 组织
        :mod (s11m / 人道主义)
        :ARG1-of (s11c / 创办-01
            :ARG0 (s11p / individual-person
                :name (s11pn / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                :ARG1-of (s11r / have-role-91
                    :ARG3 (s11a / and
                        :op1 (s11h / 厨师)
                        :op2 (s11l / 老板
                            :possessor (s11q / 餐馆))
                        :mod (s11w / 著名))
                    :aspect state))
            :aspect performance)
        :ARG0-of (s11d / 致力于-01
            :ARG1 (s11t / 提供-01
                :ARG0 s11z
                :ARG1 (s11u / 援助-01
                    :ARG1 (s11v / 食品))
                :ARG2 (s11b / and
                    :op1 (s11e / 灾民)
                    :op2 (s11f / 难民)
                    :ARG1-of (s11y / 影响-01
                        :ARG0 (s11g / or
                            :op1 (s11j / 灾害
                                :mod (s11k / 自然))
                            :op2 (s11x / 冲突
                                :mod (s11s / 武装)))
                        :aspect performance))
                :place (s11aa / 各地
                    :mod (s11bb / 世界))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12k / 开火-01
        :ARG0 (s12s / 狙击手
            :part (s12f / armed-organization
                :name (s12fn / name :op1 "以色列" :op2 "国防军")))
        :ARG1 (s12c / 汽车
            :possessor (s12o / organization
                :name (s12on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :temporal (s12d / temporal-quantity
            :quant 2
            :unit (s12u / 天)
            :mod (s12b / 前
                :op1 (s12e / 事发-01
                    :aspect performance)))
        :mod (s12z / 曾)
        :aspect performance)
    :op2 (s12t / 投诉-01
        :ARG0 s12o
        :ARG2 (s12i / country
            :name (s12in / name :op1 "以色列"))
        :temporal (s12l / 立刻)
        :aspect performance)
    :op3 (s12y / 要求-03
        :ARG0 s12o
        :ARG1 (s12w / 保障-01
            :ARG1 (s12x / 安全
                :possessor (s12r / 人员
                    :mod (s12m / 人道)
                    :ARG0-of (s12g / 工作-01
                        :aspect habitual)))
            :aspect process)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13w / 卸下-01
    :ARG0 (s13o / organization
        :name (s13on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13g / 粮食
        :quant (s13y / 约
            :op1 100)
        :unit (s13u / 公吨)
        :ARG1-of (s13v / 用于-01
            :ARG2 (s13j / 救援-01
                :mod (s13m / 人道主义)
                :aspect process)
            :aspect state))
    :source (s13h / 货船
        :place (s13p / 港口
            :part (s13b / 北部
                :part (s13d / local-region
                    :name (s13dn / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13t / temporal-quantity
        :quant 1
        :unit (s13x / 小时)
        :mod (s13q / 前
            :op1 (s13e / 发生-01
                :ARG1 (s13k / 空袭-01
                    :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14q / 前往-01
    :ARG0 (s14h / 货车
        :quant 1
        :unit (s14u / 辆)
        :possessor (s14o / 组织
            :mod (s14m / 该))
        :ARG0-of (s14y / 运送-01
            :ARG1 (s14w / 物资
                :mod (s14v / 救援))
            :aspect activity))
    :manner (s14e / 护送-01
        :ARG0 (s14c / 车队
            :ARG1-of (s14z / 组成-01
                :ARG0 (s14a / 汽车
                    :quant 3
                    :unit (s14b / 辆))
                :aspect state))
        :ARG1 s14h
        :aspect activity)
    :ARG1 (s14k / 仓库
        :ARG0-of (s14l / 位于-01
            :ARG1 (s14d / city
                :name (s14dn / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG0-of (s14n / 用以-01
            :ARG1 (s14p / 存放-01
                :ARG1 (s14r / 粮食
                    :mod (s14s / 救援))
                :aspect process)
            :aspect state))
    :temporal (s14t / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15c / consecutive
    :op1 (s15h / 命中-01
        :ARG0 (s15d / 导弹
            :mod (s15m / 小型)
            :mod (s15z / 制导
                :mod (s15j / 精确))
            :part-of (s15w / 无人机
                :possessor (s15a / 军队
                    :possessor-of (s15i / country
                        :name (s15in / name :op1 "以色列")))))
        :ARG1 (s15q / 汽车
            :ord (s15o / ordinal-entity :value 1 :unit (s15u / 辆)))
        :temporal (s15b / 后
            :op1 (s15e / and
                :op1 (s15k / 卸下-01
                    :ARG0 (s15v / 车队)
                    :ARG1 (s15f / 粮食)
                    :aspect performance)
                :op2 (s15l / 离开-01
                    :ARG0 s15v
                    :ARG1 (s15x / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15r / 移动-01
        :ARG0 (s15p / 人员
            :ARG0-of (s15s / 存活-01
                :aspect performance))
        :goal (s15t / 车
            :ord (s15g / ordinal-entity :value 2 :unit (s15uu / 辆)))
        :purpose (s15n / and
            :op1 (s15ee / 逃跑-01
                :ARG0 s15p
                :aspect process)
            :op2 (s15ff / 呼救-01
                :ARG0 s15p
                :instrument (s15gg / 无线电)
                :ARG2 (s15hh / 上级)
                :aspect performance))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16h / 命中-01
        :ARG0 (s16d / 导弹)
        :ARG1 (s16c / 车
            :ord (s16o / ordinal-entity :value 2 :unit (s16u / 辆)))
        :temporal (s16b / 后
            :op1 (s16x / 行驶-01
                :ARG0 s16c
                :duration (s16t / temporal-quantity
                    :quant (s16n / 数十)
                    :unit (s16s / 秒钟))
                :aspect activity))
        :aspect performance)
    :op2 (s16l / 离-02
        :ARG0 s16c
        :ARG1 (s16p / 位置
            :place-of (s16k / 击毁-01
                :ARG1 (s16q / 汽车
                    :ord (s16r / ordinal-entity :value 1 :unit (s16v / 辆)))
                :aspect performance))
        :ARG2 (s16m / distance-quantity
            :quant (s16y / 约
                :op1 900)
            :unit (s16z / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / and
    :op1 (s17m / 移动-01
        :ARG0 (s17s / 幸存者)
        :goal (s17c / 汽车
            :ord (s17o / ordinal-entity :value 3 :unit (s17u / 辆)))
        :purpose (s17k / 继续-01
            :ARG0 s17s
            :ARG1 (s17e / 逃命-01
                :aspect process)
            :aspect activity)
        :aspect performance)
    :op2 (s17b / but-91
        :ARG2 (s17z / 遭到-01
            :ARG0 s17s
            :ARG1 (s17r / 袭击-01
                :ARG0 (s17w / 无人机)
                :ord (s17q / ordinal-entity :value 3 :unit (s17v / 次))
                :aspect performance)
            :temporal (s17h / 后
                :op1 (s17d / 驶离-01
                    :ARG0 s17s
                    :ARG1 (s17p / 地点
                        :place-of (s17x / 袭击-01
                            :ARG1 (s17t / 车
                                :ord (s17y / ordinal-entity :value 2 :unit (s17aa / 辆)))
                            :aspect performance))
                    :extent (s17f / distance-quantity
                        :quant (s17g / 约
                            :op1 1.6)
                        :unit (s17i / 公里))
                    :aspect performance))
            :aspect performance))
    :op3 (s17l / 身亡-01
        :ARG0 (s17j / 工作者
            :quant 7
            :unit (s17n / 名)
            :mod (s17ba / 人道)
            :part (s17bc / 车队))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18l / 长达-01
        :ARG0 (s18d / 距离
            :topic (s18e / 逃离-01
                :ARG1 (s18z / 追杀-01
                    :aspect activity)
                :aspect activity))
        :ARG1 (s18q / distance-quantity
            :quant 2.43
            :unit (s18u / 公里))
        :aspect state)
    :op2 (s18h / 命中-01
        :ARG1 (s18c / 车
            :mod (s18m / 每)
            :mod (s18j / 几乎)
            :unit (s18k / 辆))
        :manner (s18p / 精确)
        :temporal (s18g / 过程)
        :aspect performance)
    :op3 (s18i / 命中-01
        :ARG1 (s18x / 车
            :ord (s18o / ordinal-entity :value 2 :unit (s18y / 辆))
            :mod (s18w / 其中))
        :manner (s18v / 直接)
        :mode expressive
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / and
    :op1 (s19d / 得到-01
        :ARG0 (s19a / 军队
            :possessor-of (s19c1 / country
                :name (s19n1 / name :op1 "以色列")))
        :ARG1 (s19q / 情报
            :ARG1-of (s19i / identity-91
                :ARG2 (s19x / 称-02
                    :ARG0 s19a
                    :ARG1 (s19s / and
                        :op1 (s19f / 发现-01
                            :ARG1 (s19h / 混-03
                                :ARG0 (s19p / 人员
                                    :mod (s19m / 武装)
                                    :quant 1
                                    :unit (s19u / 名)
                                    :ARG0-of (s19t / 持有-01
                                        :ARG1 (s19g / 枪械)
                                        :aspect state))
                                :place (s19k / 货车
                                    :mod (s19ha / 该))
                                :aspect performance)
                            :temporal (s19dd / 当时)
                            :aspect performance)
                        :op2 (s19y / 停留-01
                            :ARG1 (s19e / and
                                :op1 s19p
                                :op2 s19k)
                            :place (s19w / 仓库)
                            :aspect state)
                        :op3 (s19l / 离开-01
                            :ARG0 (s19z / 车队
                                :possessor (s19o / organization
                                    :name (s19on / name :op1 "世界" :op2 "中央" :op3 "厨房")))
                            :ARG1 s19w
                            :manner (s19rt / 路线
                                :ARG1-of (s19ap / 批准-01
                                    :ARG0 s19a
                                    :temporal (s19sx / 事先)
                                    :aspect performance))
                            :aspect performance))
                    :aspect performance)
                :aspect state))
        :source (s19sh / 说法
            :possessor s19a)
        :aspect performance)
    :op2 (s19b / but-91
        :ARG2 (s19xx / 下达-01
            :ARG0 (s19bm / 部门
                :ARG0-of (s19fz / 负责-01
                    :ARG1 (s19qb / 确保-01
                        :ARG0 s19bm
                        :ARG1 (s19an / 安全-01
                            :ARG0 (s19lu / 路线
                                :mod (s19xs / 行驶)
                                :possessor s19z))
                        :aspect process)
                    :aspect state))
            :ARG1 (s19ml / 命令
                :topic (s19gj / 攻击-01
                    :aspect process))
            :ARG2 (s19cz / 操作员
                :mod (s19wr / 无人机))
            :purpose (s19wq / 为了确保交通路线安全)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20z / 指出-01
    :ARG0 (s20o / organization
        :name (s20on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20f / 发动-01
        :ARG0 (s20a / 军队
            :possessor-of (s20c / country
                :name (s20cn / name :op1 "以色列")))
        :ARG1 (s20r / 袭击-01
            :ARG1 (s20h / 车队)
            :aspect performance)
        :place (s20d / 地带
            :mod (s20x / 去)
            :mod (s20y / 冲突)
            :ARG1-of (s20g / identity-91
                :ARG2 (s20q / deconflicted-zone)
                :aspect state)
            :ARG1-of (s20k / 控制-01
                :ARG0 s20a
                :aspect state))
        :concession (s20i / 印有-01
            :ARG0 (s20b / 标志
                :possessor (s20t / 团体
                    :mod (s20u / 该)))
            :ARG1 (s20v / and
                :op1 (s20w / 车顶
                    :part-of (s20e / 汽车
                        :part-of s20h))
                :op2 (s20p / 侧面
                    :part-of s20e))
            :manner (s20m / 清楚)
            :aspect state)
        :quote s20z
        :aspect performance)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21f / 分析-01
        :ARG0 (s21o / organization
            :name (s21on / name :op1 "啤令猫")
            :ARG1-of (s21i / identity-91
                :ARG2 (s21z / 组织
                    :mod (s21d / 调查)
                    :mod (s21e / 报导))
                :aspect state))
        :ARG1 (s21y / 影像)
        :aspect performance)
    :op2 (s21b / 报导-01
        :ARG0 s21o
        :ARG1 (s21j / 具有-01
            :ARG0 (s21k / 空袭-01
                :mod (s21t / 这次)
                :aspect performance)
            :ARG1 (s21l / 特征
                :mod (s21m / 空袭-01
                    :ARG0 (s21c / country
                        :name (s21cn / name :op1 "以色列"))
                    :manner (s21n / 精准)
                    :aspect performance))
            :aspect state)
        :aspect performance)
    :op3 (s21p / 空袭-01
        :ord (s21q / ordinal-entity :value 1 :unit (s21u / 次))
        :place (s21g / geographical-coordinate-entity :lat 31.4118 :long 34.3231)
        :aspect performance)
    :op4 (s21p2 / 空袭-01
        :ord (s21q2 / ordinal-entity :value 2 :unit (s21u2 / 次))
        :place (s21g2 / geographical-coordinate-entity :lat 31.4168 :long 34.3290)
        :aspect performance)
    :op5 (s21p3 / 空袭-01
        :ord (s21q3 / ordinal-entity :value 3 :unit (s21u3 / 次))
        :place (s21g3 / geographical-coordinate-entity :lat 31.4005 :long 34.3115)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22x / 相隔-00
        :ARG1 (s22p / 位置
            :possessor (s22k / 空袭-01
                :ord (s22o / ordinal-entity :value 2 :unit (s22u / 次))
                :aspect performance))
        :ARG2 (s22f / 空袭-01
            :ord (s22g / ordinal-entity :value 1 :unit (s22v / 次))
            :aspect performance)
        :extent (s22d / distance-quantity
            :quant 800
            :unit (s22m / 米))
        :aspect state)
    :op2 (s22y / 隔-00
        :ARG1 (s22t / 空袭-01
            :ord (s22h / ordinal-entity :value 3 :unit (s22w / 次))
            :aspect performance)
        :ARG2 (s22q / 位置
            :possessor (s22l / 空袭-01
                :ord (s22i / ordinal-entity :value 2 :unit (s22z / 次))
                :aspect performance))
        :extent (s22e / distance-quantity
            :quant 1.6
            :unit (s22n / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23h / 获-01
        :ARG0 (s23d / 道路
            :part-of (s23p / 地点
                :place-of (s23y / 遇袭-00
                    :ord (s23o / ordinal-entity :value 2 :unit (s23u / 次))
                    :aspect performance)))
        :ARG1 (s23z / 指定-01
            :ARG0 (s23i / country
                :name (s23in / name :op1 "以色列"))
            :ARG1 s23d
            :ARG2 (s23r / 道路
                :topic (s23t / 援助
                    :mod (s23m / 人道主义))
                :mod (s23k / 可用)
                :ARG1-of (s23g / identity-91
                    :ARG2 (s23q / accessible-road-for-humanitarian-aid)
                    :aspect state))
            :aspect performance)
        :source (s23c / organization
            :name (s23cn / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
            :ARG1-of (s23e / identity-91
                :ARG2 (s23x / ocha)
                :aspect state))
        :aspect performance)
    :op2 (s23l / have-place-91
        :ARG1 (s23w / 地点
            :place-of (s23v / 遇袭-00
                :ord (s23b / ordinal-entity :value 3 :unit (s23bb / 次))
                :aspect performance))
        :ARG2 (s23f / 旁边
            :op1 (s23j / 公路
                :mod (s23n / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24y / 移送-01
        :ARG0 (s24o / organization
            :name (s24on / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24w / 工作者
            :quant 7
            :unit (s24u / 名)
            :mod (s24m / 人道)
            :part (s24c / organization
                :name (s24cn / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24z / 穿着-00
                :ARG1 (s24e / 装备
                    :purpose (s24p / 保护-01
                        :aspect process))
                :aspect state))
        :ARG2 (s24h / facility
            :name (s24hn / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :part-of (s24k / city
                :name (s24kn / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24q / 抢救-01
            :aspect process)
        :aspect performance)
    :op2 (s24b / but-91
        :ARG2 (s24x / 不治身亡-01
            :ARG0 s24w
            :temporal (s24t / 最终)
            :aspect performance)))

# ::snt 25
# sentence level graph:
(s25y / 运-02
    :ARG1 (s25i / 遗体)
    :ARG2 (s25h / 医院
        :part-of (s25n / 南部
            :part-of (s25g / local-region
                :name (s25gn / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26c / contrast-91
    :ARG1 (s26y / 运回-01
        :ARG1 (s26i / 遗体
            :part-of (s26p / 人员
                :quant 6
                :unit (s26u / 名)
                :mod (s26w / 外籍)
                :ARG0-of (s26g / 工作-01
                    :aspect habitual)))
        :ARG2 (s26o / 原居国)
        :path (s26e / country
            :name (s26en / name :op1 "埃及"))
        :temporal (s26d / date-entity :year 2024 :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26z / 葬-00
        :ARG1 (s26k / 雇员
            :mod (s26b / country
                :name (s26bn / name :op1 "巴勒斯坦")))
        :place (s26l / local-region
            :name (s26ln / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27n / include-91
        :ARG1 (s27b / and
            :op1 (s27c / identity-91
                :ARG1 (s27d / 人
                    :quant 1)
                :ARG2 (s27e / 人
                    :mod (s27f / country
                        :name (s27fn / name :op1 "巴勒斯坦"))
                    :ARG0-of (s27g / 原居-01
                        :place (s27h / city
                            :name (s27hn / name :op1 "拉法" :op2 "市")
                            :part-of (s27i / 南部
                                :part-of (s27j / local-region
                                    :name (s27jn / name :op1 "加沙"))))
                        :aspect state))
                :aspect state)
            :op2 (s27k / 来自-01
                :ARG1 (s27l / 人
                    :quant 1)
                :ARG2 (s27m / country
                    :name (s27mn / name :op1 "波兰"))
                :aspect state)
            :op3 (s27o / 来自-01
                :ARG1 (s27p / 人
                    :quant 1)
                :ARG2 (s27q / country
                    :name (s27qn / name :op1 "澳大利亚"))
                :aspect state)
            :op4 (s27r / 具有-01
                :ARG0 (s27s / 人
                    :quant 1)
                :ARG1 (s27t / 国籍
                    :mod (s27u / 双重)
                    :mod (s27v / and
                        :op1 (s27x / nationality
                            :name (s27xn / name :op1 "美国"))
                        :op2 (s27y / nationality
                            :name (s27yn / name :op1 "加拿大"))))
                :aspect state)
            :op5 (s27aa / 来自-01
                :ARG1 (s27ab / 人
                    :quant 3
                    :mod (s27ac / 另外))
                :ARG2 (s27ad / country
                    :name (s27adn / name :op1 "英国"))
                :aspect state))
        :ARG2 (s27z / 遇难者)
        :aspect state)
    :op2 (s27ae / 服役-01
        :ARG0 (s27af / 道工作者
            :quant 2
            :unit (s27ag / 名)
            :mod (s27ah / 人)
            :mod (s27ai / country
                :name (s27ain / name :op1 "英国"))
            :ARG0-of (s27aj / 遇难-01
                :aspect performance)
            :mod (s27ak / 其中))
        :place (s27al / armed-organization
            :name (s27aln / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
        :mod (s27am / 曾)
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28c / contrast-91
    :ARG1 (s28y / 要求-03
        :ARG0 (s28f / 家属
            :possessor (s28w / 工作者
                :mod (s28n / nationality
                    :name (s28nn / name :op1 "澳大利亚"))
                :mod (s28h / 人道)))
        :ARG1 (s28d / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28s / 涉及-01
                    :ARG0 (s28e / 事件)
                    :ARG1 (s28z / 罪行
                        :mod (s28v / 战争))
                    :aspect state))
            :aspect process)
        :aspect performance)
    :ARG2 (s28a / and
        :op1 (s28j / 拒绝-01
            :ARG0 (s28g / 家属
                :possessor (s28x / 工作者
                    :mod (s28ff / and
                        :op1 (s28fa / nationality
                            :name (s28fan / name :op1 "美国"))
                        :op2 (s28fb / nationality
                            :name (s28fbn / name :op1 "加拿大")))
                    :mod (s28i / 人道)))
            :ARG1 (s28k / 接受-01
                :ARG0 s28g
                :ARG1 (s28l / 道歉-01
                    :ARG0 (s28q / country
                        :name (s28qn / name :op1 "以色列")))
                :aspect performance)
            :aspect performance)
        :op2 (s28m / 要求-03
            :ARG0 s28g
            :ARG1 (s28o / 展开-01
                :ARG1 (s28p / 调查-01
                    :mod (s28r / 独立)
                    :aspect process)
                :aspect process)
            :aspect performance)
        :op3 (s28aa / 要求-02
            :ARG0 s28g
            :ARG1 (s28bb / country
                :name (s28bn / name :op1 "美国"))
            :ARG2 (s28cc / 停止-01
                :ARG0 s28bb
                :ARG1 (s28dd / 提供-01
                    :ARG0 s28bb
                    :ARG1 (s28ee / 武器)
                    :ARG2 s28q
                    :aspect process)
                :aspect process)
            :aspect performance)))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29b / but-91
        :ARG1 (s29p / 计划-01
            :ARG0 (s29o / organization
                :name (s29on / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG1 (s29x / 协调-01
                :ARG0 s29o
                :ARG1 (s29s / 供应-01
                    :ARG0 s29o
                    :ARG1 (s29g / 粮食
                        :quant 340
                        :unit (s29u / 公吨))
                    :ARG2 (s29h / 平民
                        :place (s29i / local-region
                            :name (s29in / name :op1 "加沙")))
                    :aspect process)
                :aspect process)
            :aspect endeavor)
        :ARG2 (s29z / 折返-01
            :ARG1 (s29c / 船队
                :mod (s29d / 货船)
                :ord (s29e / ordinal-entity :value 2 :unit (s29f / 队))
                :ARG0-of (s29k / 前往-01
                    :ARG1 s29i
                    :purpose (s29l / 运送-01
                        :ARG1 (s29m / 粮食
                            :mod (s29n / 救援))
                        :aspect process)
                    :aspect activity))
            :ARG2 (s29q / country
                :name (s29qn / name :op1 "塞浦路斯"))
            :temporal (s29t / date-entity :year 2024 :month 4 :day 3)
            :temporal (s29w / 后
                :op1 (s29v / 宣布-01
                    :ARG0 s29o
                    :ARG1 (s29y / 暂停-01
                        :ARG0 s29o
                        :ARG1 (s29j / 行动-01
                            :mod (s29jm / 人道主义)
                            :place s29i
                            :aspect activity)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op2 (s29r / identity-91
        :ARG1 (s29aa / 粮食
            :quant (s29ab / 约
                :op1 240)
            :unit (s29ac / 公吨)
            :ARG1-of (s29ad / 运载-01
                :ARG0 (s29ae / 船队
                    :mod (s29af / 该))
                :aspect activity))
        :ARG2 (s29ag / 批
            :ord (s29ah / ordinal-entity :value 2)
            :part-of (s29ai / 援助粮))
        :aspect state)
    :op3 (s29aj / identity-91
        :ARG1 (s29ak / 批次
            :ord (s29al / ordinal-entity :value 1)
            :quant 100
            :unit (s29am / 公吨))
        :ARG2 (s29an / 批
            :mod (s29ao / 那)
            :quant 1
            :ARG1-of (s29ap / 卸下-01
                :source (s29aq / 港口
                    :part (s29ar / 北部
                        :part (s29as / local-region
                            :name (s29asn / name :op1 "加沙"))))
                :temporal (s29at / 前
                    :op1 (s29au / 空袭-01
                        :mod (s29av / 本次)
                        :aspect performance))
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1e)
               (s1e :overlap s1p)
               (s1e :overlap s1y)
               (s1p :overlap s1h)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1j)
               (document-creation-time :before s2r)
               (s2r :after s2s)
               (document-creation-time :before s3x)
               (s3x :before s3f)
               (s3x :before s3p)
               (s3p :overlap s3h)
               (s3h :overlap s3a1)
               (document-creation-time :before s3z)
               (s3z :before s3q)
               (s3q :overlap s3w)
               (s3q :overlap s3r)
               (document-creation-time :before s3t)
               (s3t :before s3k)
               (document-creation-time :before s3c)
               (s3c :before s3e2)
               (document-creation-time :before s4c)
               (s4c :overlap s4d)
               (document-creation-time :before s4k)
               (s4k :overlap s4s)
               (s4s :overlap s4e)
               (s4s :overlap s4o)
               (s4o :overlap s4m)
               (document-creation-time :before s5d)
               (s5d :overlap s5f)
               (s5f :after s5y)
               (s5y :overlap s5r)
               (s5y :after s5w)
               (s5w :after s5b)
               (document-creation-time :before s6t)
               (s6t :overlap s6m)
               (s6m :overlap s6b)
               (s6m :overlap s6i)
               (document-creation-time :before s7d)
               (s7d :overlap s7y)
               (s7y :overlap s7x)
               (s7y :overlap s7w)
               (s7y :overlap s7t)
               (s7t :overlap s7h)
               (s7s :overlap s7o)
               (document-creation-time :before s8e)
               (s8e :before s8t)
               (s8t :overlap s8s)
               (s8s :overlap s8z)
               (s8z :overlap s8f)
               (s8t :overlap s8r)
               (s8r :overlap s8q)
               (s8q :overlap s8g1)
               (s8g1 :overlap s8n)
               (s8n :overlap s8x)
               (s8q :overlap s8g2)
               (s8g2 :overlap s8gg)
               (s8q :overlap s8h2)
               (s8h2 :overlap s8jy)
               (document-creation-time :before s9w)
               (s9w :overlap s9r)
               (s9w :before s9m)
               (s9w :before s9f)
               (document-creation-time :before s10r)
               (s10r :before s10d)
               (s10d :overlap s10y)
               (s10d :overlap s10t)
               (document-creation-time :overlap s10k)
               (document-creation-time :overlap s10i)
               (document-creation-time :overlap s11i)
               (s11i :overlap s11c)
               (s11i :overlap s11d)
               (s11d :overlap s11t)
               (s11t :overlap s11u)
               (s11t :overlap s11y)
               (document-creation-time :overlap s11r)
               (document-creation-time :before s12e)
               (s12e :before s12k)
               (s12k :before s12t)
               (s12t :overlap s12y)
               (s12y :overlap s12w)
               (s12w :overlap s12g)
               (document-creation-time :before s13e)
               (s13e :after s13w)
               (s13e :overlap s13k)
               (s13w :overlap s13v)
               (s13v :overlap s13j)
               (document-creation-time :before s14q)
               (s14q :overlap s14y)
               (s14q :overlap s14e)
               (s14e :overlap s14z)
               (s14q :overlap s14l)
               (s14q :overlap s14n)
               (s14n :overlap s14p)
               (document-creation-time :before s15h)
               (s15h :after s15k)
               (s15k :before s15l)
               (s15h :after s15r)
               (s15r :overlap s15ee)
               (s15r :overlap s15ff)
               (s15r :overlap s15s)
               (document-creation-time :before s16h)
               (s16h :after s16x)
               (s16h :overlap s16l)
               (s16l :before s16k)
               (document-creation-time :before s17m)
               (s17m :overlap s17k)
               (s17k :overlap s17e)
               (s17m :after s17z)
               (s17z :overlap s17r)
               (s17z :after s17d)
               (s17d :before s17x)
               (s17z :after s17l)
               (document-creation-time :before s18l)
               (s18l :overlap s18e)
               (s18e :overlap s18z)
               (s18l :overlap s18h)
               (s18h :overlap s18i)
               (document-creation-time :before s19d)
               (s19d :before s19x)
               (s19x :before s19f)
               (s19f :overlap s19h)
               (s19f :overlap s19y)
               (s19y :overlap s19l)
               (s19l :overlap s19ap)
               (s19l :overlap s19xx)
               (s19xx :overlap s19fz)
               (s19fz :overlap s19qb)
               (s19qb :overlap s19an)
               (s19xx :overlap s19gj)
               (document-creation-time :before s20z)
               (s20z :before s20f)
               (s20f :overlap s20r)
               (s20f :overlap s20g)
               (s20f :overlap s20k)
               (s20f :overlap s20i)
               (document-creation-time :before s21b)
               (s21b :overlap s21f)
               (s21b :before s21j)
               (s21j :overlap s21k)
               (s21k :overlap s21m)
               (s21b :before s21p)
               (s21b :before s21p2)
               (s21b :before s21p3)
               (document-creation-time :overlap s21i)
               (document-creation-time :before s22k)
               (s22k :overlap s22x)
               (s22x :before s22f)
               (document-creation-time :before s22t)
               (s22t :overlap s22y)
               (s22y :before s22l)
               (document-creation-time :before s23h)
               (s23h :overlap s23z)
               (s23h :overlap s23y)
               (s23h :overlap s23g)
               (s23h :overlap s23e)
               (document-creation-time :before s23l)
               (s23l :overlap s23v)
               (document-creation-time :before s24y)
               (s24y :overlap s24z)
               (s24z :overlap s24p)
               (s24y :overlap s24q)
               (s24y :after s24x)
               (document-creation-time :before s25y)
               (document-creation-time :before s26d)
               (s26d :overlap s26y)
               (s26y :overlap s26g)
               (s26y :overlap s26z)
               (document-creation-time :overlap s27n)
               (s27n :overlap s27c)
               (s27n :overlap s27k)
               (s27n :overlap s27o)
               (s27n :overlap s27r)
               (s27n :overlap s27aa)
               (s27n :overlap s27ae)
               (s27ae :before s27aj)
               (document-creation-time :before s28y)
               (s28y :overlap s28d)
               (s28d :overlap s28s)
               (s28y :overlap s28j)
               (s28j :overlap s28k)
               (s28k :before s28l)
               (s28y :overlap s28m)
               (s28m :overlap s28o)
               (s28o :overlap s28p)
               (s28y :overlap s28aa)
               (s28aa :overlap s28cc)
               (s28cc :overlap s28dd)
               (document-creation-time :before s29t)
               (s29t :overlap s29z)
               (s29z :before s29p)
               (s29p :overlap s29x)
               (s29x :overlap s29s)
               (s29z :overlap s29k)
               (s29k :overlap s29l)
               (s29z :after s29v)
               (s29v :overlap s29y)
               (s29y :overlap s29j)
               (document-creation-time :overlap s29r)
               (s29r :overlap s29ad)
               (document-creation-time :overlap s29aj)
               (s29aj :after s29ap)
               (s29ap :before s29au))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s1y)
            (author :full-affirmative s1e)
            (author :full-affirmative s1p)
            (author :full-affirmative s1h)
            (author :full-affirmative s2r)
            (author :full-affirmative s2s)
            (author :full-affirmative s3x)
            (author :full-affirmative s3p)
            (author :full-affirmative s3h)
            (author :full-affirmative s3a1)
            (author :full-affirmative s3f)
            (author :full-affirmative s3z)
            (author :full-affirmative s3q)
            (author :full-affirmative s3w)
            (author :full-affirmative s3r)
            (author :full-affirmative s3t)
            (author :full-affirmative s3k)
            (author :full-affirmative s3c)
            (author :full-affirmative s3e2)
            (author :full-affirmative s4c)
            (author :full-affirmative s4d)
            (author :full-affirmative s4k)
            (author :full-affirmative s4s)
            (author :full-affirmative s4e)
            (author :full-affirmative s4o)
            (author :full-affirmative s4m)
            (author :full-affirmative s4z)
            (author :full-affirmative s5f)
            (author :full-affirmative s5y)
            (author :full-affirmative s5r)
            (author :full-affirmative s5w)
            (author :full-affirmative s5b)
            (author :full-affirmative s6m)
            (author :full-affirmative s6b)
            (author :full-affirmative s6i)
            (author :full-affirmative s7y)
            (author :full-affirmative s7w)
            (author :full-affirmative s7t)
            (author :full-affirmative s7h)
            (author :full-affirmative s7x)
            (author :full-affirmative s7s)
            (author :full-affirmative s8t)
            (author :full-affirmative s8s)
            (author :full-affirmative s8z)
            (author :full-affirmative s8f)
            (author :full-affirmative s8r)
            (author :full-affirmative s8q)
            (author :full-affirmative s8g1)
            (author :neutral-affirmative s8n)
            (author :full-negative s8x)
            (author :full-affirmative s8g2)
            (author :full-affirmative s8gg)
            (author :full-affirmative s8h2)
            (author :full-affirmative s8jy)
            (author :full-affirmative s8e)
            (author :full-affirmative s8h)
            (author :full-affirmative s9w)
            (author :full-negative s9m)
            (author :full-affirmative s9f)
            (author :full-affirmative s9r)
            (author :full-affirmative s10r)
            (author :full-affirmative s10d)
            (author :full-negative s10y)
            (author :full-affirmative s10t)
            (author :full-affirmative s10k)
            (author :full-affirmative s10i)
            (author :full-affirmative s10h)
            (author :full-affirmative s11i)
            (author :full-affirmative s11c)
            (author :full-affirmative s11r)
            (author :full-affirmative s11d)
            (author :full-affirmative s11t)
            (author :full-affirmative s11u)
            (author :full-affirmative s11y)
            (author :full-affirmative s12k)
            (author :full-affirmative s12e)
            (author :full-affirmative s12t)
            (author :full-affirmative s12y)
            (author :full-affirmative s12w)
            (author :full-affirmative s12g)
            (author :full-affirmative s13w)
            (author :full-affirmative s13v)
            (author :full-affirmative s13j)
            (author :full-affirmative s13e)
            (author :full-affirmative s13k)
            (author :full-affirmative s14q)
            (author :full-affirmative s14y)
            (author :full-affirmative s14e)
            (author :full-affirmative s14z)
            (author :full-affirmative s14l)
            (author :full-affirmative s14n)
            (author :full-affirmative s14p)
            (author :full-affirmative s15h)
            (author :full-affirmative s15k)
            (author :full-affirmative s15l)
            (author :full-affirmative s15r)
            (author :full-affirmative s15s)
            (author :full-affirmative s15ee)
            (author :full-affirmative s15ff)
            (author :full-affirmative s16h)
            (author :full-affirmative s16x)
            (author :full-affirmative s16l)
            (author :full-affirmative s16k)
            (author :full-affirmative s17m)
            (author :full-affirmative s17k)
            (author :full-affirmative s17e)
            (author :full-affirmative s17z)
            (author :full-affirmative s17r)
            (author :full-affirmative s17d)
            (author :full-affirmative s17x)
            (author :full-affirmative s17l)
            (author :full-affirmative s18l)
            (author :full-affirmative s18e)
            (author :full-affirmative s18z)
            (author :full-affirmative s18h)
            (author :full-affirmative s18i)
            (author :full-affirmative s19d)
            (author :full-affirmative s19x)
            (author :full-affirmative s19i)
            (author :full-affirmative s19f)
            (author :full-affirmative s19h)
            (author :full-affirmative s19t)
            (author :full-affirmative s19y)
            (author :full-affirmative s19l)
            (author :full-affirmative s19ap)
            (author :full-affirmative s19xx)
            (author :full-affirmative s19fz)
            (author :full-affirmative s19qb)
            (author :full-affirmative s19an)
            (author :full-affirmative s19gj)
            (author :full-affirmative s20z)
            (author :full-affirmative s20f)
            (author :full-affirmative s20r)
            (author :full-affirmative s20g)
            (author :full-affirmative s20k)
            (author :full-affirmative s20i)
            (author :full-affirmative s21f)
            (author :full-affirmative s21i)
            (author :full-affirmative s21b)
            (author :full-affirmative s21j)
            (author :full-affirmative s21k)
            (author :full-affirmative s21m)
            (author :full-affirmative s21p)
            (author :full-affirmative s21p2)
            (author :full-affirmative s21p3)
            (author :full-affirmative s22x)
            (author :full-affirmative s22k)
            (author :full-affirmative s22f)
            (author :full-affirmative s22y)
            (author :full-affirmative s22t)
            (author :full-affirmative s22l)
            (author :full-affirmative s23h)
            (author :full-affirmative s23y)
            (author :full-affirmative s23z)
            (author :full-affirmative s23g)
            (author :full-affirmative s23e)
            (author :full-affirmative s23l)
            (author :full-affirmative s23v)
            (author :full-affirmative s24y)
            (author :full-affirmative s24z)
            (author :full-affirmative s24p)
            (author :full-affirmative s24q)
            (author :full-affirmative s24x)
            (author :full-affirmative s25y)
            (author :full-affirmative s26y)
            (author :full-affirmative s26g)
            (author :full-affirmative s26z)
            (author :full-affirmative s27n)
            (author :full-affirmative s27c)
            (author :full-affirmative s27k)
            (author :full-affirmative s27o)
            (author :full-affirmative s27r)
            (author :full-affirmative s27aa)
            (author :full-affirmative s27g)
            (author :full-affirmative s27ae)
            (author :full-affirmative s27aj)
            (author :full-affirmative s28y)
            (author :full-affirmative s28d)
            (author :full-affirmative s28s)
            (author :full-affirmative s28j)
            (author :full-affirmative s28k)
            (author :full-affirmative s28l)
            (author :full-affirmative s28m)
            (author :full-affirmative s28o)
            (author :full-affirmative s28p)
            (author :full-affirmative s28aa)
            (author :full-affirmative s28cc)
            (author :full-affirmative s28dd)
            (author :full-affirmative s29p)
            (author :full-affirmative s29x)
            (author :full-affirmative s29s)
            (author :full-affirmative s29z)
            (author :full-affirmative s29k)
            (author :full-affirmative s29l)
            (author :full-affirmative s29v)
            (author :full-affirmative s29y)
            (author :full-affirmative s29j)
            (author :full-affirmative s29r)
            (author :full-affirmative s29ad)
            (author :full-affirmative s29aj)
            (author :full-affirmative s29ap)
            (author :full-affirmative s29au))
    :coref ((s1c :same-entity s2c)
            (s1e :same-event s2r)
            (s1o :same-entity s3o)
            (s1e :same-event s3e)
            (s1e :same-event s3e2)
            (s1e :same-event s4e)
            (s1e :same-event s8e)
            (s1e :same-event s12e)
            (s1e :same-event s13k)
            (s1e :same-event s21k)
            (s1e :same-event s29au)
            (s2r :same-event s20r)
            (s4h :same-entity s5h)
            (s1g :same-entity s3g)
            (s3g :same-entity s6g)
            (s3o :same-entity s11o)
            (s11o :same-entity s12o)
            (s12o :same-entity s13o)
            (s13o :same-entity s14o)
            (s3o :same-entity s20o)
            (s20o :same-entity s24c)
            (s20o :same-entity s29o)
            (s1f :same-entity s12f)
            (s2w :same-entity s17j)
            (s17j :same-entity s24w)
            (s15q :same-entity s16q)
            (s15t :same-entity s16c)
            (s16c :same-entity s17t)
            (s17t :same-entity s18x)
            (s15p :same-entity s17s)
            (s3h :same-event s29j)
            (s3p :same-event s29y)
            (s3x :same-event s29v)
            (s2s :same-event s17l)
            (s5b :same-event s1e))
    )

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1x1 / identity-91
    :ARG1 (s1x2 / 遇袭-00
        :ARG1 (s1x3 / 车队
            :possessor (s1x4 / international-organization
                :name (s1x5 / name :op1 "世界" :op2 "中央" :op3 "厨房")
                :ARG1-of (s1x6 / identity-91
                    :ARG2 (s1x7 / 组织
                        :mod (s1x8 / 人道主义)))))
        :place (s1x9 / local-region
            :name (s1x10 / name :op1 "加沙"))
        :aspect performance)
    :ARG2 (s1x11 / 空袭-01
        :ARG0 (s1x12 / armed-organization
            :name (s1x13 / name :op1 "国防军")
            :possessor-of (s1x14 / country
                :name (s1x15 / name :op1 "以色列")))
        :ARG1 s1x3
        :instrument (s1x16 / 无人机)
        :frequency 3
        :manner (s1x17 / 连续)
        :temporal (s1x18 / date-entity :year 2024 :month 4 :day 1
            :dayperiod (s1x19 / 晚))
        :temporal (s1x20 / 提供-01
            :ARG0 s1x3
            :ARG1 (s1x21 / 援助-01
                :mod (s1x22 / 人道)
                :ARG1 (s1x23 / 粮食))
            :place (s1x24 / city
                :name (s1x25 / name :op1 "代尔拜莱赫")
                :part (s1x26 / 中部
                    :part (s1x27 / local-region
                        :name (s1x28 / name :op1 "加沙" :op2 "地带"))))
            :aspect activity)
        :aspect performance)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2x1 / 袭击-01
    :mod (s2x2 / 这场)
    :cause-of (s2x3 / 身亡-01
        :ARG0 (s2x4 / 工作者
            :quant 7
            :unit (s2x5 / 名)
            :mod (s2x6 / 人道)
            :part (s2x7 / 车队))
        :aspect performance)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3x1 / and
    :op1 (s3x2 / 宣布-01
        :ARG0 (s3x3 / international-organization
            :name (s3x4 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s3x5 / 暂停-01
            :ARG0 s3x3
            :ARG1 (s3x6 / 行动-01
                :ARG0 s3x3
                :mod (s3x7 / 援助-01
                    :mod (s3x8 / 人道))
                :place (s3x9 / local-region
                    :name (s3x10 / name :op1 "加沙" :op2 "地带")))
            :aspect performance)
        :temporal (s3x11 / 后
            :op1 (s3x12 / 发生-01
                :ARG1 (s3x13 / 事件)
                :aspect performance))
        :aspect performance)
    :op2 (s3x14 / 指出-01
        :ARG0 s3x3
        :ARG1 (s3x15 / 饶恕-01
            :polarity -
            :ARG1 (s3x16 / 行为
                :mod (s3x18 / 作为-02
                    :ARG0 (s3x19 / 粮食)
                    :ARG1 (s3x20 / 武器
                        :mod (s3x21 / 战争))
                    :aspect performance)
                :mod (s3x22 / 袭击-01
                    :ARG1 (s3x23 / 援助者
                        :mod (s3x24 / 人道))
                    :aspect performance))
            :quote s3x14
            :aspect state)
        :aspect performance)
    :op3 (s3x25 / and
        :op1 (s3x26 / 表示-01
            :ARG0 (s3x27 / 领袖
                :part (s3x28 / 国
                    :mod (s3x29 / 各)
                    :mod (s3x30 / 世界)))
            :ARG1 (s3x31 / 震惊-01
                :ARG0 s3x27
                :aspect state)
            :aspect performance)
        :op2 (s3x32 / 谴责-01
            :ARG0 s3x27
            :ARG1 (s3x33 / 空袭-01
                :mod (s3x34 / 事件)
                :aspect performance)
            :aspect performance)))

# ::snt 4
# sentence level graph:
(s4x1 / but-91
    :ARG1 (s4x2 / 坚持-01
        :ARG0 (s4x4 / 方
            :mod (s4x5 / country
                :name (s4x6 / name :op1 "以")))
        :ARG1 (s4x3 / identity-91
            :ARG1 (s4x7 / 空袭-01
                :mod (s4x8 / 这次)
                :aspect performance)
            :ARG2 (s4x9 / 意外
                :mod (s4x10 / 不幸)
                :ARG1-of (s4x11 / 导致-01
                    :ARG0 (s4x12 / 以为-01
                        :ARG0 s4x4
                        :manner (s4x13 / 误)
                        :ARG1 (s4x14 / 混入-01
                            :ARG0 (s4x15 / 成员
                                :mod (s4x16 / 武装-01)
                                :ARG1-of (s4x17 / have-org-role-92
                                    :ARG2 (s4x18 / armed-organization
                                        :name (s4x19 / name :op1 "哈马斯"))))
                            :place (s4x20 / 中
                                :op1 (s4x21 / 车队))
                            :aspect performance)
                        :aspect state)
                    :aspect performance))
            :aspect state)
        :aspect state)
    :ARG2 (s4x22 / and
        :op1 (s4x23 / 承认-01
            :ARG0 (s4x24 / country
                :name (s4x25 / name :op1 "以色列"))
            :ARG1 (s4x26 / 责任)
            :temporal (s4x27 / 立刻)
            :aspect performance)
        :op2 (s4x28 / 道歉-01
            :ARG0 s4x24
            :aspect performance)))

# ::snt 5
# sentence level graph:
(s5x1 / and
    :op1 (s5x2 / 发动-01
        :ARG0 (s5x3 / armed-organization
            :name (s5x4 / name :op1 "哈马斯"))
        :ARG1 (s5x5 / event
            :name (s5x6 / name :op1 "阿克萨" :op2 "洪水" :op3 "行动"))
        :temporal (s5x7 / date-entity :year 2023 :month 10 :day 7)
        :aspect performance)
    :op2 (s5x8 / 予以-01
        :ARG0 (s5x9 / 方面
            :mod (s5x10 / country
                :name (s5x11 / name :op1 "以色列")))
        :ARG1 (s5x12 / 反击-01
            :ARG0 s5x9
            :aspect performance)
        :temporal (s5x13 / 随即)
        :aspect performance)
    :op3 (s5x14 / 宣战-01
        :ARG0 s5x9
        :ARG1 s5x3
        :aspect performance)
    :op4 (s5x15 / 爆发-01
        :ARG1 (s5x16 / war
            :name (s5x17 / name :op1 "以色列" :op2 "—" :op3 "哈马斯" :op4 "战争"))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x1 / 面临-01
    :ARG0 (s6x2 / local-region
        :name (s6x3 / name :op1 "加沙" :op2 "地带"))
    :ARG1 (s6x4 / 饥荒
        :mod (s6x5 / 大)
        :mod (s6x6 / 人为))
    :temporal (s6x7 / 后
        :op1 (s6x8 / 此))
    :cause (s6x9 / 缘故
        :ARG2-of (s6x10 / include-91
            :ARG1 (s6x11 / and
                :op1 (s6x12 / 封锁-01
                    :ARG0 (s6x13 / country
                        :name (s6x14 / name :op1 "以色列"))
                    :ARG1 s6x2
                    :aspect activity)
                :op2 (s6x15 / 等))))
    :aspect activity)

# ::snt 7
# sentence level graph:
(s7x1 / 身亡-01
    :ARG0 (s7x2 / 人员
        :quant 173
        :unit (s7x3 / 名)
        :ARG0-of (s7x4 / 工作-01 :aspect habitual)
        :part (s7x5 / international-organization
            :name (s7x6 / name :op1 "联合国" :op2 "近东" :op3 "巴勒斯坦" :op4 "难民" :op5 "救济" :op6 "和" :op7 "工程" :op8 "处")
            :ARG0-of (s7x7 / 提供-01
                :ARG1 (s7x8 / 援助-01
                    :mod (s7x9 / 人道主义)
                    :aspect habitual)
                :ARG2 (s7x10 / 平民
                    :mod (s7x11 / local-region
                        :name (s7x12 / name :op1 "加沙")))
                :aspect habitual)
            :ARG1-of (s7x13 / 简称-01
                :ARG2 (s7x14 / unrwa))))
    :temporal (s7x15 / date-entity :year 2024 :month 4 :day 2)
    :temporal (s7x16 / 行动-01 :aspect activity)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8x1 / and
    :op1 (s8x2 / 通过-01
        :ARG0 (s8x3 / 法官
            :ARG3-of (s8x4 / have-org-role-92
                :ARG2 (s8x5 / international-organization
                    :name (s8x6 / name :op1 "联合国" :op2 "国际法院")))
            :ARG0-of (s8x7 / 参与-01
                :ARG1 (s8x8 / 审理-01
                    :ARG1 (s8x9 / 诉-00
                        :ARG0 (s8x10 / country
                            :name (s8x11 / name :op1 "南非"))
                        :ARG1 (s8x12 / country
                            :name (s8x13 / name :op1 "以色列"))
                        :ARG2 (s8x14 / 犯下-01
                            :ARG0 s8x12
                            :ARG1 (s8x15 / 罪
                                :mod (s8x16 / 灭绝
                                    :mod (s8x17 / 种族))))
                        :aspect performance)
                    :aspect activity)
                :aspect state))
        :ARG1 (s8x18 / 裁决-01
            :mod (s8x19 / 临时)
            :aspect performance)
        :manner (s8x20 / 一致)
        :temporal (s8x21 / temporal-quantity
            :quant 3
            :unit (s8x22 / 天)
            :mod (s8x23 / 前
                :op1 (s8x24 / 事发-01 :aspect performance)))
        :aspect performance)
    :op2 (s8x25 / 要求-01
        :ARG0 s8x3
        :ARG1 s8x12
        :ARG2 (s8x26 / 须-01
            :ARG0 s8x12
            :ARG1 (s8x27 / and
                :op1 (s8x28 / 保证-01
                    :ARG0 s8x12
                    :ARG1 (s8x29 / 进入-01
                        :ARG1 (s8x30 / 物资
                            :mod (s8x31 / 救援))
                        :ARG2 (s8x32 / local-region
                            :name (s8x33 / name :op1 "加沙"))
                        :manner (s8x34 / 阻碍-01
                            :polarity -
                            :ARG1 s8x30
                            :aspect state)
                        :aspect process)
                    :aspect process)
                :op2 (s8x36 / 保证-01
                    :ARG0 s8x12
                    :ARG1 (s8x37 / 供应-01
                        :ARG1 (s8x38 / 水电
                            :ARG1-of (s8x39 / 需要-01
                                :ARG0 (s8x40 / 生活
                                    :mod (s8x41 / 基本))
                                :aspect state))
                        :place (s8x42 / local-region
                            :name (s8x43 / name :op1 "加沙" :op2 "地带"))
                        :aspect process)
                    :aspect process)
                :op3 (s8x44 / 展开-01
                    :ARG0 s8x12
                    :ARG1 (s8x45 / 救援-01
                        :mod (s8x46 / 人道主义)
                        :aspect process)
                    :aspect process))
            :aspect state)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9x1 / 写道-01
    :ARG1 (s9x2 / and-but
        :op1 (s9x3 / 面临-01
            :polarity -
            :ARG0 (s9x4 / local-region
                :name (s9x5 / name :op1 "加沙"))
            :ARG1 (s9x6 / 危机
                :topic (s9x7 / 大饥荒))
            :aspect activity)
        :op2 (s9x8 / 发生-01
            :ARG1 s9x7
            :aspect activity)
        :quote s9x1)
    :ARG2 (s9x10 / 裁决-01
        :mod (s9x11 / 临时)
        :aspect performance)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x1 / 报告-01
    :ARG0 (s10x2 / 观察员
        :ARG3-of (s10x3 / have-org-role-92
            :ARG2 (s10x4 / international-organization
                :name (s10x5 / name :op1 "联合国"))))
    :ARG1 (s10x6 / 死亡-01
        :ARG1 (s10x7 / 人
            :quant 31
            :ARG2-of (s10x8 / include-91
                :ARG1 (s10x9 / 人
                    :quant 27
                    :ARG1-of (s10x10 / identity-91
                        :ARG2 (s10x11 / 儿童)))))
        :place (s10x12 / local-region
            :name (s10x13 / name :op1 "加沙"))
        :reason (s10x14 / or
            :op1 (s10x15 / 营养不良-01 :aspect state)
            :op2 (s10x16 / 脱水-01 :aspect state))
        :quote s10x1
        :aspect performance)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11x1 / identity-91
    :ARG1 (s11x2 / international-organization
        :name (s11x3 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG2 (s11x4 / 组织
        :mod (s11x5 / 人道主义)
        :ARG1-of (s11x6 / 创办-01
            :ARG0 (s11x7 / individual-person
                :name (s11x8 / name :op1 "何塞" :op2 "·" :op3 "安德烈斯")
                :ARG1-of (s11x9 / have-role-91
                    :ARG3 (s11x10 / and
                        :op1 (s11x11 / 厨师)
                        :op2 (s11x12 / 老板
                            :possessor (s11x13 / 餐馆))
                        :mod (s11x14 / 著名))))
            :aspect performance)
        :ARG0-of (s11x15 / 致力于-01
            :ARG1 (s11x16 / 提供-01
                :ARG0 s11x4
                :ARG1 (s11x17 / 援助-01
                    :mod (s11x18 / 食品)
                    :aspect habitual)
                :ARG2 (s11x19 / and
                    :op1 (s11x20 / 灾民)
                    :op2 (s11x21 / 难民)
                    :ARG1-of (s11x22 / 影响-01
                        :ARG0 (s11x23 / or
                            :op1 (s11x24 / 灾害
                                :mod (s11x25 / 自然))
                            :op2 (s11x26 / 冲突
                                :mod (s11x27 / 武装)))
                        :aspect performance))
                :place (s11x28 / 各地
                    :mod (s11x29 / 世界))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 12
# sentence level graph:
(s12x1 / and
    :op1 (s12x2 / 开火-01
        :ARG0 (s12x3 / 狙击手
            :part (s12x4 / armed-organization
                :name (s12x5 / name :op1 "国防军")
                :possessor-of (s12x6 / country
                    :name (s12x7 / name :op1 "以色列"))))
        :ARG1 (s12x8 / 汽车
            :possessor (s12x9 / international-organization
                :name (s12x22 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
        :mod (s12x10 / 曾)
        :temporal (s12x11 / temporal-quantity
            :quant 2
            :unit (s12x23 / 天)
            :mod (s12x12 / 前
                :op1 (s12x13 / 事发-01 :aspect performance)))
        :aspect performance)
    :op2 (s12x14 / 投诉-01
        :ARG0 s12x9
        :ARG2 s12x6
        :temporal (s12x15 / 立刻)
        :aspect performance)
    :op3 (s12x16 / 要求-01
        :ARG0 s12x9
        :ARG1 s12x6
        :ARG2 (s12x17 / 保障-01
            :ARG1 (s12x18 / 安全
                :possessor (s12x19 / 人员
                    :ARG0-of (s12x20 / 工作-01 :aspect habitual)
                    :mod (s12x21 / 人道)))
            :aspect process)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13x1 / 卸下-01
    :ARG0 (s13x2 / international-organization
        :name (s13x17 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s13x3 / 粮食
        :quant (s13x4 / 约 :op1 100)
        :unit (s13x5 / 公吨)
        :ARG1-of (s13x6 / 用于-01
            :ARG2 (s13x7 / 救援-01
                :mod (s13x8 / 人道主义)
                :aspect process)
            :aspect state))
    :source (s13x9 / 货船
        :place (s13x10 / 港口
            :part (s13x11 / 北部
                :part (s13x12 / local-region
                    :name (s13x18 / name :op1 "加沙" :op2 "地带")))))
    :temporal (s13x13 / temporal-quantity
        :quant 1
        :unit (s13x19 / 小时)
        :mod (s13x14 / 前
            :op1 (s13x15 / 发生-01
                :ARG1 (s13x16 / 空袭-01 :aspect performance)
                :aspect performance)))
    :aspect performance)

# ::snt 14
# sentence level graph:
(s14x1 / 前往-01
    :ARG0 (s14x2 / 货车
        :quant 1
        :unit (s14x3 / 辆)
        :possessor (s14x4 / 组织
            :mod (s14x5 / 该))
        :ARG0-of (s14x6 / 运送-01
            :ARG1 (s14x7 / 物资
                :mod (s14x8 / 救援))
            :aspect activity))
    :ARG1 (s14x9 / 仓库
        :ARG0-of (s14x10 / 位于-01
            :ARG1 (s14x11 / city
                :name (s14x12 / name :op1 "代尔拜莱赫"))
            :aspect state)
        :ARG0-of (s14x13 / 用以-01
            :ARG1 (s14x14 / 存放-01
                :ARG1 (s14x15 / 粮食
                    :mod (s14x16 / 救援))
                :aspect habitual)
            :aspect state))
    :manner (s14x17 / 护送-01
        :ARG0 (s14x18 / 车队
            :ARG1-of (s14x19 / 组成-01
                :ARG0 (s14x20 / 汽车
                    :quant 3
                    :unit (s14x21 / 辆))
                :aspect state))
        :aspect activity)
    :temporal (s14x22 / 尔后)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15x1 / consecutive
    :op1 (s15x2 / 命中-01
        :ARG0 (s15x3 / 导弹
            :mod (s15x4 / 小型)
            :mod (s15x5 / 精确)
            :mod (s15x6 / 制导)
            :possessor (s15x7 / 无人机
                :possessor (s15x8 / 军队
                    :possessor-of (s15x9 / country
                        :name (s15x30 / name :op1 "以色列")))))
        :ARG1 (s15x10 / 汽车
            :ord (s15x11 / ordinal-entity :value 1 :unit (s15x31 / 辆)))
        :temporal (s15x13 / 后
            :op1 (s15x14 / and
                :op1 (s15x15 / 卸下-01
                    :ARG0 (s15x16 / 车队)
                    :ARG1 (s15x17 / 粮食)
                    :aspect performance)
                :op2 (s15x18 / 离开-01
                    :ARG0 s15x16
                    :ARG1 (s15x19 / 仓库)
                    :aspect performance)))
        :aspect performance)
    :op2 (s15x20 / 移动-01
        :ARG0 (s15x21 / 人员
            :ARG0-of (s15x22 / 存活-01 :aspect performance))
        :goal (s15x23 / 车
            :ord (s15x24 / ordinal-entity :value 2 :unit (s15x32 / 辆)))
        :purpose (s15x25 / and
            :op1 (s15x26 / 逃跑-01
                :ARG0 s15x21
                :aspect process)
            :op2 (s15x27 / 呼救-01
                :ARG0 s15x21
                :ARG2 (s15x28 / 上级)
                :instrument (s15x29 / 无线电)
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16x1 / and
    :op1 (s16x2 / 命中-01
        :ARG0 (s16x3 / 导弹)
        :ARG1 (s16x4 / 车
            :ord (s16x5 / ordinal-entity :value 2 :unit (s16x18 / 辆)))
        :temporal (s16x6 / 后
            :op1 (s16x7 / 行驶-01
                :ARG0 s16x4
                :duration (s16x8 / temporal-quantity
                    :quant (s16x17 / 数十)
                    :unit (s16x9 / 秒钟))
                :aspect activity))
        :aspect performance)
    :op2 (s16x10 / 离-02
        :ARG0 s16x4
        :ARG1 (s16x11 / 位置
            :place-of (s16x12 / 击毁-01
                :ARG1 (s16x13 / 汽车
                    :ord (s16x19 / ordinal-entity :value 1 :unit (s16x20 / 辆)))
                :aspect performance))
        :ARG2 (s16x14 / distance-quantity
            :quant (s16x15 / 约 :op1 900)
            :unit (s16x16 / 米))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17x1 / and
    :op1 (s17x2 / 移动-01
        :ARG0 (s17x3 / 幸存者)
        :goal (s17x4 / 汽车
            :ord (s17x5 / ordinal-entity :value 3 :unit (s17x26 / 辆)))
        :purpose (s17x6 / 继续-01
            :ARG0 s17x3
            :ARG1 (s17x7 / 逃命-01
                :ARG0 s17x3
                :aspect process)
            :aspect activity)
        :aspect performance)
    :op2 (s17x8 / but-91
        :ARG2 (s17x9 / 遭到-01
            :ARG0 s17x3
            :ARG1 (s17x10 / 袭击-01
                :ARG0 (s17x11 / 无人机)
                :ARG1 s17x3
                :ord (s17x12 / ordinal-entity :value 3 :unit (s17x27 / 次))
                :aspect performance)
            :temporal (s17x13 / 后
                :op1 (s17x14 / 驶离-01
                    :ARG0 s17x3
                    :ARG1 (s17x15 / 地点
                        :place-of (s17x16 / 袭击-01
                            :ARG1 (s17x17 / 车
                                :ord (s17x28 / ordinal-entity :value 2 :unit (s17x29 / 辆)))
                            :aspect performance))
                    :extent (s17x18 / distance-quantity
                        :quant (s17x19 / 约 :op1 1.6)
                        :unit (s17x20 / 公里))
                    :aspect performance))
            :aspect performance))
    :op3 (s17x21 / 身亡-01
        :ARG0 (s17x22 / 工作者
            :quant 7
            :unit (s17x23 / 名)
            :mod (s17x24 / 人道)
            :part (s17x25 / 车队))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18x1 / and
    :op1 (s18x2 / 长达-01
        :ARG0 (s18x3 / 距离
            :mod (s18x4 / 整个)
            :topic (s18x5 / 逃离-01
                :ARG1 (s18x6 / 追杀-01 :aspect activity)
                :aspect activity))
        :ARG1 (s18x7 / distance-quantity
            :quant 2.43
            :unit (s18x8 / 公里))
        :aspect state)
    :op2 (s18x9 / 命中-01
        :ARG1 (s18x10 / 车
            :mod (s18x11 / 每)
            :quant 1
            :unit (s18x19 / 辆)
            :mod (s18x20 / 几乎))
        :manner (s18x12 / 精确)
        :temporal (s18x13 / 中
            :op1 (s18x14 / 过程))
        :aspect performance)
    :op3 (s18x15 / 命中-01
        :ARG1 (s18x16 / 车
            :ord (s18x17 / ordinal-entity :value 2 :unit (s18x21 / 辆))
            :mod (s18x22 / 其中))
        :manner (s18x18 / 直接)
        :mode expressive
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19x1 / and
    :op1 (s19x2 / 得到-01
        :ARG0 (s19x3 / 军队
            :possessor-of (s19x4 / country
                :name (s19x5 / name :op1 "以色列")))
        :ARG1 (s19x6 / 情报
            :ARG1-of (s19x7 / identity-91
                :ARG2 (s19x8 / 发现-01
                    :ARG1 (s19x9 / 混-03
                        :ARG0 (s19x10 / 人员
                            :mod (s19x11 / 武装)
                            :quant 1
                            :unit (s19x12 / 名)
                            :ARG0-of (s19x13 / 持有-01
                                :ARG1 (s19x14 / 枪械)
                                :aspect state))
                        :place (s19x15 / 中
                            :op1 (s19x16 / 货车
                                :mod (s19x17 / 该)))
                        :aspect state)
                    :temporal (s19x18 / 当时)
                    :aspect performance)))
        :ARG1-of (s19x19 / have-source-91
            :ARG2 (s19x20 / 说法
                :possessor s19x3))
        :aspect performance)
    :op2 (s19x21 / contrast-91
        :ARG1 (s19x22 / 停留-01
            :ARG0 (s19x23 / and
                :op1 s19x10
                :op2 s19x16)
            :place (s19x26 / 中
                :op1 (s19x27 / 仓库))
            :aspect state)
        :ARG2 (s19x28 / 离开-01
            :ARG0 (s19x29 / 车队
                :possessor (s19x30 / international-organization
                    :name (s19x31 / name :op1 "世界" :op2 "中央" :op3 "厨房")))
            :ARG1 s19x27
            :manner (s19x32 / 按照-01
                :ARG0 s19x29
                :ARG1 (s19x33 / 路线
                    :ARG1-of (s19x34 / 批准-01
                        :ARG0 s19x3
                        :temporal (s19x35 / 事先)
                        :aspect performance))
                :aspect state)
            :aspect performance))
    :op3 (s19x36 / but-91
        :ARG2 (s19x37 / 下达-01
            :ARG0 (s19x38 / 部门
                :ARG0-of (s19x39 / 负责-01
                    :ARG1 (s19x40 / 确保-01
                        :ARG1 (s19x41 / 安全-01
                            :ARG0 (s19x42 / 路线
                                :mod (s19x44 / 行驶-01
                                    :ARG0 s19x29
                                    :aspect habitual)))
                        :aspect process)
                    :aspect state))
            :ARG1 (s19x49 / 命令-01
                :ARG1 (s19x50 / 攻击-01 :aspect process)
                :aspect performance)
            :ARG2 (s19x51 / 操作员
                :mod (s19x52 / 无人机))
            :purpose (s19x45 / 确保-01
                :ARG1 (s19x46 / 安全-01
                    :ARG0 (s19x47 / 路线
                        :mod (s19x48 / 交通))
                    :aspect state)
                :aspect process)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20x1 / 指出-01
    :ARG0 (s20x2 / international-organization
        :name (s20x3 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
    :ARG1 (s20x4 / but-91
        :ARG1 (s20x5 / 印有-01
            :ARG0 (s20x6 / 标志
                :possessor (s20x7 / 团体
                    :mod (s20x8 / 该)))
            :ARG1 (s20x9 / and
                :op1 (s20x10 / 车顶)
                :op2 (s20x11 / 侧面)
                :part (s20x12 / 汽车
                    :part (s20x13 / 车队)))
            :manner (s20x14 / 清楚)
            :aspect state)
        :ARG2 (s20x15 / 发动-01
            :ARG0 (s20x16 / 军队
                :possessor-of (s20x17 / country
                    :name (s20x18 / name :op1 "以色列")))
            :ARG1 (s20x25 / 袭击-01
                :ARG1 s20x13
                :aspect performance)
            :place (s20x19 / 地带
                :mod (s20x23 / 去)
                :mod (s20x24 / 冲突)
                :ARG1-of (s20x20 / 控制-01
                    :ARG0 s20x2
                    :aspect state)
                :ARG1-of (s20x21 / identity-91
                    :ARG2 (s20x22 / deconflicted-zone)))
            :aspect performance)
        :quote s20x1)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21x1 / and
    :op1 (s21x2 / 分析-01
        :ARG0 (s21x3 / organization
            :name (s21x4 / name :op1 "啤令猫")
            :ARG1-of (s21x5 / identity-91
                :ARG2 (s21x6 / 组织
                    :mod (s21x7 / 调查-01)
                    :mod (s21x8 / 报导-01))))
        :ARG1 (s21x9 / 影像)
        :aspect performance)
    :op2 (s21x10 / 报导-01
        :ARG0 s21x3
        :ARG1 (s21x11 / 具有-01
            :ARG0 (s21x12 / 空袭-01
                :mod (s21x13 / 这次)
                :aspect performance)
            :ARG1 (s21x14 / 特征
                :possessor (s21x15 / 空袭-01
                    :mod (s21x16 / 精准)
                    :ARG0 (s21x17 / country
                        :name (s21x18 / name :op1 "以色列"))
                    :aspect performance))
            :quote s21x10
            :aspect state)
        :aspect performance)
    :op3 (s21x19 / and
        :op1 (s21x20 / identity-91
            :ARG1 (s21x21 / 坐标
                :mod (s21x22 / 定位
                    :mod (s21x40 / 全球))
                :part (s21x23 / 空袭-01
                    :ord (s21x24 / ordinal-entity :value 1 :unit (s21x41 / 次))
                    :aspect performance))
            :ARG2 (s21x25 / geographical-coordinate-entity :lat 31.4118 :long 34.3231)
            :aspect state)
        :op2 (s21x26 / identity-91
            :ARG1 (s21x27 / 坐标
                :part (s21x29 / 空袭-01
                    :ord (s21x30 / ordinal-entity :value 2 :unit (s21x42 / 次))
                    :aspect performance))
            :ARG2 (s21x31 / geographical-coordinate-entity :lat 31.4168 :long 34.3290)
            :aspect state)
        :op3 (s21x32 / identity-91
            :ARG1 (s21x33 / 坐标
                :part (s21x35 / 空袭-01
                    :ord (s21x36 / ordinal-entity :value 3 :unit (s21x43 / 次))
                    :aspect performance))
            :ARG2 (s21x37 / geographical-coordinate-entity :lat 31.4005 :long 34.3115)
            :aspect state)))

# ::snt 22
# sentence level graph:
(s22x1 / and
    :op1 (s22x2 / 相隔-00
        :ARG1 (s22x3 / 位置
            :place-of (s22x4 / 空袭-01
                :ord (s22x5 / ordinal-entity :value 2 :unit (s22x19 / 次))
                :aspect performance))
        :ARG2 (s22x6 / 位置
            :place-of (s22x7 / 空袭-01
                :ord (s22x8 / ordinal-entity :value 1 :unit (s22x20 / 次))
                :aspect performance))
        :extent (s22x9 / distance-quantity
            :quant 800
            :unit (s22x10 / 米))
        :aspect state)
    :op2 (s22x11 / 隔-00
        :ARG1 (s22x12 / 空袭-01
            :ord (s22x13 / ordinal-entity :value 3 :unit (s22x21 / 次))
            :aspect performance)
        :ARG2 s22x3
        :extent (s22x14 / distance-quantity
            :quant 1.6
            :unit (s22x15 / 公里))
        :aspect state))

# ::snt 23
# sentence level graph:
(s23x1 / contrast-91
    :ARG1 (s23x2 / 获-01
        :ARG0 (s23x3 / 道路
            :mod (s23x17 / 地点
                :place-of (s23x18 / 遇袭-00
                    :quant 2
                    :mod (s23x26 / 头)
                    :aspect performance)))
        :ARG1 (s23x4 / 指定-01
            :ARG0 (s23x5 / country
                :name (s23x6 / name :op1 "以色列"))
            :ARG1 s23x3
            :ARG2 (s23x7 / 道路
                :mod (s23x8 / 可用)
                :purpose (s23x9 / 援助-01
                    :mod (s23x10 / 人道主义)
                    :aspect process)
                :ARG1-of (s23x11 / identity-91
                    :ARG2 (s23x12 / accessible-road-for-humanitarian-aid)))
            :aspect performance)
        :ARG1-of (s23x13 / have-source-91
            :ARG2 (s23x14 / international-organization
                :name (s23x15 / name :op1 "联合国" :op2 "人道" :op3 "事务" :op4 "协调" :op5 "厅")
                :ARG1-of (s23x16 / identity-91
                    :ARG2 (s23x25 / ocha))))
        :aspect performance)
    :ARG2 (s23x19 / have-place-91
        :ARG1 (s23x20 / 地点
            :place-of (s23x21 / 遇袭-00
                :ord (s23x22 / ordinal-entity :value 3 :unit (s23x27 / 次))
                :aspect performance))
        :ARG2 (s23x23 / 旁边
            :op1 (s23x24 / 公路
                :mod (s23x28 / 这条)))
        :aspect state))

# ::snt 24
# sentence level graph:
(s24x1 / and
    :op1 (s24x2 / 移送-01
        :ARG0 (s24x3 / organization
            :name (s24x4 / name :op1 "巴勒斯坦" :op2 "红" :op3 "新月" :op4 "会"))
        :ARG1 (s24x5 / 工作者
            :quant 7
            :unit (s24x6 / 名)
            :mod (s24x7 / 人道)
            :part (s24x8 / international-organization
                :name (s24x9 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
            :ARG0-of (s24x10 / 穿着-00
                :ARG1 (s24x11 / 装备
                    :purpose (s24x12 / 保护-01 :aspect process))
                :aspect state))
        :goal (s24x13 / facility
            :name (s24x14 / name :op1 "舒哈达" :op2 "阿克萨" :op3 "医院")
            :part-of (s24x15 / city
                :name (s24x16 / name :op1 "代尔" :op2 "拜莱赫" :op3 "市")))
        :purpose (s24x17 / 抢救-01
            :ARG1 s24x5
            :aspect process)
        :aspect performance)
    :op2 (s24x18 / but-91
        :ARG2 (s24x19 / 不治身亡-01
            :ARG0 s24x5
            :temporal (s24x20 / 最终)
            :aspect performance)))

# ::snt 25
# sentence level graph:
(s25x1 / 运-02
    :ARG1 (s25x2 / 遗体)
    :ARG2 (s25x3 / 医院
        :part (s25x4 / 南部
            :part (s25x5 / local-region
                :name (s25x6 / name :op1 "加沙"))))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26x1 / contrast-91
    :ARG1 (s26x2 / 运回-01
        :ARG1 (s26x3 / 遗体
            :possessor (s26x4 / 人员
                :quant 6
                :unit (s26x5 / 名)
                :mod (s26x6 / 外籍)
                :ARG0-of (s26x7 / 工作-01 :aspect habitual)))
        :ARG2 (s26x8 / 原居国)
        :path (s26x9 / country
            :name (s26x10 / name :op1 "埃及"))
        :temporal (s26x11 / date-entity :year 2024 :month 4 :day 3)
        :aspect performance)
    :ARG2 (s26x12 / 葬-00
        :ARG1 (s26x13 / 雇员
            :mod (s26x14 / country
                :name (s26x15 / name :op1 "巴勒斯坦")))
        :place (s26x16 / local-region
            :name (s26x17 / name :op1 "加沙" :op2 "地带"))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x1 / and
    :op1 (s27x2 / identity-91
        :ARG1 (s27x3 / person
            :quant 1
            :ARG1-of (s27x4 / include-91
                :ARG2 (s27x5 / 者
                    :ARG0-of (s27x6 / 遇难-01 :aspect state))))
        :ARG2 (s27x7 / 人
            :mod (s27x8 / country
                :name (s27x9 / name :op1 "巴勒斯坦"))
            :ARG0-of (s27x10 / 居-01
                :place (s27x11 / city
                    :name (s27x12 / name :op1 "拉法" :op2 "市")
                    :part-of (s27x13 / 南部
                        :part (s27x14 / local-region
                            :name (s27x15 / name :op1 "加沙"))))
                :aspect state))
        :aspect state)
    :op2 (s27x16 / 来自-01
        :ARG0 (s27x17 / person :quant 1)
        :ARG1 (s27x18 / country
            :name (s27x19 / name :op1 "波兰"))
        :aspect state)
    :op3 (s27x20 / 来自-01
        :ARG0 (s27x21 / person :quant 1)
        :ARG1 (s27x22 / country
            :name (s27x23 / name :op1 "澳大利亚"))
        :aspect state)
    :op4 (s27x24 / 具有-01
        :ARG0 (s27x25 / person :quant 1)
        :ARG1 (s27x26 / 国籍
            :mod (s27x27 / 双重)
            :mod (s27x28 / and
                :op1 (s27x29 / nationality
                    :name (s27x30 / name :op1 "美国"))
                :op2 (s27x31 / nationality
                    :name (s27x32 / name :op1 "加拿大"))))
        :aspect state)
    :op5 (s27x33 / 来自-01
        :ARG0 (s27x34 / person
            :quant 3
            :ARG2-of (s27x35 / include-91
                :ARG1 (s27x36 / 工作者
                    :quant 2
                    :unit (s27x37 / 名)
                    :mod (s27x38 / 人道)
                    :ARG0-of (s27x39 / 遇难-01 :aspect state)
                    :ARG0-of (s27x40 / 服役-01
                        :place (s27x41 / armed-organization
                            :name (s27x42 / name :op1 "英国" :op2 "皇家" :op3 "海军" :op4 "陆战队"))
                        :mod (s27x43 / 曾)
                        :aspect state))))
        :ARG1 (s27x44 / country
            :name (s27x45 / name :op1 "英国"))
        :aspect state))

# ::snt 28
# sentence level graph:
(s28x1 / and
    :op1 (s28x2 / contrast-91
        :ARG1 (s28x3 / 要求-02
            :ARG0 (s28x4 / 家属
                :possessor (s28x5 / 工作者
                    :mod (s28x6 / 人道)
                    :mod (s28x7 / nationality
                        :name (s28x8 / name :op1 "澳大利亚"))))
            :ARG2 (s28x9 / 调查-01
                :ARG1 (s28x10 / truth-value
                    :polarity-of (s28x11 / 涉及-01
                        :ARG0 (s28x12 / 事件)
                        :ARG1 (s28x13 / 罪行
                            :mod (s28x14 / 战争))
                        :aspect state))
                :aspect process)
            :aspect performance)
        :ARG2 (s28x15 / 拒绝-01
            :ARG0 (s28x16 / 家属
                :possessor (s28x17 / 工作者
                    :mod (s28x18 / 人道)
                    :mod (s28x19 / and
                        :op1 (s28x20 / nationality
                            :name (s28x21 / name :op1 "美国"))
                        :op2 (s28x22 / nationality
                            :name (s28x23 / name :op1 "加拿大")))))
            :ARG1 (s28x24 / 接受-01
                :ARG0 s28x16
                :ARG1 (s28x25 / 道歉-01
                    :ARG0 (s28x26 / country
                        :name (s28x27 / name :op1 "以色列"))
                    :aspect performance)
                :aspect process)
            :aspect performance))
    :op2 (s28x28 / 要求-02
        :ARG0 s28x16
        :ARG2 (s28x29 / 展开-01
            :ARG1 (s28x30 / 调查-01
                :mod (s28x31 / 独立)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s28x32 / 要求-02
        :ARG0 s28x16
        :ARG1 (s28x33 / country
            :name (s28x34 / name :op1 "美国"))
        :ARG2 (s28x35 / 停止-01
            :ARG0 s28x33
            :ARG1 (s28x36 / 提供-01
                :ARG0 s28x33
                :ARG1 (s28x37 / 武器)
                :ARG2 s28x26
                :aspect process)
            :aspect process)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29x1 / and
    :op1 (s29x2 / 计划-01
        :ARG0 (s29x3 / international-organization
            :name (s29x4 / name :op1 "世界" :op2 "中央" :op3 "厨房"))
        :ARG1 (s29x5 / 协调-01
            :ARG0 s29x3
            :ARG1 (s29x6 / 供应-01
                :ARG0 s29x3
                :ARG1 (s29x7 / 粮食
                    :quant 340
                    :unit (s29x8 / 公吨))
                :ARG2 (s29x9 / 平民
                    :mod (s29x10 / local-region
                        :name (s29x11 / name :op1 "加沙")))
                :aspect process)
            :aspect process)
        :temporal (s29x12 / 原本)
        :aspect performance)
    :op2 (s29x13 / but-91
        :ARG2 (s29x14 / 折返-01
            :ARG1 (s29x15 / 船队
                :ord (s29x16 / ordinal-entity :value 2 :unit (s29x17 / 队))
                :mod (s29x18 / 货船)
                :ARG0-of (s29x19 / 前往-01
                    :ARG1 s29x10
                    :purpose (s29x20 / 运送-01
                        :ARG1 (s29x21 / 粮食
                            :mod (s29x22 / 救援))
                        :aspect process)
                    :aspect activity))
            :goal (s29x23 / country
                :name (s29x24 / name :op1 "塞浦路斯"))
            :temporal (s29x25 / date-entity :year 2024 :month 4 :day 3)
            :temporal (s29x26 / 后
                :op1 (s29x27 / 宣布-01
                    :ARG0 s29x3
                    :ARG1 (s29x28 / 暂停-01
                        :ARG0 s29x3
                        :ARG1 (s29x29 / 行动-01
                            :mod (s29x30 / 人道主义)
                            :place s29x10)
                        :aspect performance)
                    :aspect performance))
            :aspect performance))
    :op3 (s29x31 / identity-91
        :ARG1 (s29x32 / 粮食
            :quant (s29x33 / 约 :op1 240)
            :unit (s29x34 / 公吨)
            :ARG1-of (s29x35 / 运载-01
                :ARG0 s29x15
                :aspect activity))
        :ARG2 (s29x36 / 批
            :ord (s29x37 / ordinal-entity :value 2)
            :part (s29x38 / 粮
                :mod (s29x39 / 援助)))
        :aspect state)
    :op4 (s29x40 / identity-91
        :ARG1 (s29x41 / 粮食
            :quant 100
            :unit (s29x42 / 公吨)
            :ord (s29x43 / ordinal-entity :value 1 :unit (s29x44 / 批次)))
        :ARG2 (s29x45 / 批
            :mod (s29x46 / 那)
            :quant 1
            :ARG1-of (s29x47 / 卸下-01
                :temporal (s29x48 / 前
                    :op1 (s29x49 / 空袭-01
                        :mod (s29x50 / 本次)
                        :aspect performance))
                :path (s29x51 / 港口
                    :part (s29x52 / 北部
                        :part s29x10))
                :aspect performance))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x18)
               (s1x18 :overlap s1x11)
               (document-creation-time :before s1x1)
               (s1x1 :overlap s1x2)
               (s1x11 :overlap s1x20)
               (document-creation-time :before s2x1)
               (s2x1 :before s2x3)
               (document-creation-time :before s3x2)
               (s3x12 :after s3x2)
               (document-creation-time :before s3x12)
               (s3x2 :overlap s3x5)
               (s3x5 :overlap s3x6)
               (s3x2 :overlap s3x14)
               (s3x14 :overlap s3x15)
               (s3x15 :overlap s3x18)
               (s3x15 :overlap s3x22)
               (s3x2 :overlap s3x26)
               (s3x26 :overlap s3x31)
               (s3x2 :overlap s3x32)
               (s3x32 :overlap s3x33)
               (document-creation-time :before s4x2)
               (s4x2 :overlap s4x3)
               (s4x3 :overlap s4x7)
               (s4x3 :overlap s4x9)
               (s4x3 :before s4x12)
               (s4x12 :overlap s4x14)
               (s4x9 :overlap s4x11)
               (s4x2 :after s4x23)
               (s4x23 :overlap s4x28)
               (document-creation-time :before s5x7)
               (s5x7 :overlap s5x2)
               (s5x2 :before s5x8)
               (s5x8 :overlap s5x12)
               (s5x8 :overlap s5x14)
               (s5x14 :before s5x15)
               (document-creation-time :before s6x1)
               (s6x1 :after s6x12)
               (s6x1 :overlap s6x7)
               (document-creation-time :before s7x15)
               (s7x15 :overlap s7x1)
               (s7x1 :overlap s7x16)
               (s7x1 :overlap s7x4)
               (s7x1 :overlap s7x7)
               (document-creation-time :before s8x2)
               (s8x2 :overlap s8x18)
               (s8x24 :after s8x2)
               (s8x2 :before s8x8)
               (s8x2 :before s8x25)
               (s8x25 :before s8x26)
               (s8x26 :overlap s8x28)
               (s8x28 :overlap s8x29)
               (s8x29 :overlap s8x34)
               (s8x26 :overlap s8x36)
               (s8x36 :overlap s8x37)
               (s8x37 :overlap s8x39)
               (s8x26 :overlap s8x44)
               (s8x44 :overlap s8x45)
               (s8x8 :overlap s8x9)
               (s8x9 :overlap s8x14)
               (document-creation-time :before s9x1)
               (s9x1 :overlap s9x3)
               (s9x1 :overlap s9x8)
               (s9x1 :before s9x10)
               (document-creation-time :before s10x1)
               (s10x1 :overlap s10x6)
               (s10x6 :after s10x15)
               (s10x6 :after s10x16)
               (document-creation-time :overlap s11x1)
               (s11x1 :overlap s11x6)
               (s11x1 :overlap s11x15)
               (s11x15 :overlap s11x16)
               (s11x16 :overlap s11x17)
               (s11x16 :overlap s11x22)
               (document-creation-time :before s12x2)
               (s12x13 :after s12x2)
               (s12x2 :before s12x14)
               (s12x14 :overlap s12x16)
               (s12x16 :overlap s12x17)
               (s12x16 :overlap s12x20)
               (document-creation-time :before s13x1)
               (s13x15 :after s13x1)
               (s13x1 :overlap s13x6)
               (s13x6 :overlap s13x7)
               (s13x15 :overlap s13x16)
               (document-creation-time :before s14x1)
               (s14x1 :overlap s14x6)
               (s14x1 :overlap s14x10)
               (s14x1 :overlap s14x13)
               (s14x13 :overlap s14x14)
               (s14x1 :overlap s14x17)
               (s14x17 :overlap s14x19)
               (document-creation-time :before s15x2)
               (s15x13 :before s15x2)
               (s15x15 :before s15x18)
               (s15x2 :before s15x20)
               (s15x20 :overlap s15x26)
               (s15x20 :overlap s15x27)
               (s15x20 :overlap s15x22)
               (document-creation-time :before s16x2)
               (s16x2 :after s16x7)
               (s16x2 :overlap s16x10)
               (s16x2 :after s16x12)
               (document-creation-time :before s17x2)
               (s17x2 :overlap s17x6)
               (s17x6 :overlap s17x7)
               (s17x2 :before s17x9)
               (s17x9 :overlap s17x10)
               (s17x13 :before s17x9)
               (s17x14 :after s17x16)
               (s17x9 :overlap s17x21)
               (document-creation-time :before s18x2)
               (s18x2 :overlap s18x5)
               (s18x5 :overlap s18x6)
               (s18x2 :overlap s18x9)
               (s18x9 :overlap s18x13)
               (s18x9 :overlap s18x15)
               (document-creation-time :before s19x2)
               (s19x2 :before s19x8)
               (s19x8 :overlap s19x9)
               (s19x9 :overlap s19x13)
               (s19x2 :before s19x22)
               (s19x22 :overlap s19x28)
               (s19x28 :after s19x34)
               (s19x2 :before s19x37)
               (s19x37 :overlap s19x39)
               (s19x39 :overlap s19x40)
               (s19x40 :overlap s19x41)
               (s19x41 :overlap s19x44)
               (s19x37 :overlap s19x45)
               (s19x45 :overlap s19x46)
               (s19x37 :overlap s19x49)
               (s19x49 :overlap s19x50)
               (document-creation-time :before s20x1)
               (s20x1 :overlap s20x4)
               (s20x1 :before s20x15)
               (s20x15 :overlap s20x5)
               (s20x15 :overlap s20x20)
               (s20x15 :overlap s20x25)
               (document-creation-time :before s21x2)
               (s21x2 :before s21x10)
               (s21x10 :overlap s21x11)
               (s21x11 :overlap s21x12)
               (s21x11 :overlap s21x15)
               (s21x10 :overlap s21x20)
               (s21x20 :overlap s21x23)
               (s21x10 :overlap s21x26)
               (s21x26 :overlap s21x29)
               (s21x10 :overlap s21x32)
               (s21x32 :overlap s21x35)
               (s21x2 :overlap s21x7)
               (s21x2 :overlap s21x8)
               (document-creation-time :before s22x2)
               (s22x2 :overlap s22x4)
               (s22x2 :overlap s22x7)
               (s22x2 :overlap s22x11)
               (s22x11 :overlap s22x12)
               (document-creation-time :before s23x2)
               (s23x2 :before s23x4)
               (s23x4 :overlap s23x9)
               (s23x2 :overlap s23x18)
               (s23x2 :overlap s23x19)
               (s23x19 :overlap s23x21)
               (document-creation-time :before s24x2)
               (s24x2 :overlap s24x17)
               (s24x2 :before s24x19)
               (document-creation-time :before s25x1)
               (document-creation-time :before s26x11)
               (s26x11 :overlap s26x2)
               (s26x2 :overlap s26x12)
               (document-creation-time :before s27x2)
               (s27x2 :overlap s27x6)
               (s27x2 :overlap s27x10)
               (s27x1 :overlap s27x16)
               (s27x2 :overlap s27x16)
               (s27x2 :overlap s27x20)
               (s27x2 :overlap s27x24)
               (s27x2 :overlap s27x33)
               (s27x33 :overlap s27x39)
               (s27x39 :after s27x40)
               (document-creation-time :before s28x3)
               (s28x3 :overlap s28x9)
               (s28x9 :overlap s28x11)
               (s28x3 :overlap s28x15)
               (s28x15 :overlap s28x24)
               (s28x24 :after s28x25)
               (s28x3 :overlap s28x28)
               (s28x28 :overlap s28x29)
               (s28x29 :overlap s28x30)
               (s28x3 :overlap s28x32)
               (s28x32 :overlap s28x35)
               (s28x35 :overlap s28x36)
               (document-creation-time :before s29x25)
               (s29x25 :overlap s29x14)
               (s29x14 :after s29x27)
               (s29x27 :overlap s29x28)
               (s29x28 :overlap s29x29)
               (s29x14 :overlap s29x19)
               (s29x19 :overlap s29x20)
               (document-creation-time :before s29x2)
               (s29x2 :overlap s29x5)
               (s29x5 :overlap s29x6)
               (s29x2 :before s29x27)
               (s29x14 :overlap s29x35)
               (s29x35 :overlap s29x31)
               (document-creation-time :before s29x40)
               (s29x40 :after s29x47)
               (s29x47 :after s29x49))
    :modal ((root :modal author)
            (author :full-affirmative s1x1)
            (author :full-affirmative s1x2)
            (author :full-affirmative s1x11)
            (author :full-affirmative s1x20)
            (author :full-affirmative s2x1)
            (author :full-affirmative s2x3)
            (author :full-affirmative s3x2)
            (author :full-affirmative s3x5)
            (author :full-affirmative s3x6)
            (author :full-affirmative s3x12)
            (author :full-affirmative s3x14)
            (author :neutral-negative s3x15)
            (author :full-affirmative s3x18)
            (author :full-affirmative s3x22)
            (author :full-affirmative s3x26)
            (author :full-affirmative s3x31)
            (author :full-affirmative s3x32)
            (author :full-affirmative s3x33)
            (author :full-affirmative s4x2)
            (author :full-affirmative s4x3)
            (author :full-affirmative s4x7)
            (author :full-affirmative s4x11)
            (author :full-affirmative s4x12)
            (author :neutral-affirmative s4x14)
            (author :full-affirmative s4x23)
            (author :full-affirmative s4x28)
            (author :full-affirmative s5x2)
            (author :full-affirmative s5x8)
            (author :full-affirmative s5x12)
            (author :full-affirmative s5x14)
            (author :full-affirmative s5x15)
            (author :full-affirmative s6x1)
            (author :full-affirmative s6x12)
            (author :full-affirmative s7x1)
            (author :full-affirmative s7x4)
            (author :full-affirmative s7x7)
            (author :full-affirmative s7x8)
            (author :full-affirmative s7x13)
            (author :full-affirmative s7x16)
            (author :full-affirmative s8x2)
            (author :full-affirmative s8x7)
            (author :full-affirmative s8x8)
            (author :full-affirmative s8x9)
            (author :full-affirmative s8x14)
            (author :full-affirmative s8x18)
            (author :full-affirmative s8x24)
            (author :full-affirmative s8x25)
            (author :full-affirmative s8x26)
            (author :full-affirmative s8x28)
            (author :full-affirmative s8x29)
            (author :full-negative s8x34)
            (author :full-affirmative s8x36)
            (author :full-affirmative s8x37)
            (author :full-affirmative s8x39)
            (author :full-affirmative s8x44)
            (author :full-affirmative s8x45)
            (author :full-affirmative s9x1)
            (author :full-negative s9x3)
            (author :full-affirmative s9x8)
            (author :full-affirmative s10x1)
            (author :full-affirmative s10x6)
            (author :full-affirmative s10x15)
            (author :full-affirmative s10x16)
            (author :full-affirmative s11x1)
            (author :full-affirmative s11x6)
            (author :full-affirmative s11x9)
            (author :full-affirmative s11x15)
            (author :full-affirmative s11x16)
            (author :full-affirmative s11x17)
            (author :full-affirmative s11x22)
            (author :full-affirmative s12x2)
            (author :full-affirmative s12x13)
            (author :full-affirmative s12x14)
            (author :full-affirmative s12x16)
            (author :full-affirmative s12x17)
            (author :full-affirmative s12x20)
            (author :full-affirmative s13x1)
            (author :full-affirmative s13x6)
            (author :full-affirmative s13x7)
            (author :full-affirmative s13x15)
            (author :full-affirmative s13x16)
            (author :full-affirmative s14x1)
            (author :full-affirmative s14x6)
            (author :full-affirmative s14x10)
            (author :full-affirmative s14x13)
            (author :full-affirmative s14x14)
            (author :full-affirmative s14x17)
            (author :full-affirmative s14x19)
            (author :full-affirmative s15x2)
            (author :full-affirmative s15x15)
            (author :full-affirmative s15x18)
            (author :full-affirmative s15x20)
            (author :full-affirmative s15x22)
            (author :full-affirmative s15x26)
            (author :full-affirmative s15x27)
            (author :full-affirmative s16x2)
            (author :full-affirmative s16x7)
            (author :full-affirmative s16x10)
            (author :full-affirmative s16x12)
            (author :full-affirmative s17x2)
            (author :full-affirmative s17x6)
            (author :full-affirmative s17x7)
            (author :full-affirmative s17x9)
            (author :full-affirmative s17x10)
            (author :full-affirmative s17x14)
            (author :full-affirmative s17x16)
            (author :full-affirmative s17x21)
            (author :full-affirmative s18x2)
            (author :full-affirmative s18x5)
            (author :full-affirmative s18x6)
            (author :full-affirmative s18x9)
            (author :full-affirmative s18x15)
            (author :full-affirmative s19x2)
            (author :partial-affirmative s19x8)
            (author :partial-affirmative s19x9)
            (author :partial-affirmative s19x13)
            (author :partial-affirmative s19x22)
            (author :partial-affirmative s19x28)
            (author :full-affirmative s19x34)
            (author :full-affirmative s19x32)
            (author :full-affirmative s19x37)
            (author :full-affirmative s19x39)
            (author :full-affirmative s19x40)
            (author :full-affirmative s19x41)
            (author :full-affirmative s19x44)
            (author :full-affirmative s19x45)
            (author :full-affirmative s19x46)
            (author :full-affirmative s19x49)
            (author :full-affirmative s19x50)
            (author :full-affirmative s20x1)
            (author :full-affirmative s20x5)
            (author :full-affirmative s20x15)
            (author :full-affirmative s20x20)
            (author :full-affirmative s20x25)
            (author :full-affirmative s21x2)
            (author :full-affirmative s21x7)
            (author :full-affirmative s21x8)
            (author :full-affirmative s21x10)
            (author :full-affirmative s21x11)
            (author :full-affirmative s21x12)
            (author :full-affirmative s21x15)
            (author :full-affirmative s21x20)
            (author :full-affirmative s21x23)
            (author :full-affirmative s21x26)
            (author :full-affirmative s21x29)
            (author :full-affirmative s21x32)
            (author :full-affirmative s21x35)
            (author :full-affirmative s22x2)
            (author :full-affirmative s22x4)
            (author :full-affirmative s22x7)
            (author :full-affirmative s22x11)
            (author :full-affirmative s22x12)
            (author :full-affirmative s23x2)
            (author :full-affirmative s23x4)
            (author :full-affirmative s23x9)
            (author :full-affirmative s23x18)
            (author :full-affirmative s23x19)
            (author :full-affirmative s23x21)
            (author :full-affirmative s24x2)
            (author :full-affirmative s24x10)
            (author :full-affirmative s24x12)
            (author :full-affirmative s24x17)
            (author :full-affirmative s24x19)
            (author :full-affirmative s25x1)
            (author :full-affirmative s26x2)
            (author :full-affirmative s26x7)
            (author :full-affirmative s26x12)
            (author :full-affirmative s27x2)
            (author :full-affirmative s27x6)
            (author :full-affirmative s27x10)
            (author :full-affirmative s27x16)
            (author :full-affirmative s27x20)
            (author :full-affirmative s27x24)
            (author :full-affirmative s27x33)
            (author :full-affirmative s27x39)
            (author :full-affirmative s27x40)
            (author :full-affirmative s28x3)
            (author :full-affirmative s28x9)
            (author :neutral-affirmative s28x11)
            (author :full-affirmative s28x15)
            (author :full-affirmative s28x24)
            (author :full-affirmative s28x25)
            (author :full-affirmative s28x28)
            (author :full-affirmative s28x29)
            (author :full-affirmative s28x30)
            (author :full-affirmative s28x32)
            (author :full-affirmative s28x35)
            (author :full-affirmative s28x36)
            (author :full-affirmative s29x2)
            (author :full-affirmative s29x5)
            (author :full-affirmative s29x6)
            (author :full-affirmative s29x14)
            (author :full-affirmative s29x19)
            (author :full-affirmative s29x20)
            (author :full-affirmative s29x27)
            (author :full-affirmative s29x28)
            (author :full-affirmative s29x31)
            (author :full-affirmative s29x35)
            (author :full-affirmative s29x40)
            (author :full-affirmative s29x47)
            (author :full-affirmative s29x49))
    :coref ((s1x4 :same-entity s3x3)
            (s3x3 :same-entity s11x2)
            (s11x2 :same-entity s12x9)
            (s12x9 :same-entity s13x2)
            (s13x2 :same-entity s14x4)
            (s14x4 :same-entity s19x30)
            (s19x30 :same-entity s20x2)
            (s20x2 :same-entity s20x7)
            (s20x7 :same-entity s24x8)
            (s24x8 :same-entity s29x3)
            (s1x3 :same-entity s2x7)
            (s2x7 :same-entity s14x18)
            (s14x18 :same-entity s15x16)
            (s15x16 :same-entity s17x25)
            (s17x25 :same-entity s19x29)
            (s19x29 :same-entity s20x13)
            (s1x11 :same-event s2x1)
            (s2x1 :same-event s3x33)
            (s3x33 :same-event s4x7)
            (s4x7 :same-event s13x16)
            (s13x16 :same-event s21x12)
            (s21x12 :same-event s29x49)
            (s1x27 :same-entity s3x9)
            (s3x9 :same-entity s6x2)
            (s6x2 :same-entity s8x42)
            (s8x42 :same-entity s13x12)
            (s13x12 :same-entity s26x16)
            (s1x14 :same-entity s4x24)
            (s4x24 :same-entity s5x10)
            (s5x10 :same-entity s6x13)
            (s6x13 :same-entity s8x12)
            (s8x12 :same-entity s12x6)
            (s12x6 :same-entity s15x9)
            (s15x9 :same-entity s19x4)
            (s19x4 :same-entity s20x17)
            (s20x17 :same-entity s23x5)
            (s23x5 :same-entity s28x26)
            (s1x12 :same-entity s12x4)
            (s12x4 :same-entity s15x8)
            (s15x8 :same-entity s19x3)
            (s19x3 :same-entity s20x16)
            (s4x18 :same-entity s5x3)
            (s2x4 :same-entity s17x22)
            (s17x22 :same-entity s24x5)
            (s8x18 :same-event s9x10)
            (s3x6 :same-event s29x29)
            (s3x5 :same-event s29x28)
            (s3x2 :same-event s29x27)
            (s14x9 :same-entity s15x19)
            (s15x19 :same-entity s19x27)
            (s14x2 :same-entity s19x16)
            (s15x21 :same-entity s17x3)
            (s15x10 :same-entity s16x13)
            (s15x23 :same-entity s16x4)
            (s16x4 :same-entity s17x17)
            (s17x17 :same-entity s18x16)
            (s17x10 :same-event s21x35)
            (s21x35 :same-event s22x12)
            (s21x29 :same-event s22x4)
            (s21x23 :same-event s22x7)
            (s13x10 :same-entity s29x51)
            (s13x3 :same-entity s29x41)
            (s1x2 :same-event s2x1)
            (s10x12 :same-entity s9x4)
            (s5x16 :same-event s6x1))
)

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
  the gold has, you do not: identity-91 :ARG1 案; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; international-organization; international-organization :name name; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; name :op1 "国防军"; country :possessor armed-organization; country; country :name name; 车队 ... (22 more)
  you have, the gold does not: 案 :mod 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor organization; organization; organization :name name; identity-91 :ARG1 organization; identity-91 :ARG2 空袭-01; name :op2 "国防军"; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚 ... (4 more)
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: 身亡-01 :cause 袭击-01; 工作者 :unit 名; 名
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: 宣布-01 :ARG0 international-organization; international-organization; international-organization :name name; international-organization :polarity -; 行动-01 :mod 援助-01; 行动-01 :possessor international-organization; 指出-01 :ARG0 international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; 作为-02 :aspect state; and :op3 and; and; and :op1 表示-01 ... (12 more)
  you have, the gold does not: 宣布-01 :ARG0 organization; organization; organization :name name; 暂停-01 :ARG0 organization; 行动-01 :ARG0 organization; 行动-01 :topic 援助-01; 行动-01 :aspect activity; 暂停-01 :quote 宣布-01; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 指出-01 :ARG0 organization; 行为 :mod and; 作为-02 :aspect performance; 饶恕-01 :quote 指出-01 ... (12 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 导致-01 :ARG1 意外; 导致-01; 导致-01 :ARG0 以为-01; 以为-01 :ARG1 混入-01; 混入-01; 混入-01 :ARG0 成员; 成员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 and; but-91 :ARG2 坚持-01; identity-91 :reason 以为-01; 以为-01 :ARG1 混-03; 混-03; 混-03 :ARG0 成员; 成员 :mod 武装; 武装; have-org-role-92 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯" ... (2 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive :op2 and; and; and :op1 予以-01; 予以-01 :ARG0 country; and :op2 宣战-01; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and; consecutive :op3 爆发-01
  you have, the gold does not: consecutive :op2 予以-01; 予以-01 :ARG0 方面; 方面; 方面 :mod country; 反击-01 :ARG0 方面; 反击-01 :ARG1 发动-01; consecutive :op3 宣战-01; 宣战-01 :ARG0 方面; 宣战-01 :ARG1 armed-organization; consecutive :op4 爆发-01
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance
  you have, the gold does not: include-91 :ARG1 and; and; and :op1 封锁-01; 封锁-01 :aspect activity; and :op2 等; 等; include-91 :aspect state; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :place international-organization; 提供-01 :aspect activity; 身亡-01 :mod 已; 已; 身亡-01 :temporal 至; 至; 至 :op1 date-entity
  you have, the gold does not: 人员 :part international-organization; 提供-01 :aspect habitual; 身亡-01 :temporal date-entity
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: and :op1 通过-01; 参与-01 :ARG0 法官; 参与-01; 参与-01 :ARG1 审理-01; 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 灭绝-01 :aspect performance; 参与-01 :aspect performance; 通过-01 :mod 一致; and :op2 要求-02; 要求-02; 要求-02 :ARG0 法官; 要求-02 :ARG1 country ... (22 more)
  you have, the gold does not: 审理-01 :ARG0 法官; 罪 :mod 灭绝; 灭绝; 灭绝 :mod 种族; 通过-01 :manner 一致; 裁决-01 :mod 临时; 临时; 裁决-01 :ARG0 法官; 要求-01 :ARG0 裁决-01; 要求-01; 要求-01 :ARG1 country; 要求-01 :ARG2 and; 保证-01 :ARG0 country; 进入-01 :ARG1 物资 ... (26 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 发生-01 :ARG0 大饥荒; 发生-01 :ARG1 local-region; 写道-01 :aspect state
  you have, the gold does not: 面临-01 :polarity -; 危机 :topic 大饥荒; 发生-01 :ARG1 大饥荒; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; or :op1 营养不良-01; 营养不良-01
  you have, the gold does not: include-91 :aspect state; 死亡-01 :cause or; or :op1 良-01; 良-01; 良-01 :polarity -; 良-01 :ARG1 营养; 营养; 良-01 :aspect state; 脱水-01 :aspect state; 死亡-01 :quote 报告-01
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; identity-91 :ARG1 international-organization; international-organization; international-organization :name name; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; and :op2 致力于-01; 致力于-01 :ARG0 international-organization; 援助-01 :aspect performance; and; and :op1 难民; and :op2 灾民 ... (8 more)
  you have, the gold does not: identity-91 :ARG1 organization; organization; organization :name name; 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; have-role-91 :ARG1 individual-person; have-role-91 :aspect state; 致力于-01 :ARG0 组织; 提供-01 :ARG0 组织; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or ... (6 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: name :op1 "国防军"; country :possessor armed-organization; international-organization :possessor 汽车; international-organization; international-organization :name name; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; 投诉-01 :ARG0 international-organization; country; country :name name; name ... (10 more)
  you have, the gold does not: name :op2 "国防军"; 汽车 :possessor organization; organization; organization :name name; temporal-quantity :quant 2; 开火-01 :mod 曾; 曾; and :op2 投诉-01; 投诉-01 :ARG0 organization; 投诉-01 :temporal 立刻; 立刻; and :op3 要求-03; 要求-03; 要求-03 :ARG0 organization ... (6 more)
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 卸下-01 :ARG0 international-organization; international-organization; international-organization :name name; 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 北部 :part country-region; country-region; country-region :name name; 发生-01 :ARG0 空袭-01; temporal-quantity :quant 一; 一
  you have, the gold does not: 卸下-01 :ARG0 organization; organization; organization :name name; 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect process; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant 1; 发生-01 :ARG1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity; 前往-01 :aspect activity; 车队 :quant 1; 车队 :unit 个; 个 ... (3 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 组成-01 :ARG1 车队; 组成-01 :ARG0 汽车; 护送-01 :ARG1 货车; 护送-01 :aspect activity; 粮食 :mod 救援; 救援; 存放-01 :aspect process; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 军队 :possessor 导弹; 汽车 :part 车队; consecutive :op3 and; and :op1 移动-01; 存活-01 :aspect state; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; 呼救-01 :ARG1 上级
  you have, the gold does not: consecutive :op1 命中-01; 无人机 :part 导弹; 无人机 :possessor 军队; 命中-01 :temporal 后; 后; 后 :op1 and; consecutive :op2 移动-01; 存活-01 :aspect performance; 移动-01 :purpose and; and :op1 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect process; 呼救-01 :ARG2 上级
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor
  you have, the gold does not: 行驶-01 :ARG0 车; 行驶-01 :aspect activity
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 逃命-01 :aspect endeavor; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; 驶离-01 :ARG2 地点; consecutive :op2 身亡-01
  you have, the gold does not: and; and :op1 移动-01; 移动-01 :goal 汽车; 继续-01 :ARG0 幸存者; 逃命-01 :aspect process; and :op2 but-91; but-91; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点; and :op3 身亡-01
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 距离 :mod 整个; 整个; 逃离-01 :extent 距离; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎; 命中-01 :temporal 中; 中; 中 :op1 过程
  you have, the gold does not: 距离 :topic 逃离-01; 逃离-01 :aspect activity; 车 :mod 每; 每; 车 :mod 几乎; 车 :unit 辆; 命中-01 :temporal 过程; 辆; 车 :mod 其中; 其中
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91; contrast-91 :op1 得到-01; identity-91 :ARG2 发现-01; 发现-01 :ARG1 and; and :op1 混-03; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :aspect state; 停留-01 :ARG0 and; 停留-01 :ARG1 仓库; identity-91 :ARG1 得到-01; identity-91; identity-91 :ARG2 说法 ... (37 more)
  you have, the gold does not: and :op1 得到-01; identity-91 :ARG2 称-02; 称-02; 称-02 :ARG0 军队; 称-02 :ARG1 and; and :op1 发现-01; 发现-01 :ARG1 混-03; 人员 :mod 武装; 武装; 混-03 :aspect performance; 停留-01 :ARG1 and; and; 停留-01 :place 仓库; and :op3 离开-01 ... (21 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 指出-01 :ARG0 international-organization; international-organization; international-organization :name name; 指出-01 :ARG1 but-91; but-91; but-91 :ARG1 印有-01; 团体 :possessor 标志; 汽车 :possessor and; but-91 :ARG2 发动-01; 车队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; identity-91 :ARG1 去冲突地带
  you have, the gold does not: 指出-01 :ARG0 organization; organization; organization :name name; 指出-01 :ARG1 发动-01; 发动-01 :place 地带; 地带; 地带 :mod 去; 去; 地带 :mod 冲突; 冲突; identity-91 :ARG1 地带; identity-91 :aspect state; 控制-01 :ARG1 地带; 发动-01 :concession 印有-01 ... (4 more)
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 组织 :mod and; and; and :op1 调查-01; 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01; include-91; include-91 :ARG1 and ... (18 more)
  you have, the gold does not: 组织 :mod 调查; 调查; 组织 :mod 报导; 报导; identity-91 :aspect state; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :mod 空袭-01; 空袭-01 :ARG0 country; 具有-01 :aspect state; and :op3 空袭-01; ordinal-entity :unit 次 ... (16 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 相隔-00 :ARG0 位置; 空袭-01 :place 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 隔-00 :ARG0 implicit-argument; implicit-argument; 空袭-01 :place implicit-argument; 隔-00 :ARG1 位置; 隔-00 :ARG2 distance-quantity
  you have, the gold does not: 相隔-00 :ARG1 位置; 位置 :possessor 空袭-01; ordinal-entity :unit 次; 次; 相隔-00 :ARG2 空袭-01; ordinal-entity :unit 次; 次; 相隔-00 :extent distance-quantity; distance-quantity :unit 米; 米; 隔-00 :ARG1 空袭-01; 空袭-01; 空袭-01 :ord ordinal-entity; ordinal-entity :unit 次 ... (13 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: 地点 :place 道路; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 道路; 可用-01 :ARG0 道路; 可用-01; 可用-01 :purpose 援助-01; 援助-01; 援助-01 :aspect performance; 援助-01 :mod 人道主义; 可用-01 :aspect state ... (8 more)
  you have, the gold does not: 地点 :part 道路; ordinal-entity :value 2; ordinal-entity :unit 次; 次; 道路 :topic 援助; 援助; 援助 :mod 人道主义; 道路 :mod 可用; 可用; identity-91 :aspect state; 获-01 :source organization; organization; organization :name name; identity-91 :ARG1 organization ... (8 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 装备 :aspect process; 穿着-00 :aspect perfective; 工作者 :part international-organization; international-organization; international-organization :name name; facility :part city; name :op1 "代尔拜莱赫"; 抢救-01 :aspect performance; but-91 :op2 不治身亡-01; 不治身亡-01 :mod 全员; 全员; 不治身亡-01 :mod 最终
  you have, the gold does not: and; and :op1 移送-01; 工作者 :part organization; organization; organization :name name; 保护-01 :aspect process; 穿着-00 :aspect state; city :part facility; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; 抢救-01 :aspect process; and :op2 but-91; but-91 :ARG2 不治身亡-01 ... (1 more)
Sentence 25 (遗体 被 运 至 加沙 南部 的 医院 。)
  the gold has, you do not: 医院 :part 南部; 南部 :part local-region
  you have, the gold does not: 南部 :part 医院; local-region :part 南部
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员
  you have, the gold does not: contrast-91 :ARG1 运回-01; 人员 :part 遗体; 工作-01 :aspect habitual; 运回-01 :temporal date-entity; date-entity :year 2024; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 雇员
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: and :op1 person; person; person :mod country; person :quant 1; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 南部 :part local-region; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person; person ... (32 more)
  you have, the gold does not: and :op1 include-91; and :op1 identity-91; identity-91; identity-91 :ARG1 人; 人; 人 :quant 1; identity-91 :ARG2 人; 人; 人 :mod country; 原居-01 :ARG0 人; 原居-01; 原居-01 :place city; name :op2 "市"; 南部 :part city ... (49 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 要求-01 :ARG1 调查-01; 调查-01 :aspect performance; 要求-01 :aspect performance; and :op2 and; 工作者 :possessor 家属; and; 接受-01 :ARG0 道歉-01; 道歉-01 :aspect performance; and :op2 and; and ... (13 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 要求-03; 要求-03; 要求-03 :ARG0 家属; 家属 :possessor 工作者; 要求-03 :ARG1 调查-01; 调查-01 :aspect process; 要求-03 :aspect performance; contrast-91 :ARG2 and; 家属 :possessor 工作者; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; and :op2 要求-03; 要求-03 ... (9 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: 计划-01 :ARG0 international-organization; international-organization; international-organization :name name; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :mod 原本 ... (47 more)
  you have, the gold does not: 计划-01 :ARG0 organization; organization; organization :name name; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 organization; 粮食 :unit 公吨; 平民 :place local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :aspect endeavor; 折返-01 :ARG1 船队; 船队 :ord ordinal-entity ... (42 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 宣布-01(s3)); (发生-01(s3) :after 表示-01(s3)); (document-creation-time :before 发生-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (宣布-01(s3) :overlap 指出-01(s3)); (指出-01(s3) :overlap 饶恕-01(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-negative 饶恕-01(s3)); (author :full-affirmative 表示-01(s3)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 混入-01(s4)); (author :full-affirmative 导致-01(s4)); (author :full-affirmative 空袭-01(s4)); (反击-01(s5) :overlap 宣战-01(s5)) ... (191 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (空袭-01(s1) :overlap 遇袭-00(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (车队(s1) :same-entity 车队(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :before 发生-01(s3)); (宣布-01(s3) :before 暂停-01(s3)); (行动-01(s3) :overlap 援助-01(s3)); (document-creation-time :before 指出-01(s3)); (指出-01(s3) :before 饶恕-01(s3)); (饶恕-01(s3) :overlap 作为-02(s3)); (饶恕-01(s3) :overlap 袭击-01(s3)); (document-creation-time :before 表示-02(s3)); (表示-02(s3) :before 震惊-01(s3)); (document-creation-time :before 谴责-01(s3)); (谴责-01(s3) :before 空袭-01(s3)); (author :full-affirmative 行动-01(s3)); (author :full-affirmative 援助-01(s3)); (author :full-affirmative 饶恕-01(s3)); (author :full-affirmative 表示-02(s3)); (author :full-affirmative 震惊-01(s3)); (organization(s1) :same-entity organization(s3)); (空袭-01(s1) :same-event 事件(s3)); (空袭-01(s1) :same-event 空袭-01(s3)); (local-region(s1) :same-entity local-region(s3)); (document-creation-time :before 坚持-01(s4)) ... (209 more)

### Differences between run 2 and the gold

Sentence 1 (世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的)
  the gold has, you do not: identity-91 :ARG1 案; 案; identity-91 :ARG1 案; identity-91 :ARG2 遇袭-00; 遇袭-00 :ARG0 车队; international-organization :possessor 车队; identity-91 :ARG2 事件; 事件; 事件 :mod 空袭-01; 车队; international-organization :possessor 车队; international-organization; international-organization :name name; name :op1 "世界" ... (14 more)
  you have, the gold does not: identity-91 :ARG1 遇袭-00; 遇袭-00 :ARG1 车队; 车队 :possessor international-organization; identity-91 :ARG2 空袭-01; 空袭-01 :temporal date-entity; date-entity; date-entity :year 2024; date-entity :month 4; date-entity :day 1; date-entity :dayperiod 晚; 提供-01 :ARG0 车队
Sentence 2 (这场 袭击 致使 车队 的 7 名 人道 工作者 全员 身亡 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 身亡-01; 工作者 :unit "名"; have-cause-91 :ARG2 袭击-01
  you have, the gold does not: 身亡-01 :cause 袭击-01; 工作者 :unit 名; 名
Sentence 3 (事件 发生 后 ， 世界 中央 厨房 宣布 暂停 其 在 加沙 地带 的 人道 援助 行动 ， 并 指出 ， “ 将 粮食 作为 战争 武器 ” 以及 “ 对 )
  the gold has, you do not: international-organization :polarity -; 行动-01 :mod 人道; 行动-01 :possessor international-organization; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 作为-02; 作为-02 :aspect state; and :op2 袭击-01; and; 国 :possessor 领袖; 国 :part 世界; 谴责-01 :ARG1 事件; identity-91 :ARG1 事件 ... (4 more)
  you have, the gold does not: 暂停-01 :ARG0 international-organization; 行动-01 :ARG0 international-organization; 援助-01 :mod 人道; 宣布-01 :temporal 后; 发生-01 :ARG1 事件; 行为 :mod 作为-02; 作为-02 :aspect performance; 行为 :mod 袭击-01; 饶恕-01 :quote 指出-01; 领袖 :part 国; 国 :mod 世界; 表示-01 :ARG1 震惊-01; 震惊-01; 震惊-01 :ARG0 领袖 ... (4 more)
Sentence 4 (虽然 以色列 立刻 承认 责任 并 道歉 ， 但 以方 坚持 这次 空袭 是 因为 误 以为 车队 中 混入 了 哈马斯 武装 成员 而 导致 的 “ 不幸 意)
  the gold has, you do not: contrast-01; contrast-01 :op1 and; contrast-01 :op2 坚持-01; 坚持-01 :ARG0 country; 以为-01 :ARG0 country; 武装-01 :aspect performance; have-org-role-92 :ARG2 哈马斯; 哈马斯; 混入-01 :ARG1 车队
  you have, the gold does not: but-91; but-91 :ARG1 坚持-01; 坚持-01 :ARG0 方; 方; 方 :mod country; name :op1 "以"; 以为-01 :ARG0 方; have-org-role-92 :ARG2 armed-organization; armed-organization; armed-organization :name name; name; name :op1 "哈马斯"; 混入-01 :place 中; 中 ... (5 more)
Sentence 5 (2023 年 10 月 7 日 ， 哈马斯 发动 阿克萨 洪水 行动 ， 以色列 方面 随即 予以 反击 并 对 哈马斯 宣战 ， 以色列 — 哈马斯 战争 爆)
  the gold has, you do not: consecutive; consecutive :op1 发动-01; consecutive :op2 and; and :op1 予以-01; 予以-01 :ARG0 country; and :op2 宣战-01; 宣战-01 :ARG0 country; 宣战-01 :ARG1 and; consecutive :op3 爆发-01
  you have, the gold does not: and :op1 发动-01; and :op2 予以-01; 予以-01 :ARG0 方面; 方面; 方面 :mod country; 反击-01 :ARG0 方面; 予以-01 :temporal 随即; 随即; and :op3 宣战-01; 宣战-01 :ARG0 方面; 宣战-01 :ARG1 armed-organization; and :op4 爆发-01
Sentence 6 (此后 ， 由于 以色列 对 加沙 地带 进行 封锁 等 缘故 ， 加沙 地带 正 面临 人为 的 大 饥荒 。)
  the gold has, you do not: 面临-01 :aspect state; include-91 :ARG1 封锁-01; 封锁-01 :aspect performance
  you have, the gold does not: include-91 :ARG1 and; and; and :op1 封锁-01; 封锁-01 :aspect activity; and :op2 等; 等; 面临-01 :aspect activity
Sentence 7 (至 2024 年 4 月 2 日 ， 为 加沙 平民 提供 人道主义 援助 的 联合国 近东 巴勒斯坦 难民 救济 和 工程 处 （ 简称 UNRWA ） 已 )
  the gold has, you do not: 工作-01 :place international-organization; 简称-01 :aspect state; 平民 :place local-region; 提供-01 :aspect activity; 身亡-01 :mod 已; 已; 身亡-01 :temporal 至; 至; 至 :op1 date-entity
  you have, the gold does not: 人员 :part international-organization; 援助-01 :aspect habitual; 平民 :mod local-region; 提供-01 :aspect habitual; 身亡-01 :temporal date-entity
Sentence 8 (事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援)
  the gold has, you do not: 罪 :mod 灭绝-01; 灭绝-01; 灭绝-01 :ARG1 种族; 灭绝-01 :aspect performance; 犯下-01 :aspect performance; 审理-01 :aspect performance; 参与-01 :aspect performance; 通过-01 :mod 一致; and :op2 要求-02; 要求-02; 要求-02 :ARG0 法官; 要求-02 :ARG1 country; 要求-02 :ARG2 and; 进入-01 :ARG0 物资 ... (21 more)
  you have, the gold does not: 罪 :mod 灭绝; 灭绝; 灭绝 :mod 种族; 审理-01 :aspect activity; 参与-01 :aspect state; 裁决-01 :mod 临时; 临时; 通过-01 :manner 一致; 通过-01 :temporal temporal-quantity; 事发-01 :aspect performance; and :op2 要求-01; 要求-01; 要求-01 :ARG0 法官; 要求-01 :ARG1 country ... (32 more)
Sentence 9 (临时 裁决 中 写道 ： “ 加沙 不 是 正 面临 大饥荒 的 危机 ， 而是 正在 发生 大饥荒 。 ”)
  the gold has, you do not: identity-91 :ARG1 危机; identity-91; identity-91 :ARG2 大饥荒; 发生-01 :ARG0 大饥荒; 大饥荒; 发生-01 :ARG1 local-region; 写道-01 :aspect state
  you have, the gold does not: 面临-01 :polarity -; 危机 :topic 大饥荒; 发生-01 :ARG1 大饥荒; 写道-01 :aspect performance
Sentence 10 (据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。)
  the gold has, you do not: 死亡-01 :ARG0 or; identity-91 :aspect state
  you have, the gold does not: 死亡-01 :reason or; 营养不良-01 :aspect state; 脱水-01 :aspect state; 死亡-01 :quote 报告-01
Sentence 11 (世界 中央 厨房 是 由 著名 厨师 和 餐馆 老板 何塞 · 安德烈斯 创办 的 人道主义 组织 ， 致力 于 为 世界 各地 受到 自然 灾害 或 武装 冲)
  the gold has, you do not: and :op1 identity-91; 创办-01 :ARG0 person; person; person :name name; have-role-91 :ARG1 person; and :op2 致力于-01; 致力于-01 :ARG0 international-organization; 援助-01 :ARG1 食品; 援助-01 :aspect performance; and; and :op1 难民; and :op2 灾民; 影响-01 :ARG0 and; and ... (6 more)
  you have, the gold does not: 创办-01 :ARG0 individual-person; individual-person; individual-person :name name; have-role-91 :ARG1 individual-person; 致力于-01 :ARG0 组织; 提供-01 :ARG0 组织; 援助-01 :mod 食品; 援助-01 :aspect habitual; and :op1 灾民; and :op2 难民; 影响-01 :ARG0 or; or; or :op1 灾害; or :op2 冲突 ... (4 more)
Sentence 12 (事发 前 两天 ， 以色列 国防军 的 狙击手 曾 向 世界 中央 厨房 的 汽车 开火 ， 世界 中央 厨房 立刻 向 以色列 投诉 并 要求 保障 人道 工)
  the gold has, you do not: international-organization :possessor 汽车; temporal-quantity :quant 两; 两; and :op2 and; and; and :op1 投诉-01; country; country :name name; name; name :op1 "以色列"; and :op2 要求-01; 人员 :possessor 安全; 工作-01 :mod 人道; 工作-01 :aspect state ... (1 more)
  you have, the gold does not: 汽车 :possessor international-organization; 开火-01 :mod 曾; 曾; temporal-quantity :quant 2; and :op2 投诉-01; 投诉-01 :temporal 立刻; 立刻; and :op3 要求-01; 安全 :possessor 人员; 工作-01 :aspect habitual; 人员 :mod 人道; 保障-01 :aspect process
Sentence 13 (空袭 发生 前 一 小时 ， 世界 中央 厨房 从 加沙 地带 北部 港口 的 货船 卸下 约 100 公吨 用于 人道 主义 救援 的 粮食 。)
  the gold has, you do not: 救援-01 :aspect performance; 救援-01 :mod 主义; 主义; 主义 :topic 人道; 人道; 北部 :part country-region; country-region; country-region :name name; 发生-01 :ARG0 空袭-01; temporal-quantity :quant 一; 一
  you have, the gold does not: 救援-01 :mod 人道主义; 人道主义; 救援-01 :aspect process; 北部 :part local-region; local-region; local-region :name name; temporal-quantity :quant 1; 发生-01 :ARG1 空袭-01
Sentence 14 (尔后 ， 该 组织 的 一辆 运送 救援 物资 的 货车 在 一个 由 3 辆 汽车 组成 的 车队 的 护送 下 ， 前往 位于 代尔拜莱赫 的 用以 存放 )
  the gold has, you do not: consecutive; consecutive :op1 前往-01; 组织 :possessor 货车; 物资 :mod 救援-01; 救援-01; 救援-01 :aspect process; 粮食 :mod 救援-01; 救援-01; 救援-01 :aspect process; 存放-01 :aspect activity; 前往-01 :aspect activity; 车队 :quant 1; 车队 :unit 个; 个 ... (3 more)
  you have, the gold does not: 货车 :possessor 组织; 物资 :mod 救援; 救援; 粮食 :mod 救援; 救援; 存放-01 :aspect habitual; 组成-01 :ARG1 车队; 组成-01 :ARG0 汽车; 护送-01 :aspect activity; 前往-01 :temporal 尔后; 尔后; 前往-01 :aspect performance
Sentence 15 (在 车队 卸下 粮食 并 离开 仓库 后 ， 第一 辆 汽车 首先 被 以军 无人机 小型 精确 制导 导弹 命中 ， 存活 下来 的 人员 移动 到 第二 辆)
  the gold has, you do not: consecutive :op1 and; consecutive :op2 命中-01; 导弹 :mod 无人机; 制导 :mod 精确; 军队 :possessor 导弹; 汽车 :part 车队; consecutive :op3 and; and :op1 移动-01; 存活-01 :aspect state; 车 :part 车队; 移动-01 :purpose 逃跑-01; 逃跑-01 :aspect activity; 呼救-01 :ARG1 上级; 呼救-01 :aspect performance
  you have, the gold does not: consecutive :op1 命中-01; 导弹 :mod 精确; 导弹 :possessor 无人机; 无人机 :possessor 军队; 命中-01 :temporal 后; 后; 后 :op1 and; consecutive :op2 移动-01; 存活-01 :aspect performance; 移动-01 :purpose and; and :op1 逃跑-01; 逃跑-01 :ARG0 人员; 逃跑-01 :aspect process; 呼救-01 :ARG2 上级 ... (1 more)
Sentence 16 (第二 辆 车 在 行驶 了 数十 秒钟 后 也 被 导弹 命中 ， 离 第一 辆 汽车 被 击毁 的 位置 仅有 约 900 米 。)
  the gold has, you do not: 行驶-01 :aspect endeavor
  you have, the gold does not: 行驶-01 :ARG0 车; 行驶-01 :aspect activity
Sentence 17 (幸存者 移动 到 第三 辆 汽车 继续 逃命 ， 但 在 驶离 第二 辆 车 被 袭击 地点 约 1.6 公里 后 遭到 无人机 第三次 袭击 ， 车队 的 7)
  the gold has, you do not: contrast-91; contrast-91 :op1 移动-01; 移动-01 :ARG2 汽车; 逃命-01 :aspect endeavor; contrast-91 :op2 consecutive; consecutive; consecutive :op1 遭到-01; 遭到-01 :ARG0 汽车; 驶离-01 :ARG2 地点; consecutive :op2 身亡-01
  you have, the gold does not: and; and :op1 移动-01; 移动-01 :goal 汽车; 继续-01 :ARG0 幸存者; 逃命-01 :ARG0 幸存者; 逃命-01 :aspect process; and :op2 but-91; but-91; but-91 :ARG2 遭到-01; 遭到-01 :ARG0 幸存者; 袭击-01 :ARG1 幸存者; 驶离-01 :ARG0 幸存者; 驶离-01 :ARG1 地点; and :op3 身亡-01
Sentence 18 (整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。)
  the gold has, you do not: 逃离-01 :extent 距离; 逃离-01 :aspect performance; 车 :mod 每一辆; 每一辆; 每一辆 :mod 几乎
  you have, the gold does not: 距离 :topic 逃离-01; 逃离-01 :aspect activity; 车 :mod 每; 每; 车 :quant 1; 车 :unit 辆; 车 :mod 几乎; 辆; 车 :mod 其中; 其中
Sentence 19 (根据 以军 的 说法 ， 他们 得到 情报 称 当时 发现 有 一名 持有 枪械 的 武装 人员 混 在 该 货车 中 ， 该名 武装 人员 和 货车 停留 在)
  the gold has, you do not: contrast-91 :op1 得到-01; 发现-01 :ARG1 and; and :op1 混-03; 人员 :mod 武装-01; 武装-01; 武装-01 :aspect performance; 混-03 :place 货车; and :op2 停留-01; 停留-01 :ARG1 仓库; identity-91 :aspect state; identity-91 :ARG1 得到-01; identity-91; identity-91 :ARG2 说法; have-source-91 :ARG1 说法 ... (22 more)
  you have, the gold does not: and :op1 得到-01; 发现-01 :ARG1 混-03; 人员 :mod 武装; 武装; 混-03 :place 中; 中; 中 :op1 货车; have-source-91 :ARG1 得到-01; have-source-91 :ARG2 说法; 说法 :possessor 军队; and :op2 contrast-91; contrast-91 :ARG1 停留-01; 停留-01 :place 中; 中 ... (20 more)
Sentence 20 (世界 中央 厨房 指出 ， 即使 车队 汽车 的 车顶 和 侧面 清楚 印有 该 团体 的 标志 ， 以军 还是 在 受 他们 控制 的 “ 去 冲突 地带 （)
  the gold has, you do not: 团体 :possessor 标志; 汽车 :possessor and; 车队 :part 汽车; 车队; 发动-01 :place 去冲突地带; 去冲突地带; 控制-01 :ARG1 去冲突地带; 控制-01 :ARG0 军队; identity-91 :ARG1 去冲突地带
  you have, the gold does not: 标志 :possessor 团体; and :part 汽车; 汽车 :part 车队; 发动-01 :place 地带; 地带; 地带 :mod 去; 去; 地带 :mod 冲突; 冲突; 控制-01 :ARG1 地带; 控制-01 :ARG0 international-organization; identity-91 :ARG1 地带; but-91 :quote 指出-01
Sentence 21 (调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北)
  the gold has, you do not: 组织 :mod and; and :op1 调查-01; 调查-01 :aspect process; 报导-01 :aspect process; and :op2 报导-01; 报导-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 空袭-01; include-91 :ARG2 空袭-01; include-91; include-91 :ARG1 and; and; and :op1 空袭-01; 空袭-01 :place geographical-coordinate-entity ... (16 more)
  you have, the gold does not: 组织 :mod 调查-01; 组织 :mod 报导-01; 报导-01 :ARG1 具有-01; 具有-01; 具有-01 :ARG0 空袭-01; 具有-01 :ARG1 特征; 特征 :possessor 空袭-01; 空袭-01 :mod 精准; 空袭-01 :ARG0 country; 具有-01 :quote 报导-01; 具有-01 :aspect state; and :op3 and; and :op1 identity-91; identity-91 :ARG1 坐标 ... (35 more)
Sentence 22 (第二次 空袭 发生 位置 离 第一次 相隔 了 800 米 ， 第三次 空袭 离 第二次 的 位置 隔 了 1.6 公里 。)
  the gold has, you do not: 相隔-00 :ARG0 位置; 相隔-00 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; 相隔-00 :ARG2 distance-quantity; distance-quantity :unit "米"; 隔-00 :ARG0 implicit-argument; implicit-argument; 空袭-01 :place implicit-argument; 隔-00 :ARG1 位置; 隔-00 :ARG2 distance-quantity
  you have, the gold does not: 相隔-00 :ARG1 位置; ordinal-entity :unit 次; 次; 相隔-00 :ARG2 位置; 位置; 空袭-01 :place 位置; ordinal-entity :unit 次; 次; 相隔-00 :extent distance-quantity; distance-quantity :unit 米; 米; 隔-00 :ARG1 空袭-01; 空袭-01; 空袭-01 :ord ordinal-entity ... (5 more)
Sentence 23 (根据 联合国 人道 事务 协调 厅 （ OCHA ） ， 头 两次 遇袭 地点 的 道路 获 以色列 指定 为 “ 人道主义 援助 可用 道路 （ access)
  the gold has, you do not: and; and :op1 获-01; 地点 :place 道路; have-frequency-91 :ARG1 遇袭-00; have-frequency-91; have-frequency-91 :ARG2 2; have-frequency-91 :ord ordinal-entity; ordinal-entity :value 1; 道路; 可用-01 :ARG0 道路; 可用-01; 可用-01 :purpose 援助-01; 援助-01 :aspect performance; 可用-01 :aspect state ... (5 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 获-01; 道路 :mod 地点; 遇袭-00 :quant 2; 遇袭-00 :mod 头; 头; 道路 :mod 可用; 可用; 道路 :purpose 援助-01; 援助-01 :aspect process; have-source-91 :ARG1 获-01; contrast-91 :ARG2 have-place-91; ordinal-entity :unit 次; 次 ... (4 more)
Sentence 24 (世界 中央 厨房 的 7 名 穿着 保护 装备 的 人道 工作者 由 巴勒斯坦 红 新月 会 移送 到 代尔 拜莱赫 市 的 舒哈达 阿克萨 医院 进行 抢救 )
  the gold has, you do not: but-91 :op1 移送-01; 装备 :aspect process; 穿着-00 :aspect perfective; 移送-01 :ARG2 facility; facility :part city; name :op1 "代尔拜莱赫"; 抢救-01 :aspect performance; but-91 :op2 不治身亡-01; 不治身亡-01 :mod 全员; 全员; 不治身亡-01 :mod 最终
  you have, the gold does not: and; and :op1 移送-01; 保护-01 :aspect process; 穿着-00 :aspect state; 移送-01 :goal facility; city :part facility; name :op1 "代尔"; name :op2 "拜莱赫"; name :op3 "市"; 抢救-01 :ARG1 工作者; 抢救-01 :aspect process; and :op2 but-91; but-91 :ARG2 不治身亡-01; 不治身亡-01 :temporal 最终
Sentence 26 (4 月 3 日 ， 6 名 外籍 工作 人员 遗体 经 埃及 运回 原居国 ， 而 巴勒斯坦 雇员 则 葬 在 加沙 地带 。)
  the gold has, you do not: contrast-91 :op1 运回-01; 人员 :possessor 遗体; 工作-01 :aspect performance; 运回-01 :time date-entity; contrast-91 :op2 葬-00; 葬-00 :ARG0 雇员
  you have, the gold does not: contrast-91 :ARG1 运回-01; 遗体 :possessor 人员; 工作-01 :aspect habitual; 运回-01 :temporal date-entity; date-entity :year 2024; contrast-91 :ARG2 葬-00; 葬-00 :ARG1 雇员
Sentence 27 (遇难者 中 1 人 为 原居 于 加沙 南部 拉法 市 的 巴勒斯坦 人 ， 1 人 来自 波兰 ， 1 人 来自 澳大利亚 ， 1 人 具有 美国 和 加拿大)
  the gold has, you do not: include-91 :ARG1 and; and :op1 person; person :mod country; 居-02 :ARG0 person; 居-02; 居-02 :ARG1 city; city :part 南部; 居-02 :mod 原; 原; 居-02 :aspect state; and :op2 person; and :op3 person; and :op4 person; have-91 :ARG1 person ... (12 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 person; include-91 :ARG1 person; include-91 :ARG2 者; 者; 遇难-01 :ARG0 者; 遇难-01; 遇难-01 :aspect state; identity-91 :ARG2 人; 人; 人 :mod country; 居-01 :ARG0 人; 居-01 ... (22 more)
Sentence 28 (澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们)
  the gold has, you do not: and :op1 要求-01; 要求-01; 要求-01 :ARG0 家属; 工作者 :possessor 家属; 要求-01 :ARG1 调查-01; 调查-01 :aspect performance; 要求-01 :aspect performance; and :op2 and; and :op1 拒绝-01; 工作者 :possessor 家属; and; 接受-01 :ARG0 道歉-01; 接受-01 :aspect performance; and :op2 and ... (9 more)
  you have, the gold does not: and :op1 contrast-91; contrast-91; contrast-91 :ARG1 要求-02; 家属 :possessor 工作者; 要求-02 :ARG2 调查-01; 调查-01 :aspect process; contrast-91 :ARG2 拒绝-01; 家属 :possessor 工作者; 接受-01 :ARG0 家属; 接受-01 :ARG1 道歉-01; 接受-01 :aspect process; 调查-01 :aspect process; 展开-01 :aspect process; and :op3 要求-02 ... (6 more)
Sentence 29 (世界 中央 厨房 原本 计划 协调 供应 给 加沙 平民 340 公吨 粮食 ， 但 在 其 宣布 暂停 在 加沙 的 人道主义 行动 后 ， 第二 队 前往 )
  the gold has, you do not: and :op1 but-91; but-91 :ARG1 计划-01; 计划-01 :ARG1 consecutive; consecutive; consecutive :op1 协调-01; 协调-01 :aspect endeavor; consecutive :op2 供应-01; 粮食 :unit "公吨"; exist-91 :ARG2 平民; exist-91; exist-91 :ARG1 local-region; 供应-01 :aspect endeavor; 计划-01 :mod 原本; 折返-01 :ARG0 船队 ... (45 more)
  you have, the gold does not: and :op1 计划-01; 计划-01 :ARG1 协调-01; 协调-01 :ARG0 international-organization; 协调-01 :ARG1 供应-01; 供应-01 :ARG0 international-organization; 粮食 :unit 公吨; 平民 :mod local-region; 供应-01 :aspect process; 协调-01 :aspect process; 计划-01 :temporal 原本; and :op2 but-91; 折返-01 :ARG1 船队; 船队 :ord ordinal-entity; ordinal-entity :unit 队 ... (38 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before temporal-quantity(s1)); (temporal-quantity(s1) :contained 遇袭-00(s1)); (遇袭-00(s1) :overlap 空袭-01(s1)); (提供-01(s1) :overlap 援助-01(s1)); (author :full-affirmative 援助-01(s1)); (author :full-affirmative identity-91(s1)); (袭击-01(s2) :after 身亡-01(s2)); (author :full-affirmative 袭击-01(s2)); (发生-01(s3) :after 表示-01(s3)); (宣布-01(s3) :after 暂停-01(s3)); (发生-01(s3) :overlap 袭击-01(s3)); (发生-01(s3) :overlap 作为-02(s3)); (表示-01(s3) :overlap 谴责-01(s3)); (author :full-negative international-organization(s3)); (author :full-negative 饶恕-01(s3)); (document-creation-time :before 承认-01(s4)); (混入-01(s4) :overlap 武装-01(s4)); (道歉-01(s4) :overlap 坚持-01(s4)); (坚持-01(s4) :before 以为-01(s4)); (以为-01(s4) :after 混入-01(s4)); (以为-01(s4) :after 导致-01(s4)); (导致-01(s4) :overlap 空袭-01(s4)); (author :full-affirmative 承认-01(s4)); (author :full-affirmative 武装-01(s4)); (author :full-affirmative 混入-01(s4)); (author :full-affirmative 空袭-01(s4)); (发动-01(s5) :after 予以-01(s5)); (反击-01(s5) :overlap 宣战-01(s5)) ... (189 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 空袭-01(s1)); (document-creation-time :before identity-91(s1)); (identity-91(s1) :overlap 遇袭-00(s1)); (袭击-01(s2) :before 身亡-01(s2)); (车队(s1) :same-entity 车队(s2)); (遇袭-00(s1) :same-event 袭击-01(s2)); (document-creation-time :before 宣布-01(s3)); (宣布-01(s3) :overlap 暂停-01(s3)); (饶恕-01(s3) :overlap 作为-02(s3)); (饶恕-01(s3) :overlap 袭击-01(s3)); (宣布-01(s3) :overlap 表示-01(s3)); (表示-01(s3) :overlap 震惊-01(s3)); (宣布-01(s3) :overlap 谴责-01(s3)); (谴责-01(s3) :overlap 空袭-01(s3)); (author :full-affirmative 行动-01(s3)); (author :neutral-negative 饶恕-01(s3)); (author :full-affirmative 震惊-01(s3)); (international-organization(s1) :same-entity international-organization(s3)); (袭击-01(s2) :same-event 空袭-01(s3)); (local-region(s1) :same-entity local-region(s3)); (document-creation-time :before 坚持-01(s4)); (坚持-01(s4) :overlap identity-91(s4)); (identity-91(s4) :overlap 空袭-01(s4)); (identity-91(s4) :overlap 意外(s4)); (identity-91(s4) :before 以为-01(s4)); (以为-01(s4) :overlap 混入-01(s4)); (意外(s4) :overlap 导致-01(s4)) ... (237 more)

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
