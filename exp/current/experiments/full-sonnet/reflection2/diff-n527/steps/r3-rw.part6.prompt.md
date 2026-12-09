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
  - wiki entries: a tabloid newspaper and its rumours, a video game, the US 3 美元 金币 coin, the 缅甸 civil war, 贞孝 节烈 牌坊 (memorial archways for chaste widows);
  - biographies, TV shows and stations, a TV episode, reality-show season summaries (天桥 骄子), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure, and do not swap in a verb that is not written.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence. Never write `multi-sentence` or a second graph.
    - Join the clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91` or `:cause`.
    - When a line has a 。 inside it, group the clauses by part: the top `and` gets one child per part, and each part with several clauses is its own `and`. Do not write a flat `and` with op1…op6.
    - **Group the clauses by subject, even with no 。**: clauses that share a new subject form a nested `and`.
      - A 开火 ， B 投诉 并 要求 … → `(and 开火 (and 投诉 要求))`.
      - X 宣布 … 并 指出 … ， 领袖 表示 … 并 谴责 … → `(and 宣布 指出 (and 表示 谴责))`.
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
      - **Numerals written in Chinese characters stay word nodes**: 一 小时 → `:quant (一) :unit (小时)`; 两天 → `:quant (两) :unit (天)`; 一种 → `:quant (一) :unit (种)`; 一座 → `:quant (一) :unit (座)`; 四 大 字 → `:quant (四)`; 明清 二代 → `(明清 :quant (二) :unit (代))`; 每个 → `:quant (每) :unit (个)`. Only 一辆/一个 was once written `:quant 1`.
    - Fractions written in words stay word nodes: `(千分之二)`, `(三分之一 :mod (超过))`. Never turn them into a percentage-entity.
    - Latin letters used as a plain concept are written in lowercase: `(3d)`, `(unrwa)`, `(ocha)`, `(4k)`, `(ml)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(度)`. Copy symbols as written: `°C`.
    - Exception: an English gloss in brackets after a term → identity-91 to a lowercase hyphenated concept (three-dollar-piece, deconflicted-zone), or to a second named entity for a book title or a person's name in Latin letters.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → two `:mod`. 贞孝节烈 牌坊 → one `:mod`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - Never glue tokens together:
      - not 收费电视 from 收费 电视, not 维生流水线 from 维生 流水线;
      - not 立法委员 from 立法 委员 → `(委员 :mod (立法))`;
      - not 人道主义 from 人道 主义 → `(主义 :topic (人道))`;
      - not 自古以来 from 自古 以来 → `(以来 :op1 (自古))`;
      - not 近年来 from 近年 来.
      - Exceptions in the gold:
        - 总括而言, 袭击案, 一行人, 名侦探, 生命条, 岛上, 每小时 (from 每 小时), 副司长;
        - 营养 不 良 → 营养不良-01; 每 一 辆 → (每一辆);
        - a quoted coined term with a gloss: “ 去 冲突 地带 （ deconflicted zone ） ” → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`;
        - **a quoted inscription or slogan becomes one joined word node**: “ 钦 旌 节 孝 ” → `(钦旌节孝)`. Not a string-entity, not one node per character.
    - **A long untokenized chunk is still analyzed into words**: “为了确保交通路线安全” → `:purpose (确保-01 :ARG1 (安全-01 :ARG0 (路线 :mod (交通))))`. Never write it as one concept.
    - Never split a single token: 各区, 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者, 节孝祠, 贞节牌坊, and 两年 后 → `(后 :op1 (两年))`.
      - Exceptions in the gold:
        - 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 多地 → `(地 :mod (多))`;
        - 反恐 → `(反-01 :ARG1 (恐))`;
        - 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of …)`;
        - 所在地 → `(地 :ARG1-of (所在-01 …))`.
  - A named person is `individual-person` or `person`; both are accepted. Bare `person` is used for 我们/我/你/您/他们, and for counted 人 in a list (1 人 来自 波兰 → `(person :quant 1 …)`).
  - **Never add a year, a month or other information that is not written, even when the year of the article is obvious.**
    - 12 月 18 日 → `(date-entity :month 12 :day 18)`, with no `:year`. 7 日 → `:day 7` only.
    - Only 同年/次年 + month get the year filled in.
    - A holiday is a named `festival`.
- **Modal triples. This is the most frequent error:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person first.
  - **Never use `:unspecified`.**
  - **Every event node gets its own modal triple**: relative clauses, purposes, complements, events inside `:temporal`, identity-91, have-mod-91, have-91, have-place-91, the role nodes and event nouns. Never give one to `and`, `consecutive`, `but-91`, `contrast-91`, or to a non-event node.
  - **Default: `(author :full-affirmative X)`. If the event has `:polarity -`, `(author :full-negative X)`.** The gold uses this even for:
    - the content of reporting verbs (宣布, 指出, 称, 表示, 认为, 强调, 回应, 教导, 写道, 报告 …), and content attributed to a newspaper (根据 厦门 晚报 的 报道 …);
    - a party's own claim or belief: 以军 的 说法 / 情报 称 …, 坚持 X 是 …, 误 以为 X → X is full-affirmative. It is not partial and not neutral;
    - the complements of 要求, 允许, 批准, 计划, 试图, 呼吁, 建议, 提醒, 指引, 希望 and 决定, and purposes;
    - the event under 是否 (truth-value) → full-affirmative;
    - events under deontic or permission modals in rules and policies: 可以 祝福, 必须 得到 → full-affirmative; 不可 饶恕, 不 应 受到, 不能 强迫, 不 强制 → full-negative (not neutral-negative);
    - 易/容易 感冒, 宜 提供 and 或 影响 (may affect) → full-affirmative.
  - Future 将/将会 + verb → `partial-affirmative`.
  - Rumour, only with an explicit rumour word or a dubious tabloid source (据传, 传, X 引用 报导) → `partial-affirmative` for the reported events. The reporting verbs themselves stay `full-affirmative`. A plain newspaper report is not a rumour.
  - `neutral-affirmative`, with no 可能 node:
    - epistemic 可能 (其下 可能 记载 … 或 两侧 附 … → neutral-affirmative on both events);
    - 似乎;
    - the content of 怀疑.
  - 不太 + verb → `partial-negative` with no polarity.
  - **无法/难以 + verb → `:polarity -` on the verb and `full-negative`** (two golds).
- **`:quote` depends on the genre.**
  - Only in the Manchester incident news did the gold put `:quote <reporting verb>` on the content events.
  - In tabloid retellings, `:quote` points to the speech verb (报导-01, 称-02), never to 引用-01.
  - Everywhere else, including other Wikinews news: no `:quote`. The content is just the ARG1 of the reporting verb.
- **Coreference: keep it minimal unless the document is a narrative about one referent.**
  - News and encyclopedia documents had 0–8 coref triples in the gold, against 13–65 in the runs:
    - the HK rain news had 2, the Myanmar wiki 5, the earthquake news 0, the Pope news 0, the school-uniform news 4;
    - the Gaza convoy news had 8: the attack across sentences, 事发 = the attack, 该 组织 → 世界 中央 厨房, and `(这次空袭 :subset-of 第二次空袭)`.
    - Link only pronouns and anaphors (他, 其, 它, 他们, 自己, 当地, 该国, 该 组织, 二人) and the main event of the article to their referent, plus at most one or two other links.
    - Do NOT chain:
      - repeated proper names (香港, 深圳, 缅军, 方济各, 梵蒂冈, 以色列, 加沙 …);
      - repeated common nouns (暴雨, 政府, 学生, 学校, 车队, 仓库, 车);
      - repeated events.
  - Heavy linking only in long documents built around one referent: a TV station, an archway topic, a biography, a season summary, a plot summary, a video game, and the Manchester news.
    - **Link every later mention to the FIRST mention (star), not to the previous mention (chain)**: `(s1x :same-entity s2x)`, `(s1x :same-entity s3x8)`, `(s1x :same-entity s4a)`, …
    - Chain the main entity in almost every sentence (该台, 本季, 这集, 此 游戏, 其, 他). Plot summary: the characters and their pronouns. Video game: 他们 → `:subset-of 一行人`.
  - **Never link a node to itself.** Both runs wrote `(s14x3 :same-entity s14x3)`. Never link two nodes inside one sentence (use the same variable). Never link name nodes or modifiers, and never link an event to an entity.
  - **A 这/此 that refers back to a clause of the same sentence is that clause's event variable, not `thing`.**
- **Times and dates:**
  - **Clock times go inside a date-entity, on the 24-hour clock.** The gold wrote two forms:
    - `h7m58s9`, `h11m45`, `h23m30` (earlier news);
    - `23h44m`, `00h15m`, `05h30m` (the HK rain news).
    - 当晚 11 : 30 → 23:30.
    - Weekday and day in the same date-entity: `(date-entity :weekday (星期六) :time …)`.
    - Without a clock time: 当晚 alone → `:temporal (当晚)`; 第二天 早上 → `:temporal (第二天 :temporal (早上))`.
    - 上午/清晨/早上 with a clock time → `:dayperiod`. 七时 许 → `:time (许 :op1 07h00m)`.
  - Two times after 分别 为 → `:temporal (and (date-entity …) (date-entity …))` on the event.
  - X 期间 → `:temporal (期间 :op1 X)`; never drop 期间.
  - **Historical periods are written as `:era (word)` directly on the event or noun, with no date-entity around them**:
    - 中国 古代 的 文化 产物 → `(产物 :era (古代 :place (country "中国")))`;
    - 在 封建 时代 → `:era (时代 :mod (封建))`;
    - 在 清代 → `:era (清代)`;
    - 民国 十三 年 十一 月 → `:era (民国 :year (十三) :month (十一))`.
    - 早于 秦代 → `:temporal (秦代) :mod (早)`. 在 明代 年间 → `:temporal (年間 :op1 (明代))`. 追溯 到 明代 → `(追溯-02 :ARG2 (明代))`.
    - Both runs wrapped eras in `date-entity :era`.
  - 当地 时间 → `:timezone (时间 :mod (当地))`.
  - 事发 → 事发-01; 事发 时 → `:temporal (事发-01)`. 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 目前, 之后, 其后, 次年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 事先, 原本, 现在, 不久, 最后.
  - Time words with a date or event:
    - X 后 → `(后 :op1 X)`. The archway gold wrote `:temporal (X-event :mod (后))` (中华民国 建立 后, 国民政府 执政 后).
    - X 前/之前/前夕 → like 后;
    - 截至 date → `(截至 :op1 date)`; 至 date → `(至 :op1 date)`;
    - 自 X 以来 → `(以来 :op1 X)`;
    - 到 2022 年 → `(到 :op1 date)`.
  - 随着 X ， Y → Y is the root, with `:temporal (随着 :op1 X)`; never an `and` of X and Y.
  - 在 X 时 / X 时 → `:temporal X`, with no 时 node. 在 暴雨 中 → `:temporal (暴雨)`. 过程 中 → `:temporal (中 :op1 (过程))`.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`. Never write `between` for a clock span.
  - Durations → temporal-quantity. Ages → `:age (temporal-quantity …)`. N 次 on one event → `:frequency N`.
  - N 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`. 每年 → `:frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年)))`.
  - Ordinals:
    - 第三次 → `(ordinal-entity :value 3 :unit (次))`;
    - 第二 辆 车 → `(车 :ord (ordinal-entity :value 2 :unit (辆)))`;
    - 首次/首个 → value 1;
    - 首批 → `:unit (批 :ord (首))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.** Use `-00` only when the lookup says "Not in PropBank" or the gold list below gives `-00`.
  - **Never replace or drop the written verb**:
    - 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`.
    - 成 → 成-01; 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01.
    - 获得 以军 批准 的 路线 → `(路线 :ARG0-of (获得-01 :ARG1 (批准-01) :ARG2 以军))`; 按照 X → `:manner (按照-01 :ARG1 X)`.
  - Recorded senses:
    - **表示 (says) → 表示-01** (ARG2 the hearer). This includes 表示 震惊. Never use 表示-02 for speech.
    - **认为 + clause → 认为-01, ARG1 the whole clause.** Both runs on the archway text wrote 认为-02 again. 认为-02 is only for "被 认为 是 Y" (regard X as Y). 普遍 认为 → `:mod (普遍)`.
    - 形容 X (为/是) Y → 形容-03 (ARG1 X, ARG2 Y); 形容-01 with ARG2 also occurred.
    - Rain and water:
      - 降 暴雨 → `(降-01 :ARG1 (暴雨) :aspect state)`; 下 暴雨 → `(下-05 :ARG0 (暴雨))`;
      - 排洪-01;
      - 浸泡-01: ARG1 the thing soaked, ARG2 the liquid;
      - 水浸 → `(浸-01 :ARG2 (水) :aspect process)`.
    - 提早 N → `(提早-01 :ARG2 N)`. 联络 X 作 准备 → `(联络-01 :ARG2 (准备-02))`.
    - Other recorded senses: 致力于-01, 不治身亡-01, 长达-01, 印有-01, 予以-01, 遭到-01, 用于-01, 用作-01, 用以-01, 简称-01, 离-02, 运-02, 运回-01, 作为-02, 移送-01, 卸下-01, 惨死-01, 常用-01, 倡议-01, 考查-00.
    - **刻有 (one token) → 刻有-01** (ARG1 the object, ARG2 what is carved). **刻 有 (two tokens) → 刻-01** (ARG0 the inscriber, ARG1 the text, `:place` the object): 石匾 上 刻 有 由 X 题写 的 四字 → `(刻-01 :ARG0 X :ARG1 (四字 :ARG1-of (题写-01 :ARG0 X)) :place (石匾))`.
    - **Predicative 不同 → `(同-01 :polarity -)`**, with the adverb as `:mod`: 均 有 不同 → `(同-00 :polarity - :mod (均))`; 因应 各 地区 而 略有 不同 → `(同-01 :polarity - :mod (略有) :reason (因应-01 :ARG1 (地区 :quant (各))))`. Attributive 不同 程度 stays `:mod`.
    - 被 区分 为 A、B 等 牌坊 → `(区分-01 :ARG0 X :ARG1 (牌坊 :mod (and A B …)))`, with no 等 node.
    - 位于:
      - as a relative → `(Y :ARG0-of (位于-01 :ARG1 place))`;
      - as a main clause → `(have-place-91 :ARG1 entity :ARG2 place)`, or `(位于-01 :ARG0 :ARG1)` (archway gold).
    - 设-01, 设在-01, 售-01, 售出-01, 放上-01, 调往-01, 无意-01, 搭载-01, 配有-01, 高-02 (ARG1), 联合-01 (ARG0), 升级-02.
    - 隔-01 (一 河 之 隔 的 深圳 → `(深圳 :ARG0-of (隔-01 :ARG1 (河 :quant 1)))`). For distances between places → 相隔-00/隔-00: ARG0 one place, ARG1 the other place, ARG2 the distance-quantity.
    - 由 N 辆 汽车 组成 的 车队 → `(车队 :ARG0-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))`.
    - 呼救-01: ARG1 the one called, with `:instrument (无线电)`.
    - 视 X 为 Y → 视-01 (ARG0, ARG1 X, ARG2 Y).
    - 坚定-01 :ARG1 the thing that is firm.
    - 吸引-01 (ARG1 the attracted) or 吸引-02 (ARG2 the action).
    - **允许 X 做 Y → `(允许-01 :ARG1 (Y-event :ARG0 X))`**, with the permitted action as ARG1.
    - 容易/易 + verb → `(容易-01 :ARG0 person :ARG1 (感冒-01))`. 宜 + verb → `(宜-01 :ARG1 verb)`.
    - 接驳-01; 受伤-01; 失联-00; 停驶-00; 外宿-00.
    - 受到 + a noun with no entry stays `(受到-01 :ARG1 (考究 :topic (道德)))`. But 受到 炸弹 袭击 → `(袭击-01 :ARG1 X :instrument (炸弹))`.
    - 要求:
      - 要求 + person + action → 要求-02 (ARG1 the person, ARG2 the action), including 要求 女性 恪守 贞节 的 习惯 → `(习惯 :mod (要求-02 …))`;
      - 要求 + action alone → 要求-01;
      - never 要求-03.
    - Must:
      - 须-01 / 必须-01 for must.
      - **But X 必须 得到 Y 才能 Z → `(Z :condition (Y :ARG1-of (得到-01 :mod (必须))) :mod (才能))`**, with Z the root.
    - 需要-02 :ARG2 verb. 所需 → `(X :ARG1-of (需-01 :ARG0 …))`.
    - 原居 于 X → `(居-02 :ARG1 X :mod (原))`. 来自 X → `(来自-01 :ARG1 X)`. 具有 X 国籍 → `have-91`.
    - Tabloid: 指-02/称-02 for claims; 称-01 for naming.
    - Biography: 满-02, 了解-02, 评价-02, 呼吁-01 (ARG2 the action), 不再-01.
    - Video game: 看似-01, 所谓-01, 废弃-01; 含税 → include-91.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 穿着, 告吹, 考查, 失联, 一心, 建坊.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01.
  - **Event nouns that have an entry are events:** 政变-01, 服务-01, 空袭, 袭击, 行动, 裁决, 调查, 改革, 声明-01 (as a verb), 哀悼, 庇护, 计划, 倡议-01, 解放-01 (女性 解放 → `(解放-01 :ARG1 (女性))`), 平等-01 (男女 平等 → `(平等-01 :ARG1 (男女))`).
    - These stayed plain nouns:
      - 人道 援助, 体检, 政审, 评价, 指令, 指引, 证词, 授权, 考究, 关注, 言论, 反攻, 攻势;
      - 通知 (下达 通知; 接获 X 通知 → `(通知 :source X)`), 提醒 (发出 提醒), 决定 (做出 决定), 声明 (新 声明), 发言 (其 发言), 冲突 (爆发 冲突), 命令 (下达 命令);
      - 报道 after 的, 旌表, 保证, 记载, 奖励.
    - **A verb with an entry used as a noun modifier is an event with its own aspect and modal triple**:
      - 救援 物资 → `(物资 :mod (救援-01 :aspect process))`;
      - 武装 成员 → `(成员 :mod (武装-01 :aspect performance))`;
      - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`;
      - 攻击 命令 → `(命令 :mod (攻击-01))`.
      - But 守节 守孝 行为, 建造 程序 and 守节 妇女 stayed word `:mod` nodes (`(行为 :mod (and (守节) (守孝)))`).
    - A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.
  - Light verb 进行 + an event noun → the noun is the predicate (并未 … 进行 关怀 → `(关怀-01 :polarity - :mod (并未) …)`). 做出 决定 → `(决定-01 …)`. In the HK gold, 作 and 作出 stayed verbs: 作 弹性 工作 安排 → `(作-01 :ARG1 (安排-01 …))`.
  - Progressive 正/正在 → no node; `:aspect activity`.
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01 …). Idioms used as attributes → `:mod`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01.
- **开始/继续 + verb → the verb is the head and the aspectual verb hangs under it**: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))`.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`. 有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`. 上报 礼部 奏请 旌表 → `(上报-01 :ARG2 礼部 :purpose (奏请-00 :ARG1 (旌表)))`.
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument`.
  - 发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`. 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - 面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`.
  - "X 是 … Y ， 致力 于 Z" → `(and (identity-91 …) (致力于-01 :ARG0 X …))`.
  - A noun "used for / tool of" an event: 用于 表扬 … 的 奖励 → `(奖励 :purpose (表扬-01 …))`; 炫耀 地位 的 工具 → `(工具 :instrument-of (炫耀-01 …))`.
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站). A company name includes 游戏/集团. A named war or operation → `(war :name "1027" "行动")`.
  - An abbreviation in brackets goes into the same name: 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`. In the Gaza gold, 简称 UNRWA → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - Quotation marks are not ops. Book-title marks 《 》: drop them, except in the tabloid newspaper text, in news and in game titles.
  - A title after a surname is part of the name (三井 镇长).
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局). But a country + its army splits: 以色列 国防军 → `(armed-organization :name (name :op1 "国防军") :possessor-of (country "以色列"))`.
  - **Places inside places nest with `:part`, the smaller place as the parent**: `(各区 :part (city "香港"))`, `(city "代尔拜莱赫" :part (中部 :part (local-region "加沙" "地带")))`, `(各地 :part (country "中国"))`. Both runs wrote `:part-of` here. Writing a run of place tokens as one name is also accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`. 林氏 贞孝坊 → `(贞孝坊 :mod (individual-person "林氏"))`.
- **Entity types:**
  - Languages → language. Companies → company. Channels and programs → broadcast-program. Shows, series, episodes and tours → show.
  - News media → newspaper. Facebook/Twitter → cultural-artifact. 维基百科 → organization. 天文台 → `(organization :name "天文台")`.
  - 联合国 agencies and international NGOs → international-organization. Universities → university. 美术馆 → museum.
  - 梵蒂冈 → country. 天主教 → religious-organization. 台湾 → country-region. 加沙 → local-region. 欧洲 → continent.
  - Armed forces → military or armed-organization. 纳粹 → political-party. Named earthquake → earthquake. Elections, exams and named operations → event.
  - Government bodies (国会, 铸币局, 气象署, 港府, 礼部, 官方 in the archway gold) → government-organization. A plain 当局, 政府, 教育局 usually stays a word node.
  - X 籍 (party membership) → `(political-party …)` as a modifier. 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality "澳大利亚"))`.
- **Persons, roles, pronouns:**
  - An office: `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. -91 (and have-rel-role-91 in the archway gold) is also accepted. 教宗 → `:ARG3 (教宗)` with no ARG2.
  - Kinship → `have-rel-role-92 :ARG2 Y :ARG3 (妻子)`. Professional apposition → `have-role-91 :ARG3`; other appositions → identity-91. 守节 寡妇 廖黄氏 → `(person "廖黄氏" :mod (寡妇 :mod (守节)))` also occurred.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`. 他们 → plural. 我们 → 1st plural. 咱/咱们 → `:refer-person incl`.
    - Non-human 它/此/这 → thing, or the clause variable. A pronoun whose referent is in the same sentence is that referent's variable.
  - An omitted subject → no node. 两人 → `(人 :quant 2)`. X 等 人 → `:example (and X (等))`. "X 之一" → include-91.
  - "遇难者 中 1 人 为 A ， 1 人 来自 B …" → `(include-91 :ARG1 (and (person :quant 1 …) …) :ARG2 (遇难者))`.
  - An indefinite 多少/什么/任何 that is not a question stays a word node. `umr-unknown` only in real questions.
  - Agent nouns: keep single tokens whole (工作者, 考生, 网民, 幸存者, 遇难者). Split two-token phrases (同性恋 者 → `(者 :mod (同性恋))`). 工作 人员 → `(人员 :ARG0-of (工作-01))`.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 每队, 时装周, 坏事, 首款, 邻国, 剧中, 俯视图, 陋习.
  - Subject-field modifiers → `:mod`. Subject matter (庆典 活动, 有关 X 的 记载 → `(记载 :topic X)`) → `:topic`.
  - Stative adjectives with an entry are events: 奇怪-01, 严重-01, 大-01, 著名-01, 众多-01, 异常-01, 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01, 有限-01. Words with no entry as predicates → have-mod-91.
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 有名, 显赫, 富有).
  - **Degree words: write the word as a node.** 非常 看重 → `:degree (非常)`; 极为 普遍 → `(普遍-01 :degree (极为))`; 很 低 → `:mod (很)`. Do not write `:degree intensifier/downtoner`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`; 最 早 的 记载 → `(记载 :mod (早 :degree (最)))` also occurred.
  - 超过/不到 + a quantity: `(超过-01 :ARG1 (temporal-quantity …))`; `:mod (超过)` also occurred. 至少/总共 N → `:mod (至少)`.
- **Reported speech:**
  - The content is the ARG1 of the reporting verb. 对/向 X 表示 → `:ARG2 X`.
  - X 引用 报导 → `(引用-01 :ARG1 (报导-01 :ARG1 content))`.
  - 据 X 报告/显示 (with a verb) → that verb is the root.
  - **据/根据 X (的 报道) with no verb → the content is the root**, with `:ARG1-of (have-source-91 :ARG2 X)` or `:source X`. 根据 2013 年 厦门 晚报 的 报道 ， P → `(P … :source (报道 :source (newspaper "厦门" "晚报")))`. Never make 报道-01 the root here; P is full-affirmative.
  - 是否 X → truth-value.
- **Discourse connectives:**
  - **因为/由于 X ，所以 Y and 因 X 而 Y → `(have-cause-91 :ARG1 Y :ARG2 X)`.** Never have-reason-91 here; both runs did this three times in the archway text.
    - A 由于 B 而 C ，所以 D → `(have-cause-91 :ARG1 D :ARG2 (consecutive B C))`.
    - X 是 因为 A 而 衍生 的 产物 → `(identity-91 :ARG1 X :ARG2 (产物) :cause A)`.
  - A 致使 B → `(have-cause-91 :ARG1 B :ARG2 A)`.
  - 因/因为 X with no 所以 or 而 → `(Y :cause X)`.
  - Keep 导致/造成 as the root verb (ARG1 cause, ARG2 result). As a relative: 因 X 而 导致 的 意外 → `(意外 :ARG1-of (导致-01 :ARG0 X))`.
  - 受 X 影响 → `:cause (影响-01 :ARG0 X)`.
  - Consequences listed right after an event → `(event :cause-of (and …))`.
  - 因此 → have-reason-91, or `:reason (thing)` when the cause is in the previous sentence.
  - **but-91: the clause after 但/然而/不过/还是 is `:ARG2`.**
    - A sentence-initial 不过/但/然而 → `(but-91 :ARG2 whole-sentence)`, with no ARG1.
    - "A ， 但 B" inside one sentence → `(but-91 :ARG1 A :ARG2 B)`. Never leave out ARG1 there. 虽然 X ，但 Y → the same; :op1/:op2 also occurred.
    - 即使 X ， (还是) Y → `(but-91 :ARG1 X :ARG2 Y)`.
  - 尽管 X (after the main clause) → `(have-concession-91 :ARG1 main :ARG2 X)` or `:concession X`.
  - Two clauses about different subjects that contrast → `contrast-91`. "A ， 而 B 则 …" and "一般 为 X ， 少数 则 为 Y" → `and-contrast` (archway gold, three times). Drop 则/却.
  - A plain linking 而 → `and`. 而是/而非 → `and-but`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`.
  - Purpose 为/为了/以/用以 X → `:purpose`.
  - 除了 X 外 → `:subtraction X`.
  - **例如/如 at the start of a sentence → `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)`.** The archway gold had ARG1 implicit-predicate, coreferent with the previous sentence's event; earlier golds left out ARG1.
  - …，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))` or `(whole :example …)`. A sentence-initial "其他 有名 的 X 包括 A 和 B" kept 包括-01 inside have-example-91.
    - X 等 Y → `(Y :example X)`. Inside an identity: 为 “钦旌节孝” 等 → `:ARG2 (have-example-91 :ARG1 subject :ARG2 (钦旌节孝))`.
  - 此外/另外/同时 at the start of a sentence → usually dropped.
  - `consecutive` only for marked sequences (随后/然后/之后/于是/随即), procedures (查访 后 报告 ， 然后 上报), plot and incident narration, and obvious sequences. Otherwise use `and`.
  - Between nouns: 和/及/、 → `and`; 或 → `or`.
- **Adverbs:**
  - Usually drop 并, 则, 就, 便, 终于.
  - Keep these as `:mod (word)`: 都, 又, 已/已经, 曾, 同样, 甚至, 却, 只/只能/只有/仅, 均, 仍然/仍, 一度, 全面, 全员, 原本, 本人, 其实, 并未. 亦 and 还 were kept as `:mod` in the archway gold and dropped in others.
  - Time words → `:temporal` (最终, 后来, 当时, 一直, 随后, 后续, 近期, 事先, 过去, 立刻, 最后, 不久).
  - Manner words → `:manner` (亲自, 亲, 公开, 逐步, 直接, 重新, 及时, 适度, 强制, 一并, 正面, 稳定, 精确, 清楚, 大肆).
  - Frequency words (经常, 通常, 每天, 多次) → `:frequency` (`:mod` also occurred).
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)`. With an event noun or an abstract thing → drop the 中/上. 牌坊 上 → `:place (牌坊 :direction (上))` also occurred.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A part of a place or object → `(part :part whole)`, e.g. `(港口 :part (北部 :part (加沙)))`. 车队 的 7 名 工作者 → `(工作者 :part (车队))`.
  - X 被 Y 的 位置 → `(位置 :place-of (Y-event …))`.
  - Moving to a place → `:goal`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是 → identity-91 with `:polarity -`.
    - "A 为 B 的 一种 ， 是 C" (two predications on one subject) → identity-91 nested: `(identity-91 :ARG1 (identity-91 :ARG1 A :ARG2 B) :ARG2 C)`; `and` is the fallback.
    - "X 是 由 A 设计 的 Y" → the verb is the root.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)`.
  - **有/拥有 with an owner → have-91 (`(have-91 :ARG0 军队 :ARG1 (and 盟友 资源))`), never exist-91, 有-03 or 拥有-01.**
  - exist-91 for:
    - a place with something in it: 台金 地区 内 有 至少 10 座 X; 湖南省 至少 有 1 座;
    - "A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`.
  - 有 学校/有 学生/有 学者 (some) → `(学校 :quant (有))` or no node, with no have/exist node.
  - Passive 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)`.
- **Quantities:** `:quant` and `:unit` go on the counted noun. 7 名 工作者 → `(工作者 :quant 7 :unit (名))`; 10 座 牌坊 → `(牌坊 :quant 10 :unit (座))`; 约 100 公吨 粮食 → `(粮食 :quant (约 :op1 100) :unit (公吨))`.
  - 约 N → `(约 :op1 N)`; N 以上 → `(以上 :op1 N)`.
  - Distances → distance-quantity. Earthquake magnitudes → seismic-quantity. Percentages → percentage-entity. Temperatures → temperature-quantity.
  - 部分/许多/所有/各/大部分 → `:mod` or `:quant`.
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`.
  - 让/使/令 + person + verb → `(让-02/令-01 :ARG0 :ARG1 person :ARG2 verb)`.
  - Negation 不/未/没/无需 → `:polarity -`.
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`; 身亡-01 / 不治身亡-01 / 惨死-01 take `:ARG0`.
- **Demonstratives and possession:**
  - 此/这/该/这种/这场/这次 X → `(X :mod (word))`. 这座 牌坊 → `(牌坊 :mod (这) :unit (座))`.
  - X 的 Y → `(Y :possessor-of X)`. This inverted form is in four golds. `(Y :possessor X)` occurred in older golds.
  - Members → `:part`. Body parts → `:part-of`.
- **Aspect:** never use `achievement`.
  - A single completed event, including a purpose or a historical event (表扬, 兴建, 执政 in history) → `performance`.
  - Ongoing → `activity`.
  - States, identity, have-91/exist-91, 须-01, 认为, holding a post, 掌控 (a procedure) → `state`.
    - Scene descriptions with 着/著, 降 暴雨, 维持, 被 困 and statements of results are also `state`.
  - Customary acts, policies and rules → `habitual`.
  - Attempts → `endeavor`. Unfinished movement → `endeavor`.
  - 水浸, 倾泻 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`. An era word node does not need one.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :contained X)`.
  - Generic or permanent states → `(present-reference :overlap X)` or `(document-creation-time :overlap X)`. States still true now → `(document-creation-time :overlap X)`.
  - **Encyclopedia and history text: give almost every event its own triple with document-creation-time** (`:before` for past events, `:overlap` for present states). Add only a few intra-sentence links (X 后 Y, a purpose). Do not chain every event of the sentence with `:overlap`; the runs did, the gold did not.
  - News: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it. Plot summaries and incident narration: chain the main events of successive sentences.
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`;
    - a `:temporal` event → `(X :contained main)`;
    - a purpose → `(main :overlap sub)`, or `(main :after sub)`;
    - reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 6. The current notes already hold what you wrote from the earlier parts.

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
(s1i / identity-91
    :ARG1 (s1c / company
        :name (s1n / name :op1 "城市" :op2 "电视"))
    :ARG2 (s1t / 电视台
        :mod (s1s / 收费-01
            :aspect state)
        :place (s1co / country
            :name (s1cn / name :op1 "加拿大"))
        :quant 1
        :unit (s1u / 间)
        :ARG0-of (s1b / 广播-01
            :medium (s1l / language
                :name (s1ln / name :op1 "普通话"))
            :temporal (s1d / 时段
                :quant (s1q / 大部分))
            :aspect habitual)
        :ARG0-of (s1e / 设有-01
            :ARG1 (s1k / 时段
                :mod (s1j / 节目
                    :medium (s1a / and
                        :op1 (s1l2 / language
                            :name (s1l2n / name :op1 "韩语"))
                        :op2 (s1l3 / language
                            :name (s1l3n / name :op1 "越南语")))))
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :ARG1-of (s2d / have-degree-91
                :ARG2 (s2b / 大)
                :ARG3 (s2z / 最))
            :part-of (s2t / 该台))
        :ARG2 (s2m / company
            :name (s2n / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2r / have-rel-role-92
                :ARG2 (s2p / company
                    :name (s2pn / name :op1 "新" :op2 "时代" :op3 "集团"))
                :ARG3 (s2sb / 子公司)))
        :aspect state)
    :op2 (s2h / 设-01
        :ARG1 (s2hq / 总部
            :part-of s2m)
        :ARG3 (s2c1 / city
            :name (s2c1n / name :op1 "列治文")
            :part-of (s2r1 / local-region
                :name (s2r1n / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2pr1 / province
                    :name (s2pr1n / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2l / 设有-01
        :ARG0 s2m
        :ARG1 (s2br / 分部)
        :ARG2 (s2c2 / city
            :name (s2c2n / name :op1 "列治文山")
            :part-of (s2r2 / local-region
                :name (s2r2n / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2pr2 / province
                    :name (s2pr2n / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3o / and
    :op1 (s3e / 设有-01
        :ARG0 (s3t / 该台)
        :ARG1 (s3c / 频道
            :quant 2
            :unit (s3cu / 条)
            :ARG1-of (s3i / identity-91
                :mod (s3fb / 分别)
                :ARG2 (s3a / and
                    :op1 (s3m / 频道
                        :mod (s3z / 主)
                        :ARG0-of (s3p / 播放-01
                            :manner (s3b / 标清)
                            :aspect habitual))
                    :op2 (s3h / broadcast-program
                        :name (s3hn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                        :ARG0-of (s3p2 / 播放-01
                            :manner (s3g / 高清)
                            :aspect habitual)))
                :aspect state))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3j / 接收-01
        :ARG1 s3m
        :place (s3q / 全国)
        :instrument (s3y / and
            :op1 (s3y1 / 电视
                :mod (s3y1m / 有线))
            :op2 (s3y2 / 电视
                :mod (s3y2m / 宽带))
            :op3 (s3y3 / 电视
                :mod (s3y3m / 卫星)))
        :aspect state)
    :op3 (s3k / 播放-01
        :ARG1 s3h
        :place (s3s / 系统
            :mod (s3s1 / 电视
                :mod (s3s2 / 宽带))
            :possessor (s3bc / company
                :name (s3bn / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3ch / 初期
            :part-of (s3qb / 启-01
                :ARG1 (s3qp / 播-01
                    :aspect performance)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG1 (s4f2 / 频道
            :quant 2
            :unit (s4u / 条)
            :part-of (s4c / company
                :name (s4cn / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4f1 / 频道
            :mod (s4z / 主)
            :part-of (s4x / company
                :name (s4xn / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4r / have-rel-role-92
                    :ARG2 s4c
                    :ARG3 (s4sb / 姊妹台))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG0 s4f2
        :place (s4q / 全国)
        :manner (s4s / 讯号
            :mod (s4t / 同一))
        :mod (s4g / 各自)
        :aspect habitual)
    :op3 (s4n / 设-01
        :ARG1 (s4b / and
            :op1 (s4b1 / 版
                :mod (s4e1 / 加东))
            :op2 (s4b2 / 版
                :mod (s4e2 / 加西)))
        :polarity -
        :aspect state))

# ::snt 5
# sentence level graph:
(s5t / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5wn / name :op1 "世界" :op2 "电视")
        :place (s5v / city
            :name (s5vn / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6l / individual-person
            :name (s6ln / name :op1 "刘天均"))
        :ARG1 (s6t / 该台)
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6p / 牌照
            :mod (s6m1 / 地区性)
            :mod (s6m2 / 电视
                :mod (s6m3 / 收费))
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6o / government-organization
                    :name (s6on / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (s6id / identity-91
                        :ARG2 (s6cr / organization
                            :name (s6crn / name :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6d1 / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6b / 播-01
            :aspect performance)
        :temporal (s6d2 / date-entity
            :year 1982)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :mod (s7b / 广播-01
                :ARG0 (s7w / company
                    :name (s7wn / name :op1 "世界" :op2 "电视"))
                :aspect habitual))
        :ARG1 (s7p / province
            :name (s7pn / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7w
        :ARG1 (s7g / 社群
            :mod (s7z / 族裔
                :mod (s7sh / 少数))
            :part-of (s7n / 省内))
        :manner (s7y / 语言
            :ARG2-of (s7i / include-91
                :ARG1 (s7e / and
                    :op1 (s7y1 / language
                        :name (s7y1n / name :op1 "粤语"))
                    :op2 (s7y2 / language
                        :name (s7y2n / name :op1 "国语"))
                    :op3 (s7y3 / language
                        :name (s7y3n / name :op1 "旁遮普语"))
                    :op4 (s7y4 / 等))))
        :aspect habitual)
    :op3 (s7h / 设-01
        :ARG1 (s7q / 总部)
        :ARG3 (s7rd / road
            :name (s7rn / name :op1 "温哥华" :op2 "市甘比街"))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :ARG1 (s8t / 该台)
        :ARG2 (s8b / 播放-01
            :ARG0 s8t
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8d / 当年)
        :polarity -
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8s / 收入)
        :ARG1 (s8f / 收费-01
            :ARG1 (s8h / 定义户)
            :aspect habitual)
        :aspect state)
    :op3 (s8q / 取消-01
        :ARG1 (s8x / 限制-01
            :ARG1 s8t
            :mod (s8c / 此)
            :aspect state)
        :temporal (s8dt / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9s / 申请-01
        :ARG0 (s9w / company
            :name (s9wn / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9l / 牌照
            :mod (s9m1 / 全国性)
            :medium (s9lg / language
                :name (s9lgn / name :op1 "中文"))
            :mod (s9m2 / 电视
                :mod (s9m3 / 收费)))
        :ARG2 (s9c / organization
            :name (s9cn / name :op1 "CRTC"))
        :temporal (s9d1 / date-entity
            :year 1983)
        :aspect performance)
    :op2 (s9bt / but-91
        :ARG2 (s9p / 批-01
            :ARG0 (s9g / 当局)
            :ARG1 (s9y / 予-01
                :ARG0 s9g
                :ARG1 s9l
                :ARG2 (s9z / company
                    :name (s9zn / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                    :ARG1-of (s9cb / 创办-01
                        :ARG0 (s9zj / individual-person
                            :name (s9zjn / name :op1 "章建国")
                            :ARG1-of (s9r / have-rel-role-92
                                :ARG2 (s9xh / individual-person
                                    :name (s9xhn / name :op1 "章小蕙"))
                                :ARG3 (s9fa / 父)))
                        :place (s9dd / city
                            :name (s9ddn / name :op1 "多伦多"))
                        :aspect performance)
                    :ARG1-of (s9jc / 简称-01
                        :ARG2 (s9zw / 电视
                            :mod (s9zm / 中文))))
                :aspect performance)
            :temporal (s9d2 / date-entity
                :year 1984)
            :aspect performance)))

# ::snt 10
# sentence level graph:
(s10h / have-reason-91
    :ARG1 (s10j / 加入-01
        :ARG0 (s10g / 当局)
        :ARG1 (s10k / 条款
            :ARG0-of (s10l / 限制-01
                :ARG1 (s10t / 该台)
                :ARG2 (s10lu / 落地-00
                    :ARG0 s10t
                    :place (s10p / province
                        :name (s10pn / name :op1 "卑诗省"))
                    :temporal (s10n / 内
                        :op1 (s10tq / temporal-quantity
                            :quant 2
                            :unit (s10un / 年)
                            :temporal (s10qb / 后
                                :op1 (s10qp / 启-01
                                    :ARG1 (s10qq / 播-01
                                        :aspect performance)
                                    :aspect performance))))
                    :polarity -
                    :aspect state)
                :cause-of (s10r / 让-02
                    :ARG0 s10k
                    :ARG1 (s10w / company
                        :name (s10wn / name :op1 "世界" :op2 "电视"))
                    :ARG2 (s10m / 维持-01
                        :ARG0 s10w
                        :ARG1 (s10d / 地位
                            :possessor s10w
                            :mod (s10v / 电视台
                                :mod (s10o / 唯一)
                                :medium (s10lg / language
                                    :name (s10lgn / name :op1 "中文"))
                                :place (s10sn / 省内)))
                        :aspect state)
                    :aspect state)
                :aspect state))
        :place (s10pz / 牌照
            :possessor (s10zw / company
                :name (s10zn / name :op1 "中文" :op2 "电视")))
        :aspect performance)
    :ARG2 (s10a / 认为-02
        :ARG0 s10g
        :ARG1 (s10z / 支持-01
            :ARG0 (s10dq / local-region
                :name (s10dqn / name :op1 "温哥华" :op2 "地区"))
            :ARG1 (s10dt / 电视台
                :quant 2
                :unit (s10du / 间)
                :medium (s10lg2 / language
                    :name (s10lg2n / name :op1 "中文"))
                :ARG0-of (s10cp / 竞争-01
                    :manner (s10xi / 相互)
                    :aspect state))
            :polarity -
            :aspect state)
        :cause (s10cq / 处于-01
            :ARG1 (s10b / 广播业正
                :mod (s10bm / 电视
                    :mod (s10bz / 中文)))
            :ARG2 (s10jd / 阶段
                :mod (s10qs / 起步))
            :temporal (s10dn / 当年)
            :aspect state)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / 宣布-01
    :ARG0 (s11b / and
        :op1 (s11x / company
            :name (s11xn / name :op1 "新" :op2 "时代" :op3 "集团")
            :possessor (s11f / individual-person
                :name (s11fn / name :op1 "冯永发")
                :ARG1-of (s11i / identity-91
                    :ARG2 (s11sr / 商人
                        :mod (s11hy / 华裔)
                        :place (s11v / city
                            :name (s11vn / name :op1 "温哥华"))))))
        :op2 (s11t / company
            :name (s11tn / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
    :ARG1 (s11c / and
        :op1 (s11g1 / 收购-01
            :ARG0 s11b
            :ARG1 (s11zc / 资产
                :possessor (s11z / company
                    :name (s11zn / name :op1 "中文" :op2 "电视")))
            :manner (s11s / 斥资-01
                :ARG2 (s11m1 / monetary-quantity
                    :quant 9250000
                    :unit (s11u1 / 加元))
                :aspect performance)
            :aspect performance)
        :op2 (s11g2 / 收购-01
            :ARG0 s11b
            :ARG1 (s11gt / company
                :name (s11gn / name :op1 "国泰" :op2 "电视"))
            :instrument (s11m2 / monetary-quantity
                :quant 380
                :unit (s11u2 / 万元))
            :aspect performance))
    :temporal (s11d / date-entity
        :year 1992)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12k / consecutive
    :op1 (s12a / and
        :op1 (s12p1 / 批准-01
            :ARG0 (s12c / organization
                :name (s12cn / name :op1 "CRTC"))
            :ARG1 (s12d / 交易
                :quant 2
                :unit (s12u / 项))
            :temporal (s12d1 / date-entity
                :year 1993
                :month 10)
            :aspect performance)
        :op2 (s12p2 / 批准-01
            :ARG0 s12c
            :ARG1 s12d
            :temporal (s12d2 / date-entity
                :year 1993
                :month 12)
            :aspect performance))
    :op2 (s12o / contrast-91
        :ARG1 (s12g1 / 改组-01
            :ARG1 (s12l1 / 牌照
                :mod (s12m1 / 地区性)
                :mod (s12e1 / 电视)
                :ARG0-of (s12s1 / 属-02
                    :ARG1 (s12gt / company
                        :name (s12gn / name :op1 "国泰" :op2 "电视"))))
            :end-state (s12cc / company
                :name (s12ccn / name :op1 "城市" :op2 "电视"))
            :aspect performance)
        :ARG2 (s12g2 / 改组-01
            :ARG1 (s12l2 / 牌照
                :mod (s12m2 / 全国性)
                :mod (s12e2 / 电视)
                :ARG0-of (s12s2 / 属-02
                    :ARG1 (s12zt / company
                        :name (s12zn / name :op1 "中文" :op2 "电视"))))
            :end-state (s12xs / company
                :name (s12xn / name :op1 "新" :op2 "时代" :op3 "电视"))
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13j / 继续-01
        :ARG0 (s13c / company
            :name (s13cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s13b / 广播-01
            :ARG0 s13c
            :place (s13i / 以内
                :op1 (s13p / province
                    :name (s13pn / name :op1 "卑诗省")))
            :aspect habitual)
        :temporal (s13h / 后
            :op1 (s13g / 改组-01
                :aspect performance))
        :aspect activity)
    :op2 (s13d / identity-91
        :ARG1 (s13y / 语言
            :topic (s13s / 服务-01
                :aspect habitual)
            :mod (s13m / 主要))
        :ARG2 (s13e / and
            :op1 (s13l1 / language
                :name (s13l1n / name :op1 "粤语"))
            :op2 (s13l2 / language
                :name (s13l2n / name :op1 "普通话")))
        :aspect state)
    :op3 (s13k / 开始-01
        :ARG1 (s13f / 播放-01
            :ARG0 s13c
            :ARG1 (s13n / 节目
                :possessor (s13at / company
                    :name (s13an / name :op1 "亚洲" :op2 "电视")))
            :aspect habitual)
        :aspect performance)
    :op4 (s13bt / but-91
        :ARG2 (s13z / 制作-01
            :ARG0 s13c
            :ARG1 (s13o / 节目
                :quant (s13q / 一些)
                :mod (s13bd / 本地))
            :aspect habitual)))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14x / company
        :name (s14xn / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14x
        :ARG1 (s14c / company
            :name (s14cn / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14rn / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14j / 集中-01
            :ARG0 s14x
            :ARG1 (s14f / 发展-01
                :ARG0 s14x
                :ARG1 (s14e / company
                    :name (s14en / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect process)
            :aspect process)
        :aspect process)
    :temporal (s14d / date-entity
        :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15r / company
        :name (s15rn / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15z / 转型-01
            :ARG1 (s15t / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15y / 台
                :mod (s15v / 电视
                    :mod (s15u / 有线)))
            :end-state (s15f / 频道
                :mod (s15g / 广播
                    :mod (s15h / 地面)))
            :aspect process)
        :op2 (s15j / 加入-01
            :ARG0 s15r
            :ARG1 (s15d / 电视节目
                :mod (s15l / 语言
                    :quant 11
                    :unit (s15k / 种)))
            :aspect process))
    :temporal (s15x / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16g / 改变-01
        :ARG0 (s16x / company
            :name (s16xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s16c / 初衷)
        :temporal (s16h / 后来)
        :aspect performance)
    :op2 (s16b / 表示-01
        :ARG0 s16x
        :ARG1 (s16w / 无意-01
            :ARG0 s16x
            :ARG1 (s16f / 放弃-01
                :ARG0 s16x
                :ARG1 (s16p / 牌照
                    :possessor (s16t / company
                        :name (s16tn / name :op1 "城市" :op2 "电视")))
                :aspect process)
            :aspect state)
        :place (s16t2 / 听证会
            :mod (s16cr / organization
                :name (s16crn / name :op1 "CRTC")))
        :aspect performance)
    :op3 (s16o / 告吹-00
        :ARG1 (s16j / 计划-01
            :ARG0 s16x
            :aspect process)
        :reason (s16z / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17h / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17r / 改革-01
            :ARG1 (s17c / company
                :name (s17cn / name :op1 "城市" :op2 "电视"))
            :frequency (s17zd / 再度)
            :aspect performance)
        :op2 (s17t / 转型-01
            :ARG1 s17c
            :end-state (s17f / 频道
                :quant 1
                :unit (s17u / 个)
                :mod (s17q / 全)
                :medium (s17l / language
                    :name (s17ln / name :op1 "普通话")))
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :aspect performance)
        :op3 (s17y / 转移-01
            :ARG1 (s17o / 对象)
            :source (s17m1 / 移民
                :mod (s17hk / 香港)
                :ARG0-of (s17j1 / 讲-01
                    :ARG1 (s17l2 / language
                        :name (s17l2n / name :op1 "粤语"))
                    :aspect habitual))
            :end-state (s17e / and
                :op1 (s17m2 / 移民
                    :mod (s17cn2 / 中国)
                    :ARG0-of (s17j2 / 讲-01
                        :ARG1 (s17l3 / language
                            :name (s17l3n / name :op1 "普通话"))
                        :aspect habitual))
                :op2 (s17m3 / 移民
                    :mod (s17tw / 台湾)
                    :ARG0-of (s17j3 / 讲-01
                        :ARG1 s17l3
                        :aspect habitual)))
            :aspect performance)
        :op4 (s17g / 改为-01
            :ARG1 s17c
            :ARG2 (s17b / 播放-01
                :ARG0 s17c
                :ARG1 (s17n / 节目
                    :ARG1-of (s17z / 制作-01
                        :ARG0 (s17tv / and
                            :op1 (s17tv1 / 电视台
                                :place (s17dl / country-region
                                    :name (s17dln / name :op1 "中国" :op2 "大陆")))
                            :op2 (s17tv2 / 电视台
                                :place (s17tw2 / country-region
                                    :name (s17tw2n / name :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17i / 增加-01
        :ARG1 (s17m / 移民
            :ARG0-of (s17ly / 来自-01
                :ARG1 (s17cc / and
                    :op1 (s17c1 / country
                        :name (s17c1n / name :op1 "中国"))
                    :op2 (s17c2 / country-region
                        :name (s17c2n / name :op1 "台湾")))
                :aspect state)
            :ARG0-of (s17cz / 操-01
                :ARG1 (s17pl / language
                    :name (s17pln / name :op1 "普通话"))
                :aspect habitual))
        :manner (s17x / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG1 (s18x / company
            :name (s18xn / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG2 (s18s / 市场
            :mod (s18tv / 电视)
            :possessor (s18m / 移民
                :mod (s18hk / 香港)
                :medium (s18l / language
                    :name (s18ln / name :op1 "粤语"))))
        :aspect performance)
    :op2 (s18g / 调往-01
        :ARG1 (s18n / 节目
            :quant (s18q / 部分
                :mod (s18sm / 小))
            :possessor (s18c / company
                :name (s18cn / name :op1 "香港" :op2 "亚洲" :op3 "电视")))
        :ARG2 s18x
        :purpose (s18b / 播放-01
            :ARG0 s18x
            :ARG1 s18n
            :aspect habitual)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19s / 申请-01
    :ARG0 (s19c / company
        :name (s19cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG0 s19c
        :ARG1 (s19p / 牌照
            :possessor s19c)
        :source (s19e1 / 电视
            :mod (s19m1 / 地区性)
            :mod (s19m2 / 收费))
        :ARG2 (s19e2 / 电视
            :mod (s19m3 / 全国性)
            :mod (s19m4 / 收费))
        :aspect process)
    :ARG2 (s19r / organization
        :name (s19rn / name :op1 "CRTC"))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请-01
            :aspect performance)
        :temporal (s20d / date-entity
            :year 2001
            :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20c / company
            :name (s20cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20b / 播放-01
            :ARG0 s20c
            :place (s20q / 全国)
            :aspect habitual)
        :temporal (s20e / date-entity
            :year 2001
            :season (s20se / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21m / 迁至-01
        :ARG1 (s21u / and
            :op1 (s21h / 总部
                :place (s21cv / city
                    :name (s21cvn / name :op1 "温哥华")
                    :part-of (s21cr / country-region
                        :name (s21crn / name :op1 "加西")))
                :part-of (s21t / 该台))
            :op2 (s21x / company
                :name (s21xn / name :op1 "新" :op2 "时代" :op3 "电视")))
        :ARG2 (s21b / building
            :name (s21bn / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :ARG0-of (s21sh / 属-02
                :ARG1 (s21g / company
                    :name (s21gn / name :op1 "新" :op2 "时代" :op3 "集团"))))
        :source (s21o / 旧址
            :place (s21r / road
                :name (s21rn / name :op1 "百老汇" :op2 "西街")
                :part-of (s21vc / city
                    :name (s21vn / name :op1 "温哥华" :op2 "市"))))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :aspect performance)
    :op2 (s21c / 采用-01
        :ARG0 s21h
        :ARG1 (s21y / 用具
            :mod (s21z / 摄影)
            :mod (s21zz / 数码制式))
        :manner (s21q / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22s / 申请-01
    :ARG0 (s22c / company
        :name (s22cn / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22b / 创办-01
        :ARG0 s22c
        :ARG1 (s22p / 频道
            :mod (s22o / 另)
            :quant 1
            :unit (s22u / 条)
            :mod (s22m1 / 全国性)
            :mod (s22m2 / 电视
                :mod (s22m3 / 收费))
            :ARG0-of (s22k / 播放-01
                :ARG1 (s22n / 节目
                    :medium (s22l / language
                        :name (s22ln / name :op1 "普通话")))
                :mod (s22z / 主要)
                :aspect habitual))
        :aspect process)
    :ARG2 (s22r / organization
        :name (s22rn / name :op1 "CRTC"))
    :manner (s22y / 名义
        :ARG1-of (s22i / identity-91
            :ARG2 (s22t / broadcast-program
                :name (s22tn / name :op1 "Talentvision" :op2 "II"))))
    :temporal (s22d / date-entity
        :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23p / 批-01
        :ARG1 (s23s / 申请-01
            :aspect performance)
        :mod (s23z / 曾)
        :temporal (s23d / date-entity
            :year 2009)
        :aspect performance)
    :op2 (s23bt / but-91
        :ARG2 (s23q / 启-01
            :ARG0 (s23t / 该台)
            :ARG1 (s23b / 播-01
                :aspect performance)
            :temporal (s23y / 一直)
            :polarity -
            :aspect performance)))

# ::snt 24
# sentence level graph:
(s24c / consecutive
    :op1 (s24s / 申请-01
        :ARG0 (s24x / company
            :name (s24xn / name :op1 "新" :op2 "时代"))
        :ARG1 (s24b / 创办-01
            :ARG0 s24x
            :ARG1 (s24t / broadcast-program
                :name (s24tn / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :temporal (s24d1 / date-entity
            :year 2012
            :month 6)
        :manner (s24r / 重新)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 (s24s2 / 申请-01
            :aspect performance)
        :temporal (s24d2 / date-entity
            :year 2013
            :month 2)
        :frequency (s24z / 再次)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG1 (s24k / 播-01
            :aspect performance)
        :manner (s24y / 名义
            :ARG1-of (s24i / identity-91
                :ARG2 (s24h / broadcast-program
                    :name (s24hn / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))))
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25p / 播放-01
    :ARG0 (s25f / 频道
        :mod (s25z / 主)
        :part-of (s25c / company
            :name (s25cn / name :op1 "城市" :op2 "电视")))
    :ARG1 (s25d / 电视剧
        :quant 3
        :unit (s25u / 套)
        :ARG1-of (s25g / 购-01
            :source (s25a / and
                :op1 (s25m / country-region
                    :name (s25mn / name :op1 "中国" :op2 "大陆"))
                :op2 (s25t / country-region
                    :name (s25tn / name :op1 "台湾")))
            :mod (s25y / 主要)
            :aspect performance))
    :temporal (s25x / 现时)
    :frequency (s25q / 每天)
    :mod (s25zd / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26d / 电视剧
        :mod (s26g / 该)
        :quant 3
        :unit (s26u / 文件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26tq / temporal-quantity
            :quant 1
            :unit (s26un / 天)))
    :purpose (s26y / 迎合-01
        :ARG1 (s26a / 观众
            :part (s26z / 时区
                :mod (s26b / 不同)))
        :aspect process)
    :purpose (s26h / 配合-01
        :ARG1 (s26f / 覆盖-01
            :ARG0 (s26t / 该台)
            :ARG1 (s26l / 两岸
                :mod (s26e / 东西))
            :manner (s26s / 讯号
                :mod (s26o / 单一))
            :aspect process)
        :aspect process)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27h / have-91
    :ARG1 (s27c / company
        :name (s27cn / name :op1 "城市" :op2 "电视"))
    :ARG2 (s27n / 节目
        :mod (s27tv / 电视)
        :ARG1-of (s27z / 自制-01
            :ARG0 s27c
            :aspect habitual))
    :purpose (s27m / 满足-01
        :ARG0 s27c
        :ARG2 (s27t / 条款
            :mod (s27p / 制作-01
                :mod (s27b / 本地)
                :aspect state)
            :ARG1-of (s27d / 定下-01
                :ARG0 (s27r / organization
                    :name (s27rn / name :op1 "CRTC"))
                :aspect performance))
        :aspect process)
    :subtraction (s27g / 购入-01
        :ARG0 s27c
        :ARG1 (s27n2 / 节目
            :mod (s27tv2 / 电视))
        :source (s27o / 海外)
        :aspect habitual)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28n / 节目
            :mod (s28x / 新闻)
            :mod (s28z / 自制)
            :possessor (s28c / company
                :name (s28cn / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28i / identity-91
                :ARG2 (s28s / show
                    :name (s28sn / name :op1 "晚间" :op2 "新闻"))))
        :temporal (s28t / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28d1 / date-entity
                :time (s28h1 / h19m30)))
        :aspect habitual)
    :op2 (s28e1 / identity-91
        :ARG1 (s28l1 / 长度
            :mod s28n
            :temporal (s28w / 工作日))
        :ARG2 (s28q1 / temporal-quantity
            :quant 1
            :unit (s28u1 / 小时))
        :aspect state)
    :op3 (s28e2 / identity-91
        :ARG1 (s28l2 / 长度
            :mod s28n
            :temporal (s28we / 周末))
        :ARG2 (s28q2 / temporal-quantity
            :quant 0.5
            :unit (s28u2 / 小时))
        :aspect state)
    :op4 (s28b / 回放-00
        :ARG1 s28n
        :temporal (s28o / and
            :op1 (s28d2 / date-entity
                :day (s28dy / 当晚)
                :time (s28h2 / h23m30))
            :op2 (s28d3 / date-entity
                :weekday (s28w3 / 星期六)
                :time (s28h3 / h23m40))
            :op3 (s28d4 / date-entity
                :weekday (s28w4 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29n / 节目)
        :place (s29z / 直播室
            :part-of (s29b / building
                :name (s29bn / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29e / and
            :op1 (s29x1 / individual-person
                :name (s29x1n / name :op1 "邱荣"))
            :op2 (s29x2 / individual-person
                :name (s29x2n / name :op1 "叶一滔"))
            :op3 (s29x3 / individual-person
                :name (s29x3n / name :op1 "成松子")))
        :ARG1 (s29h / 主播)
        :manner (s29l / 轮流)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30y / 引入-01
        :ARG0 (s30c / company
            :name (s30cn / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30n / 新闻节目
            :possessor (s30o / and
                :op1 (s30t1 / company
                    :name (s30t1n / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30t2 / company
                    :name (s30t2n / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30j / 技术
            :mod (s30w / 卫星))
        :aspect habitual)
    :op2 (s30b / 播出-01
        :ARG0 s30c
        :ARG1 s30n
        :temporal (s30s / 时间
            :mod (s30x / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30p / 节目
            :mod (s30k / 种类
                :mod (s30q / 其它))
            :ARG0-of (s30i / 包括-01
                :ARG1 (s30l / and
                    :op1 (s30l1 / show
                        :name (s30l1n / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30l2 / show
                        :name (s30l2n / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30l3 / show
                        :name (s30l3n / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30l4 / show
                        :name (s30l4n / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30l5 / show
                        :name (s30l5n / name :op1 "都市" :op2 "有约"))
                    :op6 (s30l6 / show
                        :name (s30l6n / name :op1 "新" :op2 "枫采"))
                    :op7 (s30l7 / show
                        :name (s30l7n / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30l8 / show
                        :name (s30l8n / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情"))))
            )
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31o / contrast-91
    :ARG1 (s31a / 介乎-01
        :ARG0 (s31t / 时段
            :mod (s31n / 节目
                :medium (s31l / language
                    :name (s31ln / name :op1 "韩语")))
            :possessor (s31c / company
                :name (s31cn / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31e / and
            :op1 (s31d1 / date-entity
                :time (s31h1 / h10m00))
            :op2 (s31d2 / date-entity
                :time (s31h2 / h12m00)))
        :aspect state)
    :ARG2 (s31b / 介乎-01
        :ARG0 (s31t2 / 时段
            :mod (s31n2 / 节目
                :medium (s31l2 / language
                    :name (s31ln2 / name :op1 "越南语"))))
        :ARG1 (s31e2 / and
            :op1 (s31d3 / date-entity
                :time (s31h3 / h1m30))
            :op2 (s31d4 / date-entity
                :time (s31h4 / h4m00)))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1b)
               (s1i :overlap s1e)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2h)
               (s2i :overlap s2l)
               (document-creation-time :overlap s3e)
               (s3e :overlap s3p)
               (s3e :overlap s3p2)
               (s3e :overlap s3j)
               (s3e :overlap s3k)
               (s3x :depends-on document-creation-time)
               (s3k :after s3qb)
               (s3qb :overlap s3qp)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4p)
               (s4d :overlap s4n)
               (document-creation-time :overlap s5t)
               (document-creation-time :before s6d1)
               (s6d1 :overlap s6g)
               (s6g :before s6c)
               (s6d2 :overlap s6q)
               (s6q :overlap s6b)
               (s6g :overlap s6f)
               (document-creation-time :overlap s7l)
               (s7l :overlap s7b)
               (s7l :overlap s7s)
               (s7l :overlap s7h)
               (document-creation-time :before s8y)
               (s8y :overlap s8b)
               (s8y :overlap s8l)
               (s8l :overlap s8f)
               (document-creation-time :before s8dt)
               (s8dt :overlap s8q)
               (s8q :overlap s8x)
               (document-creation-time :before s9d1)
               (s9d1 :overlap s9s)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9p)
               (s9p :overlap s9y)
               (s9y :after s9cb)
               (document-creation-time :before s10j)
               (s10j :overlap s10a)
               (s10j :overlap s10l)
               (s10l :overlap s10lu)
               (s10l :overlap s10r)
               (s10r :overlap s10m)
               (s10a :overlap s10z)
               (s10a :overlap s10cq)
               (s10lu :after s10qp)
               (s10qp :overlap s10qq)
               (s10z :overlap s10cp)
               (document-creation-time :before s11d)
               (s11d :overlap s11a)
               (s11a :after s11g1)
               (s11a :after s11g2)
               (s11g1 :overlap s11s)
               (document-creation-time :before s12d1)
               (s12d1 :overlap s12p1)
               (document-creation-time :before s12d2)
               (s12d2 :overlap s12p2)
               (s12p2 :before s12g1)
               (s12g1 :overlap s12g2)
               (document-creation-time :before s13g)
               (s13g :before s13j)
               (s13j :overlap s13b)
               (s13j :overlap s13d)
               (s13j :before s13k)
               (s13k :overlap s13f)
               (s13j :overlap s13z)
               (s13s :overlap s13d)
               (document-creation-time :before s14d)
               (s14d :overlap s14p)
               (s14p :after s14s)
               (s14s :after s14j)
               (s14j :overlap s14f)
               (document-creation-time :before s15p)
               (s15x :overlap s15p)
               (s15p :after s15z)
               (s15z :before s15j)
               (document-creation-time :before s16g)
               (s16g :before s16b)
               (s16b :overlap s16w)
               (s16w :overlap s16f)
               (s16b :before s16o)
               (s16o :overlap s16j)
               (document-creation-time :before s17d)
               (s17d :overlap s17t)
               (s17t :overlap s17r)
               (s17t :overlap s17y)
               (s17t :before s17g)
               (s17g :overlap s17b)
               (s17t :after s17i)
               (s17i :overlap s17ly)
               (s17i :overlap s17cz)
               (s17y :overlap s17j1)
               (s17y :overlap s17j2)
               (s17y :overlap s17j3)
               (s17b :after s17z)
               (document-creation-time :before s18d)
               (s18d :overlap s18g)
               (s18g :overlap s18b)
               (document-creation-time :before s19d)
               (s19d :overlap s19s)
               (s19s :after s19g)
               (document-creation-time :before s20d)
               (s20d :overlap s20p)
               (s20p :overlap s20s)
               (document-creation-time :before s20e)
               (s20e :overlap s20k)
               (s20k :overlap s20b)
               (document-creation-time :before s21d)
               (s21d :overlap s21m)
               (s21m :before s21c)
               (document-creation-time :before s22d)
               (s22d :overlap s22s)
               (s22s :after s22b)
               (s22b :overlap s22k)
               (document-creation-time :before s23d)
               (s23d :overlap s23p)
               (s23p :overlap s23s)
               (s23p :before s23q)
               (s23q :overlap s23b)
               (document-creation-time :before s24d1)
               (s24d1 :overlap s24s)
               (s24s :overlap s24b)
               (document-creation-time :before s24d2)
               (s24d2 :overlap s24p)
               (s24p :overlap s24s2)
               (document-creation-time :before s24d3)
               (s24d3 :overlap s24q)
               (s24q :overlap s24k)
               (document-creation-time :overlap s25p)
               (s25x :depends-on document-creation-time)
               (s25p :overlap s25g)
               (document-creation-time :overlap s26p)
               (s26p :overlap s26y)
               (s26p :overlap s26h)
               (s26h :overlap s26f)
               (document-creation-time :overlap s27h)
               (s27h :overlap s27m)
               (s27m :overlap s27d)
               (s27h :overlap s27g)
               (s27h :overlap s27z)
               (s27m :overlap s27p)
               (document-creation-time :overlap s28p)
               (s28t :depends-on document-creation-time)
               (s28p :overlap s28e1)
               (s28p :overlap s28e2)
               (s28p :overlap s28b)
               (document-creation-time :overlap s28d2)
               (document-creation-time :overlap s28d3)
               (document-creation-time :overlap s28d4)
               (document-creation-time :overlap s28d1)
               (document-creation-time :overlap s29p)
               (s29p :overlap s29d)
               (document-creation-time :overlap s30y)
               (s30y :overlap s30b)
               (s30y :overlap s30z)
               (s30z :overlap s30i)
               (document-creation-time :overlap s31a)
               (s31a :overlap s31b)
               (document-creation-time :overlap s31d1)
               (document-creation-time :overlap s31d2)
               (document-creation-time :overlap s31d3)
               (document-creation-time :overlap s31d4)
               (s31a :overlap s31d1))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1s)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2h)
            (author :full-affirmative s2l)
            (author :full-affirmative s3e)
            (author :full-affirmative s3i)
            (author :full-affirmative s3p)
            (author :full-affirmative s3p2)
            (author :neutral-affirmative s3j)
            (author :full-affirmative s3k)
            (author :full-affirmative s3qb)
            (author :full-affirmative s3qp)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4n)
            (author :neutral-affirmative s5t)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6b)
            (author :full-affirmative s7l)
            (author :full-affirmative s7b)
            (author :full-affirmative s7s)
            (author :full-affirmative s7h)
            (author :full-negative s8y)
            (author :full-negative s8b)
            (author :full-affirmative s8l)
            (author :full-affirmative s8f)
            (author :full-affirmative s8q)
            (author :full-affirmative s8x)
            (author :full-affirmative s9s)
            (author :full-affirmative s9p)
            (author :full-affirmative s9y)
            (author :full-affirmative s9cb)
            (author :full-affirmative s10j)
            (author :full-affirmative s10l)
            (author :neutral-negative s10lu)
            (author :full-affirmative s10r)
            (author :full-affirmative s10m)
            (author :full-affirmative s10a)
            (author :partial-negative s10z)
            (author :full-affirmative s10cp)
            (author :full-affirmative s10cq)
            (author :full-affirmative s10qp)
            (author :full-affirmative s10qq)
            (author :full-affirmative s11a)
            (author :full-affirmative s11g1)
            (author :full-affirmative s11g2)
            (author :full-affirmative s11s)
            (author :full-affirmative s12p1)
            (author :full-affirmative s12p2)
            (author :full-affirmative s12g1)
            (author :full-affirmative s12g2)
            (author :full-affirmative s13j)
            (author :full-affirmative s13b)
            (author :full-affirmative s13d)
            (author :full-affirmative s13s)
            (author :full-affirmative s13k)
            (author :full-affirmative s13f)
            (author :full-affirmative s13g)
            (author :full-affirmative s13z)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14j)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15z)
            (author :full-affirmative s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16b)
            (author :full-affirmative s16w)
            (author :full-affirmative s16f)
            (author :full-affirmative s16o)
            (author :full-affirmative s16j)
            (author :full-affirmative s17r)
            (author :full-affirmative s17t)
            (author :full-affirmative s17y)
            (author :full-affirmative s17j1)
            (author :full-affirmative s17j2)
            (author :full-affirmative s17j3)
            (author :full-affirmative s17g)
            (author :full-affirmative s17b)
            (author :full-affirmative s17z)
            (author :full-affirmative s17i)
            (author :full-affirmative s17ly)
            (author :full-affirmative s17cz)
            (author :full-affirmative s18d)
            (author :full-affirmative s18g)
            (author :full-affirmative s18b)
            (author :full-affirmative s19s)
            (author :full-affirmative s19g)
            (author :full-affirmative s20p)
            (author :full-affirmative s20s)
            (author :full-affirmative s20k)
            (author :full-affirmative s20b)
            (author :full-affirmative s21m)
            (author :full-affirmative s21c)
            (author :full-affirmative s21sh)
            (author :full-affirmative s22s)
            (author :full-affirmative s22b)
            (author :full-affirmative s22k)
            (author :full-affirmative s23p)
            (author :full-affirmative s23s)
            (author :full-negative s23q)
            (author :full-negative s23b)
            (author :full-affirmative s24s)
            (author :full-affirmative s24b)
            (author :full-affirmative s24p)
            (author :full-affirmative s24s2)
            (author :full-affirmative s24q)
            (author :full-affirmative s24k)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26y)
            (author :full-affirmative s26h)
            (author :full-affirmative s26f)
            (author :full-affirmative s27h)
            (author :full-affirmative s27z)
            (author :full-affirmative s27m)
            (author :full-affirmative s27p)
            (author :full-affirmative s27d)
            (author :full-affirmative s27g)
            (author :full-affirmative s28p)
            (author :full-affirmative s28e1)
            (author :full-affirmative s28e2)
            (author :full-affirmative s28b)
            (author :full-affirmative s29p)
            (author :full-affirmative s29d)
            (author :full-affirmative s30y)
            (author :full-affirmative s30b)
            (author :full-affirmative s30z)
            (author :full-affirmative s30i)
            (author :full-affirmative s31a)
            (author :full-affirmative s31b))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s13c)
            (s13c :same-entity s14c)
            (s14c :same-entity s15t)
            (s14c :same-entity s16t)
            (s16t :same-entity s17c)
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
            (s9w :same-entity s10w)
            (s4x :same-entity s11x)
            (s9c :same-entity s12c)
            (s12c :same-entity s16crn)
            (s9s :same-event s9s)
            (s9l :same-entity s9p)
            (s9s :same-event s10j)
            (s9s :same-event s12p1)
            (s12g1 :same-event s13g)
            (s14x :same-entity s16x)
            (s14s :same-event s15z)
            (s14p :same-event s16j)
            (s19s :same-event s20s)
            (s20s :same-event s22s)
            (s22s :same-event s23s)
            (s23s :same-event s24s)
            (s24s :same-event s24s2)
            (s20b :same-event s22k)
            (s22t :same-entity s24t)
            (s24t :same-entity s24h)
            (s4x :same-entity s12xs)
            (s4x :same-entity s14e)
            (s14e :same-entity s18x)
            (s18x :same-entity s21x)
            (s3m :same-entity s25f)
            (s3h :same-entity s24h)
            (s28n :same-entity s29n)
            (s30n :same-entity s30p))
    )

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / company
        :name (s1n1 / name :op1 "城市" :op2 "电视"))
    :ARG2 (s1t / 电视台
        :quant 1
        :unit (s1u / 间)
        :mod (s1s / 收费-01
            :aspect habitual)
        :place (s1k / country
            :name (s1n2 / name :op1 "加拿大"))
        :ARG0-of (s1b / 广播-01
            :temporal (s1x / 时段
                :mod (s1d / 大部分))
            :medium (s1l / language
                :name (s1n3 / name :op1 "普通话"))
            :aspect habitual)
        :ARG0-of (s1e / 设-01
            :ARG1 (s1y / 时段
                :mod (s1j / 节目
                    :medium (s1a / and
                        :op1 (s1l2 / language
                            :name (s1n4 / name :op1 "韩语"))
                        :op2 (s1l3 / language
                            :name (s1n5 / name :op1 "越南语")))))
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2i / identity-91
        :ARG1 (s2g / 股东
            :possessor (s2t / 台
                :mod (s2m / 该))
            :ARG1-of (s2h / have-degree-91
                :ARG2 (s2d / 大)
                :ARG3 (s2z / 最)))
        :ARG2 (s2c / company
            :name (s2n1 / name :op1 "新" :op2 "时代" :op3 "传媒" :op4 "集团")
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2s / 子公司
                    :part-of (s2c2 / company
                        :name (s2n2 / name :op1 "新" :op2 "时代" :op3 "集团")))))
        :aspect state)
    :op2 (s2e / 设-01
        :ARG1 (s2h2 / 总部
            :possessor s2c)
        :ARG3 (s2r / city
            :name (s2n3 / name :op1 "列治文")
            :part-of (s2l / local-region
                :name (s2n4 / name :op1 "大" :op2 "温哥华" :op3 "地区")
                :part-of (s2p / province
                    :name (s2n5 / name :op1 "卑诗省"))))
        :aspect state)
    :op3 (s2f / 设有-01
        :ARG0 s2c
        :ARG1 (s2b / 分部)
        :place (s2y / city
            :name (s2n6 / name :op1 "列治文山")
            :part-of (s2o / local-region
                :name (s2n7 / name :op1 "大" :op2 "多伦多" :op3 "地区")
                :part-of (s2p2 / province
                    :name (s2n8 / name :op1 "安大略省"))))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 设有-01
        :ARG0 (s3t / 台
            :mod (s3m / 该))
        :ARG1 (s3c / 频道
            :quant 2
            :unit (s3u / 条))
        :temporal (s3x / 现时)
        :aspect state)
    :op2 (s3i / identity-91
        :ARG1 s3c
        :ARG2 (s3b / and
            :op1 (s3f / 频道
                :mod (s3z / 主)
                :ARG0-of (s3p / 播放-01
                    :manner (s3d / 标清)
                    :aspect habitual))
            :op2 (s3g / broadcast-program
                :name (s3n1 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台")
                :ARG0-of (s3p2 / 播放-01
                    :manner (s3e / 高清)
                    :aspect habitual)))
        :aspect state)
    :op3 (s3r / 接收-01
        :ARG1 s3f
        :place (s3q / 全国)
        :instrument (s3k / and
            :op1 (s3k1 / 电视
                :mod (s3k4 / 有线))
            :op2 (s3k2 / 电视
                :mod (s3k5 / 宽带))
            :op3 (s3k3 / 电视
                :mod (s3k6 / 卫星)))
        :aspect habitual)
    :op4 (s3v / 播放-01
        :ARG1 s3g
        :place (s3w / 系统
            :mod (s3w1 / 电视
                :mod (s3w2 / 宽带))
            :possessor (s3o / company
                :name (s3n2 / name :op1 "贝尔" :op2 "公司")))
        :temporal (s3y / 初期
            :part-of (s3j / 启-01
                :ARG1 (s3j2 / 播-01
                    :ARG1 s3g
                    :aspect process)
                :aspect performance))
        :aspect habitual))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4d / 不同-01
        :ARG0 (s4f / 频道
            :quant 2
            :unit (s4u / 条)
            :possessor (s4c / company
                :name (s4n1 / name :op1 "城市" :op2 "电视")))
        :ARG2 (s4g / 频道
            :mod (s4z / 主)
            :possessor (s4k / company
                :name (s4n2 / name :op1 "新" :op2 "时代" :op3 "电视")
                :ARG1-of (s4i / identity-91
                    :ARG2 (s4m / 姊妹台
                        :possessor s4c))))
        :aspect state)
    :op2 (s4p / 播放-01
        :ARG1 s4f
        :place (s4q / 全国)
        :manner (s4x / 讯号
            :mod (s4y / 同一))
        :aspect habitual)
    :op3 (s4e / 设-01
        :ARG1 (s4v / and
            :op1 (s4v1 / 版
                :mod (s4v3 / 加东))
            :op2 (s4v2 / 版
                :mod (s4v4 / 加西)))
        :polarity -
        :aspect state))

# ::snt 5
# sentence level graph:
(s5z / 追溯-02
    :ARG0 (s5h / 历史
        :possessor (s5c / company
            :name (s5n1 / name :op1 "城市" :op2 "电视")))
    :ARG1 (s5w / company
        :name (s5n2 / name :op1 "世界" :op2 "电视")
        :place (s5k / city
            :name (s5n3 / name :op1 "温哥华")))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6c / 创办-01
        :ARG0 (s6p / individual-person
            :name (s6n1 / name :op1 "刘天均"))
        :ARG1 (s6t / 台
            :mod (s6m / 该))
        :aspect performance)
    :op2 (s6g / 获-01
        :ARG0 s6t
        :ARG1 (s6l / 牌照
            :mod (s6x / 地区性)
            :topic (s6e / 电视
                :mod (s6s / 收费-01
                    :aspect habitual))
            :ARG1-of (s6f / 发放-01
                :ARG0 (s6o / government-organization
                    :name (s6n2 / name :op1 "加拿大" :op2 "视讯" :op3 "委员会")
                    :ARG1-of (s6i / identity-91
                        :ARG2 (s6o2 / government-organization
                            :name (s6n3 / name :op1 "CRTC"))))
                :aspect performance))
        :temporal (s6d / date-entity
            :year 1982)
        :aspect performance)
    :op3 (s6q / 启-01
        :ARG1 (s6q2 / 播-01
            :ARG0 s6t
            :aspect process)
        :temporal (s6d2 / date-entity
            :year 1982)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 限于-01
        :ARG0 (s7r / 范围
            :mod (s7g / 广播)
            :possessor (s7w / company
                :name (s7n1 / name :op1 "世界" :op2 "电视")))
        :ARG1 (s7p / province
            :name (s7n2 / name :op1 "卑诗省"))
        :aspect state)
    :op2 (s7s / 服务-01
        :ARG0 s7w
        :ARG1 (s7h / 社群
            :mod (s7z / 族裔
                :mod (s7y / 少数))
            :place (s7x / 省内))
        :instrument (s7u / 语言
            :ARG2-of (s7i / include-91
                :ARG1 (s7b / and
                    :op1 (s7b1 / language
                        :name (s7n3 / name :op1 "粤语"))
                    :op2 (s7b2 / language
                        :name (s7n4 / name :op1 "国语"))
                    :op3 (s7b3 / language
                        :name (s7n5 / name :op1 "旁遮普语"))
                    :op4 (s7b4 / 等))))
        :aspect habitual)
    :op3 (s7e / 设-01
        :ARG1 (s7q / 总部
            :possessor s7w)
        :ARG3 (s7d / road
            :name (s7n6 / name :op1 "温哥华" :op2 "市甘比街"))
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8y / 允许-01
        :ARG1 (s8t / 台
            :mod (s8m / 该))
        :ARG2 (s8p / 播放-01
            :ARG0 s8t
            :ARG1 (s8g / 广告)
            :aspect habitual)
        :temporal (s8d / 当年)
        :polarity -
        :aspect state)
    :op2 (s8l / 来自-01
        :ARG0 (s8r / 收入)
        :ARG1 (s8s / 收费-01
            :ARG0 (s8h / 户
                :mod (s8z / 定义))
            :aspect habitual)
        :aspect state)
    :op3 (s8c / 取消-01
        :ARG1 (s8x / 限制
            :mod (s8w / 此))
        :temporal (s8e / date-entity
            :year 1992)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9b0 / but-91
    :ARG1 (s9a / 申请-01
        :ARG0 (s9w / company
            :name (s9n1 / name :op1 "世界" :op2 "电视"))
        :ARG1 (s9p / 牌照
            :mod (s9q / 全国性)
            :medium (s9l / language
                :name (s9n2 / name :op1 "中文"))
            :topic (s9v / 电视
                :mod (s9u / 收费-01
                    :aspect habitual)))
        :ARG2 (s9o / government-organization
            :name (s9n3 / name :op1 "CRTC"))
        :temporal (s9d / date-entity
            :year 1983)
        :aspect performance)
    :ARG2 (s9b / 批-01
        :ARG0 (s9g / 当局)
        :ARG1 (s9y / 予-01
            :ARG0 s9g
            :ARG1 s9p
            :ARG2 (s9c0 / company
                :name (s9n4 / name :op1 "加拿大" :op2 "中文" :op3 "电视" :op4 "有限" :op5 "公司")
                :ARG1-of (s9c / 创办-01
                    :ARG0 (s9r / individual-person
                        :name (s9n5 / name :op1 "章建国")
                        :ARG1-of (s9h / have-rel-role-92
                            :ARG2 (s9z / individual-person
                                :name (s9n6 / name :op1 "章小蕙"))
                            :ARG3 (s9f / 父)))
                    :place (s9k / city
                        :name (s9n7 / name :op1 "多伦多"))
                    :aspect performance)
                :ARG1-of (s9j / 简称-01
                    :ARG2 (s9x / 电视
                        :medium (s9l2 / language
                            :name (s9n8 / name :op1 "中文")))))
            :aspect performance)
        :temporal (s9d2 / date-entity
            :year 1984)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10j / 加入-01
        :ARG0 (s10d / 当局)
        :ARG1 (s10t / 条款
            :ARG0-of (s10l / 限制-01
                :ARG1 (s10o / 落地-01
                    :ARG0 (s10w / 台
                        :mod (s10m / 该))
                    :polarity -
                    :place (s10p / province
                        :name (s10n1 / name :op1 "卑诗省"))
                    :temporal (s10i / 内
                        :op1 (s10y / temporal-quantity
                            :quant 2
                            :unit (s10u / 年)
                            :temporal (s10q / 启-01
                                :ARG1 (s10q2 / 播-01
                                    :aspect process)
                                :aspect performance)))
                    :aspect process)
                :cause-of (s10v / 维持-01
                    :ARG0 (s10c / company
                        :name (s10n2 / name :op1 "世界" :op2 "电视"))
                    :ARG1 (s10x / 地位
                        :possessor s10c
                        :mod (s10z / 唯一)
                        :topic (s10e / 电视台
                            :medium (s10g / language
                                :name (s10n3 / name :op1 "中文"))
                            :place (s10h / 省内)))
                    :aspect process)
                :aspect state))
        :place (s10a / 牌照
            :possessor (s10b / company
                :name (s10n4 / name :op1 "中文" :op2 "电视")))
        :aspect performance)
    :ARG2 (s10k0 / and
        :op1 (s10k / 见-01
            :ARG1 (s10s / 处于-01
                :ARG0 (s10f / 广播业
                    :mod (s10f2 / 中文 :place (s10f3 / country
                        :name (s10n5 / name :op1 "加拿大"))))
                :ARG1 (s10u2 / 阶段
                    :mod (s10u3 / 起步))
                :temporal (s10dd / 当年)
                :aspect state)
            :aspect state)
        :op2 (s10n / 认为-02
            :ARG0 s10d
            :ARG1 (s10za / 支持-01
                :ARG0 (s10zb / 地区
                    :part-of (s10zc / city
                        :name (s10n6 / name :op1 "温哥华")))
                :ARG1 (s10zd / 电视台
                    :quant 2
                    :unit (s10ze / 间)
                    :mod (s10zf / 中文)
                    :ARG0-of (s10zg / 竞争-01
                        :manner (s10zh / 相互)
                        :aspect state))
                :polarity -
                :aspect state)
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11x / 宣布-01
    :ARG0 (s11c / company
        :name (s11n1 / name :op1 "新" :op2 "时代" :op3 "集团")
        :possessor-of (s11p / individual-person
            :name (s11n2 / name :op1 "冯永发")
            :ARG1-of (s11i / identity-91
                :ARG2 (s11b / 商人
                    :mod (s11h / 华裔)
                    :place (s11k / city
                        :name (s11n3 / name :op1 "温哥华"))))))
    :ARG1 (s11a / and
        :op1 (s11s / 收购-01
            :ARG0 (s11e / and
                :op1 s11c
                :op2 (s11d / company
                    :name (s11n4 / name :op1 "电视" :op2 "广播" :op3 "国际" :op4 "有限" :op5 "公司")))
            :ARG1 (s11z / 资产
                :possessor (s11m / company
                    :name (s11n5 / name :op1 "中文" :op2 "电视")))
            :manner (s11q / 斥资-00
                :ARG1 (s11y / monetary-quantity
                    :quant 9250000
                    :unit (s11u / 加元))
                :aspect performance)
            :aspect performance)
        :op2 (s11t / 收购-01
            :ARG0 s11e
            :ARG1 (s11g / company
                :name (s11n6 / name :op1 "国泰" :op2 "电视"))
            :instrument (s11w / monetary-quantity
                :quant 3800000
                :unit (s11v / 元))
            :aspect performance))
    :temporal (s11dd / date-entity
        :year 1992)
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12p / 批准-01
        :ARG0 (s12o / government-organization
            :name (s12n1 / name :op1 "CRTC"))
        :ARG1 (s12j / 交易
            :quant 2
            :unit (s12u / 项))
        :temporal (s12d / date-entity
            :year 1993
            :month 10)
        :aspect performance)
    :op2 (s12p2 / 批准-01
        :ARG0 s12o
        :ARG1 s12j
        :temporal (s12d2 / date-entity
            :year 1993
            :month 12)
        :aspect performance)
    :op3 (s12g / contrast-91
        :ARG1 (s12r / 改组-01
            :ARG1 (s12l / 牌照
                :mod (s12m / 地区性)
                :topic (s12t / 电视)
                :ARG0-of (s12s / 属-02
                    :ARG1 (s12c / company
                        :name (s12n2 / name :op1 "国泰" :op2 "电视"))))
            :end-state (s12e / company
                :name (s12n3 / name :op1 "城市" :op2 "电视"))
            :temporal (s12x / 随后)
            :aspect performance)
        :ARG2 (s12r2 / 改组-01
            :ARG1 (s12l2 / 牌照
                :mod (s12m2 / 全国性)
                :topic (s12t2 / 电视)
                :ARG0-of (s12s2 / 属-02
                    :ARG1 (s12c2 / company
                        :name (s12n4 / name :op1 "中文" :op2 "电视"))))
            :end-state (s12e2 / company
                :name (s12n5 / name :op1 "新" :op2 "时代" :op3 "电视"))
            :temporal (s12x2 / 随后)
            :aspect performance)))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13k / 继续-01
        :ARG0 (s13c / company
            :name (s13n1 / name :op1 "城市" :op2 "电视"))
        :ARG1 (s13l / 限于-01
            :ARG0 (s13b / 广播-01
                :ARG0 s13c
                :aspect habitual)
            :ARG1 (s13i / 以内
                :op1 (s13p / province
                    :name (s13n2 / name :op1 "卑诗省")))
            :aspect state)
        :temporal (s13h / 后
            :op1 (s13g / 改组-01
                :aspect performance))
        :aspect activity)
    :op2 (s13d / identity-91
        :ARG1 (s13y / 语言
            :mod (s13z / 服务-01
                :ARG0 s13c
                :aspect habitual)
            :mod (s13m / 主要))
        :ARG2 (s13e / and
            :op1 (s13e1 / language
                :name (s13n3 / name :op1 "粤语"))
            :op2 (s13e2 / language
                :name (s13n4 / name :op1 "普通话")))
        :aspect state)
    :op3 (s13o / 开始-01
        :ARG0 s13c
        :ARG1 (s13q / 播放-01
            :ARG0 s13c
            :ARG1 (s13r / 节目
                :possessor (s13f / company
                    :name (s13n5 / name :op1 "亚洲" :op2 "电视")))
            :aspect habitual)
        :aspect performance)
    :op4 (s13u / but-91
        :ARG2 (s13v / 制作-01
            :ARG0 s13c
            :ARG1 (s13w / 节目
                :quant (s13x / 一些)
                :mod (s13x2 / 本地))
            :aspect habitual)))

# ::snt 14
# sentence level graph:
(s14p / 计划-01
    :ARG0 (s14c / company
        :name (s14n1 / name :op1 "新" :op2 "时代集团"))
    :ARG1 (s14s / 售-01
        :ARG0 s14c
        :ARG1 (s14t / company
            :name (s14n2 / name :op1 "城市" :op2 "电视"))
        :ARG2 (s14r / company
            :name (s14n3 / name :op1 "罗渣士" :op2 "通讯" :op3 "集团"))
        :purpose (s14j / 集中-01
            :ARG0 s14c
            :ARG1 (s14f / 发展-01
                :ARG0 s14c
                :ARG1 (s14e / company
                    :name (s14n4 / name :op1 "新" :op2 "时代" :op3 "电视"))
                :aspect process)
            :aspect process)
        :aspect process)
    :temporal (s14d / date-entity
        :year 1995)
    :aspect endeavor)

# ::snt 15
# sentence level graph:
(s15p / 计划-01
    :ARG0 (s15c / company
        :name (s15n1 / name :op1 "罗渣士"))
    :ARG1 (s15a / and
        :op1 (s15t / 转型-01
            :ARG0 s15c
            :ARG1 (s15z / thing
                :refer-person 3rd
                :refer-number singular)
            :source (s15y / 台
                :mod (s15x / 电视
                    :mod (s15w / 有线)))
            :end-state (s15f / 频道
                :mod (s15g / 广播
                    :mod (s15h / 地面)))
            :aspect process)
        :op2 (s15j / 加入-01
            :ARG0 s15c
            :ARG1 (s15k / 电视节目
                :mod (s15l / 语言
                    :quant 11
                    :unit (s15u / 种)))
            :aspect process))
    :temporal (s15d / 当时)
    :aspect endeavor)

# ::snt 16
# sentence level graph:
(s16r / have-reason-91
    :ARG1 (s16g / 告吹-00
        :ARG1 (s16p / 计划)
        :aspect performance)
    :ARG2 (s16a / and
        :op1 (s16c / 改变-01
            :ARG0 (s16n / company
                :name (s16n1 / name :op1 "新" :op2 "时代"))
            :ARG1 (s16h / 初衷)
            :temporal (s16d / 后来)
            :aspect performance)
        :op2 (s16s / 表示-02
            :ARG0 s16n
            :ARG1 (s16w / 无意-01
                :ARG0 s16n
                :ARG1 (s16f / 放弃-01
                    :ARG0 s16n
                    :ARG1 (s16l / 牌照
                        :possessor (s16t / company
                            :name (s16n2 / name :op1 "城市" :op2 "电视")))
                    :aspect process)
                :aspect state)
            :place (s16u / 听证会
                :mod (s16o / organization
                    :name (s16n3 / name :op1 "CRTC")))
            :aspect performance)))

# ::snt 17
# sentence level graph:
(s17r / have-reason-91
    :ARG1 (s17a / and
        :op1 (s17g / 改革-01
            :ARG1 (s17c / company
                :name (s17n1 / name :op1 "城市" :op2 "电视"))
            :frequency (s17z / 再度)
            :aspect performance)
        :op2 (s17t / 转型-01
            :ARG1 s17c
            :end-state (s17f / 频道
                :quant 1
                :unit (s17u / 个)
                :mod (s17e / 全)
                :medium (s17l / language
                    :name (s17n2 / name :op1 "普通话")))
            :temporal (s17d / date-entity
                :year 1998
                :month 6
                :day 1)
            :aspect performance)
        :op3 (s17y / 转移-01
            :ARG1 (s17o / 对象)
            :source (s17m / 移民
                :ARG0-of (s17j / 讲-01
                    :ARG1 (s17l2 / language
                        :name (s17n3 / name :op1 "粤语"))
                    :aspect state)
                :mod (s17h / city
                    :name (s17n4 / name :op1 "香港")))
            :goal (s17b / and
                :op1 (s17m2 / 移民
                    :ARG0-of (s17j2 / 讲-01
                        :ARG1 (s17l3 / language
                            :name (s17n5 / name :op1 "普通话"))
                        :aspect state)
                    :mod (s17k / country
                        :name (s17n6 / name :op1 "中国")))
                :op2 (s17m3 / 移民
                    :ARG0-of (s17j3 / 讲-01
                        :ARG1 l17x
                        :aspect state)
                    :mod (s17k2 / country-region
                        :name (s17n7 / name :op1 "台湾"))))
            :aspect performance)
        :op4 (s17w / 改为-01
            :ARG1 s17c
            :ARG2 (s17p / 播放-01
                :ARG0 s17c
                :ARG1 (s17q / 节目
                    :ARG1-of (s17s / 制作-01
                        :ARG0 (s17v / 电视台
                            :mod (s17v1 / and
                                :op1 (s17v2 / country-region
                                    :name (s17n8 / name :op1 "中国" :op2 "大陆"))
                                :op2 (s17v3 / country-region
                                    :name (s17n9 / name :op1 "台湾"))))
                        :aspect performance))
                :aspect habitual)
            :aspect performance))
    :ARG2 (s17i / 增加-01
        :ARG1 (s17x / 移民
            :ARG0-of (s17ya / 来自-01
                :ARG1 (s17za / and
                    :op1 (s17zb / country
                        :name (s17n10 / name :op1 "中国"))
                    :op2 (s17zc / country-region
                        :name (s17n11 / name :op1 "台湾")))
                :aspect state)
            :ARG0-of (s17zd / 操-01
                :ARG1 (s17ze / language
                    :name (s17n12 / name :op1 "普通话"))
                :aspect state))
        :manner (s17zf / 逐渐)
        :aspect process))

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18d / 顶替-01
        :ARG0 (s18c / company
            :name (s18n1 / name :op1 "新" :op2 "时代" :op3 "电视"))
        :ARG1 (s18m / 市场
            :mod (s18t / 电视)
            :possessor (s18y / 移民
                :mod (s18z / 粤语)
                :mod (s18h / city
                    :name (s18n2 / name :op1 "香港"))))
        :aspect performance)
    :op2 (s18g / 调往-01
        :ARG1 (s18j / 节目
            :quant (s18q / 部分)
            :mod (s18s / 小)
            :possessor (s18k / company
                :name (s18n3 / name :op1 "香港" :op2 "亚洲" :op3 "电视")))
        :ARG2 s18c
        :purpose (s18p / 播放-01
            :ARG0 s18c
            :ARG1 s18j
            :aspect habitual)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19s / 申请-01
    :ARG0 (s19c / company
        :name (s19n1 / name :op1 "城市" :op2 "电视"))
    :ARG1 (s19g / 改为-01
        :ARG1 (s19l / 牌照
            :possessor s19c)
        :source (s19e / 电视
            :mod (s19m / 地区性)
            :mod (s19s2 / 收费-01
                :aspect habitual))
        :ARG2 (s19f / 电视
            :mod (s19n / 全国性)
            :mod (s19s3 / 收费-01
                :aspect habitual))
        :aspect process)
    :ARG2 (s19o / government-organization
        :name (s19n2 / name :op1 "CRTC"))
    :temporal (s19d / date-entity
        :year 2000)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20p / 批-01
        :ARG1 (s20s / 申请-01
            :aspect performance)
        :temporal (s20d / date-entity
            :year 2001
            :month 5)
        :aspect performance)
    :op2 (s20k / 开始-01
        :ARG0 (s20c / company
            :name (s20n1 / name :op1 "城市" :op2 "电视"))
        :ARG1 (s20b / 播放-01
            :ARG0 s20c
            :place (s20q / 全国)
            :aspect habitual)
        :temporal (s20d2 / date-entity
            :year 2001
            :season (s20t / 秋季))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21q / 迁至-01
        :ARG1 (s21e / and
            :op1 (s21h / 总部
                :possessor (s21t / 台
                    :mod (s21m / 该))
                :place (s21k / city
                    :name (s21n1 / name :op1 "温哥华")
                    :part-of (s21k2 / country-region
                        :name (s21n2 / name :op1 "加西"))))
            :op2 (s21c / company
                :name (s21n3 / name :op1 "新" :op2 "时代" :op3 "电视")))
        :source (s21x / 旧址
            :place (s21r / road
                :name (s21n4 / name :op1 "温哥华" :op2 "市" :op3 "百老汇" :op4 "西街")))
        :ARG2 (s21b / building
            :name (s21n5 / name :op1 "列治文" :op2 "时代坊" :op3 "商场")
            :possessor (s21g / company
                :name (s21n6 / name :op1 "新" :op2 "时代" :op3 "集团")))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :aspect performance)
    :op2 (s21y / 采用-01
        :ARG0 s21h
        :ARG1 (s21u / 用具
            :mod (s21v / 摄影)
            :mod (s21w / 数码制式))
        :manner (s21z / 全面)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22s / 申请-01
    :ARG0 (s22c / company
        :name (s22n1 / name :op1 "城市" :op2 "电视"))
    :ARG1 (s22b / 创办-01
        :ARG0 s22c
        :ARG1 (s22f / 频道
            :mod (s22m / 另)
            :quant 1
            :unit (s22u / 条)
            :mod (s22q / 全国性)
            :mod (s22t / 电视
                :mod (s22r / 收费-01
                    :aspect habitual))
            :ARG0-of (s22p / 播放-01
                :ARG1 (s22j / 节目
                    :medium (s22l / language
                        :name (s22n2 / name :op1 "普通话")))
                :manner (s22z / 主要)
                :aspect habitual))
        :aspect process)
    :ARG2 (s22o / government-organization
        :name (s22n3 / name :op1 "CRTC"))
    :manner (s22y / 名义
        :ARG1-of (s22i / identity-91
            :ARG2 (s22g / broadcast-program
                :name (s22n4 / name :op1 "Talentvision" :op2 "II"))))
    :temporal (s22d / date-entity
        :year 2008)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23b / but-91
    :ARG1 (s23p / 批-01
        :ARG1 (s23s / 申请-01
            :aspect performance)
        :temporal (s23d / date-entity
            :year 2009)
        :mod (s23z / 曾)
        :aspect performance)
    :ARG2 (s23q / 启-01
        :ARG1 (s23q2 / 播-01
            :ARG0 (s23t / 台
                :mod (s23m / 该))
            :aspect process)
        :polarity -
        :temporal (s23y / 一直)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / consecutive
    :op1 (s24s / 申请-01
        :ARG0 (s24c / company
            :name (s24n1 / name :op1 "新" :op2 "时代"))
        :ARG1 (s24b / 创办-01
            :ARG0 s24c
            :ARG1 (s24g / broadcast-program
                :name (s24n2 / name :op1 "Talentvision" :op2 "II"))
            :aspect process)
        :temporal (s24d / date-entity
            :year 2012
            :month 6)
        :frequency (s24z / 重新)
        :aspect performance)
    :op2 (s24p / 批-01
        :ARG1 s24s
        :temporal (s24d2 / date-entity
            :year 2013
            :month 2)
        :frequency (s24y / 再次)
        :aspect performance)
    :op3 (s24q / 启-01
        :ARG1 (s24q2 / 播-01
            :ARG1 s24g
            :aspect process)
        :manner (s24m / 名义
            :ARG1-of (s24i / identity-91
                :ARG2 (s24h / broadcast-program
                    :name (s24n3 / name :op1 "城市" :op2 "2" :op3 "高清" :op4 "台"))))
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25p / 播放-01
    :ARG0 (s25f / 频道
        :mod (s25z / 主)
        :possessor (s25c / company
            :name (s25n1 / name :op1 "城市" :op2 "电视")))
    :ARG1 (s25d / 电视剧
        :quant 3
        :unit (s25u / 套)
        :ARG1-of (s25g / 购-01
            :source (s25a / and
                :op1 (s25k / country-region
                    :name (s25n2 / name :op1 "中国" :op2 "大陆"))
                :op2 (s25k2 / country-region
                    :name (s25n3 / name :op1 "台湾")))
            :aspect performance))
    :temporal (s25t / 现时)
    :frequency (s25q / 每天)
    :manner (s25m / 重点)
    :aspect habitual)

# ::snt 26
# sentence level graph:
(s26p / 播放-01
    :ARG1 (s26d / 电视剧
        :mod (s26m / 该)
        :quant 3
        :unit (s26u / 文件))
    :frequency (s26r / rate-entity-91
        :ARG1 2
        :ARG2 (s26t / temporal-quantity
            :quant 1
            :unit (s26y / 天)))
    :purpose (s26a / 迎合-01
        :ARG1 (s26g / 观众
            :place (s26s / 时区
                :mod (s26n / 不同)))
        :aspect process)
    :purpose (s26b / 配合-01
        :ARG1 (s26c / 覆盖-01
            :ARG0 (s26h / 台
                :mod (s26i / 该))
            :ARG1 (s26e / 两岸
                :mod (s26f / 东西))
            :manner (s26x / 讯号
                :mod (s26z / 单一))
            :aspect habitual)
        :aspect process)
    :aspect habitual)

# ::snt 27
# sentence level graph:
(s27h / have-91
    :ARG1 (s27c / company
        :name (s27n1 / name :op1 "城市" :op2 "电视"))
    :ARG2 (s27j / 节目
        :mod (s27t / 电视)
        :ARG1-of (s27z / 自制-01
            :ARG0 s27c
            :aspect habitual))
    :subtraction (s27g / 购入-01
        :ARG0 s27c
        :ARG1 (s27k / 节目
            :mod (s27t2 / 电视))
        :source (s27s / 海外)
        :aspect habitual)
    :purpose (s27m / 满足-01
        :ARG0 s27c
        :ARG1 (s27x / 条款
            :mod (s27y / 制作
                :mod (s27b / 本地))
            :ARG1-of (s27d / 定下-01
                :ARG0 (s27o / government-organization
                    :name (s27n2 / name :op1 "CRTC"))
                :aspect performance))
        :aspect process)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28p / 播放-01
        :ARG1 (s28j / 节目
            :mod (s28z / 自制)
            :mod (s28y / 新闻)
            :possessor (s28c / company
                :name (s28n1 / name :op1 "城市" :op2 "电视"))
            :ARG1-of (s28i / identity-91
                :ARG2 (s28s / show
                    :name (s28n2 / name :op1 "晚间" :op2 "新闻"))))
        :temporal (s28t / 现时)
        :frequency (s28r / rate-entity-91
            :ARG2 (s28d / date-entity
                :time (s28h / h19m30)))
        :aspect habitual)
    :op2 (s28g / contrast-91
        :ARG1 (s28i1 / identity-91
            :ARG1 (s28l1 / 长度
                :mod (s28m1 / 节目)
                :temporal (s28w / 工作日))
            :ARG2 (s28q1 / temporal-quantity
                :quant 1
                :unit (s28u1 / 小时))
            :aspect state)
        :ARG2 (s28i2 / identity-91
            :ARG1 (s28l2 / 长度
                :mod (s28m2 / 节目)
                :temporal (s28x / 周末))
            :ARG2 (s28q2 / 半小时)
            :aspect state))
    :op3 (s28b / 回放-00
        :ARG1 s28j
        :temporal (s28e / and
            :op1 (s28e1 / date-entity
                :day (s28k / 当晚)
                :time (s28h2 / h23m30))
            :op2 (s28e2 / date-entity
                :weekday (s28k2 / 星期六)
                :time (s28h3 / h23m40))
            :op3 (s28e3 / date-entity
                :weekday (s28k3 / 星期日)
                :time (s28h4 / h23m50)))
        :aspect habitual))

# ::snt 29
# sentence level graph:
(s29a / and
    :op1 (s29p / 制作-01
        :ARG1 (s29j / 节目)
        :place (s29z / 直播室
            :place (s29b / building
                :name (s29n1 / name :op1 "列治文" :op2 "时代坊")))
        :aspect habitual)
    :op2 (s29d / 担任-01
        :ARG0 (s29c / and
            :op1 (s29c1 / individual-person
                :name (s29n2 / name :op1 "邱荣"))
            :op2 (s29c2 / individual-person
                :name (s29n3 / name :op1 "叶一滔"))
            :op3 (s29c3 / individual-person
                :name (s29n4 / name :op1 "成松子")))
        :ARG1 (s29y / 主播)
        :manner (s29m / 轮流)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / 引入-01
        :ARG0 (s30c / company
            :name (s30n1 / name :op1 "城市" :op2 "电视"))
        :ARG1 (s30j / 新闻节目
            :possessor (s30b / and
                :op1 (s30b1 / company
                    :name (s30n2 / name :op1 "中国" :op2 "中央" :op3 "电视台"))
                :op2 (s30b2 / company
                    :name (s30n3 / name :op1 "台湾" :op2 "TVBS"))))
        :instrument (s30t / 技术
            :mod (s30s / 卫星))
        :aspect habitual)
    :op2 (s30p / 播出-01
        :ARG1 s30j
        :temporal (s30x / 时间
            :mod (s30y / 下列))
        :aspect habitual)
    :op3 (s30z / 自制-01
        :ARG0 s30c
        :ARG1 (s30k / 节目
            :mod (s30l / 种类
                :mod (s30m / 其它))
            :ARG0-of (s30n / 包括-01
                :ARG1 (s30o / and
                    :op1 (s30o1 / broadcast-program
                        :name (s30n4 / name :op1 "在" :op2 "加" :op3 "学" :op4 "英语"))
                    :op2 (s30o2 / broadcast-program
                        :name (s30n5 / name :op1 "城市" :op2 "大" :op3 "视界"))
                    :op3 (s30o3 / broadcast-program
                        :name (s30n6 / name :op1 "专家" :op2 "来" :op3 "开讲"))
                    :op4 (s30o4 / broadcast-program
                        :name (s30n7 / name :op1 "枫华" :op2 "博览"))
                    :op5 (s30o5 / broadcast-program
                        :name (s30n8 / name :op1 "都市" :op2 "有约"))
                    :op6 (s30o6 / broadcast-program
                        :name (s30n9 / name :op1 "新" :op2 "枫采"))
                    :op7 (s30o7 / broadcast-program
                        :name (s30n10 / name :op1 "家国" :op2 "纵横"))
                    :op8 (s30o8 / broadcast-program
                        :name (s30n11 / name :op1 "两岸" :op2 "三地" :op3 "加国" :op4 "情")))
                :aspect state))
        :aspect habitual))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31j / 介乎-00
        :ARG0 (s31s / 时段
            :mod (s31p / 节目
                :medium (s31l / language
                    :name (s31n1 / name :op1 "韩语")))
            :possessor (s31c / company
                :name (s31n2 / name :op1 "城市" :op2 "电视")))
        :ARG1 (s31b / between
            :op1 (s31d1 / date-entity
                :time (s31h1 / h10m00))
            :op2 (s31d2 / date-entity
                :time (s31h2 / h12m00)))
        :aspect state)
    :op2 (s31k / 播放-01
        :ARG1 (s31q / 节目
            :medium (s31m / language
                :name (s31n3 / name :op1 "越南语")))
        :duration (s31e / between
            :op1 (s31d3 / date-entity
                :time (s31h3 / h01m30))
            :op2 (s31d4 / date-entity
                :time (s31h4 / h04m00)))
        :aspect habitual))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1s)
               (s1i :overlap s1b)
               (s1i :overlap s1e)
               (document-creation-time :overlap s2i)
               (s2i :overlap s2i2)
               (s2i :overlap s2e)
               (s2i :overlap s2f)
               (document-creation-time :overlap s3s)
               (s3s :overlap s3i)
               (s3s :overlap s3p)
               (s3s :overlap s3p2)
               (s3s :overlap s3r)
               (s3s :overlap s3v)
               (s3v :overlap s3j)
               (s3j :overlap s3j2)
               (document-creation-time :overlap s4d)
               (s4d :overlap s4p)
               (s4d :overlap s4e)
               (document-creation-time :overlap s5z)
               (document-creation-time :before s6d)
               (s6d :overlap s6g)
               (s6g :overlap s6f)
               (s6g :overlap s6s)
               (document-creation-time :before s6d2)
               (s6d2 :overlap s6q)
               (s6q :overlap s6q2)
               (s6g :after s6c)
               (document-creation-time :before s7l)
               (s7l :overlap s7s)
               (s7l :overlap s7e)
               (document-creation-time :before s8y)
               (s8y :overlap s8p)
               (s8y :overlap s8l)
               (s8y :overlap s8s)
               (document-creation-time :before s8e)
               (s8e :overlap s8c)
               (document-creation-time :before s9d)
               (s9d :overlap s9a)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9b)
               (s9b :overlap s9y)
               (s9y :after s9c)
               (s9y :overlap s9j)
               (document-creation-time :before s10r)
               (s10r :overlap s10j)
               (s10j :overlap s10l)
               (s10l :overlap s10o)
               (s10o :after s10q)
               (s10q :overlap s10q2)
               (s10l :overlap s10v)
               (s10r :overlap s10k)
               (s10k :overlap s10s)
               (s10r :overlap s10n)
               (s10n :overlap s10za)
               (s10za :overlap s10zg)
               (document-creation-time :before s11dd)
               (s11dd :overlap s11x)
               (s11x :before s11s)
               (s11x :before s11t)
               (s11s :overlap s11q)
               (document-creation-time :before s12d)
               (s12d :overlap s12p)
               (document-creation-time :before s12d2)
               (s12d2 :overlap s12p2)
               (s12p2 :before s12r)
               (s12p2 :before s12r2)
               (document-creation-time :before s13k)
               (s13k :after s13g)
               (s13k :overlap s13l)
               (s13l :overlap s13b)
               (s13k :overlap s13d)
               (s13k :overlap s13z)
               (s13k :overlap s13o)
               (s13o :overlap s13q)
               (s13k :overlap s13v)
               (document-creation-time :before s14d)
               (s14d :overlap s14p)
               (s14p :before s14s)
               (s14s :overlap s14j)
               (s14j :overlap s14f)
               (document-creation-time :before s15p)
               (s15p :before s15t)
               (s15p :before s15j)
               (document-creation-time :before s16r)
               (s16r :after s16c)
               (s16r :after s16s)
               (s16s :overlap s16w)
               (s16w :overlap s16f)
               (s16r :overlap s16g)
               (document-creation-time :before s17r)
               (s17r :overlap s17g)
               (s17d :overlap s17t)
               (document-creation-time :before s17d)
               (s17r :overlap s17y)
               (s17r :overlap s17w)
               (s17w :overlap s17p)
               (s17p :overlap s17s)
               (s17r :after s17i)
               (s17i :overlap s17ya)
               (s17i :overlap s17zd)
               (s17y :overlap s17j)
               (s17y :overlap s17j2)
               (s17y :overlap s17j3)
               (document-creation-time :before s18d)
               (s18d :overlap s18g)
               (s18g :overlap s18p)
               (document-creation-time :before s19d)
               (s19d :overlap s19s)
               (s19s :before s19g)
               (s19g :overlap s19s2)
               (s19g :overlap s19s3)
               (document-creation-time :before s20d)
               (s20d :overlap s20p)
               (s20p :before s20s)
               (document-creation-time :before s20d2)
               (s20d2 :overlap s20k)
               (s20k :overlap s20b)
               (document-creation-time :before s21d)
               (s21d :overlap s21q)
               (s21q :overlap s21y)
               (document-creation-time :before s22d)
               (s22d :overlap s22s)
               (s22s :before s22b)
               (s22b :overlap s22p)
               (s22b :overlap s22r)
               (document-creation-time :before s23d)
               (s23d :overlap s23p)
               (s23p :before s23s)
               (s23p :before s23q)
               (s23q :overlap s23q2)
               (document-creation-time :before s24d)
               (s24d :overlap s24s)
               (s24s :before s24b)
               (document-creation-time :before s24d2)
               (s24d2 :overlap s24p)
               (document-creation-time :before s24d3)
               (s24d3 :overlap s24q)
               (s24q :overlap s24q2)
               (document-creation-time :overlap s25p)
               (s25p :overlap s25g)
               (document-creation-time :overlap s26p)
               (s26p :overlap s26a)
               (s26p :overlap s26b)
               (s26b :overlap s26c)
               (document-creation-time :overlap s27h)
               (s27h :overlap s27z)
               (s27h :overlap s27g)
               (s27h :overlap s27m)
               (s27m :overlap s27d)
               (document-creation-time :overlap s28p)
               (s28p :overlap s28i1)
               (s28p :overlap s28i2)
               (s28p :overlap s28b)
               (document-creation-time :overlap s28e1)
               (document-creation-time :overlap s28e2)
               (document-creation-time :overlap s28e3)
               (document-creation-time :overlap s29p)
               (s29p :overlap s29d)
               (document-creation-time :overlap s30i)
               (s30i :overlap s30p)
               (s30i :overlap s30z)
               (s30z :overlap s30n)
               (document-creation-time :overlap s31j)
               (s31j :overlap s31k)
               (document-creation-time :overlap s31d1)
               (document-creation-time :overlap s31d2)
               (document-creation-time :overlap s31d3)
               (document-creation-time :overlap s31d4))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1s)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2i2)
            (author :full-affirmative s2e)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3i)
            (author :full-affirmative s3p)
            (author :full-affirmative s3p2)
            (author :neutral-affirmative s3r)
            (author :full-affirmative s3v)
            (author :full-affirmative s3j)
            (author :full-affirmative s3j2)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-negative s4e)
            (author :neutral-affirmative s5z)
            (author :full-affirmative s6c)
            (author :full-affirmative s6g)
            (author :full-affirmative s6s)
            (author :full-affirmative s6f)
            (author :full-affirmative s6q)
            (author :full-affirmative s6q2)
            (author :full-affirmative s7l)
            (author :full-affirmative s7s)
            (author :full-affirmative s7e)
            (author :full-negative s8y)
            (author :full-negative s8p)
            (author :full-affirmative s8l)
            (author :full-affirmative s8s)
            (author :full-affirmative s8c)
            (author :full-affirmative s9a)
            (author :full-affirmative s9u)
            (author :full-affirmative s9b)
            (author :full-affirmative s9y)
            (author :full-affirmative s9c)
            (author :full-affirmative s9j)
            (author :full-affirmative s10j)
            (author :full-affirmative s10l)
            (author :full-negative s10o)
            (author :full-affirmative s10q)
            (author :full-affirmative s10q2)
            (author :full-affirmative s10v)
            (author :full-affirmative s10k)
            (author :full-affirmative s10s)
            (author :full-affirmative s10n)
            (author :partial-negative s10za)
            (author :full-affirmative s10zg)
            (author :full-affirmative s11x)
            (author :full-affirmative s11s)
            (author :full-affirmative s11q)
            (author :full-affirmative s11t)
            (author :full-affirmative s12p)
            (author :full-affirmative s12p2)
            (author :full-affirmative s12r)
            (author :full-affirmative s12r2)
            (author :full-affirmative s12s)
            (author :full-affirmative s12s2)
            (author :full-affirmative s13k)
            (author :full-affirmative s13l)
            (author :full-affirmative s13b)
            (author :full-affirmative s13g)
            (author :full-affirmative s13d)
            (author :full-affirmative s13z)
            (author :full-affirmative s13o)
            (author :full-affirmative s13q)
            (author :full-affirmative s13v)
            (author :full-affirmative s14p)
            (author :full-affirmative s14s)
            (author :full-affirmative s14j)
            (author :full-affirmative s14f)
            (author :full-affirmative s15p)
            (author :full-affirmative s15t)
            (author :full-affirmative s15j)
            (author :full-affirmative s16g)
            (author :full-affirmative s16c)
            (author :full-affirmative s16s)
            (author :full-affirmative s16w)
            (author :full-affirmative s16f)
            (author :full-affirmative s17g)
            (author :full-affirmative s17t)
            (author :full-affirmative s17y)
            (author :full-affirmative s17j)
            (author :full-affirmative s17j2)
            (author :full-affirmative s17j3)
            (author :full-affirmative s17w)
            (author :full-affirmative s17p)
            (author :full-affirmative s17s)
            (author :full-affirmative s17i)
            (author :full-affirmative s17ya)
            (author :full-affirmative s17zd)
            (author :full-affirmative s18d)
            (author :full-affirmative s18g)
            (author :full-affirmative s18p)
            (author :full-affirmative s19s)
            (author :full-affirmative s19g)
            (author :full-affirmative s19s2)
            (author :full-affirmative s19s3)
            (author :full-affirmative s20p)
            (author :full-affirmative s20s)
            (author :full-affirmative s20k)
            (author :full-affirmative s20b)
            (author :full-affirmative s21q)
            (author :full-affirmative s21y)
            (author :full-affirmative s22s)
            (author :full-affirmative s22b)
            (author :full-affirmative s22p)
            (author :full-affirmative s22r)
            (author :full-affirmative s23p)
            (author :full-affirmative s23s)
            (author :full-negative s23q)
            (author :full-negative s23q2)
            (author :full-affirmative s24s)
            (author :full-affirmative s24b)
            (author :full-affirmative s24p)
            (author :full-affirmative s24q)
            (author :full-affirmative s24q2)
            (author :full-affirmative s25p)
            (author :full-affirmative s25g)
            (author :full-affirmative s26p)
            (author :full-affirmative s26a)
            (author :full-affirmative s26b)
            (author :full-affirmative s26c)
            (author :full-affirmative s27h)
            (author :full-affirmative s27z)
            (author :full-affirmative s27g)
            (author :full-affirmative s27m)
            (author :full-affirmative s27d)
            (author :full-affirmative s28p)
            (author :full-affirmative s28i1)
            (author :full-affirmative s28i2)
            (author :full-affirmative s28b)
            (author :full-affirmative s29p)
            (author :full-affirmative s29d)
            (author :full-affirmative s30i)
            (author :full-affirmative s30p)
            (author :full-affirmative s30z)
            (author :full-affirmative s30n)
            (author :full-affirmative s31j)
            (author :full-affirmative s31k))
    :coref ((s1c :same-entity s2t)
            (s2t :same-entity s3t)
            (s3t :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6t)
            (s6t :same-entity s8t)
            (s8t :same-entity s10w)
            (s10w :same-entity s13c)
            (s13c :same-entity s14t)
            (s14t :same-entity s16t)
            (s16t :same-entity s17c)
            (s17c :same-entity s19c)
            (s19c :same-entity s20c)
            (s20c :same-entity s21t)
            (s21t :same-entity s22c)
            (s22c :same-entity s23t)
            (s23t :same-entity s25c)
            (s25c :same-entity s26h)
            (s26h :same-entity s27c)
            (s27c :same-entity s28c)
            (s28c :same-entity s30c)
            (s30c :same-entity s31c)
            (s5w :same-entity s7w)
            (s7w :same-entity s9w)
            (s9w :same-entity s10c)
            (s2c2 :same-entity s11c)
            (s11c :same-entity s14c)
            (s14c :same-entity s16n)
            (s4k :same-entity s12e2)
            (s12e2 :same-entity s14e)
            (s14e :same-entity s18c)
            (s18c :same-entity s21c)
            (s6o2 :same-entity s9o)
            (s9o :same-entity s12o)
            (s12o :same-entity s16o)
            (s16o :same-entity s19o)
            (s19o :same-entity s22o)
            (s9b0 :same-event s10j)
            (s9a :same-event s19s)
            (s19s :same-event s20s)
            (s20s :same-event s23s)
            (s22s :same-event s23s)
            (s24s :same-event s24p)
            (s12c :same-entity s11g)
            (s9z :same-entity s9z)
            (s4f :same-entity s3c)
            (s12r :same-event s13g)
            (s22g :same-entity s24g)
            (s24h :same-entity s3g)
            (s28j :same-entity s30j)
            (s6q :same-event s24q)))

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
  the gold has, you do not: and :op1 identity-91; and :op2 广播-01; 广播-01 :ARG0 company; 时段 :mod 大部分; and :op3 设-01; 设-01; 设-01 :ARG1 and; and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目 ... (2 more)
  you have, the gold does not: 广播-01 :ARG0 电视台; 时段 :quant 大部分; 设有-01 :ARG0 电视台; 设有-01; 设有-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language; 设有-01 :aspect state
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; 台; 台 :mod 该; 该; identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance ... (5 more)
  you have, the gold does not: 该台 :part 股东; 该台; have-rel-role-92 :ARG1 company; have-rel-role-92; have-rel-role-92 :ARG2 company; have-rel-role-92 :ARG3 子公司; 子公司; company :part 总部; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :ARG2 city ... (1 more)
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: 设有-01 :ARG0 台; 台; 台 :mod 该; 该; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; 接收-01 :medium or; or; or :op1 电视 ... (10 more)
  you have, the gold does not: 设有-01 :ARG0 该台; 该台; identity-91 :mod 分别; 分别; 接收-01 :instrument and; and; and :op1 电视; and :op2 电视; and :op3 电视; 接收-01 :aspect state; 播放-01 :place 系统; 系统 :possessor company; company; company :name name ... (4 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 姊妹台; 姊妹台 :possessor company; and :op2 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道; and; 版 :mod country-region; country-region; country-region :name name ... (7 more)
  you have, the gold does not: 不同-01 :ARG1 频道; 不同-01 :ARG2 频道; company :part 频道; have-rel-role-92 :ARG1 company; have-rel-role-92; have-rel-role-92 :ARG2 company; have-rel-role-92 :ARG3 姊妹台; 播放-01 :manner 讯号; 播放-01 :mod 各自; 各自; 版 :mod 加东; 加东; 版 :mod 加西; 加西
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 创办-01 :ARG1 台; 台; 台 :mod 该; 该; 获-01 :ARG0 台; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: 创办-01 :ARG1 该台; 该台; 获-01 :ARG0 该台; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :aspect performance; 启-01 :temporal date-entity; date-entity; date-entity :year 1982; 启-01 :aspect performance
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 社群 :part 族裔; 社群 :place 省内; 服务-01 :medium 语言; name :op1 "甘比街"; road :place city; city; city :name name; name; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播-01; 社群 :mod 族裔; 省内 :part 社群; 服务-01 :manner 语言; name :op2 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 允许-01 :ARG1 台; 台; 台 :mod 该; 该; 播放-01 :ARG0 台; 播放-01 :aspect process; 收费-01 :ARG3 定义户; 取消-01 :ARG1 限制; 限制; 限制 :mod 此
  you have, the gold does not: 允许-01 :ARG1 该台; 该台; 播放-01 :ARG0 该台; 播放-01 :aspect habitual; 收费-01 :ARG1 定义户; 收费-01 :aspect habitual; 取消-01 :ARG1 限制-01; 限制-01; 限制-01 :ARG1 该台; 限制-01 :mod 此; 限制-01 :aspect state
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: but-91 :ARG1 申请-01; 电视 :medium language; 收费-01 :ARG0 电视; 收费-01; 申请-01 :ARG2 government-organization; government-organization; government-organization :name name; 牌照; 牌照 :mod 此; 此; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父 ... (10 more)
  you have, the gold does not: and; and :op1 申请-01; 牌照 :medium language; 电视 :mod 收费; 收费; 申请-01 :ARG2 organization; organization; organization :name name; and :op2 but-91; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city ... (5 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and; and :op1 加入-02; 加入-02; 加入-02 :ARG0 当局; 加入-02 :ARG1 条款; 加入-02 :ARG2 牌照; 牌照 :mod 电视; 电视 :medium language; 加入-02 :aspect performance; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company ... (40 more)
  you have, the gold does not: have-reason-91 :ARG1 加入-01; 加入-01; 加入-01 :ARG0 当局; 加入-01 :ARG1 条款; 限制-01 :ARG0 条款; 限制-01; 限制-01 :ARG1 该台; 该台; 限制-01 :ARG2 落地-00; 落地-00; 落地-00 :ARG0 该台; 落地-00 :place province; 落地-00 :temporal 内; temporal-quantity :temporal 后 ... (42 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: company :mod 旗下; 旗下; and :op1 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; 收购-01 :temporal 同时; 同时; monetary-quantity :quant 3800000
  you have, the gold does not: and :op1 收购-01; 收购-01 :ARG0 and; 收购-01 :manner 斥资-01; 收购-01 :ARG0 and; monetary-quantity :quant 380; monetary-quantity :unit 万元; 万元; 收购-01 :aspect performance; 宣布-01 :temporal date-entity; date-entity; date-entity :year 1992
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 批准-01 :ARG0 government-organization; government-organization; government-organization :name name; 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and; and :op1 date-entity; and :op2 date-entity; and :op2 改组-01; 改组-01 :ARG0 台; 台; 台 :quant 2; 改组-01 :temporal 随后 ... (13 more)
  you have, the gold does not: consecutive; consecutive :op1 and; 批准-01 :ARG0 organization; organization; organization :name name; 批准-01 :temporal date-entity; and :op2 批准-01; 批准-01; 批准-01 :ARG0 organization; 批准-01 :ARG1 交易; 批准-01 :temporal date-entity; 批准-01 :aspect performance; consecutive :op2 contrast-91; contrast-91 ... (2 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 服务-01 :medium 语言; 开始-01 :ARG0 company; company; 开始-01 :aspect state; but-91 :ARG1 制作-01; 节目 :place 本地; 制作-01 :mod 也 ... (2 more)
  you have, the gold does not: 继续-01 :ARG0 company; 继续-01 :ARG1 广播-01; 广播-01 :place 以内; 继续-01 :aspect activity; 语言 :topic 服务-01; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中; 集中
  you have, the gold does not: 售-01 :purpose 集中-01; 集中-01; 集中-01 :ARG0 company; 集中-01 :ARG1 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 company; 发展-01 :aspect process; 集中-01 :aspect process
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; and :op2 加入-02; 加入-02; 加入-02 :ARG0 company; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 加入-02 :aspect process
  you have, the gold does not: 转型-01 :ARG1 thing; 转型-01 :source 台; 台; 台 :mod 电视; 电视 :mod 有线; and :op2 加入-01; 加入-01; 加入-01 :ARG0 company; 加入-01 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言; 加入-01 :aspect process
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 告吹-00; 告吹-00 :ARG0 计划; 计划; 告吹-00 :aspect state; have-reason-91 :ARG2 and; 听证会 :place government-organization; government-organization; government-organization :name name
  you have, the gold does not: 听证会 :mod organization; organization; organization :name name; and :op3 告吹-00; 告吹-00 :ARG1 计划-01; 计划-01; 计划-01 :ARG0 company; 计划-01 :aspect process; 告吹-00 :reason thing; thing; thing :refer-person 3rd; thing :refer-number singular; 告吹-00 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :mod 再度; 转型-01 :ARG0 company; 转移-01 :ARG2 移民; 移民 :mod country-region; name :op1 "香港"; 讲-01 :aspect state; 转移-01 :ARG3 and; 移民 :mod country; 移民 :mod country-region; 讲-01 :ARG0 and; 讲-01 :aspect state; country-region; country-region :name name; and :ARG0 移民 ... (13 more)
  you have, the gold does not: 改革-01 :frequency 再度; 转型-01 :ARG1 company; 转移-01 :source 移民; 移民 :mod 香港; 香港; 讲-01 :aspect habitual; 转移-01 :end-state and; 移民 :mod 中国; 中国; 讲-01 :ARG0 移民; 讲-01 :aspect habitual; 移民 :mod 台湾; 台湾; 讲-01 :ARG0 移民 ... (7 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 市场 :mod 移民; 移民 :mod city; city; city :name name; name; name :op1 "香港"; company; company :name name; name; name :op1 "新"; name :op2 "时代"; name :op3 "电视"; 调往-01 :mod 亦; 亦
  you have, the gold does not: 市场 :possessor 移民; 移民 :mod 香港; 香港; 调往-01 :purpose 播放-01
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :place 地区性; 申请-01 :ARG2 government-organization; government-organization; government-organization :name name; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 改为-01 :ARG0 company; 电视 :mod 地区性; 改为-01 :ARG2 电视; 电视 :mod 全国性; 申请-01 :ARG2 organization; organization; organization :name name
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 开始-01 :mod 亦; 亦
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 迁至-01 :ARG1 总部; city :place country-region; 总部 :possessor 该台; 迁至-01 :companion company; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同; 同; road :place city; 摄影 :instrument 用具; 采用-01 :mod 全面
  you have, the gold does not: 迁至-01 :ARG1 and; and; and :op1 总部; country-region :part city; 该台 :part 总部; and :op2 company; 属-02 :ARG0 building; city :part road; 采用-01 :ARG0 总部; 用具 :mod 摄影; 采用-01 :manner 全面
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 频道 :mod 另一条; 另一条; 申请-01 :ARG2 government-organization; government-organization; government-organization :name name; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :mod 另; 另; 频道 :quant 1; 频道 :unit 条; 条; 申请-01 :ARG2 organization; organization; organization :name name; 申请-01 :manner 名义; identity-91 :ARG1 名义; identity-91; identity-91 :ARG2 broadcast-program; broadcast-program ... (3 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: but-91 :ARG1 批-01; 批-01 :ARG1 申请; 申请; 播-01 :aspect process; 启-01 :mod 一直
  you have, the gold does not: and; and :op1 批-01; 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; and :op2 but-91; 播-01 :aspect performance; 启-01 :temporal 一直
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 申请-01 :mod 重新; 申请-01 :mod 遂; 遂; and :op2 批-01; 批-01 :mod 再次; and :op3 启-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台 ... (1 more)
  you have, the gold does not: consecutive; consecutive :op1 申请-01; 申请-01 :manner 重新; consecutive :op2 批-01; 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 批-01 :frequency 再次; consecutive :op3 启-01; 播-01 :aspect performance; 启-01 :manner 名义; identity-91 :ARG1 名义; identity-91; identity-91 :ARG2 broadcast-program ... (6 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 频道 :possessor company; 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; 购自-01 :aspect performance; 购自-01 :mod 主要
  you have, the gold does not: company :part 频道; 购-01 :ARG1 电视剧; 购-01; 购-01 :source and; 购-01 :mod 主要; 购-01 :aspect performance
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 配合-01 :ARG1 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and; and :op1 东; 东; and :op2 西; 西; 覆盖-01 :medium 讯号 ... (6 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 观众 :part 时区; 迎合-01 :aspect process; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西; 东西; 覆盖-01 :manner 讯号; 覆盖-01 :aspect process ... (1 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01 :purpose 满足-01; 定下-01 :ARG0 government-organization; government-organization; government-organization :name name; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :mod 亦; 亦; 自制-01 :aspect performance; subtract-91 :ARG2 购入-01; 购入-01 :place 海外 ... (1 more)
  you have, the gold does not: have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 自制-01 :aspect habitual; have-91 :purpose 满足-01; 满足-01 :ARG0 company; 制作-01 :mod 本地; 制作-01 :aspect state; 定下-01 :ARG0 organization; organization; organization :name name; 满足-01 :aspect process; have-91 :subtraction 购入-01; 购入-01 :ARG0 company ... (3 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; 节目 :duration 长度; 节目; identity-91 :temporal 工作日; identity-91 :temporal 周末; 回放-00 :ARG1 show
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :mod 自制; 自制; 节目 :possessor company; identity-91 :ARG1 节目; identity-91 :ARG2 show; 长度 :mod 节目; 长度 :temporal 工作日; 长度; 长度 :mod 节目; 长度 :temporal 周末; 回放-00 :ARG1 节目; date-entity :day 当晚; 当晚
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; 直播室 :place building; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name; 担任-01 :aspect habitual
  you have, the gold does not: 制作-01 :place 直播室; building :part 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual; 担任-01 :aspect state
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (78 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG0 company; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间 ... (52 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and :op1 介乎-01; 节目 :temporal 时段; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; range :op2 date-entity; and :op2 介乎-01; 介乎-01 :ARG0 节目; 播放-01 :ARG1 节目; 播放-01; 播放-01 :aspect habitual; 介乎-01 :ARG1 range; range ... (7 more)
  you have, the gold does not: contrast-91; contrast-91 :ARG1 介乎-01; 时段 :mod 节目; 时段 :possessor company; 介乎-01 :ARG1 and; and :op1 date-entity; and :op2 date-entity; contrast-91 :ARG2 介乎-01; 介乎-01 :ARG0 时段; 时段; 时段 :mod 节目; 介乎-01 :ARG1 and; and; and :op1 date-entity ... (6 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 收费-01(s1)); (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (author :full-affirmative 设-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (company(s1) :same-entity 台(s2)); (document-creation-time :before 设有-01(s3)); (接收-01(s3) :before 播放-01(s3)); (播放-01(s3) :overlap 启-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (台(s2) :same-entity 台(s3)); (播放-01(s4) :overlap 设-01(s4)); (台(s3) :same-entity company(s4)); (document-creation-time :before 创办-01(s6)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)); (company(s5) :same-entity 台(s6)); (document-creation-time :before 限于-01(s7)); (服务-01(s7) :overlap 设-01(s7)); (author :full-affirmative 总部(s7)) ... (144 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设有-01(s1)); (author :full-affirmative 设有-01(s1)); (identity-91(s2) :overlap 设有-01(s2)); (author :full-affirmative 设有-01(s2)); (company(s1) :same-entity 该台(s2)); (document-creation-time :overlap 设有-01(s3)); (设有-01(s3) :overlap 播放-01(s3)); (现时(s3) :depends-on document-creation-time); (播放-01(s3) :after 启-01(s3)); (该台(s2) :same-entity 该台(s3)); (不同-01(s4) :overlap 设-01(s4)); (该台(s3) :same-entity company(s4)); (document-creation-time :before date-entity(s6)); (获-01(s6) :before 创办-01(s6)); (date-entity(s6) :overlap 启-01(s6)); (启-01(s6) :overlap 播-01(s6)); (获-01(s6) :overlap 发放-01(s6)); (author :full-affirmative 启-01(s6)); (company(s5) :same-entity 该台(s6)); (document-creation-time :overlap 限于-01(s7)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (来自-01(s8) :overlap 收费-01(s8)); (取消-01(s8) :overlap 限制-01(s8)); (author :full-negative 播放-01(s8)); (author :full-affirmative 收费-01(s8)) ... (155 more)

### Differences between run 2 and the gold

Sentence 1 (城市 电视 是 加拿大 一间 收费 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 韩语 及 越南语 节目 时段 。)
  the gold has, you do not: and :op1 identity-91; 收费-01 :aspect state; and :op2 广播-01; 广播-01 :ARG0 company; and :op3 设-01; 设-01 :ARG1 and; and; and :op1 时段; 时段 :medium language; and :op2 时段; 时段; 时段 :mod 节目; 节目; 时段 :medium language
  you have, the gold does not: 收费-01 :aspect habitual; 广播-01 :ARG0 电视台; 设-01 :ARG0 电视台; 设-01 :ARG1 时段; 节目 :medium and; and :op1 language; and :op2 language
Sentence 2 (该台 的 最大 股东 为 新 时代 集团 子公司 新 时代 传媒 集团 ， 总部 设于 卑诗省 大 温哥华 地区 的 列治文 ， 并 于 安大略省 大 多伦多 )
  the gold has, you do not: have-org-role-91 :ARG2 股东; have-org-role-91; have-org-role-91 :ARG1 台; identity-91 :ARG2 公司; 公司; 公司 :mod 子; 子; 公司 :part company; 设-01 :aspect performance; and :op3 设-01; 设-01; 设-01 :ARG1 分部; 设-01 :ARG3 city; 设-01 :aspect performance
  you have, the gold does not: 股东 :possessor 台; identity-91 :ARG2 子公司; 子公司; company :part 子公司; 总部 :possessor company; 设-01 :aspect state; and :op3 设有-01; 设有-01; 设有-01 :ARG0 company; 设有-01 :ARG1 分部; 设有-01 :place city; 设有-01 :aspect state
Sentence 3 (该台 现时 设有 两条 频道 ， 分别 是 以 标清 播放 的 主 频道 （ 1 台 ） 和 以 高清 播放 的 城市 2 高清 台 ： 前者 可 于 全国 以)
  the gold has, you do not: identity-91 :ARG1 频道; identity-91; identity-91 :ARG2 台; 台; 台 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; and :op2 接收-01; 接收-01 :medium or; or; or :op1 电视; or :op2 电视; or :op3 电视; and :op3 播放-01 ... (6 more)
  you have, the gold does not: and :op2 identity-91; and :op3 接收-01; 接收-01 :instrument and; and; and :op1 电视; and :op2 电视; and :op3 电视; and :op4 播放-01; 播放-01 :place 系统; 系统 :possessor company; company; company :name name; name :op2 "公司"; 启-01 :part 初期 ... (2 more)
Sentence 4 (与 其 姊妹台 新 时代 电视 的 主 频道 不同 ， 城市 电视 的 两条 频道 于 全国 各自 以 同一 讯号 播放 ， 不设 加东 版 和 加西 版 。)
  the gold has, you do not: 不同-01 :ARG0 and; and :op1 频道; 频道 :part company; identity-91 :ARG1 频道; and :op2 频道; company :part 频道; 播放-01 :ARG0 频道; 播放-01 :medium 讯号; 设-01 :ARG0 频道; and; 版 :mod country-region; country-region; country-region :name name; name ... (6 more)
  you have, the gold does not: 不同-01 :ARG0 频道; 频道 :possessor company; 不同-01 :ARG2 频道; 频道 :possessor company; identity-91 :ARG1 company; 播放-01 :ARG1 频道; 播放-01 :manner 讯号; 版 :mod 加东; 加东; 版 :mod 加西; 加西
Sentence 5 (城市 电视 的 历史 可 追溯 至 温哥华 的 世界 电视 。)
  the gold has, you do not: 历史 :mod company; company :mod city
  you have, the gold does not: 历史 :possessor company; company :place city
Sentence 6 (该台 由 刘天均 创办 ， 于 1982 年 获 加拿大 视讯 委员会 （ CRTC ） 发放 地区性 收费 电视 牌照 ， 并 于 同年 启播 。)
  the gold has, you do not: 牌照 :mod 电视; 电视 :mod 收费; 收费; identity-91 :ARG2 organization; organization; organization :name name; and :op3 启-02; 启-02; 启-02 :ARG0 台; 启-02 :ARG1 播-01; 播-01 :aspect habitual; 启-02 :temporal date-entity; 启-02 :aspect performance
  you have, the gold does not: 牌照 :topic 电视; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect habitual; identity-91 :ARG2 government-organization; government-organization; government-organization :name name; and :op3 启-01; 启-01; 启-01 :ARG1 播-01; 播-01 :ARG0 台; 播-01 :aspect process; 启-01 :temporal date-entity; date-entity ... (2 more)
Sentence 7 (世界 电视 的 广播 范围 限于 卑诗省 ， 以 粤语 、 国语 和 旁遮普语 等 语言 服务 省内 的 少数 族裔 社群 ， 总部 设 于 温哥华 市甘比街 )
  the gold has, you do not: 限于-01 :ARG0 广播-01; 广播-01; 广播-01 :ARG0 company; 广播-01 :aspect habitual; 社群 :part 族裔; 服务-01 :medium 语言; name :op1 "甘比街"; road :place city; city; city :name name; name; name :op2 "市"
  you have, the gold does not: 限于-01 :ARG0 范围; 范围; 范围 :mod 广播; 广播; 范围 :possessor company; 社群 :mod 族裔; 服务-01 :instrument 语言; 总部 :possessor company; name :op2 "市甘比街"
Sentence 8 (该台 当年 并 不 被 允许 播放 广告 ， 收入 来自 定义 户 收费 ； 此 限制 于 1992 年 取消 。)
  the gold has, you do not: 播放-01 :aspect process; 收费-01 :ARG3 定义户; 定义户
  you have, the gold does not: 播放-01 :aspect habitual; 收费-01 :ARG0 户; 户; 户 :mod 定义; 定义; 收费-01 :aspect habitual
Sentence 9 (世界 电视 于 1983 年 向 CRTC 申请 全国性 中文 收费 电视 牌照 ， 但 当局 于 1984 年 将 此 牌照 批予 由 章建国 （ 即 章小蕙)
  the gold has, you do not: 牌照 :mod 电视; 收费-01 :ARG0 电视; 牌照; 牌照 :mod 此; 此; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG2 individual-person; have-rel-role-91 :ARG3 父; 创办-01 :place province; province; province :name name; 简称-01 :ARG2 name; name :op1 中文 ... (5 more)
  you have, the gold does not: 牌照 :medium language; 牌照 :topic 电视; 电视 :mod 收费-01; 收费-01 :aspect habitual; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 父; 创办-01 :place city; city; city :name name; 简称-01 :ARG2 电视; language; language :name name ... (2 more)
Sentence 10 (而 又 见 当年 加拿大 中文 电视 广播 业正 处于 起步 阶段 ， 当局 认为 温哥华 地区 难以 支持 两间 相互 竞争 的 中文 电视台 ， 因此 在 )
  the gold has, you do not: have-reason-91 :ARG1 and; and :op1 加入-02; 加入-02; 加入-02 :ARG0 当局; 加入-02 :ARG1 条款; 加入-02 :ARG2 牌照; 牌照 :mod 电视; 电视; 电视 :medium language; 加入-02 :aspect performance; and :op2 限制-02; 限制-02; 限制-02 :ARG0 当局; 限制-02 :ARG1 company ... (41 more)
  you have, the gold does not: have-reason-91 :ARG1 加入-01; 加入-01; 加入-01 :ARG0 当局; 加入-01 :ARG1 条款; 限制-01 :ARG0 条款; 限制-01; 限制-01 :ARG1 落地-01; 落地-01 :ARG0 台; 台; 台 :mod 该; 该; 落地-01 :polarity -; 落地-01 :temporal 内; temporal-quantity :temporal 启-01 ... (43 more)
Sentence 11 (温哥华 华裔 商人 冯永发 旗下 的 新 时代 集团 联同 电视 广播 国际 有限 公司 于 1992 年 宣布 斥资 925 万 加元 收购 中文 电视 的 )
  the gold has, you do not: 宣布-01 :ARG0 and; company :mod 旗下; 旗下; company :possessor individual-person; and :op1 斥资-01; 斥资-01; 斥资-01 :ARG1 收购-01; 收购-01 :aspect process; 斥资-01 :ARG2 monetary-quantity; 斥资-01 :aspect performance; 收购-01 :temporal 同时; 同时
  you have, the gold does not: 宣布-01 :ARG0 company; individual-person :possessor company; and :op1 收购-01; 收购-01 :ARG0 and; 收购-01 :manner 斥资-00; 斥资-00; 斥资-00 :ARG1 monetary-quantity; 斥资-00 :aspect performance; 收购-01 :ARG0 and; monetary-quantity :unit 元; 元; 收购-01 :aspect performance; 宣布-01 :temporal date-entity; date-entity ... (1 more)
Sentence 12 (两项 交易 分别 于 1993 年 10 月 和 12 月 获 CRTC 批准 ， 而 两台 随后 亦 进行 改组 ： 原 属 国泰 电视 的 地区性 电视 牌)
  the gold has, you do not: 批准-01 :mod 分别; 分别; 批准-01 :temporal and; and; and :op1 date-entity; and :op2 date-entity; and :op2 改组-01; 改组-01 :ARG0 台; 台; 台 :quant 2; 改组-01 :mod 亦; 亦; and :op3 改组-01; 牌照 :mod 电视 ... (10 more)
  you have, the gold does not: 批准-01 :temporal date-entity; and :op2 批准-01; 批准-01; 批准-01 :ARG0 government-organization; 批准-01 :ARG1 交易; 批准-01 :temporal date-entity; 批准-01 :aspect performance; and :op3 contrast-91; contrast-91; contrast-91 :ARG1 改组-01; 牌照 :topic 电视; contrast-91 :ARG2 改组-01; 牌照 :topic 电视; 改组-01 :temporal 随后 ... (1 more)
Sentence 13 (改组 后 ， 城市 电视 继续 限于 卑诗省 以内 广播 ， 主要 服务 语言 为 粤语 和 普通话 ， 并 开始 播放 亚洲 电视 的 节目 ， 但 也 会 )
  the gold has, you do not: 继续-01 :ARG1 限于-02; 限于-02; 限于-02 :ARG0 company; 限于-02 :ARG1 以内; 限于-02 :ARG2 广播-01; 限于-02 :aspect state; 继续-01 :aspect state; 服务-01 :medium 语言; company; 开始-01 :aspect state; but-91 :ARG1 制作-01; 节目 :place 本地; 制作-01 :mod 也; 也 ... (1 more)
  you have, the gold does not: 继续-01 :ARG0 company; 继续-01 :ARG1 限于-01; 限于-01; 限于-01 :ARG0 广播-01; 限于-01 :ARG1 以内; 限于-01 :aspect state; 继续-01 :aspect activity; 语言 :mod 服务-01; 服务-01 :ARG0 company; 开始-01 :aspect performance; but-91 :ARG2 制作-01; 节目 :mod 本地; 制作-01 :aspect habitual
Sentence 14 (新 时代集团 于 1995 年 计划 将 城市 电视 售予 罗渣士 通讯 集团 ， 以 集中 发展 新 时代 电视 。)
  the gold has, you do not: 计划-01 :purpose 发展-05; 发展-05; 发展-05 :ARG0 company; 发展-05 :ARG1 company; 发展-05 :aspect process; 发展-05 :manner 集中; 集中
  you have, the gold does not: 售-01 :purpose 集中-01; 集中-01; 集中-01 :ARG0 company; 集中-01 :ARG1 发展-01; 发展-01; 发展-01 :ARG0 company; 发展-01 :ARG1 company; 发展-01 :aspect process; 集中-01 :aspect process
Sentence 15 (罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。)
  the gold has, you do not: and :op1 计划-01; and; 转型-01 :ARG0 thing; 转型-01 :source 电视台; 电视台; 电视台 :mod 有线; and :op2 加入-02; 加入-02; 加入-02 :ARG0 company; 加入-02 :ARG2 节目; 节目; 节目 :medium 语言; 节目 :mod 电视; 加入-02 :aspect process
  you have, the gold does not: 转型-01 :ARG0 company; 转型-01 :ARG1 thing; 转型-01 :source 台; 台; 台 :mod 电视; 电视 :mod 有线; and :op2 加入-01; 加入-01; 加入-01 :ARG0 company; 加入-01 :ARG1 电视节目; 电视节目; 电视节目 :mod 语言; 加入-01 :aspect process
Sentence 16 (然而 ， 新 时代 后来 改变 初衷 ， 并于 CRTC 听证会 上 表示 无意 放弃 城市 电视 的 牌照 ， 计划 因此 告吹 。)
  the gold has, you do not: 告吹-00 :ARG0 计划; 告吹-00 :aspect state; and :op2 表示-01; 表示-01; 表示-01 :ARG0 company; 表示-01 :ARG1 无意-01; 表示-01 :place 听证会; 听证会 :place government-organization; government-organization; government-organization :name name; 表示-01 :aspect performance
  you have, the gold does not: 告吹-00 :ARG1 计划; 告吹-00 :aspect performance; and :op2 表示-02; 表示-02; 表示-02 :ARG0 company; 表示-02 :ARG1 无意-01; 表示-02 :place 听证会; 听证会 :mod organization; organization; organization :name name; 表示-02 :aspect performance
Sentence 17 (有见于 来自 中国 和 台湾 而 操 普通话 的 移民 逐渐 增加 ， 城市 电视 再度 进行 改革 ， 于 1998 年 6 月 1 日 转型 为 一个 全 )
  the gold has, you do not: 改革-01 :mod 再度; 转型-01 :ARG0 company; 转移-01 :ARG2 移民; 转移-01 :ARG3 and; 移民 :mod country-region; 讲-01 :ARG0 and; 制作-01 :ARG0 and; and :op1 电视台; 电视台 :place country-region; and :op2 电视台; 电视台; 电视台 :place country-region; and :ARG0 移民; 操-01 :reason 来自-01 ... (4 more)
  you have, the gold does not: 改革-01 :frequency 再度; 转型-01 :ARG1 company; 转移-01 :source 移民; 移民 :mod city; city; city :name name; 转移-01 :goal and; 讲-01 :ARG0 移民; 讲-01 :ARG0 移民; 讲-01; 讲-01 :ARG1 l17x; 讲-01 :aspect state; 改为-01 :ARG1 company; 播放-01 :ARG0 company ... (5 more)
Sentence 18 (粤语 香港 移民 的 电视 市场 则 由 新 时代 电视 顶替 ， 而 小 部分 香港 亚洲 电视 的 节目 亦 掉 往 新 时代 电视 播放 。)
  the gold has, you do not: 顶替-01 :ARG1 company; 顶替-01 :ARG2 市场; 市场 :mod 移民; 移民 :medium language; language; language :name name; name :op1 "粤语"; 部分 :mod 小; name; company; company :name name; name; name :op1 "新"; name :op2 "时代" ... (3 more)
  you have, the gold does not: 顶替-01 :ARG0 company; 顶替-01 :ARG1 市场; 市场 :possessor 移民; 移民 :mod 粤语; 粤语; 节目 :mod 小; 调往-01 :purpose 播放-01
Sentence 19 (城市 电视 于 2000 年 向 CRTC 申请 将 其 牌照 从 地区性 收费 电视 改为 全国性 收费 电视 。)
  the gold has, you do not: 改为-01 :ARG2 牌照; 牌照; 牌照 :mod 电视; 电视 :place 全国性; 电视 :mod 收费; 收费; 电视 :place 地区性; 电视 :mod 收费; 收费; government-organization :ARG2 牌照; 牌照
  you have, the gold does not: 电视 :mod 地区性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect habitual; 改为-01 :ARG2 电视; 电视 :mod 全国性; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect habitual
Sentence 20 (申请 于 2001 年 5 月 获批 ， 城市 电视 亦 于 同年 秋季 开始 全国 播放 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 开始-01 :mod 亦; 亦
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance
Sentence 21 (该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时)
  the gold has, you do not: 迁至-01 :ARG1 总部; city :place country-region; 总部 :possessor 该台; 该台; 迁至-01 :companion company; 属-02 :ARG1 company; 属-02; 属-02 :ARG0 company; 属-02 :aspect state; 属-02 :mod 同; 同; name :op1 "百老汇"; name :op2 "西街"; road :place city ... (5 more)
  you have, the gold does not: 迁至-01 :ARG1 and; and; and :op1 总部; 总部 :possessor 台; 台; 台 :mod 该; 该; country-region :part city; and :op2 company; name :op3 "百老汇"; name :op4 "西街"; building :possessor company; 采用-01 :ARG0 总部; 用具 :mod 摄影 ... (1 more)
Sentence 22 (城市 电视 于 2008 年 以 「 Talentvision II 」 的 名义 向 CRTC 申请 创办 另 一条 全国性 收费 电视 频道 ， 主要 播放)
  the gold has, you do not: 电视 :mod 收费; 收费; 频道 :mod 另一条; 另一条; 播放-01 :mod 主要; 申请-01 :mod 名义; 名义 :name name; name :op1 talentvision-ii; talentvision-ii
  you have, the gold does not: 创办-01 :ARG0 company; 频道 :mod 另; 另; 频道 :quant 1; 频道 :unit 条; 条; 电视 :mod 收费-01; 收费-01; 收费-01 :aspect habitual; 播放-01 :manner 主要; 申请-01 :manner 名义; identity-91 :ARG1 名义; identity-91; identity-91 :ARG2 broadcast-program ... (4 more)
Sentence 23 (申请 曾于 2009 年 获批 ， 但 该台 一直 未能 启播 。)
  the gold has, you do not: 批-01 :ARG1 申请; 申请; 启-01 :ARG0 该台; 该台; 启-01 :mod 一直
  you have, the gold does not: 批-01 :ARG1 申请-01; 申请-01; 申请-01 :aspect performance; 播-01 :ARG0 台; 台; 台 :mod 该; 该; 启-01 :temporal 一直
Sentence 24 (新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 )
  the gold has, you do not: and; and :op1 申请-01; 申请-01 :mod 重新; 申请-01 :mod 遂; 遂; and :op2 批-01; 批-01 :mod 再次; and :op3 启-01; 播-01 :aspect habitual; 启-01 :mod 名义; 名义 :name name; name :op1 城市2; 城市2; name :op2 高清台 ... (1 more)
  you have, the gold does not: consecutive; consecutive :op1 申请-01; 申请-01 :frequency 重新; consecutive :op2 批-01; 批-01 :ARG1 申请-01; 批-01 :frequency 再次; consecutive :op3 启-01; 播-01 :ARG1 broadcast-program; 播-01 :aspect process; 启-01 :manner 名义; identity-91 :ARG1 名义; identity-91; identity-91 :ARG2 broadcast-program; broadcast-program ... (5 more)
Sentence 25 (城市 电视 的 主 频道 现时 每天 重点 播放 三套 电视剧 ， 主要 购自 中国 大陆 和 台湾 。)
  the gold has, you do not: 购自-01 :ARG1 电视剧; 购自-01; 购自-01 :ARG2 and; 购自-01 :aspect performance; 购自-01 :mod 主要; 主要; 播放-01 :mod 重点
  you have, the gold does not: 购-01 :ARG1 电视剧; 购-01; 购-01 :source and; 购-01 :aspect performance; 播放-01 :manner 重点
Sentence 26 (为 配合 该台 以 单一 讯号 覆盖 东西 两岸 ， 该 三 文件 电视剧 亦 每天 播放 两次 以 迎合 不同 时区 的 观众 。)
  the gold has, you do not: 播放-01 :ARG2 电视剧; 电视剧 :unit 件; 件; 配合-01 :ARG1 该台; 该台; 覆盖-01 :ARG0 该台; 覆盖-01 :ARG1 岸; 岸; 岸 :quant 2; 岸 :example and; and; and :op1 东; 东; and :op2 西 ... (7 more)
  you have, the gold does not: 播放-01 :ARG1 电视剧; 电视剧 :mod 该; 该; 电视剧 :unit 文件; 文件; 迎合-01 :aspect process; 配合-01 :ARG1 覆盖-01; 覆盖-01 :ARG0 台; 台; 台 :mod 该; 该; 覆盖-01 :ARG1 两岸; 两岸; 两岸 :mod 东西 ... (4 more)
Sentence 27 (除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。)
  the gold has, you do not: subtract-91; subtract-91 :ARG1 自制-01; 自制-01 :purpose 满足-01; 满足-01 :ARG2 条款; 条款 :mod 制作-01; 制作-01; 制作-01 :place 本地; 制作-01 :aspect performance; 满足-01 :aspect performance; 自制-01 :mod 亦; 亦; 自制-01 :aspect performance; subtract-91 :ARG2 购入-01; 购入-01 :place 海外 ... (1 more)
  you have, the gold does not: have-91; have-91 :ARG1 company; have-91 :ARG2 节目; 自制-01 :aspect habitual; have-91 :subtraction 购入-01; 购入-01 :ARG0 company; 购入-01 :source 海外; 购入-01 :aspect habitual; have-91 :purpose 满足-01; 满足-01 :ARG0 company; 满足-01 :ARG1 条款; 条款 :mod 制作; 制作; 制作 :mod 本地 ... (2 more)
Sentence 28 (城市 电视 的 自制 新闻 节目 《 晚间 新闻 》 现时 于 每晚 7 : 30 播放 ， 工作日 节目 长度 为 一 小时 ， 周末 则 为 半小时 ， 并)
  the gold has, you do not: 播放-01 :ARG1 show; identity-91 :ARG1 show; identity-91 :ARG2 节目; 自制-01 :ARG1 节目; 自制-01; 自制-01 :ARG0 company; 自制-01 :aspect performance; and :op2 identity-91; 节目 :duration 长度; identity-91 :temporal 工作日; and :op3 identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 0.5 ... (5 more)
  you have, the gold does not: 播放-01 :ARG1 节目; 节目 :mod 自制; 自制; 节目 :possessor company; identity-91 :ARG1 节目; identity-91 :ARG2 show; and :op2 contrast-91; contrast-91; contrast-91 :ARG1 identity-91; 长度 :mod 节目; 长度 :temporal 工作日; contrast-91 :ARG2 identity-91; 长度; 长度 :mod 节目 ... (8 more)
Sentence 29 (节目 于 列治文 时代坊 直播室 制作 ， 主播 由 邱荣 、 叶一滔 和 成松子 轮流 担任 。)
  the gold has, you do not: 制作-01 :ARG0 直播室; name :op1 "时代坊"; building :place city; city; city :name name; 制作-01 :aspect performance; name; 担任-01 :aspect habitual
  you have, the gold does not: 制作-01 :place 直播室; name :op2 "时代坊"; 制作-01 :aspect habitual; 担任-01 :aspect state
Sentence 30 (此外 ， 城市 电视 亦 以 卫星 技术 引入 中国 中央 电视台 和 台湾 TVBS 的 新闻节目 ， 于 下列 时间 播出 ： 城市 电视 亦 自制 其它 )
  the gold has, you do not: 引入-01 :ARG1 and; and :op1 节目; 节目 :mod 新闻; 新闻; 节目 :possessor company; name :op1 "中央"; name :op2 "电视台"; company :place country; country; country :name name; and :op2 节目; 节目; 节目 :mod 新闻; 新闻 ... (53 more)
  you have, the gold does not: 引入-01 :ARG1 新闻节目; 新闻节目; 新闻节目 :possessor and; and :op1 company; name :op2 "中央"; name :op3 "电视台"; and :op2 company; name :op2 "TVBS"; 引入-01 :aspect habitual; and :op2 播出-01; 播出-01; 播出-01 :ARG1 新闻节目; 播出-01 :temporal 时间; 时间 ... (27 more)
Sentence 31 (城市 电视 的 韩语 节目 时段 介乎 10 : 00 和 12 : 00 ， 越南语 节目 则 介乎 01 : 30 和 04 : 00 播放 。)
  the gold has, you do not: and :op1 介乎-01; 介乎-01; 介乎-01 :ARG0 时段; 节目 :temporal 时段; 节目 :possessor company; 介乎-01 :ARG1 range; range; range :op1 date-entity; range :op2 date-entity; 介乎-01 :aspect state; and :op2 介乎-01; 介乎-01; 介乎-01 :ARG0 节目; 介乎-01 :ARG1 range ... (4 more)
  you have, the gold does not: and :op1 介乎-00; 介乎-00; 介乎-00 :ARG0 时段; 时段 :mod 节目; 时段 :possessor company; 介乎-00 :ARG1 between; between; between :op1 date-entity; between :op2 date-entity; 介乎-00 :aspect state; and :op2 播放-01; 播放-01 :duration between; between; between :op1 date-entity ... (1 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (收费-01(s1) :overlap 广播-01(s1)); (广播-01(s1) :overlap 设-01(s1)); (identity-91(s1) :overlap identity-91(s2)); (设-01(s2) :overlap 设-01(s2)); (author :full-affirmative have-degree-91(s2)); (author :full-affirmative 设-01(s2)); (document-creation-time :before 设有-01(s3)); (接收-01(s3) :before 播放-01(s3)); (author :full-affirmative 标清(s3)); (author :full-affirmative 频道(s3)); (播放-01(s4) :overlap 设-01(s4)); (document-creation-time :before 创办-01(s6)); (创办-01(s6) :after 获-01(s6)); (获-01(s6) :overlap 启-02(s6)); (date-entity(s6) :overlap 启-02(s6)); (启-02(s6) :overlap 播-01(s6)); (document-creation-time :overlap date-entity(s6)); (author :full-affirmative 启-02(s6)); (限于-01(s7) :overlap 广播-01(s7)); (服务-01(s7) :overlap 设-01(s7)); (author :full-affirmative 广播-01(s7)); (author :full-affirmative 总部(s7)); (author :full-affirmative 社群(s7)); (台(s6) :same-entity company(s7)); (province(s2) :same-entity province(s7)); (city(s5) :same-entity city(s7)); (当年(s8) :after date-entity(s8)); (date-entity(s6) :overlap 当年(s8)) ... (143 more)
  you have, the gold does not: (identity-91(s1) :overlap 广播-01(s1)); (identity-91(s1) :overlap 设-01(s1)); (identity-91(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 设有-01(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative 设有-01(s2)); (document-creation-time :overlap 设有-01(s3)); (设有-01(s3) :overlap identity-91(s3)); (设有-01(s3) :overlap 播放-01(s3)); (不同-01(s4) :overlap 设-01(s4)); (频道(s4) :same-entity 频道(s3)); (document-creation-time :before date-entity(s6)); (获-01(s6) :overlap 发放-01(s6)); (获-01(s6) :overlap 收费-01(s6)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 启-01(s6)); (启-01(s6) :overlap 播-01(s6)); (获-01(s6) :after 创办-01(s6)); (author :full-affirmative 收费-01(s6)); (author :full-affirmative 启-01(s6)); (限于-01(s7) :overlap 设-01(s7)); (company(s5) :same-entity company(s7)); (document-creation-time :before 允许-01(s8)); (允许-01(s8) :overlap 收费-01(s8)); (author :full-negative 播放-01(s8)); (author :full-affirmative 收费-01(s8)); (台(s6) :same-entity 台(s8)); (document-creation-time :before date-entity(s9)) ... (159 more)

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
