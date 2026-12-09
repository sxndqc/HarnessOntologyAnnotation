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
  - wiki entries: a tabloid newspaper and the rumours other media copied from it (世界 新闻 周报, 引用 报导, 外星人), a video game, the US 3 美元 金币 coin, the 缅甸 civil war, 贞孝 节烈 牌坊 (memorial archways for chaste widows), a Canadian Chinese pay-TV station (城市 电视: licences, CRTC, takeovers, channels, programmes);
  - biographies (the military conductor 于海: career posts, 政协, the 国歌法), TV shows and stations, a TV episode, reality-show season summaries (天桥 骄子 第十一季: challenges, budgets, prizes, teams, judges), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add structure the words do not express, and do not put in a verb that is not written.
- **Words the runs drop again and again: keep them as nodes.** In every practice document both runs left out the adverbs 已经/已, 也, 亦, 仍/仍然, 都, 甚至, 还, 竟然, 依然 and 同时. Write each one as `:mod (word)` (`同时` → `:temporal`). Examples: 一份 已经 停止 发行 的 小报 → `(小报 :ARG1-of (发行-01 :ARG1-of (停止-01 :mod (已经) :aspect state) :aspect habitual))`; 仍 继续 发行 → `(继续-01 :mod (仍) …)`; 也 成 了 特色 → `(成-01 … :mod (也))`.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence. Never write `multi-sentence` or a second graph.
    - Join the clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`/`have-reason-91` or `:cause`.
    - When a line has a 。 inside it, group the clauses by part. The top `and` gets one child per part, and each part with several clauses becomes its own `and`. Do not write a flat `and` with op1…op6.
    - **Group clauses by subject even when there is no 。.** Clauses that share a new subject form a nested `and`.
      - A 开火 ， B 投诉 并 要求 … → `(and 开火 (and 投诉 要求))`.
      - X 宣布 … 并 指出 … ， 领袖 表示 … 并 谴责 … → `(and 宣布 指出 (and 表示 谴责))`.
      - Exception, from the season-summary gold: when one person does two parallel acts (提姆·冈恩 亲自 拜访 和 指导 X), write them as flat ops of the top `and`, with the shared `:temporal`/`:manner` re-entrant on both.
    - **"X 是 Y ， (X) 做 A ， 并 做 B" → a top `and` of identity-91, A and B, with X re-entrant as the subject of A and B.** Never hang A and B under Y as `:ARG0-of` relative clauses. Example: 城市 电视 是 … 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 … 时段 → `(and (identity-91 …) (广播-01 :ARG0 s1c …) (设-01 …))`.
  - **Define each variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:result`, `:end-state` on nouns, `:time` outside a date-entity, `:participant`, `:range` outside an ordinal-entity. One exception for `:range`: the season-summary gold wrote `:range (内 :op1 duration)` for 在 四个月内.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `or-91`, `range-entity`, `degree-entity`, `有-03` for possession.
    - Do not write `between` either, except in these cases:
      - the `range` concept for 介乎 (see the senses);
      - a year-to-month span in a biography: 1990 年 至 2003 年 3 月间 → `:duration (between :op1 d1 :op2 d2)` (`(间 :op1 :op2)` also occurred);
      - 小学 三 、 四年级 → `(between :op1 (年级 :ord (ordinal-entity :value 3)) :op2 (年级 …))`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital` or `城市` as an entity type.
    - A village (和平 村) → `human-settlement`. A hospital → `facility`. A street → `road`.
    - Exceptions in the gold:
      - Coordinates (北纬 31.4118 ° 东经 34.3231 °) → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)`.
      - An elided repeated head ("第二次 是 …", "离 第一次 相隔") → `(implicit-predicate :ord …)` for an event, or `(implicit-argument :ord …)` for an entity.
      - A verbless clause also uses implicit-predicate: 设计师 须 以 两人 一队 → `(须-01 :ARG1 (implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1)))`.
      - "本集 为 第十一季 回顾" → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))))`. A later 第十一季 in the same sentence re-uses that implicit-argument.
      - An object the text leaves unsaid: 引用 (报导) → `(引用-01 :ARG1 (implicit-argument))` occurred.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write Arabic numbers in digits: 697 万 → `6970000`; 1,155 → `1155`.
      - 万元 has two forms in the gold: 5.6 万元 → `:quant 5.6 :unit (万元)`, and 380 万元 → `:quant 3800000` with no unit.
      - Multiply out amounts with 万美元: 五万美元 → `(monetary-quantity :quant 50000 :unit (美元))`; 一 万美元 → `:quant 10000 :unit (美元)`; 二万五千美元 → `:quant 25000`. Never write `:quant 1 :unit (万美元)`.
      - **Numerals written in Chinese characters stay word nodes**: 一 小时 → `:quant (一) :unit (小时)`; 两天 → `:quant (两) :unit (天)`; 一种 → `:quant (一) :unit (种)`; 一座 → `:quant (一) :unit (座)`; 四 大 字 → `:quant (四)`; 明清 二代 → `(明清 :quant (二) :unit (代))`; 每个 → `:quant (每) :unit (个)`; 另 一条 → `:mod (另一条)`; 几次 变动 → `(变动 :quant (几) :unit (次))`; 十余所 大学 → `(大学 :quant (十余) :unit (所))`; 数百篇 新闻 → `(新闻 :quant (数 :op1 100) :unit (篇))`.
      - But these classifier phrases before a noun became digits:
        - 一份/一间/一个/一辆/一位/一款/一部/一篇/一张/一条/一枚 → `:quant 1`;
        - 两条/两项/两间/两款/两位 → `:quant 2`;
        - 半颗 地球 → `:quant 0.5 :unit (颗)`;
        - 一天/两天 of time → `(temporal-quantity :quant 1/2 :unit (天))`; 半小时 → `(temporal-quantity :quant 0.5 :unit (小时))`.
      - 70 多岁 → `:age (多 :op1 70)`. 不到 一个 小时 → `(到-01 :polarity - :ARG0 (temporal-quantity :quant 1 :unit (小时)))`.
    - Fractions written in words stay word nodes: `(千分之二)`, `(三分之一 :mod (超过))`. Never turn them into a percentage-entity. 100% → `(percentage-entity :value 100)`.
    - Latin letters used as a plain concept are written in lowercase: `(3d)`, `(unrwa)`, `(ocha)`, `(4k)`, `(ml)`, `(talentvision-ii)`.
  - Never write English words where the text has Chinese: `(年)`, `(天)`, `(度)`. Copy symbols as written: `°C`.
    - Exception: an English gloss in brackets after a term → identity-91 to a lowercase hyphenated concept (three-dollar-piece, deconflicted-zone), or to a second named entity for a book title or a person's name in Latin letters.
    - Organization abbreviations in brackets: 加拿大 视讯 委员会 （ CRTC ） → `:ARG1-of (identity-91 :ARG2 (organization :name "CRTC"))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes, and one token stays one node.**
    - 贞孝 节烈 牌坊 → two `:mod`. 贞孝节烈 牌坊 → one `:mod`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - A space-joined pair inside a 、-list is a nested `and`: 奇闻 轶事 、 都会 传奇 、 恶搞 新闻 → `(and (and (奇闻) (轶事)) (传奇 :mod (都会)) (新闻 :mod (恶搞)))`.
    - Never glue tokens together:
      - not 收费电视 from 收费 电视, not 维生流水线 from 维生 流水线;
      - not 立法委员 from 立法 委员 → `(委员 :mod (立法))`;
      - not 人道主义 from 人道 主义 → `(主义 :topic (人道))`; 爱国 主义 → `(主义 :topic (爱国))`;
      - not 自古以来 from 自古 以来 → `(以来 :op1 (自古))`.
      - Exceptions in the gold:
        - 总括而言, 袭击案, 一行人, 名侦探, 生命条, 岛上, 每小时 (from 每 小时), 副司长, 定义户 (from 定义 户), 电视台 (from 电视 台);
        - from the tabloid gold: 都会 (from 都 会), 天文学家 (from 天文 学家), 卫星云图 (from 卫星 云图), 黑暗中, 表面上, 二战时期;
        - 近年 来 → `(近年来)` in the biography gold (an older gold split it);
        - 营养 不 良 → 营养不良-01; 每 一 辆 → (每一辆);
        - a quoted coined term with a gloss: “ 去 冲突 地带 （ deconflicted zone ） ” → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`;
        - **a quoted inscription or slogan becomes one joined word node**: “ 钦 旌 节 孝 ” → `(钦旌节孝)`. Not a string-entity, and not one node per character.
    - **A long untokenized chunk is still analyzed into words**: “为了确保交通路线安全” → `:purpose (确保-01 :ARG1 (安全-01 :ARG0 (路线 :mod (交通))))`. Never write it as one concept.
    - Never split a single token: 各区, 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者, 节孝祠, 贞节牌坊, 时尚之都, 创业金, 侍应服, 球童服, 生死战, 节目组, 优胜者, 双方, 网络版, 头版, 右下角. 两年 后 → `(后 :op1 (两年))`.
      - Exceptions in the gold:
        - 这时 → `(时 :mod (这))`; 多国 → `(国 :quant (多))`; 多地 → `(地 :mod (多))`; 全世界 → `(世界 :mod (全))`;
        - 反恐 → `(反-01 :ARG1 (恐))`;
        - 惊现 → `(现-01 :manner (惊))`;
        - 轻伤 者 → `(者 :ARG0-of (轻伤-01))`; 掌权者/抄袭者 → `(者 :ARG0-of …)`;
        - in the tabloid gold:
          - 读者 → `(者 :ARG0-of (读-01))`;
          - 看守人 → `(人 :ARG0-of (看守-01 :ARG1 (博物馆)))`;
          - 操作者 → `(者 :ARG0-of (操作-01))`;
          - 观测员 → `(员 :ARG0-of (观测-01))`;
          - 复制人 → `(人 :ARG1-of (复制-01))`;
          - 现代人 → `(person :temporal (现代))`;
          - 创始人 → `(人 :ARG0-of (创始-00))`;
        - 所在地 → `(地 :ARG1-of (所在-01 …))`;
        - 子公司 → `(公司 :mod (子) :part (company "新" "时代" "集团"))`;
        - 该台 → usually `(台 :mod (该))`; the bare `(该台)` also occurred. 该刊/该报/该文 → `(刊/报/文 :mod (该))`;
        - 新闻节目/电视节目 → `(节目 :mod (新闻))`;
        - in the biography gold: 工程兵 → `(兵 :topic (工程))`, 语录歌 → `(歌 :topic (语录))`, 样板戏 → `(戏 :topic (样板))`, 临县 → `(县 :mod (临))`, 不尊重 → `(尊重 :polarity -)`;
        - in the season-summary gold: 女模特儿 → `(模特儿 :mod (女))`; 电视广告 → `(广告 :mod (电视))`; 香水品牌 → `(品牌 :topic (香水))`; 某学校 → `(学校 :mod (某))`; 优缺点 → `(and (优点) (缺点))`; 评审们 → `(评审 :refer-number plural)`; 试衣 → `(试-01 :ARG1 (衣))`.
  - **A noun with the plural suffix 们 (评审们, 学生们, 科学家 们) → the bare noun with `:refer-number plural`.** Never write a `(们)` node.
  - A named person is `individual-person` or `person`; both are accepted.
    - Bare `person` is used for 我们/我/你/您/他们, and for counted 人 in a list (1 人 来自 波兰 → `(person :quant 1 …)`).
    - Named fictional characters are named individual-persons, with the descriptive word inside the name: 蝙蝠 男孩 → `(individual-person :name (name :op1 "蝙蝠" :op2 "男孩"))`; 外星人 P ' Lod → `:op1 "外星人" :op2 "P" :op3 "'" :op4 "Lod"`.
  - **Never add a year, a month or other information that is not written, even when the year of the article is obvious.**
    - 12 月 18 日 → `(date-entity :month 12 :day 18)`, with no `:year`. 7 日 → `:day 7` only.
    - Only 同年/次年 + month get the year filled in. A second mention of the same year (于 同年 启播) re-uses the date-entity variable of the first mention. 翌年 alone stays `(翌年)`.
    - A holiday is a named `festival`.
- **Modal triples. This is the most frequent error:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person first.
  - **Never use `:unspecified`.**
  - **Every event node gets its own modal triple.** This includes relative clauses, purposes, complements, events inside `:temporal`, identity-91, have-mod-91, have-91, have-place-91, have-purpose-91, have-reason-91, have-temporal-91, the role nodes and event nouns. Never give one to `and`, `consecutive`, `but-91`, `contrast-91`, or to a non-event node.
  - **Default: `(author :full-affirmative X)`. If the event has `:polarity -`, write `(author :full-negative X)`.** The gold uses this even for:
    - the content of reporting verbs (宣布, 指出, 称, 表示, 认为, 强调, 回应, 教导, 写道, 报告, 告知, 宣称 …), and content attributed to a newspaper (根据 厦门 晚报 的 报道 …);
    - a party's own claim or belief: 以军 的 说法 / 情报 称 …, 坚持 X 是 …, 误 以为 X → X is full-affirmative, not partial and not neutral;
    - the complements of 要求, 允许, 批准, 计划, 试图, 呼吁, 建议, 提醒, 指引, 希望, 决定 and 须, and purposes;
    - the event under 是否 (truth-value);
    - events under deontic or permission modals in rules and policies: 可以 祝福, 必须 得到 → full-affirmative; 不可 饶恕, 不 应 受到, 不能 强迫, 不 强制, 不能 落地 → full-negative (not neutral-negative);
    - 易/容易 感冒, 宜 提供 and 或 影响 (may affect);
    - future 会 in a show's rules (优胜者 会 获得 …, 设计师 会 有 …).
  - Ability or option → `neutral-affirmative`:
    - 可 + verb (可 于 全国 接收, 冠军 可 得到 …, 可 选择 …) and 可 追溯;
    - 能/能够 + verb (已经 能 用 乐器 演奏, 能够 晋身 时装周);
    - the verb under 有 能力.
  - Future 将/将会 + verb → `partial-affirmative`.
  - **Rumours and tabloid stories → `partial-affirmative`** for every reported event, including relative clauses, purposes and nested content. The reporting verbs themselves (引用, 报导, 称, 表示) stay `full-affirmative`.
    - This applies with an explicit rumour word (据传, 传), with X 引用 报导, and with a dubious tabloid source.
    - **Follow-up sentences that continue such a story without a new source stay partial-affirmative too**: 这个 消息 是 科学家 从 照片 得知 的; 据 照片 显示 …; 然而 这架 飞机 消失 了; 柯林顿 仍 要求 …. Run 2 wrote full-affirmative for these.
    - A plain newspaper report is not a rumour.
  - The content of 看起来 有 这么 一回事 and an imperative inside a quoted notice (请 读者 抛开 …) → `partial-affirmative` in the tabloid gold.
  - `neutral-affirmative`, with no 可能 node:
    - epistemic 可能 (其下 可能 记载 … 或 两侧 附 … → neutral-affirmative on both events; 幕后 的 操作者 可能 是 X);
    - 似乎 (partial-affirmative also occurred);
    - the content of 怀疑;
    - 可 算是.
  - 不太 + verb → `partial-negative`, with no polarity. 无法 解释 → partial-negative.
  - 无法/难以 + verb: two golds wrote `:polarity -` with `full-negative`. The TV-station gold wrote 难以 支持 as `partial-negative` with no `:polarity`. Never combine `:polarity -` with partial-negative.
- **`:quote` depends on the genre.**
  - Manchester incident news: the gold put `:quote <reporting verb>` on the content events.
  - **Tabloid and rumour retellings: put `:quote` on every event inside the reported content, including nested ones** (relative clauses, purposes, the second clause of a consecutive). It points to the speech verb (报导-01, 指-02, 称-02, 表示-01, 宣称-01), never to 引用-01.
    - Follow-up sentences of the same story with no reporting verb (s45–s47 kind) → `:quote (sNi / implicit-predicate)` on the root and on each event, with that implicit-predicate `:same-event` to the earlier 报导.
  - Everywhere else, including other Wikinews news and biographies: no `:quote`. The content is just the ARG1 of the reporting verb.
- **Coreference: keep it minimal unless the document is built around one referent.**
  - News and encyclopedia documents had 0–8 coref triples in the gold, against 13–65 in the runs:
    - the HK rain news had 2, the Myanmar wiki 5, the earthquake news 0, the Pope news 0, the school-uniform news 4;
    - the Gaza convoy news had 8: the attack across sentences, 事发 = the attack, 该 组织 → 世界 中央 厨房, and `(这次空袭 :subset-of 第二次空袭)`.
    - Link only these to their referent:
      - pronouns and anaphors (他, 其, 它, 他们, 自己, 当地, 该国, 该 组织, 二人);
      - the main event of the article;
      - at most one or two other links.
    - Do NOT chain:
      - repeated proper names (香港, 深圳, 缅军, 方济各, 梵蒂冈, 以色列, 加沙 …);
      - repeated common nouns (暴雨, 政府, 学生, 学校, 车队, 仓库, 车);
      - repeated events.
  - **Biography: chain the subject person through every sentence**: the name, 他, and the implicit-argument of sentences with no subject.
    - Add only a few other links (the birthplace city, 宣布 通过 = the earlier 通过, 为此 → the previous clause).
    - The 于海 gold did NOT chain the repeated 军乐团, 国歌, 政协, 立法 or 当选 nodes. Both runs did, and those links were wrong.
  - **Heavy linking applies only to long documents built around one non-person referent**: a TV station, a tabloid newspaper, an archway topic, a season summary, a plot summary, a video game, and the Manchester news.
    - There, link every repeated entity, including repeated proper names (the station, its owner company, its sister station, CRTC, 卑诗省, 温哥华 …), and repeated events (申请 … 申请 获批; 改组 … 改组 后).
    - Each later mention may link to the first mention (star) or to the previous mention (chain). The TV-station gold chained s1→s2→s3…
    - A group links its members with `:subset-of`: 两项 交易 ← each 收购; 两台 ← each station; 木乃伊 怀孕 新闻 `:subset-of` the earlier 新闻.
    - Chain the main entity in almost every sentence (该台, 该刊, 周报, 他们, 它, 本季, 这集, 此 游戏, 其, 他).
    - Plot summary: link the characters and their pronouns. Video game: 他们 → `:subset-of 一行人`.
    - Tabloid: chain the newspaper; inside one retold story, link the 消息, 照片, 飞机, 科学家 and the cited newspaper across its sentences.
    - Season summary: chain 本季 (back to the named show), the 设计师 group from sentence to sentence, the 评审 (judges), the host, the teams, the magazine, the sponsor companies and the city 纽约. Do NOT link the repeated generic 优胜者 or 豁免权 of different challenges; they are different referents each week.
  - **Never link a node to itself.** Never link two nodes inside one sentence; use the same variable. Never link name nodes or modifiers, and never link an event to an entity.
  - **A 这/此 that refers back to a clause of the same sentence is that clause's event variable, not `thing`.** 为此 that refers to the previous sentence → `:reason (thing :refer-person 3rd :refer-number singular)`, coreferent with that event.
- **Omitted subjects:**
  - An omitted subject inside a sentence that has the subject elsewhere → re-use that variable.
  - **When a whole sentence has no subject (biography lines like 1990 年 … 任 …, 2004 年 自办 …, 翌年 举办 …) → `:ARG0 (implicit-argument)`**, linked into the coref chain of the person. Both runs left some of these out.
- **Times and dates:**
  - **Clock times go inside a date-entity, on the 24-hour clock.** The gold wrote two forms:
    - `h7m58s9`, `h11m45`, `h23m30`, `h10m00`, `h01m30` (wiki and earlier news);
    - `23h44m`, `00h15m`, `05h30m` (the HK rain news).
    - 当晚 11 : 30 → `(date-entity :time h23m30)`. Drop 当晚 there. Never write `:day (当晚)`.
    - Weekday and time in the same date-entity: `(date-entity :weekday (星期六) :time …)`.
    - 每晚 7 : 30 播放 → `:frequency (rate-entity-91 :ARG2 (date-entity :time h19m30))`.
    - Without a clock time: 当晚 alone → `:temporal (当晚)`; 第二天 早上 → `:temporal (第二天 :temporal (早上))`.
    - 上午/清晨/早上 with a clock time → `:dayperiod`. 七时 许 → `:time (许 :op1 07h00m)`.
  - Decades and centuries: 1980 年代 → `(date-entity :era 1980)`; 20 世纪 30 年代 → `(date-entity :century 20 :decade 30)`.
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
    - Exception, from the tabloid gold: a war period used as a time → `:temporal (date-entity :era (二战))` or `(date-entity :era (二战时期))`.
  - 当地 时间 → `:timezone (时间 :mod (当地))`.
  - 事发 → 事发-01; 事发 时 → `:temporal (事发-01)`. 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 翌年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 从小, 幼年, 事先, 早前, 原本, 现在, 不久, 最后, 同时, 工作日, 周末, 后来, 以往 (以往 各季 → `(各季 :temporal (以往))`).
    - 曾/曾经 → `:temporal (曾)` in the tabloid gold; `:mod (曾)` in earlier golds.
    - 从不 X → `:temporal (从)`, with no `:polarity` in the tabloid gold.
  - Time words with a date or an event:
    - X 后 → `(后 :op1 X)`. The archway gold wrote `:temporal (X-event :mod (后))` (中华民国 建立 后, 国民政府 执政 后). The biography gold wrote "考入 X 之后 ， 才 开始 学习" as `(consecutive (考入-01) (开始-01 … :mod (才)))`.
    - X 前/之前/前夕/以前 → like 后 (在 2004 年 以前 → `:temporal (以前 :op1 date)`). 2004 年 开始 → `:temporal (开始 :op1 date)`.
    - 启播 初期 → `:temporal (初期 :op1 (启-01 :ARG1 (播-01)))`.
    - 截至 date → `(截至 :op1 date)`; 直到 date → `(直到 :op1 date)`.
    - **至 date → `(至 :op1 date)`**: 至 2010 年 7 月 不再 担任 → `(不再-01 … :temporal (至 :op1 date))`. Both runs dropped 至.
    - 自 X 以来 → `(以来 :op1 X)`. 由 X 起 → `:range (起 :op1 X)` occurred once and was dropped once.
    - 到 2022 年 → `(到 :op1 date)`.
  - 随着 X ， Y → Y is the root, with `:temporal (随着 :op1 X)`; never an `and` of X and Y.
  - **在 X 的 同时 ， Y → `(have-temporal-91 :ARG1 Y :ARG2 X)`.**
  - 在 X 时 / X 时 → `:temporal X`, with no 时 node.
    - 在 暴雨 中 → `:temporal (暴雨)`. 过程 中 → `:temporal (中 :op1 (过程))`.
    - 在 X 历史 上 → `:temporal (上 :op1 (历史 …))`.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`. Never write `between` for a clock span.
  - Durations → temporal-quantity. Ages → `:age (temporal-quantity …)`. N 次 on one event → `:frequency N`.
  - Recurrence:
    - N 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`;
    - 每年 → `:frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年)))`;
    - 每天 播放 两次 → `:frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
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
    - 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01 (拍-01 also occurred); 购自 → 购自-01 (ARG1 the goods, ARG2 the source), not 购-01.
    - **成 → 成-01: ARG0 the thing that becomes, ARG1 the result.** 黑白 印刷 也 成 了 该刊 的 特色 → `(成-01 :ARG0 (印刷-01 :manner (黑白)) :ARG1 (特色 …) :mod (也))`.
    - **存在 → 存在-01 (ARG0 the place or holder, ARG1 the theme), not exist-91**: 意识 也 存在 问题 → `(存在-01 :ARG0 (意识 …) :ARG1 (问题) :mod (也))`.
    - **理应 受到 法律 的 保护 → `(理应-00 :ARG0 (受到-01 :ARG1 (保护-01 :ARG0 (法律) :ARG1 X)))`**: keep 受到.
    - **凭借 X → `:reason (凭借-01 :ARG0 person :ARG1 X)`**; never a bare `:reason (and …)`. Both runs dropped 凭借.
    - **表决 通过 X → `(表决-01 :ARG0 会议 :ARG1 (通过-01 :ARG1 X))`**, with 表决 as the head.
    - 获得 以军 批准 的 路线 → `(路线 :ARG0-of (获得-01 :ARG1 (批准-01) :ARG2 以军))`. 按照 X → `:manner (按照-01 :ARG1 X)`.
  - Recorded senses:
    - **表示 (says) → 表示-01** (ARG2 the hearer). This includes 表示 震惊, 表示 无意 … and a news item that 表示 something. Never use 表示-02 for speech: both runs did it on the biography text and again on the tabloid text (该 新闻 表示 …).
    - **认为:**
      - 认为 + a clause → 认为-01, with ARG1 the whole clause (当局 认为 照片 不具 任何 意义 → `(认为-01 :ARG1 (具-01 :polarity - …))`).
      - 认为 X 是 Y and 被 认为 是 Y → 认为-02 (ARG1 X, ARG2 Y).
      - The biography gold also wrote 认为-02 for "于海 认为 ， 国歌 是 …". 普遍 认为 → `:mod (普遍)`.
    - 当 a post (当 总统) → 当-02 (ARG0 the holder, ARG1 the post).
    - 跟进 报导 → `(跟进-02 :ARG0 媒体 :ARG1 (报导-01) :mod (也))`.
    - **通过 a test or exam (体检, 政审) → 通过-03**; 通过 a law → 通过-01. 全部 通过 → `:mod (全部)`.
    - **称其 “ … ” (call him X, describe him as X) → `(称-01 :ARG0 speaker :ARG1 person :ARG2 description)`.** 称-02 is only for claims.
    - 评选 X 为 Y → `(评选-01 :ARG0 elector :ARG1 Y-title :ARG2 X-person)`. 获评 为 / 被 评为 → 评为-01 (ARG1 the person or thing, ARG2 the title). 被 评为 "十大 假 新闻" 之一 → `:ARG2 (thing :ARG1-of (include-91 :ARG2 (新闻 :quant 10 …)))`.
    - 分配 X 做 Y → `(分配-01 :ARG0 老师 :ARG1 (Y-event :ARG0 X) :ARG2 X)`.
    - 提案 (a proposal for X) → `(提案-01 :ARG0 proposer :ARG1 X)`, an event. 提出 … 的 提案 → `(提出-01 :ARG1 (提案-01 …))`.
    - 反映 出来 (bring out, reflect) → 反映-02. 反映-01 is reporting.
    - 接触 (come into contact with) → 接触-00.
    - 有了 掌握 → `(have-91 :ARG0 person :ARG1 (掌握-01 …))` in the biography gold.
    - **有 能力 + verb → `(有-06 :ARG0 person :ARG1 (能力 :ARG1-of (identity-91 :ARG2 verb)))`**; the verb is neutral-affirmative.
    - 见-01 (又 见 X 处于 …): ARG0 the one who sees, ARG1 the clause.
    - 形容 X (为/是) Y → 形容-03 (ARG1 X, ARG2 Y); 形容-01 with ARG2 also occurred. 报导 ， 形容 了 X → `(报导-01 :ARG0-of (形容-01 :ARG1 X))`.
    - Rain and water:
      - 降 暴雨 → `(降-01 :ARG1 (暴雨) :aspect state)`; 下 暴雨 → `(下-05 :ARG0 (暴雨))`;
      - 排洪-01;
      - 浸泡-01: ARG1 the thing soaked, ARG2 the liquid;
      - 水浸 → `(浸-01 :ARG2 (水) :aspect process)`.
    - 提早 N → `(提早-01 :ARG2 N)`. 联络 X 作 准备 → `(联络-01 :ARG2 (准备-02))`.
    - Season-summary text:
      - 穿着 (wear) → 穿-01 (ARG0 the wearer, ARG1 the clothing); not 穿着-00.
      - 分为 两队 → `(分-01 :ARG0 节目组 :ARG1 设计师 :ARG2 (队 :quant 2))`.
      - 被 告知 X: the gold wrote `(告知-01 :ARG1 person-told :ARG2 content)`, the reverse of the PropBank frame.
      - X 作为 Y 的 工作 制服 (serves as) → `(作为-02 :ARG0 X :ARG1 Y)`. 以 X 作为 材料 → `(作为-01 :ARG1 X :ARG2 (材料))`.
      - 刊登 美丽佳人 → `(刊登-01 :ARG0 (magazine …))`. 刊载 在 封面 上 → `(刊载-01 :ARG0 (封面 …) :ARG1 …)`.
      - 指导 顾问 → `(顾问 :ARG0-of (指导-02 :ARG1 (设计师)))`.
      - 争取 头衔 → `(争取-01 :ARG2 (头衔))`.
      - 以 纽约 为 灵感 → `(为-02 :ARG0 (city "纽约") :ARG1 (灵感))`, with the design as its `:purpose`; 为-01 also occurred.
      - 豁免权 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)) :aspect process) :aspect process))`.
      - 剩下 的 五强 设计师 → `(设计师 :mod (五强) :ARG0-of (剩下-01 :aspect state))`. 剩下 的 时间 → `(时间 :mod (剩下))`.
      - 展示 (show the judges) → 展示-01 :ARG1 the thing, with the audience as `:ARG2` (展示-00 also occurred). Never `:recipient`.
    - Tabloid text:
      - X 发行量 → `(量 :quant-of (发行-01 :ARG1 X) :ARG1-of (have-quant-91 :ARG2 1200000 :unit (份)))`, with `达到-01 :ARG0 量` and `跌-01 :ARG0 量`. No numerical-quantity.
      - 刊登 X 在 位置 → `(刊登-01 :ARG1 (位置) :ARG2 X)` (also 刊登-01 :ARG1 (右下角 :part (文)) :ARG2 (照片)).
      - 照片 of a person or place → `(照片 :topic X)`.
      - 把 X 复制 给 Y → `(consecutive (复制-01 :ARG1 X) (给-01 :ARG1 X :ARG2 Y))`.
      - 批评 道 ， … → `(and (批评-01 :ARG0 X) (道-01 :ARG0 X :ARG1 content))`.
      - 靠 X 背书 当选 → `(当选-01 :reason (背书-00 :ARG0 X))`.
      - 坚称 一切 纯属 巧合 → `(纯属-01 :ARG1 (一切) :ARG2 (巧合))`.
      - 据 X 报导 inside a citation → `(据-02 :ARG1 (报导-01 :ARG0 X))`.
      - 双方 握手 的 合成 照片 → `(照片 :ARG1-of (合成-01) :mod (握手-01 :ARG0 (双方)))`.
      - 怀疑 X 的 真实性 → `(真实性 :possessor X)`; keep the noun.
    - Other recorded senses: 致力于-01, 不治身亡-01, 长达-01, 印有-01, 予以-01, 遭到-01, 用于-01, 用作-01, 用以-01, 简称-01, 离-02, 运-02, 运回-01, 作为-02, 移送-01, 卸下-01, 惨死-01, 常用-01, 倡议-01, 考查-00, 自办-01, 参政-01, 空缺-01, 体检-01, 受到-02 (受到 欢迎), 现任-01, 出任-01, 不再-01, 写下-01, 誉为-01, 具-01, 为主-01, 有别-01, 首播-01, 来到-01, 选出-01, 点出-01, 拜访-01, 协助-02, 留-01 (留在 → 留-01 :ARG1 place), 称为-01, 创刊-01, 停刊-01, 综合-01, 拥有-01, 历经-01, 流传-01, 得知-01, 发回-01, 公布-01, 声称-01, 宣称-01, 下令-01, 勾引-01, 引诱-01, 开除-01, 植入-00, 注销-00, 领养-00, 摄-00.
    - TV-station text:
      - 在 牌照 上 加入 条款 → `(加入-02 :ARG0 当局 :ARG1 (条款) :ARG2 (牌照))`; 加入 节目 → 加入-02 too. 加入-01 means joining an organization (加入 梦之队 → 加入-01 :ARG1 team).
      - 限制 X 不能 Y → `(限制-02 :ARG0 … :ARG1 X :ARG2 Y)`.
      - 限于 卑诗省 以内 广播 → `(限于-02 :ARG0 company :ARG1 (以内 :op1 province) :ARG2 (广播-01))`. X 限于 Y → `(限于-01 :ARG0 X :ARG1 Y)`.
      - 由 A 转移 为 B → `(转移-01 :ARG1 (对象) :ARG2 A :ARG3 B)`.
      - 由 X 顶替 Y → `(顶替-01 :ARG1 X :ARG2 Y)`.
      - 转型 为 Y → `(转型-01 :ARG0 the thing changed :end-state Y :source old)`.
      - 斥资 N 收购 X → `(斥资-01 :ARG1 (收购-01 :ARG1 X) :ARG2 (monetary-quantity …))`, with the spending verb as the head.
      - 启播 → `(启-01 :ARG1 (播-01))`; 启-02 :ARG0 the station also occurred.
      - 原 属 X 的 牌照 → `(牌照 :ARG0-of (属-02 :ARG1 X :mod (原)))`. 属 自己 的 节目 → `(节目 :ARG0-of (属-02 :ARG1 owner))`.
      - 改为 + verb → `(改为-01 :ARG2 verb)`. 由 A 改为 B → `(改为-01 :ARG1 A :ARG2 B)`.
      - 计划 因此 告吹 → `(告吹-00 :ARG0 (计划))`, with 计划 a noun.
      - 介乎-01 (ARG0 the thing, ARG1 the range).
      - 发展-05 for 集中 发展.
    - **刻有 (one token) → 刻有-01** (ARG1 the object, ARG2 what is carved). **刻 有 (two tokens) → 刻-01** (ARG0 the inscriber, ARG1 the text, `:place` the object): 石匾 上 刻 有 由 X 题写 的 四字 → `(刻-01 :ARG0 X :ARG1 (四字 :ARG1-of (题写-01 :ARG0 X)) :place (石匾))`.
    - **Predicative 不同 → `(同-01 :polarity -)`**, with the adverb as `:mod`:
      - 均 有 不同 → `(同-00 :polarity - :mod (均))`;
      - 因应 各 地区 而 略有 不同 → `(同-01 :polarity - :mod (略有) :reason (因应-01 :ARG1 (地区 :quant (各))))`;
      - 与 A 不同 ， B … (two compared things) → `(不同-01 :ARG0 (and A B))`;
      - attributive 不同 程度 stays `:mod`.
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
      - 要求 + an action with no person → 要求-01, or 要求-03 (ARG1 the action) as in the tabloid gold (柯林顿 要求 把 照片 复制 给 …).
    - Must:
      - 须-01 / 必须-01 for must (ARG0 the person, ARG1 the action, `:aspect state`).
      - 要 (must) was dropped in the season-summary gold: 设计师 要 为 X 设计 … → `(设计-01 …)` directly.
      - 必须 要 立法 保护 X → `(必须-01 :ARG0 (立法-01 :purpose (保护-01 :ARG1 X)))`.
      - 新闻 表面 上 必须 看起来 有 这么 一回事 → `(必须-01 :ARG0 (新闻) :ARG1 (看-05 :ARG0 (有-04 :ARG1 (事 …)) :manner (表面上)))`.
      - **X 必须 得到 Y 才能 Z → `(Z :condition (Y :ARG1-of (得到-01 :mod (必须))) :mod (才能))`**, with Z the root.
    - 需要-02 :ARG2 verb. 所需 → `(X :ARG1-of (需-01 :ARG0 …))`.
    - 原居 于 X → `(居-02 :ARG1 X :mod (原))`. 来自 X → `(来自-01 :ARG1 X)`. 具有 X 国籍 → `have-91`.
    - Tabloid: 指-02/称-02 for claims; 称-01 for naming.
    - Biography: 满-02 (未满 年龄 要求 → `(满-02 :polarity - :ARG0 (年龄) :ARG1 (要求))`), 了解-02, 评价-02, 呼吁-01 (ARG2 the action), 不再-01 (ARG0 the event that stops).
    - Video game: 看似-01, 所谓-01, 废弃-01; 含税 → include-91.
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 告吹, 考查, 失联, 一心, 建坊, 接触.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01.
  - **Event nouns that have an entry are events:** 政变-01, 服务-01, 空袭, 袭击, 行动, 裁决, 调查, 改革, 声明-01 (as a verb), 哀悼, 庇护, 计划, 提案-01, 倡议-01, 解放-01 (女性 解放 → `(解放-01 :ARG1 (女性))`), 平等-01 (男女 平等 → `(平等-01 :ARG1 (男女))`), 报导-01, 发现-01 (他 的 惊人 发现 → `(thing :ARG1-of (发现-01 :ARG0 他) :ARG0-of (惊人-01))`), 呼唤-01.
    - **设计 meaning "someone's design" is an event with the designer as ARG0**:
      - 展示 其 设计 → `(展示-01 :ARG1 (设计-01 :ARG0 设计师))`;
      - 其 优胜 设计 → `(设计-01 :ARG0 优胜者 :mod (优胜))`;
      - 自己 设计 风格 → `(风格 :manner-of (设计-01 :ARG0 X))`.
      - A counted 6 款 设计 in a 系列 stays the noun `(设计 :quant 6 :unit (款))`.
    - These stayed plain nouns:
      - 人道 援助, 体检, 政审, 评价, 指令, 指引, 证词, 授权, 考究, 关注, 言论, 反攻, 攻势, 变动 (经历 了 几次 变动), 欢迎 (受到 热烈 欢迎), 感慨, 努力, 天赋, 真实性, 活动 (also 活动-01);
      - 通知 (下达 通知; 接获 X 通知 → `(通知 :source X)`), 提醒 (发出 提醒), 决定 (做出 决定), 声明 (新 声明), 发言 (其 发言), 冲突 (爆发 冲突), 命令 (下达 命令);
      - 报道 after 的, 旌表, 保证, 记载, 奖励, 限制 (此 限制 于 1992 年 取消), 广播 in 广播 范围, 挑战 (a challenge of the show), 作品;
      - **申请 as the subject of 获批** (申请 于 2001 年 获批 → `(批-01 :ARG1 (申请))`), and 计划 as the subject of 告吹.
    - **A verb with an entry used as a noun modifier is an event, with its own aspect and modal triple**:
      - 救援 物资 → `(物资 :mod (救援-01 :aspect process))`;
      - 武装 成员 → `(成员 :mod (武装-01 :aspect performance))`;
      - 竞赛 节目 → `(节目 :mod (竞赛-01 :aspect performance))`;
      - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`;
      - 攻击 命令 → `(命令 :mod (攻击-01))`; 国歌 演奏 指挥 → `(指挥 :mod (演奏-01 :ARG1 (国歌)))`;
      - 本地 制作 条款 → `(条款 :mod (制作-01 :place (本地)))`; 自制 新闻 节目 → `(节目 :ARG1-of (自制-01 :ARG0 company))`;
      - 新闻 查证 程序 → `(程序 :ARG0-of (identity-91 :ARG1 (查证-01 :ARG1 (新闻))))`.
      - But 守节 守孝 行为, 建造 程序, 守节 妇女 and usually 收费 电视 (`(电视 :mod (收费))`) stayed word `:mod` nodes (`(行为 :mod (and (守节) (守孝)))`).
    - A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.
  - Light verbs:
    - 进行 + an event noun → the noun is the predicate (并未 … 进行 关怀 → `(关怀-01 :polarity - :mod (并未) …)`; 再度 进行 改革 → `(改革-01 :mod (再度))`; 对 X 进行 秘密 检查 → `(检查-01 :ARG1 X :manner (秘密))`).
    - 做出 决定 → `(决定-01 …)`.
    - In the HK gold, 作 and 作出 stayed verbs: 作 弹性 工作 安排 → `(作-01 :ARG1 (安排-01 …))`; 作出 … 的 行为 → `(作出-01 :ARG1 (行为 …) :affectee X)`.
    - 挑战 以 队制 形式 进行 → `(进行-04 :ARG0 (挑战赛) :manner (形式 :mod (队制)))`.
  - **有 + verb (亦 有 自制 节目) → the verb is the head.** Do not write have-91. The exception is 有了 掌握 (see above).
  - Progressive 正/正在 → no node; `:aspect activity`.
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01, 脱颖而出-01, 大惑不解-01 …). Idioms used as attributes → `:mod` (德艺双馨, 荒诞不经, 龇牙裂嘴). 博君一笑 as a goal → a word node.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01, 放到-01, 考入-01, 贴到-01, 看成-01, 写成-01.
- **开始/继续 + verb → the verb is the head and the aspectual verb hangs under it**: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))`. The TV-station, biography and tabloid golds instead wrote `(继续-01 :ARG1 (限于-02 …))`, `(开始-01 :ARG0 X :ARG1 (播放-01 …))` and `(开始-01 :ARG0 该刊 :ARG1 (加注-00 …))`. Both forms are accepted.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`.
  - 报名 参加 X → `(报名-01 :purpose (参加-01 …))`.
  - 赴 国外 担任 评委 → `(赴-01 :purpose (担任-01 …))`.
  - 有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`.
  - 上报 礼部 奏请 旌表 → `(上报-01 :ARG2 礼部 :purpose (奏请-00 :ARG1 (旌表)))`.
  - 前往 X 汲取 灵感 设计 Y → `(前往-01 :purpose (and (汲取-01) (设计-01)))`.
  - 运用 X 做 Y → `(运用-01 :ARG1 X :purpose Y)`: 运用 一万美元 的 预算 设计 系列; 运用 剩下 的 时间 完成 工作.
  - 有 N 美元 的 预算 和 N 天 的 时间 完成 作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 :ARG1-of (identity-91 :ARG2 duration))) :purpose (完成-01 :aspect performance))`. When each item has its own purpose (预算 购买 其他 布料 和 时间 完成 作品) → two have-91 under `and`, each with its own `:purpose`.
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument` (以 卫星 技术 引入 → `:instrument (技术 :mod (卫星))`; 通过 哈伯 望远镜 摄得 → `:instrument (product "哈伯" "望远镜")`).
    - But 利用 别人 休息 的 时间 练习 X ， 学习 Y → `(利用-01 :ARG1 (时间 :duration-of (休息-01)) :purpose (练习-01) :purpose (学习-01) :mod (也))`: one 利用 with two purposes.
  - 透过 X ， 并 Y (by doing X, Y) → `(Y :purpose-of X)`: 评审们 透过 点出 优缺点 ， 并 选出 冠军 → `(选出-01 :purpose-of (点出-01 …))`.
  - 发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`. 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - 面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`.
  - "X 是 … Y ， 致力 于 Z" → `(and (identity-91 …) (致力于-01 :ARG0 X …))`.
  - A purpose 以 … at the end of the sentence attaches to the main verb: 计划 将 X 售予 Y ， 以 集中 发展 Z → `(计划-01 … :purpose (发展-05 :ARG1 Z :manner (集中)))`, not on 售.
  - **A sentence-initial purpose clause 为/为了 X ， Y → `(have-purpose-91 :ARG1 Y :ARG2 X)`**; the tabloid gold also wrote `(have-reason-91 :ARG1 Y :ARG2 X)` for 为了 讽刺 X ， 他们 也 报导 了 …. A purpose after the verb stays `:purpose`.
  - A noun "used for / tool of" an event: 用于 表扬 … 的 奖励 → `(奖励 :purpose (表扬-01 …))`; 炫耀 地位 的 工具 → `(工具 :instrument-of (炫耀-01 …))`.
- **以 + a language, a signal, a channel or a TV system → `:medium`** (以 普通话 广播, 以 同一 讯号 播放, 以 粤语 … 等 语言 服务, 在 宽带 电视 系统 播放; 中文 媒体 → `(媒体 :medium (中文))`; 网络 媒体 → `:medium (网络)`). Never `:manner` or `:instrument` for these.
  - Choices joined by 、/和 (以 有线 电视 、 宽带 电视 和 卫星 电视 接收) → `or`.
  - 通过 立法 (by means of legislation) → `:medium (立法-01)`.
- **以 X 形式/方式 → `:manner (形式 :mod X)` or `:manner X-event` (以 投票 方式 投选 → `:manner (投票-01 :ARG0 voters)`; 以 大篇幅 刊载 → `:manner (篇幅 :mod (大))`). Never identity-91 for these.** The negated form (不会 以 队制 形式 进行) was `(进行-04 :ARG1-of (have-manner-91 :ARG2 (队制) :polarity -))`.
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站, Lexus GS 汽车, 哈伯 望远镜, 中央 电视台 网站). A company name includes 游戏/集团/有限 公司. A named war or operation → `(war :name "1027" "行动")`. A named election with its year → `(event :name "2000" "年" "总统大选")`.
  - A long committee title with a bracket is one name, brackets included: 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 → `(执委 :ARG3-of (have-org-role-91 :ARG2 (association :name "解放军" "艺术" "系列" "（" "音乐" "专业" "）" "资格" "评审")))`.
  - An abbreviation in brackets goes into the same name: 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`. In the Gaza gold, 简称 UNRWA → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - Quotation marks are not ops.
    - Book-title marks 《 》 are kept as ops in the tabloid newspaper text, in news, in game titles and in TV programme titles (`:op1 "《" :op2 "都市" :op3 "有约" :op4 "》"`). Drop them elsewhere, including biographies (《 国歌法 》 → `(law :name "国歌法")`).
    - The 「 」 of a quoted headline used as an article title are kept: `(publication :name "「" "苏联" "复制" "一万个" "希特勒" "」")`.
  - The middle dot of a person's name as a separate token is kept as an op in this gold (`"希拉里" "·" "克林顿"`); the season-summary gold dropped it (海蒂 · 克隆 → `:op1 "海蒂" :op2 "克隆"`).
  - 以 「 X 」 的 名义 → `:mod (名义 :name (name :op1 (x-word) …))`. Not identity-91 and not a broadcast-program.
  - A brand in 「 」 after its head (香水品牌 「 Surprise 」) → `(company "Surprise" :ARG1-of (identity-91 :ARG2 (品牌 :topic (香水) :possessor owner)))`.
  - A title after a surname is part of the name (三井 镇长, 葛培理 牧师, 克芬德 · 路丁 博士).
  - An organization preceded by its places is one name (中华 人民 共和国 湖南省 衡阳县 文物局, 美国 媒体 公司, 俄罗斯 科学院). But:
    - a country + its army splits: 以色列 国防军 → `(armed-organization :name (name :op1 "国防军") :possessor-of (country "以色列"))`;
    - a region + a TV station splits: 中国 中央 电视台 → `(company "中央" "电视台" :place (country "中国"))`; 台湾 TVBS → `(company "TVBS" :place (country-region "台湾"))`; 中国 新浪网 → `(newspaper "新浪网" :place (country "中国"))`;
    - a building + a group inside it: 美国 参议院 记者团 → `(记者团 :place (building "美国" "参议院"))`.
  - A city + a street splits: 温哥华 市甘比街 → `(road "甘比街" :place (city "温哥华" "市"))`. 列治文 时代坊 → `(building "时代坊" :place (city "列治文"))`.
  - **Places inside places: the smaller place is the parent.** The link to the larger place has three forms in the golds:
    - `:part` (`(各区 :part (city "香港"))`, `(city "代尔拜莱赫" :part (中部 :part (local-region "加沙" "地带")))`);
    - `:part-of` (`(city "列治文" :part-of (local-region "大" "温哥华" "地区" :part-of (province "卑诗省")))`);
    - `:place` (`(city "温哥华" :place (country-region "加西"))`, `(city "日照" :place (province "山东"))`).
    - Never make the larger place the parent. Writing a run of place tokens as one name is also accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`. 林氏 贞孝坊 → `(贞孝坊 :mod (individual-person "林氏"))`.
  - **A named thing that is the subject of the first line (天桥 骄子 第十一季 是 … 节目 ， 在 … 由 美国 首播) carries the later predicates itself**: `(identity-91 :ARG1 (show … :ARG0-of (首播-01 …)) :ARG2 (节目 …))`. Do not hang 首播 under 节目.
- **Entity types:**
  - Languages (普通话, 粤语, 韩语) → language (but 中文 under `:medium` stayed a word node). Companies and TV stations → company. Channels and programs → broadcast-program. Shows, series, episodes, exhibitions (展演) and tours → show. Festivals and summer camps (管乐 节, 夏令营) → festival. Named titles of honour → award.
  - News media, news websites and TV news (凤凰网, 新华网, 环球网, 新唐人 电视) → newspaper (周报 → magazine in one gold, newspaper in the tabloid gold; 美丽佳人 → magazine or publication). Facebook/Twitter → cultural-artifact. 维基百科 → organization. NASA → government-organization. 天文台 → `(organization :name "天文台")`. A team in a show (梦之队) → organization.
  - 联合国 agencies and international NGOs → international-organization. Universities → university (the biography gold wrote school in one list). Societies and 学会 → association or academic-organization. 美术馆 → museum. A shopping mall → building. 白宫 → building.
  - 梵蒂冈 → country. 天主教 → religious-organization. 台湾, 中国 大陆, 加东/加西, 前 苏联 → country-region. 加沙 → local-region. 欧洲 → continent. 地球/火星/月球 → planet. 犹太 → ethnic-group. 艾滋 → disease.
  - Armed forces and army units (解放军 军乐团, 美国 空军, 美军) → military or armed-organization. 纳粹 → political-party. A named earthquake → earthquake. Elections, exams, named operations and named historical movements (文化 大革命) → event.
  - Government bodies (国会, 参议院, 铸币局, 气象署, 港府, 礼部, CRTC, 国务院, 全国 人大 常委会, 官方 in the archway gold) → government-organization. 全国 政协 → political-organization or government-organization. A plain 当局, 政府, 教育局 or 教育部 usually stays a word node.
  - X 籍 (party membership) → `(political-party …)` as a modifier. 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality "澳大利亚"))`.
  - **A country or region that modifies a noun → `:place`**: 美国 超市 小报 → `(小报 :place (country "美国"))`; 法国 科学家, 前 苏联 科学家, 美国 轰炸机, 美国 大兵, 美国 天文学家 → `:place`; 美国 历史 → `(历史 :place (country "美国"))`. Both runs wrote `:mod`. But 美国 的 外交 政策 and 美国 国债 → `:possessor`.
- **Persons, roles, pronouns:**
  - **Write have-org-role-91 in both forms; never have-org-role-92** (run 2 lost every one of these):
    - an office with the title as the parent: `(title :ARG3-of (have-org-role-91 :ARG2 org))`, with no `:aspect` and no modal triple. Examples:
      - 美丽 佳人 杂志 时尚 专栏 总监 → `(总监 :mod (专栏 :mod (时尚)) :ARG3-of (have-org-role-91 :ARG2 (magazine …)))`;
      - 该刊 编辑 → `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`;
      - 驻 英国 大使 → `(大使 :ARG0-of (驻-01 :ARG1 (country "英国")))`;
    - a named person who holds the post: `(individual-person … :ARG1-of (have-org-role-91 :ARG2 (country "美国") :ARG3 (总统 :mod (前))))`. 教宗 → `:ARG3 (教宗)` with no ARG2. 创始人 X → `:ARG1-of (have-org-role-91 :ARG3 (人 :ARG0-of (创始-00)))`.
    - 该台 的 最大 股东 → `(股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod (该))) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最)))`.
    - 其 编辑 → `(编辑 :possessor X)` also occurred.
  - **"他 (也) 是 A 委员 ， B 委员 ， C 主席" → one `(identity-91 :ARG1 person :ARG2 (and (委员 :ARG3-of (have-org-role-91 :ARG2 A)) (委员 :ARG3-of …) (主席 …)))`.** Do not write one have-org-role per post with the person as ARG1.
    - "X 是 A、B 等 大学 的 兼职 教授" → `(identity-91 :ARG1 X :ARG2 (教授 :mod (兼职) :place (大学 :example (and A B (等)))))`.
  - 任/先后 任 A、B、C (a series of posts) → `(任-01 :ARG1 (consecutive A B C) :mod (先后))`, each post with `:ARG3-of` the shared have-org-role-91.
  - Kinship:
    - `have-rel-role-92 :ARG2 Y :ARG3 (妻子)` (章小蕙 之父 → `:ARG3 (父)`);
    - the tabloid gold wrote `have-rel-role-91 :ARG3 (第一夫人 :mod (前) :place (country "美国"))`.
  - Appositions:
    - 姊妹台 → `(identity-91 :ARG2 (姊妹台 :possessor other-station))`;
    - professional apposition → `have-role-91 :ARG3`; other appositions → identity-91 (超级 名模 海蒂·克隆 → `(individual-person … :ARG1-of (identity-91 :ARG2 (名模 :mod (超级))))`; 恐怖 首脑 宾拉登 → identity-91);
    - 守节 寡妇 廖黄氏 → `(person "廖黄氏" :mod (寡妇 :mod (守节)))` also occurred;
    - a biography opening "X ， 山东 日照 人 ， … 指挥家 ， … 指挥 ， …" → a top `and` of one identity-91 per apposition.
  - **"X 的 自制 新闻 节目 《 Y 》" → the named entity is the head**: `(show "晚间" "新闻" :ARG1-of (identity-91 :ARG2 (节目 …)))`, and later mentions refer to the show.
  - X 旗下 的 公司 → `(company :mod (旗下) :possessor X)`. 旗下 的 八卦 小报 《 Y 》 → `(newspaper "《" … "》" :ARG1-of (identity-91 :ARG2 (小报 :mod (旗下) :mod (八卦))))`.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`; `individual-person` with the same attributes also occurred. 他们 → plural. 我们 → 1st plural. 咱/咱们 → `:refer-person incl`.
    - 幼年 的 他 → `(person :mod (幼年) …)`.
    - Non-human 它/此/这/之 → thing, or the clause variable. A pronoun whose referent is in the same sentence is that referent's variable. 其 系列 in a sentence whose owner is not named → `(系列 :mod (其))`.
    - 一个人 (someone, in a story) → `(individual-person :refer-person 3rd :refer-number singular)`.
  - 两人 → `(人 :quant 2)`. X 等 人 → `:example (and X (等))`. "X 之一" → include-91.
  - "遇难者 中 1 人 为 A ， 1 人 来自 B …" → `(include-91 :ARG1 (and (person :quant 1 …) …) :ARG2 (遇难者))`.
  - An indefinite 多少/什么/任何 that is not a question stays a word node. Use `umr-unknown` only in real questions.
  - Agent nouns:
    - Keep these single tokens whole: 工作者, 考生, 网民, 幸存者, 遇难者, 优胜者, 记者, 作者, 科学家.
    - The tabloid gold decomposed role nouns built on a plain action verb (读者, 看守人, 操作者, 观测员; see the tokenization exceptions).
    - Split two-token phrases: 同性恋 者 → `(者 :mod (同性恋))`. 工作 人员 → `(人员 :ARG0-of (工作-01))`. 主要 建议 人 → `(人 :ARG0-of (建议-01 …) :mod (主要))`.
    - 优胜 的 两位 设计师 → `(优胜者 :quant 2 :unit (位))`.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 本集, 每队, 时装周, 坏事, 首款, 邻国, 剧中, 俯视图, 陋习, 省内, 旧址, 视唱练耳.
  - A shared attributive before coordinated nouns is re-entrant on each noun: 各式各样 奇怪 的 新闻 与 专栏 → both 新闻 and 专栏 get `:mod 各式各样` and `:mod 奇怪`.
  - Subject-field modifiers → `:mod` in most golds. The season-summary gold wrote `:topic` for the field of a person or institution: 缝纫 助手 → `(助手 :topic (缝纫))`, 时尚 编辑 → `:topic`, 乒乓 社交 俱乐部 → `(俱乐部 :topic (社交 :mod (乒乓)))`, 毕业 晚会 → `(晚会 :topic (毕业))`, 秋装 系列 → `:topic`, 八卦 小报 → `:topic`/`:mod`, 外交 政策 → `:topic`.
    - Subject matter (庆典 活动, 有关 X 的 记载 → `(记载 :topic X)`) → `:topic`.
    - 历史 of X / 温哥华 的 世界 电视 → `:mod` also occurred.
  - Stative adjectives with an entry are events: 奇怪-01, 严重-01, 大-01, 著名-01, 知名-01, 众多-01, 异常-01, 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01, 有限-01, 朴实-01, 大方-01, 荒唐-01, 荒谬-01, 可笑-01, 庞大-01, 完好-01.
    - Words with no entry as predicates → have-mod-91 (乐谱 版本 不 统一 → `(have-mod-91 :ARG0 (版本 …) :ARG1 (统一) :polarity -)`; 两队 人数 不均 → `(have-mod-91 :ARG0 (人数 …) :ARG2 (不均))`; 报导 都是 真实 的 → `(have-mod-91 :ARG1 (报导-01) :ARG2 (真实) :mod (都))`).
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 有名, 显赫, 富有, 知名 演员, 高级, 怪异, 邪恶, 神秘). The tabloid gold made a few attributives into events (显著 位置 → `(位置 :ARG0-of (显著-01))`, 真实 新闻 → `(新闻 :ARG0-of (真实-01))`, 常见 用语 → `:ARG0-of (常见-01)`, 人造 卫星 → `:ARG0-of (人造-01)`). Both forms are accepted.
    - Adjectives joined by 、 and 甚至 (不尊重 、 亵渎 甚至 侮辱 的 行为) → `or`, with `:mod (甚至)` on the last.
  - **Degree words: write the word as a node.** 非常 看重 → `:degree (非常)`; 极为 普遍 → `(普遍-01 :degree (极为))`; 很 低 → `:mod (很)`; 整整 覆盖 → `:mod (整整)`; 完全 是 虚构 的 → `:mod (完全)`. Do not write `:degree intensifier/downtoner`. Exceptions: 太 不 应该 → `(have-mod-91 :ARG1 (应该 :degree intensifier))`, 流传 甚广 → `:degree intensifier`, 十分 惊人 → `(惊人 :degree intensifier)`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`. 最 早 的 记载 → `(记载 :mod (早 :degree (最)))` also occurred. 太 饿 → `(饿-01 :ARG2-of (have-degree-91 :ARG3 (太)))`. 十大 → `(新闻 :quant 10 :ARG1-of (have-degree-91 :ARG2 (大)))`.
  - 超过/不到 + a quantity:
    - `(超过-01 :ARG1 (temporal-quantity …))`; `:mod (超过)` also occurred;
    - 不到 → `(到-01 :polarity -)`;
    - 不足 一天 的 时间 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`;
    - 至少/总共 N → `:mod (至少)`.
  - 本地 节目 → `(节目 :place (本地))`. 主要 → `:mod (主要)`.
  - 节目 长度 为 一 小时 → `(identity-91 :ARG1 (长度 :duration-of (节目)) :ARG2 (temporal-quantity …) :temporal (工作日))`. The time word goes on the identity-91, not on 长度.
- **Reported speech:**
  - The content is the ARG1 of the reporting verb. 对/向 X 表示 → `:ARG2 X`. 在 会上 表示 → `:place (会上)`, or `(上 :op1 (会))`.
  - X 引用 报导 ， P → `(引用-01 :ARG0 X :ARG1 (报导-01 :ARG1 P))`, with no ARG0 on 报导-01. `(and/consecutive (引用-01 :ARG0 X :ARG1 (implicit-argument)) (报导-01 :ARG0 X :ARG1 P))` also occurred.
  - 媒体 报道 中 引用 的 版本 → `(版本 :ARG1-of (引用-01 :ARG0 (报道-01 :ARG0 (媒体))))`.
  - 看到 … 的 新闻 → `(看到-01 :ARG1 (新闻 :ARG1-of (identity-91 :ARG1 content-event)))`.
  - 写下 感慨 ： “ … ” → `(写下-01 :ARG1 (感慨 :ARG1-of (identity-91 :ARG2 content)))`.
  - 据 X 报告/显示/所言 (with a verb) → that verb is the root (据 X 所言 ， P → `(言-02 :ARG0 X :ARG1 P :aspect state)`).
  - **据/根据 X (的 报道) with no verb → the content is the root**, with `:ARG1-of (have-source-91 :ARG2 X)` or `:source X`. 根据 2013 年 厦门 晚报 的 报道 ， P → `(P … :source (报道 :source (newspaper "厦门" "晚报")))`. Never make 报道-01 the root here; P is full-affirmative.
  - 是否 X → truth-value.
  - Several clauses told together (被 告知 A ， 但 鉴于 B ， C ， 而 D) → one 告知-01 whose content is an `and` of the clauses.
  - 被 指 A ， 后来 还 B → `(指-02 :ARG1 (consecutive A B))`. The content clauses go under the one reporting verb, never `(consecutive (指-02 A) B)`.
- **Discourse connectives:**
  - **因为/由于 X ，所以 Y and 因 X 而 Y**:
    - the archway gold wrote `(have-cause-91 :ARG1 Y :ARG2 X)`;
    - the biography and tabloid golds wrote `(have-reason-91 :ARG1 Y :ARG2 X)` for a person's situation or act explained by his acts or circumstances (因 曾 担任 … 而 知名; 因为 咳嗽 … 而 没能 入选; 因为 旗下 小报 改为 彩色 ， 于是 创立 …).
    - Use have-reason-91 when the cause explains a person's act, status or outcome, and have-cause-91 for physical or historical causation. Never write `:reason` on Y for these; both runs did.
    - A 由于 B 而 C ，所以 D → `(have-cause-91 :ARG1 D :ARG2 (consecutive B C))`.
    - X 是 因为 A 而 衍生 的 产物 → `(identity-91 :ARG1 X :ARG2 (产物) :cause A)`.
    - X 是 Y ， 理应 Z ， 所以 W → `(have-reason-91 :ARG1 W :ARG2 (have-reason-91 :ARG1 Z :ARG2 (and identity identity)))`.
    - A reason-clause, purpose and result all in one sentence (因为 A ， 为 B ， 于是 C) → `(have-reason-91 :ARG1 (have-purpose-91 :ARG1 C :ARG2 B) :ARG2 A)`.
    - **鉴于 X (的 关系) ， Y → `(Y … :ARG1-of (have-reason-91 :ARG2 X))`** in the season-summary gold (鉴于 只有 3 人 晋身 时装周 关系, 鉴于 本季 为 团体 赛季); `:reason X` also occurred once. Drop 关系.
  - A 致使 B → `(have-cause-91 :ARG1 B :ARG2 A)`.
  - 因/因为 X with no 所以 or 而, inside a clause → `(Y :cause X)` or `:reason X` (因为 咳嗽 导致 … → `(exist-91 … :reason (咳嗽-01))`). A clause that ends in 因为 X (开除 了 实习生 ， 因为 她 …) → `(have-reason-91 :ARG1 main :ARG2 X)`.
  - Keep 导致/造成 as the root verb (ARG1 cause, ARG2 result). As a relative: 因 X 而 导致 的 意外 → `(意外 :ARG1-of (导致-01 :ARG0 X))`.
  - 受 X 影响 → `:cause (影响-01 :ARG0 X)`.
  - Consequences listed right after an event → `(event :cause-of (and …))`. Facts followed by 于是 引起 轩然大波 → `(have-reason-91 :ARG1 (引起-01 :ARG1 (轩然大波)) :ARG2 (and facts…))`. 令 X 大惑不解 after an event → `(event :cause-of (大惑不解-01 :ARG0 X))`.
  - **因此 / 有见于 / 见 X → `have-reason-91`**: ARG1 the result clause(s), ARG2 the reason clause(s).
    - A ， 并 B ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 …) :ARG2 (and A B))`. Never write `:reason (thing)` when the cause is in the same sentence.
    - Use `:reason (thing)` only when the cause is in the previous sentence (为此).
  - **but-91: the clause after 但/然而/不过/可是/还是 is `:ARG2`.**
    - **"A ， 不过/但 B" inside one sentence → `(but-91 :ARG1 A :ARG2 B)` as the root.** Never `(and A (but-91 :ARG2 B))`. Run 2 did this again on the tabloid text (s4, s11, s46), and every one was wrong.
    - 虽然 X ，但/不过/可是 Y → `(but-91 :ARG1 X :ARG2 Y)`. 尽管 X ， Y 仍 … → `(but-91 :ARG1 Y :ARG2 X)`. 即使 X ， (还是) Y → `(but-91 :ARG1 X :ARG2 Y)`.
    - When both sides of the 虽然 … 但 contrast each contain an `and` of clauses, put the `and` inside each side.
    - A sentence-initial 不过/但/然而 that contrasts with the previous sentence:
      - `(but-91 :ARG2 whole-sentence)`, with no ARG1;
      - the tabloid gold wrote `(but-91 :ARG1 whole-sentence)`;
      - the season-summary gold dropped 但 and wrote a plain `and`;
      - when the sentence itself has a 虽然 … 但 contrast, use that contrast only (不过 内容 虽然 荒诞不经 ， … 仍然 遵循 … → one but-91 with ARG1 the 虽然 clause).
  - 尽管 X (after the main clause) → `(have-concession-91 :ARG1 main :ARG2 X)` or `:concession X`.
  - **Parallel clauses with 而 / 则 / 而 … 则 → `and`.** This holds even when the clauses describe different things (原属 A 的 牌照 改组 为 X ， 而 原属 B 的 … 则 改组 为 Y; 工作日 … 一 小时 ， 周末 则 为 半小时; 韩语 节目 … ， 越南语 节目 则 …).
    - Do not use `contrast-91` for these; the runs did, the gold did not.
    - The archway gold wrote `and-contrast` for "一般 为 X ， 少数 则 为 Y".
    - A general clause followed by its specifics (两台 随后 亦 进行 改组 ： A ， 而 B) → a flat `and` of the general event and each specific.
    - Drop 则. 却 was kept as `:mod (却)` in the season-summary gold. 而是/而非 → `and-but`. 不仅 A ， (而且/并) B → `(and (A :mod (不仅)) B)`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`.
  - Purpose 为/为了/以/用以 X after the verb → `:purpose` (for a sentence-initial purpose, see the serial verbs).
  - **除了 X 外 ， Y → `(subtract-91 :ARG1 Y :ARG2 X)` as the root.** Not a `:subtraction` role on Y.
  - **例如/如 at the start of a sentence → `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)`.** The archway gold had ARG1 implicit-predicate, coreferent with the previous sentence's event; earlier golds left out ARG1. A ， 如 B 、 C 、 D (inside a sentence) → `(A :example (and B C D))`.
  - Examples and lists:
    - …，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))`, `(whole :example …)` or `(whole :ARG0-of (包括-01 :ARG1 (and A B …)))` (TV-station gold). A sentence-initial "其他 有名 的 X 包括 A 和 B" kept 包括-01 inside have-example-91.
    - X ： A 、 B 、 C (a list after a colon) → `(X :ARG1-of (include-91 :ARG2 (and A B C)))`.
    - X 当中 包含 A 、 B → `(X :ARG0-of (包含-01 :ARG1 (and A B)))`.
    - 其 系列 当中 的 3 款 设计 → `(设计 … :ARG1-of (include-91 :ARG2 (系列 …)))`.
    - X 等 Y → `(Y :example (and X … (等)))`, not include-91. 题材 有 A 、 B … 等 → `(题材 :example (and A B … (等)))`.
    - Inside an identity: 为 “钦旌节孝” 等 → `:ARG2 (have-example-91 :ARG1 subject :ARG2 (钦旌节孝))`.
    - 以 A、B 和 C 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and A B C (等))))`.
  - 此外/另外/同时 at the start of a sentence → usually dropped.
  - **`consecutive`** is for:
    - plot and incident narration;
    - explicit procedures (查访 后 报告 ， 然后 上报);
    - "A ， 结果 B" (梦之队 可 选择 … ， 结果 选择 了 X → `(consecutive (选择-01 …) (选择-01 … :mod (结果)))`; 进行 检查 ， 结果 发现 …);
    - **the life events of a biography** (当选 … ， 从此 进入 政界 ， 并于 2013 年 连任; 自办 学会 ， 并 被 推举 为 主席; 通过 体检 ， 并 … 考入; 考入 … 之后 ， 才 开始 学习; 先后 任 … ， 出任 … ， 至 … 不再 担任; 提出 提案 ， 成为 建议 人). Both runs wrote `and` for these;
    - events of a told story in order (响应 … ， 甚至 怀 了 孩子).
    - Use `and` instead in these cases:
      - in encyclopedia and history text about an institution, a chain of events with 并/再/随后/遂 (申请 … ， 并于 … 获批 ， 再 于 … 启播);
      - the steps of one challenge in a season summary (运用 X 设计 A ， 并 运用 A 设计 B; 为 模特儿 试衣 ， 与 造型师 讨论 …).
  - Between nouns: 和/及/、/与 → `and`; 或 → `or`. A list of alternative places for one recurring act (在 婚丧 、 商业 活动 中 播放) → `or`.
  - "A 和 B 的 Y" with different owners (中央 电视台 和 TVBS 的 新闻节目; 文汇报 与 新浪网 的 报导) → one Y per owner: `(and (Y :possessor A) (Y :possessor B))`, or `(and (报导-01 :ARG0 A) (报导-01 :ARG0 B))`.
- **Adverbs:**
  - Usually drop 并, 则, 就, 便, 终于 (终于 立法 → `:temporal (终于)` occurred). The season-summary gold kept 并 as `:mod (并)` on a few clauses (节目组 并 事先 分为 两队); dropping it is acceptable.
  - **Keep these as `:mod (word)`**: 亦, 也, 遂, 都, 又, 已/已经, 曾, 才, 同样, 甚至, 却, 还, 竟然, 依然, 只/只能/只有/仅, 均, 仍然/仍, 一度, 全面, 全员, 原本, 原, 本人, 其实, 并未, 分别, 重点, 先后, 成功, 连续, 不仅, 险 (险 被 淘汰), 结果, 据传, and the repetition words 重新, 再次, 再度.
    - 只有/只 → `(exist-91 … :mod (只))` (整个 高密 只有 8 个 名额); `(人 :quant 3 :mod (只有))` (只有 3 人); 只有 《 X 》 仍 坚持 … → `(newspaper … :mod (只有))`.
    - 成功 考入 → `(考入-01 :mod (成功))`, not 成功-01.
    - 一直 in a negated clause (一直 未能 启播) → `:mod`.
    - Do not write `:frequency` or `:manner` for 重新/再次/再度 in general (再次 体检 → `:frequency (再次)` occurred in the biography gold).
  - Time words → `:temporal` (最终, 后来, 当时, 随后, 后续, 近期, 事先, 过去, 立刻, 最后, 不久, 同时, 即将, 暂时, 曾/曾经 in the tabloid gold).
  - Manner words → `:manner` (亲自, 亲, 公开, 逐步, 逐渐, 直接, 及时, 适度, 强制, 一并, 一同, 正面, 稳定, 精确, 清楚, 大肆, 轮流, 随意, 顺利, 特意, 秘密, 神秘, 意外, 严格, 充分, 纯粹, 一致, 纷纷).
  - Frequency words (经常, 通常, 每天, 多次, 有时, 重复) → `:frequency` (`:mod` also occurred).
  - 所有/每 → `:quant (所有)` in the season-summary gold (所有 挑战赛, 所有 设计师). 每位 设计师 → `:mod (每位)`. 某些/许多/一些/有些 → `:quant`.
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)` (在 拿破仑 头骨 中/上 → `(中 :op1 (头骨 …))`).
  - With an event noun or an abstract thing, drop the 中/上: 在 牌照 上 加入 → `:ARG2 (牌照)`; 于 听证会 上 → `:place (听证会)`; 在 本次 挑战 中 → `:place (挑战 :mod (本次))`; 在 标题 点出 → `:place (标题)`; 在 新闻 中 出现 → `(中 :op1 (新闻))` also occurred.
  - 牌坊 上 → `:place (牌坊 :direction (上))` also occurred.
  - A sentence-initial 本次 挑战 (topic: in this challenge) → `:place (挑战 :mod (本次))` on the main event (the season-summary gold put it on the designed act or the have-91, not on 须). 本次 挑战 的 材料 → `(材料 :place (挑战 …))`.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A part of a place or object → `(part :part whole)`, e.g. `(港口 :part (北部 :part (加沙)))`, `(右下角 :part (文))`, `(头版 :part newspaper)`.
    - 车队 的 7 名 工作者 → `(工作者 :part (车队))`. 杂志 内页 → `(内页 :part (杂志))`; 杂志 封面 → `(封面 :part (杂志))`.
    - `:part-of` also occurred (纸本/网络版/内容 :part-of the newspaper, 机身 :part-of 飞机). Either direction is accepted for these.
  - X 被 Y 的 位置 → `(位置 :place-of (Y-event …))`.
  - Moving to a place → `:goal`. 从 X 迁至 Y → `(迁至-01 :ARG1 … :ARG2 Y :source X)`. 联同 X 迁至 → `:companion X`. 从 海外 购入 → `:place (海外)`. 联同 X 担任/前往/胜出 → `:companion X`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是 → identity-91 with `:polarity -`.
    - "A 为 B 的 一种 ， 是 C" (two predications on one subject) → identity-91 nested: `(identity-91 :ARG1 (identity-91 :ARG1 A :ARG2 B) :ARG2 C)`; `and` is the fallback. "国歌 是 A 、 是 B" → `(and (identity-91 :ARG1 国歌 :ARG2 A) (identity-91 :ARG1 国歌 :ARG2 B))`.
    - "X 设有 两条 频道 ， 分别 是 A 和 B" → `(频道 :ARG1-of (identity-91 :ARG2 (and A B)))` inside the 设有 clause.
    - "X 是 由 A 设计 的 Y" and "X 是 A 从 Y 得知 的" → the verb is the root.
    - **"其中 最 Adj 的 就是 X" → the adjective is the root**: `(著名-01 :ARG0 X :mod (其中) :ARG2-of (have-degree-91 :ARG3 (最)))`, with no identity-91 and no thing node.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
    - The 机会 to do X → `(机会 :ARG1-of (identity-91 :ARG2 X-event))`.
    - 标语 ： 「 … 」, 警语 ： 「 … 」, 大 标题 为 … → identity-91 with the content as ARG2.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)`. 价值 N 的 X → `(X :ARG0-of (价值-01 :ARG1 money))`.
  - **有/拥有 with an owner → have-91 (`(have-91 :ARG0 军队 :ARG1 (and 盟友 资源))`), never exist-91 or 有-03.** But 拥有 as written → 拥有-01 (该 周报 曾经 拥有 过 一个 节目 → `(拥有-01 … :temporal (曾经) :aspect state)`), and 有 + verb → the verb (see the light verbs).
    - 学员 只有 … 时间 → `(have-91 :ARG0 学员 :ARG1 (时间 …))`.
    - The golds number have-91 inconsistently (ARG0/ARG1 or ARG1/ARG2); keep the specification's ARG1 possessor, ARG2 possessum.
    - 与 X 有 暧昧 关系 → `(有-03 :ARG0 (and A X) :ARG1 (关系 :mod (暧昧)))` in the tabloid gold.
  - exist-91 for:
    - a place with something in it: 台金 地区 内 有 至少 10 座 X; 湖南省 至少 有 1 座; 国歌 中 有 中国 故事 → `(exist-91 :ARG1 (中 :op1 国歌) :ARG2 (故事 …))`; 机身 和 机翼 上 有 标志; 在 … 方面 没有 统一 标准;
    - "A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`.
  - 有 学校/有 学生/有 学者 (some) → `(学校 :quant (有))` or no node, with no have/exist node. 本季 有 16 位 设计师 争取 … → `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :temporal (本季))`.
  - Passives:
    - 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)`. 获 X 批准/发放 → the agent goes on that verb.
    - 遭到 X 的 诅咒 → `(诅咒-01 :ARG0 X :ARG1 person)`, with no 遭到 node in the tabloid gold.
    - 被 X 聘为 Y → `(聘-01 :ARG0 X :ARG1 person :ARG2 Y)`. 由 X 穿着 → `(穿-01 :ARG0 X :ARG1 thing)`. 为 X 所 引用 → `(引用-01 :ARG0 X …)`.
- **Quantities:** `:quant` and `:unit` go on the counted noun. 7 名 工作者 → `(工作者 :quant 7 :unit (名))`; 10 座 牌坊 → `(牌坊 :quant 10 :unit (座))`; 约 100 公吨 粮食 → `(粮食 :quant (约 :op1 100) :unit (公吨))`; 925 万 加元 → `(monetary-quantity :quant 9250000 :unit (加元))`.
  - 约 N → `(约 :op1 N)`; N 以上 → `(以上 :op1 N)`; 三到 四个 → `(or :op1 3 :op2 4)`.
  - Distances → distance-quantity. Earthquake magnitudes → seismic-quantity. Percentages → percentage-entity. Temperatures → temperature-quantity.
  - 部分/许多/所有/各/大部分/一些 → `:mod` or `:quant` (小 部分 → `:quant (部分 :mod (小))`).
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)`. 以 《 T 》 为题 评价 X → `(评价-02 :ARG1 X :instrument (题 :ARG0-of (为-01 :ARG1 T-content)))`. 以 博君一笑 为 目的 → `(identity-91 :ARG1 (目的 :purpose-of event) :ARG2 (博君一笑))`.
  - 让/使/令 + person + verb → `(让-02/令-01 :ARG0 :ARG1 person :ARG2 verb)`. 让 他 再次 体检 的 通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 …)))`.
  - Negation 不/未/没/无需 → `:polarity -`.
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`. 身亡-01 / 不治身亡-01 / 惨死-01 take `:ARG0`.
- **Demonstratives and possession:**
  - 此/这/该/这种/这场/这次/本次 X → `(X :mod (word))`. With a classifier, split it: 这座 牌坊 → `(牌坊 :mod (这) :unit (座))`; 这张 照 → `(照 :mod (这) :unit (张))`; 这架 飞机 → `(飞机 :mod (这) :unit (架))`. 这些 现象 → `:mod`/`:quant (这些)`.
  - X 的 Y → `(Y :possessor-of X)`. This inverted form is in four golds. `(Y :possessor X)` occurred in older golds, throughout the TV-station gold, in the biography gold (他 的 努力, 我们 的 国歌), in the season-summary gold (其 系列) and in the tabloid gold (其 内容, 看守人 的 孩子).
  - Members → `:part`. Body parts → `:part-of` or `:part` (头骨 :part 拿破仑; 脸庞 :part 撒旦魔; 遗骸 :part-of 拿破仑).
  - A station's channels → `(频道 :part-of station)` or `:possessor`.
  - A team and its members: 梦之队 的 设计师 → `(设计师 :part (organization "梦之队"))`; 保持真我队 的 两名 队员 → `(队员 … :part-of (organization …))`; 两队 人数 → `(人数 :part (队 :quant 2))`.
- **Aspect:** never use `achievement`.
  - A single completed event, including a purpose or a historical event (表扬, 兴建, 执政 in history, 设 总部/分部 when founded) → `performance`.
    - **Biography, season summary and tabloid stories: almost every event is `performance`.** This covers:
      - purposes (招生, 参加, 推广, 普及, 体检, 完成 作品, 购买 布料, 汲取 灵感, 找寻 灵感, 讽刺);
      - the act required by 须 (设计 a garment);
      - the examples in a list of misdeeds (改变, 嬉笑, 打闹, 播放, 演唱, 使用);
      - posts and tasks done once: 担任 评委 and 担任 评审 in one season, 带队, 演出, 举办 讲座, 学习 音乐 in childhood, 加入 a team, 竞赛 节目, 有关 时装 设计 → 设计-01 performance, 晋身 时装周, 协助 完成, 指导;
      - single acts of a told story: 引用, 报导, 拍, 公布, 引起, 刊登.
    - Both runs wrote `process`, `activity` or `habitual` for these; avoid those three unless the text marks repetition explicitly (连续 十年 都 提出 → habitual or performance). 立法-01 → process.
    - Exceptions in the season-summary gold: 淘汰-01 and 豁免-01 inside 豁免权 → `process`; 宣传-01, 拍摄-01, 出席-01 under 用作 → `process`.
  - Ongoing → `activity`.
  - States → `state`. This covers:
    - identity, have-91/exist-91, 须-01, 必须-01, 认为, 见, 言 (据 X 所言), 坚持 (a stance), 拥有;
    - holding a post (任, 现任, 出任, 担任 a post, 不再, 连任), and a finished stop described as a property (已经 停止 发行 → 停止-01 state);
    - 知名, 掌控 (a procedure), 用作, 包含, 价值, 剩下;
    - scene descriptions with 着/著, 降 暴雨, 维持, 被 困, 限于, and statements of results.
  - Customary acts, policies, rules and regular broadcasting or publishing (播放 节目, 广播, 回放, 轮流 担任, 发行, 报导 as the paper's habit, 加注 警语) → `habitual`.
  - Attempts and plans (计划), self-study (自学), joining a team (参加 宣传队) → `endeavor`. Unfinished movement (追 侏儒, 跑) → `endeavor`. The 让 under 呼吁 → endeavor.
  - 水浸, 倾泻, 增加, and the planned content of 计划 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`. An era word node does not need one.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :overlap X)` or `(date :contained X)`.
  - Generic or permanent states → `(present-reference :overlap X)` or `(document-creation-time :overlap X)`. States still true now → `(document-creation-time :overlap X)` (天桥 骄子 第十一季 是 … 节目 → `(document-creation-time :overlap identity-91)`). 目前 … 已经 停刊 → `(document-creation-time :depends-on 停刊-01)`.
  - **Encyclopedia and history text: give almost every event its own triple with document-creation-time** (`:before` for past events, `:overlap` for present states). Add only a few intra-sentence links (X 后 Y, a purpose). Do not chain every event of the sentence with `:overlap`; the runs did, the gold did not.
    - A sentence with no date may be linked to the main event of the previous sentence (`(s14 计划 :overlap s15 计划)`).
  - Biography: a dated event gets only `(date :overlap event)`; the other clauses link to the main clause of their sentence; undated sentences get `(document-creation-time :before main)`.
  - News: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it.
  - Plot summaries, season summaries, tabloid stories and incident narration: anchor each sentence's main event with `(document-creation-time :before main)` and link the other events of the sentence to it. A prize won at the end of a challenge comes after the work (`(have-91 :after 获得-01)`). In a citation, the cited report is earlier: `(引用-01 :before 报导-01)`, `(报导-01 :before content)`.
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`;
    - a `:temporal` event → `(X :contained main)`;
    - a purpose → `(main :overlap sub)`, or `(main :after sub)`;
    - reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 10. The current notes already hold what you wrote from the earlier parts.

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
(s1i / identity-91
    :ARG1 (s1e / show
        :name (s1n1 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
    :ARG2 (s1j / 集
        :ord (s1o / ordinal-entity :value 5)
        :part-of (s1x / 系列
            :ord (s1o2 / ordinal-entity :value 3)
            :part-of (s1s / show
                :name (s1n2 / name :op1 "异世" :op2 "奇人")
                :ARG1-of (s1i2 / identity-91
                    :ARG2 (s1d / 电视剧
                        :topic (s1k / 科幻)
                        :place (s1c / country :name (s1n3 / name :op1 "英国")))
                    :aspect state)))
        :ARG1-of (s1b / 播放-01
            :temporal (s1t / date-entity :year 2007 :month 4 :day 28)
            :place (s1f / company :name (s1n4 / name :op1 "BBC" :op2 "One"))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-91
    :ARG1 (s2r / 人
        :ARG0-of (s2c / 出演-00
            :ARG1 (s2g / individual-person
                :name (s2n / name :op1 "格拉斯")
                :ARG1-of (s2i / identity-91
                    :ARG2 (s2p / 人
                        :mod (s2e / ethnic-group :name (s2n2 / name :op1 "戴" :op2 "立克")))
                    :aspect state))
            :aspect performance))
    :ARG2 (s2z / 戏份
        :ARG0-of (s2zz / 重-02 :degree intensifier :aspect state))
    :topic (s2f / 方面 :mod (s2y / 演员))
    :subtraction (s2a / and
        :op1 (s2x1 / 饰演-01
            :ARG0 (s2d / individual-person :name (s2n3 / name :op1 "戴维" :op2 "·" :op3 "田纳特"))
            :ARG1 (s2b / individual-person :name (s2n4 / name :op1 "博士"))
            :aspect state)
        :op2 (s2x2 / 扮演-01
            :ARG0 (s2m / individual-person :name (s2n5 / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
            :ARG1 (s2j / individual-person :name (s2n6 / name :op1 "马莎" :op2 "·" :op3 "琼斯"))
            :aspect state))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3j / 继承-01
        :ARG0 (s3e / 集 :mod (s3z / 这))
        :ARG1 (s3s / show :name (s3n / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3k / 讲述-01
        :ARG0 s3e
        :ARG1 (s3b / and
            :op1 (s3t / 试图-01
                :ARG0 (s3d / ethnic-group :name (s3n2 / name :op1 "戴" :op2 "立克"))
                :ARG1 (s3g / 改造-01
                    :ARG0 s3d
                    :ARG1 (s3h / 人类 :quant (s3q / 所有))
                    :ARG2 (s3tt / 同类 :possessor s3d)
                    :medium (s3u / building :name (s3n3 / name :op1 "帝国大厦"))
                    :aspect process)
                :aspect endeavor)
            :op2 (s3w / 阻止-02
                :ARG0 (s3r / 众人)
                :ARG1 (s3y / 阴谋 :possessor s3d)
                :manner (s3c / 合作-01
                    :ARG0 (s3x / and
                        :op1 (s3p1 / individual-person :name (s3n4 / name :op1 "博士"))
                        :op2 (s3p2 / individual-person :name (s3n5 / name :op1 "琼斯")))
                    :aspect activity)
                :ARG0-of (s3v / 成功-01 :aspect state)
                :aspect performance))
        :aspect performance))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 吸引-02
        :ARG0 (s4e / 集 :mod (s4z / 这))
        :ARG1 (s4r / 人 :quant 6970000)
        :ARG2 (s4s / 收看-01 :ARG0 s4r :aspect activity)
        :temporal (s4t / 最终)
        :mod (s4g / 共)
        :aspect performance)
    :op2 (s4w / 为主-01
        :ARG0 (s4p / 评价)
        :ARG1 (s4b / 不过不失)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5x / 提到-01
    :ARG0 (s5e / 上集)
    :ARG1 (s5d / 到-01
        :ARG0 (s5a / and
            :op1 (s5b / individual-person :name (s5n1 / name :op1 "博士"))
            :op2 (s5c / individual-person :name (s5n2 / name :op1 "琼斯")))
        :ARG1 (s5y / city
            :name (s5n3 / name :op1 "纽约")
            :temporal (s5t / date-entity :year 1930))
        :purpose (s5j / 见证-01
            :ARG0 s5a
            :ARG1 (s5l / 落成-01
                :ARG1 (s5u / building :name (s5n4 / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect process)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6b / but-91
    :ARG2 (s6c / 出现-01
        :ARG1 (s6m / 失踪人口 :quant (s6q / 大量))
        :place (s6p / park :name (s6n / name :op1 "中央公园"))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7f / 发现-01
    :ARG0 (s7b / individual-person :name (s7n / name :op1 "博士"))
    :ARG1 (s7a / and
        :op1 (s7y / 余下-01
            :ARG0 (s7d / ethnic-group :name (s7n2 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s7r / 人
                :quant 4
                :ARG1-of (s7i / identity-91
                    :ARG2 (s7t / person :refer-person 3rd :refer-number plural)
                    :aspect state))
            :temporal (s7h / 后仅
                :op1 (s7s / show :name (s7n3 / name :op1 "背水一战")))
            :aspect performance)
        :op2 (s7e / 逃亡-01
            :ARG0 s7r
            :ARG1 (s7k / 时代 :mod (s7z / 这))
            :aspect performance))
    :temporal (s7c / 后 :op1 (s7q / 查明-01 :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8c / consecutive
    :op1 (s8a / 掳走-01
        :ARG0 (s8t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s8h / 人类)
        :purpose (s8w / 壮大-01
            :ARG0 s8t
            :ARG1 (s8s / 势力 :possessor s8t)
            :aspect process)
        :aspect performance)
    :op2 (s8b / 合成-01
        :ARG0 s8t
        :ARG1 (s8r / 人
            :ARG0-of (s8j / 具-01 :ARG1 (s8z / 智慧) :aspect state))
        :result (s8g / 人
            :mod (s8d / ethnic-group :name (s8n / name :op1 "戴" :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9a / 改造-01
        :ARG0 (s9t / person :refer-person 3rd :refer-number plural)
        :ARG1 (s9g / individual-person
            :name (s9n / name :op1 "格拉斯")
            :ARG1-of (s9i / identity-91
                :ARG2 (s9h / 人类
                    :ord (s9o / ordinal-entity :value 1 :unit (s9u / 名)))
                :aspect state)
            :ARG1-of (s9i2 / identity-91 :ARG2 (s9f / 富商) :aspect state))
        :ARG2 (s9p / 人
            :mod (s9d / ethnic-group :name (s9n2 / name :op1 "戴" :op2 "立克")))
        :ARG0-of (s9s / 成功-01 :aspect state)
        :aspect performance)
    :op2 (s9b / 推举-01
        :ARG0 s9t
        :ARG1 s9g
        :ARG2 (s9l / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10c / 称-02
    :ARG0 (s10g / individual-person :name (s10n / name :op1 "格拉斯"))
    :ARG1 (s10a / and
        :op1 (s10f / 感觉-01
            :ARG0 s10g
            :ARG1 (s10x / 体验
                :mod (s10m / 前所未有)
                :ARG1-of (s10i / identity-91 :ARG2 (s10e / 感情) :aspect state))
            :temporal (s10h / 后
                :op1 (s10d / 当上-01
                    :ARG0 s10g
                    :ARG1 (s10p / 人
                        :mod (s10k / ethnic-group :name (s10n2 / name :op1 "戴" :op2 "立克")))
                    :aspect performance))
            :aspect performance)
        :op2 (s10r / 认为-02
            :ARG0 s10g
            :ARG1 (s10q / have-condition-91
                :ARG1 (s10y / 拥有-01 :ARG0 s10k :ARG1 (s10e2 / 感情) :aspect state)
                :ARG2 (s10z / 进步-01 :ARG0 s10k :mod (s10w / 真正) :aspect process))
            :aspect state)
        :op3 (s10t / 提倡-01
            :ARG0 s10g
            :ARG1 (s10v / 合为-01
                :ARG1 (s10u / and :op1 (s10h2 / 人类) :op2 s10k)
                :ARG2 1
                :aspect process)
            :manner (s10j / 极力)
            :aspect performance))
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11d / 打算-01
    :ARG0 (s11g / person :refer-person 3rd :refer-number singular)
    :ARG1 (s11h / 合成-01
        :ARG0 s11g
        :ARG1 (s11r / 人
            :example (s11a / and
                :op1 (s11j / individual-person :name (s11n / name :op1 "琼斯"))
                :op2 (s11e / 等)))
        :result (s11p / 人
            :mod (s11k / ethnic-group :name (s11n2 / name :op1 "戴" :op2 "立克")))
        :aspect process)
    :reason (s11t / thing)
    :aspect endeavor)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12t / 同意-02
        :ARG0 (s12b / individual-person :name (s12n / name :op1 "博士"))
        :polarity -
        :aspect performance)
    :op2 (s12x / 协助-02
        :ARG0 s12b
        :ARG1 (s12r / 众人)
        :ARG2 (s12e / 逃走-01 :ARG0 s12r :aspect process)
        :aspect endeavor))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13h / 回到-01
        :ARG0 (s13p / and
            :op1 (s13b / individual-person :name (s13n / name :op1 "博士"))
            :op2 (s13j / individual-person :name (s13n2 / name :op1 "琼斯")))
        :ARG1 (s13v / city-district :name (s13n3 / name :op1 "胡佛" :op2 "村"))
        :aspect performance)
    :op2 (s13g / 告诉-01
        :ARG0 s13p
        :ARG2 (s13s / individual-person :name (s13n4 / name :op1 "所罗门"))
        :ARG1 (s13f / 发动-01
            :ARG0 (s13d / ethnic-group :name (s13n5 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s13r / 袭击-01 :quant 1 :unit (s13o / 场))
            :aspect process)
        :aspect performance)
    :op3 (s13u / but-91
        :ARG2 (s13k / 认为-02
            :ARG0 s13s
            :ARG1 (s13c / 化解-01
                :ARG1 (s13w / 危机 :mod (s13z / 这场))
                :manner (s13m / 谈判-01 :aspect process)
                :aspect process)
            :aspect state)))

# ::snt 14
# sentence level graph:
(s14c / contrast-91
    :ARG1 (s14k / 杀害-01
        :ARG0 (s14d / ethnic-group :name (s14n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14h / person :refer-person 3rd :refer-number singular)
        :manner (s14b / 不料)
        :aspect performance)
    :ARG2 (s14t / 带到-01
        :ARG0 (s14e / ethnic-group
            :name (s14n2 / name :op1 "戴" :op2 "立克")
            :quant (s14q / 一众))
        :ARG1 (s14p / individual-person :name (s14n3 / name :op1 "博士"))
        :ARG2 (s14s / 实验室
            :quant 1
            :unit (s14u / 个)
            :place (s14w / building :name (s14n4 / name :op1 "帝国大厦")))
        :manner (s14z / 指令
            :possessor (s14g / individual-person :name (s14n5 / name :op1 "格拉斯")))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15c / 继续-01
        :ARG0 (s15g / individual-person :name (s15n / name :op1 "格拉斯"))
        :ARG1 (s15y / 游说-01
            :ARG0 s15g
            :ARG1 (s15b / individual-person :name (s15n2 / name :op1 "博士"))
            :ARG2 (s15p / 计划-01
                :ARG1 (s15h / 合成-01 :aspect process)
                :aspect process)
            :aspect activity)
        :aspect endeavor)
    :op2 (s15q / 退而求其次-01 :ARG0 s15g :aspect performance)
    :op3 (s15z / 指-02
        :ARG0 s15g
        :ARG1 (s15e / and
            :op1 (s15d / 到-01
                :ARG0 (s15t / person :refer-person 3rd :refer-number plural)
                :companion (s15k / 人
                    :mod (s15m / ethnic-group :name (s15n3 / name :op1 "戴" :op2 "立克")))
                :ARG1 (s15s / 星球 :mod (s15x / 新))
                :purpose (s15r / 重过-01 :ARG0 s15t :ARG1 (s15w / 新生) :aspect process)
                :aspect process)
            :op2 (s15u / 改掉-00
                :ARG0 s15t
                :ARG1 (s15v / 惯性 :mod (s15i / 入侵) :mod (s15j / 杀戮))
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16t / 同意-02
        :ARG0 (s16b / individual-person :name (s16n / name :op1 "博士"))
        :aspect performance)
    :op2 (s16x / 协助-02
        :ARG0 s16b
        :ARG1 (s16g / individual-person :name (s16n2 / name :op1 "格拉斯"))
        :ARG2 (s16z / 注入-01
            :ARG0 s16g
            :ARG1 (s16d / dna
                :possessor (s16k / ethnic-group :name (s16n3 / name :op1 "戴" :op2 "立克")))
            :ARG2 (s16r / 人
                :mod (s16p / planet :name (s16n4 / name :op1 "地球"))
                :ARG1-of (s16s / 死-01 :aspect state))
            :cause-of (s16c / 成为-01
                :ARG1 s16r
                :ARG2 (s16q / 人 :mod s16k)
                :aspect performance)
            :aspect process)
        :aspect endeavor))

# ::snt 17
# sentence level graph:
(s17e / 解释-01
    :ARG0 (s17g / individual-person :name (s17n / name :op1 "格拉斯"))
    :ARG1 (s17h / have-reason-91
        :ARG1 (s17a / and
            :op1 (s17b / 建立-01
                :ARG0 (s17t / person :refer-person 3rd :refer-number plural)
                :ARG1 (s17d / building :name (s17n2 / name :op1 "帝国大厦"))
                :place (s17y / city :name (s17n3 / name :op1 "纽约市"))
                :manner (s17s / 身份 :possessor (s17o / 业主))
                :aspect performance)
            :op2 (s17c / 安装-01
                :ARG0 s17t
                :ARG1 (s17r / 接收器
                    :mod (s17m / 特别)
                    :quant 1
                    :unit (s17u / 个))
                :place (s17k / 天台)
                :purpose (s17v / 变成-01
                    :ARG1 (s17p / 人类 :mod (s17z / 这些))
                    :ARG2 (s17q / 人
                        :mod (s17w / ethnic-group :name (s17n4 / name :op1 "戴" :op2 "立克")))
                    :temporal (s17f / 活跃-01
                        :ARG0 (s17y2 / 耀斑
                            :ARG1-of (s17h2 / have-degree-91 :ARG3 (s17ma / 最) :aspect state))
                        :temporal (s17x / 后
                            :op1 (s17j / temporal-quantity
                                :quant (s17l / 十多)
                                :unit (s17i / 分钟)))
                        :aspect state)
                    :aspect process)
                :aspect performance))
        :ARG2 (s17n5 / 需要-01
            :ARG0 (s17gen / 工程
                :mod (s17ji / 基因)
                :mod (s17zh / 这))
            :ARG1 (s17ne / 能源 :quant (s17da / 大量))
            :aspect state))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18c / 完成-01
        :ARG1 (s18g / 工程 :mod (s18j / 基因))
        :temporal (s18t / 时 :mod (s18z / 这))
        :aspect performance)
    :op2 (s18w / 等待-01
        :ARG0 (s18r / 众人)
        :ARG1 (s18l / 来临-01 :ARG0 (s18y / 耀斑) :aspect process)
        :aspect activity)
    :op3 (s18f / 发现-01
        :ARG0 (s18p / individual-person :name (s18n / name :op1 "格拉斯"))
        :ARG1 (s18e / 出现异常-01 :ARG1 (s18k / 基因) :aspect performance)
        :manner (s18h / 忽然)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19i / implicit-predicate)
    :ARG2 (s19a / and
        :op1 (s19c / 怀疑-01
            :ARG0 (s19r / 其余
                :part (s19d / ethnic-group :name (s19n / name :op1 "戴" :op2 "立克")))
            :ARG1 (s19g / individual-person :name (s19n2 / name :op1 "格拉斯"))
            :aspect state)
        :op2 (s19b / 认为-02
            :ARG0 s19r
            :ARG1 (s19e / and
                :op1 (s19m / have-mod-91
                    :ARG1 (s19t / 态度 :possessor s19g)
                    :ARG2 (s19s / 软 :mod (s19p / 偏))
                    :aspect state)
                :op2 (s19k / 格格不入-01
                    :ARG1 s19t
                    :ARG2 (s19w / 作风
                        :possessor (s19x / ethnic-group :name (s19n3 / name :op1 "戴" :op2 "立克"))
                        :temporal (s19o / 过去))
                    :aspect state))
            :aspect state)
        :op3 (s19z / 动-01
            :ARG0 s19r
            :ARG1 (s19y / 手脚)
            :place (s19q / 工程)
            :cause-of (s19u / 变成-01
                :ARG1 (s19v / 人类)
                :ARG2 s19d
                :manner (s19f / 直接)
                :aspect process)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20x / 制伏-00
    :ARG0 (s20t / person :refer-person 3rd :refer-number plural)
    :ARG1 (s20g / individual-person :name (s20n / name :op1 "格拉斯"))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21c / contrast-91
    :ARG2 (s21k / consecutive
        :op1 (s21m / 明白-01
            :ARG0 (s21j / individual-person :name (s21n / name :op1 "琼斯"))
            :ARG1 (s21z / 指示-02
                :ARG0 (s21b / individual-person :name (s21n2 / name :op1 "博士"))
                :ARG2 s21j
                :place (s21v / city-district :name (s21n3 / name :op1 "胡佛" :op2 "村"))
                :temporal (s21c2 / 此前)
                :aspect performance)
            :temporal (s21e / 终于)
            :aspect performance)
        :op2 (s21l / 拉走-01
            :ARG0 s21j
            :companion (s21t / individual-person :name (s21n4 / name :op1 "塔罗" :op2 "拉"))
            :goal (s21d / 天台
                :place (s21u / building :name (s21n5 / name :op1 "帝国大厦")))
            :aspect performance)))

# ::snt 22
# sentence level graph:
(s22a / and
    :op1 (s22g / 赶到-01
        :ARG0 (s22b / individual-person :name (s22n / name :op1 "博士"))
        :ARG1 (s22t / 天台)
        :temporal (s22s / 时 :mod (s22z / 这))
        :aspect performance)
    :op2 (s22h / 试图-01
        :ARG0 s22b
        :ARG1 (s22c / 拆走-01
            :ARG0 s22b
            :ARG1 (s22j / 接收器 :mod (s22k / 那))
            :aspect process)
        :aspect endeavor)
    :op3 (s22d / 击-01
        :ARG0 (s22e / 闪电)
        :ARG1 s22b
        :result (s22f / 昏倒-01 :ARG0 s22b :aspect performance)
        :substitute (s22m / 成功-01 :ARG0 s22b :polarity - :aspect state)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23c / consecutive
    :op1 (s23p / 派出-01
        :ARG0 (s23d / ethnic-group :name (s23n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s23z / 猪奴隶)
        :ARG2 (s23t / 试图-01
            :ARG0 s23z
            :ARG1 (s23k / 杀掉-01
                :ARG0 s23z
                :ARG1 (s23b / individual-person :name (s23n2 / name :op1 "博士"))
                :aspect process)
            :aspect endeavor)
        :temporal (s23s / 此时)
        :aspect performance)
    :op2 (s23x / 幸免于难-01
        :ARG1 s23b
        :manner (s23r / 相救-00
            :ARG0 (s23j / individual-person :name (s23n3 / name :op1 "琼斯"))
            :ARG1 s23b
            :aspect performance)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24c / consecutive
    :op1 (s24x / 醒来-01
        :ARG0 (s24b / individual-person :name (s24n / name :op1 "博士"))
        :temporal (s24h / 后 :op1 (s24b2 / 不久))
        :aspect performance)
    :op2 (s24y / 意识-01
        :ARG0 s24b
        :ARG1 (s24g / 改造-01
            :ARG1 (s24r / 人们)
            :ARG2 (s24d / ethnic-group :name (s24n2 / name :op1 "戴" :op2 "立克"))
            :aspect performance)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25h / have-reason-91
    :ARG1 (s25x / 诱使-00
        :ARG0 (s25b / individual-person :name (s25n / name :op1 "博士"))
        :ARG1 (s25d / ethnic-group :name (s25n2 / name :op1 "戴" :op2 "立克"))
        :ARG2 (s25l / 来到-01
            :ARG0 s25d
            :ARG1 (s25j / 剧院
                :place-of (s25w / 工作-01
                    :ARG0 (s25t / individual-person :name (s25n3 / name :op1 "塔罗" :op2 "拉"))
                    :aspect state))
            :aspect process)
        :aspect endeavor)
    :ARG2 (s25s / 深信-01
        :ARG0 s25b
        :ARG1 (s25g / 改造-01
            :ARG0 s25d
            :ARG1 (s25r / 人类 :quant (s25q / 更多))
            :aspect process)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26t / 试图-01
        :ARG0 (s26d / ethnic-group :name (s26n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s26k / 杀死-01
            :ARG0 s26d
            :ARG1 (s26b / individual-person :name (s26n2 / name :op1 "博士"))
            :aspect process)
        :temporal (s26h / 后
            :op1 (s26f / 发现-01
                :ARG0 s26d
                :ARG1 (s26z / 踪影 :possessor s26b)
                :aspect performance))
        :aspect endeavor)
    :op2 (s26j / 救-01
        :ARG0 (s26g / individual-person :name (s26n3 / name :op1 "格拉斯"))
        :ARG1 s26b
        :manner (s26m / 舍身取命-00 :ARG0 s26g :aspect performance)
        :frequency (s26r / rate-entity-91 :ARG1 1)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / and
    :op1 (s27c / 让-02
        :ARG0 (s27d / ethnic-group :name (s27n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s27e / ethnic-group
            :name (s27n2 / name :op1 "戴" :op2 "立克")
            :ARG1-of (s27g / 改造-01 :aspect performance))
        :ARG2 (s27h / 攻击-01
            :ARG0 s27e
            :ARG1 (s27b / individual-person :name (s27n3 / name :op1 "博士"))
            :aspect process)
        :aspect state)
    :op2 (s27u / but-91
        :ARG2 (s27x / 服从-01
            :ARG0 s27e
            :ARG1 (s27z / 指令)
            :polarity -
            :substitute (s27k / 开火-01
                :ARG0 s27e
                :ARG2 s27d
                :aspect performance)
            :aspect performance)))

# ::snt 28
# sentence level graph:
(s28h / have-reason-91
    :ARG1 (s28i / implicit-predicate)
    :ARG2 (s28j / 加入-01
        :ARG0 (s28b / individual-person :name (s28n / name :op1 "博士"))
        :ARG1 (s28g / 基因
            :possessor (s28l / 领主 :mod (s28m / 时间)))
        :manner (s28o / 悄悄地)
        :temporal (s28t / 协助-02
            :ARG0 s28b
            :ARG1 (s28r / individual-person :name (s28n2 / name :op1 "格拉斯"))
            :ARG2 (s28k / 进入-01
                :ARG0 s28r
                :ARG1 (s28z / 工程 :mod (s28y / 基因))
                :aspect process)
            :aspect activity)
        :cause-of (s28q / have-91
            :ARG1 (s28d / ethnic-group
                :name (s28n3 / name :op1 "戴" :op2 "立克")
                :ARG1-of (s28c / 改造-01 :aspect performance))
            :ARG2 (s28w / 意识 :mod (s28x / 反抗))
            :aspect state)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29c / consecutive
    :op1 (s29a / 不敌-01
        :ARG0 (s29d / ethnic-group :name (s29n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s29r / 袭击-01
            :instrument (s29h / 火力 :mod (s29q / 强劲))
            :aspect performance)
        :aspect performance)
    :op2 (s29b / 全军覆没-01
        :ARG1 s29d
        :mod (s29j / 几乎)
        :aspect performance)
    :op3 (s29e / 决定-01
        :ARG0 (s29t / 台
            :quant 1
            :ARG0-of (s29s / 硕果仅存-01 :aspect state))
        :ARG1 (s29g / 逃到-01
            :ARG0 s29t
            :ARG1 (s29k / 时空
                :mod (s29m / 别)
                :quant 1
                :unit (s29u / 个))
            :aspect process)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30c / consecutive
    :op1 (s30d / 道别-01
        :ARG0 (s30a / and
            :op1 (s30b / individual-person :name (s30n / name :op1 "博士"))
            :op2 (s30j / individual-person :name (s30n2 / name :op1 "钟斯")))
        :ARG2 (s30p / 人
            :example (s30e / and
                :op1 (s30x / individual-person :name (s30n3 / name :op1 "培" :op2 "罗拉"))
                :op2 (s30y / 等)))
        :aspect performance)
    :op2 (s30h / 回到-01
        :ARG0 s30a
        :ARG1 (s30t / 底部
            :part-of (s30w / work-of-art :name (s30n4 / name :op1 "自由" :op2 "神像")))
        :aspect performance)
    :op3 (s30l / 离开-01
        :ARG0 s30a
        :instrument (s30s / ship :name (s30n5 / name :op1 "TARDIS"))
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31i / identity-91
        :polarity -
        :ARG1 (s31e / 集 :mod (s31z / 这))
        :ARG2 (s31g / 改造-01
            :ARG0 (s31d / ethnic-group :name (s31n / name :op1 "戴" :op2 "立克"))
            :ARG1 (s31h / 人类)
            :ARG2 (s31t / 同类 :possessor s31d)
            :ord (s31o / ordinal-entity :value 1 :unit (s31u / 次))
            :aspect performance)
        :aspect state)
    :op2 (s31y / have-91
        :ARG1 s31d
        :ARG2 (s31p / 计划-01 :mod (s31m / 此) :aspect state)
        :place (s31s / show :name (s31n2 / name :op1 "背水一战"))
        :aspect state))

# ::snt 32
# sentence level graph:
(s32x / 目睹-01
    :manner (s32m / 亲眼)
    :ARG1 (s32c / 成为-01
        :ARG1 (s32k / individual-person
            :name (s32n / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德")
            :ARG1-of (s32i / identity-91
                :ARG2 (s32f / 女子 :mod (s32s / 神秘))
                :aspect state))
        :ARG2 (s32d / ethnic-group :name (s32n2 / name :op1 "戴" :op2 "立克"))
        :aspect performance)
    :place (s32j / 集
        :quant 1
        :part-of (s32r / 系列 :ord (s32o / ordinal-entity :value 8)))
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33a / and
    :op1 (s33i / identity-91
        :polarity -
        :ARG1 (s33e / 集 :mod (s33z / 这))
        :ARG2 (s33j / 剧集
            :ord (s33o / ordinal-entity :value 1 :unit (s33u / 部))
            :mod (s33s / show :name (s33n / name :op1 "异世" :op2 "奇人"))
            :ARG0-of (s33w / 为-02
                :ARG1 (s33b / 背景)
                :ARG2 (s33d / building :name (s33n2 / name :op1 "帝国大厦"))
                :aspect state))
        :aspect state)
    :op2 (s33t / 到-01
        :ARG0 (s33h / person :refer-person 3rd :refer-number singular)
        :ARG1 (s33r / 这儿)
        :place (s33p / show
            :name (s33n3 / name :op1 "追捕")
            :temporal (s33y / date-entity :year 1966))
        :aspect performance)
    :op3 (s33g / identity-91
        :ARG1 (s33v / 对手 :possessor s33h)
        :ARG2 (s33k / ethnic-group :name (s33n4 / name :op1 "戴" :op2 "立克"))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34q / 问-01
        :ARG0 (s34t / individual-person :name (s34n / name :op1 "塔罗" :op2 "拉"))
        :ARG2 (s34j / individual-person :name (s34n2 / name :op1 "琼斯"))
        :ARG1 (s34k / 认识-01
            :ARG0 s34j
            :ARG1 (s34b / individual-person :name (s34n3 / name :op1 "博士"))
            :manner (s34u / umr-unknown)
            :aspect state)
        :temporal (s34c / 闲聊-01 :ARG0 s34t :companion s34j :aspect activity)
        :aspect performance)
    :op2 (s34z / 指-02
        :ARG0 s34j
        :ARG1 (s34x / 相识-01
            :ARG0 (s34p / person :refer-person 3rd :refer-number plural)
            :place (s34h / 医院)
            :ARG1-of (s34i / identity-91
                :ARG2 (s34s / 事
                    :ARG1-of (s34r / 相遇-01
                        :ARG0 (s34m / 人 :quant 2)
                        :ord (s34o / ordinal-entity :value 1 :unit (s34v / 次))
                        :place (s34w / show :name (s34n4 / name :op1 "史密斯" :op2 "与" :op3 "琼斯"))
                        :aspect performance))
                :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35e / 编写-01
        :ARG0 (s35s / individual-person :name (s35n / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35j / 剧本
            :part-of (s35t / show :name (s35n2 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")))
        :temporal (s35y / 原本)
        :aspect performance)
    :op2 (s35b / but-91
        :ARG2 (s35c / consecutive
            :op1 (s35g / 出任-01
                :ARG0 s35s
                :ARG1 (s35z / 编剧-00
                    :part-of (s35r / show :name (s35n3 / name :op1 "眨眼")))
                :temporal (s35h / 后来)
                :aspect state)
            :op2 (s35k / 交由-01
                :ARG1 (s35l / 剧本
                    :part-of (s35m / 集 :mod (s35q / 这)))
                :ARG2 (s35i / implicit-argument)
                :aspect performance))))

# ::snt 36
# sentence level graph:
(s36a / and
    :op1 (s36m / 安排-01
        :ARG1 (s36s / 设在-01
            :ARG1 (s36b / 背景
                :part-of (s36e / 集 :mod (s36z / 这)))
            :ARG2 (s36d / date-entity :year 1930)
            :aspect state)
        :manner (s36t / 特意)
        :aspect performance)
    :op2 (s36h / have-reason-91
        :ARG1 (s36r / 认为-02
            :ARG0 (s36g / individual-person :name (s36n / name :op1 "戴维斯"))
            :ARG1 (s36c / 吸引-01
                :ARG0 (s36p / 制作-01
                    :ARG1 (s36j / 剧集
                        :ARG0-of (s36k / 有关-01
                            :ARG2 (s36l / 凡 :mod (s36y / 过))
                            :aspect state))
                    :aspect process)
                :ARG1 (s36o / 目光 :possessor (s36q / 观众))
                :aspect process)
            :aspect state)
        :ARG2 (s36u / 认为-02
            :ARG0 s36g
            :ARG1 (s36v / 侧重于-01
                :ARG0 (s36w / 系列 :quant 2 :mod (s36x / 过去))
                :ARG1 (s36i / and :op1 (s36a1 / 当代) :op2 (s36a2 / 未来))
                :degree intensifier
                :aspect state)
            :aspect state)))

# ::snt 37
# sentence level graph:
(s37c / 让-02
    :ARG0 (s37g / 观看-01
        :ARG0 (s37l / individual-person :name (s37n / name :op1 "雷娜"))
        :ARG1 (s37m / 电影
            :quant (s37q / 一些)
            :mod (s37x / 旧时)
            :topic (s37y / 怪兽)
            :ARG0-of (s37i / 包括-01
                :ARG1 (s37s / work-of-art
                    :name (s37n2 / name :op1 "科学" :op2 "怪人")
                    :ARG1-of (s37u / 上映-01
                        :temporal (s37t / date-entity :year 1931)
                        :aspect performance))
                :aspect state))
        :manner (s37h / 特意)
        :reason (s37w / thing)
        :aspect performance)
    :ARG1 s37l
    :ARG2 (s37d / 为-02
        :ARG1 (s37b / 时代背景
            :part-of (s37k / 集 :mod (s37v / 这)))
        :ARG2 (s37e / date-entity
            :era (s37r / 萧条 :mod (s37z / 大)))
        :aspect state)
    :temporal (s37f / 最终)
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38h / have-91
    :ARG1 (s38c / and
        :op1 (s38a / 初稿
            :part-of (s38e / 集 :mod (s38z / 这)))
        :op2 (s38b / 剧本 :mod (s38m / 最终) :part-of s38e))
    :ARG2 (s38o / 出入 :quant (s38q / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39h / have-example-91
    :ARG1 (s39i / implicit-predicate)
    :ARG2 (s39a / and
        :op1 (s39d / 打算-01
            :ARG0 (s39r / individual-person :name (s39n / name :op1 "雷娜"))
            :ARG1 (s39s / 设在-01
                :ARG0 s39r
                :ARG1 (s39b / 背景)
                :ARG2 (s39j / 内 :op1 (s39p / 酒吧))
                :aspect process)
            :temporal (s39q / 起初)
            :aspect endeavor)
        :op2 (s39u / but-91
            :ARG2 (s39v / have-reason-91
                :ARG1 (s39g / 改为-01
                    :ARG0 s39r
                    :ARG1 s39b
                    :ARG2 (s39h2 / city-district :name (s39n4 / name :op1 "胡佛" :op2 "村"))
                    :temporal (s39ti / 最终)
                    :aspect performance)
                :ARG2 (s39k / 认为-02
                    :ARG0 (s39x / individual-person
                        :name (s39n2 / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯")
                        :ARG1-of (s39y / have-org-role-91
                            :ARG2 (s39j2 / 剧集)
                            :ARG3 (s39o / and
                                :op1 (s39t / 人及 :mod (s39m / 执行) :mod (s39m2 / 制作))
                                :op2 (s39e / 编剧 :mod (s39z / 总)))))
                    :ARG1 (s39w / 相符-01
                        :ARG1 (s39f / 风格
                            :possessor (s39l / 爵士乐
                                :ARG1-of (s39c / 播出-01 :place s39p :aspect habitual)))
                        :ARG2 (s39n3 / 剧情)
                        :polarity -
                        :aspect state)
                    :aspect state)))))

# ::snt 40
# sentence level graph:
(s40d / 删除-01
    :ARG1 (s40q / 情节
        :ARG1-of (s40i / identity-91
            :ARG2 (s40f / 发现-01
                :ARG0 (s40t / individual-person :name (s40n / name :op1 "塔罗" :op2 "拉"))
                :ARG1 (s40c / 笼子
                    :quant 1
                    :unit (s40u / 个)
                    :ARG0-of (s40z / 装满-01
                        :ARG1 (s40s / 失败品
                            :topic (s40x / 实验-01
                                :ARG1 (s40g / 改造-01
                                    :ARG1 (s40k / 人
                                        :mod (s40e / ethnic-group :name (s40n2 / name :op1 "戴" :op2 "立克")))
                                    :aspect performance)
                                :aspect performance))
                        :aspect state))
                :place (s40b / building :name (s40n3 / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect state))
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41q / 取景-01
        :ARG1 (s41j / 镜头
            :quant (s41d / 大部份)
            :part-of (s41e / 集 :mod (s41z / 这)))
        :place (s41c / city :name (s41n / name :op1 "纽约"))
        :aspect habitual)
    :op2 (s41b / 包括-01
        :ARG0 s41c
        :ARG1 (s41l / and
            :op1 (s41p / park :name (s41n2 / name :op1 "中央公园"))
            :op2 (s41k / building :name (s41n3 / name :op1 "帝国大厦"))
            :op3 (s41m / work-of-art :name (s41n4 / name :op1 "自由" :op2 "神像")))
        :aspect state))

# ::snt 42
# sentence level graph:
(s42c / 完成-01
    :ARG0 (s42d / individual-person
        :name (s42n / name :op1 "占士" :op2 "·" :op3 "史唐")
        :ARG1-of (s42i / identity-91 :ARG2 (s42g / 导演) :aspect state))
    :ARG1 (s42p / 拍摄-01
        :mod (s42w / 外景)
        :quant (s42q / 所有)
        :aspect performance)
    :duration (s42t / temporal-quantity :quant 3 :unit (s42u / 天) :mod (s42o / 只))
    :concession (s42r / 众多-01
        :ARG0 (s42m / 地点 :topic (s42f / 拍摄-01 :aspect process))
        :aspect state)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / and
    :op1 (s43q / 取景-01
        :ARG1 (s43r / 其余 :part (s43k / 镜头))
        :place (s43c / country :name (s43n / name :op1 "英国"))
        :aspect habitual)
    :op2 (s43b / 充当-01
        :ARG0 (s43p / park
            :name (s43n2 / name :op1 "布特" :op2 "公园")
            :ARG0-of (s43w / 位于-01
                :ARG1 (s43d / city :name (s43n3 / name :op1 "卡迪夫"))
                :aspect state))
        :ARG1 (s43v / city-district :name (s43n4 / name :op1 "胡佛" :op2 "村"))
        :aspect state)
    :op3 (s43e / 拍摄-01
        :place (s43t / 剧院
            :place (s43u / city :name (s43n5 / name :op1 "朗" :op2 "达喀尔嫩" :op3 "塔夫")))
        :aspect habitual))

# ::snt 44
# sentence level graph:
(s44m / 修改-01
    :ARG1 (s44d / 距离
        :part (s44l / 地标 :quant (s44q / 一些)))
    :reason (s44k / 考虑-01
        :ARG1 (s44n / 需要-01 :ARG1 (s44j / 剧情) :aspect state)
        :aspect performance)
    :concession (s44s / 实景拍摄-01
        :ARG1 (s44e / 集 :mod (s44z / 这))
        :place (s44c / country :name (s44n2 / name :op1 "美国"))
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45h / have-example-91
    :ARG1 (s45i / implicit-predicate)
    :ARG2 (s45r / have-reason-91
        :ARG1 (s45x / 错-01
            :ARG1 (s45s / 设定 :mod (s45z / 这))
            :aspect state)
        :ARG2 (s45c / contrast-91
            :ARG1 (s45k / 看到-01
                :ARG0 (s45a / implicit-argument)
                :ARG1 (s45m / 正面
                    :part-of (s45d / building :name (s45n / name :op1 "帝国大厦")))
                :place (s45v / city-district :name (s45n2 / name :op1 "胡佛" :op2 "村"))
                :manner (s45q / 清楚)
                :aspect performance)
            :ARG2 (s45e / 距离-01
                :ARG0 (s45b / and
                    :op1 (s45p / park :name (s45n3 / name :op1 "中央公园"))
                    :op2 (s45f / 大厦 :mod (s45y / 这)))
                :ARG1 (s45t / 左右
                    :op1 (s45u / distance-quantity :quant 2 :unit (s45w / 公里)))
                :aspect state))))

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46y / 有限-01
        :ARG0 (s46d / 距离
            :part (s46a / and
                :op1 (s46w / work-of-art :name (s46n / name :op1 "自由" :op2 "神像"))
                :op2 (s46x / building :name (s46n2 / name :op1 "帝国大厦"))))
        :degree intensifier
        :place (s46j / 剧中)
        :aspect state)
    :ARG2 (s46e / 距离-01
        :ARG1 (s46l / 两者)
        :ARG2 (s46u / distance-quantity :quant 8 :unit (s46k / 公里))
        :aspect state))

# ::snt 47
# sentence level graph:
(s47y / 遇到-01
    :ARG0 (s47g / 过程
        :topic (s47p / 拍摄-01
            :ARG1 (s47e / 集 :mod (s47z / 这))
            :aspect habitual))
    :ARG1 (s47b / 障碍 :quant (s47q / 一些))
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48x / exist-91
    :ARG1 (s48p / 问题
        :topic (s48j / 经费)
        :ARG1-of (s48i / identity-91
            :ARG2 (s48b / but-91
                :ARG1 (s48d / 打算-01
                    :ARG0 (s48r / individual-person :name (s48n / name :op1 "雷娜"))
                    :ARG1 (s48t / 停泊-01
                        :ARG0 s48r
                        :ARG1 (s48s / ship :name (s48n2 / name :op1 "TARDIS"))
                        :place (s48o / 屋顶
                            :part-of (s48h / theater :name (s48n3 / name :op1 "百老汇" :op2 "剧院")))
                        :aspect process)
                    :temporal (s48y / 原先)
                    :aspect endeavor)
                :ARG2 (s48c / 改-01
                    :ARG0 s48r
                    :ARG1 (s48l / 地点)
                    :ARG2 (s48m / 之下
                        :op1 (s48w / work-of-art :name (s48n4 / name :op1 "自由" :op2 "神像")))
                    :reason (s48k / 考虑-01
                        :ARG1 (s48z / 有限-01 :ARG0 (s48f / 资金) :aspect state)
                        :aspect performance)
                    :aspect performance))
            :aspect state))
    :aspect state)

# ::snt 49
# sentence level graph:
(s49x / exist-91
    :ARG1 (s49p / 问题
        :topic (s49d / 道具)
        :ARG1-of (s49i / identity-91
            :ARG2 (s49f / 发现-01
                :ARG0 (s49j / 剧组)
                :ARG1 (s49g / 准备-01
                    :ARG0 s49j
                    :ARG1 (s49h / 手套
                        :possessor (s49k / individual-person :name (s49n / name :op1 "格拉斯"))
                        :mod (s49m / 特制))
                    :polarity -
                    :aspect performance)
                :temporal (s49t / 直到
                    :op1 (s49q / 前一刻
                        :op1 (s49e / 拍摄-01 :aspect process)))
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 50
# sentence level graph:
(s50y / 要求-01
    :ARG0 (s50j / 剧组)
    :ARG1 (s50d / 演员)
    :ARG2 (s50c / 戴上-01
        :ARG0 s50d
        :ARG1 (s50h / 手套
            :material (s50m / 皮制)
            :ARG1-of (s50z / 专用-01 :ARG2 (s50s / 烧焊) :aspect state))
        :aspect process)
    :purpose (s50k / 解决-01
        :ARG0 s50j
        :ARG1 (s50p / 问题 :mod (s50q / 这))
        :aspect process)
    :aspect performance)

# ::snt 51
# sentence level graph:
(s51x / exist-91
    :ARG1 (s51n / 难题
        :topic (s51t / 拍摄-01 :aspect process)
        :ARG1-of (s51i / identity-91
            :ARG2 (s51b / 被迫-01
                :ARG1 (s51d / 延迟-01
                    :ARG1 (s51p / 拍摄-01
                        :ARG1 (s51m / 幕
                            :mod (s51q / 其中)
                            :quant 1
                            :place (s51c / park :name (s51n2 / name :op1 "中央公园")))
                        :aspect process)
                    :aspect performance)
                :reason (s51z / 不足-01 :ARG0 (s51g / 光线) :aspect state)
                :aspect performance)
            :aspect state))
    :aspect state)

# ::snt 52
# sentence level graph:
(s52a / and
    :op1 (s52x / 首播-01
        :ARG1 (s52s / show :name (s52n / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :temporal (s52t / date-entity :year 2007 :month 4 :day 28)
        :place (s52c / company :name (s52n2 / name :op1 "BBC" :op2 "One"))
        :aspect performance)
    :op2 (s52y / 吸引-02
        :ARG0 (s52e / 集 :mod (s52z / 这))
        :ARG1 (s52r / 人 :quant 6970000)
        :ARG2 (s52w / 收看-01 :ARG0 s52r :aspect activity)
        :mod (s52g / 共)
        :aspect performance)
    :op3 (s52v / 名列-01
        :ARG0 s52e
        :ARG1 (s52o / ordinal-entity :value 7)
        :place (s52b / 排行榜
            :topic (s52k / 收视)
            :temporal (s52h / 星期 :mod (s52j / 该)))
        :aspect state))

# ::snt 53
# sentence level graph:
(s53a / and
    :op1 (s53i / identity-91
        :ARG1 (s53d / 得分-00
            :ARG1 (s53e / 集 :mod (s53z / 这))
            :aspect state)
        :ARG2 (s53s / score-entity :value 85 :unit (s53u / 分))
        :topic (s53f / 方面 :mod (s53m / 指数 :topic (s53x / 欣赏)))
        :aspect state)
    :op2 (s53k / 满意-01
        :ARG0 (s53y / 影评人)
        :ARG1 s53e
        :manner (s53t / 大致)
        :aspect state))

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54g / 给-01
        :ARG0 (s54p / individual-person
            :name (s54n / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科")
            :ARG1-of (s54h / have-org-role-91
                :ARG2 (s54c / company :name (s54n2 / name :op1 "IGN"))))
        :ARG2 (s54e / 集 :mod (s54z / 这))
        :ARG1 (s54s / score-on-scale-91 :ARG1 6.7 :ARG3 10 :mod (s54b / 不过不失))
        :aspect performance)
    :op2 (s54f / 欣赏-01
        :ARG0 s54p
        :ARG1 (s54l / and
            :op1 (s54x / 化学反应
                :possessor (s54k / and
                    :op1 (s54t / individual-person :name (s54n3 / name :op1 "田纳特"))
                    :op2 (s54u / individual-person :name (s54n4 / name :op1 "阿吉曼"))))
            :op2 (s54y / 化妆 :possessor (s54r / 猪奴隶))
            :op3 (s54w / 人性化
                :possessor (s54d / ethnic-group :name (s54n5 / name :op1 "戴" :op2 "立克"))))
        :aspect state)
    :op3 (s54v / but-91
        :ARG2 (s54q / 直言-01
            :ARG0 s54p
            :ARG1 (s54i / have-91
                :ARG1 s54e
                :ARG2 (s54m / 地方 :mod (s54j / 太多) :mod (s54o / 不合理))
                :cause-of (s54dd / 打-01
                    :ARG0 s54e
                    :ARG1 (s54zz / 折扣 :mod (s54aa / 大))
                    :aspect performance)
                :aspect state)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55a / and
    :op1 (s55g / 给-01
        :ARG0 (s55p / individual-person
            :name (s55n / name :op1 "阿拉斯代尔")
            :ARG1-of (s55h / have-org-role-91
                :ARG2 (s55c / newspaper
                    :name (s55n2 / name :op1 "影音" :op2 "俱乐部")
                    :ARG1-of (s55i / identity-91
                        :ARG2 (s55r / 报纸 :mod (s55m / 娱乐))
                        :aspect state))))
        :ARG2 (s55e / 集 :mod (s55z / 这))
        :ARG1 (s55s / score-on-scale-91 :ARG1 (s55b / b))
        :aspect performance)
    :op2 (s55y / 赞扬-02
        :ARG0 s55p
        :ARG1 (s55l / and
            :op1 (s55x / 作用
                :ARG1-of (s55q / 起到-01
                    :ARG0 (s55j / individual-person :name (s55n3 / name :op1 "琼斯"))
                    :place (s55k / 剧中)
                    :aspect performance))
            :op2 (s55w / 演出-01 :ARG0 (s55v / 配角们) :aspect performance))
        :aspect performance)
    :op3 (s55u / but-91
        :ARG2 (s55t / and
            :op1 (s55o / 表示-02
                :ARG0 s55p
                :ARG1 (s55f / 不解-01
                    :ARG0 s55p
                    :ARG1 (s55d / 变成-01
                        :ARG0 (s55dd / ethnic-group :name (s55n4 / name :op1 "戴" :op2 "立克"))
                        :ARG1 (s55pe / 人们)
                        :ARG2 (s55pi / 猪奴隶)
                        :reason (s55uk / umr-unknown)
                        :aspect performance)
                    :aspect state)
                :aspect performance)
            :op2 (s55aa / 认为-02
                :ARG0 s55p
                :ARG1 (s55rr / have-reason-91
                    :ARG1 (s55cc / 成为-01
                        :ARG1 (s55ll / individual-person
                            :name (s55n5 / name :op1 "罗所门")
                            :ARG0-of (s55ss / 身为-01 :ARG1 (s55hh / 黑人) :aspect state))
                        :ARG2 (s55mm / 领袖
                            :part-of (s55vv / city-district :name (s55n6 / name :op1 "胡佛" :op2 "村")))
                        :aspect performance)
                    :ARG2 (s55zz / 严重-01
                        :ARG0 (s55kk / 种族歧视)
                        :place (s55yy / city
                            :name (s55n7 / name :op1 "纽约")
                            :temporal (s55tt / date-entity :era 1930))
                        :aspect state))
                :aspect state)))

# ::snt 56
# sentence level graph:
(s56a / and
    :op1 (s56x / 喜欢-01
        :ARG0 (s56p / individual-person
            :name (s56n / name :op1 "尼克" :op2 "·" :op3 "里昂斯")
            :ARG1-of (s56h / have-org-role-91
                :ARG2 (s56m / magazine :name (s56n2 / name :op1 "DVD" :op2 "Talk"))))
        :ARG1 (s56r / 人
            :mod (s56e / ethnic-group :name (s56n3 / name :op1 "戴" :op2 "立克")))
        :aspect state)
    :op2 (s56b / but-91
        :ARG2 (s56z / 指-02
            :ARG0 s56p
            :ARG1 (s56w / 为主-01
                :ARG0 (s56j / 集 :mod (s56k / 这))
                :ARG1 (s56l / and
                    :op1 (s56q / 杀戮-01 :aspect process)
                    :op2 (s56y / 逃跑-01 :aspect process))
                :aspect state)
            :cause-of (s56c / 觉得-01
                :ARG0 (s56d / person)
                :ARG1 (s56v / 沉闷-01 :ARG0 s56j :aspect state)
                :aspect state)
            :aspect performance)))

# ::snt 57
# sentence level graph:
(s57a / and
    :op1 (s57x / 认为-02
        :ARG0 (s57w / 作者)
        :ARG1 (s57y / 有趣-01
            :ARG0 (s57j / 加入-01
                :ARG1 (s57d / 演员
                    :mod (s57c / country :name (s57n / name :op1 "美国"))
                    :example (s57e / and
                        :op1 (s57p / individual-person :name (s57n2 / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲"))
                        :op2 (s57q / individual-person :name (s57n3 / name :op1 "赖安" :op2 "·" :op3 "卡恩斯"))
                        :op3 (s57t / 等)))
                :aspect performance)
            :aspect state)
        :place (s57b / book
            :name (s57n4 / name :op1 "谁" :op2 "是" :op3 "博士")
            :ARG1-of (s57i / identity-91
                :ARG2 (s57k / book :name (s57n5 / name :op1 "Who" :op2 "Is" :op3 "the" :op4 "Doctor"))))
        :aspect state)
    :op2 (s57z / 赞许-01 :ARG0 s57w :aspect performance))

# ::snt 58
# sentence level graph:
(s58b / but-91
    :ARG1 (s58x / 欣赏-01
        :ARG0 (s58w / 作者)
        :ARG1 (s58a / and
            :op1 (s58q / 企图-01
                :ARG0 (s58d / ethnic-group :name (s58n / name :op1 "戴" :op2 "立克"))
                :ARG1 (s58g / 改造-01 :ARG0 s58d :ARG1 (s58h / 人类) :aspect process)
                :aspect endeavor)
            :op2 (s58s / 设在-01
                :ARG1 (s58j / 背景)
                :ARG2 (s58c / city
                    :name (s58n2 / name :op1 "纽约市")
                    :temporal (s58e / date-entity
                        :era (s58z / 萧条 :mod (s58y / 大))))
                :aspect performance))
        :aspect state)
    :ARG2 (s58m / 认为-02
        :ARG0 s58w
        :ARG1 (s58f / 发挥-01
            :ARG0 (s58r / individual-person :name (s58n3 / name :op1 "雷娜"))
            :ARG1 (s58t / 这两点)
            :polarity -
            :manner (s58k / 好好)
            :cause-of (s58u / 不足-01
                :ARG0 (s58v / 深度 :possessor (s58p / 故事))
                :aspect state)
            :aspect performance)
        :aspect state))

# ::snt 59
# sentence level graph:
(s59x / 满意-01
    :ARG0 (s59p / person :refer-person 3rd :refer-number singular)
    :ARG1 (s59e / 集 :mod (s59z / 这))
    :mod (s59t / 总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :contained s1b)
               (document-creation-time :overlap s1i)
               (document-creation-time :overlap s1i2)
               (document-creation-time :overlap s2h)
               (s2h :overlap s2c)
               (s2h :overlap s2zz)
               (s2h :overlap s2x1)
               (s2h :overlap s2x2)
               (s2h :overlap s2i)
               (document-creation-time :before s3j)
               (document-creation-time :before s3k)
               (s3k :overlap s3t)
               (s3t :overlap s3g)
               (s3k :overlap s3w)
               (s3w :overlap s3c)
               (s3w :overlap s3v)
               (document-creation-time :before s4x)
               (s4x :overlap s4s)
               (s4x :overlap s4w)
               (document-creation-time :before s5x)
               (document-creation-time :before s5t)
               (s5t :overlap s5d)
               (s5x :before s5d)
               (s5d :overlap s5j)
               (s5j :overlap s5l)
               (s5d :after s6c)
               (s6c :after s7f)
               (s7q :after s7f)
               (s7f :overlap s7y)
               (s7y :overlap s7e)
               (s7f :after s8a)
               (s8a :overlap s8w)
               (s8a :after s8b)
               (s8b :after s9a)
               (s9a :after s9b)
               (s9b :after s10c)
               (s10c :overlap s10f)
               (s10d :after s10f)
               (s10c :overlap s10r)
               (s10r :overlap s10y)
               (s10r :overlap s10z)
               (s10c :overlap s10t)
               (s10t :overlap s10v)
               (s10c :after s11d)
               (s11d :after s11h)
               (s11d :after s12x)
               (s12t :overlap s12x)
               (s12x :overlap s12e)
               (s12x :after s13h)
               (s13h :after s13g)
               (s13g :after s13f)
               (s13g :overlap s13k)
               (s13k :overlap s13c)
               (s13c :overlap s13m)
               (s13g :after s14k)
               (s13g :after s14t)
               (s14t :overlap s14k)
               (s14t :after s15c)
               (s15c :overlap s15y)
               (s15c :after s15z)
               (s15z :overlap s15d)
               (s15d :overlap s15r)
               (s15d :overlap s15u)
               (s15z :after s16x)
               (s16t :overlap s16x)
               (s16x :overlap s16z)
               (s16z :after s16c)
               (s16x :after s17e)
               (s17e :overlap s17h)
               (s17h :overlap s17b)
               (s17b :after s17c)
               (s17c :overlap s17v)
               (s17v :overlap s17f)
               (s17e :overlap s17n5)
               (s17e :after s18c)
               (s18c :after s18f)
               (s18c :overlap s18w)
               (s18w :overlap s18l)
               (s18f :overlap s18e)
               (s18f :after s19c)
               (s19c :overlap s19b)
               (s19b :overlap s19m)
               (s19b :overlap s19k)
               (s19c :after s19z)
               (s19z :after s19u)
               (s19c :after s20x)
               (s20x :after s21m)
               (s21m :before s21z)
               (s21m :after s21l)
               (s21l :after s22g)
               (s22g :after s22h)
               (s22h :after s22c)
               (s22h :after s22d)
               (s22d :after s22f)
               (s22d :after s23p)
               (s23p :after s23t)
               (s23t :after s23k)
               (s23p :after s23x)
               (s23x :overlap s23r)
               (s23x :after s24x)
               (s24x :after s24y)
               (s24y :before s24g)
               (s24y :after s25x)
               (s25x :before s25s)
               (s25s :after s25g)
               (s25x :after s25l)
               (s25l :overlap s25w)
               (s25x :after s26t)
               (s26t :before s26f)
               (s26t :after s26k)
               (s26t :after s26j)
               (s26j :overlap s26m)
               (s26j :after s27c)
               (s27c :before s27g)
               (s27c :after s27h)
               (s27x :overlap s27k)
               (s27c :after s28j)
               (s28j :overlap s28t)
               (s28t :overlap s28k)
               (s28j :after s28q)
               (s28j :after s29a)
               (s29a :overlap s29r)
               (s29a :after s29b)
               (s29b :after s29e)
               (s29e :after s29g)
               (s29e :after s30d)
               (s30d :after s30h)
               (s30h :after s30l)
               (document-creation-time :overlap s31i)
               (document-creation-time :before s31g)
               (document-creation-time :overlap s31y)
               (s31y :overlap s31p)
               (document-creation-time :before s32x)
               (s32x :overlap s32c)
               (document-creation-time :overlap s33i)
               (s33i :overlap s33w)
               (document-creation-time :before s33y)
               (s33y :overlap s33t)
               (document-creation-time :overlap s33g)
               (document-creation-time :before s34q)
               (s34q :overlap s34c)
               (s34q :overlap s34k)
               (document-creation-time :before s34z)
               (s34z :overlap s34x)
               (s34x :overlap s34r)
               (s34z :overlap s34i)
               (document-creation-time :before s35e)
               (s35e :after s35g)
               (s35g :after s35k)
               (s35g :overlap s35z)
               (document-creation-time :before s36d)
               (s36d :overlap s36s)
               (document-creation-time :before s36m)
               (s36m :overlap s36s)
               (s36m :overlap s36u)
               (s36u :overlap s36v)
               (s36m :overlap s36r)
               (s36r :overlap s36c)
               (s36c :overlap s36p)
               (s36r :overlap s36k)
               (document-creation-time :before s37t)
               (s37t :overlap s37u)
               (document-creation-time :before s37e)
               (s37e :overlap s37d)
               (document-creation-time :before s37g)
               (s37g :before s37u)
               (s37g :after s37d)
               (s37g :overlap s37i)
               (s37g :overlap s37c)
               (document-creation-time :overlap s38h)
               (document-creation-time :before s39d)
               (s39d :after s39k)
               (s39k :after s39g)
               (s39d :overlap s39s)
               (s39k :overlap s39w)
               (s39k :overlap s39c)
               (document-creation-time :overlap s39y)
               (document-creation-time :before s40d)
               (s40d :before s40f)
               (s40f :overlap s40z)
               (s40z :overlap s40x)
               (s40x :overlap s40g)
               (s40d :overlap s40i)
               (document-creation-time :before s41q)
               (s41q :overlap s41b)
               (document-creation-time :before s42c)
               (s42c :overlap s42p)
               (s42c :overlap s42r)
               (s42r :overlap s42f)
               (s42c :overlap s42i)
               (document-creation-time :before s43q)
               (s43q :overlap s43b)
               (s43q :overlap s43e)
               (s43b :overlap s43w)
               (document-creation-time :before s44m)
               (s44m :overlap s44s)
               (s44m :before s44k)
               (s44k :overlap s44n)
               (document-creation-time :overlap s45x)
               (document-creation-time :overlap s45k)
               (document-creation-time :overlap s45e)
               (document-creation-time :overlap s46y)
               (document-creation-time :overlap s46e)
               (document-creation-time :before s47y)
               (s47y :overlap s47p)
               (document-creation-time :before s48x)
               (document-creation-time :before s48d)
               (s48d :overlap s48t)
               (s48d :after s48c)
               (s48c :before s48k)
               (s48c :overlap s48z)
               (s48x :overlap s48i)
               (document-creation-time :before s49x)
               (document-creation-time :before s49f)
               (s49f :overlap s49g)
               (s49f :overlap s49e)
               (s49x :overlap s49i)
               (document-creation-time :before s50y)
               (s50y :overlap s50c)
               (s50y :overlap s50k)
               (s50c :overlap s50z)
               (document-creation-time :before s51x)
               (s51x :overlap s51t)
               (s51x :overlap s51i)
               (document-creation-time :before s51b)
               (s51b :overlap s51d)
               (s51d :overlap s51p)
               (s51b :overlap s51z)
               (document-creation-time :before s52t)
               (s52t :overlap s52x)
               (s52x :overlap s52y)
               (s52y :overlap s52w)
               (s52x :overlap s52v)
               (document-creation-time :overlap s53i)
               (s53i :overlap s53d)
               (document-creation-time :before s53k)
               (document-creation-time :before s54g)
               (s54g :overlap s54f)
               (s54g :overlap s54q)
               (s54q :overlap s54i)
               (s54i :overlap s54dd)
               (document-creation-time :overlap s54h)
               (document-creation-time :before s55g)
               (s55g :overlap s55y)
               (s55y :overlap s55q)
               (s55y :overlap s55w)
               (s55g :overlap s55o)
               (s55o :overlap s55f)
               (s55f :overlap s55d)
               (s55g :overlap s55aa)
               (s55aa :overlap s55cc)
               (s55cc :overlap s55zz)
               (document-creation-time :before s55tt)
               (s55tt :overlap s55zz)
               (document-creation-time :overlap s55ss)
               (document-creation-time :overlap s55h)
               (document-creation-time :overlap s55i)
               (document-creation-time :overlap s56x)
               (document-creation-time :before s56z)
               (s56z :overlap s56w)
               (s56w :overlap s56q)
               (s56w :overlap s56y)
               (s56z :overlap s56c)
               (s56c :overlap s56v)
               (document-creation-time :overlap s56h)
               (document-creation-time :before s57x)
               (s57x :overlap s57y)
               (s57y :overlap s57j)
               (document-creation-time :before s57z)
               (document-creation-time :before s58x)
               (s58x :overlap s58q)
               (s58q :overlap s58g)
               (s58x :overlap s58s)
               (document-creation-time :before s58e)
               (s58e :overlap s58s)
               (document-creation-time :before s58m)
               (s58m :overlap s58f)
               (s58f :overlap s58u)
               (document-creation-time :overlap s59x))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1b)
            (author :full-affirmative s2h)
            (author :full-affirmative s2c)
            (author :full-affirmative s2zz)
            (author :full-affirmative s2x1)
            (author :full-affirmative s2x2)
            (author :full-affirmative s2i)
            (author :full-affirmative s3j)
            (author :full-affirmative s3k)
            (author :full-affirmative s3t)
            (author :full-affirmative s3g)
            (author :full-affirmative s3w)
            (author :full-affirmative s3c)
            (author :full-affirmative s3v)
            (author :full-affirmative s4x)
            (author :full-affirmative s4s)
            (author :full-affirmative s4w)
            (author :full-affirmative s5x)
            (author :full-affirmative s5d)
            (author :full-affirmative s5j)
            (author :full-affirmative s5l)
            (author :full-affirmative s6c)
            (author :full-affirmative s7f)
            (author :full-affirmative s7y)
            (author :full-affirmative s7e)
            (author :full-affirmative s7q)
            (author :full-affirmative s8a)
            (author :full-affirmative s8w)
            (author :full-affirmative s8b)
            (author :full-affirmative s8j)
            (author :full-affirmative s9a)
            (author :full-affirmative s9s)
            (author :full-affirmative s9i)
            (author :full-affirmative s9i2)
            (author :full-affirmative s9b)
            (author :full-affirmative s10c)
            (author :full-affirmative s10f)
            (author :full-affirmative s10i)
            (author :full-affirmative s10d)
            (author :full-affirmative s10r)
            (author :full-affirmative s10y)
            (author :full-affirmative s10z)
            (author :full-affirmative s10t)
            (author :full-affirmative s10v)
            (author :full-affirmative s11d)
            (author :full-affirmative s11h)
            (author :full-negative s12t)
            (author :full-affirmative s12x)
            (author :full-affirmative s12e)
            (author :full-affirmative s13h)
            (author :full-affirmative s13g)
            (author :full-affirmative s13k)
            (author :partial-affirmative s13f)
            (author :partial-affirmative s13r)
            (author :neutral-affirmative s13c)
            (author :neutral-affirmative s13m)
            (author :full-affirmative s14k)
            (author :full-affirmative s14t)
            (author :full-affirmative s15c)
            (author :full-affirmative s15y)
            (author :full-affirmative s15p)
            (author :full-affirmative s15h)
            (author :full-affirmative s15q)
            (author :full-affirmative s15z)
            (author :full-affirmative s15d)
            (author :full-affirmative s15r)
            (author :full-affirmative s15u)
            (author :full-affirmative s16t)
            (author :full-affirmative s16x)
            (author :full-affirmative s16z)
            (author :full-affirmative s16s)
            (author :full-affirmative s16c)
            (author :full-affirmative s17e)
            (author :full-affirmative s17b)
            (author :full-affirmative s17c)
            (author :neutral-affirmative s17v)
            (author :full-affirmative s17f)
            (author :full-affirmative s17h2)
            (author :full-affirmative s17n5)
            (author :full-affirmative s18c)
            (author :full-affirmative s18w)
            (author :full-affirmative s18l)
            (author :full-affirmative s18f)
            (author :full-affirmative s18e)
            (author :full-affirmative s19c)
            (author :full-affirmative s19b)
            (author :full-affirmative s19m)
            (author :full-affirmative s19k)
            (author :full-affirmative s19z)
            (author :full-affirmative s19u)
            (author :full-affirmative s20x)
            (author :full-affirmative s21m)
            (author :full-affirmative s21z)
            (author :full-affirmative s21l)
            (author :full-affirmative s22g)
            (author :full-affirmative s22h)
            (author :full-affirmative s22c)
            (author :full-affirmative s22d)
            (author :full-affirmative s22f)
            (author :full-negative s22m)
            (author :full-affirmative s23p)
            (author :full-affirmative s23t)
            (author :full-affirmative s23k)
            (author :full-affirmative s23x)
            (author :full-affirmative s23r)
            (author :full-affirmative s24x)
            (author :full-affirmative s24y)
            (author :full-affirmative s24g)
            (author :full-affirmative s25x)
            (author :full-affirmative s25l)
            (author :full-affirmative s25w)
            (author :full-affirmative s25s)
            (author :full-affirmative s25g)
            (author :full-affirmative s26t)
            (author :full-affirmative s26k)
            (author :full-affirmative s26f)
            (author :full-affirmative s26j)
            (author :full-affirmative s26m)
            (author :full-affirmative s27c)
            (author :full-affirmative s27g)
            (author :full-affirmative s27h)
            (author :full-affirmative s27k)
            (author :full-negative s27x)
            (author :full-affirmative s28j)
            (author :full-affirmative s28t)
            (author :full-affirmative s28k)
            (author :full-affirmative s28q)
            (author :full-affirmative s28c)
            (author :full-affirmative s29a)
            (author :full-affirmative s29r)
            (author :full-affirmative s29b)
            (author :full-affirmative s29e)
            (author :full-affirmative s29s)
            (author :full-affirmative s29g)
            (author :full-affirmative s30d)
            (author :full-affirmative s30h)
            (author :full-affirmative s30l)
            (author :full-negative s31i)
            (author :full-affirmative s31g)
            (author :full-affirmative s31y)
            (author :full-affirmative s31p)
            (author :full-affirmative s32x)
            (author :full-affirmative s32c)
            (author :full-affirmative s32i)
            (author :full-negative s33i)
            (author :full-affirmative s33w)
            (author :full-affirmative s33t)
            (author :full-affirmative s33g)
            (author :full-affirmative s34q)
            (author :full-affirmative s34k)
            (author :full-affirmative s34c)
            (author :full-affirmative s34z)
            (author :full-affirmative s34x)
            (author :full-affirmative s34r)
            (author :full-affirmative s34i)
            (author :full-affirmative s35e)
            (author :full-affirmative s35g)
            (author :full-affirmative s35z)
            (author :full-affirmative s35k)
            (author :full-affirmative s36m)
            (author :full-affirmative s36s)
            (author :full-affirmative s36r)
            (author :full-affirmative s36k)
            (author :full-affirmative s36u)
            (author :full-affirmative s36v)
            (author :neutral-affirmative s36c)
            (author :neutral-affirmative s36p)
            (author :full-affirmative s37c)
            (author :full-affirmative s37g)
            (author :full-affirmative s37i)
            (author :full-affirmative s37u)
            (author :full-affirmative s37d)
            (author :full-affirmative s38h)
            (author :full-affirmative s39d)
            (author :full-affirmative s39s)
            (author :full-affirmative s39g)
            (author :full-affirmative s39k)
            (author :full-negative s39w)
            (author :full-affirmative s39c)
            (author :full-affirmative s39y)
            (author :full-affirmative s40d)
            (author :full-affirmative s40i)
            (author :full-affirmative s40f)
            (author :full-affirmative s40z)
            (author :full-affirmative s40x)
            (author :full-affirmative s40g)
            (author :full-affirmative s41q)
            (author :full-affirmative s41b)
            (author :full-affirmative s42c)
            (author :full-affirmative s42i)
            (author :full-affirmative s42p)
            (author :full-affirmative s42r)
            (author :full-affirmative s42f)
            (author :full-affirmative s43q)
            (author :full-affirmative s43b)
            (author :full-affirmative s43w)
            (author :full-affirmative s43e)
            (author :full-affirmative s44m)
            (author :full-affirmative s44k)
            (author :full-affirmative s44n)
            (author :full-affirmative s44s)
            (author :full-affirmative s45x)
            (author :neutral-affirmative s45k)
            (author :full-affirmative s45e)
            (author :full-affirmative s46y)
            (author :full-affirmative s46e)
            (author :full-affirmative s47y)
            (author :full-affirmative s47p)
            (author :full-affirmative s48x)
            (author :full-affirmative s48i)
            (author :full-affirmative s48d)
            (author :full-affirmative s48t)
            (author :full-affirmative s48c)
            (author :full-affirmative s48k)
            (author :full-affirmative s48z)
            (author :full-affirmative s49x)
            (author :full-affirmative s49i)
            (author :full-affirmative s49f)
            (author :full-negative s49g)
            (author :full-affirmative s49e)
            (author :full-affirmative s50y)
            (author :full-affirmative s50c)
            (author :full-affirmative s50z)
            (author :full-affirmative s50k)
            (author :full-affirmative s51x)
            (author :full-affirmative s51t)
            (author :full-affirmative s51i)
            (author :full-affirmative s51b)
            (author :full-affirmative s51d)
            (author :full-affirmative s51p)
            (author :full-affirmative s51z)
            (author :full-affirmative s52x)
            (author :full-affirmative s52y)
            (author :full-affirmative s52w)
            (author :full-affirmative s52v)
            (author :full-affirmative s53i)
            (author :full-affirmative s53d)
            (author :full-affirmative s53k)
            (author :full-affirmative s54g)
            (author :full-affirmative s54h)
            (author :full-affirmative s54f)
            (author :full-affirmative s54q)
            (author :full-affirmative s54i)
            (author :full-affirmative s54dd)
            (author :full-affirmative s55g)
            (author :full-affirmative s55h)
            (author :full-affirmative s55i)
            (author :full-affirmative s55y)
            (author :full-affirmative s55q)
            (author :full-affirmative s55w)
            (author :full-affirmative s55o)
            (author :full-affirmative s55f)
            (author :full-affirmative s55d)
            (author :full-affirmative s55aa)
            (author :full-affirmative s55ss)
            (author :full-affirmative s55zz)
            (author :neutral-negative s55cc)
            (author :full-affirmative s56x)
            (author :full-affirmative s56h)
            (author :full-affirmative s56z)
            (author :full-affirmative s56w)
            (author :full-affirmative s56q)
            (author :full-affirmative s56y)
            (author :full-affirmative s56c)
            (author :full-affirmative s56v)
            (author :full-affirmative s57x)
            (author :full-affirmative s57y)
            (author :full-affirmative s57j)
            (author :full-affirmative s57z)
            (author :full-affirmative s58x)
            (author :full-affirmative s58q)
            (author :full-affirmative s58g)
            (author :full-affirmative s58s)
            (author :full-affirmative s58m)
            (author :full-negative s58f)
            (author :full-affirmative s58u)
            (author :partial-negative s59x))
    :coref ((s1j :same-entity s3e)
            (s3e :same-entity s4e)
            (s4e :same-entity s31e)
            (s31e :same-entity s33e)
            (s33e :same-entity s35m)
            (s35m :same-entity s36e)
            (s36e :same-entity s37k)
            (s37k :same-entity s38e)
            (s38e :same-entity s41e)
            (s41e :same-entity s44e)
            (s44e :same-entity s47e)
            (s47e :same-entity s52e)
            (s52e :same-entity s53e)
            (s53e :same-entity s54e)
            (s54e :same-entity s55e)
            (s55e :same-entity s56j)
            (s56j :same-entity s59e)
            (s1e :same-entity s35t)
            (s35t :same-entity s52s)
            (s1b :same-event s52x)
            (s1t :same-entity s52t)
            (s1f :same-entity s52c)
            (s4x :same-event s52y)
            (s4s :same-event s52w)
            (s2b :same-entity s3p1)
            (s3p1 :same-entity s5b)
            (s5b :same-entity s7b)
            (s7b :same-entity s12b)
            (s12b :same-entity s13b)
            (s13b :same-entity s15b)
            (s15b :same-entity s16b)
            (s16b :same-entity s21b)
            (s21b :same-entity s22b)
            (s22b :same-entity s23b)
            (s23b :same-entity s24b)
            (s24b :same-entity s25b)
            (s25b :same-entity s26b)
            (s26b :same-entity s27b)
            (s27b :same-entity s28b)
            (s28b :same-entity s30b)
            (s30b :same-entity s34b)
            (s2j :same-entity s3p2)
            (s3p2 :same-entity s5c)
            (s5c :same-entity s11j)
            (s11j :same-entity s13j)
            (s13j :same-entity s21j)
            (s21j :same-entity s23j)
            (s23j :same-entity s30j)
            (s30j :same-entity s34j)
            (s34j :same-entity s55j)
            (s2g :same-entity s9g)
            (s9g :same-entity s10g)
            (s10g :same-entity s11g)
            (s10g :same-entity s14g)
            (s14g :same-entity s15g)
            (s15g :same-entity s16g)
            (s16g :same-entity s17g)
            (s17g :same-entity s18p)
            (s18p :same-entity s20g)
            (s20g :same-entity s26g)
            (s26g :same-entity s28r)
            (s28r :same-entity s49k)
            (s3d :same-entity s7d)
            (s7d :same-entity s13d)
            (s13d :same-entity s14d)
            (s14d :same-entity s19d)
            (s19d :same-entity s23d)
            (s23d :same-entity s25d)
            (s25d :same-entity s26d)
            (s26d :same-entity s27d)
            (s27d :same-entity s29d)
            (s29d :same-entity s31d)
            (s31d :same-entity s54d)
            (s54d :same-entity s55dd)
            (s55dd :same-entity s58d)
            (s8t :same-entity s9t)
            (s9t :same-entity s20t)
            (s13s :same-entity s14h)
            (s14h :same-entity s55ll)
            (s3u :same-entity s5u)
            (s5u :same-entity s14w)
            (s14w :same-entity s17d)
            (s17d :same-entity s33d)
            (s33d :same-entity s41k)
            (s41k :same-entity s45d)
            (s45d :same-entity s46x)
            (s13v :same-entity s21v)
            (s21v :same-entity s39h2)
            (s39h2 :same-entity s43v)
            (s43v :same-entity s45v)
            (s45v :same-entity s55vv)
            (s30w :same-entity s41m)
            (s41m :same-entity s46w)
            (s46w :same-entity s48w)
            (s6p :same-entity s41p)
            (s41p :same-entity s45p)
            (s45p :same-entity s51c)
            (s5y :same-entity s41c)
            (s41c :same-entity s55yy)
            (s17y :same-entity s58c)
            (s30s :same-entity s48s)
            (s37l :same-entity s39r)
            (s39r :same-entity s48r)
            (s48r :same-entity s58r)
            (s36g :same-entity s39x)
            (s21t :same-entity s25t)
            (s25t :same-entity s34t)
            (s34t :same-entity s40t)
            (s17r :same-entity s22j)
            (s17gen :same-entity s18g)
            (s18g :same-entity s28z)
            (s3g :same-event s9a)
            (s9a :same-event s24g)
            (s3g :same-event s31g)
            (s31g :same-event s58g)
            (s11h :same-event s15p)
            (s7s :same-entity s31s)
            (s35j :same-entity s35l)
            (s35l :same-entity s38b)
            (s36b :same-entity s39b)
            (s39b :same-entity s58j)
            (s49p :same-entity s50p)
            (s49h :same-entity s50h)
            (s42p :same-event s47p)
            (s57w :same-entity s58w)
            (s58w :same-entity s59p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1a / show
        :name (s1n / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
    :ARG2 (s1j / 集
        :ord (s1o / ordinal-entity :value 5)
        :part-of (s1k / 系列
            :ord (s1o2 / ordinal-entity :value 3)
            :part-of (s1b / show
                :name (s1n2 / name :op1 "异世" :op2 "奇人")
                :ARG1-of (s1i2 / identity-91
                    :ARG2 (s1d / 电视剧
                        :topic (s1e / 科幻)
                        :place (s1c / country
                            :name (s1n3 / name :op1 "英国")))
                    :aspect state)))
        :ARG1-of (s1p / 播放-01
            :temporal (s1t / date-entity :year 2007 :month 4 :day 28)
            :place (s1g / company
                :name (s1n4 / name :op1 "BBC" :op2 "One"))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2h / have-91
    :ARG1 (s2x / person
        :ARG0-of (s2c / 出演-00
            :ARG1 (s2g / individual-person
                :name (s2n3 / name :op1 "格拉斯")
                :ARG1-of (s2i / identity-91
                    :ARG2 (s2d / 人
                        :mod (s2e / ethnic-group
                            :name (s2n4 / name :op1 "戴" :op2 "立克")))
                    :aspect state))
            :aspect performance))
    :ARG2 (s2s / 戏份
        :ARG0-of (s2z / 重-02
            :degree intensifier
            :aspect state))
    :subtraction (s2y / and
        :op1 (s2a / 饰演-01
            :ARG0 (s2t / individual-person
                :name (s2n1 / name :op1 "戴维" :op2 "·" :op3 "田纳特")
                :mod (s2w / 固有))
            :ARG1 (s2b / individual-person
                :name (s2n2 / name :op1 "博士"))
            :aspect performance)
        :op2 (s2k / 扮演-01
            :ARG0 (s2f / individual-person
                :name (s2n5 / name :op1 "费马" :op2 "·" :op3 "阿吉曼"))
            :ARG1 (s2m / individual-person
                :name (s2n6 / name :op1 "马莎" :op2 "·" :op3 "琼斯"))
            :aspect performance))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3r / and
    :op1 (s3j / 继承-01
        :ARG0 (s3a / 集
            :mod (s3a2 / 这))
        :ARG1 (s3s / show
            :name (s3n / name :op1 "戴" :op2 "立克" :op3 "在" :op4 "曼哈顿"))
        :aspect performance)
    :op2 (s3t / 讲述-01
        :ARG0 s3a
        :ARG1 (s3u / and
            :op1 (s3v / 试图-01
                :ARG0 (s3d / ethnic-group
                    :name (s3n2 / name :op1 "戴" :op2 "立克"))
                :ARG1 (s3w / 改造-01
                    :ARG0 s3d
                    :ARG1 (s3h / 人类
                        :quant (s3q0 / 所有))
                    :ARG2 (s3c / 同类
                        :possessor s3d)
                    :instrument (s3i / building
                        :name (s3n3 / name :op1 "帝国大厦"))
                    :aspect process)
                :aspect endeavor)
            :op2 (s3y / 阻止-02
                :ARG0 (s3z / 人
                    :quant (s3z2 / 众))
                :ARG1 (s3p / 阴谋
                    :possessor s3d)
                :manner (s3m / 合作-01
                    :ARG0 (s3x / and
                        :op1 (s3b / individual-person
                            :name (s3n4 / name :op1 "博士"))
                        :op2 (s3q / individual-person
                            :name (s3n5 / name :op1 "琼斯"))))
                :ARG0-of (s3cs / 成功-01
                    :aspect state)
                :aspect performance))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4r / and
    :op1 (s4x / 吸引-02
        :ARG0 (s4b / 集
            :mod (s4c / 这))
        :ARG1 (s4d / 人
            :quant 6970000)
        :ARG2 (s4e / 收看-01
            :ARG0 s4d
            :aspect performance)
        :temporal (s4t / 最终)
        :aspect performance)
    :op2 (s4f / 为主-01
        :ARG0 (s4g / 评价)
        :ARG1 (s4h / and
            :op1 (s4i / 不过)
            :op2 (s4j / 不失))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / 提到-01
    :ARG0 (s5u / 集
        :mod (s5u2 / 上))
    :ARG1 (s5e / 到-01
        :ARG0 (s5x / and
            :op1 (s5b / individual-person
                :name (s5n / name :op1 "博士"))
            :op2 (s5q / individual-person
                :name (s5n2 / name :op1 "琼斯")))
        :ARG1 (s5c / city
            :name (s5n3 / name :op1 "纽约")
            :temporal (s5t / date-entity :year 1930))
        :purpose (s5v / 见证-01
            :ARG0 s5x
            :ARG1 (s5l / 落成-01
                :ARG1 (s5i / building
                    :name (s5n4 / name :op1 "帝国大厦"))
                :aspect performance)
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6x / but-91
    :ARG2 (s6a / 出现-01
        :ARG1 (s6b / 失踪人口
            :quant (s6q / 大量))
        :place (s6c / park
            :name (s6n / name :op1 "中央公园"))
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / 发现-01
    :ARG0 (s7b / individual-person
        :name (s7n / name :op1 "博士"))
    :ARG1 (s7y / and
        :op1 (s7r / 余下-01
            :ARG0 (s7d / ethnic-group
                :name (s7n2 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s7g / 人
                :quant 4
                :ARG1-of (s7i / identity-91
                    :ARG2 (s7p / person
                        :refer-person 3rd
                        :refer-number plural)))
            :temporal (s7h / 后
                :op1 (s7s / show
                    :name (s7n3 / name :op1 "背水一战")))
            :aspect state)
        :op2 (s7e / 逃亡-01
            :ARG0 s7g
            :ARG1 (s7k / 时代
                :mod (s7m / 这))
            :aspect performance))
    :temporal (s7w / 后
        :op1 (s7c / 查明-01
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8r / consecutive
    :op1 (s8a / 掳走-01
        :ARG0 (s8p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s8l / 人类)
        :purpose (s8w / 壮大-01
            :ARG0 s8p
            :ARG1 (s8s / 势力
                :possessor s8p)
            :aspect process)
        :aspect performance)
    :op2 (s8h / 合成-01
        :ARG0 s8p
        :ARG1 (s8k / 人
            :ARG0-of (s8j / 具-01
                :ARG1 (s8z / 智慧)
                :aspect state))
        :result (s8d / 人
            :mod (s8e / ethnic-group
                :name (s8n / name :op1 "戴" :op2 "立克")))
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9r / consecutive
    :op1 (s9a / 改造-01
        :ARG0 (s9p / person
            :refer-person 3rd
            :refer-number plural)
        :ARG1 (s9h / 人类
            :ord (s9o / ordinal-entity :value 1 :unit (s9u / 名))
            :ARG1-of (s9i / identity-91
                :ARG2 (s9g / individual-person
                    :name (s9n / name :op1 "格拉斯")
                    :ARG1-of (s9j / identity-91
                        :ARG2 (s9k / 富商)
                        :aspect state))
                :aspect state))
        :ARG2 (s9d / 人
            :mod (s9e / ethnic-group
                :name (s9n2 / name :op1 "戴" :op2 "立克")))
        :ARG0-of (s9c / 成功-01
            :aspect state)
        :aspect performance)
    :op2 (s9t / 推举-01
        :ARG0 s9p
        :ARG1 s9g
        :ARG2 (s9l / 首领)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10r / have-reason-91
    :ARG1 (s10n / 提倡-01
        :ARG0 (s10g / individual-person
            :name (s10n0 / name :op1 "格拉斯"))
        :ARG1 (s10o / 合为-01
            :ARG1 (s10x / and
                :op1 (s10l / 人类)
                :op2 (s10d / ethnic-group
                    :name (s10n1 / name :op1 "戴" :op2 "立克")))
            :ARG2 (s10y / 一)
            :aspect process)
        :manner (s10z / 极力)
        :aspect performance)
    :ARG2 (s10b / and
        :op1 (s10a / 称-02
            :ARG0 s10g
            :ARG1 (s10f / 感觉-01
                :ARG0 s10g
                :ARG1 (s10t / 体验
                    :mod (s10m0 / 前所未有)
                    :ARG1-of (s10i / identity-91
                        :ARG2 (s10s / 感情))
                    :poss-of (s10k / ethnic-group
                        :name (s10n2 / name :op1 "戴" :op2 "立克")))
                :temporal (s10h / 后
                    :op1 (s10dd / 当上-01
                        :ARG0 s10g
                        :ARG1 (s10e / 人
                            :mod (s10k2 / ethnic-group
                                :name (s10n3 / name :op1 "戴" :op2 "立克")))
                        :aspect performance))
                :aspect state)
            :aspect performance)
        :op2 (s10m / 认为-02
            :ARG0 s10g
            :ARG1 (s10c / have-condition-91
                :ARG1 (s10w / 拥有-01
                    :ARG0 s10d
                    :ARG1 s10s
                    :aspect state)
                :ARG2 (s10j / 进步-01
                    :ARG0 s10d
                    :mod (s10q / 真正)
                    :aspect process))
            :aspect state)))

# ::snt 11
# sentence level graph:
(s11a / 打算-01
    :ARG0 (s11p / person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s11h / 合成-01
        :ARG0 s11p
        :ARG1 (s11b / 人
            :example (s11x / and
                :op1 (s11q / individual-person
                    :name (s11n / name :op1 "琼斯"))
                :op2 (s11e / 等)))
        :result (s11d / 人
            :mod (s11k / ethnic-group
                :name (s11n2 / name :op1 "戴" :op2 "立克")))
        :aspect process)
    :reason (s11t / thing)
    :aspect endeavor)

# ::snt 12
# sentence level graph:
(s12r / and
    :op1 (s12a / 同意-01
        :ARG0 (s12b / individual-person
            :name (s12n / name :op1 "博士"))
        :polarity -
        :aspect state)
    :op2 (s12u / 利用-01
        :ARG0 s12b
        :ARG1 (s12x / 协助-02
            :ARG0 s12b
            :ARG1 (s12z / 人
                :quant (s12q / 众))
            :ARG2 (s12y / 逃走-01
                :ARG0 s12z
                :aspect process)
            :aspect endeavor)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13r / and
    :op1 (s13a / 回到-01
        :ARG0 (s13x2 / and
            :op1 (s13b / individual-person
                :name (s13n / name :op1 "博士"))
            :op2 (s13c / individual-person
                :name (s13n2 / name :op1 "琼斯")))
        :ARG1 (s13v / city-district
            :name (s13n3 / name :op1 "胡佛" :op2 "村"))
        :aspect performance)
    :op2 (s13g / 告诉-01
        :ARG0 s13x2
        :ARG2 (s13s / individual-person
            :name (s13n4 / name :op1 "所罗门"))
        :ARG1 (s13f / 发动-01
            :ARG0 (s13d / ethnic-group
                :name (s13n5 / name :op1 "戴" :op2 "立克"))
            :ARG1 (s13j / 袭击-01
                :quant 1
                :unit (s13u / 场)
                :aspect process)
            :aspect process)
        :aspect performance)
    :op3 (s13x / but-91
        :ARG2 (s13m / 认为-02
            :ARG0 s13s
            :ARG1 (s13h / 化解-01
                :ARG1 (s13w / 危机
                    :mod (s13y / 这场))
                :manner (s13q / 谈判-01
                    :aspect process)
                :aspect process)
            :aspect state)))

# ::snt 14
# sentence level graph:
(s14c / contrast-91
    :ARG1 (s14k / 杀害-01
        :ARG0 (s14e / ethnic-group
            :name (s14n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s14h / person
            :refer-person 3rd
            :refer-number singular)
        :manner (s14m / 不料)
        :aspect performance)
    :ARG2 (s14d / 带到-01
        :ARG0 (s14f / ethnic-group
            :name (s14n2 / name :op1 "戴" :op2 "立克")
            :mod (s14y / 一众))
        :ARG1 (s14b / individual-person
            :name (s14n3 / name :op1 "博士"))
        :ARG2 (s14s / 实验室
            :quant 1
            :unit (s14u / 个)
            :place (s14i / building
                :name (s14n4 / name :op1 "帝国大厦")))
        :manner (s14z / 指令
            :possessor (s14g / individual-person
                :name (s14n5 / name :op1 "格拉斯")))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15r / and
    :op1 (s15a / 游说-01
        :ARG0 (s15n / individual-person
            :name (s15n0 / name :op1 "格拉斯"))
        :ARG1 (s15o / individual-person
            :name (s15n1 / name :op1 "博士"))
        :ARG2 (s15p / 计划
            :mod (s15m / 合成))
        :aspect activity)
    :op2 (s15b / 退而求其次-01
        :ARG0 s15n
        :aspect performance)
    :op3 (s15c / 指-02
        :ARG0 s15n
        :ARG1 (s15d / and
            :op1 (s15e / 到-01
                :ARG0 (s15q / person
                    :refer-person 3rd
                    :refer-number plural)
                :companion (s15w / 人
                    :mod (s15k / ethnic-group
                        :name (s15n2 / name :op1 "戴" :op2 "立克")))
                :ARG1 (s15x / 星球
                    :quant 1
                    :unit (s15u / 个)
                    :mod (s15y / 新))
                :purpose (s15f / 重过-00
                    :ARG0 s15q
                    :ARG1 (s15z / 新生)
                    :aspect process)
                :aspect process)
            :op2 (s15g / 改掉-00
                :ARG0 s15q
                :ARG1 (s15h / 惯性
                    :mod (s15i / 入侵)
                    :mod (s15j / 杀戮))
                :aspect process))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16r / and
    :op1 (s16a / 同意-01
        :ARG0 (s16o / individual-person
            :name (s16n / name :op1 "博士"))
        :aspect performance)
    :op2 (s16b / 协助-02
        :ARG0 s16o
        :ARG1 (s16g / individual-person
            :name (s16n2 / name :op1 "格拉斯"))
        :ARG2 (s16c / 注入-01
            :ARG0 s16g
            :ARG1 (s16d / DNA
                :possessor (s16k / ethnic-group
                    :name (s16n3 / name :op1 "戴" :op2 "立克")))
            :ARG2 (s16h / 人
                :mod (s16p / planet
                    :name (s16n4 / name :op1 "地球"))
                :ARG0-of (s16s / 死-01
                    :aspect state)
                :ARG1-of (s16i / identity-91
                    :ARG2 (s16t / person
                        :refer-person 3rd
                        :refer-number plural)))
            :cause-of (s16m / 成为-01
                :ARG1 s16t
                :ARG2 (s16w / 人
                    :mod (s16x / ethnic-group
                        :name (s16n5 / name :op1 "戴" :op2 "立克")))
                :aspect process)
            :aspect process)
        :aspect endeavor))

# ::snt 17
# sentence level graph:
(s17a / 解释-01
    :ARG0 (s17g / individual-person
        :name (s17n / name :op1 "格拉斯"))
    :ARG1 (s17h / have-reason-91
        :ARG1 (s17y / and
            :op1 (s17b / 建立-01
                :ARG0 (s17q / person
                    :refer-person 3rd
                    :refer-number plural)
                :ARG1 (s17d / building
                    :name (s17n2 / name :op1 "帝国大厦"))
                :place (s17c / city
                    :name (s17n3 / name :op1 "纽约市"))
                :manner (s17s / 身份
                    :ARG1-of (s17i2 / identity-91
                        :ARG2 (s17o / 业主)))
                :aspect performance)
            :op2 (s17i / 安装-01
                :ARG0 s17q
                :ARG1 (s17r / 接收器
                    :quant 1
                    :unit (s17u / 个)
                    :mod (s17m / 特别))
                :place (s17t / 天台)
                :purpose (s17w / 以待-01
                    :ARG0 s17q
                    :ARG1 (s17v / 变成-01
                        :ARG1 (s17l / 人类
                            :mod (s17k / 这些))
                        :ARG2 (s17p / 人
                            :mod (s17e2 / ethnic-group
                                :name (s17n4 / name :op1 "戴" :op2 "立克")))
                        :temporal (s17x / 后
                            :op1 (s17z / temporal-quantity
                                :quant (s17z2 / 十多)
                                :unit (s17z3 / 分钟)))
                        :temporal (s17j / 活跃-01
                            :ARG0 (s17h2 / 耀斑)
                            :degree intensifier
                            :aspect state)
                        :aspect process)
                    :aspect state)
                :aspect performance))
        :ARG2 (s17n5 / 需要-01
            :ARG0 (s17e / 基因工程
                :mod (s17f / 这))
            :ARG1 (s17ny / 能源
                :quant (s17nq / 大量))
            :aspect state))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18r / and
    :op1 (s18a / 完成-01
        :ARG1 (s18g / 基因工程)
        :temporal (s18t / 时
            :mod (s18m / 这))
        :aspect performance)
    :op2 (s18d / 等待-01
        :ARG0 (s18p / 人
            :quant (s18q / 众))
        :ARG1 (s18l / 来临-01
            :ARG1 (s18h / 耀斑)
            :aspect process)
        :aspect activity)
    :op3 (s18f / 发现-01
        :ARG0 (s18i / individual-person
            :name (s18n / name :op1 "格拉斯"))
        :ARG1 (s18x / 异常-01
            :ARG0 (s18j / 基因)
            :aspect state)
        :manner (s18z / 忽然)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19r / have-reason-91
    :ARG1 (s19y / implicit-predicate)
    :ARG2 (s19a / and
        :op1 (s19b / 产生-01
            :ARG0 (s19o / ethnic-group
                :name (s19n / name :op1 "戴" :op2 "立克")
                :mod (s19w0 / 其余))
            :ARG1 (s19c / 怀疑-01
                :ARG0 s19o
                :ARG1 (s19p / individual-person
                    :name (s19n2 / name :op1 "格拉斯"))
                :aspect state)
            :aspect performance)
        :op2 (s19d / 认为-02
            :ARG0 s19o
            :ARG1 (s19x / and
                :op1 (s19e / have-mod-91
                    :ARG1 (s19q / 态度
                        :possessor s19p)
                    :ARG2 (s19u / 软
                        :mod (s19v / 偏))
                    :aspect state)
                :op2 (s19f / 格格不入-01
                    :ARG0 s19p
                    :ARG1 (s19w / 作风
                        :possessor (s19k / ethnic-group
                            :name (s19n3 / name :op1 "戴" :op2 "立克"))
                        :mod (s19t / 过去))
                    :aspect state))
            :aspect state)
        :op3 (s19g / 动-01
            :ARG0 s19o
            :ARG1 (s19s / 手脚)
            :place (s19z / 工程)
            :cause-of (s19h / 变成-01
                :ARG1 (s19l / 人类)
                :ARG2 (s19m / ethnic-group
                    :name (s19n4 / name :op1 "戴" :op2 "立克"))
                :manner (s19j / 直接)
                :aspect process)
            :aspect performance)))

# ::snt 20
# sentence level graph:
(s20a / 制伏-00
    :ARG0 (s20p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s20g / individual-person
        :name (s20n / name :op1 "格拉斯"))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21c / contrast-91
    :ARG2 (s21r / consecutive
        :op1 (s21a / 明白-01
            :ARG0 (s21j / individual-person
                :name (s21n / name :op1 "琼斯"))
            :ARG1 (s21b / 指示-02
                :ARG0 (s21p / individual-person
                    :name (s21n2 / name :op1 "博士"))
                :ARG2 (s21s / person
                    :refer-person 3rd
                    :refer-number singular)
                :place (s21h / city-district
                    :name (s21n3 / name :op1 "胡佛" :op2 "村"))
                :temporal (s21t0 / 此前)
                :aspect performance)
            :temporal (s21z / 终于)
            :aspect performance)
        :op2 (s21d / 走到-01
            :ARG0 (s21x / and
                :op1 s21j
                :op2 (s21t / individual-person
                    :name (s21n4 / name :op1 "塔罗" :op2 "拉")))
            :ARG1 (s21v / 天台
                :part-of (s21i / building
                    :name (s21n5 / name :op1 "帝国大厦")))
            :aspect performance)))

# ::snt 22
# sentence level graph:
(s22r / consecutive
    :op1 (s22a / 赶到-01
        :ARG0 (s22p / individual-person
            :name (s22n / name :op1 "博士"))
        :ARG1 (s22v / 天台)
        :temporal (s22m / 时
            :mod (s22m2 / 这))
        :aspect performance)
    :op2 (s22b / 试图-01
        :ARG0 s22p
        :ARG1 (s22c / 拆走-01
            :ARG0 s22p
            :ARG1 (s22j / 接收器
                :mod (s22k / 那))
            :aspect process)
        :aspect endeavor)
    :op3 (s22d / 击-01
        :ARG0 (s22l / 闪电)
        :ARG1 s22p
        :result (s22e / 昏倒-01
            :ARG0 s22p
            :aspect performance)
        :substitute (s22f / 成功-01
            :ARG0 s22p
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23r / consecutive
    :op1 (s23a / 派出-01
        :ARG0 (s23k / ethnic-group
            :name (s23n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s23n2 / 奴隶
            :mod (s23z / 猪))
        :ARG2 (s23b / 试图-01
            :ARG0 s23n2
            :ARG1 (s23c / 杀掉-01
                :ARG0 s23n2
                :ARG1 (s23p / individual-person
                    :name (s23n3 / name :op1 "博士"))
                :aspect process)
            :aspect endeavor)
        :temporal (s23t / 此时)
        :aspect performance)
    :op2 (s23d / 幸免于难-01
        :ARG1 s23p
        :manner (s23e / 相救-00
            :ARG0 (s23j / individual-person
                :name (s23n4 / name :op1 "琼斯"))
            :ARG1 s23p
            :aspect performance)
        :aspect performance))

# ::snt 24
# sentence level graph:
(s24r / consecutive
    :op1 (s24a / 醒来-01
        :ARG0 (s24p / individual-person
            :name (s24n / name :op1 "博士"))
        :temporal (s24t / 后
            :op1 (s24u / 不久))
        :aspect performance)
    :op2 (s24b / 意识-01
        :ARG0 s24p
        :ARG1 (s24c / 改造-01
            :ARG1 (s24h / 人
                :mod (s24m / 人们))
            :ARG2 (s24k / 人
                :mod (s24e / ethnic-group
                    :name (s24n2 / name :op1 "戴" :op2 "立克")))
            :aspect performance)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25h / have-reason-91
    :ARG1 (s25c / 诱使-00
        :ARG0 (s25p / individual-person
            :name (s25n / name :op1 "博士"))
        :ARG1 (s25k / ethnic-group
            :name (s25n2 / name :op1 "戴" :op2 "立克"))
        :ARG2 (s25d / 来到-01
            :ARG0 s25k
            :ARG1 (s25t / 剧院
                :ARG1-of (s25e / 工作-01
                    :ARG0 (s25r / individual-person
                        :name (s25n3 / name :op1 "塔罗" :op2 "拉"))
                    :aspect activity))
            :aspect process)
        :aspect endeavor)
    :ARG2 (s25a / 深信-01
        :ARG0 s25p
        :ARG1 (s25b / 改造-01
            :ARG0 s25k
            :ARG1 (s25l / 人类
                :quant (s25q / 更多))
            :aspect process)
        :aspect state))

# ::snt 26
# sentence level graph:
(s26r / and
    :op1 (s26a / 试图-01
        :ARG0 (s26k / ethnic-group
            :name (s26n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s26b / 杀死-01
            :ARG0 s26k
            :ARG1 (s26p / individual-person
                :name (s26n2 / name :op1 "博士"))
            :aspect process)
        :temporal (s26t / 后
            :op1 (s26c / 发现-01
                :ARG0 s26k
                :ARG1 (s26z / 踪影
                    :possessor s26p)
                :aspect performance))
        :aspect endeavor)
    :op2 (s26d / 救-01
        :ARG0 (s26g / individual-person
            :name (s26n3 / name :op1 "格拉斯"))
        :ARG1 s26p
        :manner (s26m / 舍身取命-00)
        :frequency (s26f / rate-entity-91 :ARG1 1)
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27r / and
    :op1 (s27a / 让-02
        :ARG0 (s27k / ethnic-group
            :name (s27n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s27l / ethnic-group
            :name (s27n2 / name :op1 "戴" :op2 "立克")
            :ARG1-of (s27c / 改造-01
                :temporal (s27z / 刚)
                :aspect performance))
        :ARG2 (s27b / 攻击-01
            :ARG0 s27l
            :ARG1 (s27p / individual-person
                :name (s27n3 / name :op1 "博士"))
            :aspect process)
        :aspect performance)
    :op2 (s27x / but-91
        :ARG2 (s27y / and
            :op1 (s27d / 服从-01
                :ARG0 (s27t / person
                    :refer-person 3rd
                    :refer-number plural)
                :ARG1 (s27i / 指令)
                :polarity -
                :aspect state)
            :op2 (s27e / 开火-01
                :ARG0 s27t
                :ARG1 (s27m / ethnic-group
                    :name (s27n4 / name :op1 "戴" :op2 "立克"))
                :aspect performance))))

# ::snt 28
# sentence level graph:
(s28h / have-reason-91
    :ARG1 (s28i / implicit-predicate)
    :ARG2 (s28a / 加入-01
        :ARG0 (s28p / individual-person
            :name (s28n / name :op1 "博士"))
        :ARG1 (s28g0 / 基因
            :possessor (s28l / 领主
                :mod (s28m / 时间)))
        :manner (s28z / 悄悄地)
        :temporal (s28b / 协助-02
            :ARG0 s28p
            :ARG1 (s28g / individual-person
                :name (s28n2 / name :op1 "格拉斯"))
            :ARG2 (s28c / 进入-01
                :ARG0 s28g
                :ARG1 (s28e0 / 基因工程)
                :aspect performance)
            :aspect endeavor)
        :cause-of (s28d / have-91
            :ARG1 (s28k / ethnic-group
                :name (s28n3 / name :op1 "戴" :op2 "立克")
                :ARG1-of (s28e / 改造-01
                    :aspect performance))
            :ARG2 (s28y / 意识
                :mod (s28x / 反抗))
            :aspect state)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29r / consecutive
    :op1 (s29a / 不敌-01
        :ARG0 (s29k / ethnic-group
            :name (s29n / name :op1 "戴" :op2 "立克"))
        :ARG1 (s29e / 袭击-01
            :ARG0 (s29h / 火力
                :mod (s29i / 强劲))
            :aspect performance)
        :aspect performance)
    :op2 (s29b / 全军覆没-01
        :ARG0 s29k
        :mod (s29j / 几乎)
        :aspect performance)
    :op3 (s29c / 决定-01
        :ARG0 (s29t / 台
            :quant 1
            :ARG0-of (s29f / 硕果仅存-01
                :aspect state))
        :ARG1 (s29d / 逃到-01
            :ARG0 s29t
            :ARG1 (s29s / 时空
                :mod (s29m / 别)
                :quant 1
                :unit (s29u / 个))
            :aspect process)
        :aspect performance))

# ::snt 30
# sentence level graph:
(s30r / consecutive
    :op1 (s30a / 道别-01
        :ARG0 (s30x / and
            :op1 (s30p / individual-person
                :name (s30n / name :op1 "博士"))
            :op2 (s30q / individual-person
                :name (s30n2 / name :op1 "钟斯")))
        :ARG1 (s30l / 人
            :example (s30y / and
                :op1 (s30l2 / individual-person
                    :name (s30n3 / name :op1 "培" :op2 "罗拉"))
                :op2 (s30e / 等)))
        :aspect performance)
    :op2 (s30b / 回到-01
        :ARG0 s30x
        :ARG1 (s30s0 / 底部
            :part-of (s30s / work-of-art
                :name (s30n4 / name :op1 "自由" :op2 "神像")))
        :aspect performance)
    :op3 (s30c / 乘坐-01
        :ARG0 s30x
        :ARG1 (s30t / ship
            :name (s30n5 / name :op1 "TARDIS"))
        :aspect performance)
    :op4 (s30d / 离开-01
        :ARG0 s30x
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31r / and
    :op1 (s31a / identity-91
        :ARG1 (s31j / 集
            :mod (s31m / 这))
        :ARG2 (s31b / 改造-01
            :ARG0 (s31k / ethnic-group
                :name (s31n / name :op1 "戴" :op2 "立克"))
            :ARG1 (s31l / 人类)
            :ARG2 (s31c0 / 同类)
            :ord (s31o / ordinal-entity :value 1 :unit (s31u / 次))
            :aspect performance)
        :polarity -
        :aspect state)
    :op2 (s31c / have-91
        :ARG1 s31k
        :ARG2 (s31p / 计划
            :mod (s31q / 此))
        :place (s31s / show
            :name (s31n2 / name :op1 "背水一战"))
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / 目睹-01
    :ARG1 (s32b / 成为-01
        :ARG1 (s32c / individual-person
            :name (s32n / name :op1 "克拉拉" :op2 "·" :op3 "奥" :op4 "斯瓦尔德")
            :ARG1-of (s32i / identity-91
                :ARG2 (s32f / 女子
                    :mod (s32g / 神秘))))
        :ARG2 (s32d / ethnic-group
            :name (s32n2 / name :op1 "戴" :op2 "立克"))
        :aspect performance)
    :place (s32e / 集
        :quant 1
        :part-of (s32h / 系列
            :ord (s32o / ordinal-entity :value 8)))
    :manner (s32m / 亲眼)
    :aspect performance)

# ::snt 33
# sentence level graph:
(s33r / and
    :op1 (s33a / identity-91
        :ARG1 (s33j / 集
            :mod (s33m / 这))
        :ARG2 (s33v / 剧集
            :ord (s33o / ordinal-entity :value 1 :unit (s33u / 部))
            :mod (s33s / show
                :name (s33n / name :op1 "异世" :op2 "奇人"))
            :ARG0-of (s33d / 为-02
                :ARG1 (s33b0 / 背景)
                :ARG2 (s33i / building
                    :name (s33n2 / name :op1 "帝国大厦"))
                :aspect state))
        :polarity -
        :aspect state)
    :op2 (s33b / 到-01
        :ARG0 (s33p / person
            :refer-person 3rd
            :refer-number singular)
        :ARG1 s33i
        :temporal (s33y / date-entity :year 1966)
        :place (s33w / show
            :name (s33n3 / name :op1 "追捕"))
        :aspect performance)
    :op3 (s33c / identity-91
        :ARG1 (s33h / 对手
            :possessor s33p)
        :ARG2 (s33k / ethnic-group
            :name (s33n4 / name :op1 "戴" :op2 "立克"))
        :aspect state))

# ::snt 34
# sentence level graph:
(s34r / and
    :op1 (s34b / 问-01
        :ARG0 (s34t / individual-person
            :name (s34n / name :op1 "塔罗" :op2 "拉"))
        :ARG2 (s34j / individual-person
            :name (s34n2 / name :op1 "琼斯"))
        :ARG1 (s34c / 认识-01
            :ARG0 s34j
            :ARG1 (s34p / individual-person
                :name (s34n3 / name :op1 "博士"))
            :manner (s34u / umr-unknown)
            :aspect state)
        :temporal (s34a / 闲聊-01
            :ARG0 (s34x / and
                :op1 s34t
                :op2 s34j)
            :aspect activity)
        :aspect performance)
    :op2 (s34d / 指-02
        :ARG0 s34j
        :ARG1 (s34e / 相识-01
            :ARG0 (s34y / person
                :refer-person 3rd
                :refer-number plural)
            :place (s34h / facility
                :name (s34n4 / name :op1 "医院"))
            :ARG1-of (s34g / identity-91
                :ARG2 (s34z / 事
                    :ARG1-of (s34f / 相遇-01
                        :ARG0 (s34w / 人
                            :quant 2)
                        :ord (s34o / ordinal-entity :value 1 :unit (s34q / 次))
                        :place (s34s / show
                            :name (s34n5 / name :op1 "史密斯" :op2 "与" :op3 "琼斯"))
                        :aspect performance)))
            :aspect performance)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35r / and
    :op1 (s35a / 编写-01
        :ARG0 (s35m / individual-person
            :name (s35n / name :op1 "史蒂芬" :op2 "·" :op3 "莫法特"))
        :ARG1 (s35j / 剧本
            :part-of (s35s / show
                :name (s35n2 / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化")))
        :temporal (s35t / 原本)
        :aspect performance)
    :op2 (s35x / but-91
        :ARG2 (s35y / and
            :op1 (s35b / 出任-01
                :ARG0 s35m
                :ARG1 (s35e / 编剧
                    :ARG3-of (s35h / have-org-role-92
                        :ARG2 (s35q / show
                            :name (s35n3 / name :op1 "眨眼"))))
                :temporal (s35w / 后来)
                :aspect state)
            :op2 (s35c / 交由-01
                :ARG1 (s35k / 剧本
                    :part-of (s35z / 集
                        :mod (s35z2 / 这)))
                :ARG2 (s35i / implicit-argument)
                :aspect performance))))

# ::snt 36
# sentence level graph:
(s36r / and
    :op1 (s36a / 安排-01
        :ARG1 (s36b / 设在-01
            :ARG1 (s36g / 背景
                :part-of (s36j / 集
                    :mod (s36m / 这)))
            :ARG2 (s36y / date-entity :year 1930)
            :aspect state)
        :manner (s36t / 特意)
        :aspect performance)
    :op2 (s36c / have-reason-91
        :ARG1 (s36f / 认为-02
            :ARG0 (s36w / individual-person
                :name (s36n / name :op1 "戴维斯"))
            :ARG1 (s36k / 吸引-01
                :ARG0 (s36h / 制作-01
                    :ARG1 (s36i0 / 剧集
                        :ARG0-of (s36i / 有关-01
                            :ARG2 (s36z / 凡
                                :mod (s36z2 / 过)))))
                :ARG1 (s36l / 目光
                    :possessor (s36o / 观众))
                :aspect process)
            :aspect state)
        :ARG2 (s36d / 认为-02
            :ARG0 s36w
            :ARG1 (s36e / 侧重于-01
                :ARG0 (s36p / 系列
                    :quant 2
                    :mod (s36q / 过去))
                :ARG1 (s36u / and
                    :op1 (s36v / 当代)
                    :op2 (s36x / 未来))
                :degree intensifier
                :aspect state)
            :aspect state)))

# ::snt 37
# sentence level graph:
(s37r / and
    :op1 (s37a / 观看-01
        :ARG0 (s37l / individual-person
            :name (s37n / name :op1 "雷娜"))
        :ARG1 (s37f / 电影
            :mod (s37g / 怪兽)
            :mod (s37h / 旧时)
            :ARG0-of (s37b / 包括-01
                :ARG1 (s37w / work-of-art
                    :name (s37n2 / name :op1 "科学" :op2 "怪人")
                    :ARG1-of (s37c / 上映-01
                        :temporal (s37y / date-entity :year 1931)
                        :aspect performance))
                :aspect state))
        :manner (s37t / 特意)
        :reason (s37z / thing)
        :aspect performance)
    :op2 (s37d / 让-02
        :ARG0 (s37q / thing)
        :ARG1 s37l
        :ARG2 (s37e / 为-02
            :ARG1 (s37k / 背景
                :mod (s37m / 时代)
                :part-of (s37j / 集
                    :mod (s37j2 / 这)))
            :ARG2 (s37x / date-entity :era (s37v / 大萧条))
            :temporal (s37u / 最终)
            :aspect performance)
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38a / have-91
    :ARG1 (s38x / and
        :op1 (s38c / 初稿
            :part-of (s38j / 集
                :mod (s38m / 这)))
        :op2 (s38d / 剧本
            :mod (s38e / 最终)
            :part-of s38j))
    :ARG2 (s38o / 出入
        :quant (s38q / 不少))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39e / have-example-91
    :ARG1 (s39i / implicit-predicate)
    :ARG2 (s39x / and
        :op1 (s39a / 打算-01
            :ARG0 (s39l / individual-person
                :name (s39n / name :op1 "雷娜"))
            :ARG1 (s39b / 设在-01
                :ARG0 s39l
                :ARG1 (s39g / 背景)
                :ARG2 (s39q / 内
                    :op1 (s39u / 酒吧))
                :aspect process)
            :temporal (s39t / 起初)
            :aspect endeavor)
        :op2 (s39c / but-91
            :ARG2 (s39d / 认为-02
                :ARG0 (s39w / individual-person
                    :name (s39n2 / name :op1 "拉塞尔" :op2 "·" :op3 "T" :op4 "·" :op5 "戴维斯")
                    :ARG1-of (s39h0 / have-org-role-92
                        :ARG2 (s39j / 剧集)
                        :ARG3 (s39y / and
                            :op1 (s39z / 人
                                :mod (s39z1 / 执行)
                                :ARG0-of (s39z2 / 制作-01
                                    :aspect habitual))
                            :op2 (s39z3 / 编剧
                                :mod (s39z4 / 总)))))
                :ARG1 (s39f / 相符-01
                    :ARG0 (s39p / 风格
                        :part-of (s39m / 爵士乐
                            :ARG1-of (s39r / 播出-01
                                :place s39u
                                :aspect habitual)))
                    :ARG1 (s39s / 剧情)
                    :polarity -
                    :aspect state)
                :aspect state))
        :op3 (s39h / 改为-01
            :ARG0 s39l
            :ARG1 s39g
            :ARG2 (s39v / city-district
                :name (s39n3 / name :op1 "胡佛" :op2 "村"))
            :temporal (s39k / 最终)
            :aspect performance)))

# ::snt 40
# sentence level graph:
(s40a / 删除-01
    :ARG1 (s40p / 情节
        :ARG1-of (s40i / identity-91
            :ARG2 (s40b / 发现-01
                :ARG0 (s40r / individual-person
                    :name (s40n / name :op1 "塔罗" :op2 "拉"))
                :ARG1 (s40c0 / 笼子
                    :quant 1
                    :unit (s40u / 个)
                    :ARG1-of (s40c / 装满-01
                        :ARG2 (s40f / 失败品
                            :mod (s40e / 实验
                                :mod (s40d / 改造-01
                                    :ARG2 (s40k / ethnic-group
                                        :name (s40n2 / name :op1 "戴" :op2 "立克" :op3 "人")))))
                        :aspect state))
                :place (s40g / building
                    :name (s40n3 / name :op1 "帝国大厦"))
                :aspect performance)))
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41a / 取景-01
    :ARG1 (s41j / 镜头
        :quant (s41q / 大部份)
        :part-of (s41m / 集
            :mod (s41m2 / 这)))
    :place (s41c / city
        :name (s41n / name :op1 "纽约")
        :ARG0-of (s41b / 包括-01
            :ARG1 (s41x / and
                :op1 (s41p / park
                    :name (s41n2 / name :op1 "中央公园"))
                :op2 (s41i / building
                    :name (s41n3 / name :op1 "帝国大厦"))
                :op3 (s41s / work-of-art
                    :name (s41n4 / name :op1 "自由" :op2 "神像")))
            :aspect state))
    :aspect habitual)

# ::snt 42
# sentence level graph:
(s42a / 完成-01
    :ARG0 (s42g / individual-person
        :name (s42n / name :op1 "占士" :op2 "·" :op3 "史唐")
        :ARG1-of (s42i / identity-91
            :ARG2 (s42d / 导演)))
    :ARG1 (s42b / 拍摄-01
        :ARG1 (s42e / 外景
            :quant (s42q / 所有))
        :aspect performance)
    :duration (s42t / temporal-quantity
        :quant 3
        :unit (s42u / 天)
        :mod (s42m / 只))
    :concession (s42c / 众多-01
        :ARG0 (s42p / 地点
            :purpose (s42f / 拍摄-01
                :aspect habitual))
        :aspect state)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43r / and
    :op1 (s43a / 取景-01
        :ARG1 (s43k / 其余
            :part (s43j / 镜头))
        :place (s43c0 / country
            :name (s43n / name :op1 "英国"))
        :aspect habitual)
    :op2 (s43b / 充当-01
        :ARG0 (s43p / park
            :name (s43n2 / name :op1 "布特" :op2 "公园")
            :ARG0-of (s43c / 位于-01
                :ARG1 (s43y / city
                    :name (s43n3 / name :op1 "卡迪夫"))
                :aspect state))
        :ARG1 (s43h / city-district
            :name (s43n4 / name :op1 "胡佛" :op2 "村"))
        :aspect state)
    :op3 (s43d / 拍摄-01
        :ARG1 (s43t / 剧院)
        :place (s43z / city
            :name (s43n5 / name :op1 "朗" :op2 "达喀尔嫩" :op3 "塔夫"))
        :aspect habitual))

# ::snt 44
# sentence level graph:
(s44a / 修改-01
    :ARG1 (s44e / 距离-01
        :ARG1 (s44s / 之间
            :op1 (s44g / 地标
                :quant (s44q / 一些)))
        :aspect state)
    :reason (s44c / 考虑-01
        :ARG1 (s44d / 需要-01
            :ARG0 (s44p / 剧情)
            :aspect state)
        :aspect performance)
    :concession (s44b / 实景拍摄-00
        :ARG1 (s44j / 集
            :mod (s44m / 这))
        :place (s44u / country
            :name (s44n / name :op1 "美国"))
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45e / have-example-91
    :ARG1 (s45i0 / implicit-predicate)
    :ARG2 (s45c / contrast-91
        :ARG1 (s45a / 看到-01
            :ARG1 (s45z / 正面
                :part-of (s45i / building
                    :name (s45n / name :op1 "帝国大厦")))
            :place (s45h / city-district
                :name (s45n2 / name :op1 "胡佛" :op2 "村"))
            :manner (s45q / 清楚)
            :aspect state)
        :ARG2 (s45f / have-reason-91
            :ARG1 (s45b / 错-01
                :ARG0 (s45s / 设定
                    :mod (s45t / 这))
                :aspect state)
            :ARG2 (s45d / 距离-01
                :ARG0 (s45x / and
                    :op1 (s45p / park
                        :name (s45n3 / name :op1 "中央公园"))
                    :op2 (s45j / 大厦
                        :mod (s45k / 这)))
                :ARG1 (s45l / 左右
                    :op1 (s45m / distance-quantity
                        :quant 2
                        :unit (s45u / 公里)))
                :aspect state))))

# ::snt 46
# sentence level graph:
(s46r / and
    :op1 (s46a / 有限-01
        :ARG0 (s46d / 距离
            :mod (s46x / and
                :op1 (s46s / work-of-art
                    :name (s46n / name :op1 "自由" :op2 "神像"))
                :op2 (s46i / building
                    :name (s46n2 / name :op1 "帝国大厦")))
            :place (s46j / 剧中))
        :degree intensifier
        :aspect state)
    :op2 (s46x2 / but-91
        :ARG2 (s46b / 距离-01
            :ARG1 (s46l / 两者)
            :ARG2 (s46m / distance-quantity
                :quant 8
                :unit (s46u / 公里))
            :aspect state)))

# ::snt 47
# sentence level graph:
(s47a / 遇到-01
    :ARG0 (s47p / 过程
        :topic (s47b / 拍摄-01
            :ARG1 (s47j / 集
                :mod (s47m / 这))
            :aspect habitual))
    :ARG1 (s47o / 障碍
        :quant (s47q / 一些))
    :aspect performance)

# ::snt 48
# sentence level graph:
(s48e / exist-91
    :ARG1 (s48p / 问题
        :topic (s48j / 经费)
        :ARG1-of (s48i / identity-91
            :ARG2 (s48r / and
                :op1 (s48a / 打算-01
                    :ARG0 (s48l / individual-person
                        :name (s48n / name :op1 "雷娜"))
                    :ARG1 (s48b / 停泊-01
                        :ARG0 s48l
                        :ARG1 (s48t / ship
                            :name (s48n2 / name :op1 "TARDIS"))
                        :place (s48w / 屋顶
                            :part-of (s48h / theater
                                :name (s48n3 / name :op1 "百老汇" :op2 "剧院")))
                        :aspect process)
                    :temporal (s48z / 原先)
                    :aspect endeavor)
                :op2 (s48x / but-91
                    :ARG2 (s48c / 改-01
                        :ARG0 s48l
                        :ARG1 (s48y / 地点)
                        :ARG2 (s48s0 / 之下
                            :op1 (s48s / work-of-art
                                :name (s48n4 / name :op1 "自由" :op2 "神像")))
                        :reason (s48d / 考虑-01
                            :ARG1 (s48f / 有限-01
                                :ARG0 (s48g / 资金)
                                :aspect state)
                            :aspect performance)
                        :aspect performance)))
            :aspect state))
    :aspect state)

# ::snt 49
# sentence level graph:
(s49e / exist-91
    :ARG1 (s49p / 问题
        :topic (s49q / 道具)
        :ARG1-of (s49i / identity-91
            :ARG2 (s49a / 发现-01
                :ARG0 (s49j / 剧组)
                :ARG1 (s49b / 准备-01
                    :ARG0 s49j
                    :ARG1 (s49h / 手套
                        :mod (s49m / 特制)
                        :possessor (s49g / individual-person
                            :name (s49n / name :op1 "格拉斯")))
                    :polarity -
                    :aspect performance)
                :temporal (s49t / 直到
                    :op1 (s49u / 前一刻
                        :op1 (s49c / 拍摄-01
                            :aspect process)))
                :aspect performance)))
    :aspect state)

# ::snt 50
# sentence level graph:
(s50a / 要求-01
    :ARG0 (s50j / 剧组)
    :ARG1 (s50y / 演员)
    :ARG2 (s50b / 戴上-01
        :ARG0 s50y
        :ARG1 (s50h / 手套
            :material (s50m / 皮制)
            :ARG1-of (s50d / 专用-01
                :ARG2 (s50z / 烧焊)
                :aspect state))
        :aspect process)
    :purpose (s50c / 解决-01
        :ARG0 s50j
        :ARG1 (s50p / 问题
            :mod (s50q / 这))
        :aspect process)
    :aspect performance)

# ::snt 51
# sentence level graph:
(s51e / exist-91
    :ARG1 (s51p0 / 难题
        :topic (s51f / 拍摄-01
            :aspect habitual)
        :ARG1-of (s51i / identity-91
            :ARG2 (s51b / 被迫-01
                :ARG1 (s51a / 延迟-01
                    :ARG1 (s51c / 拍摄-01
                        :ARG1 (s51h / 幕
                            :mod (s51m / 其中)
                            :quant 1
                            :place (s51p / park
                                :name (s51n / name :op1 "中央公园")))
                        :aspect performance)
                    :aspect performance)
                :reason (s51d / 不足-01
                    :ARG0 (s51l / 光线)
                    :aspect state)
                :aspect performance)))
    :aspect state)

# ::snt 52
# sentence level graph:
(s52r / and
    :op1 (s52a / 首播-01
        :ARG1 (s52s / show
            :name (s52n / name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))
        :temporal (s52t / date-entity :year 2007 :month 4 :day 28)
        :place (s52c / company
            :name (s52n2 / name :op1 "BBC" :op2 "One"))
        :aspect performance)
    :op2 (s52b / 吸引-02
        :ARG0 (s52j / 集
            :mod (s52m / 这))
        :ARG1 (s52h / 人
            :quant 6970000)
        :ARG2 (s52e / 收看-01
            :ARG0 s52h
            :aspect performance)
        :aspect performance)
    :op3 (s52d / 名列-01
        :ARG0 s52j
        :ARG1 (s52o / ordinal-entity :value 7)
        :place (s52p / 排行榜
            :mod (s52q / 收视)
            :temporal (s52w / 星期
                :mod (s52x / 该)))
        :aspect performance))

# ::snt 53
# sentence level graph:
(s53r / and
    :op1 (s53a / identity-91
        :ARG1 (s53b / 得分-00
            :ARG1 (s53j / 集
                :mod (s53m / 这))
            :topic (s53i / 指数
                :mod (s53k / 欣赏))
            :aspect state)
        :ARG2 (s53s / score-entity
            :value 85
            :unit (s53u / 分))
        :aspect state)
    :op2 (s53c / 满意-01
        :ARG0 (s53p / 影评人)
        :ARG1 (s53j2 / 集
            :mod (s53m2 / 这))
        :manner (s53d / 大致)
        :aspect state))

# ::snt 54
# sentence level graph:
(s54r / and
    :op1 (s54a / 给-01
        :ARG0 (s54p / individual-person
            :name (s54n / name :op1 "特" :op2 "拉维斯" :op3 "·" :op4 "费科")
            :ARG1-of (s54h / have-org-role-91
                :ARG2 (s54c / company
                    :name (s54n2 / name :op1 "IGN"))))
        :ARG1 (s54s / score-on-scale-91
            :ARG1 6.7
            :ARG3 10
            :mod (s54i / 不过不失))
        :ARG2 (s54j / 集
            :mod (s54m / 这))
        :aspect performance)
    :op2 (s54b / 欣赏-01
        :ARG0 s54p
        :ARG1 (s54x / and
            :op1 (s54e0 / 化学反应
                :mod (s54y / and
                    :op1 (s54t / individual-person
                        :name (s54n3 / name :op1 "田纳特"))
                    :op2 (s54u / individual-person
                        :name (s54n4 / name :op1 "阿吉曼"))))
            :op2 (s54f / 化妆
                :possessor (s54g / 奴隶
                    :mod (s54z / 猪)))
            :op3 (s54k / 人性化
                :possessor (s54q / ethnic-group
                    :name (s54n5 / name :op1 "戴" :op2 "立克"))))
        :aspect state)
    :op3 (s54v / but-91
        :ARG2 (s54d / 直言-01
            :ARG0 s54p
            :ARG1 (s54e / have-91
                :ARG1 (s54j2 / 集
                    :mod (s54m2 / 这))
                :ARG2 (s54w / 地方
                    :quant (s54o / 太多)
                    :mod (s54l / 不合理))
                :aspect state)
            :cause-of (s54g2 / 大打折扣-01
                :ARG1 (s54j3 / 集)
                :aspect performance)
            :aspect performance)))

# ::snt 55
# sentence level graph:
(s55r / and
    :op1 (s55a / 给-01
        :ARG0 (s55p / individual-person
            :name (s55n / name :op1 "阿拉斯代尔")
            :ARG1-of (s55o / have-org-role-91
                :ARG2 (s55w / newspaper
                    :name (s55n2 / name :op1 "影音" :op2 "俱乐部")
                    :ARG1-of (s55i / identity-91
                        :ARG2 (s55y / 报纸
                            :mod (s55z / 娱乐))))))
        :ARG1 (s55s / score-on-scale-91
            :ARG1 (s55b0 / b))
        :ARG2 (s55j / 集
            :mod (s55m / 这))
        :aspect performance)
    :op2 (s55b / 赞扬-02
        :ARG0 s55p
        :ARG1 (s55x / and
            :op1 (s55c0 / 作用
                :possessor (s55q / individual-person
                    :name (s55n3 / name :op1 "琼斯"))
                :ARG1-of (s55i2 / 起到-01
                    :ARG0 s55q
                    :place (s55v / 剧中)
                    :aspect performance))
            :op2 (s55d0 / 演出
                :possessor (s55e0 / 配角
                    :mod (s55t / 们))))
        :aspect performance)
    :op3 (s55x2 / but-91
        :ARG2 (s55y2 / and
            :op1 (s55c / 表示-02
                :ARG0 s55p
                :ARG1 (s55d / 不解-01
                    :ARG0 s55p
                    :ARG1 (s55e / 变成-01
                        :ARG0 (s55k / ethnic-group
                            :name (s55n4 / name :op1 "戴" :op2 "立克"))
                        :ARG1 (s55h / 人
                            :mod (s55h2 / 人们))
                        :ARG2 (s55g0 / 奴隶
                            :mod (s55g1 / 猪))
                        :reason (s55u / umr-unknown)
                        :aspect performance)
                    :aspect state)
                :aspect performance)
            :op2 (s55f / 认为-02
                :ARG0 s55p
                :ARG1 (s55g / 成为-01
                    :ARG1 (s55l / individual-person
                        :name (s55n5 / name :op1 "罗所门")
                        :ARG0-of (s55m3 / 身为-01
                            :ARG1 (s55m4 / 黑人)
                            :aspect state))
                    :ARG2 (s55m5 / 领袖
                        :part-of (s55m6 / city-district
                            :name (s55n6 / name :op1 "胡佛" :op2 "村")))
                    :aspect performance)
                :reason (s55h3 / 严重-01
                    :ARG0 (s55m7 / 种族歧视
                        :place (s55m8 / city
                            :name (s55n7 / name :op1 "纽约"))
                        :temporal (s55m9 / date-entity :era 1930))
                    :aspect state)
                :aspect state))))

# ::snt 56
# sentence level graph:
(s56r / and
    :op1 (s56a / 喜欢-01
        :ARG0 (s56p / individual-person
            :name (s56n / name :op1 "尼克" :op2 "·" :op3 "里昂斯")
            :ARG1-of (s56h / have-org-role-91
                :ARG2 (s56m / magazine
                    :name (s56n2 / name :op1 "DVD" :op2 "Talk"))))
        :ARG1 (s56k / 人
            :mod (s56k2 / ethnic-group
                :name (s56n3 / name :op1 "戴" :op2 "立克")))
        :aspect state)
    :op2 (s56x / but-91
        :ARG2 (s56b / 指-02
            :ARG0 s56p
            :ARG1 (s56c / 为主-01
                :ARG0 (s56j / 集
                    :mod (s56j2 / 这))
                :ARG1 (s56y / and
                    :op1 (s56q / 杀戮)
                    :op2 (s56t / 逃跑))
                :aspect state)
            :cause-of (s56d / 觉得-01
                :ARG0 (s56o / 人)
                :ARG1 (s56e / 沉闷-01
                    :ARG0 s56j
                    :aspect state)
                :aspect state)
            :aspect performance)))

# ::snt 57
# sentence level graph:
(s57r / and
    :op1 (s57a / 认为-02
        :ARG0 (s57z / 作者)
        :ARG1 (s57b / identity-91
            :ARG1 (s57c / 加入-01
                :ARG1 (s57d0 / 演员
                    :mod (s57e0 / country
                        :name (s57n / name :op1 "美国"))
                    :example (s57x / and
                        :op1 (s57f / individual-person
                            :name (s57n2 / name :op1 "安德鲁" :op2 "·" :op3 "嘉菲"))
                        :op2 (s57g / individual-person
                            :name (s57n3 / name :op1 "赖安" :op2 "·" :op3 "卡恩斯"))
                        :op3 (s57h / 等)))
                :aspect performance)
            :ARG2 (s57i / 事
                :quant 1
                :unit (s57u / 件)
                :mod (s57m / 有趣))
            :aspect state)
        :place (s57k / book
            :name (s57n4 / name :op1 "谁" :op2 "是" :op3 "博士")
            :ARG1-of (s57j / identity-91
                :ARG2 (s57l / book
                    :name (s57n5 / name :op1 "Who" :op2 "Is" :op3 "the" :op4 "Doctor"))))
        :aspect state)
    :op2 (s57d / 赞许-01
        :ARG0 s57z
        :aspect performance))

# ::snt 58
# sentence level graph:
(s58x / but-91
    :ARG1 (s58e / 认为-02
        :ARG0 (s58z / 作者)
        :ARG1 (s58f / 发挥-01
            :ARG0 (s58l / individual-person
                :name (s58n / name :op1 "雷娜"))
            :ARG1 (s58t / 点
                :mod (s58u / 这两))
            :manner (s58m / 好好)
            :polarity -
            :cause-of (s58g / 不足-01
                :ARG0 (s58s / 深度
                    :part-of (s58y / 故事))
                :aspect state)
            :aspect performance)
        :aspect state)
    :ARG2 (s58a / 欣赏-01
        :ARG0 s58z
        :ARG1 (s58w / and
            :op1 (s58b / 企图-01
                :ARG0 (s58k / ethnic-group
                    :name (s58n2 / name :op1 "戴" :op2 "立克"))
                :ARG1 (s58c / 改造-01
                    :ARG0 s58k
                    :ARG1 (s58h / 人类)
                    :aspect process)
                :aspect endeavor)
            :op2 (s58d / 设在-01
                :ARG1 (s58g0 / 背景)
                :ARG2 (s58q / city
                    :name (s58n3 / name :op1 "纽约市")
                    :temporal (s58v / date-entity :era (s58v2 / 大萧条)))
                :aspect performance))
        :aspect state))

# ::snt 59
# sentence level graph:
(s59a / 满意-01
    :ARG0 (s59p / person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s59j / 集
        :mod (s59m / 这))
    :mod (s59t / 总括而言)
    :aspect state)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :contained s1p)
               (s1p :overlap s1i)
               (s1i :overlap s1i2)
               (document-creation-time :before s3t)
               (s3t :overlap s3j)
               (s3t :overlap s3v)
               (s3v :overlap s3w)
               (s3t :overlap s3y)
               (s3y :overlap s3m)
               (s3y :overlap s3cs)
               (s3t :after s5a)
               (s5a :overlap s5e)
               (s5e :overlap s5v)
               (s5v :overlap s5l)
               (s5t :overlap s5e)
               (document-creation-time :before s5t)
               (s5a :after s6a)
               (s6a :after s7a)
               (s7a :overlap s7r)
               (s7a :overlap s7e)
               (s7a :after s7c)
               (s7a :after s8a)
               (s8a :overlap s8w)
               (s8a :before s8h)
               (s8a :after s9a)
               (s9a :before s9t)
               (s9a :after s10a)
               (s10a :overlap s10f)
               (s10f :after s10dd)
               (s10a :overlap s10m)
               (s10m :overlap s10c)
               (s10c :overlap s10w)
               (s10c :overlap s10j)
               (s10a :before s10n)
               (s10n :overlap s10o)
               (s10n :after s11a)
               (s11a :overlap s11h)
               (s11a :after s12a)
               (s12a :before s12u)
               (s12u :overlap s12x)
               (s12x :overlap s12y)
               (s12a :after s13a)
               (s13a :before s13g)
               (s13g :before s13f)
               (s13f :overlap s13j)
               (s13g :before s13m)
               (s13m :overlap s13h)
               (s13h :overlap s13q)
               (s13g :after s14k)
               (s14k :overlap s14d)
               (s14k :after s15a)
               (s15a :before s15b)
               (s15b :before s15c)
               (s15c :before s15e)
               (s15e :overlap s15f)
               (s15e :before s15g)
               (s15c :after s16a)
               (s16a :before s16b)
               (s16b :overlap s16c)
               (s16c :before s16m)
               (s16b :after s17a)
               (s17a :overlap s17h)
               (s17h :overlap s17n5)
               (s17n5 :before s17b)
               (s17b :before s17i)
               (s17i :overlap s17w)
               (s17w :before s17v)
               (s17v :overlap s17j)
               (s17i :before s17z)
               (s17a :after s18a)
               (s18a :overlap s18d)
               (s18d :overlap s18l)
               (s18d :before s18f)
               (s18f :overlap s18x)
               (s18f :after s19b)
               (s19b :overlap s19c)
               (s19b :overlap s19d)
               (s19d :overlap s19e)
               (s19d :overlap s19f)
               (s19b :before s19g)
               (s19g :before s19h)
               (s19b :after s20a)
               (s20a :after s21a)
               (s21a :overlap s21b)
               (s21a :before s21d)
               (s21a :after s22a)
               (s22a :before s22b)
               (s22b :overlap s22c)
               (s22b :before s22d)
               (s22d :before s22e)
               (s22d :overlap s22f)
               (s22a :after s23a)
               (s23a :overlap s23b)
               (s23b :overlap s23c)
               (s23a :before s23d)
               (s23d :overlap s23e)
               (s23a :after s24a)
               (s24a :before s24b)
               (s24b :overlap s24c)
               (s24a :after s25a)
               (s25a :overlap s25c)
               (s25c :before s25d)
               (s25d :overlap s25e)
               (s25a :after s26a)
               (s26a :overlap s26b)
               (s26a :after s26c)
               (s26a :before s26d)
               (s26a :after s27a)
               (s27a :overlap s27b)
               (s27a :before s27d)
               (s27d :overlap s27e)
               (s27a :after s28a)
               (s28a :overlap s28b)
               (s28b :overlap s28c)
               (s28a :before s28d)
               (s28d :overlap s28e)
               (s28a :after s29a)
               (s29a :before s29b)
               (s29b :before s29c)
               (s29c :overlap s29d)
               (s29a :overlap s29e)
               (s29c :overlap s29f)
               (s29a :after s30a)
               (s30a :before s30b)
               (s30b :before s30c)
               (s30c :before s30d)
               (document-creation-time :before s31b)
               (s31b :overlap s31a)
               (s31b :overlap s31c)
               (document-creation-time :before s32a)
               (s32a :overlap s32b)
               (document-creation-time :before s33y)
               (s33y :overlap s33b)
               (document-creation-time :before s33a)
               (s33a :overlap s33d)
               (s33a :overlap s33c)
               (document-creation-time :before s34b)
               (s34b :overlap s34a)
               (s34b :overlap s34c)
               (s34b :before s34d)
               (s34d :overlap s34e)
               (s34e :before s34f)
               (document-creation-time :before s35a)
               (s35a :before s35b)
               (s35b :before s35c)
               (document-creation-time :before s36a)
               (s36a :overlap s36b)
               (s36a :overlap s36c)
               (s36c :overlap s36f)
               (s36c :overlap s36d)
               (s36d :overlap s36e)
               (s36f :overlap s36k)
               (s36k :overlap s36h)
               (s36h :overlap s36i)
               (document-creation-time :before s37a)
               (s37a :overlap s37b)
               (s37c :before s37a)
               (s37a :before s37d)
               (s37d :overlap s37e)
               (document-creation-time :before s37y)
               (document-creation-time :before s37x)
               (s37x :overlap s37e)
               (document-creation-time :before s38a)
               (document-creation-time :before s39a)
               (s39a :overlap s39b)
               (s39a :before s39d)
               (s39d :overlap s39f)
               (s39d :before s39h)
               (s39e :overlap s39a)
               (s39f :overlap s39r)
               (document-creation-time :before s40a)
               (s40a :after s40b)
               (s40b :overlap s40c)
               (s40c :overlap s40d)
               (document-creation-time :before s41a)
               (s41a :overlap s41b)
               (document-creation-time :before s42a)
               (s42a :overlap s42b)
               (s42a :overlap s42c)
               (s42c :overlap s42f)
               (document-creation-time :before s43a)
               (s43a :overlap s43b)
               (s43a :overlap s43d)
               (s43b :overlap s43c)
               (document-creation-time :before s44a)
               (s44a :after s44b)
               (s44a :overlap s44c)
               (s44c :overlap s44d)
               (s44a :overlap s44e)
               (document-creation-time :before s45a)
               (s45a :overlap s45d)
               (s45d :overlap s45b)
               (document-creation-time :before s46a)
               (s46a :overlap s46b)
               (document-creation-time :before s47a)
               (s47a :overlap s47b)
               (document-creation-time :before s48a)
               (s48a :overlap s48b)
               (s48a :before s48c)
               (s48c :overlap s48d)
               (s48d :overlap s48f)
               (document-creation-time :before s49a)
               (s49a :before s49b)
               (s49a :overlap s49c)
               (document-creation-time :before s50a)
               (s50a :overlap s50b)
               (s50a :overlap s50c)
               (document-creation-time :before s51b)
               (s51b :overlap s51a)
               (s51a :overlap s51c)
               (s51b :overlap s51d)
               (s51b :overlap s51f)
               (document-creation-time :before s52t)
               (s52t :contained s52a)
               (s52a :overlap s52b)
               (s52b :overlap s52e)
               (s52a :overlap s52d)
               (document-creation-time :before s53a)
               (s53a :overlap s53b)
               (s53a :overlap s53c)
               (document-creation-time :before s54a)
               (s54a :overlap s54b)
               (s54b :before s54d)
               (s54d :overlap s54e)
               (s54d :overlap s54g2)
               (document-creation-time :before s55a)
               (s55a :overlap s55b)
               (s55b :overlap s55i2)
               (s55b :before s55c)
               (s55c :overlap s55d)
               (s55d :overlap s55e)
               (s55c :overlap s55f)
               (s55f :overlap s55g)
               (s55g :overlap s55h3)
               (document-creation-time :before s56a)
               (s56a :overlap s56b)
               (s56b :overlap s56c)
               (s56b :overlap s56d)
               (s56d :overlap s56e)
               (document-creation-time :before s57a)
               (s57a :overlap s57b)
               (s57b :overlap s57c)
               (s57a :overlap s57d)
               (document-creation-time :before s58a)
               (s58a :overlap s58b)
               (s58a :overlap s58d)
               (s58b :overlap s58c)
               (s58a :overlap s58e)
               (s58e :overlap s58f)
               (s58f :overlap s58g)
               (document-creation-time :before s59a)
               (document-creation-time :before s2h)
               (s2h :overlap s2a)
               (s2h :overlap s2k)
               (s2h :overlap s2c)
               (s2h :overlap s2z)
               (document-creation-time :before s4x)
               (s4x :overlap s4e)
               (document-creation-time :before s4f)
               (document-creation-time :before s6x))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1i2)
            (author :full-affirmative s1p)
            (author :full-affirmative s2h)
            (author :full-affirmative s2c)
            (author :full-affirmative s2a)
            (author :full-affirmative s2k)
            (author :full-affirmative s2z)
            (author :full-affirmative s2i)
            (author :full-affirmative s3j)
            (author :full-affirmative s3t)
            (author :full-affirmative s3v)
            (author :full-affirmative s3w)
            (author :full-affirmative s3y)
            (author :full-affirmative s3m)
            (author :full-affirmative s3cs)
            (author :full-affirmative s4x)
            (author :full-affirmative s4e)
            (author :full-affirmative s4f)
            (author :full-affirmative s5a)
            (author :full-affirmative s5e)
            (author :full-affirmative s5v)
            (author :full-affirmative s5l)
            (author :full-affirmative s6a)
            (author :full-affirmative s7a)
            (author :full-affirmative s7r)
            (author :full-affirmative s7e)
            (author :full-affirmative s7c)
            (author :full-affirmative s8a)
            (author :full-affirmative s8w)
            (author :full-affirmative s8h)
            (author :full-affirmative s9a)
            (author :full-affirmative s9t)
            (author :full-affirmative s9i)
            (author :full-affirmative s9j)
            (author :full-affirmative s9c)
            (author :full-affirmative s10n)
            (author :full-affirmative s10o)
            (author :full-affirmative s10a)
            (author :full-affirmative s10f)
            (author :full-affirmative s10dd)
            (author :full-affirmative s10m)
            (author :full-affirmative s10w)
            (author :full-affirmative s10j)
            (author :full-affirmative s11a)
            (author :full-affirmative s11h)
            (author :full-negative s12a)
            (author :full-affirmative s12u)
            (author :full-affirmative s12x)
            (author :full-affirmative s12y)
            (author :full-affirmative s13a)
            (author :full-affirmative s13g)
            (author :partial-affirmative s13f)
            (author :partial-affirmative s13j)
            (author :full-affirmative s13m)
            (author :neutral-affirmative s13h)
            (author :neutral-affirmative s13q)
            (author :full-affirmative s14k)
            (author :full-affirmative s14d)
            (author :full-affirmative s15a)
            (author :full-affirmative s15b)
            (author :full-affirmative s15c)
            (author :partial-affirmative s15e)
            (author :partial-affirmative s15f)
            (author :partial-affirmative s15g)
            (author :full-affirmative s16a)
            (author :full-affirmative s16b)
            (author :full-affirmative s16c)
            (author :full-affirmative s16m)
            (author :full-affirmative s16s)
            (author :full-affirmative s17a)
            (author :full-affirmative s17n5)
            (author :full-affirmative s17b)
            (author :full-affirmative s17i)
            (author :full-affirmative s17w)
            (author :neutral-affirmative s17v)
            (author :full-affirmative s17j)
            (author :full-affirmative s18a)
            (author :full-affirmative s18d)
            (author :full-affirmative s18l)
            (author :full-affirmative s18f)
            (author :full-affirmative s18x)
            (author :full-affirmative s19b)
            (author :full-affirmative s19c)
            (author :full-affirmative s19d)
            (author :full-affirmative s19e)
            (author :full-affirmative s19f)
            (author :full-affirmative s19g)
            (author :full-affirmative s19h)
            (author :full-affirmative s20a)
            (author :full-affirmative s21a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21d)
            (author :full-affirmative s22a)
            (author :full-affirmative s22b)
            (author :full-affirmative s22c)
            (author :full-affirmative s22d)
            (author :full-affirmative s22e)
            (author :full-negative s22f)
            (author :full-affirmative s23a)
            (author :full-affirmative s23b)
            (author :full-affirmative s23c)
            (author :full-affirmative s23d)
            (author :full-affirmative s23e)
            (author :full-affirmative s24a)
            (author :full-affirmative s24b)
            (author :full-affirmative s24c)
            (author :full-affirmative s25a)
            (author :full-affirmative s25b)
            (author :full-affirmative s25c)
            (author :full-affirmative s25d)
            (author :full-affirmative s25e)
            (author :full-affirmative s26a)
            (author :full-affirmative s26b)
            (author :full-affirmative s26c)
            (author :full-affirmative s26d)
            (author :full-affirmative s27a)
            (author :full-affirmative s27b)
            (author :full-affirmative s27c)
            (author :full-negative s27d)
            (author :full-affirmative s27e)
            (author :full-affirmative s28a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28c)
            (author :full-affirmative s28d)
            (author :full-affirmative s28e)
            (author :full-affirmative s29a)
            (author :full-affirmative s29b)
            (author :full-affirmative s29c)
            (author :full-affirmative s29d)
            (author :full-affirmative s29e)
            (author :full-affirmative s29f)
            (author :full-affirmative s30a)
            (author :full-affirmative s30b)
            (author :full-affirmative s30c)
            (author :full-affirmative s30d)
            (author :full-negative s31a)
            (author :full-affirmative s31b)
            (author :full-affirmative s31c)
            (author :full-affirmative s32a)
            (author :full-affirmative s32b)
            (author :full-negative s33a)
            (author :full-affirmative s33b)
            (author :full-affirmative s33c)
            (author :full-affirmative s33d)
            (author :full-affirmative s34a)
            (author :full-affirmative s34b)
            (author :full-affirmative s34c)
            (author :full-affirmative s34d)
            (author :full-affirmative s34e)
            (author :full-affirmative s34f)
            (author :full-affirmative s34g)
            (author :full-affirmative s35a)
            (author :full-affirmative s35b)
            (author :full-affirmative s35c)
            (author :full-affirmative s36a)
            (author :full-affirmative s36b)
            (author :full-affirmative s36d)
            (author :full-affirmative s36e)
            (author :full-affirmative s36f)
            (author :full-affirmative s36h)
            (author :full-affirmative s36i)
            (author :neutral-affirmative s36k)
            (author :full-affirmative s37a)
            (author :full-affirmative s37b)
            (author :full-affirmative s37c)
            (author :full-affirmative s37d)
            (author :full-affirmative s37e)
            (author :full-affirmative s38a)
            (author :full-affirmative s39a)
            (author :full-affirmative s39b)
            (author :full-affirmative s39d)
            (author :full-negative s39f)
            (author :full-affirmative s39r)
            (author :full-affirmative s39h)
            (author :full-affirmative s39z2)
            (author :full-affirmative s40a)
            (author :full-affirmative s40b)
            (author :full-affirmative s40c)
            (author :full-affirmative s40d)
            (author :full-affirmative s40i)
            (author :full-affirmative s41a)
            (author :full-affirmative s41b)
            (author :full-affirmative s42a)
            (author :full-affirmative s42b)
            (author :full-affirmative s42c)
            (author :full-affirmative s42f)
            (author :full-affirmative s43a)
            (author :full-affirmative s43b)
            (author :full-affirmative s43c)
            (author :full-affirmative s43d)
            (author :full-affirmative s44a)
            (author :full-affirmative s44b)
            (author :full-affirmative s44c)
            (author :full-affirmative s44d)
            (author :full-affirmative s44e)
            (author :neutral-affirmative s45a)
            (author :full-affirmative s45b)
            (author :full-affirmative s45d)
            (author :full-affirmative s46a)
            (author :full-affirmative s46b)
            (author :full-affirmative s47a)
            (author :full-affirmative s47b)
            (author :full-affirmative s48a)
            (author :full-affirmative s48b)
            (author :full-affirmative s48c)
            (author :full-affirmative s48d)
            (author :full-affirmative s48f)
            (author :full-affirmative s48i)
            (author :full-affirmative s49a)
            (author :full-negative s49b)
            (author :full-affirmative s49c)
            (author :full-affirmative s49i)
            (author :full-affirmative s50a)
            (author :full-affirmative s50b)
            (author :full-affirmative s50c)
            (author :full-affirmative s50d)
            (author :full-affirmative s51a)
            (author :full-affirmative s51b)
            (author :full-affirmative s51c)
            (author :full-affirmative s51d)
            (author :full-affirmative s51f)
            (author :full-affirmative s51i)
            (author :full-affirmative s52a)
            (author :full-affirmative s52b)
            (author :full-affirmative s52e)
            (author :full-affirmative s52d)
            (author :full-affirmative s53a)
            (author :full-affirmative s53b)
            (author :full-affirmative s53c)
            (author :full-affirmative s54a)
            (author :full-affirmative s54b)
            (author :full-affirmative s54d)
            (author :full-affirmative s54e)
            (author :full-affirmative s54g2)
            (author :full-affirmative s55a)
            (author :full-affirmative s55b)
            (author :full-affirmative s55i2)
            (author :full-affirmative s55c)
            (author :full-affirmative s55d)
            (author :full-affirmative s55e)
            (author :full-affirmative s55f)
            (author :neutral-negative s55g)
            (author :full-affirmative s55h3)
            (author :full-affirmative s56a)
            (author :full-affirmative s56b)
            (author :full-affirmative s56c)
            (author :full-affirmative s56d)
            (author :full-affirmative s56e)
            (author :full-affirmative s57a)
            (author :full-affirmative s57b)
            (author :full-affirmative s57c)
            (author :full-affirmative s57d)
            (author :full-affirmative s58a)
            (author :full-affirmative s58b)
            (author :full-affirmative s58c)
            (author :full-affirmative s58d)
            (author :full-affirmative s58e)
            (author :full-negative s58f)
            (author :full-affirmative s58g)
            (author :partial-negative s59a))
    :coref ((s2b :same-entity s3b)
            (s3b :same-entity s5b)
            (s5b :same-entity s7b)
            (s7b :same-entity s12b)
            (s12b :same-entity s13b)
            (s13b :same-entity s14b)
            (s14b :same-entity s15o)
            (s15o :same-entity s16o)
            (s16o :same-entity s21p)
            (s21p :same-entity s22p)
            (s22p :same-entity s23p)
            (s23p :same-entity s24p)
            (s24p :same-entity s25p)
            (s25p :same-entity s26p)
            (s26p :same-entity s27p)
            (s27p :same-entity s28p)
            (s28p :same-entity s30p)
            (s30p :same-entity s34p)
            (s2m :same-entity s3q)
            (s3q :same-entity s5q)
            (s5q :same-entity s13c)
            (s13c :same-entity s21j)
            (s21j :same-entity s23j)
            (s23j :same-entity s30q)
            (s30q :same-entity s34j)
            (s34j :same-entity s55q)
            (s2g :same-entity s9g)
            (s9g :same-entity s10g)
            (s10g :same-entity s14g)
            (s14g :same-entity s15n)
            (s15n :same-entity s16g)
            (s16g :same-entity s17g)
            (s17g :same-entity s18i)
            (s18i :same-entity s19p)
            (s19p :same-entity s20g)
            (s20g :same-entity s26g)
            (s26g :same-entity s28g)
            (s28g :same-entity s49g)
            (s3d :same-entity s7d)
            (s7d :same-entity s13d)
            (s13d :same-entity s14e)
            (s14e :same-entity s23k)
            (s23k :same-entity s25k)
            (s25k :same-entity s26k)
            (s26k :same-entity s27k)
            (s27k :same-entity s29k)
            (s29k :same-entity s31k)
            (s31k :same-entity s33k)
            (s33k :same-entity s55k)
            (s55k :same-entity s58k)
            (s7p :same-entity s8p)
            (s8p :same-entity s9p)
            (s9p :same-entity s15q)
            (s15q :same-entity s17q)
            (s17q :same-entity s20p)
            (s3a :same-entity s4b)
            (s4b :same-entity s31j)
            (s31j :same-entity s33j)
            (s33j :same-entity s35z)
            (s35z :same-entity s36j)
            (s36j :same-entity s37j)
            (s37j :same-entity s38j)
            (s38j :same-entity s41m)
            (s41m :same-entity s44j)
            (s44j :same-entity s47j)
            (s47j :same-entity s52j)
            (s52j :same-entity s53j)
            (s53j :same-entity s54j)
            (s54j :same-entity s55j)
            (s55j :same-entity s56j)
            (s56j :same-entity s59j)
            (s1a :same-entity s35s)
            (s35s :same-entity s52s)
            (s3i :same-entity s5i)
            (s5i :same-entity s14i)
            (s14i :same-entity s17d)
            (s17d :same-entity s33i)
            (s33i :same-entity s41i)
            (s33i :same-entity s45i)
            (s37l :same-entity s39l)
            (s39l :same-entity s48l)
            (s48l :same-entity s58l)
            (s21t :same-entity s25r)
            (s25r :same-entity s34t)
            (s34t :same-entity s40r)
            (s13v :same-entity s21h)
            (s21h :same-entity s39v)
            (s39v :same-entity s43h)
            (s43h :same-entity s45h)
            (s17r :same-entity s22j)
            (s6c :same-entity s41p)
            (s41p :same-entity s45p)
            (s45p :same-entity s51p)
            (s30s :same-entity s41s)
            (s41s :same-entity s46s)
            (s46s :same-entity s48s)
            (s13s :same-entity s55l)
            (s36w :same-entity s39w)
            (s7s :same-entity s31s)
            (s17e :same-entity s18g)
            (s3h :same-entity s8l)
            (s8l :same-entity s9h)
            (s9h :same-entity s19l)
            (s19l :same-entity s25l)
            (s57z :same-entity s58z)
            (s58z :same-entity s59p)
            (s3w :same-event s9a)
            (s9a :same-event s24c)
            (s24c :same-event s25b)
            (s25b :same-event s58c)
            (s4x :same-event s52b)
            (s4e :same-event s52e)
            (s1p :same-event s52a)
            (s28c :same-event s18g)))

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
  the gold has, you do not: and; and :op1 identity-91; 集 :part 系列; 系列 :part show; and :op2 播放-01; 播放-01 :ARG0 company; 播放-01 :ARG1 show
  you have, the gold does not: 系列 :part 集; show :part 系列; 播放-01 :ARG1 集; 播放-01 :place company
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; individual-person :subtraction and; and :op1 博士; 博士; 饰演-01 :ARG1 博士; 饰演-01 :aspect performance; and :op2 individual-person; individual-person :mod 固有; 固有; 扮演-01 :aspect performance; 出演-01 :ARG0 individual-person; 出演-01; 出演-01 :aspect performance ... (4 more)
  you have, the gold does not: have-91 :ARG1 人; 出演-00 :ARG0 人; 人; have-91 :ARG2 戏份; have-91 :topic 方面; 方面; 方面 :mod 演员; have-91 :subtraction and; and :op1 饰演-01; 饰演-01 :ARG1 individual-person; name :op1 "博士"; 饰演-01 :aspect state; and :op2 扮演-01; individual-person :name name ... (2 more)
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 试图-01 :aspect performance; consecutive :op2 阻止-02; 阻止-02 :mod 成功; 成功; 阻止-02 :reason 合作-01; and :op1 博士; 博士; 合作-01 :aspect performance
  you have, the gold does not: 讲述-01 :ARG1 and; and :op1 试图-01; 试图-01 :aspect endeavor; and :op2 阻止-02; 阴谋 :possessor ethnic-group; 阻止-02 :manner 合作-01; and; and :op1 individual-person; name :op1 "博士"; individual-person; individual-person :name name; name; 合作-01 :aspect activity; 成功-01 :ARG0 阻止-02 ... (2 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 人 :mod 共; 收看-01 :aspect performance
  you have, the gold does not: 收看-01 :ARG0 人; 收看-01 :aspect activity; 吸引-02 :mod 共
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: 提到-01 :ARG0 集; 集; 集 :mod 上; 上; and :op2 博士; 博士; 落成-01 :ARG0 building; 见证-01 :aspect performance
  you have, the gold does not: 提到-01 :ARG0 上集; 上集; name :op1 "博士"; and :op2 individual-person; individual-person; individual-person :name name; 落成-01 :ARG1 building; name; 见证-01 :aspect process
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: 出现-01 :ARG0 park; 出现-01 :ARG1 人口; 人口; 失踪-01 :ARG0 人口; 失踪-01; 失踪-01 :aspect state; 人口 :quant 大量
  you have, the gold does not: 出现-01 :ARG1 失踪人口; 失踪人口; 失踪人口 :quant 大量; 出现-01 :place park
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG0 博士; 博士; 余下-01 :temporal 后; 后 :op1 show; 后; 查明-01 :ARG0 博士
  you have, the gold does not: 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 余下-01 :temporal 后仅; 后仅; 后仅 :op1 show; name
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 势力 :mod person
  you have, the gold does not: 壮大-01 :ARG0 person; 势力 :possessor person
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: 改造-01 :ARG1 人类; identity-91 :ARG1 人类; identity-91 :ARG0 individual-person; identity-91 :ARG0 富商; 改造-01 :mod 成功; 成功; 推举-01 :ARG1 人类
  you have, the gold does not: 改造-01 :ARG1 individual-person; identity-91 :ARG2 人类; identity-91 :ARG1 individual-person; identity-91 :ARG2 富商; 成功-01 :ARG0 改造-01; 成功-01; 成功-01 :aspect state; 推举-01 :ARG1 individual-person
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: and :op1 称-02; 称-02 :ARG1 感觉-01; identity-91 :ARG0 感情; 体验 :possessor ethnic-group; and :op2 have-reason-91; have-reason-91; have-reason-91 :ARG0 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 拥有-01; 拥有-01 :ARG0 individual-person; individual-person; 拥有-01 :purpose 进步-01; 拥有-01 :aspect process ... (15 more)
  you have, the gold does not: 称-02 :ARG1 and; and :op1 感觉-01; identity-91 :ARG2 感情; and :op2 认为-02; 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 have-condition-91; have-condition-91; have-condition-91 :ARG1 拥有-01; 拥有-01 :ARG0 ethnic-group; 拥有-01 :aspect state; have-condition-91 :ARG2 进步-01; 认为-02 :aspect state; and :op3 提倡-01 ... (3 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 打算-01 :purpose thing; thing :refer-person 3rd; thing :refer-number singular
  you have, the gold does not: 打算-01 :reason thing
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: and :op1 同意-01; 同意-01; 同意-01 :ARG0 博士; 博士; 同意-01 :aspect performance; 同意-01 :polarity -; 协助-02 :ARG0 博士; 协助-02 :ARG1 人; 人; 人 :quant 众; 众; 逃走-01 :ARG0 人; 逃走-01 :aspect performance; 协助-02 :aspect performance
  you have, the gold does not: and :op1 同意-02; 同意-02; 同意-02 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; 同意-02 :polarity -; 同意-02 :aspect performance; 协助-02 :ARG0 individual-person; 协助-02 :ARG1 众人; 众人; 逃走-01 :ARG0 众人; 逃走-01 :aspect process ... (1 more)
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; consecutive :op2 告诉-01; and :op1 博士; 博士; 发动-01 :ARG1 袭击; 袭击; 袭击 :quant 1; 袭击 :unit 场; consecutive :op3 but-91; but-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 s13i2; s13i2 ... (8 more)
  you have, the gold does not: and :op1 回到-01; 回到-01 :ARG0 and; and; and :op1 individual-person; name :op1 "博士"; and :op2 告诉-01; individual-person; individual-person :name name; name; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :quant 1; 袭击-01 :unit 场; and :op3 but-91 ... (7 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: and; and :op1 杀害-01; and :op2 带到-01; 带到-01 :ARG1 博士; 博士; 带到-01 :cause 指令; and :manner 不料
  you have, the gold does not: contrast-91; contrast-91 :ARG1 杀害-01; 杀害-01 :manner 不料; contrast-91 :ARG2 带到-01; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; ethnic-group :quant 一众; 一众; 带到-01 :ARG1 individual-person; name :op1 "博士"; name; 带到-01 :manner 指令 ... (3 more)
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: 游说-01 :ARG1 博士; 博士; 游说-01 :ARG2 计划; 计划; 计划 :mod 合成-01; 计划 :possessor individual-person; 游说-01 :aspect endeavor; and :op3 consecutive; consecutive; consecutive :op1 到-01; 到-01 :ARG0 and; and :op1 person; and :op2 ethnic-group; name :op3 "人" ... (18 more)
  you have, the gold does not: 游说-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 游说-01 :ARG2 计划-01; 计划-01; 计划-01 :ARG1 合成-01; 计划-01 :aspect process; 游说-01 :aspect activity; and :op3 指-02; 指-02; 指-02 :ARG0 individual-person; 指-02 :ARG1 and; and :op1 到-01 ... (18 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: and :op1 同意-01; 同意-01; 同意-01 :ARG0 博士; 博士; 同意-01 :aspect state; 协助-02 :ARG0 博士; 注入-01 :ARG0 博士; 死-01 :ARG0 人; 死-01 :mod 已; 已; 成为-01 :ARG2 注入-01; 成为-01 :ARG0 人; 注入-01 :aspect performance
  you have, the gold does not: and :op1 同意-02; 同意-02; 同意-02 :ARG0 individual-person; name :op1 "博士"; 同意-02 :aspect performance; 协助-02 :ARG0 individual-person; individual-person; individual-person :name name; 注入-01 :ARG0 individual-person; name; 死-01 :ARG1 人; 成为-01 :cause 注入-01; 成为-01 :ARG2 人; 注入-01 :aspect process
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 需要-03 :aspect state; have-reason-91 :ARG2 and; and; 以-01 :ARG0 person; 以-01; 以-01 :ARG1 身份; identity-91 :ARG1 身份 ... (18 more)
  you have, the gold does not: 解释-01 :ARG1 have-reason-91; have-reason-91 :ARG1 and; 建立-01 :place city; 建立-01 :manner 身份; 身份 :possessor 业主; 安装-01 :place 天台; 安装-01 :purpose 变成-01; 变成-01 :temporal 活跃-01; 活跃-01 :ARG0 耀斑; have-degree-91 :ARG1 耀斑; have-degree-91; have-degree-91 :ARG3 最; 最; have-degree-91 :aspect state ... (12 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: 完成-01 :ARG0 工程; 完成-01 :mod 已; 已; 等待-01 :ARG0 人; 人; 人 :refer-number plural; 等待-01 :temporal 正在; 正在; 发现-01 :ARG1 异常-01; 异常-01; 异常-01 :ARG0 基因
  you have, the gold does not: 完成-01 :ARG1 工程; 完成-01 :aspect performance; 等待-01 :ARG0 众人; 众人; 来临-01 :aspect process; 等待-01 :aspect activity; 发现-01 :ARG1 出现异常-01; 出现异常-01; 出现异常-01 :ARG1 基因; 出现异常-01 :aspect performance; 发现-01 :aspect performance
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; and :op2 认为-01; 认为-01; 认为-01 :ARG0 ethnic-group; 认为-01 :ARG1 have-mod-91; have-mod-91 :ARG0 态度; have-mod-91 :ARG1 软 ... (4 more)
  you have, the gold does not: and :op2 认为-02; 认为-02; 认为-02 :ARG0 其余; 认为-02 :ARG1 and; and :op1 have-mod-91; have-mod-91 :ARG1 态度; 态度 :possessor individual-person; have-mod-91 :ARG2 软; and :op2 格格不入-01; 格格不入-01 :ARG1 态度; 格格不入-01 :ARG2 作风; 作风 :possessor ethnic-group; ethnic-group :name name; name ... (15 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00 :temporal 同时; 同时; 制伏-00 :mod 还; 还
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: 指示-02 :ARG0 博士; 博士; 明白-01 :aspect state; consecutive :op2 走到-01; 走到-01; 走到-01 :ARG0 and; and; and :op1 individual-person; 走到-01 :ARG1 天台; 走到-01 :aspect performance
  you have, the gold does not: 指示-02 :ARG0 individual-person; name :op1 "博士"; 指示-02 :ARG2 individual-person; 指示-02 :temporal 此前; 此前; 明白-01 :aspect performance; consecutive :op2 拉走-01; 拉走-01; 拉走-01 :ARG0 individual-person; 拉走-01 :companion individual-person; individual-person; individual-person :name name; 拉走-01 :goal 天台; name ... (1 more)
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: 赶到-01 :ARG0 博士; 博士; 赶到-01 :mod 也; 也; 试图-01 :ARG0 博士; 试图-01 :ARG1 拆走; 拆走; 拆走 :ARG0 博士; 拆走 :ARG1 接收器; 拆走 :aspect process; 试图-01 :aspect performance; and :op3 成功-01; 成功-01 :ARG0 拆走; 成功-01 :aspect performance ... (4 more)
  you have, the gold does not: 赶到-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 拆走-01; 拆走-01; 拆走-01 :ARG0 individual-person; 拆走-01 :ARG1 接收器; 拆走-01 :aspect process; 试图-01 :aspect endeavor; and :op3 击-01; 击-01 :ARG1 individual-person ... (5 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: 派出-01 :ARG1 奴隶; 奴隶; 奴隶 :mod 猪; 猪; 派出-01 :ARG1 试图-01; 试图-01 :ARG0 奴隶; 杀掉-01 :ARG0 奴隶; 杀掉-01 :ARG1 博士; 博士; 幸免于难-01 :ARG0 博士; 幸免于难-01 :reason and; and; and :op1 出手-01; 出手-01 ... (4 more)
  you have, the gold does not: 派出-01 :ARG1 猪奴隶; 猪奴隶; 派出-01 :ARG2 试图-01; 试图-01 :ARG0 猪奴隶; 杀掉-01 :ARG0 猪奴隶; 杀掉-01 :ARG1 individual-person; name :op1 "博士"; 幸免于难-01 :ARG1 individual-person; 幸免于难-01 :manner 相救-00; individual-person; individual-person :name name; name; 相救-00 :ARG1 individual-person; 幸免于难-01 :aspect performance
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: 醒来-01 :ARG0 博士; 博士; 后 :ARG0 不久; 醒来-01 :aspect state; 意识-01 :ARG0 博士; 改造-01 :mod 已; 已
  you have, the gold does not: 醒来-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 后 :op1 不久; 醒来-01 :aspect performance; 意识-01 :ARG0 individual-person; name; 改造-01 :aspect performance; 意识-01 :aspect performance
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91 :ARG0 深信-01; 深信-01 :ARG0 博士; 博士; 诱使-00 :ARG0 博士; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 工作-01 :aspect habitual; 来到-01 :aspect performance
  you have, the gold does not: 诱使-00 :ARG0 individual-person; name :op1 "博士"; individual-person; individual-person :name name; 工作-01 :aspect state; 来到-01 :aspect process; have-reason-91 :ARG2 深信-01; 深信-01 :ARG0 individual-person
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; 杀死-01 :ARG1 博士; 博士; 踪影 :possessor 博士; consecutive :op2 舍身取命-00; consecutive :op3 救-01; 救-01 :ARG1 博士
  you have, the gold does not: and; and :op1 试图-01; 杀死-01 :ARG1 individual-person; name :op1 "博士"; 杀死-01 :aspect process; 踪影 :possessor individual-person; 发现-01 :aspect performance; 试图-01 :aspect endeavor; and :op2 救-01; individual-person; individual-person :name name; name; 救-01 :ARG1 individual-person; 救-01 :manner 舍身取命-00 ... (2 more)
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01; 见-01 :ARG0 ethnic-group; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 令-01; 令-01 :ARG0 ethnic-group; 令-01 :ARG1 ethnic-group; 改造-01 :temporal 刚; 刚 ... (7 more)
  you have, the gold does not: and; and :op1 让-02; 让-02; 让-02 :ARG0 ethnic-group; 让-02 :ARG1 ethnic-group; 让-02 :ARG2 攻击-01; 攻击-01 :ARG1 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; 让-02 :aspect state; and :op2 but-91; but-91 :ARG2 服从-01 ... (2 more)
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91 :ARG2 加入-02; 加入-02; 加入-02 :ARG0 博士; 博士; 加入-02 :ARG2 基因; 领主 :part 基因; 加入-02 :aspect performance; 加入-02 :causer have-91; have-91 :ARG0 ethnic-group; have-91 :ARG1 意识; 意识 :mod 反抗-01; 反抗-01; 反抗-01 :aspect habitual; 加入-02 :temporal 协助-02 ... (1 more)
  you have, the gold does not: have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 加入-01; 加入-01; 加入-01 :ARG0 individual-person; name :op1 "博士"; 加入-01 :ARG1 基因; 基因 :possessor 领主; 加入-01 :manner 悄悄地; 悄悄地; 加入-01 :temporal 协助-02; 协助-02 :ARG0 individual-person; individual-person; individual-person :name name ... (10 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 不敌-01 :aspect state; 全军覆没-01 :aspect state; 决定-01 :aspect state
  you have, the gold does not: 不敌-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :instrument 火力; 火力 :mod 强劲; 袭击-01 :aspect performance; 不敌-01 :aspect performance; 全军覆没-01 :ARG1 ethnic-group; 全军覆没-01 :aspect performance; 逃到-01 :ARG0 台; 决定-01 :aspect performance
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: and :op1 博士; 博士; 道别-01 :ARG1 人; consecutive :op3 乘坐-01; 乘坐-01; 乘坐-01 :ARG0 and; 乘坐-01 :ARG1 ship; 乘坐-01 :aspect state; consecutive :op4 离开-01
  you have, the gold does not: name :op1 "博士"; 道别-01 :ARG2 人; and :op1 individual-person; individual-person; individual-person :name name; consecutive :op3 离开-01; 离开-01 :instrument ship; name
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: have-91 :ARG0 ethnic-group; have-91 :ARG1 计划; 计划; 计划 :mod 此; have-91 :mod 就; 就
  you have, the gold does not: have-91 :ARG1 ethnic-group; have-91 :ARG2 计划-01; 计划-01; 计划-01 :mod 此; 计划-01 :aspect state
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 成为-01 :ARG0 individual-person; 成为-01 :ARG1 ethnic-group; 目睹-01 :mod 亲眼; 目睹-01 :aspect state
  you have, the gold does not: 目睹-01 :manner 亲眼; 成为-01 :ARG1 individual-person; 成为-01 :ARG2 ethnic-group; 目睹-01 :place 集; 集; 集 :quant 1; 系列 :part 集; 系列; 系列 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 8; 目睹-01 :aspect performance
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: show :part 剧集; name :op1 异世; 异世; name :op2 奇人; 奇人; show :ord ordinal-entity; 为-02 :ARG0 show; 到-01 :mod 就; 就; 到-01 :temporal show; 到-01 :mod 早; 早
  you have, the gold does not: 剧集 :ord ordinal-entity; 剧集 :mod show; name :op1 "异世"; name :op2 "奇人"; 为-02 :ARG0 剧集; 到-01 :ARG0 person; 到-01 :place show
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 认识-01 :ARG1 博士; 博士; 问-01 :temporal 时; 时; 时 :op1 闲聊-01; 闲聊-01 :ARG0 and; and :op1 individual-person; name :op1 "塔罗拉"; and :op2 individual-person; consecutive :op2 指-02; 相识-01 :ARG0 and; and ... (8 more)
  you have, the gold does not: and :op1 问-01; name :op1 "塔罗"; name :op2 "拉"; 认识-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 问-01 :temporal 闲聊-01; 闲聊-01 :ARG0 individual-person; 闲聊-01 :companion individual-person; and :op2 指-02; 相识-01 :ARG0 person; person; person :refer-person 3rd ... (7 more)
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91 :ARG1 编写-01; 编写-01 :mod 原本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 编剧-00 :ARG1 show; 编剧-00 :aspect habitual; have-reason-91 :ARG1 交由-01; 交由-01 :ARG2 负责-01; 负责-01; 负责-01 :ARG1 剧本; 负责-01 :aspect state; 交由-01 :mod 才; 才 ... (1 more)
  you have, the gold does not: and; and :op1 编写-01; 编写-01 :temporal 原本; and :op2 but-91; but-91 :ARG2 consecutive; consecutive; consecutive :op1 出任-01; show :part 编剧-00; consecutive :op2 交由-01; 交由-01 :ARG1 剧本; 交由-01 :ARG2 implicit-argument; implicit-argument
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: 背景 :possessor 集; have-reason-91 :ARG0 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 侧重-01; 侧重-01; 侧重-01 :ARG1 系列; 系列 :unit 个; 个; 侧重-01 :ARG2 and; 侧重-01 :aspect state; 侧重-01 :mod 过于; 过于; 认为-01 :aspect state ... (8 more)
  you have, the gold does not: 集 :part 背景; have-reason-91 :ARG1 认为-02; 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 吸引-01; 吸引-01 :ARG0 制作-01; 制作-01; 制作-01 :ARG1 剧集; 有关-01 :ARG0 剧集; 有关-01; 有关-01 :ARG2 凡; 凡; 凡 :mod 过; 过 ... (16 more)
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 电影 :mod 怪兽; 电影 :temporal 旧时; thing :refer-person 3rd; thing :refer-number singular; 观看-01 :aspect habitual; 为-02 :cause 观看-01; 为-02 :ARG0 individual-person; 为-02 :ARG1 背景; 背景; 背景 :mod 时代; 时代; 背景 :possessor 集; date-entity :era 大萧条; 大萧条 ... (1 more)
  you have, the gold does not: 让-02; 让-02 :ARG0 观看-01; 电影 :mod 旧时; 电影 :topic 怪兽; 观看-01 :aspect performance; 让-02 :ARG1 individual-person; 让-02 :ARG2 为-02; 为-02 :ARG1 时代背景; 时代背景; 集 :part 时代背景; date-entity :era 萧条; 萧条; 萧条 :mod 大; 大 ... (2 more)
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91 :ARG0 and; and :op1 稿; 稿; 集 :part 稿; 稿 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; have-91 :ARG1 出入
  you have, the gold does not: have-91 :ARG1 and; and :op1 初稿; 初稿; 集 :part 初稿; 集 :part 剧本; have-91 :ARG2 出入
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91 :ARG1 but-91; but-91 :ARG1 打算-01; 设在-01 :aspect state; 打算-01 :aspect state; but-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 individual-person; identity-91 :ARG0 individual-person; identity-91; identity-91 :ARG1 and; and :op1 制作人; 制作人 ... (16 more)
  you have, the gold does not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 and; and :op1 打算-01; 设在-01 :aspect process; 打算-01 :temporal 起初; 起初; 打算-01 :aspect endeavor; and :op2 but-91; but-91 :ARG2 have-reason-91; have-reason-91 :ARG1 改为-01; 改为-01 :ARG1 背景; 改为-01 :temporal 最终 ... (21 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 删除-01; 发现-01 :ARG0 情节; name :op1 "塔罗拉"; 装满-01 :ARG2 building; 实验-01 :ARG1 失败品; identity-91 :ARG0 实验-01; identity-91 :ARG1 改造-01; 改造-01 :ARG2 人
  you have, the gold does not: identity-91 :ARG1 情节; identity-91 :ARG2 发现-01; name :op1 "塔罗"; name :op2 "拉"; 笼子 :quant 1; 笼子 :unit 个; 个; 装满-01 :ARG0 笼子; 失败品 :topic 实验-01; 实验-01 :ARG1 改造-01; 改造-01 :ARG1 人; identity-91 :aspect state
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: 取景-01 :ARG1 city; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 包括-01 :ARG0 镜头
  you have, the gold does not: 取景-01 :ARG1 镜头; 取景-01 :place city; and :op2 包括-01; 包括-01 :ARG0 city
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; 拍摄-01 :place 地点; 拍摄-01 :aspect habitual; but-91 :ARG1 完成-01; 拍摄-01 :aspect habitual; 拍摄-01 :place 外景
  you have, the gold does not: 拍摄-01 :mod 外景; 拍摄-01 :aspect performance; 完成-01 :concession 众多-01; 地点 :topic 拍摄-01; 拍摄-01 :aspect process
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and :op1 and; and; 取景-01 :ARG1 country; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 充当-01 :ARG1 park; 充当-01 :ARG2 city-district; 拍摄-01 :ARG1 剧院; 拍摄-01 :place city; name :op1 "朗达卡嫩塔夫"
  you have, the gold does not: 取景-01 :ARG1 其余; 取景-01 :place country; 充当-01 :ARG0 park; 充当-01 :ARG1 city-district; 拍摄-01 :place 剧院; 剧院 :place city; name :op1 "朗"; name :op2 "达喀尔嫩"; name :op3 "塔夫"
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: but-91; but-91 :ARG1 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 实景; 实景; 集 :part 实景; 拍摄-01 :place country; 拍摄-01 :aspect habitual; but-91 :ARG2 修改-01; identity-91 :ARG0 距离; identity-91; identity-91 :ARG1 之间; 之间; 之间 :op1 地标 ... (2 more)
  you have, the gold does not: 距离 :part 地标; 考虑-01 :aspect performance; 修改-01 :concession 实景拍摄-01; 实景拍摄-01; 实景拍摄-01 :ARG1 集; 实景拍摄-01 :place country; 实景拍摄-01 :aspect performance
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument :example and; and :op1 have-reason-91; have-reason-91 :ARG1 and; and; and :op1 看到-01; 看到-01 :place 中; 中; 中 :op1 剧; 剧; 看到-01 :aspect state; and :op2 but-91; but-91; but-91 :ARG2 距离-01; and ... (7 more)
  you have, the gold does not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 have-reason-91; have-reason-91 :ARG1 错-01; 错-01 :ARG1 设定; have-reason-91 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 看到-01; 看到-01 :ARG0 implicit-argument; 看到-01 :manner 清楚; 清楚; 看到-01 :aspect performance; contrast-91 :ARG2 距离-01 ... (5 more)
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and :op1 implicit-predicate; implicit-predicate; and :op2 but-91; 有限-01 :ARG1 距离-01; 距离-01 :ARG0 and; and; work-of-art :place 剧中; 有限-01 :mod 相当; 相当; 距离-01; distance-quantity :value 8; 距离-01 :aspect state; 距离-01 :mod 事实上; 事实上
  you have, the gold does not: 有限-01 :ARG0 距离; 距离; 距离 :part and; 有限-01 :degree intensifier; 有限-01 :place 剧中; distance-quantity :quant 8
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01 :duration 拍摄-01; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :ARG0 过程; 过程; 过程 :topic 拍摄-01; 拍摄-01 :aspect habitual; 遇到-01 :aspect performance
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and; and :op1 exist-91; 停泊-01 :ARG0 ship; 停泊-01 :ARG1 屋顶; 打算-01 :aspect state; 打算-01 :mod 原先; 改-01 :ARG2 下; 下; 下 :op1 work-of-art; 考虑-01 :aspect state
  you have, the gold does not: 停泊-01 :ARG0 individual-person; 停泊-01 :ARG1 ship; 停泊-01 :place 屋顶; 打算-01 :temporal 原先; 打算-01 :aspect endeavor; 改-01 :ARG0 individual-person; 改-01 :ARG2 之下; 之下; 之下 :op1 work-of-art; 考虑-01 :aspect performance
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; 发现-01 :aspect state; 直到 :op1 temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前; 前 :op1 拍摄-01; temporal-quantity :unit 刻; 刻; temporal-quantity :value 1; 发现-01 :mod 才 ... (1 more)
  you have, the gold does not: 准备-01 :ARG0 剧组; 准备-01 :polarity -; 直到 :op1 前一刻; 前一刻; 前一刻 :op1 拍摄-01; 拍摄-01 :aspect process; 发现-01 :aspect performance
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01 :aspect state; 要求-01 :mod 只能; 只能
  you have, the gold does not: 解决-01 :ARG0 剧组; 要求-01 :aspect performance
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and; and :op1 难题; 难题 :mod 拍摄-01; 拍摄-01 :aspect habitual; 延迟-01 :ARG0 拍摄-01; 拍摄-01 :aspect habitual; 延迟-01 :aspect state; 被迫-01 :aspect state
  you have, the gold does not: exist-91; exist-91 :ARG1 难题; 难题 :topic 拍摄-01; 拍摄-01 :aspect process; 延迟-01 :ARG1 拍摄-01; 拍摄-01 :aspect process; 延迟-01 :aspect performance; 被迫-01 :aspect performance; exist-91 :aspect state
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: 首播-01 :ARG0 company; 吸引-02 :ARG0 show; 收看-01 :aspect performance; 名列-01 :ARG0 show; 排行榜 :mod 收视
  you have, the gold does not: 首播-01 :place company; 吸引-02 :ARG0 集; 集; 集 :mod 这; 这; 收看-01 :ARG0 人; 收看-01 :aspect activity; 名列-01 :ARG0 集; 排行榜 :topic 收视
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: 得分-00 :ARG0 集; 得分-00 :aspect performance; 满意-01 :mod 大致; and :topic 指数; 欣赏-01 :degree 指数; 欣赏-01; 欣赏-01 :aspect habitual
  you have, the gold does not: 得分-00 :ARG1 集; 得分-00 :aspect state; identity-91 :topic 方面; 方面; 方面 :mod 指数; 指数 :topic 欣赏; 欣赏; 满意-01 :manner 大致
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 company; 给-01 :ARG1 集; 给-01 :ARG2 score-on-scale-91; have-mod-91 :ARG1 score-on-scale-91; have-mod-91; have-mod-91 :ARG2 不过不失; have-mod-91 :aspect state; and :op1 反应-01; 反应-01; 反应-01 :ARG0 化学; 化学; 反应-01 :ARG1 and; 反应-01 :aspect performance ... (20 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 company; 给-01 :ARG2 集; 给-01 :ARG1 score-on-scale-91; score-on-scale-91 :mod 不过不失; and :op1 化学反应; 化学反应; 化学反应 :possessor and; and :op2 化妆; 化妆; 化妆 :possessor 猪奴隶; 猪奴隶; 人性化 :possessor ethnic-group; have-91 :ARG1 集 ... (12 more)
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: name :op1 "阿拉斯"; name :op2 "代尔"; have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 newspaper; newspaper :ARG1 identity-91; 给-01 :ARG1 集; 给-01 :ARG2 score-on-scale-91; and :op1 作用-01; 作用-01; 作用-01 :ARG0 individual-person; 作用-01 :place 剧中; 作用-01 :aspect performance; 演出-01 :ARG0 配角; 配角 ... (27 more)
  you have, the gold does not: name :op1 "阿拉斯代尔"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 newspaper; identity-91 :ARG1 newspaper; 给-01 :ARG2 集; 给-01 :ARG1 score-on-scale-91; and :op1 作用; 作用; 起到-01 :ARG1 作用; 起到-01; 起到-01 :ARG0 individual-person; 起到-01 :place 剧中; 起到-01 :aspect performance; 演出-01 :ARG0 配角们 ... (23 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: 觉得-01 :cause 为主-01; 觉得-01 :ARG0 人; 人; 觉得-01 :ARG1 沉闷; 沉闷; 指-02 :aspect state
  you have, the gold does not: 觉得-01 :cause 指-02; 觉得-01 :ARG0 person; person; 觉得-01 :ARG1 沉闷-01; 沉闷-01; 沉闷-01 :ARG0 集; 沉闷-01 :aspect state; 指-02 :aspect performance
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; 认为-02 :ARG1 加入-02; 加入-02; 加入-02 :ARG1 演员; 加入-02 :aspect performance; 认为-02 :ARG2 事; 事; 事 :value 1; 事 :unit 件; 件; 有趣-01 :ARG0 事; 赞许-01 :aspect state
  you have, the gold does not: 认为-02 :ARG1 有趣-01; 有趣-01 :ARG0 加入-01; 加入-01; 加入-01 :ARG1 演员; and :op3 等; 等; 加入-01 :aspect performance; 有趣-01 :aspect state; 认为-02 :place book; 赞许-01 :ARG0 作者; 赞许-01 :aspect performance
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: 企图-01 :aspect state; date-entity :era 大萧条; 大萧条; 设在-01 :aspect state; but-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 作者; 认为-01 :ARG1 发挥-01; 发挥-01 :ARG1 and; 发挥-01 :mod 好好; 认为-01 :aspect state
  you have, the gold does not: 改造-01 :ARG0 ethnic-group; 企图-01 :aspect endeavor; date-entity :era 萧条; 萧条; 萧条 :mod 大; 大; 设在-01 :aspect performance; but-91 :ARG2 认为-02; 认为-02; 认为-02 :ARG0 作者; 认为-02 :ARG1 发挥-01; 发挥-01 :ARG1 这两点; 这两点; 发挥-01 :polarity - ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 固有(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (show(s1) :same-entity 集(s3)); (人(s2) :same-entity 博士(s3)); (继承-01(s3) :overlap 到-01(s5)); (show(s3) :same-entity 集(s5)); (show(s3) :same-entity 集(s5)); (博士(s3) :same-entity 博士(s5)); (出现-01(s6) :overlap 失踪-01(s6)); (author :full-affirmative 失踪-01(s6)); (发现-01(s7) :before 余下-01(s7)); (余下-01(s7) :after 逃亡-01(s7)); (发现-01(s7) :before 后(s7)); (author :full-affirmative identity-91(s7)); (ethnic-group(s7) :subset-of 人(s7)); (博士(s5) :same-entity 博士(s7)); (document-creation-time :before 掳走-01(s8)); (合成-01(s8) :overlap 具-01(s8)); (人(s7) :same-entity person(s8)); (ethnic-group(s7) :same-entity ethnic-group(s8)) ... (282 more)
  you have, the gold does not: (date-entity(s1) :contained 播放-01(s1)); (document-creation-time :overlap identity-91(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :overlap have-91(s2)); (have-91(s2) :overlap 重-02(s2)); (have-91(s2) :overlap 饰演-01(s2)); (have-91(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap identity-91(s2)); (author :full-affirmative 饰演-01(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :before 讲述-01(s3)); (讲述-01(s3) :overlap 阻止-02(s3)); (阻止-02(s3) :overlap 合作-01(s3)); (阻止-02(s3) :overlap 成功-01(s3)); (author :full-affirmative 成功-01(s3)); (集(s1) :same-entity 集(s3)); (individual-person(s2) :same-entity individual-person(s3)); (document-creation-time :before date-entity(s5)); (date-entity(s5) :overlap 到-01(s5)); (提到-01(s5) :before 到-01(s5)); (见证-01(s5) :overlap 落成-01(s5)); (author :full-affirmative 落成-01(s5)); (individual-person(s3) :same-entity individual-person(s5)); (查明-01(s7) :after 发现-01(s7)); (发现-01(s7) :overlap 余下-01(s7)); (individual-person(s5) :same-entity individual-person(s7)); (发现-01(s7) :after 掳走-01(s8)) ... (307 more)

### Differences between run 2 and the gold

Sentence 1 (《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播)
  the gold has, you do not: and; and :op1 identity-91; 集 :part 系列; 系列 :part show; and :op2 播放-01; 播放-01 :ARG0 company; 播放-01 :ARG1 show
  you have, the gold does not: 系列 :part 集; show :part 系列; 播放-01 :ARG1 集; 播放-01 :place company
Sentence 2 (在 演员 方面 ， 除了 固有 的 戴维 · 田纳特 饰演 博士 和 费马 · 阿吉曼 扮演 的 马莎 · 琼斯 外 ， 出演 戴 立克 人 格拉斯 的 也 有)
  the gold has, you do not: have-91 :ARG0 individual-person; 出演-00 :ARG0 individual-person; individual-person :subtraction and; and :op1 博士; 博士; 饰演-01 :ARG1 博士; and :op2 individual-person; 出演-01 :ARG0 individual-person; 出演-01; 出演-01 :aspect performance; have-91 :ARG1 戏份; have-91 :mod 也; 也; have-91 :topic 演员 ... (1 more)
  you have, the gold does not: have-91 :ARG1 person; person; 出演-00 :ARG0 person; have-91 :ARG2 戏份; have-91 :subtraction and; and :op1 饰演-01; 饰演-01 :ARG1 individual-person; name :op1 "博士"; and :op2 扮演-01; individual-person :name name; name
Sentence 3 (这集 继承 《 戴 立克 在 曼哈顿 》 ， 讲述 戴 立克 试图 通过 帝国大厦 将 所有 人类 改造 成其 同类 ， 在 博士 和 琼斯 的 合作 下 ， )
  the gold has, you do not: 讲述-01 :ARG1 consecutive; consecutive; consecutive :op1 试图-01; 改造-01 :medium building; 试图-01 :aspect performance; consecutive :op2 阻止-02; 阻止-02 :ARG0 众人; 众人; 阻止-02 :mod 成功; 成功; 阻止-02 :reason 合作-01; and :op1 博士; 博士; 合作-01 :aspect performance ... (1 more)
  you have, the gold does not: 讲述-01 :ARG1 and; and :op1 试图-01; 改造-01 :instrument building; 试图-01 :aspect endeavor; and :op2 阻止-02; 阻止-02 :ARG0 人; 人; 人 :quant 众; 众; 阴谋 :possessor ethnic-group; 阻止-02 :manner 合作-01; and; and :op1 individual-person; name :op1 "博士" ... (7 more)
Sentence 4 (这集 最终 共 吸引 697 万人 收看 ， 评价 以 「 不过 不失 」 为主 。)
  the gold has, you do not: 人 :mod 共; 共; 为主-01 :ARG1 不过不失; 不过不失
  you have, the gold does not: 收看-01 :ARG0 人; 为主-01 :ARG1 and; and; and :op1 不过; 不过; and :op2 不失; 不失
Sentence 5 (上集 提到 博士 和 琼斯 到 1930 年 的 纽约 以 见证 帝国大厦 的 落成 。)
  the gold has, you do not: and :op2 博士; 博士; 落成-01 :ARG0 building
  you have, the gold does not: name :op1 "博士"; and :op2 individual-person; individual-person; individual-person :name name; 落成-01 :ARG1 building; name
Sentence 6 (然而 ， 中央公园 出现 大量 失踪人口 。)
  the gold has, you do not: 出现-01 :ARG0 park; 出现-01 :ARG1 人口; 人口; 失踪-01 :ARG0 人口; 失踪-01; 失踪-01 :aspect state; 人口 :quant 大量
  you have, the gold does not: 出现-01 :ARG1 失踪人口; 失踪人口; 失踪人口 :quant 大量; 出现-01 :place park
Sentence 7 (在 查明 后 ， 博士 发现 戴 立克 在 《 背水一战 》 后仅 余下 他们 4 人 ， 并 逃亡 到 这 时代 。)
  the gold has, you do not: 发现-01 :ARG0 博士; 博士; identity-91 :aspect state; 余下-01 :aspect performance; 查明-01 :ARG0 博士
  you have, the gold does not: 发现-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "博士"; name; 余下-01 :aspect state
Sentence 8 (为 壮大 他们 的 势力 ， 他们 把 人类 掳走 ， 并 把 具 智慧 的 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 势力 :mod person
  you have, the gold does not: 壮大-01 :ARG0 person; 势力 :possessor person
Sentence 9 (他们 已 成功 将 首名 人类 — 富商 格拉斯 改造 成戴 立克 人 ， 并 推举 他 为 首领 。)
  the gold has, you do not: identity-91 :ARG0 individual-person; identity-91 :ARG0 富商; 改造-01 :mod 成功; 成功; 推举-01 :ARG1 人类
  you have, the gold does not: identity-91 :ARG2 individual-person; identity-91 :ARG2 富商; 成功-01 :ARG0 改造-01; 成功-01; 成功-01 :aspect state; 推举-01 :ARG1 individual-person
Sentence 10 (格拉斯 称自当 上 戴 立克 人后 ， 他 感觉 到 戴 立克 前所未有 的 体验 — 感情 ， 并 认为 戴 立克 要 真正 的 进步 就 应 拥有 感情 ，)
  the gold has, you do not: identity-91 :ARG0 感情; identity-91 :aspect state; 体验 :possessor ethnic-group; 感觉-01 :aspect performance; and :op2 have-reason-91; have-reason-91 :ARG0 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 拥有-01; 拥有-01 :ARG0 individual-person; individual-person; 感情; 拥有-01 :purpose 进步-01; 拥有-01 :aspect process ... (14 more)
  you have, the gold does not: 合为-01 :ARG1 and; 合为-01 :ARG2 一; 一; 提倡-01 :manner 极力; have-reason-91 :ARG2 and; identity-91 :ARG2 感情; ethnic-group :poss 体验; ethnic-group; ethnic-group :name name; name; name :op1 "戴"; name :op2 "立克"; ethnic-group; ethnic-group :name name ... (14 more)
Sentence 11 (为此 ， 他 打算 把 琼斯 等 人 合成 为 戴 立克 人 。)
  the gold has, you do not: 打算-01 :purpose thing; thing :refer-person 3rd; thing :refer-number singular
  you have, the gold does not: 打算-01 :reason thing
Sentence 12 (博士 不 同意 ， 利用 协助 众人 逃走 。)
  the gold has, you do not: 同意-01 :ARG0 博士; 博士; 同意-01 :aspect performance; and :op2 协助-02; 协助-02 :ARG0 博士; 逃走-01 :aspect performance; 协助-02 :aspect performance
  you have, the gold does not: 同意-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; 同意-01 :aspect state; and :op2 利用-01; 利用-01; 利用-01 :ARG0 individual-person; 利用-01 :ARG1 协助-02; 协助-02 :ARG0 individual-person; 逃走-01 :aspect process; 协助-02 :aspect endeavor; 利用-01 :aspect performance
Sentence 13 (回到 胡佛 村 ， 博士 和 琼斯 告诉 所罗门 戴 立克 将会 发动 一场 袭击 ， 然而 所罗门 认为 可 通过 谈判 化解 这场 危机 。)
  the gold has, you do not: consecutive; consecutive :op1 回到-01; consecutive :op2 告诉-01; and :op1 博士; 博士; 发动-01 :ARG1 袭击; 袭击; 袭击 :quant 1; 袭击 :unit 场; consecutive :op3 but-91; but-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 s13i2; s13i2 ... (8 more)
  you have, the gold does not: and :op1 回到-01; 回到-01 :ARG0 and; and; and :op1 individual-person; name :op1 "博士"; and :op2 告诉-01; individual-person; individual-person :name name; name; 发动-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :quant 1; 袭击-01 :unit 场; 袭击-01 :aspect process ... (8 more)
Sentence 14 (不料 ， 他 也 被 戴 立克 杀害 ， 而 博士 则 在 格拉斯 的 指令 下 被 一众 戴 立克 带到 帝国大厦 的 一个 实验室 。)
  the gold has, you do not: and; and :op1 杀害-01; and :op2 带到-01; 带到-01 :ARG1 博士; 博士; 带到-01 :cause 指令; and :manner 不料
  you have, the gold does not: contrast-91; contrast-91 :ARG1 杀害-01; 杀害-01 :manner 不料; contrast-91 :ARG2 带到-01; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; ethnic-group :mod 一众; 一众; 带到-01 :ARG1 individual-person; name :op1 "博士"; name; 带到-01 :manner 指令 ... (3 more)
Sentence 15 (格拉斯 继续 游说 博士 其 合成 计划 ， 并 退而求其次 ， 指 他们 会 与 戴 立克 人到 一个 新 的 星球 重过 新生 ， 并 改掉 入侵 和 杀戮)
  the gold has, you do not: and :op1 继续-01; 继续-01; 继续-01 :ARG0 individual-person; 继续-01 :ARG1 游说-01; 游说-01 :ARG1 博士; 博士; 计划 :mod 合成-01; 合成-01; 合成-01 :aspect process; 计划 :possessor individual-person; 游说-01 :aspect endeavor; 继续-01 :aspect endeavor; and :op3 consecutive; consecutive ... (20 more)
  you have, the gold does not: and :op1 游说-01; 游说-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 计划 :mod 合成; 合成; 游说-01 :aspect activity; and :op3 指-02; 指-02; 指-02 :ARG0 individual-person; 指-02 :ARG1 and; and :op1 到-01; 到-01 :ARG0 person ... (17 more)
Sentence 16 (博士 同意 ， 并 协助 格拉斯 将 已 死 的 地球 人 注入 戴 立克 的 DNA ， 令 他们 成为 戴 立克 人 。)
  the gold has, you do not: 同意-01 :ARG0 博士; 博士; 同意-01 :aspect state; 协助-02 :ARG0 博士; 注入-01 :ARG0 博士; 注入-01 :ARG1 dna; dna; dna :possessor ethnic-group; 死-01 :mod 已; 已; 成为-01 :ARG2 注入-01; 成为-01 :ARG0 人; 成为-01 :ARG1 人; 成为-01 :aspect performance ... (1 more)
  you have, the gold does not: 同意-01 :ARG0 individual-person; name :op1 "博士"; 同意-01 :aspect performance; 协助-02 :ARG0 individual-person; individual-person; individual-person :name name; 注入-01 :ARG0 individual-person; 注入-01 :ARG1 DNA; DNA; DNA :possessor ethnic-group; name; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 person ... (13 more)
Sentence 17 (此外 ， 格拉斯 又 解释 这 基因工程 需要 大量 能源 ， 故 他们 以 业主 的 身份 于 纽约市 建立 帝国大厦 ， 并 在 天台 安装 一个 特别 的)
  the gold has, you do not: and :op1 implicit-argument; implicit-argument; and :op2 have-reason-91; have-reason-91 :ARG1 解释-01; 解释-01 :ARG3 需要-03; 需要-03; 需要-03 :ARG0 工程; 工程; 工程 :mod 基因; 基因; 需要-03 :aspect state; have-reason-91 :ARG2 and; and; 以-01 :ARG0 person ... (16 more)
  you have, the gold does not: 解释-01 :ARG1 have-reason-91; have-reason-91 :ARG1 and; 建立-01 :place city; 建立-01 :manner 身份; 安装-01 :place 天台; 安装-01 :purpose 以待-01; 以待-01; 以待-01 :ARG0 person; 以待-01 :ARG1 变成-01; 变成-01 :temporal 活跃-01; 活跃-01 :ARG0 耀斑; 以待-01 :aspect state; have-reason-91 :ARG2 需要-01; 需要-01 ... (10 more)
Sentence 18 (这时 ， 基因工程 已 完成 ， 众人 正在 等待 耀斑 的 来临 。 格拉斯 忽然 发现 基因 出现异常 。)
  the gold has, you do not: 完成-01 :ARG0 工程; 工程; 工程 :mod 基因; 完成-01 :mod 已; 已; 人 :refer-number plural; 来临-01 :ARG0 耀斑; 等待-01 :temporal 正在; 正在; 基因
  you have, the gold does not: 完成-01 :ARG1 基因工程; 基因工程; 完成-01 :aspect performance; 人 :quant 众; 众; 来临-01 :ARG1 耀斑; 来临-01 :aspect process; 等待-01 :aspect activity; 异常-01 :aspect state; 发现-01 :aspect performance
Sentence 19 (原来 ， 其余 的 戴 立克 已 对 格拉斯 产生 怀疑 ， 认为 他 的 态度 偏软 ， 与 戴 立克 过去 的 作风 格格不入 ， 因而 在 工程 中动 了)
  the gold has, you do not: have-reason-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 動手脚-00; 動手脚-00; 動手脚-00 :ARG1 工程; 動手脚-00 :aspect performance; 变成-01 :cause 動手脚-00; 变成-01 :ARG0 人类; and :op1 怀疑-01; 怀疑-01 :ARG0 其余; 其余 :part ethnic-group; and :op2 认为-01; 认为-01; 认为-01 :ARG0 ethnic-group ... (8 more)
  you have, the gold does not: and :op1 产生-01; 产生-01; 产生-01 :ARG0 ethnic-group; ethnic-group :mod 其余; 产生-01 :ARG1 怀疑-01; 怀疑-01 :ARG0 ethnic-group; 产生-01 :aspect performance; and :op2 认为-02; 认为-02; 认为-02 :ARG0 ethnic-group; 认为-02 :ARG1 and; and :op1 have-mod-91; have-mod-91 :ARG1 态度; 态度 :possessor individual-person ... (28 more)
Sentence 20 (同时 ， 他们 还 制伏 格拉斯 。)
  the gold has, you do not: 制伏-00 :temporal 同时; 同时; 制伏-00 :mod 还; 还
Sentence 21 (另一边 厢 ， 琼斯 终于 明白 到 博士 此前 在 胡佛 村 给 她 的 指示 ， 于是 与 塔罗 拉走 到 帝国大厦 的 天台 。)
  the gold has, you do not: 指示-02 :ARG0 博士; 博士; 明白-01 :aspect state; 天台 :place building
  you have, the gold does not: 指示-02 :ARG0 individual-person; name :op1 "博士"; 指示-02 :ARG2 person; person; person :refer-person 3rd; person :refer-number singular; 指示-02 :temporal 此前; 此前; 明白-01 :aspect performance; and :op2 individual-person; individual-person; individual-person :name name; building :part 天台; name
Sentence 22 (博士 这时 也 赶到 天台 ， 并 试图 拆 走 那 接收器 ， 非但 未能 成功 ， 反而 被 闪电 击致 昏倒 。)
  the gold has, you do not: and; and :op1 赶到-01; 赶到-01 :ARG0 博士; 博士; 赶到-01 :mod 也; 也; and :op2 试图-01; 试图-01 :ARG0 博士; 试图-01 :ARG1 拆走; 拆走; 拆走 :ARG0 博士; 拆走 :ARG1 接收器; 拆走 :aspect process; 试图-01 :aspect performance ... (7 more)
  you have, the gold does not: consecutive; consecutive :op1 赶到-01; 赶到-01 :ARG0 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; consecutive :op2 试图-01; 试图-01 :ARG0 individual-person; 试图-01 :ARG1 拆走-01; 拆走-01; 拆走-01 :ARG0 individual-person; 拆走-01 :ARG1 接收器; 拆走-01 :aspect process ... (8 more)
Sentence 23 (此时 ， 戴 立克 派出 猪 奴隶 试图 杀掉 博士 ， 在 琼斯 出手 相救 下 博士 幸免于难 。)
  the gold has, you do not: 派出-01 :ARG1 试图-01; 杀掉-01 :ARG1 博士; 博士; 幸免于难-01 :ARG0 博士; 幸免于难-01 :reason and; and; and :op1 出手-01; 出手-01; 出手-01 :ARG0 individual-person; 出手-01 :aspect performance; and :op2 相救-00; 幸免于难-01 :aspect state
  you have, the gold does not: 派出-01 :ARG2 试图-01; 杀掉-01 :ARG1 individual-person; name :op1 "博士"; 幸免于难-01 :ARG1 individual-person; 幸免于难-01 :manner 相救-00; individual-person; individual-person :name name; name; 相救-00 :ARG1 individual-person; 幸免于难-01 :aspect performance
Sentence 24 (不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。)
  the gold has, you do not: 醒来-01 :ARG0 博士; 博士; 后 :ARG0 不久; 醒来-01 :aspect state; 意识-01 :ARG0 博士; 改造-01 :ARG1 人们; 改造-01 :ARG2 ethnic-group; 改造-01 :mod 已; 已
  you have, the gold does not: 醒来-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 后 :op1 不久; 醒来-01 :aspect performance; 意识-01 :ARG0 individual-person; 改造-01 :ARG1 人; 人; 人 :mod 人们; 改造-01 :ARG2 人; 人; 人 :mod ethnic-group; name ... (2 more)
Sentence 25 (博士 深信 戴 立克 会 将 更 多 的 人类 拿 去 改造 ， 于是 诱使 戴 立克 来到 塔罗 拉 工作 的 剧院 。)
  the gold has, you do not: have-reason-91 :ARG0 深信-01; 深信-01 :ARG0 博士; 博士; 诱使-00 :ARG0 博士; ethnic-group; ethnic-group :name name; name :op1 "戴"; name :op2 "立克"; 工作-01 :place 剧院; 工作-01 :aspect habitual; 来到-01 :aspect performance
  you have, the gold does not: 诱使-00 :ARG0 individual-person; name :op1 "博士"; 工作-01 :ARG1 剧院; individual-person; individual-person :name name; 工作-01 :aspect activity; 来到-01 :aspect process; have-reason-91 :ARG2 深信-01; 深信-01 :ARG0 individual-person
Sentence 26 (戴 立克 发现 博士 的 踪影 后 试图 杀死 他 ， 格拉斯 舍身 取命 救 了 博士 一把 。)
  the gold has, you do not: consecutive; consecutive :op1 试图-01; 杀死-01 :ARG1 博士; 博士; 踪影 :possessor 博士; consecutive :op2 舍身取命-00; 舍身取命-00 :ARG0 individual-person; consecutive :op3 救-01; 救-01 :ARG1 博士
  you have, the gold does not: and; and :op1 试图-01; 杀死-01 :ARG1 individual-person; name :op1 "博士"; 杀死-01 :aspect process; 踪影 :possessor individual-person; 发现-01 :aspect performance; 试图-01 :aspect endeavor; and :op2 救-01; individual-person; individual-person :name name; name; 救-01 :ARG1 individual-person; 救-01 :manner 舍身取命-00 ... (1 more)
Sentence 27 (戴 立克 见 此令 刚 被 改造 的 戴 立克 攻击 博士 ， 然而 ， 他们 不但 没有 服从 指令 ， 反向 戴 立克 开火 。)
  the gold has, you do not: but-91 :ARG0 consecutive; consecutive; consecutive :op1 见-01; 见-01; 见-01 :ARG0 ethnic-group; 见-01 :ARG1 此; 此; 见-01 :aspect state; consecutive :op2 令-01; 令-01; 令-01 :ARG0 ethnic-group; 令-01 :ARG1 ethnic-group; 令-01 :ARG2 攻击-01; 攻击-01 :ARG1 博士 ... (7 more)
  you have, the gold does not: and; and :op1 让-02; 让-02; 让-02 :ARG0 ethnic-group; 让-02 :ARG1 ethnic-group; 让-02 :ARG2 攻击-01; 攻击-01 :ARG1 individual-person; individual-person; individual-person :name name; name; name :op1 "博士"; 让-02 :aspect performance; and :op2 but-91; but-91 :ARG2 and ... (14 more)
Sentence 28 (原来 ， 博士 在 协助 格拉斯 进入 基因工程 时 还 悄悄地 加入 时间 领主 的 基因 ， 使得 被 改造 的 戴 立克 有 了 反抗 意识 。)
  the gold has, you do not: have-reason-91 :ARG2 加入-02; 加入-02; 加入-02 :ARG0 博士; 博士; 加入-02 :ARG2 基因; 领主 :part 基因; 加入-02 :aspect performance; 加入-02 :causer have-91; have-91 :ARG0 ethnic-group; have-91 :ARG1 意识; 意识 :mod 反抗-01; 反抗-01; 反抗-01 :aspect habitual; 加入-02 :temporal 协助-02 ... (5 more)
  you have, the gold does not: have-reason-91 :ARG1 implicit-predicate; implicit-predicate; have-reason-91 :ARG2 加入-01; 加入-01; 加入-01 :ARG0 individual-person; name :op1 "博士"; 加入-01 :ARG1 基因; 基因 :possessor 领主; 加入-01 :manner 悄悄地; 悄悄地; 加入-01 :temporal 协助-02; 协助-02 :ARG0 individual-person; individual-person; individual-person :name name ... (12 more)
Sentence 29 (戴 立克 不 敌 强劲 的 火力 袭击 ， 几乎 全军覆没 ， 硕果仅存 的 一台 决定 逃到 别 一个 时空 。)
  the gold has, you do not: 不敌-01 :ARG1 袭击; 袭击; 袭击 :mod 火力; 袭击 :mod 强劲; 不敌-01 :aspect state; 全军覆没-01 :aspect state; 决定-01 :aspect state
  you have, the gold does not: 不敌-01 :ARG1 袭击-01; 袭击-01; 袭击-01 :ARG0 火力; 火力 :mod 强劲; 袭击-01 :aspect performance; 不敌-01 :aspect performance; 全军覆没-01 :ARG0 ethnic-group; 全军覆没-01 :aspect performance; 逃到-01 :ARG0 台; 决定-01 :aspect performance
Sentence 30 (在 与 培 罗拉 等 人 道别 外 ， 博士 和 钟斯 回到 自由 神像 底部 ， 乘坐 TARDIS 离开 。)
  the gold has, you do not: and :op1 博士; 博士; 乘坐-01 :aspect state
  you have, the gold does not: name :op1 "博士"; and :op1 individual-person; individual-person; individual-person :name name; name; 乘坐-01 :aspect performance
Sentence 31 (这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。)
  the gold has, you do not: 同类 :possessor ethnic-group; have-91 :ARG0 ethnic-group; have-91 :ARG1 计划; have-91 :mod 就; 就
  you have, the gold does not: have-91 :ARG1 ethnic-group; have-91 :ARG2 计划
Sentence 32 (而 在 系列 8 的 《 》 一 集中 ， 就 亲眼目睹 到 神秘 女子 克拉拉 · 奥 斯瓦尔德 成为 戴 立克 。)
  the gold has, you do not: 成为-01 :ARG0 individual-person; identity-91 :aspect state; 成为-01 :ARG1 ethnic-group; 目睹-01 :mod 亲眼; 目睹-01 :aspect state
  you have, the gold does not: 成为-01 :ARG1 individual-person; 成为-01 :ARG2 ethnic-group; 目睹-01 :place 集; 集; 集 :quant 1; 系列 :part 集; 系列; 系列 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 8; 目睹-01 :manner 亲眼; 目睹-01 :aspect performance
Sentence 33 (这集 也 不是 首部 以 帝国大厦 为 背景 的 《 异世 奇人 》 剧集 ， 早 在 1966 年 的 《 追捕 》 中 就 到 过 这儿 ， 而 他 的 对)
  the gold has, you do not: show :part 剧集; name :op1 异世; 异世; name :op2 奇人; 奇人; show :ord ordinal-entity; 为-02 :ARG0 show; 到-01 :ARG1 这儿; 这儿; 到-01 :mod 就; 就; 到-01 :temporal show; show :temporal date-entity; 到-01 :mod 早 ... (1 more)
  you have, the gold does not: 剧集 :ord ordinal-entity; 剧集 :mod show; name :op1 "异世"; name :op2 "奇人"; 为-02 :ARG0 剧集; 到-01 :ARG0 person; 到-01 :ARG1 building; 到-01 :temporal date-entity; 到-01 :place show
Sentence 34 (另外 ， 塔罗 拉 与 琼斯 闲聊 时问 她 如何 认识 博士 ， 琼斯 指 他们 是 在 医院 相识 的 ， 指 的 是 《 史密斯 与 琼斯 》 二人 初次)
  the gold has, you do not: consecutive; consecutive :op1 问-01; 认识-01 :ARG1 博士; 博士; 问-01 :temporal 时; 时; 时 :op1 闲聊-01; name :op1 "塔罗拉"; consecutive :op2 指-02; 相识-01 :ARG0 and; and :op1 individual-person; and :op2 博士; 相识-01 :place 医院; 医院 ... (6 more)
  you have, the gold does not: and :op1 问-01; name :op1 "塔罗"; name :op2 "拉"; 认识-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "博士"; 问-01 :temporal 闲聊-01; and :op2 指-02; 相识-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 相识-01 :place facility ... (9 more)
Sentence 35 (《 戴 立克 的 进化 》 的 剧本 原本 由 史蒂芬 · 莫法特 编写 ， 但 后来 他 出任 《 眨眼 》 的 编剧 ， 这集 的 剧本 才 交由 负责 。)
  the gold has, you do not: but-91 :ARG1 编写-01; 编写-01 :mod 原本; but-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG0 出任-01; 出任-01 :ARG1 编剧-00; 编剧-00; 编剧-00 :ARG1 show; 编剧-00 :aspect habitual; have-reason-91 :ARG1 交由-01; 交由-01 :ARG2 负责-01; 负责-01; 负责-01 :ARG1 剧本; 负责-01 :aspect state ... (3 more)
  you have, the gold does not: and; and :op1 编写-01; 编写-01 :temporal 原本; and :op2 but-91; but-91 :ARG2 and; and; and :op1 出任-01; 出任-01 :ARG1 编剧; 编剧; have-org-role-92 :ARG3 编剧; have-org-role-92; have-org-role-92 :ARG2 show; and :op2 交由-01; 交由-01 :ARG1 剧本 ... (2 more)
Sentence 36 (同时 ， 这集 的 背景 设在 1930 年 是 特意 安排 的 ， 戴维斯 认为 过去 两个 系列 过于 侧重于 当代 与 未来 ， 故此 他 认为 制作 与)
  the gold has, you do not: 背景 :possessor 集; have-reason-91 :ARG0 认为-01; 认为-01; 认为-01 :ARG0 individual-person; 认为-01 :ARG1 侧重-01; 侧重-01; 侧重-01 :ARG1 系列; 系列 :unit 个; 个; 侧重-01 :ARG2 and; 侧重-01 :aspect state; 侧重-01 :mod 过于; 过于; 认为-01 :aspect state ... (8 more)
  you have, the gold does not: 集 :part 背景; have-reason-91 :ARG1 认为-02; 认为-02; 认为-02 :ARG0 individual-person; 认为-02 :ARG1 吸引-01; 吸引-01 :ARG0 制作-01; 制作-01; 制作-01 :ARG1 剧集; 有关-01 :ARG0 剧集; 有关-01; 有关-01 :ARG2 凡; 凡; 凡 :mod 过; 过 ... (14 more)
Sentence 37 (为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 )
  the gold has, you do not: 电影 :temporal 旧时; 电影 :quant 一些; 一些; thing :refer-person 3rd; thing :refer-number singular; 观看-01 :aspect habitual; 为-02 :cause 观看-01; 为-02 :ARG0 individual-person; 背景 :possessor 集; 为-02 :aspect state
  you have, the gold does not: and; and :op1 观看-01; 电影 :mod 旧时; 观看-01 :aspect performance; and :op2 让-02; 让-02; 让-02 :ARG0 thing; thing; 让-02 :ARG1 individual-person; 让-02 :ARG2 为-02; 集 :part 背景; 为-02 :aspect performance; 让-02 :aspect performance
Sentence 38 (这集 的 初稿 与 最终 的 剧本 有 不少 出入 。)
  the gold has, you do not: have-91 :ARG0 and; and :op1 稿; 稿; 集 :part 稿; 稿 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 1; have-91 :ARG1 出入
  you have, the gold does not: have-91 :ARG1 and; and :op1 初稿; 初稿; 集 :part 初稿; 集 :part 剧本; have-91 :ARG2 出入
Sentence 39 (比如 雷娜 起初 打算 把 背景 设在 酒吧 内 ， 但 剧集 的 执行 制作 人及 总 编剧 拉塞尔 · T · 戴维斯 认为 酒吧 播出 的 爵士乐 的 风)
  the gold has, you do not: implicit-argument; implicit-argument :example have-reason-91; have-reason-91; have-reason-91 :ARG1 but-91; but-91 :ARG1 打算-01; 设在-01 :aspect state; 打算-01 :aspect state; but-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 individual-person; identity-91 :ARG0 individual-person; identity-91; identity-91 :ARG1 and; and :op1 制作人 ... (17 more)
  you have, the gold does not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 and; and :op1 打算-01; 设在-01 :aspect process; 打算-01 :temporal 起初; 起初; 打算-01 :aspect endeavor; and :op2 but-91; but-91 :ARG2 认为-02; 认为-02; 认为-02 :ARG0 individual-person; have-org-role-92 :ARG1 individual-person ... (21 more)
Sentence 40 (此外 ， 塔罗 拉 在 帝国大厦 发现 一个 因 装满 改造 戴 立克 人 实验 失败 品 的 笼子 的 情节 也 被 删除 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 删除-01; 发现-01 :ARG0 情节; name :op1 "塔罗拉"; 装满-01 :ARG2 building; 装满-01 :ARG1 失败品; 实验-01 :ARG1 失败品; 实验-01; 实验-01 :aspect performance; identity-91 :ARG0 实验-01; identity-91 :ARG1 改造-01; 改造-01 :ARG2 人 ... (3 more)
  you have, the gold does not: identity-91 :ARG1 情节; identity-91 :ARG2 发现-01; name :op1 "塔罗"; name :op2 "拉"; 笼子 :quant 1; 笼子 :unit 个; 个; 装满-01 :ARG1 笼子; 装满-01 :ARG2 失败品; 失败品 :mod 实验; 实验; 实验 :mod 改造-01; 改造-01 :ARG2 ethnic-group; name :op3 "人"
Sentence 41 (这集 的 大部份 镜头 都 在 纽约 取景 ， 其中 包括 中央公园 、 帝国大厦 和 自由 神像 。)
  the gold has, you do not: and :op1 取景-01; 取景-01 :ARG1 city; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 镜头; 包括-01 :ARG0 镜头; and
  you have, the gold does not: 取景-01 :ARG1 镜头; 取景-01 :place city; 包括-01 :ARG0 city
Sentence 42 (尽管 拍摄 地点 众多 ， 导演 占士 · 史唐 只用 了 3 天 就 完成 所有 外景 拍摄 。)
  the gold has, you do not: but-91; but-91 :ARG0 众多-01; 拍摄-01 :place 地点; but-91 :ARG1 完成-01; identity-91 :aspect state; 拍摄-01 :aspect habitual; 拍摄-01 :quant 所有; 拍摄-01 :place 外景
  you have, the gold does not: 拍摄-01 :ARG1 外景; 外景 :quant 所有; 拍摄-01 :aspect performance; 完成-01 :concession 众多-01; 地点 :purpose 拍摄-01
Sentence 43 (其余 的 镜头 则 在 英国 取景 ， 位于 卡迪夫 的 布特 公园 充当 胡佛 村 ， 剧院 在 朗 达喀尔 嫩 塔夫 的 拍摄 。)
  the gold has, you do not: and :op1 and; and; 取景-01 :ARG1 country; and :op2 implicit-predicate; implicit-predicate; implicit-predicate :ARG1 其余; 充当-01 :ARG1 park; 充当-01 :ARG2 city-district; name :op1 "朗达卡嫩塔夫"
  you have, the gold does not: 取景-01 :ARG1 其余; 取景-01 :place country; 充当-01 :ARG0 park; 充当-01 :ARG1 city-district; name :op1 "朗"; name :op2 "达喀尔嫩"; name :op3 "塔夫"
Sentence 44 (虽然 这集 是 在 美国 实景拍摄 ， 考虑 到 剧情 需要 ， 一些 地标 之间 的 距离 被 修改 。)
  the gold has, you do not: but-91; but-91 :ARG1 拍摄-01; 拍摄-01; 拍摄-01 :ARG1 实景; 实景; 集 :part 实景; 拍摄-01 :place country; 拍摄-01 :aspect habitual; but-91 :ARG2 修改-01; 修改-01 :ARG1 距离; 距离; identity-91 :ARG0 距离; identity-91; identity-91 :ARG1 之间 ... (3 more)
  you have, the gold does not: 修改-01 :ARG1 距离-01; 距离-01; 距离-01 :ARG1 之间; 距离-01 :aspect state; 需要-01 :ARG0 剧情; 考虑-01 :aspect performance; 修改-01 :concession 实景拍摄-00; 实景拍摄-00; 实景拍摄-00 :ARG1 集; 实景拍摄-00 :place country; 实景拍摄-00 :aspect performance
Sentence 45 (比如 在 剧中 胡佛 村 可 清楚 地 看到 帝国大厦 的 正面 ， 而 事实上 ， 中央公园 与 这 大厦 的 距离 为 2 公里 左右 ， 故 这 设定 是)
  the gold has, you do not: implicit-argument; implicit-argument :example and; and :op1 have-reason-91; have-reason-91 :ARG1 and; and; and :op1 看到-01; 看到-01 :place 中; 中; 中 :op1 剧; 剧; and :op2 but-91; but-91; but-91 :ARG2 距离-01; and ... (6 more)
  you have, the gold does not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 contrast-91; contrast-91; contrast-91 :ARG1 看到-01; 看到-01 :manner 清楚; 清楚; contrast-91 :ARG2 have-reason-91; have-reason-91 :ARG1 错-01; have-reason-91 :ARG2 距离-01; and :op2 大厦; 大厦; 大厦 :mod 这 ... (2 more)
Sentence 46 (此外 ， 剧中 的 自由 神像 和 帝国大厦 的 距离 相当 有限 ， 但 事实上 两者 的 距离 是 8 公里 。)
  the gold has, you do not: and :op1 implicit-predicate; implicit-predicate; but-91 :ARG1 有限-01; 有限-01 :ARG1 距离-01; 距离-01 :ARG0 and; work-of-art :place 剧中; 有限-01 :mod 相当; 相当; 距离-01; distance-quantity :value 8; 距离-01 :aspect state; 距离-01 :mod 事实上; 事实上
  you have, the gold does not: and :op1 有限-01; 有限-01 :ARG0 距离; 距离; 距离 :mod and; 距离 :place 剧中; 有限-01 :degree intensifier; distance-quantity :quant 8
Sentence 47 (这集 的 拍摄 过程 遇到 一些 障碍 。)
  the gold has, you do not: 遇到-01 :duration 拍摄-01; 拍摄-01 :aspect performance; 遇到-01 :aspect state
  you have, the gold does not: 遇到-01 :ARG0 过程; 过程; 过程 :topic 拍摄-01; 拍摄-01 :aspect habitual; 遇到-01 :aspect performance
Sentence 48 (首先 是 经费 的 问题 ， 雷娜 原先 打算 把 TARDIS 停泊 在 百老汇 剧院 的 屋顶 ， 但 考虑 到 资金 有限 ， 只能 把 地点 改 在 自)
  the gold has, you do not: and :op1 exist-91; identity-91 :ARG2 but-91; but-91 :ARG1 打算-01; 停泊-01 :ARG0 ship; 停泊-01 :ARG1 屋顶; 打算-01 :aspect state; 打算-01 :mod 原先; 改-01 :ARG2 下; 下; 下 :op1 work-of-art; 考虑-01 :aspect state
  you have, the gold does not: identity-91 :ARG2 and; and :op1 打算-01; 停泊-01 :ARG0 individual-person; 停泊-01 :ARG1 ship; 停泊-01 :place 屋顶; 打算-01 :temporal 原先; 打算-01 :aspect endeavor; and :op2 but-91; 改-01 :ARG0 individual-person; 改-01 :ARG2 之下; 之下; 之下 :op1 work-of-art; 考虑-01 :aspect performance
Sentence 49 (然后 是 道具 问题 ， 剧组 直到 拍摄 前一刻 才 发现 未有 准备 格拉斯 的 特制 手套 。)
  the gold has, you do not: and; and :op1 implicit-predicate; implicit-predicate; and :op2 exist-91; 发现-01 :aspect state; 直到 :op1 temporal-quantity; temporal-quantity; temporal-quantity :mod 前; 前; 前 :op1 拍摄-01; temporal-quantity :unit 刻; 刻; temporal-quantity :value 1; 发现-01 :mod 才 ... (2 more)
  you have, the gold does not: 准备-01 :ARG0 剧组; 准备-01 :polarity -; 直到 :op1 前一刻; 前一刻; 前一刻 :op1 拍摄-01; 拍摄-01 :aspect process; 发现-01 :aspect performance
Sentence 50 (为 解决 这 问题 ， 剧组 只能 要求 演员 戴上 烧焊 专用 的 皮制 手套 。)
  the gold has, you do not: 要求-01 :aspect state; 要求-01 :mod 只能; 只能
  you have, the gold does not: 解决-01 :ARG0 剧组; 要求-01 :aspect performance
Sentence 51 (还有 拍摄 难题 ， 在 中央公园 的 其中 一幕 就 因 光线 不足 而 被迫 延迟 拍摄 。)
  the gold has, you do not: and; and :op1 难题; 难题 :mod 拍摄-01; 延迟-01 :ARG0 拍摄-01; 拍摄-01 :aspect habitual; 延迟-01 :aspect state; 被迫-01 :aspect state; identity-91 :aspect state
  you have, the gold does not: exist-91; exist-91 :ARG1 难题; 难题 :topic 拍摄-01; 延迟-01 :ARG1 拍摄-01; 拍摄-01 :aspect performance; 延迟-01 :aspect performance; 被迫-01 :aspect performance; exist-91 :aspect state
Sentence 52 (《 戴 立克 的 进化 》 于 2007 年 4 月 28 日 在 BBC One 首播 ， 这集 共 吸引 697 万人 收看 ， 在 该 星期 的 收视 排)
  the gold has, you do not: 首播-01 :ARG0 company; 吸引-02 :ARG0 show; 吸引-02 :mod 共; 共; 名列-01 :ARG0 show; 名列-01 :aspect state
  you have, the gold does not: 首播-01 :place company; 吸引-02 :ARG0 集; 集; 集 :mod 这; 这; 收看-01 :ARG0 人; 名列-01 :ARG0 集; 名列-01 :aspect performance
Sentence 53 (在 欣赏 指数 方面 ， 这集 的 得分 是 85 分 。 影评人 大致 满意 这集 。)
  the gold has, you do not: 得分-00 :ARG0 集; 得分-00 :aspect performance; 满意-01 :mod 大致; and :topic 指数; 欣赏-01 :degree 指数; 欣赏-01; 欣赏-01 :aspect habitual
  you have, the gold does not: 得分-00 :ARG1 集; 得分-00 :topic 指数; 指数 :mod 欣赏; 欣赏; 得分-00 :aspect state; 集; 集 :mod 这; 这; 满意-01 :manner 大致
Sentence 54 (《 IGN 》 的 特 拉维斯 · 费科 在 10 分 为 满分 下 给 了 这集 「 不过 不失 」 的 6.7 分 ， 他 欣赏 田纳特 和 阿吉曼 的 化)
  the gold has, you do not: have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 company; 给-01 :ARG1 集; 给-01 :ARG2 score-on-scale-91; have-mod-91 :ARG1 score-on-scale-91; have-mod-91; have-mod-91 :ARG2 不过不失; have-mod-91 :aspect state; and :op1 反应-01; 反应-01; 反应-01 :ARG0 化学; 化学; 反应-01 :ARG1 and; 反应-01 :aspect performance ... (14 more)
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 company; 给-01 :ARG1 score-on-scale-91; score-on-scale-91 :mod 不过不失; 给-01 :ARG2 集; and :op1 化学反应; 化学反应; 化学反应 :mod and; and :op2 化妆; 化妆; 化妆 :possessor 奴隶; 人性化 :possessor ethnic-group; have-91 :ARG1 集; 集 ... (8 more)
Sentence 55 (娱乐 报纸 《 影音 俱乐部 》 的 阿拉斯 代尔 给 这集 B 的 评分 ， 赞扬 琼斯 在 剧中 起到 的 作用 和 配角 们 的 演出 ， 但 同时 ， )
  the gold has, you do not: name :op1 "阿拉斯"; name :op2 "代尔"; have-org-role-91 :ARG0 individual-person; have-org-role-91 :ARG1 newspaper; newspaper :ARG1 identity-91; identity-91 :aspect state; 给-01 :ARG1 集; 给-01 :ARG2 score-on-scale-91; and :op1 作用-01; 作用-01; 作用-01 :ARG0 individual-person; 作用-01 :place 剧中; 作用-01 :aspect performance; and :op2 演出-01 ... (25 more)
  you have, the gold does not: name :op1 "阿拉斯代尔"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 newspaper; identity-91 :ARG1 newspaper; 给-01 :ARG1 score-on-scale-91; 给-01 :ARG2 集; and :op1 作用; 作用; 作用 :possessor individual-person; 起到-01 :ARG1 作用; 起到-01; 起到-01 :ARG0 individual-person; 起到-01 :place 剧中; 起到-01 :aspect performance ... (24 more)
Sentence 56 (《 DVD Talk 》 的 尼克 · 里昂斯 喜欢 戴 立克 人 ， 但 也 指 这 集以 「 杀戮 和 逃跑 」 为主 ， 令人 觉得 沉闷 。)
  the gold has, you do not: and :op1 杀戮-01; 杀戮-01; 杀戮-01 :aspect process; and :op2 逃跑-01; 逃跑-01; 逃跑-01 :aspect process; 觉得-01 :cause 为主-01; 觉得-01 :ARG1 沉闷; 沉闷; 指-02 :aspect state
  you have, the gold does not: and :op1 杀戮; 杀戮; and :op2 逃跑; 逃跑; 觉得-01 :cause 指-02; 觉得-01 :ARG1 沉闷-01; 沉闷-01; 沉闷-01 :ARG0 集; 沉闷-01 :aspect state; 指-02 :aspect performance
Sentence 57 (在 《 谁 是 博士 》 （ Who Is the Doctor ） 一书 中 ， 作者 认为 加入 如 安德鲁 · 嘉菲 和 赖安 · 卡恩斯 等 美国 演员)
  the gold has, you do not: implicit-predicate :ARG0 作者; implicit-predicate; implicit-predicate :ARG1 book; 认为-02 :ARG1 加入-02; 加入-02; 加入-02 :ARG1 演员; 加入-02 :aspect performance; 认为-02 :ARG2 事; 事 :value 1; 有趣-01 :ARG0 事; 有趣-01; 赞许-01 :aspect state
  you have, the gold does not: 认为-02 :ARG1 identity-91; identity-91 :ARG1 加入-01; 加入-01; 加入-01 :ARG1 演员; and :op3 等; 等; 加入-01 :aspect performance; identity-91 :ARG2 事; 事 :quant 1; 事 :mod 有趣; 有趣; identity-91 :aspect state; 认为-02 :place book; identity-91 ... (2 more)
Sentence 58 (尽管 作者 还 欣赏 戴 立克 企图 改造 人类 和 把 背景 设在 大 萧条 的 纽约市 ， 但 他 认为 雷娜 未有 好好 发挥 这两点 ， 令 故事 的 )
  the gold has, you do not: but-91 :ARG1 欣赏-01; 企图-01 :aspect state; 设在-01 :aspect state; but-91 :ARG2 认为-01; 认为-01; 认为-01 :ARG0 作者; 认为-01 :ARG1 发挥-01; 发挥-01 :ARG1 and; 发挥-01 :mod 好好; 深度 :possessor 故事; 认为-01 :aspect state
  you have, the gold does not: but-91 :ARG1 认为-02; 认为-02; 认为-02 :ARG0 作者; 认为-02 :ARG1 发挥-01; 发挥-01 :ARG1 点; 点; 点 :mod 这两; 这两; 发挥-01 :manner 好好; 发挥-01 :polarity -; 故事 :part 深度; 认为-02 :aspect state; but-91 :ARG2 欣赏-01; 改造-01 :ARG0 ethnic-group ... (2 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (identity-91(s1) :overlap 播放-01(s1)); (播放-01(s1) :overlap date-entity(s1)); (出演-00(s2) :overlap 固有(s2)); (固有(s2) :overlap 扮演-01(s2)); (扮演-01(s2) :overlap 重-02(s2)); (document-creation-time :before 出演-00(s2)); (author :full-affirmative 固有(s2)); (继承-01(s3) :overlap 讲述-01(s3)); (改造-01(s3) :after 阻止-02(s3)); (阻止-02(s3) :after 合作-01(s3)); (document-creation-time :before 继承-01(s3)); (show(s1) :same-entity 集(s3)); (人(s2) :same-entity 博士(s3)); (吸引-02(s4) :overlap 为主-01(s4)); (继承-01(s3) :overlap 到-01(s5)); (document-creation-time :before 提到-01(s5)); (show(s3) :same-entity 集(s5)); (show(s3) :same-entity 集(s5)); (博士(s3) :same-entity 博士(s5)); (到-01(s5) :after 出现-01(s6)); (出现-01(s6) :overlap 失踪-01(s6)); (author :full-affirmative 失踪-01(s6)); (发现-01(s7) :before 余下-01(s7)); (余下-01(s7) :after 逃亡-01(s7)); (余下-01(s7) :overlap 逃亡-01(s7)); (发现-01(s7) :before 后(s7)); (author :full-affirmative identity-91(s7)); (ethnic-group(s7) :subset-of 人(s7)) ... (308 more)
  you have, the gold does not: (date-entity(s1) :contained 播放-01(s1)); (播放-01(s1) :overlap identity-91(s1)); (identity-91(s1) :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (document-creation-time :before have-91(s2)); (have-91(s2) :overlap 饰演-01(s2)); (have-91(s2) :overlap 扮演-01(s2)); (have-91(s2) :overlap 重-02(s2)); (author :full-affirmative 饰演-01(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :before 讲述-01(s3)); (讲述-01(s3) :overlap 继承-01(s3)); (讲述-01(s3) :overlap 阻止-02(s3)); (阻止-02(s3) :overlap 合作-01(s3)); (阻止-02(s3) :overlap 成功-01(s3)); (author :full-affirmative 成功-01(s3)); (individual-person(s2) :same-entity individual-person(s3)); (document-creation-time :before 为主-01(s4)); (讲述-01(s3) :after 提到-01(s5)); (提到-01(s5) :overlap 到-01(s5)); (见证-01(s5) :overlap 落成-01(s5)); (date-entity(s5) :overlap 到-01(s5)); (document-creation-time :before date-entity(s5)); (author :full-affirmative 落成-01(s5)); (individual-person(s3) :same-entity individual-person(s5)); (提到-01(s5) :after 出现-01(s6)); (document-creation-time :before but-91(s6)); (发现-01(s7) :overlap 余下-01(s7)) ... (284 more)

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
