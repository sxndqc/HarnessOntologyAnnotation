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
  - news: the Manchester Arena bombing, the 2024 花莲 earthquake, the Pope allowing blessings of same-sex couples, schools forcing uniforms during a cold wave, the launch of Apple Vision Pro, the 香港/深圳 rainstorm (黑雨, 极端情况), a Wikinews feature on 彩礼 bride prices, a Wikinews interview with a student retaking the DSE exam, the Israeli drone strike on the 世界 中央 厨房 convoy in 加沙;
  - wiki entries: a tabloid newspaper and its rumours, a video game, the US 3 美元 金币 coin, the 缅甸 civil war;
  - biographies, TV shows and stations, a TV episode, reality-show season summaries (天桥 骄子), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure, and do not swap in a verb that is not written.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence. Never write `multi-sentence` or a second graph.
    - Join the clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91` or `:cause`.
    - When a line has a 。 inside it, group the clauses by part: the top `and` gets one child per part, and each part with several clauses is its own `and`. Do not write a flat `and` with op1…op6. The gold wrote the top children as `:snt1`/`:snt2` (twice) or `:op1`/`:op2`.
    - **Group the clauses by subject, even with no 。**: clauses that share a new subject form a nested `and`.
      - A 开火 ， B 投诉 并 要求 … → `(and 开火 (and 投诉 要求))`.
      - X 宣布 … 并 指出 … ， 领袖 表示 … 并 谴责 … → `(and 宣布 指出 (and 表示 谴责))`.
      - A 要求 … ， B 拒绝 … ， 他们 要求 … 并 要求 … → `(and 要求 (and 拒绝 (and 要求 要求)))`.
  - **Define every variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:range` outside an ordinal-entity, `:time` outside a date-entity, `:participant`.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `or-91`, `range-entity`, `degree-entity`, `有-03`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital` or `城市` as an entity type.
    - A village (和平 村) → `human-settlement`. A hospital → `facility`. A street → `road`.
    - Two exceptions in the gold:
      - Coordinates (北纬 31.4118 ° 东经 34.3231 °) → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)`.
      - An elided repeated head ("第二次 是 …", "离 第一次 相隔") → `(implicit-predicate :ord …)` for an event, or `(implicit-argument :ord …)` for an entity.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write Arabic numbers in digits: 697 万 → `6970000`; 1,155 → `1155`.
      - Exception: when 万元 is written, it stays the unit: 5.6 万元 → `:quant 5.6 :unit (万元)`.
      - Numerals written in Chinese characters before a unit stayed word nodes: 一 小时 → `:quant (一) :unit (小时)`; 两天 → `:quant (两) :unit (天)`. But 一辆/一个 → `:quant 1`.
    - Fractions written in words stay word nodes: `(千分之二)`, `(三分之一 :mod (超过))`. Never turn them into a percentage-entity.
    - Latin letters used as a plain concept are written in lowercase: `(3d)`, `(unrwa)`, `(ocha)`, `(4k)`, `(ml)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(度)`. Copy symbols as written: `°C`.
    - Exception: an English gloss in brackets after a term → identity-91 to a lowercase hyphenated concept (three-dollar-piece, deconflicted-zone, accessible-road-for-humanitarian-aid), or to a second named entity for a book title or a person's name in Latin letters.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → two `:mod`. 贞孝节烈 牌坊 → one `:mod`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - Never glue tokens together:
      - not 收费电视 from 收费 电视, not 维生流水线 from 维生 流水线;
      - not 立法委员 from 立法 委员 → `(委员 :mod (立法))`;
      - not 人道主义 from 人道 主义 → `(主义 :topic (人道))`;
      - not 自古以来 from 自古 以来 → `(以来 :op1 (自古))`;
      - not 近年来 from 近年 来.
      - Exceptions in the gold: 总括而言, 袭击案, 一行人, 名侦探, 生命条, 岛上, 每小时 (from 每 小时), 副司长, 营养 不 良 → 营养不良-01, 每 一 辆 → (每一辆), and a quoted coined term with a gloss: “ 去 冲突 地带 （ deconflicted zone ） ” → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`.
    - **A long untokenized chunk is still analyzed into words**: “为了确保交通路线安全” → `:purpose (确保-01 :ARG1 (安全-01 :ARG0 (路线 :mod (交通))))`. Never write it as one concept.
    - Never split a single token: 各区, 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者 and 两年 后 → `(后 :op1 (两年))`.
      - Exceptions in the gold:
        - 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 多地 → `(地 :mod (多))`;
        - 反恐 → `(反-01 :ARG1 (恐))`;
        - 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of …)`;
        - 所在地 → `(地 :ARG1-of (所在-01 …))`.
  - A named person is `individual-person` or `person`; both are accepted. Bare `person` is used for 我们/我/你/您/他们, and for counted 人 in a list (1 人 来自 波兰 → `(person :quant 1 …)`).
  - **Never add a year, a month or other information that is not written, even when the year of the article is obvious.** Both runs added `:year 2024` to 4 月 3 日 again.
    - 12 月 18 日 → `(date-entity :month 12 :day 18)`, with no `:year`. 7 日 → `:day 7` only.
    - Only 同年/次年 + month get the year filled in.
    - A holiday is a named `festival`.
- **Modal triples. This is the most frequent error:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person first.
  - **Never use `:unspecified`.**
  - **Every event node gets its own modal triple**: relative clauses, purposes, complements, events inside `:temporal`, identity-91, have-mod-91, have-91, have-place-91, the role nodes and event nouns. Never give one to `and`, `consecutive`, `but-91`, `contrast-91`, or to a non-event node.
  - **Default: `(author :full-affirmative X)`. If the event has `:polarity -`, `(author :full-negative X)`.** The gold uses this even for:
    - the content of reporting verbs (宣布, 指出, 称, 表示, 认为, 强调, 回应, 教导, 写道, 报告 …);
    - a party's own claim or belief: 以军 的 说法 / 情报 称 …, 坚持 X 是 …, 误 以为 X → X is full-affirmative. It is not partial and not neutral;
    - the complements of 要求, 允许, 批准, 计划, 试图, 呼吁, 建议, 提醒, 指引, 希望 and 决定, and purposes;
    - the event under 是否 (truth-value) → full-affirmative;
    - events under deontic or permission modals in rules and policies: 可以 祝福 → full-affirmative; 不可 饶恕, 不 应 受到, 不能 强迫, 不 强制 → full-negative (not neutral-negative);
    - 易/容易 感冒, 宜 提供 and 或 影响 (may affect) → full-affirmative.
  - Future 将/将会 + verb → `partial-affirmative`.
  - Rumour, only with an explicit rumour word or a dubious tabloid source (据传, 传, X 引用 报导) → `partial-affirmative` for the reported events. The reporting verbs themselves stay `full-affirmative`.
  - `neutral-affirmative`, with no 可能 node:
    - epistemic 可能 (it is possible that);
    - 似乎 (多区 水浸 似乎 和 排洪 没有 直接 关系 → neutral-affirmative on the exist-91);
    - the content of 怀疑.
  - 不太 + verb → `partial-negative` with no polarity.
  - **无法/难以 + verb → `:polarity -` on the verb and `full-negative`** (two golds).
- **`:quote` depends on the genre. Both runs on the Gaza news wrote it; the gold did not.**
  - Only in the Manchester incident news did the gold put `:quote <reporting verb>` on the content events.
  - In tabloid retellings, `:quote` points to the speech verb (报导-01, 称-02), never to 引用-01.
  - Everywhere else, including other Wikinews news: no `:quote`. The content is just the ARG1 of the reporting verb.
- **Coreference: keep it minimal unless the document is a narrative about one referent. The runs keep over-chaining.**
  - News and encyclopedia documents had 0–8 coref triples in the gold, against 13–65 in the runs:
    - the HK rain news had 2, the Myanmar wiki 5, the earthquake news 0, the Pope news 0, the school-uniform news 4;
    - the Gaza convoy news had 8 (runs: 35 and 65): the attack across sentences (空袭 … 这场 袭击 … 本次 空袭), 事发 = the attack, 该 组织 → 世界 中央 厨房, and `(这次空袭 :subset-of 第二次空袭)`, `(这次空袭 :subset-of 第三次空袭)` for the whole attack and its single strikes.
    - Link only pronouns and anaphors (他, 其, 它, 他们, 自己, 当地, 该国, 该 组织, 二人) and the main event of the article to their referent, plus at most one or two other links.
    - Do NOT chain:
      - repeated proper names (香港 … 香港, 深圳 …, 缅军 …, 1027 行动 …, 方济各 …, 梵蒂冈 …, 世界 中央 厨房 …, 以色列 …, 加沙 …);
      - repeated common nouns (暴雨, 政府, 政变, 军政府, 学生, 学校, 校服, 车队, 工作者, 仓库, 车);
      - repeated events (启动 极端情况 …, 排洪 …, 宣布 暂停 …).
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
    - 上午/清晨/早上 with a clock time → `:dayperiod`; 2024 年 4 月 1 日 晚 → `:dayperiod (晚)`. 七时 许 → `:time (许 :op1 07h00m)`.
  - **Two times after 分别 为: N 则 警报 ， 分别 为 T1 及 T2 → `:temporal (and (date-entity …) (date-entity …))` on the event.** Not identity-91 on the noun.
  - **X 期间 → `:temporal (期间 :op1 X)`**; never drop 期间.
  - Historical periods → `:era`. 当地 时间 → `:timezone (时间 :mod (当地))`.
  - 事发 → 事发-01; 事发 时 → `:temporal (事发-01)`. 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 目前, 之后, 其后, 次年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 事先, 原本.
  - Time words with a date or event:
    - X 后 → `(后 :op1 X)`; X 前/之前/前夕 the same;
    - 截至 date → `(截至 :op1 date)`; **至 date → `(至 :op1 date)`**;
    - 自 X 以来 → `(以来 :op1 X)`;
    - 到 2022 年 → `(到 :op1 date)`.
  - **随着 X ， Y → Y is the root, with `:temporal (随着 :op1 X)`**; never an `and` of X and Y.
  - 在 X 时 / X 时 → `:temporal X`, with no 时 node. 在 暴雨 中 → `:temporal (暴雨)`, not `:place`. 过程 中 → `:temporal (中 :op1 (过程))`.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`. Never write `between` for a clock span.
  - A duration written as a number token and a unit token → temporal-quantity. Ages → `:age (temporal-quantity …)`.
  - Frequency: N 次 on one event → `:frequency N`.
  - **N 年 一 遇 (once in N years) → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`.** The interval is ARG3, never ARG2. 每年 → `:frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年)))`.
  - Ordinals:
    - 第三次 → `(ordinal-entity :value 3 :unit (次))`; 第二 辆 车 → `(车 :ord (ordinal-entity :value 2 :unit (辆)))`;
    - 首次/首个 → value 1;
    - 首批 → `:unit (批 :ord (首))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.** Use `-00` only when the lookup says "Not in PropBank" or the gold list below gives `-00`.
  - The runs wrote 半倒-00, 留置-00 and 排洪-00 without looking them up. All three have `-01` entries.
  - **Never replace or drop the written verb**:
    - 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`, not 跌-01.
    - 成 → 成-01; 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01.
    - 获得 以军 批准 的 路线 → `(路线 :ARG0-of (获得-01 :ARG1 (批准-01) :ARG2 以军))`; 按照 X → `:manner (按照-01 :ARG1 X)`.
  - Recorded senses:
    - **表示 (says) → 表示-01** (ARG2 the hearer). This includes 表示 震惊. 表示-02 means "X shows/means Y"; never use it for speech.
    - **认为 + clause → 认为-01.** 认为-02 only for "regard X as Y".
    - **形容 X (为/是) Y → 形容-03 (ARG1 X, ARG2 Y)**; 形容-01 with ARG2 also occurred.
    - Rain and water:
      - 降 暴雨 → `(降-01 :ARG1 (暴雨) :aspect state)`; 下 暴雨 → `(下-05 :ARG0 (暴雨))`.
      - 排洪-01.
      - 浸泡-01: ARG1 the thing soaked, ARG2 the liquid (洪水 浸泡 著 电梯 → ARG1 电梯, ARG2 洪水).
      - 水浸 → `(浸-01 :ARG2 (水) :aspect process)`.
    - 提早 N → `(提早-01 :ARG2 N)`. 联络 X 作 准备 → `(联络-01 :ARG2 (准备-02))`.
    - 致力于-01, 不治身亡-01, 长达-01, 印有-01, 刻有-01 (ARG1 the object, ARG2 what is carved, `:place (正面)`), 予以-01, 遭到-01, 用于-01, 用作-01, 用以-01, 简称-01, 离-02, 运-02, 运回-01, 作为-02, 移送-01, 卸下-01.
    - 位于 as a relative → `(Y :ARG0-of (位于-01 :ARG1 place))`. 位于 as a main clause → `(have-place-91 :ARG1 entity :ARG2 place)`.
    - 设-01, 设在-01, 售-01, 售出-01, 放上-01, 调往-01, 无意-01, 搭载-01, 配有-01, 高-02 (ARG1), 联合-01 (ARG0), 升级-02.
    - 隔-01 (一 河 之 隔 的 深圳 → `(深圳 :ARG0-of (隔-01 :ARG1 (河 :quant 1)))`). But for distances between places the gold wrote 相隔-00/隔-00: ARG0 one place, ARG1 the other place, ARG2 the distance-quantity.
    - **由 N 辆 汽车 组成 的 车队 → `(车队 :ARG0-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))`** (ARG0 the whole, ARG1 the parts).
    - 呼救-01: ARG1 the one called (上级), with `:instrument (无线电)`.
    - **视 X 为 Y → 视-01 (ARG0, ARG1 X, ARG2 Y)** (two golds); 视-02 also occurred.
    - **坚定-01 :ARG1 the thing that is firm** (新 声明 … 仍然 坚定).
    - 吸引-01 (ARG1 the attracted) or 吸引-02 (ARG2 the action).
    - **允许 X 做 Y → `(允许-01 :ARG1 (Y-event :ARG0 X))`**, with the permitted action as ARG1.
    - 容易/易 + verb → `(容易-01 :ARG0 person :ARG1 (感冒-01))`. 宜 + verb → `(宜-01 :ARG1 verb)`.
    - 接驳-01; 受伤-01 (ARG0, and ARG1 also occurred); 失联-00; 停驶-00; 外宿-00.
    - 受到 + a noun with no entry stays `(受到-01 :ARG1 (考究 :topic (道德)))`. But 受到 炸弹 袭击 → `(袭击-01 :ARG1 X :instrument (炸弹))`.
    - 要求:
      - 要求 + person + action → 要求-02 (ARG1 the person, ARG2 the action);
      - 要求 + action alone → 要求-01 (ARG1 the action);
      - never 要求-03.
    - 须-01 / 必须-01 for must. 需要-02 :ARG2 verb. 所需 → `(X :ARG1-of (需-01 :ARG0 …))`.
    - 原居 于 X → `(居-02 :ARG1 X :mod (原))`. 来自 X → `(来自-01 :ARG1 X)`. 具有 X 国籍 → `have-91`.
    - Tabloid: 指-02/称-02 for claims; 称-01 for naming.
    - TV episode: 指-02, 阻止-02, 认为-01/02, 表示-01.
    - Biography: 满-02, 了解-02, 评价-02, 呼吁-01 (ARG2 the action), 不再-01.
    - Video game: 看似-01, 所谓-01, 废弃-01; 含税 → include-91.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 穿着, 告吹, 考查, 失联, 一心.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01.
  - **Event nouns that have an entry are events:** 政变-01, 服务-01, 空袭, 袭击, 行动, 裁决, 调查, 改革, 声明-01 (as a verb), 哀悼, 庇护, 计划.
    - These stayed plain nouns: 人道 援助, 体检, 政审, 通知 (下达 通知, 接获 X 通知 → `(通知 :source X)`), 提醒 (发出 提醒), 评价, 指令, 指引, 证词, 授权, 决定 (做出 决定), 声明 (新 声明), 考究, 关注, 发言 (其 发言), 言论, 冲突 (爆发 冲突), 反攻, 攻势, 命令 (下达 命令).
    - **A verb with an entry used as a noun modifier is an event with its own aspect and modal triple**:
      - 救援 物资 → `(物资 :mod (救援-01 :aspect process))`;
      - 武装 成员/人员 → `(成员 :mod (武装-01 :aspect performance))`;
      - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`;
      - 攻击 命令 → `(命令 :mod (攻击-01))`;
      - 调查 报导 组织 → `(组织 :mod (and (调查-01) (报导-01)))`.
    - **A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.**
  - Light verb 进行 + an event noun → the noun is the predicate. 做出 决定 → `(决定-01 …)`. But in the HK gold, 作 and 作出 stayed verbs: 作 弹性 工作 安排 → `(作-01 :ARG1 (安排-01 …))`; 作出 要求 → `(作出-01 :ARG1 (要求-02))`.
  - Progressive 正/正在 → no node; `:aspect activity`.
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01 …). Idioms used as attributes → `:mod`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01.
- **开始/继续 + verb → the verb is the head and the aspectual verb hangs under it**: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))` (three golds). In one gold 开始 排洪 was just `(排洪-01 :aspect activity)`; and 移动 到 X 继续 逃命 → `:purpose (继续-01 :ARG1 (逃命-01))`.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`. **有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`.**
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument`. 使用 N 港元 搭建 → `(搭建-01 :manner (使用-01 :ARG1 (monetary-quantity …)))`.
  - **发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`.** 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - **面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`** (`:condition` also occurred). 面对-01 gets no ARG0.
  - **"X 是 … Y ， 致力 于 Z" (a second predicate after a comma with the same subject) → `(and (identity-91 …) (致力于-01 :ARG0 X …))`**, not a relative clause on Y.
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站). A company name includes 游戏/集团. A named war or operation → war: `(war :name "缅甸" "内战")`, `(war :name "1027" "行动")`.
  - **An abbreviation in brackets goes into the same name, not into identity-91**:
    - 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`;
    - UNOCHA → ops "…" "厅" "（" "UNOCHA" "）";
    - 人民 防卫军 （ PDF ） → ops "人民" "防卫军" "PDF".
    - In the Gaza gold, 简称 UNRWA → `:ARG1-of (简称-01 :ARG2 (unrwa))`, and （ OCHA ） → `:ARG1-of (identity-91 :ARG2 (ocha))`.
  - Quotation marks are not ops. Book-title marks 《 》: drop them, except in the tabloid newspaper text, in news (《 纽约时报 》) and in game titles.
  - A title after a surname is part of the name (三井 镇长).
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局), and so is one with its sub-body.
    - But a country + its army splits: 以色列 国防军 → `(armed-organization :name (name :op1 "国防军") :possessor-of (country "以色列"))`. 以军 → `(军队 :possessor-of (country "以色列"))`.
  - **Places inside places nest with `:part`, the smaller place as the parent**: `(医院 :part (南部 :part (local-region "加沙")))`, `(city "代尔拜莱赫" :part (中部 :part (local-region "加沙" "地带")))`, `(各区 :part (city "香港"))`. Writing a run of place tokens as one name ("花莲" "县" "秀林" "乡" "和平" "村") is also accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`.
  - A quoted term for a command is not a name.
- **Entity types:**
  - Languages → language. Companies → company. Channels and programs → broadcast-program. Shows, series, episodes and tours → show.
  - News media → newspaper. Facebook/Twitter → cultural-artifact. 维基百科 → organization. 天文台 → `(organization :name "天文台")`.
  - 联合国 agencies and international NGOs (世界 中央 厨房) → international-organization. Universities → university. 美术馆 → museum.
  - 梵蒂冈 → country. 天主教 / 罗马 天主教会 → religious-organization. 台湾 → country-region. 全 台 → `(region "全" "台")`. 加沙 → local-region. 欧洲 → continent.
  - Armed forces (缅军, 国防军, 若开军, 哈马斯) → military or armed-organization. 纳粹 → political-party. A named war → war. A named earthquake (恒春 地震) → earthquake. Elections, exams and named operations (阿克萨 洪水 行动) → event.
  - Government bodies (国会, 政府, 铸币局, 教育局 with a city name, 气象署, 港府) → government-organization. A plain 当局, 政府, 教育 部门 or 教育局 stays a word node (`(教育局 :place (city "广州"))`).
  - X 籍 (party membership) → `(political-party …)` as a modifier, not `nationality`. 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality "澳大利亚"))`.
- **Persons, roles, pronouns:**
  - An office: `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. -91 is also accepted. 教宗 → `:ARG3 (教宗)` with no ARG2. 联合国 法官/观察员 → `(法官 :ARG3-of (have-org-role-92 :ARG2 org))`.
  - Kinship → `have-rel-role-92 :ARG2 Y :ARG3 (妻子)`. Professional apposition → `have-role-91 :ARG3`; other appositions → identity-91.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`. 他们 → plural. 我们 → 1st plural.
    - **咱/咱们 → `(person :refer-person incl :refer-number plural)`.**
    - Non-human 它/此/这 → thing, or the clause variable.
    - A pronoun whose referent is in the same sentence is that referent's variable.
  - An omitted subject → no node. 两人 → `(人 :quant 2)`. X 等 人 → `:example (and X (等))`. "X 之一" → include-91.
  - **"遇难者 中 1 人 为 A ， 1 人 来自 B …" → `(include-91 :ARG1 (and (person :quant 1 …) (person :quant 1 :ARG0-of (来自-01 :ARG1 B)) …) :ARG2 (遇难者))`.** 其中 两名 X → `:ARG2-of (include-91 :ARG1 X)` on the group.
  - **An indefinite 多少/什么/任何 that is not a question stays a word node** (每个 人 捐 多少 → `:ARG1 (多少)`). `umr-unknown` only in real questions; 为何 → `(umr-unknown :ARG2-of (have-reason-91 :ARG1 event))`.
  - Agent nouns: keep single tokens whole (工作者, 考生, 网民, 返校生, 幸存者, 遇难者, 援助者). Split two-token phrases (同性恋 者 → `(者 :mod (同性恋))`) and 死者, 读者, 袭击者, 受害者, 负责人. 工作 人员 → `(人员 :ARG0-of (工作-01))`.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 每队, 时装周, 坏事, 首款, 返校生, 邻国, 剧中, 黑帮, 俯视图, 婚后, 陋习.
  - Subject-field modifiers → `:mod` (教育 专家 → `(专家 :mod (教育))`). Subject matter (庆典 活动, 管乐 大赛) → `:topic`.
  - Stative adjectives with an entry are events: 奇怪-01, 不同-01, 严重-01, 大-01, 著名-01, 众多-01, 异常-01 (ARG1), 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01.
    - Words with no entry as predicates → have-mod-91.
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 罕见 寒潮, 不幸 意外, 人为 的 大 饥荒). Verbs used as modifiers are events (see Senses).
  - **Degree words: write the word as a node.** 极为 普遍 → `(普遍-01 :degree (极为))`; 高 得 多 → `:degree (得多)`; 非常 非常 大 → `(雨势 :ARG1-of (have-degree-92 :ARG2 (非常)))`; 很 低 → `:mod (很)`. `:degree intensifier` occurred in earlier golds, but the recent golds wrote the word.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`; 新高 → `:ARG2 (高) :ARG3 (新)`. 最低 温 → `(温 :mod (低 :degree (最)))` also occurred.
  - 超过/不到 + a quantity: the gold wrote `(超过-01 :ARG1 (temporal-quantity …))` and `(不到-01 :ARG0 (percentage-entity …))` as the duration or quant. `:mod (超过)` on the number also occurred.
- **Reported speech:**
  - The content is the ARG1 of the reporting verb. 对/向 X 表示 → `:ARG2 X`.
  - X 引用 报导 → `(引用-01 :ARG1 (报导-01 :ARG1 content))`.
  - 据 X 报告/显示 → that verb is the root.
  - **据/根据 X with no verb → the root gets `:ARG1-of (have-source-91 :ARG2 X)`** (Gaza gold, twice). `:source X` occurred earlier.
  - 是否 X → truth-value. A question word → umr-unknown.
- **Discourse connectives:**
  - 因为/由于 X ，所以 Y → `(have-cause-91 :ARG1 Y :ARG2 X)`, and so does **因 X 而 Y**. Once the gold wrote 因为 X 而 死亡 as `(死亡-01 :ARG0 X)`.
  - **A 致使 B → `(have-cause-91 :ARG1 B :ARG2 A)`**, not `:cause` on the result.
  - **因/因为 X with no 所以 or 而 → `(Y :cause X)`**, not have-reason-91. A clause-final 所以 Y after reasons → `have-reason-91`.
  - **Keep 导致/造成 as the root verb**: A 导致 B → `(导致-01 cause result)`, never `:cause-of`. The gold numbered them ARG1 = cause and ARG2 = result. As a relative: 因 X 而 导致 的 意外 → `(意外 :ARG1-of (导致-01 :ARG0 X))`.
  - 受 X 影响 → `:cause (影响-01 :ARG0 X)`. "X 受 Y 影响 而 Z" → `(Z :cause (影响-01 :ARG0 Y))`.
  - Consequences listed right after an event (启动 极端情况 ， 学校 停课 ， 上班族 无需 上班; 遭遇 水浸 ， 人 被 困 ， 列车 停驶) → `(event :cause-of (and …))` (two cases in one gold).
  - 因此 → have-reason-91, or `:reason (thing)` when the cause is in the previous sentence.
  - **but-91: the clause after 但/然而/不过/还是 is `:ARG2`.**
    - **A sentence-initial 不过/但/然而 → `(but-91 :ARG2 whole-sentence)`**, with no ARG1 (the Pope gold kept it).
    - **"A ， 但 B" inside one sentence → `(but-91 :ARG1 A :ARG2 B)`. Never leave out ARG1 there.** In the Gaza gold, A ， 但 B was also written with `:op1`/`:op2` (but-91 / contrast-91).
    - 虽然 X ，但 Y → but-91.
    - **即使 X ， (还是) Y → `(but-91 :ARG1 X :ARG2 Y)`**, not `:concession`.
    - 大片 但 人口 稀少 的 领土 → `(领土 :mod (but-91 :op1 (大片) :op2 (稀少-01 …)))`.
  - 尽管 X (after the main clause) → `(have-concession-91 :ARG1 main :ARG2 X)` or `:concession X`.
  - **Two clauses about different subjects that contrast → `contrast-91`**, including inside reported content: 婚姻 只能 是 … ， 而 祝福 仪式 不 应 …; 教会 教导 A "不是 罪" ， 但 B 却 是 → `(教导-01 :ARG2 (contrast-91 :ARG1 … :ARG2 …))`; X 运回 … ， 而 Y 则 葬 在 … → contrast-91. Drop 则/却.
  - A plain linking 而 → `and`. 而是/而非 → `and-but`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`.
  - Purpose 为/为了/以 X → `:purpose`.
  - 除了 X 外 / X 外 的 Y → `:subtraction X`.
  - **例如/如 at the start of a sentence → `(have-example-91 :ARG2 clause)`**, with no ARG1 implicit-predicate.
  - **…，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))`** or `(whole :example …)`. Not 包括-01 and not include-91.
    - X 等 Y → `(Y :example X)`. `:example (and … (等))` and include-91 also occurred. 由于 X 等 缘故 → `:cause (缘故 :ARG2-of (include-91 :ARG1 X))`, with no 等 node.
  - 此外/另外/同时 at the start of a sentence → usually dropped.
  - `consecutive` only for marked sequences (随后/然后/之后/于是/随即), plot and incident narration (卸下 并 离开 后 ， 命中 ， 移动 …), and obvious sequences (受伤 送院; 联合 … 发起 进攻). Otherwise use `and`.
  - Between nouns: 和/及/、 → `and`; 或 → `or`.
- **Adverbs:**
  - Usually drop 并, 则, 也, 亦, 还, 就, 便, 终于. 都, 又 and 已 were kept as `:mod`.
  - Keep 曾, 同样, 甚至, 却, 只/只能/只有/仅, 均, **仍然/仍**, 一度, 全面, 全员, 原本 and 本人 as `:mod (word)`.
  - Time words → `:temporal` (最终, 后来, 当时, 一直, 随后, 后续, 近期, 事先, 过去, 立刻).
  - Manner words → `:manner` (亲自, 公开, 逐步, 直接, 重新, 及时, 适度, 强制, 一并, 正面, 稳定, 精确, 清楚). 一致 通过 → `:mod (一致)`.
  - Frequency words (经常, 通常, 每天, 多次) → `:frequency` (`:mod` also occurred).
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)`. With an event noun or an abstract thing → drop the 中/上. 混 在 货车 中 → `:place (货车)`.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A part of a place or object (香港 各区, 黄大仙 站 的 大堂, 港铁 站点, 火车站 出入口, 缅军 的 军队, 加沙 北部 港口) → `(part :part whole)`, e.g. `(各区 :part (city "香港"))`, `(港口 :part (北部 :part (加沙)))`. 掸邦 北部 → `(掸邦 :part (北部))` also occurred.
    - 车队 的 7 名 工作者 → `(工作者 :part (车队))`.
  - X 被 Y 的 位置/地点 → `(位置 :place-of (Y-event …))`.
  - 有 with a part of an object as its place → have-91 with `:place`.
  - Moving to a place → `:goal`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是 → identity-91 with `:polarity -`. 是 指 → identity-91.
    - "X 是 由 A 设计 的 Y" → the verb is the root.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)` on the product.
  - **有/拥有 with an owner → have-91 (ARG0/ARG1 as in the gold: `(have-91 :ARG0 军队 :ARG1 (and 盟友 资源))`), never exist-91 and never 有-03 or 拥有-01.** 具有 + an abstract feature (具有 X 的 特征) → exist-91 also occurred.
  - exist-91 for:
    - a bare place with something in it: 在 X 有 少数 分子 → `(exist-91 :ARG1 (分子 …) :place X)`;
    - **"A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`**.
  - 有 学校/有 学生 (some) → `(学校 :quant (有))`, with no have/exist node.
  - Passive 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)` with no 遭 node.
- **Quantities:** `:quant` and `:unit` go on the counted noun. 7 名 工作者 → `(工作者 :quant 7 :unit (名))`; 158.1 毫米 的 雨量 → `(雨量 :quant 158.1 :unit (毫米))`; 约 100 公吨 粮食 → `(粮食 :quant (约 :op1 100) :unit (公吨))`.
  - 约 N → `(约 :op1 N)`; N 以上 → `(以上 :op1 N)`.
  - Distances → `distance-quantity`. Earthquake magnitudes → `(seismic-quantity :quant 7.2 …)`. Percentages → percentage-entity. Temperatures → temperature-quantity.
  - 部分/许多/所有/多家/大部分 → `:mod` or `:quant`. 许多 村庄 和 城镇 → one `:quant (许多)` on the `and`.
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`.
  - 让/使/令 + person + verb → `(让-02/令-01 :ARG0 :ARG1 person :ARG2 verb)`.
  - Negation 不/未/没/无需 → `:polarity -`.
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`; 身亡-01 / 不治身亡-01 take `:ARG0`.
- **Demonstratives and possession:**
  - 此/这/该/这种/这场/这次 X → `(X :mod (word))`.
  - **X 的 Y → `(Y :possessor-of X)`.** This inverted form is in three golds (HK, Myanmar, Gaza: 车队 :possessor-of 世界中央厨房, 遗体 :possessor-of 人员, 家属 :possessor-of 工作者, 安全 :possessor-of 人员). `(Y :possessor X)` occurred in older golds.
  - Members → `:part`. Body parts → `:part-of`.
- **Aspect:** never use `achievement`.
  - A single completed event → `performance`.
  - Ongoing → `activity`.
  - States, identity, have-91/exist-91, 须-01, 认为, 教导 (as a doctrine), holding a post → `state`.
    - Scene descriptions with 着/著 (洪水 浸泡 著 电梯, 漂浮 着 杂物), 降 暴雨, 维持, 被 困, and statements of results (停驶) are also `state`. 面临 饥荒 → state.
  - Customary acts, policies and rules → `habitual`.
  - Attempts → `endeavor` (or `habitual` with 一直); the attempted, planned or future event → `process` or `performance`. Unfinished movement (行驶 了 数十 秒钟, 继续 逃命) → `endeavor`.
  - 水浸, 倾泻 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :contained X)`.
  - Generic or permanent states (五百年 一 遇, 位于, 一 河 之 隔, 来自 X, 具有 国籍) → `(present-reference :overlap X)`. States still true now (军队 仍然 强大, 实际 数字 更 高) → `(document-creation-time :overlap X)`.
  - News and encyclopedias: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it. In the war wiki the gold simply put almost every event under `(document-creation-time :before X)`. Plot summaries and incident narration: chain the main events of successive sentences.
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`.
    - A `:temporal` event → `(X :contained main)`.
    - A purpose → `(main :overlap sub)`.
    - Reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 5. The current notes already hold what you wrote from the earlier parts.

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
(s1x1 / and
    :op1 (s1x2 / identity-91
        :ARG1 (s1x3 / 牌坊
            :mod (s1x4 / 贞孝)
            :mod (s1x5 / 节烈))
        :ARG2 (s1x6 / 牌坊
            :quant 1
            :unit (s1x7 / 种))
        :aspect state)
    :op2 (s1x8 / identity-91
        :ARG1 s1x3
        :ARG2 (s1x9 / 产物
            :mod (s1x10 / 文化)
            :temporal (s1x11 / date-entity
                :era (s1x12 / 古代
                    :place (s1x13 / country
                        :name (s1x14 / name :op1 "中国")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2x1 / identity-91
    :ARG1 (s2x2 / 牌坊
        :mod (s2x3 / 贞孝)
        :mod (s2x4 / 节烈))
    :ARG2 (s2x5 / 产物
        :ARG1-of (s2x6 / 衍生-01
            :cause (s2x7 / 制度
                :mod (s2x8 / 旌表
                    :mod (s2x9 / 贞节))
                :place (s2x10 / 社会
                    :mod (s2x11 / 封建)
                    :place (s2x12 / country
                        :name (s2x13 / name :op1 "中国"))))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3x1 / have-reason-91
    :ARG1 (s3x2 / identity-91
        :ARG1 (s3x3 / 牌坊
            :mod (s3x4 / 贞孝)
            :mod (s3x5 / 节烈))
        :ARG2 (s3x6 / 奖励
            :ARG1-of (s3x7 / 用于-01
                :ARG2 (s3x8 / 表扬-01
                    :ARG1 (s3x9 / 行为
                        :ARG1-of (s3x10 / identity-91
                            :ARG2 (s3x11 / and
                                :op1 (s3x12 / 守节-01
                                    :ARG0 (s3x13 / 女性)
                                    :aspect habitual)
                                :op2 (s3x14 / 守孝-01
                                    :ARG0 s3x13
                                    :aspect habitual))
                            :aspect state))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :ARG2 (s3x15 / 看重-01
        :ARG0 (s3x16 / 社会
            :place (s3x17 / country
                :name (s3x18 / name :op1 "中国")))
        :ARG1 (s3x19 / and
            :op1 (s3x20 / 贞操
                :possessor (s3x21 / 妇女))
            :op2 (s3x22 / 孝义
                :possessor s3x21))
        :temporal (s3x24 / date-entity
            :era (s3x26 / 时代
                :mod (s3x25 / 封建)))
        :degree intensifier
        :aspect state))

# ::snt 4
# sentence level graph:
(s4x1 / have-reason-91
    :ARG1 (s4x2 / 区分-02
        :ARG1 (s4x3 / 牌坊
            :mod (s4x4 / 贞孝节烈))
        :ARG2 (s4x5 / 牌坊
            :mod (s4x6 / and
                :op1 (s4x7 / 贞节)
                :op2 (s4x8 / 贞寿)
                :op3 (s4x9 / 贞烈)
                :op4 (s4x10 / 节孝)
                :op5 (s4x11 / 节烈)
                :op6 (s4x12 / 等)))
        :aspect performance)
    :ARG2 (s4x13 / 不同-01
        :ARG0 (s4x14 / 事迹
            :mod (s4x15 / 生平)
            :possessor (s4x16 / 人士
                :mod (s4x17 / 每个)
                :ARG1-of (s4x18 / 表扬-01
                    :aspect performance)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x1 / and
    :op1 (s5x2 / but-91
        :ARG1 (s5x3 / 存在-01
            :ARG1 (s5x4 / 制度
                :mod (s5x5 / 旌表
                    :mod (s5x6 / 贞节)))
            :temporal (s5x7 / 前
                :op1 (s5x8 / date-entity
                    :era (s5x9 / 秦代)))
            :aspect state)
        :ARG2 (s5x10 / 追溯-02
            :ARG0 (s5x11 / 记载
                :ARG1-of (s5x12 / have-degree-91
                    :ARG2 (s5x13 / 早)
                    :ARG3 (s5x14 / 最))
                :ARG0-of (s5x15 / 有关-01
                    :ARG2 (s5x16 / 牌坊
                        :mod (s5x17 / 贞孝)
                        :mod (s5x18 / 节烈))
                    :aspect state))
            :ARG1 (s5x19 / date-entity
                :era (s5x20 / 明代))
            :aspect state))
    :op2 (s5x21 / 得到-01
        :ARG0 s5x16
        :ARG1 (s5x22 / 保证
            :mod (s5x23 / 法制))
        :temporal (s5x24 / date-entity
            :era (s5x25 / 明代))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x1 / 兴建-01
    :ARG1 (s6x2 / 牌坊
        :mod (s6x3 / 贞孝节烈))
    :temporal (s6x4 / date-entity
        :era (s6x5 / 代
            :mod (s6x6 / 明清)
            :quant 2))
    :place (s6x7 / 各地
        :part-of (s6x8 / country
            :name (s6x9 / name :op1 "中国")))
    :manner (s6x10 / 大肆)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7x1 / identity-91
    :ARG1 (s7x2 / 拨发-01
        :ARG0 (s7x3 / 当局
            :mod (s7x4 / 政府))
        :ARG1 (s7x5 / 银两)
        :purpose (s7x6 / 兴建-01
            :ARG1 (s7x7 / 牌坊
                :mod (s7x8 / 贞孝)
                :mod (s7x9 / 节烈))
            :aspect process)
        :temporal (s7x10 / date-entity
            :era (s7x11 / 清代))
        :aspect habitual)
    :ARG2 (s7x12 / 方法
        :quant 1
        :unit (s7x18 / 种)
        :mod (s7x13 / 其中)
        :purpose (s7x14 / 表扬-01
            :ARG0 (s7x15 / 朝廷)
            :ARG1 (s7x16 / 旌表
                :mod (s7x17 / 贞节))
            :aspect habitual))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x1 / have-reason-91
    :ARG1 (s8x2 / 设立-01
        :ARG0 (s8x3 / 当局
            :mod (s8x4 / 清代))
        :ARG1 (s8x6 / 节孝祠)
        :place (s8x7 / 各地
            :part-of (s8x8 / country
                :name (s8x9 / name :op1 "中国")))
        :temporal (s8x5 / 最后)
        :aspect performance)
    :ARG2 (s8x10 / 达到-01
        :polarity -
        :ARG0 (s8x11 / 银两
            :ARG1-of (s8x12 / 拨发-01
                :purpose (s8x13 / 建-01
                    :ARG1 (s8x14 / 牌坊)
                    :aspect process)
                :aspect performance))
        :ARG1 (s8x15 / 效果
            :topic (s8x16 / 彰显-01
                :ARG1 (s8x17 / and
                    :op1 (s8x18 / 守节-01
                        :aspect habitual)
                    :op2 (s8x19 / 守孝-01
                        :aspect habitual))
                :aspect process))
        :reason (s8x20 / 有限-01
            :ARG0 (s8x21 / 数目
                :possessor s8x11)
            :aspect state)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9x1 / 实行-01
    :ARG0 (s9x2 / government-organization
        :name (s9x3 / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9x4 / 旌表
        :mod (s9x5 / 贞节))
    :temporal (s9x6 / 后
        :op1 (s9x7 / 建立-01
            :ARG1 (s9x8 / country
                :name (s9x9 / name :op1 "中华民国"))
            :aspect performance))
    :aspect habitual)

# ::snt 10
# sentence level graph:
(s10x1 / but-91
    :ARG2 (s10x2 / 遭到-01
        :ARG0 (s10x3 / and
            :op1 (s10x4 / 风俗)
            :op2 (s10x5 / 习惯)
            :ARG0-of (s10x6 / 要求-01
                :ARG1 (s10x7 / 女性)
                :ARG2 (s10x8 / 恪守-01
                    :ARG0 s10x7
                    :ARG1 (s10x9 / 贞节)
                    :aspect process)
                :aspect state))
        :ARG1 (s10x10 / 冲击-01
            :ARG1 s10x3
            :aspect performance)
        :cause (s10x12 / and
            :op1 (s10x13 / 解放
                :mod (s10x14 / 女性))
            :op2 (s10x15 / 倡议
                :topic (s10x16 / 平等
                    :mod (s10x17 / 男女)))
            :ARG1-of (s10x18 / 引发-01
                :ARG0 (s10x19 / 运动
                    :mod (s10x20 / 新文化))
                :aspect performance))
        :temporal (s10x11 / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11x1 / 废除-01
    :ARG0 (s11x2 / government-organization
        :name (s11x3 / name :op1 "国民政府"))
    :ARG1 (s11x4 / 旌表
        :mod (s11x5 / 贞节))
    :temporal (s11x6 / 后
        :op1 (s11x7 / 执政-01
            :ARG0 s11x2
            :aspect state))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12x1 / 发现-01
    :ARG0 (s12x2 / government-organization
        :name (s12x3 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
    :ARG1 (s12x4 / 牌坊
        :mod (s12x5 / 贞孝)
        :mod (s12x6 / 节烈)
        :ord (s12x7 / ordinal-entity
            :value 1
            :unit (s12x8 / 座)
            :mod (s12x9 / 最后))
        :mod (s12x10 / 现存)
        :ARG1-of (s12x11 / 考证-01
            :ARG2 (s12x12 / 时间)
            :aspect performance)
        :place (s12x13 / country
            :name (s12x14 / name :op1 "中国")))
    :manner (s12x15 / 考查-00
        :ARG0 s12x2
        :aspect performance)
    :temporal (s12x16 / date-entity :year 2015)
    :aspect performance)

# ::snt 13
# sentence level graph:
(s13x1 / and
    :op1 (s13x2 / 位于-01
        :ARG0 (s13x3 / 牌坊
            :mod (s13x12 / 这)
            :unit (s13x13 / 座))
        :ARG1 (s13x4 / city-district
            :name (s13x10 / name :op1 "柳树" :op2 "村")
            :part-of (s13x5 / city-district
                :name (s13x11 / name :op1 "台源" :op2 "镇")
                :part-of (s13x6 / 县
                    :mod (s13x14 / 该))))
        :aspect state)
    :op2 (s13x7 / 建-01
        :ARG0 (s13x8 / 村民
            :mod (s13x15 / 当地))
        :ARG1 s13x3
        :affectee (s13x9 / individual-person
            :name (s13x20 / name :op1 "廖黄氏")
            :ARG1-of (s13x19 / identity-91
                :ARG2 (s13x17 / 寡妇
                    :ARG0-of (s13x18 / 守节-01
                        :aspect state))
                :aspect state))
        :temporal (s13x16 / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14x1 / and
    :op1 (s14x2 / 放上-01
        :ARG1 (s14x3 / 石匾)
        :place (s14x4 / 上
            :op1 (s14x5 / 牌坊))
        :aspect performance)
    :op2 (s14x6 / 刻有-01
        :ARG1 s14x3
        :ARG2 (s14x7 / 字
            :quant 4
            :ARG1-of (s14x8 / 题写-01
                :ARG0 (s14x9 / individual-person
                    :name (s14x10 / name :op1 "徐世昌")
                    :ARG1-of (s14x11 / have-org-role-91
                        :ARG2 (s14x12 / country
                            :name (s14x13 / name :op1 "中华民国"))
                        :ARG3 (s14x14 / 总统
                            :mod (s14x15 / 大)
                            :ord (s14x16 / ordinal-entity
                                :value 2
                                :unit (s14x19 / 任)))))
                :aspect performance)
            :ARG1-of (s14x17 / identity-91
                :ARG2 (s14x18 / string-entity :value "节励松筠")
                :aspect state))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15x1 / but-91
    :ARG1 (s15x2 / 不同-01
        :ARG0 (s15x3 / 形式
            :mod (s15x4 / 建筑))
        :reason (s15x5 / 地区
            :mod (s15x6 / 各))
        :degree downtoner
        :aspect state)
    :ARG2 (s15x7 / and
        :op1 (s15x8 / identity-91
            :ARG1 s15x3
            :ARG2 (s15x9 / 形式
                :mod (s15x10 / 牌楼))
            :frequency (s15x16 / 一般)
            :aspect state)
        :op2 (s15x11 / identity-91
            :ARG1 (s15x12 / 形式
                :mod (s15x17 / 建筑)
                :quant (s15x13 / 少数))
            :ARG2 (s15x14 / 形式
                :mod (s15x15 / 墓碑))
            :aspect state)))

# ::snt 16
# sentence level graph:
(s16x1 / and
    :op1 (s16x2 / identity-91
        :ARG1 (s16x3 / 字
            :quant 4
            :mod (s16x8 / 大)
            :ARG1-of (s16x9 / 用-01
                :frequency (s16x10 / 常)
                :place (s16x11 / 上面)
                :aspect habitual))
        :ARG2 (s16x4 / and
            :op1 (s16x6 / string-entity :value "钦旌节孝")
            :op2 (s16x7 / 等))
        :aspect state)
    :op2 (s16x5 / or
        :op1 (s16x12 / 记载-01
            :ARG1 (s16x13 / and
                :op1 (s16x14 / 资料
                    :mod (s16x15 / 相)
                    :mod (s16x16 / 节妇))
                :op2 (s16x17 / 事迹))
            :place (s16x18 / 其下)
            :aspect state)
        :op2 (s16x19 / 附-01
            :ARG1 (s16x20 / and
                :op1 (s16x21 / 对联
                    :mod (s16x22 / 相关))
                :op2 (s16x23 / 诗句))
            :place (s16x24 / 两侧)
            :aspect state)))

# ::snt 17
# sentence level graph:
(s17x1 / 兴建-01
    :ARG1 (s17x2 / 牌坊
        :mod (s17x6 / 贞孝节烈))
    :condition (s17x3 / 必须-01
        :ARG0 (s17x4 / 得到-01
            :ARG0 s17x2
            :ARG1 (s17x5 / 准许-01
                :ARG0 (s17x7 / 官方)
                :aspect performance)
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18x1 / consecutive
    :op1 (s18x2 / 掌控-01
        :ARG0 (s18x3 / 官
            :mod (s18x4 / 地方))
        :ARG1 (s18x5 / 程序
            :mod (s18x6 / 建造))
        :aspect habitual)
    :op2 (s18x7 / 报告-01
        :ARG0 s18x3
        :ARG2 (s18x8 / 督抚
            :mod (s18x9 / 直省))
        :temporal (s18x10 / 后
            :op1 (s18x11 / 查访-01
                :ARG0 s18x3
                :aspect habitual))
        :aspect habitual)
    :op3 (s18x12 / 奏请-00
        :ARG0 s18x3
        :ARG1 (s18x13 / 旌表)
        :ARG2 (s18x14 / government-organization
            :name (s18x15 / name :op1 "礼部"))
        :temporal (s18x16 / 上报-01
            :ARG0 s18x3
            :ARG2 s18x14
            :aspect habitual)
        :aspect habitual))

# ::snt 19
# sentence level graph:
(s19x1 / and
    :op1 (s19x2 / 允许-01
        :ARG0 (s19x3 / 政府)
        :ARG1 (s19x4 / and
            :op1 (s19x5 / 建-01
                :ARG0 (s19x6 / and
                    :op1 (s19x7 / 人
                        :mod (s19x8 / 旌表
                            :mod (s19x9 / 贞节))
                        :ARG1-of (s19x10 / 褒扬-01
                            :aspect performance))
                    :op2 (s19x11 / 家属)
                    :op3 (s19x12 / 同乡))
                :ARG1 (s19x13 / 坊)
                :affectee s19x7
                :aspect performance)
            :op2 (s19x14 / 立-01
                :ARG0 s19x6
                :ARG1 (s19x15 / 碑)
                :aspect performance))
        :temporal (s19x16 / 时期
            :mod (s19x17 / government-organization
                :name (s19x18 / name :op1 "北洋" :op2 "政府")))
        :aspect state)
    :op2 (s19x19 / 撰-00
        :ARG0 (s19x20 / 官员
            :mod (s19x21 / 地方))
        :ARG1 (s19x22 / 碑文)
        :manner (s19x23 / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20x1 / have-example-91
    :ARG1 (s20x2 / implicit-predicate)
    :ARG2 (s20x3 / 撰写-01
        :ARG0 (s20x4 / individual-person
            :name (s20x5 / name :op1 "黄绶")
            :ARG1-of (s20x6 / have-org-role-91
                :ARG2 (s20x7 / organization
                    :name (s20x8 / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20x9 / 检察长)))
        :ARG1 (s20x10 / 碑文)
        :affectee (s20x11 / individual-person
            :name (s20x12 / name :op1 "牛萧福贞")
            :ARG1-of (s20x13 / identity-91
                :ARG2 (s20x14 / 寡妇
                    :ARG1-of (s20x15 / 惨死-00
                        :place (s20x16 / city
                            :name (s20x17 / name :op1 "成都"))
                        :aspect performance))
                :aspect state))
        :temporal (s20x18 / date-entity
            :era (s20x19 / 民国
                :year 13
                :month 11))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21x1 / and
    :op1 (s21x2 / exist-91
        :ARG1 (s21x3 / 内
            :op1 (s21x4 / local-region
                :name (s21x5 / name :op1 "台金" :op2 "地区")))
        :ARG2 (s21x6 / 牌坊
            :mod (s21x7 / 贞孝)
            :mod (s21x8 / 节烈)
            :quant 10
            :unit (s21x9 / 座)
            :mod (s21x10 / 至少))
        :aspect state)
    :op2 (s21x11 / 列为-01
        :ARG1 (s21x12 / building
            :name (s21x13 / name :op1 "邱良功" :op2 "母" :op3 "节孝坊")
            :mod (s21x14 / 其中)
            :ARG0-of (s21x15 / 位于-01
                :ARG1 (s21x16 / county
                    :name (s21x17 / name :op1 "金门" :op2 "县"))
                :aspect state))
        :ARG2 (s21x18 / 古迹
            :mod (s21x19 / 国定))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x1 / 包括-01
    :ARG0 (s22x2 / 牌坊
        :mod (s22x3 / 其他)
        :mod (s22x4 / 有名)
        :mod (s22x5 / 贞孝)
        :mod (s22x6 / 节烈))
    :ARG1 (s22x7 / and
        :op1 (s22x8 / building
            :name (s22x9 / name :op1 "林氏" :op2 "贞孝坊")
            :ARG0-of (s22x10 / 位于-01
                :ARG1 (s22x11 / city-district
                    :name (s22x12 / name :op1 "大甲区")
                    :part-of (s22x13 / city
                        :name (s22x14 / name :op1 "台中市")))
                :aspect state))
        :op2 (s22x15 / building
            :name (s22x16 / name :op1 "黄氏" :op2 "节孝坊")
            :ARG0-of (s22x17 / 位于-01
                :ARG1 (s22x18 / 内
                    :op1 (s22x19 / park
                        :name (s22x20 / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :part-of (s22x21 / city
                            :name (s22x22 / name :op1 "台北市"))))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23x1 / 报道-01
    :ARG0 (s23x2 / newspaper
        :name (s23x3 / name :op1 "厦门" :op2 "晚报"))
    :temporal (s23x4 / date-entity :year 2013)
    :ARG1 (s23x5 / contrast-91
        :ARG1 (s23x6 / exist-91
            :ARG1 (s23x7 / 内
                :op1 (s23x8 / city
                    :name (s23x9 / name :op1 "厦门市")
                    :part-of (s23x10 / province
                        :name (s23x11 / name :op1 "福建省"))))
            :ARG2 (s23x12 / 牌坊
                :mod (s23x13 / 贞孝)
                :mod (s23x14 / 节烈)
                :quant 11
                :unit (s23x15 / 座)
                :mod (s23x16 / 总共))
            :temporal (s23x17 / 现在)
            :aspect state)
        :ARG2 (s23x18 / exist-91
            :ARG1 (s23x19 / province
                :name (s23x20 / name :op1 "湖南省"))
            :ARG2 (s23x21 / 牌坊
                :quant 1
                :unit (s23x22 / 座)
                :mod (s23x23 / 至少))
            :aspect state))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x1 / 认为-02
    :ARG0 (s24x2 / 社会
        :mod (s24x3 / 现代))
    :ARG1 (s24x4 / and
        :op1 (s24x5 / 束缚-01
            :ARG0 (s24x6 / 牌坊
                :mod (s24x7 / 贞节))
            :ARG1 (s24x8 / 自由
                :possessor (s24x9 / 女子))
            :aspect state)
        :op2 (s24x10 / identity-91
            :ARG1 s24x6
            :ARG2 (s24x11 / 糟粕
                :possessor (s24x12 / 社会
                    :mod (s24x13 / 封建)))
            :aspect state))
    :manner (s24x14 / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25x1 / 认为-02
    :ARG0 (s25x2 / 学者
        :mod (s25x3 / 现代))
    :ARG1 (s25x4 / and
        :op1 (s25x5 / identity-91
            :ARG1 (s25x6 / 贞节牌坊)
            :ARG2 (s25x7 / 工具
                :purpose (s25x8 / 炫耀-01
                    :ARG0 (s25x9 / 人家
                        :mod (s25x10 / 大户)
                        :mod (s25x11 / 富有))
                    :ARG1 (s25x12 / 地位
                        :mod (s25x13 / 显赫)
                        :possessor s25x9)
                    :aspect habitual))
            :aspect state)
        :op2 (s25x14 / 关怀-01
            :polarity -
            :ARG0 s25x9
            :ARG1 (s25x15 / 妇女
                :ARG0-of (s25x16 / 守节-01
                    :aspect state))
            :manner (s25x17 / 真正)
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1x2)
               (s1x2 :overlap s1x8)
               (document-creation-time :before s1x11)
               (s1x11 :overlap s1x8)
               (document-creation-time :overlap s2x1)
               (s2x1 :after s2x6)
               (document-creation-time :overlap s3x2)
               (s3x2 :overlap s3x7)
               (s3x7 :overlap s3x8)
               (s3x8 :overlap s3x12)
               (s3x12 :overlap s3x14)
               (document-creation-time :before s3x24)
               (s3x24 :overlap s3x15)
               (document-creation-time :overlap s4x2)
               (s4x2 :overlap s4x13)
               (s4x13 :overlap s4x18)
               (document-creation-time :before s5x8)
               (s5x8 :overlap s5x3)
               (document-creation-time :before s5x19)
               (s5x19 :overlap s5x10)
               (s5x10 :overlap s5x15)
               (document-creation-time :before s5x24)
               (s5x24 :overlap s5x21)
               (document-creation-time :before s6x4)
               (s6x4 :overlap s6x1)
               (document-creation-time :before s7x10)
               (s7x10 :overlap s7x2)
               (s7x2 :overlap s7x6)
               (s7x2 :overlap s7x1)
               (s7x1 :overlap s7x14)
               (document-creation-time :before s8x2)
               (s8x2 :after s8x10)
               (s8x10 :overlap s8x20)
               (s8x10 :overlap s8x11)
               (s8x12 :overlap s8x13)
               (s8x10 :overlap s8x16)
               (s8x16 :overlap s8x18)
               (s8x18 :overlap s8x19)
               (document-creation-time :before s9x1)
               (s9x1 :after s9x7)
               (document-creation-time :before s10x2)
               (s10x2 :before s10x10)
               (s10x2 :after s10x18)
               (s10x2 :overlap s10x6)
               (s10x6 :overlap s10x8)
               (document-creation-time :before s11x1)
               (s11x1 :after s11x7)
               (document-creation-time :before s12x16)
               (s12x16 :overlap s12x1)
               (s12x1 :overlap s12x15)
               (s12x1 :overlap s12x11)
               (document-creation-time :before s13x16)
               (s13x16 :overlap s13x7)
               (document-creation-time :overlap s13x2)
               (document-creation-time :before s14x2)
               (s14x2 :before s14x6)
               (s14x6 :after s14x8)
               (s14x6 :overlap s14x17)
               (document-creation-time :overlap s15x2)
               (s15x2 :overlap s15x8)
               (s15x8 :overlap s15x11)
               (document-creation-time :overlap s16x2)
               (s16x2 :overlap s16x9)
               (s16x2 :overlap s16x12)
               (s16x12 :overlap s16x19)
               (document-creation-time :overlap s17x1)
               (s17x1 :overlap s17x3)
               (s17x3 :overlap s17x4)
               (s17x4 :overlap s17x5)
               (document-creation-time :overlap s18x2)
               (s18x2 :before s18x7)
               (s18x7 :after s18x11)
               (s18x7 :before s18x12)
               (s18x12 :after s18x16)
               (document-creation-time :before s19x16)
               (s19x16 :overlap s19x2)
               (s19x2 :overlap s19x5)
               (s19x5 :overlap s19x14)
               (s19x5 :overlap s19x10)
               (s19x2 :overlap s19x19)
               (document-creation-time :before s20x18)
               (s20x18 :overlap s20x3)
               (s20x3 :after s20x15)
               (document-creation-time :overlap s21x2)
               (s21x2 :overlap s21x11)
               (s21x11 :overlap s21x15)
               (document-creation-time :overlap s22x1)
               (s22x1 :overlap s22x10)
               (s22x1 :overlap s22x17)
               (document-creation-time :before s23x4)
               (s23x4 :overlap s23x1)
               (s23x1 :before s23x6)
               (s23x1 :before s23x18)
               (document-creation-time :overlap s23x17)
               (document-creation-time :overlap s24x1)
               (s24x1 :overlap s24x5)
               (s24x5 :overlap s24x10)
               (document-creation-time :overlap s25x1)
               (s25x1 :overlap s25x5)
               (s25x5 :overlap s25x8)
               (s25x5 :overlap s25x14)
               (s25x14 :overlap s25x16))
    :modal ((root :modal author)
            (author :full-affirmative s1x2)
            (author :full-affirmative s1x8)
            (author :full-affirmative s2x1)
            (author :full-affirmative s2x6)
            (author :full-affirmative s3x2)
            (author :full-affirmative s3x7)
            (author :full-affirmative s3x8)
            (author :full-affirmative s3x12)
            (author :full-affirmative s3x14)
            (author :full-affirmative s3x15)
            (author :full-affirmative s4x2)
            (author :full-affirmative s4x13)
            (author :full-affirmative s4x18)
            (author :full-affirmative s5x3)
            (author :full-affirmative s5x10)
            (author :full-affirmative s5x15)
            (author :full-affirmative s5x21)
            (author :full-affirmative s6x1)
            (author :full-affirmative s7x2)
            (author :full-affirmative s7x6)
            (author :full-affirmative s7x1)
            (author :full-affirmative s7x14)
            (author :full-affirmative s8x2)
            (author :full-negative s8x10)
            (author :full-affirmative s8x12)
            (author :full-affirmative s8x13)
            (author :full-affirmative s8x16)
            (author :full-affirmative s8x18)
            (author :full-affirmative s8x19)
            (author :full-affirmative s8x20)
            (author :full-affirmative s9x1)
            (author :full-affirmative s9x7)
            (author :full-affirmative s10x2)
            (author :full-affirmative s10x6)
            (author :full-affirmative s10x8)
            (author :full-affirmative s10x10)
            (author :full-affirmative s10x18)
            (author :full-affirmative s11x1)
            (author :full-affirmative s11x7)
            (author :full-affirmative s12x1)
            (author :full-affirmative s12x15)
            (author :neutral-affirmative s12x11)
            (author :full-affirmative s13x2)
            (author :full-affirmative s13x7)
            (author :full-affirmative s13x18)
            (author :full-affirmative s13x19)
            (author :full-affirmative s14x2)
            (author :full-affirmative s14x6)
            (author :full-affirmative s14x8)
            (author :full-affirmative s14x17)
            (author :full-affirmative s15x2)
            (author :full-affirmative s15x8)
            (author :full-affirmative s15x11)
            (author :full-affirmative s16x2)
            (author :full-affirmative s16x9)
            (author :neutral-affirmative s16x12)
            (author :full-affirmative s16x19)
            (author :full-affirmative s17x1)
            (author :full-affirmative s17x3)
            (author :full-affirmative s17x4)
            (author :full-affirmative s17x5)
            (author :full-affirmative s18x2)
            (author :full-affirmative s18x7)
            (author :full-affirmative s18x11)
            (author :full-affirmative s18x12)
            (author :full-affirmative s18x16)
            (author :full-affirmative s19x2)
            (author :full-affirmative s19x5)
            (author :full-affirmative s19x10)
            (author :full-affirmative s19x14)
            (author :full-affirmative s19x19)
            (author :full-affirmative s20x3)
            (author :full-affirmative s20x15)
            (author :full-affirmative s21x2)
            (author :full-affirmative s21x11)
            (author :full-affirmative s21x15)
            (author :full-affirmative s22x1)
            (author :full-affirmative s22x10)
            (author :full-affirmative s22x17)
            (author :full-affirmative s23x1)
            (author :partial-affirmative s23x6)
            (author :partial-affirmative s23x18)
            (author :full-affirmative s24x1)
            (author :full-affirmative s24x5)
            (author :full-affirmative s24x10)
            (author :full-affirmative s25x1)
            (author :full-affirmative s25x5)
            (author :full-affirmative s25x8)
            (author :full-negative s25x14)
            (author :full-affirmative s25x16))
    :coref ((s1x3 :same-entity s2x2)
            (s2x2 :same-entity s3x3)
            (s3x3 :same-entity s4x3)
            (s4x3 :same-entity s5x16)
            (s5x16 :same-entity s6x2)
            (s6x2 :same-entity s7x7)
            (s7x7 :same-entity s8x14)
            (s2x7 :same-entity s5x4)
            (s5x4 :same-entity s7x16)
            (s7x16 :same-entity s9x4)
            (s9x4 :same-entity s11x4)
            (s7x3 :same-entity s8x3)
            (s9x2 :same-entity s19x17)
            (s12x4 :same-entity s13x3)
            (s7x6 :same-event s8x13)
            (s14x3 :same-entity s14x3)
            (s4x3 :same-entity s17x2)
            (s17x2 :same-entity s22x2)
            (s22x2 :same-entity s21x6)
            (s21x6 :same-entity s23x12)
            (s23x12 :same-entity s25x6)
            (s24x6 :same-entity s25x6)
            (s3x12 :same-event s8x18)
            (s3x14 :same-event s8x19)
            (s5x20 :same-entity s5x25)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / 牌坊
            :mod (s1m1 / 贞孝)
            :mod (s1m2 / 节烈))
        :ARG2 (s1q / 牌坊
            :quant 1
            :unit (s1u / 种))
        :aspect state)
    :op2 (s1j / identity-91
        :ARG1 s1p
        :ARG2 (s1c / 产物
            :mod (s1w / 文化)
            :temporal (s1d / date-entity
                :era (s1e / 古代
                    :place (s1k / country
                        :name (s1n / name :op1 "中国")))))
        :aspect state))

# ::snt 2
# sentence level graph:
(s2i / identity-91
    :ARG1 (s2p / 牌坊
        :mod (s2m1 / 贞孝)
        :mod (s2m2 / 节烈))
    :ARG2 (s2c / 产物
        :ARG1-of (s2d / 衍生-01
            :reason (s2z / 制度
                :mod (s2t / 贞节)
                :mod (s2j / 旌表)
                :mod (s2s / 社会
                    :mod (s2f / 封建)
                    :mod (s2g / country
                        :name (s2n / name :op1 "中国"))))
            :aspect state))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3h / have-reason-91
    :ARG1 (s3i / identity-91
        :ARG1 (s3p / 牌坊
            :mod (s3m1 / 贞孝)
            :mod (s3m2 / 节烈))
        :ARG2 (s3j / 奖励
            :ARG1-of (s3y / 用于-01
                :ARG2 (s3b / 表扬-01
                    :ARG1 (s3x / 行为
                        :mod (s3w1 / 守节)
                        :mod (s3w2 / 守孝)
                        :mod (s3f / 女性))
                    :aspect habitual)
                :aspect state))
        :aspect state)
    :ARG2 (s3k / 看重-01
        :ARG0 (s3s / 社会
            :mod (s3c / country
                :name (s3n / name :op1 "中国")))
        :ARG1 (s3a / and
            :op1 (s3z / 贞操
                :mod (s3q / 妇女))
            :op2 (s3r / 孝义))
        :degree intensifier
        :temporal (s3e / 时代
            :mod (s3d / 封建))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4q / 区分-02
        :ARG1 (s4p / 牌坊
            :mod (s4m / 贞孝节烈))
        :ARG2 (s4l / 牌坊
            :example (s4a / and
                :op1 (s4a1 / 贞节)
                :op2 (s4a2 / 贞寿)
                :op3 (s4a3 / 贞烈)
                :op4 (s4a4 / 节孝)
                :op5 (s4a5 / 节烈)
                :op6 (s4a6 / 等)))
        :aspect performance)
    :ARG2 (s4d / 不同-01
        :ARG0 (s4s / 事迹
            :mod (s4g / 生平)
            :possessor (s4r / 人士
                :mod (s4e / 每个)
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5b / but-91
    :ARG1 (s5c / 存在-01
        :ARG1 (s5z / 制度
            :mod (s5y1 / 贞节)
            :mod (s5y2 / 旌表))
        :temporal (s5y / 早于
            :op1 (s5q / date-entity
                :era (s5q1 / 秦代)))
        :aspect state)
    :ARG2 (s5a / and
        :op1 (s5t / 追溯-02
            :ARG0 (s5r / 记载
                :ARG1-of (s5h / have-degree-91
                    :ARG2 (s5e / 早)
                    :ARG3 (s5x / 最))
                :ARG0-of (s5w / 有关-01
                    :ARG2 (s5p / 牌坊
                        :mod (s5m1 / 贞孝)
                        :mod (s5m2 / 节烈))))
            :ARG1 (s5m / date-entity
                :era (s5m3 / 明代))
            :aspect state)
        :op2 (s5d / 得到-01
            :ARG0 s5p
            :ARG1 (s5g / 保证
                :mod (s5f / 法制))
            :temporal (s5n / 年间
                :op1 (s5k / date-entity
                    :era (s5k1 / 明代)))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6b / 兴建-01
    :ARG1 (s6p / 牌坊
        :mod (s6m / 贞孝节烈))
    :manner (s6d / 大肆)
    :place (s6g / 各地
        :part-of (s6c / country
            :name (s6n / name :op1 "中国")))
    :temporal (s6e / 二代
        :mod (s6f / 明清))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7i / identity-91
    :ARG1 (s7b / 拨发-01
        :ARG0 (s7g / 当局
            :mod (s7h / 政府))
        :ARG1 (s7y / 银两)
        :purpose (s7c / 兴建-01
            :ARG1 (s7p / 牌坊
                :mod (s7m1 / 贞孝)
                :mod (s7m2 / 节烈))
            :aspect process)
        :temporal (s7d / date-entity
            :era (s7d1 / 清代))
        :aspect habitual)
    :ARG2 (s7o / 方法
        :quant 1
        :unit (s7u / 种)
        :ARG1-of (s7k / include-91
            :ARG2 (s7m / 方法
                :quant 3
                :unit (s7v / 种)
                :purpose (s7e / 表扬-01
                    :ARG0 (s7t / 朝廷)
                    :ARG1 (s7j / 旌表
                        :mod (s7l / 贞节))
                    :aspect habitual))))
    :aspect state)

# ::snt 8
# sentence level graph:
(s8h / have-reason-91
    :ARG1 (s8s / 设立-01
        :ARG0 (s8d / 当局
            :mod (s8q / 清代))
        :ARG1 (s8j / 节孝祠)
        :place (s8g / 各地
            :part-of (s8c0 / country
                :name (s8n / name :op1 "中国")))
        :aspect performance)
    :ARG2 (s8a / 达到-01
        :ARG0 s8d
        :ARG1 (s8e / 效果
            :ARG1-of (s8z / 彰显-01
                :ARG1 (s8w / and
                    :op1 (s8w1 / 守节)
                    :op2 (s8w2 / 守孝))
                :aspect process))
        :polarity -
        :reason (s8l / 有限-01
            :ARG0 (s8m / 数目
                :mod (s8y / 银两
                    :ARG1-of (s8b / 拨发-01
                        :purpose (s8c / 建-01
                            :ARG1 (s8p / 牌坊)
                            :aspect process)
                        :aspect habitual)))
            :aspect state)
        :temporal (s8t / 最后)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9i / 实行-01
    :ARG0 (s9g / government-organization
        :name (s9n / name :op1 "北洋" :op2 "政府"))
    :ARG1 (s9j / 旌表
        :mod (s9k / 贞节))
    :temporal (s9h / 后
        :op1 (s9b / 建立-01
            :ARG1 (s9c / country
                :name (s9m / name :op1 "中华民国"))
            :aspect performance))
    :aspect habitual)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG2 (s10c / 遭到-01
        :ARG0 (s10x / 习惯
            :mod (s10f / 风俗)
            :ARG0-of (s10y / 要求-02
                :ARG1 (s10w / 女性)
                :ARG2 (s10z / 恪守-01
                    :ARG0 s10w
                    :ARG1 (s10j / 贞节)
                    :aspect state)
                :aspect state))
        :ARG1 (s10d / 冲击-01
            :ARG1 s10x
            :cause (s10q / 倡议
                :topic (s10a / and
                    :op1 (s10r / 解放-01
                        :ARG1 (s10n / 女性)
                        :aspect process)
                    :op2 (s10t / 平等-01
                        :ARG1 (s10o / 男女)
                        :aspect state))
                :ARG1-of (s10u / 引发-01
                    :ARG0 (s10v / 运动
                        :mod (s10k / 新文化))
                    :aspect performance))
            :aspect performance)
        :temporal (s10m / 不久)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11d / 废除-01
    :ARG0 (s11g / government-organization
        :name (s11n / name :op1 "国民政府"))
    :ARG1 (s11j / 旌表
        :mod (s11k / 贞节))
    :temporal (s11h / 后
        :op1 (s11e / 执政-01
            :ARG0 s11g
            :aspect state))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 考查-01
        :ARG0 (s12o / government-organization
            :name (s12n / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "湖南省" :op5 "衡阳县" :op6 "文物局"))
        :temporal (s12d / date-entity :year 2015)
        :aspect performance)
    :op2 (s12c / 发现-01
        :ARG0 s12o
        :ARG1 (s12p / 牌坊
            :mod (s12m1 / 贞孝)
            :mod (s12m2 / 节烈)
            :ord (s12r / ordinal-entity
                :value 1
                :unit (s12u / 座)
                :mod (s12z / 最后))
            :place (s12g / country
                :name (s12gn / name :op1 "中国"))
            :mod (s12x / 现存)
            :ARG1-of (s12k / 考证-01
                :ARG2 (s12t / 时间)
                :aspect state))
        :temporal s12d
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 位于-01
        :ARG0 (s13p / 牌坊
            :mod (s13z / 这座))
        :ARG1 (s13v / human-settlement
            :name (s13vn / name :op1 "柳树" :op2 "村")
            :part-of (s13t / human-settlement
                :name (s13tn / name :op1 "台源" :op2 "镇")
                :part-of (s13x / 县
                    :mod (s13y / 该))))
        :aspect state)
    :op2 (s13c / 建-01
        :ARG0 (s13m / 村民
            :mod (s13d / 当地))
        :ARG1 s13p
        :affectee (s13w / individual-person
            :name (s13wn / name :op1 "廖黄氏")
            :ARG1-of (s13i / identity-91
                :ARG2 (s13r / 寡妇
                    :ARG0-of (s13s / 守节-01
                        :aspect state))))
        :temporal (s13e / date-entity :year 1921)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / and
    :op1 (s14b / 放上-01
        :ARG1 (s14s / 石匾)
        :ARG2 (s14u / 上
            :op1 (s14p / 牌坊))
        :aspect performance)
    :op2 (s14c / 刻有-01
        :ARG1 s14s
        :ARG2 (s14z / 四字
            :mod (s14y1 / 节励)
            :mod (s14y2 / 松筠)
            :ARG1-of (s14d / 题写-01
                :ARG0 (s14x / individual-person
                    :name (s14xn / name :op1 "徐世昌")
                    :ARG1-of (s14h / have-org-role-91
                        :ARG2 (s14g / country
                            :name (s14gn / name :op1 "中华民国"))
                        :ARG3 (s14r / 总统
                            :mod (s14q / 大)
                            :ord (s14o / ordinal-entity :value 2 :unit (s14t / 任)))))
                :aspect performance))
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 不同-01
        :ARG0 (s15f / 形式
            :mod (s15j / 建筑))
        :reason (s15d / 地区
            :mod (s15e / 各))
        :degree downtoner
        :aspect state)
    :op2 (s15c / but-91
        :ARG2 (s15g / and
            :op1 (s15i / identity-91
                :ARG1 s15f
                :ARG2 (s15k / 形式
                    :mod (s15l / 牌楼))
                :frequency (s15m / 一般)
                :aspect state)
            :op2 (s15n / identity-91
                :ARG1 (s15o / 少数
                    :part s15f)
                :ARG2 (s15q / 形式
                    :mod (s15r / 墓碑))
                :aspect state))))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16i / identity-91
        :ARG1 (s16z / 字
            :quant 4
            :mod (s16d / 大)
            :mod (s16f / 常用)
            :place (s16g / 上面))
        :ARG2 (s16k / and
            :op1 (s16k1 / 钦)
            :op2 (s16k2 / 旌)
            :op3 (s16k3 / 节)
            :op4 (s16k4 / 孝)
            :op5 (s16k5 / 等))
        :aspect state)
    :op2 (s16o / or
        :op1 (s16r / 记载-01
            :ARG1 (s16s / and
                :op1 (s16s1 / 资料
                    :mod (s16s2 / 节妇)
                    :mod (s16s3 / 相))
                :op2 (s16s4 / 事迹))
            :place (s16t / 其下)
            :aspect process)
        :op2 (s16v / 附-01
            :ARG1 (s16w / and
                :op1 (s16w1 / 对联)
                :op2 (s16w2 / 诗句)
                :mod (s16x / 相关))
            :place (s16y / 两侧)
            :aspect process)))

# ::snt 17
# sentence level graph:
(s17b / 必须-01
    :ARG0 (s17c / 兴建-01
        :ARG1 (s17p / 牌坊
            :mod (s17m / 贞孝节烈))
        :condition (s17d / 得到-01
            :ARG0 s17p
            :ARG1 (s17e / 准许-01
                :ARG0 (s17f / 官方)
                :aspect performance)
            :aspect performance)
        :aspect process)
    :aspect state)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 掌控-01
        :ARG0 (s18o / 官
            :mod (s18d / 地方))
        :ARG1 (s18c / 程序
            :mod (s18e / 建造-01
                :aspect habitual))
        :aspect habitual)
    :op2 (s18k / consecutive
        :op1 (s18r / 报告-01
            :ARG0 s18o
            :ARG2 (s18m / 督抚
                :mod (s18n / 直省))
            :temporal (s18h / 后
                :op1 (s18q / 查访-01
                    :ARG0 s18o
                    :aspect habitual))
            :aspect habitual)
        :op2 (s18x / 奏请-00
            :ARG0 s18o
            :ARG1 (s18j / 旌表)
            :ARG2 (s18l / government-organization
                :name (s18ln / name :op1 "礼部"))
            :temporal (s18u / 上报-01
                :ARG0 s18o
                :ARG1 s18l
                :aspect habitual)
            :aspect habitual)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 允许-01
        :ARG0 (s19u / government-organization
            :name (s19un / name :op1 "北洋" :op2 "政府"))
        :ARG1 (s19x / and
            :op1 (s19p / 人
                :ARG1-of (s19e / 褒扬-01
                    :aspect performance)
                :mod (s19j1 / 贞节)
                :mod (s19j2 / 旌表))
            :op2 (s19q / 家属)
            :op3 (s19r / 同乡))
        :ARG2 (s19m / and
            :op1 (s19c / 建-01
                :ARG0 s19x
                :ARG1 (s19y / 坊)
                :affectee s19p
                :aspect process)
            :op2 (s19d / 立-01
                :ARG0 s19x
                :ARG1 (s19z / 碑)
                :aspect process))
        :temporal (s19t / 时期
            :mod s19u)
        :aspect performance)
    :op2 (s19f / 撰-00
        :ARG0 (s19h / 官员
            :mod (s19i / 地方))
        :ARG1 (s19n / 碑文)
        :manner (s19o / 亲)
        :aspect habitual))

# ::snt 20
# sentence level graph:
(s20h / have-example-91
    :ARG1 (s20i / implicit-predicate)
    :ARG2 (s20b / 撰写-01
        :ARG0 (s20p / individual-person
            :name (s20pn / name :op1 "黄绶")
            :ARG1-of (s20r / have-org-role-91
                :ARG2 (s20o / government-organization
                    :name (s20on / name :op1 "四川" :op2 "高等" :op3 "检察厅"))
                :ARG3 (s20j / 检察长)))
        :ARG1 (s20c / 碑文)
        :affectee (s20q / individual-person
            :name (s20qn / name :op1 "牛萧福贞")
            :ARG1-of (s20t / identity-91
                :ARG2 (s20w / 寡妇
                    :ARG0-of (s20d / 死-01
                        :manner (s20m / 惨)
                        :place (s20y / city
                            :name (s20yn / name :op1 "成都"))
                        :aspect performance))))
        :temporal (s20e / date-entity
            :era (s20f / 民国
                :year (s20g / 十三)
                :month (s20k / 十一)))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / exist-91
        :ARG1 (s21c / 内
            :op1 (s21d / 地区
                :mod (s21e / 台金)))
        :ARG2 (s21f / 牌坊
            :quant 10
            :unit (s21u / 座)
            :mod (s21t / 至少)
            :mod (s21m1 / 贞孝)
            :mod (s21m2 / 节烈))
        :aspect state)
    :op2 (s21g / 列为-01
        :ARG1 (s21h / 节孝坊
            :ARG1-of (s21i / include-91
                :ARG2 s21f)
            :ARG0-of (s21j / 位于-01
                :ARG1 (s21k / county
                    :name (s21kn / name :op1 "金门" :op2 "县"))
                :aspect state)
            :mod (s21l / 母
                :ARG3-of (s21q / have-rel-role-92
                    :ARG2 (s21n / individual-person
                        :name (s21nn / name :op1 "邱良功")))))
        :ARG2 (s21o / 古迹
            :mod (s21p / 国定))
        :mode expressive
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22b / 包括-01
    :ARG0 (s22p / 牌坊
        :mod (s22m1 / 贞孝)
        :mod (s22m2 / 节烈)
        :mod (s22o / 其他)
        :mod (s22y / 有名))
    :ARG1 (s22a / and
        :op1 (s22c / 贞孝坊
            :mod (s22e / 林氏)
            :ARG0-of (s22d / 位于-01
                :ARG1 (s22f / city-district
                    :name (s22fn / name :op1 "大甲区")
                    :part-of (s22g / city
                        :name (s22gn / name :op1 "台中市")))
                :aspect state))
        :op2 (s22h / 节孝坊
            :mod (s22i / 黄氏)
            :ARG0-of (s22j / 位于-01
                :ARG1 (s22k / 内
                    :op1 (s22l / park
                        :name (s22ln / name :op1 "二二八" :op2 "和平" :op3 "纪念" :op4 "公园")
                        :part-of (s22q / city
                            :name (s22qn / name :op1 "台北市"))))
                :aspect state)))
    :aspect state)

# ::snt 23
# sentence level graph:
(s23b / 报道-01
    :ARG0 (s23n / newspaper
        :name (s23nn / name :op1 "厦门" :op2 "晚报"))
    :ARG1 (s23c / contrast-91
        :ARG1 (s23d / exist-91
            :ARG1 (s23e / 内
                :op1 (s23f / city
                    :name (s23fn / name :op1 "厦门市")
                    :part-of (s23g0 / province
                        :name (s23gn / name :op1 "福建省"))))
            :ARG2 (s23h / 牌坊
                :quant 11
                :unit (s23u / 座)
                :mod (s23z / 总共)
                :mod (s23m1 / 贞孝)
                :mod (s23m2 / 节烈))
            :temporal (s23t2 / 现在)
            :aspect state)
        :ARG2 (s23g / exist-91
            :ARG1 (s23i / province
                :name (s23in / name :op1 "湖南省"))
            :ARG2 (s23j / 牌坊
                :quant 1
                :unit (s23v / 座)
                :mod (s23w / 至少))
            :aspect state))
    :temporal (s23t / date-entity :year 2013)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24b / 认为-02
    :ARG0 (s24s / 社会
        :mod (s24m / 现代))
    :ARG1 (s24a / and
        :op1 (s24c / 束缚-01
            :ARG0 (s24p / 牌坊
                :mod (s24j / 贞节))
            :ARG1 (s24f / 自由
                :possessor (s24g / 女子))
            :aspect state)
        :op2 (s24i / identity-91
            :ARG1 s24p
            :ARG2 (s24k / 糟粕
                :part-of (s24l / 社会
                    :mod (s24n / 封建)))
            :aspect state))
    :manner (s24o / 普遍)
    :aspect state)

# ::snt 25
# sentence level graph:
(s25b / 认为-02
    :ARG0 (s25s / 学者
        :mod (s25m / 现代))
    :ARG1 (s25a / and
        :op1 (s25i / identity-91
            :ARG1 (s25p / 贞节牌坊)
            :ARG2 (s25t / 工具
                :purpose (s25c / 炫耀-01
                    :ARG0 (s25h / 人家
                        :mod (s25f / 富有)
                        :mod (s25g / 大户))
                    :ARG1 (s25d / 地位
                        :possessor s25h
                        :mod (s25j / 显赫))
                    :aspect habitual))
            :aspect state)
        :op2 (s25e / 关怀-01
            :ARG0 s25p
            :ARG1 (s25w / 妇女
                :ARG0-of (s25x / 守节-01
                    :aspect state))
            :polarity -
            :manner (s25y / 真正)
            :aspect state))
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1j)
               (document-creation-time :before s1d)
               (s1d :overlap s1j)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2d)
               (document-creation-time :before s3k)
               (s3k :overlap s3i)
               (s3i :overlap s3y)
               (s3y :overlap s3b)
               (document-creation-time :overlap s4q)
               (s4q :overlap s4d)
               (s4q :overlap s4b)
               (document-creation-time :before s5c)
               (document-creation-time :before s5q)
               (document-creation-time :before s5m)
               (document-creation-time :before s5k)
               (s5q :overlap s5c)
               (s5m :overlap s5t)
               (s5k :overlap s5d)
               (document-creation-time :before s6b)
               (document-creation-time :before s7b)
               (document-creation-time :before s7d)
               (s7d :overlap s7b)
               (s7b :overlap s7c)
               (s7b :overlap s7i)
               (s7i :overlap s7e)
               (document-creation-time :before s8a)
               (s8a :after s8s)
               (s8a :overlap s8l)
               (s8a :overlap s8z)
               (s8b :overlap s8c)
               (s8a :after s8b)
               (document-creation-time :before s9i)
               (s9i :before s9b)
               (document-creation-time :before s10c)
               (s10c :overlap s10d)
               (s10c :overlap s10y)
               (s10y :overlap s10z)
               (s10d :before s10u)
               (s10d :overlap s10r)
               (s10d :overlap s10t)
               (document-creation-time :before s11d)
               (s11d :before s11e)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (s12b :overlap s12c)
               (s12c :overlap s12k)
               (document-creation-time :overlap s13b)
               (document-creation-time :before s13e)
               (s13e :overlap s13c)
               (s13c :overlap s13s)
               (document-creation-time :before s14b)
               (s14b :overlap s14c)
               (s14c :before s14d)
               (document-creation-time :overlap s15b)
               (s15b :overlap s15i)
               (s15i :overlap s15n)
               (document-creation-time :overlap s16i)
               (s16i :overlap s16r)
               (s16i :overlap s16v)
               (document-creation-time :overlap s17b)
               (s17b :overlap s17c)
               (s17c :after s17d)
               (s17d :overlap s17e)
               (document-creation-time :before s18b)
               (s18b :overlap s18r)
               (s18q :after s18r)
               (s18r :after s18x)
               (s18u :after s18x)
               (s18b :overlap s18e)
               (document-creation-time :before s19b)
               (s19b :overlap s19c)
               (s19b :overlap s19d)
               (s19b :overlap s19f)
               (s19b :before s19e)
               (document-creation-time :before s20e)
               (s20e :overlap s20b)
               (s20b :overlap s20d)
               (document-creation-time :overlap s21b)
               (s21b :overlap s21g)
               (s21g :overlap s21j)
               (document-creation-time :overlap s22b)
               (s22b :overlap s22d)
               (s22b :overlap s22j)
               (document-creation-time :before s23t)
               (s23t :overlap s23b)
               (s23b :overlap s23d)
               (s23b :overlap s23g)
               (document-creation-time :overlap s24b)
               (s24b :overlap s24c)
               (s24b :overlap s24i)
               (document-creation-time :overlap s25b)
               (s25b :overlap s25i)
               (s25b :overlap s25e)
               (s25i :overlap s25c))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s2i)
            (author :full-affirmative s2d)
            (author :full-affirmative s3k)
            (author :full-affirmative s3i)
            (author :full-affirmative s3y)
            (author :full-affirmative s3b)
            (author :full-affirmative s4q)
            (author :full-affirmative s4d)
            (author :full-affirmative s4b)
            (author :full-affirmative s5c)
            (author :full-affirmative s5t)
            (author :full-affirmative s5d)
            (author :full-affirmative s6b)
            (author :full-affirmative s7b)
            (author :full-affirmative s7c)
            (author :full-affirmative s7i)
            (author :full-affirmative s7e)
            (author :full-affirmative s8s)
            (author :full-negative s8a)
            (author :full-affirmative s8z)
            (author :full-affirmative s8l)
            (author :full-affirmative s8b)
            (author :full-affirmative s8c)
            (author :full-affirmative s9i)
            (author :full-affirmative s9b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10d)
            (author :full-affirmative s10y)
            (author :full-affirmative s10z)
            (author :full-affirmative s10r)
            (author :full-affirmative s10t)
            (author :full-affirmative s10u)
            (author :full-affirmative s11d)
            (author :full-affirmative s11e)
            (author :full-affirmative s12b)
            (author :full-affirmative s12c)
            (author :neutral-affirmative s12k)
            (author :full-affirmative s13b)
            (author :full-affirmative s13c)
            (author :full-affirmative s13s)
            (author :full-affirmative s14b)
            (author :full-affirmative s14c)
            (author :full-affirmative s14d)
            (author :full-affirmative s15b)
            (author :full-affirmative s15i)
            (author :full-affirmative s15n)
            (author :full-affirmative s16i)
            (author :neutral-affirmative s16r)
            (author :neutral-affirmative s16v)
            (author :full-affirmative s17b)
            (author :full-affirmative s17c)
            (author :full-affirmative s17d)
            (author :full-affirmative s17e)
            (author :full-affirmative s18b)
            (author :full-affirmative s18e)
            (author :full-affirmative s18r)
            (author :full-affirmative s18q)
            (author :full-affirmative s18x)
            (author :full-affirmative s18u)
            (author :full-affirmative s19b)
            (author :full-affirmative s19c)
            (author :full-affirmative s19d)
            (author :full-affirmative s19e)
            (author :full-affirmative s19f)
            (author :full-affirmative s20b)
            (author :full-affirmative s20d)
            (author :full-affirmative s21b)
            (author :full-affirmative s21g)
            (author :full-affirmative s21j)
            (author :full-affirmative s22b)
            (author :full-affirmative s22d)
            (author :full-affirmative s22j)
            (author :full-affirmative s23b)
            (author :partial-affirmative s23d)
            (author :partial-affirmative s23g)
            (author :full-affirmative s24b)
            (author :full-affirmative s24c)
            (author :full-affirmative s24i)
            (author :full-affirmative s25b)
            (author :full-affirmative s25i)
            (author :full-affirmative s25c)
            (author :full-negative s25e)
            (author :full-affirmative s25x))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s12p)
            (s12p :same-entity s13p)
            (s13p :same-entity s14p)
            (s14p :same-entity s17p)
            (s17p :same-entity s22p)
            (s22p :same-entity s24p)
            (s24p :same-entity s25p)
            (s21f :subset-of s1p)
            (s6b :same-event s7c)
            (s7c :same-event s8c)
            (s8c :same-event s17c)
            (s5z :same-entity s9j)
            (s9j :same-entity s11j)
            (s9g :same-entity s19u)
            (s14s :same-entity s14s)))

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
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 产物 :era 古代
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :temporal date-entity; date-entity; date-entity :era 古代; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :cause 制度; 衍生-01 :aspect performance; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and :op1 守节; 守节; and :op2 守孝 ... (3 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; identity-91 :ARG1 行为; identity-91; identity-91 :ARG2 and; and :op1 守节-01; 守节-01 ... (17 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 区分-01 :mod 亦; 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每; 每 ... (6 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; and :op6 等; 等; 区分-02 :aspect performance; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :mod 每个; 每个 ... (1 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 制度 :mod 贞节; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 已经; 已经; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈 ... (10 more)
  you have, the gold does not: and; and :op1 but-91; but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 旌表 :mod 贞节; 存在-01 :temporal 前; 前; 前 :op1 date-entity; date-entity; date-entity :era 秦代; but-91 :ARG2 追溯-02; 追溯-02 :ARG0 记载; have-degree-91 :ARG1 记载 ... (19 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 各地 :part country
  you have, the gold does not: 兴建-01 :temporal date-entity; date-entity; date-entity :era 代; 代 :mod 明清; 代 :quant 2; country :part 各地
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中 :refer-number non-singular; 一种 :domain 方法 ... (3 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 拨发-01 :temporal date-entity; date-entity; date-entity :era 清代; 拨发-01 :aspect habitual; identity-91 :ARG2 方法; 方法 :quant 1 ... (5 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 数目 :mod 银两; 有限-01 :temporal 最后; consecutive :ARG2 达到-01 ... (7 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 设立-01 :place 各地; 各地; country :part 各地; 设立-01 :temporal 最后; have-reason-91 :ARG2 达到-01; 达到-01 :ARG0 银两; 效果 :topic 彰显-01; and :op1 守节-01; 守节-01; 守节-01 :aspect habitual; and :op2 守孝-01 ... (6 more)
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :mod 仍; 仍; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect habitual
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 遭到-01 :ARG0 习惯; 习惯 :mod 风俗; 习惯 :mod 要求-02; 要求-02; 要求-02 :ARG1 女性; 要求-02 :ARG2 恪守-01; 恪守-01 :aspect state; 要求-02 :aspect performance; 冲击-01 :ARG1 习惯; and :op1 解放-01; 解放-01; 解放-01 :ARG1 女性; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance ... (9 more)
  you have, the gold does not: 遭到-01 :ARG0 and; and :op1 风俗; and :op2 习惯; 要求-01 :ARG0 and; 要求-01; 要求-01 :ARG1 女性; 要求-01 :ARG2 恪守-01; 恪守-01 :ARG0 女性; 恪守-01 :aspect process; 要求-01 :aspect state; 冲击-01 :ARG1 and; and :op1 解放; 解放; 解放 :mod 女性 ... (7 more)
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and; and :op1 考查-00; and :op2 发现-01; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :unit 座; 牌坊 :mod 最后; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国 ... (8 more)
  you have, the gold does not: 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; ordinal-entity :unit 座; ordinal-entity :mod 最后; 牌坊 :mod 现存; 现存; 考证-01 :ARG1 牌坊; 考证-01 :ARG2 时间; 考证-01 :aspect performance ... (11 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇; county; county :name name; name :op1 "县" ... (7 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这; 位于-01 :ARG1 city-district; city-district; city-district :name name; name :op1 "柳树"; name :op2 "村"; city-district :part city-district; city-district; city-district :name name; name :op1 "台源"; name :op2 "镇"; 县 :part city-district; 县 ... (14 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 放上-01 :place 牌坊; 牌坊 :direction 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state; 刻-01 :ARG1 四字 ... (6 more)
  you have, the gold does not: 放上-01 :place 上; 上 :op1 牌坊; and :op2 刻有-01; 刻有-01; 刻有-01 :ARG1 石匾; 刻有-01 :ARG2 字; 字; 字 :quant 4; 题写-01 :ARG1 字; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统; 总统 :mod 大 ... (12 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :reason 地区; 地区 :mod 各; 不同-01 :degree downtoner; 不同-01 :aspect state; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式; identity-91 :frequency 一般; and :op2 identity-91 ... (5 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (19 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 用-01 :ARG1 字; 用-01; 用-01 :frequency 常; 常; 用-01 :place 上面; 用-01 :aspect habitual; identity-91 :ARG2 and; and :op1 string-entity; string-entity; string-entity :value "钦旌节孝"; and :op2 等; 等 ... (19 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能
  you have, the gold does not: 兴建-01 :condition 必须-01; 必须-01; 必须-01 :ARG0 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 必须-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :purpose 奏请-00; 奏请-00 :aspect performance; 上报-01 :aspect performance ... (2 more)
  you have, the gold does not: consecutive :op1 掌控-01; 掌控-01 :aspect habitual; consecutive :op2 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; 查访-01 :aspect habitual; 报告-01 :aspect habitual; consecutive :op3 奏请-00; 奏请-00 :ARG0 官; 奏请-00 :ARG2 government-organization; 奏请-00 :temporal 上报-01; 上报-01 :ARG0 官; 上报-01 :aspect habitual; 奏请-00 :aspect habitual
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91; have-rel-role-91 :ARG1 人; 建坊-00 :ARG2 立-01; 建坊-00 :affectee 人 ... (11 more)
  you have, the gold does not: and :op1 允许-01; and :op1 建-01; 建-01; 建-01 :ARG0 and; 人 :mod 旌表; 建-01 :ARG1 坊; 坊; 建-01 :affectee 人; 建-01 :aspect performance; and :op2 立-01; 立-01 :ARG0 and; 立-01 :ARG1 碑; 碑; 立-01 :aspect performance ... (6 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :mod 寡妇; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国; 民国 :year 十三; 十三; 民国 :month 十一 ... (1 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 organization; have-org-role-91 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 寡妇; 惨死-00 :ARG1 寡妇; 惨死-00; 惨死-00 :place city; 惨死-00 :aspect performance; identity-91 :aspect state; 撰写-01 :temporal date-entity; date-entity ... (3 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区; 地区 :direction 内; 地区 :mod 台金; 台金; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 内; 内 :op1 local-region; local-region; local-region :name name; name :op1 "台金"; name :op2 "地区"; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 building; building; building :name name; building :mod 其中; 其中 ... (3 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; and :op1 贞孝坊; 贞孝坊; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; 贞孝坊 :place district; district; district :name name; city :part district; and :op2 节孝坊 ... (7 more)
  you have, the gold does not: and :op1 building; building; building :name name; name :op2 "贞孝坊"; 位于-01 :ARG0 building; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; and :op2 building; building; building :name name ... (10 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 还; 有-03 :aspect state; and-contrast :op2 有-03 ... (9 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :temporal date-entity; date-entity; date-entity :year 2013; 报道-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 内; 内; 内 :op1 city; province :part city; exist-91 :ARG2 牌坊 ... (8 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01; 认为-01 :ARG0 社会; 认为-01 :ARG1 and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍; 认为-01 :aspect state
  you have, the gold does not: 认为-02; 认为-02 :ARG0 社会; 认为-02 :ARG1 and; and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 糟粕 :possessor 社会; 社会 :mod 封建; 认为-02 :manner 普遍; 认为-02 :aspect state
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01; 认为-01 :ARG0 学者; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; identity-91 :mod 其实; 其实; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未 ... (8 more)
  you have, the gold does not: 认为-02; 认为-02 :ARG0 学者; 认为-02 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 人家; 守节-01 :ARG0 妇女; 守节-01; 守节-01 :aspect state ... (3 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before 看重-01(s3)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (document-creation-time :before 兴建-01(s6)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (document-creation-time :before 拨发-01(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)) ... (116 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (identity-91(s2) :after 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (document-creation-time :overlap identity-91(s3)); (identity-91(s3) :overlap 用于-01(s3)); (用于-01(s3) :overlap 表扬-01(s3)); (表扬-01(s3) :overlap 守节-01(s3)); (守节-01(s3) :overlap 守孝-01(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 看重-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (author :full-affirmative 守节-01(s3)); (author :full-affirmative 守孝-01(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (区分-02(s4) :overlap 不同-01(s4)); (不同-01(s4) :overlap 表扬-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap 存在-01(s5)); (document-creation-time :before date-entity(s5)) ... (131 more)

### Differences between run 2 and the gold

Sentence 1 (贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。)
  the gold has, you do not: identity-91 :ARG1 identity-91; 牌坊 :quant 一; 一; 产物 :era 古代
  you have, the gold does not: and; and :op1 identity-91; 牌坊 :quant 1; identity-91 :aspect state; and :op2 identity-91; identity-91 :ARG1 牌坊; 产物 :temporal date-entity; date-entity; date-entity :era 古代; identity-91 :aspect state
Sentence 2 (贞孝 节烈 牌坊 是 因为 中国 封建 社会 的 贞节 旌表 制度 而 衍生 的 产物 。)
  the gold has, you do not: identity-91 :cause 制度; 旌表 :mod 贞节; 制度 :place 社会; 社会 :place country
  you have, the gold does not: 衍生-01 :ARG1 产物; 衍生-01; 衍生-01 :reason 制度; 制度 :mod 贞节; 制度 :mod 社会; 社会 :mod country; 衍生-01 :aspect state; identity-91 :aspect state
Sentence 3 (由于 中国 社会 在 封建 时代 对 妇女 贞操 和 孝义 非常 看重 ， 所以 贞孝 节烈 牌坊 则 是 用于 表扬 女性 守节 守孝 行为 的 奖励 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 看重-01; 社会 :place country; 妇女 :possessor and; 看重-01 :degree 非常; 非常; 看重-01 :era 时代; have-cause-91 :ARG2 identity-91; 牌坊 :mod 贞孝节烈; 贞孝节烈; 奖励 :purpose 表扬-01; 行为 :mod and; and; and :op1 守节 ... (3 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 identity-91; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 用于-01 :ARG1 奖励; 用于-01; 用于-01 :ARG2 表扬-01; 行为 :mod 守节; 行为 :mod 守孝; 行为 :mod 女性; 表扬-01 :aspect habitual; 用于-01 :aspect state ... (6 more)
Sentence 4 (因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 区分-01; 区分-01; 区分-01 :ARG0 牌坊; 区分-01 :ARG1 牌坊; 牌坊 :mod and; 区分-01 :mod 亦; 亦; 区分-01 :aspect performance; have-cause-91 :ARG2 同-00; 同-00; 同-00 :ARG0 事迹; 人士 :possessor 事迹; 人士 :quant 每 ... (7 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 区分-02; 区分-02; 区分-02 :ARG1 牌坊; 区分-02 :ARG2 牌坊; 牌坊 :example and; and :op6 等; 等; 区分-02 :aspect performance; have-reason-91 :ARG2 不同-01; 不同-01; 不同-01 :ARG0 事迹; 事迹 :possessor 人士; 人士 :mod 每个 ... (2 more)
Sentence 5 (虽然 旌表 贞节 制度 早于 秦代 就 已经 存在 ， 但 最 早 有关 贞孝 节烈 牌坊 的 记载 则 追溯 到 明代 ， 而 贞孝 节烈 牌坊 亦 在 明代)
  the gold has, you do not: but-91 :op1 存在-01; 存在-01 :ARG0 制度; 贞节 :mod 旌表; 存在-01 :temporal 秦代; 存在-01 :mod 已经; 已经; 存在-01 :mod 早; but-91 :op2 consecutive; consecutive; consecutive :ARG1 追溯-02; 追溯-02 :ARG1 记载; 记载 :topic 牌坊; 牌坊 :mod 贞孝节烈; 贞孝节烈 ... (9 more)
  you have, the gold does not: but-91 :ARG1 存在-01; 存在-01 :ARG1 制度; 制度 :mod 旌表; 存在-01 :temporal 早于; 早于; 早于 :op1 date-entity; date-entity; date-entity :era 秦代; but-91 :ARG2 and; and; and :op1 追溯-02; 追溯-02 :ARG0 记载; have-degree-91 :ARG1 记载; have-degree-91 ... (19 more)
Sentence 6 (贞孝节烈 牌坊 在 明清 二代 在 中国 各地 大肆 兴建 。)
  the gold has, you do not: 兴建-01 :temporal 明清; 明清 :quant 二; 二; 明清 :unit 代; 代; 各地 :part country
  you have, the gold does not: country :part 各地; 兴建-01 :temporal 二代; 二代; 二代 :mod 明清
Sentence 7 (在 清代 ， 政府 当局 拨发 银两 用以 兴建 贞孝 节烈 牌坊 是 朝廷 表扬 贞节 旌表 三 种 方法 的 其中 一种 。)
  the gold has, you do not: 拨发-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 当局; 牌坊 :mod 贞孝节烈; 贞孝节烈; 兴建-01 :aspect performance; identity-91 :ARG2 一种; 一种; 一种 :mod 其中; 其中; 其中 :refer-number non-singular ... (4 more)
  you have, the gold does not: 拨发-01 :ARG0 当局; 当局 :mod 政府; 政府; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 兴建-01 :aspect process; 拨发-01 :temporal date-entity; date-entity; date-entity :era 清代; 拨发-01 :aspect habitual; identity-91 :ARG2 方法; 方法 :quant 1 ... (11 more)
Sentence 8 (清代 当局 最后 由于 拨发 建 牌坊 的 银两 数目 有限 而 达不到 彰显 守节 守孝 的 效果 ， 所以 在 中国 各地 设立 节孝祠 。)
  the gold has, you do not: have-cause-91; have-cause-91 :ARG1 设立-01; 当局 :era 清代; 设立-01 :place country; country :quant 各; 各; country :unit 地; 地; have-cause-91 :ARG2 consecutive; consecutive; consecutive :ARG1 有限-01; 拨发-01 :aspect performance; 有限-01 :temporal 最后; consecutive :ARG2 达到-01 ... (2 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 设立-01; 当局 :mod 清代; 设立-01 :place 各地; 各地; country :part 各地; have-reason-91 :ARG2 达到-01; 达到-01 :ARG0 当局; 彰显-01 :ARG1 效果; 彰显-01 :aspect process; 达到-01 :reason 有限-01; 拨发-01 :aspect habitual; 达到-01 :temporal 最后
Sentence 9 (中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。)
  the gold has, you do not: 实行-01 :ARG0 government; government; government :mod 北洋; 北洋; 实行-01 :mod 仍; 仍; 实行-01 :temporal 建立-01; 建立-01 :ARG0 country; 建立-01 :mod 后; 实行-01 :aspect activity
  you have, the gold does not: 实行-01 :ARG0 government-organization; government-organization; government-organization :name name; name :op1 "北洋"; name :op2 "政府"; 实行-01 :temporal 后; 后 :op1 建立-01; 建立-01 :ARG1 country; name; 实行-01 :aspect habitual
Sentence 10 (但 不久 ， 要求 女性 恪守 贞节 的 风俗 习惯 即 因 新文化 运动 引发 的 女性 解放 和 男女 平等 倡议 而 遭到 冲击 。)
  the gold has, you do not: 习惯 :mod 要求-02; 要求-02 :aspect performance; 遭到-01 :cause and; 引发-01 :ARG1 解放-01; 解放-01 :aspect performance; and :op2 倡议-01; 倡议-01; 倡议-01 :ARG1 and; and; and :op1 平等-01; 倡议-01 :aspect performance; but-91 :temporal 不久
  you have, the gold does not: 要求-02 :ARG0 习惯; 恪守-01 :ARG0 女性; 要求-02 :aspect state; 冲击-01 :cause 倡议; 倡议; 倡议 :topic and; 解放-01 :aspect process; and :op2 平等-01; 引发-01 :ARG1 倡议; 遭到-01 :temporal 不久
Sentence 11 (国民政府 执政 后 ， 废除 贞节 旌表 。)
  the gold has, you do not: 废除-01 :temporal 执政-01; 执政-01 :ARG0 国民政府; 国民政府; 执政-01 :aspect performance; 执政-01 :mod 后
  you have, the gold does not: 废除-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "国民政府"; 废除-01 :temporal 后; 后 :op1 执政-01; 执政-01 :ARG0 government-organization; 执政-01 :aspect state
Sentence 12 (2015 年 ， 中华 人民 共和国 湖南省 衡阳县 文物局 考查 发现 中国 现存 、 可 考证 时间 的 最后 一座 贞孝 节烈 牌坊 。)
  the gold has, you do not: and :op1 考查-00; 考查-00; 考查-00 :ARG0 government-organization; 牌坊 :mod 贞孝节烈; 贞孝节烈; 牌坊 :quant 一; 一; 牌坊 :unit 座; 牌坊 :mod 最后; 牌坊 :mod and; and; and :op1 现存-01; 现存-01; 现存-01 :place 中国 ... (8 more)
  you have, the gold does not: and :op1 考查-01; 考查-01; 考查-01 :ARG0 government-organization; 考查-01 :temporal date-entity; date-entity; date-entity :year 2015; 考查-01 :aspect performance; 牌坊 :mod 贞孝; 贞孝; 牌坊 :mod 节烈; 节烈; 牌坊 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1 ... (14 more)
Sentence 13 (这座 牌坊 位于 该 县 台源 镇 柳树 村 ， 是 当地 村民 为 守节 寡妇 廖黄氏 于 1921 年 所 建 。)
  the gold has, you do not: and :ARG1 位于-01; 牌坊 :quant 这; 这; 牌坊 :unit 座; 座; 位于-01 :ARG1 村; 村; 村 :name 柳树; 柳树; 镇 :part 村; 镇; 镇 :name 台源; 台源; county :part 镇 ... (10 more)
  you have, the gold does not: and :op1 位于-01; 牌坊 :mod 这座; 这座; 位于-01 :ARG1 human-settlement; human-settlement; human-settlement :name name; name :op1 "柳树"; name :op2 "村"; human-settlement :part human-settlement; human-settlement; human-settlement :name name; name :op1 "台源"; name :op2 "镇"; 县 :part human-settlement ... (14 more)
Sentence 14 (牌坊 上 放 上 石匾 ， 而 石匾 上 则 刻 有 由 第二 任 中华民国 大 总统 徐世昌 题写 的 “ 节励 松筠 ” 四字 。)
  the gold has, you do not: 放上-01 :place 牌坊; 牌坊 :direction 上; and :op2 刻-01; 刻-01; 刻-01 :ARG0 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 总统; have-rel-role-91 :ARG3 country; have-rel-role-91 :unit 任; have-rel-role-91 :quant 第二; 第二; have-rel-role-91 :aspect state; 刻-01 :ARG1 四字 ... (4 more)
  you have, the gold does not: 放上-01 :ARG2 上; 上 :op1 牌坊; and :op2 刻有-01; 刻有-01; 刻有-01 :ARG1 石匾; 刻有-01 :ARG2 四字; 四字 :mod 节励; 节励; 四字 :mod 松筠; 松筠; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统 ... (7 more)
Sentence 15 (建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。)
  the gold has, you do not: contrast-01; contrast-01 :ARG1 同-01; 同-01; 同-01 :ARG0 形式; 同-01 :reason 因应-01; 因应-01; 因应-01 :ARG1 地区; 地区 :quant 各; 因应-01 :aspect state; 同-01 :aspect state; 同-01 :polarity -; 同-01 :mod 略有; 略有; contrast-01 :ARG2 and-contrast ... (7 more)
  you have, the gold does not: and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 形式; 不同-01 :reason 地区; 地区 :mod 各; 不同-01 :degree downtoner; 不同-01 :aspect state; and :op2 but-91; but-91; but-91 :ARG2 and; and; and :op1 identity-91; identity-91 :ARG1 形式 ... (3 more)
Sentence 16 (上面 常用 的 四 大 字 为 “ 钦 旌 节 孝 ” 等 ， 其下 可能 记载 节妇 相 资料 事迹 ， 或 两侧 附 相关 对联 诗句 。)
  the gold has, you do not: and :ARG1 identity-91; 字 :quant 四; 四; 常用-01 :ARG1 字; 常用-01; 常用-01 :aspect habitual; identity-91 :ARG2 have-example-91; have-example-91; have-example-91 :ARG1 字; have-example-91 :ARG2 钦旌节孝; 钦旌节孝; identity-91 :place implicit-argument; implicit-argument; implicit-argument :part 上面 ... (19 more)
  you have, the gold does not: and :op1 identity-91; 字 :quant 4; 字 :mod 常用; 常用; 字 :place 上面; identity-91 :ARG2 and; and :op1 钦; 钦; and :op2 旌; 旌; and :op3 节; 节; and :op4 孝; 孝 ... (21 more)
Sentence 17 (贞孝节烈 牌坊 必须 得到 官方 准许 才能 兴建 。)
  the gold has, you do not: 兴建-01 :condition 准许-01; 准许-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "官方"; 得到-01 :mod 必须; 必须; 兴建-01 :mod 才能; 才能; 兴建-01 :aspect performance
  you have, the gold does not: 必须-01; 必须-01 :ARG0 兴建-01; 兴建-01 :condition 得到-01; 得到-01 :ARG0 牌坊; 准许-01 :ARG0 官方; 官方; 兴建-01 :aspect process; 必须-01 :aspect state
Sentence 18 (建造 程序 由 地方 官 掌控 ， 在 查访 后 向 直省 督抚 报告 ， 然后 在 上报 礼部 奏请 旌表 。)
  the gold has, you do not: 程序 :mod 建造; 建造; 掌控-01 :aspect state; 掌控-01 :consecutive consecutive; consecutive :ARG1 报告-01; have-rel-role-91 :ARG1 督抚; have-rel-role-91; 报告-01 :temporal 查访-01; 查访-01 :ARG1 程序; 查访-01 :mod 后; 查访-01 :aspect performance; 报告-01 :aspect performance; consecutive :ARG2 上报-01; 上报-01 :ARG2 government-organization ... (5 more)
  you have, the gold does not: and; and :op1 掌控-01; 程序 :mod 建造-01; 建造-01; 建造-01 :aspect habitual; 掌控-01 :aspect habitual; and :op2 consecutive; consecutive :op1 报告-01; 报告-01 :temporal 后; 后 :op1 查访-01; 查访-01 :aspect habitual; 报告-01 :aspect habitual; consecutive :op2 奏请-00; 奏请-00 :ARG0 官 ... (6 more)
Sentence 19 (北洋 政府 时期 ， 政府 允许 贞节 旌表 受 褒扬 人 、 家属 ， 及 同乡 为 其 建 坊 立 碑 ， 地方 官员 亦 会 亲 撰 碑文 。)
  the gold has, you do not: 允许-01 :ARG0 政府; 政府; and :ARG1 and; and :ARG1 建坊-00; 建坊-00; 建坊-00 :ARG0 and; 褒扬-01 :source 旌表; 旌表 :mod 贞节; have-rel-role-91 :ARG4 家属; have-rel-role-91; have-rel-role-91 :ARG1 人; have-rel-role-91 :aspect state; have-rel-role-91 :ARG4 同乡; have-rel-role-91 ... (15 more)
  you have, the gold does not: and :op1 允许-01; 允许-01 :ARG0 government-organization; 人 :mod 贞节; 人 :mod 旌表; 允许-01 :ARG2 and; and :op1 建-01; 建-01; 建-01 :ARG0 and; 建-01 :ARG1 坊; 坊; 建-01 :affectee 人; 建-01 :aspect process; and :op2 立-01; 立-01 :ARG0 and ... (10 more)
Sentence 20 (如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。)
  the gold has, you do not: have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 organization; organization; organization :name name; have-rel-role-91 :ARG3 检察长; have-rel-role-91 :aspect state; 惨死-01 :ARG0 name; 惨死-01; individual-person :mod 寡妇; individual-person :place city; have-example-91 :aspect state; have-example-91 :era 民国
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 检察长; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 寡妇; 死-01 :ARG0 寡妇; 死-01; 死-01 :manner 惨; 惨; 死-01 :place city ... (4 more)
Sentence 21 (台金 地区 内 有 至少 10 座 贞孝 节烈 牌坊 ， 其中 位于 金门 县 的 邱良功 母 节孝坊 更 被 列为 国定 古迹 。)
  the gold has, you do not: and :ARG1 exist-91; exist-91 :ARG0 地区; 地区 :direction 内; exist-91 :ARG1 牌坊; and :ARG2 列为-01; 列为-01 :ARG1 牌坊; 牌坊; 牌坊 :name name; name :op2 "母"; name :op3 "节孝坊"; 位于-01 :ARG0 牌坊
  you have, the gold does not: and :op1 exist-91; exist-91 :ARG1 内; 内 :op1 地区; exist-91 :ARG2 牌坊; and :op2 列为-01; 列为-01 :ARG1 节孝坊; 节孝坊; include-91 :ARG1 节孝坊; include-91; include-91 :ARG2 牌坊; 位于-01 :ARG0 节孝坊; name :op2 "县"; 节孝坊 :mod 母; 母 ... (6 more)
Sentence 22 (其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 包括-01; 贞孝坊 :mod individual-person; individual-person; individual-person :name name; name :op1 "林氏"; 贞孝坊 :place district; district; district :name name; city :part district; 节孝坊 :mod individual-person; individual-person ... (7 more)
  you have, the gold does not: 贞孝坊 :mod 林氏; 林氏; 位于-01 :ARG0 贞孝坊; 位于-01; 位于-01 :ARG1 city-district; city-district; city-district :name name; city :part city-district; 位于-01 :aspect state; 节孝坊 :mod 黄氏; 黄氏; 位于-01 :ARG0 节孝坊; 位于-01; 位于-01 :ARG1 内 ... (6 more)
Sentence 23 (根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。)
  the gold has, you do not: and-contrast; and-contrast :op1 有-03; 有-03; 有-03 :ARG1 place; place; place :name name; name :op1 province; name :op2 city; 有-03 :ARG2 牌坊; 有-03 :temporal 现在; 有-03 :mod 还; 还; 有-03 :aspect state; and-contrast :op2 有-03 ... (9 more)
  you have, the gold does not: 报道-01; 报道-01 :ARG0 newspaper; 报道-01 :ARG1 contrast-91; contrast-91; contrast-91 :ARG1 exist-91; exist-91; exist-91 :ARG1 内; 内; 内 :op1 city; province :part city; exist-91 :ARG2 牌坊; exist-91 :temporal 现在; exist-91 :aspect state; contrast-91 :ARG2 exist-91 ... (8 more)
Sentence 24 (现代 社会 普遍 认为 ， 贞节 牌坊 束缚 女子 的 自由 ， 是 封建 社会 的 糟粕 。)
  the gold has, you do not: 认为-01; 认为-01 :ARG0 社会; 认为-01 :ARG1 and; and :ARG1 and; and; and :ARG1 束缚-01; 女子 :possessor 自由; 束缚-01 :aspect performance; and :ARG2 identity-91; 糟粕 :mod 社会; 社会 :era 封建; 认为-01 :mod 普遍; 认为-01 :aspect state
  you have, the gold does not: 认为-02; 认为-02 :ARG0 社会; 认为-02 :ARG1 and; and :op1 束缚-01; 自由 :possessor 女子; 束缚-01 :aspect state; and :op2 identity-91; 社会 :part 糟粕; 社会 :mod 封建; 认为-02 :manner 普遍; 认为-02 :aspect state
Sentence 25 (有 现代 学者 亦 认为 贞节牌坊 其实 是 富有 的 大户 人家 炫耀 其 显赫 地位 的 工具 ， 并未 对 守节 妇女 真正 进行 关怀 。)
  the gold has, you do not: 认为-01; 认为-01 :ARG0 学者; 认为-01 :ARG1 and-contrast; and-contrast; and-contrast :ARG1 identity-91; 炫耀-01 :instrument 工具; 炫耀-01 :aspect performance; identity-91 :mod 其实; 其实; and-contrast :ARG2 关怀-01; 妇女 :mod 守节; 守节; 关怀-01 :mod 并未; 并未 ... (8 more)
  you have, the gold does not: 认为-02; 认为-02 :ARG0 学者; 认为-02 :ARG1 and; and; and :op1 identity-91; 工具 :purpose 炫耀-01; 地位 :possessor 人家; 炫耀-01 :aspect habitual; identity-91 :aspect state; and :op2 关怀-01; 关怀-01 :ARG0 贞节牌坊; 守节-01 :ARG0 妇女; 守节-01; 守节-01 :aspect state ... (3 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 牌坊(s1)); (产物(s1) :subset-of identity-91(s1)); (author :full-affirmative 旌表(s2)); (document-creation-time :before identity-91(s3)); (past-reference :depends-on 表扬-01(s3)); (author :full-affirmative 表扬-01(s3)); (牌坊(s1) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-01(s4)); (document-creation-time :overlap 同-00(s4)); (document-creation-time :before 表扬-01(s4)); (author :full-affirmative 区分-01(s4)); (author :full-affirmative 同-00(s4)); (牌坊(s1) :same-entity 牌坊(s4)); (document-creation-time :overlap 存在-01(s5)); (document-creation-time :overlap 追溯-02(s5)); (document-creation-time :before 得到-01(s5)); (制度(s2) :same-entity 制度(s5)); (牌坊(s1) :same-entity 牌坊(s5)); (牌坊(s1) :same-entity 牌坊(s6)); (document-creation-time :overlap identity-91(s7)); (拨发-01(s7) :after 兴建-01(s7)); (document-creation-time :before 兴建-01(s7)); (document-creation-time :before 旌表(s7)); (document-creation-time :before 表扬-01(s7)); (author :full-affirmative 银两(s7)); (牌坊(s1) :same-entity 牌坊(s7)); (document-creation-time :before 拨发-01(s8)) ... (109 more)
  you have, the gold does not: (identity-91(s1) :overlap identity-91(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (identity-91(s2) :overlap 衍生-01(s2)); (author :full-affirmative 衍生-01(s2)); (看重-01(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 用于-01(s3)); (用于-01(s3) :overlap 表扬-01(s3)); (author :full-affirmative identity-91(s3)); (author :full-affirmative 用于-01(s3)); (牌坊(s2) :same-entity 牌坊(s3)); (document-creation-time :overlap 区分-02(s4)); (区分-02(s4) :overlap 不同-01(s4)); (区分-02(s4) :overlap 表扬-01(s4)); (author :full-affirmative 区分-02(s4)); (author :full-affirmative 不同-01(s4)); (author :full-affirmative 表扬-01(s4)); (牌坊(s3) :same-entity 牌坊(s4)); (document-creation-time :before 存在-01(s5)); (document-creation-time :before date-entity(s5)); (document-creation-time :before date-entity(s5)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap 存在-01(s5)); (date-entity(s5) :overlap 追溯-02(s5)); (date-entity(s5) :overlap 得到-01(s5)); (牌坊(s4) :same-entity 牌坊(s5)); (牌坊(s5) :same-entity 牌坊(s6)) ... (110 more)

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
