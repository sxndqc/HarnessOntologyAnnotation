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
  - biographies (the military conductor 于海: career posts, 政协, the 国歌法), TV shows and stations, a TV episode, reality-show season summaries (天桥 骄子 第十一季: challenges, budgets, prizes, teams, judges), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add implied structure, and do not swap in a verb that is not written.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence. Never write `multi-sentence` or a second graph.
    - Join the clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`/`have-reason-91` or `:cause`.
    - When a line has a 。 inside it, group the clauses by part: the top `and` gets one child per part, and each part with several clauses is its own `and`. Do not write a flat `and` with op1…op6.
    - **Group the clauses by subject, even with no 。**: clauses that share a new subject form a nested `and`.
      - A 开火 ， B 投诉 并 要求 … → `(and 开火 (and 投诉 要求))`.
      - X 宣布 … 并 指出 … ， 领袖 表示 … 并 谴责 … → `(and 宣布 指出 (and 表示 谴责))`.
      - Exception, from the season-summary gold: when one person does two parallel acts (提姆·冈恩 亲自 拜访 和 指导 X), they are flat ops of the top `and`, with the shared `:temporal`/`:manner` re-entrant on both.
    - **"X 是 Y ， (X) 做 A ， 并 做 B" → a top `and` of identity-91, A and B, with X re-entrant as the subject of A and B.** Never hang A and B under Y as `:ARG0-of` relative clauses. Example: 城市 电视 是 … 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 … 时段 → `(and (identity-91 …) (广播-01 :ARG0 s1c …) (设-01 …))`.
  - **Define every variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:result`, `:end-state` on nouns, `:range` outside an ordinal-entity (the season-summary gold did write `:range (内 :op1 duration)` for 在 四个月内), `:time` outside a date-entity, `:participant`.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `or-91`, `range-entity`, `degree-entity`, `有-03`. Do not write `between` either, with two exceptions: the `range` concept for 介乎 (see the senses), and a year-to-month span in a biography (1990 年 至 2003 年 3 月间 → `:duration (between :op1 d1 :op2 d2)`, `(间 :op1 :op2)` also occurred); 小学 三 、 四年级 → `(between :op1 (年级 :ord (ordinal-entity :value 3)) :op2 (年级 …))`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital` or `城市` as an entity type.
    - A village (和平 村) → `human-settlement`. A hospital → `facility`. A street → `road`.
    - Two exceptions in the gold:
      - Coordinates (北纬 31.4118 ° 东经 34.3231 °) → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)`.
      - An elided repeated head ("第二次 是 …", "离 第一次 相隔") → `(implicit-predicate :ord …)` for an event, or `(implicit-argument :ord …)` for an entity. A verbless clause (设计师 须 以 两人 一队 → `(须-01 :ARG1 (implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1)))`) also uses implicit-predicate. "本集 为 第十一季 回顾" → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))))`, and a later 第十一季 in the same sentence re-uses that implicit-argument.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write Arabic numbers in digits: 697 万 → `6970000`; 1,155 → `1155`.
      - 万元 has two forms in the gold: 5.6 万元 → `:quant 5.6 :unit (万元)`, and 380 万元 → `:quant 3800000` with no unit. Amounts with 万美元 are multiplied out: 五万美元 → `(monetary-quantity :quant 50000 :unit (美元))`; 一 万美元 → `:quant 10000 :unit (美元)`; 二万五千美元 → `:quant 25000`. Never write `:quant 1 :unit (万美元)`.
      - **Numerals written in Chinese characters stay word nodes**: 一 小时 → `:quant (一) :unit (小时)`; 两天 → `:quant (两) :unit (天)`; 一种 → `:quant (一) :unit (种)`; 一座 → `:quant (一) :unit (座)`; 四 大 字 → `:quant (四)`; 明清 二代 → `(明清 :quant (二) :unit (代))`; 每个 → `:quant (每) :unit (个)`; 另 一条 → `:mod (另一条)`; 几次 变动 → `(变动 :quant (几) :unit (次))`; 十余所 大学 → `(大学 :quant (十余) :unit (所))`.
      - But 一间/一个/一辆/一位/一款/一部 before a noun were written `:quant 1`, 两条/两项/两间/两款/两位 were written `:quant 2`, 一天/两天 of time → `(temporal-quantity :quant 1/2 :unit (天))`, and 半小时 → `(temporal-quantity :quant 0.5 :unit (小时))`.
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
    - Never split a single token: 各区, 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者, 节孝祠, 贞节牌坊, 时尚之都, 创业金, 侍应服, 球童服, 生死战, 节目组, 优胜者, and 两年 后 → `(后 :op1 (两年))`.
      - Exceptions in the gold:
        - 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 多地 → `(地 :mod (多))`;
        - 反恐 → `(反-01 :ARG1 (恐))`;
        - 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of …)`;
        - 所在地 → `(地 :ARG1-of (所在-01 …))`;
        - 子公司 → `(公司 :mod (子) :part (company "新" "时代" "集团"))`;
        - 该台 → usually `(台 :mod (该))`; the bare `(该台)` also occurred;
        - 新闻节目/电视节目 → `(节目 :mod (新闻))`;
        - in the biography gold: 工程兵 → `(兵 :topic (工程))`, 语录歌 → `(歌 :topic (语录))`, 样板戏 → `(戏 :topic (样板))`, 临县 → `(县 :mod (临))`, 不尊重 → `(尊重 :polarity -)`;
        - in the season-summary gold: 女模特儿 → `(模特儿 :mod (女))`; 电视广告 → `(广告 :mod (电视))`; 香水品牌 → `(品牌 :topic (香水))`; 某学校 → `(学校 :mod (某))`; 优缺点 → `(and (优点) (缺点))`; 评审们 → `(评审 :refer-number plural)`; 试衣 → `(试-01 :ARG1 (衣))`.
  - **A noun with the plural suffix 们 (评审们, 学生们) → the bare noun with `:refer-number plural`.**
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
    - the content of reporting verbs (宣布, 指出, 称, 表示, 认为, 强调, 回应, 教导, 写道, 报告, 告知 …), and content attributed to a newspaper (根据 厦门 晚报 的 报道 …);
    - a party's own claim or belief: 以军 的 说法 / 情报 称 …, 坚持 X 是 …, 误 以为 X → X is full-affirmative. It is not partial and not neutral;
    - the complements of 要求, 允许, 批准, 计划, 试图, 呼吁, 建议, 提醒, 指引, 希望, 决定 and 须, and purposes;
    - the event under 是否 (truth-value) → full-affirmative;
    - events under deontic or permission modals in rules and policies: 可以 祝福, 必须 得到 → full-affirmative; 不可 饶恕, 不 应 受到, 不能 强迫, 不 强制, 不能 落地 → full-negative (not neutral-negative);
    - 易/容易 感冒, 宜 提供 and 或 影响 (may affect) → full-affirmative;
    - future 会 in a show's rules (优胜者 会 获得 …, 设计师 会 有 …) → full-affirmative.
  - Ability or option 可 + verb (可 于 全国 接收, 冠军 可 得到 …, 可 选择 …), 能/能够 + verb (已经 能 用 乐器 演奏, 能够 晋身 时装周) and 可 追溯 → `neutral-affirmative`.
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
    - Season summary: chain 本季 (back to the named show), the 设计师 group from sentence to sentence, the 评审 (judges), the host, the teams, the magazine, the sponsor companies and the city 纽约. Do NOT link the repeated generic 优胜者 or 豁免权 of different challenges; they are different referents each week.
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
  - X 期间 → `:temporal (期间 :op1 X)`; never drop 期间. 工作 期间 → `(期间 :op1 (工作-01 :ARG0 the workers))`.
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
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 翌年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 从小, 幼年, 事先, 早前, 原本, 现在, 不久, 最后, 同时, 工作日, 周末, 以往 (以往 各季 → `(各季 :temporal (以往))`).
  - Time words with a date or event:
    - X 后 → `(后 :op1 X)`. The archway gold wrote `:temporal (X-event :mod (后))` (中华民国 建立 后, 国民政府 执政 后). The biography gold wrote "考入 X 之后 ， 才 开始 学习" as `(consecutive (考入-01) (开始-01 … :mod (才)))`.
    - X 前/之前/前夕 → like 后;
    - 启播 初期 → `:temporal (初期 :op1 (启-01 :ARG1 (播-01)))`;
    - 截至 date → `(截至 :op1 date)`; **至 date → `(至 :op1 date)`** (至 2010 年 7 月 不再 担任 → `(不再-01 … :temporal (至 :op1 date))`; both runs dropped 至);
    - 自 X 以来 → `(以来 :op1 X)`; 由 X 起 → `:range (起 :op1 X)` occurred once and was dropped once;
    - 到 2022 年 → `(到 :op1 date)`.
  - 随着 X ， Y → Y is the root, with `:temporal (随着 :op1 X)`; never an `and` of X and Y.
  - 在 X 时 / X 时 → `:temporal X`, with no 时 node. 在 暴雨 中 → `:temporal (暴雨)`. 过程 中 → `:temporal (中 :op1 (过程))`.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`. Never write `between` for a clock span.
  - Durations → temporal-quantity. Ages → `:age (temporal-quantity …)`. N 次 on one event → `:frequency N`.
  - N 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`. 每年 → `:frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年)))`. 每天 播放 两次 → `:frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
  - Ordinals:
    - 第三次 → `(ordinal-entity :value 3 :unit (次))`;
    - 第二 辆 车 → `(车 :ord (ordinal-entity :value 2 :unit (辆)))`;
    - 天桥 骄子 第十一季 → `(show "天桥" "骄子" :ord (ordinal-entity :value 11 :unit (季)))`;
    - 本季 最后 一场 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`;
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
    - Season-summary text:
      - 穿着 (wear) → 穿-01 (ARG0 wearer, ARG1 the clothing); not 穿着-00.
      - 分为 两队 → `(分-01 :ARG0 节目组 :ARG1 设计师 :ARG2 (队 :quant 2))`.
      - 被 告知 X: the gold wrote `(告知-01 :ARG1 person-told :ARG2 content)`, the reverse of the PropBank frame.
      - X 作为 Y 的 工作 制服 (serves as) → `(作为-02 :ARG0 X :ARG1 Y)`; 以 X 作为 材料 → `(作为-01 :ARG1 X :ARG2 (材料))`.
      - 刊登 美丽佳人 → `(刊登-01 :ARG0 (magazine …))`; 刊载 在 封面 上 → `(刊载-01 :ARG0 (封面 …) :ARG1 …)`.
      - 指导 顾问 → `(顾问 :ARG0-of (指导-02 :ARG1 (设计师)))`.
      - 争取 头衔 → `(争取-01 :ARG2 (头衔))`.
      - 以 纽约 为 灵感 → `(为-02 :ARG0 (city "纽约") :ARG1 (灵感))`, with the design as its `:purpose`; 为-01 also occurred.
      - 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)) :aspect process) :aspect process))`.
      - 剩下 的 五强 设计师 → `(设计师 :mod (五强) :ARG0-of (剩下-01 :aspect state))`; 剩下 的 时间 → `(时间 :mod (剩下))`.
      - 展示 (show the judges) → 展示-01 :ARG1 thing, with the audience as `:ARG2` (展示-00 also occurred). Never `:recipient`.
    - Other recorded senses: 致力于-01, 不治身亡-01, 长达-01, 印有-01, 予以-01, 遭到-01, 用于-01, 用作-01, 用以-01, 简称-01, 离-02, 运-02, 运回-01, 作为-02, 移送-01, 卸下-01, 惨死-01, 常用-01, 倡议-01, 考查-00, 自办-01, 参政-01, 空缺-01, 体检-01, 受到-02 (受到 欢迎), 现任-01, 出任-01, 不再-01, 写下-01, 誉为-01, 具-01, 为主-01, 有别-01, 首播-01, 来到-01, 选出-01, 点出-01, 拜访-01, 协助-02, 留-01 (留在 → 留-01 :ARG1 place).
    - TV-station text:
      - 在 牌照 上 加入 条款 → `(加入-02 :ARG0 当局 :ARG1 (条款) :ARG2 (牌照))`; 加入 节目 → 加入-02 too. 加入-01 means joining an organization (加入 梦之队 → 加入-01 :ARG1 team).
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
      - 须-01 / 必须-01 for must (ARG0 the person, ARG1 the action, `:aspect state`). 要 (must) was dropped in the season-summary gold: 设计师 要 为 X 设计 … → `(设计-01 …)` directly. 必须 要 立法 保护 X → `(必须-01 :ARG0 (立法-01 :purpose (保护-01 :ARG1 X)))`.
      - **But X 必须 得到 Y 才能 Z → `(Z :condition (Y :ARG1-of (得到-01 :mod (必须))) :mod (才能))`**, with Z the root.
    - 需要-02 :ARG2 verb. 所需 → `(X :ARG1-of (需-01 :ARG0 …))`.
    - 原居 于 X → `(居-02 :ARG1 X :mod (原))`. 来自 X → `(来自-01 :ARG1 X)`. 具有 X 国籍 → `have-91`.
    - Tabloid: 指-02/称-02 for claims; 称-01 for naming.
    - Biography: 满-02 (未满 年龄 要求 → `(满-02 :polarity - :ARG0 (年龄) :ARG1 (要求))`), 了解-02, 评价-02, 呼吁-01 (ARG2 the action), 不再-01 (ARG0 the event that stops).
    - Video game: 看似-01, 所谓-01, 废弃-01; 含税 → include-91.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 告吹, 考查, 失联, 一心, 建坊, 接触.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01.
  - **Event nouns that have an entry are events:** 政变-01, 服务-01, 空袭, 袭击, 行动, 裁决, 调查, 改革, 声明-01 (as a verb), 哀悼, 庇护, 计划, 提案-01, 倡议-01, 解放-01 (女性 解放 → `(解放-01 :ARG1 (女性))`), 平等-01 (男女 平等 → `(平等-01 :ARG1 (男女))`).
    - **设计 meaning "someone's design" is an event with the designer as ARG0**: 展示 其 设计 → `(展示-01 :ARG1 (设计-01 :ARG0 设计师))`; 其 优胜 设计 → `(设计-01 :ARG0 优胜者 :mod (优胜))`; 自己 设计 风格 → `(风格 :manner-of (设计-01 :ARG0 X))`. A counted 6 款 设计 in a 系列 stays the noun `(设计 :quant 6 :unit (款))`.
    - These stayed plain nouns:
      - 人道 援助, 体检, 政审, 评价, 指令, 指引, 证词, 授权, 考究, 关注, 言论, 反攻, 攻势, 变动 (经历 了 几次 变动), 欢迎 (受到 热烈 欢迎), 感慨, 努力, 天赋;
      - 通知 (下达 通知; 接获 X 通知 → `(通知 :source X)`), 提醒 (发出 提醒), 决定 (做出 决定), 声明 (新 声明), 发言 (其 发言), 冲突 (爆发 冲突), 命令 (下达 命令);
      - 报道 after 的, 旌表, 保证, 记载, 奖励, 限制 (此 限制 于 1992 年 取消), 广播 in 广播 范围, 挑战 (a challenge of the show), 作品;
      - **申请 as the subject of 获批** (申请 于 2001 年 获批 → `(批-01 :ARG1 (申请))`), and 计划 as the subject of 告吹.
    - **A verb with an entry used as a noun modifier is an event with its own aspect and modal triple**:
      - 救援 物资 → `(物资 :mod (救援-01 :aspect process))`;
      - 武装 成员 → `(成员 :mod (武装-01 :aspect performance))`;
      - 竞赛 节目 → `(节目 :mod (竞赛-01 :aspect performance))`;
      - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`;
      - 攻击 命令 → `(命令 :mod (攻击-01))`; 国歌 演奏 指挥 → `(指挥 :mod (演奏-01 :ARG1 (国歌)))`;
      - 本地 制作 条款 → `(条款 :mod (制作-01 :place (本地)))`; 自制 新闻 节目 → `(节目 :ARG1-of (自制-01 :ARG0 company))`.
      - But 守节 守孝 行为, 建造 程序, 守节 妇女 and usually 收费 电视 (`(电视 :mod (收费))`) stayed word `:mod` nodes (`(行为 :mod (and (守节) (守孝)))`).
    - A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.
  - Light verb 进行 + an event noun → the noun is the predicate (并未 … 进行 关怀 → `(关怀-01 :polarity - :mod (并未) …)`; 再度 进行 改革 → `(改革-01 :mod (再度))`). 做出 决定 → `(决定-01 …)`. In the HK gold, 作 and 作出 stayed verbs: 作 弹性 工作 安排 → `(作-01 :ARG1 (安排-01 …))`; 作出 … 的 行为 → `(作出-01 :ARG1 (行为 …) :affectee X)`. 挑战 以 队制 形式 进行 → `(进行-04 :ARG0 (挑战赛) :manner (形式 :mod (队制)))`.
  - **有 + verb (亦 有 自制 节目) → the verb is the head.** Do not write have-91. The exception is 有了 掌握 (see above).
  - Progressive 正/正在 → no node; `:aspect activity`.
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01, 脱颖而出-01 …). Idioms used as attributes → `:mod` (德艺双馨).
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01, 放到-01, 考入-01.
- **开始/继续 + verb → the verb is the head and the aspectual verb hangs under it**: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))`. The TV-station and biography golds instead wrote `(继续-01 :ARG1 (限于-02 …))` and `(开始-01 :ARG0 X :ARG1 (播放-01 …))`; both forms are accepted.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`. 报名 参加 X → `(报名-01 :purpose (参加-01 …))`. 赴 国外 担任 评委 → `(赴-01 :purpose (担任-01 …))`. 有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`. 上报 礼部 奏请 旌表 → `(上报-01 :ARG2 礼部 :purpose (奏请-00 :ARG1 (旌表)))`. 前往 X 汲取 灵感 设计 Y → `(前往-01 :purpose (and (汲取-01) (设计-01)))`.
  - 运用 X 做 Y → `(运用-01 :ARG1 X :purpose Y)`: 运用 一万美元 的 预算 设计 系列; 运用 剩下 的 时间 完成 工作.
  - 有 N 美元 的 预算 和 N 天 的 时间 完成 作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 :ARG1-of (identity-91 :ARG2 duration))) :purpose (完成-01 :aspect performance))`. When each item has its own purpose (预算 购买 其他 布料 和 时间 完成 作品) → two have-91 under `and`, each with its own `:purpose`.
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument` (以 卫星 技术 引入 → `:instrument (技术 :mod (卫星))`). But 利用 别人 休息 的 时间 练习 X ， 学习 Y → `(利用-01 :ARG1 (时间 :duration-of (休息-01)) :purpose (练习-01) :purpose (学习-01) :mod (也))`, one 利用 with two purposes.
  - 透过 X ， 并 Y (by doing X, Y) → `(Y :purpose-of X)`: 评审们 透过 点出 优缺点 ， 并 选出 冠军 → `(选出-01 :purpose-of (点出-01 …))`.
  - 发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`. 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - 面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`.
  - "X 是 … Y ， 致力 于 Z" → `(and (identity-91 …) (致力于-01 :ARG0 X …))`.
  - A purpose 以 … at the end of the sentence attaches to the main verb: 计划 将 X 售予 Y ， 以 集中 发展 Z → `(计划-01 … :purpose (发展-05 :ARG1 Z :manner (集中)))`, not on 售.
  - A noun "used for / tool of" an event: 用于 表扬 … 的 奖励 → `(奖励 :purpose (表扬-01 …))`; 炫耀 地位 的 工具 → `(工具 :instrument-of (炫耀-01 …))`.
- **以 + a language, a signal, a channel or a TV system → `:medium`** (以 普通话 广播, 以 同一 讯号 播放, 以 粤语 … 等 语言 服务, 在 宽带 电视 系统 播放). Never `:manner` or `:instrument` for these. Choices joined by 、/和 (以 有线 电视 、 宽带 电视 和 卫星 电视 接收) → `or`. 通过 立法 (by means of legislation) → `:medium (立法-01)`.
- **以 X 形式/方式 → `:manner (形式 :mod X)` or `:manner X-event` (以 投票 方式 投选 → `:manner (投票-01 :ARG0 voters)`). Never identity-91 for these.** The negated form (不会 以 队制 形式 进行) was `(进行-04 :ARG1-of (have-manner-91 :ARG2 (队制) :polarity -))`.
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站, Lexus GS 汽车). A company name includes 游戏/集团/有限 公司. A named war or operation → `(war :name "1027" "行动")`.
  - A long committee title with a bracket is one name, brackets included: 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 → `(执委 :ARG3-of (have-org-role-91 :ARG2 (association :name "解放军" "艺术" "系列" "（" "音乐" "专业" "）" "资格" "评审")))`.
  - An abbreviation in brackets goes into the same name: 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`. In the Gaza gold, 简称 UNRWA → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - Quotation marks are not ops. Book-title marks 《 》 are kept as ops in the tabloid newspaper text, in news, in game titles and in TV programme titles (`:op1 "《" :op2 "都市" :op3 "有约" :op4 "》"`). Drop them elsewhere, including biographies (《 国歌法 》 → `(law :name "国歌法")`). The middle dot of a person's name as a separate token (海蒂 · 克隆) is dropped: `:op1 "海蒂" :op2 "克隆"`.
  - 以 「 X 」 的 名义 → `:mod (名义 :name (name :op1 (x-word) …))`. Not identity-91 and not a broadcast-program. A brand in 「 」 after its head (香水品牌 「 Surprise 」) → `(company "Surprise" :ARG1-of (identity-91 :ARG2 (品牌 :topic (香水) :possessor owner)))`.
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
  - **A named thing that is the subject of the first line (天桥 骄子 第十一季 是 … 节目 ， 在 … 由 美国 首播) carries the later predicates itself**: `(identity-91 :ARG1 (show … :ARG0-of (首播-01 …)) :ARG2 (节目 …))`. Do not hang 首播 under 节目.
- **Entity types:**
  - Languages (普通话, 粤语, 中文, 韩语) → language. Companies and TV stations → company. Channels and programs → broadcast-program. Shows, series, episodes, exhibitions (展演) and tours → show. Festivals and summer camps (管乐 节, 夏令营) → festival. Named titles of honour → award.
  - News media → newspaper (周报 → magazine; 美丽佳人 → magazine or publication). Facebook/Twitter → cultural-artifact. 维基百科 → organization. 天文台 → `(organization :name "天文台")`. A team in a show (梦之队) → organization.
  - 联合国 agencies and international NGOs → international-organization. Universities → university (the biography gold wrote school in one list). Societies and 学会 → association. 美术馆 → museum. A shopping mall → building.
  - 梵蒂冈 → country. 天主教 → religious-organization. 台湾, 中国 大陆, 加东/加西 → country-region. 加沙 → local-region. 欧洲 → continent.
  - Armed forces and army units (解放军 军乐团) → military or armed-organization. 纳粹 → political-party. Named earthquake → earthquake. Elections, exams, named operations and named historical movements (文化 大革命) → event.
  - Government bodies (国会, 铸币局, 气象署, 港府, 礼部, CRTC, 国务院, 全国 人大 常委会, 官方 in the archway gold) → government-organization; 全国 政协 → political-organization or government-organization. A plain 当局, 政府, 教育局, 教育部 usually stays a word node.
  - X 籍 (party membership) → `(political-party …)` as a modifier. 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality "澳大利亚"))`.
- **Persons, roles, pronouns:**
  - **An office with the title as the parent: `(title :ARG3-of (have-org-role-91 :ARG2 org))`, with no `:aspect` and no modal triple.** Every gold so far wrote it this way (美丽 佳人 杂志 时尚 专栏 总监 → `(总监 :mod (专栏 :mod (时尚)) :ARG3-of (have-org-role-91 :ARG2 (magazine …)))`; 美丽佳人 高级 时尚 编辑 → `(编辑 :mod (高级) :topic (时尚) :ARG3-of (have-org-role-91 :ARG2 magazine))`). Do not write have-org-role-92 for a title-headed noun; both runs did. `(holder :ARG1-of (have-org-role-92 :ARG2 org :ARG3 (title)))` is only for a person who holds the post. 教宗 → `:ARG3 (教宗)` with no ARG2. 该台 的 最大 股东 → `(股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod (该))) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最)))`.
  - **"他 (也) 是 A 委员 ， B 委员 ， C 主席" → one `(identity-91 :ARG1 person :ARG2 (and (委员 :ARG3-of (have-org-role-91 :ARG2 A)) (委员 :ARG3-of …) (主席 …)))`.** Do not write one have-org-role per post with the person as ARG1. "X 是 A、B 等 大学 的 兼职 教授" → `(identity-91 :ARG1 X :ARG2 (教授 :mod (兼职) :place (大学 :example (and A B (等)))))`.
  - 任/先后 任 A、B、C (a series of posts) → `(任-01 :ARG1 (consecutive A B C) :mod (先后))`, each post with `:ARG3-of` the shared have-org-role-91.
  - Kinship → `have-rel-role-92 :ARG2 Y :ARG3 (妻子)` (章小蕙 之父 → `:ARG3 (父)`). 姊妹台 → `(identity-91 :ARG2 (姊妹台 :possessor other-station))`. Professional apposition → `have-role-91 :ARG3`; other appositions → identity-91 (超级 名模 海蒂·克隆 → `(individual-person … :ARG1-of (identity-91 :ARG2 (名模 :mod (超级))))`). 守节 寡妇 廖黄氏 → `(person "廖黄氏" :mod (寡妇 :mod (守节)))` also occurred. A biography opening "X ， 山东 日照 人 ， … 指挥家 ， … 指挥 ， …" → a top `and` of one identity-91 per apposition.
  - **"X 的 自制 新闻 节目 《 Y 》" → the named entity is the head**: `(show "晚间" "新闻" :ARG1-of (identity-91 :ARG2 (节目 …)))`, and later mentions refer to the show.
  - X 旗下 的 公司 → `(company :mod (旗下) :possessor X)`.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`; `individual-person` with the same attributes also occurred. 他们 → plural. 我们 → 1st plural. 咱/咱们 → `:refer-person incl`.
    - 幼年 的 他 → `(person :mod (幼年) …)`.
    - Non-human 它/此/这/之 → thing, or the clause variable. A pronoun whose referent is in the same sentence is that referent's variable. 其 系列 in a sentence whose owner is not named → `(系列 :mod (其))`.
  - 两人 → `(人 :quant 2)`. X 等 人 → `:example (and X (等))`. "X 之一" → include-91.
  - "遇难者 中 1 人 为 A ， 1 人 来自 B …" → `(include-91 :ARG1 (and (person :quant 1 …) …) :ARG2 (遇难者))`.
  - An indefinite 多少/什么/任何 that is not a question stays a word node. `umr-unknown` only in real questions.
  - Agent nouns: keep single tokens whole (工作者, 考生, 网民, 幸存者, 遇难者, 优胜者). Split two-token phrases (同性恋 者 → `(者 :mod (同性恋))`). 工作 人员 → `(人员 :ARG0-of (工作-01))`. 主要 建议 人 → `(人 :ARG0-of (建议-01 …) :mod (主要))`. 优胜 的 两位 设计师 → `(优胜者 :quant 2 :unit (位))`.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 本集, 每队, 时装周, 坏事, 首款, 邻国, 剧中, 俯视图, 陋习, 省内, 旧址, 视唱练耳.
  - Subject-field modifiers → `:mod` in most golds; the season-summary gold wrote `:topic` for the field of a person or institution: 缝纫 助手 → `(助手 :topic (缝纫))`, 时尚 编辑 → `:topic`, 乒乓 社交 俱乐部 → `(俱乐部 :topic (社交 :mod (乒乓)))`, 毕业 晚会 → `(晚会 :topic (毕业))`, 秋装 系列 → `:topic`. Subject matter (庆典 活动, 有关 X 的 记载 → `(记载 :topic X)`) → `:topic`. 历史 of X / 温哥华 的 世界 电视 → `:mod` also occurred.
  - Stative adjectives with an entry are events: 奇怪-01, 严重-01, 大-01, 著名-01, 知名-01, 众多-01, 异常-01, 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01, 有限-01, 朴实-01, 大方-01. Words with no entry as predicates → have-mod-91 (乐谱 版本 不 统一 → `(have-mod-91 :ARG0 (版本 …) :ARG1 (统一) :polarity -)`; 两队 人数 不均 → `(have-mod-91 :ARG0 (人数 …) :ARG2 (不均))`).
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 有名, 显赫, 富有, 知名 演员, 高级).
    - Adjectives joined by 、 and 甚至 (不尊重 、 亵渎 甚至 侮辱 的 行为) → `or`, with `:mod (甚至)` on the last.
  - **Degree words: write the word as a node.** 非常 看重 → `:degree (非常)`; 极为 普遍 → `(普遍-01 :degree (极为))`; 很 低 → `:mod (很)`. Do not write `:degree intensifier/downtoner` (one exception: 太 不 应该 → `(have-mod-91 :ARG1 (应该 :degree intensifier))` in the biography gold).
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`; 最 早 的 记载 → `(记载 :mod (早 :degree (最)))` also occurred.
  - 超过/不到 + a quantity: `(超过-01 :ARG1 (temporal-quantity …))`; `:mod (超过)` also occurred. 不到 → `(到-01 :polarity -)`. 不足 一天 的 时间 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`. 至少/总共 N → `:mod (至少)`.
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
  - Several clauses told together (被 告知 A ， 但 鉴于 B ， C ， 而 D) → one 告知-01 whose content is an `and` of the clauses.
- **Discourse connectives:**
  - **因为/由于 X ，所以 Y and 因 X 而 Y → `(have-cause-91 :ARG1 Y :ARG2 X)` in the archway gold; the biography gold wrote `(have-reason-91 :ARG1 Y :ARG2 X)`** for a person's situation explained by his acts or circumstances (因 曾 担任 … 而 知名; 因为 咳嗽 … 而 没能 入选; 由于 当年 处于 … 时期 ， 学员 只有 …). Use have-reason-91 when the cause explains a person's status or outcome, and have-cause-91 for physical or historical causation. Never write `:reason` on Y for these; both runs did.
    - A 由于 B 而 C ，所以 D → `(have-cause-91 :ARG1 D :ARG2 (consecutive B C))`.
    - X 是 因为 A 而 衍生 的 产物 → `(identity-91 :ARG1 X :ARG2 (产物) :cause A)`.
    - X 是 Y ， 理应 Z ， 所以 W → `(have-reason-91 :ARG1 W :ARG2 (have-reason-91 :ARG1 Z :ARG2 (and identity identity)))`.
    - **鉴于 X (的 关系) ， Y → `(Y … :ARG1-of (have-reason-91 :ARG2 X))`** in the season-summary gold (鉴于 只有 3 人 晋身 时装周 关系, 鉴于 本季 为 团体 赛季); `:reason X` also occurred once. Drop 关系.
  - A 致使 B → `(have-cause-91 :ARG1 B :ARG2 A)`.
  - 因/因为 X with no 所以 or 而, inside a clause → `(Y :cause X)` or `:reason X` (因为 咳嗽 导致 … → `(exist-91 … :reason (咳嗽-01))`).
  - Keep 导致/造成 as the root verb (ARG1 cause, ARG2 result). As a relative: 因 X 而 导致 的 意外 → `(意外 :ARG1-of (导致-01 :ARG0 X))`.
  - 受 X 影响 → `:cause (影响-01 :ARG0 X)`.
  - Consequences listed right after an event → `(event :cause-of (and …))`.
  - **因此 / 有见于 / 见 X → `have-reason-91`**: ARG1 the result clause(s), ARG2 the reason clause(s).
    - A ， 并 B ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 …) :ARG2 (and A B))`. Never write `:reason (thing)` when the cause is in the same sentence.
    - Use `:reason (thing)` only when the cause is in the previous sentence (为此).
  - **but-91: the clause after 但/然而/不过/还是 is `:ARG2`.**
    - A sentence-initial 不过/但/然而 → `(but-91 :ARG2 whole-sentence)`, with no ARG1. The season-summary gold instead dropped 但 (sentence-initial, and inside the content of 告知) and wrote a plain `and`.
    - **"A ， 但 B" inside one sentence → `(but-91 :ARG1 A :ARG2 B)` as the root.** Never `(and A (but-91 :ARG2 B))`; run 1 did this twice. 虽然 X ，但 Y → the same; :op1/:op2 also occurred.
    - 即使 X ， (还是) Y → `(but-91 :ARG1 X :ARG2 Y)`.
  - 尽管 X (after the main clause) → `(have-concession-91 :ARG1 main :ARG2 X)` or `:concession X`.
  - **Parallel clauses with 而 / 则 / 而 … 则 → `and`.** This holds even when the clauses describe different things (原属 A 的 牌照 改组 为 X ， 而 原属 B 的 … 则 改组 为 Y; 工作日 … 一 小时 ， 周末 则 为 半小时; 韩语 节目 … ， 越南语 节目 则 …).
    - Do not use `contrast-91` for these; the runs did, the gold did not.
    - The archway gold wrote `and-contrast` for "一般 为 X ， 少数 则 为 Y".
    - A general clause followed by its specifics (两台 随后 亦 进行 改组 ： A ， 而 B) → a flat `and` of the general event and each specific.
    - Drop 则. 却 was kept as `:mod (却)` in the season-summary gold. 而是/而非 → `and-but`. 不仅 A ， (而且/并) B → `(and (A :mod (不仅)) B)`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`.
  - Purpose 为/为了/以/用以 X → `:purpose`.
  - **除了 X 外 ， Y → `(subtract-91 :ARG1 Y :ARG2 X)` as the root.** Not a `:subtraction` role on Y.
  - **例如/如 at the start of a sentence → `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)`.** The archway gold had ARG1 implicit-predicate, coreferent with the previous sentence's event; earlier golds left out ARG1. A ， 如 B 、 C 、 D (inside a sentence) → `(A :example (and B C D))`.
  - …，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))`, `(whole :example …)` or `(whole :ARG0-of (包括-01 :ARG1 (and A B …)))` (TV-station gold). A sentence-initial "其他 有名 的 X 包括 A 和 B" kept 包括-01 inside have-example-91. X ： A 、 B 、 C (a list after a colon) → `(X :ARG1-of (include-91 :ARG2 (and A B C)))`. X 当中 包含 A 、 B → `(X :ARG0-of (包含-01 :ARG1 (and A B)))`. 其 系列 当中 的 3 款 设计 → `(设计 … :ARG1-of (include-91 :ARG2 (系列 …)))`.
    - X 等 Y → `(Y :example (and X … (等)))`, not include-91. Inside an identity: 为 “钦旌节孝” 等 → `:ARG2 (have-example-91 :ARG1 subject :ARG2 (钦旌节孝))`. 以 A、B 和 C 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and A B C (等))))`.
  - 此外/另外/同时 at the start of a sentence → usually dropped.
  - **`consecutive`**: for plot and incident narration, explicit procedures (查访 后 报告 ， 然后 上报), "A ， 结果 B" (梦之队 可 选择 … ， 结果 选择 了 X → `(consecutive (选择-01 …) (选择-01 … :mod (结果)))`), **and the life events of a biography** (当选 … ， 从此 进入 政界 ， 并于 2013 年 连任; 自办 学会 ， 并 被 推举 为 主席; 通过 体检 ， 并 … 考入; 考入 … 之后 ， 才 开始 学习; 先后 任 … ， 出任 … ， 至 … 不再 担任; 提出 提案 ， 成为 建议 人). Both runs wrote `and` for these. In encyclopedia and history text about an institution, a chain of events with 并/再/随后/遂 (申请 … ， 并于 … 获批 ， 再 于 … 启播) → `and`. The steps of one challenge in a season summary (运用 X 设计 A ， 并 运用 A 设计 B; 为 模特儿 试衣 ， 与 造型师 讨论 …) → `and`.
  - Between nouns: 和/及/、 → `and`; 或 → `or`. A list of alternative places for one recurring act (在 婚丧 、 商业 活动 中 播放) → `or`.
  - "A 和 B 的 Y" with different owners (中央 电视台 和 TVBS 的 新闻节目) → `(and (Y :possessor A) (Y :possessor B))`.
- **Adverbs:**
  - Usually drop 并, 则, 就, 便, 终于 (终于 立法 → `:temporal (终于)` occurred). The season-summary gold kept 并 as `:mod (并)` on a few clauses (节目组 并 事先 分为 两队); dropping it is acceptable.
  - **Keep these as `:mod (word)`**: 亦, 也, 遂, 都, 又, 已/已经, 曾, 才, 同样, 甚至, 却, 只/只能/只有/仅 (整个 高密 只有 8 个 名额 → `(exist-91 … :mod (只))`; 只有 3 人 → `(人 :quant 3 :mod (只有))`), 均, 仍然/仍, 一度, 全面, 全员, 原本, 原, 本人, 其实, 并未, 分别, 重点, 先后, 成功 (成功 考入 → `(考入-01 :mod (成功))`, not 成功-01), 连续, 不仅, 险 (险 被 淘汰), 结果, and the repetition words 重新, 再次, 再度. 一直 in a negated clause (一直 未能 启播) → `:mod`.
    - 亦/也/都 were kept in every clause of the TV-station gold, in the biography gold (也 会 利用, 也 存在) and in the season-summary gold (所有 挑战赛 都 会 … 进行 → `:mod (都)`), and the runs dropped most of them. 还 was kept as `:mod` in the archway gold and dropped in others.
    - Do not write `:frequency` or `:manner` for 重新/再次/再度 in general (再次 体检 → `:frequency (再次)` occurred in the biography gold).
  - Time words → `:temporal` (最终, 后来, 当时, 随后, 后续, 近期, 事先, 过去, 立刻, 最后, 不久, 同时).
  - Manner words → `:manner` (亲自, 亲, 公开, 逐步, 逐渐, 直接, 及时, 适度, 强制, 一并, 一同, 正面, 稳定, 精确, 清楚, 大肆, 轮流, 随意, 顺利).
  - Frequency words (经常, 通常, 每天, 多次) → `:frequency` (`:mod` also occurred).
  - 所有/每 → `:quant (所有)` in the season-summary gold (所有 挑战赛, 所有 设计师); 每位 设计师 → `:mod (每位)`.
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)`. With an event noun or an abstract thing → drop the 中/上 (在 牌照 上 加入 → `:ARG2 (牌照)`; 于 听证会 上 → `:place (听证会)`; 在 历史 上 → `:place (历史)`; 在 本次 挑战 中 → `:place (挑战 :mod (本次))`). 牌坊 上 → `:place (牌坊 :direction (上))` also occurred.
  - A sentence-initial 本次 挑战 (topic: in this challenge) → `:place (挑战 :mod (本次))` on the main event (the season-summary gold put it on the designed act or the have-91, not on 须). 本次 挑战 的 材料 → `(材料 :place (挑战 …))`.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A part of a place or object → `(part :part whole)`, e.g. `(港口 :part (北部 :part (加沙)))`. 车队 的 7 名 工作者 → `(工作者 :part (车队))`. 杂志 内页 → `(内页 :part (杂志))`; 杂志 封面 → `(封面 :part (杂志))`.
  - X 被 Y 的 位置 → `(位置 :place-of (Y-event …))`.
  - Moving to a place → `:goal`. 从 X 迁至 Y → `(迁至-01 :ARG1 … :ARG2 Y :source X)`. 联同 X 迁至 → `:companion X`. 从 海外 购入 → `:place (海外)`. 联同 X 担任/前往/胜出 → `:companion X`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是 → identity-91 with `:polarity -`.
    - "A 为 B 的 一种 ， 是 C" (two predications on one subject) → identity-91 nested: `(identity-91 :ARG1 (identity-91 :ARG1 A :ARG2 B) :ARG2 C)`; `and` is the fallback. "国歌 是 A 、 是 B" → `(and (identity-91 :ARG1 国歌 :ARG2 A) (identity-91 :ARG1 国歌 :ARG2 B))`.
    - "X 设有 两条 频道 ， 分别 是 A 和 B" → `(频道 :ARG1-of (identity-91 :ARG2 (and A B)))` inside the 设有 clause.
    - "X 是 由 A 设计 的 Y" → the verb is the root.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
    - The 机会 to do X → `(机会 :ARG1-of (identity-91 :ARG2 X-event))`.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)`. 价值 N 的 X → `(X :ARG0-of (价值-01 :ARG1 money))`.
  - **有/拥有 with an owner → have-91 (`(have-91 :ARG0 军队 :ARG1 (and 盟友 资源))`), never exist-91, 有-03 or 拥有-01.** But 有 + verb → the verb (see the light verbs). 学员 只有 … 时间 → `(have-91 :ARG0 学员 :ARG1 (时间 …))`. The golds number have-91 inconsistently (ARG0/ARG1 or ARG1/ARG2); keep the specification's ARG1 possessor, ARG2 possessum.
  - exist-91 for:
    - a place with something in it: 台金 地区 内 有 至少 10 座 X; 湖南省 至少 有 1 座; 国歌 中 有 中国 故事 → `(exist-91 :ARG1 (中 :op1 国歌) :ARG2 (故事 …))`; 在 … 方面 没有 统一 标准;
    - "A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`.
  - 有 学校/有 学生/有 学者 (some) → `(学校 :quant (有))` or no node, with no have/exist node. 本季 有 16 位 设计师 争取 … → `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :temporal (本季))`.
  - Passive 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)`. 获 X 批准/发放 → the agent goes on that verb. 被 X 聘为 Y → `(聘-01 :ARG0 X :ARG1 person :ARG2 Y)`. 由 X 穿着 → `(穿-01 :ARG0 X :ARG1 thing)`.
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
  - 此/这/该/这种/这场/这次/本次 X → `(X :mod (word))`. 这座 牌坊 → `(牌坊 :mod (这) :unit (座))`. 这些 现象 → `:mod`/`:quant (这些)`.
  - X 的 Y → `(Y :possessor-of X)`. This inverted form is in four golds. `(Y :possessor X)` occurred in older golds, throughout the TV-station gold, in the biography gold (他 的 努力, 我们 的 国歌) and in the season-summary gold (其 系列).
  - Members → `:part`. Body parts → `:part-of`. A station's channels → `(频道 :part-of station)` or `:possessor`. A team and its members: 梦之队 的 设计师 → `(设计师 :part (organization "梦之队"))`; 保持真我队 的 两名 队员 → `(队员 … :part-of (organization …))`; 两队 人数 → `(人数 :part (队 :quant 2))`.
- **Aspect:** never use `achievement`.
  - A single completed event, including a purpose or a historical event (表扬, 兴建, 执政 in history, 设 总部/分部 when founded) → `performance`.
    - **Biography and season summary: almost every event is `performance`**: purposes (招生, 参加, 推广, 普及, 体检, 完成 作品, 购买 布料, 汲取 灵感, 找寻 灵感), the act required by 须 (设计 a garment), the examples in a list of misdeeds (改变, 嬉笑, 打闹, 播放, 演唱, 使用), 担任 评委 and 担任 评审 in one season, 带队, 演出, 举办 讲座, 学习 音乐 in childhood, 加入 a team, 竞赛 节目, 有关 时装 设计 → 设计-01 performance, 晋身 时装周, 协助 完成, 指导. Both runs wrote `process`, `activity` or `habitual` for these; avoid those three unless the text marks repetition explicitly (连续 十年 都 提出 → habitual or performance). 立法-01 → process.
    - The exceptions in the season-summary gold: 淘汰-01 and 豁免-01 inside 豁免权 → `process`; 宣传-01, 拍摄-01, 出席-01 under 用作 → `process`.
  - Ongoing → `activity`.
  - States, identity, have-91/exist-91, 须-01, 认为, 见, holding a post (任, 现任, 出任, 担任 a post, 不再, 连任), 知名, 掌控 (a procedure), 用作, 包含, 价值, 剩下 → `state`.
    - Scene descriptions with 着/著, 降 暴雨, 维持, 被 困, 限于 and statements of results are also `state`.
  - Customary acts, policies, rules and regular broadcasting (播放 节目, 广播, 回放, 轮流 担任) → `habitual`.
  - Attempts and plans (计划), self-study (自学), joining a team (参加 宣传队) → `endeavor`. Unfinished movement → `endeavor`. The 让 under 呼吁 → endeavor.
  - 水浸, 倾泻, 增加, and the planned content of 计划 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`. An era word node does not need one.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :overlap X)` or `(date :contained X)`.
  - Generic or permanent states → `(present-reference :overlap X)` or `(document-creation-time :overlap X)`. States still true now → `(document-creation-time :overlap X)` (天桥 骄子 第十一季 是 … 节目 → `(document-creation-time :overlap identity-91)`).
  - **Encyclopedia and history text: give almost every event its own triple with document-creation-time** (`:before` for past events, `:overlap` for present states). Add only a few intra-sentence links (X 后 Y, a purpose). Do not chain every event of the sentence with `:overlap`; the runs did, the gold did not.
    - A sentence with no date may be linked to the main event of the previous sentence (`(s14 计划 :overlap s15 计划)`).
  - Biography: a dated event gets only `(date :overlap event)`; the other clauses link to the main clause of their sentence; undated sentences get `(document-creation-time :before main)`.
  - News: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it. Plot summaries, season summaries and incident narration: anchor each sentence's main event with `(document-creation-time :before main)` and link the other events of the sentence to it; a prize won at the end of a challenge comes after the work (`(have-91 :after 获得-01)`).
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`;
    - a `:temporal` event → `(X :contained main)`;
    - a purpose → `(main :overlap sub)`, or `(main :after sub)`;
    - reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 9. The current notes already hold what you wrote from the earlier parts.

## Practice document 15 (zh-t0001)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。
2	该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。
3	该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。
4	目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。
5	由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。
6	《 世界 新闻 周报 》 创刊 于 1979 年 。
7	创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 印刷机 ， 于是 创立 了 黑白 版面 的 《 世界 新闻 周报 》 ， 容纳 那些 不 符合 《 国家 询问 报 》 标准 的 文章 。
8	黑白 印刷 也 成 了 该刊 的 特色 。
9	在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。
10	不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。
11	2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。
12	虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大部分 的 报导 都 以 博君一笑 为 目的 。
13	他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复 出现 的 虚拟 人物 如 蝙蝠 男孩 、 外星人 P ' Lod 等 。
14	其中 最大宗 可 算是 外星人 地球 活动 。
15	美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。
16	2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 年 也 靠 外星人 背书 当选 。
17	不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。
18	如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。
19	为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。
20	该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。
21	某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。
22	在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽略 」 的 怪异 「 新闻 事件 」 。
23	据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。
24	不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 新闻 常见 用语 。
25	该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 另一半 纯粹 把 这些 新闻 当 笑话 看 的 读者 。
26	一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把 侏儒 看成 了 鸡 」 ， 虽然 完全 是 虚构 的 ， 可是 必须 写成 似乎 有 那么回事 。
27	在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。
28	不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。
29	由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 ， 特别 是 关于 外星人 飞碟 的 假 报导 。
30	其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。
31	该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。
32	此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 之一 。
33	该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。
34	《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。
35	据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 的 兴趣 ， 已故 教宗 若望 · 保禄 二世 还 曾 请求 看 照片 。
36	《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 时 ， 竟 意外 地 看到 有 4 架 「 二战 」 时期 失踪 的 美国 轰炸机 在 火星 空域 编队 飞行 。
37	《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。
38	该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。
39	该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。
40	《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ， 龇牙裂嘴 的 表情 更 吓坏 许多 人 ， 虽然 NASA 坚称 一切 纯属 巧合 ， 但 许多 专家 和 独立 观测员 一致 认为 ， 这是 世界 末日 即将 来临 的 强大 预兆 ！
41	尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的 宗教 人物 。
42	《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术 现代人 还 达 不到 ， 只有 外星人 可以 制造 出来 。 于是 引起 轩然大波 。
43	俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结果 竟 在 拿破仑 头骨 中 发现 了 一枚 无法 解释 的 神秘 芯片 。
44	《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 ， 停放 着 一架 美国 二战 时期 的 重型 轰炸机 。
45	这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。
46	据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 。
47	然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。
48	环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 的 犹太人 派发 签证 ， 因而 遭到 犹太人 的 诅咒 。
49	《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 ， 专门 在 夜总会 和 酒吧 勾引 美国 大兵 ， 以 传播 世纪 绝症 给 他们 ， 以 削弱 美军 战力 。
50	《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 ， 许多 网络 媒体 也 跟进 报导 。
51	新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 进入 白宫 引诱 布什总统 ， 而 幕后 的 操作者 可能 是 美国 民主党 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / identity-91
    :ARG1 (s1b / newspaper
        :name (s1c / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG2 (s1d / 小报
        :quant 1
        :unit (s1e / 份)
        :mod (s1f / 超市)
        :mod (s1g / country
            :name (s1h / name :op1 "美国"))
        :ARG0-of (s1i / 停止-01
            :ARG1 (s1j / 发行-01
                :ARG0 s1b
                :aspect habitual)
            :aspect performance)
        :ARG1-of (s1k / 闻名-01
            :reason (s1l / 报导-01
                :ARG0 s1b
                :ARG1 (s1m / and
                    :op1 (s1n / 奇闻)
                    :op2 (s1o / 轶事)
                    :op3 (s1p / 传奇
                        :mod (s1q / 都)
                        :mod (s1r / 会))
                    :op4 (s1s / 新闻
                        :mod (s1t / 恶搞)))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 综合-01
        :ARG0 (s2c / 周报
            :mod (s2d / 该))
        :ARG1 (s2e / and
            :op1 (s2f / 新闻
                :mod (s2g / 各式各样)
                :mod (s2h / 奇怪))
            :op2 (s2i / 专栏))
        :aspect habitual)
    :op2 (s2j / 经-01
        :polarity -
        :ARG1 (s2k / 内容
            :quant (s2l / 许多)
            :mod (s2m / 其中))
        :ARG2 (s2n / 程序
            :mod (s2o / 一般)
            :topic (s2p / 新闻)
            :topic (s2q / 查证-01
                :aspect process))
        :aspect habitual))

# ::snt 3
# sentence level graph:
(s3a / 拥有-01
    :ARG0 (s3b / 周报
        :mod (s3c / 该))
    :ARG1 (s3d / 节目
        :quant 1
        :unit (s3e / 个)
        :medium (s3f / 电视)
        :ARG0-of (s3g / 属-02
            :ARG1 s3b
            :aspect state))
    :duration (s3h / 短暂)
    :mod (s3i / 曾经)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / but-91
    :ARG1 (s4b / 停刊-01
        :ARG0 (s4c / 纸本
            :part-of (s4d / newspaper
                :name (s4e / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :temporal (s4f / 目前)
        :aspect performance)
    :ARG2 (s4g / 继续-01
        :ARG0 s4d
        :ARG1 (s4h / 发行-01
            :ARG0 s4d
            :ARG1 (s4i / 网络版
                :part-of s4d)
            :aspect habitual)
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5a / 称为-01
    :ARG1 (s5b / 周报
        :mod (s5c / 该))
    :ARG2 (s5d / 报纸
        :place (s5e / 上
            :op1 (s5f / 历史
                :mod (s5g / country
                    :name (s5h / name :op1 "美国"))))
        :ARG1-of (s5i / have-degree-91
            :ARG2 (s5j / 富-01
                :ARG1 (s5k / 创意)
                :aspect state)
            :ARG3 (s5l / 最)))
    :reason (s5m / 内容
        :possessor s5b
        :mod (s5n / 荒诞不经))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / 创刊-01
    :ARG0 (s6b / newspaper
        :name (s6c / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :temporal (s6d / date-entity
        :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / have-reason-91
    :ARG1 (s7b / 创立-01
        :ARG0 (s7c / individual-person
            :name (s7d / name :op1 "格内洛索" :op2 "·" :op3 "波普")
            :ARG1-of (s7e / have-org-role-91
                :ARG3 (s7f / 创始人)))
        :ARG1 (s7g / newspaper
            :name (s7h / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
            :part (s7i / 版面
                :mod (s7j / 黑白)))
        :purpose (s7k / 运用-01
            :ARG0 s7c
            :ARG1 (s7l / 印刷机
                :mod (s7m / 黑白)
                :ARG1-of (s7n / 遗留-01
                    :aspect state))
            :degree intensifier
            :aspect process)
        :purpose (s7o / 容纳-01
            :ARG0 s7g
            :ARG1 (s7p / 文章
                :mod (s7q / 那些)
                :ARG0-of (s7r / 符合-01
                    :polarity -
                    :ARG1 (s7s / 标准
                        :possessor (s7t / newspaper
                            :name (s7u / name :op1 "《" :op2 "国家" :op3 "询问" :op4 "报" :op5 "》")
                            :ARG1-of (s7aa / identity-91
                                :ARG2 (s7ab / 小报
                                    :mod (s7ac / 八卦)))))
                    :aspect state))
            :aspect process)
        :aspect performance)
    :ARG2 (s7v / 改为-01
        :ARG1 (s7w / 版面
            :mod (s7x / 黑白)
            :part-of s7t)
        :ARG2 (s7y / 版面
            :mod (s7z / 彩色))
        :aspect process))

# ::snt 8
# sentence level graph:
(s8a / 成-01
    :ARG1 (s8b / 印刷-01
        :mod (s8c / 黑白)
        :aspect habitual)
    :ARG2 (s8d / 特色
        :possessor (s8e / 刊
            :mod (s8f / 该)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 达到-01
    :ARG0 (s9b / 量
        :quant-of (s9c / 发行-01
            :ARG1 (s9d / newspaper
                :name (s9h / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
            :aspect habitual))
    :ARG1 (s9e / numerical-quantity
        :quant 1200000
        :unit (s9f / 份))
    :temporal (s9g / date-entity
        :era 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / 跌-01
    :ARG1 (s10b / 量
        :quant-of (s10c / 发行-01
            :ARG1 (s10d / 刊
                :mod (s10e / 该))
            :aspect habitual))
    :ARG2 (s10f / numerical-quantity
        :quant 83000
        :unit (s10g / 份))
    :temporal (s10h / date-entity
        :year 2007)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / but-91
    :ARG1 (s11b / 停止-01
        :ARG0 (s11c / company
            :name (s11d / name :op1 "美国" :op2 "媒体" :op3 "公司")
            :ARG1-of (s11e / identity-91
                :ARG2 (s11f / 公司
                    :mod (s11g / 母))))
        :ARG1 (s11h / 发行-01
            :ARG1 (s11i / newspaper
                :name (s11j / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
            :aspect habitual)
        :temporal (s11k / date-entity
            :year 2007
            :month 7)
        :aspect performance)
    :ARG2 (s11l / 继续-01
        :ARG1 (s11m / 生存-01
            :ARG0 (s11n / 网络版
                :part-of s11i)
            :aspect state)
        :aspect activity))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / but-91
        :ARG1 (s12c / 宣称-01
            :ARG0 (s12d / newspaper
                :name (s12e / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
            :ARG1 (s12f / 真实-01
                :ARG0 (s12g / 报导-01
                    :ARG0 s12d
                    :aspect habitual)
                :quote s12c
                :aspect state)
            :aspect performance)
        :ARG2 (s12h / identity-91
            :ARG1 (s12i / 目的
                :purpose-of (s12j / 报导-01
                    :ARG0 s12d
                    :quant (s12k / 大部分)
                    :aspect habitual))
            :ARG2 (s12l / 博君一笑)
            :aspect state))
    :op2 (s12m / identity-91
        :ARG1 (s12n / 标语
            :possessor s12d)
        :ARG2 (s12o / 报导-01
            :ARG0 s12d
            :ARG1 (s12p / 事实)
            :mod (s12q / 只)
            :aspect habitual)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 报导-01
        :ARG0 (s13c / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s13d / 题材
            :example (s13e / and
                :op1 (s13f / 外星人)
                :op2 (s13g / 航天员
                    :mod (s13h / 古代))
                :op3 (s13i / 旅行
                    :mod (s13j / 时间))
                :op4 (s13k / 大脚)
                :op5 (s13l / 欧帕兹)
                :op6 (s13m / 等)))
        :frequency (s13n / 经常)
        :aspect habitual)
    :op2 (s13o / 创造-01
        :ARG0 s13c
        :ARG1 (s13p / 人物
            :quant (s13q / 一些)
            :mod (s13r / 虚拟)
            :ARG0-of (s13s / 出现-01
                :place (s13t / 中
                    :op1 (s13u / 新闻
                        :possessor s13c))
                :frequency (s13v / 重复)
                :aspect habitual)
            :example (s13w / and
                :op1 (s13x / 男孩
                    :mod (s13y / 蝙蝠))
                :op2 (s13z / person
                    :name (s13aa / name :op1 "P" :op2 "'" :op3 "Lod")
                    :ARG1-of (s13ab / identity-91
                        :ARG2 (s13ac / 外星人)))
                :op3 (s13ad / 等)))
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 算是-01
    :ARG1 (s14b / 最大宗
        :mod (s14c / 其中))
    :ARG2 (s14d / 活动-01
        :ARG0 (s14e / 外星人)
        :place (s14f / planet
            :name (s14g / name :op1 "地球"))
        :aspect habitual)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / consecutive
    :op1 (s15b / 指-02
        :ARG1 (s15c / 有-03
            :ARG0 (s15d / and
                :op1 (s15e / individual-person
                    :name (s15f / name :op1 "希拉里" :op2 "·" :op3 "克林顿")
                    :ARG1-of (s15g / have-rel-role-91
                        :ARG3 (s15h / 第一夫人
                            :mod (s15i / 前)
                            :place (s15j / country
                                :name (s15k / name :op1 "美国")))))
                :op2 (s15l / person
                    :name (s15m / name :op1 "P" :op2 "'" :op3 "Lod")
                    :ARG1-of (s15n / identity-91
                        :ARG2 (s15o / 外星人))))
            :ARG1 (s15p / 关系
                :mod (s15q / 暧昧))
            :quote s15b
            :aspect state)
        :aspect performance)
    :op2 (s15r / 领养-00
        :ARG0 s15e
        :ARG1 (s15s / 宝宝
            :mod (s15t / 外星))
        :temporal (s15u / 后来)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 报导-01
        :ARG0 (s16c / 刊
            :mod (s16d / 该))
        :ARG1 (s16e / 支持-01
            :ARG0 (s16f / 外星人)
            :ARG1 (s16g / 当-01
                :ARG0 (s16h / individual-person
                    :name (s16i / name :op1 "布什"))
                :ARG1 (s16j / 总统)
                :aspect state)
            :quote s16b
            :aspect state)
        :temporal (s16k / event
            :name (s16l / name :op1 "2000" :op2 "年" :op3 "总统大选"))
        :aspect performance)
    :op2 (s16m / 注销-00
        :ARG0 s16c
        :ARG1 (s16n / 照片
            :mod (s16o / 合成)
            :ARG1-of (s16p / 握手-01
                :ARG0 (s16q / 方
                    :quant 2)
                :aspect performance))
        :aspect performance)
    :op3 (s16r / 指-02
        :ARG0 s16c
        :ARG1 (s16s / 当选-01
            :ARG1 (s16t / individual-person
                :name (s16u / name :op1 "柯林顿"))
            :temporal (s16v / date-entity
                :year 1992)
            :manner (s16w / 背书-00
                :ARG0 (s16x / 外星人)
                :aspect performance)
            :quote s16r
            :aspect performance)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17b / 荒唐-01
        :ARG0 (s17c / 内容
            :part-of (s17d / 周报))
        :aspect state)
    :ARG2 (s17e / 有-06
        :ARG0 (s17f / 编辑
            :ARG3-of (s17g / have-org-role-91
                :ARG2 s17d))
        :ARG1 (s17h / 点出-01
            :ARG0 s17f
            :ARG1 (s17i / and
                :op1 (s17j / 荒谬-01
                    :ARG0 (s17k / 新闻
                        :mod (s17l / 真实))
                    :aspect state)
                :op2 (s17m / 可笑-01
                    :ARG0 s17k
                    :aspect state))
            :place (s17n / 标题)
            :aspect performance)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / have-example-91
    :ARG1 (s18b / implicit-predicate)
    :ARG2 (s18c / 刊登-01
        :ARG0 (s18d / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s18e / 位置
            :mod (s18f / 显著))
        :ARG2 (s18g / publication
            :name (s18h / name :op1 "「" :op2 "苏联" :op3 "复制" :op4 "一万个" :op5 "希特勒" :op6 "」")
            :quant 1
            :unit (s18i / 篇))
        :temporal (s18j / 争论-01
            :ARG0 (s18k / 全世界)
            :ARG1 (s18l / 问题
                :mod (s18m / 道德)
                :topic (s18n / 复制人))
            :aspect activity)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19a / 报导-01
    :ARG0 (s19b / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s19c / publication
        :name (s19d / name :op1 "「" :op2 "美国" :op3 "买通" :op4 "外星人" :op5 "去" :op6 "追杀" :op7 "宾拉登" :op8 "」")
        :quant 1
        :unit (s19e / 篇))
    :purpose (s19f / 讽刺-01
        :ARG0 s19b
        :ARG1 (s19g / 政策
            :topic (s19h / 外交)
            :mod (s19i / country
                :name (s19j / name :op1 "美国")))
        :aspect process)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / 贴到-01
    :ARG0 (s20b / 者
        :ARG0-of (s20c / 好事-00
            :aspect habitual))
    :ARG1 (s20d / 新闻
        :quant 1
        :unit (s20e / 篇)
        :part-of (s20f / 刊
            :mod (s20g / 该))
        :ARG1-of (s20h / identity-91
            :ARG2 (s20i / publication
                :name (s20j / name :op1 "「" :op2 "12" :op3 "位" :op4 "美国" :op5 "参议员" :op6 "是" :op7 "外星人" :op8 "！" :op9 "」"))))
    :ARG2 (s20k / 墙上
        :part-of (s20l / organization
            :name (s20m / name :op1 "美国" :op2 "参议院" :op3 "记者团")))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / 批评-01
    :ARG0 (s21b / 记者
        :mod (s21c / 某些))
    :ARG1 (s21d / 少算-00
        :ARG0 (s21e / 新闻
            :mod (s21f / 该))
        :ARG1 (s21g / 外星人
            :quant (s21h / or :op1 3 :op2 4)
            :unit (s21i / 个)
            :place (s21j / 中
                :op1 (s21k / government-organization
                    :name (s21l / name :op1 "参议院"))))
        :mod (s21m / 至少)
        :aspect performance)
    :manner (s21n / 开玩笑-01
        :ARG0 s21b
        :aspect activity)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22a / 坚持-01
    :ARG0 (s22b / newspaper
        :name (s22c / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s22d / 报导-01
        :ARG0 s22b
        :ARG1 (s22e / 事件
            :mod (s22f / 这些)
            :mod (s22g / 怪异)
            :mod (s22h / 新闻)
            :ARG1-of (s22i / 忽略-01
                :ARG0 (s22j / 媒体
                    :mod (s22k / 主流))
                :aspect state))
        :aspect habitual)
    :temporal (s22l / 转向-01
        :ARG0 (s22m / 小报
            :mod (s22n / 其他)
            :mod (s22o / 八卦))
        :ARG1 (s22p / 报导-01
            :ARG0 s22m
            :ARG1 (s22q / and
                :op1 (s22r / 隐私
                    :mod (s22s / 名人))
                :op2 (s22t / 八卦))
            :aspect habitual)
        :manner (s22u / 纷纷)
        :aspect activity)
    :aspect habitual)

# ::snt 23
# sentence level graph:
(s23a / 言-02
    :ARG0 (s23b / individual-person
        :name (s23c / name :op1 "马克" :op2 "·" :op3 "米勒")
        :ARG1-of (s23d / identity-91
            :ARG2 (s23e / 作者
                :part-of (s23f / 新闻
                    :quant (s23g / 数百篇)
                    :mod (s23h / 其中)
                    :part-of (s23i / 刊
                        :mod (s23j / 该))))))
    :ARG1 (s23k / 虚构-01
        :ARG1 (s23l / 新闻
            :mod (s23m / 这些))
        :mod (s23n / percentage-entity
            :value 100)
        :aspect state)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / but-91
        :ARG1 (s24c / have-mod-91
            :ARG1 (s24d / 内容)
            :ARG2 (s24e / 荒诞不经)
            :aspect state)
        :ARG2 (s24f / 遵循-01
            :ARG0 (s24g / 内容
                :mod (s24h / 新闻)
                :part-of (s24i / newspaper
                    :name (s24j / name :op1 "世界" :op2 "新闻" :op3 "周报")))
            :ARG1 (s24k / 格式
                :mod (s24l / 新闻)
                :topic (s24m / 报导-01
                    :aspect habitual))
            :manner (s24n / 严格)
            :aspect habitual))
    :op2 (s24o / have-91
        :ARG1 s24g
        :ARG2 (s24p / 用语
            :mod (s24q / 新闻)
            :mod (s24r / 常见)
            :example (s24s / and
                :op1 (s24t / 日期
                    :mod (s24u / 报导))
                :op2 (s24v / 来源
                    :mod (s24w / 新闻))
                :op3 (s24x / 说法
                    :mod (s24y / 专家))
                :op4 (s24z / 等等)))
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / 告诉-01
    :ARG0 (s25b / 编辑
        :ARG3-of (s25c / have-org-role-91
            :ARG2 (s25d / 刊
                :mod (s25e / 该))))
    :ARG2 (s25f / individual-person
        :name (s25g / name :op1 "米勒"))
    :ARG1 (s25h / have-reason-91
        :ARG1 (s25i / 必须-01
            :ARG0 (s25j / 有-04
                :ARG0 (s25k / 新闻
                    :ARG1-of (s25l / 写-01
                        :ARG0 s25f
                        :aspect performance))
                :ARG1 (s25m / 事
                    :mod (s25n / 这么)
                    :unit (s25o / 回)
                    :quant 1)
                :manner (s25p / 看-05
                    :aspect state)
                :aspect state)
            :place (s25q / 上
                :op1 (s25r / 表面))
            :aspect state)
        :ARG2 (s25s / 必须-01
            :ARG0 (s25t / 满足-01
                :ARG0 s25b
                :ARG1 (s25u / and
                    :op1 (s25v / 读者
                        :quant (s25w / 一半)
                        :mod (s25x / 认真))
                    :op2 (s25y / 读者
                        :quant (s25z / 另一半)
                        :ARG0-of (s25aa / 看-01
                            :ARG1 (s25ab / 新闻
                                :mod (s25ac / 这些))
                            :ARG2 (s25ad / 笑话)
                            :mod (s25ae / 纯粹)
                            :aspect habitual)))
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 回忆-01
        :ARG0 (s26c / 编辑
            :quant 1
            :unit (s26d / 位))
        :ARG1 (s26e / 新闻
            :ARG1-of (s26f / 写-01
                :ARG0 s26c
                :aspect performance)
            :ARG1-of (s26g / identity-91
                :ARG2 (s26h / have-reason-91
                    :ARG1 (s26i / 节食-01
                        :ARG0 (s26j / 一个人)
                        :result (s26k / 饿-01
                            :ARG0 s26j
                            :degree intensifier
                            :result (s26l / 追-01
                                :ARG0 s26j
                                :ARG1 (s26m / 侏儒)
                                :manner (s26n / 拿着-01
                                    :ARG0 s26j
                                    :ARG1 (s26o / 斧头)
                                    :aspect activity)
                                :manner (s26p / 跑-01
                                    :ARG0 s26j
                                    :aspect activity)
                                :aspect activity)
                            :aspect state)
                        :aspect performance)
                    :ARG2 (s26q / 看成-01
                        :ARG0 s26j
                        :ARG1 s26m
                        :ARG2 (s26r / 鸡)
                        :aspect performance))))
        :temporal (s26s / 受访-01
            :ARG0 s26c
            :aspect performance)
        :aspect performance)
    :op2 (s26t / but-91
        :ARG1 (s26u / 虚构-01
            :ARG1 s26e
            :degree intensifier
            :aspect state)
        :ARG2 (s26v / 必须-01
            :ARG0 (s26w / 写成-01
                :ARG0 s26c
                :ARG1 s26e
                :ARG2 (s26x / 有-04
                    :ARG1 (s26y / 那么回事)
                    :aspect state)
                :aspect process)
            :aspect state)))

# ::snt 27
# sentence level graph:
(s27a / 怀疑-01
    :polarity -
    :ARG0 (s27b / newspaper
        :name (s27c / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s27d / 真实-01
        :ARG0 (s27e / 报导-01
            :ARG0 s27b
            :aspect habitual)
        :aspect state)
    :manner (s27f / 公开)
    :temporal (s27g / 以前
        :op1 (s27h / date-entity
            :year 2004))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28a / 开始-01
    :ARG0 (s28b / 刊
        :mod (s28c / 该))
    :ARG1 (s28d / 加注-00
        :ARG0 s28b
        :ARG1 (s28e / 警语
            :ARG1-of (s28f / identity-91
                :ARG2 (s28g / 抛开-01
                    :mode imperative
                    :ARG0 (s28h / 读者)
                    :ARG1 (s28i / 信任-01
                        :polarity -
                        :ARG0 s28h
                        :aspect state)
                    :duration (s28j / 暂时)
                    :purpose (s28k / 娱乐-01
                        :aspect process)
                    :aspect process)))
        :aspect habitual)
    :temporal (s28l / date-entity
        :year 2004)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29a / have-reason-91
    :ARG1 (s29b / 导致-01
        :ARG1 (s29c / and
            :op1 (s29d / 引用-01
                :ARG0 (s29e / 媒体
                    :mod (s29f / 不明就里)
                    :medium (s29g / language
                        :name (s29h / name :op1 "中文")))
                :ARG1 (s29i / 报导-01
                    :mod (s29j / 假)
                    :mod (s29m / 特别)
                    :topic (s29k / 飞碟
                        :mod (s29l / 外星人))
                    :aspect habitual)
                :aspect habitual)
            :op2 (s29n / 成为-01
                :ARG1 s29i
                :ARG2 (s29o / 谣言
                    :mod (s29p / 网络))
                :aspect performance))
        :frequency (s29q / 有时)
        :aspect habitual)
    :ARG2 (s29r / 有-04
        :ARG0 (s29s / 新闻
            :part-of (s29t / newspaper
                :name (s29u / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :ARG1 (s29v / 事
            :mod (s29w / 这么)
            :unit (s29x / 回)
            :quant 1)
        :manner (s29y / 看-05
            :aspect state)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30a / identity-91
    :ARG1 (s30b / thing
        :ARG0-of (s30c / 著名-01
            :ARG2-of (s30d / have-degree-91
                :ARG3 (s30e / 最))
            :mod (s30f / 其中)
            :aspect state))
    :ARG2 (s30g / 新闻
        :ARG1-of (s30h / identity-91
            :ARG2 (s30i / 怀孕-01
                :ARG0 (s30j / 木乃伊)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 31
# sentence level graph:
(s31a / 表示-02
    :ARG0 (s31b / 新闻
        :mod (s31c / 该))
    :ARG1 (s31d / and
        :op1 (s31e / 响应-01
            :ARG0 (s31f / 木乃伊
                :quant 1
                :unit (s31g / 个)
                :ARG1-of (s31h / 出土-01
                    :aspect performance))
            :ARG1 (s31i / 呼唤-01
                :ARG0 (s31j / 看守人
                    :mod (s31k / 博物馆))
                :ARG1 (s31l / 爱)
                :aspect performance)
            :aspect performance)
        :op2 (s31m / 怀-02
            :ARG0 s31f
            :ARG1 (s31n / 孩子
                :possessor s31j)
            :aspect performance))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 历经-01
        :ARG0 (s32c / 新闻
            :mod (s32d / 此))
        :ARG1 (s32e / and
            :op1 (s32f / 报导-01
                :ARG0 (s32g / and
                    :op1 (s32h / newspaper
                        :name (s32i / name :op1 "《" :op2 "文汇报" :op3 "》")
                        :place (s32j / city
                            :name (s32k / name :op1 "香港")))
                    :op2 (s32l / newspaper
                        :name (s32m / name :op1 "新浪网")
                        :place (s32n / country
                            :name (s32o / name :op1 "中国"))))
                :aspect performance)
            :op2 (s32p / 转寄-00
                :ARG1 (s32q / 信件
                    :quant (s32r / 大量))
                :aspect performance))
        :aspect performance)
    :op2 (s32s / 流传-01
        :ARG0 s32c
        :degree intensifier
        :aspect process)
    :op3 (s32t / 评为-01
        :ARG1 s32c
        :ARG2 (s32u / 新闻
            :mod (s32v / 假)
            :quant 10
            :temporal (s32x / date-entity
                :year 2002)
            :ARG2-of (s32y / include-91
                :ARG1 s32c))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33a / 引用-01
    :ARG0 (s33b / newspaper
        :name (s33c / name :op1 "凤凰网"))
    :ARG1 (s33d / 新闻
        :mod (s33e / 该))
    :temporal (s33f / 直到
        :op1 (s33g / date-entity
            :year 2012))
    :aspect habitual)

# ::snt 34
# sentence level graph:
(s34a / 引用-01
    :ARG0 (s34b / newspaper
        :name (s34c / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s34d / 报导-01
        :ARG0 s34b
        :ARG1 (s34e / 拍到-01
            :ARG0 (s34f / government-organization
                :name (s34g / name :op1 "NASA"))
            :ARG1 (s34h / 照片
                :quant 1
                :unit (s34i / 张)
                :topic (s34j / 天国
                    :mod (s34k / 宇宙)))
            :temporal (s34l / date-entity
                :year 1993)
            :quote s34d
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / 摄-00
        :ARG0 (s35c / government-organization
            :name (s35d / name :op1 "NASA"))
        :ARG1 (s35e / 照
            :mod (s35f / 城市
                :mod (s35g / 天国))
            :mod (s35m / 这张)
            :ARG0-of (s35h / 散发-01
                :ARG1 (s35i / 光芒
                    :mod (s35j / 璀璨))
                :place (s35k / 中
                    :op1 (s35l / 黑暗))
                :aspect state))
        :instrument (s35n / product
            :name (s35o / name :op1 "哈伯" :op2 "望远镜"))
        :temporal (s35p / 前
            :op1 (s35q / temporal-quantity
                :quant 16
                :unit (s35r / 年)))
        :mod (s35s / 据传)
        :aspect performance)
    :op2 (s35t / 引起-01
        :ARG0 s35e
        :ARG1 (s35u / 兴趣
            :possessor (s35v / individual-person
                :name (s35w / name :op1 "柯林顿")
                :ARG1-of (s35x / have-org-role-91
                    :ARG2 (s35y / country
                        :name (s35z / name :op1 "美国"))
                    :ARG3 (s35aa / 总统
                        :mod (s35ab / 前)))))
        :aspect performance)
    :op3 (s35ac / 请求-01
        :ARG0 (s35ad / individual-person
            :name (s35ae / name :op1 "若望" :op2 "·" :op3 "保禄" :op4 "二世")
            :ARG1-of (s35af / have-org-role-91
                :ARG3 (s35ag / 教宗))
            :ARG0-of (s35ah / 故-01
                :aspect state))
        :ARG1 (s35ai / 看-01
            :ARG0 s35ad
            :ARG1 s35e
            :aspect performance)
        :aspect performance))

# ::snt 36
# sentence level graph:
(s36a / 引用-01
    :ARG0 (s36b / newspaper
        :name (s36c / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s36d / 报导-01
        :ARG0 s36b
        :ARG1 (s36e / and
            :op1 (s36f / 公布-01
                :ARG0 (s36g / individual-person
                    :name (s36h / name :op1 "克芬德" :op2 "·" :op3 "路丁" :op4 "博士")
                    :ARG1-of (s36i / identity-91
                        :ARG2 (s36j / 学家
                            :mod (s36k / 天文)
                            :mod (s36l / country
                                :name (s36m / name :op1 "美国")))))
                :ARG1 (s36n / 发现-01
                    :ARG0 s36g
                    :mod (s36o / 惊人)
                    :aspect performance)
                :temporal (s36p / date-entity
                    :year 1995)
                :quote s36d
                :aspect performance)
            :op2 (s36q / 声称-01
                :ARG0 s36g
                :ARG1 (s36r / 看到-01
                    :ARG0 s36g
                    :ARG1 (s36s / 飞行-01
                        :ARG0 (s36t / 轰炸机
                            :quant 4
                            :unit (s36u / 架)
                            :mod (s36v / country
                                :name (s36w / name :op1 "美国"))
                            :ARG1-of (s36x / 失踪-01
                                :temporal (s36y / date-entity
                                    :era (s36z / 二战))
                                :aspect performance))
                        :manner (s36aa / 编队)
                        :place (s36ab / 空域
                            :mod (s36ac / planet
                                :name (s36ad / name :op1 "火星")))
                        :aspect activity)
                    :temporal (s36ae / 观察-01
                        :ARG0 s36g
                        :ARG1 (s36af / planet
                            :name (s36ag / name :op1 "火星"))
                        :aspect activity)
                    :manner (s36ah / 意外)
                    :quote s36q
                    :aspect performance)
                :aspect state)))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 引用-01
    :ARG0 (s37b / newspaper
        :name (s37c / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s37d / 报导-01
        :ARG0 s37b
        :ARG1 (s37e / and
            :op1 (s37f / 刊载-01
                :ARG0 s37b
                :ARG1 (s37g / 照片
                    :quant 1
                    :unit (s37h / 张)
                    :place (s37i / 上空
                        :part-of (s37j / city
                            :name (s37k / name :op1 "巴格达"))))
                :manner (s37l / 篇幅
                    :mod (s37m / 大))
                :quote s37d
                :aspect performance)
            :op2 (s37n / 酷似-01
                :ARG0 s37g
                :ARG1 (s37o / 脸庞
                    :mod (s37p / 狰狞)
                    :part-of (s37q / 撒旦魔))
                :quote s37d
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / identity-91
    :ARG1 (s38b / 标题
        :mod (s38c / 大)
        :part-of (s38d / 文
            :mod (s38e / 该)))
    :ARG2 (s38f / 出现-01
        :ARG1 (s38g / 脸庞
            :possessor (s38h / 撒旦魔))
        :place (s38i / country
            :name (s38j / name :op1 "伊拉克"))
        :aspect performance)
    :aspect state)

# ::snt 39
# sentence level graph:
(s39a / 刊登-01
    :ARG0 (s39b / 文
        :mod (s39c / 该))
    :ARG1 (s39d / 右下角
        :part-of s39b)
    :ARG2 (s39e / 照片
        :possessor (s39f / individual-person
            :name (s39g / name :op1 "萨达姆")
            :ARG1-of (s39h / have-org-role-91
                :ARG2 (s39i / country
                    :name (s39j / name :op1 "伊拉克"))
                :ARG3 (s39k / 总统
                    :mod (s39l / 前)))))
    :manner (s39m / 特意)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / 引用-01
    :ARG0 (s40b / newspaper
        :name (s40ba / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s40c / 报导-01
        :ARG0 s40b
        :ARG1 (s40d / and
            :op1 (s40e / 拍到-01
                :ARG0 (s40f / government-organization
                    :name (s40g / name :op1 "NASA"))
                :ARG1 (s40h / 云图
                    :quant 1
                    :unit (s40i / 张)
                    :mod (s40j / 卫星)
                    :topic (s40k / planet
                        :name (s40l / name :op1 "地球")))
                :quote s40c
                :aspect performance)
            :op2 (s40m / 惊现-00
                :ARG1 (s40n / 脸孔
                    :mod (s40o / 邪恶)
                    :mod (s40p / 撒旦))
                :place (s40q / 上面
                    :part-of s40h)
                :quote s40c
                :aspect performance)
            :op3 (s40r / 覆盖-01
                :ARG0 (s40s / 脸
                    :mod (s40t / 这张))
                :ARG1 (s40u / planet
                    :name (s40v / name :op1 "地球")
                    :quant (s40w / 半颗))
                :degree (s40x / 整整)
                :quote s40c
                :aspect state)
            :op4 (s40y / 吓坏-01
                :ARG0 (s40z / 表情
                    :mod (s40aa / 龇牙裂嘴)
                    :part-of s40s)
                :ARG1 (s40ab / 人
                    :quant (s40ac / 许多))
                :mode expressive
                :quote s40c
                :aspect performance)
            :op5 (s40ad / but-91
                :ARG1 (s40ae / 坚称-01
                    :ARG0 s40f
                    :ARG1 (s40af / identity-91
                        :ARG1 (s40ag / 一切)
                        :ARG2 (s40ah / 巧合)
                        :aspect state)
                    :aspect state)
                :ARG2 (s40ai / 认为-02
                    :ARG0 (s40aj / and
                        :quant (s40al / 许多)
                        :op1 (s40ak / 专家)
                        :op2 (s40am / 观测员
                            :mod (s40an / 独立)))
                    :manner (s40ao / 一致)
                    :ARG1 (s40ap / identity-91
                        :ARG1 (s40aq / 这)
                        :ARG2 (s40ar / 预兆
                            :mod (s40as / 强大)
                            :topic (s40at / 来临-01
                                :ARG1 (s40au / 末日
                                    :mod (s40av / 世界))
                                :temporal (s40aw / 即将)
                                :aspect process))
                        :aspect state)
                    :aspect state)))
        :aspect performance)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41a / but-91
    :ARG1 (s41b / 要求-03
        :ARG0 (s41c / individual-person
            :name (s41d / name :op1 "柯林顿")
            :ARG1-of (s41e / have-org-role-91
                :ARG2 (s41f / country
                    :name (s41g / name :op1 "美国"))
                :ARG3 (s41h / 总统
                    :mod (s41i / 前))))
        :ARG1 (s41j / 复制-01
            :ARG1 (s41k / 照片)
            :ARG2 (s41l / 人物
                :mod (s41m / 宗教)
                :ARG0-of (s41n / 具-01
                    :ARG1 (s41o / 影响力)
                    :aspect state)
                :example (s41p / and
                    :op1 (s41q / individual-person
                        :name (s41r / name :op1 "葛培理" :op2 "牧师"))
                    :op2 (s41s / individual-person
                        :name (s41t / name :op1 "若望" :op2 "保禄" :op3 "二世")
                        :ARG1-of (s41u / have-org-role-91
                            :ARG3 (s41v / 教宗)))
                    :op3 (s41w / 等)))
            :aspect performance)
        :aspect performance)
    :ARG2 (s41x / 认为-02
        :ARG0 (s41y / 当局)
        :ARG1 (s41z / 具-01
            :polarity -
            :ARG0 s41k
            :ARG1 (s41aa / 意义
                :mod (s41ab / 任何))
            :aspect state)
        :aspect state))

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42b / 引用-01
        :ARG0 (s42c / and
            :op1 (s42d / newspaper
                :name (s42e / name :op1 "《" :op2 "人民报" :op3 "》"))
            :op2 (s42f / newspaper
                :name (s42ba / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
            :op3 (s42g / newspaper
                :name (s42h / name :op1 "新唐人" :op2 "电视")))
        :ARG1 (s42i / 报导-01
            :ARG1 (s42j / 发现-01
                :ARG1 (s42k / 芯片
                    :ARG1-of (s42l / 植入-00
                        :ARG0 (s42m / 外星人)
                        :aspect performance))
                :place (s42n / 上
                    :op1 (s42o / 头骨
                        :part-of (s42p / individual-person
                            :name (s42q / name :op1 "拿破仑"))))
                :quote s42i
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :op2 (s42r / 达-01
        :polarity -
        :ARG0 (s42s / 现代人)
        :ARG1 (s42t / 技术
            :topic (s42u / 制造-01
                :ARG1 s42k
                :aspect habitual))
        :aspect state)
    :op3 (s42v / 制造-01
        :ARG0 s42m
        :ARG1 s42k
        :mod (s42x / 只有)
        :aspect process)
    :op4 (s42y / 引起-01
        :ARG1 (s42z / 轩然大波)
        :reason (s42aa / thing
            :refer-person 3rd
            :refer-number singular)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43a / 称-02
    :ARG0 (s43b / individual-person
        :name (s43c / name :op1 "弗拉季米尔" :op2 "．" :op3 "阿扎扎")
        :ARG1-of (s43d / have-org-role-91
            :ARG2 (s43e / academic-organization
                :name (s43f / name :op1 "俄罗斯" :op2 "应用" :op3 "飞碟学" :op4 "学会"))
            :ARG3 (s43g / 会长))
        :ARG1-of (s43h / have-org-role-91
            :ARG2 (s43i / academic-organization
                :name (s43j / name :op1 "俄罗斯" :op2 "科学院"))
            :ARG3 (s43k / 院士)))
    :ARG1 (s43l / consecutive
        :op1 (s43m / 检查-01
            :ARG0 (s43n / 科学家
                :mod (s43o / country
                    :name (s43p / name :op1 "法国")))
            :ARG1 (s43q / 遗骸
                :part-of (s43r / individual-person
                    :name (s43s / name :op1 "拿破仑")))
            :manner (s43t / 秘密)
            :quote s43a
            :aspect performance)
        :op2 (s43u / 发现-01
            :ARG0 s43n
            :ARG1 (s43v / 芯片
                :quant 1
                :unit (s43w / 枚)
                :mod (s43x / 神秘)
                :ARG1-of (s43y / 解释-01
                    :polarity -
                    :aspect state))
            :place (s43z / 中
                :op1 (s43aa / 头骨
                    :part-of s43r))
            :quote s43a
            :aspect performance))
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 引用-01
    :ARG0 (s44b / newspaper
        :name (s44ba / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s44c / 报导-01
        :ARG0 s44b
        :ARG1 (s44d / 公布-01
            :ARG0 (s44e / 科学家
                :mod (s44f / country-region
                    :name (s44g / name :op1 "前" :op2 "苏联")))
            :ARG1 (s44h / 消息
                :quant 1
                :unit (s44i / 条)
                :mod (s44j / 惊人
                    :degree intensifier)
                :ARG1-of (s44k / identity-91
                    :ARG2 (s44l / 停放-01
                        :ARG1 (s44m / 轰炸机
                            :quant 1
                            :unit (s44n / 架)
                            :mod (s44o / 重型)
                            :mod (s44p / country
                                :name (s44q / name :op1 "美国"))
                            :temporal (s44r / date-entity
                                :era (s44s / 二战)))
                        :place (s44t / 中
                            :op1 (s44u / 火山口
                                :part-of (s44v / 一面
                                    :ARG0-of (s44w / 背向-01
                                        :ARG1 (s44x / planet
                                            :name (s44y / name :op1 "地球"))
                                        :aspect state)
                                    :part-of (s44z / planet
                                        :name (s44aa / name :op1 "月球")))))
                        :aspect state)))
            :temporal (s44ab / date-entity
                :year 1987)
            :quote s44c
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / 得知-01
    :ARG0 (s45b / 科学家
        :mod (s45c / country-region
            :name (s45d / name :op1 "前" :op2 "苏联")))
    :ARG1 (s45e / 消息
        :mod (s45f / 这个))
    :source (s45g / 照片
        :quant 1
        :unit (s45h / 组)
        :ARG1-of (s45i / 发回-01
            :source (s45j / 卫星
                :mod (s45k / 人造))
            :aspect performance))
    :aspect performance)

# ::snt 46
# sentence level graph:
(s46a / 显示-01
    :ARG0 (s46b / 照片)
    :ARG1 (s46c / and
        :op1 (s46d / exist-91
            :ARG1 (s46e / 上
                :op1 (s46f / and
                    :op1 (s46g / 机身
                        :part-of (s46h / 飞机
                            :mod (s46i / 这)))
                    :op2 (s46j / 机翼
                        :part-of s46h)))
            :ARG2 (s46k / 标志
                :mod (s46l / 明显)
                :mod (s46m / armed-organization
                    :name (s46n / name :op1 "美国" :op2 "空军")))
            :aspect state)
        :op2 (s46o / but-91
            :ARG1 (s46p / 破坏-01
                :ARG0 (s46q / 陨石)
                :ARG1 (s46r / 地方
                    :quant (s46s / 有些)
                    :part-of s46h)
                :aspect performance)
            :ARG2 (s46t / 完好-01
                :ARG0 (s46u / 机体
                    :part-of s46h)
                :aspect state)))
    :aspect performance)

# ::snt 47
# sentence level graph:
(s47a / but-91
    :ARG2 (s47b / 消失-01
        :ARG1 (s47c / 飞机
            :mod (s47d / 这架))
        :source (s47e / 月球山)
        :manner (s47f / 神秘)
        :temporal (s47g / date-entity
            :year 1988
            :month 7)
        :cause-of (s47h / 大惑不解-01
            :ARG0 (s47i / 科学家
                :refer-number plural)
            :aspect state)
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / 引用-01
    :ARG0 (s48b / newspaper
        :name (s48c / name :op1 "环球网"))
    :ARG1 (s48d / 报导-01
        :ARG0 s48b
        :ARG1 (s48e / have-reason-91
            :ARG1 (s48f / 遭到-01
                :ARG0 (s48g / individual-person
                    :name (s48h / name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪"))
                :ARG1 (s48i / 诅咒-01
                    :ARG0 (s48j / 人
                        :mod (s48k / ethnic-group
                            :name (s48l / name :op1 "犹太")))
                    :ARG1 s48g
                    :aspect performance)
                :quote s48d
                :aspect performance)
            :ARG2 (s48m / 拒绝-01
                :ARG0 s48g
                :ARG1 (s48n / 派发-01
                    :ARG0 s48g
                    :ARG1 (s48o / 签证)
                    :ARG2 (s48p / 人
                        :quant 500
                        :unit (s48q / 名)
                        :mod (s48r / ethnic-group
                            :name (s48s / name :op1 "犹太"))
                        :ARG1-of (s48t / 送进-01
                            :ARG2 (s48u / 集中营
                                :mod (s48v / 死亡)
                                :mod (s48w / political-party
                                    :name (s48x / name :op1 "纳粹")))
                            :aspect performance))
                    :aspect performance)
                :temporal (s48y / 曾任-01
                    :ARG0 s48g
                    :ARG1 (s48z / 大使
                        :ARG3-of (s48aa / have-org-role-91
                            :ARG2 (s48ab / country
                                :name (s48ac / name :op1 "英国"))))
                    :temporal (s48ad / date-entity
                        :century 20
                        :decade 30)
                    :aspect state)
                :quote s48d
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49a / 引用-01
    :ARG0 (s49b / and
        :op1 (s49c / newspaper
            :name (s49ca / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :op2 (s49d / newspaper
            :name (s49e / name :op1 "《" :op2 "自由" :op3 "时报" :op4 "》")))
    :ARG1 (s49f / 报导-01
        :ARG1 (s49g / 报导-01
            :ARG0 (s49h / newspaper
                :name (s49i / name :op1 "美国" :op2 "世界" :op3 "新闻" :op4 "周报"))
            :ARG1 (s49j / 传-01
                :ARG1 (s49k / 下令-01
                    :ARG0 (s49l / individual-person
                        :name (s49m / name :op1 "宾拉登")
                        :ARG1-of (s49n / have-org-role-91
                            :ARG3 (s49o / 首脑
                                :mod (s49p / 恐怖))))
                    :ARG2 (s49q / 美女
                        :quant 8000
                        :unit (s49r / 名)
                        :ARG0-of (s49s / 染-02
                            :ARG1 (s49t / disease
                                :name (s49u / name :op1 "艾滋"))
                            :aspect state))
                    :ARG1 (s49v / 勾引-01
                        :ARG0 s49q
                        :ARG1 (s49w / 大兵
                            :mod (s49x / country
                                :name (s49y / name :op1 "美国")))
                        :place (s49z / and
                            :op1 (s49aa / 夜总会)
                            :op2 (s49ab / 酒吧))
                        :manner (s49ac / 专门)
                        :purpose (s49ad / 传播-01
                            :ARG0 s49q
                            :ARG1 (s49ae / 绝症
                                :mod (s49af / 世纪))
                            :ARG2 s49w
                            :aspect process)
                        :purpose (s49ag / 削弱-01
                            :ARG0 s49q
                            :ARG1 (s49ah / 战力
                                :possessor (s49ai / armed-organization
                                    :name (s49aj / name :op1 "美军")))
                            :aspect process)
                        :aspect process)
                    :aspect performance)
                :quote s49g
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 引用-01
        :ARG0 (s50c / newspaper
            :name (s50d / name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
        :ARG1 (s50e / 报导-01
            :ARG0 s50c
            :ARG1 (s50f / have-reason-91
                :ARG1 (s50g / 卖-01
                    :ARG0 (s50h / individual-person
                        :name (s50i / name :op1 "布什")
                        :ARG1-of (s50j / have-org-role-91
                            :ARG2 (s50k / country
                                :name (s50l / name :op1 "美国"))
                            :ARG3 (s50m / 总统)))
                    :ARG1 (s50n / state
                        :name (s50o / name :op1 "夏威夷"))
                    :ARG2 (s50p / country
                        :name (s50q / name :op1 "日本"))
                    :purpose (s50r / 还债-01
                        :ARG0 s50h
                        :aspect process)
                    :aspect process)
                :ARG2 (s50s / 庞大-01
                    :ARG0 (s50t / 数字
                        :topic (s50u / 国债
                            :mod (s50v / country
                                :name (s50w / name :op1 "美国"))))
                    :aspect state)))
        :aspect performance)
    :op2 (s50x / 置-01
        :ARG1 (s50y / 新闻)
        :ARG2 (s50z / 头版
            :part-of s50c)
        :aspect performance)
    :op3 (s50ac / 跟进-01
        :ARG0 (s50ad / 媒体
            :quant (s50ae / 许多)
            :medium (s50af / 网络))
        :ARG1 (s50ag / 报导-01
            :ARG0 s50ad
            :aspect process)
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 引用-01
    :ARG0 (s51b / and
        :op1 (s51c / newspaper
            :name (s51d / name :op1 "新华网"))
        :op2 (s51e / newspaper
            :name (s51f / name :op1 "《" :op2 "东森" :op3 "新闻" :op4 "报" :op5 "》"))
        :op3 (s51g / newspaper
            :name (s51h / name :op1 "中央" :op2 "电视台" :op3 "网站"))
        :op4 (s51i / 等))
    :ARG1 (s51j / 形容-01
        :ARG0 (s51k / 报导-01
            :ARG0 s51b
            :aspect performance)
        :ARG1 (s51l / and
            :op1 (s51m / have-reason-91
                :ARG1 (s51n / 开除-01
                    :ARG0 (s51o / 官员
                        :mod (s51p / 安全)
                        :ARG3-of (s51q / have-org-role-91
                            :ARG2 (s51r / building
                                :name (s51s / name :op1 "白宫")
                                :place (s51t / country
                                    :name (s51u / name :op1 "美国")))))
                    :ARG1 (s51v / 实习生
                        :quant 1
                        :mod (s51w / 年轻)
                        :mod (s51x / 女))
                    :aspect performance)
                :ARG2 (s51y / 进入-01
                    :ARG0 s51v
                    :ARG1 s51r
                    :purpose (s51z / 引诱-01
                        :ARG0 s51v
                        :ARG1 (s51aa / individual-person
                            :name (s51ab / name :op1 "布什总统"))
                        :aspect process)
                    :aspect performance))
            :op2 (s51ac / identity-91
                :ARG1 (s51ad / 操作者
                    :mod (s51ae / 幕后))
                :ARG2 (s51af / political-party
                    :name (s51ag / name :op1 "美国" :op2 "民主党"))
                :aspect state))
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1i)
               (document-creation-time :overlap s1a)
               (document-creation-time :before s1l)
               (s1i :before s1j)
               (s1l :overlap s1k)
               (document-creation-time :before s2b)
               (s2b :overlap s2j)
               (s2j :overlap s2q)
               (document-creation-time :before s3a)
               (s3a :overlap s3g)
               (document-creation-time :depends-on s4f)
               (s4f :contained s4b)
               (s4f :overlap s4g)
               (s4g :overlap s4h)
               (document-creation-time :before s5a)
               (s5a :overlap s5j)
               (document-creation-time :before s6d)
               (s6d :overlap s6a)
               (document-creation-time :before s7b)
               (s7b :overlap s7k)
               (s7b :overlap s7o)
               (s7b :overlap s7v)
               (s7o :overlap s7r)
               (s7b :after s7n)
               (document-creation-time :before s8a)
               (s8a :overlap s8b)
               (document-creation-time :before s9g)
               (s9g :overlap s9a)
               (s9a :overlap s9c)
               (document-creation-time :before s10h)
               (s10h :contained s10a)
               (s10a :overlap s10c)
               (document-creation-time :before s11k)
               (s11k :contained s11b)
               (s11b :before s11h)
               (s11k :overlap s11l)
               (s11l :overlap s11m)
               (document-creation-time :before s12c)
               (s12c :overlap s12f)
               (s12f :overlap s12g)
               (document-creation-time :overlap s12h)
               (s12h :overlap s12j)
               (document-creation-time :overlap s12m)
               (s12m :overlap s12o)
               (document-creation-time :before s13b)
               (s13b :overlap s13o)
               (s13o :overlap s13s)
               (document-creation-time :before s14a)
               (s14a :overlap s14d)
               (document-creation-time :before s15b)
               (s15b :overlap s15c)
               (s15c :after s15r)
               (document-creation-time :before s16k)
               (s16k :overlap s16b)
               (s16b :overlap s16e)
               (s16e :overlap s16g)
               (s16b :overlap s16m)
               (s16m :overlap s16p)
               (s16b :overlap s16r)
               (document-creation-time :before s16v)
               (s16v :overlap s16s)
               (s16s :overlap s16w)
               (document-creation-time :before s17b)
               (document-creation-time :before s17e)
               (s17e :overlap s17h)
               (s17h :overlap s17j)
               (s17j :overlap s17m)
               (document-creation-time :before s18c)
               (s18c :overlap s18j)
               (document-creation-time :before s19a)
               (s19a :overlap s19f)
               (document-creation-time :before s20a)
               (s20a :overlap s20c)
               (document-creation-time :before s21a)
               (s21a :overlap s21d)
               (s21a :overlap s21n)
               (document-creation-time :before s22a)
               (s22a :overlap s22l)
               (s22a :overlap s22d)
               (s22l :overlap s22p)
               (s22d :overlap s22i)
               (document-creation-time :before s23a)
               (s23a :overlap s23k)
               (document-creation-time :before s24f)
               (s24f :overlap s24c)
               (s24f :overlap s24o)
               (s24f :overlap s24m)
               (document-creation-time :before s25a)
               (s25a :overlap s25i)
               (s25i :overlap s25j)
               (s25j :before s25l)
               (s25a :overlap s25s)
               (s25s :overlap s25t)
               (s25t :overlap s25aa)
               (document-creation-time :before s26b)
               (s26b :overlap s26s)
               (s26b :before s26f)
               (s26b :before s26i)
               (s26i :overlap s26k)
               (s26k :overlap s26l)
               (s26l :overlap s26n)
               (s26l :overlap s26p)
               (s26l :overlap s26q)
               (s26b :overlap s26u)
               (s26u :overlap s26v)
               (s26v :overlap s26w)
               (s26w :overlap s26x)
               (document-creation-time :before s27h)
               (s27a :after s27h)
               (s27a :overlap s27d)
               (s27d :overlap s27e)
               (document-creation-time :before s28l)
               (s28l :overlap s28a)
               (s28a :overlap s28d)
               (s28d :overlap s28g)
               (s28g :overlap s28i)
               (s28g :overlap s28k)
               (document-creation-time :before s29b)
               (s29b :overlap s29d)
               (s29d :before s29n)
               (s29r :overlap s29b)
               (s29r :overlap s29y)
               (document-creation-time :before s30c)
               (s30a :overlap s30c)
               (s30a :overlap s30h)
               (s30h :overlap s30i)
               (document-creation-time :before s31a)
               (s31a :before s31e)
               (s31e :after s31m)
               (s31e :before s31h)
               (s31e :before s31i)
               (document-creation-time :before s32b)
               (s32b :overlap s32f)
               (s32b :overlap s32p)
               (s32b :overlap s32s)
               (s32b :after s32t)
               (document-creation-time :before s32x)
               (s32x :overlap s32t)
               (document-creation-time :before s33g)
               (s33g :overlap s33a)
               (document-creation-time :before s34l)
               (s34l :overlap s34e)
               (document-creation-time :before s34a)
               (s34a :overlap s34d)
               (s34d :before s34e)
               (document-creation-time :before s35p)
               (s35p :overlap s35b)
               (s35b :after s35t)
               (s35b :after s35ac)
               (s35e :overlap s35h)
               (s35ac :overlap s35ai)
               (document-creation-time :before s36p)
               (s36p :overlap s36f)
               (document-creation-time :before s36a)
               (s36a :overlap s36d)
               (s36d :before s36f)
               (s36f :overlap s36n)
               (s36f :overlap s36q)
               (s36q :overlap s36r)
               (s36r :overlap s36ae)
               (s36r :overlap s36s)
               (s36s :before s36x)
               (document-creation-time :before s37a)
               (s37a :overlap s37d)
               (s37d :before s37e)
               (s37e :overlap s37n)
               (document-creation-time :before s38f)
               (s38a :overlap s38f)
               (document-creation-time :before s39a)
               (document-creation-time :before s40a)
               (s40a :overlap s40c)
               (s40c :before s40e)
               (s40e :overlap s40m)
               (s40m :overlap s40r)
               (s40r :overlap s40y)
               (s40y :overlap s40ae)
               (s40ae :overlap s40ai)
               (s40ai :overlap s40ap)
               (s40ap :after s40at)
               (document-creation-time :before s41b)
               (s41b :overlap s41j)
               (s41b :overlap s41x)
               (s41x :overlap s41z)
               (document-creation-time :before s42b)
               (s42b :overlap s42i)
               (s42i :before s42j)
               (s42j :before s42l)
               (s42j :overlap s42r)
               (s42r :overlap s42u)
               (s42j :overlap s42v)
               (s42j :after s42y)
               (document-creation-time :before s43a)
               (s43a :before s43m)
               (s43m :after s43u)
               (s43u :overlap s43y)
               (document-creation-time :before s44ab)
               (s44ab :overlap s44d)
               (document-creation-time :before s44a)
               (s44a :overlap s44c)
               (s44c :before s44d)
               (s44d :overlap s44l)
               (s44l :overlap s44w)
               (document-creation-time :before s45a)
               (s45a :before s45i)
               (document-creation-time :before s46a)
               (s46a :overlap s46d)
               (s46a :overlap s46p)
               (s46p :overlap s46t)
               (document-creation-time :before s47g)
               (s47g :contained s47b)
               (s47b :after s47h)
               (document-creation-time :before s48ad)
               (s48ad :overlap s48y)
               (s48y :overlap s48m)
               (document-creation-time :before s48a)
               (s48a :overlap s48d)
               (s48d :before s48m)
               (s48m :after s48f)
               (s48m :overlap s48n)
               (s48n :before s48t)
               (document-creation-time :before s49a)
               (s49a :overlap s49f)
               (s49f :overlap s49g)
               (s49g :before s49j)
               (s49j :overlap s49k)
               (s49k :after s49v)
               (s49v :overlap s49ad)
               (s49v :overlap s49ag)
               (s49k :before s49s)
               (document-creation-time :before s50b)
               (s50b :overlap s50e)
               (s50e :before s50g)
               (s50g :overlap s50r)
               (s50g :overlap s50s)
               (s50b :overlap s50x)
               (s50x :overlap s50ac)
               (s50ac :overlap s50ag)
               (document-creation-time :before s51a)
               (s51a :overlap s51j)
               (s51j :before s51n)
               (s51n :before s51y)
               (s51y :overlap s51z)
               (s51n :overlap s51ac))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1i)
            (author :full-affirmative s1j)
            (author :full-affirmative s1k)
            (author :full-affirmative s1l)
            (author :full-affirmative s2b)
            (author :full-negative s2j)
            (author :full-affirmative s2q)
            (author :full-affirmative s3a)
            (author :full-affirmative s3g)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4h)
            (author :full-affirmative s5a)
            (author :full-affirmative s5j)
            (author :full-affirmative s6a)
            (author :full-affirmative s7b)
            (author :full-affirmative s7e)
            (author :full-affirmative s7k)
            (author :full-affirmative s7n)
            (author :full-affirmative s7o)
            (author :full-negative s7r)
            (author :full-affirmative s7v)
            (author :full-affirmative s7aa)
            (author :full-affirmative s8a)
            (author :full-affirmative s8b)
            (author :full-affirmative s9a)
            (author :full-affirmative s9c)
            (author :full-affirmative s10a)
            (author :full-affirmative s10c)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s11h)
            (author :full-affirmative s11l)
            (author :full-affirmative s11m)
            (author :full-affirmative s12c)
            (author :partial-affirmative s12f)
            (author :full-affirmative s12g)
            (author :full-affirmative s12h)
            (author :full-affirmative s12j)
            (author :full-affirmative s12m)
            (author :full-affirmative s12o)
            (author :full-affirmative s13b)
            (author :full-affirmative s13o)
            (author :full-affirmative s13s)
            (author :full-affirmative s13ab)
            (author :neutral-affirmative s14a)
            (author :full-affirmative s14d)
            (author :full-affirmative s15b)
            (author :partial-affirmative s15c)
            (author :partial-affirmative s15r)
            (author :full-affirmative s15g)
            (author :full-affirmative s15n)
            (author :full-affirmative s16b)
            (author :partial-affirmative s16e)
            (author :partial-affirmative s16g)
            (author :full-affirmative s16m)
            (author :full-affirmative s16p)
            (author :full-affirmative s16r)
            (author :partial-affirmative s16s)
            (author :partial-affirmative s16w)
            (author :full-affirmative s17b)
            (author :full-affirmative s17e)
            (author :full-affirmative s17g)
            (author :full-affirmative s17h)
            (author :full-affirmative s17j)
            (author :full-affirmative s17m)
            (author :full-affirmative s18c)
            (author :full-affirmative s18j)
            (author :full-affirmative s19a)
            (author :full-affirmative s19f)
            (author :full-affirmative s20a)
            (author :full-affirmative s20c)
            (author :full-affirmative s20h)
            (author :full-affirmative s21a)
            (author :full-affirmative s21d)
            (author :full-affirmative s21n)
            (author :full-affirmative s22a)
            (author :full-affirmative s22d)
            (author :full-affirmative s22i)
            (author :full-affirmative s22l)
            (author :full-affirmative s22p)
            (author :full-affirmative s23a)
            (author :full-affirmative s23d)
            (author :full-affirmative s23k)
            (author :full-affirmative s24c)
            (author :full-affirmative s24f)
            (author :full-affirmative s24o)
            (author :full-affirmative s24m)
            (author :full-affirmative s25a)
            (author :full-affirmative s25c)
            (author :full-affirmative s25i)
            (author :full-affirmative s25j)
            (author :full-affirmative s25l)
            (author :full-affirmative s25p)
            (author :full-affirmative s25s)
            (author :full-affirmative s25t)
            (author :full-affirmative s25aa)
            (author :full-affirmative s26b)
            (author :full-affirmative s26f)
            (author :full-affirmative s26g)
            (author :full-affirmative s26i)
            (author :full-affirmative s26k)
            (author :full-affirmative s26l)
            (author :full-affirmative s26n)
            (author :full-affirmative s26p)
            (author :full-affirmative s26q)
            (author :full-affirmative s26s)
            (author :full-affirmative s26u)
            (author :full-affirmative s26v)
            (author :full-affirmative s26w)
            (author :neutral-affirmative s26x)
            (author :full-negative s27a)
            (author :full-affirmative s27d)
            (author :full-affirmative s27e)
            (author :full-affirmative s28a)
            (author :full-affirmative s28d)
            (author :full-affirmative s28f)
            (author :full-affirmative s28g)
            (author :full-negative s28i)
            (author :full-affirmative s28k)
            (author :full-affirmative s29b)
            (author :full-affirmative s29d)
            (author :full-affirmative s29n)
            (author :full-affirmative s29r)
            (author :full-affirmative s29y)
            (author :full-affirmative s30a)
            (author :full-affirmative s30c)
            (author :full-affirmative s30h)
            (author :full-affirmative s30i)
            (author :full-affirmative s31a)
            (author :full-affirmative s31e)
            (author :full-affirmative s31h)
            (author :full-affirmative s31i)
            (author :full-affirmative s31m)
            (author :full-affirmative s32b)
            (author :full-affirmative s32f)
            (author :full-affirmative s32p)
            (author :full-affirmative s32s)
            (author :full-affirmative s32t)
            (author :full-affirmative s33a)
            (author :full-affirmative s34a)
            (author :full-affirmative s34d)
            (author :partial-affirmative s34e)
            (author :partial-affirmative s35b)
            (author :partial-affirmative s35h)
            (author :partial-affirmative s35t)
            (author :partial-affirmative s35ac)
            (author :partial-affirmative s35ai)
            (author :full-affirmative s35x)
            (author :full-affirmative s35af)
            (author :full-affirmative s35ah)
            (author :full-affirmative s36a)
            (author :full-affirmative s36d)
            (author :partial-affirmative s36f)
            (author :partial-affirmative s36n)
            (author :partial-affirmative s36q)
            (author :partial-affirmative s36r)
            (author :partial-affirmative s36ae)
            (author :partial-affirmative s36s)
            (author :partial-affirmative s36x)
            (author :full-affirmative s37a)
            (author :full-affirmative s37d)
            (author :partial-affirmative s37f)
            (author :partial-affirmative s37n)
            (author :full-affirmative s38a)
            (author :full-affirmative s38f)
            (author :full-affirmative s39a)
            (author :full-affirmative s39h)
            (author :full-affirmative s40a)
            (author :full-affirmative s40c)
            (author :partial-affirmative s40e)
            (author :partial-affirmative s40m)
            (author :partial-affirmative s40r)
            (author :partial-affirmative s40y)
            (author :partial-affirmative s40ae)
            (author :partial-affirmative s40af)
            (author :partial-affirmative s40ai)
            (author :partial-affirmative s40ap)
            (author :partial-affirmative s40at)
            (author :partial-affirmative s41b)
            (author :full-affirmative s41j)
            (author :partial-affirmative s41x)
            (author :full-negative s41z)
            (author :full-affirmative s41n)
            (author :full-affirmative s41e)
            (author :full-affirmative s41u)
            (author :full-affirmative s42b)
            (author :full-affirmative s42i)
            (author :partial-affirmative s42j)
            (author :partial-affirmative s42l)
            (author :full-negative s42r)
            (author :partial-affirmative s42u)
            (author :neutral-affirmative s42v)
            (author :partial-affirmative s42y)
            (author :full-affirmative s43a)
            (author :full-affirmative s43d)
            (author :full-affirmative s43h)
            (author :partial-affirmative s43m)
            (author :partial-affirmative s43u)
            (author :partial-negative s43y)
            (author :full-affirmative s44a)
            (author :full-affirmative s44c)
            (author :partial-affirmative s44d)
            (author :partial-affirmative s44k)
            (author :partial-affirmative s44l)
            (author :partial-affirmative s44w)
            (author :partial-affirmative s45a)
            (author :partial-affirmative s45i)
            (author :full-affirmative s46a)
            (author :partial-affirmative s46d)
            (author :partial-affirmative s46p)
            (author :partial-affirmative s46t)
            (author :partial-affirmative s47b)
            (author :partial-affirmative s47h)
            (author :full-affirmative s48a)
            (author :full-affirmative s48d)
            (author :partial-affirmative s48f)
            (author :partial-affirmative s48i)
            (author :partial-affirmative s48m)
            (author :partial-negative s48n)
            (author :partial-affirmative s48t)
            (author :partial-affirmative s48y)
            (author :partial-affirmative s48aa)
            (author :full-affirmative s49a)
            (author :full-affirmative s49f)
            (author :full-affirmative s49g)
            (author :full-affirmative s49j)
            (author :partial-affirmative s49k)
            (author :partial-affirmative s49s)
            (author :partial-affirmative s49v)
            (author :partial-affirmative s49ad)
            (author :partial-affirmative s49ag)
            (author :full-affirmative s49n)
            (author :full-affirmative s50b)
            (author :full-affirmative s50e)
            (author :partial-affirmative s50g)
            (author :partial-affirmative s50r)
            (author :partial-affirmative s50s)
            (author :full-affirmative s50j)
            (author :full-affirmative s50x)
            (author :full-affirmative s50ac)
            (author :full-affirmative s50ag)
            (author :full-affirmative s51a)
            (author :full-affirmative s51j)
            (author :full-affirmative s51k)
            (author :partial-affirmative s51n)
            (author :partial-affirmative s51y)
            (author :partial-affirmative s51z)
            (author :neutral-affirmative s51ac)
            (author :full-affirmative s51q))
    :coref ((s1b :same-entity s2c)
            (s1b :same-entity s3b)
            (s1b :same-entity s4d)
            (s1b :same-entity s5b)
            (s1b :same-entity s6b)
            (s1b :same-entity s7g)
            (s1b :same-entity s8e)
            (s1b :same-entity s9d)
            (s1b :same-entity s10d)
            (s1b :same-entity s11i)
            (s1b :same-entity s12d)
            (s1b :same-entity s13c)
            (s1b :same-entity s16c)
            (s1b :same-entity s17d)
            (s1b :same-entity s18d)
            (s1b :same-entity s19b)
            (s1b :same-entity s20f)
            (s1b :same-entity s22b)
            (s1b :same-entity s23i)
            (s1b :same-entity s24i)
            (s1b :same-entity s25d)
            (s1b :same-entity s27b)
            (s1b :same-entity s28b)
            (s1b :same-entity s29t)
            (s1j :same-event s9c)
            (s9c :same-event s10c)
            (s10c :same-event s11h)
            (s13z :same-entity s15l)
            (s16t :same-entity s35v)
            (s35v :same-entity s41c)
            (s16h :same-entity s50h)
            (s50h :same-entity s51aa)
            (s17f :same-entity s25b)
            (s20d :same-entity s21e)
            (s23b :same-entity s25f)
            (s25j :same-event s29r)
            (s30g :same-entity s31b)
            (s31b :same-entity s32c)
            (s32c :same-entity s33d)
            (s30j :same-entity s31f)
            (s34b :same-entity s36b)
            (s34b :same-entity s37b)
            (s34b :same-entity s40b)
            (s34b :same-entity s42f)
            (s34b :same-entity s44b)
            (s34b :same-entity s49c)
            (s34f :same-entity s35c)
            (s35c :same-entity s40f)
            (s34h :same-entity s35e)
            (s40h :same-entity s41k)
            (s38d :same-entity s39b)
            (s42p :same-entity s43r)
            (s42k :same-entity s43v)
            (s42o :same-entity s43aa)
            (s44e :same-entity s45b)
            (s44h :same-entity s45e)
            (s44m :same-entity s46h)
            (s46h :same-entity s47c)
            (s45b :same-entity s47i)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1n / newspaper
        :name (s1nm1 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG2 (s1x / 小报
        :quant 1
        :unit (s1u / 份)
        :mod (s1c / 超市)
        :place (s1k / country :name (s1nm2 / name :op1 "美国"))
        :ARG1-of (s1s / 停止-01
            :ARG0 s1x
            :ARG1 (s1f / 发行-01 :ARG1 s1x :aspect habitual)
            :aspect performance)
        :ARG1-of (s1w / 闻名-01
            :reason (s1b / 报导-01
                :ARG0 s1x
                :ARG1 (s1a / and
                    :op1 (s1q1 / 奇闻)
                    :op2 (s1q2 / 轶事)
                    :op3 (s1q3 / 传奇 :mod (s1d / 都会))
                    :op4 (s1q4 / 新闻 :mod (s1e / 恶搞-01 :aspect state)))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2z / 综合-01
        :ARG0 (s2p / 周报 :mod (s2g / 该))
        :ARG1 (s2n / and
            :op1 (s2n1 / 新闻 :mod (s2k / 各式各样) :mod (s2q / 奇怪))
            :op2 (s2r / 专栏))
        :aspect habitual)
    :op2 (s2j / 经-01
        :ARG0 (s2c / 内容 :quant (s2m / 许多) :mod (s2o / 其中))
        :ARG1 (s2d / 程序
            :mod (s2e / 一般)
            :topic (s2f / 查证-01 :ARG1 (s2h / 新闻) :aspect habitual))
        :polarity -
        :aspect state))

# ::snt 3
# sentence level graph:
(s3h / 拥有-01
    :ARG0 (s3p / 周报 :mod (s3g / 该))
    :ARG1 (s3j / 节目
        :quant 1
        :unit (s3u / 个)
        :medium (s3t / 电视)
        :ARG0-of (s3s / 属-02 :ARG1 s3p :aspect state))
    :duration (s3d / 短暂)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4t / 停刊-01
        :ARG0 (s4z / 纸本
            :part-of (s4n / newspaper
                :name (s4nm / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :temporal (s4o / 目前)
        :aspect performance)
    :op2 (s4b / but-91
        :ARG2 (s4c / 继续-01
            :ARG0 s4n
            :ARG1 (s4f / 发行-01
                :ARG0 s4n
                :ARG1 (s4w / 网络版 :part-of s4n)
                :aspect habitual)
            :aspect activity)))

# ::snt 5
# sentence level graph:
(s5c / 称为-01
    :ARG1 (s5p / 周报 :mod (s5g / 该))
    :ARG2 (s5r / 报纸
        :ARG1-of (s5h / have-degree-91
            :ARG2 (s5f / 富-01 :ARG1 (s5i / 创意) :aspect state)
            :ARG3 (s5z / 最))
        :place (s5s / 上
            :op1 (s5l / 历史
                :mod (s5k / country :name (s5nm / name :op1 "美国")))))
    :reason (s5n / 内容 :possessor s5p :mod (s5d / 荒诞不经))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6c / 创刊-01
    :ARG0 (s6n / newspaper
        :name (s6nm / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :temporal (s6d / date-entity :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / have-reason-91
    :ARG1 (s7c / 创立-01
        :ARG0 (s7f / individual-person
            :name (s7nm1 / name :op1 "格内洛索" :op2 "·" :op3 "波普")
            :ARG1-of (s7o / have-org-role-92
                :ARG3 (s7i / 人 :ARG0-of (s7j / 创始-00 :aspect state))))
        :ARG1 (s7w / newspaper
            :name (s7nm2 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
            :mod (s7b / 版面 :mod (s7h / 黑白)))
        :purpose (s7y / 运用-01
            :ARG0 s7f
            :ARG1 (s7p2 / 印刷机
                :mod (s7h2 / 黑白)
                :ARG1-of (s7l / 遗留-01 :aspect performance))
            :manner (s7d / 充分)
            :aspect process)
        :purpose (s7a / 容纳-01
            :ARG0 s7w
            :ARG1 (s7t / 文章
                :mod (s7n / 那些)
                :ARG0-of (s7g / 符合-01
                    :ARG1 (s7s / 标准 :possessor s7p)
                    :polarity -
                    :aspect state))
            :aspect habitual)
        :aspect performance)
    :ARG2 (s7e / 改为-01
        :ARG1 (s7v1 / 版面
            :mod (s7h3 / 黑白)
            :part-of (s7p / newspaper
                :name (s7nm3 / name :op1 "《" :op2 "国家" :op3 "询问" :op4 "报" :op5 "》")
                :ARG1-of (s7x / identity-91 :ARG2 (s7k / 小报 :mod (s7q / 八卦)))
                :possessor s7f))
        :ARG2 (s7v2 / 版面 :mod (s7cc / 彩色) :part-of s7p)
        :aspect process))

# ::snt 8
# sentence level graph:
(s8c / 成-01
    :ARG1 (s8p / 印刷-01 :mod (s8h / 黑白) :aspect habitual)
    :ARG2 (s8t / 特色 :possessor (s8k / 刊 :mod (s8g / 该)))
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9d / 达到-01
    :ARG1 (s9l / 量
        :quant-of (s9f / 发行-01
            :ARG1 (s9n / newspaper
                :name (s9nm / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
            :aspect habitual)
        :ARG1-of (s9q / have-quant-91 :ARG2 1200000 :unit (s9u / 份)))
    :temporal (s9t / date-entity :era 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10d / 跌-01
    :ARG1 (s10l / 量
        :quant-of (s10f / 发行-01
            :ARG1 (s10k / 刊 :mod (s10g / 该))
            :aspect habitual)
        :ARG1-of (s10q / have-quant-91 :ARG2 83000 :unit (s10u / 份)))
    :temporal (s10t / date-entity :year 2007)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11s / 停止-01
        :ARG0 (s11c / company
            :name (s11nm1 / name :op1 "美国" :op2 "媒体" :op3 "公司")
            :ARG1-of (s11i / identity-91 :ARG2 (s11g / 公司 :mod (s11p / 母))))
        :ARG1 (s11f / 发行-01
            :ARG1 (s11n / newspaper
                :name (s11nm2 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
            :aspect habitual)
        :temporal (s11d / date-entity :year 2007 :month 7)
        :aspect performance)
    :op2 (s11b / but-91
        :ARG2 (s11k / 继续-01
            :ARG1 (s11v / 生存-01
                :ARG0 (s11w / 网络版 :part-of s11n)
                :aspect state)
            :aspect activity)))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12s / 宣称-01
            :ARG0 (s12n / newspaper
                :name (s12nm / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
            :ARG1 (s12r / 真实-01
                :ARG0 (s12p / 报导-01 :ARG0 s12n :aspect habitual)
                :aspect state)
            :aspect state)
        :op2 (s12i / identity-91
            :ARG1 (s12l / 标语 :possessor s12n)
            :ARG2 (s12e / 报导-01
                :ARG1 (s12f / 事实)
                :mod (s12o / 只)
                :aspect habitual)
            :aspect state))
    :ARG2 (s12j / identity-91
        :ARG1 (s12m / 目的
            :purpose-of (s12d / 报导-01 :quant (s12q / 大部分) :aspect habitual))
        :ARG2 (s12h / 博君一笑)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / 报导-01
        :ARG0 (s13t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s13c / 题材
            :example (s13e / and
                :op1 (s13e1 / 外星人)
                :op2 (s13e2 / 航天员 :mod (s13m / 古代))
                :op3 (s13e3 / 旅行 :mod (s13m2 / 时间))
                :op4 (s13e4 / 大脚)
                :op5 (s13e5 / 欧帕兹)
                :op6 (s13e6 / 等)))
        :frequency (s13f / 经常)
        :aspect habitual)
    :op2 (s13r / 创造-01
        :ARG0 s13t
        :ARG1 (s13v / 人物
            :quant (s13q / 一些)
            :mod (s13w / 虚拟)
            :ARG1-of (s13x / 出现-01
                :frequency (s13y / 重复)
                :place (s13z / 新闻 :possessor s13t)
                :aspect habitual)
            :example (s13g / and
                :op1 (s13g1 / 男孩 :mod (s13h / 蝙蝠))
                :op2 (s13g2 / person
                    :name (s13nm / name :op1 "P" :op2 "'" :op3 "Lod")
                    :ARG1-of (s13i / identity-91 :ARG2 (s13j / 外星人) :aspect state))
                :op3 (s13g3 / 等)))
        :mod (s13k / 甚至)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14s / 算是-01
    :ARG1 (s14z / 最大宗 :mod (s14q / 其中))
    :ARG2 (s14h / 活动
        :topic (s14w / 外星人)
        :place (s14p / planet :name (s14nm / name :op1 "地球")))
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15z / 指-02
        :ARG1 (s15y / 有-03
            :ARG0 (s15c / and
                :op1 (s15h / individual-person
                    :name (s15nm1 / name :op1 "希拉里" :op2 "·" :op3 "克林顿")
                    :ARG1-of (s15r / have-rel-role-92
                        :ARG3 (s15f / 第一夫人
                            :mod (s15q / 前)
                            :place (s15k / country :name (s15nm2 / name :op1 "美国")))))
                :op2 (s15p / person
                    :name (s15nm3 / name :op1 "P" :op2 "'" :op3 "Lod")
                    :ARG1-of (s15i / identity-91 :ARG2 (s15j / 外星人) :aspect state)))
            :ARG1 (s15g / 关系 :mod (s15l / 暧昧))
            :aspect state)
        :aspect performance)
    :op2 (s15d / 领养-00
        :ARG0 s15h
        :ARG1 (s15b / 宝宝 :mod (s15e / 外星))
        :temporal (s15t / 后来)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 报导-01
        :ARG0 (s16p / 刊 :mod (s16v / 该))
        :ARG1 (s16s / 支持-01
            :ARG0 (s16w / 外星人)
            :ARG1 (s16u / individual-person
                :name (s16nm1 / name :op1 "布什")
                :ARG1-of (s16o / have-org-role-92 :ARG3 (s16z / 总统))))
        :temporal (s16e / event
            :name (s16nm2 / name :op1 "2000" :op2 "年" :op3 "总统大选"))
        :aspect performance)
    :op2 (s16x / 注销-00
        :ARG0 s16p
        :ARG1 (s16h / 照片
            :mod (s16y / 合成)
            :ARG1-of (s16k / 握手-01 :ARG0 (s16d / 双方) :aspect performance))
        :aspect performance)
    :op3 (s16c / 指-02
        :ARG0 s16p
        :ARG1 (s16q / 当选-01
            :ARG0 (s16l / individual-person :name (s16nm3 / name :op1 "柯林顿"))
            :manner (s16r / 背书-00 :ARG0 s16w :aspect performance)
            :temporal (s16t / date-entity :year 1992)
            :aspect performance)
        :mod (s16g / 甚至)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17r / 荒唐-01
        :ARG0 (s17n / 内容 :possessor (s17p / 周报))
        :aspect state)
    :ARG2 (s17y / 有-06
        :ARG0 (s17e / 编辑 :possessor s17p)
        :ARG1 (s17d / 点出-01
            :ARG0 s17e
            :ARG1 (s17a / and
                :op1 (s17f / 荒谬-01
                    :ARG0 (s17x / 新闻 :mod (s17z / 真实))
                    :aspect state)
                :op2 (s17k / 可笑-01 :ARG0 s17x :aspect state))
            :place (s17t / 标题)
            :aspect performance)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18h / have-example-91
    :ARG1 (s18i / implicit-predicate)
    :ARG2 (s18k / 刊登-01
        :ARG0 (s18t / thing :refer-person 3rd :refer-number singular)
        :ARG1 (s18p / publication
            :name (s18nm / name :op1 "「" :op2 "苏联" :op3 "复制" :op4 "一万个" :op5 "希特勒" :op6 "」")
            :quant 1
            :unit (s18u / 篇))
        :place (s18l / 位置 :mod (s18d / 显著))
        :temporal (s18z / 争论-01
            :ARG0 (s18w / 全世界)
            :ARG1 (s18q / 问题 :mod (s18r / 道德) :topic (s18c / 复制人))
            :aspect activity)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19b / 报导-01
    :ARG0 (s19t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s19p / publication
        :name (s19nm / name :op1 "「" :op2 "美国" :op3 "买通" :op4 "外星人" :op5 "去" :op6 "追杀" :op7 "宾拉登" :op8 "」")
        :quant 1
        :unit (s19u / 篇))
    :purpose (s19s / 讽刺-01
        :ARG0 s19t
        :ARG1 (s19z / 政策
            :mod (s19w / 外交)
            :possessor (s19c / country :name (s19nm2 / name :op1 "美国")))
        :aspect process)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20t / 贴到-01
    :ARG0 (s20z / 者 :ARG0-of (s20h / 好事-00 :aspect habitual))
    :ARG1 (s20x / 新闻
        :quant 1
        :unit (s20u / 篇)
        :part-of (s20k / 刊 :mod (s20v / 该))
        :ARG1-of (s20i / identity-91
            :ARG2 (s20p / publication
                :name (s20nm1 / name :op1 "「" :op2 "12" :op3 "位" :op4 "美国" :op5 "参议员" :op6 "是" :op7 "外星人" :op8 "！" :op9 "」"))
            :aspect state))
    :ARG2 (s20w / 墙上
        :part-of (s20o / organization
            :name (s20nm2 / name :op1 "美国" :op2 "参议院" :op3 "记者团")))
    :mod (s20g / 甚至)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21b / 批评-01
    :ARG0 (s21r / 记者 :quant (s21q / 某些))
    :manner (s21k / 开玩笑-01 :ARG0 s21r :aspect activity)
    :ARG1 (s21s / 少算-00
        :ARG0 (s21x / 新闻 :mod (s21g / 该))
        :ARG1 (s21w / 外星人
            :quant (s21o / or :op1 3 :op2 4)
            :unit (s21u / 个)
            :mod (s21z / 至少)
            :place (s21p / 中 :op1 (s21c / 参议院)))
        :aspect performance)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22k / 坚持-01
    :ARG0 (s22n / newspaper
        :name (s22nm / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s22b / 报导-01
        :ARG0 s22n
        :ARG1 (s22e / 事件
            :mod (s22x / 新闻)
            :mod (s22g / 怪异)
            :mod (s22t / 这些)
            :ARG1-of (s22h / 忽略-01
                :ARG0 (s22m / 媒体 :mod (s22z / 主流))
                :aspect habitual))
        :aspect habitual)
    :mod (s22o / 只有)
    :temporal (s22z2 / 转向-01
        :ARG0 (s22s / 小报 :mod (s22q / 其他) :mod (s22r / 八卦))
        :manner (s22f / 纷纷)
        :ARG1 (s22d / 报导-01
            :ARG0 s22s
            :ARG1 (s22a / and
                :op1 (s22y / 隐私 :mod (s22i / 名人))
                :op2 (s22c / 八卦)))
        :aspect process)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23s / 言-02
    :ARG0 (s23p / individual-person
        :name (s23nm / name :op1 "马克" :op2 "·" :op3 "米勒")
        :ARG1-of (s23i / identity-91
            :ARG2 (s23z / 作者
                :part-of (s23n / 新闻
                    :quant (s23q / 数百篇)
                    :mod (s23o / 其中)
                    :part-of (s23k / 刊 :mod (s23y / 该))))
            :aspect state))
    :ARG1 (s23v / 虚构-01
        :ARG1 (s23t / 新闻 :mod (s23r / 这些))
        :mod (s23w / percentage-entity :value 100)
        :aspect state)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24h / have-mod-91
        :ARG1 (s24c / 内容)
        :ARG2 (s24d / 荒诞不经)
        :aspect state)
    :ARG2 (s24a / and
        :op1 (s24z / 遵循-01
            :ARG0 (s24n / 内容
                :mod (s24x / 新闻)
                :possessor (s24p / newspaper
                    :name (s24nm / name :op1 "世界" :op2 "新闻" :op3 "周报")))
            :ARG1 (s24g / 格式 :mod (s24f / 报导-01 :ARG1 (s24y / 新闻) :aspect habitual))
            :manner (s24m / 严格)
            :aspect habitual)
        :op2 (s24e / have-91
            :ARG1 s24n
            :ARG2 (s24u / 用语
                :mod (s24o / 常见)
                :mod (s24w / 新闻)
                :example (s24q / and
                    :op1 (s24r / 日期 :mod (s24s / 报导-01 :aspect habitual))
                    :op2 (s24t / 来源 :mod (s24v / 新闻))
                    :op3 (s24k / 说法 :mod (s24l / 专家))
                    :op4 (s24j / 等等)))
            :aspect state)))

# ::snt 25
# sentence level graph:
(s25t / 告诉-01
    :ARG0 (s25e / 编辑
        :ARG3-of (s25o / have-org-role-92
            :ARG2 (s25k / 刊 :mod (s25ad / 该))))
    :ARG2 (s25m / individual-person :name (s25nm / name :op1 "米勒"))
    :ARG1 (s25r / have-reason-91
        :ARG1 (s25b / 必须-01
            :ARG0 (s25x / 新闻
                :ARG1-of (s25w / 写-01 :ARG0 s25m :aspect performance))
            :ARG1 (s25y / 有-04
                :ARG1 (s25q / 事 :mod (s25z / 这么) :unit (s25u / 回) :quant 1)
                :manner (s25v / 看-05)
                :aspect state)
            :aspect state)
        :ARG2 (s25c / 必须-01
            :ARG0 s25e
            :ARG1 (s25d / 满足-01
                :ARG0 s25e
                :ARG1 (s25a / and
                    :op1 (s25f / 读者
                        :quant (s25h / 一半)
                        :ARG0-of (s25i / 认真-01 :aspect state))
                    :op2 (s25j / 读者
                        :quant (s25l / 另一半)
                        :ARG0-of (s25n / 看-01
                            :ARG1 (s25p / 新闻 :mod (s25s / 这些))
                            :ARG2 (s25aa / 笑话)
                            :manner (s25ab / 纯粹)
                            :aspect habitual)))
                :aspect process)
            :aspect state))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26r / 回忆-01
        :ARG0 (s26e / 编辑 :quant 1 :unit (s26u / 位))
        :ARG1 (s26n / 新闻
            :quant 1
            :unit (s26q / 个)
            :ARG1-of (s26w / 写-01 :ARG0 s26e :aspect performance)
            :ARG1-of (s26i / identity-91
                :ARG2 (s26h / have-reason-91
                    :ARG1 (s26c / consecutive
                        :op1 (s26j / 节食-01 :ARG0 (s26p / 人 :quant 1) :aspect performance)
                        :op2 (s26k / 饿-01 :ARG0 s26p :degree intensifier :aspect state)
                        :op3 (s26l / 拿着-01 :ARG0 s26p :ARG1 (s26x / 斧头) :aspect activity)
                        :op4 (s26m / 追-01 :ARG0 s26p :ARG1 (s26z / 侏儒) :aspect activity))
                    :ARG2 (s26y / 看成-01 :ARG0 s26p :ARG1 s26z :ARG2 (s26o / 鸡) :aspect performance))
                :aspect state))
        :temporal (s26t / 受访-01 :ARG0 s26e :aspect performance)
        :aspect performance)
    :op2 (s26b / but-91
        :ARG1 (s26v / 虚构-01 :ARG1 s26n :mod (s26g / 完全) :aspect state)
        :ARG2 (s26d / 必须-01
            :ARG0 s26e
            :ARG1 (s26f / 写成-01
                :ARG0 s26e
                :ARG1 s26n
                :result (s26s / 有-04 :ARG1 (s26aa / 那么回事) :aspect state)
                :aspect process)
            :aspect state)))

# ::snt 27
# sentence level graph:
(s27h / 怀疑-01
    :ARG0 (s27n / newspaper
        :name (s27nm / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s27z / 真实-01
        :ARG0 (s27b / 报导-01 :ARG0 s27n :aspect habitual)
        :aspect state)
    :polarity -
    :manner (s27g / 公开)
    :temporal (s27t / 以前 :op1 (s27d / date-entity :year 2004))
    :aspect state)

# ::snt 28
# sentence level graph:
(s28k / 开始-01
    :ARG1 (s28j / 加注-00
        :ARG0 (s28f / 刊 :mod (s28g / 该))
        :ARG1 (s28w / 警语
            :ARG1-of (s28i / identity-91
                :ARG2 (s28p / 抛开-01
                    :mode imperative
                    :ARG0 (s28d / 读者)
                    :ARG1 (s28x / 信任-01 :ARG0 s28d :polarity - :aspect state)
                    :temporal (s28q / 暂时)
                    :purpose (s28y / 娱乐-01 :aspect state)
                    :aspect process)
                :aspect state))
        :aspect performance)
    :temporal (s28t / date-entity :year 2004)
    :aspect performance)

# ::snt 29
# sentence level graph:
(s29r / have-reason-91
    :ARG1 (s29d / 导致-01
        :ARG1 (s29a / and
            :op1 (s29y / 引用-01
                :ARG0 (s29m / 媒体
                    :mod (s29b / 不明就里)
                    :medium (s29z / 中文))
                :ARG1 (s29t / 报导-01
                    :mod (s29j / 假)
                    :topic (s29f / 飞碟 :mod (s29g / 外星人))
                    :aspect performance)
                :aspect performance)
            :op2 (s29c / 成为-01
                :ARG1 s29t
                :ARG2 (s29p / 谣言 :medium (s29w / 网络))
                :aspect performance))
        :frequency (s29q / 有时)
        :aspect habitual)
    :ARG2 (s29h / 有-04
        :ARG1 (s29i / 事 :mod (s29k / 这么) :unit (s29u / 回) :quant 1)
        :manner (s29v / 看-05)
        :aspect state))

# ::snt 30
# sentence level graph:
(s30z / 著名-01
    :ARG0 (s30x / 新闻
        :mod (s30o / 其中)
        :ARG1-of (s30i / identity-91
            :ARG2 (s30h / 怀孕-01 :ARG0 (s30m / 木乃伊) :aspect performance)
            :aspect state))
    :ARG2-of (s30d / have-degree-91 :ARG3 (s30t / 最))
    :aspect state)

# ::snt 31
# sentence level graph:
(s31b / 表示-02
    :ARG0 (s31x / 新闻 :mod (s31g / 该))
    :ARG1 (s31a / and
        :op1 (s31r / 响应-01
            :ARG0 (s31m / 木乃伊
                :quant 1
                :unit (s31u / 个)
                :ARG1-of (s31c / 出土-01 :aspect performance))
            :ARG1 (s31h / 呼唤-01
                :ARG0 (s31k / 看守人 :mod (s31p / 博物馆))
                :ARG1 (s31l / 爱)
                :aspect performance)
            :aspect performance)
        :op2 (s31d / 怀-02
            :ARG0 s31m
            :ARG1 (s31i / 孩子 :possessor s31k)
            :mod (s31j / 甚至)
            :aspect state))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32h / 历经-01
        :ARG0 (s32x / 新闻 :mod (s32t / 此))
        :ARG1 (s32b / and
            :op1 (s32r / 报导-01
                :ARG0 (s32n / and
                    :op1 (s32w / newspaper
                        :name (s32nm1 / name :op1 "《" :op2 "文汇报" :op3 "》")
                        :place (s32c / city :name (s32nm2 / name :op1 "香港")))
                    :op2 (s32y / newspaper
                        :name (s32nm3 / name :op1 "中国" :op2 "新浪网")))
                :aspect performance)
            :op2 (s32f / 转寄-00 :ARG1 (s32i / 信件 :quant (s32q / 大量)) :aspect performance))
        :aspect performance)
    :op2 (s32l / 流传-01 :ARG1 s32x :degree intensifier :aspect process)
    :op3 (s32p / 评为-01
        :ARG1 s32x
        :ARG2 (s32o / thing
            :ARG1-of (s32z / include-91
                :ARG2 (s32k / 新闻
                    :mod (s32m / 假)
                    :mod (s32d / 十大)
                    :temporal (s32e / date-entity :year 2002))
                :aspect state))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33y / 引用-01
    :ARG0 (s33n / newspaper :name (s33nm / name :op1 "凤凰网"))
    :ARG1 (s33x / 新闻 :mod (s33g / 该))
    :temporal (s33d / 直到 :op1 (s33t / date-entity :year 2012))
    :aspect activity)

# ::snt 34
# sentence level graph:
(s34y / 引用-01
    :ARG0 (s34n / newspaper
        :name (s34nm1 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s34r / 报导-01
        :ARG1 (s34p / 拍到-01
            :ARG0 (s34a / government-organization :name (s34nm2 / name :op1 "NASA"))
            :ARG1 (s34z / 照片
                :quant 1
                :unit (s34u / 张)
                :topic (s34t / 天国 :mod (s34m / 宇宙)))
            :temporal (s34d / date-entity :year 1993)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35s / 摄-00
        :ARG0 (s35n / government-organization :name (s35nm1 / name :op1 "NASA"))
        :ARG1 (s35p / 照
            :mod (s35q / 这张)
            :mod (s35c / 城市 :mod (s35t / 天国))
            :ARG0-of (s35h / 散发-01
                :ARG1 (s35g / 光芒 :mod (s35i / 璀璨))
                :place (s35j / 中 :op1 (s35k / 黑暗))
                :aspect state))
        :instrument (s35w / product :name (s35nm2 / name :op1 "哈伯" :op2 "望远镜"))
        :temporal (s35f / 前
            :op1 (s35u / temporal-quantity :quant 16 :unit (s35v / 年)))
        :mod (s35o / 据传)
        :aspect performance)
    :op2 (s35x / 引起-01
        :ARG0 s35p
        :ARG1 (s35y / 兴趣
            :possessor (s35z / individual-person
                :name (s35nm3 / name :op1 "柯林顿")
                :ARG1-of (s35l / have-org-role-91
                    :ARG2 (s35m / country :name (s35nm4 / name :op1 "美国"))
                    :ARG3 (s35r / 总统 :mod (s35e / 前)))))
        :aspect performance)
    :op3 (s35b / 请求-01
        :ARG0 (s35d / individual-person
            :name (s35nm5 / name :op1 "若望" :op2 "·" :op3 "保禄" :op4 "二世")
            :ARG1-of (s35ab / have-org-role-92 :ARG3 (s35ac / 教宗))
            :ARG0-of (s35ad / 故-01 :aspect state))
        :ARG1 (s35ae / 看-01 :ARG0 s35d :ARG1 s35p :aspect performance)
        :aspect performance))

# ::snt 36
# sentence level graph:
(s36r / 引用-01
    :ARG0 (s36n / newspaper
        :name (s36nm1 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s36b / 报导-01
        :ARG1 (s36a / and
            :op1 (s36g / 公布-01
                :ARG0 (s36p / individual-person
                    :name (s36nm2 / name :op1 "克芬德" :op2 "·" :op3 "路丁" :op4 "博士")
                    :ARG1-of (s36i / identity-91
                        :ARG2 (s36x / 学家
                            :mod (s36y / 天文)
                            :mod (s36w2 / country :name (s36nm3 / name :op1 "美国"))
                            :quant 1
                            :unit (s36u / 位))
                        :aspect state))
                :ARG1 (s36f / 发现-01 :ARG0 s36p :mod (s36j / 惊人) :aspect performance)
                :temporal (s36d / date-entity :year 1995)
                :aspect performance)
            :op2 (s36s / 声称-01
                :ARG0 s36p
                :ARG1 (s36k / 看到-01
                    :ARG0 s36p
                    :ARG1 (s36l / 飞行-01
                        :ARG0 (s36h / 轰炸机
                            :quant 4
                            :unit (s36v / 架)
                            :place (s36w / country :name (s36nm4 / name :op1 "美国"))
                            :ARG0-of (s36q / 失踪-01
                                :temporal (s36t / 时期 :mod (s36c / 二战))
                                :aspect performance))
                        :manner (s36m / 编队-01 :aspect activity)
                        :place (s36o / 空域
                            :part-of (s36e / planet :name (s36nm5 / name :op1 "火星")))
                        :aspect activity)
                    :manner (s36z2 / 意外)
                    :temporal (s36g2 / 观察-01 :ARG0 s36p :ARG1 s36e :aspect activity)
                    :aspect performance)
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37y / 引用-01
    :ARG0 (s37n / newspaper
        :name (s37nm1 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s37r / 报导-01
        :ARG1 (s37k / 刊载-01
            :ARG1 (s37p / 照片
                :quant 1
                :unit (s37u / 张)
                :place (s37s / 上空
                    :part-of (s37c / city :name (s37nm2 / name :op1 "巴格达")))
                :ARG0-of (s37q / 酷似-01
                    :ARG1 (s37l / 脸庞 :mod (s37m / 狰狞) :possessor (s37d / 撒旦魔))
                    :aspect state))
            :manner (s37f / 大篇幅)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38i / identity-91
    :ARG1 (s38b / 标题 :mod (s38d / 大) :part-of (s38w / 文 :mod (s38g / 该)))
    :ARG2 (s38c / 出现-01
        :ARG1 (s38l / 脸庞 :possessor (s38s / 撒旦魔))
        :place (s38k / country :name (s38nm / name :op1 "伊拉克"))
        :aspect performance)
    :aspect state)

# ::snt 39
# sentence level graph:
(s39k / 刊登-01
    :ARG0 (s39w / 文 :mod (s39g / 该))
    :ARG1 (s39p / 照片
        :possessor (s39s / individual-person
            :name (s39nm1 / name :op1 "萨达姆")
            :ARG1-of (s39o / have-org-role-91
                :ARG2 (s39c / country :name (s39nm2 / name :op1 "伊拉克"))
                :ARG3 (s39z / 总统 :mod (s39q / 前)))))
    :place (s39r / 右下角 :part-of s39w)
    :manner (s39t / 特意)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40y / 引用-01
    :ARG0 (s40n / newspaper
        :name (s40nm1 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s40r / 报导-01
        :ARG1 (s40a / and
            :op1 (s40b / 拍到-01
                :ARG0 (s40c / government-organization :name (s40nm2 / name :op1 "NASA"))
                :ARG1 (s40d / 云图
                    :quant 1
                    :unit (s40e / 张)
                    :mod (s40f / 卫星
                        :mod (s40g / planet :name (s40nm3 / name :op1 "地球"))))
                :aspect performance)
            :op2 (s40h / 惊现-01
                :ARG1 (s40i / 脸孔 :mod (s40j / 邪恶) :mod (s40k / 撒旦))
                :place (s40l / 上面)
                :aspect performance)
            :op3 (s40m / 覆盖-01
                :ARG0 (s40o / 脸 :mod (s40p / 这张))
                :ARG1 (s40q / 地球 :quant (s40s / 半颗))
                :manner (s40t / 整整)
                :aspect state)
            :op4 (s40u / 吓坏-01
                :ARG0 (s40v / 表情 :ARG0-of (s40w / 龇牙裂嘴-01 :aspect state))
                :ARG1 (s40x / 人 :quant (s40z / 许多))
                :mode expressive
                :aspect performance)
            :op5 (s40aa / but-91
                :ARG1 (s40ab / 坚称-01
                    :ARG0 s40c
                    :ARG1 (s40ac / 纯属-01
                        :ARG0 (s40ad / 一切)
                        :ARG1 (s40ae / 巧合)
                        :aspect state)
                    :aspect performance)
                :ARG2 (s40af / 认为-02
                    :ARG0 (s40ag / and
                        :op1 (s40ah / 专家 :quant (s40ai / 许多))
                        :op2 (s40aj / 观测员 :mod (s40ak / 独立)))
                    :manner (s40al / 一致)
                    :ARG1 (s40am / identity-91
                        :ARG1 (s40an / 这)
                        :ARG2 (s40ao / 预兆
                            :mod (s40ap / 强大)
                            :topic (s40aq / 来临-01
                                :ARG1 (s40ar / 末日 :mod (s40as / 世界))
                                :temporal (s40at / 即将)
                                :aspect process))
                        :aspect state)
                    :aspect state)))
        :aspect performance)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41b / but-91
    :ARG1 (s41y / 要求-03
        :ARG0 (s41p / individual-person
            :name (s41nm1 / name :op1 "柯林顿")
            :ARG1-of (s41o / have-org-role-91
                :ARG2 (s41c / country :name (s41nm2 / name :op1 "美国"))
                :ARG3 (s41z / 总统 :mod (s41q / 前))))
        :ARG1 (s41f / 复制-01
            :ARG1 (s41h / 照片)
            :ARG2 (s41r / 人物
                :mod (s41s / 宗教)
                :ARG0-of (s41t / 具-01 :ARG1 (s41u / 影响力) :aspect state)
                :example (s41e / and
                    :op1 (s41v / individual-person :name (s41nm3 / name :op1 "葛培理" :op2 "牧师"))
                    :op2 (s41w / individual-person :name (s41nm4 / name :op1 "若望" :op2 "保禄" :op3 "二世"))
                    :op3 (s41x / 等)))
            :aspect process)
        :aspect performance)
    :ARG2 (s41k / 认为-02
        :ARG0 (s41d / 当局)
        :ARG1 (s41g / 具-01
            :ARG0 s41h
            :ARG1 (s41i / 意义 :mod (s41j / 任何))
            :polarity -
            :aspect state)
        :aspect state))

# ::snt 42
# sentence level graph:
(s42y / 引用-01
    :ARG0 (s42n / and
        :op1 (s42p / newspaper :name (s42nm1 / name :op1 "《" :op2 "人民报" :op3 "》"))
        :op2 (s42q / newspaper :name (s42nm2 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :op3 (s42r / newspaper :name (s42nm3 / name :op1 "新唐人" :op2 "电视")))
    :ARG1 (s42b / 报导-01
        :ARG1 (s42c / and
            :op1 (s42d / 发现-01
                :ARG1 (s42e / 芯片
                    :ARG1-of (s42f / 植入-00
                        :ARG0 (s42g / 外星人)
                        :aspect performance))
                :place (s42h / 上
                    :op1 (s42i / 头骨
                        :possessor (s42j / individual-person :name (s42nm4 / name :op1 "拿破仑"))))
                :aspect performance)
            :op2 (s42k / 达-01
                :ARG0 (s42l / 现代人)
                :ARG1 (s42m / 技术
                    :topic (s42o / 制造-01 :ARG1 s42e :aspect habitual))
                :polarity -
                :aspect state)
            :op3 (s42t / 制造-01
                :ARG0 s42g
                :ARG1 s42e
                :mod (s42v / 只有)
                :aspect process))
        :aspect performance)
    :cause-of (s42w / 引起-01 :ARG1 (s42x / 轩然大波) :aspect performance)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43c / 称-02
    :ARG0 (s43p / individual-person
        :name (s43nm1 / name :op1 "弗拉季米尔" :op2 "．" :op3 "阿扎扎")
        :ARG1-of (s43o1 / have-org-role-92
            :ARG2 (s43a / academic-organization
                :name (s43nm2 / name :op1 "俄罗斯" :op2 "应用" :op3 "飞碟学" :op4 "学会"))
            :ARG3 (s43h / 会长))
        :ARG1-of (s43o2 / have-org-role-92
            :ARG2 (s43b / academic-organization
                :name (s43nm3 / name :op1 "俄罗斯" :op2 "科学院"))
            :ARG3 (s43i / 院士)))
    :ARG1 (s43d / consecutive
        :op1 (s43e / 检查-01
            :ARG0 (s43f / 科学家
                :mod (s43g / country :name (s43nm4 / name :op1 "法国")))
            :ARG1 (s43j / 遗骸
                :possessor (s43k / individual-person :name (s43nm5 / name :op1 "拿破仑")))
            :manner (s43l / 秘密)
            :temporal (s43m / 曾)
            :aspect performance)
        :op2 (s43n / 发现-01
            :ARG0 s43f
            :ARG1 (s43q / 芯片
                :quant 1
                :unit (s43r / 枚)
                :mod (s43s / 神秘)
                :ARG1-of (s43t / 解释-01 :polarity - :aspect state))
            :place (s43u / 中 :op1 (s43v / 头骨 :possessor s43k))
            :aspect performance))
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44y / 引用-01
    :ARG0 (s44ne / newspaper
        :name (s44nm1 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s44r / 报导-01
        :ARG1 (s44g / 公布-01
            :ARG0 (s44s / 科学家
                :mod (s44c / country-region :name (s44nm2 / name :op1 "前" :op2 "苏联")))
            :ARG1 (s44x / 消息
                :quant 1
                :unit (s44u / 条)
                :mod (s44j / 惊人 :degree intensifier)
                :ARG1-of (s44i / identity-91
                    :ARG2 (s44t / 停放-01
                        :ARG1 (s44b / 轰炸机
                            :quant 1
                            :unit (s44v / 架)
                            :mod (s44w / 重型)
                            :place (s44k / country :name (s44nm3 / name :op1 "美国"))
                            :temporal (s44z / 时期 :mod (s44h / 二战)))
                        :place (s44p / 中
                            :op1 (s44q / 火山口
                                :part-of (s44m / 面
                                    :quant 1
                                    :ARG0-of (s44n / 背向-01
                                        :ARG1 (s44o / planet :name (s44nm4 / name :op1 "地球"))
                                        :aspect state)
                                    :part-of (s44l / planet :name (s44nm5 / name :op1 "月球")))))
                        :aspect state)
                    :aspect state))
            :temporal (s44d / date-entity :year 1987)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45d / 得知-01
    :ARG0 (s45s / 科学家
        :mod (s45c / country-region :name (s45nm / name :op1 "前" :op2 "苏联")))
    :ARG1 (s45x / 消息 :mod (s45z / 这个))
    :source (s45p / 照片
        :quant 1
        :unit (s45u / 组)
        :ARG1-of (s45f / 发回-01
            :ARG0 (s45w / 卫星 :mod (s45r / 人造))
            :aspect performance))
    :aspect performance)

# ::snt 46
# sentence level graph:
(s46x / 显示-01
    :ARG0 (s46p / 照片)
    :ARG1 (s46a / and
        :op1 (s46e / exist-91
            :ARG1 (s46s / 上
                :op1 (s46c / and
                    :op1 (s46m / 机身 :part-of (s46f / 飞机 :mod (s46g / 这)))
                    :op2 (s46n / 机翼 :part-of s46f)))
            :ARG2 (s46b / 标志
                :mod (s46h / 明显)
                :mod (s46i / armed-organization :name (s46nm / name :op1 "美国" :op2 "空军")))
            :aspect state)
        :op2 (s46j / 破坏-01
            :ARG0 (s46k / 陨石)
            :ARG1 (s46l / 地方 :quant (s46o / 有些) :part-of s46f)
            :aspect performance)
        :op3 (s46q / but-91
            :ARG2 (s46r / 完好-01 :ARG0 (s46t / 机体) :aspect state)))
    :aspect state)

# ::snt 47
# sentence level graph:
(s47b / but-91
    :ARG2 (s47x / 消失-01
        :ARG1 (s47f / 飞机 :mod (s47g / 这架))
        :source (s47m / 月球山)
        :manner (s47n / 神秘)
        :temporal (s47d / date-entity :year 1988 :month 7)
        :cause-of (s47k / 大惑不解-01
            :ARG0 (s47s / 科学家 :mod (s47t / 们))
            :aspect state)
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48y / 引用-01
    :ARG0 (s48n0 / newspaper :name (s48nm1 / name :op1 "环球网"))
    :ARG1 (s48r / 报导-01
        :ARG1 (s48h / have-reason-91
            :ARG1 (s48g / 遭到-01
                :ARG0 (s48j / individual-person
                    :name (s48nm2 / name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪"))
                :ARG1 (s48z / 诅咒-01
                    :ARG0 (s48w / 人 :mod (s48k0 / ethnic-group :name (s48nm3 / name :op1 "犹太")))
                    :ARG1 s48j
                    :aspect performance)
                :aspect performance)
            :ARG2 (s48c / 拒绝-01
                :ARG0 s48j
                :ARG1 (s48p / 派发-01
                    :ARG0 s48j
                    :ARG1 (s48q / 签证)
                    :affectee (s48u / 人
                        :quant 500
                        :unit (s48v / 名)
                        :mod (s48k / ethnic-group :name (s48nm4 / name :op1 "犹太"))
                        :ARG1-of (s48l / 送进-01
                            :ARG2 (s48m / 集中营
                                :mod (s48o / 死亡)
                                :mod (s48q2 / political-party :name (s48nm5 / name :op1 "纳粹")))
                            :aspect performance))
                    :aspect performance)
                :temporal (s48t / 担任-01
                    :ARG0 s48j
                    :ARG1 (s48d / 大使
                        :ARG3-of (s48e / have-org-role-92
                            :ARG2 (s48f / country :name (s48nm6 / name :op1 "英国"))))
                    :temporal (s48n / date-entity :century 20 :decade 30)
                    :aspect state)
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49y / 引用-01
    :ARG0 (s49a / and
        :op1 (s49a1 / newspaper :name (s49nm1 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :op2 (s49a2 / newspaper :name (s49nm2 / name :op1 "《" :op2 "自由" :op3 "时报" :op4 "》")))
    :ARG1 (s49r / 报导-01
        :ARG0 (s49n / newspaper
            :name (s49nm3 / name :op1 "美国" :op2 "世界" :op3 "新闻" :op4 "周报"))
        :ARG1 (s49c / 传-01
            :ARG1 (s49d / 下令-01
                :ARG0 (s49b / individual-person
                    :name (s49nm4 / name :op1 "宾拉登")
                    :ARG1-of (s49i / identity-91
                        :ARG2 (s49h / 首脑 :mod (s49m / 恐怖))
                        :aspect state))
                :ARG2 (s49e / 美女
                    :quant 8000
                    :unit (s49f / 名)
                    :ARG0-of (s49g / 染-02
                        :ARG1 (s49j / disease :name (s49nm5 / name :op1 "艾滋"))
                        :aspect state))
                :ARG1 (s49k / 勾引-01
                    :ARG0 s49e
                    :ARG1 (s49l / 大兵
                        :mod (s49o / country :name (s49nm6 / name :op1 "美国")))
                    :place (s49p / and :op1 (s49q / 夜总会) :op2 (s49s / 酒吧))
                    :manner (s49t / 专门)
                    :purpose (s49u / and
                        :op1 (s49v / 传播-01
                            :ARG0 s49e
                            :ARG1 (s49w / 绝症 :mod (s49x / 世纪))
                            :ARG2 s49l
                            :aspect process)
                        :op2 (s49z / 削弱-01
                            :ARG0 s49e
                            :ARG1 (s49aa / 战力
                                :possessor (s49ab / armed-organization
                                    :name (s49nm7 / name :op1 "美军")))
                            :aspect process))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50y / 引用-01
        :ARG0 (s50n / newspaper
            :name (s50nm1 / name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
        :ARG1 (s50r / 报导-01
            :ARG1 (s50h / have-reason-91
                :ARG1 (s50m / 卖-01
                    :ARG0 (s50b / individual-person
                        :name (s50nm2 / name :op1 "布什")
                        :ARG1-of (s50o / have-org-role-91
                            :ARG2 (s50c / country :name (s50nm3 / name :op1 "美国"))
                            :ARG3 (s50z / 总统)))
                    :ARG1 (s50d / state :name (s50nm4 / name :op1 "夏威夷"))
                    :ARG2 (s50e / country :name (s50nm5 / name :op1 "日本"))
                    :purpose (s50f / 还-01 :ARG0 s50b :ARG1 (s50g / 债) :aspect process)
                    :aspect process)
                :ARG2 (s50i / 庞大-01
                    :ARG0 (s50j / 数字
                        :topic (s50k / 国债
                            :mod (s50l / country :name (s50nm6 / name :op1 "美国"))))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s50p / 置-01
        :ARG1 (s50q / 新闻)
        :ARG2 (s50s / 头版 :part-of s50n)
        :aspect performance)
    :op3 (s50v / 报导-01
        :ARG0 (s50w / 媒体 :quant (s50x / 许多) :medium (s50aa / 网络))
        :manner (s50ab / 跟进)
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51y / 引用-01
    :ARG0 (s51a / and
        :op1 (s51a1 / newspaper :name (s51nm1 / name :op1 "新华网"))
        :op2 (s51a2 / newspaper :name (s51nm2 / name :op1 "《" :op2 "东森" :op3 "新闻" :op4 "报" :op5 "》"))
        :op3 (s51a3 / newspaper :name (s51nm3 / name :op1 "中央" :op2 "电视台" :op3 "网站"))
        :op4 (s51e / 等))
    :ARG1 (s51r / 报导-01
        :ARG1 (s51f / 形容-01
            :ARG1 (s51g / and
                :op1 (s51h / have-reason-91
                    :ARG1 (s51i / 开除-01
                        :ARG0 (s51j / 官员
                            :mod (s51k / 安全)
                            :ARG1-of (s51l / have-org-role-91
                                :ARG2 (s51m / building
                                    :name (s51nm4 / name :op1 "白宫")
                                    :place (s51n / country :name (s51nm5 / name :op1 "美国")))))
                        :ARG1 (s51o / 实习生
                            :quant 1
                            :mod (s51p / 年轻)
                            :mod (s51q / 女))
                        :aspect performance)
                    :ARG2 (s51s / 进入-01
                        :ARG0 s51o
                        :ARG1 s51m
                        :purpose (s51t / 引诱-01
                            :ARG0 s51o
                            :ARG1 (s51u / individual-person :name (s51nm6 / name :op1 "布什总统"))
                            :aspect process)
                        :aspect performance))
                :op2 (s51v / identity-91
                    :ARG1 (s51w / 操作者 :mod (s51x / 幕后))
                    :ARG2 (s51z / political-party
                        :name (s51nm7 / name :op1 "美国" :op2 "民主党"))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (s1i :overlap s1w)
               (s1s :before s1f)
               (s1f :overlap s1b)
               (document-creation-time :overlap s2z)
               (s2z :overlap s2j)
               (s2z :overlap s2f)
               (document-creation-time :before s3h)
               (s3h :overlap s3s)
               (document-creation-time :overlap s4o)
               (document-creation-time :depends-on s4t)
               (s4t :after s4c)
               (s4c :overlap s4f)
               (document-creation-time :overlap s5c)
               (s5c :overlap s5f)
               (document-creation-time :before s6d)
               (s6d :overlap s6c)
               (document-creation-time :before s7c)
               (s7c :before s7e)
               (s7c :overlap s7y)
               (s7c :overlap s7a)
               (s7a :overlap s7g)
               (s7y :before s7l)
               (s7c :overlap s7j)
               (document-creation-time :overlap s8c)
               (s8c :overlap s8p)
               (document-creation-time :before s9t)
               (s9t :overlap s9d)
               (s9d :overlap s9f)
               (s9d :overlap s9q)
               (document-creation-time :before s10t)
               (s10t :overlap s10d)
               (s10d :overlap s10f)
               (s10d :overlap s10q)
               (document-creation-time :before s11d)
               (s11d :overlap s11s)
               (s11s :overlap s11f)
               (s11s :overlap s11i)
               (s11s :after s11k)
               (s11k :overlap s11v)
               (document-creation-time :overlap s12s)
               (s12s :overlap s12r)
               (s12s :overlap s12p)
               (s12s :overlap s12i)
               (s12i :overlap s12e)
               (document-creation-time :overlap s12j)
               (s12j :overlap s12d)
               (document-creation-time :overlap s13b)
               (s13b :overlap s13r)
               (s13r :overlap s13x)
               (document-creation-time :overlap s14s)
               (document-creation-time :before s15y)
               (s15y :overlap s15z)
               (s15y :after s15d)
               (document-creation-time :before s15t)
               (s15t :overlap s15d)
               (document-creation-time :before s16e)
               (s16e :overlap s16b)
               (s16b :overlap s16s)
               (s16b :overlap s16x)
               (s16b :overlap s16c)
               (document-creation-time :before s16t)
               (s16t :overlap s16q)
               (s16q :overlap s16r)
               (document-creation-time :overlap s17r)
               (s17r :overlap s17y)
               (s17y :overlap s17d)
               (s17d :overlap s17f)
               (s17d :overlap s17k)
               (document-creation-time :before s18k)
               (s18k :overlap s18z)
               (document-creation-time :before s19b)
               (s19b :overlap s19s)
               (document-creation-time :before s20t)
               (s20t :before s20i)
               (s20t :overlap s20h)
               (document-creation-time :before s21b)
               (s21b :overlap s21k)
               (s21b :overlap s21s)
               (document-creation-time :overlap s22k)
               (s22k :overlap s22b)
               (s22k :overlap s22h)
               (s22k :overlap s22z2)
               (s22z2 :overlap s22d)
               (document-creation-time :before s23s)
               (s23s :overlap s23v)
               (s23s :overlap s23i)
               (document-creation-time :overlap s24h)
               (s24h :overlap s24z)
               (s24z :overlap s24e)
               (s24z :overlap s24f)
               (s24e :overlap s24s)
               (document-creation-time :before s25t)
               (s25t :overlap s25b)
               (s25b :overlap s25c)
               (s25b :before s25w)
               (s25b :overlap s25y)
               (s25c :overlap s25d)
               (s25d :overlap s25i)
               (s25d :overlap s25n)
               (document-creation-time :before s26r)
               (s26r :overlap s26t)
               (s26r :before s26w)
               (s26j :overlap s26k)
               (s26k :overlap s26l)
               (s26l :overlap s26m)
               (s26r :overlap s26v)
               (s26v :overlap s26d)
               (s26d :overlap s26f)
               (s26f :overlap s26s)
               (document-creation-time :before s27d)
               (s27d :before s27h)
               (s27h :overlap s27z)
               (s27h :overlap s27b)
               (document-creation-time :before s28t)
               (s28t :overlap s28k)
               (s28k :overlap s28j)
               (s28j :overlap s28i)
               (s28i :overlap s28p)
               (s28p :overlap s28x)
               (s28p :overlap s28y)
               (document-creation-time :overlap s28q)
               (document-creation-time :overlap s29h)
               (s29h :overlap s29d)
               (s29d :overlap s29y)
               (s29y :after s29c)
               (s29y :overlap s29t)
               (document-creation-time :before s30z)
               (s30z :overlap s30i)
               (s30i :overlap s30h)
               (document-creation-time :before s31b)
               (s31b :overlap s31r)
               (s31r :before s31h)
               (s31r :before s31c)
               (s31r :after s31d)
               (document-creation-time :before s32h)
               (document-creation-time :before s32e)
               (s32h :overlap s32r)
               (s32h :overlap s32f)
               (s32h :after s32l)
               (s32l :after s32p)
               (document-creation-time :before s33d)
               (s33d :overlap s33y)
               (document-creation-time :before s34y)
               (s34y :overlap s34r)
               (document-creation-time :before s34d)
               (s34d :overlap s34p)
               (s34r :before s34p)
               (document-creation-time :before s35f)
               (s35f :overlap s35s)
               (s35s :overlap s35h)
               (s35s :after s35x)
               (s35x :overlap s35b)
               (s35x :overlap s35l)
               (s35b :overlap s35ae)
               (s35b :overlap s35ab)
               (s35b :overlap s35ad)
               (document-creation-time :before s36r)
               (s36r :overlap s36b)
               (document-creation-time :before s36d)
               (s36d :overlap s36g)
               (s36g :overlap s36f)
               (s36g :overlap s36s)
               (s36s :overlap s36k)
               (s36k :overlap s36g2)
               (s36k :overlap s36l)
               (s36l :before s36q)
               (s36l :overlap s36m)
               (document-creation-time :before s37y)
               (s37y :overlap s37r)
               (s37r :before s37k)
               (s37k :overlap s37q)
               (document-creation-time :overlap s38i)
               (s38i :overlap s38c)
               (document-creation-time :overlap s39k)
               (s39k :overlap s39o)
               (document-creation-time :before s40y)
               (s40y :overlap s40r)
               (s40r :before s40b)
               (s40b :overlap s40h)
               (s40h :overlap s40m)
               (s40m :overlap s40u)
               (s40u :overlap s40w)
               (s40b :overlap s40ab)
               (s40ab :overlap s40ac)
               (s40ab :overlap s40af)
               (s40af :overlap s40am)
               (s40am :after s40aq)
               (document-creation-time :before s41y)
               (s41y :before s41k)
               (s41y :overlap s41f)
               (s41y :overlap s41o)
               (s41f :overlap s41t)
               (s41k :overlap s41g)
               (document-creation-time :before s42y)
               (s42y :overlap s42b)
               (s42b :before s42d)
               (s42d :before s42f)
               (s42d :overlap s42k)
               (s42k :overlap s42o)
               (s42o :overlap s42t)
               (s42y :after s42w)
               (document-creation-time :before s43c)
               (s43c :overlap s43o1)
               (s43c :overlap s43o2)
               (s43e :after s43n)
               (s43n :overlap s43t)
               (document-creation-time :before s44y)
               (s44y :overlap s44r)
               (document-creation-time :before s44d)
               (s44d :overlap s44g)
               (s44g :overlap s44i)
               (s44i :overlap s44t)
               (s44t :overlap s44n)
               (document-creation-time :before s45d)
               (s45d :before s45f)
               (document-creation-time :before s46x)
               (s46x :overlap s46e)
               (s46e :before s46j)
               (s46e :overlap s46r)
               (document-creation-time :before s47d)
               (s47d :overlap s47x)
               (s47x :after s47k)
               (document-creation-time :before s48y)
               (s48y :overlap s48r)
               (document-creation-time :before s48n)
               (s48n :overlap s48t)
               (s48t :overlap s48c)
               (s48c :overlap s48p)
               (s48p :before s48l)
               (s48c :after s48g)
               (s48g :overlap s48z)
               (s48t :overlap s48e)
               (document-creation-time :before s49y)
               (s49y :overlap s49r)
               (s49r :overlap s49c)
               (s49c :overlap s49d)
               (s49d :overlap s49i)
               (s49d :overlap s49g)
               (s49d :after s49k)
               (s49k :overlap s49v)
               (s49v :overlap s49z)
               (document-creation-time :before s50y)
               (s50y :overlap s50r)
               (s50r :overlap s50m)
               (s50m :after s50f)
               (s50m :overlap s50i)
               (s50m :overlap s50o)
               (s50y :overlap s50p)
               (s50p :after s50v)
               (document-creation-time :before s51y)
               (s51y :overlap s51r)
               (s51r :overlap s51f)
               (s51f :overlap s51i)
               (s51i :before s51s)
               (s51s :overlap s51t)
               (s51i :overlap s51l)
               (s51f :overlap s51v))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1s)
            (author :full-affirmative s1f)
            (author :full-affirmative s1w)
            (author :full-affirmative s1b)
            (author :full-affirmative s1e)
            (author :full-affirmative s2z)
            (author :full-negative s2j)
            (author :full-affirmative s2f)
            (author :full-affirmative s3h)
            (author :full-affirmative s3s)
            (author :full-affirmative s4t)
            (author :full-affirmative s4c)
            (author :full-affirmative s4f)
            (author :full-affirmative s5c)
            (author :full-affirmative s5f)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s7e)
            (author :full-affirmative s7y)
            (author :full-affirmative s7a)
            (author :full-negative s7g)
            (author :full-affirmative s7l)
            (author :full-affirmative s7j)
            (author :full-affirmative s7x)
            (author :full-affirmative s8c)
            (author :full-affirmative s8p)
            (author :full-affirmative s9d)
            (author :full-affirmative s9f)
            (author :full-affirmative s9q)
            (author :full-affirmative s10d)
            (author :full-affirmative s10f)
            (author :full-affirmative s10q)
            (author :full-affirmative s11s)
            (author :full-affirmative s11f)
            (author :full-affirmative s11i)
            (author :full-affirmative s11k)
            (author :full-affirmative s11v)
            (author :full-affirmative s12s)
            (author :full-affirmative s12r)
            (author :full-affirmative s12p)
            (author :full-affirmative s12i)
            (author :full-affirmative s12e)
            (author :full-affirmative s12j)
            (author :full-affirmative s12d)
            (author :full-affirmative s13b)
            (author :full-affirmative s13r)
            (author :full-affirmative s13x)
            (author :full-affirmative s13i)
            (author :neutral-affirmative s14s)
            (author :full-affirmative s15z)
            (author :full-affirmative s15y)
            (author :full-affirmative s15d)
            (author :full-affirmative s15r)
            (author :full-affirmative s15i)
            (author :full-affirmative s16b)
            (author :full-affirmative s16s)
            (author :full-affirmative s16x)
            (author :full-affirmative s16c)
            (author :full-affirmative s16q)
            (author :full-affirmative s16r)
            (author :full-affirmative s16k)
            (author :full-affirmative s16o)
            (author :full-affirmative s17r)
            (author :full-affirmative s17y)
            (author :full-affirmative s17d)
            (author :full-affirmative s17f)
            (author :full-affirmative s17k)
            (author :full-affirmative s18k)
            (author :full-affirmative s18z)
            (author :full-affirmative s19b)
            (author :full-affirmative s19s)
            (author :full-affirmative s20t)
            (author :full-affirmative s20h)
            (author :full-affirmative s20i)
            (author :full-affirmative s21b)
            (author :full-affirmative s21k)
            (author :full-affirmative s21s)
            (author :full-affirmative s22k)
            (author :full-affirmative s22b)
            (author :full-affirmative s22h)
            (author :full-affirmative s22z2)
            (author :full-affirmative s22d)
            (author :full-affirmative s23s)
            (author :full-affirmative s23i)
            (author :full-affirmative s23v)
            (author :full-affirmative s24h)
            (author :full-affirmative s24z)
            (author :full-affirmative s24f)
            (author :full-affirmative s24e)
            (author :full-affirmative s24s)
            (author :full-affirmative s25t)
            (author :full-affirmative s25b)
            (author :full-affirmative s25w)
            (author :full-affirmative s25y)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s25i)
            (author :full-affirmative s25n)
            (author :full-affirmative s26r)
            (author :full-affirmative s26w)
            (author :full-affirmative s26i)
            (author :full-affirmative s26j)
            (author :full-affirmative s26k)
            (author :full-affirmative s26l)
            (author :full-affirmative s26m)
            (author :full-affirmative s26y)
            (author :full-affirmative s26t)
            (author :full-affirmative s26v)
            (author :full-affirmative s26d)
            (author :full-affirmative s26f)
            (author :neutral-affirmative s26s)
            (author :full-negative s27h)
            (author :neutral-affirmative s27z)
            (author :full-affirmative s27b)
            (author :full-affirmative s28k)
            (author :full-affirmative s28j)
            (author :full-affirmative s28i)
            (author :full-affirmative s28p)
            (author :full-negative s28x)
            (author :full-affirmative s28y)
            (author :full-affirmative s29d)
            (author :full-affirmative s29y)
            (author :full-affirmative s29t)
            (author :full-affirmative s29c)
            (author :full-affirmative s29h)
            (author :full-affirmative s30z)
            (author :full-affirmative s30i)
            (author :full-affirmative s30h)
            (author :full-affirmative s31b)
            (author :full-affirmative s31r)
            (author :full-affirmative s31c)
            (author :full-affirmative s31h)
            (author :full-affirmative s31d)
            (author :full-affirmative s32h)
            (author :full-affirmative s32r)
            (author :full-affirmative s32f)
            (author :full-affirmative s32l)
            (author :full-affirmative s32p)
            (author :full-affirmative s32z)
            (author :full-affirmative s33y)
            (author :full-affirmative s34y)
            (author :full-affirmative s34r)
            (author :partial-affirmative s34p)
            (author :partial-affirmative s35s)
            (author :partial-affirmative s35h)
            (author :partial-affirmative s35x)
            (author :partial-affirmative s35b)
            (author :partial-affirmative s35ae)
            (author :partial-affirmative s35l)
            (author :partial-affirmative s35ab)
            (author :partial-affirmative s35ad)
            (author :full-affirmative s36r)
            (author :full-affirmative s36b)
            (author :partial-affirmative s36g)
            (author :partial-affirmative s36f)
            (author :partial-affirmative s36i)
            (author :partial-affirmative s36s)
            (author :partial-affirmative s36k)
            (author :partial-affirmative s36l)
            (author :partial-affirmative s36q)
            (author :partial-affirmative s36m)
            (author :partial-affirmative s36g2)
            (author :full-affirmative s37y)
            (author :full-affirmative s37r)
            (author :partial-affirmative s37k)
            (author :partial-affirmative s37q)
            (author :full-affirmative s38i)
            (author :full-affirmative s38c)
            (author :full-affirmative s39k)
            (author :full-affirmative s39o)
            (author :full-affirmative s40y)
            (author :full-affirmative s40r)
            (author :partial-affirmative s40b)
            (author :partial-affirmative s40h)
            (author :partial-affirmative s40m)
            (author :partial-affirmative s40u)
            (author :partial-affirmative s40w)
            (author :partial-affirmative s40ab)
            (author :partial-affirmative s40ac)
            (author :partial-affirmative s40af)
            (author :partial-affirmative s40am)
            (author :partial-affirmative s40aq)
            (author :full-affirmative s41y)
            (author :full-affirmative s41f)
            (author :full-affirmative s41t)
            (author :full-affirmative s41k)
            (author :full-negative s41g)
            (author :full-affirmative s41o)
            (author :full-affirmative s42y)
            (author :full-affirmative s42b)
            (author :partial-affirmative s42d)
            (author :partial-affirmative s42f)
            (author :full-negative s42k)
            (author :partial-affirmative s42o)
            (author :neutral-affirmative s42t)
            (author :full-affirmative s42w)
            (author :full-affirmative s43c)
            (author :full-affirmative s43e)
            (author :full-affirmative s43n)
            (author :partial-negative s43t)
            (author :full-affirmative s43o1)
            (author :full-affirmative s43o2)
            (author :full-affirmative s44y)
            (author :full-affirmative s44r)
            (author :partial-affirmative s44g)
            (author :partial-affirmative s44i)
            (author :partial-affirmative s44t)
            (author :partial-affirmative s44n)
            (author :full-affirmative s45d)
            (author :full-affirmative s45f)
            (author :full-affirmative s46x)
            (author :partial-affirmative s46e)
            (author :partial-affirmative s46j)
            (author :partial-affirmative s46r)
            (author :full-affirmative s47x)
            (author :full-affirmative s47k)
            (author :full-affirmative s48y)
            (author :full-affirmative s48r)
            (author :partial-affirmative s48g)
            (author :partial-affirmative s48z)
            (author :partial-affirmative s48c)
            (author :partial-affirmative s48p)
            (author :partial-affirmative s48l)
            (author :partial-affirmative s48t)
            (author :partial-affirmative s48e)
            (author :full-affirmative s49y)
            (author :full-affirmative s49r)
            (author :full-affirmative s49c)
            (author :partial-affirmative s49d)
            (author :partial-affirmative s49i)
            (author :partial-affirmative s49g)
            (author :partial-affirmative s49k)
            (author :partial-affirmative s49v)
            (author :partial-affirmative s49z)
            (author :full-affirmative s50y)
            (author :full-affirmative s50r)
            (author :partial-affirmative s50m)
            (author :partial-affirmative s50f)
            (author :partial-affirmative s50i)
            (author :partial-affirmative s50o)
            (author :full-affirmative s50p)
            (author :full-affirmative s50v)
            (author :full-affirmative s51y)
            (author :full-affirmative s51r)
            (author :full-affirmative s51f)
            (author :partial-affirmative s51i)
            (author :partial-affirmative s51l)
            (author :partial-affirmative s51s)
            (author :partial-affirmative s51t)
            (author :neutral-affirmative s51v))
    :coref ((s1n :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4n)
            (s4n :same-entity s5p)
            (s5p :same-entity s6n)
            (s6n :same-entity s7w)
            (s7w :same-entity s8k)
            (s8k :same-entity s9n)
            (s9n :same-entity s10k)
            (s10k :same-entity s11n)
            (s11n :same-entity s12n)
            (s12n :same-entity s13t)
            (s13t :same-entity s16p)
            (s16p :same-entity s17p)
            (s17p :same-entity s18t)
            (s18t :same-entity s19t)
            (s19t :same-entity s20k)
            (s20k :same-entity s22n)
            (s22n :same-entity s23k)
            (s23k :same-entity s24p)
            (s24p :same-entity s25k)
            (s25k :same-entity s27n)
            (s27n :same-entity s28f)
            (s28f :same-entity s49n)
            (s1f :same-event s4f)
            (s4f :same-event s11f)
            (s6c :same-event s7c)
            (s20x :same-entity s21x)
            (s30x :same-entity s31x)
            (s31x :same-entity s32x)
            (s32x :same-entity s33x)
            (s13g2 :same-entity s15p)
            (s16l :same-entity s35z)
            (s35z :same-entity s41p)
            (s16u :same-entity s50b)
            (s50b :same-entity s51u)
            (s23p :same-entity s25m)
            (s34a :same-entity s35n)
            (s35n :same-entity s40c)
            (s34z :same-entity s35p)
            (s34n :same-entity s36n)
            (s36n :same-entity s37n)
            (s37n :same-entity s40n)
            (s40n :same-entity s42q)
            (s42q :same-entity s44ne)
            (s44ne :same-entity s49a1)
            (s35d :same-entity s41w)
            (s42j :same-entity s43k)
            (s44s :same-entity s45s)
            (s44x :same-entity s45x)
            (s44b :same-entity s46f)
            (s46f :same-entity s47f)
            (s45p :same-entity s46p)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1n / newspaper
        :name (s1n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG2 (s1x / 小报
        :mod (s1x2 / 超市)
        :place (s1c / country
            :name (s1n3 / name
                :op1 "美国"))
        :ARG1-of (s1x3 / 发行-01
            :ARG1-of (s1x4 / 停止-01
                :mod (s1x6 / 已经)
                :aspect state)
            :aspect habitual)
        :quant 1
        :unit (s1x5 / 份)
        :ARG1-of (s1x7 / 闻名-01
            :reason (s1x8 / 报导-01
                :ARG0 s1x
                :ARG1 (s1a / and
                    :op1 (s1a2 / and
                        :op1 (s1x9 / 奇闻)
                        :op2 (s1x10 / 轶事))
                    :op2 (s1x11 / 传奇
                        :mod (s1x13 / 都会))
                    :op3 (s1x12 / 新闻
                        :mod (s1x14 / 恶搞)))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 综合-01
        :ARG0 (s2x2 / 周报
            :mod (s2x3 / 该))
        :ARG1 (s2a2 / and
            :op1 (s2x4 / 新闻
                :mod (s2x6 / 各式各样)
                :mod (s2x7 / 奇怪))
            :op2 (s2x5 / 专栏
                :mod s2x6
                :mod s2x7))
        :aspect habitual)
    :op2 (s2x8 / 经-01
        :ARG0 (s2x9 / 内容
            :quant (s2x10 / 许多)
            :mod (s2x11 / 其中))
        :ARG1 (s2x12 / 程序
            :ARG0-of (s2i2 / identity-91
                :ARG1 (s2x13 / 查证-01
                    :ARG1 (s2x14 / 新闻)
                    :aspect process))
            :mod (s2x15 / 一般))
        :mod (s2x16 / 都)
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 拥有-01
    :ARG0 (s3x2 / 周报
        :mod (s3x3 / 该))
    :ARG1 (s3x4 / 节目
        :medium (s3x5 / 电视)
        :ARG0-of (s3x6 / 属-02
            :ARG1 s3x2
            :aspect state)
        :quant 1
        :unit (s3x7 / 个))
    :mod (s3x8 / 也)
    :temporal (s3x9 / 曾经)
    :duration (s3x10 / 短暂)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 停刊-01
        :ARG0 (s4x5 / 纸本
            :part-of (s4n / newspaper
                :name (s4n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :temporal (s4x3 / 目前)
        :mod (s4x4 / 已经)
        :aspect performance)
    :ARG2 (s4x2 / 继续-01
        :ARG1 (s4x6 / 发行-01
            :ARG1 (s4x7 / 网络版)
            :aspect habitual)
        :mod (s4x8 / 仍)
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5x / 称为-01
    :ARG1 (s5x2 / 周报
        :mod (s5x3 / 该))
    :ARG2 (s5x4 / 报纸
        :ARG1-of (s5h / have-degree-91
            :ARG2 (s5x5 / 富-01
                :ARG1 (s5x6 / 创意)
                :aspect state)
            :ARG3 (s5x7 / 最))
        :temporal (s5x8 / 上
            :op1 (s5x9 / 历史
                :place (s5c / country
                    :name (s5n / name
                        :op1 "美国")))))
    :reason (s5x10 / 内容
        :possessor s5x2
        :mod (s5x11 / 荒诞不经))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6x / 创刊-01
    :ARG0 (s6n / newspaper
        :name (s6n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :temporal (s6d / date-entity
        :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7h / have-reason-91
    :ARG1 (s7h2 / have-purpose-91
        :ARG1 (s7x13 / 创立-01
            :ARG0 (s7i3 / individual-person
                :name (s7n5 / name
                    :op1 "格内洛索"
                    :op2 "·"
                    :op3 "波普")
                :ARG1-of (s7h3 / have-org-role-91
                    :ARG3 (s7x22 / 人
                        :ARG0-of (s7x23 / 创始-00
                            :aspect performance))))
            :ARG1 (s7x14 / 版面
                :mod (s7x15 / 黑白)
                :part-of (s7n3 / newspaper
                    :name (s7n4 / name
                        :op1 "《"
                        :op2 "世界"
                        :op3 "新闻"
                        :op4 "周报"
                        :op5 "》"))
                :ARG0-of (s7x17 / 容纳-01
                    :ARG1 (s7x18 / 文章
                        :mod (s7x19 / 那些)
                        :ARG0-of (s7x20 / 符合-01
                            :ARG1 (s7x21 / 标准
                                :possessor s7n)
                            :aspect state
                            :polarity -))
                    :aspect process))
            :aspect performance)
        :ARG2 (s7x8 / 运用-01
            :ARG1 (s7x10 / 印刷机
                :mod (s7x11 / 黑白)
                :ARG1-of (s7x12 / 遗留-01
                    :aspect performance))
            :manner (s7x9 / 充分)
            :aspect activity)
        :aspect state)
    :ARG2 (s7x / 改为-01
        :ARG1 (s7x4 / 版面
            :part-of (s7n / newspaper
                :name (s7n2 / name
                    :op1 "《"
                    :op2 "国家"
                    :op3 "询问"
                    :op4 "报"
                    :op5 "》")
                :ARG1-of (s7i2 / identity-91
                    :ARG2 (s7x5 / 小报
                        :mod (s7x6 / 旗下)
                        :mod (s7x7 / 八卦))))
            :mod (s7x16 / 黑白))
        :ARG2 (s7x2 / 版面
            :mod (s7x3 / 彩色))
        :aspect performance)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 成-01
    :ARG0 (s8x2 / 印刷-01
        :manner (s8x3 / 黑白)
        :aspect habitual)
    :ARG1 (s8x4 / 特色
        :possessor (s8x5 / 刊
            :mod (s8x6 / 该)))
    :mod (s8x7 / 也)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 达到-01
    :ARG0 (s9x2 / 量
        :quant-of (s9x3 / 发行-01
            :ARG1 (s9n / newspaper
                :name (s9n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :ARG1-of (s9h / have-quant-91
            :ARG2 1200000
            :unit (s9x4 / 份)))
    :temporal (s9d / date-entity
        :era 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 跌-01
    :ARG0 (s10x2 / 量
        :quant-of (s10x3 / 发行-01
            :ARG1 (s10x4 / 刊
                :mod (s10x5 / 该)))
        :ARG1-of (s10h / have-quant-91
            :ARG2 83000
            :unit (s10x7 / 份)))
    :temporal (s10d / date-entity
        :year 2007)
    :mod (s10x6 / 已经)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11b / but-91
    :ARG1 (s11x / 停止-01
        :ARG0 (s11c / company
            :name (s11n / name
                :op1 "美国"
                :op2 "媒体"
                :op3 "公司")
            :ARG1-of (s11i2 / identity-91
                :ARG2 (s11x6 / 公司
                    :mod (s11x7 / 母))))
        :ARG1 (s11x8 / 发行-01
            :ARG0 s11c
            :ARG1 (s11n2 / newspaper
                :name (s11n3 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》"))
            :aspect process)
        :temporal (s11d / date-entity
            :year 2007
            :month 7)
        :aspect performance)
    :ARG2 (s11x2 / 继续-01
        :ARG0 (s11x4 / 网络版
            :part-of (s11x5 / 周报))
        :ARG1 (s11x3 / 生存-01
            :ARG0 s11x4
            :aspect state)
        :temporal s11d
        :aspect activity))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12x / 宣称-01
            :ARG0 (s12n / newspaper
                :name (s12n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》"))
            :ARG1 (s12h / have-mod-91
                :ARG1 (s12x4 / 报导-01
                    :aspect habitual)
                :ARG2 (s12x3 / 真实)
                :mod (s12x2 / 都)
                :aspect state
                :quote s12x)
            :aspect performance)
        :op2 (s12i3 / identity-91
            :ARG1 (s12x5 / 标语
                :possessor s12n)
            :ARG2 (s12x6 / 报导-01
                :ARG0 s12n
                :ARG1 (s12x8 / 事实)
                :mod (s12x7 / 只)
                :aspect habitual
                :quote s12i3)
            :aspect state))
    :ARG2 (s12i2 / identity-91
        :ARG1 (s12x9 / 目的
            :purpose-of (s12x10 / 报导-01
                :mod (s12x11 / 大部分)
                :aspect habitual))
        :ARG2 (s12x12 / 博君一笑)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x2 / 报导-01
        :ARG0 (s13p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s13x4 / 题材
            :example (s13a2 / and
                :op1 (s13x5 / 外星人)
                :op2 (s13x6 / 航天员
                    :mod (s13x11 / 古代))
                :op3 (s13x7 / 旅行
                    :mod (s13x12 / 时间))
                :op4 (s13x8 / 大脚)
                :op5 (s13x9 / 欧帕兹)
                :op6 (s13x10 / 等)))
        :frequency (s13x3 / 经常)
        :aspect habitual)
    :op2 (s13x / 创造-01
        :ARG0 s13p
        :ARG1 (s13x13 / 人物
            :mod (s13x14 / 虚拟)
            :quant (s13x15 / 一些)
            :ARG0-of (s13x16 / 出现-01
                :ARG1 (s13x18 / 中
                    :op1 (s13x19 / 新闻
                        :possessor s13p))
                :frequency (s13x17 / 重复)
                :aspect habitual)
            :example (s13a3 / and
                :op1 (s13i2 / individual-person
                    :name (s13n / name
                        :op1 "蝙蝠"
                        :op2 "男孩"))
                :op2 (s13i3 / individual-person
                    :name (s13n2 / name
                        :op1 "外星人"
                        :op2 "P"
                        :op3 "'"
                        :op4 "Lod"))
                :op3 (s13x20 / 等)))
        :aspect performance
        :mod (s13x21 / 甚至)))

# ::snt 14
# sentence level graph:
(s14x / 算是-01
    :ARG0 (s14i2 / implicit-argument
        :ARG1-of (s14h / have-degree-91
            :ARG1 (s14x3 / 大)
            :ARG2 (s14x4 / 最)
            :ARG5 (s14x5 / 其中))
        :unit (s14x2 / 宗))
    :ARG1 (s14x6 / 活动-01
        :ARG0 (s14x7 / 外星人)
        :place (s14p / planet
            :name (s14n / name
                :op1 "地球"))
        :aspect activity)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15x / 指-02
    :ARG1 (s15c / consecutive
        :op1 (s15x3 / 有-03
            :ARG0 (s15a / and
                :op1 (s15i2 / individual-person
                    :name (s15n / name
                        :op1 "希拉里"
                        :op2 "·"
                        :op3 "克林顿")
                    :ARG1-of (s15h / have-rel-role-91
                        :ARG3 (s15x6 / 第一夫人
                            :mod (s15x7 / 前)
                            :place (s15c2 / country
                                :name (s15n2 / name
                                    :op1 "美国")))))
                :op2 (s15x11 / 外星人
                    :name (s15n4 / name
                        :op1 "P"
                        :op2 "'"
                        :op3 "Lod")))
            :ARG1 (s15x4 / 关系
                :mod (s15x5 / 暧昧))
            :aspect state
            :quote s15x)
        :op2 (s15x2 / 领养-00
            :ARG0 s15i2
            :ARG1 (s15x9 / 宝宝
                :mod (s15x10 / 外星))
            :aspect performance
            :quote s15x))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 报导-01
        :ARG0 (s16x4 / 刊
            :mod (s16x5 / 该))
        :ARG1 (s16x6 / 支持-01
            :ARG0 (s16x7 / 外星人)
            :ARG1 (s16x8 / 当-02
                :ARG0 (s16i2 / individual-person
                    :name (s16n / name
                        :op1 "布什"))
                :ARG1 (s16x9 / 总统))
            :aspect state)
        :quote s16x
        :temporal (s16e / event
            :name (s16n3 / name
                :op1 "2000"
                :op2 "年"
                :op3 "总统大选"))
        :aspect performance)
    :op2 (s16x2 / 注销-00
        :ARG0 s16x4
        :ARG1 (s16x10 / 照片
            :ARG1-of (s16x11 / 合成-01
                :aspect performance)
            :mod (s16x12 / 握手-01
                :ARG0 (s16x13 / 双方)
                :aspect process))
        :aspect performance)
    :op3 (s16x3 / 指-02
        :ARG0 s16x4
        :ARG1 (s16x14 / 当选-01
            :ARG0 (s16i3 / individual-person
                :name (s16n2 / name
                    :op1 "柯林顿"))
            :reason (s16x15 / 背书-00
                :ARG0 (s16x16 / 外星人)
                :aspect performance
                :quote s16x3)
            :temporal (s16d / date-entity
                :year 1992)
            :aspect performance
            :quote s16x3)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17x / 荒唐-01
        :ARG0 (s17x3 / 内容
            :part-of (s17x4 / 周报))
        :aspect state)
    :ARG2 (s17x2 / 有-06
        :ARG0 (s17x5 / 编辑
            :possessor s17x4)
        :ARG1 (s17x6 / 能力
            :ARG1-of (s17i2 / identity-91
                :ARG2 (s17x7 / 点出-01
                    :ARG0 s17x5
                    :ARG1 (s17a / and
                        :op1 (s17x8 / 荒谬-01
                            :ARG0 (s17x10 / 新闻
                                :ARG0-of (s17x11 / 真实-01
                                    :aspect state))
                            :aspect state)
                        :op2 (s17x9 / 可笑-01
                            :ARG0 s17x10
                            :aspect state))
                    :place (s17x12 / 标题)
                    :aspect habitual)
                :aspect state))
        :aspect state))

# ::snt 18
# sentence level graph:
(s18h / have-example-91
    :ARG1 (s18i2 / implicit-predicate)
    :ARG2 (s18x / 刊登-01
        :ARG0 (s18t / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s18x2 / 位置
            :ARG0-of (s18x3 / 显著-01
                :aspect state))
        :ARG2 (s18p / publication
            :name (s18n / name
                :op1 "「"
                :op2 "苏联"
                :op3 "复制"
                :op4 "一万个"
                :op5 "希特勒"
                :op6 "」")
            :unit (s18x4 / 篇)
            :quant 1)
        :temporal (s18x5 / 争论-01
            :ARG0 (s18x6 / 世界
                :mod (s18x7 / 全))
            :ARG1 (s18x8 / 问题
                :mod (s18x9 / 道德)
                :topic (s18x10 / 人
                    :ARG1-of (s18x11 / 复制-01
                        :aspect process)))
            :aspect activity)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19x / 报导-01
        :ARG0 (s19p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s19p2 / publication
            :name (s19n / name
                :op1 "「"
                :op2 "美国"
                :op3 "买通"
                :op4 "外星人"
                :op5 "去"
                :op6 "追杀"
                :op7 "宾拉登"
                :op8 "」")
            :unit (s19x7 / 篇)
            :quant 1)
        :mod (s19x3 / 也
            :unit (s19x4 / 篇)
            :quant 1)
        :aspect performance)
    :ARG2 (s19x2 / 讽刺-01
        :ARG0 s19p
        :ARG1 (s19x5 / 政策
            :topic (s19x6 / 外交)
            :possessor (s19c / country
                :name (s19n2 / name
                    :op1 "美国")))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20x / 贴到-01
    :ARG0 (s20x2 / 者
        :ARG0-of (s20x3 / 好事-00
            :aspect state))
    :ARG1 (s20x4 / 墙上
        :place-of (s20x5 / 记者团
            :place (s20b / building
                :name (s20n / name
                    :op1 "美国"
                    :op2 "参议院"))))
    :ARG2 (s20x6 / 新闻
        :unit (s20x7 / 篇)
        :quant 1
        :part-of (s20x8 / 刊
            :mod (s20x9 / 该))
        :ARG1-of (s20i2 / identity-91
            :ARG2 (s20p / publication
                :name (s20n2 / name
                    :op1 "「"
                    :op2 "12"
                    :op3 "位"
                    :op4 "美国"
                    :op5 "参议员"
                    :op6 "是"
                    :op7 "外星人"
                    :op8 "！"
                    :op9 "」"))
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 批评-01
        :ARG0 (s21x3 / 记者
            :quant (s21x4 / 某些))
        :manner (s21x5 / 开玩笑-01
            :ARG0 s21x3
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 道-01
        :ARG0 s21x3
        :ARG1 (s21x6 / 算-02
            :ARG0 (s21x7 / 新闻
                :mod (s21x8 / 该))
            :ARG1 (s21x9 / 外星人
                :place (s21g / government-organization
                    :name (s21n / name
                        :op1 "参议院"))
                :ARG0-of (s21x10 / 少-01
                    :ARG2 (s21o / or
                        :op1 3
                        :op2 4)
                    :mod (s21x12 / 至少)
                    :aspect state)
                :unit (s21x11 / 个))
            :aspect performance)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22h / have-temporal-91
    :ARG1 (s22x / 坚持-01
        :ARG0 (s22n2 / newspaper
            :name (s22n / name
                :op1 "《"
                :op2 "世界"
                :op3 "新闻"
                :op4 "周报"
                :op5 "》")
            :mod (s22x3 / 只有))
        :ARG1 (s22x2 / 报导-01
            :ARG1 (s22x4 / 事件
                :ARG1-of (s22x5 / 忽略-01
                    :ARG0 (s22x6 / 媒体
                        :mod (s22x7 / 主流))
                    :aspect performance)
                :mod (s22x8 / 怪异)
                :topic (s22x9 / 新闻))
            :aspect habitual)
        :aspect state)
    :ARG2 (s22x11 / 转向-01
        :ARG0 (s22x16 / 小报
            :topic (s22x17 / 八卦)
            :mod (s22x18 / 其他)
            :manner (s22x19 / 纷纷))
        :ARG2 (s22x12 / 报导-01
            :ARG1 (s22a / and
                :op1 (s22x13 / 隐私
                    :possessor (s22x15 / 名人))
                :op2 (s22x14 / 八卦))
            :aspect habitual)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 言-02
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "马克"
            :op2 "·"
            :op3 "米勒")
        :ARG0-of (s23i3 / implicit-predicate
            :ARG1 (s23x5 / 新闻
                :part-of (s23x6 / 刊
                    :mod (s23x7 / 该))
                :quant (s23x8 / 数
                    :op1 100)
                :unit (s23x9 / 篇)
                :mod (s23x10 / 其中))))
    :ARG1 (s23x2 / 虚构-01
        :ARG1 (s23x3 / 新闻
            :mod (s23x4 / 这些)
            :refer-number plural)
        :aspect state
        :mod (s23p / percentage-entity
            :value 100))
    :aspect state)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24h / have-mod-91
        :ARG1 (s24x / 内容)
        :ARG2 (s24x2 / 荒诞不经)
        :aspect state)
    :ARG2 (s24x3 / 遵循-01
        :ARG0 (s24x4 / 内容
            :part-of (s24x5 / 新闻
                :part-of (s24n2 / newspaper
                    :name (s24n / name
                        :op1 "世界"
                        :op2 "新闻"
                        :op3 "周报"))))
        :ARG1 (s24x7 / 格式
            :manner-of (s24x8 / 报导-01
                :ARG1 (s24x9 / 新闻)
                :aspect process)
            :ARG0-of (s24x10 / 有-03
                :ARG0-of (s24x11 / 用语
                    :ARG0-of (s24x12 / 常见-01
                        :aspect state)
                    :topic (s24x13 / 新闻)
                    :example (s24a / and
                        :op1 (s24x14 / 日期
                            :temporal-of (s24x15 / 报导-01
                                :aspect process))
                        :op2 (s24x16 / 来源
                            :source-of (s24x17 / 新闻))
                        :op3 (s24x18 / 说法
                            :source (s24x19 / 专家))))
                :aspect state))
        :manner (s24x6 / 严格)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 告诉-01
    :ARG0 (s25x29 / 编辑
        :ARG3-of (s25h2 / have-org-role-91
            :ARG2 (s25x3 / 刊
                :mod (s25x4 / 该))))
    :ARG1 (s25h / have-reason-91
        :ARG1 (s25x5 / 必须-01
            :ARG0 (s25x6 / 新闻
                :ARG1-of (s25x7 / 写-01
                    :ARG0 s25i3
                    :aspect habitual))
            :ARG1 (s25x8 / 看-05
                :ARG0 (s25x18 / 有-04
                    :ARG1 (s25x19 / 事
                        :mod (s25x20 / 这么)
                        :unit (s25x28 / 回)
                        :quant 1)
                    :aspect state)
                :manner (s25x9 / 表面上)
                :aspect state)
            :aspect state)
        :ARG2 (s25x10 / 必须-01
            :ARG1 (s25x11 / 满足-01
                :ARG2 (s25a / and
                    :op1 (s25x13 / 者
                        :ARG0-of (s25x14 / 读-01
                            :manner (s25x15 / 认真)
                            :aspect habitual)
                        :mod (s25x27 / 一半))
                    :op2 (s25x16 / 者
                        :ARG0-of (s25x17 / 读-01
                            :aspect habitual)
                        :ARG0-of (s25x21 / 看-10
                            :ARG1 (s25x22 / 新闻
                                :mod (s25x25 / 这些)
                                :refer-number plural)
                            :ARG2 (s25x23 / 笑话)
                            :manner (s25x24 / 纯粹)
                            :aspect habitual)
                        :mod (s25x26 / 另一半)))
                :temporal (s25x12 / 同时)
                :aspect state)
            :aspect state)
        :aspect state)
    :ARG2 (s25i3 / individual-person
        :name (s25n / name
            :op1 "米勒"))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 回忆-01
        :ARG0 (s26x2 / 编辑
            :unit (s26x3 / 位)
            :quant 1)
        :ARG1 (s26x5 / 新闻
            :quant 1
            :unit (s26x6 / 个)
            :ARG1-of (s26i2 / identity-91
                :ARG2 (s26h / have-reason-91
                    :ARG1 (s26h2 / have-reason-91
                        :ARG1 (s26x22 / 追-01
                            :ARG0 (s26i3 / individual-person
                                :refer-person 3rd
                                :refer-number singular)
                            :ARG1 (s26x28 / 侏儒)
                            :aspect endeavor
                            :manner (s26x21 / 拿-03
                                :ARG0 s26i3
                                :ARG1 (s26x24 / 斧头)
                                :aspect performance
                                :quote s26x7)
                            :purpose (s26x23 / 跑-01
                                :ARG0 s26i3
                                :aspect endeavor
                                :quote s26x7)
                            :quote s26x7)
                        :ARG2 (s26x18 / 饿-01
                            :ARG0 s26i3
                            :ARG2-of (s26h3 / have-degree-91
                                :ARG3 (s26x19 / 太))
                            :reason (s26x20 / 节食-01
                                :ARG0 s26i3
                                :aspect state
                                :quote s26x7)
                            :aspect state
                            :quote s26x7))
                    :ARG2 (s26x8 / 看成-01
                        :ARG0 s26i3
                        :ARG1 s26x28
                        :ARG2 (s26x26 / 鸡)
                        :aspect state
                        :quote s26x7))))
        :manner (s26x4 / 曾
            :ARG1-of (s26x7 / 写-01
                :ARG0 s26x2
                :aspect performance))
        :temporal (s26x13 / 受访-01
            :ARG0 s26x2
            :aspect performance)
        :aspect performance)
    :op2 (s26b / but-91
        :ARG1 (s26x9 / 虚构-01
            :ARG1 s26x5
            :mod (s26x12 / 完全)
            :aspect performance)
        :ARG2 (s26x10 / 必须-01
            :ARG0 (s26x11 / 写成-01
                :ARG0 s26x2
                :ARG1 (s26x14 / 有-04
                    :ARG1 (s26x15 / 事
                        :mod (s26x16 / 那么)
                        :unit (s26x17 / 回))
                    :aspect state
                    :mod (s26x27 / 似乎))
                :aspect performance)
            :aspect state)))

# ::snt 27
# sentence level graph:
(s27x / 怀疑-01
    :ARG0 (s27n2 / newspaper
        :name (s27n / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG1 (s27x2 / 真实性
        :possessor (s27x3 / 报导-01
            :ARG0 s27n2
            :aspect habitual))
    :manner (s27x4 / 公开)
    :temporal (s27x5 / 以前
        :op1 (s27d / date-entity
            :year 2004))
    :temporal (s27x6 / 从)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28x / 开始-01
    :ARG0 (s28x2 / 刊
        :mod (s28x3 / 该))
    :ARG1 (s28x4 / 加注-00
        :ARG1 (s28x5 / 警语
            :ARG1-of (s28i2 / identity-91
                :ARG1-of (s28x6 / 抛开-01
                    :ARG0 (s28x7 / 者
                        :ARG0-of (s28x8 / 读-01))
                    :ARG1 (s28x9 / 信任-01
                        :ARG0 s28x7
                        :polarity -
                        :aspect process)
                    :temporal (s28x10 / 暂时)
                    :reason (s28x11 / 娱乐)
                    :aspect process
                    :mode imperative)))
        :aspect habitual)
    :temporal (s28x12 / 开始
        :op1 (s28d / date-entity
            :year 2004))
    :aspect activity)

# ::snt 29
# sentence level graph:
(s29h / have-reason-91
    :ARG1 (s29c / consecutive
        :op1 (s29x7 / 导致-01
            :ARG1 (s29a / and
                :op1 (s29x10 / 引用-01
                    :ARG0 (s29x12 / 媒体
                        :medium (s29x13 / 中文))
                    :ARG1 (s29x2 / 新闻)
                    :mod (s29x14 / 不明就里)
                    :aspect performance)
                :op2 (s29x11 / 报导-01
                    :ARG0 s29x12
                    :ARG1 s29x2
                    :mod s29x14
                    :aspect performance))
            :frequency (s29x9 / 有时)
            :aspect performance)
        :op2 (s29x8 / 成为-01
            :ARG0 (s29x17 / 报导-01
                :mod (s29x18 / 假)
                :topic (s29x19 / 飞碟
                    :possessor (s29x20 / 外星人))
                :mod (s29x21 / 特别))
            :ARG1 (s29x15 / 谣言
                :place (s29x16 / 网络))
            :aspect performance))
    :ARG2 (s29x3 / 有-04
        :ARG0 (s29x22 / 新闻
            :part (s29n / newspaper
                :name (s29n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :ARG1 (s29x4 / 事
            :unit (s29x5 / 回)
            :mod (s29x6 / 这么))
        :aspect state
        :manner (s29x / 看-05
            :ARG0 s29x22
            :aspect state)))

# ::snt 30
# sentence level graph:
(s30x / 著名-01
    :ARG0 (s30x2 / 新闻
        :ARG1-of (s30i2 / identity-91
            :ARG2 (s30x3 / 怀孕-01
                :ARG0 (s30x4 / 木乃伊)
                :aspect process)))
    :mod (s30x5 / 其中)
    :ARG2-of (s30h / have-degree-91
        :ARG3 (s30x6 / 最))
    :aspect state)

# ::snt 31
# sentence level graph:
(s31x / 表示-01
    :ARG0 (s31x2 / 新闻
        :mod (s31x3 / 该))
    :ARG1 (s31c / consecutive
        :op1 (s31x4 / 响应-01
            :ARG0 (s31x6 / 木乃伊
                :unit (s31x7 / 个)
                :quant 1
                :ARG1-of (s31x8 / 出土-01
                    :aspect performance))
            :ARG1 (s31x9 / 呼唤-01
                :topic (s31x10 / 爱)
                :possessor (s31x11 / 人
                    :ARG0-of (s31x12 / 看守-01
                        :ARG1 (s31x13 / 博物馆)
                        :aspect habitual))
                :aspect performance
                :quote s31x)
            :aspect performance
            :quote s31x)
        :op2 (s31x5 / 怀-02
            :ARG0 s31x6
            :ARG1 (s31x15 / 孩子
                :possessor s31x11)
            :mod (s31x14 / 甚至)
            :aspect performance
            :quote s31x))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 历经-01
        :ARG0 (s32x4 / 新闻
            :mod (s32x5 / 此))
        :ARG1 (s32a2 / and
            :op1 (s32x6 / 报导-01
                :ARG0 (s32n / newspaper
                    :name (s32n2 / name
                        :op1 "《"
                        :op2 "文汇报"
                        :op3 "》")
                    :place (s32c / city
                        :name (s32n3 / name
                            :op1 "香港")))
                :aspect performance)
            :op2 (s32x7 / 报导-01
                :ARG0 (s32n6 / newspaper
                    :name (s32n4 / name
                        :op1 "新浪网")
                    :place (s32c2 / country
                        :name (s32n5 / name
                            :op1 "中国")))
                :aspect performance)
            :op3 (s32x8 / 转寄-00
                :ARG1 (s32x9 / 信件
                    :quant (s32x10 / 大量))
                :aspect performance))
        :aspect performance)
    :op2 (s32x2 / 流传-01
        :ARG0 s32x4
        :degree intensifier
        :aspect state)
    :op3 (s32x3 / 评为-01
        :ARG1 s32x4
        :ARG2 (s32t / thing
            :ARG1-of (s32i2 / include-91
                :ARG2 (s32x11 / 新闻
                    :mod (s32x12 / 假)
                    :quant 10
                    :temporal (s32d / date-entity
                        :year 2002)
                    :ARG1-of (s32h / have-degree-91
                        :ARG2 (s32x13 / 大)))))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 引用-01
    :ARG0 (s33n2 / newspaper
        :name (s33n / name
            :op1 "凤凰网"))
    :ARG1 (s33x2 / 新闻
        :mod (s33x3 / 该))
    :mod (s33x4 / 仍)
    :temporal (s33x5 / 直到
        :op1 (s33d / date-entity
            :year 2012))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 引用-01
        :ARG0 (s34n2 / newspaper
            :name (s34n3 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :ARG1 (s34i2 / implicit-argument)
        :aspect performance)
    :op2 (s34x2 / 报导-01
        :ARG0 s34n2
        :ARG1 (s34x3 / 拍-01
            :ARG0 (s34g / government-organization
                :name (s34n / name
                    :op1 "NASA"))
            :ARG1 (s34x4 / 天国
                :place (s34x5 / 宇宙))
            :ARG2 (s34x6 / 照片
                :unit (s34x7 / 张)
                :quant 1)
            :temporal (s34d / date-entity
                :year 1993)
            :aspect performance
            :quote s34x2)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35x4 / 摄-00
        :ARG0 (s35g / government-organization
            :name (s35n2 / name
                :op1 "NASA"))
        :ARG2 (s35x7 / 照
            :unit (s35x8 / 张)
            :mod (s35x9 / 这)
            :topic (s35x10 / 城市
                :ARG0-of (s35x11 / 散发-01
                    :ARG1 (s35x13 / 光芒
                        :mod (s35x14 / 璀璨))
                    :aspect state
                    :place (s35x12 / 黑暗中))
                :mod (s35x24 / 天国)))
        :instrument (s35p / product
            :name (s35n / name
                :op1 "哈伯"
                :op2 "望远镜"))
        :temporal (s35x5 / 前
            :op1 (s35t / temporal-quantity
                :quant 16
                :unit (s35x6 / 年)))
        :aspect performance
        :mod (s35x15 / 据传))
    :op2 (s35x / 引起-01
        :ARG0 (s35x3 / 照)
        :ARG1 (s35x16 / 兴趣
            :possessor (s35i3 / individual-person
                :name (s35n3 / name
                    :op1 "柯林顿")
                :ARG1-of (s35h / have-org-role-91
                    :ARG2 (s35c / country
                        :name (s35n4 / name
                            :op1 "美国"))
                    :ARG3 (s35x17 / 总统
                        :mod (s35x18 / 前)))))
        :aspect performance)
    :op3 (s35x2 / 请求-01
        :ARG0 (s35i4 / individual-person
            :name (s35n5 / name
                :op1 "若望"
                :op2 "·"
                :op3 "保禄"
                :op4 "二世")
            :ARG1-of (s35h2 / have-org-role-91
                :ARG3 (s35x19 / 教宗))
            :ARG0-of (s35x20 / 故-01
                :aspect state))
        :ARG2 (s35x21 / 看-02
            :ARG0 s35i4
            :ARG1 s35x3
            :aspect process)
        :mod (s35x22 / 还)
        :temporal (s35x23 / 曾)
        :aspect performance))

# ::snt 36
# sentence level graph:
(s36a2 / and
    :op1 (s36x / 引用-01
        :ARG0 (s36n6 / newspaper
            :name (s36n7 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :ARG1 (s36i4 / implicit-argument)
        :aspect performance)
    :ARG1 (s36x2 / 报导-01
        :ARG0 s36n6
        :ARG1 (s36a / and
            :op1 (s36x14 / 公布-01
                :ARG0 (s36i2 / individual-person
                    :name (s36n5 / name
                        :op1 "克芬德"
                        :op2 "·"
                        :op3 "路丁"
                        :op4 "博士")
                    :ARG1-of (s36i3 / identity-91
                        :ARG2 (s36x17 / 天文学家
                            :place (s36c2 / country
                                :name (s36n4 / name
                                    :op1 "美国"))
                            :quant 1
                            :unit (s36x18 / 位))))
                :ARG1 (s36t / thing
                    :ARG1-of (s36x15 / 发现-01
                        :ARG0 s36i2
                        :aspect performance)
                    :ARG0-of (s36x16 / 惊人-01
                        :aspect state))
                :temporal (s36d2 / date-entity
                    :year 1995)
                :aspect performance
                :quote s36x2)
            :op2 (s36x3 / 声称-01
                :ARG0 s36i2
                :ARG1 (s36x4 / 看到-01
                    :ARG0 s36i2
                    :ARG1 (s36x7 / 飞行-01
                        :ARG0 (s36x10 / 轰炸机
                            :place (s36c / country
                                :name (s36n3 / name
                                    :op1 "美国"))
                            :quant 4
                            :unit (s36x11 / 架)
                            :ARG0-of (s36x12 / 失踪-01
                                :temporal (s36d / date-entity
                                    :era (s36x13 / 二战))
                                :aspect state
                                :quote s36x2))
                        :place (s36x8 / 空域
                            :part-of (s36p2 / planet
                                :name (s36n2 / name
                                    :op1 "火星")))
                        :manner (s36x9 / 编队)
                        :aspect activity
                        :quote s36x2)
                    :manner (s36x5 / 意外)
                    :temporal (s36x6 / 观察-01
                        :ARG0 (s36s / s36i2)
                        :ARG1 (s36p / planet
                            :name (s36n / name
                                :op1 "火星")))
                    :aspect performance
                    :quote s36x2)
                :quote s36x2
                :aspect performance))
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37a2 / and
        :op1 (s37x / 引用-01
            :ARG0 (s37n2 / newspaper
                :name (s37n4 / name
                    :op1 "《"
                    :op2 "大纪元"
                    :op3 "时报"
                    :op4 "》"))
            :aspect performance)
        :op2 (s37x3 / 报导-01
            :ARG0 s37n2
            :aspect performance))
    :op2 (s37x2 / 刊载-01
        :ARG0 (s37n / newspaper)
        :ARG1 (s37x6 / 照片
            :ARG0-of (s37x7 / 酷似-01
                :ARG1 (s37x8 / 脸庞
                    :mod (s37x9 / 狰狞)
                    :part-of (s37x10 / 撒旦魔))
                :aspect state)
            :topic (s37x11 / 上空
                :part-of (s37c / city
                    :name (s37n3 / name
                        :op1 "巴格达")))
            :quant 1
            :unit (s37x12 / 张))
        :manner (s37x4 / 篇幅
            :mod (s37x5 / 大))
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38i2 / identity-91
    :ARG1 (s38x / 标题
        :mod (s38x2 / 大)
        :part-of (s38x3 / 文
            :mod (s38x4 / 该)))
    :ARG2 (s38x5 / 出现-01
        :ARG0 (s38c / country
            :name (s38n / name
                :op1 "伊拉克"))
        :ARG1 (s38x6 / 脸庞
            :part (s38x7 / 撒旦魔))
        :aspect state)
    :aspect state)

# ::snt 39
# sentence level graph:
(s39x / 刊登-01
    :ARG1 (s39x7 / 右下角
        :part (s39x8 / 文
            :mod (s39x9 / 该)))
    :ARG2 (s39x2 / 照片
        :topic (s39i2 / individual-person
            :name (s39n / name
                :op1 "萨达姆")
            :ARG1-of (s39h / have-org-role-91
                :ARG2 (s39c / country
                    :name (s39n2 / name
                        :op1 "伊拉克"))
                :ARG3 (s39x3 / 总统
                    :mod (s39x4 / 前)))))
    :manner (s39x5 / 特意)
    :temporal (s39x6 / 同时)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40x / 引用-01
    :ARG0 (s40n / newspaper
        :name (s40n2 / name
            :op1 "《"
            :op2 "大纪元"
            :op3 "时报"
            :op4 "》"))
    :ARG1 (s40x2 / 报导-01
        :ARG1 (s40a / and
            :op1 (s40x37 / 拍到-01
                :ARG0 (s40g / government-organization
                    :name (s40n5 / name
                        :op1 "NASA"))
                :ARG1 (s40x38 / 卫星云图
                    :topic (s40p2 / planet
                        :name (s40n4 / name
                            :op1 "地球"))
                    :quant 1
                    :unit (s40x39 / 张))
                :aspect performance
                :quote s40x2)
            :op2 (s40x31 / 现-01
                :ARG0 (s40x36 / 上面)
                :ARG1 (s40x33 / 脸孔
                    :part (s40x34 / 撒旦)
                    :mod (s40x35 / 邪恶))
                :manner (s40x32 / 惊)
                :aspect state
                :quote s40x2)
            :op3 (s40x25 / 覆盖-01
                :ARG0 (s40x28 / 脸
                    :mod (s40x29 / 这)
                    :unit (s40x30 / 张))
                :ARG1 (s40p / planet
                    :name (s40n3 / name
                        :op1 "地球")
                    :quant 0.5
                    :unit (s40x27 / 颗))
                :mod (s40x26 / 整整)
                :aspect state
                :quote s40x2)
            :op4 (s40x20 / 吓坏-01
                :ARG0 (s40x23 / 表情
                    :mod (s40x24 / 龇牙裂嘴))
                :ARG1 (s40x21 / 人
                    :quant (s40x22 / 许多))
                :aspect state
                :quote s40x2)
            :op5 (s40b / but-91
                :ARG1 (s40x7 / 认为-02
                    :ARG0 (s40a2 / and
                        :op1 (s40x18 / 专家
                            :quant (s40x19 / 许多))
                        :op2 (s40x15 / 员
                            :ARG0-of (s40x16 / 观测-01
                                :aspect process
                                :manner (s40x17 / 独立))
                            :quant s40x27))
                    :ARG1 s40x7
                    :ARG2 (s40x9 / 预兆
                        :mod (s40x10 / 强大)
                        :topic (s40x11 / 来临-01
                            :ARG0 (s40x13 / 末日
                                :mod (s40x14 / 世界))
                            :temporal (s40x12 / 即将)
                            :aspect process
                            :quote s40x27))
                    :manner (s40x8 / 一致-01)
                    :aspect state
                    :quote s40x2)
                :ARG2 (s40x3 / 坚称-01
                    :ARG0 (s40s3 / s40g)
                    :ARG1 (s40x4 / 纯属-01
                        :ARG1 (s40x6 / 一切)
                        :ARG2 (s40x5 / 巧合)
                        :aspect state
                        :quote s40x27)
                    :aspect state
                    :quote (s40s / s40x27))))
        :aspect performance)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41b / but-91
    :ARG1 (s41x / 要求-03
        :ARG0 (s41i2 / individual-person
            :name (s41n / name
                :op1 "柯林顿")
            :ARG1-of (s41h / have-org-role-91
                :ARG2 (s41c / country
                    :name (s41n2 / name
                        :op1 "美国"))
                :ARG3 (s41x3 / 总统
                    :mod (s41x4 / 前))))
        :ARG1 (s41c2 / consecutive
            :op1 (s41x5 / 复制-01
                :ARG1 (s41x7 / 照片)
                :aspect performance
                :quote s41i6)
            :op2 (s41x6 / 给-01
                :ARG1 s41x7
                :ARG2 (s41x8 / 人物
                    :mod (s41x9 / 宗教)
                    :ARG0-of (s41x10 / 具-01
                        :ARG1 (s41x11 / 影响力)
                        :aspect state)
                    :example (s41a / and
                        :op1 (s41i3 / individual-person
                            :name (s41n3 / name
                                :op1 "葛培理"
                                :op2 "牧师"))
                        :op2 (s41i4 / individual-person
                            :name (s41n4 / name
                                :op1 "教宗"
                                :op2 "若望"
                                :op3 "保禄"
                                :op4 "二世"))
                        :op3 (s41x12 / 等)))
                :aspect performance
                :quote s41i6))
        :aspect performance
        :quote (s41i6 / implicit-predicate))
    :ARG2 (s41x2 / 认为-01
        :ARG0 (s41x13 / 当局)
        :ARG1 (s41x14 / 具-01
            :ARG0 s41x7
            :ARG1 (s41x15 / 意义
                :mod (s41x16 / 任何))
            :aspect state
            :polarity -)
        :aspect state
        :quote s41i6))

# ::snt 42
# sentence level graph:
(s42x / 引用-01
    :ARG0 (s42a / and
        :op1 (s42n / newspaper
            :name (s42n2 / name
                :op1 "人民报"))
        :op2 (s42n3 / newspaper
            :name (s42n4 / name
                :op1 "大纪元"
                :op2 "时报"))
        :op3 (s42n5 / newspaper
            :name (s42n6 / name
                :op1 "新唐人"
                :op2 "电视")))
    :ARG1 (s42x2 / 报导-01
        :ARG1 (s42h / have-reason-91
            :ARG1 (s42x3 / 引起-01
                :ARG1 (s42x4 / 轩然大波)
                :aspect performance)
            :ARG2 (s42a2 / and
                :op1 (s42x5 / 发现-01
                    :ARG1 (s42x8 / 芯片
                        :ARG1-of (s42x9 / 植入-00
                            :ARG0 (s42x10 / 外星人)
                            :aspect performance))
                    :place (s42x11 / 上
                        :op1 (s42x12 / 头骨
                            :part (s42i2 / individual-person
                                :name (s42n7 / name
                                    :op1 "拿破仑"))))
                    :aspect performance)
                :op2 (s42x6 / 达-01
                    :ARG0 (s42p / person
                        :temporal (s42x15 / 现代))
                    :ARG1 (s42x13 / 技术
                        :manner-of (s42x14 / 制造-01
                            :ARG1 s42x8
                            :aspect performance))
                    :polarity -
                    :aspect state)
                :op3 (s42x7 / 制造-01
                    :ARG0 (s42x17 / 外星人
                        :mod (s42x16 / 只有))
                    :aspect performance)))
        :aspect performance)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43x / 称-02
    :ARG0 (s43i2 / individual-person
        :name (s43n / name
            :op1 "弗拉季米尔"
            :op2 "．"
            :op3 "阿扎扎")
        :ARG1-of (s43h / have-org-role-91
            :ARG2 (s43a / academic-organization
                :name (s43n2 / name
                    :op1 "俄罗斯"
                    :op2 "应用"
                    :op3 "飞碟学"
                    :op4 "学会"))
            :ARG3 (s43x17 / 会长))
        :ARG1-of (s43h2 / have-org-role-91
            :ARG2 (s43a2 / academic-organization
                :name (s43n3 / name
                    :op1 "俄罗斯"
                    :op2 "科学院"))
            :ARG3 (s43x3 / 院士)))
    :ARG1 (s43c / consecutive
        :op1 (s43x4 / 检查-01
            :ARG0 (s43x5 / 科学家
                :place (s43c2 / country
                    :name (s43n4 / name
                        :op1 "法国")))
            :ARG1 (s43x7 / 遗骸
                :part-of (s43i3 / individual-person
                    :name (s43n5 / name
                        :op1 "拿破仑")))
            :temporal (s43x6 / 曾)
            :manner (s43x8 / 秘密)
            :aspect performance
            :quote s43x)
        :op2 (s43x9 / 发现-01
            :ARG0 s43x5
            :ARG1 (s43x10 / 芯片
                :mod (s43x11 / 神秘)
                :ARG1-of (s43x12 / 解释-01
                    :aspect process
                    :quote s43x
                    :manner (s43x16 / 无法))
                :quant 1
                :unit (s43x13 / 枚)
                :place (s43x14 / 中
                    :op1 (s43x15 / 头骨
                        :part-of (s43i4 / individual-person
                            :name (s43n6 / name
                                :op1 "拿破仑")))))
            :aspect performance
            :quote s43x))
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44x / 引用-01
    :ARG0 (s44n / newspaper
        :name (s44n2 / name
            :op1 "《"
            :op2 "大纪元"
            :op3 "时报"
            :op4 "》"))
    :ARG1 (s44x2 / 报导-01
        :ARG1 (s44x3 / 公布-01
            :ARG0 (s44x17 / 科学家
                :place (s44c2 / country-region
                    :name (s44n6 / name
                        :op1 "前"
                        :op2 "苏联")))
            :ARG1 (s44x4 / 消息
                :ARG1-of (s44i3 / identity-91
                    :ARG2 (s44x5 / 停放-01
                        :ARG1 (s44x11 / 轰炸机
                            :place (s44c / country
                                :name (s44n5 / name
                                    :op1 "美国"))
                            :temporal (s44d2 / date-entity
                                :era (s44x12 / 二战时期))
                            :unit (s44x13 / 架)
                            :quant 1
                            :mod (s44x14 / 重型))
                        :ARG2 (s44x6 / 中
                            :op1 (s44x7 / 口
                                :part (s44x8 / 火山
                                    :place (s44x9 / 一面
                                        :part (s44p / planet
                                            :name (s44n4 / name
                                                :op1 "月球")
                                            :ARG0-of (s44x10 / 背-01
                                                :ARG1 (s44p2 / planet
                                                    :name (s44n3 / name
                                                        :op1 "地球"))
                                                :quote s44x2
                                                :aspect state))))))
                        :quote s44x2
                        :aspect state))
                :unit (s44x15 / 条)
                :quant 1
                :ARG0-of (s44x16 / 惊人
                    :degree intensifier))
            :quote s44x2
            :aspect performance
            :temporal (s44d / date-entity
                :year 1987))
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45x / 得知-01
    :ARG0 (s45x2 / 科学家
        :place (s45c / country-region
            :name (s45n / name
                :op1 "前"
                :op2 "苏联")))
    :ARG1 (s45x3 / 消息
        :mod (s45x4 / 这个))
    :ARG2 (s45x5 / 照片
        :quant 1
        :unit (s45x6 / 组)
        :ARG1-of (s45x7 / 发回-01
            :ARG3 (s45x8 / 卫星
                :ARG0-of (s45x9 / 人造-01
                    :aspect state))
            :aspect performance
            :quote s45i2))
    :aspect performance
    :quote (s45i2 / implicit-predicate))

# ::snt 46
# sentence level graph:
(s46x / 显示-01
    :ARG0 (s46x2 / 照片)
    :ARG1 (s46a / and
        :op1 (s46e / exist-91
            :ARG0 (s46a2 / and
                :op1 (s46x3 / 上
                    :op1 (s46x5 / 机身
                        :part-of (s46x6 / 飞机
                            :mod (s46x7 / 这)
                            :unit (s46x8 / 架))))
                :op2 (s46x4 / 上
                    :op1 (s46x9 / 机翼
                        :part-of s46x6)))
            :ARG1 (s46x17 / 标志
                :topic (s46a3 / armed-organization
                    :name (s46n / name
                        :op1 "美国"
                        :op2 "空军")))
            :aspect state
            :quote s46i2)
        :op2 (s46b / but-91
            :ARG1 (s46x14 / 完好-01
                :ARG0 (s46x15 / 机体)
                :mod (s46x16 / 依然)
                :aspect state
                :quote s46i2)
            :ARG2 (s46x10 / 破坏-01
                :ARG0 (s46x11 / 陨石)
                :ARG1 (s46x12 / 地方
                    :quant (s46x13 / 有些)
                    :part-of s46x6)
                :aspect performance
                :quote s46i2)))
    :aspect state
    :quote (s46i2 / implicit-predicate))

# ::snt 47
# sentence level graph:
(s47b / but-91
    :ARG1 (s47x / 消失-01
        :ARG0 (s47x2 / 飞机
            :mod (s47x3 / 这)
            :unit (s47x4 / 机))
        :place (s47x5 / 山
            :place (s47p / planet
                :name (s47n / name
                    :op1 "月球")))
        :manner (s47x6 / 神秘)
        :mod (s47x7 / 竟然)
        :cause-of (s47x8 / 大惑不解-01
            :ARG0 (s47x9 / 科学家
                :refer-number plural)
            :aspect state
            :quote s47i2)
        :temporal (s47d / date-entity
            :year 1988
            :month 7)
        :aspect performance
        :quote (s47i2 / implicit-predicate)))

# ::snt 48
# sentence level graph:
(s48x / 引用-01
    :ARG0 (s48n / newspaper
        :name (s48n2 / name
            :op1 "环球网"))
    :ARG1 (s48x2 / 报导-01
        :ARG1 (s48h / have-reason-91
            :ARG1 (s48x14 / 诅咒-01
                :ARG0 (s48x15 / 人
                    :mod (s48e2 / ethnic-group
                        :name (s48n7 / name
                            :op1 "犹太")))
                :ARG1 s48i3
                :quote s48x2
                :aspect performance)
            :ARG2 (s48x3 / 拒绝-01
                :ARG0 (s48i3 / individual-person
                    :name (s48n6 / name
                        :op1 "约瑟夫"
                        :op2 "·"
                        :op3 "肯尼迪"))
                :ARG1 (s48x7 / 派发-01
                    :ARG1 (s48x13 / 签证)
                    :ARG2 (s48x8 / 人
                        :unit (s48x9 / 名)
                        :quant 500
                        :ARG1-of (s48x10 / 送进-01
                            :ARG1 (s48x11 / 集中营
                                :mod (s48p / political-party
                                    :name (s48n4 / name
                                        :op1 "纳粹"))
                                :mod (s48x12 / 死亡))
                            :quote s48x2
                            :aspect performance)
                        :mod (s48e / ethnic-group
                            :name (s48n5 / name
                                :op1 "犹太")))
                    :quote s48x2
                    :aspect process)
                :quote s48x2
                :aspect performance
                :temporal (s48x4 / 任-01
                    :ARG0 (s48s / s48i3)
                    :ARG1 (s48x5 / 大使
                        :ARG0-of (s48x6 / 驻-01
                            :ARG1 (s48c / country
                                :name (s48n3 / name
                                    :op1 "英国"))))
                    :quote s48x2
                    :aspect performance
                    :temporal (s48d / date-entity
                        :decade 30
                        :century 20))))
        :aspect performance)
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49x / 引用-01
    :ARG0 (s49a / and
        :op1 (s49n / newspaper
            :name (s49n2 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :op2 (s49n3 / newspaper
            :name (s49n4 / name
                :op1 "《"
                :op2 "自由"
                :op3 "时报"
                :op4 "》")))
    :ARG1 (s49x2 / 报导-01
        :ARG1 (s49a2 / and
            :op1 (s49x20 / 据-02
                :ARG1 (s49x21 / 报导-01
                    :ARG0 (s49n9 / newspaper
                        :name (s49n10 / name
                            :op1 "美国"
                            :op2 "世界"
                            :op3 "新闻"
                            :op4 "周报")))
                :aspect state)
            :op2 (s49x3 / 传-01
                :ARG1 (s49x4 / 下令-01
                    :ARG0 (s49i3 / individual-person
                        :name (s49n8 / name
                            :op1 "宾拉登")
                        :ARG1-of (s49i4 / identity-91
                            :ARG2 (s49x18 / 首脑
                                :mod (s49x19 / 恐怖-01))))
                    :ARG1 (s49x5 / 美女
                        :ARG0-of (s49x6 / 勾引-01
                            :ARG1 (s49x15 / 大兵
                                :place (s49c / country
                                    :name (s49n6 / name
                                        :op1 "美国")))
                            :quote s49x2
                            :aspect process
                            :purpose (s49x7 / 传播-01
                                :ARG1 (s49x10 / 绝症
                                    :mod (s49x11 / 世纪))
                                :ARG2 (s49s / s49x13)
                                :quote s49x2
                                :aspect process
                                :purpose (s49x8 / 削弱-01
                                    :ARG1 (s49x9 / 战力
                                        :possessor (s49a3 / armed-organization
                                            :name (s49n5 / name
                                                :op1 "美军")))
                                    :quote s49x2
                                    :aspect process))
                            :mod (s49x12 / 专门)
                            :place (s49x13 / 酒吧)
                            :place (s49x14 / 夜总会))
                        :unit (s49x16 / 名)
                        :quant 8000
                        :ARG0-of (s49x17 / 染-02
                            :ARG1 (s49d / disease
                                :name (s49n7 / name
                                    :op1 "艾滋"))
                            :quote s49x2
                            :aspect process))
                    :quote s49x2
                    :aspect performance)
                :quote s49x2
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50x / 引用-01
        :ARG0 (s50n / newspaper
            :name (s50n2 / name
                :op1 "《"
                :op2 "时代"
                :op3 "商报"
                :op4 "》"))
        :ARG1 (s50x4 / 报导-01
            :ARG1 (s50h / have-reason-91
                :ARG1 (s50x5 / 卖-01
                    :ARG0 (s50i3 / individual-person
                        :name (s50n6 / name
                            :op1 "布什")
                        :ARG1-of (s50h2 / have-org-role-91
                            :ARG2 (s50c2 / country
                                :name (s50n5 / name
                                    :op1 "美国"))
                            :ARG3 (s50x7 / 总统)))
                    :ARG1 (s50s / state
                        :name (s50n4 / name
                            :op1 "夏威夷"))
                    :ARG2 (s50c / country
                        :name (s50n3 / name
                            :op1 "日本"))
                    :quote s50x4
                    :aspect process
                    :purpose (s50x6 / 还债-01
                        :quote s50x4
                        :aspect process))
                :ARG2 (s50x15 / 庞大-01
                    :ARG0 (s50x16 / 数字
                        :topic (s50x17 / 国债
                            :possessor (s50c3 / country
                                :name (s50n7 / name
                                    :op1 "美国"))))))
            :aspect performance)
        :aspect performance)
    :op2 (s50x2 / 置-01
        :ARG1 (s50x8 / 新闻)
        :ARG2 (s50x9 / 头版
            :part s50n)
        :aspect state)
    :op3 (s50x3 / 跟进-02
        :ARG0 (s50x12 / 媒体
            :medium (s50x13 / 网络)
            :quant (s50x14 / 许多))
        :ARG1 (s50x10 / 报导-01
            :aspect performance)
        :mod (s50x11 / 也)
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 引用-01
    :ARG0 (s51a / and
        :op1 (s51n / newspaper
            :name (s51n2 / name
                :op1 "新华网"))
        :op2 (s51n3 / newspaper
            :name (s51n4 / name
                :op1 "《"
                :op2 "东森"
                :op3 "新闻"
                :op4 "报"
                :op5 "》"))
        :op3 (s51n5 / newspaper
            :name (s51n6 / name
                :op1 "中央"
                :op2 "电视台"
                :op3 "网站"))
        :op4 (s51x2 / 等))
    :ARG1 (s51x3 / 报导-01
        :ARG0-of (s51x4 / 形容-01
            :ARG1 (s51h / have-reason-91
                :ARG1 (s51x5 / 开除-01
                    :ARG0 (s51x9 / 官员
                        :mod (s51x10 / 安全)
                        :place (s51b / building
                            :name (s51n7 / name
                                :op1 "白宫")
                            :place (s51c / country
                                :name (s51n8 / name
                                    :op1 "美国"))))
                    :ARG1 (s51x6 / 实习生
                        :mod (s51x7 / 女)
                        :mod (s51x8 / 年轻)
                        :quant 1)
                    :aspect performance
                    :quote s51x3)
                :ARG2 (s51a2 / and
                    :op1 (s51x11 / 进入-01
                        :ARG0 s51x6
                        :ARG1 s51b
                        :purpose (s51x12 / 引诱-01
                            :ARG0 s51x6
                            :ARG1 (s51i3 / individual-person
                                :name (s51n9 / name
                                    :op1 "布什总统"))
                            :aspect process
                            :quote s51x3)
                        :aspect performance
                        :quote s51x3)
                    :op2 (s51i2 / identity-91
                        :ARG1 (s51x13 / 者
                            :ARG0-of (s51x14 / 操作-01
                                :place (s51x15 / 幕后)
                                :aspect performance))
                        :ARG2 (s51p / political-party
                            :name (s51n10 / name
                                :op1 "美国"
                                :op2 "民主党"))
                        :aspect state
                        :quote s51x3)))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x3)
        (s1x3 :overlap s1x4)
        (s1x7 :contained s1x3)
        (s1x3 :overlap s1x8)
        (document-creation-time :before s2x)
        (s2x :overlap s2x8)
        (s2x8 :overlap s2x13)
        (document-creation-time :before s3x)
        (s3x :overlap s3x6)
        (document-creation-time :depends-on s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x6)
        (document-creation-time :depends-on s5x)
        (s5x :overlap s5x5)
        (document-creation-time :before s6d)
        (s6d :overlap s6x)
        (document-creation-time :before s7x13)
        (s7x13 :overlap s7x23)
        (s7x13 :overlap s7x17)
        (s7x17 :overlap s7x20)
        (s7x13 :overlap s7x8)
        (s7x8 :before s7x12)
        (s7x13 :before s7x)
        (s7x13 :overlap s8x)
        (s8x :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :overlap s9x)
        (s9x :overlap s9x3)
        (document-creation-time :before s10d)
        (s10d :overlap s10x)
        (s10x :overlap s10x3)
        (document-creation-time :before s11d)
        (s11d :overlap s11x)
        (s11x :overlap s11x8)
        (s11x :overlap s11x2)
        (s11x2 :overlap s11x3)
        (document-creation-time :before s12x)
        (s12x :overlap s12x4)
        (s12x4 :overlap s12x6)
        (s12x4 :overlap s12x10)
        (document-creation-time :before s13x2)
        (s13x2 :overlap s13x)
        (s13x :overlap s13x6)
        (document-creation-time :before s14x)
        (s14x :overlap s14x6)
        (document-creation-time :before s15x)
        (s15x :overlap s15x3)
        (s15x3 :after s15x2)
        (document-creation-time :before s16x)
        (s16x :overlap s16x6)
        (s16x6 :overlap s16x8)
        (s16x :overlap s16x2)
        (s16x2 :overlap s16x11)
        (s16x11 :overlap s16x12)
        (s16x2 :overlap s16x3)
        (s16x3 :before s16x14)
        (s16x14 :overlap s16x15)
        (document-creation-time :before s17x)
        (s17x :overlap s17x2)
        (s17x2 :overlap s17x7)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x11)
        (s17x7 :overlap s17x9)
        (document-creation-time :before s18x)
        (s18x :overlap s18x3)
        (s18x :overlap s18x5)
        (document-creation-time :before s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s20x)
        (s20x :overlap s20x3)
        (s20x :after s21x)
        (s21x :overlap s21x5)
        (s21x :overlap s21x2)
        (s21x2 :before s21x6)
        (s21x6 :overlap s21x10)
        (document-creation-time :before s22x)
        (s22x :overlap s22x2)
        (s22x2 :overlap s22x5)
        (s22x :overlap s22x11)
        (s22x11 :overlap s22x12)
        (document-creation-time :before s23x)
        (s23x :overlap s23x2)
        (document-creation-time :before s24x3)
        (s24x3 :overlap s24x10)
        (s24x10 :overlap s24x12)
        (document-creation-time :before s25x)
        (s25x :overlap s25x5)
        (s25x5 :overlap s25x7)
        (s25x5 :overlap s25x8)
        (s25x8 :overlap s25x18)
        (s25x5 :overlap s25x10)
        (s25x10 :overlap s25x11)
        (s25x11 :overlap s25x14)
        (s25x11 :overlap s25x17)
        (s25x11 :overlap s25x21)
        (document-creation-time :before s26x)
        (s26x :before s26x7)
        (s26x :overlap s26x13)
        (s26x7 :overlap s26x22)
        (s26x22 :overlap s26x21)
        (s26x21 :overlap s26x23)
        (s26x23 :overlap s26x18)
        (s26x18 :overlap s26x20)
        (s26x18 :overlap s26x8)
        (s26x7 :overlap s26x9)
        (s26x9 :overlap s26x10)
        (s26x10 :overlap s26x11)
        (s26x11 :overlap s26x14)
        (document-creation-time :before s27d)
        (s27d :before s27x)
        (s27x :overlap s27x3)
        (document-creation-time :before s28d)
        (s27d :overlap s28x)
        (s28x :overlap s28x4)
        (s27x4 :overlap s28x6)
        (s27x6 :overlap s28x9)
        (document-creation-time :before s29x)
        (s29x :overlap s29x2)
        (s29x2 :overlap s29x3)
        (s29x :overlap s29x7)
        (s29x7 :overlap s29x10)
        (s29x10 :overlap s29x11)
        (s29x10 :overlap s29x8)
        (document-creation-time :before s30x)
        (s30x :overlap s30x3)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4)
        (s31x4 :before s31x8)
        (s31x4 :overlap s31x9)
        (s31x12 :contained s31x9)
        (s31x4 :after s31x5)
        (document-creation-time :before s32x)
        (s32x :before s32x6)
        (s32x :before s32x7)
        (s32x :before s32x8)
        (s32x :overlap s32x2)
        (s32x :overlap s32x3)
        (document-creation-time :before s33d)
        (s33d :overlap s33x)
        (document-creation-time :before s34x)
        (s34x :before s34x2)
        (s34x2 :before s34x3)
        (document-creation-time :before s34d)
        (s34d :overlap s34x3)
        (s35x3 :overlap s35x9)
        (s35x9 :overlap s35x4)
        (s35x4 :after s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s35x20)
        (s35x2 :overlap s35x21)
        (document-creation-time :before s36x)
        (s36x :before s36x2)
        (s36x2 :overlap s36x3)
        (s36x3 :before s36x17)
        (s36x17 :overlap s36x18)
        (s36x3 :overlap s36x4)
        (s36x4 :before s36x7)
        (s36x7 :before s36x11)
        (s36x7 :overlap s36x16)
        (document-creation-time :before s37x)
        (s37x :before s37x3)
        (s37x3 :overlap s37x2)
        (s37x2 :overlap s37x7)
        (s37x2 :before s38x5)
        (s37x2 :overlap s39x)
        (document-creation-time :before s40x)
        (s40x :before s40x2)
        (s40x2 :before s40x37)
        (s40x37 :overlap s40x31)
        (s40x31 :overlap s40x25)
        (s40x25 :overlap s40x20)
        (s40x37 :after s40x7)
        (s40x7 :after s40x11)
        (s40x7 :overlap s40x3)
        (s40x3 :overlap s40x4)
        (s40x3 :overlap s41x)
        (s41x :overlap s41x5)
        (s41x5 :after s41x6)
        (s41x6 :overlap s40x10)
        (s41x :overlap s40x2)
        (document-creation-time :before s42x)
        (s42x :before s42x2)
        (document-creation-time :before s43x)
        (s43x :before s43x4)
        (s43x4 :contained s43x9)
        (s43x9 :overlap s43x12)
        (document-creation-time :before s44x)
        (s44x :before s44x2)
        (document-creation-time :before s44d)
        (s44d :overlap s44x3)
        (s44x3 :overlap s44x5)
        (s44x5 :overlap s44x10)
        (document-creation-time :before s45x)
        (s45x :overlap s45x7)
        (document-creation-time :before s46x)
        (s46x :overlap s46e)
        (s46x :overlap s46x14)
        (s46x14 :before s46x10)
        (document-creation-time :before s47d)
        (s47d :before s47x)
        (s47x :after s47x8)
        (document-creation-time :after s48x)
        (s48x :before s48x2)
        (s48x2 :before s48x14)
        (s48x14 :before s48x3)
        (s48x3 :overlap s48x7)
        (s48x7 :before s48x10)
        (s48x3 :overlap s48x4)
        (s48x4 :overlap s48x6)
        (document-creation-time :after s49x)
        (s49x2 :before s49x2)
        (s49x2 :overlap s49x20)
        (s49x20 :overlap s49x21)
        (s49x21 :overlap s49x3)
        (s49x3 :before s49x4)
        (s49x4 :overlap s49x6)
        (s49x6 :after s49x7)
        (s49x7 :after s49x8)
        (s49x7 :overlap s49x17)
        (document-creation-time :before s50x)
        (s50x :before s50x4)
        (s50x4 :overlap s50x5)
        (s50x5 :overlap s50x6)
        (s50x :after s50x3)
        (s50x3 :overlap s50x10)
        (document-creation-time :before s51x)
        (s51x :before s51x3)
        (s51x3 :overlap s51x4)
        (s51x4 :before s51x5)
        (s51x5 :before s51x11)
        (s51x11 :overlap s51x12)
        (s51x12 :before s51x14))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :partial-affirmative s2x13)
        (author :full-negative s2x8)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x2)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x23)
        (author :full-negative s7x20)
        (author :full-affirmative s7x17)
        (author :full-affirmative s7x13)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7x8)
        (author :full-affirmative s7h2)
        (author :full-affirmative s7x)
        (author :full-affirmative s7h)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12h)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12h)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12x6)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12x10)
        (author :full-affirmative s12n)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x16)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :neutral-affirmative s14x)
        (root :modal author)
        (s15a :full-affirmative s15x3)
        (s15a :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (author :full-affirmative s15a)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x)
        (author :full-affirmative s16x11)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x2)
        (author :full-affirmative s16x15)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x14)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x3)
        (root :modal author)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x11)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x9)
        (author :neutral-affirmative s17x7)
        (author :full-affirmative s17i2)
        (author :full-affirmative s17x2)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x5)
        (author :full-affirmative s18x)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x3)
        (author :full-affirmative s20i2)
        (author :full-affirmative s20x)
        (root :modal author)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x12)
        (author :full-affirmative s22x11)
        (root :modal author)
        (author :full-affirmative s23x2)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24x12)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x3)
        (root :modal author)
        (author :full-affirmative s25x7)
        (author :full-affirmative s25x18)
        (author :full-affirmative s25x8)
        (author :full-affirmative s25x5)
        (author :full-affirmative s25x14)
        (author :full-affirmative s25x17)
        (author :full-affirmative s25x21)
        (author :full-affirmative s25x11)
        (author :full-affirmative s25x10)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x29)
        (s25x29 :full-affirmative s25x5)
        (s25x5 :unspecified s25x18)
        (s25x29 :full-affirmative s25x5)
        (s25x5 :unspecified s25x8)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (s25x29 :full-affirmative s25x10)
        (s25x10 :unspecified s25x11)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (root :modal author)
        (s26x2 :full-affirmative s26x21)
        (s26x2 :full-affirmative s26x22)
        (s26x2 :full-affirmative s26x23)
        (s26x2 :full-affirmative s26x20)
        (author :full-affirmative s26x18)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x7)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x13)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x9)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x2)
        (author :partial-affirmative s26x14)
        (author :partial-affirmative s26x2)
        (author :full-affirmative s26x10)
        (author :full-affirmative s26x2)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x8)
        (author :full-negative s28x9)
        (author :partial-affirmative s28x6)
        (author :full-affirmative s28x4)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :partial-affirmative s29x3)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x10)
        (author :full-affirmative s29x11)
        (author :full-affirmative s29x7)
        (author :full-affirmative s29x8)
        (root :modal author)
        (author :full-affirmative s30x3)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31x8)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x12)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x9)
        (author :full-affirmative s31x4)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x7)
        (author :full-affirmative s32x8)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x3)
        (root :modal author)
        (author :full-affirmative s33x)
        (root :modal author)
        (s34n :full-affirmative s34x3)
        (author :full-affirmative s34x2)
        (author :full-affirmative s34n)
        (author :full-affirmative s34x)
        (author :full-affirmative s34n)
        (root :modal author)
        (author :full-affirmative s35x9)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35x)
        (author :full-affirmative s35x20)
        (author :partial-affirmative s35x21)
        (author :full-affirmative s35x2)
        (root :modal author)
        (s36n :partial-affirmative s36x3)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36n)
        (author :partial-affirmative s36x8)
        (author :partial-affirmative s36n)
        (author :partial-affirmative s36x7)
        (author :partial-affirmative s36n)
        (s36n :partial-affirmative s36x4)
        (author :full-affirmative s36x2)
        (author :full-affirmative s36n)
        (author :full-affirmative s36x)
        (author :full-affirmative s36n)
        (author :full-affirmative s36x17)
        (author :full-affirmative s36x18)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x2)
        (root :modal author)
        (author :partial-affirmative s38x5)
        (author :full-affirmative s38i2)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (s40n :partial-affirmative s40x3)
        (s40n :partial-affirmative s40x4)
        (s40n :partial-affirmative s40x5)
        (s40n :partial-affirmative s40x6)
        (author :partial-affirmative s40x33)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x23)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x37)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x24)
        (author :partial-affirmative s40n)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40n)
        (author :full-affirmative s40x)
        (author :full-affirmative s40n)
        (s40n :partial-affirmative s40x37)
        (s40n :partial-affirmative s40x31)
        (s40n :partial-affirmative s40x25)
        (s40n :partial-affirmative s40x20)
        (author :partial-affirmative s40x11)
        (author :partial-affirmative s40x7)
        (author :partial-affirmative s40x4)
        (author :partial-affirmative s40x3)
        (root :modal author)
        (s41i2 :partial-affirmative s41x5)
        (author :partial-affirmative s41x10)
        (author :partial-affirmative s41i2)
        (s41i2 :partial-affirmative s41x6)
        (author :partial-affirmative s41x)
        (author :partial-affirmative s41i2)
        (author :full-negative s41x14)
        (author :full-negative s41i2)
        (author :partial-affirmative s41x2)
        (author :partial-affirmative s41i2)
        (root :modal author)
        (s42a :partial-affirmative s42x8)
        (author :partial-affirmative s42x3)
        (author :partial-affirmative s42a)
        (author :full-negative s42x4)
        (author :full-negative s42a)
        (author :neutral-affirmative s42x5)
        (author :neutral-affirmative s42a)
        (author :partial-affirmative s42x6)
        (author :partial-affirmative s42a)
        (author :full-affirmative s42x2)
        (author :full-affirmative s42a)
        (author :full-affirmative s42x)
        (author :full-affirmative s42a)
        (root :modal author)
        (s43i2 :partial-affirmative s43x4)
        (author :partial-negative s43x12)
        (author :partial-negative s43i2)
        (s43i2 :partial-affirmative s43x9)
        (author :full-affirmative s43x)
        (author :full-affirmative s43i2)
        (root :modal author)
        (s44n :partial-affirmative s44x17)
        (author :partial-affirmative s44x8)
        (author :partial-affirmative s44n)
        (author :partial-affirmative s44x3)
        (author :partial-affirmative s44n)
        (author :full-affirmative s44x2)
        (author :full-affirmative s44n)
        (author :full-affirmative s44x)
        (author :full-affirmative s44n)
        (s44n :partial-affirmative s44x10)
        (author :partial-affirmative s44x5)
        (root :modal author)
        (s45x2 :partial-affirmative s45x7)
        (author :partial-affirmative s45x)
        (author :partial-affirmative s45x2)
        (root :modal author)
        (s46x2 :partial-affirmative s46e)
        (author :partial-affirmative s46x14)
        (author :partial-affirmative s46x2)
        (author :partial-affirmative s46x10)
        (author :partial-affirmative s46x2)
        (author :partial-affirmative s46x)
        (author :partial-affirmative s46x2)
        (root :modal author)
        (s47x2 :partial-affirmative s47x8)
        (author :partial-affirmative s47x)
        (author :partial-affirmative s47x2)
        (root :modal author)
        (s48n :partial-affirmative s48x14)
        (author :partial-affirmative s48x10)
        (author :partial-affirmative s48n)
        (author :partial-affirmative s48x7)
        (author :partial-affirmative s48n)
        (s48n :partial-affirmative s48x3)
        (author :partial-affirmative s48x4)
        (author :partial-affirmative s48n)
        (author :full-affirmative s48x2)
        (author :full-affirmative s48n)
        (author :full-affirmative s48x)
        (author :full-affirmative s48n)
        (root :modal author)
        (author :full-affirmative s49x3)
        (author :full-affirmative s49a)
        (s49a :partial-affirmative s49x10)
        (author :partial-affirmative s49x20)
        (author :partial-affirmative s49a)
        (author :partial-affirmative s49x17)
        (author :partial-affirmative s49a)
        (s49a :partial-affirmative s49x12)
        (author :partial-affirmative s49x6)
        (author :partial-affirmative s49a)
        (author :partial-affirmative s49x5)
        (author :partial-affirmative s49a)
        (author :full-affirmative s49x2)
        (author :full-affirmative s49a)
        (author :full-affirmative s49x)
        (author :full-affirmative s49a)
        (author :full-affirmative s49x20)
        (s49a :partial-affirmative s49x6)
        (author :partial-affirmative s49x7)
        (author :partial-affirmative s49x8)
        (s49a :partial-affirmative s49x17)
        (author :partial-affirmative s49x4)
        (author :partial-affirmative s49x3)
        (root :modal author)
        (s50n :partial-affirmative s50x5)
        (author :partial-affirmative s50x6)
        (author :partial-affirmative s50n)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x2)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x10)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x3)
        (author :full-affirmative s50n)
        (root :modal author)
        (s51a :partial-affirmative s51x5)
        (author :partial-affirmative s51x12)
        (author :partial-affirmative s51a)
        (author :partial-affirmative s51x11)
        (author :partial-affirmative s51a)
        (author :neutral-affirmative s51i2)
        (author :neutral-affirmative s51a)
        (author :full-affirmative s51x4)
        (author :full-affirmative s51a)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51a)
        (author :full-affirmative s51x)
        (author :full-affirmative s51a))
    :coref ((s1n :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4n)
        (s4n :same-entity s5x2)
        (s5x2 :same-entity s6n)
        (s6n :same-entity s7n3)
        (s7n3 :same-entity s8x5)
        (s8x5 :same-entity s9n)
        (s9n :same-entity s10x4)
        (s11n2 :same-entity s11x5)
        (s11n2 :same-entity s12n)
        (s12n :same-entity s13p)
        (s12n :same-entity s16x4)
        (s16x4 :same-entity s17x4)
        (s17x4 :same-entity s18t)
        (s17x4 :same-entity s19p)
        (s17x4 :same-entity s20x8)
        (s20x6 :same-entity s21x7)
        (s17x4 :same-entity s22n2)
        (s22n2 :same-entity s23x6)
        (s23x6 :same-entity s24n2)
        (s23i2 :same-entity s25i3)
        (s24n2 :same-entity s27n2)
        (s27n2 :same-entity s28x2)
        (s28x2 :same-entity s29n2)
        (s30x2 :subset-of s29x2)
        (s30x2 :same-entity s31x2)
        (s30x4 :same-entity s31x6)
        (s30x3 :same-event s31x5)
        (s31x2 :same-entity s32x4)
        (s32x4 :same-entity s32t)
        (s32x4 :same-entity s33x2)
        (s34x3 :same-event s35x4)
        (s34g :same-entity s35g)
        (s34x6 :same-entity s35x3)
        (s34n :same-entity s36n)
        (s36n :same-entity s37n)
        (s37x10 :same-entity s38x7)
        (s38x3 :same-entity s39x8)
        (s37n :same-entity s40n)
        (s35g :same-entity s40g)
        (s40x38 :same-entity s41x7)
        (s40x2 :same-event s41i6)
        (s40n :same-entity s42n3)
        (s40n :same-entity s44n)
        (s44x17 :same-entity s45x2)
        (s44x2 :same-event s45i2)
        (s45x5 :same-entity s46x2)
        (s44x11 :same-entity s46x6)
        (s45i2 :same-event s46i2)
        (s46x6 :same-entity s47x2)
        (s46i2 :same-event s47i2)
        (s44n :same-entity s49n)))

### Differences between run 1 and the gold

Sentence 1 (《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。)
  the gold has, you do not: 小报 :place country; 发行-01 :ARG1 小报; 停止-01 :mod 已经; 已经; 停止-01 :aspect state; 报导-01 :ARG0 小报; and :op1 and; and; and :op2 传奇; 传奇 :mod 都会; 都会; and :op3 新闻
  you have, the gold does not: 小报 :mod country; 停止-01 :ARG0 小报; 发行-01 :ARG0 newspaper; 停止-01 :aspect performance; 报导-01 :ARG0 newspaper; and :op3 传奇; 传奇 :mod 都; 都; 传奇 :mod 会; 会; and :op4 新闻
Sentence 2 (该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。)
  the gold has, you do not: 专栏 :mod 各式各样; 专栏 :mod 奇怪; 经-01 :ARG0 内容; 经-01 :ARG1 程序; identity-91 :ARG0 程序; identity-91; identity-91 :ARG1 查证-01; 查证-01 :ARG1 新闻; 经-01 :mod 都; 都; 经-01 :aspect process
  you have, the gold does not: 经-01 :polarity -; 经-01 :ARG1 内容; 经-01 :ARG2 程序; 程序 :topic 新闻; 程序 :topic 查证-01; 经-01 :aspect habitual
Sentence 3 (该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。)
  the gold has, you do not: 拥有-01 :mod 也; 也; 拥有-01 :temporal 曾经; 拥有-01 :aspect state
  you have, the gold does not: 拥有-01 :mod 曾经; 拥有-01 :aspect performance
Sentence 4 (目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。)
  the gold has, you do not: 停刊-01 :mod 已经; 已经; 继续-01 :mod 仍; 仍
  you have, the gold does not: 继续-01 :ARG0 newspaper; 发行-01 :ARG0 newspaper; newspaper :part 网络版
Sentence 5 (由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。)
  the gold has, you do not: 报纸 :temporal 上; 历史 :place country
  you have, the gold does not: 报纸 :place 上; 历史 :mod country
Sentence 7 (创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 )
  the gold has, you do not: have-reason-91 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 创立-01; have-org-role-91 :ARG3 人; 人; 创始-00 :ARG0 人; 创始-00; 创始-00 :aspect performance; 创立-01 :ARG1 版面; 容纳-01 :ARG0 版面; have-purpose-91 :ARG2 运用-01; 遗留-01 :aspect performance; 运用-01 :manner 充分; 充分 ... (6 more)
  you have, the gold does not: have-reason-91 :ARG1 创立-01; have-org-role-91 :ARG3 创始人; 创始人; 创立-01 :ARG1 newspaper; 创立-01 :purpose 运用-01; 运用-01 :ARG0 individual-person; 遗留-01 :aspect state; 运用-01 :degree intensifier; 运用-01 :aspect process; 创立-01 :purpose 容纳-01; 容纳-01 :ARG0 newspaper; 改为-01 :aspect process
Sentence 8 (黑白 印刷 也 成 了 该刊 的 特色 。)
  the gold has, you do not: 成-01 :ARG0 印刷-01; 印刷-01 :manner 黑白; 成-01 :ARG1 特色; 成-01 :mod 也; 也
  you have, the gold does not: 成-01 :ARG1 印刷-01; 印刷-01 :mod 黑白; 成-01 :ARG2 特色
Sentence 9 (在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。)
  the gold has, you do not: have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 1200000; have-quant-91 :unit 份
  you have, the gold does not: 发行-01 :aspect habitual; 达到-01 :ARG1 numerical-quantity; numerical-quantity; numerical-quantity :quant 1200000; numerical-quantity :unit 份
Sentence 10 (不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。)
  the gold has, you do not: 跌-01 :ARG0 量; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 83000; have-quant-91 :unit 份; 跌-01 :mod 已经; 已经
  you have, the gold does not: 跌-01 :ARG1 量; 发行-01 :aspect habitual; 跌-01 :ARG2 numerical-quantity; numerical-quantity; numerical-quantity :quant 83000; numerical-quantity :unit 份
Sentence 11 (2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。)
  the gold has, you do not: 发行-01 :ARG0 company; 发行-01 :aspect process; 继续-01 :ARG0 网络版; 周报 :part 网络版; 周报; 继续-01 :temporal date-entity
  you have, the gold does not: 发行-01 :aspect habitual; newspaper :part 网络版
Sentence 12 (虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大)
  the gold has, you do not: but-91 :ARG1 and; and :op1 宣称-01; 宣称-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 报导-01; have-mod-91 :ARG2 真实; 真实; have-mod-91 :mod 都; 都; have-mod-91 :aspect state; have-mod-91 :quote 宣称-01; 报导-01 :quote identity-91; 报导-01 :mod 大部分
  you have, the gold does not: and :op1 but-91; but-91 :ARG1 宣称-01; 宣称-01 :ARG1 真实-01; 真实-01; 真实-01 :ARG0 报导-01; 真实-01 :quote 宣称-01; 真实-01 :aspect state; 报导-01 :ARG0 newspaper; 报导-01 :quant 大部分; 报导-01 :ARG0 newspaper
Sentence 13 (他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复)
  the gold has, you do not: 出现-01 :ARG1 中; and :op1 individual-person; individual-person; individual-person :name name; name :op1 "蝙蝠"; name :op2 "男孩"; and :op2 individual-person; individual-person; individual-person :name name; name; name :op1 "外星人"; name :op2 "P"; name :op3 "'"; name :op4 "Lod" ... (2 more)
  you have, the gold does not: 出现-01 :place 中; and :op1 男孩; 男孩; 男孩 :mod 蝙蝠; 蝙蝠; and :op2 person; person; person :name name; name :op1 "P"; name :op2 "'"; name :op3 "Lod"; identity-91 :ARG1 person; identity-91; identity-91 :ARG2 外星人 ... (1 more)
Sentence 14 (其中 最大宗 可 算是 外星人 地球 活动 。)
  the gold has, you do not: 算是-01 :ARG0 implicit-argument; implicit-argument; have-degree-91 :ARG1 implicit-argument; have-degree-91; have-degree-91 :ARG1 大; 大; have-degree-91 :ARG2 最; 最; have-degree-91 :ARG5 其中; implicit-argument :unit 宗; 宗; 算是-01 :ARG1 活动-01; 活动-01 :aspect activity
  you have, the gold does not: 算是-01 :ARG1 最大宗; 最大宗; 最大宗 :mod 其中; 算是-01 :ARG2 活动-01; 活动-01 :aspect habitual
Sentence 15 (美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。)
  the gold has, you do not: 指-02 :ARG1 consecutive; consecutive :op1 有-03; and :op2 外星人; 外星人 :name name; 领养-00 :quote 指-02
  you have, the gold does not: consecutive :op1 指-02; 指-02 :ARG1 有-03; and :op2 person; person; person :name name; identity-91 :ARG1 person; identity-91; identity-91 :ARG2 外星人; 领养-00 :temporal 后来; 后来
Sentence 16 (2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 )
  the gold has, you do not: 支持-01 :ARG1 当-02; 当-02; 当-02 :ARG0 individual-person; 当-02 :ARG1 总统; 报导-01 :quote 报导-01; 合成-01 :ARG1 照片; 合成-01; 合成-01 :aspect performance; 照片 :mod 握手-01; 握手-01 :ARG0 双方; 双方; 握手-01 :aspect process; 当选-01 :ARG0 individual-person; 当选-01 :reason 背书-00 ... (1 more)
  you have, the gold does not: 支持-01 :ARG1 当-01; 当-01; 当-01 :ARG0 individual-person; 当-01 :ARG1 总统; 当-01 :aspect state; 支持-01 :quote 报导-01; 照片 :mod 合成; 合成; 握手-01 :ARG1 照片; 握手-01 :ARG0 方; 方; 方 :quant 2; 握手-01 :aspect performance; 当选-01 :ARG1 individual-person ... (1 more)
Sentence 17 (不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。)
  the gold has, you do not: 编辑 :possessor 周报; 有-06 :ARG1 能力; 能力; identity-91 :ARG1 能力; identity-91; identity-91 :ARG2 点出-01; 真实-01 :ARG0 新闻; 真实-01; 真实-01 :aspect state; 点出-01 :aspect habitual; identity-91 :aspect state
  you have, the gold does not: have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 周报; 有-06 :ARG1 点出-01; 新闻 :mod 真实; 真实; 点出-01 :aspect performance
Sentence 18 (如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。)
  the gold has, you do not: 显著-01 :ARG0 位置; 显著-01; 显著-01 :aspect state; 争论-01 :ARG0 世界; 世界; 世界 :mod 全; 全; 问题 :topic 人; 人; 复制-01 :ARG1 人; 复制-01; 复制-01 :aspect process
  you have, the gold does not: 位置 :mod 显著; 显著; 争论-01 :ARG0 全世界; 全世界; 问题 :topic 复制人; 复制人
Sentence 19 (为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 报导-01; 报导-01 :mod 也; 也; 也 :unit 篇; 篇; 也 :quant 1; have-reason-91 :ARG2 讽刺-01; 政策 :possessor country; 讽刺-01 :aspect performance
  you have, the gold does not: 报导-01 :purpose 讽刺-01; 政策 :mod country; 讽刺-01 :aspect process
Sentence 20 (该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。)
  the gold has, you do not: 好事-00 :aspect state; 贴到-01 :ARG1 墙上; 记者团 :place 墙上; 记者团; 记者团 :place building; building; building :name name; 贴到-01 :ARG2 新闻; identity-91 :aspect state
  you have, the gold does not: 好事-00 :aspect habitual; 贴到-01 :ARG1 新闻; 贴到-01 :ARG2 墙上; organization :part 墙上; organization; organization :name name; name :op3 "记者团"
Sentence 21 (某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。)
  the gold has, you do not: and; and :op1 批评-01; 记者 :quant 某些; 开玩笑-01 :aspect state; 批评-01 :aspect state; and :op2 道-01; 道-01; 道-01 :ARG0 记者; 道-01 :ARG1 算-02; 算-02; 算-02 :ARG0 新闻; 算-02 :ARG1 外星人; 外星人 :place government-organization; 少-01 :ARG0 外星人 ... (6 more)
  you have, the gold does not: 记者 :mod 某些; 批评-01 :ARG1 少算-00; 少算-00; 少算-00 :ARG0 新闻; 少算-00 :ARG1 外星人; 外星人 :quant or; 外星人 :place 中; 中; 中 :op1 government-organization; 少算-00 :mod 至少; 少算-00 :aspect performance; 开玩笑-01 :aspect activity; 批评-01 :aspect performance
Sentence 22 (在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽)
  the gold has, you do not: have-temporal-91; have-temporal-91 :ARG1 坚持-01; newspaper :mod 只有; 只有; 忽略-01 :aspect performance; 事件 :topic 新闻; 坚持-01 :aspect state; have-temporal-91 :ARG2 转向-01; 小报 :topic 八卦; 小报 :manner 纷纷; 转向-01 :ARG2 报导-01; 隐私 :possessor 名人; 转向-01 :aspect performance
  you have, the gold does not: 报导-01 :ARG0 newspaper; 事件 :mod 这些; 这些; 事件 :mod 新闻; 忽略-01 :aspect state; 坚持-01 :temporal 转向-01; 小报 :mod 八卦; 转向-01 :ARG1 报导-01; 报导-01 :ARG0 小报; 隐私 :mod 名人; 转向-01 :manner 纷纷; 转向-01 :aspect activity; 坚持-01 :aspect habitual
Sentence 23 (据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。)
  the gold has, you do not: implicit-predicate :ARG0 individual-person; implicit-predicate; implicit-predicate :ARG1 新闻; 新闻 :quant 数; 数; 数 :op1 100; 新闻 :unit 篇; 篇; 新闻 :refer-number plural; 言-02 :aspect state
  you have, the gold does not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 作者; 作者; 新闻 :part 作者; 新闻 :quant 数百篇; 数百篇; 言-02 :aspect performance
Sentence 24 (不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 )
  the gold has, you do not: 新闻 :part 内容; newspaper :part 新闻; 报导-01 :manner 格式; 报导-01 :ARG1 新闻; 报导-01 :aspect process; 有-03 :ARG0 格式; 有-03; 用语 :ARG0 有-03; 常见-01 :ARG0 用语; 常见-01; 常见-01 :aspect state; 用语 :topic 新闻; 报导-01 :temporal 日期; 报导-01 ... (5 more)
  you have, the gold does not: and :op1 but-91; 内容 :mod 新闻; newspaper :part 内容; 格式 :mod 新闻; 格式 :topic 报导-01; 报导-01 :aspect habitual; 遵循-01 :aspect habitual; and :op2 have-91; have-91; have-91 :ARG1 内容; have-91 :ARG2 用语; 用语 :mod 新闻; 用语 :mod 常见; 常见 ... (8 more)
Sentence 25 (该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 )
  the gold has, you do not: 必须-01 :ARG0 新闻; 写-01 :aspect habitual; 必须-01 :ARG1 看-05; 看-05 :ARG0 有-04; 看-05 :manner 表面上; 表面上; 必须-01 :ARG1 满足-01; 满足-01 :ARG2 and; and :op1 者; 者; 读-01 :ARG0 者; 读-01; 读-01 :manner 认真; 读-01 :aspect habitual ... (19 more)
  you have, the gold does not: 必须-01 :ARG0 有-04; 有-04 :ARG0 新闻; 写-01 :aspect performance; 有-04 :manner 看-05; 必须-01 :place 上; 上; 上 :op1 表面; 表面; 必须-01 :ARG0 满足-01; 满足-01 :ARG0 编辑; 满足-01 :ARG1 and; and :op1 读者; 读者; 读者 :quant 一半 ... (12 more)
Sentence 26 (一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把)
  the gold has, you do not: 新闻 :quant 1; 新闻 :unit 个; 个; have-reason-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 追-01; 追-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 追-01 :aspect endeavor; 追-01 :manner 拿-03; 拿-03; 拿-03 :ARG0 individual-person ... (38 more)
  you have, the gold does not: 写-01 :ARG1 新闻; have-reason-91 :ARG1 节食-01; 节食-01 :ARG0 一个人; 一个人; 节食-01 :result 饿-01; 饿-01 :ARG0 一个人; 饿-01 :degree intensifier; 饿-01 :result 追-01; 追-01 :ARG0 一个人; 追-01 :manner 拿着-01; 拿着-01; 拿着-01 :ARG0 一个人; 拿着-01 :ARG1 斧头; 拿着-01 :aspect activity ... (14 more)
Sentence 27 (在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。)
  the gold has, you do not: 怀疑-01 :ARG1 真实性; 真实性; 真实性 :possessor 报导-01; 怀疑-01 :temporal 从; 从; 怀疑-01 :aspect state
  you have, the gold does not: 怀疑-01 :polarity -; 怀疑-01 :ARG1 真实-01; 真实-01; 真实-01 :ARG0 报导-01; 真实-01 :aspect state; 怀疑-01 :aspect habitual
Sentence 28 (不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。)
  the gold has, you do not: 抛开-01 :ARG1 identity-91; 抛开-01 :ARG0 者; 者; 读-01 :ARG0 者; 读-01; 信任-01 :ARG0 者; 信任-01 :aspect process; 抛开-01 :temporal 暂时; 抛开-01 :reason 娱乐; 娱乐; 开始-01 :temporal 开始; 开始; 开始 :op1 date-entity; 开始-01 :aspect activity
  you have, the gold does not: 加注-00 :ARG0 刊; identity-91 :ARG2 抛开-01; 抛开-01 :ARG0 读者; 读者; 信任-01 :ARG0 读者; 信任-01 :aspect state; 抛开-01 :duration 暂时; 抛开-01 :purpose 娱乐-01; 娱乐-01; 娱乐-01 :aspect process; 开始-01 :temporal date-entity; 开始-01 :aspect performance
Sentence 29 (由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 )
  the gold has, you do not: have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 导致-01; 媒体 :medium 中文; 中文; 引用-01 :ARG1 新闻; 引用-01 :mod 不明就里; 引用-01 :aspect performance; and :op2 报导-01; 报导-01 :ARG0 媒体; 报导-01 :ARG1 新闻; 报导-01 :mod 不明就里; 报导-01 :aspect performance; 导致-01 :aspect performance ... (9 more)
  you have, the gold does not: have-reason-91 :ARG1 导致-01; 媒体 :mod 不明就里; 媒体 :medium language; language; language :name name; name :op1 "中文"; 引用-01 :ARG1 报导-01; 飞碟 :mod 外星人; 报导-01 :aspect habitual; 引用-01 :aspect habitual; and :op2 成为-01; 成为-01 :ARG1 报导-01; 成为-01 :ARG2 谣言; 谣言 :mod 网络 ... (4 more)
Sentence 30 (其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。)
  the gold has, you do not: 著名-01 :ARG0 新闻; 怀孕-01 :aspect process
  you have, the gold does not: identity-91 :ARG1 thing; thing; 著名-01 :ARG0 thing; identity-91 :ARG2 新闻; identity-91; 怀孕-01 :aspect performance; identity-91 :aspect state; identity-91 :aspect state
Sentence 31 (该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 新闻; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 响应-01; 呼唤-01 :topic 爱; 呼唤-01 :possessor 人; 人; 看守-01 :ARG0 人; 看守-01; 看守-01 :ARG1 博物馆; 看守-01 :aspect habitual; 呼唤-01 :quote 表示-01; 响应-01 :quote 表示-01 ... (6 more)
  you have, the gold does not: 表示-02; 表示-02 :ARG0 新闻; 表示-02 :ARG1 and; and; and :op1 响应-01; 呼唤-01 :ARG0 看守人; 看守人; 看守人 :mod 博物馆; 呼唤-01 :ARG1 爱; and :op2 怀-02; 孩子 :possessor 看守人; 表示-02 :aspect performance
Sentence 32 (此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 )
  the gold has, you do not: 报导-01 :ARG0 newspaper; and :op2 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :aspect performance; and :op3 转寄-00; 流传-01 :aspect state; 评为-01 :ARG2 thing; thing; include-91 :ARG1 thing; have-degree-91 :ARG1 新闻; have-degree-91; have-degree-91 :ARG2 大; 大
  you have, the gold does not: 报导-01 :ARG0 and; and; and :op1 newspaper; and :op2 newspaper; and :op2 转寄-00; 流传-01 :aspect process; 评为-01 :ARG2 新闻; include-91 :ARG1 新闻
Sentence 33 (该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。)
  the gold has, you do not: 引用-01 :mod 仍; 仍; 引用-01 :aspect performance
  you have, the gold does not: 引用-01 :aspect habitual
Sentence 34 (《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。)
  the gold has, you do not: consecutive; consecutive :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; consecutive :op2 报导-01; 报导-01 :ARG1 拍-01; 拍-01; 拍-01 :ARG0 government-organization; 拍-01 :ARG1 天国; 天国 :place 宇宙; 拍-01 :ARG2 照片; 拍-01 :temporal date-entity; 拍-01 :aspect performance; 拍-01 :quote 报导-01
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 拍到-01; 拍到-01; 拍到-01 :ARG0 government-organization; 拍到-01 :ARG1 照片; 照片 :topic 天国; 天国 :mod 宇宙; 拍到-01 :temporal date-entity; 拍到-01 :quote 报导-01; 拍到-01 :aspect performance
Sentence 35 (据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 )
  the gold has, you do not: 摄-00 :ARG2 照; 照 :unit 张; 张; 照 :mod 这; 这; 照 :topic 城市; 散发-01 :ARG0 城市; 散发-01 :place 黑暗中; 黑暗中; 照; 请求-01 :ARG2 看-02; 看-02; 看-02 :ARG0 individual-person; 看-02 :ARG1 照 ... (5 more)
  you have, the gold does not: 摄-00 :ARG1 照; 照 :mod 城市; 照 :mod 这张; 这张; 散发-01 :ARG0 照; 散发-01 :place 中; 中; 中 :op1 黑暗; 黑暗; 请求-01 :ARG1 看-01; 看-01; 看-01 :ARG0 individual-person; 看-01 :ARG1 照; 看-01 :aspect performance
Sentence 36 (《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 )
  the gold has, you do not: and :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; and :ARG1 报导-01; and; identity-91 :ARG2 天文学家; 天文学家; 天文学家 :place country; 天文学家 :quant 1; 天文学家 :unit 位; 位; 公布-01 :ARG1 thing; thing; 发现-01 :ARG1 thing ... (15 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; identity-91 :ARG2 学家; 学家; 学家 :mod 天文; 天文; 学家 :mod country; 公布-01 :ARG1 发现-01; 发现-01 :mod 惊人; 惊人; 轰炸机 :mod country; 失踪-01 :ARG1 轰炸机; 失踪-01 :aspect performance; 空域 :mod planet; 观察-01 :ARG0 individual-person ... (3 more)
Sentence 37 (《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。)
  the gold has, you do not: and :op1 and; and; and :op1 引用-01; and :op2 报导-01; and :op2 刊载-01; newspaper; 照片 :topic 上空
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 and; and :op1 刊载-01; 照片 :place 上空; 刊载-01 :quote 报导-01; and :op2 酷似-01; 酷似-01 :quote 报导-01
Sentence 38 (该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。)
  the gold has, you do not: 出现-01 :ARG0 country; 脸庞 :part 撒旦魔; 出现-01 :aspect state
  you have, the gold does not: 脸庞 :possessor 撒旦魔; 出现-01 :place country; 出现-01 :aspect performance
Sentence 39 (该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。)
  the gold has, you do not: 右下角 :part 文; 照片 :topic individual-person; 刊登-01 :temporal 同时; 同时
  you have, the gold does not: 刊登-01 :ARG0 文; 文 :part 右下角; 照片 :possessor individual-person
Sentence 40 (《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ，)
  the gold has, you do not: 拍到-01 :ARG1 卫星云图; 卫星云图; 卫星云图 :topic planet; 卫星云图 :quant 1; 卫星云图 :unit 张; and :op2 现-01; 现-01; 现-01 :ARG0 上面; 现-01 :ARG1 脸孔; 脸孔 :part 撒旦; 现-01 :manner 惊; 惊; 现-01 :aspect state; 现-01 :quote 报导-01 ... (35 more)
  you have, the gold does not: 报导-01 :ARG0 newspaper; 拍到-01 :ARG1 云图; 云图; 云图 :quant 1; 云图 :unit 张; 云图 :mod 卫星; 卫星; 云图 :topic planet; and :op2 惊现-00; 惊现-00; 惊现-00 :ARG1 脸孔; 脸孔 :mod 撒旦; 惊现-00 :place 上面; 云图 :part 上面 ... (30 more)
Sentence 41 (尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的)
  the gold has, you do not: 要求-03 :ARG1 consecutive; consecutive; consecutive :op1 复制-01; 复制-01 :quote implicit-predicate; consecutive :op2 给-01; 给-01; 给-01 :ARG1 照片; 给-01 :ARG2 人物; name :op1 "教宗"; name :op2 "若望"; name :op3 "保禄"; name :op4 "二世"; 给-01 :aspect performance; 给-01 :quote implicit-predicate ... (8 more)
  you have, the gold does not: 要求-03 :ARG1 复制-01; 复制-01 :ARG2 人物; name :op1 "若望"; name :op2 "保禄"; name :op3 "二世"; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 教宗; 教宗; but-91 :ARG2 认为-02; 认为-02; 认为-02 :ARG0 当局; 认为-02 :ARG1 具-01; 认为-02 :aspect state
Sentence 42 (《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术)
  the gold has, you do not: name :op1 "人民报"; name :op1 "大纪元"; name :op2 "时报"; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 引起-01; have-reason-91 :ARG2 and; and :op1 发现-01; 头骨 :part individual-person; 达-01 :ARG0 person; person; person :temporal 现代; 现代; 制造-01 :manner 技术 ... (4 more)
  you have, the gold does not: and :op1 引用-01; name :op1 "《"; name :op2 "人民报"; name :op3 "》"; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; 报导-01 :ARG1 发现-01; individual-person :part 头骨; 发现-01 :quote 报导-01; 达-01 :ARG0 现代人; 现代人; 技术 :topic 制造-01 ... (9 more)
Sentence 43 (俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结)
  the gold has, you do not: 科学家 :place country; 检查-01 :temporal 曾; 曾; 解释-01 :aspect process; 解释-01 :quote 称-02; 解释-01 :manner 无法; 无法; 芯片 :place 中; individual-person; individual-person :name name; name; name :op1 "拿破仑"
  you have, the gold does not: 科学家 :mod country; 解释-01 :polarity -; 解释-01 :aspect state; 发现-01 :place 中
Sentence 44 (《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 )
  the gold has, you do not: 科学家 :place country-region; 轰炸机 :place country; date-entity :era 二战时期; 二战时期; 停放-01 :ARG2 中; 中 :op1 口; 口; 口 :part 火山; 火山; 火山 :place 一面; 一面 :part planet; 背-01 :ARG0 planet; 背-01; 背-01 :ARG1 planet ... (4 more)
  you have, the gold does not: 报导-01 :ARG0 newspaper; 科学家 :mod country-region; 消息 :mod 惊人; 轰炸机 :mod country; date-entity :era 二战; 二战; 停放-01 :place 中; 中 :op1 火山口; 火山口; 一面 :part 火山口; 背向-01 :ARG0 一面; 背向-01; 背向-01 :ARG1 planet; 背向-01 :aspect state ... (1 more)
Sentence 45 (这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。)
  the gold has, you do not: 科学家 :place country-region; 得知-01 :ARG2 照片; 发回-01 :ARG3 卫星; 人造-01 :ARG0 卫星; 人造-01; 人造-01 :aspect state; 发回-01 :quote implicit-predicate; 得知-01 :quote implicit-predicate; implicit-predicate
  you have, the gold does not: 科学家 :mod country-region; 得知-01 :source 照片; 发回-01 :source 卫星; 卫星 :mod 人造; 人造
Sentence 46 (据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 )
  the gold has, you do not: exist-91 :ARG0 and; and :op1 上; 上 :op1 机身; 飞机 :unit 架; 架; and :op2 上; 上; 上 :op1 机翼; exist-91 :ARG1 标志; 标志 :topic armed-organization; exist-91 :quote implicit-predicate; but-91 :ARG1 完好-01; 完好-01 :mod 依然; 依然 ... (6 more)
  you have, the gold does not: exist-91 :ARG1 上; 上 :op1 and; and :op1 机身; and :op2 机翼; exist-91 :ARG2 标志; 标志 :mod 明显; 明显; 标志 :mod armed-organization; but-91 :ARG1 破坏-01; but-91 :ARG2 完好-01; 飞机 :part 机体; 显示-01 :aspect performance
Sentence 47 (然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。)
  the gold has, you do not: but-91 :ARG1 消失-01; 消失-01 :ARG0 飞机; 飞机 :mod 这; 这; 飞机 :unit 机; 机; 消失-01 :place 山; 山; 山 :place planet; planet; planet :name name; name; name :op1 "月球"; 消失-01 :mod 竟然 ... (4 more)
  you have, the gold does not: but-91 :ARG2 消失-01; 消失-01 :ARG1 飞机; 飞机 :mod 这架; 这架; 消失-01 :source 月球山; 月球山
Sentence 48 (环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 )
  the gold has, you do not: have-reason-91 :ARG1 诅咒-01; 诅咒-01 :quote 报导-01; 送进-01 :ARG1 集中营; 送进-01 :quote 报导-01; 派发-01 :quote 报导-01; 派发-01 :aspect process; 拒绝-01 :temporal 任-01; 任-01; 任-01 :ARG0 s48i3; s48i3; 任-01 :ARG1 大使; 驻-01 :ARG0 大使; 驻-01; 驻-01 :ARG1 country ... (3 more)
  you have, the gold does not: 报导-01 :ARG0 newspaper; have-reason-91 :ARG1 遭到-01; 遭到-01; 遭到-01 :ARG0 individual-person; 遭到-01 :ARG1 诅咒-01; 遭到-01 :quote 报导-01; 遭到-01 :aspect performance; 派发-01 :ARG0 individual-person; 送进-01 :ARG2 集中营; 派发-01 :aspect performance; 拒绝-01 :temporal 曾任-01; 曾任-01; 曾任-01 :ARG0 individual-person; 曾任-01 :ARG1 大使 ... (5 more)
Sentence 49 (《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 )
  the gold has, you do not: 报导-01 :ARG1 and; and :op1 据-02; 据-02; 据-02 :ARG1 报导-01; 据-02 :aspect state; and :op2 传-01; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 首脑; 首脑 :mod 恐怖-01; 恐怖-01; 下令-01 :ARG1 美女; 大兵 :place country; 勾引-01 :quote 报导-01 ... (12 more)
  you have, the gold does not: 报导-01 :ARG1 报导-01; 报导-01 :ARG1 传-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 首脑; 首脑 :mod 恐怖; 恐怖; 下令-01 :ARG2 美女; 染-02 :aspect state; 下令-01 :ARG1 勾引-01; 大兵 :mod country; 勾引-01 :place and; and :op1 夜总会; and :op2 酒吧 ... (7 more)
Sentence 50 (《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 )
  the gold has, you do not: 卖-01 :quote 报导-01; 还债-01 :quote 报导-01; 国债 :possessor country; 报导-01 :aspect performance; 头版 :part newspaper; 置-01 :aspect state; and :op3 跟进-02; 跟进-02; 跟进-02 :ARG0 媒体; 跟进-02 :ARG1 报导-01; 报导-01 :aspect performance; 跟进-02 :mod 也; 也; 跟进-02 :aspect performance
  you have, the gold does not: 报导-01 :ARG0 newspaper; 还债-01 :ARG0 individual-person; 国债 :mod country; 庞大-01 :aspect state; newspaper :part 头版; 置-01 :aspect performance; and :op3 跟进-01; 跟进-01; 跟进-01 :ARG0 媒体; 跟进-01 :ARG1 报导-01; 报导-01 :ARG0 媒体; 报导-01 :aspect process; 跟进-01 :aspect performance
Sentence 51 (新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 )
  the gold has, you do not: 引用-01 :ARG1 报导-01; 形容-01 :ARG1 have-reason-91; 官员 :place building; 开除-01 :quote 报导-01; have-reason-91 :ARG2 and; and :op1 进入-01; 引诱-01 :quote 报导-01; 进入-01 :quote 报导-01; identity-91 :ARG1 者; 者; 操作-01 :ARG0 者; 操作-01; 操作-01 :place 幕后; 操作-01 :aspect performance ... (1 more)
  you have, the gold does not: 引用-01 :ARG1 形容-01; 报导-01 :ARG0 and; 形容-01 :ARG1 and; and :op1 have-reason-91; have-org-role-91 :ARG3 官员; have-org-role-91; have-org-role-91 :ARG2 building; have-reason-91 :ARG2 进入-01; identity-91 :ARG1 操作者; 操作者; 操作者 :mod 幕后
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发行-01(s1)); (发行-01(s1) :overlap 停止-01(s1)); (闻名-01(s1) :contained 发行-01(s1)); (发行-01(s1) :overlap 报导-01(s1)); (author :partial-affirmative 查证-01(s2)); (周报(s2) :same-entity 周报(s3)); (document-creation-time :depends-on 停刊-01(s4)); (停刊-01(s4) :overlap 继续-01(s4)); (周报(s3) :same-entity newspaper(s4)); (document-creation-time :depends-on 称为-01(s5)); (newspaper(s4) :same-entity 周报(s5)); (周报(s5) :same-entity newspaper(s6)); (创立-01(s7) :overlap 创始-00(s7)); (运用-01(s7) :before 遗留-01(s7)); (创立-01(s7) :before 改为-01(s7)); (author :full-affirmative 创始-00(s7)); (author :full-affirmative have-purpose-91(s7)); (author :full-affirmative have-reason-91(s7)); (newspaper(s6) :same-entity newspaper(s7)); (创立-01(s7) :overlap 成-01(s8)); (newspaper(s7) :same-entity 刊(s8)); (刊(s8) :same-entity newspaper(s9)); (date-entity(s10) :overlap 跌-01(s10)); (newspaper(s9) :same-entity 刊(s10)); (date-entity(s11) :overlap 停止-01(s11)); (停止-01(s11) :overlap 发行-01(s11)); (停止-01(s11) :overlap 继续-01(s11)); (newspaper(s11) :same-entity 周报(s11)) ... (344 more)
  you have, the gold does not: (document-creation-time :before 停止-01(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 报导-01(s1)); (停止-01(s1) :before 发行-01(s1)); (报导-01(s1) :overlap 闻名-01(s1)); (author :full-affirmative 查证-01(s2)); (newspaper(s1) :same-entity 周报(s3)); (document-creation-time :depends-on 目前(s4)); (目前(s4) :contained 停刊-01(s4)); (目前(s4) :overlap 继续-01(s4)); (newspaper(s1) :same-entity newspaper(s4)); (document-creation-time :before 称为-01(s5)); (newspaper(s1) :same-entity 周报(s5)); (newspaper(s1) :same-entity newspaper(s6)); (创立-01(s7) :overlap 改为-01(s7)); (创立-01(s7) :after 遗留-01(s7)); (author :full-affirmative have-org-role-91(s7)); (author :full-affirmative identity-91(s7)); (newspaper(s1) :same-entity newspaper(s7)); (document-creation-time :before 成-01(s8)); (newspaper(s1) :same-entity 刊(s8)); (author :full-affirmative 发行-01(s9)); (newspaper(s1) :same-entity newspaper(s9)); (发行-01(s1) :same-event 发行-01(s9)); (date-entity(s10) :contained 跌-01(s10)); (author :full-affirmative 发行-01(s10)); (newspaper(s1) :same-entity 刊(s10)); (发行-01(s9) :same-event 发行-01(s10)) ... (259 more)

### Differences between run 2 and the gold

Sentence 1 (《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。)
  the gold has, you do not: 停止-01 :mod 已经; 已经; 停止-01 :aspect state; and :op1 and; and; and :op2 传奇; and :op3 新闻; 新闻 :mod 恶搞; 恶搞
  you have, the gold does not: 停止-01 :ARG1 小报; 停止-01 :ARG0 小报; 停止-01 :aspect performance; and :op3 传奇; and :op4 新闻; 新闻 :mod 恶搞-01; 恶搞-01; 恶搞-01 :aspect state
Sentence 2 (该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。)
  the gold has, you do not: 专栏 :mod 各式各样; 专栏 :mod 奇怪; identity-91 :ARG0 程序; identity-91; identity-91 :ARG1 查证-01; 查证-01 :aspect process; 经-01 :mod 都; 都; 经-01 :aspect process
  you have, the gold does not: 程序 :topic 查证-01; 查证-01 :aspect habitual; 经-01 :polarity -; 经-01 :aspect state
Sentence 3 (该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。)
  the gold has, you do not: 拥有-01 :mod 也; 也; 拥有-01 :temporal 曾经; 曾经
Sentence 4 (目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。)
  the gold has, you do not: but-91 :ARG1 停刊-01; 停刊-01 :mod 已经; 已经; 继续-01 :mod 仍; 仍
  you have, the gold does not: and; and :op1 停刊-01; and :op2 but-91; 继续-01 :ARG0 newspaper; 发行-01 :ARG0 newspaper; newspaper :part 网络版
Sentence 5 (由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。)
  the gold has, you do not: 报纸 :temporal 上; 历史 :place country
  you have, the gold does not: 报纸 :place 上; 历史 :mod country
Sentence 7 (创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 )
  the gold has, you do not: have-reason-91 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 创立-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 人; 创始-00 :aspect performance; 创立-01 :ARG1 版面; 容纳-01 :ARG0 版面; 容纳-01 :aspect process; have-purpose-91 :ARG2 运用-01; 运用-01 :aspect activity; have-purpose-91 :aspect state; 小报 :mod 旗下 ... (3 more)
  you have, the gold does not: have-reason-91 :ARG1 创立-01; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 人; 创始-00 :aspect state; 创立-01 :ARG1 newspaper; newspaper :mod 版面; 创立-01 :purpose 运用-01; 运用-01 :ARG0 individual-person; 运用-01 :aspect process; 创立-01 :purpose 容纳-01; 容纳-01 :ARG0 newspaper; newspaper :possessor individual-person; 容纳-01 :aspect habitual ... (1 more)
Sentence 8 (黑白 印刷 也 成 了 该刊 的 特色 。)
  the gold has, you do not: 成-01 :ARG0 印刷-01; 印刷-01 :manner 黑白; 成-01 :ARG1 特色; 成-01 :mod 也; 也
  you have, the gold does not: 成-01 :ARG1 印刷-01; 印刷-01 :mod 黑白; 成-01 :ARG2 特色
Sentence 9 (在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。)
  the gold has, you do not: 达到-01 :ARG0 量
  you have, the gold does not: 达到-01 :ARG1 量; 发行-01 :aspect habitual
Sentence 10 (不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。)
  the gold has, you do not: 跌-01 :ARG0 量; 跌-01 :mod 已经; 已经
  you have, the gold does not: 跌-01 :ARG1 量; 发行-01 :aspect habitual
Sentence 11 (2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。)
  the gold has, you do not: but-91 :ARG1 停止-01; 发行-01 :ARG0 company; 发行-01 :aspect process; 继续-01 :ARG0 网络版; 周报 :part 网络版; 周报; 继续-01 :temporal date-entity
  you have, the gold does not: and; and :op1 停止-01; 发行-01 :aspect habitual; and :op2 but-91; newspaper :part 网络版
Sentence 12 (虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大)
  the gold has, you do not: 宣称-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 报导-01; have-mod-91 :ARG2 真实; 真实; have-mod-91 :mod 都; 都; have-mod-91 :aspect state; have-mod-91 :quote 宣称-01; 宣称-01 :aspect performance; 报导-01 :quote identity-91; 报导-01 :mod 大部分
  you have, the gold does not: 宣称-01 :ARG1 真实-01; 真实-01; 真实-01 :ARG0 报导-01; 真实-01 :aspect state; 宣称-01 :aspect state; 报导-01 :quant 大部分
Sentence 13 (他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复)
  the gold has, you do not: 出现-01 :ARG0 人物; 出现-01 :ARG1 中; 中; 中 :op1 新闻; and :op1 individual-person; individual-person; individual-person :name name; name :op1 "蝙蝠"; name :op2 "男孩"; and :op2 individual-person; individual-person; individual-person :name name; name; name :op1 "外星人" ... (3 more)
  you have, the gold does not: 出现-01 :ARG1 人物; 出现-01 :place 新闻; and :op1 男孩; 男孩; 男孩 :mod 蝙蝠; 蝙蝠; and :op2 person; person; person :name name; name :op1 "P"; name :op2 "'"; name :op3 "Lod"; identity-91 :ARG1 person; identity-91 ... (3 more)
Sentence 14 (其中 最大宗 可 算是 外星人 地球 活动 。)
  the gold has, you do not: 算是-01 :ARG0 implicit-argument; implicit-argument; have-degree-91 :ARG1 implicit-argument; have-degree-91; have-degree-91 :ARG1 大; 大; have-degree-91 :ARG2 最; 最; have-degree-91 :ARG5 其中; implicit-argument :unit 宗; 宗; 算是-01 :ARG1 活动-01; 活动-01; 活动-01 :ARG0 外星人 ... (2 more)
  you have, the gold does not: 算是-01 :ARG1 最大宗; 最大宗; 最大宗 :mod 其中; 算是-01 :ARG2 活动; 活动; 活动 :topic 外星人; 活动 :place planet
Sentence 15 (美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。)
  the gold has, you do not: 指-02 :ARG1 consecutive; consecutive; consecutive :op1 有-03; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG3 第一夫人; and :op2 外星人; 外星人 :name name; 有-03 :quote 指-02; consecutive :op2 领养-00; 领养-00 :quote 指-02
  you have, the gold does not: and :op1 指-02; 指-02 :ARG1 有-03; and; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG3 第一夫人; and :op2 person; person; person :name name; identity-91 :ARG1 person; identity-91; identity-91 :ARG2 外星人; identity-91 :aspect state; and :op2 领养-00 ... (2 more)
Sentence 16 (2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 )
  the gold has, you do not: 支持-01 :ARG1 当-02; 当-02; 当-02 :ARG0 individual-person; 当-02 :ARG1 总统; 支持-01 :aspect state; 报导-01 :quote 报导-01; 合成-01 :ARG1 照片; 合成-01; 合成-01 :aspect performance; 照片 :mod 握手-01; 握手-01 :aspect process; 当选-01 :reason 背书-00; 外星人; 背书-00 :quote 指-02 ... (1 more)
  you have, the gold does not: 支持-01 :ARG1 individual-person; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 总统; 照片 :mod 合成; 合成; 握手-01 :ARG1 照片; 握手-01 :aspect performance; 当选-01 :manner 背书-00; 指-02 :mod 甚至; 甚至
Sentence 17 (不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。)
  the gold has, you do not: 周报 :part 内容; 有-06 :ARG1 能力; 能力; identity-91 :ARG1 能力; identity-91; identity-91 :ARG2 点出-01; 真实-01 :ARG0 新闻; 真实-01; 真实-01 :aspect state; 点出-01 :aspect habitual; identity-91 :aspect state
  you have, the gold does not: 内容 :possessor 周报; 有-06 :ARG1 点出-01; 新闻 :mod 真实; 真实; 点出-01 :aspect performance
Sentence 18 (如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。)
  the gold has, you do not: 刊登-01 :ARG1 位置; 显著-01 :ARG0 位置; 显著-01; 显著-01 :aspect state; 刊登-01 :ARG2 publication; 争论-01 :ARG0 世界; 世界; 世界 :mod 全; 全; 问题 :topic 人; 人; 复制-01 :ARG1 人; 复制-01; 复制-01 :aspect process
  you have, the gold does not: 刊登-01 :ARG1 publication; 刊登-01 :place 位置; 位置 :mod 显著; 显著; 争论-01 :ARG0 全世界; 全世界; 问题 :topic 复制人; 复制人
Sentence 19 (为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 报导-01; 报导-01 :mod 也; 也; 也 :unit 篇; 篇; 也 :quant 1; have-reason-91 :ARG2 讽刺-01; 政策 :topic 外交; 讽刺-01 :aspect performance
  you have, the gold does not: 报导-01 :purpose 讽刺-01; 政策 :mod 外交; 讽刺-01 :aspect process
Sentence 20 (该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。)
  the gold has, you do not: 好事-00 :aspect state; 贴到-01 :ARG1 墙上; 记者团 :place 墙上; 记者团; 记者团 :place building; building; building :name name; 贴到-01 :ARG2 新闻
  you have, the gold does not: 好事-00 :aspect habitual; 贴到-01 :ARG1 新闻; 贴到-01 :ARG2 墙上; organization :part 墙上; organization; organization :name name; name :op3 "记者团"; 贴到-01 :mod 甚至; 甚至
Sentence 21 (某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。)
  the gold has, you do not: and; and :op1 批评-01; 开玩笑-01 :aspect state; 批评-01 :aspect state; and :op2 道-01; 道-01; 道-01 :ARG0 记者; 道-01 :ARG1 算-02; 算-02; 算-02 :ARG0 新闻; 算-02 :ARG1 外星人; 外星人 :place government-organization; government-organization; government-organization :name name ... (9 more)
  you have, the gold does not: 开玩笑-01 :aspect activity; 批评-01 :ARG1 少算-00; 少算-00; 少算-00 :ARG0 新闻; 少算-00 :ARG1 外星人; 外星人 :quant or; 外星人 :mod 至少; 外星人 :place 中; 中; 中 :op1 参议院; 参议院; 少算-00 :aspect performance; 批评-01 :aspect performance
Sentence 22 (在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽)
  the gold has, you do not: have-temporal-91; have-temporal-91 :ARG1 坚持-01; newspaper :mod 只有; 忽略-01 :aspect performance; 事件 :topic 新闻; have-temporal-91 :ARG2 转向-01; 小报 :topic 八卦; 小报 :manner 纷纷; 转向-01 :ARG2 报导-01; 隐私 :possessor 名人; 报导-01 :aspect habitual; 转向-01 :aspect performance
  you have, the gold does not: 报导-01 :ARG0 newspaper; 事件 :mod 新闻; 事件 :mod 这些; 这些; 忽略-01 :aspect habitual; 坚持-01 :mod 只有; 坚持-01 :temporal 转向-01; 小报 :mod 八卦; 转向-01 :manner 纷纷; 转向-01 :ARG1 报导-01; 报导-01 :ARG0 小报; 隐私 :mod 名人; 转向-01 :aspect process
Sentence 23 (据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。)
  the gold has, you do not: implicit-predicate :ARG0 individual-person; implicit-predicate; implicit-predicate :ARG1 新闻; 新闻 :quant 数; 数; 数 :op1 100; 新闻 :unit 篇; 篇; 新闻 :refer-number plural; 言-02 :aspect state
  you have, the gold does not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 作者; 作者; 新闻 :part 作者; 新闻 :quant 数百篇; 数百篇; identity-91 :aspect state; 言-02 :aspect performance
Sentence 24 (不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 )
  the gold has, you do not: but-91 :ARG2 遵循-01; 新闻 :part 内容; newspaper :part 新闻; 报导-01 :manner 格式; 报导-01 :aspect process; 有-03 :ARG0 格式; 有-03; 用语 :ARG0 有-03; 常见-01 :ARG0 用语; 常见-01; 常见-01 :aspect state; 用语 :topic 新闻; 报导-01 :temporal 日期; 报导-01 :aspect process ... (4 more)
  you have, the gold does not: but-91 :ARG2 and; and :op1 遵循-01; 内容 :mod 新闻; 内容 :possessor newspaper; 格式 :mod 报导-01; 报导-01 :aspect habitual; 遵循-01 :aspect habitual; and :op2 have-91; have-91; have-91 :ARG1 内容; have-91 :ARG2 用语; 用语 :mod 常见; 常见; 用语 :mod 新闻 ... (8 more)
Sentence 25 (该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 )
  the gold has, you do not: have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 刊; 写-01 :aspect habitual; 必须-01 :ARG1 看-05; 看-05 :ARG0 有-04; 看-05 :manner 表面上; 表面上; 看-05 :aspect state; 满足-01 :ARG2 and; and :op1 者; 者; 读-01 :ARG0 者; 读-01 ... (22 more)
  you have, the gold does not: have-org-role-92 :ARG3 编辑; have-org-role-92; have-org-role-92 :ARG2 刊; 写-01 :aspect performance; 必须-01 :ARG1 有-04; 有-04 :manner 看-05; 必须-01 :ARG0 编辑; 满足-01 :ARG0 编辑; 满足-01 :ARG1 and; and :op1 读者; 读者; 读者 :quant 一半; 认真-01 :ARG0 读者; 认真-01 ... (12 more)
Sentence 26 (一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把)
  the gold has, you do not: have-reason-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 追-01; 追-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 追-01 :aspect endeavor; 追-01 :manner 拿-03; 拿-03; 拿-03 :ARG0 individual-person; 拿-03 :ARG1 斧头; 拿-03 :aspect performance; 拿-03 :quote 写-01 ... (35 more)
  you have, the gold does not: 写-01 :ARG1 新闻; have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 节食-01; 节食-01 :ARG0 人; 人; 人 :quant 1; 节食-01 :aspect performance; consecutive :op2 饿-01; 饿-01 :ARG0 人; 饿-01 :degree intensifier; consecutive :op3 拿着-01; 拿着-01; 拿着-01 :ARG0 人 ... (16 more)
Sentence 27 (在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。)
  the gold has, you do not: 怀疑-01 :ARG1 真实性; 真实性; 真实性 :possessor 报导-01; 怀疑-01 :temporal 从; 从
  you have, the gold does not: 怀疑-01 :ARG1 真实-01; 真实-01; 真实-01 :ARG0 报导-01; 真实-01 :aspect state; 怀疑-01 :polarity -
Sentence 28 (不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。)
  the gold has, you do not: 开始-01 :ARG0 刊; 抛开-01 :ARG1 identity-91; 抛开-01 :ARG0 者; 者; 读-01 :ARG0 者; 读-01; 信任-01 :ARG0 者; 信任-01 :aspect process; 抛开-01 :reason 娱乐; 娱乐; 加注-00 :aspect habitual; 开始-01 :temporal 开始; 开始; 开始 :op1 date-entity ... (1 more)
  you have, the gold does not: 加注-00 :ARG0 刊; identity-91 :ARG2 抛开-01; 抛开-01 :ARG0 读者; 读者; 信任-01 :ARG0 读者; 信任-01 :aspect state; 抛开-01 :purpose 娱乐-01; 娱乐-01; 娱乐-01 :aspect state; identity-91 :aspect state; 加注-00 :aspect performance; 开始-01 :temporal date-entity; 开始-01 :aspect performance
Sentence 29 (由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 )
  the gold has, you do not: have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 导致-01; 引用-01 :ARG1 新闻; 新闻; 引用-01 :mod 不明就里; and :op2 报导-01; 报导-01 :ARG0 媒体; 报导-01 :ARG1 新闻; 报导-01 :mod 不明就里; 导致-01 :aspect performance; consecutive :op2 成为-01; 成为-01 :ARG0 报导-01; 报导-01 ... (18 more)
  you have, the gold does not: have-reason-91 :ARG1 导致-01; 媒体 :mod 不明就里; 引用-01 :ARG1 报导-01; 飞碟 :mod 外星人; and :op2 成为-01; 成为-01 :ARG1 报导-01; 成为-01 :ARG2 谣言; 谣言 :medium 网络; 导致-01 :aspect habitual; 事 :quant 1
Sentence 30 (其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。)
  the gold has, you do not: 怀孕-01 :aspect process; 著名-01 :mod 其中
  you have, the gold does not: 新闻 :mod 其中; 怀孕-01 :aspect performance; identity-91 :aspect state
Sentence 31 (该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。)
  the gold has, you do not: 表示-01; 表示-01 :ARG0 新闻; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 响应-01; 呼唤-01 :topic 爱; 呼唤-01 :possessor 人; 人; 看守-01 :ARG0 人; 看守-01; 看守-01 :ARG1 博物馆; 看守-01 :aspect habitual; 呼唤-01 :quote 表示-01; 响应-01 :quote 表示-01 ... (5 more)
  you have, the gold does not: 表示-02; 表示-02 :ARG0 新闻; 表示-02 :ARG1 and; and; and :op1 响应-01; 呼唤-01 :ARG0 看守人; 看守人; 看守人 :mod 博物馆; 呼唤-01 :ARG1 爱; and :op2 怀-02; 孩子 :possessor 看守人; 怀-02 :aspect state; 表示-02 :aspect performance
Sentence 32 (此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 )
  the gold has, you do not: 报导-01 :ARG0 newspaper; and :op2 报导-01; 报导-01; 报导-01 :ARG0 newspaper; name :op1 "新浪网"; newspaper :place country; country; country :name name; name; 报导-01 :aspect performance; and :op3 转寄-00; 流传-01 :ARG0 新闻; 流传-01 :aspect state; 新闻 :quant 10 ... (4 more)
  you have, the gold does not: 报导-01 :ARG0 and; and; and :op1 newspaper; and :op2 newspaper; name :op2 "新浪网"; and :op2 转寄-00; 流传-01 :ARG1 新闻; 流传-01 :aspect process; 新闻 :mod 十大; 十大; include-91 :aspect state
Sentence 33 (该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。)
  the gold has, you do not: 引用-01 :mod 仍; 仍; 引用-01 :aspect performance
  you have, the gold does not: 引用-01 :aspect activity
Sentence 34 (《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。)
  the gold has, you do not: consecutive; consecutive :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; consecutive :op2 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :ARG1 拍-01; 拍-01; 拍-01 :ARG0 government-organization; 拍-01 :ARG1 天国; 天国 :place 宇宙; 拍-01 :ARG2 照片; 拍-01 :temporal date-entity; 拍-01 :aspect performance ... (1 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 拍到-01; 拍到-01; 拍到-01 :ARG0 government-organization; 拍到-01 :ARG1 照片; 照片 :topic 天国; 天国 :mod 宇宙; 拍到-01 :temporal date-entity; 拍到-01 :aspect performance
Sentence 35 (据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 )
  the gold has, you do not: 摄-00 :ARG2 照; 照 :unit 张; 张; 照 :mod 这; 这; 照 :topic 城市; 散发-01 :ARG0 城市; 散发-01 :place 黑暗中; 黑暗中; 照; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 教宗; 请求-01 :ARG2 看-02 ... (8 more)
  you have, the gold does not: 摄-00 :ARG1 照; 照 :mod 这张; 这张; 照 :mod 城市; 散发-01 :ARG0 照; 散发-01 :place 中; 中; 中 :op1 黑暗; 黑暗; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 教宗; 请求-01 :ARG1 看-01; 看-01 ... (3 more)
Sentence 36 (《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 )
  the gold has, you do not: and :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; and :ARG1 报导-01; 报导-01 :ARG0 newspaper; and; identity-91 :ARG2 天文学家; 天文学家; 天文学家 :place country; 天文学家 :quant 1; 天文学家 :unit 位; 公布-01 :ARG1 thing; thing; 发现-01 :ARG1 thing ... (20 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; identity-91 :ARG2 学家; 学家; 学家 :mod 天文; 天文; 学家 :mod country; 学家 :quant 1; 学家 :unit 位; identity-91 :aspect state; 公布-01 :ARG1 发现-01; 发现-01 :mod 惊人; 惊人; 失踪-01 :temporal 时期; 时期 ... (7 more)
Sentence 37 (《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 引用-01; and :op2 报导-01; 报导-01 :ARG0 newspaper; and :op2 刊载-01; 刊载-01 :ARG0 newspaper; newspaper; 撒旦魔 :part 脸庞; 照片 :topic 上空; 刊载-01 :manner 篇幅; 篇幅; 篇幅 :mod 大 ... (1 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 刊载-01; 照片 :place 上空; 脸庞 :possessor 撒旦魔; 刊载-01 :manner 大篇幅; 大篇幅
Sentence 38 (该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。)
  the gold has, you do not: 出现-01 :ARG0 country; 脸庞 :part 撒旦魔; 出现-01 :aspect state
  you have, the gold does not: 脸庞 :possessor 撒旦魔; 出现-01 :place country; 出现-01 :aspect performance
Sentence 39 (该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。)
  the gold has, you do not: 刊登-01 :ARG1 右下角; 右下角 :part 文; 刊登-01 :ARG2 照片; 照片 :topic individual-person; 刊登-01 :temporal 同时; 同时
  you have, the gold does not: 刊登-01 :ARG0 文; 刊登-01 :ARG1 照片; 照片 :possessor individual-person; 刊登-01 :place 右下角; 文 :part 右下角
Sentence 40 (《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ，)
  the gold has, you do not: 拍到-01 :ARG1 卫星云图; 卫星云图; 卫星云图 :topic planet; 卫星云图 :quant 1; 卫星云图 :unit 张; 拍到-01 :quote 报导-01; and :op2 现-01; 现-01; 现-01 :ARG0 上面; 现-01 :ARG1 脸孔; 脸孔 :part 撒旦; 现-01 :manner 惊; 惊; 现-01 :aspect state ... (42 more)
  you have, the gold does not: 拍到-01 :ARG1 云图; 云图; 云图 :quant 1; 云图 :unit 张; 云图 :mod 卫星; 卫星; 卫星 :mod planet; and :op2 惊现-01; 惊现-01; 惊现-01 :ARG1 脸孔; 脸孔 :mod 撒旦; 惊现-01 :place 上面; 惊现-01 :aspect performance; 脸 :mod 这张 ... (28 more)
Sentence 41 (尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的)
  the gold has, you do not: 要求-03 :ARG1 consecutive; consecutive; consecutive :op1 复制-01; 复制-01 :aspect performance; 复制-01 :quote implicit-predicate; consecutive :op2 给-01; 给-01; 给-01 :ARG1 照片; 给-01 :ARG2 人物; name :op1 "教宗"; name :op2 "若望"; name :op3 "保禄"; name :op4 "二世"; 给-01 :aspect performance ... (9 more)
  you have, the gold does not: 要求-03 :ARG1 复制-01; 复制-01 :ARG2 人物; name :op1 "若望"; name :op2 "保禄"; name :op3 "二世"; 复制-01 :aspect process; but-91 :ARG2 认为-02; 认为-02; 认为-02 :ARG0 当局; 认为-02 :ARG1 具-01; 认为-02 :aspect state
Sentence 42 (《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术)
  the gold has, you do not: name :op1 "人民报"; name :op1 "大纪元"; name :op2 "时报"; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 引起-01; have-reason-91 :ARG2 and; 头骨 :part individual-person; 达-01 :ARG0 person; person; person :temporal 现代; 现代; 制造-01 :manner 技术; 制造-01 :aspect performance ... (3 more)
  you have, the gold does not: name :op1 "《"; name :op2 "人民报"; name :op3 "》"; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; 报导-01 :ARG1 and; 头骨 :possessor individual-person; 达-01 :ARG0 现代人; 现代人; 技术 :topic 制造-01; 制造-01 :aspect habitual; 制造-01 :ARG1 芯片 ... (3 more)
Sentence 43 (俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 academic-organization; have-org-role-91 :ARG3 会长; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 academic-organization; have-org-role-91 :ARG3 院士; 科学家 :place country; individual-person :part 遗骸; 检查-01 :quote 称-02; 解释-01 :aspect process; 解释-01 :quote 称-02; 解释-01 :manner 无法 ... (8 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 academic-organization; have-org-role-92 :ARG3 会长; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 academic-organization; have-org-role-92 :ARG3 院士; 科学家 :mod country; 遗骸 :possessor individual-person; 解释-01 :polarity -; 解释-01 :aspect state; 发现-01 :place 中; 头骨 :possessor individual-person
Sentence 44 (《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 )
  the gold has, you do not: 科学家 :place country-region; 轰炸机 :temporal date-entity; date-entity :era 二战时期; 二战时期; 停放-01 :ARG2 中; 中 :op1 口; 口; 口 :part 火山; 火山; 火山 :place 一面; 一面; 一面 :part planet; 背-01 :ARG0 planet; 背-01 ... (7 more)
  you have, the gold does not: 科学家 :mod country-region; 消息 :mod 惊人; 轰炸机 :temporal 时期; 时期; 时期 :mod 二战; 二战; 停放-01 :place 中; 中 :op1 火山口; 火山口; 面 :part 火山口; 面; 面 :quant 1; 背向-01 :ARG0 面; 背向-01 ... (4 more)
Sentence 45 (这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。)
  the gold has, you do not: 科学家 :place country-region; 得知-01 :ARG2 照片; 发回-01 :ARG3 卫星; 人造-01 :ARG0 卫星; 人造-01; 人造-01 :aspect state; 发回-01 :quote implicit-predicate; 得知-01 :quote implicit-predicate; implicit-predicate
  you have, the gold does not: 科学家 :mod country-region; 得知-01 :source 照片; 发回-01 :ARG0 卫星; 卫星 :mod 人造; 人造
Sentence 46 (据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 )
  the gold has, you do not: exist-91 :ARG0 and; and :op1 上; 上 :op1 机身; 飞机 :unit 架; 架; and :op2 上; 上; 上 :op1 机翼; exist-91 :ARG1 标志; 标志 :topic armed-organization; exist-91 :quote implicit-predicate; and :op2 but-91; but-91 :ARG1 完好-01; 完好-01 :mod 依然 ... (6 more)
  you have, the gold does not: exist-91 :ARG1 上; 上 :op1 and; and :op1 机身; and :op2 机翼; exist-91 :ARG2 标志; 标志 :mod 明显; 明显; 标志 :mod armed-organization; and :op2 破坏-01; and :op3 but-91; but-91 :ARG2 完好-01
Sentence 47 (然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。)
  the gold has, you do not: but-91 :ARG1 消失-01; 消失-01 :ARG0 飞机; 飞机 :mod 这; 这; 飞机 :unit 机; 机; 消失-01 :place 山; 山; 山 :place planet; planet; planet :name name; name; name :op1 "月球"; 消失-01 :mod 竟然 ... (5 more)
  you have, the gold does not: but-91 :ARG2 消失-01; 消失-01 :ARG1 飞机; 飞机 :mod 这架; 这架; 消失-01 :source 月球山; 月球山; 科学家 :mod 们; 们
Sentence 48 (环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 )
  the gold has, you do not: have-reason-91 :ARG1 诅咒-01; 诅咒-01 :quote 报导-01; 派发-01 :ARG2 人; 送进-01 :ARG1 集中营; 送进-01 :quote 报导-01; 派发-01 :quote 报导-01; 派发-01 :aspect process; 拒绝-01 :quote 报导-01; 拒绝-01 :temporal 任-01; 任-01; 任-01 :ARG0 s48i3; s48i3; 任-01 :ARG1 大使; 驻-01 :ARG0 大使 ... (5 more)
  you have, the gold does not: have-reason-91 :ARG1 遭到-01; 遭到-01; 遭到-01 :ARG0 individual-person; 遭到-01 :ARG1 诅咒-01; 遭到-01 :aspect performance; 派发-01 :ARG0 individual-person; 派发-01 :affectee 人; 送进-01 :ARG2 集中营; 派发-01 :aspect performance; 拒绝-01 :temporal 担任-01; 担任-01; 担任-01 :ARG0 individual-person; 担任-01 :ARG1 大使; have-org-role-92 :ARG3 大使 ... (4 more)
Sentence 49 (《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 )
  the gold has, you do not: 报导-01 :ARG1 and; and :op1 据-02; 据-02; 据-02 :ARG1 报导-01; 报导-01; 据-02 :aspect state; and :op2 传-01; 首脑 :mod 恐怖-01; 恐怖-01; 下令-01 :ARG1 美女; 大兵 :place country; 勾引-01 :quote 报导-01; 勾引-01 :aspect process; 勾引-01 :purpose 传播-01 ... (13 more)
  you have, the gold does not: 报导-01 :ARG1 传-01; 首脑 :mod 恐怖; 恐怖; identity-91 :aspect state; 下令-01 :ARG2 美女; 染-02 :aspect state; 下令-01 :ARG1 勾引-01; 大兵 :mod country; 勾引-01 :place and; and :op1 夜总会; and :op2 酒吧; 勾引-01 :manner 专门; 勾引-01 :purpose and; and ... (7 more)
Sentence 50 (《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 )
  the gold has, you do not: 卖-01 :quote 报导-01; 卖-01 :purpose 还债-01; 还债-01; 还债-01 :quote 报导-01; 还债-01 :aspect process; 国债 :possessor country; 头版 :part newspaper; 置-01 :aspect state; and :op3 跟进-02; 跟进-02; 跟进-02 :ARG0 媒体; 跟进-02 :ARG1 报导-01; 跟进-02 :mod 也; 也 ... (1 more)
  you have, the gold does not: 卖-01 :purpose 还-01; 还-01; 还-01 :ARG0 individual-person; 还-01 :ARG1 债; 债; 还-01 :aspect process; 国债 :mod country; 庞大-01 :aspect state; newspaper :part 头版; 置-01 :aspect performance; and :op3 报导-01; 报导-01 :ARG0 媒体; 报导-01 :manner 跟进; 跟进
Sentence 51 (新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 )
  the gold has, you do not: 形容-01 :ARG0 报导-01; 形容-01 :ARG1 have-reason-91; 官员 :place building; 开除-01 :quote 报导-01; have-reason-91 :ARG2 and; and :op1 进入-01; 引诱-01 :quote 报导-01; 进入-01 :quote 报导-01; identity-91 :ARG1 者; 者; 操作-01 :ARG0 者; 操作-01; 操作-01 :place 幕后; 操作-01 :aspect performance ... (1 more)
  you have, the gold does not: 报导-01 :ARG1 形容-01; 形容-01 :ARG1 and; and :op1 have-reason-91; have-org-role-91 :ARG1 官员; have-org-role-91; have-org-role-91 :ARG2 building; have-reason-91 :ARG2 进入-01; identity-91 :ARG1 操作者; 操作者; 操作者 :mod 幕后
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发行-01(s1)); (发行-01(s1) :overlap 停止-01(s1)); (闻名-01(s1) :contained 发行-01(s1)); (document-creation-time :before 综合-01(s2)); (经-01(s2) :overlap 查证-01(s2)); (author :partial-affirmative 查证-01(s2)); (停刊-01(s4) :overlap 继续-01(s4)); (document-creation-time :depends-on 称为-01(s5)); (author :full-affirmative have-purpose-91(s7)); (author :full-affirmative have-reason-91(s7)); (创立-01(s7) :overlap 成-01(s8)); (停止-01(s11) :overlap 继续-01(s11)); (newspaper(s11) :same-entity 周报(s11)); (document-creation-time :before 宣称-01(s12)); (报导-01(s12) :overlap 报导-01(s12)); (报导-01(s12) :overlap 报导-01(s12)); (author :full-affirmative have-mod-91(s12)); (author :full-affirmative newspaper(s12)); (newspaper(s12) :full-affirmative have-mod-91(s12)); (author :full-affirmative newspaper(s12)); (newspaper(s12) :full-affirmative 报导-01(s12)); (author :full-affirmative newspaper(s12)); (newspaper(s12) :full-affirmative 报导-01(s12)); (author :full-affirmative newspaper(s12)); (document-creation-time :before 报导-01(s13)); (创造-01(s13) :overlap 航天员(s13)); (document-creation-time :before 算是-01(s14)); (算是-01(s14) :overlap 活动-01(s14)) ... (326 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (identity-91(s1) :overlap 闻名-01(s1)); (停止-01(s1) :before 发行-01(s1)); (author :full-affirmative 恶搞-01(s1)); (document-creation-time :overlap 综合-01(s2)); (综合-01(s2) :overlap 查证-01(s2)); (author :full-affirmative 查证-01(s2)); (document-creation-time :overlap 目前(s4)); (停刊-01(s4) :after 继续-01(s4)); (发行-01(s1) :same-event 发行-01(s4)); (document-creation-time :overlap 称为-01(s5)); (author :full-affirmative identity-91(s7)); (创刊-01(s6) :same-event 创立-01(s7)); (document-creation-time :overlap 成-01(s8)); (达到-01(s9) :overlap have-quant-91(s9)); (author :full-affirmative 发行-01(s9)); (author :full-affirmative have-quant-91(s9)); (跌-01(s10) :overlap have-quant-91(s10)); (author :full-affirmative 发行-01(s10)); (author :full-affirmative have-quant-91(s10)); (停止-01(s11) :overlap identity-91(s11)); (停止-01(s11) :after 继续-01(s11)); (author :full-affirmative identity-91(s11)); (刊(s10) :same-entity newspaper(s11)); (发行-01(s4) :same-event 发行-01(s11)); (document-creation-time :overlap 宣称-01(s12)); (宣称-01(s12) :overlap 真实-01(s12)); (宣称-01(s12) :overlap identity-91(s12)) ... (250 more)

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
