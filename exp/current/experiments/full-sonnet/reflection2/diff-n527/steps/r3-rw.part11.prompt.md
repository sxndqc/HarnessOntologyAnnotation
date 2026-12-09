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
  - a TV episode article (异世 奇人 / Doctor Who, 《 戴 立克 的 进化 》): plot, production, filming, ratings, reviews;
  - biographies (the military conductor 于海: career posts, 政协, the 国歌法), TV shows and stations, reality-show season summaries (天桥 骄子 第十一季), plot summaries;
  - products, tech, religion, history and culture; disasters and weather; war; education policy.
- The gold follows the Chinese wording closely and stays shallow. Annotate what the words say. Do not add structure the words do not express, and do not put in a verb that is not written.
- **Words the runs drop again and again: keep them as nodes.** In every practice document both runs left out the adverbs 已经/已, 也, 亦, 仍/仍然, 都, 甚至, 还, 竟然, 依然, 就, 才, 早, 只能, 相当, 事实上 and 同时. The episode article alone lost 12 of them: 也 有 很重 的 戏份, 已 死, 已 完成, 同时 ， 他们 还 制伏, 也 赶到, 已 被 改造, 就 有 此 计划, 早 … 就 到 过, 才 交由, 才 发现, 只能 要求.
  - Write each one as `:mod (word)`. `同时` → `:temporal (同时)`; `正在` → `:temporal (正在)` also occurred.
  - Examples: 一份 已经 停止 发行 的 小报 → `(小报 :ARG1-of (发行-01 :ARG1-of (停止-01 :mod (已经) :aspect state) :aspect habitual))`; 仍 继续 发行 → `(继续-01 :mod (仍) …)`; 也 成 了 特色 → `(成-01 … :mod (也))`.
- **Hard format rules. Every practice run broke several of them:**
  - Write exactly one rooted graph per sentence. Never write `multi-sentence` or a second graph.
    - Join the clauses with `and`, `consecutive`, `but-91`, `contrast-91`, `have-cause-91`/`have-reason-91` or `:cause`.
    - When a line has a 。 inside it, group the clauses by part. The top `and` gets one child per part, and each part with several clauses becomes its own `and`. Do not write a flat `and` with op1…op6.
    - **Group clauses by subject even when there is no 。.** Clauses that share a new subject form a nested `and`.
      - A 开火 ， B 投诉 并 要求 … → `(and 开火 (and 投诉 要求))`.
      - X 宣布 … 并 指出 … ， 领袖 表示 … 并 谴责 … → `(and 宣布 指出 (and 表示 谴责))`.
      - Exception, from the season-summary gold: when one person does two parallel acts (提姆·冈恩 亲自 拜访 和 指导 X), write them as flat ops of the top `and`, with the shared `:temporal`/`:manner` re-entrant on both.
    - **"X 是 Y ， (X) 做 A ， 并 做 B" → a top `and` of identity-91, A and B, with X re-entrant as the subject of A and B.** Never hang A and B under Y as `:ARG0-of` relative clauses.
      - Example: 城市 电视 是 … 电视台 ， 大部分 时段 以 普通话 广播 ， 并设 … 时段 → `(and (identity-91 …) (广播-01 :ARG0 s1c …) (设-01 …))`.
      - Example: 《 T 》 是 … 系列 3 的 第 5 集 ， 于 date 在 BBC One 播放 → `(and (identity-91 :ARG1 (show "T") :ARG2 (集 :ord 5 :part (系列 :ord 3 :part (show …)))) (播放-01 :ARG0 (company "BBC" "One") :ARG1 show :temporal date))`. Both runs hung 播放 under 集 with the channel as `:place`. Wrong.
  - **Define each variable only once in the whole document. Check this before you finish.** In long sentences, use numbered variables (s40x1, s40x2, …).
  - **Never write `:modal-strength` inside a graph.** Modal strength goes only in the document-level `:modal` triples.
  - Never write any of these inside a graph: `:modal`, `:domain`, `:poss`/`:poss-of`, `:location`, `:example-of`, `:subset-of`, `:include-of`, `:mod-of`, `:after`/`:before`, `:beneficiary`, `:appositive`, `:contrast`, `:compare`, `:content`, `:result`, `:end-state` on nouns, `:time` outside a date-entity, `:participant`, `:range` outside an ordinal-entity. One exception for `:range`: the season-summary gold wrote `:range (内 :op1 duration)` for 在 四个月内.
  - Never write these concepts: `cause-01`, `cause-91`, `quote-01`, `until`, `before`, `after`, `most`, `date-interval`, `less-than`, `more-than`, `at-least`, `relative-position`, `possible-01`, `obligate-01`, `amr-unknown`, `author-00`, `have-part-91`, `have-li-91`, `have-org-role-92`, `or-91`, `range-entity`, `degree-entity`, `有-03` for possession.
    - Do not write `between` either, except in these cases:
      - the `range` concept for 介乎 (see the senses);
      - a year-to-month span in a biography: 1990 年 至 2003 年 3 月间 → `:duration (between :op1 d1 :op2 d2)` (`(间 :op1 :op2)` also occurred);
      - 小学 三 、 四年级 → `(between :op1 (年级 :ord (ordinal-entity :value 3)) :op2 (年级 …))`.
  - Never invent a role name, a concept or an entity type. Use only the roles and named-entity types of the specification.
    - Never write `television-network`, `film`, `village`, `statue`, `platform`, `street`, `hospital` or `城市` as an entity type.
    - A village (和平 村, 胡佛 村) → `human-settlement` or `city-district`. A hospital → `facility`. A street → `road`. A statue (自由 神像) → `work-of-art`.
    - Exceptions in the gold:
      - Coordinates (北纬 31.4118 ° 东经 34.3231 °) → `(geographical-coordinate-entity :lat 31.4118 :long 34.3231)`.
      - An elided repeated head ("第二次 是 …", "离 第一次 相隔") → `(implicit-predicate :ord …)` for an event, or `(implicit-argument :ord …)` for an entity.
      - A verbless clause also uses implicit-predicate: 设计师 须 以 两人 一队 → `(须-01 :ARG1 (implicit-predicate :ARG0 (人 :quant 2) :ARG2 (队 :quant 1)))`. Episode gold: 其余 的 镜头 则 在 英国 取景 → `(and (取景-01 :ARG1 (country "英国")) (implicit-predicate :ARG1 (其余 :part (镜头))))`.
      - "本集 为 第十一季 回顾" → `(回顾-01 :ARG1 (implicit-argument :ord (ordinal-entity :value 11 :unit (季))))`. A later 第十一季 in the same sentence re-uses that implicit-argument.
      - An object the text leaves unsaid: 引用 (报导) → `(引用-01 :ARG1 (implicit-argument))` occurred.
  - Every concept is a node with its own variable: `:mod (s1m / 这)`, `:quant (s7q / 大量)`, `:unit (s5u / 个)`.
    - Never write a bare word or a quoted string as a value. Bare values are allowed only for digit numbers, `-`/`+` and attribute values.
    - Write Arabic numbers in digits: 697 万 → `6970000`; 1,155 → `1155`.
      - 万元 has two forms in the gold: 5.6 万元 → `:quant 5.6 :unit (万元)`, and 380 万元 → `:quant 3800000` with no unit.
      - Multiply out amounts with 万美元: 五万美元 → `(monetary-quantity :quant 50000 :unit (美元))`; 一 万美元 → `:quant 10000 :unit (美元)`; 二万五千美元 → `:quant 25000`. Never write `:quant 1 :unit (万美元)`.
      - **Numerals written in Chinese characters stay word nodes:**
        - 一 小时 → `:quant (一) :unit (小时)`; 两天 → `:quant (两) :unit (天)`; 一种 → `:quant (一) :unit (种)`; 一座 → `:quant (一) :unit (座)`;
        - 四 大 字 → `:quant (四)`; 明清 二代 → `(明清 :quant (二) :unit (代))`;
        - 每个 → `:quant (每) :unit (个)`; 另 一条 → `:mod (另一条)`; 几次 变动 → `(变动 :quant (几) :unit (次))`;
        - 十余所 大学 → `(大学 :quant (十余) :unit (所))`; 数百篇 新闻 → `(新闻 :quant (数 :op1 100) :unit (篇))`.
      - But these classifier phrases before a noun became digits:
        - 一份/一间/一个/一辆/一位/一款/一部/一篇/一张/一条/一枚/一场/一台 → `:quant 1`;
        - 两条/两项/两间/两款/两位/两个 → `:quant 2`;
        - 半颗 地球 → `:quant 0.5 :unit (颗)`;
        - 一天/两天 of time → `(temporal-quantity :quant 1/2 :unit (天))`; 半小时 → `(temporal-quantity :quant 0.5 :unit (小时))`;
        - 拍摄 前一刻 → `(temporal-quantity :value 1 :unit (刻) :mod (前 :op1 (拍摄-01)))`.
      - 70 多岁 → `:age (多 :op1 70)`. 不到 一个 小时 → `(到-01 :polarity - :ARG0 (temporal-quantity :quant 1 :unit (小时)))`.
    - Fractions written in words stay word nodes: `(千分之二)`, `(三分之一 :mod (超过))`. Never turn them into a percentage-entity. 100% → `(percentage-entity :value 100)`.
    - Latin letters used as a plain concept are written in lowercase: `(3d)`, `(unrwa)`, `(ocha)`, `(4k)`, `(ml)`, `(dna)`, `(b)` (a B grade), `(talentvision-ii)`.
  - Never write English words where the text has Chinese: `(年)`, `(天)`, `(度)`. Copy symbols as written: `°C`.
    - Exception: an English gloss in brackets after a term → identity-91 to a lowercase hyphenated concept (three-dollar-piece, deconflicted-zone), or to a second named entity for a book title or a person's name in Latin letters (《 谁 是 博士 》 （ Who Is the Doctor ） → `(book "谁" "是" "博士" :ARG1-of (identity-91 :ARG2 (book "Who" "Is" "the" "Doctor")))`).
    - Organization abbreviations in brackets: 加拿大 视讯 委员会 （ CRTC ） → `:ARG1-of (identity-91 :ARG2 (organization :name "CRTC"))`.
  - **Follow the tokenization. Words separated by spaces are separate nodes, and one token stays one node.**
    - 贞孝 节烈 牌坊 → two `:mod`. 贞孝节烈 牌坊 → one `:mod`. 奇闻 轶事 → `(and (奇闻) (轶事))`.
    - A space-joined pair inside a 、-list is a nested `and`: 奇闻 轶事 、 都会 传奇 、 恶搞 新闻 → `(and (and (奇闻) (轶事)) (传奇 :mod (都会)) (新闻 :mod (恶搞)))`.
    - Never glue tokens together:
      - not 收费电视 from 收费 电视, not 维生流水线 from 维生 流水线;
      - not 立法委员 from 立法 委员 → `(委员 :mod (立法))`;
      - not 人道主义 from 人道 主义 → `(主义 :topic (人道))`; 爱国 主义 → `(主义 :topic (爱国))`;
      - not 自古以来 from 自古 以来 → `(以来 :op1 (自古))`;
      - not 猪奴隶 from 猪 奴隶 → `(奴隶 :mod (猪))`;
      - not 化学反应 from 化学 反应 → `(反应-01 :ARG0 (化学) :ARG1 (and A B))`;
      - not 配角们 from 配角 们 → `(配角 :refer-number plural)`.
      - Exceptions in the gold:
        - 总括而言, 袭击案, 一行人, 名侦探, 生命条, 岛上, 每小时 (from 每 小时), 副司长, 定义户 (from 定义 户), 电视台 (from 电视 台);
        - from the tabloid gold: 都会 (from 都 会), 天文学家 (from 天文 学家), 卫星云图 (from 卫星 云图), 黑暗中, 表面上, 二战时期;
        - from the episode gold: 大萧条 (from 大 萧条, as `:era`), 拆走 (from 拆 走), 不敌-01 (from 不 敌), 動手脚-00 (from 动 了 手脚), 舍身取命-00 (from 舍身 取命);
        - 近年 来 → `(近年来)` in the biography gold (an older gold split it);
        - 营养 不 良 → 营养不良-01; 每 一 辆 → (每一辆);
        - a quoted coined term with a gloss: “ 去 冲突 地带 （ deconflicted zone ） ” → `(去冲突地带 :ARG1-of (identity-91 :ARG2 (deconflicted-zone)))`;
        - **a quoted inscription, slogan or verdict becomes one joined word node**: “ 钦 旌 节 孝 ” → `(钦旌节孝)`; 「 不过 不失 」 → `(不过不失)`. Not a string-entity, and not one node per character or word.
    - **A long untokenized chunk is still analyzed into words**: “为了确保交通路线安全” → `:purpose (确保-01 :ARG1 (安全-01 :ARG0 (路线 :mod (交通))))`. Never write it as one concept.
    - Never split a single token: 各区, 第一夫人, 黑帮, 常客, 突发事件, 婚后, 此事, 国家级, 返校生, 民脂民膏, 同性恋者, 节孝祠, 贞节牌坊, 时尚之都, 创业金, 侍应服, 球童服, 生死战, 节目组, 优胜者, 双方, 网络版, 头版, 右下角, 剧中, 影评人. 两年 后 → `(后 :op1 (两年))`.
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
        - in the episode gold:
          - 失踪人口 → `(人口 :ARG0-of (失踪-01 :aspect state))`;
          - 种族歧视 → `(歧视 :mod (种族))`;
          - 初稿 → `(稿 :ord (ordinal-entity :value 1))`;
          - 实景拍摄 → `(拍摄-01 :ARG1 (实景 :part-of episode))`;
          - 重过 新生 → `(过-01 :ARG1 (新生) :mod (重))`;
          - 众人 → `(人 :quant (众))` or `(众人)`;
        - 所在地 → `(地 :ARG1-of (所在-01 …))`;
        - 子公司 → `(公司 :mod (子) :part (company "新" "时代" "集团"))`;
        - 该台 → usually `(台 :mod (该))`; the bare `(该台)` also occurred. 该刊/该报/该文 → `(刊/报/文 :mod (该))`;
        - 这集/上集 → `(集 :mod (这/上))`;
        - 新闻节目/电视节目 → `(节目 :mod (新闻))`;
        - in the biography gold: 工程兵 → `(兵 :topic (工程))`, 语录歌 → `(歌 :topic (语录))`, 样板戏 → `(戏 :topic (样板))`, 临县 → `(县 :mod (临))`, 不尊重 → `(尊重 :polarity -)`;
        - in the season-summary gold: 女模特儿 → `(模特儿 :mod (女))`; 电视广告 → `(广告 :mod (电视))`; 香水品牌 → `(品牌 :topic (香水))`; 某学校 → `(学校 :mod (某))`; 优缺点 → `(and (优点) (缺点))`; 评审们 → `(评审 :refer-number plural)`; 试衣 → `(试-01 :ARG1 (衣))`.
  - **A noun with the plural suffix 们 (评审们, 学生们, 科学家 们, 配角 们, 人们) → the bare noun with `:refer-number plural`.** Never write a `(们)` node.
  - A named person is `individual-person` or `person`; both are accepted.
    - Bare `person` is used for 我们/我/你/您/他们, and for counted 人 in a list (1 人 来自 波兰 → `(person :quant 1 …)`).
    - Named fictional characters are named individual-persons, with the descriptive word inside the name: 蝙蝠 男孩 → `(individual-person :name (name :op1 "蝙蝠" :op2 "男孩"))`; 外星人 P ' Lod → `:op1 "外星人" :op2 "P" :op3 "'" :op4 "Lod"`.
    - **But a character called by a common title stays a plain noun: 博士 (the Doctor) → `(博士)`, never a named individual-person.** Both runs named him in every sentence of the episode text. 饰演 博士 → `(博士 :ARG1-of (饰演-01 :ARG0 actor))`.
    - An alien species or race with a name (戴 立克) → `(ethnic-group :name (name :op1 "戴" :op2 "立克"))`. 戴 立克 人 → `(人 :mod (ethnic-group …))`.
  - **Never add a year, a month or other information that is not written, even when the year of the article is obvious.**
    - 12 月 18 日 → `(date-entity :month 12 :day 18)`, with no `:year`. 7 日 → `:day 7` only.
    - Only 同年/次年 + month get the year filled in. A second mention of the same year (于 同年 启播) re-uses the date-entity variable of the first mention. 翌年 alone stays `(翌年)`.
    - A holiday is a named `festival`.
- **Modal triples. This is the most frequent error:**
  - **The first element of every modal triple except `(root :modal author)` is `author`.** Never put an event or a person first.
  - **Never use `:unspecified`.**
  - **Every event node gets its own modal triple.**
    - This includes relative clauses, purposes, complements, events inside `:temporal`, identity-91, have-mod-91, have-91, have-place-91, have-purpose-91, have-reason-91, have-temporal-91, the role nodes and event nouns.
    - Never give one to `and`, `consecutive`, `but-91`, `contrast-91`, or to a non-event node.
  - **Default: `(author :full-affirmative X)`. If the event has `:polarity -`, write `(author :full-negative X)`.** The gold uses this even for:
    - the content of reporting verbs (宣布, 指出, 称, 指, 表示, 认为, 强调, 回应, 教导, 写道, 报告, 告知, 宣称 …), and content attributed to a newspaper (根据 厦门 晚报 的 报道 …);
    - a party's own claim or belief: 以军 的 说法 / 情报 称 …, 坚持 X 是 …, 误 以为 X, 指 他们 会 到 新 星球 → full-affirmative, not partial and not neutral;
    - the complements of 要求, 允许, 批准, 计划, 打算, 试图, 呼吁, 建议, 提醒, 指引, 希望, 决定 and 须, and purposes;
    - the event under 是否 (truth-value);
    - events under deontic or permission modals in rules and policies: 可以 祝福, 必须 得到 → full-affirmative; 不可 饶恕, 不 应 受到, 不能 强迫, 不 强制, 不能 落地 → full-negative (not neutral-negative);
    - 易/容易 感冒, 宜 提供 and 或 影响 (may affect);
    - future 会 in a show's rules (优胜者 会 获得 …, 设计师 会 有 …).
  - Ability or option → `neutral-affirmative`:
    - 可 + verb (可 于 全国 接收, 冠军 可 得到 …, 可 选择 …, 可 清楚 地 看到) and 可 追溯;
    - 能/能够 + verb (已经 能 用 乐器 演奏, 能够 晋身 时装周, 能够 吸引);
    - the verb under 有 能力.
    - In the episode gold, 认为 可 通过 谈判 化解 kept a `(可-02 :ARG0 (化解-01 …))` node, with both full-affirmative.
  - Future 将/将会 + verb → `partial-affirmative`.
  - **Rumours and tabloid stories → `partial-affirmative`** for every reported event, including relative clauses, purposes and nested content. The reporting verbs themselves (引用, 报导, 称, 表示) stay `full-affirmative`.
    - This applies with an explicit rumour word (据传, 传), with X 引用 报导, and with a dubious tabloid source.
    - **Follow-up sentences that continue such a story without a new source stay partial-affirmative too**: 这个 消息 是 科学家 从 照片 得知 的; 据 照片 显示 …; 然而 这架 飞机 消失 了; 柯林顿 仍 要求 ….
    - A plain newspaper report is not a rumour. A fictional plot told by the author is not a rumour either: full-affirmative.
  - The content of 看起来 有 这么 一回事 and an imperative inside a quoted notice (请 读者 抛开 …) → `partial-affirmative` in the tabloid gold.
  - `neutral-affirmative`, with no 可能 node:
    - epistemic 可能 (其下 可能 记载 … 或 两侧 附 … → neutral-affirmative on both events; 幕后 的 操作者 可能 是 X);
    - 似乎 (partial-affirmative also occurred);
    - the content of 怀疑;
    - 可 算是.
  - 不太 + verb → `partial-negative`, with no polarity. 不太可能 成为 → `neutral-negative`. 无法 解释 → partial-negative.
  - 无法/难以 + verb: two golds wrote `:polarity -` with `full-negative`. The TV-station gold wrote 难以 支持 as `partial-negative` with no `:polarity`. Never combine `:polarity -` with partial-negative.
- **`:quote` depends on the genre.**
  - Manchester incident news: the gold put `:quote <reporting verb>` on the content events.
  - **Tabloid and rumour retellings: put `:quote` on every event inside the reported content, including nested ones** (relative clauses, purposes, the second clause of a consecutive).
    - It points to the speech verb (报导-01, 指-02, 称-02, 表示-01, 宣称-01), never to 引用-01.
    - Follow-up sentences of the same story with no reporting verb → `:quote (sNi / implicit-predicate)` on the root and on each event, with that implicit-predicate `:same-event` to the earlier 报导.
  - Everywhere else, including other Wikinews news, biographies and episode articles: no `:quote`. The content is just the ARG1 of the reporting verb.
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
  - **Heavy linking applies only to long documents built around one referent that is not a person**: a TV station, a tabloid newspaper, an archway topic, a season summary, a plot summary or TV episode, a video game, and the Manchester news.
    - There, link every repeated entity, including repeated proper names (the station, its owner company, its sister station, CRTC, 卑诗省, 温哥华 …), and repeated events (申请 … 申请 获批; 改组 … 改组 后).
    - Each later mention may link to the first mention (star) or to the previous mention (chain). The TV-station gold chained s1→s2→s3…
    - A group links its members with `:subset-of`: 两项 交易 ← each 收购; 两台 ← each station; 木乃伊 怀孕 新闻 `:subset-of` the earlier 新闻.
    - Chain the main entity in almost every sentence (该台, 该刊, 周报, 他们, 它, 本季, 这集, 此 游戏, 其, 他).
      - Episode article: 这集 links to the named episode `(show "戴" "立克" "的" "进化")` (the ARG1 of the opening identity-91), not to the 集 node.
    - Plot summary and episode article: link the characters, their pronouns and the places (博士, 琼斯, 格拉斯, 戴 立克, 帝国大厦, 胡佛 村, 中央公园 …). Video game: 他们 → `:subset-of 一行人`.
    - Tabloid: chain the newspaper; inside one retold story, link the 消息, 照片, 飞机, 科学家 and the cited newspaper across its sentences.
    - Season summary: chain these referents:
      - 本季 (back to the named show), the 设计师 group from sentence to sentence, the 评审 (judges), the host, the teams;
      - the magazine, the sponsor companies and the city 纽约.
      - Do NOT link the repeated generic 优胜者 or 豁免权 of different challenges; they are different referents each week.
  - **Never link a node to itself.** Never link two nodes inside one sentence; use the same variable. Never link name nodes or modifiers, and never link an event to an entity.
  - **A 这/此 that refers back to a clause of the same sentence is that clause's event variable, not `thing`.**
    - 为此 that refers to the previous sentence → `(thing :refer-person 3rd :refer-number singular)`, coreferent with that event. It is `:reason` (`:purpose` in the episode gold). Always give this thing both refer- attributes.
    - 见 此 (sees this) → `(见-01 :ARG1 (此))`; keep 见.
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
  - Decades and centuries: 1980 年代 → `(date-entity :era 1980)`; 1930 年代 → `(date-entity :era 1930)`; 20 世纪 30 年代 → `(date-entity :century 20 :decade 30)`.
  - Two times → one event with both dates, never one event per date:
    - after 分别 为 → `:temporal (and (date-entity …) (date-entity …))` on the event;
    - 分别 于 1993 年 10 月 和 12 月 获 批准 → one `批准-01` with `:temporal (and d1 d2) :mod (分别)`.
  - 介乎 10 : 00 和 12 : 00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time h10m00) :op2 (date-entity :time h12m00)))`. Do not write `between` or a bare `and`.
  - X 期间 → `:temporal (期间 :op1 X)`; never drop 期间. 工作 期间 → `(期间 :op1 (工作-01 :ARG0 the workers))`.
  - X 过程 中 遇到 Y → `(遇到-01 :duration X-event)`; drop 过程.
  - 1968 年 底 → `:temporal (底 :part-of (date-entity :year 1968))`.
  - **Historical periods are written as `:era (word)` directly on the event or noun, with no date-entity around them**:
    - 中国 古代 的 文化 产物 → `(产物 :era (古代 :place (country "中国")))`;
    - 在 封建 时代 → `:era (时代 :mod (封建))`;
    - 在 清代 → `:era (清代)`;
    - 民国 十三 年 十一 月 → `:era (民国 :year (十三) :month (十一))`.
    - 早于 秦代 → `:temporal (秦代) :mod (早)`. 在 明代 年间 → `:temporal (年間 :op1 (明代))`. 追溯 到 明代 → `(追溯-02 :ARG2 (明代))`.
    - Exceptions in the tabloid and episode golds: a war or an economic period used as a time → `:temporal (date-entity :era (二战))`, `(date-entity :era (二战时期))`, `(date-entity :era (大萧条))`.
  - 当地 时间 → `:timezone (时间 :mod (当地))`.
  - 事发 → 事发-01; 事发 时 → `:temporal (事发-01)`. 事发 前 3 天 → `:temporal (temporal-quantity :quant 3 :unit (天) :mod (前 :op1 (事发-01)))`.
  - Keep these time words as word nodes: 今日, 当日, 当时, 当年, 现时, 目前, 之后, 其后, 次年, 翌年, 去年, 今年, 近年, 近期, 此前, 过去, 今后, 从此, 从小, 幼年, 事先, 早前, 原本, 原先, 起初, 现在, 不久, 最后, 最终, 同时, 工作日, 周末, 后来, 以往, 旧时.
    - 以往 各季 → `(各季 :temporal (以往))`; 旧时 的 电影 → `(电影 :temporal (旧时))`.
    - 原本/原先 → `:mod` in the episode gold (`:temporal` also accepted).
    - 曾/曾经 → `:temporal (曾)` in the tabloid gold; `:mod (曾)` in earlier golds.
    - 从不 X → `:temporal (从)`, with no `:polarity` in the tabloid gold.
  - Time words with a date or an event:
    - X 后 → `(后 :op1 X)`. 不久 后 → `(后 :op1 (不久))`.
    - The archway gold wrote `:temporal (X-event :mod (后))` (中华民国 建立 后, 国民政府 执政 后).
    - The biography gold wrote "考入 X 之后 ， 才 开始 学习" as `(consecutive (考入-01) (开始-01 … :mod (才)))`.
    - X 前/之前/前夕/以前 → like 后 (在 2004 年 以前 → `:temporal (以前 :op1 date)`). 2004 年 开始 → `:temporal (开始 :op1 date)`.
    - 启播 初期 → `:temporal (初期 :op1 (启-01 :ARG1 (播-01)))`.
    - 截至 date → `(截至 :op1 date)`; 直到 date → `(直到 :op1 date)`.
    - **至 date → `(至 :op1 date)`**: 至 2010 年 7 月 不再 担任 → `(不再-01 … :temporal (至 :op1 date))`. Both runs dropped 至.
    - 自 X 以来 → `(以来 :op1 X)`. 由 X 起 → `:range (起 :op1 X)` occurred once and was dropped once.
    - 到 2022 年 → `(到 :op1 date)`.
  - 随着 X ， Y → Y is the root, with `:temporal (随着 :op1 X)`; never an `and` of X and Y.
  - **在 X 的 同时 ， Y → `(have-temporal-91 :ARG1 Y :ARG2 X)`.**
  - 在 X 时 / X 时 → `:temporal X`, with no 时 node (闲聊 时问 → `:temporal (时 :op1 (闲聊-01))` also occurred).
    - 在 暴雨 中 → `:temporal (暴雨)`. 过程 中 → `:temporal (中 :op1 (过程))`.
    - 在 X 历史 上 → `:temporal (上 :op1 (历史 …))`.
    - 在 《 某集 》 中 (an episode in which something happens) → `:temporal (show …)` or `:place (show …)`.
  - Spans: 1854 至 1889 年 间 → `:duration (间 :op1 date :op2 date)`. Never write `between` for a clock span.
  - Durations → temporal-quantity. Ages → `:age (temporal-quantity …)`. N 次 on one event → `:frequency N`. 救 了 X 一把 → `:frequency (rate-entity-91 :ARG1 1)`.
  - Recurrence:
    - N 年 一 遇 → `(遇-01 :frequency (rate-entity-91 :ARG1 1 :ARG3 (temporal-quantity :quant 500 :unit (年))) :aspect habitual)`;
    - 每年 → `:frequency (rate-entity-91 :ARG3 (temporal-quantity :quant 1 :unit (年)))`;
    - 每天 播放 两次 → `:frequency (rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
  - Ordinals:
    - 第三次 → `(ordinal-entity :value 3 :unit (次))`;
    - 第二 辆 车 → `(车 :ord (ordinal-entity :value 2 :unit (辆)))`;
    - 天桥 骄子 第十一季 → `(show "天桥" "骄子" :ord (ordinal-entity :value 11 :unit (季)))`;
    - 系列 3 的 第 5 集 → `(集 :ord (ordinal-entity :value 5) :part (系列 :ord (ordinal-entity :value 3) :part (show …)))`;
    - 本季 最后 一场 挑战 → `(挑战 :ord (ordinal-entity :value 1 :unit (场) :mod (最后) :range (本季)))`;
    - 第十一届 、 十二届 全国 政协 → `(political-organization "全国" "政协" :ord (and (ordinal-entity :value 11 :unit (届)) (ordinal-entity :value 12 :unit (届))))`;
    - 首次/首个/首名 → value 1;
    - 首批 → `:unit (批 :ord (首))`; 首任 主席 → `(主席 :mod (首任))`;
    - 主 频道 （ 1 台 ） → `(频道 :mod (主) :ARG1-of (identity-91 :ARG2 (台 :ord (ordinal-entity :value 1))))`;
    - 名列 第 7 → `(名列-01 :ARG1 (ordinal-entity :value 7))`.
- **Senses: call `propbank_lookup` for every predicate before you write it, and use the word as written.** Use `-00` only when the lookup says "Not in PropBank" or the gold list below gives `-00`.
  - **Never replace or drop the written verb**:
    - 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`.
    - 当上 → 当上-01; 到 → 到-01; 意识 到 → 意识-01; 置于 → 置-01; 送 进 → 送进-01; 写道 → 写道-01; 被捕 → 被捕-01; 拍 到 → 拍到-01 (拍-01 also occurred); 购自 → 购自-01 (ARG1 the goods, ARG2 the source), not 购-01.
    - 见 此 令 X … → `(consecutive (见-01 :ARG0 A :ARG1 (此)) (令-01 :ARG0 A :ARG1 X :ARG2 verb))`. Both runs dropped 见 and wrote 让-02 for 令.
    - **成 → 成-01: ARG0 the thing that becomes, ARG1 the result.** 黑白 印刷 也 成 了 该刊 的 特色 → `(成-01 :ARG0 (印刷-01 :manner (黑白)) :ARG1 (特色 …) :mod (也))`. 成为-01 in the episode gold: ARG0 the one who becomes, ARG1 the result.
    - **存在 → 存在-01 (ARG0 the place or holder, ARG1 the theme), not exist-91**: 意识 也 存在 问题 → `(存在-01 :ARG0 (意识 …) :ARG1 (问题) :mod (也))`.
    - **理应 受到 法律 的 保护 → `(理应-00 :ARG0 (受到-01 :ARG1 (保护-01 :ARG0 (法律) :ARG1 X)))`**: keep 受到.
    - **凭借 X → `:reason (凭借-01 :ARG0 person :ARG1 X)`**; never a bare `:reason (and …)`. Both runs dropped 凭借.
    - **表决 通过 X → `(表决-01 :ARG0 会议 :ARG1 (通过-01 :ARG1 X))`**, with 表决 as the head.
    - 获得 以军 批准 的 路线 → `(路线 :ARG0-of (获得-01 :ARG1 (批准-01) :ARG2 以军))`. 按照 X → `:manner (按照-01 :ARG1 X)`.
  - Recorded senses:
    - **表示 (says) → 表示-01** (ARG2 the hearer). This includes 表示 震惊, 表示 无意 … and a news item that 表示 something. The episode gold wrote 表示-02 for 对 X 表示 不解; both are accepted for a feeling. Never use 表示-02 for speech.
    - **认为:**
      - 认为 + a clause → 认为-01, with ARG1 the whole clause (当局 认为 照片 不具 任何 意义 → `(认为-01 :ARG1 (具-01 :polarity - …))`). Both runs wrote 认为-02 for every clause in the episode text; the gold wrote 认为-01 every time.
      - 认为 X 是 Y and 被 认为 是 Y → 认为-02 (ARG1 X, ARG2 Y): 认为 加入 X 是 一件 有趣 的 事 → `(认为-02 :ARG1 (加入-02 …) :ARG2 (事 :ARG0-of (有趣-01)))`.
      - The biography gold also wrote 认为-02 for "于海 认为 ， 国歌 是 …". 普遍 认为 → `:mod (普遍)`.
    - 同意 (agree, with no object) → 同意-01, not 同意-02.
    - 当 a post (当 总统) → 当-02 (ARG0 the holder, ARG1 the post).
    - 跟进 报导 → `(跟进-02 :ARG0 媒体 :ARG1 (报导-01) :mod (也))`.
    - **通过 a test or exam (体检, 政审) → 通过-03**; 通过 a law → 通过-01. 全部 通过 → `:mod (全部)`.
    - **称其 “ … ” (call him X, describe him as X) → `(称-01 :ARG0 speaker :ARG1 person :ARG2 description)`.** 称-02 is only for claims.
    - 评选 X 为 Y → `(评选-01 :ARG0 elector :ARG1 Y-title :ARG2 X-person)`.
    - 获评 为 / 被 评为 → 评为-01 (ARG1 the person or thing, ARG2 the title). 被 评为 "十大 假 新闻" 之一 → `:ARG2 (thing :ARG1-of (include-91 :ARG2 (新闻 :quant 10 …)))`.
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
    - Episode text:
      - 播放/首播 on a channel → `:ARG0 (company "BBC" "One")`, never `:place`;
      - 在 X 取景 → `(取景-01 :ARG1 place)`, the place as ARG1;
      - A 充当 B → `(充当-01 :ARG1 A :ARG2 B)`;
      - 给 了 这集 6.7 分 → `(给-01 :ARG1 (集 …) :ARG2 (score-on-scale-91 :ARG1 6.7 :ARG3 10))`, the reverse of PropBank;
      - 加入 X 的 基因 (add into) → 加入-02;
      - 得分 → 得分-00 :ARG0 the scorer;
      - 起到 的 作用 → `(作用-01 :ARG0 person)`; 化妆 → 化妆-01; 演出 → 演出-01;
      - 发动 一场 袭击 and 不 敌 火力 袭击 → 袭击 stays a noun (`(袭击 :quant 1 :unit (场))`, `(袭击 :mod (火力) :mod (强劲))`);
      - 其 合成 计划, 此 计划 → 计划 stays a noun.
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
    - Other recorded senses: 致力于-01, 不治身亡-01, 长达-01, 印有-01, 予以-01, 遭到-01, 用于-01, 用作-01, 用以-01, 简称-01, 离-02, 运-02, 运回-01, 作为-02, 移送-01, 卸下-01, 惨死-01, 常用-01, 倡议-01, 考查-00, 自办-01, 参政-01, 空缺-01, 体检-01, 受到-02 (受到 欢迎), 现任-01, 出任-01, 不再-01, 写下-01, 誉为-01, 具-01, 为主-01, 有别-01, 首播-01, 来到-01, 选出-01, 点出-01, 拜访-01, 协助-02, 留-01 (留在 → 留-01 :ARG1 place), 称为-01, 创刊-01, 停刊-01, 综合-01, 拥有-01, 历经-01, 流传-01, 得知-01, 发回-01, 公布-01, 声称-01, 宣称-01, 下令-01, 勾引-01, 引诱-01, 开除-01, 植入-00, 注销-00, 领养-00, 摄-00, 走到-01, 乘坐-01, 侧重-01, 负责-01, 继承-01, 讲述-01, 余下-01, 幸免于难-01, 全军覆没-01, 硕果仅存-01, 格格不入-01, 退而求其次-01.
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
    - **刻有 (one token) → 刻有-01** (ARG1 the object, ARG2 what is carved).
    - **刻 有 (two tokens) → 刻-01** (ARG0 the inscriber, ARG1 the text, `:place` the object): 石匾 上 刻 有 由 X 题写 的 四字 → `(刻-01 :ARG0 X :ARG1 (四字 :ARG1-of (题写-01 :ARG0 X)) :place (石匾))`.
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
    - 隔-01 (一 河 之 隔 的 深圳 → `(深圳 :ARG0-of (隔-01 :ARG1 (河 :quant 1)))`).
    - Distances between places → 相隔-00/隔-00: ARG0 one place, ARG1 the other place, ARG2 the distance-quantity. A 与 B 的 距离 为 N → `(距离-01 :ARG0 (and A B) :ARG1 N)`.
    - 由 N 辆 汽车 组成 的 车队 → `(车队 :ARG0-of (组成-01 :ARG1 (汽车 :quant 3 :unit (辆))))`.
    - 呼救-01: ARG1 the one called, with `:instrument (无线电)`.
    - 视 X 为 Y → 视-01 (ARG0, ARG1 X, ARG2 Y).
    - 坚定-01 :ARG1 the thing that is firm.
    - 吸引-01 (ARG1 the attracted) or 吸引-02 (ARG2 the action: 吸引 697 万人 收看 → `(吸引-02 :ARG1 (人 :quant 6970000) :ARG2 (收看-01))`).
    - **允许 X 做 Y → `(允许-01 :ARG1 (Y-event :ARG0 X))`**, with the permitted action as ARG1. 不 被 允许 播放 广告 → `(允许-01 :polarity - :ARG1 X :ARG2 (播放-01 :ARG0 X …))` also occurred.
    - 容易/易 + verb → `(容易-01 :ARG0 person :ARG1 (感冒-01))`. 宜 + verb → `(宜-01 :ARG1 verb)`.
    - 接驳-01; 受伤-01; 失联-00; 停驶-00; 外宿-00.
    - 受到 + a noun with no entry stays `(受到-01 :ARG1 (考究 :topic (道德)))`. But 受到 炸弹 袭击 → `(袭击-01 :ARG1 X :instrument (炸弹))`.
    - 要求:
      - 要求 + person + action → 要求-02 (ARG1 the person, ARG2 the action), including 要求 女性 恪守 贞节 的 习惯 → `(习惯 :mod (要求-02 …))`; the episode gold wrote 要求-01 with ARG1 person, ARG2 action;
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
  - Gold `-00`: 神隐, 通信, 扣减, 得分, 礼拜, 布告, 认领, 制伏, 诱使, 编剧, 出演, 植入, 转寄, 领养, 创始, 晋身, 尽显, 遇袭, 葬, 撰, 送院, 停驶, 开小差, 开考, 重考, 染疫, 温书, 回放, 奏请, 吹奏, 嬉笑, 打闹, 初审, 闪烁, 理应, 投选, 摄, 注销, 好事, 背书, 加注, 相救, 舍身取命, 動手脚, 改掉, 掀翻, 穿透, 走散, 走失, 失忆, 诉, 相隔, 隔, 告吹, 考查, 失联, 一心, 建坊, 接触.
  - When a compound has no entry, use its verb part: 获批 → 批-01; 跌至 → 跌-01.
  - **Event nouns that have an entry are events:** 政变-01, 服务-01, 空袭, 袭击 (as the subject or main act), 行动, 裁决, 调查, 改革, 声明-01 (as a verb), 哀悼, 庇护, 提案-01, 倡议-01, 解放-01 (女性 解放 → `(解放-01 :ARG1 (女性))`), 平等-01 (男女 平等 → `(平等-01 :ARG1 (男女))`), 报导-01, 发现-01 (他 的 惊人 发现 → `(thing :ARG1-of (发现-01 :ARG0 他) :ARG0-of (惊人-01))`), 呼唤-01.
    - **设计 meaning "someone's design" is an event with the designer as ARG0**:
      - 展示 其 设计 → `(展示-01 :ARG1 (设计-01 :ARG0 设计师))`;
      - 其 优胜 设计 → `(设计-01 :ARG0 优胜者 :mod (优胜))`;
      - 自己 设计 风格 → `(风格 :manner-of (设计-01 :ARG0 X))`.
      - A counted 6 款 设计 in a 系列 stays the noun `(设计 :quant 6 :unit (款))`.
    - These stayed plain nouns:
      - 人道 援助, 体检, 政审, 评价, 指令, 指引, 证词, 授权, 考究, 关注, 言论, 反攻, 攻势, 变动 (经历 了 几次 变动), 欢迎 (受到 热烈 欢迎), 感慨, 努力, 天赋, 真实性, 活动 (also 活动-01);
      - 通知 (下达 通知; 接获 X 通知 → `(通知 :source X)`), 提醒 (发出 提醒), 决定 (做出 决定), 声明 (新 声明), 发言 (其 发言), 冲突 (爆发 冲突), 命令 (下达 命令);
      - 报道 after 的, 旌表, 保证, 记载, 奖励, 限制 (此 限制 于 1992 年 取消), 广播 in 广播 范围, 挑战 (a challenge of the show), 作品;
      - 计划 as an object or with a determiner (其 合成 计划 → `(计划 :mod (合成-01) :possessor X)`; 此 计划; 计划 as the subject of 告吹); 袭击 as an object (发动 一场 袭击);
      - **申请 as the subject of 获批** (申请 于 2001 年 获批 → `(批-01 :ARG1 (申请))`).
    - **A verb with an entry used as a noun modifier is an event, with its own aspect and modal triple**:
      - 救援 物资 → `(物资 :mod (救援-01 :aspect process))`;
      - 武装 成员 → `(成员 :mod (武装-01 :aspect performance))`;
      - 竞赛 节目 → `(节目 :mod (竞赛-01 :aspect performance))`;
      - 种族 灭绝 罪 → `(罪 :mod (灭绝-01 :ARG1 (种族)))`;
      - 攻击 命令 → `(命令 :mod (攻击-01))`; 国歌 演奏 指挥 → `(指挥 :mod (演奏-01 :ARG1 (国歌)))`;
      - 入侵 和 杀戮 的 惯性 → `(惯性 :mod (入侵-01) :mod (杀戮-01))`; 反抗 意识 → `(意识 :mod (反抗-01))`;
      - 本地 制作 条款 → `(条款 :mod (制作-01 :place (本地)))`; 自制 新闻 节目 → `(节目 :ARG1-of (自制-01 :ARG0 company))`;
      - 新闻 查证 程序 → `(程序 :ARG0-of (identity-91 :ARG1 (查证-01 :ARG1 (新闻))))`.
      - But 守节 守孝 行为, 建造 程序, 守节 妇女 and usually 收费 电视 (`(电视 :mod (收费))`) stayed word `:mod` nodes (`(行为 :mod (and (守节) (守孝)))`).
    - A one-word heading (争议 ：) → a bare noun node, with no sense and no aspect.
  - Light verbs:
    - 进行 + an event noun → the noun is the predicate:
      - 并未 … 进行 关怀 → `(关怀-01 :polarity - :mod (并未) …)`;
      - 再度 进行 改革 → `(改革-01 :mod (再度))`;
      - 对 X 进行 秘密 检查 → `(检查-01 :ARG1 X :manner (秘密))`.
    - 做出 决定 → `(决定-01 …)`.
    - In the HK gold, 作 and 作出 stayed verbs: 作 弹性 工作 安排 → `(作-01 :ARG1 (安排-01 …))`; 作出 … 的 行为 → `(作出-01 :ARG1 (行为 …) :affectee X)`.
    - 挑战 以 队制 形式 进行 → `(进行-04 :ARG0 (挑战赛) :manner (形式 :mod (队制)))`.
  - **有 + verb (亦 有 自制 节目) → the verb is the head.** Do not write have-91. The exception is 有了 掌握 (see above).
  - Progressive 正/正在 → `:aspect activity`, or `:temporal (正在)` as in the episode gold.
  - Four-character idioms → one predicate (不战而降-01, 行之有效-01, 脱颖而出-01, 大惑不解-01, 大打折扣-01 …). Idioms used as attributes → `:mod` (德艺双馨, 荒诞不经, 龇牙裂嘴, 前所未有). 博君一笑 as a goal → a word node.
  - A verb + complement is one predicate: 贴出-01, 捐出-01, 救出-01, 找出-01, 放到-01, 考入-01, 贴到-01, 看成-01, 写成-01, 带到-01, 逃到-01, 赶到-01.
- **开始/继续 + verb**: two forms are accepted.
  - The verb is the head and the aspectual verb hangs under it: 开始 面临 问题 → `(面临-01 … :ARG1-of (开始-01))`; 继续 进行 → `(进行-01 :ARG1-of (继续-01))`.
  - The aspectual verb is the head: the TV-station, biography, tabloid and episode golds wrote `(继续-01 :ARG1 (限于-02 …))`, `(开始-01 :ARG0 X :ARG1 (播放-01 …))`, `(开始-01 :ARG0 该刊 :ARG1 (加注-00 …))` and `(继续-01 :ARG0 X :ARG1 (游说-01 …))`.
- **Serial verbs: a motion or means verb + a second verb → the first is the head, the second is its `:purpose`.**
  - 到 山东 招生 → `(到-01 :purpose (招生-01))`.
  - 报名 参加 X → `(报名-01 :purpose (参加-01 …))`.
  - 赴 国外 担任 评委 → `(赴-01 :purpose (担任-01 …))`.
  - 有 学生 发 视频 表示 X → `(发-01 :ARG0 学生 :ARG1 (视频) :purpose (表示-01 :ARG1 X))`.
  - 上报 礼部 奏请 旌表 → `(上报-01 :ARG2 礼部 :purpose (奏请-00 :ARG1 (旌表)))`.
  - 前往 X 汲取 灵感 设计 Y → `(前往-01 :purpose (and (汲取-01) (设计-01)))`.
  - 运用 X 做 Y → `(运用-01 :ARG1 X :purpose Y)`: 运用 一万美元 的 预算 设计 系列; 运用 剩下 的 时间 完成 工作.
  - 乘坐 TARDIS 离开 → two ops of the sequence: `(乘坐-01 :ARG1 (ship "TARDIS"))` and `(离开-01)`.
  - 有 N 美元 的 预算 和 N 天 的 时间 完成 作品 → `(have-91 :ARG1 设计师 :ARG2 (and (预算 :ARG1-of (identity-91 :ARG2 money)) (时间 :ARG1-of (identity-91 :ARG2 duration))) :purpose (完成-01 :aspect performance))`. When each item has its own purpose (预算 购买 其他 布料 和 时间 完成 作品) → two have-91 under `and`, each with its own `:purpose`.
  - Instrument exception: 使用/利用/用 + a tool + verb → the verb is the head, with the tool as `:instrument` (以 卫星 技术 引入 → `:instrument (技术 :mod (卫星))`; 通过 哈伯 望远镜 摄得 → `:instrument (product "哈伯" "望远镜")`).
    - But 利用 别人 休息 的 时间 练习 X ， 学习 Y → `(利用-01 :ARG1 (时间 :duration-of (休息-01)) :purpose (练习-01) :purpose (学习-01) :mod (也))`: one 利用 with two purposes.
    - 通过 帝国大厦 改造 X → `:medium (building "帝国大厦")`.
  - 透过 X ， 并 Y (by doing X, Y) → `(Y :purpose-of X)`: 评审们 透过 点出 优缺点 ， 并 选出 冠军 → `(选出-01 :purpose-of (点出-01 …))`.
  - 发出 提醒 ， 要求 X → `(发出-01 :ARG1 (提醒) :purpose (要求-02 …))`. 发布 文件 ， 禁止 X ， 要求 Y → `and`.
  - 面对 X ， Y → `(Y … :temporal (面对-01 :ARG1 X))`.
  - "X 是 … Y ， 致力 于 Z" → `(and (identity-91 …) (致力于-01 :ARG0 X …))`.
  - A purpose 以 … at the end of the sentence attaches to the main verb: 计划 将 X 售予 Y ， 以 集中 发展 Z → `(计划-01 … :purpose (发展-05 :ARG1 Z :manner (集中)))`, not on 售.
  - **A sentence-initial purpose clause 为/为了 X ， Y → `(have-purpose-91 :ARG1 Y :ARG2 X)`**; the tabloid gold also wrote `(have-reason-91 :ARG1 Y :ARG2 X)` for 为了 讽刺 X ， 他们 也 报导 了 …; the episode gold wrote `(Y :purpose X)` (为 壮大 势力 ， 他们 掳走 …; 为 解决 这 问题 ， 剧组 只能 要求 …). A purpose after the verb stays `:purpose`.
  - A noun "used for / tool of" an event: 用于 表扬 … 的 奖励 → `(奖励 :purpose (表扬-01 …))`; 炫耀 地位 的 工具 → `(工具 :instrument-of (炫耀-01 …))`.
- **以 + a language, a signal, a channel or a TV system → `:medium`** (以 普通话 广播, 以 同一 讯号 播放, 以 粤语 … 等 语言 服务, 在 宽带 电视 系统 播放; 中文 媒体 → `(媒体 :medium (中文))`; 网络 媒体 → `:medium (网络)`). Never `:manner` or `:instrument` for these.
  - Choices joined by 、/和 (以 有线 电视 、 宽带 电视 和 卫星 电视 接收) → `or`.
  - 通过 立法 (by means of legislation) → `:medium (立法-01)`.
- **以 X 形式/方式 → `:manner (形式 :mod X)` or `:manner X-event`.** Never identity-91 for these.
  - 以 投票 方式 投选 → `:manner (投票-01 :ARG0 voters)`; 以 大篇幅 刊载 → `:manner (篇幅 :mod (大))`.
  - The negated form (不会 以 队制 形式 进行) was `(进行-04 :ARG1-of (have-manner-91 :ARG2 (队制) :polarity -))`.
- **在 X 的 指令/帮助 下, 在 X 出手 相救 下 (under X's order or help) → `:cause` or `:reason` X**, never `:manner`. 在 X 和 Y 的 合作 下 → `:reason (合作-01 :ARG0 (and X Y))`. 在 X 出手 相救 下 → `:reason (and (出手-01 :ARG0 X) (相救-00 :ARG0 X))`.
- **在 X 方面 → `:topic X`, with no 方面 node** (在 演员 方面 → `:topic (演员)`; 在 欣赏 指数 方面 → `:topic (指数 …)`).
- **Names:** every token of the name and every punctuation token is its own `:opN`.
  - A following generic head noun is part of the name (R1 处理器, 千禧 球场, 黄大仙 站, Lexus GS 汽车, 哈伯 望远镜, 中央 电视台 网站, 布特 公园, 胡佛 村, 百老汇 剧院).
  - A company name includes 游戏/集团/有限 公司. A named war or operation → `(war :name "1027" "行动")`. A named election with its year → `(event :name "2000" "年" "总统大选")`.
  - A long committee title with a bracket is one name, brackets included: 解放军 艺术 系列 （ 音乐 专业 ） 资格 评审 执委 → `(执委 :ARG3-of (have-org-role-91 :ARG2 (association :name "解放军" "艺术" "系列" "（" "音乐" "专业" "）" "资格" "评审")))`.
  - An abbreviation in brackets goes into the same name: 联合国 （ UN ） → `(name :op1 "联合国" :op2 "UN")`. In the Gaza gold, 简称 UNRWA → `:ARG1-of (简称-01 :ARG2 (unrwa))`.
  - Quotation marks are not ops.
    - Book-title marks 《 》 are kept as ops in the tabloid newspaper text, in news, in game titles and in TV programme titles (`:op1 "《" :op2 "都市" :op3 "有约" :op4 "》"`).
    - Drop them elsewhere, including biographies (《 国歌法 》 → `(law :name "国歌法")`) and the episode article (《 戴 立克 的 进化 》 → `(show :name (name :op1 "戴" :op2 "立克" :op3 "的" :op4 "进化"))`). Episode and series titles are `show`; a film is `work-of-art`.
    - The 「 」 of a quoted headline used as an article title are kept: `(publication :name "「" "苏联" "复制" "一万个" "希特勒" "」")`.
  - The middle dot of a person's name as a separate token is kept as an op in this gold (`"希拉里" "·" "克林顿"`, `"戴维" "·" "田纳特"`); the season-summary gold dropped it (海蒂 · 克隆 → `:op1 "海蒂" :op2 "克隆"`).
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
    - `:place` (`(city "温哥华" :place (country-region "加西"))`, `(city "日照" :place (province "山东"))`, `(天台 :place (building "帝国大厦"))`).
    - Never make the larger place the parent. Writing a run of place tokens as one name is also accepted.
  - A descriptive title that is not a fixed name stays words. 法国 电视台 → `(电视台 :place (country "法国"))`. 林氏 贞孝坊 → `(贞孝坊 :mod (individual-person "林氏"))`. 医院 → `(医院)`.
  - **A named thing that is the subject of the first line (天桥 骄子 第十一季 是 … 节目 ， 在 … 由 美国 首播) carries the later predicates itself**: `(identity-91 :ARG1 (show … :ARG0-of (首播-01 …)) :ARG2 (节目 …))`. Do not hang 首播 under 节目.
- **Entity types:**
  - Languages (普通话, 粤语, 韩语) → language (but 中文 under `:medium` stayed a word node).
  - Companies and TV stations (BBC One, IGN) → company. Channels and programs → broadcast-program. Shows, series, episodes, exhibitions (展演) and tours → show. Festivals and summer camps (管乐 节, 夏令营) → festival. Named titles of honour → award.
  - News media, news websites and TV news (凤凰网, 新华网, 环球网, 新唐人 电视, 影音 俱乐部) → newspaper.
    - 周报 → magazine in one gold, newspaper in the tabloid gold. 美丽佳人 → magazine or publication. DVD Talk → magazine.
    - Facebook/Twitter → cultural-artifact. 维基百科 → organization. NASA → government-organization. 天文台 → `(organization :name "天文台")`. A team in a show (梦之队) → organization.
  - 联合国 agencies and international NGOs → international-organization. Universities → university (the biography gold wrote school in one list). Societies and 学会 → association or academic-organization. 美术馆 → museum. A shopping mall → building. 白宫, 帝国大厦 → building. A named park → park. A named spaceship (TARDIS) → ship.
  - 梵蒂冈 → country. 天主教 → religious-organization. 台湾, 中国 大陆, 加东/加西, 前 苏联 → country-region. 加沙 → local-region. 欧洲 → continent. 地球/火星/月球 → planet. 犹太 → ethnic-group. 艾滋 → disease.
  - Armed forces and army units (解放军 军乐团, 美国 空军, 美军) → military or armed-organization. 纳粹 → political-party. A named earthquake → earthquake. Elections, exams, named operations and named historical movements (文化 大革命) → event.
  - Government bodies (国会, 参议院, 铸币局, 气象署, 港府, 礼部, CRTC, 国务院, 全国 人大 常委会, 官方 in the archway gold) → government-organization. 全国 政协 → political-organization or government-organization. A plain 当局, 政府, 教育局 or 教育部 usually stays a word node.
  - X 籍 (party membership) → `(political-party …)` as a modifier. 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality "澳大利亚"))`.
  - **A country or region that modifies a noun → `:place`**:
    - 美国 超市 小报 → `(小报 :place (country "美国"))`; 英国 科幻 电视剧 → `(电视剧 :place (country "英国"))`;
    - 法国 科学家, 前 苏联 科学家, 美国 轰炸机, 美国 大兵, 美国 天文学家 → `:place`; 美国 历史 → `(历史 :place (country "美国"))`.
    - 美国 演员 → `:mod` occurred.
    - But 美国 的 外交 政策 and 美国 国债 → `:possessor`.
- **Persons, roles, pronouns:**
  - **Write have-org-role-91 in both forms; never have-org-role-92:**
    - an office with the title as the parent: `(title :ARG3-of (have-org-role-91 :ARG2 org))`, with no `:aspect` and no modal triple. Examples:
      - 美丽 佳人 杂志 时尚 专栏 总监 → `(总监 :mod (专栏 :mod (时尚)) :ARG3-of (have-org-role-91 :ARG2 (magazine …)))`;
      - 该刊 编辑 → `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`;
      - 驻 英国 大使 → `(大使 :ARG0-of (驻-01 :ARG1 (country "英国")))`;
    - a named person who holds the post: `(individual-person … :ARG1-of (have-org-role-91 :ARG2 (country "美国") :ARG3 (总统 :mod (前))))`. 教宗 → `:ARG3 (教宗)` with no ARG2. 创始人 X → `:ARG1-of (have-org-role-91 :ARG3 (人 :ARG0-of (创始-00)))`.
      - A critic of a medium (《 IGN 》 的 X) → `(X :ARG1-of (have-org-role-91 :ARG2 (company "IGN")))`; the episode gold also wrote `:ARG0-of (have-org-role-91 :ARG1 org)`.
    - 该台 的 最大 股东 → `(股东 :ARG2-of (have-org-role-91 :ARG1 (台 :mod (该))) :ARG1-of (have-degree-91 :ARG2 (大) :ARG3 (最)))`.
    - 其 编辑 → `(编辑 :possessor X)` also occurred.
    - 剧集 的 执行 制作 人 及 总 编剧 X → `(X :ARG0-of (identity-91 :ARG1 (and (制作人 :mod (执行-01) :place (剧集)) (编剧 :mod (总)))))`. 出任 《 眨眼 》 的 编剧 → `(出任-01 :ARG1 (编剧-00 :ARG1 (show "眨眼")))`.
  - **"他 (也) 是 A 委员 ， B 委员 ， C 主席" → one `(identity-91 :ARG1 person :ARG2 (and (委员 :ARG3-of (have-org-role-91 :ARG2 A)) (委员 :ARG3-of …) (主席 …)))`.** Do not write one have-org-role per post with the person as ARG1.
    - "X 是 A、B 等 大学 的 兼职 教授" → `(identity-91 :ARG1 X :ARG2 (教授 :mod (兼职) :place (大学 :example (and A B (等)))))`.
  - 任/先后 任 A、B、C (a series of posts) → `(任-01 :ARG1 (consecutive A B C) :mod (先后))`, each post with `:ARG3-of` the shared have-org-role-91.
  - Kinship:
    - `have-rel-role-92 :ARG2 Y :ARG3 (妻子)` (章小蕙 之父 → `:ARG3 (父)`);
    - the tabloid gold wrote `have-rel-role-91 :ARG3 (第一夫人 :mod (前) :place (country "美国"))`.
  - Appositions:
    - 姊妹台 → `(identity-91 :ARG2 (姊妹台 :possessor other-station))`;
    - professional apposition → `have-role-91 :ARG3`;
    - other appositions → identity-91 (超级 名模 海蒂·克隆 → `(individual-person … :ARG1-of (identity-91 :ARG2 (名模 :mod (超级))))`; 恐怖 首脑 宾拉登 → identity-91; 导演 占士 · 史唐 → `(person … :ARG1-of (identity-91 :ARG2 (导演)))`; 首名 人类 — 富商 格拉斯 → `(人类 :ord 1 :ARG1-of (identity-91 :ARG2 (person "格拉斯" :ARG1-of (identity-91 :ARG2 (富商)))))`, with 人类 as the head);
    - 守节 寡妇 廖黄氏 → `(person "廖黄氏" :mod (寡妇 :mod (守节)))` also occurred;
    - a biography opening "X ， 山东 日照 人 ， … 指挥家 ， … 指挥 ， …" → a top `and` of one identity-91 per apposition.
  - **"X 的 自制 新闻 节目 《 Y 》" → the named entity is the head**: `(show "晚间" "新闻" :ARG1-of (identity-91 :ARG2 (节目 …)))`, and later mentions refer to the show.
  - X 旗下 的 公司 → `(company :mod (旗下) :possessor X)`. 旗下 的 八卦 小报 《 Y 》 → `(newspaper "《" … "》" :ARG1-of (identity-91 :ARG2 (小报 :mod (旗下) :mod (八卦))))`.
  - Pronouns:
    - 他/她 → `(person :refer-person 3rd :refer-number singular)`; `individual-person` with the same attributes also occurred. 他们 → plural. 我们 → 1st plural. 咱/咱们 → `:refer-person incl`.
    - 幼年 的 他 → `(person :mod (幼年) …)`.
    - Non-human 它/此/这/之 → thing, or the clause variable. A pronoun whose referent is in the same sentence is that referent's variable. 其 系列 in a sentence whose owner is not named → `(系列 :mod (其))`.
    - 一个人 (someone, in a story) → `(individual-person :refer-person 3rd :refer-number singular)`.
  - 两人/二人 → `(人 :quant 2)`. X 等 人 → `(人 :example (and X (等)))`. "X 之一" → include-91.
  - "遇难者 中 1 人 为 A ， 1 人 来自 B …" → `(include-91 :ARG1 (and (person :quant 1 …) …) :ARG2 (遇难者))`.
  - An indefinite 多少/什么/任何 that is not a question stays a word node. Use `umr-unknown` only in real or embedded questions (问 她 如何 认识 博士 → `:manner (umr-unknown)`; 为何 → `(umr-unknown :reason-of event)`).
  - Agent nouns:
    - Keep these single tokens whole: 工作者, 考生, 网民, 幸存者, 遇难者, 优胜者, 记者, 作者, 科学家, 影评人.
    - The tabloid gold decomposed role nouns built on a plain action verb (读者, 看守人, 操作者, 观测员; see the tokenization exceptions).
    - Split two-token phrases: 同性恋 者 → `(者 :mod (同性恋))`. 工作 人员 → `(人员 :ARG0-of (工作-01))`. 主要 建议 人 → `(人 :ARG0-of (建议-01 …) :mod (主要))`.
    - 优胜 的 两位 设计师 → `(优胜者 :quant 2 :unit (位))`.
- **Modifiers:**
  - Split the usual compounds (关键词 → `(词 :mod (关键))`). Do not split 生命条, 本季, 本集, 每队, 时装周, 坏事, 首款, 邻国, 剧中, 俯视图, 陋习, 省内, 旧址, 视唱练耳.
  - A shared attributive before coordinated nouns is re-entrant on each noun: 各式各样 奇怪 的 新闻 与 专栏 → both 新闻 and 专栏 get `:mod 各式各样` and `:mod 奇怪`.
  - Subject-field modifiers → `:mod` in most golds.
    - The season-summary gold wrote `:topic` for the field of a person or institution: 缝纫 助手 → `(助手 :topic (缝纫))`, 时尚 编辑 → `:topic`, 乒乓 社交 俱乐部 → `(俱乐部 :topic (社交 :mod (乒乓)))`, 毕业 晚会 → `(晚会 :topic (毕业))`, 秋装 系列 → `:topic`, 八卦 小报 → `:topic`/`:mod`, 外交 政策 → `:topic`, 科幻 电视剧 → `:topic`.
    - Subject matter (庆典 活动, 有关 X 的 记载 → `(记载 :topic X)`) → `:topic`.
    - 历史 of X / 温哥华 的 世界 电视 → `:mod` also occurred. 收视 排行榜, 怪兽 电影 → `:mod`.
  - Stative adjectives with an entry are events: 奇怪-01, 严重-01, 大-01, 著名-01, 知名-01, 众多-01, 异常-01, 顺利-01, 困难-01, 强大-01, 精良-01, 普遍-01, 突然-01, 低-01, 有限-01, 朴实-01, 大方-01, 荒唐-01, 荒谬-01, 可笑-01, 庞大-01, 完好-01, 有趣-01.
    - Words with no entry as predicates → have-mod-91:
      - 乐谱 版本 不 统一 → `(have-mod-91 :ARG0 (版本 …) :ARG1 (统一) :polarity -)`;
      - 两队 人数 不均 → `(have-mod-91 :ARG0 (人数 …) :ARG2 (不均))`;
      - 报导 都是 真实 的 → `(have-mod-91 :ARG1 (报导-01) :ARG2 (真实) :mod (都))`;
      - 态度 偏软 → `(have-mod-91 :ARG0 (态度) :ARG1 (软 :mod (偏)))`.
    - **Attributive adjectives before a noun are plain `:mod`** (不同 程度, 重要 意义, 有名, 显赫, 富有, 知名 演员, 高级, 怪异, 邪恶, 神秘, 特别, 特制, 强劲).
      - The tabloid gold made a few attributives into events (显著 位置 → `(位置 :ARG0-of (显著-01))`, 真实 新闻 → `(新闻 :ARG0-of (真实-01))`, 常见 用语 → `:ARG0-of (常见-01)`, 人造 卫星 → `:ARG0-of (人造-01)`). Both forms are accepted.
      - 不合理 的 地方 → `(地方 :mod (合理 :polarity -))`.
    - Adjectives joined by 、 and 甚至 (不尊重 、 亵渎 甚至 侮辱 的 行为) → `or`, with `:mod (甚至)` on the last.
  - **Degree words: write the word as a node.**
    - 非常 看重 → `:degree (非常)`; 极为 普遍 → `(普遍-01 :degree (极为))`; 很 低 → `:mod (很)`; 整整 覆盖 → `:mod (整整)`; 完全 是 虚构 的 → `:mod (完全)`; 相当 有限 → `:mod (相当)`; 过于 侧重 → `:mod (过于)`.
    - Do not write `:degree intensifier/downtoner` for these.
    - Exceptions: 太 不 应该 → `(have-mod-91 :ARG1 (应该 :degree intensifier))`, 流传 甚广 → `:degree intensifier`, 十分 惊人 → `(惊人 :degree intensifier)`, 很重 的 戏份 → `(重-02 :degree intensifier)`, 最 活跃 → `(活跃-01 :degree intensifier)`.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`. 最 早 的 记载 → `(记载 :mod (早 :degree (最)))` also occurred. 太 饿 → `(饿-01 :ARG2-of (have-degree-91 :ARG3 (太)))`. 十大 → `(新闻 :quant 10 :ARG1-of (have-degree-91 :ARG2 (大)))`.
  - 超过/不到 + a quantity:
    - `(超过-01 :ARG1 (temporal-quantity …))`; `:mod (超过)` also occurred;
    - 不到 → `(到-01 :polarity -)`;
    - 不足 一天 的 时间 → `(时间 :ARG0-of (不足-01 :ARG2 (temporal-quantity …)))`;
    - 至少/总共/共 N → `:mod (至少/共)`.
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
  - 称 自 X 后 ， 他 感觉 到 Y → `(称-02 :ARG1 (感觉-01 … :temporal (后 :op1 X)))`. Later clauses of the same sentence that are the speaker's own acts (并 认为 …, 故 提倡 …) are not under 称.
- **Discourse connectives:**
  - **因为/由于 X ，所以 Y and 因 X 而 Y**:
    - the archway gold wrote `(have-cause-91 :ARG1 Y :ARG2 X)`;
    - the biography, tabloid and episode golds wrote `have-reason-91` for a person's situation or act explained by his acts, beliefs or circumstances:
      - 因 曾 担任 … 而 知名;
      - 因为 咳嗽 … 而 没能 入选;
      - 因为 旗下 小报 改为 彩色 ， 于是 创立 …;
      - 深信 X ， 于是 诱使 …;
      - 认为 X ， 故 提倡/故此 认为 …;
      - 后来 他 出任 … ， 这集 的 剧本 才 交由 X 负责.
    - Use have-reason-91 when the cause explains a person's act, status or outcome, and have-cause-91 for physical or historical causation. Never write `:reason` on Y for these; both runs did.
    - A 由于 B 而 C ，所以 D → `(have-cause-91 :ARG1 D :ARG2 (consecutive B C))`.
    - X 是 因为 A 而 衍生 的 产物 → `(identity-91 :ARG1 X :ARG2 (产物) :cause A)`.
    - X 是 Y ， 理应 Z ， 所以 W → `(have-reason-91 :ARG1 W :ARG2 (have-reason-91 :ARG1 Z :ARG2 (and identity identity)))`.
    - A reason-clause, purpose and result all in one sentence (因为 A ， 为 B ， 于是 C) → `(have-reason-91 :ARG1 (have-purpose-91 :ARG1 C :ARG2 B) :ARG2 A)`.
    - **鉴于 X (的 关系) ， Y → `(Y … :ARG1-of (have-reason-91 :ARG2 X))`** in the season-summary gold (鉴于 只有 3 人 晋身 时装周 关系, 鉴于 本季 为 团体 赛季); `:reason X` also occurred once. Drop 关系.
  - **原来 ， X (it turned out that X, explaining the previous sentence) → `(have-reason-91 :ARG1 (implicit-predicate) :ARG2 X)`** (both runs got this right; keep it).
  - A 致使 B → `(have-cause-91 :ARG1 B :ARG2 A)`. A ， 使得/令 B (a result) → `(A :cause-of B)`.
  - 因/因为 X with no 所以 or 而, inside a clause → `(Y :cause X)` or `:reason X` (因为 咳嗽 导致 … → `(exist-91 … :reason (咳嗽-01))`). A clause that ends in 因为 X (开除 了 实习生 ， 因为 她 …) → `(have-reason-91 :ARG1 main :ARG2 X)`.
  - Keep 导致/造成 as the root verb (ARG1 cause, ARG2 result). As a relative: 因 X 而 导致 的 意外 → `(意外 :ARG1-of (导致-01 :ARG0 X))`.
  - 受 X 影响 → `:cause (影响-01 :ARG0 X)`.
  - Consequences listed right after an event → `(event :cause-of (and …))`. Facts followed by 于是 引起 轩然大波 → `(have-reason-91 :ARG1 (引起-01 :ARG1 (轩然大波)) :ARG2 (and facts…))`. 令 X 大惑不解 after an event → `(event :cause-of (大惑不解-01 :ARG0 X))`.
  - **因此 / 有见于 / 见 X → `have-reason-91`**: ARG1 the result clause(s), ARG2 the reason clause(s).
    - A ， 并 B ， 计划 因此 告吹 → `(have-reason-91 :ARG1 (告吹-00 …) :ARG2 (and A B))`. Never write `:reason (thing)` when the cause is in the same sentence.
    - Use `:reason (thing)` only when the cause is in the previous sentence (为此).
  - **but-91: the clause after 但/然而/不过/可是/还是 is `:ARG2`.**
    - **"A ， 但 B" contrasting a plan or a first state with what happened next (原本 A ， 但 后来 B; 起初 打算 A ， 但 …; 原先 打算 A ， 但 只能 B; 欣赏 A ， 但 认为 B) → `(but-91 :ARG1 A :ARG2 B)` as the root.**
    - In a list of a critic's statements where 但 (也/同时) adds a criticism after praise (他 给 了 X 分 ， 欣赏 A ， 但 同时 直言 B; 喜欢 A ， 但 也 指 B) and in a narrated sequence (A ， B ， 然而 C), the gold wrote `(and A … (but-91 :ARG2 B))` or `(consecutive A B (but-91 :ARG2 C))`.
    - 虽然 X ，但/不过/可是 Y → `(but-91 :ARG1 X :ARG2 Y)`. 虽然 X ， (考虑 到 …) Y with no 但 → the same `(but-91 :ARG1 X :ARG2 Y)`. 尽管 X ， Y (仍) … → `(but-91 :ARG1 Y :ARG2 X)`. 即使 X ， (还是) Y → `(but-91 :ARG1 X :ARG2 Y)`. Both runs wrote `:concession` for sentence-initial 虽然/尽管; the gold did not.
    - 不但 没有 X ， 反 (而) Y; 非但 未能 X ， 反而 Y → `(Y :substitute (X :polarity -))`, or flat ops of an `and` with X negated.
    - When both sides of the 虽然 … 但 contrast each contain an `and` of clauses, put the `and` inside each side.
    - A sentence-initial 不过/但/然而 that contrasts with the previous sentence:
      - `(but-91 :ARG2 whole-sentence)`, with no ARG1;
      - the tabloid gold wrote `(but-91 :ARG1 whole-sentence)`;
      - the season-summary gold dropped 但 and wrote a plain `and`;
      - when the sentence itself has a 虽然 … 但 contrast, use that contrast only (不过 内容 虽然 荒诞不经 ， … 仍然 遵循 … → one but-91 with ARG1 the 虽然 clause).
    - A ， 而 事实上 B (the story says A, but in fact B) → `(and A (but-91 :ARG2 (B :mod (事实上))))`.
  - 尽管 X (after the main clause) → `(have-concession-91 :ARG1 main :ARG2 X)` or `:concession X`.
  - **Parallel clauses with 而 / 则 / 而 … 则 → `and`.** This holds even when the clauses describe different things: 原属 A 的 牌照 改组 为 X ， 而 原属 B 的 … 则 改组 为 Y; 工作日 … 一 小时 ， 周末 则 为 半小时; 韩语 节目 … ， 越南语 节目 则 …; 他 被 杀害 ， 而 博士 则 被 带到 ….
    - Do not use `contrast-91` for these; both runs did again in the episode text, and the gold did not.
    - The archway gold wrote `and-contrast` for "一般 为 X ， 少数 则 为 Y".
    - A general clause followed by its specifics (两台 随后 亦 进行 改组 ： A ， 而 B) → a flat `and` of the general event and each specific.
    - Drop 则. 却 was kept as `:mod (却)` in the season-summary gold. 而是/而非 → `and-but`. 不仅 A ， (而且/并) B → `(and (A :mod (不仅)) B)`.
    - A sentence-initial adverb (不料, 另一边 厢) that covers both clauses goes on the top node: `(and … :manner (不料))`.
  - 若/如果 X ， Y → `(have-condition-91 :ARG1 Y :ARG2 X)`. X 要 Y 就 应 Z (to achieve Y one should Z) → `(Z :purpose Y)` in the episode gold.
  - Purpose 为/为了/以/用以 X after the verb → `:purpose` (for a sentence-initial purpose, see the serial verbs).
  - **除了 X 外 ， Y → `(subtract-91 :ARG1 Y :ARG2 X)` as the root**, or `:subtraction X` on the entity of Y that X is set against (除了 固有 的 A 饰演 博士 和 B 扮演 的 C 外 ， 出演 D 的 也 有 戏份 → `(D-person :subtraction (and (博士 :ARG1-of (饰演-01 :ARG0 A)) (C :ARG1-of (扮演-01 :ARG0 B))))`). Never put `:subtraction` on have-91 or another predicate.
  - **Examples at the start of a sentence (例如/如/比如):**
    - the archway gold wrote `(have-example-91 :ARG1 (implicit-predicate) :ARG2 clause)`, with the implicit-predicate coreferent with the previous sentence's event; earlier golds left out ARG1;
    - the episode gold wrote `(implicit-argument :example clause)` (比如 雷娜 起初 打算 …; 比如 在 剧中 …);
    - both forms are accepted.
    - A ， 如 B 、 C 、 D (inside a sentence) → `(A :example (and B C D))`.
  - **此外/另外/然后/还有/首先 at the start of a sentence**: usually dropped. The episode gold wrote `(and :op1 (implicit-predicate) :op2 whole-sentence)` (此外 … 情节 也 被 删除; 然后 是 道具 问题; 首先 是 经费 的 问题), with the implicit-predicate coreferent with the previous item. Either form is accepted. "首先/然后 是 X 问题 ， …" → `(exist-91 :ARG1 (问题 :topic X :ARG1-of (identity-91 :ARG2 the clauses)))`.
  - Examples and lists:
    - …，包括 A 和 B (examples) → `(whole :ARG1-of (have-example-91 :ARG2 (and A B)))`, `(whole :example …)` or `(whole :ARG0-of (包括-01 :ARG1 (and A B …)))` (TV-station and episode golds). A sentence-initial "其他 有名 的 X 包括 A 和 B" kept 包括-01 inside have-example-91.
    - 镜头 都 在 纽约 取景 ， 其中 包括 A 、 B 、 C → 包括 hangs on 镜头 (what the 其中 refers to), not on 纽约.
    - X ： A 、 B 、 C (a list after a colon) → `(X :ARG1-of (include-91 :ARG2 (and A B C)))`.
    - X 当中 包含 A 、 B → `(X :ARG0-of (包含-01 :ARG1 (and A B)))`.
    - 其 系列 当中 的 3 款 设计 → `(设计 … :ARG1-of (include-91 :ARG2 (系列 …)))`.
    - X 等 Y → `(Y :example (and X … (等)))`, not include-91. 题材 有 A 、 B … 等 → `(题材 :example (and A B … (等)))`.
    - Inside an identity: 为 “钦旌节孝” 等 → `:ARG2 (have-example-91 :ARG1 subject :ARG2 (钦旌节孝))`.
    - 以 A、B 和 C 等 语言 → `(语言 :ARG2-of (include-91 :ARG1 (and A B C (等))))`.
  - **`consecutive`** is for these:
    - plot and incident narration. In plot text, a sentence of successive acts (回到 X ， 告诉 Y …， 然而 …; 发现 … 后 试图 杀死 …， X 舍身 取命 救 了 …; 问 …， 指 …), and the content of 讲述 (试图 A ， 众人 阻止 A), are `consecutive`. Both runs wrote `and` for many of these;
    - explicit procedures (查访 后 报告 ， 然后 上报);
    - "A ， 结果 B" (梦之队 可 选择 … ， 结果 选择 了 X → `(consecutive (选择-01 …) (选择-01 … :mod (结果)))`; 进行 检查 ， 结果 发现 …);
    - **the life events of a biography**:
      - 当选 … ， 从此 进入 政界 ， 并于 2013 年 连任;
      - 自办 学会 ， 并 被 推举 为 主席;
      - 通过 体检 ， 并 … 考入;
      - 考入 … 之后 ， 才 开始 学习;
      - 先后 任 … ， 出任 … ， 至 … 不再 担任;
      - 提出 提案 ， 成为 建议 人.
      - Both runs wrote `and` for these;
    - events of a told story in order (响应 … ， 甚至 怀 了 孩子).
    - Use `and` instead in these cases:
      - in encyclopedia and history text about an institution, a chain of events with 并/再/随后/遂 (申请 … ， 并于 … 获批 ， 再 于 … 启播);
      - the steps of one challenge in a season summary (运用 X 设计 A ， 并 运用 A 设计 B; 为 模特儿 试衣 ， 与 造型师 讨论 …);
      - a character's agreement plus action (博士 同意 ， 并 协助 …) and the parallel attempts of one scene (赶到 …， 试图 …， 未能 成功 ， 被 击 …).
  - Between nouns: 和/及/、/与 → `and`; 或 → `or`. A list of alternative places for one recurring act (在 婚丧 、 商业 活动 中 播放) → `or`.
  - "A 和 B 的 Y" with different owners (中央 电视台 和 TVBS 的 新闻节目; 文汇报 与 新浪网 的 报导) → one Y per owner: `(and (Y :possessor A) (Y :possessor B))`, or `(and (报导-01 :ARG0 A) (报导-01 :ARG0 B))`.
- **Adverbs:**
  - Usually drop 并, 则, 便, 终于 (终于 立法 → `:temporal (终于)` occurred). The season-summary gold kept 并 as `:mod (并)` on a few clauses (节目组 并 事先 分为 两队); dropping it is acceptable.
  - **Keep these as `:mod (word)`**: 亦, 也, 遂, 都, 又, 已/已经, 曾, 才, 就, 早, 同样, 甚至, 却, 还, 竟然, 依然, 只/只能/只有/仅, 均, 仍然/仍, 一度, 全面, 全员, 原本, 原, 本人, 其实, 事实上, 并未, 分别, 重点, 先后, 成功, 连续, 不仅, 险 (险 被 淘汰), 结果, 据传, 亲眼, 大致, 极力, 好好, 几乎, and the repetition words 重新, 再次, 再度.
    - 只有/只 → `(exist-91 … :mod (只))` (整个 高密 只有 8 个 名额); `(人 :quant 3 :mod (只有))` (只有 3 人); 只有 《 X 》 仍 坚持 … → `(newspaper … :mod (只有))`. 只用 了 3 天 → `:duration (temporal-quantity :quant 3 :unit (天) :mod (只))`.
    - **成功 + verb → `(verb :mod (成功))`, never 成功-01** (成功 考入, 已 成功 将 X 改造 成 Y, 成功 阻止). Both runs wrote `:ARG0-of (成功-01)` in the episode text. 未能 成功 alone → `(成功-01 :polarity -)`.
    - 一直 in a negated clause (一直 未能 启播) → `:mod`.
    - Do not write `:frequency` or `:manner` for 重新/再次/再度 in general (再次 体检 → `:frequency (再次)` occurred in the biography gold).
  - Time words → `:temporal` (最终, 后来, 当时, 随后, 后续, 近期, 事先, 过去, 立刻, 最后, 不久, 同时, 即将, 暂时, 此时, 这时, 刚, 曾/曾经 in the tabloid gold).
  - Manner words → `:manner` (亲自, 亲, 公开, 逐步, 逐渐, 直接, 及时, 适度, 强制, 一并, 一同, 正面, 稳定, 精确, 清楚, 大肆, 轮流, 随意, 顺利, 特意, 秘密, 神秘, 意外, 严格, 充分, 纯粹, 一致, 纷纷, 忽然, 悄悄地).
  - Frequency words (经常, 通常, 每天, 多次, 有时, 重复) → `:frequency` (`:mod` also occurred).
  - 所有/每 → `:quant (所有)` in the season-summary gold (所有 挑战赛, 所有 设计师). 每位 设计师 → `:mod (每位)`. 某些/许多/一些/有些/大量 → `:quant`.
- **Locatives:**
  - 在 X 上/中/下 (a physical place) → `:place (中 :op1 X)` (在 拿破仑 头骨 中/上 → `(中 :op1 (头骨 …))`; 改 在 自由 神像 之下 → `(下 :op1 (work-of-art …))`).
  - With an event noun or an abstract thing, drop the 中/上: 在 牌照 上 加入 → `:ARG2 (牌照)`; 于 听证会 上 → `:place (听证会)`; 在 本次 挑战 中 → `:place (挑战 :mod (本次))`; 在 标题 点出 → `:place (标题)`; 在 新闻 中 出现 → `(中 :op1 (新闻))` also occurred.
  - 牌坊 上 → `:place (牌坊 :direction (上))` also occurred.
  - A sentence-initial 本次 挑战 (topic: in this challenge) → `:place (挑战 :mod (本次))` on the main event (the season-summary gold put it on the designed act or the have-91, not on 须). 本次 挑战 的 材料 → `(材料 :place (挑战 …))`.
  - 在 X 情况 下 → `:condition (情况 …)`.
  - A place where something appears (中央公园 出现 失踪人口) → `(出现-01 :ARG0 place :ARG1 thing)`.
  - A part of a place or object → `(part :part whole)`, e.g. `(港口 :part (北部 :part (加沙)))`, `(右下角 :part (文))`, `(头版 :part newspaper)`.
    - 车队 的 7 名 工作者 → `(工作者 :part (车队))`. 杂志 内页 → `(内页 :part (杂志))`; 杂志 封面 → `(封面 :part (杂志))`.
    - `:part-of` also occurred (纸本/网络版/内容 :part-of the newspaper, 机身 :part-of 飞机, 底部/屋顶/正面 :part-of the building, 剧本 :part-of the show). Either direction is accepted for these.
  - X 被 Y 的 位置 → `(位置 :place-of (Y-event …))`.
  - Moving to a place → `:goal` or the verb's ARG1 (回到/来到/走到/赶到 X → `:ARG1 X`). 从 X 迁至 Y → `(迁至-01 :ARG1 … :ARG2 Y :source X)`. 联同 X 迁至 → `:companion X`. 从 海外 购入 → `:place (海外)`. 联同 X 担任/前往/胜出 → `:companion X`. A 与 B 走到 X → `(走到-01 :ARG0 (and A B))`.
- **Non-verbal clauses:**
  - "A 是/为 B", an apposition and 即 X → identity-91. 不是/并非 → identity-91 with `:polarity -`.
    - "A 为 B 的 一种 ， 是 C" (two predications on one subject) → identity-91 nested: `(identity-91 :ARG1 (identity-91 :ARG1 A :ARG2 B) :ARG2 C)`; `and` is the fallback. "国歌 是 A 、 是 B" → `(and (identity-91 :ARG1 国歌 :ARG2 A) (identity-91 :ARG1 国歌 :ARG2 B))`.
    - "X 设有 两条 频道 ， 分别 是 A 和 B" → `(频道 :ARG1-of (identity-91 :ARG2 (and A B)))` inside the 设有 clause.
    - "X 是 由 A 设计 的 Y" and "X 是 A 从 Y 得知 的" → the verb is the root. "X 是 特意 安排 的" → `(安排-01 :ARG1 X :manner (特意))`.
    - **"其中 最 Adj 的 就是 X" → the adjective is the root**: `(著名-01 :ARG0 X :mod (其中) :ARG2-of (have-degree-91 :ARG3 (最)))`, with no identity-91 and no thing node.
    - "X 只能 是 A 与 B 之间" → `(exist-91 :ARG1 (之间 :op1 (and A B)) :ARG2 X :mod (只能))`.
    - The 机会 to do X → `(机会 :ARG1-of (identity-91 :ARG2 X-event))`.
    - 标语 ： 「 … 」, 警语 ： 「 … 」, 大 标题 为 … → identity-91 with the content as ARG2.
    - X 的 得分 是 85 分 → `(identity-91 :ARG1 (得分-00 :ARG0 X) :ARG2 (score-entity :value 85 :unit (分)))`.
  - Prices → `have-value-91 :ARG2 (monetary-quantity …)`. 价值 N 的 X → `(X :ARG0-of (价值-01 :ARG1 money))`.
  - **有/拥有 with an owner → have-91 (`(have-91 :ARG0 军队 :ARG1 (and 盟友 资源))`), never exist-91 or 有-03.** But 拥有 as written → 拥有-01 (该 周报 曾经 拥有 过 一个 节目 → `(拥有-01 … :temporal (曾经) :aspect state)`), and 有 + verb → the verb (see the light verbs).
    - 学员 只有 … 时间 → `(have-91 :ARG0 学员 :ARG1 (时间 …))`.
    - The golds number have-91 inconsistently. The specification says ARG1 possessor, ARG2 possessum; the episode gold wrote ARG0/ARG1 throughout. Either is accepted.
    - 与 X 有 暧昧 关系 → `(有-03 :ARG0 (and A X) :ARG1 (关系 :mod (暧昧)))` in the tabloid gold.
  - exist-91 for:
    - a place with something in it: 台金 地区 内 有 至少 10 座 X; 湖南省 至少 有 1 座; 国歌 中 有 中国 故事 → `(exist-91 :ARG1 (中 :op1 国歌) :ARG2 (故事 …))`; 机身 和 机翼 上 有 标志; 在 … 方面 没有 统一 标准;
    - "A 和 B (没有) 关系" → `(exist-91 :ARG1 (and A B) :ARG2 (关系) :polarity -)`.
  - 有 学校/有 学生/有 学者 (some) → `(学校 :quant (有))` or no node, with no have/exist node. 本季 有 16 位 设计师 争取 … → `(争取-01 :ARG0 (设计师 :quant 16 :unit (位)) :temporal (本季))`.
  - Passives:
    - 被 X verb → the verb with X as agent. 遭 X 批评 → `(批评-01 :ARG0 X …)`. 获 X 批准/发放 → the agent goes on that verb.
    - 遭到 X 的 诅咒 → `(诅咒-01 :ARG0 X :ARG1 person)`, with no 遭到 node in the tabloid gold.
    - 被 X 聘为 Y → `(聘-01 :ARG0 X :ARG1 person :ARG2 Y)`. 由 X 穿着 → `(穿-01 :ARG0 X :ARG1 thing)`. 为 X 所 引用 → `(引用-01 :ARG0 X …)`.
- **Quantities:** `:quant` and `:unit` go on the counted noun.
  - 7 名 工作者 → `(工作者 :quant 7 :unit (名))`; 10 座 牌坊 → `(牌坊 :quant 10 :unit (座))`; 约 100 公吨 粮食 → `(粮食 :quant (约 :op1 100) :unit (公吨))`; 925 万 加元 → `(monetary-quantity :quant 9250000 :unit (加元))`.
  - 约 N → `(约 :op1 N)`; N 左右 → `(左右 :op1 quantity)`; N 以上 → `(以上 :op1 N)`; 三到 四个 → `(or :op1 3 :op2 4)`.
  - Distances → distance-quantity (the episode gold wrote `:value` instead of `:quant`). Earthquake magnitudes → seismic-quantity. Percentages → percentage-entity. Temperatures → temperature-quantity. Scores out of a maximum → `(score-on-scale-91 :ARG1 6.7 :ARG3 10)`.
  - 部分/许多/所有/各/大部分/一些 → `:mod` or `:quant` (小 部分 → `:quant (部分 :mod (小))`).
- **Recorded constructions:**
  - 以 X 为 Y → `(为-02 :ARG0 X :ARG1 Y)` (以 帝国大厦 为 背景 的 剧集 → `(剧集 :ARG0-of (为-02 :ARG1 (背景) :ARG2 building))`; 把 这 集 以 大 萧条 为 时代背景 → `(为-02 :ARG0 person :ARG1 (背景 :mod (时代)) :ARG2 (date-entity :era (大萧条)))`).
  - 以 《 T 》 为题 评价 X → `(评价-02 :ARG1 X :instrument (题 :ARG0-of (为-01 :ARG1 T-content)))`. 以 博君一笑 为 目的 → `(identity-91 :ARG1 (目的 :purpose-of event) :ARG2 (博君一笑))`.
  - 让/使/令 + person + verb → `(让-02/令-01 :ARG0 :ARG1 person :ARG2 verb)`. 让 他 再次 体检 的 通知 → `(通知 :ARG0-of (让-02 :ARG1 他 :ARG2 (体检-01 …)))`.
    - 这 也 使 她 最终 … (这 = the previous clause) → `(clause :cause-of result)`. Do not write 使 as 让-02 with a clause ARG0.
  - Negation 不/未/没/无需/未有 → `:polarity -`.
  - Casualties: `(罹难-01 :ARG1 (人 :quant 17))`. 身亡-01 / 不治身亡-01 / 惨死-01 take `:ARG0`.
- **Demonstratives and possession:**
  - 此/这/该/这种/这场/这次/本次 X → `(X :mod (word))`. With a classifier, split it: 这座 牌坊 → `(牌坊 :mod (这) :unit (座))`; 这张 照 → `(照 :mod (这) :unit (张))`; 这架 飞机 → `(飞机 :mod (这) :unit (架))`; 这场 危机 → `(危机 :mod (这) :unit (场))`. 这些 现象 → `:mod`/`:quant (这些)`.
  - X 的 Y → `(Y :possessor-of X)`. This inverted form is in four golds. `(Y :possessor X)` occurred in older golds, throughout the TV-station gold, in the biography gold (他 的 努力, 我们 的 国歌), in the season-summary gold (其 系列), in the tabloid gold (其 内容, 看守人 的 孩子) and in the episode gold (这集 的 背景, 格拉斯 的 指令, 博士 的 踪影). Never write `:poss` or `:poss-of`.
  - Members → `:part`. Body parts → `:part-of` or `:part` (头骨 :part 拿破仑; 脸庞 :part 撒旦魔; 遗骸 :part-of 拿破仑).
  - A station's channels → `(频道 :part-of station)` or `:possessor`.
  - A team and its members: 梦之队 的 设计师 → `(设计师 :part (organization "梦之队"))`; 保持真我队 的 两名 队员 → `(队员 … :part-of (organization …))`; 两队 人数 → `(人数 :part (队 :quant 2))`. 其余 的 戴 立克 → `(其余 :part (ethnic-group …))`.
- **Aspect:** never use `achievement`.
  - A single completed event, including a purpose or a historical event (表扬, 兴建, 执政 in history, 设 总部/分部 when founded) → `performance`.
    - **Biography, season summary, plot summary and tabloid stories: almost every event is `performance`.** This covers:
      - purposes (招生, 参加, 推广, 普及, 体检, 完成 作品, 购买 布料, 汲取 灵感, 找寻 灵感, 讽刺, 见证);
      - the act required by 须 (设计 a garment);
      - the examples in a list of misdeeds (改变, 嬉笑, 打闹, 播放, 演唱, 使用);
      - posts and tasks done once: 担任 评委 and 担任 评审 in one season, 带队, 演出, 举办 讲座, 学习 音乐 in childhood, 加入 a team, 竞赛 节目, 有关 时装 设计 → 设计-01 performance, 晋身 时装周, 协助 完成, 指导;
      - single acts of a told story: 引用, 报导, 拍, 公布, 引起, 刊登, 收看, 逃走, 合作.
    - Both runs wrote `process`, `activity` or `habitual` for these; avoid those three unless the text marks repetition explicitly (连续 十年 都 提出 → habitual or performance). 立法-01 → process.
    - Exceptions in the season-summary gold: 淘汰-01 and 豁免-01 inside 豁免权 → `process`; 宣传-01, 拍摄-01, 出席-01 under 用作 → `process`.
    - Filming a show (拍摄, 取景) → `habitual` in the episode gold.
  - Ongoing → `activity`.
  - States → `state`. This covers:
    - identity, have-91/exist-91, 须-01, 必须-01, 认为, 见, 言 (据 X 所言), 坚持 (a stance), 拥有, 打算, 考虑 到;
    - holding a post (任, 现任, 出任, 担任 a post, 不再, 连任), and a finished stop described as a property (已经 停止 发行 → 停止-01 state);
    - 知名, 掌控 (a procedure), 用作, 包含, 价值, 剩下;
    - scene descriptions with 着/著, 降 暴雨, 维持, 被 困, 限于, and statements of results.
  - Customary acts, policies, rules and regular broadcasting or publishing (播放 节目, 广播, 回放, 轮流 担任, 发行, 报导 as the paper's habit, 加注 警语, someone's job: 工作 的 剧院) → `habitual`.
  - Attempts and plans (计划), self-study (自学), joining a team (参加 宣传队) → `endeavor`. Unfinished movement (追 侏儒, 跑) → `endeavor`. The 让 under 呼吁 → endeavor.
  - 水浸, 倾泻, 增加, and the planned content of 计划/打算 → `process`.
- **Temporal triples. `(A :before B)` = B is earlier than A. `(A :after B)` = B is later than A.**
  - Every event and every date-entity needs one. Never give one to `and`/`consecutive`. An era word node does not need one.
  - A past event → `(document-creation-time :before X)`. A date → `(document-creation-time :before date)` + `(date :overlap X)` or `(date :contained X)`.
  - Generic or permanent states → `(present-reference :overlap X)` or `(document-creation-time :overlap X)`. States still true now → `(document-creation-time :overlap X)` (天桥 骄子 第十一季 是 … 节目 → `(document-creation-time :overlap identity-91)`). 目前 … 已经 停刊 → `(document-creation-time :depends-on 停刊-01)`.
  - **Encyclopedia and history text: give almost every event its own triple with document-creation-time** (`:before` for past events, `:overlap` for present states). Add only a few intra-sentence links (X 后 Y, a purpose). Do not chain every event of the sentence with `:overlap`; the runs did, the gold did not.
    - A sentence with no date may be linked to the main event of the previous sentence (`(s14 计划 :overlap s15 计划)`).
  - Biography: a dated event gets only `(date :overlap event)`; the other clauses link to the main clause of their sentence; undated sentences get `(document-creation-time :before main)`.
  - News: anchor each sentence's main event to document-creation-time and link the other events of the sentence to it.
  - Plot summaries, season summaries, tabloid stories and incident narration:
    - Anchor each sentence's main event with `(document-creation-time :before main)` and link the other events of the sentence to it.
    - In a plot summary the gold instead linked each sentence's first event to the last event of the previous sentence (`(prev :after next)`), so that the story forms one chain. Either is accepted.
    - A prize won at the end of a challenge comes after the work (`(have-91 :after 获得-01)`).
    - In a citation, the cited report is earlier: `(引用-01 :before 报导-01)`, `(报导-01 :before content)`.
  - Inside a sentence:
    - "X 后 Y" → `(X :after Y)`;
    - a `:temporal` event → `(X :contained main)`;
    - a purpose → `(main :overlap sub)`, or `(main :after sub)`;
    - reported content → `(report :before content)` when it is earlier, otherwise `:overlap`.

The practice material is given to you in 12 parts; this is part 11. The current notes already hold what you wrote from the earlier parts.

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
    :ARG0 (s1p / individual-person
        :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1i / identity-91
            :ARG2 (s1g / 歌手
                :place (s1c / country :name (s1cn / name :op1 "美国")))
            :aspect state))
    :ARG1 (s1k / 演唱会)
    :place (s1v / sports-facility
        :name (s1vn / name :op1 "曼彻斯特" :op2 "竞技场")
        :place (s1e / country :name (s1en / name :op1 "英国")))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / 发生爆炸-00
    :temporal (s2l / 临近-01
        :ARG0 (s2k / 演唱会)
        :ARG1 (s2w / 尾声)
        :aspect process)
    :temporal (s2d / date-entity
        :time (s2t / h22m33)
        :timezone (s2z / 时间 :mod (s2o / 当地)))
    :cause-of (s2x / and
        :op1 (s2s / 死亡-01 :ARG1 (s2p / 人 :quant 23) :aspect performance)
        :op2 (s2u / 伤-01 :ARG1 (s2q / 人 :quant 119) :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 发生爆炸-00
    :place (s3q / 区域 :mod (s3t / 体育场))
    :temporal (s3d / date-entity :day (s3y / 当晚) :time (s3h / h22m33))
    :temporal (s3l / 临近-01
        :ARG0 (s3s / show
            :name (s3sn / name :op1 "“" :op2 "危险" :op3 "女人" :op4 "”" :op5 "巡回" :op6 "演唱会")
            :possessor (s3g / individual-person :name (s3gn / name :op1 "格兰德")))
        :ARG1 (s3w / 尾声)
        :aspect process)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 达-01
        :ARG0 (s4c / 观众 :mod (s4d / 现场))
        :ARG1 (s4e / 人 :quant 21000)
        :degree intensifier
        :aspect state)
    :op2 (s4f / 离开-01
        :ARG0 (s4g / 人士 :quant (s4h / 大批))
        :ARG1 (s4i / 体育场)
        :temporal (s4j / 事发-01 :aspect performance)
        :aspect activity)
    :op3 (s4k / 聚集-01
        :ARG1 s4g
        :place (s4l / 大堂)
        :purpose (s4m / 购买-01 :ARG0 s4g :ARG1 (s4n / 纪念品) :aspect process)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 宣布-01
        :ARG0 (s5c / 警察
            :place (s5d / local-region :name (s5dn / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5e / 事件)
        :ARG2 (s5f / 袭击-01 :mod (s5g / 恐怖) :quote s5b :aspect performance)
        :aspect performance)
    :op2 (s5h / 认定-02
        :ARG0 s5c
        :ARG1 s5e
        :ARG2 (s5i / 攻击-01 :mod (s5j / 自杀) :quote s5b :aspect performance)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / identity-91
        :ARG1 (s6c / 这)
        :ARG2 (s6d / 袭击-01
            :mod (s6e / 恐怖)
            :ARG1-of (s6f / have-degree-91
                :ARG2 (s6g / 惨重-01
                    :ARG0 (s6h / 死伤 :place (s6i / country :name (s6in / name :op1 "英国")))
                    :aspect state)
                :ARG3 (s6j / 最)
                :aspect state)
            :range (s6k / 以来
                :op1 (s6l / event :name (s6ln / name :op1 "伦敦" :op2 "七七" :op3 "爆炸案")))
            :aspect performance)
        :aspect state)
    :op2 (s6m / identity-91
        :ARG1 s6c
        :ARG2 (s6o / 袭击-01
            :mod (s6p / 恐怖)
            :ord (s6q / ordinal-entity :value 1 :unit (s6r / 起)
                :range (s6s / 以来
                    :op1 (s6t / 策动-01
                        :ARG0 (s6u / armed-organization
                            :name (s6un / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                        :ARG1 (s6v / 爆炸案)
                        :temporal (s6w / date-entity :year 1996)
                        :aspect performance)))
            :place (s6x / city :name (s6xn / name :op1 "曼彻斯特"))
            :aspect performance)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / 声称-01
    :ARG0 (s7b / 警方)
    :ARG1 (s7c / and
        :op1 (s7d / 身亡-01
            :ARG0 (s7e / 人 :quant 23)
            :place (s7f / 爆炸-01 :aspect performance)
            :quote s7a
            :aspect performance)
        :op2 (s7g / 受伤-01
            :ARG0 (s7h / 人 :quant 59
                :ARG0-of (s7i / 包括-01 :ARG1 (s7j / 儿童) :aspect state))
            :quote s7a
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 包括-01
    :ARG0 (s8b / 者 :ARG0-of (s8c / 死-01 :aspect state))
    :ARG1 (s8d / 者 :ARG0-of (s8e / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 派遣-01
        :ARG0 (s9c / organization :name (s9cn / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9d / 救护车 :quant 60 :unit (s9e / 辆))
        :ARG2 (s9f / 赶往-01 :ARG0 s9d :ARG1 (s9g / 现场) :aspect performance)
        :aspect performance)
    :op2 (s9h / 护送-01
        :ARG0 s9c
        :ARG1 (s9i / 人 :quant 59)
        :ARG2 (s9j / 到-01 :ARG0 s9i :ARG1 (s9k / 医院 :mod (s9l / 当地)) :aspect performance)
        :aspect performance)
    :op3 (s9m / 救治-01
        :ARG0 s9c
        :ARG1 (s9n / 者 :ARG0-of (s9o / 轻伤-01 :aspect state))
        :place s9g
        :aspect performance)
    :op4 (s9p / identity-91
        :ARG1 (s9q / 人 :quant 12
            :ARG1-of (s9r / include-91
                :ARG2 (s9s / 者 :ARG0-of (s9t / 伤-01 :aspect state))))
        :ARG2 (s9u / 儿童
            :age (s9v / 以下 :op1 (s9w / temporal-quantity :quant 16 :unit (s9x / 岁))))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10a / 受伤-01
    :ARG0 (s10b / individual-person
        :name (s10n / name :op1 "格兰德")
        :ARG1-of (s10i / identity-91 :ARG2 (s10g / 歌手) :aspect state))
    :polarity -
    :place (s10e / 事件)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / 认定-02
    :ARG0 (s11b / 警方)
    :ARG1 (s11c / 者 :ARG0-of (s11d / 袭击-01 :aspect performance))
    :ARG2 (s11e / individual-person
        :name (s11n / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
        :age (s11f / temporal-quantity :quant 22 :unit (s11g / 岁))
        :ARG1-of (s11h / identity-91
            :ARG2 (s11i / 移民
                :mod (s11j / 籍 :mod (s11k / country :name (s11kn / name :op1 "英国")))
                :mod (s11l / 裔 :mod (s11m / world-region :name (s11mn / name :op1 "中东"))))
            :aspect state)
        :ARG0-of (s11o / 引起-01
            :ARG1 (s11p / 注意-01
                :ARG0 (s11q / 部门 :mod (s11r / 情报))
                :aspect performance)
            :aspect performance))
    :aspect performance)

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 出生-01
        :ARG0 (s12c / individual-person :refer-person 3rd :refer-number singular)
        :temporal (s12d / date-entity :year 1994)
        :place (s12e / 家庭
            :mod (s12f / 穆斯林)
            :mod (s12g / country :name (s12gn / name :op1 "利比亚"))
            :place (s12h / 南部 :part-of (s12i / city :name (s12in / name :op1 "曼彻斯特"))))
        :aspect performance)
    :op2 (s12j / 长大-01
        :ARG0 s12c
        :place (s12k / city-district :name (s12kn / name :op1 "华里区"))
        :aspect performance)
    :op3 (s12l / 住在-01
        :ARG0 s12c
        :ARG1 (s12m / city-district :name (s12mn / name :op1 "法尔洛菲德"))
        :aspect activity)
    :op4 (s12o / 去-01
        :ARG0 (s12p / and
            :op1 (s12q / individual-person :name (s12qn / name :op1 "萨尔曼"))
            :op2 (s12r / 弟兄 :possessor s12q))
        :frequency (s12u / 常)
        :purpose (s12s / 礼拜-00
            :ARG0 s12p
            :place (s12t / religious-organization
                :name (s12tn / name :op1 "迪玆伯里" :op2 "清真寺"))
            :aspect habitual)
        :aspect habitual)
    :op5 (s12v / 指-02
        :ARG0 (s12w / 消息)
        :ARG1 (s12x / identity-91
            :ARG1 (s12y / 父亲
                :mod (s12z / 保安)
                :ARG3-of (s12aa / have-rel-role-92 :ARG2 s12p :aspect state))
            :ARG2 (s12ac / 常客 :part-of s12t)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG2 (s13b / and
        :op1 (s13c / 否认-01
            :ARG0 (s13d / 者
                :ARG0-of (s13e / 礼拜-00 :aspect habitual)
                :part (s13f / 寺))
            :ARG1 (s13g / 说法 :mod (s13h / 这) :quant 1)
            :aspect performance)
        :op2 (s13i / 表示-01
            :ARG0 s13d
            :ARG1 (s13j / and
                :op1 (s13k / 知道-01
                    :ARG0 (s13l / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13m / umr-unknown
                        :ARG1-of (s13n / identity-91
                            :ARG2 (s13o / person :refer-person 3rd :refer-number singular)
                            :aspect state))
                    :polarity -
                    :quote s13i
                    :aspect state)
                :op2 (s13p / 见-01
                    :ARG0 s13l
                    :ARG1 s13o
                    :polarity -
                    :quote s13i
                    :aspect performance))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14a / consecutive
    :op1 (s14b / 加入-01
        :ARG0 (s14c / individual-person :name (s14n / name :op1 "阿比迪"))
        :ARG1 (s14d / 黑帮)
        :aspect performance)
    :op2 (s14e / 变成-01
        :ARG1 s14c
        :ARG2 (s14f / 分子 :mod (s14g / 激进))
        :temporal (s14h / 来 :op1 (s14i / 近年))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 布告-00
        :ARG0 (s15c / 清真寺)
        :ARG1 (s15d / 支持-01
            :ARG0 s15c
            :ARG1 (s15e / and
                :op1 (s15f / 反-01 :ARG1 (s15g / 恐))
                :op2 (s15h / 尊严 :mod (s15i / 生命)))
            :aspect performance)
        :temporal (s15j / date-entity :year 2015)
        :mod (s15k / 曾)
        :aspect performance)
    :op2 (s15l / 震惊-01
        :ARG0 (s15m / 抱怨-01
            :ARG0 (s15n / individual-person :name (s15nn / name :op1 "阿比迪"))
            :temporal (s15o / 当时)
            :aspect performance)
        :ARG1 (s15p / 人 :ARG0-of (s15q / 负责-01 :aspect state))
        :aspect performance)
    :op3 (s15r / 继续-01
        :ARG0 s15n
        :ARG1 (s15s / 展现-01
            :ARG0 s15n
            :ARG1 (s15t / 面目 :mod (s15u / 仇恨))
            :aspect performance)
        :temporal (s15v / 后 :op1 s15b)
        :aspect activity))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 就读-01
        :ARG0 (s16c / individual-person :name (s16cn / name :op1 "阿比迪"))
        :place (s16d / university :name (s16dn / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16e / date-entity :year 2014)
        :aspect activity)
    :op2 (s16f / 学习-01
        :ARG0 s16c
        :ARG1 (s16g / 管理 :mod (s16h / 工商))
        :aspect activity)
    :op3 (s16i / 开除-01
        :ARG1 s16c
        :temporal (s16j / 后)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / 回到-01
    :ARG0 (s17b / 父母)
    :ARG1 (s17c / country :name (s17cn / name :op1 "利比亚"))
    :temporal (s17d / 后
        :op1 (s17e / 下台-01
            :ARG0 (s17f / individual-person
                :name (s17fn / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 成为-01
        :ARG1 (s18c / 住处
            :possessor (s18d / individual-person :name (s18dn / name :op1 "阿贝迪"))
            :place (s18e / city-district :name (s18en / name :op1 "法尔洛菲德")))
        :ARG2 (s18f / 重点
            :topic (s18g / 调查-01 :ARG0 (s18h / 警察) :aspect activity))
        :aspect performance)
    :op2 (s18i / consecutive
        :op1 (s18j / 破-02
            :ARG0 (s18k / 警察 :mod (s18l / 武装-01 :aspect state))
            :ARG1 (s18m / 门)
            :instrument (s18n / 炸药 :mod (s18o / 遥控-01 :aspect state))
            :aspect performance)
        :op2 (s18p / 进入-01
            :ARG0 s18k
            :ARG1 (s18q / 房屋)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 被捕-01
        :ARG0 (s19c / individual-person
            :name (s19cn / name :op1 "伊斯梅尔")
            :age (s19d / temporal-quantity :quant 23 :unit (s19e / 岁))
            :ARG1-of (s19f / have-rel-role-92
                :ARG2 (s19g / individual-person :name (s19gn / name :op1 "阿贝迪"))
                :ARG3 (s19h / 哥哥)
                :aspect state))
        :place (s19i / 南部 :part-of (s19j / city :name (s19jn / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19k / exist-91
        :ARG2 (s19l / 关联 :ARG1 s19c :ARG2 (s19m / 袭击案))
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 展开-01
        :ARG0 (s20c / 警方)
        :ARG1 (s20d / 行动-01
            :ARG0 s20c
            :place (s20e / 地点 :quant 2 :unit (s20f / 个) :mod (s20g / 另外)
                :part (s20h / 南部 :part-of (s20i / city :name (s20in / name :op1 "曼彻斯特"))))
            :aspect performance)
        :aspect performance)
    :op2 (s20k / 突袭-01
        :ARG0 s20c
        :ARG1 (s20l / 住址 :quant 1 :unit (s20m / 个)
            :place (s20n / city-district :name (s20nn / name :op1 "华里区")))
        :aspect performance)
    :op3 (s20o / 逮捕-01
        :ARG0 s20c
        :ARG1 (s20p / 人士 :quant 3 :unit (s20q / 名)
            :ARG0-of (s20r / 支援-01
                :ARG1 (s20s / 网络
                    :possessor (s20t / 者 :ARG0-of (s20u / 袭击-01 :aspect performance)))
                :aspect state))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / 报-01
    :ARG0 (s21b / 人员 :quant 1 :unit (s21c / 位)
        :ARG0-of (s21d / 工作-01
            :place (s21e / 社区 :mod (s21f / 穆斯林))
            :aspect habitual))
    :ARG1 (s21g / 称-02
        :ARG1 (s21h / and
            :op1 (s21i / 警告-01
                :ARG0 s21b
                :ARG1 (s21j / 英国人)
                :temporal (s21k / 前
                    :op1 (s21l / temporal-quantity :quant 5 :unit (s21m / 年)))
                :mod (s21n / 曾)
                :quote s21g
                :aspect performance)
            :op2 (s21o / 发表-01
                :ARG0 (s21p / individual-person :name (s21pn / name :op1 "萨尔曼"))
                :ARG1 (s21q / 言论
                    :ARG1-of (s21r / identity-91
                        :ARG2 (s21s / 声援-01
                            :ARG1 (s21t / 分子 :mod (s21u / 恐怖))
                            :aspect performance)
                        :aspect state))
                :quote s21g
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22a / 试图-01
    :ARG0 (s22b / 机关 :mod (s22c / 情报))
    :ARG1 (s22d / 确定-01
        :ARG0 s22b
        :ARG1 (s22e / umr-choice
            :op1 (s22f / truth-value
                :polarity-of (s22g / 行事-01
                    :ARG0 (s22h / 者 :ARG0-of (s22i / 袭击-01 :aspect performance))
                    :manner (s22j / 单独)
                    :aspect activity))
            :op2 (s22k / have-org-role-92
                :ARG1 s22h
                :ARG2 (s22l / 网络 :mod (s22m / 主义 :mod (s22n / 恐怖)))
                :ARG3 (s22o / 成员)
                :aspect state))
        :aspect process)
    :temporal (s22p / 后
        :op1 (s22q / 浮现-01
            :ARG1 (s22r / 情报
                :ARG1-of (s22s / identity-91
                    :ARG2 (s22t / 声称-01
                        :ARG1 (s22u / 回-01
                            :ARG0 (s22v / person :refer-person 3rd :refer-number singular)
                            :ARG1 (s22w / country :name (s22wn / name :op1 "叙利亚"))
                            :temporal (s22x / 最近)
                            :aspect performance)
                        :aspect state)
                    :aspect state))
            :aspect performance))
    :aspect endeavor)

# ::snt 23
# sentence level graph:
(s23a / 告诉-01
    :ARG0 (s23b / individual-person
        :name (s23bn / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23c / have-org-role-91
            :ARG2 (s23d / government-organization
                :name (s23dn / name :op1 "法国" :op2 "内政" :op3 "部"))
            :ARG3 (s23e / 部长)
            :aspect state))
    :ARG2 (s23f / 电视台 :place (s23g / country :name (s23gn / name :op1 "法国")))
    :ARG1 (s23h / and
        :op1 (s23i / 回来-01
            :ARG1 (s23j / individual-person :name (s23jn / name :op1 "萨尔曼"))
            :source (s23k / country :name (s23kn / name :op1 "叙利亚"))
            :quote s23a
            :aspect performance)
        :op2 (s23l / 联系-02
            :ARG0 s23j
            :ARG1 (s23m / armed-organization :name (s23mn / name :op1 "伊斯兰国"))
            :ARG1-of (s23n / 证实-01 :aspect performance)
            :quote s23a
            :aspect state))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 逮捕-01
        :ARG0 (s24c / 当局 :place (s24d / country :name (s24dn / name :op1 "叙利亚")))
        :ARG1 (s24e / 父亲
            :ARG3-of (s24f / have-rel-role-92
                :ARG2 (s24g / 者 :ARG0-of (s24h / 袭击-01 :aspect performance))
                :aspect state))
        :temporal (s24i / date-entity :month 5 :day 23)
        :aspect performance)
    :op2 (s24j / 逮捕-01
        :ARG0 s24c
        :ARG1 (s24k / 弟弟
            :ARG3-of (s24l / have-rel-role-92 :ARG2 s24g :aspect state))
        :temporal (s24m / date-entity :month 5 :day 24)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 怀疑-01
    :ARG1 (s25b / and
        :op1 (s25c / 策划-01
            :ARG0 (s25d / 弟弟)
            :ARG1 (s25e / 袭击-01 :aspect performance)
            :place (s25f / country :name (s25fn / name :op1 "叙利亚"))
            :aspect performance)
        :op2 (s25g / 接触-01
            :ARG0 s25d
            :ARG1 (s25h / individual-person :name (s25hn / name :op1 "萨尔曼"))
            :frequency (s25i / 频繁)
            :aspect habitual)
        :op3 (s25j / 熟知-01
            :ARG0 s25d
            :ARG1 (s25k / 计划
                :topic (s25l / event
                    :name (s25ln / name :op1 "曼彻斯特" :op2 "竞技场" :op3 "爆炸案")))
            :aspect state))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26a / 显示-01
    :ARG0 (s26b / 图片
        :topic (s26c / 残片
            :part-of (s26d / 装置 :mod (s26e / 简易) :mod (s26f / 爆炸)))
        :ARG1-of (s26g / 发表-01
            :ARG0 (s26h / newspaper
                :name (s26hn / name :op1 "《" :op2 "纽约时报" :op3 "》"))
            :aspect performance))
    :ARG1 (s26i / and
        :op1 (s26j / 藏-01
            :ARG1 (s26k / 炸药 :part-of (s26l / 炸弹))
            :place (s26m / 中
                :op1 (s26n / 容器 :mod (s26o / 轻量级) :material (s26p / 金属)))
            :aspect state)
        :op2 (s26q / 藏-01
            :ARG1 s26k
            :place (s26r / 中
                :op1 (s26s / or
                    :op1 (s26t / 夹克衫 :mod (s26u / 黑色))
                    :op2 (s26v / 背包 :mod (s26w / 蓝色))))
            :aspect state))
    :aspect state)

# ::snt 27
# sentence level graph:
(s27a / have-place-91
    :ARG1 (s27b / 者
        :ARG1-of (s27c / 受害-01 :aspect state)
        :quant (s27d / 大多数))
    :ARG2 (s27e / 周围
        :op1 (s27f / 者 :ARG0-of (s27g / 袭击-01 :aspect performance)))
    :temporal (s27h / 事发-01 :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 掀翻-00
        :ARG1 (s28c / 身躯
            :part (s28d / 者 :ARG0-of (s28e / 袭击-01 :aspect performance)))
        :cause (s28f / 冲击力 :mod (s28g / 爆炸-01 :aspect performance))
        :aspect performance)
    :op2 (s28h / 穿透-00
        :ARG0 s28c
        :ARG1 (s28i / 大门
            :ARG0-of (s28j / 进入-01
                :ARG1 (s28k / sports-facility :name (s28kn / name :op1 "竞技场"))
                :aspect performance))
        :aspect performance)
    :op3 (s28l / 暗示-01
        :ARG1 (s28m / and
            :op1 (s28n / 藏-01
                :ARG1 (s28o / 装置 :mod (s28p / 爆炸))
                :place (s28q / 中 :op1 (s28r / 背包))
                :aspect state)
            :op2 (s28s / 推向-01
                :ARG1 s28d
                :ARG2 (s28t / 前)
                :temporal s28g
                :aspect performance))
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / 发现-01
    :ARG1 (s29b / 装置
        :mod (s29c / 小型)
        :ARG0-of (s29d / 疑似-01 :ARG1 (s29e / 引爆器 :mod (s29f / 手动)) :aspect state))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / 表示-01
    :ARG0 (s30b / individual-person
        :name (s30bn / name :op1 "安珀" :op2 "·" :op3 "路德")
        :ARG1-of (s30c / have-org-role-91
            :ARG3 (s30d / 大臣 :mod (s30e / 内政))
            :aspect state))
    :ARG1 (s30f / and
        :op1 (s30g / 愤怒-01
            :ARG0 s30b
            :ARG1 (s30h / 泄露-01
                :ARG1 (s30i / and
                    :op1 (s30j / 名字
                        :possessor (s30k / individual-person :name (s30kn / name :op1 "阿贝迪")))
                    :op2 (s30l / 信息 :mod (s30m / 其他) :mod (s30n / 绝密)
                        :ARG1-of (s30o / 交给-01
                            :ARG2 (s30p / 情报部门
                                :mod (s30q / and
                                    :op1 (s30r / country :name (s30rn / name :op1 "美国"))
                                    :op2 (s30s / country :name (s30sn / name :op1 "法国"))))
                            :aspect performance)))
                :temporal (s30t / 内
                    :op1 (s30u / temporal-quantity :quant (s30v / 数) :unit (s30w / 小时)
                        :temporal (s30x / 后 :op1 (s30y / 案发-01 :aspect performance))))
                :place (s30z / 媒体 :mod (s30aa / 新闻))
                :aspect performance)
            :quote s30a
            :aspect state)
        :op2 (s30ab / 妨碍-01
            :ARG0 s30h
            :ARG1 (s30ac / 工作 :mod (s30ad / 调查-01 :aspect activity))
            :quote s30a
            :aspect performance)
        :op3 (s30ae / 需要-02
            :ARG0 (s30af / 人员 :mod (s30ag / 调查))
            :ARG2 (s30ah / 避免-01
                :ARG0 s30af
                :ARG1 (s30ai / 引起-01
                    :ARG0 s30af
                    :ARG1 (s30aj / 警觉
                        :possessor (s30ak / 共犯
                            :part (s30al / 者 :ARG0-of (s30am / 袭击-01 :aspect performance))))
                    :aspect performance)
                :aspect process)
            :quote s30a
            :aspect state))
    :aspect performance)

# ::snt 31
# sentence level graph:
(s31a / 要求-02
    :ARG0 (s31b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31c / 方 :mod (s31d / country :name (s31dn / name :op1 "美")))
    :ARG2 (s31e / 继续-01
        :ARG0 s31c
        :ARG1 (s31f / 泄露-01 :ARG0 s31c :ARG1 (s31g / 信息) :aspect performance)
        :polarity -
        :aspect endeavor)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 认为-02
        :ARG1 (s32c / 不利-01
            :ARG0 (s32d / 行为 :mod (s32e / 背叛) :mod (s32f / 这种)
                :possessor (s32g / 官员 :mod (s32h / 我行我素)
                    :ARG1-of (s32i / have-org-role-91
                        :ARG2 (s32j / 机构 :mod (s32k / 情报))
                        :aspect state)))
            :ARG1 (s32l / 取得-01
                :ARG0 (s32m / 行动 :mod (s32n / 国际) :mod (s32o / 调查))
                :ARG1 (s32p / 成功)
                :aspect performance)
            :degree intensifier
            :aspect state)
        :aspect state)
    :op2 (s32q / 表明-01
        :ARG1 (s32r / 扩大-01
            :ARG1 (s32s / 漏洞
                :topic (s32t / 安全-01
                    :ARG0 (s32u / 行动
                        :mod (s32v / and
                            :op1 (s32w / country :name (s32wn / name :op1 "美国"))
                            :op2 (s32x / country :name (s32xn / name :op1 "法国"))))
                    :aspect state))
            :aspect activity)
        :aspect state))

# ::snt 33
# sentence level graph:
(s33a / 称-02
    :ARG0 (s33b / 报道-01
        :ARG0 (s33c / company :name (s33cn / name :op1 "BBC"))
        :aspect performance)
    :ARG1 (s33d / and
        :op1 (s33e / 表示-01
            :ARG0 (s33f / and
                :op1 (s33g / government-organization
                    :name (s33gn / name :op1 "政府")
                    :mod (s33h / country :name (s33hn / name :op1 "英国")))
                :op2 (s33i / 警察 :place s33h))
            :ARG1 (s33j / 愤怒-01
                :ARG0 s33f
                :temporal (s33k / 后
                    :op1 (s33l / 展示-01
                        :ARG0 (s33m / 报纸
                            :mod (s33n / country :name (s33nn / name :op1 "美国")))
                        :ARG1 (s33o / 照片
                            :topic (s33p / 现场
                                :mod (s33q / event
                                    :name (s33qn / name :op1 "曼彻斯特" :op2 "爆炸案"))))
                        :manner (s33r / 明显)
                        :aspect performance))
                :aspect state)
            :quote s33a
            :aspect performance)
        :op2 (s33t / 表示-01
            :ARG0 (s33u / 主任 :mod (s33v / 警察 :mod (s33w / 反恐)))
            :ARG1 (s33x / 摧毁-01
                :ARG0 (s33y / 泄露-01 :aspect performance)
                :ARG1 (s33z / and
                    :op1 (s33aa / 行动 :mod (s33ab / 调查)
                        :possessor (s33ac / person :refer-person 3rd :refer-number plural))
                    :op2 (s33ad / 自信
                        :possessor (s33ae / and
                            :op1 (s33af / 者 :ARG1-of (s33ag / 受害-01 :aspect state))
                            :op2 (s33ah / 目击者))))
                :manner (s33ai / 无形中)
                :aspect performance)
            :quote s33a
            :aspect performance)
        :op3 (s33aj / 补充-01
            :ARG0 (s33ak / 人士 :mod (s33al / 消息)
                :part (s33am / government-organization :name (s33amn / name :op1 "白厅")))
            :ARG1 (s33an / and
                :op1 (s33ao / 愤怒-01
                    :ARG0 (s33ap / person :refer-person 1st :refer-number plural)
                    :degree intensifier
                    :aspect state)
                :op2 (s33aq / 接受-01
                    :ARG1 (s33ar / 行为 :mod (s33as / 这种))
                    :polarity -
                    :aspect state))
            :quote s33a
            :aspect performance)))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 发现-01
        :ARG0 (s34c / 警方)
        :ARG1 (s34d / 物品 :mod (s34e / 可疑))
        :place (s34f / park :name (s34fn / name :op1 "座堂" :op2 "花园"))
        :temporal (s34g / date-entity :day (s34h / 第二天) :time (s34i / h13m32))
        :aspect performance)
    :op2 (s34j / 出动-01
        :ARG0 s34c
        :ARG1 (s34k / 小组 :mod (s34l / 控制 :mod (s34m / 爆炸)))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 确认-02
    :ARG1 (s35b / 物品)
    :ARG2 (s35c / 衣物
        :ARG1-of (s35d / 遗留-01 :place (s35e / 现场) :aspect performance))
    :temporal (s35f / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / 提供-01
    :ARG0 (s36b / and
        :op1 (s36c / 居民 :place (s36d / city :name (s36dn / name :op1 "曼彻斯特")))
        :op2 (s36e / 出租车公司))
    :ARG1 (s36f / and
        :op1 (s36g / 交通 :mod (s36h / 免费))
        :op2 (s36i / 住宿 :mod s36h))
    :ARG2 (s36j / 民众
        :ARG1-of (s36k / 滞留-01 :place (s36l / 演唱会) :aspect state))
    :medium (s36m / cultural-artifact :name (s36mn / name :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 走散-00
    :ARG0 (s37b / and :mod (s37d / 许多)
        :op1 (s37c / 父母)
        :op2 (s37e / 孩子))
    :place (s37f / 演唱会)
    :temporal (s37g / 后 :op1 (s37h / 事发-01 :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 提供-02
        :ARG0 (s38c / 酒店 :mod (s38d / 附近) :quant 1 :unit (s38e / 家))
        :ARG2 (s38f / 儿童 :ARG1-of (s38g / 走失-00 :aspect performance))
        :ARG3 (s38h / 庇护-01 :aspect state)
        :aspect performance)
    :op2 (s38i / 带到-01
        :ARG0 (s38j / 警方)
        :ARG1 (s38k / 父母们)
        :ARG2 s38c
        :purpose (s38l / 认领-00 :ARG0 s38k :ARG1 (s38m / 小孩) :aspect process)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39b / 暂停-01
        :ARG0 (s39c / station
            :name (s39cn / name :op1 "曼彻斯特维多利亚站")
            :quant (s39d / 部分)
            :ARG0-of (s39e / 地处-01
                :ARG1 (s39f / 下方
                    :part-of (s39g / sports-facility :name (s39gn / name :op1 "竞技场")))
                :aspect state))
        :ARG1 (s39h / 服务)
        :aspect performance)
    :op2 (s39i / 疏散-01 :ARG1 (s39j / 乘客) :aspect performance)
    :op3 (s39k / 继续-01
        :ARG0 s39c
        :ARG1 (s39l / 关闭-01 :ARG1 s39c :aspect state)
        :temporal (s39m / 第二天)
        :aspect activity))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 称-01
        :ARG0 (s40c / individual-person
            :name (s40cn / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40d / have-org-role-91 :ARG3 (s40e / 首相) :aspect state))
        :ARG1 (s40f / 事件)
        :ARG2 (s40g / 袭击-01 :mod (s40h / 恐怖) :mod (s40i / 骇人听闻)
            :quote s40b :aspect performance)
        :aspect state)
    :op2 (s40j / 主持-01
        :ARG0 s40c
        :ARG1 (s40k / organization :name (s40kn / name :op1 "民事紧急情况委员会"))
        :temporal (s40l / 第二天 :temporal (s40m / 早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41b / 称-01
        :ARG0 (s41c / individual-person :name (s41cn / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41d / 事件)
        :ARG2 (s41e / 行为 :mod (s41f / 邪恶))
        :aspect state)
    :op2 (s41g / 致敬-01
        :ARG0 s41c
        :ARG1 (s41h / and
            :op1 (s41i / 居民 :mod (s41j / 当地))
            :op2 (s41k / 企业 :mod s41j)
            :ARG0-of (s41l / 帮助-01
                :ARG1 (s41m / 者 :ARG1-of (s41n / 受害-01 :aspect state))
                :aspect performance))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42a / 宣布-01
    :ARG0 (s42b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42c / 举行-01
        :ARG1 (s42d / 仪式 :mod (s42e / 守夜))
        :temporal (s42f / 第二天 :temporal (s42g / 晚上))
        :place (s42h / facility :name (s42hn / name :op1 "阿尔伯特广场"))
        :aspect process)
    :temporal (s42j / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / 宣布-01
    :ARG0 (s43b / 党派 :mod (s43c / 各大))
    :ARG1 (s43d / 暂停-01
        :ARG0 s43b
        :ARG1 (s43e / 活动
            :mod (s43f / 竞选-01 :aspect activity)
            :topic (s43g / 大选
                :place (s43h / country :name (s43hn / name :op1 "英国"))
                :temporal (s43i / date-entity :year 2017)))
        :aspect performance)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 表达-01
    :ARG0 (s44b / individual-person
        :name (s44bn / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44c / have-org-role-91 :ARG3 (s44d / 女王) :aspect state))
    :ARG1 (s44e / 同情-01
        :ARG0 s44b
        :manner (s44f / 深切 :degree intensifier)
        :aspect state)
    :ARG2 (s44g / 人们
        :ARG1-of (s44h / 影响-01
            :ARG0 (s44i / 事件 :mod (s44j / 这起) :mod (s44k / 可怕))
            :aspect performance))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01
        :ARG0 (s45c / 作家 :mod (s45d / 专栏 :mod (s45e / 政治)))
        :ARG1 (s45f / 推特 :mod (s45t / 这条) :possessor s45c)
        :temporal (s45g / 后 :op1 (s45h / 事发-01 :aspect performance))
        :aspect performance)
    :op2 (s45i / 称-02
        :ARG0 s45c
        :ARG1 (s45j / 需要-02
            :ARG0 s45c
            :ARG2 (s45k / 寻找-01
                :ARG0 s45c
                :ARG1 (s45l / 方案 :mod (s45m / 最终) :mod (s45n / 解决))
                :aspect process)
            :aspect state)
        :aspect performance)
    :op3 (s45o / 认为-02
        :ARG0 (s45p / 人 :mod (s45q / 部分))
        :ARG1 (s45r / exist-91
            :ARG1 s45f
            :ARG2 (s45u / 嫌疑
                :ARG1-of (s45v / identity-91
                    :ARG2 (s45w / 煽动-01
                        :ARG1 (s45x / 发动-01
                            :ARG1 (s45y / 清洗 :mod (s45z / 种族))
                            :ARG2 (s45aa / 群体 :mod (s45ab / 穆斯林)
                                :place (s45ac / country :name (s45acn / name :op1 "英国")))
                            :aspect process)
                        :aspect process)
                    :aspect state))
            :aspect state)
        :aspect state)
    :op4 (s45ad / 惹来-01
        :ARG0 s45f
        :ARG1 (s45ae / 非议-01 :aspect performance)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 举办-01
        :ARG0 (s46c / sports-organization
            :name (s46cn / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46d / 仪式 :mod (s46e / 默哀-01 :aspect performance))
        :reason (s46f / thing :refer-person 3rd :refer-number singular)
        :temporal (s46g / 前
            :op1 (s46h / 开赛-01
                :ARG0 (s46i / and
                    :op1 (s46j / sports-organization
                        :name (s46jn / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部")
                        :ARG1-of (s46k / identity-91
                            :ARG2 (s46l / 球会 :mod (s46m / 当地))
                            :aspect state))
                    :op2 (s46n / sports-organization
                        :name (s46nn / name :op1 "阿贾克斯")
                        :place (s46o / country :name (s46on / name :op1 "荷兰"))))
                :place (s46p / game
                    :name (s46pn / name :op1 "欧霸杯" :op2 "决赛")
                    :temporal (s46q / date-entity :year 2017)
                    :place (s46r / country :name (s46rn / name :op1 "瑞典")))
                :aspect performance))
        :aspect performance)
    :op2 (s46s / 加强-01
        :ARG0 s46c
        :ARG1 (s46t / 措施 :mod (s46u / 安全) :mod (s46v / 防护))
        :place (s46w / 周边 :part-of (s46x / 球场))
        :aspect performance)
    :op3 (s46y / 系上-01
        :ARG0 (s46z / 球员 :part (s46aa / 队 :quant 2))
        :ARG1 (s46ab / 丝带 :mod (s46ac / 黑))
        :manner (s46ad / 不约而同)
        :temporal (s46ae / 比赛-01 :aspect activity)
        :purpose (s46af / 表达-01
            :ARG0 s46z
            :ARG1 (s46ag / 哀悼-01
                :ARG0 s46z
                :ARG1 (s46ah / 罹难者 :place (s46ai / 事件 :mod (s46aj / 此)))
                :aspect state)
            :aspect performance)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01
        :ARG0 (s47c / sports-organization :name (s47cn / name :op1 "曼联"))
        :ARG1 (s47d / have-condition-91
            :ARG1 (s47e / 举办-01
                :ARG0 s47c
                :ARG1 (s47f / 仪式 :mod (s47g / 庆祝) :mod (s47h / 游行))
                :polarity -
                :aspect performance)
            :ARG2 (s47j / 顺利-01
                :ARG0 (s47i / 夺冠-01 :ARG0 s47c :aspect performance)
                :aspect state))
        :temporal (s47k / 之前 :op1 (s47l / thing))
        :aspect performance)
    :op2 (s47m / 决议-01
        :ARG0 (s47n / 乐团 :mod (s47o / 当地)
            :place (s47p / country :name (s47pn / name :op1 "瑞典")))
        :ARG1 (s47q / 取消-01
            :ARG0 s47n
            :ARG1 (s47r / 出席-01
                :ARG0 s47n
                :ARG1 (s47s / 演出 :mod (s47t / 开幕))
                :aspect performance)
            :aspect performance)
        :temporal (s47u / 后
            :op1 (s47v / 获知-01
                :ARG0 s47n
                :ARG1 (s47w / 事件 :mod (s47x / 爆炸))
                :aspect performance))
        :aspect performance)
    :op3 (s47y / 表示-01
        :ARG0 s47n
        :ARG1 (s47z / identity-91
            :ARG1 (s47aa / 这)
            :ARG2 (s47ab / 时机 :topic (s47ac / 演出))
            :polarity -
            :quote s47y
            :aspect state)
        :medium (s47ad / 声明-01 :aspect performance)
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献给-01
        :ARG0 (s48c / sports-organization :name (s48cn / name :op1 "曼联"))
        :ARG1 (s48d / 奖杯)
        :ARG2 (s48e / city :name (s48en / name :op1 "曼彻斯特市"))
        :temporal (s48f / 后
            :op1 (s48g / 夺冠-01
                :ARG0 s48c
                :place (s48h / game :name (s48hn / name :op1 "欧霸杯"))
                :aspect performance))
        :aspect performance)
    :op2 (s48i / 捐出-01
        :ARG0 (s48j / sports-organization
            :name (s48jn / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部")
            :mod (s48k / 劲旅 :mod (s48l / 同城)))
        :companion s48c
        :manner (s48af / 联手)
        :ARG1 (s48m / monetary-quantity :quant 1000000 :unit (s48n / 英镑)
            :ARG1-of (s48o / 作为-01
                :ARG2 (s48p / 基金 :mod (s48q / 救助))
                :aspect state))
        :aspect performance)
    :op3 (s48r / 成为-01
        :ARG1 (s48s / and
            :op1 (s48t / 关键字
                :mod (s48u / acityunited)
                :possessor s48j
                :ARG1-of (s48v / identity-91 :ARG2 (s48w / 城 :mod (s48x / 团结)) :aspect state))
            :op2 (s48y / 作品 :mod (s48z / 图文) :mod (s48aa / 相关) :mod (s48ab / 衍伸)))
        :ARG2 (s48ac / 话题 :mod (s48ad / 大))
        :place (s48ae / 社交网络)
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / 震惊-01
        :ARG0 (s49c / individual-person
            :name (s49cn / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")
            :ARG1-of (s49d / have-org-role-91
                :ARG2 (s49e / sports-organization
                    :name (s49en / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部队"))
                :ARG3 (s49f / 总教练)
                :aspect state))
        :degree intensifier
        :temporal (s49g / 后
            :op1 (s49h / 听闻-01
                :ARG0 s49c
                :ARG1 (s49i / 事件 :mod (s49j / 爆炸案))
                :aspect performance))
        :reason (s49k / 参与-01
            :ARG0 (s49l / 妻儿 :possessor s49c)
            :ARG1 (s49m / 演唱会
                :possessor (s49n / individual-person :name (s49nn / name :op1 "亚莉安娜"))
                :temporal (s49o / 当晚))
            :mod (s49p / 正好)
            :aspect performance)
        :aspect state)
    :op2 (s49q / 表态-01
        :ARG0 (s49r / 球团)
        :ARG1 (s49s / 意见 :mod (s49t / 后续)
            :topic (s49u / 问题 :mod (s49v / 相关) :topic (s49w / 家庭 :mod (s49x / 有关))))
        :polarity -
        :reason (s49y / 伤亡-01
            :ARG1-of (s49z / 造成-01
                :ARG0 (s49aa / 事件 :mod (s49ab / 该))
                :aspect performance)
            :aspect performance)
        :concession (s49ac / 得知-01
            :ARG0 s49r
            :ARG1 (s49ad / 安然无恙-01 :ARG0 s49l :aspect state)
            :temporal (s49ae / 事后)
            :aspect performance)
        :aspect performance)
    :op3 (s49af / but-91
        :ARG2 (s49ag / 指定-02
            :ARG0 (s49ah / 政府 :mod (s49ai / 当地))
            :ARG1 (s49aj / sports-facility
                :name (s49ajn / name :op1 "阿提哈德球场")
                :ARG1-of (s49ak / identity-91 :ARG2 (s49al / 球场 :mod (s49am / 主)) :aspect state))
            :ARG2 (s49an / 中心 :mod (s49ao / 紧急) :mod (s49ap / 救难))
            :temporal (s49ar / 当晚 :temporal (s49aq / 事发-01 :aspect performance))
            :purpose (s49as / 协助-02
                :ARG0 s49aj
                :ARG1 (s49at / 安顿-01
                    :ARG1 (s49au / 伤员者)
                    :aspect process)
                :aspect endeavor)
            :aspect performance)))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 拿下-01
        :ARG0 (s50c / sports-organization
            :name (s50cn / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部")
            :ARG1-of (s50d / include-91 :ARG2 (s50e / 球队 :mod (s50f / 决赛))))
        :ARG1 (s50g / 总冠军
            :topic (s50i / league
                :name (s50in / name :op1 "英格兰" :op2 "超级" :op3 "联赛")))
        :temporal (s50j / 甫)
        :aspect performance)
    :op2 (s50k / 取消-01
        :ARG0 s50c
        :ARG1 (s50l / 活动
            :mod (s50m / 庆祝-01 :aspect activity)
            :mod (s50n / 游街)
            :mod (s50o / 夺冠))
        :reason (s50q / 突发事件 :mod (s50r / 此一))
        :temporal (s50s / 前夕
            :op1 (s50t / 开赛-01
                :place (s50u / game
                    :name (s50un / name :op1 "英格兰" :op2 "足总杯" :op3 "总决赛"))
                :aspect performance))
        :aspect performance)
    :op3 (s50v / 投入-02
        :ARG0 s50c
        :ARG1 (s50w / 资源
            :ARG1-of (s50x / 作为-01 :ARG2 (s50y / 庆祝-01 :aspect activity) :aspect state))
        :ARG2 (s50z / 行列
            :mod (s50aa / and :op1 (s50ab / 救助) :op2 (s50ac / 赈灾)))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 取消-01
    :ARG0 (s51b / sports-organization
        :name (s51bn / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部")
        :ARG1-of (s51c / identity-91
            :ARG2 (s51d / 队伍 :mod (s51e / 另) :quant 1 :mod (s51f / 决赛))
            :aspect state))
    :ARG1 (s51g / 活动
        :mod (s51h / 直播-01 :aspect activity)
        :ARG1-of (s51i / 举办-01
            :place (s51j / sports-facility :name (s51jn / name :op1 "酋长" :op2 "球场"))
            :aspect performance))
    :reason (s51k / 因素 :mod (s51l / 安全))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / 成为-01
    :ARG1 (s52b / sports-facility
        :name (s52bn / name :op1 "千禧" :op2 "球场")
        :ARG1-of (s52c / identity-91
            :ARG2 (s52d / 场地 :mod (s52e / 决赛)
                :possessor (s52f / game
                    :name (s52fn / name :op1 "欧洲" :op2 "冠军" :op3 "联赛" :op4 "决赛")
                    :temporal (s52g / date-entity :year 2017)))
            :aspect state))
    :ARG2 (s52h / 足球比赛
        :ord (s52i / ordinal-entity :value 1 :unit (s52j / 个))
        :ARG1-of (s52k / 封闭-01
            :ARG1 (s52l / 顶棚)
            :reason (s52m / and :op1 (s52n / 音乐会) :op2 (s52o / 橄榄球赛) :polarity -)
            :aspect performance))
    :reason (s52p / 事件 :mod (s52q / 此一))
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53a / 写道-01
    :ARG0 (s53b / individual-person :name (s53bn / name :op1 "亚莉安娜") :mod (s53c / 本人))
    :ARG1 (s53d / and
        :op1 (s53e / 碎-01 :ARG1 (s53f / 心) :quote s53a :aspect performance)
        :op2 (s53g / 觉得-01
            :ARG0 s53b
            :ARG1 (s53h / 抱歉-01 :ARG0 s53b :aspect state)
            :manner (s53i / 打从心底)
            :quote s53a
            :aspect state)
        :op3 (s53j / 不知-01
            :ARG1 (s53k / 说-01 :ARG1 (s53l / umr-unknown) :aspect process)
            :quote s53a
            :aspect state))
    :ARG2 (s53m / cultural-artifact :name (s53mn / name :op1 "推特"))
    :temporal (s53n / temporal-quantity :quant (s53o / 几) :unit (s53p / 小时)
        :temporal (s53q / 后 :op1 (s53r / 事发-01 :aspect performance)))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54b / 确定-01
        :ARG0 (s54c / 唱片公司)
        :ARG1 (s54e / 取消-01
            :ARG0 s54c
            :ARG1 (s54f / 危险尤物世界巡回欧洲场次演出)
            :aspect performance)
        :temporal (s54j / 其后)
        :aspect performance)
    :op2 (s54k / 让-02
        :ARG0 s54c
        :ARG1 (s54l / individual-person :name (s54ln / name :op1 "亚莉安娜"))
        :ARG2 (s54m / 返回-01
            :ARG1 s54l
            :ARG2 (s54n / 家
                :place (s54o / state
                    :name (s54on / name :op1 "佛罗里达" :op2 "州")
                    :part-of (s54p / country :name (s54pn / name :op1 "美国"))))
            :temporal (s54r / 先)
            :purpose (s54q / 休息-01 :ARG0 s54l :aspect activity)
            :aspect performance)
        :aspect performance))

# ::snt 55
# sentence level graph:
(s55a / 拍到-01
    :ARG0 (s55b / 媒体)
    :ARG2 (s55c / individual-person
        :name (s55cn / name :op1 "亚莉安娜")
        :ARG0-of (s55d / 抵-01
            :ARG1 (s55e / state :name (s55en / name :op1 "佛州"))
            :manner (s55f / 搭乘-01
                :ARG0 s55c
                :ARG1 (s55g / 飞机 :mod (s55h / 私人))
                :aspect performance)
            :temporal (s55i / 翌日 :temporal (s55j / 下午))
            :aspect performance))
    :ARG1 (s55k / and
        :op1 (s55l / have-mod-91
            :ARG1 (s55m / 神情 :possessor s55c)
            :ARG2 (s55n / 憔悴)
            :aspect state)
        :op2 (s55o / have-mod-91
            :ARG1 (s55p / 眼睛 :part-of s55c)
            :ARG2 (s55q / 浮肿)
            :aspect state))
    :aspect performance)

# ::snt 56
# sentence level graph:
(s56a / 发表-01
    :ARG0 (s56b / individual-person :name (s56bn / name :op1 "亚莉安娜"))
    :ARG1 (s56c / 声明-01
        :ARG0 s56b
        :ARG1 (s56d / 愿意-01
            :ARG0 s56b
            :ARG1 (s56e / and
                :op1 (s56f / 支付-01
                    :ARG0 s56b
                    :ARG1 (s56g / 用 :mod (s56q / 丧葬费)
                        :possessor (s56h / 粉丝 :quant (s56i / 所有)
                            :ARG0-of (s56j / 遇难-01 :aspect performance)))
                    :aspect process)
                :op2 (s56k / 举办-01
                    :ARG0 s56b
                    :ARG1 (s56l / 追思-01 :aspect performance)
                    :aspect process))
            :aspect state)
        :aspect performance)
    :temporal (s56m / temporal-quantity :quant 3 :unit (s56n / 天)
        :temporal (s56o / 后 :op1 (s56p / 事发-01 :aspect performance)))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57a / 宣布-01
    :ARG0 (s57b / 唱片公司)
    :ARG1 (s57c / 举行-01
        :ARG1 (s57d / and
            :op1 (s57e / 演唱会
                :place (s57f / 国家 :mod (s57g / 欧洲) :quant (s57h / 部分)))
            :op2 (s57i / 巡回-01
                :place (s57j / continent :name (s57jn / name :op1 "亚洲"))
                :aspect habitual))
        :manner (s57k / 照常)
        :aspect process)
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58a / 宣布-01
    :ARG0 (s58b / individual-person :name (s58bn / name :op1 "亚莉安娜"))
    :ARG1 (s58c / 重返-01
        :ARG0 s58b
        :ARG1 (s58d / 事故发生地
            :ARG1-of (s58e / identity-91
                :ARG2 (s58f / city
                    :name (s58fn / name :op1 "曼彻斯特")
                    :part-of (s58g / country :name (s58gn / name :op1 "英国")))
                :aspect state))
        :purpose (s58h / 举行-01
            :ARG0 s58b
            :ARG1 (s58i / show
                :name (s58in / name :op1 "One" :op2 "Love" :op3 "Manchester")
                :ARG1-of (s58j / identity-91
                    :ARG2 (s58k / 演唱会 :mod (s58l / 公益))
                    :aspect state))
            :aspect process)
        :aspect process)
    :temporal (s58m / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59b / 宣布-01
        :ARG0 (s59c / implicit-argument)
        :ARG1 (s59d / 举行-01
            :ARG1 (s59e / 演唱会 :mod (s59f / 公益))
            :temporal (s59g / date-entity :month 6 :day 4)
            :place (s59h / sports-facility
                :name (s59hn / name :op1 "老" :op2 "特拉福德板" :op3 "球场"))
            :aspect process)
        :temporal (s59i / date-entity :month 5 :day 30)
        :aspect performance)
    :op2 (s59j / 包括-01
        :ARG0 (s59k / 艺人
            :ARG0-of (s59l / 演出-01 :manner (s59m / 共同) :aspect performance))
        :ARG1 (s59n / and
            :op1 (s59p1 / individual-person :name (s59n1 / name :op1 "凯蒂" :op2 "·" :op3 "佩芮"))
            :op2 (s59p2 / individual-person :name (s59n2 / name :op1 "麦莉" :op2 "·" :op3 "希拉"))
            :op3 (s59p3 / social-group :name (s59n3 / name :op1 "酷玩" :op2 "乐团"))
            :op4 (s59p4 / individual-person :name (s59n4 / name :op1 "小" :op2 "贾斯汀"))
            :op5 (s59p5 / individual-person :name (s59n5 / name :op1 "亚瑟小子"))
            :op6 (s59p6 / individual-person :name (s59n6 / name :op1 "奈尔" :op2 "·" :op3 "霍兰"))
            :op7 (s59p7 / individual-person :name (s59n7 / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯"))
            :op8 (s59p8 / social-group :name (s59n8 / name :op1 "黑眼" :op2 "豆豆"))
            :op9 (s59p9 / social-group :name (s59n9 / name :op1 "接招" :op2 "合唱团")))
        :aspect state)
    :op3 (s59z / 超过-01
        :ARG0 (s59x / 资金 :ARG1-of (s59y / 募-01 :aspect performance))
        :ARG1 (s59w / monetary-quantity :quant 2500000 :unit (s59v / 美元))
        :aspect state))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60b / 表达-01
        :ARG0 (s60q / and
            :op1 (s60d / 领导人 :part (s60e / 国 :quant (s60f / 多)))
            :op2 (s60g / 政府 :part s60e))
        :ARG1 (s60h / 慰问-01 :aspect performance)
        :aspect performance)
    :op2 (s60i / 包括-01
        :ARG0 s60e
        :ARG1 (s60j / and
            :op1 (s60c1 / country :name (s60n1 / name :op1 "亚美尼亚"))
            :op2 (s60c2 / country :name (s60n2 / name :op1 "澳大利亚"))
            :op3 (s60c3 / country :name (s60n3 / name :op1 "亚塞拜然"))
            :op4 (s60c4 / country :name (s60n4 / name :op1 "比利时"))
            :op5 (s60c5 / country :name (s60n5 / name :op1 "加拿大"))
            :op6 (s60c6 / country :name (s60n6 / name :op1 "中国"))
            :op7 (s60c7 / country :name (s60n7 / name :op1 "法国"))
            :op8 (s60c8 / country :name (s60n8 / name :op1 "德国"))
            :op9 (s60c9 / country :name (s60n9 / name :op1 "希腊"))
            :op10 (s60c10 / country :name (s60n10 / name :op1 "匈牙利"))
            :op11 (s60c11 / country :name (s60n11 / name :op1 "印度"))
            :op12 (s60c12 / country :name (s60n12 / name :op1 "伊朗"))
            :op13 (s60c13 / country :name (s60n13 / name :op1 "以色列"))
            :op14 (s60c14 / country :name (s60n14 / name :op1 "日本"))
            :op15 (s60c15 / country :name (s60n15 / name :op1 "肯亚"))
            :op16 (s60c16 / country :name (s60n16 / name :op1 "马来西亚"))
            :op17 (s60c17 / country :name (s60n17 / name :op1 "荷兰"))
            :op18 (s60c18 / country :name (s60n18 / name :op1 "挪威"))
            :op19 (s60c19 / country :name (s60n19 / name :op1 "巴勒斯坦"))
            :op20 (s60c20 / country :name (s60n20 / name :op1 "菲律宾"))
            :op21 (s60c21 / country :name (s60n21 / name :op1 "俄罗斯"))
            :op22 (s60c22 / country :name (s60n22 / name :op1 "新加坡"))
            :op23 (s60c23 / country :name (s60n23 / name :op1 "西班牙"))
            :op24 (s60c24 / country :name (s60n24 / name :op1 "瑞典"))
            :op25 (s60c25 / country :name (s60n25 / name :op1 "美国")))
        :aspect state))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1a)
               (s1a :overlap s1i)
               (document-creation-time :before s2d)
               (s2d :overlap s2a)
               (s2a :overlap s2l)
               (s2a :before s2s)
               (s2a :before s2u)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :overlap s3l)
               (document-creation-time :before s4b)
               (s4b :overlap s4f)
               (s4f :overlap s4j)
               (s4f :overlap s4k)
               (s4k :overlap s4m)
               (document-creation-time :before s5b)
               (s5b :overlap s5h)
               (s5b :overlap s5f)
               (s5h :overlap s5i)
               (document-creation-time :before s6b)
               (s6b :overlap s6d)
               (s6b :overlap s6m)
               (s6d :overlap s6f)
               (s6d :overlap s6g)
               (s6m :overlap s6o)
               (s6o :before s6t)
               (document-creation-time :before s6w)
               (s6w :overlap s6t)
               (document-creation-time :before s7a)
               (s7a :before s7d)
               (s7a :before s7g)
               (s7d :overlap s7f)
               (s7g :overlap s7i)
               (document-creation-time :before s8a)
               (s8a :overlap s8c)
               (s8a :overlap s8e)
               (document-creation-time :before s9b)
               (s9b :after s9f)
               (s9b :overlap s9h)
               (s9h :overlap s9j)
               (s9h :overlap s9m)
               (s9m :overlap s9o)
               (s9b :overlap s9p)
               (s9p :overlap s9t)
               (document-creation-time :before s10a)
               (s10a :overlap s10i)
               (document-creation-time :before s11a)
               (s11a :before s11d)
               (s11a :overlap s11h)
               (s11a :overlap s11o)
               (s11o :overlap s11p)
               (document-creation-time :before s12d)
               (s12d :overlap s12b)
               (s12b :after s12j)
               (s12j :after s12l)
               (s12l :overlap s12o)
               (s12o :overlap s12s)
               (s12l :overlap s12v)
               (s12v :overlap s12x)
               (document-creation-time :before s13c)
               (s13c :overlap s13e)
               (s13c :overlap s13i)
               (s13i :overlap s13k)
               (s13i :overlap s13p)
               (s13k :overlap s13n)
               (document-creation-time :before s14b)
               (s14b :after s14e)
               (document-creation-time :before s15j)
               (s15j :overlap s15b)
               (s15b :overlap s15d)
               (s15b :after s15r)
               (s15r :overlap s15s)
               (s15b :before s15l)
               (s15l :overlap s15m)
               (s15l :overlap s15q)
               (document-creation-time :before s16e)
               (s16e :overlap s16b)
               (s16b :overlap s16f)
               (s16f :after s16i)
               (document-creation-time :before s17a)
               (s17e :after s17a)
               (document-creation-time :before s18b)
               (s18b :overlap s18g)
               (s18b :overlap s18l)
               (document-creation-time :before s18j)
               (s18j :after s18p)
               (document-creation-time :before s19b)
               (s19b :overlap s19k)
               (s19b :overlap s19f)
               (document-creation-time :before s20b)
               (s20b :overlap s20d)
               (s20b :after s20k)
               (s20k :after s20o)
               (s20o :overlap s20r)
               (s20o :before s20u)
               (document-creation-time :before s21a)
               (s21a :overlap s21g)
               (s21g :before s21i)
               (s21g :before s21o)
               (s21o :overlap s21r)
               (s21o :overlap s21s)
               (s21a :overlap s21d)
               (document-creation-time :before s22a)
               (s22a :overlap s22d)
               (s22d :overlap s22g)
               (s22g :before s22i)
               (s22d :overlap s22k)
               (s22q :after s22a)
               (s22q :overlap s22s)
               (s22s :overlap s22t)
               (s22t :before s22u)
               (document-creation-time :before s23a)
               (s23a :before s23i)
               (s23a :before s23l)
               (s23a :overlap s23c)
               (s23l :overlap s23n)
               (document-creation-time :before s24i)
               (s24i :overlap s24b)
               (document-creation-time :before s24m)
               (s24m :overlap s24j)
               (s24b :before s24h)
               (s24b :overlap s24f)
               (s24j :overlap s24l)
               (document-creation-time :before s25a)
               (s25a :overlap s25c)
               (s25a :overlap s25g)
               (s25a :overlap s25j)
               (document-creation-time :before s26a)
               (s26a :before s26g)
               (s26a :overlap s26j)
               (s26a :overlap s26q)
               (document-creation-time :before s27a)
               (s27a :overlap s27c)
               (s27a :overlap s27h)
               (s27a :before s27g)
               (document-creation-time :before s28b)
               (s28b :before s28e)
               (s28b :overlap s28g)
               (s28b :overlap s28h)
               (s28h :overlap s28l)
               (s28l :overlap s28n)
               (s28l :overlap s28s)
               (s28h :before s28j)
               (document-creation-time :before s29a)
               (s29a :overlap s29d)
               (document-creation-time :before s30a)
               (s30a :overlap s30g)
               (s30g :before s30h)
               (s30h :before s30y)
               (s30h :before s30o)
               (s30g :overlap s30ab)
               (s30ab :overlap s30ae)
               (s30ae :overlap s30ah)
               (s30ah :overlap s30ai)
               (s30a :overlap s30c)
               (s30ab :overlap s30ad)
               (s30ae :before s30am)
               (document-creation-time :before s31a)
               (s31a :overlap s31e)
               (s31e :overlap s31f)
               (document-creation-time :before s32b)
               (s32b :overlap s32c)
               (s32c :overlap s32i)
               (s32c :overlap s32l)
               (s32b :overlap s32q)
               (s32q :overlap s32r)
               (s32r :overlap s32t)
               (document-creation-time :before s33a)
               (s33a :overlap s33b)
               (s33a :before s33e)
               (s33a :before s33t)
               (s33a :before s33aj)
               (s33e :overlap s33j)
               (s33e :before s33l)
               (s33t :overlap s33x)
               (s33x :overlap s33y)
               (s33t :before s33ag)
               (s33aj :overlap s33ao)
               (s33ao :overlap s33aq)
               (document-creation-time :before s34g)
               (s34g :overlap s34b)
               (s34b :after s34j)
               (document-creation-time :before s35a)
               (s35a :before s35d)
               (document-creation-time :before s36a)
               (s36a :overlap s36k)
               (document-creation-time :before s37a)
               (s37h :after s37a)
               (document-creation-time :before s38b)
               (s38b :overlap s38g)
               (s38b :overlap s38h)
               (s38b :after s38i)
               (s38i :overlap s38l)
               (document-creation-time :before s39b)
               (s39b :overlap s39e)
               (s39b :after s39i)
               (s39i :after s39k)
               (s39k :overlap s39l)
               (document-creation-time :before s40b)
               (s40b :overlap s40d)
               (s40b :overlap s40g)
               (s40b :after s40j)
               (document-creation-time :before s41b)
               (s41b :overlap s41g)
               (s41g :overlap s41l)
               (s41l :overlap s41n)
               (document-creation-time :before s42a)
               (s42a :after s42c)
               (document-creation-time :before s43a)
               (s43a :after s43d)
               (s43d :overlap s43f)
               (document-creation-time :before s44a)
               (s44a :overlap s44e)
               (s44a :overlap s44c)
               (s44e :before s44h)
               (document-creation-time :before s45b)
               (s45h :after s45b)
               (s45b :overlap s45i)
               (s45i :overlap s45j)
               (s45j :after s45k)
               (s45b :overlap s45o)
               (s45o :overlap s45r)
               (s45r :overlap s45v)
               (s45v :overlap s45w)
               (s45w :overlap s45x)
               (s45o :after s45ad)
               (s45ad :overlap s45ae)
               (document-creation-time :before s46b)
               (s46b :after s46h)
               (s46b :overlap s46e)
               (s46b :overlap s46s)
               (s46h :overlap s46ae)
               (s46y :overlap s46ae)
               (s46y :overlap s46af)
               (s46af :overlap s46ag)
               (document-creation-time :before s46q)
               (s46q :overlap s46h)
               (document-creation-time :before s47b)
               (s47b :overlap s47e)
               (s47b :after s47i)
               (s47i :overlap s47j)
               (document-creation-time :before s47m)
               (s47m :overlap s47q)
               (s47q :overlap s47r)
               (s47m :before s47v)
               (s47m :overlap s47y)
               (s47y :overlap s47z)
               (s47y :overlap s47ad)
               (document-creation-time :before s48b)
               (s48b :before s48g)
               (s48b :overlap s48i)
               (s48i :overlap s48o)
               (s48i :overlap s48r)
               (s48r :overlap s48v)
               (document-creation-time :before s49b)
               (s49b :before s49h)
               (s49b :overlap s49k)
               (s49b :overlap s49d)
               (s49b :overlap s49q)
               (s49q :before s49ac)
               (s49q :before s49y)
               (s49y :overlap s49z)
               (s49ac :overlap s49ad)
               (s49q :overlap s49ag)
               (s49ag :overlap s49as)
               (s49as :overlap s49at)
               (s49ag :overlap s49ak)
               (s49ag :overlap s49aq)
               (document-creation-time :before s50k)
               (s50k :before s50b)
               (s50k :after s50t)
               (s50k :overlap s50m)
               (s50k :overlap s50v)
               (s50v :overlap s50y)
               (s50v :overlap s50x)
               (document-creation-time :before s51a)
               (s51a :overlap s51c)
               (s51a :overlap s51h)
               (s51a :overlap s51i)
               (document-creation-time :before s52a)
               (s52a :overlap s52c)
               (s52a :overlap s52k)
               (document-creation-time :before s52g)
               (s52g :overlap s52a)
               (document-creation-time :before s53a)
               (s53a :before s53r)
               (s53a :before s53e)
               (s53a :before s53g)
               (s53a :before s53j)
               (s53g :overlap s53h)
               (s53j :overlap s53k)
               (document-creation-time :before s54b)
               (s54b :overlap s54e)
               (s54e :overlap s54f)
               (s54b :overlap s54k)
               (s54k :overlap s54m)
               (s54m :overlap s54q)
               (document-creation-time :before s55a)
               (s55a :before s55d)
               (s55d :overlap s55f)
               (s55a :overlap s55l)
               (s55a :overlap s55o)
               (document-creation-time :before s56a)
               (s56a :overlap s56c)
               (s56c :overlap s56d)
               (s56d :overlap s56f)
               (s56d :overlap s56k)
               (s56k :overlap s56l)
               (s56f :before s56j)
               (s56p :after s56a)
               (document-creation-time :before s57a)
               (s57a :after s57c)
               (s57c :overlap s57i)
               (document-creation-time :before s58m)
               (s58m :overlap s58a)
               (s58a :after s58c)
               (s58c :overlap s58h)
               (s58c :overlap s58e)
               (s58h :overlap s58j)
               (document-creation-time :before s59i)
               (s59i :overlap s59b)
               (s59b :after s59d)
               (document-creation-time :before s59g)
               (s59g :overlap s59d)
               (s59b :overlap s59j)
               (s59j :overlap s59l)
               (document-creation-time :before s59z)
               (s59z :after s59y)
               (document-creation-time :before s60b)
               (s60b :overlap s60h)
               (s60b :overlap s60i))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1i)
            (author :full-affirmative s2a)
            (author :full-affirmative s2l)
            (author :full-affirmative s2s)
            (author :full-affirmative s2u)
            (author :full-affirmative s3a)
            (author :full-affirmative s3l)
            (author :full-affirmative s4b)
            (author :full-affirmative s4f)
            (author :full-affirmative s4j)
            (author :full-affirmative s4k)
            (author :full-affirmative s4m)
            (author :full-affirmative s5b)
            (author :full-affirmative s5f)
            (author :full-affirmative s5h)
            (author :full-affirmative s5i)
            (author :full-affirmative s6b)
            (author :full-affirmative s6d)
            (author :full-affirmative s6f)
            (author :full-affirmative s6g)
            (author :full-affirmative s6m)
            (author :full-affirmative s6o)
            (author :full-affirmative s6t)
            (author :full-affirmative s7a)
            (author :full-affirmative s7d)
            (author :full-affirmative s7f)
            (author :full-affirmative s7g)
            (author :full-affirmative s7i)
            (author :full-affirmative s8a)
            (author :full-affirmative s8c)
            (author :full-affirmative s8e)
            (author :full-affirmative s9b)
            (author :full-affirmative s9f)
            (author :full-affirmative s9h)
            (author :full-affirmative s9j)
            (author :full-affirmative s9m)
            (author :full-affirmative s9o)
            (author :full-affirmative s9p)
            (author :full-affirmative s9t)
            (author :full-negative s10a)
            (author :full-affirmative s10i)
            (author :full-affirmative s11a)
            (author :full-affirmative s11d)
            (author :full-affirmative s11h)
            (author :full-affirmative s11o)
            (author :full-affirmative s11p)
            (author :full-affirmative s12b)
            (author :full-affirmative s12j)
            (author :full-affirmative s12l)
            (author :full-affirmative s12o)
            (author :full-affirmative s12s)
            (author :full-affirmative s12v)
            (author :partial-affirmative s12x)
            (author :full-affirmative s12aa)
            (author :full-affirmative s13c)
            (author :full-affirmative s13e)
            (author :full-affirmative s13i)
            (author :full-negative s13k)
            (author :full-affirmative s13n)
            (author :full-negative s13p)
            (author :full-affirmative s14b)
            (author :full-affirmative s14e)
            (author :full-affirmative s15b)
            (author :full-affirmative s15d)
            (author :full-affirmative s15f)
            (author :full-affirmative s15l)
            (author :full-affirmative s15m)
            (author :full-affirmative s15q)
            (author :full-affirmative s15r)
            (author :full-affirmative s15s)
            (author :full-affirmative s16b)
            (author :full-affirmative s16f)
            (author :full-affirmative s16i)
            (author :full-affirmative s17a)
            (author :full-affirmative s17e)
            (author :full-affirmative s18b)
            (author :full-affirmative s18g)
            (author :full-affirmative s18j)
            (author :full-affirmative s18l)
            (author :full-affirmative s18o)
            (author :full-affirmative s18p)
            (author :full-affirmative s19b)
            (author :full-affirmative s19f)
            (author :full-affirmative s19k)
            (author :full-affirmative s20b)
            (author :full-affirmative s20d)
            (author :full-affirmative s20k)
            (author :full-affirmative s20o)
            (author :neutral-affirmative s20r)
            (author :full-affirmative s20u)
            (author :full-affirmative s21a)
            (author :full-affirmative s21d)
            (author :full-affirmative s21g)
            (author :full-affirmative s21i)
            (author :full-affirmative s21o)
            (author :full-affirmative s21r)
            (author :full-affirmative s21s)
            (author :full-affirmative s22a)
            (author :full-affirmative s22d)
            (author :full-affirmative s22g)
            (author :full-affirmative s22i)
            (author :full-affirmative s22k)
            (author :full-affirmative s22q)
            (author :full-affirmative s22s)
            (author :full-affirmative s22t)
            (author :neutral-affirmative s22u)
            (author :full-affirmative s23a)
            (author :full-affirmative s23c)
            (author :full-affirmative s23i)
            (author :full-affirmative s23l)
            (author :full-affirmative s23n)
            (author :full-affirmative s24b)
            (author :full-affirmative s24f)
            (author :full-affirmative s24h)
            (author :full-affirmative s24j)
            (author :full-affirmative s24l)
            (author :full-affirmative s25a)
            (author :neutral-affirmative s25c)
            (author :neutral-affirmative s25g)
            (author :neutral-affirmative s25j)
            (author :full-affirmative s26a)
            (author :full-affirmative s26g)
            (author :partial-affirmative s26j)
            (author :partial-affirmative s26q)
            (author :full-affirmative s27a)
            (author :full-affirmative s27c)
            (author :full-affirmative s27g)
            (author :full-affirmative s27h)
            (author :full-affirmative s28b)
            (author :full-affirmative s28e)
            (author :full-affirmative s28g)
            (author :full-affirmative s28h)
            (author :full-affirmative s28j)
            (author :full-affirmative s28l)
            (author :neutral-affirmative s28n)
            (author :neutral-affirmative s28s)
            (author :full-affirmative s29a)
            (author :full-affirmative s29d)
            (author :full-affirmative s30a)
            (author :full-affirmative s30c)
            (author :full-affirmative s30g)
            (author :full-affirmative s30h)
            (author :full-affirmative s30o)
            (author :full-affirmative s30y)
            (author :full-affirmative s30ab)
            (author :full-affirmative s30ad)
            (author :full-affirmative s30ae)
            (author :full-affirmative s30ah)
            (author :full-affirmative s30ai)
            (author :full-affirmative s30am)
            (author :full-affirmative s31a)
            (author :full-negative s31e)
            (author :full-negative s31f)
            (author :full-affirmative s32b)
            (author :full-affirmative s32c)
            (author :full-affirmative s32i)
            (author :full-affirmative s32l)
            (author :full-affirmative s32q)
            (author :full-affirmative s32r)
            (author :full-affirmative s32t)
            (author :full-affirmative s33a)
            (author :full-affirmative s33b)
            (author :full-affirmative s33e)
            (author :full-affirmative s33j)
            (author :full-affirmative s33l)
            (author :full-affirmative s33t)
            (author :full-affirmative s33x)
            (author :full-affirmative s33y)
            (author :full-affirmative s33ag)
            (author :full-affirmative s33aj)
            (author :full-affirmative s33ao)
            (author :neutral-negative s33aq)
            (author :full-affirmative s34b)
            (author :full-affirmative s34j)
            (author :full-affirmative s35a)
            (author :full-affirmative s35d)
            (author :full-affirmative s36a)
            (author :full-affirmative s36k)
            (author :full-affirmative s37a)
            (author :full-affirmative s37h)
            (author :full-affirmative s38b)
            (author :full-affirmative s38g)
            (author :full-affirmative s38h)
            (author :full-affirmative s38i)
            (author :full-affirmative s38l)
            (author :full-affirmative s39b)
            (author :full-affirmative s39e)
            (author :full-affirmative s39i)
            (author :full-affirmative s39k)
            (author :full-affirmative s39l)
            (author :full-affirmative s40b)
            (author :full-affirmative s40d)
            (author :full-affirmative s40g)
            (author :full-affirmative s40j)
            (author :full-affirmative s41b)
            (author :full-affirmative s41g)
            (author :full-affirmative s41l)
            (author :full-affirmative s41n)
            (author :full-affirmative s42a)
            (author :partial-affirmative s42c)
            (author :full-affirmative s43a)
            (author :full-affirmative s43d)
            (author :full-affirmative s43f)
            (author :full-affirmative s44a)
            (author :full-affirmative s44c)
            (author :full-affirmative s44e)
            (author :full-affirmative s44h)
            (author :full-affirmative s45b)
            (author :full-affirmative s45h)
            (author :full-affirmative s45i)
            (author :full-affirmative s45j)
            (author :full-affirmative s45k)
            (author :full-affirmative s45o)
            (author :full-affirmative s45r)
            (author :full-affirmative s45v)
            (author :full-affirmative s45w)
            (author :full-affirmative s45x)
            (author :full-affirmative s45ad)
            (author :full-affirmative s45ae)
            (author :full-affirmative s46b)
            (author :full-affirmative s46e)
            (author :full-affirmative s46h)
            (author :full-affirmative s46k)
            (author :full-affirmative s46s)
            (author :full-affirmative s46y)
            (author :full-affirmative s46ae)
            (author :full-affirmative s46af)
            (author :full-affirmative s46ag)
            (author :full-affirmative s47b)
            (author :full-negative s47e)
            (author :neutral-affirmative s47i)
            (author :neutral-affirmative s47j)
            (author :full-affirmative s47m)
            (author :full-affirmative s47q)
            (author :full-affirmative s47r)
            (author :full-affirmative s47v)
            (author :full-affirmative s47y)
            (author :full-negative s47z)
            (author :full-affirmative s47ad)
            (author :full-affirmative s48b)
            (author :full-affirmative s48g)
            (author :full-affirmative s48i)
            (author :full-affirmative s48o)
            (author :full-affirmative s48r)
            (author :full-affirmative s48v)
            (author :full-affirmative s49b)
            (author :full-affirmative s49d)
            (author :full-affirmative s49h)
            (author :full-affirmative s49k)
            (author :full-negative s49q)
            (author :full-affirmative s49y)
            (author :full-affirmative s49z)
            (author :full-affirmative s49ac)
            (author :full-affirmative s49ad)
            (author :full-affirmative s49ag)
            (author :full-affirmative s49ak)
            (author :full-affirmative s49aq)
            (author :full-affirmative s49as)
            (author :full-affirmative s49at)
            (author :full-affirmative s50b)
            (author :full-affirmative s50k)
            (author :full-affirmative s50m)
            (author :full-affirmative s50t)
            (author :full-affirmative s50v)
            (author :full-affirmative s50x)
            (author :full-affirmative s50y)
            (author :full-affirmative s51a)
            (author :full-affirmative s51c)
            (author :full-affirmative s51h)
            (author :full-affirmative s51i)
            (author :full-affirmative s52a)
            (author :full-affirmative s52c)
            (author :full-affirmative s52k)
            (author :full-affirmative s53a)
            (author :full-affirmative s53e)
            (author :full-affirmative s53g)
            (author :full-affirmative s53h)
            (author :full-affirmative s53j)
            (author :full-affirmative s53k)
            (author :full-affirmative s53r)
            (author :full-affirmative s54b)
            (author :full-affirmative s54e)
            (author :full-affirmative s54k)
            (author :full-affirmative s54m)
            (author :full-affirmative s54q)
            (author :full-affirmative s55a)
            (author :full-affirmative s55d)
            (author :full-affirmative s55f)
            (author :full-affirmative s55l)
            (author :full-affirmative s55o)
            (author :full-affirmative s56a)
            (author :full-affirmative s56c)
            (author :full-affirmative s56d)
            (author :full-affirmative s56f)
            (author :full-affirmative s56j)
            (author :full-affirmative s56k)
            (author :full-affirmative s56l)
            (author :full-affirmative s56p)
            (author :full-affirmative s57a)
            (author :partial-affirmative s57c)
            (author :partial-affirmative s57i)
            (author :full-affirmative s58a)
            (author :partial-affirmative s58c)
            (author :partial-affirmative s58h)
            (author :full-affirmative s58e)
            (author :full-affirmative s58j)
            (author :full-affirmative s59b)
            (author :partial-affirmative s59d)
            (author :full-affirmative s59j)
            (author :full-affirmative s59l)
            (author :full-affirmative s59y)
            (author :full-affirmative s59z)
            (author :full-affirmative s60b)
            (author :full-affirmative s60h)
            (author :full-affirmative s60i))
    :coref ((s2a :same-event s3a)
            (s3a :same-event s4j)
            (s4j :same-event s5e)
            (s5e :same-event s7f)
            (s7f :same-event s10e)
            (s10e :same-event s19m)
            (s19m :same-event s27h)
            (s27h :same-event s28g)
            (s28g :same-event s30y)
            (s30y :same-event s37h)
            (s37h :same-event s40f)
            (s40f :same-event s41d)
            (s41d :same-event s44i)
            (s44i :same-event s45h)
            (s45h :same-event s46ai)
            (s46ai :same-event s47w)
            (s47w :same-event s49i)
            (s49i :same-event s49aa)
            (s49aa :same-event s49aq)
            (s49aq :same-event s52p)
            (s52p :same-event s53r)
            (s53r :same-event s56p)
            (s5e :same-event s6c)
            (s5f :same-event s6d)
            (s1k :same-event s2k)
            (s2k :same-event s3s)
            (s3s :same-event s36l)
            (s36l :same-event s37f)
            (s37f :same-event s49m)
            (s1p :same-entity s3g)
            (s3g :same-entity s10b)
            (s10b :same-entity s49n)
            (s49n :same-entity s53b)
            (s53b :same-entity s54l)
            (s54l :same-entity s55c)
            (s55c :same-entity s56b)
            (s56b :same-entity s58b)
            (s1v :same-entity s3t)
            (s3t :same-entity s4i)
            (s4i :same-entity s28k)
            (s28k :same-entity s39g)
            (s12i :same-entity s19j)
            (s19j :same-entity s20i)
            (s20i :same-entity s36d)
            (s36d :same-entity s58f)
            (s8d :same-entity s11c)
            (s11c :same-entity s11e)
            (s11e :same-entity s12c)
            (s12c :same-entity s12q)
            (s12q :same-entity s13o)
            (s13o :same-entity s14c)
            (s14c :same-entity s15n)
            (s15n :same-entity s16c)
            (s16c :same-entity s18d)
            (s18d :same-entity s19g)
            (s19g :same-entity s20t)
            (s20t :same-entity s21p)
            (s21p :same-entity s22h)
            (s22h :same-entity s22v)
            (s22v :same-entity s23j)
            (s23j :same-entity s24g)
            (s24g :same-entity s25h)
            (s25h :same-entity s27f)
            (s27f :same-entity s28d)
            (s28d :same-entity s30k)
            (s30k :same-entity s30al)
            (s12r :same-entity s24k)
            (s24k :same-entity s25d)
            (s12y :same-entity s24e)
            (s12t :same-entity s13f)
            (s13f :same-entity s15c)
            (s5c :same-entity s7b)
            (s7b :same-entity s11b)
            (s11b :same-entity s20c)
            (s20c :same-entity s34c)
            (s34c :same-entity s38j)
            (s30b :same-entity s31b)
            (s41c :same-entity s42b)
            (s46j :same-entity s47c)
            (s47c :same-entity s48c)
            (s48j :same-entity s49e)
            (s54c :same-entity s57b)
            (s58k :same-event s59e)
            (s30h :same-event s31f)
            (s31f :same-event s33y)
            (s46p :same-event s48h))
)

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / 举行-01
    :ARG0 (s1p / individual-person
        :name (s1n / name :op1 "亚莉安娜" :op2 "·" :op3 "格兰德")
        :ARG1-of (s1i / identity-91
            :ARG2 (s1g / 歌手
                :place (s1c / country :name (s1cn / name :op1 "美国")))
            :aspect state))
    :ARG1 (s1y / 演唱会)
    :place (s1s / sports-facility
        :name (s1sn / name :op1 "曼彻斯特" :op2 "竞技场")
        :place (s1c2 / country :name (s1cn2 / name :op1 "英国")))
    :temporal (s1d / date-entity :year 2017 :month 5 :day 22)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / 发生爆炸-00
    :temporal (s2t / 临近-01
        :ARG0 (s2y / 演唱会)
        :ARG1 (s2w / 尾声)
        :aspect process)
    :temporal (s2d / date-entity
        :time (s2h / h22m33)
        :timezone (s2z / 时间 :mod (s2l / 当地)))
    :cause-of (s2e / and
        :op1 (s2b / 死亡-01 :ARG1 (s2p / 人 :quant 23) :aspect performance)
        :op2 (s2c / 伤-01 :ARG1 (s2q / 人 :quant 119) :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 发生爆炸-00
    :place (s3q / 区域 :mod (s3o / 体育场))
    :temporal (s3t / 临近-01
        :ARG0 (s3y / show
            :name (s3n / name :op1 "“" :op2 "危险" :op3 "女人" :op4 "”" :op5 "巡回" :op6 "演唱会")
            :possessor (s3p / individual-person :name (s3pn / name :op1 "格兰德")))
        :ARG1 (s3w / 尾声)
        :aspect process)
    :temporal (s3d / date-entity :day (s3v / 当晚) :time (s3h / h22m33))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4b / 达-01
        :ARG0 (s4c / 观众 :mod (s4d / 现场))
        :ARG1 21000
        :degree intensifier
        :aspect state)
    :op2 (s4e / 离开-01
        :ARG0 (s4f / 人士 :quant (s4g / 大批))
        :ARG1 (s4h / 体育场)
        :temporal (s4i / 事发-01 :aspect performance)
        :aspect activity)
    :op3 (s4j / 聚集-01
        :ARG0 s4f
        :place (s4k / 大堂)
        :purpose (s4l / 购买-01 :ARG0 s4f :ARG1 (s4m / 纪念品) :aspect process)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 宣布-01
        :ARG0 (s5c / 警察
            :place (s5d / local-region :name (s5e / name :op1 "大" :op2 "曼彻斯特")))
        :ARG1 (s5f / 事件)
        :ARG2 (s5g / 袭击 :mod (s5h / 恐怖))
        :aspect performance)
    :op2 (s5i / 认定-02
        :ARG0 s5c
        :ARG1 s5f
        :ARG2 (s5j / 攻击 :mod (s5k / 自杀))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6b / identity-91
        :ARG1 (s6c / 这)
        :ARG2 (s6d / 袭击
            :mod (s6e / 恐怖)
            :mod (s6aa / 死伤)
            :place (s6f / country :name (s6g / name :op1 "英国"))
            :ARG1-of (s6h / have-degree-91
                :ARG2 (s6i / 惨重)
                :ARG3 (s6j / 最)
                :range (s6k / 以来
                    :op1 (s6l / event :name (s6m / name :op1 "伦敦" :op2 "七七" :op3 "爆炸案")))))
        :aspect state)
    :op2 (s6n / identity-91
        :ARG1 s6c
        :ARG2 (s6o / 袭击
            :mod (s6p / 恐怖)
            :place (s6q / city :name (s6r / name :op1 "曼彻斯特"))
            :ord (s6s / ordinal-entity
                :value 1
                :unit (s6t / 起)
                :range (s6u / 以来
                    :op1 (s6v / 策动-01
                        :ARG0 (s6w / armed-organization
                            :name (s6x / name :op1 "临时派" :op2 "爱尔兰" :op3 "共和军"))
                        :ARG1 (s6y / 爆炸案)
                        :temporal (s6z / date-entity :year 1996)
                        :aspect performance))))
        :aspect state))

# ::snt 7
# sentence level graph:
(s7a / 声称-01
    :ARG0 (s7b / 警方)
    :ARG1 (s7c / and
        :op1 (s7d / 身亡-01
            :ARG0 (s7e / 人 :quant 23)
            :temporal (s7f / 爆炸-01 :aspect performance)
            :quote s7a
            :aspect performance)
        :op2 (s7g / 受伤-01
            :ARG0 (s7h / 人 :quant 59
                :ARG0-of (s7i / 包括-01 :ARG1 (s7j / 儿童) :aspect state))
            :quote s7a
            :aspect performance))
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / 包括-01
    :ARG0 (s8b / 者 :ARG0-of (s8c / 死-01 :aspect state))
    :ARG1 (s8d / 者 :ARG0-of (s8e / 袭击-01 :aspect performance))
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 派遣-01
        :ARG0 (s9c / organization :name (s9d / name :op1 "西北" :op2 "救护车" :op3 "服务"))
        :ARG1 (s9e / 救护车 :quant 60 :unit (s9f / 辆))
        :ARG2 (s9g / 赶往-01 :ARG0 s9e :ARG1 (s9h / 现场) :aspect performance)
        :aspect performance)
    :op2 (s9i / 护送-01
        :ARG0 s9c
        :ARG1 (s9j / 人 :quant 59)
        :ARG2 (s9k / 到-01
            :ARG0 s9j
            :ARG1 (s9l / 医院 :mod (s9m / 当地))
            :aspect performance)
        :aspect performance)
    :op3 (s9n / 救治-01
        :ARG0 s9c
        :ARG1 (s9o / 者 :ARG0-of (s9p / 轻伤-01 :aspect state))
        :place (s9q / 现场)
        :aspect performance)
    :op4 (s9r / identity-91
        :ARG1 (s9s / 人 :quant 12
            :ARG1-of (s9t / include-91
                :ARG2 (s9u / 者 :ARG0-of (s9v / 伤-01 :aspect state))))
        :ARG2 (s9w / 儿童
            :age (s9x / 以下
                :op1 (s9y / temporal-quantity :quant 16 :unit (s9z / 岁))))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10a / 受伤-01
    :ARG0 (s10b / individual-person
        :name (s10c / name :op1 "格兰德")
        :ARG1-of (s10d / identity-91 :ARG2 (s10e / 歌手) :aspect state))
    :place (s10f / 事件)
    :polarity -
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 认定-01
        :ARG0 (s11c / 警方)
        :ARG1 (s11d / identity-91
            :ARG1 (s11e / 者 :ARG0-of (s11f / 袭击-01 :aspect performance))
            :ARG2 (s11g / individual-person
                :name (s11h / name :op1 "萨尔曼" :op2 "·" :op3 "拉马丹" :op4 "·" :op5 "阿比迪")
                :age (s11i / temporal-quantity :quant 22 :unit (s11j / 岁))
                :ARG1-of (s11k / identity-91
                    :ARG2 (s11l / 移民
                        :mod (s11m / 籍 :mod (s11n / country :name (s11o / name :op1 "英国")))
                        :mod (s11p / 裔 :mod (s11q / world-region :name (s11r / name :op1 "中东"))))
                    :aspect state))
            :aspect state)
        :aspect performance)
    :op2 (s11s / 引起-01
        :ARG0 s11g
        :ARG1 (s11t / 注意-01
            :ARG0 (s11u / 部门 :mod (s11v / 情报))
            :aspect state)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 出生-01
        :ARG0 (s12c / individual-person
            :name (s12d / name :op1 "萨尔曼")
            :refer-person 3rd
            :refer-number singular)
        :place (s12e / 家庭
            :quant 1
            :mod (s12f / 穆斯林)
            :mod (s12g / country :name (s12h / name :op1 "利比亚"))
            :place (s12i / 南部
                :part-of (s12j / city :name (s12k / name :op1 "曼彻斯特"))))
        :temporal (s12l / date-entity :year 1994)
        :aspect performance)
    :op2 (s12m / 长大-01
        :ARG0 s12c
        :place (s12n / city-district :name (s12o / name :op1 "华里区"))
        :aspect performance)
    :op3 (s12p / 住-01
        :ARG0 s12c
        :place (s12q / city-district :name (s12r / name :op1 "法尔洛菲德"))
        :aspect activity)
    :op4 (s12s / 去-01
        :ARG0 (s12t / and :op1 s12c :op2 (s12u / 弟兄 :possessor s12c))
        :ARG1 (s12v / religious-organization
            :name (s12w / name :op1 "迪玆伯里" :op2 "清真寺"))
        :frequency (s12x / 常)
        :purpose (s12y / 礼拜-00 :ARG0 s12t :aspect habitual)
        :aspect habitual)
    :op5 (s12z / 指-02
        :ARG0 (s12a1 / 消息)
        :ARG1 (s12b1 / identity-91
            :ARG1 (s12c1 / 父亲
                :mod (s12d1 / 保安)
                :possessor (s12e1 / person :refer-person 3rd :refer-number plural))
            :ARG2 (s12f1 / 常客 :place s12v)
            :aspect state)
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / but-91
    :ARG2 (s13b / and
        :op1 (s13c / 否认-01
            :ARG0 (s13d / 者
                :ARG0-of (s13e / 礼拜-00 :aspect habitual)
                :part (s13f / 寺))
            :ARG1 (s13g / 说法 :mod (s13h / 这) :quant 1)
            :aspect performance)
        :op2 (s13i / 表示-01
            :ARG0 s13d
            :ARG1 (s13j / and
                :op1 (s13k / 知道-01
                    :ARG0 (s13l / person :refer-person 1st :refer-number plural)
                    :ARG1 (s13m / identity-91
                        :ARG1 (s13n / person :refer-person 3rd :refer-number singular)
                        :ARG2 (s13o / umr-unknown)
                        :aspect state)
                    :polarity -
                    :quote s13i
                    :aspect state)
                :op2 (s13p / 见-01
                    :ARG0 s13l
                    :ARG1 s13n
                    :polarity -
                    :quote s13i
                    :aspect performance))
            :aspect performance)))

# ::snt 14
# sentence level graph:
(s14a / consecutive
    :op1 (s14b / 加入-01
        :ARG0 (s14c / individual-person :name (s14d / name :op1 "阿比迪"))
        :ARG1 (s14e / 黑帮)
        :aspect performance)
    :op2 (s14f / 变成-01
        :ARG1 s14c
        :ARG2 (s14g / 分子 :mod (s14h / 激进))
        :temporal (s14i / 来 :op1 (s14j / 近年))
        :aspect performance))

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 布告-00
        :ARG0 (s15c / 清真寺)
        :ARG1 (s15d / 支持-01
            :ARG0 s15c
            :ARG1 (s15e / and
                :op1 (s15f / 反-01 :ARG1 (s15g / 恐) :aspect state)
                :op2 (s15h / 尊严 :mod (s15i / 生命)))
            :aspect state)
        :mod (s15j / 曾)
        :temporal (s15k / date-entity :year 2015)
        :aspect performance)
    :op2 (s15l / 震惊-01
        :ARG0 (s15m / 抱怨-01
            :ARG0 (s15n / individual-person :name (s15o / name :op1 "阿比迪"))
            :temporal (s15p / 当时)
            :aspect performance)
        :ARG1 (s15q / 人 :ARG0-of (s15r / 负责-01 :aspect state))
        :aspect performance)
    :op3 (s15s / 继续-01
        :ARG0 s15n
        :ARG1 (s15t / 展现-01
            :ARG0 s15n
            :ARG1 (s15u / 面目 :mod (s15v / 仇恨))
            :aspect process)
        :temporal (s15w / 后 :op1 s15b)
        :aspect activity))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 就读-01
        :ARG0 (s16c / individual-person :name (s16d / name :op1 "阿比迪"))
        :place (s16e / university :name (s16f / name :op1 "索尔福德" :op2 "大学"))
        :temporal (s16g / date-entity :year 2014)
        :aspect activity)
    :op2 (s16h / 学习-01
        :ARG0 s16c
        :ARG1 (s16i / 管理 :mod (s16j / 工商))
        :aspect activity)
    :op3 (s16k / 开除-01
        :ARG1 s16c
        :temporal (s16l / 后)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / 回到-01
    :ARG0 (s17b / 父母)
    :ARG1 (s17c / country :name (s17d / name :op1 "利比亚"))
    :temporal (s17e / 后
        :op1 (s17f / 下台-01
            :ARG0 (s17g / individual-person
                :name (s17h / name :op1 "穆阿迈尔" :op2 "·" :op3 "卡扎菲"))
            :aspect performance))
    :aspect performance)

# ::snt 18
# sentence level graph:
(s18a / and
    :op1 (s18b / 成为-01
        :ARG1 (s18c / 住处
            :possessor (s18d / individual-person :name (s18e / name :op1 "阿贝迪"))
            :place (s18f / city-district :name (s18g / name :op1 "法尔洛菲德")))
        :ARG2 (s18h / 重点
            :mod (s18i / 调查-01 :ARG0 (s18j / 警察) :aspect activity))
        :aspect performance)
    :op2 (s18k / consecutive
        :op1 (s18l / 破-02
            :ARG0 (s18m / 警察 :mod (s18n / 武装))
            :ARG1 (s18o / 门)
            :instrument (s18p / 炸药 :mod (s18q / 遥控-01 :aspect state))
            :aspect performance)
        :op2 (s18r / 进入-01
            :ARG0 s18m
            :ARG1 (s18s / 房屋)
            :aspect performance)))

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / 被捕-01
        :ARG0 (s19c / individual-person
            :name (s19d / name :op1 "伊斯梅尔")
            :age (s19e / temporal-quantity :quant 23 :unit (s19f / 岁))
            :ARG1-of (s19g / have-rel-role-92
                :ARG2 (s19h / individual-person :name (s19i / name :op1 "阿贝迪"))
                :ARG3 (s19j / 哥哥)
                :aspect state))
        :place (s19k / 南部
            :part-of (s19l / city :name (s19m / name :op1 "曼彻斯特")))
        :aspect performance)
    :op2 (s19n / 有-03
        :ARG0 (s19o / and :op1 s19c :op2 (s19p / 袭击案))
        :ARG1 (s19q / 关联)
        :aspect state))

# ::snt 20
# sentence level graph:
(s20a / and
    :op1 (s20b / 展开-01
        :ARG0 (s20c / 警方)
        :ARG1 (s20d / 行动-01
            :ARG0 s20c
            :place (s20e / 地点
                :quant 2
                :unit (s20f / 个)
                :mod (s20g / 另外)
                :place (s20h / 南部
                    :part-of (s20i / city :name (s20j / name :op1 "曼彻斯特"))))
            :aspect performance)
        :aspect performance)
    :op2 (s20k / 突袭-01
        :ARG0 s20c
        :ARG1 (s20l / 住址
            :quant 1
            :unit (s20m / 个)
            :place (s20n / city-district :name (s20o / name :op1 "华里区")))
        :aspect performance)
    :op3 (s20p / 逮捕-01
        :ARG0 s20c
        :ARG1 (s20q / 人士
            :quant 3
            :unit (s20r / 名)
            :ARG0-of (s20s / 支援-01
                :ARG1 (s20t / 网络
                    :possessor (s20u / 者 :ARG0-of (s20v / 袭击-01 :aspect performance)))
                :aspect state))
        :aspect performance))

# ::snt 21
# sentence level graph:
(s21a / 报-01
    :ARG0 (s21b / 人员
        :quant 1
        :unit (s21c / 位)
        :ARG0-of (s21d / 工作-01 :aspect habitual)
        :place (s21e / 社区 :mod (s21f / 穆斯林)))
    :ARG1 (s21g / 称-02
        :ARG1 (s21h / and
            :op1 (s21i / 警告-01
                :ARG0 s21b
                :ARG2 (s21j / 英国人)
                :mod (s21k / 曾)
                :temporal (s21l / 前
                    :op1 (s21m / temporal-quantity :quant 5 :unit (s21n / 年)))
                :quote s21g
                :aspect performance)
            :op2 (s21o / 发表-01
                :ARG0 (s21p / individual-person :name (s21q / name :op1 "萨尔曼"))
                :ARG1 (s21r / 言论
                    :topic (s21s / 声援-01
                        :ARG1 (s21t / 分子 :mod (s21u / 恐怖))
                        :aspect process))
                :mod (s21v / 曾)
                :quote s21g
                :aspect performance))
        :aspect performance)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22a / 试图-01
    :ARG0 (s22b / 机关 :mod (s22c / 情报))
    :temporal (s22o / 后
        :op1 (s22p / 浮现-01
            :ARG0 (s22q / 情报
                :ARG1-of (s22r / identity-91
                    :ARG2 (s22s / 声称-01
                        :ARG2 (s22t / 回-01
                            :ARG0 (s22g / 者 :ARG0-of (s22h / 袭击-01 :aspect performance))
                            :ARG1 (s22u / country :name (s22v / name :op1 "叙利亚"))
                            :temporal (s22w / 最近)
                            :aspect performance)
                        :aspect state)
                    :aspect state))
            :aspect performance))
    :ARG1 (s22d / 确定-01
        :ARG0 s22b
        :ARG1 (s22e / umr-choice
            :op1 (s22f / 行事-01 :ARG0 s22g :manner (s22i / 单独) :aspect activity)
            :op2 (s22j / have-org-role-92
                :ARG1 s22g
                :ARG2 (s22k / 网络 :mod (s22l / 主义 :mod (s22m / 恐怖)))
                :ARG3 (s22n / 成员)
                :aspect state))
        :aspect process)
    :aspect endeavor)

# ::snt 23
# sentence level graph:
(s23a / 告诉-01
    :ARG0 (s23b / individual-person
        :name (s23c / name :op1 "热拉德" :op2 "·" :op3 "科隆博")
        :ARG1-of (s23d / have-org-role-92
            :ARG2 (s23e / government-organization
                :name (s23f / name :op1 "法国" :op2 "内政" :op3 "部"))
            :ARG3 (s23g / 部长)
            :aspect state))
    :ARG2 (s23h / 电视台
        :place (s23i / country :name (s23j / name :op1 "法国")))
    :ARG1 (s23k / and
        :op1 (s23l / 回来-01
            :ARG0 (s23m / individual-person :name (s23n / name :op1 "萨尔曼"))
            :source (s23o / country :name (s23p / name :op1 "叙利亚"))
            :quote s23a
            :aspect performance)
        :op2 (s23q / 联系-02
            :ARG0 s23m
            :ARG1 (s23r / armed-organization :name (s23s / name :op1 "伊斯兰国"))
            :ARG1-of (s23u / 证实-01 :aspect performance)
            :quote s23a
            :aspect state))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 逮捕-01
        :ARG0 (s24c / 当局
            :place (s24d / country :name (s24e / name :op1 "叙利亚")))
        :ARG1 (s24f / 父亲
            :ARG3-of (s24g / have-rel-role-92
                :ARG2 (s24h / 者 :ARG0-of (s24i / 袭击-01 :aspect performance))
                :aspect state))
        :temporal (s24j / date-entity :month 5 :day 23)
        :aspect performance)
    :op2 (s24k / 逮捕-01
        :ARG0 s24c
        :ARG1 (s24l / 弟弟 :possessor s24h)
        :temporal (s24m / date-entity :month 5 :day 24)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25a / 怀疑-01
    :ARG1 (s25b / and
        :op1 (s25c / 策划-01
            :ARG0 (s25d / 弟弟)
            :ARG1 (s25e / 袭击-01 :aspect performance)
            :place (s25f / country :name (s25g / name :op1 "叙利亚"))
            :aspect activity)
        :op2 (s25h / 接触-01
            :ARG0 s25d
            :ARG1 (s25i / individual-person :name (s25j / name :op1 "萨尔曼"))
            :frequency (s25k / 频繁)
            :aspect activity)
        :op3 (s25l / 熟知-01
            :ARG0 s25d
            :ARG1 (s25m / 计划-01
                :ARG1 (s25n / 爆炸案
                    :place (s25o / sports-facility
                        :name (s25p / name :op1 "曼彻斯特" :op2 "竞技场")))
                :aspect process)
            :aspect state))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26a / 显示-01
    :ARG0 (s26b / 图片
        :topic (s26c / 残片
            :part-of (s26d / 装置 :mod (s26e / 简易) :mod (s26f / 爆炸)))
        :ARG1-of (s26g / 发表-01
            :ARG0 (s26h / newspaper
                :name (s26i / name :op1 "《" :op2 "纽约时报" :op3 "》"))
            :aspect performance))
    :ARG1 (s26j / and
        :op1 (s26k / 藏于-01
            :ARG1 (s26l / 炸药 :part-of (s26m / 炸弹))
            :place (s26n / 容器 :material (s26o / 金属) :mod (s26p / 轻量级))
            :aspect state)
        :op2 (s26q / 藏-01
            :ARG1 s26l
            :place (s26r / or
                :op1 (s26s / 夹克衫 :mod (s26t / 黑色))
                :op2 (s26u / 背包 :mod (s26v / 蓝色)))
            :aspect state))
    :aspect state)

# ::snt 27
# sentence level graph:
(s27a / have-place-91
    :ARG1 (s27b / 者
        :quant (s27c / 大多数)
        :ARG1-of (s27d / 受害-01 :aspect state))
    :ARG2 (s27e / 周围
        :op1 (s27f / 者 :ARG0-of (s27g / 袭击-01 :aspect performance)))
    :temporal (s27h / 事发-01 :aspect performance)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 掀翻-00
        :ARG1 (s28c / 身躯
            :part (s28d / 者 :ARG0-of (s28e / 袭击-01 :aspect performance)))
        :cause (s28f / 冲击力 :mod (s28g / 爆炸-01 :aspect performance))
        :aspect performance)
    :op2 (s28h / 穿透-00
        :ARG0 s28c
        :ARG1 (s28i / 门 :mod (s28j / 进入-01 :ARG1 (s28k / 竞技场) :aspect performance))
        :aspect performance)
    :op3 (s28l / 暗示-01
        :ARG1 (s28m / and
            :op1 (s28n / 藏于-01
                :ARG1 (s28o / 装置 :mod (s28p / 爆炸))
                :place (s28q / 背包)
                :aspect state)
            :op2 (s28r / 推向-01
                :ARG0 s28o
                :ARG1 s28d
                :ARG2 (s28s / 前)
                :temporal s28g
                :aspect performance))
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / 发现-01
    :ARG1 (s29b / 装置
        :mod (s29c / 小型)
        :ARG0-of (s29d / 疑似-01
            :ARG1 (s29e / 引爆器 :mod (s29f / 手动))
            :aspect state))
    :aspect performance)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / 表示-01
        :ARG0 (s30c / individual-person
            :name (s30d / name :op1 "安珀" :op2 "·" :op3 "路德")
            :ARG1-of (s30e / have-org-role-92
                :ARG3 (s30f / 大臣 :mod (s30g / 内政))
                :aspect state))
        :ARG1 (s30h / 愤怒-01
            :ARG0 s30c
            :cause (s30i / 泄露-01
                :ARG1 (s30j / and
                    :op1 (s30k / 名字
                        :possessor (s30l / individual-person
                            :name (s30m / name :op1 "阿贝迪")))
                    :op2 (s30n / 信息
                        :mod (s30o / 其他)
                        :mod (s30p / 绝密)
                        :ARG1-of (s30q / 交给-01
                            :ARG2 (s30r / 部门
                                :mod (s30s / 情报)
                                :place (s30t / and
                                    :op1 (s30u / country :name (s30v / name :op1 "美国"))
                                    :op2 (s30w / country :name (s30x / name :op1 "法国"))))
                            :aspect performance)))
                :place (s30y / 媒体 :mod (s30z / 新闻))
                :temporal (s30a1 / 内
                    :op1 (s30b1 / temporal-quantity
                        :quant (s30c1 / 数)
                        :unit (s30d1 / 小时)
                        :temporal (s30e1 / 后 :op1 (s30f1 / 案发-01 :aspect performance))))
                :aspect performance)
            :quote s30b
            :aspect state)
        :aspect performance)
    :op2 (s30g1 / 妨碍-01
        :ARG0 s30i
        :ARG1 (s30h1 / 工作 :mod (s30i1 / 调查-01 :aspect activity))
        :aspect performance)
    :op3 (s30j1 / 需要-02
        :ARG0 (s30k1 / 人员 :ARG0-of (s30l1 / 调查-01 :aspect activity))
        :ARG2 (s30m1 / 避免-01
            :ARG0 s30k1
            :ARG1 (s30n1 / 引起-01
                :ARG1 (s30o1 / 警觉
                    :possessor (s30p1 / 共犯
                        :possessor (s30q1 / 者 :ARG0-of (s30r1 / 袭击-01 :aspect performance))))
                :aspect process)
            :aspect process)
        :aspect state))

# ::snt 31
# sentence level graph:
(s31a / 要求-02
    :ARG0 (s31b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s31c / 方 :mod (s31d / country :name (s31e / name :op1 "美")))
    :ARG2 (s31f / 继续-01
        :ARG0 s31c
        :ARG1 (s31g / 泄露-01 :ARG0 s31c :ARG1 (s31h / 信息) :aspect process)
        :polarity -
        :aspect endeavor)
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 认为-02
        :ARG1 (s32c / 不利-01
            :ARG0 (s32d / 行为
                :mod (s32e / 背叛)
                :mod (s32f / 这种)
                :possessor (s32g / 官员
                    :mod (s32h / 我行我素)
                    :ARG1-of (s32i / have-org-role-91
                        :ARG2 (s32j / 机构 :mod (s32k / 情报))
                        :aspect state)))
            :ARG1 (s32l / 取得-01
                :ARG0 (s32m / 行动 :mod (s32n / 国际) :mod (s32o / 调查-01 :aspect activity))
                :ARG1 (s32p / 成功)
                :aspect performance)
            :degree intensifier
            :aspect state)
        :aspect state)
    :op2 (s32q / 表明-01
        :ARG1 (s32r / 扩大-01
            :ARG1 (s32s / 漏洞
                :topic (s32t / 安全-01
                    :ARG0 (s32u / 行动
                        :mod (s32v / and
                            :op1 (s32w / country :name (s32x / name :op1 "美国"))
                            :op2 (s32y / country :name (s32z / name :op1 "法国"))))
                    :aspect state))
            :manner (s32a1 / 不断)
            :aspect activity)
        :aspect state))

# ::snt 33
# sentence level graph:
(s33a / 称-02
    :ARG0 (s33b / 报道-01
        :ARG0 (s33c / company :name (s33d / name :op1 "BBC"))
        :aspect performance)
    :ARG1 (s33e / and
        :op1 (s33f / 表示-01
            :ARG0 (s33g / and
                :op1 (s33h / government-organization
                    :name (s33i / name :op1 "政府")
                    :mod (s33j / country :name (s33k / name :op1 "英国")))
                :op2 (s33l / 警察 :mod s33j))
            :ARG1 (s33m / 愤怒-01
                :ARG0 s33g
                :temporal (s33n / 后
                    :op1 (s33o / 展示-01
                        :ARG0 (s33p / 报纸
                            :mod (s33q / country :name (s33r / name :op1 "美国")))
                        :ARG1 (s33s / 照片
                            :topic (s33t / 现场
                                :part-of (s33u / 爆炸案
                                    :place (s33v / city :name (s33w / name :op1 "曼彻斯特")))))
                        :manner (s33x / 明显)
                        :aspect performance))
                :aspect state)
            :quote s33a
            :aspect performance)
        :op2 (s33y / 表示-01
            :ARG0 (s33z / 主任
                :ARG3-of (s33a1 / have-org-role-92
                    :ARG2 (s33b1 / 警察 :mod (s33c1 / 反-01 :ARG1 (s33d1 / 恐) :aspect state))
                    :aspect state))
            :ARG1 (s33e1 / 摧毁-01
                :ARG0 (s33f1 / 泄露-01 :aspect performance)
                :ARG1 (s33g1 / and
                    :op1 (s33h1 / 行动 :mod (s33i1 / 调查-01 :aspect activity) :possessor s33g)
                    :op2 (s33j1 / 自信
                        :possessor (s33k1 / and
                            :op1 (s33l1 / 者 :ARG1-of (s33m1 / 受害-01 :aspect state))
                            :op2 (s33n1 / 目击者))))
                :manner (s33o1 / 无形中)
                :aspect performance)
            :quote s33a
            :aspect performance)
        :op3 (s33p1 / 补充-01
            :ARG0 (s33q1 / 人士
                :mod (s33r1 / 消息)
                :part (s33s1 / government-organization :name (s33t1 / name :op1 "白厅")))
            :ARG1 (s33u1 / and
                :op1 (s33v1 / 愤怒-01
                    :ARG0 (s33w1 / person :refer-person 1st :refer-number plural)
                    :degree intensifier
                    :aspect state)
                :op2 (s33x1 / 接受-01
                    :ARG1 (s33y1 / 行为 :mod (s33z1 / 这种))
                    :polarity -
                    :aspect process))
            :quote s33a
            :aspect performance))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 发现-01
        :ARG0 (s34c / 警方)
        :ARG1 (s34d / 物品 :mod (s34e / 可疑))
        :place (s34f / park :name (s34g / name :op1 "座堂" :op2 "花园"))
        :temporal (s34l / date-entity :day (s34m / 第二天) :time (s34n / h13m32))
        :aspect performance)
    :op2 (s34h / 出动-01
        :ARG0 s34c
        :ARG1 (s34i / 小组 :topic (s34j / 控制-01 :ARG1 (s34k / 爆炸) :aspect process))
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / 确认-02
    :ARG1 (s35b / 物品)
    :ARG2 (s35c / 衣物
        :ARG1-of (s35d / 遗留-01 :place (s35e / 现场) :aspect performance))
    :temporal (s35f / 后来)
    :aspect performance)

# ::snt 36
# sentence level graph:
(s36a / 提供-01
    :ARG0 (s36b / and
        :op1 (s36c / 居民
            :place (s36d / city :name (s36e / name :op1 "曼彻斯特")))
        :op2 (s36f / 公司 :mod (s36g / 出租车)))
    :ARG1 (s36h / and
        :op1 (s36i / 交通 :mod (s36j / 免费))
        :op2 (s36k / 住宿 :mod s36j))
    :ARG2 (s36l / 民众
        :ARG1-of (s36m / 滞留-01 :place (s36n / 演唱会) :aspect state))
    :medium (s36o / cultural-artifact :name (s36p / name :op1 "Twitter"))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 走散-00
    :ARG0 (s37b / and
        :op1 (s37c / 父母 :quant (s37d / 许多))
        :op2 (s37e / 孩子 :quant s37d))
    :place (s37f / 演唱会)
    :temporal (s37g / 后 :op1 (s37h / 事发-01 :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / and
    :op1 (s38b / 提供-01
        :ARG0 (s38c / 酒店 :quant 1 :unit (s38d / 家) :mod (s38e / 附近))
        :ARG1 (s38f / 庇护-01 :aspect state)
        :ARG2 (s38g / 儿童 :ARG1-of (s38h / 走失-00 :aspect performance))
        :aspect performance)
    :op2 (s38i / 带到-01
        :ARG0 (s38j / 警方)
        :ARG1 (s38k / 父母)
        :ARG2 s38c
        :purpose (s38l / 认领-00 :ARG0 s38k :ARG1 (s38m / 小孩) :aspect process)
        :aspect performance))

# ::snt 39
# sentence level graph:
(s39a / and
    :op1 (s39b / 暂停-01
        :ARG0 (s39c / station
            :name (s39d / name :op1 "曼彻斯特维多利亚站")
            :quant (s39e / 部分)
            :ARG0-of (s39f / 地处-01
                :ARG1 (s39g / 下方 :part-of (s39h / 竞技场))
                :aspect state))
        :ARG1 (s39i / 服务)
        :aspect performance)
    :op2 (s39j / 疏散-01 :ARG1 (s39k / 乘客) :aspect performance)
    :op3 (s39l / 继续-01
        :ARG0 s39c
        :ARG1 (s39m / 关闭-01 :ARG1 s39c :aspect state)
        :temporal (s39n / 第二天)
        :aspect activity))

# ::snt 40
# sentence level graph:
(s40a / and
    :op1 (s40b / 称-01
        :ARG0 (s40c / individual-person
            :name (s40d / name :op1 "特雷莎" :op2 "·" :op3 "梅")
            :ARG1-of (s40e / have-org-role-91 :ARG3 (s40f / 首相) :aspect state))
        :ARG1 (s40g / 事件)
        :ARG2 (s40h / 袭击-01
            :mod (s40i / 恐怖)
            :mod (s40j / 骇人听闻)
            :quote s40b
            :aspect performance)
        :aspect state)
    :op2 (s40k / 主持-01
        :ARG0 s40c
        :ARG1 (s40l / government-organization
            :name (s40m / name :op1 "民事" :op2 "紧急" :op3 "情况" :op4 "委员会"))
        :temporal (s40n / 第二天 :temporal (s40o / 早上))
        :aspect performance))

# ::snt 41
# sentence level graph:
(s41a / and
    :op1 (s41b / 称-01
        :ARG0 (s41c / individual-person
            :name (s41d / name :op1 "安迪" :op2 "·" :op3 "伯纳姆"))
        :ARG1 (s41e / 事件)
        :ARG2 (s41f / 行为 :mod (s41g / 邪恶))
        :aspect state)
    :op2 (s41h / 致敬-01
        :ARG0 s41c
        :ARG1 (s41i / and
            :op1 (s41j / 居民 :mod (s41k / 当地))
            :op2 (s41l / 企业 :mod s41k)
            :ARG0-of (s41m / 帮助-01
                :ARG1 (s41n / 者 :ARG1-of (s41o / 受害-01 :aspect state))
                :aspect performance))
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42a / 宣布-01
    :ARG0 (s42b / person :refer-person 3rd :refer-number singular)
    :ARG1 (s42c / 举行-01
        :ARG1 (s42d / 仪式 :mod (s42e / 守夜))
        :place (s42f / location :name (s42g / name :op1 "阿尔伯特" :op2 "广场"))
        :temporal (s42h / 第二天 :temporal (s42i / 晚上))
        :aspect process)
    :temporal (s42j / 后来)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43a / 宣布-01
    :ARG0 (s43b / 党派 :mod (s43c / 各大))
    :ARG1 (s43d / 暂停-01
        :ARG0 s43b
        :ARG1 (s43e / 活动
            :mod (s43f / 竞选)
            :topic (s43g / 大选
                :place (s43h / country :name (s43i / name :op1 "英国"))
                :temporal (s43j / date-entity :year 2017)))
        :aspect process)
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 表达-01
    :ARG0 (s44b / individual-person
        :name (s44c / name :op1 "伊丽莎白" :op2 "二世")
        :ARG1-of (s44d / have-org-role-91 :ARG3 (s44e / 女王) :aspect state))
    :ARG1 (s44f / 同情-01
        :ARG0 s44b
        :manner (s44g / 深切 :degree intensifier)
        :aspect state)
    :affectee (s44h / 人们
        :ARG1-of (s44i / 影响-01
            :ARG0 (s44j / 事件 :mod (s44k / 可怕) :mod (s44l / 这起))
            :aspect performance))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / and
    :op1 (s45b / 发表-01
        :ARG0 (s45c / 作家 :mod (s45d / 专栏 :mod (s45e / 政治)))
        :ARG1 (s45f / 推特)
        :temporal (s45g / 后 :op1 (s45h / 事发-01 :aspect performance))
        :aspect performance)
    :op2 (s45i / 称-02
        :ARG0 s45c
        :ARG1 (s45j / 需要-02
            :ARG2 (s45k / 寻找-01
                :ARG1 (s45l / 方案 :mod (s45m / 最终) :mod (s45n / 解决))
                :aspect process)
            :aspect state)
        :aspect performance)
    :op3 (s45o / 认为-02
        :ARG0 (s45p / 人 :quant (s45q / 部分))
        :ARG1 (s45r / exist-91
            :ARG1 s45f
            :ARG2 (s45u / 嫌疑
                :topic (s45v / 煽动-01
                    :ARG0 s45f
                    :ARG1 (s45w / 发动-01
                        :ARG1 (s45x / 清洗 :mod (s45y / 种族))
                        :affectee (s45z / 群体
                            :mod (s45a1 / 穆斯林)
                            :mod (s45b1 / country :name (s45c1 / name :op1 "英国")))
                        :aspect process)
                    :aspect process))
            :aspect state)
        :aspect state)
    :op4 (s45d1 / 惹来-01
        :ARG0 s45f
        :ARG1 (s45e1 / 非议-01 :ARG1 s45f :aspect performance)
        :aspect performance))

# ::snt 46
# sentence level graph:
(s46a / and
    :op1 (s46b / 举办-01
        :ARG0 (s46c / sports-organization
            :name (s46d / name :op1 "欧洲" :op2 "足球" :op3 "协会"))
        :ARG1 (s46e / 默哀-01 :aspect performance)
        :reason (s46f / thing :refer-person 3rd :refer-number singular)
        :temporal (s46g / 前
            :op1 (s46h / game
                :name (s46i / name :op1 "欧霸杯" :op2 "决赛")
                :temporal (s46j / date-entity :year 2017)
                :place (s46k / country :name (s46l / name :op1 "瑞典"))
                :possessor (s46m / and
                    :op1 (s46n / sports-organization
                        :name (s46o / name :op1 "曼彻斯特联" :op2 "足球" :op3 "俱乐部")
                        :ARG1-of (s46p / identity-91
                            :ARG2 (s46q / 球会 :mod (s46r / 当地))
                            :aspect state))
                    :op2 (s46s / sports-organization
                        :name (s46t / name :op1 "阿贾克斯")
                        :place (s46u / country :name (s46v / name :op1 "荷兰"))))))
        :aspect performance)
    :op2 (s46w / 加强-01
        :ARG0 s46c
        :ARG1 (s46x / 措施 :mod (s46y / 防护 :mod (s46z / 安全)))
        :place (s46a1 / 周边 :part-of (s46b1 / 球场))
        :aspect performance)
    :op3 (s46c1 / 系上-01
        :ARG0 (s46d1 / 球员 :part (s46e1 / 队 :quant 2))
        :ARG1 (s46f1 / 丝带 :mod (s46g1 / 黑))
        :manner (s46h1 / 不约而同)
        :temporal (s46i1 / 比赛-01 :aspect activity)
        :aspect performance)
    :op4 (s46j1 / 表达-01
        :ARG0 s46d1
        :ARG1 (s46k1 / 哀悼-01
            :ARG0 s46d1
            :ARG1 (s46l1 / 者
                :ARG0-of (s46m1 / 罹难-01
                    :place (s46n1 / 事件 :mod (s46o1 / 此))
                    :aspect performance))
            :aspect state)
        :aspect performance))

# ::snt 47
# sentence level graph:
(s47a / and
    :op1 (s47b / 声明-01
        :ARG0 (s47c / sports-organization :name (s47d / name :op1 "曼联"))
        :manner (s47e / 对外)
        :ARG1 (s47f / have-condition-91
            :ARG1 (s47g / 举办-01
                :ARG0 s47c
                :ARG1 (s47h / 仪式 :mod (s47i / 游行) :mod (s47j / 庆祝-01 :aspect process))
                :polarity -
                :aspect process)
            :ARG2 (s47k / 夺冠-01
                :ARG0 s47c
                :manner (s47l / 顺利)
                :aspect process)
            :aspect state)
        :temporal (s47m / 之前 :op1 (s47n / thing))
        :aspect performance)
    :op2 (s47o / 决议-01
        :ARG0 (s47p / 乐团
            :mod (s47q / 当地)
            :place (s47r / country :name (s47s / name :op1 "瑞典")))
        :ARG1 (s47t / 取消-01
            :ARG0 s47p
            :ARG1 (s47u / 出席-01
                :ARG0 s47p
                :ARG1 (s47v / 演出-01 :mod (s47w / 开幕) :aspect performance)
                :aspect performance)
            :aspect process)
        :temporal (s47x / 后
            :op1 (s47y / 获知-01
                :ARG0 s47p
                :ARG1 (s47z / 事件 :mod (s47a1 / 爆炸))
                :aspect performance))
        :aspect performance)
    :op3 (s47b1 / 表示-01
        :ARG0 s47p
        :medium (s47c1 / 声明-01 :aspect performance)
        :ARG1 (s47d1 / identity-91
            :ARG1 (s47e1 / 这)
            :ARG2 (s47f1 / 时机 :possessor (s47g1 / 演出-01 :aspect performance))
            :polarity -
            :aspect state)
        :aspect performance))

# ::snt 48
# sentence level graph:
(s48a / and
    :op1 (s48b / 献给-01
        :ARG0 (s48c / sports-organization
            :name (s48d / name :op1 "曼联")
            :ARG1-of (s48e / identity-91 :ARG2 (s48f / 球会) :aspect state))
        :ARG1 (s48g / 奖杯)
        :ARG2 (s48h / city :name (s48i / name :op1 "曼彻斯特市"))
        :temporal (s48j / 后
            :op1 (s48k / 夺冠-01
                :ARG0 s48c
                :place (s48l / game :name (s48m / name :op1 "欧霸杯"))
                :aspect performance))
        :aspect performance)
    :op2 (s48n / 捐出-01
        :ARG0 (s48o / sports-organization
            :name (s48p / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部")
            :ARG1-of (s48q / identity-91
                :ARG2 (s48r / 劲旅 :mod (s48s / 同城))
                :aspect state))
        :ARG1 (s48t / monetary-quantity
            :quant 1000000
            :unit (s48u / 英镑)
            :ARG1-of (s48v / 作为-01 :ARG2 (s48w / 基金 :mod (s48x / 救助)) :aspect state))
        :companion s48c
        :manner (s48y / 联手)
        :aspect performance)
    :op3 (s48z / 成为-01
        :ARG1 (s48a1 / and
            :op1 (s48b1 / 关键字
                :possessor s48o
                :ARG1-of (s48c1 / identity-91
                    :ARG2 (s48d1 / acityunited
                        :ARG1-of (s48e1 / identity-91 :ARG2 (s48f1 / 团结之城) :aspect state))
                    :aspect state))
            :op2 (s48g1 / 作品
                :mod (s48h1 / 衍伸)
                :mod (s48i1 / 图文 :mod (s48j1 / 相关))))
        :ARG2 (s48k1 / 话题 :mod (s48l1 / 大))
        :place (s48m1 / 网络 :mod (s48n1 / 社交))
        :aspect performance))

# ::snt 49
# sentence level graph:
(s49a / and
    :op1 (s49b / 震惊-01
        :ARG0 (s49c / individual-person
            :name (s49d / name :op1 "佩普" :op2 "·" :op3 "瓜迪奥拉")
            :ARG1-of (s49e / have-org-role-92
                :ARG2 (s49f / sports-organization
                    :name (s49g / name :op1 "曼彻斯特城" :op2 "足球" :op3 "俱乐部队"))
                :ARG3 (s49h / 教练 :mod (s49i / 总))
                :aspect state))
        :degree intensifier
        :temporal (s49j / 后
            :op1 (s49k / 听闻-01
                :ARG0 s49c
                :ARG1 (s49l / 爆炸案 :mod (s49m / 事件))
                :aspect performance))
        :reason (s49n / 参与-01
            :ARG0 (s49o / 妻儿 :possessor s49c)
            :ARG1 (s49p / 演唱会
                :possessor (s49q / individual-person :name (s49r / name :op1 "亚莉安娜"))
                :temporal (s49s / 当晚))
            :mod (s49t / 正好)
            :aspect performance)
        :aspect performance)
    :op2 (s49u / but-91
        :ARG1 (s49v / 得知-01
            :ARG0 s49c
            :ARG1 (s49w / 安然无恙-01 :ARG0 s49o :aspect state)
            :temporal (s49x / 事后)
            :aspect performance)
        :ARG2 (s49y / 表态-01
            :ARG0 s49f
            :ARG1 (s49a1 / 意见
                :mod (s49b1 / 后续)
                :topic (s49c1 / 问题
                    :mod (s49d1 / 相关)
                    :topic (s49e1 / 家庭 :mod (s49f1 / 有关))))
            :polarity -
            :reason (s49g1 / 造成-01
                :ARG0 (s49h1 / 事件 :mod (s49i1 / 该))
                :ARG1 (s49j1 / 伤亡-01 :aspect performance)
                :aspect performance)
            :aspect performance))
    :op3 (s49k1 / but-91
        :ARG2 (s49l1 / 指定-02
            :ARG0 (s49m1 / 政府 :mod (s49n1 / 当地))
            :ARG1 (s49o1 / sports-facility
                :name (s49p1 / name :op1 "阿提哈德" :op2 "球场")
                :ARG1-of (s49q1 / identity-91 :ARG2 (s49r1 / 球场 :mod (s49s1 / 主)) :aspect state))
            :ARG2 (s49t1 / 中心 :mod (s49u1 / 救难 :mod (s49v1 / 紧急)))
            :temporal (s49w1 / 当晚 :mod (s49x1 / 事发-01 :aspect performance))
            :purpose (s49y1 / 协助-01
                :ARG0 s49o1
                :ARG1 (s49z1 / 安顿-01
                    :ARG1 (s49a2 / 者 :mod (s49b2 / 伤员))
                    :aspect process)
                :aspect endeavor)
            :aspect performance)))

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50b / 拿下-01
        :ARG0 (s50c / sports-organization
            :name (s50d / name :op1 "切尔西" :op2 "足球" :op3 "俱乐部")
            :ARG1-of (s50e / include-91 :ARG2 (s50f / 球队 :mod (s50g / 决赛))))
        :ARG1 (s50h / 总冠军
            :topic (s50i / league :name (s50j / name :op1 "英格兰" :op2 "超级" :op3 "联赛")))
        :temporal (s50k / 甫)
        :temporal (s50l / 前夕
            :op1 (s50m / game :name (s50n / name :op1 "英格兰" :op2 "足总杯" :op3 "总决赛")))
        :aspect performance)
    :op2 (s50o / 取消-01
        :ARG0 s50c
        :ARG1 (s50p / 活动
            :mod (s50q / 夺冠)
            :mod (s50r / 游街)
            :mod (s50s / 庆祝-01 :aspect process)
            :ARG1-of (s50t / 预定-01 :aspect state))
        :reason (s50v / 因应-01
            :ARG1 (s50w / 突发事件 :mod (s50x / 此一))
            :aspect performance)
        :aspect performance)
    :op3 (s50y / 投入-02
        :ARG0 s50c
        :ARG1 (s50z / 资源
            :ARG1-of (s50a1 / 预定-01
                :ARG2 (s50b1 / 作为-01 :ARG1 s50z :ARG2 (s50c1 / 庆祝-01 :aspect process) :aspect state)
                :aspect state))
        :ARG2 (s50d1 / 行列
            :mod (s50e1 / and :op1 (s50f1 / 救助) :op2 (s50g1 / 赈灾)))
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51a / 取消-01
    :ARG0 (s51b / sports-organization
        :name (s51c / name :op1 "阿森纳" :op2 "足球" :op3 "俱乐部")
        :ARG1-of (s51d / identity-91
            :ARG2 (s51e / 队伍 :mod (s51f / 决赛) :mod (s51g / 另))
            :aspect state))
    :ARG1 (s51h / 活动
        :mod (s51i / 直播)
        :ARG1-of (s51j / 订-01 :aspect state)
        :ARG1-of (s51l / 举办-01
            :place (s51m / sports-facility
                :name (s51n / name :op1 "酋长" :op2 "球场")
                :ARG1-of (s51o / identity-91 :ARG2 (s51p / 主场 :possessor s51b) :aspect state))
            :aspect process))
    :reason (s51q / 因素 :mod (s51r / 安全))
    :aspect performance)

# ::snt 52
# sentence level graph:
(s52a / 成为-01
    :ARG1 (s52b / sports-facility
        :name (s52c / name :op1 "千禧" :op2 "球场")
        :ARG1-of (s52d / identity-91
            :ARG2 (s52e / 场地
                :mod (s52f / 决赛)
                :part-of (s52g / game
                    :name (s52h / name :op1 "欧洲" :op2 "冠军" :op3 "联赛" :op4 "决赛")
                    :temporal (s52i / date-entity :year 2017)))
            :aspect state))
    :ARG2 (s52j / 足球比赛
        :ord (s52l / ordinal-entity :value 1 :unit (s52m / 个))
        :ARG1-of (s52n / 封闭-01
            :ARG1 (s52o / 顶棚)
            :reason (s52p / and
                :op1 (s52q / 音乐会 :polarity -)
                :op2 (s52r / 橄榄球赛 :polarity -))
            :aspect performance))
    :reason (s52s / 事件 :mod (s52t / 此一))
    :aspect performance)

# ::snt 53
# sentence level graph:
(s53a / 写道-01
    :ARG0 (s53b / individual-person
        :name (s53c / name :op1 "亚莉安娜")
        :mod (s53d / 本人))
    :ARG2 (s53e / cultural-artifact :name (s53f / name :op1 "推特"))
    :temporal (s53g / temporal-quantity
        :quant (s53h / 几)
        :unit (s53i / 小时)
        :temporal (s53j / 后 :op1 (s53k / 事发-01 :aspect performance)))
    :ARG1 (s53l / and
        :op1 (s53m / 碎-01 :ARG1 (s53n / 心 :part-of s53b) :quote s53a :aspect performance)
        :op2 (s53o / 抱歉-01 :ARG0 s53b :manner (s53p / 打从心底) :quote s53a :aspect state)
        :op3 (s53q / 不知-01
            :ARG0 s53b
            :ARG1 (s53r / 说-01 :ARG0 s53b :ARG1 (s53s / umr-unknown) :aspect process)
            :quote s53a
            :aspect state))
    :aspect performance)

# ::snt 54
# sentence level graph:
(s54a / and
    :op1 (s54b / 确定-01
        :ARG0 (s54c / 公司 :mod (s54d / 唱片))
        :ARG1 (s54e / 取消-01
            :ARG0 s54c
            :ARG1 (s54f / 演出-01
                :mod (s54g / 场次 :place (s54h / continent :name (s54i / name :op1 "欧洲")))
                :topic (s54j / show
                    :name (s54k / name :op1 "危险" :op2 "尤物" :op3 "世界" :op4 "巡回"))
                :aspect performance)
            :aspect process)
        :temporal (s54l / 其后)
        :aspect performance)
    :op2 (s54m / 让-02
        :ARG0 s54c
        :ARG1 (s54n / individual-person :name (s54o / name :op1 "亚莉安娜"))
        :ARG2 (s54p / 返回-01
            :ARG0 s54n
            :ARG1 (s54q / 家
                :place (s54r / state
                    :name (s54s / name :op1 "佛罗里达" :op2 "州")
                    :part-of (s54t / country :name (s54u / name :op1 "美国"))))
            :purpose (s54v / 休息-01 :ARG0 s54n :aspect process)
            :aspect process)
        :aspect endeavor))

# ::snt 55
# sentence level graph:
(s55a / 拍到-01
    :ARG0 (s55b / 媒体)
    :ARG2 (s55c / individual-person
        :name (s55d / name :op1 "亚莉安娜")
        :ARG0-of (s55e / 抵-01
            :ARG1 (s55f / state :name (s55g / name :op1 "佛州"))
            :manner (s55h / 搭乘-01
                :ARG0 s55c
                :ARG1 (s55i / 飞机 :mod (s55j / 私人))
                :aspect performance)
            :temporal (s55k / 翌日 :temporal (s55l / 下午))
            :aspect performance))
    :ARG1 (s55m / and
        :op1 (s55n / have-mod-91
            :ARG1 (s55o / 神情 :possessor s55c)
            :ARG2 (s55p / 憔悴)
            :aspect state)
        :op2 (s55q / have-mod-91
            :ARG1 (s55r / 眼睛 :part-of s55c)
            :ARG2 (s55s / 浮肿)
            :aspect state))
    :aspect performance)

# ::snt 56
# sentence level graph:
(s56a / 发表-01
    :ARG0 (s56b / individual-person :name (s56c / name :op1 "亚莉安娜"))
    :ARG1 (s56d / 声明-01
        :ARG0 s56b
        :ARG1 (s56e / 愿意-01
            :ARG0 s56b
            :ARG1 (s56f / and
                :op1 (s56g / 支付-01
                    :ARG0 s56b
                    :ARG1 (s56h / 丧葬费用
                        :possessor (s56i / 粉丝
                            :quant (s56j / 所有)
                            :ARG0-of (s56k / 遇难-01 :aspect performance)))
                    :aspect process)
                :op2 (s56l / 举办-01
                    :ARG0 s56b
                    :ARG1 (s56m / 追思-01 :aspect process)
                    :aspect process))
            :aspect state)
        :aspect performance)
    :temporal (s56n / temporal-quantity
        :quant 3
        :unit (s56o / 天)
        :temporal (s56p / 后 :op1 (s56q / 事发-01 :aspect performance)))
    :aspect performance)

# ::snt 57
# sentence level graph:
(s57a / 宣布-01
    :ARG0 (s57b / 公司 :mod (s57c / 唱片))
    :ARG1 (s57d / 举行-01
        :ARG1 (s57e / and
            :op1 (s57f / 演唱会
                :place (s57g / 国家
                    :quant (s57h / 部分)
                    :mod (s57i / continent :name (s57j / name :op1 "欧洲"))))
            :op2 (s57k / 巡回-01
                :place (s57l / continent :name (s57m / name :op1 "亚洲"))
                :aspect performance))
        :manner (s57n / 照常)
        :aspect process)
    :aspect performance)

# ::snt 58
# sentence level graph:
(s58a / 宣布-01
    :ARG0 (s58b / individual-person :name (s58c / name :op1 "亚莉安娜"))
    :ARG1 (s58d / 重返-01
        :ARG0 s58b
        :ARG1 (s58e / 事故发生地
            :ARG1-of (s58f / identity-91
                :ARG2 (s58g / city
                    :name (s58h / name :op1 "曼彻斯特")
                    :place (s58i / country :name (s58j / name :op1 "英国")))
                :aspect state))
        :purpose (s58k / 举行-01
            :ARG0 s58b
            :ARG1 (s58l / 演唱会
                :mod (s58m / 公益)
                :ARG1-of (s58n / identity-91
                    :ARG2 (s58o / show :name (s58p / name :op1 "One" :op2 "Love" :op3 "Manchester"))
                    :aspect state))
            :aspect process)
        :aspect process)
    :temporal (s58q / date-entity :month 5 :day 27)
    :aspect performance)

# ::snt 59
# sentence level graph:
(s59a / and
    :op1 (s59b / 宣布-01
        :ARG0 (s59c / implicit-argument)
        :ARG1 (s59d / 举行-01
            :ARG1 (s59e / 演唱会 :mod (s59f / 公益))
            :place (s59g / sports-facility
                :name (s59h / name :op1 "老" :op2 "特拉福德板" :op3 "球场"))
            :temporal (s59i / date-entity :month 6 :day 4)
            :aspect process)
        :temporal (s59j / date-entity :month 5 :day 30)
        :aspect performance)
    :op2 (s59k / 包括-01
        :ARG0 (s59l / 艺人 :ARG0-of (s59m / 演出-01 :manner (s59n / 共同) :aspect performance))
        :ARG1 (s59o / and
            :op1 (s59p / individual-person :name (s59q / name :op1 "凯蒂" :op2 "·" :op3 "佩芮"))
            :op2 (s59r / individual-person :name (s59s / name :op1 "麦莉" :op2 "·" :op3 "希拉"))
            :op3 (s59t / social-group :name (s59u / name :op1 "酷玩" :op2 "乐团"))
            :op4 (s59v / individual-person :name (s59w / name :op1 "小" :op2 "贾斯汀"))
            :op5 (s59x / social-group :name (s59y / name :op1 "亚瑟小子"))
            :op6 (s59z / individual-person :name (s59a1 / name :op1 "奈尔" :op2 "·" :op3 "霍兰"))
            :op7 (s59b1 / individual-person :name (s59c1 / name :op1 "菲瑞" :op2 "·" :op3 "威廉斯"))
            :op8 (s59d1 / social-group :name (s59e1 / name :op1 "黑眼" :op2 "豆豆"))
            :op9 (s59f1 / social-group :name (s59g1 / name :op1 "接招" :op2 "合唱团")))
        :aspect state)
    :op3 (s59h1 / 超过-01
        :ARG0 (s59i1 / 资金 :ARG1-of (s59j1 / 募得-01 :aspect performance))
        :ARG1 (s59k1 / monetary-quantity :quant 2500000 :unit (s59l1 / 美元))
        :aspect state))

# ::snt 60
# sentence level graph:
(s60a / and
    :op1 (s60b / 表达-01
        :ARG0 (s60c / and
            :op1 (s60d / 领导人 :part (s60e / 国 :quant (s60f / 多)))
            :op2 (s60g / 政府 :part s60e))
        :ARG1 (s60h / 慰问-01 :aspect performance)
        :aspect performance)
    :op2 (s60i / 包括-01
        :ARG0 s60e
        :ARG1 (s60j / and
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
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1a)
               (document-creation-time :before s2d)
               (s2d :overlap s2a)
               (s2a :overlap s2t)
               (s2a :after s2b)
               (s2a :after s2c)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :overlap s3t)
               (document-creation-time :before s4e)
               (s4e :overlap s4b)
               (s4e :overlap s4i)
               (s4e :overlap s4j)
               (s4j :overlap s4l)
               (document-creation-time :before s5b)
               (s5b :overlap s5i)
               (document-creation-time :before s6b)
               (s6b :overlap s6n)
               (s6n :before s6v)
               (document-creation-time :before s7a)
               (s7a :before s7d)
               (s7a :before s7g)
               (s7d :overlap s7f)
               (s7g :overlap s7i)
               (document-creation-time :before s8a)
               (s8a :before s8c)
               (s8a :before s8e)
               (document-creation-time :before s9b)
               (s9b :overlap s9g)
               (s9b :after s9i)
               (s9i :overlap s9k)
               (s9i :overlap s9n)
               (s9n :overlap s9r)
               (s9n :before s9p)
               (s9r :before s9v)
               (document-creation-time :before s10a)
               (document-creation-time :before s11b)
               (s11b :before s11f)
               (s11b :before s11s)
               (s11b :overlap s11d)
               (s11d :overlap s11k)
               (s11s :overlap s11t)
               (document-creation-time :before s12l)
               (s12l :overlap s12b)
               (s12b :after s12m)
               (s12m :after s12p)
               (s12p :overlap s12s)
               (s12s :overlap s12y)
               (s12s :overlap s12z)
               (s12z :overlap s12b1)
               (document-creation-time :before s13c)
               (s13c :overlap s13i)
               (s13c :overlap s13e)
               (s13i :before s13k)
               (s13i :before s13p)
               (s13k :overlap s13m)
               (document-creation-time :before s14b)
               (s14b :after s14f)
               (document-creation-time :before s15k)
               (s15k :overlap s15b)
               (s15b :overlap s15l)
               (s15b :after s15s)
               (s15b :overlap s15d)
               (s15l :overlap s15m)
               (s15l :overlap s15r)
               (s15s :overlap s15t)
               (document-creation-time :before s16g)
               (s16g :overlap s16b)
               (s16b :overlap s16h)
               (s16h :after s16k)
               (document-creation-time :before s17a)
               (s17a :before s17f)
               (document-creation-time :before s18b)
               (s18b :overlap s18i)
               (s18b :overlap s18l)
               (s18l :after s18r)
               (s18l :overlap s18q)
               (document-creation-time :before s19b)
               (s19b :overlap s19n)
               (s19b :overlap s19g)
               (document-creation-time :before s20b)
               (s20b :overlap s20d)
               (s20b :after s20k)
               (s20k :after s20p)
               (s20p :before s20s)
               (s20s :before s20v)
               (document-creation-time :before s21a)
               (s21a :overlap s21g)
               (s21g :before s21i)
               (s21g :before s21o)
               (s21o :overlap s21s)
               (s21a :overlap s21d)
               (document-creation-time :before s22a)
               (s22a :overlap s22d)
               (s22a :before s22p)
               (s22p :overlap s22r)
               (s22r :overlap s22s)
               (s22s :before s22t)
               (s22d :before s22f)
               (s22d :before s22h)
               (s22d :overlap s22j)
               (document-creation-time :before s23a)
               (s23a :before s23l)
               (s23a :before s23q)
               (s23a :overlap s23d)
               (s23q :overlap s23u)
               (document-creation-time :before s24j)
               (s24j :overlap s24b)
               (document-creation-time :before s24m)
               (s24m :overlap s24k)
               (s24b :before s24i)
               (s24b :overlap s24g)
               (document-creation-time :before s25a)
               (s25a :overlap s25c)
               (s25a :overlap s25h)
               (s25a :overlap s25l)
               (s25l :overlap s25m)
               (s25c :overlap s25e)
               (document-creation-time :before s26a)
               (s26a :overlap s26k)
               (s26a :overlap s26q)
               (s26a :before s26g)
               (document-creation-time :before s27a)
               (s27a :overlap s27h)
               (s27a :before s27g)
               (s27a :overlap s27d)
               (document-creation-time :before s28b)
               (s28b :overlap s28h)
               (s28b :overlap s28l)
               (s28b :before s28g)
               (s28b :before s28e)
               (s28l :overlap s28n)
               (s28l :overlap s28r)
               (s28r :overlap s28g)
               (s28h :overlap s28j)
               (document-creation-time :before s29a)
               (s29a :overlap s29d)
               (document-creation-time :before s30b)
               (s30b :overlap s30h)
               (s30h :before s30i)
               (s30i :before s30f1)
               (s30i :before s30q)
               (s30h :overlap s30g1)
               (s30g1 :overlap s30j1)
               (s30g1 :overlap s30i1)
               (s30j1 :overlap s30m1)
               (s30j1 :overlap s30l1)
               (s30m1 :overlap s30n1)
               (s30n1 :before s30r1)
               (s30b :overlap s30e)
               (document-creation-time :before s31a)
               (s31a :overlap s31f)
               (s31f :overlap s31g)
               (document-creation-time :before s32b)
               (s32b :overlap s32c)
               (s32c :overlap s32l)
               (s32c :overlap s32o)
               (s32b :overlap s32q)
               (s32q :overlap s32r)
               (s32r :overlap s32t)
               (s32b :overlap s32i)
               (document-creation-time :before s33a)
               (s33a :overlap s33b)
               (s33a :before s33f)
               (s33a :before s33y)
               (s33a :before s33p1)
               (s33f :overlap s33m)
               (s33m :before s33o)
               (s33y :overlap s33e1)
               (s33e1 :before s33f1)
               (s33e1 :before s33m1)
               (s33e1 :overlap s33i1)
               (s33y :overlap s33c1)
               (s33y :overlap s33a1)
               (s33p1 :overlap s33v1)
               (s33p1 :overlap s33x1)
               (document-creation-time :before s34l)
               (s34l :overlap s34b)
               (s34b :after s34h)
               (s34h :overlap s34j)
               (document-creation-time :before s35a)
               (s35a :before s35d)
               (document-creation-time :before s36a)
               (s36a :overlap s36m)
               (document-creation-time :before s37a)
               (s37h :after s37a)
               (document-creation-time :before s38b)
               (s38b :overlap s38i)
               (s38i :overlap s38l)
               (s38b :before s38h)
               (s38b :overlap s38f)
               (document-creation-time :before s39b)
               (s39b :overlap s39j)
               (s39b :after s39l)
               (s39b :overlap s39f)
               (s39l :overlap s39m)
               (document-creation-time :before s40b)
               (s40b :after s40k)
               (s40b :before s40h)
               (s40b :overlap s40e)
               (document-creation-time :before s41b)
               (s41b :overlap s41h)
               (s41h :overlap s41m)
               (s41h :before s41o)
               (document-creation-time :before s42a)
               (s42a :after s42c)
               (document-creation-time :before s43j)
               (s43j :overlap s43d)
               (document-creation-time :before s43a)
               (s43a :after s43d)
               (document-creation-time :before s44a)
               (s44a :overlap s44f)
               (s44a :overlap s44i)
               (s44a :overlap s44d)
               (document-creation-time :before s45b)
               (s45h :after s45b)
               (s45b :overlap s45i)
               (s45i :overlap s45j)
               (s45j :overlap s45k)
               (s45i :overlap s45o)
               (s45o :overlap s45r)
               (s45r :overlap s45v)
               (s45v :overlap s45w)
               (s45b :after s45d1)
               (s45d1 :overlap s45e1)
               (document-creation-time :before s46j)
               (s46j :overlap s46i1)
               (document-creation-time :before s46b)
               (s46b :overlap s46w)
               (s46w :overlap s46i1)
               (s46i1 :overlap s46c1)
               (s46c1 :overlap s46j1)
               (s46j1 :overlap s46k1)
               (s46k1 :before s46m1)
               (s46b :overlap s46p)
               (document-creation-time :before s47b)
               (s47b :overlap s47f)
               (s47b :after s47k)
               (s47g :before s47k)
               (s47f :overlap s47j)
               (document-creation-time :before s47o)
               (s47o :overlap s47t)
               (s47t :overlap s47u)
               (s47u :overlap s47v)
               (s47o :before s47y)
               (document-creation-time :before s47b1)
               (s47b1 :overlap s47c1)
               (s47b1 :overlap s47d1)
               (s47d1 :overlap s47g1)
               (document-creation-time :before s48b)
               (s48b :before s48k)
               (s48b :overlap s48n)
               (s48b :overlap s48e)
               (s48n :overlap s48v)
               (s48n :overlap s48q)
               (s48n :after s48z)
               (s48z :overlap s48c1)
               (s48c1 :overlap s48e1)
               (document-creation-time :before s49b)
               (s49b :before s49k)
               (s49b :before s49n)
               (s49b :overlap s49e)
               (document-creation-time :before s49v)
               (s49v :overlap s49w)
               (document-creation-time :before s49y)
               (s49y :before s49g1)
               (s49g1 :overlap s49j1)
               (document-creation-time :before s49l1)
               (s49x1 :after s49l1)
               (s49l1 :overlap s49y1)
               (s49y1 :overlap s49z1)
               (s49l1 :overlap s49q1)
               (document-creation-time :before s50o)
               (s50o :before s50b)
               (s50o :before s50v)
               (s50o :overlap s50s)
               (s50o :before s50t)
               (s50o :overlap s50y)
               (s50y :overlap s50a1)
               (s50a1 :overlap s50b1)
               (s50b1 :overlap s50c1)
               (document-creation-time :before s51a)
               (s51a :before s51j)
               (s51a :overlap s51l)
               (s51a :overlap s51d)
               (s51l :overlap s51o)
               (document-creation-time :before s52i)
               (s52i :overlap s52a)
               (s52a :overlap s52d)
               (s52a :overlap s52n)
               (document-creation-time :before s53a)
               (s53k :after s53a)
               (s53a :overlap s53m)
               (s53m :overlap s53o)
               (s53o :overlap s53q)
               (s53q :overlap s53r)
               (document-creation-time :before s54b)
               (s54b :overlap s54e)
               (s54b :overlap s54m)
               (s54e :overlap s54f)
               (s54m :overlap s54p)
               (s54p :overlap s54v)
               (document-creation-time :before s55a)
               (s55a :before s55e)
               (s55e :overlap s55h)
               (s55a :overlap s55n)
               (s55a :overlap s55q)
               (document-creation-time :before s56a)
               (s56a :overlap s56d)
               (s56d :overlap s56e)
               (s56e :overlap s56g)
               (s56e :overlap s56l)
               (s56l :overlap s56m)
               (s56g :before s56k)
               (s56q :after s56a)
               (document-creation-time :before s57a)
               (s57a :after s57d)
               (s57d :overlap s57k)
               (document-creation-time :before s58q)
               (s58q :overlap s58a)
               (s58a :after s58d)
               (s58d :overlap s58k)
               (s58d :overlap s58f)
               (s58k :overlap s58n)
               (document-creation-time :before s59j)
               (s59j :overlap s59b)
               (s59b :after s59d)
               (document-creation-time :before s59i)
               (s59i :overlap s59d)
               (s59d :overlap s59k)
               (s59k :overlap s59m)
               (document-creation-time :before s59h1)
               (s59h1 :before s59j1)
               (document-creation-time :before s60b)
               (s60b :overlap s60h)
               (s60b :overlap s60i))
    :modal ((root :modal author)
            (author :full-affirmative s1a)
            (author :full-affirmative s1i)
            (author :full-affirmative s2a)
            (author :full-affirmative s2t)
            (author :full-affirmative s2b)
            (author :full-affirmative s2c)
            (author :full-affirmative s3a)
            (author :full-affirmative s3t)
            (author :full-affirmative s4b)
            (author :full-affirmative s4e)
            (author :full-affirmative s4i)
            (author :full-affirmative s4j)
            (author :full-affirmative s4l)
            (author :full-affirmative s5b)
            (author :full-affirmative s5i)
            (author :full-affirmative s6b)
            (author :full-affirmative s6n)
            (author :full-affirmative s6v)
            (author :full-affirmative s7a)
            (author :full-affirmative s7d)
            (author :full-affirmative s7f)
            (author :full-affirmative s7g)
            (author :full-affirmative s7i)
            (author :full-affirmative s8a)
            (author :full-affirmative s8c)
            (author :full-affirmative s8e)
            (author :full-affirmative s9b)
            (author :full-affirmative s9g)
            (author :full-affirmative s9i)
            (author :full-affirmative s9k)
            (author :full-affirmative s9n)
            (author :full-affirmative s9p)
            (author :full-affirmative s9r)
            (author :full-affirmative s9v)
            (author :full-negative s10a)
            (author :full-affirmative s10d)
            (author :full-affirmative s11b)
            (author :full-affirmative s11d)
            (author :full-affirmative s11f)
            (author :full-affirmative s11k)
            (author :full-affirmative s11s)
            (author :full-affirmative s11t)
            (author :full-affirmative s12b)
            (author :full-affirmative s12m)
            (author :full-affirmative s12p)
            (author :full-affirmative s12s)
            (author :full-affirmative s12y)
            (author :full-affirmative s12z)
            (author :full-affirmative s12b1)
            (author :full-affirmative s13c)
            (author :full-affirmative s13e)
            (author :full-affirmative s13i)
            (author :full-negative s13k)
            (author :full-affirmative s13m)
            (author :full-negative s13p)
            (author :full-affirmative s14b)
            (author :full-affirmative s14f)
            (author :full-affirmative s15b)
            (author :full-affirmative s15d)
            (author :full-affirmative s15f)
            (author :full-affirmative s15l)
            (author :full-affirmative s15m)
            (author :full-affirmative s15r)
            (author :full-affirmative s15s)
            (author :full-affirmative s15t)
            (author :full-affirmative s16b)
            (author :full-affirmative s16h)
            (author :full-affirmative s16k)
            (author :full-affirmative s17a)
            (author :full-affirmative s17f)
            (author :full-affirmative s18b)
            (author :full-affirmative s18i)
            (author :full-affirmative s18l)
            (author :full-affirmative s18q)
            (author :full-affirmative s18r)
            (author :full-affirmative s19b)
            (author :full-affirmative s19g)
            (author :full-affirmative s19n)
            (author :full-affirmative s20b)
            (author :full-affirmative s20d)
            (author :full-affirmative s20k)
            (author :full-affirmative s20p)
            (author :neutral-affirmative s20s)
            (author :full-affirmative s20v)
            (author :full-affirmative s21a)
            (author :full-affirmative s21d)
            (author :full-affirmative s21g)
            (author :full-affirmative s21i)
            (author :full-affirmative s21o)
            (author :full-affirmative s21s)
            (author :full-affirmative s22a)
            (author :full-affirmative s22d)
            (author :full-affirmative s22f)
            (author :full-affirmative s22j)
            (author :full-affirmative s22h)
            (author :full-affirmative s22p)
            (author :full-affirmative s22r)
            (author :full-affirmative s22s)
            (author :neutral-affirmative s22t)
            (author :full-affirmative s23a)
            (author :full-affirmative s23d)
            (author :full-affirmative s23l)
            (author :full-affirmative s23q)
            (author :full-affirmative s23u)
            (author :full-affirmative s24b)
            (author :full-affirmative s24g)
            (author :full-affirmative s24i)
            (author :full-affirmative s24k)
            (author :full-affirmative s25a)
            (author :neutral-affirmative s25c)
            (author :neutral-affirmative s25e)
            (author :neutral-affirmative s25h)
            (author :neutral-affirmative s25l)
            (author :neutral-affirmative s25m)
            (author :full-affirmative s26a)
            (author :full-affirmative s26g)
            (author :partial-affirmative s26k)
            (author :partial-affirmative s26q)
            (author :full-affirmative s27a)
            (author :full-affirmative s27d)
            (author :full-affirmative s27g)
            (author :full-affirmative s27h)
            (author :full-affirmative s28b)
            (author :full-affirmative s28e)
            (author :full-affirmative s28g)
            (author :full-affirmative s28h)
            (author :full-affirmative s28j)
            (author :full-affirmative s28l)
            (author :neutral-affirmative s28n)
            (author :neutral-affirmative s28r)
            (author :full-affirmative s29a)
            (author :neutral-affirmative s29d)
            (author :full-affirmative s30b)
            (author :full-affirmative s30e)
            (author :full-affirmative s30h)
            (author :full-affirmative s30i)
            (author :full-affirmative s30q)
            (author :full-affirmative s30f1)
            (author :full-affirmative s30g1)
            (author :full-affirmative s30i1)
            (author :full-affirmative s30j1)
            (author :full-affirmative s30l1)
            (author :full-affirmative s30m1)
            (author :full-affirmative s30n1)
            (author :full-affirmative s30r1)
            (author :full-affirmative s31a)
            (author :full-negative s31f)
            (author :full-negative s31g)
            (author :full-affirmative s32b)
            (author :full-affirmative s32c)
            (author :full-affirmative s32i)
            (author :full-affirmative s32l)
            (author :full-affirmative s32o)
            (author :full-affirmative s32q)
            (author :full-affirmative s32r)
            (author :full-affirmative s32t)
            (author :full-affirmative s33a)
            (author :full-affirmative s33b)
            (author :full-affirmative s33f)
            (author :full-affirmative s33m)
            (author :full-affirmative s33o)
            (author :full-affirmative s33y)
            (author :full-affirmative s33a1)
            (author :full-affirmative s33c1)
            (author :full-affirmative s33e1)
            (author :full-affirmative s33f1)
            (author :full-affirmative s33i1)
            (author :full-affirmative s33m1)
            (author :full-affirmative s33p1)
            (author :full-affirmative s33v1)
            (author :neutral-negative s33x1)
            (author :full-affirmative s34b)
            (author :full-affirmative s34h)
            (author :full-affirmative s34j)
            (author :full-affirmative s35a)
            (author :full-affirmative s35d)
            (author :full-affirmative s36a)
            (author :full-affirmative s36m)
            (author :full-affirmative s37a)
            (author :full-affirmative s37h)
            (author :full-affirmative s38b)
            (author :full-affirmative s38f)
            (author :full-affirmative s38h)
            (author :full-affirmative s38i)
            (author :full-affirmative s38l)
            (author :full-affirmative s39b)
            (author :full-affirmative s39f)
            (author :full-affirmative s39j)
            (author :full-affirmative s39l)
            (author :full-affirmative s39m)
            (author :full-affirmative s40b)
            (author :full-affirmative s40e)
            (author :full-affirmative s40h)
            (author :full-affirmative s40k)
            (author :full-affirmative s41b)
            (author :full-affirmative s41h)
            (author :full-affirmative s41m)
            (author :full-affirmative s41o)
            (author :full-affirmative s42a)
            (author :partial-affirmative s42c)
            (author :full-affirmative s43a)
            (author :full-affirmative s43d)
            (author :full-affirmative s44a)
            (author :full-affirmative s44d)
            (author :full-affirmative s44f)
            (author :full-affirmative s44i)
            (author :full-affirmative s45b)
            (author :full-affirmative s45h)
            (author :full-affirmative s45i)
            (author :full-affirmative s45j)
            (author :full-affirmative s45k)
            (author :full-affirmative s45o)
            (author :full-affirmative s45r)
            (author :neutral-affirmative s45v)
            (author :neutral-affirmative s45w)
            (author :full-affirmative s45d1)
            (author :full-affirmative s45e1)
            (author :full-affirmative s46b)
            (author :full-affirmative s46e)
            (author :full-affirmative s46p)
            (author :full-affirmative s46w)
            (author :full-affirmative s46c1)
            (author :full-affirmative s46i1)
            (author :full-affirmative s46j1)
            (author :full-affirmative s46k1)
            (author :full-affirmative s46m1)
            (author :full-affirmative s47b)
            (author :full-affirmative s47f)
            (author :full-negative s47g)
            (author :full-affirmative s47j)
            (author :neutral-affirmative s47k)
            (author :full-affirmative s47o)
            (author :full-affirmative s47t)
            (author :full-affirmative s47u)
            (author :full-affirmative s47v)
            (author :full-affirmative s47y)
            (author :full-affirmative s47b1)
            (author :full-affirmative s47c1)
            (author :full-negative s47d1)
            (author :full-affirmative s47g1)
            (author :full-affirmative s48b)
            (author :full-affirmative s48e)
            (author :full-affirmative s48k)
            (author :full-affirmative s48n)
            (author :full-affirmative s48q)
            (author :full-affirmative s48v)
            (author :full-affirmative s48z)
            (author :full-affirmative s48c1)
            (author :full-affirmative s48e1)
            (author :full-affirmative s49b)
            (author :full-affirmative s49e)
            (author :full-affirmative s49k)
            (author :full-affirmative s49n)
            (author :full-affirmative s49v)
            (author :full-affirmative s49w)
            (author :full-negative s49y)
            (author :full-affirmative s49g1)
            (author :full-affirmative s49j1)
            (author :full-affirmative s49l1)
            (author :full-affirmative s49q1)
            (author :full-affirmative s49x1)
            (author :full-affirmative s49y1)
            (author :full-affirmative s49z1)
            (author :full-affirmative s50b)
            (author :full-affirmative s50o)
            (author :full-affirmative s50s)
            (author :full-affirmative s50t)
            (author :full-affirmative s50v)
            (author :full-affirmative s50y)
            (author :full-affirmative s50a1)
            (author :full-affirmative s50b1)
            (author :full-affirmative s50c1)
            (author :full-affirmative s51a)
            (author :full-affirmative s51d)
            (author :full-affirmative s51j)
            (author :full-affirmative s51l)
            (author :full-affirmative s51o)
            (author :full-affirmative s52a)
            (author :full-affirmative s52d)
            (author :full-affirmative s52n)
            (author :full-affirmative s53a)
            (author :full-affirmative s53k)
            (author :full-affirmative s53m)
            (author :full-affirmative s53o)
            (author :full-affirmative s53q)
            (author :full-affirmative s53r)
            (author :full-affirmative s54b)
            (author :full-affirmative s54e)
            (author :full-affirmative s54f)
            (author :full-affirmative s54m)
            (author :full-affirmative s54p)
            (author :full-affirmative s54v)
            (author :full-affirmative s55a)
            (author :full-affirmative s55e)
            (author :full-affirmative s55h)
            (author :full-affirmative s55n)
            (author :full-affirmative s55q)
            (author :full-affirmative s56a)
            (author :full-affirmative s56d)
            (author :full-affirmative s56e)
            (author :full-affirmative s56g)
            (author :full-affirmative s56k)
            (author :full-affirmative s56l)
            (author :full-affirmative s56m)
            (author :full-affirmative s56q)
            (author :full-affirmative s57a)
            (author :partial-affirmative s57d)
            (author :partial-affirmative s57k)
            (author :full-affirmative s58a)
            (author :partial-affirmative s58d)
            (author :full-affirmative s58f)
            (author :partial-affirmative s58k)
            (author :full-affirmative s58n)
            (author :full-affirmative s59b)
            (author :full-affirmative s59d)
            (author :full-affirmative s59k)
            (author :full-affirmative s59m)
            (author :full-affirmative s59h1)
            (author :full-affirmative s59j1)
            (author :full-affirmative s60b)
            (author :full-affirmative s60h)
            (author :full-affirmative s60i))
    :coref ((s1y :same-entity s2y)
            (s2y :same-entity s3y)
            (s3y :same-entity s36n)
            (s36n :same-entity s37f)
            (s37f :same-entity s49p)
            (s2a :same-event s3a)
            (s3a :same-event s7f)
            (s7f :same-event s28g)
            (s4i :same-event s27h)
            (s27h :same-event s37h)
            (s37h :same-event s45h)
            (s45h :same-event s53k)
            (s53k :same-event s56q)
            (s5f :same-event s10f)
            (s10f :same-event s40g)
            (s40g :same-event s41e)
            (s41e :same-event s44j)
            (s44j :same-event s46n1)
            (s46n1 :same-event s47z)
            (s47z :same-event s49l)
            (s49l :same-event s52s)
            (s52s :same-event s50w)
            (s5g :same-event s6d)
            (s6d :same-event s40h)
            (s19p :same-event s25n)
            (s25n :same-event s33u)
            (s30i :same-event s31g)
            (s31g :same-event s33f1)
            (s5c :same-entity s7b)
            (s7b :same-entity s11c)
            (s11c :same-entity s20c)
            (s20c :same-entity s34c)
            (s34c :same-entity s38j)
            (s8d :same-entity s11e)
            (s11g :same-entity s12c)
            (s12c :same-entity s14c)
            (s14c :same-entity s15n)
            (s15n :same-entity s16c)
            (s16c :same-entity s18d)
            (s18d :same-entity s19h)
            (s19h :same-entity s21p)
            (s21p :same-entity s22g)
            (s22g :same-entity s23m)
            (s23m :same-entity s24h)
            (s24h :same-entity s25i)
            (s25i :same-entity s27f)
            (s27f :same-entity s28d)
            (s28d :same-entity s30l)
            (s30l :same-entity s30q1)
            (s12c1 :same-entity s24f)
            (s24l :same-entity s25d)
            (s12v :same-entity s15c)
            (s15c :same-entity s13f)
            (s1s :same-entity s25o)
            (s25o :same-entity s28k)
            (s28k :same-entity s39h)
            (s3o :same-entity s4h)
            (s1p :same-entity s3p)
            (s3p :same-entity s10b)
            (s10b :same-entity s49q)
            (s49q :same-entity s53b)
            (s53b :same-entity s54n)
            (s54n :same-entity s55c)
            (s55c :same-entity s56b)
            (s56b :same-entity s58b)
            (s36o :same-entity s53e)
            (s46n :same-entity s47c)
            (s47c :same-entity s48c)
            (s48o :same-entity s49f)
            (s54c :same-entity s57b)
            (s58l :same-event s59e)
            (s30c :same-entity s31b)
            (s41c :same-entity s42b)
            (s34d :same-entity s35b)
            (s2p :same-entity s7e)))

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

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: name :op2 "曼彻斯特"; name :op3 "竞技场"
  you have, the gold does not: name :op1 "曼彻斯特"; name :op2 "竞技场"; sports-facility :place country; country; country :name name; name
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: 爆炸-01; 爆炸-01 :temporal 临近-01; 临近-01 :aspect state; 爆炸-01 :temporal date-entity; and :cause 爆炸-01; 爆炸-01 :aspect performance
  you have, the gold does not: 发生爆炸-00; 发生爆炸-00 :temporal 临近-01; 临近-01 :aspect process; 发生爆炸-00 :temporal date-entity; and :cause 发生爆炸-00; 发生爆炸-00 :aspect performance
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 爆炸-01; 爆炸-01 :place 区域; 爆炸-01 :temporal 临近-01; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person; 临近-01 :aspect state; 爆炸-01 :temporal date-entity; 爆炸-01 :aspect performance
  you have, the gold does not: 发生爆炸-00; 发生爆炸-00 :place 区域; 发生爆炸-00 :temporal date-entity; 发生爆炸-00 :temporal 临近-01; show :possessor individual-person; 临近-01 :aspect process; 发生爆炸-00 :aspect performance
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 观众 :place 现场; 事发-01 :ARG0 implicit-argument; implicit-argument; 聚集-01 :ARG0 人士; 聚集-01 :ARG1 大堂; 购买-01 :aspect activity
  you have, the gold does not: 观众 :mod 现场; 聚集-01 :ARG1 人士; 聚集-01 :place 大堂; 购买-01 :ARG0 人士; 购买-01 :aspect process
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 宣布-01 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 攻击-01 :manner 自杀-01; 自杀-01; 自杀-01 :aspect performance
  you have, the gold does not: 宣布-01 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 恐怖; 袭击-01 :quote 宣布-01; 袭击-01 :aspect performance; 攻击-01 :mod 自杀; 自杀; 攻击-01 :quote 宣布-01
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: identity-91 :ARG1 thing; thing; thing :refer-number singular; and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state; have-degree-91 :ARG1 and; have-degree-91 :range 以来; 袭击-01 :place country ... (2 more)
  you have, the gold does not: identity-91 :ARG1 这; 这; have-degree-91 :ARG1 袭击-01; 惨重-01 :ARG0 死伤; 死伤; 死伤 :place country; 惨重-01 :aspect state; 袭击-01 :range 以来; identity-91 :ARG1 这; ordinal-entity :unit 起; 起; 以来 :op1 策动-01
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 身亡-01 :reason 爆炸-01
  you have, the gold does not: 身亡-01 :place 爆炸-01; 爆炸-01 :aspect performance; 身亡-01 :quote 声称-01; 受伤-01 :quote 声称-01
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: 赶往-01 :ARG0 s9x4; s9x4; 护送-01 :ARG0 救护车; 医院 :place 当地; 救治-01 :ARG0 救护车; 现场; 救治-01 :aspect endeavor; 伤-01 :aspect performance; 者 :refer-number plural; 以下 :op1 16
  you have, the gold does not: 赶往-01 :ARG0 救护车; 护送-01 :ARG0 organization; 医院 :mod 当地; 救治-01 :ARG0 organization; 救治-01 :aspect performance; 伤-01 :aspect state; 以下 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 16; temporal-quantity :unit 岁; 岁
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  you have, the gold does not: identity-91 :aspect state
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 移民 :age 22; identity-91 :mod 籍; 注意-01 :aspect state; 引起-01 :mod 已; 已
  you have, the gold does not: individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 22; temporal-quantity :unit 岁; 岁; 移民 :mod 籍; 注意-01 :aspect performance
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: 出生-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 家庭 :quant 1; 家庭 :unit 个; 个; 长大-01 :ARG0 person; and :op3 住-01; 住-01; 住-01 :ARG0 person; 住-01 :ARG1 city-district; 住-01 :aspect activity; and :op4 and ... (12 more)
  you have, the gold does not: 出生-01 :ARG0 individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 长大-01 :ARG0 individual-person; and :op3 住在-01; 住在-01; 住在-01 :ARG0 individual-person; 住在-01 :ARG1 city-district; 住在-01 :aspect activity; and :op4 去-01; individual-person; 去-01 :frequency 常; 常; 去-01 :purpose 礼拜-00 ... (7 more)
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: 礼拜-00 :place 寺; 见-01 :mod 都; 都
  you have, the gold does not: 者 :part 寺
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: 变成-01 :ARG0 individual-person; 激进 :aspect state
  you have, the gold does not: 变成-01 :ARG1 individual-person
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00 :topic and; and :op1 支持-01; 支持-01 :ARG1 反-01; consecutive :op2 震惊-01; consecutive :op3 继续-01; 布告-00; 布告-00 :aspect performance
  you have, the gold does not: and :op1 布告-00; 布告-00 :ARG1 支持-01; 支持-01 :ARG0 清真寺; 支持-01 :ARG1 and; and; and :op1 反-01; 支持-01 :aspect performance; and :op2 震惊-01; 负责-01 :aspect state; and :op3 继续-01
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: 就读-01 :ARG1 school; school; school :name name; 学习-01 :temporal date-entity; 开除-01 :ARG0 school
  you have, the gold does not: 就读-01 :place university; university; university :name name; 就读-01 :aspect activity; 学习-01 :aspect activity; 开除-01 :aspect performance
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 成为-01 :ARG0 住处; 成为-01 :ARG1 重点; 调查-01 :topic 重点; 警察 :mod 武装; 武装
  you have, the gold does not: 成为-01 :ARG1 住处; 成为-01 :ARG2 重点; 重点 :topic 调查-01; 警察 :mod 武装-01; 武装-01; 武装-01 :aspect state; 遥控-01 :aspect state
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; identity-91 :aspect state; and :op2 关联-01; 关联-01; 关联-01 :ARG1 袭击案; 关联-01 :aspect state
  you have, the gold does not: individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 23; temporal-quantity :unit 岁; 岁; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 哥哥; have-rel-role-92 :aspect state; and :op2 exist-91; exist-91; exist-91 :ARG2 关联; 关联 ... (3 more)
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: 行动-01 :aspect activity; 展开-01 :place 地点; 地点 :place 南部; 展开-01 :mod 还; 还; 者 :part 网络; 支援-01 :aspect habitual
  you have, the gold does not: 行动-01 :place 地点; 地点 :part 南部; 行动-01 :aspect performance; 网络 :possessor 者; 支援-01 :aspect state
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG1 人; 人; 人 :refer-number plural; 人 :place country; country; country :name name; name :op1 "英国"; 称-02 :ARG2 发表-01; name; 发表-01 :ARG3 声援-01; 发表-01 :mod 曾; 曾
  you have, the gold does not: 称-02 :ARG1 and; and; and :op1 警告-01; 警告-01 :ARG1 英国人; 英国人; 警告-01 :quote 称-02; and :op2 发表-01; identity-91 :ARG1 言论; identity-91; identity-91 :ARG2 声援-01; 声援-01 :aspect performance; identity-91 :aspect state; 发表-01 :quote 称-02; 称-02 :aspect performance
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: umr-choice :op1 行事-01; 行事-01 :mod 单独; 行事-01 :aspect performance; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :part 成员; 浮现-01 :ARG0 情报; 声称-01 :ARG2 回-01; 回-01 :quote 声称-01; 声称-01 :aspect performance; 试图-01 :aspect performance
  you have, the gold does not: umr-choice :op1 truth-value; truth-value; 行事-01 :polarity truth-value; 行事-01 :manner 单独; 行事-01 :aspect activity; umr-choice :op2 have-org-role-92; have-org-role-92; have-org-role-92 :ARG1 者; have-org-role-92 :ARG2 网络; have-org-role-92 :ARG3 成员; have-org-role-92 :aspect state; 浮现-01 :ARG1 情报; 声称-01 :ARG1 回-01; 声称-01 :aspect state ... (1 more)
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: 回来-01 :ARG1 country; 联系-02 :ARG1 country; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; country; country :name name
  you have, the gold does not: have-org-role-91 :aspect state; 回来-01 :ARG1 individual-person; 回来-01 :source country; 联系-02 :ARG0 individual-person; 联系-02 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: have-rel-role-91 :ARG3 父亲; have-rel-role-91; have-rel-role-91 :ARG2 者; have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 者
  you have, the gold does not: have-rel-role-92 :ARG3 父亲; have-rel-role-92; have-rel-role-92 :ARG2 者; have-rel-role-92 :aspect state; have-rel-role-92 :ARG3 弟弟; have-rel-role-92; have-rel-role-92 :ARG2 者; have-rel-role-92 :aspect state
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 接触-01 :aspect performance; 熟知-01 :ARG1 计划-01; 计划-01; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 爆炸-01; 爆炸-01 :aspect performance; 案 :place sports-facility; sports-facility; sports-facility :name name; 计划-01 :aspect performance
  you have, the gold does not: 接触-01 :aspect habitual; 熟知-01 :ARG1 计划; 计划; 计划 :topic event; event; event :name name; name :op3 "爆炸案"
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 图片 :mod 残片; 残片 :part 装置; 爆炸-01 :ARG0 装置; 爆炸-01; 爆炸-01 :aspect process; 显示-01 :ARG1 藏-01; 藏-01 :ARG1 容器; 藏-01 :aspect performance; 藏-01 :place or; or :op1 中; 中 :op1 夹克衫; or :op2 中; 中; 中 :op1 背包 ... (1 more)
  you have, the gold does not: 图片 :topic 残片; 装置 :part 残片; 装置 :mod 爆炸; 爆炸; 显示-01 :ARG1 and; and; and :op1 藏-01; and :op2 藏-01; 藏-01 :ARG1 炸药; 藏-01 :place 中; 中 :op1 or; or :op1 夹克衫; or :op2 背包; 藏-01 :aspect state ... (1 more)
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; 受害-01 :aspect performance; have-location-91 :ARG1 周围; have-location-91 :temporal 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument
  you have, the gold does not: have-place-91; have-place-91 :ARG1 者; 受害-01 :aspect state; have-place-91 :ARG2 周围; have-place-91 :temporal 事发-01; have-place-91 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: 掀翻-00 :ARG0 冲击力; 冲击力 :mod 爆炸; 进入-01 :medium 大门; 进入-01 :ARG1 竞技场; 竞技场; 进入-01 :aspect process; 暗示-01 :ARG0 and; 爆炸-01 :ARG0 装置; 爆炸-01 :aspect process; 藏-01 :aspect performance; 推向-01 :ARG0 装置; 爆炸-01
  you have, the gold does not: 掀翻-00 :cause 冲击力; 冲击力 :mod 爆炸-01; 进入-01 :ARG0 大门; 进入-01 :ARG1 sports-facility; sports-facility; sports-facility :name name; name; name :op1 "竞技场"; 进入-01 :aspect performance; and :op3 暗示-01; 装置 :mod 爆炸; 藏-01 :aspect state
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: and :op1 表示-01; 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG1 愤怒-01; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 信息 :subtraction 名字; 交给-01 :ARG1 and; 交给-01 :ARG2 and; and :op1 部门; 部门; 部门 :mod 情报; 情报; 部门 :place country ... (29 more)
  you have, the gold does not: have-org-role-91 :aspect state; and :op1 愤怒-01; 愤怒-01 :ARG1 泄露-01; 信息 :mod 其他; 其他; 交给-01 :ARG1 信息; 交给-01 :ARG2 情报部门; 情报部门; 情报部门 :mod and; and :op1 country; and :op2 country; temporal-quantity :temporal 后; 后; 后 :op1 案发-01 ... (12 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 泄露-01 :aspect process; 继续-01 :aspect activity
  you have, the gold does not: 泄露-01 :aspect performance; 继续-01 :aspect endeavor
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 认为-02 :ARG1 行为; 行为 :mod 背叛-01; 背叛-01; 背叛-01 :ARG0 官员; 背叛-01 :aspect performance; 背叛-01 :quote s32i2; s32i2; 认为-02 :ARG2 不利-01; 不利-01 :ARG1 成功-01; 成功-01; 成功-01 :ARG0 行动-01; 行动-01; 行动-01 :mod 调查-01; 调查-01 ... (23 more)
  you have, the gold does not: 认为-02 :ARG1 不利-01; 不利-01 :ARG0 行为; 行为 :mod 背叛; 背叛; 行为 :possessor 官员; have-org-role-91 :aspect state; 不利-01 :ARG1 取得-01; 取得-01; 取得-01 :ARG0 行动; 行动; 行动 :mod 国际; 行动 :mod 调查; 调查; 取得-01 :ARG1 成功 ... (22 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: and :op1 政府; 政府; 政府 :place country; 愤怒-01 :quote 报道-01; 表示-01 :temporal 后; 报纸 :place country; 照片 :topic 爆炸案; 爆炸案; 爆炸案 :place city; city; city :name name; 照片 :mod 现场; 展示-01 :quote 报道-01; 表示-01 :quote 报道-01 ... (43 more)
  you have, the gold does not: and :op1 government-organization; name :op1 "政府"; government-organization :mod country; 愤怒-01 :temporal 后; 报纸 :mod country; 照片 :topic 现场; 现场 :mod event; event; event :name name; name :op2 "爆炸案"; 表示-01 :quote 称-02; 警察 :mod 反恐; 反恐; 摧毁-01 :ARG0 泄露-01 ... (34 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 可疑-01 :ARG0 物品; 可疑-01; 可疑-01 :aspect state; 物品 :place park; consecutive :op2 出动-01; 控制-01 :ARG0 小组; 控制-01; 控制-01 :ARG1 爆炸-01; 爆炸-01; 爆炸-01 :aspect process; 控制-01 :aspect activity
  you have, the gold does not: and; and :op1 发现-01; 物品 :mod 可疑; 可疑; 发现-01 :place park; and :op2 出动-01; 小组 :mod 控制; 控制; 控制 :mod 爆炸; 爆炸
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 遗留-01 :ARG2 现场
  you have, the gold does not: 遗留-01 :place 现场
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: and :op2 公司; 公司; 公司 :mod 出租车; 出租车; 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会
  you have, the gold does not: and :op2 出租车公司; 出租车公司; 滞留-01 :ARG1 民众; 滞留-01 :place 演唱会
Sentence 37 (事发 后 ， 许多 父母 和 孩子 在 演唱会 中 走散 。)
  the gold has, you do not: 父母 :quant 许多; 孩子 :quant 许多
  you have, the gold does not: and :mod 许多
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: 酒店 :place 附近; 走失-00 :ARG0 儿童; 走失-00 :aspect state; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 庇护-01 :aspect performance; 带到-01 :ARG1 父母; 父母; 父母 :refer-number plural; 认领-00 :ARG0 父母; 认领-00 :aspect performance
  you have, the gold does not: 酒店 :mod 附近; 走失-00 :ARG1 儿童; 走失-00 :aspect performance; 庇护-01 :aspect state; 带到-01 :ARG1 父母们; 父母们; 认领-00 :ARG0 父母们; 认领-00 :aspect process
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name :op1 "曼彻斯特"; 下方 :op1 竞技场; 竞技场; 地处-01 :mod 部分; 服务-01 :aspect process ... (6 more)
  you have, the gold does not: and; and :op1 暂停-01; 暂停-01 :ARG0 station; name :op1 "曼彻斯特维多利亚站"; station :quant 部分; sports-facility :part 下方; sports-facility; sports-facility :name name; name :op1 "竞技场"; 暂停-01 :ARG1 服务; 服务; 暂停-01 :aspect performance; and :op2 疏散-01; and :op3 继续-01 ... (5 more)
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; consecutive :op2 主持-01; 主持-01 :ARG1 委员会; 委员会; 委员会 :topic 情况; 情况; 情况 :manner 紧急; 紧急; 情况 :mod 民事; 民事
  you have, the gold does not: and; and :op1 称-01; have-org-role-91 :aspect state; and :op2 主持-01; 主持-01 :ARG1 organization; organization; organization :name name; name; name :op1 "民事紧急情况委员会"
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 行为 :quote 称-01; consecutive :op2 致敬-01; 受害-01 :aspect performance
  you have, the gold does not: and :op1 称-01; and :op2 致敬-01; and; 受害-01 :aspect state
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 举行-01 :place park; park; park :name name; name :op1 "阿尔伯特"; name :op2 "广场"; 举行-01 :aspect performance; 举行-01 :quote 宣布-01
  you have, the gold does not: 举行-01 :place facility; facility; facility :name name; name :op1 "阿尔伯特广场"; 举行-01 :aspect process
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state; 暂停-01 :quote 宣布-01
  you have, the gold does not: 暂停-01 :ARG0 党派; 暂停-01 :ARG1 活动; 活动 :mod 竞选-01; 竞选-01; 竞选-01 :aspect activity; 活动 :topic 大选; 大选 :place country; 大选 :temporal date-entity; 暂停-01 :aspect performance
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 人; 人 :refer-number plural; 影响-01 :ARG1 人; 影响-01 :quote 表达-01
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91 :aspect state; 表达-01 :ARG2 人们; 人们; 影响-01 :ARG1 人们
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 专栏 :topic 政治; 事发-01 :ARG0 implicit-argument; implicit-argument; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案; 解决-01; 解决-01 :aspect process; 解决-01 :quote 发表-01; 寻找-01 :aspect activity; 寻找-01 :quote 发表-01; 需要-01 :aspect state; 需要-01 :quote 发表-01 ... (24 more)
  you have, the gold does not: 专栏 :mod 政治; 推特 :mod 这条; 这条; 推特 :possessor 作家; 称-02 :ARG1 需要-02; 需要-02; 需要-02 :ARG0 作家; 需要-02 :ARG2 寻找-01; 寻找-01 :ARG0 作家; 方案 :mod 解决; 解决; 寻找-01 :aspect process; 需要-02 :aspect state; 认为-02 :ARG1 exist-91 ... (14 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: 仪式 :manner 默哀-01; 举办-01 :purpose 此; 开赛-01 :ARG0 game; implicit-predicate :ARG1 game; implicit-predicate; implicit-predicate :ARG0 and; 球会 :place 当地; name :op2 "阿贾克斯"; 措施 :place 周边; identity-91 :ARG1 措施; identity-91; identity-91 :ARG2 防护-01; 防护-01; 防护-01 :aspect performance ... (37 more)
  you have, the gold does not: 仪式 :mod 默哀-01; 举办-01 :reason thing; thing; thing :refer-person 3rd; thing :refer-number singular; 开赛-01 :ARG0 and; 球会 :mod 当地; name :op1 "阿贾克斯"; sports-organization :place country; 开赛-01 :place game; country; country :name name; 措施 :mod 安全; 措施 :mod 防护 ... (9 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 庆祝-01; 庆祝-01 :aspect process; 游行-01 :aspect process; 顺利-01 :ARG0 sports-organization; thing :refer-number singular; thing :refer-person 3rd; 声明-01 :mod 也; 也; 乐团 :place 当地; 当地 :op1 country; 出席-01 :ARG1 演出-01 ... (25 more)
  you have, the gold does not: 仪式 :mod 庆祝; 庆祝; 仪式 :mod 游行; 游行; 乐团 :mod 当地; 乐团 :place country; 出席-01 :ARG1 演出; 演出; 演出 :mod 开幕; 开幕; 事件 :mod 爆炸; 爆炸; 表示-01 :ARG0 乐团; 表示-01 :ARG1 identity-91 ... (2 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: 献给-01 :ARG0 球会; 球会; 捐出-01 :ARG0 and; and :op1 sports-organization; name :op1 "同城"; name :op2 "劲旅"; name :op3 "曼彻斯特城"; name :op4 "足球"; name :op5 "俱乐部"; and :op2 sports-organization; 基金 :mod 救助-01; 救助-01; 捐出-01 :mod 亦; 亦 ... (19 more)
  you have, the gold does not: 献给-01 :ARG0 sports-organization; 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; sports-organization :mod 劲旅; 劲旅; 劲旅 :mod 同城; 同城; 捐出-01 :companion sports-organization; 捐出-01 :manner 联手; 联手; 基金 :mod 救助; 救助 ... (16 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; have-org-role-91 :ARG3 教练; 教练; 教练 :mod 总; 总; identity-91 :ARG1 事件; identity-91 :ARG2 爆炸案; 震惊-01 :mod 相当; 相当; have-reason-91 :ARG2 参与-01; 参与-01 :ARG0 person ... (46 more)
  you have, the gold does not: and :op1 震惊-01; have-org-role-91 :ARG3 总教练; 总教练; have-org-role-91 :aspect state; 事件 :mod 爆炸案; 震惊-01 :reason 参与-01; 参与-01 :ARG0 妻儿; 妻儿 :possessor individual-person; 演唱会 :possessor individual-person; and :op2 表态-01; 表态-01 :ARG0 球团; 球团; 问题 :mod 相关; 相关 ... (31 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and :op1 取消-01; 拿下-01 :ARG1 冠军; 冠军; 冠军 :mod 总; 总; 拿下-01 :place game; 决赛 :part 球队; 球队 :refer-number plural; 庆祝-01 :ARG1 夺冠-01; 夺冠-01; 活动 :manner 游街-01; 游街-01; 预定-01 :ARG1 活动; 预定-01 ... (28 more)
  you have, the gold does not: and :op1 拿下-01; 球队 :mod 决赛; 拿下-01 :ARG1 总冠军; 总冠军; 总冠军 :topic league; league; league :name name; and :op2 取消-01; 庆祝-01 :aspect activity; 活动 :mod 游街; 游街; 活动 :mod 夺冠; 夺冠; 取消-01 :reason 突发事件 ... (17 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: 活动 :manner 直播-01; 直播-01 :aspect process; identity-91 :ARG1 sports-facility; identity-91; identity-91 :ARG2 主场; 主场; 主场 :possessor sports-organization; 原订-01 :ARG1 举办-01; 原订-01; 原订-01 :aspect state; 举办-01 :aspect process; 因素 :topic 安全
  you have, the gold does not: identity-91 :aspect state; 活动 :mod 直播-01; 直播-01 :aspect activity; 举办-01 :aspect performance; 因素 :mod 安全
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: event :place 场地; event; event :name name; name :op1 "2017"; name :op2 "年"; name :op3 "欧洲"; name :op4 "冠军"; name :op5 "联赛"; name :op6 "决赛"; 成为-01 :ARG2 比赛; 比赛; 比赛 :mod 足球; 足球; 比赛 :ord ordinal-entity ... (12 more)
  you have, the gold does not: 场地 :possessor game; game; game :name name; name :op1 "欧洲"; name :op2 "冠军"; name :op3 "联赛"; name :op4 "决赛"; game :temporal date-entity; date-entity; date-entity :year 2017; identity-91 :aspect state; 成为-01 :ARG2 足球比赛; 足球比赛; 足球比赛 :ord ordinal-entity ... (7 more)
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 碎-01 :ARG0 心; 碎-01 :aspect state; 抱歉-01 :quote 写道-01; 说-01 :quote 写道-01; 写道-01 :temporal implicit-argument; implicit-argument; implicit-argument :op1 temporal-quantity; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :modal-strength full-affirmative
  you have, the gold does not: individual-person :mod 本人; 本人; 碎-01 :ARG1 心; 碎-01 :aspect performance; 觉得-01 :ARG0 individual-person; 抱歉-01 :ARG0 individual-person; 觉得-01 :quote 写道-01; 不知-01 :quote 写道-01; 写道-01 :temporal temporal-quantity
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: 确定-01 :ARG1 公司; 公司; 公司 :mod 唱片; 唱片; 确定-01 :ARG2 取消-01; 取消-01 :ARG1 演出-01; 演出-01; 演出-01 :ARG1 场次; 场次; 场次 :part event; event; event :name name; name :op1 "危险"; name :op2 "尤物" ... (20 more)
  you have, the gold does not: 确定-01 :ARG0 唱片公司; 唱片公司; 确定-01 :ARG1 取消-01; 取消-01 :ARG0 唱片公司; 取消-01 :ARG1 危险尤物世界巡回欧洲场次演出; 危险尤物世界巡回欧洲场次演出; 确定-01 :aspect performance; 让-02 :ARG0 唱片公司; 让-02 :ARG2 返回-01; 返回-01 :ARG1 individual-person; 返回-01 :ARG2 家; country :part state; 返回-01 :temporal 先; 返回-01 :purpose 休息-01 ... (1 more)
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 搭乘-01 :temporal date-entity; date-entity; date-entity :timezone 下午; date-entity :day 翌日; and :op2 抵-02; 抵-02; 抵-02 :ARG0 individual-person; 抵-02 :ARG1 state; 抵-02 :aspect performance; and :op3 have-mod-91; and :op4 have-mod-91
  you have, the gold does not: 抵-01 :ARG0 individual-person; 抵-01; 抵-01 :ARG1 state; 抵-01 :manner 搭乘-01; 抵-01 :temporal 翌日; 翌日 :temporal 下午; 抵-01 :aspect performance; 拍到-01 :ARG1 and; and :op1 have-mod-91; and :op2 have-mod-91
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 声明-01 :ARG1 and; and :op1 愿意-01; 愿意-01 :ARG1 支付-01; 支付-01 :ARG1 费用; 费用; 费用 :mod 丧葬; 丧葬; 丧葬 :mod 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01; 粉丝 :mod 所有; 支付-01 :quote 声明-01; 愿意-01 :quote 声明-01; 追思-01 :ARG1 粉丝 ... (7 more)
  you have, the gold does not: 声明-01 :ARG1 愿意-01; 愿意-01 :ARG1 and; and :op1 支付-01; 支付-01 :ARG0 individual-person; 支付-01 :ARG1 用; 用; 用 :mod 丧葬费; 丧葬费; 用 :possessor 粉丝; 粉丝 :quant 所有; 遇难-01 :aspect performance; 举办-01 :ARG0 individual-person; 举办-01 :aspect process; 发表-01 :temporal temporal-quantity ... (1 more)
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 宣布-01 :ARG0 公司; 公司; 公司 :mod 唱片; 唱片; 宣布-01 :ARG1 照常-01; 照常-01; 照常-01 :ARG0 举行-01; and; 国家 :mod continent; name :op1 "欧洲"; 演唱会 :mod 部分; 巡回-01 :ARG1 continent; continent ... (7 more)
  you have, the gold does not: 宣布-01 :ARG0 唱片公司; 唱片公司; 宣布-01 :ARG1 举行-01; 国家 :mod 欧洲; 欧洲; 国家 :quant 部分; 巡回-01 :place continent; 巡回-01 :aspect habitual; 举行-01 :manner 照常; 照常
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01 :ARG1 地; 地; 发生-01 :place 地; 发生-01; 发生-01 :ARG0 事故; 事故; 发生-01 :aspect performance; 发生-01 :quote 宣布-01; identity-91 :ARG1 地; city :mod country; 重返-01 :aspect performance ... (12 more)
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 重返-01 :ARG1 事故发生地; 事故发生地; identity-91 :ARG1 事故发生地; country :part city; identity-91 :aspect state; 重返-01 :purpose 举行-01; 举行-01 :ARG1 show; show; show :name name; name :op1 "One"; name :op2 "Love"; name :op3 "Manchester"; identity-91 :ARG1 show ... (8 more)
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: name :op2 "特拉福德"; name :op3 "板球场"; 举行-01 :aspect performance; 举行-01 :quote 宣布-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :quote 宣布-01; 包括-01 :quote 宣布-01; 募得-01 :ARG1 资金; 募得-01; 募得-01 :aspect performance; 募得-01 :quote 宣布-01 ... (2 more)
  you have, the gold does not: 宣布-01 :ARG0 implicit-argument; implicit-argument; name :op2 "特拉福德板"; name :op3 "球场"; 举行-01 :aspect process; 演出-01 :manner 共同; 共同; 募-01 :ARG1 资金; 募-01; 募-01 :aspect performance; monetary-quantity :quant 2500000
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: 领导人 :mod 国; 政府 :mod 国
  you have, the gold does not: 领导人 :part 国; 政府 :part 国; 包括-01 :ARG0 国
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (author :full-affirmative 爆炸-01(s2)); (演唱会(s1) :same-entity 演唱会(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (爆炸-01(s2) :same-event 爆炸-01(s3)); (演唱会(s2) :same-entity show(s3)); (爆炸-01(s3) :same-event 事发-01(s4)); (事发-01(s4) :after 宣布-01(s5)); (认定-02(s5) :before 攻击-01(s5)); (攻击-01(s5) :overlap 自杀-01(s5)); (author :full-affirmative 自杀-01(s5)); (事发-01(s4) :same-event 攻击-01(s5)); (document-creation-time :after identity-91(s6)); (袭击-01(s6) :after 死-01(s6)); (袭击-01(s6) :after 伤-01(s6)); (袭击-01(s6) :after have-degree-91(s6)); (author :full-affirmative 死-01(s6)); (author :full-affirmative 伤-01(s6)); (事件(s5) :same-event 袭击-01(s6)); (事件(s5) :same-event 袭击-01(s6)); (身亡-01(s7) :before 爆炸-01(s7)); (袭击-01(s6) :after 声称-01(s7)) ... (441 more)
  you have, the gold does not: (举行-01(s1) :overlap identity-91(s1)); (date-entity(s2) :overlap 发生爆炸-00(s2)); (发生爆炸-00(s2) :overlap 临近-01(s2)); (发生爆炸-00(s2) :before 死亡-01(s2)); (发生爆炸-00(s2) :before 伤-01(s2)); (author :full-affirmative 发生爆炸-00(s2)); (演唱会(s1) :same-event 演唱会(s2)); (date-entity(s3) :overlap 发生爆炸-00(s3)); (发生爆炸-00(s3) :overlap 临近-01(s3)); (author :full-affirmative 发生爆炸-00(s3)); (发生爆炸-00(s2) :same-event 发生爆炸-00(s3)); (演唱会(s2) :same-event show(s3)); (sports-facility(s1) :same-entity 体育场(s3)); (发生爆炸-00(s3) :same-event 事发-01(s4)); (document-creation-time :before 宣布-01(s5)); (宣布-01(s5) :overlap 袭击-01(s5)); (认定-02(s5) :overlap 攻击-01(s5)); (author :full-affirmative 袭击-01(s5)); (document-creation-time :before identity-91(s6)); (袭击-01(s6) :overlap have-degree-91(s6)); (袭击-01(s6) :overlap 惨重-01(s6)); (date-entity(s6) :overlap 策动-01(s6)); (author :full-affirmative 惨重-01(s6)); (事件(s5) :same-event 这(s6)); (袭击-01(s5) :same-event 袭击-01(s6)); (document-creation-time :before 声称-01(s7)); (身亡-01(s7) :overlap 爆炸-01(s7)); (author :full-affirmative 爆炸-01(s7)) ... (290 more)

### Differences between run 2 and the gold

Sentence 1 (2017 年 5 月 22 日 ， 美国 歌手 亚莉安娜 · 格兰德 在 英国 曼彻斯特 竞技场 举行 演唱会 ；)
  the gold has, you do not: name :op2 "曼彻斯特"; name :op3 "竞技场"
  you have, the gold does not: name :op1 "曼彻斯特"; name :op2 "竞技场"; sports-facility :place country; country; country :name name; name
Sentence 2 (演唱会 临近 尾声 ， 当地 时间 22 : 33 分 发生爆炸 ， 致使 23 人 死亡 119 人伤 。)
  the gold has, you do not: 爆炸-01; 爆炸-01 :temporal 临近-01; 临近-01 :aspect state; 爆炸-01 :temporal date-entity; and :cause 爆炸-01; 爆炸-01 :aspect performance
  you have, the gold does not: 发生爆炸-00; 发生爆炸-00 :temporal 临近-01; 临近-01 :aspect process; 发生爆炸-00 :temporal date-entity; and :cause 发生爆炸-00; 发生爆炸-00 :aspect performance
Sentence 3 (当晚 22 点 33 分 ， 格兰德 的 “ 危险 女人 ” 巡回 演唱会 临近 尾声 ， 体育场 区域 发生爆炸 。)
  the gold has, you do not: 爆炸-01; 爆炸-01 :place 区域; 爆炸-01 :temporal 临近-01; implicit-predicate :ARG1 show; implicit-predicate; implicit-predicate :ARG0 individual-person; 临近-01 :aspect state; 爆炸-01 :temporal date-entity; 爆炸-01 :aspect performance
  you have, the gold does not: 发生爆炸-00; 发生爆炸-00 :place 区域; 发生爆炸-00 :temporal 临近-01; show :possessor individual-person; 临近-01 :aspect process; 发生爆炸-00 :temporal date-entity; 发生爆炸-00 :aspect performance
Sentence 4 (现场 观众 多达 21000 人 ， 事发 时 大批 人士 正在 离开 体育场 ， 聚集 在 大堂 购买 纪念品 。)
  the gold has, you do not: 观众 :place 现场; 达-01 :ARG1 人; 人; 人 :quant 21000; 事发-01 :ARG0 implicit-argument; implicit-argument; 聚集-01 :ARG1 大堂; 购买-01 :aspect activity
  you have, the gold does not: 观众 :mod 现场; 达-01 :ARG1 21000; 聚集-01 :place 大堂; 购买-01 :ARG0 人士; 购买-01 :aspect process
Sentence 5 (大 曼彻斯特 警察 宣布 事件 为 恐怖 袭击 ， 认定 其 为 自杀 攻击 。)
  the gold has, you do not: 认定-02 :ARG2 攻击-01; 攻击-01; 攻击-01 :manner 自杀-01; 自杀-01; 自杀-01 :aspect performance; 攻击-01 :aspect performance
  you have, the gold does not: 认定-02 :ARG2 攻击; 攻击; 攻击 :mod 自杀; 自杀
Sentence 6 (这 是 自 伦敦 七七 爆炸案 以来 英国 死伤 最 惨重 的 恐怖 袭击 ， 也 是 曼彻斯特 自 临时派 爱尔兰 共和军 1996 年 策动 爆炸案 以来 )
  the gold has, you do not: identity-91 :ARG1 thing; thing; thing :refer-number singular; identity-91 :ARG2 袭击-01; 袭击-01; 袭击-01 :mod 恐怖; and :place 袭击-01; and; and :op1 死-01; 死-01; 死-01 :aspect state; and :op2 伤-01; 伤-01; 伤-01 :aspect state ... (14 more)
  you have, the gold does not: identity-91 :ARG1 这; 这; identity-91 :ARG2 袭击; 袭击; 袭击 :mod 恐怖; 袭击 :mod 死伤; 死伤; 袭击 :place country; have-degree-91 :ARG1 袭击; have-degree-91 :ARG2 惨重; 惨重; identity-91 :ARG1 这; identity-91 :ARG2 袭击; 袭击 ... (6 more)
Sentence 7 (警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。)
  the gold has, you do not: 身亡-01 :reason 爆炸-01
  you have, the gold does not: 身亡-01 :temporal 爆炸-01; 爆炸-01 :aspect performance; 身亡-01 :quote 声称-01; 受伤-01 :quote 声称-01
Sentence 9 (西北 救护车 服务 派遣 60 辆 救护车 赶往 现场 ， 护送 59 人 到 当地 医院 并 在 现场 救治 轻伤 者 ， 伤者 中 有 12 人 是 16 )
  the gold has, you do not: 赶往-01 :ARG0 s9x4; s9x4; 护送-01 :ARG0 救护车; 医院 :place 当地; 救治-01 :ARG0 救护车; 救治-01 :aspect endeavor; 伤-01 :aspect performance; 者 :refer-number plural; 以下 :op1 16
  you have, the gold does not: 赶往-01 :ARG0 救护车; 护送-01 :ARG0 organization; 医院 :mod 当地; 救治-01 :ARG0 organization; 救治-01 :aspect performance; 伤-01 :aspect state; 以下 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 16; temporal-quantity :unit 岁; 岁
Sentence 10 (歌手 格兰德 并未 在 事件 中 受伤 。)
  you have, the gold does not: identity-91 :aspect state
Sentence 11 (警方 认定 袭击者 是 22 岁 的 英国 籍 中东 裔 移民 萨尔曼 · 拉马丹 · 阿比迪 ， 他 已 引起 情报 部门 注意 。)
  the gold has, you do not: 认定-02; 认定-02 :ARG0 警方; 认定-02 :ARG1 者; 认定-02 :ARG2 individual-person; 移民 :age 22; identity-91 :mod 籍; 引起-01 :mod 已; 已; 认定-02 :aspect performance
  you have, the gold does not: and; and :op1 认定-01; 认定-01; 认定-01 :ARG0 警方; 认定-01 :ARG1 identity-91; identity-91 :ARG1 者; identity-91 :ARG2 individual-person; individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 22; temporal-quantity :unit 岁; 岁; identity-91; 移民 :mod 籍 ... (3 more)
Sentence 12 (1994 年 ， 他 出生 在 曼彻斯特 南部 一个 利比亚 穆斯林 家庭 ， 在 华里区 长大 ， 住在 法尔洛菲德 ， 萨尔曼 和 他 的 弟兄 常 去 迪)
  the gold has, you do not: 出生-01 :ARG0 person; person :refer-number singular; 家庭 :unit 个; 个; 长大-01 :ARG0 person; 住-01 :ARG0 person; 住-01 :ARG1 city-district; and :op4 and; and :op1 去-01; and; and :op2 礼拜-00; 父亲 :possessor and; identity-91 :ARG1 父亲; identity-91 ... (5 more)
  you have, the gold does not: 出生-01 :ARG0 individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 长大-01 :ARG0 individual-person; 住-01 :ARG0 individual-person; 住-01 :place city-district; and :op4 去-01; 去-01 :frequency 常; 常; 去-01 :purpose 礼拜-00; 父亲 :mod 保安; 父亲 :possessor person; person :refer-number plural; 常客 :place religious-organization
Sentence 13 (但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”)
  the gold has, you do not: 礼拜-00 :place 寺; 知道-01 :ARG1 umr-unknown; identity-91 :ARG1 umr-unknown; identity-91 :ARG2 person; 见-01 :mod 都; 都
  you have, the gold does not: 者 :part 寺; 知道-01 :ARG1 identity-91; identity-91 :ARG1 person; identity-91 :ARG2 umr-unknown
Sentence 14 (阿比迪 加入 黑帮 ， 近年 来 变成 激进 分子 。)
  the gold has, you do not: 变成-01 :ARG0 individual-person; 激进 :aspect state
  you have, the gold does not: 变成-01 :ARG1 individual-person
Sentence 15 (2015 年 ， 清真寺 曾 就 支持 反恐 和 生命 尊严 布告 ， 阿比迪 当时 的 抱怨 震惊 了 负责人 ， 且 他 在 布告 后 继续 展现 出 “ )
  the gold has, you do not: consecutive; consecutive :op1 布告-00; 布告-00 :topic and; and :op1 支持-01; 支持-01 :ARG1 反-01; consecutive :op2 震惊-01; consecutive :op3 继续-01; 展现-01 :aspect performance; 布告-00; 布告-00 :aspect performance
  you have, the gold does not: and :op1 布告-00; 布告-00 :ARG1 支持-01; 支持-01 :ARG0 清真寺; 支持-01 :ARG1 and; and; and :op1 反-01; 反-01 :aspect state; 支持-01 :aspect state; and :op2 震惊-01; 负责-01 :aspect state; and :op3 继续-01; 展现-01 :aspect process
Sentence 16 (2014 年 ， 阿比迪 就读 于 索尔福德 大学 ， 学习 工商 管理 ， 后 被 开除 。)
  the gold has, you do not: 就读-01 :ARG1 school; school; school :name name; 学习-01 :temporal date-entity; 开除-01 :ARG0 school
  you have, the gold does not: 就读-01 :place university; university; university :name name; 就读-01 :aspect activity; 学习-01 :aspect activity; 开除-01 :aspect performance
Sentence 18 (阿贝迪 在 法尔洛菲德 的 住处 成为 警察 调查 的 重点 。 武装 警察 利用 遥控 炸药 破门 进入 房屋 。)
  the gold has, you do not: 成为-01 :ARG0 住处; 成为-01 :ARG1 重点; 调查-01 :topic 重点
  you have, the gold does not: 成为-01 :ARG1 住处; 成为-01 :ARG2 重点; 重点 :mod 调查-01; 遥控-01 :aspect state
Sentence 19 (阿贝迪 23 岁 的 哥哥 伊斯梅尔 在 曼彻斯特 南部 被捕 ， 他 与 袭击 案 存在 关联 。)
  the gold has, you do not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 哥哥; 哥哥 :age 23; have-rel-role-91 :ARG4 哥哥; have-rel-role-91; have-rel-role-91 :ARG1 individual-person; identity-91 :aspect state; and :op2 关联-01; 关联-01; 关联-01 :ARG1 袭击案; 关联-01 :aspect state
  you have, the gold does not: individual-person :age temporal-quantity; temporal-quantity; temporal-quantity :quant 23; temporal-quantity :unit 岁; 岁; have-rel-role-92 :ARG1 individual-person; have-rel-role-92; have-rel-role-92 :ARG2 individual-person; have-rel-role-92 :ARG3 哥哥; have-rel-role-92 :aspect state; and :op2 有-03; 有-03; 有-03 :ARG0 and; and ... (5 more)
Sentence 20 (警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 )
  the gold has, you do not: 行动-01 :aspect activity; 展开-01 :place 地点; 展开-01 :mod 还; 还; 者 :part 网络; 支援-01 :aspect habitual
  you have, the gold does not: 行动-01 :place 地点; 行动-01 :aspect performance; 网络 :possessor 者; 支援-01 :aspect state
Sentence 21 (一位 穆斯林 社区 工作 人员 报称 五年 前 他们 曾 警告 过 英国人 ， 萨尔曼 曾 发表 “ 声援 恐怖 分子 ” 的 言论 。)
  the gold has, you do not: 工作-01 :place 社区; 称-02 :ARG0 人员; 称-02 :ARG1 警告-01; 警告-01 :ARG1 人; 人; 人 :refer-number plural; 人 :place country; country; country :name name; name :op1 "英国"; 称-02 :ARG2 发表-01; name; 发表-01 :ARG3 声援-01
  you have, the gold does not: 人员 :place 社区; 称-02 :ARG1 and; and; and :op1 警告-01; 警告-01 :ARG2 英国人; 英国人; 警告-01 :quote 称-02; and :op2 发表-01; 言论 :topic 声援-01; 声援-01 :aspect process; 发表-01 :quote 称-02; 称-02 :aspect performance
Sentence 22 (声称 他 最近 可能 回过 叙利亚 的 情报 浮现 后 ， 情报 机关 试图 确定 袭击者 是否 单独 行事 ， 还是 恐怖 主义 网络 的 成员 。)
  the gold has, you do not: 行事-01 :mod 单独; 行事-01 :aspect performance; umr-choice :op2 have-role-91; have-role-91; have-role-91 :ARG1 者; have-role-91 :ARG2 成员; 网络 :part 成员; 回-01 :ARG0 person; person; person :refer-number singular; person :refer-person 3rd; 回-01 :quote 声称-01; 声称-01 :aspect performance; 试图-01 :aspect performance
  you have, the gold does not: 回-01 :ARG0 者; 声称-01 :aspect state; 行事-01 :manner 单独; 行事-01 :aspect activity; umr-choice :op2 have-org-role-92; have-org-role-92; have-org-role-92 :ARG1 者; have-org-role-92 :ARG2 网络; have-org-role-92 :ARG3 成员; have-org-role-92 :aspect state; 试图-01 :aspect endeavor
Sentence 23 (法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。)
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 government-organization; have-org-role-91 :ARG3 部长; 回来-01 :ARG1 country; 联系-02 :ARG1 country; 证实-01 :quote 告诉-01; 联系-02 :ARG1 individual-person; country; country :name name
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 government-organization; have-org-role-92 :ARG3 部长; have-org-role-92 :aspect state; 回来-01 :ARG0 individual-person; 回来-01 :source country; 联系-02 :ARG0 individual-person; 联系-02 :ARG1 armed-organization; armed-organization; armed-organization :name name
Sentence 24 (袭击者 的 父亲 和 他 的 弟弟 于 5 月 23 日 和 24 日 分别 被 叙利亚 当局 逮捕 。)
  the gold has, you do not: have-rel-role-91 :ARG3 父亲; have-rel-role-91; have-rel-role-91 :ARG2 者; have-rel-role-91 :ARG3 弟弟; have-rel-role-91; have-rel-role-91 :ARG2 者
  you have, the gold does not: have-rel-role-92 :ARG3 父亲; have-rel-role-92; have-rel-role-92 :ARG2 者; have-rel-role-92 :aspect state; 弟弟 :possessor 者
Sentence 25 (弟弟 怀疑 在 叙利亚 策划 袭击 ， 频繁 接触 萨尔曼 并 熟知 曼彻斯特 竞技场 爆炸案 计划 。)
  the gold has, you do not: 策划-01 :aspect performance; 接触-01 :aspect performance; 计划-01 :ARG2 案; 案; 案 :mod 爆炸-01; 爆炸-01; 爆炸-01 :aspect performance; 案 :place sports-facility; 计划-01 :aspect performance
  you have, the gold does not: 策划-01 :aspect activity; 接触-01 :aspect activity; 计划-01 :ARG1 爆炸案; 爆炸案; 爆炸案 :place sports-facility; 计划-01 :aspect process
Sentence 26 (《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。)
  the gold has, you do not: 图片 :mod 残片; 残片 :part 装置; 爆炸-01 :ARG0 装置; 爆炸-01; 爆炸-01 :aspect process; 显示-01 :ARG1 藏-01; 藏-01 :place 中; 中; 中 :op1 容器; 藏-01 :ARG1 容器; 藏-01; 藏-01 :aspect performance; or :op1 中; 中 ... (5 more)
  you have, the gold does not: 图片 :topic 残片; 装置 :part 残片; 装置 :mod 爆炸; 爆炸; 显示-01 :ARG1 and; and; and :op1 藏于-01; 藏于-01; 藏于-01 :ARG1 炸药; 藏于-01 :place 容器; 藏于-01 :aspect state; and :op2 藏-01; or :op1 夹克衫; or :op2 背包 ... (1 more)
Sentence 27 (事发 时 大多数 受害者 就 在 袭击者 周围 。)
  the gold has, you do not: have-location-91; have-location-91 :ARG0 者; 受害-01 :aspect performance; have-location-91 :ARG1 周围; have-location-91 :temporal 事发-01; 事发-01 :ARG0 implicit-argument; implicit-argument
  you have, the gold does not: have-place-91; have-place-91 :ARG1 者; 受害-01 :aspect state; have-place-91 :ARG2 周围; have-place-91 :temporal 事发-01; have-place-91 :aspect state
Sentence 28 (袭击者 身躯 被 爆炸 的 冲击力 掀翻 ， 穿透 了 进入 竞技场 的 大门 ， 暗示 爆炸 装置 可能 藏于 背包 中 ， 在 爆炸 时 把 他 推向 前 )
  the gold has, you do not: 掀翻-00 :ARG0 冲击力; 冲击力 :mod 爆炸; 穿透-00 :ARG1 大门; 大门; 进入-01 :medium 大门; 进入-01 :aspect process; 暗示-01 :ARG0 and; and :op1 藏-01; 藏-01; 藏-01 :ARG1 装置; 爆炸-01 :ARG0 装置; 爆炸-01 :aspect process; 藏-01 :place 中; 中 ... (3 more)
  you have, the gold does not: 掀翻-00 :cause 冲击力; 冲击力 :mod 爆炸-01; 穿透-00 :ARG1 门; 门; 门 :mod 进入-01; 进入-01 :aspect performance; and :op3 暗示-01; and :op1 藏于-01; 藏于-01; 藏于-01 :ARG1 装置; 装置 :mod 爆炸; 藏于-01 :place 背包; 藏于-01 :aspect state
Sentence 30 (内政 大臣 安珀 · 路德 表示 她 对 阿贝迪 的 名字 和 其他 交给 美国 和 法国 情报部门 的 绝密 信息 在 案发 数 小时 内在 新闻 媒体 中 )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 大臣; 表示-01 :ARG1 and; 表示-01; 表示-01 :ARG0 individual-person; 表示-01 :ARG3 泄露-01; 泄露-01 :ARG0 媒体; 信息 :subtraction 名字; 交给-01 :ARG1 and; 交给-01 :ARG2 and; and :op1 部门; 部门 :place country; and :op2 部门 ... (28 more)
  you have, the gold does not: have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG3 大臣; have-org-role-92 :aspect state; 愤怒-01 :cause 泄露-01; 信息 :mod 其他; 其他; 交给-01 :ARG1 信息; 交给-01 :ARG2 部门; 部门 :place and; and :op1 country; and :op2 country; 泄露-01 :place 媒体; temporal-quantity :temporal 后 ... (11 more)
Sentence 31 (她 要求 美方 不 继续 泄露 信息 。)
  the gold has, you do not: 继续-01 :aspect activity
  you have, the gold does not: 继续-01 :aspect endeavor
Sentence 32 (情报 机构 我行我素 的 官员 的 这种 背叛 行为 被 认为 对 国际 调查 行动 取得 成功 极其 不利 ， 表明 美国 和 法国 行动 安全 的 漏洞 正)
  the gold has, you do not: 认为-02 :ARG1 行为; 行为 :mod 背叛-01; 背叛-01; 背叛-01 :ARG0 官员; 背叛-01 :aspect performance; 背叛-01 :quote s32i2; s32i2; 认为-02 :ARG2 不利-01; 不利-01 :ARG1 成功-01; 成功-01; 成功-01 :ARG0 行动-01; 行动-01; 行动-01 :mod 调查-01; 调查-01 :mod 国际 ... (21 more)
  you have, the gold does not: 认为-02 :ARG1 不利-01; 不利-01 :ARG0 行为; 行为 :mod 背叛; 背叛; 行为 :possessor 官员; have-org-role-91 :aspect state; 不利-01 :ARG1 取得-01; 取得-01; 取得-01 :ARG0 行动; 行动; 行动 :mod 国际; 行动 :mod 调查-01; 取得-01 :ARG1 成功; 成功 ... (23 more)
Sentence 33 (BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 )
  the gold has, you do not: and :op1 政府; 政府; 政府 :place country; 警察 :place country; 愤怒-01 :quote 报道-01; 表示-01 :temporal 后; 报纸 :place country; 照片 :topic 爆炸案; 照片 :mod 现场; 展示-01 :quote 报道-01; 表示-01 :quote 报道-01; 主任 :mod 警察; 反-01 :ARG0 警察; 摧毁-01 :ARG0 泄露-02 ... (35 more)
  you have, the gold does not: and :op1 government-organization; name :op1 "政府"; government-organization :mod country; 警察 :mod country; 愤怒-01 :temporal 后; 报纸 :mod country; 照片 :topic 现场; 爆炸案 :part 现场; 表示-01 :quote 称-02; have-org-role-92 :ARG3 主任; have-org-role-92; have-org-role-92 :ARG2 警察; 警察 :mod 反-01; 反-01 :aspect state ... (32 more)
Sentence 34 (第二天 傍晚 1 点 32 分 ， 警方 在座 堂 花园 发现 可疑 物品 ， 出动 爆炸 控制 小组 。)
  the gold has, you do not: consecutive; consecutive :op1 发现-01; 可疑-01 :ARG0 物品; 可疑-01; 可疑-01 :aspect state; 物品 :place park; consecutive :op2 出动-01; 控制-01 :ARG0 小组; 控制-01 :ARG1 爆炸-01; 爆炸-01; 爆炸-01 :aspect process; 控制-01 :aspect activity
  you have, the gold does not: and; and :op1 发现-01; 物品 :mod 可疑; 可疑; 发现-01 :place park; and :op2 出动-01; 小组 :topic 控制-01; 控制-01 :ARG1 爆炸; 爆炸; 控制-01 :aspect process
Sentence 35 (后来 据 确认 物品 是 遗留 在 现场 的 衣物 。)
  the gold has, you do not: 遗留-01 :ARG2 现场
  you have, the gold does not: 遗留-01 :place 现场
Sentence 36 (曼彻斯特 居民 和 出租车 公司 透过 Twitter 向 滞留 在 演唱会 的 民众 提供 免费 交通 和 住宿 。)
  the gold has, you do not: 滞留-01 :ARG0 民众; 滞留-01 :ARG1 演唱会
  you have, the gold does not: 滞留-01 :ARG1 民众; 滞留-01 :place 演唱会
Sentence 38 (附近 一家 酒店 向 走失 的 儿童 提供 庇护 ， 警方 将 父母 们 带到 酒店 认领 小孩 。)
  the gold has, you do not: and :op1 提供-02; 提供-02; 提供-02 :ARG0 酒店; 酒店 :place 附近; 提供-02 :ARG2 儿童; 走失-00 :ARG0 儿童; 走失-00 :aspect state; 提供-02 :ARG3 庇护-01; 庇护-01 :ARG0 酒店; 庇护-01 :ARG1 儿童; 庇护-01 :aspect performance; 提供-02 :aspect performance; 父母 :refer-number plural; 认领-00 :aspect performance
  you have, the gold does not: and :op1 提供-01; 提供-01; 提供-01 :ARG0 酒店; 酒店 :mod 附近; 提供-01 :ARG1 庇护-01; 庇护-01 :aspect state; 提供-01 :ARG2 儿童; 走失-00 :ARG1 儿童; 走失-00 :aspect performance; 提供-01 :aspect performance; 认领-00 :aspect process
Sentence 39 (部分 地处 竞技场 下方 曼彻斯特 维多利亚站 暂停 服务 ， 乘客 被 疏散 ， 车站 第二天 继续 关闭 。)
  the gold has, you do not: consecutive; consecutive :op1 暂停-01; 暂停-01 :ARG1 服务-01; 服务-01; 服务-01 :ARG0 station; name :op1 "维多利亚站"; station :place city; city; city :name name; name; name :op1 "曼彻斯特"; 下方 :op1 竞技场; 地处-01 :mod 部分; 服务-01 :aspect process ... (6 more)
  you have, the gold does not: and; and :op1 暂停-01; 暂停-01 :ARG0 station; name :op1 "曼彻斯特维多利亚站"; station :quant 部分; 竞技场 :part 下方; 暂停-01 :ARG1 服务; 服务; 暂停-01 :aspect performance; and :op2 疏散-01; and :op3 继续-01; 继续-01 :ARG0 station; 关闭-01 :ARG1 station; 继续-01 :temporal 第二天 ... (2 more)
Sentence 40 (首相 特雷莎 · 梅 称 事件 是 “ 骇人听闻 的 恐怖 袭击 ” ， 并 在 第二天 早上 主持 了 民事 紧急 情况 委员会。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; consecutive :op2 主持-01; 主持-01 :ARG1 委员会; 委员会; 委员会 :topic 情况; 情况; 情况 :manner 紧急; 紧急; 情况 :mod 民事; 民事
  you have, the gold does not: and; and :op1 称-01; have-org-role-91 :aspect state; and :op2 主持-01; 主持-01 :ARG1 government-organization; government-organization; government-organization :name name; name; name :op1 "民事"; name :op2 "紧急"; name :op3 "情况"; name :op4 "委员会"
Sentence 41 (安迪 · 伯纳姆 称 事件 是 “ 邪恶 的 行为 ” ， 向 帮助 受害者 的 当地 居民 和 企业 致敬 。)
  the gold has, you do not: consecutive; consecutive :op1 称-01; 行为 :quote 称-01; consecutive :op2 致敬-01; 受害-01 :aspect performance
  you have, the gold does not: and :op1 称-01; and :op2 致敬-01; and; 受害-01 :aspect state
Sentence 42 (后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。)
  the gold has, you do not: 举行-01 :place park; park; park :name name; 举行-01 :aspect performance; 举行-01 :quote 宣布-01
  you have, the gold does not: 举行-01 :place location; location; location :name name; 举行-01 :aspect process
Sentence 43 (各大 党派 宣布 暂停 2017 年 英国 大选 竞选 活动 。)
  the gold has, you do not: 暂停-01 :ARG0 活动; identity-91 :ARG1 活动; identity-91; identity-91 :ARG2 竞选; 竞选 :temporal date-entity; 竞选 :place country; 竞选 :mod 大选; identity-91 :aspect state; 暂停-01 :aspect state; 暂停-01 :quote 宣布-01
  you have, the gold does not: 暂停-01 :ARG0 党派; 暂停-01 :ARG1 活动; 活动 :mod 竞选; 活动 :topic 大选; 大选 :place country; 大选 :temporal date-entity; 暂停-01 :aspect process
Sentence 44 (女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。)
  the gold has, you do not: individual-person :ARG1 have-org-role-91; 同情-01 :quote 表达-01; 表达-01 :affectee 人; 人; 人 :refer-number plural; 影响-01 :ARG1 人; 影响-01 :quote 表达-01
  you have, the gold does not: have-org-role-91 :ARG1 individual-person; have-org-role-91 :aspect state; 表达-01 :affectee 人们; 人们; 影响-01 :ARG1 人们
Sentence 45 (政治 专栏 作家 事发 后 发表 推特 ， 称 需要 寻找 “ 最终 解决 方案 ” ， 而 部分 人 认为 她 的 这条 推特 有 煽动 对 英国 的 穆斯林)
  the gold has, you do not: 专栏 :topic 政治; 事发-01 :ARG0 implicit-argument; implicit-argument; 称-02 :ARG1 需要-01; 需要-01; 需要-01 :ARG1 寻找-01; 解决-01 :ARG0 方案; 解决-01; 解决-01 :aspect process; 解决-01 :quote 发表-01; 寻找-01 :aspect activity; 寻找-01 :quote 发表-01; 需要-01 :aspect state; 需要-01 :quote 发表-01 ... (25 more)
  you have, the gold does not: 专栏 :mod 政治; 称-02 :ARG1 需要-02; 需要-02; 需要-02 :ARG2 寻找-01; 方案 :mod 解决; 解决; 寻找-01 :aspect process; 需要-02 :aspect state; 人 :quant 部分; 认为-02 :ARG1 exist-91; exist-91 :ARG1 推特; exist-91 :ARG2 嫌疑; 嫌疑 :topic 煽动-01; 煽动-01 :ARG1 发动-01 ... (9 more)
Sentence 46 (当地 球会 曼彻斯特联 足球 俱乐部 与 荷兰 阿贾克斯 在 瑞典 的 2017 年 欧霸杯 决赛 开赛 前 ， 欧洲 足球 协会 为此 举办 了 默哀 仪式 )
  the gold has, you do not: 举办-01 :ARG1 仪式; 仪式; 仪式 :manner 默哀-01; 举办-01 :purpose 此; 前 :op1 开赛-01; 开赛-01; 开赛-01 :ARG0 game; implicit-predicate :ARG1 game; implicit-predicate; implicit-predicate :ARG0 and; 球会 :place 当地; name :op2 "阿贾克斯"; 开赛-01 :aspect performance; 措施 :place 周边 ... (38 more)
  you have, the gold does not: 举办-01 :ARG1 默哀-01; 举办-01 :reason thing; thing; thing :refer-person 3rd; thing :refer-number singular; 前 :op1 game; game :possessor and; 球会 :mod 当地; name :op1 "阿贾克斯"; sports-organization :place country; country; country :name name; 措施 :mod 防护; 防护 ... (8 more)
Sentence 47 (在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 )
  the gold has, you do not: 仪式 :mod 游行-01; 游行-01; 游行-01 :purpose 庆祝-01; 游行-01 :aspect process; 举办-01 :aspect performance; have-condition-91 :ARG2 顺利-01; 顺利-01; 顺利-01 :ARG0 夺冠-01; 夺冠-01 :aspect performance; 顺利-01 :ARG0 sports-organization; 顺利-01 :aspect state; thing :refer-number singular; thing :refer-person 3rd; 声明-01 :mod 也 ... (27 more)
  you have, the gold does not: 声明-01 :manner 对外; 对外; 仪式 :mod 游行; 游行; 仪式 :mod 庆祝-01; 举办-01 :aspect process; have-condition-91 :ARG2 夺冠-01; 夺冠-01 :manner 顺利; 顺利; 夺冠-01 :aspect process; have-condition-91 :aspect state; 乐团 :mod 当地; 乐团 :place country; 演出-01 :mod 开幕 ... (8 more)
Sentence 48 (而 在 曼联 于 欧霸杯 夺冠 后 ， 球会 将 奖杯 献给 曼彻斯特市 ， 与此 同时 ， 同城 劲旅 曼彻斯特城 足球 俱乐部 亦 与其 联手 捐出 一百万)
  the gold has, you do not: 献给-01 :ARG0 球会; 捐出-01 :ARG0 and; and :op1 sports-organization; name :op1 "同城"; name :op2 "劲旅"; name :op3 "曼彻斯特城"; name :op4 "足球"; name :op5 "俱乐部"; and :op2 sports-organization; 基金 :mod 救助-01; 救助-01; 捐出-01 :mod 亦; 亦; 捐出-01 :manner 联手-01 ... (11 more)
  you have, the gold does not: 献给-01 :ARG0 sports-organization; identity-91 :ARG1 sports-organization; identity-91 :ARG2 球会; identity-91 :aspect state; 捐出-01 :ARG0 sports-organization; name :op1 "曼彻斯特城"; name :op2 "足球"; name :op3 "俱乐部"; identity-91 :ARG1 sports-organization; identity-91 :ARG2 劲旅; 劲旅; 劲旅 :mod 同城; 同城; identity-91 :aspect state ... (19 more)
Sentence 49 (曼彻斯特城 足球 俱乐部队 总教练 佩普 · 瓜迪奥拉 在 听闻 爆炸案 事件 后 相当 震惊 ， 因为 他 的 妻儿 正好 也 参与 了 亚莉安娜 当晚 的 )
  the gold has, you do not: and :op1 but-91; but-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 震惊-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 sports-organization; have-org-role-91 :ARG3 教练; 听闻-01 :ARG1 事件; identity-91 :ARG1 事件; identity-91 :ARG2 爆炸案; 震惊-01 :aspect state; 震惊-01 :mod 相当; 相当 ... (44 more)
  you have, the gold does not: and :op1 震惊-01; have-org-role-92 :ARG1 individual-person; have-org-role-92; have-org-role-92 :ARG2 sports-organization; have-org-role-92 :ARG3 教练; have-org-role-92 :aspect state; 听闻-01 :ARG1 爆炸案; 爆炸案 :mod 事件; 震惊-01 :reason 参与-01; 参与-01 :ARG0 妻儿; 妻儿 :possessor individual-person; 演唱会 :possessor individual-person; 震惊-01 :aspect performance; but-91 :ARG1 得知-01 ... (35 more)
Sentence 50 (英格兰 足总杯 总决赛 开赛 前夕 ， 甫 拿下 英格兰 超级 联赛 总冠军 ， 决赛 球队 之一 的 切尔西 足球 俱乐部 因应 此一 突发事件 ， 而 将 )
  the gold has, you do not: and :op1 取消-01; 拿下-01 :ARG1 冠军; 冠军; 冠军 :mod 总; 总; 拿下-01 :place game; 决赛 :part 球队; 球队 :refer-number plural; 庆祝-01 :ARG1 夺冠-01; 夺冠-01; 活动 :manner 游街-01; 游街-01; 预定-01 :mod 原本; 原本 ... (25 more)
  you have, the gold does not: and :op1 拿下-01; 球队 :mod 决赛; 拿下-01 :ARG1 总冠军; 总冠军; 总冠军 :topic league; league; league :name name; 拿下-01 :temporal 前夕; 前夕 :op1 game; and :op2 取消-01; 活动 :mod 夺冠; 夺冠; 活动 :mod 游街; 游街 ... (21 more)
Sentence 51 (另 一 决赛 队伍 阿森纳 足球 俱乐部 ， 也 基于 安全 因素 ， 取消 了 原订 在 自家 主场 酋长 球场 举办 的 直播 活动 。)
  the gold has, you do not: 队伍 :quant 1; 活动 :manner 直播-01; 直播-01; 直播-01 :aspect process; 原订-01 :ARG1 举办-01; 原订-01; 原订-01 :aspect state; 因素 :topic 安全
  you have, the gold does not: identity-91 :aspect state; 活动 :mod 直播; 直播; 订-01 :ARG1 活动; 订-01; 订-01 :aspect state; identity-91 :aspect state; 因素 :mod 安全
Sentence 52 (2017 年 欧洲 冠军 联赛 决赛 的 决赛 场地 千禧 球场 ， 因为 此一 事件 ， 成为 首个 非 因 音乐会 与 橄榄 球赛 而 封闭 顶棚 的 足球)
  the gold has, you do not: event :place 场地; event; event :name name; name :op1 "2017"; name :op2 "年"; name :op3 "欧洲"; name :op4 "冠军"; name :op5 "联赛"; name :op6 "决赛"; 成为-01 :ARG2 比赛; 比赛; 比赛 :mod 足球; 足球; 比赛 :ord ordinal-entity ... (12 more)
  you have, the gold does not: game :part 场地; game; game :name name; name :op1 "欧洲"; name :op2 "冠军"; name :op3 "联赛"; name :op4 "决赛"; game :temporal date-entity; date-entity; date-entity :year 2017; identity-91 :aspect state; 成为-01 :ARG2 足球比赛; 足球比赛; 足球比赛 :ord ordinal-entity ... (8 more)
Sentence 53 (亚莉安娜 本人 在 事发 后 几小时 于 推特上 写道 ： 「 心 都 碎 了 。 打 从 心底 觉得 抱歉 ， 也 不知 应该 说 什么 了 。 」)
  the gold has, you do not: 碎-01 :ARG0 心; 碎-01 :aspect state; and :op2 觉得-01; 觉得-01; 觉得-01 :ARG1 抱歉-01; 觉得-01 :manner 打从心底; 觉得-01 :aspect state; 说-01 :quote 写道-01; 写道-01 :temporal implicit-argument; implicit-argument; implicit-argument :op1 temporal-quantity; 事发-01 :ARG0 implicit-argument; implicit-argument; 事发-01 :modal-strength full-affirmative
  you have, the gold does not: individual-person :mod 本人; 本人; 写道-01 :temporal temporal-quantity; 碎-01 :ARG1 心; individual-person :part 心; 碎-01 :aspect performance; and :op2 抱歉-01; 抱歉-01 :ARG0 individual-person; 抱歉-01 :manner 打从心底; 不知-01 :ARG0 individual-person; 说-01 :ARG0 individual-person; 不知-01 :quote 写道-01
Sentence 54 (唱片 公司 其后 确定 取消 危险 尤物 世界 巡回 欧洲 场次 演出 ， 并 让 亚莉安娜 先 返回 美国 佛罗里达 州 的 家 休息 。)
  the gold has, you do not: 确定-01 :ARG1 公司; 确定-01 :ARG2 取消-01; 演出-01 :ARG1 场次; 场次 :part event; event; event :name name; 演出-01 :aspect process; 取消-01 :aspect performance; 确定-01 :aspect state; 让-02 :ARG2 and; and; and :op1 返回-01; state :place country; 返回-01 :aspect performance ... (5 more)
  you have, the gold does not: 确定-01 :ARG0 公司; 确定-01 :ARG1 取消-01; 取消-01 :ARG0 公司; 演出-01 :mod 场次; 演出-01 :topic show; show; show :name name; 演出-01 :aspect performance; 取消-01 :aspect process; 确定-01 :aspect performance; 让-02 :ARG2 返回-01; country :part state; 返回-01 :purpose 休息-01; 休息-01 :aspect process ... (2 more)
Sentence 55 (翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。)
  the gold has, you do not: and :op1 搭乘-01; 搭乘-01 :temporal date-entity; date-entity; date-entity :timezone 下午; date-entity :day 翌日; and :op2 抵-02; 抵-02; 抵-02 :ARG0 individual-person; 抵-02 :ARG1 state; 抵-02 :aspect performance; and :op3 have-mod-91; and :op4 have-mod-91
  you have, the gold does not: 抵-01 :ARG0 individual-person; 抵-01; 抵-01 :ARG1 state; 抵-01 :manner 搭乘-01; 抵-01 :temporal 翌日; 翌日 :temporal 下午; 抵-01 :aspect performance; 拍到-01 :ARG1 and; and :op1 have-mod-91; and :op2 have-mod-91
Sentence 56 (事发 后 三天 ， 亚莉安娜 发表 声明 愿意 支付 所有 遇难 粉丝 的 丧葬费 用 和 举办 追思 。)
  the gold has, you do not: 声明-01 :ARG1 and; and :op1 愿意-01; 愿意-01 :ARG1 支付-01; 支付-01 :ARG1 费用; 费用; 费用 :mod 丧葬; 丧葬; 丧葬 :mod 粉丝; 遇难-01 :aspect state; 遇难-01 :quote 声明-01; 粉丝 :mod 所有; 支付-01 :quote 声明-01; 愿意-01 :quote 声明-01; 追思-01 :ARG1 粉丝 ... (8 more)
  you have, the gold does not: 声明-01 :ARG1 愿意-01; 愿意-01 :ARG1 and; and :op1 支付-01; 支付-01 :ARG0 individual-person; 支付-01 :ARG1 丧葬费用; 丧葬费用; 丧葬费用 :possessor 粉丝; 粉丝 :quant 所有; 遇难-01 :aspect performance; 举办-01 :ARG0 individual-person; 追思-01 :aspect process; 举办-01 :aspect process; 发表-01 :temporal temporal-quantity; temporal-quantity :temporal 后
Sentence 57 (唱片 公司 也 宣布 部分 欧洲 国家 的 演唱会 及 亚洲 的 巡回 照常 举行 。)
  the gold has, you do not: and :op1 宣布-01; 宣布-01 :ARG1 照常-01; 照常-01; 照常-01 :ARG0 举行-01; and; 演唱会 :mod 部分; 巡回-01 :ARG1 continent; 巡回-01 :aspect process; 巡回-01 :quote 宣布-01; 举行-01 :quote 宣布-01; 照常-01 :aspect state; 照常-01 :quote 宣布-01
  you have, the gold does not: 宣布-01 :ARG1 举行-01; 国家 :quant 部分; 巡回-01 :place continent; 巡回-01 :aspect performance; 举行-01 :manner 照常; 照常
Sentence 58 (亚莉安娜 在 5 月 27 日 宣布 会 重返 事故 发生地 英国 曼彻斯特 举行 公益 演唱会 One Love Manchester 。)
  the gold has, you do not: 宣布-01 :ARG1 and; and; and :op1 重返-01; 重返-01 :ARG1 地; 地; 发生-01 :place 地; 发生-01; 发生-01 :ARG0 事故; 事故; 发生-01 :aspect performance; 发生-01 :quote 宣布-01; identity-91 :ARG1 地; city :mod country; 重返-01 :aspect performance ... (12 more)
  you have, the gold does not: 宣布-01 :ARG1 重返-01; 重返-01 :ARG1 事故发生地; 事故发生地; identity-91 :ARG1 事故发生地; city :place country; identity-91 :aspect state; 重返-01 :purpose 举行-01; 举行-01 :ARG1 演唱会; 演唱会; 演唱会 :mod 公益; 公益; identity-91 :ARG1 演唱会; identity-91; identity-91 :ARG2 show ... (8 more)
Sentence 59 (5 月 30 日 宣布 在 6 月 4 日于 老 特拉福德板 球场 举行 公益 演唱会 ， 共同 演出 的 艺人 包括 凯蒂 · 佩芮 、 麦莉 · 希拉 、 )
  the gold has, you do not: name :op2 "特拉福德"; name :op3 "板球场"; 举行-01 :aspect performance; 举行-01 :quote 宣布-01; 共同-01 :ARG0 演出-01; 共同-01; 共同-01 :aspect state; 共同-01 :quote 宣布-01; 演出-01 :quote 宣布-01; and :op5 individual-person; individual-person; individual-person :name name; 包括-01 :quote 宣布-01; 募得-01 :quote 宣布-01 ... (2 more)
  you have, the gold does not: 宣布-01 :ARG0 implicit-argument; implicit-argument; name :op2 "特拉福德板"; name :op3 "球场"; 举行-01 :aspect process; 演出-01 :manner 共同; 共同; and :op5 social-group; social-group; social-group :name name; monetary-quantity :quant 2500000
Sentence 60 (多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙)
  the gold has, you do not: 领导人 :mod 国; 政府 :mod 国
  you have, the gold does not: 领导人 :part 国; 政府 :part 国; 包括-01 :ARG0 国
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (爆炸-01(s2) :overlap 临近-01(s2)); (爆炸-01(s2) :after 死亡-01(s2)); (爆炸-01(s2) :after 伤-01(s2)); (举行-01(s1) :after 爆炸-01(s2)); (date-entity(s2) :overlap 爆炸-01(s2)); (author :full-affirmative 爆炸-01(s2)); (date-entity(s3) :overlap 爆炸-01(s3)); (date-entity(s3) :overlap 临近-01(s3)); (date-entity(s3) :overlap 爆炸-01(s3)); (爆炸-01(s2) :same-event 爆炸-01(s3)); (document-creation-time :before 达-01(s4)); (达-01(s4) :overlap 离开-01(s4)); (爆炸-01(s3) :same-event 事发-01(s4)); (事发-01(s4) :after 宣布-01(s5)); (认定-02(s5) :before 攻击-01(s5)); (攻击-01(s5) :overlap 自杀-01(s5)); (author :full-affirmative 自杀-01(s5)); (author :full-affirmative 攻击-01(s5)); (事发-01(s4) :same-event 事件(s5)); (事发-01(s4) :same-event 攻击-01(s5)); (document-creation-time :after identity-91(s6)); (identity-91(s6) :overlap 袭击-01(s6)); (袭击-01(s6) :after 死-01(s6)); (袭击-01(s6) :after 伤-01(s6)); (袭击-01(s6) :after have-degree-91(s6)); (identity-91(s6) :overlap 袭击-01(s6)); (袭击-01(s6) :before 策动-01(s6)); (document-creation-time :before date-entity(s6)) ... (452 more)
  you have, the gold does not: (date-entity(s2) :overlap 发生爆炸-00(s2)); (发生爆炸-00(s2) :overlap 临近-01(s2)); (发生爆炸-00(s2) :after 死亡-01(s2)); (发生爆炸-00(s2) :after 伤-01(s2)); (author :full-affirmative 发生爆炸-00(s2)); (date-entity(s3) :overlap 发生爆炸-00(s3)); (发生爆炸-00(s3) :overlap 临近-01(s3)); (author :full-affirmative 发生爆炸-00(s3)); (发生爆炸-00(s2) :same-event 发生爆炸-00(s3)); (document-creation-time :before 离开-01(s4)); (离开-01(s4) :overlap 达-01(s4)); (document-creation-time :before 宣布-01(s5)); (document-creation-time :before identity-91(s6)); (identity-91(s6) :before 策动-01(s6)); (袭击(s5) :same-event 袭击(s6)); (document-creation-time :before 声称-01(s7)); (身亡-01(s7) :overlap 爆炸-01(s7)); (author :full-affirmative 爆炸-01(s7)); (发生爆炸-00(s3) :same-event 爆炸-01(s7)); (警察(s5) :same-entity 警方(s7)); (人(s2) :same-entity 人(s7)); (document-creation-time :before 包括-01(s8)); (包括-01(s8) :before 死-01(s8)); (包括-01(s8) :before 袭击-01(s8)); (document-creation-time :before 派遣-01(s9)); (派遣-01(s9) :after 护送-01(s9)); (identity-91(s9) :before 伤-01(s9)); (author :full-affirmative identity-91(s10)) ... (301 more)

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
