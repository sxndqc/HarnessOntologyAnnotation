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
  - biographies (the military conductor 于海: career posts, 政协, the 国歌法), TV shows and stations, a TV episode, reality-show season summaries (天桥 骄子), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure, and do not swap in a verb that is not written.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence. Never write `multi-sentence` or a second graph.
    - Join the clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`/`have-reason-91` or `:cause`.
    - When a line has a 。 inside it, group the clauses by part: the top `and` gets one child per part, and each part with several clauses is its own `and`. Do not write a flat `and` with op1…op6.
    - **Group the clauses by subject, even with no 。**: clauses that share a new subject form a nested `and`.
      - A 开火 ， B 投诉 并 要求 … → `(and 开火 (and 投诉 要求))`.
      - X 宣布 … 并 指出 … ， 领袖 表示 … 并 谴责 … → `(and 宣布 指出 (and 表示 谴责))`.
    - **"X 是 Y ， (X) 做 A ， 并 做 B" → a top `and` of identity-91, A and B, with X re-entrant as the subject of A and B.** Never hang A and B under Y as `:ARG0-of` relative clauses. Example: 城市 电视 是 … 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 … 时段 → `(and (identity-91 …) (广播-01 :ARG0 s1c …) (设-01 …))`.
  - **Define every variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:result`, `:end-state` on nouns, `:range` outside an ordinal-entity, `:time` outside a date-entity, `:participant`.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `or-91`, `range-entity`, `degree-entity`, `有-03`. Do not write `between` either, with two exceptions: the `range` concept for 介乎 (see the senses), and a year-to-month span in a biography (1990 年 至 2003 年 3 月间 → `:duration (between :op1 d1 :op2 d2)`, `(间 :op1 :op2)` also occurred); 小学 三 、 四年级 → `(between :op1 (年级 :ord (ordinal-entity :value 3)) :op2 (年级 …))`.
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
      - **Numerals written in Chinese characters stay word nodes**: 一 小时 → `:quant (一) :unit (小时)`; 两天 → `:quant (两) :unit (天)`; 一种 → `:quant (一) :unit (种)`; 一座 → `:quant (一) :unit (座)`; 四 大 字 → `:quant (四)`; 明清 二代 → `(明清 :quant (二) :unit (代))`; 每个 → `:quant (每) :unit (个)`; 另 一条 → `:mod (另一条)`; 几次 变动 → `(变动 :quant (几) :unit (次))`; 十余所 大学 → `(大学 :quant (十余) :unit (所))`.
      - But 一间/一个/一辆/一位 before a noun were written `:quant 1`, 两条/两项/两间 were written `:quant 2`, and 半小时 → `(temporal-quantity :quant 0.5 :unit (小时))`.
      - 70 多岁 → `:age (多 :op1 70)`. 不到 一个 小时 → `(到-01 :polarity - :ARG0 (temporal-quantity :quant 1 :unit (小时)))`.
    - Fractions written in words stay word nodes: `(千分之二)`, `(三分之一 :mod (超过))`. Never turn them into a percentage-entity.
    - Latin letters used as a plain concept are written in lowercase: `(3d)`, `(unrwa)`, `(ocha)`, `(4k)`, `(ml)`, `(talentvision-ii)`.
  - Never write English words where Chinese is written: `(年)`, `(天)`, `(度)`. Copy symbols as written: `°C`.
    - Exception: an English gloss in brackets after a term → identity-91 to a lowercase hyphenated concept (three-dollar-piece, deconflicted-zone), or to a second named entity for a book title or a person's name in Latin letters. Organization abbreviations in brackets: 加拿大 视讯 委员会 （ CRTC ） → `:ARG1-of (identity-91 :ARG2 (organization :name "CRTC"))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes; one token stays one node.**
    - 贞孝 节烈 牌坊 → two `:mod`. 贞孝节烈 牌坊 → one `:mod`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - Never glue tokens together:
      - not 收费电视 from 收费 电视, not 维生流水线 from 维生 流水线;
      - not 立法委员 from 立法 委员 → `(委员 :mod (立法))`;
      - not 人道主义 from 人道 主义 → `(主义 :topic (人道))`; 爱国 主义 → `(主义 :topic (爱国))`;
      - not 自古以来 from 自古 以来 → `(以来 :op1 (自古))`.
      - Exceptions in the gold:
        - 总括而言, 袭击案, 一行人, 名侦探, 生命条, 岛上, 每小时 (from 每 小时), 副司长, 定义户 (from 定义 户), 电视台 (from 电视 台);
        - 近年 来 → `(近年来)` in the biography gold (an older gold split it);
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
        - 新闻节目/电视节目 → `(节目 :mod (新闻))`;
        - in the biography gold: 工程兵 → `(兵 :topic (工程))`, 语录歌 → `(歌 :topic (语录))`, 样板戏 → `(戏 :topic (样板))`, 临县 → `(县 :mod (临))`, 不尊重 → `(尊重 :polarity -)`.
  - A named person is `individual-person` or `person`; both are accepted. Bare `person` is used for 我们/我/你/您/他们, and for counted 人 in a list (1 人 来自 波兰 → `(person :quant 1 …)`).
  - **Never add a year, a month or other information that is not written, even when the year of the article is obvious.**
    - 12 月 18 日 → `(date-entity :month 12 :day 18)`, with no `:year`. 7 日 → `:day 7` only.
    - Only 同年/次年 + month get the year filled in. A second mention of the same year (于 同年 启播) re-uses the date-entity variable of the first mention. 翌年 alone stays `(翌年)`.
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
  - Ability 可 + verb (可 于 全国 接收), 能 + verb (已经 能 用 乐器 演奏) and 可 追溯 → `neutral-affirmative`.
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
  - Everywhere else, including other Wikinews news and biographies: no `:quote`. The content is just the ARG1 of the reporting verb.
- **Coreference: keep it minimal unless the document is a narrative about one referent.**
  - News and encyclopedia documents had 0–8 coref triples in the gold, against 13–65 in the runs:
    - the HK rain news had 2, the Myanmar wiki 5, the earthquake news 0, the Pope news 0, the school-uniform news 4;
    - the Gaza convoy news had 8: the attack across sentences, 事发 = the attack, 该 组织 → 世界 中央 厨房, and `(这次空袭 :subset-of 第二次空袭)`.
    - Link only pronouns and anaphors (他, 其, 它, 他们, 自己, 当地, 该国, 该 组织, 二人) and the main event of the article to their referent, plus at most one or two other links.
    - Do NOT chain:
      - repeated proper names (香港, 深圳, 缅军, 方济各, 梵蒂冈, 以色列, 加沙 …);
      - repeated common nouns (暴雨, 政府, 学生, 学校, 车队, 仓库, 车);
      - repeated events.
  - **Biography: chain the subject person through every sentence**: the name, 他, and the implicit-argument of sentences with no subject. Add only a few other links (the birthplace city, 宣布 通过 = the earlier 通过, 为此 → the previous clause). The 于海 gold did NOT chain the repeated 军乐团, 国歌, 政协, 立法 or 当选 nodes; both runs did, and those links were wrong.
  - Heavy linking only in long documents built around one non-person referent: a TV station, an archway topic, a season summary, a plot summary, a video game, and the Manchester news.
    - There, link every repeated entity, including repeated proper names (the station, its owner company, its sister station, CRTC, 卑诗省, 温哥华 …), and repeated events (申请 … 申请 获批; 改组 … 改组 后).
    - Each later mention may link to the first mention (star) or to the previous mention (chain). The TV-station gold chained s1→s2→s3…
    - A group links its members with `:subset-of`: 两项 交易 ← each 收购; 两台 ← each station.
    - Chain the main entity in almost every sentence (该台, 本季, 这集, 此 游戏, 其, 他). Plot summary: the characters and their pronouns. Video game: 他们 → `:subset-of 一行人`.
  - **Never link a node to itself.** The runs wrote `(s9s :same-event s9s)` and `(s14x3 :same-entity s14x3)`. Never link two nodes inside one sentence (use the same variable). Never link name nodes or modifiers, and never link an event to an entity.
  - **A 这/此 that refers back to a clause of the same sentence is that clause's event variable, not `thing`.** 为此 that refers to the previous sentence → `:reason (thing :refer-person 3rd :refer-number singular)`, coreferent with that event.
- **Omitted subjects:** an omitted subject inside a sentence that has one elsewhere → re-use that variable. **When a whole sentence has no subject (biography lines like 1990 年 … 任 …, 2004 年 自办 …, 翌年 举办 …) → `:ARG0 (implicit-argument)`**, linked in the coref chain of the person. Both runs left some of these out.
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
  - 1968 年 底 → `:temporal (底 :part-of (date-entity :year 1968))`.
  - **Historical periods are written as `:era (word)` directly on the event or noun, with no date-entity around them**:
    - 中国 古代 的 文化 产物 → `(产物 :era (古代 :place (country "中国")))`;
    - 在 封建 时代 → `:era (时代 :mod (封建))`;
    - 在 清代 → `:era (清代)`;
    - 民国 十三 年 十一 月 → `:era (民国 :year (十三) :month (十一))`.
    - 早于 秦代 → `:temporal (秦代) :mod (早)`. 在 明代 年间 → `:temporal (年間 :op1 (明代))`. 追溯 到 明代 → `(追溯-02 :ARG2 (明代))`.
    - Both runs wrapped eras in `date-entity :era`.
  - 当地 时间 → `:timezone (时间 :mod (当地))`.
  - 事发 → 事发-01; 事发 时 → `:temporal (事发-01)`. 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 翌年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 从小, 幼年, 事先, 原本, 现在, 不久, 最后, 同时, 工作日, 周末.
  - Time words with a date or event:
    - X 后 → `(后 :op1 X)`. The archway gold wrote `:temporal (X-event :mod (后))` (中华民国 建立 后, 国民政府 执政 后). The biography gold wrote "考入 X 之后 ， 才 开始 学习" as `(consecutive (考入-01) (开始-01 … :mod (才)))`.
    - X 前/之前/前夕 → like 后;
    - 启播 初期 → `:temporal (初期 :op1 (启-01 :ARG1 (播-01)))`;
    - 截至 date → `(截至 :op1 date)`; **至 date → `(至 :op1 date)`** (至 2010 年 7 月 不再 担任 → `(不再-01 … :temporal (至 :op1 date))`; both runs dropped 至);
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
    - 第十一届 、 十二届 全国 政协 → `(political-organization "全国" "政协" :ord (and (ordinal-entity :value 11 :unit (届)) (ordinal-entity :value 12 :unit (届))))`;
    - 首次/首个 → value 1;
    - 首批 → `:unit (批 :ord (首))`; 首任 主席 → `(主席 :mod (首任))`;
    - 主 频道 （ 1 台 ） → `(频道 :mod (主) :ARG1-of (identity-91 :ARG2 (台 :ord (ordinal-entity :value 1))))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.** Use `-00` only when the lookup says "Not in PropBank" or the gold list below gives `-00`.
  - **Never replace or drop the written verb**:
    - 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`.
    - 成 → 成-01; 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01; 购自 → 购自-01 (ARG1 the goods, ARG2 the source), not 购-01.
    - **存在 → 存在-01 (ARG0 the place or holder, ARG1 the theme), not exist-91**: 意识 也 存在 问题 → `(存在-01 :ARG0 (意识 …) :ARG1 (问题) :mod (也))`.
    - **理应 受到 法律 的 保护 → `(理应-00 :ARG0 (受到-01 :ARG1 (保护-01 :ARG0 (法律) :ARG1 X)))`**: keep 受到.
    - **凭借 X → `:reason (凭借-01 :ARG0 person :ARG1 X)`**; never a bare `:reason (and …)`. Both runs dropped 凭借.
    - **表决 通过 X → `(表决-01 :ARG0 会议 :ARG1 (通过-01 :ARG1 X))`**, with 表决 as the head.
    - 获得 以军 批准 的 路线 → `(路线 :ARG0-of (获得-01 :ARG1 (批准-01) :ARG2 以军))`; 按照 X → `:manner (按照-01 :ARG1 X)`.
  - Recorded senses:
    - **表示 (says) → 表示-01** (ARG2 the hearer). This includes 表示 震惊 and 表示 无意 …. Never use 表示-02 for speech; run 2 did it again on the biography text.
    - 认为 + clause → 认为-01, ARG1 the whole clause, in the TV-station and archway golds. The biography gold wrote 认为-02 for "于海 认为 ， 国歌 是 …"; both senses occurred. 被 认为 是 Y → 认为-02. 普遍 认为 → `:mod (普遍)`.
    - **通过 a test or exam (体检, 政审) → 通过-03**; 通过 a law → 通过-01. 全部 通过 → `:mod (全部)`.
    - **称其 “ … ” (call him X, describe him as X) → `(称-01 :ARG0 speaker :ARG1 person :ARG2 description)`.** 称-02 is only for claims.
    - 评选 X 为 Y → `(评选-01 :ARG0 elector :ARG1 Y-title :ARG2 X-person)`. 获评 为 → 评为-01 (ARG1 person, ARG2 title).
    - 分配 X 做 Y → `(分配-01 :ARG0 老师 :ARG1 (Y-event :ARG0 X) :ARG2 X)`.
    - 提案 (a proposal for X) → `(提案-01 :ARG0 proposer :ARG1 X)`, an event. 提出 … 的 提案 → `(提出-01 :ARG1 (提案-01 …))`.
    - 反映 出来 (bring out, reflect) → 反映-02. 反映-01 is reporting.
    - 接触 (come into contact with) → 接触-00.
    - 有了 掌握 → `(have-91 :ARG0 person :ARG1 (掌握-01 …))` in the biography gold.
    - 见-01 (又 见 X 处于 …): ARG0 the one who sees, ARG1 the clause.
    - 形容 X (为/是) Y → 形容-03 (ARG1 X, ARG2 Y); 形容-01 with ARG2 also occurred.
    - Rain and water:
      - 降 暴雨 → `(降-01 :ARG1 (暴雨) :aspect state)`; 下 暴雨 → `(下-05 :ARG0 (暴雨))`;
      - 排洪-01;
      - 浸泡-01: ARG1 the thing soaked, ARG2 the liquid;
      - 水浸 → `(浸-01 :ARG2 (水) :aspect process)`.
    - 提早 N → `(提早-01 :ARG2 N)`. 联络 X 作 准备 → `(联络-01 :ARG2 (准备-02))`.
    - Other recorded senses: 致力于-01, 不治身亡-01, 长达-01, 印有-01, 予以-01, 遭到-01, 用于-01, 用作-01, 用以-01, 简称-01, 离-02, 运-02, 运回-01, 作为-02, 移送-01, 卸下-01, 惨死-01, 常用-01, 倡议-01, 考查-00, 自办-01, 参政-01, 空缺-01, 体检-01, 受到-02 (受到 欢迎), 现任-01, 出任-01, 不再-01, 写下-01, 誉为-01, 具-01, 为主-01.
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
      - 须-01 / 必须-01 for must. 必须 要 立法 保护 X → `(必须-01 :ARG0 (立法-01 :purpose (保护-01 :ARG1 X)))`.
      - **But X 必须 得到 Y 才能 Z → `(Z :condition (Y :ARG1-of (得到-01 :mod (必须))) :mod (才能))`**, with Z the root.
    - 需要-02 :ARG2 verb. 所需 → `(X :ARG1-of (需-01 :ARG0 …))`.
    - 原居 于 X → `(居-02 :ARG1 X :mod (原))`. 来自 X → `(来自-01 :ARG1 X)`. 具有 X 国籍 → `have-91`.
    - Tabloid: 指-02/称-02 for claims; 称-01 for naming.
    - Biography: 满-02 (未满 年龄 要求 → `(满-02 :polarity - :ARG0 (年龄) :ARG1 (要求))`), 了解-02, 评价-02, 呼吁-01 (ARG2 the action), 不再-01 (ARG0 the event that stops).
    - Video game: 看似-01, 所谓-01, 废弃-01; 含税 → include-91.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 穿着, 告吹, 考查, 失联, 一心, 建坊, 接触.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01.
  - **Event nouns that have an entry are events:** 政变-01, 服务-01, 空袭, 袭击, 行动, 裁决, 调查, 改革, 声明-01 (as a verb), 哀悼, 庇护, 计划, 提案-01, 倡议-01, 解放-01 (女性 解放 → `(解放-01 :ARG1 (女性))`), 平等-01 (男女 平等 → `(平等-01 :ARG1 (男女))`).
    - These stayed plain nouns:
      - 人道 援助, 体检, 政审, 评价, 指令, 指引, 证词, 授权, 考究, 关注, 言论, 反攻, 攻势, 变动 (经历 了 几次 变动), 欢迎 (受到 热烈 欢迎), 感慨, 努力, 天赋;
      - 通知 (下达 通知; 接获 X 通知 → `(通知 :source X)`), 提醒 (发出 提醒), 决定 (做出 决定), 声明 (新 声明), 发言 (其 发言), 冲突 (爆发 冲突), 命令 (下达 命令);
      - 报道 after 的, 旌表, 保证, 记载, 奖励, 限制 (此 限制 于 1992 年 取消), 广播 in 广播 范围;
      - **申请 as the subject of 获批** (申请 于 2001 年 获批 → `(批-01 :ARG1 (申请))`), and 计划 as the subject of 告吹.
    - **A verb with an entry used as a noun modifier is an event with its own aspect and modal triple**:
      - 救援 物资 → `(物资 :mod (救援-01 :aspect process))`;
      - 武装 成员 → `(成员 :mod (武装-01 :aspect performance))`;
      - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`;
      - 攻击 命令 → `(命令 :mod (攻击-01))`; 国歌 演奏 指挥 → `(指挥 :mod (演奏-01 :ARG1 (国歌)))`;
      - 本地 制作 条款 → `(条款 :mod (制作-01 :place (本地)))`; 自制 新闻 节目 → `(节目 :ARG1-of (自制-01 :ARG0 company))`.
      - But 守节 守孝 行为, 建造 程序, 守节 妇女 and usually 收费 电视 (`(电视 :mod (收费))`) stayed word `:mod` nodes (`(行为 :mod (and (守节) (守孝)))`).
    - A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.
  - Light verb 进行 + an event noun → the noun is the predicate (并未 … 进行 关怀 → `(关怀-01 :polarity - :mod (并未) …)`; 再度 进行 改革 → `(改革-01 :mod (再度))`). 做出 决定 → `(决定-01 …)`. In the HK gold, 作 and 作出 stayed verbs: 作 弹性 工作 安排 → `(作-01 :ARG1 (安排-01 …))`; 作出 … 的 行为 → `(作出-01 :ARG1 (行为 …) :affectee X)`.
  - **有 + verb (亦 有 自制 节目) → the verb is the head.** Do not write have-91. The exception is 有了 掌握 (see above).
  - Progressive 正/正在 → no node; `:aspect activity`.
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01, 脱颖而出-01 …). Idioms used as attributes → `:mod` (德艺双馨).
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01, 放到-01, 考入-01.
- **开始/继续 + verb → the verb is the head and the aspectual verb hangs under it**: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))`. The TV-station and biography golds instead wrote `(继续-01 :ARG1 (限于-02 …))` and `(开始-01 :ARG0 X :ARG1 (播放-01 …))`; both forms are accepted.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`. 报名 参加 X → `(报名-01 :purpose (参加-01 …))`. 赴 国外 担任 评委 → `(赴-01 :purpose (担任-01 …))`. 有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`. 上报 礼部 奏请 旌表 → `(上报-01 :ARG2 礼部 :purpose (奏请-00 :ARG1 (旌表)))`.
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument` (以 卫星 技术 引入 → `:instrument (技术 :mod (卫星))`). But 利用 别人 休息 的 时间 练习 X ， 学习 Y → `(利用-01 :ARG1 (时间 :duration-of (休息-01)) :purpose (练习-01) :purpose (学习-01) :mod (也))`, one 利用 with two purposes.
  - 发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`. 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - 面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`.
  - "X 是 … Y ， 致力 于 Z" → `(and (identity-91 …) (致力于-01 :ARG0 X …))`.
  - A purpose 以 … at the end of the sentence attaches to the main verb: 计划 将 X 售予 Y ， 以 集中 发展 Z → `(计划-01 … :purpose (发展-05 :ARG1 Z :manner (集中)))`, not on 售.
  - A noun "used for / tool of" an event: 用于 表扬 … 的 奖励 → `(奖励 :purpose (表扬-01 …))`; 炫耀 地位 的 工具 → `(工具 :instrument-of (炫耀-01 …))`.
- **以 + a language, a signal, a channel or a TV system → `:medium`** (以 普通话 广播, 以 同一 讯号 播放, 以 粤语 … 等 语言 服务, 在 宽带 电视 系统 播放). Never `:manner` or `:instrument` for these. Choices joined by 、/和 (以 有线 电视 、 宽带 电视 和 卫星 电视 接收) → `or`. 通过 立法 (by means of legislation) → `:medium (立法-01)`.
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站). A company name includes 游戏/集团/有限 公司. A named war or operation → `(war :name "1027" "行动")`.
  - A long committee title with a bracket is one name, brackets included: 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 → `(执委 :ARG3-of (have-org-role-91 :ARG2 (association :name "解放军" "艺术" "系列" "（" "音乐" "专业" "）" "资格" "评审")))`.
  - An abbreviation in brackets goes into the same name: 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`. In the Gaza gold, 简称 UNRWA → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - Quotation marks are not ops. Book-title marks 《 》 are kept as ops in the tabloid newspaper text, in news, in game titles and in TV programme titles (`:op1 "《" :op2 "都市" :op3 "有约" :op4 "》"`). Drop them elsewhere, including biographies (《 国歌法 》 → `(law :name "国歌法")`).
  - 以 「 X 」 的 名义 → `:mod (名义 :name (name :op1 (x-word) …))`. Not identity-91 and not a broadcast-program.
  - A title after a surname is part of the name (三井 镇长).
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局). But:
    - a country + its army splits: 以色列 国防军 → `(armed-organization :name (name :op1 "国防军") :possessor-of (country "以色列"))`;
    - a region + a TV station splits: 中国 中央 电视台 → `(company "中央" "电视台" :place (country "中国"))`; 台湾 TVBS → `(company "TVBS" :place (country-region "台湾"))`.
  - A city + a street splits: 温哥华 市甘比街 → `(road "甘比街" :place (city "温哥华" "市"))`. 列治文 时代坊 → `(building "时代坊" :place (city "列治文"))`.
  - **Places inside places: the smaller place is the parent.** The link to the larger place has three forms in the golds:
    - `:part` (`(各区 :part (city "香港"))`, `(city "代尔拜莱赫" :part (中部 :part (local-region "加沙" "地带")))`);
    - `:part-of` (`(city "列治文" :part-of (local-region "大" "温哥华" "地区" :part-of (province "卑诗省")))`);
    - `:place` (`(city "温哥华" :place (country-region "加西"))`, `(city "日照" :place (province "山东"))`).
    - Never make the larger place the parent. Writing a run of place tokens as one name is also accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`. 林氏 贞孝坊 → `(贞孝坊 :mod (individual-person "林氏"))`.
- **Entity types:**
  - Languages (普通话, 粤语, 中文, 韩语) → language. Companies and TV stations → company. Channels and programs → broadcast-program. Shows, series, episodes, exhibitions (展演) and tours → show. Festivals and summer camps (管乐 节, 夏令营) → festival. Named titles of honour → award.
  - News media → newspaper (周报 → magazine). Facebook/Twitter → cultural-artifact. 维基百科 → organization. 天文台 → `(organization :name "天文台")`.
  - 联合国 agencies and international NGOs → international-organization. Universities → university (the biography gold wrote school in one list). Societies and 学会 → association. 美术馆 → museum. A shopping mall → building.
  - 梵蒂冈 → country. 天主教 → religious-organization. 台湾, 中国 大陆, 加东/加西 → country-region. 加沙 → local-region. 欧洲 → continent.
  - Armed forces and army units (解放军 军乐团) → military or armed-organization. 纳粹 → political-party. Named earthquake → earthquake. Elections, exams, named operations and named historical movements (文化 大革命) → event.
  - Government bodies (国会, 铸币局, 气象署, 港府, 礼部, CRTC, 国务院, 全国 人大 常委会, 官方 in the archway gold) → government-organization; 全国 政协 → political-organization or government-organization. A plain 当局, 政府, 教育局, 教育部 usually stays a word node.
  - X 籍 (party membership) → `(political-party …)` as a modifier. 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality "澳大利亚"))`.
- **Persons, roles, pronouns:**
  - An office: `(title :ARG3-of (have-org-role-91 :ARG2 org))` or `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))`. The biography gold always wrote have-org-role-91 with the title as the parent, with no `:aspect` and no modal triple. 教宗 → `:ARG3 (教宗)` with no ARG2. 该台 的 最大 股东 → `(股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod (该))) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最)))`.
  - **"他 (也) 是 A 委员 ， B 委员 ， C 主席" → one `(identity-91 :ARG1 person :ARG2 (and (委员 :ARG3-of (have-org-role-91 :ARG2 A)) (委员 :ARG3-of …) (主席 …)))`.** Do not write one have-org-role per post with the person as ARG1. "X 是 A、B 等 大学 的 兼职 教授" → `(identity-91 :ARG1 X :ARG2 (教授 :mod (兼职) :place (大学 :example (and A B (等)))))`.
  - 任/先后 任 A、B、C (a series of posts) → `(任-01 :ARG1 (consecutive A B C) :mod (先后))`, each post with `:ARG3-of` the shared have-org-role-91.
  - Kinship → `have-rel-role-92 :ARG2 Y :ARG3 (妻子)` (章小蕙 之父 → `:ARG3 (父)`). 姊妹台 → `(identity-91 :ARG2 (姊妹台 :possessor other-station))`. Professional apposition → `have-role-91 :ARG3`; other appositions → identity-91. 守节 寡妇 廖黄氏 → `(person "廖黄氏" :mod (寡妇 :mod (守节)))` also occurred. A biography opening "X ， 山东 日照 人 ， … 指挥家 ， … 指挥 ， …" → a top `and` of one identity-91 per apposition.
  - **"X 的 自制 新闻 节目 《 Y 》" → the named entity is the head**: `(show "晚间" "新闻" :ARG1-of (identity-91 :ARG2 (节目 …)))`, and later mentions refer to the show.
  - X 旗下 的 公司 → `(company :mod (旗下) :possessor X)`.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`; `individual-person` with the same attributes also occurred. 他们 → plural. 我们 → 1st plural. 咱/咱们 → `:refer-person incl`.
    - 幼年 的 他 → `(person :mod (幼年) …)`.
    - Non-human 它/此/这/之 → thing, or the clause variable. A pronoun whose referent is in the same sentence is that referent's variable.
  - 两人 → `(人 :quant 2)`. X 等 人 → `:example (and X (等))`. "X 之一" → include-91.
  - "遇难者 中 1 人 为 A ， 1 人 来自 B …" → `(include-91 :ARG1 (and (person :quant 1 …) …) :ARG2 (遇难者))`.
  - An indefinite 多少/什么/任何 that is not a question stays a word node. `umr-unknown` only in real questions.
  - Agent nouns: keep single tokens whole (工作者, 考生, 网民, 幸存者, 遇难者). Split two-token phrases (同性恋 者 → `(者 :mod (同性恋))`). 工作 人员 → `(人员 :ARG0-of (工作-01))`. 主要 建议 人 → `(人 :ARG0-of (建议-01 …) :mod (主要))`.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 每队, 时装周, 坏事, 首款, 邻国, 剧中, 俯视图, 陋习, 省内, 旧址, 视唱练耳.
  - Subject-field modifiers → `:mod`. Subject matter (庆典 活动, 有关 X 的 记载 → `(记载 :topic X)`) → `:topic`. 历史 of X / 温哥华 的 世界 电视 → `:mod` also occurred.
  - Stative adjectives with an entry are events: 奇怪-01, 严重-01, 大-01, 著名-01, 知名-01, 众多-01, 异常-01, 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01, 有限-01, 朴实-01, 大方-01. Words with no entry as predicates → have-mod-91 (乐谱 版本 不 统一 → `(have-mod-91 :ARG0 (版本 …) :ARG1 (统一) :polarity -)`).
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 有名, 显赫, 富有).
    - Adjectives joined by 、 and 甚至 (不尊重 、 亵渎 甚至 侮辱 的 行为) → `or`, with `:mod (甚至)` on the last.
  - **Degree words: write the word as a node.** 非常 看重 → `:degree (非常)`; 极为 普遍 → `(普遍-01 :degree (极为))`; 很 低 → `:mod (很)`. Do not write `:degree intensifier/downtoner` (one exception: 太 不 应该 → `(have-mod-91 :ARG1 (应该 :degree intensifier))` in the biography gold).
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`; 最 早 的 记载 → `(记载 :mod (早 :degree (最)))` also occurred.
  - 超过/不到 + a quantity: `(超过-01 :ARG1 (temporal-quantity …))`; `:mod (超过)` also occurred. 不到 → `(到-01 :polarity -)`. 至少/总共 N → `:mod (至少)`.
  - 本地 节目 → `(节目 :place (本地))`. 主要 → `:mod (主要)`.
  - 节目 长度 为 一 小时 → `(identity-91 :ARG1 (长度 :duration-of (节目)) :ARG2 (temporal-quantity …) :temporal (工作日))`. The time word goes on the identity-91, not on 长度.
- **Reported speech:**
  - The content is the ARG1 of the reporting verb. 对/向 X 表示 → `:ARG2 X`. 在 会上 表示 → `:place (会上)`, or `(上 :op1 (会))`.
  - X 引用 报导 → `(引用-01 :ARG1 (报导-01 :ARG1 content))`. 媒体 报道 中 引用 的 版本 → `(版本 :ARG1-of (引用-01 :ARG0 (报道-01 :ARG0 (媒体))))`.
  - 看到 … 的 新闻 → `(看到-01 :ARG1 (新闻 :ARG1-of (identity-91 :ARG1 content-event)))`.
  - 写下 感慨 ： “ … ” → `(写下-01 :ARG1 (感慨 :ARG1-of (identity-91 :ARG2 content)))`.
  - 据 X 报告/显示 (with a verb) → that verb is the root.
  - **据/根据 X (的 报道) with no verb → the content is the root**, with `:ARG1-of (have-source-91 :ARG2 X)` or `:source X`. 根据 2013 年 厦门 晚报 的 报道 ， P → `(P … :source (报道 :source (newspaper "厦门" "晚报")))`. Never make 报道-01 the root here; P is full-affirmative.
  - 是否 X → truth-value.
- **Discourse connectives:**
  - **因为/由于 X ，所以 Y and 因 X 而 Y → `(have-cause-91 :ARG1 Y :ARG2 X)` in the archway gold; the biography gold wrote `(have-reason-91 :ARG1 Y :ARG2 X)`** for a person's situation explained by his acts or circumstances (因 曾 担任 … 而 知名; 因为 咳嗽 … 而 没能 入选; 由于 当年 处于 … 时期 ， 学员 只有 …). Use have-reason-91 when the cause explains a person's status or outcome, and have-cause-91 for physical or historical causation. Never write `:reason` on Y for these; both runs did.
    - A 由于 B 而 C ，所以 D → `(have-cause-91 :ARG1 D :ARG2 (consecutive B C))`.
    - X 是 因为 A 而 衍生 的 产物 → `(identity-91 :ARG1 X :ARG2 (产物) :cause A)`.
    - X 是 Y ， 理应 Z ， 所以 W → `(have-reason-91 :ARG1 W :ARG2 (have-reason-91 :ARG1 Z :ARG2 (and identity identity)))`.
  - A 致使 B → `(have-cause-91 :ARG1 B :ARG2 A)`.
  - 因/因为 X with no 所以 or 而, inside a clause → `(Y :cause X)` or `:reason X` (因为 咳嗽 导致 … → `(exist-91 … :reason (咳嗽-01))`).
  - Keep 导致/造成 as the root verb (ARG1 cause, ARG2 result). As a relative: 因 X 而 导致 的 意外 → `(意外 :ARG1-of (导致-01 :ARG0 X))`.
  - 受 X 影响 → `:cause (影响-01 :ARG0 X)`.
  - Consequences listed right after an event → `(event :cause-of (and …))`.
  - **因此 / 有见于 / 见 X → `have-reason-91`**: ARG1 the result clause(s), ARG2 the reason clause(s).
    - A ， 并 B ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 …) :ARG2 (and A B))`. Never write `:reason (thing)` when the cause is in the same sentence.
    - Use `:reason (thing)` only when the cause is in the previous sentence (为此).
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
  - **例如/如 at the start of a sentence → `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)`.** The archway gold had ARG1 implicit-predicate, coreferent with the previous sentence's event; earlier golds left out ARG1. A ， 如 B 、 C 、 D (inside a sentence) → `(A :example (and B C D))`.
  - …，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))`, `(whole :example …)` or `(whole :ARG0-of (包括-01 :ARG1 (and A B …)))` (TV-station gold). A sentence-initial "其他 有名 的 X 包括 A 和 B" kept 包括-01 inside have-example-91.
    - X 等 Y → `(Y :example (and X … (等)))`, not include-91. Inside an identity: 为 “钦旌节孝” 等 → `:ARG2 (have-example-91 :ARG1 subject :ARG2 (钦旌节孝))`. 以 A、B 和 C 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and A B C (等))))`.
  - 此外/另外/同时 at the start of a sentence → usually dropped.
  - **`consecutive`**: for plot and incident narration, explicit procedures (查访 后 报告 ， 然后 上报), **and the life events of a biography** (当选 … ， 从此 进入 政界 ， 并于 2013 年 连任; 自办 学会 ， 并 被 推举 为 主席; 通过 体检 ， 并 … 考入; 考入 … 之后 ， 才 开始 学习; 先后 任 … ， 出任 … ， 至 … 不再 担任; 提出 提案 ， 成为 建议 人). Both runs wrote `and` for these. In encyclopedia and history text about an institution, a chain of events with 并/再/随后/遂 (申请 … ， 并于 … 获批 ， 再 于 … 启播) → `and`.
  - Between nouns: 和/及/、 → `and`; 或 → `or`. A list of alternative places for one recurring act (在 婚丧 、 商业 活动 中 播放) → `or`.
  - "A 和 B 的 Y" with different owners (中央 电视台 和 TVBS 的 新闻节目) → `(and (Y :possessor A) (Y :possessor B))`.
- **Adverbs:**
  - Usually drop 并, 则, 就, 便, 终于 (终于 立法 → `:temporal (终于)` occurred).
  - **Keep these as `:mod (word)`**: 亦, 也, 遂, 都, 又, 已/已经, 曾, 才, 同样, 甚至, 却, 只/只能/只有/仅 (整个 高密 只有 8 个 名额 → `(exist-91 … :mod (只))`), 均, 仍然/仍, 一度, 全面, 全员, 原本, 原, 本人, 其实, 并未, 分别, 重点, 先后, 成功 (成功 考入 → `(考入-01 :mod (成功))`, not 成功-01), 连续, and the repetition words 重新, 再次, 再度. 一直 in a negated clause (一直 未能 启播) → `:mod`.
    - 亦/也 were kept in every clause of the TV-station gold and in the biography gold (也 会 利用, 也 存在), and the runs dropped most of them. 还 was kept as `:mod` in the archway gold and dropped in others.
    - Do not write `:frequency` or `:manner` for 重新/再次/再度 in general (再次 体检 → `:frequency (再次)` occurred in the biography gold).
  - Time words → `:temporal` (最终, 后来, 当时, 随后, 后续, 近期, 事先, 过去, 立刻, 最后, 不久, 同时).
  - Manner words → `:manner` (亲自, 亲, 公开, 逐步, 逐渐, 直接, 及时, 适度, 强制, 一并, 正面, 稳定, 精确, 清楚, 大肆, 轮流, 随意, 顺利).
  - Frequency words (经常, 通常, 每天, 多次) → `:frequency` (`:mod` also occurred).
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)`. With an event noun or an abstract thing → drop the 中/上 (在 牌照 上 加入 → `:ARG2 (牌照)`; 于 听证会 上 → `:place (听证会)`; 在 历史 上 → `:place (历史)`). 牌坊 上 → `:place (牌坊 :direction (上))` also occurred.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A part of a place or object → `(part :part whole)`, e.g. `(港口 :part (北部 :part (加沙)))`. 车队 的 7 名 工作者 → `(工作者 :part (车队))`.
  - X 被 Y 的 位置 → `(位置 :place-of (Y-event …))`.
  - Moving to a place → `:goal`. 从 X 迁至 Y → `(迁至-01 :ARG1 … :ARG2 Y :source X)`. 联同 X 迁至 → `:companion X`. 从 海外 购入 → `:place (海外)`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是 → identity-91 with `:polarity -`.
    - "A 为 B 的 一种 ， 是 C" (two predications on one subject) → identity-91 nested: `(identity-91 :ARG1 (identity-91 :ARG1 A :ARG2 B) :ARG2 C)`; `and` is the fallback. "国歌 是 A 、 是 B" → `(and (identity-91 :ARG1 国歌 :ARG2 A) (identity-91 :ARG1 国歌 :ARG2 B))`.
    - "X 设有 两条 频道 ， 分别 是 A 和 B" → `(频道 :ARG1-of (identity-91 :ARG2 (and A B)))` inside the 设有 clause.
    - "X 是 由 A 设计 的 Y" → the verb is the root.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)`.
  - **有/拥有 with an owner → have-91 (`(have-91 :ARG0 军队 :ARG1 (and 盟友 资源))`), never exist-91, 有-03 or 拥有-01.** But 有 + verb → the verb (see the light verbs). 学员 只有 … 时间 → `(have-91 :ARG0 学员 :ARG1 (时间 …))`.
  - exist-91 for:
    - a place with something in it: 台金 地区 内 有 至少 10 座 X; 湖南省 至少 有 1 座; 国歌 中 有 中国 故事 → `(exist-91 :ARG1 (中 :op1 国歌) :ARG2 (故事 …))`; 在 … 方面 没有 统一 标准;
    - "A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`.
  - 有 学校/有 学生/有 学者 (some) → `(学校 :quant (有))` or no node, with no have/exist node.
  - Passive 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)`. 获 X 批准/发放 → the agent goes on that verb. 被 X 聘为 Y → `(聘-01 :ARG0 X :ARG1 person :ARG2 Y)`.
- **Quantities:** `:quant` and `:unit` go on the counted noun. 7 名 工作者 → `(工作者 :quant 7 :unit (名))`; 10 座 牌坊 → `(牌坊 :quant 10 :unit (座))`; 约 100 公吨 粮食 → `(粮食 :quant (约 :op1 100) :unit (公吨))`; 925 万 加元 → `(monetary-quantity :quant 9250000 :unit (加元))`.
  - 约 N → `(约 :op1 N)`; N 以上 → `(以上 :op1 N)`.
  - Distances → distance-quantity. Earthquake magnitudes → seismic-quantity. Percentages → percentage-entity. Temperatures → temperature-quantity.
  - 部分/许多/所有/各/大部分/一些 → `:mod` or `:quant` (小 部分 → `:quant (部分 :mod (小))`).
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`. 以 《 T 》 为题 评价 X → `(评价-02 :ARG1 X :instrument (题 :ARG0-of (为-01 :ARG1 T-content)))`.
  - 让/使/令 + person + verb → `(让-02/令-01 :ARG0 :ARG1 person :ARG2 verb)`. 让 他 再次 体检 的 通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 …)))`.
  - Negation 不/未/没/无需 → `:polarity -`.
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`; 身亡-01 / 不治身亡-01 / 惨死-01 take `:ARG0`.
- **Demonstratives and possession:**
  - 此/这/该/这种/这场/这次 X → `(X :mod (word))`. 这座 牌坊 → `(牌坊 :mod (这) :unit (座))`. 这些 现象 → `:mod`/`:quant (这些)`.
  - X 的 Y → `(Y :possessor-of X)`. This inverted form is in four golds. `(Y :possessor X)` occurred in older golds, throughout the TV-station gold and in the biography gold (他 的 努力, 我们 的 国歌).
  - Members → `:part`. Body parts → `:part-of`. A station's channels → `(频道 :part-of station)` or `:possessor`.
- **Aspect:** never use `achievement`.
  - A single completed event, including a purpose or a historical event (表扬, 兴建, 执政 in history, 设 总部/分部 when founded) → `performance`.
    - **Biography: almost every event is `performance`**: purposes (招生, 参加, 推广, 普及, 体检), the examples in a list of misdeeds (改变, 嬉笑, 打闹, 播放, 演唱, 使用), 担任 评委, 带队, 演出, 举办 讲座, 学习 音乐 in childhood. Both runs wrote `process`, `activity` or `habitual` for these; avoid those three unless the text marks repetition explicitly (连续 十年 都 提出 → habitual or performance). 立法-01 → process.
  - Ongoing → `activity`.
  - States, identity, have-91/exist-91, 须-01, 认为, 见, holding a post (任, 现任, 出任, 担任 a post, 不再, 连任), 知名, 掌控 (a procedure) → `state`.
    - Scene descriptions with 着/著, 降 暴雨, 维持, 被 困, 限于 and statements of results are also `state`.
  - Customary acts, policies, rules and regular broadcasting (播放 节目, 广播, 回放, 轮流 担任) → `habitual`.
  - Attempts and plans (计划), self-study (自学), joining a team (参加 宣传队) → `endeavor`. Unfinished movement → `endeavor`. The 让 under 呼吁 → endeavor.
  - 水浸, 倾泻, 增加, and the planned content of 计划 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`. An era word node does not need one.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :overlap X)` or `(date :contained X)`.
  - Generic or permanent states → `(present-reference :overlap X)` or `(document-creation-time :overlap X)`. States still true now → `(document-creation-time :overlap X)`.
  - **Encyclopedia and history text: give almost every event its own triple with document-creation-time** (`:before` for past events, `:overlap` for present states). Add only a few intra-sentence links (X 后 Y, a purpose). Do not chain every event of the sentence with `:overlap`; the runs did, the gold did not.
    - A sentence with no date may be linked to the main event of the previous sentence (`(s14 计划 :overlap s15 计划)`).
  - Biography: a dated event gets only `(date :overlap event)`; the other clauses link to the main clause of their sentence; undated sentences get `(document-creation-time :before main)`.
  - News: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it. Plot summaries and incident narration: chain the main events of successive sentences.
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`;
    - a `:temporal` event → `(X :contained main)`;
    - a purpose → `(main :overlap sub)`, or `(main :after sub)`;
    - reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 8. The current notes already hold what you wrote from the earlier parts.

## Practice document 14 (zh-t0006)

The document, one sentence per line: the sentence number, a tab, its words.

1	天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播
2	本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行
3	本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取代 迈可·寇斯 在 常座 评审 的 位置 ， 而 提姆·冈恩 却 为 设计师 的 指导 顾问
4	本季 有 16 位 设计师 争取 冠军 的 头衔
5	而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 科技 和 设备 、 由 欧莱雅 提供 的 十万美元 创业金 ， 以及 获得 在 罗德与泰勒 销售 其 设计 的 成衣 的 机会
6	而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元
7	16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队
8	本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装
9	每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
10	每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ， 而 本次 挑战 并 会 采用 3名 女模特儿 和 2名 男模特儿
11	每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计 并会 作为 SPiN 的 工作 制服
12	两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍摄 电视广告 的 礼服 和 2 款 用作 出席 香水 发布会 的 礼服
13	每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 海迪 并 分别 会 穿着 两款 优胜 设计 拍摄 电视广告 和 出席 香水 发布会
14	每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列
15	每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权
16	鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layana 和 Stanley
17	而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle
18	剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙
19	本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并 会 以 投票 方式 投选 其 心爱 设计
20	而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权
21	设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， 并 运用 其 布料 设计 一款 前卫派 时装 和 一款 成衣
22	每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品
23	而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元
24	剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战 会 有 缝纫 助手 协助 设计师 完成 作品 ， 而 缝纫 助手 却 为 早前 被 淘汰 的 设计师
25	本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品
26	而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上
27	设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装
28	而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 纽约市 找寻 灵感
29	而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品
30	本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师
31	剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲自 拜访 和 指导 四强 设计师 ， 而 设计师 回到 纽约 后 并 会 有 缝纫 助手 协助 设计师 完成 设计
32	但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选出 能够 晋身 时装周 的 设计师
33	三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ， 最后 在 时装周 展示 其 时装 系列
34	最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军
35	本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1s / show
        :name (s1n / name :op1 "天桥" :op2 "骄子")
        :ord (s1o / ordinal-entity :value 11 :unit (s1u / 季)))
    :ARG2 (s1j / 节目
        :mod (s1k / 竞赛-01 :aspect activity)
        :mod (s1m / 实境)
        :ARG0-of (s1y / 有关-01
            :ARG2 (s1d / 设计-01 :ARG1 (s1h / 时装) :aspect activity)
            :aspect state)
        :ARG0-of (s1p / 首播-01
            :place (s1c / country :name (s1cn / name :op1 "美国"))
            :temporal (s1t / date-entity :year 2013 :month 1 :day 24)
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2y / 有别-01
        :ARG0 (s2b / 本季)
        :ARG1 (s2g / 各季 :mod (s2yw / 以往))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 s2b
        :ARG2 (s2s / 赛季 :mod (s2t / 团体))
        :aspect state)
    :op3 (s2j / 进行-04
        :ARG0 (s2c / 挑战赛 :mod (s2q / 所有))
        :manner (s2f / 形式
            :ARG1-of (s2i2 / identity-91 :ARG2 (s2k / 队制) :aspect state))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i / identity-91
        :ARG1 (s3z / 主持人 :mod (s3b / 本季))
        :ARG2 (s3h / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3i2 / identity-91
                :ARG2 (s3m / 名模 :mod (s3c / 超级))
                :aspect state))
        :mod (s3sm / 同样)
        :aspect state)
    :op2 (s3d / 担任-01
        :ARG0 s3h
        :ARG1 (s3p / 评审 :mod (s3cz / 常座))
        :companion (s3g / 总监
            :topic (s3zl / 专栏 :topic (s3sc / 时尚))
            :ARG3-of (s3o / have-org-role-92
                :ARG2 (s3mg / magazine :name (s3n2 / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))
                :aspect state))
        :aspect state)
    :op3 (s3q / 取代-01
        :ARG1 (s3k / individual-person :name (s3n3 / name :op1 "迈可·寇斯"))
        :ARG2 (s3s / 设计师)
        :place (s3w / 位置 :part-of s3p)
        :temporal (s3r / 起 :op1 s3b)
        :aspect performance)
    :op4 (s3t / identity-91
        :ARG1 (s3tg / individual-person :name (s3n4 / name :op1 "提姆·冈恩"))
        :ARG2 (s3v / 顾问 :mod (s3zd / 指导) :possessor s3s)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4z / 争取-01
    :ARG0 (s4d / 设计师 :quant 16 :unit (s4u / 位))
    :ARG2 (s4t / 头衔 :mod (s4c / 冠军))
    :temporal (s4b / 本季)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5d / 得到-01
        :ARG0 (s5s / 设计师 :mod (s5g / 冠军))
        :ARG1 (s5l / and
            :op1 (s5z / 专访-01
                :ARG0 (s5m / magazine :name (s5n / name :op1 "美丽佳人"))
                :ARG1 s5s
                :mod (s5te / 特别)
                :place (s5ny / 内页 :mod (s5zz / 杂志))
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name :op1 "Lexus" :op2 "GS" :op3 "汽车")
                :mod (s5x / 型 :temporal (s5de / date-entity :year 2013))
                :quant 1
                :unit (s5u / 辆))
            :op3 (s5k / and
                :op1 (s5kj / 科技)
                :op2 (s5sb / 设备)
                :ARG1-of (s5p / 提供-01
                    :ARG0 (s5hp / company :name (s5n3 / name :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5jz / 价值-01
                    :ARG1 (s5mq / monetary-quantity :quant 50000 :unit (s5us / 美元))
                    :aspect state))
            :op4 (s5ch / 创业金
                :ARG1-of (s5i / identity-91
                    :ARG2 (s5mq2 / monetary-quantity :quant 100000 :unit (s5us2 / 美元))
                    :aspect state)
                :ARG1-of (s5p2 / 提供-01
                    :ARG0 (s5lo / company :name (s5n4 / name :op1 "欧莱雅"))
                    :aspect performance)))
        :aspect performance)
    :op2 (s5h / 获得-01
        :ARG0 s5s
        :ARG1 (s5j / 机会
            :ARG1-of (s5i2 / identity-91
                :ARG2 (s5x2 / 销售-01
                    :ARG0 s5s
                    :ARG1 (s5cy / 成衣
                        :ARG1-of (s5sj / 设计-01 :ARG0 s5s :aspect performance))
                    :place (s5rt / company :name (s5n5 / name :op1 "罗德与泰勒"))
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6m / 模特儿
        :ARG0-of (s6w / 胜出-01
            :companion (s6s / 设计师 :mod (s6g / 冠军))
            :aspect performance))
    :ARG1 (s6l / and
        :op1 (s6j / 机会
            :ARG1-of (s6i / identity-91
                :ARG2 (s6k / 刊登-01
                    :ARG1 (s6mg / magazine :name (s6n / name :op1 "美丽佳人"))
                    :aspect performance)
                :aspect state))
        :op2 (s6q / monetary-quantity
            :quant 25000
            :unit (s6u / 美元)
            :ARG1-of (s6p / 提供-01
                :ARG0 (s6lo / company :name (s6n2 / name :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7l / 来到-01
        :ARG0 (s7d / 设计师 :quant 16 :unit (s7u / 位))
        :ARG1 (s7c / city :name (s7n / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG1 (s7i / identity-91
            :ARG1 (s7b / 本季)
            :ARG2 (s7s / 赛季 :mod (s7t / 团体))
            :aspect state)
        :ARG2 s7d
        :aspect performance)
    :op3 (s7f / 分为-01
        :ARG0 (s7j / 节目组)
        :ARG1 s7d
        :ARG2 (s7q / 队 :quant 2)
        :temporal (s7sx / 事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8m / 须-01
    :ARG0 (s8d / 设计师 :mod (s8w / 每位))
    :ARG1 (s8w2 / 为-02
        :ARG0 (s8c / city :name (s8n / name :op1 "纽约"))
        :ARG1 (s8g / 灵感)
        :purpose (s8s / 设计-01
            :ARG0 s8d
            :ARG1 (s8t / 时装
                :quant 1
                :unit (s8u / 款)
                :ARG0-of (s8z / 代表-01
                    :ARG1 (s8f / 风格 :mod (s8sj / 设计) :possessor s8d)
                    :aspect state))
            :aspect process)
        :aspect state)
    :place (s8k / 挑战 :mod (s8b / 本次))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9d / 设计师 :part (s9t / 每队))
        :ARG2 (s9l / and
            :op1 (s9y / 预算
                :ARG1-of (s9i / identity-91
                    :ARG2 (s9m / monetary-quantity :quant 1000 :unit (s9u / 美元))
                    :aspect state))
            :op2 (s9sj / 时间
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9q / temporal-quantity :quant 1 :unit (s9u2 / 天))
                    :aspect state)))
        :purpose (s9w / 完成-01 :ARG0 s9d :ARG1 (s9z / 作品) :aspect process)
        :aspect state)
    :op2 (s9g / 获得-01
        :ARG0 (s9v / 优胜者)
        :ARG1 (s9r / 权
            :mod (s9x / 豁免-01
                :ARG1 (s9e / 淘汰-01
                    :place (s9k / 挑战 :mod (s9n / 下一场))
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10m / 须-01
        :ARG0 (s10d / 设计师 :part (s10t / 每队))
        :ARG1 (s10s / 设计-01
            :ARG0 s10d
            :ARG1 (s10z / 制服
                :quant 5
                :unit (s10u / 款)
                :mod (s10g / 工作)
                :ARG0-of (s10i / 包含-01
                    :ARG1 (s10l / and
                        :op1 (s10f1 / 侍应服 :mod (s10n1 / 男))
                        :op2 (s10f2 / 侍应服 :mod (s10n2 / 女))
                        :op3 (s10q / 球童服))
                    :aspect state))
            :affectee (s10c / 俱乐部
                :mod (s10p / 乒乓)
                :mod (s10sj / 社交)
                :ARG1-of (s10v / 创办-01
                    :ARG0 (s10r / individual-person
                        :name (s10n / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i2 / identity-91
                            :ARG2 (s10y / 演员 :mod (s10zm / 知名))
                            :aspect state))
                    :aspect performance))
            :aspect process)
        :aspect state)
    :op2 (s10w / 采用-01
        :ARG0 (s10k / 挑战 :mod (s10b / 本次))
        :ARG1 (s10l2 / and
            :op1 (s10f3 / 女模特儿 :quant 3 :unit (s10u2 / 名))
            :op2 (s10f4 / 男模特儿 :quant 2 :unit (s10u3 / 名)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11d / 设计师 :part (s11t / 每队))
        :ARG2 (s11l / and
            :op1 (s11y / 预算
                :ARG1-of (s11i / identity-91
                    :ARG2 (s11m / monetary-quantity :quant 500 :unit (s11u / 美元))
                    :aspect state))
            :op2 (s11sj / 时间
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11q / temporal-quantity :quant 1 :unit (s11u2 / 天))
                    :aspect state)))
        :purpose (s11w / 完成-01 :ARG0 s11d :ARG1 (s11z / 作品) :aspect process)
        :aspect state)
    :op2 (s11g / 获得-01
        :ARG0 (s11v / 优胜者)
        :ARG1 (s11r / 权
            :mod (s11x / 豁免-01
                :ARG1 (s11e / 淘汰-01
                    :place (s11k / 挑战 :mod (s11n / 下一场))
                    :aspect process)
                :aspect state))
        :aspect performance)
    :op3 (s11zz / 作为-01
        :ARG1 (s11s / 设计 :mod (s11yy / 优胜) :possessor s11v)
        :ARG2 (s11gz / 制服
            :mod (s11gg / 工作)
            :possessor (s11sp / organization :name (s11n2 / name :op1 "SPiN")))
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12m / 须-01
        :ARG0 (s12d / 设计师 :part (s12t / 队 :quant 2))
        :ARG1 (s12s / 设计-01
            :ARG0 s12d
            :ARG1 (s12z / 礼服
                :quant 2
                :unit (s12u / 款)
                :ARG1-of (s12y / 用作-01
                    :ARG2 (s12x / 宣传-01
                        :ARG1 (s12p / product
                            :name (s12n / name :op1 "Surprise")
                            :ARG1-of (s12i / identity-91
                                :ARG2 (s12b / 香水品牌 :possessor s12h)
                                :aspect state))
                        :aspect process)
                    :aspect state))
            :affectee (s12h / individual-person :name (s12n2 / name :op1 "海蒂" :op2 "·" :op3 "克隆"))
            :aspect process)
        :aspect state)
    :op2 (s12m2 / 须-01
        :ARG0 (s12d2 / 设计师 :part (s12t2 / 每队))
        :ARG1 (s12s2 / 设计-01
            :ARG0 s12d2
            :ARG1 (s12l / and
                :op1 (s12z2 / 礼服
                    :quant 4
                    :unit (s12u2 / 款)
                    :ARG1-of (s12y2 / 用作-01
                        :ARG2 (s12x2 / 拍摄-01 :ARG1 (s12tv / 电视广告) :aspect process)
                        :aspect state))
                :op2 (s12z3 / 礼服
                    :quant 2
                    :unit (s12u3 / 款)
                    :ARG1-of (s12y3 / 用作-01
                        :ARG2 (s12x3 / 出席-01
                            :ARG1 (s12f / 发布会 :topic (s12xs / 香水))
                            :aspect process)
                        :aspect state)))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13d / 设计师 :part (s13t / 每队))
        :ARG2 (s13l / and
            :op1 (s13y / 预算
                :ARG1-of (s13i / identity-91
                    :ARG2 (s13m / monetary-quantity :quant 1200 :unit (s13u / 美元))
                    :aspect state))
            :op2 (s13sj / 时间
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13q / temporal-quantity :quant 1 :unit (s13u2 / 天))
                    :aspect state)))
        :purpose (s13w / 完成-01 :ARG0 s13d :ARG1 (s13z / 作品) :aspect process)
        :aspect state)
    :op2 (s13g / 获得-01
        :ARG0 (s13v / 设计师 :mod (s13o / 优胜) :quant 2 :unit (s13u3 / 位))
        :ARG1 (s13r / 权
            :mod (s13x / 豁免-01
                :ARG1 (s13e / 淘汰-01
                    :place (s13k / 挑战 :mod (s13n / 下一场))
                    :aspect process)
                :aspect state))
        :aspect performance)
    :op3 (s13c / 穿着-00
        :ARG0 (s13hd / individual-person :name (s13n2 / name :op1 "海迪"))
        :ARG1 (s13s / 设计 :quant 2 :unit (s13u4 / 款) :mod (s13o2 / 优胜))
        :purpose (s13p / and
            :op1 (s13pa / 拍摄-01 :ARG1 (s13tv / 电视广告) :aspect process)
            :op2 (s13pb / 出席-01
                :ARG1 (s13f / 发布会 :topic (s13xs / 香水))
                :aspect process))
        :aspect process))

# ::snt 14
# sentence level graph:
(s14m / 须-01
    :ARG0 (s14d / 设计师 :part (s14t / 每队))
    :ARG1 (s14z / 作为-01
        :ARG1 (s14l / and
            :op1 (s14h / 花)
            :op2 (s14su / 素材 :material (s14wj / 五金)))
        :ARG2 (s14c / 材料 :place (s14k / 挑战 :mod (s14b / 本次)))
        :purpose (s14s / 设计-01
            :ARG0 s14d
            :ARG1 (s14x / 系列
                :quant 1
                :unit (s14u / 个)
                :ARG0-of (s14i / 包含-01
                    :ARG1 (s14sj / 设计 :quant 6 :unit (s14u2 / 款))
                    :aspect state))
            :aspect process)
        :aspect state)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15d / 设计师 :part (s15t / 每队))
        :ARG2 (s15l / and
            :op1 (s15y / 预算
                :ARG1-of (s15i / identity-91
                    :ARG2 (s15m / monetary-quantity :quant 2500 :unit (s15u / 美元))
                    :aspect state))
            :op2 (s15sj / 时间
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15q / temporal-quantity :quant 2 :unit (s15u2 / 天))
                    :aspect state)))
        :purpose (s15w / 完成-01 :ARG0 s15d :ARG1 (s15z / 作品) :aspect process)
        :aspect state)
    :op2 (s15g / 获得-01
        :ARG0 (s15v / 优胜者)
        :ARG1 (s15r / 权
            :mod (s15x / 豁免-01
                :ARG1 (s15e / 淘汰-01
                    :place (s15k / 挑战 :mod (s15n / 下一场))
                    :aspect process)
                :aspect state))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16s / 选择-01
        :ARG0 (s16d / 设计师
            :part (s16m / organization :name (s16n / name :op1 "梦之队")))
        :ARG1 (s16y / 队员
            :quant 2
            :unit (s16u / 名)
            :part (s16b / organization :name (s16n2 / name :op1 "保持真我队"))
            :ARG0-of (s16j / 加入-01 :ARG1 s16m :aspect process))
        :place (s16k / 挑战 :mod (s16bc / 本次))
        :reason (s16h / have-mod-91
            :ARG0 (s16rs / 人数 :part (s16t / 队 :quant 2))
            :ARG2 (s16bj / 不均)
            :aspect state)
        :aspect performance)
    :op2 (s16s2 / 选择-01
        :ARG0 s16m
        :ARG1 (s16a / and
            :op1 (s16l / individual-person :name (s16n3 / name :op1 "Layana"))
            :op2 (s16st / individual-person :name (s16n4 / name :op1 "Stanley")))
        :mod (s16jg / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17s / 选择-01
        :ARG0 (s17b / organization :name (s17n / name :op1 "保持真我队"))
        :ARG1 (s17y / 队员
            :quant 1
            :unit (s17u / 名)
            :part (s17m / organization :name (s17n2 / name :op1 "梦之队"))
            :ARG0-of (s17j / 加入-01 :ARG1 s17b :aspect process))
        :mod (s17t / 同样)
        :aspect performance)
    :op2 (s17s2 / 选择-01
        :ARG0 s17b
        :ARG1 (s17h / individual-person :name (s17n3 / name :op1 "Michelle"))
        :mod (s17jg / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18m / 须-01
    :ARG0 (s18d / 设计师 :part (s18t / 每队))
    :ARG1 (s18z / 作为-01
        :ARG1 (s18j / 胶带)
        :ARG2 (s18c / 材料 :place (s18k / 挑战 :mod (s18b / 本次)))
        :purpose (s18s / 设计-01
            :ARG0 s18d
            :ARG1 (s18l / 礼裙
                :quant 1
                :unit (s18u / 款)
                :topic (s18w / 晚会 :mod (s18by / 毕业)))
            :aspect process)
        :aspect state)
    :temporal (s18h / 后
        :op1 (s18x / 选择-01
            :ARG0 (s18sj / 设计师 :mod (s18sy / 剩下) :mod (s18sq / 十强))
            :ARG1 (s18p / 拍档 :possessor s18sj)
            :manner (s18cx / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19d / 设计师 :place (s19k / 挑战 :mod (s19b / 本次)))
        :ARG2 (s19t / 时间
            :ARG0-of (s19z / 不足-01
                :ARG2 (s19q / temporal-quantity :quant 1 :unit (s19u / 天))
                :aspect state))
        :purpose (s19w / 完成-01 :ARG0 s19d :ARG1 (s19zz / 作品) :aspect process)
        :aspect state)
    :op2 (s19f / 前往-01
        :ARG0 s19d
        :ARG1 (s19x / 晚会 :mod (s19y / 毕业) :place (s19s / 某学校))
        :temporal (s19wn / 晚上)
        :purpose (s19sh / 展示-01
            :ARG0 s19d
            :ARG1 (s19sj / 设计 :possessor s19d)
            :recipient (s19g / 高中生)
            :aspect process)
        :aspect performance)
    :op3 (s19v / 投选-00
        :ARG0 s19g
        :ARG1 (s19sj2 / 设计
            :possessor s19d
            :ARG1-of (s19xa / 心爱-01 :aspect state))
        :manner (s19fs / 方式
            :ARG1-of (s19i / identity-91 :ARG2 (s19tp / 投票-01 :aspect process) :aspect state))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20g / 获得-01
    :ARG0 (s20v / 优胜者 :place (s20k / 挑战 :mod (s20b / 本次)))
    :ARG1 (s20r / 权
        :mod (s20x / 豁免-01
            :ARG1 (s20e / 淘汰-01
                :place (s20c / 挑战
                    :mod (s20n / 下一场)
                    :ord (s20o / ordinal-entity
                        :value 1
                        :unit (s20u / 个)
                        :mod (s20l / 最后)
                        :range (s20s / 本季)))
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21m / 须-01
    :ARG0 (s21d / 设计师 :part (s21t / 每队))
    :ARG1 (s21w / 为-02
        :ARG0 (s21mu / museum :name (s21n / name :op1 "所罗门·R·古根汉美术馆"))
        :ARG1 (s21g / 灵感)
        :manner (s21q / 队 :quant 1 :part (s21r / 人 :quant 2))
        :purpose (s21c / consecutive
            :op1 (s21y / 运用-01
                :ARG0 s21d
                :ARG1 (s21sw / 软件
                    :topic (s21sj / 设计-01 :ARG1 (s21bl / 布料) :aspect activity)
                    :ARG1-of (s21p / 提供-01
                        :ARG0 (s21hp / company :name (s21n2 / name :op1 "惠普公司"))
                        :aspect performance))
                :purpose (s21s / 设计-01
                    :ARG0 s21d
                    :ARG1 (s21hw / 布料 :mod (s21hy / 花纹))
                    :aspect process)
                :aspect performance)
            :op2 (s21y2 / 运用-01
                :ARG0 s21d
                :ARG1 s21hw
                :purpose (s21s2 / 设计-01
                    :ARG0 s21d
                    :ARG1 (s21a / and
                        :op1 (s21sz / 时装 :quant 1 :unit (s21u / 款) :mod (s21qw / 前卫派))
                        :op2 (s21cy / 成衣 :quant 1 :unit (s21u2 / 款)))
                    :aspect process)
                :aspect performance))
        :aspect state)
    :aspect state)

# ::snt 22
# sentence level graph:
(s22h / have-91
    :ARG1 (s22d / 设计师 :part (s22t / 每队))
    :ARG2 (s22l / and
        :op1 (s22y / 预算
            :ARG1-of (s22i / identity-91
                :ARG2 (s22m / monetary-quantity :quant 200 :unit (s22u / 美元))
                :aspect state)
            :purpose (s22b / 购买-01
                :ARG0 s22d
                :ARG1 (s22bl / 布料 :mod (s22o / 其他))
                :aspect process))
        :op2 (s22sj / 时间
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22q / temporal-quantity :quant 2 :unit (s22u2 / 天))
                :aspect state)))
    :purpose (s22w / 完成-01 :ARG0 s22d :ARG1 (s22z / 作品) :aspect process)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23g / 获得-01
    :ARG0 (s23v / 优胜者)
    :ARG1 (s23l / and
        :op1 (s23c / 计算机 :mod (s23n / 笔记本) :quant 1 :unit (s23u / 部))
        :op2 (s23m / monetary-quantity
            :quant 1
            :unit (s23u2 / 万美元)
            :ARG1-of (s23p / 提供-01
                :ARG0 (s23hp / company :name (s23n2 / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24g / 告知-01
        :ARG2 (s24d / 设计师 :mod (s24y / 剩下) :mod (s24q / 五强))
        :ARG1 (s24j / 进行-04
            :ARG0 (s24c / 挑战 :mod (s24s / 所有))
            :manner (s24f / 形式
                :ARG1-of (s24i / identity-91 :ARG2 (s24z / 队制) :aspect state))
            :range (s24r / 起 :op1 (s24k / 挑战 :mod (s24b / 本次)))
            :polarity -
            :aspect performance)
        :aspect performance)
    :op2 (s24bt / but-91
        :ARG2 (s24h / 协助-02
            :ARG0 (s24zs / 助手 :mod (s24fz / 缝纫))
            :ARG1 (s24d2 / 设计师)
            :ARG2 (s24w / 完成-01 :ARG0 s24d2 :ARG1 (s24zp / 作品) :aspect process)
            :temporal (s24kk / 挑战 :mod (s24hq / 其后))
            :reason (s24i2 / identity-91
                :ARG1 (s24bj / 本季)
                :ARG2 (s24sj / 赛季 :mod (s24tt / 团体))
                :aspect state)
            :aspect endeavor))
    :op3 (s24x / identity-91
        :ARG1 s24zs
        :ARG2 (s24dd / 设计师
            :ARG1-of (s24e / 淘汰-01 :temporal (s24zq / 早前) :aspect performance))
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25m / 须-01
        :ARG0 (s25d / 设计师 :place (s25k / 挑战 :mod (s25b / 本次)))
        :ARG1 (s25s / 设计-01
            :ARG0 s25d
            :ARG1 (s25t / 时装
                :quant 1
                :unit (s25u / 套)
                :topic (s25f / 封面 :mod (s25z / 杂志)))
            :affectee (s25mg / magazine :name (s25n / name :op1 "美丽佳人"))
            :aspect process)
        :aspect state)
    :op2 (s25h / have-91
        :ARG1 (s25d2 / 设计师 :mod (s25w / 每位))
        :ARG2 (s25l / and
            :op1 (s25y / 预算
                :ARG1-of (s25i / identity-91
                    :ARG2 (s25q / monetary-quantity :quant 250 :unit (s25u2 / 美元))
                    :aspect state))
            :op2 (s25sj / 时间
                :ARG1-of (s25i2 / identity-91
                    :ARG2 (s25q2 / temporal-quantity :quant 1 :unit (s25u3 / 天))
                    :aspect state)))
        :purpose (s25c / 完成-01 :ARG0 s25d2 :ARG1 (s25zp / 作品) :aspect process)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26w / 穿着-00
        :ARG0 (s26p / individual-person :name (s26n / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26d / 设计 :mod (s26y / 优胜))
        :aspect performance)
    :op2 (s26k / 刊载-01
        :ARG1 s26d
        :place (s26f / 封面
            :part (s26m / magazine
                :name (s26n2 / name :op1 "美丽佳人" :op2 "美国版")
                :time (s26t / date-entity :year 2013 :month 5)))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27m / 须-01
    :ARG0 (s27d / 设计师)
    :ARG1 (s27q / 前往-01
        :ARG0 s27d
        :mod (s27f / 分别)
        :companion (s27z / 助手 :mod (s27s / 缝纫) :possessor s27d)
        :ARG1 (s27c / 时尚之都
            :place (s27e / continent :name (s27n / name :op1 "欧洲"))
            :ARG1-of (s27i / include-91
                :ARG2 (s27l / and
                    :op1 (s27c1 / city :name (s27n1 / name :op1 "伦敦"))
                    :op2 (s27c2 / city :name (s27n2 / name :op1 "巴黎"))
                    :op3 (s27c3 / city :name (s27n3 / name :op1 "柏林"))
                    :op4 (s27c4 / city :name (s27n4 / name :op1 "巴塞罗那")))
                :aspect state))
        :purpose (s27p / and
            :op1 (s27x / 汲取-01 :ARG0 s27d :ARG1 (s27g / 灵感) :aspect process)
            :op2 (s27y / 设计-01
                :ARG0 s27d
                :ARG1 (s27t / 时装
                    :quant 1
                    :unit (s27u / 款)
                    :mod (s27h / 高级)
                    :mod (s27dz / 定制))
                :aspect process))
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28i / identity-91
        :ARG1 (s28k / 挑战 :mod (s28b / 本次))
        :ARG2 (s28s / 生死战
            :ARG1-of (s28y / 运用-01
                :ARG0 (s28m / individual-person
                    :name (s28n / name :op1 "Michelle")
                    :ARG1-of (s28e / 淘汰-01
                        :place (s28k2 / 挑战中 :mod (s28sc / 上场))
                        :mod (s28x / 险)
                        :aspect performance))
                :ARG1 (s28j / 机会
                    :ord (s28o / ordinal-entity :value 2 :unit (s28u / 次))
                    :ARG1-of (s28g / 给予-01
                        :ARG0 (s28p / 评审们)
                        :ARG2 s28m
                        :aspect performance))
                :aspect performance))
        :mod (s28t / 同样)
        :aspect state)
    :op2 (s28z / 须-01
        :ARG0 s28m
        :ARG1 (s28l / 留在-01
            :ARG0 s28m
            :ARG1 (s28c / city :name (s28n2 / name :op1 "纽约市"))
            :purpose (s28f / 找寻-01 :ARG0 s28m :ARG1 (s28g2 / 灵感) :aspect process)
            :aspect state)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG1 (s29d / 设计师 :mod (s29wm / 每位))
    :ARG2 (s29l / and
        :op1 (s29y / 预算
            :ARG1-of (s29i / identity-91
                :ARG2 (s29m / monetary-quantity :quant 1000 :unit (s29u / 美元))
                :aspect state))
        :op2 (s29sj / 时间
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29q / temporal-quantity :quant 2 :unit (s29u2 / 天))
                :aspect state)))
    :purpose (s29c / 完成-01 :ARG0 s29d :ARG1 (s29z / 作品) :aspect process)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i / identity-91
        :ARG1 (s30k / 挑战 :mod (s30b / 本次))
        :ARG2 (s30c / 挑战
            :ord (s30o / ordinal-entity
                :value 1
                :unit (s30u / 场)
                :mod (s30l / 最后)
                :range (s30s / 本季)))
        :mod (s30t / 同样)
        :aspect state)
    :op2 (s30x / 选出-01
        :ARG0 (s30p / 评审们)
        :ARG1 (s30d / 设计师
            :ARG0-of (s30j / 晋身-00 :ARG1 (s30f / 时装周) :aspect performance))
        :place s30k
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31m / 须-01
        :ARG0 (s31d / 设计师 :mod (s31y / 剩下) :mod (s31q / 四强))
        :ARG1 (s31s / 设计-01
            :ARG0 s31d
            :ARG1 (s31x / 系列
                :quant 1
                :unit (s31u / 个)
                :topic (s31qz / 秋装)
                :ARG0-of (s31i / 包含-01
                    :ARG1 (s31sj / 设计 :quant 12 :unit (s31u2 / 款))
                    :aspect state))
            :instrument (s31b / 预算
                :ARG1-of (s31i2 / identity-91
                    :ARG2 (s31mq / monetary-quantity :quant 10000 :unit (s31u3 / 美元))
                    :aspect state))
            :range (s31n / 内
                :op1 (s31t / temporal-quantity :quant 4 :unit (s31ym / 月)))
            :aspect process)
        :aspect state)
    :op2 (s31g / and
        :op1 (s31v / 拜访-01
            :ARG0 (s31ti / individual-person :name (s31n1 / name :op1 "提姆·冈恩"))
            :ARG1 s31d
            :manner (s31z / 亲自)
            :temporal (s31r / 期间 :op1 (s31gz / 工作-01 :aspect activity))
            :aspect performance)
        :op2 (s31w / 指导-01
            :ARG0 s31ti
            :ARG1 s31d
            :temporal s31r
            :aspect performance))
    :op3 (s31h / 协助-02
        :ARG0 (s31zs / 助手 :mod (s31f / 缝纫))
        :ARG1 (s31d2 / 设计师)
        :ARG2 (s31c / 完成-01 :ARG0 s31d2 :ARG1 (s31sj2 / 设计) :aspect process)
        :temporal (s31e / 后
            :op1 (s31hh / 回到-01
                :ARG0 s31d2
                :ARG1 (s31cy / city :name (s31n2 / name :op1 "纽约"))
                :aspect performance))
        :aspect endeavor))

# ::snt 32
# sentence level graph:
(s32b / but-91
    :ARG2 (s32a / and
        :op1 (s32m / 须-01
            :ARG0 (s32d / 设计师 :mod (s32q / 四强))
            :ARG1 (s32s / 展示-01
                :ARG0 s32d
                :ARG1 (s32z / 设计
                    :quant 3
                    :unit (s32u / 款)
                    :part (s32x / 系列 :possessor s32d))
                :recipient (s32p / 评审们)
                :aspect performance)
            :temporal (s32e / 后
                :op1 (s32h / 回到-01
                    :ARG0 s32d
                    :ARG1 (s32c / city :name (s32n / name :op1 "纽约"))
                    :aspect performance))
            :reason (s32j / 晋身-00
                :ARG0 (s32r / 人 :quant 3)
                :ARG1 (s32f / 时装周)
                :aspect state)
            :aspect state)
        :op2 (s32x2 / 选出-01
            :ARG0 s32p
            :ARG1 (s32d2 / 设计师
                :ARG0-of (s32j2 / 晋身-00 :ARG1 s32f :aspect performance))
            :aspect performance)))

# ::snt 33
# sentence level graph:
(s33m / 须-01
    :ARG0 (s33d / 设计师 :mod (s33q / 三强))
    :ARG1 (s33c / consecutive
        :op1 (s33j / 继续-01
            :ARG0 s33d
            :ARG1 (s33w / 完成-01
                :ARG0 s33d
                :ARG1 (s33g / 工作
                    :mod (s33z / 准备)
                    :topic (s33x / 系列 :mod (s33l / 最后) :mod (s33sz / 时装周)))
                :aspect process)
            :instrument (s33t / 时间 :mod (s33y / 剩下))
            :aspect endeavor)
        :op2 (s33s / 试衣-01 :ARG0 s33d :affectee (s33mo / 模特儿) :aspect performance)
        :op3 (s33k / 讨论-01
            :ARG0 s33d
            :companion (s33zy / 造型师)
            :ARG1 (s33a / and
                :op1 (s33fx / 设计 :topic (s33fa / 发型))
                :op2 (s33sj / 设计 :topic (s33hz / 化妆)))
            :aspect performance)
        :op4 (s33p / 展示-01
            :ARG0 s33d
            :ARG1 (s33sl / 系列 :mod (s33sf / 时装) :possessor s33d)
            :place s33sz
            :temporal (s33la / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34d / 点出-01
        :ARG0 (s34p / 评审们)
        :ARG1 (s34y / 优缺点
            :part-of (s34x / 系列 :possessor (s34sj / 设计师)))
        :aspect performance)
    :op2 (s34s / 选出-01
        :ARG0 s34p
        :ARG1 (s34g / 冠军 :mod (s34b / 本季))
        :temporal (s34z / 最后)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i / identity-91
        :ARG1 (s35b / 本集)
        :ARG2 (s35h / 回顾-01
            :ARG1 (s35ia / implicit-argument
                :ord (s35o / ordinal-entity :value 11 :unit (s35u / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35r / 回顾-01
        :ARG0 (s35d / 设计师 :mod (s35q / 所有) :part (s35s / 第十一季))
        :companion (s35e / 编辑
            :mod (s35g / 高级)
            :mod (s35sh / 时尚)
            :ARG3-of (s35o2 / have-org-role-92
                :ARG2 (s35m / magazine :name (s35n / name :op1 "美丽佳人"))
                :aspect state))
        :manner (s35y / 一同)
        :ARG1 (s35w / 往事 :mod (s35bj / 本季))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1p)
               (document-creation-time :before s1i)
               (s1i :overlap s1k)
               (s1i :overlap s1y)
               (s1y :overlap s1d)
               (document-creation-time :before s2y)
               (s2y :overlap s2i)
               (s2y :overlap s2j)
               (s2j :overlap s2i2)
               (document-creation-time :before s3i)
               (s3i :overlap s3i2)
               (s3i :overlap s3d)
               (s3d :overlap s3o)
               (s3i :overlap s3q)
               (s3i :overlap s3t)
               (document-creation-time :before s4z)
               (document-creation-time :before s5d)
               (s5d :overlap s5z)
               (s5d :overlap s5p)
               (s5d :overlap s5jz)
               (s5d :overlap s5i)
               (s5d :overlap s5p2)
               (s5d :overlap s5h)
               (s5h :overlap s5i2)
               (s5i2 :overlap s5x2)
               (s5x2 :overlap s5sj)
               (document-creation-time :before s5de)
               (s5de :overlap s5v)
               (document-creation-time :before s6a)
               (s6a :overlap s6w)
               (s6a :overlap s6i)
               (s6i :overlap s6k)
               (s6a :overlap s6p)
               (document-creation-time :before s7l)
               (s7l :before s7g)
               (s7g :overlap s7i)
               (s7g :before s7f)
               (document-creation-time :before s8m)
               (s8m :overlap s8w2)
               (s8w2 :overlap s8s)
               (s8s :overlap s8z)
               (document-creation-time :before s9h)
               (s9h :overlap s9i)
               (s9h :overlap s9i2)
               (s9h :overlap s9w)
               (document-creation-time :before s9g)
               (s9g :overlap s9x)
               (s9x :overlap s9e)
               (document-creation-time :before s10m)
               (s10m :overlap s10s)
               (s10s :overlap s10i)
               (s10s :overlap s10v)
               (s10s :overlap s10i2)
               (document-creation-time :before s10w)
               (document-creation-time :before s11h)
               (s11h :overlap s11i)
               (s11h :overlap s11i2)
               (s11h :overlap s11w)
               (document-creation-time :before s11g)
               (s11g :overlap s11x)
               (s11x :overlap s11e)
               (s11g :overlap s11zz)
               (document-creation-time :before s12m)
               (s12m :overlap s12s)
               (s12s :overlap s12y)
               (s12y :overlap s12x)
               (s12x :overlap s12i)
               (document-creation-time :before s12m2)
               (s12m2 :overlap s12s2)
               (s12s2 :overlap s12y2)
               (s12y2 :overlap s12x2)
               (s12s2 :overlap s12y3)
               (s12y3 :overlap s12x3)
               (document-creation-time :before s13h)
               (s13h :overlap s13i)
               (s13h :overlap s13i2)
               (s13h :overlap s13w)
               (document-creation-time :before s13g)
               (s13g :overlap s13x)
               (s13x :overlap s13e)
               (document-creation-time :before s13c)
               (s13c :overlap s13pa)
               (s13c :overlap s13pb)
               (document-creation-time :before s14m)
               (s14m :overlap s14z)
               (s14z :overlap s14s)
               (s14s :overlap s14i)
               (document-creation-time :before s15h)
               (s15h :overlap s15i)
               (s15h :overlap s15i2)
               (s15h :overlap s15w)
               (document-creation-time :before s15g)
               (s15g :overlap s15x)
               (s15x :overlap s15e)
               (document-creation-time :before s16s)
               (s16s :overlap s16j)
               (s16s :overlap s16h)
               (s16s :before s16s2)
               (document-creation-time :before s17s)
               (s17s :overlap s17j)
               (s17s :before s17s2)
               (document-creation-time :before s18m)
               (s18m :overlap s18z)
               (s18z :overlap s18s)
               (s18m :after s18x)
               (document-creation-time :before s19h)
               (s19h :overlap s19z)
               (s19h :overlap s19w)
               (document-creation-time :before s19f)
               (s19f :overlap s19sh)
               (document-creation-time :before s19v)
               (s19v :overlap s19xa)
               (s19v :overlap s19i)
               (s19i :overlap s19tp)
               (document-creation-time :before s20g)
               (s20g :overlap s20x)
               (s20x :overlap s20e)
               (document-creation-time :before s21m)
               (s21m :overlap s21w)
               (s21w :overlap s21y)
               (s21y :overlap s21sj)
               (s21y :overlap s21p)
               (s21y :overlap s21s)
               (s21y :before s21y2)
               (s21y2 :overlap s21s2)
               (document-creation-time :before s22h)
               (s22h :overlap s22i)
               (s22h :overlap s22b)
               (s22h :overlap s22i2)
               (s22h :overlap s22w)
               (document-creation-time :before s23g)
               (s23g :overlap s23p)
               (document-creation-time :before s24g)
               (s24g :overlap s24j)
               (s24j :overlap s24i)
               (document-creation-time :before s24h)
               (s24h :overlap s24w)
               (s24h :overlap s24i2)
               (document-creation-time :before s24x)
               (s24x :overlap s24e)
               (document-creation-time :before s25m)
               (s25m :overlap s25s)
               (document-creation-time :before s25h)
               (s25h :overlap s25i)
               (s25h :overlap s25i2)
               (s25h :overlap s25c)
               (document-creation-time :before s26w)
               (document-creation-time :before s26t)
               (s26t :overlap s26k)
               (document-creation-time :before s27m)
               (s27m :overlap s27q)
               (s27q :overlap s27i)
               (s27q :overlap s27x)
               (s27x :overlap s27y)
               (document-creation-time :before s28i)
               (s28i :overlap s28y)
               (s28i :after s28e)
               (s28y :after s28g)
               (document-creation-time :before s28z)
               (s28z :overlap s28l)
               (s28l :overlap s28f)
               (document-creation-time :before s29h)
               (s29h :overlap s29i)
               (s29h :overlap s29i2)
               (s29h :overlap s29c)
               (document-creation-time :before s30i)
               (document-creation-time :before s30x)
               (s30x :overlap s30j)
               (document-creation-time :before s31m)
               (s31m :overlap s31s)
               (s31s :overlap s31i)
               (s31s :overlap s31i2)
               (document-creation-time :before s31v)
               (s31v :overlap s31w)
               (s31v :overlap s31gz)
               (document-creation-time :before s31h)
               (s31h :overlap s31c)
               (s31h :after s31hh)
               (document-creation-time :before s32m)
               (s32m :overlap s32s)
               (s32m :after s32h)
               (s32m :overlap s32j)
               (document-creation-time :before s32x2)
               (s32x2 :overlap s32j2)
               (document-creation-time :before s33m)
               (s33m :overlap s33c)
               (s33j :overlap s33w)
               (s33j :before s33s)
               (s33s :before s33k)
               (s33k :before s33p)
               (document-creation-time :before s34d)
               (s34d :before s34s)
               (document-creation-time :before s35i)
               (s35i :overlap s35h)
               (document-creation-time :before s35r))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1k)
            (author :full-affirmative s1y)
            (author :full-affirmative s1d)
            (author :full-affirmative s1p)
            (author :full-affirmative s2y)
            (author :full-affirmative s2i)
            (author :full-affirmative s2j)
            (author :full-affirmative s2i2)
            (author :full-affirmative s3i)
            (author :full-affirmative s3i2)
            (author :full-affirmative s3d)
            (author :full-affirmative s3o)
            (author :full-affirmative s3q)
            (author :full-affirmative s3t)
            (author :full-affirmative s4z)
            (author :neutral-affirmative s5d)
            (author :full-affirmative s5z)
            (author :full-affirmative s5p)
            (author :full-affirmative s5jz)
            (author :full-affirmative s5i)
            (author :full-affirmative s5p2)
            (author :neutral-affirmative s5h)
            (author :full-affirmative s5i2)
            (author :full-affirmative s5x2)
            (author :full-affirmative s5sj)
            (author :full-affirmative s6a)
            (author :full-affirmative s6w)
            (author :full-affirmative s6i)
            (author :full-affirmative s6k)
            (author :full-affirmative s6p)
            (author :full-affirmative s7l)
            (author :full-affirmative s7g)
            (author :full-affirmative s7i)
            (author :full-affirmative s7f)
            (author :full-affirmative s8m)
            (author :full-affirmative s8w2)
            (author :full-affirmative s8s)
            (author :neutral-affirmative s8z)
            (author :full-affirmative s9h)
            (author :full-affirmative s9i)
            (author :full-affirmative s9i2)
            (author :full-affirmative s9w)
            (author :full-affirmative s9g)
            (author :full-affirmative s9x)
            (author :full-affirmative s9e)
            (author :full-affirmative s10m)
            (author :full-affirmative s10s)
            (author :full-affirmative s10i)
            (author :full-affirmative s10v)
            (author :full-affirmative s10i2)
            (author :full-affirmative s10w)
            (author :full-affirmative s11h)
            (author :full-affirmative s11i)
            (author :full-affirmative s11i2)
            (author :full-affirmative s11w)
            (author :full-affirmative s11g)
            (author :full-affirmative s11x)
            (author :full-affirmative s11e)
            (author :full-affirmative s11zz)
            (author :full-affirmative s12m)
            (author :full-affirmative s12s)
            (author :full-affirmative s12y)
            (author :full-affirmative s12x)
            (author :full-affirmative s12i)
            (author :full-affirmative s12m2)
            (author :full-affirmative s12s2)
            (author :full-affirmative s12y2)
            (author :full-affirmative s12x2)
            (author :full-affirmative s12y3)
            (author :full-affirmative s12x3)
            (author :full-affirmative s13h)
            (author :full-affirmative s13i)
            (author :full-affirmative s13i2)
            (author :full-affirmative s13w)
            (author :full-affirmative s13g)
            (author :full-affirmative s13x)
            (author :full-affirmative s13e)
            (author :full-affirmative s13c)
            (author :full-affirmative s13pa)
            (author :full-affirmative s13pb)
            (author :full-affirmative s14m)
            (author :full-affirmative s14z)
            (author :full-affirmative s14s)
            (author :full-affirmative s14i)
            (author :full-affirmative s15h)
            (author :full-affirmative s15i)
            (author :full-affirmative s15i2)
            (author :full-affirmative s15w)
            (author :full-affirmative s15g)
            (author :full-affirmative s15x)
            (author :full-affirmative s15e)
            (author :neutral-affirmative s16s)
            (author :full-affirmative s16j)
            (author :full-affirmative s16h)
            (author :full-affirmative s16s2)
            (author :neutral-affirmative s17s)
            (author :full-affirmative s17j)
            (author :full-affirmative s17s2)
            (author :full-affirmative s18m)
            (author :full-affirmative s18z)
            (author :full-affirmative s18s)
            (author :full-affirmative s18x)
            (author :full-affirmative s19h)
            (author :full-affirmative s19z)
            (author :full-affirmative s19w)
            (author :full-affirmative s19f)
            (author :full-affirmative s19sh)
            (author :full-affirmative s19v)
            (author :full-affirmative s19xa)
            (author :full-affirmative s19i)
            (author :full-affirmative s19tp)
            (author :full-affirmative s20g)
            (author :full-affirmative s20x)
            (author :full-affirmative s20e)
            (author :full-affirmative s21m)
            (author :full-affirmative s21w)
            (author :full-affirmative s21y)
            (author :full-affirmative s21sj)
            (author :full-affirmative s21p)
            (author :full-affirmative s21s)
            (author :full-affirmative s21y2)
            (author :full-affirmative s21s2)
            (author :full-affirmative s22h)
            (author :full-affirmative s22i)
            (author :full-affirmative s22b)
            (author :full-affirmative s22i2)
            (author :full-affirmative s22w)
            (author :full-affirmative s23g)
            (author :full-affirmative s23p)
            (author :full-affirmative s24g)
            (author :full-negative s24j)
            (author :full-affirmative s24i)
            (author :full-affirmative s24h)
            (author :full-affirmative s24w)
            (author :full-affirmative s24i2)
            (author :full-affirmative s24x)
            (author :full-affirmative s24e)
            (author :full-affirmative s25m)
            (author :full-affirmative s25s)
            (author :full-affirmative s25h)
            (author :full-affirmative s25i)
            (author :full-affirmative s25i2)
            (author :full-affirmative s25c)
            (author :full-affirmative s26w)
            (author :full-affirmative s26k)
            (author :full-affirmative s27m)
            (author :full-affirmative s27q)
            (author :full-affirmative s27x)
            (author :full-affirmative s27y)
            (author :full-affirmative s27i)
            (author :full-affirmative s28i)
            (author :full-affirmative s28y)
            (author :full-affirmative s28e)
            (author :full-affirmative s28g)
            (author :full-affirmative s28z)
            (author :full-affirmative s28l)
            (author :full-affirmative s28f)
            (author :full-affirmative s29h)
            (author :full-affirmative s29i)
            (author :full-affirmative s29i2)
            (author :full-affirmative s29c)
            (author :full-affirmative s30i)
            (author :full-affirmative s30x)
            (author :neutral-affirmative s30j)
            (author :full-affirmative s31m)
            (author :full-affirmative s31s)
            (author :full-affirmative s31i)
            (author :full-affirmative s31i2)
            (author :full-affirmative s31v)
            (author :full-affirmative s31w)
            (author :full-affirmative s31gz)
            (author :full-affirmative s31h)
            (author :full-affirmative s31c)
            (author :full-affirmative s31hh)
            (author :full-affirmative s32m)
            (author :full-affirmative s32s)
            (author :full-affirmative s32h)
            (author :full-affirmative s32j)
            (author :full-affirmative s32x2)
            (author :neutral-affirmative s32j2)
            (author :full-affirmative s33m)
            (author :full-affirmative s33j)
            (author :full-affirmative s33w)
            (author :full-affirmative s33s)
            (author :full-affirmative s33k)
            (author :full-affirmative s33p)
            (author :full-affirmative s34d)
            (author :full-affirmative s34s)
            (author :full-affirmative s35i)
            (author :full-affirmative s35h)
            (author :full-affirmative s35r))
    :coref ((s1s :same-entity s2b)
            (s2b :same-entity s3b)
            (s3b :same-entity s4b)
            (s4b :same-entity s7b)
            (s7b :same-entity s24bj)
            (s24bj :same-entity s34b)
            (s1s :same-entity s35b)
            (s3h :same-entity s12h)
            (s12h :same-entity s13hd)
            (s3mg :same-entity s5m)
            (s5m :same-entity s6mg)
            (s6mg :same-entity s25mg)
            (s25mg :same-entity s26m)
            (s26m :same-entity s35m)
            (s5lo :same-entity s6lo)
            (s5hp :same-entity s21hp)
            (s21hp :same-entity s23hp)
            (s4d :same-entity s7d)
            (s16m :same-entity s17m)
            (s16b :same-entity s17b)
            (s17h :same-entity s28m)
            (s28p :same-entity s30p)
            (s30p :same-entity s32p)
            (s32p :same-entity s34p)
            (s3tg :same-entity s31ti)
            (s30f :same-entity s32f)
            (s24zs :same-entity s31zs)
            (s9v :same-entity s11v)
            (s11v :same-entity s15v)
            (s15v :same-entity s20v)
            (s20v :same-entity s23v)
            (s9r :same-entity s11r)
            (s11r :same-entity s13r)
            (s13r :same-entity s15r)
            (s15r :same-entity s20r)
            (s5s :same-entity s6s)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / identity-91
    :ARG1 (s1b / show
        :name (s1c / name :op1 "天桥" :op2 "骄子")
        :ord (s1d / ordinal-entity :value 11 :unit (s1e / 季)))
    :ARG2 (s1f / 节目
        :quant 1
        :unit (s1g / 个)
        :ARG0-of (s1h / 有关-01
            :ARG2 (s1i / 设计-01
                :ARG1 (s1j / 时装)
                :aspect activity)
            :aspect state)
        :mod (s1k / 实境)
        :mod (s1l / 竞赛-01 :aspect habitual)
        :ARG0-of (s1m / 首播-01
            :place (s1n / country :name (s1o / name :op1 "美国"))
            :temporal (s1p / date-entity :year 2013 :month 1 :day 24)
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 有别-01
        :ARG0 (s2c / 本季)
        :ARG1 (s2d / 各季 :mod (s2e / 以往))
        :aspect state)
    :op2 (s2f / identity-91
        :ARG1 s2c
        :ARG2 (s2g / 赛季 :mod (s2h / 团体))
        :aspect state)
    :op3 (s2i / 进行-04
        :ARG0 (s2j / 挑战赛 :mod (s2k / 所有))
        :manner (s2l / 形式
            :ARG1-of (s2m / identity-91 :ARG2 (s2n / 队制) :aspect state))
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / 主持人 :mod (s3d / 本季))
        :ARG2 (s3e / individual-person
            :name (s3f / name :op1 "海蒂·克隆")
            :ARG1-of (s3g / identity-91
                :ARG2 (s3h / 名模 :mod (s3i / 超级))
                :aspect state))
        :mod (s3j / 同样)
        :aspect state)
    :op2 (s3k / 担任-01
        :ARG0 s3e
        :ARG1 (s3l / 评审 :mod (s3m / 常座))
        :companion (s3n / 总监
            :mod (s3o / 专栏 :mod (s3p / 时尚))
            :ARG3-of (s3q / have-org-role-92
                :ARG2 (s3r / magazine :name (s3s / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))
                :aspect state))
        :aspect state)
    :op3 (s3t / 取代-01
        :ARG0 (s3u / 设计师)
        :ARG1 (s3v / individual-person :name (s3w / name :op1 "迈可·寇斯"))
        :place (s3x / 位置 :mod s3l)
        :temporal (s3y / 起 :op1 s3d)
        :aspect performance)
    :op4 (s3z / identity-91
        :ARG1 (s3a1 / individual-person :name (s3a2 / name :op1 "提姆·冈恩"))
        :ARG2 (s3a3 / 顾问
            :mod (s3a4 / 指导-01 :ARG1 s3u :aspect habitual))
        :mod (s3a5 / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / 争取-01
    :ARG0 (s4b / 设计师 :quant 16 :unit (s4c / 位))
    :ARG1 (s4d / 头衔 :mod (s4e / 冠军))
    :temporal (s4f / 本季)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 得到-01
        :ARG0 (s5c / 设计师 :mod (s5d / 冠军))
        :ARG1 (s5e / and
            :op1 (s5f / 专访-01
                :ARG0 (s5g / magazine :name (s5h / name :op1 "美丽佳人"))
                :ARG1 s5c
                :mod (s5i / 特别)
                :place (s5j / 内页 :mod (s5k / 杂志))
                :aspect performance)
            :op2 (s5l / vehicle
                :name (s5m / name :op1 "Lexus" :op2 "GS" :op3 "汽车")
                :mod (s5n / 型 :temporal (s5o / date-entity :year 2013))
                :quant 1
                :unit (s5p / 辆))
            :op3 (s5q / and
                :op1 (s5r / 科技)
                :op2 (s5s / 设备)
                :ARG1-of (s5t / 提供-01
                    :ARG0 (s5u / company :name (s5v / name :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5w / 价值-01
                    :ARG1 (s5x / monetary-quantity :quant 50000 :unit (s5y / 美元))
                    :aspect state))
            :op4 (s5z / 创业金
                :ARG1-of (s5a1 / identity-91
                    :ARG2 (s5b1 / monetary-quantity :quant 100000 :unit (s5c1 / 美元))
                    :aspect state)
                :ARG1-of (s5d1 / 提供-01
                    :ARG0 (s5e1 / company :name (s5f1 / name :op1 "欧莱雅"))
                    :aspect performance)))
        :aspect performance)
    :op2 (s5g1 / 获得-01
        :ARG0 s5c
        :ARG1 (s5h1 / 机会
            :mod (s5i1 / 销售-01
                :ARG0 s5c
                :ARG1 (s5j1 / 成衣
                    :ARG1-of (s5k1 / 设计-01 :ARG0 s5c :aspect performance))
                :place (s5l1 / company :name (s5m1 / name :op1 "罗德与泰勒"))
                :aspect performance))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6b / 模特儿
        :ARG0-of (s6c / 胜出-01
            :companion (s6d / 设计师 :mod (s6e / 冠军))
            :aspect performance))
    :ARG1 (s6f / and
        :op1 (s6g / 机会
            :mod (s6h / 刊登-01
                :ARG1 (s6i / magazine :name (s6j / name :op1 "美丽佳人"))
                :aspect performance))
        :op2 (s6k / monetary-quantity
            :quant 25000
            :unit (s6l / 美元)
            :ARG1-of (s6m / 提供-01
                :ARG0 (s6n / company :name (s6o / name :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 来到-01
        :ARG0 (s7c / 设计师 :quant 16 :unit (s7d / 位))
        :ARG1 (s7e / city :name (s7f / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG1 (s7h / identity-91
            :ARG1 (s7i / 本季)
            :ARG2 (s7j / 赛季 :mod (s7k / 团体))
            :aspect state)
        :ARG2 s7c
        :aspect performance)
    :op3 (s7l / 分-01
        :ARG0 (s7m / 节目组)
        :ARG1 s7c
        :ARG2 (s7n / 队 :quant 2)
        :temporal (s7o / 事先)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 须-01
    :ARG0 (s8b / 设计师 :mod (s8c / 每位))
    :ARG1 (s8d / 为-02
        :ARG0 (s8e / city :name (s8f / name :op1 "纽约"))
        :ARG1 (s8g / 灵感)
        :purpose (s8h / 设计-01
            :ARG0 s8b
            :ARG1 (s8i / 时装
                :quant 1
                :unit (s8j / 款)
                :ARG0-of (s8k / 代表-01
                    :ARG1 (s8l / 风格 :mod (s8m / 设计) :possessor s8b)
                    :aspect state))
            :aspect performance)
        :aspect state)
    :place (s8n / 挑战 :mod (s8o / 本次))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / have-91
        :ARG1 (s9c / 设计师 :part (s9d / 每队))
        :ARG2 (s9e / and
            :op1 (s9f / 预算
                :ARG1-of (s9g / identity-91
                    :ARG2 (s9h / monetary-quantity :quant 1000 :unit (s9i / 美元))
                    :aspect state))
            :op2 (s9j / 时间
                :ARG1-of (s9k / identity-91
                    :ARG2 (s9l / temporal-quantity :quant 1 :unit (s9m / 天))
                    :aspect state)))
        :purpose (s9n / 完成-01 :ARG0 s9c :ARG1 (s9o / 作品) :aspect process)
        :aspect state)
    :op2 (s9p / 获得-01
        :ARG0 (s9q / 优胜者)
        :ARG1 (s9r / 权
            :mod (s9s / 豁免-01
                :ARG1 (s9t / 淘汰-01
                    :place (s9u / 挑战 :mod (s9v / 下一场))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 须-01
        :ARG0 (s10c / 设计师 :part (s10d / 每队))
        :ARG1 (s10e / 设计-01
            :ARG0 s10c
            :ARG1 (s10f / 制服
                :mod (s10g / 工作)
                :quant 5
                :unit (s10h / 款)
                :ARG0-of (s10i / 包含-01
                    :ARG1 (s10j / and
                        :op1 (s10k / 侍应服 :mod (s10l / 男))
                        :op2 (s10m / 侍应服 :mod (s10n / 女))
                        :op3 (s10o / 球童服))
                    :aspect state))
            :affectee (s10p / 俱乐部
                :mod (s10q / 乒乓)
                :mod (s10r / 社交)
                :ARG1-of (s10s / 创办-01
                    :ARG0 (s10t / individual-person
                        :name (s10u / name :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10v / identity-91
                            :ARG2 (s10w / 演员 :mod (s10x / 知名))
                            :aspect state))
                    :aspect performance))
            :aspect performance)
        :aspect state)
    :op2 (s10y / 采用-01
        :ARG0 (s10z / 挑战 :mod (s10a1 / 本次))
        :ARG1 (s10b1 / and
            :op1 (s10c1 / 女模特儿 :quant 3 :unit (s10d1 / 名))
            :op2 (s10e1 / 男模特儿 :quant 2 :unit (s10f1 / 名)))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / have-91
        :ARG1 (s11c / 设计师 :part (s11d / 每队))
        :ARG2 (s11e / and
            :op1 (s11f / 预算
                :ARG1-of (s11g / identity-91
                    :ARG2 (s11h / monetary-quantity :quant 500 :unit (s11i / 美元))
                    :aspect state))
            :op2 (s11j / 时间
                :ARG1-of (s11k / identity-91
                    :ARG2 (s11l / temporal-quantity :quant 1 :unit (s11m / 天))
                    :aspect state)))
        :purpose (s11n / 完成-01 :ARG0 s11c :ARG1 (s11o / 作品) :aspect process)
        :aspect state)
    :op2 (s11p / 获得-01
        :ARG0 (s11q / 优胜者)
        :ARG1 (s11r / 权
            :mod (s11s / 豁免-01
                :ARG1 (s11t / 淘汰-01
                    :place (s11u / 挑战 :mod (s11v / 下一场))
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op3 (s11w / 作为-01
        :ARG1 (s11x / 设计 :mod (s11y / 优胜) :possessor s11q)
        :ARG2 (s11z / 制服
            :mod (s11a1 / 工作)
            :possessor (s11b1 / company :name (s11c1 / name :op1 "SPiN")))
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 须-01
        :ARG0 (s12c / 设计师 :part (s12d / 队 :quant 2))
        :ARG1 (s12e / 设计-01
            :ARG0 s12c
            :affectee (s12k / individual-person :name (s12o / name :op1 "海蒂" :op2 "·" :op3 "克隆"))
            :ARG1 (s12f / 礼服
                :quant 2
                :unit (s12g / 款)
                :ARG1-of (s12h / 用作-01
                    :ARG2 (s12i / 宣传-01
                        :ARG1 (s12j / 香水品牌
                            :possessor s12k
                            :ARG1-of (s12l / identity-91
                                :ARG2 (s12m / product :name (s12n / name :op1 "Surprise"))
                                :aspect state))
                        :aspect process)
                    :aspect state))
            :aspect performance)
        :aspect state)
    :op2 (s12p / 须-01
        :ARG0 (s12q / 设计师 :part (s12r / 每队))
        :ARG1 (s12s / 设计-01
            :ARG0 s12q
            :ARG1 (s12t / and
                :op1 (s12u / 礼服
                    :quant 4
                    :unit (s12v / 款)
                    :ARG1-of (s12w / 用作-01
                        :ARG2 (s12x / 拍摄-01 :ARG1 (s12y / 电视广告) :aspect process)
                        :aspect state))
                :op2 (s12z / 礼服
                    :quant 2
                    :unit (s12a1 / 款)
                    :ARG1-of (s12b1 / 用作-01
                        :ARG2 (s12c1 / 出席-01
                            :ARG1 (s12d1 / 发布会 :topic (s12e1 / 香水))
                            :aspect process)
                        :aspect state)))
            :aspect performance)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / have-91
        :ARG1 (s13c / 设计师 :part (s13d / 每队))
        :ARG2 (s13e / and
            :op1 (s13f / 预算
                :ARG1-of (s13g / identity-91
                    :ARG2 (s13h / monetary-quantity :quant 1200 :unit (s13i / 美元))
                    :aspect state))
            :op2 (s13j / 时间
                :ARG1-of (s13k / identity-91
                    :ARG2 (s13l / temporal-quantity :quant 1 :unit (s13m / 天))
                    :aspect state)))
        :purpose (s13n / 完成-01 :ARG0 s13c :ARG1 (s13o / 作品) :aspect process)
        :aspect state)
    :op2 (s13p / 获得-01
        :ARG0 (s13q / 设计师 :mod (s13r / 优胜) :quant 2 :unit (s13s / 位))
        :ARG1 (s13t / 权
            :mod (s13u / 豁免-01
                :ARG1 (s13v / 淘汰-01
                    :place (s13w / 挑战 :mod (s13x / 下一场))
                    :aspect performance)
                :aspect state))
        :aspect performance)
    :op3 (s13y / 穿着-00
        :ARG0 (s13z / individual-person :name (s13a1 / name :op1 "海迪"))
        :ARG1 (s13b1 / 设计 :quant 2 :unit (s13c1 / 款) :mod (s13d1 / 优胜))
        :purpose (s13e1 / and
            :op1 (s13f1 / 拍摄-01 :ARG0 s13z :ARG1 (s13g1 / 电视广告) :aspect process)
            :op2 (s13h1 / 出席-01
                :ARG0 s13z
                :ARG1 (s13i1 / 发布会 :topic (s13j1 / 香水))
                :aspect process))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 须-01
    :ARG0 (s14b / 设计师 :part (s14c / 每队))
    :ARG1 (s14d / 作为-01
        :ARG1 (s14e / and
            :op1 (s14f / 花)
            :op2 (s14g / 素材 :material (s14h / 五金)))
        :ARG2 (s14i / 材料 :mod (s14j / 挑战 :mod (s14k / 本次)))
        :purpose (s14l / 设计-01
            :ARG0 s14b
            :ARG1 (s14m / 系列
                :quant 1
                :unit (s14n / 个)
                :ARG0-of (s14o / 包含-01
                    :ARG1 (s14p / 设计 :quant 6 :unit (s14q / 款))
                    :aspect state))
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / have-91
        :ARG1 (s15c / 设计师 :part (s15d / 每队))
        :ARG2 (s15e / and
            :op1 (s15f / 预算
                :ARG1-of (s15g / identity-91
                    :ARG2 (s15h / monetary-quantity :quant 2500 :unit (s15i / 美元))
                    :aspect state))
            :op2 (s15j / 时间
                :ARG1-of (s15k / identity-91
                    :ARG2 (s15l / temporal-quantity :quant 2 :unit (s15m / 天))
                    :aspect state)))
        :purpose (s15n / 完成-01 :ARG0 s15c :ARG1 (s15o / 作品) :aspect process)
        :aspect state)
    :op2 (s15p / 获得-01
        :ARG0 (s15q / 优胜者)
        :ARG1 (s15r / 权
            :mod (s15s / 豁免-01
                :ARG1 (s15t / 淘汰-01
                    :place (s15u / 挑战 :mod (s15v / 下一场))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 选择-01
        :ARG0 (s16c / 设计师
            :part (s16d / organization :name (s16e / name :op1 "梦之队")))
        :ARG1 (s16f / 队员
            :quant 2
            :unit (s16g / 名)
            :part (s16h / organization :name (s16i / name :op1 "保持真我队"))
            :ARG0-of (s16j / 加入-01 :ARG1 s16d :aspect performance))
        :place (s16k / 挑战 :mod (s16l / 本次))
        :reason (s16m / have-mod-91
            :ARG0 (s16n / 人数 :part (s16o / 队 :quant 2))
            :ARG2 (s16p / 不均)
            :aspect state)
        :aspect performance)
    :op2 (s16q / 选择-01
        :ARG0 s16d
        :ARG1 (s16r / and
            :op1 (s16s / individual-person :name (s16t / name :op1 "Layana"))
            :op2 (s16u / individual-person :name (s16v / name :op1 "Stanley")))
        :mod (s16w / 结果)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / consecutive
    :op1 (s17b / 选择-01
        :ARG0 (s17c / organization :name (s17d / name :op1 "保持真我队"))
        :ARG1 (s17e / 队员
            :quant 1
            :unit (s17f / 名)
            :part (s17g / organization :name (s17h / name :op1 "梦之队"))
            :ARG0-of (s17i / 加入-01 :ARG1 s17c :aspect performance))
        :mod (s17j / 同样)
        :aspect performance)
    :op2 (s17k / 选择-01
        :ARG0 s17c
        :ARG1 (s17l / individual-person :name (s17m / name :op1 "Michelle"))
        :mod (s17n / 结果)
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 须-01
    :ARG0 (s18b / 设计师 :part (s18c / 每队))
    :ARG1 (s18d / 作为-01
        :ARG1 (s18e / 胶带)
        :ARG2 (s18f / 材料 :mod (s18g / 挑战 :mod (s18h / 本次)))
        :purpose (s18i / 设计-01
            :ARG0 s18b
            :ARG1 (s18j / 礼裙
                :quant 1
                :unit (s18k / 款)
                :topic (s18l / 晚会 :mod (s18m / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18n / 后
        :op1 (s18o / 选择-01
            :ARG0 (s18p / 设计师 :mod (s18q / 剩下) :mod (s18r / 十强))
            :ARG1 (s18s / 拍档 :possessor s18p)
            :manner (s18t / 重新)
            :aspect performance))
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / have-91
        :ARG1 (s19c / 设计师)
        :ARG2 (s19d / 时间
            :ARG0-of (s19e / 不足-01
                :ARG2 (s19f / temporal-quantity :quant 1 :unit (s19g / 天))
                :aspect state))
        :purpose (s19h / 完成-01 :ARG0 s19c :ARG1 (s19i / 作品) :aspect process)
        :place (s19j / 挑战 :mod (s19k / 本次))
        :aspect state)
    :op2 (s19l / 前往-01
        :ARG0 s19c
        :ARG1 (s19m / 晚会
            :mod (s19n / 毕业)
            :place (s19o / 学校 :mod (s19p / 某)))
        :purpose (s19q / 展示-01
            :ARG0 s19c
            :ARG1 (s19r / 设计 :possessor s19c)
            :recipient (s19s / 高中生)
            :aspect performance)
        :temporal (s19t / 晚上)
        :aspect performance)
    :op3 (s19v / 投选-00
        :ARG0 s19s
        :ARG1 (s19w / 设计
            :possessor s19s
            :ARG1-of (s19x / 心爱-01 :aspect state))
        :manner (s19y / 方式
            :ARG1-of (s19z / identity-91 :ARG2 (s19a1 / 投票) :aspect state))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20b / 优胜者 :place (s20c / 挑战 :mod (s20d / 本次)))
    :ARG1 (s20e / 权
        :mod (s20f / 豁免-01
            :ARG1 (s20g / 淘汰-01
                :place (s20h / 挑战
                    :mod (s20i / 下一场)
                    :ord (s20j / ordinal-entity
                        :value 1
                        :unit (s20k / 个)
                        :mod (s20l / 最后)
                        :range (s20m / 本季)))
                :aspect performance)
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / 须-01
    :ARG0 (s21b / 设计师)
    :ARG1 (s21c / and
        :op1 (s21d / 为-02
            :ARG0 (s21e / 人 :quant 2)
            :ARG1 (s21f / 队 :quant 1)
            :aspect state)
        :op2 (s21g / 为-02
            :ARG0 (s21h / museum :name (s21i / name :op1 "所罗门·R·古根汉美术馆"))
            :ARG1 (s21j / 灵感)
            :purpose (s21k / 运用-01
                :ARG0 (s21l / 设计师 :part (s21m / 每队))
                :ARG1 (s21n / 软件
                    :mod (s21o / 设计-01
                        :ARG1 (s21p / 布料 :mod (s21q / 花纹))
                        :aspect activity)
                    :ARG1-of (s21r / 提供-01
                        :ARG0 (s21s / company :name (s21t / name :op1 "惠普公司"))
                        :aspect performance))
                :purpose (s21u / 设计-01 :ARG0 s21l :ARG1 s21p :aspect performance)
                :aspect performance)
            :aspect state)
        :op3 (s21v / 运用-01
            :ARG0 s21l
            :ARG1 s21p
            :purpose (s21w / 设计-01
                :ARG0 s21l
                :ARG1 (s21x / and
                    :op1 (s21y / 时装 :mod (s21z / 前卫派) :quant 1 :unit (s21a1 / 款))
                    :op2 (s21b1 / 成衣 :quant 1 :unit (s21c1 / 款)))
                :aspect performance)
            :aspect performance))
    :aspect state)

# ::snt 22
# sentence level graph:
(s22a / have-91
    :ARG1 (s22b / 设计师 :part (s22c / 每队))
    :ARG2 (s22d / and
        :op1 (s22e / 预算
            :ARG1-of (s22f / identity-91
                :ARG2 (s22g / monetary-quantity :quant 200 :unit (s22h / 美元))
                :aspect state)
            :purpose (s22i / 购买-01
                :ARG0 s22b
                :ARG1 (s22j / 布料 :mod (s22k / 其他))
                :aspect performance))
        :op2 (s22l / 时间
            :ARG1-of (s22m / identity-91
                :ARG2 (s22n / temporal-quantity :quant 2 :unit (s22o / 天))
                :aspect state)))
    :purpose (s22p / 完成-01 :ARG0 s22b :ARG1 (s22q / 作品) :aspect process)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (s23b / 优胜者)
    :ARG1 (s23c / and
        :op1 (s23d / 计算机 :mod (s23e / 笔记本) :quant 1 :unit (s23f / 部))
        :op2 (s23g / monetary-quantity
            :quant 10000
            :unit (s23h / 美元)
            :ARG1-of (s23i / 提供-01
                :ARG0 (s23j / company :name (s23k / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 告知-01
        :ARG2 (s24y / 设计师 :mod (s24z / 剩下) :mod (s24a1 / 五强))
        :ARG1 (s24c / but-91
            :ARG1 (s24d / 进行-04
                :ARG0 (s24e / 挑战 :mod (s24f / 所有))
                :manner (s24g / 形式
                    :ARG1-of (s24h / identity-91 :ARG2 (s24i / 队制) :aspect state))
                :polarity -
                :range (s24j / 起 :op1 (s24k / 挑战 :mod (s24l / 本次)))
                :aspect performance)
            :ARG2 (s24m / 协助-02
                :ARG0 (s24n / 助手 :mod (s24o / 缝纫))
                :ARG1 s24y
                :ARG2 (s24q / 完成-01 :ARG0 s24y :ARG1 (s24r / 作品) :aspect process)
                :temporal (s24s / 挑战 :mod (s24t / 其后))
                :reason (s24u / identity-91
                    :ARG1 (s24v / 本季)
                    :ARG2 (s24w / 赛季 :mod (s24x / 团体))
                    :aspect state)
                :aspect endeavor))
        :aspect performance)
    :op2 (s24b1 / identity-91
        :ARG1 s24n
        :ARG2 (s24c1 / 设计师
            :ARG1-of (s24d1 / 淘汰-01 :temporal (s24e1 / 早前) :aspect performance))
        :mod (s24f1 / 却)
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 须-01
        :ARG0 (s25c / 设计师)
        :ARG1 (s25d / 设计-01
            :ARG0 s25c
            :ARG1 (s25e / 时装
                :quant 1
                :unit (s25f / 套)
                :topic (s25g / 封面 :mod (s25h / 杂志)))
            :affectee (s25i / magazine :name (s25j / name :op1 "美丽佳人"))
            :aspect performance)
        :place (s25k / 挑战 :mod (s25l / 本次))
        :aspect state)
    :op2 (s25m / have-91
        :ARG1 (s25n / 设计师 :mod (s25o / 每位))
        :ARG2 (s25p / and
            :op1 (s25q / 预算
                :ARG1-of (s25r / identity-91
                    :ARG2 (s25s / monetary-quantity :quant 250 :unit (s25t / 美元))
                    :aspect state))
            :op2 (s25u / 时间
                :ARG1-of (s25v / identity-91
                    :ARG2 (s25w / temporal-quantity :quant 1 :unit (s25x / 天))
                    :aspect state)))
        :purpose (s25y / 完成-01 :ARG0 s25n :ARG1 (s25z / 作品) :aspect process)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 穿着-00
        :ARG0 (s26c / individual-person :name (s26d / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26e / 设计 :mod (s26f / 优胜))
        :aspect performance)
    :op2 (s26g / 刊载-01
        :ARG1 s26e
        :place (s26h / 封面
            :part (s26i / magazine
                :name (s26j / name :op1 "美丽佳人" :op2 "美国版")
                :temporal (s26k / date-entity :year 2013 :month 5)))
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 须-01
    :ARG0 (s27b / 设计师)
    :ARG1 (s27c / 前往-01
        :ARG0 s27b
        :companion (s27d / 助手 :mod (s27e / 缝纫) :possessor s27b)
        :ARG1 (s27f / 时尚之都
            :place (s27g / continent :name (s27h / name :op1 "欧洲"))
            :ARG1-of (s27i / include-91
                :ARG2 (s27j / and
                    :op1 (s27k / city :name (s27l / name :op1 "伦敦"))
                    :op2 (s27m / city :name (s27n / name :op1 "巴黎"))
                    :op3 (s27o / city :name (s27p / name :op1 "柏林"))
                    :op4 (s27q / city :name (s27r / name :op1 "巴塞罗那")))
                :aspect state))
        :purpose (s27s / and
            :op1 (s27t / 汲取-01 :ARG0 s27b :ARG1 (s27u / 灵感) :aspect performance)
            :op2 (s27v / 设计-01
                :ARG0 s27b
                :ARG1 (s27w / 时装
                    :quant 1
                    :unit (s27x / 款)
                    :mod (s27y / 高级)
                    :mod (s27z / 定制))
                :aspect performance))
        :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / identity-91
        :ARG1 (s28c / 挑战 :mod (s28d / 本次))
        :ARG2 (s28e / 生死战
            :ARG1-of (s28f / 运用-01
                :ARG0 (s28g / individual-person
                    :name (s28h / name :op1 "Michelle")
                    :ARG1-of (s28i / 淘汰-01
                        :mod (s28j / 险)
                        :place (s28k / 挑战 :mod (s28l / 上场))
                        :aspect performance))
                :aspect performance)
            :ARG1-of (s28m / 给予-01
                :ARG0 (s28n / 评审们)
                :ARG1 (s28o / 机会
                    :ord (s28p / ordinal-entity :value 2 :unit (s28q / 次))
                    :possessor s28g)
                :ARG2 s28g
                :aspect performance))
        :mod (s28r / 同样)
        :aspect state)
    :op2 (s28s / 须-01
        :ARG0 s28g
        :ARG1 (s28t / 留-01
            :ARG0 s28g
            :place (s28u / city :name (s28v / name :op1 "纽约市"))
            :purpose (s28w / 找寻-01 :ARG0 s28g :ARG1 (s28x / 灵感) :aspect process)
            :aspect state)
        :mod (s28y / 却)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / have-91
    :ARG1 (s29b / 设计师 :mod (s29c / 每位))
    :ARG2 (s29d / and
        :op1 (s29e / 预算
            :ARG1-of (s29f / identity-91
                :ARG2 (s29g / monetary-quantity :quant 1000 :unit (s29h / 美元))
                :aspect state))
        :op2 (s29i / 时间
            :ARG1-of (s29j / identity-91
                :ARG2 (s29k / temporal-quantity :quant 2 :unit (s29l / 天))
                :aspect state)))
    :purpose (s29m / 完成-01 :ARG0 s29b :ARG1 (s29n / 作品) :aspect process)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / identity-91
        :ARG1 (s30c / 挑战 :mod (s30d / 本次))
        :ARG2 (s30e / 挑战
            :ord (s30f / ordinal-entity
                :value 1
                :unit (s30g / 场)
                :mod (s30h / 最后)
                :range (s30i / 本季)))
        :mod (s30j / 同样)
        :aspect state)
    :op2 (s30k / 选出-01
        :ARG0 (s30l / 评审们)
        :ARG1 (s30m / 设计师
            :ARG0-of (s30n / 晋身-00 :ARG1 (s30o / 时装周) :aspect process))
        :place s30c
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 须-01
        :ARG0 (s31c / 设计师 :mod (s31d / 剩下) :mod (s31e / 四强))
        :ARG1 (s31f / 运用-01
            :ARG0 s31c
            :ARG1 (s31g / 预算
                :ARG1-of (s31h / identity-91
                    :ARG2 (s31i / monetary-quantity :quant 10000 :unit (s31j / 美元))
                    :aspect state))
            :range (s31k / 内 :op1 (s31l / temporal-quantity :quant 4 :unit (s31m / 月)))
            :purpose (s31n / 设计-01
                :ARG0 s31c
                :ARG1 (s31o / 系列
                    :quant 1
                    :unit (s31p / 个)
                    :mod (s31q / 秋装)
                    :ARG0-of (s31r / 包含-01
                        :ARG1 (s31s / 设计 :quant 12 :unit (s31t / 款))
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :aspect state)
    :op2 (s31u / and
        :op1 (s31v / 拜访-01
            :ARG0 (s31w / individual-person :name (s31x / name :op1 "提姆·冈恩"))
            :ARG1 s31c
            :manner (s31y / 亲自)
            :temporal (s31a1 / 期间 :op1 (s31b1 / 工作-01 :aspect activity))
            :aspect performance)
        :op2 (s31z / 指导-01 :ARG0 s31w :ARG1 s31c :aspect performance))
    :op3 (s31c1 / 协助-02
        :ARG0 (s31d1 / 助手 :mod (s31e1 / 缝纫))
        :ARG1 (s31f1 / 设计师)
        :ARG2 (s31g1 / 完成-01 :ARG0 s31f1 :ARG1 (s31h1 / 设计) :aspect process)
        :temporal (s31i1 / 后
            :op1 (s31j1 / 回到-01
                :ARG0 s31f1
                :ARG1 (s31k1 / city :name (s31l1 / name :op1 "纽约"))
                :aspect performance))
        :aspect endeavor))

# ::snt 32
# sentence level graph:
(s32a / but-91
    :ARG2 (s32b / and
        :op1 (s32c / 须-01
            :ARG0 (s32d / 设计师 :mod (s32e / 四强))
            :ARG1 (s32f / 展示-01
                :ARG0 s32d
                :ARG1 (s32g / 设计
                    :quant 3
                    :unit (s32h / 款)
                    :ARG1-of (s32i / include-91
                        :ARG2 (s32j / 系列 :possessor s32d)
                        :aspect state))
                :recipient (s32k / 评审们)
                :temporal (s32l / 后
                    :op1 (s32m / 回到-01
                        :ARG0 s32d
                        :ARG1 (s32n / city :name (s32o / name :op1 "纽约"))
                        :aspect performance))
                :aspect performance)
            :reason (s32p / 晋身-00
                :ARG0 (s32q / 人 :quant 3 :mod (s32r / 只有))
                :ARG1 (s32s / 时装周)
                :aspect process)
            :aspect state)
        :op2 (s32t / 选出-01
            :ARG0 s32k
            :ARG1 (s32u / 设计师
                :ARG0-of (s32v / 晋身-00 :ARG1 s32s :aspect process))
            :aspect performance)))

# ::snt 33
# sentence level graph:
(s33a / 须-01
    :ARG0 (s33b / 设计师 :mod (s33c / 三强))
    :ARG1 (s33d / and
        :op1 (s33e / 运用-01
            :ARG0 s33b
            :ARG1 (s33f / 时间 :mod (s33g / 剩下))
            :purpose (s33h / 继续-01
                :ARG0 s33b
                :ARG1 (s33i / 完成-01
                    :ARG0 s33b
                    :ARG1 (s33j / 工作
                        :mod (s33k / 准备)
                        :topic (s33l / 系列 :mod (s33m / 最后) :mod (s33n / 时装周)))
                    :aspect process)
                :aspect activity)
            :aspect performance)
        :op2 (s33o / 试衣-00 :ARG0 s33b :affectee (s33p / 模特儿) :aspect performance)
        :op3 (s33q / 讨论-01
            :ARG0 s33b
            :companion (s33r / 造型师)
            :ARG1 (s33s / 设计
                :topic (s33t / and
                    :op1 (s33u / 发型)
                    :op2 (s33v / 化妆)))
            :aspect performance)
        :op4 (s33w / 展示-01
            :ARG0 s33b
            :ARG1 (s33x / 系列 :mod (s33y / 时装) :possessor s33b)
            :place s33n
            :temporal (s33a1 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 点出-01
        :ARG0 (s34c / 评审们)
        :ARG1 (s34d / 优缺点 :possessor (s34e / 系列))
        :temporal (s34f / 最后)
        :aspect performance)
    :op2 (s34g / 选出-01
        :ARG0 s34c
        :ARG1 (s34h / 冠军 :mod (s34i / 本季))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / identity-91
        :ARG1 (s35c / 本集)
        :ARG2 (s35d / 回顾-01
            :ARG1 (s35e / implicit-argument
                :ord (s35f / ordinal-entity :value 11 :unit (s35g / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35h / 回顾-01
        :ARG0 (s35i / 设计师
            :mod (s35j / 所有)
            :mod (s35k / ordinal-entity :value 11 :unit (s35v / 季)))
        :companion (s35m / 编辑
            :mod (s35n / 高级)
            :mod (s35o / 时尚)
            :ARG3-of (s35p / have-org-role-92
                :ARG2 (s35q / magazine :name (s35r / name :op1 "美丽佳人"))
                :aspect state))
        :manner (s35s / 一同)
        :ARG1 (s35t / 往事 :mod (s35u / 本季))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (s1p :overlap s1m)
               (document-creation-time :overlap s1a)
               (s1a :overlap s1h)
               (s1h :overlap s1i)
               (s1a :overlap s1l)
               (document-creation-time :before s2b)
               (s2b :overlap s2f)
               (s2b :overlap s2i)
               (s2i :overlap s2m)
               (document-creation-time :before s3b)
               (s3b :overlap s3g)
               (s3b :overlap s3k)
               (s3k :overlap s3q)
               (s3b :overlap s3t)
               (s3b :overlap s3z)
               (s3z :overlap s3a4)
               (document-creation-time :before s4a)
               (document-creation-time :before s5b)
               (document-creation-time :before s5o)
               (s5b :overlap s5f)
               (s5b :overlap s5t)
               (s5b :overlap s5w)
               (s5b :overlap s5a1)
               (s5b :overlap s5d1)
               (s5b :overlap s5g1)
               (s5g1 :overlap s5i1)
               (s5i1 :overlap s5k1)
               (document-creation-time :before s6a)
               (s6a :overlap s6c)
               (s6a :overlap s6h)
               (s6a :overlap s6m)
               (document-creation-time :before s7b)
               (s7b :before s7g)
               (s7g :overlap s7h)
               (s7b :overlap s7l)
               (document-creation-time :before s8a)
               (s8a :overlap s8d)
               (s8d :overlap s8h)
               (s8h :overlap s8k)
               (document-creation-time :before s9b)
               (s9b :overlap s9g)
               (s9b :overlap s9k)
               (s9b :overlap s9n)
               (s9b :overlap s9p)
               (s9p :overlap s9s)
               (s9s :overlap s9t)
               (document-creation-time :before s10b)
               (s10b :overlap s10e)
               (s10e :overlap s10i)
               (s10e :overlap s10s)
               (s10s :overlap s10v)
               (s10b :overlap s10y)
               (document-creation-time :before s11b)
               (s11b :overlap s11g)
               (s11b :overlap s11k)
               (s11b :overlap s11n)
               (s11b :overlap s11p)
               (s11p :overlap s11s)
               (s11s :overlap s11t)
               (s11b :overlap s11w)
               (document-creation-time :before s12b)
               (s12b :overlap s12e)
               (s12e :overlap s12h)
               (s12h :overlap s12i)
               (s12h :overlap s12l)
               (s12b :overlap s12p)
               (s12p :overlap s12s)
               (s12s :overlap s12w)
               (s12w :overlap s12x)
               (s12s :overlap s12b1)
               (s12b1 :overlap s12c1)
               (document-creation-time :before s13b)
               (s13b :overlap s13g)
               (s13b :overlap s13k)
               (s13b :overlap s13n)
               (s13b :overlap s13p)
               (s13p :overlap s13u)
               (s13u :overlap s13v)
               (s13b :overlap s13y)
               (s13y :overlap s13f1)
               (s13y :overlap s13h1)
               (document-creation-time :before s14a)
               (s14a :overlap s14d)
               (s14d :overlap s14l)
               (s14l :overlap s14o)
               (document-creation-time :before s15b)
               (s15b :overlap s15g)
               (s15b :overlap s15k)
               (s15b :overlap s15n)
               (s15b :overlap s15p)
               (s15p :overlap s15s)
               (s15s :overlap s15t)
               (document-creation-time :before s16b)
               (s16b :overlap s16j)
               (s16b :overlap s16m)
               (s16b :before s16q)
               (document-creation-time :before s17b)
               (s17b :overlap s17i)
               (s17b :before s17k)
               (document-creation-time :before s18o)
               (s18o :before s18a)
               (s18a :overlap s18d)
               (s18d :overlap s18i)
               (document-creation-time :before s19b)
               (s19b :overlap s19e)
               (s19b :overlap s19h)
               (s19b :overlap s19l)
               (s19l :overlap s19q)
               (s19b :overlap s19v)
               (s19v :overlap s19x)
               (s19v :overlap s19z)
               (document-creation-time :before s20a)
               (s20a :overlap s20f)
               (s20f :overlap s20g)
               (document-creation-time :before s21a)
               (s21a :overlap s21d)
               (s21a :overlap s21g)
               (s21g :overlap s21k)
               (s21k :overlap s21o)
               (s21k :overlap s21r)
               (s21k :overlap s21u)
               (s21a :overlap s21v)
               (s21v :overlap s21w)
               (document-creation-time :before s22a)
               (s22a :overlap s22f)
               (s22a :overlap s22i)
               (s22a :overlap s22m)
               (s22a :overlap s22p)
               (document-creation-time :before s23a)
               (s23a :overlap s23i)
               (document-creation-time :before s24b)
               (s24b :overlap s24d)
               (s24b :overlap s24h)
               (s24b :overlap s24m)
               (s24m :overlap s24q)
               (s24m :overlap s24u)
               (s24b :overlap s24b1)
               (s24b1 :after s24d1)
               (document-creation-time :before s25b)
               (s25b :overlap s25d)
               (s25b :overlap s25m)
               (s25m :overlap s25r)
               (s25m :overlap s25v)
               (s25m :overlap s25y)
               (document-creation-time :before s26b)
               (document-creation-time :before s26k)
               (s26b :overlap s26g)
               (document-creation-time :before s27a)
               (s27a :overlap s27c)
               (s27c :overlap s27i)
               (s27c :overlap s27t)
               (s27t :overlap s27v)
               (document-creation-time :before s28b)
               (s28b :overlap s28f)
               (s28b :overlap s28i)
               (s28b :overlap s28m)
               (s28b :overlap s28s)
               (s28s :overlap s28t)
               (s28t :overlap s28w)
               (document-creation-time :before s29a)
               (s29a :overlap s29f)
               (s29a :overlap s29j)
               (s29a :overlap s29m)
               (document-creation-time :before s30b)
               (s30b :overlap s30k)
               (s30k :overlap s30n)
               (document-creation-time :before s31b)
               (s31b :overlap s31f)
               (s31f :overlap s31h)
               (s31f :overlap s31n)
               (s31n :overlap s31r)
               (s31b :overlap s31v)
               (s31v :overlap s31b1)
               (s31v :overlap s31z)
               (s31b :overlap s31c1)
               (s31c1 :overlap s31g1)
               (s31c1 :after s31j1)
               (document-creation-time :before s32c)
               (s32c :overlap s32f)
               (s32f :overlap s32i)
               (s32f :after s32m)
               (s32c :overlap s32p)
               (s32c :before s32t)
               (s32t :overlap s32v)
               (document-creation-time :before s33a)
               (s33a :overlap s33e)
               (s33e :overlap s33h)
               (s33h :overlap s33i)
               (s33e :before s33o)
               (s33o :before s33q)
               (s33q :before s33w)
               (document-creation-time :before s34b)
               (s34b :before s34g)
               (document-creation-time :before s35b)
               (s35b :overlap s35d)
               (s35b :overlap s35h))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1h)
            (author :full-affirmative s1i)
            (author :full-affirmative s1l)
            (author :full-affirmative s1m)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-affirmative s2i)
            (author :full-affirmative s2m)
            (author :full-affirmative s3b)
            (author :full-affirmative s3g)
            (author :full-affirmative s3k)
            (author :full-affirmative s3q)
            (author :full-affirmative s3t)
            (author :full-affirmative s3z)
            (author :full-affirmative s3a4)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s5t)
            (author :full-affirmative s5w)
            (author :full-affirmative s5a1)
            (author :full-affirmative s5d1)
            (author :neutral-affirmative s5g1)
            (author :full-affirmative s5i1)
            (author :full-affirmative s5k1)
            (author :full-affirmative s6a)
            (author :full-affirmative s6c)
            (author :full-affirmative s6h)
            (author :full-affirmative s6m)
            (author :full-affirmative s7b)
            (author :full-affirmative s7g)
            (author :full-affirmative s7h)
            (author :full-affirmative s7l)
            (author :full-affirmative s8a)
            (author :full-affirmative s8d)
            (author :full-affirmative s8h)
            (author :neutral-affirmative s8k)
            (author :full-affirmative s9b)
            (author :full-affirmative s9g)
            (author :full-affirmative s9k)
            (author :full-affirmative s9n)
            (author :full-affirmative s9p)
            (author :full-affirmative s9s)
            (author :full-affirmative s9t)
            (author :full-affirmative s10b)
            (author :full-affirmative s10e)
            (author :full-affirmative s10i)
            (author :full-affirmative s10s)
            (author :full-affirmative s10v)
            (author :full-affirmative s10y)
            (author :full-affirmative s11b)
            (author :full-affirmative s11g)
            (author :full-affirmative s11k)
            (author :full-affirmative s11n)
            (author :full-affirmative s11p)
            (author :full-affirmative s11s)
            (author :full-affirmative s11t)
            (author :full-affirmative s11w)
            (author :full-affirmative s12b)
            (author :full-affirmative s12e)
            (author :full-affirmative s12h)
            (author :full-affirmative s12i)
            (author :full-affirmative s12l)
            (author :full-affirmative s12p)
            (author :full-affirmative s12s)
            (author :full-affirmative s12w)
            (author :full-affirmative s12x)
            (author :full-affirmative s12b1)
            (author :full-affirmative s12c1)
            (author :full-affirmative s13b)
            (author :full-affirmative s13g)
            (author :full-affirmative s13k)
            (author :full-affirmative s13n)
            (author :full-affirmative s13p)
            (author :full-affirmative s13u)
            (author :full-affirmative s13v)
            (author :full-affirmative s13y)
            (author :full-affirmative s13f1)
            (author :full-affirmative s13h1)
            (author :full-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s14l)
            (author :full-affirmative s14o)
            (author :full-affirmative s15b)
            (author :full-affirmative s15g)
            (author :full-affirmative s15k)
            (author :full-affirmative s15n)
            (author :full-affirmative s15p)
            (author :full-affirmative s15s)
            (author :full-affirmative s15t)
            (author :neutral-affirmative s16b)
            (author :full-affirmative s16j)
            (author :full-affirmative s16m)
            (author :full-affirmative s16q)
            (author :neutral-affirmative s17b)
            (author :full-affirmative s17i)
            (author :full-affirmative s17k)
            (author :full-affirmative s18a)
            (author :full-affirmative s18d)
            (author :full-affirmative s18i)
            (author :full-affirmative s18o)
            (author :full-affirmative s19b)
            (author :full-affirmative s19e)
            (author :full-affirmative s19h)
            (author :full-affirmative s19l)
            (author :full-affirmative s19q)
            (author :full-affirmative s19v)
            (author :full-affirmative s19x)
            (author :full-affirmative s19z)
            (author :full-affirmative s20a)
            (author :full-affirmative s20f)
            (author :full-affirmative s20g)
            (author :full-affirmative s21a)
            (author :full-affirmative s21d)
            (author :full-affirmative s21g)
            (author :full-affirmative s21k)
            (author :full-affirmative s21o)
            (author :full-affirmative s21r)
            (author :full-affirmative s21u)
            (author :full-affirmative s21v)
            (author :full-affirmative s21w)
            (author :full-affirmative s22a)
            (author :full-affirmative s22f)
            (author :full-affirmative s22i)
            (author :full-affirmative s22m)
            (author :full-affirmative s22p)
            (author :full-affirmative s23a)
            (author :full-affirmative s23i)
            (author :full-affirmative s24b)
            (author :full-negative s24d)
            (author :full-affirmative s24h)
            (author :full-affirmative s24m)
            (author :full-affirmative s24q)
            (author :full-affirmative s24u)
            (author :full-affirmative s24b1)
            (author :full-affirmative s24d1)
            (author :full-affirmative s25b)
            (author :full-affirmative s25d)
            (author :full-affirmative s25m)
            (author :full-affirmative s25r)
            (author :full-affirmative s25v)
            (author :full-affirmative s25y)
            (author :full-affirmative s26b)
            (author :full-affirmative s26g)
            (author :full-affirmative s27a)
            (author :full-affirmative s27c)
            (author :full-affirmative s27i)
            (author :full-affirmative s27t)
            (author :full-affirmative s27v)
            (author :full-affirmative s28b)
            (author :full-affirmative s28f)
            (author :full-affirmative s28i)
            (author :full-affirmative s28m)
            (author :full-affirmative s28s)
            (author :full-affirmative s28t)
            (author :full-affirmative s28w)
            (author :full-affirmative s29a)
            (author :full-affirmative s29f)
            (author :full-affirmative s29j)
            (author :full-affirmative s29m)
            (author :full-affirmative s30b)
            (author :full-affirmative s30k)
            (author :neutral-affirmative s30n)
            (author :full-affirmative s31b)
            (author :full-affirmative s31f)
            (author :full-affirmative s31h)
            (author :full-affirmative s31n)
            (author :full-affirmative s31r)
            (author :full-affirmative s31v)
            (author :full-affirmative s31b1)
            (author :full-affirmative s31z)
            (author :full-affirmative s31c1)
            (author :full-affirmative s31g1)
            (author :full-affirmative s31j1)
            (author :full-affirmative s32c)
            (author :full-affirmative s32f)
            (author :full-affirmative s32i)
            (author :full-affirmative s32m)
            (author :full-affirmative s32p)
            (author :full-affirmative s32t)
            (author :neutral-affirmative s32v)
            (author :full-affirmative s33a)
            (author :full-affirmative s33e)
            (author :full-affirmative s33h)
            (author :full-affirmative s33i)
            (author :full-affirmative s33o)
            (author :full-affirmative s33q)
            (author :full-affirmative s33w)
            (author :full-affirmative s34b)
            (author :full-affirmative s34g)
            (author :full-affirmative s35b)
            (author :full-affirmative s35d)
            (author :full-affirmative s35h))
    :coref ((s1b :same-entity s2c)
            (s1b :same-entity s3d)
            (s1b :same-entity s4f)
            (s1b :same-entity s7i)
            (s1b :same-entity s20m)
            (s1b :same-entity s24v)
            (s1b :same-entity s30i)
            (s1b :same-entity s34i)
            (s1b :same-entity s35u)
            (s3u :same-entity s4b)
            (s4b :same-entity s7c)
            (s7c :same-entity s8b)
            (s8b :same-entity s9c)
            (s3e :same-entity s12k)
            (s12k :same-entity s13z)
            (s3a1 :same-entity s31w)
            (s3r :same-entity s5g)
            (s5g :same-entity s6i)
            (s6i :same-entity s25i)
            (s25i :same-entity s26i)
            (s26i :same-entity s35q)
            (s5e1 :same-entity s6n)
            (s5u :same-entity s21s)
            (s21s :same-entity s23j)
            (s7e :same-entity s8e)
            (s8e :same-entity s28u)
            (s28u :same-entity s31k1)
            (s31k1 :same-entity s32n)
            (s16d :same-entity s17g)
            (s16h :same-entity s17c)
            (s17l :same-entity s28g)
            (s28n :same-entity s30l)
            (s30l :same-entity s32k)
            (s32k :same-entity s34c)
            (s24n :same-entity s31d1)
            (s30o :same-entity s32s)
            (s31j1 :same-event s32m)
            (s30n :same-event s32v))
)

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1s / show
        :name (s1n / name
            :op1 "天桥"
            :op2 "骄子")
        :ARG0-of (s1x / 首播-01
            :place (s1c / country
                :name (s1n2 / name
                    :op1 "美国"))
            :temporal (s1d / date-entity
                :year 2013
                :month 1
                :day 24)
            :aspect performance)
        :ord (s1o / ordinal-entity
            :value 11
            :unit (s1x9 / 季)))
    :ARG2 (s1x2 / 节目
        :mod (s1x3 / 竞赛-01
            :aspect performance)
        :mod (s1x4 / 实境)
        :quant 1
        :unit (s1x5 / 个)
        :ARG0-of (s1x6 / 有关-01
            :ARG2 (s1x7 / 设计-01
                :ARG1 (s1x8 / 时装)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 有别-01
        :ARG0 (s2x2 / 本季)
        :ARG1 (s2x3 / 各季
            :temporal (s2x4 / 以往))
        :aspect state)
    :op2 (s2i2 / identity-91
        :ARG1 s2x2
        :ARG2 (s2x5 / 赛季
            :mod (s2x7 / 团体)))
    :op3 (s2x6 / 进行-04
        :ARG0 (s2x17 / 挑战赛
            :quant (s2x9 / 所有))
        :manner (s2x19 / 形式
            :mod (s2x20 / 队制))
        :mod (s2x8 / 都)
        :aspect performance))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3i2 / identity-91
        :ARG1 (s3x / 主持人
            :mod (s3x2 / 本季))
        :ARG2 (s3i4 / individual-person
            :name (s3n2 / name
                :op1 "海蒂·克隆")
            :ARG1-of (s3i3 / identity-91
                :ARG2 (s3x4 / 名模
                    :mod (s3x5 / 超级))))
        :mod (s3x3 / 同样)
        :aspect state)
    :op2 (s3x23 / 担任-01
        :ARG0 s3i4
        :ARG1 (s3x6 / 评审
            :mod (s3x25 / 常座))
        :companion (s3x8 / 总监
            :mod (s3x10 / 专栏
                :mod (s3x11 / 时尚))
            :ARG3-of (s3h / have-org-role-91
                :ARG2 (s3m / magazine
                    :name (s3n / name
                        :op1 "美丽"
                        :op2 "佳人"
                        :op3 "杂志"))))
        :aspect performance)
    :op3 (s3x15 / 取代-01
        :ARG0 (s3x16 / 设计师)
        :ARG1 (s3p4 / person
            :name (s3n3 / name
                :op1 "迈可·寇斯"))
        :ARG2 (s3x17 / 位置
            :ARG1-of (s3i6 / identity-91
                :ARG2 (s3x12 / 评审
                    :mod (s3x13 / 常座))
                :aspect state))
        :aspect performance)
    :op4 (s3i7 / identity-91
        :ARG1 (s3i8 / individual-person
            :name (s3n4 / name
                :op1 "提姆·冈恩"))
        :ARG2 (s3x9 / 顾问
            :ARG0-of (s3x14 / 指导-02
                :ARG1 (s3x18 / 设计师)
                :aspect performance))
        :aspect state
        :mod (s3x7 / 却)))

# ::snt 4
# sentence level graph:
(s4x / 争取-01
    :ARG0 (s4x2 / 设计师
        :quant 16
        :unit (s4x6 / 位))
    :ARG2 (s4x4 / 头衔
        :mod (s4x5 / 冠军))
    :aspect performance
    :temporal (s4x3 / 本季))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x / 得到-01
        :ARG0 (s5x2 / 设计师
            :mod (s5x3 / 冠军))
        :ARG1 (s5a2 / and
            :op1 (s5x4 / 专访-01
                :ARG0 (s5m3 / magazine
                    :name (s5n / name
                        :op1 "美丽佳人"))
                :ARG1 s5x2
                :mod (s5x5 / 内页
                    :part (s5x6 / 杂志))
                :mod (s5x8 / 特别)
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name
                    :op1 "Lexus"
                    :op2 "GS"
                    :op3 "汽车")
                :mod (s5x9 / 型
                    :temporal (s5d / date-entity
                        :year 2013))
                :quant 1
                :unit (s5x10 / 辆))
            :op3 (s5a3 / and
                :op1 (s5x11 / 科技)
                :op2 (s5x12 / 设备)
                :ARG1-of (s5x13 / 提供-01
                    :ARG0 (s5c / company
                        :name (s5n3 / name
                            :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5x14 / 价值-01
                    :ARG1 (s5m / monetary-quantity
                        :unit (s5x15 / 美元)
                        :quant (s5x7 / 50000))
                    :aspect state))
            :op4 (s5x17 / 创业金
                :ARG1-of (s5x20 / 提供-01
                    :ARG0 (s5c2 / company
                        :name (s5n4 / name
                            :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i2 / identity-91
                    :ARG2 (s5m2 / monetary-quantity
                        :unit (s5x16 / 美元)
                        :quant (s5x18 / 100000))
                    :aspect state)))
        :aspect performance)
    :op2 (s5x27 / 获得-01
        :ARG0 s5x2
        :ARG1 (s5x21 / 机会
            :ARG1-of (s5i3 / identity-91
                :ARG1 (s5x22 / 销售-01
                    :ARG1 (s5x23 / 成衣
                        :ARG1-of (s5x24 / 设计-01
                            :ARG0 s5x2
                            :aspect performance))
                    :place (s5c3 / company
                        :name (s5n5 / name
                            :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6x / 得到-01
    :ARG0 (s6x9 / 模特儿
        :ARG0-of (s6x10 / 胜出-01
            :companion (s6x11 / 设计师
                :mod (s6x12 / 冠军))
            :aspect performance))
    :ARG1 (s6a / and
        :op1 (s6x4 / 机会
            :ARG1-of (s6i2 / identity-91
                :ARG2 (s6x2 / 刊登-01
                    :ARG0 (s6m2 / magazine
                        :name (s6n / name
                            :op1 "美丽佳人"))
                    :aspect performance)))
        :op2 (s6m / monetary-quantity
            :quant (s6x3 / 25000)
            :unit (s6x7 / 美元)
            :ARG1-of (s6x8 / 提供-01
                :ARG0 (s6c / company
                    :name (s6n2 / name
                        :op1 "欧莱雅"))
                :aspect performance)))
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7x / 来到-01
        :ARG0 (s7x13 / 设计师
            :quant 16
            :unit (s7x14 / 位))
        :ARG1 (s7c / city
            :name (s7n / name
                :op1 "纽约"))
        :aspect performance)
    :op2 (s7x2 / 告知-01
        :ARG1 s7x13
        :ARG2 (s7i2 / identity-91
            :ARG1 (s7x6 / 本季)
            :ARG2 (s7x15 / 赛季
                :manner (s7x16 / 团体)))
        :aspect performance)
    :op3 (s7x3 / 分-01
        :ARG0 (s7x4 / 节目组)
        :ARG1 s7x13
        :ARG2 (s7x5 / 队
            :quant 2)
        :temporal (s7x8 / 事先)
        :mod (s7x10 / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 须-01
    :ARG0 (s8x15 / 设计师
        :mod (s8x16 / 每位))
    :ARG1 (s8x8 / 为-02
        :ARG0 (s8c / city
            :name (s8n / name
                :op1 "纽约"))
        :ARG1 (s8x7 / 灵感)
        :aspect state
        :purpose (s8x2 / 设计-01
            :ARG0 s8x15
            :ARG1 (s8x5 / 时装
                :ARG0-of (s8x6 / 代表-01
                    :ARG1 (s8x9 / 风格
                        :manner-of (s8x10 / 设计-01
                            :ARG0 s8x15
                            :aspect performance))
                    :aspect state)
                :unit (s8x3 / 款)
                :quant 1)
            :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9h / have-91
        :ARG1 (s9x14 / 设计师
            :part-of (s9x16 / 每队))
        :ARG1 (s9a2 / and
            :op1 (s9x8 / 预算
                :ARG1-of (s9i2 / identity-91
                    :ARG2 (s9m / monetary-quantity
                        :unit (s9x9 / 美元)
                        :quant 1000)
                    :aspect state))
            :op2 (s9x6 / 时间
                :ARG1-of (s9i3 / identity-91
                    :ARG2 (s9t / temporal-quantity
                        :unit (s9x7 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s9x18 / 完成-01
            :ARG0 s9x14
            :ARG1 (s9x19 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s9x11 / 获得-01
        :ARG0 (s9x12 / 优胜者)
        :ARG1 (s9x13 / 权
            :mod (s9x4 / 豁免-01
                :ARG1 (s9x15 / 淘汰-01
                    :ARG1 s9x12
                    :aspect process
                    :place (s9x / 挑战
                        :mod (s9x2 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 须-01
        :ARG0 (s10x3 / 设计师
            :part (s10x31 / 队
                :mod (s10x32 / 每)))
        :ARG1 (s10x15 / 设计-01
            :ARG0 s10x3
            :ARG1 (s10x16 / 制服
                :ARG0-of (s10x19 / 包含-01
                    :ARG1 (s10a4 / and
                        :op1 (s10x17 / 侍应服
                            :mod (s10x21 / 男))
                        :op2 (s10x20 / 侍应服
                            :mod (s10x29 / 女))
                        :op3 (s10x18 / 球童服))
                    :aspect state)
                :unit (s10x23 / 款)
                :quant 5
                :mod (s10x24 / 工作))
            :affectee (s10x25 / 俱乐部
                :ARG1-of (s10x26 / 创办-01
                    :ARG0 (s10i2 / individual-person
                        :name (s10n / name
                            :op1 "苏珊·莎朗顿")
                        :ARG1-of (s10i3 / identity-91
                            :ARG2 (s10x22 / 演员
                                :mod (s10x30 / 知名))))
                    :aspect performance)
                :topic (s10x27 / 社交
                    :mod (s10x28 / 乒乓)))
            :aspect performance)
        :aspect state)
    :op2 (s10x2 / 采用-01
        :ARG0 (s10x12 / 挑战
            :mod (s10x13 / 本次))
        :ARG1 (s10a3 / and
            :op1 (s10x9 / 模特儿
                :mod (s10x10 / 女)
                :quant 3
                :unit (s10x11 / 名))
            :op2 (s10x6 / 模特儿
                :mod (s10x7 / 男)
                :quant 2
                :unit (s10x8 / 名)))
        :mod (s10x5 / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11h / have-91
        :ARG1 (s11x31 / 设计师
            :part (s11x32 / 每队))
        :ARG1 (s11a5 / and
            :op1 (s11x33 / 预算
                :ARG1-of (s11i2 / identity-91
                    :ARG2 (s11m2 / monetary-quantity
                        :unit (s11x34 / 美元)
                        :quant 500)
                    :aspect state))
            :op2 (s11x35 / 时间
                :ARG1-of (s11i3 / identity-91
                    :ARG2 (s11t2 / temporal-quantity
                        :unit (s11x36 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s11x37 / 完成-01
            :ARG0 s11x31
            :ARG1 (s11x38 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s11x3 / 获得-01
        :ARG0 (s11x11 / 优胜者)
        :ARG1 (s11x4 / 权
            :mod (s11x6 / 豁免-01
                :ARG1 (s11x10 / 淘汰-01
                    :ARG0 s11x11
                    :aspect process
                    :place (s11x7 / 挑战
                        :mod (s11x8 / 下一场)))
                :aspect process))
        :aspect performance)
    :op3 (s11x5 / 作为-02
        :ARG0 (s11x / 设计-01
            :ARG0 s11x11
            :mod (s11x21 / 优胜)
            :aspect performance)
        :ARG1 (s11x2 / 制服
            :mod (s11x18 / 工作)
            :possessor (s11c / company
                :name (s11n / name
                    :op1 "SPiN")))
        :aspect state
        :mod (s11x9 / 并)))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12x / 须-01
        :ARG0 (s12x18 / 设计师
            :part (s12x19 / 队
                :quant 2))
        :ARG1 (s12x17 / 设计-01
            :ARG0 s12x18
            :ARG1 (s12x20 / 礼服
                :ARG1-of (s12x21 / 用作-01
                    :ARG2 (s12x22 / 宣传-01
                        :ARG1 (s12c2 / company
                            :name (s12n3 / name
                                :op1 "Surprise")
                            :ARG1-of (s12i3 / identity-91
                                :ARG2 (s12x23 / 品牌
                                    :name (s12n / name
                                        :op1 (s12s / surprise))
                                    :topic (s12x24 / 香水)
                                    :possessor s12i2)))
                        :aspect process)
                    :aspect state)
                :unit (s12x26 / 款)
                :quant 2)
            :affectee (s12i2 / individual-person
                :name (s12n2 / name
                    :op1 "海蒂"
                    :op2 "克隆"))
            :aspect performance))
    :op2 (s12x27 / 须-01
        :ARG0 (s12x15 / 设计师
            :mod (s12x16 / 每队))
        :ARG1 (s12x2 / 设计-01
            :ARG0 s12x15
            :ARG1 (s12a3 / and
                :op1 (s12x9 / 礼服
                    :ARG1-of (s12x10 / 用作-01
                        :ARG2 (s12x11 / 拍摄-01
                            :ARG1 (s12x12 / 广告
                                :mod (s12x13 / 电视))
                            :aspect process)
                        :aspect state)
                    :quant 4
                    :unit (s12x14 / 款))
                :op2 (s12x3 / 礼服
                    :unit (s12x4 / 款)
                    :quant 2
                    :ARG1-of (s12x5 / 用作-01
                        :ARG2 (s12x6 / 出席-01
                            :ARG1 (s12x7 / 发布会
                                :topic (s12x8 / 香水))
                            :aspect process)
                        :aspect state)))
            :aspect process)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / have-91
        :ARG1 (s13x14 / 设计师
            :part (s13x15 / 每队))
        :ARG1 (s13a3 / and
            :op1 (s13x16 / 预算
                :ARG1-of (s13i2 / identity-91
                    :ARG2 (s13m / monetary-quantity
                        :unit (s13x17 / 美元)
                        :quant 1200)
                    :aspect state))
            :op2 (s13x18 / 时间
                :ARG1-of (s13i3 / identity-91
                    :ARG2 (s13t / temporal-quantity
                        :unit (s13x19 / 天)
                        :quant 1)
                    :aspect state)))
        :purpose (s13x20 / 完成-01
            :ARG0 s13x14
            :ARG1 (s13x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s13x7 / 获得-01
        :ARG0 (s13x8 / 优胜者
            :unit (s13x26 / 位)
            :quant 2)
        :ARG1 (s13x9 / 权
            :mod (s13x10 / 豁免-01
                :ARG1 (s13x11 / 淘汰-01
                    :aspect process
                    :place (s13x12 / 挑战
                        :mod (s13x13 / 下一场)))
                :aspect process))
        :aspect performance
        :mod (s13x49 / 不仅))
    :op3 (s13a2 / and
        :op1 (s13x / 穿-01
            :ARG0 (s13i4 / individual-person
                :name (s13n / name
                    :op1 "海迪"))
            :ARG1 (s13x4 / 设计-01
                :ARG0 s13x8
                :mod (s13x6 / 优胜)
                :aspect performance
                :unit (s13x27 / 款)
                :quant 2)
            :mod (s13x5 / 分别)
            :aspect performance)
        :op2 (s13x2 / 拍摄-00
            :ARG1 s13i4
            :ARG2 (s13x22 / 广告
                :mod (s13x23 / 电视))
            :aspect performance)
        :op3 (s13x3 / 出席-01
            :ARG0 s13i4
            :ARG1 (s13x24 / 发布会
                :topic (s13x25 / 香水))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14x / 须-01
    :ARG0 (s14x15 / 设计师
        :part (s14x16 / 每队))
    :ARG1 (s14x8 / 作为-01
        :ARG1 (s14a2 / and
            :op1 (s14x11 / 花)
            :op2 (s14x12 / 素材
                :material (s14x13 / 五金)))
        :ARG2 (s14x14 / 材料
            :place (s14x17 / 挑战
                :mod (s14x18 / 本次)))
        :purpose (s14x2 / 设计-01
            :ARG0 s14x15
            :ARG1 (s14x3 / 系列
                :ARG0-of (s14x4 / 包含-01
                    :ARG1 (s14x5 / 设计
                        :quant 6
                        :unit (s14x6 / 款))
                    :aspect state)
                :quant 1
                :unit (s14x7 / 个))
            :aspect performance)
        :aspect state))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15x14 / 设计师
            :part (s15x15 / 每队))
        :ARG1 (s15a3 / and
            :op1 (s15x16 / 预算
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15m / monetary-quantity
                        :unit (s15x17 / 美元)
                        :quant 2500)
                    :aspect state))
            :op2 (s15x18 / 时间
                :ARG1-of (s15i3 / identity-91
                    :ARG2 (s15t / temporal-quantity
                        :unit (s15x19 / 天)
                        :quant 2)
                    :aspect state)))
        :purpose (s15x20 / 完成-01
            :ARG0 s15x14
            :ARG1 (s15x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s15x7 / 获得-01
        :ARG0 (s15x8 / 优胜者)
        :ARG1 (s15x9 / 权
            :mod (s15x10 / 豁免-01
                :ARG1 (s15x11 / 淘汰-01
                    :ARG1 s15x8
                    :aspect process
                    :place (s15x12 / 挑战
                        :mod (s15x13 / 下一场)))
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16c / consecutive
    :op1 (s16x2 / 选择-01
        :ARG0 (s16x3 / 设计师
            :part (s16o2 / organization
                :name (s16n4 / name
                    :op1 "梦之队")))
        :ARG1 (s16x4 / 队员
            :quant 2
            :unit (s16x5 / 名)
            :part-of (s16o3 / organization
                :name (s16n5 / name
                    :op1 "保持真我队"))
            :ARG0-of (s16x6 / 加入-01
                :ARG1 s16o2
                :aspect performance))
        :place (s16x7 / 挑战
            :mod (s16x8 / 本次))
        :aspect performance
        :reason (s16h / have-mod-91
            :ARG0 (s16x10 / 人数
                :part (s16x11 / 队
                    :quant 2))
            :ARG2 (s16x12 / 不均)))
    :op2 (s16x / 选择-01
        :ARG0 s16o2
        :ARG1 (s16a / and
            :op1 (s16i2 / individual-person
                :name (s16n2 / name
                    :op1 "Layana"))
            :op2 (s16i3 / individual-person
                :name (s16n / name
                    :op1 "Stanley")))
        :aspect performance
        :mod (s16x9 / 结果)))

# ::snt 17
# sentence level graph:
(s17c / consecutive
    :op1 (s17x4 / 选择-01
        :ARG0 (s17o / organization
            :name (s17n2 / name
                :op1 "保持真我队"))
        :ARG1 (s17x5 / 队员
            :unit (s17x6 / 名)
            :quant 1
            :part (s17o2 / organization
                :name (s17n3 / name
                    :op1 "梦之队"))
            :ARG0-of (s17x3 / 加入-01
                :ARG1 s17o))
        :aspect performance
        :mod (s17x7 / 同样))
    :ARG2 (s17x / 选择-01
        :ARG0 s17o
        :ARG1 (s17i2 / individaul-person
            :name (s17n / name
                :op1 "Michelle"))
        :aspect performance
        :mod (s17x2 / 结果)))

# ::snt 18
# sentence level graph:
(s18x / 须-01
    :ARG0 (s18x8 / 设计师
        :part (s18x9 / 每队))
    :ARG1 (s18x7 / 作为-01
        :ARG1 (s18x10 / 胶带)
        :ARG2 (s18x11 / 材料
            :place (s18x12 / 挑战
                :mod (s18x13 / 本次)))
        :purpose (s18x2 / 设计-01
            :ARG0 s18x8
            :ARG1 (s18x3 / 礼裙
                :quant 1
                :unit (s18x4 / 款)
                :topic (s18x5 / 晚会
                    :mod (s18x6 / 毕业)))
            :aspect performance)
        :aspect state)
    :temporal (s18x21 / 后
        :op1 (s18x18 / 选择-01
            :ARG0 (s18x15 / 设计师
                :mod (s18x16 / 剩下)
                :mod (s18x17 / 十强))
            :ARG1 (s18x19 / 拍档
                :mod s18x15)
            :mod (s18x14 / 重新)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19h / have-91
        :ARG1 (s19x14 / 设计师)
        :ARG2 (s19x15 / 时间
            :ARG0-of (s19x16 / 不足-01
                :ARG2 (s19t / temporal-quantity
                    :unit (s19x17 / 天)
                    :quant 1)
                :aspect state))
        :purpose (s19x20 / 完成-01
            :ARG1 (s19x21 / 作品)
            :aspect performance)
        :aspect state
        :place (s19x18 / 挑战
            :mod (s19x19 / 本次)))
    :op2 (s19x / 前往-01
        :ARG0 s19x14
        :ARG1 (s19x7 / 晚会
            :topic (s19x8 / 毕业)
            :place (s19x9 / 学校
                :mod (s19x10 / 某)))
        :purpose (s19x3 / 展示-01
            :ARG1 (s19x2 / 设计-01
                :ARG0 s19x14)
            :ARG2 (s19x4 / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19x5 / 投选-00
        :ARG0 s19x4
        :ARG1 (s19x6 / 设计-01
            :ARG0 s19x14
            :ARG1-of (s19x11 / 心爱-01
                :ARG0 s19x4))
        :aspect performance
        :manner (s19x12 / 投票-01
            :ARG0 s19x4)))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20x / 获得-01
        :ARG0 (s20x7 / 优胜者
            :place (s20x8 / 挑战
                :mod (s20x9 / 本次)))
        :ARG1 (s20x2 / 权
            :mod (s20x3 / 豁免-01
                :ARG1 (s20x6 / 淘汰-01
                    :aspect process)
                :ARG2 (s20x4 / 挑战
                    :mod (s20x5 / 下一场)
                    :ord (s20o / ordinal-entity
                        :quant 1
                        :unit (s20x10 / 个)
                        :range (s20x11 / 本季)
                        :mod (s20x12 / 最后)))
                :aspect process))
        :aspect state
        :modal-strength full-affirmative))

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 须-01
        :ARG0 (s21x3 / 设计师)
        :ARG1 (s21i2 / implicit-predicate
            :ARG0 (s21x4 / 人
                :quant 2)
            :ARG2 (s21x5 / 队
                :quant 1)
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 须-01
        :ARG1 (s21a2 / and
            :op1 (s21x23 / 为-01
                :ARG0 (s21m / museum
                    :name (s21n2 / name
                        :op1 "所罗门·R·古根汉美术馆"))
                :ARG1 (s21x24 / 灵感)
                :aspect state)
            :op2 (s21x18 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x19 / 软件
                    :ARG1-of (s21x20 / 提供-01
                        :ARG0 (s21c / company
                            :name (s21n / name
                                :op1 "惠普公司"))
                        :aspect performance)
                    :topic (s21x21 / 设计-01
                        :ARG1 (s21x22 / 布料)
                        :aspect process))
                :purpose (s21x15 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21x28 / 布料
                        :mod (s21x29 / 花纹))
                    :aspect performance)
                :aspect performance)
            :op3 (s21x7 / 运用-01
                :ARG0 s21x3
                :ARG1 (s21x8 / 布料
                    :ARG1-of (s21i3 / implicit-predicate
                        :ARG0 s21x3
                        :aspect performance))
                :purpose (s21x6 / 设计-01
                    :ARG0 s21x3
                    :ARG1 (s21a4 / and
                        :op1 (s21x10 / 时装
                            :mod (s21x11 / 前卫派)
                            :quant 1
                            :unit (s21x12 / 款))
                        :op2 (s21x13 / 成衣
                            :quant 1
                            :unit (s21x14 / 款)))
                    :aspect performance)
                :aspect performance))))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22h / have-91
        :ARG1 (s22x27 / 设计师
            :part (s22x28 / 每队))
        :ARG2 (s22x8 / 预算
            :ARG1-of (s22i2 / identity-91
                :ARG2 (s22m / monetary-quantity
                    :quant 200
                    :unit (s22x9 / 美元))
                :aspect state))
        :aspect state
        :purpose (s22x4 / 购买-01
            :ARG0 s22x27
            :ARG1 (s22x6 / 布料
                :mod (s22x7 / 其他))
            :aspect performance))
    :op2 (s22h2 / have-91
        :ARG1 s22x27
        :ARG2 (s22x / 时间
            :ARG1-of (s22i3 / identity-91
                :ARG2 (s22t2 / temporal-quantity
                    :quant 2
                    :unit (s22x5 / 天))
                :aspect state))
        :purpose (s22x2 / 完成-01
            :ARG0 s22x27
            :ARG1 (s22x3 / 作品)
            :aspect performance)
        :aspect state))

# ::snt 23
# sentence level graph:
(s23x / 获得-01
    :ARG0 (s23x2 / 优胜者)
    :ARG1 (s23a / and
        :op1 (s23x3 / 计算机
            :mod (s23x5 / 笔记本)
            :quant 1
            :unit (s23x6 / 部))
        :op2 (s23m / monetary-quantity
            :value 10000
            :unit (s23x4 / 美元)
            :ARG1-of (s23x7 / 提供-01
                :ARG0 (s23c / company
                    :name (s23n / name
                        :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24x / 告知-01
    :ARG1 (s24a / and
        :op1 (s24x5 / 进行-04
            :ARG0 (s24x10 / 挑战
                :quant (s24x11 / 所有))
            :ARG1-of (s24h / have-manner-91
                :ARG2 (s24x12 / 队制)
                :polarity -
                :aspect state)
            :range (s24x7 / 起
                :op1 (s24x8 / 挑战
                    :mod (s24x9 / 本次)))
            :aspect performance)
        :op2 (s24x6 / 协助-02
            :ARG0 (s24x13 / 助手
                :topic (s24x14 / 缝纫))
            :ARG1 (s24x15 / 设计师)
            :ARG2 (s24x16 / 完成-01
                :ARG1 (s24x17 / 作品)
                :aspect performance)
            :place (s24x18 / 挑战
                :mod (s24x19 / 其后))
            :ARG1-of (s24h2 / have-reason-91
                :ARG2 (s24i3 / identity-91
                    :ARG1 (s24x20 / 本季)
                    :ARG2 (s24x21 / 赛季
                        :manner (s24x22 / 团体)))
                :aspect state)
            :aspect performance)
        :op3 (s24i2 / identity-91
            :ARG1 s24x13
            :ARG2 (s24x23 / 设计师
                :ARG1 (s24x24 / 淘汰-01
                    :temporal (s24x25 / 早前)
                    :aspect performance))
            :aspect state
            :mod (s24x26 / 却)))
    :ARG2 (s24x2 / 设计师
        :mod (s24x3 / 五强)
        :ARG0-of (s24x4 / 剩下-01
            :aspect state))
    :aspect performance)

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25x / 设计-01
        :ARG0 (s25x13 / 设计师)
        :ARG1 (s25x2 / 时装
            :unit (s25x5 / 套)
            :quant 1
            :mod (s25x11 / 封面
                :part (s25x12 / 杂志)))
        :affectee (s25p / publication
            :name (s25n / name
                :op1 "美丽佳人"))
        :place (s25x3 / 挑战
            :mod (s25x4 / 本次))
        :aspect performance)
    :op2 (s25h / have-91
        :ARG1 (s25x10 / 设计师
            :mod (s25x14 / 每位))
        :ARG2 (s25a2 / and
            :op1 (s25x8 / 预算
                :mod (s25m / monetary-quantity
                    :unit (s25x9 / 美元)
                    :quant 250))
            :op2 (s25x6 / 时间
                :mod (s25t / temporal-quantity
                    :unit (s25x7 / 天)
                    :quant 1)))
        :aspect state
        :purpose (s25x15 / 完成-01
            :ARG0 s25x10
            :ARG1 (s25x16 / 作品)
            :aspect performance)))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 穿-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26x2 / 设计
            :mod (s26x3 / 优胜))
        :aspect performance)
    :op2 (s26x4 / 刊载-01
        :ARG0 (s26x5 / 封面
            :part (s26m / magazine
                :name (s26n2 / name
                    :op1 "美丽佳人"
                    :op2 "美国版")
                :time (s26d / date-entity
                    :year 2013
                    :month 5)))
        :ARG1 s26x
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27x / 须-01
    :ARG0 (s27x14 / 设计师)
    :ARG1 (s27x7 / 前往-01
        :ARG0 s27x14
        :ARG1 (s27x9 / 时尚之都
            :place (s27c / continent
                :name (s27n / name
                    :op1 "欧洲"))
            :ARG1-of (s27i2 / include-91
                :ARG2 (s27a2 / and
                    :op1 (s27c2 / city
                        :name (s27n2 / name
                            :op1 "伦敦"))
                    :op2 (s27c3 / city
                        :name (s27n3 / name
                            :op1 "巴黎"))
                    :op3 (s27c4 / city
                        :name (s27n4 / name
                            :op1 "柏林"))
                    :op4 (s27c5 / city
                        :name (s27n5 / name
                            :op1 "巴塞罗那")))))
        :companion (s27x10 / 助手
            :topic (s27x11 / 缝纫)
            :ARG1-of (s27i3 / implicit-predicate
                :ARG0 s27x14))
        :purpose (s27a3 / and
            :op1 (s27x8 / 汲取-01
                :ARG0 s27x14
                :ARG1 (s27x12 / 灵感)
                :aspect performance)
            :op2 (s27x2 / 设计-01
                :ARG0 s27x14
                :ARG1 (s27x3 / 时装
                    :manner (s27x4 / 定制)
                    :quant 1
                    :unit (s27x6 / 款)
                    :mod (s27x5 / 高级))
                :aspect performance))
        :aspect performance))

# ::snt 28
# sentence level graph:
(s28i2 / identity-91
    :ARG1 (s28x / 挑战
        :mod (s28x4 / 本次))
    :ARG2 (s28x3 / 生死战
        :ARG1-of (s28i3 / identity-91
            :ARG2 (s28a / and
                :op1 (s28x5 / 运用-01
                    :ARG0 (s28i4 / individual-person
                        :name (s28n / name
                            :op1 "Michelle")
                        :ARG1-of (s28x7 / 淘汰-01
                            :mod (s28x8 / 险)
                            :aspect performance))
                    :ARG1 (s28x9 / 机会
                        :ord (s28o / ordinal-entity
                            :value 2
                            :unit (s28x10 / 次))
                        :ARG1-of (s28x11 / 给予-01
                            :ARG0 (s28x12 / 评审
                                :refer-number plural)
                            :ARG2 s28i4))
                    :aspect performance)
                :op2 (s28x6 / 须-01
                    :ARG0 s28i4
                    :ARG1 (s28x13 / 留-01
                        :ARG0 s28i4
                        :ARG1 (s28c / city
                            :name (s28n2 / name
                                :op1 "纽约市"))
                        :mod (s28x14 / 却)
                        :purpose (s28x15 / 找寻-01
                            :ARG0 s28i4
                            :ARG1 (s28x16 / 灵感)
                            :aspect performance)
                        :aspect state)
                    :aspect state))
            :aspect state))
    :mod (s28x2 / 同样))

# ::snt 29
# sentence level graph:
(s29h / have-91
    :ARG0 (s29x8 / 设计师
        :mod (s29x9 / 每位))
    :ARG1 (s29a / and
        :op1 (s29x3 / 预算
            :ARG1-of (s29i2 / identity-91
                :ARG2 (s29m / monetary-quantity
                    :quant 1000
                    :unit (s29x4 / 美元))
                :aspect state))
        :op2 (s29x5 / 时间
            :ARG1-of (s29i3 / identity-91
                :ARG2 (s29t / temporal-quantity
                    :quant 2
                    :unit (s29x6 / 天))
                :aspect state)))
    :purpose (s29x / 完成-01
        :ARG0 s29x8
        :ARG1 (s29x7 / 作品)
        :aspect performance)
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30i2 / identity-91
        :ARG1 (s30x2 / 挑战
            :mod (s30x3 / 本次))
        :ARG2 (s30x / 挑战
            :ord (s30o / ordinal-entity
                :range (s30x11 / 本季)
                :value 1
                :mod (s30x12 / 最后)
                :unit (s30x13 / 场)))
        :mod (s30x14 / 同样)
        :aspect state)
    :op2 (s30x4 / 选出-01
        :ARG0 (s30x10 / 评审
            :refer-number plural)
        :ARG1 (s30x5 / 设计师
            :ARG1 (s30x6 / 晋身-00
                :ARG1 (s30x7 / 时装周)
                :aspect performance))
        :place (s30x8 / 挑战
            :mod (s30x9 / 本次))
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31x30 / 须-01
        :ARG0 (s31x2 / 设计师
            :mod (s31x3 / 四强)
            :ARG0-of (s31x4 / 剩下-01
                :aspect state))
        :ARG1 (s31x5 / 运用-01
            :ARG0 s31x2
            :ARG1 (s31x6 / 预算
                :ARG1-of (s31i2 / identity-91
                    :ARG2 (s31m / monetary-quantity
                        :unit (s31x8 / 美元)
                        :quant 10000)
                    :aspect state))
            :purpose (s31x / 设计-01
                :ARG0 s31x2
                :ARG1 (s31x13 / 系列
                    :ARG0-of (s31x14 / 包含-01
                        :ARG1 (s31x31 / 设计
                            :unit (s31x32 / 款)
                            :quant 12)
                        :aspect state)
                    :unit (s31x33 / 个)
                    :quant 1
                    :topic (s31x34 / 秋装))
                :aspect performance
                :range (s31x7 / 内
                    :op1 (s31t2 / temporal-quantity
                        :quant 4
                        :unit (s31x9 / 月))))
            :aspect performance))
    :op2 (s31x10 / 拜访-01
        :ARG0 (s31i3 / individual-person
            :name (s31n / name
                :op1 "提姆·冈恩"))
        :ARG1 s31x2
        :aspect performance
        :manner (s31x12 / 亲自)
        :temporal (s31x11 / 期间
            :op1 (s31x15 / 工作-01
                :ARG0 s31x2)))
    :op3 (s31x16 / 指导-01
        :ARG0 s31i3
        :ARG1 s31x2
        :temporal s31x11
        :manner s31x12
        :aspect performance)
    :op4 (s31x19 / 协助-02
        :ARG0 (s31x26 / 助手
            :topic (s31x27 / 缝纫))
        :ARG1 s31x2
        :ARG2 (s31x20 / 完成-01
            :ARG1 (s31x22 / 设计)
            :aspect performance)
        :temporal (s31x17 / 后
            :op1 (s31x18 / 回到-01
                :ARG0 s31x2
                :ARG1 (s31c / city
                    :name (s31n2 / name
                        :op1 "纽约"))
                :aspect performance))
        :aspect performance))

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 须-01
        :ARG0 (s32x16 / 设计师
            :mod (s32x17 / 四强))
        :ARG2 (s32x9 / 展示-00
            :ARG0 s32x16
            :ARG1 (s32x2 / 设计-01
                :ARG0 s32x16
                :quant 3
                :unit (s32x11 / 款)
                :ARG1-of (s32i2 / include-91
                    :ARG2 (s32x3 / 系列
                        :possessor s32x16)
                    :aspect state)
                :aspect performance)
            :ARG2 (s32x19 / 评审
                :refer-number plural)
            :aspect performance)
        :temporal (s32x18 / 后
            :op1 (s32x15 / 回到-01
                :ARG0 s32x16
                :ARG1 (s32c / city
                    :name (s32n / name
                        :op1 "纽约"))
                :aspect performance))
        :ARG1-of (s32h / have-reason-91
            :ARG2 (s32x10 / 晋身-00
                :ARG0 (s32x12 / 人
                    :quant 3
                    :mod (s32x14 / 只有))
                :ARG1 (s32x13 / 时装周)
                :aspect performance)
            :aspect state))
    :op2 (s32x5 / 选出-01
        :ARG0 (s32x4 / 评审)
        :ARG1 (s32x6 / 设计师
            :ARG0-of (s32x7 / 晋身-00
                :ARG1 (s32x8 / 时装周)
                :aspect performance))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 须-01
    :ARG0 (s33x24 / 设计师
        :mod (s33x25 / 三强))
    :ARG1 (s33a3 / and
        :op1 (s33x9 / 运用-01
            :ARG0 s33x24
            :ARG1 (s33x10 / 时间
                :mod (s33x11 / 剩下))
            :purpose (s33x4 / 完成-01
                :ARG0 s33x24
                :ARG1 (s33x8 / 工作
                    :ARG1-of (s33i2 / include-91
                        :ARG2 (s33a / and
                            :op1 (s33x17 / 试-01
                                :ARG0 (s33x18 / 模特儿)
                                :ARG1 (s33x22 / 衣)
                                :aspect performance)
                            :op2 (s33x12 / 讨论-01
                                :ARG0 s33x24
                                :ARG1 (s33x14 / 设计-01
                                    :topic (s33x16 / 发型)
                                    :topic (s33x15 / 化妆)
                                    :aspect performance)
                                :companion (s33x13 / 造型师)
                                :aspect performance))
                        :aspect state)
                    :ARG1-of (s33i3 / identity-91
                        :ARG2 (s33x7 / 准备-01
                            :ARG0 s33x24
                            :ARG1 (s33x19 / 系列
                                :part-of (s33x20 / 时装周
                                    :mod (s33x21 / 最后)))
                            :aspect performance)
                        :aspect state))
                :aspect performance)
            :aspect performance)
        :op2 (s33x2 / 展示-01
            :ARG0 s33x24
            :ARG1 (s33x3 / 系列
                :topic (s33x5 / 时装)
                :possessor s33x24)
            :place (s33x6 / 时装周)
            :temporal (s33x23 / 最后)
            :aspect performance))
    :aspect state)

# ::snt 34
# sentence level graph:
(s34x / 选出-01
    :ARG0 (s34x11 / 评审
        :refer-number plural)
    :ARG1 (s34x3 / 冠军
        :mod (s34x4 / 本季))
    :aspect performance
    :purpose-of (s34x2 / 点出-01
        :ARG0 s34x11
        :ARG1 (s34a2 / and
            :op1 (s34x6 / 优点)
            :op2 (s34x7 / 缺点)
            :part (s34x8 / 系列
                :mod (s34x9 / 其)))
        :aspect performance)
    :temporal (s34x5 / 最后))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35i2 / identity-91
        :ARG1 (s35x2 / 本集)
        :ARG2 (s35x / 回顾-01
            :ARG1 (s35i3 / implicit-argument
                :ord (s35o2 / ordinal-entity
                    :value 11
                    :unit (s35x11 / 季)))
            :aspect performance)
        :aspect state)
    :op2 (s35x3 / 回顾-01
        :ARG0 (s35x6 / 设计师
            :quant (s35x7 / 所有)
            :part s35i3)
        :ARG1 (s35x4 / 往事
            :mod (s35x5 / 本季))
        :manner (s35x12 / 一同)
        :companion (s35x8 / 编辑
            :topic (s35x9 / 时尚)
            :ARG3-of (s35h / have-org-role-91
                :ARG2 (s35m / magazine
                    :name (s35n / name
                        :op1 "美丽佳人")))
            :mod (s35x10 / 高级))
        :aspect performance))

# document level relations:
(d / document
    :temporal ((s1d :overlap s1x)
        (document-creation-time :overlap s1i2)
        (document-creation-time :before s2x)
        (s2x :overlap s2i2)
        (s2i2 :overlap s2x6)
        (document-creation-time :before s3i2)
        (s3i2 :overlap s3x23)
        (s3x23 :overlap s3x15)
        (s3x15 :overlap s3i7)
        (document-creation-time :before s4x)
        (document-creation-time :before s5x)
        (s5x :overlap s5x4)
        (s5x :overlap s5x13)
        (s5x :overlap s5x14)
        (s5x :overlap s5x20)
        (s5x :overlap s5x27)
        (s5x27 :overlap s5x22)
        (s5x22 :before s5x24)
        (document-creation-time :before s6x)
        (s6x :overlap s6x2)
        (s6x :overlap s6x8)
        (document-creation-time :before s7x)
        (s7x :overlap s7x2)
        (s7x2 :before s7x3)
        (document-creation-time :before s8x)
        (s8x :overlap s8x8)
        (s8x8 :overlap s8x2)
        (s8x2 :overlap s8x6)
        (s8x6 :overlap s8x10)
        (document-creation-time :before s9h)
        (s9h :overlap s9x18)
        (s9h :after s9x11)
        (s9x11 :overlap s9x4)
        (s9x4 :overlap s9x15)
        (document-creation-time :before s10x)
        (s10x :overlap s10x15)
        (s10x15 :overlap s10x19)
        (s10x15 :before s10x26)
        (s10x :overlap s10x2)
        (document-creation-time :before s11h)
        (s11h :overlap s11x37)
        (s11h :after s11x3)
        (s11x3 :overlap s11x6)
        (s11x6 :overlap s11x10)
        (s11x3 :overlap s11x5)
        (s11x5 :before s11x)
        (document-creation-time :before s12x)
        (s12x :overlap s12x17)
        (s12x17 :overlap s12x21)
        (s12x21 :overlap s12x22)
        (s12x :overlap s12x27)
        (s12x27 :overlap s12x2)
        (s12x10 :overlap s12x11)
        (s12x2 :overlap s12x6)
        (s12x2 :after s12x5)
        (s12x2 :after s12x5)
        (document-creation-time :before s13h)
        (s13h :overlap s13x20)
        (s13h :after s13x7)
        (s13x7 :overlap s13x10)
        (s13x10 :overlap s13x11)
        (s13x7 :after s13x)
        (s13x :before s13x4)
        (s13x :overlap s13x2)
        (s13x :overlap s13x3)
        (s14x8 :overlap s14x2)
        (document-creation-time :before s15h)
        (s15h :overlap s15x20)
        (s15h :after s15x7)
        (s15x7 :overlap s15x10)
        (s15x10 :overlap s15x11)
        (document-creation-time :before s16x2)
        (s16x2 :overlap s16x6)
        (s16x2 :overlap s16x)
        (document-creation-time :before s17x4)
        (s17x4 :overlap s17x3)
        (s17x4 :overlap s17x)
        (document-creation-time :before s18x)
        (s18x :overlap s18x7)
        (s18x7 :overlap s18x2)
        (s18x2 :before s18x18)
        (document-creation-time :before s19h)
        (s19h :overlap s19x16)
        (s19h :overlap s19x20)
        (s19x20 :after s19x)
        (s19x :overlap s19x3)
        (s19x3 :before s19x2)
        (s19x :after s19x5)
        (s19x5 :before s19x6)
        (s19x5 :overlap s19x11)
        (s19x5 :overlap s19x12)
        (document-creation-time :before s20x)
        (document-creation-time :overlap s21x)
        (s21x :overlap s21i2)
        (s21x :overlap s21x2)
        (s21x2 :overlap s21x23)
        (s21x2 :overlap s21x18)
        (s21x18 :overlap s21x20)
        (s21x18 :overlap s21x15)
        (s21x2 :overlap s21x7)
        (s21x7 :overlap s21i3)
        (s21x7 :overlap s21x6)
        (document-creation-time :before s22h)
        (s22h :overlap s22x4)
        (s22h :overlap s22h2)
        (s22h2 :overlap s22x2)
        (s22x2 :after s23x)
        (s23x :overlap s23x7)
        (document-creation-time :before s24x)
        (s24x :after s24x5)
        (s24x :after s24x6)
        (s24x6 :overlap s24x16)
        (s24x :after s24i2)
        (s24i2 :before s24x24)
        (s24x :overlap s24x4)
        (document-creation-time :before s25x)
        (s25x :overlap s25h)
        (s25h :overlap s25x15)
        (document-creation-time :before s26x)
        (s26x :overlap s26x4)
        (document-creation-time :before s27x)
        (s27x :overlap s27x7)
        (s27x7 :overlap s27i2)
        (s27x7 :overlap s27x8)
        (s27x7 :overlap s27x2)
        (document-creation-time :before s28i2)
        (s28i2 :overlap s28x5)
        (s28x5 :before s28x7)
        (s28x7 :overlap s28x11)
        (s28x5 :overlap s28x6)
        (s28x6 :overlap s28x13)
        (s28x13 :overlap s28x15)
        (document-creation-time :before s29h)
        (s29h :overlap s29x)
        (document-creation-time :before s30i2)
        (s30i2 :overlap s30x4)
        (s30x4 :overlap s30x6)
        (document-creation-time :before s31x30)
        (s31x30 :overlap s31x4)
        (s31x30 :overlap s31x5)
        (s31x5 :overlap s31x)
        (s31x :overlap s31x14)
        (s31x30 :overlap s31x10)
        (s31x10 :overlap s31x15)
        (s31x10 :overlap s31x16)
        (s31x16 :overlap s31x19)
        (s31x19 :overlap s31x20)
        (s31x19 :before s31x18)
        (document-creation-time :before s32x)
        (s32x :overlap s32x9)
        (s32x9 :before s32x2)
        (s32x9 :overlap s32i2)
        (s32x9 :before s32x15)
        (s32x :overlap s32x5)
        (s32x :after s32x5)
        (s32x5 :overlap s32x7)
        (document-creation-time :before s33x)
        (s33x :overlap s33x9)
        (s33x9 :overlap s33x4)
        (s33x4 :overlap s33i2)
        (s33i2 :overlap s33x17)
        (s33x17 :overlap s33x12)
        (s33x12 :overlap s33x14)
        (s33i2 :overlap s33i3)
        (s33i3 :overlap s33x7)
        (s33x9 :after s33x2)
        (document-creation-time :before s34x)
        (s34x :overlap s34x2)
        (document-creation-time :before s35i2)
        (s35i2 :overlap s35x)
        (s35x :overlap s35x3))
    :modal ((root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x6)
        (root :modal author)
        (author :full-affirmative s3i2)
        (author :full-affirmative s3x23)
        (author :full-affirmative s3i6)
        (author :full-affirmative s3x15)
        (author :full-affirmative s3x14)
        (author :full-affirmative s3i7)
        (root :modal author)
        (author :full-affirmative s4x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x13)
        (author :full-affirmative s5x14)
        (author :full-affirmative s5x20)
        (author :full-affirmative s5i2)
        (author :neutral-affirmative s5x)
        (author :full-affirmative s5x24)
        (author :full-affirmative s5x22)
        (author :full-affirmative s5i3)
        (author :neutral-affirmative s5x27)
        (root :modal author)
        (author :full-affirmative s6x10)
        (author :full-affirmative s6x2)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x2)
        (author :full-affirmative s7x3)
        (root :modal author)
        (author :full-affirmative s8x8)
        (author :full-affirmative s8x10)
        (author :full-affirmative s8x6)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (s9x14 :full-affirmative s9x4)
        (s9x4 :unspecified s9x15)
        (author :full-affirmative s9x14)
        (author :full-affirmative s9x14)
        (root :modal author)
        (author :full-affirmative s10x19)
        (author :full-affirmative s10x26)
        (author :full-affirmative s10x15)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x2)
        (root :modal author)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (s11x31 :full-affirmative s11x6)
        (s11x6 :unspecified s11x10)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (author :full-affirmative s11x31)
        (root :modal author)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x)
        (s12x :unspecified s12x17)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (author :full-affirmative s12x18)
        (s12x18 :full-affirmative s12x27)
        (s12x27 :unspecified s12x2)
        (author :full-affirmative s12x18)
        (root :modal author)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (s13x14 :full-affirmative s13x10)
        (s13x10 :unspecified s13x11)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (author :full-affirmative s13x14)
        (root :modal author)
        (author :full-affirmative s14x15)
        (s14x15 :full-affirmative s14x)
        (s14x :unspecified s14x2)
        (author :full-affirmative s14x15)
        (root :modal author)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (author :full-affirmative s15x14)
        (s15x14 :full-affirmative s15x10)
        (s15x10 :unspecified s15x11)
        (s15x14 :full-affirmative s15x7)
        (s15x7 :unspecified s15x10)
        (author :full-affirmative s15x14)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :neutral-affirmative s16x2)
        (author :full-affirmative s16x)
        (root :modal author)
        (author :neutral-affirmative s17x4)
        (author :full-affirmative s17x)
        (root :modal author)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x2)
        (s18x8 :full-affirmative s18x)
        (s18x :unspecified s18x7)
        (author :full-affirmative s18x8)
        (root :modal author)
        (author :full-affirmative s19x16)
        (author :full-affirmative s19x20)
        (author :full-affirmative s19h)
        (author :full-affirmative s19x3)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x5)
        (root :modal author)
        (s21x3 :full-affirmative s21x)
        (s21x :unspecified s21i2)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x23)
        (author :full-affirmative s21x3)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x15)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x18)
        (author :full-affirmative s21x3)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x6)
        (s21x3 :full-affirmative s21x2)
        (s21x2 :unspecified s21x7)
        (root :modal author)
        (author :full-affirmative s22i2)
        (author :full-affirmative s22h)
        (author :full-affirmative s22x4)
        (author :full-affirmative s22i3)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22h2)
        (root :modal author)
        (author :full-affirmative s23x7)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x5)
        (author :full-affirmative s24x16)
        (author :full-affirmative s24h2)
        (author :full-affirmative s24x6)
        (author :full-affirmative s24x24)
        (author :full-affirmative s24i2)
        (author :full-affirmative s24x4)
        (author :full-affirmative s24x)
        (root :modal author)
        (author :full-affirmative s25x)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x15)
        (root :modal author)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x4)
        (root :modal author)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x8)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x2)
        (s27x14 :full-affirmative s27x)
        (s27x :unspecified s27x7)
        (root :modal author)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x15)
        (s28i4 :full-affirmative s28x6)
        (s28x6 :unspecified s28x13)
        (author :full-affirmative s28i4)
        (author :full-affirmative s28i4)
        (author :full-negative s28i4)
        (root :modal author)
        (author :full-affirmative s29i2)
        (author :full-affirmative s29i3)
        (author :full-affirmative s29h)
        (root :modal author)
        (author :full-affirmative s30i2)
        (author :neutral-affirmative s30x6)
        (author :full-affirmative s30x4)
        (root :modal author)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x)
        (s31x2 :full-affirmative s31x30)
        (s31x30 :unspecified s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (s32x16 :full-affirmative s32x)
        (s32x :unspecified s32x9)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :full-affirmative s32x16)
        (author :partial-affirmative s32x16)
        (author :full-affirmative s32x16)
        (root :modal author)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x17)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x14)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x12)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (author :full-affirmative s33x24)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x4)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x9)
        (s33x24 :full-affirmative s33x)
        (s33x :unspecified s33x2)
        (author :full-affirmative s33x24)
        (root :modal author)
        (author :full-affirmative s34x)
        (author :full-affirmative s34x2)
        (root :modal author)
        (author :full-affirmative s35x)
        (author :full-affirmative s35i2)
        (author :full-affirmative s35x3))
    :coref ((s1s :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4x3)
        (s5x2 :same-entity s6x11)
        (s5m3 :same-entity s6m2)
        (s5c2 :same-entity s6c)
        (s4x3 :same-entity s7x6)
        (s4x2 :same-entity s7x13)
        (s7c :same-entity s8c)
        (s7x13 :same-entity s8x15)
        (s9x14 :same-entity s10x3)
        (s11x31 :same-entity s12x18)
        (s12x18 :same-entity s12x15)
        (s3i4 :same-entity s12i2)
        (s12x15 :same-entity s13x14)
        (s12i2 :same-entity s13i4)
        (s13x14 :same-entity s14x15)
        (s14x15 :same-entity s15x14)
        (s7x5 :same-entity s16x11)
        (s16o3 :same-entity s17o)
        (s16o2 :same-entity s17o2)
        (s18x8 :same-entity s19x14)
        (s7x6 :same-entity s20x11)
        (s21x3 :same-entity s22x27)
        (s21c :same-entity s23c)
        (s24x2 :same-entity s25x13)
        (s3m :same-entity s25p)
        (s25p :same-entity s26m)
        (s25x13 :same-entity s27x14)
        (s24x13 :same-entity s27x10)
        (s17i2 :same-entity s28i4)
        (s8c :same-entity s28c)
        (s27x14 :same-entity s29x8)
        (s1s :same-entity s30x13)
        (s24x20 :same-entity s30x11)
        (s28x12 :same-entity s30x10)
        (s3i8 :same-entity s31i3)
        (s28c :same-entity s31c)
        (s31x2 :same-entity s32x16)
        (s30x10 :same-entity s32x4)
        (s31c :same-entity s32c)
        (s32x12 :same-entity s33x24)
        (s32x4 :same-entity s34x11)
        (s33x3 :same-entity s34x8)
        (s1s :same-entity s35i3)
        (s4x2 :same-entity s35x6)
        (s26m :same-entity s35m)))

### Differences between run 1 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 竞赛-01 :aspect performance; 节目 :quant 1; 节目 :unit 个; 个; 设计-01 :aspect performance
  you have, the gold does not: 竞赛-01 :aspect activity; 设计-01 :aspect activity; 首播-01 :ARG0 节目
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: 各季 :temporal 以往; 挑战赛 :quant 所有; 形式 :mod 队制; 进行-04 :mod 都; 都
  you have, the gold does not: 各季 :mod 以往; identity-91 :aspect state; 挑战赛 :mod 所有; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 队制; identity-91 :aspect state
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 总监 :mod 专栏; 专栏 :mod 时尚; have-org-role-91 :ARG3 总监; have-org-role-91; have-org-role-91 :ARG2 magazine; 担任-01 :aspect performance; 取代-01 :ARG0 设计师; 取代-01 :ARG1 person; person; person :name name; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审; 评审 ... (10 more)
  you have, the gold does not: 总监 :topic 专栏; 专栏 :topic 时尚; have-org-role-92 :ARG3 总监; have-org-role-92; have-org-role-92 :ARG2 magazine; have-org-role-92 :aspect state; 担任-01 :aspect state; 取代-01 :ARG1 individual-person; 取代-01 :ARG2 设计师; 取代-01 :place 位置; 评审 :part 位置; 取代-01 :temporal 起; 起; 起 :op1 本季 ... (5 more)
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: 专访-01 :mod 内页; 内页 :part 杂志; 50000; 100000; identity-91 :ARG1 销售-01; 销售-01 :aspect performance
  you have, the gold does not: 专访-01 :place 内页; 内页 :mod 杂志; identity-91 :ARG2 销售-01; 销售-01 :ARG0 设计师; 销售-01 :aspect process
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 刊登-01 :ARG0 magazine; 25000
  you have, the gold does not: 刊登-01 :ARG1 magazine; identity-91 :aspect state
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 并; 分-01 :aspect performance
  you have, the gold does not: 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state; 告知-01 :ARG2 设计师; and :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :temporal 事先; 分为-01 :aspect performance
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance; 设计-01 :aspect performance
  you have, the gold does not: 风格 :mod 设计; 设计; 风格 :possessor 设计师; 设计-01 :aspect process; 须-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; 完成-01 :aspect performance; 淘汰-01 :ARG1 优胜者; 豁免-01 :aspect process
  you have, the gold does not: 设计师 :part 每队; have-91 :ARG2 and; 完成-01 :aspect process; 豁免-01 :aspect state
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; 俱乐部 :topic 社交; 社交 :mod 乒乓; 设计-01 :aspect performance; and :op1 模特儿; 模特儿; 模特儿 :mod 女; 女; 模特儿 :quant 3; 模特儿 :unit 名; and :op2 模特儿 ... (7 more)
  you have, the gold does not: 设计师 :part 每队; 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; identity-91 :aspect state; 设计-01 :aspect process; and :op1 女模特儿; 女模特儿; 女模特儿 :quant 3; 女模特儿 :unit 名; and :op2 男模特儿; 男模特儿; 男模特儿 :quant 2; 男模特儿 :unit 名
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: have-91 :ARG1 and; 完成-01 :aspect performance; 淘汰-01 :ARG0 优胜者; 豁免-01 :aspect process; and :op3 作为-02; 作为-02; 作为-02 :ARG0 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜; 设计-01 :aspect performance; 作为-02 :ARG1 制服; 制服 :possessor company; company ... (4 more)
  you have, the gold does not: have-91 :ARG2 and; 完成-01 :aspect process; 豁免-01 :aspect state; and :op3 作为-01; 作为-01; 作为-01 :ARG1 设计; 设计; 设计 :mod 优胜; 设计 :possessor 优胜者; 作为-01 :ARG2 制服; 制服 :possessor organization; organization; organization :name name; 作为-01 :aspect state
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company; identity-91 :ARG2 品牌; 品牌; 品牌 :name name; name :op1 surprise; surprise; 品牌 :topic 香水; 品牌 :possessor individual-person; name; name :op2 "克隆"; 设计-01 :aspect performance ... (6 more)
  you have, the gold does not: 宣传-01 :ARG1 product; product; product :name name; identity-91 :ARG1 product; identity-91 :ARG2 香水品牌; 香水品牌; 香水品牌 :possessor individual-person; name :op2 "·"; name :op3 "克隆"; identity-91 :aspect state; 设计师 :part 每队; 拍摄-01 :ARG1 电视广告; 电视广告; 设计-01 :aspect process ... (1 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: have-91 :ARG1 and; 完成-01 :aspect performance; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :unit 位; 优胜者 :quant 2; 豁免-01 :aspect process; 获得-01 :mod 不仅; 不仅; and :op3 and; and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person; 穿-01 :ARG1 设计-01 ... (20 more)
  you have, the gold does not: have-91 :ARG2 and; 完成-01 :aspect process; 获得-01 :ARG0 设计师; 设计师; 设计师 :mod 优胜; 设计师 :quant 2; 设计师 :unit 位; 豁免-01 :aspect state; and :op3 穿着-00; 穿着-00; 穿着-00 :ARG0 individual-person; 穿着-00 :ARG1 设计; 设计; 设计 :quant 2 ... (12 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 设计-01 :aspect performance
  you have, the gold does not: 设计-01 :aspect process; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: have-91 :ARG1 and; 完成-01 :aspect performance; 淘汰-01 :ARG1 优胜者; 豁免-01 :aspect process
  you have, the gold does not: have-91 :ARG2 and; 完成-01 :aspect process; 豁免-01 :aspect state
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: organization :part 队员; 加入-01 :aspect performance
  you have, the gold does not: 队员 :part organization; 加入-01 :aspect process; have-mod-91 :aspect state
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive :ARG2 选择-01; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name
  you have, the gold does not: 加入-01 :aspect process; consecutive :op2 选择-01; 选择-01 :ARG1 individual-person; individual-person; individual-person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 设计-01 :aspect performance; 拍档 :mod 设计师; 选择-01 :mod 重新
  you have, the gold does not: 设计-01 :aspect process; 拍档 :possessor 设计师; 选择-01 :manner 重新; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 完成-01 :aspect performance; have-91 :place 挑战; 晚会 :topic 毕业; 晚会 :place 学校; 学校; 学校 :mod 某; 某; 展示-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 展示-01 :ARG2 高中生; 展示-01 :aspect performance; 投选-00 :ARG1 设计-01; 设计-01 ... (5 more)
  you have, the gold does not: 设计师 :place 挑战; 完成-01 :ARG0 设计师; 完成-01 :aspect process; 晚会 :mod 毕业; 晚会 :place 某学校; 某学校; 前往-01 :temporal 晚上; 晚上; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :possessor 设计师; 展示-01 :recipient 高中生; 展示-01 :aspect process ... (12 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 豁免-01 :ARG2 挑战; ordinal-entity :quant 1; 豁免-01 :aspect process; 获得-01 :aspect state; 获得-01 :modal-strength full-affirmative
  you have, the gold does not: 淘汰-01 :place 挑战; ordinal-entity :value 1; 豁免-01 :aspect state; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and :op1 须-01; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; implicit-predicate :ARG2 队; implicit-predicate :aspect state; and :op2 须-01; 须-01; 须-01 :ARG1 and; and; and :op1 为-01; 为-01; 为-01 :ARG0 museum; 为-01 :ARG1 灵感 ... (11 more)
  you have, the gold does not: 设计师 :part 每队; 每队; 须-01 :ARG1 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感; 为-02 :manner 队; 队 :part 人; 为-02 :purpose consecutive; consecutive; consecutive :op1 运用-01; 设计-01 :aspect activity; consecutive :op2 运用-01; 设计-01 :aspect process ... (1 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91 :ARG2 预算; have-91 :purpose 购买-01; 购买-01 :aspect performance; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; 完成-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: have-91 :ARG2 and; and :op1 预算; 预算 :purpose 购买-01; 购买-01 :aspect process; and :op2 时间; 完成-01 :aspect process
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: monetary-quantity :value 10000; monetary-quantity :unit 美元; 美元
  you have, the gold does not: monetary-quantity :quant 1; monetary-quantity :unit 万美元; 万美元
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; 挑战 :quant 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; and :op2 协助-02; 助手 :topic 缝纫; 完成-01 :aspect performance; 协助-02 :place 挑战; have-reason-91 :ARG1 协助-02; have-reason-91 ... (10 more)
  you have, the gold does not: and :op1 告知-01; 设计师 :mod 剩下; 剩下; 告知-01 :ARG1 进行-04; 挑战 :mod 所有; 进行-04 :manner 形式; 形式; identity-91 :ARG1 形式; identity-91 :ARG2 队制; 进行-04 :polarity -; and :op2 but-91; but-91; but-91 :ARG2 协助-02; 助手 :mod 缝纫 ... (10 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and :op1 设计-01; 时装 :mod 封面; 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; 设计-01 :aspect performance; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; 完成-01 :aspect performance
  you have, the gold does not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :place 挑战; 须-01 :ARG1 设计-01; 时装 :topic 封面; 封面 :mod 杂志; 设计-01 :affectee magazine; magazine; magazine :name name; 设计-01 :aspect process; 须-01 :aspect state; identity-91 :ARG1 预算; identity-91 ... (7 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person; 穿-01 :ARG1 设计; 穿-01 :aspect performance; 刊载-01 :ARG0 封面; 刊载-01 :ARG1 穿-01
  you have, the gold does not: and :op1 穿着-00; 穿着-00; 穿着-00 :ARG0 individual-person; 穿着-00 :ARG1 设计; 穿着-00 :aspect performance; 刊载-01 :ARG1 设计; 刊载-01 :place 封面
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 助手 :topic 缝纫; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 汲取-01 :aspect performance; 时装 :manner 定制; 设计-01 :aspect performance
  you have, the gold does not: 前往-01 :mod 分别; 分别; 助手 :mod 缝纫; 助手 :possessor 设计师; include-91 :aspect state; 汲取-01 :aspect process; 时装 :mod 定制; 设计-01 :aspect process; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and :op1 运用-01; 给予-01 :ARG0 评审; 评审; 评审 :refer-number plural; 须-01 :ARG1 留-01; 留-01; 留-01 :ARG0 individual-person; 留-01 :ARG1 city; 留-01 :mod 却; 却; 留-01 :purpose 找寻-01 ... (2 more)
  you have, the gold does not: and :op1 identity-91; 运用-01 :ARG1 生死战; 淘汰-01 :place 挑战中; 挑战中; 挑战中 :mod 上场; 上场; 给予-01 :ARG0 评审们; 评审们; 给予-01 :aspect performance; 须-01 :ARG1 留在-01; 留在-01; 留在-01 :ARG0 individual-person; 留在-01 :ARG1 city; 留在-01 :purpose 找寻-01 ... (2 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and; 完成-01 :aspect performance
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 and; 完成-01 :aspect process
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 设计师 :ARG1 晋身-00; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 选出-01 :ARG0 评审们; 评审们; 晋身-00 :ARG0 设计师
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 须-01 :ARG1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 预算; 运用-01 :purpose 设计-01; 设计-01 :aspect performance; 运用-01 :aspect performance; and :op2 拜访-01; 工作-01 :ARG0 设计师; and :op3 指导-01; 指导-01 :manner 亲自 ... (4 more)
  you have, the gold does not: 设计师 :mod 剩下; 剩下; 须-01 :ARG1 设计-01; 设计-01 :instrument 预算; 设计-01 :aspect process; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; 工作-01 :aspect activity; and :op2 指导-01; and :op3 协助-02; 助手 :mod 缝纫; 设计师 ... (3 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列; include-91 :aspect state; 设计-01 :aspect performance; 展示-00 :ARG2 评审 ... (13 more)
  you have, the gold does not: but-91; but-91 :ARG2 and; 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; 设计 :part 系列; 展示-01 :recipient 评审们; 评审们; 展示-01 :aspect performance; 须-01 :reason 晋身-00 ... (3 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01 :ARG1 and; and :op1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 时间; 运用-01 :purpose 完成-01; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣 ... (24 more)
  you have, the gold does not: 须-01 :ARG1 consecutive; consecutive; consecutive :op1 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 工作 :mod 准备; 准备; 工作 :topic 系列; 系列 :mod 最后; 系列 :mod 时装周; 完成-01 :aspect process; 继续-01 :instrument 时间; 继续-01 :aspect endeavor ... (15 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 点出-01 :purpose 选出-01; 点出-01 :ARG0 评审; 点出-01 :ARG1 and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其
  you have, the gold does not: and :op1 点出-01; 点出-01 :ARG0 评审们; 评审们; 点出-01 :ARG1 优缺点; 优缺点; 系列 :part 优缺点; 系列 :possessor 设计师; 设计师; and :op2 选出-01; 选出-01 :ARG0 评审们
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 设计师 :quant 所有; 设计师 :part implicit-argument; 编辑 :topic 时尚; have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 magazine
  you have, the gold does not: 设计师 :mod 所有; 设计师 :part 第十一季; 第十一季; 编辑 :mod 时尚; have-org-role-92 :ARG3 编辑; have-org-role-92; have-org-role-92 :ARG2 magazine; have-org-role-92 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap identity-91(s1)); (identity-91(s2) :overlap 进行-04(s2)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (得到-01(s6) :overlap 刊登-01(s6)); (来到-01(s7) :overlap 告知-01(s7)); (告知-01(s7) :before 分-01(s7)); (author :full-affirmative 分-01(s7)); (代表-01(s8) :overlap 设计-01(s8)); (author :full-affirmative 代表-01(s8)); (author :full-affirmative 设计-01(s8)); (city(s7) :same-entity city(s8)); (设计师(s7) :same-entity 设计师(s8)); (have-91(s9) :after 获得-01(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (设计师(s9) :full-affirmative 豁免-01(s9)); (豁免-01(s9) :unspecified 淘汰-01(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (设计-01(s10) :before 创办-01(s10)); (须-01(s10) :overlap 采用-01(s10)); (设计师(s9) :same-entity 设计师(s10)) ... (224 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (document-creation-time :before identity-91(s1)); (identity-91(s1) :overlap 竞赛-01(s1)); (identity-91(s1) :overlap 有关-01(s1)); (有关-01(s1) :overlap 设计-01(s1)); (有别-01(s2) :overlap 进行-04(s2)); (进行-04(s2) :overlap identity-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative identity-91(s2)); (identity-91(s3) :overlap identity-91(s3)); (担任-01(s3) :overlap have-org-role-92(s3)); (identity-91(s3) :overlap 取代-01(s3)); (identity-91(s3) :overlap identity-91(s3)); (author :full-affirmative have-org-role-92(s3)); (得到-01(s5) :overlap identity-91(s5)); (获得-01(s5) :overlap identity-91(s5)); (identity-91(s5) :overlap 销售-01(s5)); (销售-01(s5) :overlap 设计-01(s5)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap vehicle(s5)); (magazine(s3) :same-entity magazine(s5)); (得到-01(s6) :overlap 胜出-01(s6)); (得到-01(s6) :overlap identity-91(s6)); (identity-91(s6) :overlap 刊登-01(s6)); (author :full-affirmative identity-91(s6)); (来到-01(s7) :before 告知-01(s7)); (告知-01(s7) :overlap identity-91(s7)); (告知-01(s7) :before 分为-01(s7)) ... (219 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 竞赛-01 :aspect performance; 设计-01 :aspect performance
  you have, the gold does not: 设计-01 :aspect activity; 竞赛-01 :aspect habitual; 首播-01 :ARG0 节目
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: 各季 :temporal 以往; 挑战赛 :quant 所有; 形式 :mod 队制; 进行-04 :mod 都; 都
  you have, the gold does not: 各季 :mod 以往; identity-91 :aspect state; 挑战赛 :mod 所有; identity-91 :ARG1 形式; identity-91; identity-91 :ARG2 队制; identity-91 :aspect state
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: have-org-role-91 :ARG3 总监; have-org-role-91; have-org-role-91 :ARG2 magazine; 担任-01 :aspect performance; 取代-01 :ARG1 person; person; person :name name; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审; 评审; 评审 :mod 常座; 常座; identity-91 ... (5 more)
  you have, the gold does not: have-org-role-92 :ARG3 总监; have-org-role-92; have-org-role-92 :ARG2 magazine; have-org-role-92 :aspect state; 担任-01 :aspect state; 取代-01 :ARG1 individual-person; 取代-01 :place 位置; 位置 :mod 评审; 取代-01 :temporal 起; 起; 起 :op1 本季; individual-person; individual-person :name name; 顾问 :mod 指导-01 ... (3 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔
  you have, the gold does not: 争取-01 :ARG1 头衔
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: 专访-01 :mod 内页; 内页 :part 杂志; 50000; 100000; identity-91 :ARG1 机会; identity-91; identity-91 :ARG1 销售-01; identity-91 :aspect state
  you have, the gold does not: 专访-01 :place 内页; 内页 :mod 杂志; 机会 :mod 销售-01; 销售-01 :ARG0 设计师
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: identity-91 :ARG1 机会; identity-91; identity-91 :ARG2 刊登-01; 刊登-01 :ARG0 magazine; 25000
  you have, the gold does not: 机会 :mod 刊登-01; 刊登-01 :ARG1 magazine
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; 分-01 :mod 并; 并
  you have, the gold does not: 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state; 告知-01 :ARG2 设计师
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance
  you have, the gold does not: 风格 :mod 设计; 设计; 风格 :possessor 设计师; 须-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: 每队 :part 设计师; have-91 :ARG1 and; 完成-01 :aspect performance; 淘汰-01 :ARG1 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process
  you have, the gold does not: 设计师 :part 每队; have-91 :ARG2 and; 完成-01 :aspect process; 淘汰-01 :aspect performance; 豁免-01 :aspect state
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: 设计师 :part 队; 队; 队 :mod 每; 每; 俱乐部 :topic 社交; 社交 :mod 乒乓; and :op1 模特儿; 模特儿; 模特儿 :mod 女; 女; 模特儿 :quant 3; 模特儿 :unit 名; and :op2 模特儿; 模特儿 ... (6 more)
  you have, the gold does not: 设计师 :part 每队; 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; identity-91 :aspect state; and :op1 女模特儿; 女模特儿; 女模特儿 :quant 3; 女模特儿 :unit 名; and :op2 男模特儿; 男模特儿; 男模特儿 :quant 2; 男模特儿 :unit 名
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: have-91 :ARG1 and; 完成-01 :aspect performance; 淘汰-01 :ARG0 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process; and :op3 作为-02; 作为-02; 作为-02 :ARG0 设计-01; 设计-01; 设计-01 :ARG0 优胜者; 设计-01 :mod 优胜; 设计-01 :aspect performance; 作为-02 :ARG1 制服; 作为-02 :aspect state ... (2 more)
  you have, the gold does not: have-91 :ARG2 and; 完成-01 :aspect process; 淘汰-01 :aspect performance; 豁免-01 :aspect state; and :op3 作为-01; 作为-01; 作为-01 :ARG1 设计; 设计; 设计 :mod 优胜; 设计 :possessor 优胜者; 作为-01 :ARG2 制服; 作为-01 :aspect performance
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company; identity-91 :ARG2 品牌; 品牌; 品牌 :name name; name :op1 surprise; surprise; 品牌 :topic 香水; 品牌 :possessor individual-person; name; name :op2 "克隆"; 设计师 :mod 每队 ... (6 more)
  you have, the gold does not: name :op2 "·"; name :op3 "克隆"; 宣传-01 :ARG1 香水品牌; 香水品牌; 香水品牌 :possessor individual-person; identity-91 :ARG1 香水品牌; identity-91 :ARG2 product; product; product :name name; identity-91 :aspect state; 设计师 :part 每队; 拍摄-01 :ARG1 电视广告; 电视广告; 设计-01 :aspect performance ... (1 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: have-91 :ARG1 and; 完成-01 :aspect performance; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :unit 位; 优胜者 :quant 2; 淘汰-01 :aspect process; 豁免-01 :aspect process; 获得-01 :mod 不仅; 不仅; and :op3 and; and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person ... (20 more)
  you have, the gold does not: have-91 :ARG2 and; 完成-01 :aspect process; 获得-01 :ARG0 设计师; 设计师; 设计师 :mod 优胜; 设计师 :quant 2; 设计师 :unit 位; 淘汰-01 :aspect performance; 豁免-01 :aspect state; and :op3 穿着-00; 穿着-00; 穿着-00 :ARG0 individual-person; 穿着-00 :ARG1 设计; 设计 ... (14 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 材料 :place 挑战
  you have, the gold does not: 材料 :mod 挑战; 须-01 :aspect state
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: have-91 :ARG1 and; 完成-01 :aspect performance; 淘汰-01 :ARG1 优胜者; 淘汰-01 :aspect process; 豁免-01 :aspect process
  you have, the gold does not: have-91 :ARG2 and; 完成-01 :aspect process; 淘汰-01 :aspect performance; 豁免-01 :aspect state
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: organization :part 队员
  you have, the gold does not: 队员 :part organization; have-mod-91 :aspect state
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: consecutive :ARG2 选择-01; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name
  you have, the gold does not: 加入-01 :aspect performance; consecutive :op2 选择-01; 选择-01 :ARG1 individual-person; individual-person; individual-person :name name
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 材料 :place 挑战; 拍档 :mod 设计师; 选择-01 :mod 重新
  you have, the gold does not: 材料 :mod 挑战; 拍档 :possessor 设计师; 选择-01 :manner 重新; 须-01 :aspect state
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: 完成-01 :aspect performance; 晚会 :topic 毕业; 展示-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 展示-01 :ARG2 高中生; 投选-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 心爱-01 :ARG1 设计-01; 心爱-01 :ARG0 高中生; 投选-00 :manner 投票-01; 投票-01; 投票-01 :ARG0 高中生
  you have, the gold does not: 完成-01 :ARG0 设计师; 完成-01 :aspect process; 晚会 :mod 毕业; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :possessor 设计师; 展示-01 :recipient 高中生; 前往-01 :temporal 晚上; 晚上; 投选-00 :ARG1 设计; 设计; 设计 :possessor 高中生; 心爱-01 :ARG1 设计 ... (8 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; ordinal-entity :quant 1; 豁免-01 :aspect process; 获得-01 :aspect state; 获得-01 :modal-strength full-affirmative
  you have, the gold does not: 淘汰-01 :place 挑战; ordinal-entity :value 1; 淘汰-01 :aspect performance; 豁免-01 :aspect state; 获得-01 :aspect performance
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and :op1 须-01; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; implicit-predicate :ARG2 队; implicit-predicate :aspect state; and :op2 须-01; 须-01; and :op1 为-01; 为-01; 为-01 :ARG0 museum; 为-01 :ARG1 灵感; 为-01 :aspect state; and :op2 运用-01 ... (9 more)
  you have, the gold does not: and :op1 为-02; 为-02; 为-02 :ARG0 人; 为-02 :ARG1 队; 为-02 :aspect state; and :op2 为-02; 为-02; 为-02 :ARG0 museum; 为-02 :ARG1 灵感; 为-02 :purpose 运用-01; 设计师; 设计师 :part 每队; 每队; 软件 :mod 设计-01 ... (2 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91 :ARG2 预算; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; 完成-01 :aspect performance; have-91 :aspect state
  you have, the gold does not: have-91 :ARG2 and; and :op1 预算; 预算 :purpose 购买-01; and :op2 时间; 完成-01 :aspect process
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: monetary-quantity :value 10000
  you have, the gold does not: monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; 挑战 :quant 所有; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; and :op2 协助-02; 助手 :topic 缝纫; 完成-01 :aspect performance; 协助-02 :place 挑战; have-reason-91 :ARG1 协助-02; have-reason-91 ... (10 more)
  you have, the gold does not: and :op1 告知-01; 设计师 :mod 剩下; 剩下; 告知-01 :ARG1 but-91; but-91; but-91 :ARG1 进行-04; 挑战 :mod 所有; 进行-04 :manner 形式; 形式; identity-91 :ARG1 形式; identity-91 :ARG2 队制; 进行-04 :polarity -; but-91 :ARG2 协助-02; 助手 :mod 缝纫 ... (11 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: and :op1 设计-01; 时装 :mod 封面; 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; 完成-01 :aspect performance
  you have, the gold does not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 设计-01; 时装 :topic 封面; 封面 :mod 杂志; 设计-01 :affectee magazine; magazine; magazine :name name; 须-01 :place 挑战; 须-01 :aspect state; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity ... (6 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: and :op1 穿-01; 穿-01; 穿-01 :ARG0 individual-person; 穿-01 :ARG1 设计; 穿-01 :aspect performance; 刊载-01 :ARG0 封面; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: and :op1 穿着-00; 穿着-00; 穿着-00 :ARG0 individual-person; 穿着-00 :ARG1 设计; 穿着-00 :aspect performance; 刊载-01 :ARG1 设计; 刊载-01 :place 封面; magazine :temporal date-entity
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 助手 :topic 缝纫; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 时装 :manner 定制
  you have, the gold does not: 助手 :mod 缝纫; 助手 :possessor 设计师; include-91 :aspect state; 时装 :mod 定制; 须-01 :aspect state
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; and :op1 运用-01; 运用-01 :ARG1 机会; 给予-01 :ARG0 评审; 评审; 评审 :refer-number plural; 留-01 :ARG1 city; 留-01 :mod 却; 找寻-01 :aspect performance
  you have, the gold does not: and :op1 identity-91; 运用-01 :ARG1 生死战; 淘汰-01 :place 挑战; 挑战; 挑战 :mod 上场; 上场; 给予-01 :ARG1 生死战; 给予-01 :ARG0 评审们; 评审们; 机会 :possessor individual-person; 给予-01 :aspect performance; 留-01 :place city; 找寻-01 :aspect process; 须-01 :mod 却
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91 :ARG0 设计师; have-91 :ARG1 and; 完成-01 :aspect performance
  you have, the gold does not: have-91 :ARG1 设计师; have-91 :ARG2 and; 完成-01 :aspect process
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 设计师 :ARG1 晋身-00; 晋身-00 :aspect performance; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 选出-01 :ARG0 评审们; 评审们; 晋身-00 :ARG0 设计师; 晋身-00 :aspect process
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: 剩下-01 :ARG0 设计师; 剩下-01; 剩下-01 :aspect state; 系列 :topic 秋装; 设计-01 :range 内; and :op2 拜访-01; 工作-01 :ARG0 设计师; and :op3 指导-01; 指导-01 :temporal 期间; 指导-01 :manner 亲自; and :op4 协助-02; 助手 :topic 缝纫; 完成-01 :aspect performance; 协助-02 :aspect performance
  you have, the gold does not: 设计师 :mod 剩下; 剩下; 运用-01 :range 内; 系列 :mod 秋装; 须-01 :aspect state; and :op2 and; and; and :op1 拜访-01; 工作-01 :aspect activity; and :op2 指导-01; and :op3 协助-02; 助手 :mod 缝纫; 设计师; 完成-01 :ARG0 设计师 ... (2 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; 设计-01 :aspect performance; 展示-00 :ARG2 评审; 评审; 评审 :refer-number plural; 展示-00 :aspect performance ... (10 more)
  you have, the gold does not: but-91; but-91 :ARG2 and; 须-01 :ARG1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; include-91 :ARG1 设计; 展示-01 :recipient 评审们; 评审们; 展示-01 :temporal 后; 展示-01 :aspect performance ... (5 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 运用-01 :purpose 完成-01; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿; 试-01 :ARG1 衣; 衣; 试-01 :aspect performance; and :op2 讨论-01; 讨论-01 :ARG1 设计-01; 设计-01; 设计-01 :topic 发型 ... (17 more)
  you have, the gold does not: 运用-01 :purpose 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 工作 :mod 准备; 准备; 工作 :topic 系列; 系列 :mod 最后; 系列 :mod 时装周; 完成-01 :aspect process; 继续-01 :aspect activity; and :op2 试衣-00; 试衣-00; 试衣-00 :ARG0 设计师 ... (10 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 选出-01 :ARG0 评审; 评审; 评审 :refer-number plural; 点出-01 :purpose 选出-01; 点出-01 :ARG0 评审; 点出-01 :ARG1 and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其; 选出-01 :temporal 最后
  you have, the gold does not: and :op1 点出-01; 点出-01 :ARG0 评审们; 评审们; 点出-01 :ARG1 优缺点; 优缺点; 优缺点 :possessor 系列; 点出-01 :temporal 最后; and :op2 选出-01; 选出-01 :ARG0 评审们
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 设计师 :quant 所有; 设计师 :part implicit-argument; 编辑 :topic 时尚; have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 magazine
  you have, the gold does not: 设计师 :mod 所有; 设计师 :mod ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 编辑 :mod 时尚; have-org-role-92 :ARG3 编辑; have-org-role-92; have-org-role-92 :ARG2 magazine; have-org-role-92 :aspect state
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s2) :overlap 进行-04(s2)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (本季(s2) :same-entity 本季(s3)); (本季(s3) :same-entity 本季(s4)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative identity-91(s5)); (设计师(s5) :same-entity 设计师(s6)); (来到-01(s7) :overlap 告知-01(s7)); (告知-01(s7) :before 分-01(s7)); (本季(s4) :same-entity 本季(s7)); (代表-01(s8) :overlap 设计-01(s8)); (author :full-affirmative 代表-01(s8)); (author :full-affirmative 设计-01(s8)); (have-91(s9) :after 获得-01(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (设计师(s9) :full-affirmative 豁免-01(s9)); (豁免-01(s9) :unspecified 淘汰-01(s9)); (author :full-affirmative 设计师(s9)); (author :full-affirmative 设计师(s9)); (设计-01(s10) :before 创办-01(s10)); (设计师(s9) :same-entity 设计师(s10)); (have-91(s11) :after 获得-01(s11)); (获得-01(s11) :overlap 作为-02(s11)) ... (211 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (identity-91(s1) :overlap 有关-01(s1)); (有关-01(s1) :overlap 设计-01(s1)); (identity-91(s1) :overlap 竞赛-01(s1)); (有别-01(s2) :overlap 进行-04(s2)); (进行-04(s2) :overlap identity-91(s2)); (author :full-affirmative identity-91(s2)); (author :full-affirmative identity-91(s2)); (identity-91(s3) :overlap identity-91(s3)); (担任-01(s3) :overlap have-org-role-92(s3)); (identity-91(s3) :overlap 取代-01(s3)); (identity-91(s3) :overlap identity-91(s3)); (identity-91(s3) :overlap 指导-01(s3)); (author :full-affirmative have-org-role-92(s3)); (author :full-affirmative 指导-01(s3)); (show(s1) :same-entity 本季(s3)); (show(s1) :same-entity 本季(s4)); (设计师(s3) :same-entity 设计师(s4)); (document-creation-time :before date-entity(s5)); (得到-01(s5) :overlap identity-91(s5)); (销售-01(s5) :overlap 设计-01(s5)); (magazine(s3) :same-entity magazine(s5)); (得到-01(s6) :overlap 胜出-01(s6)); (来到-01(s7) :before 告知-01(s7)); (告知-01(s7) :overlap identity-91(s7)); (来到-01(s7) :overlap 分-01(s7)); (author :full-affirmative identity-91(s7)); (show(s1) :same-entity 本季(s7)) ... (211 more)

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
