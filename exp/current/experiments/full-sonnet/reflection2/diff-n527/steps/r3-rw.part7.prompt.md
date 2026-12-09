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
  - wiki entries: a tabloid newspaper and its rumours, a video game, the US 3 美元 金币 coin, the 缅甸 civil war, 贞孝 节烈 牌坊 (memorial archways for chaste widows), a Canadian Chinese pay-TV station (城市 电视: licences, CRTC, takeovers, channels, programmes);
  - biographies, TV shows and stations, a TV episode, reality-show season summaries (天桥 骄子), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure, and do not swap in a verb that is not written.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence. Never write `multi-sentence` or a second graph.
    - Join the clauses with `and`, `but-91`, `contrast-91`, `have-cause-91`/`have-reason-91` or `:cause`.
    - When a line has a 。 inside it, group the clauses by part: the top `and` gets one child per part, and each part with several clauses is its own `and`. Do not write a flat `and` with op1…op6.
    - **Group the clauses by subject, even with no 。**: clauses that share a new subject form a nested `and`.
      - A 开火 ， B 投诉 并 要求 … → `(and 开火 (and 投诉 要求))`.
      - X 宣布 … 并 指出 … ， 领袖 表示 … 并 谴责 … → `(and 宣布 指出 (and 表示 谴责))`.
    - **"X 是 Y ， (X) 做 A ， 并 做 B" → a top `and` of identity-91, A and B, with X re-entrant as the subject of A and B.** Never hang A and B under Y as `:ARG0-of` relative clauses. Example: 城市 电视 是 … 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 … 时段 → `(and (identity-91 …) (广播-01 :ARG0 s1c …) (设-01 …))`.
  - **Define every variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:end-state` on nouns, `:range` outside an ordinal-entity, `:time` outside a date-entity, `:participant`.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `or-91`, `range-entity`, `degree-entity`, `有-03`. Do not write `between` either; the one exception is the `range` concept for 介乎 (see the senses).
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital` or `城市` as an entity type.
    - A village (和平 村) → `human-settlement`. A hospital → `facility`. A street → `road`.
    - Two exceptions in the gold:
      - Coordinates (北纬 31.4118 ° 东经 34.3231 °) → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)`.
      - An elided repeated head ("第二次 是 …", "离 第一次 相隔") → `(implicit-predicate :ord …)` for an event, or `(implicit-argument :ord …)` for an entity.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write Arabic numbers in digits: 697 万 → `6970000`; 1,155 → `1155`.
      - 万元 has two forms in the gold: 5.6 万元 → `:quant 5.6 :unit (万元)`, and 380 万元 → `:quant 3800000` with no unit.
      - **Numerals written in Chinese characters stay word nodes**: 一 小时 → `:quant (一) :unit (小时)`; 两天 → `:quant (两) :unit (天)`; 一种 → `:quant (一) :unit (种)`; 一座 → `:quant (一) :unit (座)`; 四 大 字 → `:quant (四)`; 明清 二代 → `(明清 :quant (二) :unit (代))`; 每个 → `:quant (每) :unit (个)`; 另 一条 → `:mod (另一条)`.
      - But 一间/一个/一辆 before a noun were written `:quant 1`, 两条/两项/两间 were written `:quant 2`, and 半小时 → `(temporal-quantity :quant 0.5 :unit (小时))`.
    - Fractions written in words stay word nodes: `(千分之二)`, `(三分之一 :mod (超过))`. Never turn them into a percentage-entity.
    - Latin letters used as a plain concept are written in lowercase: `(3d)`, `(unrwa)`, `(ocha)`, `(4k)`, `(ml)`, `(talentvision-ii)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(度)`. Copy symbols as written: `°C`.
    - Exception: an English gloss in brackets after a term → identity-91 to a lowercase hyphenated concept (three-dollar-piece, deconflicted-zone), or to a second named entity for a book title or a person's name in Latin letters. Organization abbreviations in brackets: 加拿大 视讯 委员会 （ CRTC ） → `:ARG1-of (identity-91 :ARG2 (organization :name "CRTC"))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → two `:mod`. 贞孝节烈 牌坊 → one `:mod`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - Never glue tokens together:
      - not 收费电视 from 收费 电视, not 维生流水线 from 维生 流水线;
      - not 立法委员 from 立法 委员 → `(委员 :mod (立法))`;
      - not 人道主义 from 人道 主义 → `(主义 :topic (人道))`;
      - not 自古以来 from 自古 以来 → `(以来 :op1 (自古))`;
      - not 近年来 from 近年 来.
      - Exceptions in the gold:
        - 总括而言, 袭击案, 一行人, 名侦探, 生命条, 岛上, 每小时 (from 每 小时), 副司长, 定义户 (from 定义 户), 电视台 (from 电视 台);
        - 营养 不 良 → 营养不良-01; 每 一 辆 → (每一辆);
        - a quoted coined term with a gloss: “ 去 冲突 地带 （ deconflicted zone ） ” → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`;
        - **a quoted inscription or slogan becomes one joined word node**: “ 钦 旌 节 孝 ” → `(钦旌节孝)`. Not a string-entity, not one node per character.
    - **A long untokenized chunk is still analyzed into words**: “为了确保交通路线安全” → `:purpose (确保-01 :ARG1 (安全-01 :ARG0 (路线 :mod (交通))))`. Never write it as one concept.
    - Never split a single token: 各区, 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者, 节孝祠, 贞节牌坊, and 两年 后 → `(后 :op1 (两年))`.
      - Exceptions in the gold:
        - 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 多地 → `(地 :mod (多))`;
        - 反恐 → `(反-01 :ARG1 (恐))`;
        - 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of …)`;
        - 所在地 → `(地 :ARG1-of (所在-01 …))`;
        - 子公司 → `(公司 :mod (子) :part (company "新" "时代" "集团"))`;
        - 该台 → usually `(台 :mod (该))`; the bare `(该台)` also occurred;
        - 新闻节目/电视节目 → `(节目 :mod (新闻))`.
  - A named person is `individual-person` or `person`; both are accepted. Bare `person` is used for 我们/我/你/您/他们, and for counted 人 in a list (1 人 来自 波兰 → `(person :quant 1 …)`).
  - **Never add a year, a month or other information that is not written, even when the year of the article is obvious.**
    - 12 月 18 日 → `(date-entity :month 12 :day 18)`, with no `:year`. 7 日 → `:day 7` only.
    - Only 同年/次年 + month get the year filled in. A second mention of the same year (于 同年 启播) re-uses the date-entity variable of the first mention.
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
    - events under deontic or permission modals in rules and policies: 可以 祝福, 必须 得到 → full-affirmative; 不可 饶恕, 不 应 受到, 不能 强迫, 不 强制, 不能 落地 → full-negative (not neutral-negative);
    - 易/容易 感冒, 宜 提供 and 或 影响 (may affect) → full-affirmative.
  - Ability 可 + verb (可 于 全国 接收) and 可 追溯 → `neutral-affirmative`.
  - Future 将/将会 + verb → `partial-affirmative`.
  - Rumour, only with an explicit rumour word or a dubious tabloid source (据传, 传, X 引用 报导) → `partial-affirmative` for the reported events. The reporting verbs themselves stay `full-affirmative`. A plain newspaper report is not a rumour.
  - `neutral-affirmative`, with no 可能 node:
    - epistemic 可能 (其下 可能 记载 … 或 两侧 附 … → neutral-affirmative on both events);
    - 似乎;
    - the content of 怀疑.
  - 不太 + verb → `partial-negative` with no polarity.
  - 无法/难以 + verb: two golds wrote `:polarity -` with `full-negative`. The TV-station gold wrote 难以 支持 as `partial-negative` with no `:polarity`. Never combine `:polarity -` with partial-negative.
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
    - There, link every repeated entity, including repeated proper names (the station, its owner company, its sister station, CRTC, 卑诗省, 温哥华 …), and repeated events (申请 … 申请 获批; 改组 … 改组 后).
    - Each later mention may link to the first mention (star) or to the previous mention (chain). The TV-station gold chained s1→s2→s3…
    - A group links its members with `:subset-of`: 两项 交易 ← each 收购; 两台 ← each station.
    - Chain the main entity in almost every sentence (该台, 本季, 这集, 此 游戏, 其, 他). Plot summary: the characters and their pronouns. Video game: 他们 → `:subset-of 一行人`.
  - **Never link a node to itself.** The runs wrote `(s9s :same-event s9s)` and `(s14x3 :same-entity s14x3)`. Never link two nodes inside one sentence (use the same variable). Never link name nodes or modifiers, and never link an event to an entity.
  - **A 这/此 that refers back to a clause of the same sentence is that clause's event variable, not `thing`.**
- **Times and dates:**
  - **Clock times go inside a date-entity, on the 24-hour clock.** The gold wrote two forms:
    - `h7m58s9`, `h11m45`, `h23m30`, `h10m00`, `h01m30` (wiki and earlier news);
    - `23h44m`, `00h15m`, `05h30m` (the HK rain news).
    - 当晚 11 : 30 → `(date-entity :time h23m30)`. Drop 当晚 there. Never write `:day (当晚)`.
    - Weekday and day in the same date-entity: `(date-entity :weekday (星期六) :time …)`.
    - 每晚 7 : 30 播放 → `:frequency (rate-entity-91 :ARG2 (date-entity :time h19m30))`.
    - Without a clock time: 当晚 alone → `:temporal (当晚)`; 第二天 早上 → `:temporal (第二天 :temporal (早上))`.
    - 上午/清晨/早上 with a clock time → `:dayperiod`. 七时 许 → `:time (许 :op1 07h00m)`.
  - Two times → one event with both dates, never one event per date:
    - after 分别 为 → `:temporal (and (date-entity …) (date-entity …))` on the event;
    - 分别 于 1993 年 10 月 和 12 月 获 批准 → one `批准-01` with `:temporal (and d1 d2) :mod (分别)`.
  - 介乎 10 : 00 和 12 : 00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time h10m00) :op2 (date-entity :time h12m00)))`. Do not write `between` or a bare `and`.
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
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 事先, 原本, 现在, 不久, 最后, 同时, 工作日, 周末.
  - Time words with a date or event:
    - X 后 → `(后 :op1 X)`. The archway gold wrote `:temporal (X-event :mod (后))` (中华民国 建立 后, 国民政府 执政 后).
    - X 前/之前/前夕 → like 后;
    - 启播 初期 → `:temporal (初期 :op1 (启-01 :ARG1 (播-01)))`;
    - 截至 date → `(截至 :op1 date)`; 至 date → `(至 :op1 date)`;
    - 自 X 以来 → `(以来 :op1 X)`;
    - 到 2022 年 → `(到 :op1 date)`.
  - 随着 X ， Y → Y is the root, with `:temporal (随着 :op1 X)`; never an `and` of X and Y.
  - 在 X 时 / X 时 → `:temporal X`, with no 时 node. 在 暴雨 中 → `:temporal (暴雨)`. 过程 中 → `:temporal (中 :op1 (过程))`.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`. Never write `between` for a clock span.
  - Durations → temporal-quantity. Ages → `:age (temporal-quantity …)`. N 次 on one event → `:frequency N`.
  - N 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`. 每年 → `:frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年)))`. 每天 播放 两次 → `:frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
  - Ordinals:
    - 第三次 → `(ordinal-entity :value 3 :unit (次))`;
    - 第二 辆 车 → `(车 :ord (ordinal-entity :value 2 :unit (辆)))`;
    - 首次/首个 → value 1;
    - 首批 → `:unit (批 :ord (首))`;
    - 主 频道 （ 1 台 ） → `(频道 :mod (主) :ARG1-of (identity-91 :ARG2 (台 :ord (ordinal-entity :value 1))))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.** Use `-00` only when the lookup says "Not in PropBank" or the gold list below gives `-00`.
  - **Never replace or drop the written verb**:
    - 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`.
    - 成 → 成-01; 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01; 购自 → 购自-01 (ARG1 the goods, ARG2 the source), not 购-01.
    - 获得 以军 批准 的 路线 → `(路线 :ARG0-of (获得-01 :ARG1 (批准-01) :ARG2 以军))`; 按照 X → `:manner (按照-01 :ARG1 X)`.
  - Recorded senses:
    - **表示 (says) → 表示-01** (ARG2 the hearer). This includes 表示 震惊 and 表示 无意 …. Never use 表示-02 for speech; a run did it again.
    - **认为 + clause → 认为-01, ARG1 the whole clause.** Both runs on the TV-station text and both runs on the archway text wrote 认为-02. 认为-02 is only for "被 认为 是 Y" (regard X as Y). 普遍 认为 → `:mod (普遍)`.
    - 见-01 (又 见 X 处于 …): ARG0 the one who sees, ARG1 the clause.
    - 形容 X (为/是) Y → 形容-03 (ARG1 X, ARG2 Y); 形容-01 with ARG2 also occurred.
    - Rain and water:
      - 降 暴雨 → `(降-01 :ARG1 (暴雨) :aspect state)`; 下 暴雨 → `(下-05 :ARG0 (暴雨))`;
      - 排洪-01;
      - 浸泡-01: ARG1 the thing soaked, ARG2 the liquid;
      - 水浸 → `(浸-01 :ARG2 (水) :aspect process)`.
    - 提早 N → `(提早-01 :ARG2 N)`. 联络 X 作 准备 → `(联络-01 :ARG2 (准备-02))`.
    - Other recorded senses: 致力于-01, 不治身亡-01, 长达-01, 印有-01, 予以-01, 遭到-01, 用于-01, 用作-01, 用以-01, 简称-01, 离-02, 运-02, 运回-01, 作为-02, 移送-01, 卸下-01, 惨死-01, 常用-01, 倡议-01, 考查-00.
    - TV-station text:
      - 在 牌照 上 加入 条款 → `(加入-02 :ARG0 当局 :ARG1 (条款) :ARG2 (牌照))`; 加入 节目 → 加入-02 too. 加入-01 means joining an organization.
      - 限制 X 不能 Y → `(限制-02 :ARG0 … :ARG1 X :ARG2 Y)`.
      - 限于 卑诗省 以内 广播 → `(限于-02 :ARG0 company :ARG1 (以内 :op1 province) :ARG2 (广播-01))`. X 限于 Y → `(限于-01 :ARG0 X :ARG1 Y)`.
      - 由 A 转移 为 B → `(转移-01 :ARG1 (对象) :ARG2 A :ARG3 B)`.
      - 由 X 顶替 Y → `(顶替-01 :ARG1 X :ARG2 Y)`.
      - 转型 为 Y → `(转型-01 :ARG0 the thing changed :end-state Y :source old)`.
      - 斥资 N 收购 X → `(斥资-01 :ARG1 (收购-01 :ARG1 X) :ARG2 (monetary-quantity …))`, with the spending verb as the head.
      - 启播 → `(启-01 :ARG1 (播-01))`; 启-02 :ARG0 the station also occurred.
      - 原 属 X 的 牌照 → `(牌照 :ARG0-of (属-02 :ARG1 X :mod (原)))`.
      - 改为 + verb → `(改为-01 :ARG2 verb)`.
      - 计划 因此 告吹 → `(告吹-00 :ARG0 (计划))`, with 计划 a noun.
      - 介乎-01 (ARG0 the thing, ARG1 the range).
      - 发展-05 for 集中 发展.
    - **刻有 (one token) → 刻有-01** (ARG1 the object, ARG2 what is carved). **刻 有 (two tokens) → 刻-01** (ARG0 the inscriber, ARG1 the text, `:place` the object): 石匾 上 刻 有 由 X 题写 的 四字 → `(刻-01 :ARG0 X :ARG1 (四字 :ARG1-of (题写-01 :ARG0 X)) :place (石匾))`.
    - **Predicative 不同 → `(同-01 :polarity -)`**, with the adverb as `:mod`: 均 有 不同 → `(同-00 :polarity - :mod (均))`; 因应 各 地区 而 略有 不同 → `(同-01 :polarity - :mod (略有) :reason (因应-01 :ARG1 (地区 :quant (各))))`.
      - 与 A 不同 ， B … (two compared things) → `(不同-01 :ARG0 (and A B))`.
      - Attributive 不同 程度 stays `:mod`.
    - 被 区分 为 A、B 等 牌坊 → `(区分-01 :ARG0 X :ARG1 (牌坊 :mod (and A B …)))`, with no 等 node.
    - 位于:
      - as a relative → `(Y :ARG0-of (位于-01 :ARG1 place))`;
      - as a main clause → `(have-place-91 :ARG1 entity :ARG2 place)`, or `(位于-01 :ARG0 :ARG1)` (archway gold).
    - 设-01 (总部 设于 X / 于 X 设有 分部 → `(设-01 :ARG1 (分部) :ARG3 X)`), 设有-01 (该台 设有 两条 频道), 设在-01, 售-01, 售出-01, 放上-01, 调往-01, 无意-01, 搭载-01, 配有-01, 高-02 (ARG1), 联合-01 (ARG0), 升级-02.
    - 隔-01 (一 河 之 隔 的 深圳 → `(深圳 :ARG0-of (隔-01 :ARG1 (河 :quant 1)))`). For distances between places → 相隔-00/隔-00: ARG0 one place, ARG1 the other place, ARG2 the distance-quantity.
    - 由 N 辆 汽车 组成 的 车队 → `(车队 :ARG0-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))`.
    - 呼救-01: ARG1 the one called, with `:instrument (无线电)`.
    - 视 X 为 Y → 视-01 (ARG0, ARG1 X, ARG2 Y).
    - 坚定-01 :ARG1 the thing that is firm.
    - 吸引-01 (ARG1 the attracted) or 吸引-02 (ARG2 the action).
    - **允许 X 做 Y → `(允许-01 :ARG1 (Y-event :ARG0 X))`**, with the permitted action as ARG1. 不 被 允许 播放 广告 → `(允许-01 :polarity - :ARG1 X :ARG2 (播放-01 :ARG0 X …))` also occurred.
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
      - 报道 after 的, 旌表, 保证, 记载, 奖励, 限制 (此 限制 于 1992 年 取消), 广播 in 广播 范围;
      - **申请 as the subject of 获批** (申请 于 2001 年 获批 → `(批-01 :ARG1 (申请))`), and 计划 as the subject of 告吹.
    - **A verb with an entry used as a noun modifier is an event with its own aspect and modal triple**:
      - 救援 物资 → `(物资 :mod (救援-01 :aspect process))`;
      - 武装 成员 → `(成员 :mod (武装-01 :aspect performance))`;
      - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`;
      - 攻击 命令 → `(命令 :mod (攻击-01))`;
      - 本地 制作 条款 → `(条款 :mod (制作-01 :place (本地)))`; 自制 新闻 节目 → `(节目 :ARG1-of (自制-01 :ARG0 company))`.
      - But 守节 守孝 行为, 建造 程序, 守节 妇女 and usually 收费 电视 (`(电视 :mod (收费))`) stayed word `:mod` nodes (`(行为 :mod (and (守节) (守孝)))`).
    - A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.
  - Light verb 进行 + an event noun → the noun is the predicate (并未 … 进行 关怀 → `(关怀-01 :polarity - :mod (并未) …)`; 再度 进行 改革 → `(改革-01 :mod (再度))`). 做出 决定 → `(决定-01 …)`. In the HK gold, 作 and 作出 stayed verbs: 作 弹性 工作 安排 → `(作-01 :ARG1 (安排-01 …))`.
  - **有 + verb (亦 有 自制 节目) → the verb is the head.** Do not write have-91.
  - Progressive 正/正在 → no node; `:aspect activity`.
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01 …). Idioms used as attributes → `:mod`.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01.
- **开始/继续 + verb → the verb is the head and the aspectual verb hangs under it**: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))`. The TV-station gold instead wrote `(继续-01 :ARG1 (限于-02 …))` and `(开始-01 :ARG0 X :ARG1 (播放-01 …))`; both forms are accepted.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`. 有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`. 上报 礼部 奏请 旌表 → `(上报-01 :ARG2 礼部 :purpose (奏请-00 :ARG1 (旌表)))`.
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument` (以 卫星 技术 引入 → `:instrument (技术 :mod (卫星))`).
  - 发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`. 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - 面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`.
  - "X 是 … Y ， 致力 于 Z" → `(and (identity-91 …) (致力于-01 :ARG0 X …))`.
  - A purpose 以 … at the end of the sentence attaches to the main verb: 计划 将 X 售予 Y ， 以 集中 发展 Z → `(计划-01 … :purpose (发展-05 :ARG1 Z :manner (集中)))`, not on 售.
  - A noun "used for / tool of" an event: 用于 表扬 … 的 奖励 → `(奖励 :purpose (表扬-01 …))`; 炫耀 地位 的 工具 → `(工具 :instrument-of (炫耀-01 …))`.
- **以 + a language, a signal, a channel or a TV system → `:medium`** (以 普通话 广播, 以 同一 讯号 播放, 以 粤语 … 等 语言 服务, 在 宽带 电视 系统 播放). Never `:manner` or `:instrument` for these. Choices joined by 、/和 (以 有线 电视 、 宽带 电视 和 卫星 电视 接收) → `or`.
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站). A company name includes 游戏/集团/有限 公司. A named war or operation → `(war :name "1027" "行动")`.
  - An abbreviation in brackets goes into the same name: 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`. In the Gaza gold, 简称 UNRWA → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - Quotation marks are not ops. Book-title marks 《 》 are kept as ops in the tabloid newspaper text, in news, in game titles and in TV programme titles (`:op1 "《" :op2 "都市" :op3 "有约" :op4 "》"`). Drop them elsewhere.
  - 以 「 X 」 的 名义 → `:mod (名义 :name (name :op1 (x-word) …))`. Not identity-91 and not a broadcast-program.
  - A title after a surname is part of the name (三井 镇长).
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局). But:
    - a country + its army splits: 以色列 国防军 → `(armed-organization :name (name :op1 "国防军") :possessor-of (country "以色列"))`;
    - a region + a TV station splits: 中国 中央 电视台 → `(company "中央" "电视台" :place (country "中国"))`; 台湾 TVBS → `(company "TVBS" :place (country-region "台湾"))`.
  - A city + a street splits: 温哥华 市甘比街 → `(road "甘比街" :place (city "温哥华" "市"))`. 列治文 时代坊 → `(building "时代坊" :place (city "列治文"))`.
  - **Places inside places: the smaller place is the parent.** The link to the larger place has three forms in the golds:
    - `:part` (`(各区 :part (city "香港"))`, `(city "代尔拜莱赫" :part (中部 :part (local-region "加沙" "地带")))`);
    - `:part-of` (`(city "列治文" :part-of (local-region "大" "温哥华" "地区" :part-of (province "卑诗省")))`);
    - `:place` (`(city "温哥华" :place (country-region "加西"))`).
    - Never make the larger place the parent. Writing a run of place tokens as one name is also accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`. 林氏 贞孝坊 → `(贞孝坊 :mod (individual-person "林氏"))`.
- **Entity types:**
  - Languages (普通话, 粤语, 中文, 韩语) → language. Companies and TV stations → company. Channels and programs → broadcast-program. Shows, series, episodes and tours → show.
  - News media → newspaper. Facebook/Twitter → cultural-artifact. 维基百科 → organization. 天文台 → `(organization :name "天文台")`.
  - 联合国 agencies and international NGOs → international-organization. Universities → university. 美术馆 → museum. A shopping mall → building.
  - 梵蒂冈 → country. 天主教 → religious-organization. 台湾, 中国 大陆, 加东/加西 → country-region. 加沙 → local-region. 欧洲 → continent.
  - Armed forces → military or armed-organization. 纳粹 → political-party. Named earthquake → earthquake. Elections, exams and named operations → event.
  - Government bodies (国会, 铸币局, 气象署, 港府, 礼部, CRTC, 官方 in the archway gold) → government-organization. A plain 当局, 政府, 教育局 usually stays a word node.
  - X 籍 (party membership) → `(political-party …)` as a modifier. 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality "澳大利亚"))`.
- **Persons, roles, pronouns:**
  - An office: `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. -91 (and have-rel-role-91 in the archway gold) is also accepted. 教宗 → `:ARG3 (教宗)` with no ARG2. 该台 的 最大 股东 → `(股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod (该))) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最)))`.
  - Kinship → `have-rel-role-92 :ARG2 Y :ARG3 (妻子)` (章小蕙 之父 → `:ARG3 (父)`). 姊妹台 → `(identity-91 :ARG2 (姊妹台 :possessor other-station))`. Professional apposition → `have-role-91 :ARG3`; other appositions → identity-91. 守节 寡妇 廖黄氏 → `(person "廖黄氏" :mod (寡妇 :mod (守节)))` also occurred.
  - **"X 的 自制 新闻 节目 《 Y 》" → the named entity is the head**: `(show "晚间" "新闻" :ARG1-of (identity-91 :ARG2 (节目 …)))`, and later mentions refer to the show.
  - X 旗下 的 公司 → `(company :mod (旗下) :possessor X)`.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`. 他们 → plural. 我们 → 1st plural. 咱/咱们 → `:refer-person incl`.
    - Non-human 它/此/这/之 → thing, or the clause variable. A pronoun whose referent is in the same sentence is that referent's variable.
  - An omitted subject → no node. 两人 → `(人 :quant 2)`. X 等 人 → `:example (and X (等))`. "X 之一" → include-91.
  - "遇难者 中 1 人 为 A ， 1 人 来自 B …" → `(include-91 :ARG1 (and (person :quant 1 …) …) :ARG2 (遇难者))`.
  - An indefinite 多少/什么/任何 that is not a question stays a word node. `umr-unknown` only in real questions.
  - Agent nouns: keep single tokens whole (工作者, 考生, 网民, 幸存者, 遇难者). Split two-token phrases (同性恋 者 → `(者 :mod (同性恋))`). 工作 人员 → `(人员 :ARG0-of (工作-01))`.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 每队, 时装周, 坏事, 首款, 邻国, 剧中, 俯视图, 陋习, 省内, 旧址.
  - Subject-field modifiers → `:mod`. Subject matter (庆典 活动, 有关 X 的 记载 → `(记载 :topic X)`) → `:topic`. 历史 of X / 温哥华 的 世界 电视 → `:mod` also occurred.
  - Stative adjectives with an entry are events: 奇怪-01, 严重-01, 大-01, 著名-01, 众多-01, 异常-01, 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01, 有限-01. Words with no entry as predicates → have-mod-91.
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 有名, 显赫, 富有).
  - **Degree words: write the word as a node.** 非常 看重 → `:degree (非常)`; 极为 普遍 → `(普遍-01 :degree (极为))`; 很 低 → `:mod (很)`. Do not write `:degree intensifier/downtoner`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`; 最 早 的 记载 → `(记载 :mod (早 :degree (最)))` also occurred.
  - 超过/不到 + a quantity: `(超过-01 :ARG1 (temporal-quantity …))`; `:mod (超过)` also occurred. 至少/总共 N → `:mod (至少)`.
  - 本地 节目 → `(节目 :place (本地))`. 主要 → `:mod (主要)`.
  - 节目 长度 为 一 小时 → `(identity-91 :ARG1 (长度 :duration-of (节目)) :ARG2 (temporal-quantity …) :temporal (工作日))`. The time word goes on the identity-91, not on 长度.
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
  - **因此 / 有见于 / 见 X → `have-reason-91`**: ARG1 the result clause(s), ARG2 the reason clause(s).
    - A ， 并 B ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 …) :ARG2 (and A B))`. Never write `:reason (thing)` when the cause is in the same sentence.
    - Use `:reason (thing)` only when the cause is in the previous sentence.
  - **but-91: the clause after 但/然而/不过/还是 is `:ARG2`.**
    - A sentence-initial 不过/但/然而 → `(but-91 :ARG2 whole-sentence)`, with no ARG1.
    - **"A ， 但 B" inside one sentence → `(but-91 :ARG1 A :ARG2 B)` as the root.** Never `(and A (but-91 :ARG2 B))`; run 1 did this twice. 虽然 X ，但 Y → the same; :op1/:op2 also occurred.
    - 即使 X ， (还是) Y → `(but-91 :ARG1 X :ARG2 Y)`.
  - 尽管 X (after the main clause) → `(have-concession-91 :ARG1 main :ARG2 X)` or `:concession X`.
  - **Parallel clauses with 而 / 则 / 而 … 则 → `and`.** This holds even when the clauses describe different things (原属 A 的 牌照 改组 为 X ， 而 原属 B 的 … 则 改组 为 Y; 工作日 … 一 小时 ， 周末 则 为 半小时; 韩语 节目 … ， 越南语 节目 则 …).
    - Do not use `contrast-91` for these; the runs did, the gold did not.
    - The archway gold wrote `and-contrast` for "一般 为 X ， 少数 则 为 Y".
    - A general clause followed by its specifics (两台 随后 亦 进行 改组 ： A ， 而 B) → a flat `and` of the general event and each specific.
    - Drop 则/却. 而是/而非 → `and-but`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`.
  - Purpose 为/为了/以/用以 X → `:purpose`.
  - **除了 X 外 ， Y → `(subtract-91 :ARG1 Y :ARG2 X)` as the root.** Not a `:subtraction` role on Y.
  - **例如/如 at the start of a sentence → `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)`.** The archway gold had ARG1 implicit-predicate, coreferent with the previous sentence's event; earlier golds left out ARG1.
  - …，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))`, `(whole :example …)` or `(whole :ARG0-of (包括-01 :ARG1 (and A B …)))` (TV-station gold). A sentence-initial "其他 有名 的 X 包括 A 和 B" kept 包括-01 inside have-example-91.
    - X 等 Y → `(Y :example X)`. Inside an identity: 为 “钦旌节孝” 等 → `:ARG2 (have-example-91 :ARG1 subject :ARG2 (钦旌节孝))`. 以 A、B 和 C 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and A B C (等))))`.
  - 此外/另外/同时 at the start of a sentence → usually dropped.
  - `consecutive` only for plot and incident narration and explicit procedures (查访 后 报告 ， 然后 上报). In encyclopedia and history text, a chain of events with 并/再/随后/遂 (申请 … ， 并于 … 获批 ， 再 于 … 启播) → `and`; the runs wrote consecutive and the gold did not.
  - Between nouns: 和/及/、 → `and`; 或 → `or`.
  - "A 和 B 的 Y" with different owners (中央 电视台 和 TVBS 的 新闻节目) → `(and (Y :possessor A) (Y :possessor B))`.
- **Adverbs:**
  - Usually drop 并, 则, 就, 便, 终于.
  - **Keep these as `:mod (word)`**: 亦, 也, 遂, 都, 又, 已/已经, 曾, 同样, 甚至, 却, 只/只能/只有/仅, 均, 仍然/仍, 一度, 全面, 全员, 原本, 原, 本人, 其实, 并未, 分别, 重点, and the repetition words 重新, 再次, 再度. 一直 in a negated clause (一直 未能 启播) → `:mod`.
    - 亦/也 were kept in every clause of the TV-station gold, and both runs dropped them all. 还 was kept as `:mod` in the archway gold and dropped in others.
    - Do not write `:frequency` or `:manner` for 重新/再次/再度.
  - Time words → `:temporal` (最终, 后来, 当时, 随后, 后续, 近期, 事先, 过去, 立刻, 最后, 不久, 同时).
  - Manner words → `:manner` (亲自, 亲, 公开, 逐步, 逐渐, 直接, 及时, 适度, 强制, 一并, 正面, 稳定, 精确, 清楚, 大肆, 轮流).
  - Frequency words (经常, 通常, 每天, 多次) → `:frequency` (`:mod` also occurred).
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)`. With an event noun or an abstract thing → drop the 中/上 (在 牌照 上 加入 → `:ARG2 (牌照)`; 于 听证会 上 → `:place (听证会)`). 牌坊 上 → `:place (牌坊 :direction (上))` also occurred.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A part of a place or object → `(part :part whole)`, e.g. `(港口 :part (北部 :part (加沙)))`. 车队 的 7 名 工作者 → `(工作者 :part (车队))`.
  - X 被 Y 的 位置 → `(位置 :place-of (Y-event …))`.
  - Moving to a place → `:goal`. 从 X 迁至 Y → `(迁至-01 :ARG1 … :ARG2 Y :source X)`. 联同 X 迁至 → `:companion X`. 从 海外 购入 → `:place (海外)`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是 → identity-91 with `:polarity -`.
    - "A 为 B 的 一种 ， 是 C" (two predications on one subject) → identity-91 nested: `(identity-91 :ARG1 (identity-91 :ARG1 A :ARG2 B) :ARG2 C)`; `and` is the fallback.
    - "X 设有 两条 频道 ， 分别 是 A 和 B" → `(频道 :ARG1-of (identity-91 :ARG2 (and A B)))` inside the 设有 clause.
    - "X 是 由 A 设计 的 Y" → the verb is the root.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)`.
  - **有/拥有 with an owner → have-91 (`(have-91 :ARG0 军队 :ARG1 (and 盟友 资源))`), never exist-91, 有-03 or 拥有-01.** But 有 + verb → the verb (see the light verbs).
  - exist-91 for:
    - a place with something in it: 台金 地区 内 有 至少 10 座 X; 湖南省 至少 有 1 座;
    - "A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`.
  - 有 学校/有 学生/有 学者 (some) → `(学校 :quant (有))` or no node, with no have/exist node.
  - Passive 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)`. 获 X 批准/发放 → the agent goes on that verb.
- **Quantities:** `:quant` and `:unit` go on the counted noun. 7 名 工作者 → `(工作者 :quant 7 :unit (名))`; 10 座 牌坊 → `(牌坊 :quant 10 :unit (座))`; 约 100 公吨 粮食 → `(粮食 :quant (约 :op1 100) :unit (公吨))`; 925 万 加元 → `(monetary-quantity :quant 9250000 :unit (加元))`.
  - 约 N → `(约 :op1 N)`; N 以上 → `(以上 :op1 N)`.
  - Distances → distance-quantity. Earthquake magnitudes → seismic-quantity. Percentages → percentage-entity. Temperatures → temperature-quantity.
  - 部分/许多/所有/各/大部分/一些 → `:mod` or `:quant` (小 部分 → `:quant (部分 :mod (小))`).
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`.
  - 让/使/令 + person + verb → `(让-02/令-01 :ARG0 :ARG1 person :ARG2 verb)`.
  - Negation 不/未/没/无需 → `:polarity -`.
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`; 身亡-01 / 不治身亡-01 / 惨死-01 take `:ARG0`.
- **Demonstratives and possession:**
  - 此/这/该/这种/这场/这次 X → `(X :mod (word))`. 这座 牌坊 → `(牌坊 :mod (这) :unit (座))`.
  - X 的 Y → `(Y :possessor-of X)`. This inverted form is in four golds. `(Y :possessor X)` occurred in older golds and throughout the TV-station gold.
  - Members → `:part`. Body parts → `:part-of`. A station's channels → `(频道 :part-of station)` or `:possessor`.
- **Aspect:** never use `achievement`.
  - A single completed event, including a purpose or a historical event (表扬, 兴建, 执政 in history, 设 总部/分部 when founded) → `performance`.
  - Ongoing → `activity`.
  - States, identity, have-91/exist-91, 须-01, 认为, 见, holding a post, 掌控 (a procedure) → `state`.
    - Scene descriptions with 着/著, 降 暴雨, 维持, 被 困, 限于 and statements of results are also `state`.
  - Customary acts, policies, rules and regular broadcasting (播放 节目, 广播, 回放, 轮流 担任) → `habitual`.
  - Attempts and plans (计划) → `endeavor`. Unfinished movement → `endeavor`.
  - 水浸, 倾泻, 增加, and the planned content of 计划 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`. An era word node does not need one.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :overlap X)` or `(date :contained X)`.
  - Generic or permanent states → `(present-reference :overlap X)` or `(document-creation-time :overlap X)`. States still true now → `(document-creation-time :overlap X)`.
  - **Encyclopedia and history text: give almost every event its own triple with document-creation-time** (`:before` for past events, `:overlap` for present states). Add only a few intra-sentence links (X 后 Y, a purpose). Do not chain every event of the sentence with `:overlap`; the runs did, the gold did not.
    - A sentence with no date may be linked to the main event of the previous sentence (`(s14 计划 :overlap s15 计划)`).
  - News: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it. Plot summaries and incident narration: chain the main events of successive sentences.
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`;
    - a `:temporal` event → `(X :contained main)`;
    - a purpose → `(main :overlap sub)`, or `(main :after sub)`;
    - reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 7. The current notes already hold what you wrote from the earlier parts.

## Practice document 13 (zh-t0005)

The document, one sentence per line: the sentence number, a tab, its words.

1	于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， 1970 年 考入 中国 人民 解放军 军乐团 。
2	1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 。
3	他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院 颁发 的 政府 特殊 津贴 。
4	于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。
5	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 建议 人 。
6	于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。
7	在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐器 演奏 出 语录歌 和 样板戏 片段 。
8	幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。
9	1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。
10	虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。
11	1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。
12	于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。
13	后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。
14	考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。
15	在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。
16	进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。
17	由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的 时间 偷偷 练习 单簧管 ， 学习 视唱 练耳 和 音乐 理论 。
18	凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。
19	在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。
20	于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任 中国 人民 解放军 军乐团 团长 ， 至 2010 年 7 月 不再 担任 。
21	2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。
22	翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。
23	2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 全国 各地 的 部队 、 学校 、 机关 、 厂矿 演出 ， 受到 热烈 欢迎 。
24	他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国际 管乐 大赛 评委 ， 2010 年 被 教育部 聘为 全国 艺术 教育 委员会 常委 。
25	此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 管乐 节 、 中国 青岛 青少年 管乐 夏令营 等 大型 活动 ， 并 担任 艺术 总监 。
26	于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。
27	自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。
28	他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； 在 婚丧 、 商业 活动 中 播放 国歌 。
29	还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。
30	而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。
31	2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 中 引用 的 一个 国歌 曲谱 版本 有 几十处 错误 的 新闻 ， 并 表示 “ 这些 现象 都 太 不 应该 了 ” 。
32	他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。
33	为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 国歌 。
34	他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。
35	2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌 法 》 。
36	在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩 ” 。
37	另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。
38	于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。
39	2011 年 被 解放军 总 政治部 授予 “ 德艺双馨 的 名师 名家 ” 。
40	1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， 适度 严谨 ， 柔中 有 刚 ， 刚中 有 柔 ， 他 的 指挥棒 运行 的 点 和 线 之间 闪烁着 生命 的 活力 与 光彩 ” ， 被 乐评界 誉为 国内 “ 最具 人气 和 影响力 的 军旅 指挥家 ” 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i1 / identity-91
        :ARG1 (s1y / individual-person
            :name (s1n1 / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1n2 / name :op1 "日照")
                :part-of (s1p / province
                    :name (s1n3 / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1y
        :ARG2 (s1z / 指挥家
            :mod (s1j / 军旅)
            :place (s1k / country
                :name (s1n4 / name :op1 "中华" :op2 "人民" :op3 "共和国")))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1y
        :ARG2 (s1q / 指挥
            :mod (s1g / 国家)
            :mod (s1m / 一级))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1y
        :ARG2 (s1w / 军衔
            :mod (s1x / 少将)
            :mod (s1l / 陆军))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1y
        :ARG1 (s1u / and
            :op1 (s1u1 / university
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1e / 考入-01
        :ARG0 s1y
        :ARG1 (s1o / armed-organization
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG0 (s2i / implicit-argument)
        :ARG1 (s2p / and
            :op1 (s2p1 / 演奏员
                :ARG3-of (s2h / have-org-role-92
                    :ARG2 (s2o / armed-organization
                        :name (s2n1 / name :op1 "解放军" :op2 "军乐团"))
                    :aspect state))
            :op2 (s2p2 / 指挥
                :ARG3-of s2h)
            :op3 (s2p3 / 队长
                :mod (s2m / 乐队)
                :ARG3-of s2h)
            :op4 (s2p4 / 团长
                :mod (s2f / 副)
                :ARG3-of s2h)
            :op5 (s2p5 / 团长
                :ARG3-of s2h))
        :duration (s2b / 间
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2x / 现任-01
        :ARG0 s2i
        :ARG1 (s2t / 总监
            :mod (s2u / 音乐)
            :ARG3-of (s2h2 / have-org-role-92
                :ARG2 s2o
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h1 / have-org-role-92
        :ARG1 (s3y / individual-person :refer-person 3rd :refer-number singular)
        :ARG2 (s3g1 / political-organization
            :name (s3n1 / name :op1 "全国" :op2 "政协")
            :ord (s3e / and
                :op1 (s3e1 / ordinal-entity :value 11 :unit (s3u1 / 届))
                :op2 (s3e2 / ordinal-entity :value 12 :unit (s3u2 / 届))))
        :ARG3 (s3t1 / 委员)
        :aspect state)
    :op2 (s3h2 / have-org-role-92
        :ARG1 s3y
        :ARG2 (s3g2 / organization
            :name (s3n2 / name :op1 "全国" :op2 "文联"))
        :ARG3 (s3t2 / 委员)
        :aspect state)
    :op3 (s3h3 / have-org-role-92
        :ARG1 s3y
        :ARG2 (s3g3 / organization
            :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))
        :ARG3 (s3t3 / 主席)
        :aspect state)
    :op4 (s3h4 / have-org-role-92
        :ARG1 s3y
        :ARG2 (s3g4 / organization
            :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))
        :ARG3 (s3t4 / 理事)
        :aspect state)
    :op5 (s3x / 享受-01
        :ARG0 s3y
        :ARG1 (s3j / 津贴
            :mod (s3k / 政府)
            :mod (s3l / 特殊)
            :ARG1-of (s3v / 颁发-01
                :ARG0 (s3q / government-organization
                    :name (s3n5 / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4k / 知名-01
    :ARG0 (s4y / individual-person
        :name (s4n / name :op1 "于海"))
    :reason (s4d / 担任-01
        :ARG0 s4y
        :ARG1 (s4z / 指挥
            :topic (s4e / 演奏-01
                :ARG1 (s4g / 国歌)
                :aspect performance))
        :place (s4h / 活动
            :topic (s4q / 庆典)
            :mod (s4m / 重大)
            :mod (s4c / 国家))
        :frequency (s4f / 多次)
        :mod (s4x / 曾)
        :aspect performance)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5y / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s5p / 提案
            :topic (s5l / 立法-01
                :affectee (s5g / 国歌)
                :aspect process))
        :place (s5m / 会议
            :mod (s5o / political-organization
                :name (s5n / name :op1 "全国" :op2 "政协")))
        :temporal (s5h / 后
            :op1 (s5e / 当选-01
                :ARG0 s5y
                :ARG1 (s5w / 委员
                    :ARG3-of (s5r / have-org-role-92
                        :ARG2 s5o
                        :aspect state))
                :temporal (s5d / date-entity :year 2008)
                :aspect performance))
        :duration (s5q / temporal-quantity :quant 10 :unit (s5u / 年))
        :manner (s5c / 连续)
        :aspect habitual)
    :op2 (s5b / 成为-01
        :ARG1 s5y
        :ARG2 (s5v / 人
            :mod (s5z / 主要)
            :ARG0-of (s5j / 建议-01
                :ARG1 (s5k / 立法-01
                    :affectee (s5g2 / 国歌)
                    :aspect process)
                :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG0 (s6y / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6n2 / name :op1 "日照")
            :part-of (s6p / province
                :name (s6n3 / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6y
        :place (s6h / city
            :name (s6n4 / name :op1 "高密"))
        :aspect performance)
    :op3 (s6x / 喜欢-01
        :ARG0 s6y
        :ARG1 (s6w / 文艺)
        :temporal (s6t / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 参加-01
        :ARG0 (s7y / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s7w / 宣传队
            :mod (s7x / 学校))
        :temporal (s7b / between
            :op1 (s7b1 / 三)
            :op2 (s7b2 / 四年级
                :mod (s7b3 / 小学)))
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG0 s7y
        :ARG1 (s7z / 自学-01
            :ARG0 s7y
            :ARG1 (s7q / 乐器
                :mod (s7r / 民族)
                :example (s7e / and
                    :op1 (s7e1 / 竹笛)
                    :op2 (s7e2 / 口琴)
                    :op3 (s7e3 / 二胡)
                    :op4 (s7e4 / 等)))
            :aspect process)
        :aspect performance)
    :op3 (s7p / 演奏-01
        :ARG0 s7y
        :ARG1 (s7g / and
            :op1 (s7g1 / 语录歌)
            :op2 (s7g2 / 片段
                :mod (s7g3 / 样板戏)))
        :instrument (s7i / 乐器
            :quant (s7j / 一些))
        :temporal (s7t / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8f / 为主-01
        :ARG0 (s8b / and
            :op1 (s8c / 学习-01
                :ARG0 (s8y / individual-person :refer-person 3rd :refer-number singular)
                :ARG1 (s8m / 音乐)
                :aspect state)
            :op2 (s8d / 了解-02
                :ARG0 s8y
                :ARG1 s8m
                :aspect state))
        :ARG1 (s8e / 摸索-02
            :ARG0 s8y
            :aspect activity)
        :temporal (s8t / 幼年)
        :aspect state)
    :op2 (s8g / 尽显-00
        :ARG0 (s8h / 天赋
            :mod (s8i / 音乐)
            :possessor s8y)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 虚报-01
        :ARG0 (s9y / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9q / temporal-quantity :quant 13 :unit (s9u / 岁)))
        :ARG1 (s9c / 年龄)
        :temporal (s9t / 底
            :part-of (s9d / date-entity :year 1968))
        :aspect performance)
    :op2 (s9e / 报名-01
        :ARG0 s9y
        :purpose (s9f / 参加-01
            :ARG0 s9y
            :ARG1 (s9g / 工程兵)
            :aspect process)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10t / 通过-01
        :ARG0 (s10y / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s10e / and
            :op1 (s10e1 / 体检)
            :op2 (s10e2 / 政审))
        :quant (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 s10y
        :polarity -
        :reason (s10m / 满-02
            :ARG0 s10y
            :ARG1 (s10r / 要求
                :mod (s10a / 年龄))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11t / 到-01
        :ARG0 (s11o / armed-organization
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n2 / name :op1 "山东"))
        :purpose (s11z / 招生-01
            :ARG0 s11o
            :aspect process)
        :temporal (s11d / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n3 / name :op1 "高密")
            :mod (s11m / 整个))
        :ARG2 (s11q / 名额 :quant 8 :unit (s11u / 个))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12r / have-reason-91
        :ARG1 (s12i / 入选-01
            :ARG1 (s12y / individual-person
                :name (s12n / name :op1 "于海"))
            :polarity -
            :aspect performance)
        :ARG2 (s12e / exist-91
            :ARG1 (s12f / 肺部
                :part-of s12y)
            :ARG2 (s12g / 钙化点)
            :reason (s12k / 咳嗽-01
                :ARG0 s12y
                :aspect activity)
            :aspect state))
    :ARG2 (s12j / 接到-01
        :ARG0 s12y
        :ARG1 (s12t / 通知
            :topic (s12l / 让-02
                :ARG1 s12y
                :ARG2 (s12m / 体检-00
                    :ARG0 s12y
                    :frequency (s12z / 再次)
                    :aspect process)
                :aspect state))
        :reason (s12v / 空缺-00
            :ARG1 (s12q / 名额 :quant 1 :unit (s12u / 个)
                :place (s12c / county
                    :name (s12n2 / name :op1 "临县")))
            :aspect state)
        :temporal (s12h / 后
            :op1 (s12d / temporal-quantity :quant (s12x / 数) :unit (s12w / 天)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 通过-01
        :ARG0 (s13y / individual-person :refer-person 3rd :refer-number singular
            :ARG0-of (s13m / 满-02
                :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
                :polarity -
                :temporal (s13d / 当时)
                :aspect state))
        :ARG1 (s13e / 体检)
        :manner (s13s / 顺利)
        :temporal (s13h / 后来)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13y
        :ARG1 (s13o / armed-organization
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :ARG0-of (s13c / 成功-01
            :aspect state)
        :reason (s13r / and
            :op1 (s13r1 / 努力
                :possessor s13y)
            :op2 (s13r2 / 天赋
                :possessor s13y))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14k / 开始-01
    :ARG0 (s14y / individual-person
        :name (s14n / name :op1 "于海"))
    :ARG1 (s14l / 学习-01
        :ARG0 s14y
        :ARG1 (s14m / 音乐)
        :manner (s14z / 正式)
        :aspect process)
    :temporal (s14t / 之后
        :op1 (s14e / 考入-01
            :ARG0 s14y
            :ARG1 (s14o / armed-organization
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :ARG0 (s15y / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s15x / 乐器
        :mod (s15w / 西洋))
    :polarity -
    :temporal (s15t / 之前
        :op1 (s15l / 离开-01
            :ARG0 s15y
            :ARG1 (s15h / 家乡)
            :aspect performance))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16y / individual-person :refer-person 3rd :refer-number singular)
    :ARG2 (s16c / 吹奏-00
        :ARG0 s16y
        :ARG1 (s16d / 单簧管)
        :aspect process)
    :temporal (s16h / 后
        :op1 (s16j / 进入-01
            :ARG0 s16y
            :ARG1 (s16o / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / have-91
        :ARG1 (s17x / 学员
            :part (s17o / armed-organization
                :name (s17n / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17t / 时间
            :mod (s17z / 专业)
            :purpose (s17s / 学习-01
                :aspect process)
            :ARG0-of (s17u / 不足-01
                :ARG2 (s17q / temporal-quantity :quant 1 :unit (s17w / 小时))
                :aspect state))
        :frequency (s17f / 每天)
        :reason (s17c / 处于-01
            :ARG0 s17o
            :ARG1 (s17e / 时期
                :temporal-of (s17v / event
                    :name (s17n2 / name :op1 "文化" :op2 "大革命")))
            :temporal (s17d / 当年)
            :aspect state)
        :aspect state)
    :ARG2 (s17a / and
        :op1 (s17l / 利用-01
            :ARG0 (s17y / individual-person :refer-person 3rd :refer-number singular)
            :ARG1 (s17m / 时间
                :ARG1-of (s17r / 休息-01
                    :ARG0 (s17p / 别人)
                    :aspect activity))
            :purpose (s17i / 练习-01
                :ARG0 s17y
                :ARG1 (s17k / 单簧管)
                :manner (s17g / 偷偷)
                :aspect activity)
            :aspect performance)
        :op2 (s17j / 学习-01
            :ARG0 s17y
            :ARG1 (s17aa / and
                :op1 (s17ab / 练耳
                    :mod (s17ac / 视唱))
                :op2 (s17ad / 理论
                    :mod (s17ae / 音乐)))
            :aspect activity)))

# ::snt 18
# sentence level graph:
(s18g / 掌握-01
    :ARG0 (s18y / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s18h / 要领
        :mod (s18i / 乐器
            :mod (s18j / 西洋)))
    :reason (s18a / and
        :op1 (s18b / 勤奋)
        :op2 (s18c / 悟性))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19t / 脱颖而出-01
        :ARG0 (s19y / individual-person
            :name (s19n / name :op1 "于海"))
        :ARG1 (s19k / 考核
            :temporal (s19z / 之后))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19y
        :ARG1 (s19p / 阶段
            :mod (s19q / 正规)
            :mod (s19r / 紧张)
            :mod (s19s / 院校)
            :topic (s19u / 学习-01
                :aspect process))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20r / 任-01
        :ARG0 (s20y / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20p / and
            :op1 (s20p1 / 演奏员
                :ARG3-of (s20h / have-org-role-92
                    :ARG2 (s20o / armed-organization
                        :name (s20n2 / name :op1 "解放军" :op2 "军乐团"))
                    :aspect state))
            :op2 (s20p2 / 指挥
                :ARG3-of s20h)
            :op3 (s20p3 / 队长
                :mod (s20m / 乐队)
                :ARG3-of s20h)
            :op4 (s20p4 / 团长
                :mod (s20f / 副)
                :ARG3-of s20h))
        :temporal (s20b / between
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :mod (s20x / 先后)
        :aspect state)
    :op2 (s20e / 出任-01
        :ARG0 s20y
        :ARG1 (s20t / 团长
            :ARG3-of (s20h2 / have-org-role-92
                :ARG2 (s20o2 / armed-organization
                    :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
                :aspect state))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect state)
    :op3 (s20g / 不再-01
        :ARG0 (s20q / 担任-01
            :ARG0 s20y
            :ARG1 s20t
            :aspect state)
        :temporal (s20d4 / date-entity :year 2010 :month 7)
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21z / 自办-01
        :ARG0 (s21i / implicit-argument)
        :ARG1 (s21o / organization
            :name (s21n / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21i
        :ARG2 (s21p / 主席
            :mod (s21q / 首任))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22j / 举办-01
    :ARG0 (s22i / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22t / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23b / 放到-01
        :ARG0 (s23y / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s23c / 精力
            :quant (s23q / 更多))
        :ARG2 (s23d / and
            :op1 (s23e / 推广-01
                :ARG1 (s23g / 管乐))
            :op2 (s23f / 普及-01
                :ARG1 s23g))
        :temporal (s23h / 后
            :op1 (s23dd / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23i / 举办-01
        :ARG0 s23y
        :ARG1 (s23j / 讲座
            :topic (s23k / 音乐)
            :topic (s23l / 普及-01
                :aspect process))
        :place (s23m / 高校
            :mod (s23n / 各大))
        :mod (s23o / 先后)
        :aspect habitual)
    :op3 (s23p / 带队-01
        :ARG0 s23y
        :frequency (s23r / 经常)
        :purpose (s23s / 演出-01
            :ARG0 s23y
            :place (s23t / and
                :op1 (s23t1 / 部队)
                :op2 (s23t2 / 学校)
                :op3 (s23t3 / 机关)
                :op4 (s23t4 / 厂矿)
                :mod (s23u / 各地
                    :mod (s23v / 全国)))
            :aspect habitual)
        :aspect habitual)
    :op4 (s23w / 欢迎-01
        :ARG1 s23y
        :manner (s23x / 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 担任-01
        :ARG0 (s24y / individual-person :refer-person 3rd :refer-number singular)
        :ARG1 (s24c / and
            :op1 (s24d / 执委
                :topic (s24e / 评审
                    :mod (s24f / 资格)
                    :topic (s24g / 系列
                        :mod (s24h / 艺术)
                        :part-of (s24i / armed-organization
                            :name (s24n / name :op1 "解放军"))
                        :ARG1-of (s24j / identity-91
                            :ARG2 (s24k / 专业
                                :mod (s24l / 音乐))
                            :aspect state))))
            :op2 (s24m / 主任
                :mod (s24o / 副)))
        :aspect state)
    :op2 (s24p / 担任-01
        :ARG0 s24y
        :ARG1 (s24q / 评委
            :topic (s24r / 比赛
                :mod (s24s / 音乐)
                :mod (s24t / 全国性)
                :quant (s24u / 许多)))
        :aspect state)
    :op3 (s24v / 赴-01
        :ARG0 s24y
        :ARG1 (s24w / 国外)
        :frequency (s24x / 多次)
        :purpose (s24z / 担任-01
            :ARG0 s24y
            :ARG1 (s24aa / 评委
                :topic (s24ab / 大赛
                    :mod (s24ac / 国际)
                    :topic (s24ad / 管乐)))
            :aspect state)
        :aspect performance)
    :op4 (s24ae / 聘-01
        :ARG0 (s24af / 教育部)
        :ARG1 s24y
        :ARG2 (s24ag / 常委
            :ARG3-of (s24ah / have-org-role-92
                :ARG2 (s24ai / organization
                    :name (s24n2 / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))
                :aspect state))
        :temporal (s24aj / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / have-org-role-92
        :ARG1 (s25y / individual-person
            :name (s25n / name :op1 "于海"))
        :ARG2 (s25c / 大学
            :quant (s25q / 十余)
            :unit (s25u / 所)
            :example (s25e / and
                :op1 (s25e1 / university
                    :name (s25n1 / name :op1 "北京" :op2 "大学"))
                :op2 (s25e2 / university
                    :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                :op3 (s25e3 / university
                    :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                :op4 (s25e4 / 等)))
        :ARG3 (s25d / 教授
            :mod (s25f / 兼职))
        :aspect state)
    :op2 (s25g / 策划-01
        :ARG0 s25y
        :ARG1 (s25h / 活动
            :mod (s25i / 大型)
            :example (s25j / and
                :op1 (s25j1 / festival
                    :name (s25m1 / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                :op2 (s25j2 / festival
                    :name (s25m2 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                :op3 (s25j3 / festival
                    :name (s25m3 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
                :op4 (s25j4 / 等)))
        :aspect performance)
    :op3 (s25k / 担任-01
        :ARG0 s25y
        :ARG1 (s25l / 总监
            :mod (s25o / 艺术))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / consecutive
    :op1 (s26b / 当选-01
        :ARG0 (s26y / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26c / 委员
            :ARG3-of (s26d / have-org-role-92
                :ARG2 (s26e / political-organization
                    :name (s26n2 / name :op1 "全国" :op2 "政协")
                    :ord (s26f / ordinal-entity :value 11 :unit (s26g / 届)))
                :aspect state))
        :temporal (s26h / date-entity :year 2008)
        :aspect performance)
    :op2 (s26i / 进入-01
        :ARG0 s26y
        :ARG1 (s26j / 政界)
        :purpose (s26k / 参政-00
            :ARG0 s26y
            :aspect process)
        :temporal (s26l / 从此)
        :aspect performance)
    :op3 (s26m / 连任-01
        :ARG0 s26y
        :temporal (s26o / date-entity :year 2013)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27y / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s27p / 提案
        :topic (s27l / 立法-01
            :affectee (s27g / 国歌)
            :aspect process))
    :place (s27m / 会议
        :mod (s27o / political-organization
            :name (s27n / name :op1 "全国" :op2 "政协")))
    :temporal (s27h / 后
        :op1 (s27e / 当选-01
            :ARG0 s27y
            :ARG1 (s27w / 委员
                :ARG3-of (s27r / have-org-role-92
                    :ARG2 s27o
                    :aspect state))
            :temporal (s27d / date-entity :year 2008)
            :aspect performance))
    :duration (s27q / temporal-quantity :quant 10 :unit (s27u / 年))
    :manner (s27c / 连续)
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28b / 表示-01
    :ARG0 (s28y / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s28c / 出现-01
        :ARG0 (s28d / 使用-01
            :ARG1 (s28e / 国歌)
            :aspect habitual)
        :ARG1 (s28f / 乱象
            :quant (s28g / 一些)
            :example (s28h / and
                :op1 (s28i / 改变-01
                    :ARG1 (s28j / and
                        :op1 (s28k / 速度
                            :mod s28e)
                        :op2 (s28l / 情绪
                            :mod s28e))
                    :manner (s28m / 随意)
                    :aspect habitual)
                :op2 (s28n / and
                    :op1 (s28o / 嬉笑-00
                        :aspect habitual)
                    :op2 (s28p / 打闹-00
                        :aspect habitual)
                    :temporal (s28q / 演唱-01
                        :ARG1 (s28r / 国歌)
                        :aspect activity))
                :op3 (s28s / 播放-01
                    :ARG1 (s28t / 国歌)
                    :place (s28u / 活动
                        :mod (s28v / 婚丧)
                        :mod (s28w / 商业))
                    :aspect habitual)))
        :temporal (s28x / 来
            :op1 (s28z / 近年))
        :aspect performance)
    :place (s28aa / 会上)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29b / 作出-01
    :ARG0 (s29c / 人
        :quant (s29d / 一些))
    :affectee (s29m / 国歌)
    :ARG1 (s29e / 行为
        :mod (s29f / and
            :op1 (s29g / 不尊重)
            :op2 (s29h / 亵渎)
            :op3 (s29i / 侮辱))
        :example (s29j / 篡改-01
            :ARG0 s29c
            :ARG1 s29m
            :result (s29n / and
                :op1 (s29o / 歌
                    :mod (s29p / 二奶))
                :op2 (s29q / 歌
                    :mod (s29r / 炒股))
                :op3 (s29s / 等))
            :aspect performance))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 经历-01
        :ARG0 (s30c / 国歌)
        :ARG1 (s30d / 变动-01
            :ARG1 s30c
            :frequency (s30e / 几次)
            :aspect performance)
        :temporal (s30f / 历史)
        :aspect performance)
    :op2 (s30g / have-mod-91
        :ARG1 (s30h / 版本
            :mod (s30i / 乐谱))
        :ARG2 (s30j / 统一)
        :polarity -
        :aspect state)
    :op3 (s30k / exist-91
        :ARG1 (s30l / 方面
            :example (s30m / and
                :op1 (s30n / 速度
                    :mod (s30o / 唱奏))
                :op2 (s30p / 力度)
                :op3 (s30q / 等)))
        :ARG2 (s30r / 标准
            :mod (s30s / 统一))
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 看到-01
        :ARG0 (s31y / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31c / 新闻
            :ARG1-of (s31d / identity-91
                :ARG2 (s31e / 发现-01
                    :ARG0 (s31f / 音乐家
                        :mod (s31g / 老)
                        :quant 1
                        :unit (s31h / 位)
                        :age (s31i / temporal-quantity :quant 70 :unit (s31j / 多岁)))
                    :ARG1 (s31k / exist-91
                        :ARG1 (s31l / 版本
                            :mod (s31m / 曲谱
                                :mod (s31n2 / 国歌))
                            :quant 1
                            :unit (s31o / 个)
                            :ARG1-of (s31p / 引用-01
                                :place (s31q / 报道-01
                                    :ARG0 (s31r / 媒体)
                                    :aspect habitual)
                                :aspect habitual))
                        :ARG2 (s31s / 错误
                            :quant (s31t / 几十)
                            :unit (s31u / 处))
                        :aspect state)
                    :aspect performance)
                :aspect state))
        :temporal (s31v / date-entity :year 2017 :month 6)
        :temporal (s31w / 提交-01
            :ARG1 (s31x / 草案
                :mod (s31z / law
                    :name (s31na / name :op1 "《" :op2 "国歌法" :op3 "》")))
            :ARG2 (s31ab / government-organization
                :name (s31nb / name :op1 "全国" :op2 "人大" :op3 "常委会"))
            :purpose (s31ac / 初审-00
                :aspect process)
            :aspect performance)
        :aspect performance)
    :op2 (s31ad / 表示-01
        :ARG0 s31y
        :ARG1 (s31ae / 应该-01
            :ARG1 (s31af / 现象
                :mod (s31ag / 这些))
            :polarity -
            :degree intensifier
            :aspect state)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32b / 表示-01
    :ARG0 (s32y / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s32c / exist-91
        :ARG1 (s32d / 意识
            :mod (s32e / 教育)
            :mod (s32f / 国歌))
        :ARG2 (s32g / 问题)
        :temporal (s32h / 当时)
        :aspect state)
    :temporal (s32i / 发表-01
        :ARG0 s32y
        :ARG1 (s32j / 文章)
        :place (s32k / newspaper
            :name (s32n / name :op1 "中国" :op2 "艺术" :op3 "报"))
        :aspect performance)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33c / 认为-02
    :ARG0 (s33y / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33r / have-reason-91
        :ARG1 (s33b / 必须-01
            :ARG0 (s33d / 保护-01
                :ARG0 (s33e / implicit-argument)
                :ARG1 (s33g / 国歌)
                :medium (s33h / 立法-01
                    :aspect process)
                :aspect process)
            :aspect state)
        :ARG2 (s33i / and
            :op1 (s33j / identity-91
                :ARG1 s33g
                :ARG2 (s33k / and
                    :op1 (s33l / 声音
                        :mod (s33m / 国家)
                        :ord (s33o / ordinal-entity :value 1))
                    :op2 (s33p / 标志
                        :topic (s33q / 声音
                            :mod (s33s / 国家))))
                :aspect state)
            :op2 (s33t / 理应-00
                :ARG1 (s33u / 保护-01
                    :ARG0 (s33v / 法律)
                    :ARG1 s33g
                    :aspect state)
                :aspect state)))
    :reason (s33w / thing)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34h / 希望-01
    :ARG0 (s34y / individual-person :refer-person 3rd :refer-number singular)
    :ARG1 (s34f / 反映-01
        :ARG1 (s34a / and
            :op1 (s34b / 精神
                :mod (s34c / 民族))
            :op2 (s34d / 情结
                :mod (s34e / 主义
                    :mod (s34g / 爱国)))
            :op3 (s34i / 故事
                :topic (s34j / country
                    :name (s34n / name :op1 "中国")))
            :ARG1-of (s34k / 渗透-01
                :place (s34l / 国歌)
                :aspect state))
        :medium (s34m / 立法-01
            :aspect process)
        :aspect process)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35b / 表决-01
    :ARG0 (s35c / 会议
        :ord (s35d / ordinal-entity :value 3 :unit (s35e / 次))
        :mod (s35f / 全体)
        :part-of (s35g / 会议
            :ord (s35h / ordinal-entity :value 29 :unit (s35i / 次))
            :part-of (s35j / government-organization
                :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")
                :ord (s35k / ordinal-entity :value 12 :unit (s35l / 届)))))
    :ARG1 (s35m / 通过-01
        :ARG0 s35c
        :ARG1 (s35o / law
            :name (s35n2 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
        :aspect performance)
    :temporal (s35p / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36b / 写下-01
    :ARG0 (s36y / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36c / 感慨
        :ARG1-of (s36d / identity-91
            :ARG2 (s36e / and
                :op1 (s36f / exist-91
                    :ARG1 (s36g / 中
                        :op1 (s36h / 国歌))
                    :ARG2 (s36i / 故事
                        :topic (s36j / country
                            :name (s36n2 / name :op1 "中国")))
                    :aspect state)
                :op2 (s36k / exist-91
                    :ARG1 (s36l / 中
                        :op1 (s36m / 国歌))
                    :ARG2 (s36o / 精神
                        :mod (s36p / 民族))
                    :aspect state)
                :op3 (s36q / 喝彩-01
                    :ARG0 s36y
                    :ARG1 (s36r / 立法-01
                        :affectee (s36s / 国歌
                            :possessor (s36t / person :refer-person 1st :refer-number plural))
                        :manner (s36u / 终于)
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :temporal (s36v / 后
        :op1 (s36w / 宣布-01
            :ARG1 (s36x / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36z / thing)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37b / 呼吁-01
    :ARG0 (s37y / individual-person
        :name (s37n / name :op1 "于海"))
    :ARG2 (s37c / 让-02
        :ARG1 (s37d / 孩子
            :quant (s37e / 更多))
        :ARG2 (s37f / 喜欢-01
            :ARG0 s37d
            :ARG1 (s37g / 艺术
                :mod (s37h / 管乐))
            :aspect state)
        :aspect process)
    :place (s37i / 会上)
    :mod (s37j / 曾)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 评为-01
        :ARG1 (s38y / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG2 (s38c / award
            :name (s38n2 / name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年")
            :ord (s38d / ordinal-entity :value 4 :unit (s38e / 届)))
        :temporal (s38f / date-entity :year 2000)
        :aspect performance)
    :op2 (s38g / 评选-01
        :ARG0 (s38h / magazine
            :name (s38n3 / name :op1 "音乐" :op2 "周报"))
        :ARG1 s38y
        :ARG2 (s38i / 人物
            :mod (s38j / 年度)
            :topic (s38k / 音乐)
            :place (s38l / country
                :name (s38n4 / name :op1 "中国"))
            :temporal (s38m / date-entity :year 2009))
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39b / 授予-01
    :ARG0 (s39c / 政治部
        :mod (s39d / 总)
        :part (s39e / armed-organization
            :name (s39n / name :op1 "解放军")))
    :ARG1 (s39f / and
        :op1 (s39g / 名师
            :mod (s39h / 德艺双馨))
        :op2 (s39i / 名家
            :mod s39h))
    :ARG2 (s39j / implicit-argument)
    :temporal (s39k / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 评价-02
        :ARG0 (s40c / newspaper
            :name (s40n / name :op1 "解放军报")
            :ARG1-of (s40d / 出版-01
                :temporal (s40e / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40y / individual-person
            :name (s40n2 / name :op1 "于海"))
        :manner (s40f / 题
            :ARG0-of (s40g / 为-01
                :ARG1 (s40h / 指挥
                    :mod (s40i / 青年)
                    :ord (s40j / ordinal-entity :value 1)
                    :place (s40k / 军中))
                :aspect state))
        :aspect performance)
    :op2 (s40m / 称-02
        :ARG0 s40c
        :ARG1 (s40o / and
            :op1 (s40p / 朴实-01
                :ARG0 (s40q / 动作
                    :mod (s40r / 指挥))
                :aspect state)
            :op2 (s40s / 大方-01
                :ARG0 s40q
                :aspect state)
            :op3 (s40t / 适度-01
                :ARG0 s40q
                :aspect state)
            :op4 (s40u / 严谨-01
                :ARG0 s40q
                :aspect state)
            :op5 (s40v / exist-91
                :ARG1 (s40w / 柔中)
                :ARG2 (s40x / 刚)
                :aspect state)
            :op6 (s40w1 / exist-91
                :ARG1 (s40w2 / 刚中)
                :ARG2 (s40w3 / 柔)
                :aspect state)
            :op7 (s40w4 / 闪烁-00
                :ARG0 (s40w5 / and
                    :op1 (s40w6 / 活力
                        :mod (s40w7 / 生命))
                    :op2 (s40w8 / 光彩))
                :place (s40w9 / 之间
                    :op1 (s40w10 / and
                        :op1 (s40w11 / 点
                            :ARG1-of (s40w12 / 运行-01
                                :ARG0 (s40w13 / 指挥棒
                                    :possessor s40y)
                                :aspect activity))
                        :op2 (s40w14 / 线)))
                :aspect activity))
        :aspect performance)
    :op3 (s40z / 誉为-01
        :ARG0 (s40aa / 界
            :topic (s40ab / 乐评))
        :ARG1 s40y
        :ARG2 (s40ac / 指挥家
            :mod (s40ad / 军旅)
            :ARG1-of (s40ae / have-degree-91
                :ARG2 (s40af / 具-01
                    :ARG0 s40ac
                    :ARG1 (s40ag / and
                        :op1 (s40ah / 人气)
                        :op2 (s40ai / 影响力))
                    :aspect state)
                :ARG3 (s40aj / 最)
                :aspect state)
            :place (s40ak / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1e)
               (document-creation-time :before s1b)
               (document-creation-time :overlap s1i1)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s1i3)
               (document-creation-time :overlap s1i4)
               (document-creation-time :before s2b)
               (document-creation-time :before s2d1)
               (document-creation-time :before s2d2)
               (s2b :overlap s2r)
               (s2r :overlap s2h)
               (document-creation-time :overlap s2x)
               (s2x :overlap s2h2)
               (document-creation-time :overlap s3h1)
               (document-creation-time :overlap s3h2)
               (document-creation-time :overlap s3h3)
               (document-creation-time :overlap s3h4)
               (document-creation-time :overlap s3x)
               (s3x :overlap s3v)
               (document-creation-time :overlap s4k)
               (s4k :before s4d)
               (s4d :overlap s4e)
               (document-creation-time :before s5t)
               (s5t :before s5e)
               (document-creation-time :before s5d)
               (s5d :overlap s5e)
               (s5e :overlap s5r)
               (s5t :overlap s5l)
               (s5t :overlap s5b)
               (s5b :overlap s5j)
               (s5j :overlap s5k)
               (document-creation-time :before s6d)
               (s6d :overlap s6b)
               (s6b :after s6g)
               (s6g :overlap s6x)
               (document-creation-time :before s6t)
               (s6t :overlap s6x)
               (document-creation-time :before s7b)
               (s7b :overlap s7c)
               (s7c :after s7k)
               (s7k :overlap s7z)
               (s7c :overlap s7p)
               (document-creation-time :before s7t)
               (s7t :overlap s7p)
               (document-creation-time :before s8t)
               (s8t :overlap s8f)
               (s8f :overlap s8c)
               (s8f :overlap s8d)
               (s8f :overlap s8e)
               (s8f :after s8g)
               (document-creation-time :before s9d)
               (s9d :overlap s9b)
               (s9b :after s9e)
               (s9e :overlap s9f)
               (document-creation-time :before s10t)
               (s10t :after s10l)
               (s10l :overlap s10m)
               (document-creation-time :before s11d)
               (s11d :overlap s11t)
               (s11t :overlap s11z)
               (s11t :overlap s11e)
               (document-creation-time :before s12h)
               (document-creation-time :before s12j)
               (s12j :before s12i)
               (s12i :overlap s12e)
               (s12e :overlap s12k)
               (s12j :overlap s12v)
               (s12j :overlap s12l)
               (s12l :after s12m)
               (document-creation-time :before s13h)
               (s13h :overlap s13t)
               (s13t :after s13k)
               (document-creation-time :before s13d)
               (s13d :overlap s13m)
               (s13k :overlap s13c)
               (document-creation-time :before s14k)
               (s14k :before s14e)
               (s14k :overlap s14l)
               (document-creation-time :before s15j)
               (s15j :after s15l)
               (document-creation-time :before s16f)
               (s16f :before s16j)
               (s16f :overlap s16c)
               (document-creation-time :before s17h)
               (document-creation-time :before s17d)
               (s17d :overlap s17c)
               (s17h :overlap s17c)
               (s17h :overlap s17s)
               (s17h :overlap s17u)
               (s17h :overlap s17l)
               (s17l :overlap s17i)
               (s17l :overlap s17r)
               (s17l :overlap s17j)
               (document-creation-time :before s18g)
               (document-creation-time :before s19t)
               (document-creation-time :before s19z)
               (s19t :after s19j)
               (s19j :overlap s19u)
               (document-creation-time :before s20b)
               (document-creation-time :before s20d1)
               (document-creation-time :before s20d2)
               (document-creation-time :before s20d3)
               (document-creation-time :before s20d4)
               (s20b :overlap s20r)
               (s20r :overlap s20h)
               (s20r :after s20e)
               (s20d3 :overlap s20e)
               (s20e :overlap s20h2)
               (s20d4 :overlap s20g)
               (s20g :overlap s20q)
               (document-creation-time :before s21d)
               (s21d :overlap s21z)
               (s21z :after s21t)
               (document-creation-time :before s22t)
               (s22t :overlap s22j)
               (document-creation-time :before s23dd)
               (s23dd :after s23b)
               (s23b :overlap s23e)
               (s23b :overlap s23f)
               (s23b :overlap s23i)
               (s23i :overlap s23l)
               (s23i :overlap s23p)
               (s23p :overlap s23s)
               (s23p :overlap s23w)
               (document-creation-time :overlap s24b)
               (document-creation-time :overlap s24p)
               (document-creation-time :overlap s24v)
               (s24v :overlap s24z)
               (s24b :overlap s24j)
               (document-creation-time :before s24aj)
               (s24aj :overlap s24ae)
               (s24ae :overlap s24ah)
               (document-creation-time :overlap s25b)
               (document-creation-time :before s25g)
               (document-creation-time :overlap s25k)
               (document-creation-time :before s26h)
               (s26h :overlap s26b)
               (s26b :overlap s26d)
               (s26b :after s26i)
               (s26i :overlap s26k)
               (document-creation-time :before s26l)
               (s26l :overlap s26i)
               (document-creation-time :before s26o)
               (s26o :overlap s26m)
               (document-creation-time :before s27t)
               (s27t :before s27e)
               (document-creation-time :before s27d)
               (s27d :overlap s27e)
               (s27e :overlap s27r)
               (s27t :overlap s27l)
               (document-creation-time :before s28b)
               (s28b :before s28c)
               (s28c :overlap s28d)
               (s28c :overlap s28i)
               (s28c :overlap s28o)
               (s28c :overlap s28p)
               (s28c :overlap s28q)
               (s28c :overlap s28s)
               (document-creation-time :before s28x)
               (s28x :overlap s28c)
               (document-creation-time :overlap s29b)
               (s29b :overlap s29j)
               (document-creation-time :before s30b)
               (document-creation-time :before s30f)
               (s30f :overlap s30b)
               (s30b :overlap s30d)
               (document-creation-time :overlap s30g)
               (document-creation-time :overlap s30k)
               (document-creation-time :before s31v)
               (s31v :overlap s31b)
               (s31v :overlap s31w)
               (s31w :overlap s31ac)
               (s31b :before s31e)
               (s31e :overlap s31k)
               (s31k :overlap s31p)
               (s31p :before s31q)
               (s31b :overlap s31ad)
               (s31ad :overlap s31ae)
               (s31b :overlap s31d)
               (document-creation-time :before s32b)
               (s32b :overlap s32i)
               (s32b :overlap s32c)
               (document-creation-time :before s32h)
               (s32h :overlap s32c)
               (document-creation-time :before s33c)
               (s33c :overlap s33b)
               (s33b :overlap s33d)
               (s33d :overlap s33h)
               (s33c :overlap s33j)
               (s33c :overlap s33t)
               (s33t :overlap s33u)
               (document-creation-time :before s34h)
               (s34h :overlap s34f)
               (s34f :overlap s34m)
               (s34f :overlap s34k)
               (document-creation-time :before s35p)
               (s35p :overlap s35b)
               (s35b :overlap s35m)
               (document-creation-time :before s36b)
               (s36b :before s36w)
               (s36w :overlap s36x)
               (s36b :overlap s36d)
               (s36b :overlap s36f)
               (s36b :overlap s36k)
               (s36b :overlap s36q)
               (s36q :overlap s36r)
               (document-creation-time :before s37b)
               (s37b :after s37c)
               (s37c :overlap s37f)
               (document-creation-time :before s38f)
               (s38f :overlap s38b)
               (document-creation-time :before s38m)
               (document-creation-time :before s38g)
               (document-creation-time :before s39k)
               (s39k :overlap s39b)
               (document-creation-time :before s40e)
               (s40e :overlap s40d)
               (document-creation-time :before s40b)
               (s40b :overlap s40g)
               (s40b :overlap s40m)
               (s40m :overlap s40p)
               (s40m :overlap s40s)
               (s40m :overlap s40t)
               (s40m :overlap s40u)
               (s40m :overlap s40v)
               (s40m :overlap s40w1)
               (s40m :overlap s40w4)
               (s40w4 :overlap s40w12)
               (document-creation-time :before s40z)
               (s40z :overlap s40ae)
               (s40ae :overlap s40af))
    :modal ((root :modal author)
            (author :full-affirmative s1i1)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2r)
            (author :full-affirmative s2h)
            (author :full-affirmative s2x)
            (author :full-affirmative s2h2)
            (author :full-affirmative s3h1)
            (author :full-affirmative s3h2)
            (author :full-affirmative s3h3)
            (author :full-affirmative s3h4)
            (author :full-affirmative s3x)
            (author :full-affirmative s3v)
            (author :full-affirmative s4k)
            (author :full-affirmative s4d)
            (author :full-affirmative s4e)
            (author :full-affirmative s5t)
            (author :full-affirmative s5l)
            (author :full-affirmative s5e)
            (author :full-affirmative s5r)
            (author :full-affirmative s5b)
            (author :full-affirmative s5j)
            (author :full-affirmative s5k)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7k)
            (author :full-affirmative s7z)
            (author :neutral-affirmative s7p)
            (author :full-affirmative s8f)
            (author :full-affirmative s8c)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8g)
            (author :full-affirmative s9b)
            (author :full-affirmative s9e)
            (author :full-affirmative s9f)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-negative s10m)
            (author :full-affirmative s11t)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-negative s12i)
            (author :full-affirmative s12e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12j)
            (author :full-affirmative s12l)
            (author :full-affirmative s12m)
            (author :full-affirmative s12v)
            (author :full-affirmative s13t)
            (author :full-negative s13m)
            (author :full-affirmative s13k)
            (author :full-affirmative s13c)
            (author :full-affirmative s14k)
            (author :full-affirmative s14l)
            (author :full-affirmative s14e)
            (author :full-negative s15j)
            (author :full-affirmative s15l)
            (author :full-affirmative s16f)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17h)
            (author :full-affirmative s17s)
            (author :full-affirmative s17c)
            (author :full-affirmative s17u)
            (author :full-affirmative s17l)
            (author :full-affirmative s17r)
            (author :full-affirmative s17i)
            (author :full-affirmative s17j)
            (author :full-affirmative s18g)
            (author :full-affirmative s19t)
            (author :full-affirmative s19j)
            (author :full-affirmative s19u)
            (author :full-affirmative s20r)
            (author :full-affirmative s20h)
            (author :full-affirmative s20e)
            (author :full-affirmative s20h2)
            (author :full-affirmative s20g)
            (author :full-negative s20q)
            (author :full-affirmative s21z)
            (author :full-affirmative s21t)
            (author :full-affirmative s22j)
            (author :full-affirmative s23b)
            (author :full-affirmative s23e)
            (author :full-affirmative s23f)
            (author :full-affirmative s23i)
            (author :full-affirmative s23l)
            (author :full-affirmative s23p)
            (author :full-affirmative s23s)
            (author :full-affirmative s23w)
            (author :full-affirmative s24b)
            (author :full-affirmative s24j)
            (author :full-affirmative s24p)
            (author :full-affirmative s24v)
            (author :full-affirmative s24z)
            (author :full-affirmative s24ae)
            (author :full-affirmative s24ah)
            (author :full-affirmative s25b)
            (author :full-affirmative s25g)
            (author :full-affirmative s25k)
            (author :full-affirmative s26b)
            (author :full-affirmative s26d)
            (author :full-affirmative s26i)
            (author :full-affirmative s26k)
            (author :full-affirmative s26m)
            (author :full-affirmative s27t)
            (author :full-affirmative s27l)
            (author :full-affirmative s27e)
            (author :full-affirmative s27r)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28d)
            (author :full-affirmative s28i)
            (author :full-affirmative s28o)
            (author :full-affirmative s28p)
            (author :full-affirmative s28q)
            (author :full-affirmative s28s)
            (author :full-affirmative s29b)
            (author :full-affirmative s29j)
            (author :full-affirmative s30b)
            (author :full-affirmative s30d)
            (author :full-negative s30g)
            (author :full-negative s30k)
            (author :full-affirmative s31b)
            (author :full-affirmative s31d)
            (author :full-affirmative s31e)
            (author :full-affirmative s31k)
            (author :full-affirmative s31p)
            (author :full-affirmative s31q)
            (author :full-affirmative s31w)
            (author :full-affirmative s31ac)
            (author :full-affirmative s31ad)
            (author :full-negative s31ae)
            (author :full-affirmative s32b)
            (author :full-affirmative s32c)
            (author :full-affirmative s32i)
            (author :full-affirmative s33c)
            (author :full-affirmative s33b)
            (author :full-affirmative s33d)
            (author :full-affirmative s33h)
            (author :full-affirmative s33j)
            (author :full-affirmative s33t)
            (author :full-affirmative s33u)
            (author :full-affirmative s34h)
            (author :full-affirmative s34f)
            (author :full-affirmative s34m)
            (author :full-affirmative s34k)
            (author :full-affirmative s35b)
            (author :full-affirmative s35m)
            (author :full-affirmative s36b)
            (author :full-affirmative s36d)
            (author :full-affirmative s36f)
            (author :full-affirmative s36k)
            (author :full-affirmative s36q)
            (author :full-affirmative s36r)
            (author :full-affirmative s36w)
            (author :full-affirmative s36x)
            (author :full-affirmative s37b)
            (author :full-affirmative s37c)
            (author :full-affirmative s37f)
            (author :full-affirmative s38b)
            (author :full-affirmative s38g)
            (author :full-affirmative s39b)
            (author :full-affirmative s40b)
            (author :full-affirmative s40d)
            (author :full-affirmative s40g)
            (author :full-affirmative s40m)
            (author :full-affirmative s40p)
            (author :full-affirmative s40s)
            (author :full-affirmative s40t)
            (author :full-affirmative s40u)
            (author :full-affirmative s40v)
            (author :full-affirmative s40w1)
            (author :full-affirmative s40w4)
            (author :full-affirmative s40w12)
            (author :full-affirmative s40z)
            (author :full-affirmative s40ae)
            (author :full-affirmative s40af))
    :coref ((s1y :same-entity s3y)
            (s3y :same-entity s4y)
            (s4y :same-entity s5y)
            (s5y :same-entity s6y)
            (s6y :same-entity s7y)
            (s7y :same-entity s8y)
            (s8y :same-entity s9y)
            (s9y :same-entity s10y)
            (s10y :same-entity s12y)
            (s12y :same-entity s13y)
            (s13y :same-entity s14y)
            (s14y :same-entity s15y)
            (s15y :same-entity s16y)
            (s16y :same-entity s17y)
            (s17y :same-entity s18y)
            (s18y :same-entity s19y)
            (s19y :same-entity s20y)
            (s20y :same-entity s23y)
            (s23y :same-entity s24y)
            (s24y :same-entity s25y)
            (s25y :same-entity s26y)
            (s26y :same-entity s27y)
            (s27y :same-entity s28y)
            (s28y :same-entity s31y)
            (s31y :same-entity s32y)
            (s32y :same-entity s33y)
            (s33y :same-entity s34y)
            (s34y :same-entity s36y)
            (s36y :same-entity s37y)
            (s37y :same-entity s38y)
            (s38y :same-entity s40y)
            (s1o :same-entity s2o)
            (s2o :same-entity s11o)
            (s11o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s16o)
            (s16o :same-entity s17o)
            (s17o :same-entity s20o)
            (s3g1 :same-entity s5o)
            (s5o :same-entity s26e)
            (s26e :same-entity s27o)
            (s3g3 :same-entity s21o)
            (s4g :same-entity s5g)
            (s5g :same-entity s27g)
            (s27g :same-entity s28e)
            (s28e :same-entity s29m)
            (s29m :same-entity s30c)
            (s30c :same-entity s33g)
            (s33g :same-entity s34l)
            (s34l :same-entity s36s)
            (s5t :same-event s27t)
            (s5e :same-event s26b)
            (s26b :same-event s27e)
            (s5l :same-event s27l)
            (s27l :same-event s33h)
            (s33h :same-event s34m)
            (s34m :same-event s36r)
            (s5p :same-entity s27p)
            (s5m :same-entity s27m)
            (s1e :same-event s13k)
            (s13k :same-event s14e)
            (s16d :same-entity s17k)
            (s31z :same-entity s35o)
            (s35m :same-event s36x)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i1 / identity-91
        :ARG1 (s1y / individual-person
            :name (s1n1 / name :op1 "于海"))
        :ARG2 (s1r / 人
            :place (s1c / city
                :name (s1n2 / name :op1 "日照")
                :place (s1p / province
                    :name (s1n3 / name :op1 "山东"))))
        :aspect state)
    :op2 (s1i2 / identity-91
        :ARG1 s1y
        :ARG2 (s1z / 指挥家
            :place (s1co / country
                :name (s1n4 / name :op1 "中华" :op2 "人民" :op3 "共和国"))
            :ARG3-of (s1h / have-org-role-92
                :ARG2 (s1m / 军旅)
                :aspect state))
        :aspect state)
    :op3 (s1i3 / identity-91
        :ARG1 s1y
        :ARG2 (s1g / 指挥
            :mod (s1g1 / 国家)
            :mod (s1g2 / 一级))
        :aspect state)
    :op4 (s1i4 / identity-91
        :ARG1 s1y
        :ARG2 (s1x / 军衔
            :mod (s1s / 少将
                :mod (s1l / 陆军)))
        :aspect state)
    :op5 (s1b / 毕业-01
        :ARG0 s1y
        :ARG1 (s1b2 / and
            :op1 (s1u1 / university
                :name (s1n5 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name :op1 "北京" :op2 "大学")))
        :aspect performance)
    :op6 (s1k / 考入-01
        :ARG0 s1y
        :ARG1 (s1o / armed-organization
            :name (s1n7 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
        :temporal (s1d / date-entity :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2r / 任-01
        :ARG1 (s2b / and
            :op1 (s2e1 / 演奏员
                :ARG3-of (s2h / have-org-role-92
                    :ARG2 (s2o / armed-organization
                        :name (s2n / name :op1 "解放军" :op2 "军乐团"))
                    :aspect state))
            :op2 (s2e2 / 指挥
                :ARG3-of s2h)
            :op3 (s2e3 / 队长
                :mod (s2e3m / 乐队)
                :ARG3-of s2h)
            :op4 (s2e4 / 团长
                :mod (s2e4m / 副)
                :ARG3-of s2h)
            :op5 (s2e5 / 团长
                :ARG3-of s2h))
        :duration (s2dur / 间
            :op1 (s2d1 / date-entity :year 1990)
            :op2 (s2d2 / date-entity :year 2011 :month 7))
        :aspect state)
    :op2 (s2x / 现任-01
        :ARG1 (s2z / 总监
            :mod (s2zm / 音乐)
            :ARG3-of (s2h2 / have-org-role-92
                :ARG2 s2o
                :aspect state))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3h1 / have-org-role-92
        :ARG1 (s3p / person :refer-person 3rd :refer-number singular)
        :ARG2 (s3o1 / political-organization
            :name (s3n1 / name :op1 "全国" :op2 "政协")
            :ord (s3q / and
                :op1 (s3q1 / ordinal-entity :value 11 :unit (s3u1 / 届))
                :op2 (s3q2 / ordinal-entity :value 12 :unit (s3u2 / 届))))
        :ARG3 (s3t1 / 委员)
        :aspect state)
    :op2 (s3h2 / have-org-role-92
        :ARG1 s3p
        :ARG2 (s3o2 / organization
            :name (s3n2 / name :op1 "全国" :op2 "文联"))
        :ARG3 (s3t2 / 委员)
        :aspect state)
    :op3 (s3h3 / have-org-role-92
        :ARG1 s3p
        :ARG2 (s3o3 / organization
            :name (s3n3 / name :op1 "中国" :op2 "音协" :op3 "管乐" :op4 "学会"))
        :ARG3 (s3t3 / 主席)
        :aspect state)
    :op4 (s3h4 / have-org-role-92
        :ARG1 s3p
        :ARG2 (s3o4 / organization
            :name (s3n4 / name :op1 "中国" :op2 "音乐家" :op3 "协会"))
        :ARG3 (s3t4 / 理事)
        :aspect state)
    :op5 (s3e / 享受-01
        :ARG0 s3p
        :ARG1 (s3j / 津贴
            :mod (s3j1 / 政府)
            :mod (s3j2 / 特殊)
            :ARG1-of (s3d / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n5 / name :op1 "国务院"))
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4z / 知名-01
    :ARG0 (s4y / individual-person
        :name (s4n / name :op1 "于海"))
    :reason (s4d / 担任-01
        :ARG0 s4y
        :ARG1 (s4c / 指挥
            :mod (s4p / 演奏-01
                :ARG1 (s4g / 国歌)
                :aspect performance)
            :place (s4h / 活动
                :topic (s4q / 庆典)
                :mod (s4m1 / 国家)
                :mod (s4m2 / 重大)))
        :mod (s4e / 曾)
        :frequency (s4f / 多次)
        :aspect state)
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5t / 提出-01
        :ARG0 (s5p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s5r / 提案
            :topic (s5l / 立法-01
                :affectee (s5g / 国歌)
                :aspect process))
        :place (s5m / 会议
            :mod (s5o / political-organization
                :name (s5n / name :op1 "全国" :op2 "政协")))
        :duration (s5q / temporal-quantity :quant 10 :unit (s5u / 年)
            :mod (s5v / 连续))
        :temporal (s5af / 后
            :op1 (s5e / 当选-01
                :ARG0 s5p
                :ARG1 (s5c / 委员
                    :ARG3-of (s5h / have-org-role-92
                        :ARG2 (s5o2 / political-organization
                            :name (s5n2 / name :op1 "全国" :op2 "政协"))
                        :aspect state))
                :temporal (s5d / date-entity :year 2008)
                :aspect performance))
        :aspect habitual)
    :op2 (s5b / 成为-01
        :ARG1 s5p
        :ARG2 (s5j / 人
            :mod (s5k / 主要)
            :ARG0-of (s5s / 建议-01
                :ARG1 (s5l2 / 立法-01
                    :affectee (s5g2 / 国歌)
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / 出生-01
        :ARG0 (s6y / individual-person
            :name (s6n / name :op1 "于海"))
        :temporal (s6d / date-entity :year 1955 :month 3)
        :place (s6c / city
            :name (s6n2 / name :op1 "日照")
            :place (s6p / province
                :name (s6n3 / name :op1 "山东")))
        :aspect performance)
    :op2 (s6g / 成长-01
        :ARG0 s6y
        :place (s6k / city
            :name (s6n4 / name :op1 "高密"))
        :aspect performance)
    :op3 (s6x / 喜欢-01
        :ARG0 s6y
        :ARG1 (s6w / 文艺)
        :temporal (s6t / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7c / 参加-01
        :ARG0 (s7p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s7x / 宣传队
            :mod (s7s / 学校))
        :temporal (s7b / between
            :op1 (s7g1 / 年级
                :mod (s7xx / 小学)
                :ord (s7o1 / ordinal-entity :value 3))
            :op2 (s7g2 / 年级
                :ord (s7o2 / ordinal-entity :value 4)))
        :aspect performance)
    :op2 (s7k / 开始-01
        :ARG1 (s7z / 自学-01
            :ARG0 s7p
            :ARG1 (s7i / 乐器
                :mod (s7m / 民族)
                :example (s7e / and
                    :op1 (s7e1 / 竹笛)
                    :op2 (s7e2 / 口琴)
                    :op3 (s7e3 / 二胡)
                    :op4 (s7e4 / 等)))
            :aspect process)
        :aspect performance)
    :op3 (s7y / 演奏-01
        :ARG0 s7p
        :ARG1 (s7h / and
            :op1 (s7h1 / 语录歌)
            :op2 (s7h2 / 片段
                :mod (s7h3 / 样板戏)))
        :instrument (s7j / 乐器
            :quant (s7q / 一些))
        :temporal (s7t / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / consecutive
    :op1 (s8w / 为主-01
        :ARG0 (s8b / and
            :op1 (s8x / 学习-01
                :ARG0 (s8p / person :refer-person 3rd :refer-number singular)
                :ARG1 (s8m / 音乐)
                :aspect state)
            :op2 (s8y / 了解-02
                :ARG0 s8p
                :ARG1 s8m
                :aspect state))
        :ARG1 (s8z / 摸索-02
            :ARG0 s8p
            :aspect state)
        :temporal (s8t / 幼年)
        :aspect state)
    :op2 (s8v / 尽显-00
        :ARG0 (s8g / 天赋
            :mod (s8m2 / 音乐)
            :possessor s8p)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 虚报-01
        :ARG0 (s9y / individual-person
            :name (s9n / name :op1 "于海")
            :age (s9q / temporal-quantity :quant 13 :unit (s9u / 岁)))
        :ARG1 (s9g / 年龄)
        :temporal (s9d / 底
            :part-of (s9e / date-entity :year 1968))
        :aspect performance)
    :op2 (s9c / 报名-01
        :ARG0 s9y
        :purpose (s9k / 参加-01
            :ARG0 s9y
            :ARG1 (s9j / 工程兵)
            :aspect process)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10t / 通过-03
        :ARG0 (s10p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s10b / and
            :op1 (s10b1 / 体检)
            :op2 (s10b2 / 政审))
        :quant (s10q / 全部)
        :aspect performance)
    :ARG2 (s10l / 录取-01
        :ARG1 s10p
        :polarity -
        :reason (s10m / 满-02
            :ARG0 s10p
            :ARG1 (s10r / 要求
                :mod (s10g / 年龄))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11d / 到-01
        :ARG0 (s11o / armed-organization
            :name (s11n / name :op1 "解放军" :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n2 / name :op1 "山东"))
        :purpose (s11z / 招生-01
            :ARG0 s11o
            :aspect process)
        :temporal (s11t / date-entity :year 1969 :month 10)
        :aspect performance)
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n3 / name :op1 "高密")
            :mod (s11w / 整个))
        :ARG2 (s11m / 名额
            :quant 8
            :unit (s11u / 个)
            :mod (s11y / 只有))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG1 (s12r / have-reason-91
        :ARG1 (s12l / 入选-01
            :ARG0 (s12y / individual-person
                :name (s12n / name :op1 "于海"))
            :polarity -
            :aspect performance)
        :ARG2 (s12e / exist-91
            :ARG1 (s12f / 肺部
                :part-of s12y)
            :ARG2 (s12g / 钙化点)
            :reason (s12k / 咳嗽-01
                :ARG0 s12y
                :aspect activity)
            :aspect state)
        :aspect state)
    :ARG2 (s12j / 接到-01
        :ARG0 s12y
        :ARG1 (s12t / 通知
            :topic (s12h / 体检-01
                :ARG0 s12y
                :frequency (s12z / 再次)
                :aspect process))
        :reason (s12q / 空缺-01
            :ARG1 (s12m / 名额
                :quant 1
                :unit (s12u / 个))
            :place (s12x / 临县)
            :aspect state)
        :temporal (s12af / 后
            :op1 (s12d / temporal-quantity :quant (s12s / 数) :unit (s12v / 天)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13t / 通过-03
        :ARG0 (s13p / person :refer-person 3rd :refer-number singular
            :ARG0-of (s13m / 满-02
                :ARG1 (s13q / temporal-quantity :quant 15 :unit (s13u / 岁))
                :polarity -
                :aspect state))
        :ARG1 (s13b / 体检)
        :manner (s13s / 顺利)
        :temporal (s13h / 后来)
        :temporal (s13d / 当时)
        :aspect performance)
    :op2 (s13k / 考入-01
        :ARG0 s13p
        :ARG1 (s13o / armed-organization
            :name (s13n / name :op1 "解放军" :op2 "军乐团"))
        :ARG0-of (s13c / 成功-01
            :aspect state)
        :reason (s13r / and
            :op1 (s13e1 / 努力
                :possessor s13p)
            :op2 (s13e2 / 天赋
                :possessor s13p))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14k / 开始-01
    :ARG1 (s14x / 学习-01
        :ARG0 (s14y / individual-person
            :name (s14n / name :op1 "于海"))
        :ARG1 (s14m / 音乐)
        :manner (s14z / 正式)
        :aspect activity)
    :temporal (s14af / 后
        :op1 (s14c / 考入-01
            :ARG0 s14y
            :ARG1 (s14o / armed-organization
                :name (s14n2 / name :op1 "解放军" :op2 "军乐团"))
            :aspect performance))
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15j / 接触-01
    :ARG0 (s15p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s15x / 乐器
        :mod (s15w / 西洋))
    :polarity -
    :temporal (s15b / 之前
        :op1 (s15l / 离开-01
            :ARG0 s15p
            :ARG1 (s15h / 家乡)
            :aspect performance))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16f / 分配-01
    :ARG0 (s16t / 老师)
    :ARG1 (s16p / person :refer-person 3rd :refer-number singular)
    :ARG2 (s16c / 吹奏-00
        :ARG0 s16p
        :ARG1 (s16d / 单簧管)
        :aspect process)
    :temporal (s16af / 后
        :op1 (s16j / 进入-01
            :ARG0 s16p
            :ARG1 (s16g / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17h / have-91
        :ARG1 (s17x / 学员
            :part (s17o / armed-organization
                :name (s17n / name :op1 "解放军" :op2 "军乐团")))
        :ARG2 (s17t / 时间
            :topic (s17s / 学习-01
                :aspect process)
            :mod (s17m / 专业)
            :ARG0-of (s17z / 不足-01
                :ARG2 (s17q / temporal-quantity :quant 1 :unit (s17u / 小时))
                :aspect state))
        :frequency (s17f / 每天)
        :reason (s17c / 处于-01
            :ARG1 (s17d / 当年)
            :ARG2 (s17e / 时期
                :temporal-of (s17v / event
                    :name (s17n2 / name :op1 "文化" :op2 "大革命")))
            :aspect state)
        :aspect state)
    :ARG2 (s17b / and
        :op1 (s17l / 利用-01
            :ARG0 (s17p / person :refer-person 3rd :refer-number singular)
            :ARG1 (s17r / 时间
                :temporal-of (s17y / 休息-01
                    :ARG0 (s17w / 别人)
                    :aspect activity))
            :purpose (s17pl / 练习-01
                :ARG0 s17p
                :ARG1 (s17d2 / 单簧管)
                :manner (s17k / 偷偷)
                :aspect habitual)
            :aspect habitual)
        :op2 (s17x2 / 学习-01
            :ARG0 s17p
            :ARG1 (s17g / and
                :op1 (s17g1 / 练耳
                    :mod (s17g2 / 视唱))
                :op2 (s17g3 / 理论
                    :mod (s17g4 / 音乐)))
            :aspect habitual)))

# ::snt 18
# sentence level graph:
(s18z / 掌握-01
    :ARG0 (s18p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s18y / 要领
        :mod (s18x / 乐器
            :mod (s18w / 西洋)))
    :reason (s18b / and
        :op1 (s18b1 / 勤奋)
        :op2 (s18b2 / 悟性))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / consecutive
    :op1 (s19t / 脱颖而出-01
        :ARG0 (s19y / individual-person
            :name (s19n / name :op1 "于海"))
        :ARG1 (s19k / 考核
            :mod (s19m / 之后))
        :aspect performance)
    :op2 (s19j / 进入-01
        :ARG0 s19y
        :ARG1 (s19s / 阶段
            :mod (s19m1 / 正规)
            :mod (s19m2 / 紧张)
            :topic (s19x / 学习-01
                :place (s19h / 院校)
                :aspect process))
        :temporal (s19z / 之后)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20r / 任-01
        :ARG0 (s20y / individual-person
            :name (s20n / name :op1 "于海"))
        :ARG1 (s20b / and
            :op1 (s20e1 / 演奏员
                :ARG3-of (s20h / have-org-role-92
                    :ARG2 (s20o / armed-organization
                        :name (s20n2 / name :op1 "解放军" :op2 "军乐团"))
                    :aspect state))
            :op2 (s20e2 / 指挥
                :ARG3-of s20h)
            :op3 (s20e3 / 队长
                :mod (s20e3m / 乐队)
                :ARG3-of s20h)
            :op4 (s20e4 / 团长
                :mod (s20e4m / 副)
                :ARG3-of s20h))
        :duration (s20dur / 间
            :op1 (s20d1 / date-entity :year 1990)
            :op2 (s20d2 / date-entity :year 2003 :month 3))
        :mod (s20x / 先后)
        :aspect state)
    :op2 (s20c / 出任-01
        :ARG0 s20y
        :ARG1 (s20t / 团长
            :ARG3-of (s20h2 / have-org-role-92
                :ARG2 (s20o2 / armed-organization
                    :name (s20n3 / name :op1 "中国" :op2 "人民" :op3 "解放军" :op4 "军乐团"))
                :aspect state))
        :temporal (s20d3 / date-entity :year 2003 :month 3)
        :aspect state)
    :op3 (s20u / 不再-01
        :ARG0 (s20g / 担任-01
            :ARG0 s20y
            :aspect state)
        :temporal (s20d4 / date-entity :year 2010 :month 7)
        :aspect state))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21z / 自办-00
        :ARG0 (s21i / implicit-argument)
        :ARG1 (s21o / organization
            :name (s21n / name :op1 "中国" :op2 "音乐家" :op3 "协会" :op4 "管乐" :op5 "学会"))
        :temporal (s21d / date-entity :year 2004)
        :aspect performance)
    :op2 (s21t / 推举-01
        :ARG1 s21i
        :ARG2 (s21c / 主席
            :mod (s21m / 首任))
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22j / 举办-01
    :ARG1 (s22s / show
        :name (s22n / name :op1 "中国" :op2 "首届" :op3 "非职业" :op4 "优秀" :op5 "管乐" :op6 "团队" :op7 "展演"))
    :temporal (s22y / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23f / 放到-01
        :ARG0 (s23p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s23j / 精力
            :quant (s23q / 更多))
        :ARG2 (s23b / and
            :op1 (s23t / 推广-01
                :ARG1 (s23g / 管乐)
                :aspect process)
            :op2 (s23u / 普及-01
                :ARG1 s23g
                :aspect process))
        :temporal (s23af / 后
            :op1 (s23d / date-entity :year 2010 :month 7))
        :aspect performance)
    :op2 (s23h / 举办-01
        :ARG0 s23p
        :ARG1 (s23k / 讲座
            :topic (s23pj / 普及-01
                :ARG1 (s23ym / 音乐)
                :aspect process))
        :place (s23c / 高校
            :mod (s23m / 各大))
        :mod (s23x / 先后)
        :aspect habitual)
    :op3 (s23d1 / 带队-01
        :ARG0 s23p
        :frequency (s23fr / 经常)
        :purpose (s23y1 / 演出-01
            :ARG0 s23p
            :place (s23pl / and
                :op1 (s23b1 / 部队)
                :op2 (s23b2 / 学校)
                :op3 (s23b3 / 机关)
                :op4 (s23b4 / 厂矿)
                :mod (s23ge / 各地
                    :mod (s23qg / 全国)))
            :aspect habitual)
        :aspect habitual)
    :op4 (s23w / 欢迎-01
        :ARG1 s23p
        :manner (s23r / 热烈)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24d / 担任-01
        :ARG0 (s24p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s24b / and
            :op1 (s24e / 执委
                :mod (s24r / 评审
                    :mod (s24g / 资格))
                :place (s24x / 系列
                    :mod (s24y / 艺术)
                    :part-of (s24o / armed-organization
                        :name (s24n / name :op1 "解放军"))
                    :topic (s24z / 专业
                        :mod (s24m / 音乐))))
            :op2 (s24f / 主任
                :mod (s24fm / 副)))
        :aspect state)
    :op2 (s24d2 / 担任-01
        :ARG0 s24p
        :ARG1 (s24w / 评委
            :part (s24bs / 比赛
                :mod (s24q / 全国性)
                :topic (s24mu / 音乐)
                :quant (s24xu / 许多)))
        :aspect state)
    :op3 (s24c / 赴-01
        :ARG0 s24p
        :ARG1 (s24gw / 国外)
        :frequency (s24dc / 多次)
        :purpose (s24d3 / 担任-01
            :ARG0 s24p
            :ARG1 (s24w2 / 评委
                :part (s24ds / 大赛
                    :mod (s24gj / 国际)
                    :topic (s24gl / 管乐)))
            :aspect state)
        :aspect performance)
    :op4 (s24j / 聘-01
        :ARG0 (s24jb / 教育部)
        :ARG1 s24p
        :ARG2 (s24cw / 常委
            :ARG3-of (s24h / have-org-role-92
                :ARG2 (s24o2 / organization
                    :name (s24n2 / name :op1 "全国" :op2 "艺术" :op3 "教育" :op4 "委员会"))
                :aspect state))
        :temporal (s24t / date-entity :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25h / have-org-role-92
        :ARG1 (s25y / individual-person
            :name (s25n / name :op1 "于海"))
        :ARG2 (s25d / 大学
            :quant (s25q / 十余)
            :unit (s25u / 所)
            :ARG2-of (s25i / include-91
                :ARG1 (s25b / and
                    :op1 (s25u1 / university
                        :name (s25n1 / name :op1 "北京" :op2 "大学"))
                    :op2 (s25u2 / university
                        :name (s25n2 / name :op1 "中国" :op2 "人民" :op3 "大学"))
                    :op3 (s25u3 / university
                        :name (s25n3 / name :op1 "中央" :op2 "音乐" :op3 "学院"))
                    :op4 (s25e / 等))))
        :ARG3 (s25j / 教授
            :mod (s25m / 兼职))
        :aspect state)
    :op2 (s25c / 策划-01
        :ARG0 s25y
        :ARG1 (s25v / 活动
            :mod (s25g / 大型)
            :ARG2-of (s25i2 / include-91
                :ARG1 (s25b2 / and
                    :op1 (s25f1 / festival
                        :name (s25n4 / name :op1 "南昌" :op2 "国际" :op3 "军乐" :op4 "节"))
                    :op2 (s25f2 / festival
                        :name (s25n5 / name :op1 "上海" :op2 "管乐" :op3 "节"))
                    :op3 (s25f3 / festival
                        :name (s25n6 / name :op1 "中国" :op2 "青岛" :op3 "青少年" :op4 "管乐" :op5 "夏令营"))
                    :op4 (s25e2 / 等))))
        :aspect performance)
    :op3 (s25t / 担任-01
        :ARG0 s25y
        :ARG1 (s25z / 总监
            :mod (s25ar / 艺术))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26c / 当选-01
        :ARG0 (s26y / individual-person
            :name (s26n / name :op1 "于海"))
        :ARG1 (s26w / 委员
            :ARG3-of (s26h / have-org-role-92
                :ARG2 (s26o / political-organization
                    :name (s26n2 / name :op1 "全国" :op2 "政协")
                    :ord (s26q / ordinal-entity :value 11 :unit (s26u / 届)))
                :aspect state))
        :temporal (s26d / date-entity :year 2008)
        :aspect performance)
    :op2 (s26j / 进入-01
        :ARG0 s26y
        :ARG1 (s26g / 政界)
        :purpose (s26p / 参政-01
            :ARG0 s26y
            :aspect process)
        :temporal (s26t / 从此)
        :aspect performance)
    :op3 (s26l / 连任-01
        :ARG0 s26y
        :temporal (s26d2 / date-entity :year 2013)
        :aspect state))

# ::snt 27
# sentence level graph:
(s27t / 提出-01
    :ARG0 (s27p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s27r / 提案
        :topic (s27l / 立法-01
            :affectee (s27g / 国歌)
            :aspect process))
    :place (s27m / 会议
        :mod (s27o / political-organization
            :name (s27n / name :op1 "全国" :op2 "政协")))
    :duration (s27q / temporal-quantity :quant 10 :unit (s27u / 年)
        :mod (s27v / 连续))
    :temporal (s27af / 后
        :op1 (s27e / 当选-01
            :ARG0 s27p
            :ARG1 (s27c / 委员
                :ARG3-of (s27h / have-org-role-92
                    :ARG2 (s27o2 / political-organization
                        :name (s27n2 / name :op1 "全国" :op2 "政协"))
                    :aspect state))
            :temporal (s27d / date-entity :year 2008)
            :aspect performance))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28b / 表示-02
    :ARG0 (s28p / person :refer-person 3rd :refer-number singular)
    :place (s28h / 会上)
    :ARG1 (s28c / 出现-01
        :ARG1 (s28l / 乱象
            :quant (s28q / 一些)
            :topic (s28u / 使用-01
                :ARG1 (s28g / 国歌)
                :aspect state)
            :example (s28e / and
                :op1 (s28d / 改变-01
                    :ARG1 (s28x / and
                        :op1 (s28s / 速度
                            :mod s28g)
                        :op2 (s28t / 情绪
                            :mod s28g))
                    :manner (s28m / 随意)
                    :aspect performance)
                :op2 (s28f / and
                    :op1 (s28f1 / 嬉笑-00
                        :temporal (s28y / 演唱-01
                            :ARG1 s28g
                            :aspect activity)
                        :aspect activity)
                    :op2 (s28f2 / 打闹-00
                        :temporal s28y
                        :aspect activity))
                :op3 (s28k / 播放-01
                    :ARG1 s28g
                    :place (s28w / and
                        :op1 (s28w1 / 婚丧)
                        :op2 (s28w2 / 活动
                            :mod (s28w3 / 商业)))
                    :aspect habitual)))
        :temporal (s28z / 来
            :op1 (s28j / 近年))
        :aspect performance)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29a / 作出-01
    :ARG0 (s29r / 人
        :quant (s29q / 一些))
    :ARG2 (s29g / 国歌)
    :ARG1 (s29x / 行为
        :mod (s29b / and
            :op1 (s29b1 / 不尊重)
            :op2 (s29b2 / 亵渎)
            :op3 (s29b3 / 侮辱
                :mod (s29m / 甚至)))
        :example (s29p / 篡改-01
            :ARG0 (s29r2 / 人
                :quant (s29q2 / 一些))
            :ARG1 s29g
            :ARG2 (s29e / and
                :op1 (s29e1 / 歌
                    :mod (s29e1m / 二奶))
                :op2 (s29e2 / 歌
                    :mod (s29e2m / 炒股))
                :op3 (s29e3 / 等))
            :aspect performance))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30j / 经历-01
        :ARG0 (s30g / 国歌)
        :ARG1 (s30b / 变动-01
            :ARG1 s30g
            :frequency (s30f / 几次)
            :aspect performance)
        :temporal (s30h / 历史)
        :aspect performance)
    :op2 (s30m / have-mod-91
        :ARG1 (s30v / 版本
            :mod (s30y / 乐谱))
        :ARG2 (s30t / 统一)
        :polarity -
        :aspect state)
    :op3 (s30e / exist-91
        :ARG1 (s30k / 方面
            :example (s30x / and
                :op1 (s30x1 / 速度
                    :mod (s30x4 / 唱奏))
                :op2 (s30x2 / 力度)
                :op3 (s30x3 / 等)))
        :ARG2 (s30z / 标准
            :mod (s30z1 / 统一))
        :polarity -
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31k / 看到-01
        :ARG0 (s31y / individual-person
            :name (s31n / name :op1 "于海"))
        :ARG1 (s31x / 新闻
            :ARG1-of (s31i / identity-91
                :ARG2 (s31f / 发现-01
                    :ARG0 (s31m / 音乐家
                        :mod (s31lao / 老)
                        :age (s31q / temporal-quantity
                            :quant (s31dd / 多 :op1 70)
                            :unit (s31u / 岁)))
                    :ARG1 (s31h / have-91
                        :ARG1 (s31v / 版本
                            :mod (s31g / 曲谱
                                :mod (s31gg / 国歌))
                            :ARG1-of (s31yy / 引用-01
                                :place (s31bd / 报道
                                    :mod (s31md / 媒体))
                                :aspect performance))
                        :ARG2 (s31e / 错误
                            :quant (s31ji / 几十)
                            :unit (s31ch / 处))
                        :aspect state)
                    :aspect performance)))
        :temporal (s31t / 提交-01
            :ARG1 (s31c / 草案
                :mod (s31l / law
                    :name (s31n2 / name :op1 "国歌法")))
            :ARG2 (s31o / government-organization
                :name (s31n3 / name :op1 "全国" :op2 "人大" :op3 "常委会"))
            :purpose (s31cs / 初审-00
                :aspect process)
            :aspect performance)
        :temporal (s31d / date-entity :year 2017 :month 6)
        :aspect performance)
    :op2 (s31b / 表示-02
        :ARG0 s31y
        :ARG1 (s31z / 应该-01
            :ARG1 (s31xx / 现象
                :mod (s31zh / 这些))
            :polarity -
            :degree intensifier
            :aspect state)
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32b / 表示-02
    :ARG0 (s32p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s32e / exist-91
        :ARG1 (s32y / 意识
            :mod (s32g / 国歌)
            :mod (s32j / 教育))
        :ARG2 (s32q / 问题)
        :temporal (s32d / 当时)
        :aspect state)
    :temporal (s32f / 发表-01
        :ARG0 s32p
        :ARG1 (s32w / 文章)
        :place (s32n / newspaper
            :name (s32n2 / name :op1 "中国" :op2 "艺术" :op3 "报"))
        :aspect performance)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33r / 认为-02
    :ARG0 (s33y / individual-person
        :name (s33n / name :op1 "于海"))
    :ARG1 (s33h / have-reason-91
        :ARG1 (s33b / 必须-01
            :ARG0 (s33l / 立法-01
                :purpose (s33p / 保护-01
                    :ARG1 (s33g / 国歌)
                    :aspect process)
                :aspect process)
            :aspect state)
        :ARG2 (s33a / and
            :op1 (s33i / identity-91
                :ARG1 s33g
                :ARG2 (s33c / and
                    :op1 (s33s1 / 声音
                        :ord (s33o / ordinal-entity :value 1)
                        :possessor (s33k / 国家))
                    :op2 (s33s2 / 标志
                        :topic (s33s3 / 声音
                            :possessor s33k)))
                :aspect state)
            :op2 (s33m / 理应-00
                :ARG0 (s33z / 保护-01
                    :ARG0 (s33f / 法律)
                    :ARG1 s33g
                    :aspect state)
                :aspect state))
        :aspect state)
    :reason (s33t / thing)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 希望-01
    :ARG0 (s34p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s34f / 反映-01
        :ARG0 s34p
        :ARG1 (s34a / and
            :op1 (s34a1 / 精神
                :mod (s34a1m / 民族))
            :op2 (s34a2 / 情结
                :mod (s34a2a / 主义
                    :mod (s34a2b / 爱国)))
            :op3 (s34a3 / 故事
                :topic (s34c / country
                    :name (s34n / name :op1 "中国")))
            :ARG1-of (s34s / 渗透-01
                :place (s34g / 国歌)
                :aspect state))
        :medium (s34l / 立法-01
            :aspect process)
        :aspect process)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35t / 通过-01
    :ARG0 (s35h3 / 会议
        :ord (s35o3 / ordinal-entity :value 3 :unit (s35u3 / 次))
        :mod (s35q / 全体)
        :part-of (s35h2 / 会议
            :ord (s35o2 / ordinal-entity :value 29 :unit (s35u2 / 次))
            :part-of (s35g / government-organization
                :name (s35n / name :op1 "全国" :op2 "人民" :op3 "代表" :op4 "大会" :op5 "常务" :op6 "委员会")
                :ord (s35o1 / ordinal-entity :value 12 :unit (s35u1 / 届)))))
    :ARG1 (s35l / law
        :name (s35n2 / name :op1 "中华" :op2 "人民" :op3 "共和国" :op4 "国歌" :op5 "法"))
    :manner (s35b / 表决-01
        :aspect performance)
    :temporal (s35d / date-entity :year 2017 :month 9 :day 1)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36w / 写下-01
    :ARG0 (s36y / individual-person
        :name (s36n / name :op1 "于海"))
    :ARG1 (s36g / 感慨
        :ARG1-of (s36i / identity-91
            :ARG2 (s36a / and
                :op1 (s36e1 / exist-91
                    :ARG1 (s36z1 / 中
                        :op1 (s36g1 / 国歌))
                    :ARG2 (s36s1 / 故事
                        :topic (s36c / country
                            :name (s36n2 / name :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 (s36z2 / 中
                        :op1 (s36g2 / 国歌))
                    :ARG2 (s36s2 / 精神
                        :mod (s36m / 民族))
                    :aspect state)
                :op3 (s36h / 喝彩-01
                    :ARG1 (s36l / 立法-01
                        :affectee (s36g3 / 国歌
                            :possessor (s36p / person :refer-person 1st :refer-number plural))
                        :temporal (s36f / 终于)
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :temporal (s36af / 后
        :op1 (s36x / 宣布-01
            :ARG1 (s36t / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36th / thing)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37h / 呼吁-01
    :ARG0 (s37y / individual-person
        :name (s37n / name :op1 "于海"))
    :place (s37w / 会上)
    :ARG2 (s37r / 让-02
        :ARG1 (s37c / 孩子
            :quant (s37q / 更多))
        :ARG2 (s37l / 喜欢-01
            :ARG0 s37c
            :ARG1 (s37a / 艺术
                :mod (s37g / 管乐))
            :aspect state)
        :aspect state)
    :mod (s37z / 曾)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38p / 评为-01
        :ARG1 (s38y / individual-person
            :name (s38n / name :op1 "于海"))
        :ARG2 (s38w / award
            :name (s38n2 / name :op1 "北京" :op2 "十大" :op3 "杰出" :op4 "青年")
            :ord (s38o / ordinal-entity :value 4 :unit (s38u / 届)))
        :temporal (s38d / date-entity :year 2000)
        :aspect performance)
    :op2 (s38x / 评选-01
        :ARG0 (s38m / magazine
            :name (s38n3 / name :op1 "音乐" :op2 "周报"))
        :ARG1 s38y
        :ARG2 (s38r / 人物
            :mod (s38nn / 年度)
            :topic (s38t / 音乐)
            :place (s38c / country
                :name (s38n4 / name :op1 "中国"))
            :temporal (s38d2 / date-entity :year 2009))
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39s / 授予-01
    :ARG0 (s39z / 政治部
        :mod (s39t / 总)
        :part (s39a / armed-organization
            :name (s39n / name :op1 "解放军")))
    :ARG1 (s39b / and
        :op1 (s39m1 / 名师
            :mod (s39d / 德艺双馨))
        :op2 (s39m2 / 名家
            :mod s39d))
    :ARG2 (s39i / implicit-argument)
    :temporal (s39dt / date-entity :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40e / 评价-02
        :ARG0 (s40p / newspaper
            :name (s40n / name :op1 "解放军报")
            :ARG1-of (s40c / 出版-01
                :temporal (s40d / date-entity :year 1995 :month 11 :day 20)
                :aspect performance))
        :ARG1 (s40y / individual-person
            :name (s40n2 / name :op1 "于海"))
        :manner (s40t / 题
            :ARG0-of (s40w / 为-01
                :ARG1 (s40z / 指挥
                    :mod (s40q / 青年
                        :ord (s40o / ordinal-entity :value 1))
                    :place (s40j / 军中))
                :aspect state))
        :mod (s40zz / 曾)
        :aspect performance)
    :op2 (s40f / 称-02
        :ARG0 s40p
        :ARG1 (s40b / and
            :op1 (s40b1 / 朴实-01
                :ARG0 (s40g / 动作
                    :mod (s40gm / 指挥))
                :aspect state)
            :op2 (s40b2 / 大方-01
                :ARG0 s40g
                :aspect state)
            :op3 (s40b3 / 适度-01
                :ARG0 s40g
                :aspect state)
            :op4 (s40b4 / 严谨-01
                :ARG0 s40g
                :aspect state)
            :op5 (s40b5 / exist-91
                :ARG1 (s40h1 / 中
                    :op1 (s40r1 / 柔))
                :ARG2 (s40r2 / 刚)
                :aspect state)
            :op6 (s40b6 / exist-91
                :ARG1 (s40h2 / 中
                    :op1 s40r2)
                :ARG2 s40r1
                :aspect state)
            :op7 (s40b7 / 闪烁-00
                :ARG0 (s40v / and
                    :op1 (s40v1 / 活力
                        :mod (s40v3 / 生命))
                    :op2 (s40v2 / 光彩))
                :place (s40k / 之间
                    :op1 (s40l / and
                        :op1 (s40l1 / 点
                            :ARG1-of (s40x / 运行-01
                                :ARG0 (s40bt / 指挥棒
                                    :possessor s40y)
                                :aspect activity))
                        :op2 (s40l2 / 线)))
                :aspect state))
        :aspect performance)
    :op3 (s40m / 誉为-01
        :ARG0 (s40jie / 界
            :topic (s40yp / 乐评))
        :ARG1 s40y
        :ARG2 (s40g2 / 指挥家
            :mod (s40jl / 军旅)
            :place (s40gn / 国内)
            :ARG0-of (s40ju / 具-01
                :ARG1 (s40h / and
                    :op1 (s40rq / 人气)
                    :op2 (s40yx / 影响力))
                :aspect state)
            :ARG2-of (s40hd / have-degree-91
                :ARG1 s40g2
                :ARG2 s40ju
                :ARG3 (s40zi / 最)))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i1)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s1i3)
               (document-creation-time :overlap s1i4)
               (document-creation-time :before s1b)
               (document-creation-time :before s1d)
               (s1d :overlap s1k)
               (document-creation-time :before s2d1)
               (document-creation-time :before s2d2)
               (s2d1 :overlap s2r)
               (s2r :overlap s2h)
               (document-creation-time :overlap s2x)
               (s2x :overlap s2h2)
               (document-creation-time :overlap s3h1)
               (s3h1 :overlap s3h2)
               (s3h2 :overlap s3h3)
               (s3h3 :overlap s3h4)
               (s3h4 :overlap s3e)
               (s3e :before s3d)
               (document-creation-time :before s4d)
               (s4d :overlap s4z)
               (s4d :overlap s4p)
               (document-creation-time :before s5e)
               (s5d :overlap s5e)
               (document-creation-time :before s5d)
               (s5e :before s5t)
               (s5t :overlap s5l)
               (s5t :before s5b)
               (s5b :overlap s5s)
               (document-creation-time :before s6d)
               (s6d :overlap s6b)
               (s6b :before s6g)
               (s6g :overlap s6x)
               (document-creation-time :before s7c)
               (s7c :before s7k)
               (s7k :overlap s7z)
               (s7c :overlap s7y)
               (s7c :contained s7b)
               (document-creation-time :before s8w)
               (s8w :overlap s8x)
               (s8w :overlap s8y)
               (s8w :overlap s8z)
               (s8w :before s8v)
               (document-creation-time :before s9e)
               (s9e :overlap s9b)
               (s9b :before s9c)
               (s9c :overlap s9k)
               (document-creation-time :before s10t)
               (s10t :before s10l)
               (s10l :overlap s10m)
               (document-creation-time :before s11t)
               (s11t :overlap s11d)
               (s11d :overlap s11z)
               (s11d :overlap s11e)
               (document-creation-time :before s12l)
               (s12l :overlap s12r)
               (s12r :overlap s12e)
               (s12e :after s12k)
               (s12l :before s12j)
               (s12j :overlap s12q)
               (s12j :after s12h)
               (s12j :after s12d)
               (document-creation-time :before s13t)
               (s13t :overlap s13m)
               (s13t :before s13k)
               (s13k :overlap s13c)
               (document-creation-time :before s14k)
               (s14k :after s14c)
               (s14k :overlap s14x)
               (document-creation-time :before s15j)
               (s15j :after s15l)
               (document-creation-time :before s16f)
               (s16f :after s16j)
               (s16f :overlap s16c)
               (document-creation-time :before s17h)
               (s17h :overlap s17c)
               (s17h :overlap s17z)
               (s17h :overlap s17l)
               (s17l :overlap s17pl)
               (s17l :overlap s17y)
               (s17l :overlap s17s)
               (s17l :overlap s17x2)
               (document-creation-time :before s18z)
               (document-creation-time :before s19t)
               (s19t :before s19j)
               (s19j :overlap s19x)
               (document-creation-time :before s20d1)
               (document-creation-time :before s20d2)
               (document-creation-time :before s20d3)
               (document-creation-time :before s20d4)
               (s20d1 :overlap s20r)
               (s20r :before s20c)
               (s20c :overlap s20d3)
               (s20c :before s20u)
               (s20u :overlap s20d4)
               (s20u :overlap s20g)
               (document-creation-time :before s21d)
               (s21d :overlap s21z)
               (s21z :before s21t)
               (document-creation-time :before s22j)
               (s22j :after s22y)
               (document-creation-time :before s23d)
               (s23d :before s23f)
               (s23f :overlap s23t)
               (s23f :overlap s23u)
               (s23f :before s23h)
               (s23h :overlap s23pj)
               (s23h :overlap s23d1)
               (s23d1 :overlap s23y1)
               (s23d1 :before s23w)
               (document-creation-time :before s24t)
               (s24t :overlap s24j)
               (document-creation-time :overlap s24d)
               (s24d :overlap s24d2)
               (s24d2 :overlap s24c)
               (s24c :overlap s24d3)
               (document-creation-time :before s26d)
               (s26d :overlap s26c)
               (s26c :before s26j)
               (s26j :overlap s26p)
               (document-creation-time :before s26d2)
               (s26d2 :overlap s26l)
               (document-creation-time :before s25c)
               (document-creation-time :overlap s25h)
               (s25h :overlap s25t)
               (s25c :overlap s25i2)
               (document-creation-time :before s27d)
               (s27d :overlap s27e)
               (s27e :before s27t)
               (s27t :overlap s27l)
               (document-creation-time :before s28b)
               (s28b :overlap s28c)
               (s28c :overlap s28u)
               (s28c :overlap s28d)
               (s28c :overlap s28y)
               (s28y :overlap s28f1)
               (s28y :overlap s28f2)
               (s28c :overlap s28k)
               (document-creation-time :before s29a)
               (s29a :overlap s29p)
               (document-creation-time :before s30j)
               (s30j :overlap s30b)
               (document-creation-time :overlap s30m)
               (s30m :overlap s30e)
               (document-creation-time :before s31d)
               (s31d :overlap s31k)
               (s31k :after s31t)
               (s31t :overlap s31cs)
               (s31k :after s31f)
               (s31f :after s31yy)
               (s31f :overlap s31h)
               (s31k :before s31b)
               (s31b :overlap s31z)
               (document-creation-time :before s32f)
               (s32f :overlap s32b)
               (s32b :overlap s32e)
               (document-creation-time :before s33r)
               (s33r :overlap s33h)
               (s33h :overlap s33b)
               (s33b :overlap s33l)
               (s33l :overlap s33p)
               (s33h :overlap s33i)
               (s33h :overlap s33m)
               (s33m :overlap s33z)
               (document-creation-time :before s34x)
               (s34x :overlap s34f)
               (s34f :overlap s34l)
               (s34f :overlap s34s)
               (document-creation-time :before s35d)
               (s35d :overlap s35t)
               (s35t :overlap s35b)
               (document-creation-time :before s36w)
               (s36w :after s36x)
               (s36x :before s36t)
               (s36w :overlap s36i)
               (s36i :overlap s36e1)
               (s36i :overlap s36e2)
               (s36i :overlap s36h)
               (s36h :overlap s36l)
               (document-creation-time :before s37h)
               (s37h :overlap s37r)
               (s37r :overlap s37l)
               (document-creation-time :before s38d)
               (s38d :overlap s38p)
               (document-creation-time :before s38d2)
               (s38d2 :overlap s38x)
               (document-creation-time :before s39dt)
               (s39dt :overlap s39s)
               (document-creation-time :before s40d)
               (s40d :overlap s40c)
               (s40c :before s40e)
               (s40e :overlap s40w)
               (s40e :overlap s40f)
               (s40f :overlap s40b1)
               (s40f :overlap s40b2)
               (s40f :overlap s40b3)
               (s40f :overlap s40b4)
               (s40f :overlap s40b5)
               (s40f :overlap s40b6)
               (s40f :overlap s40b7)
               (s40b7 :overlap s40x)
               (s40e :before s40m)
               (s40m :overlap s40ju))
    :modal ((root :modal author)
            (author :full-affirmative s1i1)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1i3)
            (author :full-affirmative s1i4)
            (author :full-affirmative s1h)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s2r)
            (author :full-affirmative s2h)
            (author :full-affirmative s2x)
            (author :full-affirmative s2h2)
            (author :full-affirmative s3h1)
            (author :full-affirmative s3h2)
            (author :full-affirmative s3h3)
            (author :full-affirmative s3h4)
            (author :full-affirmative s3e)
            (author :full-affirmative s3d)
            (author :full-affirmative s4z)
            (author :full-affirmative s4d)
            (author :full-affirmative s4p)
            (author :full-affirmative s5t)
            (author :full-affirmative s5l)
            (author :full-affirmative s5e)
            (author :full-affirmative s5h)
            (author :full-affirmative s5b)
            (author :full-affirmative s5s)
            (author :full-affirmative s5l2)
            (author :full-affirmative s6b)
            (author :full-affirmative s6g)
            (author :full-affirmative s6x)
            (author :full-affirmative s7c)
            (author :full-affirmative s7k)
            (author :full-affirmative s7z)
            (author :neutral-affirmative s7y)
            (author :full-affirmative s8x)
            (author :full-affirmative s8y)
            (author :full-affirmative s8w)
            (author :full-affirmative s8z)
            (author :full-affirmative s8v)
            (author :full-affirmative s9b)
            (author :full-affirmative s9c)
            (author :full-affirmative s9k)
            (author :full-affirmative s10t)
            (author :full-negative s10l)
            (author :full-negative s10m)
            (author :full-affirmative s11d)
            (author :full-affirmative s11z)
            (author :full-affirmative s11e)
            (author :full-negative s12l)
            (author :full-affirmative s12r)
            (author :full-affirmative s12e)
            (author :full-affirmative s12k)
            (author :full-affirmative s12j)
            (author :full-affirmative s12h)
            (author :full-affirmative s12q)
            (author :full-affirmative s13t)
            (author :full-negative s13m)
            (author :full-affirmative s13k)
            (author :full-affirmative s13c)
            (author :full-affirmative s14k)
            (author :full-affirmative s14x)
            (author :full-affirmative s14c)
            (author :full-negative s15j)
            (author :full-affirmative s15l)
            (author :full-affirmative s16f)
            (author :full-affirmative s16c)
            (author :full-affirmative s16j)
            (author :full-affirmative s17h)
            (author :full-affirmative s17c)
            (author :full-affirmative s17s)
            (author :full-affirmative s17z)
            (author :full-affirmative s17l)
            (author :full-affirmative s17y)
            (author :full-affirmative s17pl)
            (author :full-affirmative s17x2)
            (author :full-affirmative s18z)
            (author :full-affirmative s19t)
            (author :full-affirmative s19j)
            (author :full-affirmative s19x)
            (author :full-affirmative s20r)
            (author :full-affirmative s20h)
            (author :full-affirmative s20c)
            (author :full-affirmative s20h2)
            (author :full-affirmative s20u)
            (author :full-affirmative s20g)
            (author :full-affirmative s21z)
            (author :full-affirmative s21t)
            (author :full-affirmative s22j)
            (author :full-affirmative s23f)
            (author :full-affirmative s23t)
            (author :full-affirmative s23u)
            (author :full-affirmative s23h)
            (author :full-affirmative s23pj)
            (author :full-affirmative s23d1)
            (author :full-affirmative s23y1)
            (author :full-affirmative s23w)
            (author :full-affirmative s24d)
            (author :full-affirmative s24d2)
            (author :full-affirmative s24c)
            (author :full-affirmative s24d3)
            (author :full-affirmative s24j)
            (author :full-affirmative s24h)
            (author :full-affirmative s25h)
            (author :full-affirmative s25c)
            (author :full-affirmative s25t)
            (author :full-affirmative s26c)
            (author :full-affirmative s26h)
            (author :full-affirmative s26j)
            (author :full-affirmative s26p)
            (author :full-affirmative s26l)
            (author :full-affirmative s27t)
            (author :full-affirmative s27l)
            (author :full-affirmative s27e)
            (author :full-affirmative s27h)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28u)
            (author :full-affirmative s28d)
            (author :full-affirmative s28f1)
            (author :full-affirmative s28f2)
            (author :full-affirmative s28y)
            (author :full-affirmative s28k)
            (author :full-affirmative s29a)
            (author :full-affirmative s29p)
            (author :full-affirmative s30j)
            (author :full-affirmative s30b)
            (author :full-negative s30m)
            (author :full-negative s30e)
            (author :full-affirmative s31k)
            (author :full-affirmative s31f)
            (author :full-affirmative s31h)
            (author :full-affirmative s31yy)
            (author :full-affirmative s31t)
            (author :full-affirmative s31cs)
            (author :full-affirmative s31b)
            (author :full-negative s31z)
            (author :full-affirmative s32b)
            (author :full-affirmative s32e)
            (author :full-affirmative s32f)
            (author :full-affirmative s33r)
            (author :full-affirmative s33h)
            (author :full-affirmative s33b)
            (author :full-affirmative s33l)
            (author :full-affirmative s33p)
            (author :full-affirmative s33i)
            (author :full-affirmative s33m)
            (author :full-affirmative s33z)
            (author :full-affirmative s34x)
            (author :full-affirmative s34f)
            (author :full-affirmative s34l)
            (author :full-affirmative s34s)
            (author :full-affirmative s35t)
            (author :full-affirmative s35b)
            (author :full-affirmative s36w)
            (author :full-affirmative s36i)
            (author :full-affirmative s36e1)
            (author :full-affirmative s36e2)
            (author :full-affirmative s36h)
            (author :full-affirmative s36l)
            (author :full-affirmative s36x)
            (author :full-affirmative s36t)
            (author :full-affirmative s37h)
            (author :full-affirmative s37r)
            (author :full-affirmative s37l)
            (author :full-affirmative s38p)
            (author :full-affirmative s38x)
            (author :full-affirmative s39s)
            (author :full-affirmative s40e)
            (author :full-affirmative s40c)
            (author :full-affirmative s40w)
            (author :full-affirmative s40f)
            (author :full-affirmative s40b1)
            (author :full-affirmative s40b2)
            (author :full-affirmative s40b3)
            (author :full-affirmative s40b4)
            (author :full-affirmative s40b5)
            (author :full-affirmative s40b6)
            (author :full-affirmative s40b7)
            (author :full-affirmative s40x)
            (author :full-affirmative s40m)
            (author :full-affirmative s40ju))
    :coref ((s1y :same-entity s3p)
            (s3p :same-entity s4y)
            (s4y :same-entity s5p)
            (s5p :same-entity s6y)
            (s6y :same-entity s7p)
            (s7p :same-entity s8p)
            (s8p :same-entity s9y)
            (s9y :same-entity s10p)
            (s10p :same-entity s12y)
            (s12y :same-entity s13p)
            (s13p :same-entity s14y)
            (s14y :same-entity s15p)
            (s15p :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18p)
            (s18p :same-entity s19y)
            (s19y :same-entity s20y)
            (s20y :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25y)
            (s25y :same-entity s26y)
            (s26y :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s31y)
            (s31y :same-entity s32p)
            (s32p :same-entity s33y)
            (s33y :same-entity s34p)
            (s34p :same-entity s36y)
            (s36y :same-entity s37y)
            (s37y :same-entity s38y)
            (s38y :same-entity s40y)
            (s1o :same-entity s2o)
            (s2o :same-entity s11o)
            (s11o :same-entity s13o)
            (s13o :same-entity s14o)
            (s14o :same-entity s16g)
            (s14o :same-entity s17o)
            (s2o :same-entity s20o)
            (s20o :same-entity s20o2)
            (s5t :same-event s27t)
            (s5e :same-event s27e)
            (s5r :same-event s27r)
            (s5g :same-entity s28g)
            (s28g :same-entity s29g)
            (s29g :same-entity s30g)
            (s30g :same-entity s33g)
            (s33g :same-entity s34g)
            (s34g :same-entity s36g1)
            (s5l :same-event s27l)
            (s5l :same-event s33l)
            (s33l :same-event s36l)
            (s1k :same-event s13k)
            (s13k :same-event s14c)
            (s2r :same-event s20r)
            (s3h1 :same-event s5c)
            (s5c :same-entity s26w)
            (s5t :same-event s28b)
            (s5l :same-event s37r)
            (s35l :same-entity s31l)
            (s35t :same-event s36t)
            (s20h2 :same-event s20c)
            (s10t :same-event s12h)
            (s12h :same-event s13b)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i5 / identity-91
        :ARG1 (s1i3 / individual-person
            :name (s1n4 / name
                :op1 "于海"))
        :ARG2 (s1x11 / 人
            :place (s1c2 / city
                :name (s1n3 / name
                    :op1 "日照")
                :place (s1p / province
                    :name (s1n2 / name
                        :op1 "山东"))))
        :aspect state)
    :op2 (s1i6 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x10 / 指挥家
            :ARG3-of (s1h3 / have-org-role-91
                :ARG2 (s1x12 / 军旅
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "中华"
                            :op2 "人民"
                            :op3 "共和国")))))
        :aspect state)
    :op3 (s1i7 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x6 / 指挥
            :mod (s1x7 / 国家)
            :mod (s1x8 / 一级))
        :aspect state)
    :op4 (s1i8 / implicit-predicate
        :ARG1 s1i3
        :ARG1 (s1x2 / 军衔
            :ARG1-of (s1i4 / identity-91
                :ARG2 (s1x3 / 少将
                    :mod (s1x4 / 陆军))))
        :aspect state)
    :op5 (s1x / 毕业-01
        :ARG0 s1i3
        :ARG1 (s1a2 / and
            :op1 (s1u / university
                :name (s1n5 / name
                    :op1 "中央"
                    :op2 "音乐"
                    :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name
                    :op1 "北京"
                    :op2 "大学")))
        :aspect performance)
    :op6 (s1x5 / 考入-01
        :ARG0 s1i3
        :ARG1 (s1o / organization
            :name (s1n7 / name
                :op1 "中国"
                :op2 "人民"
                :op3 "解放军"
                :op4 "军乐团"))
        :temporal (s1d2 / date-entity
            :year 1970)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 任-01
        :ARG0 (s2i2 / implicit-argument)
        :ARG1 (s2c / consecutive
            :op1 (s2x2 / 演奏员
                :ARG3-of (s2h / have-org-role-91
                    :ARG2 (s2a3 / armed-organization
                        :name (s2n2 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s2x3 / 指挥
                :ARG3-of s2h)
            :op3 (s2x4 / 队长
                :mod (s2x8 / 乐队)
                :ARG3-of s2h)
            :op4 (s2x5 / 团长
                :mod (s2x9 / 副)
                :ARG3-of s2h)
            :op5 (s2x6 / 团长
                :ARG3-of s2h))
        :aspect state
        :duration (s2x14 / 间
            :op1 (s2d2 / date-entity
                :year 1990)
            :op2 (s2d3 / date-entity
                :month 7
                :year 2011)))
    :op2 (s2x10 / 现任-01
        :ARG0 s2i2
        :ARG1 (s2x11 / 总监
            :mod (s2x12 / 音乐)
            :ARG3-of (s2h2 / have-org-role-91
                :ARG2 s2a3))
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3i3 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG2 (s3a3 / and
            :op1 (s3x10 / 委员
                :ARG3-of (s3h5 / have-org-role-91
                    :ARG2 (s3p3 / political-organization
                        :name (s3n6 / name
                            :op1 "全国"
                            :op2 "政协")
                        :ord (s3a4 / and
                            :op1 (s3o5 / ordinal-entity
                                :unit (s3x11 / 届)
                                :value 11)
                            :op2 (s3o6 / ordinal-entity
                                :unit (s3x12 / 届)
                                :value 12)))))
            :op2 (s3x8 / 委员
                :ARG3-of (s3h3 / have-org-role-91
                    :ARG2 (s3o3 / organization
                        :name (s3n4 / name
                            :op1 "全国"
                            :op2 "文联"))))
            :op3 (s3x7 / 主席
                :ARG3-of (s3h2 / have-org-role-91
                    :ARG2 (s3o2 / organization
                        :name (s3n3 / name
                            :op1 "中国"
                            :op2 "音协"
                            :op3 "管乐"
                            :op4 "学会"))))
            :op4 (s3x6 / 理事
                :ARG3-of (s3h / have-org-role-91
                    :ARG2 (s3o / organization
                        :name (s3n2 / name
                            :op1 "中国"
                            :op2 "音乐家"
                            :op3 "协会")))))
        :aspect state)
    :op2 (s3x / 享受-01
        :ARG0 s3i3
        :ARG1 (s3x2 / 津贴
            :ARG1-of (s3x3 / 颁发-01
                :ARG0 (s3g / government-organization
                    :name (s3n / name
                        :op1 "国务院"))
                :aspect performance)
            :mod (s3x4 / 政府)
            :mod (s3x5 / 特殊))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4h / have-reason-91
    :ARG1 (s4x9 / 知名-01
        :ARG0 (s4i3 / individual-person
            :name (s4n / name
                :op1 "于海"))
        :aspect state)
    :ARG2 (s4x / 担任-01
        :ARG0 s4i3
        :ARG1 (s4x2 / 指挥
            :mod (s4x3 / 演奏-01
                :ARG1 (s4x4 / 国歌)
                :aspect performance)
            :place (s4x5 / 活动
                :topic (s4x6 / 庆典
                    :mod (s4x7 / 重大)
                    :mod (s4x8 / 国家))))
        :frequency (s4x10 / 多次)
        :mod (s4x11 / 曾)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5x6 / 提出-01
        :ARG0 (s5i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s5x8 / 提案-01
            :ARG0 s5i2
            :ARG1 (s5x9 / 立法-01
                :affectee (s5x10 / 国歌)
                :aspect process)
            :aspect performance)
        :place (s5x7 / 会议
            :mod (s5g2 / government-organization
                :name (s5n2 / name
                    :op1 "全国"
                    :op2 "政协")))
        :temporal (s5x / 后
            :op1 (s5x2 / 当选-01
                :ARG0 s5i2
                :ARG1 (s5x3 / 委员
                    :ARG3-of (s5h / have-org-role-91
                        :ARG2 (s5g / government-organization
                            :name (s5n / name
                                :op1 "全国"
                                :op2 "政协"))))
                :temporal (s5d / date-entity
                    :year 2008)
                :aspect performance))
        :duration (s5t / temporal-quantity
            :quant 10
            :unit (s5x4 / 年))
        :frequency (s5x5 / 连续)
        :aspect habitual)
    :op2 (s5x11 / 成为-01
        :ARG0 s5i2
        :ARG1 (s5x12 / 人
            :ARG0-of (s5x13 / 建议-01
                :ARG1 (s5x15 / 立法-01
                    :affectee (s5x16 / 国歌)
                    :aspect process)
                :aspect performance)
            :mod (s5x14 / 主要))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 出生-01
        :ARG0 (s6i2 / individual-person
            :name (s6n / name
                :op1 "于海"))
        :temporal (s6d / date-entity
            :year 1955
            :month 3)
        :place (s6c / city
            :name (s6n2 / name
                :op1 "日照")
            :place (s6p / province
                :name (s6n3 / name
                    :op1 "山东")))
        :aspect performance)
    :op2 (s6x2 / 成长-01
        :ARG0 s6x
        :place (s6c2 / city
            :name (s6n4 / name
                :op1 "高密"))
        :aspect performance)
    :op3 (s6x3 / 喜欢-01
        :ARG0 s6i2
        :ARG1 (s6x4 / 文艺)
        :temporal (s6x5 / 从小)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 参加-01
        :ARG0 (s7i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s7x25 / 宣传队
            :possessor (s7x26 / 学校))
        :temporal (s7b / between
            :op1 (s7x22 / 年级
                :ord (s7o / ordinal-entity
                    :value 3)
                :temporal (s7x24 / 小学))
            :op2 (s7x23 / 年级
                :value 4
                :temporal s7x24))
        :aspect endeavor)
    :op2 (s7x5 / 开始-01
        :ARG0 s7i2
        :ARG1 (s7x6 / 自学-01
            :ARG0 s7i2
            :ARG1 (s7x7 / 乐器
                :mod (s7x8 / 民族)
                :example (s7a2 / and
                    :op1 (s7x9 / 竹笛)
                    :op2 (s7x10 / 口琴)
                    :op3 (s7x11 / 二胡)
                    :op4 (s7x12 / 等)))
            :aspect endeavor)
        :aspect performance)
    :op3 (s7x13 / 演奏-01
        :ARG0 s7i2
        :ARG1 (s7a3 / and
            :op1 (s7x14 / 歌
                :topic (s7x18 / 语录))
            :op2 (s7x15 / 片段
                :part (s7x16 / 戏
                    :topic (s7x17 / 样板))))
        :instrument (s7x19 / 乐器
            :quant (s7x20 / 一些))
        :temporal (s7x21 / 当时)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8x10 / 为主-01
        :ARG0 (s8a / and
            :op1 (s8x5 / 学习-01
                :ARG0 (s8i2 / individual-person
                    :mod (s8x7 / 幼年)
                    :refer-person 3rd
                    :refer-number singular)
                :ARG1 (s8x6 / 音乐)
                :aspect performance)
            :op2 (s8x4 / 了解-02
                :ARG0 s8i2
                :ARG1 (s8s / s8x7)
                :aspect performance))
        :ARG1 (s8x8 / 摸索-02
            :ARG0 s8i2
            :aspect performance)
        :aspect state)
    :op2 (s8x / 尽显-00
        :ARG0 (s8x2 / 天赋
            :mod (s8x3 / 音乐)
            :possessor s8i2)
        :temporal (s8x9 / 之后)
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 虚报-01
        :ARG0 (s9i2 / individual-person
            :name (s9n / name
                :op1 "于海")
            :age (s9t / temporal-quantity
                :quant 13
                :unit (s9x6 / 岁)))
        :ARG1 (s9x7 / 年龄)
        :temporal (s9x8 / 底
            :part-of (s9d / date-entity
                :year 1968))
        :aspect performance)
    :op2 (s9x2 / 报名-01
        :ARG0 (s9s / s9i2)
        :aspect performance
        :purpose (s9x3 / 参加-01
            :ARG0 s9i2
            :ARG1 (s9x4 / 兵
                :topic (s9x5 / 工程))
            :aspect performance)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10x / 通过-03
        :ARG0 (s10i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s10a / and
            :op1 (s10x2 / 体检)
            :op2 (s10x3 / 政审))
        :mod (s10x4 / 全部)
        :aspect performance)
    :ARG2 (s10x5 / 录取-01
        :ARG1 s10i2
        :reason (s10x6 / 满-02
            :ARG0 (s10x8 / 年龄)
            :ARG1 (s10x7 / 要求)
            :aspect state
            :polarity -)
        :aspect performance
        :polarity -))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11x / 到-01
        :ARG0 (s11a2 / armed-organization
            :name (s11n4 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :ARG1 (s11p / province
            :name (s11n / name
                :op1 "山东"))
        :aspect performance
        :temporal (s11d / date-entity
            :month 10
            :year 1969)
        :purpose (s11x2 / 招生-01
            :ARG0 s11a2
            :aspect performance))
    :op2 (s11e / exist-91
        :ARG1 (s11c / city
            :name (s11n2 / name
                :op1 "高密")
            :mod (s11x5 / 整个))
        :ARG2 (s11x6 / 名额
            :quant 8
            :unit (s11x7 / 个))
        :mod (s11x8 / 只)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12b / but-01
    :ARG1 (s12h3 / have-reason-91
        :ARG1 (s12x6 / 接到-01
            :ARG0 (s12i3 / individual-person
                :name (s12n2 / name
                    :op1 "于海"))
            :ARG1 (s12x9 / 通知
                :ARG0-of (s12x10 / 让-02
                    :ARG1 s12i3
                    :ARG2 (s12x11 / 体检-01
                        :ARG1 s12i3
                        :frequency (s12x12 / 再次)
                        :aspect performance)))
            :temporal (s12x13 / 后
                :op1 (s12t / temporal-quantity
                    :quant (s12x14 / 数)
                    :unit (s12x15 / 天)))
            :aspect performance)
        :ARG2 (s12x5 / 空缺-01
            :place (s12x7 / 县
                :mod (s12x8 / 临))
            :aspect state))
    :ARG2 (s12h / have-reason-91
        :ARG1 (s12x / 入选-01
            :ARG0 s12i3
            :aspect performance
            :polarity -)
        :ARG2 (s12e / exist-91
            :ARG0 (s12x2 / 肺部)
            :ARG1 (s12x3 / 钙化点)
            :reason (s12x4 / 咳嗽-01
                :ARG0 s12i3
                :aspect habitual)
            :aspect state)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13c / consecutive
    :op1 (s13x / 通过-03
        :ARG0 (s13i2 / individual-person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s13x4 / 满-02
                :ARG1 (s13t / temporal-quantity
                    :quant 15
                    :unit (s13x13 / 岁))
                :temporal (s13x5 / 当时)
                :aspect state
                :polarity -))
        :ARG1 (s13x7 / 体检)
        :manner (s13x6 / 顺利)
        :aspect performance)
    :op2 (s13x3 / 考入-01
        :ARG0 s13i2
        :ARG1 (s13a / armed-organization
            :name (s13n / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance
        :mod (s13x10 / 成功)
        :reason (s13x2 / 凭借-01
            :ARG0 s13i2
            :ARG1 (s13a2 / and
                :op1 (s13x9 / 努力
                    :possessor s13i2)
                :op2 (s13x8 / 天赋
                    :possessor s13i2))
            :aspect state)))

# ::snt 14
# sentence level graph:
(s14c / consecutive
    :op1 (s14x / 考入-01
        :ARG1 (s14a2 / armed-organization
            :name (s14n3 / name
                :op1 "解放军"
                :op2 "军乐团"))
        :aspect performance)
    :op2 (s14x2 / 开始-01
        :ARG0 (s14i2 / individual-person
            :name (s14n / name
                :op1 "于海"))
        :ARG1 (s14x3 / 学习-01
            :ARG1 (s14x4 / 音乐)
            :aspect process)
        :mod (s14x7 / 才)
        :aspect activity))

# ::snt 15
# sentence level graph:
(s15x / 接触-00
    :ARG0 (s15i3 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s15x2 / 乐器
        :mod (s15x3 / 西洋))
    :temporal (s15x4 / 之前
        :op1 (s15x5 / 离开-01
            :ARG0 s15i3
            :ARG1 (s15x6 / 家乡)
            :aspect performance))
    :aspect performance
    :polarity -)

# ::snt 16
# sentence level graph:
(s16x / 分配-01
    :ARG0 (s16x2 / 老师)
    :ARG1 (s16x3 / 吹奏-00
        :ARG0 (s16i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s16x4 / 单簧管)
        :aspect habitual)
    :ARG2 s16i3
    :temporal (s16x5 / 后
        :op1 (s16x6 / 进入-01
            :ARG0 s16i3
            :ARG1 (s16x7 / 军乐团)
            :aspect performance))
    :aspect performance)

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / have-reason-91
        :ARG1 (s17h2 / have-91
            :ARG0 (s17x4 / 学员
                :part (s17a3 / armed-organization
                    :name (s17n2 / name
                        :op1 "解放军"
                        :op2 "军乐团")))
            :ARG1 (s17x5 / 时间
                :purpose (s17x7 / 学习-01
                    :ARG0 s17x4
                    :ARG1 (s17x8 / 专业)
                    :aspect performance)
                :ARG0-of (s17x6 / 到-01
                    :ARG0 (s17t / temporal-quantity
                        :quant 1
                        :unit (s17x9 / 小时))
                    :aspect state
                    :polarity -))
            :frequency (s17x11 / 每天)
            :aspect state)
        :ARG2 (s17x / 处于-01
            :ARG0 (s17x2 / 当年)
            :ARG1 (s17x3 / 时期
                :temporal-of (s17e / event
                    :name (s17n / name
                        :op1 "文化"
                        :op2 "大革命")))
            :aspect state))
    :ARG2 (s17x18 / 利用-01
        :ARG0 (s17i3 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s17x19 / 时间
            :duration-of (s17x20 / 休息-01
                :ARG0 (s17x21 / 别人)
                :aspect state))
        :purpose (s17x16 / 练习-01
            :ARG0 s17i3
            :ARG1 (s17x17 / 单簧管)
            :aspect performance)
        :purpose (s17x10 / 学习-01
            :ARG0 s17i3
            :ARG1 (s17a2 / and
                :op1 (s17x23 / 视唱练耳)
                :op2 (s17x12 / 理论
                    :mod (s17x13 / 音乐)))
            :aspect performance)
        :aspect performance
        :mod (s17x22 / 也)))

# ::snt 18
# sentence level graph:
(s18h / have-91
    :ARG0 (s18i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s18x2 / 掌握-01
        :ARG0 s18i2
        :ARG1 (s18x3 / 要领
            :mod (s18x4 / 乐器
                :mod (s18x5 / 西洋)))
        :aspect state)
    :reason (s18x6 / 凭借-01
        :ARG0 s18i2
        :ARG1 (s18a / and
            :op1 (s18x7 / 勤奋)
            :op2 (s18x8 / 悟性))
        :aspect performance)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19c / consecutive
    :op1 (s19x / 脱颖而出-01
        :ARG0 (s19i2 / individual-person
            :name (s19n / name
                :op1 "于海"))
        :ARG1 (s19x8 / 考核
            :temporal (s19x9 / 之后))
        :aspect performance)
    :op2 (s19x2 / 进入-01
        :ARG0 s19i2
        :ARG1 (s19x3 / 阶段
            :duration-of (s19x4 / 学习-01
                :ARG0 s19i2
                :place (s19x5 / 院校)
                :aspect process)
            :mod (s19x6 / 正规)
            :mod (s19x7 / 紧张))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20c / consecutive
    :op1 (s20x / 任-01
        :ARG0 (s20i2 / individual-person
            :name (s20n / name
                :op1 "于海"))
        :ARG1 (s20a2 / and
            :op1 (s20x2 / 演奏员
                :ARG3-of (s20h / have-org-role-91
                    :ARG2 (s20a / armed-organization
                        :name (s20n4 / name
                            :op1 "解放军"
                            :op2 "军乐团"))))
            :op2 (s20x6 / 指挥
                :ARG3-of s20h)
            :op3 (s20x7 / 队长
                :ARG3-of (s20h2 / have-org-role-91
                    :ARG2 (s20x11 / 乐队)))
            :op4 (s20x8 / 团长
                :ARG3 s20h
                :mod (s20x12 / 副)))
        :mod (s20x5 / 先后)
        :duration (s20b / between
            :op1 (s20d4 / date-entity
                :year 1990)
            :op2 (s20d5 / date-entity
                :year 2003
                :month 3))
        :aspect state)
    :op2 (s20x9 / 出任-01
        :ARG0 s20i2
        :ARG1 (s20x10 / 团长
            :ARG3-of (s20h3 / have-org-role-91
                :ARG2 (s20a3 / armed-organization
                    :name (s20n3 / name
                        :op1 "中国"
                        :op2 "人民"
                        :op3 "解放军"
                        :op4 "军乐团"))))
        :temporal (s20d / date-entity
            :year 2003
            :month 3)
        :aspect state)
    :op3 (s20x14 / 不再-01
        :ARG0 (s20x15 / 担任-01
            :ARG0 s20i2
            :ARG1 s20x10
            :aspect state)
        :aspect state
        :temporal (s20x4 / 至
            :op1 (s20d2 / date-entity
                :month 7
                :year 2010))))

# ::snt 21
# sentence level graph:
(s21c / consecutive
    :op1 (s21x / 自办-01
        :ARG0 (s21i2 / implicit-argument)
        :ARG1 (s21a / association
            :name (s21n / name
                :op1 "中国"
                :op2 "音乐家"
                :op3 "协会"
                :op4 "管乐"
                :op5 "学会"))
        :temporal (s21d / date-entity
            :year 2004)
        :aspect performance)
    :op2 (s21x2 / 推举-01
        :ARG1 s21i2
        :ARG2 (s21x3 / 主席
            :mod (s21x4 / 首任))
        :temporal s21d
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22x / 举办-01
    :ARG0 (s22i2 / implicit-argument)
    :ARG1 (s22s / show
        :name (s22n / name
            :op1 "中国"
            :op2 "首届"
            :op3 "非职业"
            :op4 "优秀"
            :op5 "管乐"
            :op6 "团队"
            :op7 "展演"))
    :temporal (s22x2 / 翌年)
    :aspect performance)

# ::snt 23
# sentence level graph:
(s23a / and
    :op1 (s23x20 / 放到-01
        :ARG0 (s23i2 / individual-person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s23x21 / 精力
            :quant (s23x22 / 精力))
        :ARG2 (s23a4 / and
            :op1 (s23x23 / 推广-01
                :ARG0 s23i2
                :ARG1 (s23x25 / 管乐)
                :aspect performance)
            :op2 (s23x24 / 普及-01
                :ARG0 s23i2
                :ARG1 s23x25
                :aspect performance))
        :aspect performance)
    :op2 (s23x / 举办-01
        :ARG0 s23i2
        :ARG1 (s23x2 / 讲座
            :cause-of (s23x3 / 普及-01
                :ARG0 s23i2
                :ARG1 (s23x4 / 音乐)
                :aspect performance))
        :place (s23x5 / 高校
            :mod (s23x6 / 各大))
        :temporal (s23x7 / 先后)
        :aspect performance)
    :op3 (s23x8 / 带队-01
        :ARG0 s23i2
        :aspect performance
        :frequency (s23x9 / 经常)
        :purpose (s23x10 / 演出-01
            :ARG0 s23i2
            :aspect performance
            :ARG0-of (s23x11 / 受到-02
                :ARG1 (s23x12 / 欢迎
                    :mod (s23x13 / 热烈))
                :aspect performance)
            :place (s23a3 / and
                :op1 (s23x17 / 部队
                    :mod (s23x18 / 各地
                        :part (s23x19 / 全国)))
                :op2 (s23x16 / 学校
                    :mod s23x19)
                :op3 (s23x15 / 机关
                    :mod s23x19)
                :op4 (s23x14 / 厂矿
                    :mod s23x19))))
    :temporal (s23x26 / 后
        :op1 (s23d / date-entity
            :month 7
            :year 2010)))

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24x / 担任-01
        :ARG0 (s24i2 / individual-person
            :refer-number singular
            :refer-person 3rd)
        :ARG1 (s24a2 / and
            :op1 (s24x7 / 执委
                :ARG3-of (s24h3 / have-org-role-91
                    :ARG2 (s24a3 / association
                        :name (s24n2 / name
                            :op1 "解放军"
                            :op2 "艺术"
                            :op3 "系列"
                            :op4 "（"
                            :op5 "音乐"
                            :op6 "专业"
                            :op7 "）"
                            :op8 "资格"
                            :op9 "评审"))))
            :op2 (s24x8 / 主任
                :mod (s24x9 / 副)
                :ARG3-of s24h3))
        :aspect performance)
    :op2 (s24x2 / 担任-01
        :ARG0 s24i2
        :ARG1 (s24x10 / 评委
            :place (s24x11 / 比赛
                :topic (s24x12 / 音乐)
                :mod (s24x13 / 全国性)
                :quant (s24x14 / 许多)))
        :aspect performance)
    :op3 (s24x3 / 赴-01
        :ARG0 s24i2
        :ARG1 (s24x17 / 国外)
        :aspect performance
        :frequency (s24x16 / 多次)
        :purpose (s24x15 / 担任-01
            :ARG0 s24i2
            :ARG1 (s24x18 / 评委
                :ARG3-of (s24h2 / have-org-role-91
                    :ARG2 (s24x19 / 大赛
                        :mod (s24x20 / 国际)
                        :topic (s24x21 / 管乐))))
            :aspect performance))
    :op4 (s24x4 / 聘-01
        :ARG0 (s24x5 / 教育部)
        :ARG1 s24i2
        :ARG2 (s24x6 / 常委
            :ARG3-of (s24h / have-org-role-91
                :ARG2 (s24g / government-organization
                    :name (s24n / name
                        :op1 "全国"
                        :op2 "艺术"
                        :op3 "教育"
                        :op4 "委员会"))))
        :temporal (s24d / date-entity
            :year 2010)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25i2 / identity-91
        :ARG1 (s25i3 / individual-person
            :name (s25n4 / name
                :op1 "于海"))
        :ARG2 (s25x8 / 教授
            :mod (s25x9 / 兼职)
            :place (s25x10 / 大学
                :unit (s25x11 / 所)
                :example (s25a3 / and
                    :op1 (s25s / school
                        :name (s25n5 / name
                            :op1 "北京"
                            :op2 "大学"))
                    :op2 (s25s2 / school
                        :name (s25n6 / name
                            :op1 "中国"
                            :op2 "人民"
                            :op3 "大学"))
                    :op3 (s25s3 / school
                        :name (s25n7 / name
                            :op1 "中央"
                            :op2 "音乐"
                            :op3 "学院"))
                    :op4 (s25x12 / 等))
                :quant (s25x13 / 十余)))
        :aspect state)
    :op2 (s25x / 策划-01
        :ARG0 s25i3
        :ARG1 (s25x3 / 活动
            :mod (s25x4 / 大型)
            :example (s25a2 / and
                :op1 (s25f / festival
                    :name (s25n / name
                        :op1 "南昌"
                        :op2 "国际"
                        :op3 "军乐"
                        :op4 "节"))
                :op2 (s25f2 / festival
                    :name (s25n2 / name
                        :op1 "上海"
                        :op2 "管乐"
                        :op3 "节"))
                :op3 (s25f3 / festival
                    :name (s25n3 / name
                        :op1 "中国"
                        :op2 "青岛"
                        :op3 "青少年"
                        :op4 "管乐"
                        :op5 "夏令营"))
                :op4 (s25x5 / 等)))
        :aspect performance)
    :op3 (s25x2 / 担任-01
        :ARG0 s25i3
        :ARG1 (s25x6 / 总监
            :mod (s25x7 / 艺术))
        :aspect state
        :place s25x3))

# ::snt 26
# sentence level graph:
(s26c / consecutive
    :op1 (s26x / 当选-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "于海"))
        :ARG1 (s26x2 / 委员
            :ARG3-of (s26h / have-org-role-91
                :ARG2 (s26x3 / 政协
                    :ord (s26o / ordinal-entity
                        :unit (s26x4 / 届)
                        :value 11)
                    :mod (s26x5 / 全国))))
        :temporal (s26d / date-entity
            :year 2008)
        :aspect performance)
    :op2 (s26x6 / 进入-01
        :ARG0 s26i2
        :ARG1 (s26x9 / 政界)
        :aspect performance
        :temporal (s26x7 / 从此)
        :purpose (s26x8 / 参政-01
            :ARG0 s26i2
            :aspect activity))
    :op3 (s26x10 / 连任-01
        :ARG0 s26i2
        :temporal (s26d2 / date-entity
            :year 2013)
        :aspect state))

# ::snt 27
# sentence level graph:
(s27x / 提出-01
    :ARG0 (s27i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s27x2 / 提案-01
        :ARG0 s27i2
        :ARG1 (s27x3 / 立法-01
            :affectee (s27x4 / 国歌)
            :aspect process)
        :aspect performance)
    :duration (s27t / temporal-quantity
        :quant 10
        :unit (s27x5 / 年))
    :mod (s27x6 / 连续)
    :temporal (s27x7 / 后
        :op1 (s27x8 / 当选-01
            :ARG0 s27i2
            :ARG1 (s27x9 / 委员
                :ARG3-of (s27h / have-org-role-91
                    :ARG2 (s27x10 / 政协
                        :mod (s27x11 / 全国))))
            :temporal (s27d / date-entity
                :year 2008)
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28x / 表示-01
    :ARG0 (s28i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s28x2 / 出现-01
        :ARG0 (s28x3 / 使用-01
            :ARG1 (s28x4 / 国歌)
            :aspect performance)
        :ARG1 (s28x5 / 乱象
            :quant (s28x6 / 一些)
            :example (s28a / and
                :op1 (s28x7 / 改变-01
                    :ARG1 (s28a2 / and
                        :op1 (s28x9 / 速度
                            :mod s28x4)
                        :op2 (s28x10 / 情绪
                            :mod s28x4))
                    :manner (s28x8 / 随意)
                    :aspect performance)
                :op2 (s28a3 / and
                    :op1 (s28x12 / 嬉笑-00
                        :aspect performance)
                    :op2 (s28x13 / 打闹-00
                        :aspect performance)
                    :temporal (s28x14 / 演唱-01
                        :ARG1 s28x4
                        :aspect performance))
                :op3 (s28x16 / 播放-01
                    :ARG1 s28x4
                    :aspect performance
                    :place (s28o / or
                        :op1 (s28x20 / 婚丧)
                        :op2 (s28x21 / 活动
                            :topic (s28x22 / 商业))))))
        :aspect state
        :temporal (s28x15 / 近年来))
    :place (s28x11 / 上
        :op1 (s28x18 / 会))
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29x / 作出-01
    :ARG0 (s29x2 / 人
        :quant (s29x3 / 一些))
    :ARG1 (s29x4 / 行为
        :mod (s29o / or
            :op1 (s29x5 / 尊重
                :polarity -)
            :op2 (s29x6 / 亵渎)
            :op3 (s29x7 / 侮辱
                :mod (s29x8 / 甚至)))
        :example (s29x9 / 篡改-01
            :ARG0 (s29x10 / 人
                :quant (s29x11 / 一些))
            :ARG1 s29x12
            :aspect performance
            :end-state (s29h / have-example-91
                :ARG2 (s29a / and
                    :op1 (s29x14 / 歌
                        :topic (s29x16 / 二奶))
                    :op2 (s29x15 / 歌
                        :topic (s29x17 / 炒股))
                    :op3 (s29x13 / 等)))))
    :affectee (s29x12 / 国歌)
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a2 / and
    :op1 (s30x / 经历-01
        :ARG0 (s30x2 / 国歌)
        :ARG1 (s30x3 / 变动
            :quant (s30x4 / 几)
            :unit (s30x5 / 次))
        :place (s30x6 / 历史)
        :aspect performance)
    :op2 (s30h / have-mod-91
        :ARG0 (s30x7 / 版本
            :mod (s30x8 / 乐谱))
        :ARG1 (s30x9 / 统一)
        :aspect state
        :polarity -)
    :op3 (s30e / exist-91
        :ARG1 (s30x12 / 方面
            :example (s30a / and
                :op1 (s30x13 / 速度
                    :mod (s30x14 / 唱奏))
                :op2 (s30x15 / 力度
                    :mod s30x14)
                :op3 (s30x16 / 等)))
        :ARG2 (s30x10 / 标准
            :mod (s30x11 / 统一))
        :aspect state
        :polarity -))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x / 看到-01
        :ARG0 (s31i2 / individual-person
            :name (s31n / name
                :op1 "于海"))
        :ARG1 (s31x25 / 新闻
            :ARG1-of (s31i3 / identity-91
                :ARG1 (s31x2 / 发现-01
                    :ARG0 (s31x14 / 音乐家
                        :age (s31x15 / 多
                            :op1 70)
                        :unit (s31x16 / 位)
                        :quant 1
                        :mod (s31x17 / 老))
                    :ARG1 (s31e / exist-91
                        :ARG1 (s31x7 / 版本
                            :ARG1-of (s31x8 / 引用-01
                                :ARG0 (s31x9 / 报道-01
                                    :ARG0 (s31x10 / 媒体)
                                    :aspect performance)
                                :aspect performance)
                            :mod (s31x11 / 曲谱
                                :part (s31x12 / 国歌))
                            :unit (s31x13 / 个)
                            :quant 1)
                        :ARG2 (s31x6 / 错误
                            :quant (s31x4 / 几十)
                            :unit (s31x5 / 处)))
                    :aspect state)))
        :temporal (s31x22 / 提交-01
            :ARG1 (s31x23 / 草案
                :mod (s31l / law
                    :name (s31n2 / name
                        :op1 "国歌法")))
            :ARG2 (s31g / government-organization
                :name (s31n3 / name
                    :op1 "全国"
                    :op2 "人大"
                    :op3 "常委会"))
            :purpose (s31x3 / 初审-00)
            :temporal (s31d / date-entity
                :year 2017
                :month 6)
            :aspect performance)
        :aspect state)
    :op2 (s31x18 / 表示-01
        :ARG0 s31i2
        :ARG1 (s31h2 / have-mod-91
            :ARG0 (s31x19 / 现象
                :quant (s31x20 / 这些))
            :ARG1 (s31x21 / 应该
                :degree intensifier)
            :aspect state)
        :aspect performance
        :temporal s31x22))

# ::snt 32
# sentence level graph:
(s32x / 表示-01
    :ARG0 (s32i2 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s32x4 / 存在-01
        :ARG0 (s32x6 / 意识
            :mod (s32x7 / 教育
                :mod (s32x8 / 国歌)))
        :ARG1 (s32x10 / 问题)
        :mod (s32x5 / 也)
        :temporal (s32x9 / 当时)
        :aspect state)
    :temporal (s32x2 / 发表-01
        :ARG0 s32i2
        :ARG1 (s32x3 / 文章)
        :place (s32n / newspaper
            :name (s32n2 / name
                :op1 "中国"
                :op2 "艺术"
                :op3 "报"))
        :aspect performance)
    :aspect state)

# ::snt 33
# sentence level graph:
(s33x / 认为-02
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "于海"))
    :ARG1 (s33h / have-reason-91
        :ARG1 (s33x11 / 必须-01
            :ARG0 (s33x12 / 立法-01
                :purpose (s33x13 / 保护-01
                    :ARG1 (s33x14 / 国歌))))
        :ARG2 (s33h2 / have-reason-91
            :ARG1 (s33x17 / 理应-00
                :ARG0 (s33x3 / 受到-01
                    :ARG1 (s33x5 / 保护-01
                        :ARG0 (s33x16 / 法律)
                        :ARG1 s33x14
                        :aspect process)
                    :aspect performance)
                :aspect state)
            :ARG2 (s33a / and
                :op1 (s33i4 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x9 / 声音
                        :mod (s33x10 / 国家)
                        :ord (s33o / ordinal-entity
                            :value 1))
                    :aspect state)
                :op2 (s33i3 / identity-91
                    :ARG1 s33x14
                    :ARG2 (s33x6 / 标志
                        :mod (s33x7 / 声音
                            :mod (s33x8 / 国家)))
                    :aspect state)))
        :aspect state)
    :reason (s33t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 希望-01
    :ARG0 (s34i2 / individual-person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s34x2 / 反映-02
        :ARG1 (s34a / and
            :op1 (s34x8 / 精神
                :mod (s34x9 / 民族))
            :op2 (s34x5 / 情结
                :mod (s34x6 / 主义
                    :topic (s34x7 / 爱国)))
            :op3 (s34x4 / 故事
                :topic (s34c / country
                    :name (s34n / name
                        :op1 "中国")))
            :ARG0-of (s34x3 / 渗透-01
                :ARG1 (s34x10 / 国歌)
                :aspect performance))
        :medium (s34x11 / 立法-01
            :aspect process)
        :aspect performance)
    :aspect state)

# ::snt 35
# sentence level graph:
(s35x / 表决-01
    :ARG0 (s35x4 / 会议
        :ord (s35o2 / ordinal-entity
            :value 29
            :unit (s35x6 / 次))
        :part (s35p / political-organization
            :name (s35n2 / name
                :op1 "全国"
                :op2 "人民"
                :op3 "代表"
                :op4 "大会"
                :op5 "常务"
                :op6 "委员会")
            :ord (s35o3 / ordinal-entity
                :value 12
                :unit (s35x7 / 届))))
    :ARG1 (s35x2 / 通过-01
        :ARG1 (s35l / law
            :name (s35n / name
                :op1 "中华"
                :op2 "人民"
                :op3 "共和国"
                :op4 "国歌"
                :op5 "法"))
        :aspect performance)
    :aspect performance
    :temporal (s35d / date-entity
        :year 2017
        :month 9
        :day 1)
    :mod (s35x3 / 全体)
    :ord (s35o / ordinal-entity
        :unit (s35x5 / 次)
        :value 3))

# ::snt 36
# sentence level graph:
(s36x / 写下-01
    :ARG0 (s36i2 / individual-person
        :name (s36n / name
            :op1 "于海"))
    :ARG1 (s36x2 / 感慨
        :ARG1-of (s36i3 / identity-91
            :ARG2 (s36a / and
                :op1 (s36e / exist-91
                    :ARG1 (s36x6 / 中
                        :op1 (s36x15 / 国歌))
                    :ARG2 (s36x7 / 故事
                        :topic (s36c / country
                            :name (s36n2 / name
                                :op1 "中国")))
                    :aspect state)
                :op2 (s36e2 / exist-91
                    :ARG1 s36x6
                    :ARG2 (s36x9 / 精神
                        :mod (s36x10 / 民族))
                    :aspect state)
                :op3 (s36x11 / 喝彩-01
                    :ARG1 (s36x12 / 立法-01
                        :temporal (s36x13 / 终于)
                        :affectee (s36x14 / 国歌
                            :possessor (s36p / person
                                :refer-person 1st
                                :refer-number plural))
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :temporal (s36x3 / 后
        :op1 (s36x4 / 宣布-01
            :ARG1 (s36x5 / 通过-01
                :aspect performance)
            :aspect performance))
    :reason (s36t / thing
        :refer-number singular
        :refer-person 3rd)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37x / 呼吁-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "于海"))
    :ARG2 (s37x2 / 让-02
        :ARG1 (s37x6 / 孩子
            :quant (s37x7 / 更多))
        :ARG2 (s37x3 / 喜欢-01
            :ARG0 s37x6
            :ARG1 (s37x4 / 艺术
                :mod (s37x5 / 管乐))
            :aspect state)
        :aspect endeavor)
    :place (s37x8 / 会上)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38x5 / 评为-01
        :ARG1 (s38i3 / individual-person
            :name (s38n3 / name
                :op1 "于海"))
        :ARG2 (s38a2 / award
            :name (s38n / name
                :op1 "北京"
                :op2 "十大"
                :op3 "杰出"
                :op4 "青年")
            :ord (s38o / ordinal-entity
                :unit (s38x6 / 届)
                :value 4))
        :aspect performance
        :temporal (s38d2 / date-entity
            :year 2000))
    :op2 (s38x / 评选-01
        :ARG0 (s38m / magazine
            :name (s38n4 / name
                :op1 "音乐"
                :op2 "周报"))
        :ARG1 (s38x2 / 人物
            :mod (s38x3 / 年度)
            :temporal (s38d / date-entity
                :year 2009)
            :topic (s38x4 / 音乐)
            :place (s38c / country
                :name (s38n2 / name
                    :op1 "中国")))
        :ARG2 s38i3
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39x / 授予-01
    :ARG0 (s39x5 / 政治部
        :mod (s39x6 / 总)
        :part (s39a2 / armed-organization
            :name (s39n / name
                :op1 "解放军")))
    :ARG1 (s39a / and
        :op1 (s39x2 / 名师
            :mod (s39x4 / 德艺双馨))
        :op2 (s39x3 / 名家
            :mod s39x4))
    :ARG2 (s39i2 / implicit-argument)
    :temporal (s39d / date-entity
        :year 2011)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40x / 评价-02
        :ARG0 (s40n / newspaper
            :name (s40n2 / name
                :op1 "解放军报")
            :ARG1-of (s40x4 / 出版-01
                :temporal (s40d / date-entity
                    :year 1995
                    :month 11
                    :day 20)
                :aspect performance))
        :ARG1 (s40i2 / individual-person
            :name (s40n3 / name
                :op1 "于海"))
        :aspect performance
        :instrument (s40x13 / 题
            :ARG0-of (s40x14 / 为-01
                :ARG1 (s40x15 / 指挥
                    :mod (s40x16 / 青年)
                    :place (s40x17 / 军中)
                    :ord (s40o / ordinal-entity
                        :value 1))
                :mod (s40x18 / 曾)
                :aspect state)))
    :op2 (s40x2 / 称-01
        :ARG0 s40n
        :ARG1 s40i2
        :ARG2 (s40a3 / and
            :op1 (s40x34 / 朴实-01
                :ARG0 (s40x19 / 动作
                    :ARG1-of (s40i3 / identity-91
                        :ARG2 (s40x20 / 指挥-01
                            :ARG0 s40i2))))
            :op2 (s40x35 / 大方-01
                :ARG0 s40x19)
            :op3 (s40x22 / 适度-01
                :ARG0 s40x19)
            :op4 (s40x36 / 严谨-01
                :ARG0 s40x19)
            :op5 (s40e / exist-91
                :ARG1 (s40x21 / 柔)
                :ARG2 (s40x23 / 刚)
                :topic s40x19)
            :op6 (s40e2 / exist-91
                :ARG2 (s40x24 / 刚)
                :ARG2 (s40x25 / 柔)
                :topic s40x19)
            :op7 (s40x26 / 闪烁-00
                :ARG0 (s40a5 / and
                    :op1 (s40x27 / 点
                        :mod (s40x29 / 运行-01
                            :ARG1 (s40x30 / 指挥棒
                                :possessor s40i2)))
                    :op2 (s40x28 / 线
                        :mod s40x27))
                :ARG1 (s40a6 / and
                    :op1 (s40x31 / 活力
                        :mod (s40x33 / 生命))
                    :op2 (s40x32 / 光彩
                        :mod s40x33))
                :aspect state))
        :aspect performance)
    :op3 (s40x3 / 誉为-01
        :ARG0 (s40x5 / 界
            :topic (s40x6 / 乐评))
        :ARG1 s40i2
        :ARG2 (s40x7 / 指挥家
            :mod (s40x8 / 军旅)
            :ARG0-of (s40x9 / 具-01
                :ARG1 (s40a2 / and
                    :op1 (s40x10 / 人气)
                    :op2 (s40x11 / 影响力))
                :aspect state)
            :place (s40x12 / 国内))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1i6 :overlap s1i7)
        (s1i7 :overlap s1i8)
        (s1i8 :before s1x)
        (s1d2 :overlap s1x5)
        (s2x14 :overlap s2x)
        (s2x :after s2x10)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x)
        (s3x :overlap s3x3)
        (document-creation-time :overlap s4x9)
        (s4x9 :before s4x)
        (s4x :overlap s4x3)
        (s5x :overlap s5x6)
        (s5x6 :overlap s5x8)
        (s5x6 :before s5x2)
        (s5x6 :after s5x11)
        (s5x11 :overlap s5x13)
        (s6d :overlap s6x)
        (s6x :after s6x2)
        (s6x2 :overlap s6x3)
        (document-creation-time :before s7x)
        (s7x :overlap s7x5)
        (s7x5 :overlap s7x6)
        (s7x5 :overlap s7x13)
        (document-creation-time :before s8x10)
        (s8x10 :overlap s8x5)
        (s8x10 :overlap s8x4)
        (s8x10 :overlap s8x8)
        (s8x10 :after s8x)
        (s9x8 :overlap s9x)
        (s9x :overlap s9x2)
        (s9x2 :overlap s9x3)
        (s9x2 :overlap s10x)
        (s10x :after s10x5)
        (s10x5 :overlap s10x6)
        (s11d :overlap s11x)
        (s11x :overlap s11x2)
        (s11x :overlap s11e)
        (s11e :overlap s12x)
        (s12x5 :overlap s12x6)
        (s12x6 :overlap s12x10)
        (s12x10 :overlap s12x11)
        (s12x6 :before s12e)
        (s12e :before s12x4)
        (s12e :overlap s12x)
        (document-creation-time :before s13x)
        (s13x :overlap s13x4)
        (s13x :overlap s13x3)
        (s13x3 :overlap s13x2)
        (document-creation-time :before s14x)
        (s14x :after s14x2)
        (s14x2 :after s14x3)
        (document-creation-time :before s15x)
        (s15x :after s15x5)
        (document-creation-time :before s16x)
        (s16x :overlap s16x3)
        (s16x :before s16x6)
        (s17x3 :overlap s17x)
        (s17h2 :overlap s17x6)
        (s17x6 :overlap s17x7)
        (s17h2 :overlap s17x)
        (s17h2 :overlap s17x18)
        (s17x18 :overlap s17x20)
        (s17x18 :overlap s17x16)
        (s17x16 :overlap s17x10)
        (document-creation-time :before s18h)
        (s18h :overlap s18x2)
        (s18x2 :overlap s18x6)
        (document-creation-time :before s19x)
        (s19x :after s19x2)
        (s19x2 :overlap s19x4)
        (s20b :overlap s20x)
        (s20d :overlap s20x9)
        (s20x4 :overlap s20x14)
        (s20x14 :overlap s20x15)
        (s21d :overlap s21x)
        (s21x :overlap s21x2)
        (s22x2 :overlap s22x)
        (s21d :after s22x2)
        (s23x26 :overlap s23x20)
        (s23x20 :overlap s23x23)
        (s23x20 :overlap s23x24)
        (s23x20 :overlap s23x)
        (s23x :overlap s23x3)
        (s23x :overlap s23x8)
        (s23x8 :overlap s23x10)
        (s23x10 :overlap s23x11)
        (document-creation-time :before s24x)
        (s24x :overlap s24x2)
        (s24x2 :overlap s24x3)
        (s24x3 :overlap s24x15)
        (s24d :overlap s24x4)
        (document-creation-time :before s25i2)
        (s25i2 :overlap s25x)
        (s25x :overlap s25x2)
        (s26d :overlap s26x)
        (s26d2 :overlap s26x10)
        (s26x :after s26x6)
        (s26d :after s26d2)
        (s27d :overlap s27x8)
        (s27x8 :after s27x)
        (s27x :overlap s27x2)
        (s27x2 :overlap s27x3)
        (document-creation-time :before s28x)
        (s28x :overlap s28x2)
        (s28x2 :overlap s28x4)
        (s28x2 :overlap s28x7)
        (s28x2 :overlap s28x12)
        (s28x12 :overlap s28x14)
        (s28x2 :overlap s28x13)
        (s28x2 :overlap s28x16)
        (document-creation-time :before s29x)
        (s29x :overlap s29x9)
        (document-creation-time :before s30x)
        (s30x :overlap s30h)
        (s31d :overlap s31x)
        (s31d :overlap s31x18)
        (s31x :before s31x2)
        (s31x2 :overlap s31e)
        (s31x2 :before s31x8)
        (s31x8 :overlap s31x9)
        (s31d :overlap s31x22)
        (s31x18 :overlap s31h2)
        (s31x22 :overlap s31x3)
        (document-creation-time :before s32x)
        (s32x :overlap s32x4)
        (s32x :overlap s32x2)
        (document-creation-time :before s33x)
        (s33x :overlap s33x11)
        (s33x11 :overlap s33x12)
        (s33x12 :overlap s33x13)
        (s33x :overlap s33i3)
        (s33x :overlap s33i4)
        (s33x :overlap s33x8)
        (s33x8 :overlap s33x9)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (s34x2 :before s34x3)
        (s34x :overlap s34x11)
        (s35d :overlap s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s36x)
        (s36x :overlap s36e)
        (s36x :overlap s36e2)
        (s36x :overlap s36x11)
        (s36x :before s36x4)
        (s36x4 :before s36x5)
        (document-creation-time :before s37x)
        (s37x :overlap s37x2)
        (s37x2 :overlap s37x3)
        (s38d2 :overlap s38x5)
        (s38x5 :after s38x3)
        (s39d :overlap s39x)
        (s40d :overlap s40x4)
        (s40x :overlap s40x4)
        (s40x :overlap s40x14)
        (s40x :overlap s40x2)
        (s40x26 :overlap s40x29)
        (s40x2 :overlap s40x3)
        (s40x3 :overlap s40x9)
        (s40x2 :overlap s40x34)
        (s40x34 :overlap s40x20)
        (s40x2 :overlap s40x35)
        (s40x2 :overlap s40x22)
        (s40x2 :overlap s40x36)
        (s40x2 :overlap s40e)
        (s40x2 :overlap s40e2))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x5)
        (author :full-affirmative s1i6)
        (author :full-affirmative s1i7)
        (author :full-affirmative s1i8)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x10)
        (root :modal author)
        (author :full-affirmative s3h2)
        (author :full-affirmative s3h3)
        (author :full-affirmative s3h5)
        (author :full-affirmative s3x11)
        (author :full-affirmative s3x3)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x9)
        (root :modal author)
        (author :full-affirmative s5x9)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x2)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x15)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x11)
        (root :modal author)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x3)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x13)
        (author :neutral-affirmative s7x13)
        (root :modal author)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x2)
        (author :full-affirmative s9x3)
        (author :full-affirmative s9i2)
        (author :full-affirmative s9i2)
        (s9i2 :full-affirmative s9x2)
        (s9x2 :unspecified s9x3)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-negative s10x5)
        (author :full-negative s10x6)
        (root :modal author)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11e)
        (root :modal author)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x11)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12x4)
        (author :full-negative s12x)
        (author :full-affirmative s12h)
        (author :full-affirmative s12e)
        (root :modal author)
        (author :full-negative s13x4)
        (author :full-affirmative s13x)
        (author :full-affirmative s13x3)
        (author :full-affirmative s13x2)
        (root :modal author)
        (author :full-affirmative s14x)
        (author :full-affirmative s14x3)
        (author :full-affirmative s14x2)
        (root :modal author)
        (author :full-negative s15x)
        (author :full-affirmative s15x5)
        (root :modal author)
        (author :full-affirmative s16x3)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :full-affirmative s17x7)
        (author :full-affirmative s17x6)
        (author :full-affirmative s17h2)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x20)
        (author :full-affirmative s17x18)
        (author :full-affirmative s17x16)
        (author :full-affirmative s17x10)
        (root :modal author)
        (author :full-affirmative s18x2)
        (author :full-affirmative s18x6)
        (author :full-affirmative s18h)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x4)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x)
        (author :full-affirmative s20x9)
        (author :full-affirmative s20x15)
        (author :full-affirmative s20x14)
        (root :modal author)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x)
        (root :modal author)
        (author :full-affirmative s23x23)
        (author :full-affirmative s23x24)
        (author :full-affirmative s23x20)
        (author :full-affirmative s23x3)
        (author :full-affirmative s23x)
        (author :full-affirmative s23x8)
        (author :full-affirmative s23x10)
        (author :full-affirmative s23x11)
        (root :modal author)
        (author :full-affirmative s24x)
        (author :full-affirmative s24x2)
        (author :full-affirmative s24x3)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x4)
        (root :modal author)
        (author :full-affirmative s25i2)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x2)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x6)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x10)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x2)
        (author :full-affirmative s27x8)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x3)
        (author :full-affirmative s28x7)
        (author :full-affirmative s28x14)
        (author :full-affirmative s28x12)
        (author :full-affirmative s28x13)
        (author :full-affirmative s28x16)
        (author :full-affirmative s28x2)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :full-negative s29x5)
        (author :full-affirmative s29x9)
        (author :full-affirmative s29x)
        (root :modal author)
        (author :full-affirmative s30x)
        (author :full-negative s30h)
        (root :modal author)
        (author :full-affirmative s31x16)
        (author :full-affirmative s31x15)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x22)
        (author :full-affirmative s31x)
        (author :full-negative s31x21)
        (author :full-affirmative s31x18)
        (author :full-affirmative s31x9)
        (author :full-affirmative s31x8)
        (author :full-negative s31h2)
        (root :modal author)
        (author :full-affirmative s32x4)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x)
        (root :modal author)
        (author :full-affirmative s33i3)
        (author :full-affirmative s33i4)
        (author :full-affirmative s33x9)
        (author :strong-partial-affirmative s33x8)
        (author :full-affirmative s33h)
        (author :full-affirmative s33x)
        (root :modal author)
        (author :full-affirmative s34x3)
        (author :full-affirmative s34x11)
        (author :full-affirmative s34x2)
        (author :neutral-affirmative s34x)
        (root :modal author)
        (author :full-affirmative s35x2)
        (author :full-affirmative s35x)
        (root :modal author)
        (author :full-affirmative s36e)
        (author :full-affirmative s36e2)
        (author :full-affirmative s36x12)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36i3)
        (author :full-affirmative s36x5)
        (author :full-affirmative s36x4)
        (author :full-affirmative s36x)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x2)
        (author :full-affirmative s37x)
        (root :modal author)
        (author :full-affirmative s38x2)
        (author :full-affirmative s38x3)
        (author :full-affirmative s38x5)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (author :full-affirmative s40x4)
        (author :full-affirmative s40x)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40x3)
        (author :full-affirmative s40x14)
        (author :full-affirmative s40x26)
        (author :full-affirmative s40x9))
    :coref ((s1i3 :same-entity s2i2)
        (s2i2 :same-entity s3i3)
        (s3i3 :same-entity s4i3)
        (s4i3 :same-entity s5i2)
        (s5i2 :same-entity s6i2)
        (s1c2 :same-entity s6c)
        (s6i2 :same-entity s7i2)
        (s7i2 :same-entity s8i2)
        (s8i2 :same-entity s9i2)
        (s9i2 :same-entity s10i2)
        (s10i2 :same-entity s12i3)
        (s12i3 :same-entity s13i2)
        (s13i2 :same-entity s14i2)
        (s14i2 :same-entity s15i3)
        (s15i3 :same-entity s16i3)
        (s18i2 :same-entity s19i2)
        (s19i2 :same-entity s20i2)
        (s20i2 :same-entity s21i2)
        (s21i2 :same-entity s22i2)
        (s22i2 :same-entity s23i2)
        (s23i2 :same-entity s24i2)
        (s24i2 :same-entity s25i3)
        (s25i3 :same-entity s26i2)
        (s26i2 :same-entity s27i2)
        (s27i2 :same-entity s28i2)
        (s28i2 :same-entity s31i2)
        (s31i2 :same-entity s32i2)
        (s32i2 :same-entity s33i2)
        (s32x4 :same-event s33t)
        (s33i2 :same-entity s34i2)
        (s34i2 :same-entity s36i2)
        (s35x2 :same-event s36x5)
        (s36x5 :same-event s36t)
        (s36i2 :same-entity s37i2)
        (s35x4 :same-entity s37x8)
        (s37i2 :same-entity s38i3)
        (s37i2 :same-entity s39i2)
        (s39i2 :same-entity s40i2)))

### Differences between run 1 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: city :place province; have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; 少将 :mod 陆军; implicit-predicate :aspect state; 考入-01 :ARG1 organization ... (2 more)
  you have, the gold does not: province :part city; 指挥家 :mod 军旅; 指挥家 :place country; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; 军衔 :mod 陆军; identity-91 :aspect state; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长; consecutive :op5 团长; have-org-role-91 :ARG3 团长 ... (3 more)
  you have, the gold does not: 任-01 :ARG1 and; and; and :op1 演奏员; have-org-role-92 :ARG3 演奏员; have-org-role-92; have-org-role-92 :ARG2 armed-organization; have-org-role-92 :aspect state; have-org-role-92 :ARG3 队长; have-org-role-92 :ARG3 团长; and :op2 指挥; have-org-role-92 :ARG3 指挥; and :op3 队长; and :op4 团长; and :op5 团长 ... (5 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 and; and :op1 委员; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; and; and :op2 委员; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 organization; and :op3 主席 ... (9 more)
  you have, the gold does not: and :op1 have-org-role-92; have-org-role-92; have-org-role-92 :ARG1 individual-person; have-org-role-92 :ARG2 political-organization; have-org-role-92 :ARG3 委员; have-org-role-92 :aspect state; and :op2 have-org-role-92; have-org-role-92; have-org-role-92 :ARG1 individual-person; have-org-role-92 :ARG2 organization; have-org-role-92 :ARG3 委员; have-org-role-92 :aspect state; and :op3 have-org-role-92; have-org-role-92 ... (11 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 指挥 :mod 演奏-01; 指挥 :place 活动; 庆典 :mod 重大; 庆典 :mod 国家
  you have, the gold does not: 知名-01 :reason 担任-01; 指挥 :topic 演奏-01; 担任-01 :place 活动; 活动 :mod 重大; 活动 :mod 国家
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 government-organization; government-organization ... (8 more)
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 会议 :mod political-organization; political-organization; political-organization :name name; have-org-role-92 :ARG3 委员; have-org-role-92; have-org-role-92 :ARG2 political-organization; have-org-role-92 :aspect state; 提出-01 :manner 连续; and :op2 成为-01 ... (2 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: city :place province; 成长-01 :ARG0 出生-01
  you have, the gold does not: province :part city; 成长-01 :ARG0 individual-person
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 宣传队 :possessor 学校; between :op1 年级; 年级; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 3; 年级 :temporal 小学; between :op2 年级; 年级; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor; 自学-01 :aspect endeavor; and :op1 歌 ... (7 more)
  you have, the gold does not: 宣传队 :mod 学校; between :op1 三; 三; between :op2 四年级; 四年级; 四年级 :mod 小学; 参加-01 :aspect performance; 自学-01 :aspect process; and :op1 语录歌; 语录歌; 片段 :mod 样板戏; 样板戏
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: individual-person :mod 幼年; 学习-01 :aspect performance; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 摸索-02 :aspect performance; 尽显-00 :temporal 之后; 之后
  you have, the gold does not: 学习-01 :aspect state; 了解-02 :ARG1 音乐; 了解-02 :aspect state; 摸索-02 :aspect activity; 为主-01 :temporal 幼年
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: 报名-01 :ARG0 s9i2; s9i2; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程; 参加-01 :aspect performance
  you have, the gold does not: 报名-01 :ARG0 individual-person; 参加-01 :ARG1 工程兵; 工程兵; 参加-01 :aspect process
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: but-91 :ARG1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; 通过-03 :ARG1 and; 通过-03 :mod 全部; 通过-03 :aspect performance; 满-02 :ARG0 年龄
  you have, the gold does not: but-91 :ARG1 通过-01; 通过-01; 通过-01 :ARG0 individual-person; 通过-01 :ARG1 and; 通过-01 :quant 全部; 通过-01 :aspect performance; 满-02 :ARG0 individual-person; 要求 :mod 年龄
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: 招生-01 :aspect performance; exist-91 :mod 只; 只
  you have, the gold does not: 招生-01 :aspect process
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91 :ARG1 接到-01; 让-02 :ARG0 通知; 让-02 :ARG2 体检-01; 体检-01; 体检-01 :ARG1 individual-person; 体检-01 :frequency 再次; 体检-01 :aspect performance; have-reason-91 :ARG2 空缺-01; 空缺-01; 空缺-01 :place 县; 县; 县 :mod 临 ... (9 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; 入选-01 :ARG1 individual-person; exist-91 :ARG1 肺部; individual-person :part 肺部; exist-91 :ARG2 钙化点; 咳嗽-01 :aspect activity; but-91 :ARG2 接到-01; 通知 :topic 让-02; 让-02 :ARG2 体检-00; 体检-00; 体检-00 :ARG0 individual-person; 体检-00 :frequency 再次; 体检-00 :aspect process ... (14 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 通过-03; 通过-03 :ARG0 individual-person; 通过-03 :ARG1 体检; 通过-03 :manner 顺利; 通过-03 :aspect performance; consecutive :op2 考入-01; 考入-01 :mod 成功; 成功; 考入-01 :reason 凭借-01; 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :ARG1 and ... (1 more)
  you have, the gold does not: and :op1 通过-01; 通过-01; 通过-01 :ARG0 individual-person; 通过-01 :ARG1 体检; 通过-01 :manner 顺利; 通过-01 :temporal 后来; 后来; 通过-01 :aspect performance; and :op2 考入-01; 成功-01 :ARG0 考入-01; 成功-01; 成功-01 :aspect state; 考入-01 :reason and; and
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :mod 才; 才; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :manner 正式; 正式; 开始-01 :temporal 之后; 之后; 之后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 individual-person; 接触-01 :ARG1 乐器; 接触-01 :polarity -; 接触-01 :temporal 之前; 接触-01 :aspect performance
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person
  you have, the gold does not: 分配-01 :ARG1 individual-person; 分配-01 :ARG2 吹奏-00; 吹奏-00 :aspect process
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91 :ARG0 学员; have-91 :ARG1 时间; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity; 到-01 :aspect state; 到-01 :polarity -; have-reason-91 :ARG2 处于-01 ... (11 more)
  you have, the gold does not: but-91 :ARG1 have-91; have-91 :ARG1 学员; have-91 :ARG2 时间; 时间 :mod 专业; 学习-01 :aspect process; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; 不足-01 :aspect state; have-91 :reason 处于-01; 处于-01 :ARG0 armed-organization; 处于-01 :temporal 当年; but-91 :ARG2 and; and :op1 利用-01 ... (12 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; have-91 :ARG1 掌握-01; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :ARG1 and; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :reason and; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 学习-01 :duration 阶段; 学习-01 :ARG0 individual-person; 学习-01 :place 院校
  you have, the gold does not: 阶段 :mod 院校; 阶段 :topic 学习-01
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :duration between; consecutive :op2 出任-01; have-org-role-91 :ARG3 团长; have-org-role-91 ... (5 more)
  you have, the gold does not: and :op1 任-01; and; have-org-role-92 :ARG3 演奏员; have-org-role-92; have-org-role-92 :ARG2 armed-organization; have-org-role-92 :aspect state; have-org-role-92 :ARG3 队长; have-org-role-92 :ARG3 团长; have-org-role-92 :ARG3 指挥; 队长 :mod 乐队; 任-01 :temporal between; and :op2 出任-01; have-org-role-92 :ARG3 团长; have-org-role-92 ... (4 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01 :ARG1 association; association; association :name name; consecutive :op2 推举-01; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-01; 自办-01 :ARG1 organization; organization; organization :name name; and :op2 推举-01
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: 精力 :quant 精力; 精力; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; 普及-01 :cause 讲座; 普及-01 :ARG0 individual-person; 普及-01 :ARG1 音乐; 普及-01 :aspect performance; 举办-01 :temporal 先后; 举办-01 :aspect performance; 带队-01 :aspect performance; 演出-01 :aspect performance ... (12 more)
  you have, the gold does not: 精力 :quant 更多; 更多; 放到-01 :temporal 后; 讲座 :topic 音乐; 讲座 :topic 普及-01; 普及-01 :aspect process; 举办-01 :mod 先后; 举办-01 :aspect habitual; and :mod 各地; 各地 :mod 全国; 演出-01 :aspect habitual; 带队-01 :aspect habitual; and :op4 欢迎-01; 欢迎-01 ... (3 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）"; name :op8 "资格"; name :op9 "评审"; have-org-role-91 :ARG3 主任; 担任-01 :aspect performance ... (13 more)
  you have, the gold does not: 执委 :topic 评审; 评审; 评审 :mod 资格; 资格; 评审 :topic 系列; 系列; 系列 :mod 艺术; 艺术; armed-organization :part 系列; armed-organization; armed-organization :name name; identity-91 :ARG1 系列; identity-91; identity-91 :ARG2 专业 ... (16 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 教授; 教授 :place 大学; and :op1 school; school; school :name name; and :op2 school; school; school :name name; and :op3 school; school; school :name name ... (2 more)
  you have, the gold does not: and :op1 have-org-role-92; have-org-role-92; have-org-role-92 :ARG1 individual-person; have-org-role-92 :ARG2 大学; and :op1 university; university; university :name name; and :op2 university; university; university :name name; and :op3 university; university; university :name name; have-org-role-92 :ARG3 教授 ... (1 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 政协 :mod 全国; 全国; 进入-01 :purpose 参政-01; 参政-01; 参政-01 :ARG0 individual-person; 参政-01 :aspect activity; 连任-01 :aspect state
  you have, the gold does not: have-org-role-92 :ARG3 委员; have-org-role-92; have-org-role-92 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; political-organization :ord ordinal-entity; have-org-role-92 :aspect state; 进入-01 :purpose 参政-00; 参政-00; 参政-00 :ARG0 individual-person; 参政-00 :aspect process ... (1 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 提案-01 :aspect performance; 提出-01 :mod 连续; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :mod 全国; 全国; 提出-01 :aspect performance
  you have, the gold does not: 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 提出-01 :place 会议; 会议; 会议 :mod political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; have-org-role-92 :ARG3 委员; have-org-role-92; have-org-role-92 :ARG2 political-organization ... (3 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 使用-01 :aspect performance; 改变-01 :aspect performance; 嬉笑-00 :aspect performance; 打闹-00 :aspect performance; 演唱-01 :aspect performance; 播放-01 :aspect performance; 播放-01 :place or; or; or :op1 婚丧; or :op2 活动; 活动 :topic 商业; 出现-01 :aspect state; 出现-01 :temporal 近年来; 近年来 ... (4 more)
  you have, the gold does not: 使用-01 :aspect habitual; 改变-01 :aspect habitual; 嬉笑-00 :aspect habitual; 打闹-00 :aspect habitual; 国歌; 演唱-01 :aspect activity; 国歌; 播放-01 :place 活动; 活动 :mod 婚丧; 活动 :mod 商业; 播放-01 :aspect habitual; 出现-01 :temporal 来; 来; 来 :op1 近年 ... (4 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; or :op3 侮辱; 侮辱 :mod 甚至; 甚至; 人; 人 :quant 一些; 一些; 篡改-01 :end-state have-example-91; have-example-91 ... (3 more)
  you have, the gold does not: 行为 :mod and; and :op1 不尊重; 不尊重; and :op2 亵渎; and :op3 侮辱; 篡改-01 :result and; and; 歌 :mod 二奶; 歌 :mod 炒股
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 经历-01 :ARG1 变动; 变动; 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; 力度 :mod 唱奏
  you have, the gold does not: 经历-01 :ARG1 变动-01; 变动-01; 变动-01 :ARG1 国歌; 变动-01 :frequency 几次; 几次; 变动-01 :aspect performance; 经历-01 :temporal 历史; have-mod-91 :ARG1 版本; have-mod-91 :ARG2 统一
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: identity-91 :ARG1 发现-01; 音乐家 :age 多; 多; 多 :op1 70; 引用-01 :ARG0 报道-01; 报道-01 :aspect performance; 引用-01 :aspect performance; 曲谱 :part 国歌; 发现-01 :aspect state; name :op1 "国歌法"; 提交-01 :temporal date-entity; 看到-01 :aspect state; 表示-01 :ARG1 have-mod-91; have-mod-91 ... (7 more)
  you have, the gold does not: identity-91 :ARG2 发现-01; 音乐家 :age temporal-quantity; temporal-quantity; temporal-quantity :quant 70; temporal-quantity :unit 多岁; 多岁; 曲谱 :mod 国歌; 引用-01 :place 报道-01; 报道-01 :aspect habitual; 引用-01 :aspect habitual; exist-91 :aspect state; 发现-01 :aspect performance; identity-91 :aspect state; 看到-01 :temporal date-entity ... (12 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 存在-01 :aspect state; 表示-01 :aspect state
  you have, the gold does not: 表示-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 意识; 意识 :mod 国歌; exist-91 :ARG2 问题; exist-91 :temporal 当时; exist-91 :aspect state; 表示-01 :aspect performance
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: 必须-01 :ARG0 立法-01; 立法-01 :purpose 保护-01; have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01; 受到-01 :aspect performance; identity-91 :ARG2 声音; and :op2 identity-91; identity-91; identity-91 :ARG1 国歌; identity-91 :ARG2 标志 ... (5 more)
  you have, the gold does not: 必须-01 :ARG0 保护-01; 保护-01 :ARG0 implicit-argument; implicit-argument; 保护-01 :medium 立法-01; 立法-01 :aspect process; 必须-01 :aspect state; identity-91 :ARG2 and; and; and :op1 声音; and :op2 标志; 标志 :topic 声音; and :op2 理应-00; 理应-00 :ARG1 保护-01; 保护-01 :aspect state
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 主义 :topic 爱国; 渗透-01 :ARG0 and; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01; 反映-02 :aspect performance
  you have, the gold does not: 希望-01 :ARG1 反映-01; 反映-01; 反映-01 :ARG1 and; 主义 :mod 爱国; 渗透-01 :ARG1 and; 渗透-01 :place 国歌; 渗透-01 :aspect state; 反映-01 :medium 立法-01; 反映-01 :aspect process
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity
  you have, the gold does not: 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; government-organization :part 会议; government-organization; government-organization :name name; government-organization :ord ordinal-entity; 通过-01 :ARG0 会议
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: 立法-01 :temporal 终于; thing :refer-number singular; thing :refer-person 3rd
  you have, the gold does not: 中; 中 :op1 国歌; 喝彩-01 :ARG0 individual-person; 国歌; 立法-01 :manner 终于
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 让-02 :aspect endeavor
  you have, the gold does not: 让-02 :aspect process; 呼吁-01 :mod 曾; 曾
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: 评选-01 :ARG1 人物; 评选-01 :ARG2 individual-person
  you have, the gold does not: 评选-01 :ARG1 individual-person; 评选-01 :ARG2 人物
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: 评价-02 :instrument 题; 为-01 :mod 曾; 曾; and :op2 称-01; 称-01; 称-01 :ARG0 newspaper; 称-01 :ARG1 individual-person; 称-01 :ARG2 and; identity-91 :ARG1 动作; identity-91; identity-91 :ARG2 指挥-01; 指挥-01; 指挥-01 :ARG0 individual-person; exist-91 :ARG1 柔 ... (12 more)
  you have, the gold does not: 评价-02 :manner 题; and :op2 称-02; 称-02; 称-02 :ARG0 newspaper; 称-02 :ARG1 and; 动作 :mod 指挥; 指挥; 朴实-01 :aspect state; 大方-01 :aspect state; 适度-01 :aspect state; 严谨-01 :aspect state; exist-91 :ARG1 柔中; 柔中; exist-91 :aspect state ... (17 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative implicit-predicate(s1)); (任-01(s2) :after 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :after 成为-01(s5)); (author :full-affirmative 提案-01(s5)); (city(s1) :same-entity city(s6)); (document-creation-time :before 参加-01(s7)); (参加-01(s7) :overlap 开始-01(s7)); (开始-01(s7) :overlap 演奏-01(s7)); (author :full-affirmative 演奏-01(s7)); (document-creation-time :before 为主-01(s8)); (author :full-affirmative 音乐(s8)); (底(s9) :overlap 虚报-01(s9)); (虚报-01(s9) :overlap 报名-01(s9)); (author :full-affirmative individual-person(s9)); (author :full-affirmative individual-person(s9)) ... (112 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before 毕业-01(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before 间(s2)); (document-creation-time :before date-entity(s2)); (document-creation-time :before date-entity(s2)); (任-01(s2) :overlap have-org-role-92(s2)); (document-creation-time :overlap 现任-01(s2)); (现任-01(s2) :overlap have-org-role-92(s2)); (author :full-affirmative have-org-role-92(s2)); (author :full-affirmative have-org-role-92(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (document-creation-time :overlap have-org-role-92(s3)); (document-creation-time :overlap have-org-role-92(s3)); (document-creation-time :overlap have-org-role-92(s3)); (document-creation-time :overlap have-org-role-92(s3)); (document-creation-time :overlap 享受-01(s3)); (author :full-affirmative have-org-role-92(s3)); (author :full-affirmative have-org-role-92(s3)); (author :full-affirmative have-org-role-92(s3)); (author :full-affirmative have-org-role-92(s3)); (individual-person(s1) :same-entity individual-person(s3)); (document-creation-time :before 提出-01(s5)) ... (212 more)

### Differences between run 2 and the gold

Sentence 1 (于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， )
  the gold has, you do not: have-org-role-91 :ARG3 指挥家; have-org-role-91; have-org-role-91 :ARG2 军旅; 军旅 :place country; and :op4 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 individual-person; implicit-predicate :ARG1 军衔; identity-91 :ARG1 军衔; identity-91 :ARG2 少将; implicit-predicate :aspect state; 考入-01 :ARG1 organization; organization; organization :name name
  you have, the gold does not: 指挥家 :place country; have-org-role-92 :ARG3 指挥家; have-org-role-92; have-org-role-92 :ARG2 军旅; have-org-role-92 :aspect state; and :op4 identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 军衔; 军衔 :mod 少将; identity-91 :aspect state; 考入-01 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 2 (1990 年 至 2011 年 7 月 间 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 、 团长 ， 现任 解放军 军乐团 音乐 总监 )
  the gold has, you do not: 任-01 :ARG0 implicit-argument; implicit-argument; 任-01 :ARG1 consecutive; consecutive; consecutive :op1 演奏员; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; consecutive :op2 指挥; have-org-role-91 :ARG3 指挥; consecutive :op3 队长; have-org-role-91 :ARG3 队长; consecutive :op4 团长; have-org-role-91 :ARG3 团长 ... (6 more)
  you have, the gold does not: 任-01 :ARG1 and; and; and :op1 演奏员; have-org-role-92 :ARG3 演奏员; have-org-role-92; have-org-role-92 :ARG2 armed-organization; have-org-role-92 :aspect state; have-org-role-92 :ARG3 队长; have-org-role-92 :ARG3 团长; and :op2 指挥; have-org-role-92 :ARG3 指挥; and :op3 队长; and :op4 团长; and :op5 团长 ... (5 more)
Sentence 3 (他 同时 也 是 第十一届 、 十二届 全国 政协 委员 ， 全国 文联 委员 ， 中国 音协 管乐 学会 主席 ， 中国 音乐家 协会 理事 ， 享受 国务院)
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; identity-91 :ARG2 and; and :op1 委员; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 political-organization; and; and :op2 委员; have-org-role-91 :ARG3 委员 ... (13 more)
  you have, the gold does not: and :op1 have-org-role-92; have-org-role-92; have-org-role-92 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; have-org-role-92 :ARG2 political-organization; have-org-role-92 :ARG3 委员; have-org-role-92 :aspect state; and :op2 have-org-role-92; have-org-role-92; have-org-role-92 :ARG1 person; have-org-role-92 :ARG2 organization; have-org-role-92 :ARG3 委员 ... (15 more)
Sentence 4 (于海 因 曾 多次 担任 国家 重大 庆典 活动 的 国歌 演奏 指挥 而 知名 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 知名-01; have-reason-91 :ARG2 担任-01; 庆典 :mod 重大; 庆典 :mod 国家; 担任-01 :aspect performance
  you have, the gold does not: 知名-01 :reason 担任-01; 活动 :mod 国家; 活动 :mod 重大; 担任-01 :aspect state
Sentence 5 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 ， 成为 国歌 立法 的 主要 )
  the gold has, you do not: consecutive; consecutive :op1 提出-01; 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 提案-01 :aspect performance; 会议 :mod government-organization; government-organization; government-organization :name name ... (11 more)
  you have, the gold does not: and; and :op1 提出-01; 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 会议 :mod political-organization; political-organization; political-organization :name name; temporal-quantity :mod 连续; 当选-01 :ARG0 person ... (10 more)
Sentence 6 (于海 于 1955 年 3 月 在 山东 日照 出生 ， 成长 于 高密 ， 从小 喜欢 文艺 。)
  the gold has, you do not: 成长-01 :ARG0 出生-01
  you have, the gold does not: 成长-01 :ARG0 individual-person
Sentence 7 (在 小学 三 、 四年级 时 ， 他 参加 了 学校 宣传队 ， 并 开始 自学 竹笛 、 口琴 、 二胡 等 民族 乐器 ， 当时 他 已经 能 用 一些 乐)
  the gold has, you do not: 参加-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 宣传队 :possessor 学校; 年级 :temporal 小学; 年级 :value 4; 年级 :temporal 小学; 参加-01 :aspect endeavor; 开始-01 :ARG0 individual-person; 自学-01 :ARG0 individual-person; 自学-01 :aspect endeavor; 演奏-01 :ARG0 individual-person; and :op1 歌 ... (7 more)
  you have, the gold does not: 参加-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 宣传队 :mod 学校; 年级 :mod 小学; 年级 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 4; 参加-01 :aspect performance; 自学-01 :ARG0 person; 自学-01 :aspect process; 演奏-01 :ARG0 person; and :op1 语录歌 ... (3 more)
Sentence 8 (幼年 的 他 对 音乐 的 学习 和 了解 主要 以 自己 的 摸索 为主 ， 之后 他 的 音乐 天赋 尽显 。)
  the gold has, you do not: 学习-01 :ARG0 individual-person; individual-person; individual-person :mod 幼年; individual-person :refer-person 3rd; individual-person :refer-number singular; 学习-01 :aspect performance; 了解-02 :ARG0 individual-person; 了解-02 :ARG1 s8x7; s8x7; 了解-02 :aspect performance; 摸索-02 :ARG0 individual-person; 摸索-02 :aspect performance; 天赋 :possessor individual-person; 尽显-00 :temporal 之后 ... (2 more)
  you have, the gold does not: 学习-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 学习-01 :aspect state; 了解-02 :ARG0 person; 了解-02 :ARG1 音乐; 了解-02 :aspect state; 摸索-02 :ARG0 person; 摸索-02 :aspect state; 为主-01 :temporal 幼年; 天赋 :possessor person; 尽显-00 :aspect performance
Sentence 9 (1968 年 底 ， 13 岁 的 于海 虚报 了 年龄 ， 报名 参加 工程兵 。)
  the gold has, you do not: 报名-01 :ARG0 s9i2; s9i2; 参加-01 :ARG1 兵; 兵; 兵 :topic 工程; 工程; 参加-01 :aspect performance
  you have, the gold does not: 报名-01 :ARG0 individual-person; 参加-01 :ARG1 工程兵; 工程兵; 参加-01 :aspect process
Sentence 10 (虽然 他 的 体检 、 政审 全部 通过 ， 但 他 因 未满 年龄 要求 而 未 被 录取 。)
  the gold has, you do not: 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 通过-03 :mod 全部; 录取-01 :ARG1 individual-person; 满-02 :ARG0 年龄
  you have, the gold does not: 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 通过-03 :quant 全部; 录取-01 :ARG1 person; 满-02 :ARG0 person; 要求 :mod 年龄
Sentence 11 (1969 年 10 月 ， 解放军 军乐团 到 山东 招生 ， 整个 高密 只有 8 个 名额 。)
  the gold has, you do not: 招生-01 :aspect performance; exist-91 :mod 只; 只
  you have, the gold does not: 招生-01 :aspect process; 名额 :mod 只有; 只有
Sentence 12 (于海 因为 咳嗽 导致 肺部 有 钙化点 而 没能 入选 ， 但 由于 临县 空缺 一个 名额 ， 他 在 数天 后 接到 了 让 他 再次 体检 的 通知 。)
  the gold has, you do not: but-01; but-01 :ARG1 have-reason-91; have-reason-91 :ARG1 接到-01; 让-02 :ARG0 通知; 让-02; 让-02 :ARG1 individual-person; 让-02 :ARG2 体检-01; 体检-01 :ARG1 individual-person; 体检-01 :aspect performance; have-reason-91 :ARG2 空缺-01; 空缺-01 :place 县; 县; 县 :mod 临; 临 ... (5 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; exist-91 :ARG1 肺部; individual-person :part 肺部; exist-91 :ARG2 钙化点; 咳嗽-01 :aspect activity; but-91 :ARG2 接到-01; 通知 :topic 体检-01; 体检-01 :ARG0 individual-person; 体检-01 :aspect process; 接到-01 :reason 空缺-01; 空缺-01 :ARG1 名额; 名额; 名额 :quant 1 ... (4 more)
Sentence 13 (后来 ， 当时 未满 15 岁 的 他 顺利 通过 体检 ， 并 凭借 他 的 努力 和 天赋 ， 成功 考入 了 解放军 军乐团 。)
  the gold has, you do not: consecutive; consecutive :op1 通过-03; 通过-03 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 满-02 :ARG0 individual-person; 满-02 :temporal 当时; consecutive :op2 考入-01; 考入-01 :ARG0 individual-person; 考入-01 :mod 成功; 成功; 考入-01 :reason 凭借-01; 凭借-01 ... (5 more)
  you have, the gold does not: and :op1 通过-03; 通过-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 满-02 :ARG0 person; 通过-03 :temporal 后来; 后来; 通过-03 :temporal 当时; and :op2 考入-01; 考入-01 :ARG0 person; 成功-01 :ARG0 考入-01; 成功-01; 成功-01 :aspect state ... (4 more)
Sentence 14 (考入 解放军 军乐团 之后 ， 于海 才 开始 正式 学习 音乐 。)
  the gold has, you do not: consecutive; consecutive :op1 考入-01; consecutive :op2 开始-01; 开始-01 :ARG0 individual-person; 学习-01 :aspect process; 开始-01 :mod 才; 才; 开始-01 :aspect activity
  you have, the gold does not: 学习-01 :ARG0 individual-person; 学习-01 :manner 正式; 正式; 学习-01 :aspect activity; 开始-01 :temporal 后; 后; 后 :op1 考入-01; 考入-01 :ARG0 individual-person; 开始-01 :aspect performance
Sentence 15 (在 离开 家乡 之前 ， 他 完全 没有 接触 过 西洋 乐器 。)
  the gold has, you do not: 接触-00; 接触-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 接触-00 :ARG1 乐器; 接触-00 :temporal 之前; 离开-01 :ARG0 individual-person; 接触-00 :aspect performance; 接触-00 :polarity -
  you have, the gold does not: 接触-01; 接触-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 接触-01 :ARG1 乐器; 接触-01 :polarity -; 接触-01 :temporal 之前; 离开-01 :ARG0 person; 接触-01 :aspect performance
Sentence 16 (进入 军乐团 后 ， 他 被 老师 分配 吹奏 单簧管 。)
  the gold has, you do not: 分配-01 :ARG1 吹奏-00; 吹奏-00 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 吹奏-00 :aspect habitual; 分配-01 :ARG2 individual-person; 进入-01 :ARG0 individual-person
  you have, the gold does not: 分配-01 :ARG1 person; person; person :refer-person 3rd; person :refer-number singular; 分配-01 :ARG2 吹奏-00; 吹奏-00 :ARG0 person; 吹奏-00 :aspect process; 进入-01 :ARG0 person
Sentence 17 (由于 当年 处于 文化 大革命 时期 ， 解放军 军乐团 的 学员 每天 只有 不到 一个 小时 的 专业 学习 时间 ， 但 他 也 会 利用 别人 休息 的)
  the gold has, you do not: but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-91; have-91 :ARG0 学员; have-91 :ARG1 时间; 时间 :purpose 学习-01; 学习-01 :ARG0 学员; 学习-01 :ARG1 专业; 学习-01 :aspect performance; 到-01 :ARG0 时间; 到-01; 到-01 :ARG0 temporal-quantity; 到-01 :aspect state; 到-01 :polarity - ... (20 more)
  you have, the gold does not: but-91 :ARG1 have-91; have-91 :ARG1 学员; have-91 :ARG2 时间; 时间 :topic 学习-01; 学习-01 :aspect process; 时间 :mod 专业; 不足-01 :ARG0 时间; 不足-01; 不足-01 :ARG2 temporal-quantity; 不足-01 :aspect state; have-91 :reason 处于-01; 处于-01 :ARG1 当年; 处于-01 :ARG2 时期; but-91 :ARG2 and ... (20 more)
Sentence 18 (凭借 勤奋 和 悟性 ， 他 对 西洋 乐器 的 要领 有了 掌握 。)
  the gold has, you do not: have-91; have-91 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-91 :ARG1 掌握-01; 掌握-01 :ARG0 individual-person; 掌握-01 :aspect state; have-91 :reason 凭借-01; 凭借-01; 凭借-01 :ARG0 individual-person; 凭借-01 :ARG1 and; 凭借-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: 掌握-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 掌握-01 :reason and; 掌握-01 :aspect performance
Sentence 19 (在 之后 的 考核 中 ， 于海 脱颖而出 ， 之后 进入 了 正规 和 紧张 的 院校 学习 阶段 。)
  the gold has, you do not: 考核 :temporal 之后; 学习-01 :duration 阶段; 学习-01 :ARG0 individual-person
  you have, the gold does not: 考核 :mod 之后; 阶段 :topic 学习-01; 进入-01 :temporal 之后; 之后
Sentence 20 (于海 在 1990 年 至 2003 年 3 月间 ， 先后 任 解放军 军乐团 演奏员 、 指挥 、 乐队 队长 、 副 团长 ， 2003 年 3 月 出任)
  the gold has, you do not: consecutive; consecutive :op1 任-01; have-org-role-91 :ARG3 演奏员; have-org-role-91; have-org-role-91 :ARG2 armed-organization; have-org-role-91 :ARG3 指挥; have-org-role-91 :ARG3 队长; have-org-role-91; have-org-role-91 :ARG2 乐队; 团长 :ARG3 have-org-role-91; 任-01 :duration between; between; between :op1 date-entity; between :op2 date-entity ... (9 more)
  you have, the gold does not: and :op1 任-01; and; have-org-role-92 :ARG3 演奏员; have-org-role-92; have-org-role-92 :ARG2 armed-organization; have-org-role-92 :aspect state; have-org-role-92 :ARG3 队长; have-org-role-92 :ARG3 团长; have-org-role-92 :ARG3 指挥; 队长 :mod 乐队; 任-01 :duration 间; 间; 间 :op1 date-entity; 间 :op2 date-entity ... (7 more)
Sentence 21 (2004 年 自办 中国 音乐家 协会 管乐 学会 ， 并 被 推举 为 首任 主席 。)
  the gold has, you do not: consecutive; consecutive :op1 自办-01; 自办-01; 自办-01 :ARG0 implicit-argument; 自办-01 :ARG1 association; association; association :name name; 自办-01 :temporal date-entity; 自办-01 :aspect performance; consecutive :op2 推举-01; 推举-01 :temporal date-entity
  you have, the gold does not: and; and :op1 自办-00; 自办-00; 自办-00 :ARG0 implicit-argument; 自办-00 :ARG1 organization; organization; organization :name name; 自办-00 :temporal date-entity; 自办-00 :aspect performance; and :op2 推举-01
Sentence 22 (翌年 举办 “ 中国 首届 非职业 优秀 管乐 团队 展演 ” 。)
  the gold has, you do not: 举办-01 :ARG0 implicit-argument; implicit-argument
Sentence 23 (2010 年 7 月 后 ， 他 将 更多 的 精力 放到 推广 、 普及 管乐 上 ， 先后 在 各大 高校 举办 音乐 普及 讲座 ， 还 经常 带队 在 )
  the gold has, you do not: 放到-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 精力 :quant 精力; 精力; 推广-01 :ARG0 individual-person; 推广-01 :aspect performance; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance; 举办-01 :ARG0 individual-person; 普及-01 :cause 讲座; 普及-01 :ARG0 individual-person; 普及-01 :aspect performance ... (18 more)
  you have, the gold does not: 放到-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 精力 :quant 更多; 更多; 推广-01 :aspect process; 普及-01 :aspect process; 放到-01 :temporal 后; 举办-01 :ARG0 person; 讲座 :topic 普及-01; 普及-01 :aspect process; 举办-01 :mod 先后; 举办-01 :aspect habitual ... (11 more)
Sentence 24 (他 还 担任 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 、 副 主任 ， 担任 许多 全国性 音乐 比赛 的 评委 ， 多次 赴 国外 担任 国)
  the gold has, you do not: 担任-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; have-org-role-91 :ARG3 执委; have-org-role-91; have-org-role-91 :ARG2 association; association; association :name name; name :op3 "系列"; name :op4 "（"; name :op5 "音乐"; name :op6 "专业"; name :op7 "）" ... (20 more)
  you have, the gold does not: 担任-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 执委 :mod 评审; 评审; 评审 :mod 资格; 资格; 执委 :place 系列; 系列; 系列 :mod 艺术; 艺术; armed-organization :part 系列; armed-organization ... (20 more)
Sentence 25 (此外 ， 于海 也 是 北京 大学 、 中国 人民 大学 、 中央 音乐 学院 等 十余所 大学 的 兼职 教授 ， 策划 了 南昌 国际 军乐 节 、 上海 )
  the gold has, you do not: and :op1 identity-91; identity-91; identity-91 :ARG1 individual-person; identity-91 :ARG2 教授; 教授 :place 大学; 大学 :example and; and :op1 school; school; school :name name; and :op2 school; school; school :name name; and :op3 school; school ... (4 more)
  you have, the gold does not: and :op1 have-org-role-92; have-org-role-92; have-org-role-92 :ARG1 individual-person; have-org-role-92 :ARG2 大学; include-91 :ARG2 大学; include-91; include-91 :ARG1 and; and :op1 university; university; university :name name; and :op2 university; university; university :name name; and :op3 university ... (7 more)
Sentence 26 (于海 于 2008 年 当选 为 第十一届 全国 政协 委员 ， 从此 进入 政界 参政 ， 并于 2013 年 连任 。)
  the gold has, you do not: consecutive; consecutive :op1 当选-01; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协; 政协; 政协 :ord ordinal-entity; 政协 :mod 全国; 全国; consecutive :op2 进入-01; 参政-01 :aspect activity; consecutive :op3 连任-01
  you have, the gold does not: and; and :op1 当选-01; have-org-role-92 :ARG3 委员; have-org-role-92; have-org-role-92 :ARG2 political-organization; political-organization; political-organization :name name; name; name :op1 "全国"; name :op2 "政协"; political-organization :ord ordinal-entity; have-org-role-92 :aspect state; and :op2 进入-01; 参政-01 :aspect process ... (1 more)
Sentence 27 (自 2008 年 当选 全国 政协 委员 后 ， 他 连续 十年 都 在 全国 政协 会议 上 提出 为 国歌 立法 的 提案 。)
  the gold has, you do not: 提出-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 提出-01 :ARG1 提案-01; 提案-01; 提案-01 :ARG0 individual-person; 提案-01 :ARG1 立法-01; 提案-01 :aspect performance; 提出-01 :mod 连续; 当选-01 :ARG0 individual-person; have-org-role-91 :ARG3 委员; have-org-role-91; have-org-role-91 :ARG2 政协 ... (4 more)
  you have, the gold does not: 提出-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 提出-01 :ARG1 提案; 提案; 提案 :topic 立法-01; 提出-01 :place 会议; 会议; 会议 :mod political-organization; political-organization; political-organization :name name; name; name :op1 "全国" ... (13 more)
Sentence 28 (他 在 会上 表示 ， 近年来 国歌 的 使用 出现 了 一些 乱象 ， 如 随意 改变 国歌 的 速度 、 情绪 ； 在 演唱 国歌 时 嬉笑 、 打闹 ； )
  the gold has, you do not: 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 表示-01 :ARG1 出现-01; 出现-01 :ARG0 使用-01; 使用-01 :aspect performance; 嬉笑-00 :aspect performance; 打闹-00 :aspect performance; and :temporal 演唱-01; 演唱-01 :aspect performance; 播放-01 :aspect performance; 播放-01 :place or ... (12 more)
  you have, the gold does not: 表示-02; 表示-02 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 表示-02 :place 会上; 会上; 表示-02 :ARG1 出现-01; 乱象 :topic 使用-01; 使用-01 :aspect state; 嬉笑-00 :temporal 演唱-01; 演唱-01 :aspect activity; 嬉笑-00 :aspect activity; 打闹-00 :temporal 演唱-01 ... (13 more)
Sentence 29 (还有 一些 人 对 国歌 作出 不尊重 、 亵渎 甚至 侮辱 的 行为 ， 例如 被 一些 人 篡改 为 二奶 歌 、 炒股 歌 等 。)
  the gold has, you do not: 行为 :mod or; or; or :op1 尊重; 尊重; 尊重 :polarity -; or :op2 亵渎; or :op3 侮辱; 篡改-01 :end-state have-example-91; have-example-91; have-example-91 :ARG2 and; 歌 :topic 二奶; 歌 :topic 炒股; 作出-01 :affectee 国歌
  you have, the gold does not: 作出-01 :ARG2 国歌; 行为 :mod and; and :op1 不尊重; 不尊重; and :op2 亵渎; and :op3 侮辱; 篡改-01 :ARG2 and; and; 歌 :mod 二奶; 歌 :mod 炒股
Sentence 30 (而 在 历史 上 ， 国歌 经历 了 几次 变动 ， 乐谱 版本 不 统一 ， 在 唱奏 速度 、 力度 等 方面 没有 统一 标准 。)
  the gold has, you do not: 经历-01 :ARG1 变动; 变动; 变动 :quant 几; 几; 变动 :unit 次; 次; 经历-01 :place 历史; have-mod-91 :ARG0 版本; have-mod-91 :ARG1 统一; 力度 :mod 唱奏
  you have, the gold does not: 经历-01 :ARG1 变动-01; 变动-01; 变动-01 :ARG1 国歌; 变动-01 :frequency 几次; 几次; 变动-01 :aspect performance; 经历-01 :temporal 历史; have-mod-91 :ARG1 版本; have-mod-91 :ARG2 统一
Sentence 31 (2017 年 6 月 ， 在 《 国歌法 》 草案 提交 全国 人大 常委会 初审 时 ， 于海 看到 了 一位 70 多岁 的 老 音乐家 发现 媒体 报道 )
  the gold has, you do not: identity-91 :ARG1 发现-01; 音乐家 :age 多; 音乐家 :unit 位; 位; 音乐家 :quant 1; 发现-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 版本; 引用-01 :ARG0 报道-01; 报道-01; 报道-01 :ARG0 媒体; 报道-01 :aspect performance; 曲谱 :part 国歌; 版本 :unit 个 ... (19 more)
  you have, the gold does not: identity-91 :ARG2 发现-01; 音乐家 :age temporal-quantity; temporal-quantity; temporal-quantity :quant 多; temporal-quantity :unit 岁; 岁; 发现-01 :ARG1 have-91; have-91; have-91 :ARG1 版本; 曲谱 :mod 国歌; 引用-01 :place 报道; 报道; 报道 :mod 媒体; have-91 :ARG2 错误 ... (16 more)
Sentence 32 (他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 表示-01 :ARG1 存在-01; 存在-01; 存在-01 :ARG0 意识; 教育 :mod 国歌; 存在-01 :ARG1 问题; 存在-01 :mod 也; 也; 存在-01 :temporal 当时; 存在-01 :aspect state ... (3 more)
  you have, the gold does not: 表示-02; 表示-02 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 表示-02 :ARG1 exist-91; exist-91; exist-91 :ARG1 意识; 意识 :mod 国歌; exist-91 :ARG2 问题; exist-91 :temporal 当时; exist-91 :aspect state; 表示-02 :temporal 发表-01; 发表-01 :ARG0 person ... (1 more)
Sentence 33 (为此 ， 于海 认为 ， 国歌 是 “ 国家 的 第一 声音 、 是 国家 声音 的 标志 ” ， 理应 受到 法律 的 保护 ， 所以 必须 要 立法 保护 )
  the gold has, you do not: have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 理应-00; 理应-00 :ARG0 受到-01; 受到-01; 受到-01 :ARG1 保护-01; 受到-01 :aspect performance; identity-91 :ARG2 声音; 声音 :mod 国家; and :op2 identity-91; identity-91; identity-91 :ARG1 国歌; identity-91 :ARG2 标志; 标志 :mod 声音 ... (5 more)
  you have, the gold does not: 立法-01 :aspect process; 必须-01 :aspect state; identity-91 :ARG2 and; and; and :op1 声音; 声音 :possessor 国家; and :op2 标志; 标志 :topic 声音; 声音 :possessor 国家; and :op2 理应-00; 理应-00 :ARG0 保护-01; 保护-01 :aspect state
Sentence 34 (他 希望 通过 立法 ， 把 国歌 中 渗透 的 “ 民族 精神 、 爱国 主义 情结 、 中国 故事 ” 反映 出来 。)
  the gold has, you do not: 希望-01 :ARG0 individual-person; individual-person; individual-person :refer-number singular; individual-person :refer-person 3rd; 希望-01 :ARG1 反映-02; 反映-02; 反映-02 :ARG1 and; 主义 :topic 爱国; 渗透-01 :ARG0 and; 渗透-01 :ARG1 国歌; 渗透-01 :aspect performance; 反映-02 :medium 立法-01; 反映-02 :aspect performance
  you have, the gold does not: 希望-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 希望-01 :ARG1 反映-01; 反映-01; 反映-01 :ARG0 person; 反映-01 :ARG1 and; 主义 :mod 爱国; 渗透-01 :ARG1 and; 渗透-01 :place 国歌; 渗透-01 :aspect state; 反映-01 :medium 立法-01; 反映-01 :aspect process
Sentence 35 (2017 年 9 月 1 日 ， 第十二届 全国 人民 代表 大会 常务 委员会 第二十九次 会议 第三次 全体 会议 表决 通过 《 中华 人民 共和国 国歌)
  the gold has, you do not: 表决-01 :ARG0 会议; 会议 :part political-organization; political-organization; political-organization :name name; political-organization :ord ordinal-entity; 表决-01 :ARG1 通过-01; 表决-01 :temporal date-entity; 表决-01 :mod 全体; 表决-01 :ord ordinal-entity
  you have, the gold does not: 通过-01 :ARG0 会议; 会议 :mod 全体; 会议 :part 会议; 会议; 会议 :ord ordinal-entity; government-organization :part 会议; government-organization; government-organization :name name; government-organization :ord ordinal-entity; 通过-01 :manner 表决-01; 通过-01 :temporal date-entity
Sentence 36 (在 宣布 通过 后 ， 于海 也 为此 写下 了 感慨 ： “ 国歌 中 有 中国 故事 ， 国歌 中 有 民族 精神 ， 为 我们 的 国歌 终于 立法 喝彩)
  the gold has, you do not: thing :refer-number singular; thing :refer-person 3rd
  you have, the gold does not: 中; 中 :op1 国歌; 国歌
Sentence 37 (另外 ， 于海 也 曾 在 会上 呼吁 ， 要 让 更 多 的 孩子 喜欢 管乐 艺术 。)
  the gold has, you do not: 让-02 :aspect endeavor
  you have, the gold does not: 让-02 :aspect state; 呼吁-01 :mod 曾; 曾
Sentence 38 (于海 于 2000 年 获评 为 “ 第四届 北京 十大 杰出 青年 ” ， 被 《 音乐 周报 》 评选 为 2009 中国 音乐 年度 人物 。)
  the gold has, you do not: 评选-01 :ARG1 人物; 评选-01 :ARG2 individual-person
  you have, the gold does not: 评选-01 :ARG1 individual-person; 评选-01 :ARG2 人物
Sentence 40 (1995 年 11 月 20 日 出版 的 《 解放军报 》 曾以 《 军中 第一 青年 指挥 》 为题 评价 于海 ， 称其 “ 指挥 动作 朴实 大方 ， )
  the gold has, you do not: 评价-02 :instrument 题; 指挥 :ord ordinal-entity; 为-01 :mod 曾; and :op2 称-01; 称-01; 称-01 :ARG0 newspaper; 称-01 :ARG1 individual-person; 称-01 :ARG2 and; identity-91 :ARG1 动作; identity-91; identity-91 :ARG2 指挥-01; 指挥-01; 指挥-01 :ARG0 individual-person; exist-91 :ARG1 柔 ... (11 more)
  you have, the gold does not: 评价-02 :manner 题; 青年 :ord ordinal-entity; 评价-02 :mod 曾; and :op2 称-02; 称-02; 称-02 :ARG0 newspaper; 称-02 :ARG1 and; 动作 :mod 指挥; 指挥; 朴实-01 :aspect state; 大方-01 :aspect state; 适度-01 :aspect state; 严谨-01 :aspect state; exist-91 :ARG1 中 ... (20 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap implicit-predicate(s1)); (implicit-predicate(s1) :before 毕业-01(s1)); (author :full-affirmative implicit-predicate(s1)); (间(s2) :overlap 任-01(s2)); (任-01(s2) :after 现任-01(s2)); (individual-person(s1) :same-entity implicit-argument(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 享受-01(s3)); (享受-01(s3) :overlap 颁发-01(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative have-org-role-91(s3)); (author :full-affirmative 届(s3)); (implicit-argument(s2) :same-entity individual-person(s3)); (document-creation-time :overlap 知名-01(s4)); (知名-01(s4) :before 担任-01(s4)); (individual-person(s3) :same-entity individual-person(s4)); (后(s5) :overlap 提出-01(s5)); (提出-01(s5) :overlap 提案-01(s5)); (提出-01(s5) :before 当选-01(s5)); (提出-01(s5) :after 成为-01(s5)); (author :full-affirmative 提案-01(s5)); (individual-person(s4) :same-entity individual-person(s5)); (出生-01(s6) :after 成长-01(s6)); (individual-person(s5) :same-entity individual-person(s6)); (city(s1) :same-entity city(s6)); (参加-01(s7) :overlap 开始-01(s7)) ... (151 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 毕业-01(s1)); (document-creation-time :before date-entity(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative have-org-role-92(s1)); (document-creation-time :before date-entity(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 任-01(s2)); (任-01(s2) :overlap have-org-role-92(s2)); (document-creation-time :overlap 现任-01(s2)); (现任-01(s2) :overlap have-org-role-92(s2)); (author :full-affirmative have-org-role-92(s2)); (author :full-affirmative have-org-role-92(s2)); (armed-organization(s1) :same-entity armed-organization(s2)); (document-creation-time :overlap have-org-role-92(s3)); (have-org-role-92(s3) :overlap have-org-role-92(s3)); (have-org-role-92(s3) :overlap have-org-role-92(s3)); (have-org-role-92(s3) :overlap have-org-role-92(s3)); (have-org-role-92(s3) :overlap 享受-01(s3)); (享受-01(s3) :before 颁发-01(s3)); (author :full-affirmative have-org-role-92(s3)); (author :full-affirmative have-org-role-92(s3)); (author :full-affirmative have-org-role-92(s3)); (author :full-affirmative have-org-role-92(s3)) ... (219 more)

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
